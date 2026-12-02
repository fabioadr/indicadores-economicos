# Reprodução da linha de base

Extração de 2026-12-02. As janelas inclusivas são 2026-10-28 a 2026-11-24 (`current`) e 2026-09-30 a 2026-10-27 (`previous`). Rode os comandos da raiz do repositório. Os arquivos guardam apenas agregados.

## GA4

Use o relatório `run_report` do analytics-mcp. Cada bloco de [ga4.json](ga4.json) guarda os argumentos da chamada e os metadados devolvidos. As linhas compactas de `response.rows` seguem a ordem de `response.dimensions`, seguida por `response.metrics`. `dateRange` identifica as duas janelas na resposta da API. Preserve as contagens e as linhas de zero que a API devolve ao comparar períodos. `rowCount` é o campo da API e as comparações podem materializar duas linhas para uma mesma combinação de dimensões.

- `days` mede sessões diárias com filtro de host público. `total` agrega usuários ativos, sessões, sessões engajadas e visualizações por janela.
- `countries` e `languages` agrupam separadamente por país geolocalizado e configuração de idioma do navegador ou dispositivo. As variantes `en-us`, `en-us@posix` e `en-gb` entram no grupo inglês.
- `country-pages` e `country-channel` filtram países de referência em mercados anglófonos e hispanófonos. `language-pages` usa o código de idioma com prefixo EN ou ES. Os recortes de páginas medem visualizações e guardam `pagePath` como retornado, inclusive variantes sem barra. A soma por página no resumo reúne somente as duas variantes de `/selic/`.

Documentação das dimensões e métricas no [Google Analytics Data API](https://developers.google.com/analytics/devguides/reporting/data/v1/api-schema).

## Search Console

O [gsc.json](gsc.json) guarda a propriedade, os argumentos e os resultados da API de pesquisa Web com `dataState: final`. As linhas contêm os campos de dimensão em `request.dimensions`, seguidos de `metrics`. `ctr` é uma proporção. `returnedRows` conta a resposta antes da seleção de consultas. Para repetir qualquer bloco, copie datas, dimensões, limite e deslocamento do campo `request` para o script.

```bash
.venv/bin/python scripts/gsc_readonly.py query \
  --site sc-domain:indicadoreseconomicoshoje.com.br \
  --start-date 2026-10-28 --end-date 2026-11-24 \
  --dimensions country query --row-limit 1000 --start-row 0
```

`type` usa o padrão Web da API. Foram preservadas todas as linhas recebidas de datas, países e pares país/página. Para consultas, foi preservada a amostra das linhas com termos candidatos EN/ES conforme a expressão regular `querySelection.keywords`, aplicada sem distinção de caixa (`re.IGNORECASE`). Em país/consulta, a seleção inclui também todas as linhas recebidas dos países em `querySelection.markets`. A língua foi avaliada pelo texto dos termos guardados. A API prioriza cliques, limita as linhas e pode omitir termos anonimizados. A granularidade altera os totais e o cruzamento por página usa a agregação `byPage`. Calcule o CTR consolidado como cliques ÷ impressões e a posição consolidada como média ponderada pelas impressões. [Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query)

A tentativa no sandbox parou antes da requisição HTTPS, com código 1 do gcloud ao obter o token. A execução do mesmo script com permissão de rede retornou os dados. A autenticação operacional e a configuração pessoal ficaram como estavam.

## Relatórios locais

Os arquivos [editorial-pages.json](editorial-pages.json) e [editorial-queries.json](editorial-queries.json) são a saída bruta do relatório em modo somente leitura. O arquivo de páginas usa `canonical_path` e o relatório de consultas mostra os 15 termos com mais impressões por indicador. As duas janelas têm 28 dias cobertos pelos logs locais em cada fonte.

```bash
.venv/bin/python -m pipeline.ga4.editorial pages --days 28 --end 2026-11-24 \
  --path / --path /inflacao/ --path /juros/ --path /ipca/ --path /selic/ \
  --path /cdi/ --path /selic-acumulada/ \
  --path /artigos/como-conferir-o-cdi-de-uma-aplicacao-que-comecou-no-meio-do-mes/ \
  --path /artigos/onde-conferir-a-decisao-do-copom-e-a-partir-de-quando-ela-vale/ \
  --path /artigos/como-atualizar-um-valor-antigo-pelo-ipca-na-calculadora-do-ibge/
.venv/bin/python -m pipeline.ga4.editorial queries --days 28 --end 2026-11-24 \
  --limit 15 --path /ipca/ --path /selic/ --path /cdi/ --path /selic-acumulada/
```
