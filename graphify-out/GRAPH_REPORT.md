# Graph Report - indicadores-economicos  (2026-12-14)

## Corpus Check
- 434 files · ~454,296 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 9, .sqlite 1, .db 1)

## Summary
- 1694 nodes · 4298 edges · 193 communities (55 shown, 138 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 120 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ac9a1f67`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- builder.py
- home-parity.test.mjs
- pytest
- release_calendar.py
- HomeOverview.astro
- test_schedule.py
- get_connection
- package.json
- is_due
- test_wage.py
- AGENTS.md
- notifications.py
- CLAUDE.md
- format.ts
- IndicatorCard.astro
- BaseLayout.astro
- BCBSGSConnector
- connection.py
- data.ts
- charts.py
- scheduler.py
- IBGESIDRAConnector
- formatters.py
- test_formatters.py
- test_builder.py
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- scheduler.py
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
- ga4/collect.py
- ParseError
- HomeOverview.astro
- _compute_next_by_id
- ._fetch_window
- pytest
- handlers.py
- sqlite3
- localized-content.test.mjs
- i18n_series_audit.py
- indicadores-economicos
- ComparisonDetail.astro
- deploy
- localized-content-loader.ts
- .mcp.json
- LocalizedPage.astro
- reproduce_sidra_fetch.py
- argparse
- report.py
- status_message
- BuildResult
- i18n-components.test.mjs
- localized-publication.test.mjs
- build_article_images.py
- sync_claude.py
- build_error_message
- unauthorized_message
- db_conn

## God Nodes (most connected - your core abstractions)
1. `get_connection()` - 66 edges
2. `build()` - 40 edges
3. `apply_pending_migrations()` - 35 edges
4. `Locale` - 33 edges
5. `Indicator` - 32 edges
6. `list_values()` - 31 edges
7. `get_indicator_by_code()` - 29 edges
8. `get_active_schedule()` - 28 edges
9. `recompute_aggregations()` - 27 edges
10. `validate_build()` - 26 edges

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

## Communities (193 total, 138 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.07
Nodes (33): execute(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite, collect(), _iter_days() (+25 more)

### Community 1 - "base.py"
Cohesion: 0.16
Nodes (7): BaseConnector, ConnectorError, FetchError, get_connector(), register(), _backoff(), test_registry_resolves_ibge_sidra()

### Community 2 - "builder.py"
Cohesion: 0.19
Nodes (14): _build_categories(), _has_group_chart_links(), _has_indicator_chart_urls(), _indicator_chart_files(), _indicator_chart_urls(), _latest_detail(), _latest_index(), needs_rebuild() (+6 more)

### Community 3 - "home-parity.test.mjs"
Cohesion: 0.19
Nodes (13): attr(), blocks(), categories, checkHome(), checkLink(), formatNumber(), latestValue(), percent() (+5 more)

### Community 4 - "pytest"
Cohesion: 0.05
Nodes (53): group_codes(), metric_label(), metric_legend_suffix(), normalize_group(), RawDataPoint, accumulate(), _compound_updates(), _get_aggregation_mode() (+45 more)

### Community 5 - "release_calendar.py"
Cohesion: 0.13
Nodes (17): estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates(), ReleaseEntry, _safe_date() (+9 more)

### Community 7 - "HomeOverview.astro"
Cohesion: 0.08
Nodes (34): links, Props, navItems, Props, year, currentCategory, homeHref, index (+26 more)

### Community 8 - "test_schedule.py"
Cohesion: 0.24
Nodes (6): _row_to_schedule(), ScheduleOverride, set_active_schedule(), update_schedule_run(), TestSetActiveSchedule, TestUpdateScheduleRun

### Community 9 - "get_connection"
Cohesion: 0.07
Nodes (45): work_all(), work(), _apply_pending_migrations(), _auth_ok(), db_path(), build_parser(), _build_result_from_log(), cmd_backfill() (+37 more)

### Community 10 - "package.json"
Cohesion: 0.08
Nodes (30): astro, @astrojs/check, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, @types/node (+22 more)

### Community 11 - "is_due"
Cohesion: 0.09
Nodes (8): is_cron_match(), is_due(), next_run(), validate_frequency(), TestIsCronMatch, TestIsDue, TestNextRun, TestValidateFrequency

### Community 12 - "test_wage.py"
Cohesion: 0.19
Nodes (10): _Point, _series(), test_empty_series(), test_highlights_2026_step(), test_steps_collapse_identical_months(), derive_highlights(), derive_steps(), _pct() (+2 more)

### Community 13 - "AGENTS.md"
Cohesion: 0.12
Nodes (15): 10. Antes de dizer que terminou, 11. Workflows (runbooks), 12. graphify, 1. Regras de ambiente (leia antes de executar qualquer coisa), 2. O projeto, 3. Stack, 4. Estrutura, 5. Comandos (+7 more)

### Community 14 - "notifications.py"
Cohesion: 0.15
Nodes (14): gsc_collect_error_message(), _credentials(), send_gsc_collect_error(), send_gsc_report(), send_message(), test_gsc_collect_error_message(), _reset_warning_flag(), test_send_message_noop_when_no_chat_id() (+6 more)

### Community 15 - "CLAUDE.md"
Cohesion: 0.13
Nodes (11): Hooks (`.claude/settings.json`), MCPs (`.mcp.json`), Python, Skills e subagentes, Comandos principais do CLI, Documentação, Features (estado atual — Fases 1, 2 e 4; as Fases 3 e 5 estão só especificadas), Indicadores Econômicos Hoje (+3 more)

### Community 16 - "format.ts"
Cohesion: 0.06
Nodes (42): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+34 more)

### Community 17 - "IndicatorCard.astro"
Cohesion: 0.08
Nodes (37): destinationLocale, href, name, Props, ChartAsset, Props, description, mayBePartial (+29 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.08
Nodes (15): defaultAlternate, locale, otherAlternates, Props, structuredData, structuredJson, websiteLanguages, locales (+7 more)

### Community 19 - "BCBSGSConnector"
Cohesion: 0.17
Nodes (13): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_firewall_rejection_page_raises_readable_fetch_error() (+5 more)

### Community 20 - "connection.py"
Cohesion: 0.19
Nodes (14): test_get_last_value_date_none_for_empty(), BuildLog, CollectionLog, executescript(), finish_collection_log(), get_last_value_date(), get_next_official_release_dates(), list_recent_collection_errors() (+6 more)

### Community 21 - "data.ts"
Cohesion: 0.07
Nodes (27): { calendar }, Props, hasRelatedArticles, Props, Props, Props, calendarMessages, ptBR (+19 more)

### Community 22 - "charts.py"
Cohesion: 0.10
Nodes (21): _accumulate_running(), _category_color(), ChartLabels, _english_day_tick(), _english_month_tick(), generate_chart_current_year(), generate_chart_history(), _last_per_month() (+13 more)

### Community 23 - "scheduler.py"
Cohesion: 0.13
Nodes (18): should_collect(), db_conn(), _ind(), _no_pagination_pause(), _seed_indicator(), test_backfill_starts_at_indicator_inception(), test_collect_single_can_retry_revision_after_aggregation_failure(), test_collect_single_handles_fetch_error() (+10 more)

### Community 24 - "IBGESIDRAConnector"
Cohesion: 0.18
Nodes (12): _load_fixture(), _no_pagination_pause(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+4 more)

### Community 25 - "formatters.py"
Cohesion: 0.17
Nodes (16): collect_starting_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_number(), _fmt_pct(), _fmt_pos(), _fmt_query_line() (+8 more)

### Community 26 - "test_formatters.py"
Cohesion: 0.17
Nodes (20): collect_result_message(), collect_summary_message(), _fmt_month(), indicators_message(), work(), send_collect_success(), _BuildLog, _Indicator (+12 more)

### Community 27 - "test_builder.py"
Cohesion: 0.16
Nodes (20): build(), _current_year(), _now_sp_iso(), _seed_ipca(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_still_ensures_groups_json(), test_build_repairs_english_comparison_png_and_legacy_groups_json() (+12 more)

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
Cohesion: 0.20
Nodes (17): collect_error_message(), list_codes(), work_single(), send_collect_error(), backfill_indicator(), _can_revise_monthly_accumulation(), collect_single(), _has_successful_collection_today() (+9 more)

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "localized-routes.test.mjs"
Cohesion: 0.08
Nodes (23): articleId, detail, fallbackArticle, fallbackIndicator, indicator, latest, localizedText, manifest (+15 more)

### Community 49 - "ga4/collect.py"
Cohesion: 0.17
Nodes (9): collect(), fetch(), main(), replace_window(), Report, resolve_range(), Row, test_refresh_rolls_back_all_tables_on_duplicate() (+1 more)

### Community 54 - "HomeOverview.astro"
Cohesion: 0.11
Nodes (21): categoryOrder, displayCategoryLabel(), index, indicatorBySlug, Props, categories, loadIndex(), categoryLabel() (+13 more)

### Community 55 - "_compute_next_by_id"
Cohesion: 0.33
Nodes (3): _compute_next_by_id(), _today_sp(), _write_comparison_charts()

### Community 57 - "pytest"
Cohesion: 0.07
Nodes (44): check_links(), english_content_files(), inspect_pages(), inspect_published(), load_json(), long_date(), main(), normalize() (+36 more)

### Community 58 - "handlers.py"
Cohesion: 0.05
Nodes (45): authorized_only(), cmd_agendamento(), cmd_agendar(), work(), cmd_cancelar(), cmd_coletar(), cmd_erros(), cmd_help() (+37 more)

### Community 61 - "sqlite3"
Cohesion: 0.37
Nodes (7): coverage(), covered_days(), main(), pages(), queries(), Window, test_editorial_windows_do_not_multiply_page_or_query_metrics()

### Community 63 - "localized-content.test.mjs"
Cohesion: 0.15
Nodes (9): hooks, article, articles, catalog, category, home, hooks, indicator (+1 more)

### Community 65 - "i18n_series_audit.py"
Cohesion: 0.26
Nodes (6): audit_series(), collected_before_close(), main(), SeriesAudit, test_audit_detects_divergence_without_modifying_database(), test_month_close_boundaries()

### Community 163 - "ComparisonDetail.astro"
Cohesion: 0.16
Nodes (14): catalog, chartPath, comparisonIndex, Props, cards, Props, comparisonMessages, comparisonCards() (+6 more)

### Community 164 - "deploy"
Cohesion: 0.14
Nodes (12): 9. Não fazer, work(), _build_commit_message(), deploy(), _porcelain_paths(), _run_git(), _git_calls_recorder(), test_build_commit_message_format() (+4 more)

### Community 165 - "localized-content-loader.ts"
Cohesion: 0.09
Nodes (24): articles, articlesLoader, codes, collections, index, comparisonFields, IndicatorIndex, loadGroups() (+16 more)

### Community 166 - ".mcp.json"
Cohesion: 0.33
Nodes (5): npx, uvx, context7, sqlite, @upstash/context7-mcp

### Community 167 - "LocalizedPage.astro"
Cohesion: 0.06
Nodes (39): links, Props, articlesByIndicator, groups, Props, indicators, destination(), indicators (+31 more)

### Community 169 - "argparse"
Cohesion: 0.21
Nodes (8): access_token(), main(), parser(), article_url(), main(), read_sitemap(), verify_publication(), location()

### Community 171 - "report.py"
Cohesion: 0.17
Nodes (22): test_gsc_report_message_lists_sections(), fetch_all(), list_indicator_slugs(), _appearance_labels(), build_briefing(), _hygiene_counts(), _query_stats(), QueryStat (+14 more)

### Community 178 - "status_message"
Cohesion: 0.17
Nodes (11): errors_message(), _fmt_iso_local(), format_schedule(), logs_message(), status_message(), work(), work(), work() (+3 more)

### Community 180 - "BuildResult"
Cohesion: 0.36
Nodes (12): build_success_message(), deploy_success_message(), publish_summary_message(), send_build_success(), send_deploy_success(), test_build_success_message(), test_deploy_success_message(), test_publish_summary_message_full_success() (+4 more)

### Community 181 - "i18n-components.test.mjs"
Cohesion: 0.22
Nodes (3): attributes, expected, site

### Community 182 - "localized-publication.test.mjs"
Cohesion: 0.32
Nodes (6): PageTranslations, PublishedPageTranslations, publishedPageTranslations, english, englishGroup, spanish

### Community 183 - "build_article_images.py"
Cohesion: 0.18
Nodes (4): build_card(), main(), main(), _parse_since()

### Community 185 - "build_error_message"
Cohesion: 0.29
Nodes (6): build_error_message(), deploy_error_message(), send_build_error(), send_deploy_error(), test_build_error_message(), test_deploy_error_message()

### Community 187 - "unauthorized_message"
Cohesion: 0.67
Nodes (3): wrapper(), unauthorized_message(), test_unauthorized_message()

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 631 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **138 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RawDataPoint` connect `pytest` to `base.py`, `connection.py`, `ParseError`, `._fetch_window`, `.fetch`, `test_builder.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.06511627906976744 - nodes in this community are weakly interconnected._
- **Why does `get_connection()` connect `get_connection` to `test_formatters.py`, `deploy`, `pytest`, `test_schedule.py`, `ga4/collect.py`, `status_message`, `connection.py`, `scheduler.py`, `sync_claude.py`, `handlers.py`, `test_builder.py`, `db_conn`, `sqlite3`, `scheduler.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.05236091631603553 - nodes in this community are weakly interconnected._
- **Why does `list_values()` connect `pytest` to `builder.py`, `test_formatters.py`, `report.py`, `connection.py`, `scheduler.py`, `handlers.py`, `test_builder.py`, `scheduler.py`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `release_calendar.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12873563218390804 - nodes in this community are weakly interconnected._