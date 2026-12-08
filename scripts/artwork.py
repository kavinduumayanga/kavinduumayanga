"""Small SVG drawing primitives used by both the portfolio and its daily report."""

import re
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ET.register_namespace("", "http://www.w3.org/2000/svg")
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
DARK = "--bg:#0D1117;--panel:#161B22;--edge:#30363D;--ink:#E6EDF3;--muted:#8B949E;--green:#00E5A0;--blue:#38BDF8;--wash:#132B2B;--plate:#143447"
LIGHT = "--bg:#F6F8FA;--panel:#FFFFFF;--edge:#CCD4DA;--ink:#152431;--muted:#485C69;--green:#007551;--blue:#096993;--wash:#E1F3EA;--plate:#D7EAF4"


def col(color):
    return color if color.startswith("#") or color == "none" else f"var(--{color})"


def rect(x, y, w, h, fill="panel", stroke="none", r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{col(fill)}" stroke="{col(stroke)}"/>'


def txt(x, y, s, size=14, color="ink", weight=400, face="mono", extra=""):
    return f'<text x="{x}" y="{y}" class="{face}" fill="{col(color)}" font-size="{size}" font-weight="{weight}" {extra}>{escape(str(s))}</text>'


def path(d, stroke="edge", width=1, fill="none", extra=""):
    return f'<path d="{d}" stroke="{col(stroke)}" stroke-width="{width}" fill="{col(fill)}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def dot(x, y, r, color):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col(color)}"/>'


def svg(w, h, title, body, theme="auto", desc=""):
    colors = LIGHT if theme == "light" else DARK
    style = ":root{" + colors + "}"
    if theme == "auto":
        style += "@media(prefers-color-scheme:light){:root{" + LIGHT + "}}"
    style += ".mono{font-family:ui-monospace,Menlo,Consolas,monospace}.sans{font-family:Arial,Helvetica,sans-serif}"
    style += ".signal{opacity:0}@media(prefers-reduced-motion:no-preference){.signal{stroke-dasharray:4 130;animation:flow 3.5s linear 1}.cursor{animation:blink 1s step-end 4}.boot{animation:boot .5s both;animation-delay:var(--delay)}}@keyframes flow{0%{stroke-dashoffset:134;opacity:0}15%,85%{opacity:.8}100%{stroke-dashoffset:0;opacity:0}}@keyframes blink{50%{opacity:.15}}@keyframes boot{from{opacity:0}to{opacity:1}}"
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="ttl desc"><title id="ttl">{escape(title)}</title><desc id="desc">{escape(desc or title)}</desc><style>{style}</style>{rect(1, 1, w - 2, h - 2, "bg", "edge", 12)}{body}</svg>\n'


def embedded(file, x, y, w, h, prefix):
    root = ET.parse(file).getroot()
    if "viewBox" not in root.attrib:
        root.set("viewBox", f"0 0 {root.get('width')} {root.get('height')}")
    root.attrib.update(x=str(x), y=str(y), width=str(w), height=str(h))
    raw = ET.tostring(root, encoding="unicode")
    for old in sorted(re.findall(r'\bid="([^"]+)"', raw), key=len, reverse=True):
        raw = raw.replace(f'id="{old}"', f'id="{prefix}-{old}"')
        raw = re.sub(
            r"#" + re.escape(old) + r'(?=[)"\s])', "#" + prefix + "-" + old, raw
        )
    return raw


def icon(name, x, y, size=26):
    return rect(x, y, size, size, "#F6F8FA", "none", 5) + embedded(
        ROOT / f"assets/icons/{name}.svg", x + 2, y + 2, size - 4, size - 4, f"i{x}-{y}"
    )


def stack():
    # Isometric network drawing. All three planes share the same projection.
    art = ""
    for k in range(7):
        t = k / 6
        art += path(
            f"M{20 + 112 * t:.1f} {177 - 58 * t:.1f}l131 66 M{20 + 131 * t:.1f} {177 + 66 * t:.1f}l112 -58",
            "edge",
            0.8,
        )
    for y, face in [(157, "panel"), (127, "plate"), (97, "wash")]:
        art += path(f"M35 {y} l86 -44 109 55 -87 44z", "blue", 1.5, face)
        art += path(f"M35 {y} v11 l108 55 v-11z", "blue", 1.2, "panel")
        art += path(f"M143 {y + 55} l87 -44 v11 l-87 44z", "blue", 1.2, "plate")
        for i in range(3):
            art += dot(54 + i * 7, y + 14 + i * 3.5, 1.5, "green")
    art += path(
        "M76 91h80a16 16 0 0 0 0-32h-2a27 27 0 0 0-52-9 19 19 0 0 0-28 18 12 12 0 0 0 2 23z",
        "green",
        2.5,
        "bg",
    )
    for d, x, y in [
        ("M186 113l44 -23v-34l27 -14", 257, 42),
        ("M89 172l-29 15 -40 -20", 20, 167),
        ("M193 166l37 19 33 -17", 263, 168),
    ]:
        art += (
            path(d, "blue", 1.4)
            + path(d, "green", 2, extra='class="signal"')
            + dot(x, y, 5, "bg")
            + dot(x, y, 2.7, "green")
        )
    return art


def hero(mobile, theme):
    w, h = (400, 452) if mobile else (1000, 426)
    left = 20 if mobile else 36
    b = path(f"M1 40H{w - 1}")
    for i, c in enumerate(["#F06D69", "#EAB854", "#56BC89"]):
        b += dot(left + i * 13, 21, 4, c)
    b += txt(left + 52, 25, "kavindu@cloudops: ~", 12, "muted")
    if not mobile:
        b += txt(770, 25, "CLOUDOPS  /  ENGINEERING LOG", 12, "muted")
    b += txt(left, 70, "CLOUDOPS TERMINAL     /     FIELD NOTES 01", 12, "green", 700)
    b += txt(left, 100, "kavindu@cloudops:~$ whoami", 14, "muted")
    size = 49 if mobile else 77
    y = 155 if mobile else 178
    b += txt(left - 2, y, "KAVINDU", size, "ink", 750, "sans")
    b += txt(left - 2, y + size * 0.92, "UMAYANGA", size, "ink", 750, "sans")
    cursor_x = 305 if mobile else 483
    b += f'<g class="cursor">{rect(cursor_x, y + size * 0.92 - 10, 18 if mobile else 25, 6, "green")}</g>'
    b += txt(
        left,
        237 if mobile else 292,
        "Aspiring Cloud & DevOps Engineer",
        19 if mobile else 25,
        "green",
        700,
        "sans",
    )
    b += txt(
        left,
        263 if mobile else 321,
        "Microsoft Senior Student Ambassador",
        16 if mobile else 19,
        "ink",
        400,
        "sans",
    )
    if mobile:
        b += '<g transform="translate(296 98) scale(.32)">' + stack() + "</g>"
        for i, line in enumerate(
            [
                "Automate everything. Build resilient",
                "infrastructure. Deploy with confidence.",
            ]
        ):
            b += txt(left, 291 + i * 18, line, 13, "muted", 400, "sans")
    else:
        b += '<g transform="translate(650 56) scale(1.18)">' + stack() + "</g>"
        b += txt(
            left,
            348,
            "Automate everything. Build resilient infrastructure. Deploy with confidence.",
            15,
            "muted",
            400,
            "sans",
        )
    top = 332 if mobile else 373
    b += path(f"M1 {top}H{w - 1}")
    for i, s in enumerate(
        [
            "Initializing CloudOps environment…",
            "Loading infrastructure modules…",
            "Establishing cloud connection…",
            "System ready.",
        ]
    ):
        x = left if mobile else left + (i % 2) * 357
        yy = top + 24 + (i if mobile else i // 2) * (23 if mobile else 18)
        b += (
            f'<g class="boot" style="--delay:{i * 0.38}s">'
            + txt(x, yy, f"0{i + 1}", 10, "blue")
            + "</g>"
            + txt(x + 26, yy, s, 12, "green" if i == 3 else "muted")
        )
    if not mobile:
        b += txt(802, 404, "LK  /  SLIIT", 14, "blue")
    return svg(
        w,
        h,
        "Kavindu Umayanga · CloudOps Terminal",
        b,
        theme,
        "Aspiring Cloud & DevOps Engineer and Microsoft Senior Student Ambassador. A cloud connects to three infrastructure layers.",
    )


def lifecycle(mobile, theme):
    cols = 2 if mobile else 4
    w = 348 if mobile else 856
    cell = (w - 64) / cols
    stages = [
        "PLAN",
        "CODE",
        "BUILD",
        "TEST",
        "RELEASE",
        "DEPLOY",
        "OPERATE",
        "MONITOR",
    ]
    labels = [
        "Define",
        "Version",
        "Package",
        "Validate",
        "Tag",
        "Deliver",
        "Run",
        "Observe",
    ]
    points = []
    for i in range(8):
        row, c = divmod(i, cols)
        points.append(
            (
                32 + (c if row % 2 == 0 else cols - 1 - c) * cell + cell / 2,
                66 + row * 63,
            )
        )
    h = int(points[-1][1] + 67)
    b = txt(18, 25, "DELIVERY CYCLE    /    08 STAGES", 12, "muted")
    for i, ((x, y), (nx, ny)) in enumerate(zip(points, points[1:] + points[:1])):
        color = "green" if i < 4 else "blue"
        d = f"M{x} {y} L{nx} {ny}" if i < 7 else f"M{x} {y} H16 V{ny} H{nx}"
        b += path(d, color, 1.6) + path(d, "ink", 1.5, extra='class="signal"')
        if i < 7:
            mx, my = (x + nx) / 2, (y + ny) / 2
            arrow = (
                "l-3 -4 6 0z" if y != ny else "l-5 -3 0 6z" if nx > x else "l5 -3 0 6z"
            )
            b += path(f"M{mx} {my} " + arrow, color, 1, color)
    route = "M" + " L".join(f"{x} {y}" for x, y in points) + f" H16 V{points[0][1]} Z"
    b += f'<g class="packet"><circle r="4" fill="var(--green)" opacity="0"><animateMotion path="{route}" dur="4.5s"/><animate attributeName="opacity" values="0;1;1;0" dur="4.5s"/></circle></g>'
    b += "<style>@media(prefers-reduced-motion:reduce){.packet{display:none}}</style>"
    for i, (x, y) in enumerate(points):
        b += (
            rect(x - 54, y - 20, 108, 42, "panel", "edge", 6)
            + txt(x - 44, y - 1, f"{i + 1:02}", 10, "muted")
            + txt(x - 23, y, stages[i], 14, "green" if i < 4 else "blue", 700)
            + txt(x - 23, y + 15, labels[i], 11, "muted")
        )
    b += txt(20, h - 15, "↳  Monitoring informs the next plan.", 13, "blue")
    return svg(
        w,
        h,
        "DevOps lifecycle and feedback loop",
        b,
        theme,
        "Plan, code, build, test, release, deploy, operate and monitor. Observations feed planning.",
    )


def write(rel, content):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content)
