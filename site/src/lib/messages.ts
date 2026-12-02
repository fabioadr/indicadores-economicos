import type { CategoryKey } from './data';
import type { Locale } from './i18n';

const ptBR = {
  header: {
    menu: 'Menu principal',
    indicators: 'Indicadores',
    articles: 'Artigos',
    compare: 'Comparar',
    calendar: 'Calendário',
  },
  footer: {
    menu: 'Rodapé',
    about: 'Sobre',
    privacy: 'Política de privacidade',
    contact: 'Contato',
  },
  disclaimer: {
    title: 'Aviso',
    body: 'Os dados apresentados neste site são coletados de fontes públicas oficiais (Banco Central do Brasil, IBGE, FGV) e replicados de forma automatizada. Indicadores Econômicos Hoje não é uma instituição financeira nem fonte primária de dados. Sempre confirme valores na fonte oficial antes de tomar decisões financeiras ou jurídicas.',
  },
  notFound: {
    title: 'Página não encontrada',
    description: 'O endereço pode ter mudado ou a página pode ter sido removida.',
    home: 'Voltar à página inicial',
    calendar: 'Ver o calendário de divulgação',
  },
};

export const messages = {
  'pt-BR': ptBR,
  en: {
    header: {
      menu: 'Main navigation',
      indicators: 'Indicators',
      articles: 'Articles',
      compare: 'Compare',
      calendar: 'Calendar',
    },
    footer: {
      menu: 'Footer',
      about: 'About',
      privacy: 'Privacy policy',
      contact: 'Contact',
    },
    disclaimer: {
      title: 'Disclaimer',
      body: 'The data on this website comes from official public sources (the Central Bank of Brazil, IBGE and FGV) and is reproduced automatically. Indicadores Econômicos Hoje is neither a financial institution nor a primary data source. Always verify figures with the official source before making financial or legal decisions.',
    },
    notFound: {
      title: 'Page not found',
      description: 'The address may have changed or the page may have been removed.',
      home: 'Back to the home page',
      calendar: 'View the release calendar',
    },
  },
  es: {
    header: {
      menu: 'Menú principal',
      indicators: 'Indicadores',
      articles: 'Artículos',
      compare: 'Comparar',
      calendar: 'Calendario',
    },
    footer: {
      menu: 'Pie de página',
      about: 'Acerca del sitio',
      privacy: 'Política de privacidad',
      contact: 'Contacto',
    },
    disclaimer: {
      title: 'Aviso',
      body: 'Los datos de este sitio se recopilan de fuentes públicas oficiales (Banco Central de Brasil, IBGE y FGV) y se reproducen de forma automatizada. Indicadores Econômicos Hoje no es una institución financiera ni una fuente primaria de datos. Confirme siempre las cifras en la fuente oficial antes de tomar decisiones financieras o jurídicas.',
    },
    notFound: {
      title: 'Página no encontrada',
      description: 'Es posible que la dirección haya cambiado o que la página se haya eliminado.',
      home: 'Volver a la página de inicio',
      calendar: 'Ver el calendario de publicación',
    },
  },
} satisfies Record<Locale, typeof ptBR>;

export const translatedCategoryLabels = {
  en: {
    inflacao: 'Inflation',
    juros: 'Interest Rates',
    correcao_monetaria: 'Monetary Adjustment',
    construcao_civil: 'Construction',
    poupanca: 'Savings',
    mercado_imobiliario: 'Real Estate Market',
    trabalho: 'Labor',
  },
  es: {
    inflacao: 'Inflación',
    juros: 'Tasas de interés',
    correcao_monetaria: 'Ajuste monetario',
    construcao_civil: 'Construcción',
    poupanca: 'Ahorro',
    mercado_imobiliario: 'Mercado inmobiliario',
    trabalho: 'Trabajo',
  },
} satisfies Record<Exclude<Locale, 'pt-BR'>, Record<CategoryKey, string>>;
