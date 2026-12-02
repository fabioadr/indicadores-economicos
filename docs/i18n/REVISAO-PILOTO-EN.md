# Revisão editorial do piloto em inglês

Preparado em 2 de dezembro de 2026. Os nove textos estão em `draft`. A seleção dos guias parte de dúvidas observadas no baseline. Os originais foram publicados após a janela analisada, por isso os dados sustentam a escolha das perguntas. [Baseline e seleção editorial](BASELINE.md).

| Caminho PT | Caminho candidato EN | Conferência editorial |
|---|---|---|
| `/` | `/en/` | O texto delimita a cobertura a inflação, Selic e CDI. Testar os cinco links para categorias e séries. |
| `/inflacao/` | `/en/inflation/` | O IPCA é a série apresentada. Conferir a explicação das três janelas de variação. |
| `/juros/` | `/en/interest-rates/` | Conferir a distinção entre as bases anual da Selic efetiva e mensal do CDI. |
| `/ipca/` | `/en/ipca/` | O IBGE calcula o IPCA e o BCB distribui sua variação mensal na série SGS 433. Conferir YTD e 12 meses com os mesmos períodos em PT. |
| `/selic/` | `/en/selic/` | A SGS 4189 compõe a Selic efetiva no mês e anualiza na base de 252 dias úteis. A SGS 432 traz a meta definida pelo Copom e a SGS 4390 expressa a efetiva acumulada em percentual no mês. |
| `/cdi/` | `/en/cdi/` | A B3 calcula a taxa DI de um dia e a SGS 4391 distribui o acumulado mensal em percentual. Conferir a distinção entre a taxa DI e o certificado de depósito interbancário. |
| `/artigos/como-conferir-o-cdi-de-uma-aplicacao-que-comecou-no-meio-do-mes/` | `/en/guides/check-cdi-for-part-of-a-month/` | Conferir as datas e os campos no formulário em português e o exemplo hipotético de BRL 5,000 × 1.0004⁵, que resulta em BRL 5,010.01. |
| `/artigos/onde-conferir-a-decisao-do-copom-e-a-partir-de-quando-ela-vale/` | `/en/guides/find-copom-decision-and-effective-date/` | Na 281ª reunião, decisão em 16/09/2026 e vigência a partir de 17/09/2026. Conferir a tabela de vigências, o comunicado e a ata. |
| `/artigos/como-atualizar-um-valor-antigo-pelo-ipca-na-calculadora-do-ibge/` | `/en/guides/adjust-an-amount-with-ibge-ipca-calculator/` | O mês inicial e o mês final entram na conta. Os exemplos hipotéticos resultam em BRL 515.10 com os dois fatores e BRL 510 com o segundo. |

## Conferência técnica dos rascunhos — 02/12/2026

- Os nove rascunhos foram comparados com os originais em português. A conferência de terminologia seguiu o glossário. A categoria de juros passou a explicitar que a unidade da Selic é percentual ao ano e a do CDI é percentual acumulado no mês. [Glossário do piloto](GLOSSARIO-EN.md), [BCB SGS 4189](https://dadosabertos.bcb.gov.br/dataset/4189-taxa-de-juros---selic-acumulada-no-mes-anualizada-base-252), [BCB SGS 4390](https://dadosabertos.bcb.gov.br/dataset/4390-taxa-de-juros---selic-acumulada-no-mes).
- O IBGE confirma o nome *Extended National Consumer Price Index*, a cobertura de famílias com renda mensal de um a quarenta salários mínimos nas áreas urbanas pesquisadas e as três janelas de variação. A calculadora inclui o mês inicial e o final, com campos `MM/AAAA`. Os resultados ilustrativos do guia conferem. O histórico local começa em janeiro de 1986 e o SGS 433 tem observações desde janeiro de 1980. [Metodologia do IBGE](https://www.ibge.gov.br/en/statistics/economic/prices-and-costs/17129-extended-national-consumer-price-index.html), [painel do IBGE](https://www.ibge.gov.br/en/indicators.html), [calculadora do IBGE](https://www.ibge.gov.br/estatisticas/economicas/precos-e-custos/9256-ipca.html), [BCB SGS 433](https://www3.bcb.gov.br/sgspub/consultarvalores/consultarValoresSeries.do?method=consultarSeries&series=433).
- A 281ª reunião anunciou a meta de 13,75% ao ano em 16/09/2026, com vigência a partir de 17/09. A meta de 14,00% ao ano vigorou até 16/09. A cópia indexada da tabela em inglês terminava na 280ª reunião na consulta. O guia remete ao histórico em português, ao comunicado da decisão e à ata em inglês. [Histórico do BCB](https://www.bcb.gov.br/controleinflacao/historicotaxasjuros), [observações SGS 432 no período](https://www3.bcb.gov.br/sgspub/consultarvalores/consultarValoresSeries.do?dataFim=03%2F10%2F2026&dataInicio=02%2F09%2F2026&hdOidSeriesSelecionadas=432&method=consultarValores&optSelecionaSerie=432&selTipoArqDownload=2), [comunicado](https://www.bcb.gov.br/controleinflacao/comunicadoscopom/21261), [ata em inglês](https://aprendervalor.bcb.gov.br/content/copom/copomminutes/Ata_281_final.pdf).
- A B3 publica a taxa DI de um dia em termos anuais. O rascunho explicita a elegibilidade das operações entre grupos distintos e o uso da Selic efetiva quando o volume ou o número de operações fica abaixo do mínimo. O guia usa uma taxa diária hipotética e o saldo de BRL 5,010.01 confere. O link abre diretamente o formulário de CDI do BCB com datas `DD/MM/AAAA`, valor inicial e percentual de CDI. [Metodologia da B3](https://www.b3.com.br/en_us/market-data-and-indices/indices/indices-de-segmentos-e-setoriais/di/di-rate-calculation-criteria/), [BCB SGS 4391](https://www3.bcb.gov.br/sgspub/consultarvalores/consultarValoresSeries.do?method=consultarSeries&series=4391), [calculadora de CDI do BCB](https://www3.bcb.gov.br/CALCIDADAO/publico/exibirFormCorrecaoValores.do?aba=5&method=exibirFormCorrecaoValores).

## Pendências antes da habilitação

- [ ] Verificar na prévia a sinalização clara de mês em andamento para CDI e Selic, inclusive em cartões e acumulados que usem a observação parcial. Ainda falta decidir a cobertura histórica do IPCA. As tabelas oficiais de Selic efetiva e CDI consultadas registram julho de 1986, e as séries locais começam em agosto. [Auditoria local](AUDITORIA-SERIES.json), [SGS 4189](https://dadosabertos.bcb.gov.br/dataset/4189-taxa-de-juros---selic-acumulada-no-mes-anualizada-base-252), [SGS 4391](https://www3.bcb.gov.br/sgspub/consultarvalores/consultarValoresSeries.do?method=consultarSeries&series=4391).
- [ ] Conferir na prévia a apresentação das unidades, os acumulados vazios da Selic, as datas estimadas e as mensagens de indisponibilidade dos gráficos em inglês. [Critérios do piloto](PLANO.md#critérios-do-piloto).
- [ ] Validar links, metadados e dados estruturados das nove páginas. No `Dataset`, conferir a unidade anual da Selic, a unidade acumulada mensal do CDI e a atribuição a IBGE e B3 como produtores e BCB como distribuidor. Na habilitação, conferir o canonical próprio, alternates recíprocos, `x-default` para o original PT e sitemap. [Fluxo de habilitação](CONTEUDO.md#habilitação-controlada).
- [ ] Registrar os responsáveis pela revisão econômica e de inglês, ainda a designar. Após leitura e aprovação humana dos textos, registrar `review.by` e `review.date` em cada arquivo com `review.status` igual a `reviewed`. [Registro da revisão](CONTEUDO.md#revisão-e-build).

## Comparação oficial — 02/12/2026

A consulta inicial ao SGS identificou três divergências na Selic e oito no CDI. Após a
recoleta, o confronto de dezembro de 2024 a novembro de 2026 confirmou 72 de 72 pontos
fechados entre o SGS, o SQLite e os JSONs, com 24 pontos de cada série 4189, 4391 e 4390.
Os acumulados do CDI em novembro conferem com a composição dos valores oficiais em
12,7653% no ano, 14,1410% em 12 meses e 30,1267% em 24 meses. As séries de juros já têm
observação de dezembro coletada em 02/12, com o mês ainda em andamento.
[SGS 4189](https://api.bcb.gov.br/dados/serie/bcdata.sgs.4189/dados?formato=json&dataInicial=01/12/2024),
[SGS 4391](https://api.bcb.gov.br/dados/serie/bcdata.sgs.4391/dados?formato=json&dataInicial=01/12/2024),
[SGS 4390](https://api.bcb.gov.br/dados/serie/bcdata.sgs.4390/dados?formato=json&dataInicial=01/12/2024).

## Prévia local — 02/12/2026

`.venv/bin/python scripts/preview_i18n_pilot.py` cria uma cópia temporária com os nove
rascunhos, apenas para revisão; não altera o manifesto nem registra aprovação real. O build
simulado conferiu 141 URLs canônicas, 9 delas em inglês, links, sitemap e hreflang, sem erros.
A prévia identifica CDI e Selic de dezembro como possivelmente parciais. O Dataset da Selic
recebe a unidade `percent per year`. Ficam pendentes a leitura humana, a atribuição de
fontes no Dataset, os gráficos localizados e a decisão sobre cobertura histórica.
