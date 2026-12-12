"""Builds the badges and project cards. Run it after changing a screenshot or any text below.

Needs Pillow and the Segoe UI font (Windows). The graph is separate: see graph.py.
"""
import base64
import io
import re
from pathlib import Path

from PIL import Image, ImageFont, ImageOps

from theme import THEMES, svg

ASSETS = Path(__file__).resolve().parent.parent / "assets"
SRC = ASSETS / "src"

BADGES = [
    ("rust", "Rust"), ("typescript", "TypeScript"), ("react", "React"), ("tauri", "Tauri"),
    ("python", "Python"), ("tailwindcss", "Tailwind"), ("astro", "Astro"), ("vite", "Vite"),
]

# id, name, two description lines, built with, screenshot, crop box (left, top, right, bottom)
CARDS = [
    ("atlas", "Atlas", ["A voice assistant for Windows.", "Hold a key, ask, hear the answer."],
     "Python, React", "atlas-today.png", (158, 80, 1398, 857)),
    ("dock", "Dock", ["A glass dock that replaces the", "Windows 11 taskbar."],
     "Tauri, Rust, React", "dock-timer.png", (185, 168, 1365, 908)),
    ("overline", "Overline", ["A bar at the top of the screen that", "opens when something needs you."],
     "Tauri, Rust, React", "overline-music.jpg", (320, 0, 960, 480)),
]

W, SHOT_H, H = 268, 168, 290
GAP = 6  # clear space under each image, so rows do not touch when they wrap on a phone


def text_width(text, size):
    return ImageFont.truetype("segoeui.ttf", size * 10).getlength(text) / 10


def shot(name, box):
    img = ImageOps.fit(Image.open(SRC / name).convert("L").crop(box), (W * 2, SHOT_H * 2), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=86, optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


for theme, c in THEMES.items():
    for icon, label in BADGES:
        path = re.search(r' d="([^"]+)"', (SRC / f"icon-{icon}.svg").read_text()).group(1)
        tw = round(text_width(label, 13), 1)
        w = round(tw + 41)
        (ASSETS / f"badge-{icon}-{theme}.svg").write_text(svg(w, 28 + GAP, label, (
            f'<rect x=".5" y=".5" width="{w - 1}" height="27" rx="6" fill="{c["card"]}" stroke="{c["line"]}"/>'
            f'<path transform="translate(10 6.5) scale(.625)" fill="{c["ink"]}" d="{path}"/>'
            f'<text x="31" y="18.5" font-size="13" fill="{c["ink"]}" textLength="{tw}">{label}</text>'
        )), encoding="utf-8")

    for key, name, lines, stack, image, box in CARDS:
        desc = "".join(
            f'<text x="16" y="{SHOT_H + 51 + i * 18}" font-size="13" fill="{c["soft"]}">{line}</text>'
            for i, line in enumerate(lines)
        )
        (ASSETS / f"card-{key}-{theme}.svg").write_text(svg(W, H + GAP, f"{name}. {' '.join(lines)}", (
            f'<clipPath id="r"><rect width="{W}" height="{H}" rx="10"/></clipPath>'
            f'<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{c["card"]}"/>'
            f'<image width="{W}" height="{SHOT_H}" href="data:image/jpeg;base64,{shot(image, box)}"/>'
            f'<path d="M0 {SHOT_H}.5H{W}" stroke="{c["line"]}"/></g>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="9.5" fill="none" stroke="{c["line"]}"/>'
            f'<text x="16" y="{SHOT_H + 29}" font-size="16" font-weight="600" fill="{c["ink"]}">{name}</text>'
            f'{desc}<text x="16" y="{H - 16}" font-size="12" fill="{c["ink"]}">{stack}</text>'
        )), encoding="utf-8")
