# APIs de dados: regras de uso e política de coleta

Pesquisa feita em 2026-12-16. "Oficial" é o que está em página do próprio provedor;
"terceiros" é relato de comunidade e não deve ser tratado como contrato.

## BCB SGS (`bcb_sgs`)

`https://api.bcb.gov.br/dados/serie/bcdata.sgs.{id}/dados`, sem chave.

| Regra | Valor | Fonte |
|---|---|---|
| Janela por consulta com datas | máximo de 10 anos, erro se exceder (desde 26/03/2025) | oficial [1] |
| Filtros | o volume passou a ser limitado, com uso de filtros obrigatório | oficial [1] |
| `/ultimos/{N}` | N máximo de 20 | oficial [1] |
| Datas | `dd/MM/aaaa`, `formato=json` | oficial [1] |
| Licença | Open Database License (ODbL) | oficial [1] |
| Limite de requisições | **não encontrado** em nenhuma página oficial lida | — |
| Bloqueio por excesso | há relato de bloqueio temporário (HTTP 429), sem confirmação oficial | terceiros |
| Erro de janela | HTTP 406 em série diária sem `dataInicial` ou acima de 10 anos | terceiros [2] |

O conector usa janelas de 5 anos e 1 s entre janelas.

### "Requisição inválida!"

Página HTML com HTTP 200 que o firewall do BCB devolve no lugar do JSON. Não há documentação
oficial sobre ela. Em dezembro de 2026 afetou todas as séries deste host de 09/12 a 15/12,
e a API voltou a responder em 16/12 após a troca de IP. Isso sugere bloqueio por IP, mas não
prova se o motivo foi o nosso volume ou a reputação do endereço recebido.
Se persistir, informe o código de suporte da mensagem ao BCB.

## IBGE (`ibge_sidra` e `ibge_calendario`)

`https://servicodados.ibge.gov.br/api/v3/{agregados,calendario}`, sem chave.

A documentação oficial (`/api/docs`) respondeu **HTTP 403** ao acesso automatizado, então os
itens abaixo não foram confirmados na fonte.

| Regra | Valor | Fonte |
|---|---|---|
| Tamanho da consulta de agregados | até 100.000 valores (variáveis × categorias × períodos × localidades) | terceiros [3] |
| Consultas grandes | podem falhar com HTTP 500 perto de 50.000 valores | terceiros [3] |
| Limite de requisições | **não encontrado** | — |

Nossas consultas pedem uma variável, uma localidade e até 60 períodos.

## Google (fora do controle de requisições deste documento)

Valores vistos em resultado de busca das páginas oficiais, sem leitura integral.

- Search Console, Search Analytics: 1.200 consultas por minuto por site [4].
- GA4 Data API, propriedade padrão: 200.000 tokens por dia e 40.000 por hora [5].

A coleta do GSC é semanal e a do GA4 é manual.

## Política de coleta deste projeto

Os limites abaixo são **nossos**, não das APIs. Implementação em
`pipeline/core/collection_plan.py` e `pipeline/core/request_log.py`.

| Situação | Quando consulta |
|---|---|
| Série mensal | da véspera da divulgação até 5 dias depois; após isso, a cada 3 dias até o dado chegar |
| Data só estimada | além da janela, uma sondagem semanal nos 16 dias anteriores |
| CDI, Selic, TR, poupança | dias 1 a 3 do mês e depois uma vez por semana |
| Sem data prevista (salário mínimo) | uma vez por semana |
| Calendário do IBGE | uma vez por semana |
| Já coletado com sucesso hoje | não consulta |
| Firewall rejeitou | sem nova tentativa; a API fica pausada por 12 h |
| Coleta manual repetida no dia ou API pausada | avisa e só executa com `--force` / `forçar` |

Cada requisição HTTP (inclusive as repetições) fica em `api_requests`. Acompanhe com
`.venv/bin/python -m pipeline.cli usage` ou `/coletas` no bot. O alerta de volume é de
50 requisições por API em 24 h. Chamadas feitas com `curl` ou pelos scripts de
`scripts/debug/` não são contadas.

## Fontes

1. [Portal de Dados Abertos do BCB, recurso da série 11](https://dadosabertos.bcb.gov.br/dataset/11-taxa-de-juros---selic/resource/b73edc07-bbac-430c-a2cb-b1639e605fa8)
2. [Relato de HTTP 406 no SGS](https://github.com/Fincept-Corporation/FinceptTerminal/issues/427)
3. [ibger, conceitos da API de agregados](https://docs.ropensci.org/ibger/articles/api-concepts.html)
4. [Search Console API, limites de uso](https://developers.google.com/webmaster-tools/limits)
5. [GA4 Data API, cotas](https://developers.google.com/analytics/devguides/reporting/data/v1/quotas)
