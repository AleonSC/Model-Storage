#!/usr/bin/env python3
"""Build every model into packs/<pack>/<name>.glb and refresh the catalog.

  python3 build.py            build all
  python3 build.py nature     build one pack (or several)
  python3 build.py --check    validate only, write nothing
"""
import importlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
from glb import write  # noqa: E402
from kit import REGISTRY, Mesh, Obj, np  # noqa: E402
from palette import textures  # noqa: E402


def load(only=None):
    about = {}
    for p in sorted((ROOT / "src/packs").glob("[a-z]*.py")):
        if not only or p.stem in only:
            about[p.stem] = (importlib.import_module(f"packs.{p.stem}").__doc__ or "").strip()
    return about


def make(name):
    r = REGISTRY[name]
    o = r["fn"](**r["kw"])
    o = o if isinstance(o, Obj) else Obj(o)
    if r["pivot"] == "base":
        o = o.shift(-o.all().lo[1])
    return o


def problems(name, o):
    m, r, out = o.all(), REGISTRY[name], []
    if not m:
        return ["empty"]
    if not np.isfinite(m.v).all():
        return ["has NaN"]
    size = m.hi - m.lo
    if max(size) > 200 or max(size) < .01:
        out.append(f"odd size {size.round(2).tolist()}")
    if len(m.f) > r["limit"]:
        out.append(f"{len(m.f)} triangles, limit {r['limit']}")
    names = [n[0] for n in o.nodes]
    if len(set(names)) != len(names):
        out.append("duplicate node names")
    for a, tracks in o.anims.items():
        if set(tracks) - set(names):
            out.append(f"animation {a} uses unknown nodes {set(tracks) - set(names)}")
    for label, part in [("body", o.body)] + [(n[0], n[1]) for n in o.nodes]:
        if part and part.volume() < 0:
            out.append(f"{label} is inside out")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    check = "--check" in sys.argv
    t0, about = time.time(), load(args)
    if set(args) - set(about):
        sys.exit(f"no such pack: {', '.join(set(args) - set(about))}")
    cat_path = ROOT / "catalog.json"
    old = json.loads(cat_path.read_text()) if cat_path.exists() else {"packs": {}, "models": {}}
    models = {k: v for k, v in old["models"].items() if args and v["pack"] not in about}
    bad, total = [], 0
    for name, r in REGISTRY.items():
        try:
            o = make(name)
            bad += [f"{name}: {p}" for p in problems(name, o)]
        except Exception as e:  # keep going so one run lists every broken model
            bad.append(f"{name}: {type(e).__name__}: {e}")
            continue
        m = o.all()
        if not m:
            continue
        if not check:
            f = ROOT / "packs" / r["pack"] / f"{name}.glb"
            f.parent.mkdir(parents=True, exist_ok=True)
            data = write(o, name)
            total += len(data)
            f.write_bytes(data)
        e = {"pack": r["pack"], "tags": r["tags"], "size": (m.hi - m.lo).round(2).tolist(), "tris": len(m.f), "pivot": r["pivot"]}
        if o.nodes:
            e["parts"] = [n[0] for n in o.nodes]
        if o.anims:
            e["anims"] = list(o.anims)
        models[name] = e
    if bad:
        print("PROBLEMS\n  " + "\n  ".join(bad))
    if not check:
        for p in about:
            for f in (ROOT / "packs" / p).glob("*.glb"):
                if f.stem not in REGISTRY:
                    f.unlink()
        packs = {**{k: v for k, v in old["packs"].items() if args}, **about}
        models = dict(sorted(models.items(), key=lambda kv: (kv[1]["pack"], kv[0])))
        body = ",\n".join(f"{json.dumps(k)}:{json.dumps(v, separators=(',', ':'))}" for k, v in models.items())
        cat_path.write_text('{"packs":' + json.dumps(dict(sorted(packs.items())), indent=0) + ',\n"models":{\n' + body + "\n}}\n")
        for n, d in zip(("palette", "palette_mr", "palette_emissive"), textures()):
            (ROOT / "packs" / f"{n}.png").write_bytes(d)
    print(f"{len(REGISTRY)} models in {len(about)} packs, {len(bad)} problems, {total / 1e6:.1f} MB, {time.time() - t0:.1f}s")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
