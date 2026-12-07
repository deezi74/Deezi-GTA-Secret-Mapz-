# Deezi GTA Secret Mapz

GTA, RDR Secret Mapz. Hits, secrets, location and more.

A fan-made interactive map and guide for GTA 6 (Leonida). Static site, no backend, runs on GitHub Pages.

- **2D map** (Leaflet) on the GTADB community map of Leonida, sharp enough at full zoom to see every building, with region, city and district names
- **3D view** (three.js): the whole map as ground, with buildings raised from the map's roof shapes around wherever you look
- **Neon game colors**: Natural, Neon and Night map styles, plus a dark and a light theme for the whole site
- **Neon icon pins** that cluster when zoomed out, a chip row to switch each category on or off, and a filter drawer for every sub-type
- **3,049 landmarks and buildings** from GTADB (shops, bars, hotels, homes, docks, famous landmarks, with their real-world inspiration)
- **Search** across about 3,500 entries, plus "Exact spots only" and "Hide found" switches
- **Click any marker** for a detail panel: area, map grid square, how to get it, unlock, reward, value, choices, sources
- **Mark as found** checklist saved in your browser, with "hide found" on the map
- **List pages** for missions, side quests, vehicles, weapons, collectibles, heists, secrets
- **Guides**: all endings and how to get the best or worst one, every choice that matters, the criminal profile system, quiet robberies and heists, and the best way to play each story mission
- **Story chapters** (`#story`): all five GTA 6 chapters, what each covers, where it's set, who you play, all 91 main missions in order with map buttons, and the last mission of each chapter highlighted as the one that starts the next chapter. Points of no return, missables, extra entries some guides number, and where guides disagree are listed per chapter. Chapter and mission summaries are hidden until you tick the spoiler switch.
- **Kill or spare**: every life-or-death choice in GTA 6, GTA IV and The Lost and Damned, GTA V, Red Dead Redemption, Red Dead Redemption 2 and Red Dead Online, with what each option leads to right away and later, where guides disagree, and a button that opens the mission pin (Guides > Kill or spare on each game)

> Unofficial. Not affiliated with Rockstar Games or Take-Two. GTA 6 released on November 19, 2026, and the community is still documenting it. Descriptions are written in our own words and every entry credits its source.
>
> **Map and landmark data: [GTADB](https://github.com/rolux/gtadb.org), "gtadb.org and all contributors", licensed CC BY 4.0.** Keep that credit if you reuse the tiles or `data/landmarks.json`. Pins tagged **Exact spot** sit on a named GTADB landmark; the rest sit in the town or district that guides name and are tagged **Approximate area**. Building heights in 3D are illustrative (no public height data exists) and the ground is flat.

## What's in the data (Dec 6, 2026)

| Category | Entries | Notes |
|---|---|---|
| Story missions | 115 | All 5 chapters plus story-list jobs. Start spots from PowerPyx and finalboss walkthroughs where they name one. |
| Side missions and people | 181 | Strangers & Freaks parts, other strands and 100 random encounters. |
| Activities | 14 | |
| Collectibles | 1,704 pinned spots | Cards 479 of 480, Cocaine Flamingos 125/125, WAiNK scans 112/112, magazines 34/34, underwater 33/33, hoops 100/100, luxury watches 34/34, style magazines 45/45, meditation 10 places, meteorite chunks 323, stunts 194 of 397 (the 202 under-the-bridge flights have no published spots yet), animals 200 of 255 (the rest only have a habitat). |
| Special vehicles | 333 | All 280+ standout vehicles plus Randy's wish list, military and rare spawns. |
| Weapons | 147 | Unique weapons, free pickups and gun stores. |
| Robberies and heists | 44 | |
| Secrets and easter eggs | 247 | |
| Places | 33 | |

Most pins sit in the town or district a guide names, on a nearby building (**Approximate**). A pin is an **Exact spot** only when its guide names a place that GTADB has mapped near there. The collectibles list page shows, for every set, how many are on the map and how many no guide has located yet. Where guides disagree, the detail panel shows the other version under "Other sources say".

## Project layout

```
gta6-map/
├── index.html              # the app shell (GitHub Pages entry point)
├── css/app.css             # all styles (neon dark and light themes, map styles, phone layout)
├── js/
│   ├── app.js              # data loading, chips, filters, search, routing, lists, guides, detail panel
│   ├── icons.js            # original SVG category icons
│   ├── tiles.js            # game-coordinate CRS and the tile layer that reads tile atlases
│   ├── map2d.js            # Leaflet 2D map: pins, clusters, labels
│   └── map3d.js            # three.js 3D view (loaded only when you press 3D)
├── tiles/                  # GTADB day map, zoom 0 to 6, packed into 1024 to 2048 px atlas JPEGs
│   ├── manifest.json  overview.jpg  0/ … 6/
├── data/
│   ├── index.json          # categories, sub-categories, counts, sources, collectible sets
│   ├── geo.json            # map bounds and region, city and district labels
│   ├── landmarks.json      # 2,775 GTADB landmarks (CC BY 4.0)
│   ├── guides.json         # endings, choices, criminal profile, stealth guides
│   └── missions.json side.json activities.json collectibles.json vehicles.json
│       weapons.json robberies.json secrets.json places.json   # one file per category
├── tools/                  # Python content files and the builder that writes data/
│   ├── build.py  geo.py  content_missions.py  content_side.py  content_items.py  content_guides.py
│   ├── gtadb_import.py     # GTADB checkout -> data/landmarks.json + marker anchors
│   ├── tiles_build.py      # GTADB checkout -> tiles/ atlases
│   └── make_preview.py
├── research/               # raw notes gathered from guide sites (kept for reference)
├── scripts/
│   ├── serve.sh            # local server, Linux / Chromebook / macOS / Termux (auto-detects python or npx)
│   ├── serve.ps1           # local server, Windows
│   └── validate.py         # checks every data file (run by CI)
└── .github/workflows/pages.yml   # validates data and deploys to GitHub Pages on push to main
```

## Story chapters guide

Data lives in `data/chapters.json`, built by `python3 tools/build.py` from `tools/content_missions.py` (the 91 main missions in order) and `tools/content_chapters.py` (chapter summaries, last missions, points of no return, extra entries, other names). Each main mission in `data/missions.json` has `chn` (number in its chapter), `seq` (sort order) and `kind`; the last mission of each chapter has `final` and `leads`. `js/story.js` and `css/story.css` draw the page. Research notes: `research/new/chapters.json`.

## My list (players' own checklist)

Every mission, side quest, collectible, vehicle, weapon, heist, secret and place has a round tick button: in the list pages, on the Story chapters page, on the "Best way per mission" cards, on a pin's card and on the close-up peek. GTA 6 vehicle models (the 444 on the Vehicles page) can be ticked too, as a garage checklist. The **My list** button in the header (with a count) opens `#mylist`: progress per category, the next story mission not ticked yet, recently ticked items, a Left to do / Ticked / Everything checklist with filters, progress in every other game, and a backup file (save and load) so a list can move to another phone or computer. Wording follows the kind of thing: missions are "Done", collectibles and secrets "Found", vehicles and weapons "Got it".

Ticks are saved only in the visitor's browser (`localStorage`): GTA 6 in `la:found` (the same key the old "Mark as found" button used, so earlier ticks carry over), other games in `la:<game>:found`, with tick times in `la:<game>:foundAt`. `js/mylist.js` and `css/mylist.css` are shared by `index.html` and `game.html`; `js/app.js` and `js/game.js` call `MyList.tick`, `MyList.render` and their own `setDone(id,on)`.

## Kill or spare guide

Data lives in `data/killspare.json` (all games, keyed by game id), built by `python3 tools/killspare.py`, which also checks that every mission pin id and source exists. `js/killspare.js` and `css/killspare.css` draw the cards on both `index.html` and `game.html`. Outcomes are listed only where a linked guide reports them.

## Close-up pictures on pins
Zoom right in on a pin (2D zoom 6 on GTA 6, zoom 5 on the other games, or close in with the 3D camera) and a card pops up with a picture of that spot and its main details. Tapping a pin opens the full detail sheet with the same picture at the top. The picture has a 3D view (the pin's building raised and outlined in neon) and a Top view.

- Every picture is drawn in the browser by `js/closeup.js` from map data the site already ships: GTADB community tiles (CC BY 4.0) for GTA 6, our own vector drawings for the other games. Building heights are illustrative. No Rockstar screenshots or images from other fan sites are used.
- On GTA 6 landmarks that name a real-world inspiration, the sheet also tries to show a photo of that real place from Wikimedia Commons, only when the English Wikipedia article with that exact name has a freely licensed lead image. It is credited and labelled as the real place, not the in-game building. The visitor's browser fetches it from Wikipedia and Wikimedia Commons.

## Run it locally

The site loads JSON with `fetch`, so open it through a local server, not by double-clicking `index.html`.

**Android (Termux)**
```sh
pkg update && pkg install python git
git clone https://github.com/<you>/deezi-gta-secret-mapz && cd deezi-gta-secret-mapz
sh scripts/serve.sh 8080
# open http://localhost:8080 in Chrome on the phone
```

**Linux (Ubuntu / Xubuntu)**
```sh
sudo apt install python3 git
git clone https://github.com/<you>/deezi-gta-secret-mapz && cd deezi-gta-secret-mapz
sh scripts/serve.sh
```

**Windows (PowerShell)**
```powershell
winget install Python.Python.3.12 Git.Git
git clone https://github.com/<you>/deezi-gta-secret-mapz; cd deezi-gta-secret-mapz
powershell -ExecutionPolicy Bypass -File scripts\serve.ps1
```

**Chromebook (Linux container / Crostini)**
```sh
sudo apt install python3 git
git clone https://github.com/<you>/deezi-gta-secret-mapz && cd deezi-gta-secret-mapz
sh scripts/serve.sh 8080
# ChromeOS forwards the port: open http://localhost:8080 in Chrome
```

`serve.sh` checks for `python3`, then `python`, then `npx http-server`, then `busybox httpd`, and tells you what to install if none is there. ARM64 (phones, most Chromebooks) and x86_64 behave the same: there is nothing to compile.

## Deploy to GitHub Pages

1. Create a repository (for example `deezi-gta-secret-mapz`) and push this folder to its `main` branch.
2. In the repository: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Every push to `main` runs `.github/workflows/pages.yml`, which validates the data and publishes the site to `https://<you>.github.io/deezi-gta-secret-mapz/`.

Without Actions you can also pick **Deploy from a branch → main → / (root)**; `.nojekyll` is already included.

## Refresh the map tiles and landmarks from GTADB

GTADB asks people not to fetch live data from gtadb.org, so pull the repository instead (it is large; a sparse checkout keeps it small). Needs Python 3 with Pillow (`pip install pillow`).

```sh
git clone --filter=blob:none --sparse https://github.com/rolux/gtadb.org gtadb && cd gtadb
git sparse-checkout set maps/tiles/6/day map/data/6 && cd ..
python3 tools/gtadb_import.py gtadb    # writes data/landmarks.json and research/gtadb_anchors.json
python3 tools/tiles_build.py gtadb     # writes tiles/
python3 tools/build.py && python3 scripts/validate.py
```

On Windows use the same commands in PowerShell with `python` instead of `python3`. On Termux install Pillow with `pkg install python-pillow`.

## Add or fix entries

Edit the JSON in `data/` directly, one object per line:

```json
{"id":"vehicles-my-new-car","cat":"vehicles","sub":"car","name":"My New Car","area":"Little Cuba",
 "x":-1040,"y":180,"prec":"area","desc":"Where it's parked","how":"Key Cloner","src":["metaforge-vehicles"]}
```

- Coordinates are game metres from GTADB: `x` grows east, `y` grows north. Vice City downtown is near `-660, -147`. Every entry's detail panel shows its position, so you can copy one from the site.
- Set `"prec":"spot"` only when the position is a real surveyed spot; use `"area"` otherwise.
- Named anchors (GTADB landmark names and district centres) are in `research/gtadb_anchors.json` and `tools/geo.py`.
- Add new sources to `data/index.json` → `sources`.
- Run `python3 scripts/validate.py` before you push.

Or edit the Python content files in `tools/` and rebuild everything (this also re-places markers around their town anchors):

```sh
python3 tools/build.py && python3 scripts/validate.py
```

## Ideas for later

- Replace approximate positions with surveyed coordinates as guides publish exact spots.
- Real building heights and terrain elevation for the 3D view, if GTADB or another open source publishes them.
- A weekly GitHub Action that checks the source pages for new counts and opens an issue.
- Share links to a single marker (`#map` plus a marker id).
- Export and import your "found" checklist as a file so it moves between phone and PC.

## Sources

Every entry links its sources in the detail panel; the full list is in `data/index.json`. Map tiles and landmarks: GTADB (CC BY 4.0). Main guide sources: PowerPyx (per-set pages), Vice City DB, GTABase, ParaDrew, MapNinja, AlcastHQ, Roonby, finalboss, The Games Wiki, Gfinity, PC Gamer, TheGamer, PowerPyx, Output Lag, ScreenRant, KeenGamer, The Game Haus, MetaForge, GTA Culture, The Big Lead, GTA6 Collectibles Map, GameLeap, Leonida Verse, GTABase, Beebom, Game Rant, thegta6map, Mobalytics, AlcastHQ, gta6-game.org.

## Other games (game switcher)

The button next to the logo opens a panel of every GTA and Red Dead game. GTA 6 stays on `index.html`; every other game opens `game.html?g=<id>`.

| Game | id | Entries | Map |
|---|---|---|---|
| GTA V | gtav | 239 | San Andreas 2013 |
| GTA Online | gtao | 61 | San Andreas 2013 + Cayo Perico |
| Red Dead Redemption 2 | rdr2 | 176 | Frontier 1899 |
| Red Dead Online | rdo | 20 | Frontier 1899 |
| GTA IV + TLaD + TBoGT | gta4 | 144 | Liberty City (HD era) |
| Chinatown Wars | gtactw | 65 | Liberty City (HD era) |
| San Andreas | gtasa | 105 | San Andreas 2004 |
| Vice City | gtavc | 32 | Vice City |
| Vice City Stories | gtavcs | 59 | Vice City |
| Liberty City Stories | gtalcs | 71 | Liberty City (3D era) |
| GTA III | gta3 | 110 | Liberty City (3D era) |
| GTA Advance | gtaa | 41 | Liberty City (3D era) |
| GTA 2 | gta2 | 68 | Anywhere City |
| GTA 1 and London | gta1 | 6 | Four grid cities |
| Red Dead Redemption | rdr | 84 | Frontier 1911 |
| Red Dead Revolver | rdrev | 7 | Brimstone area |

**Maps:** fan map images of these games are Rockstar's own art, so every map here is an original vector drawing (`tools/games/worlds.py`, `worlds_old.py`), painted in the browser by `js/vecmap.js` (2D) and `js/map3dvec.js` (3D, hills and buildings raised, heights illustrative). Shapes and pin spots are approximate; detail panels say so.

**Data:** `games/games.json` (list), `games/<id>/game.json` (categories, guides, sources), `games/<id>/items.json` (pins), `games/worlds/*.json` (drawings). Rebuild with:

```sh
cd tools/games && python3 worlds.py && python3 gtav.py && python3 gtao.py && python3 rdr2.py && python3 rdo.py && python3 older.py
```

**Red Dead data:** the RDR 2, Red Dead Online and RDR maps use real roads, trails, railroads and town spots, and Red Dead Online shows every known Collector item spot, treasure dig site, legendary animal area, Madam Nazar location and fast travel post. That data comes from the [RDR2 Collectors Map](https://github.com/jeanropke/RDR2CollectorsMap) by jeanropke and contributors, released into the public domain (Unlicense); a copy of the data files is in `tools/games/data/rdr2cm`. No map tiles or images were taken from it.

Known gaps: collectibles are set tables plus hand-in spots, not one pin per item; GTA IV has no mission givers yet; San Andreas lacks the Return to Los Santos missions; Vice City lists the main story only; GTA 1 and London are an overview.

## In-game photos and Inside 3D layouts (Dec 2026)
- **Photos:** 813 clear in-game photos of GTA 6 places from the [GTADB community map](https://map.gtadb.org) (CC BY 4.0, gtadb.org and contributors; resized to WebP; game imagery © Rockstar Games, shown under Rockstar's non-commercial fan policy). They head a place's card, open full screen with pinch/scroll zoom, and show as cameras on the 2D map with the **📷 Photos** switch. Rebuild with `python3 tools/photos_build.py /path/to/gtadb.org` (small or blurry crops under 1280x500 are skipped).
- **Inside 3D (`#inside`):** 74 approximate layouts of robbable banks, vaults, jewelry stores, pawn shops, payday loan stores, stores, gang operations and heist buildings (GTA 6, plus GTA V, GTA Online and Red Dead 2 heists), in 3D (three.js) or as a top-down plan, with safes, vaults, cameras, alarm panels, guards, keycards and exits marked. No real floor plans are published, so these are drawn from guide descriptions (each lists its sources and a confidence level); sizes are estimates. Data in `data/layouts/*.json`; run `python3 tools/layouts_build.py` after editing.
