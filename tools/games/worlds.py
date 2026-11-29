#!/usr/bin/env python3
"""Original stylized world drawings for the non-GTA-6 games.

Every shape here is drawn by hand for Deezi GTA Secret Mapz: coastlines, lakes,
rivers, hills, roads and city blocks are approximations made from memory of
each game's layout, not traced from Rockstar's map art. Coordinates are in each
game's own units (x east, y north). The browser draws them with js/vecmap.js.
"""
import json, math, os, random

def catmull(pts, n=6, closed=True, wob=0.0, seed=1):
    """Smooth a control polygon into a curve, with a little coastal wobble."""
    rnd = random.Random(seed)
    out = []
    m = len(pts)
    rng = range(m) if closed else range(m - 1)
    for i in rng:
        p0 = pts[(i - 1) % m] if closed or i > 0 else pts[0]
        p1 = pts[i]; p2 = pts[(i + 1) % m]
        p3 = pts[(i + 2) % m] if closed or i + 2 < m else pts[-1]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            x = .5 * ((2*p1[0]) + (-p0[0]+p2[0])*t + (2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2 + (-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3)
            y = .5 * ((2*p1[1]) + (-p0[1]+p2[1])*t + (2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2 + (-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)
            if wob and k:
                x += rnd.uniform(-wob, wob); y += rnd.uniform(-wob, wob)
            out.append([round(x), round(y)])
    if not closed: out.append([round(pts[-1][0]), round(pts[-1][1])])
    return out

def ellipse(cx, cy, rx, ry, rot=0, n=40, wob=0.06, seed=3):
    rnd = random.Random(seed); out = []; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for i in range(n):
        a = 2 * math.pi * i / n; f = 1 + rnd.uniform(-wob, wob)
        x, y = rx * f * math.cos(a), ry * f * math.sin(a)
        out.append([round(cx + x*c - y*s), round(cy + x*s + y*c)])
    return out

def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]

def inside(pt, poly):
    x, y = pt; ins = False; j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]; xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi: ins = not ins
        j = i
    return ins

def blocks(zone, size, gap, ang=0, fill=.85, hmin=4, hmax=14, peaks=(), seed=7, land=None, holes=()):
    """City blocks inside a zone polygon, laid out on a street grid: [cx, cy, w, h, angle, height].
    The grid's streets are collected in city.STREETS."""
    from city import district, STREETS
    st, bl = district(zone, ang, size + gap, size + gap, hmin, hmax, seed, land=land, holes=holes, peaks=peaks, fill=min(1, fill + .05), gap=gap, split=.45)
    STREETS.extend(st)
    return bl

def road(kind, pts, n=5): return {"k": kind, "p": catmull(pts, n=n, closed=False)}

def lbl(name, x, y, kind="district"): return {"name": name, "x": x, "y": y, "kind": kind}

# ----------------------------------------------------------------- San Andreas (GTA V, 2013)

# GTA V landmarks on their in-game spots: name -> (x, y, width, depth, angle, height[, show label])
SA13_MARKS = {
 "Maze Bank Tower": (-75,-820,70,70,0,120), "FIB Building": (130,-750,62,62,0,95), "Union Depository": (10,-660,95,70,0,30),
 "Mission Row police station": (440,-982,70,55,0,12), "Pillbox Hill Medical Center": (300,-585,80,60,0,22), "Legion Square": (180,-950,8,8,0,1),
 "Maze Bank Arena": (-250,-2000,260,200,0,14), "Premium Deluxe Motorsport": (-56,-1096,50,38,0,5), "Vanilla Unicorn": (128,-1300,40,36,0,5),
 "Los Santos Customs": (-365,-131,42,36,0,5), "Lifeinvader": (-1046,-236,60,48,0,12), "Richards Majestic studios": (-1100,-480,210,150,20,8),
 "Del Perro Pier": (-1700,-1120,330,42,40,2), "Kortz Center": (-2250,250,150,110,0,10), "Galileo Observatory": (-420,1150,85,50,0,10),
 "Vinewood sign": (700,1200,170,14,0,6), "Vinewood Bowl": (690,580,100,80,0,4), "Diamond Casino": (925,45,120,90,0,30),
 "Michael's house": (-813,179,50,40,0,8), "Franklin's house": (7,537,40,30,0,7), "Franklin's aunt's house": (-14,-1438,22,16,0,4),
 "Trevor's trailer": (1974,3815,22,9,30,3), "Lester's house": (1274,-1720,22,16,0,4), "Lester's garment factory": (716,-962,80,60,0,8),
 "Vangelico": (-630,-236,30,25,0,6), "Blaine County Savings": (-110,6460,32,26,45,6), "Epsilon Center": (-695,40,50,40,0,8),
 "Tequi-la-la": (-560,280,26,20,0,5), "Bolingbroke Penitentiary": (1700,2600,180,140,0,10), "Humane Labs": (3550,3700,200,120,0,10),
 "Sandy Shores Airfield hangar": (1700,3250,60,40,0,8), "LSIA terminal": (-1040,-2740,260,80,60,14), "Hen House": (-300,6260,30,24,0,4),
 "Yellow Jack Inn": (1990,3050,30,22,0,4), "Palmer-Taylor Power Station": (2750,1500,130,70,0,12), "Paleto sawmill": (-560,5300,110,60,0,8),
 "O'Neil farm": (2440,4970,40,30,0,5), "Ten Cent Theater": (395,-710,30,40,0,8), "Tivoli Cinema": (-1420,-210,34,40,0,8),
 "Doppler Cinema": (330,180,34,40,0,8), "Davis fire station": (200,-1640,40,36,0,6), "Rogers Salvage & Scrap": (-500,-1700,120,80,0,4),
 "Towing impound": (400,-1640,70,60,0,3), "Downtown Cab Co.": (900,-150,60,42,0,6), "Merryweather dock": (480,-3150,80,60,0,8),
 "Land Act Dam": (1650,0,220,30,60,10), "Grand Senora satellite station": (2050,2950,60,60,0,8), "Lighthouse": (3430,5170,12,12,0,14),
 "Chiliad summit tram station": (450,5580,30,24,0,5), "Fort Zancudo control tower": (-2350,3050,24,24,0,16), "Fort Zancudo hangars": (-2100,3200,180,60,15,10),
 "Golf club house": (-1370,60,40,30,0,6), "Smoke on the Water": (-1170,-1570,22,18,0,4), "Floyd's apartment": (-1150,-1520,40,30,40,12),
 "Ammu-Nation (Pillbox)": (20,-1110,26,20,0,4,0), "Ammu-Nation (Cypress Flats)": (810,-2155,26,20,0,4,0), "Ammu-Nation (Vinewood)": (250,-50,26,20,0,4,0),
 "Ammu-Nation (Sandy Shores)": (1690,3760,26,20,0,4,0), "Ammu-Nation (Paleto Bay)": (-330,6080,26,20,0,4,0), "Ammu-Nation (Chumash)": (-3170,1085,26,20,0,4,0),
 "Ammu-Nation (Route 68)": (-1115,2700,26,20,0,4,0), "Ammu-Nation (Little Seoul)": (-660,-935,26,20,0,4,0), "Ammu-Nation (La Mesa)": (840,-1030,26,20,0,4,0),
 "Ammu-Nation (Palomino)": (2570,295,26,20,0,4,0), "Ammu-Nation (Hawick)": (-1310,-390,26,20,0,4,0),
}
SA13_POI = []

def sa13_city(land, ls, hills, lsia, port, golf, majors):
    from city import district, landmarks, clear
    D = []  # zone, angle, block w, block h, min height, max height, seed, extra
    D.append((rect(-500,-1250,380,-560), 0, 95, 95, 8, 26, 101, {"peaks": [(-75,-820,330,85),(130,-750,200,60)], "split": .3}))   # Pillbox Hill, Downtown
    D.append((rect(380,-1250,1000,-560), 0, 110, 90, 5, 14, 102, {}))                                                             # Mission Row, Textile City, La Mesa
    D.append((rect(-1000,-1250,-500,-560), 0, 85, 85, 5, 18, 103, {}))                                                           # Little Seoul
    D.append((rect(-420,-2000,700,-1250), 0, 110, 80, 3, 6, 104, {"fill": .9, "split": .7}))                                      # Strawberry, Davis, Rancho, Chamberlain
    D.append((rect(-1500,-1700,-1000,-850), 40, 90, 70, 3, 9, 105, {}))                                                          # Vespucci, Vespucci Canals
    D.append((rect(-1900,-850,-1250,-400), 40, 95, 80, 5, 16, 106, {}))                                                         # Del Perro
    D.append((rect(-1250,-560,-500,120), 10, 110, 95, 5, 16, 107, {"split": .5}))                                                # Rockford Hills, Burton, Morningwood
    D.append((rect(-500,-560,700,330), 0, 100, 90, 5, 14, 108, {}))                                                              # Hawick, Alta, Downtown Vinewood, West Vinewood
    D.append((rect(700,-700,1400,-250), -25, 90, 80, 3, 6, 109, {"split": .8}))                                                 # Mirror Park
    D.append((rect(380,-2550,1500,-1500), 0, 170, 120, 4, 9, 110, {"split": .4, "fill": .8}))                                   # Cypress Flats, El Burro, La Mesa south
    D.append((port, 0, 160, 110, 5, 10, 111, {"split": .5, "fill": .85}))                                                       # Port of Los Santos, Elysian Island
    towns = [(rect(1500,3500,2100,3900), 30, 120, 100, 2, 5, 120, {"fill": .55}),     # Sandy Shores
             (rect(1650,4650,2550,5100), 10, 160, 130, 2, 5, 121, {"fill": .35}),     # Grapeseed
             (rect(-450,6000,250,6550), 45, 110, 95, 3, 7, 122, {"fill": .7}),        # Paleto Bay
             (rect(300,2580,800,2780), 0, 110, 90, 2, 5, 123, {"fill": .5}),          # Harmony
             (rect(-3200,880,-2950,1180), 30, 90, 80, 3, 6, 124, {"fill": .7}),       # Chumash
             (rect(1550,2520,1850,2700), 0, 110, 90, 2, 5, 125, {"fill": .4}),
             (rect(3450,3600,3700,3800), 0, 100, 80, 3, 6, 126, {"fill": .5})]
    marks, poi = landmarks(SA13_MARKS)
    SA13_POI[:] = poi
    avoid = [(m[0], m[1], max(m[2], m[3]) * .7) for m in marks]
    streets, bl = [], []
    for zone, ang, sx, sy, h0, h1, seed, kw in D + towns:
        z = [p for p in zone]
        st, b = district(z, ang, sx, sy, h0, h1, seed, land=land, holes=[hills, lsia, golf] + ([port] if zone is not port else []), avoid=avoid, roads=majors, **kw)
        # keep Los Santos districts inside the city outline
        if seed < 120:
            b = [q for q in b if inside((q[0], q[1]), ls) or inside((q[0], q[1]), port)]
            st = [r for r in st if any(inside(pt, ls) or inside(pt, port) for pt in r["p"][::3])]
        streets += st; bl += b
    return clear(bl, marks) + marks, streets

def sa13(online=False):
    coast = [(1350,-3350),(700,-3250),(150,-3150),(-400,-3350),(-1050,-3650),(-1700,-3500),(-2100,-3050),(-1950,-2550),
             (-1650,-2150),(-1450,-1750),(-1380,-1450),(-1600,-1200),(-1800,-1000),(-2050,-650),(-2350,-300),(-2700,150),
             (-3050,550),(-3250,1050),(-3150,1600),(-2900,2150),(-2700,2600),(-2850,3050),(-2700,3500),(-2350,4050),
             (-1950,4550),(-1500,5050),(-1000,5600),(-500,6100),(-250,6550),(150,7100),(600,7150),(1100,6800),(1650,6650),
             (2300,6600),(2900,6400),(3400,6000),(3650,5300),(3850,4600),(3700,3900),(3600,3300),(3300,2600),(3000,1900),
             (2850,1200),(2900,500),(2700,-200),(2600,-900),(2350,-1600),(1950,-2150),(1700,-2700),(1500,-3100)]
    land = [catmull(coast, n=5, wob=28, seed=11)]
    water = [ellipse(950, 4150, 1050, 470, rot=12, seed=4),                 # Alamo Sea
             ellipse(-1950, 2650, 560, 190, rot=-6, wob=.15, seed=5),       # Lago Zancudo
             ellipse(1830, 280, 230, 170, rot=30, seed=6)]                  # Land Act Reservoir
    rivers = [road("river", [(1150,-50),(950,-650),(780,-1300),(720,-2000),(520,-2600),(420,-3150)]),
              road("river", [(-300,2900),(-900,2780),(-1450,2680)]),
              road("river", [(-2350,4650),(-1500,4450),(-800,4520),(-150,4330),(300,4150)]),
              road("river", [(1830,280),(1650,0),(1350,-250),(1150,-50)])]
    ls = [(-1650,-1500),(-1950,-850),(-2250,-400),(-1600,-150),(-1000,330),(-300,330),(450,280),(1250,30),(1350,-700),
          (1300,-1800),(1550,-2400),(1250,-3150),(250,-3050),(-400,-2350),(-1050,-2250),(-1400,-1850)]
    lsia = rect(-1950,-3350,-850,-2300)
    port = rect(250,-3250,1450,-2600)
    hills = ellipse(150, 900, 1350, 520, rot=8, seed=8)
    parks = [hills, ellipse(-1700,1900,700,500,seed=9), ellipse(-650,5350,900,600,rot=30,seed=10),
             ellipse(-1300,4350,700,350,rot=10,seed=12), ellipse(-500,1900,700,400,seed=13), ellipse(-2600,850,450,350,seed=14)]
    desert = [ellipse(1600,2850,1100,520,rot=8,seed=15), ellipse(450,3400,650,260,seed=16)]
    farms = [ellipse(2150,4850,520,300,rot=-10,seed=17)]
    mountains = [[500,5600,1150,1.0],[2950,5300,700,.65],[-1050,4150,520,.55],[2850,4100,850,.7],[2250,-350,850,.6],
                 [200,950,900,.38],[-1650,1850,750,.45],[-550,1900,750,.5],[-2700,850,500,.45],[2650,-1100,550,.4],
                 [2150,1800,450,.28],[-2300,4300,500,.45],[3300,1200,400,.35]]
    golf = ellipse(-1270, 60, 260, 170, rot=15, seed=18)
    parks.append(golf)
    roads = [
        road("hwy", [(-1900,-650),(-2250,-330),(-2800,250),(-3130,900),(-3050,1700),(-2700,2350),(-2550,3000),(-2300,3800),(-1700,4700),(-950,5550),(-380,6150),(150,6560),(900,6520),(1700,6450),(2500,6300),(3000,5900),(3150,5300),(2950,4500),(2650,3600),(2380,2800),(2550,2000),(2600,1200),(2450,500),(2100,0),(1450,-650),(1100,-1150),(1150,-2000),(950,-2700)]),
        road("hwy", [(-1900,-650),(-1200,-720),(-600,-700),(500,-820),(1250,-900)]),
        road("hwy", [(-300,-1250),(400,-1350),(1150,-1300)]),
        road("hwy", [(-450,-2050),(-200,-1300),(-150,-500),(-250,300),(-200,900),(150,1900),(300,2600)]),
        road("main", [(-2600,2950),(-1600,2950),(-600,2830),(300,2700),(900,2700),(1500,2900),(1800,3350),(1950,3700)]),
        road("main", [(1950,3700),(2400,3900),(2700,3600)]),
        road("main", [(1000,3450),(1400,4600),(1700,4900),(2100,5100),(2400,5200)]),
        road("main", [(-1200,-2250),(-1100,-1700),(-800,-1100),(-400,-600),(150,-250),(400,300)]),
        road("main", [(-2250,-400),(-1500,-120),(-800,200),(-200,250)]),
        road("main", [(600,250),(800,900),(1300,1700),(1650,2500)]),
        road("rail", [(900,-2700),(1650,-1500),(2550,-450),(2700,1200),(2450,2800),(2050,3650),(2450,4600),(2200,5700),(1200,6450),(250,6420),(-300,6180)]),
        road("rail", [(-2050,-1550),(-1000,-1000),(-200,-700),(700,-600),(1300,-600)]),
        road("runway", [(-1700,-3220),(-1050,-2550)], n=1), road("runway", [(-1550,-3360),(-900,-2690)], n=1),
        road("runway", [(-1850,-2900),(-1150,-2900)], n=1), road("runway", [(1250,3120),(1850,3280)], n=1),
        road("runway", [(-2750,3270),(-1950,3070)], n=1),
    ]
    blocksv, streets = sa13_city(land, ls, hills, lsia, port, golf, roads + rivers)
    roads = streets + roads
    labels = [lbl("Los Santos",-300,-1250,"region"),lbl("Blaine County",1100,4900,"region"),lbl("Los Santos County",-1900,1350,"region"),
        lbl("Pacific Ocean",-3600,-1500,"water"),lbl("Alamo Sea",950,4150,"water"),
        lbl("Downtown",-150,-850,"city"),lbl("Vinewood",300,180,"city"),lbl("Rockford Hills",-900,-40),lbl("Vespucci",-1150,-1300,"city"),
        lbl("Del Perro",-1550,-650),lbl("Pacific Bluffs",-2050,-320),lbl("Richman",-1600,280),lbl("Burton",-450,-150),lbl("Little Seoul",-700,-950),
        lbl("Strawberry",-150,-1400),lbl("Davis",50,-1700),lbl("Rancho",400,-1750),lbl("La Mesa",780,-1050),lbl("Mirror Park",1100,-500),
        lbl("El Burro Heights",1450,-2050),lbl("Cypress Flats",850,-2300),lbl("Elysian Island",200,-2750),lbl("Terminal",1050,-3000),
        lbl("Los Santos International Airport",-1350,-2950,"city"),lbl("Mission Row",420,-1000),lbl("Textile City",380,-700),
        lbl("Vinewood Hills",400,1000,"city"),lbl("Tongva Hills",-1700,2000),lbl("Banham Canyon",-2650,750),lbl("Chumash",-3100,1050,"city"),
        lbl("Great Chaparral",-500,1900),lbl("Harmony",550,2700,"city"),lbl("Grand Senora Desert",1450,2900,"city"),
        lbl("Bolingbroke Penitentiary",1700,2600),lbl("Sandy Shores",1850,3720,"city"),lbl("Grapeseed",2050,4900,"city"),
        lbl("Mount Chiliad",500,5600,"city"),lbl("Paleto Bay",-150,6300,"city"),lbl("Paleto Forest",-650,5400),lbl("Mount Gordo",2950,5350),
        lbl("San Chianski Mountain Range",2850,4100),lbl("Humane Labs",3550,3700),lbl("Raton Canyon",-1300,4400),lbl("Mount Josiah",-1050,4100),
        lbl("Fort Zancudo",-2250,3150,"city"),lbl("Lago Zancudo",-1950,2650),lbl("Stab City",50,3650),lbl("Palomino Highlands",2650,-900),
        lbl("Tataviam Mountains",2250,-300),lbl("Land Act Dam",1650,0),lbl("Davis Quartz",2900,2800),lbl("Ron Alternates Wind Farm",2300,1800),
        lbl("Palmer-Taylor Power Station",2750,1500),lbl("Procopio Beach",1600,6600),lbl("Galileo Observatory",-420,1150)]
    labels += SA13_POI
    towns = [rect(1500,3500,2100,3900),rect(1650,4650,2550,5100),rect(-450,6000,250,6550),rect(300,2580,800,2780),rect(-3200,880,-2950,1180)]
    urban = [catmull(ls, n=4, closed=True)] + towns
    tarmac = [lsia, rect(-2780,2980,-1880,3380), rect(1200,3080,1900,3330), port]
    w = {"id": "sa13", "name": "San Andreas (2013)", "bounds": {"minX": -4000, "maxX": 4400, "minY": -4000, "maxY": 7700},
         "land": land, "water": water, "rivers": rivers, "parks": parks, "desert": desert, "farms": farms,
         "mountains": mountains, "urban": urban, "tarmac": tarmac, "blocks": blocksv, "roads": roads, "labels": labels}
    if online:
        isl = catmull([(4300,-4400),(4700,-4300),(5100,-4550),(5350,-5000),(5300,-5500),(5050,-5900),(4700,-5950),(4450,-5600),(4250,-5100),(4150,-4700)], n=6, wob=22, seed=41)
        w["id"] = "sa13o"; w["name"] = "San Andreas and Cayo Perico"
        w["bounds"] = {"minX": -4000, "maxX": 5800, "minY": -6300, "maxY": 7700}
        w["land"] = land + [isl]
        w["parks"] = parks + [ellipse(4800,-5050,350,420,seed=42)]
        w["mountains"] = mountains + [[4750,-4950,320,.45]]
        w["urban"] = urban + [rect(4850,-5900,5200,-5600)]; w["tarmac"] = tarmac + [rect(4250,-4620,4600,-4380)]
        w["blocks"] = blocksv + blocks(rect(4850,-5900,5200,-5600), 60, 40, fill=.7, hmin=4, hmax=9, seed=43) + blocks(rect(4400,-4650,4700,-4400), 70, 50, fill=.5, hmin=3, hmax=6, seed=44)
        w["roads"] = roads + [road("runway", [(4280,-4560),(4560,-4400)], n=1), road("main", [(4450,-4520),(4600,-4900),(4800,-5300),(5000,-5700)])]
        w["labels"] = labels + [lbl("Cayo Perico",4800,-4950,"region"),lbl("El Rubio's compound",5030,-5760),lbl("Airstrip",4420,-4480),lbl("Main dock",4950,-5250),lbl("North dock",4950,-4450)]
    return w


# ----------------------------------------------------------------- The frontier (RDR2 1899, RDO, RDR 1911)
def frontier(kind="rdr2"):
    """kind: rdr2 (story), rdo (online), rdr1 (1911: Nuevo Paraiso playable, the east out of bounds)."""
    land = [[(-2500,10000),(8000,10000),(8300,7900),(8650,7000),(8900,6300),(8650,5800),(8950,5200),(9150,4600),(9000,4000),(8900,3400),(9050,2800),
             (8900,2200),(8500,1500),(7700,1150),(6900,1000),(6100,850),(5300,950),(4800,700),(4700,-2500),(-2500,-2500)]]
    land = [catmull(land[0][1:-1] and land[0], n=4, closed=True, wob=22, seed=51)]
    water = [ellipse(5250,2300,900,430,rot=-8,seed=52), ellipse(6000,6500,380,200,rot=10,seed=53), ellipse(1900,4100,300,170,seed=54),
             ellipse(3000,6100,260,150,seed=55), ellipse(4000,6850,220,120,seed=56), ellipse(6900,4600,200,140,seed=57)]
    rivers = [road("river",[(3800,6000),(4300,5200),(4600,4200),(4800,3200),(5000,2650)]), road("river",[(7300,6400),(7600,5000),(7800,4000),(8300,3300),(8700,3000)]),
              road("river",[(6050,2250),(7000,2300),(7800,2700),(8600,2950)]), road("river",[(3200,4900),(3300,3500),(3600,2700),(4400,2350)]),
              road("river",[(4500,2050),(3600,1300),(2600,750),(1300,520),(0,420)]), road("river",[(2600,5400),(2300,4700),(1950,4250)])]
    parks = [ellipse(1600,2800,850,600,rot=-10,seed=58), ellipse(2200,4400,750,500,seed=59), ellipse(5900,5300,850,480,rot=8,seed=60),
             ellipse(7400,5700,750,620,seed=61), ellipse(3600,5200,600,400,seed=62), ellipse(900,3600,700,700,seed=63)]
    swamp = [ellipse(7950,2150,700,450,seed=64), ellipse(8250,3750,480,380,seed=65), ellipse(7550,3400,420,280,seed=66)]
    desert = [ellipse(1500,1150,1700,650,rot=4,seed=67), ellipse(3000,350,2400,330,seed=68)]
    farms = [ellipse(5500,4300,950,480,rot=-6,seed=69), ellipse(6500,2700,700,420,seed=70), ellipse(2800,2000,700,450,seed=71)]
    mountains = [[2500,6350,1300,1.0],[4800,6250,1100,.9],[1700,6750,650,1.0],[7400,5600,800,.55],[6000,5300,650,.45],[1600,2700,800,.5],
                 [800,1000,520,.4],[1900,850,450,.35],[2650,4500,520,.4],[3500,5600,700,.7],[600,5200,900,.85],[600,3800,700,.6]]
    towns = {"Saint Denis":(8500,3000,560,420,.95), "Valentine":(4700,4600,230,170,.6), "Strawberry":(2200,3900,200,150,.6), "Blackwater":(3200,2300,300,220,.7),
             "Rhodes":(6600,2600,250,190,.65), "Annesburg":(8000,6100,230,170,.55), "Van Horn Trading Post":(8700,5000,200,150,.5), "Emerald Ranch":(6200,4300,180,130,.5),
             "Armadillo":(1500,1000,240,170,.65), "Tumbleweed":(400,1100,180,140,.55), "Thieves' Landing":(3200,1600,170,130,.5), "Lagras":(7600,3400,120,90,.4),
             "Wapiti":(5800,6700,150,110,.35), "Manzanita Post":(1700,2900,110,80,.4), "MacFarlane's Ranch":(2100,1500,150,110,.45), "Butcher Creek":(7100,6400,120,90,.35)}
    if kind == "rdr1":
        towns.update({"Chuparosa":(2900,250,220,160,.6), "Escalera":(1300,200,250,170,.6), "Casa Madrugada":(4100,300,160,120,.5)})
    blocksv, urban = [], []
    for i,(n,(x,y,rx,ry,f)) in enumerate(towns.items()):
        z = rect(x-rx,y-ry,x+rx,y+ry); urban.append(z)
        if n == "Saint Denis":
            blocksv += blocks(z, 48, 26, ang=0, fill=f, hmin=3, hmax=9, peaks=[(x,y,220,22)], seed=80+i, land=land)
    roads = [road("main",[(4700,4600),(3600,4300),(2200,3900)]), road("main",[(4700,4600),(5400,4450),(6200,4300)]), road("main",[(6600,2600),(7600,2800),(8500,3000)]),
             road("main",[(4700,4600),(5600,3600),(6600,2600)]), road("main",[(3200,2300),(2600,3000),(2200,3900)]), road("main",[(3200,2300),(2400,1600),(1500,1000),(400,1100)]),
             road("main",[(8000,6100),(8700,5000),(8500,3000)]), road("main",[(6200,4300),(7200,5200),(8000,6100)]), road("main",[(3200,2300),(4200,2000),(5000,1600),(5900,1900),(6600,2600)]),
             road("main",[(4700,4600),(4300,5500),(3800,6200),(2600,6600),(1400,6900)]),
             road("rail",[(8500,3000),(7600,3000),(6600,2700),(6000,3200),(5400,4000),(4700,4500),(4000,4400),(3400,4100),(3100,3000),(3200,2300)]),
             road("rail",[(5400,4000),(6500,4600),(7300,5300),(8000,6100)]), road("rail",[(3200,2300),(2400,1500),(1500,1000)])]
    from city import main_street, seg_dist
    def town_angle(x, y):
        best = (1e9, 0)
        for r in roads:
            if r["k"] != "main": continue
            for a, b in zip(r["p"], r["p"][1:]):
                d = seg_dist((x, y), a, b)
                if d < best[0]: best = (d, math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])))
        return round(best[1]) if best[0] < 150 else 0
    for i,(n,(x,y,rx,ry,f)) in enumerate(towns.items()):
        if n == "Saint Denis": continue
        L_, A_ = 2*max(rx, ry)*.9, town_angle(x, y)
        st, bl = main_street(x, y, L_, A_, 300+i, fill=min(.95, f + .3), hmax=6)
        ca, sa = math.cos(math.radians(A_)), math.sin(math.radians(A_))
        urban[i] = [[round(x + u*ca - v*sa), round(y + u*sa + v*ca)] for u, v in ((-L_*.55,-L_*.32),(L_*.55,-L_*.32),(L_*.55,L_*.32),(-L_*.55,L_*.32))]
        blocksv += [b + [2] for b in bl]
        if not any(r["k"] == "main" and any(seg_dist((x, y), a, b) < 150 for a, b in zip(r["p"], r["p"][1:])) for r in roads): roads.append(st[0])
        roads.append(st[1]) if len(st) > 1 else None
    labels = [lbl("Ambarino",3500,6700,"region"),lbl("New Hanover",6300,4900,"region"),lbl("Lemoyne",7100,2750,"region"),lbl("West Elizabeth",2600,3300,"region"),
              lbl("New Austin",1500,1350,"region"),lbl("Flat Iron Lake",5250,2300,"water"),lbl("Grizzlies",3300,6250,"city"),lbl("The Heartlands",5400,4200,"city"),
              lbl("Bayou Nwa",7950,2100,"city"),lbl("Roanoke Ridge",7400,5650,"city"),lbl("Cumberland Forest",5900,5250,"city"),lbl("Big Valley",2300,4450,"city"),
              lbl("Tall Trees",1550,2650,"city"),lbl("Great Plains",2800,1950,"city"),lbl("Scarlett Meadows",6450,2350,"city"),lbl("Bluewater Marsh",8250,3800),
              lbl("Hennigan's Stead",2200,1750),lbl("Cholla Springs",1900,900),lbl("Gaptooth Ridge",700,1050),lbl("Rio Bravo",900,600),
              lbl("Dakota River",4500,4800),lbl("Kamassa River",7700,4700),lbl("Lannahechee River",7000,2200),lbl("San Luis River",2600,620),
              lbl("Mount Hagen",1700,6800),lbl("Colter",1400,6900),lbl("O'Creagh's Run",6000,6500),lbl("Lake Owanjila",1900,4100),lbl("Lake Isabella",3000,6100),
              lbl("Horseshoe Overlook",5000,4900),lbl("Clemens Point",5800,2650),lbl("Shady Belle",7900,2600),lbl("Beaver Hollow",7200,5450),
              lbl("Braithwaite Manor",6750,2250),lbl("Caliga Hall",6100,2900),lbl("Fort Wallace",4100,5100),lbl("Wallace Station",4000,4400),
              lbl("Fort Mercer",350,1450),lbl("Beecher's Hope",2700,2050),lbl("Heartland Oil Fields",5900,4500),lbl("Pronghorn Ranch",3800,5000)]
    labels += [lbl(n,x,y,"city") for n,(x,y,_,_,_) in towns.items()]
    tarmac = []
    w = {"id": {"rdr2":"frontier99","rdo":"frontier99","rdr1":"frontier11"}[kind], "bounds": {"minX": -300, "maxX": 10000, "minY": -300, "maxY": 7700}, "land": land, "water": water, "rivers": rivers,
         "parks": parks + swamp, "desert": desert, "farms": farms, "mountains": mountains, "urban": urban, "tarmac": tarmac, "blocks": blocksv,
         "roads": roads, "labels": labels}
    if kind in ("rdr2", "rdo"):
        g = catmull([(9250,950),(9650,1050),(9800,700),(9550,350),(9200,450)], n=6, wob=15, seed=90)
        w["land"] = land + [g]; w["parks"] = w["parks"] + [ellipse(9500,700,180,150,seed=91)]
        w["labels"] = labels + [lbl("Guarma (far out at sea)",9500,700,"region"),lbl("Nuevo Paraiso (off limits)",2400,300,"city"),lbl("Gulf of Mexico",8800,800,"water")]
        w["name"] = "The frontier (1899)"
    else:
        w["labels"] = [l for l in labels if l["name"] not in ("Shady Belle","Clemens Point","Beaver Hollow","Horseshoe Overlook")] + [lbl("Nuevo Paraiso",2600,300,"region"),
                       lbl("Diez Coronas",3800,200),lbl("Perdido",1900,150),lbl("Punta Orgullo",4400,100),lbl("Lemoyne and New Hanover (off limits)",6800,4000,"city")]
        w["name"] = "The frontier (1911)"; w["bounds"] = {"minX": -300, "maxX": 10000, "minY": -900, "maxY": 7700}
        w["land"] = [catmull([(-2500,10000),(8000,10000),(8300,7900),(8650,7000),(8900,6300),(8650,5800),(8950,5200),(9150,4600),(9000,4000),(8900,3400),(9050,2800),(8900,2200),(8500,1500),(7700,1150),(6900,1000),(6100,850),(5300,950),(5000,-300),(4600,-2500),(-2500,-2500)], n=4, wob=22, seed=51)]
        w["offlimits"] = [rect(5600,1100,9300,7500)]
    from frontier_real import realize
    return realize(w, kind)

WORLDS = {"sa13": lambda: sa13(False), "sa13o": lambda: sa13(True), "frontier99": lambda: frontier("rdr2"), "frontier11": lambda: frontier("rdr1")}

BUILDING_WORDS = ("manor", "hall", "belle", "hope", "cabin", "ranch", "penitentiary", "station", "theatre", "center", "office", "store", "camp", "fort", "house",
                  "saloon", "bank", "church", "mill", "plantation", "hotel", "shack", "post", "manor", "mansion", "depot", "farm")
WORLD_LABELS = {}
def place_marks(world_id):
    """Small landmark buildings on the named places a game's pins use, so pins land on a building."""
    out = {}
    places = []
    if world_id == "frontier99":
        import rdr2, rdo   # their PLACES are already on real positions
        places = [rdr2.PLACES, rdo.PLACES]
    lab = WORLD_LABELS.get(world_id, [])
    places.append({l["name"]: (l["x"], l["y"]) for l in lab if l.get("kind") not in ("region", "water", "city", "poi")})
    for P in places:
        for name, (x, y) in P.items():
            n = name.lower()
            if not any(w in n for w in BUILDING_WORDS): continue
            big = any(w in n for w in ("ranch", "penitentiary", "plantation", "fort", "farm"))
            out[name] = (x, y, 70 if big else 32, 50 if big else 24, 0, 6 if big else 4)
    return out

def write_all(out_dir, only=None):
    from city import landmarks, clear, near_road, STREETS, split_streets
    os.makedirs(out_dir, exist_ok=True)
    import worlds_old
    for k, f in worlds_old.OLD.items(): WORLDS.setdefault(k, f)
    for k, f in WORLDS.items():
        if only and k not in only: continue
        STREETS.clear()
        w = f()
        if not w.pop("_nostreets", False): w["roads"] = list(STREETS) + w["roads"]
        rivers = [r for r in w["roads"] + w.get("rivers", []) if r["k"] == "river"]
        green = w["water"] + (w["parks"] if k not in ("sa13", "sa13o", "frontier99", "frontier11") else [])
        bad = lambda p: any(inside(p, q) for q in green) or near_road(p, 4, rivers)
        sts = split_streets([r for r in w["roads"] if r["k"] == "street"], bad)
        w["roads"] = sts + [r for r in w["roads"] if r["k"] != "street"]
        majors = [r for r in w["roads"] + w.get("rivers", []) if r["k"] in ("hwy", "main", "rail", "runway", "river")]
        green = w["water"] + (w["parks"] if k not in ("sa13", "sa13o", "frontier99", "frontier11") else [])
        bl = [b for b in w["blocks"] if (len(b) > 6 and b[6]) or not (near_road((b[0], b[1]), max(b[2], b[3]) * .5, majors) or any(inside((b[0], b[1]), q) for q in green))]
        WORLD_LABELS[k] = w["labels"]
        pm = place_marks(k)
        if pm:
            mk, lb = landmarks(pm)
            bl = clear(bl, mk) + mk
            names = {l["name"] for l in w["labels"]}
            w["labels"] += [l for l in lb if l["name"] not in names]
        w["blocks"] = bl
        p = os.path.join(out_dir, k + ".json")
        with open(p, "w") as fh: json.dump(w, fh, separators=(",", ":"))
        print("world", k, len(w["blocks"]), "blocks", sum(r["k"] == "street" for r in w["roads"]), "streets", os.path.getsize(p)//1024, "KB")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    write_all(os.path.join(root, "games", "worlds"))
