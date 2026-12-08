"""Regenerate profile illustrations and the data-driven README sections offline."""

import json
import re
from html import escape

from activity import report, summary
from artwork import (
    ROOT,
    dot,
    embedded,
    hero,
    icon,
    lifecycle,
    path,
    svg,
    txt,
    write,
)

P = json.loads((ROOT / "config/profile.json").read_text())
BASE = "https://github.com/kavinduumayanga/"
LEARN = "https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/"


def img(ref, alt, width):
    return f'<img src="{ref}" alt="{escape(alt, quote=True)}" width="{width}">'


def row(cards):
    return "<p>\n" + "\n".join(cards) + "\n</p>"


def toolbox(i, title, items, status):
    w, h = 316, max(163, 71 + ((len(items) + 1) // 2) * 23)
    b = txt(
        15,
        22,
        f"{i:02}   /   " + status.upper(),
        10,
        "blue" if status == "learning" else "green",
        700,
    )
    b += txt(15, 46, title, 16, "ink", 700, "sans") + path("M15 56H301")
    for j, (key, label) in enumerate(items):
        x = 16 + (j % 2) * 145
        y = 66 + (j // 2) * 23
        b += icon(key, x, y, 20) + txt(x + 26, y + 15, label, 13, "ink", 400, "sans")
    return svg(w, h, title, b, desc=", ".join(it[1] for it in items))


def cert(code, title, provider, lines):
    w, h = 316, 105
    b = embedded(
        ROOT / f"assets/certifications/{code}-badge.svg", 14, 17, 66, 70, "badge"
    )
    b += path("M92 19V86") + txt(
        106, 29, f"{provider.upper()}   /   {code}", 12, "blue", 700
    )
    for i, t in enumerate(lines):
        b += txt(106, 56 + 21 * i, t, 20, "ink", 700, "sans")
    return svg(w, h, title, b)


def project(i, lines, category, icons, highlight):
    w, h = 354, 169
    b = txt(16, 25, f"{i:02}   /   " + category, 11, "green", 700)
    b += txt(330, 25, "↗", 19, "blue", 700)
    for j, line in enumerate(lines):
        b += txt(16, 61 + 24 * j, line, 21, "ink", 700, "sans")
    b += txt(16, 110, highlight, 12, "blue")
    b += path("M16 125H338")
    for j, key in enumerate(icons):
        b += icon(key, 16 + 31 * j, 134, 23)
    b += txt(337, 150, "VIEW REPOSITORY", 11, "muted", extra='text-anchor="end"')
    return svg(w, h, " ".join(lines), b)


def make():
    for theme in ["light", "dark"]:
        for mobile in [False, True]:
            if mobile and theme == "light":
                continue
            suffix = "mobile" if mobile else theme
            palette = "auto" if mobile else theme
            write(f"assets/banners/terminal-{suffix}.svg", hero(mobile, palette))
            write(
                f"assets/animations/lifecycle-{suffix}.svg", lifecycle(mobile, palette)
            )
    sections = {}
    cards = []
    for i, group in enumerate(P["toolbox"], 1):
        title, items = group["category"], group["items"]
        f = f"assets/toolbox/group-{i}.svg"
        write(f, toolbox(i, title, items, group["status"]))
        cards.append(img(f, title + " — " + ", ".join(it[1] for it in items), 316))
    sections["toolbox"] = row(cards)
    cards = []
    for credential in P["credentials"]:
        code, title, provider, lines, uid = (
            credential[k]
            for k in ("code", "title", "provider", "lines", "credential_id")
        )
        f = f"assets/certifications/{code}.svg"
        write(f, cert(code, title, provider, lines))
        cards.append(
            f'<a href="{LEARN + uid}">'
            + img(f, f"Verify {code} — {title}", 316)
            + "</a>"
        )
    links = [
        f"- [{c['code']} — {c['title']}]({LEARN + c['credential_id']})"
        for c in P["credentials"]
    ]
    sections["credentials"] = (
        row(cards)
        + "\n\n<details>\n<summary>Credential verification links</summary>\n\n"
        + "\n".join(links)
        + "\n\n</details>"
    )
    blocks = []
    for i, p in enumerate(P["projects"], 1):
        repo, title, lines, category, icons, highlight = (
            p[k]
            for k in ("repository", "title", "lines", "category", "icons", "highlight")
        )
        f = f"assets/projects/{repo}.svg"
        write(f, project(i, lines, category, icons, highlight))
        blocks.append(
            f'<a href="{BASE + repo}">' + img(f, title + " repository", 354) + "</a>"
        )
    blocks = [row(blocks), ""] + [
        f"- **[{p['title']}]({BASE + p['repository']})** — {p['description']}"
        for p in P["projects"]
    ]
    sections["projects"] = "\n".join(blocks)
    cards = []
    for i, metric in enumerate(P["impact"], 1):
        value, label = metric["value"], metric["label"]
        f = f"assets/impact/metric-{i}.svg"
        b = (
            txt(14, 22, f"COMMUNITY   /   0{i}", 11, "muted")
            + dot(201, 18, 3, "green")
            + txt(14, 64, value, 42, "green" if i != 2 else "blue", 700, "sans")
        )
        lines = (
            ["Microsoft & GitHub", "certifications"]
            if label == "Microsoft & GitHub certifications"
            else [label]
        )
        for j, line in enumerate(lines):
            b += txt(14, 85 + 16 * j, line, 14, "ink", 600, "sans")
        write(f, svg(218, 115, label, b))
        cards.append(img(f, f"{value} {label}", 218))
    sections["impact"] = row(cards)
    data = json.loads((ROOT / "assets/stats/snapshot.json").read_text())
    sections["snapshot"] = summary(data)
    source = (ROOT / "README.md").read_text()
    for key, body in sections.items():
        pat = rf"(<!-- {key}:start -->).*?(<!-- {key}:end -->)"
        source, n = re.subn(
            pat,
            lambda m, body=body: m[1] + "\n" + body + "\n" + m[2],
            source,
            flags=re.DOTALL,
        )
        if n != 1:
            raise ValueError(f"Expected one README block for {key}")
    write("README.md", source)
    for mode in ["light", "dark"]:
        write(f"assets/stats/activity-{mode}.svg", report(data, mode))


if __name__ == "__main__":
    make()
