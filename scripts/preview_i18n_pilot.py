"""Build and inspect English drafts in an isolated local preview."""

from __future__ import annotations

import argparse
import calendar
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from tempfile import mkdtemp
from urllib.parse import unquote, urljoin, urlsplit

from validate_i18n import SiteConfig, validate_build

SITE = Path(__file__).resolve().parents[1] / "site"
ORIGIN = "https://indicadoreseconomicoshoje.com.br"
PILOT_PATHS = {
    "/en/",
    "/en/inflation/",
    "/en/interest-rates/",
    "/en/ipca/",
    "/en/selic/",
    "/en/cdi/",
    "/en/guides/adjust-an-amount-with-ibge-ipca-calculator/",
    "/en/guides/check-cdi-for-part-of-a-month/",
    "/en/guides/find-copom-decision-and-effective-date/",
}
PREVIEW_LABEL = "LOCAL PREVIEW ONLY — editorial review pending"
PORTUGUESE_COPY = re.compile(
    r"\b(?:janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|"
    r"novembro|dezembro|inflação|juros|variação|último valor|próxima divulgação|"
    r"acumulado|estimativa|fonte dos dados|metodologia|dados históricos|"
    r"sobre o indicador|projeção|série histórica)\b",
    re.IGNORECASE,
)


def load_json(file: Path) -> dict:
    return json.loads(file.read_text(encoding="utf-8"))


def normalize(text: str) -> str:
    return " ".join(text.split())


class PilotHTML(HTMLParser):
    def __init__(self, file: Path) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.links: list[tuple[str, str]] = []
        self.images: set[str] = set()
        self.main_link_text: dict[str, list[str]] = {}
        self.text: list[str] = []
        self.main_text: list[str] = []
        self.times: dict[str, str] = {}
        self.meta: dict[str, str] = {}
        self.structured: list[dict] = []
        self.in_main = False
        self.main_link = ""
        self.script_type: str | None = None
        self.style = False
        self.time = ""
        self.feed(file.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value or "" for key, value in attrs}
        if "id" in data:
            self.ids.add(data["id"])
        if tag == "a" and data.get("href"):
            self.links.append((data["href"], data.get("hreflang", "")))
            if self.in_main:
                self.main_link = data["href"]
        if tag == "img" and self.in_main and data.get("src"):
            self.images.add(data["src"])
        if tag == "main":
            self.in_main = True
        if tag == "script":
            self.script_type = data.get("type", "")
        if tag == "style":
            self.style = True
        if tag == "time":
            self.time = data.get("datetime", "")
        if tag == "meta":
            key = data.get("name") or data.get("property")
            if key:
                self.meta[key] = data.get("content", "")
        self.text.extend(
            data[key] for key in ("alt", "aria-label", "title") if key in data
        )

    def handle_endtag(self, tag: str) -> None:
        if tag == "a":
            self.main_link = ""
        if tag == "main":
            self.in_main = False
        if tag == "script":
            self.script_type = None
        if tag == "style":
            self.style = False
        if tag == "time":
            self.time = ""

    def handle_data(self, data: str) -> None:
        if self.script_type == "application/ld+json":
            self.structured.extend(json.loads(data).get("@graph", []))
        if self.script_type is not None or self.style:
            return
        self.text.append(data)
        if self.in_main:
            self.main_text.append(data)
        if self.main_link:
            self.main_link_text.setdefault(self.main_link, []).append(data)
        if self.time:
            self.times[self.time] = self.times.get(self.time, "") + data


def prepare_copy(
    directory: Path, all_drafts: bool = False
) -> tuple[dict[str, dict], date]:
    for name in ("data", "public", "src"):
        shutil.copytree(SITE / name, directory / name)
    for name in ("astro.config.mjs", "package.json", "tsconfig.json"):
        shutil.copy2(SITE / name, directory / name)
    config = directory / "astro.config.mjs"
    config.rename(directory / "site.config.mjs")
    config.write_text(
        "import config from './site.config.mjs';\n"
        "export default { ...config, vite: { ...config.vite, cacheDir: '.vite' } };\n",
        encoding="utf-8",
    )
    (directory / "node_modules").symlink_to(
        SITE / "node_modules", target_is_directory=True
    )
    (directory / "pnpm-workspace.yaml").write_text(
        "verifyDepsBeforeRun: false\n", encoding="utf-8"
    )
    generated = date.fromisoformat(
        load_json(directory / "data" / "indicators.json")["generated_at"][:10]
    )
    entries = {}
    draft_dir = directory / "src" / "content" / "localized" / "en"
    for path in sorted(draft_dir.glob("*.json")):
        entry = load_json(path)
        route = entry["path"]
        if not all_drafts and route not in PILOT_PATHS:
            continue
        if route in entries or entry["review"] != {"status": "draft"}:
            raise ValueError(f"{route}: expected one real English draft")
        entries[route] = entry
        fixture = {
            **entry,
            "review": {
                "status": "reviewed",
                "by": PREVIEW_LABEL,
                "date": generated.isoformat(),
            },
        }
        path.write_text(
            json.dumps(fixture, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    if missing := PILOT_PATHS - entries.keys():
        raise ValueError(f"Missing pilot drafts: {', '.join(sorted(missing))}")
    manifest = [
        {"pt-BR": entry["originalPath"], "en": route}
        for route, entry in entries.items()
    ]
    (directory / "src" / "lib" / "localized-publication.ts").write_text(
        f"// {PREVIEW_LABEL}\nexport const publishedPageTranslations = {json.dumps(manifest)};\n",
        encoding="utf-8",
    )
    return entries, generated


def check_links(
    dist: Path, route: str, original: str, page: PilotHTML, ids: dict[str, set[str]]
) -> list[str]:
    errors = []
    if (original, "pt-BR") not in page.links:
        errors.append(f"{route}: missing Portuguese language switch to {original}")
    for href, language in sorted(set(page.links)):
        target = urlsplit(urljoin(ORIGIN + route, href))
        if (target.scheme, target.netloc) != ("https", urlsplit(ORIGIN).netloc):
            continue
        path = unquote(target.path)
        file = dist / path.lstrip("/")
        if file.is_dir():
            file /= "index.html"
        if not file.is_file():
            errors.append(f"{route}: missing internal destination {href}")
            continue
        expected_language = "en" if path.startswith("/en/") else "pt-BR"
        if expected_language != "en" and language != expected_language:
            errors.append(f"{route}: missing hreflang={expected_language} on {href}")
        if target.fragment:
            if path not in ids:
                ids[path] = PilotHTML(file).ids
            if unquote(target.fragment) not in ids[path]:
                errors.append(f"{route}: missing anchor {href}")
    return errors


def percent(value: float | None) -> str:
    return "—" if value is None else f"{value:,.2f}%"


def long_date(iso: str, *, month_only: bool = False) -> str:
    part = date.fromisoformat(iso[:10] if len(iso) >= 10 else f"{iso}-01")
    month = calendar.month_name[part.month]
    return f"{month} {part.year}" if month_only else f"{month} {part.day}, {part.year}"


def open_month(reference: str, generated: date) -> bool:
    period = date.fromisoformat(reference)
    last_day = calendar.monthrange(period.year, period.month)[1]
    return (period.year, period.month) == (
        generated.year,
        generated.month,
    ) and generated.day < last_day


def inspect_pages(
    directory: Path,
    entries: dict[str, dict],
    generated: date,
    *,
    require_parity: bool = False,
) -> tuple[list[str], list[str]]:
    dist = directory / "dist"
    pages = {
        route: PilotHTML(dist / route.strip("/") / "index.html")
        for route in sorted(entries)
    }
    ids = {route: page.ids for route, page in pages.items()}
    exported = load_json(directory / "data" / "indicators.json")
    series = {entry["code"]: entry for entry in exported["indicators"]}
    errors = []
    findings = []
    for route, page in pages.items():
        entry = entries[route]
        errors.extend(check_links(dist, route, entry["originalPath"], page, ids))
        main = normalize(" ".join(page.main_text))
        observed = " ".join(
            [
                *page.text,
                *(
                    page.meta.get(key, "")
                    for key in (
                        "description",
                        "og:title",
                        "og:description",
                        "og:image:alt",
                        "twitter:title",
                        "twitter:description",
                        "twitter:image:alt",
                    )
                ),
            ]
        )
        if matches := sorted(
            {word.lower() for word in PORTUGUESE_COPY.findall(observed)}
        ):
            findings.append(f"{route}: likely Portuguese copy: {', '.join(matches)}")
        if page.meta.get("description") != entry["meta"]["description"]:
            errors.append(f"{route}: description differs from the draft")
        if (
            page.meta.get("og:locale") != "en_US"
            or page.meta.get("og:url") != ORIGIN + route
        ):
            errors.append(
                f"{route}: social metadata does not identify the English page"
            )

        kind = entry["kind"]
        if require_parity:
            for href in page.main_link_text:
                target = urlsplit(urljoin(ORIGIN + route, href))
                if (target.scheme, target.netloc) == (
                    "https",
                    urlsplit(ORIGIN).netloc,
                ) and not target.path.startswith("/en/"):
                    errors.append(
                        f"{route}: main content links to a Portuguese page: {href}"
                    )
            for image in sorted(page.images):
                if image.startswith("/") and not (dist / image.lstrip("/")).is_file():
                    errors.append(f"{route}: missing image {image}")
            if kind in {"comparison", "indicator"} and not page.images:
                errors.append(f"{route}: missing localized chart")
            if kind == "article":
                image = page.meta.get("og:image", "")
                if (
                    not image.startswith(ORIGIN + "/images/artigos/en/")
                    or not (dist / urlsplit(image).path.lstrip("/")).is_file()
                ):
                    errors.append(f"{route}: missing localized social card")
                elif page.meta.get("twitter:image") != image:
                    errors.append(f"{route}: social card URLs disagree")
        schema = {
            "page": "WebPage",
            "category": "CollectionPage",
            "article": "Article",
            "indicator": "Dataset",
            "comparison": "Dataset",
        }
        data = next(
            (
                node
                for node in page.structured
                if node.get("@type") == schema[kind]
                or (kind == "article" and node.get("@type") == "NewsArticle")
            ),
            {},
        )
        if data.get("inLanguage") != "en" or data.get("url") != ORIGIN + route:
            errors.append(f"{route}: missing localized {schema[kind]} structured data")
        if kind == "article":
            for iso, display in sorted(page.times.items()):
                if normalize(display) != long_date(iso, month_only=len(iso) == 7):
                    errors.append(
                        f"{route}: unexpected date format for {iso}: {display}"
                    )
            if (
                data.get("datePublished") not in page.times
                or data.get("isPartOf", {}).get("issueNumber") not in page.times
            ):
                errors.append(
                    f"{route}: missing article publication date or issue month"
                )
            if page.meta.get("article:published_time") != data.get("datePublished"):
                errors.append(
                    f"{route}: social and structured publication dates differ"
                )

        if kind != "indicator":
            continue
        code = entry["code"]
        item = series[code]
        detail = load_json(directory / "data" / f"{item['slug']}.json")
        latest = detail["latest"]
        period = latest["reference_date"]
        value = percent(latest["value"])
        month = long_date(period, month_only=True)
        if (
            latest["value"] != item["latest"]["value"]
            or period != item["latest"]["reference_date"]
        ):
            errors.append(
                f"{route}: index and detail disagree on the latest observation"
            )
        # Check the numeric format on the three pilot rate series. Levels and
        # currency series have distinct formats and are exercised by the home smoke.
        expected = [month if detail["frequency"] == "monthly" else long_date(period)]
        if code in {"CDI", "SELIC", "IPCA"}:
            expected.extend(
                [value, percent(latest["ytd"]), percent(latest["last_12m"])]
            )
        release = detail.get("next_release")
        if release:
            expected.append(long_date(release["date"]))
            if release["source"] == "estimated":
                expected.append("(estimated)")
        for label in expected:
            if label not in main:
                errors.append(f"{route}: missing localized value or date {label!r}")
        if re.search(r"\btoday\s*\(", main, re.IGNORECASE):
            findings.append(f"{route}: 'today' labels a monthly observation")
        unit = data.get("variableMeasured", {}).get("unitText")
        if not unit:
            errors.append(f"{route}: missing structured unit")
        if code == "SELIC" and unit != "percent per year":
            findings.append(
                f"{route}: structured unit is {unit!r} for a percent-per-year series"
            )
        if code == "SELIC" and latest["ytd"] is None and latest["last_12m"] is None:
            findings.append(
                f"{route}: year-to-date and 12-month values are unavailable"
            )
        if code in {"CDI", "SELIC", "SELICAC"} and open_month(period, generated):
            for path, candidate in pages.items():
                text = (
                    candidate.main_text
                    if path == route
                    else candidate.main_link_text.get(route, [])
                )
                observed = normalize(" ".join(text))
                if month not in observed or value not in observed:
                    continue
                has_notice = re.search(
                    r"\b(?:partial|provisional|incomplete)\b", observed, re.IGNORECASE
                )
                qualification = (
                    "contains a partial-period notice"
                    if has_notice
                    else "no partial-period notice found"
                )
                findings.append(
                    f"{path}: {code} {month} {value} before month-end ({qualification})"
                )
                if not has_notice:
                    errors.append(
                        f"{path}: missing partial-period notice for {code} {month}"
                    )
    return errors, findings


def protect_preview(dist: Path) -> None:
    # Keep production SEO output available for inspection while blocking indexing
    # and external requests when the local copy is opened in a browser.
    head = (
        '<meta name="robots" content="noindex,nofollow">'
        '<meta http-equiv="Content-Security-Policy" '
        "content=\"default-src 'self'; script-src 'self'; "
        "style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'none'\">"
    )
    for path in sorted(dist.rglob("*.html")):
        html = path.read_text(encoding="utf-8")
        head_marker = head if path.name != "404.html" else head.split(">", 1)[1]
        html = html.replace("<head>", f"<head>{head_marker}", 1)
        html = re.sub(
            r"(<body\b[^>]*>)",
            rf'\1<p role="status" style="text-align:center">{PREVIEW_LABEL}</p>',
            html,
            count=1,
        )
        path.write_text(html, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="Include all English drafts")
    parser.add_argument(
        "--require-parity",
        action="store_true",
        help="Require an English equivalent for every canonical Portuguese route",
    )
    args = parser.parse_args()
    directory = Path(mkdtemp(prefix="i18n-pilot-preview-", dir="/tmp"))
    print(f"{PREVIEW_LABEL}\nWorkspace: {directory}", flush=True)
    (directory / "README.txt").write_text(
        f"{PREVIEW_LABEL}\nTemporary review fixture. Do not deploy.\n", encoding="utf-8"
    )
    try:
        entries, generated = prepare_copy(directory, args.all or args.require_parity)
        with (directory / "build.log").open("w", encoding="utf-8") as log:
            subprocess.run(
                [
                    sys.executable,
                    str(SITE.parent / "scripts/build_article_images.py"),
                    "--locale",
                    "en",
                    "--output",
                    str(directory / "public/images/artigos/en"),
                ],
                stdout=log,
                stderr=subprocess.STDOUT,
                check=True,
            )
            subprocess.run(
                ["pnpm", "exec", "astro", "build", "--silent"],
                cwd=directory,
                env={
                    **os.environ,
                    "ASTRO_TELEMETRY_DISABLED": "1",
                    "npm_config_offline": "true",
                },
                stdout=log,
                stderr=subprocess.STDOUT,
                check=True,
            )
        translations = {
            path: {"en": route, "pt-BR": entry["originalPath"]}
            for route, entry in entries.items()
            for path in (route, entry["originalPath"])
        }
        dist = directory / "dist"
        try:
            pages, localized = validate_build(
                dist, SiteConfig(ORIGIN, "pt-BR", ["pt-BR", "en", "es"], translations)
            )
            if localized != len(entries):
                raise ValueError(
                    f"Expected {len(entries)} English routes, found {localized} localized pages"
                )
            errors, findings = inspect_pages(
                directory, entries, generated, require_parity=args.require_parity
            )
            originals = {entry["originalPath"] for entry in entries.values()}
            missing_english = sorted(
                route
                for file in dist.rglob("index.html")
                if not (
                    route := "/"
                    + file.relative_to(dist).as_posix().removesuffix("index.html")
                ).startswith(("/en/", "/es/"))
                and route not in originals
            )
            if args.require_parity and missing_english:
                errors.append(
                    f"{len(missing_english)} canonical Portuguese routes still lack an English translation"
                )
        finally:
            protect_preview(dist)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\nSee {directory / 'build.log'} if the build failed.\n")

    report = {
        "preview": PREVIEW_LABEL,
        "snapshot_date": generated.isoformat(),
        "canonical_pages_checked": pages,
        "english_pages_checked": localized,
        "portuguese_routes_without_english": missing_english,
        "errors": errors,
        "findings": findings,
    }
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    (directory / "report.json").write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if errors:
        parser.exit(1)


if __name__ == "__main__":
    main()
