"""Street-grid cities for the vector maps: streets as thin roads, buildings filling the blocks
between them, and named landmark buildings placed on their in-game spots. All drawn by us;
street layouts follow each district's general direction, not Rockstar's exact map."""
import math, random
STREETS = []  # streets from worlds.blocks(), gathered per world by worlds.write_all

def inside(pt, poly):
    x, y = pt; ins = False; j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]; xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi: ins = not ins
        j = i
    return ins

def _frame(ang):
    a = math.radians(ang); return math.cos(a), math.sin(a)

def seg_dist(p, a, b):
    ax, ay = a; bx, by = b; dx, dy = bx-ax, by-ay; L = dx*dx + dy*dy
    t = 0 if L == 0 else max(0, min(1, ((p[0]-ax)*dx + (p[1]-ay)*dy) / L))
    return math.hypot(p[0]-ax-t*dx, p[1]-ay-t*dy)

WIDTH = {"hwy": 40, "main": 24, "rail": 14, "runway": 60, "river": 50}
def near_road(p, r, roads):
    for rd in roads:
        w = WIDTH.get(rd["k"]);
        if not w: continue
        pts = rd["p"]
        for i in range(len(pts) - 1):
            if seg_dist(p, pts[i], pts[i+1]) < w/2 + r: return True
    return False

def district(zone, ang, sx, sy, hmin, hmax, seed, land=None, holes=(), avoid=(), peaks=(), fill=.92, split=.6, gap=None, setback=.12, streets=True, roads=()):
    """Returns (streets, buildings). zone: polygon; ang: grid direction in degrees; sx, sy: block size
    including street; heights in the same rough units as other worlds. avoid: list of (x,y,r) kept clear."""
    rnd = random.Random(seed); c, s = _frame(ang)
    xs = [p[0] for p in zone]; ys = [p[1] for p in zone]
    ox, oy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
    R = math.hypot(max(xs)-min(xs), max(ys)-min(ys)) / 2 + max(sx, sy)
    gap = gap if gap is not None else max(10, min(sx, sy) * .2)
    def W(u, v): return (ox + u*c - v*s, oy + u*s + v*c)
    def ok(p):
        if not inside(p, zone): return False
        if land and not any(inside(p, L) for L in land): return False
        if any(inside(p, H) for H in holes): return False
        return True
    st = []
    if streets:
        step = min(sx, sy) / 4
        for axis, sp, sp2 in ((0, sx, sy), (1, sy, sx)):
            n = int(R / sp) + 1
            for i in range(-n, n + 1):
                run = []
                t = -R
                while t <= R:
                    p = W(i*sp, t) if axis == 0 else W(t, i*sp)
                    if ok(p): run.append([round(p[0]), round(p[1])])
                    else:
                        if len(run) >= 3: st.append({"k": "street", "p": run})
                        run = []
                    t += step
                if len(run) >= 3: st.append({"k": "street", "p": run})
    bl = []
    nx, ny = int(R / sx) + 1, int(R / sy) + 1
    for i in range(-nx, nx):
        for j in range(-ny, ny):
            u, v = (i + .5) * sx, (j + .5) * sy; ctr = W(u, v)
            if not ok(ctr): continue
            if any(math.hypot(ctr[0]-ax, ctr[1]-ay) < ar for ax, ay, ar in avoid): continue
            if rnd.random() > fill: continue
            bw, bh = sx - gap, sy - gap
            lots = [(0, 0, bw, bh)]
            r = rnd.random()
            if r < split * .5: lots = [(-bw/4, 0, bw/2, bh), (bw/4, 0, bw/2, bh)]
            elif r < split: lots = [(-bw/4, -bh/4, bw/2, bh/2), (bw/4, -bh/4, bw/2, bh/2), (-bw/4, bh/4, bw/2, bh/2), (bw/4, bh/4, bw/2, bh/2)]
            for (du, dv, lw, lh) in lots:
                if len(lots) > 1 and rnd.random() < .12: continue
                k = 1 - setback * rnd.uniform(.4, 1.4)
                p = W(u + du, v + dv)
                h = rnd.uniform(hmin, hmax)
                for (px, py, pr, ph) in peaks:
                    d = math.hypot(p[0]-px, p[1]-py)
                    if d < pr: h = max(h, ph * (1 - d/pr) * rnd.uniform(.55, 1.05))
                if roads and near_road(p, max(lw, lh) * k * .55, roads): continue
                bl.append([round(p[0]), round(p[1]), round(lw*k), round(lh*k), ang, round(h, 1)])
    return st, bl

def landmarks(items):
    """items: name -> (x, y, w, h, ang, height[, label]) -> (buildings, poi labels)."""
    bl, lb = [], []
    for name, v in items.items():
        x, y, w, h, ang, hg = v[:6]
        bl.append([x, y, w, h, ang, hg, 1])
        if len(v) < 7 or v[6]: lb.append({"name": name, "x": x, "y": y, "kind": "poi"})
    return bl, lb

def clear(blocks, marks, pad=1.1):
    """Drop grid buildings that overlap a landmark footprint."""
    out = []
    for b in blocks:
        hit = False
        for m in marks:
            r = max(m[2], m[3]) / 2 * pad + max(b[2], b[3]) / 2
            if abs(b[0]-m[0]) < r and abs(b[1]-m[1]) < r: hit = True; break
        if not hit: out.append(b)
    return out

def main_street(cx, cy, length, ang, seed, depth=26, front=30, cross=True, hmin=3, hmax=6, fill=.85):
    """A frontier-style town: one main street with buildings facing it on both sides, plus a cross street."""
    rnd = random.Random(seed); c, s = _frame(ang)
    def W(u, v): return (round(cx + u*c - v*s), round(cy + u*s + v*c))
    st = [{"k": "street", "p": [list(W(-length/2, 0)), list(W(length/2, 0))]}]
    if cross: st.append({"k": "street", "p": [list(W(0, -length*.3)), list(W(0, length*.3))]})
    bl = []
    for side in (-1, 1):
        u = -length/2 + front/2
        while u < length/2 - front/2:
            if abs(u) > front * .9 or not cross:
                if rnd.random() < fill:
                    w = front * rnd.uniform(.7, .95); d = depth * rnd.uniform(.8, 1.1)
                    x, y = W(u, side * (10 + d/2))
                    bl.append([x, y, round(w), round(d), ang, round(rnd.uniform(hmin, hmax), 1)])
            u += front + rnd.uniform(2, 8)
    if cross:
        for side in (-1, 1):
            for k in range(1, 4):
                if rnd.random() < fill * .7:
                    x, y = W(side * (10 + depth/2), k * (front + 6))
                    bl.append([x, y, round(depth), round(front * .8), ang, round(rnd.uniform(hmin, hmax), 1)])
    return st, bl

def split_streets(streets, bad):
    """Cut street lines wherever bad(point) is true (water, rivers)."""
    out = []
    for r in streets:
        pts = r["p"]; dense = []
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i+1]; n = max(1, int(math.hypot(b[0]-a[0], b[1]-a[1]) / 12))
            for k in range(n): dense.append([round(a[0] + (b[0]-a[0])*k/n), round(a[1] + (b[1]-a[1])*k/n)])
        dense.append(pts[-1]); run = []
        for p in dense:
            if bad(p):
                if len(run) >= 2: out.append({"k": "street", "p": run[::2] + ([run[-1]] if len(run) % 2 == 0 else [])})
                run = []
            else: run.append(p)
        if len(run) >= 2: out.append({"k": "street", "p": run[::2] + ([run[-1]] if len(run) % 2 == 0 else [])})
    return out
