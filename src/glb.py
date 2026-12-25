"""Write an Obj as a binary glTF file (.glb)."""
import json
import math
import struct

import numpy as np

from palette import COLS, GLASS, ROWS, textures

_TEX = textures()


def _corner_normals(m):
    fn = m.normals()
    out = np.repeat(fn[:, None], 3, 1)
    soft = np.nonzero(m.sm > 0)[0]
    if len(soft):
        _, inv = np.unique(np.round(m.v, 5), axis=0, return_inverse=True)
        inv = inv.ravel()
        near = {}
        for f in soft:
            for i in m.f[f]:
                near.setdefault(inv[i], []).append(f)
        for f in soft:
            cos = math.cos(math.radians(m.sm[f]))
            for k, i in enumerate(m.f[f]):
                nb = fn[near[inv[i]]]
                s = nb[nb @ fn[f] > cos].sum(0)
                out[f, k] = s / max(np.linalg.norm(s), 1e-9)
    return out


def _quat(e):
    x, y, z = (math.radians(a) / 2 for a in e)
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    # apply X, then Y, then Z
    return (sx * cy * cz - cx * sy * sz, cx * sy * cz + sx * cy * sz, cx * cy * sz - sx * sy * cz,
            cx * cy * cz + sx * sy * sz)


def write(obj, name):
    blob, views, acc = bytearray(), [], []

    def view(data, target=None):
        while len(blob) % 4:
            blob.append(0)
        views.append({"buffer": 0, "byteOffset": len(blob), "byteLength": len(data), **({"target": target} if target else {})})
        blob.extend(data)
        return len(views) - 1

    def accessor(a, kind, ctype, target=None, bounds=False):
        d = {"bufferView": view(a.tobytes(), target), "componentType": ctype, "count": len(a), "type": kind}
        if bounds:
            d["min"], d["max"] = np.atleast_1d(a.min(0)).tolist(), np.atleast_1d(a.max(0)).tolist()
        acc.append(d)
        return len(acc) - 1

    def prim(m, nrm, sel, mat):
        p = np.round(m.v[m.f[sel]], 5)
        area = np.linalg.norm(np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]), axis=1)
        sel = np.nonzero(sel)[0][area > 1e-11]  # zero-area triangles have no normal, some engines reject them
        pos = m.v[m.f[sel]].reshape(-1, 3)
        s = np.repeat(m.col[sel], 3)
        uv = np.stack([(s % COLS + .5) / COLS, (s // COLS + .5) / ROWS], 1)
        row = np.hstack([pos, nrm[sel].reshape(-1, 3), uv]).astype("<f4")
        uq, inv = np.unique(np.round(row, 5), axis=0, return_inverse=True)
        small = len(uq) < 65535
        return {"attributes": {"POSITION": accessor(uq[:, :3].copy(), "VEC3", 5126, 34962, True),
                               "NORMAL": accessor(uq[:, 3:6].copy(), "VEC3", 5126, 34962),
                               "TEXCOORD_0": accessor(uq[:, 6:].copy(), "VEC2", 5126, 34962)},
                "indices": accessor(inv.ravel().astype("<u2" if small else "<u4"), "SCALAR", 5123 if small else 5125, 34963),
                "material": mat}

    meshes, nodes, used_glass = [], [{"name": name}], False

    def add_mesh(m, label):
        nonlocal used_glass
        nrm = _corner_normals(m)
        g = np.isin(m.col, list(GLASS))
        prims = []
        if (~g).any():
            prims.append(prim(m, nrm, ~g, 0))
        if g.any():
            used_glass = True
            prims.append(prim(m, nrm, g, 1))
        meshes.append({"name": label, "primitives": prims})
        return len(meshes) - 1

    if obj.body:
        nodes[0]["mesh"] = add_mesh(obj.body, name)
    index, pivots = {None: 0}, {None: (0, 0, 0)}
    for label, m, pv, parent in obj.nodes:
        nodes.append({"name": label, "translation": [round(a - b, 5) for a, b in zip(pv, pivots[parent])]})
        if m:
            nodes[-1]["mesh"] = add_mesh(m.at(-pv[0], -pv[1], -pv[2]), label)
        index[label], pivots[label] = len(nodes) - 1, pv
        nodes[index[parent]].setdefault("children", []).append(index[label])

    anims = []
    for aname, tracks in obj.anims.items():
        ch, sa = [], []
        for label, keys in tracks.items():
            t = accessor(np.array([k[0] for k in keys], "<f4"), "SCALAR", 5126, None, True)
            q = accessor(np.array([_quat(k[1]) for k in keys], "<f4"), "VEC4", 5126)
            ch.append({"sampler": len(sa), "target": {"node": index[label], "path": "rotation"}})
            sa.append({"input": t, "output": q, "interpolation": "LINEAR"})
            if any(len(k) > 2 for k in keys):
                base = nodes[index[label]]["translation"]
                p = np.array([np.add(base, k[2] if len(k) > 2 else 0) for k in keys], "<f4")
                ch.append({"sampler": len(sa), "target": {"node": index[label], "path": "translation"}})
                sa.append({"input": t, "output": accessor(p, "VEC3", 5126), "interpolation": "LINEAR"})
        anims.append({"name": aname, "channels": ch, "samplers": sa})

    tex = {"baseColorTexture": {"index": 0}}
    mats = [{"name": "Palette", "pbrMetallicRoughness": {**tex, "metallicRoughnessTexture": {"index": 1}},
             "emissiveTexture": {"index": 2}, "emissiveFactor": [1, 1, 1]}]
    if used_glass:
        mats.append({"name": "PaletteGlass", "alphaMode": "BLEND",
                     "pbrMetallicRoughness": {**tex, "metallicFactor": 0, "roughnessFactor": .1}})
    images = [{"name": n, "mimeType": "image/png", "bufferView": view(d)}
              for n, d in zip(("palette", "palette_mr", "palette_emissive"), _TEX)]
    while len(blob) % 4:
        blob.append(0)
    doc = {"asset": {"version": "2.0", "generator": "Model-Storage kit"}, "scene": 0, "scenes": [{"nodes": [0]}],
           "nodes": nodes, "meshes": meshes, "materials": mats, "textures": [{"source": i, "sampler": 0} for i in range(3)],
           "images": images, "samplers": [{"magFilter": 9728, "minFilter": 9728, "wrapS": 33071, "wrapT": 33071}],
           "accessors": acc, "bufferViews": views, "buffers": [{"byteLength": len(blob)}]}
    if anims:
        doc["animations"] = anims
    js = json.dumps(doc, separators=(",", ":")).encode()
    js += b" " * (-len(js) % 4)
    return (struct.pack("<4sII", b"glTF", 2, 28 + len(js) + len(blob)) + struct.pack("<I4s", len(js), b"JSON") + js
            + struct.pack("<I4s", len(blob), b"BIN\0") + bytes(blob))
