#!/usr/bin/env python3
"""Generate static, crawlable "map story" pages from stories/stories.json.

Each story is a short trilingual (NL/EN/ZH) then/now narrative whose "views"
are deep links into the interactive map (?city=&year=&lat=&lng=&z=&compare=1),
so every page is both an SEO anchor and an entry point that lands the visitor
on the exact historical view the text describes. Output: stories/<id>.html, a
stories/index.html hub, and one stories/thema-<id>.html collection page per
cross-city theme listed under "themes" in stories.json. Same bake-and-commit pattern as build_city_pages.py.

Usage: python3 tools/build_story_pages.py
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://yunching0513.github.io/Netherlands-historical-map"
SRC = os.path.join(ROOT, "stories", "stories.json")
OUT = os.path.join(ROOT, "stories")
LANDMARKS = os.path.join(ROOT, "landmarks", "landmarks.json")
DOI = "10.5281/zenodo.21924251"

CITY_NAMES = {
    "amsterdam": "Amsterdam", "rotterdam": "Rotterdam", "utrecht": "Utrecht",
    "middelburg": "Middelburg", "nijmegen": "Nijmegen", "denhaag": "Den Haag",
    "leiden": "Leiden", "delft": "Delft", "haarlem": "Haarlem", "arnhem": "Arnhem", "hilversum": "Hilversum",
    "amersfoort": "Amersfoort", "dordrecht": "Dordrecht", "gouda": "Gouda", "zwolle": "Zwolle",
    "deventer": "Deventer", "denbosch": "'s-Hertogenbosch", "leeuwarden": "Leeuwarden",
}

STYLE = """  body { font-family:'Noto Sans TC',system-ui,sans-serif; max-width:760px; margin:0 auto;
         padding:40px 24px 96px; color:#1F1D19; background:#F1EFE9; line-height:1.85; font-weight:300; }
  a { color:#C15F3C; }
  .crumb { font-size:12.5px; color:#807C73; margin-bottom:18px; }
  .crumb a { color:#807C73; }
  h1 { font-family:'Noto Serif TC',Georgia,serif; font-size:25px; border-bottom:3px solid #C15F3C;
       padding-bottom:12px; margin-bottom:6px; }
  .sub { font-family:'EB Garamond',Georgia,serif; font-style:italic; color:#807C73; font-size:15.5px; margin:2px 0; }
  h2 { font-size:14px; margin-top:30px; color:#565347; letter-spacing:0.06em; border-top:1px solid #DAD7CC;
       padding-top:18px; text-transform:uppercase; font-weight:500; }
  .views { display:flex; flex-wrap:wrap; gap:10px; margin:22px 0 6px; }
  .views a { display:inline-block; padding:9px 14px; background:#1F1D19; color:#F1EFE9; text-decoration:none;
             font-size:13.5px; border-radius:2px; }
  .views a:hover { background:#C15F3C; }
  .cite { font-size:12px; color:#565347; background:#EAE8E2; padding:12px 14px; border-left:3px solid #C15F3C;
          margin-top:30px; word-break:break-word; }
  ul.list { padding-left:18px; } ul.list li { margin:8px 0; }
  .foot { margin-top:44px; font-size:11.5px; color:#807C73; border-top:1px solid #DAD7CC; padding-top:16px; }
  @media (prefers-color-scheme: dark) {
    body { background:#1B1A17; color:#E8E5DC; } h2 { color:#B8B3A6; border-color:#3A3833; }
    .cite { background:#26241F; color:#C9C4B6; } .views a { background:#E8E5DC; color:#1B1A17; }
  }"""

HEAD_FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;700&'
              'family=Noto+Sans+TC:wght@300;400;500&family=EB+Garamond:ital@1&display=swap" rel="stylesheet">')

FOOT = """  <div class="foot">
    Part of <a href="../index.html">Oude-Kaart Wandeling / 荷蘭古地圖散策</a>, an open-data overlay of
    Dutch historical topographic maps. Historical maps © Kadaster, CC-BY 4.0 (Topotijdreis).
    Text by Yunching Wu, CC-BY 4.0. See the <a href="../about.html">colofon &amp; method</a> ·
    <a href="index.html">all map stories</a> · <a href="../city/index.html">city guides</a>.
  </div>"""


def esc(s): return html.escape(s, quote=True)


def view_url(city, v, rel=True):
    q = f"city={city}&year={v['year']}&lat={v['lat']}&lng={v['lng']}&z={v['z']}"
    if v.get("compare"): q += "&compare=1"
    return ("../index.html?" if rel else SITE + "/?") + q


def themes_for(story_id, themes):
    return [t for t in themes if story_id in t["stories"]]


def theme_block(story_id, themes, by_id):
    """'Themes' links + up to 4 related stories from the same themes (other cities first)."""
    ts = themes_for(story_id, themes)
    if not ts: return ""
    links = " · ".join(f'<a href="thema-{esc(t["id"])}.html">{esc(t["title"]["nl"])}</a>' for t in ts)
    city = by_id[story_id]["city"]
    seen, rel = {story_id}, []
    for t in ts:
        for i in t["stories"]:
            if i not in seen and i in by_id:
                seen.add(i); rel.append(by_id[i])
    rel.sort(key=lambda x: x["city"] == city)
    items = "".join(f'<li><a href="{esc(r["id"])}.html">{esc(r["title"]["nl"])}</a> · {esc(r["title"]["en"])}</li>'
                    for r in rel[:4])
    return (f'  <h2>Thema\'s · Themes</h2>\n  <p>{links}</p>\n'
            + (f'  <ul class="list">{items}</ul>\n' if items else ""))


def story_og(s):
    """Per-story then/now card (tools/build_story_og.py), else the city card."""
    if os.path.exists(os.path.join(ROOT, "assets", "og", "story", s["id"] + ".jpg")):
        return f"{SITE}/assets/og/story/{s['id']}.jpg"
    return f"{SITE}/assets/og/{s['city']}.jpg"


def og_alt_text(s, cname):
    if "/og/story/" in story_og(s):
        v = ([v for v in s["views"] if v.get("compare")] or s["views"])[0]
        return f"{cname}: Kadaster Topotijdreis map {v['year']} beside today's map (BRT Achtergrondkaart)"
    return f"{cname}: Kadaster Topotijdreis map c. 1900"


def build_story(s, lm_by_id, themes=(), by_id=None):
    city = s["city"]; cname = CITY_NAMES.get(city, city.title())
    canonical = f"{SITE}/stories/{s['id']}.html"
    t = s["title"]
    desc = s["lede"]["nl"]
    if len(desc) > 300: desc = desc[:297].rsplit(" ", 1)[0] + "…"
    og_image = story_og(s)
    og_alt = og_alt_text(s, cname)
    views = "\n".join(
        f'    <a href="{esc(view_url(city, v))}">→ {esc(v["label"]["nl"])} · {esc(v["label"]["en"])} · {esc(v["label"]["zh"])}</a>'
        for v in s["views"])
    lms = [lm_by_id[i] for i in s.get("landmarks", []) if i in lm_by_id]
    lm_html = ""
    if lms:
        items = "".join(
            f'<li><a href="../landmark/{esc(l["id"])}.html">{esc(l["name"].get("nl") or l["name"].get("en"))}</a>'
            f' ({esc(l.get("year",""))})</li>' for l in lms)
        lm_html = f'  <h2>Landmarks in this story</h2>\n  <ul class="list">{items}</ul>\n'
    sections = ""
    for code, label in (("nl", "NL"), ("en", "EN"), ("zh", "中文")):
        sections += (f'  <h2>{label}</h2>\n  <p lang="{code if code!="zh" else "zh-Hant"}">{esc(s["lede"][code])}</p>\n'
                     f'  <p lang="{code if code!="zh" else "zh-Hant"}">{esc(s["body"][code])}</p>\n')
    ld = {
        "@context": "https://schema.org", "@type": "Article",
        "headline": t["nl"], "alternativeHeadline": [t["en"], t["zh"]],
        "inLanguage": ["nl", "en", "zh-Hant"], "description": desc, "url": canonical,
        "image": og_image, "author": {"@type": "Person", "name": "Yunching Wu"},
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "about": {"@type": "City", "name": cname},
        "isPartOf": {"@type": "WebSite", "name": "Oude-Kaart Wandeling", "url": SITE + "/"},
        "citation": f"https://doi.org/{DOI}",
    }
    ts = themes_for(s["id"], themes)
    if ts: ld["keywords"] = [t["title"]["nl"] for t in ts] + [t["title"]["en"] for t in ts]
    cite = (f"Wu, Y. (2026). {t['en']}. In <i>Oude-Kaart Wandeling / 荷蘭古地圖散策</i>. "
            f"{canonical}. https://doi.org/{DOI}. Historical maps © Kadaster, CC-BY 4.0.")
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(t['nl'])} | Oude-Kaart Wandeling</title>
<meta name="description" content="{esc(desc)}" />
<link rel="canonical" href="{canonical}" />
<link rel="icon" type="image/svg+xml" href="../icons/icon.svg" />
<meta property="og:type" content="article" />
<meta property="og:title" content="{esc(t['nl'])}" />
<meta property="og:description" content="{esc(desc)}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{og_image}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="{esc(og_alt)}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{og_image}" />
{HEAD_FONTS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
{STYLE}
</style>
</head>
<body>
  <div class="crumb"><a href="../index.html">Oude-Kaart Wandeling</a> &rsaquo; <a href="index.html">Kaartverhalen · Map stories</a> &rsaquo; <a href="../city/{city}.html">{esc(cname)}</a></div>
  <h1>{esc(t['nl'])}</h1>
  <p class="sub">{esc(t['en'])}</p>
  <p class="sub">{esc(t['zh'])}</p>
  <div class="views">
{views}
  </div>
{sections}{lm_html}{theme_block(s["id"], themes, by_id) if by_id else ""}  <div class="cite"><b>Citeer / Cite:</b> {cite}</div>
{FOOT}
</body>
</html>
"""


def build_theme(t, by_id, themes):
    canonical = f"{SITE}/stories/thema-{t['id']}.html"
    sts = [by_id[i] for i in t["stories"] if i in by_id]
    cities = sorted({CITY_NAMES.get(x["city"], x["city"].title()) for x in sts})
    desc = f"{t['intro']['nl']} {len(sts)} kaartverhalen: {', '.join(cities)}."
    if len(desc) > 300: desc = desc[:297].rsplit(" ", 1)[0] + "…"
    items = "\n".join(
        f'    <li><a href="{esc(x["id"])}.html">{esc(x["title"]["nl"])}</a> '
        f'<span class="sub">({esc(CITY_NAMES.get(x["city"], x["city"].title()))})</span><br>'
        f'{esc(x["lede"]["nl"])}<br><span class="sub">{esc(x["title"]["en"])} · {esc(x["title"]["zh"])}</span>'
        f' · <a href="{esc(view_url(x["city"], x["views"][0]))}">→ kaart / map</a></li>' for x in sts)
    others = " · ".join(f'<a href="thema-{esc(o["id"])}.html">{esc(o["title"]["nl"])}</a>'
                        for o in themes if o["id"] != t["id"])
    ld = {"@context": "https://schema.org", "@type": "CollectionPage",
          "name": f"{t['title']['nl']} · {t['title']['en']}", "url": canonical, "description": desc,
          "inLanguage": ["nl", "en", "zh-Hant"], "license": "https://creativecommons.org/licenses/by/4.0/",
          "isPartOf": {"@type": "CollectionPage", "name": "Kaartverhalen · Map stories", "url": f"{SITE}/stories/index.html"},
          "mainEntity": {"@type": "ItemList", "numberOfItems": len(sts), "itemListElement": [
              {"@type": "ListItem", "position": n + 1, "url": f"{SITE}/stories/{x['id']}.html", "name": x["title"]["nl"]}
              for n, x in enumerate(sts)]}}
    og = story_og(sts[0]) if sts else f"{SITE}/assets/og-image.jpg"
    cite = (f"Wu, Y. (2026). {t['title']['en']} [map story collection]. In <i>Oude-Kaart Wandeling / 荷蘭古地圖散策</i>. "
            f"{canonical}. https://doi.org/{DOI}. Historical maps © Kadaster, CC-BY 4.0.")
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(t['title']['nl'])} — kaartverhalen over Nederlandse steden | Oude-Kaart Wandeling</title>
<meta name="description" content="{esc(desc)}" />
<link rel="canonical" href="{canonical}" />
<link rel="icon" type="image/svg+xml" href="../icons/icon.svg" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{esc(t['title']['nl'])} · {esc(t['title']['en'])} · {esc(t['title']['zh'])}" />
<meta property="og:description" content="{esc(desc)}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{og}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{og}" />
{HEAD_FONTS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
{STYLE}
</style>
</head>
<body>
  <div class="crumb"><a href="../index.html">Oude-Kaart Wandeling</a> &rsaquo; <a href="index.html">Kaartverhalen · Map stories</a> &rsaquo; Thema</div>
  <h1>{esc(t['title']['nl'])}</h1>
  <p class="sub">{esc(t['title']['en'])}</p>
  <p class="sub">{esc(t['title']['zh'])}</p>
  <p lang="nl">{esc(t['intro']['nl'])}</p>
  <p lang="en">{esc(t['intro']['en'])}</p>
  <p lang="zh-Hant">{esc(t['intro']['zh'])}</p>
  <h2>{len(sts)} kaartverhalen · map stories · 地圖故事</h2>
  <ul class="list">
{items}
  </ul>
  <h2>Andere thema's · Other themes</h2>
  <p>{others}</p>
  <div class="cite"><b>Citeer / Cite:</b> {cite}</div>
{FOOT}
</body>
</html>
"""


def build_index(stories, themes=()):
    canonical = f"{SITE}/stories/index.html"
    items = "\n".join(
        f'    <li><a href="{esc(s["id"])}.html">{esc(s["title"]["nl"])}</a><br>'
        f'<span class="sub">{esc(s["title"]["en"])} · {esc(s["title"]["zh"])}</span></li>' for s in stories)
    desc = ("Kaartverhalen: korte then/now-verhalen bij historische Kadaster-kaarten van Nederlandse steden, "
            "elk met directe links naar de exacte kaartweergave. / Map stories: short then/now narratives "
            "on Dutch historical maps, each linking straight into the exact map view.")
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Kaartverhalen · Map stories",
          "url": canonical, "description": desc,
          "hasPart": [{"@type": "Article", "headline": s["title"]["nl"],
                       "url": f"{SITE}/stories/{s['id']}.html"} for s in stories]
                     + [{"@type": "CollectionPage", "name": t["title"]["nl"],
                         "url": f"{SITE}/stories/thema-{t['id']}.html"} for t in themes]}
    theme_items = "\n".join(
        f'    <li><a href="thema-{esc(t["id"])}.html">{esc(t["title"]["nl"])}</a> ({len(t["stories"])})<br>'
        f'<span class="sub">{esc(t["title"]["en"])} · {esc(t["title"]["zh"])}</span></li>' for t in themes)
    theme_html = (f'  <h2>Thema\'s · Themes · 主題</h2>\n  <ul class="list">\n{theme_items}\n  </ul>\n'
                  f'  <h2>Alle verhalen · All stories ({len(stories)})</h2>\n') if themes else ""
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Kaartverhalen — Nederlandse steden toen en nu | Oude-Kaart Wandeling</title>
<meta name="description" content="{esc(desc)}" />
<link rel="canonical" href="{canonical}" />
<link rel="icon" type="image/svg+xml" href="../icons/icon.svg" />
<meta property="og:type" content="website" />
<meta property="og:title" content="Kaartverhalen · Map stories · 地圖故事" />
<meta property="og:description" content="{esc(desc)}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{SITE}/assets/og-image.jpg" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{SITE}/assets/og-image.jpg" />
{HEAD_FONTS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
{STYLE}
</style>
</head>
<body>
  <div class="crumb"><a href="../index.html">Oude-Kaart Wandeling</a> &rsaquo; Kaartverhalen · Map stories</div>
  <h1>Kaartverhalen · Map stories · 地圖故事</h1>
  <p>Korte verhalen over hoe Nederlandse steden veranderden, elk met knoppen die de interactieve kaart
  openen op precies het jaar en de plek waarover het gaat. · Short stories of how Dutch cities changed,
  each with buttons that open the interactive map at exactly the year and place described. ·
  荷蘭城市變遷的短篇故事，每篇都附有按鈕，直接打開互動地圖上對應的年代與地點。</p>
{theme_html}  <ul class="list">
{items}
  </ul>
{FOOT}
</body>
</html>
"""


def main():
    data = json.load(open(SRC, encoding="utf-8"))
    stories, themes = data["items"], data.get("themes", [])
    by_id = {s["id"]: s for s in stories}
    lm = {l["id"]: l for l in json.load(open(LANDMARKS, encoding="utf-8"))["items"]}
    for s in stories:
        with open(os.path.join(OUT, f"{s['id']}.html"), "w", encoding="utf-8") as f:
            f.write(build_story(s, lm, themes, by_id))
    for t in themes:
        with open(os.path.join(OUT, f"thema-{t['id']}.html"), "w", encoding="utf-8") as f:
            f.write(build_theme(t, by_id, themes))
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_index(stories, themes))
    print(f"wrote {len(stories)} stories + {len(themes)} themes + index")


if __name__ == "__main__":
    main()
