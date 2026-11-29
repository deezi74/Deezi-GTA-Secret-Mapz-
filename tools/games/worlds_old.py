"""Original stylized drawings of the older games' worlds (our own approximations)."""
from worlds import catmull, ellipse, rect, blocks, road, lbl, inside
import random

def isl(pts, seed, wob=18, n=4): return catmull(pts, n=n, wob=wob, seed=seed)

def grid_roads(x0, y0, x1, y1, step, kind="main"):
    out = []
    x = x0 + step
    while x < x1: out.append({"k": kind, "p": [[x, y0], [x, y1]]}); x += step
    y = y0 + step
    while y < y1: out.append({"k": kind, "p": [[x0, y], [x1, y]]}); y += step
    return out

def finish(wid, name, bounds, land, water=(), parks=(), desert=(), farms=(), mountains=(), urban=(), tarmac=(), blocksv=(), roads=(), labels=()):
    return {"id": wid, "name": name, "bounds": bounds, "land": list(land), "water": list(water), "parks": list(parks), "desert": list(desert),
            "farms": list(farms), "mountains": list(mountains), "urban": list(urban), "tarmac": list(tarmac), "blocks": list(blocksv), "roads": list(roads), "labels": list(labels)}

# ---------- Liberty City, 3D era (GTA III 2001, LCS 1998, Advance 2000)
def lc3d():
    portland = isl([(3900,600),(4600,450),(5500,700),(5650,1600),(5450,2550),(4600,2700),(3950,2400),(3800,1500)], 101)
    staunton = isl([(2050,400),(2900,250),(3500,500),(3550,1600),(3400,2750),(2600,2900),(2000,2300),(1900,1200)], 102)
    shoreside = isl([(0,500),(1300,350),(1750,900),(1700,2100),(1500,2950),(600,3050),(0,2800)], 103)
    land = [portland, staunton, shoreside]
    urban = [rect(3950,500,5500,2600), rect(2050,350,3450,2800), rect(1000,1900,1650,2700), rect(0,2200,700,2900)]
    tarmac = [rect(150,550,1350,1250)]
    parks = [ellipse(2800,1750,260,320,seed=104), ellipse(900,2350,300,200,seed=105)]
    mountains = [[900,2700,450,.5]]
    water = [ellipse(950,2800,200,110,seed=106)]
    b = []
    b += blocks(rect(3950,500,5500,2600), 70, 40, fill=.85, hmin=4, hmax=10, seed=107, land=land)
    b += blocks(rect(2050,350,3450,2800), 66, 30, fill=.88, hmin=6, hmax=18, peaks=[(2700,1100,350,70),(2500,2200,250,30)], seed=108, land=land, holes=[parks[0]])
    b += blocks(rect(1000,1900,1650,2700), 60, 50, fill=.6, hmin=3, hmax=7, seed=109, land=land)
    b += blocks(rect(0,2200,700,2900), 70, 60, fill=.5, hmin=3, hmax=6, seed=110, land=land)
    roads = [road("hwy", [(3550,1250),(3900,1200)], n=1), road("hwy", [(1700,1600),(2000,1650)], n=1), road("hwy", [(3500,2400),(3950,2300)], n=1),
             road("main", [(4000,2300),(4700,1800),(5300,1000)]), road("main", [(2100,2600),(2700,1600),(3300,600)]), road("main", [(400,1300),(1200,2000),(1300,2800)]),
             road("rail", [(4000,2450),(4500,2000),(4700,1300),(4500,600)]), road("runway", [(250,700),(1250,1000)], n=1), road("runway", [(300,1150),(1200,800)], n=1)]
    labels = [lbl("Portland",4700,1600,"region"),lbl("Staunton Island",2750,1500,"region"),lbl("Shoreside Vale",850,1800,"region"),
      lbl("Portland Harbor",4500,2400),lbl("Saint Mark's",4150,1950),lbl("Chinatown",4600,1800),lbl("Red Light District",4750,1400),lbl("Portland View",5050,1550),
      lbl("Hepburn Heights",4300,1300),lbl("Trenton",4100,900),lbl("Atlantic Quays",5100,700),lbl("Callahan Point",4500,550),lbl("Harwood",4100,2300),lbl("Portland Beach",5400,2000),
      lbl("Belleville Park",2800,1750),lbl("Bedford Point",2450,1200),lbl("Newport",2900,1050),lbl("Rockford",2400,2400),lbl("Liberty Campus",2500,2000),
      lbl("Aspatria",2850,2600),lbl("Fort Staunton",3050,1500),lbl("Torrington",3000,750),lbl("Francis International Airport",750,900,"city"),
      lbl("Pike Creek",1300,2400),lbl("Wichita Gardens",900,2300),lbl("Cedar Grove",250,2650),lbl("Cochrane Dam",950,2850),lbl("Callahan Bridge",3720,1230)]
    return finish("lc3d","Liberty City (3D era)",{"minX":-300,"maxX":5900,"minY":0,"maxY":3300},land,water,parks,mountains=mountains,urban=urban,tarmac=tarmac,blocksv=b,roads=roads,labels=labels)

# ---------- Vice City (VC 1986, VCS 1984)
def vc():
    east = isl([(2400,200),(3000,100),(3350,700),(3300,2500),(3400,4300),(3100,4900),(2500,4800),(2450,3000),(2350,1200)], 121)
    west = isl([(0,0),(1500,-100),(1900,800),(1800,2400),(1950,4000),(1600,4900),(0,4900)], 122)
    star = isl([(1950,1850),(2250,1850),(2250,2150),(1950,2150)], 123, wob=10)
    prawn = isl([(1950,3450),(2200,3450),(2250,3800),(1950,3800)], 124, wob=10)
    leaf = isl([(1950,2650),(2250,2650),(2250,2950),(1950,2950)], 125, wob=10)
    land = [east, west, star, prawn, leaf]
    urban = [rect(2450,200,3300,4800), rect(300,1300,1800,4700), star, prawn]
    tarmac = [rect(150,0,1400,1100)]
    parks = [leaf, ellipse(2950,3300,150,200,seed=126)]
    b = []
    b += blocks(rect(2450,200,3300,4800), 70, 36, fill=.85, hmin=4, hmax=12, peaks=[(2900,1600,300,25)], seed=127, land=land, holes=parks)
    b += blocks(rect(300,1200,1800,4700), 70, 36, fill=.85, hmin=4, hmax=12, peaks=[(900,4300,300,60)], seed=128, land=land)
    b += blocks(star, 80, 80, fill=.7, hmin=4, hmax=6, seed=129)
    b += blocks(prawn, 70, 60, fill=.7, hmin=4, hmax=9, seed=130)
    roads = [road("hwy",[(1800,2000),(2450,2000)],n=1), road("hwy",[(1800,3600),(2450,3600)],n=1), road("hwy",[(1850,1000),(2400,900)],n=1),
             road("main",[(2600,300),(2650,2500),(2700,4600)]), road("main",[(500,1300),(900,2800),(1000,4600)]),
             road("runway",[(300,250),(1300,700)],n=1), road("runway",[(250,700),(1200,300)],n=1)]
    labels = [lbl("Vice Beach",2900,2400,"region"),lbl("Mainland",900,2600,"region"),lbl("Ocean Beach",2900,800,"city"),lbl("Washington Beach",2900,1700,"city"),
      lbl("Vice Point",2900,3100,"city"),lbl("North Point Mall",2950,4200),lbl("Downtown",900,4300,"city"),lbl("Little Haiti",900,2800,"city"),lbl("Little Havana",900,1900,"city"),
      lbl("Viceport",1350,1350),lbl("Escobar International Airport",700,500,"city"),lbl("Starfish Island",2100,2000),lbl("Prawn Island",2100,3600),lbl("Leaf Links",2100,2800),
      lbl("Ocean Drive",3150,1200),lbl("Hyman Memorial Stadium",500,4500)]
    return finish("vc","Vice City",{"minX":-300,"maxX":3700,"minY":-300,"maxY":5200},land,parks=parks,urban=urban,tarmac=tarmac,blocksv=b,roads=roads,labels=labels)

# ---------- San Andreas (2004), game-like coordinates (-3000..3000)
def sa04():
    land = [isl([(-2950,-2950),(2950,-2950),(2950,2950),(-2950,2950)], 141, wob=30)]
    water = [ellipse(-1900,1550,800,180,rot=-6,seed=142), ellipse(-800,2050,280,180,seed=143), ellipse(2000,-1000,200,120,seed=144),
             isl([(-1250,1450),(-1050,1450),(-950,500),(-1100,-500),(-1300,-600),(-1250,500)], 145, wob=10)]
    desert = [ellipse(300,2000,1100,800,seed=146), ellipse(-1600,2400,800,400,seed=147)]
    parks = [ellipse(-2200,-1700,650,600,seed=148), ellipse(-800,-1500,600,500,seed=149), ellipse(400,-400,600,400,seed=150), ellipse(1200,-750,300,200,seed=151)]
    farms = [ellipse(1700,150,800,350,seed=152)]
    mountains = [[-2300,-1650,750,1.0],[-800,-1600,500,.4],[1100,-700,350,.35],[-400,1600,400,.35],[2300,2700,350,.3]]
    ls, sf, lv = rect(150,-2800,2950,-850), rect(-2950,-500,-1350,1350), rect(950,700,2950,2950)
    urban = [ls, sf, lv, rect(-200,1000,200,1300), rect(2100,-100,2500,200), rect(600,-650,800,-450), rect(-2300,-2500,-2000,-2300), rect(-2650,2200,-2350,2450)]
    tarmac = [rect(1350,-2650,2150,-2350), rect(-1650,-650,-1150,250), rect(1300,1250,1700,1700), rect(150,2350,550,2650)]
    b = []
    b += blocks(ls, 66, 30, fill=.85, hmin=4, hmax=12, peaks=[(1500,-1300,280,60)], seed=153, land=land, holes=[tarmac[0]])
    b += blocks(sf, 60, 28, ang=0, fill=.85, hmin=5, hmax=14, peaks=[(-1800,800,250,55)], seed=154, land=land, holes=[tarmac[1]])
    b += blocks(lv, 70, 34, fill=.8, hmin=4, hmax=12, peaks=[(2100,1500,260,45)], seed=155, land=land, holes=[tarmac[2]])
    for i, z in enumerate(urban[3:]): b += blocks(z, 50, 40, fill=.6, hmin=3, hmax=6, seed=160+i, land=land)
    roads = [road("hwy",[(2800,-1300),(1600,-1500),(400,-1600),(-500,-1100),(-1200,-900),(-1600,-200)]), road("hwy",[(1600,-1300),(1650,-400),(1700,600),(1500,1300),(1800,2700)]),
             road("hwy",[(-1600,-200),(-1700,1500),(-2600,1900),(-2400,2700),(-1000,2600),(300,2700),(1400,2700)]), road("main",[(400,-600),(200,1100),(0,2400)]),
             road("main",[(2300,50),(1300,250),(650,-550)]), road("runway",[(1400,-2450),(2100,-2450)],n=1), road("runway",[(-1600,-350),(-1200,50)],n=1),
             road("runway",[(1350,1450),(1650,1550)],n=1), road("runway",[(200,2500),(500,2500)],n=1),
             road("rail",[(2500,-2300),(1800,-1700),(700,-400),(-700,-700),(-1500,-200),(-1900,300)]), road("rail",[(1700,-700),(2700,800),(2800,2000)])]
    labels = [lbl("Los Santos",1500,-1600,"region"),lbl("San Fierro",-2150,450,"region"),lbl("Las Venturas",2000,1900,"region"),lbl("Red County",1200,-100,"region"),
      lbl("Bone County",300,1900,"region"),lbl("Tierra Robada",-1500,2350,"region"),lbl("Flint County",-700,-1700,"region"),lbl("Whetstone",-2300,-2200,"region"),
      lbl("Grove Street",2500,-1670),lbl("Idlewood",1950,-1750),lbl("East Los Santos",2350,-1250),lbl("Downtown Los Santos",1500,-1250,"city"),lbl("Vinewood",1100,-1000),
      lbl("Richman",500,-1100),lbl("Santa Maria Beach",500,-1800),lbl("Verdant Bluffs",1100,-2100),lbl("Los Santos International",1750,-2500,"city"),lbl("Ocean Docks",2700,-2400),
      lbl("El Corona",1850,-2000),lbl("Willowfield",2400,-1950),lbl("Jefferson",2150,-1250),lbl("Glen Park",1950,-1200),lbl("Los Flores",2650,-1300),lbl("East Beach",2800,-1450),
      lbl("Mulholland",1200,-700),lbl("Market",1100,-1400),lbl("Commerce",1550,-1650),lbl("Palomino Creek",2300,50,"city"),lbl("Montgomery",1300,250,"city"),
      lbl("Dillimore",700,-550,"city"),lbl("Blueberry",200,-150,"city"),lbl("Flint Range",-500,-1200),lbl("Leafy Hollow",-1000,-1600),lbl("Back o Beyond",-900,-2300),
      lbl("Mount Chiliad",-2300,-1650,"city"),lbl("Angel Pine",-2150,-2400,"city"),lbl("Downtown San Fierro",-1800,700,"city"),lbl("Doherty",-2050,150),lbl("Garcia",-2350,50),
      lbl("Chinatown",-2200,700),lbl("Juniper Hill",-2450,850),lbl("Calton Heights",-2200,1150),lbl("Easter Basin",-1550,250),lbl("Easter Bay Airport",-1400,-300,"city"),
      lbl("Avispa Country Club",-2650,-300),lbl("Hashbury",-2500,-100),lbl("Battery Point",-2650,1300),lbl("Bayside",-2500,2350,"city"),lbl("El Quebrados",-1400,2600,"city"),
      lbl("Las Barrancas",-800,1550,"city"),lbl("Las Payasadas",-200,2700,"city"),lbl("Fort Carson",0,1150,"city"),lbl("Verdant Meadows",350,2500),lbl("Area 69",200,1850),
      lbl("Big Ear",-300,1550),lbl("The Strip",2050,1600,"city"),lbl("Redsands",1800,2100),lbl("Come-A-Lot",2200,1100),lbl("Four Dragons Casino",2000,1000),
      lbl("Caligula's Palace",2200,1650),lbl("Las Venturas Airport",1500,1450,"city"),lbl("Prickle Pine",1700,2700),lbl("Rockshore",2300,800),lbl("Sherman Dam",-800,2050)]
    return finish("sa04","San Andreas (2004)",{"minX":-3100,"maxX":3100,"minY":-3100,"maxY":3100},land,water,parks,desert,farms,mountains,urban,tarmac,b,roads,labels)

# ---------- Liberty City, HD era (GTA IV 2008, Chinatown Wars 2009)
def lc4():
    alg = isl([(2050,250),(2450,200),(2750,900),(2800,2200),(2700,3500),(2450,3650),(2250,2800),(2050,1500)], 171)
    east = isl([(3000,0),(4300,-100),(5600,600),(5700,2100),(5200,3300),(3900,3300),(3300,2700),(3050,1500)], 172)
    bohan = isl([(2750,3700),(3500,3550),(3800,4100),(3500,4650),(2850,4600),(2700,4100)], 173)
    ald = isl([(0,300),(1500,200),(1800,1200),(1750,2800),(1500,4300),(300,4400),(0,3800)], 174)
    colony = isl([(2950,1900),(3050,1900),(3100,2400),(2950,2400)], 175, wob=6)
    charge = isl([(3100,3050),(3450,3050),(3450,3350),(3100,3350)], 176, wob=8)
    happy = isl([(1750,250),(1900,250),(1900,450),(1750,450)], 177, wob=6)
    land = [alg, east, bohan, ald, colony, charge, happy]
    parks = [ellipse(2500,2800,170,350,rot=8,seed=178), ellipse(4000,2200,260,200,seed=179), ellipse(3350,3200,150,120,seed=180)]
    tarmac = [rect(4500,2300,5400,3100)]
    urban = [alg, rect(3050,0,4600,1700), rect(3200,1500,5000,3200), bohan, rect(300,400,1600,4200)]
    b = []
    b += blocks(alg, 46, 22, ang=0, fill=.92, hmin=8, hmax=20, peaks=[(2350,2300,300,90),(2250,800,250,80)], seed=181, land=land, holes=parks[:1])
    b += blocks(rect(3050,0,4600,1700), 56, 26, fill=.85, hmin=4, hmax=9, peaks=[(3200,1400,200,30)], seed=182, land=land)
    b += blocks(rect(3200,1500,5000,3200), 56, 30, fill=.8, hmin=4, hmax=9, seed=183, land=land, holes=[tarmac[0], parks[1]])
    b += blocks(bohan, 54, 28, fill=.85, hmin=4, hmax=10, seed=184, land=land)
    b += blocks(rect(300,400,1600,4200), 56, 30, fill=.8, hmin=4, hmax=12, peaks=[(1300,1600,250,40)], seed=185, land=land)
    roads = [road("hwy",[(2700,1100),(3100,1000)],n=1), road("hwy",[(2750,2000),(3300,2100)],n=1), road("hwy",[(2650,3300),(2900,3750)],n=1),
             road("hwy",[(1700,1500),(2100,1600)],n=1), road("hwy",[(1700,3000),(2300,3100)],n=1), road("main",[(2150,400),(2400,1800),(2550,3500)]),
             road("main",[(3200,300),(3800,1200),(4600,2000),(5300,2600)]), road("main",[(400,600),(900,2000),(1100,4000)]), road("runway",[(4600,2500),(5300,2900)],n=1)]
    labels = [lbl("Algonquin",2450,1700,"region"),lbl("Broker",3700,700,"region"),lbl("Dukes",4300,2500,"region"),lbl("Bohan",3200,4100,"region"),lbl("Alderney",900,2300,"region"),
      lbl("Star Junction",2350,2250),lbl("Middle Park",2500,2800),lbl("Chinatown",2250,800),lbl("Little Italy",2300,1100),lbl("The Triangle",2350,1600),lbl("Northwood",2500,3350),
      lbl("Castle Gardens",2150,400),lbl("Hove Beach",3600,200),lbl("Firefly Island",3950,50),lbl("Beechwood City",3400,900),lbl("Downtown Broker",3200,1400),
      lbl("Francis International Airport",4950,2700,"city"),lbl("Meadows Park",4000,2200),lbl("Steinway",3800,2950),lbl("East Island City",3350,2100),lbl("Cerveza Heights",4300,1700),
      lbl("South Bohan",3050,3750),lbl("Chase Point",3300,4400),lbl("Alderney City",1300,1600,"city"),lbl("Acter",1000,2800),lbl("Port Tudor",900,600),lbl("Leftwood",1300,3700),
      lbl("Westdyke",600,3900),lbl("Berchem",400,2100),lbl("Colony Island",3020,2150),lbl("Charge Island",3270,3200),lbl("Happiness Island",1820,350)]
    return finish("lc4","Liberty City (HD era)",{"minX":-300,"maxX":6000,"minY":-400,"maxY":4900},land,parks=parks,urban=urban,tarmac=tarmac,blocksv=b,roads=roads,labels=labels)

# ---------- GTA 2 Anywhere City and GTA 1 cities: top-down grid cities, side by side
def grid_world(wid, name, cities, seed):
    land, urban, b, roads, labels, parks, water = [], [], [], [], [], [], []
    for i, (title, x0, sub) in enumerate(cities):
        x1, y0, y1 = x0 + 2000, 0, 2000
        L = isl([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], seed + i, wob=25)
        land.append(L); urban.append(rect(x0 + 60, y0 + 60, x1 - 60, y1 - 60))
        parks.append(ellipse(x0 + 1400, 1400, 180, 150, seed=seed + 20 + i)); water.append(ellipse(x0 + 500, 500, 160, 110, seed=seed + 40 + i))
        b += blocks(rect(x0 + 60, 60, x1 - 60, 1940), 70, 40, fill=.85, hmin=4, hmax=12, peaks=[(x0 + 1000, 1000, 300, 30)], seed=seed + 60 + i, land=[L], holes=parks[-1:] + water[-1:])
        roads += grid_roads(x0, 0, x1, 2000, 330)
        labels.append(lbl(title, x0 + 1000, 1850, "region"))
        for j, s in enumerate(sub): labels.append(lbl(s, x0 + 350 + (j % 3) * 650, 1300 - (j // 3) * 700, "district"))
    return finish(wid, name, {"minX": -300, "maxX": cities[-1][1] + 2300, "minY": -300, "maxY": 2300}, land, water, parks, urban=urban, blocksv=b, roads=roads, labels=labels)

def ac2(): return grid_world("ac2", "Anywhere City", [("Downtown", 0, ["Zaibatsu turf", "Yakuza turf", "Loonies turf"]), ("Residential", 2600, ["Zaibatsu turf", "Rednecks turf", "SRS Scientists turf"]),
                                                     ("Industrial", 5200, ["Zaibatsu turf", "Russian Mafia turf", "Krishna turf"])], 200)
def gta1(): return grid_world("gta1", "GTA 1 and London", [("Liberty City", 0, []), ("San Andreas", 2600, []), ("Vice City", 5200, []), ("London", 7800, [])], 220)

OLD = {"lc3d": lc3d, "vc": vc, "sa04": sa04, "lc4": lc4, "ac2": ac2, "gta1": gta1}

# ---------- Red Dead Revolver (2004): a small drawn frontier around Brimstone
def revolver():
    land = [isl([(-2000,-2000),(6000,-2000),(6000,5000),(-2000,5000)], 251, wob=20)]
    water = [ellipse(3600,3600,500,250,seed=252)]
    rivers = [road("river",[(-200,1800),(1200,2000),(2600,2600),(3600,3500)])]
    desert = [ellipse(1500,800,1800,900,seed=253)]
    mountains = [[400,3400,900,.8],[3800,600,700,.6],[4600,2800,500,.5]]
    parks = [ellipse(1000,3300,600,400,seed=254)]
    towns = {"Brimstone":(2000,1500,300,220),"Widow's Patch":(600,600,180,130),"Daren's mine camp":(3700,800,200,150),"Diego's camp":(3300,2300,180,140),"Griffon's mansion":(4600,3600,160,120)}
    urban, b, labels = [], [], []
    for i,(n,(x,y,rx,ry)) in enumerate(towns.items()):
        z = rect(x-rx,y-ry,x+rx,y+ry); urban.append(z); b += blocks(z, 44, 34, fill=.6, hmin=3, hmax=6, seed=260+i, land=land); labels.append(lbl(n,x,y,"city"))
    roads = [road("main",[(600,600),(1300,1000),(2000,1500),(2700,1900),(3300,2300),(4000,3000),(4600,3600)]), road("main",[(2000,1500),(3000,1200),(3700,800)]),
             road("rail",[(-500,1300),(2000,1350),(4200,1700),(5500,2600)])]
    labels += [lbl("The frontier",1800,2700,"region"),lbl("Lake",3600,3600,"water")]
    w = finish("rdrev","The Red Dead Revolver frontier",{"minX":-300,"maxX":5600,"minY":-300,"maxY":4400},land,water,parks,desert,(),mountains,urban,(),b,roads,labels)
    w["rivers"] = rivers; return w
OLD["rdrev"] = revolver
