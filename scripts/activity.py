"""Draw a dated GitHub report, with optional contribution snake from Platane/snk."""

import argparse
import json
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

from artwork import embedded, path, rect, svg, txt


def measures(data):
    days = data["days"]
    if len(days) != 365 or not all(type(n) is int and n >= 0 for n in days):
        raise ValueError("Expected a complete year of real contribution counts")
    date.fromisoformat(data["through"])
    run = longest = 0
    for n in days:
        run = run + 1 if n else 0
        longest = max(longest, run)
    if not days[-1]:  # Today is still in progress in UTC.
        run = 0
        for n in reversed(days[:-1]):
            if not n:
                break
            run += 1
    return sum(days), run, longest


def summary(data):
    total, current, longest = measures(data)
    langs = sorted(data["language_bytes"].items(), key=lambda item: -item[1])[:4]
    names = ", ".join(name for name, _ in langs) or "None recorded"
    return (
        f"Through **{data['through']} UTC**, GitHub recorded **{total:,} contributions** "
        f"in 365 days. My {data['repositories']} original public repositories received "
        f"{data['stars']} stars. My current streak is {current} days, and the longest "
        f"in this window is {longest} days. The leading languages by code bytes are {names}."
    )


def report(data, theme, snake=None):
    total, streak, longest = measures(data)
    w, h = 600, 322 if snake is None else 466
    b = (
        txt(20, 26, "GITHUB   /   PUBLIC ACTIVITY", 14, "green", 700)
        + txt(579, 26, data["through"] + " UTC", 12, "muted", extra='text-anchor="end"')
        + path("M1 40H599")
    )
    for x, val, label in [
        (20, data["repositories"], "Original repos"),
        (162, data["stars"], "Stars received"),
        (306, streak, "Current streak¹"),
        (452, longest, "Longest streak¹"),
    ]:
        b += txt(x, 79, str(val), 29, "ink", 700, "sans") + txt(
            x, 100, label, 12, "muted"
        )
    b += (
        path("M20 114H580")
        + txt(20, 139, "LANGUAGES", 12, "blue", 700)
        + txt(314, 139, "RECENT CONTRIBUTIONS", 12, "green", 700)
    )
    langs = data["language_bytes"]
    y = 166
    for name, n in sorted(langs.items(), key=lambda kv: -kv[1])[:4]:
        share = n / sum(langs.values())
        b += (
            txt(20, y, name, 13)
            + rect(125, y - 8, 80, 5, "edge", r=2)
            + rect(125, y - 8, max(1, round(80 * share)), 5, "blue", r=2)
            + txt(220, y, f"{share:.1%}", 12, "muted")
        )
        y += 23
    if not sum(langs.values()):
        b += txt(20, 167, "No language data.", 13, "muted")
    recent = data["days"][-84:]
    weeks = [sum(recent[i : i + 7]) for i in range(0, 84, 7)]
    for i, n in enumerate(weeks):
        bh = round(67 * n / max(1, max(weeks)))
        b += (
            f"<g><title>{n} contributions in week {i + 1} of 12</title>"
            + rect(
                315 + 22 * i,
                228 - max(2, bh),
                13,
                max(2, bh),
                "green" if n else "edge",
                r=2,
            )
            + "</g>"
        )
    b += txt(314, 250, "12 weeks ago", 11, "muted") + txt(
        579, 250, "Latest", 11, "muted", extra='text-anchor="end"'
    )
    b += path("M20 267H580") + txt(
        20, 290, f"{total:,} contributions  /  trailing 365 days", 15, "ink", 700
    )
    b += txt(
        20,
        310,
        "¹ Consecutive days within this window. Languages by code bytes.",
        12,
        "muted",
    )
    if snake:
        b += path("M20 331H580") + txt(
            20, 350, "CONTRIBUTION CALENDAR", 12, "muted", 700
        )
        b += embedded(snake, 16, 350, 568, 114, "snake")
        b += "<style>@media(prefers-reduced-motion:reduce){.c,.s,.u{animation:none!important}svg svg *{animation:none!important}}</style>"
    desc = (
        f"{data['repositories']} original public repositories, {data['stars']} stars, {total} contributions over 365 days. Current streak {streak} days, longest {longest} days. Top languages: "
        + ", ".join(list(langs)[:4])
    )
    return svg(w, h, "GitHub activity through " + data["through"], b, theme, desc)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("snapshot", type=Path)
    ap.add_argument("directory", type=Path)
    ap.add_argument(
        "--with-snake",
        action="store_true",
        help="Compose the daily report at the existing output-branch URLs",
    )
    a = ap.parse_args()
    data = json.loads(a.snapshot.read_text())
    for mode, suffix in [("light", ""), ("dark", "-dark")]:
        file = a.directory / (
            f"github-contribution-grid-snake{suffix}.svg"
            if a.with_snake
            else f"activity-{mode}.svg"
        )
        result = report(data, mode, file if a.with_snake else None)
        ET.fromstring(result)
        file.write_text(result)
    if a.with_snake:
        (a.directory / "README.md").write_text(
            "# GitHub activity\n\n"
            + summary(data)
            + "\n\n[Public snapshot data](snapshot.json) · [Contribution history](https://github.com/"
            + data["user"]
            + "#js-contribution-activity)\n"
        )
