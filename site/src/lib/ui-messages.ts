import type { Locale } from './i18n';

export const uiMessages = {
  'pt-BR': {
    periodFilter: {
      label: 'Filtrar período da tabela histórica',
      months12: '12 meses', months24: '24 meses', years5: '5 anos', years10: '10 anos', all: 'Tudo',
    },
  },
  en: {
    periodFilter: {
      label: 'Filter historical table period',
      months12: '12 months', months24: '24 months', years5: '5 years', years10: '10 years', all: 'All',
    },
  },
  es: {
    periodFilter: {
      label: 'Filtrar período de la tabla histórica',
      months12: '12 meses', months24: '24 meses', years5: '5 años', years10: '10 años', all: 'Todo',
    },
  },
} satisfies Record<Locale, { periodFilter: Record<'label' | 'months12' | 'months24' | 'years5' | 'years10' | 'all', string> }>;
