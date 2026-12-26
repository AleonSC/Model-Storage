"""Slimes, dragons, dinosaurs, bugs, elementals, bosses and other non-human enemies, all animated."""
from creature import *

Z = (0, 0, 0)


def flap(o, a=35, t=.45, l="wing_l", r="wing_r", name="fly", bob=.1, extra=None):
    return o.anim(name, {l: [(0, (0, 0, a)), (t * .4, (0, 0, -a)), (t, (0, 0, a))], r: [(0, (0, 0, -a)), (t * .4, (0, 0, a)), (t, (0, 0, -a))], "body": [(0, Z, Z), (t * .4, Z, (0, bob, 0)), (t, Z, Z)]} | (extra or {}))


def batwing(span, h, c, bone, th=.03):
    """Left bat/dragon wing in the XZ plane, root at the origin, leading edge forward."""
    p = [(0, .1), (.3, .55), (1, .35), (.82, .02), (.74, -.42), (.56, -.12), (.42, -.55), (.28, -.2), (0, -.35)]
    m = extrude([(x * span, z * h) for x, z in p], th).rx(90).flip("z").c(c)
    q = lambda i: (p[i][0] * span, th * .5, p[i][1] * h)
    e = th * 1.1
    return m + (tube([q(0), q(1), q(2)], [e * 1.6, e * 1.4, e * .4], 5) + tube([q(1), q(4)], [e, e * .3], 4) + tube([q(1), q(6)], [e, e * .3], 4)).c(bone)


@model("monster enemy slime rpg fantasy", v={"green": dict(c="lime"), "blue": dict(c="sky"), "red": dict(c="red"), "purple": dict(c="violet"), "yellow": dict(c="yellow"), "lava": dict(c="lava", k=1), "metal": dict(c="chrome", k=2), "king": dict(c="blue", k=3), "cute": dict(c="pink", k=4), "skull": dict(c="mint", k=5), "bunny": dict(c="white", k=6)}, limit=2500)
def slime(c, k=0):
    b = lathe([(.0, 0), (.36, .0), (.46, .08), (.44, .22), (.34, .38), (.18, .48), (0, .51)], 12).c(c)
    e = ico(.055, 1).sc(.8, 1.35, .6).at(.13, .27, .36).mx().c("black") + ico(.018, 0).at(.145, .305, .395).mx().c("white")
    m = tube([(-.06, .2, .41), (0, .17, .43), (.06, .2, .41)], .012, 4).c("black")
    if k == 1:
        b = patch(b, "charcoal", 2, 7, .35) + cone(.07, .2, 5).at(0, .47, 0).c("glow_orange") + ico(.04, 0).at(.2, .5, .1).c("glow_yellow")
        e = extrude([(-.06, 0), (.06, -.04), (.06, .06), (-.06, .02)], .03).at(.14, .26, .38).mx().c("glow_yellow")
    if k == 3:
        b = b.sc(1.05) + (pipe(.2, .17, .09, 12) + cone(.04, .13, 4).at(0, .08, .18).rad(6)).at(0, .5, 0).c("gold") + ico(.03, 0).at(0, .55, .2).c("red")
    if k == 4:
        e += ico(.035, 1).sc(1.2, .6, .4).at(.23, .2, .345).mx().c("hotpink")
        b += tube([(0, .5, 0), (0, .62, 0), (.06, .68, 0)], [.02, .015, .01], 5).c("leaf") + extrude([(0, 0), (.08, .05), (.16, 0), (.08, -.03)], .015).at(.04, .67, 0).c("leaf")
    if k == 5:
        b = b.c("glass_green") + ico(.13, 1).at(0, .22, .05).c("bone") + box(.11, .06, .1, .02).at(0, .08, .1).c("bone") + ico(.035, 0).at(.05, .23, .16).mx().c("black")
        e = m = Mesh()
    if k == 6:
        b += extrude(rrect(.1, .34, .045), .05, .01).rz(-10).at(.13, .6, 0).mx().c("white") + extrude(rrect(.05, .24, .022), .055).rz(-10).at(.13, .6, .003).mx().c("pink")
    return Obj().node("body", b + e + m, Z).anim("idle", {"body": [(0, Z, Z), (.5, (0, 0, 2), Z), (1, Z, Z), (1.5, (0, 0, -2), Z), (2, Z, Z)]}).anim("hop", {"body": [(0, Z, Z), (.15, (6, 0, 0), Z), (.4, (-10, 0, 0), (0, .45, 0)), (.65, (8, 0, 0), Z), (.8, Z, Z)]}).anim("attack", {"body": [(0, Z, Z), (.2, (-20, 0, 0), (0, 0, -.15)), (.35, (22, 0, 0), (0, .2, .5)), (.6, Z, Z)]})


DR = {"red": ("red", "amber"), "green": ("green", "wheat"), "blue": ("blue", "sky"), "black": ("obsidian", "purple"), "white": ("snow", "ice"), "gold": ("gold", "cream"), "bone": ("bone", "charcoal")}


@model("monster dragon boss enemy fantasy rpg", v={n: dict(c=a, d=b) for n, (a, b) in DR.items()} | {"baby": dict(c="mint", d="cream", baby=1), "wyvern": dict(c="teal", d="sand", wy=1), "eastern": dict(c="red", d="gold", ea=1)}, limit=6000, pivot="base")
def dragon(c, d, baby=0, wy=0, ea=0):
    if ea:
        n = 26
        P = lambda q: (.55 * math.sin(q * 7.5), 1.6 + .55 * math.sin(q * 9 + .6), 2.6 - 6.2 * q)
        pts = [P(i / n) for i in range(n + 1)]
        b = tube(pts, [.2 + .06 * math.sin(i / n * 3.1) if i < n - 5 else .26 * (n - i) / 6 + .02 for i in range(n + 1)], 8).c(c)
        b += sum(cone(.08, .2, 4).at(p[0], p[1] + .2, p[2]) for p in pts[1:-3]).c(d)
        b += sum(tube([(q * .2, -.05, 0), (q * .42, -.3, .1), (q * .4, -.55, .0)], [.1, .07, .05], 5).at(*P(t)).c(c) + sum(cone(.025, .12, 4).rx(95).ry(a).at(P(t)[0] + q * .4, P(t)[1] - .57, P(t)[2]) for a in (-30, 0, 30)).c(d) for q in (1, -1) for t in (.2, .62))
        x, y, z = P(0)
        h = hull([(-.2, 0, .2, .2), (.05, .03, .26, .25), (.2, -.02, .19, .16), (.6, -.06, .16, .12), (.68, -.06, .1, .08)], 8, 1).c(c) + hull([(.1, -.18, .14, .05), (.55, -.2, .12, .04)], 7, 1).c(d) + eyes(.17, .14, .2, .045, "glow_yellow") + (tube([(.08, .22, 0), (.16, .5, -.2), (.3, .6, -.4)], [.045, .035, .01], 5) + tube([(.12, .36, -.1), (.05, .55, -.1)], [.025, .006], 4)).mx().c("bone") + tube([(.1, -.02, .62), (.35, -.1, .75), (.5, .15, .6), (.7, .1, .3)], [.018, .014, .01, .004], 4).mx().c(d) + cone(.02, .07, 3).rx(180).cen(2, .2).cen(3, 0, 0, .12).at(0, -.1, .45).c("white") + sum(cone(.09, .35, 4).rx(-100 + i * 14).rz(j * 35).at(j * .1, .05 + i * .03, -.15) for i in range(3) for j in (-1, 0, 1)).c("orange")
        o = Obj().node("body", b, (0, 1.6, 0)).node("head", h.ry(-25).at(x, y, z), (x, y, z), "body")
        return o.anim("fly", {"body": [(0, (0, 5, 5), Z), (.8, (4, -5, -5), (0, .3, 0)), (1.6, (0, 5, 5), Z)], "head": [(0, (0, -10, 0)), (.8, (8, 10, 0)), (1.6, (0, -10, 0))]})
    bd = hull([(-1.2, 1.55, .2, .24), (-.8, 1.5, .42, .45), (0, 1.5, .5, .55), (.7, 1.65, .44, .5), (1.1, 1.85, .28, .34)], 9, 2).c(c)
    bd = bd.cif(d, lambda x, y, z: y < 1.28 + max(0, z) * .22)
    neck = [(0, 1.85, .95), (0, 2.35, 1.4), (0, 2.85, 1.55), (0, 3.15, 1.75)]
    h = tube(neck, [.32, .24, .2, .19], 8).c(c).cif(d, lambda x, y, z: z > 1.36 + (y - 2.2) * .5 and abs(x) < .16)
    h += sum(cone(.07, .22, 4).rx(-40).at(0, y, z) for y, z in ((2.25, 1.1), (2.6, 1.28), (2.95, 1.38))).c(d)
    h += hull([(-.2, 0, .2, .2), (.05, .02, .26, .24), (.25, -.03, .19, .15), (.7, -.08, .15, .1), (.8, -.08, .08, .06)], 8, 1).at(0, 3.2, 1.8).c(c) + eyes(.19, 3.3, 1.98, .045, "glow_yellow" if c != "gold" else "red_dark") + tube([(.12, 3.36, 1.75), (.2, 3.62, 1.5), (.22, 3.72, 1.2)], [.06, .045, .008], 5).mx().c("bone" if c != "bone" else "charcoal") + ico(.025, 0).at(.06, 3.2, 2.56).mx().c("black") + cone(.022, .09, 3).rx(180).at(.1, 3.07, 2.05).rep(5, -.005, 0, .1).mx().c("white")
    jaw = hull([(0, 0, .15, .06), (.45, -.02, .11, .045), (.62, 0, .06, .03)], 7, 1).at(0, 3.0, 1.92).c(c) + hull([(.05, .04, .1, .02), (.5, .03, .07, .02)], 6, 1).at(0, 3.0, 1.92).c("red_dark")
    lg = tube([(0, 1.25, 0), (.08, .75, .18), (.05, .3, -.08), (.05, .1, .02)], [.26, .19, .11, .12], 7).c(c) + box(.3, .12, .4, .04).at(.05, 0, .1).c(c) + cone(.04, .16, 4).rx(100).cen(3, .1).at(.05, .06, .28).c("bone" if c != "bone" else "charcoal")
    tl = tube([(0, 1.55, -1.05), (0, 1.35, -1.7), (0, .95, -2.4), (0, .75, -3.1), (0, .95, -3.8)], [.26, .2, .14, .09, .03], 8).c(c) + sum(cone(.06, .2, 4).rx(-25).at(0, y, z) for y, z in ((1.72, -1.2), (1.55, -1.6), (1.28, -2.05), (1.02, -2.5), (.88, -2.9))).c(d) + extrude([(-.02, 0), (.02, 0), (.2, .25), (0, .6), (-.2, .25)], .05).rx(-70).at(0, .92, -3.7).c(d)
    bd += sum(cone(.08, .24, 4).at(0, y, z) for y, z in ((1.95, -.85), (2.02, -.45), (2.03, 0), (2.08, .4), (2.16, .8))).c(d)
    o = Obj().node("body", bd, (0, 1.4, 0)).node("neck", h, (0, 1.85, .9), "body").node("jaw", jaw, (0, 3.05, 1.92), "neck").node("tail", tl, (0, 1.55, -1.05), "body")
    legs = (("bl", 1, -.6), ("br", -1, -.6)) if wy else (("fl", 1, .65), ("fr", -1, .65), ("bl", 1, -.7), ("br", -1, -.7))
    for n, q, z in legs:
        o.node("leg_" + n, (lg if q > 0 else lg.flip("x")).at(q * .38, 0, z), (q * .38, 1.25, z), "body")
    w = batwing(3.0 if not wy else 3.4, 2.4, d, c, .035)
    for n, q in (("l", 1), ("r", -1)):
        o.node("wing_" + n, (w if q > 0 else w.flip("x")).at(q * .3, 1.95, .3), (q * .3, 1.95, .3), "body")
    flap(o, 38, 1.0, bob=.3, extra={"tail": [(0, (6, 0, 0)), (.4, (-6, 0, 0)), (1, (6, 0, 0))], "neck": [(0, (4, 0, 0)), (.4, (-4, 0, 0)), (1, (4, 0, 0))]} | {"leg_" + n: [(0, (35, 0, 0)), (1, (35, 0, 0))] for n, _, _ in legs})
    fold = {"wing_l": [(0, (0, 62, 30)), (2, (0, 66, 34)), (4, (0, 62, 30))], "wing_r": [(0, (0, -62, -30)), (2, (0, -66, -34)), (4, (0, -62, -30))]}
    o.anim("idle", fold | {"neck": [(0, Z), (1, (4, 12, 0)), (2, Z), (3, (4, -12, 0)), (4, Z)], "tail": [(0, (0, 12, 0)), (2, (0, -12, 0)), (4, (0, 12, 0))]})
    wk = {"leg_" + n: sw(22 if (q > 0) == (z > 0) else -22, .5) for n, q, z in legs}
    o.anim("walk", {k: [(0, v[0][1]), (1, v[0][1])] for k, v in fold.items()} | wk | {"tail": [(0, (0, 10, 0)), (.5, (0, -10, 0)), (1, (0, 10, 0))], "neck": [(0, (3, 0, 0)), (.25, (-3, 0, 0)), (.5, (3, 0, 0)), (.75, (-3, 0, 0)), (1, (3, 0, 0))]})
    o.anim("roar", {"neck": [(0, Z), (.4, (-25, 0, 0)), (.7, (15, 0, 0)), (1.6, (15, 0, 0)), (2, Z)], "jaw": [(0, Z), (.5, Z), (.7, (32, 0, 0)), (1.6, (32, 0, 0)), (1.9, Z)], "wing_l": [(0, (0, 60, 30)), (.7, (0, 0, 35)), (1.6, (0, 0, 35)), (2, (0, 60, 30))], "wing_r": [(0, (0, -60, -30)), (.7, (0, 0, -35)), (1.6, (0, 0, -35)), (2, (0, -60, -30))]})
    return shrink(o, .3) if baby else o


@model("dinosaur animal monster prehistoric", v={"trex": dict(k=0, c="moss", d="sand"), "raptor": dict(k=0, c="orange", d="cream", s=.32), "trex_red": dict(k=0, c="brick", d="wheat"), "triceratops": dict(k=1), "stegosaurus": dict(k=2), "brontosaurus": dict(k=3), "pterodactyl": dict(k=4), "ankylosaurus": dict(k=5), "egg": dict(k=6)}, limit=5000)
def dino(k, c="green", d="wheat", s=1):
    if k == 0:
        b = hull([(-1.0, 2.6, .35, .4), (-.4, 2.55, .55, .65), (.4, 2.75, .52, .62), (1.0, 3.05, .35, .45)], 9, 2).c(c).cif(d, lambda x, y, z: y < 2.4 + max(0, z) * .4)
        h = tube([(0, 3.0, .8), (0, 3.5, 1.2), (0, 3.85, 1.45)], [.42, .34, .3], 8).c(c) + hull([(-.3, 0, .3, .32), (.05, .05, .36, .34), (.45, -.02, .28, .24), (1.0, -.08, .24, .19), (1.15, -.1, .16, .12)], 8, 1).at(0, 4.0, 1.6).c(c) + eyes(.3, 4.18, 1.9, .06, "yellow") + eyes(.33, 4.18, 1.93, .035) + cone(.035, .13, 4).rx(180).at(.2, 3.84, 1.95).rep(7, -.008, 0, .11).mx().c("white") + ico(.03, 0).at(.1, 4.02, 2.72).mx().c("black")
        jaw = hull([(0, 0, .26, .12), (.6, -.02, .2, .09), (.95, 0, .12, .07)], 7, 1).at(0, 3.66, 1.65).c(d) + cone(.03, .1, 4).at(.17, 3.72, 2.0).rep(5, -.008, 0, .12).mx().c("white") + box(.2, .04, .6, .01).at(0, 3.74, 2.0).c("red_dark")
        t = tube([(0, 2.6, -.8), (0, 2.5, -1.7), (0, 2.45, -2.7), (0, 2.7, -3.7)], [.42, .3, .17, .03], 8).c(c)
        t = patch(t, "olive" if c == "moss" else "wood_dark", 3, 4, .25)
        b = patch(b, "olive" if c == "moss" else "wood_dark", 3, 4, .25, lambda x, y, z: y > 2.75)
        lg = tube([(0, 2.4, 0), (.05, 1.5, .4), (.02, .7, -.15), (.02, .15, .1)], [.42, .3, .15, .15], 8).c(c) + box(.36, .16, .55, .05).at(.02, 0, .2).c(c) + cone(.05, .2, 4).rx(100).cen(3, .12).at(.02, .08, .45).c("bone")
        o = Obj().node("body", b, (0, 2.5, 0)).node("head", h, (0, 3.1, .85), "body").node("jaw", jaw, (0, 3.72, 1.7), "head").node("tail", t, (0, 2.6, -.9), "body")
        arm = tube([(.42, 2.75, .85), (.5, 2.45, 1.1), (.46, 2.4, 1.35)], [.11, .08, .06], 6).c(c) + cone(.03, .12, 4).rx(110).cen(2, .07).at(.46, 2.4, 1.36).c("bone")
        o.node("arms", arm.mx(), (0, 2.75, .85), "body")
        for n, q in (("l", 1), ("r", -1)):
            o.node("leg_" + n, (lg if q > 0 else lg.flip("x")).at(q * .42, 0, -.15), (q * .42, 2.4, -.15), "body")
        wk = lambda t, a: {"leg_l": sw(a, t), "leg_r": sw(-a, t), "tail": [(0, (0, 10, 0)), (t, (0, -10, 0)), (2 * t, (0, 10, 0))], "head": [(i * t / 2, (4 if i % 2 else 0, 0, 0)) for i in range(5)], "body": [(i * t / 2, Z, (0, 0 if i % 2 else -.1, 0)) for i in range(5)]}
        o.anim("walk", wk(.5, 24)).anim("run", wk(.25, 38)).anim("idle", {"tail": [(0, (0, 10, 0)), (1.5, (0, -10, 0)), (3, (0, 10, 0))], "head": [(0, Z), (.8, (0, 12, 0)), (1.5, Z), (2.2, (0, -12, 0)), (3, Z)]})
        o.anim("bite", {"head": [(0, Z), (.25, (-20, 0, 0)), (.4, (30, 0, 0)), (.8, Z)], "jaw": [(0, Z), (.25, (35, 0, 0)), (.4, Z), (.8, Z)], "body": [(0, Z), (.25, (-6, 0, 0)), (.4, (12, 0, 0)), (.8, Z)]})
        return shrink(o, s) if s != 1 else o
    if k == 4:
        b = hull([(-.4, 0, .06, .06), (-.2, 0, .16, .15), (.2, 0, .17, .16), (.4, .05, .08, .09)], 8).at(0, .6, 0).c("wood") + tube([(.1, .5, -.3), (.12, .4, -.6)], [.04, .02], 5).mx().c("wood")
        h = tube([(0, .65, .35), (0, .85, .6)], [.08, .07], 6).c("wood") + ico(.12, 1).sc(.8, .9, 1.2).at(0, .92, .68).c("wood") + cone(.06, .55, 5).rx(98).at(0, .9, .75).c("amber") + tube([(0, .98, .62), (0, 1.12, .4), (0, 1.18, .15)], [.05, .04, .01], 5).c("red") + eyes(.085, .95, .74, .022, "yellow")
        w = batwing(1.5, 1.0, "wood_light", "wood", .025)
        o = Obj().node("body", b, (0, .6, 0)).node("head", h, (0, .65, .35), "body").node("wing_l", w.at(.1, .66, .05), (.1, .66, .05), "body").node("wing_r", w.flip("x").at(-.1, .66, .05), (-.1, .66, .05), "body")
        return flap(o, 30, .8, bob=.12).anim("glide", {"wing_l": [(0, (0, 0, 5)), (1, (0, 0, 9)), (2, (0, 0, 5))], "wing_r": [(0, (0, 0, -5)), (1, (0, 0, -9)), (2, (0, 0, -5))]})
    if k == 6:
        e = tube([(0, y, 0) for y in (0, .08, .25, .42, .55, .6)], [.1, .19, .24, .19, .09, .01], 11).c("cream")
        return patch(e, "teal", 4, 16, .3) + torus(.3, .09, 12, 5).at(0, .05, 0).jit(.02, 1).c("straw")
    L = lambda h, r, c: tube([(0, h, 0), (.03, h * .5, .04), (0, h * .1, 0)], [r * 1.35, r, r * .85], 7).c(c) + cyl(r * 1.05, h * .12, 7).c("charcoal")
    if k == 1:
        c = "olive"
        b = hull([(-1.4, 1.3, .25, .3), (-1.0, 1.35, .65, .65), (0, 1.4, .8, .8), (.8, 1.35, .65, .65), (1.1, 1.35, .45, .45)], 10).c(c).cif("wheat", lambda x, y, z: y < 1.0)
        fr = [(math.cos(a) * (.95 + (.1 if i % 2 else 0)), math.sin(a) * (.95 + (.1 if i % 2 else 0))) for i, a in enumerate(np.linspace(-.5, math.pi + .5, 13))]
        h = extrude(fr, .14, .04).rx(-28).at(0, 1.6, 1.15).c("orange") + extrude([(x * .75, y * .75) for x, y in fr], .18, .04).rx(-28).at(0, 1.6, 1.17).c(c) + hull([(-.2, 0, .4, .42), (.2, 0, .38, .38), (.7, -.15, .24, .26), (1.0, -.3, .1, .14)], 8, 1).at(0, 1.45, 1.3).c(c) + cone(.15, .3, 5).rx(150).at(0, 1.25, 2.3).c("bone") + tube([(.25, 1.75, 1.55), (.32, 2.1, 2.0), (.32, 2.2, 2.5)], [.12, .08, .01], 6).mx().c("bone") + cone(.09, .3, 5).rx(20).at(0, 1.55, 2.1).c("bone") + eyes(.34, 1.55, 1.7, .05)
        return quad(b, h, (0, 1.4, 1.0), L(.95, .2, c), .45, (.75, -.85), .95, tube([(0, 1.35, -1.25), (0, 1.0, -1.9), (0, .8, -2.6)], [.28, .15, .02], 7).c(c), (0, 1.35, -1.25), .5, 20)
    if k == 2:
        c = "teal"
        b = hull([(-1.4, 1.5, .25, .3), (-.9, 1.7, .55, .65), (0, 1.75, .65, .8), (.8, 1.35, .45, .55), (1.2, 1.05, .25, .3)], 10).c(c).cif("mint", lambda x, y, z: y < 1.15)
        pl = extrude([(-.12, 0), (.12, 0), (.28, .3), (0, .7), (-.28, .3)], .08, .02).ry(90)
        b += sum(pl.sc(1, q, q).at(.1 * (-1) ** i, y, z) for i, (z, y, q) in enumerate(((1.0, 1.35, .5), (.65, 1.75, .75), (.25, 2.2, 1), (-.2, 2.45, 1.1), (-.65, 2.35, 1), (-1.05, 2.0, .8)))).c("orange")
        h = tube([(0, 1.1, 1.05), (0, .95, 1.5)], [.24, .17], 7).c(c) + hull([(-.1, 0, .16, .16), (.15, 0, .15, .14), (.4, -.04, .08, .08)], 7, 1).at(0, .95, 1.6).c(c) + eyes(.14, 1.0, 1.75, .03)
        t = tube([(0, 1.55, -1.3), (0, 1.2, -2.0), (0, 1.0, -2.8)], [.28, .16, .03], 7).c(c) + tube([(0, 1.05, -2.55), (.4, 1.35, -2.8)], [.06, .005], 5).mx().c("bone") + tube([(0, 1.05, -2.3), (.4, 1.4, -2.5)], [.06, .005], 5).mx().c("bone") + sum(pl.sc(1, q, q).at(0, y, z) for z, y, q in ((-1.5, 1.65, .55), (-1.9, 1.35, .4))).c("orange")
        return quad(b, h, (0, 1.1, 1.05), L(1.1, .17, c), .38, (.6, -.75), 1.1, t, (0, 1.55, -1.3), .5, 20)
    if k == 3:
        c = "slate"
        b = hull([(-2.2, 3.0, .4, .45), (-1.5, 3.1, 1.0, 1.05), (0, 3.2, 1.25, 1.3), (1.4, 3.3, .95, 1.0), (2.0, 3.6, .55, .6)], 10).c(c).cif("lightgray", lambda x, y, z: y < 2.55)
        h = tube([(0, 3.5, 1.8), (0, 4.6, 3.0), (0, 6.2, 3.7), (0, 7.4, 4.0)], [.6, .4, .28, .24], 8).c(c) + hull([(-.2, 0, .22, .24), (.1, .02, .28, .27), (.5, -.06, .2, .17), (.7, -.08, .12, .1)], 8, 1).at(0, 7.5, 4.1).c(c) + eyes(.25, 7.6, 4.3, .05)
        return quad(b, h, (0, 3.5, 1.7), L(2.3, .36, c), .65, (1.2, -1.3), 2.3, tube([(0, 3.1, -2.1), (0, 2.3, -3.4), (0, 1.5, -4.8), (0, 1.4, -6.4)], [.45, .3, .15, .03], 8).c(c), (0, 3.1, -2.1), .8, 15)
    c = "wood"
    b = hull([(-1.2, .85, .3, .25), (-.8, .9, .8, .42), (0, .95, .95, .48), (.7, .9, .75, .42), (1.0, .85, .4, .3)], 10).c(c).cif("wood_dark", lambda x, y, z: y > 1.0) + sum(cone(.09, .22, 5).at(x, 1.3 - abs(x) * .35, z) for x in (-.5, 0, .5) for z in (-.7, -.25, .2, .6)).c("bone") + sum(cone(.09, .3, 5).rz(-85).at(.85 - abs(z) * .2, .95, z) for z in (-.6, -.1, .4)).mx().c("bone")
    h = hull([(-.1, 0, .32, .26), (.2, 0, .3, .24), (.5, -.06, .18, .16)], 8, 1).at(0, .85, 1.1).c(c) + eyes(.26, .95, 1.35, .035) + cone(.07, .22, 4).rz(-60).at(.26, 1.05, 1.1).mx().c("bone")
    return quad(b, h, (0, .88, .95), L(.6, .16, c), .55, (.55, -.7), .6, tube([(0, .85, -1.1), (0, .7, -1.9), (0, .65, -2.4)], [.24, .12, .1], 7).c(c) + ico(.32, 1).sc(1.2, .7, 1).at(0, .65, -2.6).c("bone"), (0, .85, -1.1), .45, 20)


@model("bug insect animal small", v={"bee": dict(k=0), "wasp": dict(k=0, w=1), "butterfly_blue": dict(k=1, c="blue"), "butterfly_orange": dict(k=1, c="orange"), "butterfly_pink": dict(k=1, c="hotpink"), "moth": dict(k=1, c="wood_light"), "ladybug": dict(k=2), "beetle": dict(k=3), "ant": dict(k=4, c="maroon"), "ant_black": dict(k=4, c="black"), "spider": dict(k=5, c="black"), "tarantula": dict(k=5, c="wood_dark"), "scorpion": dict(k=6), "snail": dict(k=7), "caterpillar": dict(k=8), "dragonfly": dict(k=9), "worm": dict(k=10), "snake": dict(k=11, c="green"), "cobra": dict(k=11, c="wood", h=1), "firefly": dict(k=12), "mantis": dict(k=13)}, limit=3500)
def bug(k, c="black", w=0, h=0):
    """Built 10x size, then shrunk."""
    def legs(o, xs, y, reach, c, r=.03, t=.2):
        tr = {}
        for i, z in enumerate(xs):
            for q, n in ((1, "l"), (-1, "r")):
                m = tube([(0, y, 0), (reach * .55, y * 1.5, (z) * .5), (reach, 0, z * 1.1)], [r, r * .8, r * .3], 5)
                o.node(f"leg_{n}{i}", (m if q > 0 else m.flip("x")).at(0, 0, z * .5).c(c), (0, y, z * .5), "body")
                f = 1 if (i % 2 == 0) == (q > 0) else -1
                tr[f"leg_{n}{i}"] = [(0, (0, 14 * f, 0)), (t, (0, -14 * f, 0)), (2 * t, (0, 14 * f, 0))]
        return o.anim("walk", tr)
    if k in (0, 12):
        ff = k == 12
        b = ico(.2, 1).sc(.9, .9, 1.4 if not w else 1.7).at(0, .5, -.12).c("yellow" if not ff else "charcoal")
        b = b.cif("black", lambda x, y, z: math.sin(z * (22 if not w else 26)) > .1) if not ff else b.cif("glow_yellow", lambda x, y, z: z < -.18)
        b += ico(.16, 1).at(0, .53, .2).c("amber" if not ff else "wood_dark") + ico(.12, 1).at(0, .53, .38).c("black") + eyes(.07, .56, .46, .035, "white" if not ff else "red") + rod((.04, .63, .44), (.09, .75, .52), .01, 4).mx().c("black") + cone(.03, .12, 5).rx(-90).at(0, .5, -.38 - w * .05).c("black") + rod((.07, .42, .15), (.12, .3, .1), .012, 4).rep(3, 0, 0, -.1).mx().c("black")
        wg = extrude(arc2(.13, 0, 360, 8, 0, 0, .26)[:-1], .012).rx(90).ry(-65).at(.26, .68, .05).c("glass" if not ff else "glass_amber")
        o = Obj().node("body", b, (0, .5, 0)).node("wing_l", wg, (.05, .66, .1), "body").node("wing_r", wg.flip("x"), (-.05, .66, .1), "body")
        return shrink(flap(o, 35, .1, bob=.02), .12)
    if k == 1:
        d = "black"
        up = extrude([(0, 0), (.15, .4), (.5, .6), (.62, .4), (.45, .1), (0, -.05)], .015)
        lo = extrude([(0, 0), (.4, .05), (.42, -.25), (.22, -.42), (.05, -.2)], .015)
        wg = up.c(d) + up.sc(.8, .8, 1.4).at(.04, .03, 0).c(c) + lo.c(d) + lo.sc(.75, .75, 1.4).at(.04, -.02, 0).c(c) + ico(.04, 0).sc(1, 1, .4).at(.45, .4, 0).c("white")
        wg = wg.rx(90).flip("z").at(.03, .5, 0)
        o = Obj().node("body", tube([(0, .5, -.35), (0, .5, 0), (0, .52, .2)], [.02, .045, .04], 6).c("wood_dark") + ico(.055, 1).at(0, .53, .25).c("wood_dark") + tube([(.02, .56, .28), (.1, .68, .42)], [.008, .008], 4).mx().c("black") + ico(.016, 0).at(.1, .68, .42).mx().c("black"), (0, .5, 0)).node("wing_l", wg, (.03, .5, 0), "body").node("wing_r", wg.flip("x"), (-.03, .5, 0), "body")
        return shrink(flap(o, 60, .3, bob=.08), .12)
    if k == 2:
        sh = dome(.3, 10, 4, .24).at(0, .12, -.02).c("red")
        sh = sh + sum(ico(.05, 1).sc(1, .4, 1).at(x, y, z) for x, y, z in ((.14, .32, .08), (.18, .27, -.12), (.07, .33, -.17), (-.14, .32, .08), (-.18, .27, -.12), (-.07, .33, -.17))).c("black") + box(.015, .02, .5).at(0, .345, -.03).c("black")
        o = Obj().node("body", sh + cyl(.29, .05, 10).at(0, .08, -.02).c("black") + ico(.13, 1).at(0, .16, .28).c("black") + eyes(.07, .22, .36, .03, "white") + rod((.04, .26, .34), (.1, .36, .44), .01, 4).mx().c("black"), (0, .12, 0))
        return shrink(legs(o, (.25, 0, -.25), .12, .4, "black", .022), .1)
    if k == 3:
        o = Obj().node("body", ico(.28, 1).sc(.85, .6, 1.3).at(0, .22, -.1).c("blue_dark") + box(.012, .02, .55).at(0, .375, -.12).c("black") + ico(.2, 1).sc(1, .7, .7).at(0, .22, .28).c("navy") + tube([(0, .25, .4), (0, .36, .62), (0, .56, .7)], [.05, .035, .01], 5).c("navy") + tube([(0, .33, .3), (0, .5, .45), (0, .62, .62)], [.04, .03, .008], 5).c("navy") + eyes(.12, .24, .4, .025, "red"), (0, .2, 0))
        return shrink(legs(o, (.35, 0, -.35), .18, .48, "black", .03), .12)
    if k == 4:
        o = Obj().node("body", ico(.17, 1).sc(.9, .85, 1.35).at(0, .26, -.32).c(c) + ico(.1, 1).sc(.8, .8, 1.3).at(0, .24, 0).c(c) + ico(.13, 1).at(0, .27, .24).c(c) + tube([(.05, .34, .32), (.12, .45, .4), (.12, .42, .56)], [.012, .01, .008], 4).mx().c(c) + eyes(.09, .3, .31, .022, "white" if c == "black" else "black") + cone(.02, .09, 4).rx(90).rz(0).at(.04, .22, .34).mx().c(c), (0, .24, 0))
        return shrink(legs(o, (.35, 0, -.35), .24, .42, c, .022, .12), .05)
    if k == 5:
        t = c != "black"
        o = Obj().node("body", ico(.28, 1).sc(1, .9, 1.15).jit(.01 if t else 0, 1).at(0, .36, -.32).c(c) + ico(.17, 1).sc(1, .75, 1.1).at(0, .3, .1).c(c) + sum(ico(r, 0).at(x, y, .28) for x, y, r in ((.05, .36, .03), (-.05, .36, .03), (.1, .33, .02), (-.1, .33, .02))).c("red") + cone(.025, .1, 4).rx(160).at(.05, .26, .27).mx().c("red_dark") + (extrude([(-.06, .1), (.06, .1), (.015, 0), (.06, -.1), (-.06, -.1), (-.015, 0)], .02).rx(-90).at(0, .6, -.34).c("red") if not t else ico(.12, 1).sc(1, .3, 1).at(0, .6, -.34).c("orange")), (0, .3, 0))
        return shrink(legs(o, (.6, .22, -.2, -.6), .3, .75, c, .035 if not t else .055, .15), .1 if t else .05)
    if k == 6:
        c = "leather"
        tl = tube([(0, .2, -.35), (0, .3, -.6), (0, .6, -.75), (0, .88, -.6), (0, .95, -.35)], [.1, .085, .075, .065, .05], 7).c(c) + ico(.08, 1).at(0, .95, -.3).c("wood_dark") + cone(.035, .14, 5).rx(135).at(0, .93, -.24).c("black")
        cl = tube([(.12, .2, .3), (.38, .22, .42), (.34, .22, .68)], [.045, .04, .05], 6).c(c) + (extrude(arc2(.13, 200, -20, 7) + arc2(.065, 0, 150, 5, .015, .035), .08, .02)).rx(80).at(.32, .22, .78).c("wood_dark")
        o = Obj().node("body", hull([(-.4, .2, .08, .07), (-.2, .2, .18, .12), (.2, .2, .18, .12), (.36, .2, .1, .08)], 8).c(c) + eyes(.05, .29, .3, .025), (0, .2, 0)).node("tail", tl, (0, .2, -.35), "body").node("claw_l", cl, (.12, .2, .3), "body").node("claw_r", cl.flip("x"), (-.12, .2, .3), "body")
        legs(o, (.4, .13, -.13, -.4), .2, .5, c, .028, .13)
        return shrink(o.anim("attack", {"tail": [(0, Z), (.2, (-20, 0, 0)), (.32, (50, 0, 0)), (.6, Z)], "claw_l": [(0, Z), (.2, (0, 20, 0)), (.35, (0, -20, 0)), (.6, Z)], "claw_r": [(0, Z), (.2, (0, -20, 0)), (.35, (0, 20, 0)), (.6, Z)]}), .12)
    if k == 7:
        sp = tube([(0, .42 + math.sin(q) * r, -.1 + math.cos(q) * r) for q, r in ((a, .26 - a * .02) for a in np.linspace(-1.2, 11, 26))], [.13 - i * .0035 for i in range(26)], 6).c("wood")
        return shrink(Obj().node("body", tube([(0, .05, -.6), (0, .08, -.2), (0, .1, .3), (0, .3, .5)], [.03, .1, .11, .1], 8).c("sand") + tube([(.05, .36, .54), (.1, .58, .62)], [.025, .02], 5).mx().c("sand") + eyes(.1, .61, .63, .035) + sp, Z).anim("walk", {"body": [(0, Z, Z), (.6, Z, (0, 0, .06)), (1.2, Z, Z)]}), .1)
    if k in (8, 10):
        n = 7
        o = Obj()
        tr = {}
        for i in range(n):
            z = .5 - i * .17
            m = ico(.13 if k == 8 else .085, 1).at(0, .13 if k == 8 else .085, z).c(("lime" if i % 2 else "green") if k == 8 else ("pink" if i != 2 else "rose"))
            if k == 8:
                m += (cyl(.025, .06, 5).at(.06, 0, z)).mx().c("wood_dark")
                if i == 0:
                    m += eyes(.055, .18, z + .11, .03) + rod((.04, .24, z + .03), (.08, .36, z + .06), .012, 4).mx().c("black") + ico(.02, 0).at(.08, .37, z + .06).mx().c("yellow")
            o.node(f"seg_{i}", m, (0, 0, z))
            a = .07
            tr[f"seg_{i}"] = [(j * .15, Z, (0, a * max(0, math.sin((j / 8) * math.tau - i * .8)), 0)) for j in range(9)]
        return shrink(o.anim("walk", tr), .08)
    if k == 9:
        b = tube([(0, .5, -.7), (0, .5, 0), (0, .52, .15)], [.02, .035, .07], 6).c("cyan") + ico(.09, 1).at(0, .53, .22).c("teal") + ico(.055, 1).at(.055, .56, .27).mx().c("red")
        wg = extrude([(0, -.03), (.65, -.05), (.7, .02), (.6, .07), (0, .03)], .01).rx(90).at(.02, .56, .08) + extrude([(0, -.03), (.55, -.05), (.6, .02), (.5, .08), (0, .03)], .01).rx(90).at(.02, .56, -.08)
        o = Obj().node("body", b, (0, .5, 0)).node("wing_l", wg.c("glass_blue"), (.02, .56, 0), "body").node("wing_r", wg.flip("x").c("glass_blue"), (-.02, .56, 0), "body")
        return shrink(flap(o, 20, .08, bob=.02), .1)
    if k == 11:
        n = 9
        o = Obj()
        tr = {}
        for i in range(n):
            f = lambda j: (.16 * math.sin(j * .9), .075, .55 - j * .2)
            r = lambda j: .075 * (1 - max(0, j - 4) / 5.6)
            m = tube([f(i), f(i + .5), f(i + 1)], [r(i), r(i + .5), r(i + 1)], 7).c(c).cif("yellow" if c == "green" else "wheat", lambda x, y, z: y < .03)
            if i % 2:
                m = m.cif("leaf_dark" if c == "green" else "wood_dark", lambda x, y, z: y > .07)
            o.node(f"seg_{i}", m, f(i), f"seg_{i - 1}" if i else None)
            tr[f"seg_{i}"] = [(j * .15, (0, (14 if i else 6) * math.sin(j / 8 * math.tau - i * .9), 0)) for j in range(9)]
        x, y, z = .0, .075, .55
        hd = (tube([(0, .075, .5), (0, .3, .62), (0, .52, .58)], [.075, .07, .07], 7).c(c) + extrude([(-.02, -.22), (.02, -.22), (.2, .02), (.12, .16), (-.12, .16), (-.2, .02)], .05, .015).at(0, .48, .58).c(c) + extrude([(-.02, -.18), (.02, -.18), (.12, .02), (-.12, .02)], .06).at(0, .46, .585).c("wheat")) if h else Mesh()
        dy, dz = (.5, .08) if h else (0, 0)
        hd += hull([(-.05, 0, .07, .06), (.08, .01, .1, .065), (.22, 0, .05, .035)], 7, 1).at(0, .085 + dy, .58 + dz).c(c) + eyes(.07, .12 + dy, .7 + dz, .018, "red" if h else "black") + (rod((0, .075, .78), (0, .075, .88), .008, 3) + rod((0, .075, .88), (.03, .075, .93), .006, 3).mx()).at(0, dy, dz).c("red")
        o.node("head", hd, (0, .075, .55), "seg_0")
        return o.anim("walk", tr).anim("attack", {"head": [(0, Z, Z), (.2, (-15, 0, 0), (0, .05, -.08)), (.32, (10, 0, 0), (0, .05, .25)), (.6, Z, Z)]})
    c = "lime"
    b = tube([(0, .4, -.6), (0, .45, -.1), (0, .75, .2)], [.05, .1, .05], 7).c(c) + extrude(arc2(.09, 0, 360, 8, 0, 0, .38)[:-1], .03).rx(90).rx(-6).at(0, .5, -.35).c("leaf") + extrude(ngon(3, .12, 30), .1, .02).at(0, .84, .25).c(c) + eyes(.1, .89, .27, .045, "yellow") + tube([(.03, .92, .28), (.12, 1.1, .4)], [.01, .006], 4).mx().c(c)
    ar = tube([(.05, .7, .18), (.14, .5, .4), (.12, .85, .5), (.1, .62, .62)], [.035, .04, .035, .008], 5).c(c)
    o = Obj().node("body", b, (0, .4, 0)).node("arm_l", ar, (.05, .7, .18), "body").node("arm_r", ar.flip("x"), (-.05, .7, .18), "body")
    legs(o, (.15, -.5), .42, .42, c, .02, .25)
    return shrink(o.anim("attack", {"arm_l": [(0, Z), (.2, (-30, 0, 0)), (.28, (45, 0, 0)), (.5, Z)], "arm_r": [(0, Z), (.2, (-30, 0, 0)), (.28, (45, 0, 0)), (.5, Z)]}), .1)


@model("monster enemy boss fantasy rpg", v={"bat": dict(k=0, c="purple"), "bat_vampire": dict(k=0, c="black"), "beholder": dict(k=1), "mimic": dict(k=2), "plant": dict(k=3), "mushroom": dict(k=4, c="red"), "mushroom_purple": dict(k=4, c="purple"), "wisp_fire": dict(k=5, c="glow_orange", d="glow_yellow"), "wisp_ice": dict(k=5, c="glow_cyan", d="glow_white"), "wisp_dark": dict(k=5, c="purple", d="black"), "treant": dict(k=6), "hydra": dict(k=7), "griffin": dict(k=8), "cerberus": dict(k=9), "sandworm": dict(k=10), "kraken": dict(k=11), "imp": dict(k=12), "gargoyle": dict(k=12, c="stone"), "phoenix": dict(k=13), "eyeball": dict(k=14), "cube": dict(k=15), "hand": dict(k=16), "crystal_elemental": dict(k=17), "book": dict(k=18)}, limit=6000)
def beast(k, c="red", d="black"):
    if k == 0:
        b = ico(.2, 1).at(0, .5, 0).c(c) + cone(.07, .2, 4).at(.11, .64, 0).mx().c(c) + cone(.04, .12, 4).at(.11, .66, .02).mx().c("pink") + eyes(.08, .55, .17, .035, "glow_yellow" if c != "black" else "glow_red") + cone(.018, .07, 4).rx(180).at(.04, .46, .19).mx().c("white") + box(.03, .07, .03).at(.06, .27, 0).mx().c("black")
        w = batwing(.75, .7, "charcoal" if c == "black" else "violet", c, .02)
        o = Obj().node("body", b, (0, .5, 0)).node("wing_l", w.at(.15, .54, 0), (.15, .54, 0), "body").node("wing_r", w.flip("x").at(-.15, .54, 0), (-.15, .54, 0), "body")
        return flap(o, 45, .3, bob=.08)
    if k in (1, 14):
        e = k == 14
        b = ico(.5, 2).c("white" if e else "maroon").at(0, 1.1, 0) + (cyl(.24, .05, 14).rx(90).at(0, 1.1, .455).c("red" if e else "white") + cyl(.12, .07, 12).rx(90).at(0, 1.1, .455).c("black") + ico(.04, 0).at(.07, 1.18, .53).c("white"))
        if e:
            b += tube([(0, 1.1, -.45), (.05, 1.0, -.8), (-.05, 1.1, -1.1)], [.12, .08, .02], 6).c("red_dark") + sum(tube([(math.sin(a) * .3, 1.1 + math.cos(a) * .3, .4), (math.sin(a) * .42, 1.1 + math.cos(a) * .42, .26), (math.sin(a + .2) * .5, 1.1 + math.cos(a + .2) * .5, .02)], .012, 3) for a in np.linspace(0, 5.5, 6)).c("red")
            return Obj().node("body", b, (0, 1.1, 0)).anim("fly", {"body": [(0, Z, Z), (1, (0, 12, 0), (0, .15, 0)), (2, Z, Z), (3, (0, -12, 0), (0, .15, 0)), (4, Z, Z)]})
        b += box(.5, .1, .1, .03).at(0, .76, .36).c("black") + cone(.03, .09, 4).rx(180).cen(6, .075).at(0, .86, .42).c("white") + cone(.03, .08, 4).cen(5, .075).at(0, .74, .41).c("white") + b.stud(cone(.03, .08, 4), 26, 2, lambda x, y, z: z < .1).c("red_dark")
        o = Obj().node("body", b, (0, 1.1, 0))
        tr = {"body": [(0, Z, Z), (1, Z, (0, .15, 0)), (2, Z, Z)]}
        for i in range(8):
            a = math.radians(-105 + i * 30)
            x, z = math.sin(a) * .3, -.12 + (i % 2) * .22
            y = 1.1 + math.cos(a) * .42
            top = (math.sin(a) * .8, 1.15 + max(.05, math.cos(a)) * .85, z + .15)
            o.node(f"stalk_{i}", tube([(x, y, z), ((x + top[0]) / 2 + .05, (y + top[1]) / 2, z), top], [.05, .035, .03], 5).c("maroon") + ico(.085, 1).at(*top).c("white") + ico(.05, 1).at(top[0], top[1], top[2] + .055).c("glow_green") + ico(.025, 0).at(top[0], top[1], top[2] + .1).c("black"), (x, y, z), "body")
            tr[f"stalk_{i}"] = [(j * .5, (8 * math.sin(j * 1.57 + i), 0, 10 * math.cos(j * 1.57 + i))) for j in range(5)]
        return o.anim("fly", tr)
    if k == 2:
        bx = box(1.0, .5, .65).c("wood") + box(.1, .52, .68).at(.42, 0, 0).mx().c("iron") + box(.86, .04, .5).at(0, .47, 0).c("maroon") + cone(.045, .13, 4).cen(9, .1).at(0, .49, .28).c("white") + cone(.045, .13, 4).cen(5, 0, 0, .1).at(.44, .49, 0).mx().c("white") + sum(tube([(q * .3, .1, .25), (q * .45, .05, .45), (q * .35, 0, .6)], [.07, .06, .02], 5) for q in (-1, 1)).c("purple")
        tg = tube([(0, .5, .1), (0, .55, .45), (.05, .3, .7), (.12, .1, .85)], [.1, .11, .1, .03], 6).sc(1.3, 1, 1).c("hotpink")
        ld = extrude(arc2(.325, 0, 180, 8, 0, 0, .3), 1.0).ry(90).at(0, .5, 0).c("wood") + (extrude(arc2(.34, 0, 180, 8, 0, 0, .315), .1).ry(90).at(.42, .5, 0)).mx().c("iron") + cone(.045, .14, 4).rx(180).cen(9, .1).at(0, .52, .28).c("white") + eyes(.2, .72, .28, .1, "glow_yellow") + ico(.045, 1).sc(.6, 1.3, .6).at(.2, .72, .37).mx().c("black")
        return Obj(bx).node("tongue", tg, (0, .5, .1)).node("lid", ld, (0, .5, -.32)).anim("idle", {"lid": [(0, (-25, 0, 0)), (.6, (-32, 0, 0)), (1.2, (-25, 0, 0))], "tongue": [(0, (0, 10, 0)), (.6, (0, -10, 0)), (1.2, (0, 10, 0))]}).anim("bite", {"lid": [(0, (-25, 0, 0)), (.2, (-65, 0, 0)), (.32, Z), (.7, (-25, 0, 0))]}).anim("hide", {"lid": [(0, Z), (1, Z)], "tongue": [(0, (0, 0, 0), (0, -.1, -.6)), (1, (0, 0, 0), (0, -.1, -.6))]})
    if k == 3:
        st = tube([(0, 0, 0), (.12, .4, -.1), (-.02, .85, -.12), (0, 1.15, .05)], [.09, .075, .065, .09], 7).c("leaf") + sum((extrude([(0, 0), (.16, .25), (.08, .62), (0, .75), (-.08, .62), (-.16, .25)], .03, .01).rx(68).at(0, .05, .05)).ry(a) for a in range(0, 360, 60)).c("leaf_dark")
        up = dome(.36, 11, 3, .3).c("hotpink").cif("white", lambda x, y, z: math.sin(x * 14) * math.cos(z * 14) > .72)
        up += cone(.04, .13, 4).rx(180).at(0, .02, .31).rad(9, 220, -110).c("white")
        lw = dome(.34, 11, 3, .24).rx(180).at(0, 0, 0).c("hotpink") + cyl(.3, .02, 11).c("maroon") + cone(.04, .13, 4).at(0, 0, .29).rad(9, 220, -90).c("white")
        o = Obj().node("body", st, Z).node("jaw_top", up.rx(-25).at(0, 1.3, .2), (0, 1.28, -.1), "body").node("jaw_bottom", lw.rx(12).at(0, 1.26, .2), (0, 1.26, -.1), "body")
        return o.anim("idle", {"body": [(0, (0, 0, 4)), (1, (0, 0, -4)), (2, (0, 0, 4))], "jaw_top": [(0, Z), (1, (-10, 0, 0)), (2, Z)]}).anim("bite", {"jaw_top": [(0, Z), (.2, (-35, 0, 0)), (.32, (28, 0, 0)), (.7, Z)], "jaw_bottom": [(0, Z), (.2, (25, 0, 0)), (.32, (-8, 0, 0)), (.7, Z)], "body": [(0, Z), (.2, (-12, 0, 0)), (.32, (25, 0, 0)), (.7, Z)]})
    if k == 4:
        b = lathe([(.2, .1), (.24, .25), (.18, .55), (.15, .6)], 10).c("cream") + lathe([(.15, .58), (.46, .52), (.5, .6), (.38, .85), (.15, 1.0), (0, 1.02)], 12).c(c) + sum(ico(.08, 1).sc(1, .5, 1).rx(q).ry(a).at(math.sin(math.radians(a)) * r, y, math.cos(math.radians(a)) * r) for a, r, y, q in ((20, .4, .8, 45), (100, .38, .82, 45), (190, .4, .8, 45), (280, .38, .82, 45), (60, .16, .98, 15))).c("white") + eyes(.08, .42, .18, .035) + box(.1, .02, .02).at(0, .32, .21).c("black") + extrude([(-.05, 0), (.05, -.03), (.05, 0), (-.05, .03)], .02).at(.085, .48, .185).mx().c("wood_dark")
        o = Obj().node("body", b, (0, .1, 0)).node("leg_l", ico(.1, 1).sc(1, .7, 1.4).at(.12, .06, .03).c("wood"), (.12, .12, 0)).node("leg_r", ico(.1, 1).sc(1, .7, 1.4).at(-.12, .06, .03).c("wood"), (-.12, .12, 0))
        return o.anim("walk", {"leg_l": sw(30, .25), "leg_r": sw(-30, .25), "body": [(0, (0, 0, 7)), (.25, (0, 0, -7)), (.5, (0, 0, 7))]}).anim("idle", {"body": [(0, Z), (1, (3, 0, 0)), (2, Z)]})
    if k == 5:
        b = tube([(0, .55, 0), (0, .75, 0), (.03, 1.05, -.05), (-.03, 1.3, -.12), (.04, 1.55, -.25)], [.17, .25, .19, .1, .01], 9).c(c) + ico(.17, 1).at(0, .76, .08).c(d) + eyes(.07, .8, .22, .035, "black" if d != "black" else "glow_red") + sum(tube([(math.sin(a) * .2, .7, math.cos(a) * .2), (math.sin(a) * .3, .9, math.cos(a) * .3), (math.sin(a) * .26, 1.1, math.cos(a) * .26 - .05)], [.05, .04, .005], 5) for a in (.8, 2.2, 4.0, 5.4)).c(c)
        o = Obj().node("body", b, (0, .75, 0)).node("orbs", (ico(.045, 0).at(.42, .75, 0)).rad(3).c(d if d != "black" else "glow_purple"), (0, .75, 0), "body")
        return o.anim("fly", {"body": [(0, Z, Z), (.7, (0, 8, 4), (0, .14, 0)), (1.4, Z, Z)], "orbs": [(i * .35, (0, 90 * i, 0)) for i in range(5)]})
    if k == 6:
        bk = "bark"
        b = tube([(0, 1.0, 0), (0, 1.6, .02), (0, 2.4, 0), (0, 2.9, -.05)], [.36, .45, .42, .34], 9).jit(.03, 2).c(bk) + sum(ico(r, 1).jit(.05, i).at(x, y, z) for i, (x, y, z, r) in enumerate(((0, 3.5, -.1, .75), (.6, 3.2, 0, .5), (-.6, 3.25, -.05, .52), (.1, 3.3, .45, .4)))).c("leaf") + eyes(.15, 2.45, .4, .07, "glow_yellow") + box(.36, .1, .1).at(0, 2.1, .4).c("black") + cone(.06, .3, 5).rx(95).at(0, 2.3, .4).c(bk) + (extrude([(-.1, .03), (.1, -.03), (.1, .03), (-.1, .09)], .06).at(.16, 2.56, .42)).mx().c("wood_dark") + sum(cone(.05, .25, 4).rx(165).at(x, 2.05, .42) for x in (-.12, 0, .12)).c("moss")
        o = Obj().node("torso", b, (0, 1.2, 0))
        for q, n in ((1, "l"), (-1, "r")):
            f = (lambda m: m) if q > 0 else (lambda m: m.flip("x"))
            o.node(f"arm_{n}", f(tube([(.4, 2.5, 0), (.85, 2.0, .1), (.95, 1.3, .25)], [.18, .13, .15], 7).jit(.015, 3).c(bk) + sum(tube([(.95, 1.3, .25), (.95 + x, 1.05, .35 + z), (.95 + x * 1.3, .85, .45 + z)], [.06, .045, .01], 5) for x, z in ((-.12, .05), (.02, .12), (.14, 0))).c(bk) + ico(.2, 1).at(.62, 2.45, 0).jit(.02, 1).c("leaf")), (q * .4, 2.5, 0), "torso")
            o.node(f"leg_{n}", f(tube([(.2, 1.25, 0), (.3, .6, .08), (.28, .1, 0)], [.24, .18, .2], 7).jit(.012, 4).c(bk) + sum(tube([(.28, .1, 0), (.28 + math.sin(a) * .35, .04, math.cos(a) * .35)], [.1, .02], 5) for a in (-.6, .3, 1.3, 3)).c(bk)), (q * .2, 1.25, 0))
        return o.anim("walk", {"leg_l": sw(20, .7), "leg_r": sw(-20, .7), "arm_l": sw(-15, .7), "arm_r": sw(15, .7), "torso": [(0, (0, 0, 3)), (.7, (0, 0, -3)), (1.4, (0, 0, 3))]}).anim("idle", {"torso": [(0, Z), (1.5, (2, 0, 1)), (3, Z)], "arm_l": [(0, Z), (1.5, (0, 0, 4)), (3, Z)], "arm_r": [(0, Z), (1.5, (0, 0, -4)), (3, Z)]}).anim("attack", {"arm_l": [(0, Z), (.4, (-150, 0, 0)), (.6, (-30, 0, 0)), (1.1, Z)], "arm_r": [(0, Z), (.4, (-150, 0, 0)), (.6, (-30, 0, 0)), (1.1, Z)], "torso": [(0, Z), (.4, (-12, 0, 0)), (.6, (20, 0, 0)), (1.1, Z)]})
    if k == 7:
        c, d = "teal", "mint"
        b = hull([(-1.2, .8, .25, .3), (-.7, .85, .6, .6), (.1, .95, .7, .7), (.7, 1.05, .5, .55)], 10).c(c).cif(d, lambda x, y, z: y < .7)
        lg = tube([(0, .8, 0), (.1, .45, .1), (.05, .1, 0)], [.22, .16, .13], 7).c(c) + box(.28, .1, .4, .03).at(.05, 0, .08).c(c)
        o = quad(b, Mesh() + ico(.1, 0).at(0, 1.3, .5).c(c), (0, 1.2, .5), lg, .45, (.4, -.6), .8, tube([(0, .8, -1.1), (0, .5, -1.8), (.3, .25, -2.4), (.1, .2, -3.0)], [.25, .17, .1, .02], 7).c(c), (0, .8, -1.1), .5, 20)
        an = {}
        at = {}
        for i, x in enumerate((-.9, -.42, 0, .42, .9)):
            y = 2.5 - abs(x) * .6
            m = tube([(x * .4, 1.15, .5), (x * .9, 1.7, .75), (x * 1.15, y, .7), (x * 1.2, y + .15, 1.0)], [.2, .14, .12, .13], 7).c(c) + (hull([(-.1, 0, .13, .14), (.08, .02, .17, .15), (.4, -.05, .09, .07)], 7, 1).c(c) + eyes(.13, .08, .18, .03, "glow_yellow") + cone(.03, .16, 4).rx(-50).at(.08, .12, -.02).mx().c("bone") + cone(.015, .06, 3).rx(180).at(.05, -.06, .3).mx().c("white")).ry(x * 25).at(x * 1.2, y + .15, 1.05)
            o.node(f"head_{i}", m, (x * .4, 1.15, .5), "body")
            an[f"head_{i}"] = [(j * .6, (6 * math.sin(j * 1.57 + i * 1.3), 8 * math.cos(j * 1.57 + i), 0)) for j in range(5)]
            at[f"head_{i}"] = [(0, Z), (.12 * i + .01, Z), (.12 * i + .15, (-18, 0, 0)), (.12 * i + .28, (35, 0, 0)), (.12 * i + .6, Z), (1.2, Z)]
        return o.anim("idle", an).anim("attack", at)
    if k == 8:
        b = hull([(-.75, .95, .12, .13), (-.6, .95, .2, .22), (0, .95, .2, .22), (.4, 1.0, .25, .28), (.6, 1.1, .16, .2)], 9).c("wheat").cif("white", lambda x, y, z: z > .3)
        h = tube([(0, 1.1, .45), (0, 1.4, .7)], [.22, .15], 8).c("white") + ico(.17, 1).at(0, 1.5, .8).c("white") + tube([(0, 1.5, .92), (0, 1.5, 1.1), (0, 1.38, 1.15)], [.08, .06, .01], 6).c("amber") + eyes(.12, 1.55, .9, .025, "red_dark") + cone(.045, .14, 4).at(.09, 1.6, .72).mx().c("white")
        lg = tube([(0, .85, 0), (0, .45, .03), (0, .1, 0)], [.12, .075, .055], 7).c("wheat") + box(.14, .1, .2, .03).at(0, 0, .04).c("amber")
        o = quad(b, h, (0, 1.15, .5), lg, .14, (.4, -.5), .85, tube([(0, 1.0, -.74), (0, .95, -.95), (0, .7, -1.15), (0, .75, -1.35)], [.035, .03, .025, .02], 5).c("wheat") + ico(.07, 0).at(0, .78, -1.4).c("wood"), (0, 1.0, -.74), .4)
        w = extrude([(.0, 0), (.2, .4), (.9, .75), (1.7, .5), (1.5, .35), (1.4, .1), (1.15, .12), (1.0, -.12), (.75, -.05), (.55, -.25), (.3, -.18), (0, -.2)], .05, .015).rx(-90).c("wood")
        o.node("wing_l", w.at(.18, 1.18, .25), (.18, 1.18, .25), "body").node("wing_r", w.flip("x").at(-.18, 1.18, .25), (-.18, 1.18, .25), "body")
        return flap(o, 35, .7, bob=.2, extra={"leg_fl": [(0, (-30, 0, 0)), (.7, (-30, 0, 0))], "leg_fr": [(0, (-30, 0, 0)), (.7, (-30, 0, 0))], "leg_bl": [(0, (30, 0, 0)), (.7, (30, 0, 0))], "leg_br": [(0, (30, 0, 0)), (.7, (30, 0, 0))]})
    if k == 9:
        c = "charcoal"
        b = hull([(-.75, 1.0, .12, .13), (-.6, 1.0, .24, .26), (0, 1.0, .25, .28), (.45, 1.05, .32, .36), (.65, 1.1, .22, .26)], 9).c(c) + (pipe(.38, .33, .08, 10).rx(90).at(0, 1.05, .45)).c("iron")
        hd = tube([(0, 1.15, .5), (0, 1.35, .75)], [.2, .15], 7).c(c) + hull([(-.1, 0, .15, .15), (.06, 0, .17, .15), (.16, -.03, .11, .1), (.4, -.05, .07, .065)], 8, 1).at(0, 1.42, .85).c(c) + eyes(.09, 1.47, .98, .025, "glow_red") + cone(.05, .14, 4).at(.1, 1.53, .8).mx().c(c) + cone(.014, .05, 4).rx(180).at(.04, 1.33, 1.2).mx().c("white")
        lg = tube([(0, .9, 0), (0, .45, .03), (0, .1, 0)], [.14, .085, .07], 7).c(c) + box(.17, .1, .24, .03).at(0, 0, .05).c("lava")
        o = quad(b, hd, (0, 1.15, .5), lg, .18, (.42, -.5), .9, tube([(0, 1.05, -.72), (0, 1.2, -.95), (0, 1.45, -1.0)], [.05, .06, .02], 6).c(c) + cone(.07, .22, 5).at(0, 1.42, -1.0).c("glow_orange"), (0, 1.05, -.72), .35)
        for q, n in ((1, "l"), (-1, "r")):
            m = hd.at(0, -1.15, -.5).ry(q * 32).at(q * .16, 1.12, .45)
            o.node(f"head_{n}", m, (q * .16, 1.12, .45), "body")
        return o
    if k == 10:
        P = [(0, -.2, -1.0), (0, 1.0, -.9), (0, 2.1, -.5), (0, 2.8, .3), (0, 2.75, 1.2)]
        q = [np.array([np.interp(t, range(5), [p[a] for p in P]) for a in range(3)]) for t in np.linspace(0, 4, 17)]
        b = tube(q, [(.5 if i % 2 else .58) for i in range(17)], 10).c("sand").cif("wood_light", lambda x, y, z: y < 2.4 and z > -.45 + max(0, y - 1.5) * .8)
        mo = pipe(.6, .42, .25, 12).rx(88).at(0, 2.76, 1.15).c("wood") + cyl(.42, .02, 12).rx(88).at(0, 2.75, 1.2).c("maroon") + (cone(.07, .3, 4).rx(20).at(0, 0, .45)).rad(12).rx(88).at(0, 2.75, 1.38).c("white") + sum(extrude([(-.22, 0), (.22, 0), (0, .55)], .08).rx(-35).at(0, .5, 0).rz(a).at(0, 2.75, 1.35) for a in (0, 120, 240)).c("sand")
        gr = torus(.9, .28, 14, 5).at(0, .0, -1.0).jit(.06, 2).c("sand")
        return Obj(gr).node("body", b + mo, (0, 0, -1)).anim("idle", {"body": [(0, (0, 10, 0)), (1.5, (-4, 0, 0)), (3, (0, -10, 0)), (4.5, (-4, 0, 0)), (6, (0, 10, 0))]}).anim("attack", {"body": [(0, Z), (.4, (-20, 0, 0)), (.65, (45, 0, 0)), (1.3, Z)]})
    if k == 11:
        o = Obj().node("body", ico(1.2, 2).sc(1, 1.3, 1).at(0, 1.6, -.2).c("maroon") + eyes(.75, 1.3, .65, .22, "yellow") + eyes(.8, 1.3, .83, .1) + cone(.4, .5, 5).rx(100).at(0, .7, .7).c("charcoal"), (0, .3, 0))
        an = {}
        for i in range(8):
            a = i * 45 + 22
            h = 1.6 + (i % 3) * .5
            m = tube([(0, .2, .7), (0, .3, 1.7), (0, h * .5, 2.5), (0, h, 2.4), (0, h + .25, 1.95), (0, h + .05, 1.7)], [.34, .3, .24, .17, .1, .02], 7).c("maroon") + sum(ico(.09, 0).at(0, y, z) for y, z in ((.62, 1.75), (1.0, 2.2), (h * .8, 2.22))).c("pink")
            p = (math.sin(math.radians(a)) * .7, .2, math.cos(math.radians(a)) * .7)
            o.node(f"arm_{i}", m.ry(a), p, "body")
            x, z = math.cos(math.radians(a)), -math.sin(math.radians(a))
            an[f"arm_{i}"] = [(j * .5, (x * 10 * math.sin(j * 1.57 + i * 1.4), 8 * math.cos(j * 1.57 + i), z * 10 * math.sin(j * 1.57 + i * 1.4))) for j in range(5)]
        return o.anim("idle", an)
    if k == 12:
        s = c == "stone"
        b = tube([(0, .35, 0), (0, .55, .02), (0, .72, 0)], [.12, .15, .12], 8).c(c) + ico(.17, 1).sc(1.1, .95, 1).at(0, .92, .03).c(c) + tube([(.09, 1.03, .03), (.15, 1.15, .02), (.12, 1.24, .05)], [.035, .025, .005], 5).mx().c("black" if not s else "stone_dark") + eyes(.07, .95, .18, .028, "glow_yellow") + box(.14, .02, .02).at(0, .84, .185).c("black") + cone(.012, .04, 3).at(.045, .85, .19).mx().c("white") + extrude([(0, -.03), (.16, .05), (0, .05)], .02).at(.16, .94, .02).mx().c(c)
        w = batwing(.6, .55, "red_dark" if not s else "stone_dark", c, .02)
        lm = lambda x, a, b2: tube([(x, a, 0), (x * 1.5, (a + b2) / 2, .03), (x * 1.4, b2, .06)], [.045, .035, .04], 5).c(c)
        o = Obj().node("body", b, (0, .5, 0)).node("tail", tube([(0, .4, -.1), (0, .25, -.3), (0, .4, -.5)], [.03, .022, .015], 5).c(c) + extrude(ngon(3, .07, 90), .02).at(0, .44, -.5).c("black" if not s else c), (0, .4, -.1), "body")
        for q, n in ((1, "l"), (-1, "r")):
            f = (lambda m: m) if q > 0 else (lambda m: m.flip("x"))
            o.node(f"wing_{n}", f(w.rx(-55).at(.08, .68, -.1)), (q * .08, .68, -.1), "body").node(f"arm_{n}", f(lm(.13, .68, .4)), (q * .13, .68, 0), "body").node(f"leg_{n}", f(lm(.07, .38, .04) + box(.07, .04, .13, .01).at(.1, 0, .08).c(c)), (q * .07, .38, 0), "body")
        flap(o, 30, .25, bob=.05)
        return o.anim("walk", {"leg_l": sw(28, .22), "leg_r": sw(-28, .22), "arm_l": sw(-25, .22), "arm_r": sw(25, .22)}).anim("attack", {"arm_r": [(0, Z), (.15, (-160, 0, 0)), (.27, (-30, 0, 0)), (.5, Z)], "body": [(0, Z), (.27, (14, 0, 0)), (.5, Z)]})
    if k == 13:
        b = hull([(-.32, .42, .03, .02), (-.2, .43, .12, .1), (0, .45, .17, .16), (.18, .5, .14, .15), (.28, .55, .06, .08)], 8).c("orange").cif("glow_yellow", lambda x, y, z: y < .42)
        h = tube([(0, .52, .18), (0, .68, .28), (0, .76, .3)], [.13, .09, .1], 7).c("orange") + cone(.035, .13, 4).rx(100).at(0, .76, .38).c("yolk") + eyes(.08, .8, .35, .018) + sum(cone(.025, .22, 4).rx(-30 - i * 22).at(0, .83 - i * .02, .27 - i * .03) for i in range(3)).c("glow_red")
        w = extrude([(0, .14), (.35, .22), (.95, .25), (1.35, .08), (1.1, .0), (1.05, -.18), (.85, -.12), (.72, -.32), (.52, -.22), (.38, -.38), (.18, -.26), (0, -.2)], .035, .01).rx(-90).at(.12, .52, 0).c("glow_orange").cif("glow_yellow", lambda x, y, z: x > .85).cif("red", lambda x, y, z: x < .4)
        t = sum(tube([(x * .3, .43, -.3), (x, .4, -.7), (x * 1.6, .55, -1.2)], [.03, .045, .005], 4) + ico(.05, 0).at(x * 1.5, .53, -1.12) for x in (-.18, 0, .18)).c("glow_red")
        o = Obj().node("body", b + tube([(.06, .36, -.05), (.06, .25, .02)], [.02, .012], 5).mx().c("yolk"), (0, .45, 0)).node("head", h, (0, .56, .2), "body").node("tail", t, (0, .43, -.3), "body").node("wing_l", w, (.12, .52, 0), "body").node("wing_r", w.flip("x"), (-.12, .52, 0), "body")
        return shrink(flap(o, 35, .6, bob=.08, extra={"tail": [(0, (8, 0, 0)), (.24, (-8, 0, 0)), (.6, (8, 0, 0))]}), 1.6)
    if k == 15:
        o = Obj().node("body", box(1.6, 1.6, 1.6, .12).c("glass_green") + ico(.12, 1).at(.2, .5, .1).c("bone") + box(.07, .06, .07).at(.2, .36, .16).c("bone") + (rod((-.3, .3, .2), (-.1, .7, 0), .03, 5) + ico(.05, 0).at(-.3, .3, .2) + ico(.05, 0).at(-.1, .7, 0)).c("bone") + (box(.05, .6, .015).rz(35).at(.1, .8, -.3)).c("iron") + cyl(.06, .015, 8).rx(40).at(-.35, .85, .3).c("gold") + cyl(.06, .015, 8).rx(70).at(.4, 1.1, .1).c("gold") + ico(.07, 0).at(-.1, 1.15, .3).c("red"), Z)
        return o.anim("idle", {"body": [(0, (0, 0, 1.5)), (.7, (1.5, 0, 0)), (1.4, (0, 0, -1.5)), (2.1, (-1.5, 0, 0)), (2.8, (0, 0, 1.5))]})
    if k == 16:
        g = "skin_gray"
        o = Obj().node("body", box(.5, .22, .55, .09).at(0, .35, 0).c(g) + tube([(0, .46, -.25), (0, .5, -.6)], [.16, .15], 8).c(g) + pipe(.17, .1, .06, 8).rx(-85).at(0, .5, -.56).c("maroon"), (0, .4, 0))
        tr = {}
        for i, (x, a) in enumerate(((-.2, 6), (-.07, 2), (.07, -2), (.2, -6), (.27, -55))):
            z = .25 if i < 4 else -.02
            L = .3 if i in (0, 3) else .36
            m = tube([(0, .46, 0), (0, .52, L * .6), (0, .28, L * 1.05), (0, .03, L * 1.15)], [.075, .065, .058, .045], 6).ry(-a).at(x, 0, z).c(g) + ico(.05, 0).sc(.8, .5, 1).ry(-a).at(x - math.sin(math.radians(a)) * L * 1.1 * 1, .12, z + math.cos(math.radians(a)) * L * 1.17).c("black")
            o.node(f"finger_{i}", m, (x, .46, z), "body")
            tr[f"finger_{i}"] = [(j * .1, (max(0, 28 * math.sin(j * 1.57 + i * 1.3)) * -1, 0, 0)) for j in range(5)]
        return o.anim("walk", tr | {"body": [(0, (0, 0, 2)), (.2, (0, 0, -2)), (.4, (0, 0, 2))]})
    if k == 17:
        cr = lambda r, h: cyl(r, h, 6, r * .8) + cone(r * .8, h * .5, 6).at(0, h, 0)
        o = Obj().node("body", (cr(.28, .7).at(0, .9, 0) + cr(.16, .5).rz(28).at(-.2, 1.2, 0) + cr(.16, .5).rz(-28).at(.2, 1.2, 0) + cr(.13, .4).rx(-35).at(0, 1.2, -.15) + cone(.28, .5, 6).rx(180).at(0, .92, 0)).c("glow_purple").cif("violet", lambda x, y, z: x > 0) + eyes(.1, 1.45, .26, .05, "glow_white"), (0, 1.1, 0))
        o.node("orbs", sum((cr(.09, .25) + cone(.09, .12, 6).rx(180)).rz(15).at(.75, .9 + i * .1, 0).ry(i * 90) for i in range(4)).c("violet"), (0, 1, 0), "body")
        return o.anim("fly", {"body": [(0, Z, Z), (1, Z, (0, .15, 0)), (2, Z, Z)], "orbs": [(i * .5, (0, 90 * i, 0)) for i in range(5)]})
    cv = box(.5, .7, .05, .01).at(.27, .7, 0).c("maroon") + box(.44, .62, .1).at(.25, .74, .04).c("cream") + box(.06, .1, .06).at(.47, 1.32, 0).c("gold") + box(.06, .1, .06).at(.47, .68, 0).c("gold")
    o = Obj().node("body", cyl(.05, .7, 8).at(0, .7, -.02).c("maroon"), (0, 1, 0)).node("cover_l", cv + ico(.08, 1).sc(1, 1.3, .5).at(.2, 1.12, .1).c("glow_yellow") + ico(.035, 0).at(.2, 1.12, .14).c("black") + cone(.035, .1, 4).rx(180).at(.1, .98, .09).rep(4, .1).c("white"), (0, 1, 0), "body").node("cover_r", (cv + ico(.08, 1).sc(1, 1.3, .5).at(.2, 1.12, .1).c("glow_yellow") + ico(.035, 0).at(.2, 1.12, .14).c("black") + cone(.035, .1, 4).rx(180).at(.1, .98, .09).rep(4, .1).c("white")).flip("x"), (0, 1, 0), "body")
    return o.anim("fly", {"cover_l": [(0, (0, -15, 0)), (.25, (0, -55, 0)), (.6, (0, -15, 0))], "cover_r": [(0, (0, 15, 0)), (.25, (0, 55, 0)), (.6, (0, 15, 0))], "body": [(0, Z, Z), (.25, Z, (0, .12, 0)), (.6, Z, Z)]})
