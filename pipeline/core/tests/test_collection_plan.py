"""When is an indicator worth requesting again."""

from __future__ import annotations

from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import pytest

from pipeline.core import collection_plan, request_log
from pipeline.db import connection
from pipeline.db.connection import (
    apply_pending_migrations,
    get_connection,
    get_indicator_by_code,
)

MIGRATIONS_DIR = Path(__file__).resolve().parents[2] / "db" / "migrations"


@pytest.fixture
def conn(tmp_path):
    conn = get_connection(tmp_path / "indicadores.db")
    apply_pending_migrations(conn, MIGRATIONS_DIR)
    yield conn
    conn.close()


def _noon(day: date) -> datetime:
    return datetime(day.year, day.month, day.day, 15, tzinfo=UTC)


def _value(conn, code: str, reference: str) -> None:
    indicator = get_indicator_by_code(conn, code)
    conn.execute(
        "INSERT INTO indicator_values (id, indicator_id, reference_date, value) VALUES (?, ?, ?, 1)",
        (f"{code}-{reference}", indicator.id, reference),
    )
    conn.commit()


def _collected(conn, code: str, day: date) -> None:
    indicator = get_indicator_by_code(conn, code)
    log_id = connection.start_collection_log(conn, indicator.id, "cron")
    connection.finish_collection_log(conn, log_id, "success")
    conn.execute(
        "UPDATE collection_logs SET started_at = ? WHERE id = ?",
        (request_log.to_utc_iso(_noon(day)), log_id),
    )
    conn.commit()


def _official(conn, code: str, release: str, period: str) -> None:
    indicator = get_indicator_by_code(conn, code)
    connection.upsert_release_date(
        conn, indicator.id, release_date=release, source="ibge", reference_period=period
    )


def _decide(conn, code: str, day: date) -> collection_plan.Decision:
    return collection_plan.decide(conn, get_indicator_by_code(conn, code), _noon(day))


def test_official_date_is_requested_only_around_the_release(conn):
    _value(conn, "IPCA", "2026-10-01")
    _official(conn, "IPCA", "2026-12-11", "2026-11")
    _collected(conn, "IPCA", date(2026, 11, 12))

    waiting = _decide(conn, "IPCA", date(2026, 12, 9))
    assert (waiting.due, waiting.next_check) == (False, date(2026, 12, 10))
    for day in (10, 11, 12, 16):
        assert _decide(conn, "IPCA", date(2026, 12, day)).due, day


def test_stops_once_the_new_month_arrives(conn):
    _value(conn, "IPCA", "2026-11-01")
    _official(conn, "IPCA", "2027-01-12", "2026-12")
    _collected(conn, "IPCA", date(2026, 12, 11))

    decision = _decide(conn, "IPCA", date(2026, 12, 12))

    assert (decision.due, decision.next_check) == (False, date(2027, 1, 11))


def test_late_release_backs_off(conn):
    _value(conn, "IPCA", "2026-10-01")
    _official(conn, "IPCA", "2026-12-11", "2026-11")
    _collected(conn, "IPCA", date(2026, 12, 19))

    assert not _decide(conn, "IPCA", date(2026, 12, 21)).due
    assert _decide(conn, "IPCA", date(2026, 12, 22)).due


def test_estimated_date_is_probed_weekly_before_the_window(conn):
    # POUPSAL: expected day 20, so December 20th for the November reference.
    _value(conn, "POUPSAL", "2026-10-01")
    _collected(conn, "POUPSAL", date(2026, 11, 5))

    assert not _decide(conn, "POUPSAL", date(2026, 12, 1)).due
    assert _decide(conn, "POUPSAL", date(2026, 12, 4)).due
    _collected(conn, "POUPSAL", date(2026, 12, 4))
    assert not _decide(conn, "POUPSAL", date(2026, 12, 8)).due
    assert _decide(conn, "POUPSAL", date(2026, 12, 11)).due


def test_same_month_release_lag(conn):
    indicator = get_indicator_by_code(conn, "IGPM")

    release = collection_plan.release_date_for(conn, indicator, date(2026, 12, 1))

    assert release == (date(2026, 12, 30), True)


@pytest.mark.parametrize("code", ["CDI", "SELIC", "SELICAC", "TR", "POUPREN"])
def test_rolling_series_refresh_at_month_close_then_weekly(conn, code):
    _value(conn, code, "2026-11-01")
    _collected(conn, code, date(2026, 11, 30))

    assert _decide(conn, code, date(2026, 12, 1)).due
    _collected(conn, code, date(2026, 12, 3))
    assert not _decide(conn, code, date(2026, 12, 8)).due
    assert _decide(conn, code, date(2026, 12, 10)).due


def test_never_twice_on_the_same_day(conn):
    _value(conn, "CDI", "2026-12-01")
    _collected(conn, "CDI", date(2026, 12, 1))

    assert not _decide(conn, "CDI", date(2026, 12, 1)).due


def test_manual_collection_warns_and_requires_force(conn):
    _value(conn, "IPCA", "2026-11-01")
    _collected(conn, "IPCA", date(2026, 12, 11))
    indicator = get_indicator_by_code(conn, "IPCA")

    same_day = collection_plan.check_manual(conn, indicator, _noon(date(2026, 12, 11)))
    later = collection_plan.check_manual(conn, indicator, _noon(date(2026, 12, 14)))

    assert same_day.needs_force and "já coletou IPCA hoje" in same_day.message
    assert not later.needs_force and "11/12" in later.message


def test_rejection_pauses_the_api_until_cooldown_or_success(conn):
    now = datetime.now(tz=UTC)
    insert = (
        "INSERT INTO api_requests (api, triggered_by, requested_at, outcome) "
        "VALUES ('bcb_sgs', 'cli', ?, ?)"
    )
    conn.execute(insert, (request_log.to_utc_iso(now), "rejected"))

    assert request_log.blocked_until(conn, "bcb_sgs", now)
    later = now + request_log.REJECTION_COOLDOWN + timedelta(minutes=1)
    assert request_log.blocked_until(conn, "bcb_sgs", later) is None
    conn.execute(insert, (request_log.to_utc_iso(now), "ok"))
    assert request_log.blocked_until(conn, "bcb_sgs", now) is None
