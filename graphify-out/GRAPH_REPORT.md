# Graph Report - indicadores-economicos  (2026-12-02)

## Corpus Check
- 297 files · ~419,264 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 9, .sqlite 1, .db 1)

## Summary
- 1550 nodes · 3874 edges · 180 communities (45 shown, 135 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 130 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8e9fb630`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- builder.py
- test_comparison_charts.py
- pytest
- test_charts.py
- i18n.ts
- i18n.ts
- cli.py
- package.json
- test_cron.py
- test_wage.py
- AGENTS.md
- notifications.py
- build_groups_payload
- format.ts
- IndicatorCard.astro
- BaseLayout.astro
- BCBSGSConnector
- test_formatters.py
- data.ts
- charts.py
- connection.py
- IBGESIDRAConnector
- build_error_message
- build_application
- get_active_schedule
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- json
- allowBuilds
- localized-routes.test.mjs
- precommit.sh
- validate-build.sh
- validate-fase2-build.sh
- inspect-db.sh
- install_cron.sh
- install_systemd.sh
- regenerate-comparisons.sh
- setup.sh
- validate-fase3-build.sh
- is_cron_match
- ParseError
- formatMonthYear
- formatters.py
- ._fetch_window
- validate_build
- authorized_only
- CLAUDE.md
- is_due
- get_connection
- report.py
- cmd_scheduled_collect
- indicadores-economicos
- reproduce_bcb_fetch.py
- BuildResult
- localized-content-loader.ts
- validate_frequency
- LocalizedPage.astro
- Indicadores Econômicos Hoje
- _parse_last_run
- pathlib
- reproduce_sidra_fetch.py
- GscBriefing

## God Nodes (most connected - your core abstractions)
1. `get_connection()` - 66 edges
2. `build()` - 38 edges
3. `apply_pending_migrations()` - 35 edges
4. `Indicator` - 33 edges
5. `list_values()` - 31 edges
6. `IndicatorValue` - 29 edges
7. `get_indicator_by_code()` - 29 edges
8. `get_active_schedule()` - 28 edges
9. `recompute_aggregations()` - 27 edges
10. `IBGESIDRAConnector` - 26 edges

## Surprising Connections (you probably didn't know these)
- `Hooks (`.claude/settings.json`)` --references--> `deploy()`  [INFERRED]
  CLAUDE.md → pipeline/core/builder.py
- `7. Operação (como roda em produção)` --references--> `is_due()`  [INFERRED]
  AGENTS.md → pipeline/core/cron.py
- `9. Não fazer` --references--> `build()`  [INFERRED]
  AGENTS.md → pipeline/core/builder.py
- `5. Comandos` --references--> `deploy()`  [INFERRED]
  AGENTS.md → pipeline/core/builder.py
- `9. Não fazer` --references--> `deploy()`  [INFERRED]
  AGENTS.md → pipeline/core/builder.py

## Import Cycles
- None detected.

## Communities (180 total, 135 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.06
Nodes (36): gsc_collect_success_message(), send_gsc_collect_success(), execute(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite (+28 more)

### Community 1 - "base.py"
Cohesion: 0.16
Nodes (7): BaseConnector, ConnectorError, FetchError, get_connector(), register(), test_registry_resolves_bcb_sgs(), test_registry_resolves_ibge_sidra()

### Community 2 - "builder.py"
Cohesion: 0.13
Nodes (20): group_codes(), build(), _build_categories(), _compute_next_by_id(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index() (+12 more)

### Community 3 - "test_comparison_charts.py"
Cohesion: 0.16
Nodes (11): metric_label(), metric_legend_suffix(), normalize_group(), _seed(), test_build_groups_payload_aligns_latest_common_date(), test_build_groups_payload_empty_when_one_indicator_missing_data(), test_generate_comparison_chart_all_null_returns_false_and_writes_placeholder(), test_generate_comparison_chart_mixed_metrics_step_and_line() (+3 more)

### Community 4 - "pytest"
Cohesion: 0.06
Nodes (44): RawDataPoint, accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), pct_change(), _propagate_monthly_to_all() (+36 more)

### Community 5 - "test_charts.py"
Cohesion: 0.27
Nodes (9): _make_daily_values(), _make_values(), test_current_year_chart_daily_to_monthly_writes_png(), test_current_year_chart_mode_none_writes_png(), test_current_year_chart_with_no_year_data(), test_current_year_chart_writes_png(), test_history_chart_daily_to_monthly_writes_png(), test_history_chart_mode_none_writes_png() (+1 more)

### Community 7 - "i18n.ts"
Cohesion: 0.13
Nodes (17): buttons, Props, VALID, indexTranslations(), isReviewed(), locales, PageAlternate, PageTranslations (+9 more)

### Community 8 - "i18n.ts"
Cohesion: 0.10
Nodes (30): links, Props, navItems, Props, year, categories, currentCategory, homeHref (+22 more)

### Community 9 - "cli.py"
Cohesion: 0.19
Nodes (21): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+13 more)

### Community 10 - "package.json"
Cohesion: 0.08
Nodes (30): astro, @astrojs/check, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, @types/node (+22 more)

### Community 12 - "test_wage.py"
Cohesion: 0.21
Nodes (10): _Point, _series(), test_empty_series(), test_highlights_2026_step(), test_steps_collapse_identical_months(), derive_highlights(), derive_steps(), _pct() (+2 more)

### Community 13 - "AGENTS.md"
Cohesion: 0.12
Nodes (16): 10. Antes de dizer que terminou, 11. Workflows (runbooks), 12. graphify, 1. Regras de ambiente (leia antes de executar qualquer coisa), 2. O projeto, 3. Stack, 4. Estrutura, 5. Comandos (+8 more)

### Community 14 - "notifications.py"
Cohesion: 0.12
Nodes (16): collect_error_message(), collect_summary_message(), gsc_collect_error_message(), _credentials(), send_collect_error(), send_collect_success(), send_gsc_collect_error(), send_message() (+8 more)

### Community 15 - "build_groups_payload"
Cohesion: 0.31
Nodes (4): build_groups_payload(), _find_latest_common_date(), _series_for_item(), _value_at()

### Community 16 - "format.ts"
Cohesion: 0.11
Nodes (25): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+17 more)

### Community 17 - "IndicatorCard.astro"
Cohesion: 0.08
Nodes (34): hasRelatedArticles, Props, destinationLocale, href, name, Props, ChartAsset, Props (+26 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.11
Nodes (11): alternates, Props, defaultAlternate, locale, Props, structuredData, structuredJson, localeInfo (+3 more)

### Community 19 - "BCBSGSConnector"
Cohesion: 0.18
Nodes (11): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+3 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.18
Nodes (18): wrapper(), collect_result_message(), unauthorized_message(), _BuildLog, _Indicator, test_collect_error_message_contains_code(), test_collect_result_error(), test_collect_result_formats_brl() (+10 more)

### Community 21 - "data.ts"
Cohesion: 0.06
Nodes (37): Props, Props, formatted, Props, calendarIndicatorName(), calendarMessages, indicatorNames, ptBR (+29 more)

### Community 22 - "charts.py"
Cohesion: 0.22
Nodes (9): _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month(), _level_label(), _save_empty(), _style_axes() (+1 more)

### Community 23 - "connection.py"
Cohesion: 0.05
Nodes (67): work_single(), work(), estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates() (+59 more)

### Community 24 - "IBGESIDRAConnector"
Cohesion: 0.18
Nodes (12): _load_fixture(), _no_pagination_pause(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+4 more)

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "build_application"
Cohesion: 0.40
Nodes (3): build_application(), main(), setup_logging()

### Community 27 - "get_active_schedule"
Cohesion: 0.12
Nodes (15): format_schedule(), work(), work(), work(), get_active_schedule(), _row_to_schedule(), ScheduleOverride, set_active_schedule() (+7 more)

### Community 28 - "vercel.json"
Cohesion: 0.33
Nodes (5): buildCommand, framework, installCommand, outputDirectory, redirects

### Community 29 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 30 - "Astro Starter Kit: Minimal"
Cohesion: 0.40
Nodes (4): Astro Starter Kit: Minimal, 🧞 Commands, 🚀 Project Structure, 👀 Want to learn more?

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "localized-routes.test.mjs"
Cohesion: 0.05
Nodes (30): articleId, indicator, latest, localizedText, manifest, originalArticleBody, pages, publishedDate (+22 more)

### Community 54 - "formatMonthYear"
Cohesion: 0.07
Nodes (31): links, Props, loadIndex(), formatMonthYear(), articles, series, breadcrumbs, jsonLd (+23 more)

### Community 55 - "formatters.py"
Cohesion: 0.15
Nodes (20): errors_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_iso_local(), _fmt_month(), _fmt_number(), _fmt_pct() (+12 more)

### Community 57 - "validate_build"
Cohesion: 0.10
Nodes (30): dist(), test_accepts_localized_error_without_publishing_translation(), test_rejects_alternate_on_page_without_translation(), test_rejects_error_in_sitemap(), test_rejects_indexable_error_metadata(), test_rejects_localized_page_missing_from_registry(), test_rejects_missing_and_phantom_sitemap_urls(), test_rejects_missing_error_page() (+22 more)

### Community 58 - "authorized_only"
Cohesion: 0.07
Nodes (36): authorized_only(), collect_starting_message(), help_message(), cmd_agendamento(), cmd_agendar(), cmd_cancelar(), cmd_coletar(), list_codes() (+28 more)

### Community 59 - "CLAUDE.md"
Cohesion: 0.25
Nodes (4): Hooks (`.claude/settings.json`), MCPs (`.mcp.json`), Python, Skills e subagentes

### Community 61 - "get_connection"
Cohesion: 0.13
Nodes (13): work_all(), work(), work(), _apply_pending_migrations(), db_conn(), db_conn(), db_conn(), _no_pagination_pause() (+5 more)

### Community 63 - "report.py"
Cohesion: 0.19
Nodes (19): list_indicator_slugs(), _appearance_labels(), build_briefing(), _hygiene_counts(), _query_stats(), QueryStat, _top_landing_by_query(), _totals_from_stats() (+11 more)

### Community 64 - "cmd_scheduled_collect"
Cohesion: 0.22
Nodes (9): cmd_scheduled_collect(), _args(), db_conn(), db_path(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes (+1 more)

### Community 164 - "BuildResult"
Cohesion: 0.17
Nodes (21): build_success_message(), deploy_success_message(), publish_summary_message(), work(), send_build_success(), send_deploy_success(), test_build_success_message(), test_deploy_success_message() (+13 more)

### Community 165 - "localized-content-loader.ts"
Cohesion: 0.10
Nodes (20): articles, articlesLoader, codes, collections, index, IndicatorIndex, categorySlug(), localizedPath() (+12 more)

### Community 167 - "LocalizedPage.astro"
Cohesion: 0.11
Nodes (20): links, Props, categoryCodes, categorySeries, commonJsonLd, localizedCategory, localizedIndicators, localizedNames (+12 more)

### Community 168 - "Indicadores Econômicos Hoje"
Cohesion: 0.29
Nodes (7): Comandos principais do CLI, Documentação, Features (estado atual — Fases 1, 2 e 4; as Fases 3 e 5 estão só especificadas), Indicadores Econômicos Hoje, Indicadores publicados, Layout do repo, Setup rápido

### Community 171 - "pathlib"
Cohesion: 0.05
Nodes (36): npx, uvx, context7, sqlite, @upstash/context7-mcp, collect(), fetch(), main() (+28 more)

### Community 179 - "GscBriefing"
Cohesion: 0.50
Nodes (5): send_gsc_report(), test_gsc_report_message_lists_sections(), GscBriefing, Totals, test_gsc_report_sends_telegram()

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 584 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **135 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `cmd_scheduled_collect`, `test_comparison_charts.py`, `BuildResult`, `pytest`, `cli.py`, `pathlib`, `connection.py`, `formatters.py`, `authorized_only`, `get_active_schedule`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06052093973442288 - nodes in this community are weakly interconnected._
- **Why does `RawDataPoint` connect `pytest` to `base.py`, `test_comparison_charts.py`, `BCBSGSConnector`, `ParseError`, `connection.py`, `._fetch_window`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12834224598930483 - nodes in this community are weakly interconnected._
- **Why does `build()` connect `builder.py` to `cmd_scheduled_collect`, `BuildResult`, `pytest`, `cli.py`, `AGENTS.md`, `charts.py`, `connection.py`, `build_error_message`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._