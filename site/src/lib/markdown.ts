/**
 * Parser minimal para o long_description dos indicadores.
 * Cobre apenas o que aparece nos JSONs:
 *   - "## Heading"
 *   - parágrafos separados por linha em branco
 *   - listas com "- "
 *   - **bold** e [link](/caminho/) ou [link](https://...) dentro de texto
 * Faz escape de HTML antes de aplicar a sintaxe — não aceita HTML literal.
 */

function escape(text: string): string {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

interface MarkdownLink {
  href: string;
  language?: string;
  languageLabel?: string;
}

type LinkResolver = (href: string) => MarkdownLink;

function inline(text: string, resolveLink: LinkResolver): string {
  const escaped = escape(text);
  const withLinks = escaped.replace(
    /\[([^\]]+)\]\((\/(?!\/)[^)\s]*|https:\/\/[^)\s]+|mailto:[^()\s]+)\)/g,
    (_, label: string, escapedUrl: string) => {
      const { href, language, languageLabel } = resolveLink(escapedUrl.replaceAll('&amp;', '&'));
      const hreflang = language ? ` hreflang="${escape(language)}"` : '';
      const suffix = languageLabel ? ` (${escape(languageLabel)})` : '';
      return `<a href="${escape(href)}"${hreflang}>${label}${suffix}</a>`;
    },
  );
  return withLinks.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
}

export function renderMarkdown(src: string, resolveLink: LinkResolver = (href) => ({ href })): string {
  const blocks = src.replace(/\r\n/g, '\n').split(/\n{2,}/);
  const html: string[] = [];

  for (const block of blocks) {
    const trimmed = block.trim();
    if (!trimmed) continue;

    if (trimmed.startsWith('## ')) {
      html.push(`<h2>${inline(trimmed.slice(3).trim(), resolveLink)}</h2>`);
      continue;
    }

    const lines = trimmed.split('\n').map((l) => l.trim());
    if (lines.every((l) => l.startsWith('- '))) {
      const items = lines.map((l) => `<li>${inline(l.slice(2), resolveLink)}</li>`).join('');
      html.push(`<ul>${items}</ul>`);
      continue;
    }

    html.push(`<p>${inline(trimmed.replace(/\n/g, ' '), resolveLink)}</p>`);
  }

  return html.join('\n');
}
