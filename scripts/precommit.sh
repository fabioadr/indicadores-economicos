#!/usr/bin/env bash
# Pre-commit / release smoke check: lint, artifacts, site and i18n.
# Pytest fica fora deste wrapper porque pode ser longo — rode em paralelo via:
#   .venv/bin/pytest pipeline/ -q  (em outro terminal ou run_in_background)
#
# Exit code != 0 em qualquer falha. Output enxuto (só linhas com erro).
set -e

step() { echo; echo "=== $1 ==="; }

step "agent instructions"
.venv/bin/python scripts/sync_claude.py --check

step "ruff check pipeline/"
RUFF=""
if command -v ruff >/dev/null 2>&1; then RUFF="ruff"; fi
if [[ -x .venv/bin/ruff ]]; then RUFF=".venv/bin/ruff"; fi
if [[ -z "$RUFF" ]]; then
  echo "⚠ ruff não instalado (skip). Instale com: uv sync"
else
  $RUFF check pipeline/ || { echo "✗ ruff falhou"; exit 1; }
  echo "✓ ruff ok"
fi

step "validate-fase2-build.sh"
bash scripts/validate-fase2-build.sh

step "site astro check"
if (cd site && pnpm astro check >/tmp/astro-check.log 2>&1); then
  echo "✓ astro check ok"
else
  grep -E "error|Error|✘|✗" /tmp/astro-check.log | head -10
  echo "✗ astro check falhou (log: /tmp/astro-check.log)"
  exit 1
fi

step "i18n helper tests"
(cd site && node tests/i18n.test.mjs)
node site/tests/localized-content.test.mjs
node site/tests/localized-publication.test.mjs
node site/tests/localized-routes.test.mjs
node site/tests/home-parity.test.mjs
.venv/bin/python scripts/preview_i18n_pilot.py --all
node site/tests/i18n-components.test.mjs
.venv/bin/pytest scripts/tests/test_validate_i18n.py scripts/tests/test_i18n_series_audit.py -q

step "site build"
if (cd site && pnpm build >/tmp/astro-build.log 2>&1); then
  echo "✓ site build ok"
else
  tail -20 /tmp/astro-build.log
  exit 1
fi

step "validate i18n"
.venv/bin/python scripts/validate_i18n.py

echo
echo "✓ Pre-commit OK. Pytest separado: .venv/bin/pytest pipeline/ -q"
