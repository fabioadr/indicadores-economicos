---
title: "Como passar da taxa DI anual para o fator de um dia útil"
description: "Uma taxa DI cotada ao ano usa a convenção de 252 dias úteis. Para obter o fator equivalente de um dia, some um à taxa escrita em decimal e eleve o…"
indicator: "CDI"
kind: "guia"
edition: "2025-10"
published: "2026-12-01"
---

Uma taxa DI cotada ao ano usa a convenção de 252 dias úteis. Para obter o fator equivalente de um dia, some um à taxa escrita em decimal e eleve o resultado a 1/252. Para chegar ao juro diário, subtraia um do fator.

Com uma taxa anual hipotética de 10%, a conta é 1,10 elevado a 1/252. O resultado é aproximadamente 1,0003783, ou 0,03783% no dia. Em R$ 1.000, o ganho bruto inicial fica perto de R$ 0,38. Conserve mais casas decimais no cálculo e arredonde ao mostrar o resultado.

Se a cotação anual variar amanhã, refaça a conversão para o novo dia. O acumulado de vários dias vem da multiplicação dos respectivos fatores. Usar sempre o primeiro fator representa uma simulação de taxa constante. O histórico fornece as cotações necessárias para reconstruir um intervalo real.

[Metodologia da taxa DI na B3](https://www.b3.com.br/pt_br/market-data-e-indices/indices/indices-de-segmentos-e-setoriais/di/) · [Série histórica no site](/cdi/)
