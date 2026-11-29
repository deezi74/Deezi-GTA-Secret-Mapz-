#!/usr/bin/env python3
"""Imports GTADB landmarks (CC BY 4.0, gtadb.org and contributors) into data/landmarks.json and builds
place anchors (game coordinates) used to position this site's own entries.
Usage: python3 tools/gtadb_import.py /path/to/gtadb.org"""
import sys, os, json, statistics as st, collections, re
SRC = os.path.join(sys.argv[1], "map/data/6/landmarks.json")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(SRC))
SUB = [  # (sub id, label, tags that map to it) — first match wins
 ("shops","Shops and services",{"#gas","#food","#clothes","#supermarket","#hair","#shoes","#electronics","#modshop","#tattoos","#pay'n'spray","#jewels","#vendor","#ice","#guns","retail","supermarket"}),
 ("nightlife","Bars, clubs, food",{"#bar","#stripclub","#nightclub","restaurant"}),
 ("transport","Transport",{"transportation","#bus","#train","#metro","#metromover","#airport","#marina"}),
 ("hotels","Hotels",{"hotel"}),
 ("public","Police, hospitals, public",{"government","#police","#hospital","#jail","public"}),
 ("leisure","Leisure and events",{"leisure","events","#tennis","#racetrack"}),
 ("landmark","Landmarks and curiosities",{"landmark","#landmark","#curiosity","point-of-interest"}),
 ("nature","Nature",{"natural"}),
 ("industry","Industry and utilities",{"industrial","utilities","construction","agriculture"}),
 ("homes","Homes and offices",{"residential","office"}),
]
out = []; pts = collections.defaultdict(list); named = {}
for lid, v in d.items():
    if not (v[1] and len(v[1]) == 2): continue
    x, y = round(v[1][0], 1), round(v[1][1], 1)
    parts = [p.strip() for p in v[0].split(",")]
    name = parts[0] if parts and parts[0] not in ("", "?") else ""
    district = parts[1] if len(parts) > 2 and parts[1] not in ("", "?") else ""
    city = parts[-1] if len(parts) > 1 and parts[-1] not in ("", "?") else ""
    tags = set(v[6] or [])
    sub = next((s for s, _, ts in SUB if tags & ts), "other")
    real = v[3] or ""
    flags = [t for t in ("enterable", "unconfirmed", "demolished") if t in tags]
    if name or real:
        out.append([lid, name, district, city, x, y, real, sub, ",".join(flags)])
    for p in parts[1:]:
        if p and p != "?": pts[p].append((x, y))
    if name: named.setdefault(name.lower(), (x, y))
cent = {k: [round(st.median(a for a, b in v)), round(st.median(b for a, b in v)), len(v)] for k, v in pts.items() if len(v) >= 2}
json.dump({"attribution": "Landmarks: gtadb.org and contributors, CC BY 4.0 (https://github.com/rolux/gtadb.org)",
           "subs": [{"id": s, "label": l} for s, l, _ in SUB] + [{"id": "other", "label": "Other buildings"}],
           "fields": ["id","name","district","city","x","y","realWorld","sub","flags"], "rows": out},
          open(os.path.join(ROOT, "data", "landmarks.json"), "w"), ensure_ascii=False, separators=(",", ":"))
json.dump({"centroids": cent, "named": named}, open(os.path.join(ROOT, "research", "gtadb_anchors.json"), "w"), ensure_ascii=False)
print(len(out), "landmarks;", len(cent), "area centroids;", len(named), "named")
