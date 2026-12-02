import { defaultLocale, type Locale } from './i18n';
import type { CategoryKey, IndicatorUnit, IndicatorValue } from './data';

const MONTHS_PT = [
  'janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho',
  'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro',
];

const MONTHS_PT_SHORT = [
  'jan', 'fev', 'mar', 'abr', 'mai', 'jun',
  'jul', 'ago', 'set', 'out', 'nov', 'dez',
];

function parseISO(iso: string): { year: number; month: number; day: number } {
  const [y, m, d] = iso.slice(0, 10).split('-').map(Number);
  return { year: y, month: m, day: d };
}

export function formatPercent(n: number | null | undefined, fractionDigits = 2, locale: Locale = defaultLocale): string {
  if (n === null || n === undefined || Number.isNaN(n)) return '—';
  return `${n.toLocaleString(locale, {
    minimumFractionDigits: fractionDigits,
    maximumFractionDigits: fractionDigits,
  })}%`;
}

/**
 * Formata o valor absoluto conforme a unidade do indicador.
 * `brl` é reais com 2 casas; `brl_millions` usa escala milhão → bi → tri;
 * `index` com 2 casas; demais (incl. percent) delegam a formatPercent.
 */
export function formatValue(
  n: number | null | undefined,
  unit: IndicatorUnit = 'percent',
  fractionDigits = 2,
  locale: Locale = defaultLocale,
): string {
  if (n === null || n === undefined || Number.isNaN(n)) return '—';

  if (unit === 'brl_millions') {
    // Valor persistido em R$ milhões. Escala: mi / bi / tri.
    const abs = Math.abs(n);
    if (abs >= 1_000_000) {
      return `R$ ${(n / 1_000_000).toLocaleString(locale, {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2,
      })} ${locale === 'en' ? 'trillion' : locale === 'es' ? 'billones' : 'tri'}`;
    }
    if (abs >= 1_000) {
      return `R$ ${(n / 1_000).toLocaleString(locale, {
        minimumFractionDigits: 1,
        maximumFractionDigits: 1,
      })} ${locale === 'en' ? 'billion' : locale === 'es' ? 'mil millones' : 'bi'}`;
    }
    return `R$ ${n.toLocaleString(locale, {
      minimumFractionDigits: 1,
      maximumFractionDigits: 1,
    })} ${locale === 'en' ? 'million' : locale === 'es' ? 'millones' : 'mi'}`;
  }

  if (unit === 'brl') {
    return `R$ ${n.toLocaleString(locale, {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    })}`;
  }

  if (unit === 'index') {
    return n.toLocaleString(locale, {
      minimumFractionDigits: fractionDigits,
      maximumFractionDigits: fractionDigits,
    });
  }

  if (unit === 'raw') {
    return n.toLocaleString(locale, {
      minimumFractionDigits: fractionDigits,
      maximumFractionDigits: fractionDigits,
    });
  }

  return formatPercent(n, fractionDigits, locale);
}

export function isLevelUnit(unit: IndicatorUnit | undefined): boolean {
  return unit === 'brl' || unit === 'brl_millions' || unit === 'index';
}

export function formatMonthYear(iso: string, locale: Locale = defaultLocale): string {
  const { year, month } = parseISO(iso);
  if (locale !== defaultLocale) return localizedDate(iso, locale, { month: 'long', year: 'numeric' });
  return `${MONTHS_PT[month - 1]}/${year}`;
}

export function formatMonthShort(iso: string, locale: Locale = defaultLocale): string {
  const { month } = parseISO(iso);
  if (locale !== defaultLocale) return localizedDate(iso, locale, { month: 'short' });
  return MONTHS_PT_SHORT[month - 1];
}

export function formatDateLong(iso: string, locale: Locale = defaultLocale): string {
  const { year, month, day } = parseISO(iso);
  if (locale !== defaultLocale) return localizedDate(iso, locale, { dateStyle: 'long' });
  return `${day} de ${MONTHS_PT[month - 1]} de ${year}`;
}

export function formatDateShort(iso: string, locale: Locale = defaultLocale): string {
  const { year, month, day } = parseISO(iso);
  if (locale !== defaultLocale) return localizedDate(iso, locale, { year: 'numeric', month: '2-digit', day: '2-digit' });
  const pad = (n: number) => String(n).padStart(2, '0');
  return `${pad(day)}/${pad(month)}/${year}`;
}

export function yearOf(iso: string): number {
  return parseISO(iso).year;
}

export function monthOf(iso: string): number {
  return parseISO(iso).month;
}

const CATEGORY_LABEL: Record<CategoryKey, string> = {
  inflacao: 'Inflação',
  juros: 'Juros',
  correcao_monetaria: 'Correção Monetária',
  construcao_civil: 'Construção Civil',
  poupanca: 'Poupança',
  mercado_imobiliario: 'Mercado Imobiliário',
  trabalho: 'Trabalho',
};

const CATEGORY_SLUG: Record<CategoryKey, string> = {
  inflacao: 'inflacao',
  juros: 'juros',
  correcao_monetaria: 'correcao-monetaria',
  construcao_civil: 'construcao-civil',
  poupanca: 'poupanca',
  mercado_imobiliario: 'mercado-imobiliario',
  trabalho: 'trabalho',
};

const SLUG_TO_CATEGORY: Record<string, CategoryKey> = {
  'inflacao': 'inflacao',
  'juros': 'juros',
  'correcao-monetaria': 'correcao_monetaria',
  'construcao-civil': 'construcao_civil',
  'poupanca': 'poupanca',
  'mercado-imobiliario': 'mercado_imobiliario',
  'trabalho': 'trabalho',
};

export function categoryLabel(key: CategoryKey): string {
  return CATEGORY_LABEL[key];
}

export function categorySlug(key: CategoryKey): string {
  return CATEGORY_SLUG[key];
}

export function categoryFromSlug(slug: string): CategoryKey | undefined {
  return SLUG_TO_CATEGORY[slug];
}

/**
 * Reduz uma série diária para um valor por mês (último dia do mês com dado).
 * Para séries mensais, retorna os pontos como vieram (já são mensais).
 */
export function reduceToMonthly(values: IndicatorValue[]): IndicatorValue[] {
  if (values.length === 0) return values;
  const byMonth = new Map<string, IndicatorValue>();
  for (const v of values) {
    const { year, month } = parseISO(v.reference_date);
    const key = `${year}-${String(month).padStart(2, '0')}`;
    const prev = byMonth.get(key);
    if (!prev || v.reference_date > prev.reference_date) {
      byMonth.set(key, v);
    }
  }
  return Array.from(byMonth.values()).sort((a, b) =>
    a.reference_date.localeCompare(b.reference_date)
  );
}

export function groupByYearDesc(values: IndicatorValue[]): Array<{ year: number; values: IndicatorValue[] }> {
  const byYear = new Map<number, IndicatorValue[]>();
  for (const v of values) {
    const y = yearOf(v.reference_date);
    if (!byYear.has(y)) byYear.set(y, []);
    byYear.get(y)!.push(v);
  }
  return Array.from(byYear.entries())
    .sort((a, b) => b[0] - a[0])
    .map(([year, vs]) => ({ year, values: vs }));
}

function localizedDate(iso: string, locale: Locale, options: Intl.DateTimeFormatOptions): string {
  const { year, month, day } = parseISO(iso);
  return new Intl.DateTimeFormat(locale, { ...options, timeZone: 'UTC' })
    .format(new Date(Date.UTC(year, month - 1, day)));
}
