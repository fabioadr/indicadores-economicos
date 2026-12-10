# Plano de internacionalização

**Status:** templates e habilitação controlada implementados; piloto editorial ainda desativado
**Decisão inicial:** português continua no caminho atual; inglês é o primeiro idioma adicional; espanhol vem depois.  
**Revisão dos dados:** 2026-12-01

## Objetivo

Permitir que pessoas fora do Brasil encontrem e usem dados socioeconômicos brasileiros em inglês e espanhol. O site continuará estático, com indicadores e valores como fonte única; interfaces, metadados e conteúdo editorial serão localizados por idioma. A expansão será gradual, com apuração e revisão humana.

## Evidências e decisão de idioma

A análise de GA4 cobriu 2026-09-01 a 2026-11-28, com filtro para os hosts públicos do site. Foram registradas 313 sessões com idioma do navegador em inglês e 1 em espanhol. Por país, os Estados Unidos tiveram 172 sessões; China, 57; Singapura, 28. Nas sessões dos EUA, 7 vieram da busca orgânica. O GSC registrou, no mesmo período, 2.182 impressões e 4 cliques dos EUA, além de 100 impressões e 1 clique do Reino Unido. Argentina e México tiveram impressões, sem cliques no recorte consultado.

Os sinais favorecem um piloto em inglês: idioma do navegador e tráfego dos EUA/UK são compatíveis com demanda em inglês, enquanto o GSC confirma impressões ainda sem muitos cliques. Não provam nacionalidade, idioma preferido ou demanda por país. Geolocalização e idioma do navegador são aproximações; tráfego automatizado, baixo volume e limites do GSC podem afetar os totais. O sinal de espanhol permanece insuficiente para priorizá-lo antes do inglês, mas justifica mantê-lo como segunda etapa, especialmente pelo público latino-americano potencial.

As páginas de indicadores mais visitadas por usuários dos EUA foram `/selic/`, `/cdi/` e `/ipca/`. Elas, junto de uma página inicial e uma categoria, formam uma base adequada para um piloto pequeno. Antes de ampliar a cobertura, atualizar a extração com janela recente comparável e conferir a cobertura local.

## Decisões de produto e SEO

- Usar subdiretórios: `/en/` para inglês e `/es/` para espanhol; manter todas as URLs existentes em português sem prefixo e sem redirecionamento.
- Não redirecionar visitantes automaticamente por país ou `Accept-Language`. Oferecer seletor explícito e links entre equivalentes quando houver tradução.
- Cada versão terá canonical autorreferente, `lang` correto, metadados Open Graph/Twitter, JSON-LD localizado e `hreflang` recíproco somente entre traduções reais. Usar `x-default` apontando para o equivalente português quando fizer sentido.
- Gerar sitemap com URLs canônicas por idioma; não indexar páginas de idioma sem tradução completa. Preservar o site estático e evitar fallback que exiba conteúdo português sob URL inglesa ou espanhola.
- Tradução será localizada editorialmente, não tradução automática publicada sem revisão. Unidades, nomes oficiais brasileiros e conceitos sem equivalente direto terão explicação consistente e glossário.
- Valores econômicos continuam compartilhados entre idiomas. Rótulos, separadores, datas, descrições, legendas de gráficos e fontes serão localizados e validados contra a mesma série.
- Não traduzir URLs portuguesas existentes nem alterar seus canonicals. Slugs novos serão escolhidos por idioma e intenção de busca.

Google recomenda anotar versões localizadas com `hreflang`, referências recíprocas e URLs acessíveis; o canonical de cada página deve apontar para a versão preferida no mesmo idioma. Astro oferece roteamento i18n estático e permite prefixar apenas idiomas adicionais. Consulte [Google: versões localizadas](https://developers.google.com/search/docs/specialty/international/localized-versions), [Google: sites multilíngues](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) e [Astro: roteamento i18n](https://docs.astro.build/en/guides/internationalization/).

## Etapas de implementação

### Etapa 0 — Preparação e baseline

1. Atualizar GA4 e GSC para janela comum recente, registrar cobertura e filtros e guardar linha de base por país, idioma, página, consultas, cliques, impressões, CTR e posição.
2. Confirmar páginas prioritárias, estado de indexação e consultas em inglês/espanhol.
3. Confirmar catálogo, datas, fontes e qualidade das séries que serão expostas no piloto.
4. Aprovar glossário inicial e revisão humana para termos brasileiros como IPCA, Selic, CDI, inflação, taxa básica e rendimento.

**Saída:** baseline reproduzível, URLs do piloto e glossário com responsáveis editoriais.

### Etapa 1 — Fundação técnica sem publicar traduções

1. Especificar a representação de traduções de páginas institucionais, categorias, indicadores e artigos. Preferir arquivos versionados por locale, mantendo SQLite como fonte dos dados numéricos e evitando migration apenas para texto traduzido.
2. Implementar rotas estáticas `pt-BR` (default sem prefixo), `en` e `es`, helpers de URL, dicionários de interface e formatadores `Intl` por locale.
3. Tornar `BaseLayout` locale-aware para `html lang`, canonical, hreflang, Open Graph, Twitter Cards e JSON-LD. Incluir seletor de idioma e caminhos seguros.
4. Localizar navegação, rodapé, acessibilidade, páginas de erro, categorias, calendários, títulos de gráfico e textos de interface.
5. Adaptar sitemap e validação automática para só emitir URLs e alternates de páginas localizadas existentes.

**Saída:** infraestrutura validada sem duplicar ou modificar páginas portuguesas.

### Etapa 2 — Piloto editorial em inglês

Publicar em inglês um conjunto curto e coerente: página inicial, categorias de inflação e juros, indicadores IPCA, Selic e CDI, além de três guias atemporais selecionados por dúvidas verificadas no GSC/GA4. Cada página terá tradução revisada, explicação do contexto brasileiro, fonte, unidades e metadados próprios. Notícias só entram quando houver apuração e revisão do período correspondente.

**Saída:** piloto público em `/en/`, sitemap e hreflang corretos, envio do sitemap ao GSC e monitoramento separado das URLs inglesas.

### Etapa 3 — Avaliação do piloto

Após 30 e 90 dias, comparar indexação, impressões, consultas, CTR, cliques e sessões engajadas das páginas inglesas. Separar país, idioma do navegador e canal; considerar sazonalidade e evitar atribuir causalidade a pequenas variações. Corrigir traduções, navegação e títulos a partir das consultas reais. Expandir inglês quando qualidade e indexação estiverem adequadas.

**Saída:** decisão registrada: expandir inglês, revisar o piloto ou interromper a expansão.

### Etapa 4 — Piloto em espanhol

Localizar a base validada para `/es/` e priorizar conteúdos com demanda observada em países hispanófonos, validando termos e convenções com revisão nativa. Repetir os critérios de indexação e medição usados em inglês.

**Saída:** decisão baseada em dados sobre a expansão para o catálogo espanhol.

### Etapa 5 — Expansão e operação contínua

Expandir indicadores, páginas institucionais, guias e notícias por prioridade de demanda e capacidade de revisão. Atualizar o fluxo `add-indicator`, as skills editoriais e as validações para incluir idiomas suportados, glossário, revisão, canonical/hreflang e aviso ao GSC após a publicação. Manter relatório recorrente de cobertura e desempenho por locale.

**Saída:** política sustentável de publicação multilíngue e fila editorial priorizada por evidência, não tradução em massa.

## Critérios do piloto

- URLs traduzidas são estáticas e têm conteúdo editorialmente revisado.
- Cada página inclui `lang`, canonical próprio, alternates recíprocos, metadados sociais e JSON-LD coerentes com o texto visível.
- Sitemap lista apenas páginas localizadas e canônicas; páginas sem tradução não recebem alternate fictício.
- Valores, datas, separadores, unidades, gráficos e fontes coincidem com os dados em português.
- Navegação funciona sem JavaScript e preserva o idioma equivalente quando houver tradução.
- GA4 e GSC permitem segmentar rotas por locale contra o baseline.
- Após publicar o lote, a skill de publicação informa URLs/sitemap ao GSC.

## Fora do escopo do piloto

- Alterar caminhos, idioma padrão ou conteúdo das páginas portuguesas.
- Criar domínios por país, SSR, detecção/redirecionamento automático de idioma.
- Traduzir o catálogo inteiro de uma vez ou publicar tradução automática sem revisão.
- Fazer previsões ou afirmações econômicas sem sustentação em dados e fontes identificadas.

## Implementação — primeiro lote (2026-12-01)

- Configuração Astro com `pt-BR` sem prefixo, `en` e `es`, sem fallback ou redirecionamento.
- Helpers de caminhos internos, registro explícito de equivalências e seletor sem JavaScript.
- Layout com idioma, Open Graph e idioma do WebSite no JSON-LD derivados do caminho;
  canonical continua autorreferente. Alternates e seletor só aparecem para equivalências registradas.
- Formatadores recebem locale opcional, preservando a saída portuguesa existente.
- Registro `site/src/lib/i18n.ts` começa vazio: nenhuma tradução ou URL adicional publicada.
- Testes: `cd site && node tests/i18n.test.mjs`.

Representação adotada: textos editoriais traduzidos ficarão em arquivos versionados por
locale; indicadores usarão o código da série como identidade, categorias sua chave estável,
e artigos/páginas uma identidade comum entre versões. Slugs serão explícitos por locale.
O registro de equivalências deve conter apenas páginas revisadas que o build realmente gera.
SQLite continua responsável pelos valores compartilhados, sem duplicação por idioma.

Próximos lotes: baseline e glossário da etapa 0; schemas dos conteúdos traduzidos,
dicionários completos, navegação, rodapé, acessibilidade, categorias, calendário e gráficos;
validação entre registro, arquivos gerados e sitemap antes de habilitar o piloto.
A etapa 1 ainda não está concluída.

## Implementação — segundo lote (2026-12-02)

- Dicionários tipados `messages.ts` para cabeçalho, rodapé, avisos e categorias.
- Componentes de layout recebem locale e preservam links reais em português quando não
  existe equivalente traduzido, com indicação `hreflang` no link.
- Registro validado rejeita idiomas desconhecidos, caminhos inválidos e equivalências ambíguas.
- `scripts/validate_i18n.py` confere HTML, idioma, canonical, alternates recíprocos,
  arquivos efetivamente gerados e cobertura do sitemap, sem rede.
- Pré-commit incorpora testes i18n, build e validador. Foram corrigidos em commit separado
  os apontamentos históricos de lint que impediam o release-check.
- Workflow reutilizável em `.agents/skills/localize-site/SKILL.md`.

Validação: 196 testes do pipeline, 8 fixtures do validador, 4 testes dos helpers,
Ruff sem apontamentos, Astro sem diagnósticos e build com 132 páginas portuguesas.
Nenhuma tradução editorial foi publicada; o registro de traduções permanece vazio.

Ainda pendentes na etapa 1: schemas/arquivos dos conteúdos localizados, páginas de erro,
interface das páginas de categoria e calendário, componentes de indicadores e gráficos.
Baseline, glossário e revisão humana da etapa 0 continuam necessários antes do piloto público.

## Implementação — terceiro lote (2026-12-02)

- Sete componentes de indicadores recebem locale: cards, resumo, tabelas históricas e
  anuais, vigências, destaques salariais e gráficos. Formatação e rótulos usam o mesmo dado.
- Nomes e descrições de indicadores em EN/ES são entradas editoriais explícitas; a ausência
  gera erro no build em vez de exibir automaticamente o texto português.
- Gráficos estrangeiros exigem `localizedChart` explícito; sem ele o componente mostra
  uma mensagem no idioma solicitado, sem reutilizar o PNG português.
- `CategoryOverview` e `ReleaseCalendar` tornam a interface reutilizável por idioma.
  As páginas portuguesas os utilizam e preservam dados, textos, URLs e metadados.
- Badges de categoria, valores e filtros de período recebem locale. Links sem tradução
  mantêm destino português real com `hreflang` correspondente.
- `calendar-messages.ts` contém nomes candidatos em EN/ES para os códigos atuais.
  São preparação técnica, sujeitos à revisão humana/glossário antes do piloto público.
- `node site/tests/i18n-components.test.mjs` gera e valida fixtures PT/EN/ES num build
  temporário sem conteúdo editorial, instalação ou rotas novas no checkout. O smoke está
  integrado ao pré-commit e ao workflow de localização.

Validação: 196 testes do pipeline, 8 do validador, 4 de helpers e smoke dos componentes
nos três idiomas; Ruff, Astro check, build estático e validação de sitemap/alternates.
O registro de traduções permanece vazio e nenhuma rota EN/ES foi publicada.

Próximo lote: schemas/arquivos de conteúdo localizado, páginas de erro e montagem das
páginas a partir do conteúdo revisado. A etapa 1 ainda está em andamento. Baseline,
glossário e revisão humana da etapa 0 continuam condicionando o piloto público.

## Implementação — quarto lote (2026-12-02)

- Contrato editorial JSON para EN/ES em `site/src/content/localized/<locale>/`, cobrindo
  páginas institucionais/inicial, categorias, indicadores e artigos. Campos e operação
  estão documentados em `docs/i18n/CONTEUDO.md`.
- O loader valida schemas, idioma, caminhos, catálogo, IDs reais dos artigos e duplicidades
  durante a sincronização de conteúdo do Astro. Rascunhos inválidos também interrompem o build.
- Revisão editorial exige identificação e data. O retorno de candidatos revisados é separado
  da habilitação de rotas e equivalências; os diretórios continuam sem traduções publicadas.
- Página customizada `404.html` em português e componente de erro reutilizável nos três idiomas.
  O layout não indexável usa `noindex,follow`, sem canonical, alternates ou seletor de idioma.
- Validador cobre o erro real, sua exclusão do sitemap e impede `noindex` em páginas canônicas
  indexáveis. Smoke verifica também o 404 com o layout e sitemap reais num build temporário.

Validação: 196 testes do pipeline, 15 do validador, 4 de helpers, 24 do conteúdo localizado
(incluindo build negativo isolado) e 5 do smoke de componentes. Ruff, Astro check, build e
validação i18n completos. São 132 páginas canônicas em português e o 404 não indexável.

Próximo lote: montar templates de páginas traduzidas e conectar candidatos revisados,
rotas e equivalências sob habilitação explícita, sem antecipar o piloto. Baseline, glossário
e revisão humana da etapa 0 continuam necessários para habilitar conteúdo editorial público.

## Implementação — quinto lote (2026-12-02)

- `LocalizedPage.astro` monta páginas institucionais/inicial, categorias, indicadores e
  artigos com texto revisado, metadados próprios e dados numéricos compartilhados.
- Indicadores incluem Dataset localizado; artigos usam título e corpo traduzidos e herdam
  do original a associação com o indicador, o tipo, a edição e as datas. Cards e listas
  relacionados só exibem traduções habilitadas no mesmo idioma.
- O manifesto `localized-publication.ts` alimenta tanto o registro de equivalências quanto
  as rotas estáticas `[locale]/[...path]`. O seletor exige candidato revisado e associação
  exata ao original. O manifesto continua vazio na produção.
- Testes determinísticos fazem três builds temporários: revisados sem habilitação não
  geram URLs; habilitados geram páginas EN/ES com alternates recíprocos e sitemap; habilitar
  rascunho interrompe o build. São testados os quatro tipos de conteúdo, JSON-LD,
  metadados sociais, links, valores e datas. Nenhuma fixture é publicada no site.

A fundação técnica passa a oferecer o caminho completo entre conteúdo, habilitação e
renderização estática. O build público permanece com 132 páginas canônicas portuguesas
mais o erro 404 não indexável. Nenhuma tradução editorial foi habilitada.

Próximo lote: atualizar e registrar o baseline da etapa 0, preparar glossário e textos/ativos
do piloto em inglês para revisão humana. Os PNGs portugueses não serão usados como tradução;
os templates mostram indisponibilidade até receberem gráficos localizados. A publicação
editorial continua condicionada à revisão e aos critérios do piloto, não ao término dos testes.

## Implementação — sexto lote (2026-12-02)

- Baseline recente com duas janelas de 28 dias, filtros e agregados GA4/GSC arquivados em
  `BASELINE.md` e `baseline/`. O corte conservador é 24/11, última linha de sessões no GA4;
  isso não prova falha ou ausência de atividade depois da data. O GSC usa dados finais.
- Glossário EN candidato com fontes primárias e distinções entre IPCA, Selic efetiva
  anualizada (4189), meta Selic (432) e CDI mensal (4391), em `GLOSSARIO-EN.md`.
- Nove textos candidatos em `site/src/content/localized/en/`: inicial, duas categorias,
  três indicadores e três guias. Todos permanecem `draft`; o manifesto continua vazio.
  A ficha `REVISAO-PILOTO-EN.md` identifica URLs, fontes, responsáveis a designar e pendências.
- Os guias foram escolhidos por perguntas observadas nas páginas dos indicadores. São
  novos no acervo e posteriores à janela; não têm desempenho próprio demonstrado no baseline.
- `scripts/i18n_series_audit.py` confere datas, cobertura e igualdade de valores SQLite/JSON
  em leitura. Snapshot em `AUDITORIA-SERIES.json`; testes integrados ao pré-commit.

A auditoria confirma a igualdade local dos valores, mas identifica observações recentes
Selic/CDI coletadas antes do fechamento. Isso requer confronto com a fonte oficial, sem
provar isoladamente valor incorreto. O código incremental inicia depois do último mês
armazenado e não revisita esse mês para revisões. A cobertura local do IPCA começa em 1986,
diferente da data inicial configurada. Nenhum dado, configuração operacional ou tracking
foi alterado neste lote.

Antes do piloto: resolver o risco de parciais/revisões da coleta, confirmar fechamentos e
acumulados, preparar ativos/preview, conferir metadados e obter revisão econômica e de inglês
com nomes e datas reais. A revisão humana e a habilitação pública continuam pendentes.

## Prévia do piloto — 02/12/2026

Após a recoleta, 72 valores fechados em 24 meses das séries SGS 4189, 4391 e 4390
coincidem com o BCB e os dados locais. Os cards e detalhes sinalizam possível mês parcial;
o texto inglês identifica o último valor mensal. A prévia isolada dos nove rascunhos passou
nas verificações técnicas e pode ser recriada com `scripts/preview_i18n_pilot.py`.

A publicação exige revisão humana do conteúdo econômico e do inglês, registrada por nome
e data. Também faltam conferir a atribuição de produtores no Dataset, decidir a cobertura
histórica e tratar gráficos em inglês. Nenhuma revisão humana ou publicação foi presumida.

## Cobertura completa em inglês — 10/12/2026

A prévia local tem 132 rotas canônicas inglesas correspondentes às 132 portuguesas,
incluindo 96 artigos, 16 indicadores, sete categorias, seis comparações e as páginas
de início, índices, calendário e institucionais. Os gráficos e as imagens sociais usam
o mesmo desenho com rótulos no idioma. A navegação oferece o seletor no topo e no rodapé.
Os metadados usam canonical por página, alternates recíprocos, Open Graph, Twitter Cards
e JSON-LD localizado.

O modo `--require-parity` do script de prévia verifica cobertura, destinos, fontes
de imagens e metadados usando o acervo real. O manifesto de produção permanece à espera da
aprovação editorial humana das traduções, com responsável e data.
