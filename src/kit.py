"""Low-poly modelling kit (numpy only).

Units are metres, +Y up, +Z forward. Shapes that stand on something (box, cyl, lathe,
cone) start at y=0; round ones (ball, ico, torus) are centred. Every method returns a
new Mesh, so calls chain:  box(1, 2, 1, b=.05).ry(45).at(0, 1, 0).c("wood")
"""
import math

import numpy as np

from palette import SLOT


def rng(seed):
    return np.random.default_rng(seed)


class Mesh:
    """Triangles with one palette colour per face."""

    __slots__ = ("v", "f", "col", "sm")

    def __init__(self, v=(), f=(), col=None, sm=None):
        self.v = np.asarray(v, float).reshape(-1, 3)
        self.f = np.asarray(f, int).reshape(-1, 3)
        self.col = np.zeros(len(self.f), int) if col is None else col
        self.sm = np.zeros(len(self.f)) if sm is None else sm

    def _with(self, v):
        return Mesh(v, self.f, self.col, self.sm)

    def __add__(self, o):
        if not o:
            return self
        return Mesh(np.vstack([self.v, o.v]), np.vstack([self.f, o.f + len(self.v)]),
                    np.concatenate([self.col, o.col]), np.concatenate([self.sm, o.sm]))

    __radd__ = __add__  # lets sum() start from 0

    def __bool__(self):
        return len(self.f) > 0

    # colour -----------------------------------------------------------------
    def c(self, name):
        return Mesh(self.v, self.f, np.full(len(self.f), SLOT[name]), self.sm)

    def ctop(self, name, up=0.6):
        """Colour only the faces pointing up (grass on dirt, snow on rock)."""
        return Mesh(self.v, self.f, np.where(self.normals()[:, 1] > up, SLOT[name], self.col), self.sm)

    def cif(self, name, test):
        """Colour faces whose centre satisfies test(x, y, z)."""
        m = self.v[self.f].mean(1)
        hit = np.array([bool(test(*p)) for p in m])
        return Mesh(self.v, self.f, np.where(hit, SLOT[name], self.col), self.sm)

    def smooth(self, angle=50):
        return Mesh(self.v, self.f, self.col, np.full(len(self.f), float(angle)))

    # transforms -------------------------------------------------------------
    def at(self, x=0, y=0, z=0):
        return self._with(self.v + (x, y, z))

    def mat(self, m):
        m = np.asarray(m, float)
        out = self._with(self.v @ m.T)
        if np.linalg.det(m) < 0:
            out.f = out.f[:, ::-1]
        return out

    def rx(self, d):
        s, c = math.sin(math.radians(d)), math.cos(math.radians(d))
        return self.mat([[1, 0, 0], [0, c, -s], [0, s, c]])

    def ry(self, d):
        s, c = math.sin(math.radians(d)), math.cos(math.radians(d))
        return self.mat([[c, 0, s], [0, 1, 0], [-s, 0, c]])

    def rz(self, d):
        s, c = math.sin(math.radians(d)), math.cos(math.radians(d))
        return self.mat([[c, -s, 0], [s, c, 0], [0, 0, 1]])

    def sc(self, x, y=None, z=None):
        return self.mat(np.diag([x, x if y is None else y, x if z is None else z]))

    def flip(self, axis="x"):
        return self.sc(*(-1 if a == axis else 1 for a in "xyz"))

    def mx(self):
        """This plus its mirror image across x=0."""
        return self + self.flip("x")

    def mz(self):
        return self + self.flip("z")

    def rep(self, n, x=0, y=0, z=0):
        """n copies, each offset by (x, y, z) from the last."""
        return sum(self.at(x * i, y * i, z * i) for i in range(n))

    def cen(self, n, x=0, y=0, z=0):
        """Like rep, but the row is centred on this mesh."""
        k = (n - 1) / 2
        return self.rep(n, x, y, z).at(-x * k, -y * k, -z * k)

    def rad(self, n, arc=360, start=0):
        """n copies turned around the Y axis."""
        step = arc / n if arc == 360 else arc / max(n - 1, 1)
        return sum(self.ry(start + step * i) for i in range(n))

    def map(self, fn):
        """Move every vertex with fn(x, y, z) -> (x, y, z)."""
        return self._with([fn(*p) for p in self.v])

    def jit(self, amount, seed=0):
        """Random wobble; vertices at the same spot move together."""
        key = np.round(self.v, 5)
        uniq, inv = np.unique(key, axis=0, return_inverse=True)
        return self._with(self.v + rng(seed).uniform(-amount, amount, (len(uniq), 3))[inv.ravel()])

    def twist(self, deg_per_m):
        def fn(x, y, z):
            a = math.radians(deg_per_m * y)
            return x * math.cos(a) + z * math.sin(a), y, -x * math.sin(a) + z * math.cos(a)
        return self.map(fn)

    def stud(self, piece, n, seed=0, test=None):
        """n copies of piece on random spots of this surface, piece's +Y facing out.
        test(x, y, z) limits where. Returns only the copies."""
        a, b, c = (self.v[self.f[:, i]] for i in range(3))
        area, nrm = np.linalg.norm(np.cross(b - a, c - a), axis=1), self.normals()
        if test:
            area = area * [bool(test(*p)) for p in (a + b + c) / 3]
        g, out = rng(seed), Mesh()
        for i in g.choice(len(area), n, p=area / area.sum()):
            u, w = sorted(g.uniform(0, 1, 2))
            p, y = a[i] * u + b[i] * (w - u) + c[i] * (1 - w), nrm[i]
            x = np.cross(y, (0, 0, 1) if abs(y[2]) < .9 else (1, 0, 0))
            x /= np.linalg.norm(x)
            out += piece.ry(g.uniform(0, 360)).mat(np.array([x, y, np.cross(x, y)]).T).at(*p)
        return out

    # queries ----------------------------------------------------------------
    def normals(self):
        a, b, c = (self.v[self.f[:, i]] for i in range(3))
        n = np.cross(b - a, c - a)
        return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)

    def volume(self):
        a, b, c = (self.v[self.f[:, i]] for i in range(3))
        return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)

    @property
    def lo(self):
        return self.v.min(0)

    @property
    def hi(self):
        return self.v.max(0)


def _solid(v, f):
    """Drop zero-area faces and make a closed shape face outward."""
    m = Mesh(v, f)
    a, b, c = (m.v[m.f[:, i]] for i in range(3))
    keep = np.linalg.norm(np.cross(b - a, c - a), axis=1) > 1e-10
    m = Mesh(m.v, m.f[keep])
    if m.volume() < 0:
        m.f = m.f[:, ::-1]
    return m


# 2D outlines (lists of (x, y), used by extrude) -----------------------------
def ngon(n, r=1, phase=None):
    p = math.pi / n if phase is None else math.radians(phase)
    return [(r * math.sin(p + math.tau * i / n), r * math.cos(p + math.tau * i / n)) for i in range(n)]


def star(n, r1, r2):
    return [((r2 if i % 2 else r1) * math.sin(math.pi * i / n), (r2 if i % 2 else r1) * math.cos(math.pi * i / n))
            for i in range(2 * n)]


def gear(n, r1, r2):
    out = []
    for i in range(n):
        for k, r in ((-.3, r2), (-.18, r1), (.18, r1), (.3, r2)):
            a = math.tau * (i + k) / n
            out.append((r * math.sin(a), r * math.cos(a)))
    return out


def rrect(w, h, r):
    x, y = w / 2, h / 2
    return [(x - r, -y), (x, -y + r), (x, y - r), (x - r, y), (-x + r, y), (-x, y - r), (-x, -y + r), (-x + r, -y)]


def arc2(r, a0, a1, n, cx=0, cy=0, ry=None):
    """Points on an arc, angles in degrees, counter-clockwise from +x."""
    ry = r if ry is None else ry
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def archway(w, h, ow, oh, n=8):
    """Wall outline w x h with an arched opening ow wide, oh tall at its peak."""
    r = ow / 2
    return [(-w / 2, 0), (-w / 2, h), (w / 2, h), (w / 2, 0), (r, 0)] + arc2(r, 0, 180, n, 0, oh - r) + [(-r, 0)]


HEART = [(0, -.5), (.3, -.22), (.5, .05), (.5, .27), (.38, .42), (.2, .42), (0, .25),
         (-.2, .42), (-.38, .42), (-.5, .27), (-.5, .05), (-.3, -.22)]


# shapes ---------------------------------------------------------------------
def box(w, h, d, b=0, t=1):
    """Box on y=0. b = bevel size, t = top scale (number or (x, z))."""
    tx, tz = t if isinstance(t, tuple) else (t, t)
    half = np.array([w, h, d]) / 2
    b = min(b, half.min() * .95)
    pts, faces = [], []
    signs = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)]
    for s in signs:
        axes = [i for i in range(3) if s[i]]
        if not b and len(axes) > 1:
            continue
        poly = []
        for cx in (-1, 1):
            for cy in (-1, 1):
                for cz in (-1, 1):
                    k = (cx, cy, cz)
                    if any(s[i] and s[i] != k[i] for i in range(3)):
                        continue
                    for a in axes:
                        poly.append([k[i] * (half[i] if i == a else half[i] - b) for i in range(3)])
        n = np.array(s, float)
        u = np.cross(n, (0, 1, 0) if abs(n[1]) < .9 * np.linalg.norm(n) else (1, 0, 0))
        w2 = np.cross(n, u)
        mid = np.mean(poly, 0)
        poly.sort(key=lambda p: math.atan2((p - mid) @ w2, (p - mid) @ u))
        i0 = len(pts)
        pts += poly
        faces += [(i0, i0 + i, i0 + i + 1) for i in range(1, len(poly) - 1)]
    v = np.array(pts)
    k = (v[:, 1] + half[1]) / h
    v[:, 0] *= 1 + (tx - 1) * k
    v[:, 2] *= 1 + (tz - 1) * k
    v[:, 1] += half[1]
    return _solid(v, faces)


def loft(rings, cap=True, loop=False):
    """Skin over a list of rings, each the same number of 3D points."""
    r = np.asarray(rings, float)
    k, n = r.shape[:2]
    f = []
    for i in range(k if loop else k - 1):
        a, b = i * n, (i + 1) % k * n
        for j in range(n):
            j2 = (j + 1) % n
            f += [(a + j, a + j2, b + j2), (a + j, b + j2, b + j)]
    if cap and not loop:
        e = (k - 1) * n
        f += [(0, j + 1, j) for j in range(1, n - 1)] + [(e, e + j, e + j + 1) for j in range(1, n - 1)]
    return _solid(r.reshape(-1, 3), f)


def lathe(profile, n=12, loop=False):
    """Spin (radius, y) points around Y. loop=True joins last to first (hollow shapes)."""
    ring = [[(r * math.sin(math.pi / n + math.tau * i / n), y, r * math.cos(math.pi / n + math.tau * i / n))
             for i in range(n)] for r, y in profile]
    return loft(ring, loop=loop)


def cyl(r, h, n=12, r2=None, b=0):
    r2 = r if r2 is None else r2
    if b:
        return lathe([(r - b, 0), (r, b), (r2, h - b), (r2 - b, h)], n)
    return lathe([(r, 0), (r2, h)], n)


def cone(r, h, n=12):
    return lathe([(r, 0), (0, h)], n)


def pipe(r, ri, h, n=12):
    return lathe([(r, 0), (r, h), (ri, h), (ri, 0)], n, loop=True)


def ball(r, n=10, m=6, y=None):
    """UV sphere; y = vertical radius if squashed."""
    y = r if y is None else y
    return lathe([(r * math.sin(math.pi * i / m), -y * math.cos(math.pi * i / m)) for i in range(m + 1)], n)


def dome(r, n=10, m=3, y=None):
    y = r if y is None else y
    return lathe([(r * math.cos(math.pi / 2 * i / m), y * math.sin(math.pi / 2 * i / m)) for i in range(m + 1)], n)


def ico(r, sub=1):
    p = (1 + 5 ** .5) / 2
    v = [(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p),
         (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
         (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
         (8, 6, 7), (9, 8, 1)]
    v = [np.array(q) / np.linalg.norm(q) for q in v]
    for _ in range(sub):
        mid, nf = {}, []

        def m(a, b):
            k = (min(a, b), max(a, b))
            if k not in mid:
                q = v[a] + v[b]
                v.append(q / np.linalg.norm(q))
                mid[k] = len(v) - 1
            return mid[k]
        for a, b, c in f:
            x, y, z = m(a, b), m(b, c), m(c, a)
            nf += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
        f = nf
    return _solid(np.array(v) * r, f)


def rock(r, seed=0, rough=.22, flat=.75, sub=1):
    """Lumpy boulder sitting on y=0."""
    m = ico(r, sub).jit(r * rough, seed).sc(1, flat, 1)
    return m.at(0, -m.lo[1] * .8, 0).map(lambda x, y, z: (x, max(y, 0), z))


def _earclip(p):
    idx = list(range(len(p)))
    out = []

    def cr(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    guard = 0
    while len(idx) > 3 and guard < 5000:
        for i in range(len(idx)):
            guard += 1
            a, b, c = idx[i - 1], idx[i], idx[(i + 1) % len(idx)]
            if cr(p[a], p[b], p[c]) <= 1e-12:
                continue
            if any(cr(p[a], p[b], p[q]) >= 0 and cr(p[b], p[c], p[q]) >= 0 and cr(p[c], p[a], p[q]) >= 0
                   for q in idx if q not in (a, b, c) and p[q] not in (p[a], p[b], p[c])):
                continue
            out.append((a, b, c))
            idx.pop(i)
            break
        else:
            idx = [q for k, q in enumerate(idx) if abs(cr(p[idx[k - 1]], p[q], p[idx[(k + 1) % len(idx)]])) > 1e-12] \
                if any(abs(cr(p[idx[k - 1]], p[q], p[idx[(k + 1) % len(idx)]])) <= 1e-12 for k, q in enumerate(idx)) \
                else idx[:-1]
    return out + ([tuple(idx)] if len(idx) == 3 else [])


def extrude(poly, d, b=0):
    """Give a 2D outline thickness d along Z, centred. b = bevel."""
    p = [tuple(map(float, q)) for q in poly]
    if sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p))) < 0:
        p = p[::-1]
    n = len(p)
    inner = p
    if b:
        inner = []
        for i in range(n):
            e1 = np.subtract(p[i], p[i - 1])
            e2 = np.subtract(p[(i + 1) % n], p[i])
            n1 = np.array([-e1[1], e1[0]]) / max(np.linalg.norm(e1), 1e-9)
            n2 = np.array([-e2[1], e2[0]]) / max(np.linalg.norm(e2), 1e-9)
            inner.append(tuple(np.array(p[i]) + b * (n1 + n2) / max(1 + n1 @ n2, .35)))
    h = d / 2
    layers = [(inner, -h), (p, -h + b), (p, h - b), (inner, h)] if b else [(p, -h), (p, h)]
    side = [[(x, y, z) for x, y in q] for q, z in layers]
    v = np.array(side).reshape(-1, 3)
    f = []
    for i in range(len(layers) - 1):
        for j in range(n):
            a, a2, c, c2 = i * n + j, i * n + (j + 1) % n, (i + 1) * n + j, (i + 1) * n + (j + 1) % n
            f += [(a, a2, c2), (a, c2, c)]
    e = (len(layers) - 1) * n
    for t in _earclip(p):
        f += [(t[2], t[1], t[0]), tuple(e + q for q in t)]
    return _solid(v, f)


def slab(poly, h, b=0):
    """Extrude an outline upward from y=0; the outline's y becomes -z (top view)."""
    return extrude(poly, h, b).rx(-90).at(0, h / 2, 0)


def wedge(w, h, d):
    """Ramp, low at +Z, full height at the back."""
    return extrude([(-d / 2, 0), (d / 2, 0), (-d / 2, h)], w).ry(-90)


def gable(w, h, d, over=0):
    """Solid triangular roof block, ridge along Z."""
    return extrude([(-w / 2 - over, 0), (w / 2 + over, 0), (0, h)], d)


def roof(w, h, d, th=.12, over=.3):
    """Two sloped roof panels, ridge along Z, hanging over by `over`."""
    k = h / (w / 2)
    o = w / 2 + over
    return extrude([(-o, -over * k), (0, h), (o, -over * k), (o, -over * k + th), (0, h + th), (-o, -over * k + th)],
                   d + 2 * over)


def hip(w, h, d, over=.3, ridge=.4):
    """Four-sided roof; ridge = fraction of depth left at the top."""
    a, b = w / 2 + over, d / 2 + over
    r = d / 2 * ridge
    lo = [(-a, 0, -b), (a, 0, -b), (a, 0, b), (-a, 0, b)]
    return loft([lo, [(-.02, h, -r), (.02, h, -r), (.02, h, r), (-.02, h, r)]])


def tube(path, r, n=6, loop=False, cap=True):
    """Round bar along 3D points. r = number or one radius per point."""
    p = np.asarray(path, float)
    k = len(p)
    rs = np.full(k, r) if np.isscalar(r) else np.asarray(r, float)
    tan = np.array([(p[(i + 1) % k] - p[i - 1]) if loop else (p[min(i + 1, k - 1)] - p[max(i - 1, 0)])
                    for i in range(k)])
    tan /= np.maximum(np.linalg.norm(tan, axis=1, keepdims=True), 1e-9)
    ref = np.array([0, 0, 1.]) if abs(tan[0][2]) < .9 else np.array([1., 0, 0])
    u = np.cross(tan[0], ref)
    rings = []
    for i in range(k):
        u = u - tan[i] * (u @ tan[i])
        u /= max(np.linalg.norm(u), 1e-9)
        w = np.cross(tan[i], u)
        rings.append([p[i] + rs[i] * (math.cos(a) * u + math.sin(a) * w)
                      for a in (math.pi / n + math.tau * j / n for j in range(n))])
    return loft(rings, cap=cap, loop=loop)


def rod(a, b, r, n=6, r2=None):
    return tube([a, b], [r, r if r2 is None else r2], n)


def beam(a, b, w, h=None):
    """Square bar between two points; w across, h thick."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    ln = np.linalg.norm(d)
    z = d / ln
    x = np.cross((0, 1, 0) if abs(z[1]) < .99 else (0, 0, 1), z)
    x /= np.linalg.norm(x)
    y = np.cross(z, x)
    m = box(w, h or w, ln).at(0, -(h or w) / 2, ln / 2)
    return m.mat(np.array([x, y, z]).T).at(*a)


def torus(R, r, n=16, m=6, arc=360):
    """Ring lying flat (hole along Y)."""
    k = n if arc == 360 else n + 1
    pts = [(R * math.sin(math.radians(arc) * i / n), 0, R * math.cos(math.radians(arc) * i / n)) for i in range(k)]
    return tube(pts, r, m, loop=arc == 360)


def sect(rows, r=.25):
    """Body made of rounded-box slices along Z. Each row: (z, bottom, top, width[, top width])."""
    rings = []
    for z, y0, y1, w, *tw in rows:
        h, tw = max(y1 - y0, 1e-3), (tw[0] if tw else w)
        q = r * min(h, w, max(tw, w * .3))
        x, X = w / 2, tw / 2
        rings.append([(x - q, y0, z), (x, y0 + q, z), (X, y1 - q, z), (X - min(q, X), y1, z),
                      (-X + min(q, X), y1, z), (-X, y1 - q, z), (-x, y0 + q, z), (-x + q, y0, z)])
    return loft(rings)


def ground(w, d, n, fn, depth=.3):
    """Heightfield tile with n x n cells and solid sides; fn(x, z) -> y."""
    xs, zs = np.linspace(-w / 2, w / 2, n + 1), np.linspace(-d / 2, d / 2, n + 1)
    top = [(x, fn(x, z), z) for z in zs for x in xs]
    k = n + 1
    f = []
    for j in range(n):
        for i in range(n):
            a = j * k + i
            f += [(a, a + k, a + 1), (a + 1, a + k, a + k + 1)]
    edge = list(range(k)) + [j * k + n for j in range(1, k)] + [n * k + i for i in range(n - 1, -1, -1)] \
        + [j * k for j in range(n - 1, 0, -1)]
    base = len(top)
    v = top + [(top[e][0], -depth, top[e][2]) for e in edge]
    m = len(edge)
    for i in range(m):
        a, b = edge[i], edge[(i + 1) % m]
        f += [(a, b, base + (i + 1) % m), (a, base + (i + 1) % m, base + i)]
    f += [(base, base + i, base + i + 1) for i in range(1, m - 1)]
    return Mesh(v, f)


# objects with moving parts ----------------------------------------------------
class Obj:
    """A static body plus named parts that turn around their own pivot."""

    def __init__(self, body=None):
        self.body = body if body is not None else Mesh()
        self.nodes = []  # (name, mesh, pivot, parent)
        self.anims = {}  # name -> {node: [(time, (rx, ry, rz)[, (dx, dy, dz)])]}

    def node(self, name, mesh, pivot=(0, 0, 0), parent=None):
        """mesh and pivot are both in model space, wherever the part's parent is."""
        self.nodes.append((name, mesh, tuple(map(float, pivot)), parent))
        return self

    def anim(self, name, tracks):
        self.anims[name] = tracks
        return self

    def all(self):
        return sum([self.body] + [n[1] for n in self.nodes], Mesh())

    def shift(self, dy):
        o = Obj(self.body.at(0, dy, 0) if self.body else self.body)
        o.nodes = [(n, m.at(0, dy, 0), (p[0], p[1] + dy, p[2]), q) for n, m, p, q in self.nodes]
        o.anims = self.anims
        return o


# registry ---------------------------------------------------------------------
REGISTRY = {}


def model(tags="", v=None, pivot="base", limit=6000):
    """Register a model function. v = {suffix: kwargs} makes one model per variant.

    pivot: base = stands on y=0, grip = held in a hand, center, wall = back at z=0,
    top = hangs down from y=0.
    """
    def deco(fn):
        pack = fn.__module__.rsplit(".", 1)[-1]
        for suffix, kw in (v or {"": {}}).items():
            name = f"{fn.__name__}_{suffix}" if suffix else fn.__name__
            if name in REGISTRY:
                raise ValueError(f"duplicate model name: {name}")
            REGISTRY[name] = dict(pack=pack, fn=fn, kw=kw, tags=tags.split(), pivot=pivot, limit=limit)
        return fn
    return deco


def frames(P, ups=None, loop=False):
    """(right, up, forward) unit vectors along a 3D path; ups = one up vector or one per point."""
    P = np.array(P, float)
    unit = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
    if loop:
        T = unit(np.roll(P, -1, 0) - np.roll(P, 1, 0))
    else:
        T = np.zeros_like(P)
        T[1:-1] = unit(unit(P[2:] - P[1:-1]) + unit(P[1:-1] - P[:-2]))
        for i, j in ((0, 1), (-1, -2)):  # exact tangents on arcs, so tiles join cleanly
            c = unit((P[j] - P[i]) * (1 if i == 0 else -1))
            T[i] = c if len(P) == 2 else 2 * (c @ T[j]) * c - T[j]
    U = np.broadcast_to(np.array((0, 1, 0) if ups is None else ups, float), P.shape)
    R = unit(np.cross(U, T))
    return R, np.cross(T, R), T


def sweep(P, prof, ups=None, loop=False):
    """Run the closed 2D profile [(right, up), ...] along a 3D path: roads, rails, rivers, gutters."""
    R, U, _ = frames(P, ups, loop)
    P = np.array(P, float)
    return flip(loft([[tuple(P[i] + R[i] * x + U[i] * y) for x, y in prof] for i in range(len(P))], loop=loop))


def flip(m):
    """Turn a solid right side out if its faces came out reversed (after loft or extrude of a clockwise outline)."""
    return m if m.volume() > 0 else Mesh(m.v, m.f[:, ::-1], m.col, m.sm)


def curve(pts, times=2, loop=False):
    """Round off a path (list of points) by cutting its corners; use before tube()."""
    p = np.asarray(pts, float)
    for _ in range(times):
        q = np.roll(p, -1, 0) if loop else p[1:]
        a = p if loop else p[:-1]
        cut = np.stack([a * .75 + q * .25, a * .25 + q * .75], 1).reshape(-1, p.shape[1])
        p = cut if loop else np.vstack([p[:1], cut[1:-1], p[-1:]])
    return p


def wrap(m, r):
    """Bend a flat mesh that faces +Z (such as text) around a cylinder of radius r; its z=0 plane lands on the surface."""
    return m.map(lambda x, y, z: (math.sin(x / r) * (r + z), y, math.cos(x / r) * (r + z)))


def convex(points):
    """Convex solid around a few points (dice, cut gems). Meant for up to about 40 points."""
    import itertools
    p = np.asarray(points, float)
    faces = {}
    for a, b, c in itertools.combinations(range(len(p)), 3):
        n = np.cross(p[b] - p[a], p[c] - p[a])
        k = np.linalg.norm(n)
        if k < 1e-12:
            continue
        d = (p - p[a]) @ (n / k)
        s = np.abs(p).max() * 1e-6
        if d.max() < s or d.min() > -s:
            faces[tuple(np.flatnonzero(np.abs(d) < s))] = n / k
    f = []
    mid = p.mean(0)
    for ids, n in faces.items():
        q = p[list(ids)]
        c = q.mean(0)
        n = n if (c - mid) @ n > 0 else -n
        u = (q[0] - c) / np.linalg.norm(q[0] - c)
        w = np.cross(n, u)
        o = [ids[i] for i in np.argsort([math.atan2((r - c) @ w, (r - c) @ u) for r in q])]
        f += [(o[0], o[i], o[i + 1]) for i in range(1, len(o) - 1)]
    return Mesh(p, f)
