import json
import sqlite3
from pathlib import Path

import pytest

from scripts.i18n_series_audit import audit_series, collected_before_close


@pytest.mark.parametrize(
    ("reference", "collected", "expected"),
    [
        ("2024-02-01", "2024-02-29 23:00:00", True),
        ("2024-02-01", "2024-03-01T00:00:00Z", False),
        ("2026-11-01", "2026-11-24 12:00:00", True),
    ],
)
def test_month_close_boundaries(reference: str, collected: str, expected: bool) -> None:
    assert collected_before_close(reference, collected) is expected


def test_audit_detects_divergence_without_modifying_database(tmp_path: Path) -> None:
    with sqlite3.connect(":memory:") as conn:
        conn.row_factory = sqlite3.Row
        conn.executescript("""
            CREATE TABLE indicators (id TEXT, code TEXT, slug TEXT,
                connector_config TEXT, inception_date TEXT);
            CREATE TABLE indicator_values (indicator_id TEXT, reference_date TEXT,
                value REAL, collected_at TEXT);
            INSERT INTO indicators VALUES ('id', 'IPCA', 'ipca', '{"series_id": 433}', '1980-01-01');
            INSERT INTO indicator_values VALUES ('id', '2026-10-01', 0.4, '2026-11-12 12:00:00');
        """)
        conn.execute("PRAGMA query_only = ON")
        detail = {
            "code": "IPCA",
            "values": [{"reference_date": "2026-10-01", "value": 0.4}],
            "latest": {"reference_date": "2026-10-01", "value": 0.4},
        }
        path = tmp_path / "ipca.json"
        path.write_text(json.dumps(detail))
        audit = audit_series(conn, tmp_path, "IPCA")
        assert audit.json_matches_database
        assert audit.first_stored_date != audit.configured_start
        assert audit.recent_snapshots_collected_before_close == ()
        detail["latest"]["value"] = 9.9
        path.write_text(json.dumps(detail))
        assert not audit_series(conn, tmp_path, "IPCA").json_matches_database
        assert conn.execute("SELECT value FROM indicator_values").fetchone()[0] == 0.4
