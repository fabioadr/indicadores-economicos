import type { LocalizedContent, ReviewedLocalizedContent } from './localized-content';
import { publishedPageTranslations } from './localized-publication.ts';

export const locales = ['pt-BR', 'en', 'es'] as const;
export type Locale = typeof locales[number];
export const defaultLocale: Locale = 'pt-BR';

export const localeInfo = {
  'pt-BR': { name: 'Português', og: 'pt_BR', languageMenu: 'Idioma' },
  en: { name: 'English', og: 'en_US', languageMenu: 'Language' },
  es: { name: 'Español', og: 'es_ES', languageMenu: 'Idioma' },
} as const;

export function localeFromPath(path: string): Locale {
  const prefix = path.split('/')[1];
  return locales.find((locale) => locale === prefix) ?? defaultLocale;
}

/** Accept only canonical internal paths, never external URLs or encoded separators. */
export function localizedPath(path: string, locale: Locale): string {
  if (!path.endsWith('/') || !/^\/(?:[a-zA-Z0-9_-]+\/)*$/.test(path)) {
    throw new Error(`Invalid canonical path: ${path}`);
  }
  if (localeFromPath(path) !== defaultLocale || path.startsWith(`/${defaultLocale}/`)) {
    throw new Error(`Expected an unprefixed path: ${path}`);
  }
  return locale === defaultLocale ? path : `/${locale}${path}`;
}

export type PageTranslations = Partial<Record<Locale, string>>;
export type PageAlternate = { locale: Locale; path: string };

/** Register only reviewed, generated pages. No inferred slug or language fallback. */
export const translatedPages: readonly PageTranslations[] = publishedPageTranslations;

export function indexTranslations(
  pages: readonly PageTranslations[] = translatedPages,
): ReadonlyMap<string, readonly PageAlternate[]> {
  const index = new Map<string, readonly PageAlternate[]>();
  for (const page of pages) {
    for (const locale of Object.keys(page)) {
      if (!locales.some((supported) => supported === locale)) {
        throw new Error(`Unsupported translation locale: ${locale}`);
      }
    }
    const alternates = locales.flatMap((locale) => {
      const path = page[locale];
      if (path === undefined) return [];
      const unprefixed = locale === defaultLocale ? path : path.slice(locale.length + 1);
      if (localizedPath(unprefixed, locale) !== path) {
        throw new Error(`Invalid ${locale} translation path: ${path}`);
      }
      return [{ locale, path }];
    });
    if (alternates.length < 2) {
      throw new Error(`Expected at least two versions per translation group: ${JSON.stringify(page)}`);
    }
    for (const { path } of alternates) {
      if (index.has(path)) throw new Error(`Duplicate translation path: ${path}`);
      index.set(path, alternates);
    }
  }
  return index;
}

const translationsByPath = indexTranslations();

export function pageAlternates(
  path: string,
  pages?: readonly PageTranslations[],
): readonly PageAlternate[] {
  return (pages ? indexTranslations(pages) : translationsByPath).get(path) ?? [];
}

export function navigationPath(path: string, locale: Locale): string {
  return pageAlternates(path).find((entry) => entry.locale === locale)?.path ?? path;
}

function isReviewed(content: LocalizedContent | undefined): content is ReviewedLocalizedContent {
  return content?.review.status === 'reviewed';
}

export function selectPublishedLocalizedContent(
  reviewed: readonly LocalizedContent[],
  groups: readonly PageTranslations[] = translatedPages,
): ReviewedLocalizedContent[] {
  const enabled = indexTranslations(groups);
  const candidatesByPath = new Map<string, LocalizedContent>();
  for (const candidate of reviewed) {
    if (!enabled.has(candidate.path)) continue;
    if (candidatesByPath.has(candidate.path)) {
      throw new Error(`Duplicate localized content for enabled path: ${candidate.path}`);
    }
    candidatesByPath.set(candidate.path, candidate);
  }

  const selected: ReviewedLocalizedContent[] = [];
  for (const [path, alternates] of enabled) {
    const locale = localeFromPath(path);
    if (locale === defaultLocale) continue;
    const original = alternates.find((alternate) => alternate.locale === defaultLocale);
    if (!original) throw new Error(`Expected a Portuguese original for enabled path: ${path}`);

    const content = candidatesByPath.get(path);
    if (!isReviewed(content)) throw new Error(`No reviewed localized content for enabled path: ${path}`);
    if (content.locale !== locale || content.originalPath !== original.path) {
      throw new Error(
        `Localized content for ${path} must have locale ${locale} and original path ${original.path}`
        + ` (found ${content.locale} and ${content.originalPath})`,
      );
    }
    selected.push(content);
  }
  return selected;
}
