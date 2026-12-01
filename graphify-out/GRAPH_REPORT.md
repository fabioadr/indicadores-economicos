# Graph Report - indicadores-economicos  (2026-12-01)

## Corpus Check
- 258 files · ~405,085 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 13 file(s) not represented in the graph (top: (none) 7, .sqlite 1, .db 1)

## Summary
- 1321 nodes · 3238 edges · 168 communities (41 shown, 127 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 135 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `970afb80`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- builder.py
- __main__.py
- test_aggregations.py
- connection.py
- test_comparison_charts.py
- ga4/collect.py
- test_cli_gsc.py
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
- pages/[slug].astro
- handlers.py
- GscClient
- build_error_message
- persist.py
- pathlib
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- argparse
- allowBuilds
- BCBSGSConnector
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
- test_ibge_sidra.py
- IBGESIDRAConnector
- gsc/auth.py
- pathlib
- ._fetch_window
- ga4/tests/test_collect.py
- canonical_path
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
5. `list_values()` - 29 edges
6. `get_active_schedule()` - 28 edges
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

## Communities (168 total, 127 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.14
Nodes (11): GscSite, collect(), _iter_days(), resolve_range(), GscError, GscFetchError, FakeClient, test_collect_appearance_fail_soft() (+3 more)

### Community 1 - "base.py"
Cohesion: 0.15
Nodes (7): BaseConnector, ConnectorError, FetchError, get_connector(), register(), _backoff(), test_registry_resolves_ibge_sidra()

### Community 2 - "builder.py"
Cohesion: 0.06
Nodes (54): deploy_success_message(), publish_summary_message(), work(), send_deploy_success(), test_deploy_success_message(), test_publish_summary_message_full_success(), test_publish_summary_message_no_changes_in_build(), test_publish_summary_message_no_changes_in_deploy() (+46 more)

### Community 3 - "__main__.py"
Cohesion: 0.16
Nodes (5): _apply_pending_migrations(), build_application(), main(), _path_from_env(), setup_logging()

### Community 4 - "test_aggregations.py"
Cohesion: 0.12
Nodes (28): accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), pct_change(), _propagate_monthly_to_all(), recompute_aggregations() (+20 more)

### Community 5 - "connection.py"
Cohesion: 0.05
Nodes (60): list_codes(), work_single(), estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates() (+52 more)

### Community 7 - "test_comparison_charts.py"
Cohesion: 0.06
Nodes (35): metric_label(), metric_legend_suffix(), normalize_group(), _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month() (+27 more)

### Community 8 - "ga4/collect.py"
Cohesion: 0.23
Nodes (8): collect(), fetch(), main(), replace_window(), Report, resolve_range(), Row, test_short_second_page_is_rejected()

### Community 9 - "test_cli_gsc.py"
Cohesion: 0.48
Nodes (6): test_gsc_report_message_lists_sections(), GscCollectResult, GscBriefing, Totals, test_gsc_collect_success(), test_gsc_report_sends_telegram()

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
Nodes (16): _credentials(), send_build_error(), send_build_success(), send_collect_error(), send_collect_success(), send_deploy_error(), send_gsc_collect_error(), send_gsc_collect_success() (+8 more)

### Community 15 - "_fmt_iso_local"
Cohesion: 0.20
Nodes (9): errors_message(), _fmt_iso_local(), format_schedule(), logs_message(), work(), work(), work(), test_errors_message_empty() (+1 more)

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
Cohesion: 0.11
Nodes (28): wrapper(), collect_error_message(), collect_result_message(), collect_summary_message(), _fmt_month(), gsc_collect_error_message(), indicators_message(), status_message() (+20 more)

### Community 21 - "data.ts"
Cohesion: 0.08
Nodes (25): Props, CalendarEntry, CalendarIndex, CategorySection, DATA_DIR, Frequency, Group, GroupIndicatorRef (+17 more)

### Community 22 - "pages/[slug].astro"
Cohesion: 0.14
Nodes (14): escape(), inline(), renderMarkdown(), detail, index, jsonLd, last12mStr, longHtml (+6 more)

### Community 23 - "handlers.py"
Cohesion: 0.07
Nodes (44): authorized_only(), help_message(), cmd_agendamento(), cmd_agendar(), work(), cmd_cancelar(), cmd_coletar(), cmd_erros() (+36 more)

### Community 24 - "GscClient"
Cohesion: 0.16
Nodes (6): GscClient, GscAuthError, test_list_sites(), test_query_403_is_auth_error(), test_query_500_exhausted_raises_fetch_error(), test_query_paginates_and_maps_rows()

### Community 25 - "build_error_message"
Cohesion: 0.40
Nodes (4): build_error_message(), deploy_error_message(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "persist.py"
Cohesion: 0.31
Nodes (14): execute(), fetch_one(), GscRow, finish_sync_log(), latest_stored_date(), start_sync_log(), upsert_appearance_daily(), upsert_page_daily() (+6 more)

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

### Community 33 - "BCBSGSConnector"
Cohesion: 0.18
Nodes (12): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+4 more)

### Community 53 - "get_connection"
Cohesion: 0.07
Nodes (43): work_all(), work(), _auth_ok(), db_path(), build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build() (+35 more)

### Community 54 - "formatMonthYear"
Cohesion: 0.12
Nodes (11): links, Props, articles, codes, collections, formatMonthYear(), articles, series (+3 more)

### Community 55 - "formatters.py"
Cohesion: 0.18
Nodes (15): build_success_message(), collect_starting_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_number(), _fmt_pct(), _fmt_pos() (+7 more)

### Community 56 - "test_ibge_sidra.py"
Cohesion: 0.18
Nodes (12): _load_fixture(), _no_pagination_pause(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+4 more)

### Community 57 - "IBGESIDRAConnector"
Cohesion: 0.26
Nodes (3): ParseError, RawDataPoint, IBGESIDRAConnector

### Community 59 - "pathlib"
Cohesion: 0.37
Nodes (7): coverage(), covered_days(), main(), pages(), queries(), Window, test_editorial_windows_do_not_multiply_page_or_query_metrics()

### Community 63 - "canonical_path"
Cohesion: 0.19
Nodes (19): list_indicator_slugs(), _appearance_labels(), build_briefing(), _hygiene_counts(), _query_stats(), QueryStat, _top_landing_by_query(), _totals_from_stats() (+11 more)

### Community 163 - ".mcp.json"
Cohesion: 0.33
Nodes (5): npx, uvx, context7, sqlite, @upstash/context7-mcp

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 481 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **127 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `builder.py`, `__main__.py`, `test_aggregations.py`, `connection.py`, `test_comparison_charts.py`, `ga4/collect.py`, `test_cli_gsc.py`, `_fmt_iso_local`, `test_formatters.py`, `handlers.py`, `pathlib`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.14039408866995073 - nodes in this community are weakly interconnected._
- **Why does `RawDataPoint` connect `IBGESIDRAConnector` to `.fetch`, `base.py`, `BCBSGSConnector`, `builder.py`, `test_aggregations.py`, `connection.py`, `test_comparison_charts.py`, `._fetch_window`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05927405927405927 - nodes in this community are weakly interconnected._
- **Why does `cmd_scheduled_collect()` connect `get_connection` to `builder.py`, `is_cron_match`, `connection.py`, `handlers.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._