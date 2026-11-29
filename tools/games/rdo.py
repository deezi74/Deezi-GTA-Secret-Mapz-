"""Red Dead Online content. Descriptions and tips are written in our own words."""
from common import Game
import worlds

PLACES = {"Madam Nazar's first camp": (2900, 2350), "Strawberry Welcome Center": (2200, 3900), "Rhodes sheriff's office": (6600, 2600),
          "Armadillo store": (1500, 1000), "Maggie Fike, Emerald Ranch": (6200, 4300)}
from frontier_real import fix_places
PLACES = fix_places(PLACES)   # onto real game positions
SRC = {"gp-roles": {"title": "Gamepressure: Red Dead Online roles", "url": "https://www.gamepressure.com/red-dead-online/roles/z4fefc"},
       "pg-roles": {"title": "Pro Game Guides: all Red Dead Online roles", "url": "https://progameguides.com/red-dead-redemption/all-roles-in-red-dead-online-explained/"},
       "rdr2org-col": {"title": "RDR2.org: Collector role guide", "url": "https://www.rdr2.org/guides/collector-role-guide/"},
       "cm": {"title": "RDR2 Collectors Map by jeanropke and contributors (public domain data)", "url": "https://github.com/jeanropke/RDR2CollectorsMap"}}
R = ["gp-roles", "pg-roles"]
ROLES = [("Naturalist","Strawberry Welcome Center","Harriet Davenport and Gus MacMillan","25 gold bars (Sample Kit)","Sedate and sample animals for Harriet, or hunt them for Gus. Legendary animals live here too."),
 ("Bounty Hunter","Rhodes sheriff's office","The Rhodes sheriff","15 gold bars (license)","Take bounties from boards; bringing targets in alive pays more. Legendary Bounties come later."),
 ("Collector","Madam Nazar's first camp","Madam Nazar","15 gold bars (Collector's Bag)","Buy treasure maps and tools from Nazar, find collectibles and sell full sets. Her wagon moves every day."),
 ("Trader","Armadillo store","Cripps","15 gold bars (Butcher's Table)","Hunt, have Cripps make goods at camp and deliver them. Long deliveries pay most but other players can attack."),
 ("Moonshiner","Maggie Fike, Emerald Ranch","Maggie Fike","25 gold bars (Moonshine Shack)","Make and sell moonshine from a hidden shack; needs some Trader progress first.")]
SHACKS = ["Bayou Nwa","Grizzlies","Hennigan's Stead","The Heartlands","Tall Trees"]
BOARDS = ["Valentine","Strawberry","Blackwater","Rhodes","Saint Denis","Annesburg","Van Horn Trading Post","Armadillo","Tumbleweed"]
SETS = [("Arrowheads",12,"Metal detector, under disturbed earth"),("Coins",15,"Metal detector, under disturbed earth"),("Bracelets",8,"Metal detector"),("Earrings",11,"Metal detector"),
        ("Necklaces",9,"Metal detector"),("Rings",11,"Metal detector"),("Tarot cards: Swords",14,"Indoors on shelves and tables"),("Tarot cards: Cups",14,"Indoors"),
        ("Tarot cards: Wands",14,"Indoors"),("Tarot cards: Pentacles",14,"Indoors"),("Antique bottles",9,"Indoors"),("Family heirlooms",15,"Chests and wardrobes"),("Wild flowers",9,"Rare plants; two bloom only at night")]
def build():
    w = worlds.frontier("rdo")
    G = Game("rdo", w["labels"], PLACES, spread=90, seed=29)
    for i, (role, place, who, cost, desc) in enumerate(ROLES):
        G.add("roles", "role", role, place, exact=True, order=i + 1, giver=who, price=cost, desc=desc, src=R)
    for s in SHACKS:
        G.add("roles", "shack", f"Moonshine shack: {s}", s, exact=False, desc="One of the places you can set up your shack.", src=["gp-roles"])
    for b in BOARDS:
        G.add("bounty", "board", f"Bounty board: {b}", b, exact=True, desc="Bounty board by the sheriff's office.", src=["pg-roles"])
    G.add("collectibles", "hub", "Madam Nazar's first camp", "Madam Nazar's first camp", exact=True, desc="After this she moves daily; buy maps and the metal detector from her.", src=["rdr2org-col"])
    add_exact(G, w)
    return G

# ---- exact spots from the RDR2 Collectors Map data (public domain), names from its English list
SETS_MAP = [("arrowhead","arrowheads","Arrowheads"),("coin","coins","Coins"),("egg","eggs","Bird eggs"),("flower","flowers","Wild flowers"),
            ("bottle","bottles","Antique bottles"),("heirlooms","heirlooms","Family heirlooms"),("ring","jewelry","Lost jewelry"),("earring","jewelry","Lost jewelry"),
            ("bracelet","jewelry","Lost jewelry"),("necklace","jewelry","Lost jewelry"),("jewelry_random","jewelry","Lost jewelry"),
            ("cups","tarot","Tarot cards"),("pentacles","tarot","Tarot cards"),("swords","tarot","Tarot cards"),("wands","tarot","Tarot cards"),
            ("fossils_random","fossils","Fossils"),("random","random","Buried and hidden loot")]
TOOL = {0: "None needed", 1: "Shovel", 2: "Metal detector"}
CM = ["cm"]
def add_exact(G, w):
    import frontier_real as F
    places = [l for l in w["labels"] if l.get("kind") in ("city", None, "district")]
    def area(x, y):
        best = min(places, key=lambda l: (l["x"]-x)**2 + (l["y"]-y)**2); return "near " + best["name"]
    def nm(key, fallback):
        return F.EN.get(key + ".name") or F.EN.get(key) or fallback
    items = F.load("items.json")
    for key, sub, label in SETS_MAP:
        seen = set()
        for cyc, spots in items.get(key, {}).items():
            for sp in spots:
                x, y = F.mxy(sp["lat"], sp["lng"])
                if (x, y) in seen: continue
                seen.add((x, y))
                generic = sp["text"].split("_random")[0].replace("_", " ").strip()
                name = nm(sp["text"], label[:-1] if label.endswith("s") else label) if "random" not in sp["text"] else f"{label[:-1] if label.endswith('s') else label} spot"
                G.add("collectibles", sub, name, "", xy=(x, y), area=area(x, y), exact=True,
                      set=label, how=TOOL.get(sp.get("tool", 0), "None needed"),
                      desc=f"Possible spot on day {cyc} of the six-day collector cycle. Only one cycle is active each day, so check which day it is before you ride out.",
                      tags=[f"Day {cyc}"] + (["Underground or indoors"] if sp.get("height") == -1 else ["Up high"] if sp.get("height") == 1 else []), src=CM)
    for t in F.load("treasures.json"):
        x, y = F.mxy(t["x"], t["y"])
        G.add("treasure", "map", nm(t["text"], t["text"]) + " treasure", "", xy=(x, y), area=area(x, y), exact=True,
              desc=f"Treasure map dig site. The chest is in one of {len(t.get('locations', []))} spots inside this area.", how="Shovel", src=CM)
    for a in F.load("animal_legendary.json"):
        x, y = F.mxy(a["x"], a["y"])
        kind = a["text"].replace("mp_animal_", "").replace("_legendary_01", "").replace("_legendary_02", "")
        G.add("legendary", "animal", f"Legendary {kind} area", "", xy=(x, y), area=area(x, y), exact=False,
              desc="Area where this legendary animal can show up for the Naturalist role. Sample it with Harriet's sedative, or hunt it for Gus.", src=CM)
    for n in F.load("nazar.json"):
        x, y = F.mxy(n["x"], n["y"])
        G.add("collectibles", "hub", "Madam Nazar's wagon", "", xy=(x, y), area=area(x, y), exact=True,
              desc="One of the 12 spots Madam Nazar's wagon moves between each day. Buy collector tools and treasure maps here and sell full sets.", src=CM)
    for t in F.load("fasttravels.json"):
        x, y = F.mxy(t["x"], t["y"])
        G.add("travel", "post", nm(t["text"], t["text"]) + " fast travel", "", xy=(x, y), area=area(x, y), exact=True,
              desc="Fast travel post. Pay to ride straight to another post once you've unlocked it.", src=CM)

CATS = [
 {"id": "roles", "label": "Roles", "color": "#ff2e88", "glyph": "star", "subs": [{"id": "role", "label": "Where each role starts"}, {"id": "shack", "label": "Moonshine shack spots"}],
  "lede": "Where each Red Dead Online role begins, who runs it and what it costs.", "cols": [["name", "Role"], ["giver", "Contact"], ["area", "Where"], ["price", "Cost"]]},
 {"id": "bounty", "label": "Bounty boards", "color": "#ff8a3d", "glyph": "gun", "subs": [{"id": "board", "label": "Boards"}], "lede": "Towns with bounty boards.", "cols": [["name", "Board"], ["area", "Town"]]},
 {"id": "collectibles", "label": "Collector items", "nav": "Collectibles", "color": "#22d3ee", "glyph": "card",
  "subs": [{"id": "hub", "label": "Madam Nazar"}] + [{"id": s, "label": l} for s, l in [("arrowheads","Arrowheads"),("coins","Coins"),("eggs","Bird eggs"),("flowers","Wild flowers"),("bottles","Antique bottles"),
           ("heirlooms","Family heirlooms"),("jewelry","Lost jewelry"),("tarot","Tarot cards"),("fossils","Fossils"),("random","Buried and hidden loot")]],
  "lede": "Every known Collector item spot. Spots rotate on a six-day cycle, so each pin says which day it's active.", "cols": [["name", "Item"], ["area", "Where"], ["how", "Tool"]],
  "tables": [{"h": "Collector sets", "head": ["Set", "Items", "Where to look"], "rows": [[a, str(b), c] for a, b, c in SETS]}]},
]
CATS += [
 {"id": "treasure", "label": "Treasure maps", "color": "#ffd23f", "glyph": "cash", "subs": [{"id": "map", "label": "Dig sites"}],
  "lede": "Where each treasure map from Madam Nazar leads.", "cols": [["name", "Treasure"], ["area", "Where"]]},
 {"id": "legendary", "label": "Legendary animals", "color": "#a3e635", "glyph": "flag", "subs": [{"id": "animal", "label": "Areas"}],
  "lede": "Where the Naturalist's legendary animals roam.", "cols": [["name", "Animal"], ["area", "Where"]]},
 {"id": "travel", "label": "Fast travel", "color": "#a78bfa", "glyph": "pin", "subs": [{"id": "post", "label": "Posts"}],
  "lede": "Fast travel posts across the frontier.", "cols": [["name", "Post"], ["area", "Where"]]},
]
GUIDES = [{"id": "start", "tab": "Getting started", "title": "Which role first", "src": R,
  "intro": "Roles are the main way to earn in Red Dead Online. Each one costs gold bars to start.",
  "blocks": [{"h": "Our order", "steps": ["Bounty Hunter: cheap and earns gold early.", "Trader: steady money from your camp with Cripps.", "Collector: daily treasure and sets from Madam Nazar.",
     "Moonshiner: needs some Trader progress.", "Naturalist: most expensive, best for hunters."]},
   {"h": "Tips", "list": ["Capture bounties alive for more pay.", "Do short local Trader deliveries when lots of players are around.", "Sell full Collector sets, not single items."]}]}]
CFG = {"id": "rdo", "title": "Red Dead Online", "world": "frontier99", "place": "the frontier", "updated": "2026-11-29",
       "mapCredit": "Map: our drawing on real roads and spots from the RDR2 Collectors Map (jeanropke and contributors, public domain)",
       "disclaimer": "Fan-made and unofficial. The map is our own drawing. Prices and steps come from guides from 2022 and 2023 and may have changed.",
       "categories": CATS, "sources": SRC, "guides": GUIDES, "defaultOff": ["travel"]}
if __name__ == "__main__":
    G = build(); G.write(CFG)
