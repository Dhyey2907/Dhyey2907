"""Colours and helpers shared by the profile images."""

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

THEMES = {
    "dark": {"card": "#0a0a0a", "line": "#26282c", "ink": "#ffffff", "soft": "#9a9fa6", "grid": "#26282c"},
    "light": {"card": "#ffffff", "line": "#d1d5da", "ink": "#0a0a0a", "soft": "#59636e", "grid": "#e4e7eb"},
}


def svg(width, height, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{label}" font-family="{FONT}">{body}</svg>\n'
    )
