"""Draws recent contributions, one point per week, and saves the daily counts
that the interactive page (docs/index.html) reads. Standard library only.

Needs GITHUB_TOKEN. The daily workflow runs this.
"""
import json
import os
import urllib.request
from datetime import date
from pathlib import Path

from theme import THEMES, svg

LOGIN = os.environ.get("PROFILE_LOGIN", "Dhyey2907")
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
weeks{contributionDays{date contributionCount}}}}}}"""

WEEKS = 20
W, H = 812, 280
LEFT, RIGHT, TOP, BOTTOM = 52, 788, 76, 236


def fetch():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        {"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-graph"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        reply = json.load(response)
    if reply.get("errors"):
        raise SystemExit(f"GitHub returned an error: {reply['errors']}")
    return reply["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def nice_step(top):
    """The smallest round step that covers `top` in at most four steps."""
    return next(s for s in (n * 10**p for p in range(7) for n in (1, 2, 5)) if s * 4 >= top)


def smooth(points):
    """A curve through every point that never dips below or overshoots a value."""
    d = f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        mid = (x0 + x1) / 2
        d += f"C{mid:.1f} {y0:.1f} {mid:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    return d


def draw(calendar, c):
    weeks = [w["contributionDays"] for w in calendar["weeks"]][-WEEKS:]
    sums = [sum(d["contributionCount"] for d in week) for week in weeks]
    step = nice_step(max(max(sums), 1))
    top = step * max(1, -(-max(sums) // step))

    def x(i):
        return LEFT + (RIGHT - LEFT) * i / (len(sums) - 1)

    def y(v):
        return BOTTOM - (BOTTOM - TOP) * v / top

    grid = "".join(
        f'<path d="M{LEFT} {y(v):.1f}H{RIGHT}" stroke="{c["grid"]}" stroke-dasharray="2 3"/>'
        f'<text x="{LEFT - 10}" y="{y(v) + 4:.1f}" font-size="11" text-anchor="end" fill="{c["soft"]}">{v}</text>'
        for v in range(0, top + 1, step)
    )
    months, last = "", None
    for i, week in enumerate(weeks):
        day = date.fromisoformat(week[0]["date"])
        if day.month != last and (last or day.day <= 7):
            months += (f'<text x="{x(i):.1f}" y="{BOTTOM + 22}" font-size="11" text-anchor="middle" '
                       f'fill="{c["soft"]}">{day:%b}</text>')
        last = day.month
    points = [(x(i), y(v)) for i, v in enumerate(sums)]
    dots = "".join(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3"/>' for (px, py), v in zip(points, sums) if v)
    total = f'{sum(sums):,}'
    return svg(W, H, f"{total} contributions in the last {WEEKS} weeks", (
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="9.5" fill="{c["card"]}" stroke="{c["line"]}"/>'
        f'<text x="24" y="40" font-size="16" font-weight="600" fill="{c["ink"]}">{total} contributions in the last {WEEKS} weeks</text>'
        f'<text x="{RIGHT}" y="40" font-size="12" text-anchor="end" fill="{c["soft"]}">per week</text>'
        f'{grid}{months}<path d="{smooth(points)}" fill="none" stroke="{c["ink"]}" stroke-width="2"/>'
        f'<g fill="{c["ink"]}">{dots}</g>'
    ))


if __name__ == "__main__":
    data = fetch()
    weeks = [[[d["date"], d["contributionCount"]] for d in w["contributionDays"]] for w in data["weeks"]]
    (ROOT / "docs" / "data.json").write_text(json.dumps({"login": LOGIN, "weeks": weeks}), encoding="utf-8")
    for theme, colours in THEMES.items():
        (ASSETS / f"graph-{theme}.svg").write_text(draw(data, colours), encoding="utf-8")
