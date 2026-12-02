"""Audit the pilot series in read-only mode, without fetching or changing data."""

from __future__ import annotations

import argparse
import calendar
import json
import math
import sqlite3
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class SeriesAudit:
    code: str
    series_id: int
    configured_start: str
    first_stored_date: str
    latest_reference_date: str
    latest_collected_at: str
    points: int
    json_matches_database: bool
    recent_snapshots_collected_before_close: tuple[str, ...]


def collected_before_close(reference: str, collected: str) -> bool:
    period = date.fromisoformat(reference)
    closed = period.replace(day=calendar.monthrange(period.year, period.month)[1])
    # A timestamp on the last day does not prove the provider's closing value either.
    return date.fromisoformat(collected[:10]) <= closed


def audit_series(conn: sqlite3.Connection, data_dir: Path, code: str) -> SeriesAudit:
    indicator = conn.execute(
        "SELECT id, slug, connector_config, inception_date FROM indicators WHERE code = ?",
        (code,),
    ).fetchone()
    if indicator is None:
        raise ValueError(f"Unknown indicator: {code}")
    points = conn.execute(
        "SELECT reference_date, value, collected_at FROM indicator_values "
        "WHERE indicator_id = ? ORDER BY reference_date",
        (indicator["id"],),
    ).fetchall()
    if not points:
        raise ValueError(f"No values for {code}")
    detail = json.loads((data_dir / f"{indicator['slug']}.json").read_text())
    exported = {point["reference_date"]: point["value"] for point in detail["values"]}
    latest = points[-1]
    matching = (
        detail["code"] == code
        and len(detail["values"]) == len(points)
        and len(exported) == len(points)
        and all(
            point["reference_date"] in exported
            and math.isfinite(point["value"])
            and math.isclose(
                point["value"], exported[point["reference_date"]], rel_tol=1e-12
            )
            for point in points
        )
        and detail["latest"]["reference_date"] == latest["reference_date"]
        and math.isclose(detail["latest"]["value"], latest["value"], rel_tol=1e-12)
    )
    return SeriesAudit(
        code=code,
        series_id=json.loads(indicator["connector_config"])["series_id"],
        configured_start=indicator["inception_date"],
        first_stored_date=points[0]["reference_date"],
        latest_reference_date=latest["reference_date"],
        latest_collected_at=latest["collected_at"],
        points=len(points),
        json_matches_database=matching,
        recent_snapshots_collected_before_close=tuple(
            point["reference_date"]
            for point in points[-3:]
            if collected_before_close(point["reference_date"], point["collected_at"])
        ),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=ROOT / "data/indicadores.db")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "site/data")
    args = parser.parse_args()
    with sqlite3.connect(f"{args.db.resolve().as_uri()}?mode=ro", uri=True) as conn:
        conn.row_factory = sqlite3.Row
        audits = [
            audit_series(conn, args.data_dir, code) for code in ("IPCA", "SELIC", "CDI")
        ]
    print(
        json.dumps(
            {
                "series": [asdict(audit) for audit in audits],
                "interpretation": "Pre-close collection timestamps require official verification; they do not prove an incorrect value.",
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    if not all(audit.json_matches_database for audit in audits):
        parser.exit(1, "Pilot JSON and database series differ.\n")


if __name__ == "__main__":
    main()
