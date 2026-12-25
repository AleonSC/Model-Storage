"""Ancient worlds: Greek and Roman, Egyptian, Japanese, Chinese, Aztec and Maya, Norse, and stone-age buildings, statues and props."""
from font import text
from kit import *


def flip(q):
    return q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm)


def column(h, r, c="marble", kind="doric", n=12):
    """Classical column standing at the origin."""
    m = box(r * 2.7, h * .035, r * 2.7).c(c) + torus(r * 1.08, r * .16, n, 5).at(0, h * .05, 0).c(c)
    y0, y1 = h * .06, h * .9
    m += lathe([(r, y0), (r * 1.0, y0 + (y1 - y0) * .35), (r * .84, y1), (0, y1)], n).c(c) + (box(r * .1, (y1 - y0) * .94, r * .12).at(0, y0 + .02, r * .9)).rad(n // 2).c("stone_light")
    if kind == "ionic":
        m += (cyl(r * .42, r * 1.9, 10).at(0, -r * .95, 0).rx(90).at(r * .95, y1 + h * .03, 0)).mx().c(c) + box(r * 1.9, h * .05, r * 1.8).at(0, y1, 0).c(c)
    elif kind == "corinthian":
        m += lathe([(r * .85, 0), (r * 1.3, h * .08), (0, h * .08)], n).at(0, y1 - h * .02, 0).c(c) + (cone(r * .3, h * .07, 4).rx(18).at(0, y1 - h * .01, r * 1.0)).rad(8).c("gold")
    else:
        m += lathe([(r * .84, 0), (r * 1.25, h * .05), (0, h * .05)], n).at(0, y1, 0).c(c)
    return m + box(r * 2.7, h * .05, r * 2.7).at(0, h * .95, 0).c(c)


def pedi(w, h, d, c="marble", r="clay"):
    return extrude([(-w / 2, 0), (w / 2, 0), (0, h)], d).c(c) + (extrude([(0, h), (0, h + .16), (-w / 2 - .25, 0), (-w / 2 - .1, -.02)], d + .3)).mx().c(r)


@model("ancient greek roman classical building ruin", v={n: dict(k=n) for n in ("temple_big", "temple_small", "temple_ruin", "temple_round", "column_doric", "column_ionic", "column_corinthian", "column_broken", "column_fallen", "arch_triumph", "aqueduct", "colosseum", "amphitheatre", "villa_roman", "fountain_classic", "wall_greek", "gate_greek", "statue_discus", "statue_goddess", "statue_bust", "statue_horse", "obelisk_roman", "altar_greek", "brazier_greek", "amphora", "amphora_tall", "vase_greek", "krater", "laurel", "chariot", "trireme", "shield_hoplite", "helmet_corinthian", "helmet_centurion", "sword_gladius", "standard_eagle", "trojan_horse", "sundial", "bench_marble", "market_stall_greek")}, limit=9000)
def greek(k):
    steps = lambda w, d, n=3, s=.35, h=.22: sum(box(w + (n - i) * s * 2, h, d + (n - i) * s * 2).at(0, i * h, 0) for i in range(n)).c("marble")
    ped = lambda h=.6, w=.9: box(w, h * .2, w, .01).c("stone_light") + box(w * .82, h * .65, w * .82).at(0, h * .2, 0).c("marble") + box(w * .95, h * .15, w * .95, .01).at(0, h * .85, 0).c("stone_light")
    if k in ("temple_big", "temple_small", "temple_ruin"):
        W, D, H, nx, nz = (8, 12, 4, 6, 8) if k != "temple_small" else (4.4, 5, 3, 4, 3)
        g = rng(3)
        ps = [(x, z) for x in np.linspace(-W / 2 + .4, W / 2 - .4, nx) for z in np.linspace(-D / 2 + .4, D / 2 - .4, nz) if abs(x) > W / 2 - .5 or abs(z) > D / 2 - .5]
        m = steps(W, D)
        if k != "temple_ruin":
            m += sum(column(H, .3, n=8).at(x, .66, z) for x, z in ps)
            m += box(W + .2, .6, D + .2).at(0, .66 + H, 0).c("marble") + box(W + .5, .15, D + .5).at(0, 1.26 + H, 0).c("stone_light") + pedi(W + .3, W * .17, D + .3).at(0, 1.41 + H, 0) + box(W * .55, H, D * .6).at(0, .66, -D * .05).c("cream") + box(1.2, 2.6, .1).at(0, .66, D * .25).c("wood_dark")
            return m + (box(.35, .3, .05).cen(int(W / .8), .8)).at(0, .8 + H, D / 2 + .1).c("blue") + extrude(star(8, W * .06, W * .025), .1).at(0, 1.41 + H + W * .055, D / 2 + .15).c("gold")
        for i, (x, z) in enumerate(ps):
            h = float(g.uniform(.2, 1))
            m += (column(H, .3, n=8) if h > .5 else lathe([(.3, 0), (.29, H * h), (.1, H * h + .15), (0, H * h)], 8).c("marble")).at(x, .66, z)
        return m + box(4.4, .6, .8).at(-1.8, .66 + H, D / 2 - .4).c("marble") + lathe([(.3, 0), (.27, 2.4), (0, 2.4)], 8).rx(88).ry(40).at(-.5, .95, .5).c("marble") + sum(box(.6, .4, .5, .02).ry(i * 40).rx(i * 9).at(x, .7, z) for i, (x, z) in enumerate(((1.5, 1), (0, 3), (2, -2.5), (-2, -3)))).c("stone_light") + sum(ico(.3, 1).at(x, .7, z) for x, z in ((3, 2), (-3, -1), (1, -4))).c("leaf_dark")
    if k == "temple_round":
        return sum(cyl(3.2 - i * .35, .22, 20).at(0, i * .22, 0) for i in range(3)).c("marble") + sum(column(3.2, .24, "marble", "corinthian", 8).at(math.sin(a) * 2.1, .66, math.cos(a) * 2.1) for a in np.linspace(0, math.tau, 11)[:-1]) + cyl(2.45, .45, 20).at(0, 3.86, 0).c("marble") + dome(2.3, 20, 4, 1.2).at(0, 4.31, 0).c("clay") + ico(.18, 1).at(0, 5.6, 0).c("gold") + cyl(1.2, 3.2, 14).at(0, .66, 0).c("cream") + box(.8, 2, .1).at(0, .66, 1.2).c("wood_dark")
    if k.startswith("column_"):
        t = k[7:]
        if t in ("doric", "ionic", "corinthian"):
            return column(4, .32, "marble", t)
        if t == "broken":
            return box(.86, .14, .86).c("marble") + torus(.345, .05, 12, 5).at(0, .2, 0).c("marble") + lathe([(.32, .24), (.31, 1.6), (0, 1.75)], 12).jit(.03, 2).c("marble") + sum(rock(.14, i).at(x, 0, z) for i, (x, z) in enumerate(((.55, .2), (-.5, .35), (.2, .6)))).c("stone_light")
        return (sum(cyl(.31, .85, 12).at(0, -.42, 0).rx(90).ry(a).at(x, .31, z) for a, x, z in ((4, 0, -1), (-6, .06, 0), (14, -.08, 1.05)))).c("marble") + box(.86, .22, .86).rx(70).at(.1, .3, 1.75).c("stone_light")
    if k == "arch_triumph":
        A = [(math.cos(a) * 1.3, 3 + math.sin(a) * 1.3) for a in np.linspace(0, math.pi, 13)]
        return flip(extrude([(1.3, 0), (3, 0), (3, 5.4), (-3, 5.4), (-3, 0), (-1.3, 0)] + A[::-1], 2)).c("cream") + box(6.5, .3, 2.4).at(0, 5.4, 0).c("stone_light") + box(6, 1.3, 1.9).at(0, 5.7, 0).c("cream") + box(6.4, .2, 2.3).at(0, 7, 0).c("stone_light") + (column(4.8, .24, "marble", "corinthian", 8).at(2.15, .3, 1.15) + box(.9, .3, .8).at(2.15, 0, 1.2).c("stone_light")).mx().mz() + text("VICTORIA", .6, .05).at(0, 6.0, .95).c("brass") + torus(1.4, .12, 14, 5, arc=180).rx(90).map(lambda x, y, z: (x, abs(y), z)).at(0, 3, 1.0).c("stone_light")
    if k == "aqueduct":
        def arc_(r, y0, h):
            return [(math.cos(a) * r, y0 + math.sin(a) * r) for a in np.linspace(math.pi, 0, 11)]
        big = flip(extrude([(2.4, 0), (2.4, 4.6), (-2.4, 4.6), (-2.4, 0), (-1.8, 0)] + arc_(1.8, 2.2, 0) + [(1.8, 0)], 1.4)).c("sandstone")
        sm = lambda x: flip(extrude([(.8, 0), (.8, 1.7), (-.8, 1.7), (-.8, 0), (-.5, 0)] + arc_(.5, .8, 0) + [(.5, 0)], 1.1)).at(x, 4.8, 0).c("sandstone")
        return big + box(5, .2, 1.7).at(0, 4.6, 0).c("sand") + sum(sm(x) for x in (-1.6, 0, 1.6)) + box(4.8, .15, 1.3).at(0, 6.5, 0).c("sand") + (box(4.8, .35, .2).at(0, 6.65, .5)).mz().c("sandstone") + box(4.8, .2, .8).at(0, 6.65, 0).c("water")
    if k == "colosseum":
        m = Mesh()
        n = 24
        for i in range(n):
            a = i * math.tau / n
            top = 3 if (i * 360 / n) < 215 else 2
            for f in range(top):
                r = 6
                w = math.tau * r / n
                bx = flip(extrude([(w / 2 + .02, 0), (w / 2 + .02, 1.5), (-w / 2 - .02, 1.5), (-w / 2 - .02, 0), (-w * .28, 0), (-w * .28, .8), (-w * .14, 1.1), (w * .14, 1.1), (w * .28, .8), (w * .28, 0)], .5))
                m += (bx.at(0, f * 1.55, r) + box(w + .1, .1, .7).at(0, f * 1.55 + 1.48, r)).ry(math.degrees(a)).sc(1.15, 1, .9).c("sandstone" if f % 2 else "sand")
        m += sum(pipe(5.4 - i * .7, 4.6 - i * .7, 1.8 - i * .5, 24) for i in range(3)).sc(1.15, 1, .9).c("cream") + cyl(2.6, .1, 24).sc(1.15, 1, .9).c("sand")
        return m
    if k == "amphitheatre":
        def ring(r0, r1, h):
            A = np.linspace(-.15, math.pi + .15, 21)
            return flip(slab([(math.cos(a) * r1, math.sin(a) * r1) for a in A] + [(math.cos(a) * r0, math.sin(a) * r0) for a in A[::-1]], h))
        return sum(ring(2.6 + i * .7, 3.3 + i * .7, .4 * (i + 1)).c("cream" if i % 2 else "marble") for i in range(6)) + cyl(2.4, .08, 24).c("sand") + box(6.4, .7, 1.8).at(0, 0, 3.0).c("stone_light") + sum(column(2.4, .18, n=8).at(x, .7, 3.4) for x in (-2.6, -1.3, 0, 1.3, 2.6)) + box(6, .35, .6).at(0, 3.1, 3.4).c("marble")
    if k == "villa_roman":
        return box(8, .2, 7).c("stone_light") + box(7.4, 2.6, 2.4).at(0, .2, -2).c("cream") + (box(2.2, 2.6, 3.6).at(2.6, .2, 1.0)).mx().c("cream") + roof(7.4, .9, 2.4, .12, .3).at(0, 2.8, -2).c("clay") + gable(7.4, .9, 2.4).at(0, 2.8, -2).c("cream") + (hip(2.6, .8, 4.1, .2).at(2.6, 2.8, 1.1)).mx().c("clay") + sum(column(2.3, .13, n=8).at(x, .2, -.4) for x in (-1.1, 0, 1.1)) + box(3, .2, .6).at(0, 2.5, -.4).c("marble") + box(1.6, .3, 1.6).at(0, .2, 1.3).c("marble") + box(1.3, .32, 1.3).at(0, .2, 1.3).c("water") + (box(.6, .8, .05).at(2.6, 1.2, 2.82)).mx().c("wood_dark") + box(.9, 1.8, .05).at(0, .2, -.78).c("wood_dark") + (cone(.3, 1.8, 7).at(3.4, .2, 3.1)).mx().c("pine")
    if k == "fountain_classic":
        return cyl(1.8, .15, 18).c("stone_light") + pipe(1.6, 1.4, .55, 18).at(0, .1, 0).c("marble") + cyl(1.42, .4, 18).at(0, .1, 0).c("water") + lathe([(.3, .1), (.16, .4), (.14, 1.1), (.8, 1.4), (.75, 1.42), (0, 1.3)], 14).c("marble") + cyl(.68, .02, 14).at(0, 1.38, 0).c("water") + lathe([(.1, 1.3), (.08, 1.8), (.35, 1.95), (0, 1.92)], 12).c("marble") + sum(tube([(math.sin(a) * .05, 2.0, math.cos(a) * .05), (math.sin(a) * .25, 2.25, math.cos(a) * .25), (math.sin(a) * .5, 1.45, math.cos(a) * .5)], [.02, .03, .02], 4) for a in np.linspace(0, math.tau, 7)[:-1]).c("sky") + sum(tube([(math.sin(a) * .75, 1.42, math.cos(a) * .75), (math.sin(a) * .95, 1.3, math.cos(a) * .95), (math.sin(a) * 1.05, .5, math.cos(a) * 1.05)], .035, 4) for a in np.linspace(0, math.tau, 9)[:-1]).c("sky")
    if k == "wall_greek":
        return box(4, 2.4, .5).c("cream") + box(4, .3, .6).c("stone_light") + box(4, .15, .7).at(0, 2.4, 0).c("marble") + sum((box(.3, .06, .02) + box(.06, .3, .02).at(-.12, 0, 0) + box(.3, .06, .02).at(0, .24, 0) + box(.06, .18, .02).at(.12, .12, 0) + box(.16, .06, .02).at(.05, .12, 0)).at(-1.8 + i * .4, 1.95, .25) for i in range(10)).c("blue")
    if k == "gate_greek":
        return (box(1, 4, 1).at(2, 0, 0)).mx().c("cream") + (column(3.6, .24, "marble", "ionic", 8).at(2, 0, .8)).mx() + box(5.6, .6, 1.5).at(0, 4, .2).c("marble") + pedi(5.6, 1.0, 1.5).at(0, 4.6, .2) + (box(1.45, 3.4, .14).at(.74, 0, 0)).mx().c("wood") + (torus(.12, .025, 10, 4).rx(90).at(.2, 1.6, .1)).mx().c("gold") + box(3, .6, .3).at(0, 3.4, 0).c("cream")
    if k.startswith("statue_"):
        t = k[7:]
        c = "marble"
        if t == "bust":
            return ped(1.0, .6) + (lathe([(.12, 0), (.22, .06), (.3, .2), (.26, .32), (.09, .4), (.08, .5), (0, .5)], 12).sc(1, 1, .65) + ico(.14, 2).sc(.9, 1.2, 1).at(0, .62, .01) + cone(.025, .08, 4).rx(100).at(0, .62, .13) + sum(ico(.045, 1).at(math.sin(a) * .12, .7 + .05 * math.cos(b), math.cos(a) * .12 - .03) for a in np.linspace(.6, 5.6, 9) for b in (0, 2.6)) + ico(.07, 1).at(0, .5, .1)).at(0, 1.0, 0).c(c)
        if t == "horse":
            return ped(.9, 1.5).sc(1, 1, 1.4) + (tube([(0, 1.0, -.55), (0, 1.1, -.2), (0, 1.25, .25), (0, 1.7, .5), (0, 1.95, .62)], [.2, .25, .24, .13, .1], 9) + tube([(0, 1.98, .55), (0, 1.9, .8), (0, 1.82, .92)], [.09, .075, .05], 7) + (tube([(.12, .95, -.5), (.13, .5, -.62), (.13, 0, -.5)], [.11, .06, .05], 6) + tube([(.12, 1.1, .3), (.13, .85, .6), (.13, .6, .45)], [.09, .06, .05], 6) + cone(.03, .1, 4).at(.05, 2.05, .55)).mx() + tube([(0, 1.05, -.6), (0, 1.1, -.85), (0, .5, -.9)], [.05, .08, .02], 6) + box(.05, .45, .16).rx(-35).at(0, 1.45, .3)).at(0, .9, 0).c(c)
        leg = lambda a, b, d: tube([a, b, d], [.09, .07, .045], 7) + box(.08, .05, .2, .015).at(d[0], d[1] - .05, d[2] + .04)
        head = ico(.11, 2).sc(.9, 1.15, 1).at(0, 1.6, 0) + ico(.12, 1).at(0, 1.64, -.03)
        if t == "discus":
            return ped(.7, 1.0) + (tube([(0, .85, 0), (0, 1.1, .03), (0, 1.35, .1), (0, 1.48, .12)], [.15, .14, .19, .06], 9) + head.at(0, -.03, .13) + leg((.08, .85, 0), (.14, .5, .2), (.1, .05, .0)) + leg((-.08, .85, 0), (-.12, .48, -.12), (-.1, .12, -.45)) + tube([(.17, 1.38, .1), (.4, 1.45, -.15), (.45, 1.65, -.42)], [.06, .05, .035], 6) + tube([(-.17, 1.36, .1), (-.24, 1.05, .28), (.02, .75, .32)], [.06, .05, .035], 6) + cyl(.13, .04, 14).rx(90).at(.47, 1.7, -.5)).at(0, .7, 0).c(c)
        return ped(.7, 1.0) + (lathe([(.32, 0), (.24, .5), (.17, .95), (.2, 1.25), (.17, 1.42), (.06, 1.5), (0, 1.5)], 12).sc(1, 1, .8) + (box(.03, .95, .03).at(0, .0, .22)).rx(-6).rad(9).sc(1, 1, .8) + head + cone(.09, .16, 7).rx(-60).at(0, 1.68, -.1) + tube([(.18, 1.38, 0), (.36, 1.2, .1), (.32, 1.5, .28), (.3, 1.75, .3)], [.055, .05, .04, .035], 6) + tube([(-.18, 1.38, 0), (-.3, 1.1, .08), (-.18, .95, .25)], [.055, .05, .035], 6)).at(0, .7, 0).c(c) + (cone(.05, .2, 7).rx(180).at(.3, 2.62, .3).c("gold") + cone(.05, .12, 6).at(.3, 2.62, .3).c("glow_orange"))
    if k == "obelisk_roman":
        return box(1.8, .3, 1.8).c("stone_light") + box(1.3, .8, 1.3).at(0, .3, 0).c("marble") + box(1.45, .12, 1.45).at(0, 1.1, 0).c("stone_light") + loft([[(x * w, y, z * w) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((1.22, .4), (6, .27), (6.5, .01))]).c("rose").cif("gold", lambda x, y, z: y > 6) + sum((box(.2, .05, .02) + box(.05, .15, .02).at(.05, .08, 0)).at(0, 1.6 + i * .42, .4 - i * .012) for i in range(10)).c("maroon")
    if k == "altar_greek":
        return cyl(.7, .15, 16).c("stone_light") + cyl(.5, .75, 16).at(0, .15, 0).c("marble") + cyl(.65, .12, 16).at(0, .9, 0).c("marble") + cyl(.4, .04, 14).at(0, 1.02, 0).c("charcoal") + cone(.18, .45, 7).at(0, 1.04, 0).c("glow_orange") + cone(.1, .3, 6).at(.03, 1.05, .05).c("glow_yellow") + (tube([(0, .72, .5), (.1, .62, .5), (.2, .72, .47)], .02, 4)).rad(8).c("leaf_dark")
    if k == "brazier_greek":
        return (rod((.1, .9, 0), (.32, 0, 0), .025, 5) + cone(.04, .08, 5).at(.32, 0, 0)).rad(3).c("bronze") + torus(.2, .015, 12, 4).at(0, .5, 0).c("bronze") + lathe([(.06, .85), (.3, 1.0), (.34, 1.12), (.3, 1.12), (0, 1.02)], 14).c("bronze") + cone(.18, .5, 7).at(0, 1.08, 0).c("glow_orange") + cone(.1, .34, 6).at(.04, 1.08, .06).c("glow_yellow")
    if k in ("amphora", "amphora_tall", "vase_greek", "krater"):
        P = {"amphora": [(.05, 0), (.08, .04), (.2, .25), (.21, .4), (.09, .58), (.07, .7), (.1, .74), (0, .72)], "amphora_tall": [(.02, 0), (.07, .1), (.17, .5), (.18, .75), (.07, .92), (.06, 1.1), (.09, 1.14), (0, 1.12)], "vase_greek": [(.1, 0), (.1, .03), (.05, .07), (.2, .25), (.23, .38), (.1, .5), (.08, .56), (.14, .62), (0, .58)], "krater": [(.14, 0), (.14, .04), (.05, .1), (.17, .2), (.2, .38), (.29, .5), (.26, .5), (.17, .38), (0, .3)]}[k]
        h = max(y for _, y in P)
        r = max(x for x, _ in P)
        m = lathe(P, 16).c("clay").cif("black", lambda x, y, z: h * .42 < y < h * .56 or y < h * .1) + (pipe(r * 1.005, r * .9, h * .02, 16).at(0, h * .5, 0).c("clay") if k != "krater" else Mesh())
        hd = (tube(curve([(.07, h * .93, 0), (r * 1.0, h * .9, 0), (r * .95, h * .62, 0)], 1), .018, 5)).mx() if k != "krater" else (tube([(.18, h * .62, 0), (.3, h * .66, 0), (.3, h * .86, 0), (.24, h * .82, 0)], .018, 5)).mx()
        return m + hd.c("black")
    if k == "laurel":
        lf = lambda a: extrude([(0, 0), (.013, .025), (0, .06), (-.013, .025)], .006).rz(a)
        return (sum((lf(42) + lf(-42)).rz(math.degrees(t)).at(math.cos(t) * .13, .19 + math.sin(t) * .13, 0) for t in np.linspace(-math.pi * .46, math.pi * .4, 10)) + tube([(math.cos(t) * .13, .19 + math.sin(t) * .13, 0) for t in np.linspace(-math.pi * .5, math.pi * .42, 14)], .006, 4)).mx().c("gold")
    if k == "chariot":
        W = lambda: pipe(.55, .47, .07, 20).at(0, -.035, 0).rz(-90).c("wood_dark") + sum(rod((0, 0, 0), (0, math.cos(a) * .5, math.sin(a) * .5), .025, 5) for a in np.linspace(0, math.tau, 9)[:-1]).c("wood") + cyl(.08, .14, 10).at(0, -.07, 0).rz(-90).c("gold")
        A = np.linspace(-1.9, 1.9, 13)
        body = flip(loft([[(math.sin(a) * .5, .6, math.cos(a) * .55), (math.sin(a) * .5, .6 + .8 * math.cos(a * .55), math.cos(a) * .55), (math.sin(a) * .46, .6 + .8 * math.cos(a * .55), math.cos(a) * .5), (math.sin(a) * .46, .6, math.cos(a) * .5)] for a in A])).c("red")
        return Obj(body + slab([(math.sin(a) * .5, math.cos(a) * .55) for a in A], .06).at(0, .56, 0).c("wood") + rod((-.62, .55, -.1), (.62, .55, -.1), .04, 6).c("wood_dark") + tube([(0, .55, .3), (0, .6, 1.2), (0, .95, 2.2)], .04, 6).c("wood_dark") + rod((-.6, .95, 2.2), (.6, .95, 2.2), .035, 6).c("wood") + extrude(star(8, .16, .07), .04).at(0, 1.05, .56).c("gold")).node("wheel_l", W().at(.62, .55, -.1), (.62, .55, -.1)).node("wheel_r", W().at(-.62, .55, -.1), (-.62, .55, -.1)).anim("roll", {n: [(i * .3, (90 * i, 0, 0)) for i in range(5)] for n in ("wheel_l", "wheel_r")})
    if k == "trireme":
        hull_ = sect([(-6, 1.2, 2.2, .3, .5), (-4.5, .3, 1.5, 1.6, 2.0), (0, .1, 1.3, 2.0, 2.5), (4.5, .2, 1.4, 1.2, 1.7), (6, .5, 1.6, .1, .2)], .4).c("wood")
        return hull_ + box(1.6, .06, 9).at(0, 1.4, 0).c("plank") + cone(.2, 1.4, 6).rx(90).at(0, .45, 5.8).c("bronze") + tube([(0, 2.0, -5.8), (0, 3.0, -6.4), (0, 3.6, -5.8), (0, 3.4, -5.2)], [.2, .16, .1, .03], 6).c("red") + (sum(rod((1.1, 1.0, z), (3.0, .05, z - .3), .035, 4) + box(.2, .03, .5).at(3.1, 0, z - .32) for z in np.linspace(-3.6, 3.6, 12)).c("wood_light") + (cyl(.16, .05, 10).rx(90).at(1.05, 1.0, 5.0).c("white") + cyl(.08, .06, 10).rx(90).at(1.05, 1.0, 5.0).c("black"))).mx() + cyl(.09, 5, 7).at(0, 1.4, .3).c("wood_dark") + rod((-2.2, 5.6, .3), (2.2, 5.6, .3), .06, 5).c("wood_dark") + flip(loft([[(x, y, .35 + .6 * math.sin((5.6 - y) / 2.8 * math.pi)) for x in (-2, 2)] + [(x, y, .39 + .6 * math.sin((5.6 - y) / 2.8 * math.pi)) for x in (2, -2)] for y in np.linspace(2.8, 5.6, 7)])).c("cream").cif("red", lambda x, y, z: 3.9 < y < 4.6)
    if k == "shield_hoplite":
        return dome(.45, 20, 4, .13).rx(90).c("bronze") + torus(.45, .03, 20, 5).rx(90).c("gold") + tube([(-.2, -.18, .13), (0, .22, .15), (.2, -.18, .13)], .035, 5).c("red") + torus(.1, .015, 10, 4).ry(90).at(0, 0, -.02).c("leather")
    if k == "helmet_corinthian":
        return ico(.15, 2).sc(.95, 1.15, 1.1).at(0, .2, 0).c("bronze") + (box(.1, .2, .04, .015).ry(38).at(.09, .0, .1)).mx().c("bronze") + (ico(.035, 1).sc(1.2, .6, .5).at(.06, .19, .14)).mx().c("black") + box(.025, .13, .03).at(0, .1, .16).c("bronze") + cyl(.13, .1, 14).at(0, .0, -.02).c("bronze") + sum(box(.035, .1, .06).at(0, .16, 0).rx(a) for a in range(-110, 60, 12)).at(0, .2, 0).c("red")
    if k == "helmet_centurion":
        return dome(.15, 16, 4, .16).at(0, .14, 0).c("silver") + cyl(.152, .05, 16).at(0, .1, 0).c("gold") + (extrude([(-.04, 0), (.04, 0), (.05, .14), (-.05, .14)], .015).ry(75).at(.145, -.02, .03)).mx().c("silver") + box(.26, .015, .1).rx(-20).at(0, .1, -.17).c("silver") + sum(box(.06, .1, .04).at(0, .15, 0).rz(a) for a in range(-75, 80, 10)).at(0, .15, 0).c("red")
    if k == "sword_gladius":
        return extrude([(-.03, .12), (.03, .12), (.024, .35), (.032, .52), (0, .64), (-.032, .52), (-.024, .35)], .012, .004).c("silver") + box(.1, .025, .05, .008).at(0, .1, 0).c("wood") + cyl(.014, .1, 8).c("bone") + ico(.028, 1).at(0, -.02, 0).c("wood")
    if k == "standard_eagle":
        return cyl(.025, 2.2, 7).c("wood") + (extrude([(0, 0), (.08, .02), (.3, .22), (.26, .06), (.1, -.08)], .02).at(0, 2.3, 0)).mx().c("gold") + ico(.06, 1).sc(1, 1.4, 1).at(0, 2.3, 0).c("gold") + ico(.035, 1).at(0, 2.42, .02).c("gold") + cone(.015, .04, 4).rx(90).at(0, 2.42, .05).c("gold") + box(.4, .55, .02).at(0, 1.45, .03).c("red") + box(.46, .04, .05).at(0, 1.98, .02).c("gold") + text("SPQR", .11, .01).at(0, 1.68, .04).c("gold") + torus(.1, .02, 14, 4).rx(90).at(0, 2.12, .03).c("gold")
    if k == "trojan_horse":
        leg = lambda x, z: box(.45, 2.0, .45, .03).at(x, .8, z)
        return box(2.6, .3, 4.4).at(0, .5, 0).c("wood_dark") + (cyl(.5, .2, 14).rz(-90).at(1.3, .5, 1.5) + cyl(.5, .2, 14).rz(-90).at(1.3, .5, -1.5)).mx().c("wood") + (leg(.55, 1.2) + leg(.55, -1.2)).mx().c("wood") + tube([(0, 3.4, -1.7), (0, 3.4, 0), (0, 3.4, 1.7)], [1.0, 1.15, 1.0], 10).c("plank") + sum(torus(1.14, .06, 10, 4).rx(90).at(0, 3.4, z) for z in (-.9, 0, .9)).c("wood_dark") + tube([(0, 3.8, 1.3), (0, 5.0, 1.9), (0, 5.6, 2.2)], [.75, .55, .45], 8).c("plank") + box(.6, .7, 1.4, .08).rx(18).at(0, 5.1, 2.7).c("plank") + (box(.15, .4, .12).at(.2, 5.95, 2.05) + ico(.09, 0).at(.31, 5.6, 2.7).c("black")).mx().cif("wood", lambda x, y, z: y > 5.9) + sum(box(.12, .5, .4).at(0, 4.2 + i * .35, .85 + i * .24) for i in range(5)).c("wood_dark") + tube([(0, 3.6, -1.7), (0, 3.4, -2.3), (0, 2.0, -2.4)], [.2, .25, .08], 6).c("wood_dark") + box(.9, .04, .9).at(0, 2.23, 0).c("wood_dark")
    if k == "sundial":
        return cyl(.35, .1, 14).c("stone_light") + lathe([(.2, .1), (.12, .3), (.12, .7), (.25, .85), (0, .85)], 12).c("marble") + cyl(.38, .06, 20).at(0, .85, 0).c("marble") + extrude([(0, 0), (.3, 0), (0, .22)], .015).ry(90).at(0, .91, .12).c("bronze") + (box(.015, .01, .06).at(0, .91, .33)).rad(12).c("charcoal")
    if k == "bench_marble":
        return box(1.6, .12, .5, .02).at(0, .4, 0).c("marble") + (extrude([(-.2, 0), (.2, 0), (.12, .1), (.12, .3), (.2, .4), (-.2, .4), (-.12, .3), (-.12, .1)], .14).ry(90).at(.6, 0, 0)).mx().c("stone_light")
    return (cyl(.05, 2.2, 6).at(1.2, 0, .8) + cyl(.05, 1.9, 6).at(1.2, 0, -.6)).mx().c("wood") + sum(box(.44, .03, 1.8).rx(8).at(-1.1 + i * .44, 2.1, .1).c("blue" if i % 2 else "cream") for i in range(6)) + box(2.4, .1, .8).at(0, .8, .5).c("wood") + (box(.1, .8, .1).at(1.0, 0, .5)).mx().c("wood_dark") + sum(greek("amphora").sc(.6).at(x, .9, .4) for x in (-.9, -.6)) + sum(ico(.06, 1).at(-.1 + (i % 4) * .13, .95 + .08 * (i // 8), .35 + (i // 4 % 2) * .13) for i in range(12)).c("olive") + sum(ico(.08, 1).at(.6 + (i % 3) * .16, .97, .35 + (i // 3) * .17) for i in range(6)).c("orange") + greek("amphora_tall").at(-1.5, 0, .2)


@model("ancient egypt egyptian desert pyramid", v={n: dict(k=n) for n in ("pyramid", "pyramid_step", "pyramid_small", "sphinx", "temple", "pylon", "obelisk", "column", "column_painted", "statue_pharaoh", "statue_anubis", "statue_cat", "sarcophagus", "sarcophagus_open", "mummy_wrap", "canopic_jars", "ankh", "scarab", "eye_horus", "crook_flail", "mask_pharaoh", "urn", "torch_wall", "wall_hieroglyph", "door_tomb", "boat_sun", "throne", "altar", "palm_date", "chest_gold")}, limit=8000)
def egypt(k):
    pyr = lambda r, h, c="sand": loft([[(x * w, y, z * w) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((0, r), (h, .01))]).c(c)
    g = rng(4)
    glyph = lambda i: ((box(.16, .04, .02) + box(.04, .16, .02).at(.05, .04, 0)), (torus(.05, .015, 8, 4).rx(90).at(0, .08, 0) + box(.03, .1, .02).at(0, -.05, 0)), (extrude([(-.08, 0), (.08, 0), (0, .14)], .02)), (box(.03, .16, .02) + box(.1, .03, .02).at(.03, .13, 0)), (box(.18, .025, .02).rep(3, 0, .05, 0)), (ico(.05, 1).sc(1, 1, .3).at(0, .07, 0) + box(.05, .06, .02).at(0, -.02, 0)))[i % 6]
    GC = ("blue", "red_dark", "gold", "teal")
    if k in ("pyramid", "pyramid_small"):
        s = 1 if k == "pyramid" else .4
        m = Mesh()
        n = 14
        R, H = 10 * s, 12.5 * s
        for i in range(n):
            r = R * (1 - i / n)
            m += box(r * 2, H / n + .01, r * 2).at(0, i * H / n, 0).c("sand" if i % 2 else "sandstone")
        return m + pyr(R / n * 1.0, H / n * 1.2, "gold").at(0, H - H / n * .15, 0) + (box(1.6 * s, 2.0 * s, 1.2 * s).at(0, 0, R).c("sandstone") + box(.9 * s, 1.5 * s, .1).at(0, 0, R + .6 * s).c("black") + box(2 * s, .3 * s, 1.5 * s).at(0, 2 * s, R).c("sand"))
    if k == "pyramid_step":
        return sum(loft([[(x * w, y, z * w) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((0, 6 - i), (1.4, 5.7 - i))]).at(0, i * 1.4, 0).c("sandstone" if i % 2 else "sand") for i in range(5)) + box(1.4, 1.9, .3).at(0, 0, 6).c("black")
    if k == "sphinx":
        return sect([(-3.4, .3, 1.8, 2.2, 1.6), (-2.6, .3, 2.4, 2.4, 1.8), (1.0, .3, 2.3, 2.2, 1.6), (2.0, .3, 3.0, 1.7, 1.2)], .3).c("sand") + box(3, .35, 9).c("sandstone") + (box(.65, .7, 3.2, .1).at(.75, .3, 2.6) + box(.7, .8, 2.0, .15).at(1.1, .3, -2.4)).mx().c("sand") + tube([(0, 2.6, 1.6), (0, 3.2, 1.7)], .55, 9).c("sand") + box(1.0, 1.2, 1.0, .15).at(0, 3.0, 1.8).c("sand") + loft([[(x * w, y, z * .5 + 1.55) for x, z in ((-1, -1), (-1, .75), (1, .75), (1, -1))] for y, w in ((2.5, 1.0), (3.5, .95), (4.3, .6), (4.45, .4))]).c("sandstone").cif("blue", lambda x, y, z: int(y * 6) % 2 == 0) + (ico(.1, 1).sc(1.3, .7, .5).at(.24, 3.72, 2.3)).mx().c("charcoal") + box(.16, .3, .14, .04).at(0, 3.45, 2.3).c("sand") + box(.36, .06, .05).at(0, 3.3, 2.29).c("clay") + box(.16, .55, .16, .03).at(0, 2.6, 2.28).c("sandstone")
    if k == "temple":
        P = lambda s: egypt("pylon").at(s * 3.1, 0, 3)
        return P(1) + P(-1) + box(2.4, .8, 1.2).at(0, 3.4, 3).c("sandstone") + box(9, 3.4, 6).at(0, 0, -.6).c("sand") + box(9.3, .4, 6.3).at(0, 3.4, -.6).c("sandstone") + box(1.8, 3.0, .1).at(0, 0, 2.42).c("black") + (egypt("obelisk").sc(.7).at(2.0, 0, 5.2)).mx() + torus(.3, .08, 14, 5).rx(90).at(0, 3.8, 3.65).c("gold") + (extrude([(.2, 0), (1.0, .12), (1.1, -.05), (.25, -.14)], .06).at(0, 3.8, 3.62)).mx().c("blue") + ico(.22, 1).sc(1, 1, .3).at(0, 3.8, 3.65).c("red")
    if k == "pylon":
        return loft([[(x * w, y, z * d) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w, d in ((0, 1.9, .95), (5.4, 1.6, .7))]).c("sand") + box(3.5, .35, 1.7, .05).at(0, 5.4, 0).c("sandstone") + box(3.8, .18, 1.9).at(0, 5.75, 0).c("sand") + sum(glyph(i + j * 2).sc(2.2).rx(-2.65).at(-1.0 + i * .68, 1.6 + j * 1.0, .955 - (1.6 + j) * .0463).c(GC[(i + j) % 4]) for i in range(4) for j in range(4)) + cyl(.06, 3.6, 6).at(1.2, 3.4, .95).c("wood") + extrude([(0, 0), (.9, .2), (0, .45)], .03).at(1.22, 6.4, .95).c("red")
    if k == "obelisk":
        return box(1.5, .4, 1.5).c("sandstone") + loft([[(x * w, y, z * w) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((.4, .45), (5.4, .3), (6.0, .01))]).c("sand").cif("gold", lambda x, y, z: y > 5.4) + (sum(glyph(i).sc(1.4).at(0, .9 + i * .42, .445 - i * .0126) for i in range(10))).rad(4).c("clay")
    if k in ("column", "column_painted"):
        p = k.endswith("painted")
        return cyl(.62, .2, 14).c("sandstone") + lathe([(.42, .2), (.48, .5), (.42, 3.4), (.42, 3.45), (.75, 4.3), (0, 4.3)], 14).c("sand").cif("teal" if p else "sandstone", lambda x, y, z: y > 3.45) + box(.9, .3, .9).at(0, 4.3, 0).c("sandstone") + sum(torus(.44, .035, 14, 4).at(0, y, 0).c(c if p else "sandstone") for y, c in ((3.1, "red"), (3.22, "gold"), (3.34, "blue"), (.6, "gold"))) + (extrude([(-.12, 0), (.12, 0), (0, .7)], .03).rx(17).at(0, 3.5, .5)).rad(8).c("gold" if p else "sandstone") + (sum(glyph(i).sc(1.2).at(0, 1.0 + i * .42, .46) for i in range(5))).rad(4).c("blue" if p else "clay")
    if k in ("statue_pharaoh", "statue_anubis"):
        c = "sandstone" if k == "statue_pharaoh" else "obsidian"
        t = "blue" if k == "statue_pharaoh" else "gold"
        m = box(1.3, .3, 1.6).c("sand") + box(.95, .9, .8).at(0, .3, -.25).c("sand") + box(.95, 1.9, .18).at(0, .3, -.6).c("sand") + (box(.3, .9, .3, .03).at(.2, .3, .4) + box(.3, .25, .95, .03).at(.2, 1.1, .1)).mx().c(c) + (box(.26, .12, .4, .02).at(.2, .3, .5)).mx().c(c) + box(.62, .85, .36, .05).at(0, 1.3, -.28).c(c) + (box(.16, .65, .18, .03).at(.4, 1.42, -.26) + box(.16, .14, .6, .03).at(.36, 1.34, 0)).mx().c(c) + pipe(.3, .2, .1, 14).at(0, 2.05, -.28).c("gold") + box(.66, .1, .7).at(0, 1.28, .05).c(t)
        if k == "statue_pharaoh":
            return m + ico(.2, 2).sc(.9, 1.15, 1).at(0, 2.35, -.24).c(c) + loft([[(x * w, y, z * .2 - .3) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((1.95, .34), (2.35, .34), (2.62, .2))]).c("blue").cif("gold", lambda x, y, z: int(y * 16) % 2 == 0) + box(.05, .2, .05).at(0, 2.05, -.05).c("gold") + (ico(.03, 0).at(.075, 2.38, -.06)).mx().c("black") + ico(.05, 0).at(0, 2.6, -.1).c("gold")
        return m + ico(.17, 1).at(0, 2.32, -.26).c(c) + tube([(0, 2.34, -.2), (0, 2.28, .02), (0, 2.25, .16)], [.13, .08, .05], 7).c(c) + (cone(.07, .42, 4).rz(-8).at(.1, 2.42, -.28)).mx().c(c) + (ico(.025, 0).at(.09, 2.38, -.12)).mx().c("gold") + box(.36, .5, .12).at(0, 1.95, -.4).c("gold")
    if k == "statue_cat":
        return box(.4, .12, .55, .01).c("gold") + (lathe([(.16, 0), (.17, .15), (.11, .42), (.07, .5), (0, .5)], 11).sc(1, 1, 1.2) + ico(.095, 1).at(0, .57, .04) + box(.07, .05, .06, .015).at(0, .52, .13) + (cone(.04, .12, 4).at(.05, .63, .02) + tube([(.05, .35, .1), (.055, .15, .16), (.055, 0, .17)], [.04, .03, .035], 6)).mx() + tube([(0, .03, -.18), (.15, .03, -.1), (.17, .03, .08)], .025, 5)).at(0, .12, 0).c("obsidian") + torus(.085, .018, 12, 4).at(0, .6, .01).c("gold") + (ico(.015, 0).at(.04, .72, .13)).mx().c("glow_green") + torus(.02, .005, 8, 3).rx(90).at(.09, .82, .02).c("gold")
    def coffin(h, y=0):
        P = [(-.32, -1.0), (-.42, -.3), (-.45, .3), (-.3, .62), (-.27, 1.0), (.27, 1.0), (.3, .62), (.45, .3), (.42, -.3), (.32, -1.0)]
        return flip(slab(P, h)).at(0, y, 0)
    if k in ("sarcophagus", "sarcophagus_open"):
        base = coffin(.5).c("gold") + coffin(.08).sc(1.06, 1, 1.03).c("blue")
        lid = coffin(.18).c("gold") + ico(.22, 1).sc(1, .6, 1.1).at(0, .18, .78).c("gold") + loft([[(x * w, y, .78 + z * w * 1.1) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((.16, .27), (.28, .22))]).c("blue") + (ico(.03, 0).sc(1.4, .5, .8).at(.08, .33, .82)).mx().c("black") + (rod((.28, .2, .3), (-.12, .24, .05), .045, 5)).mx().c("gold") + sum(box(.6 - i * .04, .02, .06).at(0, .18, -.15 - i * .16).c(GC[i % 4]) for i in range(5)) + rod((.1, .26, .05), (.18, .26, .42), .02, 4).c("blue") + rod((-.1, .26, .05), (-.18, .26, .42), .02, 4).c("red")
        if k == "sarcophagus":
            return Obj(base).node("lid", lid.at(0, .5, 0), (0, .5, 0)).anim("open", {"lid": [(0, (0, 0, 0)), (1.2, (0, 18, 0), (.55, .05, 0))]})
        return coffin(.5).c("gold") + coffin(.02, .5).sc(.82, 1, .9).c("black") + lid.rz(-65).at(.62, .42, 0) + (sum(cyl(.03, .02, 8).at(math.sin(i * 2.4) * .2, .52, math.cos(i * 2.4) * .5) for i in range(10))).c("gold")
    if k == "mummy_wrap":
        m = tube([(0, .16, -.8), (0, .17, -.4), (0, .2, 0), (0, .22, .35), (0, .2, .5), (0, .18, .56)], [.13, .16, .2, .24, .18, .09], 11).c("cream") + ico(.15, 1).at(0, .2, .7).c("cream")
        return m + sum(torus(r, .012, 14, 4).rx(90 + a).at(0, y, z) for r, a, y, z in ((.15, 20, .165, -.6), (.17, -20, .18, -.35), (.2, 18, .195, -.05), (.235, -16, .215, .25), (.15, 15, .2, .7), (.145, -25, .2, .72))).c("wheat") + (ico(.02, 0).at(.05, .33, .76)).mx().c("glow_yellow")
    if k == "canopic_jars":
        jar = lathe([(.08, 0), (.13, .12), (.14, .25), (.09, .33), (0, .33)], 12).c("cream") + torus(.1, .012, 12, 4).at(0, .3, 0).c("gold") + box(.09, .12, .01).at(0, .1, .13).c("blue")
        h1 = ico(.08, 1).at(0, .4, 0).c("cream") + torus(.08, .02, 10, 4).at(0, .38, 0).c("blue")
        h2 = ico(.07, 1).at(0, .39, 0).c("obsidian") + tube([(0, .39, .03), (0, .37, .13)], [.05, .025], 6).c("obsidian") + (cone(.025, .12, 4).at(.035, .43, 0)).mx().c("obsidian")
        h3 = ico(.075, 1).at(0, .4, 0).c("wood") + cone(.025, .07, 5).rx(100).at(0, .4, .06).c("gold")
        h4 = ico(.075, 1).at(0, .4, 0).c("leather") + ico(.045, 1).at(0, .38, .06).c("wood_light") + (ico(.025, 0).at(.07, .42, 0)).mx().c("leather")
        return sum((jar + h).at(-.48 + i * .32, 0, 0) for i, h in enumerate((h1, h2, h3, h4)))
    if k == "ankh":
        return tube(curve([(0, .3, 0), (.09, .42, 0), (.08, .54, 0), (0, .6, 0), (-.08, .54, 0), (-.09, .42, 0)], 1, True), .026, 6, loop=True).c("gold") + box(.055, .32, .05, .01).c("gold") + box(.32, .055, .05, .01).at(0, .26, 0).c("gold") + ico(.025, 0).at(0, .285, .025).c("teal")
    if k == "scarab":
        return ico(.15, 2).sc(.8, .5, 1.05).at(0, .06, 0).c("teal") + (extrude([(0, 0), (.02, .22), (.0, .26)], .01)).rx(90).at(0, .1, -.14).c("gold") + ico(.08, 1).sc(1.1, .6, .7).at(0, .06, .15).c("blue") + (tube([(.09, .06, .08), (.18, .07, .12), (.22, 0, .2)], .012, 4) + tube([(.1, .06, 0), (.2, .07, 0), (.24, 0, .02)], .012, 4) + tube([(.09, .06, -.08), (.18, .07, -.13), (.21, 0, -.2)], .012, 4) + tube([(.04, .06, .19), (.07, .07, .26)], .012, 4)).mx().c("gold") + ico(.05, 1).at(0, .1, .27).c("gold")
    if k == "eye_horus":
        return (extrude([(-.3, 0), (-.15, .1), (.05, .13), (.3, 0), (.05, -.07), (-.15, -.07)][::-1], .03).c("gold") + extrude([(-.24, 0), (-.13, .07), (.04, .1), (.23, 0), (.04, -.045), (-.13, -.045)][::-1], .035).c("white") + cyl(.06, .045, 14).at(0, -.0225, 0).rx(90).at(0, .025, 0).c("teal") + cyl(.03, .055, 10).at(0, -.0275, 0).rx(90).at(0, .025, 0).c("black") + tube([(-.32, .1, 0), (-.12, .2, 0), (.1, .21, 0), (.32, .1, 0)], .02, 5).c("gold") + tube([(.02, -.06, 0), (.0, -.2, 0), (-.05, -.28, 0)], [.03, .02, .008], 5).c("gold") + tube(curve([(.06, -.06, 0), (.18, -.2, 0), (.32, -.22, 0), (.34, -.13, 0), (.27, -.12, 0)]), .015, 5).c("gold")).at(0, .3, 0)
    if k == "crook_flail":
        st = lambda P: tube(P, .018, 7).c("gold") + sum(torus(.0185, .007, 7, 4).at(0, y, 0) for y in np.linspace(.06, .5, 7)).c("blue")
        return st([(0, 0, 0), (0, .55, 0), (.03, .64, 0), (.1, .67, 0), (.16, .62, 0), (.15, .55, 0)]).rz(22).at(.1, 0, 0) + (st([(0, 0, 0), (0, .62, 0)]) + sum(tube([(0, .62, 0), (-.1 - i * .035, .6 - i * .02, 0), (-.14 - i * .05, .38, 0)], .01, 4).c("gold") + sum(ico(.018, 0).at(-.12 - i * .045 - j * .008, .52 - j * .055, 0) for j in range(3)).c("red") for i in range(3))).rz(-22).at(-.1, 0, .03)
    if k == "mask_pharaoh":
        return ico(.13, 2).sc(.88, 1.2, .95).at(0, .3, .02).c("gold") + loft([[(x * w, y, z * d - .03) for x, z in ((-1, -.8), (-1, .7), (-.6, 1), (.6, 1), (1, .7), (1, -.8))][::1] for y, w, d in ((.02, .2, .1), (.2, .22, .1), (.36, .18, .11), (.46, .1, .08))]).c("blue").cif("gold", lambda x, y, z: int(y * 40) % 2 == 0) + (ico(.022, 1).sc(1.5, .7, .6).at(.048, .32, .135)).mx().c("white") + (ico(.011, 0).at(.048, .32, .15)).mx().c("black") + (rod((.02, .355, .14), (.09, .35, .115), .006, 4)).mx().c("blue_dark") + cone(.016, .06, 4).at(0, .27, .145).c("gold") + box(.05, .012, .015).at(0, .235, .135).c("clay") + tube([(0, .19, .13), (0, .08, .14), (0, .03, .16)], [.016, .02, .025], 6).c("blue") + tube([(0, .43, .1), (0, .5, .13), (0, .52, .17)], [.02, .022, .01], 5).c("gold") + extrude([(-.2, .0), (.2, 0), (.17, .1), (-.17, .1)], .12).at(0, -.01, .0).c("gold")
    if k == "urn":
        return lathe([(.12, 0), (.24, .2), (.27, .42), (.16, .62), (.13, .7), (.18, .75), (0, .73)], 14).c("clay") + sum(torus(r, .014, 14, 4).at(0, y, 0).c(c) for r, y, c in ((.262, .34, "blue"), (.268, .42, "gold"), (.25, .5, "blue"))) + (glyph(0).at(0, .2, .235)).rad(5).c("cream")
    if k == "torch_wall":
        return box(.2, .4, .06).at(0, 0, -.03).c("sandstone") + tube([(0, .12, 0), (0, .1, .16), (0, .25, .2)], .025, 5).c("gold") + cone(.1, .25, 8).rx(180).at(0, .48, .2).c("gold") + cone(.08, .3, 7).at(0, .47, .2).c("glow_orange") + cone(.045, .2, 6).at(.01, .48, .23).c("glow_yellow")
    if k == "wall_hieroglyph":
        return box(4, 3, .4).c("sand") + (box(4, .25, .48) + box(4, .2, .5).at(0, 2.8, 0)).c("sandstone") + sum(glyph(i * 3 + j).sc(1.8).at(-1.7 + i * .38, .7 + j * .55, .2).c(GC[(i * 2 + j) % 4]) for i in range(10) for j in range(4))
    if k == "door_tomb":
        return Obj((box(.7, 3.2, .8).at(1.2, 0, 0)).mx().c("sandstone") + box(3.4, .7, .9).at(0, 3.0, 0).c("sandstone") + box(3.8, .2, 1.1).at(0, 3.7, 0).c("sand") + cyl(.25, .06, 16).rx(90).at(0, 3.35, .45).c("gold") + (extrude([(.2, 0), (.95, .1), (1.0, -.05), (.25, -.12)], .05).at(0, 3.35, .46)).mx().c("blue") + (sum(glyph(i).sc(1.3).at(1.2, .5 + i * .42, .4) for i in range(6))).mx().c("clay")).node("slab", box(1.7, 3.0, .3).c("sand") + sum(glyph(i + j).sc(1.4).at(-.45 + i * .45, .6 + j * .5, .15) for i in range(3) for j in range(4)).c("red_dark") + torus(.3, .05, 14, 4).rx(90).at(0, 2.6, .15).c("gold"), (0, 0, 0)).anim("open", {"slab": [(0, (0, 0, 0), (0, 0, 0)), (2.5, (0, 0, 0), (0, 2.7, 0))]})
    if k == "boat_sun":
        P = [(-3.2, 1.9), (-2.6, .9), (-1.6, .3), (0, .1), (1.6, .3), (2.6, .9), (3.2, 1.9)]
        return flip(loft([[(-w, y + .5, z), (-w * .7, y, z), (w * .7, y, z), (w, y + .5, z)] for (z, y), w in zip(P, (.08, .35, .65, .75, .65, .35, .08))])).c("gold") + tube([(0, 2.2, 3.2), (0, 2.8, 3.1), (0, 2.9, 2.8)], [.1, .12, .03], 6).c("blue") + tube([(0, 2.2, -3.2), (0, 2.8, -3.1), (0, 2.9, -2.8)], [.1, .12, .03], 6).c("blue") + box(.9, .9, 1.4).at(0, .5, -.3).c("cream") + box(1.1, .1, 1.6).at(0, 1.4, -.3).c("red") + ico(.3, 2).at(0, 1.85, -.3).c("glow_orange") + (rod((.7, .7, 1.2), (1.6, 0, .8), .03, 4) + rod((.7, .7, -1.5), (1.6, 0, -1.9), .03, 4)).mx().c("wood")
    if k == "throne":
        return box(.8, .5, .75, .02).c("gold") + box(.8, 1.4, .12, .02).at(0, 0, -.38).c("gold") + box(.62, .06, .6).at(0, .5, .03).c("red") + box(.6, .7, .03).at(0, .6, -.31).c("blue") + (box(.1, .1, .75, .02).at(.38, .75, 0) + box(.1, .3, .1).at(.38, .5, .3) + ico(.09, 1).at(.38, .86, .36)).mx().c("gold") + cyl(.16, .05, 14).rx(90).at(0, 1.15, -.31).c("glow_orange") + (extrude([(.12, 0), (.5, .15), (.55, .02), (.16, -.1)], .04).at(0, 1.35, -.36)).mx().c("teal") + box(1.0, .12, 1.3).at(0, -.12, .15).c("sandstone")
    if k == "altar":
        return box(1.8, .2, 1.1).c("sandstone") + loft([[(x * w, y, z * w * .55) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((.2, .75), (.95, .65))]).c("sand") + box(1.6, .15, .9).at(0, .95, 0).c("sandstone") + sum(glyph(i).sc(1.5).at(-.48 + i * .24, .45, .385) for i in range(5)).c("blue") + (cone(.08, .1, 8).rx(180).at(.55, 1.22, 0).c("gold") + cone(.05, .18, 6).at(.55, 1.2, 0).c("glow_orange")).mx() + egypt("ankh").sc(.8).at(0, 1.1, 0)
    if k == "palm_date":
        tr = curve([(0, 0, 0), (.1, 1.2, 0), (.3, 2.6, 0), (.35, 3.8, 0)])
        return tube(tr, [.24 - .1 * i / (len(tr) - 1) for i in range(len(tr))], 8).c("bark") + sum(torus(.23 - i * .011, .03, 8, 4).at(.04 + .031 * i, .3 + i * .38, 0) for i in range(9)).c("wood_dark") + sum(tube([(0, 0, 0), (.7, .35, 0), (1.4, .1, 0), (1.9, -.6, 0)], [.05, .22, .2, .01], 4).sc(1, .35, 1).ry(a).at(.35, 3.8, 0) for a in range(0, 360, 40)).c("leaf") + sum(ico(.11, 1).at(.35 + math.sin(a) * .25, 3.6 - .1 * (i % 2), math.cos(a) * .25) for i, a in enumerate(np.linspace(0, math.tau, 9)[:-1])).c("orange")
    return Obj(box(1.0, .5, .6, .02).c("gold") + (box(.08, .52, .62).at(.42, 0, 0)).mx().c("blue") + sum(glyph(i).sc(1.2).at(-.27 + i * .18, .18, .3) for i in range(4)).c("red_dark") + sum(ico(.06, 0).at(-.35 + (i % 6) * .14, .5, -.15 + (i // 6) * .15) for i in range(18)).c("yellow")).node("lid", tube([(-.5, 0, 0), (.5, 0, 0)], .3, 12).map(lambda x, y, z: (x, max(0, y) * .7, z)).at(0, .5, 0).c("gold") + (tube([(-.04, 0, 0), (.04, 0, 0)], .31, 12).map(lambda x, y, z: (x, max(0, y) * .7, z)).at(.42, .5, 0)).mx().c("blue") + ico(.07, 0).at(0, .55, .3).c("teal"), (0, .5, -.3)).anim("open", {"lid": [(0, (0, 0, 0)), (.6, (-100, 0, 0))]})


@model("japanese chinese asian oriental", v={n: dict(k=n) for n in ("torii", "torii_small", "pagoda", "temple", "house", "dojo", "gate", "wall", "bridge_red", "lantern_stone", "lantern_paper", "lantern_row", "bell_temple", "gong", "statue_buddha", "statue_foo_dog", "shrine_small", "bonsai", "cherry_tree", "zen_garden", "koi_pond", "bamboo_fountain", "tea_set", "low_table", "tatami", "shoji", "screen_folding", "futon", "umbrella", "fan_hand", "kabuto", "armor_stand", "mask_oni", "mask_kitsune", "katana_stand", "shuriken", "kunai", "nunchaku", "sai", "banner_nobori", "maneki_neko", "daruma", "kite_dragon", "sushi_bar", "scroll_wall", "drum_taiko", "terracotta_soldier", "great_wall", "junk_ship")}, limit=9000)
def asian(k):
    def proof(w, d, h, y, c="slate", over=.6, n=6):
        """Curved-eave hip roof."""
        rings = []
        for t in np.linspace(0, 1, n):
            s = (1 - t) ** 1.7
            hw, hd = w / 2 * (.18 + .82 * s) + over * s, d / 2 * (.18 + .82 * s) + over * s
            up = .22 * h * (1 - t) ** 6
            rings.append([(-hw, y + h * t + up, -hd), (-hw * .5, y + h * t, -hd), (hw * .5, y + h * t, -hd), (hw, y + h * t + up, -hd), (hw, y + h * t, 0), (hw, y + h * t + up, hd), (hw * .5, y + h * t, hd), (-hw * .5, y + h * t, hd), (-hw, y + h * t + up, hd), (-hw, y + h * t, 0)])
        return flip(loft(rings)).c(c)
    def tori(s=1):
        return ((cyl(.2, 4.0, 10, .17).rz(2.5).at(1.75, 0, 0) + cyl(.3, .3, 10).at(1.75, 0, 0).c("charcoal")).cif("red", lambda x, y, z: y > .31)).mx() + box(4.8, .25, .3).at(0, 3.1, 0).c("red") + box(.3, .6, .25).at(0, 3.35, 0).c("red") + tube([(-2.7, 4.35, 0), (-1.4, 4.12, 0), (0, 4.05, 0), (1.4, 4.12, 0), (2.7, 4.35, 0)], .2, 4).c("red") + tube([(-2.9, 4.62, 0), (-1.4, 4.36, 0), (0, 4.28, 0), (1.4, 4.36, 0), (2.9, 4.62, 0)], .17, 4).c("charcoal")
    if k == "torii":
        return tori()
    if k == "torii_small":
        return tori().sc(.4)
    if k == "pagoda":
        m = box(6.4, .5, 6.4).c("stone") + box(1.6, .5, .8).at(0, 0, 3.5).c("stone_light")
        y = .5
        for i in range(5):
            w = 4.4 - i * .55
            m += box(w, 1.5, w).at(0, y, 0).c("cream") + (box(.16, 1.5, .16).at(w / 2, y, w / 2)).mx().mz().c("red") + (box(w, .14, .1).at(0, y + .1, w / 2 + .02) + box(w, .14, .1).at(0, y + 1.3, w / 2 + .02) + box(.1, 1.5, .1).cen(2, w * .36).at(0, y, w / 2 + .02)).rad(4).c("red") + proof(w, w, .9, y + 1.45, "slate", .75)
            y += 2.05
        return m + cyl(.06, 1.8, 6).at(0, y - .5, 0).c("gold") + sum(torus(.2 - i * .02, .03, 10, 4).at(0, y - .1 + i * .2, 0) for i in range(6)).c("gold") + box(1.0, 1.2, .1).at(0, .5, 2.22).c("wood_dark")
    if k in ("temple", "house", "dojo", "shrine_small"):
        W, D, H, c, wc = {"temple": (8, 6, 2.8, "slate", "red"), "house": (5, 4, 2.3, "charcoal", "wood_dark"), "dojo": (7, 5, 2.6, "teal", "wood"), "shrine_small": (1.2, 1.0, 1.0, "wood_dark", "red")}[k]
        s = min(1, W / 5)
        b = .5 * s + .1
        nx = max(2, int(W / 1.6))
        m = box(W + 1.2 * s, b, D + 1.2 * s).c("stone" if k in ("temple", "shrine_small") else "wood") + box(W * .86, H, D * .8).at(0, b, -.1 * s).c("cream") + sum(cyl(.13 * s, H, 8).at(x, b, z) for x in np.linspace(-W / 2, W / 2, nx + 1) for z in (D / 2, -D / 2)).c(wc) + (box(W + .2 * s, .2 * s, .16 * s).at(0, b + H - .3 * s, D / 2)).mz().c(wc) + proof(W, D, H * .75, b + H - .05, c, 1.0 * s) + box(W * .24, .14 * s, .3 * s).at(0, b + H * 1.72, 0).c("gold" if k != "house" else "charcoal")
        for i in range(nx):
            x = (i - (nx - 1) / 2) * W * .82 / nx
            m += box(W * .82 / nx * .9, H * .82, .05 * s).at(x, b, D * .4 - .1 * s).c("wood_dark" if i == nx // 2 and k != "house" else "white") + (box(W * .82 / nx * .9, .04 * s, .07 * s).rep(4, 0, H * .2, 0).at(x, b + H * .1, D * .4 - .1 * s) + box(.04 * s, H * .82, .07 * s).at(x, b, D * .4 - .1 * s)).c(wc)
        return m + sum(box(W * .3, b * (3 - i) / 4, .3 * s).at(0, 0, D / 2 + .75 * s + i * .3 * s) for i in range(3)).c("stone_light" if k != "house" else "wood_light")
    if k == "gate":
        return (box(.5, 3.4, .5).at(1.8, 0, 0) + box(.3, 3.0, .3).at(1.8, 0, -1.0)).mx().c("red") + box(4.8, .35, .45).at(0, 3.1, 0).c("red") + proof(4.4, 1.6, 1.1, 3.4, "slate", .5) + (box(1.5, 2.8, .12).at(.78, .1, 0).c("wood_dark") + sum(ico(.05, 0).at(.25 + i * .35, .6 + j * .6, .07) for i in range(4) for j in range(4)).c("gold")).mx() + (torus(.1, .02, 10, 4).rx(90).at(.2, 1.4, .1)).mx().c("gold") + (box(2, 2.0, .35).at(3.05, 0, 0).c("cream") + roof(2, .3, .5, .1, .12).at(3.05, 2.0, 0).c("slate")).mx()
    if k == "wall":
        return box(4, .5, .5).c("stone") + box(4, 1.5, .35).at(0, .5, 0).c("cream") + (box(.12, 1.5, .4).cen(3, 1.94)).at(0, .5, 0).c("wood_dark") + box(4, .1, .4).at(0, 1.2, 0).c("wood_dark") + (extrude([(-.42, 0), (.42, 0), (.06, .32), (-.06, .32)], 4).ry(90).at(0, 2.0, 0)).c("slate") + box(4, .1, .16).at(0, 2.3, 0).c("charcoal")
    if k == "bridge_red":
        P = [(0, 1.1 * (1 - (z / 3) ** 2), z) for z in np.linspace(-3, 3, 13)]
        return sweep(P, [(-.9, 0), (.9, 0), (.9, .12), (-.9, .12)]).c("wood") + (sweep(P, [(.8, .75), (.92, .75), (.92, .87), (.8, .87)]) + sweep(P, [(.83, .4), (.89, .4), (.89, .46), (.83, .46)]) + sum(box(.12, 1.0, .12).at(.86, y, z) for _, y, z in P[::2]) + sum(ico(.09, 1).at(.86, y + 1.05, z) for _, y, z in P[::4])).mx().c("red") + (sum(ico(.1, 1).at(.86, y + 1.05, z) for _, y, z in P[::4])).mx().c("gold")
    if k == "lantern_stone":
        return cyl(.4, .15, 6).c("stone") + cyl(.14, .8, 8).at(0, .15, 0).c("stone_light") + cyl(.35, .14, 6, .4).at(0, .95, 0).c("stone") + box(.38, .35, .38).at(0, 1.09, 0).c("stone_light") + (box(.2, .22, .02).at(0, 1.15, .19)).rad(4).c("glow_yellow") + lathe([(.6, 1.48), (.62, 1.44), (.3, 1.6), (.1, 1.75), (0, 1.75)][1:], 6).c("stone_dark") + ico(.1, 1).sc(1, 1.4, 1).at(0, 1.82, 0).c("stone")
    pl = lambda c="red": ico(.2, 2).sc(1, 1.2, 1).at(0, -.35, 0).c(c) + sum(torus(.2 * math.sqrt(max(0, 1 - (y / .24) ** 2)) + .003, .005, 14, 3).at(0, -.35 + y, 0) for y in (-.14, -.07, 0, .07, .14)).c("maroon") + cyl(.09, .05, 10).at(0, -.14, 0).c("black") + cyl(.09, .05, 10).at(0, -.6, 0).c("black") + rod((0, -.1, 0), (0, 0, 0), .006, 3).c("black") + (extrude([(-.02, 0), (.02, 0), (.0, -.12)][::-1], .01)).at(0, -.6, 0).c("gold")
    if k == "lantern_paper":
        return Obj(None).node("lantern", pl().at(0, .75, 0), (0, .75, 0)).anim("sway", {"lantern": [(0, (4, 0, 5)), (1.1, (-4, 0, -5)), (2.2, (4, 0, 5))]})
    if k == "lantern_row":
        P = [(x, 2.6 - .3 * (1 - (x / 2) ** 2), 0) for x in np.linspace(-2, 2, 11)]
        return (cyl(.05, 2.8, 6).at(2, 0, 0)).mx().c("wood_dark") + tube(P, .01, 3).c("black") + sum(pl("red" if i % 2 else "white").at(*P[1 + i * 2]) for i in range(5))
    bell_ = lathe([(.42, 0), (.44, .06), (.38, .2), (.33, .8), (.2, 1.0), (0, 1.05)], 16).c("bronze") + sum(torus(r, .02, 16, 4).at(0, y, 0) for r, y in ((.39, .2), (.365, .4), (.345, .7))).c("copper") + torus(.08, .025, 10, 4).rx(90).at(0, 1.1, 0).c("bronze")
    if k == "bell_temple":
        return (box(.22, 2.6, .22).at(1.1, 0, .9)).mx().mz().c("wood_dark") + (box(2.6, .2, .2).at(0, 2.4, .9)).mz().c("wood_dark") + box(.2, .2, 2).at(0, 2.4, 0).c("wood_dark") + proof(2.6, 2.2, 1.0, 2.6, "slate", .45) + bell_.at(0, 1.25, 0) + rod((0, 1.6, .7), (0, 1.6, 1.9), .08, 8).c("wood_light") + (rod((0, 1.65, 1.0), (0, 2.5, 1.0), .01, 3) + rod((0, 1.65, 1.6), (0, 2.5, 1.0), .01, 3)).c("wheat") + box(3, .15, 2.6).c("stone")
    if k == "gong":
        return (cyl(.06, 1.8, 7).at(.75, 0, 0) + box(.12, .1, .7).at(.75, 0, 0)).mx().c("red") + tube([(-1.0, 1.95, 0), (-.5, 1.82, 0), (.5, 1.82, 0), (1.0, 1.95, 0)], .06, 6).c("red") + cyl(.5, .06, 22).rx(90).at(0, 1.1, -.03).c("brass") + torus(.5, .04, 22, 5).rx(90).at(0, 1.1, 0).c("bronze") + dome(.14, 12, 2, .06).rx(90).at(0, 1.1, .03).c("gold") + (rod((.3, 1.5, 0), (.35, 1.8, 0), .012, 3)).mx().c("wheat") + (rod((.95, .3, .1), (.95, .9, .1), .02, 5).c("wood") + ico(.08, 1).at(.95, .95, .1).c("red"))
    if k == "statue_buddha":
        c = "gold"
        return cyl(1.1, .2, 16).c("stone") + (ico(.3, 1).sc(.8, .5, .6).at(0, .35, .85)).rad(10).c("rose") + cyl(.95, .3, 16).at(0, .2, 0).c("rose") + (tube([(.25, .7, .1), (.8, .62, .3), (.2, .6, .75)], [.24, .22, .13], 8) + lathe([(.5, .5), (.42, .9), (.5, 1.5), (.35, 1.75), (.13, 1.85), (0, 1.85)], 14).sc(1, 1, .75) + tube([(.46, 1.6, 0), (.66, 1.15, .1), (.15, .88, .5)], [.16, .13, .09], 7)).c(c).mx() + ico(.27, 2).sc(.9, 1.1, .95).at(0, 2.1, .02).c(c) + dome(.28, 12, 3, .22).at(0, 2.2, -.03).c("blue_dark") + ico(.1, 1).at(0, 2.45, -.03).c("blue_dark") + (ico(.05, 1).sc(.7, 2, .6).at(.25, 2.02, 0)).mx().c(c) + ico(.025, 0).at(0, 2.22, .26).c("red") + (box(.09, .015, .02).at(.1, 2.1, .25)).mx().c("wood_dark") + torus(.75, .05, 26, 5).rx(90).at(0, 2.1, -.3).c("gold")
    if k == "statue_foo_dog":
        c = "stone_light"
        return box(.8, .5, 1.1, .02).c("stone") + (tube([(0, .75, -.25), (0, 1.0, .05), (0, 1.2, .2)], [.24, .24, .2], 9) + box(.4, .36, .4, .08).at(0, 1.2, .3) + box(.32, .14, .2, .04).at(0, 1.22, .52) + box(.28, .07, .16, .02).at(0, 1.12, .5) + sum(ico(.085, 1).at(math.sin(a) * .26, 1.38 + math.cos(a) * .24, .18) for a in np.linspace(-2.4, 2.4, 10)) + (tube([(.17, .95, .2), (.19, .7, .32), (.19, .5, .34)], [.1, .08, .09], 6) + ico(.17, 1).at(.2, .68, -.25) + box(.15, .1, .3, .03).at(.22, .5, -.05)).mx() + tube([(0, .85, -.45), (0, 1.15, -.55), (0, 1.35, -.42)], [.08, .13, .04], 6)).c(c) + (ico(.04, 0).at(.1, 1.42, .5)).mx().c("charcoal") + ico(.15, 1).at(.19, .62, .5).c("gold")
    if k == "bonsai":
        return box(.5, .12, .34, .03).c("blue_dark") + box(.44, .02, .28).at(0, .115, 0).c("dirt") + tube(curve([(0, .12, 0), (.08, .24, 0), (-.04, .36, .02), (.05, .5, 0)]), [.05 - .004 * i for i in range(13)], 6).c("bark") + tube([(-.02, .33, 0), (-.16, .4, .03)], [.025, .01], 5).c("bark") + tube([(.05, .27, 0), (.2, .32, -.03)], [.025, .01], 5).c("bark") + sum(ico(r, 1).sc(1.3, .55, 1).at(x, y, z) for r, x, y, z in ((.15, .05, .56, 0), (.11, -.18, .44, .03), (.1, .22, .36, -.03))).c("leaf_dark") + ico(.05, 1).sc(1.4, .5, 1).at(-.15, .13, .06).c("moss")
    if k == "cherry_tree":
        g = rng(3)
        tr = curve([(0, 0, 0), (.15, .8, 0), (-.05, 1.6, .05), (.1, 2.3, 0)])
        return tube(tr, [.24 - .13 * i / (len(tr) - 1) for i in range(len(tr))], 8).c("bark") + sum(tube([(0, y, 0), (math.sin(a) * .7, y + .5, math.cos(a) * .7), (math.sin(a) * 1.3, y + .75, math.cos(a) * 1.3)], [.1, .06, .02], 5) for a, y in ((.5, 1.4), (2.4, 1.7), (4.2, 1.3), (5.5, 1.9))).c("bark") + sum(ico(float(r), 1).sc(1, .75, 1).at(math.sin(a) * q, float(y), math.cos(a) * q).c(c) for r, a, q, y, c in zip(g.uniform(.5, .8, 11), np.linspace(0, 11, 11), (.1, .9, 1.2, 1.1, 1.3, .9, 1.2, .6, .5, 1.0, .3), g.uniform(2.2, 3.1, 11), ("pink", "rose", "frosting") * 4)) + sum(box(.05, .004, .04).ry(float(a)).at(float(x), .003, float(z)) for a, x, z in zip(g.uniform(0, 180, 26), g.uniform(-1.6, 1.6, 26), g.uniform(-1.6, 1.6, 26))).c("pink")
    if k == "zen_garden":
        return box(3, .15, 2).c("wood_dark") + box(2.8, .03, 1.8).at(0, .14, 0).c("cream") + sum(torus(r, .02, 26, 3).at(-.6, .165, .1) for r in (.5, .62, .74)).c("white") + sum(box(2.78, .02, .03).at(0, .16, z) for z in (-.85, -.75, .85)).c("white") + sum(box(1.2, .02, .03).at(.75, .16, z) for z in np.arange(-.6, .8, .12)).c("white") + rock(.32, 2).sc(1, 1.2, 1).at(-.65, .15, .1).c("stone_dark") + rock(.2, 3).at(-.35, .15, .3).c("stone") + rock(.18, 5).at(1.0, .15, -.4).c("stone") + asian("bonsai").at(1.0, .15, .5) + (rod((.1, .2, -.5), (.9, .24, -.75), .012, 4).c("wood_light") + box(.03, .04, .2).at(.1, .17, -.5).c("wood_light"))
    if k == "koi_pond":
        g = rng(3)
        fish = lambda c, d: (tube([(0, 0, -.16), (0, 0, -.06), (0, 0, .08), (0, 0, .16)], [.01, .045, .05, .02], 7).c(c).cif(d, lambda x, y, z: -.03 < z < .07) + extrude([(0, 0), (.06, -.09), (-.06, -.09)][::-1], .01).rx(90).at(0, 0, -.14).c(c))
        return cyl(1.4, .1, 18).sc(1.3, 1, 1).c("mud") + cyl(1.35, .03, 18).sc(1.3, 1, 1).at(0, .1, 0).c("water") + sum(rock(float(g.uniform(.16, .3)), i).at(math.sin(a) * 1.8, .02, math.cos(a) * 1.4) for i, a in enumerate(np.linspace(0, math.tau, 20)[:-1])).c("stone") + sum(fish(c, d).ry(a).at(x, .14, z) for c, d, a, x, z in (("white", "orange", 30, .3, .2), ("orange", "white", 140, -.5, .4), ("white", "black", 260, .1, -.5), ("gold", "white", 200, .9, -.2))) + sum(cyl(r, .012, 10).at(x, .135, z) for r, x, z in ((.18, -.9, -.4), (.14, -.65, -.55), (.16, 1.0, .5))).c("green") + ico(.06, 1).at(-.9, .17, -.4).c("pink")
    if k == "bamboo_fountain":
        return Obj(rock(.45, 1).sc(1.2, .6, 1).at(.5, 0, 0).c("stone_dark") + cyl(.3, .02, 12).at(.5, .3, 0).c("water") + (cyl(.05, .7, 8).at(-.25, 0, .12)).mz().c("leaf_light") + tube([(-.9, 0, 0), (-.9, 1.0, 0)], .055, 8).c("leaf_light") + rod((-.9, .95, 0), (-.45, .8, 0), .04, 7).c("leaf_light") + rod((-.25, .55, -.16), (-.25, .55, .16), .02, 5).c("wood")).node("spout", rod((-.65, .65, 0), (.35, .5, 0), .055, 8).c("leaf_light") + (torus(.056, .01, 8, 3).rz(98)).at(-.1, .568, 0).c("moss"), (-.25, .55, 0)).anim("tip", {"spout": [(0, (0, 0, 0)), (1.6, (0, 0, 0)), (1.9, (0, 0, -28)), (2.3, (0, 0, -28)), (2.6, (0, 0, 0))]})
    if k == "tea_set":
        cup = lathe([(.02, 0), (.022, .008), (.035, .03), (.038, .055), (.034, .055), (0, .02)], 12)
        return box(.5, .025, .32, .008).c("wood_dark") + (lathe([(.04, 0), (.08, .03), (.085, .07), (.05, .11), (0, .11)], 14).c("teal") + cyl(.045, .012, 12).at(0, .108, 0).c("teal") + ico(.013, 0).at(0, .127, 0).c("gold") + tube([(.07, .05, 0), (.12, .08, 0), (.135, .11, 0)], [.02, .014, .01], 6).c("teal") + tube([(-.05, .11, 0), (-.04, .19, 0), (.04, .19, 0), (.05, .11, 0)], .008, 5).c("wood")).at(-.1, .025, 0) + sum((cup.c("cream") + cyl(.032, .003, 12).at(0, .042, 0).c("leaf_light")).at(x, .025, z) for x, z in ((.12, .08), (.12, -.07), (.2, .01)))
    if k == "low_table":
        return box(1.2, .06, .75, .015).at(0, .32, 0).c("wood_dark") + (box(.08, .32, .08).at(.5, 0, .28)).mx().mz().c("wood_dark") + (box(.45, .1, .45, .04).at(0, 0, .75)).mz().c("red") + asian("tea_set").sc(.9).at(0, .38, 0)
    if k == "tatami":
        return box(1.8, .05, .9).c("wheat") + (box(1.8, .055, .06).at(0, 0, .42)).mz().c("leaf_dark") + sum(box(.012, .052, .9).at(-.85 + i * .1, 0, 0) for i in range(18)).c("straw")
    if k == "shoji":
        pn = lambda: box(.88, 2.0, .02).c("white") + (box(.06, 2.1, .05).at(.44, 0, 0)).mx().c("wood_dark") + (box(.9, .06, .05).at(0, 0, 0) + box(.9, .06, .05).at(0, 2.04, 0) + box(.9, .35, .03).at(0, .05, 0)).c("wood_dark") + (box(.02, 2.0, .035).cen(3, .22) + box(.88, .02, .035).rep(6, 0, .28, 0).at(0, .5, 0)).c("wood")
        return Obj(box(2.0, .08, .2).at(0, 2.14, 0).c("wood_dark") + box(2.0, .04, .2).c("wood_dark") + (box(.1, 2.2, .2).at(1.0, 0, 0)).mx().c("wood_dark") + pn().at(-.47, .03, -.04)).node("door", pn().at(.47, .03, .04), (0, 0, 0)).anim("open", {"door": [(0, (0, 0, 0), (0, 0, 0)), (.6, (0, 0, 0), (-.88, 0, 0))]})
    if k == "screen_folding":
        m = Mesh()
        for i in range(4):
            a = 28 * (1 if i % 2 else -1)
            m += (box(.62, 1.7, .03).c("gold") + (box(.04, 1.75, .05).at(.31, 0, 0)).mx().c("black") + (box(.62, .04, .05).at(0, 0, 0) + box(.62, .04, .05).at(0, 1.71, 0)).c("black") + (tube([(-.25, .3 + i * .1, .02), (0, .7 + i * .1, .02), (.25, .9 + i * .08, .02)], .02, 4).c("bark") + sum(ico(.05, 0).sc(1, 1, .4).at(x, y + i * .08, .025) for x, y in ((-.1, .7), (.05, .9), (.15, 1.05), (.2, .8), (-.2, .5))).c("pink"))).ry(a).at(-.83 + i * .553, 0, 0)
        return m
    if k == "futon":
        return box(1.0, .12, 2.0, .04).c("cream") + box(1.04, .1, 1.35, .04).at(0, .1, -.32).c("blue_dark") + sum(cyl(.06, .01, 8).at(-.35 + (i % 4) * .23, .195, -.85 + (i // 4) * .32) for i in range(16)).c("white") + box(.55, .12, .28, .05).at(0, .11, .75).c("white")
    if k == "umbrella":
        return cyl(.015, .9, 6).c("wood_dark") + cone(.6, .22, 16).at(0, .72, 0).c("red") + pipe(.42, .36, .012, 16).at(0, .79, 0).sc(1, 1, 1).c("cream") + sum(rod((0, .72, 0), (math.sin(a) * .56, .735, math.cos(a) * .56), .006, 3) for a in np.linspace(0, math.tau, 9)[:-1]).c("wood_light") + cyl(.03, .05, 7).at(0, .92, 0).c("black")
    if k == "fan_hand":
        A = np.linspace(-1.1, 1.1, 13)
        m = Mesh()
        for i, (a, b) in enumerate(zip(A, A[1:])):
            z = .006 * (1 if i % 2 else -1)
            P = [(math.sin(t) * r, math.cos(t) * r) for t, r in ((a, .12), (b, .12), (b, .3), (a, .3))]
            m += flip(loft([[(x, y, d + (z if j in (0, 3) else -z)) for j, (x, y) in enumerate(P)] for d in (0, .003)])).c("red" if i not in (5, 6) else "cream")
        return m + sum(rod((0, 0, 0), (math.sin(a) * .2, math.cos(a) * .2, 0), .004, 3) for a in A).c("wood_light") + ico(.012, 0).c("gold") + cyl(.05, .008, 14).rx(90).at(0, .22, .004).c("gold")
    if k == "kabuto":
        return dome(.16, 14, 4, .16).at(0, .14, 0).c("black") + sum(pipe(.17 + i * .025, .155 + i * .025, .035, 16).at(0, .11 - i * .035, -.01).c("red") for i in range(3)) + box(.24, .015, .08).rx(15).at(0, .15, .17).c("black") + (tube([(.02, .22, .16), (.1, .3, .18), (.13, .44, .16)], [.018, .016, .003], 4)).mx().c("gold") + cyl(.03, .015, 10).rx(90).at(0, .2, .165).c("gold") + extrude([(-.08, 0), (.08, 0), (.1, .1), (.04, .08), (-.04, .08), (-.1, .1)], .02).at(0, .0, .14).c("maroon")
    if k == "armor_stand":
        lam = lambda w, h, n, c: sum(box(w, h * .92 / n, .03, .004).at(0, i * h / n, (i % 2) * .004).c(c if i % 2 else "red_dark") for i in range(n))
        return box(.5, .06, .4).c("wood_dark") + cyl(.03, 1.6, 6).c("wood_dark") + box(.7, .05, .05).at(0, 1.4, 0).c("wood_dark") + box(.46, .5, .28, .05).at(0, .95, 0).c("black") + lam(.4, .4, 5, "gold").at(0, 1.0, .14) + (lam(.24, .36, 5, "black").rz(12).at(.36, 1.05, .02) + box(.11, .4, .11, .02).at(.36, .65, .02).c("black")).mx() + sum(lam(.17, .34, 4, "black").at(0, .6, .16).ry(a) for a in (-100, -60, -20, 20, 60, 100)) + (box(.13, .4, .13, .02).at(.12, .1, .04)).mx().c("black") + asian("kabuto").sc(1.1).at(0, 1.5, 0) + box(.2, .14, .1, .03).at(0, 1.47, .1).c("maroon")
    if k in ("mask_oni", "mask_kitsune"):
        if k == "mask_oni":
            return ico(.15, 2).sc(.95, 1.15, .6).at(0, .18, 0).c("red") + (tube([(.07, .3, .04), (.1, .38, .06), (.09, .46, .04)], [.028, .02, .003], 6).c("bone") + ico(.028, 1).sc(1.3, .8, .5).at(.055, .22, .085).c("gold") + ico(.01, 0).at(.055, .22, .1).c("black") + rod((.02, .25, .1), (.1, .28, .07), .013, 4).c("black") + cone(.012, .05, 4).at(.045, .1, .09).c("white")).mx() + ico(.03, 1).at(0, .17, .1).c("red_dark") + box(.13, .045, .03, .01).at(0, .085, .075).c("maroon") + (box(.018, .02, .01).cen(5, .023)).at(0, .11, .092).c("white")
        return ico(.13, 2).sc(.95, 1.05, .55).at(0, .17, 0).c("white") + tube([(0, .14, .05), (0, .12, .14)], [.06, .025], 8).c("white") + ico(.014, 0).at(0, .125, .165).c("black") + (cone(.05, .15, 4).rz(-14).at(.07, .26, 0).c("white") + cone(.028, .1, 4).rz(-14).at(.07, .275, .018).c("red") + tube([(.03, .185, .075), (.07, .205, .066), (.1, .225, .045)], [.004, .01, .003], 4).c("red") + rod((.06, .13, .07), (.11, .14, .035), .004, 3).c("red") + rod((.05, .115, .075), (.1, .11, .035), .004, 3).c("red")).mx() + extrude([(0, .25), (.015, .28), (0, .31), (-.015, .28)][::1], .01).at(0, -.02, .068).c("red")
    if k == "katana_stand":
        kt = lambda: tube([(-.45, .02, 0), (0, 0, 0), (.45, .03, 0)], .018, 6).c("black") + cyl(.03, .01, 10).rz(90).at(-.2, .01, 0).c("gold") + tube([(-.45, .02, 0), (-.21, .01, 0)], .02, 6).c("red") + sum(box(.02, .022, .042).at(-.42 + i * .04, .0, 0) for i in range(5)).c("cream")
        return box(.6, .04, .2, .01).c("wood_dark") + (extrude([(-.08, 0), (.08, 0), (.05, .12), (.09, .16), (.05, .16), (.02, .3), (.07, .36), (.03, .36), (-.04, .38), (-.06, .1)], .03).ry(90).at(.2, .04, 0)).mx().c("wood_dark") + kt().at(0, .2, .05) + kt().sc(.8).at(0, .4, .03)
    if k == "shuriken":
        return extrude(star(4, .07, .02), .008, .002).c("gunmetal") + torus(.013, .004, 10, 4).rx(90).c("steel")
    if k == "kunai":
        return extrude([(-.02, .1), (0, .08), (.02, .1), (.025, .16), (0, .28), (-.025, .16)], .012, .004).c("gunmetal") + cyl(.008, .1, 6).c("charcoal") + sum(torus(.0085, .003, 6, 3).at(0, y, 0) for y in np.linspace(.015, .085, 6)).c("cream") + torus(.018, .005, 10, 4).rx(90).at(0, -.018, 0).c("gunmetal")
    if k == "nunchaku":
        st = cyl(.018, .3, 8, .014).c("wood_dark") + pipe(.02, .016, .03, 8).at(0, .27, 0).c("gold")
        return st.rz(-14).at(.03, 0, 0) + st.rz(20).at(-.09, 0, 0) + sum(torus(.009, .003, 6, 3).ry(90 * (i % 2)).at(.105 - i * .0215, .31 + .035 * math.sin(i / 9 * math.pi), 0) for i in range(10)).c("steel")
    if k == "sai":
        return cone(.012, .38, 6).at(0, .12, 0).c("steel") + (tube([(0, .12, 0), (.05, .13, 0), (.065, .18, 0), (.07, .24, 0)], [.01, .009, .008, .002], 5)).mx().c("steel") + cyl(.013, .12, 7).c("red_dark") + ico(.018, 1).at(0, -.005, 0).c("steel")
    if k == "banner_nobori":
        return cyl(.03, 2.6, 6).c("wood_dark") + rod((0, 2.5, 0), (.5, 2.5, 0), .015, 4).c("wood_dark") + box(.44, 1.8, .015).at(.26, .68, 0).c("red") + box(.44, .2, .018).at(.26, 2.28, 0).c("white") + torus(.12, .03, 16, 4).rx(90).at(.26, 1.8, .01).c("white") + (box(.18, .04, .02).rep(3, 0, .16, 0)).at(.26, 1.0, .005).c("white") + box(.04, .5, .02).at(.26, .95, .005).c("white") + ico(.04, 0).at(0, 2.62, 0).c("gold")
    if k == "maneki_neko":
        return Obj(ico(.12, 1).sc(1, 1.1, .9).at(0, .12, 0).c("white") + ico(.1, 2).sc(1.1, .95, .95).at(0, .29, .01).c("white") + (cone(.035, .07, 4).at(.06, .36, 0).c("white") + cone(.02, .045, 4).at(.06, .365, .012).c("red") + ico(.012, 0).sc(1.5, .5, 1).at(.04, .3, .1).c("black") + ico(.045, 1).sc(1, .7, 1.5).at(.07, .03, .08).c("white")).mx() + ico(.012, 0).at(0, .275, .11).c("pink") + torus(.075, .014, 12, 4).at(0, .215, .01).c("red") + ico(.022, 1).at(0, .2, .09).c("gold") + tube([(-.1, .2, 0), (-.13, .12, .07), (-.06, .09, .12)], [.035, .032, .028], 6).c("white") + cyl(.05, .015, 14).rx(75).at(-.02, .08, .125).c("gold")).node("paw", tube([(.09, .18, 0), (.14, .24, .03), (.14, .37, .05)], [.035, .032, .035], 6).c("white") + ico(.036, 1).at(.14, .37, .065).c("white"), (.1, .19, 0)).anim("wave", {"paw": [(0, (0, 0, 0)), (.4, (45, 0, 0)), (.8, (0, 0, 0))]})
    if k == "daruma":
        return ico(.15, 2).sc(1, 1.05, .95).at(0, .14, 0).c("red").smooth(50) + ico(.1, 2).sc(1, .85, .5).at(0, .17, .1).c("cream") + (cyl(.028, .012, 12).rx(90).at(.038, .18, .14).c("white") + tube([(.015, .215, .145), (.045, .23, .138), (.08, .21, .12)], .008, 4).c("black") + tube([(.02, .13, .15), (.055, .125, .135), (.075, .15, .12)], .006, 4).c("black")).mx() + cyl(.013, .016, 8).rx(90).at(.038, .18, .14).c("black") + box(.03, .006, .01).at(0, .12, .148).c("red_dark") + sum(tube([(-.05 + i * .05, .04, .13 - abs(i - 1) * .01), (-.05 + i * .05, .075, .142 - abs(i - 1) * .01)], .006, 3) for i in range(3)).c("gold")
    if k == "kite_dragon":
        m = Mesh()
        for i in range(10):
            z, y = -i * .55, .9 + .25 * math.sin(i * .9)
            m += (cyl(.28 - i * .015, .02, 12).rx(90).c("red" if i % 2 else "yellow") + (rod((.28 - i * .015, 0, 0), (.6 - i * .03, .06, 0), .008, 3)).mx().c("wood_light") + (box(.05, .16, .01).at(.6 - i * .03, -.12, 0)).mx().c("cyan")).at(0, y, z)
        return m + sum(rod((0, 1.17 + .25 * math.sin(i * .9) - i * .015, -i * .55), (0, 1.17 + .25 * math.sin((i + 1) * .9) - i * .015, -(i + 1) * .55), .005, 3) for i in range(9)).c("white") + (box(.4, .3, .4, .06).c("green") + box(.34, .1, .3, .03).at(0, .02, .28).c("green") + (ico(.07, 1).at(.12, .3, .2).c("white") + ico(.035, 0).at(.13, .3, .265).c("black") + tube([(.1, .3, -.05), (.2, .5, -.2)], [.035, .005], 5).c("gold")).mx() + (cone(.02, .06, 4).rx(180).cen(4, .08)).at(0, .04, .41).c("white")).at(0, .75, .15)
    if k == "sushi_bar":
        return box(3.4, 1.0, .7).c("wood") + box(3.6, .08, .9).at(0, 1.0, 0).c("wood_light") + (box(.05, 1.0, .02).cen(12, .29)).at(0, 0, .36).c("wood_dark") + (cyl(.06, 2.7, 6).at(1.75, 0, -.4)).mx().c("wood_dark") + sum(extrude([(-.29, 0), (.29, 0), (.27, -.4), (-.27, -.4)][::-1], .015).at(-1.45 + i * .58, 2.5, .1) for i in range(6)).c("navy") + rod((-1.8, 2.5, .1), (1.8, 2.5, .1), .025, 5).c("wood_dark") + box(3.7, .08, 1.3).rx(8).at(0, 2.75, 0).c("red_dark") + text("SUSHI", .28, .02).at(0, 2.17, .115).c("white") + (cyl(.18, .07, 12).at(0, .62, 0).c("red") + cyl(.03, .62, 6).c("steel") + cyl(.16, .03, 12).c("steel")).at(0, 0, .85).cen(4, .8) + box(1.6, .28, .3).at(.6, 1.08, -.15).c("glass") + sum((box(.07, .035, .13, .01).c("white") + box(.075, .02, .14, .006).at(0, .035, 0).c(("salmon", "red", "orange", "yellow")[i % 4])).at(-.1 + i * .14, 1.1, -.15) for i in range(10)) + sum(pl("red").sc(.8).at(x, 2.72, .5) for x in (-1.6, 1.6))
    if k == "scroll_wall":
        return box(.5, 1.4, .015).at(0, .1, 0).c("cream") + (box(.54, .14, .018).at(0, 1.36, 0) + box(.54, .14, .018).at(0, .1, 0)).c("green") + (cyl(.025, .64, 8).at(0, -.32, 0).rz(90).at(0, .08, 0) + cyl(.018, .6, 8).at(0, -.3, 0).rz(90).at(0, 1.5, 0)).c("wood_dark") + tube([(-.15, 1.5, 0), (0, 1.62, 0), (.15, 1.5, 0)], .006, 3).c("red") + extrude([(-.22, 0), (.22, 0), (.08, .3), (.02, .22), (-.06, .38)], .01).at(0, .5, .01).c("gray") + cyl(.07, .01, 14).rx(90).at(.12, 1.05, .008).c("red") + tube([(-.2, .42, .012), (0, .46, .012), (.2, .4, .012)], .01, 3).c("blue")
    if k == "drum_taiko":
        return tube([(0, 0, -.4), (0, 0, -.2), (0, 0, .2), (0, 0, .4)], [.42, .5, .5, .42], 16).at(0, 1.05, 0).c("wood") + (cyl(.42, .02, 16).rx(90).at(0, 1.05, .4)).c("cream") + cyl(.42, .02, 16).rx(-90).at(0, 1.05, -.4).c("cream") + (sum(ico(.018, 0).at(math.sin(a) * .43, 1.05 + math.cos(a) * .43, .36) for a in np.linspace(0, math.tau, 21)[:-1])).mz().c("black") + (rod((.45, 0, .3), (.3, .75, .3), .05, 6) + rod((.45, 0, -.3), (.3, .75, -.3), .05, 6) + rod((.45, .06, -.45), (.45, .06, .45), .05, 6)).mx().c("red_dark") + (rod((.45, .1, .3), (-.45, .1, .3), .04, 6)).mz().c("red_dark") + (rod((.1, 1.6, .2), (.45, 1.62, -.1), .02, 5)).mx().c("wood_light") + extrude([(math.cos(a) * .12, math.sin(a) * .12) for a in np.linspace(0, math.tau, 13)[:-1]], .01).at(0, 1.05, .42).c("red_dark")
    if k == "terracotta_soldier":
        c = "clay"
        return box(.6, .1, .5).c("dirt") + ((box(.14, .5, .16, .03).at(.12, .1, 0) + box(.14, .08, .26, .02).at(.12, .1, .05)).mx() + lathe([(.27, .55), (.24, .8), (.26, 1.25), (.2, 1.4), (.07, 1.46), (0, 1.46)], 12).sc(1, 1, .75) + (tube([(.25, 1.33, 0), (.34, 1.05, .02), (.27, .9, .2)], [.08, .07, .05], 6)).mx() + ico(.11, 2).sc(.9, 1.15, 1).at(0, 1.6, .01) + cyl(.05, .09, 8).at(.05, 1.7, -.03) + cone(.015, .05, 4).rx(90).at(0, 1.6, .1)).c(c) + (sum(box(.11, .09, .02).at(-.12 + i * .12, .85 + j * .11, .19) for i in range(3) for j in range(4))).c("wood") + (ico(.012, 0).at(.04, 1.62, .11)).mx().c("wood_dark") + box(.09, .012, .02).at(0, 1.55, .11).c("wood") + torus(.12, .025, 12, 4).at(0, 1.44, 0).c("sandstone") + cyl(.018, 1.9, 5).at(.3, .1, .22).c("wood_dark") + cone(.04, .18, 4).at(.3, 2.0, .22).c("bronze")
    if k == "great_wall":
        wl = lambda L: box(2.2, 2.6, L).c("stone") + (box(.25, .5, L).at(.98, 2.6, 0)).mx().c("stone_dark") + (box(.27, .3, .4).at(.98, 3.1, 0).cen(int(L / .8), 0, 0, .8)).mx().c("stone_dark")
        return wl(4).at(0, 0, 4) + wl(4).at(0, 0, -4) + box(3.6, 4.6, 4.2).c("stone") + box(3.9, .25, 4.5).at(0, 4.6, 0).c("stone_dark") + ((box(.6, .5, .3).cen(4, 1.0)).at(0, 4.85, 2.05)).mz().c("stone_dark") + ((box(.3, .5, .6).cen(4, 0, 0, 1.1)).at(1.75, 4.85, 0)).mx().c("stone_dark") + (box(.02, .8, .5).at(1.81, 3.2, 0).cen(3, 0, 0, 1.2)).mx().c("charcoal") + (box(1.0, 1.7, .04).at(0, 2.6, 2.11)).mz().c("charcoal") + box(2.2, 1.6, 2.6).at(0, 4.85, 0).c("red_dark") + proof(2.2, 2.6, .9, 6.4, "slate", .4)
    hull_ = sect([(-4.2, 1.4, 3.0, 1.6, 2.2), (-3, .4, 2.0, 1.9, 2.4), (0, .1, 1.4, 1.9, 2.5), (3, .4, 1.8, 1.3, 1.9), (4.2, 1.2, 2.4, .6, 1.1)], .3).c("wood_dark")
    def sail(h, w, z, y0):
        m = cyl(.08, h + 1.4, 7).at(0, y0 - .6, z).c("wood") + sum(flip(loft([[(.1, y0 + j * h / 5, z - w * .35), (.14, y0 + j * h / 5, z - w * .35), (.14, y0 + (j + 1) * h / 5 - .03, z - w * .35 + .06), (.1, y0 + (j + 1) * h / 5 - .03, z - w * .35 + .06)], [(.35, y0 + j * h / 5 + .1, z + w * .1), (.39, y0 + j * h / 5 + .1, z + w * .1), (.39, y0 + (j + 1) * h / 5 + .07, z + w * .1), (.35, y0 + (j + 1) * h / 5 + .07, z + w * .1)], [(.1, y0 + j * h / 5 + .25, z + w * .65 * (1 - j * .06)), (.14, y0 + j * h / 5 + .25, z + w * .65 * (1 - j * .06)), (.14, y0 + (j + 1) * h / 5 + .22, z + w * .65 * (1 - j * .1)), (.1, y0 + (j + 1) * h / 5 + .22, z + w * .65 * (1 - j * .1))]])) for j in range(5)).c("red")
        return m + sum(rod((.15, y0 + j * h / 5, z - w * .36), (.15, y0 + j * h / 5 + .26, z + w * .65 * (1 - j * .07)), .03, 4) for j in range(6)).c("wood_light")
    return hull_ + box(1.9, .06, 5).at(0, 1.5, .2).c("plank") + box(1.7, 1.1, 1.5).at(0, 2.0, -3).c("red_dark") + proof(1.8, 1.6, .6, 3.05, "slate", .25).at(0, 0, -3) + sail(4.4, 2.8, .4, 2.4) + sail(2.8, 1.8, 2.8, 2.4) + (ico(.18, 1).sc(.3, 1, 1).at(.62, 1.75, 3.6).c("white") + ico(.09, 1).sc(.3, 1, 1).at(.68, 1.75, 3.65).c("black")).mx()


@model("aztec maya inca jungle ruin norse viking stone age prehistoric tribal", v={n: dict(k=n) for n in ("temple_aztec", "temple_aztec_small", "ruin_steps", "calendar_stone", "statue_head_olmec", "statue_moai", "statue_idol", "idol_gold", "totem_pole", "totem_small", "mask_tribal", "drum_tribal", "hut_tribal", "hut_mud", "stonehenge", "dolmen", "standing_stone", "runestone", "longhouse", "viking_throne", "viking_shield_rack", "drakkar_prow", "mjolnir_shrine", "mead_hall_table", "cave_entrance", "cave_painting", "bone_tent", "mammoth_skull", "fire_pit_stone", "club_stone", "spear_stone", "wheel_stone", "igloo_hide", "teepee_painted", "campfire_spit", "skull_pole")}, limit=8000)
def tribal(k):
    g = rng(len(k))
    if k in ("temple_aztec", "temple_aztec_small"):
        n, R = (6, 7) if k == "temple_aztec" else (4, 3.6)
        sh = 1.1 if n == 6 else .8
        m = sum(loft([[(x * w, y, z * w) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((0, R - i * R * .13), (sh, R - i * R * .13 - .15))]).at(0, i * sh, 0).c("stone" if i % 2 else "stone_light") for i in range(n))
        L, H = R - (n - 1) * R * .13, n * sh
        run = R - L + .6
        ns = n * 4
        m += (sum(box(R * .34, H * (ns - j) / ns, run / ns + .01).at(0, 0, L - .15 + (j + .5) * run / ns) for j in range(ns)).c("sandstone") + (extrude([(L - .3, 0), (L + run, 0), (L + run, .3), (L - .15, H + .3), (L - .3, H + .3)], R * .06).ry(-90).at(R * .2, 0, 0)).mx().c("stone_dark")).rad(4 if n == 6 else 1)
        m += box(L * 1.3, sh * 1.6, L * 1.2).at(0, H, -L * .15).c("stone_light") + box(L * 1.5, sh * .35, L * 1.4).at(0, H + sh * 1.6, -L * .15).c("red_dark") + (box(L * .3, sh * 1.1, .1).at(L * .35, H, L * .45)).mx().c("black") + sum(box(L * .14, sh * .5, .15).at(x * L, H + sh * 1.95, L * .3) for x in np.linspace(-.6, .6, 5)).c("stone")
        return m + sum(ico(float(q), 1).sc(1, .5, 1).at(float(x), 0, R * s) for q, x, s in ((.5, R * .6, 1), (.6, -R * .8, .95), (.4, -R * .5, 1.02))).c("moss")
    if k == "ruin_steps":
        return sum(box(3, .3 * (i + 1), .5).jit(.02, i).at(0, 0, -i * .5) for i in range(6)).c("stone") + (box(.5, 2.4, 3.4).jit(.03, 3).at(1.75, 0, -1.2)).mx().c("stone_dark") + sum(ico(.3, 1).sc(1, .5, 1).at(x, y, z) for x, y, z in ((1.7, 2.4, -.5), (-1.7, 2.4, -2), (-.9, .5, -.4), (.8, 1.2, -1.7))).c("moss") + sum(tube([(x, 2.4, z), (x * .9, 1.6, z + .35), (x * .88, .8, z + .3)], [.05, .04, .01], 4) for x, z in ((1.6, .1), (-1.6, .1), (-1.55, -.6))).c("leaf_dark")
    if k == "calendar_stone":
        return cyl(1.3, .3, 28).rx(90).at(0, 1.3, -.15).c("stone") + sum(torus(r, .05, 28, 4).rx(90).at(0, 1.3, .15) for r in (1.2, .85, .5)).c("stone_dark") + sum(extrude([(-.12, .86), (.12, .86), (0, 1.12)], .08).rz(a) for a in range(0, 360, 45)).at(0, 1.3, .15).c("gold") + sum(box(.16, .16, .08, .01).at(0, .6, 0).rz(a) for a in range(0, 360, 24)).at(0, 1.3, .15).c("sandstone") + cyl(.36, .1, 14).rx(90).at(0, 1.3, .14).c("sandstone") + (cyl(.06, .05, 8).rx(90).at(.13, 1.38, .24)).mx().c("charcoal") + box(.24, .08, .05).at(0, 1.13, .24).c("red_dark") + box(1.6, .25, .8).c("stone_dark")
    if k == "statue_head_olmec":
        return ico(.9, 2).sc(.9, 1.1, .85).at(0, .85, 0).map(lambda x, y, z: (x, max(0, y), z)).c("stone") + dome(.86, 14, 3, .7).at(0, 1.2, -.02).c("stone_dark") + box(1.5, .25, 1.4, .08).at(0, 1.15, -.02).c("stone_dark") + (ico(.14, 1).sc(1.4, .7, .5).at(.3, .98, .7).c("stone_light") + ico(.06, 0).at(.3, .98, .77).c("charcoal")).mx() + box(.32, .3, .24, .08).at(0, .66, .68).c("stone") + box(.55, .1, .16, .04).at(0, .46, .68).c("stone_dark") + box(.5, .1, .16, .04).at(0, .35, .66).c("stone_dark") + (box(.14, .4, .2, .04).at(.8, .7, .05)).mx().c("stone_dark")
    if k == "statue_moai":
        return loft([[(x * w, y, z * d + o) for x, z in ((-1, -.7), (-1, .7), (-.6, 1), (.6, 1), (1, .7), (1, -.7), (.6, -1), (-.6, -1))] for y, w, d, o in ((0, .75, .5, 0), (1.2, .7, .5, 0), (1.5, .45, .4, 0), (1.75, .55, .5, .08), (2.7, .55, .5, .05), (3.1, .5, .42, 0))]).c("stone") + box(1.05, .22, .3, .04).at(0, 2.62, .45).c("stone_dark") + loft([[(x * w, y, z * .12 + .55) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((2.0, .2), (2.65, .1))]).c("stone") + box(.55, .1, .14, .03).at(0, 1.82, .55).c("stone_dark") + (box(.12, .75, .25, .03).at(.58, 1.95, 0)).mx().c("stone") + (box(.24, .12, .05).at(.27, 2.48, .54)).mx().c("charcoal") + cyl(.8, .15, 12).c("grass_dark")
    if k in ("statue_idol", "idol_gold"):
        c, d = ("stone", "stone_dark") if k == "statue_idol" else ("gold", "orange")
        m = (box(.5, .4, .4, .06).at(0, .12, 0) + box(.44, .42, .4, .08).at(0, .52, .02) + (box(.16, .14, .3, .03).at(.17, 0, .1) + tube([(.27, .46, 0), (.34, .3, .1), (.16, .26, .22)], [.07, .06, .05], 6)).mx()).c(c) + ((torus(.075, .02, 12, 4).rx(90).at(.11, .76, .22)).c(d) + ico(.045, 0).at(.11, .76, .2).c("red" if k == "idol_gold" else "charcoal")).mx() + box(.3, .1, .06, .02).at(0, .58, .2).c(d) + (box(.04, .1, .07).cen(4, .07)).at(0, .58, .2).c("cream") + sum(box(.07, .22 - abs(i - 2) * .04, .05, .01).rz((2 - i) * 12).at(-.2 + i * .1, .92 - abs(i - 2) * .02, 0) for i in range(5)).c(d)
        return m.sc(2.4) + box(1.6, .3, 1.2).at(0, -.3, 0).c("stone_dark") if k == "statue_idol" else m.sc(.35)
    if k in ("totem_pole", "totem_small"):
        F = (("red", "white"), ("teal", "yellow"), ("orange", "black"), ("blue", "white"))[:4 if k == "totem_pole" else 2]
        m = cyl(.42, .2, 12).c("wood_dark")
        for i, (a, b) in enumerate(F):
            y = .2 + i * 1.0
            m += cyl(.36, .96, 12).at(0, y, 0).c("wood") + cyl(.37, .16, 12).at(0, y, 0).c(a) + (cyl(.1, .06, 10).rx(90).at(.15, y + .62, .32).c(b) + cyl(.045, .08, 8).rx(90).at(.15, y + .62, .33).c("black") + rod((.05, y + .78, .36), (.27, y + .82, .28), .035, 4).c(a)).mx()
            m += (cone(.09, .34, 5).rx(100).at(0, y + .48, .3).c(b) if i % 2 else box(.34, .16, .1, .02).at(0, y + .26, .32).c(b) + (box(.03, .16, .11).cen(4, .08)).at(0, y + .26, .325).c("black"))
        t = .2 + len(F)
        m += (extrude([(.2, -.1), (1.3, .15), (1.35, .4), (.9, .32), (.2, .3)], .08).at(0, t - .55, 0)).mx().c("red") + (extrude([(.7, .0), (1.25, .12), (1.28, .22), (.72, .1)], .1).at(0, t - .52, 0)).mx().c("white")
        return m + cone(.37, .3, 12).at(0, t - .04, 0).c("wood_dark")
    if k == "mask_tribal":
        return ico(.2, 2).sc(.75, 1.35, .4).at(0, .3, 0).c("wood") + (ico(.035, 1).sc(1.6, .6, .8).at(.065, .36, .075).c("black") + box(.02, .12, .02).at(.1, .18, .06).c("white") + rod((.03, .43, .075), (.12, .4, .05), .014, 4).c("red")).mx() + box(.035, .15, .04, .01).at(0, .24, .08).c("wood_dark") + torus(.04, .015, 10, 4).rx(90).at(0, .14, .07).c("red") + sum(extrude([(-.025, 0), (.025, 0), (.03, .2), (0, .28), (-.03, .2)], .01).rz((2.5 - i) * 18).at(-.11 + i * .045, .53 - abs(i - 2.5) * .02, 0).c(("red", "yellow", "teal")[i % 3]) for i in range(6)) + sum(rod((x, .06, 0), (x * 1.2, -.12, 0), .006, 3) for x in (-.06, -.03, 0, .03, .06)).c("straw")
    if k == "drum_tribal":
        return lathe([(.17, 0), (.14, .2), (.22, .55), (0, .55)], 14).c("wood") + cyl(.215, .02, 14).at(0, .55, 0).c("cream") + torus(.22, .015, 14, 4).at(0, .53, 0).c("leather") + sum(rod((math.sin(a) * .22, .52, math.cos(a) * .22), (math.sin(a + s) * .155, .2, math.cos(a + s) * .155), .006, 3) for a in np.linspace(0, math.tau, 11)[:-1] for s in (.25, -.25)).c("wheat") + sum(torus(r, .012, 14, 3).at(0, y, 0).c(c) for r, y, c in ((.16, .08, "red"), (.153, .12, "yellow"), (.148, .16, "teal")))
    if k == "hut_tribal":
        return cyl(1.7, 1.6, 14).c("wood_light") + sum(box(.05, 1.6, .04).at(0, 0, 1.71).ry(a) for a in range(20, 350, 15)).c("wood") + sum(cone(2.5 - i * .55, 1.0, 14).at(0, 1.45 + i * .55, 0).c("straw" if i % 2 else "wheat") for i in range(4)) + box(.8, 1.3, .1).at(0, 0, 1.68).c("black") + tribal("mask_tribal").at(0, 1.35, 1.85) + (rod((.55, 0, 1.75), (.55, 1.5, 1.75), .05, 5)).mx().c("wood_dark")
    if k == "hut_mud":
        return lathe([(1.5, 0), (1.55, .6), (1.25, 1.4), (.6, 1.95), (0, 2.1)], 14).c("clay") + extrude([(-.4, 0), (.4, 0), (.4, .8), (.2, 1.1), (-.2, 1.1), (-.4, .8)], .3).at(0, 0, 1.45).c("black") + torus(.5, .1, 12, 5, arc=180).rx(90).map(lambda x, y, z: (x, abs(y) * 1.4, z)).at(0, .5, 1.6).c("sandstone") + sum(rod((math.sin(a) * 1.2, 1.35, math.cos(a) * 1.2), (math.sin(a) * 1.6, 1.4, math.cos(a) * 1.6), .035, 4) for a in np.linspace(.6, 5.7, 10)).c("wood_dark") + sum(extrude([(-.1, 0), (.1, 0), (0, .16)], .02).at(0, .75, 1.55).ry(a) for a in range(40, 330, 24)).c("cream")
    if k in ("stonehenge", "dolmen", "standing_stone"):
        st = lambda i: box(.8, 2.2, .45, .06).jit(.05, i).c("stone" if i % 2 else "stone_light")
        if k == "standing_stone":
            return st(1).sc(1, 1.1, 1).rz(4) + cyl(.7, .06, 10).c("grass_dark")
        if k == "dolmen":
            return st(1).ry(80).at(.7, 0, 0) + st(2).ry(95).at(-.7, 0, .05) + st(3).at(0, 0, -.5) + box(2.4, .5, 1.6, .1).jit(.07, 4).rz(3).at(0, 2.15, 0).c("stone_dark") + sum(ico(.2, 1).sc(1.2, .4, 1).at(x, y, z) for x, y, z in ((.5, 2.65, .3), (-.6, 0, .6))).c("moss")
        m = cyl(4.6, .06, 24).c("grass")
        n = 10
        for i in range(n):
            a = i * 360 / n
            if i not in (3, 7):
                m += st(i).at(0, 0, 3.6).ry(a)
            if i in (0, 1, 4, 5, 8):
                m += box(2.4, .4, .5, .06).jit(.04, i).at(0, 2.18, 3.45).ry(a + 18).c("stone_dark")
        return m + st(20).rx(86).at(1.4, .25, -2.8) + box(1.4, .4, .7, .06).jit(.04, 5).c("stone_dark") + sum(st(30 + i).sc(.8, 1.2, 1).at(0, 0, 1.6).ry(a) for i, a in enumerate((140, 180, 220)))
    if k == "runestone":
        return loft([[(x * w, y, z * .18) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((0, .5), (1.0, .55), (1.5, .4), (1.7, .15))]).jit(.02, 2).c("stone") + sum((box(.03, .2, .02) + box(.12, .03, .02).rz(35 if i % 2 else -35).at(.05, .1, 0) + (box(.1, .03, .02).rz(-30).at(.05, .02, 0) if i % 3 else Mesh())).at(-.28 + (i % 3) * .25, .35 + (i // 3) * .32, .19) for i in range(9)).c("glow_cyan") + ico(.4, 1).sc(1.4, .2, .8).c("grass_dark")
    if k == "longhouse":
        L = 9
        P = [(z, 2.6 + .9 * (z / (L / 2)) ** 2) for z in np.linspace(-L / 2 - .5, L / 2 + .5, 11)]
        rf = (flip(loft([[(0, h, z), (0, h + .14, z), (2.6, .75, z), (2.45, .65, z)] for z, h in P]))).mx().c("wood_dark")
        return box(4, .9, L).c("wood") + (box(.18, 1.1, .18).at(2.02, 0, 0).cen(7, 0, 0, L / 6.4)).mx().c("wood_dark") + rf + sum(extrude([(-2, .8), (2, .8), (0, 3.2)], .15).at(0, 0, z).c("plank") for z in (L / 2 - .1, -L / 2 + .1)) + box(1.0, 1.8, .1).at(0, 0, L / 2).c("wood_dark") + (rod((-.35, 3.3, L / 2 + .5), (.7, 4.7, L / 2 + .7), .07, 5)).mx().mz().c("wood_light") + (cyl(.35, .06, 14).rx(90).at(1.15, 1.2, L / 2 + .02).c("red") + cyl(.1, .1, 8).rx(90).at(1.15, 1.2, L / 2 + .02).c("steel")).mx()
    if k == "viking_throne":
        return box(1.0, .5, .8, .02).c("wood_dark") + box(1.0, 1.9, .14, .02).at(0, 0, -.4).c("wood") + (box(.14, 2.2, .18, .03).at(.5, 0, -.4) + ico(.12, 1).at(.5, 2.25, -.4) + box(.12, .12, .8, .03).at(.46, .8, 0) + box(.12, .35, .12).at(.46, .5, .32)).mx().c("wood_dark") + box(.8, .1, .7, .04).at(0, .5, .05).c("wood_light") + box(.76, .04, .9).at(0, .6, .1).c("bone") + torus(.25, .04, 16, 4).rx(90).at(0, 1.4, -.32).c("gold") + (tube([(.1, 1.95, -.36), (.3, 2.2, -.3), (.34, 2.5, -.32)], [.07, .05, .01], 6)).mx().c("bone")
    if k == "viking_shield_rack":
        sh = lambda a, b: cyl(.38, .05, 18).c(a) + sum(slab([(0, 0), (math.cos(q) * .36, math.sin(q) * .36), (math.cos(q + .39) * .37, math.sin(q + .39) * .37), (math.cos(q + .78) * .36, math.sin(q + .78) * .36)][::-1], .056) for q in np.linspace(0, math.tau, 5)[:-1]).c(b) + torus(.38, .025, 18, 4).at(0, .025, 0).c("iron") + dome(.1, 10, 2, .07).at(0, .05, 0).c("steel")
        return (rod((1.3, 0, .2), (1.3, 1.0, 0), .05, 5) + rod((1.3, 0, -.3), (1.3, 1.0, 0), .05, 5)).mx().c("wood_dark") + (rod((-1.4, .95, 0), (1.4, .95, 0), .05, 6) + rod((-1.4, .3, .12), (1.4, .3, .12), .04, 6)).c("wood") + sum(sh(a, b).rx(78).at(x, .55, .2) for a, b, x in (("red", "yellow", -.85), ("blue", "white", 0), ("green", "black", .85)))
    if k == "drakkar_prow":
        return tube(curve([(0, 0, 0), (0, .9, .35), (0, 1.9, .3), (0, 2.5, .55)]), [.3 - .012 * i for i in range(13)], 7).c("wood_dark") + box(.36, .34, .5, .06).at(0, 2.4, .7).c("wood_dark") + box(.3, .14, .5, .04).at(0, 2.42, 1.05).c("wood_dark") + box(.26, .08, .4, .02).rx(14).at(0, 2.27, 1.0).c("wood_dark") + (ico(.06, 0).at(.18, 2.62, .8).c("glow_red") + cone(.07, .35, 5).rx(-40).at(.12, 2.7, .55).c("wood")).mx() + (cone(.025, .08, 4).rx(180).cen(5, .06)).at(0, 2.43, 1.27).c("bone") + sum(cone(.08, .28, 4).rx(-75).at(0, y, z) for y, z in ((2.2, .2), (1.85, .1), (1.5, .08), (1.15, .1))).c("red")
    if k == "mjolnir_shrine":
        return cyl(.9, .2, 10).c("stone_dark") + rock(.55, 2).sc(1.1, .9, 1).at(0, .15, 0).c("stone") + (box(.62, .32, .34, .05).at(0, .95, 0).c("steel") + (box(.06, .34, .36, .01).at(.25, .94, 0)).mx().c("gold") + cyl(.05, .6, 8).at(0, 1.25, 0).c("leather") + ico(.07, 1).at(0, 1.88, 0).c("gold")).rz(8).at(.13, -.12, 0) + sum(tube([(math.sin(a) * .3, 1.0, math.cos(a) * .3), (math.sin(a) * .55, 1.3, math.cos(a) * .55), (math.sin(a + .3) * .6, 1.55, math.cos(a + .3) * .6), (math.sin(a) * .85, 1.9, math.cos(a) * .85)], [.02, .02, .015, .002], 3) for a in (.6, 2.6, 4.6)).c("glow_cyan") + (cyl(.05, 1.5, 6).c("wood_dark") + cone(.08, .2, 6).at(0, 1.5, 0).c("glow_orange")).at(1.1, 0, .2) + (cyl(.05, 1.5, 6).c("wood_dark") + cone(.08, .2, 6).at(0, 1.5, 0).c("glow_orange")).at(-1.1, 0, .2)
    if k == "mead_hall_table":
        horn = tube(curve([(0, 0, 0), (.1, .04, 0), (.18, .14, 0), (.2, .26, 0)], 1), [.008, .018, .026, .035, .042, .05, .055][:7], 8).c("bone") + torus(.055, .008, 10, 3).at(.2, .27, 0).c("gold")
        return box(3.2, .1, .9, .02).at(0, .75, 0).c("wood") + (extrude([(-.35, 0), (.35, 0), (.2, .75), (-.2, .75)], .1).ry(90).at(1.2, 0, 0)).mx().c("wood_dark") + (box(3.0, .08, .35).at(0, .42, .85) + (box(.08, .42, .3).at(1.2, 0, .85)).mx()).mz().c("wood_dark") + cyl(.22, .02, 14).at(0, .85, 0).c("wood_light") + ico(.15, 1).sc(1.4, .8, 1).at(0, .95, 0).c("meat_cooked") + horn.at(-.9, .86, .1) + horn.ry(140).at(.9, .86, -.1) + (cyl(.06, .14, 10).c("wood_light") + torus(.045, .012, 8, 4).rx(90).at(.08, .07, 0).c("wood") + cyl(.055, .02, 10).at(0, .13, 0).c("cream")).at(.55, .85, .2) + (cyl(.06, .14, 10).c("wood_light") + torus(.045, .012, 8, 4).rx(90).at(.08, .07, 0).c("wood") + cyl(.055, .02, 10).at(0, .13, 0).c("cream")).at(-.5, .85, -.2) + sum(cyl(.04, .1, 8).at(x, .85, 0).c("cream") + cone(.012, .05, 4).at(x, .95, 0).c("glow_yellow") for x in (-1.3, 1.3))
    if k == "cave_entrance":
        return sum(rock(r, i, .25, .75).at(x, y, z) for i, (r, x, y, z) in enumerate(((1.2, 1.9, 0, 0), (1.2, -1.9, 0, 0), (.95, 1.7, 1.2, -.2), (.95, -1.7, 1.2, -.2), (1.1, .8, 2.1, -.3), (1.1, -.8, 2.1, -.3), (.8, 0, 2.6, -.2), (1.4, 0, 1.2, -1.8)))).c("stone") + extrude([(-1.3, 0), (1.3, 0), (1.2, 1.5), (.6, 2.3), (-.6, 2.3), (-1.2, 1.5)], .2).at(0, 0, -.2).c("black") + sum(ico(.3, 1).sc(1.2, .5, 1).at(x, y, z) for x, y, z in ((1.2, 3.0, .2), (-.9, 3.1, .1), (2.4, .9, .5))).c("moss") + sum(cone(.08, h, 5).rx(180).at(x, 2.3, .15) for x, h in ((-.6, .5), (-.2, .3), (.25, .6), (.7, .35))).c("stone_dark")
    if k == "cave_painting":
        f = lambda: rod((0, .16, 0), (0, .32, 0), .014, 4) + rod((0, .16, 0), (.06, 0, 0), .012, 4) + rod((0, .16, 0), (-.06, 0, 0), .012, 4) + rod((-.08, .22, 0), (.1, .3, 0), .012, 4) + ico(.035, 0).at(0, .37, 0)
        an = tube([(-.3, .3, 0), (-.1, .36, 0), (.15, .34, 0), (.32, .42, 0)], [.05, .1, .09, .05], 6).sc(1, 1, .25) + sum(rod((x, .28, 0), (x + d, 0, 0), .018, 4) for x, d in ((-.22, -.05), (-.14, .04), (.1, -.04), (.18, .05))) + tube([(.34, .44, 0), (.42, .56, 0), (.36, .64, 0)], .012, 4)
        return rock(1.6, 3, .1, 1).sc(1.3, 1, .25).at(0, 0, -.2).c("sandstone") + (an.at(.1, .9, .25) + an.sc(.7).at(-.9, .5, .23)).c("red_dark") + (f().at(-.75, 1.0, .25) + f().at(.95, .55, .24) + f().at(.65, .4, .24)).c("charcoal") + (cyl(.09, .02, 10).rx(90).at(-.2, 1.5, .24)).c("orange")
    if k == "bone_tent":
        return cone(1.5, 2.2, 10).c("leather") + sum(tube([(math.sin(a) * 1.55, 0, math.cos(a) * 1.55), (math.sin(a) * 1.0, 1.1, math.cos(a) * 1.0), (math.sin(a) * .12, 2.2, math.cos(a) * .12), (-math.sin(a) * .25, 2.6, -math.cos(a) * .25)], [.08, .09, .05, .01], 6) for a in np.linspace(.35, math.tau + .35, 8)[:-1]).c("bone") + extrude([(-.4, 0), (.4, 0), (0, 1.3)], .4).rx(-34).at(0, 0, 1.3).c("black") + tribal("mammoth_skull").sc(.35).at(0, 1.35, .75)
    if k == "mammoth_skull":
        return box(.8, .9, .7, .15).at(0, .5, 0).c("bone") + dome(.42, 12, 3, .3).at(0, 1.35, 0).c("bone") + box(.45, .6, .4, .08).at(0, .1, .25).c("bone") + (ico(.13, 1).sc(1, 1, .5).at(.24, .95, .34).c("black") + tube(curve([(.2, .3, .4), (.5, .05, 1.0), (.7, .3, 1.7), (.45, .9, 1.95)]), [.12 - .009 * i for i in range(13)], 8).c("cream")).mx() + ico(.1, 1).sc(1, 1.2, .5).at(0, .8, .36).c("black")
    if k == "fire_pit_stone":
        return sum(rock(.17, i).at(math.sin(a) * .5, 0, math.cos(a) * .5) for i, a in enumerate(np.linspace(0, math.tau, 11)[:-1])).c("stone") + cyl(.4, .04, 12).c("charcoal") + (rod((.35, .05, 0), (-.05, .4, 0), .05, 6)).rad(5).c("bark") + cone(.2, .6, 7).at(0, .1, 0).c("glow_orange") + cone(.12, .4, 6).at(.04, .12, .08).c("glow_yellow")
    if k == "club_stone":
        return tube([(0, -.1, 0), (.01, .3, 0), (0, .6, 0)], [.025, .03, .035], 7).c("wood") + rock(.11, 3).sc(1.3, .9, .9).at(0, .52, 0).c("stone") + sum(torus(.05, .012, 8, 3).rx(a).rz(b).at(0, .58, 0) for a, b in ((25, 0), (-25, 0), (0, 25))).sc(1.9, 1, 1.7).c("leather")
    if k == "spear_stone":
        return cyl(.018, 1.7, 6).at(0, -.8, 0).c("wood") + extrude([(-.03, .88), (.03, .88), (.055, 1.0), (0, 1.2), (-.055, 1.0)], .025, .01).c("charcoal") + sum(torus(.021, .007, 7, 3).at(0, y, 0) for y in np.linspace(.8, .92, 6)).c("leather") + (extrude([(0, 0), (.02, -.06), (0, -.16), (-.02, -.06)][::-1], .004).at(.03, .8, 0)).mx().c("red")
    if k == "wheel_stone":
        return (pipe(.6, .14, .22, 16).at(0, -.11, 0).jit(.015, 2)).rx(90).at(0, .6, 0).c("stone") + cyl(.09, .7, 8).at(0, -.35, 0).rx(90).at(0, .6, 0).c("wood")
    if k == "igloo_hide":
        return lathe([(1.4, 0), (1.35, .7), (.9, 1.35), (0, 1.6)], 11).jit(.03, 3).c("leather") + sum(tube([(math.sin(a) * 1.44, 0, math.cos(a) * 1.44), (math.sin(a) * 1.38, .72, math.cos(a) * 1.38), (math.sin(a) * .92, 1.4, math.cos(a) * .92), (0, 1.66, 0)], .035, 5) for a in np.linspace(.3, math.tau + .3, 8)[:-1]).c("wood") + extrude([(-.4, 0), (.4, 0), (.35, .7), (0, .95), (-.35, .7)], .25).at(0, 0, 1.3).c("black") + sum(rock(.14, i).at(math.sin(a) * 1.5, 0, math.cos(a) * 1.5) for i, a in enumerate(np.linspace(.6, 5.7, 14))).c("stone")
    if k == "teepee_painted":
        return cone(1.4, 2.8, 12).c("cream").cif("red", lambda x, y, z: y < .01) + sum(pipe(1.4 * (1 - y / 2.8) + .012, 1.4 * (1 - y / 2.8) - .1, .12, 12).at(0, y, 0).c(c) for y, c in ((.2, "red"), (.4, "yellow"), (1.75, "teal"), (1.95, "red"))) + (extrude([(-.12, 0), (.12, 0), (0, .3)], .02).rx(-26).at(0, .75, 1.05)).rad(9).c("teal") + extrude([(-.35, 0), (.35, 0), (0, 1.2)], .1).rx(-26).at(0, .02, 1.38).c("charcoal") + sum(rod((math.sin(a) * .1, 2.6, math.cos(a) * .1), (-math.sin(a) * .28, 3.4, -math.cos(a) * .28), .025, 4) for a in np.linspace(0, math.tau, 8)[:-1]).c("wood")
    if k == "campfire_spit":
        return Obj(tribal("fire_pit_stone") + (rod((.75, 0, .12), (.72, 1.0, 0), .03, 5) + rod((.75, 0, -.12), (.72, 1.0, 0), .03, 5) + rod((.72, .95, 0), (.76, 1.12, .06), .025, 4)).mx().c("wood_dark")).node("spit", rod((-1.0, 1.0, 0), (1.0, 1.0, 0), .02, 5).c("wood") + tube([(-.35, 1.0, 0), (-.15, 1.0, 0), (.15, 1.0, 0), (.38, 1.02, 0)], [.08, .17, .17, .09], 9).c("meat_cooked") + (rod((.2, .95, .1), (.3, .85, .16), .03, 5) + rod((-.2, .95, .1), (-.3, .85, .16), .03, 5)).c("meat_cooked") + rod((1.0, 1.0, 0), (1.0, .85, 0), .018, 4).c("wood"), (0, 1.0, 0)).anim("turn", {"spit": [(i * .75, (90 * i, 0, 0)) for i in range(5)]})
    sk = lambda s: (ico(.12, 1).sc(.95, .95, 1) + box(.12, .08, .12, .02).at(0, -.15, .02)).sc(s).c("bone") + (ico(.032, 1).sc(1, 1, .6).at(.045, 0, .1)).mx().sc(s).c("black")
    return tube([(0, 0, 0), (.03, 1.0, 0), (0, 2.0, 0)], .045, 6).c("wood_dark") + rod((-.45, 1.55, 0), (.45, 1.6, 0), .03, 5).c("wood_dark") + sk(1.2).at(0, 2.1, 0) + sk(.9).at(.42, 1.4, .02) + sk(.9).at(-.42, 1.36, .02) + sum(rod((x, 1.55, .03), (x * 1.1, 1.2, .05), .008, 3) for x in (-.2, -.1, .12, .22)).c("red") + sum(ico(.03, 0).at(x * 1.1, 1.18, .05) for x in (-.2, -.1, .12, .22)).c("teal") + (tube([(.05, 2.2, 0), (.2, 2.35, 0), (.22, 2.55, 0)], [.04, .03, .005], 5)).mx().c("bone")
