# Calendário editorial

## Edições do acervo inicial

O [sitemap público](https://indicadoreseconomicoshoje.com.br/sitemap-0.xml) consultado em 30/11/2026 listava URLs sem datas. Junho de 2025 é o primeiro mês com impressões no GSC local. A redação adotou esse marco para ordenar retrospectivamente as edições do acervo. A estreia histórica do blog segue sem comprovação.

| Edição | Junho/2025 | Outubro/2025 | Março/2026 | Julho/2026 | Dezembro/2026 |
|---|---|---|---|---|---|
| Guias previstos | Um por indicador | Um por indicador | Um por indicador | Um por indicador | Um por indicador |

Os títulos e o indicador principal de cada peça ficam no frontmatter dos textos de `site/src/content/artigos/`. O arquivo público agrupa por indicador e mostra a edição ao lado de cada título. As 16 matérias jornalísticas da abertura entram na edição de dezembro de 2026. A data do acontecimento aparece na matéria. A data de publicação visível corresponde à disponibilização real. Para republicação ou correção, preservar essa data.

## Fechamento após publicação

Após verificar as URLs no site público, a redação passa os caminhos canônicos da publicação
ao responsável pelo Search Console. O responsável confirma sua presença no sitemap e registra
um envio por deploy com o status retornado. [Runbook de publicação no GSC](../../.agents/skills/gsc-publication/SKILL.md)

Em 01/12/2026, após renovação do OAuth, o Search Console aceitou o envio de
`https://indicadoreseconomicoshoje.com.br/sitemap-index.xml` com HTTP 204.
O sitemap público contém os 96 artigos do acervo inicial. A conferência prévia do comando
validou as URLs `/artigos/inpc-outubro-2026-desacelera/` e
`/artigos/por-que-a-compra-do-mes-pode-subir-mais-que-o-ipca/`.
O envio anterior tinha retornado HTTP 403 por escopo insuficiente.

## Mesa de dezembro de 2026

Responsáveis pelas etapas: análise de audiência para a triagem, editor de pauta para a seleção, redator da modalidade para o texto e editor de fechamento para a conferência da fonte. As datas são de Brasília. Cada pauta de divulgação passa de reservada a apurada quando o produtor publica o resultado.

| Data editorial | Pauta e entrega | Dependência e estado inicial |
|---|---|---|
| 01/12 | Estreia da seção de artigos e disponibilização do acervo inicial. | Fechamento editorial e validação do site. |
| 07/12 | Triagem semanal de termos novos e recorrentes. Rever a página de IGP-M e a intenção por tabela anual. | Programada. Usar o último período importado e confrontar posição, título e resposta da página. |
| 11/12 | IPCA e INPC de novembro. Preparar duas aberturas com recortes específicos das respectivas populações. | Reserva baseada no calendário oficial do IBGE. Conferir o release, a competência e os pesos antes de fechar. |
| 14/12 | Revisar as dúvidas que chegaram às páginas de inflação na semana da divulgação. | Programada. Atribuir a decisão de manter, melhorar uma página ou encomendar um novo explicativo. |
| 21/12 | Triagem semanal de poupança, crédito e garantias. | Programada. Conferir as divulgações do BCB e a unidade de cada série. Uma estimativa no calendário do pipeline continua provisória. |
| 23/12 | IPCA-15 de dezembro. Separar a janela de coleta da competência do IPCA cheio. | Reserva baseada no calendário oficial do IBGE. Fechar depois da divulgação. |
| 28/12 | Triagem semanal, revisão mensal do acervo e distribuição das pautas de janeiro. | Programada. Separar guias publicados há poucos dias dos que tiveram uma janela completa de exposição. |

Para os demais indicadores, reservar uma pauta após confirmação do calendário do produtor ou de um fato relevante. Na virada do mês, verificar fechamento de CDI e Selic acumulada. No salário mínimo, acompanhar o ato oficial de nova vigência. O registro histórico das datas oficiais de divulgação continua restrito às fontes aceitas pelo pipeline.

[Calendário de divulgação de indicadores conjunturais do IBGE](https://www.ibge.gov.br/calendario/conjunturais) · [Linha editorial e critérios por série](linha-editorial.md)
