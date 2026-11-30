---
name: ga4-analytics
description: Consulta ou atualiza dados GA4 do Indicadores Econômicos Hoje e compara aquisição, páginas e eventos com o GSC.
metadata:
  routing-file: .agents/routing.toml
model: sonnet
effort: medium
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

# Consultar e atualizar o GA4

1. Para análises históricas, consulte `data/indicadores.db` em modo de leitura. Confira
   `ga4_sync_log` para a janela consultada e `MAX(date)` em `ga4_site_daily` para o último
   dia com dados. As tabelas de aquisição, páginas e eventos têm granularidades diferentes.
2. Para atualizar os dados locais, rode `.venv/bin/python -m pipeline.ga4.collect` na raiz.
   Para refazer uma janela, passe `--start AAAA-MM-DD --end AAAA-MM-DD`. O coletor usa o
   analytics-mcp com os caminhos explícitos do gcloud da conta Innevo. Passe credenciais
   apenas por caminho e mantenha tokens e conteúdo do ADC fora das saídas.
3. Para usuários únicos ou sessões de um período, peça `run_report` ao analytics-mcp na
   propriedade `257513458`, sem a dimensão `date`, com filtro `hostName` para
   `indicadoreseconomicoshoje.com.br` e `www.indicadoreseconomicoshoje.com.br`.
4. Para cruzar com o GSC, agregue cada fonte por período e `canonical_path` antes da junção.
   Diferencie cliques da busca, sessões e visualizações.

O dicionário das tabelas, filtros e exemplos SQL estão em [docs/ga/SETUP.md](../../../docs/ga/SETUP.md).
