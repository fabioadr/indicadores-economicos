---
title: "Como acumular a Selic de vários meses em uma planilha"
description: "Transforme cada percentual mensal em um fator, multiplique os fatores e subtraia um do produto. Se os resultados fictícios forem 0,8%, 0,9% e 1%, os…"
indicator: "SELICAC"
kind: "guia"
edition: "2025-06"
published: "2026-12-01"
---

Transforme cada percentual mensal em um fator, multiplique os fatores e subtraia um do produto. Se os resultados fictícios forem 0,8%, 0,9% e 1%, os fatores serão 1,008, 1,009 e 1,010. Juntos, eles formam 1,02724272, um acumulado de cerca de 2,724%.

Uma planilha pode começar com o saldo 100 na primeira linha. Nas linhas seguintes, multiplique o saldo anterior por um mais a taxa do mês. Depois de três linhas, o saldo será aproximadamente 102,724. O valor acima de 100 exprime a variação percentual do período.

Confira como a planilha lê os dados. Uma célula armazenada como 0,8% já contém 0,008. Uma célula com o número 0,8 extraído de uma tabela em porcentagem deve ser dividida por 100 no cálculo. Mantenha a precisão intermediária e arredonde apenas quando apresentar o resultado.

[Metadados da Selic acumulada no Banco Central](https://dadosabertos.bcb.gov.br/dataset/4390-taxa-de-juros---selic-acumulada-no-mes) · [Série histórica no site](/selic-acumulada/)
