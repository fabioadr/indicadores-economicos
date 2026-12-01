"""Submit the production sitemap to Search Console after editorial publication."""

from __future__ import annotations

import argparse
import sys
from urllib.parse import quote, urlsplit
from xml.etree import ElementTree

import httpx
from gsc_readonly import (
    API_BASE,
    DEFAULT_CONFIG_DIR,
    DEFAULT_CREDENTIALS_FILE,
    DEFAULT_SITE,
    access_token,
)

ORIGIN = "https://indicadoreseconomicoshoje.com.br"
SITEMAP = f"{ORIGIN}/sitemap-index.xml"
ARTICLE_PREFIX = "/artigos/"


def read_sitemap(client: httpx.Client, url: str) -> ElementTree.Element:
    response = client.get(url)
    response.raise_for_status()
    return ElementTree.fromstring(response.content)


def verify_publication(client: httpx.Client, expected_urls: set[str]) -> None:
    index = read_sitemap(client, SITEMAP)
    sitemaps = [node.text for node in index.findall("{*}sitemap/{*}loc")]
    if not sitemaps:
        raise ValueError("O índice público não contém sitemaps.")
    if not expected_urls:
        return
    for url in sitemaps:
        if not url or not url.startswith(f"{ORIGIN}/"):
            raise ValueError("O índice público referencia um sitemap de outra origem.")
        tree = read_sitemap(client, url)
        expected_urls -= {node.text for node in tree.findall("{*}url/{*}loc")}
        if not expected_urls:
            return
    raise ValueError(
        f"URLs ausentes do sitemap público: {', '.join(sorted(expected_urls))}"
    )


def article_url(path: str) -> str:
    parts = urlsplit(path)
    if not (
        path.startswith(ARTICLE_PREFIX)
        and path.endswith("/")
        and path.count("/") == 3
        and not (
            parts.query
            or parts.fragment
            or not parts.path.removeprefix(ARTICLE_PREFIX).strip("/")
        )
    ):
        raise argparse.ArgumentTypeError("Informe o caminho canônico /artigos/<slug>/.")
    return f"{ORIGIN}{path}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--article",
        action="append",
        type=article_url,
        default=[],
        help="Public article path to verify before submitting, repeatable",
    )
    args = parser.parse_args()

    try:
        with httpx.Client(timeout=30) as client:
            verify_publication(client, set(args.article))
            token = access_token(DEFAULT_CONFIG_DIR, DEFAULT_CREDENTIALS_FILE)
            endpoint = f"{API_BASE}/sites/{quote(DEFAULT_SITE, safe='')}/sitemaps/{quote(SITEMAP, safe='')}"
            response = client.put(
                endpoint, headers={"Authorization": f"Bearer {token}"}
            )
            response.raise_for_status()
    except httpx.HTTPStatusError as exc:
        scope_error = (
            exc.request.method == "PUT"
            and "ACCESS_TOKEN_SCOPE_INSUFFICIENT" in exc.response.text
        )
        reason = " (ACCESS_TOKEN_SCOPE_INSUFFICIENT)" if scope_error else ""
        print(
            f"Envio interrompido: HTTP {exc.response.status_code} em {exc.request.url}{reason}.",
            file=sys.stderr,
        )
        return 1
    except (
        ValueError,
        RuntimeError,
        ElementTree.ParseError,
        httpx.RequestError,
    ) as exc:
        print(f"Envio interrompido: {exc}", file=sys.stderr)
        return 1

    print(
        f"Search Console aceitou o envio do sitemap (HTTP {response.status_code}): {SITEMAP}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
