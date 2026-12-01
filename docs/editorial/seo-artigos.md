# SEO dos artigos

## URL e identidade da matéria

O nome do arquivo em `site/src/content/artigos/` define a URL pública. Escolha um slug
descritivo em minúsculas, com hífens e sem acentos. Resuma o assunto e inclua o mês e o
ano da competência nas coberturas recorrentes. Por exemplo,
`ipca-outubro-2026-alimentos-transportes.md` identifica a divulgação e seu recorte.
Uma revisão de manchete preserva a URL publicada.

Quando uma mudança de URL for necessária, acrescente o mapeamento permanente em
`site/vercel.json`, apontando diretamente para a URL final. Confira os links internos,
o canonical, as imagens e o sitemap. Preserve a primeira publicação da matéria.
Mantenha o redirecionamento por pelo menos um ano, preferencialmente enquanto a URL
antiga puder receber acesso. Ao comparar o desempenho no GA4 e no GSC durante a
migração, consulte os caminhos antigo e novo com `--path` no relatório editorial.
Use o mapeamento de `site/vercel.json` para identificar as duas URLs da mesma peça. Depois do deploy, verifique o HTTP de redirecionamento
e o destino e encaminhe as URLs novas para a skill gsc-publication.

## Dados e prévias sociais

Use frontmatter com valores escalares entre aspas duplas no formato JSON, como os textos
existentes. O campo `published` é obrigatório e representa a publicação real.
Preencha `modified` quando houver revisão substancial e mostre a mesma data ao leitor.
A descrição deve resumir o artigo e corresponder à resposta que o título promete.

O layout publica canonical, Open Graph e Twitter Card. A página da matéria informa
autor responsável, editor, seção, idioma, datas, imagem e URL no JSON-LD de Article ou
NewsArticle. BreadcrumbList acompanha o caminho visível. Organization e WebSite têm
identificadores estáveis. A autoria institucional corresponde à assinatura visível.

As imagens sociais são cartões editoriais com o título da matéria. Gere os PNGs
de 1200 × 630 depois de criar ou alterar um título e inclua os arquivos no commit.

```bash
MPLCONFIGDIR=/tmp/editorial-matplotlib .venv/bin/python scripts/build_article_images.py
```

A geração usa Pillow e as fontes distribuídas com o matplotlib, já presentes no
ambiente do pipeline. O build estático do site exige que o PNG do artigo exista.
O verificador deve ser executado depois de `cd site && pnpm build`, a partir da raiz.

```bash
.venv/bin/python scripts/validate_article_seo.py
```

O aceite do sitemap registra a descoberta das URLs. A indexação e a apresentação dos
resultados são decididas pelos buscadores.

[URLs legíveis](https://developers.google.com/search/docs/crawling-indexing/url-structure) ·
[Article e NewsArticle](https://developers.google.com/search/docs/appearance/structured-data/article) ·
[BreadcrumbList](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb) ·
[Migração de URLs](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) ·
[Open Graph](https://ogp.me/)
