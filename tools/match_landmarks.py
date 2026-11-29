"""Finds GTA 6 entries whose own text names a GTADB landmark, and pins them on that landmark.

An entry's name, exact-spot note and description often name the place it happens at
("Phil's Ammu-Nation", "Jacob's Tavern", "Mile Zero Air Station"). When that name is a
GTADB landmark (data/landmarks.json, CC BY 4.0) the entry moves to the landmark's
position and becomes an exact spot. Generic names ("Parking Lot", "Pier") and names that
GTADB uses for more than one place are skipped unless the entry's area picks one of them.
Run by tools/build.py before tools/snap.py; prints every match so it can be checked.
"""
import json, os, re, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERIC = {"car park", "parking lot", "pier", "lake", "hospital", "car wash", "gas station", "marina", "beach", "park", "pool",
           "boat ramp", "dock", "bridge", "cell tower", "water tower", "lighthouse", "fleeca", "bank", "motel", "church",
           "bar", "diner", "school", "warehouse", "trailer park", "farm", "radio tower", "airfield", "pawn shop",
           "golf course", "stadium", "football stadium", "baseball field", "tennis court", "basketball court",
           "skate park", "playground", "fire station", "police station", "post office", "library", "laundromat",
           "liquor store", "pharmacy", "supermarket", "construction site", "junkyard", "scrapyard", "airport",
           "helipad", "train station", "bus station", "metro station", "parking garage", "ferry", "canal", "island",
           "restaurant", "hotel", "office", "house", "mansion", "studio", "club", "nightclub", "store", "shop"}
def norm(s): return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9&' ]+", " ", (s or "").lower().replace("’", "'"))).strip()

def run(items):
    lm = json.load(open(os.path.join(ROOT, "data", "landmarks.json")))
    F = lm["fields"]; c = {k: F.index(k) for k in F}
    byname = {}
    for r in lm["rows"]:
        n = norm(r[c["name"]].strip('"?'))
        if len(n) < 6 or n in GENERIC or "demolished" in (r[c["flags"]] or ""): continue
        byname.setdefault(n, []).append(r)
    names = sorted(byname, key=len, reverse=True)
    pats = {n: re.compile(r"(?<![a-z0-9])" + re.escape(n) + r"(?![a-z0-9])") for n in names}
    moved = []
    for it in items:
        if it.get("prec") == "spot": continue
        txt = norm(" ".join(str(it.get(k) or "") for k in ("name", "spot", "desc", "how")))
        area = norm(it.get("area"))
        for n in names:
            if not pats[n].search(txt): continue
            rows = byname[n]
            if len(rows) > 1:  # several places share the name: the entry's area must pick one
                rows = [r for r in rows if norm(r[c["district"]]) in area or norm(r[c["city"]]) in area]
                if len(rows) != 1: continue
            r = rows[0]
            d = math.hypot(r[c["x"]] - it["x"], r[c["y"]] - it["y"])
            it["x"], it["y"] = r[c["x"]], r[c["y"]]
            it["prec"] = "spot"; it["anchor"] = r[c["name"]]; it.pop("snap", None)
            moved.append((it["id"], r[c["name"]], round(d)))
            break
    return moved

def run_generic(items, anchors, reach=1500):
    """For an approximate entry whose spot note names a common kind of place ("the gas station",
    "the water tower", "the warehouse"), look for GTADB places with that name near the entry's
    town. One match makes the pin an exact spot; several put it on the nearest, still approximate."""
    lm = json.load(open(os.path.join(ROOT, "data", "landmarks.json")))
    F = lm["fields"]; c = {k: F.index(k) for k in F}
    by = {}
    for r in lm["rows"]:
        n = norm(r[c["name"]].strip('"?'))
        if n in GENERIC and "demolished" not in (r[c["flags"]] or ""): by.setdefault(n, []).append(r)
    kinds = sorted(by, key=len, reverse=True)
    out = []
    for it in items:
        if it.get("prec") == "spot" or it.get("areaUnknown"): continue
        a = anchors.get(it.get("anchor") or "")
        if not a: continue
        txt = norm(" ".join(str(it.get(k) or "") for k in ("spot", "name")))
        for n in kinds:
            if not re.search(r"(?<![a-z0-9])" + re.escape(n) + r"(?![a-z0-9])", txt): continue
            near = [r for r in by[n] if math.hypot(r[c["x"]] - a[0], r[c["y"]] - a[1]) <= reach]
            if not near: continue
            near.sort(key=lambda r: math.hypot(r[c["x"]] - a[0], r[c["y"]] - a[1]))
            r = near[0]
            it["x"], it["y"] = r[c["x"]], r[c["y"]]
            it["prec"] = "spot" if len(near) == 1 else it["prec"]
            it["snap"] = r[c["name"]] if len(near) > 1 else None
            if it["snap"] is None: it.pop("snap"); it["anchor"] = r[c["name"]].lower()
            out.append((it["id"], n, len(near)))
            break
    return out
