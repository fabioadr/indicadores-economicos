# Graph Report - indicadores-economicos  (2026-12-02)

## Corpus Check
- 299 files · ~421,407 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 9, .sqlite 1, .db 1)

## Summary
- 1589 nodes · 3985 edges · 180 communities (46 shown, 134 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 127 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4236c335`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- builder.py
- test_comparison_charts.py
- pytest
- scheduler.py
- i18n.ts
- i18n.ts
- cli.py
- package.json
- is_due
- test_wage.py
- AGENTS.md
- notifications.py
- connection.py
- format.ts
- IndicatorCard.astro
- BaseLayout.astro
- BCBSGSConnector
- test_formatters.py
- data.ts
- charts.py
- Indicator
- IBGESIDRAConnector
- build_error_message
- config.py
- get_connection
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- cmd_scheduled_collect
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
- test_scheduler.py
- localized-content.test.mjs
- gsc_report_message
- indicadores-economicos
- i18n-components.test.mjs
- BuildResult
- localized-content-loader.ts
- localized-publication.test.mjs
- LocalizedPage.astro
- reproduce_bcb_fetch.py
- reproduce_sidra_fetch.py
- pathlib
- _parse_last_run
- _no_pagination_pause

## God Nodes (most connected - your core abstractions)
1. `get_connection()` - 66 edges
2. `build()` - 38 edges
3. `apply_pending_migrations()` - 35 edges
4. `Indicator` - 33 edges
5. `list_values()` - 31 edges
6. `IndicatorValue` - 29 edges
7. `get_indicator_by_code()` - 29 edges
8. `get_active_schedule()` - 28 edges
9. `recompute_aggregations()` - 27 edges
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

## Communities (180 total, 134 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.07
Nodes (33): execute(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days() (+25 more)

### Community 1 - "base.py"
Cohesion: 0.16
Nodes (7): BaseConnector, ConnectorError, FetchError, get_connector(), register(), test_registry_resolves_bcb_sgs(), test_registry_resolves_ibge_sidra()

### Community 2 - "builder.py"
Cohesion: 0.08
Nodes (31): work(), group_codes(), build(), _build_categories(), _compute_next_by_id(), _groups_to_rebuild(), _latest_index(), needs_rebuild() (+23 more)

### Community 3 - "test_comparison_charts.py"
Cohesion: 0.12
Nodes (16): metric_label(), metric_legend_suffix(), normalize_group(), build_groups_payload(), _find_latest_common_date(), generate_comparison_chart(), _series_for_item(), _value_at() (+8 more)

### Community 4 - "pytest"
Cohesion: 0.10
Nodes (30): RawDataPoint, accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations(), pct_change(), _propagate_monthly_to_all() (+22 more)

### Community 5 - "scheduler.py"
Cohesion: 0.20
Nodes (18): backfill_indicator(), _can_revise_monthly_accumulation(), _has_successful_collection_today(), _has_value_for_month(), _next_since(), _parse_iso_datetime(), run_all(), _run_collection() (+10 more)

### Community 7 - "i18n.ts"
Cohesion: 0.09
Nodes (30): hasRelatedArticles, Props, links, Props, navItems, Props, year, linkLanguage() (+22 more)

### Community 8 - "i18n.ts"
Cohesion: 0.12
Nodes (20): categories, currentCategory, homeHref, index, navItems, Props, colorClass, href (+12 more)

### Community 9 - "cli.py"
Cohesion: 0.20
Nodes (21): build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build(), cmd_calendar_refresh(), cmd_collect(), cmd_deploy(), cmd_gsc_collect() (+13 more)

### Community 10 - "package.json"
Cohesion: 0.08
Nodes (30): astro, @astrojs/check, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, @types/node (+22 more)

### Community 11 - "is_due"
Cohesion: 0.09
Nodes (8): is_cron_match(), is_due(), next_run(), validate_frequency(), TestIsCronMatch, TestIsDue, TestNextRun, TestValidateFrequency

### Community 12 - "test_wage.py"
Cohesion: 0.16
Nodes (14): _current_year(), _latest_detail(), _value_full_dict(), write_indicator_detail(), _Point, _series(), test_empty_series(), test_highlights_2026_step() (+6 more)

### Community 13 - "AGENTS.md"
Cohesion: 0.06
Nodes (27): 10. Antes de dizer que terminou, 11. Workflows (runbooks), 12. graphify, 1. Regras de ambiente (leia antes de executar qualquer coisa), 2. O projeto, 3. Stack, 4. Estrutura, 5. Comandos (+19 more)

### Community 14 - "notifications.py"
Cohesion: 0.13
Nodes (17): collect_error_message(), gsc_collect_error_message(), gsc_collect_success_message(), _credentials(), send_collect_error(), send_gsc_collect_error(), send_gsc_collect_success(), send_message() (+9 more)

### Community 15 - "connection.py"
Cohesion: 0.23
Nodes (9): batch_update_aggregations(), CollectionLog, executescript(), get_next_official_release_dates(), list_recent_collection_errors(), list_recent_collection_logs(), _row_to_collection_log(), update_build_log_commit() (+1 more)

### Community 16 - "format.ts"
Cohesion: 0.09
Nodes (30): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+22 more)

### Community 17 - "IndicatorCard.astro"
Cohesion: 0.09
Nodes (31): destinationLocale, href, name, Props, ChartAsset, Props, description, mayBePartial (+23 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.13
Nodes (8): defaultAlternate, locale, Props, structuredData, structuredJson, meta, meta, meta

### Community 19 - "BCBSGSConnector"
Cohesion: 0.18
Nodes (11): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+3 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.19
Nodes (17): collect_result_message(), collect_summary_message(), send_collect_success(), _BuildLog, _Indicator, test_collect_error_message_contains_code(), test_collect_result_error(), test_collect_result_formats_brl() (+9 more)

### Community 21 - "data.ts"
Cohesion: 0.06
Nodes (34): Props, Props, calendarIndicatorName(), calendarMessages, indicatorNames, ptBR, TranslatedNames, CalendarEntry (+26 more)

### Community 22 - "charts.py"
Cohesion: 0.16
Nodes (17): _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month(), _level_label(), _save_empty(), _style_axes() (+9 more)

### Community 23 - "Indicator"
Cohesion: 0.12
Nodes (18): estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates(), ReleaseEntry, _safe_date() (+10 more)

### Community 24 - "IBGESIDRAConnector"
Cohesion: 0.24
Nodes (12): IBGESIDRAConnector, _load_fixture(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+4 more)

### Community 25 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 26 - "config.py"
Cohesion: 0.09
Nodes (10): _apply_pending_migrations(), build_application(), main(), _path_from_env(), redact_telegram_token(), _RedactingFormatter, setup_logging(), log_outputs() (+2 more)

### Community 27 - "get_connection"
Cohesion: 0.12
Nodes (16): list_codes(), work_all(), work(), db_path(), db_conn(), db_conn(), site_dirs(), db_conn() (+8 more)

### Community 28 - "vercel.json"
Cohesion: 0.33
Nodes (5): buildCommand, framework, installCommand, outputDirectory, redirects

### Community 29 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 30 - "Astro Starter Kit: Minimal"
Cohesion: 0.40
Nodes (4): Astro Starter Kit: Minimal, 🧞 Commands, 🚀 Project Structure, 👀 Want to learn more?

### Community 31 - "cmd_scheduled_collect"
Cohesion: 0.27
Nodes (7): cmd_scheduled_collect(), _args(), _fake_clock(), _result(), _set_last_run(), TestScheduledCollectExecutes, TestScheduledCollectSkips

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "localized-routes.test.mjs"
Cohesion: 0.10
Nodes (18): articleId, indicator, latest, localizedText, manifest, originalArticleBody, pages, publishedDate (+10 more)

### Community 54 - "formatMonthYear"
Cohesion: 0.06
Nodes (32): links, Props, loadIndex(), escape(), inline(), renderMarkdown(), articles, series (+24 more)

### Community 55 - "formatters.py"
Cohesion: 0.10
Nodes (23): wrapper(), collect_starting_message(), errors_message(), _fmt_iso_local(), _fmt_month(), _fmt_number(), _fmt_pct(), _fmt_value() (+15 more)

### Community 57 - "validate_build"
Cohesion: 0.05
Nodes (50): access_token(), main(), parser(), article_url(), main(), read_sitemap(), verify_publication(), check_links() (+42 more)

### Community 58 - "authorized_only"
Cohesion: 0.06
Nodes (44): authorized_only(), help_message(), cmd_agendamento(), cmd_agendar(), work(), cmd_cancelar(), cmd_coletar(), cmd_erros() (+36 more)

### Community 61 - "test_scheduler.py"
Cohesion: 0.13
Nodes (18): work_single(), collect_single(), _ind(), _no_pagination_pause(), _seed_indicator(), test_backfill_starts_at_indicator_inception(), test_collect_single_can_retry_revision_after_aggregation_failure(), test_collect_single_handles_fetch_error() (+10 more)

### Community 63 - "localized-content.test.mjs"
Cohesion: 0.15
Nodes (9): hooks, article, articles, catalog, category, home, hooks, indicator (+1 more)

### Community 64 - "gsc_report_message"
Cohesion: 0.26
Nodes (12): _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_pos(), _fmt_query_line(), gsc_report_message(), _section(), send_gsc_report() (+4 more)

### Community 163 - "i18n-components.test.mjs"
Cohesion: 0.20
Nodes (3): attributes, expected, site

### Community 164 - "BuildResult"
Cohesion: 0.16
Nodes (21): build_success_message(), deploy_success_message(), publish_summary_message(), send_build_success(), send_deploy_success(), test_build_success_message(), test_deploy_success_message(), test_publish_summary_message_full_success() (+13 more)

### Community 165 - "localized-content-loader.ts"
Cohesion: 0.11
Nodes (19): articles, articlesLoader, codes, collections, index, IndicatorIndex, common, institutionalPaths (+11 more)

### Community 166 - "localized-publication.test.mjs"
Cohesion: 0.28
Nodes (7): PageTranslations, translatedPages, PublishedPageTranslations, publishedPageTranslations, english, englishGroup, spanish

### Community 167 - "LocalizedPage.astro"
Cohesion: 0.12
Nodes (16): links, Props, categoryCodes, categorySeries, commonJsonLd, localizedCategory, localizedIndicators, localizedNames (+8 more)

### Community 171 - "pathlib"
Cohesion: 0.05
Nodes (49): npx, uvx, context7, sqlite, @upstash/context7-mcp, fetch_all(), collect(), fetch() (+41 more)

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 595 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **134 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `builder.py`, `test_comparison_charts.py`, `authorized_only`, `pytest`, `cli.py`, `pathlib`, `connection.py`, `formatters.py`, `validate_build`, `config.py`, `test_scheduler.py`, `cmd_scheduled_collect`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06626506024096386 - nodes in this community are weakly interconnected._
- **Why does `build()` connect `builder.py` to `test_comparison_charts.py`, `BuildResult`, `pytest`, `scheduler.py`, `cli.py`, `test_wage.py`, `AGENTS.md`, `charts.py`, `build_error_message`, `cmd_scheduled_collect`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0824829931972789 - nodes in this community are weakly interconnected._
- **Why does `IndicatorValue` connect `pytest` to `builder.py`, `test_comparison_charts.py`, `test_wage.py`, `connection.py`, `test_formatters.py`, `charts.py`, `formatters.py`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._