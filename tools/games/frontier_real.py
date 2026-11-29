"""Puts the frontier drawing (RDR 2, Red Dead Online, RDR 1911) on real game positions.

Roads, trails, railroads and town spots come from the RDR2 Collectors Map data
(jeanropke and contributors, public domain under the Unlicense, copied in data/rdr2cm).
The rest of our drawing (coast, lakes, rivers, hills) is moved onto the same positions
with a best-fit transform from our old town spots to the real ones.
World units: x = map lng * 60, y = (map lat + 130) * 60."""
import json, math, os, random
from city import seg_dist, inside

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "rdr2cm")
K = 60
def mxy(lat, lng): return (round(lng * K), round((lat + 130) * K))
def load(name): return json.load(open(os.path.join(D, name)))
EN = load("en_names.json")

# our old town spots (frontier drawing before this) -> fast travel ids
OLD = {"Saint Denis": (8500,3000), "Valentine": (4700,4600), "Strawberry": (2200,3900), "Blackwater": (3200,2300), "Rhodes": (6600,2600),
       "Annesburg": (8000,6100), "Van Horn Trading Post": (8700,5000), "Emerald Ranch": (6200,4300), "Armadillo": (1500,1000), "Tumbleweed": (400,1100),
       "Lagras": (7600,3400), "Wapiti": (5800,6700), "Manzanita Post": (1700,2900), "MacFarlane's Ranch": (2100,1500), "Colter": (1400,6900)}
FT = {"Saint Denis": "saint_denis", "Valentine": "valentine", "Strawberry": "strawberry", "Blackwater": "blackwater", "Rhodes": "rhodes", "Annesburg": "annesburg",
      "Van Horn Trading Post": "van_horn", "Emerald Ranch": "emerald", "Armadillo": "armadillo", "Tumbleweed": "tumbleweed", "Lagras": "lagras", "Wapiti": "wapiti",
      "Manzanita Post": "manzanita", "MacFarlane's Ranch": "macfarlanes", "Colter": "colter"}
TOWNS = {}
for t in load("fasttravels.json"):
    key = t["text"].split(".")[1]
    for n, k in FT.items():
        if k == key: TOWNS[n] = mxy(t["x"], t["y"])

def _fit():
    """Least-squares affine map from OLD to TOWNS: x' = a x + b y + c, y' = d x + e y + f."""
    P = [(OLD[n], TOWNS[n]) for n in OLD if n in TOWNS]
    import itertools
    def solve(idx):
        # normal equations for [x, y, 1] -> target[idx]
        S = [[0.0]*3 for _ in range(3)]; v = [0.0]*3
        for (x, y), t in P:
            r = (x, y, 1.0)
            for i in range(3):
                v[i] += r[i] * t[idx]
                for j in range(3): S[i][j] += r[i] * r[j]
        # gaussian elimination
        M = [S[i] + [v[i]] for i in range(3)]
        for c in range(3):
            p = max(range(c, 3), key=lambda r_: abs(M[r_][c])); M[c], M[p] = M[p], M[c]
            for r_ in range(3):
                if r_ != c:
                    f = M[r_][c] / M[c][c]
                    for k in range(c, 4): M[r_][k] -= f * M[c][k]
        return [M[i][3] / M[i][i] for i in range(3)]
    return solve(0), solve(1)
AX, AY = _fit()
SCALE = math.sqrt(abs(AX[0]*AY[1] - AX[1]*AY[0]))
def _aff(x, y): return (AX[0]*x + AX[1]*y + AX[2], AY[0]*x + AY[1]*y + AY[2])
RES = [(OLD[n], (TOWNS[n][0] - _aff(*OLD[n])[0], TOWNS[n][1] - _aff(*OLD[n])[1])) for n in OLD if n in TOWNS]
def fix(x, y):
    """Best-fit transform plus a smooth local correction, so every town lands on its real spot
    and the drawing around it moves with it."""
    ax, ay = _aff(x, y); sw = 0; dx = dy = 0
    for (ox, oy), (rx, ry) in RES:
        d2 = (x-ox)**2 + (y-oy)**2
        if d2 < 1: return (round(ax + rx), round(ay + ry))
        wgt = 1 / (d2 + 600**2)
        sw += wgt; dx += wgt * rx; dy += wgt * ry
    return (round(ax + dx/sw), round(ay + dy/sw))
def fix_places(P): return {k: fix(*v) for k, v in P.items()}

def simplify(pts, tol):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; dm, idx = 0, 0
    for i in range(1, len(pts) - 1):
        d = seg_dist(pts[i], a, b)
        if d > dm: dm, idx = d, i
    if dm <= tol: return [a, b]
    return simplify(pts[:idx+1], tol)[:-1] + simplify(pts[idx:], tol)

def real_roads():
    roads, rails = [], []
    for f in ("ambarino", "lemoyne", "new-austin", "new-hanover", "west-elizabeth"):
        for ft in load("geojson/%s.json" % f)["features"]:
            pts = [list(mxy(p[1], p[0])) for p in ft["geometry"]["coordinates"]]
            pts = simplify(pts, 4)
            if len(pts) >= 2: roads.append({"k": "road", "p": pts})
    for ft in load("geojson/railroads.json")["features"]:
        pts = simplify([list(mxy(p[1], p[0])) for p in ft["geometry"]["coordinates"]], 4)
        if len(pts) >= 2: rails.append({"k": "rail", "p": pts})
    return roads, rails

def frontage(center, radius, roads, seed, step=34, depth=26, front=28, hmin=3, hmax=6, fill=.8, setback=10):
    """Buildings facing the real roads inside a town: lots on both sides of every road segment near the center."""
    rnd = random.Random(seed); out = []; cx, cy = center
    for r in roads:
        p = r["p"]
        for a, b in zip(p, p[1:]):
            L = math.hypot(b[0]-a[0], b[1]-a[1])
            if L < 1: continue
            ux, uy = (b[0]-a[0])/L, (b[1]-a[1])/L; nx, ny = -uy, ux
            ang = math.degrees(math.atan2(uy, ux))
            t = step / 2
            while t < L - step / 3:
                px, py = a[0] + ux*t, a[1] + uy*t
                if math.hypot(px-cx, py-cy) < radius and rnd.random() < fill:
                    for side in (-1, 1):
                        if rnd.random() < .85:
                            d = depth * rnd.uniform(.8, 1.15); w = front * rnd.uniform(.7, .95)
                            bx, by = px + nx*side*(setback + d/2), py + ny*side*(setback + d/2)
                            out.append([round(bx), round(by), round(w), round(d), round(ang), round(rnd.uniform(hmin, hmax), 1), 2])
                t += step + rnd.uniform(0, 8)
    # drop buildings that sit on a road or overlap each other
    keep = []
    for b in out:
        if any(seg_dist((b[0], b[1]), a, c) < max(b[2], b[3]) * .45 + 4 for r in roads for a, c in zip(r["p"], r["p"][1:]) if math.hypot(a[0]-b[0], a[1]-b[1]) < 400): continue
        if any(math.hypot(b[0]-q[0], b[1]-q[1]) < (b[2] + q[2]) * .45 for q in keep): continue
        keep.append(b)
    return keep

def hull(pts):
    pts = sorted(set(map(tuple, pts)))
    if len(pts) < 3: return [list(p) for p in pts]
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return [list(p) for p in lo[:-1] + up[:-1]]

def grow(poly, m):
    cx = sum(p[0] for p in poly)/len(poly); cy = sum(p[1] for p in poly)/len(poly)
    out = []
    for x, y in poly:
        d = math.hypot(x-cx, y-cy) or 1
        out.append([round(x + (x-cx)/d*m), round(y + (y-cy)/d*m)])
    return out

TOWN_R = {"Saint Denis": 750, "Valentine": 260, "Strawberry": 200, "Blackwater": 380, "Rhodes": 280, "Annesburg": 240, "Van Horn Trading Post": 200,
          "Emerald Ranch": 160, "Armadillo": 240, "Tumbleweed": 200, "Lagras": 140, "Wapiti": 160, "Manzanita Post": 110, "MacFarlane's Ranch": 160, "Colter": 130,
          "Thieves' Landing": 150, "Butcher Creek": 130}
TOWN_H = {"Saint Denis": (5, 14), "Blackwater": (4, 9)}

def realize(w, kind):
    """Move our frontier drawing onto real positions and swap in the real roads, rails and towns."""
    def P(poly): return [list(fix(*p)) for p in poly]
    for k in ("land", "water", "parks", "desert", "farms", "offlimits"):
        if k in w: w[k] = [P(q) for q in w[k]]
    w["rivers"] = [{"k": r["k"], "p": P(r["p"])} for r in w.get("rivers", [])]
    w["mountains"] = [[*fix(m[0], m[1]), round(m[2]*SCALE), m[3]] for m in w["mountains"]]
    for l in w["labels"]:
        if l["name"] in TOWNS: l["x"], l["y"] = TOWNS[l["name"]]
        else: l["x"], l["y"] = fix(l["x"], l["y"])
    roads, rails = real_roads()
    extra = []
    if kind == "rdr1":   # Nuevo Paraiso lies south of New Austin, beyond the RDR 2 roads
        na = [p for r in roads for p in r["p"] if p[0] < 5400 and p[1] < 2200]
        extra = [[p[0], p[1] - d] for p in na[::6] for d in (500, 1000, 1500)]
    newland = land_from_roads(roads + rails, extra=extra)
    if kind != "rdr1" and len(w["land"]) > 1: newland = [newland] + w["land"][1:]   # keep Guarma
    else: newland = [newland]
    w["land"] = newland
    def pts_in(poly): return sum(1 for r in roads for p in r["p"][::2] if inside(p, poly))
    w["water"] = [q for q in w["water"] if pts_in(q) <= 4]
    if kind == "rdr1":   # Lemoyne and New Hanover are off limits in 1911
        east = []
        for f in ("lemoyne", "new-hanover"):
            for ft in load("geojson/%s.json" % f)["features"]:
                east += [list(mxy(p[1], p[0])) for p in ft["geometry"]["coordinates"][::4]]
        w["offlimits"] = [grow(hull(east), 250)]
    w["rivers"] = []
    for k in ("parks", "desert", "farms"):
        w[k] = [q for q in w[k]]
    off = w.get("offlimits", [])
    w["roads"] = roads + rails
    blocks, urban = [], []
    towns = {l["name"]: (l["x"], l["y"]) for l in w["labels"] if l.get("kind") == "city" and l["name"] in TOWN_R}
    for i, (n, c) in enumerate(towns.items()):
        R = TOWN_R[n]; near = [r for r in roads if any(math.hypot(p[0]-c[0], p[1]-c[1]) < R + 200 for p in r["p"])]
        h0, h1 = TOWN_H.get(n, (3, 6))
        b = frontage(c, R, near, 500 + i, hmin=h0, hmax=h1, fill=.9 if n == "Saint Denis" else .8, step=30 if n == "Saint Denis" else 36)
        if off and any(inside(c, q) for q in off): b = b[::3]
        blocks += b
        if len(b) >= 3: urban.append(grow(hull([q[:2] for q in b]), 25))
    w["blocks"] = blocks; w["urban"] = urban
    xs = [p[0] for q in w["land"] for p in q] + [p[0] for r in roads for p in r["p"]]
    ys = [p[1] for q in w["land"] for p in q] + [p[1] for r in roads for p in r["p"]]
    rx = [p[0] for r in roads for p in r["p"]]; ry = [p[1] for r in roads for p in r["p"]]
    w["bounds"] = {"minX": min(rx) - 700, "maxX": max(rx) + 900, "minY": min(ry) - (1500 if kind == "rdr1" else 700), "maxY": max(ry) + 700}
    w["_nostreets"] = True
    w["roadCredit"] = "Roads, rails and town spots: RDR2 Collectors Map by jeanropke and contributors (public domain)"
    return w

def land_from_roads(roads, cell=120, reach=650, extra=()):
    """One smooth land outline around every road and trail: cells within reach of a road point,
    holes filled, outer edge traced and smoothed."""
    pts = [p for r in roads for p in r["p"]] + list(extra)
    x0 = min(p[0] for p in pts) - reach - cell*2; y0 = min(p[1] for p in pts) - reach - cell*2
    nx = int((max(p[0] for p in pts) + reach + cell*2 - x0) / cell) + 1; ny = int((max(p[1] for p in pts) + reach + cell*2 - y0) / cell) + 1
    g = [[0]*nx for _ in range(ny)]; rr = int(reach / cell)
    dense = []
    for r in roads:
        p = r["p"]
        for a, b in zip(p, p[1:]):
            n = max(1, int(math.hypot(b[0]-a[0], b[1]-a[1]) / (cell/2)))
            for k in range(n): dense.append((a[0] + (b[0]-a[0])*k/n, a[1] + (b[1]-a[1])*k/n))
    dense += [tuple(p) for p in extra]
    for x, y in dense:
        cx, cy = int((x - x0) / cell), int((y - y0) / cell)
        for j in range(cy - rr, cy + rr + 1):
            for i in range(cx - rr, cx + rr + 1):
                if (i-cx)**2 + (j-cy)**2 <= rr*rr and 0 <= i < nx and 0 <= j < ny: g[j][i] = 1
    # fill holes: flood the outside
    out = [[0]*nx for _ in range(ny)]; st = [(0, 0)]
    while st:
        i, j = st.pop()
        if 0 <= i < nx and 0 <= j < ny and not out[j][i] and not g[j][i]:
            out[j][i] = 1; st += [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]
    solid = lambda i, j: 0 <= i < nx and 0 <= j < ny and not out[j][i]
    # trace the outer boundary (square tracing on cell corners)
    start = None
    for j in range(ny):
        for i in range(nx):
            if solid(i, j): start = (i, j); break
        if start: break
    # walk edges with the solid on the right
    edges = {}
    for j in range(ny):
        for i in range(nx):
            if not solid(i, j): continue
            if not solid(i, j-1): edges[(i, j)] = (i+1, j)
            if not solid(i+1, j): edges[(i+1, j)] = (i+1, j+1)
            if not solid(i, j+1): edges[(i+1, j+1)] = (i, j+1)
            if not solid(i-1, j): edges[(i, j+1)] = (i, j)
    loop = [start]; cur = edges.get(start)
    while cur and cur != start and len(loop) < 200000:
        loop.append(cur); cur = edges.get(cur)
    poly = [[x0 + i*cell, y0 + j*cell] for i, j in loop]
    poly = simplify(poly + [poly[0]], cell * .9)[:-1]
    from worlds import catmull
    return catmull(poly, n=3, wob=10, seed=77)
