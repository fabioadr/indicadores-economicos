import { defaultLocale, type Locale } from './i18n';

const ptBR = {
  card: {
    nextRelease: 'Próxima:',
    estimated: ' (est.)',
  },
  hero: {
    today: (name: string) => `${name} hoje`,
    latestHeading: (name: string) => `Último valor de ${name}`,
    mayBePartial: 'O valor do mês pode ser parcial.',
    latest: (date: string) => `Último valor — ${date}`,
    yearToDate: 'Acumulado no ano',
    updated: 'Atualizado em',
    nextRelease: 'Próxima divulgação',
    estimated: ' (estimativa)',
  },
  table: {
    history: 'Tabela histórica',
    selectYear: 'Selecione um ano para abrir',
    expand: '+ ver mês a mês',
    collapse: '– recolher',
    year: (year: number) => `Tabela ${year}`,
    monthly: 'Mensal',
    values: (code: string, year: number) => `Valores de ${code} em ${year}`,
    month: 'Mês',
    value: 'Valor',
    effectivePeriods: 'Histórico por vigência',
    effectivePeriodsHint: 'Uma linha por valor, não mês a mês',
    effectivePeriodsCaption: (name: string) => `Vigências de ${name}`,
    from: 'De',
    to: 'Até',
    change: 'Variação',
    inEffect: 'em vigor',
  },
  wage: {
    currentValue: 'Valor vigente',
    monthly: 'Mensal',
    daily: 'Diário',
    hourly: 'Por hora',
    dayBasis: (days: number) => `base ${days} dias`,
    hourBasis: (hours: number) => `base ${hours} horas`,
    adjustment: 'Reajuste do último degrau',
    previousValue: (value: string) => `sobre ${value}`,
  },
  yearToDateShort: 'Acum. ano',
  months12: '12 meses',
  months24: '24 meses',
  chartUnavailable: 'O gráfico não está disponível em português.',
};

export const indicatorMessages = {
  'pt-BR': ptBR,
  en: {
    card: {
      nextRelease: 'Next release:',
      estimated: ' (est.)',
    },
    hero: {
      today: (name: string) => `${name} today`,
      latestHeading: (name: string) => `Latest ${name} value`,
      mayBePartial: 'The value for this month may be partial.',
      latest: (date: string) => `Latest value — ${date}`,
      yearToDate: 'Year to date',
      updated: 'Updated on',
      nextRelease: 'Next release',
      estimated: ' (estimated)',
    },
    table: {
      history: 'Historical data',
      selectYear: 'Select a year to expand',
      expand: '+ show monthly values',
      collapse: '– collapse',
      year: (year: number) => `${year} data`,
      monthly: 'Monthly',
      values: (code: string, year: number) => `${code} values in ${year}`,
      month: 'Month',
      value: 'Value',
      effectivePeriods: 'History by effective period',
      effectivePeriodsHint: 'One row per effective value',
      effectivePeriodsCaption: (name: string) => `Effective periods for ${name}`,
      from: 'From',
      to: 'To',
      change: 'Change',
      inEffect: 'in effect',
    },
    wage: {
      currentValue: 'Current rate',
      monthly: 'Monthly',
      daily: 'Daily',
      hourly: 'Hourly',
      dayBasis: (days: number) => `based on ${days} days`,
      hourBasis: (hours: number) => `based on ${hours} hours`,
      adjustment: 'Latest adjustment',
      previousValue: (value: string) => `from ${value}`,
    },
    yearToDateShort: 'YTD',
    months12: '12 months',
    months24: '24 months',
    chartUnavailable: 'The chart is unavailable in English.',
  },
  es: {
    card: {
      nextRelease: 'Próxima publicación:',
      estimated: ' (est.)',
    },
    hero: {
      today: (name: string) => `${name} hoy`,
      latestHeading: (name: string) => `Último valor de ${name}`,
      mayBePartial: 'El valor del mes puede ser parcial.',
      latest: (date: string) => `Último valor — ${date}`,
      yearToDate: 'Acumulado del año',
      updated: 'Actualizado el',
      nextRelease: 'Próxima publicación',
      estimated: ' (estimación)',
    },
    table: {
      history: 'Tabla histórica',
      selectYear: 'Selecciona un año para desplegar',
      expand: '+ ver mes a mes',
      collapse: '– contraer',
      year: (year: number) => `Datos de ${year}`,
      monthly: 'Mensual',
      values: (code: string, year: number) => `Valores de ${code} en ${year}`,
      month: 'Mes',
      value: 'Valor',
      effectivePeriods: 'Historial por período de vigencia',
      effectivePeriodsHint: 'Una fila por valor vigente',
      effectivePeriodsCaption: (name: string) => `Períodos de vigencia de ${name}`,
      from: 'Desde',
      to: 'Hasta',
      change: 'Variación',
      inEffect: 'en vigor',
    },
    wage: {
      currentValue: 'Valor vigente',
      monthly: 'Mensual',
      daily: 'Diario',
      hourly: 'Por hora',
      dayBasis: (days: number) => `sobre la base de ${days} días`,
      hourBasis: (hours: number) => `sobre la base de ${hours} horas`,
      adjustment: 'Último ajuste',
      previousValue: (value: string) => `desde ${value}`,
    },
    yearToDateShort: 'Acum. año',
    months12: '12 meses',
    months24: '24 meses',
    chartUnavailable: 'El gráfico no está disponible en español.',
  },
} satisfies Record<Locale, typeof ptBR>;

export function indicatorText(
  locale: Locale,
  code: string,
  field: 'name' | 'shortDescription',
  original: string,
  translation: string | undefined,
): string {
  if (locale === defaultLocale) return original;
  if (!translation?.trim()) {
    throw new Error(`Missing ${locale} translation for indicator ${code}: ${field}`);
  }
  return translation;
}

export function mayBePartialMonthlyRate(indicator: {
  code: string;
  frequency: string;
  last_collected_at: string | null;
  latest: { reference_date: string };
}): boolean {
  return ['CDI', 'SELIC', 'SELICAC'].includes(indicator.code)
    && indicator.frequency === 'monthly'
    && indicator.last_collected_at?.slice(0, 7) === indicator.latest.reference_date.slice(0, 7);
}
