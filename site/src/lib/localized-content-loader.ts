import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadGroups, type CategoryKey, type IndicatorIndex } from './data';
import { categorySlug } from './format';
import { defaultLocale, localizedPath } from './i18n';
import {
  institutionalPaths,
  localizedContentLocales,
  localizedContentSchema,
  type LocalizedContent,
  type ReviewedLocalizedContent,
} from './localized-content';

function originalPage(
  content: LocalizedContent,
  index: IndicatorIndex,
  articleIds: ReadonlySet<string>,
): { id: string; path: string } {
  switch (content.kind) {
    case 'page':
      return { id: `page:${content.page}`, path: institutionalPaths[content.page] };
    case 'comparison': {
      const { groups } = loadGroups();
      if (!groups.some(({ slug }) => slug === content.group)) throw new Error(`Unknown comparison: ${content.group}`);
      return { id: `comparison:${content.group}`, path: `/comparar/${content.group}/` };
    }
    case 'category': {
      const slug = Object.hasOwn(index.categories, content.category)
        ? categorySlug(content.category as CategoryKey)
        : undefined;
      if (!slug) throw new Error(`Unknown category: ${content.category}`);
      return { id: `category:${content.category}`, path: `/${slug}/` };
    }
    case 'indicator': {
      const matches = index.indicators.filter(({ code }) => code === content.code);
      if (matches.length === 0) throw new Error(`Unknown indicator: ${content.code}`);
      if (matches.length > 1) throw new Error(`Ambiguous indicator: ${content.code}`);
      return { id: `indicator:${content.code}`, path: `/${matches[0].slug}/` };
    }
    case 'article':
      if (!articleIds.has(content.articleId)) throw new Error(`Unknown article: ${content.articleId}`);
      return { id: `article:${content.articleId}`, path: `/artigos/${content.articleId}/` };
  }
}

function isReviewed(content: LocalizedContent): content is ReviewedLocalizedContent {
  return content.review.status === 'reviewed';
}

export function loadReviewedLocalizedContent(
  contentRoot: URL,
  index: IndicatorIndex,
  articleIds: Iterable<string>,
): ReviewedLocalizedContent[] {
  const root = fileURLToPath(contentRoot);
  const knownArticleIds = new Set(articleIds);
  const originalIdsByPath = new Map<string, string>();
  const reviewed: ReviewedLocalizedContent[] = [];

  for (const entry of readdirSync(root, { withFileTypes: true })) {
    if (!entry.isDirectory() || !localizedContentLocales.some((locale) => locale === entry.name)) {
      throw new Error(`Unexpected localized content entry: ${join(root, entry.name)}`);
    }
  }

  for (const locale of localizedContentLocales) {
    const directory = join(root, locale);
    const ids = new Set<string>();
    const paths = new Set<string>();
    const files = readdirSync(directory, { withFileTypes: true });

    for (const file of files.sort((a, b) => a.name.localeCompare(b.name))) {
      if (file.isFile() && file.name === '.gitkeep') continue;
      const source = join(directory, file.name);
      try {
        if (!file.isFile() || !file.name.endsWith('.json')) {
          throw new Error('Expected a JSON file');
        }
        const content = localizedContentSchema.parse(JSON.parse(readFileSync(source, 'utf8')));
        if (content.locale !== locale) throw new Error(`Expected locale ${locale}`);
        const prefix = `/${locale}`;
        if (!content.path.startsWith(`${prefix}/`) ||
          localizedPath(content.path.slice(prefix.length), locale) !== content.path) {
          throw new Error(`Invalid ${locale} path: ${content.path}`);
        }
        if ((content.path === `${prefix}/`) !== (content.kind === 'page' && content.page === 'home')) {
          throw new Error(`Only the homepage can use ${prefix}/ and it must use that path`);
        }

        const original = originalPage(content, index, knownArticleIds);
        if (localizedPath(content.originalPath, defaultLocale) !== original.path) {
          throw new Error(`Expected original path ${original.path}, received ${content.originalPath}`);
        }
        const originalId = originalIdsByPath.get(original.path);
        if (originalId !== undefined && originalId !== original.id) {
          throw new Error(`Ambiguous original page ${original.path}: ${originalId} and ${original.id}`);
        }
        if (ids.has(original.id)) throw new Error(`Duplicate ${locale} translation for ${original.id}`);
        if (paths.has(content.path)) throw new Error(`Duplicate localized path: ${content.path}`);

        originalIdsByPath.set(original.path, original.id);
        ids.add(original.id);
        paths.add(content.path);
        if (isReviewed(content)) reviewed.push(content);
      } catch (error) {
        const message = error instanceof Error ? error.message : String(error);
        throw new Error(`${source}: ${message}`, { cause: error });
      }
    }
  }

  return reviewed;
}
