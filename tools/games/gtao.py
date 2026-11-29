"""GTA Online content. Descriptions and tips are written in our own words."""
from common import Game
import worlds

PLACES = {
 "Fleeca, Great Ocean Highway": (-2960, 480), "Pacific Standard Bank": (230, 215), "Humane Labs": (3550, 3700), "Bolingbroke Penitentiary": (1700, 2600),
 "Diamond Casino": (925, 45), "LS Car Meet": (780, -1870), "Maze Bank Arena": (-250, -2000), "Lester's house": (1274, -1720),
 "Lester's garment factory": (716, -962), "Richards Majestic studios": (-1100, -480), "Los Santos Golf Club": (-1330, 60),
 "Maze Bank Tower": (-75, -820), "Maze Bank West": (-1380, -480), "Lombank West": (-1580, -560), "Arcadius Business Center": (-140, -620),
 "Facility, Paleto Bay": (-50, 6000), "Facility, Mount Chiliad": (1300, 5400), "Facility, Mount Gordo": (2700, 5900), "Facility, Sandy Shores": (2000, 3500),
 "Facility, Grand Senora Desert": (1250, 2900), "Facility, Route 68": (-1100, 2950), "Facility, Lago Zancudo": (-1950, 2900),
 "Facility, Zancudo River": (-200, 2950), "Facility, Ron Alternates Wind Farm": (2100, 1650),
 "Agency, Rockford Hills": (-1010, -420), "Agency, Little Seoul": (-590, -720), "Agency, Vespucci Canals": (-1030, -1060), "Agency, Hawick": (390, -60),
 "Pixel Pete's arcade": (-250, 6230), "Wonderama arcade": (740, 160), "Warehouse arcade": (10, -1750), "Insert Coin arcade": (-620, -130),
 "Videogeddon arcade": (720, -820), "Eight-Bit arcade": (-200, 300),
 "Cluckin' Bell farm": (-80, 6230), "McKenzie Field": (2120, 4780), "Kortz Center": (-2250, 250),
 "El Rubio's compound": (5030, -5760), "Main gate": (4980, -5600), "Airstrip": (4420, -4480), "Main dock": (4950, -5250), "North dock": (4950, -4450),
 "Drainage tunnel": (5150, -5930), "West beach": (4200, -5050), "Radio tower": (4800, -4800), "Power station": (4700, -5350),
 "Ammu-Nation, Pillbox Hill": (20, -1110), "Ammu-Nation, Cypress Flats": (810, -2155), "Benny's Original Motor Works": (-200, -1310),
 "Los Santos Customs, Burton": (-365, -131), "Simeon's dealership": (-56, -1096), "Vinewood sign": (700, 1200), "Del Perro Pier": (-1700, -1120),
 "Union Depository": (10, -660), "Series A: Vagos warehouse": (980, -1800), "Series A: Grove Street": (100, -1940), "Series A: trash truck yard": (-350, -1600),
}
SRC = {
 "gtabase-heists": {"title": "GTABase: GTA Online heists", "url": "https://gtabase.com/gta-online/jobs/heists"},
 "gtaboom-collect": {"title": "GTA Boom wiki: GTA Online collectibles and rewards", "url": "https://wiki.gtaboom.com/wiki/List_of_all_GTA_Online_collectibles_and_rewards"},
 "sk-heists": {"title": "Sportskeeda: GTA Online heists and payouts", "url": "https://sportskeeda.com/gta/a-list-gta-online-heists-much-pay"},
 "own": {"title": "Deezi GTA Secret Mapz notes (general game knowledge, written by us)", "url": "https://gtabase.com/gta-online/"},
}
H = ["gtabase-heists"]

HEISTS = [  # name, sub, place, planned at, players, year, desc, approach
 ("The Fleeca Job","classic","Fleeca, Great Ocean Highway","High-end apartment",2,2015,"Two-player tutorial heist on the Great Ocean Highway branch.",
  "One player drills while the other holds the crowd. On the way out, lose the cops in the hills toward Chumash rather than the open highway."),
 ("The Prison Break","classic","Bolingbroke Penitentiary","High-end apartment",4,2015,"Break a prisoner out of Bolingbroke.",
  "The pilot role is the hardest: keep the plane low and fast. Ground crew should stay in cover by the bus until the guard signal."),
 ("The Humane Labs Raid","classic","Humane Labs","High-end apartment",4,2015,"Steal a toxin from the lab.",
  "Use the Insurgent and Valkyrie setups well. Inside, clear corners slowly; the labs have tight sight lines."),
 ("Series A Funding","classic","Series A: Vagos warehouse","High-end apartment",4,2015,"Steal drugs from gangs around Los Santos.",
  "Setups jump between gangs; the finale is a long drive with chasers, so bring a sturdy car and keep the convoy together."),
 ("The Pacific Standard Job","classic","Pacific Standard Bank","High-end apartment",4,2015,"Rob the Pacific Standard bank in Vinewood.",
  "The hacker must be quick at the vault. The bike escape is the hard part: ride in a tight line and avoid the main roads."),
 ("The Data Breaches (Doomsday Act 1)","doomsday","Facility, Route 68","Facility",4,2017,"First act of the Doomsday Heist.",
  "Short finale; take the Deluxo or Akula if you own them for the setups."),
 ("The Bogdan Problem (Doomsday Act 2)","doomsday","Facility, Lago Zancudo","Facility",4,2017,"Second act; the finale is aboard a submarine.",
  "Inside the sub, hold the corridors in pairs; heavy armor helps."),
 ("The Doomsday Scenario (Doomsday Act 3)","doomsday","Facility, Mount Chiliad","Facility",4,2017,"Final act; the finale ends in a silo under Mount Chiliad.",
  "Bring snacks and armor. The silo's last room is tough; the hacker needs cover while the rest clear guards."),
 ("The Diamond Casino Heist","casino","Diamond Casino","Arcade (planning board in the basement)",4,2019,"Rob the vault of the Diamond Casino. Choose Silent and Sneaky, The Big Con or Aggressive.",
  "The Big Con with the Gruppe Sechs disguise and a skilled hacker is the steadiest. Scope out every entrance and access point first; they unlock better routes."),
 ("The Cayo Perico Heist","cayo","El Rubio's compound","Kosatka submarine",4,2020,"Infiltrate El Rubio's island. Can be played solo.",
  "Go in by the drainage tunnel or the main dock at night with suppressed weapons. Grab the primary target from the office vault, then gold or paintings from the compound before leaving by sea."),
 ("The Contract finale (Don't Fuck With Dre)","other","Agency, Rockford Hills","Agency",4,2021,"Recover Dr. Dre's stolen phone; the last mission ends with the big payout.",
  "The golf course mission in the middle runs long; keep a fast car ready for the finale."),
 ("The Cluckin' Bell Farm Raid","other","Cluckin' Bell farm","Phone call (Vincent)",4,2023,"Raid the Cluckin' Bell factory in Paleto Bay.",
  "Fight through the factory floor in pairs; the explosives part goes faster with two players."),
]
COLLECT = [
 ("Playing cards",54,"High Roller outfit","Across the whole map"),("Action figures (Impotent Rage and others)",100,"Superhero outfit; cash and RP for each","Across the whole map"),
 ("Signal jammers",50,"Unlocks Avi Schwartzman as a Casino Heist hacker","Rooftops and walls around the city; shoot to destroy"),
 ("Peyote plants",76,"Turn into an animal for a while","Los Santos and Blaine County"),("Movie props",10,"Space Interloper outfit; cash and RP for each","Around Los Santos; deliver to the studio"),
 ("Shipwreck treasure",1,"One a day; Frontier outfit for seven days in a row","Shipwrecks around the coast"),("Radio antennas",10,"Still Slipping Los Santos radio station","Around Los Santos"),
 ("Cayo Perico treasure chests",2,"GTA$15,000 and RP each, during the scope-out","Cayo Perico, on land and underwater"),
 ("Tuners media sticks",5,"Music EPs and a tee","Around the LS Car Meet and city"),("The Contract media sticks",3,"Unreleased songs and a hoodie","During The Contract"),
 ("LD Organics product",100,"$1,000 and RP each; a big bonus for all","Across the whole map"),("LS Tags billboards",5,"$15,000 each a day; outfit for all five","Billboards around the city, five a day"),
]
HUBS = [("Movie prop drop-off","Richards Majestic studios","Bring each movie prop here."),("LS Car Meet (media sticks)","LS Car Meet","Tuners update hub."),
        ("Cayo Perico treasure chests","Cayo Perico","Two chests spawn each scope-out, one on land and one in the water."),
        ("Signal jammer reward: Avi","Diamond Casino","Destroy all 50 to unlock the best Casino Heist hacker.")]
BUSINESSES = [
 ("facility","Facility",["Facility, Paleto Bay","Facility, Mount Chiliad","Facility, Mount Gordo","Facility, Sandy Shores","Facility, Grand Senora Desert","Facility, Route 68","Facility, Lago Zancudo","Facility, Zancudo River","Facility, Ron Alternates Wind Farm"],"Needed for the Doomsday Heist. Location only changes the drive."),
 ("agency","Agency",["Agency, Rockford Hills","Agency, Little Seoul","Agency, Vespucci Canals","Agency, Hawick"],"Needed for The Contract and security contracts."),
 ("arcade","Arcade",["Pixel Pete's arcade","Wonderama arcade","Warehouse arcade","Insert Coin arcade","Videogeddon arcade","Eight-Bit arcade"],"Needed for the Diamond Casino Heist. Pick one close to the casino to save driving."),
 ("office","CEO office",["Maze Bank Tower","Maze Bank West","Lombank West","Arcadius Business Center"],"Lets you register as a CEO for crates and vehicle cargo."),
]
CAYO = [
 ("El Rubio's office vault","El Rubio's compound","The primary target sits here in the basement-level office vault."),
 ("Main gate","Main gate","Front entrance to the compound; guarded."),("Airstrip","Airstrip","Arrival by plane. Secondary loot in the hangars."),
 ("Main dock","Main dock","Arrival by boat; loot in the warehouses."),("North dock","North dock","Quiet boat arrival on the north side."),
 ("Drainage tunnel","Drainage tunnel","Underwater entrance into the compound; needs the cutting torch."),("West beach","West beach","Quiet beach landing."),
 ("Radio tower","Radio tower","Island lookout."),("Power station","Power station","Disguise and utility spot used in prep."),
]
ACTIVITIES = [("Diamond Casino and Resort","Diamond Casino","Table games, slots, the penthouse and the Lucky Wheel."),
 ("LS Car Meet","LS Car Meet","Car club, test track, time trials and tuner contracts."),("Arena War","Maze Bank Arena","Arena War modes and workshop."),
 ("Golf","Los Santos Golf Club","Nine-hole golf with friends."),("Kortz Center","Kortz Center","Hilltop museum that shows up in several jobs."),
 ("Vinewood sign stunt","Vinewood sign","Popular stunt and photo spot."),("Del Perro Pier","Del Perro Pier","Ferris wheel and roller coaster.")]
SHOPS = [("Ammu-Nation with range","Ammu-Nation, Pillbox Hill"),("Ammu-Nation with range","Ammu-Nation, Cypress Flats"),("Benny's Original Motor Works","Benny's Original Motor Works"),
         ("Los Santos Customs","Los Santos Customs, Burton"),("Simeon's dealership","Simeon's dealership"),("Lester's garment factory","Lester's garment factory")]

def build():
    w = worlds.sa13(True)
    G = Game("gtao", w["labels"], PLACES, spread=110, seed=17)
    for i, (name, sub, place, at, n, year, desc, tip) in enumerate(HEISTS):
        G.add("heists", sub, name, place, exact=True, order=i + 1, setup=at, players=f"Up to {n}" if n > 2 else "2", unlock=f"Added {year}", desc=desc, approach=tip, src=H)
    for (name, place, desc) in HUBS:
        G.add("collectibles", "hub", name, place, exact=place in PLACES, desc=desc, src=["gtaboom-collect"])
    for (sub, kind, places, desc) in BUSINESSES:
        for p in places:
            G.add("business", sub, f"{kind}: {p.split(', ')[-1] if ', ' in p else p}", p, exact=True, desc=desc, src=["own"])
    for (name, place, desc) in CAYO:
        G.add("cayo", "poi", name, place, exact=True, area="Cayo Perico", desc=desc, src=["own"])
    for (name, place, desc) in ACTIVITIES:
        G.add("activities", "act", name, place, exact=True, desc=desc, src=["own"])
    for (name, place) in SHOPS:
        G.add("places", "shop", name, place, exact=True, desc="Weapons, mods or planning." , src=["own"])
    return G

CATS = [
 {"id": "heists", "label": "Heists", "color": "#ff2e88", "glyph": "cash",
  "subs": [{"id": "classic", "label": "Original heists (2015)"}, {"id": "doomsday", "label": "Doomsday Heist"}, {"id": "casino", "label": "Diamond Casino Heist"},
           {"id": "cayo", "label": "Cayo Perico Heist"}, {"id": "other", "label": "Other heist-style jobs"}],
  "lede": "Every GTA Online heist, where it's planned and where it hits, with our approach tips. Pins sit on the heist target or its main location.",
  "cols": [["name", "Heist"], ["setup", "Planned at"], ["players", "Players"], ["unlock", "Added"], ["area", "Target area"]]},
 {"id": "cayo", "label": "Cayo Perico", "color": "#22d3ee", "glyph": "eye", "subs": [{"id": "poi", "label": "Entry points and targets"}],
  "lede": "Entry points and key spots on El Rubio's island for the Cayo Perico Heist. Our drawing of the island is simplified.", "cols": [["name", "Spot"], ["desc", "Why it matters"]]},
 {"id": "business", "label": "Businesses and properties", "nav": "Businesses", "color": "#4d7cff", "glyph": "building",
  "subs": [{"id": "facility", "label": "Facilities"}, {"id": "agency", "label": "Agencies"}, {"id": "arcade", "label": "Arcades"}, {"id": "office", "label": "CEO offices"}],
  "lede": "Where you can buy the properties that heists and contracts need. Each type lets you pick one of these spots.", "cols": [["name", "Property"], ["sub", "Type"], ["area", "Area"], ["desc", "Why buy it"]]},
 {"id": "collectibles", "label": "Collectibles", "color": "#b6f23b", "glyph": "card", "subs": [{"id": "hub", "label": "Hand-in and reward spots"}],
  "lede": "Every GTA Online collectible set with its total and reward. Spot-by-spot pins are not in yet; the map shows the hand-in and reward spots.",
  "cols": [["name", "Spot"], ["area", "Area"], ["desc", "Notes"]],
  "tables": [{"h": "Collectible sets", "head": ["Set", "Total", "Reward", "Where"], "rows": [[a, str(b) if b > 2 else ("daily" if b == 1 else "2 per scope-out"), c, d] for a, b, c, d in COLLECT]}]},
 {"id": "activities", "label": "Activities", "color": "#ffd23f", "glyph": "flag", "subs": [{"id": "act", "label": "Activities"}],
  "lede": "Places to spend time between jobs.", "cols": [["name", "Activity"], ["area", "Where"], ["desc", "About"]]},
 {"id": "places", "label": "Shops", "color": "#ff4d4d", "glyph": "gun", "subs": [{"id": "shop", "label": "Shops and contacts"}],
  "lede": "Gun ranges, mod shops and contacts.", "cols": [["name", "Place"], ["area", "Area"], ["desc", "Notes"]]},
]
GUIDES = [
 {"id": "casino", "tab": "Casino Heist", "title": "Diamond Casino Heist: approaches", "src": ["gtabase-heists"],
  "intro": "Three ways into the Diamond Casino vault. Scope out the entrances and access points first; each one you find opens more routes on the board.",
  "blocks": [{"h": "Approaches", "table": {"head": ["Approach", "How it plays", "Our take"], "rows": [
     ["Silent and Sneaky", "Avoid guards and cameras; the vault opens quietly.", "Highest skill; best if your crew knows stealth."],
     ["The Big Con", "Walk in disguised (Gruppe Sechs, Bugstars, maintenance or Yung Ancestor).", "Steadiest for most crews."],
     ["Aggressive", "Blow the vault and fight out with heavy armor.", "Simple but loud and slow."]]}},
   {"h": "Tips", "list": ["Avi Schwartzman is the best hacker; unlock him with all 50 signal jammers.", "Diamonds are the best vault target, then gold, art, cash.",
     "Do the optional preps that cut guard counts or add disguises.", "Leave by the roof if you scoped the helipad."]}]},
 {"id": "cayo", "tab": "Cayo Perico", "title": "Cayo Perico Heist: quiet run", "src": ["gtabase-heists"],
  "intro": "The Cayo Perico Heist can be done alone. A quiet night run with the Kosatka is the usual way.",
  "blocks": [{"h": "Quiet run", "steps": ["Scope the island and mark the secondary loot (gold first).", "Do the weapons prep for suppressed weapons and the cutting torch prep.",
     "Enter at night by the drainage tunnel or main dock.", "Take the primary target from the office vault.", "Fill the bag with gold or paintings in the compound.", "Leave by the main gate or swim out and reach the sea."]},
   {"h": "Avoid", "list": ["Being spotted at the compound, which brings reinforcements and helicopters.", "Hard mode without practice; elite challenge needs speed and no deaths."]}]},
 {"id": "classic", "tab": "Original heists", "title": "The original five heists", "src": ["gtabase-heists"],
  "intro": "The 2015 heists unlock at rank 12 with a high-end apartment, starting with a call from Lester.",
  "blocks": [{"h": "Order", "steps": ["The Fleeca Job (2 players)", "The Prison Break", "The Humane Labs Raid", "Series A Funding", "The Pacific Standard Job"]},
   {"h": "Tips", "list": ["Playing all five with the same crew earns bonus challenges.", "Talk before the finale: who drives, who hacks, who covers."]}]},
]
CFG = {"id": "gtao", "title": "GTA Online", "world": "sa13o", "place": "Los Santos, Blaine County and Cayo Perico", "updated": "2026-11-29",
       "mapCredit": "Original map drawing of San Andreas and Cayo Perico, shapes and spots approximate",
       "disclaimer": "Fan-made and unofficial. The map is our own drawing, so pins mark the area, not the exact spot. GTA Online keeps changing with updates.",
       "categories": CATS, "sources": SRC, "guides": GUIDES,
       "approach": {"cat": "heists", "tab": "Best way per heist", "title": "Best way to play each heist", "src": H,
                    "lede": "Our tips for each heist and heist-style job."}}
if __name__ == "__main__":
    G = build(); G.write(CFG)
