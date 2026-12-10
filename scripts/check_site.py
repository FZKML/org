#!/usr/bin/env python3
"""Check a built _site: internal links, fragment anchors, local assets, canonical URLs,
third-party requests and source permalinks. Exits non-zero on any problem.

    python3 scripts/check_site.py _site [--origin https://fzkml.org]
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urlparse

site = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
origin = sys.argv[sys.argv.index("--origin") + 1] if "--origin" in sys.argv else "https://fzkml.org"
SHA = re.compile(r"github\.com/FZKML/[\w-]+/(blob|tree)/([^/]+)/")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.assets, self.canonical, self.h1, self.title = set(), [], [], None, 0, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self.title = True
        if tag in ("img", "script", "source") and a.get("src"):
            self.assets.append(a["src"])
        if tag == "link" and a.get("href"):
            if a.get("rel") == "canonical":
                self.canonical = a["href"]
            else:
                self.assets.append(a["href"])


def resolve(url_path):
    p = site / url_path.lstrip("/")
    if p.is_dir():
        p = p / "index.html"
    return p if p.is_file() else None


pages, problems, external = {}, [], set()
for f in sorted(site.rglob("*.html")):
    pg = Page()
    pg.feed(f.read_text(encoding="utf-8"))
    pages[f] = pg

for f, pg in pages.items():
    rel = "/" + str(f.relative_to(site))
    url = rel[: -len("index.html")] if rel.endswith("/index.html") else rel
    if pg.canonical != origin + url:
        problems.append(f"{rel}: canonical is {pg.canonical}, expected {origin + url}")
    if pg.h1 != 1:
        problems.append(f"{rel}: {pg.h1} h1 elements")
    if not pg.title:
        problems.append(f"{rel}: no title")
    for src in pg.assets:
        if urlparse(src).netloc:
            problems.append(f"{rel}: third-party request {src}")
        elif not resolve(src):
            problems.append(f"{rel}: missing asset {src}")
    for href in pg.links:
        u = urlparse(href)
        if u.scheme in ("http", "https"):
            external.add(href)
            m = SHA.search(href)
            if m and not re.fullmatch(r"[0-9a-f]{40}", m.group(2)):
                problems.append(f"{rel}: source link is not a commit permalink: {href}")
            continue
        if u.scheme:
            continue
        path, frag = urldefrag(href)
        target = f if path == "" else resolve(path)
        if target is None:
            problems.append(f"{rel}: broken internal link {href}")
        elif frag and frag not in pages[target].ids:
            problems.append(f"{rel}: missing anchor {href}")

for css in site.rglob("*.css"):
    text = css.read_text(encoding="utf-8")
    for u in re.findall(r"url\(\s*[\"']?([^\"')]+)", text):
        if urlparse(u).netloc or u.startswith("//"):
            problems.append(f"{css.relative_to(site)}: third-party request {u}")
        elif not (css.parent / u).resolve().is_file():
            problems.append(f"{css.relative_to(site)}: missing file {u}")

print(f"{len(pages)} pages, {sum(len(p.links) for p in pages.values())} links, {len(external)} distinct external URLs")
for p in problems:
    print("PROBLEM", p)
sys.exit(1 if problems else 0)
