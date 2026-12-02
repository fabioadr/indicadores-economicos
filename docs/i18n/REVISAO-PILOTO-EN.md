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

## Fontes e pontos de revisão

- Confirme a terminologia com o glossário. Nas páginas, use *Extended National Consumer Price Index (IPCA)*, *effective Selic rate*, *Selic rate target* e *DI rate (CDI)*. Use *percent per year* para a Selic da página e *year-to-date change* e *12-month change* para os acumulados de inflação. [Glossário do piloto](GLOSSARIO-EN.md).
- Confira a cesta, a população de referência, o crédito do IPCA e a inclusão dos meses inicial e final na calculadora do IBGE. O histórico local começa em janeiro de 1986, enquanto a série do IBGE começa em janeiro de 1980. [Painel do IBGE](https://www.ibge.gov.br/en/indicators), [calculadora e metodologia em português](https://www.ibge.gov.br/estatisticas/economicas/precos-e-custos/9256-ipca.html), [BCB SGS 433](https://www3.bcb.gov.br/sgspub/consultarvalores/consultarValoresSeries.do?hdOidSeriesSelecionadas=433&method=consultarGraficoPorId).
- Confira o nome e a unidade das séries da Selic, a coluna de vigência no histórico e as datas do exemplo no comunicado oficial. A tabela da versão inglesa pode ser atualizada em outro momento. [BCB SGS 4189](https://dadosabertos.bcb.gov.br/dataset/4189-taxa-de-juros---selic-acumulada-no-mes-anualizada-base-252), [BCB SGS 432](https://dadosabertos.bcb.gov.br/dataset/432-taxa-de-juros---meta-selic-definida-pelo-copom), [BCB SGS 4390](https://dadosabertos.bcb.gov.br/dataset/4390-taxa-de-juros---selic-acumulada-no-mes), [histórico do BCB em português](https://www.bcb.gov.br/controleinflacao/historicotaxasjuros), [comunicado 45.963](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?numero=45963&tipo=Comunicado).
- Confira a metodologia da DI, a tabela de CDI mensal e o formulário que aceita datas em `DD/MM/AAAA` e o percentual de CDI. Reabra o guia se a B3 atualizar a metodologia ou o BCB mudar o formulário. [Metodologia da B3](https://www.b3.com.br/en_us/market-data-and-indices/indices/indices-de-segmentos-e-setoriais/di/di-rate-calculation-criteria/), [BCB SGS 4391](https://www3.bcb.gov.br/sgspub/consultarvalores/consultarValoresSeries.do?hdOidSeriesSelecionadas=4391&method=consultarGraficoPorId), [calculadora de CDI do BCB](https://www3.bcb.gov.br/CALCIDADAO/publico/exibirFormCorrecaoValores.do?aba=5&method=exibirFormCorrecaoValores).

## Pendências antes da habilitação

- [ ] Conciliar o fechamento oficial com os valores locais de CDI de outubro e novembro e de Selic de novembro de 2026. Essas observações foram coletadas antes do fim dos respectivos meses. Em 2/12 a rotina registrou `skipped`, e a coleta incremental inicia no mês seguinte à última observação armazenada. Verificar também os acumulados derivados do CDI. Para a cobertura histórica, confira a diferença entre a data configurada e a primeira observação do IPCA e da Selic. [Conferência local](GLOSSARIO-EN.md#conferência-local-para-revisão), [auditoria reproduzível](AUDITORIA-SERIES.json).
- [ ] Conferir o HTML em preview isolada. Pontos de atenção incluem o rótulo `today` num dado com mês de referência, a diferença entre frequência mensal e unidade anual na Selic, os campos de acumulado sem valor nesse indicador e os rótulos de data estimada. Os templates do piloto exibem mensagem de indisponibilidade dos gráficos em inglês. Conferir a apresentação e eventuais ativos localizados antes de habilitar o lote. [Critérios do piloto](PLANO.md#critérios-do-piloto).
- [ ] Validar links, metadados e dados estruturados das nove páginas. No lote de habilitação, conferir o canonical próprio, alternates recíprocos, `x-default` para o original PT e sitemap. Os links internos escritos em Markdown usam os caminhos explícitos candidatos e dependem dos respectivos destinos habilitados. [Fluxo de habilitação](CONTEUDO.md#habilitação-controlada).
- [ ] Registrar os responsáveis pela revisão econômica e de inglês, ainda a designar. Após leitura e aprovação humana dos textos, registrar `review.by` e `review.date` em cada arquivo com `review.status` igual a `reviewed`. [Registro da revisão](CONTEUDO.md#revisão-e-build).

## Comparação oficial — 02/12/2026

Consulta somente de leitura ao SGS para dezembro/2024 a novembro/2026 identificou três
valores divergentes na Selic (junho, agosto e setembro/2026) e oito no CDI (abril a
novembro/2026). Para novembro, CDI acumulado local/oficial: ano 11,29%/12,77%,
12 meses 12,65%/14,14% e 24 meses 28,42%/30,13%. A correção dos dados e a validação
após recoleta continuam necessárias antes do piloto. Fontes: [SGS 4189](https://api.bcb.gov.br/dados/serie/bcdata.sgs.4189/dados?formato=json&dataInicial=01/12/2024)
e [SGS 4391](https://api.bcb.gov.br/dados/serie/bcdata.sgs.4391/dados?formato=json&dataInicial=01/12/2024).
