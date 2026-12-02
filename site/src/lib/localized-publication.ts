import type { PageTranslations } from './i18n';

type PublishedPageTranslations = PageTranslations & { 'pt-BR': string };

/** Enable a localized route and its alternates together, after editorial review. */
export const publishedPageTranslations: readonly PublishedPageTranslations[] = [];
