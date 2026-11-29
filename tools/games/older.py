"""Older GTA and Red Dead games. Mission names and givers come from the cited guides; tips and
descriptions are our own words. Pins sit in the named island, district or region on our drawing."""
from common import Game
import worlds, worlds_old

COL = {"missions": "#ff2e88", "side": "#ff8a3d", "collectibles": "#22d3ee", "places": "#c084fc", "secrets": "#b6f23b", "activities": "#ffd23f", "rampages": "#ff4d4d"}
GLY = {"missions": "star", "side": "quest", "collectibles": "card", "places": "home", "secrets": "eye", "activities": "flag", "rampages": "gun"}
TIPS = ["Grab armor and a full health bar before you start; save at your safehouse first.", "Check the radar for the target's route and cut corners instead of chasing bumper to bumper.",
        "Clear enemies from range first; most of these older games punish rushing in.", "Bring a fast, sturdy car and park it near the exit before the shooting starts."]

def make(gid, world_fn, places, title, place, credit, src, chapters, missions, extra_cats=(), extras=(), guides=(), disclaimer=None, spread=70):
    """missions: list of (name, giver, area, chapter_id, note). extras: list of (cat, sub, name, area, fields-dict)."""
    w = world_fn()
    G = Game(gid, w["labels"], places, spread=spread, seed=hash(gid) % 997)
    for i, (name, giver, area, ch, note) in enumerate(missions):
        G.add("missions", ch, name, area, order=i + 1, num=str(i + 1), chapter=dict(chapters)[ch], giver=giver, desc=note,
              approach=TIPS[i % len(TIPS)], src=list(src["missions"]), areaNote="start spot is approximate")
    for (cat, sub, name, area, f) in extras:
        f = dict(f); exact = f.pop("exact", False)
        G.add(cat, sub, name, area, exact=exact, src=f.pop("src", list(src.get(cat, src["missions"]))), **f)
    cats = [{"id": "missions", "label": "Story missions", "nav": "Missions", "color": COL["missions"], "glyph": "star", "subs": [{"id": c, "label": l} for c, l in chapters],
             "lede": f"Every story mission we have for {title}, in order, with who gives it. Pins sit in the area where the mission starts or its giver lives.",
             "cols": [["num", "#"], ["name", "Mission"], ["giver", "Given by"], ["chapter", "Part"], ["area", "Area"]]}] + list(extra_cats)
    cfg = {"id": gid, "title": title, "world": w["id"], "place": place, "updated": "2026-11-29", "mapCredit": credit,
           "disclaimer": disclaimer or "Fan-made and unofficial. The map is our own drawing, so pins mark the area, not the exact spot. Descriptions are in our own words.",
           "categories": cats, "sources": src["_defs"], "guides": list(guides),
           "approach": {"cat": "missions", "tab": "Best way per mission", "title": "Best way to play each mission", "src": list(src["missions"]),
                        "lede": "Short general tips for each mission, by order. They are advice by mission type, not full walkthroughs."}}
    return G, cfg

def cat(cid, label, subs, lede, cols, tables=(), nav=None, color=None, glyph=None):
    c = {"id": cid, "label": label, "color": color or COL.get(cid, "#4d7cff"), "glyph": glyph or GLY.get(cid, "pin"), "subs": [{"id": a, "label": b} for a, b in subs], "lede": lede, "cols": cols}
    if nav: c["nav"] = nav
    if tables: c["tables"] = list(tables)
    return c

def table(h, head, rows, p=None):
    t = {"h": h, "head": head, "rows": [[str(x) for x in r] for r in rows]}
    if p: t["p"] = p
    return t

# ===================================================================== GTA III (2001)
def gta3():
    S = {"_defs": {"gtabase": {"title": "GTABase: GTA 3 story missions", "url": "https://www.gtabase.com/gta-3/story-missions"},
                   "gtabase-side": {"title": "GTABase: GTA 3 side missions", "url": "https://gtabase.com/gta-3/side-missions"}},
         "missions": ["gtabase"], "rampages": ["gtabase-side"], "side": ["gtabase-side"], "collectibles": ["gtabase-side"]}
    raw = """Give Me Liberty|8-Ball|Portland
Luigi's Girls|Luigi Goterelli|Red Light District
Don't Spank Ma Bitch Up|Luigi Goterelli|Red Light District
Drive Misty For Me|Luigi Goterelli|Red Light District
Pump-Action Pimp|Luigi Goterelli|Red Light District
The Fuzz Ball|Luigi Goterelli|Red Light District
Mike Lips Last Lunch|Joey Leone|Trenton
Farewell 'Chunky' Lee Chong|Joey Leone|Trenton
Van Heist|Joey Leone|Trenton
Cipriani's Chauffeur|Joey Leone|Trenton
Dead Skunk in the Trunk|Joey Leone|Trenton
The Getaway|Joey Leone|Trenton
Taking Out The Laundry|Toni Cipriani|Saint Mark's
The Pick-Up|Toni Cipriani|Saint Mark's
Salvatore's Called A Meeting|Toni Cipriani|Saint Mark's
Chaperone|Salvatore Leone|Saint Mark's
Triads and Tribulations|Toni Cipriani|Saint Mark's
Blow Fish|Toni Cipriani|Saint Mark's
Cutting The Grass|Salvatore Leone|Saint Mark's
Bomb Da Base: Act I|Salvatore Leone|Saint Mark's
Bomb Da Base: Act II|8-Ball|Portland Harbor
Last Requests|Salvatore Leone|Saint Mark's
Sayonara Salvatore|Asuka Kasen|Newport
Under Surveillance|Asuka Kasen|Newport
Paparazzi Purge|Asuka Kasen|Newport
Payday For Ray|Asuka Kasen|Newport
Two-Faced Tanner|Asuka Kasen|Newport
Kanbu Bust-out|Kenji Kasen|Torrington
Grand Theft Auto|Kenji Kasen|Torrington
Deal Steal|Kenji Kasen|Torrington
Shima|Kenji Kasen|Torrington
Smack Down|Kenji Kasen|Torrington
Silence The Sneak|Ray Machowski|Belleville Park
Arms Shortage|Ray Machowski|Belleville Park
Evidence Dash|Ray Machowski|Belleville Park
Gone Fishing|Ray Machowski|Belleville Park
Plaster Blaster|Ray Machowski|Belleville Park
Liberator|Donald Love|Bedford Point
Waka-Gashira Wipeout!|Donald Love|Bedford Point
A Drop In The Ocean|Donald Love|Bedford Point
Grand Theft Aero|Donald Love|Bedford Point
Escort Service|Donald Love|Bedford Point
Decoy|Donald Love|Bedford Point
Love's Disappearance|Donald Love|Bedford Point
Marked Man|Ray Machowski|Belleville Park
Bait|Asuka Kasen|Newport
Espresso-2-Go!|Asuka Kasen|Newport
S.A.M.|Asuka Kasen|Newport
Ransom|Catalina|Staunton Island
The Exchange|Catalina|Cochrane Dam"""
    ms = []
    for i, l in enumerate(raw.splitlines()):
        n, g, a = l.split("|"); ch = "p" if i < 22 else "s" if i < 49 else "v"
        ms.append((n, g, a, ch, "The final mission." if n == "The Exchange" else ""))
    phones = [("Turismo","El Burro","Portland"),("I Scream, You Scream","El Burro","Portland"),("Trial By Fire","El Burro","Portland"),("Big'N Veiny","El Burro","Portland"),
              ("The Crook","Marty Chonks","Portland"),("The Thieves","Marty Chonks","Portland"),("The Wife","Marty Chonks","Portland"),("Her Lover","Marty Chonks","Portland"),
              ("Bling-Bling Scramble","King Courtney","Staunton Island"),("Uzi Rider","King Courtney","Staunton Island"),("Gangcar Round-Up","King Courtney","Staunton Island"),
              ("Kingdom Come","King Courtney","Staunton Island"),("Uzi Money","D-Ice","Wichita Gardens"),("Toyminator","D-Ice","Wichita Gardens"),("Rigged to Blow","D-Ice","Wichita Gardens"),
              ("Bullion Run","D-Ice","Wichita Gardens"),("Rumble","D-Ice","Wichita Gardens")]
    ex = [("side", "phone", n, a, {"giver": g, "desc": "Pay phone mission, needed for 100%."}) for n, g, a in phones]
    ramp = [("Kill 20 Mafia","AK-47","Saint Mark's"),("Kill 20 Triads","Shotgun","Chinatown"),("Kill 25 Triads","Uzi","Chinatown"),("Kill 30 Diablos","M16","Hepburn Heights"),
            ("Destroy 10 vehicles","Grenades","Trenton"),("Destroy 13 vehicles","Rocket launcher","Atlantic Quays"),("Torch 16 Yakuza","Molotovs","Torrington"),("Destroy 8 vehicles","Shotgun","Newport"),
            ("Burn 25 Yakuza","Flamethrower","Bedford Point"),("Explode 25 Yardies","Grenades","Newport"),("Pop 17 Yardie heads","Sniper rifle","Liberty Campus"),("Annihilate 30 Yardies","Rocket launcher","Rockford"),
            ("Destroy 15 vehicles","M16","Aspatria"),("Splatter 20 Cartel members","Car","Cedar Grove"),("Behead 20 Southside Hoods","M16","Wichita Gardens"),("Splatter 20 Southside Hoods","Shotgun","Wichita Gardens"),
            ("Destroy 7 vehicles","Uzi","Pike Creek"),("Destroy 15 vehicles","Rocket launcher","Francis International Airport"),("Remove 15 Colombian heads","Sniper rifle","Cedar Grove"),("Fry 20 Cartel members","Flamethrower","Cedar Grove")]
    ex += [("rampages", "rampage", f"Rampage {i+1}: {t}", a, {"desc": f"Two minutes. Weapon: {w}."}) for i, (t, w, a) in enumerate(ramp)]
    jumps = [("Red Light District","Land on the Portland El tracks"),("Chinatown","Over the footbridge onto grass"),("Callahan Point","Down onto grass between lanes"),("Callahan Point","Over two steel girders"),
             ("Portland Harbor","Over a row of trailers"),("Trenton","Over a building into the industrial estate"),("Atlantic Quays","Onto or over a warehouse roof"),("Atlantic Quays","Over the water"),
             ("Newport","Over a courtyard onto a street corner"),("Newport","Onto Callahan Bridge"),("Newport","Over water to the south dock"),("Belleville Park","Through windows over the street"),
             ("Cedar Grove","Over water to the park below"),("Pike Creek","Behind the factory buildings"),("Pike Creek","Onto the police compound roof"),("Wichita Gardens","Over water to the street"),
             ("Francis International Airport","Over the Airtrain"),("Francis International Airport","Over a hangar"),("Francis International Airport","Over a hangar"),("Francis International Airport","Over a hangar")]
    ex += [("collectibles", "jump", f"Unique jump {i+1}", a, {"desc": d}) for i, (a, d) in enumerate(jumps)]
    ex += [("places","safehouse","Portland safehouse","Saint Mark's",{"desc":"First safehouse. Package rewards appear at every safehouse."}),("places","safehouse","Staunton Island safehouse","Belleville Park",{"desc":""}),
           ("places","safehouse","Shoreside Vale safehouse","Wichita Gardens",{"desc":""})]
    cats = [cat("side","Pay phone missions",[("phone","Pay phone missions")],"Optional phone jobs for 100%.",[["name","Mission"],["giver","Given by"],["area","Area"]],nav="Side jobs"),
            cat("rampages","Rampages",[("rampage","Rampages")],"All 20 rampages: kill or destroy a target count in two minutes.",[["name","Rampage"],["area","Area"],["desc","Details"]]),
            cat("collectibles","Collectibles and jumps",[("jump","Unique stunt jumps")],"The 20 unique stunt jumps on the map, plus what hidden packages unlock.",[["name","Jump"],["area","Area"],["desc","Landing"]],
                tables=[table("Hidden package rewards (100 packages)",["Packages","Reward at every safehouse"],[(10,"Pistol"),(20,"Uzi"),(30,"Grenades"),(40,"Shotgun"),(50,"Body armor"),(60,"Molotovs"),(70,"AK-47"),(80,"Sniper rifle"),(90,"M16"),(100,"Rocket launcher and $1,000,000")])],nav="Collectibles"),
            cat("places","Safehouses",[("safehouse","Safehouses")],"One safehouse per island.",[["name","Safehouse"],["area","Area"],["desc","Notes"]])]
    guides = [{"id":"completion","tab":"100% checklist","title":"100% completion","src":["gtabase-side"],"intro":"What GTA III counts toward 100%.","blocks":[
        {"h":"Checklist","list":["All story missions and the 17 pay phone missions.","100 hidden packages.","20 rampages and 20 unique stunt jumps.","Firefighter, Paramedic, Taxi Driver and Vigilante.","Off-road challenges and RC Toyz missions.","Import/Export lists."]}]}]
    return make("gta3", worlds_old.lc3d, {}, "GTA III", "Liberty City, 2001", "Original drawing of Liberty City (3D era), shapes and spots approximate", S,
                [("p","Portland"),("s","Staunton Island"),("v","Shoreside Vale")], ms, cats, ex, guides)

# ===================================================================== GTA Advance (2004)
def gtaa():
    S = {"_defs": {"gtabase": {"title": "GTABase: GTA Advance missions", "url": "https://www.gtabase.com/more/gta-advance/story-missions"}}, "missions": ["gtabase"]}
    raw = "Jump Start|Vinnie;Dirty Laundry|Vinnie;Hot Wheels|Vinnie;Ill-Gotten|Vinnie;Payback|Vinnie;Fake IDs|Vinnie;Getaway|Vinnie;Twisted Metal|8-Ball;Ill Repute|8-Ball;Droppin' Bombs|8-Ball;Scorelli|8-Ball;Love Boat|8-Ball;Time's Up|Jonnie;Sober Driver|Jonnie;Happy Hour|Jonnie;Grand Opening|Jonnie;Pocket Rocket|Jonnie;Political Will|Jonnie;Show the Money|Jonnie;Race to Run|King Courtney;Latin Coffee|King Courtney;The Big Score|King Courtney;Fine Dining|King Courtney;Flying High|Cisco;Factory Wages|Cisco;School's Out|Cisco;Kid's A Hero|Asuka Kasen;Ante Up|Asuka Kasen;Two-Hand Toss|Asuka Kasen;Scorned Lover|Asuka Kasen;Sue Me Sushi|Asuka Kasen;Down The River|Asuka Kasen;Bad Pimpin'|Asuka Kasen;Mystery Killer|Cisco;Decoy Disaster|Cisco;Truth Revealed|Cisco;Love of Money|8-Ball;Taking Revenge|Cisco;Smackdown|King Courtney;Assault Joint|Asuka Kasen;Freedom Flies|Mike"
    area = {"Vinnie": "Portland", "8-Ball": "Portland", "Jonnie": "Portland", "King Courtney": "Staunton Island", "Cisco": "Staunton Island", "Asuka Kasen": "Staunton Island", "Mike": "Shoreside Vale"}
    ms = []
    for i, x in enumerate(raw.split(";")):
        n, g = x.split("|"); ch = "p" if i < 19 else "s" if i < 40 else "v"
        ms.append((n, g, area[g], ch, ""))
    return make("gtaa", worlds_old.lc3d, {}, "GTA Advance", "Liberty City, 2000", "Original drawing of Liberty City (3D era), shapes and spots approximate", S,
                [("p","Portland"),("s","Staunton Island"),("v","Shoreside Vale")], ms,
                disclaimer="Fan-made and unofficial. GTA Advance is a top-down Game Boy Advance game set in Liberty City a year before GTA III; we use our Liberty City drawing and pin missions by their giver's island.")

# ===================================================================== GTA IV (2008) and The Lost and Damned
def gta4():
    S = {"_defs": {"gtabase-iv": {"title": "GTABase: GTA 4 story missions", "url": "https://www.gtabase.com/grand-theft-auto-iv/story-missions-iv"},
                   "gtabase-tlad": {"title": "GTABase: The Lost and Damned missions", "url": "https://gtabase.com/grand-theft-auto-iv/missions-tlad/"},
                   "own": {"title": "Deezi GTA Secret Mapz notes (general game knowledge, written by us)", "url": "https://gtabase.com/grand-theft-auto-iv/"}},
         "missions": ["gtabase-iv"]}
    iv = ["The Cousins Bellic","It's Your Call","Three's a Crowd","First Date","Bleed Out","Easy Fare","Jamaican Heat","Bull in a China Shop","Hung Out to Dry","Clean Getaway","Ivan the Not So Terrible",
          "Concrete Jungle","Uncle Vlad","Crime and Punishment","Do You Have Protection?","Shadow","Final Destination","No Love Lost","Logging On","Rigged to Blow","Search and Delete","Easy as Can Be",
          "The Master and the Molotov","Russian Revolution","Roman's Sorrow","Out of the Closet","No. 1","Escuela of the Streets","Street Sweeper","Luck of the Irish","Blow Your Cover",
          "The Puerto Rican Connection","The Snow Storm","Have a Heart","Call and Collect","Harboring a Grudge","Waste Not Want Knots","Three Leaf Clover","Final Interview","Holland Nights","Lure",
          "Deconstruction for Beginners","Photo Shoot","Ruff Rider","Undress to Kill","Wrong is Right","Portrait of a Killer","Hostile Negotiation","The Holland Play","Dust Off","Paper Trail",
          "Actions Speak Louder than Words","I Need Your Clothes, Your Boots, and Your Motorcycle","Smackdown","A Long Way to Fall","Babysitting","Tunnel of Death","Blood Brothers","Undertaker",
          "Taking in the Trash","Meltdown","I'll Take Her","Museum Piece","No Way on the Subway","Late Checkout","Weekend at Florian's","Ransom","She's a Keeper","Hating the Haters","Union Drive",
          "Buoys Ahoy","Truck Hustle","Pegorino's Pride","Payback","Catch the Wave","Trespass","To Live and Die in Alderney","Diamonds are a Girl's Best Friend","Entourage","Dining Out",
          "Liquidize the Assets","Flatline","Pest Control","That Special Someone","One Last Thing","If the Price is Right (Deal)","A Dish Served Cold (Revenge)","Mr and Mrs Bellic (Deal)",
          "Mr and Mrs Bellic (Revenge)","A Revenger's Tragedy (Deal ending)","Out of Commission (Revenge ending)"]
    phase = lambda i: ("b", "Broker") if i < 24 else ("h", "Bohan") if i < 38 else ("a", "Algonquin") if i < 60 else ("l", "Alderney")
    ms = []
    for i, n in enumerate(iv):
        ch, area = phase(i)
        note = "Choose Deal or Revenge after One Last Thing; entering one locks it in." if n == "One Last Thing" else ("Deal path." if "(Deal" in n else "Revenge path." if "(Revenge" in n else "")
        ms.append((n, "", area, ch, note))
    tlad = ["Clean and Serene","Angels in America","It's War","Action/Reaction","Liberty City Choppers","Bad Cop Drop","Buyer's Market","Politics","Coming Down","Off Route","This Shit's Cursed",
            "Hit the Pipe","End of Chapter","Bad Standing","Heavy Toll","Marta Full of Grace","Shifting Weight","Roman's Holiday","Diamonds in the Rough","Collector's Item","Was It Worth It?","Get Lost"]
    for n in tlad: ms.append((n, "", "Acter", "tlad", "The Lost and Damned episode (Johnny Klebitz)."))
    choices = {"g": [("Ivan","Spare or kill him at the end of Ivan the Not So Terrible."),("Dwayne or Playboy X","Kill one of them; each side gives a different reward."),
                     ("Francis or Derrick McReary","Kill one brother; the other becomes a contact."),("Darko Brevic","Spare or kill the man Niko came to find."),("Deal or Revenge","The final choice that decides who dies at the wedding.")]}
    ex = [("secrets", "choice", n, "Algonquin", {"desc": d, "src": ["own"]}) for n, d in choices["g"]]
    cats = [cat("secrets","Big choices",[("choice","Story choices")],"The story's major choices. Pick based on who you want around afterward; the Deal or Revenge choice decides the ending.",[["name","Choice"],["desc","What it means"]],nav="Choices",
                tables=[table("Collectibles and side content",["Set","Total","Notes"],[("Flying rats (pigeons)",200,"An attack helicopter shows up when all are shot"),("Unique stunt jumps",50,"Found across all boroughs"),("Most Wanted",30,"Police computer targets"),("Friends",8,"Hang out for friend abilities")])])]
    guides = [{"id":"ending","tab":"Endings","title":"Deal or Revenge","src":["gtabase-iv"],"intro":"After One Last Thing two markers appear: a green dollar sign for Deal and a red dagger for Revenge.","blocks":[
        {"h":"The two paths","table":{"head":["Path","What happens"],"rows":[["Deal","Niko works with Dimitri for Pegorino; Dimitri betrays him and Roman dies at his wedding. Ending mission: A Revenger's Tragedy."],
                                                                              ["Revenge","Niko refuses and kills Dimitri; Pegorino takes revenge at the wedding and Kate dies. Ending mission: Out of Commission."]]}},
        {"h":"Tip","p":"Save before One Last Thing so you can see both endings."}]}]
    return make("gta4", worlds_old.lc4, {}, "GTA IV", "Liberty City, 2008", "Original drawing of Liberty City (HD era), shapes and spots approximate", S,
                [("b","Broker and Dukes"),("h","Bohan"),("a","Algonquin"),("l","Alderney and the ending"),("tlad","The Lost and Damned")], ms, cats, ex, guides,
                disclaimer="Fan-made and unofficial. Our sources list GTA IV missions without givers or boroughs, so pins follow the borough where each stretch of the story mostly happens. The Ballad of Gay Tony missions are not in yet.")

# ===================================================================== Chinatown Wars (2009)
def ctw():
    S = {"_defs": {"gtabase": {"title": "GTABase: Chinatown Wars missions", "url": "https://www.gtabase.com/more/gta-chinatown-wars/story-missions"}}, "missions": ["gtabase"]}
    raw = """Yu Jian|Wu "Kenny" Lee;Pursuit Farce|Wu "Kenny" Lee;Under the Gun|Wu "Kenny" Lee;Payback|Wu "Kenny" Lee;The Wheelman|Wu "Kenny" Lee;Tricks of the Triad|Wu "Kenny" Lee;Pimp His Ride|Chan Jaoming;Natural Burn Killer|Wu "Kenny" Lee;Recruitment Drive|Wu "Kenny" Lee;Whack the Racers|Chan Jaoming;Parking Pickle|Chan Jaoming;Dock'u'mental|Melanie Mallard;Factory Fun|Melanie Mallard;Half Cut|Melanie Mallard;Sources|Chan Jaoming;Stealing the Show|Zhou Ming;Jackin' Chan|Chan Jaoming;Flatliner|Zhou Ming;Bomb Disposal|Zhou Ming;Carpe Dime|Wu "Kenny" Lee;Store Wars|Wu "Kenny" Lee;Driven to Destruction|Zhou Ming;Raw Deal|Chan Jaoming;The Tow Job|Wade Heston;The Tail Bagging the Dogs|Wade Heston;Trail Blazer|Hsin Jaoming;Copter Carnage|Wu "Kenny" Lee;Kenny Strikes Back|Wu "Kenny" Lee;Weapons of Mass Distraction|Wade Heston;Street of Rage|Wade Heston;Missed the Boat?|Wu "Kenny" Lee;Cash and Burn|Zhou Ming;Dragon Haul Z|Zhou Ming;Sa-boat-age|Chan Jaoming;The Offshore Offload|Hsin Jaoming;One Shot, One Kill|Hsin Jaoming;Counterfeit Gangster|Chan Jaoming;Slaying With Fire|Chan Jaoming;The Fandom Menace|Zhou Ming;Operation Northwood|Wade Heston;Torpedo Run|Wade Heston;So Near, Yet Sonar|Zhou Ming;By Myriads of Swords|Hsin Jaoming;A Shadow Of Doubt|Hsin Jaoming;Double Trouble|Lester Leroc;Grave Situation|Rudy D'Avanzo;Faster Pusher Man! Sell! Sell!|Lester Leroc;Friend or Foe?|Hsin Jaoming;Scrambled|Wade Heston;Steal the Wheels|Rudy D'Avanzo;Arms Out of Harm's Way|Hsin Jaoming;The Wages of Hsin|Hsin Jaoming;Convoy Conflict|Lester Leroc;The World's a Stooge|Rudy D'Avanzo;Evidence Dash|Wade Heston;Oversights|Rudy D'Avanzo;A Rude Awakening|Hsin Jaoming;See No Evil|Lester Leroc;Wi-Find|Wade Heston;Rat Race|Wu "Kenny" Lee;Clear the Pier|Chan Jaoming;Hit from the Tong|Zhou Ming;Salt in the Wound|Wade Heston;Deadly Xin|Xin Shan;Xin of the Father|Xin Shan"""
    home = {'Wu "Kenny" Lee': "Chinatown", "Chan Jaoming": "Broker", "Melanie Mallard": "Broker", "Zhou Ming": "Broker", "Wade Heston": "Star Junction",
            "Hsin Jaoming": "Algonquin", "Lester Leroc": "Northwood", "Rudy D'Avanzo": "Bohan", "Xin Shan": "Chinatown"}
    ms = []
    for i, x in enumerate(raw.split(";")):
        n, g = x.split("|"); ch = "a" if i < 23 else "b" if i < 44 else "c"
        note = "Extra mission after the story." if g == "Xin Shan" else ("PSP version only." if n in ("Parking Pickle", "Dock'u'mental", "Factory Fun", "Half Cut", "Sources") else "")
        ms.append((n, g, home[g], ch, note))
    return make("gtactw", worlds_old.lc4, {}, "Chinatown Wars", "Liberty City, 2009", "Original drawing of Liberty City (HD era), shapes and spots approximate", S,
                [("a","Part 1"),("b","Part 2"),("c","Part 3 and extras")], ms,
                disclaimer="Fan-made and unofficial. Pins sit in the area where each mission's giver is based in our drawing; the exact start spot may differ.")

# ===================================================================== San Andreas (2004)
def gtasa():
    S = {"_defs": {"fandom": {"title": "GTA Wiki (Fandom): Missions in GTA San Andreas", "url": "https://gta.fandom.com/wiki/Missions_in_GTA_San_Andreas"},
                   "gtabase-side": {"title": "GTABase: GTA San Andreas side missions", "url": "https://gtabase.com/gta-san-andreas/side-missions"},
                   "own": {"title": "Deezi GTA Secret Mapz notes (general game knowledge, written by us)", "url": "https://gtabase.com/gta-san-andreas/"}},
         "missions": ["fandom"], "places": ["fandom"], "collectibles": ["own"]}
    reg = {"Los Santos": ("ls", "Grove Street"), "Countryside": ("cs", "Red County"), "San Fierro": ("sf", "Downtown San Fierro"), "Desert": ("de", "Bone County"), "Las Venturas": ("lv", "The Strip")}
    raw = """In the Beginning|-|Los Santos;Big Smoke|-|Los Santos;Sweet & Kendl|-|Los Santos;Ryder|Ryder|Los Santos;Tagging Up Turf|Sweet|Los Santos;Cleaning the Hood|Sweet|Los Santos;Drive-Thru|Sweet|Los Santos;Nines and AK's|Sweet|Los Santos;Drive-By|Sweet|Los Santos;Sweet's Girl|Sweet|Los Santos;Cesar Vialpando|Sweet|Los Santos;OG Loc|Big Smoke|Los Santos;Running Dog|Big Smoke|Los Santos;Wrong Side of the Tracks|Big Smoke|Los Santos;Just Business|Big Smoke|Los Santos;Home Invasion|Ryder|Los Santos;Catalyst|Ryder|Los Santos;Robbing Uncle Sam|Ryder|Los Santos;High Stakes, Low-Rider|Cesar Vialpando|Los Santos;Life's a Beach|OG Loc|Los Santos;Madd Dogg's Rhymes|OG Loc|Los Santos;Management Issues|OG Loc|Los Santos;House Party|OG Loc|Los Santos;Burning Desire|C.R.A.S.H.|Los Santos;Gray Imports|C.R.A.S.H.|Los Santos;Doberman|Sweet|Los Santos;Los Sepulcros|Sweet|Los Santos;Reuniting the Families|Sweet|Los Santos;The Green Sabre|Sweet|Los Santos;Badlands|C.R.A.S.H.|Countryside;First Date|Cesar Vialpando|Countryside;Tanker Commander|Catalina|Countryside;Body Harvest|The Truth|Countryside;King in Exile|Cesar Vialpando|Countryside;First Base|Catalina|Countryside;Local Liquor Store|Catalina|Countryside;Gone Courting|Catalina|Countryside;Against All Odds|Catalina|Countryside;Made in Heaven|Catalina|Countryside;Small Town Bank|Catalina|Countryside;Wu Zi Mu|Cesar Vialpando|Countryside;Farewell, My Love...|Cesar Vialpando|Countryside;Are You Going to San Fierro?|The Truth|Countryside;Wear Flowers in Your Hair|-|San Fierro;555 We Tip|C.R.A.S.H.|San Fierro;Deconstruction|-|San Fierro;Air Raid|Zero|San Fierro;Supply Lines...|Zero|San Fierro;New Model Army|Zero|San Fierro;Back to School|Driving School|San Fierro;Photo Opportunity|Cesar Vialpando|San Fierro;Jizzy|Jizzy B.|San Fierro;T-Bone Mendez|T-Bone Mendez|San Fierro;Mike Toreno|Mike Toreno|San Fierro;Mountain Cloud Boys|Woozie|San Fierro;Ran Fa Li|Woozie|San Fierro;Lure|Woozie|San Fierro;Amphibious Assault|Woozie|San Fierro;The Da Nang Thang|Woozie|San Fierro;Outrider|Jizzy B.|San Fierro;Snail Trail|C.R.A.S.H.|San Fierro;Ice Cold Killa|Woozie|San Fierro;Pier 69|Woozie|San Fierro;Toreno's Last Flight|Woozie|San Fierro;Yay Ka-Boom-Boom|Woozie|San Fierro;Zeroing In|Cesar Vialpando|San Fierro;Test Drive|Cesar Vialpando|San Fierro;Customs Fast Track|Cesar Vialpando|San Fierro;Puncture Wounds|Cesar Vialpando|San Fierro;Monster|Mike Toreno|Desert;Highjack|Mike Toreno|Desert;Interdiction|Mike Toreno|Desert;Verdant Meadows|Mike Toreno|Desert;Learning to Fly|Mike Toreno|Desert;N.O.E.|Mike Toreno|Desert;Stowaway|Mike Toreno|Desert;Black Project|The Truth|Desert;Green Goo|The Truth|Desert;Fender Ketchup|Woozie|Las Venturas;Explosive Situation|Woozie|Las Venturas;You've Had Your Chips|Woozie|Las Venturas;Don Peyote|The Truth|Las Venturas;Architectural Espionage|Woozie|Las Venturas;Key to Her Heart|Woozie|Las Venturas;Dam and Blast|Woozie|Las Venturas;Cop Wheels|Woozie|Las Venturas;Up, Up and Away!|Woozie|Las Venturas;Intensive Care|Ken Rosenberg|Las Venturas;The Meat Business|Ken Rosenberg|Las Venturas;Fish in a Barrel|Woozie|Las Venturas;Madd Dogg|Madd Dogg|Las Venturas;Freefall|Salvatore Leone|Las Venturas;Misappropriation|C.R.A.S.H.|Las Venturas;High Noon|C.R.A.S.H.|Las Venturas;Saint Mark's Bistro|Salvatore Leone|Las Venturas;Breaking the Bank at Caligula's|Woozie|Las Venturas;A Home in the Hills|Woozie|Las Venturas"""
    ms = []
    for x in raw.split(";"):
        n, g, r = x.split("|"); ch, area = reg[r]
        note = "Heist mission." if n in ("Architectural Espionage","Key to Her Heart","Dam and Blast","Cop Wheels","Up, Up and Away!","Breaking the Bank at Caligula's") else ""
        ms.append((n, "" if g == "-" else g, area, ch, note))
    assets = [("Zero RC shop","Garcia","Asset from Wear Flowers in Your Hair."),("Wang Cars showroom","Doherty","Buyable car showroom."),("Doherty garage","Doherty","Reward of Are You Going to San Fierro?"),
              ("Verdant Meadows airfield","Verdant Meadows","Bought in the Verdant Meadows mission; flight school is here."),("Four Dragons Casino","Four Dragons Casino","Reward of Learning to Fly."),
              ("Johnson House","Grove Street","CJ's home, the first safehouse."),("Catalina's hideout","Red County","Reward of First Base."),("Madd Dogg's crib","Mulholland","Reward of A Home in the Hills.")]
    ex = [("places", "asset", n, a, {"desc": d, "src": ["fandom"]}) for n, a, d in assets]
    cats = [cat("places","Assets and safehouses",[("asset","Assets and homes")],"Properties CJ wins or buys through the story.",[["name","Asset"],["area","Area"],["desc","How you get it"]],nav="Assets"),
            cat("collectibles","Collectibles",[("set","Sets")],"San Andreas collectible sets. Spot-by-spot pins are not in yet.",[["name","Set"],["desc","Notes"]],
                tables=[table("Collectible sets",["Set","Total","Where"],[("Spray tags",100,"Los Santos"),("Snapshots",50,"San Fierro"),("Horseshoes",50,"Las Venturas"),("Oysters",50,"Water around the state"),("Unique stunt jumps",70,"Statewide")],
                              p="Totals from our general knowledge of the game; rewards vary by set.")])]
    return make("gtasa", worlds_old.sa04, {}, "San Andreas", "San Andreas, 1992", "Original drawing of San Andreas (2004), shapes and spots approximate", S,
                [("ls","Los Santos"),("cs","Countryside"),("sf","San Fierro"),("de","Desert"),("lv","Las Venturas")], ms, cats, ex,
                disclaimer="Fan-made and unofficial. Pins sit in the region where each mission starts on our drawing. The Return to Los Santos missions are not in yet.")

# ===================================================================== Vice City Stories (2006)
def gtavcs():
    S = {"_defs": {"gtabase": {"title": "GTABase: Vice City Stories missions", "url": "https://www.gtabase.com/gta-vice-city-stories/missions/"}}, "missions": ["gtabase"]}
    raw = "Soldier|Jerry Martinez;Cleaning House|Jerry Martinez;Conduct Unbecoming|Jerry Martinez;Cholo Victory|Phil Cassidy;Boomshine Blowout|Phil Cassidy;Truck Stop|Phil Cassidy;Marked Men|Phil Cassidy;Shakedown|Marty Jay Williams;Fear the Repo|Marty Jay Williams;Waking Up the Neighbors|Marty Jay Williams;O, Brothel, Where Art Thou?|Marty Jay Williams;Got Protection?|Marty Jay Williams;When Funday Comes|Louise Cassidy-Williams;Takin' Out the White-Trash|Louise Cassidy-Williams;D.I.V.O.R.C.E.|Louise Cassidy-Williams;To Victor, The Spoils|Louise Cassidy-Williams;Jive Drive|Lance Vance;Hose the Hoes|Louise Cassidy-Williams;Robbing the Cradle|Louise Cassidy-Williams;Nice Package|Umberto Robina;Balls|Umberto Robina;Papi Don't Screech|Umberto Robina;Havana Good Time|Umberto Robina;The Audition|Lance Vance;Money for Nothing|Bryan Forbes;Caught as an Act|Lance Vance;Leap and Bound|Bryan Forbes;The Bum Deal|Bryan Forbes;Snitch Hitch|Lance Vance;From Zero to Hero|Lance Vance;Brawn of the Dead|Lance Vance;Blitzkrieg|Lance Vance;The Mugshot Longshot|Armando Mendez;Hostile Takeover|Armando Mendez;Unfriendly Competition|Armando Mendez;High Wire|Armando Mendez;Turn on, Tune in, Bug out|Lance Vance;Taking the Fall|Lance Vance;White Lies|Lance Vance;Where it Hurts Most|Lance Vance;Accidents Will Happen|Reni Wassulmaier;The Colonel's Coke|Reni Wassulmaier;Kill Phil|Reni Wassulmaier;Say Cheese|Reni Wassulmaier;Kill Phil: Part 2|Reni Wassulmaier;Home's on the Range|Gonzalez;Purple Haze|Gonzalez;Steal the Deal|Ricardo Diaz;The Exchange|Ricardo Diaz;Farewell to Arms|Gonzalez;Burning Bridges|Armando Mendez;Blitzkrieg Strikes Again|Lance Vance;Lost and Found|Lance Vance;Domo Arigato Domestoboto|Ricardo Diaz;So Long Schlong|Reni Wassulmaier;In the Air Tonight|Reni Wassulmaier;Light My Pyre|Lance Vance;Over the Top|Ricardo Diaz;Last Stand|Ricardo Diaz"
    home = {"Jerry Martinez": "Escobar International Airport", "Phil Cassidy": "Little Haiti", "Marty Jay Williams": "Little Haiti", "Louise Cassidy-Williams": "Little Haiti",
            "Lance Vance": "Washington Beach", "Umberto Robina": "Little Havana", "Bryan Forbes": "Ocean Beach", "Armando Mendez": "Downtown", "Reni Wassulmaier": "Prawn Island",
            "Gonzalez": "Vice Point", "Ricardo Diaz": "Starfish Island"}
    ms = []
    for i, x in enumerate(raw.split(";")):
        n, g = x.split("|"); ch = "m" if i < 24 else "b"
        ms.append((n, g, home[g], ch, ""))
    return make("gtavcs", worlds_old.vc, {}, "Vice City Stories", "Vice City, 1984", "Original drawing of Vice City, shapes and spots approximate", S,
                [("m","Mainland"),("b","Beach")], ms, disclaimer="Fan-made and unofficial. Pins sit in the area where each giver is based on our drawing; the exact start spot may differ.")

# ===================================================================== GTA 2 (1999)
def gta2():
    S = {"_defs": {"gtw": {"title": "Grand Theft Wiki: Missions in GTA 2", "url": "https://www.grandtheftwiki.com/GTA_2_missions"},
                   "gtawiki": {"title": "GTA Wiki: Grand Theft Auto 2", "url": "https://gta.wiki/w/GTA_2"}}, "missions": ["gtw"]}
    D = {"Downtown": {"Yakuza": "Get Zitzaki!;Bank Robbery!;Happy Gas Smash!;Get Gama Rei!;Follow That Traitor!;SWAT Van Swipe!;Stop the Tank!",
                      "Loonies": "Radio Za-Za!;Pizza Cake!;Who's Mad?;Destroy J-Lab!;Dimentia To Go!;Taxi Drivers Must Die!;Gang War A-Go-Go!",
                      "Zaibatsu": "Cop Car Crush!;Wheeler-Dealing!;Yutes Must Die!;Lick Those Loonies!;Big Bank Job!;Armored Car Clash!;Bank Van Theft!"},
         "Residential": {"Rednecks": "Double-Cross Crush!;Blow Job!;Benson Burner!;Greatest Hits!;Tanks-Giving!;Gang Car Bang!;Penal Ties!",
                         "SRS Scientists": "Sink Or Swim!;Fake Truce!;LaBrat's Plan!;Gran'pa We Love You!;Redneck Attack!;Taxi For Traitors!;Water Carry On!",
                         "Zaibatsu": "Fire Truck Fun!;Science Friction!;Valdez Alert!;Operation Z!;Law Enforcement Larceny!;Murder At The Mall!;Distraction Action!"},
         "Industrial": {"Russian Mafia": "Hot Dog Homocide!;Mmm, Russian Sailors!;Karma Assassins!;Tank's A Lot!;Officer Down!;Vedic Massacre!;Super Grass Rescue!",
                        "Krishna": "De-Construction Yard!;Cop Car Crush!;Sunbeam Contract!;Cossack Conversion!;Conversion Evasion!;Rooftop Rescue!;Power Station!",
                        "Zaibatsu": "It was an Accident!;Grand Theft Auto!;Payback!;Gang War!;Lock Out!;I'd Like A Tank Please, Bob!;Army Base Alert!"}}
    ms = []
    for dist, gangs in D.items():
        ch = dist[0].lower()
        for gang, lst in gangs.items():
            for n in lst.split(";"): ms.append((n, gang, dist if gang == "Zaibatsu" else f"{gang} turf", ch, f"{dist} district."))
        ms.append(("The Final Job!", "Zaibatsu", dist, ch, f"Ends the {dist} district."))
    # gang turf labels repeat per district; anchor the first one and spiral
    ex = [("secrets","egg","Jesus Saves church (save point)","Downtown",{"desc":"Saving costs $50,000. Listen for organ music or follow a TV van's antenna.","src":["gtawiki"]}),
          ("secrets","egg","Wang Cars","Residential",{"desc":"Find eight GT-A1 cars for three special vehicles.","src":["gtawiki"]})]
    cats = [cat("secrets","Secrets",[("egg","Secrets")],"Hidden extras in Anywhere City.",[["name","Secret"],["area","District"],["desc","What it is"]],
                tables=[table("Collectibles",["Set","Per district","Notes"],[("Tokens",50,"25 on PlayStation"),("Kill Frenzies","several","Timed kill or car-destruction challenges")])])]
    guides = [{"id":"respect","tab":"Gang respect","title":"How gang respect works","src":["gtawiki"],"intro":"Each district has three gangs. Working for one raises its respect and lowers its rival's.","blocks":[
        {"h":"Phones","list":["Green phones: easy jobs, open to anyone.","Yellow phones: medium jobs, need some respect.","Red phones: hard jobs, need full respect."]},
        {"h":"Districts","table":{"head":["District","Gangs","Zaibatsu boss"],"rows":[["Downtown","Yakuza, Loonies, Zaibatsu","Trey Welsh"],["Residential","Rednecks, SRS Scientists, Zaibatsu","Red Valdez"],["Industrial","Russian Mafia, Hare Krishna, Zaibatsu","Uno Carb"]]}}]}]
    return make("gta2", worlds_old.ac2, {}, "GTA 2", "Anywhere City", "Original drawing of Anywhere City, a top-down grid", S,
                [("d","Downtown"),("r","Residential"),("i","Industrial")], ms, cats, ex, guides, spread=90,
                disclaimer="Fan-made and unofficial. Anywhere City is drawn as three grid districts; gang turf pins are approximate.")

# ===================================================================== GTA 1 and London
def gta1():
    S = {"_defs": {"gtw": {"title": "Grand Theft Wiki: Missions in GTA 1", "url": "https://www.grandtheftwiki.com/Missions_in_GTA_1"},
                   "wiki-london": {"title": "Wikipedia: Grand Theft Auto: London 1969", "url": "https://en.wikipedia.org/wiki/Grand_Theft_Auto:_London_1969"}}, "missions": ["gtw"]}
    ms = [("Gangsta Bang (first chapter)", "Bubby", "Liberty City", "lc", "Phone missions from South Park."),
          ("San Andreas chapters", "", "San Andreas", "sa", "Unlocks after the second Liberty City chapter."),
          ("Vice City chapters", "", "Vice City", "vc", "Unlocks after the second San Andreas chapter."),
          ("London 1969 (36 missions)", "", "London", "lon", "Mission pack. Levels unlock by reaching a target score."),
          ("London 1961", "", "London", "lon", "Free shorter pack set eight years earlier, same map.")]
    ex = [("secrets","egg","Gouranga bonus","Liberty City",{"desc":"A points bonus for running down a line of Hare Krishna members.","src":["gtw"]})]
    cats = [cat("secrets","Secrets",[("egg","Secrets")],"Known extras.",[["name","Secret"],["desc","What it is"]])]
    return make("gta1", worlds_old.gta1, {}, "GTA 1 and London", "Liberty City, San Andreas, Vice City and London", "Original drawing: each city as a top-down grid", S,
                [("lc","Liberty City"),("sa","San Andreas"),("vc","Vice City"),("lon","London")], ms, cats, ex,
                disclaimer="Fan-made and unofficial. Our sources only give the chapter structure for GTA 1 and the London packs, not every mission, so this section is an overview.")

# ===================================================================== Red Dead Redemption (2010)
def rdr():
    S = {"_defs": {"pushsq": {"title": "Push Square: Red Dead Redemption all missions", "url": "https://www.pushsquare.com/guides/red-dead-redemption-all-missions"},
                   "fandom-un": {"title": "Red Dead Wiki: Undead Nightmare", "url": "https://reddead.fandom.com/wiki/Undead_Nightmare"}}, "missions": ["pushsq"]}
    names = ["Exodus in America","New Friends Old Problems","Obstacles in Our Path","This Is Armadillo USA","Political Realities in Armadillo","Justice in Pikes Basin","Women and Cattle",
             "Wild Horses Tamed Passions","A Tempest Looms","Old Swindlerer Blues","Spare the Rod, Spoil the Bandit","The Burning","Hanging Bonnie MacFarlane","You Shall Not Give False Testimony",
             "Exhuming and Other Fine Hobbies","Liars Cheats and Other Proud Americans","Can a Swindler Change His Spots","The Sport of Kings and Liars","A Frenchman A Welshman and An Irishman",
             "Man Is Born Unto Trouble","A Gentle Drive with Friends","Let the Dead Bury Their Dead","On Shaky's Ground","The Assault on Fort Mercer","We Shall Be Together in Paradise",
             "The Gunslingers Tragedy","Landon Ricketts Rides Again","Lucky in Love","The Mexican Wagon Train","Civilization at Any Price","The Demon Drink","Empty Promises","Mexican Caesar",
             "My Sisters Keeper","Must a Savior Die","Cowards Die Many Times","Father Abraham","Captain De Santas Downfall","The Great Mexican Train Robbery","Gates of El Presidio","An Appointed Time",
             "Bear One Anothers Burden","At Home with Dutch","Great Men Are Not Always Wise","For Purely Scientific Reasons","The Prodigal Son Returns to Yale","And You Will Know the Truth",
             "And the Truth Will Set You Free","The Outlaws Return","Pestilence","Old Friend New Problems","By Sweat and Toil","A Continual Feast","John Marston and Son","Wolves Dogs and Sons",
             "Spare the Love Spoil the Child","The Last Enemy That Shall Be Destroyed"]
    ms = []
    for i, n in enumerate(names):
        ch, area = ("na", "Armadillo") if i < 24 else ("np", "Chuparosa") if i < 41 else ("we", "Blackwater") if i < 49 else ("bh", "Beecher's Hope")
        if n in ("Exodus in America",): area = "Armadillo"
        if n == "The Assault on Fort Mercer": area = "Fort Mercer"
        if n in ("New Friends Old Problems","Obstacles in Our Path","Women and Cattle","Wild Horses Tamed Passions","Hanging Bonnie MacFarlane"): area = "MacFarlane's Ranch"
        if n in ("Gates of El Presidio", "An Appointed Time"): area = "Escalera"
        ms.append((n, "", area, ch, "Final mission." if i == 56 else ""))
    for n in ["Love in the Time of Plague","Curious Tales from Blackwater","Get Back in That Hole, Partner","A Cure for Most of What Ails You","American Imperialism","Mother Superior Blues","A Civilized Man","On a Pale Horse"]:
        ms.append((n, "", "Beecher's Hope" if n.startswith("Love") else "Blackwater" if "Blackwater" in n else "Armadillo", "un", "Undead Nightmare."))
    strangers = ["American Appetites","American Lobbyist","Aztec Gold","California","Deadalus and Son","Eva in Peril","Flowers for a Lady","Funny Man","I Know You","Jenny's Faith","Let No Man Put Asunder",
                 "Lights, Camera, Action","Love Is the Opiate","Poppycock","The Prohibitionist","Remember My Family","Water and Honesty","Who Are You to Judge?","The Wronged Woman"]
    spots = ["Armadillo","Blackwater","Chuparosa","Thieves' Landing","MacFarlane's Ranch","Tumbleweed","Escalera","Blackwater"]
    ex = [("side","stranger",n,spots[i % len(spots)],{"desc":"Stranger mission.","src":["pushsq"]}) for i, n in enumerate(strangers)]
    cats = [cat("side","Stranger missions",[("stranger","Strangers")],"The 19 Stranger missions. Our source lists names only, so pins are spread across the main towns as placeholders.",[["name","Stranger mission"],["area","Pin area"]],nav="Strangers")]
    return make("rdr", lambda: worlds.frontier("rdr1"), {}, "RDR", "the frontier, 1911", "Original drawing of the 1911 frontier, shapes and spots approximate", S,
                [("na","New Austin"),("np","Nuevo Paraiso"),("we","West Elizabeth"),("bh","Beecher's Hope"),("un","Undead Nightmare")], ms, cats, ex,
                disclaimer="Fan-made and unofficial. Our source lists missions without givers or towns, so pins follow the region where each part of the story is set.")

# ===================================================================== Red Dead Revolver (2004)
def rdrev():
    S = {"_defs": {"wiki": {"title": "Wikipedia: Red Dead Revolver", "url": "https://en.wikipedia.org/wiki/Red_Dead_Revolver"}}, "missions": ["wiki"]}
    ms = [("Widow's Patch","Sheriff O'Grady","Widow's Patch","s","Red takes down Bloody Tom's gang; the wounded sheriff is taken to Brimstone."),
          ("Brimstone bounties","Sheriff Bartlett","Brimstone","s","Bounties from the sheriff; Red meets Jack Swift and Annie Stoakes, whose ranch is burned."),
          ("Daren's camp and mines","Shadow Wolf and the Buffalo Soldier","Daren's mine camp","s","Red is captured and forced to work; allies free him and Colonel Daren falls."),
          ("Diego's camp","","Diego's camp","s","Javier Diego is defeated, then an armored train chase."),
          ("Brimstone quick-draw contest","","Brimstone","s","The governor's true identity comes out at the contest."),
          ("Griffon's mansion","","Griffon's mansion","s","The final duel with Governor Griffon.")]
    ex = [("places","town","Brimstone","Brimstone",{"desc":"The hub town between levels; shops and bounties.","exact":True,"src":["wiki"]})]
    cats = [cat("places","Places",[("town","Towns")],"The main hub.",[["name","Place"],["desc","About"]])]
    guides = [{"id":"cast","tab":"Characters","title":"Playable characters","src":["wiki"],"intro":"Red Dead Revolver lets you play as several characters in different chapters.","blocks":[
        {"h":"Who you play","list":["Red Harlow, bounty hunter","Jack Swift, trick shooter","Annie Stoakes, rancher","Javier Diego","Shadow Wolf","The Buffalo Soldier"]}]}]
    return make("rdrev", worlds_old.revolver, {}, "Red Dead Revolver", "Brimstone and the frontier", "Original drawing of a small frontier around Brimstone; not a real game map", S,
                [("s","Story")], ms, cats, ex, guides,
                disclaimer="Fan-made and unofficial. Red Dead Revolver is played level by level, not in an open world, so this map is only a guide to the story's places.")

ALL = {"gta3": gta3, "gtaa": gtaa, "gta4": gta4, "gtactw": ctw, "gtasa": gtasa, "gtavcs": gtavcs, "gta2": gta2, "gta1": gta1, "rdr": rdr, "rdrev": rdrev}

# ===================================================================== additions after the second research pass
def gtavc():
    S = {"_defs": {"gtawiki": {"title": "GTA Wiki: Missions in GTA Vice City", "url": "https://gta.wiki/w/Missions_in_GTA_Vice_City"},
                   "gtaintel": {"title": "GTA Intel: Vice City 100% completion", "url": "https://gtaintel.com/news/vice-city-100-percent-completion-guide"},
                   "gtaintel-prop": {"title": "GTA Intel: Vice City property guide", "url": "https://gtaintel.com/news/vice-city-property-empire-guide"}},
         "missions": ["gtawiki"]}
    raw = "In The Beginning...|-|Viceport;An Old Friend|Sonny Forelli|Ocean Beach;The Party|Ken Rosenberg|Washington Beach;Back Alley Brawl|Ken Rosenberg|Washington Beach;Jury Fury|Ken Rosenberg|Washington Beach;Riot|Ken Rosenberg|Washington Beach;Four Iron|Avery Carrington|Leaf Links;Demolition Man|Avery Carrington|Washington Beach;Treacherous Swine|Juan Cortez|Vice Point;Mall Shootout|Juan Cortez|North Point Mall;Guardian Angels|Juan Cortez|Washington Beach;The Chase|Ricardo Diaz|Starfish Island;Phnom Penh '86|Ricardo Diaz|Starfish Island;The Fastest Boat|Ricardo Diaz|Viceport;Supply & Demand|Ricardo Diaz|Starfish Island;Sir, Yes Sir!|Juan Cortez|Viceport;Two Bit Hit|Avery Carrington|Washington Beach;Death Row|Kent Paul|Vice Point;All Hands On Deck!|Juan Cortez|Viceport;Rub Out|Lance Vance|Starfish Island;Cap the Collector|Print Works|Downtown;Keep Your Friends Close...|Tommy Vercetti|Starfish Island"
    ms = []
    for i, x in enumerate(raw.split(";")):
        n, g, a = x.split("|"); ms.append((n, "" if g == "-" else g, a, "s" if i < 20 else "e", "Final mission." if n.startswith("Keep") else ""))
    assets = [("Pole Position Club","Washington Beach","$30,000; one asset mission."),("Malibu Club","Vice Point","$120,000; needed for the bank job; four asset missions."),
              ("Sunshine Autos","Little Haiti","$50,000; street races and four car import lists."),("Print Works","Downtown","$70,000; counterfeit cash missions."),
              ("Cherry Popper Ice Cream","Little Havana","$20,000; ice cream van deliveries."),("Kaufman Cabs","Little Haiti","$40,000; four taxi missions."),
              ("Boatyard","Viceport","$10,000; two boat missions."),("InterGlobal Films","Prawn Island","$60,000; five film missions."),
              ("Vercetti Estate","Starfish Island","Given after Rub Out; main safehouse."),("Ocean View Hotel","Ocean Beach","The first safehouse.")]
    ex = [("places","asset",n,a,{"desc":d,"src":["gtaintel-prop"]}) for n, a, d in assets]
    cats = [cat("places","Assets and safehouses",[("asset","Assets")],"Businesses Tommy can buy, with their price and missions.",[["name","Asset"],["area","Area"],["desc","Price and missions"]],nav="Assets"),
            cat("collectibles","Collectibles and 100%",[("set","Sets")],"Vice City's collectibles and 100% items.",[["name","Item"]],
                tables=[table("Hidden package rewards (100 packages)",["Packages","Reward"],[(10,"Body armor"),(20,"Chainsaw"),(30,"Python"),(40,"Flamethrower"),(50,"Sniper rifle"),(60,"Minigun"),(70,"Rocket launcher"),(80,"Sea Sparrow"),(90,"Rhino tank"),(100,"Hunter helicopter and $100,000")]),
                        table("Other 100% items",["Item","Count"],[("Rampages",35),("Unique stunt jumps",36),("Store robberies",15),("Street races",6),("Sunshine Autos import lists",4)])])]
    return make("gtavc", worlds_old.vc, {}, "Vice City", "Vice City, 1986", "Original drawing of Vice City, shapes and spots approximate", S,
                [("s","The story"),("e","The ending")], ms, cats, ex,
                disclaimer="Fan-made and unofficial. Our sources list the main story missions; asset and phone missions are on the Assets page. Pins sit near each giver on our drawing.")

def gtalcs():
    S = {"_defs": {"gtawiki": {"title": "GTA Wiki: Missions in GTA Liberty City Stories", "url": "https://gta.wiki/w/Missions_in_GTA_Liberty_City_Stories"}}, "missions": ["gtawiki"]}
    P = "Introduction|-;Home Sweet Home|-;Slacker|Vincenzo Cilli;Dealing Revenge|Vincenzo Cilli;Snuff|Vincenzo Cilli;Smash and Grab|Vincenzo Cilli;Hot Wheels|Vincenzo Cilli;Bone Voyeur!|JD O'Toole;Don in 60 Seconds|JD O'Toole;A Volatile Situation|JD O'Toole;Blow Up 'Dolls'|JD O'Toole;Snappy Dresser|Mrs. Cipriani;Big Rumble in Little China|Mrs. Cipriani;Grease Sucho|Mrs. Cipriani;Dead Meat|Mrs. Cipriani;No Son of Mine|Mrs. Cipriani;The Offer|Salvatore Leone;Ho Selecta!|Salvatore Leone;Frighteners|Salvatore Leone;Rollercoaster Ride|Salvatore Leone;Shop 'til You Strop|Maria Latore;Taken for a Ride|Maria Latore;Booby Prize|Maria Latore;Biker Heat|Maria Latore;Overdose of Trouble|Maria Latore;Contra-Banned|Salvatore Leone;Salvatore's Salvation|JD O'Toole;The Guns of Leone|JD O'Toole;Calm Before the Storm|JD O'Toole;The Made Man|JD O'Toole;The Portland Chainsaw Masquerade|Vincenzo Cilli;Sindacco Sabotage|Salvatore Leone;The Trouble With Triads|Salvatore Leone;Driving Mr Leone|Salvatore Leone"
    St = "A Walk in the Park|Salvatore Leone;Making Toni|Salvatore Leone;The Morgue Party Candidate|Donald Love;Steering the Vote|Donald Love;Cam-Pain|Donald Love;Friggin' the Riggin'|Donald Love;Love & Bullets|Donald Love;Counterfeit Count|Donald Love;L.C. Confidential|Ned Burner;The Passion of the Heist|Ned Burner;Karmageddon|Ned Burner;False Idols|Ned Burner;Caught in the Act|Salvatore Leone;Search and Rescue|Salvatore Leone;Taking the Peace|Salvatore Leone;Shoot the Messenger|Salvatore Leone;Sayonara Sindaccos|Leon McAffrey;The Whole 9 Yardies|Leon McAffrey;Crazy '69'|Leon McAffrey;Night of the Livid Dreads|Leon McAffrey;Munitions Dump|Leon McAffrey;Love on the Rocks|Donald Love"
    Sv = "Rough Justice|Salvatore Leone;Dead Reckoning|Salvatore Leone;Shogun Showdown|Salvatore Leone;Panlantic Land Grab|Donald Love;Stop the Press|Donald Love;Morgue Party Resurrection|Donald Love;More Deadly Than the Male|Toshiko Kasen;Cash Clash|Toshiko Kasen;A Date With Death|Toshiko Kasen;Cash in Kazuki's Chips|Toshiko Kasen;No Money, Mo' Problems|8-Ball;Bringing the House Down|8-Ball;Love on the Run|Donald Love;The Shoreside Redemption|Salvatore Leone;The Sicilian Gambit|Salvatore Leone"
    ms = []
    for lst, ch, area in ((P, "p", "Portland"), (St, "s", "Staunton Island"), (Sv, "v", "Shoreside Vale")):
        for x in lst.split(";"):
            n, g = x.split("|"); ms.append((n, "" if g == "-" else g, area, ch, "Final mission." if n == "The Sicilian Gambit" else ""))
    return make("gtalcs", worlds_old.lc3d, {}, "Liberty City Stories", "Liberty City, 1998", "Original drawing of Liberty City (3D era), shapes and spots approximate", S,
                [("p","Portland"),("s","Staunton Island"),("v","Shoreside Vale")], ms,
                disclaimer="Fan-made and unofficial. Our source groups missions by giver and island, so the order within an island may differ slightly from the game.")

TBOGT = "I Luv LC|Tony Prince;Practice Swing|Tony Prince;Chinese Takeout|Tony Prince;Momma's Boy|Adriana Yanira Lopez;Corner Kids|Armando Torres and Henrique Bardas;Clocking Off|Armando Torres and Henrique Bardas;Sexy Time|Yusuf Amir;High Dive|Yusuf Amir;Caught With Your Pants Down|Yusuf Amir;Kibbutz Number One|Mori Kibbutz;This Ain't Checkers|Mori Kibbutz;No. 3|Mori Kibbutz;Bang Bang|Tony Prince;Blog This!...|Tony Prince;Frosting on the Cake|Tony Prince;Boulevard Baby|Tony Prince;...Blog This!|Tony Prince;Not So Fast|Tony Prince;Ladies' Night|Tony Prince;Going Deep|Ray Bulgarin;Dropping In|Ray Bulgarin;In the Crosshairs|Ray Bulgarin;For the Man Who Has Everything|Yusuf Amir;Ladies Half Price|Tony Prince;Party's Over|Rocco Pelosi;Departure Time|Tony Prince"
_gta4 = gta4
def gta4():
    G, cfg = _gta4()
    cfg["sources"]["gtawiki-tbogt"] = {"title": "GTA Wiki: Missions in The Ballad of Gay Tony", "url": "https://gta.wiki/w/Missions_in_The_Ballad_of_Gay_Tony"}
    cfg["categories"][0]["subs"].append({"id": "tbogt", "label": "The Ballad of Gay Tony"})
    n0 = len(G.items)
    for i, x in enumerate(TBOGT.split(";")):
        n, g = x.split("|")
        G.add("missions", "tbogt", n, "Star Junction", order=n0 + i + 1, num=str(n0 + i + 1), chapter="The Ballad of Gay Tony", giver=g, desc="The Ballad of Gay Tony episode (Luis Lopez).",
              approach=TIPS[i % 4], src=["gtawiki-tbogt"], areaNote="start spot is approximate")
    cfg["disclaimer"] = cfg["disclaimer"].replace(" The Ballad of Gay Tony missions are not in yet.", " The Ballad of Gay Tony list follows our source's grouping by giver.")
    return G, cfg
ALL.update({"gtavc": gtavc, "gtalcs": gtalcs, "gta4": gta4})

if __name__ == "__main__":
    import sys, json, os
    only = sys.argv[1:] or list(ALL)
    for k in only:
        G, cfg = ALL[k](); G.write(cfg)
