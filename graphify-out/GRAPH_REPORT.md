# Graph Report - indicadores-economicos  (2026-12-01)

## Corpus Check
- 254 files · ~403,032 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 7, .sqlite 1, .db 1)

## Summary
- 1279 nodes · 3154 edges · 163 communities (40 shown, 123 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 134 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `009e039a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- IBGESIDRAConnector
- builder.py
- get_connection
- test_aggregations.py
- get_active_schedule
- charts.py
- report.py
- test_scheduler.py
- package.json
- is_cron_match
- test_wage.py
- AGENTS.md
- notifications.py
- formatters.py
- format.ts
- IndicatorTableHistory.astro
- BaseLayout.astro
- [category]/index.astro
- test_formatters.py
- data.ts
- pages/[slug].astro
- handlers.py
- comparar/[slug].astro
- build_error_message
- connection.py
- test_builder.py
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- scheduler.py
- allowBuilds
- cli.py
- precommit.sh
- validate-build.sh
- validate-fase2-build.sh
- inspect-db.sh
- install_cron.sh
- install_systemd.sh
- regenerate-comparisons.sh
- setup.sh
- validate-fase3-build.sh
- deploy
- formatMonthYear
- formatPercent
- errors_message
- _no_pagination_pause
- BaseException
- Any
- gsc_collect_error_message
- ParseError
- date
- fixture
- indicadores-economicos

## God Nodes (most connected - your core abstractions)
1. `get_connection()` - 66 edges
2. `build()` - 38 edges
3. `apply_pending_migrations()` - 35 edges
4. `Indicator` - 29 edges
5. `get_active_schedule()` - 28 edges
6. `list_values()` - 28 edges
7. `IndicatorValue` - 27 edges
8. `IBGESIDRAConnector` - 27 edges
9. `recompute_aggregations()` - 27 edges
10. `BCBSGSConnector` - 26 edges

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

## Communities (163 total, 123 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.07
Nodes (33): execute(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days() (+25 more)

### Community 1 - "IBGESIDRAConnector"
Cohesion: 0.16
Nodes (6): BaseConnector, ConnectorError, FetchError, get_connector(), register(), _backoff()

### Community 2 - "builder.py"
Cohesion: 0.12
Nodes (19): group_codes(), _build_categories(), _compute_next_by_id(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), needs_rebuild() (+11 more)

### Community 3 - "get_connection"
Cohesion: 0.05
Nodes (45): work(), work(), work_all(), work(), work(), work(), _apply_pending_migrations(), _auth_ok() (+37 more)

### Community 4 - "test_aggregations.py"
Cohesion: 0.06
Nodes (45): metric_label(), metric_legend_suffix(), normalize_group(), RawDataPoint, accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates() (+37 more)

### Community 5 - "get_active_schedule"
Cohesion: 0.12
Nodes (17): estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates(), ReleaseEntry, _safe_date() (+9 more)

### Community 7 - "charts.py"
Cohesion: 0.15
Nodes (17): _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month(), _level_label(), _save_empty(), _style_axes() (+9 more)

### Community 8 - "report.py"
Cohesion: 0.06
Nodes (47): npx, uvx, context7, sqlite, @upstash/context7-mcp, test_gsc_report_message_lists_sections(), fetch_all(), collect() (+39 more)

### Community 9 - "test_scheduler.py"
Cohesion: 0.17
Nodes (16): work_single(), should_collect(), _ind(), _no_pagination_pause(), _seed_indicator(), test_backfill_calls_connector_with_no_since(), test_collect_single_handles_fetch_error(), test_collect_single_idempotent_second_run() (+8 more)

### Community 10 - "package.json"
Cohesion: 0.08
Nodes (30): astro, @astrojs/check, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, @types/node (+22 more)

### Community 11 - "is_cron_match"
Cohesion: 0.09
Nodes (8): is_cron_match(), is_due(), next_run(), validate_frequency(), TestIsCronMatch, TestIsDue, TestNextRun, TestValidateFrequency

### Community 12 - "test_wage.py"
Cohesion: 0.21
Nodes (10): _Point, _series(), test_empty_series(), test_highlights_2026_step(), test_steps_collapse_identical_months(), derive_highlights(), derive_steps(), _pct() (+2 more)

### Community 13 - "AGENTS.md"
Cohesion: 0.07
Nodes (25): 10. Antes de dizer que terminou, 11. Workflows (runbooks), 12. graphify, 1. Regras de ambiente (leia antes de executar qualquer coisa), 2. O projeto, 3. Stack, 4. Estrutura, 5. Comandos (+17 more)

### Community 14 - "notifications.py"
Cohesion: 0.12
Nodes (19): _credentials(), send_build_error(), send_build_success(), send_collect_error(), send_collect_success(), send_deploy_error(), send_deploy_success(), send_gsc_collect_error() (+11 more)

### Community 15 - "formatters.py"
Cohesion: 0.12
Nodes (23): collect_error_message(), collect_starting_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_iso_local(), _fmt_month(), _fmt_number() (+15 more)

### Community 16 - "format.ts"
Cohesion: 0.14
Nodes (12): Props, formatted, Props, IndicatorSummary, IndicatorUnit, IndicatorValue, CATEGORY_LABEL, CATEGORY_SLUG (+4 more)

### Community 17 - "IndicatorTableHistory.astro"
Cohesion: 0.12
Nodes (19): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+11 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.09
Nodes (14): year, navItems, Props, Props, canonicalUrl, Props, formatDateLong(), { calendar } (+6 more)

### Community 19 - "[category]/index.astro"
Cohesion: 0.12
Nodes (18): colorClass, label, Props, CategoryKey, categoryLabel(), categorySlug(), CATEGORY_DESCRIPTIONS, { categoryKey } (+10 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.13
Nodes (23): wrapper(), build_success_message(), collect_result_message(), collect_summary_message(), status_message(), unauthorized_message(), _BuildLog, _Indicator (+15 more)

### Community 21 - "data.ts"
Cohesion: 0.11
Nodes (17): CalendarEntry, CalendarIndex, CategorySection, DATA_DIR, Frequency, GroupIndicatorRef, GroupLatest, GroupLatestEntry (+9 more)

### Community 22 - "pages/[slug].astro"
Cohesion: 0.14
Nodes (14): escape(), inline(), renderMarkdown(), detail, index, jsonLd, last12mStr, longHtml (+6 more)

### Community 23 - "handlers.py"
Cohesion: 0.10
Nodes (27): authorized_only(), help_message(), cmd_agendamento(), cmd_agendar(), cmd_cancelar(), cmd_coletar(), list_codes(), cmd_erros() (+19 more)

### Community 24 - "comparar/[slug].astro"
Cohesion: 0.18
Nodes (8): Props, Group, loadGroups(), getStaticPaths(), { group }, jsonLd, meta, Props

### Community 25 - "build_error_message"
Cohesion: 0.40
Nodes (4): build_error_message(), deploy_error_message(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "connection.py"
Cohesion: 0.17
Nodes (15): test_deploy_success(), batch_update_aggregations(), CollectionLog, executescript(), finish_build_log(), list_active_indicators(), list_recent_collection_errors(), list_recent_collection_logs() (+7 more)

### Community 27 - "test_builder.py"
Cohesion: 0.21
Nodes (15): build(), _now_sp_iso(), _seed_ipca(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts(), test_build_no_changes_still_ensures_groups_json(), test_build_writes_calendar_json_sorted() (+7 more)

### Community 28 - "vercel.json"
Cohesion: 0.33
Nodes (5): buildCommand, framework, installCommand, outputDirectory, redirects

### Community 29 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 30 - "Astro Starter Kit: Minimal"
Cohesion: 0.40
Nodes (4): Astro Starter Kit: Minimal, 🧞 Commands, 🚀 Project Structure, 👀 Want to learn more?

### Community 31 - "scheduler.py"
Cohesion: 0.23
Nodes (12): backfill_indicator(), collect_single(), _has_value_for_month(), _next_since(), _parse_iso_datetime(), run_all(), _run_collection(), test_get_last_value_date_none_for_empty() (+4 more)

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "cli.py"
Cohesion: 0.08
Nodes (28): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+20 more)

### Community 53 - "deploy"
Cohesion: 0.20
Nodes (12): 9. Não fazer, work(), _build_commit_message(), BuildResult, deploy(), _porcelain_paths(), _git_calls_recorder(), test_build_commit_message_format() (+4 more)

### Community 54 - "formatMonthYear"
Cohesion: 0.17
Nodes (9): articles, codes, collections, loadIndex(), formatMonthYear(), articles, series, jsonLd (+1 more)

### Community 55 - "formatPercent"
Cohesion: 0.23
Nodes (11): Props, formatAdjustment(), Props, steps, adjustment, formatAdjustment(), Props, IndicatorDetail (+3 more)

### Community 57 - "errors_message"
Cohesion: 0.67
Nodes (3): errors_message(), work(), test_errors_message_empty()

### Community 59 - "BaseException"
Cohesion: 0.23
Nodes (13): IBGESIDRAConnector, _load_fixture(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+5 more)

### Community 64 - "date"
Cohesion: 0.38
Nodes (7): deploy_success_message(), publish_summary_message(), test_deploy_success_message(), test_publish_summary_message_full_success(), test_publish_summary_message_no_changes_in_build(), test_publish_summary_message_no_changes_in_deploy(), DeployResult

### Community 65 - "fixture"
Cohesion: 0.18
Nodes (12): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+4 more)

## Knowledge Gaps
- **5 isolated node(s):** `astro/tsconfigs/strict`, `indicadores-economicos`, `npx`, `uvx`, `@upstash/context7-mcp`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 457 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **123 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `cli.py`, `test_aggregations.py`, `report.py`, `test_scheduler.py`, `formatters.py`, `deploy`, `handlers.py`, `errors_message`, `connection.py`, `test_builder.py`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `indicadores-economicos`, `npx` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06549051055867415 - nodes in this community are weakly interconnected._
- **Why does `build()` connect `test_builder.py` to `cli.py`, `builder.py`, `get_connection`, `test_aggregations.py`, `charts.py`, `notifications.py`, `deploy`, `connection.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12310606060606061 - nodes in this community are weakly interconnected._
- **Why does `deploy()` connect `deploy` to `date`, `cli.py`, `builder.py`, `get_connection`, `AGENTS.md`, `notifications.py`, `connection.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._