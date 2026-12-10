import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import {
  closeSync, cpSync, mkdtempSync, openSync, readdirSync, readFileSync, rmSync, symlinkSync, writeFileSync,
} from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';

const site = fileURLToPath(new URL('..', import.meta.url));
const categories = [
  ['inflacao', '/inflacao/', 'Inflation'],
  ['juros', '/juros/', 'Interest Rates'],
  ['correcao_monetaria', '/correcao-monetaria/', 'Monetary Adjustment'],
  ['construcao_civil', '/construcao-civil/', 'Construction'],
  ['poupanca', '/poupanca/', 'Savings'],
  ['mercado_imobiliario', '/mercado-imobiliario/', 'Real Estate Market'],
  ['trabalho', '/trabalho/', 'Labor'],
];
const pilotOriginals = new Set(['/', '/inflacao/', '/juros/', '/ipca/', '/cdi/', '/selic/']);
const review = { status: 'reviewed', by: 'Home parity test fixture', date: '2026-12-02' };

function readJson(path) {
  return JSON.parse(readFileSync(path, 'utf8'));
}

function prepareSite(directory, catalog) {
  for (const name of ['src', 'public', 'data', 'package.json']) {
    cpSync(join(site, name), join(directory, name), { recursive: true });
  }
  cpSync(join(site, 'astro.config.mjs'), join(directory, 'site.config.mjs'));
  symlinkSync(join(site, 'node_modules'), join(directory, 'node_modules'), 'dir');
  writeFileSync(join(directory, 'pnpm-workspace.yaml'), 'verifyDepsBeforeRun: false\n');
  writeFileSync(join(directory, 'astro.config.mjs'), `
import config from './site.config.mjs';
export default { ...config, vite: { ...config.vite, cacheDir: '.vite' } };
`);

  const contentDirectory = join(directory, 'src', 'content', 'localized', 'en');
  const drafts = new Map();
  for (const name of readdirSync(contentDirectory, { recursive: true })) {
    if (!name.endsWith('.json')) continue;
    const path = join(contentDirectory, name);
    const entry = readJson(path);
    drafts.set(entry.originalPath, { path, entry });
  }

  // Test fixtures exercise routing and structure for destinations without real drafts.
  // Only the temporary build treats any of these entries as reviewed.
  const fixtures = new Map();
  for (const [category, originalPath, label] of categories) {
    fixtures.set(originalPath, {
      kind: 'category', category, label,
      description: `Category fixture for ${label}.`,
    });
  }
  for (const { code, slug } of catalog.indicators) {
    fixtures.set(`/${slug}/`, {
      kind: 'indicator', code, name: `Test indicator ${code}`,
      shortDescription: 'Indicator fixture description.',
      longDescription: 'Indicator fixture details.',
      sourceName: 'Indicator fixture source.',
    });
  }

  const originals = ['/', ...fixtures.keys()];
  return new Map(originals.map((originalPath) => {
    const draft = drafts.get(originalPath);
    const fixture = fixtures.get(originalPath);
    assert.ok(draft || fixture, `Missing English home draft for ${originalPath}`);
    const slug = originalPath.slice(1, -1);
    const entry = draft?.entry ?? {
      ...fixture,
      originalPath,
      locale: 'en',
      path: `/en/fixture-${slug}/`,
      meta: { title: `Fixture ${slug}`, description: 'Home parity fixture.' },
    };
    const file = draft?.path ?? join(contentDirectory, `home-parity-fixture-${slug}.json`);
    writeFileSync(file, JSON.stringify({ ...entry, review }));
    return [originalPath, entry];
  }));
}

function build(directory, destinations) {
  const manifest = Array.from(destinations, ([originalPath, entry]) => ({
    'pt-BR': originalPath,
    en: entry.path,
  }));
  writeFileSync(
    join(directory, 'src', 'lib', 'localized-publication.ts'),
    `export const publishedPageTranslations = ${JSON.stringify(manifest)};\n`,
  );
  const logPath = join(directory, 'build.log');
  const log = openSync(logPath, 'w');
  try {
    const result = spawnSync('pnpm', ['exec', 'astro', 'build', '--silent'], {
      cwd: directory,
      env: { ...process.env, ASTRO_TELEMETRY_DISABLED: '1', npm_config_offline: 'true' },
      stdio: ['ignore', log, log],
    });
    assert.ifError(result.error);
    assert.equal(result.status, 0, readFileSync(logPath, 'utf8').slice(-8000));
  } finally {
    closeSync(log);
  }
}

function page(directory, path) {
  return readFileSync(join(directory, 'dist', path.slice(1), 'index.html'), 'utf8');
}

function blocks(html, tag) {
  return [...html.matchAll(new RegExp(`<${tag}\\b([^>]*)>([\\s\\S]*?)</${tag}>`, 'g'))]
    .map(([, attributes, body]) => ({ attributes, body }));
}

function text(html) {
  return html.replace(/<[^>]*>/g, ' ')
    .replaceAll('&amp;', '&').replaceAll('&#39;', "'").replaceAll('&quot;', '"')
    .replace(/\s+/gu, ' ').trim();
}

function attr(attributes, name) {
  return attributes.match(new RegExp(`\\s${name}="([^"]*)"`))?.[1];
}

function formatNumber(value, locale, decimals = 2) {
  return new Intl.NumberFormat(locale, {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  }).format(value);
}

function percent(value, locale) {
  return value == null ? '—' : `${formatNumber(value, locale)}%`;
}

function latestValue(indicator, locale) {
  const { value } = indicator.latest;
  switch (indicator.unit) {
    case 'brl':
      return `R$ ${formatNumber(value, locale)}`;
    case 'brl_millions': {
      const scales = [
        [1_000_000, 2, 'trillion', 'tri'],
        [1_000, 1, 'billion', 'bi'],
        [1, 1, 'million', 'mi'],
      ];
      const [scale, decimals, en, pt] = scales.find(([scale]) => Math.abs(value) >= scale) ?? scales.at(-1);
      return `R$ ${formatNumber(value / scale, locale, decimals)} ${locale === 'en' ? en : pt}`;
    }
    case 'index':
    case 'raw':
      return formatNumber(value, locale);
    default:
      return percent(value, locale);
  }
}

function referenceMonth(iso, locale) {
  const date = new Date(iso);
  const options = { timeZone: 'UTC', month: 'long' };
  const month = new Intl.DateTimeFormat(locale, options).format(date);
  return locale === 'en' ? `${month} ${date.getUTCFullYear()}` : `${month}/${date.getUTCFullYear()}`;
}

function checkLink(html, original, locale, enabled) {
  const [link] = blocks(html, 'a');
  assert.ok(link, `Missing link for ${original}`);
  const localized = locale === 'en' && enabled.get(original);
  const portugueseDestination = locale === 'en' && !localized;
  assert.equal(attr(link.attributes, 'href'), localized ? localized.path : original, original);
  assert.equal(attr(link.attributes, 'hreflang'), portugueseDestination ? 'pt-BR' : undefined, original);
  assert.equal(text(link.body).includes('(in Portuguese)'), portugueseDestination, original);
}

function checkHome(html, catalog, locale, enabled) {
  const [main] = blocks(html, 'main');
  assert.ok(main);
  const sections = blocks(main.body, 'section');
  assert.equal(sections.length, categories.length + 3);
  const [intro, summary, ...otherSections] = sections;
  const disclaimer = otherSections.pop();
  assert.equal(blocks(intro.body, 'h1').length, 1);
  assert.equal(blocks(intro.body, 'p').length, 2);
  assert.ok(text(disclaimer.body).startsWith(locale === 'en' ? 'Disclaimer' : 'Aviso'));

  const [head] = blocks(summary.body, 'thead');
  const headers = blocks(head.body, 'th').map(({ body }) => text(body));
  assert.deepEqual(headers, locale === 'en'
    ? ['Indicator', 'Reference period', 'Latest', 'YTD', '12 months']
    : ['Indicador', 'Referência', 'Último', 'Acum. ano', '12 meses']);
  const [table] = blocks(summary.body, 'tbody');
  const rows = blocks(table.body, 'tr');
  assert.equal(rows.length, catalog.indicators.length);

  for (const [i, indicator] of catalog.indicators.entries()) {
    const { code, latest, slug } = indicator;
    const { body } = rows[i];
    const [heading] = blocks(body, 'th');
    assert.ok(text(heading.body).startsWith(`${code} — `), code);
    checkLink(heading.body, `/${slug}/`, locale, enabled);
    const values = blocks(body, 'td').map(({ body }) => text(body));
    assert.deepEqual(values, [
      referenceMonth(latest.reference_date, locale),
      latestValue(indicator, locale),
      percent(latest.ytd, locale),
      percent(latest.last_12m, locale),
    ], code);
  }

  const bySlug = new Map(catalog.indicators.map((entry) => [entry.slug, entry]));
  for (const [i, [key, original, label]] of categories.entries()) {
    const { body } = otherSections[i];
    const [heading] = blocks(body, 'h2');
    const { label: ptLabel, indicators } = catalog.categories[key];
    assert.equal(text(heading.body), locale === 'en' ? label : ptLabel, key);
    checkLink(blocks(body, 'header')[0].body, original, locale, enabled);
    const cards = blocks(body, 'article');
    assert.equal(cards.length, indicators.length, key);
    for (const [index, slug] of indicators.entries()) {
      const indicator = bySlug.get(slug);
      const indicatorPath = `/${slug}/`;
      const card = cards[index].body;
      checkLink(card, indicatorPath, locale, enabled);
      const copy = text(card);
      assert.ok(copy.startsWith(`${indicator.code} `), slug);
      const translatedName = locale === 'en' && enabled.get(indicatorPath)?.name;
      if (translatedName) assert.ok(copy.includes(translatedName), slug);
      if (locale === 'pt-BR') assert.ok(copy.includes(indicator.name), slug);
      if (locale === 'en') assert.ok(!copy.includes(indicator.name), slug);
      assert.ok(copy.includes(latestValue(indicator, locale)), slug);
      assert.ok(copy.includes(referenceMonth(indicator.latest.reference_date, locale)), slug);
    }
  }
  return sections.map(({ attributes }) => attributes);
}

test('the English home renders the full Portuguese catalog with English values and navigation', async (t) => {
  const directory = mkdtempSync(join(tmpdir(), 'indicadores-home-parity-'));
  t.after(() => rmSync(directory, { recursive: true, force: true }));
  const catalog = readJson(join(site, 'data', 'indicators.json'));
  assert.deepEqual(new Set(Object.keys(catalog.categories)), new Set(categories.map(([key]) => key)));
  assert.ok(catalog.indicators.length >= 16);
  const all = prepareSite(directory, catalog);
  const pilot = new Map([...all].filter(([path]) => pilotOriginals.has(path)));

  for (const [name, enabled] of [
    ['all home destinations have English routes', all],
    ['missing English destinations have visibly labeled Portuguese links', pilot],
  ]) {
    await t.test(name, () => {
      build(directory, enabled);
      const enHome = enabled.get('/').path;
      const portuguese = checkHome(page(directory, '/'), catalog, 'pt-BR', enabled);
      const english = checkHome(page(directory, enHome), catalog, 'en', enabled);
      assert.deepEqual(english, portuguese, 'Expected the same section layout in PT and EN');
      for (const original of all.keys()) {
        const entry = enabled.get(original);
        assert.match(page(directory, entry?.path ?? original), entry ? /<html lang="en">/ : /<html lang="pt-BR">/);
      }
    });
  }
});
