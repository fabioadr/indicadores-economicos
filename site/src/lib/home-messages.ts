import type { Locale } from './i18n';

const ptBR = {
  eyebrow: 'Indicadores',
  summary: 'Resumo dos indicadores',
  indicator: 'Indicador',
  reference: 'Referência',
  latest: 'Último',
  category: 'Ver categoria',
  portugueseDestination: '',
};

export const homeMessages = {
  'pt-BR': ptBR,
  en: {
    eyebrow: 'Indicators',
    summary: 'Indicator summary',
    indicator: 'Indicator',
    reference: 'Reference period',
    latest: 'Latest',
    category: 'View category',
    portugueseDestination: 'in Portuguese',
  },
  es: {
    eyebrow: 'Indicadores',
    summary: 'Resumen de los indicadores',
    indicator: 'Indicador',
    reference: 'Período de referencia',
    latest: 'Último',
    category: 'Ver categoría',
    portugueseDestination: 'en portugués',
  },
} satisfies Record<Locale, typeof ptBR>;
