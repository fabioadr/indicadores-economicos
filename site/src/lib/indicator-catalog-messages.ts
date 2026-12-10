import type { IndicatorSummary } from './data';
import type { Locale } from './i18n';

type TranslatedNames = Record<Exclude<Locale, 'pt-BR'>, string>;

const indicatorNames = new Map<string, TranslatedNames>([
  ['CDI', {
    en: 'Monthly DI rate (CDI)',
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
    en: 'Extended National Consumer Price Index',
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
    en: 'Effective Selic rate (annualized)',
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

export function catalogIndicatorName(entry: Pick<IndicatorSummary, 'code' | 'name'>, locale: Locale): string {
  if (locale === 'pt-BR') return entry.name;

  const names = indicatorNames.get(entry.code);
  if (!names) throw new Error(`Missing ${locale} catalog name for ${entry.code}`);
  return names[locale];
}
