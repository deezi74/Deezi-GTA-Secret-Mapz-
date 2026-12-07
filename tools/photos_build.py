#!/usr/bin/env python3
"""Resizes the GTADB in-game photos (CC BY 4.0, gtadb.org and contributors; game imagery (c) Rockstar Games)
to WebP for the site: photos/gta6/<id>.webp (max 1920 px) and photos/gta6/t/<id>.webp (max 560 px), plus data/photos.json. Only clear photos (at least 1280x500) are kept.
Input: a checkout of https://github.com/rolux/gtadb.org with map/photos/6 (git sparse-checkout set map/photos/6).
Usage: python3 tools/photos_build.py /path/to/gtadb.org"""
import sys, os, glob, json
from PIL import Image
from multiprocessing import Pool
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(sys.argv[1], "map/photos/6"), os.path.join(ROOT, "photos/gta6")
os.makedirs(OUT + '/t', exist_ok=True)
def one(f):
    lid = os.path.basename(f).split(',')[0]
    try:
        im = Image.open(f).convert('RGB')
    except Exception as e:
        return None
    w, h = im.size
    if w < 1280 or h < 500: return None  # skip small or blurry crops
    full = im.copy(); full.thumbnail((1920, 1920), Image.LANCZOS)
    full.save(f'{OUT}/{lid}.webp', 'WEBP', quality=74, method=5)
    th = im.copy(); th.thumbnail((560, 560), Image.LANCZOS)
    th.save(f'{OUT}/t/{lid}.webp', 'WEBP', quality=66, method=5)
    return lid, list(full.size)
fs = sorted(glob.glob(SRC + '/*,ig.jpg'))
with Pool(os.cpu_count()) as p:
    res = [r for r in p.map(one, fs, chunksize=16) if r]
json.dump({k: v for k, v in res}, open(os.path.join(ROOT, "data/photos.json"), 'w'), separators=(',', ':'))
print(len(res))
