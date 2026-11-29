"""Shared helpers for per-game content files."""
import json, os, random, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

class Game:
    def __init__(self, gid, world_labels, places, spread=90, seed=5):
        self.gid = gid; self.items = []; self.ids = set(); self.rnd = random.Random(seed); self.spread = spread
        self.anchor = {l["name"].lower(): (l["x"], l["y"]) for l in world_labels}
        for k, v in places.items(): self.anchor[k.lower()] = tuple(v)
        self.used = {}

    def pos(self, place, exact):
        p = self.anchor.get(place.lower())
        if p is None: raise KeyError(f"{self.gid}: no anchor for '{place}'")
        n = self.used.get(place.lower(), 0); self.used[place.lower()] = n + 1
        if exact and n == 0: return p
        # spiral around the anchor so pins in one place don't stack
        r = (self.spread if not exact else self.spread * .5) * (0.5 + .35 * n ** .5)
        a = n * 2.39996 + self.rnd.uniform(-.3, .3)
        import math
        return (round(p[0] + r * math.cos(a)), round(p[1] + r * math.sin(a)))

    def add(self, cat, sub, name, place, exact=False, **kw):
        base = f"{self.gid}-{cat}-{slug(name)}"; i = base; n = 2
        while i in self.ids: i = f"{base}-{n}"; n += 1
        self.ids.add(i)
        xy = kw.pop("xy", None)
        x, y = xy if xy else self.pos(place, exact)
        it = {"id": i, "cat": cat, "sub": sub, "name": name, "area": kw.pop("area", place), "anchor": place,
              "x": x, "y": y, "prec": "spot" if exact else "area"}
        for k, v in kw.items():
            if v not in (None, "", []): it[k] = v
        self.items.append(it); return it

    def write(self, cfg):
        d = os.path.join(ROOT, "games", self.gid); os.makedirs(d, exist_ok=True)
        cats = {c["id"]: {s["id"] for s in c["subs"]} for c in cfg["categories"]}
        for it in self.items:
            assert it["cat"] in cats, it
            assert it["sub"] in cats[it["cat"]], (it["cat"], it["sub"], it["name"])
            for s in it.get("src", []): assert s in cfg["sources"], (s, it["name"])
        with open(os.path.join(d, "items.json"), "w") as f: json.dump(self.items, f, separators=(",", ":"))
        with open(os.path.join(d, "game.json"), "w") as f: json.dump(cfg, f, separators=(",", ":"))
        print(self.gid, len(self.items), "items")
