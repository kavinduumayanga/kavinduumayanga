"""Optional local preview. Requires gh, Playwright with Chromium, and ImageMagick."""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlopen

from activity import report
from artwork import ROOT
from playwright.sync_api import sync_playwright

RAW = "https://raw.githubusercontent.com/kavinduumayanga/kavinduumayanga/"
PROFILE = "https://github.com/kavinduumayanga"


def run(browser, directory):
    # GH's API sanitizes markup. Only the draft images and fresh report are
    # substituted into the signed-out profile shell, in an isolated local browser.
    draft = subprocess.check_output(
        [
            "gh",
            "api",
            "markdown",
            "-f",
            "mode=gfm",
            "-f",
            "context=kavinduumayanga/kavinduumayanga",
            "-F",
            "text=@README.md",
        ],
        cwd=ROOT,
        text=True,
    )
    draft = draft.replace('="assets/', '="' + RAW + "draft/assets/")
    data = json.loads((ROOT / "assets/stats/snapshot.json").read_text())
    for theme, suffix, color in [
        ("dark", "-dark", "#00E5A0"),
        ("light", "", "#007551"),
    ]:
        name = f"github-contribution-grid-snake{suffix}.svg"
        with urlopen(RAW + "output/" + name, timeout=30) as r:
            from xml.etree import ElementTree as ET

            source = ET.fromstring(r.read())
        # This works with both the original snake and the upgraded output report.
        if source.find("{*}svg") is not None:
            source = source.find("{*}svg")
        import re

        raw = re.sub(
            r"--cs:[^;}]+", "--cs:" + color, ET.tostring(source, encoding="unicode")
        )
        path = directory / name
        path.write_text(raw)
        path.write_text(report(data, theme, path))
    for width, theme in [
        (1280, "dark"),
        (1280, "light"),
        (390, "dark"),
        (320, "light"),
        (768, "light"),
        (1024, "dark"),
    ]:
        page = browser.new_page(
            viewport={"width": width, "height": 1000},
            color_scheme=theme,
            reduced_motion="reduce",
        )

        def asset(route):
            file = (
                ROOT
                / "assets"
                / urlparse(route.request.url).path.split("/assets/", 1)[1]
            )
            route.fulfill(path=str(file), content_type="image/svg+xml")

        def daily(route):
            name = urlparse(route.request.url).path.rsplit("/", 1)[1]
            route.fulfill(path=str(directory / name), content_type="image/svg+xml")

        page.route(RAW + "draft/assets/**", asset)
        page.route(RAW + "output/github-contribution-grid-snake*.svg", daily)
        page.goto(PROFILE, wait_until="domcontentloaded")
        article = page.locator("article.markdown-body").first
        article.evaluate(
            """(el,[html,theme])=>{document.documentElement.dataset.colorMode=theme;
          document.documentElement.dataset.darkTheme='dark';document.documentElement.dataset.lightTheme='light';
          el.innerHTML=html;}""",
            [draft, theme],
        )
        article.locator("details").evaluate_all("(ds)=>ds.forEach(d=>d.open=true)")
        article.locator("img").evaluate_all(
            "(imgs)=>Promise.all(imgs.map(i=>i.decode()))"
        )
        page.wait_for_function("""()=>document.querySelector('article.markdown-body img').currentSrc.endsWith(
             innerWidth<=900 ? 'terminal-mobile.svg' : 'terminal-'+document.documentElement.dataset.colorMode+'.svg')""")
        assert article.evaluate(
            "a=>a.scrollWidth<=a.clientWidth+1 && [...a.querySelectorAll('pre')].every(e=>e.scrollWidth<=e.clientWidth+1)"
        )
        assert article.locator("img").evaluate_all(
            "(imgs)=>imgs.every(i=>i.naturalWidth && i.alt.length)"
        )
        article.locator("details").evaluate_all("(ds)=>ds.forEach(d=>d.open=false)")
        if (width, theme) in [(1280, "dark"), (1280, "light"), (390, "dark")]:
            # Full-page capture avoids moving GitHub's sticky navigation over the banner.
            page.wait_for_timeout(4700)
            page.evaluate("scrollTo(0,0)")
            bounds = article.bounding_box()
            png = directory / "page.png"
            page.screenshot(path=str(png), full_page=True)
            size = f"{round(bounds['width'])}x{round(bounds['height'])}+{round(bounds['x'])}+{round(bounds['y'])}"
            out = ROOT / f"docs/previews/profile-{width}-{theme}.png"
            out.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(
                ["magick", str(png), "-crop", size, "+repage", str(out)], check=True
            )
            if width == 1280 and theme == "dark":
                banner = article.locator("img").first.bounding_box()
                size = f"{round(banner['width'])}x{round(banner['height'])}+0+0"
                subprocess.run(
                    [
                        "magick",
                        str(out),
                        "-crop",
                        size,
                        "+repage",
                        str(out.with_name("terminal.png")),
                    ],
                    check=True,
                )
        print(f"{width}px {theme} passed", flush=True)
        page.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--channel", help="Optional installed browser, e.g. chrome")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        b = p.chromium.launch(channel=args.channel)
        run(b, Path(tmp))
        b.close()
