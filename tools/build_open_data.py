#!/usr/bin/env python3
"""Export the app's own curated content as open data (data/).

Writes GeoJSON + CSV for the 32 map stories and the architecture-walk landmarks,
plus data/index.html: a crawlable landing page with schema.org `Dataset` JSON-LD
(so the files are discoverable in Google Dataset Search and citable in research).

Only text/coordinates written for this project are exported (CC-BY 4.0, Yunching Wu).
Third-party photos referenced by landmarks.json are deliberately NOT included —
they keep their own licences and are only linked from the app.

Usage: python3 tools/build_open_data.py   (re-run after editing stories.json / landmarks.json)
"""
import csv, html, io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://yunching0513.github.io/Netherlands-historical-map"
OUT = os.path.join(ROOT, "data")
DOI = "10.5281/zenodo.21924251"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
ATTR = "Yunching Wu, Oude-Kaart Wandeling / 荷蘭古地圖散策 (CC-BY 4.0)"


def view_url(city, v):
    q = f"city={city}&year={v['year']}&lat={v['lat']}&lng={v['lng']}&z={v['z']}"
    return SITE + "/?" + q + ("&compare=1" if v.get("compare") else "")


def fc(features, name):
    return {"type": "FeatureCollection", "name": name,
            "license": LICENSE, "attribution": ATTR, "doi": f"https://doi.org/{DOI}", "features": features}


def stories_features(stories):
    out = []
    for s in stories:
        v0 = s["views"][0]
        out.append({"type": "Feature",
                    "geometry": {"type": "Point", "coordinates": [v0["lng"], v0["lat"]]},
                    "properties": {
                        "id": s["id"], "city": s["city"], "key_year": s.get("when"),
                        "key_year_approx": bool(s.get("when_approx")), "anniversary": s.get("on"),
                        "title_nl": s["title"]["nl"], "title_en": s["title"]["en"], "title_zh": s["title"]["zh"],
                        "lede_nl": s["lede"]["nl"], "lede_en": s["lede"]["en"], "lede_zh": s["lede"]["zh"],
                        "url": f"{SITE}/stories/{s['id']}.html",
                        "map_views": [{"year": v["year"], "compare": bool(v.get("compare")), "zoom": v["z"],
                                       "label_en": v["label"]["en"], "url": view_url(s["city"], v)} for v in s["views"]],
                        "landmarks": s.get("landmarks", []),
                    }})
    return out


def landmark_features(items):
    out = []
    for l in items:
        wiki = l.get("wiki") or {}
        out.append({"type": "Feature",
                    "geometry": {"type": "Point", "coordinates": [l["lng"], l["lat"]]},
                    "properties": {
                        "id": l["id"], "city": l["city"], "built": l.get("year"), "style": l.get("style"),
                        "name_nl": l["name"].get("nl"), "name_en": l["name"].get("en"), "name_zh": l["name"].get("zh"),
                        "architect_nl": (l.get("architect") or {}).get("nl"), "architect_en": (l.get("architect") or {}).get("en"),
                        "address": l.get("address"),
                        "wikipedia_nl": wiki.get("nl") if isinstance(wiki, dict) else None,
                        "wikipedia_en": wiki.get("en") if isinstance(wiki, dict) else None,
                        "url": f"{SITE}/landmark/{l['id']}.html",
                    }})
    return out


def csv_text(rows, cols):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    for r in rows: w.writerow(r)
    return buf.getvalue()


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f: f.write(text)
    return os.path.getsize(os.path.join(OUT, name))


def dataset_ld(name, desc, files, keywords, temporal=None):
    d = {"@type": "Dataset", "name": name, "description": desc, "url": f"{SITE}/data/index.html",
         "license": LICENSE, "isAccessibleForFree": True, "inLanguage": ["nl", "en", "zh-Hant"],
         "creator": {"@type": "Person", "name": "Yunching Wu", "url": "https://github.com/yunching0513"},
         "citation": f"https://doi.org/{DOI}", "keywords": keywords,
         "spatialCoverage": {"@type": "Place", "name": "Netherlands",
                             "geo": {"@type": "GeoShape", "box": "50.75 3.35 53.55 7.25"}},
         "isBasedOn": "https://www.topotijdreis.nl/",
         "distribution": [{"@type": "DataDownload", "encodingFormat": fmt, "contentUrl": f"{SITE}/data/{fn}"}
                          for fn, fmt in files]}
    if temporal: d["temporalCoverage"] = temporal
    return d


def main():
    os.makedirs(OUT, exist_ok=True)
    stories = json.load(open(os.path.join(ROOT, "stories", "stories.json"), encoding="utf-8"))["items"]
    lms = json.load(open(os.path.join(ROOT, "landmarks", "landmarks.json"), encoding="utf-8"))["items"]
    sf, lf = stories_features(stories), landmark_features(lms)
    sizes = {}
    sizes["stories.geojson"] = write("stories.geojson", json.dumps(fc(sf, "map-stories"), ensure_ascii=False, indent=1) + "\n")
    sizes["landmarks.geojson"] = write("landmarks.geojson", json.dumps(fc(lf, "landmarks"), ensure_ascii=False, indent=1) + "\n")
    scols = ["id", "city", "key_year", "key_year_approx", "anniversary", "lat", "lng", "title_nl", "title_en", "title_zh", "url", "map_url"]
    srows = [dict(f["properties"], lat=f["geometry"]["coordinates"][1], lng=f["geometry"]["coordinates"][0],
                  map_url=f["properties"]["map_views"][0]["url"]) for f in sf]
    sizes["stories.csv"] = write("stories.csv", csv_text(srows, scols))
    lcols = ["id", "city", "built", "style", "lat", "lng", "name_nl", "name_en", "name_zh", "architect_en", "address", "wikipedia_nl", "wikipedia_en", "url"]
    lrows = [dict(f["properties"], lat=f["geometry"]["coordinates"][1], lng=f["geometry"]["coordinates"][0]) for f in lf]
    sizes["landmarks.csv"] = write("landmarks.csv", csv_text(lrows, lcols))

    years = [s["when"] for s in stories if s.get("when") is not None]
    ncity = len({s["city"] for s in stories})
    s_desc = (f"{len(stories)} trilingual (NL/EN/ZH) map stories about {ncity} Dutch cities, {min(years)}–{max(years)}: "
              f"key year, anniversary date, point location, title, summary and deep links into exact views of the "
              f"Kadaster Topotijdreis historical topographic maps.")
    l_desc = (f"{len(lms)} architecture-walk landmarks in Dutch cities with location, build year, style, architect, "
              f"address and Wikipedia links (photos not included; they keep their own licences).")
    graph = {"@context": "https://schema.org", "@graph": [
        dataset_ld("Kaartverhalen · Dutch map stories (then/now)", s_desc,
                   [("stories.geojson", "application/geo+json"), ("stories.csv", "text/csv")],
                   ["historical maps", "Netherlands", "urban history", "Topotijdreis", "Kadaster", "digital humanities", "GeoJSON"],
                   f"{str(min(years)).zfill(4)}/{max(years)}"),
        dataset_ld("Oude-Kaart Wandeling · Dutch architecture-walk landmarks", l_desc,
                   [("landmarks.geojson", "application/geo+json"), ("landmarks.csv", "text/csv")],
                   ["architecture", "Netherlands", "landmarks", "Amsterdam School", "heritage", "GeoJSON"]),
    ]}
    e = html.escape
    rows = "\n".join(f'    <tr><td><a href="{fn}">{fn}</a></td><td>{e(what)}</td><td>{sizes[fn] // 1024 + 1} KB</td></tr>'
                     for fn, what in [("stories.geojson", f"{len(stories)} map stories · points + all map views"),
                                      ("stories.csv", "same, flat table (first map view)"),
                                      ("landmarks.geojson", f"{len(lms)} landmarks · points"),
                                      ("landmarks.csv", "same, flat table")])
    cite = (f"Wu, Y. (2026). <i>Oude-Kaart Wandeling / 荷蘭古地圖散策: map stories and landmarks</i> [Data set]. "
            f"https://doi.org/{DOI}. {SITE}/data/index.html")
    page = f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Open data: kaartverhalen en landmarks (GeoJSON, CSV) | Oude-Kaart Wandeling</title>
<meta name="description" content="{e(s_desc)} CC-BY 4.0." />
<link rel="canonical" href="{SITE}/data/index.html" />
<link rel="icon" type="image/svg+xml" href="../icons/icon.svg" />
<meta property="og:type" content="website" />
<meta property="og:title" content="Open data · Oude-Kaart Wandeling (GeoJSON / CSV, CC-BY 4.0)" />
<meta property="og:description" content="{e(s_desc)}" />
<meta property="og:url" content="{SITE}/data/index.html" />
<meta property="og:image" content="{SITE}/assets/og-image.jpg" />
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>
<style>
  body {{ font-family:system-ui,sans-serif; max-width:760px; margin:0 auto; padding:40px 16px 96px; color:#1F1D19;
         background:#F1EFE9; line-height:1.75; font-weight:300; }}
  a {{ color:#C15F3C; }}
  h1 {{ font-family:Georgia,serif; font-size:25px; border-bottom:3px solid #C15F3C; padding-bottom:12px; }}
  h2 {{ font-size:14px; margin-top:30px; color:#565347; letter-spacing:0.06em; text-transform:uppercase; font-weight:500;
        border-top:1px solid #DAD7CC; padding-top:18px; }}
  .crumb {{ font-size:12.5px; color:#807C73; }} .crumb a {{ color:#807C73; }}
  table {{ border-collapse:collapse; width:100%; font-size:14px; }} td {{ border-bottom:1px solid #DAD7CC; padding:8px 6px; vertical-align:top; }}
  code, pre {{ font-size:12.5px; background:#EAE8E2; }} pre {{ padding:10px 12px; overflow-x:auto; }}
  .cite {{ font-size:12px; color:#565347; background:#EAE8E2; padding:12px 14px; border-left:3px solid #C15F3C; word-break:break-word; }}
  @media (prefers-color-scheme: dark) {{ body {{ background:#1B1A17; color:#E8E5DC; }} h2 {{ color:#B8B3A6; border-color:#3A3833; }}
    code, pre, .cite {{ background:#26241F; color:#C9C4B6; }} td {{ border-color:#3A3833; }} }}
</style>
</head>
<body>
  <div class="crumb"><a href="../index.html">Oude-Kaart Wandeling</a> &rsaquo; Open data</div>
  <h1>Open data · 開放資料</h1>
  <p lang="nl">De inhoud die voor deze kaart is geschreven — {len(stories)} kaartverhalen en {len(lms)} landmarks — is vrij
  herbruikbaar als GeoJSON en CSV onder <a href="{LICENSE}">CC-BY 4.0</a>. Elk verhaal heeft een kernjaar, een locatie en links
  naar de exacte historische kaartweergave. Geschikt voor onderwijs, erfgoedportalen, GIS en digital-humanities-onderzoek.</p>
  <p lang="en">The content written for this map — {len(stories)} map stories and {len(lms)} landmarks — is free to reuse as GeoJSON
  and CSV under CC-BY 4.0. Each story has a key year, a location and links to the exact historical map view.</p>
  <p lang="zh-Hant">為本地圖撰寫的內容（{len(stories)} 篇地圖故事、{len(lms)} 處建築地標）以 CC-BY 4.0 開放，提供 GeoJSON 與 CSV 下載，可用於教學、文化資產平台、GIS 與數位人文研究。</p>
  <h2>Bestanden · Files</h2>
  <table>
{rows}
  </table>
  <h2>Licentie · Licence</h2>
  <p>Tekst en coördinaten: © Yunching Wu, <a href="{LICENSE}">CC-BY 4.0</a> — vermeld “{e(ATTR)}”.
  De historische kaarten zelf zijn van Kadaster (Topotijdreis, CC-BY 4.0) en zitten niet in deze bestanden;
  de links openen ze in de app. Foto's van landmarks zijn <b>niet</b> opgenomen: die hebben elk hun eigen licentie
  (zie <a href="../credits.html">bronvermelding</a>).</p>
  <h2>Voorbeeld · Example</h2>
  <pre>import geopandas as gpd
gdf = gpd.read_file("{SITE}/data/stories.geojson")
gdf[["id", "key_year", "title_en"]].sort_values("key_year")</pre>
  <p>Zie ook: <a href="../stories/tijdlijn.html">tijdlijn</a> · <a href="../stories/kalender.html">kaartkalender</a> ·
  <a href="../about.html">colofon &amp; methode</a> · <a href="https://github.com/yunching0513/Netherlands-historical-map">broncode (GitHub)</a>.</p>
  <div class="cite"><b>Citeer / Cite:</b> {cite}</div>
</body>
</html>
"""
    write("index.html", page)
    print("wrote data/:", ", ".join(f"{k} {v // 1024 + 1} KB" for k, v in sizes.items()), "+ index.html")


if __name__ == "__main__":
    main()
