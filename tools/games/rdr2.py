"""Red Dead Redemption 2 story content. Descriptions and tips are written in our own words."""
from common import Game
import worlds

PLACES = {
 "Brandywine Drop": (6800, 6900), "Cattail Pond": (4200, 4700), "Cotorra Springs": (4300, 5700), "Mattock Pond": (6300, 3100), "Bolger Glade": (6900, 2900),
 "Stillwater Creek": (2000, 1100), "Rio Del Lobo Rock": (600, 1600), "Six Point Cabin": (4400, 5300), "Hanging Dog Ranch": (5600, 5100),
 "Elysian Pool": (6900, 4600), "Sisika Penitentiary": (8100, 1300), "Camp, Colter": (1400, 6900), "Guarma": (9500, 700), "Wapiti Reservation": (5800, 6700),
 "Valentine station": (4650, 4520), "Saint Denis theatre": (8450, 2950), "Mount Shann": (3300, 5800), "Roanoke Valley": (7600, 6300),
}
from frontier_real import fix_places
PLACES = fix_places(PLACES)   # onto real game positions
SRC = {
 "gtabase-ms": {"title": "GTABase: RDR2 story missions", "url": "https://www.gtabase.com/red-dead-redemption-2/story-missions"},
 "ppx-walk": {"title": "PowerPyx: RDR2 walkthrough", "url": "https://www.powerpyx.com/red-dead-redemption-2-full-walkthrough-all-story-missions/"},
 "gtabase-100": {"title": "GTABase: RDR2 100% completion checklist", "url": "https://www.gtabase.com/red-dead-redemption-2/guides/red-dead-redemption-2-100-completion-guide-checklist"},
 "pcg-legend": {"title": "PCGamesN: RDR2 legendary animals", "url": "https://www.pcgamesn.com/red-dead-redemption-2/rdr2-legendary-animals-hunts"},
 "ppx-collect": {"title": "PowerPyx: RDR2 collectibles guide", "url": "https://www.powerpyx.com/red-dead-redemption-2-collectibles-guide/"},
 "own": {"title": "Deezi GTA Secret Mapz notes (general game knowledge, written by us)", "url": "https://www.gtabase.com/red-dead-redemption-2/"},
}
CH = [("c1", "Chapter 1: Colter", "Camp, Colter"), ("c2", "Chapter 2: Horseshoe Overlook", "Horseshoe Overlook"), ("c3", "Chapter 3: Clemens Point", "Clemens Point"),
      ("c4", "Chapter 4: Saint Denis", "Shady Belle"), ("c5", "Chapter 5: Guarma", "Guarma"), ("c6", "Chapter 6: Beaver Hollow", "Beaver Hollow"),
      ("e1", "Epilogue 1: Pronghorn Ranch", "Pronghorn Ranch"), ("e2", "Epilogue 2: Beecher's Hope", "Beecher's Hope")]
M = {
 "c1": ["Outlaws from the West|Dutch|Camp, Colter", "Enter, Pursued by a Memory|Dutch|", "The Aftermath of Genesis|Hosea|", "Old Friends|Dutch|",
        "Who the Hell is Leviticus Cornwall?|Dutch|Grizzlies", "Eastward Bound||"],
 "c2": ["Polite Society, Valentine Style|Dutch|Valentine", "Americans at Rest||Valentine", "Who is Not without Sin||Valentine", "Exit Pursued by a Bruised Ego|Hosea|Grizzlies",
        "The First Shall Be Last||", "Paying a Social Call|Dutch|Six Point Cabin", "A Quiet Time|Lenny|Valentine", "Blessed are the Meek?||Valentine",
        "Good, Honest, Snake Oil||Strawberry", "We Loved Once and True (I, II and III)|Mary Linton|Valentine", "Money Lending and Other Sins (I and II)|Strauss|",
        "Money Lending and Other Sins (III)|Strauss|", "The Spines of America||", "Pouring Forth Oil (I and II)||", "A Fisher of Men|Dutch|",
        "Pouring Forth Oil (III and IV)||Heartland Oil Fields", "An American Pastoral Scene||", "The Sheep and the Goats||Valentine", "A Strange Kindness||"],
 "c3": ["The New South|Dutch|Rhodes", "Further Questions of Female Suffrage||Rhodes", "Money Lending and Other Sins (IV)|Strauss|", "American Distillation||",
        "The Course of True Love (I and II)||", "The Course of True Love (III)||", "Advertising, the New American Art (I and II)||Rhodes", "Horse Flesh for Dinner||",
        "The Fine Joys of Tobacco||", "Magicians for Sport||", "Friends in Very Low Places||", "An Honest Mistake||", "Preaching Forgiveness as He Went||",
        "Sodom? Back to Gomorrah||", "Blessed are the Peacemakers|Dutch|Rhodes", "A Short Walk in a Pretty Town|Dutch|Rhodes",
        "Blood Feuds, Ancient and Modern|Dutch|Braithwaite Manor", "The Battle of Shady Belle|Dutch|Shady Belle"],
 "c4": ["The Joys of Civilization||Saint Denis", "Angelo Bronte, a Man of Honor|Dutch|Saint Denis", "Help a Brother Out||Saint Denis", "Brothers and Sisters, One and All||Saint Denis",
        "Fatherhood and Other Dreams (I and II)||", "Money Lending and Other Sins (V)|Strauss|", "The Gilded Cage|Dutch|Saint Denis", "No, No and Thrice, No||Saint Denis",
        "American Fathers (I and II)||", "A Fine Night of Debauchery||Saint Denis", "High and Low Finance||", "Horsemen, Apocalypses||",
        "Urban Pleasures||Saint Denis", "Country Pursuits||Lagras", "Revenge is a Dish Best Eaten|Dutch|Saint Denis", "Banking, the Old American Art|Dutch|Saint Denis"],
 "c5": ["Welcome to the New World||Guarma", "Savagery Unleashed||Guarma", "A Kind and Benevolent Despot||Guarma", "Hell Hath No Fury||Guarma",
        "Paradise Mercifully Departed||Guarma", "Dear Uncle Tacitus||Lagras", "Fleeting Joy||Sisika Penitentiary", "A Fork in the Road||Beaver Hollow", "That's Murfree Country||Beaver Hollow"],
 "c6": ["Icarus and Friends||", "Visiting Hours||", "Just a Social Call||", "Do Not Seek Absolution (I)||", "Do Not Seek Absolution (II)||", "Of Men and Angels|Charles|Wapiti Reservation",
        "The Course of True Love (IV and V)||", "Money Lending and Other Sins (VI and VII)|Strauss|", "The Delights of Van Horn||Van Horn Trading Post", "The Bridge to Nowhere||",
        "A Rage Unleashed||Annesburg", "Archeology for Beginners||", "Honor, Amongst Thieves||", "The Fine Art of Conversation||", "Goodbye, Dear Friend||",
        "Mrs. Sadie Adler, Widow (I and II)|Sadie|", "Favored Sons|Charles|Wapiti Reservation", "The King's Son|Charles|Wapiti Reservation", "My Last Boy||",
        "Our Best Selves||", "Red Dead Redemption||Roanoke Ridge"],
 "e1": ["The Wheel||Pronghorn Ranch", "Simple Pleasures||Pronghorn Ranch", "Farming, for Beginners||Pronghorn Ranch", "Fatherhood, for Beginners||Pronghorn Ranch",
        "Old Habits||Pronghorn Ranch", "Jim Milton Rides, Again?||", "Fatherhood, for Idiots||", "Motherhood||", "Gainful Employment||", "The Landowning Classes||"],
 "e2": ["Bare Knuckle Friendships||Beecher's Hope", "Home Improvement for Beginners||Beecher's Hope", "An Honest Day's Labors||Beecher's Hope", "The Tool Box||Beecher's Hope",
        "A New Jerusalem||Beecher's Hope", "A Quick Favor for an Old Friend||", "Uncle's Bad Day||Beecher's Hope", "Trying Again||", "A Really Big Bastard||Beecher's Hope",
        "A New Future Imagined||Beecher's Hope", "American Venom||Mount Hagen"],
}
CHOICE = {"Red Dead Redemption": "At the end, Arthur either helps John get away or goes back for the gang's money. Helping John with high honor gives the most peaceful ending; the money route and low honor end in a fight with Micah. Make a save before it.",
          "Preaching Forgiveness as He Went": "Several conversations here move Arthur's honor; kindness pays off by the ending.",
          "American Venom": "The last mission of the epilogue. Expect a long shootout at Micah's mountain hideout; bring tonics and a lot of ammo."}
def tip(name, ch):
    if ch == "c5": return "Guarma has few supplies. Pick up every gun and keep cover; Dead Eye on the big fights."
    if "Money Lending" in name: return "Strauss's debt jobs: a little intimidation works, killing the debtor costs honor."
    if ch in ("e1", "e2"): return "John has his own Dead Eye and health; upgrade them before the last epilogue missions."
    if any(w in name for w in ("Battle", "Bank", "Rage", "Venom", "Bridge", "Bronte", "Blood Feuds")): return "Big shootout. Eat and use tonics first, keep Dead Eye full and fight from cover."
    return "Arrive with full cores; your horse's bonding level helps on any chase. Stay in your lane in convoy rides to keep the gold medal goals."
ANIMALS = [("Legendary Bharati Grizzly Bear","O'Creagh's Run"),("Legendary Beaver","Van Horn Trading Post"),("Legendary Moose","Brandywine Drop"),("Legendary Bighorn Ram","Cattail Pond"),
 ("Legendary Elk","Fort Wallace"),("Legendary Wolf","Cotorra Springs"),("Legendary White Bison","Lake Isabella"),("Legendary Buck","Big Valley"),("Legendary Boar","Bluewater Marsh"),
 ("Legendary Coyote","Scarlett Meadows"),("Legendary Fox","Mattock Pond"),("Legendary Bullgator","Lagras"),("Legendary Panther","Bolger Glade"),("Legendary Tatanka Bison","Stillwater Creek"),
 ("Legendary Pronghorn","Rio Del Lobo Rock"),("Legendary Cougar","Gaptooth Ridge")]
STRANGERS = [("Smoking and Other Hobbies","Phineas T. Ramsbottom","Valentine","Cigarette card sets."),("Geology for Beginners","Francis Sinclair","Big Valley","Ten rock carvings."),
 ("A Test of Faith","Deborah MacGuiness","The Heartlands","Thirty dinosaur bones."),("A Fisher of Fish","Jeremy Gill","Flat Iron Lake","Thirteen legendary fish."),
 ("Duchesses and Other Animals","Algernon Wasp","Saint Denis","Exotic plants and feathers."),("The Artist's Way","Charles Chatenay","Saint Denis",""),
 ("The Mercies of Knowledge","Marko Dragic","Saint Denis",""),("The Widow","Charlotte Balfour","Roanoke Ridge",""),("The Veteran","Hamish Sinclair","O'Creagh's Run",""),
 ("Arcadia for Amateurs","Albert Mason","Cumberland Forest","Help a wildlife photographer."),("American Dreams","A trail of letters","Lemoyne","Hunt down a killer."),
 ("The Noblest of Men, and a Woman","Jimmy Brooks","Valentine","Track down four famous gunslingers."),("He's British, of Course","Nigel","Valentine","The search for Gavin."),
 ("The Smell of the Grease Paint","Performers for the theatre","Saint Denis theatre","")]
COLLECT = [("Dinosaur bones",30,"Deborah MacGuiness","Map-wide; she pays when you find them"),("Rock carvings",10,"Francis Sinclair","Mountains and canyons"),
 ("Legendary fish",13,"Jeremy Gill","Lakes and rivers"),("Dreamcatchers",20,"Hidden reward from the set","Hanging in trees"),("Cigarette cards",144,"Phineas T. Ramsbottom (one 12-card set needed for 100%)","In cigarette packs and on the ground"),
 ("Graves",9,"Story-related","Visit after the story"),("Exotics",1,"Algernon Wasp","Plants, eggs and feathers for each request"),("Hunting requests",1,"Mrs. Hobbs","Posters at train stations")]
HUBS = [("Deborah MacGuiness (dinosaur bones)","The Heartlands"),("Francis Sinclair (rock carvings)","Big Valley"),("Jeremy Gill (legendary fish)","Flat Iron Lake"),
        ("Algernon Wasp (exotics)","Saint Denis"),("Mrs. Hobbs hunting requests","Valentine station"),("Phineas T. Ramsbottom (cigarette cards)","Valentine")]
HIDEOUTS = [("Six Point Cabin","Six Point Cabin","Cleared in Chapter 2."),("Shady Belle","Shady Belle","Cleared in Chapter 3; then a camp."),("Beaver Hollow","Beaver Hollow","Cleared in Chapter 5; then a camp."),
            ("Hanging Dog Ranch","Hanging Dog Ranch","Cleared in Chapter 6."),("Thieves' Landing","Thieves' Landing","After the story."),("Fort Mercer","Fort Mercer","After the story.")]
SECRETS = [("Vampire","Saint Denis","Walk the back alleys late at night and follow the bodies."),("Ghost train","Bayou Nwa","Late at night a phantom train runs near the swamp."),
 ("Ghost of Agnes Dowd","Bayou Nwa","A ghostly woman in the swamp after dark."),("The Night Folk","Bayou Nwa","Strange swamp dwellers who ambush riders at night."),
 ("Strange statues puzzle","Roanoke Ridge","A cave full of statues of famous faces."),("UFO cult house","Roanoke Valley","An abandoned house tied to a UFO sighting.")]
CAMPS = [("Colter camp","Camp, Colter","Chapter 1."),("Horseshoe Overlook camp","Horseshoe Overlook","Chapter 2."),("Clemens Point camp","Clemens Point","Chapter 3."),
         ("Shady Belle camp","Shady Belle","Chapter 4."),("Beaver Hollow camp","Beaver Hollow","Chapter 6."),("Pronghorn Ranch","Pronghorn Ranch","Epilogue 1."),("Beecher's Hope","Beecher's Hope","Epilogue 2, John's home.")]
TOWNS = ["Valentine","Strawberry","Blackwater","Rhodes","Saint Denis","Annesburg","Van Horn Trading Post","Armadillo","Tumbleweed","Emerald Ranch","Lagras"]

def build():
    w = worlds.frontier("rdr2")
    G = Game("rdr2", w["labels"], PLACES, spread=90, seed=23)
    n = 0
    for cid, cname, camp in CH:
        for row in M[cid]:
            name, giver, place = row.split("|"); n += 1
            p = place or camp
            G.add("missions", cid, name, p, exact=bool(place) and p in PLACES, order=n, num=str(n), chapter=cname, who="John" if cid in ("e1", "e2") else "Arthur",
                  giver=giver, approach=tip(name, cid), choices=CHOICE.get(name), src=["gtabase-ms", "ppx-walk"],
                  areaNote="start spot is approximate" if not place else "")
    for (name, place) in ANIMALS:
        G.add("legendary", "animal", name, place, exact=place in PLACES, desc="Use Eagle Eye on the clues. Some only appear after their mission or chapter.", src=["pcg-legend"])
    for (name, giver, place, desc) in STRANGERS:
        G.add("side", "stranger", name, place, exact=place in PLACES, giver=giver, desc=desc, src=["ppx-collect", "own"], areaNote="start spot is approximate")
    for (name, place) in HUBS:
        G.add("collectibles", "hub", name, place, exact=place in PLACES, desc="Hand in or report finds here.", src=["gtabase-100"])
    for (name, place, desc) in HIDEOUTS:
        G.add("hideouts", "hideout", name, place, exact=True, desc=desc, src=["gtabase-100"])
    for (name, place, desc) in SECRETS:
        G.add("secrets", "egg", name, place, exact=place in PLACES, desc=desc, src=["own"])
    for (name, place, desc) in CAMPS:
        G.add("places", "camp", name, place, exact=True, desc=desc, src=["own"])
    for t in TOWNS:
        G.add("places", "town", t, t, exact=True, desc="General store, gunsmith or doctor, and a train or post office in most towns.", src=["own"])
    return G

CATS = [
 {"id": "missions", "label": "Story missions", "nav": "Missions", "color": "#ff2e88", "glyph": "star", "subs": [{"id": c, "label": l} for c, l, _ in CH],
  "lede": "Every story mission in order across six chapters and the epilogue. Pins sit in the area where each chapter is based unless the mission's town is known.",
  "cols": [["num", "#"], ["name", "Mission"], ["chapter", "Chapter"], ["giver", "Given by"], ["area", "Starts in"]]},
 {"id": "side", "label": "Stranger missions", "nav": "Strangers", "color": "#ff8a3d", "glyph": "quest", "subs": [{"id": "stranger", "label": "Strangers"}],
  "lede": "Stranger strands we could place. 100% needs any 10 stranger missions.", "cols": [["name", "Strand"], ["giver", "Stranger"], ["area", "Starts in"], ["desc", "About"]]},
 {"id": "legendary", "label": "Legendary animals", "nav": "Legendary", "color": "#ffd23f", "glyph": "flag", "subs": [{"id": "animal", "label": "Legendary animals"}],
  "lede": "All 16 legendary animals and where to find them. Three only appear in the epilogue in New Austin.", "cols": [["name", "Animal"], ["area", "Where"], ["desc", "Notes"]]},
 {"id": "collectibles", "label": "Collectibles", "color": "#22d3ee", "glyph": "card", "subs": [{"id": "hub", "label": "Collectors and hand-ins"}],
  "lede": "Every collectible set with its total and who pays for it. The map shows each collector; per-item pins are not in yet.", "cols": [["name", "Collector"], ["area", "Where"]],
  "tables": [{"h": "Collectible sets", "head": ["Set", "Total", "Collector or reward", "Where to look"], "rows": [[a, str(b) if b > 1 else "per request", c, d] for a, b, c, d in COLLECT]}]},
 {"id": "hideouts", "label": "Gang hideouts", "nav": "Hideouts", "color": "#ff4d4d", "glyph": "gun", "subs": [{"id": "hideout", "label": "Hideouts"}],
  "lede": "The six gang hideouts that count for 100%.", "cols": [["name", "Hideout"], ["area", "Where"], ["desc", "When"]]},
 {"id": "secrets", "label": "Secrets and mysteries", "nav": "Secrets", "color": "#b6f23b", "glyph": "eye", "subs": [{"id": "egg", "label": "Secrets"}],
  "lede": "Ghost stories and strange finds around the frontier.", "cols": [["name", "Secret"], ["area", "Where"], ["desc", "What it is"]]},
 {"id": "places", "label": "Camps and towns", "nav": "Places", "color": "#c084fc", "glyph": "home", "subs": [{"id": "camp", "label": "Gang camps"}, {"id": "town", "label": "Towns"}],
  "lede": "Where the gang lives in each chapter, and the main towns.", "cols": [["name", "Place"], ["sub", "Type"], ["area", "Area"], ["desc", "Notes"]]},
]
GUIDES = [
 {"id": "endings", "tab": "Endings", "title": "Honor and the endings", "src": ["ppx-walk", "gtabase-ms"],
  "intro": "Arthur's honor and one choice in the last chapter decide how his story ends. The epilogue then plays out the same way.",
  "blocks": [{"h": "The final choice", "table": {"head": ["Choice", "Honor", "How it ends"], "rows": [
     ["Help John", "High", "The calmest ending for Arthur."], ["Help John", "Low", "A confrontation with Micah."],
     ["Go back for the money", "High", "Arthur fights Micah."], ["Go back for the money", "Low", "The darkest ending."]]}},
   {"h": "Raise honor", "list": ["Help strangers in random encounters.", "Greet people and defuse fights.", "Donate to the camp box.", "Spare enemies who surrender.", "Release fish you don't need."]},
   {"h": "Lose honor", "list": ["Killing innocents or lawmen.", "Robbing and stealing horses.", "Hogtying and leaving people in danger."]},
   {"h": "Tip", "p": "Save before the last mission of Chapter 6 so you can see the other endings."}]},
 {"id": "completion", "tab": "100% checklist", "title": "100% completion checklist", "src": ["gtabase-100"],
  "intro": "What the game counts for 100%.",
  "blocks": [{"h": "What counts", "table": {"head": ["Group", "What you need"], "rows": [
     ["Missions and events", "Every main story mission, 10 strangers, 5 bounties, 25 chance encounters, 1 ambush, 6 hideouts"],
     ["Collectibles", "1 point of interest, 9 graves, 1 card set, 30 dinosaur bones, 13 legendary fish, all exotics, 10 rock carvings, hunting requests, 1 treasure chain, 20 dreamcatchers"],
     ["Compendium", "50 animals, 10 fish, 10 equipment, all 6 gangs, 10 horse breeds, 20 plants, 48 weapons"],
     ["Player tasks", "Max cores, max bond with one horse, all 90 challenges"],
     ["Miscellaneous", "5 shacks, 5 legendary animals, 4 table games, 5 ranters, a bath, a show, a theatre, 6 recipes, 4 robbery types"]]}},
   {"h": "Reward", "p": "Reaching 100% unlocks a short secret scene."}]},
 {"id": "hunting", "tab": "Hunting", "title": "Legendary hunting tips", "src": ["pcg-legend"],
  "intro": "Legendary hunts start after Exit Pursued by a Bruised Ego in Chapter 2.",
  "blocks": [{"h": "Tips", "list": ["Read the clues with Eagle Eye and follow the trail slowly.", "Use the right weapon: a rifle with high-velocity ammo for big animals, a bow for smaller ones.",
     "Take the pelt to the trapper to unlock unique outfits.", "The panther needs Master Hunter rank 9; three animals only appear in the epilogue."]}]},
]
CFG = {"id": "rdr2", "title": "RDR 2", "world": "frontier99", "place": "the frontier, 1899", "updated": "2026-11-29",
       "mapCredit": "Map: our drawing on real roads and towns from the RDR2 Collectors Map (jeanropke and contributors, public domain)",
       "disclaimer": "Fan-made and unofficial. The map is our own drawing, so pins mark the area, not the exact spot. Descriptions are in our own words.",
       "categories": CATS, "sources": SRC, "guides": GUIDES,
       "approach": {"cat": "missions", "tab": "Best way per mission", "title": "Best way to play each mission", "src": ["gtabase-ms"],
                    "lede": "Short tips for every story mission, grouped by chapter. They are general advice by mission type, not full walkthroughs."}}
if __name__ == "__main__":
    G = build(); G.write(CFG)
