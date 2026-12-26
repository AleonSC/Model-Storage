"""Medieval and fantasy buildings, castle parts, market stalls, fences, bridges, carts and camp gear."""
from kit import *


def window(w=.6, h=.8, frame="wood_dark", pane="glow_yellow"):
    return box(w + .14, h + .14, .08).at(0, -.07, 0).c(frame) + box(w, h, .1).c(pane) + (box(.05, h, .13) + box(w, .05, .13).at(0, h / 2, 0)).c(frame)


def door(w=.9, h=1.8, c="wood", frame="wood_dark"):
    return box(w + .2, h + .1, .1).c(frame) + box(w, h, .16).c(c) + sum(box(w, .06, .18).at(0, y, 0) for y in (h * .2, h * .75)).c("gunmetal") + ico(.05, 0).at(w * .35, h * .48, .1).c("brass")


def timber(w, h, d, wall="plaster", base=.35, t=.14):
    """Half-timbered storey."""
    m = box(w, h, d).c(wall)
    if base:
        m += box(w + .1, base, d + .1).c("cobble")
    post = box(t, h, t)
    fr = post.at(w / 2, 0, d / 2).mx().mz() + (box(w + .12, t, t).at(0, h - t, d / 2) + box(w + .12, t, t).at(0, base, d / 2)).mz() + (box(t, t, d + .12).at(w / 2, h - t, 0) + box(t, t, d + .12).at(w / 2, base, 0)).mx()
    for s in (-1, 1):
        fr += beam((s * (w / 2 - .08), base + .1, d / 2 + .02), (s * (w / 2 - w * .2), h - .1, d / 2 + .02), .1, .07).mz()
        fr += beam((w / 2 + .02, base + .1, s * (d / 2 - .08)), (w / 2 + .02, h - .1, s * (d / 2 - d * .2)), .1, .07).mx()
    return m + fr.c("wood_dark")


def chimney(h, c="cobble"):
    return box(.55, h, .55).c(c) + box(.68, .14, .68).at(0, h, 0).c("stone_dark") + box(.3, .1, .3).at(0, h + .12, 0).c("charcoal")


def troof(w, h, d, c, over=.35, th=.16):
    """Tiled gable roof with ridge beam and gable fill."""
    rows = Mesh()
    k = 5
    for i in range(k):
        a = (w / 2 + over) * (1 - i / k)
        y = h - (h / (w / 2)) * a
        rows += extrude([(a, y), (a, y + th * 1.25), (a - (w / 2 + over) / k * 1.15, y + h / (w / 2) * (w / 2 + over) / k * 1.15 + th * .6), (a - (w / 2 + over) / k * 1.15, y + h / (w / 2) * (w / 2 + over) / k * 1.15 - .02)], d + 2 * over)
    return rows.mx().c(c) + box(.2, .16, d + 2 * over + .1, .03).at(0, h + th * .4, 0).c("wood_dark")


@model("building house medieval home", v={"small": dict(w=4, d=4.5, k=0, r="brick"), "blue": dict(w=4.4, d=5, k=0, r="slate"), "thatch": dict(w=4.2, d=5, k=0, r="straw"), "tall": dict(w=4.4, d=5, k=1, r="red_dark"), "shop": dict(w=5, d=5, k=1, r="teal", shop=1)}, limit=3000)
def cottage(w, d, k, r, shop=0):
    h = 2.6
    m = timber(w, h, d)
    y = h
    if k:
        m += timber(w + .5, 2.3, d + .5, base=0).at(0, h, 0) + (window().at(-w * .25, h + .8, d / 2 + .27) + window().at(w * .25, h + .8, d / 2 + .27))
        w, d, y = w + .5, d + .5, h + 2.3
    m += gable(w, w * .55, d).at(0, y, 0).c("plaster") + troof(w, w * .55, d, r).at(0, y, 0)
    m += box(.12, w * .5, .12).at(0, y, d / 2 + .02).c("wood_dark") + chimney(w * .5 + 1.2).at(w * .27, y - .4, -d * .22)
    z = (d - .5 if k else d) / 2
    m += door().at(-w * .2, 0, z + .02) + window(.7).at(w * .22, 1.1, z + .02) + window(.7).ry(90).at((w - (.5 if k else 0)) / 2 + .02, 1.1, 0) + window(.7).ry(-90).at(-(w - (.5 if k else 0)) / 2 - .02, 1.1, 0) + box(1.3, .12, .6).at(-w * .2, 0, z + .3).c("stone")
    if shop:
        m += (extrude([(0, 0), (.9, -.35), (.9, -.29), (0, .06)], 1.8).ry(-90).at(w * .2, 2.4, z)).c("red") + box(1.7, .1, .5).at(w * .2, .95, z + .25).c("wood") + (box(.06, .06, .9).at(-w * .2, 2.35, z + .45).c("wood_dark") + box(.05, .5, .6).at(-w * .2, 1.8, z + .55).c("wood_light"))
    return m


@model("building medieval tavern inn", limit=4000)
def tavern():
    m = timber(8, 2.8, 6) + timber(8.5, 2.5, 6.5, base=0).at(0, 2.8, 0) + gable(6.5, 3.2, 8.5).ry(90).at(0, 5.3, 0).c("plaster") + troof(6.5, 3.2, 8.5, "red_dark").ry(90).at(0, 5.3, 0)
    m += door(1.5, 2.1).at(0, 0, 3.02) + (window(.9).at(2.3, 1.1, 3.02) + window(.8).at(2.6, 3.7, 3.27) + window(.8).at(0.9, 3.7, 3.27)).mx() + chimney(3.8).at(-3, 5, -1.2) + chimney(3.2).at(3, 5, 1)
    sign = beam((1.3, 2.75, 3), (1.3, 2.75, 4.1), .08).c("wood_dark") + box(.06, .7, .8, .01).at(1.3, 1.95, 3.65).c("wood_light") + (cyl(.16, .3, 8).at(1.3, 2.1, 3.62)).c("amber") + cyl(.17, .08, 8).at(1.3, 2.4, 3.62).c("white")
    return m + sign + box(2, .15, .8).at(0, 0, 3.4).c("stone") + barrel(0).at(-1.5, 0, 3.6) + barrel(0).at(-2.3, 0, 3.6)


@model("building medieval smithing", limit=4000)
def blacksmith():
    m = box(7, .15, 5).c("cobble") + timber(3.4, 2.7, 4.6).at(-1.7, .15, 0) + box(.2, 2.6, .2).at(3.2, .15, 2.1).mz().c("wood_dark") + box(.2, .2, 4.6).at(3.2, 2.7, 0).c("wood_dark")
    m += box(3.4, .2, .2).at(1.6, 2.7, 2.1).mz().c("wood_dark") + gable(5, 1.9, 6.8).ry(90).at(0, 2.88, 0).c("wood") + troof(5, 1.9, 6.8, "slate").ry(90).at(0, 2.88, 0)
    m += box(1.3, 1, 1.1, .04).at(2.2, .15, -1.5).c("cobble") + box(1, .1, .8).at(2.2, 1.1, -1.5).c("glow_orange") + box(.9, 4.6, .8, .04, .8).at(2.2, 1.5, -1.8).c("cobble")
    m += (box(.34, .08, .24) + box(.16, .16, .13).at(0, .08, 0) + box(.6, .14, .2).at(0, .22, 0)).at(1.3, .7, .6).c("gunmetal") + cyl(.3, .55, 9).at(1.3, .15, .6).c("bark")
    return m + door().at(-1.7, .15, 2.34) + window(.6).ry(-90).at(-3.42, 1.3, 0) + barrel(1).at(2.6, .15, 1.4)


@model("building castle tower defense", v={"stone": dict(r="slate"), "red": dict(r="red_dark"), "flat": dict(r=None), "wizard": dict(r="purple", h=9, wz=1)}, limit=3000)
def tower(r, h=7, wz=0):
    m = lathe([(2, 0), (1.75, .8), (1.65, h - .9), (2, h - .4), (2, h)], 12).c("stone_light" if wz else "stone") + lathe([(2.1, 0), (2.1, .35), (1.9, .5)], 12).c("stone_dark")
    m += box(.5, .55, .28).at(0, h, 1.86).rad(12, start=0).c("stone_light" if wz else "stone") if not wz else pipe(2.02, 1.8, .12, 12).at(0, h, 0).c("gold")
    if r:
        m += lathe([(2.35, h + (.5 if not wz else .1)), (1.5, h + 1.6), (.7, h + 3), (0, h + 4.6)], 12).c(r) + cyl(1.7, .6, 12).at(0, h, 0).c("plaster")
        m += cyl(.04, 1, 5).at(0, h + 4.4, 0).c("gold") + extrude([(0, 0), (.8, .2), (0, .4)], .03).at(0, h + 4.95, 0).c("red" if not wz else "gold")
    for i in range(3):
        m += (box(.22, .9, .3).c("charcoal") + box(.4, .1, .36).at(0, .9, 0).c("stone_dark")).at(0, 2.2 + i * 1.6, 1.62).ry(i * 90 + 45) if not wz else (cyl(.32, .3, 8).rx(90).c("glow_cyan")).at(0, 2.6 + i * 2, 1.45).ry(i * 80 + 20)
    return m + extrude(archway(1.3, 2.1, .95, 1.8, 6), .35).at(0, 0, 1.82).c("stone_dark") + extrude(arc2(.47, 0, 180, 6, 0, 1.33) + [(-.47, 0), (.47, 0)], .3).at(0, 0, 1.78).c("wood")


def crenel(w, d, y):
    n = int(w // 1)
    return (box(.55, .55, .3).cen(n, w / n).at(0, y, d / 2 - .15).mz() + box(w, .1, d).at(0, y - .1, 0))


@model("castle wall defense modular", v={"straight": dict(k=0), "gate": dict(k=1), "corner": dict(k=2), "broken": dict(k=3)}, limit=3000)
def castle_wall(k):
    if k == 0:
        return box(4, 3.8, 1.3).c("stone") + box(4, .5, 1.5).c("stone_dark") + crenel(4, 1.5, 3.9).c("stone_light") + stones(4, 3.6, .66)
    if k == 1:
        o = Obj(extrude(archway(6, 4.6, 2.8, 3.4, 8), 1.8).c("stone") + crenel(6, 2, 4.7).c("stone_light") + (box(1.3, 5.6, 2.3, .05).c("stone") + crenel(1.3, 2.5, 5.7).c("stone_light") + box(1.4, .5, 2.4).c("stone_dark")).at(2.55, 0, 0).mx())
        g = sum(box(.09, 3.3, .09).at(x, 0, 0) + cone(.07, .15, 4).rx(180).at(x, 0, 0) for x in np.linspace(-1.2, 1.2, 7)) + box(2.7, .09, .09).rep(4, 0, .85, 0).at(0, .35, 0)
        return o.node("portcullis", g.at(0, .16, .5).c("gunmetal"), (0, .16, .5)).anim("open", {"portcullis": [(0, (0, 0, 0), (0, 0, 0)), (2, (0, 0, 0), (0, 3, 0))]})
    if k == 2:
        return box(2, 4.4, 2, .05).c("stone") + box(2.2, .5, 2.2).c("stone_dark") + crenel(2.2, 2.2, 4.5).c("stone_light") + box(.3, .55, .5).at(.95, 4.5, 0).mx().c("stone_light")
    return extrude([(-2, 0), (2, 0), (2, 1.2), (1.4, 1.5), (1.1, 1.3), (.6, 2.3), (0, 2.6), (-.4, 3.4), (-1.1, 3.2), (-1.5, 3.9), (-2, 3.9)], 1.3).c("stone") + sum(rock(.35 - i * .03, i, sub=0).at(.5 + i * .33, 0, 1.0 - (i % 3) * .3) for i in range(6)).c("stone_light") + box(4, .4, 1.5).c("stone_dark")


def stones(w, h, z):
    g = rng(4)
    return sum(box(.42, .2, .06, .02).at(g.uniform(-w / 2 + .3, w / 2 - .3), g.uniform(.6, h - .4), z) for _ in range(9)).mz().c("stone_light")


@model("building castle keep large", limit=6000)
def castle_keep():
    m = box(8, 7, 8, .08).c("stone") + box(8.4, .7, 8.4).c("stone_dark") + crenel(8.4, 8.4, 7.1).c("stone_light") + crenel(8.4, 8.4, 7.1).ry(90).c("stone_light")
    t = lathe([(1.4, 0), (1.25, .8), (1.2, 8.4), (1.5, 8.8), (1.5, 9.3)], 10).c("stone") + lathe([(1.75, 9.2), (0, 12.4)], 10).c("blue_dark") + cyl(.03, .8, 4).at(0, 12.2, 0).c("gold") + extrude([(0, 0), (.7, .18), (0, .36)], .03).at(0, 12.6, 0).c("gold")
    m += t.at(4, 0, 4).mx().mz() + box(4.4, 3.6, 4.4).at(0, 7, 0).c("stone") + crenel(4.8, 4.8, 10.7).c("stone_light") + crenel(4.8, 4.8, 10.7).ry(90).c("stone_light")
    m += extrude(archway(2.8, 3.6, 1.8, 2.8, 8), .5).at(0, 0, 4.1).c("stone_dark") + extrude(arc2(.88, 0, 180, 8, 0, 1.9) + [(-.88, 0), (.88, 0)], .3).at(0, 0, 4.05).c("wood")
    w = extrude(arc2(.25, 0, 180, 6, 0, .9) + [(-.25, 0), (.25, 0)], .1).c("glow_yellow")
    return m + sum(w.at(x, 4.6, 4.02).ry(a) for a in (0, 90, 180, 270) for x in (-2, 0, 2)) + w.at(-.9, 8.6, 2.22).mx() + extrude([(-.5, 0), (.5, 0), (.5, -1.9), (0, -2.4), (-.5, -1.9)], .05).at(0, 6.6, 4.1).c("blue_dark") + extrude(star(4, .3, .12), .1).at(0, 5.6, 4.12).c("gold")


@model("building farm medieval mill", limit=3000)
def windmill():
    o = Obj(lathe([(2.2, 0), (1.5, 5.5), (1.5, 5.7)], 10).c("plaster") + lathe([(2.35, 0), (2.15, .9)], 10).c("cobble") + lathe([(1.75, 5.6), (1.2, 6.8), (0, 7.5)], 10).c("red_dark") + door().at(0, 0, 2.12) + window(.5, .6).at(0, 2.8, 1.88) + window(.5, .6).ry(90).at(1.72, 3.6, 0) + cyl(.14, .9, 8).rx(90).at(0, 5.9, 1.2).c("wood_dark"))
    s = beam((0, 0, 0), (0, 4.2, 0), .13).c("wood_dark") + box(.95, 3.1, .04).at(.5, 1.0, 0).c("cream") + sum(box(1, .05, .08).at(.5, 1 + i * .62, 0) for i in range(6)).c("wood") + box(.05, 3.1, .08).at(.98, 1, 0).c("wood")
    bl = sum(s.rz(a) for a in (0, 90, 180, 270)) + cyl(.25, .3, 8).rx(90).at(0, 0, -.1).c("wood_dark")
    return o.node("blades", bl.at(0, 5.9, 2.15), (0, 5.9, 2.15)).anim("spin", {"blades": [(i, (0, 0, -90 * i)) for i in range(5)]})


@model("building medieval mill water", limit=3000)
def watermill():
    o = Obj(timber(4.4, 2.8, 5) + gable(4.4, 2.3, 5).at(0, 2.8, 0).c("plaster") + troof(4.4, 2.3, 5, "brick").at(0, 2.8, 0) + door().at(0, 0, 2.52) + chimney(2.6).at(-1.2, 2.9, -1) + window().ry(-90).at(-2.22, 1.2, 0))
    w = (pipe(1.7, 1.5, .1, 14) + pipe(1.7, 1.5, .1, 14).at(0, .7, 0)).c("wood_dark") + box(.1, .8, .5).at(0, 0, 1.6).rad(14).c("wood") + box(.12, .1, 3.2).rad(4, 135).at(0, .02, 0).c("wood_dark") + cyl(.13, 1.4, 8).at(0, -.5, 0).c("gunmetal")
    return o.node("wheel", w.rz(-90).at(2.5, 1.5, 0), (2.5, 1.5, 0)).anim("spin", {"wheel": [(i * 1.5, (90 * i, 0, 0)) for i in range(5)]})


@model("building church medieval", limit=4000)
def church():
    m = box(5, 4, 9).c("stone_light") + box(5.2, .5, 9.2).c("stone_dark") + gable(5, 3, 9).at(0, 4, 0).c("stone_light") + troof(5, 3, 9, "slate").at(0, 4, 0)
    m += box(2.8, 8, 2.8).at(0, 0, 5.4).c("stone_light") + box(3, .5, 3).at(0, 0, 5.4).c("stone_dark") + box(3.1, .3, 3.1).at(0, 8, 5.4).c("stone") + cyl(2.2, 4.4, 4, .02).at(0, 8.3, 5.4).c("slate") + (box(.1, 1.1, .1) + box(.6, .1, .1).at(0, .65, 0)).at(0, 12.5, 5.4).c("gold")
    ar = extrude(arc2(.3, 0, 180, 6, 0, 1.2) + [(-.3, 0), (.3, 0)], .12)
    m += (ar.c("glow_blue") + ar.sc(1.35, 1.12, .6).at(0, -.08, 0).c("stone_dark")).ry(90).at(2.52, 1.4, 0).cen(3, 0, 0, 2.6).mx()
    m += extrude(archway(1.9, 2.8, 1.2, 2.2, 6), .3).at(0, 0, 6.85).c("stone_dark") + extrude(arc2(.6, 0, 180, 6, 0, 1.6) + [(-.6, 0), (.6, 0)], .2).at(0, 0, 6.8).c("wood") + cyl(.6, .12, 12).rx(90).at(0, 4.6, 6.78).c("glow_purple") + pipe(.72, .58, .2, 12).rx(90).at(0, 4.6, 6.76).c("stone_dark")
    return m + (ar.sc(1.3, 1, 1).c("charcoal")).at(0, 6.3, 6.8)


@model("market shop medieval", v={"fruit": dict(c="red", k=0), "fish": dict(c="blue", k=1), "cloth": dict(c="purple", k=2), "weapons": dict(c="green", k=3), "empty": dict(c="orange", k=4)}, limit=3500)
def market_stall(c, k):
    m = (box(.09, 2.2, .09).at(1.15, 0, .7) + box(.09, 2.6, .09).at(1.15, 0, -.7)).mx().c("wood") + box(2.5, .08, 1.0).at(0, .85, .25).c("wood_light") + box(2.4, .75, .06).at(0, .1, .7).c("wood")
    for i in range(8):
        m += extrude([(-.95, 2.6), (.95, 2.12), (1.0, 1.95), (1.0, 2.16), (-.95, 2.68)], .33).ry(-90).at(-1.155 + i * .33, 0, 0).c("white" if i % 2 else c)
    g = rng(k)
    cr = (box(.6, .16, .04).at(0, 0, .2).mz() + box(.04, .16, .4).at(.28, 0, 0).mx() + box(.56, .03, .38)).rx(12).c("wood")
    if k == 0:
        for x, col in ((-.8, "red"), (-.1, "orange"), (.6, "green")):
            m += cr.at(x, .95, .3) + sum(ico(.065, 1).at(g.uniform(-.2, .2), .12 + g.uniform(0, .05), g.uniform(-.13, .13)) for _ in range(13)).rx(12).at(x, .95, .3).c(col)
    elif k == 1:
        f = sect([(.2, .035, .045, .01), (.13, .015, .075, .045), (.02, 0, .1, .06), (-.1, .025, .075, .035), (-.2, .0, .1, .012)], .3)
        m += box(2.2, .05, .75).at(0, .93, .25).c("ice") + sum(f.ry(180 + g.uniform(-15, 15)).at(-.95 + i % 7 * .3, .98, .1 + i // 7 * .35).c(("blue", "salmon", "steel", "teal")[i % 4]) for i in range(14))
    elif k == 2:
        m += sum(cyl(.08, .7, 8).rx(90).at(-.9 + i * .2, 1.0 + (i % 2) * .12, -.1).c(("red", "blue", "gold", "teal", "pink", "purple", "green", "cream", "orange")[i]) for i in range(9)) + sum(box(.45, .9, .03).at(-.7 + i * .7, 1.4, -.68).c(x) for i, x in enumerate(("maroon", "navy", "amber")))
    elif k == 3:
        from packs.fantasy_weapons import dagger, shield_round, sword
        m += sum(w.rx(90).ry(90 + i * 6).at(-.7 + i * .45, .95, .3) for i, w in enumerate((sword("steel", "leather"), dagger("gold", "maroon"), dagger("iron", "leather"), dagger("cobalt", "navy")))) + shield_round("iron", "red_dark").at(-.6, 1.6, -.65) + shield_round("bronze", "blue_dark").at(.5, 1.6, -.65)
    return m


@model("container storage", v={"wood": dict(k=0), "open": dict(k=1), "tnt": dict(k=2), "side": dict(k=3)})
def barrel(k):
    m = lathe([(.27, 0), (.34, .22), (.36, .45), (.34, .68), (.27, .9)], 11).c("red" if k == 2 else "wood") + sum(lathe([(r, y), (r + .012, y), (r + .012, y + .06), (r, y + .06)], 11, loop=True) for r, y in ((.29, .07), (.352, .3), (.352, .56), (.295, .77))).c("gunmetal")
    m += cyl(.24, .02, 11).at(0, .895, 0).c("water" if k == 1 else "wood_light")
    if k == 2:
        m += tube([(0, .9, 0), (.02, 1.02, 0), (.09, 1.08, .03)], .012, 5).c("cream") + box(.34, .2, .02).at(0, .36, .345).c("cream") + box(.2, .06, .02).at(0, .43, .352).c("black")
    if k == 3:
        m = m.at(0, -.45, 0).rx(90).at(0, .36, 0) + (box(.75, .1, .1).at(0, 0, .25).mz() + wedge(.12, .16, .2).ry(90).at(.35, .0, .25).mx().mz()).c("wood_dark")
    return m


@model("container storage", v={"wood": dict(k=0), "small": dict(k=0, s=.6), "open": dict(k=1), "metal": dict(k=2), "apples": dict(k=1, f="red"), "fish": dict(k=1, f="steel")})
def crate(k, s=1, f=None):
    if k == 2:
        return box(.9, .8, .9, .04).c("gunmetal") + box(.94, .08, .94, .02).at(0, .1, 0).c("yellow") + box(.94, .08, .94, .02).at(0, .62, 0).c("yellow")
    e = .8
    fr = box(e, .1, .06, .01).at(0, 0, e / 2) + box(e, .1, .06, .01).at(0, e - .1, e / 2) + box(.1, e, .06, .01).at(e / 2 - .05, 0, e / 2).mx()
    if k == 0:
        fr += beam((-.32, .1, .41), (.32, .7, .41), .1, .04)
        m = box(e - .02, e - .02, e - .02).at(0, .01, 0).c("wood_light") + sum(fr.ry(a) for a in (0, 90, 180, 270)).c("wood") + (box(e, .06, .1).at(0, e - .04, .35).mz() + box(.1, .06, e).at(.35, e - .04, 0).mx()).c("wood")
        return m.sc(s)
    slat = sum(box(.8, .1, .03).at(0, y, .27) for y in (.03, .17, .31))
    m = slat.mz().c("wood_light") + sum(box(.03, .1, .54).at(.385, y, 0) for y in (.03, .17, .31)).mx().c("wood_light") + box(.06, .42, .06).at(.36, 0, .24).mx().mz().c("wood") + box(.76, .03, .52).c("wood")
    if f:
        g = rng(2)
        it = ico(.075, 1) if f == "red" else sect([(.2, .035, .045, .01), (.05, 0, .1, .06), (-.1, .025, .075, .035), (-.2, .0, .1, .012)], .3)
        m += box(.7, .25, .46).at(0, .03, 0).c("wood_dark") + sum(it.ry(g.uniform(0, 360)).at(g.uniform(-.27, .27), .33 + g.uniform(-.02, .06), g.uniform(-.16, .16)) for _ in range(20)).c(f)
    return m


@model("vehicle wagon medieval cart farm", v={"empty": dict(), "hay": dict(l=1), "covered": dict(l=2)}, limit=3000)
def cart(l=0):
    b = (box(1.3, .08, 2.2).at(0, .7, 0) + sum(box(.06, .14, 2.2).at(.64, y, 0) for y in (.8, .97)).mx() + sum(box(1.3, .14, .06).at(0, y, -1.08) for y in (.8, .97)) + box(.08, .5, .08).at(.62, .7, 1.05).mx().mz()).c("wood") + (beam((.45, .72, 1), (.4, .6, 2.6), .08).mx() + cyl(.05, 1.6, 6).at(0, -.8, 0).rz(90).at(0, .55, -.1)).c("wood_dark")
    if l == 1:
        b += ico(1, 1).sc(.62, .5, 1.05).jit(.05, 1).at(0, 1.0, 0).c("straw")
    if l == 2:
        a = [(x, y) for x, y in arc2(.68, 0, 180, 8, 0, .95, .85)]
        b += extrude(a + [(x * .95, .95 + (y - .95) * .95) for x, y in a[::-1]], 2.2).c("cream") + sum(extrude([(x * 1.02, .95 + (y - .95) * 1.02) for x, y in a] + a[::-1], .05).at(0, 0, z) for z in (-1, 0, 1)).c("wood_dark")
    w = (pipe(.55, .46, .08, 12) + cyl(.09, .14, 8).at(0, -.03, 0) + box(.05, .06, .95).rad(4, 135).at(0, .01, 0)).rz(90)
    o = Obj(b)
    for s, n in ((-1, "r"), (1, "l")):
        o.node(f"wheel_{n}", w.at(s * .8 + .04, .55, -.1).c("wood_dark"), (s * .8, .55, -.1))
    return o


@model("fence wall modular farm", v={"wood": dict(k=0), "picket": dict(k=1), "stone": dict(k=2), "iron": dict(k=3), "log": dict(k=4), "wire": dict(k=5), "gate": dict(k=6), "bamboo": dict(k=7)})
def fence(k):
    if k == 0:
        return (box(.12, 1.1, .12, .02).at(.94, 0, 0).mx() + sum(box(2, .12, .05, .01).at(0, y, .07) for y in (.35, .75))).c("wood")
    if k == 1:
        return (extrude([(-.06, 0), (.06, 0), (.06, .85), (0, .95), (-.06, .85)], .03).cen(10, .2) + sum(box(2, .08, .03).at(0, y, -.03) for y in (.25, .65))).c("white")
    if k == 2:
        g = rng(1)
        return sum(box(.38, .28, .42, .05).jit(.015, i * 7 + j).at(-.8 + i * .4 + (.0 if j % 2 else .0), j * .27, 0).c(("stone", "stone_light", "cobble")[int(g.integers(3))]) for i in range(5) for j in range(3))
    if k == 3:
        return ((box(.03, 1.3, .03) + cone(.035, .12, 4).at(0, 1.3, 0)).cen(9, .22) + sum(box(2, .04, .04).at(0, y, 0) for y in (.2, 1.1))).c("black") + box(.12, 1.45, .12, .02).at(.97, 0, 0).mx().c("black")
    if k == 4:
        return sum((cyl(.13, 1.9 + i * 13 % 4 * .08, 7) + cone(.13, .25, 7).at(0, 1.9 + i * 13 % 4 * .08, 0)).at(-.86 + i * .245, 0, 0) for i in range(8)).c("bark") + box(2, .1, .08).at(0, 1.2, -.14).c("wood_dark")
    if k == 5:
        return (box(.1, 1.3, .1).at(.95, 0, 0).mx()).c("wood_dark") + sum(tube([(-.95, y, 0), (0, y - .04, 0), (.95, y, 0)], .008, 3) + sum((box(.09, .008, .008).rz(45) + box(.09, .008, .008).rz(-45)).at(-.75 + i * .3, y - .01, 0) for i in range(6)) for y in (.45, .8, 1.15)).c("gray")
    if k == 6:
        g = (sum(box(1.7, .11, .05).at(0, y, 0) for y in (.25, .55, .85)) + box(.1, .8, .06).at(.8, .2, 0).mx() + beam((-.75, .3, .04), (.75, .9, .04), .09, .04)).c("wood_light")
        return Obj(box(.16, 1.25, .16, .02).at(.98, 0, 0).mx().c("wood")).node("gate", g, (-.88, 0, 0)).anim("open", {"gate": [(0, (0, 0, 0)), (.8, (0, 90, 0))]})
    return (cyl(.045, 1.5, 6).cen(20, .1) + cyl(.03, 2, 6).at(0, -1, 0).rz(90).rep(2, 0, .8, 0).at(0, .35, .06)).c("leaf_light")


@model("bridge path modular", v={"wood": dict(k=0), "stone": dict(k=1), "rope": dict(k=2)}, limit=3000)
def bridge(k):
    if k == 0:
        return (box(1.8, .08, .34, .01).cen(16, 0, 0, .375).at(0, .5, 0)).c("wood") + (box(.18, .2, 6).at(.7, .3, 0).mx() + sum(box(.14, 1.7, .14).at(.92, -.1, z) for z in (-2.7, 0, 2.7)).mx() + box(.1, .1, 6).at(.92, 1.4, 0).mx()).c("wood_dark")
    if k == 1:
        top = [(x, 1.5 * math.cos(x / 4.2 * math.pi / 2) ** .9 if abs(x) < 4.2 else 0) for x in np.linspace(4, -4, 13)]
        arch = [(-4, 0), (-2, 0)] + arc2(2, 180, 0, 8, 0, 0, 1.15) + [(4, 0)]
        side = [(x, y + .55) for x, y in top]
        m = extrude(arch + top, 2.6).c("stone") + extrude(side + [(x, y - .05) for x, y in top[::-1]], .3).at(0, 0, 1.3).mz().c("stone_light")
        return m.ry(90)
    y = lambda z: .9 + (z / 3) ** 2 * .6
    m = sum(box(1.2, .05, .28).at(0, y(z), z) for z in np.linspace(-2.85, 2.85, 17)).c("wood")
    r = [(.62, y(z) + .85, z) for z in np.linspace(-3, 3, 9)]
    return m + (tube(r, .025, 5) + sum(rod(p, (p[0], p[1] - .85, p[2]), .012, 4) for p in r)).mx().c("straw") + box(.16, 2.5, .16).at(.66, 0, 3).mx().mz().c("wood_dark")


@model("sign medieval road", v={"single": dict(n=1), "multi": dict(n=3), "board": dict(n=0), "hanging": dict(n=-1)})
def signpost(n):
    if n == 0:
        return (box(.12, 1.9, .12).at(.75, 0, 0).mx() + box(1.6, 1.0, .06).at(0, .75, 0)).c("wood") + roof(.5, .2, 1.7, .05, .06).ry(90).at(0, 1.85, 0).c("wood_dark") + sum(box(w, h, .01).rz(r).at(x, y, .04).c("cream") for x, y, w, h, r in ((-.45, .95, .35, .45, 4), (.05, 1.0, .3, .4, -5), (.5, .9, .32, .5, 2)))
    if n < 0:
        return cyl(.06, 2.5, 7).c("wood_dark") + (box(.9, .07, .07).at(.4, 2.3, 0) + beam((0, 1.9, 0), (.4, 2.3, 0), .05)).c("wood_dark") + box(.6, .45, .05, .01).at(.5, 1.7, 0).c("wood_light") + (rod((.3, 2.3, 0), (.3, 2.14, 0), .01, 4) + rod((.7, 2.3, 0), (.7, 2.14, 0), .01, 4)).c("gunmetal")
    m = cyl(.07, 2.2, 7).c("wood_dark")
    for i in range(n):
        s = extrude([(-.12, 0), (.6, 0), (.75, .11), (.6, .22), (-.12, .22)], .05).c("wood_light")
        m += s.ry((0, 160, 70)[i]).at(0, 1.75 - i * .32, .0 if i else .08)
    return m


@model("light lamp medieval", v={"post": dict(k=0), "hand": dict(k=1), "wall": dict(k=2), "torch": dict(k=3), "candle": dict(k=4), "candelabra": dict(k=5)})
def lantern(k):
    L = box(.2, .03, .2).c("gunmetal") + box(.14, .22, .14).at(0, .03, 0).c("glow_yellow") + box(.02, .22, .02).at(.08, .03, .08).mx().mz().c("gunmetal") + cyl(.16, .1, 4, .03).at(0, .25, 0).c("gunmetal") + torus(.035, .008, 8, 4).rx(90).at(0, .38, 0).c("gunmetal")
    fl = lathe([(0, 0), (.035, .04), (.02, .1), (0, .16)], 6).c("glow_orange")
    if k == 0:
        return cyl(.06, 2.4, 7).c("wood_dark") + (box(.6, .06, .06).at(.25, 2.25, 0) + beam((0, 1.95, 0), (.3, 2.25, 0), .05)).c("wood_dark") + L.at(.48, 1.83, 0)
    if k == 1:
        return L
    if k == 2:
        return box(.12, .3, .04).at(0, 0, .02).c("wood_dark") + beam((0, .22, .04), (0, .22, .3), .03).c("gunmetal") + L.at(0, -.2, .28)
    if k == 3:
        return cyl(.022, .5, 6, .03).c("wood") + cyl(.045, .1, 7).at(0, .45, 0).c("leather_dark") + fl.sc(2).at(0, .53, 0) + lathe([(0, 0), (.03, .05), (0, .13)], 5).at(0, .55, .01).sc(1.05).c("glow_yellow")
    if k == 4:
        return cyl(.07, .015, 9).c("brass") + cyl(.03, .13, 8).at(0, .01, 0).jit(.002, 1).c("cream") + fl.sc(.5).at(0, .14, 0) + torus(.03, .006, 8, 4).rx(90).at(.085, .025, 0).c("brass")
    arm = tube([(0, .3, 0), (.13, .27, 0), (.18, .36, 0)], .012, 5).c("brass") + (cyl(.03, .015, 8).c("brass") + cyl(.016, .1, 7).c("cream") + fl.sc(.45).at(0, .1, 0)).at(.18, .36, 0)
    return lathe([(.1, 0), (.09, .02), (.02, .05), (.02, .4), (.03, .42)], 8).c("brass") + arm.rad(4) + (cyl(.016, .1, 7).c("cream") + fl.sc(.45).at(0, .1, 0)).at(0, .42, 0)


@model("camp shelter survival", v={"small": dict(k=0), "army": dict(k=1), "royal": dict(k=2), "teepee": dict(k=3), "yurt": dict(k=4)}, limit=2500)
def tent(k):
    if k == 0:
        return extrude([(-1.1, 0), (0, 1.5), (1.1, 0), (1.0, 0), (0, 1.38), (-1.0, 0)], 2.4).c("orange") + extrude([(-1.0, 0), (1.0, 0), (0, 1.38)], .02).at(0, 0, -1.1).c("amber") + (cyl(.025, 1.6, 5).at(0, 0, 1.2).mz() + rod((0, 1.5, 1.2), (0, 0, 2.1), .008, 3).mz()).c("wood") + box(1.7, .02, 2.2).c("olive")
    if k == 1:
        return box(3, 1.5, 4).c("olive") + gable(3.2, 1.1, 4.2).at(0, 1.5, 0).c("moss") + extrude([(-.5, 0), (.5, 0), (.2, 2.1), (-.2, 2.1)], .06).at(0, 0, 2.02).c("charcoal") + rod((1.6, 1.5, 0), (2.4, 0, 0), .012, 3).cen(3, 0, 0, 1.8).mx().c("cream")
    if k == 2:
        m = Mesh()
        for i in range(12):
            a = ico(.01, 0)
            seg = loft([[(-.52, 0, 1.94), (.52, 0, 1.94), (.5, 0, 1.8), (-.5, 0, 1.8)], [(-.52, 2, 1.94), (.52, 2, 1.94), (.5, 2, 1.8), (-.5, 2, 1.8)]]) if i else Mesh()
            rf = loft([[(-.6, 2.0, 2.2), (.6, 2.0, 2.2), (.6, 1.8, 2.2), (-.6, 1.8, 2.2)], [(-.02, 3.8, .05), (.02, 3.8, .05), (.02, 3.6, .05), (-.02, 3.6, .05)]])
            m += (seg + rf).ry(i * 30).c("red" if i % 2 else "cream")
        return m + cyl(.05, 4.4, 6).c("wood") + ico(.12, 1).at(0, 4.4, 0).c("gold") + extrude([(0, 0), (.8, .2), (0, .4)], .03).at(0, 4.5, 0).c("gold")
    if k == 3:
        return cyl(1.4, 2.8, 9, .15).c("cream").cif("wood", lambda x, y, z: y < .1) + sum(rod((math.sin(a) * .28, 2.3, math.cos(a) * .28), (-math.sin(a) * .35, 3.4, -math.cos(a) * .35), .025, 5) for a in np.linspace(0, 5, 6)).c("wood") + extrude([(-.4, 0), (.4, 0), (0, 1.5)], .05).rx(-24).at(0, 0, 1.34).c("leather_dark") + lathe([(1.12, .62), (1.02, .84)], 9).sc(1.02, 1, 1.02).c("red")
    return cyl(2.1, 1.5, 14).c("cream") + cyl(2.3, 1.0, 14, .4).at(0, 1.5, 0).c("straw") + cyl(.4, .15, 10).at(0, 2.5, 0).c("wood_dark") + pipe(2.14, 2.08, .15, 14).at(0, 1.1, 0).c("red") + door(.9, 1.4).at(0, 0, 2.06)


@model("well water fountain", v={"well": dict(k=0), "fountain": dict(k=1), "trough": dict(k=2), "pump": dict(k=3)}, limit=2500)
def water_source(k):
    if k == 0:
        o = Obj(pipe(.85, .62, .8, 10).c("cobble") + cyl(.64, .3, 10).c("water") + pipe(.92, .6, .1, 10).at(0, .8, 0).c("stone_light") + box(.12, 1.7, .12).at(.75, .8, 0).mx().c("wood_dark") + roof(1.5, .6, 1.3, .08, .2).ry(90).at(0, 2.3, 0).c("brick"))
        return o.node("crank", (cyl(.08, 1.4, 8).at(0, -.7, 0).rz(90) + torus(.09, .025, 8, 4).rz(90).cen(6, .05) + box(.05, .3, .05).at(.8, 0, 0) + box(.25, .05, .05).at(.9, .28, 0)).at(0, 2, 0).c("wood"), (0, 2, 0)).node("bucket", (pipe(.14, .11, .24, 9) + cyl(.13, .03, 9)).at(0, 1.2, 0).c("wood_light") + rod((0, 1.4, 0), (0, 2, 0), .012, 4).c("straw"), (0, 1.2, 0))
    if k == 1:
        return lathe([(1.9, 0), (1.9, .55), (1.6, .55), (1.6, .3), (0, .3)], 14).c("marble") + cyl(1.6, .4, 14).c("water") + lathe([(.35, .3), (.2, .6), (.18, 1.2), (.8, 1.5), (.85, 1.62), (.7, 1.6), (0, 1.5)], 12).c("marble") + cyl(.72, .05, 12).at(0, 1.55, 0).c("water") + lathe([(.12, 1.5), (.1, 2), (.35, 2.15), (.3, 2.22), (0, 2.2), ], 10).c("marble") + tube([(0, 2.2, 0), (.15, 2.6, 0), (.45, 2.3, 0), (.6, 1.6, 0)], [.03, .04, .035, .02], 5).rad(6).c("water")
    if k == 2:
        return (box(1.8, .5, .06).at(0, .15, .3).mz() + box(.06, .5, .6).at(.87, .15, 0).mx() + box(1.8, .06, .6).at(0, .15, 0) + box(.1, .2, .66).at(.6, 0, 0).mx()).c("wood") + box(1.7, .35, .56).at(0, .18, 0).c("water")
    return cyl(.3, .1, 10).c("stone") + cyl(.09, .9, 8).at(0, .1, 0).c("red_dark") + dome(.12, 8, 3).at(0, 1, 0).c("red_dark") + tube([(0, .8, 0), (0, .85, .25), (0, .72, .32)], .04, 6).c("red_dark") + beam((0, 1.08, .1), (0, 1.3, -.5), .04).c("gunmetal")


@model("siege war medieval", v={"catapult": dict(k=0), "ballista": dict(k=1), "ram": dict(k=2)}, limit=4000)
def siege(k):
    wh = (cyl(.42, .12, 12) + cyl(.12, .2, 8).at(0, -.04, 0)).at(0, -.06, 0).rz(90).c("wood_dark") + pipe(.44, .4, .14, 12).at(0, -.07, 0).rz(90).c("gunmetal")
    b = (box(.18, .2, 3).at(.6, .45, 0).mx() + box(1.4, .16, .16).at(0, .45, 0).cen(3, 0, 0, 1.2)).c("wood") + cyl(.05, 1.8, 6).at(0, -.9, 0).rz(90).at(0, .42, 0).cen(2, 0, 0, 2).c("gunmetal")
    o = Obj(b)
    for n, x, z in (("fl", .85, 1), ("fr", -.85, 1), ("bl", .85, -1), ("br", -.85, -1)):
        o.node(f"wheel_{n}", wh.at(x, .42, z), (x, .42, z))
    if k == 0:
        o.body += (beam((.6, .6, -.6), (.6, 1.8, .3), .14).mx() + beam((.6, .6, 1), (.6, 1.8, .3), .14).mx() + box(1.4, .18, .18).at(0, 1.75, .3)).c("wood_dark")
        o.node("arm", (beam((0, .65, .3), (0, 1.15, -1.7), .14).c("wood_light") + lathe([(0, 0), (.3, .1), (.34, .22), (.28, .22), (0, .08)], 9).at(0, 1.18, -1.75).c("wood_dark") + rock(.2, 1).at(0, 1.3, -1.75).c("stone")), (0, .65, .3)).anim("fire", {"arm": [(0, (0, 0, 0)), (.15, (75, 0, 0)), (.5, (70, 0, 0)), (2.5, (0, 0, 0))]})
    elif k == 1:
        p = [(x, 0, .9 - x * x * .5) for x in np.linspace(-1.2, 1.2, 9)]
        bw = tube(p, [.03, .04, .05, .06, .07, .06, .05, .04, .03], 6).c("wood_light") + tube([p[0], (0, 0, -.4), p[-1]], .012, 4).c("cream") + box(.22, .16, 2.4).at(0, -.18, .1).c("wood") + (cyl(.025, 1.7, 6).rx(90).at(0, .04, -.4).c("wood_dark") + cone(.06, .25, 5).rx(90).at(0, .04, 1.3).c("steel"))
        o.body += cyl(.16, .7, 8).at(0, .6, 0).c("wood_dark")
        o.node("turret", bw.at(0, 1.5, 0), (0, 1.3, 0))
    else:
        o.body += (box(.14, 1.8, .14).at(.6, .6, 1.2).mx().mz() + box(.14, .14, 2.8).at(.6, 2.3, 0).mx()).c("wood_dark") + roof(1.4, .8, 3, .1, .25).at(0, 2.4, 0).c("leather")
        o.node("ram", (cyl(.2, 3.4, 9).rx(90).at(0, 1.2, -1.5).c("bark") + lathe([(.24, 0), (.24, .25), (.08, .5)], 8).rx(90).at(0, 1.2, 1.8).c("iron")) + (rod((0, 1.3, 1), (0, 2.4, 1), .02, 4) + rod((0, 1.3, -1), (0, 2.4, -1), .02, 4)).c("straw"), (0, 1.2, 0)).anim("swing", {"ram": [(0, (0, 0, 0), (0, 0, 0)), (.6, (0, 0, 0), (0, .1, -.6)), (.9, (0, 0, 0), (0, 0, .7)), (1.5, (0, 0, 0), (0, 0, 0))]})
    return o


@model("training village combat", v={"dummy": dict(k=0), "target": dict(k=1)})
def training(k):
    if k == 0:
        return box(.7, .08, .12).c("wood_dark") + box(.12, .08, .7).c("wood_dark") + cyl(.05, 1.6, 6).c("wood") + cyl(.05, 1.2, 6).at(0, -.6, 0).rz(90).at(0, 1.25, 0).c("wood") + lathe([(.15, .75), (.23, .95), (.22, 1.3), (.1, 1.4)], 8).c("straw") + ico(.16, 1).at(0, 1.6, 0).c("straw") + (torus(.225, .015, 9, 4).at(0, .95, 0) + torus(.21, .015, 9, 4).at(0, 1.2, 0)).c("wood_dark")
    m = Mesh()
    for i, (r, c) in enumerate(((.5, "white"), (.4, "black"), (.3, "blue"), (.2, "red"), (.09, "yellow"))):
        m += cyl(r, .1 + i * .012, 14).rx(90).at(0, 0, -.05).c(c)
    return m.rx(-8).at(0, 1.1, 0) + (beam((.45, 0, .15), (.1, 1.6, -.1), .06).mx() + beam((0, 0, -.7), (0, 1.5, -.1), .06)).c("wood")


@model("flag banner castle", v={c: dict(c=c) for c in ("red", "blue", "green", "purple", "black")})
def banner(c):
    return cyl(.035, 2.8, 6).c("wood_dark") + cyl(.02, .9, 6).at(0, -.45, 0).rz(90).at(0, 2.6, .05).c("wood_dark") + extrude([(-.38, 0), (.38, 0), (.38, -1.5), (0, -1.2), (-.38, -1.5)], .03).at(0, 2.58, .06).c(c) + extrude(star(4, .2, .08), .05).at(0, 1.9, .06).c("gold") + cone(.06, .16, 5).at(0, 2.8, 0).c("gold")
