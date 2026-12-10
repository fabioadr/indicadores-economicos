export const articleId = 'localized-route-fixture';
export const publishedDate = '2026-10-15';
export const sourceUrl = 'https://example.com/series/ipca';
export const originalArticleBody = 'Conteúdo original usado apenas no teste.';
export const fallbackArticle = { id: 'guia-apenas-em-portugues', title: 'Guia de preços em português' };
export const fallbackIndicator = { code: 'INPC', slug: 'inpc', name: 'Índice Nacional de Preços ao Consumidor' };

const reviewed = { status: 'reviewed', by: 'Smoke test fixture', date: '2026-10-16' };
const pages = {
  home: { kind: 'page', page: 'home', originalPath: '/' },
  category: { kind: 'category', category: 'inflacao', originalPath: '/inflacao/' },
  indicator: { kind: 'indicator', code: 'IPCA', originalPath: '/ipca/' },
  article: { kind: 'article', articleId, originalPath: `/artigos/${articleId}/` },
};

export const localizedText = {
  en: {
    home: { slug: '', title: 'The economics test site', body: 'Explore the test site in English.' },
    category: { slug: 'price-indexes', label: 'Test price indexes', description: 'A test category for price indexes.' },
    indicator: {
      slug: 'consumer-prices',
      name: 'Test consumer price index',
      shortDescription: 'A test series about consumer prices.',
      longDescription: '## Reading the test series',
      sourceName: 'Test source in English',
    },
    article: { slug: 'guides/reading-prices', title: 'Reading the price index', body: 'This guide belongs to the English fixture.' },
  },
  es: {
    home: { slug: '', title: 'Sitio de economía de prueba', body: 'Explora el sitio de prueba en español.' },
    category: { slug: 'indices-de-precios', label: 'Índices de precios de prueba', description: 'Una categoría de prueba para los índices de precios.' },
    indicator: {
      slug: 'precios-al-consumidor',
      name: 'Índice de precios al consumidor de prueba',
      shortDescription: 'Una serie de prueba sobre los precios al consumidor.',
      longDescription: '## Cómo leer la serie de prueba',
      sourceName: 'Fuente de prueba en español',
    },
    article: { slug: 'guias/lectura-de-precios', title: 'Cómo leer el índice de precios', body: 'Esta guía pertenece a la prueba en español.' },
  },
};

export const translations = Object.fromEntries(
  Object.entries(localizedText).map(([locale, copy]) => [
    locale,
    Object.fromEntries(Object.entries(pages).map(([key, page]) => {
      const { slug, ...fields } = copy[key];
      const title = fields.title ?? fields.label ?? fields.name;
      return [key, {
        ...page,
        ...fields,
        locale,
        path: slug ? `/${locale}/${slug}/` : `/${locale}/`,
        review: reviewed,
        meta: {
          title: page.kind === 'article' ? `${title} | Indicadores Econômicos Hoje` : title,
          description: fields.description ?? fields.shortDescription ?? fields.body,
        },
      }];
    })),
  ]),
);

export const manifest = Object.entries(pages).map(([key, { originalPath }]) => ({
  'pt-BR': originalPath,
  en: translations.en[key].path,
  es: translations.es[key].path,
}));

export const unpublishedReviewedPage = {
  locale: 'en',
  kind: 'page',
  page: 'about',
  path: '/en/about-the-test/',
  originalPath: '/sobre/',
  title: 'About the test',
  body: 'A reviewed page outside the test manifest.',
  meta: { title: 'About the test', description: 'A reviewed page outside the test manifest.' },
  review: reviewed,
};

const referenceDate = '2026-10-01';
const generatedAt = '2026-10-17T12:00:00Z';
const latest = { reference_date: referenceDate, value: 12345.6, ytd: 2.4, last_12m: 3.2 };
const indicator = {
  code: 'IPCA',
  slug: 'ipca',
  name: 'Índice de preços de prova',
  category: 'inflacao',
  unit: 'percent',
  frequency: 'monthly',
  latest,
  last_collected_at: generatedAt,
  next_release: null,
};

const detail = {
  short_description: 'Série original usada apenas no teste.',
  long_description: '## Leitura da série de prova',
  source: { name: 'Fonte original de prova', url: sourceUrl },
  meta: { title: 'IPCA de prova', description: 'Série original usada apenas no teste.' },
  values: [{ ...latest, last_24m: null, since_inception: null }],
  charts: { current_year: '/charts/ipca-fixture.png', history: '/charts/ipca-history-fixture.png' },
  last_built_at: generatedAt,
};

export const siteData = {
  'indicators.json': {
    generated_at: generatedAt,
    categories: { inflacao: { label: 'Inflação', indicators: ['ipca', fallbackIndicator.slug] } },
    indicators: [indicator, { ...indicator, ...fallbackIndicator }],
  },
  'ipca.json': {
    ...indicator,
    ...detail,
    localized_charts: { en: { current_year: '/charts/en/ipca-2026.png', history: '/charts/en/ipca-history.png' } },
  },
  'inpc.json': { ...indicator, ...fallbackIndicator, ...detail },
  'groups.json': { generated_at: generatedAt, groups: [] },
  'calendar.json': { generated_at: generatedAt, calendar: [] },
};
