# Graph Report - indicadores-economicos  (2026-12-02)

## Corpus Check
- 297 files · ~418,736 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 9, .sqlite 1, .db 1)

## Summary
- 1543 nodes · 3844 edges · 187 communities (58 shown, 129 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `aef81ff1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- builder.py
- test_scheduler.py
- pytest
- release_calendar.py
- PeriodFilter.astro
- i18n.ts
- cli.py
- package.json
- is_cron_match
- test_wage.py
- AGENTS.md
- notifications.py
- pages/[slug].astro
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
- handlers.py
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
- ParseError
- formatMonthYear
- formatters.py
- ._fetch_window
- validate_build
- authorized_only
- localized-routes.mjs
- test_builder.py
- get_connection
- report.py
- cmd_scheduled_collect
- indicadores-economicos
- reproduce_bcb_fetch.py
- BuildResult
- localized-content-loader.ts
- ga4/collect.py
- LocalizedPage.astro
- BuildResult
- unauthorized_message
- sqlite3
- status_message
- reproduce_sidra_fetch.py
- notifications.py
- localized-publication.test.mjs
- release_calendar.py
- i18n-components.test.mjs
- localized-content.test.mjs
- test_auth.py
- .mcp.json
- _compute_next_by_id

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

## Communities (187 total, 129 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.06
Nodes (32): execute(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days(), resolve_range() (+24 more)

### Community 1 - "base.py"
Cohesion: 0.15
Nodes (8): BaseConnector, ConnectorError, FetchError, get_connector(), register(), _backoff(), test_registry_resolves_bcb_sgs(), test_registry_resolves_ibge_sidra()

### Community 2 - "builder.py"
Cohesion: 0.15
Nodes (16): group_codes(), _build_categories(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), needs_rebuild(), _now_sp_iso() (+8 more)

### Community 3 - "test_scheduler.py"
Cohesion: 0.14
Nodes (20): work_single(), collect_single(), _parse_iso_datetime(), should_collect(), db_conn(), _ind(), _no_pagination_pause(), _seed_indicator() (+12 more)

### Community 4 - "pytest"
Cohesion: 0.06
Nodes (46): metric_label(), metric_legend_suffix(), normalize_group(), accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations() (+38 more)

### Community 5 - "release_calendar.py"
Cohesion: 0.16
Nodes (14): estimated_next_release(), _match_code(), next_release_for(), _parse_release_date(), _safe_date(), _ind(), test_estimated_next_release_clamps_day_to_month_length(), test_estimated_next_release_rolls_forward_when_past() (+6 more)

### Community 7 - "PeriodFilter.astro"
Cohesion: 0.33
Nodes (4): buttons, Props, VALID, uiMessages

### Community 8 - "i18n.ts"
Cohesion: 0.08
Nodes (38): links, Props, navItems, Props, year, categories, currentCategory, homeHref (+30 more)

### Community 9 - "cli.py"
Cohesion: 0.15
Nodes (24): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+16 more)

### Community 10 - "package.json"
Cohesion: 0.09
Nodes (28): @astrojs/check, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, @types/node, typescript (+20 more)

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
Cohesion: 0.16
Nodes (13): collect_error_message(), gsc_collect_error_message(), _credentials(), send_collect_error(), send_gsc_collect_error(), send_message(), test_gsc_collect_error_message(), _reset_warning_flag() (+5 more)

### Community 15 - "pages/[slug].astro"
Cohesion: 0.14
Nodes (14): escape(), inline(), renderMarkdown(), detail, index, jsonLd, last12mStr, longHtml (+6 more)

### Community 16 - "format.ts"
Cohesion: 0.13
Nodes (22): groups, monthIndexByDate, monthlyValues, Props, years, yearRows, years, CATEGORY_LABEL (+14 more)

### Community 17 - "IndicatorCard.astro"
Cohesion: 0.08
Nodes (37): hasRelatedArticles, Props, destinationLocale, href, name, Props, ChartAsset, Props (+29 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.13
Nodes (8): defaultAlternate, locale, Props, structuredData, structuredJson, meta, meta, meta

### Community 19 - "BCBSGSConnector"
Cohesion: 0.18
Nodes (11): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+3 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.20
Nodes (17): collect_result_message(), collect_summary_message(), _fmt_month(), indicators_message(), send_collect_success(), _Indicator, test_collect_error_message_contains_code(), test_collect_result_error() (+9 more)

### Community 21 - "data.ts"
Cohesion: 0.06
Nodes (38): Props, Props, formatted, Props, calendarIndicatorName(), calendarMessages, indicatorNames, ptBR (+30 more)

### Community 22 - "charts.py"
Cohesion: 0.16
Nodes (17): _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month(), _level_label(), _save_empty(), _style_axes() (+9 more)

### Community 23 - "connection.py"
Cohesion: 0.12
Nodes (29): list_codes(), work(), work(), work(), backfill_indicator(), _has_value_for_month(), _next_since(), run_all() (+21 more)

### Community 24 - "IBGESIDRAConnector"
Cohesion: 0.18
Nodes (12): _load_fixture(), _no_pagination_pause(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+4 more)

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "handlers.py"
Cohesion: 0.11
Nodes (7): _apply_pending_migrations(), build_application(), main(), _auth_ok(), db_path(), _path_from_env(), setup_logging()

### Community 27 - "get_active_schedule"
Cohesion: 0.12
Nodes (15): work(), work(), work(), work(), get_active_schedule(), _row_to_schedule(), ScheduleOverride, set_active_schedule() (+7 more)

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
Cohesion: 0.16
Nodes (5): expected, localizedFile(), prepareSite(), site, writeJson()

### Community 53 - "ParseError"
Cohesion: 0.26
Nodes (3): ParseError, RawDataPoint, IBGESIDRAConnector

### Community 54 - "formatMonthYear"
Cohesion: 0.08
Nodes (25): links, Props, CategoryKey, loadIndex(), categorySlug(), articles, series, breadcrumbs (+17 more)

### Community 55 - "formatters.py"
Cohesion: 0.21
Nodes (13): collect_starting_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_number(), _fmt_pct(), _fmt_pos(), _fmt_query_line() (+5 more)

### Community 57 - "validate_build"
Cohesion: 0.06
Nodes (39): access_token(), main(), parser(), article_url(), main(), read_sitemap(), verify_publication(), main() (+31 more)

### Community 58 - "authorized_only"
Cohesion: 0.17
Nodes (24): authorized_only(), cmd_agendamento(), cmd_agendar(), cmd_cancelar(), cmd_coletar(), cmd_erros(), cmd_help(), cmd_indicadores() (+16 more)

### Community 59 - "localized-routes.mjs"
Cohesion: 0.14
Nodes (13): articleId, indicator, latest, localizedText, manifest, originalArticleBody, pages, publishedDate (+5 more)

### Community 60 - "test_builder.py"
Cohesion: 0.19
Nodes (14): build(), _seed_ipca(), site_dirs(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts(), test_build_no_changes_still_ensures_groups_json(), test_build_writes_calendar_json_sorted() (+6 more)

### Community 61 - "get_connection"
Cohesion: 0.12
Nodes (10): work_all(), work(), db_conn(), db_conn(), db_conn(), apply_pending_migrations(), db_conn(), db_conn() (+2 more)

### Community 63 - "report.py"
Cohesion: 0.19
Nodes (19): list_indicator_slugs(), _appearance_labels(), build_briefing(), _hygiene_counts(), _query_stats(), QueryStat, _top_landing_by_query(), _totals_from_stats() (+11 more)

### Community 64 - "cmd_scheduled_collect"
Cohesion: 0.27
Nodes (7): cmd_scheduled_collect(), _args(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes, TestScheduledCollectSkips

### Community 164 - "BuildResult"
Cohesion: 0.18
Nodes (10): work(), _build_commit_message(), deploy(), _porcelain_paths(), _git_calls_recorder(), test_build_commit_message_format(), test_deploy_no_changes(), test_deploy_push_failure_notifies_and_reraises() (+2 more)

### Community 165 - "localized-content-loader.ts"
Cohesion: 0.10
Nodes (21): astro, astro@^7.4.13, articles, articlesLoader, codes, collections, index, IndicatorIndex (+13 more)

### Community 166 - "ga4/collect.py"
Cohesion: 0.35
Nodes (7): collect(), fetch(), main(), replace_window(), Report, resolve_range(), Row

### Community 167 - "LocalizedPage.astro"
Cohesion: 0.12
Nodes (16): links, Props, categoryCodes, categorySeries, commonJsonLd, localizedCategory, localizedIndicators, localizedNames (+8 more)

### Community 168 - "BuildResult"
Cohesion: 0.36
Nodes (12): build_success_message(), deploy_success_message(), publish_summary_message(), send_build_success(), send_deploy_success(), test_build_success_message(), test_deploy_success_message(), test_publish_summary_message_full_success() (+4 more)

### Community 170 - "unauthorized_message"
Cohesion: 0.67
Nodes (3): wrapper(), unauthorized_message(), test_unauthorized_message()

### Community 171 - "sqlite3"
Cohesion: 0.11
Nodes (15): coverage(), covered_days(), main(), pages(), queries(), Window, test_refresh_rolls_back_all_tables_on_duplicate(), test_short_second_page_is_rejected() (+7 more)

### Community 172 - "status_message"
Cohesion: 0.18
Nodes (10): errors_message(), _fmt_iso_local(), format_schedule(), logs_message(), status_message(), _BuildLog, test_errors_message_empty(), test_logs_message_empty() (+2 more)

### Community 179 - "notifications.py"
Cohesion: 0.27
Nodes (8): gsc_collect_success_message(), send_gsc_collect_success(), send_gsc_report(), test_gsc_report_message_lists_sections(), GscCollectResult, GscBriefing, Totals, test_gsc_report_sends_telegram()

### Community 180 - "localized-publication.test.mjs"
Cohesion: 0.20
Nodes (5): translatedPages, hooks, english, englishGroup, spanish

### Community 181 - "release_calendar.py"
Cohesion: 0.29
Nodes (4): fetch_ibge_calendar(), refresh_official_dates(), ReleaseEntry, upsert_release_date()

### Community 182 - "i18n-components.test.mjs"
Cohesion: 0.20
Nodes (3): attributes, expected, site

### Community 183 - "localized-content.test.mjs"
Cohesion: 0.20
Nodes (8): article, articles, catalog, category, home, hooks, indicator, site

### Community 184 - "test_auth.py"
Cohesion: 0.31
Nodes (4): _fake_update(), test_authorized_chat_passes(), test_missing_chat_id_blocks(), test_unauthorized_chat_replies_and_skips()

### Community 185 - ".mcp.json"
Cohesion: 0.33
Nodes (5): npx, uvx, context7, sqlite, @upstash/context7-mcp

### Community 186 - "_compute_next_by_id"
Cohesion: 0.33
Nodes (3): _compute_next_by_id(), _today_sp(), write_groups_index()

## Knowledge Gaps
- **5 isolated node(s):** `astro/tsconfigs/strict`, `npx`, `uvx`, `@upstash/context7-mcp`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 582 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **129 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `cli.py` to `cmd_scheduled_collect`, `test_scheduler.py`, `BuildResult`, `authorized_only`, `pytest`, `ga4/collect.py`, `sqlite3`, `connection.py`, `handlers.py`, `get_active_schedule`, `test_builder.py`, `get_connection`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `npx`, `uvx` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06347469220246238 - nodes in this community are weakly interconnected._
- **Why does `deploy()` connect `BuildResult` to `cmd_scheduled_collect`, `builder.py`, `BuildResult`, `cli.py`, `AGENTS.md`, `connection.py`, `build_error_message`, `_compute_next_by_id`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1476923076923077 - nodes in this community are weakly interconnected._
- **Why does `build()` connect `test_builder.py` to `cmd_scheduled_collect`, `builder.py`, `BuildResult`, `pytest`, `BuildResult`, `cli.py`, `AGENTS.md`, `charts.py`, `connection.py`, `build_error_message`, `_compute_next_by_id`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._