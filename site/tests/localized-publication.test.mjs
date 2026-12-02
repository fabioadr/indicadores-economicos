import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  pageAlternates,
  selectPublishedLocalizedContent,
  translatedPages,
} from '../src/lib/i18n.ts';
import { publishedPageTranslations } from '../src/lib/localized-publication.ts';

const english = {
  kind: 'page',
  page: 'about',
  locale: 'en',
  path: '/en/about/',
  originalPath: '/sobre/',
  title: 'About',
  body: 'Economic data for Brazil.',
  meta: { title: 'About', description: 'Economic data for Brazil.' },
  review: { status: 'reviewed', by: 'Fixture editor', date: '2026-12-02' },
};
const spanish = {
  ...english,
  locale: 'es',
  path: '/es/acerca-de/',
  title: 'Acerca de',
  body: 'Datos económicos de Brasil.',
  meta: { title: 'Acerca de', description: 'Datos económicos de Brasil.' },
};
const englishGroup = { 'pt-BR': english.originalPath, en: english.path };

test('routing and alternates share the publication manifest', () => {
  assert.equal(translatedPages, publishedPageTranslations);
  assert.deepEqual(selectPublishedLocalizedContent([english, spanish], []), []);
  assert.deepEqual(pageAlternates(english.path, []), []);
});

test('selects only reviewed entries explicitly enabled in the same translation group', () => {
  assert.deepEqual(selectPublishedLocalizedContent([spanish, english], [englishGroup]), [english]);
  const groups = [{ ...englishGroup, es: spanish.path }];
  assert.deepEqual(selectPublishedLocalizedContent([spanish, english], groups), [english, spanish]);
  assert.deepEqual(pageAlternates(english.path, groups), [
    { locale: 'pt-BR', path: english.originalPath },
    { locale: 'en', path: english.path },
    { locale: 'es', path: spanish.path },
  ]);
});

test('fails publication when an enabled path is missing, moved, or a draft', () => {
  const draft = { ...english, review: { status: 'draft' } };
  for (const candidates of [[], [{ ...english, path: '/en/about-us/' }], [draft]]) {
    assert.throws(
      () => selectPublishedLocalizedContent(candidates, [englishGroup]),
      /No reviewed localized content for enabled path: \/en\/about\//,
    );
  }
});

test('fails publication when an enabled candidate has the wrong locale or original', () => {
  for (const candidate of [{ ...english, locale: 'es' }, { ...english, originalPath: '/contato/' }]) {
    assert.throws(
      () => selectPublishedLocalizedContent([candidate], [englishGroup]),
      /must have locale en and original path \/sobre\//,
    );
  }
});

test('rejects groups without a Portuguese original and paths with conflicting registrations', () => {
  assert.throws(
    () => selectPublishedLocalizedContent([english, spanish], [{ en: english.path, es: spanish.path }]),
    /Expected a Portuguese original/,
  );
  for (const conflictingGroup of [
    { 'pt-BR': '/other/', en: english.path },
    { 'pt-BR': english.originalPath, es: spanish.path },
  ]) {
    assert.throws(
      () => selectPublishedLocalizedContent([english, spanish], [englishGroup, conflictingGroup]),
      /Duplicate translation path/,
    );
  }
  assert.throws(
    () => selectPublishedLocalizedContent([english, { ...english }], [englishGroup]),
    /Duplicate localized content for enabled path/,
  );
});
