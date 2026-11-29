"""Moves approximate pins off empty ground onto a real place in their area.

Entries that guides only place in a town or district ("area" / "estimate") start at a jittered point
around that town's centre, which often lands in a field or the sea. This step moves each one to:
  1. the nearest GTADB landmark of a fitting kind (a shop for a pawn shop, a home for a safehouse...)
     within reach of its town centre, used at most twice; otherwise
  2. the nearest building roof on the zoom-6 map tiles; otherwise it stays where it was.
The entry keeps prec "area"/"estimate", and gets "snap" naming what it was moved onto, so the site
can still show it as approximate. Needs Pillow and numpy, plus data/landmarks.json and tiles/.
"""
import json, math, os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREFER = {  # (category, sub) or category -> GTADB landmark sub-types, best first
    ("robberies", "bank"): ["public", "shops", "other"], ("robberies", "vault"): ["public", "other"],
    ("robberies", "jewelry"): ["shops"], ("robberies", "pawn"): ["shops"], ("robberies", "payday"): ["shops"],
    ("robberies", "fence"): ["shops", "industry"], ("robberies", "gangop"): ["industry", "homes", "other"],
    ("weapons", "store"): ["shops"], ("places", "shop"): ["shops", "nightlife"], ("places", "safehouse"): ["homes"],
    ("vehicles", "boat"): ["transport", "leisure"], ("vehicles", "air"): ["transport"],
    "vehicles": ["transport", "homes", "shops", "other"], "activities": ["leisure", "nightlife", "public", "other"],
}
WATER = ("underwater", "offshore", "out to sea", "seabed", "shipwreck", "dive site", "sunken", "in the water")
BRANDS = ["lombank", "fleeca", "ammu", "pawn", "payday", "druthers", "hospital", "gunsmith", "jewel", "pay 'n' spray", "marina", "motel"]
ANY = ["landmark", "shops", "nightlife", "public", "leisure", "transport", "homes", "industry", "hotels", "other"]
Z, PPM, ATL = 6, 2, 8  # zoom, px per metre at that zoom, tiles per atlas side

def is_roof(r, g, b):  # same building colours the 3D view raises
    return (r >= 105) & (r <= 215) & (b - r >= 24) & (b - r <= 62) & (g - r >= 7) & (g - r <= 32)

class Roofs:
    def __init__(self):
        man = json.load(open(os.path.join(ROOT, "tiles", "manifest.json")))
        self.have = set(man["zooms"][str(Z)]["files"]); self.cache = {}
    def atlas(self, ax, ay):
        k = (ax, ay)
        if k not in self.cache:
            p = os.path.join(ROOT, "tiles", str(Z), "%d_%d.jpg" % (ax, ay))
            if "%d_%d" % (ax, ay) not in self.have or not os.path.exists(p): self.cache[k] = None
            else:
                a = np.asarray(Image.open(p).convert("RGB")).astype(np.int16)
                self.cache[k] = is_roof(a[..., 0], a[..., 1], a[..., 2])
        return self.cache[k]
    def nearest(self, x, y, max_m=260):
        """Nearest roof pixel to game point (x, y) within max_m metres, as game coords, or None."""
        px, py = (x + 16384) * PPM, (16384 - y) * PPM
        R = int(max_m * PPM); S = 256 * ATL
        x0, y0, x1, y1 = int(px - R), int(py - R), int(px + R), int(py + R)
        best = None
        for ay in range(y0 // S, y1 // S + 1):
            for ax in range(x0 // S, x1 // S + 1):
                m = self.atlas(ax, ay)
                if m is None: continue
                ox, oy = ax * S, ay * S
                sx0, sy0 = max(x0 - ox, 0), max(y0 - oy, 0); sx1, sy1 = min(x1 - ox, m.shape[1]), min(y1 - oy, m.shape[0])
                if sx0 >= sx1 or sy0 >= sy1: continue
                ys, xs = np.nonzero(m[sy0:sy1, sx0:sx1])
                if not len(xs): continue
                gx, gy = xs + sx0 + ox, ys + sy0 + oy
                # skip specks: need roof on the pixel 3 px further in each direction too
                d = (gx - px) ** 2 + (gy - py) ** 2
                for i in np.argsort(d)[:400]:
                    cx, cy = int(gx[i] - ox), int(gy[i] - oy)
                    if 3 <= cx < m.shape[1] - 3 and 3 <= cy < m.shape[0] - 3 and m[cy, cx + 3] and m[cy, cx - 3] and m[cy + 3, cx] and m[cy - 3, cx]:
                        if best is None or d[i] < best[0]: best = (d[i], gx[i], gy[i])
                        break
        if best is None or best[0] > R * R: return None
        return round(best[1] / PPM - 16384, 1), round(16384 - best[2] / PPM, 1)

def run(items, anchors):
    lm = json.load(open(os.path.join(ROOT, "data", "landmarks.json")))
    F = lm["fields"]; col = {k: F.index(k) for k in F}
    L = [(r[col["x"]], r[col["y"]], r[col["sub"]], r[col["name"]]) for r in lm["rows"] if "demolished" not in (r[col["flags"]] or "")]
    LX = np.array([l[0] for l in L]); LY = np.array([l[1] for l in L])
    used = {}; onb = {}; roofs = Roofs(); stats = {"landmark": 0, "building": 0, "kept": 0}
    for it in sorted(items, key=lambda i: i["id"]):
        if it.get("prec") == "spot" or it.get("areaUnknown") or it.get("snap"): continue  # exact, unknown, or already on a matching place
        wet = " ".join(str(it.get(k) or "") for k in ("name", "area", "spot", "desc", "sub")).lower()
        if any(w in wet for w in WATER): stats["kept"] += 1; continue  # underwater and offshore finds stay in the water
        a = anchors.get(it.get("anchor") or "")
        cx, cy = (a[0], a[1]) if a else (it["x"], it["y"])
        reach = 900 if (a and a[2] == "area") else 450  # metres from the town centre
        prefer = PREFER.get((it["cat"], it.get("sub")), PREFER.get(it["cat"], ANY))
        d_item = (LX - it["x"]) ** 2 + (LY - it["y"]) ** 2
        d_ctr = (LX - cx) ** 2 + (LY - cy) ** 2
        pick = None
        def on_building(i):  # landmark sits on (or right next to) a building roof on the map
            if i not in onb: onb[i] = roofs.nearest(L[i][0], L[i][1], 25) is not None
            return onb[i]
        near = [i for i in np.argsort(d_item)[:300] if d_ctr[i] <= reach * reach and used.get(i, 0) < 2]
        nm = it["name"].lower()
        brands = [b for b in BRANDS if b in nm]
        if brands:  # a Lombank robbery goes on a Lombank, a pawn shop on a pawn shop, if one is in reach
            ok = [i for i in near if any(b in L[i][3].lower() for b in brands)]
            if ok: pick = ok[0]
        for subs, need_roof in ((prefer, True), (ANY, True), (prefer, False), (ANY, False)):
            if pick is not None: break
            ok = [i for i in near if L[i][2] in subs and (not need_roof or on_building(i))]
            if ok: pick = ok[0]; break
        if pick is not None:
            used[pick] = used.get(pick, 0) + 1
            off = 5 * used[pick] - 5  # second pin on the same place sits 5 m east
            it["x"], it["y"] = round(L[pick][0] + off, 1), round(L[pick][1], 1)
            it["snap"] = L[pick][3] or "building"; stats["landmark"] += 1; continue
        r = roofs.nearest(it["x"], it["y"])
        if r:
            it["x"], it["y"] = r; it["snap"] = "building"; stats["building"] += 1
        else:
            stats["kept"] += 1
    return stats
