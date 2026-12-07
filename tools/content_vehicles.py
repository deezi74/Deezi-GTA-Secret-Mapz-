"""Everyday GTA 6 vehicle types (tow trucks, work trucks, buses, police, fire, military...) and the full model list.
Reads research/new/vehicle_types.jsonl (type_note lines) and research/new/vehicle_models.jsonl (model lines),
both gathered Dec 2026 from public guides and written in our own words. Spawn pins themselves come from the
vehicle_types item lines through content_new.load() in build.py."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, "research", "new")
# Guide names for stations that GTADB names a little differently (same building).
LM_ALIAS = {"Key Lento Fire Department": "Key Lento Fire Dept", "Watson Bay Fire Station": "Watson Bay Volunteer Fire Rescue",
            "Hamlet City Fire Rescue": "Hamlet City Fire Rescue Department", "Mason Porter Station": "Ambrosia Fire District Mason Porter Station"}
ORDER = ["tow", "work", "service", "emergency", "military", "other"]

def _lines(name):
    f = os.path.join(R, name)
    if not os.path.exists(f): return []
    return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip().startswith("{")]

def types(items, N, sub_of):
    """One row per vehicle type: what models it covers, how to get one, how many spots are pinned, general tips."""
    L = _lines("vehicle_types.jsonl")
    lines = [o for o in L if o.get("type") == "item"]
    out = []
    for t in (o for o in L if o.get("type") == "type_note"):
        k = t["kind"]
        pins = [i for i in items.values() if i.get("kind") == k]
        tips = []
        for o in lines:
            if o.get("kind") != k or o.get("area"): continue
            how = re.sub(r"^General rule( only)?[:;,.]?\s*", "", o.get("how") or "").strip()
            how = how[:1].upper() + how[1:]
            head = (o.get("spot") or o.get("name") or "").rstrip(".")
            txt = f"{head}: {how}" if head and how else (head or how)
            if txt and txt not in tips: tips.append(txt)
        out.append({"kind": k, "group": t["group"], "sub": sub_of[t["group"]], "models": t.get("models") or [],
                    "how": t.get("how") or "", "pinned": len(pins), "tips": tips[:4], "src": N.src_ids(t.get("src"))})
    out.sort(key=lambda r: (ORDER.index(r["group"]) if r["group"] in ORDER else 99, -r["pinned"], r["kind"]))
    return out

def models(N):
    """Every vehicle model guides list, with class, where to find it and price notes."""
    M = _lines("vehicle_models.jsonl")
    rows = [{"name": m["name"], "class": m.get("class") or "", "group": m.get("group") or "other", "where": m.get("where") or "",
             "area": m.get("area") or "", "price": m.get("price") or "", "src": N.src_ids(m.get("src"))}
            for m in M if m.get("type") == "model"]
    rows.sort(key=lambda r: r["name"].lower())
    return {"note": ("Guides disagree on the total (about 345 base models on one wiki, over 550 when every standout variant is counted). "
                     "This list holds every model we could confirm in at least one guide. No dealership sells cars in GTA 6: you steal one, "
                     "then register it with Moses in Port Gellhorn, at a Pay 'n' Spray or through the Scooter Bros app, or sell it to Randy in Balsero. "
                     "Showrooms such as Status Auto Imports in Bayside and the Southside showrooms hold cars worth stealing."),
            "models": rows}
