# ROADMAP — 荷蘭古地圖散策 · Old-Map Stroll

> **This file is the single source of truth for the autonomous AI development loop.**
> Each loop iteration: read this file → pick the top unblocked backlog item(s) →
> implement & verify → push to `claude/peaceful-gauss-axvnhn` → update statuses →
> append to the Loop Log. Never break the live app; never violate the licensing rules
> (only CC0 / Public Domain / CC-BY assets, always attributed).

## North-star goals (owner: Yunching Wu)

1. **5,000,000 pageviews by 2026-12-31.** (~27k/day sustained, or a few viral spikes
   plus a steady base. Realistically requires: Dutch media pickup + Reddit/HN front
   page moments + institutional retweets. The loop builds the product & assets;
   distribution moments need the owner to press "post/send".)
2. **Institutional support in NL** (Kadaster / university lab / heritage org) leading
   to a job or PhD position. Vehicle: the app as a demonstrated research artifact +
   outreach (see `docs/OUTREACH.md`).

## Operating metrics

- Pageviews: **instrumented 2026-08-13** via GoatCounter (site `yunching`, script tag live
  in index.html). No historical data yet — check https://yunching.goatcounter.com for counts
  going forward; update this section once there's a real number to report against the 5M goal.
- Secondary: PWA installs, share-card downloads, GitHub stars, inbound links.

## Backlog

Status: `todo` / `doing` / `done` / `BLOCKED(user)` — keep sorted by priority.

### P0 — measurement & distribution readiness
| id | item | status | notes |
|---|---|---|---|
| B-50 | **Deploy: merge PR #7 (`claude/peaceful-gauss-axvnhn` → `main`).** The live site serves `main`, last merged 2026-09-03. Checked 2026-12-24: only 27 of 127 sitemap URLs are live; all story, theme, city, landmark, press, calendar and `data/` pages return 404 | BLOCKED(user) | PR #7 was opened 2026-12-26 and only needs the merge click: https://github.com/yunching0513/Netherlands-historical-map/pull/7. Still unmerged on 2026-12-31 (27 of 127 URLs live; GitHub reports no conflicts). Until then, do not post or email links to those pages |
| B-51 | `tools/check_site.py`: one-command release check (script syntax, JSON, JSON-LD, internal links/anchors, sitemap) plus `--live`, which lists sitemap URLs that are not deployed | done | 2026-12-24 — see Loop Log |
| B-52 | Landmark photo audit against the Commons API: 5 photos whose files no longer exist, wrong licences, missing photographer names, false "Public Domain" text when sharing, share cards failing on redirect URLs; plus `check_site.py --images` to catch this in future | done | 2026-12-28 — see Loop Log |
| B-1 | Analytics: owner creates free GoatCounter account, gives site code; loop adds the script tag | done | 2026-08-13 — owner gave site code `yunching`; script tag added to index.html `<head>`; privacy.html updated to disclose it |
| B-2 | OG image + twitter card + canonical + JSON-LD | done | 2026-07-03 |
| B-3 | sitemap.xml + robots.txt (25 URLs) | done | 2026-07-03 |
| B-4 | Launch-post copy pack: Reddit (r/thenetherlands, r/MapPorn, r/dataisbeautiful, r/Amsterdam), Show HN, Tweakers, X/Bluesky threads — NL + EN versions ready to paste | done | 2026-08-17 — see `docs/LAUNCH_COPY.md`; owner posts |
| B-5 | Per-city landing anchor content for SEO (short NL text per city rendered in a crawlable `<noscript>`/details block) | done | 2026-08-13 |

### P1 — product depth (share loops & retention)
| id | item | status | notes |
|---|---|---|---|
| B-10 | "Then/now" animated GIF/WebM export of the compare slider (highly shareable) | done | 2026-08-20 — shipped as WebM/MP4 (MediaRecorder + canvas.captureStream), see Loop Log |
| B-11 | Bake remaining Randstad cities 1900 (leiden, delft, haarlem, gouda, dordrecht, amersfoort) as PMTiles z12–16 | done | 2026-08-27 — all 6 baked z12–17, see Loop Log |
| B-12 | Amsterdam full era ladder: add 1815, 2021 archives | done | 2026-08-31 — baked both, see Loop Log |
| B-13 | More landmarks: Rotterdam (Kiefhoek, Sonneveld House), Utrecht (Werkbond), Hilversum (Zonnestraal, Dudok Raadhuis) | done | 2026-09-07 — closed out. Rotterdam + Hilversum targets were already shipped (2026-08-17 / 2026-09-03). Utrecht "Werkbond" is dropped from this row rather than left open indefinitely: three separate research passes (2026-08-17, 2026-08-31, 2026-09-07) across Wikipedia/Commons found no canonical Utrecht building actually named/known as "Werkbond" — the closest real entity, the Nederlandsche Werkbond (est. 1924, Dutch sibling of the Deutscher Werkbund), was a design-reform association, not a building, and didn't commission a specific Utrecht landmark under that name. Forcing a guessed building in would repeat the exact wrong-attribution risk this backlog has flagged since 2026-08-17. If the owner had a specific building in mind, re-add it as a fresh backlog row with the real name/architect once known — that's a cleaner path than an indefinitely-`doing` row. |
| B-14 | More postcards: Van Gogh (Amsterdam/Otterlo), Frans Hals (Haarlem), Vermeer View of Delft (already?), Mondriaan (Den Haag) | done | 2026-09-07 — row fully closed: all 20 originally-in-scope cities now have ≥1 verified postcard. Shipped the last 4: Jan van Goyen "Gezicht op Arnhem" (1643, Museum Arnhem, PD), Wybrand de Geest self-portrait (1629, Rijksmuseum/on loan to Fries Museum Leeuwarden, PD), Jozef Israëls "Alleen op de wereld" watercolor (Rijksmuseum, PD, Groningen birthplace), and an anonymous 1673 Siege-of-Maastricht print (Rijksmuseum, CC0). See Loop Log for how groningen/leeuwarden/maastricht — flagged empty after 2+ prior passes each — finally got fresh, solid hits. |
| B-15 | Wikipedia deep links per landmark (nl/en/zh) | done | 2026-08-13, nl+en (all 10 landmarks verified via API); zh skipped — no zh articles exist for these niche buildings |
| B-16 | Walk recording (散策記錄) ported from taiwan-historical-maps: GPS trace + live stats + saved walks + GeoJSON export + 1080×1920 share card with map composite | done | 2026-07-03 |
| B-17 | Walk photos along route (camera + IndexedDB) + photo strip on share card, as in Taiwan app | done | 2026-08-31 — see Loop Log |
| B-18 | City stamps/seals for completed walks (Taiwan app's 22-county seal wall → 20 NL cities) | done | 2026-08-24 — see Loop Log |
| B-19 | β 3D walk mode ported from taiwan-historical-maps/beta: perspective canvas ground, compass rotation, GPS scroll | done | 2026-07-08, verified in headless Chromium |
| B-19b | Vendor leaflet/proj4/pmtiles locally (drop unpkg CDN dependency) | done | 2026-07-08, needed for offline/app-store builds anyway |
| B-24 | Landmark coverage is very uneven: only 5 of 21 cities (amsterdam, rotterdam, denhaag, utrecht, hilversum) have any architecture-walk landmarks; 16 have zero. Add 1–2 verified landmarks each to the strongest candidate cities first (delft: Nieuwe Kerk/Oude Kerk, denbosch: Sint-Janskathedraal, nijmegen: Waalbrug, eindhoven: Van Abbemuseum/Philips heritage, leiden: Pieterskerk) | done | 2026-09-21 — closed out. Shipped the final 5 zero-coverage cities: Amersfoort (Onze Lieve Vrouwetoren), Zwolle (Sassenpoort), Deventer (Grote of Lebuïnuskerk), Arnhem (Sint-Eusebiuskerk), Middelburg (Stadhuis). Coverage is now 21 of 21 cities — every city in the app has at least one verified architecture-walk landmark. See Loop Log for verification detail. |
| B-25 | Individual crawlable/citable pages per landmark for SEO depth + academic citability (idea from the 2026-09-21 Loop Log, item 2) — the 32 verified landmark entries in `landmarks/landmarks.json` have rich sourced zh/en/nl text that only ever renders client-side inside the SPA, invisible to crawlers and with no stable per-building URL to link/cite | done | 2026-09-24 — see Loop Log |
| B-26 | Bake PMTiles for the 10 cities that had landmarks/postcards (via B-24/B-14) but had never had a local offline `.pmtiles` archive baked (B-11/B-12 only covered Randstad + Amsterdam + Hilversum) — groningen, leeuwarden, zwolle, deventer, arnhem, nijmegen, denbosch, eindhoven, maastricht, middelburg | done | 2026-09-28 — see Loop Log |
| B-27 | Static, crawlable per-city landing pages (`city/<id>.html` + hub), the natural follow-on to B-25 flagged as "next up" in the 2026-09-24 Loop Log — aggregate each city's map-year coverage, landmarks and postcards on one citable URL | done | 2026-09-28 — see Loop Log |
| B-28 | Shareable exact-view deep links: URL carries lat/lng/zoom/compare + "Share this view" button (Web Share / clipboard) | done | 2026-11-05 — see Loop Log |
| B-29 | "Cite this view" button: copies an APA-style citation of the exact map view (city, year, deep link, access date, Zenodo DOI, Kadaster CC-BY attribution), NL/EN/ZH | done | 2026-11-09 — see Loop Log |
| B-32 | Embeddable map: `?embed=1` map-only iframe mode (era chips + "open full map" link + Kadaster attribution, no panel/daily popup) and an "Embed this map (iframe)" button that copies iframe + attributed backlink/DOI snippet, NL/EN/ZH; embed section in press.html | done | 2026-11-12 — see Loop Log |
| B-33 | Map stories (`stories/`): trilingual then/now narrative pages with deep-link buttons into exact map views (Rotterdam 1940, Plan Zuid, Middelburg 1940, Nijmegen 1944, Utrecht Catharijnesingel), Article JSON-LD + APA cite line, linked from city pages, app footer, about/press, sitemap, llms.txt | done | 2026-11-16 — see Loop Log. Add more stories by editing `stories/stories.json` + `python3 tools/build_story_pages.py` |
| B-34 | Outreach email 4 (NL) for heritage orgs/archives pitching the matching map story + iframe embed | done | 2026-11-16 — `docs/OUTREACH.md`; owner sends (BLOCKED(user) for sending) |
| B-35 | Map stories batch 2: Amsterdam Centraal 1889 (IJ waterfront), Vredespaleis 1913 (Zorgvliet), Groot-Eindhoven 1920 (Philips), Groningen after the 1874 Vestingwet; plus reverse "Map stories" links on landmark pages | done | 2026-11-19 — see Loop Log. 9 stories total |
| B-36 | Map stories batch 3: Haarlemmermeer drainage 1849–52 (Haarlem), Scheveningen & Kurhaus 1885 (Den Haag), Maastricht after 1867 fortress status (Maastricht), Delft TU campus 1950–70 (Delft) — 3 new story cities | done | 2026-11-23 — see Loop Log. 13 stories total |
| B-37 | Map stories batch 4: Arnhem 1944 (Market Garden, John Frostbrug), Leiden gunpowder disaster 1807 (Ruïne → Van der Werfpark), Hilversum Dudok garden town 1915–1931 (Raadhuis + Zonnestraal) — 3 new story cities; story↔archive pairing table in OUTREACH.md for Email 4 | done | 2026-11-26 — see Loop Log. 16 stories, 14 of 21 cities |
| B-38 | Map stories batch 5 — full city coverage: Amersfoort (RD zero point), Dordrecht (1421 flood & Biesbosch), Gouda (within the singels), Zwolle (star moat), Deventer (IJssel front), 's-Hertogenbosch (Bossche Broek & Binnendieze), Leeuwarden (terpen → singels); pairing table extended | done | 2026-11-30 — see Loop Log. 23 stories, 21 of 21 cities |
| B-39 | Cross-city themed story collections (`stories/thema-<id>.html`: Water en land, 1940–1945, Vestingsteden, Rampen en herbouw, Meten/plannen/uitbreiden) with ItemList JSON-LD + cite line; theme links + related stories on every story page; themes on the hub. Plus 2 second stories for big cities: Utrecht Dom 1674 storm, Rotterdam Kop van Zuid | done | 2026-12-03 — see Loop Log. 25 stories, 5 themes |
| B-40 | Per-story then/now share images: `tools/build_story_og.py` → `assets/og/story/<id>.jpg` (1200×630, Topotijdreis compare year left \| BRT today right, Dutch title, both Kadaster CC-BY 4.0 credits); used as og/twitter/Article image on 25 stories + 5 theme pages | done | 2026-12-07 — see Loop Log |
| B-41 | Theme pages linked from press.html, about.html footer, llms.txt; `docs/OUTREACH.md` Email 5 (NL) pairing each theme with a national body (RCE, Menno van Coehoorn, NIOD/4 en 5 mei, Watersnoodmuseum, Het Nieuwe Instituut, Kadaster/KNAG) | done | 2026-12-07 — owner sends (BLOCKED(user) for sending) |
| B-42 | Map stories batch 6 — second stories for big cities: Amsterdam grachtengordel 1613 (1815 vs now), Den Haag Binnenhof & Hofvijver (1815 vs now), Groningen Grote Markt after April 1945, Maastricht Céramique (pottery works → Jo Coenen plan, Bonnefanten 1995); per-story OG cards; added to themes (water, oorlog, rampen, stadsplanning) | done | 2026-12-10 — see Loop Log. 29 stories |
| B-43 | `docs/LAUNCH_COPY.md`: theme-page post variants (r/thenetherlands "Water en land", r/MapPorn Amsterdam 1815 vs now with baked card) + yearly anniversary posting calendar (11 dated hooks → story links) | done | 2026-12-10 — owner posts (BLOCKED(user) for posting) |
| B-44 | Map stories batch 7: Delft from Vermeer's viewpoint (Kolk, Oostpoort, 1847 railway → 2015 tunnel), Haarlem 1839 first Dutch railway, Nijmegen Spiegelwaal / Room for the River 2016 (+ share cards, themes, 20 Sep anniversary hook) | done | 2026-12-14 — see Loop Log |
| B-45 | Chronological layer: `when` key year on all 32 stories; `stories/tijdlijn.html` timeline (768–2016, by century, ItemList JSON-LD + cite); key year + `temporalCoverage` on story pages; city pages list stories chronologically with year + timeline link | done | 2026-12-14 — see Loop Log |
| B-46 | "On this day" layer: `on` anniversary dates on 10 stories (+ 5 May theme hook); `stories/kalender.html` month-by-month calendar (ItemList JSON-LD, cite, highlights today/next); `stories/almanac.json`; "Gedenkdag" line on story pages; in-app strip under the time slider ("Vandaag in de kaartgeschiedenis" / "Kaartkalender · over N dagen"), NL/EN/ZH, hidden in embed | done | 2026-12-17 — see Loop Log |
| B-47 | Open data export: `tools/build_open_data.py` → `data/stories.{geojson,csv}`, `data/landmarks.{geojson,csv}` (own text + coordinates, CC-BY 4.0, no third-party photos) + `data/index.html` with schema.org `Dataset` JSON-LD (Google Dataset Search) and cite line; linked from about/press/llms.txt | done | 2026-12-17 — re-run the tool after editing stories/landmarks |
| B-48 | Licence policy mismatch: 16 of 32 landmark photos in `landmarks/landmarks.json` are CC-BY-SA (2.5/3.0/4.0; was 22 before B-52), while this file's rule says CC0/PD/CC-BY only. The `_schema` comment inside `landmarks.json` does allow CC-BY-SA, so the two documents disagree. The photos are hotlinked with maker, licence and source | BLOCKED(user) | Owner decides: (a) accept CC-BY-SA for hotlinked, attributed photos (loop then updates the rule text), or (b) loop replaces them with CC0/PD/CC-BY photos city by city |
| B-49 | Map stories batch 8 — second/third stories for Leiden, Utrecht, Eindhoven: Leidens Ontzet 1574 (3 Oct, inundation relief, university 1575), Utrecht & the Nieuwe Hollandse Waterlinie (1815 decision, lunetten → Lunetten district, Fort bij Rijnauwen 1867–69, UNESCO 26 Jul 2021), Eindhoven Strijp-S (Philips 1916 → sold 2002 → district) + share cards, themes, calendar date, outreach pairings | done | 2026-12-21 |
| B-53 | "Share this day as a card" button under the in-app anniversary strip: 1080×1080 then/now card (date, title in NL/EN/ZH, both Kadaster credits) + link to the story; paste-ready 1 Jan and 12 Jan posts in LAUNCH_COPY | done | 2026-12-31 — see Loop Log |
| B-54 | North star 1 (5M pageviews by 2026-12-31) reaches its date today. No pageview number has ever been available to the loop: GoatCounter's public counter answers 403 because the setting "allow using the visitor counter" is off | BLOCKED(user) | Owner: (a) read the total at https://yunching.goatcounter.com, or turn that setting on so the loop can read it each run; (b) set a new goal and date for 2027 |

### P2 — institutional / academic track
| id | item | status | notes |
|---|---|---|---|
| B-20 | `about.html` / colofon: method (RD→3857 reprojection, PMTiles), data sources & licenses, citation block (BibTeX), contact | done | 2026-08-13 |
| B-21 | Outreach emails NL/EN drafted (Kadaster, Amsterdam Time Machine/UvA, TU Delft, CLUE+ VU, Netherlands eScience Center) | done | see docs/OUTREACH.md — owner sends |
| B-22 | Submission targets: DH Benelux 2027, FOSS4G-NL, Stimuleringsfonds Creatieve Industrie open call | done | 2026-08-24 — see `docs/SUBMISSIONS.md` and Loop Log |
| B-23 | Zenodo DOI for the repo (citable artifact) | done | 2026-08-13 — published. Concept DOI (always latest) `10.5281/zenodo.21924251`, v1 DOI `10.5281/zenodo.21924252`. Both verified resolving. Wired into about.html (3 languages) + README badge + BibTeX. Also added a MIT LICENSE file with a third-party data carve-out, which the deposit needed. |

### P3 — app-store track (owner-driven, guides ready)
| id | item | status | notes |
|---|---|---|---|
| B-30 | TWA build + Play listing | BLOCKED(user) | tools/TWA_BUILD.md; needs keystore + $25 account |
| B-31 | iOS Capacitor build | BLOCKED(user) | same guide, needs macOS/Xcode |

## Loop protocol

1. `git pull` latest branch state first; work only on `claude/peaceful-gauss-axvnhn`.
2. Pick top unblocked item(s) sized to one session (1–3 items max, finish > start).
3. Verify before push: extract inline scripts (skip `application/ld+json`) → `node --check`;
   JSON files → parse check; if the app's behavior changed, sanity-check the affected flow.
4. Push with `git push -u origin claude/peaceful-gauss-axvnhn` (retry w/ backoff on network fail).
   Run `python3 tools/check_site.py --live` (add `--images` when photos change): local errors must be 0. If pages are missing
   from the live site, B-50 is open: say so first in the report, and prefer release
   readiness over adding more undeployed content.
5. Update backlog statuses above + append Loop Log entry below (date, shipped, next, blockers).
6. Licensing: only CC0/PD/CC-BY, attribution required, verify via Wikimedia Commons
   `imageinfo` API or PDOK/Kadaster license pages. When in doubt, skip the asset.
7. Keep `pmtiles/` total under ~300 MB (GitHub soft limits; Pages serves fine below that).
8. Anything needing owner action → mark `BLOCKED(user)` with a one-line instruction;
   the loop's final chat message should list all BLOCKED items as the owner's to-do list.

## Loop Log

- **2026-12-31** — B-53 shipped to the branch (not live: B-50, PR #7 still open, 27 of 127 sitemap URLs live). New button under the anniversary strip makes a square share card from the map part of the story's baked then/now image, with the date and title in the interface language, and shares it with the story link. Without file sharing it downloads the image and copies the text. `almanac.json` gains `img` (written by `build_story_pages.py`; the button stays hidden without it). LAUNCH_COPY has ready posts for 1 and 12 January, using only facts already in the stories. Opened B-54: the 5M goal's date is today and there is no number to report. Verified: `check_site.py` 105 pages, 2103 links, 0 errors; headless Chromium at 390 px with mocked dates, 6 cases over NL/EN/ZH: share, cancelled share, refused share (falls back to download), download, missing image (error label), and hidden in embed mode; 0 page errors. Not tested: the native share sheet on a real phone. pmtiles/ unchanged (212 MB). Next: after the merge run `--live` and remove the two "not live" warnings; then second stories for cities with one. Blockers: **B-50 merge PR #7**, B-54 pageviews and new goal, posting launch copy, outreach Emails 1–5, Zenodo new version, B-30/B-31, B-48 licence decision.
- **2026-12-28** — B-52 shipped to the branch (not live: B-50, PR #7 still open). While PR #7 waits, picked a release-readiness fix over new content. All 32 landmark photos and 93 postcards were compared with the Commons `imageinfo` API; the 93 postcards were all fine. Landmarks: (1) five photo files do not exist on Commons, so visitors saw broken images (Tuschinski, Eigen Haard Zaanstraat, Schröderhuis, Witte Huis, Haarlem Stadhuis). Replaced with CC0/PD/CC-BY photos, each viewed to confirm the building. The Zaanstraat photo shows Spaarndammerplantsoen 88–102, identified by its façade, because the Commons page itself does not name the block. (2) Van Nelle was CC-BY-SA 4.0, not 3.0; Het Schip is CC-BY 3.0, not -SA. (3) Ten entries had no photographer; all now have one. (4) Sharing any landmark sent an empty title and the words "Public Domain" even for CC-BY(-SA) photos. Share text, share card and lightbox now give maker + licence, and the shared link opens that landmark. (5) 15 photos used a Commons redirect URL without a CORS header, which blocks drawing the share card; they and 10 full-size originals now use direct 1280 px URLs. Regenerated landmark and city pages. New `check_site.py --images` repeats this audit. Verified: `check_site.py --images` gives 105 pages, 2103 links, 0 errors, and 125 photos checked on Commons, 0 errors; headless Chromium at 390 px: share flow for two landmarks and one postcard, right text and credit, 0 page errors (photos were served locally in that test because Commons throttles this environment). Not re-run: the full 104-page sweep of 2026-12-24. index.html changes are limited to the lightbox credit and share functions. Next: after the merge run `--live` and remove the two "not live" warnings; then the "share today's anniversary" card. Blockers: **B-50 merge PR #7**, GoatCounter number, posting launch copy (next hooks 1 Jan Eindhoven, 12 Jan Leiden, only after the merge), outreach Emails 1–5, Zenodo new version, B-30/B-31, B-48 licence decision.
- **2026-12-24** — B-51 shipped; B-50 opened as the top blocker. **Finding: nothing the loop has pushed since 2026-09-03 is live.** Pages serves `main` (live index.html is byte-identical to `origin/main`), and 100 of 127 sitemap URLs return 404. Earlier entries said "shipped" meaning "pushed to the branch"; they did not flag this. So links in `docs/LAUNCH_COPY.md` / `docs/OUTREACH.md` to stories, themes, press and data pages would have failed for readers, including the 1 Jan and 12 Jan hooks. This session therefore went to merge readiness, not batch 9 of stories. (1) New `tools/check_site.py` (standard library + node), result: 105 pages, 3 inline scripts, 99 JSON-LD blocks, 12 JSON files, 2103 internal links, 127 sitemap URLs, 0 errors. (2) Test-merged into `origin/main`: no conflicts, and the merged tree is identical to the branch. Ran that tree in headless Chromium: 104 static pages at 390 px, app at 390 and 1280 px (NL/EN/ZH labels, compare, cite, embed, `?landmark=` link, calendar strip), 0 page errors, no failed requests in the app. Not exercised: GPS walk recording, video export, 3D mode. (3) That run found one bug, fixed: source tables in `about.html` pushed the page 254 px too wide on phones. (4) "Not live yet" warnings at the top of LAUNCH_COPY and OUTREACH. index.html and pmtiles/ unchanged (212 MB). Next: after the merge, run `--live`, remove the two warnings; then the "share today's anniversary" card. Blockers: **B-50 merge**, GoatCounter number, posting launch copy, outreach Emails 1–5, Zenodo new version with `data/`, B-30/B-31, B-48 licence decision.
- **2026-12-21** — B-49 shipped (all prior rows done/BLOCKED; picked "second stories for Leiden/Utrecht/Eindhoven" from the 2026-12-17 next-ideas — content depth for three cities that had one story each and good institutional hooks). Three new trilingual NL/EN/ZH stories: `leiden-ontzet-1574` (siege 30 Oct 1573–3 Oct 1574 with spring break; dikes breached on Orange's order of 3 Aug 1574; Boisot's ~320 vessels left Rotterdam 10 Sep; Lammenschans abandoned night of 2–3 Oct; university inaugurated in the Pieterskerk 8 Feb 1575; deliberately left out the Van der Werff "eat my body" legend, which nl.wikipedia notes is a later invention; 1815 vs now — capped at z13 on the card, which shows the whole polder landscape around the singels; `on` 10-03 → now in the calendar and app strip), `utrecht-waterlinie` (Willem I's 1815 decision, line complete c. 1870, flooded 1870/1914–18/1939–40/1944–45, Fort bij Rijnauwen 1867–69 / 32 ha largest fort, lunettes on the Houtense Vlakte → today's Lunetten district — the 1850 sheet literally labels them, UNESCO "Hollandse Waterlinies" 26 Jul 2021; 1850 vs now z14, 1900 Rijnauwen z16), `eindhoven-strijp-s` (first Philips factory 1916, NatLab early 1920s, Klokgebouw 1928, RAF raid 6 Dec 1942, site sold 2002, first residents 2012; 1900 fields vs now z16, 1950). All facts from nl.wikipedia pages fetched this run (the MediaWiki API was rate-limited, so pages were read via WebFetch); no new third-party images. Themes: water +2, vestingsteden +2, stadsplanning +1. Share cards baked (157–175 KB). Regenerated hub/themes/timeline/calendar (12 dates), city pages leiden/utrecht/eindhoven, Pieterskerk landmark page, `data/` export (35 stories). Sitemap 127 URLs (+3, lastmod bumped on 11). `llms.txt` list; `docs/OUTREACH.md` Email 4 pairings (Het Utrechts Archief now 3 stories, RHC Eindhoven/Philips Museum, Erfgoed Leiden/3 October Vereeniging) + Email 5 row for the Hollandse Waterlinies partners; `docs/LAUNCH_COPY.md` 3 Oct anniversary row. Verified: 4 inline scripts (index.html ×2 untouched, kalender, plus one other story-section page) `node --check` OK, all JSON/GeoJSON/webmanifests + 99 JSON-LD blocks parse, sitemap well-formed; headless Chromium at 390 px: no horizontal scroll on the 3 new pages, og:image → own card, each first button opens the app in compare mode at the right city/year/view, calendar lists Leiden, thema-water lists the Waterlinie, 0 page errors. pmtiles/ unchanged (212 MB). Next ideas: "share today's anniversary" card from the app strip; more `on` dates (e.g. 26 Jul for the Waterlinie UNESCO listing is a weak hook — prefer event dates); second stories for cities with one (Groningen has 2; Zwolle, Deventer, Gouda, Amersfoort, Hilversum, Leeuwarden, Den Bosch, Dordrecht, Middelburg, Arnhem have 1). Blockers: GoatCounter number to report, posting launch copy (next dated hook: 1 Jan Eindhoven), sending outreach Emails 1–5, Zenodo new version with `data/`, B-30/B-31, B-48 licence decision.
- **2026-12-17** — B-46 + B-47 shipped (all prior rows done/BLOCKED; picked "this day in map history" and a linked-data/open-data export from the 2026-12-14 next-ideas — a daily return reason in the app plus a citable dataset for the academic track). (1) `stories.json` gains `on` for 10 stories, using only dates the story texts / anniversary table already state (1 Jan 1920, 12 Jan 1807, 22 Feb 1944, 13–16 Apr 1945, 14 May 1940, 17 May 1940, 1 Aug 1674, 17 Sep 1944, 20 Sep 1839, 18–19 Nov 1421) plus 5 May → thema-oorlog. `build_story_pages.py` renders a "Gedenkdag · On this day" line on those story pages, a new `stories/kalender.html` (by month, ItemList JSON-LD, APA cite, tiny inline script that highlights today or shows the next date) and `stories/almanac.json`; hub + every story footer link the calendar. (2) App: a strip under the opacity slider in the default "Tijd" tab shows today's anniversary ("Vandaag in de kaartgeschiedenis") or the next one ("Kaartkalender · over 15 dagen"), linking to the story; NL/EN/ZH, re-renders on language switch, hidden in `?embed=1`, fails silently if the JSON is missing. First placed in the "Meer" tab but moved after a screenshot showed it would be invisible there. (3) `tools/build_open_data.py` → `data/` with stories (60 KB GeoJSON incl. all map-view deep links; CSV) and landmarks (GeoJSON/CSV; landmark photos deliberately excluded because they keep their own licences) + `data/index.html` with two schema.org `Dataset` blocks (license, creator, DOI citation, spatial/temporal coverage, DataDownload distributions) for Google Dataset Search. Linked from about.html (method section + footer), press.html, llms.txt; LAUNCH_COPY gains a calendar pinned-post and an open-data post for r/gis / r/datasets / DH lists. Sitemap 124 URLs (+2; lastmod bumped on 44 pages). Found while exporting: 22 of 32 landmark photos are CC-BY-SA, which contradicts the CC0/PD/CC-BY rule → new B-48 for an owner decision. Verified: 3 inline scripts (2 in index.html, 1 in kalender) `node --check` OK, all JSON/GeoJSON/webmanifests + 96 JSON-LD blocks parse, sitemap well-formed; headless Chromium with mocked dates: strip shows "over 15 dagen → 1 jan. 1920" on 17 Dec, "On this day → 14 May 1940" on 14 May (EN), "地圖史上的明天" on 13 May (ZH), the Groningen 13–16 Apr span on 15 Apr; calendar and data pages have no horizontal scroll at 390 px; no page errors. pmtiles/ unchanged (212 MB). Next ideas: Zenodo new version including `data/` (owner click), a "share today's anniversary" card from the strip, second stories for Leiden/Utrecht/Eindhoven, more `on` dates as stories are added. Blockers: GoatCounter number to report, posting launch copy (incl. calendar/open-data posts), sending outreach Emails 1–5, B-30/B-31, B-48 licence decision.
- **2026-12-14** — B-44 + B-45 shipped (all prior rows done/BLOCKED; picked "stories for Delft/Haarlem/Nijmegen" and "per-city timeline" from the 2026-12-10 next-ideas). (1) Three new trilingual stories: `delft-vermeer-oostpoort` (View of Delft c. 1660–61 across the Kolk; town gates demolished c. 1840, only the Oostpoort survives, towers raised 1519 — checked against nl.wikipedia; station 1847, rail tunnel 2015; 1850 vs now z15, 1900 Oostpoort z17), `haarlem-spoorweg-1839` (first Dutch train Amsterdam–Haarlem 20 Sep 1839, verified en.wikipedia; Oude Lijn; 1908 station; 1850 vs now, 1900), `nijmegen-spiegelwaal` (dike at Lent moved ~350 m, side channel Spiegelwaal + island Veur-Lent completed 2016, verified via RWS/climate-adapt search; Waalsprong; 1950 vs now, 2000 before works). Kept unverifiable details out (e.g. De Oversteek opening year). Share cards baked (136–195 KB). Themes: stadsplanning +2, vestingsteden +1, water +1. (2) Chronology: every story now has `when` (+ `when_approx` → 'ca.'); new `stories/tijdlijn.html` lists all 32 by century (8th→21st) with anchors `#y-<id>`, ItemList (ascending) + temporalCoverage 0768/2016 JSON-LD and an APA cite line; each story page shows 'Kernjaar · Key year' linking to its timeline anchor; city pages sort stories by year with a year badge and a timeline link; timeline linked from stories hub, every story footer, press.html, about.html, llms.txt. `docs/LAUNCH_COPY.md`: 20 Sep Haarlem anniversary row + a timeline post (NL/EN). Sitemap 122 URLs (+4; lastmod bumped on 58 regenerated pages). Verified: index.html 2 inline scripts `node --check` OK (index.html untouched), all JSON + 94 JSON-LD blocks parse, sitemap well-formed; headless Chromium: timeline renders 32 items at 390 px with no horizontal scroll, each new story's first button opens the app at the right city/year/view in compare mode, no page errors. Next ideas: Wikidata/linked-data export of stories (owner account needed to edit Wikidata — could ship a ready QuickStatements file), a 'this day in map history' strip on the app (uses the anniversary table), second stories for Leiden/Utrecht/Eindhoven. Blockers unchanged (GoatCounter number, posting launch copy incl. timeline post, sending outreach Emails 1–5, B-30/B-31).
- **2026-12-10** — B-42 + B-43 shipped (all prior rows done/BLOCKED; picked "more second stories" and "LAUNCH_COPY variant around a theme page" from the 2026-12-07 next-ideas). (1) Four new trilingual NL/EN/ZH map stories in `stories/stories.json` → `stories/<id>.html`: `amsterdam-grachtengordel` (1613 extension, 1660s continuation to the Amstel, Jordaan, UNESCO 2010; 1815 vs now, 1900), `denhaag-binnenhof` (13th-c. counts' court, Ridderzaal under Floris V, States General since late 16th c., city rights 1806, renovation since 2021; 1815 vs now z17, 1900), `groningen-grote-markt-1945` (liberation 13–16 Apr 1945, north/east sides burnt, Martinitoren survived, enlarged square, Forum 2019; 1925 vs now, 1950), `maastricht-ceramique` (Société Céramique site in Wyck → Jo Coenen master plan, Rossi's Bonnefanten 1995, 13th-c. Sint-Servaasbrug; 1900 vs now, 1975). Facts kept to well-established dates; no new third-party images. Themes extended (water +1, oorlog +1, rampen +1, stadsplanning +2). Per-story 1200×630 then/now cards baked with `tools/build_story_og.py` (129–192 KB each, Kadaster CC-BY credits baked in). Regenerated story/city/landmark pages (4 city pages and 4 landmark pages gain story links), sitemap 118 URLs (+4, lastmod bumped on touched pages), `llms.txt` story list updated. (2) `docs/LAUNCH_COPY.md` gains a theme-page Reddit variant (post the content, not the app), an r/MapPorn image post using the Amsterdam 1815 card, and an anniversary calendar (1 Jan Eindhoven, 12 Jan Leiden, 22 Feb Nijmegen, 13–16 Apr Groningen, 5 May themes, 14 May Rotterdam, 17 May Middelburg, 1 Aug Utrecht, 17 Sep Arnhem, Open Monumentendag, 18–19 Nov Dordrecht) so evergreen pages get re-posted every year. Verified: both index.html inline scripts `node --check` OK, all JSON + 88 JSON-LD blocks parse, sitemap well-formed; headless Chromium: each new story's first button opened the app at the right city/year in compare mode, og:image points to the story card, theme page lists the new story, 0 page errors. Next ideas: stories for Delft (Vermeer's view / Oostpoort), Haarlem Grote Markt, Nijmegen Waalsprong 2010s; a per-city "timeline" block on city pages listing story dates; Wikidata items for stories/landmarks (institutional linked-data signal). Blockers unchanged (posting launch copy incl. new theme/anniversary posts, sending outreach Emails 1–5, B-30/B-31).
- **2026-12-07** — B-40 + B-41 shipped (all prior rows done/BLOCKED; picked "per-story OG images" and "link the theme pages / pitch them to national bodies" from the 2026-12-03 next-ideas, both shareability multipliers for links already in circulation). (1) New `tools/build_story_og.py` bakes a 1200×630 then/now card per story into `assets/og/story/<id>.jpg`: left half = Topotijdreis map for the story's first compare view year (snapped to `AVAIL`, local PMTiles archive first, online RD→3857 reprojection via `bake_pmtiles.render_tile` as fallback), right half = PDOK BRT Achtergrondkaart for the exact same window, year / "nu · today" chips, Dutch title, and both attributions ("Topotijdreis © Kadaster, CC-BY 4.0 · BRT Achtergrondkaart © Kadaster/PDOK, CC-BY 4.0"). Zoom is capped per era (z13 before 1830, z15 for 1860–1889, else z16) because early sheets turn into blown-up lettering — found by visually reviewing a contact sheet of all 25 (Leiden 1815 was unreadable at z17). 25 images, 4.0 MB total. `build_story_pages.py` now uses them for og:image / twitter:image / Article JSON-LD `image` with a descriptive alt text (falls back to the city card if a story has no image); theme pages use their first story's card. No new third-party imagery — both halves are Kadaster CC-BY 4.0 data already credited on credits/about. (2) Theme pages linked from press.html (Links list + licence note that press may reuse `assets/og/story/*.jpg`), about.html footer and llms.txt. `docs/OUTREACH.md` gains Email 5 (NL): national organisations pitched with a theme page instead of a single city story, with a pairing table (RCE, Stichting Menno van Coehoorn, NIOD / Nationaal Comité 4 en 5 mei, Watersnoodmuseum / Unie van Waterschappen, Het Nieuwe Instituut, Kadaster + KNAG). Sitemap lastmod bumped on 32 touched pages. Verified: both index.html inline scripts `node --check` OK, all JSON/webmanifests + 86 JSON-LD blocks parse, sitemap well-formed, every story page's og:image points to an existing file. index.html untouched (postcard/landmark/PMTiles flows unaffected). Next ideas: more second stories (Amsterdam grachtengordel 1613, Den Haag Binnenhof, Groningen/Maastricht), then/now share cards for city pages using the same builder, a LAUNCH_COPY variant built around one theme page (e.g. r/thenetherlands "hoe 9 Nederlandse steden met water leefden"). Blockers unchanged (GoatCounter number, posting launch copy, sending outreach Emails 1–5, B-30/B-31).
- **2026-12-03** — B-39 shipped (all prior rows done/BLOCKED; picked the "themed collection" + "second story for big cities" ideas from 2026-11-30). (1) `stories/stories.json` gains a `themes` list; `tools/build_story_pages.py` now renders 5 cross-city collection pages `stories/thema-{water,oorlog,vestingsteden,rampen,stadsplanning}.html` (Dutch-first title/description, trilingual intro, each story with NL lede + direct map deep link, CollectionPage+ItemList JSON-LD, APA cite line, links to the other themes). Every story page now carries a "Thema's · Themes" block (theme links + up to 4 related stories, other cities first) and theme keywords in its Article JSON-LD; the hub lists themes above all stories. Every story belongs to ≥1 theme — this turns 25 isolated pages into a dense internal-link mesh and gives shareable list URLs (e.g. "how Dutch cities lived with water") for Reddit/press/outreach. (2) Two new trilingual stories: `utrecht-dom-1674` (nave collapsed in the storm of 1 Aug 1674, tower 1321–1382 ~112 m, rubble cleared 1826 → Domplein, nave outline in the paving; 1850 vs now z17, 1815) and `rotterdam-kop-van-zuid` (HAL headquarters 1901 on the Wilhelminapier, emigrants, Hotel New York 1993, Erasmusbrug 1996 by Ben van Berkel; 1925 vs now, 1975; linked to Witte Huis landmark). Facts limited to well-established dates; no new third-party images. Regenerated hub, 25 story pages, city pages (utrecht/rotterdam changed) and Witte Huis landmark page. Sitemap +7 URLs (114), lastmod bumped on 34 touched pages; `llms.txt` updated. Verified: both index.html inline scripts `node --check` OK, all JSON/webmanifests + 86 JSON-LD blocks parse, sitemap well-formed; headless Chromium: hub shows 5 themes + 25 stories, thema-water lists 9, both new stories' compare buttons opened the app in compare mode at the right city/year/view, 0 page errors. Next ideas: link the theme pages from the app footer/about/press and from OUTREACH (themes suit national bodies like Rijksdienst voor het Cultureel Erfgoed, Watersnoodmuseum, NIOD), per-story OG images, more second stories (Amsterdam grachtengordel 1613, Den Haag Binnenhof). Blockers unchanged (GoatCounter number, posting launch copy, sending outreach incl. Email 4, B-30/B-31).
- **2026-11-30** — B-38 shipped (all prior rows done/BLOCKED; finished the stories track flagged "next" on 2026-11-26). Seven new trilingual NL/EN/ZH map stories → `stories/<id>.html`: `amersfoort-rd-nulpunt` (Onze Lieve Vrouwetoren as the central point of the Rijksdriehoeksmeting, x=155 000/y=463 000, tying the app's own RD→EPSG:3857 method to a place — strong hook for Kadaster/academic outreach), `dordrecht-eiland` (St Elizabeth's flood 1421, Biesbosch, Haringvliet closure 1970, national park 1994), `gouda-binnen-de-singels` (city rights 1272, Markt, Waag 1668 by Pieter Post), `zwolle-stadsgracht` (Hanze 1407, star moat, ramparts → parks), `deventer-ijsselfront` (Lebuinus c. 768, Bergkwartier restoration from the 1960s), `denbosch-vesting-binnendieze` (siege 1629, Bossche Broek kept unbuilt, Binnendieze), `leeuwarden-terpen-singels` (terpen on the Middelzee, city rights 1435, Oldehove, European Capital of Culture 2018). Facts kept to well-established dates and consistent with the sourced landmark texts; no new third-party images. **Stories now cover all 21 of 21 cities.** `build_story_pages.py` CITY_NAMES gained the 7 cities; regenerated hub, 7 city pages, 7 landmark pages (generators otherwise byte-identical). Sitemap +7 URLs (107 total), lastmod bumped on 15 touched pages; `llms.txt` list extended; `docs/OUTREACH.md` Email 4 pairing table +7 rows (Archief Eemland + Kadaster, Regionaal Archief Dordrecht, Streekarchief Midden-Holland, Collectie Overijssel, Erfgoed 's-Hertogenbosch, Tresoar). Verified: both index.html inline scripts `node --check` OK, all JSON/webmanifests + 79 JSON-LD blocks parse, sitemap well-formed; headless Chromium: every new story's compare button opened the app with compare active at the right city/year/lat/lng/z, landmark link present, hub lists 23, 0 page errors. Next ideas: a second story for big cities lacking depth (Utrecht Dom tower/1674 storm, Rotterdam Kop van Zuid), a themed "water" or "fortress" story collection page linking stories across cities (internal linking + shareable list), per-story OG images. Blockers unchanged (GoatCounter number, posting launch copy, sending outreach incl. Email 4, B-30/B-31).
- **2026-11-26** — B-37 shipped (all prior rows done/BLOCKED; continued the stories track flagged "next" on 2026-11-23). Three new trilingual NL/EN/ZH map stories in `stories/stories.json` → `stories/<id>.html`: `arnhem-1944` (Market Garden from 17 Sep 1944, northern bridgehead held by a small British force, evacuation and damage incl. Eusebiuskerk, bridge rebuilt and renamed John Frostbrug 1977; 1925 vs now at z16, 1950), `leiden-buskruitramp` (gunpowder ship exploded 12 Jan 1807 on the Steenschuur, 150+ dead, site left as 'de Ruïne', park named after burgomaster Van der Werff late 19th c.; 1815 vs now at z17, 1900), `hilversum-dudok` (Dudok director of public works 1915, Raadhuis 1928–1931, Duiker's Zonnestraal 1926–1928; 1900 vs now, 1950). Facts limited to well-established dates and consistent with the sourced landmark texts; no new third-party images. Stories now cover 14 of 21 cities (new: Arnhem, Leiden, Hilversum). `build_story_pages.py` CITY_NAMES gained Hilversum. Regenerated story hub, 3 city pages and 4 landmark pages (story blocks). Sitemap +3 URLs (100 total), lastmod bumped on touched pages; `llms.txt` list extended. `docs/OUTREACH.md` Email 4 now has a story↔archive pairing table (14 archives/museums, each mapped to its story URL) so the owner can send without looking anything up. Verified: both index.html inline scripts `node --check` OK, all JSON/webmanifests + 72 JSON-LD blocks parse, sitemap well-formed; headless Chromium: each new story's compare button opened the app with `compare-active` at the right city/year/view, landmark/hub links present, 0 page errors. Next: stories for the remaining 7 cities (Dordrecht, Gouda, Zwolle, Deventer, Den Bosch, Leeuwarden, Amersfoort). Blockers unchanged (GoatCounter number, posting launch copy, sending outreach incl. Email 4, B-30/B-31).
- **2026-11-23** — B-36 shipped (all prior rows done/BLOCKED; continued the content-depth/SEO track flagged "next" on 2026-11-19). Four new trilingual NL/EN/ZH map stories in `stories/stories.json` → `stories/<id>.html`: `haarlem-haarlemmermeer` (1836 storms, drained 1849–1852 by the Leeghwater/Cruquius/Lynden steam stations, Ringvaart keeps the old shoreline, Schiphol in the polder; 1815 vs now at z11, 1875), `denhaag-scheveningen` (Huygens' Scheveningseweg 1665, Kurhaus opened 1885 / burned 1886 / rebuilt; 1900 vs now, 1850), `maastricht-vesting` (fortress status lost 1867, outworks levelled, Helpoort as oldest surviving town gate; 1850 vs now, 1900; linked to Sint-Servaas landmark), `delft-tu-wijk` (Royal Academy 1842, post-war campus along the Mekelweg, Aula 1966 by Van den Broek & Bakema, TU Delft name 1986; 1950 vs now, 1975; linked to Nieuwe Kerk landmark). Stories now cover 11 of 21 cities (new: Haarlem, Delft, Maastricht). Facts limited to well-established dates; no new third-party images. Regenerated story hub, city pages (delft/denhaag/haarlem/maastricht) and 2 landmark pages — generator output otherwise byte-identical. Sitemap +4 URLs (97 total), lastmod bumped on touched pages; `llms.txt` story list extended. Verified: both index.html inline scripts `node --check` OK, all JSON/webmanifests + 69 JSON-LD blocks parse, sitemap well-formed; headless Chromium: each new story's compare button opened the app with `compare-active` at the right city/year/view, 0 page errors. Next: stories for the remaining 10 cities without one (Leiden 1574/singels, Dordrecht, Gouda, Zwolle, Deventer, Arnhem 1944, Den Bosch, Leeuwarden, Amersfoort, Hilversum), a short NL outreach line pointing Haarlem/Maastricht/Delft archives (Noord-Hollands Archief, RHCL, Stadsarchief Delft) to their new stories. Blockers unchanged (GoatCounter number, posting launch copy, sending outreach incl. Email 4, B-30/B-31).
- **2026-11-19** — B-35 shipped (all prior rows done/BLOCKED; continued the content-depth/SEO track flagged "next" on 2026-11-16). (1) Four new trilingual NL/EN/ZH map stories in `stories/stories.json` → `stories/<id>.html`: `amsterdam-centraal` (Cuypers' station on three artificial islands in the IJ, opened 1889; 1875 vs now, 1900), `denhaag-vredespaleis` (Zorgvliet estate → Peace Palace 1913, Carnegie/Cordonnier, ICJ since 1946; 1900 vs now, 1925), `eindhoven-groot-eindhoven` (Philips 1891, 1 Jan 1920 merger with Woensel/Stratum/Strijp/Gestel/Tongelre, Witte Dame 1928–1931; 1900 vs now, 1950), `groningen-vestingwet` (ramparts levelled after the 1874 Fortifications Act, Noorderplantsoen; 1850 vs now, 1900). Facts limited to well-established dates and consistent with the sourced landmark texts; no new third-party images. (2) `tools/build_landmark_pages.py` now renders a "Map stories · Kaartverhalen" block on any landmark page referenced by a story (7 pages) — closes the internal-link loop story ↔ landmark ↔ city. City pages for amsterdam/denhaag/eindhoven/groningen regenerated (story block), hub now lists 9, sitemap +4 URLs (93 total) with lastmod bumped for touched pages, `llms.txt` updated. `stories.json` re-serialised with indent=2 (formatting only, values unchanged). Verified: both index.html inline scripts `node --check` OK, all JSON + 65 JSON-LD blocks parse, sitemap well-formed; headless Chromium: each new story's first button opened the app in compare mode at the right city/year/view (Amsterdam's 1875 snaps to its 1872 archive, as expected), landmark page shows story link, 0 page errors. Next: more stories (Haarlemmermeer drainage 1849–52, Zuiderzee/Afsluitdijk 1932 — needs coastal towns, Scheveningen, Leiden/Delft canals filled), a Dutch-language outreach line pointing the Groningen/Eindhoven archives to their new stories. Blockers unchanged (GoatCounter number, posting launch copy, sending outreach incl. Email 4, B-30/B-31).
- **2026-11-16** — B-33 + B-34 shipped (all prior rows done/BLOCKED; picked content depth + SEO anchors + institutional hook over more era bakes, since every era already streams online and pmtiles is at 212 MB). (1) New `stories/` section: 5 trilingual NL/EN/ZH "kaartverhalen" (Rotterdam bombing 14 May 1940 & Basisplan; Berlage's Plan Zuid 1917; Middelburg fire 17 May 1940; Nijmegen 22 Feb 1944 & Waalbrug; Utrecht Catharijnesingel filled early 1970s / reopened 2020), data in `stories/stories.json`, built by new `tools/build_story_pages.py` into static pages with Dutch-first titles, og/twitter cards (city OG image), Article JSON-LD, APA cite line with DOI, and buttons that deep-link (city/year/lat/lng/z/compare) into the exact then/now view; hub `stories/index.html` (CollectionPage JSON-LD). Facts kept to well-established dates, no new third-party images. Linked from the 5 city pages (`build_city_pages.py` now renders a "Map stories" block), the app footer (new i18n key `foot.stories`), about/press footers, `llms.txt`, sitemap (+6 URLs, city lastmod bumped). (2) `docs/OUTREACH.md` Email 4 (NL) for city archives/heritage societies pitching their city's story + iframe embed and inviting corrections from their collections (a route to institutional relationships); press.html embed section got `id="embed"` anchor. Verified: both inline scripts `node --check` OK, all JSON + 27 JSON-LD blocks parse, sitemap well-formed; headless Chromium: story button opened `?city=rotterdam&year=1900…&compare=1` in compare mode, Utrecht 1975 view loaded, hub lists 5, footer shows "Map stories", 0 page errors. Next: more stories (Haarlemmermeer, Afsluitdijk-era Zuiderzee towns, Den Haag/Scheveningen, Eindhoven Philips growth), optional 1975 bakes for Rotterdam/Utrecht if budget allows. Blockers unchanged (GoatCounter number, posting launch copy, sending outreach incl. new Email 4, B-30/B-31).
- **2026-11-12** — B-32 shipped (embeddable map; all prior rows done/BLOCKED). Newsrooms, heritage institutions and bloggers can now embed the live map: `?embed=1` hides the panel, FABs, legend and daily-card popup and shows a compact bar with the era chips (moved, not duplicated) plus an "<City> · <year> — open full map ↗" link (URL minus `embed`), keeping Leaflet's Kadaster attribution. New "Embed this map (iframe) / Kaart insluiten / 嵌入此地圖" button in the time pane copies an `<iframe>` for the exact view plus a `<p>` with a dofollow backlink, Zenodo DOI and "© Kadaster, CC-BY 4.0" — every embed is an inbound link, and embed loads count as GoatCounter pageviews. `press.html` gained an "Embed the map" section with a ready Rotterdam-1900 snippet; `llms.txt` documents the parameter; sitemap lastmod for press bumped. No assets/licences touched. Verified: both inline scripts `node --check` OK, JSON/sitemap parse; headless Chromium: embed URL hides panel/daily, 9 era chips work and update the link, copy button produced the expected snippet, 0 page errors. hreflang on static pages deliberately skipped: each page is one trilingual URL, so there are no alternates to declare. Next: 1925/1975 eras (pmtiles 212 MB, near budget), embed outreach line in docs/OUTREACH.md for heritage orgs. Blockers unchanged (GoatCounter number, posting launch copy, sending outreach, B-30/B-31).
- **2026-11-09** — B-29 shipped (academic-citability; all prior rows done/BLOCKED). New "Cite this view / Citeer deze weergave / 引用此畫面 (APA)" button in the time pane copies an APA-style citation of the current view: city, map year, deep link (lat/lng/z), access date, Zenodo concept DOI `10.5281/zenodo.21924251`, and "© Kadaster, CC-BY 4.0". Gives researchers/journalists a one-click citation that credits the data source and the owner — supports the institutional-support goal. No assets or licences touched. Verified: both inline scripts `node --check` OK; headless Chromium test copied the expected string with 0 page errors. Next: 1925/1975 eras (pmtiles at 212 MB, near budget), hreflang tags on static pages, GoatCounter number (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-11-05** — B-28 shipped (share-loop work; all prior rows done/BLOCKED). The URL previously stored only city+year, so a shared link never reproduced what the sender was looking at. Now `syncURL()` also writes `lat`, `lng`, `z` (on every `moveend`) and `compare=1`; on load these restore the exact viewport (bounds-checked to NL) and compare mode. New "Share this view / Deel deze kaartweergave / 分享此畫面連結" button in the time pane uses `navigator.share` with a clipboard fallback and "link copied" feedback (NL/EN/ZH). No assets or licences touched. Verified: both inline scripts `node --check` OK; headless Chromium load of `?city=utrecht&year=1850&lat=52.09&lng=5.12&z=16&compare=1` restored compare mode and the URL, share button gave feedback, 0 page errors. Next: 1925/1975 eras if budget allows (pmtiles ~212 MB), GoatCounter number (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-11-02** — Discoverability/academic-metadata pass (all backlog rows done/BLOCKED). (1) `about.html` gains schema.org `Dataset` JSON-LD (DOI, CC-BY 4.0, Kadaster provenance, 1815/2021 temporal coverage, NL/EN/ZH) so the colofon is eligible for Google Dataset Search — a citable-artifact signal for the institutional goal. (2) New `llms.txt` summarising the site/licences/citation for AI crawlers. (3) New `404.html` (trilingual, noindex) that routes lost visitors back to the app/city guides instead of the GitHub default. (4) Sitemap `<lastmod>` refreshed. No third-party assets. Verified: index.html inline scripts `node --check` OK, JSON-LD parses, sitemap well-formed. Next: 1925/1975 eras if budget allows (pmtiles ~212 MB), GoatCounter number (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-29** — Dutch-first metadata for landmark pages (follow-on from 2026-10-26; all backlog rows done/BLOCKED). `tools/build_landmark_pages.py` now emits `<title>` "<names> | <City> — architectuur & historische kaart" and uses the sourced Dutch description (EN/ZH fallback) for meta/og description on all 32 `landmark/*.html`, matching the Dutch-first city pages — the audience that searches for these buildings and the one the institutional outreach targets. No data or licensing changes. Verified: index.html inline scripts `node --check` OK, all JSON + 32 landmark JSON-LD blocks parse. Next: 1925/1975 eras if budget allows (pmtiles ~212 MB), GoatCounter number (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-26** — Dutch-language SEO for city pages (all backlog rows done/BLOCKED; picked compounding work for the Dutch audience). `tools/build_city_pages.py` now emits Dutch-first `<title>` ("<Stad> — historische kaarten, bezienswaardigheden & ansichtkaarten") and a Dutch meta description (map years, landmark/postcard counts, NL history blurb, then EN tail) on all 21 `city/*.html`, which previously had English-only metadata even though the target search audience is Dutch. Regenerated pages. Verified: index.html inline scripts `node --check` OK, all JSON + city JSON-LD parse. Next: same Dutch-first metadata for landmark pages, 1925/1975 eras if budget allows (pmtiles ~221 MB), GoatCounter number (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-22** — Press kit + sitemap freshness (all backlog rows done/BLOCKED; picked compounding media/SEO work toward Dutch press pickup). New trilingual `press.html` (NL/EN/ZH): headline numbers (21 cities, 1815–2021, 32 landmarks, 93 postcards, 55 offline archives — counted from the data files), short pitch paragraphs, links to app/city guides/landmarks/colofon/DOI, licence + reuse statement for press, og/twitter card. Linked from `about.html` footer and added to `sitemap.xml`; every sitemap URL now carries `<lastmod>`. No new third-party assets. Verified: index.html inline scripts `node --check` OK, all JSON parses, sitemap well-formed (82 URLs + press). Next: hreflang/OG polish for landmark pages, 1925/1975 eras if budget allows (pmtiles ~221 MB), GoatCounter number (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-19** — Internal-linking pass on landmark pages (all backlog rows done/BLOCKED, so picked compounding SEO work, the "nearby landmarks links" idea from 2026-10-15). `tools/build_landmark_pages.py` now computes the 3 nearest other landmarks (haversine, can cross cities) and renders a "Nearby landmarks" list with distances on each of the 32 `landmark/*.html` pages — more crawl paths and dwell between per-building URLs. Pure presentation change; no data or licensing changes. Verified: index.html inline scripts `node --check` OK, all landmark JSON-LD blocks and data JSON parse. Next: 1925/1975 eras only if budget allows (pmtiles ~212 MB), GoatCounter number (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-15** — Share-preview + internal-linking pass (all backlog rows already done/BLOCKED, so picked compounding SEO/share work). (1) `city/index.html`, `landmark/index.html`, `about.html`, `credits.html`, `privacy.html` previously had no og:/twitter: tags at all; added og:title/description/url/image (1200×630 `assets/og-image.jpg`) + `summary_large_image` so hub/colofon links shared on X/Reddit/Slack get a card (colofon is the link most likely sent to Dutch institutions). Landmark pages gained the missing `twitter:image`. (2) City pages now carry an "Other cities in <region>" link block (new internal links between all 21 city pages, crawl depth + dwell). Generators `tools/build_city_pages.py` / `build_landmark_pages.py` updated and re-run (53 pages). Verified: index.html inline scripts `node --check` OK, all JSON parses, all 53 JSON-LD blocks parse. Next: 1925/1975 eras if budget allows (pmtiles ~212 MB), landmark-page "nearby landmarks" links, GoatCounter number (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-12** — Per-city share images (follow-on flagged 2026-10-08). New `tools/build_city_og.py` stitches a 1200×630 JPEG per city from the local 1900 PMTiles archive (z15, centred on the archive bounds) with a caption bar and the "© Kadaster, CC-BY 4.0 (Topotijdreis)" attribution baked into the image; 21 files in `assets/og/` (~4.6 MB total, 150–270 KB each). `tools/build_city_pages.py` now emits `og:image` (+width/height/alt) and `twitter:image` with `summary_large_image` on all 21 city pages, which previously had no preview image, so shared city links now get a map-postcard card on X/Reddit/Slack/WhatsApp. Latin names only (no CJK font in the build sandbox). Verified: inline scripts `node --check` OK, JSON parses, spot-viewed the output image. Next: same for landmark pages (use the licensed landmark photo + attribution), 1925/1975 eras only if budget allows (pmtiles ~212 MB), GoatCounter check (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-08** — Added a post-war 1950 era layer. Baked Topotijdreis 1950 archives (z12–17, default bbox, `tools/bake_pmtiles.py`) for nine cities where the 1900/1850 → 1950 → today story is strongest: rotterdam (Blitz-rebuilt centre), middelburg, arnhem and nijmegen (WWII destruction), plus denhaag, utrecht, leiden, delft, haarlem. All 9 exited 0; decoded a non-blank 256×256 tile near each archive's centre at z15 (0 bad). Regenerated `city/*.html` so the map-years stat line lists 1950. `pmtiles/` now ~212 MB of the 300 MB budget (1950 sheets are ~5 MB each — denser than 1850; budget allows ~15 more such archives, so choose carefully). `.venv-pmtiles` recreated locally (gitignored). Verified: inline scripts `node --check` OK, all JSON parses. Next: per-city OG share images for city pages, 1950 for remaining cities only if budget allows (or lower max-zoom to 16 to halve size), GoatCounter check (needs owner). Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-05** — Finished the 1850 era ladder and strengthened the colofon's attribution. (1) Baked 1850 Topotijdreis archives (z12–17, same bbox/zoom defaults, `tools/bake_pmtiles.py`) for the 14 remaining cities (gouda, dordrecht, amersfoort, hilversum, groningen, leeuwarden, zwolle, deventer, arnhem, nijmegen, denbosch, eindhoven, maastricht, middelburg), so all 21 cities now have 1900 + 1850. All 14 exited 0; independently decoded a non-blank tile near each of all 21 1850 archives' centres at z15 (0 bad). `pmtiles/` now ~168 MB of the 300 MB budget. Regenerated `city/*.html` (stat lines list the new year). (2) `about.html` (NL/EN/ZH tables): data-source rows now link to Topotijdreis, the PDOK BRT page, the CC BY 4.0 licence text and Commons:Licensing (all 3 URLs checked 200). Verified: inline scripts `node --check` OK, all JSON parses. Note: first bake attempt silently did nothing because of a stray shell heredoc mistake; re-run from a script file. Next: 1925/1975 for Randstad cities (~50 MB headroom use), per-city share cards/OG images for city pages, check GoatCounter. Blockers unchanged (analytics number, posting launch copy, sending outreach, B-30/B-31).
- **2026-10-01** — Multi-era ladder beyond Amsterdam (follow-on idea (1) from 2026-09-28, adapted). Baked an 1850 Topotijdreis archive (z12–17, same bbox/zoom defaults, via `tools/bake_pmtiles.py`) for six Randstad cities — rotterdam, denhaag, utrecht, leiden, delft, haarlem — chosen over a redundant 2021 era (the app's "today" basemap already covers that side of the compare slider; 1850 adds a genuinely new pre-industrial layer, the strongest "then/now" shareability hook). All six decoded to real non-blank 256×256 tiles at z15 near each city centre; manifest merged by the script's own logic; `pmtiles/` now ~150 MB of the 300 MB budget (~3 MB per archive). Regenerated `city/*.html` so the "historical maps" stat line lists the new years. Verified: both inline scripts `node --check` OK, JSON files parse. Next: 1850 for the remaining cities (~45 MB more); about.html colofon links to Kadaster/Wikimedia attribution pages; GoatCounter check still needs the owner. Blockers unchanged.
- **2026-09-28** — Opened and closed two new backlog rows (B-26, B-27) this session, both direct
  follow-ons flagged as "next up" in the 2026-09-24 entry. First noticed while investigating idea
  (1) from that entry (per-city landing pages): `pmtiles/manifest.json` only ever had archives for
  11 of 21 cities (amsterdam + the Randstad cities from B-11 + hilversum) — the 10 cities added to
  the app purely for landmarks/postcards by B-24/B-14 (groningen, leeuwarden, zwolle, deventer,
  arnhem, nijmegen, denbosch, eindhoven, maastricht, middelburg) never got a baked offline archive.
  Checked whether this was an actual broken feature before treating it as one: it isn't — the app's
  `renderHistTileCanvas()` falls back to live on-the-fly reprojection of the same
  `Historische_tijdreis_<service>` ArcGIS service when no local `.pmtiles` archive matches, so the
  1900↔today compare slider already worked online for all 21 cities. What was actually missing is
  the offline/PWA convenience layer (the "bundled downloads" list in the offline panel) and, now
  relevant, accurate data for the new city pages below. B-26: set up a fresh `.venv-pmtiles`
  (pyproj/pillow/pmtiles/requests), confirmed ArcGIS tile-service reachability first with a single
  test bake (groningen, 673/673 tiles, 22s), then baked the remaining 9 in one batch run using each
  city's existing `CITIES` array center coordinate and the same default bbox/zoom (z12–17) every
  prior single-year city used. All 10 baked at 100% non-empty tile coverage (648–696 tiles each,
  22–40s per city) and merged cleanly into `pmtiles/manifest.json` via the script's own
  merge-by-id logic (no manual JSON editing). Independently verified beyond the script's own
  "planned == non-empty" count: decoded a real, non-blank 256×256 WEBP tile via `pmtiles.reader`
  near each of the 10 new archives' declared center point at z15 (same sandbox-independent
  verification method as every prior PMTiles session). `pmtiles/` grew from 91MB to 134MB, still
  comfortably under the 300MB ceiling — room for roughly another 150MB before that becomes a
  concern. B-27: wrote `tools/build_city_pages.py` (same "bake static output, commit it like any
  other asset" pattern as `tools/build_landmark_pages.py`/B-25) generating `city/<id>.html` for all
  21 cities plus a `city/index.html` hub grouping by region (randstad/noord/zuid). Deliberately ran
  this after B-26, not before, so every city page's "historical maps: X → today" stat line is
  honest for all 21 cities rather than showing a placeholder for the 10 that used to have no
  archive. Each page aggregates, from data already shipped and verified in prior sessions (no new
  research, no new licensing claims — pure presentation-layer aggregation like B-25): the city's
  map-year coverage from the manifest, its architecture-walk landmark(s) as image cards linking to
  their own B-25 static page, and its art postcard(s) as image cards linking to the Commons source,
  plus JSON-LD `City` markup and a CTA back into the live app (`?city=X`). The three-language history
  blurbs are translations (EN/ZH) of the existing NL copy already shipped and reviewed for B-5's
  shared `<noscript>` block — not new historical claims, so this carries none of the
  research/attribution risk B-24/B-14 sessions were careful about. Cross-linked both directions:
  changed the landmark-page breadcrumb (`tools/build_landmark_pages.py`) to link to the new city
  guide instead of straight into the app (`../city/<id>.html` instead of
  `../index.html?city=<id>`), regenerated all 32 landmark pages with the new crumb, added a
  `city/index.html` footer link (new `foot.cities` i18n key, all 3 languages) next to the existing
  landmarks link in `index.html`, and added a city-guide mention + link in all three `about.html`
  language sections and its shared footer nav, mirroring exactly how B-25 wired in the landmark
  pages. Added all 22 new URLs (21 city pages + hub) to `sitemap.xml` at priority 0.7/0.6,
  immediately after the existing `?city=X` rows; verified the resulting file is well-formed XML via
  `xml.etree.ElementTree` with the expected total (82 URLs, up from 60). Verified before push: both
  inline `<script>` blocks in `index.html` pass `node --check`; `landmarks.json`/`postcards.json`/
  `pmtiles/manifest.json` still parse; every one of the 21 new city pages' and all 32 regenerated
  landmark pages' JSON-LD blocks individually parse as valid JSON (scripted `json.loads` check, zero
  failures). A real headless-Chromium pass was available this session (playwright at
  `/opt/pw-browsers`, `NODE_PATH` pointed at the global npm install since no local `node_modules`
  existed) — served the repo over a local static HTTP server and confirmed two things end-to-end
  for a newly-baked city rather than trusting the manifest edit alone: (1)
  `city/groningen.html` renders the correct title and `<h1>`; (2) loading
  `index.html?city=groningen` triggers a real network fetch of the updated
  `pmtiles/manifest.json` followed by a real request for the new
  `pmtiles/groningen-1900.pmtiles` file, proving the app's purely-manifest-driven archive discovery
  (`pmtilesFor()`/`pmtilesCityMap()`, unchanged since B-11) picked up the new archive with zero app
  code changes needed, exactly as the B-11/B-12 pattern promised. This closes the entire backlog
  again: B-26 and B-27 opened and closed in the same session, every other row remains `done`/
  `BLOCKED(user)`. Next up, worth considering for a future pass: (1) bake the 2021 (or latest
  available) era for the 10 newly-1900-only cities too, giving them the same multi-era ladder
  Amsterdam has, now that the bake pipeline and bbox/zoom defaults are proven fast (~30s/archive)
  and there's ~150MB of headroom left; (2) the `about.html` colofon could link to Kadaster/
  Wikimedia's own citation/attribution pages more directly, per the 2026-09-24 entry's idea (2),
  still not attempted; (3) re-check GoatCounter now that ~6 weeks have passed since instrumentation
  (2026-08-13) — still an unresolved, unchanged blocker, see below. Blockers unchanged — see
  end-of-run report.
- **2026-09-24** — Shipped B-25 (new row, opened and closed same session): static, crawlable,
  citable pages for every landmark — the first concrete "next up" idea flagged in the 2026-09-21
  entry once B-24 closed out coverage at 21/21 cities. Problem: all 32 landmarks' rich, independently-
  verified zh/en/nl text (architect, year, style, sourced description, Wikipedia links) only ever
  rendered client-side inside the SPA's lightbox — invisible to search-engine crawlers and with no
  stable per-building URL for an academic reader to link or cite, undercutting both north-star goals
  (SEO surface area for pageviews; citable artifacts for the institutional track). Built
  `tools/build_landmark_pages.py`, a small deterministic generator (same "bake static output, commit
  it like any other asset" pattern as `tools/bake_pmtiles.py`) that reads `landmarks/landmarks.json`
  and writes one static page per landmark to `landmark/<id>.html` (32 pages) plus a
  `landmark/index.html` hub page grouping all landmarks by city. Deliberately used the `landmark/`
  singular directory name (the data file lives at `landmarks/landmarks.json`, plural) to avoid any
  path collision. Each page carries: a real `<title>`/meta-description (word-boundary-truncated, not
  cut mid-word) and OG/Twitter tags using the licensed photo, a `LandmarksOrHistoricalBuildings`
  JSON-LD block (name/altName/description/image/geo/address/sameAs), full NL/EN/中文 sections written
  from the same verified copy already shipped in `landmarks.json` (no new claims — this is a
  presentation-layer change, not new research), attribution + license + Commons source link per the
  standing licensing rule, Wikipedia deep links where they exist, and a "view on the interactive map"
  CTA. Closed the loop back into the live app rather than leaving these as one-way dead-end pages:
  added `?landmark=<id>` support to `index.html` (`loadLandmarks()` now checks
  `params.get('landmark')` after the landmark list loads, switches to the Cards tab, and opens the
  lightbox for that exact item) — a static page's CTA link
  (`index.html?city=X&landmark=Y`) round-trips a visitor straight to the right building's card in the
  live app instead of dropping them at a generic city view. Wired discoverability both directions:
  added a `landmark/index.html` footer link (with a new `foot.landmarks` i18n key in all three
  languages) next to the existing `credits.html` link in the main app, and the same link in
  `about.html`'s footer nav and data-sources tables (all three language sections) describing the
  pages as citable per-building URLs — directly useful for the institutional/academic north-star,
  since a Kadaster or university contact can now link a specific building rather than the whole SPA.
  Added all 33 new URLs (32 landmark pages + the hub index) to `sitemap.xml` at priority 0.6, between
  the existing city-view and city+year rows; verified the resulting file is well-formed XML via
  `xml.etree.ElementTree` and that the URL count (60 total, 33 under `/landmark/`) matches the actual
  file count on disk exactly. Refreshed the two "sell what the app actually has" docs the 2026-09-21
  entry flagged as stale: `docs/LAUNCH_COPY.md` (4 occurrences) and `docs/OUTREACH.md` (2 occurrences,
  the Kadaster NL email and the Amsterdam Time Machine/CLUE+ EN email) previously described the
  architecture-walk feature narrowly as "Amsterdam School" — true when B-13 was the whole of it, no
  longer accurate now that B-24 closed out 21/21-city coverage spanning Gothic, Romanesque, Brabantine
  Gothic, Brick Gothic, Dutch Classicism, New Functionalism and De Stijl. Edited each occurrence
  narrowly in place (not a rewrite) to name the actual span ("Gothic cathedrals to Amsterdam School to
  De Stijl", 21 cities, 32 landmarks) so this still-unposted/unsent copy (per B-4/B-21, unchanged) is
  accurate the day the owner uses it, and added a one-line mention of the new per-landmark citable
  pages to the Show HN and Kadaster/CLUE+ drafts specifically, since a technical/academic audience is
  the one likely to care. Verified before push: both inline `<script>` blocks in `index.html` pass
  `node --check` (re-extracted and re-checked after the `?landmark=` deep-link addition, not just
  before it); `landmarks.json`/`postcards.json`/`pmtiles/manifest.json` still parse (none touched by
  this session — pure presentation-layer addition, no data-file edits); all 32 generated landmark
  pages' inline JSON-LD blocks individually parse as valid JSON (scripted check via `json.loads` over
  every file, zero failures). A real headless-Chromium pass was available this session (playwright +
  `/opt/pw-browsers`) — served the repo over a local static HTTP server and drove
  `index.html?city=amsterdam&landmark=amsterdam-scheepvaarthuis`: confirmed the lightbox opens
  automatically with the correct title ("Scheepvaarthuis"), the active tab switches to "cards", the
  new footer landmark link renders with the right label, and zero console errors/page errors fired.
  Also spot-read the full rendered HTML of one generated landmark page and the hub index page by eye
  (not just automated checks) to catch anything the schema-level checks wouldn't — caught and fixed
  two real issues before considering this done: (1) the initial title/H1 logic always showed both the
  `nl` and `en` name fields even when identical (many landmarks have the same name in both languages,
  e.g. "Scheepvaarthuis — Scheepvaarthuis"), a visibly redundant title that would look low-effort to
  both readers and to Google's title-rewriting heuristics — fixed by deduplicating the name list
  before joining; (2) the initial meta-description truncation was a hard `[:300]` character slice that
  could and did cut off mid-word ("...set the template for " with a dangling incomplete word) — fixed
  with a word-boundary truncate-and-ellipsis helper. Deliberately scoped this to a presentation-layer
  addition only: no new landmark research, no new licensing claims, no changes to
  `landmarks/landmarks.json` itself — every fact on every generated page is copy-pasted verbatim from
  data already independently verified in a prior B-24 session, so this row carries none of the
  research/attribution risk those sessions were careful about. Also re-checked the standing
  GoatCounter Operating-metrics to-do (unresolved since 2026-08-13): still a login-walled dashboard
  with no public stats page — unchanged, still needs the owner's action, not re-attempted this session
  since it's identical to every prior check. This closes the entire backlog again: B-25 opened and
  closed in the same session, every other row remains `done`/`BLOCKED(user)`. Next up, worth
  considering for a future pass: (1) per-city long-form landing pages in the same static-bake pattern
  (one crawlable page per city aggregating its map history + landmarks + postcards, vs. today's single
  `<noscript>` block covering all 21 cities in one page) — a natural follow-on to B-25's approach; (2)
  the `about.html` colofon could link to Kadaster/Wikimedia's own citation/attribution pages more
  directly if the owner wants a stronger "this is done right" signal for institutional reviewers; (3)
  re-check GoatCounter once real traffic exists to actually report a pageview number against the 5M
  goal, still blocked on the owner's own login/public-dashboard setting. Blockers unchanged — see
  end-of-run report.
- **2026-09-21** — Closed B-24 completely (landmark coverage gap, open since 2026-09-07, "doing"
  since 2026-09-10): shipped the last 5 zero-coverage cities flagged "next up" in the 2026-09-17
  entry — Amersfoort (Onze Lieve Vrouwetoren), Zwolle (Sassenpoort), Deventer (Grote of
  Lebuïnuskerk), Arnhem (Sint-Eusebiuskerk), Middelburg (Stadhuis van Middelburg). Coverage is now
  21 of 21 cities — every city in the app has at least one verified architecture-walk landmark, up
  from 16/21 at the start of this session and 5/21 when the row opened. Independently verified
  every claim rather than trusting any single source: fetched Wikidata `EntityData` directly for
  all 5 candidates (Q2245047 OLV toren, Q2221010 Sassenpoort, Q1811227 Lebuïnuskerk, Q1378652
  Sint-Eusebiuskerk, Q2325982 Middelburg Town Hall) for coordinates, sitelinks and inception dates;
  independently ran the Commons `imageinfo` API on all 5 candidate images and confirmed licenses
  directly (Amersfoort Public Domain, Zwolle CC-BY-SA 2.5, Deventer CC-BY-SA 4.0, Arnhem
  CC-BY-SA 3.0, Middelburg CC-BY-SA 4.0 — no bad-license candidates); fetched full nl.wikipedia
  article text for all 5 buildings directly (not summaries) and wrote copy strictly from what the
  primary source actually says. This sandbox's shared-IP Wikimedia rate-limiting, flagged in every
  recent B-24/B-14 entry, was unusually aggressive this session — the Wikidata search API 429'd
  repeatedly even on single-word queries, and direct `upload.wikimedia.org` image fetches also
  429'd (not just the API), a new variant of the pattern; resolved throughout with backgrounded
  retry-with-backoff scripts (25–40 s between attempts) rather than treating any single 429 as
  failure or giving up on a candidate. Caught and fixed two real mistakes of my own before they
  shipped: (1) an initial thumbnail-URL scheme (`.../600px-Foo.jpg`) returned a *different* error
  ("Use thumbnail sizes listed on...") that looked identical to a rate-limit page at a glance —
  diagnosed by actually reading the HTML error body instead of assuming 429, then switched to
  fetching original full-resolution files directly, which both fixed the bug and gave better
  source images for visual inspection; (2) a typo carried the wrong diacritic into the Deventer
  English Wikipedia link (`Lebuënuskerk` instead of `Lebuïnuskerk`) — caught by actually live-
  checking all 10 wiki URLs (5 nl + 5 en) via HTTP status rather than constructing them and
  assuming correctness, which turned up exactly this one 404 among the 10, then corrected against
  the real Wikidata sitelink title before writing. Cross-checked a Wikidata P84 architect claim
  against the primary source rather than taking it on faith: Wikidata credits Sassenpoort to
  "Jacobus van Lokhorst," but the nl.wikipedia article states plainly "De architect is onbekend"
  (architect unknown) — shipped the honest "architect unknown" per the primary source, the same
  discipline applied to the Mauritshuis/De Witte Dame uncertain-credit cases in the 2026-09-14
  entry. For Middelburg, wrote the architect field as the multi-generation Keldermans building
  family (Andries I, Matthijs I, Jan III, Anthonis I, Rombout II) with each one's specific
  contribution and years, rather than crediting just "Andries I Keldermans" per Wikidata's single
  P84 value — the nl.wikipedia article's own three-phase construction history names all five family
  members by role, and picking just one would have understated (and mildly misattributed) a
  genuinely multi-generation building campaign. Found one especially strong fact worth calling out:
  Amersfoort's Onze Lieve Vrouwetoren is the literal origin point of the Rijksdriehoeksmeting (RD)
  national coordinate grid, and cross-checked this directly against this app's own `index.html`
  proj4 definition (`lat_0=52.15616..., lon_0=5.38763...`, `EPSG:28992` at line ~898) rather than
  just the Wikipedia claim — the coordinates match the tower's location almost exactly, so the
  landmark's own description now explicitly connects the RD-origin fact to the app's own
  RD→Web Mercator reprojection engine, a small but genuine bit of connective tissue between the
  content and the product's own technical story (relevant to the institutional/academic
  north-star, since this is exactly the kind of methodological detail an academic reader would
  find credible). Also drew a Cuypers throughline: Deventer's Lebuïnuskerk restoration (early 20th
  c., with Wolter te Riele) was led by Pierre Cuypers, the same architect already credited in the
  app for Amsterdam Central Station and the Maastricht Sint-Servaasbasiliek restoration — the new
  entry's copy references both existing entries by name, giving a curious reader a reason to click
  across cities. No new style-taxonomy buckets were needed this time (unlike most recent B-24
  passes) — 4 of 5 buildings honestly fit the existing `gothic` bucket (Amersfoort's late-Gothic
  tower, Zwolle's Gothic gatehouse, Deventer's Gothic hall church, Arnhem's late-Gothic church) and
  Middelburg's Keldermans-family town hall is textbook `brabantine-gothic`, the same bucket already
  used for Den Bosch and Dordrecht — reused rather than forced apart. Verified before push:
  `landmarks.json` parses (32 items, up from 27, no duplicate ids; `git diff --stat` confirmed a
  clean +111/-1 line diff, not a reformat of the existing 27 entries), `postcards.json` and
  `pmtiles/manifest.json` still parse (untouched), both inline `<script>` blocks in `index.html`
  pass `node --check` (index.html itself wasn't touched — pure landmarks-data addition, same
  pattern as every prior B-24 pass). A real headless-Chromium pass was available this session
  (playwright + the pre-installed `/opt/pw-browsers` Chromium) — rendered all 5 shipped cities
  (`?city=amersfoort/zwolle/deventer/arnhem/middelburg`) against a local static server with
  cross-origin image requests stubbed to a 1×1 PNG, confirmed `#arch-grid` shows exactly one
  correctly-titled/attributed/styled card for each with zero console errors in any pass, then went
  one step further and exercised the lightbox click-through for the Middelburg card (had to target
  `#lightbox` specifically rather than the generic `.lightbox` class, since the "about this
  platform" modal shares the same class and sits first in DOM order — an easy false-positive this
  session's first check selector fell into and caught by actually reading the returned text instead
  of trusting a truthy "found" result), confirming title, architect, style tag, address, full
  description and a working `en.wikipedia.org` deep link all populate correctly. Downloaded and
  visually inspected all 5 images at full resolution before writing copy (all clean, unobstructed,
  recognizable modern exteriors: Amersfoort's tower against open sky with clock face visible,
  Zwolle's twin-turreted gatehouse with the murder-hole between them, Deventer's full church facade
  and tower, Arnhem's tower facade with rose window, Middelburg's ornate Flamboyant Gothic
  frontage) — none are interior shots, fragments, or old prints. This closes out the entire
  backlog: every row in every priority tier is now `done` or `BLOCKED(user)`; nothing is left in
  `todo`/`doing`. Next up is opening fresh backlog rows rather than continuing an existing one —
  worth considering for the next pass: (1) refresh `docs/OUTREACH.md` and `docs/LAUNCH_COPY.md` to
  cite "all 21 cities now have architecture-walk content" as a concrete, checkable claim for
  outreach/launch copy that's still unposted/unsent per B-4/B-21; (2) individual long-form
  city/landmark pages for SEO depth (each of the 32 landmarks has enough sourced narrative now to
  support its own crawlable page, which the current single-page-app + `<noscript>` approach doesn't
  fully surface to search engines); (3) re-check the GoatCounter dashboard now that ~5 weeks have
  passed since instrumentation (2026-08-13) — still unresolved as a login-walled dashboard with no
  public stats page, per every recent entry. Blockers unchanged — see end-of-run report.
- **2026-09-17** — Continued B-24 (landmark coverage gap), same row flagged "next up" since
  2026-09-14. Delegated research on all 10 remaining zero-coverage cities (gouda, dordrecht,
  amersfoort, groningen, leeuwarden, zwolle, deventer, arnhem, maastricht, middelburg) to a
  background subagent in one pass, rather than the usual 3-city batch, since the row had enough
  candidates queued up to be worth front-loading the research; picked the 6 strongest,
  best-documented results to independently verify and ship this session (gouda, dordrecht,
  amersfoort, groningen, leeuwarden, maastricht), leaving zwolle/deventer/arnhem/middelburg's
  already-researched candidates ready for a future pass without needing fresh research budget.
  Independently re-verified every claim before writing, not taken on the agent's word: re-ran
  Wikidata `EntityData` P625 lookups directly for all 6 candidates (Q848290 Sint-Janskerk, Q2024749
  Grote Kerk Dordrecht, Q2245047 OLV toren Amersfoort, Q2255378 Der Aa-kerk, Q2018608 Oldehove,
  Q253935 Sint-Servaasbasiliek) — all 6 coordinates matched the agent's report exactly to 5+ decimal
  places; independently re-ran the Commons `imageinfo` API on all 6 images and confirmed licenses
  matched exactly (Gouda CC-BY-SA 4.0, Dordrecht CC-BY-SA 4.0, Amersfoort Public Domain, Groningen
  Public Domain, Leeuwarden CC-BY-SA 3.0, Maastricht CC-BY-SA 4.0); live-checked all 12 nl/en
  Wikipedia URLs (200 each, including confirming "Sint_Janskerk" isn't a disambiguation stub by
  pulling its actual extract); independently confirmed one specific flagged fact against the primary
  source rather than trusting either the agent's claim or dropping it — fetched the Dutch Wikipedia
  Onze Lieve Vrouwetoren article directly and confirmed word-for-word that the tower's spire is the
  literal origin point of the Rijksdriehoeksmeting national coordinate grid. Downloaded and visually
  inspected 5 of 6 images at full/near-full resolution before writing copy (all clean, unobstructed,
  recognizable exteriors — Gouda's tower/gable, Dordrecht's famous lean visibly captured, Groningen's
  Akerk tower and apse, Leeuwarden's Oldehove against open sky, Maastricht's Romanesque apse with
  both towers) — hit the same shared-IP Commons rate-limiting flagged repeatedly since 2026-08-27,
  but this time it was unusually persistent: Groningen and Leeuwarden needed one retry each and came
  through, while Amersfoort's original-resolution image stayed hard-429'd through 15+ retries over
  roughly 10 minutes of backoff, across 3 different thumbnail sizes and even the exact tracked URL
  from the imageinfo API response — a longer, more stubborn block than any prior loop's "retry once
  or twice and it clears" pattern. Rather than ship Amersfoort without the visual-inspection step
  this discipline has required every prior session, left it out of this push: its coordinates and
  license are independently verified and ready, it just needs someone to re-attempt the image
  download (very likely to succeed once the block lifts, per every prior instance of this pattern).
  Caught and fixed one real bug of my own mid-session: the Maastricht entry's `year` field
  originally read "1039–12世紀", mixing Chinese text into a field the app displays unlocalized in
  all three UI languages (`item.year` is a shared plain string, not a `{zh,en,nl}` object per the
  schema) — would have shown Chinese characters in the English/Dutch UI; caught this by actually
  running the headless-browser render pass and reading its output rather than just checking JSON
  parses, then fixed it to "1039–1200" (numeric-only, matching every other item's year format).
  Also caught and fixed a self-inflicted formatting bug before it reached git: a first attempt at
  writing the JSON used a wholesale `json.dump(..., indent=2)` re-serialization, which reformatted
  the *entire* file's existing 22 items (compact one-line `{zh,en,nl}` objects blown out to
  multi-line) alongside the 5 new ones, producing a 719-line diff for what should've been a
  ~110-line addition — caught via `git diff --stat` before committing, reverted with `git checkout
  --`, and redid it as a text-level splice (custom formatter matching the file's existing compact
  style exactly) that produced a clean, minimal diff instead. Introduced 2 new style-taxonomy
  buckets, both genuine distinct regional styles not already covered: `brick-gothic` (Baksteengotiek)
  for Groningen's Der Aa-kerk — the Northern Netherlands/Hanseatic brick-Gothic tradition, distinct
  from the existing `gothic` bucket (Delft/Leiden/Nijmegen's stone-detailed Gothic) — and
  `romanesque` for Maastricht's Sint-Servaasbasiliek, the first Romanesque-era building in the app's
  taxonomy (everything else so far is Gothic-or-later); reused the existing `gothic` and
  `brabantine-gothic` buckets for Gouda/Amersfoort/Leeuwarden and Dordrecht respectively, where the
  style genuinely matches what's already there — safe per the standing finding (re-confirmed by grep
  this session) that `style` ids are pure JSON data with no hardcoded legend to extend. Verified
  before push: `landmarks.json` parses (27 items, up from 22, no duplicate ids), `postcards.json`
  and `pmtiles/manifest.json` still parse (untouched), both inline `<script>` blocks in `index.html`
  pass `node --check` (index.html itself wasn't touched — pure landmarks-data addition, same pattern
  as recent B-24 passes). A real headless-Chromium pass was available this session (playwright +
  the pre-installed `/opt/pw-browsers` Chromium) — rendered all 5 shipped cities
  (`?city=gouda/dordrecht/groningen/leeuwarden/maastricht`) with cross-origin requests stubbed to a
  1×1 PNG, confirmed the `#arch-grid` shows exactly one correctly-titled/attributed/styled card for
  each, then went one step further and exercised the lightbox click-through for the Maastricht card
  (had to first dismiss a "daily card" modal intercepting clicks and switch to the Cards tab, neither
  of which is landmarks-specific — just how the app's UI is structured), confirming title and a
  working Wikipedia deep-link populate correctly — zero app-specific console errors in any pass (the
  only console noise was the test harness's own request-stubbing misserving the GoatCounter script,
  the same artifact flagged in every recent entry). Also re-checked the standing GoatCounter
  Operating-metrics to-do: still a login wall with no public dashboard configured (`HTTP 200` to
  `/user/new`), unchanged since 2026-09-07 — still needs the owner to either log in and check real
  numbers or enable GoatCounter's public-dashboard setting. Next up: retry Amersfoort's image
  download (candidate fully verified otherwise, just needs the Commons rate-limit to clear), then
  the 4 still-untouched candidates from this session's research batch — Zwolle (Sassenpoort or
  Peperbus), Deventer (Lebuïnuskerk or the Waag), Arnhem (Sint-Eusebiuskerk or Duivelshuis),
  Middelburg (Stadhuis or the Abdij) — all already researched with coordinates/licenses/facts ready,
  just need the same independent-verification pass this session gave its 6. That would close B-24
  entirely (21 of 21 cities covered). Blockers unchanged — see end-of-run report.
- **2026-09-14** — Continued B-24 (landmark coverage gap): closed the "denhaag worth prioritizing
  next" gap flagged in the 2026-09-10 entry, plus finished both of this row's original Eindhoven
  candidates. Delegated initial research to a background subagent for three cities (denhaag,
  nijmegen, eindhoven) — same pattern as recent B-14/B-24 entries — then independently re-verified
  every claim before writing, not taken on the agent's word: re-ran Wikidata `EntityData` lookups
  for all 5 candidate buildings (Q834448 Vredespaleis, Q221092 Mauritshuis, Q1146466 St. Stevenskerk,
  Q2039118 De Witte Dame, Q106106048 Van Abbemuseum) — all 5 coordinates matched the agent's report
  exactly; independently re-ran the Commons `imageinfo` API on all 5 images and confirmed licenses
  matched exactly (Vredespaleis CC-BY 4.0, Mauritshuis CC-BY 2.0, St. Stevenskerk CC0, De Witte Dame
  CC0, Van Abbemuseum CC-BY-SA 4.0 — no bad-license candidates, unusually clean batch); live-checked
  all 9 nl/en Wikipedia URLs (200 each, including confirming De Witte Dame genuinely has no English
  article rather than trusting the agent's claim); downloaded and visually inspected all 5 images at
  full/near-full resolution before writing copy — all clean, unobstructed, recognizable modern
  exteriors (one image, St. Stevenskerk, needed a retry after Wikimedia's shared-IP rate limiter
  returned an HTML error page instead of the JPEG on the first attempt — the same 429/rate-limit
  pattern flagged repeatedly since 2026-08-27, correctly treated as retry-with-backoff rather than
  "broken file"). Cross-checked the agent's own flagged uncertainties against primary sources rather
  than either asserting or silently dropping them: fetched the full nl.wikipedia St. Stevenskerk
  article text directly and confirmed, word-for-word, the WWII bombing narrative (22 Feb 1944 USAAF
  raid, tower spire collapse onto the west aisle and Stikke Hezelstraat houses, 5 air-defense
  watchmen killed, Mari Andriessen's "de Engel" memorial) and the 1272/1273 Albertus Magnus
  consecration story; fetched the full en.wikipedia Peace Palace article and confirmed the Carnegie
  funding chain, the 1905 216-entry competition won by Cordonnier, and van der Steur's budget-driven
  tower cuts, all matching the agent's report precisely. For the two flagged uncertainties that
  *didn't* fully resolve — Pieter Post's disputed co-architect credit on the Mauritshuis (English
  Wikipedia asserts it, Wikidata's P84 doesn't) and Louis Kalff's unconfirmed architect credit on De
  Witte Dame (Wikidata-only, not in the nl.wikipedia article text) — wrote the copy to reflect that
  uncertainty honestly (Post mentioned as an English-language-sourced claim, not asserted as fact;
  Kalff dropped entirely from the shipped entry) rather than picking a side or silently omitting the
  nuance. Corrected one framing error inherited from the agent's brief: De Witte Dame was a Philips
  radio-tube (vacuum valve) factory from the outset, not the literal lightbulb factory (a separate,
  nearby building in the same Emmasingel complex) — fixed in the shipped description. Deliberately
  did not add Nijmegen's Waalbrug despite it being this row's original suggestion: the agent's own
  research confirmed it has a real named designer (Gerrit van Heukelom) but is still infrastructure,
  not a building, the same "not really an architecture-walk landmark" judgment call flagged for
  Utrecht's dropped "Werkbond" target in B-13 — St. Stevenskerk was the stronger, on-pattern
  Nijmegen candidate and is what shipped instead. Introduced 3 new style-taxonomy buckets (safe per
  the established finding, re-confirmed by grep this session, that `style` ids are pure JSON data
  with no hardcoded legend to extend): `neo-renaissance` reused for Vredespaleis (a second entry
  alongside 's-Hertogenbosch's earlier Witte Huis-style bucket, with its own clean label), plus two
  genuinely new ones — `dutch-classicism` for the 17th-century Mauritshuis (distinct from the
  already-used `dutch-renaissance` bucket, which covers the earlier, more ornate style) and
  `delft-school` for the Van Abbemuseum's 1936 traditionalist Kropholler wing. Verified before push:
  `landmarks.json` parses (22 items, up from 17 — caught and fixed two unescaped `"` characters
  inside English description text, `"de Engel"` and `"Eerste gloeilampenfabriek"`, that broke the
  first parse attempt), `postcards.json` and `pmtiles/manifest.json` still parse (untouched), both
  inline `<script>` blocks in `index.html` pass `node --check` (index.html itself wasn't touched —
  pure landmarks-data addition, same as the 2026-09-10 pass). A real headless-Chromium pass was
  available this session (playwright + the pre-installed `/opt/pw-browsers` Chromium) — used it more
  thoroughly than the 2026-09-10 baseline: rendered all 3 new cities (`?city=denhaag/nijmegen/
  eindhoven`) with cross-origin requests stubbed to a 1×1 PNG, confirmed the `#arch-grid` shows the
  correct card count/titles/architects/style-tags for each (denhaag: 2, nijmegen: 1, eindhoven: 2),
  then went one step further and exercised the lightbox click-through for the Nijmegen card,
  confirming title/artist/style/description/credit/Wikipedia-link all populate correctly with the
  right resolved URL — zero app-specific console errors in any pass (the only console noise was the
  test harness's own request-stubbing misserving the GoatCounter script, same artifact flagged
  2026-09-10). Also re-checked the standing GoatCounter Operating-metrics to-do: still a login wall
  with no public dashboard configured (`HTTP 303` → `/user/new`), unchanged since 2026-09-07 — still
  needs the owner to either log in and check real numbers or enable GoatCounter's public-dashboard
  setting. Next up: B-24's remaining 10 zero-coverage cities (gouda, dordrecht, amersfoort,
  groningen, leeuwarden, zwolle, deventer, arnhem, maastricht, middelburg) — none yet researched for
  landmarks specifically (as opposed to postcards, which B-14 already covered for all of them);
  worth a fresh research pass with the same discipline used this session rather than forcing weak
  matches. Blockers unchanged — see end-of-run report.
- **2026-09-10** — Started B-24 (landmark coverage gap, opened 2026-09-07 but not yet worked).
  Picked the 3 of its 5 named starting candidates with the strongest, most famous, best-documented
  buildings — Delft's Nieuwe Kerk, 's-Hertogenbosch's Sint-Janskathedraal, and Leiden's
  Pieterskerk — rather than trying all 5 in one pass; nijmegen (Waalbrug) and eindhoven
  (Van Abbemuseum/Philips heritage) are more speculative fits for the app's existing "architecture
  walk" framing (civic/religious/housing landmarks, not infrastructure or corporate heritage) and
  were deliberately left for a future pass with more research budget rather than rushed in weak.
  Delegated the initial research to a background subagent (same pattern B-14's 2026-09-07 entry
  used) to keep this session's own context free for independent verification, then re-verified
  every claim before writing: confirmed all 3 coordinates via direct Wikidata `EntityData` lookups
  (Q678611, Q2050553, Q1537972) — all matched the agent's report exactly; confirmed all 6
  Wikipedia URLs (nl+en for each building) resolve 200; independently re-ran the Commons
  `imageinfo` API on all 3 images (hit the same `upload.wikimedia.org`/API 429 rate-limiting this
  sandbox's shared IP has flagged repeatedly since 2026-08-27 — resolved with a backgrounded
  retry-with-backoff script rather than treating the first 429 as failure) and confirmed licenses
  independently: Delft CC-BY-SA 4.0 (W. Bulach), 's-Hertogenbosch CC-BY 4.0 (Acediscovery), Leiden
  CC-BY-SA 3.0 (Jan van Galen/RCE) — all matching the agent's report; then downloaded and visually
  inspected all 3 images directly rather than trusting filenames/metadata, confirming each is a
  genuine, clean, recognizable modern exterior photo (Delft: straight-on tower/facade; 's-Hertogenbosch:
  dramatic transept-and-tower view; Leiden: full west-facade shot) — none are interior shots,
  fragments, or old prints, the failure mode the agent's own report flagged it had already screened
  a rejected 's-Hertogenbosch candidate for. Added a new `gothic` style bucket (Delft's Nieuwe
  Kerk, Leiden's Pieterskerk) and a more specific `brabantine-gothic` bucket ('s-Hertogenbosch's
  Sint-Jan, genuinely a distinct regional style, not just "generic Gothic") — safe to introduce
  since the style taxonomy is pure JSON data with no hardcoded legend to extend (confirmed via
  grep, same finding as the 2026-09-03 entry). Wrote honest zh/en/nl copy strictly from the
  verified facts (construction dates, master builders across multi-century building campaigns,
  the Delft church's role as the Orange-Nassau royal crypt since William the Silent's 1584
  assassination, the Leiden church's Pilgrim Fathers/John Robinson connection and other notable
  burials, the 's-Hertogenbosch restoration history including its well-known modern angel-with-
  mobile-phone statue) rather than the agent's own prose. Verified before push: `landmarks.json`
  parses (17 items, up from 14, 8 cities up from 5 — also caught and logged in the backlog row
  that the row's own "5 covered cities" list had a latent error, denhaag not haarlem, unrelated to
  this session's new work but worth fixing while touching the row), `postcards.json` and
  `pmtiles/manifest.json` still parse (untouched), both inline `<script>` blocks in `index.html`
  pass `node --check` (index.html itself wasn't touched — this was pure landmarks-data addition).
  Unlike recent prior entries, a real headless-Chromium pass **was** available this session
  (`playwright` + a pre-installed Chromium at `/opt/pw-browsers`, globally on `npm -g`) — ran it
  against a local static server for all 3 new cities (`?city=delft/denbosch/leiden`), with all
  cross-origin requests stubbed to a 1×1 PNG to route around this sandbox's outbound-network
  flakiness to tile/analytics hosts: confirmed each city's Cards-tab architecture grid renders
  exactly one card with the correct title/architect/year, and that opening the lightbox shows the
  correct style label, description text, and a working Wikipedia deep-link — zero app-specific
  console errors (the only console noise was from the request-stubbing itself misserving the
  GoatCounter analytics script, an artifact of the test harness, not the app). This closes the gap
  the 2026-08-31/09-03 entries flagged (no browser available then) — worth keeping this heavier
  verification bar now that the tooling exists. Next up: B-24 remaining candidates — nijmegen and
  eindhoven (the row's own suggestions, needs a "does this fit the architecture-walk framing"
  judgment call first) plus completely uncovered cities with no candidate yet researched at all
  (groningen, leeuwarden, zwolle, deventer, arnhem, maastricht, middelburg, gouda, dordrecht,
  amersfoort, denhaag — notably denhaag itself, a capital-region Randstad city with obvious
  candidates like the Vredespaleis or Mauritshuis, is a surprising gap worth prioritizing next).
  Blockers unchanged — see end-of-run report.
- **2026-09-07** — Closed both P1 rows that had been "doing" since 2026-08-17/09-03 (B-13,
  B-14), plus opened one new backlog row after an audit. B-13: dropped the unresolvable Utrecht
  "Werkbond" target after a third research pass (this session's own web search, not just re-reading
  prior loop notes) confirmed no Utrecht building is actually named/known as "Werkbond" — the only
  real match, the Nederlandsche Werkbond (est. 1924), was a design-reform association, not a
  building. Rotterdam and Hilversum targets in the same row were already done, so the row closes
  as `done` rather than staying open on an unresolvable third of it; re-openable as a fresh row if
  the owner ever names the actual building. B-14: delegated fresh research (via a background
  subagent, to keep this session's own context free for verification rather than search) on the
  4 remaining zero-coverage cities — groningen, leeuwarden, arnhem, maastricht — each of which had
  already absorbed 2+ prior research passes with no hit (except arnhem, genuinely untouched until
  now). The agent came back with 4 real candidates; every one was independently re-verified in this
  session before writing to `postcards.json`, not taken on the agent's word — and re-verification
  caught one real error the agent's own report got wrong: it credited Jozef Israëls' Groningen
  postcard to "Mesdag Collection, The Hague" and described it as a 125×200cm oil, but the actual
  Commons file for that image (used for the img/sourceUrl) is a different, smaller Rijksmuseum
  watercolor study (33×49.5cm, brush on paper, accession SK-A-2613) — the credit/technique in the
  shipped entry describes what the cited image actually is, not what the agent assumed it was.
  Also cross-checked the Leeuwarden self-portrait's "on loan to Fries Museum since 1948" claim
  against the Rijksmuseum's own object page directly (a Commons metadata field made it look like
  that loan had an end date around 2005, which the primary source didn't confirm) before writing
  it as current. Final 4 shipped, all verified PD/CC0 via the Commons `imageinfo` API and cross-
  checked against Wikipedia/Rijksmuseum for the underlying facts: Jan van Goyen's *Gezicht op
  Arnhem* (1643, Museum Arnhem/NK-collectie — one of ~20 documented Van Goyen views of Arnhem, the
  same prolific-town-portraitist pattern as his existing Nijmegen entry); Wybrand de Geest's 1629
  self-portrait (Leeuwarden-born-and-died "Frisian Apelles," on loan from the Rijksmuseum to the
  Fries Museum in his own city since 1948, with a documented 1634 studio visit from Rembrandt via
  his marriage to a niece of Saskia van Uylenburgh); Jozef Israëls' *Alleen op de wereld* watercolor
  study (Groningen-born Hague School founder, Rijksmuseum, described honestly as the study it is);
  and an anonymous 1676 print of the 1673 Siege of Maastricht (Rijksmuseum, CC0, notable as the
  siege where the real d'Artagnan — the historical basis for Dumas's Three Musketeers — died, and
  where Vauban first used the parallel-trench siege method that became the European standard).
  This closes B-14 completely: all 20 originally-in-scope cities now have ≥1 verified postcard
  (93 items total, up from 89). B-24 (new): while auditing postcard city-coverage the same way
  B-14's own log entries have for months, ran the identical audit against `landmarks.json` and
  found a much bigger, previously undocumented gap — only 5 of 21 cities have any landmark at all
  (amsterdam, rotterdam, denhaag, utrecht, hilversum); 16 cities have zero architecture-walk
  content. Opened this as a new P1 row with 5 concrete starting candidates (Delft, Den Bosch,
  Nijmegen, Eindhoven, Leiden) rather than starting the work this session — B-13/B-14 were already
  a full session's worth of finish-what's-open work, and starting a third, larger item risked
  under-delivering on all three instead of fully closing the two that were already `doing`. Also
  checked https://yunching.goatcounter.com per the standing Operating-metrics to-do: it's a login
  wall with no public stats page configured, so still no real pageview number to report — this
  needs either the owner logging in themselves or enabling GoatCounter's public-dashboard setting;
  noting it explicitly rather than repeating the same unresolved to-do silently every loop.
  Verified before push: all JSON files parse (postcards now 93 items, landmarks unchanged at 14),
  both inline `<script>` blocks pass `node --check`. Headless-browser verification wasn't available
  this session (no Playwright/browser install in this sandbox), so instead traced the actual render
  path in `index.html` (`loadPostcards()` → `CARDS_BY_CITY` keyed purely by each item's `city`
  field, no hardcoded per-city whitelist) to confirm the 4 new entries will render on their city's
  Cards tab without needing a live-browser pass — flagging this as a lighter verification bar than
  prior loops' headless-Chromium passes, so worth a real browser check next time the tooling is
  available. Next up: B-24 (new, landmark coverage — start with Delft or Den Bosch, both have an
  obvious, well-documented candidate). Blockers unchanged — see end-of-run report.
- **2026-09-03** — Shipped B-13 (fully unblocks the Hilversum half of the row) and made further
  progress on B-14, both flagged "next up" repeatedly in prior entries. B-13: the row had been
  stuck since 2026-08-17 because Hilversum wasn't in the app's `CITIES` list or PMTiles set, so
  its two requested landmarks (Zonnestraal, Dudok Raadhuis) had nowhere to attach — this pass
  added Hilversum as a full new city rather than treating that as out of scope. Set up a fresh
  `.venv-pmtiles` (pyproj/pillow/pmtiles/requests) and confirmed the Topotijdreis 1900 ArcGIS
  service actually covers Hilversum (a probe render at z15 came back non-empty) before committing
  to the bake. Picked a bounding box (center 52.215, 5.1618, half-lat 0.018, half-lng 0.028 — the
  same half-extents every other single-era city uses) deliberately sized to include both landmark
  coordinates rather than just the old town center: Zonnestraal sits ~3 km south of the Raadhuis,
  outside a naively-centered box. Baked `hilversum-1900.pmtiles` at z12–17: 677/677 planned tiles
  rendered non-empty (no source-coverage gaps), and a direct `pmtiles.reader` read decoded real
  WEBP tiles at both z12 and z15 — the same sandbox-independent check used for B-11/B-12. `pmtiles/`
  grew from 85 MB to 91 MB, still well under the 300 MB ceiling. Added the `CITIES` entry (region
  `randstad`, alongside Amsterdam/Utrecht/Amersfoort which it sits closest to), a noscript SEO
  paragraph, and a `sitemap.xml` row — then swept `docs/LAUNCH_COPY.md` and `docs/SUBMISSIONS.md`
  for every "20 steden / 20 cities" count and enumerated city list, bumping them to 21 so the
  ready-to-paste launch copy (still unposted per B-4) doesn't undercount the app the day it's
  used. For the landmarks themselves: researched both properly rather than reusing whatever image
  ranked first. Dudok Raadhuis — rejected an interior shot (chairs/windows, not identifiable as
  the building) in favor of "Raadhuis Hilversum2022.jpg", a clean unobstructed facade view; wrote
  copy from Wikipedia's account of Dudok's 1915 appointment as Hilversum's Director of Public
  Works, the 1923 land purchase, the 1924 first sketches, and the Frank Lloyd Wright Prairie-style
  influence noted in both English and Dutch sources. Zonnestraal — used the Dutch Wikipedia
  article (richer than the English one, which is just a disambiguation stub) for precise facts:
  the Hoofdgebouw opened 12 June 1928, architects Jan Duiker/Bernard Bijvoet/Jan Gerko Wiebenga,
  originally built to treat diamond-cutters with tuberculosis, and an official UNESCO World
  Heritage List candidacy from 2010–2018 that was ultimately withdrawn (correcting an initial
  assumption, drawn from the English article's vaguer "1995 nomination" framing, that would have
  understated how recent and formal that candidacy was) — coordinates for the same entry came
  from Wikidata (Q2743329) since neither Wikipedia infobox carries geo-coordinates for it. Both
  images verified CC-BY-SA 4.0 (not PD, but explicitly permitted for landmark photography by this
  file's own `_schema` comment and consistent with 8 of the 12 pre-existing landmark entries) via
  the Commons `imageinfo` API before writing copy; both landmarks tagged `new-functionalism`,
  the same style bucket as Van Nelle/Kiefhoek/Sonneveld, since the style taxonomy is pure JSON
  data with no hardcoded legend list to extend. B-14: found and verified two more solid,
  well-documented connections using the same discipline as the 2026-08-27/08-31 entries (real
  facts, not forced guesses) — Salomon van Ruysdael's "Riviergezicht bij Deventer" (1645,
  Rijksmuseum SK-A-3259), a genuine "painting of the city" in the same vein as the existing Van
  Goyen/Nijmegen entry, showing Deventer's church spires across the IJssel; and Cornelis Ketel's
  "Queen Elizabeth's Porter" (1580, Royal Collection, RCIN 406799), a birthplace connection —
  Ketel was born in Gouda in 1548 and later pioneered the Dutch civic-guard group portrait, the
  same genre as Rembrandt's Night Watch already in the app for Amsterdam, a detail worth surfacing
  since it lets the two postcards talk to each other across cities. Deliberately kept the Ketel
  copy to facts confirmed via Wikipedia/Commons (birthplace, London period 1573–1581, the
  inscription visible on the canvas itself) rather than speculating about the sitter's identity,
  since the Royal Collection's own curatorial page returned a 403 and couldn't be used to verify
  claims about who the "giant porter" actually was. Both images verified Public Domain via the
  Commons `imageinfo` API; downloaded and visually inspected both paintings before writing copy
  (repeated 429s from `upload.wikimedia.org` mid-session — the same shared-IP proxy rate-limiting
  flagged in the 2026-08-27 entry — resolved with the same fix: retry with backoff, not "file is
  broken"). 4 cities remain zero-coverage for postcards (groningen, leeuwarden, arnhem,
  maastricht); groningen and maastricht already absorbed two research passes each with no solid
  hit, and leeuwarden's obvious candidate (M.C. Escher) is out on copyright (died 1972) — arnhem
  is the one still genuinely unexplored. Verified before push: both inline `<script>` blocks pass
  `node --check`, all JSON files parse (landmarks now 14 items, postcards now 91, pmtiles manifest
  now 16 archives). Headless-Chromium passes against the real app (cross-origin tile requests
  stubbed to an instant 1×1 PNG, per the established sandbox workaround) confirmed: `?city=
  hilversum` resolves to a "Hilversum" city-current label with correct coordinates, the city
  picker lists it, both new landmarks render on the Hilversum architecture-walk grid with correct
  names/years/style, and both new postcards render on their city's Cards tab with the artist name
  visible — zero app-specific console errors in any pass. Next up: B-14's remaining Arnhem gap
  (fresh research angle, not yet attempted), B-13's Utrecht "Werkbond" still needs owner
  clarification or should be dropped. Blockers unchanged — see end-of-run report.
- **2026-08-31** — Shipped B-12 and B-17, both flagged "next up" for two loops running (P1
  product depth + the time-travel-story completeness item). B-12: baked `amsterdam-1815` and
  `amsterdam-2021` into `pmtiles/` — Amsterdam now has the full six-era ladder (1815, 1850,
  1900, 1925, 1975, 2021), matching the app's own advertised "1815–2021" time-slider range for
  its flagship city. Used the exact same bbox/zoom params as the four existing Amsterdam
  archives (lat 52.3731, lng 4.8922, half-lat 0.018, half-lng 0.028, z12–17) with
  `tools/bake_pmtiles.py`, after confirming via the ArcGIS `?f=json` service-metadata endpoint
  that `Historische_tijdreis_1815` and `_2021` are real, documented services in the same
  "1815–heden" tiled-service collection Kadaster describes (an earlier plain tile-URL probe
  had returned 404, but that traced to a badly-guessed row/col for the RD tiling scheme, not a
  missing service — the *known-good* 1900 service 404'd identically at those same made-up
  coordinates, which is what exposed the mistake). Both bakes rendered every single planned
  tile non-empty (675/675 each — no source-coverage gaps), and a direct `pmtiles.reader` read
  (the most sandbox-independent check, per the 2026-08-27 entry's rationale) decoded real,
  non-blank WEBP tiles for both archives at z12 and z15. No `index.html` changes were needed —
  same as B-11, the app discovers archives purely from `pmtiles/manifest.json`
  (`pmtilesFor()`/`pmtilesCityMap()` are fully data-driven), so this was pure asset addition.
  `pmtiles/` grew from 75 MB to 85 MB, still comfortably under the 300 MB ceiling. B-17: added
  walk photos, the natural follow-up to B-18's stamp wall flagged in the last two entries.
  During an active recording, a new "📷 Foto/Photo/拍照" button (native `<input type=file
  capture=environment>` — the simplest reliable camera-access pattern for a single-file PWA,
  avoiding a hand-rolled getUserMedia/live-preview UI) downscales the shot to max 1280px/JPEG
  q0.82 on a canvas and stores it in a new IndexedDB database (`nlOldMapsPhotos`, not
  localStorage — photo blobs are too large for that), keyed to the in-progress trace's id, with
  a live thumbnail strip under the recording stats. Past walks show a "📷 N" badge in the trace
  list (only when photos exist, via an async `photosForTrace()` pass after each render) that
  opens a small photo-grid viewer (reusing the app's existing `.lightbox` CSS pattern) with
  per-photo delete; deleting a whole walk (`deleteTrace`) now also purges its photos so nothing
  orphans in IndexedDB. `buildWalkCard()` — the 1080×1920 share-card canvas — now draws up to 4
  evenly-sampled photos as a square-cropped strip; this reused roughly 300px of canvas space
  that was already blank below the existing footer text (the card's fixed 1920px height had
  headroom the whole time), so no existing layout had to be reflowed, and a walk with zero
  photos renders byte-identical to before. Verified in headless Chromium against the real app
  on a local static server, in three passes, each checking a different layer: (1) DOM presence
  of the new photo button/input/viewer elements, plus confirmed the manifest now lists all six
  `amsterdam-*` services (1815/1850/1900/1925/1975/2021); (2) the read/UI path — seeded a
  synthetic trace into `localStorage` and a matching photo blob directly into IndexedDB (the
  same "inject real storage state, then assert on render" technique the B-18 entry used for the
  stamp wall), reloaded, and confirmed the "📷 1" badge appears, the viewer opens showing that
  photo, and clicking delete removes it from both the viewer DOM and (implicitly) IndexedDB;
  (3) the write/render path — triggered the actual share button with cross-origin tile requests
  stubbed to an instant 1×1 PNG (routing around this *sandbox's* known flaky outbound proxy to
  ArcGIS/PDOK, the same workaround the 2026-08-20 entry used for B-10's video export — confirmed
  separately not a real-network issue) and confirmed `buildWalkCard()`'s full async chain,
  including the new photo-strip drawing code, completed with zero page errors and produced a
  real ~90 KB JPEG blob. Camera capture itself (the actual device permission prompt and photo
  picker) can't be exercised headlessly — flagging this as a manual-test item for the owner,
  same caveat the 2026-08-27 entry raised for B-17 up front. Verified before push: both inline
  `<script>` blocks pass `node --check`, all JSON files in the repo parse (postcards/landmarks/
  manifest untouched by this pass — B-17 is pure `index.html`, B-12 is pure `pmtiles/`+manifest).
  Next up: B-14's remaining 6 zero-coverage cities (groningen, leeuwarden, deventer, arnhem,
  maastricht, gouda) — two prior loops already spent real research budget here without a solid
  hit, so this needs either fresh research angles or the owner's own knowledge of a city↔artist
  tie; B-13's Utrecht "Werkbond" still needs the owner to confirm which building was meant, or
  it should be dropped from the backlog row. Blockers unchanged — see end-of-run report.
- **2026-08-27** — Shipped B-11 (fully closes the row) and made further progress on B-14, both
  flagged "next up" for two loops running. B-11: set up a fresh `.venv-pmtiles` (pyproj/pillow/
  pmtiles/requests) and baked all 6 remaining Randstad cities — leiden, delft, haarlem, gouda,
  dordrecht, amersfoort — at 1900/z12–17/webp-q82, matching the exact parameters (half-lat
  0.018, half-lng 0.028) already used for amsterdam/rotterdam/denhaag/utrecht so archive
  coverage lines up with each city's default view. Every single planned tile in every archive
  rendered non-empty (no gaps in source coverage): leiden 672/672, delft 650/650, haarlem
  673/673, gouda 672/672, dordrecht 633/633, amersfoort 683/683. `pmtiles/manifest.json` now
  lists 13 archives; total `pmtiles/` size grew from 42 MB to 75 MB, comfortably under the
  ~300 MB ceiling. Verified two ways: (1) a headless-Chromium pass against the real app on a
  local static server confirmed the manifest loads (13 archives), the new files are reachable,
  and at least one tile request for Leiden/1900 hit the local `.pmtiles` archive successfully
  with no errors specific to it (further attempts to force more tile churn via pan/zoom/year-
  scrub hit this *sandbox's* known browser-cache/timing quirks rather than any app bug — same
  category of sandbox-only flakiness flagged in the 2026-08-20 and 2026-08-24 entries); (2) a
  direct Python read of each new archive via `pmtiles.reader` decoded a real, non-blank WEBP
  tile both at the archive's center zoom (z12) and at the app's default city zoom (z15) for all
  6 files — the strongest and most sandbox-independent confirmation that the bakes are correct.
  B-14: continued the "8 zero-coverage cities" gap flagged 2026-08-20/08-24, this time with
  actual research budget instead of guessing. Found and verified two solid, well-documented
  connections rather than forcing weak ones: Jan van Goyen's *View of Nijmegen* (c. 1649,
  Gemäldegalerie Berlin) — a direct depiction of the city itself (Nijmegen, the Netherlands'
  oldest city, seen across the Waal with the Valkhof castle), the same "painting *of* the city"
  pattern as Delft/Vermeer rather than a birthplace tie; and Balthasar van der Ast's *Fruit
  Still Life with Shells and Tulip* (c. 1620, Mauritshuis) — van der Ast was born in Middelburg,
  a VOC chamber city and the literal port of entry for the exotic shells/tulips/fruit that
  define his still lifes, a genuinely documented city↔artist connection (not the "guessed and
  got it wrong" risk flagged for Utrecht's "Werkbond" in B-13). Both verified Public Domain via
  the Wikimedia Commons `imageinfo` API (`Copyrighted: False`, `LicenseShortName: Public
  domain`) before writing copy; both artists died in the 1650s, well past any copyright term.
  Hit persistent `429`s from `upload.wikimedia.org` on first attempts to fetch the Van der Ast
  thumbnail (not a licensing issue — a transient rate-limit on that specific image's CDN shard
  via this sandbox's shared-IP proxy) — confirmed by retrying with backoff until it returned
  200, and cross-checking that other thumbnails resolved fine throughout, so this was correctly
  treated as "retry", not "file is broken" or "give up". Wrote full zh/en/nl narrative `desc`
  blocks for both (matching the Mondriaan/Amersfoort entry's house style: connect the artist to
  the city with real, specific facts, not generic Wikipedia summary). Left 6 cities alone
  (groningen, leeuwarden, deventer, arnhem, maastricht, gouda) — spent real search budget on
  Groningen (Cornelis Springer did paint Groningen townscapes but no specific, well-documented
  Commons-verified file surfaced) and Maastricht (no Golden-Age-caliber painting of the city
  found) rather than forcing a weak match; Leeuwarden's most famous native artist is M.C.
  Escher, whose work is firmly still in copyright (died 1972) and explicitly out of scope.
  Verified before push: all 4 JSON files in the repo parse (postcards now 87 items, up from 85;
  pmtiles manifest now 13 archives), both inline `<script>` blocks pass `node --check` (index.html
  itself wasn't touched this pass — B-11 is pure asset addition, B-14 is pure JSON addition), and
  a headless-Chromium pass confirmed both new postcards render on their city's Cards tab with the
  artist name visible and zero console errors. Next up: B-14 remaining 6 cities (worth another
  research pass, ideally with the owner's own knowledge of any city↔artist ties this loop
  missed), B-17 walk photos (natural follow-up to B-18's stamp wall, but camera+IndexedDB is
  hard to verify headlessly — worth flagging to the owner as a manual-test item once shipped),
  B-12 Amsterdam era ladder (1815/2021). Blockers unchanged — see end-of-run report.
- **2026-08-24** — Shipped B-18 (retention loop) and B-22 (institutional-track content), one
  P1 product feature and one P2 academic-track deliverable. B-18: added a "city stamps" wall
  to the walk pane (More tab, right below the existing walk-recording list) — a 20-cell grid,
  one seal per NL city, that fills in (vermilion ink-stamp styling matching the app's existing
  aesthetic) the first time the walker finishes a recorded walk of ≥200 m in that city (a small
  floor to keep a stray GPS blip from earning a stamp). Reuses the existing `savedTraces`
  localStorage data — no new storage, no new permissions, purely a derived view — computed as
  `earnedCityIds()` from trace distance+cityId and re-rendered on every trace mutation (stop
  recording, delete) and on language switch. Tapping any stamp (earned or not) jumps the map to
  that city via the existing `selectCity()`, nudging exploration toward the 12 not-yet-walked
  cities. Trilingual labels added to all three `I18N` blocks. Verified in headless Chromium
  against the live app on a local static server: grid renders all 20 cities, progress counter
  reads "0 / 20 stamped" on a fresh profile, injecting a synthetic 500 m Delft trace into
  `localStorage` and reloading correctly flips exactly the Delft cell to `.earned` and updates
  the counter to "1 / 20" — confirms the earn logic, not just the render. No new console errors
  (the only console noise was pre-existing `ERR_CONNECTION_RESET` on tile fetches, the same
  sandbox-only outbound-proxy flakiness to PDOK/ArcGIS noted in the 2026-08-20 entry, unrelated
  to this change and confirmed separately not to affect the real network). B-22: researched the
  three named submission targets live rather than drafting blind — found DH Benelux's own site
  serving stale (2023) cached content and no 2027 CFP announced yet; FOSS4G-NL's 2026 edition
  (8–9 July, Groningen) already happened and its CFP is closed, no 2027 posted; both of
  Stimuleringsfonds Creatieve Industrie's 2026 "Digitale cultuur" rounds (Feb, Aug) are also
  already closed. So none of the three drafts in the new `docs/SUBMISSIONS.md` can be submitted
  today — the deliverable is ready-to-fire copy for the next cycle of each, so writing happens
  ahead of deadline pressure instead of during it: a DH Benelux short-paper/demo abstract on the
  RD→Web Mercator client-side reprojection + PMTiles offline-distribution pattern (the two
  technical contributions likely to interest a DH/geohumanities audience), a Dutch-language
  FOSS4G-NL talk proposal aimed at OSGeo.nl practitioners, and a Stimuleringsfonds phase-I grant
  pitch. Flagged one real blocker found during the research, not invented: the Stimuleringsfonds
  route requires Dutch KVK (Chamber of Commerce) registration for phase-I materials, which the
  fund's own page doesn't clarify for a non-resident applicant — recommended the owner either
  confirm eligibility directly with the fund or route the application through a Dutch academic
  partner (dovetails with the existing B-21 outreach targets) before investing time in a full
  phase-II plan. Verified before push: both inline `<script>` blocks pass `node --check`, all
  JSON files in the repo parse. Next up: B-11 bake remaining Randstad PMTiles (pmtiles/ still
  only 42 MB, plenty of headroom under 300 MB; outbound connectivity to the ArcGIS tile source
  was spot-checked working this session, so this is a good next target), B-14 continue on the
  8 zero-postcard-coverage cities flagged 2026-08-20, B-17 walk photos (natural follow-up to
  B-18's stamp wall — same "make a completed walk feel rewarding" thread). Blockers unchanged —
  see end-of-run report.
- **2026-08-20** — Shipped B-10 (highest-shareability item, flagged "next up" for three
  loops running) and made progress on B-14. B-10: added a "Toen/nu-video" / "Then/now
  video" button next to the existing compare toggle. It composites the current map
  viewport twice into 1080×1080 canvases (base-only "now", base+historical "then") using
  the same tile pipeline as the walk-share card (`offlineTileSrc` + `renderHistTileCanvas`,
  PMTiles-first), then animates a vermilion wipe divider between them (two ease-in-out
  sweep cycles, ~6s) on an output canvas recorded via `canvas.captureStream` +
  `MediaRecorder` — encoded straight to WebM (VP9/VP8, feature-detected) or MP4 on Safari,
  no external GIF/video-encoding library needed. Shares via the Web Share API when
  available, otherwise downloads. Verified two ways: (1) headless Chromium against the
  real app — confirmed the button, mime-type detection, and `captureStream` support all
  present, and the export correctly reaches a "Making video…" busy state with no thrown
  errors; (2) headless Chromium with all cross-origin tile requests stubbed to an instant
  1×1 PNG (to route around this *build sandbox's* flaky outbound proxy to PDOK/ArcGIS,
  confirmed separately via plain `curl` to be fine — a sandbox/headless-browser quirk, not
  a real-network issue) — this produced an actual playable 1080×1080 VP9 WebM,
  ffprobe-verified at ~5.96s duration, and the button correctly disabled during export and
  restored after. B-14: audited actual postcard coverage vs. the backlog's suggested
  targets and found Frans Hals/Haarlem, Vermeer *View of Delft*/Delft, and Van Gogh/Den
  Haag were already shipped in earlier passes (the row just hadn't been updated) — Delft
  alone has 36 Vermeer postcards. The real content gap is elsewhere: **9 of 20 cities have
  zero postcards** (groningen, leeuwarden, deventer, arnhem, nijmegen, maastricht,
  middelburg, gouda, amersfoort), which is a bigger hole in "content depth" than adding
  more paintings to already-deep cities. Shipped one fix: Piet Mondriaan's *Windmill near
  Tall Trees with Woman at the Wash Stoop* (1907, early naturalistic period, RKD catalogue
  raisonné A423) for Amersfoort — his birthplace (Mondriaanhuis museum is there today).
  Verified Public Domain via the Commons `imageinfo`/`extmetadata` API before adding
  (`Copyrighted: False`, `LicenseShortName: Public domain` — note a *different*,
  visually-similar Mondrian windmill file on Commons is CC-BY-SA 4.0, a photographer's own
  photo of the canvas, not PD-Art, and was correctly rejected); downloaded and
  visually inspected the actual painting before writing copy. Left the other 8 cities
  alone rather than force weak/guessed attributions into them — several (Groningen,
  Leeuwarden, Deventer, Arnhem, Nijmegen, Maastricht, Middelburg, Gouda) don't have an
  obvious, well-documented Golden-Age-or-equivalent PD masterpiece tied to them the way
  Amersfoort has Mondriaan; forcing one in risks the exact "guessed and got it wrong"
  failure mode flagged in earlier loop entries (B-13's Utrecht "Werkbond" case). Flagging
  this as a good target for either owner input (does the owner know of a real
  city↔painting connection for any of these?) or a future loop pass with more research
  budget. Verified before push: both inline `<script>` blocks pass `node --check`, all
  JSON files (landmarks, postcards ×85 items, 4 manifests) parse. Next up: continue B-14
  (remaining 8 zero-coverage cities, carefully), B-11 bake remaining Randstad PMTiles
  (pmtiles/ still well under the 300 MB ceiling), B-22 submission-target abstracts (B-20
  colofon prerequisite is done). Blockers unchanged — see end-of-run report.
- **2026-08-17** — Shipped B-4 and started B-13 (distribution + content-depth cluster).
  B-4: `docs/LAUNCH_COPY.md` — ready-to-paste launch posts for r/thenetherlands,
  r/MapPorn, r/dataisbeautiful, r/Amsterdam, Show HN, Tweakers.net, and X/Bluesky threads,
  NL+EN, matching the tone already established in `docs/OUTREACH.md`; includes a "first
  comment" for each Reddit/HN post and posting-etiquette notes (space out postings, don't
  cross-post same-day, check each sub's self-promo rule) since a spammy launch would burn
  the accounts needed for the 5M-pageview push. B-13: added two Rotterdam landmarks to
  `landmarks/landmarks.json` — Kiefhoek (J.J.P. Oud, 1925–1930, worker housing, New
  Functionalism) and Sonneveld House (Brinkman & Van der Vlugt, 1933, same firm as the
  already-listed Van Nelle Factory). Both images verified Public Domain via the Wikimedia
  Commons `imageinfo` API (same photographer, Wikifrits, for both — consistent sourcing),
  coordinates verified via Wikipedia `coordinates` API, Wikipedia deep links verified to
  exist before adding (Kiefhoek has nl+en articles; Sonneveld House only has a dedicated nl
  article, so `wiki` carries nl only — same "don't guess" rule as B-15). B-13 stays `doing`,
  not `done`: the other two targets in that row need input the loop can't supply alone —
  Hilversum (Zonnestraal, Dudok Raadhuis) isn't buildable yet because Hilversum isn't in the
  app's `CITIES` list or PMTiles set (adding a landmark there first requires baking a new
  city, which is really B-11-adjacent scope, not a landmarks-only edit), and Utrecht
  "Werkbond" doesn't resolve to any canonical building in Commons/Wikipedia searches — likely
  a shorthand the owner had a specific building in mind for; flagging for clarification
  rather than guessing and risking a wrong/unverifiable entry. Verified before push: both
  inline `<script>` blocks pass `node --check`, all JSON files (landmarks, postcards,
  4 manifests) parse. Next up: B-10 then/now GIF export (highest-shareability item left),
  B-14 more postcards, B-11 bake remaining Randstad cities (pmtiles/ is still only ~42 MB,
  plenty of budget under the 300 MB ceiling). Blockers unchanged — see end-of-run report.
  Also re-confirmed: `origin/main` is still stale relative to this branch's earlier work
  history (diverged, not an ancestor) — everything shipped since 2026-08-13 is live only on
  `claude/peaceful-gauss-axvnhn` until a PR merges it, which is outside this loop's mandate.
- **2026-08-13 (4)** — B-23 closed. The earlier 404 is explained: the owner had selected
  "No, I need one" in Zenodo, which *reserves* a DOI that only starts resolving on publish —
  so the id was correct all along and holding it out of the citation block was the right call.
  Deposit is now published: concept DOI `10.5281/zenodo.21924251` (always resolves to the
  latest version) and v1 DOI `10.5281/zenodo.21924252`; both verified 200 via doi.org and the
  Zenodo API (title "Old Map Stroll", licence mit-license, 1 file). Wired the concept DOI into
  about.html's citation section in all three languages (visible DOI line + BibTeX upgraded from
  `@misc` to `@software` with `publisher`/`doi` fields), and added a DOI + MIT badge and new
  Citation/Licence sections to README.md. Prerequisite shipped in the same pass: a MIT LICENSE
  file (the repo had none, and Zenodo requires a licence) carrying an explicit carve-out that
  MIT covers source code only, with Kadaster/PDOK CC BY 4.0 map data and Wikimedia Commons
  imagery keeping their own terms. Note: the Zenodo record lists the creator as "WU, YUNCHING"
  in all caps — cosmetic, owner may want to fix it on the record for a cleaner citation.
  **Still not deployed:** everything from today remains on `claude/peaceful-gauss-axvnhn`;
  `origin/main` is stale at f9e9c1a, so about.html 404s live and GoatCounter is not yet counting.
- **2026-08-13 (3)** — Owner sent a Zenodo DOI (`10.5281/zenodo.21924252`) intended to close
  B-23. Verified it before touching any files: `curl -L https://doi.org/...`, the DataCite
  API, and `zenodo.org/api/records/21924252` all return 404. Sanity check confirmed network/
  tooling was fine (a known-good Zenodo DOI resolved 200, and record id 14,000,000 exists) —
  21,924,252 is simply outside Zenodo's current allocated id range, so this is very likely a
  typo/transcription error or a draft deposit that was never actually published. Did **not**
  add it to about.html's BibTeX block — a dead DOI in a citation aimed at academics would be
  worse than no DOI. B-23 stays BLOCKED(user); left a note in the backlog row above asking
  the owner to confirm the Zenodo record is published and re-send the id.
- **2026-08-13 (2)** — B-1 unblocked: owner supplied GoatCounter site code (`yunching`).
  Added the GoatCounter script tag (`data-goatcounter`, async, cookieless) to index.html's
  `<head>`; excluded from the inline-script `node --check` sweep because it uses `src=`.
  Updated privacy.html (NL/EN/ZH) to honestly disclose the new analytics — removed the blanket
  "no tracking" claim and added a bullet describing GoatCounter as privacy-friendly/cookieless
  aggregate-only pageview counting, with a link to GoatCounter's own privacy policy. Updated
  Operating metrics: pageviews are now instrumented but no historical data exists yet — next
  loop (or the owner) should check https://yunching.goatcounter.com and report a real number
  once there's traffic to look at. No other backlog items touched this pass.
- **2026-08-13** — Shipped B-5, B-20, B-15 (SEO + academic-credibility cluster, per the
  "compounds toward the north-star goals" bias). B-5: added a `<noscript>` block right after
  `<body>` with an h1 + per-city (all 20) NL paragraphs describing each city's historical-map
  story — gives non-JS crawlers real indexable text without touching the live app's visual
  layout (body has `overflow:hidden`, everything else is absolutely positioned). B-20: new
  standalone `about.html` colofon (trilingual NL/EN/ZH) covering the RD(EPSG:28992)→3857
  canvas-reprojection method, the PMTiles baking pipeline, a data-sources/licences table, a
  BibTeX citation block, and contact info; linked from the in-app about-modal footer,
  credits.html, privacy.html, and sitemap.xml. B-15: added verified Wikipedia deep links
  (nl+en) to all 10 architecture landmarks in landmarks.json (new `wiki` field) and wired a
  new "Wikipedia ↗" link into the landmark lightbox (`lc-wiki`, keyed by current UI language
  with en/nl fallback). Every URL was confirmed to exist via the MediaWiki `action=query`
  API (batched, paced ~15s apart — the proxy's shared IP hits Wikipedia's rate limiter often)
  before being written; zh Wikipedia has no articles for these specific buildings so zh links
  were omitted rather than guessed. Verified: both inline `<script>` blocks pass
  `node --check`, all JSON files parse, about.html parses cleanly. Next up: B-4 launch copy
  pack, B-10 then/now GIF export, B-13/B-14 more landmarks/postcards. Blockers unchanged:
  B-1 analytics, B-23 Zenodo DOI, B-30/B-31 app-store builds — all need owner action (see
  end-of-run report).
- **2026-07-08** — B-19 shipped: β 3D walk mode (street-view stroll on the old map)
  ported from taiwan-historical-maps/beta. Single-canvas tile ground (base +
  historical via renderHistTileCanvas: PMTiles-first), rotateX(60°) perspective,
  compass rotateZ with absolute-heading discipline, GPS lerp + deadzones, fog band,
  dynamic plane sizing (iOS Safari camera-plane fix). Also vendored leaflet/proj4/
  pmtiles into vendor/ (B-19b) — no more unpkg dependency. Verified in headless
  Chromium with mocked GPS at Dam square: ANNO 1900 ground renders from local
  PMTiles, zero network. Fixed [hidden] vs display:flex bug on rec readout.
- **2026-07-03 (2)** — B-16 shipped: walk recording ported from the owner's
  taiwan-historical-maps (GPS trace w/ noise filter >80m acc & <3m step, wake lock,
  live dist/time/points, saved walks in nlOldMaps.traces, replay on map, GeoJSON
  export, delete, 1080×1920 share card compositing base+historical tiles with the
  vermilion route). Follow-ups queued: B-17 photos, B-18 city seals.
- **2026-07-03** — Loop bootstrapped. Shipped: og:image (baked-map postcard style),
  twitter cards, canonical, JSON-LD, sitemap.xml (25 URLs), robots.txt, this roadmap,
  outreach drafts (docs/OUTREACH.md). Next: B-4 launch copy pack, B-5 SEO anchors,
  B-10 GIF export. Blockers for owner: B-1 analytics (urgent), B-23, B-30/31.
