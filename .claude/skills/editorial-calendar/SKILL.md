---
name: editorial-calendar
description: Organiza e atualiza o calendário de notícias e guias a partir das pautas selecionadas e das divulgações oficiais.
metadata:
  routing-file: .agents/routing.toml
model: sonnet
effort: medium
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

Use a matriz da curadoria, o calendário vigente e site/data/calendar.json. Confira o campo next_release.source e o calendário do produtor. Uma estimativa reserva espaço provisório. Registre a competência, a previsão de divulgação, a condição de liberação e o dia editorial separadamente. Se houver adiamento, mova a mesma pauta e preserve sua identidade. Para séries diárias ou valores repetidos, aplique o critério editorial de fechamento ou mudança de vigência.

Na triagem semanal, associe cada pauta a um responsável, prazo, estado e próxima revisão. Distribua os guias junto das perguntas relacionadas às divulgações. Confirme disponibilidade de fonte e espaço para conferência antes de comprometer uma notícia. Use a chave indicador principal + fato/competência para notícia e a pergunta central para guia. Reconcile itens já programados ou publicados quando repetir o procedimento.

Entregue agenda ordenada por data e liste separadamente pendências dependentes de divulgação. No arquivo inicial, distribua os cinco guias de cada indicador por edições entre o marco documentado ou convencionado e a edição atual. Identifique a edição para o leitor. Preencha a data de primeira publicação a partir da disponibilidade pública real e a de atualização quando houver revisão substancial. A revisão mensal de estratégia usa os resultados medidos desde a publicação real.

Quando a pauta incluir publicação, depois de confirmar a URL pública, encaminhe ao responsável pelo
Search Console usando [gsc-publication](../gsc-publication/SKILL.md). Passe a URL canônica da peça
e agrupe as URLs do mesmo deploy em um envio.

Para alterações de URL, confira o [procedimento de migração](../../../docs/editorial/seo-artigos.md).
Verifique o redirecionamento permanente em produção e envie ao GSC o sitemap com as URLs
canônicas novas, depois que a versão pública estiver disponível.

Ao criar ou atualizar artigos, mantenha Open Graph, Twitter Cards e o JSON-LD de
Article/NewsArticle, BreadcrumbList, Organization e WebSite. Confira a coerência entre
título, descrição, canonical, autoria, datas visíveis e imagem social. Após o build,
rode `.venv/bin/python scripts/validate_article_seo.py` antes de publicar.
