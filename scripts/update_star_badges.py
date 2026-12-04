#!/usr/bin/env python3
"""Refresh local GitHub star badges used by README.md.

Each badge is a static SVG in assets/stars/. A repository whose star count cannot
be fetched keeps its previous badge, so a transient API failure never shows
"invalid" on the profile page.
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
OUT = ROOT / "assets" / "stars"
PATTERN = re.compile(r"assets/stars/([A-Za-z0-9_.-]+)__([A-Za-z0-9_.-]+)\.svg")


def fetch_stars(owner, repo, token):
    request = urllib.request.Request(
        f"https://api.github.com/repos/{owner}/{repo}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "star-badges"},
    )
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return int(json.load(response)["stargazers_count"])


def short(count):
    if count < 1000:
        return str(count)
    if count < 100000:
        return f"{count / 1000:.1f}".rstrip("0").rstrip(".") + "k"
    return f"{round(count / 1000)}k"


def width(text):
    return int(len(text) * 6.5 + 10)


def badge(count):
    label, value = "stars", short(count)
    lw, vw = width(label), width(value)
    total = lw + vw
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="20" role="img" '
        f'aria-label="{label}: {value}"><title>{label}: {count:,}</title>'
        f'<g shape-rendering="crispEdges"><rect width="{lw}" height="20" fill="#555"/>'
        f'<rect x="{lw}" width="{vw}" height="20" fill="#007ec6"/></g>'
        f'<g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" '
        f'text-rendering="geometricPrecision" font-size="11">'
        f'<text x="{lw / 2}" y="14">{label}</text>'
        f'<text x="{lw + vw / 2}" y="14">{value}</text></g></svg>\n'
    )


def main():
    token = os.environ.get("GITHUB_TOKEN", "")
    repos = sorted(set(PATTERN.findall(README.read_text())))
    if not repos:
        print("No local star badges referenced in README.md")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    failures = []
    for owner, repo in repos:
        path = OUT / f"{owner}__{repo}.svg"
        try:
            count = fetch_stars(owner, repo, token)
        except Exception as error:  # keep the previous badge
            failures.append(f"{owner}/{repo}: {error}")
            print(f"kept previous badge for {owner}/{repo}: {error}")
            continue
        path.write_text(badge(count))
        print(f"{owner}/{repo}: {count}")
    if failures and len(failures) == len(repos):
        print("All requests failed; badges unchanged.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
