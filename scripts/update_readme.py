"""Regenerate the PR tables in README.md from the GitHub search API."""
import json
import os
import re
import urllib.request

USER = "Kaustubh18111"
README = "README.md"


def search(query):
    url = "https://api.github.com/search/issues?per_page=100&sort=updated&q=" + urllib.request.quote(query)
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)["items"]


def table(items):
    if not items:
        return "_None right now._"
    rows = ["| Project | Change | Updated |", "| --- | --- | --- |"]
    for it in items:
        repo = it["repository_url"].split("repos/")[1]
        title = it["title"].replace("|", "\\|")
        rows.append(f"| [{repo}#{it['number']}]({it['html_url']}) | {title} | {it['updated_at'][:10]} |")
    return "\n".join(rows)


def replace(text, name, body):
    pattern = re.compile(rf"(<!-- {name}:start -->).*?(<!-- {name}:end -->)", re.S)
    return pattern.sub(lambda m: f"{m[1]}\n{body}\n{m[2]}", text)


def main():
    base = f"author:{USER} type:pr -user:{USER}"
    opened = search(f"{base} is:open")
    merged = search(f"{base} is:merged")
    with open(README, encoding="utf-8") as f:
        text = f.read()
    text = replace(text, "open", table(opened))
    text = replace(text, "merged", table(merged))
    with open(README, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
