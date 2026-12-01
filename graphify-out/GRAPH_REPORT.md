# Graph Report - indicadores-economicos  (2026-12-01)

## Corpus Check
- 258 files · ~404,931 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 7, .sqlite 1, .db 1)

## Summary
- 1317 nodes · 3233 edges · 167 communities (45 shown, 122 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 135 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `af79d071`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- IBGESIDRAConnector
- builder.py
- __main__.py
- test_aggregations.py
- scheduler.py
- test_comparison_charts.py
- ga4/collect.py
- test_cli_gsc.py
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
- test_builder.py
- build_error_message
- connection.py
- pathlib
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- argparse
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
- get_connection
- formatMonthYear
- gsc_report_message
- cmd_scheduled_collect
- send_collect_success
- release_calendar.py
- pathlib
- deploy
- unauthorized_message
- canonical_path
- _parse_last_run
- DeployResult
- indicadores-economicos
- .mcp.json
- sync_claude.py
- reproduce_bcb_fetch.py
- reproduce_sidra_fetch.py

## God Nodes (most connected - your core abstractions)
1. `get_connection()` - 66 edges
2. `build()` - 38 edges
3. `apply_pending_migrations()` - 35 edges
4. `Indicator` - 29 edges
5. `get_active_schedule()` - 28 edges
6. `list_values()` - 28 edges
7. `IBGESIDRAConnector` - 27 edges
8. `IndicatorValue` - 27 edges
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

## Communities (167 total, 122 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.07
Nodes (31): execute(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days(), resolve_range() (+23 more)

### Community 1 - "IBGESIDRAConnector"
Cohesion: 0.05
Nodes (35): BaseConnector, ConnectorError, FetchError, get_connector(), ParseError, RawDataPoint, register(), _backoff() (+27 more)

### Community 2 - "builder.py"
Cohesion: 0.11
Nodes (18): group_codes(), _build_categories(), _compute_next_by_id(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), _now_sp_iso() (+10 more)

### Community 3 - "__main__.py"
Cohesion: 0.15
Nodes (5): _apply_pending_migrations(), build_application(), main(), _path_from_env(), setup_logging()

### Community 4 - "test_aggregations.py"
Cohesion: 0.12
Nodes (28): accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), pct_change(), _propagate_monthly_to_all(), recompute_aggregations() (+20 more)

### Community 5 - "scheduler.py"
Cohesion: 0.12
Nodes (30): work_single(), backfill_indicator(), collect_single(), _has_value_for_month(), _next_since(), _parse_iso_datetime(), run_all(), _run_collection() (+22 more)

### Community 7 - "test_comparison_charts.py"
Cohesion: 0.06
Nodes (35): metric_label(), metric_legend_suffix(), normalize_group(), _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month() (+27 more)

### Community 8 - "ga4/collect.py"
Cohesion: 0.17
Nodes (8): collect(), fetch(), main(), replace_window(), Report, resolve_range(), test_refresh_rolls_back_all_tables_on_duplicate(), test_short_second_page_is_rejected()

### Community 9 - "test_cli_gsc.py"
Cohesion: 0.21
Nodes (10): test_gsc_report_message_lists_sections(), cmd_gsc_sites(), GscCollectResult, GscError, GscBriefing, Totals, test_gsc_collect_success(), test_gsc_report_sends_telegram() (+2 more)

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
Cohesion: 0.06
Nodes (26): 10. Antes de dizer que terminou, 11. Workflows (runbooks), 12. graphify, 1. Regras de ambiente (leia antes de executar qualquer coisa), 2. O projeto, 3. Stack, 4. Estrutura, 5. Comandos (+18 more)

### Community 14 - "notifications.py"
Cohesion: 0.13
Nodes (17): build_success_message(), collect_error_message(), gsc_collect_error_message(), _credentials(), send_build_success(), send_collect_error(), send_gsc_collect_error(), send_gsc_report() (+9 more)

### Community 15 - "formatters.py"
Cohesion: 0.14
Nodes (17): collect_starting_message(), errors_message(), _fmt_iso_local(), _fmt_month(), _fmt_number(), _fmt_pct(), _fmt_value(), format_schedule() (+9 more)

### Community 16 - "format.ts"
Cohesion: 0.12
Nodes (18): Props, Props, formatted, Props, IndicatorSummary, IndicatorUnit, IndicatorValue, CATEGORY_LABEL (+10 more)

### Community 17 - "IndicatorTableHistory.astro"
Cohesion: 0.10
Nodes (25): groups, monthIndexByDate, monthlyValues, Props, years, formatAdjustment(), Props, steps (+17 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.09
Nodes (14): year, Props, Props, canonicalUrl, Props, structuredData, structuredJson, { calendar } (+6 more)

### Community 19 - "[category]/index.astro"
Cohesion: 0.09
Nodes (26): categories, currentCategory, index, navItems, colorClass, label, Props, CategoryKey (+18 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.20
Nodes (16): collect_result_message(), _BuildLog, _Indicator, test_collect_error_message_contains_code(), test_collect_result_error(), test_collect_result_formats_brl(), test_collect_result_no_changes(), test_collect_result_success() (+8 more)

### Community 21 - "data.ts"
Cohesion: 0.08
Nodes (25): Props, CalendarEntry, CalendarIndex, CategorySection, DATA_DIR, Frequency, Group, GroupIndicatorRef (+17 more)

### Community 22 - "pages/[slug].astro"
Cohesion: 0.14
Nodes (14): escape(), inline(), renderMarkdown(), detail, index, jsonLd, last12mStr, longHtml (+6 more)

### Community 23 - "handlers.py"
Cohesion: 0.06
Nodes (45): authorized_only(), help_message(), cmd_agendamento(), cmd_agendar(), work(), cmd_cancelar(), cmd_coletar(), list_codes() (+37 more)

### Community 24 - "test_builder.py"
Cohesion: 0.15
Nodes (19): build(), needs_rebuild(), _seed_ipca(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts(), test_build_no_changes_still_ensures_groups_json(), test_build_writes_calendar_json_sorted() (+11 more)

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "connection.py"
Cohesion: 0.21
Nodes (13): batch_update_aggregations(), BuildLog, CollectionLog, executescript(), finish_collection_log(), list_recent_collection_errors(), list_recent_collection_logs(), record_skipped_collection() (+5 more)

### Community 27 - "pathlib"
Cohesion: 0.18
Nodes (3): check_article(), main(), Page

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
Cohesion: 0.20
Nodes (7): access_token(), main(), parser(), article_url(), main(), read_sitemap(), verify_publication()

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "cli.py"
Cohesion: 0.24
Nodes (17): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+9 more)

### Community 53 - "get_connection"
Cohesion: 0.12
Nodes (15): work_all(), work(), _auth_ok(), db_path(), db_conn(), db_conn(), site_dirs(), db_conn() (+7 more)

### Community 54 - "formatMonthYear"
Cohesion: 0.12
Nodes (11): links, Props, articles, codes, collections, formatMonthYear(), articles, series (+3 more)

### Community 55 - "gsc_report_message"
Cohesion: 0.31
Nodes (9): _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_pos(), _fmt_query_line(), gsc_collect_success_message(), gsc_report_message(), _section() (+1 more)

### Community 56 - "cmd_scheduled_collect"
Cohesion: 0.27
Nodes (7): cmd_scheduled_collect(), _args(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes, TestScheduledCollectSkips

### Community 57 - "send_collect_success"
Cohesion: 0.50
Nodes (3): collect_summary_message(), send_collect_success(), test_collect_summary_mixed()

### Community 58 - "release_calendar.py"
Cohesion: 0.12
Nodes (17): estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates(), ReleaseEntry, _safe_date() (+9 more)

### Community 59 - "pathlib"
Cohesion: 0.37
Nodes (7): coverage(), covered_days(), main(), pages(), queries(), Window, test_editorial_windows_do_not_multiply_page_or_query_metrics()

### Community 60 - "deploy"
Cohesion: 0.24
Nodes (10): work(), _build_commit_message(), BuildResult, deploy(), _porcelain_paths(), _git_calls_recorder(), test_build_commit_message_format(), test_deploy_no_changes() (+2 more)

### Community 61 - "unauthorized_message"
Cohesion: 0.67
Nodes (3): wrapper(), unauthorized_message(), test_unauthorized_message()

### Community 63 - "canonical_path"
Cohesion: 0.19
Nodes (20): fetch_all(), list_indicator_slugs(), _appearance_labels(), build_briefing(), _hygiene_counts(), _query_stats(), QueryStat, _top_landing_by_query() (+12 more)

### Community 65 - "DeployResult"
Cohesion: 0.32
Nodes (8): deploy_success_message(), publish_summary_message(), send_deploy_success(), test_deploy_success_message(), test_publish_summary_message_full_success(), test_publish_summary_message_no_changes_in_build(), test_publish_summary_message_no_changes_in_deploy(), DeployResult

### Community 163 - ".mcp.json"
Cohesion: 0.33
Nodes (5): npx, uvx, context7, sqlite, @upstash/context7-mcp

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 477 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **122 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `cli.py`, `__main__.py`, `test_aggregations.py`, `scheduler.py`, `test_comparison_charts.py`, `ga4/collect.py`, `test_cli_gsc.py`, `formatters.py`, `handlers.py`, `cmd_scheduled_collect`, `test_builder.py`, `connection.py`, `pathlib`, `deploy`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06944444444444445 - nodes in this community are weakly interconnected._
- **Why does `deploy()` connect `deploy` to `cli.py`, `builder.py`, `DeployResult`, `AGENTS.md`, `cmd_scheduled_collect`, `build_error_message`, `connection.py`, `test_builder.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `IBGESIDRAConnector` be split into smaller, more focused modules?**
  _Cohesion score 0.050073637702503684 - nodes in this community are weakly interconnected._
- **Why does `GscClient` connect `datetime` to `cli.py`, `test_cli_gsc.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._