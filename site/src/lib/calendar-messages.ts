import type { CalendarEntry } from './data';
import type { Locale } from './i18n';

const ptBR = {
  eyebrow: 'Calendário',
  title: 'Calendário de divulgação',
  intro: 'Próximas datas previstas de divulgação de cada indicador. As datas do IBGE (IPCA, INPC, IPCA-15) vêm do calendário oficial; as demais são estimadas a partir do histórico de publicação e podem variar alguns dias.',
  columns: {
    date: 'Próxima divulgação',
    indicator: 'Indicador',
    category: 'Categoria',
    reference: 'Referência',
    source: 'Fonte',
  },
  source: { official: 'IBGE (oficial)', estimated: 'Estimativa' },
  empty: 'Sem datas disponíveis no momento.',
};

export const calendarMessages = {
  'pt-BR': ptBR,
  en: {
    eyebrow: 'Calendar',
    title: 'Release calendar',
    intro: 'Upcoming release dates for each indicator. IBGE dates (IPCA, INPC and IPCA-15) come from its official calendar. Other dates are estimated from past releases and may vary by a few days.',
    columns: {
      date: 'Next release',
      indicator: 'Indicator',
      category: 'Category',
      reference: 'Reference period',
      source: 'Source',
    },
    source: { official: 'IBGE (official)', estimated: 'Estimate' },
    empty: 'No release dates are currently available.',
  },
  es: {
    eyebrow: 'Calendario',
    title: 'Calendario de publicación',
    intro: 'Próximas fechas de publicación de cada indicador. Las fechas del IBGE (IPCA, INPC e IPCA-15) proceden de su calendario oficial. Las demás se estiman a partir de publicaciones anteriores y pueden variar unos días.',
    columns: {
      date: 'Próxima publicación',
      indicator: 'Indicador',
      category: 'Categoría',
      reference: 'Período de referencia',
      source: 'Fuente',
    },
    source: { official: 'IBGE (oficial)', estimated: 'Estimación' },
    empty: 'Por el momento no hay fechas de publicación disponibles.',
  },
} satisfies Record<Locale, typeof ptBR>;

type TranslatedNames = Record<Exclude<Locale, 'pt-BR'>, string>;

const indicatorNames = new Map<string, TranslatedNames>([
  ['CDI', {
    en: 'Interbank Deposit Certificate',
    es: 'Certificado de Depósito Interbancario',
  }],
  ['FINIMOB', {
    en: 'New home loans to individuals',
    es: 'Nuevos créditos inmobiliarios a personas físicas',
  }],
  ['FINISAL', {
    en: 'Outstanding home loans to individuals at regulated rates',
    es: 'Saldo de créditos inmobiliarios a personas físicas a tasas reguladas',
  }],
  ['IGPDI', {
    en: 'IGP-DI – General Price Index (Domestic Supply)',
    es: 'IGP-DI – Índice General de Precios (Disponibilidad Interna)',
  }],
  ['IGPM', {
    en: 'IGP-M – General Market Price Index',
    es: 'IGP-M – Índice General de Precios del Mercado',
  }],
  ['INCCM', {
    en: 'INCC-M – National Construction Cost Index (Market)',
    es: 'INCC-M – Índice Nacional del Costo de la Construcción (Mercado)',
  }],
  ['INPC', {
    en: 'National Consumer Price Index',
    es: 'Índice Nacional de Precios al Consumidor',
  }],
  ['IPCA', {
    en: 'Broad National Consumer Price Index',
    es: 'Índice Nacional Amplio de Precios al Consumidor',
  }],
  ['IPCA15', {
    en: 'IPCA-15 – Mid-month Broad Consumer Price Index',
    es: 'IPCA-15 – Índice Amplio de Precios al Consumidor de mediados de mes',
  }],
  ['IVGR', {
    en: 'IVG-R – Residential Property Collateral Value Index',
    es: 'IVG-R – Índice del Valor de Garantía de Inmuebles Residenciales',
  }],
  ['POUPREN', {
    en: 'Savings account returns (deposits from May 4, 2012)',
    es: 'Rentabilidad del ahorro (depósitos desde el 4 de mayo de 2012)',
  }],
  ['POUPSAL', {
    en: 'Savings deposit balance (SBPE and rural savings)',
    es: 'Saldo de depósitos de ahorro (SBPE y ahorro rural)',
  }],
  ['SALMIN', {
    en: 'Minimum wage',
    es: 'Salario mínimo',
  }],
  ['SELIC', {
    en: 'Selic benchmark interest rate (annualized)',
    es: 'Tasa de interés de referencia Selic (anualizada)',
  }],
  ['SELICAC', {
    en: 'Cumulative monthly Selic rate',
    es: 'Tasa Selic acumulada en el mes',
  }],
  ['TR', {
    en: 'Reference Rate',
    es: 'Tasa de Referencia',
  }],
]);

export function calendarIndicatorName(entry: Pick<CalendarEntry, 'code' | 'name'>, locale: Locale): string {
  if (locale === 'pt-BR') return entry.name;

  const names = indicatorNames.get(entry.code);
  if (!names) throw new Error(`Missing ${locale} calendar name for ${entry.code}`);
  return names[locale];
}
