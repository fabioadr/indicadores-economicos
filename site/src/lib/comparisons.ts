import type { Group, GroupLatestEntry, IndicatorUnit } from './data';
import { formatPercent, formatValue } from './format';
import { defaultLocale, localeFromPath, navigationPath, type Locale } from './i18n';
import type { ReviewedLocalizedContent } from './localized-content';

export function comparisonCards(
  locale: Locale,
  groups: readonly Group[],
  translations: readonly ReviewedLocalizedContent[] = [],
) {
  const byPath = new Map(translations.flatMap((entry) =>
    entry.kind === 'comparison' && entry.locale === locale ? [[entry.path, entry] as const] : [],
  ));
  return groups.map((group) => {
    const href = navigationPath(`/comparar/${group.slug}/`, locale);
    const language = localeFromPath(href);
    const translated = byPath.get(href);
    if (language !== defaultLocale && !translated) throw new Error(`Missing translation for ${href}`);
    return {
      href,
      language: language === locale ? undefined : language,
      title: translated?.title ?? group.title,
      description: translated?.description ?? (locale === defaultLocale ? group.description : undefined),
      chart: language === locale ? comparisonChart(group, locale) : undefined,
    };
  });
}

export function comparisonChart(group: Group, locale: Locale): string | undefined {
  if (locale === defaultLocale) return group.chart;
  return locale === 'en' ? group.localized_charts?.en : undefined;
}

export function formatComparisonValue(
  entry: GroupLatestEntry | undefined,
  metric: string,
  unit: IndicatorUnit | undefined,
  locale: Locale,
): string {
  switch (metric) {
    case 'last_12m':
    case 'last_24m':
    case 'ytd':
    case 'since_inception':
      return formatPercent(entry?.[metric], 2, locale);
    default:
      return formatValue(entry?.value, unit, 2, locale);
  }
}
