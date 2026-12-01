---
name: gsc-publication
description: Avisa o Google Search Console de artigos publicados, com o sitemap público da propriedade do Indicadores Econômicos Hoje.
metadata:
  routing-file: .agents/routing.toml
model: haiku
effort: low
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

# Avisar o Search Console após publicar

Receba do responsável pela publicação os caminhos canônicos do deploy. Confirme que as páginas
abrem em produção. Passe todos os caminhos da publicação ao script, que confere a presença
no sitemap público antes de enviá-lo ao Search Console. Use um envio por deploy.

```bash
.venv/bin/python scripts/gsc_submit_sitemap.py --article /artigos/inpc-outubro-2026-desacelera/
```

Repita `--article` para publicar em lote. Registre o status HTTP, a data e as URLs do lote
no fechamento editorial. Um envio aceito informa ao Google onde descobrir as URLs.
Para uma pauta prioritária, o responsável pode usar Solicitar indexação na Inspeção de URL
da interface do Search Console. Se houver erro de autenticação, informe a pendência ao
responsável pela propriedade. O procedimento usa a credencial Innevo existente.

[Procedimento e documentação do Google](../../../docs/gsc/SETUP.md#envio-do-sitemap-editorial)

Para alterações de URL, confira o [procedimento de migração](../../../docs/editorial/seo-artigos.md).
Verifique o redirecionamento permanente em produção e envie ao GSC o sitemap com as URLs
canônicas novas, depois que a versão pública estiver disponível.

Ao criar ou atualizar artigos, mantenha Open Graph, Twitter Cards e o JSON-LD de
Article/NewsArticle, BreadcrumbList, Organization e WebSite. Confira a coerência entre
título, descrição, canonical, autoria, datas visíveis e imagem social. Após o build,
rode `.venv/bin/python scripts/validate_article_seo.py` antes de publicar.
