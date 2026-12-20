#!/usr/bin/env python3
"""Fold categories with fewer than 3 posts into larger ones. Safe to rerun.

Updates the posts and adds a redirect from each old category URL.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
MERGED = {
    "Advertising": "Marketing",
    "Advertising Business Models": "Marketing",
    "Advertising Strategy": "Marketing",
    "Branding": "Marketing",
    "Artificial Intelligence": "AI",
    "GenAI": "AI",
    "Brain Interfaces": "AI",
    "Writing": "AI",
    "Infrastructure": "Technology",
    "Meta": "Technology",
    "Crypto": "Blockchain",
    "Food Delivery": "Blockchain",
    "Mobile": "Cu telefonul",
    "More Startups": "Startups",
    "Startups Strategy": "Startups",
    "Community": "Startups",
    "Recruiting": "Startups",
    "Career": "Strategy",
    "Hiring": "Business",
    "Investing": "Venture Capital",
    "Real Estate": "Finance",
    "Life Strategy": "Life",
    "PR": "PR 3.0",
    "Politică": "Politica",
    "Uniunea Europeana": "Altele de online",
    "Altele": "Altele de online",
}

# "More" was a catch-all: each post goes to its own topic, the URL to the map
MOVED = {
    "i-want-to-refocus-this-blog-again": {"More": "Life"},
    "my-thoughts-on-initiative-q-the-non-crypto-controversial-currency-project": {"More": "Finance"},
    "whats-missing-from-ebay-argos-drop-off-in-the-uk": {"More": "Startups"},
}


def url(name):
    """Category URL, with Jekyll's slug rules."""
    return "/categories/" + re.sub(r"[\W_]+", "-", name.lower()).strip("-") + "/"


def main():
    changed, count = 0, Counter()
    for path in sorted((ROOT / "content/posts").glob("*.md")):
        if path.name == "_index.md":
            continue
        front, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
        old = yaml.safe_load(front[4:])["categories"]
        moves = MERGED | MOVED.get(path.stem, {})
        new = list(dict.fromkeys(moves.get(c, c) for c in old))
        count.update(new)
        if new != old:
            line = f"categories: {json.dumps(new, ensure_ascii=False)}"
            front, n = re.subn(r"^categories: \[.*\][ \t]*$", lambda _: line, front, flags=re.M)
            if n != 1:
                sys.exit(f"Can't edit categories: {path}")
            path.write_text(front + "\n---\n" + body, encoding="utf-8")
            changed += 1

    for target in sorted(set(MERGED.values())):
        index = ROOT / "content/categories" / target / "_index.md"
        data = {"title": target}
        if index.exists():
            data = yaml.safe_load(index.read_text(encoding="utf-8").split("---")[1])
        data["aliases"] = [url(c) for c, t in MERGED.items() if t == target]
        index.parent.mkdir(parents=True, exist_ok=True)
        index.write_text("---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False) + "---\n", encoding="utf-8")

    print(f"{changed} posts changed, {len(count)} categories")
    print("Under 3 posts:", {c: n for c, n in count.items() if n < 3} or "none")


if __name__ == "__main__":
    main()
