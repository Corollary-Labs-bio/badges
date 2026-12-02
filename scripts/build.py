#!/usr/bin/env python3
"""Draw the badges and rebuild the README's table of models.

    python3 scripts/build.py            # needs Pillow, only to prepare the logo mark

The table lists every model that runs online on Corollary, read from the
public catalogue at https://corollary-labs.com/llms.txt.
"""

import base64
import io
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://corollary-labs.com"
RAW = "https://raw.githubusercontent.com/Corollary-Labs-bio/badges/main"
INK, PAPER, BLUE = "#0f131a", "#ffffff", "#00b2ff"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def mark(colour: str) -> str:
    """The Corollary mark as a data URI, in one flat colour."""
    from PIL import Image

    source = Image.open(ROOT / "scripts" / "corollary-mark.png").convert("RGBA")
    # Opacity is the file's own alpha where it has one, and darkness where the mark sits on white.
    alpha = source.getchannel("A")
    if alpha.getextrema()[0] == 255:
        alpha = source.convert("L").point(lambda v: 255 - v)
    box = alpha.getbbox()
    alpha = alpha.crop(box)
    side = max(alpha.size)
    square = Image.new("L", (side, side), 0)
    square.paste(alpha, ((side - alpha.width) // 2, (side - alpha.height) // 2))
    square = square.resize((64, 64), Image.LANCZOS)
    rgb = tuple(int(colour[i : i + 2], 16) for i in (1, 3, 5))
    out = Image.new("RGBA", (64, 64), rgb + (0,))
    out.putalpha(square)
    buffer = io.BytesIO()
    out.save(buffer, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def badge(label: str, text_width: int, background: str, foreground: str, border: str | None) -> str:
    height, pad, logo, gap = 28, 10, 14, 7
    width = pad + logo + gap + text_width + pad
    stroke = f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="6" fill="none" stroke="{border}"/>' if border else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
<title>{label}</title>
<rect width="{width}" height="{height}" rx="6" fill="{background}"/>{stroke}
<image x="{pad}" y="{(height - logo) / 2}" width="{logo}" height="{logo}" xlink:href="{mark(foreground)}" href="{mark(foreground)}"/>
<text x="{pad + logo + gap}" y="18.5" fill="{foreground}" font-family="{FONT}" font-size="12.5" font-weight="600" textLength="{text_width}" lengthAdjust="spacingAndGlyphs">{label}</text>
</svg>
"""


BADGES = [
    ("run-on-corollary.svg", "Run on Corollary", 106, INK, PAPER, "#3d444d"),
    ("run-on-corollary-light.svg", "Run on Corollary", 106, PAPER, INK, "#d0d7de"),
    ("run-on-corollary-blue.svg", "Run on Corollary", 106, BLUE, INK, None),
    ("ask-corollary.svg", "Ask Corollary", 82, INK, PAPER, "#3d444d"),
]


def runnable_models() -> list[tuple[str, str]]:
    request = urllib.request.Request(f"{SITE}/llms.txt", headers={"User-Agent": "corollary-badges-build"})
    text = urllib.request.urlopen(request, timeout=120).read().decode("utf-8")
    section = text.split("\n## AI models", 1)[1].split("\n## ", 1)[0]
    found = re.findall(r"^- \[(.+?)\]\((https://corollary-labs\.com/models/[^)\s]+)\): .*; runs online\)$", section, flags=re.M)
    if len(found) < 50:
        raise SystemExit(f"Only {len(found)} runnable models read from llms.txt; not rewriting the table.")
    return sorted(found, key=lambda pair: pair[0].lower())


def snippet(url: str, medium: str = "badge") -> str:
    return f"[![Run on Corollary]({RAW}/run-on-corollary.svg)]({url}?utm_source=github&utm_medium={medium})"


def main() -> None:
    for name, label, text_width, background, foreground, border in BADGES:
        (ROOT / name).write_text(badge(label, text_width, background, foreground, border))
    models = runnable_models()
    rows = "\n".join(f"| [{name.replace('|', '/')}]({url}) | `{snippet(url)}` |" for name, url in models)
    readme = (ROOT / "scripts" / "README.template.md").read_text()
    (ROOT / "README.md").write_text(readme.replace("{{COUNT}}", str(len(models))).replace("{{ROWS}}", rows))
    print(f"{len(BADGES)} badges, {len(models)} models", file=sys.stderr)


if __name__ == "__main__":
    main()
