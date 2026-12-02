# Graph Report - indicadores-economicos  (2026-12-02)

## Corpus Check
- 286 files · ~416,554 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 9, .sqlite 1, .db 1)

## Summary
- 1532 nodes · 3805 edges · 180 communities (48 shown, 132 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9fafebc3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- builder.py
- test_scheduler.py
- pytest
- release_calendar.py
- i18n.ts
- i18n.ts
- cli.py
- package.json
- is_cron_match
- test_wage.py
- AGENTS.md
- notifications.py
- client.py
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
- get_active_schedule
- get_active_schedule
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- validate_article_seo.py
- allowBuilds
- GscClient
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
- argparse
- handlers.py
- localized-routes.test.mjs
- test_builder.py
- get_connection
- pathlib
- cmd_scheduled_collect
- indicadores-economicos
- reproduce_bcb_fetch.py
- BuildResult
- localized-content-loader.ts
- scheduler.py
- LocalizedPage.astro
- collect
- unauthorized_message
- sync_claude.py
- reproduce_sidra_fetch.py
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

## Communities (180 total, 132 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.28
Nodes (14): execute(), fetch_one(), GscRow, finish_sync_log(), latest_stored_date(), start_sync_log(), upsert_appearance_daily(), upsert_page_daily() (+6 more)

### Community 1 - "base.py"
Cohesion: 0.16
Nodes (7): BaseConnector, ConnectorError, FetchError, get_connector(), register(), test_registry_resolves_bcb_sgs(), test_registry_resolves_ibge_sidra()

### Community 2 - "builder.py"
Cohesion: 0.12
Nodes (17): group_codes(), _build_categories(), _compute_next_by_id(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), _parse_iso() (+9 more)

### Community 3 - "test_scheduler.py"
Cohesion: 0.14
Nodes (17): work_single(), _parse_iso_datetime(), should_collect(), _ind(), _no_pagination_pause(), _seed_indicator(), test_backfill_starts_at_indicator_inception(), test_collect_single_handles_fetch_error() (+9 more)

### Community 4 - "pytest"
Cohesion: 0.06
Nodes (56): RawDataPoint, accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), pct_change(), _propagate_monthly_to_all() (+48 more)

### Community 5 - "release_calendar.py"
Cohesion: 0.12
Nodes (18): estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates(), ReleaseEntry, _safe_date() (+10 more)

### Community 7 - "i18n.ts"
Cohesion: 0.11
Nodes (22): alternates, Props, buttons, Props, VALID, indexTranslations(), isReviewed(), localeInfo (+14 more)

### Community 8 - "i18n.ts"
Cohesion: 0.09
Nodes (30): links, Props, navItems, Props, year, categories, currentCategory, homeHref (+22 more)

### Community 9 - "cli.py"
Cohesion: 0.16
Nodes (22): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+14 more)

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
Cohesion: 0.12
Nodes (18): gsc_collect_error_message(), gsc_collect_success_message(), _credentials(), send_build_error(), send_build_success(), send_collect_success(), send_deploy_success(), send_gsc_collect_error() (+10 more)

### Community 15 - "client.py"
Cohesion: 0.15
Nodes (5): fetch_access_token(), GscAuthError, GscConfigError, GscError, GscFetchError

### Community 16 - "format.ts"
Cohesion: 0.12
Nodes (25): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+17 more)

### Community 17 - "IndicatorCard.astro"
Cohesion: 0.08
Nodes (38): hasRelatedArticles, Props, destinationLocale, href, name, Props, ChartAsset, Props (+30 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.13
Nodes (8): defaultAlternate, locale, Props, structuredData, structuredJson, meta, meta, meta

### Community 19 - "BCBSGSConnector"
Cohesion: 0.18
Nodes (11): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+3 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.16
Nodes (21): collect_result_message(), collect_summary_message(), _fmt_month(), indicators_message(), work(), _BuildLog, _Indicator, test_collect_error_message_contains_code() (+13 more)

### Community 21 - "data.ts"
Cohesion: 0.06
Nodes (35): Props, Props, calendarIndicatorName(), calendarMessages, indicatorNames, ptBR, TranslatedNames, CalendarEntry (+27 more)

### Community 22 - "charts.py"
Cohesion: 0.07
Nodes (33): metric_label(), metric_legend_suffix(), normalize_group(), _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month() (+25 more)

### Community 23 - "connection.py"
Cohesion: 0.23
Nodes (14): CollectionLog, executescript(), finish_build_log(), finish_collection_log(), get_last_successful_build(), list_recent_collection_errors(), list_recent_collection_logs(), record_skipped_collection() (+6 more)

### Community 24 - "IBGESIDRAConnector"
Cohesion: 0.24
Nodes (12): IBGESIDRAConnector, _load_fixture(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+4 more)

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (5): build_error_message(), deploy_error_message(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "get_active_schedule"
Cohesion: 0.26
Nodes (8): _context(), _run(), TestCmdAgendamento, TestCmdAgendar, TestCmdPausar, TestCmdRetomar, _update(), get_active_schedule()

### Community 27 - "get_active_schedule"
Cohesion: 0.12
Nodes (14): work(), work(), work(), _row_to_schedule(), ScheduleOverride, set_active_schedule(), set_schedule_enabled(), update_schedule_next_run() (+6 more)

### Community 28 - "vercel.json"
Cohesion: 0.33
Nodes (5): buildCommand, framework, installCommand, outputDirectory, redirects

### Community 29 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 30 - "Astro Starter Kit: Minimal"
Cohesion: 0.40
Nodes (4): Astro Starter Kit: Minimal, 🧞 Commands, 🚀 Project Structure, 👀 Want to learn more?

### Community 31 - "validate_article_seo.py"
Cohesion: 0.13
Nodes (5): build_card(), main(), check_article(), main(), Page

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "GscClient"
Cohesion: 0.19
Nodes (6): GscClient, GscSite, test_list_sites(), test_query_403_is_auth_error(), test_query_500_exhausted_raises_fetch_error(), test_query_paginates_and_maps_rows()

### Community 54 - "formatMonthYear"
Cohesion: 0.06
Nodes (32): links, Props, loadIndex(), escape(), inline(), renderMarkdown(), articles, series (+24 more)

### Community 55 - "formatters.py"
Cohesion: 0.13
Nodes (21): collect_starting_message(), errors_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_iso_local(), _fmt_number(), _fmt_pct() (+13 more)

### Community 57 - "argparse"
Cohesion: 0.18
Nodes (7): access_token(), main(), parser(), article_url(), main(), read_sitemap(), verify_publication()

### Community 58 - "handlers.py"
Cohesion: 0.10
Nodes (26): authorized_only(), help_message(), cmd_agendamento(), cmd_agendar(), cmd_cancelar(), cmd_coletar(), cmd_erros(), cmd_help() (+18 more)

### Community 59 - "localized-routes.test.mjs"
Cohesion: 0.05
Nodes (30): articleId, indicator, latest, localizedText, manifest, originalArticleBody, pages, publishedDate (+22 more)

### Community 60 - "test_builder.py"
Cohesion: 0.18
Nodes (16): build(), needs_rebuild(), _now_sp_iso(), _seed_ipca(), site_dirs(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts() (+8 more)

### Community 61 - "get_connection"
Cohesion: 0.11
Nodes (17): work(), work_all(), work(), _apply_pending_migrations(), _auth_ok(), db_path(), db_conn(), db_conn() (+9 more)

### Community 63 - "pathlib"
Cohesion: 0.06
Nodes (46): npx, uvx, context7, sqlite, @upstash/context7-mcp, send_gsc_report(), test_gsc_report_message_lists_sections(), fetch_all() (+38 more)

### Community 64 - "cmd_scheduled_collect"
Cohesion: 0.23
Nodes (7): cmd_scheduled_collect(), _args(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes, TestScheduledCollectSkips

### Community 164 - "BuildResult"
Cohesion: 0.16
Nodes (20): build_success_message(), deploy_success_message(), publish_summary_message(), work(), test_build_success_message(), test_deploy_success_message(), test_publish_summary_message_full_success(), test_publish_summary_message_no_changes_in_build() (+12 more)

### Community 165 - "localized-content-loader.ts"
Cohesion: 0.10
Nodes (21): astro, astro@^7.4.13, articles, articlesLoader, codes, collections, index, IndicatorIndex (+13 more)

### Community 166 - "scheduler.py"
Cohesion: 0.21
Nodes (14): collect_error_message(), list_codes(), send_collect_error(), backfill_indicator(), collect_single(), _has_value_for_month(), _next_since(), run_all() (+6 more)

### Community 167 - "LocalizedPage.astro"
Cohesion: 0.12
Nodes (16): links, Props, categoryCodes, categorySeries, commonJsonLd, localizedCategory, localizedIndicators, localizedNames (+8 more)

### Community 168 - "collect"
Cohesion: 0.24
Nodes (8): collect(), _iter_days(), resolve_range(), FakeClient, test_collect_appearance_fail_soft(), test_collect_upserts_and_is_idempotent(), test_resolve_range_backfill_is_sixteen_months(), test_resolve_range_incremental_when_empty()

### Community 170 - "unauthorized_message"
Cohesion: 0.67
Nodes (3): wrapper(), unauthorized_message(), test_unauthorized_message()

## Knowledge Gaps
- **5 isolated node(s):** `astro/tsconfigs/strict`, `npx`, `uvx`, `@upstash/context7-mcp`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 579 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **132 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `cmd_scheduled_collect`, `test_scheduler.py`, `BuildResult`, `get_active_schedule`, `scheduler.py`, `pytest`, `cli.py`, `test_formatters.py`, `connection.py`, `charts.py`, `formatters.py`, `handlers.py`, `get_active_schedule`, `test_builder.py`, `pathlib`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `npx`, `uvx` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12043010752688173 - nodes in this community are weakly interconnected._
- **Why does `IndicatorValue` connect `builder.py` to `pytest`, `test_formatters.py`, `connection.py`, `charts.py`, `formatters.py`, `test_builder.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `test_scheduler.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1396011396011396 - nodes in this community are weakly interconnected._
- **Why does `build()` connect `test_builder.py` to `cmd_scheduled_collect`, `builder.py`, `BuildResult`, `pytest`, `scheduler.py`, `cli.py`, `AGENTS.md`, `notifications.py`, `charts.py`, `connection.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._