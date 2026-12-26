"""Trees, rocks, plants, mushrooms, crystals and terrain tiles for any outdoor scene."""
from kit import *


def trunk(h, r, color="bark", lean=0, n=7, seed=0):
    return tube([(0, 0, 0), (lean * .3, h * .4, 0), (lean, h, 0)], [r * 1.35, r, r * .65], n).jit(r * .08, seed).c(color)


def blob(r, x, y, z, seed, color, flat=.85):
    return ico(r, 1).jit(r * .13, seed).sc(1, flat, 1).at(x, y, z).c(color)


@model("tree leafy forest", v={
    "small": dict(h=1.6, r=1.0, n=3, seed=1), "medium": dict(h=2.4, r=1.4, n=4, seed=2), "large": dict(h=3.4, r=1.9, n=6, seed=3),
    "autumn": dict(h=2.4, r=1.4, n=4, seed=4, a="orange", b="amber"), "autumn_red": dict(h=2.6, r=1.4, n=5, seed=9, a="red", b="orange"),
    "blossom": dict(h=2.2, r=1.4, n=5, seed=5, a="pink", b="frosting"), "snowy": dict(h=2.4, r=1.4, n=4, seed=6, top="snow")})
def tree_oak(h, r, n, seed, a="leaf", b="leaf_light", top=None):
    g = rng(seed)
    m = trunk(h, r * .16, seed=seed)
    crown = blob(r, 0, h + r * .45, 0, seed, a)
    for i in range(n):
        t = math.tau * i / n + g.uniform(-.3, .3)
        crown += blob(r * g.uniform(.5, .68), math.sin(t) * r * .75, h + r * g.uniform(.0, .75), math.cos(t) * r * .75, seed + i, b if i % 2 else a)
        m += rod((0, h * .65, 0), (math.sin(t) * r * .5, h + .1, math.cos(t) * r * .5), r * .06, 5, r * .03).c("bark")
    return m + (crown.ctop(top, .35) if top else crown)


@model("tree conifer evergreen forest", v={
    "small": dict(h=2.6, k=3, seed=1), "medium": dict(h=4.2, k=4, seed=2), "tall": dict(h=6.5, k=6, seed=3),
    "snowy": dict(h=4.2, k=4, seed=4, top="snow"), "snowy_tall": dict(h=6.5, k=6, seed=5, top="snow"), "blue": dict(h=4.5, k=5, seed=6, col="teal")})
def tree_pine(h, k, seed, col="pine", top=None):
    m = trunk(h * .5, h * .035, "bark", seed=seed)
    for i in range(k):
        r = h * .24 * (1 - i / k * .72)
        y = h * (.16 + .7 * i / k)
        c = lathe([(r * .25, y + h * .03), (r, y), (r * .3, y + h * .2), (0, y + h * .27)], 9).ry(i * 23).jit(r * .06, seed + i).c(col)
        m += c.cif(top, lambda x, yy, z, r=r: math.hypot(x, z) < r * .62) if top else c
    return m


@model("tree forest", v={"a": dict(seed=1, h=4.4), "b": dict(seed=2, h=3.6), "autumn": dict(seed=3, h=4.2, col="yellow")})
def tree_birch(seed, h, col="leaf_light"):
    m = trunk(h, .11, "birch", .2, seed=seed)
    for i in range(7):
        m += box(.12, .03, .03).at(0, 0, .1).ry(i * 97).at(.02 + i * .02, .5 + i * .42, 0).c("charcoal")
    g = rng(seed)
    for i in range(6):
        t = i * 2.4
        m += blob(g.uniform(.45, .7), .2 + math.sin(t) * .45, h * (.72 + .075 * i), math.cos(t) * .45, seed + i, col, 1.05)
    return m


@model("tree tropical beach island", v={"straight": dict(h=4.5, lean=.4), "bent": dict(h=4.6, lean=1.9), "short": dict(h=2.4, lean=.3), "coconut": dict(h=5, lean=1, nuts=4)})
def tree_palm(h, lean, nuts=0):
    pts = [(lean * (i / 7) ** 2, h * i / 7, 0) for i in range(8)]
    m = sum(rod(pts[i], pts[i + 1], .17 - i * .008, 7, .14 - i * .008) for i in range(7)).c("wood")
    x, y, _ = pts[-1]
    for i in range(9):
        L = 1.7 + (i % 3) * .2
        fr = loft([[(w, yy, z), (0, yy + .09, z), (-w, yy, z), (0, yy + .02, z)] for z, yy, w in
                   ((0, 0, .06), (L * .3, .22, .24), (L * .65, .08, .27), (L * .9, -.35, .15), (L, -.62, .01))])
        m += fr.ry(i * 40 + (i % 2) * 8).at(x, y - (i % 3) * .06, 0).c("leaf" if i % 2 else "leaf_dark")
    for i in range(nuts):
        m += ico(.13, 1).at(.18, -.16, 0).ry(i * 90).at(x, y, 0).c("wood_dark")
    return m


@model("tree dead spooky winter horror", v={"a": dict(seed=1), "b": dict(seed=7), "snag": dict(seed=3, k=3, h=2.2), "burnt": dict(seed=12, col="charcoal")})
def tree_dead(seed, k=6, h=3.6, col="bark"):
    g = rng(seed)
    m = tube([(0, 0, 0), (.1, h * .35, .05), (-.08, h * .7, 0), (.15, h, .1)], [.3, .19, .12, .03], 6).jit(.02, seed)
    for i in range(k):
        t, y = i * 2.4 + g.uniform(-.4, .4), h * g.uniform(.35, .85)
        L = (h - y) * .7 + .45
        a = np.array([math.sin(t), .55, math.cos(t)])
        e = a * L * .55 + (0, y, 0)
        m += tube([(0, y, 0), e, e + a * L * .4 + (0, .2, 0)], [.085, .05, .015], 5)
        s = np.array([math.sin(t + .9), .5, math.cos(t + .9)])
        m += tube([e, e + s * L * .4], [.04, .01], 4)
    return m.c(col)


@model("tree swamp forest")
def tree_willow():
    m = trunk(2.6, .32, seed=4)
    m += blob(1.5, 0, 3.2, 0, 4, "olive", .65)
    for i in range(20):
        a = i * 18
        L = 1.6 + (i * 7 % 5) * .22
        m += loft([[(-.12, y, z), (.12, y, z), (.12, y, z + .05), (-.12, y, z + .05)] for y, z in ((3.4, 1.1), (2.9, 1.55), (3.0 - L, 1.7))]).ry(a).c("moss" if i % 2 else "olive")
    return m


@model("tree jungle tropical", limit=2500)
def tree_jungle():
    m = trunk(6, .4, "wood_dark", seed=2)
    m += sum(loft([[(-.06, 1.5, .3), (.06, 1.5, .3), (.03, 1.5, .4), (-.03, 1.5, .4)], [(-.08, 0, .4), (.08, 0, .4), (.04, 0, 1.1), (-.04, 0, 1.1)]]).ry(a) for a in range(0, 360, 60)).c("wood_dark")
    for i, (x, y, z, r) in enumerate([(0, 6.6, 0, 1.9), (1.6, 6, .5, 1.2), (-1.5, 6.1, .6, 1.25), (.2, 5.9, -1.6, 1.2), (-.3, 5.7, 1.6, 1.1)]):
        m += blob(r, x, y, z, i, "leaf_dark" if i % 2 else "leaf", .55)
    for i in range(6):
        m += rod((0, 5.6, 1.5), (0, 3.2 + i % 3 * .5, 1.55), .03, 4).ry(i * 60 + 20).c("moss")
    return m


@model("tree desert savanna")
def tree_acacia():
    m = tube([(0, 0, 0), (.1, 1.4, 0), (.7, 2.8, .1)], [.22, .16, .1], 6).c("bark")
    m += tube([(.1, 1.4, 0), (-.7, 2.5, -.1)], [.12, .07], 6).c("bark")
    return m + blob(1.4, .8, 3.0, .1, 1, "olive", .28) + blob(1.0, -.8, 2.7, -.1, 2, "moss", .28)


@model("stump forest", v={"": {}, "axe": dict(axe=1)})
def tree_stump(axe=0):
    m = lathe([(.48, 0), (.36, .15), (.32, .45)], 9).jit(.02, 1).c("bark").ctop("wood_light", .9)
    m += sum(rod((0, .12, .3), (0, .02, .72), .1, 5, .03).ry(a) for a in (20, 130, 250)).c("bark")
    if axe:
        m += (cyl(.022, .7, 6).c("wood") + extrude([(-.03, 0), (.16, -.06), (.17, .16), (-.03, .1)], .035).at(0, .58, 0).c("iron")).rz(-115).at(-.25, .85, 0)
    return m


@model("log wood forest", v={"": {}, "mossy": dict(top="moss"), "hollow": dict(hollow=1)})
def fallen_log(top=None, hollow=0):
    m = (pipe(.3, .2, 2.4, 9) if hollow else cyl(.3, 2.4, 9)).jit(.02, 3).c("bark").cif("wood_light", lambda x, y, z: (y < .01 or y > 2.39) and math.hypot(x, z) < .31)
    m += rod((0, 1.5, .2), (0, 1.8, .55), .07, 5, .05).c("bark")
    m = m.rz(90).at(1.2, .28, 0)
    return m.ctop(top, .5) if top else m


@model("bush plant", v={"round": dict(seed=1), "wide": dict(seed=2, w=1.6), "berry": dict(seed=3, dots="red"), "blueberry": dict(seed=6, dots="blue"),
                        "flower": dict(seed=4, dots="pink"), "snowy": dict(seed=5, top="snow"), "dry": dict(seed=8, col="straw", b="olive")})
def bush(seed, w=1, dots=None, top=None, col="leaf", b="leaf_dark"):
    m = blob(.5, 0, .38, 0, seed, col) + blob(.36, .4 * w, .28, .1, seed + 1, b) + blob(.38, -.38 * w, .3, -.08, seed + 2, b) + blob(.3, .05, .25, .42, seed + 3, col)
    m = m.map(lambda x, y, z: (x, max(y, 0), z))
    if top:
        m = m.ctop(top, .4)
    g = rng(seed)
    for i in range(14 if dots else 0):
        t, p = g.uniform(0, math.tau), g.uniform(.35, 1.2)
        d = np.array([math.sin(t) * math.sin(p), math.cos(p), math.cos(t) * math.sin(p)])
        m += ico(.05, 0).at(*(d * .5 + (0, .36, 0) + d * (.1, 0, .1))).c(dots)
    return m


@model("bush garden topiary", v={"box": dict(k=0), "ball": dict(k=1), "cone": dict(k=2), "spiral": dict(k=3)})
def hedge(k):
    if k == 0:
        return box(2, 1, .6, .06).jit(.02, 1).c("leaf_dark")
    stem = cyl(.05, .5, 6).c("bark")
    if k == 1:
        return stem + ico(.45, 1).at(0, .8, 0).c("leaf_dark")
    if k == 2:
        return cyl(.05, .2, 6).c("bark") + cyl(.5, 1.7, 8, .03).at(0, .12, 0).c("leaf_dark")
    return cyl(.05, 1.8, 6).c("bark") + tube([(math.sin(i * .7) * (.42 - i * .015), .25 + i * .065, math.cos(i * .7) * (.42 - i * .015)) for i in range(26)], [.17 - i * .005 for i in range(26)], 6).c("leaf_dark")


def blades(n, h, r, color, seed=0, w=.035):
    g = rng(seed)
    m = Mesh()
    for i in range(n):
        t, d, hh, ln = g.uniform(0, 360), r * math.sqrt(g.uniform(0, 1)), h * g.uniform(.6, 1), g.uniform(.05, .35) * h
        m += loft([[(-w, 0, 0), (w, 0, 0), (0, 0, w * .6)], [(-w * .6, hh * .55, ln * .3), (w * .6, hh * .55, ln * .3), (0, hh * .55, ln * .3 + w * .4)],
                   [(0, hh, ln), (.001, hh, ln), (0, hh, ln + .001)]]).at(0, 0, d).ry(t).c(color)
    return m


@model("grass plant ground", v={"small": dict(n=7, h=.25), "tall": dict(n=14, h=.6), "wide": dict(n=26, h=.35, r=.5), "dry": dict(n=12, h=.45, col="straw"), "snow": dict(n=9, h=.3, col="snow")})
def grass_tuft(n, h, r=.16, col="grass"):
    return blades(n, h, r, col, n)


@model("plant water swamp", v={"reeds": dict(k=0), "cattails": dict(k=1)})
def pond(k):
    m = blades(16, 1.3, .3, "leaf_dark", 3, .03)
    for i in range(5 if k else 0):
        x, z, h = math.sin(i * 2.4) * .2, math.cos(i * 2.4) * .2, 1.2 + i % 3 * .15
        m += rod((x, 0, z), (x, h, z), .012, 4).c("moss") + cyl(.04, .22, 6).at(x, h - .1, z).c("wood_dark")
    return m


@model("plant water", v={"plain": dict(f=None), "flower": dict(f="pink"), "lotus": dict(f="white")})
def lily_pad(f):
    m = slab([(0, 0)] + arc2(.32, 20, 340, 12), .02).c("leaf") + slab([(0, 0)] + arc2(.2, 60, 380, 10), .02).at(.42, 0, .22).c("leaf_dark")
    if f:
        for k, (n, r, tilt) in enumerate(((8, .16, 55), (6, .11, 25))):
            m += ico(.06, 0).sc(.7, 1.9, .35).at(0, r * .55, 0).rx(tilt).rad(n, start=k * 20).at(0, .03, 0).c(f)
        m += ico(.04, 0).at(0, .08, 0).c("yellow")
    return m


@model("flower plant", v={c: dict(col=c) for c in ("red", "yellow", "blue", "white", "purple", "pink")})
def flower_daisy(col):
    m = Mesh()
    for x, z, h in ((0, 0, .38), (.14, .08, .28), (-.1, .12, .32)):
        head = box(.045, .012, .1, t=.8).at(0, 0, .07).rad(7).c(col) + ball(.035, 6, 4).at(0, .01, 0).c("orange" if col == "yellow" else "yellow")
        m += rod((x, 0, z), (x, h, z), .009, 4).c("leaf") + head.rx(20).at(x, h, z) + ico(.04, 0).sc(1.4, .3, .6).at(x + .04, h * .4, z).c("leaf")
    return m


@model("flower plant spring", v={c: dict(col=c) for c in ("red", "yellow", "purple", "pink")})
def flower_tulip(col):
    m = Mesh()
    for x, z, h in ((0, 0, .4), (.15, .05, .33), (-.12, .1, .3)):
        m += rod((x, 0, z), (x, h, z), .011, 4).c("leaf") + lathe([(.0, 0), (.045, .03), (.05, .07), (.03, .12), (.0, .09)], 6).at(x, h, z).c(col)
    return m + blades(6, .28, .15, "leaf_dark", 1, .03)


@model("flower plant")
def flower_sunflower():
    head = extrude(star(14, .24, .15), .02).c("yellow") + cyl(.13, .05, 10).rx(90).at(0, 0, -.01).c("wood_dark")
    m = tube([(0, 0, 0), (.03, .9, 0), (0, 1.5, .03)], .025, 5).c("leaf")
    leaf = ico(.16, 0).sc(1.3, .15, .7).at(.18, 0, 0)
    return m + head.rx(-15).at(0, 1.5, .08) + leaf.at(0, .6, 0).c("leaf") + leaf.ry(160).at(0, .9, 0).c("leaf")


@model("flower plant romance")
def flower_rosebush():
    m = bush(11, col="leaf_dark", b="leaf_dark")
    for i in range(9):
        d = np.array([math.sin(i * 2.4) * .8, .5 + (i % 3) * .2, math.cos(i * 2.4) * .8])
        d /= np.linalg.norm(d)
        m += (ico(.09, 0) + ico(.06, 0).ry(30).at(0, .05, 0)).at(*(d * .52 + (0, .34, 0))).c("red" if i % 3 else "rose")
    return m


@model("plant fern forest jungle")
def fern():
    fr = loft([[(-w, y, z), (0, y + .03, z), (w, y, z), (0, y - .01, z)] for z, y, w in ((0, .02, .02), (.2, .28, .11), (.45, .36, .1), (.68, .22, .05), (.78, .1, .004))])
    return fr.rad(9).c("leaf_dark") + fr.sc(.7, 1.4, .6).rad(6, start=15).c("leaf")


@model("plant jungle tropical", v={"monstera": dict(n=7), "banana": dict(n=6, big=1)})
def plant_leafy(n, big=0):
    if big:
        lf = loft([[(-w, y, z), (0, y - .05, z), (w, y, z), (0, y + .02, z)] for z, y, w in ((0, 1.0, .03), (.3, 1.7, .2), (.75, 2.0, .24), (1.2, 1.8, .16), (1.45, 1.5, .01))])
        return cyl(.12, 1.15, 7, .08).c("moss") + sum(lf.sc(1, .85 + i % 2 * .2, 1).ry(i * 60).at(0, 0, 0) for i in range(n)).c("leaf")
    lf = extrude([(0, 0), (.2, -.05), (.3, .15), (.2, .2), (.26, .32), (.13, .36), (.1, .52), (0, .6), (-.1, .52), (-.13, .36), (-.26, .32), (-.2, .2), (-.3, .15), (-.2, -.05)], .015)
    m = Mesh()
    for i in range(n):
        h = .5 + i % 3 * .22
        m += (rod((0, 0, 0), (0, h, .3), .015, 4).c("moss") + lf.sc(.8).rx(75).at(0, h, .25).c("leaf" if i % 2 else "leaf_dark")).ry(i * 360 / n)
    return m


@model("mushroom forest", v={"red": dict(cap="red", dots=1), "brown": dict(cap="wood"), "purple": dict(cap="purple", dots=1), "glow": dict(cap="glow_cyan", stem="ice"), "white": dict(cap="cream")})
def mushroom(cap, dots=0, stem="cream"):
    def one(s):
        m = lathe([(.06, 0), (.045, .12), (.05, .2)], 7).c(stem) + lathe([(.03, .17), (.16, .16), (.15, .22), (.09, .29), (0, .31)], 9).c(cap)
        for i in range(6 if dots else 0):
            m += ico(.02, 0).sc(1, .5, 1).at(0, .3 - (i % 2) * .05, .05 + (i % 2) * .07).ry(i * 60).c("white")
        return m.sc(s)
    return one(1.2) + one(.7).rz(-10).at(.2, 0, .08) + one(.55).rz(8).at(-.15, 0, .14)


@model("mushroom fantasy giant tree", v={"red": dict(cap="red"), "blue": dict(cap="blue"), "glow": dict(cap="glow_purple"), "flat": dict(cap="orange", flat=.5)})
def mushroom_giant(cap, flat=1):
    m = tube([(0, 0, 0), (.12, 1.2, 0), (0, 2.6, .05)], [.45, .28, .3], 9).c("cream")
    m += lathe([(.3, 2.45), (1.5, 2.3), (1.55, 2.5), (1.2, 2.5 + .6 * flat), (.6, 2.5 + .95 * flat), (0, 2.5 + 1.05 * flat)], 12).c(cap).cif("frosting", lambda x, y, z: y < 2.42)
    m += pipe(.55, .3, .08, 9).at(.05, 1.9, .02).c("cream")
    return m + sum(ball(.17, 7, 4, .06).at(0, 2.5 + .62 * flat, 1.15).ry(i * 60 + 10) for i in range(6)).c("white") + ball(.25, 7, 4, .08).at(.2, 2.5 + 1.0 * flat, .1).c("white")


@model("cactus desert western", v={"tall": dict(k=0), "small": dict(k=1), "barrel": dict(k=2), "prickly": dict(k=3)})
def cactus(k):
    if k == 2:
        return ball(.4, 12, 6, .36).at(0, .32, 0).c("leaf_dark") + sum(ico(.05, 0).at(0, .7, .06).ry(a) for a in (0, 90, 180, 270)).c("hotpink")
    if k == 3:
        pad = ball(.22, 9, 5, .3).sc(1, 1, .3)
        return (pad.at(0, .28, 0) + pad.sc(.8).rz(-35).at(.24, .65, 0) + pad.sc(.75).rz(30).at(-.2, .7, 0) + pad.sc(.55).rz(-10).at(.38, 1.0, 0)).c("leaf") \
            + sum(ico(.045, 0).at(x, y, 0) for x, y in ((.44, 1.17), (-.32, .92), (-.2, .96), (.3, .88))).c("red")

    def arm(s, y, up):
        return tube([(0, y, 0), (s * .42, y, 0), (s * .52, y + .1, 0), (s * .52, y + up, 0)], .13, 8) + ball(.13, 8, 4).at(s * .52, y + up, 0)
    h = 2.6 if k == 0 else 1.0
    m = cyl(.2, h, 9).c("leaf_dark") + ball(.2, 9, 4).at(0, h, 0).c("leaf_dark")
    if k == 0:
        m += (arm(1, 1.1, .8) + arm(-1, .8, .6)).c("leaf_dark") + ico(.09, 0).at(0, 2.85, 0).c("pink")
    return m


@model("plant bamboo jungle japanese", v={"single": dict(n=1), "grove": dict(n=7)})
def bamboo(n):
    m = Mesh()
    for i in range(n):
        h, x, z = 3.6 + i * 37 % 5 * .3, math.sin(i * 2.4) * .16 * i ** .8, math.cos(i * 2.4) * .16 * i ** .8
        seg = 7
        s = sum(cyl(.05, h / seg - .02, 7).at(0, j * h / seg, 0) + cyl(.058, .02, 7).at(0, (j + 1) * h / seg - .02, 0) for j in range(seg)).c("leaf_light")
        for j in range(8):
            s += loft([[(-.001, 0, 0), (.001, 0, 0), (0, .001, 0)], [(-.05, .02, .18), (.05, .02, .18), (0, .035, .18)], [(0, -.12, .45), (.001, -.12, .45), (0, -.119, .45)]]).ry(j * 137).at(0, h * (.6 + j * .05), 0).c("leaf")
        m += s.rz(-x * 6).at(x, 0, z)
    return m


@model("rock stone", v={"small": dict(r=.3, seed=1), "medium": dict(r=.7, seed=2), "large": dict(r=1.4, seed=3), "flat": dict(r=.9, seed=4, flat=.35),
                        "tall": dict(r=.9, seed=5, flat=1.7), "mossy": dict(r=.8, seed=6, top="moss"), "snowy": dict(r=.8, seed=7, top="snow"),
                        "sandstone": dict(r=.9, seed=8, col="sandstone"), "dark": dict(r=.8, seed=9, col="slate"), "lava": dict(r=.8, seed=10, col="charcoal", top="lava")})
def boulder(r, seed, flat=.75, col="stone", top=None):
    m = rock(r, seed, flat=flat).c(col)
    return m.ctop(top, .75) if top else m


@model("rock stone ground", v={"gray": dict(col="stone", b="stone_light"), "sand": dict(col="sandstone", b="sand")})
def pebbles(col, b):
    g = rng(5)
    return sum(rock(g.uniform(.06, .18), i, sub=0).at(g.uniform(-.6, .6), 0, g.uniform(-.6, .6)).c(b if i % 3 else col) for i in range(11))


@model("rock cliff terrain", v={"straight": dict(k=0), "corner": dict(k=1), "pillar": dict(k=2), "arch": dict(k=3), "sand": dict(k=0, col="sandstone", top="sand"), "snow": dict(k=0, top="snow")})
def cliff(k, col="stone", top="grass"):
    def layers(w, d, seed):
        return sum(box(w * (1 - .07 * i), 1.05, d * (1 - .1 * i), .12, .95).at(0, i, -.12 * i).jit(.13, seed + i) for i in range(3)).c(col).ctop(top, .8)
    if k == 0:
        return layers(4, 2.4, 1)
    if k == 1:
        return layers(4, 2.4, 1) + layers(2.4, 4, 5).at(-.8, 0, .8)
    if k == 2:
        return sum(cyl(.9 - .1 * i, 1.1, 8, .8 - .08 * i).at(0, i, 0).jit(.1, i) for i in range(4)).c(col) + cyl(.75, .3, 8, .65).at(0, 4, 0).jit(.05, 3).c(top)
    return extrude(archway(5, 3.8, 2.8, 2.7, 8), 1.6, .15).jit(.16, 4).c(col).ctop(top, .8)


@model("crystal gem cave fantasy magic", v={"blue": dict(col="glow_blue"), "purple": dict(col="glow_purple"), "green": dict(col="glow_green"), "red": dict(col="glow_red"), "cyan": dict(col="glow_cyan"), "clear": dict(col="ice")})
def crystal_cluster(col):
    def sh(r, h):
        return lathe([(r * .8, 0), (r, h * .7), (0, h)], 6)
    m = rock(.4, 3, flat=.35).c("stone_dark")
    for i, (r, h, tilt, a) in enumerate(((.15, 1.1, 0, 0), (.11, .8, 28, 30), (.1, .7, 32, 150), (.12, .6, 35, 260), (.07, .5, 50, 90), (.07, .45, 48, 210))):
        m += sh(r, h).rx(tilt).ry(a).at(0, .08, 0).c(col)
    return m


@model("cave rock", v={"up": dict(s=1), "down": dict(s=-1)})
def stalagmite(s):
    m = sum(cyl(r, h, 7, .02).jit(.03, i).at(x, 0, z) for i, (r, h, x, z) in enumerate(((.28, 1.7, 0, 0), (.18, 1, .35, .1), (.15, .7, -.28, .2), (.12, .5, .1, .36))))
    return (m if s > 0 else m.flip("y").at(0, 1.7, 0)).c("stone_dark")


@model("ocean underwater coral reef", v={"fan": dict(k=0, col="hotpink"), "branch": dict(k=1, col="orange"), "brain": dict(k=2, col="violet"), "tube": dict(k=3, col="cyan")})
def coral(k, col):
    if k == 0:
        return sum(tube([(0, 0, 0), (math.sin(a) * .35, .4, 0), (math.sin(a) * .75, .4 + math.cos(a) * .45, 0)], [.06, .04, .02], 5) for a in np.linspace(-1.1, 1.1, 7)).c(col)
    if k == 1:
        m = Mesh()
        for i in range(6):
            d = np.array([math.sin(i * 1.05) * .3, .4, math.cos(i * 1.05) * .3])
            m += tube([(0, 0, 0), d, d + d * .5 + (0, .2, 0)], [.08, .06, .045], 6) + tube([d, d * 1.1 + (.12, .22, 0)], [.045, .035], 5)
        return m.c(col)
    if k == 2:
        return ball(.4, 12, 7, .3).jit(.03, 2).at(0, .22, 0).c(col)
    return sum(pipe(.09, .055, .3 + i * 31 % 4 * .12, 8).rx(12).ry(i * 60).at(math.sin(i * 1.05) * .13, 0, math.cos(i * 1.05) * .13) for i in range(6)).c(col)


@model("ocean underwater plant")
def seaweed():
    return sum(tube([(x + math.sin(j * 1.3 + i) * .08, j * .22, z) for j in range(6 + i % 3)], [.05 - j * .005 for j in range(6 + i % 3)], 4).sc(1, 1, .5) for i, (x, z) in enumerate(((0, 0), (.2, .1), (-.18, .12), (.05, -.2), (-.1, .3)))).c("teal")


@model("ocean beach shell", v={"scallop": dict(k=0), "spiral": dict(k=1), "starfish": dict(k=2)})
def seashell(k):
    if k == 0:
        return sum(tube([(0, 0, 0), (math.sin(a) * .07, .035, math.cos(a) * .07), (math.sin(a) * .13, .01, math.cos(a) * .13)], [.008, .017, .024], 6) for a in np.linspace(-1.05, 1.05, 9)).c("frosting") + box(.07, .02, .03).c("pink")
    if k == 1:
        return tube([(math.sin(i * .8) * (.09 - i * .004), i * .011, math.cos(i * .8) * (.09 - i * .004)) for i in range(21)], [.05 - i * .0022 for i in range(21)], 6).c("cream")
    return extrude(star(5, .16, .06), .035, .012).rx(-90).at(0, .02, 0).c("orange")


@model("terrain tile ground", v={"grass": dict(top="grass"), "sand": dict(top="sand", side="sandstone"), "snow": dict(top="snow"), "dirt": dict(top="dirt", side="mud"), "stone": dict(top="stone", side="stone_dark"), "lava": dict(top="lava", side="charcoal"), "water": dict(top="water", side="sand"), "swamp": dict(top="moss", side="mud")})
def ground_tile(top, side="dirt"):
    """Flat 2 x 2 m tile; tiles line up edge to edge."""
    return box(2, .4, 2).c(side) + box(2, .1, 2).at(0, .4, 0).c(top)


@model("terrain hill ground", v={"grass": dict(top="grass"), "sand": dict(top="sand"), "snow": dict(top="snow")})
def hill(top):
    return ground(8, 8, 10, lambda x, z: 1.8 * max(0, math.cos(min(math.hypot(x, z) / 4, 1) * math.pi / 2)) ** 1.5 + .06 * math.sin(x * 3 + z * 2) * (abs(x) < 3.9 and abs(z) < 3.9), .2).c(top)


@model("terrain mountain rock background", v={"snowy": dict(top="snow"), "bare": dict(top="stone_light"), "volcano": dict(top="lava", volc=1)})
def mountain(top, volc=0):
    def fn(x, z):
        d = math.hypot(x, z) / 10
        n = .9 * math.sin(x * 1.1 + 1) * math.cos(z * .9) + .6 * math.sin(x * 2.3 + z * 1.7)
        y = 9 * max(0, 1 - d) ** 1.15 + n * max(0, 1 - d) * (d < .97)
        return 6.1 - (1.6 - d * 8) * .5 if volc and d < .2 else y
    m = ground(20, 20, 18, fn, .3)
    return m.c("charcoal" if volc else "stone").cif("grass_dark", lambda x, y, z: y < 1 and not volc).cif(top, (lambda x, y, z: math.hypot(x, z) < 1.9) if volc else (lambda x, y, z: y > 4.6 + math.sin(x * 3) * .5))


@model("terrain island ocean beach floating", v={"beach": dict(k=0), "floating": dict(k=1)})
def island(k):
    if k:
        m = lathe([(0, -3.2), (.9, -2.2), (1.9, -1), (2.7, -.2), (2.8, 0)], 12).jit(.18, 2).c("stone")
        return m + lathe([(2.75, -.12), (2.9, .05), (2.6, .28), (0, .35)], 12).jit(.05, 3).c("grass")
    return lathe([(5, 0), (4.2, .3), (2.8, .55), (0, .7)], 14).jit(.12, 1).c("sand") + lathe([(2.6, .45), (2.0, .85), (0, 1.0)], 12).jit(.08, 4).c("grass")


@model("weather sky", v={"white": dict(col="white"), "storm": dict(col="darkgray")}, pivot="center")
def cloud(col):
    return sum(ico(r, 1).sc(1, .75, 1).at(x, y, z) for r, x, y, z in ((1, 0, 0, 0), (.75, 1.05, -.12, .1), (.7, -1.05, -.15, 0), (.55, 1.8, -.25, 0), (.5, -1.75, -.28, .1), (.6, .4, -.1, .6))).map(lambda x, y, z: (x, max(y, -.45), z)).c(col)


@model("weather sky", v={"sun": dict(k=0), "moon": dict(k=1), "crescent": dict(k=2)}, pivot="center")
def sky(k):
    if k == 0:
        return ico(1, 2).c("glow_yellow") + cone(.18, .5, 5).at(0, 1.15, 0).rx(90).rad(8).rx(90).c("glow_orange")
    if k == 1:
        m = ico(1, 2).c("lightgray")
        return m + sum(ball(r, 8, 4, .05).rx(90).at(0, 0, .985).rx(a).ry(b) for r, a, b in ((.25, 10, 20), (.15, -25, -20), (.18, 30, -40), (.12, -10, 60), (.2, -40, 40))).c("gray")
    return extrude(arc2(1, 50, 310, 18) + arc2(.82, 292, 68, 14, .38, 0), .25, .05).c("glow_yellow")
