"""Optional network check. Requires an authenticated GitHub CLI for the Markdown API."""

import argparse
import json
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from artwork import ROOT


class Markup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.images, self.variants = set(), [], []
        self.named = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("name"):
            self.named.add(a["name"])
        if tag == "a" and a.get("href"):
            self.links.add(a["href"])
        if tag == "img":
            self.images.append((a["src"], a.get("alt")))
        if tag == "source":
            self.variants.append(a["srcset"])


def request(url):
    with urlopen(
        Request(url, headers={"User-Agent": "cloudops-profile-review"}), timeout=30
    ) as r:
        return r.read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--save-html", type=Path)
    a = ap.parse_args()
    rendered = subprocess.check_output(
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
    if a.save_html:
        a.save_html.write_text(rendered)
    source = Markup()
    source.feed((ROOT / "README.md").read_text())
    result = Markup()
    result.feed(rendered)
    if source.images != result.images or source.variants != result.variants:
        raise ValueError("GitHub changed the image markup")
    if not all(alt for _, alt in result.images):
        raise ValueError("Missing alternative text")
    refs = result.links | set(result.variants) | {url for url, _ in result.images}
    for ref in sorted(refs):
        if ref.startswith("#"):
            if not ({ref[1:], "user-content-" + ref[1:]} & result.named):
                raise ValueError(f"Missing rendered anchor {ref}")
        elif ref.startswith("https://"):
            try:
                request(ref)
            except HTTPError as e:
                if ref.startswith("https://www.linkedin.com/") and e.code in (
                    403,
                    429,
                    999,
                ):
                    print(f"LinkedIn blocks this automated check (HTTP {e.code}).")
                else:
                    raise
            else:
                print("OK", ref)
        elif not (ROOT / ref).is_file():
            raise ValueError(f"Missing {ref}")
    profile = json.loads(
        request("https://learn.microsoft.com/api/profiles/kavinduumayanga-3537")
    )
    cfg = json.loads((ROOT / "config/profile.json").read_text())
    for cert in cfg["credentials"]:
        data = json.loads(
            request(
                "https://learn.microsoft.com/api/credentials/" + cert["credential_id"]
            )
        )
        if not (
            data["userId"] == profile["userId"]
            and data["title"] == cert["title"]
            and data["credentialStatus"] == "Active"
        ):
            raise ValueError(f"Credential changed. Review {cert['code']}.")
    print(
        f"GitHub retained all {len(result.images)} images and {len(result.variants)} picture sources. All credential records match."
    )


if __name__ == "__main__":
    main()
