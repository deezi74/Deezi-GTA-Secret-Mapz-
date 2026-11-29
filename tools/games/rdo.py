"""Red Dead Online content. Descriptions and tips are written in our own words."""
from common import Game
import worlds

PLACES = {"Madam Nazar's first camp": (2900, 2350), "Strawberry Welcome Center": (2200, 3900), "Rhodes sheriff's office": (6600, 2600),
          "Armadillo store": (1500, 1000), "Maggie Fike, Emerald Ranch": (6200, 4300)}
SRC = {"gp-roles": {"title": "Gamepressure: Red Dead Online roles", "url": "https://www.gamepressure.com/red-dead-online/roles/z4fefc"},
       "pg-roles": {"title": "Pro Game Guides: all Red Dead Online roles", "url": "https://progameguides.com/red-dead-redemption/all-roles-in-red-dead-online-explained/"},
       "rdr2org-col": {"title": "RDR2.org: Collector role guide", "url": "https://www.rdr2.org/guides/collector-role-guide/"}}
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
    return G
CATS = [
 {"id": "roles", "label": "Roles", "color": "#ff2e88", "glyph": "star", "subs": [{"id": "role", "label": "Where each role starts"}, {"id": "shack", "label": "Moonshine shack spots"}],
  "lede": "Where each Red Dead Online role begins, who runs it and what it costs.", "cols": [["name", "Role"], ["giver", "Contact"], ["area", "Where"], ["price", "Cost"]]},
 {"id": "bounty", "label": "Bounty boards", "color": "#ff8a3d", "glyph": "gun", "subs": [{"id": "board", "label": "Boards"}], "lede": "Towns with bounty boards.", "cols": [["name", "Board"], ["area", "Town"]]},
 {"id": "collectibles", "label": "Collector sets", "nav": "Collectibles", "color": "#22d3ee", "glyph": "card", "subs": [{"id": "hub", "label": "Madam Nazar"}],
  "lede": "The Collector role's sets. Items move with the daily reset, so the map shows Madam Nazar's first camp rather than item pins.", "cols": [["name", "Spot"], ["desc", "Notes"]],
  "tables": [{"h": "Collector sets", "head": ["Set", "Items", "Where to look"], "rows": [[a, str(b), c] for a, b, c in SETS]}]},
]
GUIDES = [{"id": "start", "tab": "Getting started", "title": "Which role first", "src": R,
  "intro": "Roles are the main way to earn in Red Dead Online. Each one costs gold bars to start.",
  "blocks": [{"h": "Our order", "steps": ["Bounty Hunter: cheap and earns gold early.", "Trader: steady money from your camp with Cripps.", "Collector: daily treasure and sets from Madam Nazar.",
     "Moonshiner: needs some Trader progress.", "Naturalist: most expensive, best for hunters."]},
   {"h": "Tips", "list": ["Capture bounties alive for more pay.", "Do short local Trader deliveries when lots of players are around.", "Sell full Collector sets, not single items."]}]}]
CFG = {"id": "rdo", "title": "Red Dead Online", "world": "frontier99", "place": "the frontier", "updated": "2026-11-29",
       "mapCredit": "Original map drawing of the RDR 2 frontier, shapes and spots approximate",
       "disclaimer": "Fan-made and unofficial. The map is our own drawing. Prices and steps come from guides from 2022 and 2023 and may have changed.",
       "categories": CATS, "sources": SRC, "guides": GUIDES}
if __name__ == "__main__":
    G = build(); G.write(CFG)
