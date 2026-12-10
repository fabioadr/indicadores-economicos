import { z } from 'astro/zod';
import { comparisonFields } from './comparison-content';

const text = z.string().trim().min(1);

export const localizedContentLocales = ['en', 'es'] as const;

export const institutionalPaths = {
  home: '/',
  about: '/sobre/',
  contact: '/contato/',
  privacy: '/politica-de-privacidade/',
  articles: '/artigos/',
  calendar: '/calendario/',
  comparisons: '/comparar/',
} as const;

const reviewed = z.strictObject({
  status: z.literal('reviewed'),
  by: text,
  date: z.iso.date(),
});

const common = {
  locale: z.enum(localizedContentLocales),
  path: z.string(),
  originalPath: z.string(),
  meta: z.strictObject({
    title: text,
    description: text,
  }),
  review: z.discriminatedUnion('status', [
    z.strictObject({ status: z.literal('draft') }),
    reviewed,
  ]),
};

export const localizedContentSchema = z.discriminatedUnion('kind', [
  z.strictObject({ ...common, ...comparisonFields }),
  z.strictObject({
    ...common,
    kind: z.literal('page'),
    page: z.enum(Object.keys(institutionalPaths) as (keyof typeof institutionalPaths)[]),
    title: text,
    body: text,
  }),
  z.strictObject({
    ...common,
    kind: z.literal('category'),
    category: text,
    label: text,
    description: text,
  }),
  z.strictObject({
    ...common,
    kind: z.literal('indicator'),
    code: text,
    name: text,
    shortDescription: text,
    longDescription: text,
    sourceName: text,
  }),
  z.strictObject({
    ...common,
    kind: z.literal('article'),
    articleId: text,
    title: text,
    body: text,
  }),
]);

export type LocalizedContent = z.infer<typeof localizedContentSchema>;
export type ReviewedLocalizedContent = LocalizedContent & { review: z.infer<typeof reviewed> };
