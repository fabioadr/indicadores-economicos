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
