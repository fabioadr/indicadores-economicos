"""PNGs comparativos entre indicadores e payload de `site/data/groups.json`.

Spec: docs/fase-02/05-site-features.md (Parte B).

Cada grupo definido em `pipeline.config_groups.INDICATOR_GROUPS` produz:
- 1 PNG `compare-{slug}.png` em `site/public/charts/`, com versão em inglês
  sob `en/` quando houver título traduzido.
- 1 entrada em `site/data/groups.json` com indicadores enriquecidos e
  últimos valores no horizonte comum mais recente.

A paleta multi-linha é local (uma cor por linha). A paleta por categoria de
`charts.py` colapsaria múltiplos índices de inflação numa mesma cor.
"""

from __future__ import annotations

import logging
import sqlite3
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

from pipeline.config_groups import (
    metric_label,
    metric_legend_suffix,
    normalize_group,
)
from pipeline.core import charts as base_charts
from pipeline.core.charts import ChartLocale
from pipeline.db.connection import (
    Indicator,
    IndicatorValue,
    get_indicator_by_code,
    list_values,
)

logger = logging.getLogger(__name__)

PALETTE = ["#1E3A8A", "#B91C1C", "#166534", "#92400E", "#581C87"]

FIGSIZE = (12.0, 6.0)
DPI = 100

ENGLISH_METRIC_LABELS = {
    "last_12m": ("12-month cumulative (%)", "12-month cumulative"),
    "last_24m": ("24-month cumulative (%)", "24-month cumulative"),
    "value": ("Value", "value"),
    "ytd": ("Year-to-date (%)", "year-to-date"),
    "since_inception": ("Cumulative since inception (%)", "since inception"),
}
ENGLISH_SERIES_LABELS = {
    "FINIMOB": "New home loans",
    "FINISAL": "Outstanding home loans",
    "IGPDI": "IGP-DI",
    "IGPM": "IGP-M",
    "INCCM": "INCC-M",
    "IVGR": "IVG-R",
    "POUPSAL": "Savings deposit balance",
    "SELIC": "Effective Selic rate",
    "SELICAC": "Cumulative monthly Selic",
}


@dataclass(frozen=True)
class ComparisonSeries:
    code: str
    metric: str
    style: str
    dates: tuple[date, ...]
    values: tuple[float, ...]


def group_chart_files(group: dict) -> dict[ChartLocale, str]:
    filename = f"compare-{group['slug']}.png"
    files: dict[ChartLocale, str] = {"pt-BR": filename}
    if group.get("title_en"):
        files["en"] = f"en/{filename}"
    return files


def group_chart_links(group: dict, url_prefix: str) -> dict[str, str | dict[str, str]]:
    files = group_chart_files(group)
    links: dict[str, str | dict[str, str]] = {"chart": f"{url_prefix}/{files['pt-BR']}"}
    if "en" in files:
        links["localized_charts"] = {"en": f"{url_prefix}/{files['en']}"}
    return links


def _series_for_item(
    conn: sqlite3.Connection, item: dict
) -> tuple[Indicator | None, list[tuple[date, float]]]:
    """Retorna (Indicator, [(date, value), ...]) filtrado por métrica não-nula."""
    ind = get_indicator_by_code(conn, item["code"])
    if ind is None:
        return None, []
    values = list_values(conn, ind.id, order="asc")
    metric = item["metric"]
    points: list[tuple[date, float]] = []
    for v in values:
        m = getattr(v, metric, None)
        if m is None:
            continue
        points.append((v.reference_date, m))
    return ind, points


def generate_comparison_chart(
    conn: sqlite3.Connection, group: dict, out_path: Path, *, locale: ChartLocale = "pt-BR",
) -> bool:
    return generate_comparison_charts(conn, group, {locale: out_path})


def generate_comparison_charts(
    conn: sqlite3.Connection, group: dict, out_paths: dict[ChartLocale, Path],
) -> bool:
    """Render each locale from the same series. Return whether data was plotted."""
    g = normalize_group(group)
    titles: dict[ChartLocale, str] = {
        locale: g["title_en" if locale == "en" else "title"] for locale in out_paths
    }

    # Collect available series before deciding whether to rebase them to 100.
    series_data: list[tuple[dict, Indicator, list[tuple[date, float]]]] = []
    units: set[str] = set()
    for item in g["indicators"]:
        ind, points = _series_for_item(conn, item)
        if ind is None or not points:
            logger.info(
                "comparison: skipping %s (no data for metric=%s)",
                item["code"], item["metric"],
            )
            continue
        series_data.append((item, ind, points))
        units.add(ind.unit)

    force_normalize = bool(g.get("normalize"))
    mixed_value = (
        len(units) > 1
        and any(item["metric"] == "value" for item, _, _ in series_data)
    )
    do_normalize = force_normalize or mixed_value

    series: list[ComparisonSeries] = []
    for item, ind, points in series_data:
        dates, values = zip(*points, strict=True)
        if do_normalize and values[0] != 0:
            values = tuple(value / values[0] * 100 for value in values)
        series.append(ComparisonSeries(ind.code, item["metric"], item["style"], dates, values))

    for locale, out_path in out_paths.items():
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if series:
            _render_comparison_chart(series, do_normalize, titles[locale], out_path, locale)
        else:
            base_charts._save_empty(out_path, titles[locale], locale=locale)
    return bool(series)


def _render_comparison_chart(
    series: list[ComparisonSeries], normalized: bool, title: str, out_path: Path,
    locale: ChartLocale,
) -> None:
    english = locale == "en"
    fig, ax = plt.subplots(figsize=FIGSIZE, dpi=DPI)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    metrics_used = {item.metric for item in series}
    for idx, item in enumerate(series):
        color = PALETTE[idx % len(PALETTE)]
        name = ENGLISH_SERIES_LABELS.get(item.code, item.code) if english else item.code
        if normalized:
            suffix = "index, base = 100" if english else "índice 100"
        elif english:
            suffix = ENGLISH_METRIC_LABELS.get(item.metric, (item.metric, item.metric))[1]
            if item.code == "SELIC" and item.metric == "value":
                suffix = "% per year"
        else:
            suffix = metric_legend_suffix(item.metric)
        label = f"{name} ({suffix})"
        if item.style == "step":
            ax.step(item.dates, item.values, where="post", color=color, linewidth=2.0, label=label)
        else:
            ax.plot(item.dates, item.values, color=color, linewidth=2.0, label=label)

    if normalized:
        ax.set_ylabel("Index (base = 100)" if english else "Índice (início = 100)")
    elif len(metrics_used) == 1:
        metric = next(iter(metrics_used))
        ax.set_ylabel(
            ENGLISH_METRIC_LABELS.get(metric, (metric, metric))[0] if english else metric_label(metric)
        )
    else:
        ax.set_ylabel("% (see legend)" if english else "% (ver legenda)")

    ax.set_title(title, fontsize=14, pad=16)
    ax.legend(loc="best", frameon=False)
    ax.xaxis.set_major_locator(mdates.YearLocator(2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    base_charts._style_axes(ax, locale=locale)
    fig.autofmt_xdate()
    base_charts._save_chart(fig, out_path)


def _find_latest_common_date(
    conn: sqlite3.Connection, group: dict
) -> date | None:
    """Mínimo dos máximos de reference_date entre os indicadores do grupo,
    considerando a métrica de cada item (datas onde `metric` não é None)."""
    g = normalize_group(group)
    latest_per_indicator: list[date] = []
    for item in g["indicators"]:
        _ind, points = _series_for_item(conn, item)
        if not points:
            return None
        latest_per_indicator.append(points[-1][0])
    if not latest_per_indicator:
        return None
    return min(latest_per_indicator)


def _value_at(
    conn: sqlite3.Connection, indicator_id: str, target: date
) -> IndicatorValue | None:
    """Pega o IndicatorValue mais recente com reference_date <= target."""
    values = list_values(conn, indicator_id, order="asc")
    chosen: IndicatorValue | None = None
    for v in values:
        if v.reference_date <= target:
            chosen = v
        else:
            break
    return chosen


def build_groups_payload(
    conn: sqlite3.Connection,
    groups: list[dict],
    generated_at: str,
    *,
    charts_url_prefix: str = "/charts",
) -> dict:
    """Monta o dict serializável para `site/data/groups.json`."""
    enriched: list[dict] = []
    for group in groups:
        g = normalize_group(group)
        items_full: list[dict] = []
        latest_values: dict[str, dict] = {}
        common_date = _find_latest_common_date(conn, group)

        for item in g["indicators"]:
            ind = get_indicator_by_code(conn, item["code"])
            if ind is None:
                continue
            items_full.append(
                {
                    "code": ind.code,
                    "slug": ind.slug,
                    "name": ind.name,
                    "metric": item["metric"],
                    "style": item["style"],
                }
            )
            if common_date is not None:
                v = _value_at(conn, ind.id, common_date)
                if v is not None:
                    latest_values[ind.code] = {
                        "reference_date": v.reference_date.isoformat(),
                        "value": v.value,
                        "last_12m": v.last_12m,
                        "ytd": v.ytd,
                        "last_24m": v.last_24m,
                    }

        enriched.append(
            {
                "slug": g["slug"],
                "title": g["title"],
                "description": g["description"],
                "metric": g.get("metric", "last_12m"),
                "indicators": items_full,
                **group_chart_links(g, charts_url_prefix),
                "latest": {
                    "reference_date": (
                        common_date.isoformat() if common_date else None
                    ),
                    "values": latest_values,
                },
            }
        )

    return {"generated_at": generated_at, "groups": enriched}
