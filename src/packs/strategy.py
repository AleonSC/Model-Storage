"""Strategy, tower defence and city-builder: upgradeable towers (levels 1-3), path tiles, hex map tiles, RTS bases, resources and map markers."""
from font import text
from kit import *


def rf(r, h, n=8, c="blue"):
    return cone(r, h, n).c(c)


def tbase(l, wood=False):
    """Stone tower base that grows with level; returns (mesh, top height, radius)."""
    h, r = (.9, 1.35, 1.8)[l], (.62, .68, .74)[l]
    if wood and l == 0:
        return (rod((.5, 0, .5), (.38, h, .38), .06, 5)).mx().mz().c("wood_dark") + (rod((-.48, .1, .48), (.4, h - .1, .4), .035, 4)).rad(4).c("wood") + box(1.1, .1, 1.1).at(0, h, 0).c("wood"), h + .1, r
    c, d = ("cobble", "stone_dark") if l < 2 else ("marble", "slate")
    m = cyl(r + .1, .16, 10).c(d) + cyl(r, h, 10, r * .86).c(c) + cyl(r + .06, .14, 10, r + .1).at(0, h, 0).c(d) + (box(.2, .16, .14).at(0, h + .12, r)).rad(8).c(c)
    m += sum(box(.22, .1, .05, .01).at(0, float(y), r * (1 - .14 * y / h) - .01).ry(a) for y, a in zip(np.linspace(.25, h - .2, 7), (0, 130, 250, 60, 190, 310, 100))).c(d)
    if l:
        m += (box(.16, .34, .04).at(0, h * .45, r * .93).c("charcoal")).rad(4)
    if l == 2:
        m += torus(r * .93, .035, 10, 4).at(0, h * .32, 0).c("gold")
    return m, h + .14, r


def tw(l, body, top, spin=None, wood=False, pv=None, clip=None):
    m, h, r = tbase(l, wood)
    o = Obj(m + (body(l, r).at(0, h, 0) if body else Mesh()))
    t = top(l, r)
    o.node("turret", t.at(0, h, 0), (0, h, 0))
    if clip == "spin":
        o.anim("idle", {"turret": [(i * .8, (0, 90 * i, 0)) for i in range(5)]})
    elif clip == "scan":
        o.anim("idle", {"turret": [(0, (0, 0, 0)), (1, (0, 40, 0)), (3, (0, -40, 0)), (4, (0, 0, 0))]})
    return o


def _towers():
    kinds = ("archer", "cannon", "mage", "ice", "fire", "poison", "ballista", "tesla", "mortar", "barracks", "gold_mine", "gatling", "laser", "missile", "flame", "slow_field")
    return {f"{k}_{l + 1}": dict(k=k, l=l) for k in kinds for l in range(3)}


@model("tower defence defense strategy turret upgrade", v=_towers(), limit=8000)
def tower(k, l):
    s = (.8, 1, 1.2)[l]
    tc = ("wood_light", "silver", "gold")[l]
    if k == "archer":
        roof_ = lambda l, r: (cyl(.045, .75, 6).at(r * .72, 0, 0)).rad(4, start=45).c("wood_dark") + cone(r * 1.35, .55 + l * .2, 8).at(0, .75, 0).c(("wood", "green", "blue")[l]) + (ico(.06, 1).at(0, 1.32 + l * .2, 0) + (rod((0, 1.3, 0), (0, 1.75 + l * .2, 0), .015, 4) + extrude([(0, 0), (.3, .09), (0, .18)], .015).at(0, 1.55 + l * .2, 0)).c("red") if l else ico(.05, 0).at(0, 1.3, 0)).c("gold" if not l else "red")
        def archer(l, r):
            c = ("leather", "green", "blue_dark")[l]
            return (lathe([(.15, 0), (.13, .25), (.08, .4), (0, .4)], 8).c(c) + ico(.1, 1).at(0, .48, 0).c("skin2") + cone(.13, .2, 7).rx(-12).at(0, .5, -.02).c(c) + (tube(curve([(-.0, .1, .25), (0, .2, .33), (0, .32, .36), (0, .44, .33), (0, .54, .25)], 1), .015, 5).c(tc) + rod((0, .1, .25), (0, .54, .25), .004, 3).c("white") + rod((0, .32, .1), (0, .32, .5), .008, 4).c("wood_light") + cone(.02, .06, 4).rx(90).at(0, .32, .5).c("silver")) + (rod((.13, .33, 0), (.02, .32, .3), .035, 5) + rod((-.13, .33, 0), (-.02, .32, .12), .035, 5)).c(c))
        return tw(l, roof_, archer, wood=True, clip="scan")
    if k == "cannon":
        return tw(l, None, lambda l, r: cyl(.32 * s, .1, 12).c("wood_dark") + (box(.06, .3, .4).at(.2 * s, .05, 0)).mx().c("wood") + sum(lathe([(0, -.25), (.13, -.24), (.15, -.1), (.12, .3), (.11, .5), (.14, .52), (.14, .58), (.08, .58), (.07, .4), (0, .4)], 11).sc(s).rx(82).at(x, .32, 0) for x in ((0,) if l < 2 else (-.14, .14))).c("iron" if l < 2 else "gunmetal") + (torus(.14, .025, 11, 4).sc(s).rx(82).at(0, .33, .1)).c(tc), clip="scan")
    if k in ("mage", "ice", "fire", "poison"):
        c, g, c2 = {"mage": ("purple", "glow_purple", "violet"), "ice": ("ice", "glow_cyan", "cobalt"), "fire": ("red_dark", "glow_orange", "charcoal"), "poison": ("leaf_dark", "glow_green", "moss")}[k]
        def bd(l, r):
            if k == "mage":
                return (tube([(r * .75, 0, 0), (r * .85, .35, 0), (r * .5, .75 + l * .1, 0)], [.07, .06, .02], 5)).rad(3 + l).c(c)
            if k == "ice":
                return sum(cone(.13, h, 5).rx(t).ry(a).at(math.sin(math.radians(a)) * r * .6, 0, math.cos(math.radians(a)) * r * .6) for a, h, t in ((0, .6, 20), (72, .45, 25), (144, .65, 18), (216, .4, 28), (288, .55, 22))).c("ice")
            if k == "fire":
                return lathe([(.3, 0), (.2, .15), (.42, .42), (.38, .42), (.17, .17), (0, .17)], 10).sc(s).c(c2)
            return lathe([(.25, 0), (.42, .12), (.46, .3), (.38, .42), (.42, .46), (.34, .46), (.32, .4), (0, .4)], 11).sc(s).c("charcoal") + cyl(.33 * s, .02, 11).at(0, .38 * s, 0).c("glow_green")
        def tp(l, r):
            if k == "mage":
                return Mesh(np.array(ico(.2 * s, 0).v) * (1, 1.6, 1), ico(.2 * s, 0).f, ico(.2 * s, 0).col, ico(.2 * s, 0).sm).at(0, .75 + l * .1, 0).c(g) + (torus(.36 * s, .022, 18, 4).rx(20).at(0, .75 + l * .1, 0).c("gold") if l else Mesh()) + (torus(.45 * s, .018, 18, 4).rx(-35).at(0, .75 + l * .1, 0).c("gold") if l > 1 else Mesh())
            if k == "ice":
                return (cone(.16, .5, 6) + cone(.16, .22, 6).rx(180)).sc(s).at(0, .85, 0).c(g) + (sum((cone(.05, .16, 5) + cone(.05, .08, 5).rx(180)).at(math.sin(a) * .42, .85, math.cos(a) * .42) for a in np.linspace(0, math.tau, 2 + l * 2)[:-1]).c("ice") if l else Mesh())
            if k == "fire":
                return (cone(.26, .85, 7).at(0, .3, 0).c(g) + cone(.17, .6, 6).at(.08, .32, .1).c("glow_yellow") + cone(.13, .5, 6).at(-.13, .3, -.06).c("glow_red")).sc(s) + (sum(ico(.05, 0).at(math.sin(a) * .35, .9 + .1 * math.sin(a * 3), math.cos(a) * .35) for a in np.linspace(0, math.tau, 2 + l * 2)[:-1]).c("glow_yellow") if l else Mesh())
            return sum(ico(q, 1).at(x, y, z) for q, x, y, z in ((.12, .05, .5, .05), (.08, -.15, .55, .02), (.06, .12, .68, -.1), (.05, -.05, .8, .08), (.09, 0, .45, -.18))[:3 + l]).sc(s).c(g) + tube([(.25, .3, .1), (.15, .75, .05), (.05, .95, 0)], .025, 5).sc(s).c("wood")
        return tw(l, bd, tp, clip="spin")
    if k == "ballista":
        return tw(l, None, lambda l, r: (cyl(.12, .28, 8).c("wood_dark") + box(.16, .14, 1.0, .02).at(0, .28, 0).c("wood") + (tube(curve([(0, .36, .35), (.3, .36, .33), (.55, .36, .1)], 1), [.05, .045, .035, .03, .025][:5], 5) + rod((.55, .36, .1), (0, .4, -.3), .01, 3)).mx().c(tc if l else "wood_light") + sum(rod((x, .44, -.3), (x, .44, .6), .022, 5).c("wood_light") + cone(.05, .16, 4).rx(90).at(x, .44, .58).c("steel") for x in ((0,) if l < 2 else (-.05, .05))) + torus(.09, .02, 9, 4).rx(90).at(0, .34, -.45).c("iron")).sc(s), wood=True, clip="scan")
    if k == "tesla":
        return tw(l, lambda l, r: (cyl(.18, .9, 9, .12).c("gunmetal") + sum(torus(.24 - i * .025, .035, 12, 5).at(0, .12 + i * .17, 0) for i in range(5)).c("copper")).sc(s), lambda l, r: (ico(.22, 1).at(0, 1.05, 0).c("chrome") + torus(.34, .05, 14, 5).at(0, .95, 0).c(tc if l else "steel") + (tube([(.3, 1.0, 0), (.42, 1.12, .05), (.4, 1.2, -.05), (.55, 1.3, .02)], [.02, .02, .015, .004], 3)).rad(2 + l).c("glow_cyan")).sc(s), clip="spin")
    if k == "mortar":
        return tw(l, None, lambda l, r: (cyl(.38, .1, 12).c("wood_dark") + (extrude([(-.22, 0), (.22, 0), (.08, .36), (-.08, .36)], .07).ry(90).at(.24, .08, 0)).mx().c("wood" if l < 2 else "gunmetal") + lathe([(0, -.2), (.16, -.18), (.22, 0), (.2, .32), (.24, .36), (.24, .42), (.15, .42), (.14, .1), (0, .1)], 12).rx(32).at(0, .34, 0).c("iron") + torus(.22, .03, 12, 4).rx(32).at(0, .4, .05).c(tc) + ico(.13, 1).rx(32).at(0, .62, .17).c("charcoal")).sc(s), clip="scan")
    if k == "barracks":
        b = lambda l: box(1.5, .8 + l * .25, 1.2).c(("wood", "cobble", "marble")[l]) + gable(1.5, .55, 1.2).at(0, .8 + l * .25, 0).c("wood_light") + roof(1.5, .55, 1.2, .08, .12).at(0, .8 + l * .25, 0).c(("wood_dark", "green", "blue")[l]) + box(.42, .58, .06).at(0, 0, .6).c("wood_dark") + torus(.05, .012, 8, 3).rx(90).at(.1, .3, .65).c("iron") + (cyl(.18, .04, 10).rx(90).at(.48, .5, .6).c("red") + cyl(.06, .07, 8).rx(90).at(.48, .5, .6).c("gold")).mx() + box(1.7, .08, 1.4).c("stone") + (box(.16, .18, .16).at(.72, 0, .58)).mx().mz().c("stone_dark")
        fl = cyl(.025, .9, 5).c("wood_dark")
        o = Obj(b(l) + (fl.at(0, 1.3 + l * .25, 0)) + ((cyl(.28, 1.5, 9).c("cobble" if l == 1 else "marble") + cone(.36, .5, 9).at(0, 1.5, 0).c("blue" if l == 2 else "green")).at(.95, 0, -.4) if l else Mesh()) + ((cyl(.28, 1.5, 9).c("marble") + cone(.36, .5, 9).at(0, 1.5, 0).c("blue")).at(-.95, 0, -.4) if l == 2 else Mesh()) + (rod((.7, 0, .75), (.6, .8, .65), .015, 4) + rod((.62, 0, .78), (.62, .8, .65), .015, 4)).c("wood") + sum(cone(.03, .1, 4).at(x, .8, .65) for x in (.6, .62)).c("silver"))
        return o.node("flag", extrude([(0, 0), (.42, .12), (0, .24)], .015).at(.02, 1.92 + l * .25, 0).c("red"), (0, 1.9 + l * .25, 0)).anim("wave", {"flag": [(0, (0, 15, 0)), (.5, (0, -20, 0)), (1, (0, 15, 0))]})
    if k == "gold_mine":
        return rock(.95, 3, .3, .8).sc(1.1, .85 + l * .15, 1).c("stone") + extrude([(-.4, 0), (.4, 0), (.4, .5), (.2, .72), (-.2, .72), (-.4, .5)], .3).at(0, 0, .82).c("black") + ((box(.1, .75, .12).at(.42, 0, .98)).mx() + box(1.05, .12, .14).at(0, .72, .98)).c("wood") + (box(.04, .04, 1.1).at(.14, .02, 1.3)).mx().c("steel") + sum(box(.44, .03, .08).at(0, 0, .95 + i * .2) for i in range(5)).c("wood_dark") + (box(.4, .24, .5, .03).at(0, .12, 1.45).c(("wood", "steel", "gold")[l]) + (cyl(.07, .05, 9).rz(-90).at(.2, .08, 1.3)).mx().c("iron") + (cyl(.07, .05, 9).rz(-90).at(.2, .08, 1.6)).mx().c("iron") + sum(rock(.09, i).at(-.1 + (i % 3) * .1, .38, 1.33 + (i // 3) * .13) for i in range(6)).c("gold")) + sum(ico(.07 + (i % 3) * .02, 0).at(math.sin(a) * .85, .35 + (i % 4) * .17, math.cos(a) * .82) for i, a in enumerate(np.linspace(.9, 5.4, 3 + l * 4))).c("gold")
    # sci-fi towers share a metal base
    m = cyl(.72, .14, 8).c("gunmetal") + cyl(.55, .5 + l * .3, 8, .42).at(0, .14, 0).c(("gray", "steel", "white")[l]) + (box(.16, .4 + l * .25, .1).at(0, .1, .52)).rad(4).c("charcoal") + (box(.05, .3 + l * .2, .02).at(0, .2, .575)).rad(4).c(("glow_blue", "glow_orange", "glow_purple")[l]) + cyl(.5, .08, 14).at(0, .64 + l * .3, 0).c("charcoal")
    h = .72 + l * .3
    gl = ("glow_blue", "glow_orange", "glow_purple")[l]
    head = box(.46, .36, .56, .06).at(0, .16, 0).c(("steel", "white", "white")[l]) + (box(.08, .3, .3, .02).at(.26, .12, 0)).mx().c("gunmetal")
    if k == "gatling":
        t = head + sum((sum(cyl(.022, .55, 6).rx(90).at(x + math.cos(a) * .06, .34 + math.sin(a) * .06, .28) for a in np.linspace(0, math.tau, 7)[:-1]).c("steel") + cyl(.1, .06, 10).rx(90).at(x, .34, .3).c("charcoal") + cyl(.1, .05, 10).rx(90).at(x, .34, .68).c("charcoal")) for x in ((0,), (-.13, .13), (-.24, 0, .24))[l]) + box(.2, .2, .2, .03).at(0, .5, -.12).c("olive")
    elif k == "laser":
        t = head + sum((cyl(.07, .6, 9, .05).rx(90).at(x, .34, .25).c("white" if l else "gray") + sum(torus(.085, .018, 10, 4).rx(90).at(x, .34, .4 + i * .13) for i in range(3)).c("charcoal") + ico(.055, 1).at(x, .34, .87).c(gl)) for x in ((0,), (-.13, .13), (-.24, 0, .24))[l]) + ico(.1, 1).at(0, .56, -.1).c(gl)
    elif k == "missile":
        n = (1, 2, 3)[l]
        t = cyl(.14, .2, 8).c("charcoal") + (box(.26 * 2 + .06, .2 * n + .06, .6, .02).at(0, 0, 0).c("olive" if l < 2 else "white") + sum((cyl(.085, .05, 9).rx(90).at(x, .13 + i * .2, .29).c("black") + cone(.065, .16, 8).rx(90).at(x, .13 + i * .2, .29).c("red")) for x in (-.14, .14) for i in range(n))).rx(-18).at(0, .18, 0)
    elif k == "flame":
        t = head + sum(cyl(.06, .5, 9, .1).rx(90).at(x, .34, .25).c("charcoal") + cone(.09, .45, 7).rx(90).at(x, .34, .74).c("glow_orange") + cone(.05, .28, 6).rx(90).at(x, .34, .76).c("glow_yellow") for x in ((0,), (-.13, .13), (-.24, 0, .24))[l]) + (cyl(.1, .4, 9).at(.12, .2, -.36)).mx().c("red_dark")
    else:
        t = cyl(.1, .7, 8).c("steel") + sum(torus(.26 + i * .1, .03, 18, 5).at(0, .3 + i * .22, 0) for i in range(1 + l)).c(gl) + ico(.14, 1).at(0, .85, 0).c(gl) + (rod((.1, .1, 0), (.26 + l * .1, .3 + l * .22, 0), .02, 4)).rad(3).c("charcoal")
    return Obj(m).node("turret", t.at(0, h, 0), (0, h, 0)).anim("idle", {"turret": [(0, (0, 0, 0)), (1, (0, 40, 0)), (3, (0, -40, 0)), (4, (0, 0, 0))]})


@model("tower defence tile path map", v={n: dict(k=i) for i, n in enumerate(("grass", "straight", "corner", "tee", "cross", "end", "spawn", "base", "slot", "hill", "water", "river", "river_bend", "bridge", "trees", "rocks", "crystal", "ramp", "snow", "snow_straight", "snow_corner", "sand", "sand_straight", "sand_corner", "lava", "lava_straight", "lava_corner", "tech", "tech_straight", "tech_corner"))})
def td_tile(k):
    """2 x 2 m tiles, top at y = .2; paths enter at edge midpoints."""
    th = {18: ("snow", "ice", "snow"), 21: ("sand", "sandstone", "sand"), 24: ("stone_dark", "lava", "charcoal"), 27: ("gunmetal", "glow_blue", "charcoal")}
    b = max([q for q in th if q <= k], default=None)
    top, path, side = th[b] if b else ("grass", "dirt", "dirt")
    t = k - b if b else k
    if b:
        t = (0, 1, 2)[t]
    base = box(2, .16, 2).c("mud" if not b else side if side != top else "dirt") + box(2, .06, 2).at(0, .14, 0).c(top)
    w = .42
    A = [(math.cos(a), math.sin(a)) for a in np.linspace(0, math.pi / 2, 9)]
    if t == 0:
        d = {None: sum(cone(.03, .12, 3).at(x, .2, z) for x, z in ((.5, .4), (-.6, -.3), (.1, -.7), (-.3, .6))).c("grass_dark"), 18: ico(.12, 1).sc(1.6, .4, 1.2).at(.4, .2, -.3).c("white"), 21: sum(box(.5, .012, .03).ry(8).at(x, .2, z) for x, z in ((.3, .4), (-.4, -.2), (.2, -.6))).c("sandstone"), 24: rock(.16, 2).at(.5, .2, .4).c("charcoal"), 27: (box(1.9, .012, .02).at(0, .2, .5) + box(.02, .012, 1.9).at(.5, .2, 0)).c("glow_blue")}[b]
        return base + d
    if t == 1:
        return base + box(w * 2, .02, 2).at(0, .195, 0).c(path) + (box(.05, .05, 2).at(w + .03, .195, 0)).mx().c("stone" if not b else side if b != 27 else "steel")
    if t == 2:
        c = lambda r0, r1, h: slab([(-1 + x * r1, -1 + z * r1) for x, z in A[::-1]] + [(-1 + x * r0, -1 + z * r0) for x, z in A], h)
        return base + c(1 - w, 1 + w, .02).at(0, .195, 0).c(path) + (c(1 + w, 1 + w + .05, .05) + c(1 - w - .05, 1 - w, .05)).at(0, .195, 0).c("stone" if not b else side if b != 27 else "steel")
    H = lambda x0, x1, z0, z1: box(x1 - x0, .02, z1 - z0).at((x0 + x1) / 2, .195, (z0 + z1) / 2)
    if k == 3:
        return base + (H(-w, w, -1, w) + H(-1, 1, -w, w)).c(path)
    if k == 4:
        return base + (H(-w, w, -1, 1) + H(-1, 1, -w, w).at(0, .001, 0)).c(path)
    if k == 5:
        return base + (H(-w, w, 0, 1) + cyl(w, .021, 14).at(0, .195, 0)).c(path)
    if k == 6:
        return base + (H(-w, w, 0, 1) + cyl(.7, .021, 16).at(0, .195, 0)).c(path) + torus(.62, .09, 16, 5).rx(90).at(0, .85, -.1).c("stone_dark") + cyl(.58, .04, 16).rx(90).at(0, .85, -.12).c("glow_purple") + sum(rock(.16, i).at(x, .2, -.05) for i, x in enumerate((-.6, .6, -.45, .5))).c("stone")
    if k == 7:
        return base + H(-w, w, 0, 1).c(path) + box(1.1, .8, .8).at(0, .2, -.35).c("cobble") + (cyl(.24, 1.2, 9).c("cobble") + cone(.32, .45, 9).at(0, 1.2, 0).c("blue")).at(.6, .2, -.1).mx() + (box(.16, .14, .12).cen(4, .28)).at(0, 1.0, .0).c("cobble") + extrude([(-.22, 0), (.22, 0), (.22, .35), (0, .52), (-.22, .35)], .04).at(0, .2, .06).c("wood_dark") + rod((0, 1, -.4), (0, 1.9, -.4), .02, 5).c("wood") + extrude([(0, 0), (.4, .12), (0, .24)], .02).at(0, 1.62, -.4).c("red")
    if k == 8:
        return base + cyl(.78, .06, 10).at(0, .2, 0).c("stone") + cyl(.66, .07, 10).at(0, .2, 0).c("dirt") + (box(.16, .12, .12, .02).at(0, .2, .76)).rad(8).c("stone_dark") + (box(.08, .015, .45) + box(.45, .015, .08)).at(0, .268, 0).c("glow_yellow")
    if k == 9:
        return base + sum(slab([(math.cos(a) * r * (1 + .06 * math.sin(a * 3 + r)), math.sin(a) * r * (1 + .06 * math.cos(a * 2))) for a in np.linspace(math.tau, 0, 13)[:-1]], .3).at(0, .2 + i * .28, 0).c(c) for i, (r, c) in enumerate(((.95, "stone"), (.75, "stone_dark"), (.5, "grass"))))
    if k == 10:
        return box(2, .1, 2).c("sand") + box(2, .04, 2).at(0, .1, 0).c("water") + sum(box(.35, .008, .04).ry(5).at(x, .14, z) for x, z in ((.4, .5), (-.5, .1), (.2, -.5))).c("white")
    if k in (11, 13):
        r = box(2, .1, 2).c("mud") + box(1.24, .015, 2).at(0, .1, 0).c("water") + (box(.42, .1, 2).at(.79, .1, 0)).mx().c("grass") + (box(.06, .04, 2).at(.6, .1, 0)).mx().c("sand") + sum(box(.03, .005, .3).at(x, .115, z) for x, z in ((.2, .4), (-.25, -.1), (.1, -.6))).c("white")
        return r + (Mesh() if k == 11 else (box(.12, .05, .9).rep(16, .125, 0, 0).at(-.94, .22, 0)).c("wood") + (box(2, .06, .06).at(0, .45, .42) + (box(.07, .32, .07).cen(4, .55)).at(0, .2, .42)).mz().c("wood_dark"))
    if k == 12:
        c = lambda r0, r1, h: slab([(-1 + x * r1, -1 + z * r1) for x, z in A[::-1]] + [(-1 + x * r0, -1 + z * r0) for x, z in A], h)
        return box(2, .1, 2).c("mud") + c(.38, 1.62, .015).at(0, .1, 0).c("water") + slab([(-1, -1)] + [(-1 + x * .38, -1 + z * .38) for x, z in A][::-1], .1).at(0, .1, 0).c("grass") + slab([(1, 1), (1, -1), (.62, -1)] + [(-1 + x * 1.62, -1 + z * 1.62) for x, z in A[1:-1]] + [(-1, .62), (-1, 1)], .1).at(0, .1, 0).c("grass")
    if k == 14:
        return base + sum((cyl(.05, .2, 6).c("bark") + sum(cone(.28 - i * .07, .35, 7).at(0, .15 + i * .2, 0) for i in range(3)).c("pine" if j % 2 else "leaf_dark")).sc(s).at(x, .2, z) for j, (x, z, s) in enumerate(((.5, .4, 1), (-.5, .5, 1.2), (.1, -.5, 1.3), (-.6, -.4, .9), (.65, -.45, .8))))
    if k == 15:
        return base + sum(rock(r, i, .25, .8).at(x, .2, z) for i, (r, x, z) in enumerate(((.42, 0, 0), (.25, .55, .3), (.2, -.5, .4), (.28, -.4, -.45), (.14, .5, -.5)))).c("stone")
    if k == 16:
        return base + rock(.4, 1, .2, .5).at(0, .2, 0).c("stone_dark") + sum((cyl(.1, h, 6, .12) + cone(.12, .18, 6).at(0, h, 0)).rx(t).ry(a).at(x, .25, z) for h, t, a, x, z in ((.7, 5, 0, 0, 0), (.45, 25, 80, .2, .05), (.5, 25, 200, -.1, -.15), (.35, 35, 310, -.2, .15))).c("cyan")
    return base + (lambda q: q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm))(loft([[(x, .19, -1), (x, .19, 1), (x, 1.0, 1), (x, 1.0, .8)] for x in (-1, 1)])).c("grass") + (lambda q: q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm))(loft([[(x, .15, -1), (x, .19, .99), (x, 1.015, .99), (x, 1.015, .8), (x, .215, -1)] for x in (-w, w)])).c(path)


@model("hex tile strategy map board terrain", v={n: dict(k=i) for i, n in enumerate(("grass", "forest", "pine_forest", "jungle", "hill", "mountain", "mountain_snow", "volcano", "water", "deep_water", "coast", "river", "river_bend", "road", "road_bend", "road_cross", "desert", "dunes", "oasis", "swamp", "snow", "ice", "farm", "village", "town", "castle", "mine", "lumber", "quarry", "harbor", "tower", "ruins", "camp", "crystal", "island", "blank_red", "blank_blue"))}, limit=5000)
def hex(k):
    """Pointy-side hexes, 1 m from centre to corner, top at y = .2. Flat edges face +Z and -Z."""
    N = ("grass", "forest", "pine_forest", "jungle", "hill", "mountain", "mountain_snow", "volcano", "water", "deep_water", "coast", "river", "river_bend", "road", "road_bend", "road_cross", "desert", "dunes", "oasis", "swamp", "snow", "ice", "farm", "village", "town", "castle", "mine", "lumber", "quarry", "harbor", "tower", "ruins", "camp", "crystal", "island", "blank_red", "blank_blue")
    n = N[k]
    P = [(math.cos(a), math.sin(a)) for a in np.radians(np.arange(0, -360, -60))]
    pr = lambda r, h: slab([(x * r, z * r) for x, z in P], h)
    base = lambda c, d="dirt": pr(.98, .14).c(d) + pr(.98, .07).at(0, .13, 0).c(c)
    sea = lambda c="water": pr(.98, .1).c("sand") + pr(.98, .05).at(0, .09, 0).c(c)
    g = rng(k + 1)
    pt = lambda m, r=.75, d=.3: _scatter(g, m, r, d)
    e = .849
    tree = lambda s=1, c="leaf": cyl(.03, .14, 5).sc(s).c("bark") + ico(.13, 1).sc(s, s * 1.1, s).at(0, .24 * s, 0).c(c)
    pine_ = lambda s=1: cyl(.025, .1, 5).sc(s).c("bark") + (cone(.13, .2, 6).at(0, .07, 0) + cone(.1, .2, 6).at(0, .19, 0)).sc(s).c("pine")
    house = lambda c="red": box(.2, .14, .17).c("cream") + roof(.2, .11, .17, .025, .025).at(0, .14, 0).c(c) + gable(.2, .11, .17).at(0, .14, 0).c("cream") + box(.05, .09, .01).at(0, 0, .086).c("wood_dark")
    if n in ("grass", "snow", "desert", "ice"):
        c = {"grass": "grass", "snow": "snow", "desert": "sand", "ice": "ice"}[n]
        d = {"grass": sum(cone(.02, .08, 3).at(x, .2, z) for x, z in pt(7)).c("grass_dark"), "snow": sum(ico(.09, 1).sc(1.4, .4, 1).at(x, .2, z) for x, z in pt(3)).c("white"), "desert": (cyl(.04, .28, 7).c("green") + tube([(0, .12, 0), (.1, .13, 0), (.1, .22, 0)], .025, 5).c("green")).at(.3, .2, .1) + rock(.07, 1).at(-.35, .2, -.2).c("sandstone"), "ice": sum(rod((x, .2, z), (x + .3, .2, z + .12), .006, 3) for x, z in ((-.4, .1), (0, -.3), (.1, .3))).c("white")}[n]
        return base(c, "ice" if n == "ice" else "dirt") + d
    if n == "forest":
        return base("grass") + sum(tree(float(g.uniform(.8, 1.3)), ("leaf", "leaf_dark", "leaf_light")[i % 3]).at(x, .2, z) for i, (x, z) in enumerate(pt(11, .75, .24)))
    if n == "pine_forest":
        return base("grass_dark") + sum(pine_(float(g.uniform(.9, 1.5))).at(x, .2, z) for x, z in pt(13, .75, .22))
    if n == "jungle":
        pal = lambda s: tube([(0, 0, 0), (.02, .18, 0), (.06, .34, 0)], [.03, .022, .02], 5).c("bark") + (tube([(0, 0, 0), (.1, .04, 0), (.2, -.05, 0)], [.02, .04, .005], 3).sc(1, .5, 1)).rad(6).at(.06, .34, 0).c("leaf")
        return base("grass_dark") + sum(pal(1).sc(float(g.uniform(.9, 1.4))).ry(i * 70).at(x, .2, z) for i, (x, z) in enumerate(pt(8, .7, .3))) + sum(ico(.08, 1).at(x, .22, z) for x, z in pt(6, .75, .2)).c("moss")
    if n == "hill":
        return base("grass") + sum(ico(r, 1).sc(1.2, .6, 1).at(x, .2, z).map(lambda x, y, z: (x, max(y, .2), z)) for r, x, z in ((.45, -.15, .05), (.3, .4, -.15), (.25, .15, .4))).c("grass_dark")
    if n in ("mountain", "mountain_snow", "volcano"):
        def pk(r, h, sd, c, cap):
            q = rng(sd)
            m = loft([[(math.cos(a) * r * s * float(q.uniform(.82, 1.1)), y * h, math.sin(a) * r * s * float(q.uniform(.82, 1.1))) for a in np.linspace(0, math.tau, 9)[:-1]] for y, s in ((0, 1), (.35, .68), (.7, .32), (1, .03 if n != "volcano" else .22))])
            m = (m if m.volume() > 0 else Mesh(m.v, m.f[:, ::-1], m.col, m.sm)).c(c)
            return m.cif(cap, lambda x, y, z: y > h * .68) if cap else m
        if n == "volcano":
            return base("stone_dark", "charcoal") + pk(.75, .8, 4, "charcoal", None).at(0, .2, 0) + cyl(.13, .02, 9).at(0, 1.0, 0).c("lava") + sum(tube([(math.sin(a) * .14, 1.0, math.cos(a) * .14), (math.sin(a) * .34, .68, math.cos(a) * .34), (math.sin(a) * .58, .38, math.cos(a) * .58), (math.sin(a) * .72, .21, math.cos(a) * .72)], [.03, .04, .045, .06], 5) for a in (.3, 2.4, 4.3)).c("lava") + sum(ico(r, 1).at(x, y, 0) for r, x, y in ((.09, .02, 1.18), (.12, .1, 1.36), (.08, .0, 1.5))).c("gray")
        cap = "snow"
        return base("grass" if n == "mountain" else "snow") + pk(.5, .95 if n == "mountain" else 1.15, 1, "stone", cap).at(-.1, .2, 0) + pk(.38, .65, 2, "stone_dark", cap if n != "mountain" else None).at(.4, .2, .2) + pk(.3, .5, 3, "stone", cap if n != "mountain" else None).at(-.05, .2, .5)
    if n in ("water", "deep_water"):
        return sea("water" if n == "water" else "blue_dark") + sum(tube([(x - .1, .142, z), (x, .15, z + .02), (x + .1, .142, z)], .012, 3) for x, z in pt(4, .6)).c("white")
    if n == "coast":
        return sea() + slab([(P[i][0] * .98, P[i][1] * .98) for i in (3, 4, 5, 0)] + [(.5, .1), (.1, -.05), (-.4, .12)], .15).at(0, 0, 0).map(lambda x, y, z: (x, y * 1.05, z)).c("sand") + slab([(P[i][0] * .98, P[i][1] * .98) for i in (3, 4, 5, 0)] + [(.4, -.1), (0, -.22), (-.45, -.08)], .2).c("grass") + tree().at(-.4, .2, -.4)
    if n in ("river", "river_bend", "road", "road_bend"):
        w = .2 if "river" in n else .13
        c = "water" if "river" in n else "sandstone"
        Q = [(0, 0, -e), (0, 0, e)] if not n.endswith("bend") else curve([(0, 0, -e), (0, 0, -.45), (.2, 0, -.05), (.5, 0, .2887 * .9), (e * math.cos(math.radians(30)), 0, e * .5)], 2)
        s = sweep(Q, [(-w, 0), (w, 0), (w, .013), (-w, .013)]).at(0, .195, 0).c(c)
        s += (Mesh() if "road" in n else sweep(Q, [(-w - .05, 0), (w + .05, 0), (w + .05, .009), (-w - .05, .009)]).at(0, .195, 0).c("sand"))
        return base("grass") + s + tree(.9).at(-.5, .2, .25) + tree(.7, "leaf_dark").at(-.45, .2, -.2) + rock(.08, 2).at(.35, .2, -.45).c("stone")
    if n == "road_cross":
        return base("grass") + sum(box(.26, .013, e).at(0, .195, e / 2).ry(a) for a in range(0, 360, 60)).c("sandstone") + cyl(.2, .015, 12).at(0, .195, 0).c("sandstone") + cyl(.02, .35, 5).at(.24, .2, .24).c("wood") + box(.2, .06, .02).ry(20).at(.24, .45, .25).c("wood_light")
    if n == "dunes":
        return base("sand") + sum(tube([(-.3, 0, 0), (0, .08, .05), (.3, 0, 0)], [.02, .13, .02], 6).map(lambda x, y, z: (x, max(0, y), z)).at(x, .2, z) for x, z in ((-.2, -.4), (.3, -.05), (-.25, .3), (.25, .55))).c("wheat")
    if n == "oasis":
        return base("sand") + cyl(.35, .012, 12).sc(1.2, 1, .9).at(0, .2, 0).c("water") + pipe(.4, .34, .02, 12).sc(1.2, 1, .9).at(0, .198, 0).c("grass") + sum((tube([(0, 0, 0), (.02, .2, 0), (.07, .4, 0)], [.03, .022, .02], 5).c("bark") + (tube([(0, 0, 0), (.1, .04, 0), (.2, -.05, 0)], [.02, .04, .005], 3).sc(1, .5, 1)).rad(6).at(.07, .4, 0).c("leaf")).ry(a).at(x, .2, z) for a, x, z in ((0, .5, .15), (140, -.45, .25), (70, -.2, -.45)))
    if n == "swamp":
        return base("moss", "mud") + sum(cyl(r, .012, 9).at(x, .2, z) for r, x, z in ((.25, -.25, .2), (.2, .35, -.2), (.15, .2, .45))).c("olive") + sum((cyl(.04, .35, 5, .02) + rod((0, .25, 0), (.12, .4, .03), .012, 4) + rod((0, .2, 0), (-.1, .33, -.05), .012, 4)).at(x, .2, z) for x, z in ((-.5, -.25), (.05, 0), (.5, .3))).c("bark") + sum(rod((x, .2, z), (x, .38, z), .006, 3).c("leaf_dark") + cyl(.015, .07, 5).at(x, .36, z).c("wood_dark") for x, z in ((-.05, .35), (0, .4), (.15, -.35), (.2, -.4)))
    if n == "farm":
        return base("grass") + sum(box(.07, .07, .9 - abs(i - 2) * .1).at(-.6 + i * .14, .2, .08) for i in range(6)).c("wheat") + house().at(.4, .2, -.25) + (cyl(.07, .3, 8).c("lightgray") + dome(.07, 8, 2).at(0, .3, 0).c("red")).at(.62, .2, 0) + sum(ico(.03, 1).at(x, .22, z) for x, z in ((.3, .3), (.42, .4), (.2, .45), (.5, .25))).c("pumpkin")
    if n in ("village", "town"):
        L = ((-.4, .2, 20), (.35, .3, -30), (0, -.45, 0), (-.45, -.3, 60), (.5, -.2, 100)) if n == "village" else ((-.55, .1, 20), (.3, .45, -30), (0, -.6, 0), (-.45, -.4, 60), (.6, 0, 100), (-.2, .5, 10), (.45, -.4, 45), (-.3, .02, 80))
        return base("grass") + sum(house(("red", "blue", "wood", "orange")[i % 4]).ry(a).at(x, .2, z) for i, (x, z, a) in enumerate(L)) + (cyl(.06, .08, 8).at(0, .2, 0).c("stone") if n == "village" else (box(.16, .5, .16).c("stone") + cone(.14, .25, 4).ry(45).at(0, .5, 0).c("blue_dark") + cyl(.04, .01, 9).rx(90).at(0, .4, .08).c("cream")).at(.05, .2, -.05))
    if n == "castle":
        return base("grass") + box(.7, .3, .7).at(0, .2, 0).c("stone") + (cyl(.12, .5, 8).c("stone") + cone(.16, .24, 8).at(0, .5, 0).c("blue")).at(.36, .2, .36).mx().mz() + box(.36, .6, .36).at(0, .2, -.05).c("stone_light") + (box(.09, .07, .06).cen(3, .13)).at(0, .8, .1).c("stone_light") + extrude([(-.09, 0), (.09, 0), (.09, .14), (0, .2), (-.09, .14)], .02).at(0, .2, .355).c("wood_dark") + rod((0, .8, -.05), (0, 1.2, -.05), .01, 4).c("wood") + extrude([(0, 0), (.18, .05), (0, .1)], .01).at(0, 1.08, -.05).c("red")
    if n == "mine":
        return base("grass") + rock(.5, 3, .25, .8).at(-.05, .2, -.15).c("stone") + extrude([(-.14, 0), (.14, 0), (.14, .18), (0, .26), (-.14, .18)], .2).at(0, .2, .3).c("black") + ((box(.04, .26, .05).at(.16, .2, .4)).mx() + box(.4, .05, .06).at(0, .45, .4)).c("wood") + (box(.015, .015, .4).at(.05, .2, .58)).mx().c("steel") + sum(rock(.06, i).at(x, .2, z) for i, (x, z) in enumerate(((.5, .3), (.58, .2), (.5, .15), (-.5, .4)))).c("gold")
    if n == "lumber":
        return base("grass") + house("wood").at(-.3, .2, -.2) + sum(cyl(.05, .4, 8).at(0, -.2, 0).rx(90).at(.3 + x, .25 + y, .15).c("bark") for x, y in ((-.1, 0), (0, 0), (.1, 0), (-.05, .09), (.05, .09), (0, .18))) + sum(cyl(.05, .07, 7).at(x, .2, z).c("wood_light") for x, z in ((-.5, .4), (-.1, .55), (.55, -.3), (.2, -.55))) + pine_(1.3).at(-.65, .2, .05) + pine_(1.5).at(.35, .2, -.45)
    if n == "quarry":
        return base("stone") + sum(box(.9 - i * .25, .12, .5 - i * .12).at(0, .2 + i * .12, -.4) for i in range(3)).c("stone_dark") + sum(box(.12, .1, .12, .01).ry(i * 30).at(x, .2, z) for i, (x, z) in enumerate(((.4, .2), (.52, .1), (.2, .4), (-.4, .3)))).c("stone_light") + (rod((-.1, .2, .2), (-.1, .7, .2), .02, 5) + rod((-.1, .68, .2), (.3, .6, .2), .015, 5) + rod((.28, .6, .2), (.28, .35, .2), .005, 3)).c("wood")
    if n == "harbor":
        return sea() + slab([(P[i][0] * .98, P[i][1] * .98) for i in (3, 4, 5, 0)], .2).c("grass") + house("blue").at(-.35, .2, -.4) + house("red").at(.3, .2, -.45) + (box(.2, .03, .8).at(0, .2, .35) + (cyl(.02, .22, 5).at(.08, 0, .1).mx().rep(3, 0, 0, .28))).c("wood") + (extrude([(-.17, .05), (-.12, 0), (.12, 0), (.19, .06), (.14, .06), (-.14, .06)][::1], .12).c("wood_dark") + rod((0, .05, 0), (0, .42, 0), .01, 4).c("wood") + extrude([(.01, .1), (.16, .1), (.01, .4)], .008).c("white")).ry(80).at(.42, .13, .35)
    if n == "tower":
        return base("grass") + cyl(.2, .6, 9, .16).at(0, .2, 0).c("stone") + cyl(.22, .08, 9).at(0, .78, 0).c("stone_dark") + (box(.07, .07, .05).at(0, .86, .19)).rad(7).c("stone") + cone(.2, .28, 9).at(0, .95, 0).c("red") + (cyl(.015, .15, 4).at(.13, .83, 0)).rad(4).c("wood") + rock(.1, 1).at(.45, .2, .3).c("stone") + tree(.8).at(-.45, .2, -.2)
    if n == "ruins":
        return base("grass") + cyl(.55, .05, 12).at(0, .2, 0).c("marble") + sum((cyl(.06, h, 8) + (box(.16, .04, .16).at(0, h, 0) if h > .4 else Mesh())).at(math.sin(a) * .42, .24, math.cos(a) * .42) for a, h in zip(np.linspace(0, math.tau, 7)[:-1], (.5, .22, .5, .35, .1, .5))).c("marble") + cyl(.06, .3, 8).rx(90).at(.1, .3, -.05).c("marble") + sum(ico(.06, 1).at(x, .22, z) for x, z in ((.6, .2), (-.55, -.35))).c("leaf_dark")
    if n == "camp":
        t = lambda c: extrude([(-.17, 0), (.17, 0), (0, .24)], .34).c(c) + extrude([(-.05, 0), (.05, 0), (0, .14)], .35).c("charcoal")
        return base("grass") + t("red").ry(30).at(-.4, .2, .0) + t("cream").ry(-40).at(.4, .2, .1) + t("red").at(0, .2, -.5) + (rod((-.07, 0, 0), (.07, .04, 0), .015, 4)).rad(3).at(0, .2, .3).c("wood") + cone(.05, .14, 5).at(0, .22, .3).c("glow_orange") + rod((.0, .2, 0), (0, .7, 0), .012, 4).c("wood") + extrude([(0, 0), (.2, .06), (0, .12)], .01).at(0, .57, 0).c("red")
    if n == "crystal":
        return base("stone_dark", "charcoal") + sum((cyl(r, h, 6, r * 1.15) + cone(r * 1.15, r * 2, 6).at(0, h, 0)).rx(t).ry(a).at(x, .18, z) for r, h, t, a, x, z in ((.1, .5, 4, 0, 0, 0), (.08, .35, 22, 70, .18, .05), (.07, .3, 28, 190, -.05, -.2), (.06, .28, 30, 300, -.2, .1), (.05, .15, 10, 0, .5, -.2), (.05, .18, 15, 100, -.5, -.3), (.04, .12, 0, 0, .35, .45))).c("cyan")
    if n == "island":
        return sea() + slab([(math.cos(a) * .55 * (1 + .1 * math.sin(a * 3)), math.sin(a) * .48) for a in np.linspace(math.tau, 0, 13)[:-1]], .17).c("sand") + slab([(math.cos(a) * .36, math.sin(a) * .3) for a in np.linspace(math.tau, 0, 11)[:-1]], .21).c("grass") + (tube([(0, 0, 0), (.02, .2, 0), (.09, .42, 0)], [.03, .022, .02], 5).c("bark") + (tube([(0, 0, 0), (.1, .04, 0), (.22, -.05, 0)], [.02, .04, .005], 3).sc(1, .5, 1)).rad(6).at(.09, .42, 0).c("leaf")).at(0, .2, 0)
    c = n.split("_")[1]
    return pr(.98, .14).c("wood_dark") + pr(.98, .06).at(0, .14, 0).c(c) + pr(.8, .063).at(0, .14, 0).c(c + "_dark" if c in ("red", "blue") else c)


def _scatter(g, n, r, d):
    P = []
    for _ in range(4000):
        x, z = g.uniform(-r, r, 2)
        if math.hypot(x, z) < r and all(math.hypot(x - a, z - b) > d for a, b in P):
            P.append((float(x), float(z)))
            if len(P) == n:
                break
    return P


@model("rts base building strategy sci-fi military", v={n: dict(k=i) for i, n in enumerate(("command_center", "barracks_rts", "factory", "refinery", "power_plant", "radar", "airfield", "helipad", "supply_depot", "lab", "silo_missile", "ore_mine", "wall", "wall_corner", "gate", "sensor_tower", "repair_pad", "shield_generator", "oil_pump", "hangar", "nexus", "spawning_pool", "hive", "construction_site"))}, limit=7000)
def rts(k):
    pad = lambda w, d, c="concrete": box(w, .15, d, .04).c(c) + (box(w + .02, .06, .12).at(0, .06, d / 2 - .1)).mz().c("yellow")
    lt = "glow_cyan"
    if k == 0:
        o = Obj(pad(6, 6) + slab(ngon(8, 2.5, math.pi / 8)[::-1], 1.2).at(0, .15, 0).c("lightgray") + slab(ngon(8, 2.0, math.pi / 8)[::-1], .9).at(0, 1.35, 0).c("white") + slab(ngon(8, 2.05, math.pi / 8)[::-1], .25).at(0, 1.7, 0).c(lt) + slab(ngon(8, 1.3, math.pi / 8)[::-1], .8).at(0, 2.25, 0).c("lightgray") + (box(.5, 1.6, .7, .05).at(0, .15, 2.4)).rad(4, start=45).c("blue") + box(1.4, 1.0, .3).at(0, .15, 2.35).c("gunmetal") + (box(.1, .9, .02).at(.6, .15, 2.51)).mx().c("yellow") + cyl(.05, 1.6, 6).at(.8, 3.0, -.4).c("steel") + ico(.08, 0).at(.8, 4.65, -.4).c("glow_red"))
        return o.node("dish", (dome(.6, 12, 3, .2).rx(65).at(0, 3.75, .15) + cyl(.08, .6, 7).at(0, 3.05, 0) + rod((0, 3.75, .2), (0, 3.95, .7), .03, 4)).c("white"), (0, 3.05, 0)).anim("spin", {"dish": [(i, (0, 90 * i, 0)) for i in range(5)]})
    if k == 1:
        return pad(4, 5) + tube([(0, 0, -2.0), (0, 0, 2.0)], 1.6, 14).map(lambda x, y, z: (x, max(0, y), z)).at(0, .15, 0).c("olive") + sum(torus(1.6, .06, 14, 4, arc=180).rx(-90).rz(0).map(lambda x, y, z: (x, abs(y), z)).at(0, .15, z) for z in (-1.4, 0, 1.4)).c("moss") + box(1.1, 1.2, .2).at(0, .15, 1.95).c("gunmetal") + box(1.3, .15, .4).at(0, 1.35, 2.0).c("blue") + (box(.3, .3, .05).at(.9, .7, 2.0)).mx().c(lt) + extrude(star(5, .22, .1), .03).at(0, 1.5, 2.02).c("yellow")
    if k == 2:
        return pad(6, 5) + box(4.6, 1.8, 3.8, .05).at(-.4, .15, 0).c("gray") + sum(extrude([(-.6, 0), (.6, 0), (.6, .25), (-.6, .75)], 3.7).at(-2.0 + i * 1.2, 1.95, 0).c("lightgray") + (box(.02, .3, 3.2).rz(0).at(-2.0 + i * 1.2 - .58, 2.2, 0)).c(lt) for i in range(4)) + box(2.2, 1.4, .1).at(-.4, .15, 1.9).c("charcoal") + sum(box(2.1, .03, .12).at(-.4, .4 + i * .3, 1.92) for i in range(4)).c("yellow") + (cyl(.3, 2.8, 10, .22).at(2.4, .15, -1.2) + cyl(.3, 2.8, 10, .22).at(2.4, .15, -.2)).c("concrete") + (cyl(.26, .2, 10).at(2.4, 2.6, -1.2) + cyl(.26, .2, 10).at(2.4, 2.6, -.2)).c("red") + box(.8, .8, 1.2, .03).at(2.4, .15, 1.2).c("blue")
    if k == 3:
        return pad(5, 5) + (cyl(1.0, 1.4, 14).at(-1.2, .15, -1.1) + cyl(1.0, 1.4, 14).at(1.2, .15, -1.1)).c("white") + (cyl(1.02, .2, 14).at(-1.2, 1.0, -1.1) + cyl(1.02, .2, 14).at(1.2, 1.0, -1.1)).c("blue") + (cyl(.25, 3, 9).at(0, .15, .3) + cyl(.18, 2.4, 9).at(.6, .15, .5)).c("steel") + cone(.15, .5, 6).at(0, 3.15, .3).c("glow_orange") + tube([(-1.2, 1.55, -1.1), (-1.2, 1.9, -1.1), (0, 1.9, -.4), (0, 1.9, .3)], .08, 6).c("copper") + tube([(1.2, 1.55, -1.1), (1.2, 1.8, -.5), (.6, 1.8, .5)], .08, 6).c("copper") + box(2.4, .9, 1.4, .04).at(-.8, .15, 1.4).c("gray") + box(1.2, .3, 1.0).at(1.6, .15, 1.5).c("charcoal") + sum(ico(.17, 0).at(1.3 + (i % 3) * .3, .5, 1.25 + (i // 3) * .4) for i in range(6)).c("cyan")
    if k == 4:
        ct = lathe([(.85, 0), (.62, .9), (.55, 1.5), (.62, 2.1), (.55, 2.1), (.48, 1.5), (0, 1.4)], 14)
        return pad(5, 4) + ct.at(-1.3, .15, -.5).c("lightgray") + ct.at(.9, .15, -.8).c("lightgray") + (torus(.6, .05, 14, 4).at(-1.3, 2.15, -.5) + torus(.6, .05, 14, 4).at(.9, 2.15, -.8)).c("red") + dome(.7, 12, 4, .7).at(.6, .15, 1.0).c("white") + torus(.7, .06, 12, 4).at(.6, .25, 1.0).c("glow_green") + box(1.2, .7, .9, .04).at(-1.2, .15, 1.2).c("gunmetal") + (box(.8, .05, .02).at(-1.2, .35, 1.66).rep(3, 0, .15, 0)).c("glow_green") + sum(ico(r, 1).at(-1.3 + x, y, -.5) for r, x, y in ((.4, 0, 2.5), (.45, .2, 2.95), (.35, .0, 3.35))).c("white")
    if k == 5:
        return Obj(pad(3.5, 3.5) + box(2, 1, 2, .05).at(0, .15, 0).c("lightgray") + (box(.6, .3, .03).at(.4, .55, 1.0)).mx().c(lt) + cyl(.4, .8, 10, .3).at(0, 1.15, 0).c("gunmetal")).node("dish", (box(2.4, 1.0, .12, .03).rx(-12).at(0, 2.1, .3).c("white") + (box(.04, 1.02, .14).rep(7, .35, 0, 0).at(-1.05, 0, 0)).rx(-12).at(0, 2.1, .3).c("steel") + box(.3, .4, .5).at(0, 1.95, 0).c("blue") + rod((0, 2.1, .3), (0, 2.5, 1.0), .03, 5).c("steel") + ico(.07, 0).at(0, 2.5, 1.0).c("glow_red")), (0, 1.95, 0)).anim("spin", {"dish": [(i, (0, 90 * i, 0)) for i in range(5)]})
    if k == 6:
        return box(4, .12, 12).c("asphalt") + sum(box(.15, .01, .9).at(0, .12, -4.6 + i * 1.8) for i in range(6)).c("white") + sum(box(.2, .01, .8).at(-1.4 + i * .47, .12, 5.3) for i in range(7)).c("white") + (box(.1, .05, 12).at(1.95, .1, 0)).mx().c("yellow") + (ico(.06, 0).at(1.95, .18, -5.5).rep(12, 0, 0, 1)).mx().c("glow_cyan") + box(3, .12, 6).at(3.5, 0, -1).c("concrete") + box(1.2, 2.4, 1.2, .05).at(4.0, .12, -3).c("lightgray") + box(1.6, .8, 1.6, .1).at(4.0, 2.5, -3).c("glass_dark") + box(1.7, .1, 1.7).at(4.0, 3.3, -3).c("blue")
    if k == 7:
        return cyl(2.2, .2, 20, b=.05).c("concrete") + cyl(1.9, .21, 20).c("asphalt") + pipe(1.7, 1.55, .222, 20).c("yellow") + text("H", 1.6, .012).rx(-90).at(0, .215, .8).c("white") + (ico(.09, 0).at(0, .22, 2.05)).rad(8).c("glow_green") + box(.7, .8, .5, .03).at(2.3, 0, 0).c("olive")
    if k == 8:
        return pad(2.6, 2.6) + (box(1.0, .5, .9, .02).at(-.55, .15, -.5).c("olive") + box(1.0, .5, .9, .02).at(.55, .15, -.5).c("moss") + box(1.0, .5, .9, .02).at(0, .65, -.5).c("olive")) + (cyl(.22, .6, 10).at(.8, .15, .7) + cyl(.22, .6, 10).at(.3, .15, .8)).c("blue") + box(.8, .35, .5, .02).at(-.6, .15, .7).c("wood") + (box(.06, 1.8, .06).at(1.15, .15, 1.15)).mx().mz().c("steel") + box(2.6, .06, 2.6).at(0, 1.95, 0).c("moss")
    if k == 9:
        return pad(4, 4) + cyl(1.4, 1.1, 16).at(0, .15, 0).c("white") + torus(1.41, .07, 16, 4).at(0, .7, 0).c(lt) + dome(1.25, 16, 5, 1.1).at(0, 1.25, 0).c("glass_blue") + cyl(1.3, .06, 16).at(0, 1.25, 0).c("lightgray") + (cyl(.08, .8, 8).at(0, 1.3, 0).c("steel") + ico(.25, 1).at(0, 1.95, 0).c("glow_purple") + torus(.4, .03, 14, 4).rx(25).at(0, 1.95, 0).c("gold")) + (box(.6, .8, 1.0, .05).at(1.5, .15, 0)).rad(3).c("lightgray") + box(.5, .75, .05).at(0, .15, 1.42).c("gunmetal")
    if k == 10:
        return Obj(pad(3, 3) + pipe(1.1, .8, .5, 18).at(0, .15, 0).c("concrete") + cyl(.8, .16, 18).c("black") + (box(.25, .02, .12).at(.95, .65, 0)).rad(8).c("yellow") + box(.6, .8, .5, .03).at(-1.1, .15, 1.1).c("gunmetal")).node("missile", lathe([(.0, 0), (.32, 0), (.35, .2), (.35, 1.7), (.2, 2.2), (0, 2.5)], 12).at(0, .2, 0).c("white").cif("red", lambda x, y, z: y > 1.95) + (extrude([(.3, 0), (.62, -.05), (.62, .3), (.33, .6)], .04)).rad(4).at(0, .25, 0).c("red"), (0, .2, 0)).anim("launch", {"missile": [(0, (0, 0, 0), (0, 0, 0)), (.6, (0, 0, 0), (0, .3, 0)), (2.0, (0, 0, 0), (0, 14, 0))]})
    if k == 11:
        return pad(3.5, 3.5) + rock(1.0, 2, .25, .7).at(-.6, .15, -.6).c("stone_dark") + sum((cyl(.14, h, 6, .17) + cone(.17, .3, 6).at(0, h, 0)).rx(t).ry(a).at(-.6, .5, -.6) for h, t, a in ((.8, 5, 0), (.6, 30, 80), (.5, 35, 200), (.55, 30, 310))).c("cyan") + (box(.25, 2.2, .25).at(.7, .15, -.2).c("yellow") + box(2.0, .22, .3).rz(8).at(-.1, 2.15, -.2).c("yellow") + cyl(.12, .9, 8).at(-.7, 1.15, -.2).c("steel") + cone(.18, .4, 8).rx(180).at(-.7, 1.2, -.2).c("iron")) + box(1.4, .6, .8, .03).at(.7, .15, 1.0).c("gray") + sum(ico(.13, 0).at(.3 + i * .27, .8, 1.0) for i in range(4)).c("cyan")
    if k in (12, 13, 14):
        sg = lambda L: extrude([(-.35, 0), (.35, 0), (.22, .3), (.22, 1.3), (-.22, 1.3), (-.22, .3)], L).c("lightgray") + box(.5, .15, L).at(0, 1.3, 0).c("gunmetal") + (box(.02, .08, L * .8).at(.23, 1.0, 0)).mx().c(lt)
        post = box(.8, 1.7, .8, .06).c("gray") + box(.86, .12, .86).at(0, 1.45, 0).c("blue")
        if k == 12:
            return sg(2.4).ry(90) + (post.sc(.9).at(1.2, 0, 0)).mx()
        if k == 13:
            return post + sg(1.4).at(0, 0, 1.0) + sg(1.4).ry(90).at(1.0, 0, 0)
        return Obj((post.sc(1.1).at(1.6, 0, 0)).mx() + box(4.2, .3, .7, .05).at(0, 1.85, 0).c("gunmetal") + (ico(.1, 0).at(1.6, 2.2, 0)).mx().c("glow_red")).node("gate_l", (box(1.2, 1.7, .25, .02).at(.6, .05, 0).c("steel") + sum(box(.25, .3, .01).at(.3 + i * .5, .3, .13) for i in range(2)).c("yellow")), (.6, 0, 0)).node("gate_r", (box(1.2, 1.7, .25, .02).at(-.6, .05, 0).c("steel") + sum(box(.25, .3, .01).at(-.3 - i * .5, .3, .13) for i in range(2)).c("yellow")), (-.6, 0, 0)).anim("open", {"gate_l": [(0, (0, 0, 0)), (1, (0, 0, 0), (1.1, 0, 0))], "gate_r": [(0, (0, 0, 0)), (1, (0, 0, 0), (-1.1, 0, 0))]})
    if k == 15:
        return cyl(.8, .2, 8).c("concrete") + (rod((.55, .2, 0), (.15, 3.6, 0), .06, 5)).rad(4).c("steel") + sum((rod((.55 - y * .118, .2 + y, 0), (0, .2 + y + .8, .55 - (y + .8) * .118), .025, 3)).rad(4) for y in (0, .85, 1.7, 2.5)).c("steel") + cyl(.4, .1, 10).at(0, 3.6, 0).c("gunmetal") + ico(.32, 1).at(0, 4.0, 0).c("glow_red") + torus(.5, .05, 14, 4).rx(15).at(0, 4.0, 0).c("white")
    if k == 16:
        return cyl(1.8, .15, 8).c("gunmetal") + cyl(1.4, .17, 16).c("gray") + pipe(1.35, 1.25, .18, 16).c("glow_green") + (box(.9, .185, .25) + box(.25, .185, .9)).c("glow_green") + sum((box(.35, .7, .35, .04).at(0, .15, 0).c("yellow") + rod((0, .8, 0), (0, 1.6, .2), .08, 6).c("steel") + rod((0, 1.6, .2), (0, 1.3, .8), .06, 6).c("steel") + cone(.07, .2, 6).rx(150).at(0, 1.3, .8).c("glow_cyan")).at(0, 0, -1.5).ry(a) for a in (0, 120, 240))
    if k == 17:
        return Obj(cyl(1.0, .3, 8, .85).c("gunmetal") + (tube([(.8, .2, 0), (.95, .9, 0), (.55, 1.5, 0)], [.14, .1, .05], 6)).rad(3).c("white") + ico(2.2, 2).at(0, 0, 0).map(lambda x, y, z: (x, max(.02, y), z)).c("glass_blue").smooth(60)).node("core", ico(.35, 1).at(0, 1.2, 0).c("glow_cyan") + torus(.5, .04, 16, 4).rx(20).at(0, 1.2, 0).c("gold"), (0, 1.2, 0)).anim("spin", {"core": [(i * .7, (0, 90 * i, 0)) for i in range(5)]})
    if k == 18:
        return Obj(pad(4, 2) + (extrude([(-.5, 0), (.5, 0), (.08, 1.8), (-.08, 1.8)], .12).at(.1, .15, .22)).mz().c("red") + box(.7, .7, .7, .04).at(-1.4, .15, 0).c("gunmetal") + cyl(.35, .14, 12).rx(90).at(-1.4, .7, .35).c("steel") + cyl(.12, .5, 8).at(1.5, .15, 0).c("steel") + tube([(1.5, .4, 0), (1.9, .4, 0), (1.9, .2, .8)], .06, 6).c("copper")).node("beam", box(3.0, .22, .2, .03).at(.05, 1.88, 0).c("yellow") + extrude([(0, -.55), (.25, -.45), (.32, 0), (.25, .4), (0, .4)], .24).at(1.45, 1.95, 0).c("yellow") + box(.35, .4, .4).at(-1.35, 1.65, 0).c("charcoal"), (.1, 1.95, 0)).node("rod", cyl(.025, 1.4, 5).at(1.62, .55, 0).c("silver"), (1.62, .6, 0)).anim("pump", {"beam": [(0, (0, 0, 12)), (1, (0, 0, -12)), (2, (0, 0, 12))], "rod": [(0, (0, 0, 0), (0, .3, 0)), (1, (0, 0, 0), (0, -.3, 0)), (2, (0, 0, 0), (0, .3, 0))]})
    if k == 19:
        A = [(math.cos(a) * 3, math.sin(a) * 2.4) for a in np.linspace(0, math.pi, 13)]
        return box(6.6, .12, 6).c("concrete") + extrude(A + [(x * .95, y * .94) for x, y in A[::-1]], 5.6).at(0, .12, 0).c("lightgray") + sum(extrude([(x * 1.03, y * 1.03) for x, y in A] + [(x, y) for x, y in A[::-1]], .15).at(0, .12, z) for z in (-2.7, -1.35, 0, 1.35, 2.7)).c("blue") + extrude([(x * .95, y * .94) for x, y in A], .1).at(0, .12, -2.7).c("gray") + (box(1.2, 1.9, .08).at(2.0, .12, 2.75)).mx().c("steel") + (box(.1, .02, 5.6).at(1.0, .12, 0)).mx().c("yellow") + (box(.12, .04, 4.5).at(1.2, 2.18, 0)).mx().c("glow_white")
    if k == 20:
        return Obj(cyl(2.0, .2, 6).c("sandstone") + cyl(1.7, .4, 6, 1.5).at(0, .2, 0).c("gold") + (tube([(1.4, .4, 0), (1.7, 1.4, 0), (1.2, 2.6, 0), (.6, 3.0, 0)], [.22, .2, .14, .04], 6)).rad(3).c("gold") + (ico(.14, 0).at(1.62, 1.5, 0)).rad(3).c("glow_blue") + cyl(.9, .12, 6).at(0, .6, 0).c("glow_blue")).node("crystal", (cone(.6, 1.5, 6) + cone(.6, .9, 6).rx(180)).at(0, 1.9, 0).c("glow_cyan"), (0, 1.9, 0)).anim("spin", {"crystal": [(i, (0, 90 * i, 0), (0, .12 * (i % 2), 0)) for i in range(5)]})
    if k == 21:
        return slab([(math.cos(a) * 1.9 * q, math.sin(a) * 1.9 * q) for a, q in zip(np.linspace(math.tau, 0, 15)[:-1], (1, 1.15, .9, 1.1, .95, 1.2, .9, 1.05, 1.15, .9, 1.1, .95, 1.1, .9))], .06).c("purple") + torus(1.2, .3, 14, 6).jit(.05, 2).at(0, .15, 0).c("maroon") + cyl(1.15, .22, 14).c("glow_green") + (tube([(1.25, .2, 0), (1.5, .8, 0), (1.1, 1.3, 0)], [.16, .1, .02], 6)).rad(7).c("bone") + sum(ico(r, 1).at(x, .25, z) for r, x, z in ((.18, .3, .2), (.12, -.4, .3), (.15, -.1, -.5))).c("glow_green")
    if k == 22:
        return slab([(math.cos(a) * 2.2 * q, math.sin(a) * 2.2 * q) for a, q in zip(np.linspace(math.tau, 0, 15)[:-1], (1, 1.15, .9, 1.1, .95, 1.2, .9, 1.05, 1.15, .9, 1.1, .95, 1.1, .9))], .06).c("purple") + ico(1.5, 2).sc(1, 1.2, 1).jit(.08, 5).map(lambda x, y, z: (x, max(0, y), z)).c("maroon") + (tube([(1.2, .2, 0), (1.7, 1.2, 0), (1.3, 2.4, 0), (.7, 2.9, 0)], [.28, .2, .12, .02], 6)).rad(5).c("violet") + (ico(.25, 1).sc(1, 1.2, .5).at(0, .8, 1.35)).rad(5, start=36).c("glow_orange") + cyl(.5, .1, 9).at(0, 1.72, 0).c("glow_purple") + (cone(.09, .4, 5).at(0, 0, 0)).rx(35).at(0, 1.6, .6).rad(8).c("bone")
    return pad(4, 4) + ((rod((1.6, .15, 1.6), (1.6, 2.6, 1.6), .05, 5)).mx().mz() + (rod((-1.6, 1.4, 1.6), (1.6, 1.4, 1.6), .035, 4) + rod((-1.6, 2.6, 1.6), (1.6, 2.6, 1.6), .035, 4) + rod((-1.6, .2, 1.6), (1.6, 1.4, 1.6), .025, 4)).rad(4)).c("steel") + box(2.4, .9, 2.4).at(0, .15, 0).c("concrete") + (box(.2, 1.6, .2).at(1.0, .15, 1.0)).mx().mz().c("rust") + box(1.6, .06, .5).at(0, 1.42, 1.5).c("wood") + (box(.14, 4.2, .14).at(-1.8, .15, -1.8) + box(3.4, .14, .14).at(-.4, 4.2, -1.8)).c("yellow") + rod((1.0, 4.2, -1.8), (1.0, 2.9, -1.8), .015, 3).c("black") + box(.6, .2, .4).at(1.0, 2.7, -1.8).c("rust") + (box(.3, .2, .2).cen(3, .32)).at(.9, .15, 1.75).c("brick")


@model("strategy map marker resource ui world", v={n: dict(k=i) for i, n in enumerate(("select_ring", "select_ring_red", "select_square", "rally_flag", "waypoint", "waypoint_ping", "move_arrow", "attack_marker", "range_circle", "capture_point", "health_bar", "health_bar_low", "build_plot", "build_ghost", "fog_cloud", "res_wood", "res_stone", "res_gold", "res_food", "res_crystal", "res_oil", "res_iron", "res_energy", "res_people", "upgrade_arrow", "level_badge", "alert_mark", "question_mark", "path_dots", "shield_marker"))}, limit=3500)
def marker(k):
    if k in (0, 1):
        c = "glow_green" if k == 0 else "glow_red"
        return pipe(.75, .66, .03, 28).c(c) + (extrude([(-.1, 0), (.1, 0), (0, .16)], .03).rx(90).at(0, .015, -.97)).rad(4).c(c)
    if k == 2:
        return ((box(.45, .04, .08).at(.77, 0, .96) + box(.08, .04, .45).at(.96, 0, .77)).mx()).mz().c("glow_cyan")
    if k == 3:
        return Obj(cyl(.3, .05, 14).c("glow_blue") + cyl(.03, 1.6, 6).c("white")).node("flag", extrude([(0, 0), (.7, .1), (.55, .25), (.7, .45), (0, .5)], .03).at(.02, 1.05, 0).c("blue"), (0, 1.05, 0)).anim("wave", {"flag": [(0, (0, 15, 0)), (.5, (0, -20, 0)), (1, (0, 15, 0))]})
    if k in (4, 5):
        pin = lathe([(0, 0), (.1, .28), (.24, .52), (.27, .72), (.2, .9), (0, .98)], 14).c("red").smooth(50) + (cyl(.11, .06, 12).rx(90).at(0, .7, .24)).c("white")
        o = Obj(Mesh() if k == 4 else (pipe(.5, .45, .02, 24) + pipe(.32, .28, .02, 20)).c("glow_red"))
        return o.node("pin", pin.at(0, .05, 0), (0, .05, 0)).anim("bounce", {"pin": [(0, (0, 0, 0), (0, 0, 0)), (.4, (0, 0, 0), (0, .3, 0)), (.8, (0, 0, 0), (0, 0, 0))]})
    if k == 6:
        return extrude([(-.12, -.5), (.12, -.5), (.12, 0), (.32, 0), (0, .45), (-.32, 0), (-.12, 0)], .06, .01).rx(90).at(0, .05, 0).c("glow_green")
    if k == 7:
        return (pipe(.6, .52, .03, 24) + (box(.06, .03, .3).at(0, 0, .6)).rad(4)).c("glow_red") + (box(.09, .1, 1.0, .01).ry(45) + box(.09, .1, 1.0, .01).ry(-45)).at(0, .03, 0).sc(.6, 1, .6).c("red")
    if k == 8:
        return (box(.06, .02, .3).at(2.95, 0, 0)).rad(40).c("glow_white") + cyl(.12, .02, 12).c("glow_white")
    if k == 9:
        return Obj(cyl(1.6, .12, 24, 1.5).c("stone") + pipe(1.45, 1.3, .14, 24).c("glow_blue") + cyl(.5, .2, 12).c("stone_dark") + cyl(.05, 3, 8).c("steel") + ico(.1, 1).at(0, 3.05, 0).c("gold")).node("flag", box(1.0, .65, .03).cen(1).at(.52, 2.25, 0).c("blue") + extrude(star(5, .2, .09), .05).at(.52, 2.57, 0).c("white"), (0, 2.25, 0)).anim("wave", {"flag": [(0, (0, 15, 0)), (.6, (0, -20, 0)), (1.2, (0, 15, 0))]})
    if k in (10, 11):
        f, c = ((1, "glow_green") if k == 10 else (.3, "glow_red"))
        return box(1.24, .2, .04, .01).c("black") + box(1.16 * f, .13, .05).at(-.58 + .58 * f, .035, .005).c(c)
    if k == 12:
        return box(3, .06, 3).c("dirt") + ((cyl(.05, .4, 6).at(1.4, 0, 1.4)).mx().mz()).c("wood") + (rod((-1.4, .32, 1.4), (1.4, .32, 1.4), .015, 4)).rad(4).c("yellow") + box(.5, .3, .05).at(0, .4, 1.45).c("wood_light") + box(.08, .5, .05).at(0, 0, 1.42).c("wood")
    if k == 13:
        return box(2, 1.4, 2, .02).c("glass_blue") + hip(2.2, .9, 2.2).at(0, 1.4, 0).c("glass_blue") + ((box(.04, 1.4, .04).at(1, 0, 1)).mx().mz() + (box(2, .04, .04).at(0, 1.38, 1)).rad(4) + (box(2, .04, .04).at(0, 0, 1)).rad(4)).c("glow_cyan")
    if k == 14:
        g = rng(3)
        return sum(ico(float(r), 1).sc(1, .7, 1).at(math.sin(a) * q, float(r) * .5, math.cos(a) * q) for r, a, q in zip(g.uniform(.4, .75, 12), np.linspace(0, 11, 12), np.linspace(0, 1.3, 12))).c("lightgray")
    if k == 15:
        return sum((cyl(.12, .9, 10).at(0, -.45, 0).rz(90).at(0, y, z).c("bark")).cif("wood_light", lambda x, y, z: abs(x) > .449) + (cyl(.1, .905, 10).at(0, -.4525, 0).rz(90).at(0, y, z)).c("wood_light") for y, z in ((.12, -.24), (.12, 0), (.12, .24), (.33, -.12), (.33, .12), (.54, 0)))
    if k == 16:
        return sum(box(.36, .24, .28, .03).ry(a).at(x, y, z).c(c) for x, y, z, a, c in ((-.2, 0, 0, 5, "stone"), (.2, 0, .03, -8, "stone_dark"), (0, 0, .3, 12, "stone_light"), (0, .24, .08, 25, "stone")))
    if k == 17:
        br = loft([[(x * w, y, z * w2) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w, w2 in ((0, .2, .1), (.12, .16, .07))])
        br = br if br.volume() > 0 else Mesh(br.v, br.f[:, ::-1], br.col, br.sm)
        return sum(br.ry(a).at(x, y, z) for a, x, y, z in ((0, 0, 0, -.22), (0, 0, 0, 0), (0, 0, 0, .22), (90, -.11, .12, 0), (90, .11, .12, 0), (0, 0, .24, 0))).c("gold")
    if k == 18:
        return lathe([(.2, 0), (.28, .1), (.26, .32), (.16, .4), (.2, .45), (.15, .44), (0, .4)], 11).c("wheat") + torus(.165, .02, 11, 4).at(0, .39, 0).c("wood") + (tube([(.33, .07, .1), (.42, .1, .2)], .07, 8).c("crust") + ico(.09, 1).at(-.32, .09, .12).c("red") + ico(.09, 1).at(-.22, .09, .28).c("red") + ico(.08, 1).at(.12, .08, .32).c("orange"))
    if k == 19:
        return sum((cyl(.09, h, 6, .11) + cone(.11, .18, 6).at(0, h, 0)).rx(t).ry(a) for h, t, a in ((.5, 4, 0), (.35, 28, 50), (.32, 32, 150), (.38, 26, 250), (.25, 42, 320))).c("cyan") + rock(.25, 1).sc(1.2, .5, 1.2).c("stone_dark")
    if k == 20:
        return cyl(.27, .75, 14).c("black") + sum(torus(.272, .018, 14, 4).at(0, y, 0) for y in (.03, .26, .5, .73)).c("gray") + (lathe([(0, 0), (.1, .03), (.12, .12), (0, .32)], 9).sc(1, 1, .3).at(0, .22, .27)).c("yellow")
    if k == 21:
        return sum(rock(.18, i, .2, .9).at(x, y, z) for i, (x, y, z) in enumerate(((-.2, 0, 0), (.2, 0, .05), (0, 0, .28), (0, .2, .1)))).c("iron") + sum(ico(.05, 0).at(x, y, z) for x, y, z in ((-.2, .25, .1), (.2, .24, .15), (.05, .15, .42), (.05, .42, .2), (.28, .12, .18))).c("rust")
    if k == 22:
        return cyl(.2, .1, 10).c("gunmetal") + cyl(.2, .1, 10).at(0, .6, 0).c("gunmetal") + cyl(.16, .5, 10).at(0, .1, 0).c("glass_blue") + extrude([(.02, .5), (.12, .5), (.05, .34), (.13, .34), (-.05, .1), (0, .27), (-.08, .27)], .06).at(0, .03, 0).c("glow_yellow")
    if k == 23:
        q = lambda c: lathe([(.17, 0), (.17, .15), (.1, .36), (0, .38)], 10).c(c) + ico(.12, 1).at(0, .47, 0).c("skin2")
        return q("blue") + q("red").sc(.85).at(-.28, 0, -.12) + q("green").sc(.85).at(.28, 0, -.12)
    if k == 24:
        return (extrude([(-.14, 0), (.14, 0), (.14, .35), (.32, .35), (0, .75), (-.32, .35), (-.14, .35)], .14, .02).c("glow_green") + box(.28, .08, .14).at(0, -.12, 0).c("glow_green")).at(0, .12, 0)
    if k == 25:
        return extrude([(0, 0), (.3, .18), (.3, .62), (-.3, .62), (-.3, .18)], .08, .02).c("blue") + extrude([(0, .06), (.24, .21), (.24, .56), (-.24, .56), (-.24, .21)], .1).c("gold") + extrude(star(5, .16, .07), .13).at(0, .37, 0).c("white")
    if k in (26, 27):
        if k == 26:
            return Obj(None).node("mark", (extrude([(-.06, .28), (.06, .28), (.1, .9), (-.1, .9)], .14, .02) + ico(.09, 1).at(0, .12, 0)).c("glow_yellow"), (0, .1, 0)).anim("bounce", {"mark": [(0, (0, 0, 0), (0, 0, 0)), (.3, (0, 0, 0), (0, .2, 0)), (.6, (0, 0, 0), (0, 0, 0))]})
        return Obj(None).node("mark", (tube(curve([(-.2, .7, 0), (-.12, .86, 0), (.08, .88, 0), (.19, .72, 0), (.08, .55, 0), (0, .45, 0), (0, .3, 0)], 1), .065, 7) + ico(.085, 1).at(0, .12, 0)).c("glow_yellow"), (0, .1, 0)).anim("bounce", {"mark": [(0, (0, 0, 0), (0, 0, 0)), (.3, (0, 0, 0), (0, .2, 0)), (.6, (0, 0, 0), (0, 0, 0))]})
    if k == 28:
        return (cyl(.09, .03, 10).cen(7, 0, 0, .4)).c("glow_white") + (extrude([(-.2, 0), (.2, 0), (0, .3)], .04).rx(90).at(0, .02, 1.45)).c("glow_white")
    return extrude([(0, 0), (.28, .22), (.32, .62), (0, .74), (-.32, .62), (-.28, .22)], .1, .02).c("silver") + extrude([(0, .07), (.22, .25), (.25, .57), (0, .67), (-.25, .57), (-.22, .25)], .12).c("blue") + (box(.07, .4, .14).at(0, .18, 0) + box(.3, .07, .14).at(0, .38, 0)).c("silver")
