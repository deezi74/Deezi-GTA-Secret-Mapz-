# Geography in GTA VI game coordinates (metres; x east, y north), matching GTADB's map tiles.
# Area centroids and named spots come from GTADB landmarks (research/gtadb_anchors.json, built by tools/gtadb_import.py).
# MANUAL holds places GTADB hasn't named yet; those positions are our estimates from guide descriptions.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
BOUNDS = {"minX": -12032, "maxX": 5120, "minY": -10240, "maxY": 12032}
MANUAL = {  # name: (x, y, note)
 "bonanza": (-4300, 7300), "bret's hunting lodge": (-2788, 7370), "casanova island": (620, 1550),
 "featherstone islands": (-3500, -6900), "frogswater": (-4300, 4600), "gellhorn": (-5500, 3050),
 "gloriana keys": (571, -1497), "hyde island": (-2700, 8350), "kalaga (west kalaga)": (-4200, 6800), "west kalaga": (-4200, 6800),
 "kenton's area (underwater)": (-2500, -6000), "underwater, east of kenton's": (-2300, -5950), "underwater, southeast of the helicopter": (-2100, -6300),
 "pelican valley": (-4040, -2461), "kingfishers base": (-4600, -2600), "thorp adventures": (-3950, -2550),
 "lawton co. paper mill": (-3600, 7700), "macalister gold mine": (-3100, 6600), "mount hailes country club": (-1700, 5600),
 "peacock estates": (-1202, -1884), "turtle head power station": (-2150, -5450), "vcia": (-2147, -724),
 "vespucci island": (900, 700), "washington island": (1150, 1300), "waxman island": (700, 950),
 "leonida bay": (-3000, -5100), "salton memorial island": (-1000, -800), "selkie hole": (-4282, 2248),
 "north mariana county": (-4600, -1200), "south kelly county": (-5600, 1600), "north kelly county": (-5200, 5200),
 "south vice-dale county": (-1700, -2500), "east lummox county": (-1200, 7300), "north leonard county": (-1600, 5300),
 "south bonanza": (-4300, 7100), "grassrivers": (-4200, -2800), "lake leonida": (-1975, 4732), "lummox county": (-3130, 6963),
 "mount kalaga national park": (-3127, 7300), "leonard county": (-1082, 4396), "kelly county": (-5068, 3480), "mariana county": (-4079, -3322),
 "vice-dale county": (-1200, -900), "vice-dale": (-1200, -900), "tallaloko": (-1718, 7122), "mount hailes": (-1700, 5600), "chuck's tackle & shot": (-2420, -5820), "rusty anchor": (-2271.6, -5256.9), "dino golf": (-4250, 4550),
}
REGIONS = [  # label positions for the six regions
 ("Vice City", -1000, 300), ("Vice Beach", 1800, 1100), ("Port Gellhorn", -6300, 4000), ("Ambrosia", -2900, 3900),
 ("Grassrivers", -4300, -2900), ("Leonida Keys", -4300, -6700), ("Mount Kalaga National Park", -3300, 7900)]
def load():
    A = json.load(open(os.path.join(ROOT, "research", "gtadb_anchors.json")))
    anchors = {}
    for k, (x, y, n) in A["centroids"].items(): anchors[k.lower()] = (x, y, "area", n)
    # Named GTADB landmarks become exact spots only when the name is one place and not a generic word.
    # Natural features (lakes, keys, marshes, canyons) are big, so they count as small areas, not spots.
    from match_landmarks import GENERIC
    lm = json.load(open(os.path.join(ROOT, "data", "landmarks.json"))); F = lm["fields"]; c = {k: F.index(k) for k in F}
    count = {}
    for r in lm["rows"]: count[r[c["name"]].lower()] = count.get(r[c["name"]].lower(), 0) + 1
    BIG = ("lake", "key", "keys", "island", "islands", "bay", "marsh", "canyon", "river", "reservoir", "swamp", "sandbars",
           "mount", "national park", "county", "creek", "sound", "point", "beach", "hole", "bight", "inlet", "springs")
    for k, (x, y) in A["named"].items():
        if k.startswith('"') or k in anchors or k.endswith("?") or count.get(k, 0) != 1 or k in GENERIC: continue
        sub = next((r[c["sub"]] for r in lm["rows"] if r[c["name"]].lower() == k), "")
        words = k.split()
        big = sub == "nature" or any(k.endswith(" " + w) or k.startswith(w + " ") for w in BIG)
        anchors[k] = (x, y, "area", 30) if big else (x, y, "spot", 1)
    for k, (x, y) in MANUAL.items(): anchors.setdefault(k, (x, y, "estimate", 1))
    labels = [{"name": n, "x": x, "y": y, "kind": "region"} for n, x, y in REGIONS]
    regionset = {n.lower() for n, _, _ in REGIONS}
    for k, (x, y, n) in A["centroids"].items():
        if n < 6 or k.lower() in regionset or k.lower().endswith("county") or k in ("Leonida","Prison","Decor District","Shoreline","Route 1") or any(c.isdigit() for c in k) or k.endswith((" Ave", " St", " Dr", " Blvd")): continue
        labels.append({"name": k, "x": x, "y": y, "kind": "city" if n >= 100 else "district"})
    return anchors, {"bounds": BOUNDS, "labels": labels,
        "note": "Base map and place data: gtadb.org and contributors (CC BY 4.0). Positions of this site's entries are matched to named GTADB landmarks where possible; otherwise placed in the town or district guides name."}
