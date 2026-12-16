"""Single exit point for requests to the data APIs, so every attempt can be counted."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from typing import Any, Literal

import httpx

Outcome = Literal["ok", "rejected", "http_error", "transport_error"]


@dataclass(frozen=True)
class ApiRequest:
    api: str
    status_code: int | None
    outcome: Outcome


Recorder = Callable[[ApiRequest], None]

_recorder: ContextVar[Recorder | None] = ContextVar("api_request_recorder", default=None)


@contextmanager
def recording(recorder: Recorder) -> Iterator[None]:
    token = _recorder.set(recorder)
    try:
        yield
    finally:
        _recorder.reset(token)


def _record(api: str, status_code: int | None, outcome: Outcome) -> None:
    recorder = _recorder.get()
    if recorder is not None:
        recorder(ApiRequest(api=api, status_code=status_code, outcome=outcome))


def get(
    api: str,
    url: str,
    *,
    params: dict[str, Any],
    timeout: float,
    is_rejection: Callable[[httpx.Response], bool] | None = None,
) -> httpx.Response:
    try:
        response = httpx.get(url, params=params, timeout=timeout)
    except httpx.TransportError:
        _record(api, None, "transport_error")
        raise
    if is_rejection is not None and is_rejection(response):
        outcome: Outcome = "rejected"
    elif response.status_code >= 400 and response.status_code != 404:
        outcome = "http_error"
    else:
        outcome = "ok"
    _record(api, response.status_code, outcome)
    return response
