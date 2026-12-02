"""Validate static language metadata and sitemap after `pnpm build` in site/."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

SITE = Path(__file__).resolve().parents[1] / "site"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML_NS = "http://www.w3.org/1999/xhtml"


@dataclass(frozen=True)
class SiteConfig:
    origin: str
    default_locale: str
    locales: list[str]
    translations: dict[str, dict[str, str]]

    def expected_alternates(self, path: str) -> dict[str, str]:
        alternates = {
            locale: self.origin + target
            for locale, target in self.translations.get(path, {}).items()
        }
        if self.default_locale in alternates:
            alternates["x-default"] = alternates[self.default_locale]
        return alternates


def read_site_config() -> SiteConfig:
    # Read the same registry and site configuration used by Astro without a second manifest.
    result = subprocess.run(
        [
            "node",
            "--input-type=module",
            "--eval",
            """
import config from './astro.config.mjs';
import { defaultLocale, locales, indexTranslations } from './src/lib/i18n.ts';

if (config.i18n.defaultLocale !== defaultLocale || config.i18n.routing.prefixDefaultLocale ||
    JSON.stringify(config.i18n.locales) !== JSON.stringify(locales)) {
  throw new Error('Astro i18n configuration disagrees with the translation registry');
}
const translations = Object.fromEntries([...indexTranslations()].map(([path, alternates]) => [
  path, Object.fromEntries(alternates.map(({ locale, path: target }) => [locale, target])),
]));
console.log(JSON.stringify({
  origin: new URL(config.site).origin, default_locale: defaultLocale, locales, translations,
}));
""",
        ],
        cwd=SITE,
        capture_output=True,
        text=True,
        check=True,
    )
    return SiteConfig(**json.loads(result.stdout))


class PageMetadata(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.languages: list[str] = []
        self.canonicals: list[str] = []
        self.alternates: list[tuple[str, str]] = []
        self.in_head = False
        self.robots: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if tag == "html":
            self.languages.append(data.get("lang") or "")
        elif tag == "head":
            self.in_head = True
        elif tag == "meta" and self.in_head and (data.get("name") or "").lower() == "robots":
            self.robots.append(data.get("content") or "")
        elif tag == "link" and self.in_head:
            relations = (data.get("rel") or "").lower().split()
            href = data.get("href") or ""
            if "canonical" in relations:
                self.canonicals.append(href)
            if "alternate" in relations and "hreflang" in data:
                self.alternates.append((data.get("hreflang") or "", href))

    def handle_endtag(self, tag: str) -> None:
        if tag == "head":
            self.in_head = False


def check_alternates(
    source: str,
    observed: list[tuple[str, str]],
    expected: dict[str, str],
    errors: list[str],
) -> None:
    if len(observed) != len(expected) or dict(observed) != expected:
        errors.append(f"{source}: expected alternates {expected}, found {observed}")


def read_locations(
    file: Path, root_tag: str, entry_tag: str
) -> list[ElementTree.Element]:
    root = ElementTree.parse(file).getroot()
    if root.tag != f"{{{SITEMAP_NS}}}{root_tag}":
        raise ValueError(f"{file.name}: expected {root_tag} root")
    return root.findall(f"{{{SITEMAP_NS}}}{entry_tag}")


def location(file: str, entry: ElementTree.Element) -> str:
    locations = entry.findall(f"{{{SITEMAP_NS}}}loc")
    if len(locations) != 1 or not locations[0].text:
        raise ValueError(f"{file}: each sitemap entry must have a single location")
    return locations[0].text


def read_sitemap(dist: Path, config: SiteConfig, errors: list[str]) -> set[str]:
    index = "sitemap-index.xml"
    urls: set[str] = set()
    files: set[str] = set()
    for entry in read_locations(dist / index, "sitemapindex", "sitemap"):
        url = location(index, entry)
        path = urlsplit(url).path
        if url != config.origin + path or not re.fullmatch(r"/[\w-]+\.xml", path):
            raise ValueError(f"{index}: invalid sitemap URL {url!r}")
        file = path[1:]
        if file in files:
            raise ValueError(f"{index}: duplicate sitemap {file}")
        files.add(file)
        for page in read_locations(dist / file, "urlset", "url"):
            url = location(file, page)
            if url in urls:
                errors.append(f"{file}: duplicate sitemap URL {url}")
            urls.add(url)
            alternates = [
                (link.get("hreflang", ""), link.get("href", ""))
                for link in page.findall(f"{{{XHTML_NS}}}link")
                if link.get("rel") == "alternate"
            ]
            if alternates:
                expected = config.expected_alternates(urlsplit(url).path)
                check_alternates(f"{file} {url}", alternates, expected, errors)
    return urls


def has_noindex(metadata: PageMetadata) -> bool:
    return any(
        directive in {"noindex", "none"}
        for content in metadata.robots
        for directive in re.split(r"[\s,]+", content.lower())
    )


def validate_error_pages(dist: Path, config: SiteConfig, errors: list[str]) -> None:
    if not (dist / "404.html").is_file():
        errors.append("Missing generated error page (404.html)")
    for file in sorted(dist.rglob("404.html")):
        path = file.relative_to(dist).as_posix()
        parts = path.split("/")
        locale = config.default_locale if len(parts) == 1 else parts[0]
        if path != "404.html" and (
            len(parts) != 2 or locale not in config.locales or locale == config.default_locale
        ):
            errors.append(f"/{path}: invalid localized error path")
        metadata = PageMetadata()
        metadata.feed(file.read_text(encoding="utf-8"))
        metadata.close()
        if metadata.languages != [locale]:
            errors.append(f"/{path}: expected html lang {locale}")
        if not has_noindex(metadata):
            errors.append(f"/{path}: error page must include noindex")
        if metadata.canonicals or metadata.alternates:
            errors.append(f"/{path}: error page must not declare canonical or alternates")


def validate_build(dist: Path, config: SiteConfig) -> tuple[int, int]:
    errors: list[str] = []
    pages: set[str] = set()
    localized = 0
    validate_error_pages(dist, config, errors)
    for file in sorted(dist.rglob("index.html")):
        path = "/" + file.relative_to(dist).as_posix().removesuffix("index.html")
        pages.add(path)
        prefix = path.split("/")[1]
        locale = prefix if prefix in config.locales else config.default_locale
        if prefix == config.default_locale:
            errors.append(f"{path}: default locale must be unprefixed")
        if locale != config.default_locale:
            localized += 1
            if path not in config.translations:
                errors.append(
                    f"{path}: localized page missing from translation registry"
                )

        metadata = PageMetadata()
        metadata.feed(file.read_text(encoding="utf-8"))
        metadata.close()
        if metadata.languages != [locale]:
            errors.append(
                f"{path}: expected html lang {locale}, found {metadata.languages}"
            )
        if has_noindex(metadata):
            errors.append(f"{path}: indexable page must not include noindex")
        canonical = config.origin + path
        if metadata.canonicals != [canonical]:
            errors.append(
                f"{path}: expected canonical {canonical}, found {metadata.canonicals}"
            )
        check_alternates(
            path, metadata.alternates, config.expected_alternates(path), errors
        )

    if "/" not in pages:
        errors.append("Missing generated homepage (index.html)")
    errors.extend(
        f"{path}: registered page was not generated"
        for path in sorted(config.translations.keys() - pages)
    )
    sitemap = read_sitemap(dist, config, errors)
    canonicals = {config.origin + path for path in pages}
    errors.extend(
        f"{url}: missing from sitemap" for url in sorted(canonicals - sitemap)
    )
    errors.extend(
        f"{url}: sitemap URL has no generated canonical page"
        for url in sorted(sitemap - canonicals)
    )
    if errors:
        raise ValueError("\n".join(errors))
    return len(pages), localized


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dist", type=Path, default=SITE / "dist")
    args = parser.parse_args()
    try:
        pages, localized = validate_build(args.dist, read_site_config())
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Failed to read site configuration:\n{error.stderr}")
    except (OSError, ValueError, ElementTree.ParseError) as error:
        parser.exit(1, f"{error}\n")
    print(
        f"i18n checks passed for {pages} pages ({localized} localized) and their sitemap."
    )


if __name__ == "__main__":
    main()
