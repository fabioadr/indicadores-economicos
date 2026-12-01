---
name: write-indicator-news
description: Apura e escreve uma notícia sobre a divulgação ou revisão de um indicador econômico do catálogo.
metadata:
  routing-file: .agents/routing.toml
model: opus
effort: high
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

Receba a pauta e consulte o registro da série e as observações relevantes. Confirme produtor, divulgação primária, competência, unidade, data da divulgação e se o período está fechado. O SGS pode ser o distribuidor de uma série do IBGE ou da FGV. Para salário mínimo, apure a vigência no ato oficial. Para dados ainda parciais, aguarde o fechamento ou identifique precisamente o recorte. Registre divergências que alterem a manchete e aguarde a fonte para resolvê-las.

Abra com o fato novo, a comparação adequada e a relevância. Em seguida, mostre a trajetória, informe a fonte do contexto e ligue à série local. Taxas de variação, pontos percentuais, níveis em reais e pontos de índice exigem cálculos diferentes. Desaceleração com taxa positiva ainda significa alta. Confira mudanças de base e unidade. Atribua causas somente quando houver evidência explícita. Numa retrospectiva, deixe claro quando o fato ocorreu.

Entregue título factual, resumo, texto, fontes primárias com links, indicador principal, competência e autoria responsável. Compare todos os números citados com o recorte usado. Identifique e date correções relevantes. Para atualizar uma notícia existente, preserve a primeira publicação.

Quando a pauta incluir publicação, depois de confirmar a URL pública, encaminhe ao responsável pelo
Search Console usando [gsc-publication](../gsc-publication/SKILL.md). Passe a URL canônica da peça
e agrupe as URLs do mesmo deploy em um envio.

Antes de publicar, siga [o padrão de SEO dos artigos](../../../docs/editorial/seo-artigos.md).
Escolha o nome do arquivo como slug descritivo, curto, em minúsculas e com hífens. Para
notícias recorrentes, inclua a competência para distinguir as divulgações. Preserve o slug
em revisões de título. Use o frontmatter com strings entre aspas duplas no formato JSON,
preencha a publicação real e a descrição que resume o texto. Gere a imagem social com
`MPLCONFIGDIR=/tmp/editorial-matplotlib .venv/bin/python scripts/build_article_images.py`.
Após o build, execute `.venv/bin/python scripts/validate_article_seo.py`.

Ao criar ou atualizar artigos, mantenha Open Graph, Twitter Cards e o JSON-LD de
Article/NewsArticle, BreadcrumbList, Organization e WebSite. Confira a coerência entre
título, descrição, canonical, autoria, datas visíveis e imagem social.
