# Google Analytics 4

O histórico diário de produção fica em `data/indicadores.db`, o mesmo SQLite versionado que
armazena o GSC. Os CSVs em `docs/ga/` e `docs/gsc/` são exportações históricas da interface.

## Fonte e escopo

A conta Innevo contém a propriedade **Indicadores Econômicos Hoje** (`257513458`, fuso
`America/Sao_Paulo`). A consulta ao GA4 usa um filtro de inclusão em `hostName` com os
valores exatos `indicadoreseconomicoshoje.com.br` e `www.indicadoreseconomicoshoje.com.br`.
A propriedade também recebeu tráfego de `localhost`. O filtro restringe a coleta aos hosts
públicos e mantém todos os canais de aquisição, inclusive referências.

| Tabela | Uma linha por | Métricas e uso |
|---|---|---|
| `ga4_site_daily` | Dia | Usuários ativos e novos, sessões e sessões engajadas, visualizações, eventos, segundos de engajamento |
| `ga4_acquisition_daily` | Dia, canal padrão da sessão e origem/mídia da sessão | Sessões, sessões engajadas e usuários ativos |
| `ga4_page_daily` | Dia e caminho da página, sem query string | Visualizações, usuários ativos, segundos de engajamento e eventos. `canonical_path` segue a normalização do GSC |
| `ga4_event_daily` | Dia e nome do evento | Contagem do evento e usuários totais que o dispararam |
| `ga4_sync_log` | Janela consultada | Última importação bem-sucedida (UTC), propriedade, fuso e número de linhas por relatório |

## Atualizar o banco

Da raiz do repositório, com o ambiente preparado por `uv sync`:

```bash
.venv/bin/python -m pipeline.ga4.collect
.venv/bin/python -m pipeline.ga4.collect --start 2025-06-21 --end 2026-11-28
```

Na primeira execução, o intervalo padrão vai da menor à maior data em `gsc_page_daily`.
Depois, o coletor relê os últimos sete dias da janela já importada e avança até a data
mais recente do GSC. Os limites explícitos são inclusivos. Use `--db CAMINHO` para um
SQLite de teste do projeto. A atualização do GA4 é manual.

O módulo inicia `uvx analytics-mcp` e usa o SDK de desenvolvimento `mcp` para chamar
`run_report`. Ele passa `CLOUDSDK_CONFIG=/home/fabio_diniz/.config/innevo-marketing/gcloud`,
`GOOGLE_APPLICATION_CREDENTIALS` apontando para `application_default_credentials.json`
nesse diretório e `GOOGLE_CLOUD_PROJECT=innevo-marketing`. Somente o processo do Google
consome o arquivo. O servidor e o SDK usam o protocolo MCP por entrada e saída padrão.
[Servidor oficial do Google Analytics](https://github.com/googleanalytics/google-analytics-mcp)

A migração 011 cria as tabelas. A coleta ordena e pagina cada relatório até o total informado
pelo GA4. Resultados com amostragem, perda por agregação, truncamento ou limiar informado
interrompem a importação. O coletor substitui a janela dos quatro relatórios e registra
a cobertura em uma única transação. Datas sem linhas permanecem ausentes.

## Consultar e interpretar

```sql
SELECT start_date, end_date, fetched_at FROM ga4_sync_log ORDER BY fetched_at DESC LIMIT 1;
SELECT MIN(date), MAX(date), COUNT(*) AS dias_com_dados FROM ga4_site_daily;
SELECT canonical_path, SUM(views) AS visualizacoes FROM ga4_page_daily
WHERE date BETWEEN '2026-11-01' AND '2026-11-28'
GROUP BY canonical_path ORDER BY visualizacoes DESC LIMIT 10;
```

Para contar usuários distintos ou obter sessões do período, use `run_report` com o mesmo filtro
de host e sem a dimensão `date`. Uma pessoa pode aparecer em vários dias, páginas ou eventos.
Na coleta de 21/06/2025 a 28/11/2026, o relatório do período retornou **2.716 usuários ativos,
3.324 sessões, 3.912 visualizações e 13.482 eventos**. A soma das linhas diárias retornou
3.329 sessões. Visualizações e eventos coincidiram com o relatório do período.
[Dimensões e métricas do GA4](https://developers.google.com/analytics/devguides/reporting/data/v1/api-schema)

Para comparar páginas com o GSC, agregue cada tabela por `canonical_path` na janela desejada
antes de fazer o JOIN. Uma página pode ter várias URLs de origem no GSC. O GA4 usa o dia de
São Paulo e o GSC usa o dia do Pacífico, então a virada do dia difere entre as fontes.
[Referência de Search Analytics](https://developers.google.com/webmaster-tools/v1/searchanalytics/query)

## Consultas editoriais locais

Da raiz, use o relatório em modo de leitura. Cada resposta JSON contém as datas
das duas janelas e quantos dias cada fonte importou com sucesso. O limite padrão
é de oito resultados por lista. Nenhuma chamada ao Google ou ao Telegram faz
parte desses comandos.

```bash
.venv/bin/python -m pipeline.ga4.editorial coverage
.venv/bin/python -m pipeline.ga4.editorial pages --days 28 --path /inpc/
.venv/bin/python -m pipeline.ga4.editorial queries --days 89 --term inpc --term ipca
.venv/bin/python -m pipeline.ga4.editorial queries --new --days 28 --limit 5
```

Com `--end AAAA-MM-DD`, a consulta é reproduzível para a mesma versão do banco.
O padrão usa o dia importado mais recente em comum. `--new` seleciona consultas
observadas na janela corrente que não tiveram linha na anterior, dentro do mesmo
recorte. Verifique a cobertura antes de interpretar como novidade. Em `queries`,
`--path` seleciona as impressões daquela página no GSC. Repita `--path`
para consultar várias páginas no mesmo comando. Para consultas, o limite vale
por página. Aponte para a URL da série ou do artigo. A posição é ponderada
por impressões. Em `pages`, as origens são agregadas antes da junção. Uma fonte
sem linha aparece como `null`. Os segundos de engajamento e as visualizações
referem-se a todos os canais daquela página.
