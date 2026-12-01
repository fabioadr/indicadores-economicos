---
name: editorial-opportunities
description: Identifica oportunidades editoriais com dados locais do GA4 e GSC e entrega evidências para a curadoria.
metadata:
  routing-file: .agents/routing.toml
model: sonnet
effort: medium
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

Rode o relatório local da raiz. Ele abre o SQLite em leitura e já devolve a cobertura dos dois períodos em cada resposta. Comece por páginas. Aprofunde somente as perguntas que possam mudar uma decisão.

```bash
.venv/bin/python -m pipeline.ga4.editorial pages --days 28
.venv/bin/python -m pipeline.ga4.editorial queries --path /inpc/ --path /ipca/ --days 89 --limit 5
.venv/bin/python -m pipeline.ga4.editorial queries --term inpc --term ipca --days 89
```

Use `--end YYYY-MM-DD` para reproduzir uma análise. O padrão termina no último dia importado em comum. Compare os dias cobertos com os dias solicitados antes de descrever uma tendência. Repita `--path` para reunir URLs na mesma leitura e use `--new` para termos ausentes na janela anterior. Cada lista de páginas é um ranking independente. Para acompanhar uma URL nos dois períodos, use `--path`. Ausência de linha significa ausência de registro. GA4 traz atividade da página em todos os canais. Apenas o GSC associa consultas a páginas. Para termos que o site ainda não alcança, registre evidência externa separadamente (por exemplo, Trends Brasil, com região e intervalo). Recorra aos runbooks ga4-analytics e gsc-readonly para atualização ou dimensões indisponíveis localmente.

Agrupe variantes pela pergunta respondida. Consulte a descrição e o histórico da página do indicador, o grupo em /comparar/ e o acervo existente. Para cada oportunidade, entregue pergunta, indicador principal, URLs verificadas, janela, métricas, origem da evidência, confiança e ação sugerida (cobrir, criar, atualizar ou acompanhar). Uma busca por tabela costuma justificar verificar a tabela existente. Baixo CTR exige considerar posição e intenção. Entregue o resumo uma vez para a curadoria reutilizar.
