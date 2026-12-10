# Conteúdo editorial localizado

Cada tradução fica em um arquivo JSON versionado dentro de `site/src/content/localized/en/`
ou `site/src/content/localized/es/`. Escolha um nome de arquivo legível. O tipo de conteúdo
e o campo de identidade determinam a associação com a página em português.

## Campos comuns

| Campo | Regra |
|---|---|
| `locale` | `en` ou `es`, igual ao diretório do arquivo. |
| `path` | Caminho localizado explícito, com prefixo do idioma e barra final. A página inicial usa `/en/` ou `/es/`. |
| `originalPath` | Caminho canônico explícito da página em português, com barra final e sem prefixo de idioma. |
| `meta.title` e `meta.description` | Título e descrição localizados para os metadados da página. |
| `review` | `{ "status": "draft" }` durante a edição. Depois da revisão editorial, use `{ "status": "reviewed", "by": "Nome do revisor", "date": "AAAA-MM-DD" }`. |

Os caminhos são internos e não aceitam domínio, parâmetros, fragmentos ou segmentos codificados.
Os slugs são escolhas editoriais. O caminho original é conferido com a identidade declarada.

## Identidade e texto por tipo

| `kind` | Identidade | Campos localizados |
|---|---|---|
| `page` | `page` com `home` (`/`), `about` (`/sobre/`), `contact` (`/contato/`) ou `privacy` (`/politica-de-privacidade/`). | `title` para o título visível e `body` para o texto da página. |
| `category` | `category` com a chave do catálogo, como `correcao_monetaria`. | `label` e `description`. |
| `indicator` | `code` com o código estável no catálogo, como `IPCA`. | `name`, `shortDescription`, `longDescription` e `sourceName`. |
| `article` | `articleId` com o ID do original na coleção `articles` do Astro. É o segmento final da URL portuguesa em `/artigos/`. | `title` e `body`. |

Escreva `body` e `longDescription` em Markdown. Use `\n` para quebras de linha no JSON.
O catálogo e as séries gerados a partir do SQLite fornecem valores, unidades, datas de referência
e URL da fonte. Artigos reutilizam a associação com o indicador, o tipo e a edição do original.

## Revisão e build

O build valida o schema, o idioma, os caminhos, os originais e a unicidade de cada tradução.
Rascunhos também precisam cumprir o schema e apontar para um original existente. Ao editar
um texto depois da revisão, volte o status para `draft` até a nova revisão editorial.

`loadReviewedLocalizedContent` devolve apenas os candidatos revisados. A habilitação de
cada rota e o registro da equivalência acontecem no lote editorial correspondente depois
de validar a página renderizada.

Rode `node site/tests/localized-content.test.mjs` para testar os contratos e a validação no build.

## Habilitação controlada

O manifesto `site/src/lib/localized-publication.ts` exporta `publishedPageTranslations`.
Cada grupo contém o caminho `pt-BR` original e os caminhos explícitos `en` e/ou `es`
das traduções que serão habilitadas. O manifesto começa vazio; não o preencha antes
da revisão humana e dos critérios do piloto em `PLANO.md`.

A rota estática `src/pages/[locale]/[...path].astro` carrega os candidatos revisados e
seleciona somente os caminhos do manifesto com `selectPublishedLocalizedContent`.
Habilitar uma tradução ausente, em rascunho ou associada a outro original faz o build falhar.
O mesmo manifesto produz os alternates nas versões portuguesas e traduzidas.

Os templates de `LocalizedPage.astro` usam o dado numérico compartilhado e o texto localizado.
Cards e links editoriais relacionados usam somente traduções do mesmo idioma já habilitadas.
Gráficos em português não são reutilizados como tradução.

Antes de habilitar um lote, rode `node site/tests/localized-publication.test.mjs` e
`node site/tests/localized-routes.test.mjs`, além do release-check. Esses testes usam
conteúdo sintético e manifesto habilitado em diretório temporário. A publicação continua
exigindo conteúdo real revisado, baseline e glossário; o teste não substitui a revisão.

## Paridade do site em inglês

O índice de artigos, o calendário, a página inicial e as comparações usam componentes
compartilhados com o português. As comparações detalhadas usam `kind: "comparison"` e a
chave `group` do catálogo, com título e descrição traduzidos. As páginas de índice
`articles`, `calendar` e `comparisons` usam `kind: "page"`.

Execute `.venv/bin/python scripts/preview_i18n_pilot.py --require-parity` para montar uma
prévia local dos rascunhos e conferir se cada rota canônica portuguesa tem equivalente em
inglês. O relatório lista rotas ausentes, links em português no conteúdo, imagens, idiomas
e metadados. A prévia gera imagens sociais em diretório temporário. Para o lote público,
gere também as imagens com `.venv/bin/python scripts/build_article_images.py --locale en`.

A habilitação depende da revisão humana descrita em `REVISAO-PILOTO-EN.md`. Quando aprovada,
registre a pessoa e a data nos arquivos correspondentes e publique as equivalências juntas.
