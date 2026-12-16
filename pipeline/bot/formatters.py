"""Templates de mensagem do bot (puro: não faz I/O).

Cada função recebe os dados já carregados e devolve uma string pronta para
o Telegram (parse_mode=HTML — escape feito aqui).
"""

from __future__ import annotations

from datetime import UTC, datetime
from html import escape
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pipeline.core.builder import BuildResult, DeployResult
    from pipeline.core.request_log import ApiUsage
    from pipeline.core.scheduler import CollectResult
    from pipeline.db.connection import (
        BuildLog,
        CollectionLog,
        Indicator,
        IndicatorValue,
        ScheduleOverride,
    )
    from pipeline.gsc.collect import GscCollectResult
    from pipeline.gsc.report import GscBriefing, QueryStat

SITE_URL = "https://indicadoreseconomicoshoje.com.br/"

CATEGORY_ICON = {
    "inflacao": "🏛",
    "juros": "💰",
    "correcao_monetaria": "🏠",
    "trabalho": "💼",
}

_PT_MONTHS = {
    1: "jan", 2: "fev", 3: "mar", 4: "abr", 5: "mai", 6: "jun",
    7: "jul", 8: "ago", 9: "set", 10: "out", 11: "nov", 12: "dez",
}


def _fmt_pct(value: float | None) -> str:
    if value is None:
        return "—"
    return f"{value:.2f}".replace(".", ",") + "%"


def _fmt_number(value: float, digits: int) -> str:
    formatted = f"{value:,.{digits}f}"
    return formatted.replace(",", "X").replace(".", ",").replace("X", ".")


def _fmt_value(value: float | None, unit: str = "percent") -> str:
    if value is None:
        return "—"
    if unit == "brl":
        return "R$ " + _fmt_number(value, 2)
    if unit == "brl_millions":
        return "R$ " + _fmt_number(value, 1) + " mi"
    if unit == "index":
        return _fmt_number(value, 2)
    return _fmt_pct(value)


def _fmt_month(d) -> str:
    return f"{_PT_MONTHS[d.month]}/{d.year}"


def _fmt_iso_local(ts: str | None) -> str:
    if not ts:
        return "—"
    try:
        # Keep the existing fallback for timestamps with an embedded Z.
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))  # noqa: FURB162
        return dt.strftime("%d/%m %H:%M")
    except ValueError:
        return ts


def help_message() -> str:
    return (
        "<b>Indicadores Econômicos Hoje</b>\n\n"
        "Comandos disponíveis:\n"
        "/status — resumo do sistema\n"
        "/indicadores — lista indicadores ativos\n"
        "/coletar &lt;CODE|all&gt; — roda coleta imediata\n"
        "/coletas — requisições feitas a cada API\n"
        "/migrar — aplica migrations pendentes (indicadores novos)\n"
        "/publicar — gera build + deploy\n"
        "/logs [n] — últimas n entradas do log\n"
        "/erros — erros das últimas 24h\n"
        "/agendamento — mostra agendamento atual\n"
        "/agendar &lt;cron&gt; — define novo horário (ex: 0 8 * * *)\n"
        "/pausar — desativa coleta automática\n"
        "/retomar — reativa coleta automática\n"
        "/help — esta mensagem"
    )


def status_message(
    *,
    active_count: int,
    last_build: BuildLog | None,
    errors_24h: int,
    schedule: ScheduleOverride | None = None,
) -> str:
    if last_build and last_build.finished_at:
        last_build_str = _fmt_iso_local(last_build.finished_at)
        updated = last_build.indicators_updated or ""
        n_updates = len([c for c in updated.split(",") if c]) if updated else 0
        deploy_line = f"Último deploy: {last_build_str} (com {n_updates} atualizações)"
    else:
        deploy_line = "Último deploy: —"

    schedule_block = ""
    if schedule is not None:
        status_label = "Ativo" if schedule.enabled else "Pausado"
        schedule_block = f"\n📅 Agendamento: <code>{escape(schedule.cron_expression)}</code> ({status_label})"
        if schedule.enabled and schedule.next_run_at:
            schedule_block += f"\n   Próxima execução: {_fmt_iso_local(schedule.next_run_at)}"
    elif schedule is None:
        schedule_block = "\n📅 Agendamento: não configurado"

    return (
        "📊 <b>Indicadores Econômicos Hoje</b>\n\n"
        f"Indicadores ativos: {active_count}\n"
        f"{deploy_line}"
        f"{schedule_block}\n\n"
        f"Erros nas últimas 24h: {errors_24h}"
    )


def format_schedule(cfg: ScheduleOverride) -> str:
    """Mensagem detalhada para /agendamento."""
    from pipeline.core.cron import next_run as _next_run

    status_icon = "✅ Ativo" if cfg.enabled else "⏸ Pausado"
    parts = [
        "📅 <b>Agendamento atual</b>",
        "",
        f"Expressão: <code>{escape(cfg.cron_expression)}</code>",
        f"Status: {status_icon}",
    ]
    if cfg.last_run_at:
        parts.append(f"Última execução: {_fmt_iso_local(cfg.last_run_at)}")
    if cfg.enabled:
        try:
            nr = _next_run(cfg.cron_expression, datetime.now())
            parts.append(f"Próxima execução: {_fmt_iso_local(nr.isoformat())}")
        except Exception:  # noqa: BLE001, S110
            # Keep the schedule response available if the preview fails.
            pass
    parts.extend([
        "",
        "Para alterar: /agendar &lt;expressão cron&gt;",
        "Para pausar: /pausar",
    ])
    return "\n".join(parts)


def indicators_message(
    indicators: list[Indicator],
    latest_by_id: dict[str, IndicatorValue | None],
) -> str:
    if not indicators:
        return "📋 Nenhum indicador ativo."

    lines = ["📋 <b>Indicadores ativos</b>", ""]
    for ind in indicators:
        icon = CATEGORY_ICON.get(ind.category, "📈")
        latest = latest_by_id.get(ind.id)
        last_collect = _fmt_iso_local(ind.last_collected_at)
        lines.append(f"{icon} <b>{escape(ind.code)}</b> ({ind.frequency})")
        lines.append(f"   Última coleta: {last_collect}")
        if latest is not None:
            lines.append(
                f"   Último valor: {_fmt_value(latest.value, getattr(ind, 'unit', 'percent'))} ({_fmt_month(latest.reference_date)})"
            )
        else:
            lines.append("   Último valor: —")
        lines.append("")
    return "\n".join(lines).rstrip()


def collect_starting_message(code: str) -> str:
    return f"🔄 Coletando {escape(code)}..."


def collect_result_message(
    result: CollectResult,
    latest: IndicatorValue | None,
    unit: str = "percent",
) -> str:
    if not result.ok:
        return (
            f"❌ <b>Erro na coleta</b>\n\n"
            f"Indicador: {escape(result.code)}\n"
            f"Erro: {escape(result.error or '')}"
        )
    if result.added == 0 and result.updated == 0:
        return (
            f"✅ <b>{escape(result.code)}</b> já está atualizado.\n"
            f"Nenhum valor novo."
        )
    parts = [f"✅ <b>{escape(result.code)}</b> coletado"]
    if result.added:
        parts.append(f"   {result.added} valor(es) novo(s)")
        if latest is not None:
            parts.append(
                f"   Último: {_fmt_value(latest.value, unit)} ({_fmt_month(latest.reference_date)})"
            )
    if result.updated:
        parts.append(f"   {result.updated} valor(es) atualizado(s)")
    parts.append("   Recalculou agregações.")
    parts.append("   Pronto para publicar com /publicar.")
    return "\n".join(parts)


def collect_summary_message(results: list[CollectResult]) -> str:
    if not results:
        return "ℹ️ Nada a coletar: nenhum indicador com dado novo esperado."
    lines = ["📥 <b>Coleta concluída</b>", ""]
    any_change = False
    any_error = False
    for r in results:
        if r.ok:
            if r.added or r.updated:
                lines.append(
                    f"• {escape(r.code)}: +{r.added} novo(s), {r.updated} atualizado(s)"
                )
                any_change = True
            else:
                lines.append(f"• {escape(r.code)}: sem mudanças")
        else:
            lines.append(f"• {escape(r.code)}: ❌ {escape(r.error or '')}")
            any_error = True
    if any_change:
        lines.append("")
        lines.append("Use /publicar para gerar o build.")
    if any_error:
        lines.append("")
        lines.append("⚠️ Houve erros — confira /erros.")
    return "\n".join(lines)


def warning_message(text: str) -> str:
    return f"⚠️ {escape(text)}"


def usage_message(items: list[ApiUsage]) -> str:
    lines = ["📊 <b>Requisições por API</b> (24h / 7d / 30d)", ""]
    for item in items:
        line = f"• {item.api}: {item.last_24h} / {item.last_7d} / {item.last_30d}"
        if item.rejected_30d:
            line += f" — {item.rejected_30d} rejeitada(s)"
        if item.above_alert:
            line += " ⚠️ volume alto"
        lines.append(line)
    return "\n".join(lines)


def collect_error_message(indicator: Indicator, error: str) -> str:
    now = datetime.now(tz=UTC).strftime("%d/%m %H:%M UTC")
    return (
        "❌ <b>ERRO na coleta</b>\n\n"
        f"Indicador: {escape(indicator.code)}\n"
        f"Hora: {now}\n"
        f"Erro: {escape(error)}\n\n"
        f"Tente novamente com /coletar {escape(indicator.code)}"
    )


def build_success_message(result: BuildResult) -> str:
    codes = ", ".join(escape(c) for c in result.changed)
    return (
        "🛠 <b>Build concluído</b>\n\n"
        f"Indicadores atualizados: {codes}\n"
        f"Arquivos gerados: {result.files_generated}"
    )


def build_error_message(exc: BaseException) -> str:
    return (
        "❌ <b>ERRO no build</b>\n\n"
        f"{escape(type(exc).__name__)}: {escape(str(exc))}"
    )


def deploy_success_message(
    deploy_result: DeployResult, build_result: BuildResult
) -> str:
    codes = ", ".join(escape(c) for c in build_result.changed) or "—"
    sha = (deploy_result.commit_sha or "")[:7]
    sha_line = f"Commit: <code>{escape(sha)}</code>\n" if sha else ""
    return (
        "🚀 <b>Deploy concluído</b>\n\n"
        f"Indicadores: {codes}\n"
        f"{sha_line}"
        f"{escape(SITE_URL)}\n\n"
        "Vercel detecta o push em ~1–2min."
    )


def deploy_error_message(exc: BaseException) -> str:
    return (
        "❌ <b>ERRO no deploy</b>\n\n"
        f"{escape(type(exc).__name__)}: {escape(str(exc))}"
    )


def publish_summary_message(
    build_result: BuildResult, deploy_result: DeployResult | None
) -> str:
    if build_result.status == "no_changes":
        return "ℹ️ Nenhum indicador precisava de rebuild."
    if deploy_result is None or deploy_result.status == "no_changes":
        codes = ", ".join(escape(c) for c in build_result.changed) or "—"
        return (
            "🛠 <b>Build concluído</b>\n\n"
            f"Indicadores atualizados: {codes}\n"
            f"Arquivos gerados: {build_result.files_generated}\n\n"
            "ℹ️ Working tree limpo — nada para commitar."
        )
    return deploy_success_message(deploy_result, build_result)


def logs_message(logs: list[CollectionLog]) -> str:
    if not logs:
        return "📭 Sem logs ainda."
    lines = [f"📜 <b>Últimos {len(logs)} eventos</b>", ""]
    for log in logs:
        when = _fmt_iso_local(log.started_at)
        code = log.indicator_code or "—"
        if log.status == "success":
            tag = f"✅ +{log.records_added}/{log.records_updated}"
        elif log.status == "skipped":
            tag = "⏭ skip"
        elif log.status == "running":
            tag = "⏳ rodando"
        else:
            tag = f"❌ {(log.error_message or '').split(chr(10))[0][:80]}"
        lines.append(f"{when} {escape(code)} ({log.triggered_by}) — {escape(tag)}")
    return "\n".join(lines)


def errors_message(logs: list[CollectionLog]) -> str:
    if not logs:
        return "✅ Sem erros nas últimas 24h."
    lines = [f"⚠️ <b>{len(logs)} erro(s) nas últimas 24h</b>", ""]
    for log in logs:
        when = _fmt_iso_local(log.started_at)
        code = log.indicator_code or "—"
        msg = (log.error_message or "").split("\n")[0][:200]
        lines.append(f"{when} {escape(code)}: {escape(msg)}")
    return "\n".join(lines)


def unauthorized_message() -> str:
    return "⛔ Não autorizado."


def _fmt_int(value: float) -> str:
    return f"{round(value):,}".replace(",", ".")


def _fmt_ctr_ratio(ctr: float) -> str:
    return f"{ctr * 100:.2f}".replace(".", ",") + "%"


def _fmt_pos(position: float) -> str:
    return f"{position:.1f}".replace(".", ",")


def _fmt_delta(current: float, previous: float) -> str:
    if previous == 0:
        return "—" if current == 0 else "novo"
    pct = (current - previous) / previous * 100
    sign = "+" if pct >= 0 else ""
    return f"{sign}{pct:.0f}%".replace(".", ",")


def _fmt_query_line(stat: QueryStat) -> str:
    q = escape(stat.query)
    if len(q) > 60:
        q = q[:57] + "…"
    extra = ""
    if stat.canonical_path:
        extra = f" → <code>{escape(stat.canonical_path)}</code>"
    return (
        f"• {q} — {_fmt_int(stat.impressions)} impr, "
        f"pos {_fmt_pos(stat.position)}, CTR {_fmt_ctr_ratio(stat.ctr)}{extra}"
    )


def gsc_collect_error_message(error: str) -> str:
    now = datetime.now(tz=UTC).strftime("%d/%m %H:%M UTC")
    return (
        "❌ <b>ERRO na coleta GSC</b>\n\n"
        f"Hora: {now}\n"
        f"Erro: {escape(error)}\n\n"
        "Confira docs/gsc/SETUP.md (service account no GSC, siteUrl)."
    )


def gsc_collect_success_message(result: GscCollectResult) -> str:
    start = result.start.isoformat() if result.start else "—"
    end = result.end.isoformat() if result.end else "—"
    return (
        "🔎 <b>GSC coleta ok</b>\n\n"
        f"Janela: {escape(start)} → {escape(end)}\n"
        f"Dias com dado: {result.days_ok} (vazios: {result.days_empty})\n"
        f"Linhas upsert: {_fmt_int(result.rows_upserted)}\n"
        f"searchAppearance: {_fmt_int(result.appearance_rows)}"
    )


def gsc_report_message(briefing: GscBriefing) -> str:
    cur = briefing.current
    prev = briefing.previous
    start = briefing.window_start.strftime("%d/%m")
    end = briefing.window_end.strftime("%d/%m/%Y")
    lines = [
        "📈 <b>GSC semanal</b>",
        f"{escape(start)} – {escape(end)}",
        "",
        (
            f"Cliques: {_fmt_int(cur.clicks)} "
            f"({_fmt_delta(cur.clicks, prev.clicks)})"
        ),
        (
            f"Impressões: {_fmt_int(cur.impressions)} "
            f"({_fmt_delta(cur.impressions, prev.impressions)})"
        ),
        (
            f"CTR: {_fmt_ctr_ratio(cur.ctr)} · "
            f"Posição: {_fmt_pos(cur.position)}"
        ),
    ]

    def _section(title: str, stats: list) -> None:
        lines.append("")
        lines.append(f"<b>{title}</b>")
        if not stats:
            lines.append("• —")
            return
        for stat in stats:
            lines.append(_fmt_query_line(stat))

    _section("Ouro (impr. altas, pos. 15–70)", briefing.ouro)
    _section("Snippet (pos. boa, CTR baixo)", briefing.snippet)
    _section("Striking distance (pos. 8–20)", briefing.striking)
    _section("Queries novas", briefing.new_queries)
    _section("Gaps (landing fora do catálogo)", briefing.gaps)

    lines.append("")
    lines.append(
        "Higiene: "
        f"www={briefing.hygiene_www} · "
        f"index.html={briefing.hygiene_index_html} · "
        f"asset={briefing.hygiene_png}"
    )
    if briefing.appearance_labels:
        labels = ", ".join(escape(x) for x in briefing.appearance_labels)
        lines.append(f"searchAppearance: {labels}")
    else:
        lines.append("searchAppearance: (vazio — AEO/GEO só na UI, se houver)")

    text = "\n".join(lines)
    if len(text) > 4000:
        text = text[:3990] + "\n…"
    return text
