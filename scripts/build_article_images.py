"""Build deterministic social preview cards from the article titles."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = ROOT / "site/src/content/artigos"
OUTPUT = ROOT / "site/public/images/artigos"
# Matplotlib already ships the font with the project's chart dependencies.
FONTS = Path(matplotlib.get_data_path()) / "fonts/ttf"


def build_card(slug: str, title: str, label: str) -> None:
    image = Image.new("RGB", (1200, 630), "#fafaf7")
    draw = ImageDraw.Draw(image)
    title_font = ImageFont.truetype(str(FONTS / "DejaVuSerif.ttf"), 48)
    label_font = ImageFont.truetype(str(FONTS / "DejaVuSans.ttf"), 24)
    lines: list[str] = []
    line = ""
    for word in title.split():
        candidate = f"{line} {word}".strip()
        if line and draw.textlength(candidate, font=title_font) > 1040:
            lines.append(line)
            line = word
        else:
            line = candidate
    lines.append(line)
    if len(lines) > 5:
        raise ValueError(f"Title exceeds preview card capacity: {slug}")
    draw.rectangle((0, 0, 14, 630), fill="#1e3a8a")
    draw.text((80, 55), label, font=label_font, fill="#525252")
    draw.multiline_text(
        (80, 125), "\n".join(lines), font=title_font, spacing=14, fill="#1a1a1a"
    )
    draw.line((80, 535, 1120, 535), fill="#e5e5e0", width=2)
    draw.text((80, 560), "Indicadores Econômicos Hoje", font=label_font, fill="#525252")
    image.save(OUTPUT / f"{slug}.png", optimize=True)


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for article in sorted(ARTICLES.glob("*.md")):
        # Article frontmatter uses JSON-quoted scalar strings.
        _, header, _ = article.read_text().split("---\n", 2)
        metadata = {
            key: json.loads(value)
            for key, value in (line.split(": ", 1) for line in header.splitlines())
        }
        kind = "Notícia" if metadata["kind"] == "noticia" else "Guia"
        build_card(article.stem, metadata["title"], f"{kind} · {metadata['indicator']}")
    print(f"Social cards built in {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
