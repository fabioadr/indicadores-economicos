"""Generate site/data/*.json + site/public/charts/*.png from SQLite.

Spec: docs/fase-01/05-pipeline.md.

Charts are regenerated when a series has changed since its last build or when
an asset is missing. Indicator JSONs are refreshed on either kind of rebuild
or when they lack the expected chart links.
"""

from __future__ import annotations

import json
import logging
import sqlite3
import subprocess
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from pipeline import config
from pipeline.config_groups import INDICATOR_GROUPS, group_codes
from pipeline.core import charts, comparison_charts, release_calendar, wage
from pipeline.db.connection import (
    Indicator,
    IndicatorValue,
    finish_build_log,
    get_next_official_release_dates,
    list_active_indicators,
    list_values,
    start_build_log,
    update_build_log_commit,
    update_indicator_last_built_at,
)

logger = logging.getLogger(__name__)

CATEGORY_LABELS = {
    "inflacao": "Inflação",
    "juros": "Juros",
    "correcao_monetaria": "Correção Monetária",
    "construcao_civil": "Construção Civil",
    "poupanca": "Poupança",
    "mercado_imobiliario": "Mercado Imobiliário",
    "trabalho": "Trabalho",
}

SP_TZ = ZoneInfo("America/Sao_Paulo")


@dataclass
class BuildResult:
    status: str  # "success" | "no_changes" | "error"
    changed: list[str]
    files_generated: int
    log_id: str | None


@dataclass
class DeployResult:
    status: str  # "success" | "no_changes" | "error"
    commit_sha: str | None = None
    files_changed: list[str] = field(default_factory=list)
    pushed: bool = False


DEPLOY_PATHS = ("site/data", "site/public/charts", "data/indicadores.db")


def _now_sp_iso() -> str:
    ts = datetime.now(tz=SP_TZ).strftime("%Y-%m-%dT%H:%M:%S%z")
    return ts[:-2] + ":" + ts[-2:]


def _value_full_dict(v: IndicatorValue) -> dict:
    return {
        "reference_date": v.reference_date.isoformat(),
        "value": v.value,
        "ytd": v.ytd,
        "last_12m": v.last_12m,
        "last_24m": v.last_24m,
        "since_inception": v.since_inception,
    }


def _latest_index(v: IndicatorValue) -> dict:
    return {
        "reference_date": v.reference_date.isoformat(),
        "value": v.value,
        "ytd": v.ytd,
        "last_12m": v.last_12m,
    }


def _latest_detail(v: IndicatorValue) -> dict:
    return {
        "reference_date": v.reference_date.isoformat(),
        "value": v.value,
        "ytd": v.ytd,
        "last_12m": v.last_12m,
        "last_24m": v.last_24m,
    }


def _parse_iso(ts: str) -> datetime:
    # Keep Z as a UTC offset marker and reject it as a date/time separator.
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))  # noqa: FURB162


def needs_rebuild(ind: Indicator) -> bool:
    if ind.last_built_at is None:
        return True
    if ind.last_collected_at is None:
        return False
    return _parse_iso(ind.last_collected_at) > _parse_iso(ind.last_built_at)


def _build_categories(indicators: list[Indicator]) -> dict:
    grouped: dict[str, list[str]] = defaultdict(list)
    for ind in indicators:
        grouped[ind.category].append(ind.slug)

    out: dict[str, dict] = {}
    for cat, slugs in grouped.items():
        out[cat] = {
            "label": CATEGORY_LABELS.get(cat, cat),
            "indicators": sorted(slugs),
        }
    return out


def write_groups_index(
    conn: sqlite3.Connection,
    groups: list[dict],
    out_dir: Path,
    generated_at: str,
    charts_url_prefix: str,
) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = comparison_charts.build_groups_payload(
        conn, groups, generated_at, charts_url_prefix=charts_url_prefix,
    )
    out_path = out_dir / "groups.json"
    out_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return out_path


def _has_group_chart_links(path: Path, groups: list[dict], url_prefix: str) -> bool:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, UnicodeDecodeError, json.JSONDecodeError):
        return False
    existing = payload.get("groups") if isinstance(payload, dict) else None
    if not isinstance(existing, list) or len(existing) != len(groups):
        return False

    for entry, group in zip(existing, groups, strict=True):
        if not isinstance(entry, dict) or entry.get("slug") != group["slug"]:
            return False
        links = comparison_charts.group_chart_links(group, url_prefix)
        if any(entry.get(key) != links.get(key) for key in ("chart", "localized_charts")):
            return False
    return True


def _write_comparison_charts(
    conn: sqlite3.Connection, groups: list[dict], changed_codes: set[str], charts_dir: Path,
) -> int:
    files_generated = 0
    for group in groups:
        series_changed = bool(changed_codes.intersection(group_codes(group)))
        paths: dict[charts.ChartLocale, Path] = {}
        for locale, filename in comparison_charts.group_chart_files(group).items():
            path = charts_dir / filename
            if series_changed or not path.is_file():
                paths[locale] = path
        if paths:
            comparison_charts.generate_comparison_charts(conn, group, paths)
            files_generated += len(paths)
            for path in paths.values():
                logger.info("build: comparison chart %s", path)
    return files_generated


def write_indicators_index(
    indicators: list[Indicator],
    latest_by_id: dict[str, IndicatorValue | None],
    next_by_id: dict[str, dict | None],
    out_dir: Path,
    generated_at: str,
) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": generated_at,
        "categories": _build_categories(indicators),
        "indicators": [
            {
                "code": ind.code,
                "slug": ind.slug,
                "name": ind.name,
                "category": ind.category,
                "unit": ind.unit,
                "frequency": ind.frequency,
                "latest": (
                    _latest_index(latest_by_id[ind.id])
                    if latest_by_id.get(ind.id) is not None
                    else None
                ),
                "last_collected_at": ind.last_collected_at,
                "next_release": next_by_id.get(ind.id),
            }
            for ind in indicators
        ],
    }
    out_path = out_dir / "indicators.json"
    out_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return out_path


def write_indicator_detail(
    ind: Indicator,
    values: list[IndicatorValue],
    out_dir: Path,
    charts_url_prefix: str,
    last_built_at: str,
    next_release: dict | None = None,
    *,
    year: int | None = None,
) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    latest = values[-1] if values else None
    chart_files = _indicator_chart_files(ind.slug, year if year is not None else _current_year())
    chart_urls = _indicator_chart_urls(chart_files, charts_url_prefix)
    payload = {
        "code": ind.code,
        "slug": ind.slug,
        "name": ind.name,
        "short_description": ind.short_description,
        "long_description": ind.long_description,
        "category": ind.category,
        "unit": ind.unit,
        "frequency": ind.frequency,
        "source": {
            "name": ind.source_name,
            "url": ind.source_url,
        },
        "meta": {
            "title": ind.meta_title,
            "description": ind.meta_description,
        },
        "latest": _latest_detail(latest) if latest else None,
        "values": [_value_full_dict(v) for v in values],
        "charts": chart_urls["pt-BR"],
        "localized_charts": {"en": chart_urls["en"]},
        "last_collected_at": ind.last_collected_at,
        "next_release": next_release,
        "last_built_at": last_built_at,
    }
    if ind.code == "SALMIN" and values:
        payload["steps"] = wage.derive_steps(values)
        payload["highlights"] = wage.derive_highlights(values)
    out_path = out_dir / f"{ind.slug}.json"
    out_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return out_path


def _current_year() -> int:
    return datetime.now(tz=SP_TZ).year


def _indicator_chart_files(slug: str, year: int) -> dict[charts.ChartLocale, tuple[str, str]]:
    current_year = f"{slug}-{year}.png"
    history = f"{slug}-history.png"
    return {
        "pt-BR": (current_year, history),
        "en": (f"en/{current_year}", f"en/{history}"),
    }


def _indicator_chart_urls(
    chart_files: dict[charts.ChartLocale, tuple[str, str]], url_prefix: str,
) -> dict[charts.ChartLocale, dict[str, str]]:
    return {
        locale: {
            "current_year": f"{url_prefix}/{current_year}",
            "history": f"{url_prefix}/{history}",
        }
        for locale, (current_year, history) in chart_files.items()
    }


def _has_indicator_chart_urls(
    path: Path, chart_files: dict[charts.ChartLocale, tuple[str, str]], url_prefix: str,
) -> bool:
    try:
        detail = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, UnicodeDecodeError, json.JSONDecodeError):
        return False
    if not isinstance(detail, dict):
        return False

    urls = _indicator_chart_urls(chart_files, url_prefix)
    return (
        detail.get("charts") == urls["pt-BR"]
        and detail.get("localized_charts") == {"en": urls["en"]}
    )


def _today_sp() -> date:
    return datetime.now(tz=SP_TZ).date()


def _compute_next_by_id(
    conn: sqlite3.Connection,
    indicators: list[Indicator],
    latest_by_id: dict[str, IndicatorValue | None],
    today: date,
) -> dict[str, dict | None]:
    """Resolve a próxima divulgação (oficial ou estimada) por indicador."""
    official = get_next_official_release_dates(conn, today)
    out: dict[str, dict | None] = {}
    for ind in indicators:
        latest = latest_by_id.get(ind.id)
        latest_ref = latest.reference_date if latest is not None else None
        out[ind.id] = release_calendar.next_release_for(
            ind, official, latest_ref, today
        )
    return out


def write_calendar_index(
    indicators: list[Indicator],
    latest_by_id: dict[str, IndicatorValue | None],
    next_by_id: dict[str, dict | None],
    out_dir: Path,
    generated_at: str,
) -> Path:
    """Escreve site/data/calendar.json ordenado pela próxima divulgação."""
    out_dir.mkdir(parents=True, exist_ok=True)
    entries: list[dict] = []
    for ind in indicators:
        nr = next_by_id.get(ind.id)
        if nr is None:
            continue
        latest = latest_by_id.get(ind.id)
        entries.append(
            {
                "code": ind.code,
                "slug": ind.slug,
                "name": ind.name,
                "category": ind.category,
                "frequency": ind.frequency,
                "reference_date": (
                    latest.reference_date.isoformat() if latest is not None else None
                ),
                "last_collected_at": ind.last_collected_at,
                "next_release": nr,
            }
        )
    entries.sort(key=lambda e: e["next_release"]["date"])
    payload = {"generated_at": generated_at, "calendar": entries}
    out_path = out_dir / "calendar.json"
    out_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return out_path


def build(
    conn: sqlite3.Connection,
    *,
    triggered_by: str = "cli",
    site_data_dir: Path | None = None,
    site_charts_dir: Path | None = None,
    charts_url_prefix: str = "/charts",
) -> BuildResult:
    data_dir = site_data_dir or config.SITE_DATA_DIR
    charts_dir = site_charts_dir or config.SITE_CHARTS_DIR

    log_id = start_build_log(conn, triggered_by)
    try:
        indicators = list_active_indicators(conn)
        if not indicators:
            finish_build_log(
                conn, log_id, status="no_changes",
                indicators_updated=[], files_generated=0,
            )
            return BuildResult("no_changes", [], 0, log_id)

        year = _current_year()
        changed_series = {ind.code for ind in indicators if needs_rebuild(ind)}
        chart_files = {ind.id: _indicator_chart_files(ind.slug, year) for ind in indicators}
        changed = [
            ind for ind in indicators
            if ind.code in changed_series or any(
                not (charts_dir / filename).is_file()
                for filenames in chart_files[ind.id].values()
                for filename in filenames
            ) or not _has_indicator_chart_urls(
                data_dir / f"{ind.slug}.json", chart_files[ind.id], charts_url_prefix,
            )
        ]
        if not changed:
            no_change_files = _write_comparison_charts(conn, INDICATOR_GROUPS, set(), charts_dir)
            groups_path = data_dir / "groups.json"
            if not _has_group_chart_links(groups_path, INDICATOR_GROUPS, charts_url_prefix):
                generated_at = _now_sp_iso()
                write_groups_index(
                    conn, INDICATOR_GROUPS, data_dir, generated_at,
                    charts_url_prefix,
                )
                no_change_files += 1
                logger.info("build: wrote %s (no_changes path)", groups_path)

            calendar_path = data_dir / "calendar.json"
            if not calendar_path.exists():
                today = _today_sp()
                latest_by_id = {
                    ind.id: (
                        list_values(conn, ind.id, order="desc")[:1] or [None]
                    )[0]
                    for ind in indicators
                }
                next_by_id = _compute_next_by_id(
                    conn, indicators, latest_by_id, today
                )
                write_calendar_index(
                    indicators, latest_by_id, next_by_id, data_dir, _now_sp_iso()
                )
                no_change_files += 1
                logger.info("build: wrote %s (no_changes path)", calendar_path)

            finish_build_log(
                conn, log_id, status="no_changes",
                indicators_updated=[], files_generated=no_change_files,
            )
            logger.info("build: no indicators need rebuild")
            return BuildResult("no_changes", [], no_change_files, log_id)

        generated_at = _now_sp_iso()
        today = _today_sp()

        values_by_id: dict[str, list[IndicatorValue]] = {
            ind.id: list_values(conn, ind.id, order="asc") for ind in indicators
        }
        latest_by_id: dict[str, IndicatorValue | None] = {
            ind.id: (values_by_id[ind.id][-1] if values_by_id[ind.id] else None)
            for ind in indicators
        }
        next_by_id = _compute_next_by_id(conn, indicators, latest_by_id, today)

        files_generated = 0

        index_path = write_indicators_index(
            indicators, latest_by_id, next_by_id, data_dir, generated_at
        )
        files_generated += 1
        logger.info("build: wrote %s", index_path)

        for ind in indicators:
            detail_path = write_indicator_detail(
                ind,
                values_by_id[ind.id],
                data_dir,
                charts_url_prefix,
                generated_at,
                next_release=next_by_id.get(ind.id),
                year=year,
            )
            files_generated += 1
            logger.info("build: wrote %s", detail_path)

        calendar_path = write_calendar_index(
            indicators, latest_by_id, next_by_id, data_dir, generated_at
        )
        files_generated += 1
        logger.info("build: wrote %s", calendar_path)

        for ind in changed:
            vals = values_by_id[ind.id]
            for locale, (current_year, history) in chart_files[ind.id].items():
                cy_path = charts_dir / current_year
                hi_path = charts_dir / history
                if ind.code in changed_series or not cy_path.is_file():
                    charts.generate_chart_current_year(
                        vals, ind.category, year, cy_path,
                        aggregation_mode=ind.aggregation_mode,
                        unit=ind.unit,
                        locale=locale,
                    )
                    files_generated += 1
                    logger.info("build: chart %s", cy_path)
                if ind.code in changed_series or not hi_path.is_file():
                    charts.generate_chart_history(
                        vals, ind.category, hi_path,
                        aggregation_mode=ind.aggregation_mode,
                        unit=ind.unit,
                        locale=locale,
                    )
                    files_generated += 1
                    logger.info("build: chart %s", hi_path)
        files_generated += _write_comparison_charts(conn, INDICATOR_GROUPS, changed_series, charts_dir)
        groups_path = write_groups_index(
            conn, INDICATOR_GROUPS, data_dir, generated_at, charts_url_prefix,
        )
        files_generated += 1
        logger.info("build: wrote %s", groups_path)

        for ind in changed:
            update_indicator_last_built_at(conn, ind.id, generated_at)
        changed_codes = [ind.code for ind in changed]
        finish_build_log(
            conn, log_id, status="success",
            indicators_updated=changed_codes,
            files_generated=files_generated,
        )
        result = BuildResult("success", changed_codes, files_generated, log_id)
        if triggered_by != "telegram":
            try:
                from pipeline.bot import notifications

                notifications.send_build_success(result)
            except Exception:
                logger.exception("Falha ao notificar sucesso de build")
        return result
    except Exception as exc:
        logger.exception("build failed")
        finish_build_log(
            conn, log_id, status="error", error_message=str(exc),
        )
        if triggered_by != "telegram":
            try:
                from pipeline.bot import notifications

                notifications.send_build_error(exc)
            except Exception:
                logger.exception("Falha ao notificar erro de build")
        raise


def _run_git(args: list[str], *, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )


def _build_commit_message(
    build_result: BuildResult, *, today: str | None = None
) -> str:
    today = today or datetime.now(tz=SP_TZ).date().isoformat()
    codes = ", ".join(build_result.changed)
    bullet_lines = "\n".join(f"- {c}" for c in build_result.changed)
    log_line = f"\n\nBuild log: {build_result.log_id}" if build_result.log_id else ""
    return (
        f"data: update {codes} ({today})\n\n"
        f"Indicadores atualizados:\n{bullet_lines}"
        f"{log_line}"
    )


def _porcelain_paths(output: str) -> list[str]:
    """Parse `git status --porcelain` output into a flat list of paths."""
    paths: list[str] = []
    for line in output.splitlines():
        if not line.strip():
            continue
        # Format: "XY path" (rename: "XY old -> new"). We only care about the destination.
        rest = line[3:]
        if " -> " in rest:
            rest = rest.split(" -> ", 1)[1]
        paths.append(rest.strip())
    return paths


def deploy(
    conn: sqlite3.Connection,
    build_result: BuildResult,
    *,
    repo_path: Path | None = None,
    triggered_by: str = "cli",
) -> DeployResult:
    """git add + commit + push para os 3 paths derivados do build.

    Idempotente: se nada mudou nos paths alvo, retorna no_changes sem commit.
    Push real falha se o remote não estiver acessível — erro é notificado e
    re-lançado para o caller.
    """
    repo = repo_path or config.GITHUB_REPO_PATH

    try:
        status = _run_git(
            ["status", "--porcelain", "--", *DEPLOY_PATHS],
            cwd=repo,
        )
        files_changed = _porcelain_paths(status.stdout)

        if not files_changed:
            logger.info("deploy: working tree clean for %s", DEPLOY_PATHS)
            return DeployResult(status="no_changes")

        _run_git(["add", "--", *DEPLOY_PATHS], cwd=repo)
        message = _build_commit_message(build_result)
        # Commit only the derived paths: anything else staged in the index must not ride along.
        _run_git(["commit", "-m", message, "--", *DEPLOY_PATHS], cwd=repo)
        # Push to the branch upstream (remote is "fabioadr", not "origin"; a hard-coded name broke deploys).
        _run_git(["push"], cwd=repo)
        sha = _run_git(["rev-parse", "HEAD"], cwd=repo).stdout.strip()

        if build_result.log_id:
            update_build_log_commit(conn, build_result.log_id, sha)

        result = DeployResult(
            status="success",
            commit_sha=sha,
            files_changed=files_changed,
            pushed=True,
        )
        logger.info("deploy: pushed %s (%d files)", sha[:7], len(files_changed))

        if triggered_by != "telegram":
            try:
                from pipeline.bot import notifications

                notifications.send_deploy_success(result, build_result)
            except Exception:
                logger.exception("Falha ao notificar sucesso de deploy")
        return result
    except subprocess.CalledProcessError as exc:
        stderr = (exc.stderr or "").strip()
        logger.exception("deploy failed: %s", stderr)
        if triggered_by != "telegram":
            try:
                from pipeline.bot import notifications

                wrapped = RuntimeError(
                    f"git {' '.join(exc.cmd[1:])} falhou: {stderr or exc}"
                )
                notifications.send_deploy_error(wrapped)
            except Exception:
                logger.exception("Falha ao notificar erro de deploy")
        raise
    except Exception as exc:
        logger.exception("deploy failed")
        if triggered_by != "telegram":
            try:
                from pipeline.bot import notifications

                notifications.send_deploy_error(exc)
            except Exception:
                logger.exception("Falha ao notificar erro de deploy")
        raise
