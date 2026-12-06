"""Hand-checked pin corrections for GTA 6 entries.

Each entry moves onto a named GTADB landmark (positions from data/landmarks.json, CC BY 4.0).
Which landmark it is was cross-checked by hand against the entry's own sources and the
printed Stash field guide (Edition 01, 27 Nov 2026) that Dominic shared; nothing else is
taken from that guide. "spot" means the guides put the entry at that place; "area" means it
is somewhere around it, so the pin stays marked approximate.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXES = {  # entry id: (GTADB landmark name, precision, metres east offset so pins don't stack)
    "collectibles-hovercraft-crash-curiosity": ("Abandoned Hovercraft", "spot", 0),
    "collectibles-glide-or-die-hovercraft-magazine-tattoo": ("Abandoned Hovercraft", "area", 8),
    "weapons-woodhatch-ammu-nation": ("Woodhatch Gunsmith", "spot", 0),
    "weapons-woodhatch-longshot": ("Woodhatch Gunsmith", "spot", 5),
    "secrets-crab-research-outpost": ("Gullet Marsh", "area", 0),
}
def run(items):
    lm = json.load(open(os.path.join(ROOT, "data", "landmarks.json"))); F = lm["fields"]; c = {k: F.index(k) for k in F}
    pos = {}
    for r in lm["rows"]: pos.setdefault(r[c["name"]], (r[c["x"]], r[c["y"]]))
    done = []
    for it in items:
        f = FIXES.get(it["id"])
        if not f or f[0] not in pos: continue
        (x, y), prec = pos[f[0]], f[1]
        it["x"], it["y"] = round(x + f[2], 1), round(y, 1)
        it["prec"] = prec; it["anchor"] = f[0].lower(); it.pop("snap", None)
        if prec == "spot": it.pop("areaUnknown", None)
        done.append(it["id"])
    missing = [k for k in FIXES if k not in done]
    return done, missing
