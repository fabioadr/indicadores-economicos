import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { loadIndex } from './lib/data';
import { loadReviewedLocalizedContent } from './lib/localized-content-loader';

const index = loadIndex();
const codes = new Set(index.indicators.map((indicator) => indicator.code));
const articlesLoader = glob({ pattern: '*.md', base: './src/content/artigos' });
const articles = defineCollection({
  loader: {
    ...articlesLoader,
    async load(context) {
      await articlesLoader.load(context);
      // Validate translations against the original IDs assigned by Astro.
      loadReviewedLocalizedContent(
        new URL('src/content/localized/', context.config.root),
        index,
        context.store.keys(),
      );
    },
  },
  schema: z.object({
    title: z.string().min(1),
    description: z.string().min(1),
    indicator: z.string().refine((code) => codes.has(code), 'Unknown indicator'),
    kind: z.enum(['noticia', 'guia']),
    edition: z.string().regex(/^\d{4}-(0[1-9]|1[0-2])$/),
    published: z.iso.date(),
    modified: z.iso.date().optional(),
  }).refine((data) => !data.modified || data.modified >= data.published, {
    message: 'Modification date must be on or after publication',
  }),
});

export const collections = { articles };
