# Graph Report - indicadores-economicos  (2026-12-01)

## Corpus Check
- 256 files · ~403,707 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 7, .sqlite 1, .db 1)

## Summary
- 1296 nodes · 3198 edges · 168 communities (46 shown, 122 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 135 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d2959483`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- IBGESIDRAConnector
- builder.py
- get_active_schedule
- test_aggregations.py
- get_indicator_by_code
- charts.py
- ga4/collect.py
- report.py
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
- test_handlers_schedule.py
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
- formatPercent
- cmd_scheduled_collect
- Indicator
- release_calendar.py
- pathlib
- deploy
- test_scheduler.py
- canonical_path
- test_charts.py
- DeployResult
- indicadores-economicos
- .mcp.json
- sync_claude.py
- reproduce_bcb_fetch.py
- reproduce_sidra_fetch.py
- _today_sp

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
- `7. Operação (como roda em produção)` --references--> `is_due()`  [INFERRED]
  AGENTS.md → pipeline/core/cron.py
- `Hooks (`.claude/settings.json`)` --references--> `deploy()`  [INFERRED]
  CLAUDE.md → pipeline/core/builder.py
- `5. Comandos` --references--> `deploy()`  [INFERRED]
  AGENTS.md → pipeline/core/builder.py
- `9. Não fazer` --references--> `build()`  [INFERRED]
  AGENTS.md → pipeline/core/builder.py
- `9. Não fazer` --references--> `deploy()`  [INFERRED]
  AGENTS.md → pipeline/core/builder.py

## Import Cycles
- None detected.

## Communities (168 total, 122 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.07
Nodes (32): execute(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days(), resolve_range() (+24 more)

### Community 1 - "IBGESIDRAConnector"
Cohesion: 0.05
Nodes (35): BaseConnector, ConnectorError, FetchError, get_connector(), ParseError, RawDataPoint, register(), _backoff() (+27 more)

### Community 2 - "builder.py"
Cohesion: 0.15
Nodes (15): group_codes(), _build_categories(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), _now_sp_iso(), _parse_iso() (+7 more)

### Community 3 - "get_active_schedule"
Cohesion: 0.13
Nodes (13): work(), work(), get_active_schedule(), _row_to_schedule(), ScheduleOverride, set_active_schedule(), set_schedule_enabled(), update_schedule_run() (+5 more)

### Community 4 - "test_aggregations.py"
Cohesion: 0.06
Nodes (44): metric_label(), metric_legend_suffix(), normalize_group(), accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations() (+36 more)

### Community 5 - "get_indicator_by_code"
Cohesion: 0.21
Nodes (13): work_single(), backfill_indicator(), collect_single(), _has_value_for_month(), _next_since(), run_all(), _seed_indicator(), test_backfill_calls_connector_with_no_since() (+5 more)

### Community 7 - "charts.py"
Cohesion: 0.25
Nodes (8): _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month(), _level_label(), _save_empty(), _style_axes()

### Community 8 - "ga4/collect.py"
Cohesion: 0.17
Nodes (9): collect(), fetch(), main(), replace_window(), Report, resolve_range(), Row, test_refresh_rolls_back_all_tables_on_duplicate() (+1 more)

### Community 9 - "report.py"
Cohesion: 0.31
Nodes (14): test_gsc_report_message_lists_sections(), fetch_all(), list_indicator_slugs(), _appearance_labels(), build_briefing(), GscBriefing, _hygiene_counts(), _query_stats() (+6 more)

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
Cohesion: 0.10
Nodes (21): build_success_message(), collect_error_message(), collect_summary_message(), gsc_collect_error_message(), _credentials(), send_build_success(), send_collect_error(), send_collect_success() (+13 more)

### Community 15 - "formatters.py"
Cohesion: 0.11
Nodes (23): wrapper(), collect_starting_message(), errors_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_iso_local(), _fmt_number() (+15 more)

### Community 16 - "format.ts"
Cohesion: 0.11
Nodes (20): Props, Props, formatted, Props, IndicatorSummary, IndicatorUnit, CATEGORY_LABEL, CATEGORY_SLUG (+12 more)

### Community 17 - "IndicatorTableHistory.astro"
Cohesion: 0.13
Nodes (15): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+7 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.08
Nodes (17): Props, year, Props, canonicalUrl, Props, Group, loadGroups(), { groups } (+9 more)

### Community 19 - "[category]/index.astro"
Cohesion: 0.10
Nodes (25): categories, currentCategory, index, navItems, colorClass, label, Props, CategoryKey (+17 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.15
Nodes (21): collect_result_message(), _fmt_month(), indicators_message(), status_message(), work(), _BuildLog, _Indicator, test_collect_error_message_contains_code() (+13 more)

### Community 21 - "data.ts"
Cohesion: 0.10
Nodes (18): CalendarEntry, CalendarIndex, CategorySection, DATA_DIR, Frequency, GroupIndicatorRef, GroupLatest, GroupLatestEntry (+10 more)

### Community 22 - "pages/[slug].astro"
Cohesion: 0.13
Nodes (15): escape(), inline(), renderMarkdown(), detail, getStaticPaths(), index, jsonLd, last12mStr (+7 more)

### Community 23 - "handlers.py"
Cohesion: 0.09
Nodes (27): authorized_only(), help_message(), cmd_agendamento(), cmd_agendar(), cmd_cancelar(), cmd_coletar(), cmd_erros(), cmd_help() (+19 more)

### Community 24 - "test_builder.py"
Cohesion: 0.19
Nodes (15): build(), needs_rebuild(), db_conn(), _seed_ipca(), site_dirs(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts() (+7 more)

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "connection.py"
Cohesion: 0.15
Nodes (22): _run_collection(), batch_update_aggregations(), BuildLog, CollectionLog, executescript(), fetch_one(), finish_build_log(), finish_collection_log() (+14 more)

### Community 27 - "test_handlers_schedule.py"
Cohesion: 0.27
Nodes (7): _context(), _run(), TestCmdAgendamento, TestCmdAgendar, TestCmdPausar, TestCmdRetomar, _update()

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
Cohesion: 0.19
Nodes (7): access_token(), main(), parser(), article_url(), main(), read_sitemap(), verify_publication()

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "cli.py"
Cohesion: 0.16
Nodes (22): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+14 more)

### Community 53 - "get_connection"
Cohesion: 0.12
Nodes (16): work(), list_codes(), work_all(), work(), work(), _auth_ok(), db_path(), db_conn() (+8 more)

### Community 54 - "formatMonthYear"
Cohesion: 0.16
Nodes (8): links, Props, articles, codes, collections, articles, series, jsonLd

### Community 55 - "formatPercent"
Cohesion: 0.23
Nodes (11): Props, formatAdjustment(), Props, steps, adjustment, formatAdjustment(), Props, IndicatorDetail (+3 more)

### Community 56 - "cmd_scheduled_collect"
Cohesion: 0.27
Nodes (7): cmd_scheduled_collect(), _args(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes, TestScheduledCollectSkips

### Community 57 - "Indicator"
Cohesion: 0.20
Nodes (13): _compute_next_by_id(), estimated_next_release(), next_release_for(), _ind(), test_estimated_next_release_clamps_day_to_month_length(), test_estimated_next_release_rolls_forward_when_past(), test_estimated_next_release_two_months_after_reference(), test_next_release_falls_back_to_estimate() (+5 more)

### Community 58 - "release_calendar.py"
Cohesion: 0.16
Nodes (9): fetch_ibge_calendar(), _match_code(), _parse_release_date(), refresh_official_dates(), ReleaseEntry, _safe_date(), test_match_code_distinguishes_ipca_variants(), test_parse_release_date() (+1 more)

### Community 59 - "pathlib"
Cohesion: 0.34
Nodes (7): coverage(), covered_days(), main(), pages(), queries(), Window, test_editorial_windows_do_not_multiply_page_or_query_metrics()

### Community 60 - "deploy"
Cohesion: 0.20
Nodes (11): work(), _build_commit_message(), BuildResult, deploy(), _porcelain_paths(), _git_calls_recorder(), test_build_commit_message_format(), test_deploy_no_changes() (+3 more)

### Community 61 - "test_scheduler.py"
Cohesion: 0.23
Nodes (10): _parse_iso_datetime(), should_collect(), db_conn(), _ind(), _no_pagination_pause(), test_should_collect_biweekly_threshold(), test_should_collect_daily_threshold(), test_should_collect_monthly_recent_returns_false() (+2 more)

### Community 63 - "canonical_path"
Cohesion: 0.27
Nodes (10): test_canonical_apex_indicator(), test_canonical_keeps_png(), test_canonical_strips_index_html(), test_published_path_matches_slug_and_static(), test_www_and_index_flags(), canonical_path(), is_asset_path(), is_index_html() (+2 more)

### Community 64 - "test_charts.py"
Cohesion: 0.24
Nodes (9): _make_daily_values(), _make_values(), test_current_year_chart_daily_to_monthly_writes_png(), test_current_year_chart_mode_none_writes_png(), test_current_year_chart_with_no_year_data(), test_current_year_chart_writes_png(), test_history_chart_daily_to_monthly_writes_png(), test_history_chart_mode_none_writes_png() (+1 more)

### Community 65 - "DeployResult"
Cohesion: 0.32
Nodes (8): deploy_success_message(), publish_summary_message(), send_deploy_success(), test_deploy_success_message(), test_publish_summary_message_full_success(), test_publish_summary_message_no_changes_in_build(), test_publish_summary_message_no_changes_in_deploy(), DeployResult

### Community 163 - ".mcp.json"
Cohesion: 0.33
Nodes (5): npx, uvx, context7, sqlite, @upstash/context7-mcp

## Knowledge Gaps
- **5 isolated node(s):** `astro/tsconfigs/strict`, `indicadores-economicos`, `npx`, `uvx`, `@upstash/context7-mcp`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 466 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **122 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `cli.py`, `get_active_schedule`, `test_aggregations.py`, `get_indicator_by_code`, `ga4/collect.py`, `pathlib`, `formatters.py`, `test_formatters.py`, `handlers.py`, `cmd_scheduled_collect`, `test_builder.py`, `connection.py`, `test_handlers_schedule.py`, `deploy`, `test_scheduler.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `astro/tsconfigs/strict`, `indicadores-economicos`, `npx` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06683878370625358 - nodes in this community are weakly interconnected._
- **Why does `GscClient` connect `datetime` to `cli.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `IBGESIDRAConnector` be split into smaller, more focused modules?**
  _Cohesion score 0.05025773195876289 - nodes in this community are weakly interconnected._
- **Why does `RawDataPoint` connect `IBGESIDRAConnector` to `test_builder.py`, `connection.py`, `test_aggregations.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._