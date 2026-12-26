"""Modern city: skyscrapers, shops, houses, 8 m road tiles, street furniture, signs and construction gear."""
from font import text
from kit import *


def grid_windows(w, h, d, nx, ny, y0=1.2, c="glass_dark", ww=.6, wh=.62, lit=.2, seed=0):
    """Windows on all four sides of a w x h x d block."""
    g, m = rng(seed), Mesh()
    sy = (h - y0) / ny
    for face, (fw, fd, a, n) in enumerate(((w, d, 0, nx), (d, w, 90, max(1, round(nx * d / w))), (w, d, 180, nx), (d, w, 270, max(1, round(nx * d / w))))):
        sx = fw / n
        for i in range(n):
            for j in range(ny):
                col = "glow_yellow" if g.uniform() < lit else c
                x, y, z, a2, b2 = -fw / 2 + sx * (i + .5), y0 + sy * j + sy * (1 - wh) / 2, fd / 2 + .03, sx * ww / 2, sy * wh
                q = Mesh([(x - a2, y, z), (x + a2, y, z), (x + a2, y + b2, z), (x - a2, y + b2, z)], [(0, 1, 2), (0, 2, 3)])
                m += q.ry(a).c(col)
    return m


@model("building skyscraper office city modern", v={"glass": dict(k=0), "stepped": dict(k=1), "round": dict(k=2), "brick": dict(k=3), "twin": dict(k=4), "office": dict(k=5)}, limit=6000)
def skyscraper(k):
    if k == 0:
        return box(12, 48, 12).c("blue_dark") + grid_windows(12, 48, 12, 6, 16, 3, "sky", .88, .85, .05) + box(12.4, 3, 12.4).c("lightgray") + box(12.3, .8, 12.3).at(0, 47.6, 0).c("lightgray") + box(4, 2, 4).at(1, 48, 1).c("gray") + cyl(.12, 7, 5).at(-3, 48, -3).c("red")
    if k == 1:
        m = Mesh()
        y = 0
        for i, (w, h, n) in enumerate(((14, 18, 7), (11, 14, 6), (8, 12, 4), (5, 8, 3))):
            m += (box(w, h, w).c("sandstone") + grid_windows(w, h, w, n, int(h / 2.6), 1, lit=.25, seed=i) + box(w + .4, .5, w + .4).at(0, h - .4, 0).c("cream")).at(0, y, 0)
            y += h
        return m + cyl(1.2, 9, 8, .05).at(0, y, 0).c("steel")
    if k == 2:
        return cyl(6, 40, 20).c("teal") + sum(pipe(6.15, 5.9, .5, 20).at(0, 2 + i * 2.6, 0) for i in range(15)).c("white") + cyl(6.4, 2.5, 20).c("lightgray") + dome(5.8, 20, 4, 3).at(0, 40, 0).c("sky")
    if k == 3:
        return box(11, 26, 11).c("brick") + grid_windows(11, 26, 11, 5, 8, 4, lit=.3) + box(11.3, 3.6, 11.3).c("stone_light") + box(11.6, .7, 11.6).at(0, 25.7, 0).c("stone_light") + (cyl(1.3, 2.4, 10).at(0, 1.4, 0).c("wood") + cone(1.45, 1, 10).at(0, 3.8, 0).c("wood_dark") + box(.15, 1.5, .15).at(.8, 0, .8).mx().mz().c("gunmetal")).at(2.5, 26.3, -2) + box(2.4, 2.8, .2).at(0, 0, 5.7).c("glass_dark")
    if k == 4:
        t = box(7, 44, 9).c("slate") + grid_windows(7, 44, 9, 4, 15, 2, "cyan", .85, .75, .08) + box(7.2, .6, 9.2).at(0, 44, 0).c("steel")
        return t.at(6, 0, 0).mx() + box(6, 3, 5).at(0, 24, 0).c("glass_blue") + box(20, 1.8, 12).c("lightgray")
    return box(18, 14, 10).c("concrete") + sum(box(18.1, 1.6, 10.1).at(0, 2.4 + i * 2.9, 0) for i in range(4)).c("glass_dark") + box(18.3, .5, 10.3).at(0, 13.8, 0).c("white") + box(5, .3, 2.5).at(0, 2.8, 5.8).c("white") + box(4, 2.6, .15).at(0, 0, 5.02).c("glass_blue") + (box(1.6, 1.2, 1.6).c("lightgray") + cyl(.5, .1, 8).at(0, 1.2, 0).c("charcoal")).at(4, 14.2, 0).mx()


def awning(w, c, c2="white", n=7):
    s = w / n
    return sum(extrude([(0, 0), (1.2, -.55), (1.2, -.75), (1.12, -.52), (0, .06)], s).ry(-90).at(-w / 2 + s * (i + .5), 0, 0).c(c if i % 2 == 0 else c2) for i in range(n))


@model("building shop store city modern", v={"cafe": dict(c="teal", s="cup"), "bakery": dict(c="orange", s="bread"), "pizza": dict(c="red", s="pizza"), "books": dict(c="blue_dark", s="book"), "flowers": dict(c="hotpink", s="flower"), "market": dict(c="green", s=None, w=11), "arcade": dict(c="purple", s="arcade")}, limit=3000)
def shop(c, s, w=7):
    wall = {"cafe": "cream", "books": "brick"}.get(s, "brick" if c in ("blue_dark", "red") else "plaster")
    m = box(w, 6.4, 8).c(wall) + box(w + .3, .5, 8.3).at(0, 6.3, 0).c("white") + box(w, .4, 8.1).c("darkgray")
    m += box(w - 3, 2, .1).at(-1.1, .7, 4).c("glass_blue") + box(w - 2.8, 2.2, .06).at(-1.1, .6, 4).c("white") + box(1.2, 2.5, .12).at(w / 2 - 1.1, .2, 4).c(c) + box(.8, 1.4, .1).at(w / 2 - 1.1, 1.0, 4.04).c("glass_blue")
    m += box(w - .6, .8, .2).at(0, 3.5, 4.05).c(c) + awning(w - .4, c).at(0, 3.45, 4.05) + sum((box(1.1, 1.4, .06).c("white") + box(.9, 1.2, .1).at(0, .1, 0).c("glass_dark")).at(x, 4.6, 4.01) for x in np.linspace(-w / 2 + 1.4, w / 2 - 1.4, 3))
    m += box(1.4, .9, 1.4).at(1, 6.8, -1.5).c("lightgray") + cyl(.45, .06, 8).at(1, 7.7, -1.5).c("charcoal")
    ic = {"cup": lathe([(.3, 0), (.42, .7), (.36, .7), (0, .1)], 9).c("white") + torus(.18, .05, 8, 5).rx(90).at(.46, .38, 0).c("white") + cyl(.36, .06, 9).at(0, .56, 0).c("chocolate"),
          "bread": ball(.5, 9, 6, .32).sc(1.3, 1, .7).at(0, .35, 0).c("bread") + box(.08, .1, .5).rz(20).cen(3, .3).at(0, .56, 0).c("crust"),
          "pizza": extrude([(-.45, .7), (.45, .7), (0, -.4)], .12).at(0, .4, 0).c("cheese") + cyl(.07, 1, 6).at(0, -.5, 0).rz(90).at(0, 1.1, 0).c("crust") + sum(cyl(.1, .16, 7).rx(90).at(x, y, -.08) for x, y in ((-.15, .85), (.18, .75), (0, .4))).c("red"),
          "book": box(.8, 1.0, .16).c("red_dark") + box(.72, .92, .2).at(.05, .04, 0).c("cream"),
          "flower": (ico(.2, 1).sc(1, 1.4, .5).at(0, .32, 0).rad(1) + sum(ico(.2, 1).sc(1, 1.4, .5).at(0, .32, 0).rz(a) for a in (72, 144, 216, 288))).at(0, .5, 0).c("pink") + ico(.17, 1).at(0, .5, .06).c("yellow"),
          "arcade": extrude([(-.4, 0), (.4, 0), (.4, .5), (0, .9), (-.4, .5)], .2).c("glow_pink") + box(.12, .5, .24).c("glow_cyan")}
    return m + (ic[s].sc(1.1).at(0, 6.8, 3.4) if s else box(5, 1.1, .25).at(0, 6.8, 3.8).c("green") + text("MARKET", .7, .1).at(0, 7, 3.95).c("white") + box(1.1, 1.1, .5).at(-3.6, .2, 4.6).c("orange"))


@model("building house home suburban modern", v={"white": dict(a="white", r="slate"), "yellow": dict(a="cheese", r="brick"), "blue": dict(a="sky", r="darkgray"), "brick": dict(a="brick", r="charcoal"), "two_story": dict(a="cream", r="red_dark", k=1), "villa": dict(a="white", r="white", k=2)}, limit=3000)
def house(a, r, k=0):
    def win(w=1.1, h=1.1):
        return box(w + .2, h + .2, .08).at(0, -.1, 0).c("white" if a != "white" else "lightgray") + box(w, h, .12).c("glass_blue") + box(.06, h, .14).c("white")
    dr = box(1.2, 2.3, .1).c("white") + box(1, 2.15, .14).c("red" if a != "brick" else "teal") + ico(.05, 0).at(.36, 1.0, .09).c("gold")
    if k == 2:
        m = box(12, 3.2, 8).c("white") + box(7, 3, 7).at(-2.5, 3.3, -.5).c("lightgray") + box(12.6, .3, 9.4).at(0, 3.1, .4).c("white") + box(7.6, .3, 8).at(-2.5, 6.2, -.3).c("white")
        m += box(5, 2.4, .1).at(-2.6, .4, 4).c("glass_blue") + box(5, 2.1, .1).at(-2.5, 3.8, 3).c("glass_blue") + box(3, 2.6, .1).at(3.8, 0, 4).c("wood") + (box(.05, .9, .05).cen(8, 1.5).at(.5, 3.4, 4.9) + box(12, .05, .06).at(0, 4.3, 4.9)).c("steel") + dr.at(1.2, 0, 4)
        return m + box(4, .1, 2.6).at(-3, 0, 6).c("water") + box(4.6, .08, 3.2).at(-3, 0, 6).c("stone_light") + box(.3, 3.1, .3).at(5.8, 0, 4.8).c("wood")
    h = 5.8 if k else 3
    m = box(8, h, 7).c(a) + box(8.2, .4, 7.2).c("concrete") + gable(7, 2.4, 8).ry(90).at(0, h, 0).c(a) + roof(7, 2.4, 8, .18, .45).ry(90).at(0, h, 0).c(r)
    m += dr.at(-1, .3, 3.52) + win(1.6).at(-2.9, 1.1, 3.5) + win(1.6).at(1.6, 1.1, 3.5) + win().ry(90).at(4, 1.1, -1.5) + win().ry(90).at(4, 1.1, 1.5) + win().ry(-90).at(-4, 1.1, 0)
    if k:
        m += (win().at(-2.6, 4, 3.5) + win().at(0, 4, 3.5) + win().at(2.6, 4, 3.5) + win().ry(90).at(4, 4, 0))
    m += box(2.4, .25, 1.6).at(-1, 0, 4.2).c("concrete") + box(2.6, .15, 1.8).at(-1, 2.85, 4.3).c(r) + box(.14, 2.6, .14).at(1.1, .25, 5).mx().at(-1, 0, 0).c("white") + box(.8, 2.2, .8).at(2.6, h + .6, -1.2).c("brick" if a != "brick" else "stone")
    return m + (box(3.6, 2.8, 5).c(a) + roof(3.6, 1.2, 5, .15, .3).at(0, 2.8, 0).c(r) + gable(3.6, 1.2, 5).at(0, 2.8, 0).c(a) + box(2.8, 2.2, .1).at(0, .1, 2.5).c("lightgray") + sum(box(2.8, .04, .14).at(0, .6 + i * .5, 2.5) for i in range(4)).c("gray")).at(5.8, 0, .4)


@model("building apartment city modern", v={"brick": dict(a="brick"), "gray": dict(a="concrete"), "pink": dict(a="frosting")}, limit=5000)
def apartment(a):
    m = box(12, 15, 9).c(a) + grid_windows(12, 15, 9, 5, 5, 0, "glass_dark", .42, .5, .3, 3) + box(12.4, .6, 9.4).at(0, 15, 0).c("stone_light") + box(12.2, .5, 9.2).c("stone_dark") + box(1.6, 2.4, .2).at(0, 0, 4.5).c("wood_dark") + box(2.4, .15, 1.2).at(0, 2.6, 5).c("stone_light")
    for y in (3, 6, 9, 12):
        for x in (-2.4, 2.4):
            m += box(2, .12, 1).at(x, y + .3, 5).c("stone_light") + (box(2, .05, .05).at(x, y + 1.1, 5.45) + box(.04, .8, .04).cen(8, .27).at(x, y + .35, 5.45)).c("black")
    return m


@model("building city modern public", v={"gas_station": dict(k=0), "police": dict(k=1, c="blue", t="white"), "hospital": dict(k=1, c="red", t="white", x=1), "fire_station": dict(k=2), "school": dict(k=1, c="amber", t="brick"), "warehouse": dict(k=3), "factory": dict(k=4), "garage": dict(k=5), "bank": dict(k=6)}, limit=4000)
def public(k, c="red", t="white", x=0):
    if k == 0:
        pump = box(.7, 1.5, .5, .04).c("white") + box(.6, .4, .52).at(0, .95, 0).c("screen") + box(.72, .25, .52).at(0, 1.5, 0).c("red") + tube([(.36, 1.2, 0), (.6, .9, 0), (.5, .4, .1), (.38, .6, .1)], .025, 5).c("black")
        m = box(9, .5, 6).at(0, 4.6, 3).c("white") + box(9.1, .25, 6.1).at(0, 4.7, 3).c("red") + box(.35, 4.6, .35).at(3, 0, 3).mx().c("lightgray") + (box(1.2, .15, 3).c("concrete") + pump.at(0, .15, .7).mz()).at(3, 0, 3).mx() + box(10, 3.4, 4).at(0, 0, -3.2).c("white") + box(10.2, .6, 4.2).at(0, 3.1, -3.2).c("red")
        return m + box(7, 2, .1).at(-1, .5, -1.18).c("glass_blue") + box(1.4, 2.4, .1).at(3.6, .1, -1.18).c("glass_dark") + cyl(.12, 6, 6).at(6, 0, 5).c("gray") + box(.3, 2.2, 1.8).at(6, 5, 5).c("red") + box(.34, .5, 1.4).at(6, 6.3, 5).c("white")
    if k == 1:
        m = box(16, 7, 9).c(t) + grid_windows(16, 7, 9, 7, 2, .6, "glass_blue", .6, .55, 0) + box(16.4, .5, 9.4).at(0, 6.9, 0).c("lightgray") + box(16.1, .5, 9.1).at(0, 3.4, 0).c(c) + box(5, 8.4, 2).at(0, 0, 4.4).c("lightgray" if t == "white" else "cream") + box(3, 2.8, .1).at(0, .3, 5.42).c("glass_dark") + box(5.6, .3, 2.6).at(0, 3.2, 6).c(c) + box(6, .3, 2).at(0, 0, 6).c("concrete")
        if x:
            return m + (box(.6, 1.8, .12).at(0, 5.3, 5.42) + box(1.8, .6, .12).at(0, 5.9, 5.42)).c("red") + cyl(3, .15, 16).at(5, 7.4, 0).c("gray") + (box(.4, .06, 2).at(-.6 + 5, 7.55, 0) + box(.4, .06, 2).at(.6 + 5, 7.55, 0) + box(1.2, .06, .4).at(5, 7.55, 0)).c("white")
        return m + (extrude(star(6, .9, .45), .15).at(0, 6.1, 5.42).c("gold") if c == "blue" else cyl(.8, .12, 14).rx(90).at(0, 6.2, 5.4).c("white") + (box(.08, .55, .05).at(0, 6.2, 5.54) + box(.4, .08, .05).at(.18, 6.16, 5.54)).c("black"))
    if k == 2:
        return box(13, 7, 9).c("brick") + box(13.3, .5, 9.3).at(0, 6.8, 0).c("white") + ((box(3.8, 4, .1).c("white") + box(3.4, 3.7, .14).c("red") + sum(box(3.4, .05, .18).at(0, .9 * i, 0) for i in range(1, 4)).c("red_dark") + box(2.6, .5, .18).at(0, 2.8, 0).c("glass_blue")).at(-2.4, 0, 4.5) + Mesh()) + (box(3.8, 4, .1).c("white") + box(3.4, 3.7, .14).c("red") + box(2.6, .5, .18).at(0, 2.8, 0).c("glass_blue")).at(2.4, 0, 4.5) + box(3, 11, 3).at(-7, 0, -2).c("brick") + text("FIRE", .9, .1).at(0, 5.1, 4.55).c("white") + box(3.4, .5, 3.4).at(-7, 11, -2).c("white") + box(1.4, 1.6, 3.04).at(-7, 8.4, -2).c("charcoal") + cyl(.3, .4, 8, .5).at(5, 7.3, 3).c("glow_red")
    if k == 3:
        a = [(-7, 0), (7, 0), (7, 5)] + [(x, 5 + math.cos(x / 7 * math.pi / 2) * 2.4) for x in np.linspace(6, -6, 11)] + [(-7, 5)]
        return extrude(a, 18).c("lightgray") + sum(extrude([(x * 1.01, y * 1.01) for x, y in a], .15).at(0, 0, z) for z in np.linspace(-8, 8, 7)).c("gray") + box(5, 4.2, .1).at(0, 0, 9).c("blue_dark") + sum(box(5, .06, .16).at(0, y, 9) for y in (1, 2, 3)).c("navy") + box(1, 2.2, .1).at(-5, 0, 9).c("red") + box(6, .5, .3).at(0, 4.4, 9).c("yellow")
    if k == 4:
        m = box(18, 6, 11).c("brick") + sum(extrude([(-1.8, 0), (1.8, 0), (1.8, 2.2)], 11).at(-7.2 + i * 3.6, 6, 0).c("darkgray") for i in range(5)) + grid_windows(18, 6, 11, 8, 1, 1.4, "glass_blue", .6, .5, .2)
        ch = cyl(1, 12, 10, .7).c("clay") + sum(pipe(.86 - i * .05, .6, .7, 10).at(0, 8.4 + i * 1.6, 0) for i in range(2)).c("white")
        return m + ch.at(11, 0, 2) + ch.at(11, 0, -2) + box(4, 4, .1).at(-4, 0, 5.52).c("gray") + cyl(1.6, 5, 12).at(-11, 0, 0).c("steel") + dome(1.6, 12, 3, .6).at(-11, 5, 0).c("steel") + cyl(.2, 3, 6).rz(90).at(-9, 4, 2).c("rust")
    if k == 5:
        return sum(box(16, .4, 12).at(0, i * 3, 0) + box(16, .9, .2).at(0, i * 3, 6).mz() + box(.2, .9, 12).at(8, i * 3, 0).mx() for i in range(1, 4)).c("concrete") + box(16, .2, 12).c("asphalt") + box(.6, 9, .6).at(7, 0, 5).mx().mz().c("concrete") + box(.6, 9, .6).at(7, 0, 0).mx().c("concrete") + box(3, 11, 3).at(6, 0, -5).c("lightgray") + box(1.4, 1.4, .2).at(0, 9.4, 6.1).c("blue") + box(.9, .9, .1).at(0, 9.65, 6.2).c("white")
    return box(12, 6, 9).c("marble") + box(13, .8, 10).c("stone_light") + sum(box(9 - i, .25, .6).at(0, .55 - i * .25 + .0, 5.2 + i * .5) for i in range(3)).c("stone_light") + cyl(.42, 5, 10).cen(6, 2.2).at(0, .8, 5.4).c("white") + box(13, .8, 11.4).at(0, 5.9, .7).c("marble") + gable(13, 2.2, 11.4).at(0, 6.7, .7).c("marble") + box(1.8, 3.2, .1).at(0, .8, 4.5).c("bronze") + cyl(.7, .15, 12).rx(90).at(0, 7.5, 6.4).c("gold")


# roads: 8 x 8 m tiles, asphalt 5 m wide, sidewalks 1.5 m each side
@model("road street tile modular city", v={"straight": dict(k=0), "cross": dict(k=1), "tee": dict(k=2), "corner": dict(k=3), "end": dict(k=4), "crosswalk": dict(k=5), "parking": dict(k=6), "empty": dict(k=7), "plaza": dict(k=8), "park": dict(k=9)}, limit=2000)
def road(k):
    if k == 7:
        return box(8, .1, 8).c("asphalt")
    if k in (8, 9):
        return box(8, .22, 8).c("concrete" if k == 8 else "stone_light") + (sum(box(1.88, .03, 1.88).at(-3 + i * 2, .22, -3 + j * 2).c("stone_light" if (i + j) % 2 else "lightgray") for i in range(4) for j in range(4)) if k == 8 else box(7.4, .04, 7.4).at(0, .22, 0).c("grass"))
    m = box(8, .1, 8).c("asphalt")
    side = box(1.5, .22, 8).at(3.25, 0, 0).c("concrete") + box(.15, .225, 8).at(2.57, 0, 0).c("stone_light")
    cor = box(1.5, .22, 1.5).at(3.25, 0, 3.25).c("concrete") + (box(.15, .225, 1.5).at(2.57, 0, 3.25) + box(1.5, .225, .15).at(3.25, 0, 2.57)).c("stone_light")
    dash = box(.14, .02, 1.2).at(0, .1, 0).c("white")
    stripes = box(.4, .02, 1.6).cen(6, .8).at(0, .1, 0).c("white")
    if k == 0:
        return m + side.mx() + dash.cen(4, 0, 0, 2)
    if k == 1:
        return m + cor.mx().mz() + stripes.sc(1, 1, .7).at(0, 0, 3.3).rad(4)
    if k == 2:
        return m + side + cor.flip("x").mz() + dash.cen(4, 0, 0, 2)
    if k == 3:
        arc = slab(arc2(6.5, 180, 90, 10, 4, -4) + [(4, 4), (-4, 4), (-4, -4)], .22).c("concrete")
        return m + arc + slab(arc2(1.5, 90, 180, 6, 4, -4) + [(4, -4)], .22).c("concrete") + sum(dash.at(-4, 0, 0).ry(-a).at(4, 0, 4) for a in (12, 34, 56, 78))
    if k == 4:
        return m + side.mx() + box(5, .22, 1.5).at(0, 0, -3.25).c("concrete") + box(5, .225, .15).at(0, 0, -2.57).c("stone_light") + dash.at(0, 0, 3).c("white") + dash.at(0, 0, 1)
    if k == 5:
        return m + side.mx() + stripes + (box(2.3, .02, .25).at(1.2, .1, 1.5) + box(2.3, .02, .25).at(-1.2, .1, -1.5)).c("white") + dash.at(0, 0, 3).mz()
    return m + box(8, .22, 1.2).at(0, 0, -3.4).c("concrete") + box(.12, .02, 5).at(-3.9, .1, -.2).rep(4, 2.6).c("white") + box(1.6, .14, .22).at(-2.6, .1, -2.3).cen(1).rep(3, 2.6).c("concrete")


@model("road highway", v={"bridge": dict(k=0), "ramp": dict(k=1), "tunnel": dict(k=2), "roundabout": dict(k=3)}, limit=2000)
def road_special(k):
    if k == 0:
        return box(8, .5, 16).at(0, 5, 0).c("concrete") + box(6.4, .06, 16).at(0, 5.5, 0).c("asphalt") + box(.3, .9, 16).at(3.75, 5.3, 0).mx().c("concrete") + box(.14, .02, 1.2).cen(8, 0, 0, 2).at(0, 5.56, 0).c("white") + (cyl(.8, 5, 10) + box(7, .7, 1.4).at(0, 4.4, 0)).at(0, 0, 5).mz().c("concrete")
    if k == 1:
        return wedge(8, 5.5, 18).c("concrete") + beam((0, 5.53, -9), (0, .05, 9), 6.4, .1).c("asphalt") + beam((3.75, 5.7, -9), (3.75, .2, 9), .3, .9).mx().c("concrete")
    if k == 2:
        return extrude(archway(12, 7, 8, 5.6, 10), 10).c("stone") + extrude(archway(9.4, 6.3, 8, 5.6, 10), .5).at(0, 0, 5).c("concrete") + box(8, .1, 10).c("asphalt") + sum(box(.3, .1, 1).at(3.4, 3.6, z) for z in (-4, -1.3, 1.3, 4)).mx().c("glow_yellow")
    return cyl(12, .1, 28).c("asphalt") + cyl(4.4, .3, 20).c("concrete") + cyl(4.1, .36, 20).c("grass") + pipe(13.5, 11.9, .22, 28).c("concrete") + sum(box(.14, .02, 1.6).rz(0).ry(90).at(0, .1, 8.2).ry(a) for a in range(0, 360, 20)).c("white") + sum(ico(.8, 1).at(x, .9, z) for x, z in ((0, 0), (1.4, .6), (-1, 1.1))).c("leaf")


@model("street light lamp city", v={"modern": dict(k=0), "double": dict(k=1), "classic": dict(k=2)})
def street_lamp(k):
    if k == 2:
        return lathe([(.22, 0), (.2, .25), (.08, .4), (.06, 3), (.12, 3.1)], 8).c("black") + cyl(.13, .45, 6, .2).at(0, 3.1, 0).c("glow_yellow") + cone(.26, .3, 6).at(0, 3.55, 0).c("black") + box(.7, .05, .05).at(0, 2.7, 0).c("black")
    arm = tube([(0, 5.6, 0), (.4, 6.1, 0), (1.5, 6.3, 0)], .06, 6).c("gray") + box(.8, .12, .3, .03).at(1.7, 6.22, 0).c("gray") + box(.6, .03, .2).at(1.7, 6.2, 0).c("glow_white")
    return cyl(.13, 5.7, 8, .07).c("gray") + cyl(.22, .3, 8).c("darkgray") + (arm if k == 0 else arm.mx())


@model("street traffic city sign", v={"light": dict(k=0), "stop": dict(k=1), "yield": dict(k=2), "speed": dict(k=3), "oneway": dict(k=4), "noentry": dict(k=5), "crossing": dict(k=6), "street": dict(k=7), "light_arm": dict(k=8)}, limit=2000)
def traffic(k):
    pole = cyl(.045, 2.6, 7).c("gray")
    if k in (0, 8):
        L = box(.4, 1.1, .3, .04).c("charcoal") + sum((cyl(.13, .06, 10).rx(90).at(0, y, .14).c(c) + extrude(arc2(.16, 0, 180, 6, 0, y) + arc2(.14, 180, 0, 6, 0, y), .16).at(0, 0, .22).c("black")) for y, c in ((.88, "glow_red"), (.55, "glow_yellow"), (.22, "glow_green")))
        if k == 0:
            return cyl(.07, 2.8, 8).c("darkgray") + cyl(.15, .2, 8).c("darkgray") + L.at(0, 2.6, .12)
        return cyl(.12, 6, 8, .09).c("darkgray") + tube([(0, 5.6, 0), (5, 5.9, 0)], .07, 6).c("darkgray") + L.at(4.6, 4.9, .1) + L.at(2.6, 4.8, .1)
    if k == 1:
        return pole + extrude(ngon(8, .4), .03).at(0, 2.4, .05).c("white") + extrude(ngon(8, .36), .04).at(0, 2.4, .05).c("red") + text("STOP", .17, .05).at(0, 2.315, .05).c("white")
    if k == 2:
        t = [(-.42, .3), (.42, .3), (0, -.42)]
        return pole + extrude(t, .03).at(0, 2.4, .05).c("red") + extrude([(x * .65, y * .65) for x, y in t], .04).at(0, 2.42, .05).c("white")
    if k == 3:
        return pole + cyl(.38, .03, 16).rx(90).at(0, 2.4, .035).c("red") + cyl(.3, .04, 16).rx(90).at(0, 2.4, .035).c("white") + text("50", .24, .05).at(0, 2.28, .04).c("black")
    if k == 4:
        return pole + box(1.0, .34, .03).at(0, 2.2, .05).c("black") + extrude([(-.4, -.05), (.15, -.05), (.15, -.13), (.42, 0), (.15, .13), (.15, .05), (-.4, .05)], .04).at(0, 2.37, .05).c("white")
    if k == 5:
        return pole + cyl(.38, .03, 16).rx(90).at(0, 2.4, .035).c("red") + box(.5, .13, .04).at(0, 2.335, .055).c("white")
    if k == 6:
        return pole + extrude(ngon(4, .45, 0), .03).at(0, 2.4, .05).c("yellow") + (ico(.045, 1).at(0, 2.56, .07) + beam((0, 2.5, .07), (0, 2.34, .07), .05, .02) + beam((0, 2.36, .07), (.1, 2.2, .07), .04, .02) + beam((0, 2.36, .07), (-.1, 2.2, .07), .04, .02) + beam((-.1, 2.4, .07), (.1, 2.46, .07), .03, .02)).c("black")
    return cyl(.05, 3, 7).c("gray") + box(1.1, .22, .03).at(.5, 2.75, 0).c("green") + box(1.1, .22, .03).ry(90).at(0, 2.5, -.5).c("green") + (box(.8, .06, .04).at(.55, 2.83, 0) + box(.04, .06, .8).at(0, 2.58, -.55)).c("white")


@model("street furniture city prop", v={n: dict(k=i) for i, n in enumerate(("hydrant", "bench", "trash", "dumpster", "mailbox", "bus_stop", "vending", "phone_booth", "parking_meter", "manhole", "newsstand", "bike_rack", "planter", "recycle", "atm", "picnic_table", "billboard", "power_pole", "ac_unit", "water_tower", "satellite_dish"))}, limit=2500)
def street(k):
    if k == 0:
        return cyl(.2, .06, 9).c("red_dark") + cyl(.13, .5, 9).at(0, .06, 0).c("red") + pipe(.17, .12, .06, 9).at(0, .45, 0).c("red") + dome(.14, 9, 3).at(0, .55, 0).c("red") + cyl(.03, .06, 5).at(0, .68, 0).c("yellow") + cyl(.06, .1, 8).rz(-90).at(.1, .36, 0).mx().c("yellow") + cyl(.075, .1, 8).rx(90).at(0, .34, .1).c("yellow")
    if k == 1:
        return box(1.8, .04, .1).cen(4, 0, 0, .13).at(0, .45, .02).c("wood") + box(1.8, .1, .04).rep(3, 0, .15, -.03).rx(-0).at(0, .55, -.25).c("wood") + (box(.06, .45, .5).at(.7, 0, 0) + beam((.7, .4, -.22), (.7, 1.0, -.34), .06) + box(.06, .04, .45).at(.7, .66, .0)).mx().c("black")
    if k == 2:
        return lathe([(.24, 0), (.28, .8), (.26, .8), (.24, .7), (0, .65)], 10).c("green") + pipe(.3, .26, .05, 10).at(0, .78, 0).c("charcoal") + dome(.3, 10, 3, .18).at(0, .95, 0).c("charcoal") + box(.03, .2, .03).at(.27, .8, 0).mx().c("charcoal")
    if k == 3:
        return Obj(extrude([(-.65, .15), (.7, .15), (.8, 1.1), (-.65, 1.35)], 1.9).ry(-90).c("green") + box(.08, .1, 1.3).at(.97, .7, 0).mx().c("pine") + cyl(.08, .1, 8).rz(90).at(.7, .08, .5).mx().mz().c("black")).node("lid", beam((0, 1.4, -.68), (0, 1.13, .84), 1.94, .06).c("charcoal"), (0, 1.38, -.66)).anim("open", {"lid": [(0, (0, 0, 0)), (.6, (-95, 0, 0))]})
    if k == 4:
        return extrude([(-.25, 0), (.25, 0)] + arc2(.25, 0, 180, 8, 0, .75), .5).at(0, .2, 0).c("blue") + box(.07, .2, .07).at(.2, 0, .2).mx().mz().c("blue_dark") + box(.36, .05, .03).at(0, .92, .25).c("navy") + box(.3, .16, .02).at(0, .62, .25).c("white")
    if k == 5:
        return box(3.4, .12, 1.5).at(0, 2.4, 0).c("darkgray") + box(3.2, 2.0, .05).at(0, .3, -.65).c("glass") + box(.05, 2, 1.2).at(-1.6, .3, 0).c("glass") + box(.09, 2.4, .09).at(1.6, 0, -.65).mx().c("darkgray") + box(.09, 2.4, .09).at(1.6, 0, .6).c("darkgray") + box(2.2, .07, .4).at(-.2, .45, -.4).c("wood") + box(.08, .45, .3).at(.7, 0, -.4).mx().at(-.2).c("darkgray") + box(.1, 1.7, 1.1).at(1.6, .4, -.02).c("white") + box(.12, 1.5, .9).at(1.6, .5, -.02).c("orange")
    if k == 6:
        m = box(1, 1.85, .8, .03).c("red") + box(.62, 1.2, .04).at(-.13, .5, .4).c("screen") + box(.18, 1.2, .04).at(.36, .5, .4).c("charcoal") + box(.6, .16, .05).at(-.13, .18, .4).c("black") + box(.1, .1, .06).at(.36, 1.3, .4).c("glow_green")
        return m + sum(cyl(.045, .15, 7).at(-.35 + i * .11, .55 + j * .28, .43).c(("red", "blue", "green", "orange", "purple")[(i + j) % 5]) for i in range(5) for j in range(4))
    if k == 7:
        return box(1, .15, 1).c("red_dark") + box(.1, 2.2, .1).at(.45, .1, .45).mx().mz().c("red") + box(1.04, .25, 1.04, .03).at(0, 2.2, 0).c("red") + box(.8, .16, .02).at(0, 2.25, .52).c("white") + (box(.8, 1.9, .03).at(0, .2, .45).rad(4)).c("glass") + sum(box(.8, .04, .05).at(0, .6 + i * .4, .45) for i in range(4)).rad(4).c("red") + box(.35, .5, .15).at(0, 1.1, -.36).c("black")
    if k == 8:
        return cyl(.035, 1.05, 6).c("gray") + box(.18, .28, .12, .03).at(0, 1.05, 0).c("darkgray") + cyl(.09, .12, 10).rx(90).at(0, 1.35, -.06).c("darkgray") + cyl(.065, .13, 10).rx(90).at(0, 1.36, -.06).c("glass_green")
    if k == 9:
        return cyl(.4, .04, 14).c("darkgray") + pipe(.44, .39, .05, 14).c("gray") + box(.05, .02, .6).cen(5, .12).at(0, .035, 0).c("charcoal")
    if k == 10:
        return box(1.8, 2.3, 1.2, .02).c("teal") + box(1.6, .9, .1).at(0, 1.1, .58).c("black") + box(2.2, .12, 1.8).at(0, 2.3, .2).c("white") + box(1.7, .08, .4).at(0, 1.0, .7).c("wood") + sum(box(.22, .3, .02).rx(-15).at(-.6 + i * .3, 1.08, .72).c(("red", "yellow", "white", "sky", "pink")[i]) for i in range(5))
    if k == 11:
        return tube([(0, 0, -.3), (0, .7, -.3), (0, .8, 0), (0, .7, .3), (0, 0, .3)], .03, 6).cen(4, .6).c("steel") + box(2.2, .03, .1).at(0, 0, .3).mz().c("gray")
    if k == 12:
        g = rng(3)
        return box(1.6, .55, .7, .03, 1.08).c("concrete") + box(1.55, .04, .65).at(0, .54, 0).c("dirt") + sum(ico(.17, 1).at(-.6 + i * .24, .68 + i % 2 * .06, g.uniform(-.1, .1)).c("leaf" if i % 2 else "leaf_dark") for i in range(6)) + sum(ico(.05, 0).at(g.uniform(-.65, .65), .85, g.uniform(-.15, .15)).c(("red", "yellow", "pink")[i % 3]) for i in range(9))
    if k == 13:
        return sum((box(.5, .9, .5, .03).c(c) + box(.54, .12, .54, .03).at(0, .9, 0).c("charcoal") + box(.26, .05, .02).at(0, .72, .255).c("black") + extrude(ngon(3, .11, 0), .02).at(0, .4, .255).c("white")).at(-.56 + i * .56, 0, 0) for i, c in enumerate(("blue", "green", "yellow")))
    if k == 14:
        return box(.8, 1.7, .6, .04).c("blue_dark") + box(.5, .36, .03).at(0, 1.1, .3).c("screen") + box(.6, .1, .2, .02).rx(15).at(0, .92, .35).c("gray") + box(.04, .02, .04).cen(4, .06).cen(3, 0, 0, .05).rx(15).at(-.08, 1.03, .36).c("white") + box(.3, .03, .03).at(0, .75, .31).c("black") + box(.8, .22, .62).at(0, 1.6, 0).c("glow_blue")
    if k == 15:
        return box(1.8, .05, .18).cen(5, 0, 0, .19).at(0, .74, 0).c("wood") + box(1.8, .05, .3).at(0, .43, .75).mz().c("wood") + (beam((.6, 0, -.8), (.6, .74, .2), .08) + beam((.6, 0, .8), (.6, .74, -.2), .08) + box(.08, .08, 1.7).at(.6, .37, 0)).mx().c("wood_dark")
    if k == 16:
        return box(6, 3, .2).at(0, 3.5, 0).c("white") + box(5.6, 2.6, .24).at(0, 3.7, 0).c("sky") + slab(ngon(3, .7), .1).rx(90).at(-1.4, 4.7, .14).c("yellow") + box(2.4, .4, .26).at(1.2, 5, 0).c("red") + box(1.8, .22, .26).at(1.2, 4.5, 0).c("white") + cyl(.16, 3.6, 8).at(2, 0, -.1).mx().c("darkgray") + box(6, .06, .8).at(0, 3.35, .4).c("darkgray") + cyl(.08, .2, 6).cen(3, 2).at(0, 3.4, .75).c("glow_white")
    if k == 17:
        return cyl(.16, 8, 8, .11).c("wood_dark") + box(2.6, .15, .15).at(0, 7.2, 0).c("wood") + box(2, .13, .13).at(0, 6.4, 0).c("wood") + (cyl(.05, .18, 6).at(1.15, 7.35, 0) + cyl(.05, .18, 6).at(.6, 7.35, 0) + cyl(.05, .18, 6).at(.85, 6.53, 0)).mx().c("lightgray") + cyl(.25, .8, 9).at(.35, 5.2, 0).c("gray")
    if k == 18:
        return box(1.1, .9, .5, .03).c("lightgray") + cyl(.34, .03, 14).rx(90).at(-.12, .45, .25).c("charcoal") + (torus(.3, .012, 14, 4) + torus(.2, .012, 14, 4) + torus(.1, .012, 10, 4)).rx(90).at(-.12, .45, .285).c("lightgray") + box(.16, .6, .02).at(.4, .15, .25).c("gray")
    if k == 19:
        return cyl(1.6, 2.6, 12).at(0, 4, 0).c("wood") + sum(pipe(1.64, 1.58, .08, 12).at(0, 4.3 + i * .9, 0) for i in range(3)).c("gunmetal") + cone(1.85, 1.2, 12).at(0, 6.6, 0).c("wood_dark") + box(3.2, .15, 3.2).at(0, 3.85, 0).c("gunmetal") + (beam((1.5, 0, 1.5), (1.2, 3.9, 1.2), .14).mx().mz() + (beam((-1.45, .6, 1.42), (1.25, 3.6, 1.22), .06) + beam((1.45, .6, 1.42), (-1.25, 3.6, 1.22), .06)).rad(4)).c("gunmetal")
    return lathe([(.0, 0), (.45, .06), (.8, .28), (.76, .3), (.42, .1), (0, .05)], 14).rx(50).at(0, 1.0, .1).c("lightgray") + tube([(0, 1.0, .1), (0, 1.55, .62)], .02, 4).c("gray") + ico(.06, 1).at(0, 1.55, .62).c("darkgray") + cyl(.05, 1.0, 6).c("gray") + cyl(.3, .05, 8).c("gray")


@model("construction road prop", v={n: dict(k=i) for i, n in enumerate(("cone", "barrier", "jersey", "barrel", "scaffold", "crane", "pipes", "girders", "cement_mixer", "wheelbarrow", "portable_toilet", "sandbags", "tire_stack", "ladder"))}, limit=4000)
def construction(k):
    if k == 0:
        return box(.42, .04, .42, .01).c("orange") + cyl(.15, .22, 10, .115).at(0, .04, 0).c("orange") + cyl(.115, .14, 10, .085).at(0, .26, 0).c("white") + cyl(.085, .28, 10, .025).at(0, .4, 0).c("orange")
    if k == 1:
        s = sum(extrude([(-.12, 0), (.08, 0), (.18, .2), (-.02, .2)], .045).at(-.75 + i * .3, .72, 0).c("orange") for i in range(6))
        return box(1.8, .2, .04).at(0, .72, 0).c("white") + s + (beam((.8, 0, .3), (.8, 1, 0), .05) + beam((.8, 0, -.3), (.8, 1, 0), .05)).mx().c("gray") + cyl(.07, .08, 8).at(.7, .98, 0).mx().c("glow_orange")
    if k == 2:
        return extrude([(-.3, 0), (.3, 0), (.3, .1), (.12, .35), (.08, .9), (-.08, .9), (-.12, .35), (-.3, .1)], 2).ry(90).c("concrete") + box(.3, .12, .25).cen(3, .6).at(0, .6, 0).c("yellow")
    if k == 3:
        return lathe([(.3, 0), (.3, .1), (.27, .12), (.25, .95), (.2, 1)], 12).c("orange") + (cyl(.28, .14, 12, .27).at(0, .3, 0) + cyl(.27, .14, 12, .262).at(0, .65, 0)).c("white") + cyl(.09, .14, 8).at(0, 1, 0).c("glow_yellow")
    if k == 4:
        fr = (cyl(.03, 4, 6).at(1, 0, .5).mz().mx() + sum(rod((-1, y, .5), (1, y, .5), .025, 5).mz() + rod((1, y, -.5), (1, y, .5), .025, 5).mx() for y in (.3, 2, 3, 4)) + rod((-1, .3, .5), (1, 2, .5), .02, 5).mz()).c("steel")
        return fr + box(2.1, .06, .3).cen(3, 0, 0, .33).at(0, 2.05, 0).c("wood_light")
    if k == 5:
        lat = lambda n, a: sum(box(a, .1, .1).at(0, i * 1.5, a / 2) + beam((-a / 2, i * 1.5, a / 2), (a / 2, i * 1.5 + 1.5, a / 2), .08) for i in range(n)).rad(4) + box(.16, n * 1.5, .16).at(a / 2, 0, a / 2).mx().mz()
        o = Obj((lat(12, 1.4) + box(4, .5, 4)).c("yellow"))
        j = lat(12, 1.0).rx(90).at(0, .8, 1) + lat(4, 1.0).rx(-90).at(0, .8, -1) + box(1.4, 1.2, 1.4)
        return o.node("jib", j.at(0, 18, 0).c("yellow") + box(1.5, 1.8, 1.6).at(0, 17.4, -5.4).c("concrete") + box(1.2, 1.5, 1.4).at(1.3, 18, .4).c("glass_blue") + box(1.3, .1, 1.5).at(1.3, 19.5, .4).c("yellow") + cyl(.1, 3.5, 5).at(0, 19, 0).c("yellow") + (rod((0, 22.4, 0), (0, 19.3, 14), .04, 4) + rod((0, 22.4, 0), (0, 19.3, -5.5), .04, 4)).c("black") + (rod((0, 18.4, 13), (0, 10, 13), .04, 4)).c("black") + (box(.5, .5, .3).at(0, 9.6, 13) + torus(.3, .06, 10, 5, 270).rx(90).at(0, 9.3, 13)).c("red"), (0, 18, 0)).anim("rotate", {"jib": [(i * 5, (0, 90 * i, 0)) for i in range(5)]})
    if k == 6:
        p = pipe(.3, .24, 3, 12).rx(90).at(0, .3, -1.5).c("concrete")
        return p.cen(3, .62) + p.at(0, .54, 0).cen(2, .62) + p.at(0, 1.08, 0)
    if k == 7:
        b = (box(.3, .04, 4) + box(.3, .04, 4).at(0, .3, 0) + box(.04, .3, 4)).c("rust")
        return b.cen(3, .36) + b.ry(8).at(0, .35, 0) + (box(1.4, .1, .1).at(0, -.1, 1.2).mz()).c("wood")
    if k == 8:
        return Obj((beam((-.5, 0, .3), (0, .8, 0), .06) + beam((-.5, 0, -.3), (0, .8, 0), .06) + beam((.5, .2, 0), (0, .8, 0), .06)).c("gray") + cyl(.2, .08, 10).rx(90).at(.5, .2, .25).mz().c("black") + box(.35, .4, .4, .03).at(.45, .45, 0).c("gray")).node("drum", lathe([(0, 0), (.25, .05), (.4, .3), (.4, .5), (.24, .85), (.2, .85), (0, .4)], 10).c("orange").rz(25).at(-.05, .7, 0), (-.05, .7, 0))
    if k == 9:
        return Obj(loft([[(-w, y, -z), (w, y, -z), (w, y, z + e), (-w, y, z + e)] for y, w, z, e in ((.35, .18, .25, .1), (.7, .34, .4, .35))]).c("green") + (beam((.2, .5, .5), (.28, .62, -1.1), .045).mx() + beam((.2, .45, -.2), (.22, 0, -.4), .045).mx() + beam((.1, .4, .3), (.1, .2, .62), .04).mx()).c("wood") + box(.56, .02, .8).at(0, .64, .05).c("dirt")).node("wheel", (torus(.16, .04, 12, 6) + cyl(.12, .03, 8).at(0, -.015, 0)).rz(90).at(0, .2, .62).c("black"), (0, .2, .62))
    if k == 10:
        return box(1.2, 2.2, 1.2, .03).c("blue") + box(.9, 1.9, .06).at(0, .1, .6).c("sky") + box(1.3, .15, 1.3, .04).at(0, 2.2, 0).c("white") + box(.06, .12, .06).at(.32, 1.0, .64).c("charcoal") + box(.5, .1, .05).at(0, 1.8, .62).c("charcoal") + cyl(.06, .5, 6).at(.4, 2.3, -.4).c("gray")
    if k == 11:
        s = ball(.3, 8, 4, .12).sc(1, 1, .6).at(0, .1, 0)
        return (s.cen(4, .5) + s.cen(3, .5).at(0, .17, 0) + s.cen(4, .5).at(0, .0, .25) + s.cen(2, .5).at(0, .34, 0)).c("sand")
    if k == 12:
        t = lathe([(.2, 0), (.34, .02), (.36, .06), (.36, .16), (.34, .2), (.2, .22), (.2, .0)], 14, loop=False).c("rubber")
        return sum(t.at(math.sin(i * 2) * .03, i * .22, math.cos(i * 3) * .03) for i in range(4))
    return ((box(.06, 3, .05).at(.22, 0, 0).mx() + rod((-.22, 0, 0), (.22, 0, 0), .02, 5).rep(9, 0, .32, 0).at(0, .25, 0)).rx(-12)).c("amber")
