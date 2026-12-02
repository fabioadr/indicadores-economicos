import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { closeSync, copyFileSync, cpSync, mkdirSync, mkdtempSync, openSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { registerHooks } from 'node:module';
import { tmpdir } from 'node:os';
import { extname, join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath, pathToFileURL } from 'node:url';

// Resolve the same TypeScript imports as Astro while running under Node 24.
const lib = new URL('../src/lib/', import.meta.url).href;
const site = fileURLToPath(new URL('..', import.meta.url));
const hooks = registerHooks({
  resolve(specifier, context, nextResolve) {
    if (context.parentURL?.startsWith(lib) && specifier.startsWith('./') && !extname(specifier)) {
      return nextResolve(`${specifier}.ts`, context);
    }
    return nextResolve(specifier, context);
  },
});
const { loadReviewedLocalizedContent } = await import('../src/lib/localized-content-loader.ts');
hooks.deregister();

const catalog = {
  categories: { inflacao: {}, correcao_monetaria: {} },
  indicators: [{ code: 'IPCA', slug: 'ipca' }, { code: 'TR', slug: 'tr' }],
};
const articles = ['guia-ipca'];
const home = {
  kind: 'page',
  page: 'home',
  locale: 'en',
  path: '/en/',
  originalPath: '/',
  title: 'Economic indicators',
  body: 'Short introduction.',
  meta: { title: 'Brazilian economic indicators', description: 'Official data for Brazil.' },
  review: { status: 'reviewed', by: 'Fixture editor', date: '2026-12-02' },
};
const category = {
  kind: 'category',
  category: 'correcao_monetaria',
  locale: 'en',
  path: '/en/indexation/',
  originalPath: '/correcao-monetaria/',
  label: 'Indexation',
  description: 'How indexation works.',
  meta: home.meta,
  review: home.review,
};
const indicator = {
  kind: 'indicator',
  code: 'IPCA',
  locale: 'en',
  path: '/en/brazil-consumer-prices/',
  originalPath: '/ipca/',
  name: 'Consumer Price Index',
  shortDescription: 'Headline inflation.',
  longDescription: '## Methodology\n\nHow IBGE calculates the index.',
  sourceName: 'Brazilian Institute of Geography and Statistics',
  meta: home.meta,
  review: home.review,
};
const article = {
  kind: 'article',
  articleId: 'guia-ipca',
  locale: 'es',
  path: '/es/guias/como-leer-el-ipca/',
  originalPath: '/artigos/guia-ipca/',
  title: 'Cómo leer el IPCA',
  body: 'Guía de lectura.',
  meta: { title: 'Cómo leer el IPCA', description: 'Guía de lectura del índice.' },
  review: home.review,
};

function fixture(t) {
  const directory = mkdtempSync(join(tmpdir(), 'indicadores-localized-content-'));
  t.after(() => rmSync(directory, { recursive: true, force: true }));
  for (const locale of ['en', 'es']) {
    mkdirSync(join(directory, locale));
    writeFileSync(join(directory, locale, '.gitkeep'), '');
  }
  return {
    write(file, data) {
      writeFileSync(join(directory, file), typeof data === 'string' ? data : JSON.stringify(data));
    },
    load(index = catalog) {
      return loadReviewedLocalizedContent(pathToFileURL(directory), index, articles);
    },
  };
}

test('loads only reviewed candidates for all four content types', (t) => {
  const files = fixture(t);
  assert.deepEqual(files.load(), []);
  files.write('en/01-home.json', home);
  files.write('en/02-category.json', category);
  files.write('en/03-indicator.json', indicator);
  files.write('en/04-draft.json', { ...indicator, code: 'TR', path: '/en/tr/', originalPath: '/tr/', review: { status: 'draft' } });
  files.write('es/01-article.json', article);
  files.write('es/02-home.json', { ...home, locale: 'es', path: '/es/' });

  assert.deepEqual(files.load(), [home, category, indicator, article, { ...home, locale: 'es', path: '/es/' }]);
});

test('fails on malformed and unrecognized files including draft entries', async (t) => {
  const cases = [
    ['en/broken.json', '{', /broken\.json/],
    ['en/content.md', '# Unexpected', /content\.md: Expected a JSON file/],
    ['en/partial-review.json', { ...home, review: { status: 'reviewed' } }, /partial-review\.json/],
    ['en/invalid-date.json', { ...home, review: { ...home.review, date: '2026-02-30' } }, /Invalid ISO date/],
    ['en/implicit-review.json', { ...home, review: undefined }, /implicit-review\.json/],
    ['en/values.json', { ...indicator, latest: {}, review: { status: 'draft' } }, /Unrecognized key: .*latest/],
    ['en/no-title.json', { ...article, locale: 'en', title: ' ' }, /Too small/],
  ];
  for (const [name, value, error] of cases) {
    await t.test(name, (subtest) => {
      const files = fixture(subtest);
      files.write(name, value);
      assert.throws(files.load, error);
    });
  }
});

test('rejects invalid locale paths and nonexistent or mismatched originals', async (t) => {
  const cases = [
    ['en/mismatch.json', article, /Expected locale en/],
    ['en/unsupported.json', { ...home, locale: 'fr' }, /Invalid option/],
    ['en/wrong-prefix.json', { ...home, path: '/es/' }, /Invalid en path/],
    ['en/encoded.json', { ...indicator, path: '/en/encoded%2Fslug/' }, /Invalid canonical path/],
    ['en/subpath.json', { ...home, path: '/en/start/' }, /Only the homepage/],
    ['en/nonhome.json', { ...indicator, path: '/en/' }, /Only the homepage/],
    ['en/unknown-indicator.json', { ...indicator, code: 'UNKNOWN' }, /Unknown indicator/],
    ['en/unknown-category.json', { ...category, category: 'unknown' }, /Unknown category/],
    ['es/unknown-article.json', { ...article, articleId: 'unknown' }, /Unknown article/],
    ['es/wrong-original.json', { ...article, originalPath: '/guia-ipca/' }, /Expected original path \/artigos\/guia-ipca\//],
    ['en/translated-original.json', { ...indicator, originalPath: '/es/ipca/' }, /Expected an unprefixed path/],
  ];
  for (const [name, value, error] of cases) {
    await t.test(name, (subtest) => {
      const files = fixture(subtest);
      files.write(name, value);
      assert.throws(files.load, error);
    });
  }
});

test('rejects duplicate translations and paths even when one is a draft', (t) => {
  const files = fixture(t);
  files.write('en/01-indicator.json', indicator);
  files.write('en/02-draft.json', { ...indicator, path: '/en/ipca/', review: { status: 'draft' } });
  assert.throws(files.load, /Duplicate en translation for indicator:IPCA/);
  files.write('en/02-draft.json', { ...category, path: indicator.path, review: { status: 'draft' } });
  assert.throws(files.load, /Duplicate localized path/);
});

test('rejects ambiguous originals across locales and duplicate catalog codes', (t) => {
  const files = fixture(t);
  files.write('en/indicator.json', { ...indicator, originalPath: '/inflacao/' });
  files.write('es/category.json', { ...category, category: 'inflacao', locale: 'es', path: '/es/inflacion/', originalPath: '/inflacao/' });
  const collidingCatalog = {
    ...catalog,
    indicators: [{ code: 'IPCA', slug: 'inflacao' }],
  };
  assert.throws(() => files.load(collidingCatalog), /Ambiguous original page \/inflacao\//);
  assert.throws(
    () => files.load({ ...catalog, indicators: [...catalog.indicators, catalog.indicators[0]] }),
    /Ambiguous indicator: IPCA/,
  );
});

test('Astro build rejects an invalid localized draft before any localized route exists', (t) => {
  const directory = mkdtempSync(join(tmpdir(), 'indicadores-localized-build-'));
  t.after(() => rmSync(directory, { recursive: true, force: true }));
  for (const path of ['data', 'src/pages', 'src/content/artigos', 'src/content/localized/en', 'src/content/localized/es']) {
    mkdirSync(join(directory, path), { recursive: true });
  }
  cpSync(join(site, 'src', 'lib'), join(directory, 'src', 'lib'), { recursive: true });
  for (const path of ['package.json', 'src/content.config.ts']) {
    copyFileSync(join(site, path), join(directory, path));
  }
  symlinkSync(join(site, 'node_modules'), join(directory, 'node_modules'), 'dir');
  writeFileSync(join(directory, 'pnpm-workspace.yaml'), 'verifyDepsBeforeRun: false\n');
  writeFileSync(join(directory, 'astro.config.mjs'), 'export default { vite: { cacheDir: ".vite" } };\n');
  writeFileSync(join(directory, 'data', 'indicators.json'), JSON.stringify(catalog));
  writeFileSync(join(directory, 'src', 'pages', 'index.astro'), '<p>Fixture</p>\n');
  writeFileSync(join(directory, 'src', 'content', 'artigos', 'filename.md'), `---
slug: guia-ipca
title: Guia
description: Descrição
indicator: IPCA
kind: guia
edition: 2026-12
published: "2026-12-02"
---
Conteúdo da fixture.
`);
  writeFileSync(join(directory, 'src', 'content', 'localized', 'es', '01-article.json'), JSON.stringify(article));
  writeFileSync(join(directory, 'src', 'content', 'localized', 'es', '02-draft.json'), JSON.stringify({
    ...article,
    articleId: 'filename',
    originalPath: '/artigos/filename/',
    review: { status: 'draft' },
  }));

  const log = join(directory, 'build.log');
  const output = openSync(log, 'w');
  try {
    const { error, status } = spawnSync('pnpm', ['exec', 'astro', 'build', '--silent'], {
      cwd: directory,
      env: { ...process.env, ASTRO_TELEMETRY_DISABLED: '1', npm_config_offline: 'true' },
      stdio: ['ignore', output, output],
    });
    assert.ifError(error);
    const report = readFileSync(log, 'utf8');
    assert.equal(status, 1, report);
    assert.match(report, /02-draft\.json: Unknown article: filename/);
  } finally {
    closeSync(output);
  }
});
