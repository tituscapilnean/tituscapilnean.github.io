#!/usr/bin/env python3
"""Compare rendered posts: saved production pages against a Hugo build.

    python3 tools/migration/compare_content.py SNAPSHOT_DIR public

SNAPSHOT_DIR holds one file per URL, named md5(url).html.
"""
import hashlib
import html
import re
import sys
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from multiprocessing import Pool
from pathlib import Path
from urllib.parse import unquote, urljoin

from bs4 import BeautifulSoup

snap, site = Path(sys.argv[1]), Path(sys.argv[2])
BASE = "https://tituscapilnean.ro"


def norm(text):
    text = unicodedata.normalize("NFC", html.unescape(text))
    text = re.sub("[‘’‚′`´]", "'", text)
    text = re.sub('[“”„″«»]', '"', text)
    text = text.replace("…", "...").replace("\u00a0", " ")
    text = re.sub("[–—]|--+", "-", text)
    return re.sub(r"\s+", "", text)


def facts(body, url):
    for junk in body.select("a.anchor, .anchor, .heading-anchor, [aria-label=Anchor], script, style"):
        junk.decompose()
    for h in body.select("h1,h2,h3,h4,h5,h6"):
        for a in h.select('a[href^="#"], span.select-none'):
            if a.decomposed:
                continue
            if a.get_text(strip=True) in ("", "#"):
                a.decompose()
    for a in body.select(".__cf_email__, [data-cfemail]"):  # Cloudflare hides addresses
        key, *rest = bytes.fromhex(a["data-cfemail"])
        a.replace_with("".join(chr(x ^ key) for x in rest))
    for code in body.select("td.rouge-gutter"):  # Jekyll's line numbers
        code.decompose()
    c = Counter()
    for i in body.select("img"):
        src = i.get("data-src") or i.get("src") or ""
        if not src.startswith("data:"):
            # Cloudflare rewrites http images to https on the live site
            c["img " + unquote(urljoin(url, src)).replace("http://", "https://")] += 1
    for a in body.select("a[href]"):
        if not a.select("img"):
            c["link " + unquote(urljoin(url, a["href"]))] += "cdn-cgi" not in a["href"]
    for tag in ("h2", "h3", "h4", "li", "blockquote", "table", "pre", "iframe", "strong", "em"):
        c[tag] = len(body.select(tag))
    return norm(body.get_text()), c


def check(slug):
    url = f"{BASE}/posts/{slug}/"
    old = snap / (hashlib.md5(URLS[slug].encode()).hexdigest() + ".html")
    if not old.exists():
        return slug, ["not in snapshot"]
    a = BeautifulSoup(old.read_text(encoding="utf-8"), "html.parser")
    b = BeautifulSoup((site / "posts" / slug / "index.html").read_text(encoding="utf-8"), "html.parser")
    out = []
    ta, tb = norm(a.select_one("article h1").get_text()), norm(b.select_one("article h1").get_text())
    if ta != tb:
        out.append(f"title: {ta!r} != {tb!r}")
    (xa, ca), (xb, cb) = facts(a.select_one("article .content"), url), facts(b.select_one(".article-content"), url)
    if xa != xb:
        for op, i, j, k, l in SequenceMatcher(None, xa, xb, autojunk=False).get_opcodes() if len(xa) < 20000 else []:
            if op != "equal":
                out.append(f"text: {xa[max(0, i-15):j+15][:90]!r} != {xb[max(0, k-15):l+15][:90]!r}")
                break
        else:
            out.append("text differs")
    for key in sorted(ca.keys() | cb.keys()):
        # Hugo also links bare URLs: an extra link is fine, a lost one is not
        if ca[key] != cb[key] and not (key.startswith("link") and cb[key] > ca[key]):
            out.append(f"{key}: {ca[key]} != {cb[key]}")
    return slug, out


URLS = {unquote(u).split("/")[4]: u for u in (Path(__file__).parent / "production-urls.txt").read_text().split() if "/posts/" in u}

if __name__ == "__main__":
    with Pool(6) as pool:
        bad = [(s, o) for s, o in pool.map(check, URLS, chunksize=20) if o]
    print(f"{len(URLS)} posts compared, {len(bad)} with differences")
    print(Counter(re.split("[: ]", line)[0] for _, o in bad for line in o))
    for slug, out in bad:
        print(f"\n{slug}", *out[:6], sep="\n  ")
