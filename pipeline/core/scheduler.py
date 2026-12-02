"""Coleta orquestrada — decide o que rodar e dispara conector + persistência.

Spec em docs/fase-01/05-pipeline.md. Erros de coleta são contidos: registramos no
collection_log e no logger, mas não propagamos para que `run_all` continue
processando os demais indicadores. A integração com o bot Telegram entra no M8.
"""

from __future__ import annotations

import json
import logging
import sqlite3
from dataclasses import dataclass
from datetime import UTC, date, datetime
from zoneinfo import ZoneInfo

from dateutil.relativedelta import relativedelta

from pipeline.connectors.base import get_connector
from pipeline.core.aggregations import recompute_aggregations
from pipeline.db.connection import (
    Indicator,
    fetch_one,
    finish_collection_log,
    get_last_value_date,
    list_active_indicators,
    record_skipped_collection,
    start_collection_log,
    update_indicator_last_collected_at,
    upsert_value,
)

logger = logging.getLogger(__name__)
SP_TZ = ZoneInfo("America/Sao_Paulo")
MONTHLY_ACCUMULATED_RATES = frozenset({"CDI", "SELIC", "SELICAC"})
REVISION_LOOKBACK_MONTHS = 24


@dataclass
class CollectResult:
    code: str
    added: int
    updated: int
    error: str | None = None

    @property
    def ok(self) -> bool:
        return self.error is None


def _parse_iso_datetime(value: str) -> datetime:
    if value.endswith("Z"):
        return datetime.fromisoformat(value[:-1]).replace(tzinfo=UTC)
    return datetime.fromisoformat(value)


def _has_value_for_month(
    conn: sqlite3.Connection, indicator_id: str, target: date
) -> bool:
    row = fetch_one(
        conn,
        """
        SELECT 1 FROM indicator_values
         WHERE indicator_id = ?
           AND substr(reference_date, 1, 7) = ?
         LIMIT 1
        """,
        (indicator_id, target.strftime("%Y-%m")),
    )
    return row is not None


def _can_revise_monthly_accumulation(indicator: Indicator) -> bool:
    return (
        indicator.frequency == "monthly"
        and indicator.connector_type == "bcb_sgs"
        and indicator.code in MONTHLY_ACCUMULATED_RATES
    )


def _has_successful_collection_today(
    conn: sqlite3.Connection, indicator_id: str, now: datetime
) -> bool:
    local_midnight = now.astimezone(SP_TZ).replace(hour=0, minute=0, second=0, microsecond=0)
    return fetch_one(
        conn,
        """
        SELECT 1 FROM collection_logs
         WHERE indicator_id = ? AND status = 'success' AND started_at >= ?
         LIMIT 1
        """,
        (indicator_id, local_midnight.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")),
    ) is not None


def should_collect(
    indicator: Indicator,
    *,
    conn: sqlite3.Connection | None = None,
    now: datetime | None = None,
) -> bool:
    """Replica a regra documentada em docs/fase-01/05-pipeline.md.

    `conn` permite consultar o valor do mês anterior e as recoletas de hoje.
    Para `daily`/`biweekly` o argumento é ignorado.
    """
    now = now or datetime.now(tz=UTC)
    if now.tzinfo is None:
        now = now.replace(tzinfo=UTC)
    revisable_monthly = _can_revise_monthly_accumulation(indicator)
    if (
        revisable_monthly
        and conn is not None
        and _has_successful_collection_today(conn, indicator.id, now)
    ):
        return False
    if indicator.last_collected_at is None:
        return True

    last = _parse_iso_datetime(indicator.last_collected_at)
    if last.tzinfo is None:
        last = last.replace(tzinfo=UTC)
    elapsed_hours = (now - last).total_seconds() / 3600

    freq = indicator.frequency
    if freq == "daily":
        return elapsed_hours >= 20
    if freq == "biweekly":
        return elapsed_hours >= 24 * 14
    if freq == "monthly":
        if revisable_monthly:
            # BCB publishes partial accumulations before the month closes.
            return last.astimezone(SP_TZ).date() < now.astimezone(SP_TZ).date()
        if elapsed_hours < 24:
            return False
        if conn is None:
            return True
        last_month_anchor = (now.date().replace(day=1) - relativedelta(months=1))
        if _has_value_for_month(conn, indicator.id, last_month_anchor):
            return elapsed_hours >= 24 * 28
        return True
    raise ValueError(f"Frequência desconhecida: {freq}")


def _next_since(
    conn: sqlite3.Connection, indicator: Indicator
) -> date | None:
    last = get_last_value_date(conn, indicator.id)
    if last is None:
        return None
    if _can_revise_monthly_accumulation(indicator):
        current_month = datetime.now(tz=SP_TZ).date().replace(day=1)
        lookback_start = current_month - relativedelta(months=REVISION_LOOKBACK_MONTHS)
        # Include the last observed month even when a long outage predates the window.
        return max(indicator.inception_date, min(last.replace(day=1), lookback_start))
    return last + relativedelta(months=1)


def _run_collection(
    conn: sqlite3.Connection,
    indicator: Indicator,
    triggered_by: str,
    *,
    since: date | None,
    skip_unchanged: bool = False,
) -> CollectResult:
    log_id = start_collection_log(conn, indicator.id, triggered_by)
    try:
        connector = get_connector(indicator.connector_type)
        config = json.loads(indicator.connector_config)
        points = connector.fetch(config, since=since)

        added = 0
        updated = 0
        with conn:
            conn.execute("BEGIN IMMEDIATE")
            for point in points:
                existed = upsert_value(conn, indicator.id, point, skip_unchanged=skip_unchanged)
                if existed is None:
                    continue
                if existed:
                    updated += 1
                else:
                    added += 1

            if added or updated:
                recompute_aggregations(conn, indicator.id)
                update_indicator_last_collected_at(
                    conn,
                    indicator.id,
                    datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
                )

            finish_collection_log(
                conn, log_id, status="success", added=added, updated=updated
            )
        logger.info(
            "collect %s ok: added=%d updated=%d (since=%s)",
            indicator.code,
            added,
            updated,
            since,
        )
        return CollectResult(code=indicator.code, added=added, updated=updated)
    except Exception as exc:  # noqa: BLE001 — fail-loud, mas não derruba o batch
        message = f"{type(exc).__name__}: {exc}"
        finish_collection_log(
            conn, log_id, status="error", error_message=message
        )
        logger.warning("collect %s falhou: %s", indicator.code, message)
        try:
            from pipeline.bot import notifications

            notifications.send_collect_error(indicator, message)
        except Exception:
            logger.exception("Falha ao notificar erro de coleta")
        return CollectResult(
            code=indicator.code, added=0, updated=0, error=message
        )


def collect_single(
    conn: sqlite3.Connection,
    indicator: Indicator,
    triggered_by: str = "cli",
) -> CollectResult:
    return _run_collection(
        conn,
        indicator,
        triggered_by,
        since=_next_since(conn, indicator),
        skip_unchanged=_can_revise_monthly_accumulation(indicator),
    )


def backfill_indicator(
    conn: sqlite3.Connection,
    indicator: Indicator,
    triggered_by: str = "backfill",
) -> CollectResult:
    # Usa inception_date para não varrer janelas vazias pré-série (ex.: SGS
    # diária desde 2012 que timeoutava em 1986–1995).
    return _run_collection(
        conn, indicator, triggered_by, since=indicator.inception_date
    )


def run_all(
    conn: sqlite3.Connection, triggered_by: str = "cron"
) -> list[CollectResult]:
    # Atualiza datas oficiais de divulgação (IBGE) — fail-soft, nunca derruba.
    try:
        from pipeline.core import release_calendar

        release_calendar.refresh_official_dates(conn)
    except Exception:
        logger.exception("Falha ao atualizar calendário de divulgação")

    results: list[CollectResult] = []
    for indicator in list_active_indicators(conn):
        if not should_collect(indicator, conn=conn):
            record_skipped_collection(conn, indicator.id, triggered_by)
            logger.info("skip %s (should_collect=False)", indicator.code)
            continue
        results.append(collect_single(conn, indicator, triggered_by))

    if results and triggered_by != "telegram":
        try:
            from pipeline.bot import notifications

            notifications.send_collect_success(results)
        except Exception:
            logger.exception("Falha ao notificar resumo de coleta")
    return results
