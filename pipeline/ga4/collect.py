"""Collect daily GA4 reports through the official analytics-mcp server."""

from __future__ import annotations

import argparse
import asyncio
import json
import sqlite3
from contextlib import closing
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import TYPE_CHECKING
from zoneinfo import ZoneInfo

from pipeline.db.connection import apply_pending_migrations, get_connection
from pipeline.gsc.urls import SITE_HOSTS, canonical_path

if TYPE_CHECKING:
    from mcp import ClientSession

ROOT = Path(__file__).resolve().parents[2]
PROPERTY = 257513458
TIME_ZONE = "America/Sao_Paulo"
GCLOUD = Path("/home/fabio_diniz/.config/innevo-marketing/gcloud")
PAGE_SIZE = 500


@dataclass(frozen=True)
class Report:
    table: str
    dimensions: tuple[str, ...]
    metrics: tuple[str, ...]
    columns: tuple[str, ...]


REPORTS = (
    Report(
        "ga4_site_daily",
        ("date",),
        (
            "activeUsers",
            "newUsers",
            "sessions",
            "engagedSessions",
            "screenPageViews",
            "eventCount",
            "userEngagementDuration",
        ),
        (
            "date",
            "active_users",
            "new_users",
            "sessions",
            "engaged_sessions",
            "views",
            "event_count",
            "engagement_seconds",
        ),
    ),
    Report(
        "ga4_acquisition_daily",
        ("date", "sessionDefaultChannelGroup", "sessionSourceMedium"),
        ("sessions", "engagedSessions", "activeUsers"),
        (
            "date",
            "channel_group",
            "source_medium",
            "sessions",
            "engaged_sessions",
            "active_users",
        ),
    ),
    Report(
        "ga4_page_daily",
        ("date", "pagePath"),
        ("screenPageViews", "activeUsers", "userEngagementDuration", "eventCount"),
        (
            "date",
            "page_path",
            "canonical_path",
            "views",
            "active_users",
            "engagement_seconds",
            "event_count",
        ),
    ),
    Report(
        "ga4_event_daily",
        ("date", "eventName"),
        ("eventCount", "totalUsers"),
        ("date", "event_name", "event_count", "total_users"),
    ),
)
type Row = tuple[str | int, ...]


def resolve_range(
    conn: sqlite3.Connection, start: date | None, end: date | None
) -> tuple[date, date]:
    first, last = conn.execute(
        "SELECT MIN(date), MAX(date) FROM gsc_page_daily"
    ).fetchone()
    if end is None:
        if not last:
            raise ValueError("GSC sem datas. Informe --end.")
        end = date.fromisoformat(last)
    if start is None:
        stored = conn.execute("SELECT MAX(end_date) FROM ga4_sync_log").fetchone()[0]
        if stored:
            start = min(end, date.fromisoformat(stored)) - timedelta(days=6)
        elif first:
            start = date.fromisoformat(first)
        else:
            raise ValueError("GSC sem datas. Informe --start.")
    if start > end or end >= datetime.now(ZoneInfo(TIME_ZONE)).date():
        raise ValueError(
            "Use uma janela em ordem cronológica com dias já encerrados no GA4."
        )
    return start, end


async def fetch(
    session: ClientSession, report: Report, start: date, end: date
) -> list[Row]:
    args = {
        "property_id": PROPERTY,
        "date_ranges": [{"start_date": str(start), "end_date": str(end)}],
        "dimensions": report.dimensions,
        "metrics": report.metrics,
        "dimension_filter": {
            "filter": {
                "field_name": "hostName",
                "in_list_filter": {"values": sorted(SITE_HOSTS)},
            }
        },
        "order_bys": [
            {"dimension": {"dimension_name": dim}} for dim in report.dimensions
        ],
        "limit": PAGE_SIZE,
    }
    rows: list[Row] = []
    total = None
    while True:
        result = await session.call_tool("run_report", {**args, "offset": len(rows)})
        if result.isError:
            raise ValueError(
                f"analytics-mcp recusou run_report para {report.table} (offset {len(rows)})."
            )
        page = json.loads(result.content[0].text)
        meta = page["metadata"]
        if (
            meta.get("time_zone") != TIME_ZONE
            or meta.get("data_loss_from_other_row")
            or meta.get("sampling_metadatas")
            or meta.get("data_truncation_reasons")
            or meta.get("subject_to_thresholding")
        ):
            raise ValueError(
                f"Fuso ou qualidade do relatório inesperados em {report.table}."
            )
        if (
            tuple(h["name"] for h in page["dimension_headers"]) != report.dimensions
            or tuple(h["name"] for h in page["metric_headers"]) != report.metrics
        ):
            raise ValueError(f"Cabeçalho inesperado em {report.table}.")
        count = page["row_count"]
        batch = page.get("rows", [])
        if (
            (total is not None and count != total)
            or count < 0
            or len(batch) != min(PAGE_SIZE, count - len(rows))
        ):
            raise ValueError(f"Paginação incompleta ou instável em {report.table}.")
        total = count
        for entry in batch:
            dims = [item["value"] for item in entry["dimension_values"]]
            values = [int(item["value"]) for item in entry["metric_values"]]
            if len(dims) != len(report.dimensions) or len(values) != len(
                report.metrics
            ):
                raise ValueError(f"Linha incompleta em {report.table}.")
            day = date.fromisoformat(dims[0])
            if not start <= day <= end:
                raise ValueError(f"Data fora da janela: {day}")
            dims[0] = day.isoformat()
            if report.table == "ga4_page_daily":
                dims.append(canonical_path(dims[1]))
            rows.append((*dims, *values))
        if len(rows) == total:
            return rows


def replace_window(
    conn: sqlite3.Connection, start: date, end: date, batches: dict[str, list[Row]]
) -> None:
    counts = []
    with conn:
        for report in REPORTS:
            rows = batches[report.table]
            conn.execute(
                f"DELETE FROM {report.table} WHERE date BETWEEN ? AND ?",
                (str(start), str(end)),
            )
            columns = ", ".join(report.columns)
            params = ", ".join("?" for _ in report.columns)
            conn.executemany(
                f"INSERT INTO {report.table} ({columns}) VALUES ({params})", rows
            )
            counts.append(len(rows))
        conn.execute(
            """INSERT OR REPLACE INTO ga4_sync_log
               (start_date,end_date,property_id,time_zone,site_rows,acquisition_rows,page_rows,event_rows)
               VALUES (?,?,?,?,?,?,?,?)""",
            (str(start), str(end), PROPERTY, TIME_ZONE, *counts),
        )


async def collect(conn: sqlite3.Connection, start: date, end: date) -> None:
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    server = StdioServerParameters(
        command="uvx",
        args=["analytics-mcp"],
        env={
            "CLOUDSDK_CONFIG": str(GCLOUD),
            "GOOGLE_APPLICATION_CREDENTIALS": str(
                GCLOUD / "application_default_credentials.json"
            ),
            "GOOGLE_CLOUD_PROJECT": "innevo-marketing",
        },
    )
    batches = {}
    async with (
        stdio_client(server) as (reader, writer),
        ClientSession(
            reader, writer, read_timeout_seconds=timedelta(minutes=2)
        ) as session,
    ):
        await session.initialize()
        for report in REPORTS:
            batches[report.table] = await fetch(session, report, start, end)
    replace_window(conn, start, end, batches)
    print(f"{start} a {end}: " + ", ".join(f"{k}={len(v)}" for k, v in batches.items()))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=date.fromisoformat)
    parser.add_argument("--end", type=date.fromisoformat)
    parser.add_argument("--db", type=Path, default=ROOT / "data/indicadores.db")
    args = parser.parse_args()
    if not args.db.is_file():
        parser.error("Informe um banco existente do projeto.")
    with closing(get_connection(args.db)) as conn:
        apply_pending_migrations(conn, ROOT / "pipeline/db/migrations")
        start, end = resolve_range(conn, args.start, args.end)
        asyncio.run(collect(conn, start, end))


if __name__ == "__main__":
    main()
