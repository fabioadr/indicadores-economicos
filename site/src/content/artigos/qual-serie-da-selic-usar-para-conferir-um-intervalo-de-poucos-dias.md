---
title: "Qual série da Selic usar para conferir um intervalo de poucos dias?"
description: "O acumulado mensal atende a períodos que coincidem com meses inteiros. Para um intervalo que começa ou termina dentro do mês, use os fatores diários da…"
indicator: "SELICAC"
kind: "guia"
edition: "2026-12"
published: "2026-12-01"
---

O acumulado mensal atende a períodos que coincidem com meses inteiros. Para um intervalo que começa ou termina dentro do mês, use os fatores diários da Selic correspondentes aos dias elegíveis. O Banco Central também oferece uma calculadora de correção de valores por índice e por datas.

Em um exemplo com três dias úteis a 0,04% cada, o produto 1,0004 × 1,0004 × 1,0004 resulta em aproximadamente 1,00120048. Aplicado a R$ 2.000, ele acrescentaria cerca de R$ 2,40. A simulação pressupõe que os três fatores integram o período e ignora despesas.

Dividir uma taxa mensal pela quantidade de dias corridos espalharia os juros por sábados, domingos e outros dias sem fator correspondente. Para reproduzir um cálculo real, confira quais datas o contrato inclui e qual série usa. Registre os fatores ou a simulação adotada para poder revisar a conta.

[Orientações do BC sobre a correção de valores](https://www.bcb.gov.br/meubc/faqs/p/qual-o-objetivo-do-calculo-de-correcao-de-valores) · [Metadados da Selic acumulada no Banco Central](https://dadosabertos.bcb.gov.br/dataset/4390-taxa-de-juros---selic-acumulada-no-mes) · [Série histórica no site](/selic-acumulada/)
