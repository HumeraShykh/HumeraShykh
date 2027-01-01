#!/usr/bin/env python3
"""Refresh the "Latest work" block in the profile README.

Fetches HumeraShykh's public repositories from the GitHub API and rewrites only
the content between the <!-- LATEST:START --> and <!-- LATEST:END --> markers in
README.md. Uses only the Python standard library. If GITHUB_TOKEN is set, it is
sent with the request (the built-in Actions token is enough).
"""

import json
import os
import sys
import urllib.request
from pathlib import Path

USER = "HumeraShykh"
README = Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- LATEST:START -->"
END = "<!-- LATEST:END -->"
LIMIT = 6
SKIP = {USER.lower()}  # the profile repo itself


def fetch_repos():
    repos = []
    page = 1
    while True:
        url = (
            f"https://api.github.com/users/{USER}/repos"
            f"?type=owner&sort=pushed&per_page=100&page={page}"
        )
        req = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": f"{USER}-profile-readme",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=30) as resp:
            batch = json.load(resp)
        repos.extend(batch)
        if len(batch) < 100:
            return repos
        page += 1


def escape(text):
    """Escape characters that would break a Markdown table cell or HTML."""
    text = " ".join(text.split())
    for old, new in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;"), ("|", "\\|")):
        text = text.replace(old, new)
    return text


def pick(repos):
    chosen = []
    for repo in repos:
        if repo.get("fork") or repo.get("private"):
            continue
        if repo["name"].lower() in SKIP:
            continue
        if not (repo.get("description") or "").strip():
            continue
        chosen.append(repo)
    chosen.sort(key=lambda r: r.get("pushed_at") or "", reverse=True)
    return chosen[:LIMIT]


def render(repos):
    lines = ["", "| Repository | What it is |", "| :--- | :--- |"]
    for repo in repos:
        lines.append(
            f"| [{repo['name']}]({repo['html_url']}) | {escape(repo['description'])} |"
        )
    lines.append("")
    return "\n".join(lines)


def main():
    text = README.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1:
        sys.exit("README.md must contain exactly one LATEST:START and one LATEST:END marker.")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)

    repos = pick(fetch_repos())
    if not repos:
        sys.exit("No matching repositories returned; leaving README.md unchanged.")

    new_text = head + START + render(repos) + END + tail
    if new_text == text:
        print("Latest work is already up to date.")
        return
    README.write_text(new_text, encoding="utf-8")
    print("Updated Latest work:", ", ".join(r["name"] for r in repos))


if __name__ == "__main__":
    main()
