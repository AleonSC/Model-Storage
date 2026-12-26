"""Builders for animals and monsters: rounded bodies along Z, four-legged rigs and their animations."""
from kit import *


def hull(rows, n=8, sub=2):
    """Smooth body along +Z. rows: (z, centre y, half width, half height). sub = extra slices between rows."""
    r = np.array(rows, float)
    t = np.linspace(0, len(r) - 1, (len(r) - 1) * sub + 1)
    q = np.array([[np.interp(x, range(len(r)), r[:, k]) for k in range(4)] for x in t])
    return loft([[(w * math.sin(a), y + h * -math.cos(a), z) for a in (math.pi / n + math.tau * j / n for j in range(n))] for z, y, w, h in q])


def patch(m, colour, seed, scale, amount, test=None):
    """Recolour about `amount` (0-1) of the faces in blobs. Bigger scale = smaller blobs."""
    p = rng(seed).uniform(0, 6, 6)
    x, y, z = (m.v[m.f].mean(1) * scale).T
    q = np.sin(x + p[0]) + np.sin(y * 1.1 + p[1]) + np.sin(z * .9 + p[2]) + .6 * np.sin((x + z) * 1.7 + p[3]) + .6 * np.sin((y - z) * 1.9 + p[4])
    lim = np.quantile(q, 1 - amount)
    hit = {tuple(np.round(c, 6)) for c, v in zip(m.v[m.f].mean(1), q) if v > lim}
    return m.cif(colour, lambda *c: tuple(np.round(c, 6)) in hit and (test is None or test(*c)))


def eyes(x, y, z, r=.018, c="black", white=0):
    m = ico(r, 1).at(x, y, z).mx().c(c)
    return m + (ico(r * white, 1).at(x * .97, y, z - r * .55).mx().c("white") if white else Mesh())


def sw(a, t):
    return [(0, (a, 0, 0)), (t, (-a, 0, 0)), (2 * t, (a, 0, 0))]


def quad(body, head, neck, leg, lx, lz, ly, tail=None, tz=None, t=.35, stride=26, back=None):
    """Four-legged rig. body/head/tail meshes in model space; leg = front-left leg drawn at the origin with its
    top at y=ly; lx, lz = leg positions (lz = front, or (front, back)); neck / tz = pivots of head and tail."""
    fz, bz = lz if isinstance(lz, tuple) else (lz, -lz)
    o = Obj().node("body", body, (0, ly, 0)).node("head", head, neck, "body")
    if tail is not None:
        o.node("tail", tail, tz, "body")
    back = back or leg
    for n, m, x, z in (("leg_fl", leg, lx, fz), ("leg_fr", leg, -lx, fz), ("leg_bl", back, lx, bz), ("leg_br", back, -lx, bz)):
        o.node(n, (m if x > 0 else m.flip("x")).at(x, 0, z), (x, ly, z), "body")
    a, z3 = stride, (0, 0, 0)
    b = ly * .05
    wag = lambda q, d: {"tail": [(0, (0, q, 0)), (d / 2, (0, -q, 0)), (d, (0, q, 0))]} if tail is not None else {}
    o.anim("walk", {"leg_fl": sw(a, t), "leg_br": sw(a, t), "leg_fr": sw(-a, t), "leg_bl": sw(-a, t), "head": [(i * t / 2, (3 if i % 2 else 0, 0, 0)) for i in range(5)], "body": [(i * t / 2, z3, (0, b if i % 2 else 0, 0)) for i in range(5)]} | wag(10, 2 * t))
    r = t * .55
    o.anim("run", {"leg_fl": sw(a * 1.7, r), "leg_fr": [(0, (a * 1.3, 0, 0)), (r * .2, (a * 1.7, 0, 0)), (r * 1.2, (-a * 1.7, 0, 0)), (2 * r, (a * 1.3, 0, 0))], "leg_bl": sw(-a * 1.7, r), "leg_br": [(0, (-a * 1.3, 0, 0)), (r * .2, (-a * 1.7, 0, 0)), (r * 1.2, (a * 1.7, 0, 0)), (2 * r, (-a * 1.3, 0, 0))],
                   "body": [(0, (-5, 0, 0), (0, b * 2, 0)), (r, (5, 0, 0), (0, 0, 0)), (2 * r, (-5, 0, 0), (0, b * 2, 0))], "head": [(0, (6, 0, 0)), (r, (-6, 0, 0)), (2 * r, (6, 0, 0))]} | wag(6, 2 * r))
    o.anim("idle", {"head": [(0, z3), (1, (3, 8, 0)), (2, z3), (3, (3, -8, 0)), (4, z3)]} | ({"tail": [(i * .5, (0, 14 * (-1) ** i, 0)) for i in range(9)]} if tail is not None else {}))
    o.anim("eat", {"head": [(0, z3), (.5, (55, 0, 0)), (.8, (48, 0, 0)), (1.1, (55, 0, 0)), (1.4, (48, 0, 0)), (1.7, (55, 0, 0)), (2.2, z3)]})
    o.anim("attack", {"body": [(0, z3, z3), (.15, (6, 0, 0), (0, -b, -b * 4)), (.3, (-10, 0, 0), (0, b * 2, b * 10)), (.6, z3, z3)], "head": [(0, z3), (.15, (-20, 0, 0)), (.3, (22, 0, 0)), (.6, z3)]})
    return o.anim("die", {"body": [(0, z3, z3), (.5, (0, 0, 80), (0, -ly * .55, 0)), (.6, (0, 0, 90), (0, -ly * .6, 0)), (2, (0, 0, 90), (0, -ly * .6, 0))]})


def shrink(o, s):
    """Scale a rigged Obj, including its animation offsets."""
    q = Obj()
    q.nodes = [(n, m.sc(s) if m else m, tuple(x * s for x in p), pa) for n, m, p, pa in o.nodes]
    q.anims = {a: {n: [(k[0], k[1], tuple(x * s for x in k[2])) if len(k) > 2 else k for k in ks] for n, ks in t.items()} for a, t in o.anims.items()}
    return q


def hair(style, c):
    """Hair for a 1.8 m person, in model space: short long bun pony spiky mohawk afro bald."""
    base = dome(.142, 9, 3, .15).at(0, 1.665, -.012) + box(.27, .12, .12, .03).at(0, 1.56, -.085)
    if style == "short":
        top = base + box(.155, .05, .05, .02).at(0, 1.72, .106)
    elif style == "long":
        top = base + box(.28, .38, .1, .04, .85).at(0, 1.33, -.1) + box(.05, .3, .1, .02).at(.128, 1.4, -.03).mx() + box(.155, .05, .05, .02).at(0, 1.725, .106)
    elif style == "bun":
        top = base + ico(.075, 1).at(0, 1.80, -.09) + box(.155, .04, .05, .015).at(0, 1.735, .108)
    elif style == "pony":
        top = base + tube([(0, 1.72, -.13), (0, 1.70, -.22), (0, 1.52, -.24), (0, 1.36, -.2)], [.035, .055, .05, .012], 6) + box(.155, .04, .05, .015).at(0, 1.735, .108)
    elif style == "spiky":
        top = base + sum(cone(.05, .15, 5).rx(a).rz(b).at(math.sin(math.radians(-b)) * .1, 1.77, math.sin(math.radians(a)) * .1) for a, b in ((0, 0), (40, 0), (-40, 0), (0, 40), (0, -40), (35, 35), (35, -35), (-35, 35), (-35, -35)))
    elif style == "mohawk":
        top = extrude([(.12, 1.72), (.13, 1.86), (.03, 1.94), (-.1, 1.9), (-.17, 1.76), (-.14, 1.6), (0, 1.74)], .04, .01).ry(-90)
    elif style == "afro":
        top = ico(.21, 1).at(0, 1.73, -.05)
    elif style == "bald":
        return Mesh()
    return top.c(c)
