# Linha de base da internacionalização

Extração em **2026-12-02**. A janela atual vai de **2026-10-28 a 2026-11-24** e a anterior de **2026-09-30 a 2026-10-27**, com 28 dias inclusivos cada. O GA4 da propriedade `257513458` foi filtrado pelos hosts `indicadoreseconomicoshoje.com.br` e `www.indicadoreseconomicoshoje.com.br`. O GSC consultou a busca Web na propriedade de domínio `sc-domain:indicadoreseconomicoshoje.com.br`, com `dataState: final`. Veja [os arquivos e comandos de reprodução](baseline/README.md).

As duas APIs retornaram linhas em todos os dias das duas janelas. O GSC retornou dados finais até 30/11. O relatório diário de sessões do GA4 também consultou até 30/11 e teve sua última linha em 24/11. Os logs locais de importação cobrem até 28/11 nas duas fontes, com registro de atividade GA4 até 24/11. A comparação usa o último dia com linha nas duas APIs como corte conservador. O GA4 não oferece o mesmo marcador de dados finais do GSC, e dias sem linha não diagnosticam a causa nem confirmam ausência de atividade.

## Alcance e engajamento

| Métrica geral | Atual | Anterior |
|---|---:|---:|
| GA4 · usuários ativos | 463 | 335 |
| GA4 · sessões | 520 | 385 |
| GA4 · sessões engajadas | 230 | 223 |
| GA4 · visualizações | 591 | 421 |
| GSC · impressões | 18.066 | 10.533 |
| GSC · cliques | 122 | 95 |
| GSC · CTR | 0,68% | 0,90% |
| GSC · posição média ponderada | 9,41 | 10,80 |

| País | Sessões GA4 atual / anterior | Impressões GSC atual / anterior | Cliques GSC atual / anterior |
|---|---:|---:|---:|
| Brasil | 358 / 312 | 17.397 / 9.607 | 118 / 88 |
| Estados Unidos | 79 / 35 | 329 / 379 | 2 / 1 |
| Reino Unido | 0 / 2 | 22 / 35 | 0 / 1 |
| Canadá | — / — | 42 / 25 | 0 / 0 |
| Espanha | 0 / 3 | 15 / 29 | 0 / 0 |
| México | — / — | 11 / 9 | 0 / 0 |
| Argentina | — / — | 6 / 12 | 0 / 0 |

Zero indica uma métrica devolvida como zero. O travessão indica que a API do GA4 não devolveu linha para o país. A tabela detalhada do GSC preserva CTR e posição por país. [GA4](baseline/ga4.json) · [GSC](baseline/gsc.json)

O GA4 registrou **148 sessões em configurações EN** na janela atual e 58 na anterior, com 11 e 23 sessões engajadas, respectivamente. A variante `en-us` respondeu por 144 e 57 sessões. Nenhum código de idioma ES apareceu nos relatórios. Dos EUA, 77 das 79 sessões atuais foram diretas e duas vieram da busca orgânica, mesma contagem orgânica da janela anterior. A geolocalização e o idioma do navegador ou dispositivo medem sinais distintos. O volume direto e o baixo engajamento reduzem a confiança em interpretar a alta de sessões EN como aumento da demanda orgânica. [GA4](baseline/ga4.json)

## Páginas em português usadas como referência

| Página | GA4 visualizações atuais | GSC impressões | GSC cliques | CTR | Posição |
|---|---:|---:|---:|---:|---:|
| `/` | 182 | 256 | 2 | 0,78% | 38,15 |
| `/inflacao/` | 8 | 47 | 0 | 0% | 18,57 |
| `/juros/` | 14 | 8 | 0 | 0% | 14,75 |
| `/ipca/` | 14 | 226 | 0 | 0% | 21,14 |
| `/selic/` | 17 | 492 | 1 | 0,20% | 5,22 |
| `/cdi/` | 70 | 5.297 | 50 | 0,94% | 8,09 |
| `/selic-acumulada/` | 29 | 370 | 6 | 1,62% | 9,94 |

O recorte por página vem do relatório local, que reúne cada fonte por caminho canônico. Valores da janela anterior estão no mesmo arquivo. [Relatório de páginas](baseline/editorial-pages.json)

Nos navegadores EN, as visualizações atuais foram 87 na inicial, 15 em `/selic-acumulada/`, 10 em `/selic/`, 9 em `/cdi/` e 3 em `/ipca/`. Em país/página, nos EUA foram 52 na inicial, 7 em Selic, 6 em CDI e 1 em IPCA. Agrupamos as variantes com e sem barra da Selic nessas contagens. O GSC retornou para os EUA 40 impressões de `/cdi/`, 24 de `/selic/` e 1 de `/ipca/` na janela atual, todas sem cliques nesse cruzamento. No México, `/cdi/` teve 3 impressões, e na Espanha, 1. O cruzamento por página fica esparso e usa agregação diferente do total nacional. Esses dados orientam a ordem do piloto e dão pouca base para classificar países ou extrapolar demanda. [GA4](baseline/ga4.json) · [GSC](baseline/gsc.json)

Em 02/12, as seis páginas do piloto e os três guias abaixo responderam HTTP 200 e constavam no sitemap público. As seis páginas têm impressões no período, que documentam exibições passadas na busca. O estado atual de indexação de cada URL permanece sem verificação pelo URL Inspection. [Sitemap público](https://indicadoreseconomicoshoje.com.br/sitemap-0.xml) · [URL Inspection API](https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect)

## Consultas e seleção de guias

Entre as consultas retornadas pelo GSC nos recortes por termo e país/termo, os exemplos relacionados ao piloto nos EUA e na Espanha vieram em português. Nos EUA, `selic atual outubro 2026` teve 10 impressões, `cdi outubro 2026` teve 6 e `ipca 12 meses outubro 2026` teve 1. Na Espanha, `cdi outubro` teve 1. Todas ficaram sem cliques. Encontramos `savings rates` na janela atual, com uma impressão no Brasil e nenhum clique, um termo genérico sem vínculo demonstrado com o piloto. Na amostra revisada, não identificamos consultas claras em EN ou ES sobre os temas do piloto. O recorte por palavras e mercados, os limites da API e consultas anonimizadas impedem inferir que essas buscas não ocorreram. [Recortes de consultas do GSC](baseline/gsc.json)

| Guia PT selecionado (`articleId`) | Pergunta atendida e evidência |
|---|---|
| `como-conferir-o-cdi-de-uma-aplicacao-que-comecou-no-meio-do-mes` | Como usar o CDI do próprio intervalo de uma aplicação. A página de CDI teve a maior exposição entre as do piloto e `cdi outubro 2026` gerou 456 impressões e 4 cliques; `cdi mes outubro 2026` gerou 118 impressões e 2 cliques. |
| `onde-conferir-a-decisao-do-copom-e-a-partir-de-quando-ela-vale` | Onde verificar qual meta vale na data consultada. Em `/selic/`, `selic atual outubro 2026` teve 10 impressões e `selic atual novembro 2026` teve 3, sem cliques. O guia responde ao passo de conferir a data de vigência por trás de “atual”. |
| `como-atualizar-um-valor-antigo-pelo-ipca-na-calculadora-do-ibge` | Como aplicar o acumulado a um intervalo definido. Em `/ipca/`, `tabela ipca` teve 23 impressões e `ipca acumulado 24 meses` teve 3, sem cliques. O guia transforma a busca pela série e pelo período em um procedimento verificável no IBGE. |

Os três guias do acervo são de 01/12, após a janela. A escolha usa as perguntas observadas nas páginas dos indicadores como evidência indireta. Ainda não há desempenho dos guias na linha de base. [Relatório de consultas por indicador](baseline/editorial-queries.json)

O conjunto sustenta um teste pequeno em inglês, com espanhol em etapa posterior. O piloto público continua condicionado à revisão humana das traduções e à conferência das séries, períodos de referência, fontes e gráficos. Antes de usar acumulados mensais de CDI e Selic no material localizado, confirme o fechamento das competências e a distinção entre mês parcial e fechado.
