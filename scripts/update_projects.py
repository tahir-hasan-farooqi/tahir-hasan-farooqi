"""Refresh the live public projects table inside README.md safely."""

from __future__ import annotations

import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

USERNAME = "tahir-hasan-farooqi"
SKIP_REPOS = {USERNAME, f"{USERNAME}.github.io"}
README_PATH = pathlib.Path("README.md")
START_MARKER = "<!-- PROJECTS:START -->"
END_MARKER = "<!-- PROJECTS:END -->"


def clean_cell(value: str | None) -> str:
    if not value:
        return "—"
    return re.sub(r"\s+", " ", value).replace("|", "\\|").strip()


def fetch_repos(username: str) -> list[dict]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "hasan-profile-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    url = f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated&type=owner"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_table(repos: list[dict]) -> str:
    filtered = [
        r for r in repos
        if r.get("name") not in SKIP_REPOS
        and not r.get("fork")
        and not r.get("private")
        and not r.get("archived")
    ]
    filtered.sort(key=lambda r: (int(r.get("stargazers_count", 0)), r.get("updated_at", "")), reverse=True)

    rows = [
        f"| [{clean_cell(r.get('name'))}]({r.get('html_url', '')}) | "
        f"{clean_cell(r.get('description'))} | "
        f"⭐ {int(r.get('stargazers_count', 0))} | "
        f"🍴 {int(r.get('forks_count', 0))} | "
        f"{clean_cell(r.get('language'))} |"
        for r in filtered
    ]

    body = "\n".join(rows) if rows else "| _New bio-tool in progress_ | Hasan open-source lab | — | — | Python |"
    return f"| Project | Description | Stars | Forks | Language |\n|---|---|---|---|---|\n{body}"


def main() -> int:
    if not README_PATH.is_file():
        sys.stderr.write("README.md not found.\n")
        return 1

    content = README_PATH.read_text(encoding="utf-8")
    if START_MARKER not in content or END_MARKER not in content:
        sys.stderr.write("Project markers missing from README.md — skipping update.\n")
        return 0

    try:
        repos = fetch_repos(USERNAME)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        sys.stderr.write(f"GitHub API fetch warning (keeping current README): {exc}\n")
        return 0

    section = build_table(repos)
    pattern = re.compile(rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}", flags=re.S)
    updated = pattern.sub(f"{START_MARKER}\n{section}\n{END_MARKER}", content, count=1)

    if updated != content:
        README_PATH.write_text(updated, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
