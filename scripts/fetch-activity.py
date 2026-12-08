"""Fetch only information visible on the public GitHub profile."""

import argparse
import datetime as dt
import json
import os
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

USER = "kavinduumayanga"


def get(url):
    headers = {"User-Agent": "cloudops-profile", "Accept-Language": "en"}
    if url.startswith("https://api.github.com/") and os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return response.read()


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.dates, self.counts, self.target = {}, {}, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and "data-date" in a:
            self.dates[a["id"]] = a["data-date"]
        if tag == "tool-tip":
            self.target = a.get("for")

    def handle_data(self, data):
        if self.target in self.dates:
            match = re.match(r"(No|[\d,]+) contributions? on ", data.strip())
            if match:
                n = match[1]
                self.counts[self.dates[self.target]] = (
                    0 if n == "No" else int(n.replace(",", ""))
                )

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.target = None


def collect(today):
    first = today - dt.timedelta(days=364)
    counts = {}
    for year in range(first.year, today.year + 1):
        parser = Calendar()
        parser.feed(
            get(
                f"https://github.com/users/{USER}/contributions?from={year}-01-01&to={year}-12-31"
            ).decode()
        )
        counts.update(parser.counts)
    # A missing date is an error. Never present a failed request as zero activity.
    days = [counts[(first + dt.timedelta(days=i)).isoformat()] for i in range(365)]
    repos, languages = [], Counter()
    page = 1
    while True:
        batch = json.loads(
            get(
                f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}"
            )
        )
        repos.extend(r for r in batch if not r["private"] and not r["fork"])
        if len(batch) < 100:
            break
        page += 1
    for repo in repos:
        languages.update(json.loads(get(repo["languages_url"])))
    return {
        "user": USER,
        "through": today.isoformat(),
        "repositories": len(repos),
        "stars": sum(r["stargazers_count"] for r in repos),
        "language_bytes": dict(languages.most_common()),
        "days": days,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    data = collect(dt.datetime.now(dt.UTC).date())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, separators=(",", ":")) + "\n")
