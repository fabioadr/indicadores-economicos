"""Coleta orquestrada — decide o que rodar e dispara conector + persistência.

Spec em docs/fase-01/05-pipeline.md. Erros de coleta são contidos: registramos no
collection_log e no logger, mas não propagamos para que `run_all` continue
processando os demais indicadores. A integração com o bot Telegram entra no M8.
"""

from __future__ import annotations

import json
import logging
import sqlite3
import time
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from zoneinfo import ZoneInfo

from dateutil.relativedelta import relativedelta

from pipeline.connectors.base import get_connector
from pipeline.core import collection_plan, request_log
from pipeline.core.aggregations import recompute_aggregations
from pipeline.db.connection import (
    Indicator,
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
CALENDAR_REFRESH_INTERVAL = timedelta(days=7)
INDICATOR_PAUSE_SECONDS = 1.0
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


def _can_revise_monthly_accumulation(indicator: Indicator) -> bool:
    return (
        indicator.frequency == "monthly"
        and indicator.connector_type == "bcb_sgs"
        and indicator.code in collection_plan.MONTHLY_ACCUMULATED_RATES
    )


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
    if indicator.aggregation_mode == "compound_daily_to_monthly":
        # Daily series: stepping a whole month would leave a hole in the history.
        return last + timedelta(days=1)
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
        with request_log.track(conn, triggered_by, indicator.code):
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


def _refresh_calendar(conn: sqlite3.Connection, triggered_by: str) -> None:
    """Official release dates rarely change: once a week is enough. Fail-soft."""
    try:
        from pipeline.core import release_calendar

        last = request_log.last_successful_request(conn, "ibge_calendario")
        if last and datetime.now(tz=UTC) - last < CALENDAR_REFRESH_INTERVAL:
            return
        with request_log.track(conn, triggered_by):
            release_calendar.refresh_official_dates(conn)
    except Exception:
        logger.exception("Falha ao atualizar calendário de divulgação")


def run_all(
    conn: sqlite3.Connection, triggered_by: str = "cron"
) -> list[CollectResult]:
    _refresh_calendar(conn, triggered_by)

    results: list[CollectResult] = []
    for indicator in list_active_indicators(conn):
        now = datetime.now(tz=UTC)
        decision = collection_plan.decide(conn, indicator, now)
        blocked = request_log.blocked_until(conn, indicator.connector_type, now)
        if not decision.due or blocked:
            record_skipped_collection(conn, indicator.id, triggered_by)
            logger.info(
                "skip %s (%s)",
                indicator.code,
                f"{indicator.connector_type} rejected a request" if blocked else decision.reason,
            )
            continue
        if results:
            time.sleep(INDICATOR_PAUSE_SECONDS)
        results.append(collect_single(conn, indicator, triggered_by))

    if results and triggered_by != "telegram":
        try:
            from pipeline.bot import notifications

            notifications.send_collect_success(results)
        except Exception:
            logger.exception("Falha ao notificar resumo de coleta")
    return results
