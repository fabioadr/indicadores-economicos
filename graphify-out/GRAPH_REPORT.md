# Graph Report - indicadores-economicos  (2026-12-02)

## Corpus Check
- 298 files · ~419,723 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 9, .sqlite 1, .db 1)

## Summary
- 1567 nodes · 3918 edges · 172 communities (43 shown, 129 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 125 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0dee84b6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- datetime
- base.py
- builder.py
- test_builder.py
- pytest
- scheduler.py
- i18n.ts
- i18n.ts
- get_connection
- package.json
- is_due
- test_wage.py
- AGENTS.md
- send_message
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
- notifications.py
- config.py
- test_auth.py
- vercel.json
- tsconfig.json
- Astro Starter Kit: Minimal
- status_message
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
- indicadores-economicos
- BuildResult
- localized-content-loader.ts
- LocalizedPage.astro
- pathlib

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

## Communities (172 total, 129 thin omitted)

### Community 0 - "datetime"
Cohesion: 0.05
Nodes (53): execute(), fetch_all(), fetch_one(), fetch_access_token(), GscClient, GscRow, GscSite, collect() (+45 more)

### Community 1 - "base.py"
Cohesion: 0.15
Nodes (8): BaseConnector, ConnectorError, FetchError, get_connector(), register(), _backoff(), test_registry_resolves_bcb_sgs(), test_registry_resolves_ibge_sidra()

### Community 2 - "builder.py"
Cohesion: 0.12
Nodes (17): group_codes(), _build_categories(), _compute_next_by_id(), _current_year(), _groups_to_rebuild(), _latest_detail(), _latest_index(), _parse_iso() (+9 more)

### Community 3 - "test_builder.py"
Cohesion: 0.18
Nodes (18): build(), needs_rebuild(), _now_sp_iso(), _seed_ipca(), test_build_logs_recorded(), test_build_no_changes_keeps_existing_groups_json(), test_build_no_changes_skips_charts(), test_build_no_changes_still_ensures_groups_json() (+10 more)

### Community 4 - "pytest"
Cohesion: 0.06
Nodes (46): metric_label(), metric_legend_suffix(), normalize_group(), accumulate(), _compound_updates(), _get_aggregation_mode(), _level_updates(), _null_aggregations() (+38 more)

### Community 5 - "scheduler.py"
Cohesion: 0.21
Nodes (13): backfill_indicator(), _can_revise_monthly_accumulation(), _has_successful_collection_today(), _has_value_for_month(), _next_since(), _parse_iso_datetime(), run_all(), _run_collection() (+5 more)

### Community 7 - "i18n.ts"
Cohesion: 0.11
Nodes (22): alternates, Props, buttons, Props, VALID, indexTranslations(), isReviewed(), localeInfo (+14 more)

### Community 8 - "i18n.ts"
Cohesion: 0.09
Nodes (31): links, Props, navItems, Props, year, categories, currentCategory, homeHref (+23 more)

### Community 9 - "get_connection"
Cohesion: 0.06
Nodes (46): work_all(), work(), _auth_ok(), db_path(), build_parser(), _build_result_from_log(), cmd_backfill(), cmd_build() (+38 more)

### Community 10 - "package.json"
Cohesion: 0.09
Nodes (28): @astrojs/check, @astrojs/sitemap, @fontsource/fraunces, @fontsource/inter, tailwindcss, @tailwindcss/vite, @types/node, typescript (+20 more)

### Community 11 - "is_due"
Cohesion: 0.09
Nodes (8): is_cron_match(), is_due(), next_run(), validate_frequency(), TestIsCronMatch, TestIsDue, TestNextRun, TestValidateFrequency

### Community 12 - "test_wage.py"
Cohesion: 0.21
Nodes (10): _Point, _series(), test_empty_series(), test_highlights_2026_step(), test_steps_collapse_identical_months(), derive_highlights(), derive_steps(), _pct() (+2 more)

### Community 13 - "AGENTS.md"
Cohesion: 0.06
Nodes (27): 10. Antes de dizer que terminou, 11. Workflows (runbooks), 12. graphify, 1. Regras de ambiente (leia antes de executar qualquer coisa), 2. O projeto, 3. Stack, 4. Estrutura, 5. Comandos (+19 more)

### Community 14 - "send_message"
Cohesion: 0.22
Nodes (9): _credentials(), send_message(), _reset_warning_flag(), test_send_message_noop_when_no_chat_id(), test_send_message_noop_when_no_token(), test_send_message_posts_to_bot_api(), test_send_message_redacts_response_body_before_truncation(), test_send_message_swallows_http_errors() (+1 more)

### Community 15 - "connection.py"
Cohesion: 0.20
Nodes (12): BuildLog, CollectionLog, executescript(), get_last_successful_build(), list_active_indicators(), list_recent_collection_errors(), list_recent_collection_logs(), _row_to_collection_log() (+4 more)

### Community 16 - "format.ts"
Cohesion: 0.11
Nodes (26): groups, monthIndexByDate, monthlyValues, Props, years, monthlyValues, Props, yearRows (+18 more)

### Community 17 - "IndicatorCard.astro"
Cohesion: 0.08
Nodes (37): hasRelatedArticles, Props, destinationLocale, href, name, Props, ChartAsset, Props (+29 more)

### Community 18 - "BaseLayout.astro"
Cohesion: 0.13
Nodes (8): defaultAlternate, locale, Props, structuredData, structuredJson, meta, meta, meta

### Community 19 - "BCBSGSConnector"
Cohesion: 0.18
Nodes (11): BCBSGSConnector, _no_pagination_pause(), test_404_returns_empty_list(), test_502_is_retried_then_parsed(), test_connect_error_is_retried_then_parsed(), test_decimal_with_comma_is_parsed(), test_empty_body_is_retried_then_parsed(), test_http_error_raises_fetch_error() (+3 more)

### Community 20 - "test_formatters.py"
Cohesion: 0.16
Nodes (21): collect_result_message(), collect_summary_message(), _fmt_month(), indicators_message(), work(), send_collect_success(), _BuildLog, _Indicator (+13 more)

### Community 21 - "data.ts"
Cohesion: 0.06
Nodes (34): Props, Props, calendarIndicatorName(), calendarMessages, indicatorNames, ptBR, TranslatedNames, CalendarEntry (+26 more)

### Community 22 - "charts.py"
Cohesion: 0.11
Nodes (19): _accumulate_running(), _category_color(), generate_chart_current_year(), generate_chart_history(), _last_per_month(), _level_label(), _save_empty(), _style_axes() (+11 more)

### Community 23 - "Indicator"
Cohesion: 0.12
Nodes (20): collect_error_message(), send_collect_error(), estimated_next_release(), fetch_ibge_calendar(), _match_code(), next_release_for(), _parse_release_date(), refresh_official_dates() (+12 more)

### Community 24 - "IBGESIDRAConnector"
Cohesion: 0.18
Nodes (12): _load_fixture(), _no_pagination_pause(), test_dash_and_ellipsis_are_skipped(), test_empty_response_returns_empty_list(), test_http_404_raises_fetch_error(), test_http_500_raises_fetch_error(), test_malformed_json_raises_parse_error(), test_multiple_localities_are_filtered_by_nivel() (+4 more)

### Community 25 - "notifications.py"
Cohesion: 0.15
Nodes (12): build_error_message(), deploy_error_message(), gsc_collect_error_message(), gsc_collect_success_message(), send_build_error(), send_deploy_error(), send_gsc_collect_error(), send_gsc_collect_success() (+4 more)

### Community 26 - "config.py"
Cohesion: 0.08
Nodes (10): _apply_pending_migrations(), build_application(), main(), _path_from_env(), redact_telegram_token(), _RedactingFormatter, setup_logging(), log_outputs() (+2 more)

### Community 27 - "test_auth.py"
Cohesion: 0.24
Nodes (4): _fake_update(), test_authorized_chat_passes(), test_missing_chat_id_blocks(), test_unauthorized_chat_replies_and_skips()

### Community 28 - "vercel.json"
Cohesion: 0.33
Nodes (5): buildCommand, framework, installCommand, outputDirectory, redirects

### Community 29 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): astro/tsconfigs/strict, exclude, extends, include

### Community 30 - "Astro Starter Kit: Minimal"
Cohesion: 0.40
Nodes (4): Astro Starter Kit: Minimal, 🧞 Commands, 🚀 Project Structure, 👀 Want to learn more?

### Community 31 - "status_message"
Cohesion: 0.22
Nodes (9): errors_message(), _fmt_iso_local(), logs_message(), status_message(), work(), work(), test_errors_message_empty(), test_logs_message_empty() (+1 more)

### Community 32 - "allowBuilds"
Cohesion: 0.50
Nodes (3): allowBuilds, esbuild, sharp

### Community 33 - "localized-routes.test.mjs"
Cohesion: 0.05
Nodes (30): articleId, indicator, latest, localizedText, manifest, originalArticleBody, pages, publishedDate (+22 more)

### Community 53 - "ParseError"
Cohesion: 0.26
Nodes (3): ParseError, RawDataPoint, IBGESIDRAConnector

### Community 54 - "formatMonthYear"
Cohesion: 0.06
Nodes (32): links, Props, loadIndex(), escape(), inline(), renderMarkdown(), articles, series (+24 more)

### Community 55 - "formatters.py"
Cohesion: 0.17
Nodes (17): wrapper(), collect_starting_message(), _fmt_ctr_ratio(), _fmt_delta(), _fmt_int(), _fmt_number(), _fmt_pct(), _fmt_pos() (+9 more)

### Community 57 - "validate_build"
Cohesion: 0.05
Nodes (43): main(), _parse_since(), main(), _parse_since(), access_token(), main(), parser(), article_url() (+35 more)

### Community 58 - "authorized_only"
Cohesion: 0.08
Nodes (42): authorized_only(), format_schedule(), help_message(), cmd_agendamento(), work(), cmd_agendar(), work(), cmd_cancelar() (+34 more)

### Community 61 - "test_scheduler.py"
Cohesion: 0.13
Nodes (20): work_single(), collect_single(), db_conn(), _ind(), _no_pagination_pause(), _seed_indicator(), test_backfill_starts_at_indicator_inception(), test_collect_single_can_retry_revision_after_aggregation_failure() (+12 more)

### Community 164 - "BuildResult"
Cohesion: 0.15
Nodes (22): build_success_message(), deploy_success_message(), publish_summary_message(), work(), send_build_success(), send_deploy_success(), test_build_success_message(), test_deploy_success_message() (+14 more)

### Community 165 - "localized-content-loader.ts"
Cohesion: 0.11
Nodes (21): astro, astro@^7.4.13, articles, articlesLoader, codes, collections, index, IndicatorIndex (+13 more)

### Community 167 - "LocalizedPage.astro"
Cohesion: 0.12
Nodes (16): links, Props, categoryCodes, categorySeries, commonJsonLd, localizedCategory, localizedIndicators, localizedNames (+8 more)

### Community 171 - "pathlib"
Cohesion: 0.08
Nodes (27): npx, uvx, context7, sqlite, @upstash/context7-mcp, collect(), fetch(), main() (+19 more)

## Knowledge Gaps
- **5 isolated node(s):** `npx`, `uvx`, `@upstash/context7-mcp`, `astro/tsconfigs/strict`, `indicadores-economicos`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 589 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **129 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_connection()` connect `get_connection` to `config.py`, `BuildResult`, `pytest`, `test_builder.py`, `pathlib`, `connection.py`, `test_formatters.py`, `validate_build`, `authorized_only`, `test_scheduler.py`, `status_message`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `build()` (e.g. with `9. Não fazer` and `IndicatorValue`) actually correct?**
  _`build()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `npx`, `uvx`, `@upstash/context7-mcp` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `datetime` be split into smaller, more focused modules?**
  _Cohesion score 0.05204336947456213 - nodes in this community are weakly interconnected._
- **Why does `RawDataPoint` connect `ParseError` to `base.py`, `test_builder.py`, `pytest`, `connection.py`, `.fetch`, `BCBSGSConnector`, `._fetch_window`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12043010752688173 - nodes in this community are weakly interconnected._
- **Why does `build()` connect `test_builder.py` to `builder.py`, `BuildResult`, `pytest`, `get_connection`, `AGENTS.md`, `connection.py`, `charts.py`, `notifications.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._