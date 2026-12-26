"""Modular 2 m dungeon kit (floors, walls, doors, stairs) plus traps, altars, graves, bones and spooky props."""
from kit import *

STY = {"stone": dict(a="stone", b="stone_dark"), "sand": dict(a="sandstone", b="clay"), "dark": dict(a="slate", b="charcoal")}


def bricks(w, h, d, a, b, seed=1):
    g = rng(seed)
    m = box(w, h, d).c(a)
    for _ in range(int(w * h * 1.6)):
        m += box(.44, .22, d + .05, .02).at(round(g.uniform(-w / 2 + .25, w / 2 - .25), 2), round(g.uniform(.1, h - .35), 2), 0).c(b if g.uniform() < .5 else a)
    return m


@model("dungeon floor modular tile", v=STY)
def dungeon_floor(a, b):
    g = rng(2)
    m = box(2, .16, 2).c(b)
    for i in range(3):
        for j in range(3):
            m += box(.63, .06 + g.uniform(0, .02), .63, .02).at(-.667 + i * .667, .15, -.667 + j * .667).c(a)
    return m


@model("dungeon wall modular", v={f"{s}_{n}": dict(k=k, **p) for s, p in STY.items() for k, n in enumerate(("plain", "door", "arch", "window", "cracked", "corner", "half"))}, limit=2500)
def dungeon_wall(k, a, b):
    cap = box(2, .14, .42).at(0, 2.86, 0).c(b) + box(2, .18, .42).c(b)
    if k == 0:
        return bricks(2, 3, .3, a, b) + cap
    if k in (1, 2):
        m = extrude(archway(2, 3, 1.2, 2.3, 8), .3).c(a) + extrude(archway(1.56, 2.5, 1.2, 2.3, 8), .42).c(b) + box(2, .14, .42).at(0, 2.86, 0).c(b)
        if k == 2:
            return m
        d = extrude(arc2(.58, 0, 180, 8, 0, 1.7) + [(-.58, 0), (.58, 0)], .1).c("wood") + sum(box(1.16, .1, .14).at(0, y, 0) for y in (.4, 1.4)).c("gunmetal") + torus(.08, .018, 8, 4).rx(90).at(.38, .95, .09).c("iron")
        return Obj(m).node("door", d, (-.58, 0, 0)).anim("open", {"door": [(0, (0, 0, 0)), (.8, (0, -100, 0))]})
    if k == 3:
        return box(2, 1.1, .3).c(a) + extrude(archway(2, 1.9, .8, 1.3, 6), .3).at(0, 1.1, 0).c(a) + cap + box(.95, .1, .44).at(0, 1.04, 0).c(b) + box(.05, 1.3, .05).cen(4, .2).at(0, 1.1, 0).c("gunmetal")
    if k == 4:
        return extrude([(-1, 0), (1, 0), (1, 3), (.35, 3), (.2, 2.4), (.42, 2.1), (.1, 1.7), (.02, 2.2), (-.15, 2.5), (-.05, 3), (-1, 3)], .3).c(a) + box(2, .18, .42).c(b) + sum(rock(.16, i, sub=0).at(-.2 + i * .22, 0, .35 + i % 2 * .15) for i in range(4)).c(b)
    if k == 5:
        return box(.46, 3, .46).c(a) + box(.56, .2, .56).c(b) + box(.56, .16, .56).at(0, 2.86, 0).c(b)
    return bricks(2, 1.1, .3, a, b, 3) + box(2, .12, .42).at(0, 1.05, 0).c(b) + box(2, .18, .42).c(b)


@model("dungeon stairs modular", v=STY)
def dungeon_stairs(a, b):
    return sum(box(2, .3 * (i + 1), .4).at(0, 0, .8 * 2.25 - .2 - i * .4).c(a if i % 2 else b) for i in range(10)) + box(.2, .3, 4).at(1, 0, 0).mx().c(b)


@model("dungeon pillar column", v={"stone": dict(k=0), "broken": dict(k=1), "marble": dict(k=0, a="marble", b="stone_light"), "fallen": dict(k=2, a="marble", b="stone_light"), "skull": dict(k=3)})
def pillar(k, a="stone", b="stone_dark"):
    base = box(.9, .2, .9, .02).c(b) + cyl(.4, .16, 12).at(0, .2, 0).c(b)
    if k == 1:
        return base + cyl(.31, 1.3, 12).at(0, .36, 0).map(lambda x, y, z: (x, y + (x * .8 + z * .3 if y > 1 else 0), z)).c(a) + rock(.25, 1, sub=0).at(.7, 0, .3).c(a) + rock(.16, 2, sub=0).at(.5, 0, .65).c(b)
    if k == 2:
        return (cyl(.31, 1.5, 12).c(a)).rz(90).ry(15).at(.7, .31, 0) + (cyl(.31, .8, 12).c(a)).rz(90).ry(-20).at(-1.0, .31, .2) + box(.7, .18, .7).rx(70).at(1.5, .3, .1).c(b)
    m = base + cyl(.31, 2.3, 12, .27).at(0, .36, 0).c(a) + cyl(.29, .16, 12, .4).at(0, 2.64, 0).c(b) + box(.9, .2, .9, .02).at(0, 2.8, 0).c(b)
    return m + skull_mesh().sc(1.6).at(0, 1.5, .22).rad(4) if k == 3 else m


def skull_mesh():
    m = ico(.1, 1).sc(1, .95, 1.1).at(0, .13, 0) + box(.11, .06, .09, .015).at(0, .0, .05)
    return m.c("bone") + ico(.028, 0).at(.038, .115, .088).mx().c("black") + cone(.014, .03, 3).at(0, .06, .1).c("black") + box(.004, .035, .005).cen(4, .022).at(0, .005, .095).c("black")


@model("bones horror undead", v={"skull": dict(k=0), "horned": dict(k=1), "pile": dict(k=2), "ribcage": dict(k=3), "skeleton": dict(k=4)}, limit=4000)
def bones(k):
    long = (cyl(.018, .36, 6).at(0, -.18, 0) + ico(.028, 0).at(.018, .19, 0).mx() + ico(.028, 0).at(.018, -.19, 0).mx()).rx(90).at(0, .03, 0).c("bone")
    ribs = sum(torus(.15 - abs(i - 2) * .012, .012, 9, 4, 300).ry(30).rx(8).at(0, i * .06, 0) for i in range(5)).sc(1.1, 1, .8).c("bone") + tube([(0, -.12, -.11), (0, .1, -.13), (0, .32, -.1)], .02, 5).c("bone")
    if k == 0:
        return skull_mesh()
    if k == 1:
        return skull_mesh().sc(1.5) + tube([(.1, .28, 0), (.24, .32, .02), (.3, .45, .06), (.26, .55, .1)], [.04, .032, .02, .004], 6).mx().c("stone_light")
    if k == 2:
        g = rng(6)
        return sum(long.rx(g.uniform(-20, 20)).ry(g.uniform(0, 360)).at(g.uniform(-.3, .3), .02 + i * .012, g.uniform(-.3, .3)) for i in range(16)) + skull_mesh().ry(20).at(0, .2, .08) + skull_mesh().rz(70).ry(-50).at(.3, .1, .2) + skull_mesh().rx(-30).ry(140).at(-.28, .08, -.1)
    if k == 3:
        return ribs.rx(-80).at(0, .16, 0)
    lay = ribs.rx(-90).at(0, .13, .05) + skull_mesh().rx(-80).at(0, .02, -.42)
    return lay + long.at(.27, 0, .0).mx() + long.ry(35).at(.36, 0, .32).mx() + long.sc(1, 1, 1.25).ry(8).at(.1, 0, .5).mx() + long.sc(1, 1, 1.2).at(.14, 0, .95).mx() + box(.22, .07, .1, .02).at(0, .02, .3).c("bone")


@model("trap dungeon hazard", v={"spikes": dict(k=0), "blade": dict(k=1), "arrows": dict(k=2), "plate": dict(k=3), "bear": dict(k=4), "boulder": dict(k=5), "flame": dict(k=6), "pit": dict(k=7)}, limit=3000)
def trap(k):
    if k == 0:
        o = Obj(box(1.9, .1, 1.9).c("stone_dark") + sum(cyl(.07, .02, 6).at(x, .1, z) for x in (-.7, -.23, .23, .7) for z in (-.7, -.23, .23, .7)).c("black"))
        s = cone(.05, .7, 5).cen(4, .467).cen(4, 0, 0, .467).c("steel")
        return o.node("spikes", s.at(0, .1, 0), (0, .1, 0)).anim("trigger", {"spikes": [(0, (0, 0, 0), (0, -.7, 0)), (.1, (0, 0, 0), (0, 0, 0)), (1, (0, 0, 0), (0, 0, 0)), (1.6, (0, 0, 0), (0, -.7, 0))]})
    if k == 1:
        o = Obj(box(.4, .2, .4).at(0, 3, 0).c("stone_dark"))
        b = cyl(.035, 2.1, 6).at(0, .9, 0).c("gunmetal") + extrude(arc2(.75, 200, 340, 12, 0, .95) + [(.1, .95), (-.1, .95)], .05, .02).c("steel")
        return o.node("blade", b, (0, 3, 0)).anim("swing", {"blade": [(0, (0, 0, -55)), (.6, (0, 0, 0)), (1.2, (0, 0, 55)), (1.8, (0, 0, 0)), (2.4, (0, 0, -55))]})
    if k == 2:
        return box(1.2, 1.2, .25, .02).c("stone") + sum(cyl(.06, .05, 8).rx(90).at(x, y, .1) for x in (-.35, 0, .35) for y in (.3, .6, .9)).c("black") + (cyl(.012, .5, 5).rx(90).at(0, 0, 0).c("wood_light") + cone(.03, .08, 4).rx(90).at(0, 0, .5).c("iron")).at(0, .6, .1)
    if k == 3:
        return Obj(box(1, .06, 1).c("stone_dark")).node("plate", box(.8, .08, .8, .015).at(0, .05, 0).c("stone_light") + cyl(.2, .02, 6).at(0, .12, 0).c("glow_red"), (0, .05, 0)).anim("press", {"plate": [(0, (0, 0, 0), (0, 0, 0)), (.15, (0, 0, 0), (0, -.06, 0))]})
    if k == 4:
        jaw = torus(.25, .014, 12, 4, 180).ry(-90) + sum(cone(.018, .07, 4).at(math.sin(a) * .25, 0, math.cos(a) * .25) for a in np.linspace(-1.4, 1.4, 8))
        o = Obj(cyl(.09, .03, 8).c("iron") + box(.6, .015, .04).c("gunmetal") + torus(.02, .006, 7, 4).cen(5, 0, 0, .045).at(.3, .01, .1).c("gunmetal"))
        return o.node("jaw_a", jaw.rx(-15).at(0, .02, 0).c("rust"), (0, .02, 0)).node("jaw_b", jaw.ry(180).rx(15).at(0, .02, 0).c("rust"), (0, .02, 0)).anim("snap", {"jaw_a": [(0, (0, 0, 0)), (.08, (-70, 0, 0))], "jaw_b": [(0, (0, 0, 0)), (.08, (70, 0, 0))]})
    if k == 5:
        return ico(1, 2).jit(.04, 3).c("stone") + ico(.12, 0).at(0, .97, 0).c("stone_dark")
    if k == 6:
        return box(.8, .8, .5, .05).c("stone_dark") + (skull_mesh().sc(2.2).at(0, .15, .2)) + lathe([(0, 0), (.1, .15), (.16, .5), (.08, .9), (0, 1.1)], 7).jit(.02, 1).rx(90).at(0, .35, .4).c("glow_orange") + lathe([(0, 0), (.06, .15), (.08, .4), (0, .7)], 6).rx(90).at(0, .35, .42).c("glow_yellow")
    return box(2, .12, .2).at(0, 0, .9).mz().c("stone") + box(.2, .12, 1.6).at(.9, 0, 0).mx().c("stone") + box(1.6, .02, 1.6).at(0, -1.3, 0).c("black") + (box(1.6, 1.3, .05).at(0, -1.3, .82).mz() + box(.05, 1.3, 1.6).at(.82, -1.3, 0).mx()).c("charcoal") + cone(.07, .6, 5).cen(4, .4).cen(4, 0, 0, .4).at(0, -1.3, 0).c("steel")


@model("grave cemetery horror", v={"round": dict(k=0), "cross": dict(k=1), "square": dict(k=2), "broken": dict(k=3), "celtic": dict(k=4), "open": dict(k=5)})
def gravestone(k):
    base = box(.8, .12, .35, .02).c("stone_dark")
    txt = (box(.3, .03, .02).at(0, .62, 0) + box(.22, .03, .02).at(0, .52, 0) + box(.26, .03, .02).at(0, .42, 0)).c("charcoal")
    if k == 0:
        return base + extrude(arc2(.29, 0, 180, 8, 0, .7) + [(-.29, .1), (.29, .1)], .14, .02).c("stone") + txt.at(0, 0, .066)
    if k == 1:
        return base + (box(.14, 1.1, .14, .02).at(0, .1, 0) + box(.6, .14, .14, .02).at(0, .75, 0)).c("stone")
    if k == 2:
        return base + box(.6, .85, .15, .03).at(0, .1, 0).rz(4).c("stone_light") + txt.rz(4).at(0, 0, .072) + tube([(-.25, .1, .09), (-.1, .4, .09), (-.2, .7, .09), (0, .92, .08)], .02, 4).c("moss")
    if k == 3:
        return base + extrude([(-.29, .1), (.29, .1), (.29, .45), (.12, .6), (.02, .5), (-.1, .72), (-.29, .62)], .14, .02).c("stone") + extrude([(0, 0), (.35, 0), (.3, .28), (.1, .25)], .13, .02).rx(-80).at(.25, .06, .35).c("stone")
    if k == 4:
        return base + (box(.16, 1.4, .15, .02).at(0, .1, 0) + box(.72, .16, .15, .02).at(0, 1.0, 0) + pipe(.27, .2, .11, 14).rx(90).at(0, 1.08, -.055)).c("stone") + ico(.06, 1).at(0, 1.08, .06).c("moss")
    m = gravestone(0).at(0, 0, -1.1)
    return m + (box(.25, .15, 1.9).at(.6, 0, .1).mx() + box(1.4, .15, .2).at(0, 0, 1.1) + ico(.5, 1).sc(.8, .55, 1.6).jit(.04, 2).at(1.15, .05, .1)).c("dirt") + box(1.0, .02, 1.9).at(0, 0, .1).c("black")


@model("coffin grave vampire horror", v={"closed": dict(k=0), "vampire": dict(k=1), "sarcophagus": dict(k=2)})
def coffin(k):
    o = [(-.22, 1), (.22, 1), (.38, .55), (.24, -1), (-.24, -1), (-.38, .55)]
    if k == 2:
        body = box(1.1, .8, 2.3, .04).c("sandstone") + box(1.2, .14, 2.4, .02).c("clay")
        lid = box(1.2, .16, 2.4, .04).at(0, .8, 0).c("sand") + ico(.2, 1).sc(1, .7, 1.1).at(0, 1.0, -.75).c("gold") + sect([(-.55, .95, 1.15, .62), (.3, .95, 1.1, .45), (.95, .95, 1.05, .3)], .3).c("gold") + box(.5, .22, .06, .01).at(0, .95, -.95).c("blue") + beam((-.2, 1.17, -.3), (.2, 1.17, 0), .05).c("blue") + beam((.2, 1.17, -.3), (-.2, 1.17, 0), .05).c("blue")
        return Obj(body).node("lid", lid, (0, .8, 0)).anim("open", {"lid": [(0, (0, 0, 0), (0, 0, 0)), (2, (0, 0, -12), (.75, -.1, 0))]})
    inner = [(x * .85, y * .93) for x, y in o]
    c, t = ("wood_dark", "brass") if k == 0 else ("black", "gold")
    body = slab(o, .08).c(c) + loft([[(x, y, -z) for x, z in o] for y in (0, .42)] + [[(x, y, -z) for x, z in inner] for y in (.42, .06)], cap=False, loop=False).c(c) + slab(inner, .04).at(0, .07, 0).c("red_dark")
    lid = slab(o, .07, .02).at(0, .42, 0).c(c) + (box(.06, .02, .7).at(0, .485, -.25) + box(.32, .02, .06).at(0, .485, -.4)).c(t)
    return Obj(body).node("lid", lid, (-.38, .42, 0)).anim("open", {"lid": [(0, (0, 0, 0)), (1.5, (0, 0, 110))]})


@model("altar religion ritual magic", v={"stone": dict(k=0), "blood": dict(k=1), "holy": dict(k=2), "summon": dict(k=3)})
def altar(k):
    if k == 3:
        s = [(math.sin(i * math.tau * 2 / 5) * 1.15, 0, math.cos(i * math.tau * 2 / 5) * 1.15) for i in range(5)]
        return cyl(1.5, .05, 20).c("charcoal") + (torus(1.2, .03, 24, 4) + torus(1.35, .02, 24, 4)).at(0, .06, 0).c("glow_red") + sum(beam(s[i], s[(i + 1) % 5], .05, .03) for i in range(5)).at(0, .06, 0).c("glow_red") + (cyl(.05, .2, 7).c("cream") + cone(.025, .09, 5).at(0, .2, 0).c("glow_orange")).at(0, .05, 1.28).rad(5)
    a, b = ("marble", "stone_light") if k == 2 else ("stone", "stone_dark")
    m = box(2.2, .15, 1.2, .02).c(b) + box(1.5, .75, .7, .03).at(0, .15, 0).c(a) + box(2.0, .16, 1.0, .03).at(0, .9, 0).c(b)
    cd = cyl(.04, .18, 7).c("cream") + cone(.022, .08, 5).at(0, .18, 0).c("glow_orange")
    m += cd.at(.85, 1.06, .1).mx()
    if k == 1:
        return m + slab(ngon(9, .4), .01).at(0, 1.06, 0).c("red_dark") + extrude([(-.12, 0), (.1, 0), (.06, -.5), (0, -.62), (-.05, -.4)], .02).at(.2, 1.06, .5).c("red_dark") + skull_mesh().at(-.45, 1.06, -.1)
    if k == 2:
        return m + box(.7, .02, 1.04).at(0, 1.055, 0).c("white") + box(.7, .5, .02).at(0, .57, .51).c("white") + (box(.05, .3, .02).at(0, .66, .52) + box(.2, .05, .02).at(0, .82, .52)).c("gold") + lathe([(.08, 0), (.02, .04), (.02, .12), (.09, .2), (.08, .28), (0, .2)], 9).at(0, 1.07, -.1).c("gold")
    return m


@model("dungeon prop prison", v={"cage": dict(k=0), "hanging": dict(k=1), "cell": dict(k=2), "chains": dict(k=3), "stocks": dict(k=4)}, limit=5000)
def prison(k):
    def chain(n, y0=0):
        return sum(torus(.035, .009, 7, 4).sc(1, 1, 1.4).rx(90).ry(90 * (i % 2)).at(0, y0 - i * .075, 0) for i in range(n)).c("gunmetal")
    if k in (0, 1):
        m = cyl(.55, .08, 12).c("gunmetal") + cyl(.55, .08, 12).at(0, 1.6, 0).c("gunmetal") + rod((0, 0, .5), (0, 1.65, .5), .02, 5).rad(14).c("iron") + pipe(.53, .48, .06, 12).at(0, .8, 0).c("gunmetal") + cone(.55, .35, 12).at(0, 1.68, 0).c("gunmetal")
        return m if k == 0 else m.at(0, .0, 0) + chain(14, 3.05)
    if k == 2:
        g = rod((-.4, 0, 0), (-.4, 2.2, 0), .025, 5).rep(5, .2).c("iron") + sum(box(.9, .07, .05).at(0, y, 0) for y in (.02, 1.0, 2.1)).c("gunmetal") + box(.14, .2, .1).at(.36, .95, 0).c("gunmetal")
        return Obj(rod((-.95, 0, 0), (-.95, 2.9, 0), .025, 5).rep(3, .2).mx().c("iron") + rod((-.36, 2.25, 0), (-.36, 2.9, 0), .025, 5).rep(5, .18).c("iron") + (box(2, .08, .07) + box(2, .08, .07).at(0, 2.88, 0) + box(2, .08, .07).at(0, 2.2, 0)).c("gunmetal")).node("door", g, (-.45, 0, 0)).anim("open", {"door": [(0, (0, 0, 0)), (.8, (0, -95, 0))]})
    if k == 3:
        cuff = pipe(.07, .055, .06, 9).c("iron")
        return (cyl(.07, .04, 8).rx(90).at(.35, 2, 0).c("gunmetal") + chain(8, 1.95).at(.35, 0, .05) + cuff.at(.35, 1.27, .05)).mx()
    return (box(.16, 1.5, .16).at(.7, 0, 0).mx() + box(.7, .1, .7).at(0, 0, 0).at(.7).mx()).c("wood_dark") + box(1.3, .5, .12, .01).at(0, .95, 0).c("wood") + (cyl(.12, .14, 10).rx(90).at(0, 1.2, -.07) + cyl(.06, .14, 8).rx(90).at(.38, 1.2, -.07).mx()).c("black") + box(1.32, .02, .13).at(0, 1.19, 0).c("black")


@model("dungeon fire light", v={"stone": dict(k=0), "iron": dict(k=1), "blue": dict(k=0, a="glow_blue", b="glow_cyan"), "green": dict(k=0, a="glow_green", b="lime")})
def brazier(k, a="glow_orange", b="glow_yellow"):
    fl = lathe([(.14, 0), (.22, .1), (.12, .36), (0, .62)], 7).jit(.025, 2).c(a) + lathe([(.08, 0), (.13, .12), (0, .42)], 5).at(.03, .02, .1).c(b)
    if k:
        return lathe([(.1, .8), (.34, 1.0), (.36, 1.1), (.3, 1.08), (0, .95)], 9).c("gunmetal") + rod((.1, .85, 0), (.36, 0, 0), .025, 5).rad(3).c("gunmetal") + fl.at(0, 1.02, 0)
    return lathe([(.35, 0), (.32, .12), (.14, .2), (.13, .6), (.4, .82), (.42, .95), (.33, .95), (0, .85)], 8).c("stone") + sum(rock(.09, i, sub=0).at(0, .86, .18).ry(i * 72) for i in range(5)).c("charcoal") + fl.at(0, .9, 0)


@model("mechanism switch dungeon puzzle", v={"lever": dict(k=0), "wheel": dict(k=1), "button": dict(k=2), "crystal": dict(k=3), "keyhole": dict(k=4)}, pivot="wall")
def switch(k):
    if k == 0:
        o = Obj(box(.3, .5, .08, .02).at(0, -.25, .04).c("stone_dark") + box(.06, .36, .1).at(0, -.18, .045).c("black"))
        return o.node("lever", (rod((0, 0, .04), (0, .1, .42), .02, 6).c("iron") + ico(.045, 1).at(0, .1, .42).c("red")).rx(-25), (0, 0, .04)).anim("pull", {"lever": [(0, (0, 0, 0)), (.4, (60, 0, 0))]})
    if k == 1:
        return Obj(cyl(.08, .2, 8).rx(90).c("stone_dark")).node("wheel", (torus(.3, .03, 14, 6).rx(90) + box(.04, .56, .04).at(0, -.28, 0) + box(.56, .04, .04).at(0, -.02, 0) + ico(.06, 1)).at(0, 0, .2).c("rust"), (0, 0, .2)).anim("turn", {"wheel": [(i * .5, (0, 0, 90 * i)) for i in range(5)]})
    if k == 2:
        return Obj(box(.4, .4, .06, .02).at(0, -.2, .03).c("stone_dark")).node("button", box(.24, .24, .08, .02).at(0, -.12, .09).c("glow_red"), (0, 0, .09)).anim("press", {"button": [(0, (0, 0, 0), (0, 0, 0)), (.1, (0, 0, 0), (0, 0, -.05))]})
    if k == 3:
        return box(.4, .6, .1, .03).at(0, -.3, .05).c("stone_dark") + lathe([(0, 0), (.08, .12), (.08, .22), (0, .36)], 6).at(0, -.18, .14).c("glow_cyan") + torus(.12, .015, 10, 4).at(0, -.1, .12).c("gold")
    return box(.5, .6, .1, .04).at(0, -.3, .05).c("gold") + (cyl(.06, .02, 9).rx(90).at(0, .05, .09) + extrude([(-.03, 0), (.03, 0), (.055, -.17), (-.055, -.17)], .02).at(0, .04, .1)).c("black")


@model("throne royal seat", v={"gold": dict(a="gold", b="red"), "stone": dict(a="stone", b="blue_dark"), "dark": dict(a="obsidian", b="red_dark", sk=1), "ice": dict(a="ice", b="sky")})
def throne(a, b, sk=0):
    m = box(1.5, .2, 1.4, .02).c(a) + box(1.0, .4, .85, .02).at(0, .2, 0).c(a) + box(.8, .1, .7, .03).at(0, .58, .04).c(b)
    m += extrude([(-.5, 0), (.5, 0), (.5, 1.4), (.3, 1.6), (0, 1.95), (-.3, 1.6), (-.5, 1.4)], .16, .03).at(0, .2, -.42).c(a) + box(.66, 1.0, .06, .02).at(0, .7, -.32).c(b) + box(.14, .45, .8, .02).at(.47, .58, 0).mx().c(a) + ico(.09, 1).at(.47, 1.06, .38).mx().c(a) + cone(.06, .3, 5).at(.5, 1.55, -.42).mx().c(a)
    return m + (skull_mesh().sc(1.3).at(.47, .98, .3).mx() + skull_mesh().sc(1.6).at(0, 1.72, -.32) if sk else ico(.08, 0).at(0, 1.85, -.32).c("glow_red" if a == "gold" else "glow_cyan"))


@model("statue decoration", v={"angel": dict(k=0), "knight": dict(k=1), "gargoyle": dict(k=2), "obelisk": dict(k=3), "face": dict(k=4), "bust": dict(k=5)}, limit=3000)
def statue(k):
    p = box(.9, .5, .9, .04).c("stone_dark") + box(.75, .1, .75).at(0, .5, 0).c("stone")
    s, y = "stone_light", .6
    if k == 0:
        w = extrude([(0, 0), (.25, .5), (.75, .85), (.7, .3), (.5, -.1), (.2, -.3)], .05, .015).at(.08, .95, -.14).mx()
        return p + (lathe([(.3, 0), (.22, .5), (.13, .85), (.17, 1.15), (.06, 1.3)], 9) + ico(.12, 1).at(0, 1.43, 0) + w + tube([(.16, 1.12, 0), (.2, .9, .12), (.02, 1.0, .24)], .045, 5).mx() + torus(.12, .012, 12, 4).at(0, 1.62, 0)).at(0, y, 0).c(s)
    if k == 1:
        return p + (box(.14, .65, .16, .03).at(.1, 0, 0).mx() + box(.42, .55, .26, .05, .95).at(0, .62, 0) + box(.12, .5, .13, .03).at(.28, .62, .0).mx() + ico(.13, 1).at(0, 1.32, 0) + box(.06, 1.0, .02).at(0, .1, .22) + box(.24, .04, .04).at(0, .95, .22) + box(.04, .2, .04).at(0, .97, .22)).at(0, y, 0).c("stone")
    if k == 2:
        w = extrude([(0, 0), (.3, .55), (.75, .6), (.6, .35), (.62, .1), (.4, .12), (.35, -.12), (.15, -.05)], .04, .01).at(.1, .45, -.12).mx()
        return p + (ico(.27, 1).sc(1, 1.1, .9).at(0, .35, 0) + ico(.16, 1).at(0, .75, .14) + cone(.04, .16, 5).at(.08, .86, .1).mx() + ico(.12, 0).at(.2, .12, .12).mx() + box(.1, .25, .1).at(.12, 0, .24).mx() + w).at(0, y, 0).c("slate") + ico(.025, 0).at(.055, y + .78, .28).mx().c("glow_red")
    if k == 3:
        return box(1.2, .3, 1.2, .03).c("clay") + box(.8, 3.4, .8, 0, .6).at(0, .3, 0).c("sandstone") + cyl(.345, .5, 4, .01).at(0, 3.7, 0).c("gold") + sum(box(.2, .06, .02).at(0, .9 + i * .35, .38 - i * .016) for i in range(6)).rad(4).c("clay")
    if k == 4:
        return box(1.1, 2.4, .9, .15, .85).c("stone") + box(.8, .22, .3, .05).at(0, 1.55, .35).c("stone") + box(.22, .75, .3, .05).at(0, .9, .42).c("stone") + box(.24, .16, .1).at(.24, 1.36, .38).mx().c("black") + box(.5, .1, .12).at(0, .6, .4).c("stone_dark")
    return p + (lathe([(.12, 0), (.1, .1), (.26, .22), (.3, .38), (.1, .5), (.08, .6)], 9).sc(1, 1, .7) + ico(.16, 1).sc(.9, 1.15, 1).at(0, .74, .02) + box(.03, .06, .05).at(0, .72, .17)).at(0, y, 0).c("marble")


@model("library furniture dungeon", v={"full": dict(k=0), "empty": dict(k=1), "messy": dict(k=2)}, limit=3000)
def bookcase(k):
    m = (box(1.6, 2.2, .04).at(0, 0, -.19) + box(.06, 2.2, .4).at(.8, 0, 0).mx() + sum(box(1.6, .05, .4).at(0, y, 0) for y in (.05, .55, 1.05, 1.55, 2.15))).c("wood_dark")
    g = rng(8)
    cols = ("red_dark", "blue_dark", "pine", "maroon", "amber", "purple", "teal", "leather")
    for y in ((.1, .6, 1.1, 1.6) if k != 1 else ()):
        x = -.72
        while x < .68:
            w, h = g.uniform(.04, .08), g.uniform(.28, .4)
            if k == 0 or g.uniform() < .6:
                m += box(w - .004, h, .26).rz(g.uniform(-9, 9) if k == 2 else 0).at(x + w / 2, y, .02).c(cols[int(g.integers(8))])
            x += w
    return m


@model("spider web horror", v={"corner": dict(k=0), "round": dict(k=1), "egg": dict(k=2)}, pivot="wall")
def cobweb(k):
    if k == 2:
        return ico(.25, 1).sc(1, 1.4, 1).jit(.015, 1).c("cream") + sum(rod((0, .1, 0), (math.sin(a) * .5, .5, math.cos(a) * .3), .006, 3) for a in np.linspace(0, 6, 8)).c("white")
    a = np.linspace(0, math.pi / 2, 5) if k == 0 else np.linspace(0, math.tau, 9)
    m = sum(rod((0, 0, 0), (math.cos(t), math.sin(t), 0), .005, 3) for t in a)
    for r in (.25, .45, .65, .85):
        m += tube([(math.cos(t) * r * q, math.sin(t) * r * q, 0) for i, t in enumerate(np.linspace(a[0], a[-1], 2 * len(a) - 1)) for q in [1 if i % 2 == 0 else .88]], .004, 3)
    return m.c("white")
