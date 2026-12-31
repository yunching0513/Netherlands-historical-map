#!/usr/bin/env python3
"""Bake a 1200x630 then/now Open Graph share image per map story.

Left half: the Kadaster Topotijdreis map for the story's compare year (CC-BY 4.0),
reprojected RD -> EPSG:3857 with the same pipeline as tools/bake_pmtiles.py
(local PMTiles archive first, online Topotijdreis service as fallback).
Right half: today's PDOK BRT Achtergrondkaart (Kadaster, CC-BY 4.0).
Bottom bar: Dutch story title + attribution. Output: assets/og/story/<id>.jpg.

Run with the .venv-pmtiles interpreter (needs pyproj + pillow + pmtiles + requests):
    python tools/build_story_og.py            # all stories missing an image
    python tools/build_story_og.py --force    # rebuild all
    python tools/build_story_og.py <id> ...   # just these
"""
import io, json, math, os, sys, textwrap
import requests
from PIL import Image, ImageDraw, ImageFont
from pmtiles.reader import Reader, MmapSource

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bake_pmtiles import render_tile  # noqa: E402

PM = os.path.join(ROOT, "pmtiles")
OUT = os.path.join(ROOT, "assets", "og", "story")
W, H, HALF, BAR = 1200, 630, 600, 168
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FRB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BRT = "https://service.pdok.nl/brt/achtergrondkaart/wmts/v2_0/standaard/EPSG:3857/{z}/{x}/{y}.png"
# Same list as AVAIL in index.html — story years snap to the nearest service.
AVAIL = ['1815', '1820', '1821', '1823_1829', '1830_1849', '1850', '1857', '1858', '1861', '1862',
         '1865', '1866', '1868', '1870', '1871', '1872', '1880', '1883', '1886', '1888', '1889',
         '1893', '1899', '1900', '1901', '1902', '1904', '1908', '1909', '1910', '1912', '1915',
         '1918', '1919', '1920', '1922', '1925', '1929', '1931', '1935', '1937', '1940', '1942',
         '1943', '1947', '1948', '1949', '1950', '1951', '1952', '1953', '1955', '1962', '1963',
         '1965', '1970', '1971', '1973', '1975', '1976', '1978', '1980', '1984', '1988', '1990']
_sess = requests.Session()
_sess.headers["User-Agent"] = "old-map-stroll-og-builder/1.0"


def nearest_service(year):
    return min(AVAIL, key=lambda s: abs(int(s[:4]) - year))


def px(lon, lat, z):
    n = 256 * 2 ** z
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def local_archive(city, service, z, lat, lng):
    man = json.load(open(os.path.join(PM, "manifest.json")))["archives"]
    for a in man:
        b = a["bounds"]
        if (a["city"] == city and a["service"] == service and a["minzoom"] <= z <= a["maxzoom"]
                and b[0] <= lng <= b[2] and b[1] <= lat <= b[3]):
            return os.path.join(PM, a["url"])
    return None


def hist_tile(service, x, y, z, reader):
    if reader is not None:
        d = reader.get(z, x, y)
        if d:
            return Image.open(io.BytesIO(d)).convert("RGBA")
    return render_tile(service, x, y, z)


def brt_tile(x, y, z):
    for _ in range(3):
        try:
            r = _sess.get(BRT.format(z=z, x=x, y=y), timeout=20)
            if r.status_code == 200:
                return Image.open(io.BytesIO(r.content)).convert("RGBA")
        except Exception:
            pass
    return None


def paint(img, cx, cy, z, x_off, fetch):
    """Fill a HALF x H panel at x_off with tiles centred on world pixel (cx, cy)."""
    x0, y0 = cx - HALF / 2, cy - (H - BAR) / 2  # map centre sits above the bar
    panel = Image.new("RGBA", (HALF, H), (238, 230, 213, 255))
    for tx in range(int(x0 // 256), int((x0 + HALF) // 256) + 1):
        for ty in range(int(y0 // 256), int((y0 + H) // 256) + 1):
            t = fetch(tx, ty, z)
            if t is not None:
                panel.alpha_composite(t, (round(tx * 256 - x0), round(ty * 256 - y0)))
    img.paste(panel, (x_off, 0))


def chip(d, xy, text, fill):
    f = ImageFont.truetype(FRB, 30)
    x, y = xy
    w = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + w + 32, y + 50], radius=10, fill=fill)
    d.text((x + 16, y + 8), text, font=f, fill=(247, 241, 228))


def build_story(story):
    v = ([v for v in story["views"] if v.get("compare")] or story["views"])[0]
    yr = int(v["year"])
    # Early sheets are small-scale: past these zooms they turn into blown-up lettering.
    z = min(int(v["z"]), 13 if yr < 1830 else 15 if 1860 <= yr < 1890 else 16)
    service = nearest_service(int(v["year"]))
    cx, cy = px(v["lng"], v["lat"], z)
    img = Image.new("RGBA", (W, H), (238, 230, 213, 255))
    arch = local_archive(story["city"], service, z, v["lat"], v["lng"])
    f = open(arch, "rb") if arch else None
    try:
        r = Reader(MmapSource(f)) if f else None
        # Both halves show the SAME window (same centre), like the in-app compare slider.
        paint(img, cx, cy, z, 0, lambda x, y, zz: hist_tile(service, x, y, zz, r))
        paint(img, cx, cy, z, HALF, brt_tile)
    finally:
        if f:
            f.close()
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    d.rectangle([HALF - 3, 0, HALF + 3, H - BAR], fill=(178, 58, 36, 255))
    d.rectangle([0, H - BAR, W, H], fill=(31, 26, 20, 225))
    d.rectangle([0, H - BAR, 10, H], fill=(178, 58, 36, 255))
    img = Image.alpha_composite(img, o)
    d = ImageDraw.Draw(img)
    chip(d, (24, 22), str(v["year"]), (31, 26, 20, 230))
    chip(d, (HALF + 24, 22), "nu · today", (178, 58, 36, 235))
    title = story["title"]["nl"]
    size = 44
    ft = ImageFont.truetype(FB, size)
    while d.textlength(title, font=ft) > W - 96 and size > 30:
        size -= 2
        ft = ImageFont.truetype(FB, size)
    lines = [title]
    if d.textlength(title, font=ft) > W - 96:
        lines = textwrap.wrap(title, width=int(len(title) * (W - 96) / d.textlength(title, font=ft)))[:2]
    y = H - BAR + 18 if len(lines) == 1 else H - BAR + 8
    for ln in lines:
        d.text((44, y), ln, font=ft, fill=(247, 241, 228))
        y += size + 6
    d.text((44, H - 70), "Kaartverhaal · Map story — Oude-Kaart Wandeling",
           font=ImageFont.truetype(FR, 24), fill=(226, 214, 190))
    d.text((44, H - 36), "Links: Topotijdreis © Kadaster, CC-BY 4.0 · rechts: BRT Achtergrondkaart © Kadaster/PDOK, CC-BY 4.0",
           font=ImageFont.truetype(FR, 17), fill=(190, 178, 156))
    return img.convert("RGB")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    data = json.load(open(os.path.join(ROOT, "stories", "stories.json")))
    os.makedirs(OUT, exist_ok=True)
    for s in data["items"]:
        out = os.path.join(OUT, s["id"] + ".jpg")
        if args and s["id"] not in args:
            continue
        if not args and not force and os.path.exists(out):
            continue
        build_story(s).save(out, quality=80, optimize=True)
        print(s["id"], os.path.getsize(out) // 1024, "KB", flush=True)


if __name__ == "__main__":
    main()
