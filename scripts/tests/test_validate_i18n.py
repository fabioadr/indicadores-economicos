from pathlib import Path

import pytest

from scripts.validate_i18n import SITEMAP_NS, XHTML_NS, SiteConfig, validate_build

ORIGIN = "https://example.test"
PORTUGUESE_PATH = "/ipca/"
ENGLISH_PATH = "/en/inflation/"
TRANSLATIONS = {"pt-BR": PORTUGUESE_PATH, "en": ENGLISH_PATH}
CONFIG = SiteConfig(
    origin=ORIGIN,
    default_locale="pt-BR",
    locales=["pt-BR", "en", "es"],
    translations={path: TRANSLATIONS for path in TRANSLATIONS.values()},
)


def write_page(
    dist: Path, path: str, locale: str, alternates: dict[str, str] | None = None
) -> Path:
    links = "".join(
        f'<link rel="alternate" hreflang="{language}" href="{ORIGIN}{target}">'
        for language, target in (alternates or {}).items()
    )
    page = dist / path.strip("/") / "index.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(
        f'<html lang="{locale}"><head>'
        f'<link rel="canonical" href="{ORIGIN}{path}">{links}'
        "</head><body></body></html>",
        encoding="utf-8",
    )
    return page


def write_sitemap(dist: Path, file: str, paths: list[str]) -> None:
    entries = "".join(f"<url><loc>{ORIGIN}{path}</loc></url>" for path in paths)
    (dist / file).write_text(
        f'<urlset xmlns="{SITEMAP_NS}">{entries}</urlset>', encoding="utf-8"
    )


@pytest.fixture
def dist(tmp_path: Path) -> Path:
    (tmp_path / "404.html").write_text(
        '<html lang="pt-BR"><head><meta name="robots" content="noindex,follow"></head></html>',
        encoding="utf-8",
    )
    write_page(tmp_path, "/", "pt-BR")
    alternates = {**TRANSLATIONS, "x-default": PORTUGUESE_PATH}
    write_page(tmp_path, PORTUGUESE_PATH, "pt-BR", alternates)
    write_page(tmp_path, ENGLISH_PATH, "en", alternates)
    (tmp_path / "sitemap-index.xml").write_text(
        f'<sitemapindex xmlns="{SITEMAP_NS}">'
        f"<sitemap><loc>{ORIGIN}/sitemap-0.xml</loc></sitemap>"
        f"<sitemap><loc>{ORIGIN}/sitemap-1.xml</loc></sitemap>"
        "</sitemapindex>",
        encoding="utf-8",
    )
    write_sitemap(tmp_path, "sitemap-0.xml", ["/", PORTUGUESE_PATH])
    write_sitemap(tmp_path, "sitemap-1.xml", [ENGLISH_PATH])
    return tmp_path


def test_validates_translated_pages_and_all_sitemap_files(dist: Path) -> None:
    assert validate_build(dist, CONFIG) == (3, 1)


def test_rejects_missing_reciprocal_alternate(dist: Path) -> None:
    write_page(dist, ENGLISH_PATH, "en", {"en": ENGLISH_PATH})
    with pytest.raises(ValueError, match=r"/en/inflation/: expected alternates"):
        validate_build(dist, CONFIG)


def test_rejects_alternate_on_page_without_translation(dist: Path) -> None:
    write_page(dist, "/", "pt-BR", {"en": ENGLISH_PATH})
    with pytest.raises(ValueError, match=r"^/: expected alternates"):
        validate_build(dist, CONFIG)


def test_rejects_wrong_language_and_canonical(dist: Path) -> None:
    page = write_page(dist, ENGLISH_PATH, "pt-BR")
    html = page.read_text(encoding="utf-8")
    page.write_text(html.replace(ENGLISH_PATH, PORTUGUESE_PATH), encoding="utf-8")
    with pytest.raises(
        ValueError, match=r"expected html lang en.*\n.*expected canonical"
    ):
        validate_build(dist, CONFIG)


def test_rejects_registered_translation_missing_from_build(dist: Path) -> None:
    (dist / "en/inflation/index.html").unlink()
    with pytest.raises(
        ValueError, match=r"/en/inflation/: registered page was not generated"
    ):
        validate_build(dist, CONFIG)


def test_rejects_localized_page_missing_from_registry(dist: Path) -> None:
    write_page(dist, "/es/inflacion/", "es")
    write_sitemap(dist, "sitemap-1.xml", [ENGLISH_PATH, "/es/inflacion/"])
    with pytest.raises(
        ValueError,
        match=r"/es/inflacion/: localized page missing from translation registry",
    ):
        validate_build(dist, CONFIG)


def test_rejects_missing_and_phantom_sitemap_urls(dist: Path) -> None:
    write_sitemap(dist, "sitemap-1.xml", ["/en/missing/"])
    with pytest.raises(ValueError) as exc_info:
        validate_build(dist, CONFIG)
    assert f"{ORIGIN}{ENGLISH_PATH}: missing from sitemap" in str(exc_info.value)
    assert f"{ORIGIN}/en/missing/: sitemap URL has no generated canonical page" in str(
        exc_info.value
    )


def test_rejects_wrong_sitemap_alternates_when_present(dist: Path) -> None:
    (dist / "sitemap-1.xml").write_text(
        f'<urlset xmlns="{SITEMAP_NS}" xmlns:xhtml="{XHTML_NS}">'
        f"<url><loc>{ORIGIN}{ENGLISH_PATH}</loc>"
        f'<xhtml:link rel="alternate" hreflang="pt-BR" href="{ORIGIN}/missing/"/>'
        "</url></urlset>",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match=r"sitemap-1\.xml.*expected alternates"):
        validate_build(dist, CONFIG)


def test_rejects_missing_error_page(dist: Path) -> None:
    (dist / "404.html").unlink()
    with pytest.raises(ValueError, match="Missing generated error page"):
        validate_build(dist, CONFIG)


@pytest.mark.parametrize(
    ("head", "message"),
    [
        ("", "must include noindex"),
        ('<meta name="robots" content="noindex"><link rel="canonical" href="/">', "must not declare canonical"),
        ('<meta name="robots" content="noindex"><link rel="alternate" hreflang="en" href="/en/">', "must not declare canonical"),
    ],
)
def test_rejects_indexable_error_metadata(dist: Path, head: str, message: str) -> None:
    (dist / "404.html").write_text(f'<html lang="pt-BR"><head>{head}</head></html>', encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        validate_build(dist, CONFIG)


def test_rejects_noindex_page_in_sitemap(dist: Path) -> None:
    page = dist / "index.html"
    page.write_text(page.read_text().replace("<head>", '<head><meta name="robots" content="noindex">'))
    with pytest.raises(ValueError, match="indexable page must not include noindex"):
        validate_build(dist, CONFIG)


def test_accepts_localized_error_without_publishing_translation(dist: Path) -> None:
    page = dist / "es" / "404.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text('<html lang="es"><head><meta name="robots" content="noindex, follow"></head></html>')
    assert validate_build(dist, CONFIG) == (3, 1)


def test_rejects_error_in_sitemap(dist: Path) -> None:
    write_sitemap(dist, "sitemap-1.xml", [ENGLISH_PATH, "/404.html"])
    with pytest.raises(ValueError, match="sitemap URL has no generated canonical page"):
        validate_build(dist, CONFIG)
