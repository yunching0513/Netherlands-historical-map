#!/usr/bin/env python3
"""Release check for the static site. Standard library only (+ `node` for JS syntax).

    python3 tools/check_site.py          # local: syntax, JSON, links, sitemap
    python3 tools/check_site.py --live   # also: is every sitemap URL deployed?

GitHub Pages serves `main`; the dev loop pushes to another branch. `--live` shows
which pages exist here but still 404 for visitors. Exit code 1 if anything fails.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://yunching0513.github.io/Netherlands-historical-map/"


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.scripts, self.ids = [], [], set()
        self._script = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "script" and not a.get("src"):
            self._script = [a.get("type") or "", ""]
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])
        if tag == "meta" and a.get("property", a.get("name")) in ("og:image", "twitter:image"):
            self.links.append(a.get("content") or "")

    def handle_data(self, data):
        if self._script is not None:
            self._script[1] += data

    def handle_endtag(self, tag):
        if tag == "script" and self._script is not None:
            self.scripts.append(tuple(self._script))
            self._script = None


def tracked():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True,
                         text=True, check=True).stdout
    return [f for f in out.split("\0") if f and (ROOT / f).is_file()]


def sitemap_urls():
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    return [e.text.strip() for e in ET.parse(ROOT / "sitemap.xml").iter(ns + "loc")]


def target(url):
    """(repo file, fragment) for a URL on this site, or None if external."""
    if not url.startswith(BASE):
        return None
    parts = urlsplit(url)
    path = unquote(parts.path[len(urlsplit(BASE).path):])
    if path == "" or path.endswith("/"):
        path += "index.html"
    return path, unquote(parts.fragment)


def check_local():
    errors, files = [], tracked()
    counts = {"json": 0, "scripts": 0, "json-ld": 0, "links": 0}
    for f in files:
        if f.endswith((".json", ".geojson", ".webmanifest")):
            counts["json"] += 1
            try:
                json.loads((ROOT / f).read_text("utf-8"))
            except ValueError as e:
                errors.append(f"{f}: invalid JSON: {e}")

    pages = {}
    for f in files:
        if f.endswith(".html"):
            pages[f] = Page()
            pages[f].feed((ROOT / f).read_text("utf-8"))

    known = set(files)
    for f, page in pages.items():
        for kind, code in page.scripts:
            if kind == "application/ld+json":
                counts["json-ld"] += 1
                try:
                    json.loads(code)
                except ValueError as e:
                    errors.append(f"{f}: invalid JSON-LD: {e}")
            elif kind in ("", "module", "text/javascript"):
                counts["scripts"] += 1
                suffix = ".mjs" if kind == "module" else ".js"
                with tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False,
                                                 encoding="utf-8") as t:
                    t.write(code)
                r = subprocess.run(["node", "--check", t.name], capture_output=True, text=True)
                os.unlink(t.name)
                if r.returncode:
                    errors.append(f"{f}: script syntax: {r.stderr.strip()[:300]}")
        for link in page.links:
            hit = target(urljoin(BASE + f, link))
            if hit is None:
                continue
            counts["links"] += 1
            path, frag = hit
            if path not in known:
                errors.append(f"{f}: broken link {link}")
            # The app itself builds its DOM at runtime, so only check static pages.
            elif frag and path in pages and path != "index.html" and frag not in pages[path].ids:
                errors.append(f"{f}: missing anchor {link}")

    urls = sitemap_urls()
    for u in urls:
        hit = target(u)
        if hit is None or hit[0] not in known:
            errors.append(f"sitemap.xml: no file for {u}")
    dupes = len(urls) - len(set(urls))
    if dupes:
        errors.append(f"sitemap.xml: {dupes} duplicate URLs")
    print("local: " + ", ".join(f"{v} {k}" for k, v in counts.items())
          + f", {len(pages)} pages, {len(urls)} sitemap URLs, {len(errors)} errors")
    return errors


def status(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "site-check"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return url, r.status
    except urllib.error.HTTPError as e:
        return url, e.code
    except OSError as e:
        return url, f"no answer ({e})"


def check_live():
    urls = sitemap_urls()
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(status, urls))
    bad = [f"live: {s} {u}" for u, s in results if s != 200]
    print(f"live: {len(urls) - len(bad)} of {len(urls)} sitemap URLs are deployed")
    return bad


if __name__ == "__main__":
    problems = check_local()
    if "--live" in sys.argv[1:]:
        problems += check_live()
    for p in problems:
        print("  " + p)
    sys.exit(1 if problems else 0)
