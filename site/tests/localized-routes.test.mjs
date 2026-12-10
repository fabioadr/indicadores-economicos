import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import {
  closeSync, copyFileSync, cpSync, mkdirSync, mkdtempSync, openSync,
  readdirSync, readFileSync, rmSync, symlinkSync, writeFileSync,
} from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';
import {
  articleId, fallbackArticle, fallbackIndicator, manifest, originalArticleBody,
  publishedDate, siteData, translations, unpublishedReviewedPage,
} from './fixtures/localized-routes.mjs';

const site = fileURLToPath(new URL('..', import.meta.url));
const origin = 'https://indicadoreseconomicoshoje.com.br';
const localized = /^\/(?:en|es)\//;
const ipcaSourceUrl = 'https://www3.bcb.gov.br/sgspub/consultarvalores/consultarValoresSeries.do?method=consultarSeries&series=433';
const languageNames = { 'pt-BR': 'Português', en: 'English', es: 'Español' };
const languageFlags = { 'pt-BR': '🇧🇷', en: '🇺🇸', es: '🇪🇸' };
const expected = {
  'pt-BR': { value: '12.345,60%', og: 'pt_BR' },
  en: {
    value: '12,345.60%', date: 'October 15, 2026', month: 'October 2026', og: 'en_US',
    unit: 'monthly percentage change', producer: 'Brazilian Institute of Geography and Statistics (IBGE)',
    fallbackIndicatorName: 'National Consumer Price Index', inPortuguese: 'in Portuguese',
  },
  es: {
    value: '12.345,60%', date: '15 de octubre de 2026', month: 'octubre de 2026', og: 'es_ES',
    unit: 'variación porcentual mensual', producer: 'Instituto Brasileño de Geografía y Estadística (IBGE)',
    fallbackIndicatorName: 'Índice Nacional de Precios al Consumidor', inPortuguese: 'en portugués',
  },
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
  const png = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jc1sAAAAASUVORK5CYII=';
  for (const path of Object.values(siteData['ipca.json'].localized_charts.en)) {
    const destination = join(directory, 'public', path);
    mkdirSync(dirname(destination), { recursive: true });
    writeFileSync(destination, Buffer.from(png, 'base64'));
  }
  for (const { id, title } of [{ id: articleId, title: 'Guia de prova em português' }, fallbackArticle]) {
    writeFileSync(join(articles, `${id}.md`), `---
title: ${title}
description: Um guia de prova sobre o IPCA.
indicator: IPCA
kind: guia
edition: 2026-10
published: "${publishedDate}"
---
${originalArticleBody}
`);
    writeFileSync(join(images, `${id}.png`), Buffer.from(png, 'base64'));
  }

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

function checkLanguageSwitchers(html, group, locale, path) {
  const header = html.match(/<header\b[^>]*>([\s\S]*?)<\/header>/)?.[1];
  const footer = html.match(/<\/main>[\s\S]*?<footer\b[^>]*>([\s\S]*?)<\/footer>/)?.[1];
  assert.ok(header && footer, path);
  assert.match(header, /href="\/calendario\/"[\s\S]*<nav data-language-switcher="header"/, path);
  const headerSwitcher = header.match(/<nav data-language-switcher="header"[^>]*>([\s\S]*?)<\/nav>/)?.[1];
  const footerSwitcher = footer.match(/<nav data-language-switcher="footer"[^>]*>([\s\S]*?)<\/nav>/)?.[1];
  assert.ok(headerSwitcher && footerSwitcher, path);
  for (const switcher of [headerSwitcher, footerSwitcher]) {
    const links = [...switcher.matchAll(/<a href="([^"]+)" lang="([^"]+)" hreflang="([^"]+)"([^>]*)>[\s\S]*?<span aria-hidden="true"[^>]*>([^<]+)<\/span>\s*<span[^>]*>([^<]+)<\/span>\s*<\/a>/g)];
    assert.deepEqual(
      links.map(([, href, lang, hreflang, attributes, flag, label]) => [href, lang, hreflang, attributes.includes('aria-current="page"'), flag, label]),
      Object.entries(group).map(([language, href]) => [href, language, language, language === locale, languageFlags[language], languageNames[language]]),
      path,
    );
  }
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
      assert.doesNotMatch(html, /rel="alternate"|og:locale:alternate|data-language-switcher/, path);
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
        const socialLocales = [...html.matchAll(/<meta property="og:locale:alternate" content="([^"]+)">/g)]
          .map(([, language]) => language).sort();
        const expectedSocialLocales = Object.keys(group).filter((language) => language !== locale)
          .map((language) => expected[language].og).sort();
        assert.deepEqual(socialLocales, expectedSocialLocales, path);
        checkLanguageSwitchers(html, group, locale, path);
        const website = structuredNodes(html).find((node) => node['@type'] === 'WebSite');
        assert.deepEqual(website?.inLanguage, ['pt-BR', 'en', 'es'], path);
      }
    }

    const about = readPage(directory, '/sobre/');
    assert.doesNotMatch(about, /rel="alternate"|og:locale:alternate|data-language-switcher/);
    const notFound = readFileSync(join(directory, 'dist', '404.html'), 'utf8');
    includes(notFound, '<meta name="robots" content="noindex,follow">', '/404.html');
    assert.doesNotMatch(notFound, /rel="canonical"|rel="alternate"|og:url|og:locale:alternate|data-language-switcher/);
    assert.ok(!readdirSync(join(directory, 'dist', 'en')).includes('about-the-test'));
    includes(readPage(directory, '/ipca/'), expected['pt-BR'].value, '/ipca/');

    for (const [locale, { home, category, indicator, article }] of Object.entries(translations)) {
      const homeHtml = readPage(directory, home.path);
      const categoryHtml = readPage(directory, category.path);
      const indicatorHtml = readPage(directory, indicator.path);
      const articleHtml = readPage(directory, article.path);
      for (const [content, html] of [[home, homeHtml], [category, categoryHtml], [indicator, indicatorHtml], [article, articleHtml]]) {
        const { title, description } = content.meta;
        const socialTitle = content.kind === 'article' ? content.title : title;
        includes(html, `<title>${title}</title>`, content.path);
        includes(html, `<meta name="description" content="${description}">`, content.path);
        includes(html, `<meta property="og:title" content="${socialTitle}">`, content.path);
        includes(html, `<meta property="og:description" content="${description}">`, content.path);
        includes(html, `<meta name="twitter:title" content="${socialTitle}">`, content.path);
        includes(html, `<meta name="twitter:description" content="${description}">`, content.path);
        includes(html, '<meta name="twitter:card" content="summary">', content.path);
      }

      const { value, date, month, unit, producer, fallbackIndicatorName, inPortuguese } = expected[locale];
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
      includes(main(indicatorHtml), producer, indicator.path);
      assert.ok(hasLink(main(indicatorHtml).replaceAll('&amp;', '&'), ipcaSourceUrl), indicator.path);
      assert.doesNotMatch(main(indicatorHtml), /src="\/charts\/ipca-|Leitura da série de prova/);
      if (locale === 'en') {
        includes(main(indicatorHtml), 'src="/charts/en/ipca-2026.png" alt="IPCA by month this year"', indicator.path);
        includes(main(indicatorHtml), 'src="/charts/en/ipca-history.png" alt="IPCA historical series"', indicator.path);
      } else {
        assert.doesNotMatch(main(indicatorHtml), /src="\/charts\//);
      }
      includes(main(articleHtml), article.title, article.path);
      includes(main(articleHtml), article.body, article.path);
      includes(main(articleHtml), `datetime="${publishedDate}">${date}</time>`, article.path);
      includes(main(articleHtml), `datetime="2026-10">${month}</time>`, article.path);
      includes(main(articleHtml), 'href="/sobre/" hreflang="pt-BR">Indicadores Econômicos Hoje</a>', article.path);
      assert.ok(!main(articleHtml).includes(originalArticleBody), article.path);
      assert.ok(hasLink(homeHtml, category.path), home.path);
      assert.ok(hasLink(main(categoryHtml), indicator.path), category.path);
      assert.ok(hasLink(main(indicatorHtml), article.path), indicator.path);
      includes(main(articleHtml), `href="${indicator.path}#artigos-relacionados"`, article.path);
      for (const [content, html] of [[category, categoryHtml], [indicator, indicatorHtml], [article, articleHtml]]) {
        includes(main(html), `href="/artigos/${fallbackArticle.id}/" hreflang="pt-BR"`, content.path);
        includes(main(html), `lang="pt-BR">${fallbackArticle.title}</span>`, content.path);
        includes(main(html), `(${inPortuguese})`, content.path);
      }
      for (const [content, html] of [[category, categoryHtml], [indicator, indicatorHtml]]) {
        includes(main(html), `href="/${fallbackIndicator.slug}/" hreflang="pt-BR"`, content.path);
        includes(main(html), fallbackIndicatorName, content.path);
      }
      assert.match(homeHtml, /href="\/sobre\/" hreflang="pt-BR"/, home.path);

      for (const [type, content, html] of [['WebPage', home, homeHtml], ['CollectionPage', category, categoryHtml]]) {
        const node = structuredNodes(html).find((entry) => entry['@type'] === type);
        assert.equal(node?.inLanguage, locale, content.path);
        assert.equal(node.url, origin + content.path);
        assert.equal(node.name, content.title ?? content.label);
        assert.equal(node.description, content.meta.description);
      }
      const categoryNode = structuredNodes(categoryHtml).find((node) => node['@type'] === 'CollectionPage');
      assert.deepEqual(categoryNode.mainEntity?.itemListElement, [{
        '@type': 'ListItem', position: 1, name: indicator.name, item: origin + indicator.path,
      }, {
        '@type': 'ListItem', position: 2, name: fallbackIndicatorName, item: origin + `/${fallbackIndicator.slug}/`,
      }]);
      const dataset = structuredNodes(indicatorHtml).find((node) => node['@type'] === 'Dataset');
      assert.equal(dataset?.inLanguage, locale, indicator.path);
      assert.equal(dataset.url, origin + indicator.path);
      assert.equal(dataset.name, indicator.name);
      assert.equal(dataset.description, indicator.shortDescription);
      assert.equal(dataset.creator?.name, producer);
      assert.equal(dataset.creator?.url, 'https://www.ibge.gov.br/');
      assert.equal(dataset.provider?.name, indicator.sourceName);
      assert.equal(dataset.isBasedOn, ipcaSourceUrl);
      assert.equal(dataset.temporalCoverage, '2026-10/2026-10');
      assert.equal(dataset.variableMeasured?.unitText, unit);

      const articleNodes = structuredNodes(articleHtml);
      const articleNode = articleNodes.find((node) => node['@type'] === 'Article');
      assert.equal(articleNode?.inLanguage, locale, article.path);
      assert.equal(articleNode.url, origin + article.path);
      assert.equal(articleNode.headline, article.title);
      assert.equal(articleNode.datePublished, publishedDate);
      assert.equal(articleNode.articleSection, category.label);
      assert.equal(articleNode.author?.name, 'Indicadores Econômicos Hoje');
      assert.equal(articleNode.author?.url, origin + '/sobre/');
      assert.equal(articleNode.about?.identifier, indicator.code);
      assert.equal(articleNode.isPartOf?.issueNumber, '2026-10');
      const webPage = articleNodes.find((node) => node['@type'] === 'WebPage');
      const breadcrumb = articleNodes.find((node) => node['@type'] === 'BreadcrumbList');
      assert.equal(webPage.mainEntity?.['@id'], articleNode['@id']);
      assert.equal(webPage.breadcrumb?.['@id'], breadcrumb['@id']);
      assert.deepEqual(breadcrumb.itemListElement.map(({ item }) => item), [home.path, '/artigos/', article.path].map((path) => origin + path));
      assert.doesNotMatch(articleHtml, /property="og:image"|name="twitter:image"/);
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
