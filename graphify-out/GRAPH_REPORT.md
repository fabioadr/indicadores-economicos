# Graph Report - indicadores-economicos  (2026-12-02)

## Corpus Check
- 266 files · ~407,781 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 7, .sqlite 1, .db 1)

## Summary
- 1392 nodes · 3428 edges · 178 communities (50 shown, 128 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c45588ac`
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
- Header.astro
- cli.py
- package.json
- is_cron_match
- test_wage.py
- AGENTS.md
- notifications.py
- _fmt_iso_local
- format.ts
- IndicatorTableHistory.astro
- BaseLayout.astro
- [category]/index.astro
- test_formatters.py
- data.ts
- charts.py
- handlers.py
- connection.py
- build_error_message
- ga4/collect.py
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
- get_connection
- formatMonthYear
- formatters.py
- test_builder.py
- notifications.py
- test_handlers_schedule.py
- cmd_scheduled_collect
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
- _compute_next_by_id
- sync_claude.py
- unauthorized_message

## God Nodes (most connected - your core abstractions)
1. `get_connection()` - 66 edges
2. `build()` - 38 edges
3. `apply_pending_migrations()` - 35 edges
4. `Indicator` - 32 edges
5. `IndicatorValue` - 29 edges
6. `list_values()` - 29 edges
7. `get_active_schedule()` - 28 edges
8. `recompute_aggregations()` - 27 edges
9. `get_indicator_by_code()` - 26 edges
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

## Communities (178 total, 128 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.07
Nodes (33): execute(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days() (+25 more)

### Community 1 - "IBGESIDRAConnector"
Cohesion: 0.05
Nodes (34): BaseConnector, ConnectorError, FetchError, get_connector(), ParseError, register(), _backoff(), BCBSGSConnector (+26 more)

### Community 2 - "builder.py"
Cohesion: 0.11
Nodes (15): group_codes(), _build_categories(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), _now_sp_iso(), _parse_iso() (+7 more)

### Community 3 - "__main__.py"
Cohesion: 0.16
Nodes (4): _fake_update(), test_authorized_chat_passes(), test_missing_chat_id_blocks(), test_unauthorized_chat_replies_and_skips()

### Community 4 - "test_aggregations.py"
Cohesion: 0.14
Nodes (24): RawDataPoint, accumulate(), pct_change(), _insert_series(), test_accumulate_basic_geometric_composition(), test_accumulate_empty_returns_zero(), test_accumulate_single_value_equals_input(), test_aggregation_mode_daily_to_monthly_last_12m_uses_monthly_window() (+16 more)

### Community 5 - "scheduler.py"
Cohesion: 0.06
Nodes (48): collect_error_message(), list_codes(), work_single(), send_collect_error(), estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for() (+40 more)

### Community 7 - "test_comparison_charts.py"
Cohesion: 0.12
Nodes (16): metric_label(), metric_legend_suffix(), normalize_group(), build_groups_payload(), _find_latest_common_date(), generate_comparison_chart(), _series_for_item(), _value_at() (+8 more)

### Community 8 - "Header.astro"
Cohesion: 0.11
Nodes (28): navItems, Props, year, currentCategory, homeHref, index, linkLanguage(), navItems (+20 more)

### Community 9 - "cli.py"
Cohesion: 0.17
Nodes (21): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+13 more)

### Community 10 - "package.json"
Cohesion: 0.07
Nodes (31): astro, @astrojs/check, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, @types/node (+23 more)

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
Cohesion: 0.17
Nodes (11): gsc_collect_error_message(), _credentials(), send_gsc_collect_error(), send_message(), test_gsc_collect_error_message(), _reset_warning_flag(), test_send_message_noop_when_no_chat_id(), test_send_message_noop_when_no_token() (+3 more)

### Community 15 - "_fmt_iso_local"
Cohesion: 0.18
Nodes (10): errors_message(), _fmt_iso_local(), format_schedule(), logs_message(), status_message(), work(), work(), test_errors_message_empty() (+2 more)

### Community 16 - "format.ts"
Cohesion: 0.12
Nodes (21): Props, Props, formatted, Props, IndicatorSummary, IndicatorUnit, IndicatorValue, CATEGORY_LABEL (+13 more)

### Community 17 - "IndicatorTableHistory.astro"
Cohesion: 0.09
Nodes (27): Props, groups, monthIndexByDate, monthlyValues, Props, years, formatAdjustment(), Props (+19 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.12
Nodes (10): alternates, canonicalUrl, defaultAlternate, locale, Props, structuredData, structuredJson, meta (+2 more)

### Community 19 - "[category]/index.astro"
Cohesion: 0.11
Nodes (21): categories, colorClass, label, Props, CategoryKey, categoryLabel(), categorySlug(), articleGroups (+13 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.16
Nodes (21): collect_result_message(), collect_summary_message(), _fmt_month(), indicators_message(), work(), send_collect_success(), _BuildLog, _Indicator (+13 more)

### Community 21 - "data.ts"
Cohesion: 0.07
Nodes (27): Props, CalendarEntry, CalendarIndex, CategorySection, DATA_DIR, Frequency, Group, GroupIndicatorRef (+19 more)

### Community 22 - "charts.py"
Cohesion: 0.16
Nodes (17): _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month(), _level_label(), _save_empty(), _style_axes() (+9 more)

### Community 23 - "handlers.py"
Cohesion: 0.31
Nodes (19): authorized_only(), collect_starting_message(), help_message(), cmd_agendamento(), cmd_agendar(), cmd_cancelar(), cmd_coletar(), cmd_erros() (+11 more)

### Community 24 - "connection.py"
Cohesion: 0.20
Nodes (16): batch_update_aggregations(), BuildLog, CollectionLog, executescript(), finish_build_log(), finish_collection_log(), get_last_successful_build(), list_recent_collection_errors() (+8 more)

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "ga4/collect.py"
Cohesion: 0.17
Nodes (9): collect(), fetch(), main(), replace_window(), Report, resolve_range(), Row, test_refresh_rolls_back_all_tables_on_duplicate() (+1 more)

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

### Community 31 - "argparse"
Cohesion: 0.24
Nodes (7): access_token(), main(), parser(), article_url(), main(), read_sitemap(), verify_publication()

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "BuildResult"
Cohesion: 0.17
Nodes (21): build_success_message(), deploy_success_message(), publish_summary_message(), work(), send_build_success(), send_deploy_success(), test_build_success_message(), test_deploy_success_message() (+13 more)

### Community 53 - "get_connection"
Cohesion: 0.15
Nodes (11): work_all(), work(), db_conn(), db_conn(), apply_pending_migrations(), get_connection(), db_conn(), db_conn() (+3 more)

### Community 54 - "formatMonthYear"
Cohesion: 0.07
Nodes (26): links, Props, articles, codes, collections, loadIndex(), escape(), inline() (+18 more)

### Community 55 - "formatters.py"
Cohesion: 0.20
Nodes (14): _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_number(), _fmt_pct(), _fmt_pos(), _fmt_query_line(), _fmt_value() (+6 more)

### Community 56 - "test_builder.py"
Cohesion: 0.18
Nodes (16): build(), needs_rebuild(), db_conn(), _seed_ipca(), site_dirs(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts() (+8 more)

### Community 57 - "notifications.py"
Cohesion: 0.15
Nodes (5): send_gsc_report(), _path_from_env(), setup_logging(), GscBriefing, test_gsc_report_sends_telegram()

### Community 58 - "test_handlers_schedule.py"
Cohesion: 0.22
Nodes (9): _auth_ok(), _context(), db_path(), _run(), TestCmdAgendamento, TestCmdAgendar, TestCmdPausar, TestCmdRetomar (+1 more)

### Community 59 - "cmd_scheduled_collect"
Cohesion: 0.27
Nodes (7): cmd_scheduled_collect(), _args(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes, TestScheduledCollectSkips

### Community 60 - "validate_article_seo.py"
Cohesion: 0.22
Nodes (4): build_card(), main(), check_article(), main()

### Community 61 - "IndicatorValue"
Cohesion: 0.25
Nodes (8): _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), _propagate_monthly_to_all(), recompute_aggregations(), _reduce_daily_to_monthly(), IndicatorValue

### Community 63 - "report.py"
Cohesion: 0.17
Nodes (22): test_gsc_report_message_lists_sections(), fetch_all(), list_indicator_slugs(), _appearance_labels(), build_briefing(), _hygiene_counts(), _query_stats(), QueryStat (+14 more)

### Community 64 - "editorial.py"
Cohesion: 0.37
Nodes (7): coverage(), covered_days(), main(), pages(), queries(), Window, test_editorial_windows_do_not_multiply_page_or_query_metrics()

### Community 65 - "validate_build"
Cohesion: 0.38
Nodes (12): dist(), test_rejects_alternate_on_page_without_translation(), test_rejects_localized_page_missing_from_registry(), test_rejects_missing_and_phantom_sitemap_urls(), test_rejects_missing_reciprocal_alternate(), test_rejects_registered_translation_missing_from_build(), test_rejects_wrong_language_and_canonical(), test_rejects_wrong_sitemap_alternates_when_present() (+4 more)

### Community 163 - "pathlib"
Cohesion: 0.14
Nodes (7): _apply_pending_migrations(), build_application(), main(), main(), _parse_since(), main(), _parse_since()

### Community 164 - "validate_i18n.py"
Cohesion: 0.26
Nodes (7): check_alternates(), location(), main(), read_locations(), read_site_config(), read_sitemap(), SiteConfig

### Community 166 - ".mcp.json"
Cohesion: 0.33
Nodes (5): npx, uvx, context7, sqlite, @upstash/context7-mcp

### Community 167 - "_compute_next_by_id"
Cohesion: 0.29
Nodes (3): _compute_next_by_id(), _today_sp(), get_next_official_release_dates()

### Community 170 - "unauthorized_message"
Cohesion: 0.67
Nodes (3): wrapper(), unauthorized_message(), test_unauthorized_message()

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 507 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **128 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `editorial.py`, `BuildResult`, `pathlib`, `test_aggregations.py`, `scheduler.py`, `ga4/collect.py`, `test_comparison_charts.py`, `cli.py`, `cmd_scheduled_collect`, `_fmt_iso_local`, `test_formatters.py`, `handlers.py`, `test_builder.py`, `connection.py`, `test_handlers_schedule.py`, `get_active_schedule`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06626506024096386 - nodes in this community are weakly interconnected._
- **Why does `IndicatorValue` connect `IndicatorValue` to `builder.py`, `test_aggregations.py`, `_compute_next_by_id`, `test_comparison_charts.py`, `test_formatters.py`, `charts.py`, `formatters.py`, `test_builder.py`, `connection.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `IBGESIDRAConnector` be split into smaller, more focused modules?**
  _Cohesion score 0.051685393258426963 - nodes in this community are weakly interconnected._
- **Why does `RawDataPoint` connect `test_aggregations.py` to `IBGESIDRAConnector`, `test_comparison_charts.py`, `.fetch`, `test_builder.py`, `connection.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._