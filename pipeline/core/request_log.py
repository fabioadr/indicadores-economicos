"""How often each data API is being hit, and whether it is safe to hit it again."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from pipeline.connectors import http

APIS = ("bcb_sgs", "ibge_sidra", "ibge_calendario")
# None of the APIs publishes a request limit (docs/APIS.md). This is our own
# alert level: a full collection takes about 16 requests.
DAILY_REQUEST_ALERT = 50
REJECTION_COOLDOWN = timedelta(hours=12)


def to_utc_iso(value: datetime) -> str:
    return value.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def from_utc_iso(value: str) -> datetime:
    return datetime.fromisoformat(value)


@contextmanager
def track(
    conn: sqlite3.Connection, triggered_by: str, indicator_code: str | None = None
) -> Iterator[None]:
    """Persist every request made through `connectors.http` inside the block."""

    def save(request: http.ApiRequest) -> None:
        with conn:
            conn.execute(
                """
                INSERT INTO api_requests (
                    api, indicator_code, triggered_by, requested_at, status_code, outcome
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    request.api, indicator_code, triggered_by,
                    to_utc_iso(datetime.now(tz=UTC)), request.status_code, request.outcome,
                ),
            )

    with http.recording(save):
        yield


def count_since(conn: sqlite3.Connection, api: str, since: datetime) -> int:
    row = conn.execute(
        "SELECT COUNT(*) FROM api_requests WHERE api = ? AND requested_at >= ?",
        (api, to_utc_iso(since)),
    ).fetchone()
    return row[0]


def last_successful_request(conn: sqlite3.Connection, api: str) -> datetime | None:
    row = conn.execute(
        "SELECT MAX(requested_at) FROM api_requests WHERE api = ? AND outcome = 'ok'",
        (api,),
    ).fetchone()
    return from_utc_iso(row[0]) if row[0] else None


def blocked_until(conn: sqlite3.Connection, api: str, now: datetime) -> datetime | None:
    """End of the pause after a firewall rejection, unless a later request succeeded."""
    row = conn.execute(
        """
        SELECT requested_at, outcome FROM api_requests
         WHERE api = ? AND outcome IN ('ok', 'rejected')
         ORDER BY id DESC LIMIT 1
        """,
        (api,),
    ).fetchone()
    if row is None or row[1] != "rejected":
        return None
    until = from_utc_iso(row[0]) + REJECTION_COOLDOWN
    return until if until > now else None


@dataclass(frozen=True)
class ApiUsage:
    api: str
    last_24h: int
    last_7d: int
    last_30d: int
    rejected_30d: int

    @property
    def above_alert(self) -> bool:
        return self.last_24h > DAILY_REQUEST_ALERT


def usage(conn: sqlite3.Connection, now: datetime) -> list[ApiUsage]:
    month_ago = now - timedelta(days=30)
    result = []
    for api in APIS:
        rejected = conn.execute(
            "SELECT COUNT(*) FROM api_requests "
            "WHERE api = ? AND outcome = 'rejected' AND requested_at >= ?",
            (api, to_utc_iso(month_ago)),
        ).fetchone()[0]
        result.append(
            ApiUsage(
                api=api,
                last_24h=count_since(conn, api, now - timedelta(days=1)),
                last_7d=count_since(conn, api, now - timedelta(days=7)),
                last_30d=count_since(conn, api, month_ago),
                rejected_30d=rejected,
            )
        )
    return result
