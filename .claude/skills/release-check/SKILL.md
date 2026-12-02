---
name: release-check
description: Smoke check obrigatório antes de commit ou push de mudanças no pipeline ou site. Use quando o usuário pedir "checa antes de subir", "valida antes de commitar", ou explicitamente "/release-check".
metadata:
  routing-file: .agents/routing.toml
model: haiku
effort: low
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

# Release Check

Workflow para validar mudanças antes de commit/push, sem inflar o contexto principal.

## Etapas

Confira a sincronização das instruções com `.venv/bin/python scripts/sync_claude.py --check`.
Rodar as 4 primeiras etapas em paralelo onde possível. Capturar exit codes; mostrar só o sumário consolidado.

1. **Lint Python**: `.venv/bin/ruff check pipeline/`
   - PASS se exit 0
   - FAIL: primeira linha de cada erro

2. **Testes Python**: `.venv/bin/pytest pipeline/ -q --no-header --tb=line`
   - Em clientes com execução em segundo plano, ela pode ser usada para a suíte completa
   - PASS se exit 0
   - FAIL: linha do primeiro teste que falhou

3. **Validate build**: `bash scripts/validate-fase2-build.sh`
   - PASS se exit 0
   - FAIL: lista de artefatos faltantes

4. **Type check site**: `cd site && pnpm astro check`
   - PASS se exit 0
   - FAIL: primeira linha de erro

5. **I18n e build do site**: `node site/tests/i18n.test.mjs`,
   `node site/tests/i18n-components.test.mjs`, `node site/tests/localized-content.test.mjs`,
   `node site/tests/localized-publication.test.mjs`, `node site/tests/localized-routes.test.mjs`,
   `.venv/bin/pytest scripts/tests/test_validate_i18n.py scripts/tests/test_i18n_series_audit.py -q`, `cd site && pnpm build`,
   `.venv/bin/python scripts/validate_i18n.py` (da raiz).
   - Execute o validador após o build, para verificar artefatos atuais.
   - PASS se todos retornarem exit 0.

6. **Git status**: `git status -s` (informativo, não falha)
   - Listar arquivos não commitados (resumido)

## Atalho

`bash scripts/precommit.sh` faz 1+3+4+5 em sequência fail-fast. Use isso e rode pytest separado em background se a suíte for lenta.

## Saída esperada

```
## Release check

- ruff:         PASS | FAIL | SKIP (<N> issues)
- pytest:       PASS | FAIL (<linha>)
- validate:     PASS | FAIL (<arquivo faltando>)
- astro check:  PASS | FAIL (<linha>)
- i18n/build:   PASS | FAIL (<primeiro erro>)
- uncommitted:  <N arquivos>

Status: PASS | FAIL
```

Se FAIL em qualquer etapa, **não autorize commit/push**. Devolva primeiro erro e pergunte se o usuário quer corrigir ou seguir.

Se PASS em tudo, sugira a mensagem de commit em Conventional Commits (`feat(site): ...`, `fix(pipeline): ...`) baseada no diff. Não faça o commit sem pedido explícito.

Os 85 avisos históricos do Ruff foram corrigidos em 02/12/2026; a baseline agora é zero.
O teste de backfill verifica a data de início do indicador, reprocessamento e idempotência.
