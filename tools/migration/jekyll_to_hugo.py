#!/usr/bin/env python3
"""Move Jekyll posts in _posts/ to content/posts/ for Hugo.

Safe to rerun: it only touches what is still in the Jekyll folders, so posts
published on main during the migration are picked up by merging and rerunning.

    python3 tools/migration/jekyll_to_hugo.py [--wp-db PATH/structure.db]

- lastmod comes from git history, with the rules of _plugins/posts-lastmod-hook.rb
- aliases (old WordPress /YYYY/MM/slug/ URLs) come from the Archivarix database
"""
import argparse
import os
import re
import sqlite3
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
POSTS = ROOT / "_posts"
OUT = ROOT / "content" / "posts"
WP_DB = "/opt/homebrew/var/www/tituscapilnean_ro/.content.5jGCYXv6/structure.db"

# Archived URLs whose slug differs from the post that holds the content today.
WP_RENAMED = {
    "socoteala-din-online-nu-se-potriveste-cu-cea-sectia-de-votare": "socoteala-din-online-nu-se-potriveste-cu-cea-din-sectia-de-votare",
    "idont-care-raspunsul-apple-2": "idont-care-raspunsul-apple",
    "oita-zglobie-de-la-animest-2": "oita-zglobie-de-la-animest",
    "una-pe-zi-mm-cu-branding-rockerist-2": "una-pe-zi-mm-cu-branding-rockerist",
    "chile-lost-and-found-si-twitter-2": "chile-lost-and-found-si-twitter",
    "despre-importanta-facultatii-si-cum-sa-te-asiguri-ca-esti-angajabil": "despre-importanta-facultatii",
}

ARTICLES = """
SELECT DISTINCT request_uri FROM structure
WHERE hostname='tituscapilnean.ro' AND mimetype='text/html'
  AND request_uri GLOB '/20[0-9][0-9]/[0-9][0-9]/?*'
  AND request_uri NOT LIKE '%?%'
"""


def lastmod_dates(ref):
    """Newest commit date per post, for posts changed after they were added."""
    log = subprocess.run(
        ["git", "-c", "core.quotePath=false", "log", ref, "--invert-grep", "-F",
         "--grep=[skip lastmod]", "--format=@%ad", "--date=iso", "--name-only",
         "--", "_posts"],
        cwd=ROOT, check=True, capture_output=True, text=True).stdout
    dates, counts, date = {}, Counter(), None
    for line in log.splitlines():
        if line.startswith("@"):
            date = line[1:]
        elif line:
            counts[line] += 1
            dates.setdefault(line, date)
    return {Path(p).name: d for p, d in dates.items() if counts[p] > 1}


def sanitize(slug):
    """Same rules migrate.py used to turn a WordPress slug into a filename."""
    slug = re.sub(r"[–— ]", "-", slug)
    slug = re.sub(r"[^\w\-.]", "", slug)
    return re.sub(r"-{2,}", "-", slug).strip("-")


def wp_aliases(db_path, slugs):
    found, unmatched = defaultdict(set), []
    db = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    for (uri,) in db.execute(ARTICLES):
        m = re.fullmatch(r"(/\d{4}/\d{2}/)([^/]+)/?", uri)
        if not m:
            continue
        raw = unicodedata.normalize("NFC", unquote(m[2]))
        slug = WP_RENAMED.get(raw, sanitize(raw))
        if slug in slugs:
            found[slug].add(f"{m[1]}{raw}/")
        else:
            unmatched.append(uri)
    return found, sorted(unmatched)


def convert(path, slug, lastmod, aliases):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\s*-{3,}[ \t]*\n(.*?)\n-{3,}[ \t]*(?:\n|\Z)(.*)", text, re.S)
    if not m:
        sys.exit(f"No frontmatter: {path}")
    front, body = m.groups()
    lines = [l for l in front.split("\n") if not l.startswith("date: YYYY")]
    extra = []
    if lastmod:
        extra.append(f"lastmod: {lastmod}")
    if slug != slug.lower():  # Hugo lowercases paths, Jekyll kept the case
        extra.append(f'url: "/posts/{slug}/"')
    if aliases:
        extra.append("aliases:")
        extra += [f'  - "{a}"' for a in sorted(aliases)]
    at = next(i for i, l in enumerate(lines) if l.startswith("date:")) + 1
    lines[at:at] = extra
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wp-db", default=WP_DB)
    ap.add_argument("--ref", default="origin/main", help="branch holding the Jekyll history")
    args = ap.parse_args()

    posts = {re.sub(r"^\d{4}-\d{2}-\d{2}-", "", p.stem): p for p in sorted(POSTS.glob("*.md"))}
    lastmod = lastmod_dates(args.ref)
    aliases, unmatched = wp_aliases(args.wp_db, posts.keys() | {p.stem for p in OUT.glob("*.md")})
    # Convert everything first, so a bad post stops the run before any file moves
    converted = {}
    for slug, path in posts.items():
        if (OUT / f"{slug}.md").exists():
            sys.exit(f"Already converted: {slug}")
        converted[slug] = convert(path, slug, lastmod.get(path.name), aliases.get(slug))
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, text in converted.items():
        (OUT / f"{slug}.md").write_text(text, encoding="utf-8")
        posts[slug].unlink()
    print(f"{len(posts)} posts, {sum(p.name in lastmod for p in posts.values())} with lastmod, "
          f"{sum(s in aliases for s in posts)} with WordPress aliases")
    print("Archived URLs without a post:", *unmatched, sep="\n  ")


if __name__ == "__main__":
    main()
