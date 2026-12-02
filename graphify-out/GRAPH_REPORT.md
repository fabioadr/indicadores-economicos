# Graph Report - indicadores-economicos  (2026-12-02)

## Corpus Check
- 273 files · ~410,903 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 7, .sqlite 1, .db 1)

## Summary
- 1436 nodes · 3565 edges · 179 communities (48 shown, 131 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7a0c00eb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- connection.py
- __main__.py
- test_aggregations.py
- scheduler.py
- test_comparison_charts.py
- Header.astro
- get_connection
- package.json
- is_cron_match
- test_wage.py
- AGENTS.md
- notifications.py
- _fmt_iso_local
- format.ts
- IndicatorCard.astro
- BaseLayout.astro
- BCBSGSConnector
- test_formatters.py
- data.ts
- charts.py
- handlers.py
- IBGESIDRAConnector
- build_error_message
- pages/[slug].astro
- get_active_schedule
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- argparse
- allowBuilds
- BuildResult
- precommit.sh
- validate-build.sh
- validate-fase2-build.sh
- inspect-db.sh
- install_cron.sh
- install_systemd.sh
- regenerate-comparisons.sh
- setup.sh
- validate-fase3-build.sh
- ParseError
- formatMonthYear
- formatters.py
- ._fetch_window
- handlers.py
- test_handlers_schedule.py
- CollectResult
- validate_article_seo.py
- IndicatorValue
- report.py
- editorial.py
- validate_build
- indicadores-economicos
- pathlib
- validate_i18n.py
- Page
- .mcp.json
- PeriodFilter.astro
- sync_claude.py
- unauthorized_message
- _no_pagination_pause

## God Nodes (most connected - your core abstractions)
1. `get_connection()` - 66 edges
2. `build()` - 38 edges
3. `apply_pending_migrations()` - 35 edges
4. `Indicator` - 32 edges
5. `IndicatorValue` - 29 edges
6. `list_values()` - 29 edges
7. `get_active_schedule()` - 28 edges
8. `recompute_aggregations()` - 27 edges
9. `IBGESIDRAConnector` - 26 edges
10. `get_indicator_by_code()` - 26 edges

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

## Communities (179 total, 131 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.06
Nodes (33): execute(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days() (+25 more)

### Community 1 - "base.py"
Cohesion: 0.15
Nodes (8): BaseConnector, ConnectorError, FetchError, get_connector(), register(), _backoff(), test_registry_resolves_bcb_sgs(), test_registry_resolves_ibge_sidra()

### Community 2 - "connection.py"
Cohesion: 0.05
Nodes (56): work(), group_codes(), build(), _build_categories(), _build_commit_message(), _compute_next_by_id(), _current_year(), deploy() (+48 more)

### Community 3 - "__main__.py"
Cohesion: 0.31
Nodes (4): _fake_update(), test_authorized_chat_passes(), test_missing_chat_id_blocks(), test_unauthorized_chat_replies_and_skips()

### Community 4 - "test_aggregations.py"
Cohesion: 0.17
Nodes (23): RawDataPoint, accumulate(), recompute_aggregations(), _insert_series(), test_accumulate_basic_geometric_composition(), test_accumulate_empty_returns_zero(), test_accumulate_single_value_equals_input(), test_aggregation_mode_daily_to_monthly_last_12m_uses_monthly_window() (+15 more)

### Community 5 - "scheduler.py"
Cohesion: 0.06
Nodes (44): list_codes(), work_single(), estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates() (+36 more)

### Community 7 - "test_comparison_charts.py"
Cohesion: 0.12
Nodes (16): metric_label(), metric_legend_suffix(), normalize_group(), build_groups_payload(), _find_latest_common_date(), generate_comparison_chart(), _series_for_item(), _value_at() (+8 more)

### Community 8 - "Header.astro"
Cohesion: 0.10
Nodes (28): navItems, Props, year, categories, currentCategory, homeHref, index, linkLanguage() (+20 more)

### Community 9 - "get_connection"
Cohesion: 0.05
Nodes (54): work_all(), work(), _apply_pending_migrations(), db_path(), build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build() (+46 more)

### Community 10 - "package.json"
Cohesion: 0.05
Nodes (34): astro, @astrojs/check, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, @types/node (+26 more)

### Community 11 - "is_cron_match"
Cohesion: 0.09
Nodes (8): is_cron_match(), is_due(), next_run(), validate_frequency(), TestIsCronMatch, TestIsDue, TestNextRun, TestValidateFrequency

### Community 12 - "test_wage.py"
Cohesion: 0.21
Nodes (10): _Point, _series(), test_empty_series(), test_highlights_2026_step(), test_steps_collapse_identical_months(), derive_highlights(), derive_steps(), _pct() (+2 more)

### Community 13 - "AGENTS.md"
Cohesion: 0.06
Nodes (27): 10. Antes de dizer que terminou, 11. Workflows (runbooks), 12. graphify, 1. Regras de ambiente (leia antes de executar qualquer coisa), 2. O projeto, 3. Stack, 4. Estrutura, 5. Comandos (+19 more)

### Community 14 - "notifications.py"
Cohesion: 0.14
Nodes (15): _credentials(), send_build_error(), send_build_success(), send_collect_error(), send_collect_success(), send_deploy_error(), send_gsc_collect_error(), send_gsc_report() (+7 more)

### Community 15 - "_fmt_iso_local"
Cohesion: 0.22
Nodes (9): errors_message(), _fmt_iso_local(), logs_message(), status_message(), work(), work(), test_errors_message_empty(), test_logs_message_empty() (+1 more)

### Community 16 - "format.ts"
Cohesion: 0.11
Nodes (26): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+18 more)

### Community 17 - "IndicatorCard.astro"
Cohesion: 0.08
Nodes (38): hasRelatedArticles, Props, destinationLocale, href, name, Props, ChartAsset, Props (+30 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.08
Nodes (21): alternates, Props, alternates, canonicalUrl, defaultAlternate, locale, Props, structuredData (+13 more)

### Community 19 - "BCBSGSConnector"
Cohesion: 0.18
Nodes (11): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+3 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.17
Nodes (17): collect_error_message(), _fmt_month(), indicators_message(), work(), _BuildLog, _Indicator, test_collect_error_message_contains_code(), test_gsc_report_message_lists_sections() (+9 more)

### Community 21 - "data.ts"
Cohesion: 0.06
Nodes (35): Props, Props, calendarIndicatorName(), calendarMessages, indicatorNames, ptBR, TranslatedNames, CalendarEntry (+27 more)

### Community 22 - "charts.py"
Cohesion: 0.15
Nodes (17): _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month(), _level_label(), _save_empty(), _style_axes() (+9 more)

### Community 23 - "handlers.py"
Cohesion: 0.36
Nodes (17): authorized_only(), help_message(), cmd_agendamento(), cmd_cancelar(), cmd_coletar(), cmd_erros(), cmd_help(), cmd_indicadores() (+9 more)

### Community 24 - "IBGESIDRAConnector"
Cohesion: 0.24
Nodes (12): IBGESIDRAConnector, _load_fixture(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+4 more)

### Community 25 - "build_error_message"
Cohesion: 0.40
Nodes (4): build_error_message(), deploy_error_message(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "pages/[slug].astro"
Cohesion: 0.14
Nodes (14): escape(), inline(), renderMarkdown(), detail, index, jsonLd, last12mStr, longHtml (+6 more)

### Community 27 - "get_active_schedule"
Cohesion: 0.11
Nodes (17): format_schedule(), work(), work(), work(), work(), get_active_schedule(), _row_to_schedule(), ScheduleOverride (+9 more)

### Community 28 - "vercel.json"
Cohesion: 0.33
Nodes (5): buildCommand, framework, installCommand, outputDirectory, redirects

### Community 29 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 30 - "Astro Starter Kit: Minimal"
Cohesion: 0.40
Nodes (4): Astro Starter Kit: Minimal, 🧞 Commands, 🚀 Project Structure, 👀 Want to learn more?

### Community 31 - "argparse"
Cohesion: 0.24
Nodes (7): access_token(), main(), parser(), article_url(), main(), read_sitemap(), verify_publication()

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "BuildResult"
Cohesion: 0.40
Nodes (11): build_success_message(), deploy_success_message(), publish_summary_message(), send_deploy_success(), test_build_success_message(), test_deploy_success_message(), test_publish_summary_message_full_success(), test_publish_summary_message_no_changes_in_build() (+3 more)

### Community 54 - "formatMonthYear"
Cohesion: 0.08
Nodes (21): links, Props, articles, codes, collections, loadIndex(), articles, series (+13 more)

### Community 55 - "formatters.py"
Cohesion: 0.17
Nodes (16): collect_starting_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_number(), _fmt_pct(), _fmt_pos(), _fmt_query_line() (+8 more)

### Community 57 - "handlers.py"
Cohesion: 0.13
Nodes (4): build_application(), main(), _path_from_env(), setup_logging()

### Community 58 - "test_handlers_schedule.py"
Cohesion: 0.23
Nodes (9): cmd_agendar(), _auth_ok(), _context(), _run(), TestCmdAgendamento, TestCmdAgendar, TestCmdPausar, TestCmdRetomar (+1 more)

### Community 59 - "CollectResult"
Cohesion: 0.39
Nodes (8): collect_result_message(), collect_summary_message(), test_collect_result_error(), test_collect_result_formats_brl(), test_collect_result_no_changes(), test_collect_result_success(), test_collect_summary_mixed(), CollectResult

### Community 60 - "validate_article_seo.py"
Cohesion: 0.20
Nodes (4): build_card(), main(), check_article(), main()

### Community 61 - "IndicatorValue"
Cohesion: 0.14
Nodes (10): _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), pct_change(), _propagate_monthly_to_all(), _reduce_daily_to_monthly(), test_pct_change_basic() (+2 more)

### Community 63 - "report.py"
Cohesion: 0.19
Nodes (20): fetch_all(), list_indicator_slugs(), _appearance_labels(), build_briefing(), _hygiene_counts(), _query_stats(), QueryStat, _top_landing_by_query() (+12 more)

### Community 64 - "editorial.py"
Cohesion: 0.37
Nodes (7): coverage(), covered_days(), main(), pages(), queries(), Window, test_editorial_windows_do_not_multiply_page_or_query_metrics()

### Community 65 - "validate_build"
Cohesion: 0.38
Nodes (12): dist(), test_rejects_alternate_on_page_without_translation(), test_rejects_localized_page_missing_from_registry(), test_rejects_missing_and_phantom_sitemap_urls(), test_rejects_missing_reciprocal_alternate(), test_rejects_registered_translation_missing_from_build(), test_rejects_wrong_language_and_canonical(), test_rejects_wrong_sitemap_alternates_when_present() (+4 more)

### Community 163 - "pathlib"
Cohesion: 0.22
Nodes (4): main(), _parse_since(), main(), _parse_since()

### Community 164 - "validate_i18n.py"
Cohesion: 0.28
Nodes (7): check_alternates(), location(), main(), read_locations(), read_site_config(), read_sitemap(), SiteConfig

### Community 166 - ".mcp.json"
Cohesion: 0.33
Nodes (5): npx, uvx, context7, sqlite, @upstash/context7-mcp

### Community 167 - "PeriodFilter.astro"
Cohesion: 0.33
Nodes (4): buttons, Props, VALID, uiMessages

### Community 170 - "unauthorized_message"
Cohesion: 0.67
Nodes (3): wrapper(), unauthorized_message(), test_unauthorized_message()

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 535 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **131 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `editorial.py`, `connection.py`, `test_aggregations.py`, `scheduler.py`, `test_comparison_charts.py`, `_fmt_iso_local`, `test_formatters.py`, `handlers.py`, `handlers.py`, `test_handlers_schedule.py`, `get_active_schedule`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06429548563611491 - nodes in this community are weakly interconnected._
- **Why does `build()` connect `connection.py` to `BuildResult`, `test_aggregations.py`, `scheduler.py`, `test_comparison_charts.py`, `get_connection`, `AGENTS.md`, `notifications.py`, `charts.py`, `IndicatorValue`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `connection.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05350140056022409 - nodes in this community are weakly interconnected._
- **Why does `deploy()` connect `connection.py` to `get_connection`, `AGENTS.md`, `notifications.py`, `BuildResult`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._