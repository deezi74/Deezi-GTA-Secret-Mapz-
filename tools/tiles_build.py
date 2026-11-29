#!/usr/bin/env python3
"""Packs GTADB 'day' map tiles (CC BY 4.0, gtadb.org and contributors) into atlas images for the site.
Input:  a checkout of https://github.com/rolux/gtadb.org with maps/tiles/6/day (git sparse-checkout set maps/tiles/6/day)
Output: tiles/{z}/{ax}_{ay}.jpg + tiles/manifest.json + tiles/overview.jpg (whole map, for the 3D ground)
Usage:  python3 tools/tiles_build.py /path/to/gtadb.org [maxzoom=6] [quality=72]
Tile z,x,y uses GTADB's scheme: pixel = ((gameX+16384), (16384-gameY)) * 2^z / 32, 256 px tiles."""
import sys, os, json
from PIL import Image, ImageStat
src = os.path.join(sys.argv[1], "maps/tiles/6/day")
maxz = int(sys.argv[2]) if len(sys.argv) > 2 else 6
q = int(sys.argv[3]) if len(sys.argv) > 3 else 72
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(root, "tiles")
RANGES = {0: [[0,0],[2,3]], 1: [[1,1],[5,6]], 2: [[2,2],[10,12]], 3: [[4,4],[20,25]], 4: [[8,8],[41,51]], 5: [[17,17],[83,103]], 6: [[34,34],[167,206]]}
AT = {0: 4, 1: 8, 2: 16, 3: 8, 4: 8, 5: 8, 6: 8}   # tiles per atlas side
man = {"tileSize": 256, "zooms": {}, "attribution": "Map tiles: gtadb.org and contributors, CC BY 4.0", "ocean": None}
ocean_samples = []
for z in range(0, maxz + 1):
    (x0, y0), (x1, y1) = RANGES[z]; at = AT[z]
    os.makedirs(os.path.join(out, str(z)), exist_ok=True)
    atl = []; skipped = 0
    for ay in range(y0 // at, y1 // at + 1):
        for ax in range(x0 // at, x1 // at + 1):
            im = Image.new("RGB", (at * 256, at * 256)); n = 0
            for ty in range(ay * at, ay * at + at):
                for tx in range(ax * at, ax * at + at):
                    p = os.path.join(src, str(z), f"{z},{ty},{tx}.jpg")
                    if os.path.exists(p):
                        im.paste(Image.open(p).convert("RGB"), ((tx - ax * at) * 256, (ty - ay * at) * 256)); n += 1
            if not n: continue
            st = ImageStat.Stat(im.resize((32, 32)))
            if max(st.stddev) < 2.5:          # open ocean: no detail, drawn as a flat color instead
                ocean_samples.append([round(c) for c in st.mean]); skipped += 1; continue
            im.save(os.path.join(out, str(z), f"{ax}_{ay}.jpg"), quality=q, optimize=True, progressive=False)
            atl.append(f"{ax}_{ay}")
    man["zooms"][z] = {"range": RANGES[z], "atlas": at, "files": atl}
    print("z", z, "atlases", len(atl), "ocean skipped", skipped, flush=True)
if ocean_samples:
    man["ocean"] = "#%02x%02x%02x" % tuple(sorted(ocean_samples)[len(ocean_samples)//2])
# overview for 3D ground: zoom 4 full extent, scaled to <= 2048 px tall
(x0, y0), (x1, y1) = RANGES[4]
ov = Image.new("RGB", ((x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256), (46, 143, 176))
for ty in range(y0, y1 + 1):
    for tx in range(x0, x1 + 1):
        p = os.path.join(src, "4", f"4,{ty},{tx}.jpg")
        if os.path.exists(p): ov.paste(Image.open(p).convert("RGB"), ((tx - x0) * 256, (ty - y0) * 256))
s = 2048 / ov.height; ov = ov.resize((round(ov.width * s), 2048), Image.LANCZOS)
ov.save(os.path.join(out, "overview.jpg"), quality=80)
man["overview"] = {"zoom": 4, "range": RANGES[4], "size": [ov.width, ov.height]}
json.dump(man, open(os.path.join(out, "manifest.json"), "w"))
print("done", man["ocean"])
