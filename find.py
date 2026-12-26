#!/usr/bin/env python3
"""Search the library without opening any files.

  python3 find.py                 list packs
  python3 find.py axe             models whose name, tags or pack match
  python3 find.py tree snow       every word must match
  python3 find.py -v pickup       also show size, triangles, moving parts, animations
"""
import json
import pathlib
import sys

cat = json.loads((pathlib.Path(__file__).parent / "catalog.json").read_text())
verbose = "-v" in sys.argv
words = [w.lower() for w in sys.argv[1:] if w != "-v"]
if not words:
    for p, d in cat["packs"].items():
        print(f"{p} ({sum(m['pack'] == p for m in cat['models'].values())}): {d}")
    sys.exit()
hits = [(n, m) for n, m in cat["models"].items() if all(w in f"{n} {m['pack']} {' '.join(m['tags'])}" for w in words)]
if verbose:
    for n, m in hits:
        print(f"packs/{m['pack']}/{n}.glb  {'x'.join(map(str, m['size']))}m  {m['tris']} tris  pivot={m['pivot']}"
              + (f"  parts={','.join(m['parts'])}" if "parts" in m else "")
              + (f"  anims={','.join(m['anims'])}" if "anims" in m else ""))
else:
    by = {}
    for n, m in hits:
        by.setdefault(m["pack"], []).append(n)
    for p, ns in by.items():
        print(f"packs/{p}/: {' '.join(ns)}")
print(f"{len(hits)} found")
