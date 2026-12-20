#!/usr/bin/env python3
"""Check a Hugo build: no URL the site ever served may break.

    python3 tools/check_site.py public

- production-urls.txt: every URL on the Jekyll site when it moved to Hugo
- moved-urls.txt: the ones that redirect on purpose, with their target
- WordPress redirects come from `aliases` in the posts
Also checks that every post is in either the English or the Romanian category.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

site = Path(sys.argv[1])
here = Path(__file__).parent
BASE = "https://tituscapilnean.ro"


def names(folder, cache={}):
    if folder not in cache:
        cache[folder] = {p.name for p in folder.iterdir()} if folder.is_dir() else set()
    return cache[folder]


def page(url):
    """The built file for a URL. Case-sensitive, like GitHub Pages, even on macOS."""
    path = unquote(urlparse(url).path)
    parts = [p for p in path.split("/") if p] + (["index.html"] if path.endswith("/") else [])
    cur = site
    for part in parts:
        if part not in names(cur):
            return None
        cur = cur / part
    return cur


def target(f):
    m = re.search(r'http-equiv="?refresh"? content="0; ?url=([^"]+)"', f.read_text(encoding="utf-8"))
    return m and m[1]


errors = []
merged = dict(line.split() for line in (here / "moved-urls.txt").read_text(encoding="utf-8").splitlines())
urls = (here / "production-urls.txt").read_text().split()
for url in urls + [BASE + p for p in ("/feed.xml", "/sitemap.xml", "/robots.txt", "/sw.min.js", "/CNAME", "/404.html")]:
    f = page(url)
    paged = re.fullmatch(BASE + r"/page(\d+)/", url)
    if not f:
        errors.append(f"missing: {url}")
    elif paged:
        to = target(f)
        if to != f"{BASE}/page/{paged[1]}/" or not page(to):
            errors.append(f"bad redirect: {url} -> {to}")
    elif unquote(urlparse(url).path) in merged:
        to = target(f)
        if not to or not page(to) or target(page(to)) or unquote(urlparse(to).path) != merged[unquote(urlparse(url).path)]:
            errors.append(f"bad redirect: {url} -> {to}")
    elif f.name == "index.html" and target(f):
        errors.append(f"is now a redirect: {url} -> {target(f)}")

aliases = 0
for post in Path("content/posts").glob("*.md"):
    front = post.read_text(encoding="utf-8").split("\n---\n")[0]
    if post.name != "_index.md":
        categories = re.search(r"^categories: \[(.*)\]", front, re.M)
        langs = {c.strip().strip("\"'") for c in categories[1].split(",")} if categories else set()
        if len(langs & {"English", "Romanian"}) != 1:
            errors.append(f"needs English or Romanian in categories: {post}")
    for alias in re.findall(r'^  - "(/\d{4}/\d{2}/.*/)"$', front, re.M):
        aliases += 1
        f = page(BASE + alias)
        to = f and target(f)
        if not to or not page(to) or unquote(urlparse(to).path) != f"/posts/{post.stem}/":
            errors.append(f"bad WordPress redirect: {alias} -> {to}")

print(f"{len(urls)} production URLs, {aliases} WordPress redirects, {len(errors)} errors")
print(*errors[:60], sep="\n")
sys.exit(bool(errors))
