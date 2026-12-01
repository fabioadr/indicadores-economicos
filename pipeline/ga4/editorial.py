"""Compact local evidence for editorial planning, with comparable reporting windows."""

from __future__ import annotations

import argparse
import json
import sqlite3
from contextlib import closing
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

from pipeline.gsc.urls import canonical_path

DATABASE = Path(__file__).resolve().parents[2] / "data" / "indicadores.db"
DAY = timedelta(days=1)


@dataclass(frozen=True)
class Window:
    start: date
    end: date

    def bounds(self) -> tuple[str, str]:
        return self.start.isoformat(), self.end.isoformat()


def covered_days(conn: sqlite3.Connection, sql: str) -> set[date]:
    days = set()
    for start, end in conn.execute(sql):
        first, last = date.fromisoformat(start), date.fromisoformat(end)
        days.update(first + DAY * i for i in range((last - first).days + 1))
    return days


def coverage(conn: sqlite3.Connection) -> dict[str, set[date]]:
    return {
        "gsc": covered_days(
            conn,
            """
            SELECT start_date, end_date FROM gsc_sync_log
            WHERE status = 'success' AND data_state = 'final' AND start_date <= end_date
        """,
        ),
        "ga4": covered_days(conn, "SELECT start_date, end_date FROM ga4_sync_log"),
    }


def pages(
    conn: sqlite3.Connection, window: Window, path: str | None, limit: int
) -> list[dict]:
    # Aggregate aliases independently before joining. An absent source stays null.
    sql = """
        WITH search AS (
            SELECT canonical_path, sum(impressions) impressions, sum(clicks) clicks,
                   round(sum(position * impressions) / nullif(sum(impressions), 0), 2) position
              FROM gsc_page_daily WHERE date BETWEEN :start AND :end
               AND (:path IS NULL OR canonical_path = :path) GROUP BY canonical_path
        ), analytics AS (
            SELECT canonical_path, sum(views) views, sum(engagement_seconds) engagement_seconds
              FROM ga4_page_daily WHERE date BETWEEN :start AND :end
               AND (:path IS NULL OR canonical_path = :path) GROUP BY canonical_path
        )
        SELECT canonical_path, cast(impressions AS INT) impressions, cast(clicks AS INT) clicks,
               round(100.0 * clicks / nullif(impressions, 0), 2) ctr_pct,
               position, views, engagement_seconds
          FROM search FULL OUTER JOIN analytics USING (canonical_path)
         ORDER BY impressions DESC, views DESC, canonical_path LIMIT :limit
    """
    start, end = window.bounds()
    return [
        dict(row)
        for row in conn.execute(
            sql, {"start": start, "end": end, "path": path, "limit": limit}
        )
    ]


def queries(
    conn: sqlite3.Connection,
    window: Window,
    previous: Window,
    path: str | None,
    terms: list[str],
    limit: int,
    new_only: bool = False,
) -> list[dict]:
    table = "gsc_query_page_daily" if path else "gsc_query_daily"
    filters = ["date BETWEEN :previous AND :end"]
    params = {
        "previous": previous.start.isoformat(),
        "start": window.start.isoformat(),
        "end": window.end.isoformat(),
        "limit": limit,
    }
    if path:
        filters.append("canonical_path = :path")
        params["path"] = path
    for i, term in enumerate(terms):
        filters.append(f"instr(fold(query), :term{i}) > 0")
        params[f"term{i}"] = term.casefold()

    params["new_only"] = int(new_only)
    sql = f"""
        SELECT query, cast(sum(impressions) FILTER (WHERE date >= :start) AS INT) impressions,
               cast(sum(clicks) FILTER (WHERE date >= :start) AS INT) clicks,
               round(sum(position * impressions) FILTER (WHERE date >= :start)
                   / nullif(sum(impressions) FILTER (WHERE date >= :start), 0), 2) position,
               cast(sum(impressions) FILTER (WHERE date < :start) AS INT) previous_impressions,
               cast(sum(clicks) FILTER (WHERE date < :start) AS INT) previous_clicks
          FROM {table} WHERE {" AND ".join(filters)}
         GROUP BY query HAVING max(date) >= :start
           AND (:new_only = 0 OR min(date) >= :start)
         ORDER BY impressions DESC, clicks DESC, query LIMIT :limit
    """
    return [dict(row) for row in conn.execute(sql, params)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", choices=["coverage", "pages", "queries"])
    parser.add_argument("--db", type=Path, default=DATABASE)
    parser.add_argument(
        "--end", type=date.fromisoformat, help="Inclusive end date (YYYY-MM-DD)"
    )
    parser.add_argument("--days", type=int, default=28)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument(
        "--path", action="append", default=[], help="Exact page path, repeatable"
    )
    parser.add_argument(
        "--term", action="append", default=[], help="Query must contain each term"
    )
    parser.add_argument(
        "--new", action="store_true", help="Queries unseen in the previous window"
    )
    args = parser.parse_args()
    if not 1 <= args.limit <= 100 or not 1 <= args.days <= 730:
        parser.error("--limit must be 1..100 and --days must be 1..730")
    if args.path and args.report == "coverage":
        parser.error("--path applies to pages or queries")
    if (args.term or args.new) and args.report != "queries":
        parser.error("--term and --new apply to queries only")

    try:
        with closing(
            sqlite3.connect(args.db.resolve().as_uri() + "?mode=ro", uri=True)
        ) as conn:
            conn.row_factory = sqlite3.Row
            conn.execute("BEGIN")
            conn.create_function("fold", 1, str.casefold, deterministic=True)
            sources = coverage(conn)
            common = sources["gsc"] & sources["ga4"]
            if args.end is None and not common:
                parser.error(
                    "No common successful GA4 and final GSC coverage. Check the sync logs."
                )
            end = args.end or max(common)
            span = args.days * DAY
            window = Window(end - span + DAY, end)
            previous = Window(window.start - span, window.start - DAY)
            latest_data = {
                "gsc": conn.execute("SELECT max(date) FROM gsc_page_daily").fetchone()[
                    0
                ],
                "ga4": conn.execute("SELECT max(date) FROM ga4_site_daily").fetchone()[
                    0
                ],
            }
            result = {
                "current": window.bounds(),
                "previous": previous.bounds(),
                "requested_days_per_window": args.days,
                "sources": {
                    name: {
                        "latest_imported_day": max(days).isoformat() if days else None,
                        "latest_recorded_day": latest_data[name],
                        "current_days": sum(window.start <= day <= end for day in days),
                        "previous_days": sum(
                            previous.start <= day <= previous.end for day in days
                        ),
                    }
                    for name, days in sources.items()
                },
            }
            paths = list(dict.fromkeys(canonical_path(path) for path in args.path))
            if args.report == "pages":
                if paths:
                    result["paths"] = {
                        path: {
                            "current": pages(conn, window, path, 1),
                            "previous": pages(conn, previous, path, 1),
                        }
                        for path in paths
                    }
                else:
                    result["current_pages"] = pages(conn, window, None, args.limit)
                    result["previous_pages"] = pages(conn, previous, None, args.limit)
            elif args.report == "queries":
                if len(paths) > 1:
                    result["queries_by_path"] = {
                        path: queries(
                            conn,
                            window,
                            previous,
                            path,
                            args.term,
                            args.limit,
                            args.new,
                        )
                        for path in paths
                    }
                else:
                    result["queries"] = queries(
                        conn,
                        window,
                        previous,
                        paths[0] if paths else None,
                        args.term,
                        args.limit,
                        args.new,
                    )
            print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    except sqlite3.Error as error:
        parser.exit(1, f"Local editorial report failed: {error}\n")


if __name__ == "__main__":
    main()
