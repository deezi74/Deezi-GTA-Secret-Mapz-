"""Loads the Dec 2026 research lists in research/new/*.jsonl (built from many public guides, written in our own words).
Each item line: set, name, number, area, landmark, spot, alt, exact, chapter, src [urls] (+ class, how for vehicles/weapons).
Source URLs become short source ids for data/index.json."""
import json, os, re, glob, hashlib
from urllib.parse import urlparse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = {"powerpyx.com":"PowerPyx","gtabase.com":"GTABase","vicecitydb.org":"Vice City DB","metaforge.app":"MetaForge","keengamer.com":"KeenGamer",
 "gta6info.com":"gta6info","raiddex.com":"Raiddex","conquestcapped.com":"ConquestCapped","thebiglead.com":"The Big Lead","paradrew.com":"ParaDrew",
 "mapninja.io":"MapNinja","gta.wiki":"GTA Wiki","thegameswiki.com":"The Games Wiki","alcasthq.com":"AlcastHQ","roonby.com":"Roonby",
 "finalboss.io":"finalboss","gfinity.net":"Gfinity","beebom.com":"Beebom","pushsquare.com":"Push Square","mobalytics.gg":"Mobalytics",
 "meowdb.com":"meowdb","videogameschronicle.com":"VGC","pcgamer.com":"PC Gamer","gameleap.com":"GameLeap","gta6collectiblesmap.com":"GTA6 Collectibles Map"}
def site_name(host):
    h = host.lower().removeprefix("www.")
    return SITE.get(h) or h
def load():
    items, status, notes = [], [], []
    for f in sorted(glob.glob(os.path.join(ROOT, "research", "new", "*.jsonl"))):
        for line in open(f, encoding="utf-8"):
            line = line.strip()
            if not line.startswith("{"): continue
            o = json.loads(line)
            t = o.get("type")
            if t == "item": items.append(o)
            elif t == "source_status": status.append(o)
            elif t == "set_note": notes.append(o)
    return items, status, notes
SOURCES = {}
def src_ids(urls):
    out = []
    for u in urls or []:
        if not u.startswith("http"): continue
        p = urlparse(u)
        path = re.sub(r"[-_/]+", " ", p.path).strip() or "home"
        sid = re.sub(r"[^a-z0-9]+", "", site_name(p.netloc).lower())[:12] + "-" + hashlib.md5(u.encode()).hexdigest()[:6]
        if sid not in SOURCES:
            words = re.sub(r"\bgta 6\b|\bgta6\b", "", path, flags=re.I).strip()
            if p.query: words = (words + " " + p.query.split("=")[-1].replace("-", " ")).strip()
            SOURCES[sid] = (f"{site_name(p.netloc)}: {words[:70] or 'guide'}", u)
        if sid not in out: out.append(sid)
    return out
def norm(s): return re.sub(r"[^a-z0-9]+", "", (s or "").lower())
