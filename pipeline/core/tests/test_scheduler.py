"""Tests for the scheduler (M4): should_collect, collect_single, run_all."""

from __future__ import annotations

import sqlite3
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import httpx
import pytest
import respx

from pipeline.connectors.bcb import BCB_BASE_URL
from pipeline.core import scheduler
from pipeline.db import connection
from pipeline.db.connection import (
    Indicator,
    apply_pending_migrations,
    fetch_all,
    get_connection,
    get_indicator_by_code,
    list_values,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
MIGRATIONS_DIR = REPO_ROOT / "pipeline" / "db" / "migrations"


@pytest.fixture(autouse=True)
def _no_pagination_pause(monkeypatch):
    monkeypatch.setattr("pipeline.connectors.bcb.time.sleep", lambda _: None)


@pytest.fixture
def db_conn(tmp_path):
    db_path = tmp_path / "indicadores.db"
    conn = get_connection(db_path)
    apply_pending_migrations(conn, MIGRATIONS_DIR)
    yield conn
    conn.close()


def _ind(**overrides) -> Indicator:
    base = {
        "id": "i-1",
        "code": "TEST",
        "slug": "test",
        "name": "Test",
        "category": "inflacao",
        "frequency": "monthly",
        "connector_type": "bcb_sgs",
        "connector_config": '{"series_id": 999}',
        "inception_date": date(2020, 1, 1),
        "expected_release_day": 10,
        "active": True,
        "last_collected_at": None,
    }
    base.update(overrides)
    return Indicator(**base)


# ---------------------------------------------------------------------------
# should_collect
# ---------------------------------------------------------------------------


def test_should_collect_true_when_never_collected():
    assert scheduler.should_collect(_ind(last_collected_at=None)) is True


def test_should_collect_daily_threshold():
    now = datetime(2025, 1, 10, 12, 0, tzinfo=UTC)
    fresh = (now - timedelta(hours=10)).isoformat()
    stale = (now - timedelta(hours=21)).isoformat()
    assert (
        scheduler.should_collect(
            _ind(frequency="daily", last_collected_at=fresh), now=now
        )
        is False
    )
    assert (
        scheduler.should_collect(
            _ind(frequency="daily", last_collected_at=stale), now=now
        )
        is True
    )


def test_should_collect_biweekly_threshold():
    now = datetime(2025, 1, 30, 12, 0, tzinfo=UTC)
    recent = (now - timedelta(days=10)).isoformat()
    old = (now - timedelta(days=15)).isoformat()
    assert (
        scheduler.should_collect(
            _ind(frequency="biweekly", last_collected_at=recent), now=now
        )
        is False
    )
    assert (
        scheduler.should_collect(
            _ind(frequency="biweekly", last_collected_at=old), now=now
        )
        is True
    )


def test_should_collect_monthly_recent_returns_false():
    now = datetime(2025, 4, 15, 12, 0, tzinfo=UTC)
    last = (now - timedelta(hours=12)).isoformat()
    # Sem precisar de conn: <24h sempre False.
    assert (
        scheduler.should_collect(
            _ind(frequency="monthly", last_collected_at=last), now=now
        )
        is False
    )


def test_should_collect_monthly_retries_until_value_arrives(db_conn):
    db_conn.execute(
        """
        INSERT INTO indicators (
            id, code, slug, name, short_description, long_description,
            category, unit, frequency, source_name, source_url,
            connector_type, connector_config, inception_date, active,
            meta_title, meta_description
        ) VALUES (
            'mon-1', 'MON', 'mon', 'Monthly test', '.', '.',
            'inflacao', 'percent', 'monthly', 'src', 'http://x',
            'bcb_sgs', '{}', '2020-01-01', 1, 't', 'd'
        )
        """
    )
    db_conn.commit()

    indicator = get_indicator_by_code(db_conn, "MON")
    now = datetime(2025, 4, 15, 12, 0, tzinfo=UTC)
    last = (now - timedelta(days=2)).isoformat()
    indicator.last_collected_at = last

    # Sem o valor de março/2025 → re-tenta hoje.
    assert scheduler.should_collect(indicator, conn=db_conn, now=now) is True

    # Insere o valor do mês anterior → só re-coleta após 28 dias.
    db_conn.execute(
        """
        INSERT INTO indicator_values (id, indicator_id, reference_date, value)
        VALUES ('v-1', 'mon-1', '2025-03-01', 0.4)
        """
    )
    db_conn.commit()
    assert scheduler.should_collect(indicator, conn=db_conn, now=now) is False

    far_future = now + timedelta(days=30)
    assert (
        scheduler.should_collect(indicator, conn=db_conn, now=far_future) is True
    )


@pytest.mark.parametrize("code", ["CDI", "SELIC", "SELICAC"])
def test_revisable_monthly_rates_collect_on_first_local_day_after_close(db_conn, code):
    indicator = get_indicator_by_code(db_conn, code)
    indicator.last_collected_at = "2026-11-30T23:00:00Z"
    before_close = datetime(2026, 12, 1, 2, tzinfo=UTC)
    after_close = datetime(2026, 12, 1, 10, tzinfo=UTC)

    assert not scheduler.should_collect(indicator, conn=db_conn, now=before_close)
    assert scheduler.should_collect(indicator, conn=db_conn, now=after_close)


# ---------------------------------------------------------------------------
# collect_single / backfill_indicator / run_all
# ---------------------------------------------------------------------------


SERIES_ID = 433
SERIES_URL = BCB_BASE_URL.format(series_id=SERIES_ID)


def _seed_indicator(conn, *, code="X1", series_id=SERIES_ID, indicator_id=None):
    """Insere um indicador de teste limpo (sem colisão com os seeds da Fase 1).

    Apaga eventual indicador com o mesmo `code` para tornar a fixture robusta
    a re-execuções dentro do mesmo banco.
    """
    indicator_id = indicator_id or f"id-{code}"
    conn.execute("DELETE FROM indicators WHERE code = ?", (code,))
    conn.execute(
        """
        INSERT INTO indicators (
            id, code, slug, name, short_description, long_description,
            category, unit, frequency, source_name, source_url,
            connector_type, connector_config, inception_date, active,
            meta_title, meta_description, expected_release_day
        ) VALUES (?, ?, ?, ?, '.', '.', 'inflacao', 'percent', 'monthly',
                  'src', 'http://x', 'bcb_sgs', ?, '2024-01-01', 1, 't', 'd', 10)
        """,
        (indicator_id, code, code.lower(), code, f'{{"series_id": {series_id}}}'),
    )
    conn.commit()
    return get_indicator_by_code(conn, code)


@respx.mock
def test_collect_single_persists_and_recomputes_aggregations(db_conn):
    indicator = _seed_indicator(db_conn)
    payload = [
        {"data": "01/01/2024", "valor": "0.50"},
        {"data": "01/02/2024", "valor": "0.30"},
        {"data": "01/03/2024", "valor": "0.40"},
    ]
    respx.get(SERIES_URL).mock(return_value=httpx.Response(200, json=payload))

    result = scheduler.collect_single(db_conn, indicator, triggered_by="cli")

    assert result.ok
    assert result.added == 3
    assert result.updated == 0

    rows = list_values(db_conn, indicator.id)
    assert len(rows) == 3
    # Agregações foram computadas (ytd não-nulo a partir do primeiro mês).
    assert all(r.ytd is not None for r in rows)
    assert rows[-1].since_inception == pytest.approx(((1.005 * 1.003 * 1.004) - 1) * 100)

    refreshed = get_indicator_by_code(db_conn, "X1")
    assert refreshed.last_collected_at is not None

    log_rows = fetch_all(db_conn, "SELECT status, records_added FROM collection_logs")
    assert len(log_rows) == 1
    assert log_rows[0]["status"] == "success"
    assert log_rows[0]["records_added"] == 3


@respx.mock
def test_collect_single_idempotent_second_run(db_conn):
    indicator = _seed_indicator(db_conn)
    payload = [{"data": "01/01/2024", "valor": "0.50"}]
    respx.get(SERIES_URL).mock(return_value=httpx.Response(200, json=payload))

    first = scheduler.collect_single(db_conn, indicator, triggered_by="cli")
    assert first.added == 1

    # Segunda execução: get_last_value_date avança o `since`, e o BCB devolve nada novo.
    route = respx.get(SERIES_URL).mock(return_value=httpx.Response(200, json=[]))
    refreshed = get_indicator_by_code(db_conn, "X1")
    second = scheduler.collect_single(db_conn, refreshed, triggered_by="cli")
    assert second.added == 0
    assert second.updated == 0
    assert second.ok
    assert route.calls.last.request.url.params["dataInicial"] == "01/02/2024"


@pytest.mark.parametrize(("code", "series_id"), [("CDI", 4391), ("SELIC", 4189), ("SELICAC", 4390)])
@respx.mock
def test_collect_single_revises_recent_months_and_skips_unchanged_points(
    db_conn, monkeypatch, code, series_id
):
    class DecemberDatetime(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 12, 2, 10, tzinfo=UTC).astimezone(tz)

    monkeypatch.setattr(scheduler, "datetime", DecemberDatetime)
    monkeypatch.setattr(connection, "_utc_now_iso", lambda: "2026-12-02T10:00:00Z")
    indicator = get_indicator_by_code(db_conn, code)
    url = BCB_BASE_URL.format(series_id=series_id)
    initial_payload = [
        {"data": "01/12/2024", "valor": "0.80"},
        {"data": "01/10/2026", "valor": "0.82"},
        {"data": "01/11/2026", "valor": "0.52"},
    ]
    respx.get(url).mock(return_value=httpx.Response(200, json=initial_payload))
    first = scheduler.collect_single(db_conn, indicator)
    assert (first.added, first.updated) == (3, 0)
    initial_values = list_values(db_conn, indicator.id)

    revised_payload = [
        initial_payload[0],
        {"data": "01/10/2026", "valor": "1.01"},
        {"data": "01/11/2026", "valor": "1.12"},
        {"data": "01/12/2026", "valor": "0.20"},
    ]
    route = respx.get(url).mock(return_value=httpx.Response(200, json=revised_payload))
    second = scheduler.collect_single(db_conn, indicator)
    assert (second.added, second.updated) == (1, 2)
    assert route.calls.last.request.url.params["dataInicial"] == "01/12/2024"
    values = list_values(db_conn, indicator.id)
    assert [(value.reference_date, value.value) for value in values] == [
        (date(2024, 12, 1), 0.80),
        (date(2026, 10, 1), 1.01),
        (date(2026, 11, 1), 1.12),
        (date(2026, 12, 1), 0.20),
    ]
    assert [value.id for value in values[:3]] == [value.id for value in initial_values]
    if code != "SELIC":
        assert values[2].ytd == pytest.approx((1.0101 * 1.0112 - 1) * 100)

    last_collected = get_indicator_by_code(db_conn, code).last_collected_at
    monkeypatch.setattr(connection, "_utc_now_iso", lambda: "2026-12-03T10:00:00Z")
    third = scheduler.collect_single(db_conn, indicator)
    assert third.ok and (third.added, third.updated) == (0, 0)
    assert list_values(db_conn, indicator.id) == values
    assert get_indicator_by_code(db_conn, code).last_collected_at == last_collected
    indicator = get_indicator_by_code(db_conn, code)
    assert not scheduler.should_collect(
        indicator, conn=db_conn, now=datetime(2026, 12, 3, 11, tzinfo=UTC)
    )
    assert scheduler.should_collect(
        indicator, conn=db_conn, now=datetime(2026, 12, 4, 11, tzinfo=UTC)
    )


@respx.mock
def test_collect_single_can_retry_revision_after_aggregation_failure(db_conn, monkeypatch):
    indicator = get_indicator_by_code(db_conn, "CDI")
    url = BCB_BASE_URL.format(series_id=4391)
    initial_payload = [{"data": "01/11/2026", "valor": "0.52"}]
    respx.get(url).mock(return_value=httpx.Response(200, json=initial_payload))
    assert scheduler.collect_single(db_conn, indicator).ok
    initial_values = list_values(db_conn, indicator.id)
    last_collected = get_indicator_by_code(db_conn, "CDI").last_collected_at

    revised_payload = [{"data": "01/11/2026", "valor": "1.12"}]
    respx.get(url).mock(return_value=httpx.Response(200, json=revised_payload))

    def fail_aggregation(_conn, _indicator_id):
        raise RuntimeError("aggregation failed")

    with monkeypatch.context() as patch:
        patch.setattr(scheduler, "recompute_aggregations", fail_aggregation)
        patch.setattr("pipeline.bot.notifications.send_collect_error", lambda *_: None)
        assert not scheduler.collect_single(db_conn, indicator).ok

    assert list_values(db_conn, indicator.id) == initial_values
    assert get_indicator_by_code(db_conn, "CDI").last_collected_at == last_collected
    retried = scheduler.collect_single(db_conn, indicator)
    assert retried.ok and (retried.added, retried.updated) == (0, 1)
    assert list_values(db_conn, indicator.id)[0].value == 1.12


@respx.mock
def test_collect_single_handles_fetch_error(db_conn):
    indicator = _seed_indicator(db_conn)
    respx.get(SERIES_URL).mock(return_value=httpx.Response(500, text="boom"))

    result = scheduler.collect_single(db_conn, indicator, triggered_by="cli")

    assert not result.ok
    assert "FetchError" in (result.error or "")
    refreshed = get_indicator_by_code(db_conn, "X1")
    assert refreshed.last_collected_at is None  # não atualizou em caso de erro

    log_rows = fetch_all(db_conn, "SELECT status, error_message FROM collection_logs")
    assert log_rows[0]["status"] == "error"
    assert log_rows[0]["error_message"]


@respx.mock
def test_run_all_skips_recently_collected(db_conn):
    # Limpa os indicadores semeados pelas migrations para isolar o teste.
    db_conn.execute("DELETE FROM indicators")
    db_conn.commit()

    fresh = _seed_indicator(db_conn, code="A", series_id=111, indicator_id="A-1")
    stale = _seed_indicator(db_conn, code="B", series_id=222, indicator_id="B-1")

    # `fresh` foi coletado há 1 hora → should_collect=False (monthly < 24h).
    db_conn.execute(
        "UPDATE indicators SET last_collected_at = ? WHERE id = ?",
        (
            (datetime.now(tz=UTC) - timedelta(hours=1)).isoformat(),
            fresh.id,
        ),
    )
    db_conn.commit()

    respx.get(BCB_BASE_URL.format(series_id=222)).mock(
        return_value=httpx.Response(
            200, json=[{"data": "01/01/2024", "valor": "0.10"}]
        )
    )

    results = scheduler.run_all(db_conn, triggered_by="cron")

    # Apenas B foi coletado. A virou skipped (não aparece em results).
    codes = [r.code for r in results]
    assert codes == ["B"]

    log_rows = fetch_all(
        db_conn,
        "SELECT indicator_id, status FROM collection_logs ORDER BY started_at",
    )
    statuses = {(r["indicator_id"], r["status"]) for r in log_rows}
    assert (fresh.id, "skipped") in statuses
    assert (stale.id, "success") in statuses


@pytest.mark.parametrize("existing_history", [False, True])
@respx.mock
def test_backfill_starts_at_indicator_inception(
    db_conn: sqlite3.Connection, existing_history: bool
) -> None:
    indicator = _seed_indicator(db_conn)
    if existing_history:
        respx.get(SERIES_URL).mock(
            return_value=httpx.Response(
                200, json=[{"data": "01/02/2024", "valor": "0.20"}]
            )
        )
        initial = scheduler.collect_single(db_conn, indicator, triggered_by="cli")
        assert initial.ok
        assert initial.added == 1

    calls: list[dict[str, str]] = []
    payload = [
        {"data": "01/01/2024", "valor": "0.30"},
        {"data": "01/02/2024", "valor": "0.40"},
    ]

    def _record(request: httpx.Request) -> httpx.Response:
        calls.append(dict(request.url.params))
        return httpx.Response(200, json=payload)

    respx.get(SERIES_URL).mock(side_effect=_record)

    result = scheduler.backfill_indicator(db_conn, indicator, triggered_by="backfill")

    assert result.ok
    assert result.added == (1 if existing_history else 2)
    assert result.updated == (1 if existing_history else 0)
    assert calls, "Expected at least one HTTP request"
    assert calls[0]["dataInicial"] == indicator.inception_date.strftime("%d/%m/%Y")

    values = list_values(db_conn, indicator.id)
    assert [(point.reference_date.isoformat(), point.value) for point in values] == [
        ("2024-01-01", 0.30),
        ("2024-02-01", 0.40),
    ]
    assert values[-1].since_inception == pytest.approx(((1.003 * 1.004) - 1) * 100)

    calls.clear()
    repeated = scheduler.backfill_indicator(db_conn, indicator, triggered_by="backfill")
    assert repeated.ok
    assert repeated.added == 0
    assert repeated.updated == 2
    assert calls[0]["dataInicial"] == indicator.inception_date.strftime("%d/%m/%Y")
    assert len(list_values(db_conn, indicator.id)) == 2

    log_rows = fetch_all(
        db_conn,
        "SELECT status FROM collection_logs WHERE triggered_by = 'backfill'",
    )
    assert len(log_rows) == 2
    assert all(row["status"] == "success" for row in log_rows)
