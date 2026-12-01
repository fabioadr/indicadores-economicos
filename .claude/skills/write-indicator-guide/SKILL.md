---
name: write-indicator-guide
description: Escreve um guia de serviço ou explicativo atemporal que responde a uma dúvida concreta sobre um indicador.
metadata:
  routing-file: .agents/routing.toml
model: sonnet
effort: medium
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

Receba a pergunta aprovada, o indicador e o resumo de evidência. Escreva a resposta curta primeiro. Escolha a demonstração que resolve a dúvida: orçamento fictício para pesos de inflação, conta reproduzível para taxas acumuladas ou balanço simplificado para diferenciar saldo de concessão. Identifique valores ilustrativos e mostre a unidade, o intervalo e as premissas. Use a metodologia do produtor para verificar a explicação.

Confronte a proposta com a página do indicador, as comparações e os outros guias. Diferencie os exemplos e o aprendizado de cada texto, sobretudo quando duas séries compartilham metodologia. Linke para o dado corrente quando o leitor precisar consultá-lo. Indique quem o exemplo representa e onde ele deixa de valer. Regras vigentes de contratos, benefícios ou remuneração exigem fonte primária e data de referência.

Entregue título em linguagem de leitor, resposta, demonstração, links para metodologia e série, responsável editorial e gatilho de revisão (por exemplo, mudança de fórmula ou cobertura). Confira o cálculo e leia o texto sem a cotação mais recente para verificar sua utilidade ao longo do tempo.

Quando a pauta incluir publicação, depois de confirmar a URL pública, encaminhe ao responsável pelo
Search Console usando [gsc-publication](../gsc-publication/SKILL.md). Passe a URL canônica da peça
e agrupe as URLs do mesmo deploy em um envio.
