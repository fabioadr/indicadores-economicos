from __future__ import annotations

import asyncio
import io
import logging
import sys
from collections.abc import Iterator
from datetime import date
from pathlib import Path
from types import SimpleNamespace

import httpx
import pytest
from telegram.error import InvalidToken

from pipeline import config
from pipeline.bot import __main__ as bot_main

_TOKEN = "123456:fake-telegram-token"


@pytest.fixture
def log_outputs(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> Iterator[tuple[Path, io.StringIO]]:
    root = logging.getLogger()
    previous_level = root.level
    previous_handlers = root.handlers[:]
    monkeypatch.setattr(config, "_logging_configured", False)
    monkeypatch.setattr(config, "LOGS_DIR", tmp_path)
    monkeypatch.setattr(config, "TELEGRAM_BOT_TOKEN", _TOKEN)
    stderr = io.StringIO()
    with monkeypatch.context() as capture:
        capture.setattr(sys, "stderr", stderr)
        config.setup_logging("DEBUG")
    try:
        yield tmp_path / f"{date.today().isoformat()}.log", stderr
    finally:
        for handler in root.handlers[:]:
            if handler not in previous_handlers:
                root.removeHandler(handler)
                handler.close()
        root.setLevel(previous_level)


def test_http_logs_redact_telegram_urls_and_preserve_diagnostics(
    log_outputs: tuple[Path, io.StringIO],
) -> None:
    transport = httpx.MockTransport(lambda request: httpx.Response(200))

    with httpx.Client(transport=transport) as client:
        client.post(f"https://api.telegram.org/bot{_TOKEN}/sendMessage")
        client.get("https://example.org/botany")

    async def get_updates() -> None:
        async with httpx.AsyncClient(transport=transport) as client:
            await client.post(f"https://api.telegram.org/bot{_TOKEN}/getUpdates")

    asyncio.run(get_updates())
    logging.getLogger("telegram.Bot").debug(
        "Set Bot API File URL: https://api.telegram.org/file/bot%s", "old-fake-token"
    )

    log_file, stderr = log_outputs
    for output in (log_file.read_text(encoding="utf-8"), stderr.getvalue()):
        assert _TOKEN not in output
        assert "old-fake-token" not in output
        assert 'POST https://api.telegram.org/bot[REDACTED]/sendMessage "HTTP/1.1 200 OK"' in output
        assert 'POST https://api.telegram.org/bot[REDACTED]/getUpdates "HTTP/1.1 200 OK"' in output
        assert "GET https://example.org/botany" in output
        assert "https://api.telegram.org/file/bot[REDACTED]" in output


def test_bot_startup_masks_chained_exception_and_exits_nonzero(
    log_outputs: tuple[Path, io.StringIO], monkeypatch: pytest.MonkeyPatch
) -> None:
    encoded_token = _TOKEN.replace(":", "%3a")

    def run_polling() -> None:
        try:
            raise httpx.ConnectError(f"HTTP request failed for credential {encoded_token}")
        except httpx.ConnectError as exc:
            raise InvalidToken(f"The token `{_TOKEN}` was rejected by the server.") from exc

    monkeypatch.setattr(bot_main, "_apply_pending_migrations", lambda: None)
    monkeypatch.setattr(bot_main, "build_application", lambda: SimpleNamespace(run_polling=run_polling))

    with pytest.raises(SystemExit) as exc_info:
        bot_main.main()

    assert exc_info.value.code == 1
    assert exc_info.value.__suppress_context__
    log_file, stderr = log_outputs
    for output in (log_file.read_text(encoding="utf-8"), stderr.getvalue()):
        assert _TOKEN not in output
        assert encoded_token not in output
        assert "Traceback" in output
        assert "ConnectError: HTTP request failed for credential [REDACTED]" in output
        assert "InvalidToken: The token `[REDACTED]` was rejected by the server." in output
