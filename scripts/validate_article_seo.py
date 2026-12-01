"""Check article URLs, structured metadata, images and migration redirects after build."""

from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "site/dist"
ORIGIN = "https://indicadoreseconomicoshoje.com.br"


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.meta: dict[str, str] = {}
        self.canonical = ""
        self.structured = ""
        self.reading_structured = False
        self.hrefs: set[str] = set()
        self.dates: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if tag == "meta":
            self.meta[data.get("property") or data.get("name") or ""] = (
                data.get("content") or ""
            )
        if tag == "link" and data.get("rel") == "canonical":
            self.canonical = data.get("href") or ""
        if tag == "script" and data.get("type") == "application/ld+json":
            self.reading_structured = True
        if tag == "a":
            self.hrefs.add(data.get("href") or "")
        if tag == "time":
            self.dates.add(data.get("datetime") or "")

    def handle_endtag(self, tag: str) -> None:
        if tag == "script":
            self.reading_structured = False

    def handle_data(self, data: str) -> None:
        if self.reading_structured:
            self.structured += data


def check_article(slug: str, sitemap: set[str]) -> None:
    route = f"/artigos/{slug}/"
    url = ORIGIN + route
    page = Page()
    html = (DIST / route.strip("/") / "index.html").read_text()
    page.feed(html)
    assert page.canonical == page.meta["og:url"] == url, f"Canonical mismatch: {slug}"
    assert url in sitemap, f"Missing sitemap entry: {slug}"
    graph = json.loads(page.structured)["@graph"]
    article = next(
        node for node in graph if node["@type"] in ("Article", "NewsArticle")
    )
    breadcrumb = next(node for node in graph if node["@type"] == "BreadcrumbList")
    organization = next(node for node in graph if node["@type"] == "Organization")
    website = next(node for node in graph if node["@type"] == "WebSite")
    assert article["publisher"]["@id"] == organization["@id"]
    assert article["isPartOf"]["@id"] == website["@id"]
    assert article["url"] == article["mainEntityOfPage"]["@id"] == url
    assert article["headline"] == page.meta["og:title"] == page.meta["twitter:title"]
    assert (
        article["description"]
        == page.meta["description"]
        == page.meta["og:description"]
    )
    assert article["description"] == page.meta["twitter:description"]
    assert article["datePublished"] == page.meta["article:published_time"]
    assert article["datePublished"] in page.dates
    if article.get("dateModified"):
        assert article["dateModified"] == page.meta["article:modified_time"]
        assert article["dateModified"] in page.dates
    assert urlsplit(article["author"]["url"]).path in page.hrefs
    assert breadcrumb["itemListElement"][-1]["item"] == url
    assert 'aria-label="Caminho da página"' in html
    assert page.meta["og:type"] == "article"
    assert page.meta["twitter:card"] == "summary_large_image"
    assert (
        article["image"]["url"] == page.meta["og:image"] == page.meta["twitter:image"]
    )
    assert page.meta["og:image:alt"] == page.meta["twitter:image:alt"]
    image_path = unquote(urlsplit(page.meta["og:image"]).path).lstrip("/")
    with Image.open(DIST / image_path) as image:
        assert image.size == (1200, 630)
    for href in page.hrefs:
        path = urlsplit(href).path
        if href.startswith(ORIGIN):
            href = path
        if href.startswith("/") and not href.startswith("//"):
            target = DIST / unquote(path).strip("/")
            assert target.is_file() or (target / "index.html").is_file(), (
                f"Broken link: {href}"
            )


def main() -> None:
    sitemap = {
        node.text
        for node in ElementTree.parse(DIST / "sitemap-0.xml").findall(".//{*}loc")
        if node.text
    }
    articles = list((ROOT / "site/src/content/artigos").glob("*.md"))
    for article in articles:
        check_article(article.stem, sitemap)
    config = json.loads((ROOT / "site/vercel.json").read_text())
    redirects = {item["source"]: item for item in config["redirects"]}
    for source, item in redirects.items():
        if source.startswith("/artigos/"):
            assert item["permanent"], f"Temporary migration: {source}"
            assert item["destination"] not in redirects, f"Redirect chain: {source}"
            assert ORIGIN + source not in sitemap, f"Old URL in sitemap: {source}"
            assert ORIGIN + item["destination"] in sitemap, (
                f"Unknown destination: {source}"
            )
            assert not (DIST / source.strip("/") / "index.html").exists(), source
    print(
        f"SEO checks passed for {len(articles)} articles and their migration redirects."
    )


if __name__ == "__main__":
    main()
