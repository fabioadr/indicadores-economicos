import type { Locale } from './i18n';
import { localizedPageMessages } from './localized-page-messages';

export const articlesOverviewMessages = {
  'pt-BR': {
    title: 'Artigos',
    intro: 'Notícias sobre as divulgações e guias para interpretar os indicadores.',
    byIndicator: 'Artigos por indicador',
    news: 'Notícia',
    guide: 'Guia',
    inPortuguese: 'em português',
    edition: (month: string) => `Edição de ${month}`,
  },
  en: {
    title: localizedPageMessages.en.articles,
    intro: 'News about economic releases and guides to interpreting the indicators.',
    byIndicator: 'Articles by indicator',
    news: localizedPageMessages.en.news,
    guide: localizedPageMessages.en.guide,
    inPortuguese: localizedPageMessages.en.inPortuguese,
    edition: (month: string) => `${month} edition`,
  },
  es: {
    title: localizedPageMessages.es.articles,
    intro: 'Noticias sobre las publicaciones económicas y guías para interpretar los indicadores.',
    byIndicator: 'Artículos por indicador',
    news: localizedPageMessages.es.news,
    guide: localizedPageMessages.es.guide,
    inPortuguese: localizedPageMessages.es.inPortuguese,
    edition: (month: string) => `Edición de ${month}`,
  },
} satisfies Record<Locale, {
  title: string;
  intro: string;
  byIndicator: string;
  news: string;
  guide: string;
  inPortuguese: string;
  edition: (month: string) => string;
}>;
