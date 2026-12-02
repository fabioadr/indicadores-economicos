import assert from 'node:assert/strict';
import { registerHooks } from 'node:module';
import { extname } from 'node:path';
import { test } from 'node:test';

const lib = new URL('../src/lib/', import.meta.url).href;
const hooks = registerHooks({
  resolve(specifier, context, nextResolve) {
    if (context.parentURL?.startsWith(lib) && specifier.startsWith('./') && !extname(specifier)) {
      return nextResolve(`${specifier}.ts`, context);
    }
    return nextResolve(specifier, context);
  },
});
const { indexTranslations, localizedPath, localeFromPath, navigationPath, pageAlternates } = await import('../src/lib/i18n.ts');
const format = await import('../src/lib/format.ts');
const { mayBePartialMonthlyRate } = await import('../src/lib/indicator-messages.ts');
hooks.deregister();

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

test('partial month warning is limited to relevant monthly rate observations', () => {
  const current = { code: 'CDI', frequency: 'monthly', last_collected_at: '2026-12-02T10:00:00Z', latest: { reference_date: '2026-12-01' } };
  assert.equal(mayBePartialMonthlyRate(current), true);
  assert.equal(mayBePartialMonthlyRate({ ...current, code: 'IPCA' }), false);
  assert.equal(mayBePartialMonthlyRate({ ...current, last_collected_at: '2027-01-02T10:00:00Z' }), false);
  assert.equal(mayBePartialMonthlyRate({ ...current, last_collected_at: null }), false);
});
