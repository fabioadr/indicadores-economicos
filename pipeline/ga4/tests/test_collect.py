from __future__ import annotations

import asyncio
import json
import sqlite3
from contextlib import closing
from datetime import date
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from pipeline.ga4 import collect

DAY = date(2026, 11, 24)


def test_refresh_rolls_back_all_tables_on_duplicate() -> None:
    with closing(sqlite3.connect(":memory:")) as conn:
        migration = collect.ROOT / "pipeline/db/migrations/011_ga4_daily.sql"
        conn.executescript(migration.read_text())
        batches = {spec.table: [] for spec in collect.REPORTS}
        batches["ga4_site_daily"] = [(str(DAY), 1, 1, 1, 1, 1, 3, 10)]
        batches["ga4_event_daily"] = [(str(DAY), "page_view", 1, 1)]
        collect.replace_window(conn, DAY, DAY, batches)
        collect.replace_window(conn, DAY, DAY, batches)
        assert conn.execute("SELECT count(*) FROM ga4_sync_log").fetchone() == (1,)
        batches["ga4_site_daily"] = []
        batches["ga4_event_daily"] *= 2
        with pytest.raises(sqlite3.IntegrityError):
            collect.replace_window(conn, DAY, DAY, batches)
        assert conn.execute("SELECT views FROM ga4_site_daily").fetchall() == [(1,)]
        batches["ga4_event_daily"] = []
        collect.replace_window(conn, DAY, DAY, batches)
        assert conn.execute("SELECT count(*) FROM ga4_event_daily").fetchone() == (0,)


def test_short_second_page_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(collect, "PAGE_SIZE", 1)
    spec = collect.REPORTS[-1]
    page = {
        "metadata": {"time_zone": collect.TIME_ZONE},
        "dimension_headers": [{"name": n} for n in spec.dimensions],
        "metric_headers": [{"name": n} for n in spec.metrics],
        "row_count": 2,
        "rows": [
            {
                "dimension_values": [{"value": "20261124"}, {"value": "page_view"}],
                "metric_values": [{"value": "3"}, {"value": "1"}],
            }
        ],
    }

    def response(data: dict) -> SimpleNamespace:
        return SimpleNamespace(
            isError=False, content=[SimpleNamespace(text=json.dumps(data))]
        )

    session = AsyncMock()
    session.call_tool.side_effect = [response(page), response({**page, "rows": []})]
    with pytest.raises(ValueError, match="Paginação"):
        asyncio.run(collect.fetch(session, spec, DAY, DAY))
    assert [call.args[1]["offset"] for call in session.call_tool.await_args_list] == [
        0,
        1,
    ]
