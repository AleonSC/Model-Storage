"""Platformer blocks and platforms, spinning pickups, animated hazards, springs, pipes, goals, match-3 gems, falling blocks and arcade cabinets."""
from font import text
from kit import *


def spin(m, y=.5, t=2.0, bob=.08):
    """Pickup that turns and bobs for ever."""
    k = [(i * t / 4, (0, 90 * i, 0), (0, bob * (i % 2), 0)) for i in range(5)]
    return Obj(None).node("item", m.at(0, y, 0), (0, y, 0)).anim("spin", {"item": k})


def drip(c, top, h=.95, w=1.0):
    """Cube with a thick top layer that hangs over the edge in uneven teeth."""
    b = box(w, h, w, .02).c(c) + box(w + .06, .16, w + .06, .03).at(0, h - .11, 0).c(top)
    g = rng(3)
    n = max(3, int(w * 5))
    t = sum(box(w / n * .8, d := float(g.uniform(.06, .2)), .05, .01).at(-w / 2 + w * (i + .5) / n, h - .08 - d, w / 2 + .005) for i in range(n)).c(top)
    return b + t.rad(4)


@model("platformer block tile cube terrain", v={"grass": dict(k=0), "dirt": dict(k=1), "sand": dict(k=2), "snow": dict(k=3), "stone": dict(k=4), "ice": dict(k=5), "lava": dict(k=6), "brick": dict(k=7), "question": dict(k=8), "used": dict(k=9), "wood": dict(k=10), "metal": dict(k=11), "candy": dict(k=12), "chocolate": dict(k=13), "crumble": dict(k=14), "glass": dict(k=15), "hazard": dict(k=16), "arrow": dict(k=17), "exclaim": dict(k=18), "star": dict(k=19), "tnt": dict(k=20), "bounce": dict(k=21), "numbered": dict(k=22), "slope": dict(k=23), "half": dict(k=24), "corner": dict(k=25)})
def block(k):
    face = lambda m: m.at(0, 0, .5).rad(4)
    if k == 0:
        return drip("bark", "grass")
    if k == 1:
        return box(1, 1, 1, .02).c("bark") + face(sum(rock(.07, i, sub=0).rx(90).at(x, y, -.02) for i, (x, y) in enumerate(((-.25, .7), (.2, .4), (-.1, .2), (.3, .8))))).c("wood_dark")
    if k == 2:
        return drip("sandstone", "sand")
    if k == 3:
        return drip("ice", "snow")
    if k == 4:
        return box(.94, .94, .94).at(0, .03, 0).c("slate") + sum(box(.47, .3, 1.0, .03).at(x, y, 0) + box(1.0, .3, .47, .03).at(0, y, x) for x, y in ((-.25, .02), (.25, .02), (-.25, .68), (.25, .68))).c("stone") + box(1.0, .3, 1.0, .03).at(0, .35, 0).c("stone_light")
    if k == 5:
        return box(1, 1, 1, .05).c("glass_blue") + box(.8, .8, .8, .1).at(0, .1, 0).c("ice") + face(beam((-.3, .55, 0), (0, .85, 0), .06, .012) + beam((-.05, .45, 0), (.25, .75, 0), .03, .012)).c("white")
    if k == 6:
        return box(1, .85, 1).c("lava") + sum(rock(.13, i, sub=0).at(x, .82, z) for i, (x, z) in enumerate(((-.3, .3), (.25, .1), (-.1, -.3), (.35, -.35)))).c("obsidian") + face(sum(box(w, .14, .06).at(x, y, 0) for x, y, w in ((-.2, .05, .6), (.3, .3, .4), (-.35, .45, .3)))).c("obsidian")
    if k == 7:
        return box(.94, .98, .94).at(0, .01, 0).c("cream") + sum((box(.47, .22, 1, .015).cen(2, .5) if r % 2 == 0 else box(1, .22, .47, .015).cen(2, 0, 0, .5)).at(0, .015 + r * .25, 0) for r in range(4)).c("brick")
    if k in (8, 9, 18, 19):
        c, d = (("yellow", "orange") if k in (8, 19) else ("wood", "wood_dark")) if k != 18 else ("red", "red_dark")
        b = box(1, 1, 1, .06).c(c) + face(ico(.035, 0).cen(2, .8).at(0, .1, 0) + ico(.035, 0).cen(2, .8).at(0, .9, 0)).c(d) + face((box(.9, .05, .02).at(0, .03, 0) + box(.9, .05, .02).at(0, .92, 0))).c(d)
        return b + (face(text("?", .56, .04).at(0, .22, 0)).c("white") if k == 8 else (face(extrude(star(5, .3, .14), .04).at(0, .48, 0)).c("white") if k == 19 else (face(box(.13, .34, .04, .01).at(0, .42, 0) + box(.13, .12, .04, .01).at(0, .22, 0)).c("white") if k == 18 else Mesh())))
    if k == 10:
        return box(.92, .92, .92).at(0, .04, 0).c("wood_dark") + face((box(.14, 1, .06).at(.43, 0, -.03).mx() + box(.72, .14, .06).at(0, 0, -.03) + box(.72, .14, .06).at(0, .86, -.03) + beam((-.36, .14, -.05), (.36, .86, -.05), .12, .05))).c("wood") + box(1, .05, 1).at(0, .95, 0).c("wood")
    if k == 11:
        return box(1, 1, 1, .04).c("steel") + face(box(.76, .76, .03, .03).at(0, .12, 0)).c("iron") + face(ico(.03, 0).cen(2, .84).at(0, .08, .0) + ico(.03, 0).cen(2, .84).at(0, .92, 0)).c("silver") + box(.76, .02, .76).at(0, 1, 0).c("iron")
    if k == 12:
        return drip("hotpink", "white") + (box(.1, .7, .02).cen(3, .32).at(0, .06, .5)).rad(4).c("pink") + sum(ico(.05, 0).at(x, 1.03, z).c(q) for x, z, q in ((-.3, .2, "red"), (.2, .3, "cyan"), (.3, -.25, "yellow"), (-.15, -.3, "lime")))
    if k == 13:
        return box(1, .92, 1, .02).c("chocolate") + box(.44, .08, .44, .05).cen(2, .49).cen(2, 0, 0, .49).at(0, .92, 0).c("chocolate") + face(box(.44, .4, .04, .03).cen(2, .49).at(0, .04, 0) + box(.44, .4, .04, .03).cen(2, .49).at(0, .5, 0)).c("wood_dark")
    if k == 14:
        g = rng(2)
        return sum(box(.32, .32, .32, .04).ry(g.uniform(-6, 6)).rz(g.uniform(-5, 5)).at(-.33 + i * .33, .01 + j * .33, -.33 + l * .33).c(("sandstone", "sand", "stone_light")[int(g.integers(3))]) for i in range(3) for j in range(3) for l in range(3) if not (i == 1 and j == 1 and l == 1) and g.random() > .08)
    if k == 15:
        return box(.98, .98, .98).at(0, .01, 0).c("glass") + (box(.05, 1, .05).at(.475, 0, .475)).mx().mz().c("white") + (box(1, .05, .05).at(0, 0, .475).mz() + box(.05, .05, 1).at(.475, 0, 0).mx()).rep(2, 0, .95, 0).c("white")
    if k == 16:
        return box(1, 1, 1, .02).c("yellow") + face(sum(extrude([(-.12, 0), (.04, 0), (.22, .3), (.06, .3)], .01).at(-.34 + i * .32, y, 0) for i in range(3) for y in (.02, .68))).c("black") + face(box(.96, .34, .012).at(0, .33, 0)).c("yellow")
    if k == 17:
        return box(1, 1, 1, .04).c("blue") + face(extrude([(-.12, -.3), (.12, -.3), (.12, .02), (.3, .02), (0, .34), (-.3, .02), (-.12, .02)], .04).at(0, .48, 0)).c("white")
    if k == 20:
        return box(1, 1, 1, .02).c("red") + box(1.02, .34, 1.02).at(0, .33, 0).c("white") + face(text("TNT", .22, .03).at(0, .39, .01)).c("black") + face(box(.03, .3, .01).cen(5, .2)).c("red_dark") + tube([(0, .98, 0), (.05, 1.12, 0), (.14, 1.18, .03)], .025, 5).c("cream") + ico(.05, 0).at(.15, 1.19, .03).c("glow_orange")
    if k == 21:
        o = Obj(box(1, .4, 1, .04).c("purple") + pipe(.3, .2, .02, 14).at(0, .4, 0).c("violet"))
        cl = sum(torus(.24, .035, 12, 5).at(0, .45 + i * .09, 0) for i in range(4)).c("silver")
        return Obj(o.body + cl).node("top", box(1, .2, 1, .06).at(0, .8, 0).c("hotpink") + extrude(star(5, .28, .13), .03).rx(90).at(0, 1.01, 0).c("white"), (0, .8, 0)).anim("bounce", {"top": [(0, (0, 0, 0), (0, 0, 0)), (.08, (0, 0, 0), (0, -.25, 0)), (.2, (0, 0, 0), (0, .25, 0)), (.35, (0, 0, 0), (0, -.08, 0)), (.5, (0, 0, 0), (0, 0, 0))]})
    if k == 22:
        return box(1, 1, 1, .08).c("cream") + sum(text(str(i + 1), .5, .04).at(0, .25, .5).ry(90 * i) for i in range(4)).c("navy") + text("5", .5, .04).rx(-90).at(0, 1.0, .25).c("navy")
    if k == 23:
        return wedge(1, 1, 1).c("bark").ctop("grass", .5) + (box(1.06, .12, 1.45, .02).rx(45).at(0, .5 - .04, 0)).c("grass")
    if k == 24:
        return drip("bark", "grass", .45)
    return extrude([(-.5, -.5), (.5, -.5)] + arc2(1, 0, 90, 7, -.5, -.5)[1:], .84).rx(90).at(0, .42, 0).c("bark") + extrude([(-.5, -.5), (.53, -.5)] + arc2(1.03, 0, 90, 7, -.5, -.5)[1:], .16, .03).rx(90).at(0, .92, 0).c("grass")


@model("platformer platform tile", v={n: dict(k=i) for i, n in enumerate(("grass_long", "grass_round", "sand_long", "snow_long", "stone_long", "moving", "falling", "cloud", "conveyor", "seesaw", "rotating", "log", "bridge", "metal_grate", "ice_float", "lilypad", "leaf", "mushroom", "ring", "glass", "candy", "balloon", "ladder", "rope", "zipline", "elevator"))}, limit=3500)
def platform(k):
    if k in (0, 2, 3):
        c, t = {0: ("bark", "grass"), 2: ("sandstone", "sand"), 3: ("ice", "snow")}[k]
        return box(3, .5, 1, .03).c(c) + box(3.08, .16, 1.08, .04).at(0, .42, 0).c(t) + (box(.17, .13, .05, .01).cen(12, .25).at(0, .32, .505)).mz().c(t) + sum(cone(.14, d, 5).rx(180).at(x, .02, z) for x, z, d in ((-1.1, .1, .4), (-.4, -.1, .6), (.4, .15, .5), (1.05, -.1, .35))).c(c)
    if k == 1:
        return lathe([(0, 0), (.3, .15), (.7, .55), (1.0, .8), (1.0, .9)], 14).jit(.03, 1).c("bark") + lathe([(1.02, .8), (1.08, .88), (1.06, 1.0), (.9, 1.04), (0, 1.04)], 14).c("grass")
    if k == 4:
        return box(3, .4, 1).c("slate") + box(.96, .44, 1.04, .04).cen(3, 1.0).at(0, .02, 0).c("stone")
    if k == 5:
        return Obj(box(4.2, .06, .1).at(0, .1, 0).c("iron") + (cyl(.12, .1, 10).at(2.1, .08, 0)).mx().c("steel")).node("deck", box(1.6, .2, 1, .05).at(0, .2, 0).c("orange") + box(1.62, .06, 1.02).at(0, .27, 0).c("yellow") + extrude([(-.55, 0), (-.3, .18), (-.3, .07), (.3, .07), (.3, .18), (.55, 0), (.3, -.18), (.3, -.07), (-.3, -.07), (-.3, -.18)], .02).rx(90).at(0, .405, 0).c("white"), (0, .3, 0)).anim("move", {"deck": [(0, (0, 0, 0), (-1.2, 0, 0)), (2, (0, 0, 0), (1.2, 0, 0)), (4, (0, 0, 0), (-1.2, 0, 0))]})
    if k == 6:
        return Obj(None).node("deck", sum(box(.38, .2, 1, .02).at(-.6 + i * .4, (i % 2) * .02, 0).c("wood" if i % 2 else "wood_light") for i in range(4)) + (box(1.5, .06, .08).at(0, -.05, .3)).mz().c("wood_dark") + extrude(ngon(3, .2, 0), .02).rx(90).at(0, .225, 0).c("red"), (0, .1, 0)).anim("fall", {"deck": [(0, (0, 0, 0), (0, 0, 0)), (.1, (0, 0, 3), (.03, 0, 0)), (.2, (0, 0, -3), (-.03, 0, 0)), (.3, (0, 0, 3), (.03, 0, 0)), (.4, (0, 0, -3), (-.03, 0, 0)), (.5, (0, 0, 0), (0, 0, 0)), (1.2, (0, 0, 12), (0, -4, 0))]})
    if k == 7:
        return sum(ico(r, 1).sc(1, .65, 1).at(x, y, z) for x, y, z, r in ((0, .3, 0, .5), (.55, .27, .05, .4), (-.55, .27, 0, .4), (.95, .2, 0, .26), (-.95, .2, .05, .26), (.25, .25, .3, .35), (-.3, .25, -.25, .36))).map(lambda x, y, z: (x, min(y, .5), z)).c("white")
    if k == 8:
        ch = extrude([(-.12, -.05), (.0, -.05), (.12, .1), (0, .1)], .4).rx(90)
        return Obj(box(3, .26, .96, .02).at(0, .06, 0).c("black") + (box(3.1, .3, .08, .02).at(0, .05, .5)).mz().c("steel") + (cyl(.06, .02, 8).rx(90).at(0, .2, .54)).cen(5, .7).mz().c("yellow") + (box(.2, .1, .8).at(1.2, 0, 0)).mx().c("iron")).node("arrows", sum((beam((0, 0, .3), (.2, 0, 0), .08, .02) + beam((0, 0, -.3), (.2, 0, 0), .08, .02)).at(-1.25 + i * .5, .325, 0) for i in range(5)).c("yellow"), (0, .3, 0)).anim("run", {"arrows": [(0, (0, 0, 0), (0, 0, 0)), (.5, (0, 0, 0), (.48, 0, 0))]})
    if k == 9:
        return Obj(cone(.4, .62, 4).ry(45).sc(1, 1, 1.2).c("stone")).node("plank", box(3.2, .12, .8, .02).at(0, .58, 0).c("wood") + (box(.12, .14, .82).at(1.3, .57, 0)).mx().c("red"), (0, .62, 0)).anim("tilt", {"plank": [(0, (0, 0, 18)), (1.2, (0, 0, -18)), (2.4, (0, 0, 18))]})
    if k == 10:
        return Obj(cyl(.12, 1.2, 8).c("iron") + cyl(.35, .1, 12).c("iron")).node("arms", cyl(.22, .24, 10).at(0, 1.2, 0).c("red") + (box(1.0, .16, .8, .04).at(1.5, 1.24, 0).c("yellow") + box(1.2, .1, .14).at(.6, 1.26, 0).c("steel")).rad(3), (0, 1.3, 0)).anim("spin", {"arms": [(i * .8, (0, 90 * i, 0)) for i in range(5)]})
    if k == 11:
        return Obj(None).node("log", cyl(.35, 3, 12).at(0, -1.5, 0).rz(90).at(0, .35, 0).c("bark") + (cyl(.31, .02, 12).rz(-90).at(1.5, .35, 0)).mx().c("wood_light") + (pipe(.2, .16, .025, 12).rz(-90).at(1.5, .35, 0)).mx().c("wood"), (0, .35, 0)).anim("roll", {"log": [(i * .4, (90 * i, 0, 0)) for i in range(5)]})
    if k == 12:
        P = lambda x: .5 - .3 * math.cos(x / 2 * math.pi / 2)
        return sum(box(.26, .07, 1).at(x, P(x), 0) for x in np.linspace(-1.85, 1.85, 13)).c("wood") + (tube([(x, P(x) + .6, .48) for x in np.linspace(-2, 2, 9)], .03, 5) + sum(rod((x, P(x), .48), (x, P(x) + .6, .48), .018, 4) for x in np.linspace(-1.5, 1.5, 5))).mz().c("sand") + (cyl(.08, 1.3, 7).at(2.05, 0, .48)).mx().mz().c("wood_dark")
    if k == 13:
        return (box(2, .12, .08).at(0, 0, .46).mz() + box(.08, .12, 1).at(.96, 0, 0).mx()).c("yellow") + (box(1.9, .05, .03).cen(7, 0, 0, .12) + box(.03, .05, .9).cen(13, .14)).at(0, .05, 0).c("steel")
    if k == 14:
        return extrude([(-.9, -.4), (-.3, -.75), (.5, -.7), (.95, -.2), (.8, .5), (.1, .75), (-.7, .6)], .3, .05).rx(90).at(0, .15, 0).c("ice").ctop("snow")
    if k == 15:
        return extrude([(0, 0)] + arc2(.9, 15, 345, 16), .06, .01).rx(90).at(0, .03, 0).c("leaf") + (rod((0, .06, 0), (.75, .06, 0), .02, 4)).ry(30).rad(5).c("grass") + (cone(.06, .2, 4).rx(35).at(0, .05, .06)).rad(7).at(-.3, 0, .3).c("pink") + ico(.05, 0).at(-.3, .12, .3).c("yellow")
    if k == 16:
        return tube(curve([(-1, .5, 0), (-.6, .3, 0), (0, .2, 0), (.8, .3, 0)]), .05, 5).c("leaf_dark") + loft([[(x, y + .02, w), (x, y - .02, w), (x, y - .06, 0), (x, y - .02, -w), (x, y + .02, -w), (x, y + .0, 0)][::-1] for x, y, w in ((-.55, .33, .05), (-.2, .3, .45), (.3, .28, .55), (.8, .32, .4), (1.2, .42, .04))]).c("grass")
    if k == 17:
        return lathe([(.18, 0), (.14, .4), (.16, .9)], 10).c("cream") + lathe([(.16, .82), (.85, .88), (.95, 1.0), (.75, 1.16), (0, 1.22)], 14).c("red") + (cyl(.13, .02, 9).at(0, 1.14, .52)).rad(5).c("white") + cyl(.2, .02, 9).at(0, 1.21, 0).c("white")
    if k == 18:
        return pipe(1.1, .65, .25, 20).c("violet") + pipe(1.12, .95, .06, 20).at(0, .21, 0).c("cyan") + (box(.12, .28, .5).at(.87, -.01, 0)).rad(4).c("purple")
    if k == 19:
        return box(2, .12, 1, .01).at(0, .02, 0).c("glass_blue") + (box(2.04, .16, .06).at(0, 0, .5).mz() + box(.06, .16, 1.06).at(1.0, 0, 0).mx()).c("white")
    if k == 20:
        return cyl(.9, .25, 18, b=.05).c("cream") + cyl(.88, .1, 18, b=.04).at(0, .22, 0).c("hotpink") + sum(box(.06, .04, .2).ry(i * 50).at(math.sin(i * 2.4) * .25 * i ** .5, .315, math.cos(i * 2.4) * .25 * i ** .5).c(("yellow", "cyan", "white", "lime")[i % 4]) for i in range(1, 11))
    if k == 21:
        return Obj(None).node("all", box(.9, .1, .9, .03).c("wood") + (rod((.4, .1, .4), (.12, .75, .12), .015, 4)).mx().mz().c("cream") + (ico(.45, 2).sc(1, 1.15, 1).at(0, 1.2, 0)).c("red") + cone(.1, .1, 7).at(0, .62, 0).c("red_dark"), (0, 0, 0)).anim("hover", {"all": [(0, (0, 0, 0), (0, 0, 0)), (1.5, (0, 0, 2), (0, .3, 0)), (3, (0, 0, 0), (0, 0, 0))]})
    if k == 22:
        return (box(.08, 3, .08).at(.28, 0, 0)).mx().c("wood") + box(.6, .06, .07).rep(9, 0, .33, 0).at(0, .15, 0).c("wood_light")
    if k == 23:
        return tube([(0, y, .02 * math.sin(y * 5)) for y in np.linspace(.1, 3, 10)], .04, 6).c("sand") + ico(.08, 1).at(0, .1, 0).c("sand") + sum(torus(.045, .015, 7, 4).at(0, y, .02 * math.sin(y * 5)) for y in (.6, 1.2, 1.8, 2.4)).c("wood")
    if k == 24:
        return Obj(cyl(.08, 2.4, 8).at(-2.5, 0, 0).c("wood_dark") + cyl(.08, 1.6, 8).at(2.5, 0, 0).c("wood_dark") + rod((-2.5, 2.3, 0), (2.5, 1.5, 0), .015, 4).c("iron")).node("handle", (cyl(.06, .05, 10).rx(90).at(0, .02, -.025).c("silver") + box(.04, .3, .03).at(0, -.28, 0).c("red") + cyl(.025, .4, 7).at(0, -.2, 0).rx(90).at(0, -.28, 0).c("black")).at(-2.2, 2.25, 0), (-2.2, 2.25, 0)).anim("ride", {"handle": [(0, (0, 0, 0), (0, 0, 0)), (1.5, (0, 0, -9), (4.4, -.704, 0))]})
    return Obj((box(.12, 3, .12).at(.95, 0, -.45)).mx().c("steel") + box(2.02, .12, .12).at(0, 2.95, -.45).c("steel")).node("cab", box(1.7, .14, 1, .02).c("yellow") + (rod((.8, .1, .45), (.8, .95, .45), .025, 5)).mx().c("steel") + rod((-.8, .95, .45), (.8, .95, .45), .025, 5).c("steel"), (0, 0, 0)).anim("ride", {"cab": [(0, (0, 0, 0), (0, 0, 0)), (2, (0, 0, 0), (0, 2, 0)), (3, (0, 0, 0), (0, 2, 0)), (5, (0, 0, 0), (0, 0, 0))]})


@model("pickup collectible powerup item platformer casual", v={n: dict(k=i) for i, n in enumerate(("star", "heart", "coin", "bolt", "shield", "magnet", "clock", "gift", "trophy", "medal", "power_mushroom", "fire_flower", "wing", "bomb", "sneaker", "keycard", "question", "gem_big", "crate", "ammo", "health", "fuel", "wrench", "jetpack", "double", "ghost", "lightbulb", "ticket", "egg", "crown", "music", "snowflake", "diamond_ring", "potion"))}, pivot="base", limit=2000)
def pickup(k):
    E = lambda p, d=.12, b=.03: extrude(p, d, b)
    if k == 0:
        return spin(E(star(5, .34, .17), .16, .05).c("yellow"))
    if k == 1:
        return spin(E([(x * .62, y * .62) for x, y in HEART], .18, .05).c("red") + ico(.05, 0).at(-.16, .13, .08).c("pink"))
    if k == 2:
        return spin(cyl(.3, .08, 18, b=.02).at(0, -.04, 0).rx(90).c("gold") + cyl(.23, .1, 18).at(0, -.05, 0).rx(90).c("yellow") + E(star(5, .15, .07), .13, 0).c("gold"))
    if k == 3:
        return spin(E([(.08, .36), (-.2, -.02), (-.02, -.02), (-.1, -.36), (.2, .06), (.02, .06), (.14, .36)], .12).c("glow_yellow"))
    if k == 4:
        sh = [(0, -.34), (.2, -.18), (.28, .05), (.28, .28), (0, .34), (-.28, .28), (-.28, .05), (-.2, -.18)]
        return spin(E(sh, .12).c("silver") + E([(x * .8, y * .8) for x, y in sh], .15).c("blue") + E([(-.05, -.16), (.05, -.16), (.05, -.02), (.16, -.02), (.16, .08), (.05, .08), (.05, .2), (-.05, .2), (-.05, .08), (-.16, .08), (-.16, -.02), (-.05, -.02)], .18, 0).c("white"))
    if k == 5:
        return spin(E(arc2(.28, 180, 360, 12) + [(.28, .22), (.13, .22)] + arc2(.13, 0, -180, 10) + [(-.13, .22), (-.28, .22)], .15, .02).at(0, .02, 0).c("red") + (box(.16, .1, .16, .01).at(.205, .23, 0)).mx().c("silver"))
    if k == 6:
        return spin(cyl(.29, .1, 18).at(0, -.05, 0).rx(90).c("teal") + cyl(.24, .12, 18).at(0, -.06, 0).rx(90).c("white") + (rod((0, 0, .065), (0, .16, .065), .018, 4) + rod((0, 0, .065), (.11, .05, .065), .018, 4) + ico(.03, 0).at(0, 0, .065)).mz().c("black") + cyl(.04, .06, 8).at(0, .28, 0).c("gold"))
    if k == 7:
        return spin(box(.5, .34, .5, .02).at(0, -.27, 0).c("hotpink") + box(.55, .12, .55, .02).at(0, .06, 0).c("hotpink") + (box(.1, .46, .56).at(0, -.275, 0) + box(.56, .46, .1).at(0, -.275, 0)).c("yellow") + (torus(.08, .03, 10, 5).rx(90).sc(1.2, .8, 1).at(.1, .25, 0)).mx().c("yellow") + ico(.045, 0).at(0, .21, 0).c("yellow"))
    if k == 8:
        return spin(lathe([(.17, -.34), (.17, -.28), (.05, -.24), (.04, -.12), (.14, -.02), (.21, .14), (.22, .32), (.19, .32), (.17, .15), (0, 0)], 14).c("gold") + (torus(.1, .025, 10, 5, 200).rx(90).rz(-10).at(.2, .16, 0)).mx().c("gold") + E(star(5, .08, .035), .02, 0).at(0, .16, .205).c("white"))
    if k == 9:
        return spin(cyl(.2, .06, 16, b=.015).at(0, -.03, 0).rx(90).at(0, -.12, 0).c("gold") + text("1", .2, .02).at(0, -.22, .03).mz().c("white") + (E([(-.05, 0), (.05, 0), (.05, .3), (-.05, .3)], .02, 0).rz(-22).at(.04, .06, 0).c("red") + E([(-.05, 0), (.05, 0), (.05, .3), (-.05, .3)], .025, 0).rz(22).at(-.04, .06, 0).c("blue")))
    if k == 10:
        return spin(lathe([(.13, -.3), (.16, -.2), (.13, -.02)], 10).c("cream") + (ico(.03, 0).sc(.6, 1.4, .6).at(.055, -.14, .14)).mx().c("black") + lathe([(.12, -.04), (.33, 0), (.32, .12), (.2, .27), (0, .31)], 14).c("green") + (cyl(.09, .03, 9).rx(58).at(0, .15, .245)).rad(5).c("white"))
    if k == 11:
        return spin(tube([(0, -.34, 0), (0, -.05, 0)], .03, 6).c("green") + (E([(0, 0), (.14, .08), (.26, .2), (.1, .16)], .03, 0).at(.0, -.3, 0)).mx().c("green") + E(ngon(12, .24), .08, .02).at(0, .12, 0).c("red") + E(ngon(12, .18), .1, .02).at(0, .12, 0).c("orange") + E(ngon(12, .12), .12, .02).at(0, .12, 0).c("yellow") + (ico(.022, 0).sc(.6, 1.6, .6).at(.04, .12, .06)).mx().mz().c("black"))
    if k == 12:
        w = E([(0, -.12), (.12, -.16), (.24, -.12), (.34, 0), (.26, 0), (.4, .12), (.3, .11), (.42, .26), (.2, .22), (.05, .1)], .06, .015)
        return spin((w.at(.03, 0, 0)).mx().c("white") + ico(.06, 1).c("gold"))
    if k == 13:
        return spin(ico(.26, 2).at(0, -.05, 0).c("charcoal") + cyl(.07, .08, 8).at(0, .18, 0).c("gray") + tube([(0, .25, 0), (.03, .33, 0), (.1, .36, 0)], .018, 5).c("cream") + ico(.04, 0).at(.11, .37, 0).c("glow_orange") + (ico(.045, 0).sc(.7, 1.3, .5).at(.08, 0, .23)).mx().c("white"))
    if k == 14:
        return spin(sect([(-.28, -.18, .14, .2, .16), (-.12, -.18, .12, .2, .15), (.02, -.18, .02, .22, .16), (.2, -.18, -.06, .24, .16), (.32, -.18, -.12, .18, .1)], .3).ry(90).at(0, 0, 0).c("red") + box(.62, .07, .25, .03).at(.02, -.24, 0).c("white") + (extrude([(-.12, -.04), (.02, -.04), (.12, .06), (.06, .06), (0, .0), (-.12, .0)], .01).at(0, -.06, .115)).mz().c("white") + (E([(0, 0), (-.2, .1), (-.16, .02), (-.24, .0), (-.14, -.05)], .03, 0).at(-.26, .02, 0)).c("yellow"))
    if k == 15:
        return spin(E(rrect(.56, .36, .04), .04, .008).c("cyan") + box(.5, .06, .045).at(0, .08, 0).c("black") + box(.14, .14, .046).at(-.16, -.12, 0).c("gold") + box(.2, .025, .046).rep(2, 0, .06, 0).at(.1, -.1, 0).c("white"))
    if k == 16:
        return spin(ico(.3, 2).c("glass_purple") + text("?", .32, .07).at(0, -.16, 0).c("glow_white"))
    if k == 17:
        return spin(lathe([(0, -.34), (.3, .08), (.19, .24), (0, .24)], 8).c("cyan").ctop("ice", .3))
    if k == 18:
        return spin(box(.5, .5, .5, .03).at(0, -.25, 0).c("wood") + (box(.52, .08, .52).at(0, -.26, 0) + box(.52, .08, .52).at(0, .18, 0)).c("wood_dark") + (extrude(star(5, .13, .06), .02).at(0, -.02, .255)).rad(4).c("yellow"))
    if k == 19:
        return spin(box(.5, .3, .3, .02).at(0, -.22, 0).c("moss") + box(.52, .06, .32).at(0, .02, 0).c("olive") + (cyl(.035, .2, 8).c("brass") + cone(.035, .09, 8).at(0, .2, 0).c("copper")).cen(4, .1).at(0, .04, 0))
    if k == 20:
        return spin(box(.5, .38, .22, .03).at(0, -.24, 0).c("white") + (box(.24, .08, .225).at(0, -.09, 0) + box(.08, .24, .225).at(0, -.17, 0)).c("red") + tube([(-.1, .13, 0), (-.09, .22, 0), (.09, .22, 0), (.1, .13, 0)], .022, 5).c("red"))
    if k == 21:
        return spin(box(.42, .5, .18, .03).at(0, -.3, 0).c("red") + (beam((-.13, -.2, .095), (.13, .08, .095), .05, .02) + beam((.13, -.2, .095), (-.13, .08, .095), .05, .02)).mz().c("red_dark") + cyl(.045, .08, 8).rz(35).at(-.14, .18, 0).c("yellow") + tube([(-.02, .2, 0), (0, .28, 0), (.15, .28, 0), (.17, .2, 0)], .022, 5).c("red"))
    if k == 22:
        return spin((E([(-.05, -.3), (.05, -.3), (.05, .15), (-.05, .15)], .07, .01) + E(arc2(.16, 130, 410, 12) + [(.05, .08), (0, .02), (-.05, .08)], .08, .01).at(0, .2, 0) + E(ngon(10, .1), .07, .01).at(0, -.3, 0)).c("silver").rz(-30))
    if k == 23:
        return spin((cyl(.12, .42, 10, b=.03).at(.14, -.22, 0).c("red") + cone(.12, .14, 10).at(.14, .2, 0).c("silver") + cone(.09, .1, 9).at(.14, -.3, 0).c("gray") + cone(.07, .2, 6).rx(180).at(.14, -.28, 0).c("glow_orange")).mx() + box(.16, .3, .12).at(0, -.15, 0).c("steel"))
    if k == 24:
        return spin(E(ngon(8, .34), .1, .02).c("orange") + E(ngon(8, .28), .12, .02).c("yellow") + (text("X2", .26, .03).at(0, -.13, .06) + text("X2", .26, .03).at(0, -.13, .06).ry(180)).c("red"))
    if k == 25:
        return spin(lathe([(.2, -.26), (.22, 0), (.17, .18), (.08, .27), (0, .29)], 12).c("white") + (cone(.08, .12, 6).rx(180).at(0, -.22, .14)).rad(6).c("white") + (ico(.045, 0).sc(.8, 1.4, .5).at(.075, .07, .19)).mx().c("black") + ico(.03, 0).at(0, -.05, .21).c("black"))
    if k == 26:
        return spin(lathe([(.08, -.3), (.08, -.14), (.1, -.1), (.2, .08), (.19, .2), (.1, .31), (0, .33)], 12).cif("silver", lambda x, y, z: y < -.12).cif("glow_yellow", lambda x, y, z: y > -.12) + (rod((0, 0, 0), (0, .1, 0), .015, 4).at(0, .32, 0)).rz(0).at(0, .1, 0).c("yellow") + (rod((.27, .1, 0), (.36, .1, 0), .015, 4) + rod((.22, .28, 0), (.29, .35, 0), .015, 4)).mx().c("yellow"))
    if k == 27:
        t = [(-.32, -.16), (.32, -.16), (.32, -.05)] + arc2(.05, 270, 90, 4, .32, 0)[1:-1] + [(.32, .05), (.32, .16), (-.32, .16), (-.32, .05)] + arc2(.05, 90, -90, 4, -.32, 0)[1:-1] + [(-.32, -.05)]
        return spin(E(t, .04, .004).c("amber") + (E(star(5, .1, .045), .05, 0).c("red") + box(.02, .26, .045).at(.2, -.13, 0).c("cream")).rz(0).at(0, 0, 0))
    if k == 28:
        return spin(lathe([(0, -.32), (.15, -.27), (.23, -.08), (.2, .12), (.1, .27), (0, .31)], 14).c("white") + lathe([(0, -.32), (.15, -.27), (.23, -.08), (.2, .12), (.1, .27), (0, .31)], 14).stud(cyl(.05, .012, 9), 9, 2).c("lime"))
    if k == 29:
        return spin(pipe(.27, .235, .2, 12).at(0, -.18, 0).c("gold") + (extrude([(-.075, 0), (.075, 0), (0, .26)], .035).at(0, 0, .245) + ico(.04, 0).at(0, .28, .245)).rad(6).c("gold") + (ico(.045, 0).at(0, -.08, .27)).rad(6).c("red") + torus(.265, .025, 12, 5).at(0, -.18, 0).c("yellow"))
    if k == 30:
        return spin((ico(.1, 1).sc(1.25, .8, .8).rz(15).at(-.14, -.24, 0) + ico(.1, 1).sc(1.25, .8, .8).rz(15).at(.2, -.16, 0) + box(.05, .5, .05).at(-.04, -.22, 0) + box(.05, .5, .05).at(.3, -.14, 0) + beam((-.06, .28, 0), (.32, .36, 0), .06, .11)).at(-.04, 0, 0).c("violet"))
    if k == 31:
        arm = rod((0, 0, 0), (0, .34, 0), .028, 5) + (rod((0, .2, 0), (.09, .29, 0), .022, 5) + rod((0, .1, 0), (.07, .17, 0), .022, 5)).mx()
        return spin(sum(arm.rz(a) for a in range(0, 360, 60)).c("ice") + ico(.05, 0).c("cyan"))
    if k == 32:
        return spin(torus(.2, .035, 18, 6).rx(90).at(0, -.1, 0).c("gold") + lathe([(0, 0), (.13, .15), (.08, .22), (0, .22)], 8).at(0, .1, 0).c("cyan"))
    return spin(lathe([(.1, -.3), (.22, -.2), (.24, -.05), (.18, .08), (.07, .16), (.07, .26)], 12).c("glass") + lathe([(0, -.28), (.1, -.28), (.2, -.19), (.22, -.05), (.2, .0), (0, .0)], 12).c("hotpink") + cyl(.075, .1, 9).at(0, .22, 0).c("wood") + ico(.03, 0).at(.06, .05, 0).c("pink") + ico(.02, 0).at(-.05, .1, 0).c("pink"))


@model("hazard trap obstacle platformer", v={n: dict(k=i) for i, n in enumerate(("spikes", "saw", "saw_floor", "mace", "spike_ball", "crusher", "laser", "fire_jet", "cannon", "axe", "spin_bar", "electric", "spike_roller", "hammer", "boulder_ramp", "thorns", "mine", "fan", "acid_drip", "swing_log", "spike_wall", "press_gate"))}, limit=3500)
def hazard(k):
    spk = lambda h=.4, r=.09: cone(r, h, 6).c("silver")
    ball = lambda r, c="iron": ico(r, 1).c(c) + sum(cone(r * .22, r * .55, 5).at(0, r * .9, 0).rx(a).ry(b) for a, b in [(0, 0), (180, 0)] + [(60, i * 72) for i in range(5)] + [(120, i * 72 + 36) for i in range(5)]).c("silver")
    if k == 0:
        return Obj(box(1, .1, 1, .01).c("iron")).node("spikes", (spk(.5).cen(4, .24).cen(4, 0, 0, .24)).at(0, .08, 0), (0, 0, 0)).anim("trigger", {"spikes": [(0, (0, 0, 0), (0, -.55, 0)), (.6, (0, 0, 0), (0, -.55, 0)), (.7, (0, 0, 0), (0, 0, 0)), (1.5, (0, 0, 0), (0, 0, 0)), (1.8, (0, 0, 0), (0, -.55, 0))]})
    saw = lambda r: extrude(gear(16, r, r * .82), .05).c("silver") + extrude(ngon(16, r * .55), .07).c("steel") + extrude(ngon(10, r * .15), .12).c("red")
    if k in (1, 2):
        y = 1.0 if k == 1 else .1
        return Obj((cyl(.06, 1.0, 7).c("iron") + box(.5, .08, .4, .01).c("iron")) if k == 1 else (box(1.4, .1, .06).at(0, 0, .08).mz().c("iron") + (box(.1, .1, .3).at(.7, 0, 0)).mx().c("iron"))).node("blade", saw(.55).at(0, y, 0), (0, y, 0)).anim("spin", {"blade": [(i * .1, (0, 0, -90 * i)) for i in range(5)]})
    if k == 3:
        return Obj(box(.3, .14, .3, .02).at(0, 2.9, 0).c("iron")).node("arm", (torus(.06, .02, 8, 4).rx(90).sc(.8, 1.2, 1).rep(14, 0, -.14, 0)).at(0, 2.85, 0).c("gray") + ball(.32).at(0, .72, 0), (0, 2.92, 0)).anim("swing", {"arm": [(0, (0, 0, 55)), (.5, (0, 0, 0)), (1, (0, 0, -55)), (1.5, (0, 0, 0)), (2, (0, 0, 55))]})
    if k == 4:
        return Obj(None).node("ball", ball(.4).at(0, .55, 0), (0, .55, 0)).anim("roll", {"ball": [(i * .3, (90 * i, 0, 0)) for i in range(5)]})
    if k == 5:
        return Obj((box(.16, 3, .3).at(.75, 0, 0)).mx().c("steel") + box(1.7, .3, .5).at(0, 2.8, 0).c("steel") + box(1.7, .06, .9).c("iron")).node("head", box(1.3, .7, .9, .04).at(0, 1.7, 0).c("red_dark") + cyl(.12, .8, 9).at(0, 2.3, 0).c("silver") + (cone(.12, .22, 4).rx(180).cen(5, .25)).at(0, 1.72, 0).c("silver") + (box(1.32, .14, .92).at(0, 1.95, 0)).c("yellow"), (0, 1.7, 0)).anim("crush", {"head": [(0, (0, 0, 0), (0, 0, 0)), (.8, (0, 0, 0), (0, 0, 0)), (.95, (0, 0, 0), (0, -1.42, 0)), (1.4, (0, 0, 0), (0, -1.42, 0)), (2.4, (0, 0, 0), (0, 0, 0))]})
    if k == 6:
        return Obj((box(.24, 1.6, .24, .03).at(1.5, 0, 0).c("charcoal") + box(.06, .1, .26).at(1.44, .4, 0).rep(3, 0, .4, 0).c("red")).mx()).node("beams", sum(cyl(.025, 2.8, 6).at(0, -1.4, 0).rz(90).at(0, y, 0) for y in (.45, .85, 1.25)).c("glow_red"), (0, 0, 0))
    if k == 7:
        return Obj(cyl(.3, .14, 12).c("iron") + pipe(.2, .13, .12, 12).at(0, .14, 0).c("bronze")).node("flame", cone(.2, 1.3, 8).jit(.03, 2).at(0, .2, 0).c("glow_orange") + cone(.13, 1.0, 7).at(.05, .2, .08).c("glow_yellow") + cone(.12, .8, 6).at(-.1, .2, -.05).c("glow_red"), (0, .2, 0)).anim("flicker", {"flame": [(0, (0, 0, 0), (0, 0, 0)), (.15, (4, 90, -4), (0, -.08, 0)), (.3, (-4, 180, 4), (0, .05, 0)), (.45, (3, 270, 3), (0, -.05, 0)), (.6, (0, 360, 0), (0, 0, 0))]})
    if k == 8:
        return Obj(box(.8, .3, .8, .03).c("wood") + (extrude([(-.4, 0), (.4, 0), (.15, .55), (-.15, .55)], .1).ry(90).at(.32, .25, 0)).mx().c("wood")).node("barrel", (lathe([(0, -.42), (.2, -.36), (.26, -.2), (.22, .5), (.25, .52), (.25, .62), (.17, .62), (.16, .3), (0, .3)], 12).rx(70)).at(0, .75, 0).c("charcoal"), (0, .75, 0)).anim("fire", {"barrel": [(0, (0, 0, 0), (0, 0, 0)), (.06, (-6, 0, 0), (0, -.02, -.15)), (.5, (0, 0, 0), (0, 0, 0))]})
    if k == 9:
        bl = extrude([(0, 0)] + arc2(.75, 235, 305, 10), .06, .02)
        return Obj(box(1.2, .2, .4, .02).at(0, 3, 0).c("wood_dark")).node("arm", box(.1, 2.2, .1).at(0, .85, 0).c("wood") + bl.at(0, 1.1, 0).c("silver") + box(.24, .24, .16, .02).at(0, .9, 0).c("iron"), (0, 3.05, 0)).anim("swing", {"arm": [(0, (0, 0, 60)), (.6, (0, 0, 0)), (1.2, (0, 0, -60)), (1.8, (0, 0, 0)), (2.4, (0, 0, 60))]})
    if k == 10:
        return Obj(cyl(.35, .3, 12, .25).c("iron")).node("bar", cyl(.18, .4, 10).at(0, .3, 0).c("yellow") + (cyl(.13, 2.2, 10).at(0, 0, 0).rz(-90).at(.1, .5, 0).c("red") + sum(pipe(.135, .1, .25, 10).rz(-90).at(x, .5, 0) for x in (.4, 1.0, 1.6)).c("white") + ico(.17, 1).at(2.3, .5, 0).c("red")).ry(0).rad(2), (0, .5, 0)).anim("spin", {"bar": [(i * .5, (0, 90 * i, 0)) for i in range(5)]})
    if k == 11:
        P = lambda s: tube([(x, .9 + .1 * math.sin(x * 9 + s) + (.06 if i % 2 else -.06), .05 * math.cos(x * 7 + s)) for i, x in enumerate(np.linspace(-.9, .9, 13))], .02, 4)
        return Obj((cyl(.16, .1, 10).at(1, 0, 0).c("iron") + cyl(.05, .8, 7).at(1, .1, 0).c("copper") + torus(.1, .03, 10, 5).at(1, .3, 0).rep(3, 0, .15, 0).c("copper") + ico(.14, 1).at(1, .92, 0).c("silver")).mx()).node("arc", P(0).c("glow_cyan") + P(2).c("glow_white"), (0, .9, 0)).anim("zap", {"arc": [(0, (0, 0, 0)), (.08, (180, 0, 0)), (.16, (90, 0, 0)), (.24, (270, 0, 0)), (.32, (360, 0, 0))]})
    if k == 12:
        return Obj((box(.1, .7, .3).at(1.1, 0, 0)).mx().c("steel")).node("roller", cyl(.24, 2.1, 12).at(0, -1.05, 0).rz(90).at(0, .5, 0).c("iron") + (cone(.05, .2, 5).at(0, .22, 0).rx(0).cen(6, .34) + cone(.05, .2, 5).at(0, .22, 0).rx(60).cen(5, .34) + cone(.05, .2, 5).at(0, .22, 0).rx(120).cen(6, .34) + cone(.05, .2, 5).at(0, .22, 0).rx(180).cen(5, .34) + cone(.05, .2, 5).at(0, .22, 0).rx(240).cen(6, .34) + cone(.05, .2, 5).at(0, .22, 0).rx(300).cen(5, .34)).at(0, .5, 0).c("silver"), (0, .5, 0)).anim("roll", {"roller": [(i * .25, (90 * i, 0, 0)) for i in range(5)]})
    if k == 13:
        return Obj(box(.8, .3, .6, .03).c("steel") + (box(.1, .7, .3).at(.3, .2, 0)).mx().c("steel")).node("hammer", box(.14, 1.8, .14).at(0, .7, 0).c("wood") + cyl(.3, .9, 10).at(0, -.45, 0).rx(90).at(0, 2.5, 0).c("red") + (pipe(.32, .25, .12, 10).rx(90).at(0, 2.5, .34)).mz().c("yellow"), (0, .75, 0)).anim("smash", {"hammer": [(0, (0, 0, 0)), (.7, (-20, 0, 0)), (.9, (88, 0, 0)), (1.3, (88, 0, 0)), (2.2, (0, 0, 0))]})
    if k == 14:
        return Obj(wedge(1.6, 1.4, 2.4).c("stone_dark") + (box(.15, .3, 2.75).rx(30).at(.75, .7, 0)).mx().c("stone")).node("ball", ico(.55, 1).jit(.03, 1).at(0, 1.72, -.75).c("stone"), (0, 1.72, -.75)).anim("roll", {"ball": [(0, (0, 0, 0), (0, 0, 0)), (.5, (180, 0, 0), (0, -.45, .75)), (.9, (360, 0, 0), (0, -1.05, 1.9)), (1.4, (540, 0, 0), (0, -1.17, 3.4))]})
    if k == 15:
        P = [(-.9, .05, 0), (-.5, .45, .1), (-.1, .1, -.1), (.3, .5, .05), (.7, .15, 0), (.95, .05, .1)]
        t = tube(curve(P), .07, 6) + tube(curve([(-.7, .0, .3), (-.2, .35, .25), (.3, .1, .3), (.8, .3, .2), (1, 0, .2)]), .055, 6)
        return t.c("leaf_dark") + t.stud(cone(.03, .14, 4), 46, 5).c("maroon")
    if k == 16:
        return ball(.35, "charcoal").at(0, .45, 0) + ico(.07, 0).at(0, .52, .33).c("glow_red")
    if k == 17:
        return Obj(pipe(.8, .72, .3, 18).c("steel") + (box(1.5, .04, .05)).at(0, .24, 0).rad(2).c("steel") + (box(1.5, .04, .05)).ry(45).at(0, .24, 0).rad(2).c("steel")).node("blades", (extrude([(.08, -.05), (.65, -.16), (.7, .02), (.08, .08)], .02).rx(70)).rad(5).at(0, .13, 0).c("orange") + cyl(.12, .12, 10).at(0, .07, 0).c("yellow"), (0, .13, 0)).anim("spin", {"blades": [(i * .08, (0, 90 * i, 0)) for i in range(5)]})
    if k == 18:
        return Obj(cyl(.18, .4, 9).at(0, 2.2, 0).c("iron") + pipe(.22, .15, .1, 9).at(0, 2.15, 0).c("moss") + extrude([(math.sin(a) * r, math.cos(a) * r * .8) for a, r in zip(np.linspace(0, math.tau, 11)[:-1], (.5, .35, .55, .4, .5, .33, .52, .38, .5, .36))], .04).rx(90).at(0, .02, 0).c("glow_green")).node("drop", lathe([(0, 0), (.07, .05), (.06, .11), (0, .22)], 8).at(0, 1.95, 0).c("glow_green"), (0, 2, 0)).anim("drip", {"drop": [(0, (0, 0, 0), (0, .1, 0)), (.4, (0, 0, 0), (0, 0, 0)), (.9, (0, 0, 0), (0, -1.95, 0))]})
    if k == 19:
        return Obj((box(.14, 2.6, .14).at(0, 0, 0)).cen(2, 0, 0, 1.6).c("wood_dark") + box(.16, .16, 1.9).at(0, 2.6, 0).c("wood_dark")).node("log", (rod((0, 2.62, .45), (0, 1.0, .45), .025, 5)).mz().c("sand") + cyl(.22, 1.5, 10).at(0, -.75, 0).rx(90).rz(0).at(0, .8, 0).c("bark") + (cyl(.18, .02, 10).rx(90).at(0, .8, .75)).mz().c("wood_light"), (0, 2.65, 0)).anim("swing", {"log": [(0, (0, 0, 45)), (.55, (0, 0, 0)), (1.1, (0, 0, -45)), (1.65, (0, 0, 0)), (2.2, (0, 0, 45))]})
    if k == 20:
        return box(1.5, 1.5, .2, .02).c("wood_dark") + (box(1.56, .12, .24).at(0, .1, 0) + box(1.56, .12, .24).at(0, 1.28, 0)).c("iron") + (cone(.08, .35, 6).rx(90).cen(5, .28).rep(4, 0, .32, 0)).at(0, .28, .1).c("silver")
    return Obj((box(.2, 2.4, .5, .02).at(1.0, 0, 0)).mx().c("stone") + box(2.4, .4, .6, .02).at(0, 2.3, 0).c("stone")).node("gate", (cyl(.05, 2, 7).at(0, .25, 0) + cone(.05, .2, 7).rx(180).at(0, .25, 0)).cen(6, .3).c("iron") + box(1.7, .08, .12).at(0, .7, 0).rep(2, 0, .9, 0).c("iron"), (0, 0, 0)).anim("drop", {"gate": [(0, (0, 0, 0), (0, 1.7, 0)), (.25, (0, 0, 0), (0, 0, 0))]})


@model("gadget platformer checkpoint goal level", v={n: dict(k=i) for i, n in enumerate(("spring", "flag", "checkpoint", "goal_arch", "pipe_green", "pipe_red", "pipe_corner", "pipe_cross", "button_red", "button_blue", "portal_blue", "portal_orange", "boost_pad", "launch_cannon", "teleporter", "trampoline", "door_locked", "door_star", "sign_arrow", "sign_warning", "coin_slot", "lock_red", "lock_blue", "cage_friend", "balloons", "ramp_loop", "ramp_jump", "light_switch", "star_gate", "treasure_goal", "fence_candy", "turnstile"))}, limit=3500)
def gadget(k):
    if k == 0:
        co = tube([(math.sin(a) * .2, .08 + a / math.tau * .1, math.cos(a) * .2) for a in np.linspace(0, math.tau * 4, 41)], .025, 5).c("silver")
        return Obj(cyl(.32, .08, 12, b=.01).c("red") + co).node("top", cyl(.34, .1, 12, b=.02).at(0, .48, 0).c("red") + cyl(.22, .02, 12).at(0, .58, 0).c("yellow"), (0, .48, 0)).anim("bounce", {"top": [(0, (0, 0, 0), (0, 0, 0)), (.07, (0, 0, 0), (0, -.3, 0)), (.18, (0, 0, 0), (0, .3, 0)), (.3, (0, 0, 0), (0, -.1, 0)), (.42, (0, 0, 0), (0, 0, 0))]})
    fl = lambda c, y: loft([[(.03 + x, y + .5 - x * .1, .06 * math.sin(x * 5) + .012), (.03 + x, y + .5 - x * .1, .06 * math.sin(x * 5) - .012), (.03 + x, y + x * .25, .06 * math.sin(x * 5) - .012), (.03 + x, y + x * .25, .06 * math.sin(x * 5) + .012)] for x in np.linspace(0, .9, 7)]).c(c)
    if k in (1, 2):
        c = "red" if k == 1 else "lime"
        return Obj(cyl(.25, .15, 10, .2).c("stone") + cyl(.03, 2.2, 7).at(0, .1, 0).c("silver" if k == 1 else "white") + ico(.07, 1).at(0, 2.35, 0).c("gold")).node("flag", fl(c, 1.65) + (extrude(star(5, .13, .06), .16).at(.38, 1.92, .03).c("white") if k == 2 else Mesh()), (0, 1.65, 0)).anim("wave", {"flag": [(0, (0, -8, 0)), (.5, (0, 8, 0)), (1, (0, -8, 0))]}).anim("raise", {"flag": [(0, (0, 0, 0), (0, -1.4, 0)), (.8, (0, 0, 0), (0, 0, 0))]})
    if k == 3:
        sq = sum(box(.25, .25, .1).at(-1.375 + i * .25, 2.75 + j * .25, 0).c("white" if (i + j) % 2 else "black") for i in range(12) for j in range(2))
        return (box(.24, 2.75, .24, .02).at(1.5, 0, 0).c("red") + box(.5, .15, .5, .02).at(1.5, 0, 0).c("charcoal") + ico(.16, 1).at(1.5, 3.4, 0).c("gold") + box(.24, .55, .24, .02).at(1.5, 2.72, 0).c("red")).mx() + sq + text("GOAL", .4, .1).at(0, 3.3, 0).c("yellow")
    if k in (4, 5):
        c, d = ("green", "leaf_dark") if k == 4 else ("red", "red_dark")
        return pipe(.5, .4, .9, 16).c(c) + pipe(.6, .4, .35, 16).at(0, .85, 0).c(c) + cyl(.41, .3, 16).at(0, .3, 0).c("black") + pipe(.605, .55, .05, 16).at(0, .85, 0).c(d)
    if k == 6:
        return tube([(0, 0, 0), (0, .5, 0)] + [(0, .5 + .5 * math.sin(a), .5 - .5 * math.cos(a)) for a in np.linspace(.3, math.pi / 2, 5)] + [(0, 1, 1)], .5, 14).at(0, .0, -.2).c("green") + pipe(.6, .4, .3, 16).rx(90).at(0, 1, .75).c("green") + cyl(.4, .01, 16).rx(90).at(0, 1, .802).c("black")
    if k == 7:
        return (cyl(.5, 1.6, 14) + cyl(.5, 1.6, 14).at(0, -.8, 0).rz(90).at(0, .8, 0)).c("green") + (pipe(.6, .5, .25, 14).at(0, -.0, 0) + pipe(.6, .5, .25, 14).at(0, 1.4, 0) + (pipe(.6, .5, .25, 14).rz(90).at(.85, .8, 0)).mx()).c("lime")
    if k in (8, 9):
        c = "red" if k == 8 else "blue"
        return Obj(cyl(.45, .12, 16, .4, b=.01).c("gray") + pipe(.32, .28, .02, 16).at(0, .12, 0).c("charcoal")).node("cap", dome(.28, 14, 3, .14).at(0, .16, 0).c(c) + cyl(.28, .1, 14).at(0, .07, 0).c(c), (0, .1, 0)).anim("press", {"cap": [(0, (0, 0, 0), (0, 0, 0)), (.1, (0, 0, 0), (0, -.1, 0)), (.4, (0, 0, 0), (0, 0, 0))]})
    if k in (10, 11):
        c, g = ("blue", "glow_cyan") if k == 10 else ("orange", "glow_orange")
        sw = sum(tube([(math.cos(a + t * 3) * (.1 + t * .75) * .75, 1.15 + math.sin(a + t * 3) * (.1 + t * .75) * 1.15, .03) for t in np.linspace(0, 1, 9)], .035, 4) for a in np.linspace(0, math.tau, 6)[:-1])
        return Obj(torus(1, .1, 24, 6).rx(90).sc(.78, 1.18, 1).at(0, 1.18, 0).c(c) + extrude(ngon(24, .97), .02).sc(.78, 1.18, 1).at(0, 1.18, 0).c("glass_" + ("blue" if k == 10 else "amber")) + box(1.0, .12, .5, .02).c("charcoal")).node("swirl", sw.c(g), (0, 1.15, 0)).anim("spin", {"swirl": [(i * .5, (0, 0, 90 * i)) for i in range(5)]})
    if k == 12:
        return box(1.4, .08, 2, .02).c("charcoal") + sum((beam((-.5, .09, -.7 + i * .55), (0, .09, -.25 + i * .55), .18, .03) + beam((.5, .09, -.7 + i * .55), (0, .09, -.25 + i * .55), .18, .03)) for i in range(3)).c("glow_cyan") + (box(.08, .12, 2).at(.68, 0, 0)).mx().c("blue")
    if k == 13:
        return Obj(cyl(.6, .2, 14).c("wood") + (box(.14, .9, .4, .02).at(.5, .15, 0)).mx().c("wood_dark")).node("barrel", (lathe([(0, -.55), (.34, -.45), (.42, -.2), (.38, .7), (.44, .72), (.44, .9), (.32, .9), (.32, 0), (0, 0)], 14).rx(45)).at(0, .95, 0).c("red") + (pipe(.4, .34, .1, 14).at(0, .2, 0).rx(45)).at(0, .95, 0).c("yellow") + extrude(star(5, .16, .07), .02).rx(0).at(0, .0, 0).at(0, 0, .42).rx(-45).at(0, 1.1, .1).c("yellow"), (0, .95, 0)).anim("aim", {"barrel": [(0, (0, 0, 0)), (1, (-35, 0, 0)), (2, (25, 0, 0)), (3, (0, 0, 0))]})
    if k == 14:
        return Obj(cyl(.7, .12, 18, .62).c("steel") + cyl(.5, .02, 18).at(0, .12, 0).c("glow_cyan") + (box(.12, .5, .12, .02).at(.62, 0, 0).c("charcoal") + ico(.07, 0).at(.62, .55, 0).c("glow_cyan")).rad(4)).node("rings", sum(torus(.48 - i * .05, .018, 18, 4).at(0, .5 + i * .45, 0) for i in range(4)).c("glow_blue"), (0, 0, 0)).anim("run", {"rings": [(0, (0, 0, 0), (0, -.3, 0)), (.6, (0, 180, 0), (0, .15, 0))]})
    if k == 15:
        return Obj(torus(.9, .07, 20, 6).at(0, .55, 0).c("blue") + (cyl(.035, .55, 6).at(0, 0, .88)).rad(6).c("silver")).node("mat", cyl(.8, .02, 20).at(0, .55, 0).c("black") + extrude(star(5, .3, .13), .025).rx(90).at(0, .565, 0).c("yellow"), (0, .55, 0)).anim("bounce", {"mat": [(0, (0, 0, 0), (0, 0, 0)), (.1, (0, 0, 0), (0, -.3, 0)), (.22, (0, 0, 0), (0, .15, 0)), (.35, (0, 0, 0), (0, 0, 0))]})
    if k in (16, 17):
        c = "wood" if k == 16 else "blue"
        fr = extrude(archway(1.7, 2.5, 1.2, 2.1), .3, .02).c("stone") if k == 16 else extrude(archway(1.7, 2.5, 1.2, 2.1), .3, .02).c("gold")
        d = extrude([(.6, 0), (.6, 1.5)] + arc2(.6, 0, 180, 8, 0, 1.5)[1:] + [(-.6, 0)], .1).c(c)
        d += (box(1.12, .1, .13).at(0, .4, 0) + box(1.12, .1, .13).at(0, 1.4, 0)).c("iron") + (box(.34, .3, .1, .02).at(0, .8, .08).c("gold") + torus(.11, .03, 10, 5, 180).rx(-90).rz(90).at(0, 1.1, .08).c("silver") + box(.05, .12, .11).at(0, .88, .085).c("black")) if k == 16 else extrude(star(5, .42, .2), .16, .03).at(0, 1.15, 0).c("yellow")
        return Obj(fr).node("door", d, (-.6, 0, 0)).anim("open", {"door": [(0, (0, 0, 0)), (.8, (0, 100, 0))]})
    if k == 18:
        return cyl(.05, .8, 7).c("wood_dark") + extrude([(-.5, -.18), (.3, -.18), (.55, 0), (.3, .18), (-.5, .18)], .08, .01).at(0, .85, .04).c("wood") + extrude([(-.3, -.05), (.1, -.05), (.1, -.12), (.32, 0), (.1, .12), (.1, .05), (-.3, .05)], .02).at(0, .85, .085).c("white")
    if k == 19:
        return cyl(.04, .7, 7).c("gray") + extrude([(-.42, 0), (.42, 0), (0, .74)], .05, .01).at(0, .65, .03).c("yellow") + (box(.08, .26, .02).at(0, .88, .06) + box(.08, .08, .02).at(0, .74, .06)).c("black")
    if k == 20:
        return box(.9, 1.1, .4, .04).c("gold") + box(.7, .5, .02).at(0, .45, .2).c("red") + box(.06, .3, .03).at(0, .55, .21).c("black") + (cyl(.16, .04, 14).rx(90).at(0, 1.3, 0).c("yellow")) + text("INSERT", .09, .02).at(0, .3, .2).c("black")
    if k in (21, 22):
        c = "red" if k == 21 else "blue"
        return Obj(box(1, .8, .5, .06).c(c) + cyl(.12, .04, 12).rx(90).at(0, .45, .25).c("black") + extrude([(-.05, 0), (.05, 0), (.1, -.25), (-.1, -.25)], .04).at(0, .42, .27).c("black")).node("shackle", tube([(-.3, .7, 0), (-.3, 1.1, 0)] + [(-.3 * math.cos(a), 1.1 + .3 * math.sin(a), 0) for a in np.linspace(.3, math.pi - .3, 7)] + [(.3, 1.1, 0), (.3, .7, 0)], .07, 7).c("silver"), (-.3, .8, 0)).anim("open", {"shackle": [(0, (0, 0, 0), (0, 0, 0)), (.2, (0, 0, 0), (0, .2, 0)), (.5, (0, 110, 0), (0, .2, 0))]})
    if k == 23:
        return cyl(.6, .1, 14).c("gold") + (cyl(.025, 1.0, 6).at(0, .1, .55)).rad(14).c("gold") + lathe([(.6, 1.08), (.6, 1.18), (.35, 1.42), (0, 1.5)], 14).c("gold") + torus(.1, .025, 10, 5).rx(90).at(0, 1.6, 0).c("gold") + ico(.26, 1).at(0, .42, 0).c("hotpink") + (cone(.08, .16, 5).at(.14, .6, 0)).mx().c("hotpink") + (ico(.045, 0).at(.09, .47, .23)).mx().c("black")
    if k == 24:
        P = ((-.25, 1.6, 0, "red"), (.22, 1.75, .05, "blue"), (0, 2.05, -.05, "yellow"), (.05, 1.45, .2, "lime"), (-.05, 1.6, -.25, "hotpink"))
        return Obj(box(.2, .15, .2, .02).c("violet")).node("balloons", sum((ico(.2, 1).sc(1, 1.2, 1).at(x, y, z) + cone(.04, .06, 5).at(x, y - .29, z)).c(c) + rod((0, .15, 0), (x, y - .26, z), .006, 3).c("white") for x, y, z, c in P), (0, .15, 0)).anim("sway", {"balloons": [(0, (0, 0, 4)), (1.2, (3, 0, -4)), (2.4, (0, 0, 4))]})
    if k == 25:
        n = 28
        R = 1.6
        rings = []
        for i in range(n + 1):
            a = math.tau * i / n
            x = -.5 + 1.0 * i / n
            s, c0 = math.sin(a), math.cos(a)
            rings.append([(x - .45, R - c0 * R, s * R), (x + .45, R - c0 * R, s * R), (x + .45, R - c0 * (R + .1), s * (R + .1)), (x - .45, R - c0 * (R + .1), s * (R + .1))])
        m = loft(rings)
        if m.volume() < 0:
            m = Mesh(m.v, m.f[:, ::-1], m.col, m.sm)
        return m.at(0, .1, 0).c("orange").cif("red", lambda x, y, z: int(math.atan2(y - 1.7, z) * 14 / math.pi + 50) % 2 == 0) + box(.9, .1, 1.4).at(-.5, 0, -.7).c("orange") + box(.9, .1, 1.4).at(.5, 0, .7).c("orange")
    if k == 26:
        return wedge(1.6, .8, 2).c("blue") + sum(beam((-.4, .2 + i * .24, .6 - i * .6), (0, .36 + i * .24, .2 - i * .6), .12, .03) + beam((.4, .2 + i * .24, .6 - i * .6), (0, .36 + i * .24, .2 - i * .6), .12, .03) for i in range(3)).at(0, .02, 0).c("yellow")
    if k == 27:
        return Obj(box(.6, .9, .12, .02).c("white") + box(.3, .5, .03).at(0, .2, .06).c("lightgray")).node("toggle", box(.14, .24, .12, .02).rx(-25).at(0, .42, .1).c("glow_green"), (0, .45, .06)).anim("flip", {"toggle": [(0, (0, 0, 0)), (.12, (50, 0, 0))]})
    if k == 28:
        return extrude([(x * 1.5, y * 1.5) for x, y in star(5, 1, .55)], .2, .04).at(0, 1.35, 0).c("gold") + extrude(star(5, 1.05, .6), .22).at(0, 1.35, 0).c("glow_purple") + box(1.6, .2, .6, .03).c("stone")
    if k == 29:
        return cyl(.8, .15, 16).c("stone") + cyl(.6, .15, 16).at(0, .15, 0).c("stone_light") + cyl(.4, .15, 16).at(0, .3, 0).c("gold") + lathe([(.2, .45), (.2, .52), (.06, .56), (.05, .7), (.18, .8), (.26, 1.0), (.27, 1.2), (.23, 1.2), (0, .85)], 14).c("gold") + (torus(.12, .03, 10, 5, 200).rx(90).rz(-10).at(.25, 1.02, 0)).mx().c("gold")
    if k == 30:
        st = lambda: cyl(.07, 1.0, 9).c("white").cif("red", lambda x, y, z: math.sin(y * 18 + math.atan2(x, z)) > 0)
        cane = tube([(0, y, 0) for y in np.linspace(0, .9, 14)] + [(.12 - .12 * math.cos(a), .9 + .12 * math.sin(a), 0) for a in np.linspace(.4, 3.2, 7)], .045, 8).c("white").cif("red", lambda x, y, z: math.sin((y - x) * 32 + math.atan2(x if y < .9 else 0, z)) > 0)
        return cane.cen(4, .5) + (box(2, .06, .05).at(0, .3, 0) + box(2, .06, .05).at(0, .65, 0)).c("mint")
    return Obj((box(.3, 1.0, .9, .03).at(.8, 0, 0)).mx().c("steel") + box(.04, .1, .3).at(.63, .8, .2).c("glow_green")).node("arms", (cyl(.03, .7, 7).rz(-90).rx(0)).rad(3).rz(90).at(-.6, .85, 0).c("chrome") + cyl(.07, .08, 9).rz(90).at(-.57, .85, 0).c("gray"), (-.6, .85, 0)).anim("turn", {"arms": [(0, (0, 0, 0)), (.5, (120, 0, 0))]})


GEMS = dict(square=("red", 4), hex=("orange", 6), round=("green", 10), triangle=("yellow", 3), drop=("cyan", 0), star=("violet", 1), octagon=("hotpink", 8), marquise=("blue", 2))


@model("puzzle match3 gem jewel casual candy", v={**{f"gem_{n}": dict(k=0, n=n) for n in GEMS}, **{f"bubble_{c}": dict(k=1, n=c) for c in ("red", "blue", "green", "yellow", "purple", "orange", "bomb", "rainbow")}, **{f"candy_{n}": dict(k=2, n=n) for n in ("bean", "swirl", "stripe", "wrapped", "chew")}}, pivot="center")
def match(k, n):
    if k == 0:
        c, s = GEMS[n]
        p = ngon(s, .4, 45 if s == 4 else (0 if s == 3 else None)) if s > 2 else {0: arc2(.3, 200, 340, 8, 0, -.08) + [(.28, .02), (0, .45), (-.28, .02)], 1: star(5, .45, .25), 2: arc2(.55, -45, 45, 6, -.35, 0) + arc2(.55, 135, 225, 6, .35, 0)}[s]
        q = [(x * .6, y * .6) for x, y in p]
        R = [[(x * .7, y * .7, -.16) for x, y in p], [(x, y, 0) for x, y in p], [(x, y, .05) for x, y in p], [(x, y, .17) for x, y in q]]
        m = loft(R)
        m = m if m.volume() > 0 else Mesh(m.v, m.f[:, ::-1], m.col, m.sm)
        return m.c(c) + extrude([(x * .85, y * .85) for x, y in q], .01).at(0, 0, .172).c({"red": "pink", "orange": "amber", "green": "mint", "yellow": "cream", "cyan": "ice", "violet": "lavender", "hotpink": "pink", "blue": "sky"}[c])
    if k == 1:
        b = ico(.4, 2)
        if n == "bomb":
            return b.c("charcoal") + ico(.1, 0).at(0, .4, 0).c("glow_red") + torus(.402, .03, 20, 4).c("red")
        if n == "rainbow":
            return b.c("red").cif("orange", lambda x, y, z: y < .24).cif("yellow", lambda x, y, z: y < .1).cif("green", lambda x, y, z: y < -.03).cif("blue", lambda x, y, z: y < -.16).cif("purple", lambda x, y, z: y < -.28)
        return b.c(n).smooth(60) + ico(.09, 1).sc(1, .7, .4).rz(35).at(-.17, .2, .29).c("white")
    if n == "bean":
        p = curve([(-.3, -.12, 0), (-.18, .06, 0), (.18, .06, 0), (.3, -.12, 0)])
        return tube(p, [.08 + .13 * math.sin(math.pi * i / (len(p) - 1)) ** .5 for i in range(len(p))], 9).c("red") + ico(.05, 0).at(-.12, .14, .14).c("pink")
    if n == "swirl":
        return cyl(.38, .16, 20, b=.03).at(0, -.08, 0).rx(90).c("white") + sum(tube([(math.cos(a + t * 1.8) * t * .36, math.sin(a + t * 1.8) * t * .36, .085) for t in np.linspace(.05, 1, 7)], [.01, .02, .03, .04, .045, .05, .05], 5) for a in np.linspace(0, math.tau, 7)[:-1]).c("green")
    if n == "stripe":
        return ico(.38, 2).sc(1, 1, .6).c("blue").cif("white", lambda x, y, z: math.sin((x + y) * 16) > .2)
    if n == "wrapped":
        return ico(.24, 1).c("purple") + (cone(.24, .28, 8).rz(90).at(.44, 0, 0)).mx().c("violet") + torus(.235, .025, 14, 4).rz(90).c("white")
    return box(.55, .55, .3, .1).at(0, -.275, 0).c("yellow") + text("C", .26, .03).at(0, -.13, .15).c("white")


SHAPES = dict(i=("cyan", [(0, 0), (1, 0), (2, 0), (3, 0)]), o=("yellow", [(0, 0), (1, 0), (0, 1), (1, 1)]), t=("purple", [(0, 0), (1, 0), (2, 0), (1, 1)]), s=("green", [(0, 0), (1, 0), (1, 1), (2, 1)]), z=("red", [(1, 0), (2, 0), (0, 1), (1, 1)]), l=("orange", [(0, 0), (1, 0), (2, 0), (2, 1)]), j=("blue", [(0, 0), (1, 0), (2, 0), (0, 1)]), single=("white", [(0, 0)]), corner=("hotpink", [(0, 0), (1, 0), (0, 1)]), plus=("lime", [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)]))


@model("puzzle falling block shape tetromino casual", v={n: dict(n=n) for n in SHAPES})
def piece(n):
    c, cells = SHAPES[n]
    w = (max(x for x, _ in cells) + 1) / 2
    return sum(box(.98, .98, .98, .09).at(x + .5 - w, y + .01, 0) for x, y in cells).c(c) + sum(box(.5, .5, 1.0, .02).at(x + .5 - w, y + .25, 0) for x, y in cells).c(c)


@model("arcade cabinet machine gaming", v={n: dict(k=i) for i, n in enumerate(("red", "blue", "purple", "pinball", "claw", "racing", "dance", "skeeball", "air_hockey", "whack", "coin_pusher", "change", "hoops", "strength", "photo", "token", "prize_shelf"))}, limit=4500)
def cabinet(k):
    if k < 3:
        c = ("red", "blue", "purple")[k]
        side = extrude([(-.4, 0), (.4, 0), (.4, .85), (.52, .95), (.5, 1.05), (.22, 1.2), (.12, 1.62), (.34, 1.75), (.34, 1.98), (-.4, 1.98)], .05).ry(-90)
        t = ("STAR", "NEON", "ROBO")[k]
        return (side.at(.36, 0, 0)).mx().c(c) + box(.68, .92, .74).at(0, .02, 0).c("charcoal") + box(.68, .06, .36, .01).rx(28).at(0, .98, .34).c("black") + box(.68, .5, .05).rx(-13).at(0, 1.17, .19).c("black") + box(.56, .42, .055).rx(-13).at(0, 1.21, .2).c("screen") + box(.68, .25, .7).at(0, 1.72, -.03).c("glow_yellow") + text(t, .16, .02).at(0, 1.76, .325).c(c) + box(.68, 1.0, .05).at(0, .95, -.36).c("charcoal") + (cyl(.015, .09, 6).c("silver") + ico(.03, 1).at(0, .11, 0).c("red")).rx(28).at(-.18, 1.05, .36) + sum(cyl(.024, .025, 8).rx(28).at(.02 + i * .075, 1.05, .37 + (i % 2) * .03).c(q) for i, q in enumerate(("yellow", "lime", "cyan", "white"))) + (box(.12, .16, .02).c("red_dark") + box(.02, .05, .025).at(0, .07, 0).c("glow_red")).cen(2, .2).at(0, .45, .375) + extrude([(0, .1), (.05, .02), (.13, 0), (.07, -.05), (.09, -.14), (0, -.09), (-.09, -.14), (-.07, -.05), (-.13, 0), (-.05, .02)], .02).ry(90).sc(1, 2, 2).at(.39, .6, -.02).mx().c("yellow")
    if k == 3:
        tb = box(.7, .22, 1.3).c("purple") + box(.62, .02, 1.22).at(0, .2, 0).c("navy") + box(.66, .015, 1.26).at(0, .26, 0).c("glass") + (cyl(.05, .05, 10).at(-.12, .21, -.25) + cyl(.05, .05, 10).at(.12, .21, -.3) + cyl(.05, .05, 10).at(0, .21, -.08)).c("glow_red") + (beam((.05, .225, .45), (.16, .225, .38), .03, .03)).mx().c("yellow") + (beam((.2, .225, .35), (.3, .225, .15), .03, .03)).mx().c("orange") + ico(.02, 1).at(.05, .235, .15).c("silver")
        return tb.rx(6).at(0, .8, 0) + (cyl(.035, .86, 7).at(.3, 0, .52)).mx().c("silver") + (cyl(.035, .95, 7).at(.3, 0, -.52)).mx().c("silver") + box(.74, .8, .2, .01).at(0, 1.08, -.62).c("purple") + box(.66, .55, .01).at(0, 1.22, -.515).c("glow_orange") + text("COSMIC", .13, .02).at(0, 1.55, -.51).c("navy") + ico(.15, 1).at(-.12, 1.38, -.52).sc(1, 1, 1).c("cyan") + ico(.05, 0).at(.15, 1.42, -.5).c("white") + cyl(.02, .08, 7).rx(90).at(.31, .83, .66).c("red") + (cyl(.025, .02, 8).rz(-90).at(.35, .82, .5)).mx().c("white")
    if k == 4:
        g = rng(3)
        cs = ("red", "yellow", "blue", "green", "hotpink", "orange", "violet")
        return Obj(box(.95, .85, .95, .02).c("hotpink") + box(.95, .25, .95, .02).at(0, 1.75, 0).c("hotpink") + (box(.05, .92, .05).at(.45, .85, .45)).mx().mz().c("white") + box(.88, .9, .88).at(0, .85, 0).c("glass") + sum((ico(.085, 1) + (ico(.035, 0).at(.06, .08, 0)).mx()).at(g.uniform(-.34, .34), .9 + g.uniform(0, .14), g.uniform(-.34, .34)).c(cs[i % 7]) for i in range(20)) + box(.34, .22, .02).at(-.24, .4, .475).c("black") + box(.5, .08, .2, .01).at(.1, .75, .54).c("white") + (cyl(.012, .08, 6).c("silver") + ico(.025, 1).at(0, .09, 0).c("red")).at(0, .83, .55) + cyl(.03, .02, 9).at(.18, .83, .55).c("glow_green") + text("CLAW", .15, .02).at(0, 1.8, .475).c("yellow") + (box(.86, .02, .04).at(0, 1.72, 0)).c("silver")).node("claw", box(.1, .05, .1).at(0, 1.68, 0).c("silver") + cyl(.008, .3, 4).at(0, 1.4, 0).c("black") + cyl(.04, .06, 8).at(0, 1.36, 0).c("silver") + (tube([(0, 1.37, .03), (0, 1.3, .1), (0, 1.22, .07), (0, 1.18, .03)], .01, 4)).rad(3).c("silver"), (0, 1.7, 0)).anim("grab", {"claw": [(0, (0, 0, 0), (-.25, 0, 0)), (1, (0, 0, 0), (.15, 0, 0)), (1.6, (0, 0, 0), (.15, -.22, 0)), (2.0, (0, 0, 0), (.15, -.22, 0)), (2.6, (0, 0, 0), (.15, 0, 0)), (3.4, (0, 0, 0), (-.25, 0, 0))]})
    if k == 5:
        return box(.7, 1.4, .5, .02).at(0, 0, -.6).c("red") + box(.72, .5, .06, .01).at(0, 1.2, -.36).c("black") + box(.64, .42, .065).at(0, 1.24, -.355).c("screen") + box(.7, .2, .4).at(0, 1.72, -.5).c("glow_yellow") + text("TURBO", .13, .02).at(0, 1.76, -.3).c("red") + (torus(.13, .02, 14, 5).c("black") + box(.24, .02, .04).c("gray")).rx(65).at(0, .95, -.28) + box(.6, .1, 1.3, .02).at(0, 0, .3).c("red_dark") + box(.45, .16, .45, .04).at(0, .28, .55).c("black") + box(.45, .65, .12, .05).rx(-12).at(0, .36, .8).c("black") + box(.1, .25, .1).at(0, .08, .55).c("steel") + (box(.07, .1, .03).rx(-30).at(.09, .12, -.2)).mx().c("silver") + cyl(.015, .2, 6).at(.3, .8, -.25).c("silver") + ico(.03, 1).at(.3, 1.02, -.25).c("yellow")
    if k == 6:
        pads = sum(box(.32, .02, .32).at(x * .34, .16, z * .34).c(q) + (extrude([(-.05, -.1), (.05, -.1), (.05, 0), (.11, 0), (0, .11), (-.11, 0), (-.05, 0)], .015).rx(-90).ry(a).at(x * .34, .185, z * .34)).c("white") for x, z, q, a in ((0, -1, "hotpink", 0), (0, 1, "hotpink", 180), (1, 0, "cyan", -90), (-1, 0, "cyan", 90)))
        pad = box(1.1, .16, 1.1, .02).c("black") + pads + box(.32, .02, .32).at(0, .16, 0).c("silver") + tube([(-.4, .1, .58), (-.4, 1.0, .58), (.4, 1.0, .58), (.4, .1, .58)], .03, 6).c("red")
        return pad.at(-.6, 0, .3) + pad.at(.6, 0, .3) + box(1.5, 1.9, .5, .02).at(0, 0, -.6).c("purple") + box(1.1, .7, .03).at(0, 1.0, -.345).c("black") + box(1.0, .6, .035).at(0, 1.05, -.343).c("screen") + text("DANCE", .2, .03).at(0, 1.72, -.35).c("glow_pink") + (torus(.16, .03, 14, 5).rx(90).at(.55, .45, -.35)).mx().c("glow_cyan") + (cyl(.13, .02, 14).rx(90).at(.55, .45, -.35)).mx().c("black")
    if k == 7:
        return box(.9, .5, 2.4, .01).at(0, 0, .3).c("blue") + box(.7, .03, 2.2).rx(-3).at(0, .5, .35).c("wood_light") + (box(.1, .25, 2.4).at(.42, .45, .3)).mx().c("navy") + (box(.72, .04, 1.0).rx(-45)).at(0, .95, -1.05).rx(0).c("wood") + box(.9, 2.0, .15).at(0, 0, -1.45).c("blue") + sum((torus(r, .02, 16, 4).rx(45)).at(0, y, z).c("white") for r, y, z in ((.3, .92, -1.0), (.12, .85, -.95), (.1, 1.12, -1.2))) + sum(cyl(.08, .02, 12).rx(45).at(0, y, z).c("black") for y, z in ((.88, -.96), (1.14, -1.21))) + box(.8, .3, .02).at(0, 1.6, -1.37).c("black") + text("350", .2, .02).at(0, 1.65, -1.36).c("glow_red") + (ico(.045, 1).cen(4, 0, 0, .1)).at(.33, .56, 1.0).c("wood")
    if k == 8:
        return box(1.2, .14, 2.2, .04).at(0, .7, 0).c("blue") + box(1.04, .01, 2.04).at(0, .84, 0).c("white") + (box(1.2, .08, .08, .02).at(0, .84, 1.06)).mz().c("red") + (box(.08, .08, 2.2, .02).at(.56, .84, 0)).mx().c("red") + (box(.4, .06, .09).at(0, .84, 1.06)).mz().c("black") + torus(.2, .008, 18, 4).at(0, .85, 0).c("red") + box(1.04, .012, .02).at(0, .84, 0).c("red") + (box(.12, .7, .3).at(.4, 0, .8)).mx().mz().c("charcoal") + (cyl(.07, .02, 12).at(0, .85, 0).c("green") + cyl(.025, .06, 8).at(0, .87, 0).c("green")).at(.15, 0, .7) + (cyl(.07, .02, 12).at(0, .85, 0).c("red") + cyl(.025, .06, 8).at(0, .87, 0).c("red")).at(-.1, 0, -.75) + cyl(.045, .012, 12).at(.1, .85, .2).c("black") + (cyl(.03, 1.1, 7).at(.6, .75, 0)).mx().c("silver") + box(1.2, .22, .2, .02).at(0, 1.8, 0).c("blue") + text("3 5", .14, .22).at(0, 1.84, 0).c("glow_red")
    if k == 9:
        o = Obj(box(1.1, .8, .9, .02).c("green") + box(1.1, 1.1, .12, .01).at(0, .8, -.42).c("green") + text("WHACK", .17, .03).at(0, 1.55, -.35).c("yellow") + (cyl(.12, .01, 12).at(0, .8, 0)).cen(3, .32).at(0, 0, .2).c("black") + (cyl(.12, .01, 12).at(0, .8, 0)).cen(2, .32).at(0, 0, -.12).c("black") + (cyl(.05, .3, 9).at(0, -.15, 0).rx(90).c("red") + cyl(.015, .3, 6).at(0, .0, 0).c("wood")).rz(180).at(.35, 1.15, .35))
        mole = lambda: cyl(.09, .14, 10).c("wood") + dome(.09, 10, 3).at(0, .14, 0).c("wood") + (ico(.015, 0).at(.035, .17, .08)).mx().c("black") + ico(.02, 0).at(0, .14, .09).c("pink")
        for i, (x, z) in enumerate(((-.32, .2), (0, .2), (.32, .2), (-.16, -.12), (.16, -.12))):
            o.node(f"mole_{i}", mole().at(x, .8 if i % 2 == 0 else .62, z), (x, .8, z))
        return o.anim("pop", {f"mole_{i}": [(0, (0, 0, 0), (0, -.02 if i % 2 == 0 else 0, 0)), (.5 + i * .1, (0, 0, 0), (0, -.24 if i % 2 == 0 else .18, 0)), (1.2 + i * .1, (0, 0, 0), (0, -.02 if i % 2 == 0 else 0, 0)), (2, (0, 0, 0), (0, -.02 if i % 2 == 0 else 0, 0))] for i in range(5)})
    if k == 10:
        g = rng(5)
        return box(1.1, .8, 1.0, .02).c("red") + box(1.0, .06, .9).at(0, .8, 0).c("steel") + box(.9, .1, .5).at(0, .86, -.15).c("steel") + sum(cyl(.035, .01, 9).ry(i * 30).at(g.uniform(-.42, .42), .97 if i < 20 else .87, g.uniform(-.35, .05) if i < 20 else g.uniform(.15, .4)).c("gold") for i in range(42)) + box(1.04, .8, .94).at(0, .86, 0).c("glass") + box(1.1, .3, 1.0, .02).at(0, 1.62, 0).c("red") + text("GOLD", .18, .03).at(0, 1.68, .5).c("glow_yellow") + box(.6, .14, .1).at(0, .5, .5).c("black")
    if k in (11, 15):
        c, t = ("gold", "CHANGE") if k == 11 else ("teal", "TOKENS")
        return box(.7, 1.6, .45, .03).c(c) + box(.6, .3, .02).at(0, 1.2, .225).c("black") + text(t, .1, .02).at(0, 1.3, .235).c("glow_yellow") + box(.22, .03, .03).at(-.12, 1.0, .225).c("glow_green") + box(.03, .1, .03).at(.18, .97, .225).c("silver") + box(.36, .2, .03).at(0, .5, .22).c("black") + (cyl(.03, .008, 9).rx(20).cen(4, .06)).at(0, .54, .23).c("gold")
    if k == 12:
        return box(1.0, .7, 1.8, .02).c("orange") + box(.9, .02, 1.6).rx(4).at(0, .7, .0).c("black") + (box(.03, 1.3, 2.2).at(.5, .6, -.2)).mx().c("glass") + (cyl(.03, 2.2, 6).at(.5, 0, -1.3)).mx().c("silver") + box(1.05, .9, .06).at(0, 1.6, -1.3).c("white") + (box(.4, .03, .02).at(0, 1.75, -1.26) + box(.4, .03, .02).at(0, 2.0, -1.26) + box(.03, .28, .02).at(.2, 1.75, -1.26).mx()).c("red") + torus(.22, .02, 16, 5).at(0, 1.7, -1.02).c("red") + sum(rod((math.sin(a) * .22, 1.7, -1.02 + math.cos(a) * .22), (math.sin(a) * .12, 1.4, -1.02 + math.cos(a) * .12), .006, 3) for a in np.linspace(0, math.tau, 11)[:-1]).c("white") + box(.8, .25, .06).at(0, 2.5, -1.3).c("black") + text("48", .18, .02).at(0, 2.53, -1.26).c("glow_red") + (ico(.12, 1)).at(-.2, .82, .4).c("orange") + ico(.12, 1).at(.1, .82, .55).c("orange")
    if k == 13:
        return box(.9, .4, .9, .03).c("red") + cyl(.25, .1, 14).at(0, .4, .15).c("yellow") + box(.5, 3.0, .16, .02).at(0, .4, -.3).c("blue") + sum(box(.4, .1, .02).at(0, .7 + i * .24, -.21).c(("glow_green", "glow_yellow", "glow_orange", "glow_red")[i // 3]) for i in range(11)) + cyl(.2, .25, 14).at(0, 3.4, -.3).c("gold") + dome(.2, 14, 3).at(0, 3.62, -.3).c("gold") + (box(.3, .18, .18, .02).at(0, .95, 0).c("wood") + cyl(.025, .9, 7).c("wood_light")).rz(-15).at(.7, 0, .2)
    if k == 14:
        return box(1.6, 2.0, .06, .01).at(0, 0, -.4).c("violet") + box(.8, 2.0, .8, .01).at(.4, 0, 0).c("violet") + box(.06, 2.0, .8).at(-.77, 0, 0).c("violet") + box(1.6, .08, .8).at(0, 1.95, 0).c("violet") + loft([[(x, y, .36 + .03 * math.cos(i * math.pi)) for i, x in enumerate(np.linspace(-.74, 0, 9))] + [(x, y, .34 + .03 * math.cos(i * math.pi)) for i, x in list(enumerate(np.linspace(-.74, 0, 9)))[::-1]] for y in (1.9, .8)]).c("red") + cyl(.16, .45, 10).at(-.35, 0, 0).c("chrome") + text("PHOTO", .16, .03).at(.4, 1.7, .4).c("white") + sum(box(.2, .2, .02).at(.2 + (i % 2) * .4, .75 + (i // 2) * .28, .405).c(q) for i, q in enumerate(("yellow", "sky", "pink", "lime", "orange", "cyan")))
    g = rng(8)
    b = (box(.04, 1.8, .4).at(1.0, 0, 0)).mx().c("wood_dark") + box(2, .04, .4).rep(4, 0, .55, 0).at(0, .05, 0).c("wood") + box(2, 1.8, .02).at(0, 0, -.2).c("purple")
    cs = ("red", "yellow", "blue", "green", "hotpink", "orange", "cyan")
    for r in range(3):
        for i in range(6):
            x, y = -.8 + i * .32, .09 + r * .55
            t = int(g.integers(4))
            c = cs[int(g.integers(7))]
            b += ((ico(.1, 1).at(0, .1, 0) + ico(.08, 1).at(0, .25, 0) + (ico(.03, 0).at(.05, .32, 0)).mx()) if t == 0 else (box(.2, .2, .2, .02) if t == 1 else (ico(.12, 1).at(0, .12, 0) if t == 2 else cyl(.09, .28, 10)))).at(x, y, 0).c(c) + (ico(.02, 0).at(x, y + .24, .08).c("black") if t == 0 else box(.205, .205, .05).at(x, y, 0).c("white") if t == 1 else Mesh())
    return b
