"""Decide when each indicator is worth requesting again.

Monthly series are requested only around their release date until the new
reference month arrives. Series that change during the month are refreshed
when a month closes and then weekly.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from zoneinfo import ZoneInfo

from dateutil.relativedelta import relativedelta

from pipeline.core import request_log
from pipeline.core.release_calendar import safe_date
from pipeline.db.connection import Indicator, get_last_value_date

SP_TZ = ZoneInfo("America/Sao_Paulo")

# Monthly series whose current month is published partially and updated daily.
MONTHLY_ACCUMULATED_RATES = frozenset({"CDI", "SELIC", "SELICAC"})
# Months between the reference month and its publication; default is 1.
RELEASE_LAG_MONTHS = {"IGPM": 0, "INCCM": 0, "IPCA15": 0, "IVGR": 2}

WINDOW_DAYS_BEFORE = 1
DAILY_DAYS_AFTER = 5
LATE_RETRY_DAYS = 3
# Estimated dates can be wrong, so probe weekly shortly before them.
ESTIMATE_PROBE_DAYS = 16
ROLLING_REFRESH_DAYS = 7
MONTH_CLOSE_DAYS = 3


@dataclass(frozen=True)
class Decision:
    due: bool
    reason: str
    next_check: date | None = None


@dataclass(frozen=True)
class History:
    last_success: datetime | None
    last_attempt: datetime | None


def is_rolling(indicator: Indicator) -> bool:
    return (
        indicator.code in MONTHLY_ACCUMULATED_RATES
        or indicator.frequency == "daily"
        or indicator.aggregation_mode == "compound_daily_to_monthly"
    )


def collection_history(conn: sqlite3.Connection, indicator_id: str) -> History:
    row = conn.execute(
        """
        SELECT MAX(CASE WHEN status = 'success' THEN started_at END),
               MAX(started_at)
          FROM collection_logs
         WHERE indicator_id = ? AND status IN ('success', 'error')
        """,
        (indicator_id,),
    ).fetchone()
    success, attempt = (request_log.from_utc_iso(v) if v else None for v in row)
    return History(last_success=success, last_attempt=attempt)


def release_date_for(
    conn: sqlite3.Connection, indicator: Indicator, period: date
) -> tuple[date, bool] | None:
    """(release date, is_estimate) for a reference month, or None if unknown."""
    row = conn.execute(
        "SELECT MAX(release_date) FROM release_dates "
        "WHERE indicator_id = ? AND reference_period = ?",
        (indicator.id, period.strftime("%Y-%m")),
    ).fetchone()
    if row[0]:
        return date.fromisoformat(row[0]), False
    if indicator.expected_release_day is None:
        return None
    month = period + relativedelta(months=RELEASE_LAG_MONTHS.get(indicator.code, 1))
    return safe_date(month.year, month.month, indicator.expected_release_day), True


def decide(
    conn: sqlite3.Connection, indicator: Indicator, now: datetime | None = None
) -> Decision:
    today = (now or datetime.now(tz=UTC)).astimezone(SP_TZ).date()
    history = collection_history(conn, indicator.id)
    success = history.last_success.astimezone(SP_TZ).date() if history.last_success else None
    attempt = history.last_attempt.astimezone(SP_TZ).date() if history.last_attempt else None
    last_ref = get_last_value_date(conn, indicator.id)

    if last_ref is None:
        return Decision(True, "sem dados no banco")
    if success == today:
        return Decision(False, "já coletado hoje", today + timedelta(days=1))
    if is_rolling(indicator):
        return _decide_rolling(today, success)

    period = last_ref.replace(day=1) + relativedelta(months=1)
    release = release_date_for(conn, indicator, period)
    if release is None:
        return _decide_rolling(today, success, close_window=False)
    release_date, estimated = release
    label = f"divulgação {'estimada' if estimated else 'oficial'} em {release_date:%d/%m}"
    window_start = release_date - timedelta(days=WINDOW_DAYS_BEFORE)

    if today >= window_start:
        if (today - release_date).days <= DAILY_DAYS_AFTER:
            return Decision(True, f"janela de {label}")
        if attempt is None or (today - attempt).days >= LATE_RETRY_DAYS:
            return Decision(True, f"atrasado, {label}")
        return Decision(False, f"atrasado, {label}", attempt + timedelta(days=LATE_RETRY_DAYS))

    if not estimated:
        return Decision(False, label, window_start)
    probe_start = release_date - timedelta(days=ESTIMATE_PROBE_DAYS)
    next_probe = max(probe_start, attempt + timedelta(days=ROLLING_REFRESH_DAYS) if attempt else today)
    if today >= next_probe:
        return Decision(True, f"sondagem semanal, {label}")
    return Decision(False, label, min(next_probe, window_start))


def _decide_rolling(today: date, success: date | None, *, close_window: bool = True) -> Decision:
    if success is None:
        return Decision(True, "nenhuma coleta registrada")
    # The previous month is only final from day 2 on.
    if close_window and (today.day <= MONTH_CLOSE_DAYS or success < today.replace(day=2)):
        return Decision(True, "fechamento do mês")
    if (today - success).days >= ROLLING_REFRESH_DAYS:
        return Decision(True, "atualização semanal")
    next_check = success + timedelta(days=ROLLING_REFRESH_DAYS)
    if close_window:
        next_check = min(next_check, today.replace(day=1) + relativedelta(months=1))
    return Decision(False, "atualizado nesta semana", next_check)


@dataclass(frozen=True)
class ManualCheck:
    """What to tell someone about to collect by hand."""

    needs_force: bool
    message: str


def check_manual(
    conn: sqlite3.Connection, indicator: Indicator, now: datetime | None = None
) -> ManualCheck:
    now = now or datetime.now(tz=UTC)
    history = collection_history(conn, indicator.id)
    decision = decide(conn, indicator, now)
    lines = []
    needs_force = False

    until = request_log.blocked_until(conn, indicator.connector_type, now)
    if until:
        needs_force = True
        lines.append(
            f"{indicator.connector_type} rejeitou a última requisição; "
            f"aguarde até {until.astimezone(SP_TZ):%d/%m %H:%M}."
        )
    if history.last_success:
        when = history.last_success.astimezone(SP_TZ)
        if when.date() == now.astimezone(SP_TZ).date():
            needs_force = True
            lines.append(f"Você já coletou {indicator.code} hoje, às {when:%H:%M}.")
        else:
            lines.append(f"Última coleta de {indicator.code}: {when:%d/%m %H:%M}.")
    if not decision.due:
        next_check = f"; próxima consulta em {decision.next_check:%d/%m}" if decision.next_check else ""
        lines.append(f"Sem dado novo esperado ({decision.reason}{next_check}).")

    recent = request_log.count_since(conn, indicator.connector_type, now - timedelta(days=1))
    if recent >= request_log.DAILY_REQUEST_ALERT:
        lines.append(
            f"Atenção: {recent} requisições a {indicator.connector_type} nas últimas 24h."
        )
    return ManualCheck(needs_force=needs_force, message="\n".join(lines))
