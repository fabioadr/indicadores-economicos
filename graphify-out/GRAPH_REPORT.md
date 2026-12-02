# Graph Report - indicadores-economicos  (2026-12-02)

## Corpus Check
- 278 files · ~413,261 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 9, .sqlite 1, .db 1)

## Summary
- 1471 nodes · 3665 edges · 179 communities (50 shown, 129 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3a9d2c91`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- builder.py
- test_scheduler.py
- pytest
- release_calendar.py
- test_comparison_charts.py
- i18n.ts
- cli.py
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
- connection.py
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
- __main__.py
- handlers.py
- localized-content.test.mjs
- test_builder.py
- get_connection
- pathlib
- cmd_scheduled_collect
- indicadores-economicos
- reproduce_bcb_fetch.py
- deploy
- localized-content-loader.ts
- IndicatorCard.astro
- devDependencies
- content.config.ts
- unauthorized_message
- scripts
- _parse_last_run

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

## Communities (179 total, 129 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.06
Nodes (33): execute(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days() (+25 more)

### Community 1 - "base.py"
Cohesion: 0.19
Nodes (5): BaseConnector, ConnectorError, FetchError, get_connector(), register()

### Community 2 - "builder.py"
Cohesion: 0.13
Nodes (18): group_codes(), _build_categories(), _compute_next_by_id(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), needs_rebuild() (+10 more)

### Community 3 - "test_scheduler.py"
Cohesion: 0.14
Nodes (19): work_single(), collect_single(), _parse_iso_datetime(), should_collect(), db_conn(), _ind(), _no_pagination_pause(), _seed_indicator() (+11 more)

### Community 4 - "pytest"
Cohesion: 0.06
Nodes (58): accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), pct_change(), _propagate_monthly_to_all(), recompute_aggregations() (+50 more)

### Community 5 - "release_calendar.py"
Cohesion: 0.12
Nodes (18): estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates(), ReleaseEntry, _safe_date() (+10 more)

### Community 7 - "test_comparison_charts.py"
Cohesion: 0.43
Nodes (6): _seed(), test_build_groups_payload_aligns_latest_common_date(), test_build_groups_payload_empty_when_one_indicator_missing_data(), test_generate_comparison_chart_all_null_returns_false_and_writes_placeholder(), test_generate_comparison_chart_mixed_metrics_step_and_line(), test_generate_comparison_chart_writes_valid_png()

### Community 8 - "i18n.ts"
Cohesion: 0.08
Nodes (38): links, Props, navItems, Props, year, currentCategory, homeHref, index (+30 more)

### Community 9 - "cli.py"
Cohesion: 0.19
Nodes (22): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+14 more)

### Community 10 - "package.json"
Cohesion: 0.14
Nodes (18): astro, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, dependencies, astro@^7.4.13 (+10 more)

### Community 11 - "is_cron_match"
Cohesion: 0.09
Nodes (8): is_cron_match(), is_due(), next_run(), validate_frequency(), TestIsCronMatch, TestIsDue, TestNextRun, TestValidateFrequency

### Community 12 - "test_wage.py"
Cohesion: 0.21
Nodes (10): _Point, _series(), test_empty_series(), test_highlights_2026_step(), test_steps_collapse_identical_months(), derive_highlights(), derive_steps(), _pct() (+2 more)

### Community 13 - "AGENTS.md"
Cohesion: 0.06
Nodes (26): 10. Antes de dizer que terminou, 11. Workflows (runbooks), 12. graphify, 1. Regras de ambiente (leia antes de executar qualquer coisa), 2. O projeto, 3. Stack, 4. Estrutura, 5. Comandos (+18 more)

### Community 14 - "notifications.py"
Cohesion: 0.12
Nodes (19): collect_error_message(), gsc_collect_error_message(), gsc_collect_success_message(), _credentials(), send_collect_error(), send_collect_success(), send_gsc_collect_error(), send_gsc_collect_success() (+11 more)

### Community 15 - "_fmt_iso_local"
Cohesion: 0.18
Nodes (10): errors_message(), _fmt_iso_local(), format_schedule(), logs_message(), status_message(), work(), work(), test_errors_message_empty() (+2 more)

### Community 16 - "format.ts"
Cohesion: 0.10
Nodes (29): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+21 more)

### Community 17 - "IndicatorCard.astro"
Cohesion: 0.10
Nodes (26): ChartAsset, Props, description, name, Props, formatAdjustment(), name, Props (+18 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.13
Nodes (8): defaultAlternate, locale, Props, structuredData, structuredJson, meta, meta, meta

### Community 19 - "BCBSGSConnector"
Cohesion: 0.17
Nodes (12): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+4 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.19
Nodes (19): collect_result_message(), collect_summary_message(), _fmt_month(), indicators_message(), work(), _BuildLog, _Indicator, test_collect_error_message_contains_code() (+11 more)

### Community 21 - "data.ts"
Cohesion: 0.06
Nodes (34): Props, Props, calendarIndicatorName(), calendarMessages, indicatorNames, ptBR, TranslatedNames, CalendarEntry (+26 more)

### Community 22 - "charts.py"
Cohesion: 0.07
Nodes (27): metric_label(), metric_legend_suffix(), normalize_group(), _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month() (+19 more)

### Community 23 - "connection.py"
Cohesion: 0.17
Nodes (19): backfill_indicator(), _has_value_for_month(), _next_since(), run_all(), _run_collection(), BuildLog, CollectionLog, executescript() (+11 more)

### Community 24 - "IBGESIDRAConnector"
Cohesion: 0.17
Nodes (13): _load_fixture(), _no_pagination_pause(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+5 more)

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "pages/[slug].astro"
Cohesion: 0.13
Nodes (15): escape(), inline(), renderMarkdown(), detail, getStaticPaths(), index, jsonLd, last12mStr (+7 more)

### Community 27 - "get_active_schedule"
Cohesion: 0.13
Nodes (14): work(), work(), get_active_schedule(), _row_to_schedule(), ScheduleOverride, set_active_schedule(), set_schedule_enabled(), update_schedule_next_run() (+6 more)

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
Cohesion: 0.07
Nodes (16): build_card(), main(), main(), _parse_since(), access_token(), main(), parser(), article_url() (+8 more)

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "BuildResult"
Cohesion: 0.36
Nodes (12): build_success_message(), deploy_success_message(), publish_summary_message(), send_build_success(), send_deploy_success(), test_build_success_message(), test_deploy_success_message(), test_publish_summary_message_full_success() (+4 more)

### Community 53 - "ParseError"
Cohesion: 0.26
Nodes (3): ParseError, RawDataPoint, IBGESIDRAConnector

### Community 54 - "formatMonthYear"
Cohesion: 0.08
Nodes (26): links, Props, categories, CategoryKey, loadIndex(), categoryLabel(), categorySlug(), articles (+18 more)

### Community 55 - "formatters.py"
Cohesion: 0.21
Nodes (13): collect_starting_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_number(), _fmt_pct(), _fmt_pos(), _fmt_query_line() (+5 more)

### Community 57 - "__main__.py"
Cohesion: 0.27
Nodes (4): _apply_pending_migrations(), build_application(), main(), setup_logging()

### Community 58 - "handlers.py"
Cohesion: 0.09
Nodes (31): authorized_only(), cmd_agendamento(), cmd_agendar(), cmd_cancelar(), cmd_coletar(), cmd_erros(), cmd_help(), cmd_indicadores() (+23 more)

### Community 59 - "localized-content.test.mjs"
Cohesion: 0.09
Nodes (12): attributes, expected, site, i18nUrl, article, articles, catalog, category (+4 more)

### Community 60 - "test_builder.py"
Cohesion: 0.15
Nodes (18): build(), _now_sp_iso(), db_conn(), _seed_ipca(), site_dirs(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts() (+10 more)

### Community 61 - "get_connection"
Cohesion: 0.13
Nodes (14): work(), list_codes(), work_all(), work(), work(), db_conn(), db_conn(), apply_pending_migrations() (+6 more)

### Community 63 - "pathlib"
Cohesion: 0.06
Nodes (43): npx, uvx, context7, sqlite, @upstash/context7-mcp, test_gsc_report_message_lists_sections(), fetch_all(), collect() (+35 more)

### Community 64 - "cmd_scheduled_collect"
Cohesion: 0.27
Nodes (7): cmd_scheduled_collect(), _args(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes, TestScheduledCollectSkips

### Community 164 - "deploy"
Cohesion: 0.14
Nodes (12): 9. Não fazer, work(), _build_commit_message(), deploy(), _porcelain_paths(), _run_git(), _git_calls_recorder(), test_build_commit_message_format() (+4 more)

### Community 165 - "localized-content-loader.ts"
Cohesion: 0.22
Nodes (12): IndicatorIndex, common, institutionalPaths, isReviewed(), loadReviewedLocalizedContent(), originalPage(), LocalizedContent, localizedContentLocales (+4 more)

### Community 166 - "IndicatorCard.astro"
Cohesion: 0.25
Nodes (7): hasRelatedArticles, Props, destinationLocale, href, name, Props, IndicatorSummary

### Community 167 - "devDependencies"
Cohesion: 0.29
Nodes (7): @astrojs/check, @types/node, typescript, devDependencies, @astrojs/check@^0.9.12, @types/node@^25.9.12, typescript@^6.0.3

### Community 168 - "content.config.ts"
Cohesion: 0.33
Nodes (5): articles, articlesLoader, codes, collections, index

### Community 170 - "unauthorized_message"
Cohesion: 0.67
Nodes (3): wrapper(), unauthorized_message(), test_unauthorized_message()

### Community 172 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, astro, build, dev, preview

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 545 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **129 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `cmd_scheduled_collect`, `test_scheduler.py`, `deploy`, `pytest`, `test_comparison_charts.py`, `cli.py`, `_fmt_iso_local`, `test_formatters.py`, `connection.py`, `__main__.py`, `handlers.py`, `get_active_schedule`, `test_builder.py`, `pathlib`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06388666132050254 - nodes in this community are weakly interconnected._
- **Why does `deploy()` connect `deploy` to `cmd_scheduled_collect`, `BuildResult`, `builder.py`, `cli.py`, `AGENTS.md`, `build_error_message`, `test_builder.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12701612903225806 - nodes in this community are weakly interconnected._
- **Why does `build()` connect `test_builder.py` to `cmd_scheduled_collect`, `BuildResult`, `builder.py`, `deploy`, `pytest`, `cli.py`, `charts.py`, `connection.py`, `build_error_message`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._