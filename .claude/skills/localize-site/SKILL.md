---
name: localize-site
description: Implementa ou revisa localização do site, equivalências de páginas e SEO multilíngue. Use para ampliar a infraestrutura i18n ou preparar um lote traduzido; apuração editorial segue as skills de notícias e guias.
metadata:
  routing-file: .agents/routing.toml
model: sonnet
effort: medium
---

<!-- Gerado por scripts/sync_claude.py a partir de .agents/. -->

# Localização do site

Leia `docs/i18n/PLANO.md` e identifique o lote solicitado. Fundação técnica pode avançar
sem publicar traduções; o piloto público depende do baseline e da revisão editorial previstos no plano.

- Preserve URLs portuguesas, valores compartilhados e o site estático. Não altere tracking.
- Para preparar ou revisar o piloto, use `docs/i18n/BASELINE.md`, `GLOSSARIO-EN.md` e
  `REVISAO-PILOTO-EN.md`. Baseline usa GA4/GSC e registra janela, filtros e limitações;
  siga as skills analíticas para atualizar, sem reimplementar consultas existentes.
- Rode `.venv/bin/python scripts/i18n_series_audit.py` para conferir as três séries do
  piloto no SQLite em leitura e nos JSONs. Igualdade local não prova fechamento oficial;
  timestamps anteriores ao fechamento exigem verificação, sem afirmar erro pelo timestamp.
  Não habilite o piloto com pendências de qualidade ou revisão humana.
- Use `site/src/lib/i18n.ts` para locale, caminhos e equivalências; dicionários ficam em
  `site/src/lib/`. Registre somente páginas completas, revisadas e realmente geradas.
- Links sem equivalente podem apontar para a página portuguesa real, identificada por
  `hreflang`. Nunca sintetize uma URL traduzida a partir do slug português.
- Para conteúdo editorial versionado, leia `docs/i18n/CONTEUDO.md`. Arquivos EN/ES ficam
  em `site/src/content/localized/<locale>/`; o loader valida referências e revisão no build.
  Rascunhos não são candidatos revisados; revisão não habilita publicação nem cria rotas.
  O manifesto `site/src/lib/localized-publication.ts` habilita grupos com original PT e caminhos
  EN/ES. Ele alimenta rotas e alternates conjuntamente; mantenha-o vazio antes do piloto.
  `selectPublishedLocalizedContent` exige candidato revisado para cada caminho habilitado.
- Localize conteúdo visível, navegação, acessibilidade, datas, unidades, gráficos e metadados.
  Não publique texto português sob URL inglesa/espanhola como fallback.
- Cada página traduzida mantém canonical próprio. Alternates recíprocos incluem a própria
  página; `x-default` só aponta para o equivalente português registrado.

Validação determinística: `node site/tests/i18n.test.mjs`,
`node site/tests/localized-content.test.mjs`,
`node site/tests/localized-publication.test.mjs`, `node site/tests/localized-routes.test.mjs`,
`pnpm astro check` e `pnpm build`
(dentro de `site/`), `.venv/bin/python scripts/validate_i18n.py` e os testes do validador.
O validador verifica o build local, sem rede, incluindo 404 não indexável e fora do sitemap. O smoke de componentes é
`node site/tests/i18n-components.test.mjs`: gera fixtures PT/EN/ES em diretório temporário,
com dependências locais, sem criar rotas públicas ou instalar pacotes. O teste `localized-routes` gera um site temporário
com os quatro templates habilitados e verifica alternates, JSON-LD, sitemap e os bloqueios
quando a revisão está ausente; fixtures editoriais permanecem somente nos testes. Use-o ao alterar
componentes localizados; o pré-commit também o executa. Nomes e descrições de indicadores
em EN/ES são explícitos; gráficos só recebem asset localizado declarado, sem reutilizar PNG PT. Antes de commit/push, siga `release-check`;
respeite a autorização vigente do usuário. Após publicar traduções, use `gsc-publication`
quando houver autorização e acompanhe as rotas por idioma conforme o plano.

Ao delegar, separe interface, validação e conteúdo por arquivos. Use a classe de modelo
em `.agents/routing.toml`; execução de checks pode usar fast/low. Reporte apenas lote,
checks, limitações relevantes e próximo passo. Mantenha o status do plano atualizado.
