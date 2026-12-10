import { z } from 'astro/zod';

export const comparisonFields = {
  kind: z.literal('comparison'),
  group: z.string().regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/),
  title: z.string().trim().min(1),
  description: z.string().trim().min(1),
};
