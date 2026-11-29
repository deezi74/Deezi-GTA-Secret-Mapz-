#!/usr/bin/env python3
"""Builds data/*.json from the content files in tools/. Run: python3 tools/build.py
Needs research/gtadb_anchors.json (python3 tools/gtadb_import.py <gtadb checkout>).
Coordinates are GTA VI game metres (x east, y north), the same system as GTADB's map tiles."""
import json, os, re, sys, hashlib, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import geo, content_missions as CM, content_side as CS, content_items as CI
DATA = os.path.join(ROOT, "data"); os.makedirs(DATA, exist_ok=True)
ANCH, G = geo.load()
NAMES = sorted(ANCH, key=len, reverse=True)
def resolve(area, extra=""):
    """Best anchor for an entry: a named GTADB spot mentioned in its spot/name text first, then its area string."""
    txt = (extra or "").lower()
    if txt:
        for k in NAMES:
            if ANCH[k][2] == "spot" and len(k) > 7 and re.search(r"\b" + re.escape(k) + r"\b", txt): return ANCH[k] + (k,)
    if not area: return None
    a = area.lower().strip()
    cands = [a] + [s.strip() for s in re.split(r"[/(),;]| - ", a) if s.strip()]
    for c in cands:
        c2 = re.sub(r"^(north|south|east|west|central|north-east|north-west|south-east|south-west|northern|southern|eastern|western)[- ]+", "", c)
        for k in (c, c2):
            if k in ANCH: return ANCH[k] + (k,)
    for k in NAMES:
        if len(k) > 4 and re.search(r"\b" + re.escape(k) + r"\b", a): return ANCH[k] + (k,)
    return None
def jitter(key, r):
    h = hashlib.md5(key.encode()).digest()
    ang = h[0] / 255 * 2 * math.pi; d = (0.3 + 0.7 * h[1] / 255) * r
    return round(math.cos(ang) * d, 1), round(math.sin(ang) * d, 1)
unplaced = []
PREC = {"spot": "Exact spot (matched to a named GTADB landmark)", "area": "Somewhere in this district or town", "estimate": "Estimated position"}
def place(item, area, fallback=None):
    r = resolve(area, (item.get("spot") or "") + " " + item["name"]) or (resolve(fallback) if fallback else None)
    if not r:
        unplaced.append(area); r = ANCH["vice city"] + ("vice city",); item["areaUnknown"] = True
    x, y, kind, n, name = r
    rad = 6 if kind == "spot" else (min(700, 120 + 28 * math.sqrt(n)) if kind == "area" else 250)
    dx, dy = jitter(item["id"], rad)
    item["x"], item["y"] = round(x + dx, 1), round(y + dy, 1)
    item["prec"] = "spot" if kind == "spot" else ("estimate" if kind == "estimate" or item.get("areaUnknown") else "area")
    item["anchor"] = name
    return item
def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]
SRC = {
 "pcg-missions":("PC Gamer: GTA 6 mission list","https://www.pcgamer.com/games/grand-theft-auto/gta-6-mission-list/"),
 "thegamer-missions":("TheGamer: complete story mission list","https://www.thegamer.com/grand-theft-auto-all-story-missions-list-guide/"),
 "powerpyx-sf":("PowerPyx: all Strangers & Freaks","https://www.powerpyx.com/gta-6-all-strangers-freaks-side-missions/"),
 "outputlag-side":("Output Lag: side missions and Strangers & Freaks","https://outputlag.com/guides/gta-6-side-missions-strangers-freaks/"),
 "screenrant-weapons":("ScreenRant: unique weapons","https://screenrant.com/gta-6-unique-weapons-locations/"),
 "keengamer-weapons":("KeenGamer: all weapons","https://www.keengamer.com/articles/guides/gta-6-all-weapons-list-and-how-to-get-them/"),
 "gamehaus-weapons":("The Game Haus: unique weapons","https://thegamehaus.com/gta-6/all-gta-6-unique-weapons-locations-how-to-find-them/2026/11/23/"),
 "metaforge-vehicles":("MetaForge: standout vehicles","https://metaforge.app/gta-6/gta-6-standout-vehicles-locations"),
 "gtaculture-cars":("GTA Culture: rare cars","https://gtaculture.com/guides/gta-6-rare-cars-locations"),
 "biglead-collect":("The Big Lead: collectibles guide","https://www.thebiglead.com/gta-6-collectibles-guide-cards-styles-meteorite-chunks-landmark-scans/"),
 "gta6cm-collect":("GTA6 Collectibles Map: every set","https://gta6collectiblesmap.com/collectibles"),
 "gameleap-collect":("GameLeap: collectibles and 100%","https://www.gameleap.com/articles/gta-6-all-collectibles-and-what-you-need-for-100-completion"),
 "metaforge-heists":("MetaForge: robberies and heists","https://metaforge.app/gta-6/gta-6-robberies-heists-guide"),
 "leonidaverse-heists":("Leonida Verse: heists","https://leonidaverse.com/en/codex/gta-6-heists"),
 "gtabase-endings":("GTABase: all endings explained","https://www.gtabase.com/gta-6/articles/gta-6-endings-explained"),
 "metaforge-endings":("MetaForge: every ending","https://metaforge.app/gta-6/gta-6-endings-how-to-get-every-ending"),
 "beebom-endings":("Beebom: endings","https://beebom.com/gta-6-endings/"),
 "pcg-profile":("PC Gamer: criminal profile","https://www.pcgamer.com/games/grand-theft-auto/gta-6-criminal-profile-honor-system-explained/"),
 "gamerant-profile":("Game Rant: criminal profile","https://gamerant.com/gta-6-criminal-profile-system-explained/"),
 "thegta6map-eggs":("thegta6map: easter eggs and secrets","https://thegta6map.com/articles/gta-6-easter-eggs-secrets"),
 "mobalytics-map":("Mobalytics: regions of Leonida","https://mobalytics.gg/gamebase/guides/grand-theft-auto-6-interactive-map"),
 "alcasthq-map":("AlcastHQ: Leonida map","https://alcasthq.com/gta-6-map/"),
 "gta6game-leonida":("gta6-game.org: Leonida guide","https://gta6-game.org/leonida/"),
 "gtadb":("GTADB community map (CC BY 4.0)","https://github.com/rolux/gtadb.org"),
}
items = {}
def add(cat, sub, name, area, desc="", **kw):
    iid = f"{cat}-{slug(name)}"
    n=2
    while iid in items: iid=f"{cat}-{slug(name)}-{n}"; n+=1
    it = {"id":iid,"cat":cat,"sub":sub,"name":name,"area":area,"desc":desc}
    it.update({k:v for k,v in kw.items() if v not in (None,"")})
    place(it, area, kw.pop("fallback",None) if "fallback" in kw else None)
    it.pop("fallback",None)
    items[iid] = it; return it
# ---- story missions
order = 0
for ch,name,who,area,stated,typ,summ in CM.M:
    order += 1
    add("missions", f"ch{ch}", name, area, summ, chapter=f"Chapter {ch}: {CM.CHAPTERS[ch]}", order=order,
        who=who, type=typ, approach=CM.APPROACH[typ], choices=CM.CHOICES.get(name),
        areaNote=("Area named by sources" if stated else "Start area estimated from the chapter and summary"),
        src=["pcg-missions","thegamer-missions"])
# ---- side missions
for q,part,name,area,unlock,summ,reward,sf in CS.S:
    add("side", "sf" if sf=="yes" else ("other" if sf=="no" else "unconfirmed"), f"{q}: {name}" if part==1 and False else name, area, summ,
        questline=q, part=part, unlock=unlock, reward=reward,
        sfNote={"yes":"Counts toward Strangers & Freaks","no":"Does not count toward Strangers & Freaks","?":"Sources disagree on whether it counts toward Strangers & Freaks"}[sf],
        src=["powerpyx-sf","outputlag-side"])
for name,area,summ,reward in CS.A:
    add("activities","activity",name,area,summ,reward=reward,src=["outputlag-side"])
# ---- weapons
for name,base,area,spot,how in CI.UNIQUE:
    sub = "unique-buy" if re.search(r"\bBuy\b", how) else ("unique-mission" if re.search(r"[Mm]ission|Missable|reward",how) else "unique-free")
    add("weapons", sub, name, area, f"Unique {base}. {spot}.", base=base, spot=spot, how=how,
        missable=("Yes" if "issable" in how else None), src=["screenrant-weapons","keengamer-weapons","gamehaus-weapons"])
for name,area in CI.STORES:
    add("weapons","store",name,area,"Gun store. Expanded stores carry the full range.",src=["keengamer-weapons"])
# ---- vehicles
for name,cls,area,spot,cond,val in CI.V:
    add("vehicles", cls, name, area, spot, spot=spot, how=cond or "No conditions listed", value=val,
        src=["metaforge-vehicles","gtaculture-cars"])
# ---- robberies / heists
ROB = [
 ("Lombank Bayside","bank","Bayside","Small bank, one of the top three: about $15k to $45k. Needs the Dye Pack Jammer to fence marked bills."),
 ("Lombank Ocean Beach (small bank)","bank","Ocean Beach","Small bank, one of the top three: about $15k to $45k."),
 ("Druthers State Bank","bank","Ambrosia","Small bank in Leonard County, one of the top three: about $15k to $45k."),
 ("Lombank Downtown vault","vault","Downtown","Large vault: about $135k to $205k. Follow an armored van; the vault opens while the guard carries cash in. Instant 4 stars."),
 ("Lombank Ocean Beach vault","vault","Ocean Beach","Large vault: about $135k to $205k. Same van method."),
 ("Little Cuba Payday Loan store","payday","Little Cuba","Best payday loan store, up to about $25k. Gun on the teller, then the back-room safe."),
 ("Vice City jewelry stores","jewelry","Ocean Beach","Best jewelry stores are in Vice City: $14k to $25k. Threaten staff, kill the back-room security, smash cases, crack the safe."),
 ("Hamlet Pawn Shop","pawn","Hamlet","Pawn shop robbery ($1k to $12k) from Chapter 2."),
 ("Zenon's Pawn Shop","pawn","La Perle","Pawn shop; also sells the Backdoor Hobo."),
 ("Pawn & Gun","pawn","Port Gellhorn","Pawn shop in Port Gellhorn."),
]
for name,sub,area,desc in ROB:
    add("robberies",sub,name,area,desc,src=["metaforge-heists"])
GANGOPS = [("Leonida Carrier Warehouse","Balsero","Unknown gang","GRX 556, Gunrunner Kamacho"),
 ("Wetman Bay fishing shacks","Wetman Bay","Kingfishers","Kingfishers W-22"),("Bikers' hideout","Ambrosia","Final Chapter","Ride Free H&L .38"),
 ("Kingpin Bowling","Port Gellhorn","Kolt & Associates","Gutterball Moreland 850"),("La Cascara Motel","La Cascara Motel","Kolt & Associates","Scrapper VF5C, Firebug Dominator"),
 ("Sunrise RV Park","Cottonmouth Lake","Kingfishers","Kingfishers Akulus"),("Ocean Beach Lab","Ocean Beach","Unknown gang","Zodiac Nipper .38"),
 ("Kamar Devon Community Center","Southside","PTT Youngin$","PTT Youngin$ K17"),("Weed grow by Lake Tallaloko","Lake Tallaloko","Marabunta Grande / M7","Marabunta Grande Type 9, Verdant Buccaneer"),
 ("Industrial weed grow","North Mariana County","Unknown gang","Chronic Vatra, Cultivator Sandking"),("June Warehouse","Port Gellhorn","Kolt & Associates","Kolt & Associates Vatra, Truth & Justice Caracara"),
 ("Parlor Apartments","Rockridge","San4San","San4San Gorse 425"),("Hog Stars Garage","Ambrosia","Final Chapter","Final Chapter Shortstraw, Devil's Rope Gauntlet"),
 ("Farm Fix meth lab","Belville","Final Chapter","Throttler Verro, Searing Zombie Bobber"),("Irons Building Supply","Ambrosia","Final Chapter","Final Chapter KVGA-12"),
 ("Kolt & Associates stash house","Port Gellhorn","Kolt & Associates","Kolt & Associates 556"),("Brooks Boatworks","Port Gellhorn","Kolt & Associates","Clunker 556, Smuggler Caracara"),
 ("La Perle Trap House","La Perle","San4San","Chromium W-10, Charred Toros"),("Saber Shipping Yard","Little Cuba","Guardia Brothers","The Guardian ES18, Cherry Bomb Chino"),
 ("Casa Guardia","Little Cuba","Guardia Brothers","Nightlight Schafer"),("Janjak's Garage","La Perle","San4San","Pink Gin Tulip"),
 ("Sound4Sound Studio","Stockyard","San4San","San4San K17, Bourbon Windsor"),("Slator Towing Inc","Salton","Unknown gang","Bloodbath Phoenix"),
 ("Chatfield Storage & Logistics","Waxman Island","Unknown gang","Quarter Mile ES9, Purple Drank Emerus"),("Vespucci Mansion","Vespucci Island","Unknown gang","Royal Ruby Emerus"),
 ("Krystal Inc. Electronics","Southside","PTT Youngin$","Tropical Manchez"),("The Thirsty Wolf","Belville","Final Chapter","Monarch Avarus"),
 ("M7 Nova Auto junkyard","Hamlet","M7","Teniente Manana")]
for name,area,gang,loot in GANGOPS:
    add("robberies","gangop",name,area,f"Gang illegal operation ({gang}). Grab every key valuable (unique weapon, luxury watch, cash safe) for it to count. Operations respawn after a while.",gang=gang,loot=loot,src=["metaforge-heists","screenrant-weapons","metaforge-vehicles"])
FENCES = [("Brian and Donnie","Key Lento","Chapter 1 only. South of Key Lento."),("Dunk","Port Gellhorn","Chapter 2+. Narcotics and jewelry, low rates."),
 ("Moses","Port Gellhorn","Chapter 2+. Stolen cars without trackers (Watkins Auto Parts)."),("Tyrone","La Perle","Chapter 3+. Narcotics."),
 ("Yasmani","Little Cuba","Chapter 3+. Jewelry and marked bills. Sells armored van tips for $10,000."),("Randy","Balsero","Chapter 3+. High-end cars with advanced trackers (west Vice City garage).")]
for name,area,desc in FENCES: add("robberies","fence",f"Fence: {name}",area,desc,src=["metaforge-heists"])
# ---- secrets & easter eggs
SEC = [
 ("Easter egg nest","egg","Downtown","Top of Vice City's tallest TV tower. A long climb; throw a painted egg off for a cutscene."),
 ("Skunk Ape","secret","Cottonmouth Lake","Swamps south of Cottonmouth Lake. Track it with Focus; Kirk's strand starts from a flyer."),
 ("UFO abduction","secret","Starlet Motel","Dirt road east of Port Gellhorn near the Starlet Motel, about 2 to 4 a.m. in Chapter 2. Hidden trophy: The Truth Is Out There."),
 ("Dexter's apartment","egg","Washington Island","Round stair-tower apartment block. Door is locked; a nod only."),
 ("San Andreas house","egg","Belville","Matches a San Andreas remaster photo; garage board calls Leonida a simulation."),
 ("Portal to 2002 Vice City","secret","Turtle Head Power Station","Visit the 12 power substations (their letters spell a cheat), then take the night portal at Turtle Head Power Station. Reward: Tommy's shirt and bike."),
 ("Key Lento radio tower","secret","Key Lento","Starting point of the portal puzzle; the SM-69 sniper sits up here in Chapter 1."),
 ("Vercetti Estate","egg","Starfish Island","Vercetti nods; the Hawk & Little Morgan revolver pattern. Position guessed."),
 ("Michael's boat","egg","Jason's house","A Marquis moored outside Jason's first home; its GPS points to Los Santos."),
 ("Furverts encounter","secret","Crosstown","Free a man in a fox suit from a random night police standoff to meet the Furverts (Furry DW-9)."),
 ("Free guns and a tank","secret","Mile Zero Air Station","Military base open from Chapter 1. Expect 3+ stars."),
 ("Painted tunnel wall","egg","Vice Decor District","Highway access road mural."),
 ("Killer clown elevator","egg","Vice Beach","Ride the high-rise lift in western Vice Beach late at night."),
 ("Mario and Luigi caps","egg","Lawton Co. paper mill","In the paper mill ruins, Lummox County."),
 ("Hyde Island hunt","secret","Hyde Island","Manhunt-style hunt on the island in the Moreau River."),
 ("Silent Hill hotel","egg","Crosstown","Marbelle Hotel, southern Crosstown."),
 ("Crab research outpost","secret","Pelican Valley","Computer and safe puzzle (safe 0072, door 0212). Reward: Crabshack VF5."),
 ("Meteor site","secret","Mount Kalaga","Campsite next to a crashed meteor. Scan space debris across the state with WAiNK for a cheat."),
 ("Paul Walker tribute car","egg","Vespucci Island","Green Maibatsu Penumbra in the villa garage, with a Toy Story joke in the trunk."),
 ("Cool Dog's island","secret","Zephyr Islands","Get stranded at sea on a jet ski; a goggled dog takes you to an island and digs up cash. Position guessed."),
 ("Scarface motel room","egg","Ocean Beach","Bloodstained room at the Sunlite Motel. Reward: Little Friend W-10."),
 ("Cocaine flamingos cheat","secret","Vice Beach","Destroy 50 lawn flamingos for the inflatable flamingo cheat (after the story)."),
 ("Arthur Morgan's hat","egg","Port Gellhorn","At a yard sale."),
 ("Bonanza Giant","egg","Bonanza","A giant statue on a forested hill holding the Midsummer Erode bike."),
 ("Circles of Hell","secret","Port Gellhorn","House on Gellhorn Ave with a secret boss fight (Hellspawn Comshot 12)."),
 ("President Russo's bunker","secret","Sharktooth Island","Bunker with a safe (Russo's 1922). Position guessed."),
 ("Brainwashing Program bunker","secret","North Mariana County","Hidden bunker program (Brainwasher 1922)."),
 ("Spy boat wreck","secret","Permit Keys","Puzzle on a wrecked spy boat (Assassin Nipper .38)."),
]
for name,sub,area,desc in SEC: add("secrets",sub,name,area,desc,src=["thegta6map-eggs"])
# ---- places
PL = [("Jason's house","safehouse","Jason's house","Jason's home in the Keys. Chapter 1 base; meditation balcony; repairs raise the relationship."),
 ("Starlet Motel","safehouse","Starlet Motel","Chapter 2 base in Port Gellhorn (from the mission list)."),
 ("Ocean Beach base","safehouse","Ocean Beach","Chapter 4 base of operations (from the mission Ocean Beach)."),
 ("VCIA airport","landmark","VCIA","Vice City International Airport. Airport heist and the chimp sanctuary nearby."),
 ("Mile Zero Air Station","landmark","Mile Zero Air Station","Military air station at the southern tip. Lazer jet and Rhino tank."),
 ("Sundown Airfield","landmark","Sundown Airfield","Pilot Pete's airfield."),("Southpoint Airfield","landmark","Southpoint Airfield","Airfield in Mariana County."),
 ("Wild Hog Airfield","landmark","Wild Hog Airfield","Airfield in Kelly County."),("Gellhorn International Raceway","landmark","Gellhorn International Raceway","Motorsport circuit."),
 ("Leonida State Prison","landmark","Leonida State Prison","State prison in Kelly County."),("Bocamar Bridge","landmark","Bocamar Bridge","Big bridge near Port Gellhorn."),
 ("Vice Museum of Art","landmark","Washington Beach","Art museum (Valiant Tempesta in the courtyard)."),("Evergreen Mall","landmark","Evergreen Mall","Mall in Waning Sands."),
 ("Brian's Boat Works & Marina","landmark","Brian's Boat Works","Marina on Key Lento."),("Rusty Anchor","landmark","Rusty Anchor","Chapter 1 hangout."),
 ("Thrillbilly Mud Club","landmark","Thrillbilly Mud Club","Mud racing and Billy's strand."),("Richard Barebone State Park","landmark","Richard Barebone State Park","State park north of Lake Leonida."),
 ("Mount Hailes Country Club","landmark","Mount Hailes Country Club","Country club."),("MacAlister Gold Mine","landmark","MacAlister Gold Mine","Gold mine in the north."),
 ("Kalaga Reservoir","landmark","Kalaga Reservoir","Reservoir; The Patriarch DRX lies underwater here."),("Teddy bear factory","landmark","Hamlet","Red warehouse south-east of Hamlet; mission location."),
 ("Fleeca Field","landmark","Downtown","Baseball stadium."),("Sahara Arena","landmark","Downtown","Arena."),("Galina Ballet Opera House","landmark","Downtown","Performing arts venue."),
 ("Tennis stadium","landmark","Catalan Key","Tennis stadium."),("Vice Beach Marina","landmark","Vice Beach","Marina."),("Blimp","landmark","Maroon Key","Tethered blimp."),
 ("Port VC Tunnel","landmark","Port Vice City","Tunnel from the mainland to the port."),("Frank's Waffles","shop","Downtown","Meeting point for the No Flushers strand."),
 ("Skeeter's bar","shop","Hamlet","Bar with the Skunk Ape flyer."),("Cousin Carlo's pizzeria","shop","Key Lento","Pizzeria (Cousin Carlo's Akane parked out front)."),
 ("Watkins Auto Parts","shop","Port Gellhorn","Moses's shop."),("Griffin Shooting Range","shop","Balsero","Shooting range challenges.")]
for name,sub,area,desc in PL: add("places",sub,name,area,desc,src=["mobalytics-map","alcasthq-map"])
# ---- collectibles (from research/collectibles.jsonl)
sets = []; SETMAP = {}
def setkey(s):
    s = s or ""
    if s.startswith("Collectible cards"): return "cards"
    m = {"Magazines":"magazines","Cocaine":"flamingos","WAiNK":"wainks","Meteorite":"meteorites","Hoops":"hoops","Basketball":"hoops",
         "Stunts":"stunts","Underwater":"underwater","Animals":"animals","Styles":"styles","Meditation":"meditation","Luxury":"watches",
         "Vehicles scanned":"vscans","Standout":"standout","Standard weapons":"stdweapons","Hidden money":"cash","Bret":"decks","Strangers":"sf"}
    for k,v in m.items():
        if s.startswith(k): return v
    return "other"
for line in open(os.path.join(ROOT,"research","collectibles.jsonl")):
    line=line.strip()
    if not line.startswith("{"): continue
    o = json.loads(line)
    if o.get("type")=="set" and not o["name"].startswith("Collectible cards:"):
        sets.append({"key":setkey(o["name"]),"name":o["name"],"count":o.get("count"),"what":o.get("what"),"reward":o.get("reward"),"howToFind":o.get("how_to_find"),"unlock":o.get("unlock")})
    if o.get("type")!="item": continue
    k = setkey(o.get("set"))
    if k in ("standout","stdweapons","watches","vscans"): continue   # covered elsewhere or no locations
    area = o.get("area") or ""
    if area.lower() in ("various","gang operations (general)"): continue
    cardset = o["set"].split(":",1)[1].strip() if o["set"].startswith("Collectible cards:") else None
    nm = o.get("name") or (o["set"]+(" #"+str(o["number"]) if o.get("number") else ""))
    add("collectibles",k,nm,area,o.get("spot",""),spot=o.get("spot"),cardSet=cardset,number=o.get("number"),set=o["set"],
        fallback=("Key Lento" if "kenton" in area.lower() else None), src=["biglead-collect","gta6cm-collect","gameleap-collect"])
# ---- write
CATS = [
 {"id":"missions","label":"Story missions","color":"#ff2e88","glyph":"star","subs":[{"id":f"ch{i}","label":f"Ch {i}: {CM.CHAPTERS[i]}"} for i in range(1,6)]},
 {"id":"side","label":"Side missions","color":"#ff8a3d","glyph":"quest","subs":[{"id":"sf","label":"Strangers & Freaks"},{"id":"unconfirmed","label":"Counts unclear"},{"id":"other","label":"Other strands"}]},
 {"id":"activities","label":"Activities","color":"#ffd23f","glyph":"flag","subs":[{"id":"activity","label":"Activities and hobbies"}]},
 {"id":"collectibles","label":"Collectibles","color":"#22d3ee","glyph":"card","subs":[{"id":k,"label":l} for k,l in [("cards","Trading cards"),("magazines","Magazines, books, comics"),("flamingos","Cocaine flamingos"),("wainks","WAiNK scans"),("meteorites","Meteorite chunks"),("underwater","Underwater discoveries"),("hoops","Basketball hoops"),("stunts","Stunt jumps"),("animals","Animals studied"),("styles","Styles and tattoos"),("meditation","Meditation spots"),("cash","Cash stashes"),("decks","Target decks"),("other","Other")]]},
 {"id":"vehicles","label":"Special vehicles","color":"#4d7cff","glyph":"car","subs":[{"id":"car","label":"Cars"},{"id":"bike","label":"Bikes and ATVs"},{"id":"boat","label":"Boats"},{"id":"air","label":"Planes and helicopters"},{"id":"special","label":"Military"}]},
 {"id":"weapons","label":"Weapons","color":"#ff4d4d","glyph":"gun","subs":[{"id":"unique-free","label":"Unique (free pickup)"},{"id":"unique-buy","label":"Unique (buy)"},{"id":"unique-mission","label":"Unique (mission, missable)"},{"id":"store","label":"Gun stores"}]},
 {"id":"robberies","label":"Robberies and heists","color":"#b6f23b","glyph":"cash","subs":[{"id":"gangop","label":"Gang illegal operations"},{"id":"bank","label":"Small banks"},{"id":"vault","label":"Large vaults"},{"id":"jewelry","label":"Jewelry stores"},{"id":"payday","label":"Payday loan stores"},{"id":"pawn","label":"Pawn shops"},{"id":"fence","label":"Fences"}]},
 {"id":"secrets","label":"Secrets and easter eggs","color":"#c26bff","glyph":"eye","subs":[{"id":"secret","label":"Secrets and hidden quests"},{"id":"egg","label":"Easter eggs"}]},
 {"id":"places","label":"Places","color":"#9fb0c9","glyph":"home","subs":[{"id":"safehouse","label":"Safehouses"},{"id":"landmark","label":"Landmarks"},{"id":"shop","label":"Shops and hangouts"}]},
]
import fixes, snap, match_landmarks
print('type matches near town:', len(match_landmarks.run_generic(list(items.values()), ANCH)))
print('hand fixes:', fixes.run(list(items.values())))
print('snapped approximate pins:', snap.run(list(items.values()), ANCH))
counts = {}
for c in CATS:
    lst = [i for i in items.values() if i["cat"]==c["id"]]
    counts[c["id"]] = len(lst)
    for s in c["subs"]: s["count"] = sum(1 for i in lst if i["sub"]==s["id"])
    c["count"] = len(lst)
    with open(os.path.join(DATA, c["id"]+".json"),"w") as f:
        f.write("[\n"+",\n".join(json.dumps(i,ensure_ascii=False,separators=(",",":")) for i in lst)+"\n]\n")
json.dump(G, open(os.path.join(DATA,"geo.json"),"w"), ensure_ascii=False, separators=(",",":"))
json.dump({"updated":"2026-11-29","categories":CATS,"sources":{k:{"title":t,"url":u} for k,(t,u) in SRC.items()},
           "collectibleSets":sets,"baseWeapons":CI.BASE_WEAPONS,
           "disclaimer":"Fan-made. Not affiliated with Rockstar Games or Take-Two. Map tiles and landmark data: gtadb.org and contributors, CC BY 4.0. Pins marked Exact sit on a named landmark. Approximate pins sit on a nearby building or place in the town or district guides name, not on the confirmed spot."},
          open(os.path.join(DATA,"index.json"),"w"), ensure_ascii=False, indent=1)
print(json.dumps(counts), "total", len(items))
print("unplaced areas:", sorted(set(unplaced)))
import content_guides as CG
json.dump(CG.GUIDES, open(os.path.join(DATA,"guides.json"),"w"), ensure_ascii=False, indent=1)
