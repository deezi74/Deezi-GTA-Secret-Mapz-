#!/usr/bin/env python3
"""Checks the data files: valid JSON, unique ids, known categories, markers inside the map, sources that exist.
Usage: python3 scripts/validate.py   (exit code 1 on any error)"""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(root, "data")
errs = []; idx = json.load(open(os.path.join(D, "index.json"))); geo = json.load(open(os.path.join(D, "geo.json")))
ids = set(); total = 0
for c in idx["categories"]:
    subs = {s["id"] for s in c["subs"]}
    items = json.load(open(os.path.join(D, c["id"] + ".json")))
    for it in items:
        total += 1
        for k in ("id", "cat", "sub", "name", "area", "x", "y"):
            if k not in it: errs.append(f"{c['id']}: {it.get('id')} missing {k}")
        if it.get("id") in ids: errs.append(f"duplicate id {it['id']}")
        ids.add(it.get("id"))
        if it.get("cat") != c["id"]: errs.append(f"{it['id']} cat {it.get('cat')} in {c['id']}.json")
        if it.get("sub") not in subs: errs.append(f"{it['id']} unknown sub {it.get('sub')}")
        B = geo["bounds"]
        if not (B["minX"] <= it.get("x", 1e9) <= B["maxX"] and B["minY"] <= it.get("y", 1e9) <= B["maxY"]): errs.append(f"{it['id']} outside map")
        for s in it.get("src", []):
            if s not in idx["sources"]: errs.append(f"{it['id']} unknown source {s}")
print(f"{total} items checked, {len(errs)} problems")
for e in errs[:50]: print(" -", e)
sys.exit(1 if errs else 0)
