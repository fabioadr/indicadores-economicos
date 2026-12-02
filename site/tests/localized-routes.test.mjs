import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import {
  closeSync, copyFileSync, cpSync, mkdirSync, mkdtempSync, openSync,
  readdirSync, readFileSync, rmSync, symlinkSync, writeFileSync,
} from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';
import {
  articleId, manifest, originalArticleBody, publishedDate, siteData,
  sourceUrl, translations, unpublishedReviewedPage,
} from './fixtures/localized-routes.mjs';

const site = fileURLToPath(new URL('..', import.meta.url));
const origin = 'https://indicadoreseconomicoshoje.com.br';
const localized = /^\/(?:en|es)\//;
const expected = {
  'pt-BR': { value: '12.345,60%', og: 'pt_BR' },
  en: { value: '12,345.60%', date: 'October 15, 2026', month: 'October 2026', og: 'en_US', unit: 'percent' },
  es: { value: '12.345,60%', date: '15 de octubre de 2026', month: 'octubre de 2026', og: 'es_ES', unit: 'porcentaje' },
};

function writeJson(path, data) {
  writeFileSync(path, JSON.stringify(data));
}

function localizedFile(directory, locale, key) {
  return join(directory, 'src', 'content', 'localized', locale, `${key}.json`);
}

function prepareSite(directory) {
  const existingContent = join(site, 'src', 'content');
  cpSync(join(site, 'src'), join(directory, 'src'), {
    recursive: true,
    filter: (path) => path !== existingContent,
  });
  copyFileSync(join(site, 'package.json'), join(directory, 'package.json'));
  copyFileSync(join(site, 'astro.config.mjs'), join(directory, 'site.config.mjs'));
  symlinkSync(join(site, 'node_modules'), join(directory, 'node_modules'), 'dir');
  writeFileSync(join(directory, 'pnpm-workspace.yaml'), 'verifyDepsBeforeRun: false\n');
  writeFileSync(join(directory, 'astro.config.mjs'), `
import config from './site.config.mjs';
export default { ...config, vite: { ...config.vite, cacheDir: '.vite' } };
`);

  mkdirSync(join(directory, 'data'));
  for (const [name, data] of Object.entries(siteData)) {
    writeJson(join(directory, 'data', name), data);
  }

  const articles = join(directory, 'src', 'content', 'artigos');
  const images = join(directory, 'public', 'images', 'artigos');
  mkdirSync(articles, { recursive: true });
  mkdirSync(images, { recursive: true });
  writeFileSync(join(articles, `${articleId}.md`), `---
title: Guia de prova em português
description: Um guia de prova sobre o IPCA.
indicator: IPCA
kind: guia
edition: 2026-10
published: "${publishedDate}"
---
${originalArticleBody}
`);
  const png = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jc1sAAAAASUVORK5CYII=';
  writeFileSync(join(images, `${articleId}.png`), Buffer.from(png, 'base64'));

  for (const [locale, entries] of Object.entries(translations)) {
    mkdirSync(join(directory, 'src', 'content', 'localized', locale), { recursive: true });
    for (const [key, content] of Object.entries(entries)) {
      writeJson(localizedFile(directory, locale, key), content);
    }
  }
  writeJson(localizedFile(directory, 'en', 'about'), unpublishedReviewedPage);
}

function setManifest(directory, groups) {
  writeFileSync(
    join(directory, 'src', 'lib', 'localized-publication.ts'),
    `export const publishedPageTranslations = ${JSON.stringify(groups)};\n`,
  );
}

function build(directory) {
  const logFile = join(directory, 'build.log');
  const output = openSync(logFile, 'w');
  try {
    const { status, error } = spawnSync('pnpm', ['exec', 'astro', 'build', '--silent'], {
      cwd: directory,
      env: { ...process.env, ASTRO_TELEMETRY_DISABLED: '1', npm_config_offline: 'true' },
      stdio: ['ignore', output, output],
    });
    assert.ifError(error);
    return { status, log: readFileSync(logFile, 'utf8') };
  } finally {
    closeSync(output);
  }
}

function readPage(directory, path) {
  return readFileSync(join(directory, 'dist', path.slice(1), 'index.html'), 'utf8');
}

function sitemapUrls(directory) {
  const dist = join(directory, 'dist');
  const files = readdirSync(dist).filter((name) => /^sitemap-\d+\.xml$/.test(name));
  assert.ok(files.length, 'Expected a generated sitemap');
  return files.flatMap((name) => [...readFileSync(join(dist, name), 'utf8').matchAll(/<loc>([^<]+)<\/loc>/g)]
    .map(([, url]) => url));
}

function includes(html, fragment, context) {
  assert.ok(html.includes(fragment), `${context} is missing ${JSON.stringify(fragment)}`);
}

function hasLink(html, path) {
  return [...html.matchAll(/<a\b[^>]*\bhref="([^"]+)"[^>]*>/g)]
    .some(([, href]) => href === path || href.startsWith(`${path}#`));
}

function structuredNodes(html) {
  const script = html.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/);
  assert.ok(script, 'Expected JSON-LD');
  return JSON.parse(script[1])['@graph'];
}

function main(html) {
  const result = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/);
  assert.ok(result, 'Expected a main element');
  return result[1];
}

test('Astro builds only the reviewed localized routes enabled by the manifest', async (t) => {
  const directory = mkdtempSync(join(tmpdir(), 'indicadores-localized-routes-'));
  t.after(() => rmSync(directory, { recursive: true, force: true }));
  prepareSite(directory);

  await t.test('reviewed translations produce neither routes nor alternates when disabled', () => {
    setManifest(directory, []);
    const result = build(directory);
    assert.equal(result.status, 0, result.log);
    const dist = readdirSync(join(directory, 'dist'));
    assert.ok(!dist.includes('en') && !dist.includes('es'));
    assert.deepEqual(sitemapUrls(directory).filter((url) => localized.test(new URL(url).pathname)), []);
    for (const group of manifest) {
      const path = group['pt-BR'];
      const html = readPage(directory, path);
      includes(html, `<link rel="canonical" href="${origin}${path}">`, path);
      assert.doesNotMatch(html, /rel="alternate"/, path);
    }
  });

  await t.test('enabled routes contain translated content and reciprocal SEO metadata', () => {
    setManifest(directory, manifest);
    const result = build(directory);
    assert.equal(result.status, 0, result.log);
    const sitemap = sitemapUrls(directory);
    const urls = new Set(sitemap);
    assert.equal(urls.size, sitemap.length, 'Duplicate URLs in sitemap');
    const expectedUrls = manifest.flatMap(({ en, es }) => [origin + en, origin + es]).sort();
    assert.deepEqual(sitemap.filter((url) => localized.test(new URL(url).pathname)).sort(), expectedUrls);

    for (const group of manifest) {
      const alternates = { ...group, 'x-default': group['pt-BR'] };
      const expectedAlternates = Object.entries(alternates).map(([lang, path]) => [lang, origin + path]).sort();
      for (const [locale, path] of Object.entries(group)) {
        const html = readPage(directory, path);
        const canonical = origin + path;
        assert.ok(urls.has(canonical), `Missing sitemap URL ${canonical}`);
        includes(html, `<html lang="${locale}">`, path);
        includes(html, `<link rel="canonical" href="${canonical}">`, path);
        includes(html, `<meta property="og:url" content="${canonical}">`, path);
        includes(html, `<meta property="og:locale" content="${expected[locale].og}">`, path);
        const links = [...html.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">/g)]
          .map(([, language, href]) => [language, href]).sort();
        assert.deepEqual(links, expectedAlternates, path);
        for (const alternate of Object.values(group)) {
          assert.ok(hasLink(html, alternate), `Missing language link from ${path} to ${alternate}`);
        }
        const website = structuredNodes(html).find((node) => node['@type'] === 'WebSite');
        assert.equal(website?.inLanguage, locale, path);
      }
    }

    const about = readPage(directory, '/sobre/');
    assert.doesNotMatch(about, /rel="alternate"/);
    assert.ok(!readdirSync(join(directory, 'dist', 'en')).includes('about-the-test'));
    includes(readPage(directory, '/ipca/'), expected['pt-BR'].value, '/ipca/');

    for (const [locale, { home, category, indicator, article }] of Object.entries(translations)) {
      const homeHtml = readPage(directory, home.path);
      const categoryHtml = readPage(directory, category.path);
      const indicatorHtml = readPage(directory, indicator.path);
      const articleHtml = readPage(directory, article.path);
      for (const [content, html] of [[home, homeHtml], [category, categoryHtml], [indicator, indicatorHtml], [article, articleHtml]]) {
        const { title, description } = content.meta;
        includes(html, `<title>${title}</title>`, content.path);
        includes(html, `<meta name="description" content="${description}">`, content.path);
        includes(html, `<meta name="twitter:title" content="${title}">`, content.path);
      }

      const { value, date, month, unit } = expected[locale];
      includes(main(homeHtml), home.title, home.path);
      includes(main(homeHtml), home.body, home.path);
      includes(main(categoryHtml), category.label, category.path);
      includes(main(categoryHtml), category.description, category.path);
      includes(main(categoryHtml), indicator.name, category.path);
      includes(main(categoryHtml), value, category.path);
      includes(main(indicatorHtml), indicator.name, indicator.path);
      includes(main(indicatorHtml), indicator.longDescription.slice(3), indicator.path);
      includes(main(indicatorHtml), indicator.sourceName, indicator.path);
      includes(main(indicatorHtml), value, indicator.path);
      includes(main(indicatorHtml), month, indicator.path);
      assert.ok(hasLink(main(indicatorHtml), sourceUrl), indicator.path);
      assert.doesNotMatch(main(indicatorHtml), /src="\/charts\/|Leitura da série de prova/);
      includes(main(articleHtml), article.title, article.path);
      includes(main(articleHtml), article.body, article.path);
      includes(main(articleHtml), `datetime="${publishedDate}">${date}</time>`, article.path);
      includes(main(articleHtml), `datetime="2026-10">${month}</time>`, article.path);
      assert.ok(!main(articleHtml).includes(originalArticleBody), article.path);
      assert.ok(hasLink(homeHtml, category.path), home.path);
      assert.ok(hasLink(main(categoryHtml), indicator.path), category.path);
      assert.ok(hasLink(main(indicatorHtml), article.path), indicator.path);
      assert.ok(hasLink(main(articleHtml), indicator.path), article.path);
      assert.match(homeHtml, /href="\/sobre\/" hreflang="pt-BR"/, home.path);

      for (const [type, content, html] of [['WebPage', home, homeHtml], ['CollectionPage', category, categoryHtml]]) {
        const node = structuredNodes(html).find((entry) => entry['@type'] === type);
        assert.equal(node?.inLanguage, locale, content.path);
        assert.equal(node.url, origin + content.path);
        assert.equal(node.name, content.title ?? content.label);
        assert.equal(node.description, content.meta.description);
      }
      const dataset = structuredNodes(indicatorHtml).find((node) => node['@type'] === 'Dataset');
      assert.equal(dataset?.inLanguage, locale, indicator.path);
      assert.equal(dataset.url, origin + indicator.path);
      assert.equal(dataset.name, indicator.name);
      assert.equal(dataset.description, indicator.shortDescription);
      assert.equal(dataset.creator?.name, indicator.sourceName);
      assert.equal(dataset.creator?.url, sourceUrl);
      assert.equal(dataset.variableMeasured?.unitText, unit);

      const articleNode = structuredNodes(articleHtml).find((node) => node['@type'] === 'Article');
      assert.equal(articleNode?.inLanguage, locale, article.path);
      assert.equal(articleNode.url, origin + article.path);
      assert.equal(articleNode.headline, article.title);
      assert.equal(articleNode.datePublished, publishedDate);
      assert.equal(articleNode.articleSection, category.label);
      assert.equal(articleNode.about?.identifier, indicator.code);
      assert.equal(articleNode.isPartOf?.issueNumber, '2026-10');
    }
  });

  await t.test('an enabled path whose translation is still a draft fails the build', () => {
    const article = translations.en.article;
    writeJson(localizedFile(directory, 'en', 'article'), { ...article, review: { status: 'draft' } });
    const result = build(directory);
    assert.notEqual(result.status, 0, result.log);
    includes(result.log, `No reviewed localized content for enabled path: ${article.path}`, 'build log');
  });
});
