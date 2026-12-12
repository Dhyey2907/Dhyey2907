"""Writes README.md. Edit the text here, then run it."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIVE = "https://dhyey2907.github.io/Dhyey2907/"


def picture(name, alt, width=None):
    size = f' width="{width}"' if width else ""
    return (f'<picture><source media="(prefers-color-scheme: light)" srcset="assets/{name}-light.svg">'
            f'<img src="assets/{name}-dark.svg" alt="{alt}"{size}></picture>')


badges = [("rust", "Rust"), ("typescript", "TypeScript"), ("react", "React"), ("tauri", "Tauri"),
          ("python", "Python"), ("tailwindcss", "Tailwind"), ("astro", "Astro"), ("vite", "Vite")]
cards = [
    ("atlas", "https://dhyey2907.github.io/atlas-download/",
     "Atlas: a voice assistant for Windows. Hold a key, ask, hear the answer. Built with Python and React."),
    ("dock", "https://github.com/Dhyey2907/dock",
     "Dock: a glass dock that replaces the Windows 11 taskbar. Built with Tauri, Rust and React."),
    ("overline", "https://dhyey2907.github.io/",
     "Overline: a bar at the top of the screen that opens when something needs you. Built with Tauri, Rust and React."),
]
more = [
    ("Velora Studio website", "https://velora-studio.pages.dev"),
    ("Scroll Cinema, a Claude Code skill", "https://github.com/Dhyey2907/claude-skill-scroll-cinema"),
    ("Nanoparticle toxicity model", "https://github.com/Dhyey2907/nanoparticle-toxicity-model"),
]

nl = "\n"
(ROOT / "README.md").write_text(f"""<h1 align="center">Dhyey</h1>

<p align="center"><b>I build desktop apps, client websites and AI assistants.</b></p>

<p align="center">
{nl.join(picture(f"badge-{k}", label) for k, label in badges)}
</p>

<br>

<p align="center">
{nl.join(f'<a href="{url}">{picture(f"card-{k}", alt, 268)}</a>' for k, url, alt in cards)}
</p>

<p align="center">
<a href="{LIVE}">{picture("graph", "My recent GitHub contributions, by week. Opens the interactive graph.", 812)}</a>
</p>

<p align="center"><a href="{LIVE}">Open the interactive graph</a></p>

<br>

<p align="center">
{(" · ").join(f'<a href="{url}">{label}</a>' for label, url in more)}
</p>
""", encoding="utf-8", newline="\n")
