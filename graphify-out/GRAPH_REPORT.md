# Graph Report - indicadores-economicos  (2026-11-30)

## Corpus Check
- 146 files · ~379,984 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 7, .sqlite 1, .db 1)

## Summary
- 1134 nodes · 2989 edges · 66 communities (41 shown, 25 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 97 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `78ffb27b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- IBGESIDRAConnector
- builder.py
- cli.py
- test_aggregations.py
- get_active_schedule
- get_connection
- test_comparison_charts.py
- report.py
- release_calendar.py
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
- deploy
- context7
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- PeriodFilter.astro
- allowBuilds
- connection.py
- precommit.sh
- validate-build.sh
- validate-fase2-build.sh
- inspect-db.sh
- install_cron.sh
- install_systemd.sh
- regenerate-comparisons.sh
- setup.sh
- validate-fase3-build.sh
- test_scheduler.py
- test_builder.py
- test_handlers_schedule.py
- pathlib
- _fmt_iso_local
- cmd_scheduled_collect
- scheduler.py
- indicadores-economicos

## God Nodes (most connected - your core abstractions)
1. `get_connection()` - 64 edges
2. `build()` - 37 edges
3. `apply_pending_migrations()` - 33 edges
4. `Indicator` - 29 edges
5. `get_active_schedule()` - 28 edges
6. `list_values()` - 28 edges
7. `IBGESIDRAConnector` - 27 edges
8. `recompute_aggregations()` - 27 edges
9. `get_indicator_by_code()` - 26 edges
10. `cmd_scheduled_collect()` - 26 edges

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

## Communities (66 total, 25 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.05
Nodes (36): execute(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days() (+28 more)

### Community 1 - "IBGESIDRAConnector"
Cohesion: 0.05
Nodes (34): BaseConnector, ConnectorError, FetchError, get_connector(), ParseError, register(), _backoff(), BCBSGSConnector (+26 more)

### Community 2 - "builder.py"
Cohesion: 0.14
Nodes (15): group_codes(), _build_categories(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), needs_rebuild(), _now_sp_iso() (+7 more)

### Community 3 - "cli.py"
Cohesion: 0.16
Nodes (23): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+15 more)

### Community 4 - "test_aggregations.py"
Cohesion: 0.09
Nodes (30): RawDataPoint, accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), pct_change(), _propagate_monthly_to_all() (+22 more)

### Community 5 - "get_active_schedule"
Cohesion: 0.12
Nodes (15): work(), work(), work(), get_active_schedule(), _row_to_schedule(), ScheduleOverride, set_active_schedule(), set_schedule_enabled() (+7 more)

### Community 6 - "get_connection"
Cohesion: 0.12
Nodes (15): work_all(), work(), _auth_ok(), db_path(), db_conn(), db_conn(), site_dirs(), db_conn() (+7 more)

### Community 7 - "test_comparison_charts.py"
Cohesion: 0.07
Nodes (34): metric_label(), metric_legend_suffix(), normalize_group(), _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month() (+26 more)

### Community 8 - "report.py"
Cohesion: 0.16
Nodes (24): test_gsc_report_message_lists_sections(), fetch_all(), list_indicator_slugs(), _appearance_labels(), build_briefing(), GscBriefing, _hygiene_counts(), _query_stats() (+16 more)

### Community 9 - "release_calendar.py"
Cohesion: 0.12
Nodes (18): estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates(), ReleaseEntry, _safe_date() (+10 more)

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
Cohesion: 0.11
Nodes (19): build_success_message(), collect_error_message(), collect_summary_message(), gsc_collect_error_message(), _credentials(), send_build_success(), send_collect_error(), send_collect_success() (+11 more)

### Community 15 - "formatters.py"
Cohesion: 0.15
Nodes (17): wrapper(), collect_starting_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_number(), _fmt_pct(), _fmt_pos() (+9 more)

### Community 16 - "format.ts"
Cohesion: 0.11
Nodes (21): Props, Props, formatted, Props, IndicatorSummary, IndicatorUnit, IndicatorValue, CATEGORY_LABEL (+13 more)

### Community 17 - "IndicatorTableHistory.astro"
Cohesion: 0.12
Nodes (22): groups, monthIndexByDate, monthlyValues, Props, years, formatAdjustment(), Props, steps (+14 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.09
Nodes (11): year, navItems, Props, Props, canonicalUrl, Props, { groups }, meta (+3 more)

### Community 19 - "[category]/index.astro"
Cohesion: 0.11
Nodes (20): colorClass, label, Props, CategoryKey, loadIndex(), categoryLabel(), categorySlug(), CATEGORY_DESCRIPTIONS (+12 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.20
Nodes (17): collect_result_message(), _fmt_month(), indicators_message(), work(), _Indicator, test_collect_error_message_contains_code(), test_collect_result_error(), test_collect_result_formats_brl() (+9 more)

### Community 21 - "data.ts"
Cohesion: 0.11
Nodes (17): CalendarEntry, CalendarIndex, CategorySection, DATA_DIR, Frequency, GroupIndicatorRef, GroupLatest, GroupLatestEntry (+9 more)

### Community 22 - "pages/[slug].astro"
Cohesion: 0.14
Nodes (14): escape(), inline(), renderMarkdown(), detail, index, jsonLd, last12mStr, longHtml (+6 more)

### Community 23 - "handlers.py"
Cohesion: 0.10
Nodes (27): authorized_only(), help_message(), cmd_agendamento(), cmd_agendar(), cmd_cancelar(), cmd_coletar(), cmd_erros(), cmd_help() (+19 more)

### Community 24 - "comparar/[slug].astro"
Cohesion: 0.18
Nodes (8): Props, Group, loadGroups(), getStaticPaths(), { group }, jsonLd, meta, Props

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "deploy"
Cohesion: 0.16
Nodes (18): deploy_success_message(), publish_summary_message(), work(), send_deploy_success(), test_deploy_success_message(), test_publish_summary_message_full_success(), test_publish_summary_message_no_changes_in_build(), test_publish_summary_message_no_changes_in_deploy() (+10 more)

### Community 27 - "context7"
Cohesion: 0.33
Nodes (5): npx, uvx, context7, sqlite, @upstash/context7-mcp

### Community 28 - "vercel.json"
Cohesion: 0.33
Nodes (5): buildCommand, framework, installCommand, outputDirectory, redirects

### Community 29 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 30 - "Astro Starter Kit: Minimal"
Cohesion: 0.40
Nodes (4): Astro Starter Kit: Minimal, 🧞 Commands, 🚀 Project Structure, 👀 Want to learn more?

### Community 31 - "PeriodFilter.astro"
Cohesion: 0.40
Nodes (3): buttons, Props, VALID

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "connection.py"
Cohesion: 0.15
Nodes (17): list_codes(), test_get_last_value_date_none_for_empty(), test_deploy_success(), CollectionLog, executescript(), finish_build_log(), get_last_successful_build(), get_last_value_date() (+9 more)

### Community 53 - "test_scheduler.py"
Cohesion: 0.17
Nodes (17): work_single(), should_collect(), db_conn(), _ind(), _no_pagination_pause(), _seed_indicator(), test_backfill_calls_connector_with_no_since(), test_collect_single_handles_fetch_error() (+9 more)

### Community 54 - "test_builder.py"
Cohesion: 0.17
Nodes (15): build(), _compute_next_by_id(), _today_sp(), _seed_ipca(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts(), test_build_no_changes_still_ensures_groups_json() (+7 more)

### Community 55 - "test_handlers_schedule.py"
Cohesion: 0.27
Nodes (7): _context(), _run(), TestCmdAgendamento, TestCmdAgendar, TestCmdPausar, TestCmdRetomar, _update()

### Community 56 - "pathlib"
Cohesion: 0.24
Nodes (4): main(), _parse_since(), main(), _parse_since()

### Community 57 - "_fmt_iso_local"
Cohesion: 0.14
Nodes (13): errors_message(), _fmt_iso_local(), format_schedule(), logs_message(), status_message(), work(), work(), work() (+5 more)

### Community 58 - "cmd_scheduled_collect"
Cohesion: 0.27
Nodes (7): cmd_scheduled_collect(), _args(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes, TestScheduledCollectSkips

### Community 61 - "scheduler.py"
Cohesion: 0.30
Nodes (11): backfill_indicator(), collect_single(), _has_value_for_month(), _next_since(), _parse_iso_datetime(), run_all(), _run_collection(), finish_collection_log() (+3 more)

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 344 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `datetime`, `connection.py`, `cli.py`, `cmd_scheduled_collect`, `get_active_schedule`, `test_aggregations.py`, `test_comparison_charts.py`, `test_formatters.py`, `test_scheduler.py`, `test_handlers_schedule.py`, `handlers.py`, `test_builder.py`, `_fmt_iso_local`, `deploy`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.05491268672417421 - nodes in this community are weakly interconnected._
- **Why does `RawDataPoint` connect `test_aggregations.py` to `IBGESIDRAConnector`, `connection.py`, `test_builder.py`, `test_comparison_charts.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `IBGESIDRAConnector` be split into smaller, more focused modules?**
  _Cohesion score 0.05225885225885226 - nodes in this community are weakly interconnected._
- **Why does `cmd_scheduled_collect()` connect `cmd_scheduled_collect` to `cli.py`, `get_active_schedule`, `get_connection`, `is_cron_match`, `test_builder.py`, `deploy`, `scheduler.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13675213675213677 - nodes in this community are weakly interconnected._