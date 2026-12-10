import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { copyFileSync, cpSync, mkdirSync, mkdtempSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';

const site = fileURLToPath(new URL('..', import.meta.url));
const expected = {
  'pt-BR': {
    card: ['Taxa de exemplo', 'Juros', '1.234,50%', 'dezembro/2026', 'Próxima: 15/01/2027 (est.)'],
    hero: ['Taxa de exemplo hoje', 'Descrição de teste em português.', 'Atualizado em', '15 de janeiro de 2027 (estimativa)'],
    history: ['Tabela histórica', 'Valores de FIXTURE em 2025', '5 anos', 'Tudo'],
    year: ['Tabela 2026', 'Mensal', 'dez', '1.234,50%', '—'],
    steps: ['Histórico por vigência', 'Vigências de Taxa de exemplo', 'em vigor', '+R$ 100,50 (+6,70%)'],
    wage: ['Reajuste do último degrau', 'R$ 1.600,50', 'base 220 horas'],
    chart: ['Legenda do gráfico em português'],
    calendar: ['Calendário de divulgação', 'Referência', 'IBGE (oficial)', 'Estimativa', 'Índice Nacional de Preços ao Consumidor Amplo'],
    category: ['Ver artigos sobre juros', 'Taxa de exemplo'],
    'empty-category': ['Sem indicadores nesta categoria ainda.'],
    'not-found': ['Página não encontrada', 'O endereço pode ter mudado ou a página pode ter sido removida.', 'Voltar à página inicial', 'Ver o calendário de divulgação'],
  },
  en: {
    card: ['Example rate', 'Interest Rates', '1,234.50%', 'December 2026', 'Next release: 01/15/2027 (est.)'],
    hero: ['Latest Example rate value', 'English test description.', 'Updated on', 'January 15, 2027 (estimated)'],
    history: ['Historical data', 'FIXTURE values in 2025', '5 years', 'All'],
    year: ['2026 data', 'Monthly', 'Dec', '1,234.50%', '—'],
    steps: ['History by effective period', 'Effective periods for Example rate', 'in effect', '+R$ 100.50 (+6.70%)'],
    wage: ['Latest adjustment', 'R$ 1,600.50', 'based on 220 hours'],
    chart: ['English chart caption'],
    'missing-chart': ['The chart is unavailable in English.'],
    calendar: ['Release calendar', 'Reference period', 'IBGE (official)', 'Estimate', 'Extended National Consumer Price Index'],
    category: ['View articles about interest rates', 'Example rate'],
    'empty-category': ['No indicators in this category yet.'],
    'not-found': ['Page not found', 'The address may have changed or the page may have been removed.', 'Back to the home page', 'View the release calendar'],
  },
  es: {
    card: ['Tasa de ejemplo', 'Tasas de interés', '1234,50%', 'diciembre de 2026', 'Próxima publicación: 15/01/2027 (est.)'],
    hero: ['Último valor de Tasa de ejemplo', 'Descripción de prueba en español.', 'Actualizado el', '15 de enero de 2027 (estimación)'],
    history: ['Tabla histórica', 'Valores de FIXTURE en 2025', '5 años', 'Todo'],
    year: ['Datos de 2026', 'Mensual', 'dic', '1234,50%', '—'],
    steps: ['Historial por período de vigencia', 'Períodos de vigencia de Tasa de ejemplo', 'en vigor', '+R$ 100,50 (+6,70%)'],
    wage: ['Último ajuste', 'R$ 1600,50', 'sobre la base de 220 horas'],
    chart: ['Leyenda del gráfico en español'],
    'missing-chart': ['El gráfico no está disponible en español.'],
    calendar: ['Calendario de publicación', 'Período de referencia', 'IBGE (oficial)', 'Estimación', 'Índice Nacional Amplio de Precios al Consumidor'],
    category: ['Ver artículos sobre tasas de interés', 'Tasa de ejemplo'],
    'empty-category': ['Todavía no hay indicadores en esta categoría.'],
    'not-found': ['Página no encontrada', 'Es posible que la dirección haya cambiado o que la página se haya eliminado.', 'Volver a la página de inicio', 'Ver el calendario de publicación'],
  },
};

const attributes = {
  'pt-BR': { filter: 'Filtrar período da tabela histórica', alt: 'Rótulos do gráfico em português', date: '14 de janeiro de 2027' },
  en: { filter: 'Filter historical table period', alt: 'English chart labels', date: 'January 14, 2027' },
  es: { filter: 'Filtrar período de la tabla histórica', alt: 'Etiquetas del gráfico en español', date: '14 de enero de 2027' },
};

function buildFixture(directory) {
  const pages = join(directory, 'src', 'pages');
  mkdirSync(pages, { recursive: true });
  for (const name of ['components', 'layouts', 'lib', 'styles']) {
    cpSync(join(site, 'src', name), join(directory, 'src', name), { recursive: true });
  }
  copyFileSync(join(site, 'tests', 'fixtures', 'component-localization.astro'), join(pages, '[locale].astro'));
  copyFileSync(join(site, 'src', 'pages', '404.astro'), join(pages, '404.astro'));
  copyFileSync(join(site, 'package.json'), join(directory, 'package.json'));
  copyFileSync(join(site, 'astro.config.mjs'), join(directory, 'site.config.mjs'));
  mkdirSync(join(directory, 'data'));
  writeFileSync(join(directory, 'data', 'indicators.json'), JSON.stringify({ categories: {}, indicators: [] }));
  symlinkSync(join(site, 'node_modules'), join(directory, 'node_modules'), 'dir');
  writeFileSync(join(directory, 'pnpm-workspace.yaml'), 'verifyDepsBeforeRun: false\n');
  writeFileSync(join(directory, 'astro.config.mjs'), `
import config from './site.config.mjs';
export default { ...config, vite: { ...config.vite, cacheDir: '.vite' } };
`);
  execFileSync('pnpm', ['exec', 'astro', 'build', '--silent'], {
    cwd: directory,
    env: { ...process.env, ASTRO_TELEMETRY_DISABLED: '1', npm_config_offline: 'true' },
    stdio: 'inherit',
  });
}

function mainHtml(directory, locale) {
  const html = readFileSync(join(directory, 'dist', locale, 'index.html'), 'utf8');
  const main = html.match(/<main>([\s\S]*?)<\/main>/)?.[1];
  assert.ok(main, `Missing fixture HTML for ${locale}`);
  return main;
}

function includes(html, fragment, context) {
  assert.ok(html.includes(fragment), `${context} is missing ${JSON.stringify(fragment)}`);
}

test('Astro components render in Portuguese, English and Spanish', async (t) => {
  const directory = mkdtempSync(join(tmpdir(), 'indicadores-i18n-'));
  try {
    buildFixture(directory);
    assert.equal(mainHtml(directory, 'default'), mainHtml(directory, 'pt-BR'));

    await t.test('the Portuguese 404 page is excluded from indexing and the sitemap', () => {
      const html = readFileSync(join(directory, 'dist', '404.html'), 'utf8');
      includes(html, '<html lang="pt-BR">', '404');
      includes(html, '<title>Página não encontrada — Indicadores Econômicos Hoje</title>', '404');
      includes(html, '<meta name="robots" content="noindex,follow">', '404');
      assert.doesNotMatch(html, /rel="(?:canonical|alternate)"|property="og:url"/);
      const sitemap = readFileSync(join(directory, 'dist', 'sitemap-0.xml'), 'utf8');
      assert.doesNotMatch(sitemap, /\/404(?:\/|\.html|<)/);
    });

    for (const [locale, localizedText] of Object.entries(expected)) {
      await t.test(locale, () => {
        const main = mainHtml(directory, locale);
        const sections = Object.fromEntries(
          [...main.matchAll(/<div data-fixture="([a-z-]+)">([\s\S]*?)(?=<div data-fixture=|$)/g)]
            .map(([, name, html]) => [name, html]),
        );
        for (const [component, labels] of Object.entries(localizedText)) {
          const html = sections[component];
          assert.ok(html, `Missing section ${component}`);
          const text = html.replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ');
          for (const label of labels) includes(text, label, component);
        }

        const { filter, alt, date } = attributes[locale];
        const portuguese = locale === 'pt-BR';
        const chartDirectory = portuguese ? '' : `${locale}/`;
        includes(sections.chart, `src="/charts/${chartDirectory}example.png"`, 'chart');
        includes(sections.chart, `alt="${alt}"`, 'chart');
        includes(sections.history, `aria-label="${filter}"`, 'history');
        includes(sections.history, 'data-period="12" aria-pressed="true"', 'history');
        includes(sections.calendar, 'aria-labelledby="release-calendar-title"', 'calendar');
        includes(sections.calendar, `<time datetime="2027-01-14">${date}</time>`, 'calendar');
        includes(sections.calendar, 'datetime="2026-12"', 'calendar');
        includes(sections.category, 'href="#artigos-relacionados"', 'category');
        includes(sections.category, 'id="artigos-relacionados"', 'category');
        assert.ok(!sections['empty-category'].includes('artigos-relacionados'));

        const language = portuguese ? '' : ' hreflang="pt-BR"';
        includes(sections.card, `href="/fixture-rate/"${language}`, 'card');
        includes(sections.calendar, `href="/fixture-ipca/"${language}`, 'calendar');
        includes(sections['not-found'], `href="/"${language}>`, 'not-found');
        includes(sections['not-found'], `href="/calendario/"${language}>`, 'not-found');
        if (!portuguese) {
          assert.doesNotMatch(sections['missing-chart'], /<img\b|\.png\b/);
          for (const fragment of ['/charts/example.png', 'Rótulos do gráfico em português', 'Descrição de teste em português.', 'Índice Nacional de Preços ao Consumidor Amplo']) {
            assert.ok(!main.includes(fragment), `Portuguese fallback in ${locale}: ${fragment}`);
          }
        }
      });
    }
  } finally {
    rmSync(directory, { recursive: true, force: true });
  }
});
