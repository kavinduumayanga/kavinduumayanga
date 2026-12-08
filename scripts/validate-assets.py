"""Validate the checked-in portfolio or the publishable daily report. No dependencies."""

import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from activity import measures, summary
from artwork import ROOT


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_svg(file, accessible=True):
    root = ET.parse(file).getroot()
    require(root.tag.endswith("}svg"), f"Invalid SVG {file}")
    if accessible:
        require(
            root.get("viewBox")
            and root.find("{*}title") is not None
            and root.find("{*}desc") is not None,
            f"Missing accessible metadata in {file}",
        )
    ids = set()
    for node in root.iter():
        tag = node.tag.split("}")[-1]
        require(
            tag not in ("script", "foreignObject", "iframe"),
            f"Unsafe element in {file}",
        )
        if node.get("id"):
            require(
                node.get("id") not in ids, f"Duplicate id {node.get('id')} in {file}"
            )
            ids.add(node.get("id"))
        for key, val in node.attrib.items():
            require(not key.lower().startswith("on"), f"Event handler in {file}")
            if key.split("}")[-1] in ("href", "src"):
                require(val.startswith("#"), f"External resource in {file}")
    for link in re.findall(r"url\(#([^)]+)\)", file.read_text()):
        require(link in ids, f"Missing SVG paint reference #{link} in {file}")


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = set()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "img":
            require(attrs.get("alt", "").strip(), "Missing README image description")
        for key in ("src", "srcset", "href"):
            if key in attrs:
                self.refs.add(attrs[key])


def check_tree():
    readme = (ROOT / "README.md").read_text()
    require(
        "mailto:" not in readme
        and not re.search(r"[\w.+-]+@[\w.-]+\.[a-z]{2,}", readme),
        "Email in public profile",
    )
    parser = Images()
    parser.feed(readme)
    parser.refs.update(re.findall(r"\]\(([^)]+)\)", readme))
    for ref in parser.refs:
        if ref.startswith("#"):
            require(f'name="{ref[1:]}"' in readme, f"Missing anchor {ref}")
        elif urlsplit(ref).scheme:
            require(urlsplit(ref).scheme == "https", f"Non-HTTPS link {ref}")
        else:
            file = ROOT / ref
            require(file.is_file(), f"Missing README reference {ref}")
            if ref.endswith(".svg"):
                check_svg(file)
    for f in (ROOT / "assets").rglob("*.svg"):
        ET.parse(
            f
        )  # Includes preserved legacy illustrations and original provider artwork.
    profile = json.loads((ROOT / "config/profile.json").read_text())
    for c in profile["credentials"]:
        code, title, uid = c["code"], c["title"], c["credential_id"]
        require(
            re.fullmatch(r"[a-f0-9]{16}", uid) and uid in readme and title in readme,
            f"Missing credential {code}",
        )
    for project in profile["projects"]:
        require(
            project["repository"] in readme and project["title"] in readme,
            f"Missing project {project['repository']}",
        )
    data = json.loads((ROOT / "assets/stats/snapshot.json").read_text())
    require(summary(data) in readme, "Saved report text does not match its data")
    workflow = (ROOT / ".github/workflows/snake.yml").read_text()
    for action in re.findall(r"uses:\s*([^\s#]+)", workflow):
        require(re.search(r"@[a-f0-9]{40}$", action), f"Unpinned action {action}")
    # Streak semantics include yesterday while today remains open.
    for tail, expect in [
        ([1, 1, 0], (2, 2)),
        ([1, 0, 0], (0, 1)),
        ([1, 0, 1, 1], (2, 2)),
        ([], (0, 0)),
    ]:
        require(
            measures({"days": [0] * (365 - len(tail)) + tail, "through": "2026-01-01"})[
                1:
            ]
            == expect,
            "Streak regression",
        )
    print(f"Portfolio valid. Checked {len(parser.refs)} distinct README references.")


def check_reports(directory):
    data = json.loads((directory / "snapshot.json").read_text())
    expected = summary(data)
    require(
        expected in (directory / "README.md").read_text(),
        "Published text differs from snapshot",
    )
    for suffix in ("", "-dark"):
        p = directory / f"github-contribution-grid-snake{suffix}.svg"
        check_svg(p)
        root = ET.parse(p).getroot()
        require(
            root.find("{*}svg") is not None and data["through"] in p.read_text(),
            f"Incomplete daily report {p}",
        )
    print("Daily light, dark and text reports valid.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--reports", type=Path)
    args = ap.parse_args()
    check_reports(args.reports) if args.reports else check_tree()
