#!/usr/bin/env python3
"""Builds data/layouts/index.json from the per-building layout files in data/layouts/.
Layouts are drawn by this site from guide descriptions (sizes are estimates), see js/inside.js.
Usage: python3 tools/layouts_build.py"""
import json, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "layouts")
ORDER = {"gta6": 0, "gtav": 1, "gtao": 2, "rdr2": 3}
KORDER = ["heist", "vault", "bank", "jewelry", "pawn", "payday", "store", "gas", "fastfood", "armored", "gang"]
out = []
for f in sorted(glob.glob(os.path.join(D, "*.json"))):
    if f.endswith("index.json"): continue
    L = json.load(open(f))
    assert L["id"] == os.path.basename(f)[:-5], f
    fl = sorted(L["floors"], key=lambda x: abs(x["level"]))[0]
    out.append({"id": L["id"], "game": L["game"], "name": L["name"], "kind": L["kind"], "applies_to": L["applies_to"],
                "confidence": L.get("confidence", "low"), "summary": L["summary"], "payout": L.get("payout", ""),
                "floors": len(L["floors"]),
                "thumb": {"w": fl["w"], "d": fl["d"], "rooms": [[r["x"], r["y"], r["w"], r["d"], r["type"]] for r in fl["rooms"]]}})
out.sort(key=lambda l: (ORDER.get(l["game"], 9), KORDER.index(l["kind"]) if l["kind"] in KORDER else 99, l["name"]))
json.dump(out, open(os.path.join(D, "index.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "layouts")
