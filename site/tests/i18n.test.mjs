import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import ts from 'typescript';

// Load the build-time TypeScript helpers without adding a test runner dependency.
function moduleUrl(path, replacements = {}) {
  let source = readFileSync(new URL(path, import.meta.url), 'utf8');
  for (const [from, to] of Object.entries(replacements)) source = source.replace(from, to);
  const { outputText } = ts.transpileModule(source, {
    compilerOptions: { target: ts.ScriptTarget.ESNext, module: ts.ModuleKind.ESNext },
  });
  return `data:text/javascript;base64,${Buffer.from(outputText).toString('base64')}`;
}
const i18nUrl = moduleUrl('../src/lib/i18n.ts');
const { indexTranslations, localizedPath, localeFromPath, navigationPath, pageAlternates } = await import(i18nUrl);
const format = await import(moduleUrl('../src/lib/format.ts', { "'./i18n'": JSON.stringify(i18nUrl) }));

test('URLs preserve Portuguese and reject unsafe or already prefixed paths', () => {
  assert.equal(localizedPath('/ipca/', 'pt-BR'), '/ipca/');
  assert.equal(localizedPath('/', 'en'), '/en/');
  assert.equal(localizedPath('/inflation/', 'en'), '/en/inflation/');
  for (const path of ['//example.com/', '/a/../', '/en/', '/es/ipca/', '/pt-BR/', '/%2f/', '/a/?x=1', '/a/\n']) {
    assert.throws(() => localizedPath(path, 'en'));
  }
  assert.equal(localeFromPath('/en/selic/'), 'en');
  assert.equal(localeFromPath('/energia/'), 'pt-BR');
});

test('alternates require explicit translations and are reciprocal', () => {
  assert.deepEqual(pageAlternates('/ipca/', []), []);
  const pages = [{ 'pt-BR': '/ipca/', en: '/en/inflation/', es: '/es/inflacion/' }];
  const expected = [
    { locale: 'pt-BR', path: '/ipca/' },
    { locale: 'en', path: '/en/inflation/' },
    { locale: 'es', path: '/es/inflacion/' },
  ];
  for (const { path } of expected) assert.deepEqual(pageAlternates(path, pages), expected);
  assert.deepEqual(pageAlternates('/es/ipca/', pages), []);
  assert.equal(navigationPath('/example-untranslated-route/', 'en'), '/example-untranslated-route/');
});

test('registration rejects unsupported locales, malformed groups and ambiguous routes', () => {
  assert.throws(() => indexTranslations([{ en: '/en/wrong/', es: '/en/otro/' }]), /Invalid es translation path/);
  assert.throws(() => indexTranslations([{ en: '/en/only/' }]), /Expected at least two versions/);
  assert.throws(() => indexTranslations([{ 'pt-BR': '/', en: '/en/', fr: '/fr/' }]), /Unsupported translation locale/);
  assert.throws(() => indexTranslations([
    { 'pt-BR': '/ipca/', en: '/en/inflation/' },
    { 'pt-BR': '/ipca/', es: '/es/inflacion/' },
  ]), /Duplicate translation path/);
});

test('numbers and dates respect locale while retaining Portuguese output', () => {
  assert.equal(format.formatPercent(1234.5), '1.234,50%');
  assert.equal(format.formatPercent(1234.5, 2, 'en'), '1,234.50%');
  assert.equal(format.formatValue(1500, 'brl_millions'), 'R$ 1,5 bi');
  assert.equal(format.formatValue(1500, 'brl_millions', 2, 'en'), 'R$ 1.5 billion');
  assert.equal(format.formatValue(null, 'brl', 2, 'es'), '—');
  assert.equal(format.formatMonthYear('2026-12-01'), 'dezembro/2026');
  assert.equal(format.formatDateLong('2026-12-01', 'en'), 'December 1, 2026');
  assert.equal(format.formatDateShort('2026-12-01', 'en'), '12/01/2026');
  assert.equal(format.formatDateShort('2026-12-01'), '01/12/2026');
});
