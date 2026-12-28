#!/usr/bin/env python3
"""Release check for the static site. Standard library only (+ `node` for JS syntax).

    python3 tools/check_site.py          # local: syntax, JSON, links, sitemap
    python3 tools/check_site.py --live   # also: is every sitemap URL deployed?
    python3 tools/check_site.py --images # also: do the Commons photos exist, with the
                                         # licence and maker we state? (few API calls)

GitHub Pages serves `main`; the dev loop pushes to another branch. `--live` shows
which pages exist here but still 404 for visitors. Exit code 1 if anything fails.
"""
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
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


COMMONS = "https://commons.wikimedia.org/w/api.php?"


def commons_file(url):
    """'File:Name.jpg' for a Commons page, upload or Special:Redirect URL, else None."""
    url = unquote(url)
    for pat in (r"/wiki/(File:.+)$", r"Redirect/file/([^&]+)",
                r"/commons/thumb/./../([^/]+)/", r"/commons/./../([^/?]+)$"):
        m = re.search(pat, url)
        if m:
            name = m.group(1).replace("_", " ")
            return name if name.startswith("File:") else "File:" + name
    return None


def licence_key(text):
    """'CC BY-SA 3.0 nl' and 'CC-BY-SA 3.0' -> 'ccbysa30'; public domain and CC0 -> 'pd'."""
    if re.search(r"public domain|^pd|^cc[ -]?0", text, re.I):
        return "pd"
    m = re.match(r"cc[ -]?(by(?:-sa)?)[ -]?([\d.]*)", text, re.I)
    if not m:
        return text
    return "cc" + m.group(1).lower().replace("-", "") + m.group(2).replace(".", "")


def commons_info(titles):
    info, deadline = {}, time.monotonic() + 100
    for i in range(0, len(titles), 50):
        query = urllib.parse.urlencode({
            "action": "query", "format": "json", "prop": "imageinfo", "iiprop": "extmetadata",
            "iiextmetadatafilter": "Artist|LicenseShortName", "titles": "|".join(titles[i:i + 50])})
        req = urllib.request.Request(COMMONS + query, headers={"User-Agent": "image-licence-check/1.0"})
        while True:
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    pages = json.load(r)["query"]["pages"].values()
                break
            except urllib.error.HTTPError as e:  # Commons throttles shared IPs: wait as told
                wait = max(int(e.headers.get("Retry-After") or 0), 5)
                if e.code != 429 or time.monotonic() + wait > deadline:
                    raise
                time.sleep(wait)
        for page in pages:
            meta = page["imageinfo"][0]["extmetadata"] if page.get("imageinfo") else None
            info[page["title"]] = meta and {
                k: html.unescape(re.sub(r"<[^>]+>", "", v["value"])).strip() for k, v in meta.items()}
    return info


def check_images():
    """Landmark and postcard photos: file exists, source link matches, licence as stated."""
    bad, items = [], []
    for f in ("landmarks/landmarks.json", "postcards/postcards.json"):
        items += [(f.split("/")[0], x) for x in json.loads((ROOT / f).read_text("utf-8"))["items"]]
    try:
        info = commons_info(sorted({n for _, x in items if (n := commons_file(x["img"]))}))
    except OSError as e:
        return [f"images: NOT CHECKED, Commons did not answer ({e}); try again later"]
    for kind, x in items:
        name = commons_file(x["img"])
        meta = info.get(name)
        if not meta:
            bad.append(f"images: {x['id']}: no such file on Commons: {name or x['img']}")
            continue
        if "Special:Redirect" in x["img"]:
            bad.append(f"images: {x['id']}: redirect URL has no CORS header, share card fails; "
                       "use the direct thumb URL")
        if commons_file(x["sourceUrl"]) != name:
            bad.append(f"images: {x['id']}: sourceUrl is not the page of {name}")
        stated, real = x.get("license", ""), meta.get("LicenseShortName", "")
        if licence_key(stated) != licence_key(real):
            bad.append(f"images: {x['id']}: we state {stated!r}, Commons says {real!r}")
        if kind == "landmarks" and "/" not in x.get("credit", ""):
            bad.append(f"images: {x['id']}: maker missing from credit, Commons says {meta.get('Artist')!r}")
    print(f"images: {len(items)} checked on Commons, {len(bad)} errors")
    return bad


if __name__ == "__main__":
    problems = check_local()
    if "--images" in sys.argv[1:]:
        problems += check_images()
    if "--live" in sys.argv[1:]:
        problems += check_live()
    for p in problems:
        print("  " + p)
    sys.exit(1 if problems else 0)
