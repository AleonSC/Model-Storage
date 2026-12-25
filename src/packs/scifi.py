"""Spaceships, space station kit (2 m modules), robots, mechs, consoles, energy props, planets and alien plants."""
from font import text
from kit import *


@model("vehicle spaceship space ship", v={"fighter": dict(k=0, c="white", d="red"), "fighter_dark": dict(k=0, c="charcoal", d="glow_green"), "interceptor": dict(k=1, c="lightgray", d="blue"), "bomber": dict(k=2, c="olive", d="yellow"), "shuttle": dict(k=3, c="white", d="black"), "freighter": dict(k=4, c="gray", d="orange"), "cruiser": dict(k=5, c="slate", d="cyan"), "alien": dict(k=6, c="purple", d="glow_green"), "racer": dict(k=7, c="hotpink", d="white"), "pod": dict(k=8, c="white", d="orange"), "capital": dict(k=9, c="lightgray", d="red_dark")}, limit=5000, pivot="center")
def spaceship(k, c, d):
    eng = lambda r, l=.6, g="glow_cyan": (lathe([(r * .7, 0), (r, l * .3), (r, l), (r * .8, l), (r * .7, l * .8), (0, l * .8)], 10).rx(-90).c("gunmetal") + cyl(r * .72, .05, 10).rx(-90).at(0, 0, -l * .8).c(g))
    if k == 0:
        w = loft([[(x, y - t, z0), (x, y + t, z0), (x, y + t * .3, z1), (x, y - t * .3, z1)] for x, y, z0, z1, t in ((.4, 0, -1.9, .9, .12), (2.6, -.25, -1.8, -.4, .05))])
        return sect([(-2.2, -.35, .4, .9, .7), (0, -.4, .5, 1.1, .8), (2, -.28, .2, .6), (3.4, -.1, .02, .12)], .2).c(c) + sect([(-.5, .4, .45, .5), (.0, .4, .85, .6, .35), (.9, .3, .7, .5, .3), (1.7, .2, .3, .3)], .25).c("glass_dark") + w.mx().c(c) + box(.5, .06, 1.45).at(2.0, -.18, -1.15).mx().c(d) + (cyl(.06, 1.8, 7).rx(90).at(2.6, -.25, -1.2) + cyl(.1, .7, 7).rx(90).at(2.6, -.25, -1.3)).mx().c("gunmetal") + eng(.35).at(.45, .05, -2.0).mx() + extrude([(-2.2, 0), (-.8, 0), (-1.8, 1.0), (-2.3, 1.0)], .08).ry(-90).at(.45, .3, 0).rz(-12).mx().c(d)
    if k == 1:
        return tube([(0, 0, -2), (0, 0, 0), (0, 0, 1.6), (0, 0, 3.4)], [.35, .5, .4, .05], 8).c(c) + ico(.38, 1).sc(.9, .8, 1.6).at(0, .28, .7).c("glass_amber") + sum((box(.08, 2.4, 1.6, 0, (1, .6)).at(0, .4, -1.2).c(d) + eng(.22).at(0, 2.7, -1.5) + cyl(.05, 1.6, 6).rx(90).at(0, 2.8, -1.2).c("gunmetal")).rz(a) for a in (60, 120, 240, 300)) + eng(.35).at(0, 0, -2)
    if k == 2:
        return sect([(-2.5, -.6, .7, 2.4, 1.8), (1.4, -.6, .8, 2.2, 1.6), (2.6, -.4, .3, 1.4)], .15).c(c) + sect([(.6, .7, 1.3, 1.1, .7), (1.7, .5, 1.1, 1.0, .6), (2.5, .2, .35, .7)], .15).c("glass_dark") + loft([[(x, y - .15, z0), (x, y + .15, z0), (x, y + .1, z1), (x, y - .1, z1)] for x, y, z0, z1 in ((1, 0, -2.4, 1.2), (3.6, -.6, -2.2, -.6))]).mx().c(c) + ico(.35, 1).sc(1, .8, 2).at(2.2, -.7, -1).mx().c("gunmetal") + box(.7, .1, 2.6).at(0, .75, -1.1).c(d) + eng(.5).at(.7, .05, -2.4).mx() + eng(.3).at(3.0, -.45, -2.2).mx()
    if k == 3:
        return sect([(-4, -.8, 1.2, 2.0, 1.7), (2, -.8, 1.2, 2.0, 1.7), (3.6, -.7, .7, 1.7, 1.1), (4.6, -.5, -.1, .8)], .25).c(c) + box(2.0, .15, 6.5).at(0, -.9, -.9).c(d) + sect([(2.4, .6, 1.16, 1.6, 1.3), (3.5, .4, .72, 1.5, 1.0)], .15).at(0, .04, .06).c("glass_dark") + loft([[(.9, -.85, z0), (.9, -.7, z0), (.9, -.7, z1), (.9, -.85, z1)] if x == 0 else [(3.4, -.8, z0), (3.4, -.72, z0), (3.4, -.72, z1), (3.4, -.8, z1)] for x, z0, z1 in ((0, -4, 1.8), (1, -4, -2.6))]).mx().c(c) + extrude([(-4.2, 1.1), (-2.2, 1.1), (-4.0, 3.2), (-4.9, 3.2)], .15).ry(-90).c(c) + (eng(.45, .8, "glow_orange").at(.5, -.1, -4) + eng(.4, .8, "glow_orange").at(0, .7, -4)).mx() + box(2.05, .3, .8).at(0, .3, .8).c("blue")
    if k == 4:
        cr = lambda col: box(1.6, 1.5, 2.2, .05).c(col)
        return box(1.0, .8, 8, .1).c(c) + sect([(3.6, -.5, 1.5, 2.6, 2.0), (5, -.4, 1.3, 2.4, 1.8), (6, 0, .7, 1.6, 1.2)], .15).c(c) + box(1.9, .4, .5).rx(-30).at(0, .85, 5.3).c("glass_dark") + sum((cr(a).at(1.35, -.4, z) + cr(b).at(-1.35, -.4, z)) for z, a, b in ((2.2, "orange", "blue"), (-.2, "green", "orange"), (-2.6, "blue", "yellow"))) + box(3.6, 1.8, 1.6, .1).at(0, -.5, -4.8).c(c) + eng(.6, .9, "glow_orange").at(1.05, .4, -5.5).mx() + box(3.65, .2, 1.65).at(0, .3, -4.8).c(d)
    if k == 5:
        return sect([(-8, -1, 1.2, 3.2, 2.4), (0, -1.2, 1.4, 3.6, 2.6), (6, -.8, .8, 2.2, 1.4), (10, -.2, .2, .4)], .15).c(c) + sect([(-6, 1.2, 2.6, 1.8, 1.2), (-3, 1.2, 2.9, 1.8, 1.0), (-1.4, 1.3, 1.6, 1.4)], .1).c("gray") + box(1.3, .3, .1).at(0, 2.3, -2.3).c("glow_cyan") + box(3.7, .14, 6).at(0, .1, -2).c(d) + sum(box(.1, .12, .3).at(1.72, .55, z) for z in np.linspace(-6, 3, 12)).mx().c("glow_yellow") + box(1.6, .7, 6, .1).at(2.6, -.5, -4).mx().c("gray") + eng(.6, 1).at(2.6, -.15, -7).mx() + eng(.8, 1).at(0, 0, -8) + (cyl(.4, .2, 8).at(0, 1.5, 2) + cyl(.08, 1.4, 6).rx(90).at(.15, 1.7, 2.2).mx()).c("gunmetal")
    if k == 6:
        t = lambda a: tube([(.6, 0, 1.4), (1.5, .1, 2.2), (1.3, .0, 3.4), (.5, -.1, 4.0)], [.35, .28, .18, .03], 7)
        return ico(1.3, 2).sc(1, .55, 1.5).jit(.03, 2).c(c) + t(0).mx().c(c) + ico(.55, 1).sc(1, .6, 1.4).at(0, .5, .6).c(d) + tube([(.8, .2, -.8), (2.0, .9, -1.6), (2.6, .4, -3)], [.35, .22, .03], 6).mx().c("violet") + sum(ico(.14, 0).at(1.15, .15, z) for z in (-.8, -.2, .4)).mx().c(d) + ico(.4, 1).sc(1, .7, .5).at(0, 0, -1.9).c(d)
    if k == 7:
        return sect([(-1.4, -.2, .35, .7), (.2, -.25, .4, .8, .5), (1.6, -.15, .1, .4), (2.6, -.08, 0, .1)], .25).c(c) + sect([(-.4, .3, .4, .4), (.1, .35, .7, .5, .3), (.9, .15, .3, .3)], .25).c("glass_blue") + (tube([(1.3, -.1, -1.8), (1.3, -.1, 0), (1.3, -.1, 2.0)], [.32, .36, .1], 8).c(c) + box(1.0, .08, .7).at(.8, -.1, -.6).c(d) + eng(.32).at(1.3, -.1, -1.8) + box(.06, .7, .6).at(1.3, .2, -1.5).c(d)).mx() + eng(.3).at(0, .08, -1.4)
    if k == 8:
        return lathe([(1.0, -.9), (1.15, -.7), (.75, .6), (.4, .95), (0, 1.0)], 12).c(c) + lathe([(1.0, -.9), (1.17, -.72), (1.1, -.4)], 12).c("charcoal") + (cyl(.22, .1, 9).rx(90).at(0, .1, .88)).rx(-18).rad(4).c("glass_blue") + pipe(.83, .75, .12, 12).at(0, .3, 0).c(d) + cyl(.25, .15, 8).at(0, .95, 0).c("gray")
    b = loft([[(-4.4, y, -9), (4.4, y, -9), (.15, y, 12), (-.15, y, 12)] for y in (-.1, .1)]).c(d) + loft([[(-4.4 * q, y, -9), (4.4 * q, y, -9), (.15, y * .3, 12 * q), (-.15, y * .3, 12 * q)] for q, y in ((.6, -1.0), (.98, -.1), (.98, .1), (.6, 1.0))]).c(c) + sect([(-8.6, .8, 2.0, 3.4), (-3, .7, 1.7, 2.4), (2.4, .4, .9, 1.0)], .1).c("gray") + box(1.6, 1.4, 1.2, .1).at(0, 1.9, -6.8).c(c) + box(3.0, .6, .9, .1).at(0, 3.2, -6.8).c(c) + box(2.6, .14, .1).at(0, 3.42, -6.32).c("glow_yellow") + ico(.35, 1).at(1.0, 4.0, -6.8).mx().c("gray")
    return b + eng(.7, 1).at(0, .1, -9) + eng(.55, 1).at(1.8, 0, -9).mx()


@model("station space modular floor wall", v={n: dict(k=i) for i, n in enumerate(("floor", "floor_grate", "wall", "wall_window", "wall_pipes", "door", "corner", "corridor", "corridor_end", "ceiling_light", "stairs", "railing", "airlock"))}, limit=3000)
def station(k):
    a, b, g = "lightgray", "darkgray", "glow_cyan"
    if k == 0:
        return box(2, .12, 2).c(b) + box(.92, .06, .92, .02).at(.5, .1, .5).mx().mz().c(a)
    if k == 1:
        return box(2, .12, .12).at(0, 0, .94).mz().c(b) + box(.12, .12, 2).at(.94, 0, 0).mx().c(b) + box(.04, .1, 1.8).cen(15, .125).c("gray") + box(1.8, .06, .04).cen(5, 0, 0, .4).c("gray") + box(1.8, .02, 1.8).at(0, -.2, 0).c("glow_orange")
    wall = box(2, 3, .2).c(b) + box(1.84, 1.0, .06, .02).at(0, .3, .1).c(a) + box(1.84, 1.1, .06, .02).at(0, 1.5, .1).c(a) + box(2, .07, .06).at(0, 1.36, .1).c(g) + box(2, .2, .34, .03).c("gray") + box(2, .2, .34, .03).at(0, 2.8, 0).c("gray")
    if k == 2:
        return wall
    if k == 3:
        return box(2, .9, .2).c(b) + box(2, .6, .2).at(0, 2.4, 0).c(b) + box(.25, 1.5, .2).at(.875, .9, 0).mx().c(b) + box(1.5, 1.5, .06).at(0, .9, 0).c("glass_blue") + box(1.84, .5, .06, .02).at(0, .3, .1).c(a) + box(2, .07, .06).at(0, .82, .1).c(g) + box(2, .2, .34, .03).c("gray") + box(2, .2, .34, .03).at(0, 2.8, 0).c("gray")
    if k == 4:
        return wall + (cyl(.09, 2, 8).at(0, -1, 0).rz(90).at(0, 2.3, .28).c("rust") + cyl(.06, 2, 8).at(0, -1, 0).rz(90).at(0, 2.08, .25).c("teal") + cyl(.07, 2.6, 8).at(.6, .2, .27).c("steel") + pipe(.12, .09, .08, 8).at(.6, 1.2, .27).c("gunmetal") + torus(.12, .02, 10, 5).rx(90).at(.6, 1.7, .4).c("red") + box(.4, .6, .16, .02).at(-.55, .7, .18).c("yellow"))
    fr = extrude([(-1, 0), (-1, 3), (1, 3), (1, 0), (.7, 0), (.7, 2.0), (.45, 2.35), (-.45, 2.35), (-.7, 2.0), (-.7, 0)], .36).c(b) + box(.06, 1.8, .4).at(.8, .3, 0).mx().c(g) + box(.8, .14, .4).at(0, 2.55, 0).c("glow_green")
    if k == 5:
        h = box(.7, 2.35, .1).at(.35, 0, 0).c(a) + box(.08, 1.6, .14).at(.1, .3, 0).c("orange") + box(.4, .3, .13).at(.4, 1.5, 0).c("glass_blue")
        return Obj(fr).node("door_l", h, (.35, 0, 0)).node("door_r", h.flip("x"), (-.35, 0, 0)).anim("open", {"door_l": [(0, (0, 0, 0), (0, 0, 0)), (.4, (0, 0, 0), (.65, 0, 0))], "door_r": [(0, (0, 0, 0), (0, 0, 0)), (.4, (0, 0, 0), (-.65, 0, 0))]})
    if k == 6:
        return box(.4, 3, .4, .05).c(b) + box(.08, 2.4, .08).at(.2, .3, .2).c(g) + box(.5, .2, .5, .03).c("gray") + box(.5, .2, .5, .03).at(0, 2.8, 0).c("gray")
    if k == 7:
        o = [(1.5 * math.sin(a), 1.4 + 1.5 * math.cos(a)) for a in np.linspace(math.pi / 8, math.tau + math.pi / 8, 9)[:-1]]
        i = [(x * .86, 1.4 + (y - 1.4) * .86) for x, y in o]
        s = lambda z0, z1, q=1: loft([[(x * q, 1.4 + (y - 1.4) * q, z) for x, y in p] for p, z in ((o, z0), (o, z1), (i, z1), (i, z0))], loop=True)
        return s(-1, 1).c(a) + s(-1, -.8, 1.05).c(b) + s(.8, 1, 1.05).c(b) + box(1.7, .1, 2).at(0, .22, 0).c(b) + box(.1, .06, 2).at(.7, .3, 0).mx().c(g) + box(.5, .06, 1.2).at(0, 2.58, 0).c("glow_white")
    if k == 8:
        o = [(1.5 * math.sin(a), 1.4 + 1.5 * math.cos(a)) for a in np.linspace(math.pi / 8, math.tau + math.pi / 8, 9)[:-1]]
        return extrude(o, .2).c(a) + extrude([(x * 1.05, 1.4 + (y - 1.4) * 1.05) for x, y in o], .1).c(b) + cyl(.7, .3, 16).rx(90).at(0, 1.4, -.1).c("gunmetal") + cyl(.55, .32, 16).rx(90).at(0, 1.4, -.1).c("glass_blue")
    if k == 9:
        return box(1.6, .1, .5, .02).at(0, -.1, 0).c(b) + box(1.4, .04, .3).at(0, -.13, 0).c("glow_white")
    if k == 10:
        return sum(box(1.7, .06, .32).at(0, .24 + i * .25, .9 - i * .3).c("gray") + box(1.7, .04, .03).at(0, .26 + i * .25, 1.05 - i * .3).c(g) for i in range(7)) + beam((.9, 0, 1.2), (.9, 1.85, -1.1), .08, .3).mx().c(b) + (rod((.9, 1.0, 1.1), (.9, 2.8, -1.0), .03, 6) + rod((.9, .1, 1.1), (.9, 1.0, 1.1), .03, 6) + rod((.9, 1.8, -1.0), (.9, 2.8, -1.0), .03, 6)).mx().c("yellow")
    if k == 11:
        return (box(.08, 1.05, .08).at(.96, 0, 0).mx() + box(2, .07, .1, .02).at(0, 1.05, 0)).c(b) + box(1.7, .7, .03).at(0, .2, 0).c("glass_blue") + box(2, .03, .11).at(0, 1.0, 0).c(g)
    r = pipe(1.4, 1.05, .5, 16).rx(90).at(0, 1.4, -.25)
    d = cyl(1.04, .2, 16).rx(90).at(0, 1.4, -.1).c(a) + sum(box(.12, 1.9, .24).at(0, -.95, 0).rz(a2).at(0, 1.4, 0) for a2 in (0, 60, 120)).c("gray") + cyl(.3, .34, 12).rx(90).at(0, 1.4, -.17).c("yellow") + cyl(.2, .36, 12).rx(90).at(0, 1.4, -.18).c("glass_blue")
    return Obj(r.c(b) + box(.16, .3, .56).at(0, 2.6, 0).c("glow_red") + box(1.6, .1, .8).c(b) + box(.5, 1.0, .5).at(1.1, 0, 0).mx().c(b)).node("door", d, (-1.05, 1.4, 0)).anim("open", {"door": [(0, (0, 0, 0)), (1, (0, -110, 0))]})


@model("scifi console computer prop space", v={n: dict(k=i) for i, n in enumerate(("desk", "terminal", "holotable", "server", "captain_chair", "wall_screen", "keypad", "camera"))}, limit=2500)
def console(k):
    if k == 0:
        m = extrude([(0, 0), (.6, 0), (.75, .75), (.35, 1.05), (.25, 1.6), (0, 1.6)], 1.8, .02).ry(-90).c("darkgray")
        return m + box(1.6, .02, .38).rx(37).at(0, .92, .55).c("screen") + box(1.5, .42, .02).rx(-10).at(0, 1.12, .32).c("glow_cyan") + sum(box(.08, .04, .06).rx(37).at(-.6 + i * .15, .87, .64).c(("glow_red", "glow_yellow", "glow_green")[i % 3]) for i in range(9)) + box(1.82, .08, .1).at(0, .05, .58).c("glow_blue")
    if k == 1:
        return box(.5, .06, .5, .02).c("gunmetal") + box(.12, .95, .12).c("darkgray") + (box(.6, .4, .06, .02).c("darkgray") + box(.52, .32, .07).at(0, .04, .0).c("screen") + box(.4, .03, .075).at(0, .27, 0).c("glow_green") + box(.3, .03, .075).at(-.05, .2, 0).c("glow_green") + box(.35, .03, .075).at(-.02, .13, 0).c("glow_green")).rx(-35).at(0, .95, .05)
    if k == 2:
        return lathe([(.9, 0), (.9, .1), (.5, .2), (.5, .7), (1.0, .85), (1.0, .95), (.85, .95), (.8, .9), (0, .9)], 12).c("darkgray") + torus(.93, .025, 24, 4).at(0, .96, 0).c("glow_cyan") + ico(.42, 1).at(0, 1.6, 0).c("glass_blue") + torus(.6, .012, 20, 4).rx(20).at(0, 1.6, 0).c("glow_cyan") + ico(.05, 0).at(.6, 1.6, 0).c("glow_orange") + cone(.7, .55, 12).rx(180).at(0, 1.45, 0).c("glass_blue")
    if k == 3:
        m = box(.8, 2.1, .9, .02).c("charcoal") + box(.68, .2, .04).rep(8, 0, .235, 0).at(0, .14, .45).c("darkgray")
        g = rng(2)
        return m + sum(box(.03, .03, .02).at(-.28 + i * .08, .22 + j * .235, .475).c(("glow_green", "glow_green", "glow_blue", "glow_red", "darkgray")[int(g.integers(5))]) for i in range(8) for j in range(8))
    if k == 4:
        return cyl(.45, .08, 10).c("gunmetal") + cyl(.1, .4, 8).at(0, .05, 0).c("gray") + box(.75, .16, .7, .05).at(0, .42, 0).c("maroon") + box(.75, .95, .16, .05).rx(-10).at(0, .5, -.32).c("maroon") + box(.4, .22, .14, .04).rx(-10).at(0, 1.4, -.46).c("maroon") + (box(.16, .08, .7, .03).at(.46, .72, .02) + box(.1, .3, .12).at(.46, .45, -.1)).mx().c("darkgray") + box(.12, .02, .25).at(.46, .8, .18).mx().c("glow_cyan")
    if k == 5:
        return box(2.4, 1.4, .1, .03).at(0, .8, .05).c("darkgray") + box(2.24, 1.24, .02).at(0, .88, .1).c("screen") + (torus(.4, .012, 18, 4) + torus(.25, .01, 16, 4)).rx(90).at(-.55, 1.5, .12).c("glow_cyan") + sum(box(.1, .15 + i * 37 % 5 * .13, .02).at(.15 + i * .15, 1.0, .11) for i in range(6)).c("glow_green") + text("WARN", .16, .02).at(.5, 1.9, .11).c("glow_red")
    if k == 6:
        return box(.3, .42, .06, .02).at(0, 0, .03).c("darkgray") + box(.2, .1, .02).at(0, .28, .06).c("glow_green") + box(.05, .04, .03).cen(3, .07).rep(3, 0, .065, 0).at(0, .05, .06).c("lightgray")
    return Obj(box(.12, .12, .05).at(0, 0, 0).c("darkgray") + rod((0, .06, .02), (0, .02, .18), .015, 5).c("gray")).node("head", (box(.11, .1, .26, .02).at(0, -.05, .24) + cyl(.045, .06, 9).rx(90).at(0, 0, .36)).c("lightgray") + cyl(.035, .01, 9).rx(90).at(0, 0, .42).c("black") + ico(.01, 0).at(.04, .04, .37).c("glow_red"), (0, 0, .18)).anim("scan", {"head": [(0, (0, -40, 0)), (3, (0, 40, 0)), (6, (0, -40, 0))]})


@model("scifi energy power prop space", v={n: dict(k=i) for i, n in enumerate(("cell", "reactor", "generator", "solar_panel", "battery", "teleporter", "force_field", "crate", "crate_open", "barrel_toxic", "fuel_tank", "canister", "pipe_valve", "vent"))}, limit=3000)
def tech(k):
    if k == 0:
        return cyl(.14, .06, 8).c("gunmetal") + cyl(.1, .3, 8).at(0, .05, 0).c("glow_cyan") + cyl(.14, .06, 8).at(0, .34, 0).c("gunmetal") + box(.03, .3, .03).at(.115, .05, 0).rad(4).c("gray")
    if k == 1:
        return cyl(1.4, .4, 12).c("darkgray") + cyl(1.4, .4, 12).at(0, 3.4, 0).c("darkgray") + cyl(.55, 3, 12).at(0, .4, 0).c("glow_blue") + sum(torus(.75, .07, 16, 6).at(0, .9 + i * .55, 0) for i in range(5)).c("steel") + box(.22, 3, .3).at(0, .4, 1.15).rad(6).c("gray") + cyl(.85, .15, 12).at(0, .4, 0).c("gunmetal") + tube([(1.2, .2, 0), (2.0, .2, 0), (2.0, 0, .0)], .14, 7).rad(3).c("rust")
    if k == 2:
        return box(2, 1.1, 1.1, .05).at(0, .15, 0).c("yellow") + box(1.8, .15, 1.2).c("charcoal") + cyl(.35, .5, 12).rx(90).at(-.4, .7, .4).c("gunmetal") + box(.6, .5, .04).at(.5, .55, .55).c("darkgray") + ico(.04, 0).cen(3, .15).at(.5, .9, .58).c("glow_green") + cyl(.08, .5, 7).at(.7, 1.2, -.3).c("gunmetal") + box(.06, .06, .8).cen(6, .1).at(-.4, 1.22, 0).c("charcoal")
    if k == 3:
        p = (box(3, .06, 1.6, .01).c("steel") + box(.55, .03, .74).cen(5, .59).at(0, .045, .39).mz().c("navy"))
        return cyl(.09, 1.3, 7).c("gray") + cyl(.4, .08, 8).c("gray") + p.rx(30).at(0, 1.3, 0)
    if k == 4:
        return box(1, 1.3, .6, .06).c("white") + box(.8, .14, .02).rep(5, 0, .19, 0).at(0, .2, .3).c("glow_green") + cyl(.08, .12, 7).at(.25, 1.28, 0).c("red") + cyl(.08, .12, 7).at(-.25, 1.28, 0).c("charcoal")
    if k == 5:
        return cyl(1.1, .16, 14).c("darkgray") + cyl(.9, .05, 14).at(0, .15, 0).c("glow_cyan") + sum(torus(.9, .02, 18, 4).at(0, y, 0) for y in (.7, 1.3, 1.9)).c("glow_blue") + cyl(1.0, .2, 14, .8).at(0, 2.6, 0).c("darkgray") + tube([(0, .1, -1.0), (0, 1.4, -1.35), (0, 2.7, -.9)], .12, 6).c("gray") + tube([(0, .1, -1.0), (0, 1.4, -1.35), (0, 2.7, -.9)], .12, 6).ry(120).c("gray") + tube([(0, .1, -1.0), (0, 1.4, -1.35), (0, 2.7, -.9)], .12, 6).ry(240).c("gray")
    if k == 6:
        return box(.25, 2.6, .4, .04).at(1.1, 0, 0).mx().c("darkgray") + box(.06, 2.2, .42).at(.99, .2, 0).mx().c("glow_blue") + box(1.95, 2.4, .02).at(0, .1, 0).c("glass_blue") + box(1.95, .02, .03).rep(6, 0, .42, 0).at(0, .25, 0).c("glow_cyan")
    if k in (7, 8):
        b = box(1.2, .75, .8, .06).c("gray") + box(.14, .8, .86, .03).at(.42, 0, 0).mx().c("darkgray") + box(.5, .06, .03).at(0, .4, .4).c("glow_cyan" if k == 7 else "glow_green")
        lid = box(1.2, .14, .8, .05).at(0, .75, 0).c("lightgray") + box(.14, .18, .86, .03).at(.42, .74, 0).mx().c("darkgray")
        if k == 8:
            return b + box(1.0, .02, .62).at(0, .752, 0).c("black") + lid.at(0, -.75, .4).rx(-80).at(0, .75, -.4) + (cyl(.08, .2, 8).at(-.25, .72, 0).cen(1).c("glow_orange") + cyl(.08, .2, 8).at(0, .72, .05).c("glow_orange") + cyl(.08, .2, 8).at(.22, .72, -.05).c("glow_orange"))
        return Obj(b).node("lid", lid, (0, .75, -.4)).anim("open", {"lid": [(0, (0, 0, 0)), (.5, (-85, 0, 0))]})
    if k == 9:
        return lathe([(.3, 0), (.32, .03), (.3, .06), (.3, .3), (.32, .33), (.3, .36), (.3, .6), (.32, .63), (.3, .66), (.3, .87), (.32, .9), (.28, .92), (0, .9)], 14).c("yellow") + extrude(ngon(3, .15, 0), .02).at(0, .45, .3).c("black") + pipe(.26, .0 + .1, .03, 9).at(.45, 0, .25).c("glow_green") + cyl(.3, .02, 9).at(.45, 0, .25).c("glow_green") + tube([(.1, .62, .29), (.13, .3, .31), (.2, .02, .33)], .04, 5).c("glow_green")
    if k == 10:
        return cyl(.7, 2.4, 14).rx(90).at(0, 1.05, -1.2).c("white") + (dome(.7, 14, 3, .35).rx(90).at(0, 1.05, 1.2)).mz().c("white") + pipe(.73, .68, .14, 14).rx(90).at(0, 1.05, -.8).c("red") + pipe(.73, .68, .14, 14).rx(90).at(0, 1.05, .66).c("red") + box(1.0, .6, .15).at(0, 0, .75).mz().c("darkgray") + cyl(.12, .2, 8).at(0, 1.7, 0).c("gray")
    if k == 11:
        return lathe([(.12, 0), (.14, .03), (.14, .5), (.1, .6), (.05, .62), (.05, .68)], 10).c("orange") + box(.12, .03, .03).at(0, .68, 0).c("gray") + pipe(.146, .13, .06, 10).at(0, .3, 0).c("white")
    if k == 12:
        return Obj(cyl(.14, 2, 9).at(0, -1, 0).rz(90).at(0, .6, 0).c("rust") + pipe(.19, .13, .08, 9).rz(90).cen(3, .9).at(.04, .6, 0).c("gunmetal") + cyl(.12, .3, 8).at(0, .65, 0).c("gunmetal") + box(.1, .5, .1).at(.8, 0, 0).mx().c("darkgray")).node("valve", (torus(.17, .022, 12, 5) + box(.32, .025, .03).at(0, -.012, 0) + box(.03, .025, .32).at(0, -.012, 0)).at(0, .98, 0).c("red"), (0, .98, 0))
    return box(1, .7, .12, .02).at(0, 0, 0).c("gray") + box(.84, .54, .02).at(0, .08, .06).c("black") + box(.84, .05, .06).rx(35).rep(6, 0, .09, 0).at(0, .1, .07).c("lightgray")


def limb(o, name, parts, pivot, parent=None):
    return o.node(name, parts, pivot, parent)


@model("robot character scifi", v={"helper": dict(k=0, c="white"), "helper_orange": dict(k=0, c="orange"), "guard": dict(k=1, c="slate"), "roller": dict(k=2, c="sky"), "drone": dict(k=3, c="lightgray"), "spider": dict(k=4, c="charcoal"), "retro": dict(k=5, c="teal"), "vacuum": dict(k=6, c="white"), "worker": dict(k=1, c="yellow")}, limit=4000)
def robot(k, c):
    if k == 0:
        o = Obj(ico(.3, 1).sc(1, 1.1, .9).at(0, .72, 0).c(c) + cyl(.3, .06, 12).at(0, .66, 0).sc(1, 1, .9).c("glow_cyan") + cone(.2, .3, 8).rx(180).at(0, .42, 0).c("gunmetal") + cyl(.1, .03, 8).at(0, .1, 0).c("glow_cyan"))
        o.node("head", ico(.24, 1).sc(1.15, .9, 1).at(0, 1.3, 0).c(c) + box(.36, .18, .1, .04).at(0, 1.2, .18).c("black") + ico(.04, 1).at(.08, 1.3, .23).mx().c("glow_cyan") + rod((0, 1.5, 0), (0, 1.68, 0), .012, 5).c("gray") + ico(.03, 0).at(0, 1.7, 0).c("glow_orange"), (0, 1.1, 0))
        for s, n in ((1, "l"), (-1, "r")):
            o.node(f"arm_{n}", (ico(.08, 1).at(s * .36, .9, 0) + tube([(s * .38, .88, 0), (s * .45, .65, .02), (s * .42, .45, .1)], [.05, .045, .06], 6)).c(c), (s * .34, .9, 0))
        return o.anim("idle", {"head": [(0, (0, 0, 0)), (1, (0, 25, 0)), (2, (0, 0, 0)), (3, (0, -25, 0)), (4, (0, 0, 0))], "arm_l": [(0, (0, 0, 0)), (2, (0, 0, 8)), (4, (0, 0, 0))], "arm_r": [(0, (0, 0, 0)), (2, (0, 0, -8)), (4, (0, 0, 0))]})
    if k == 1:
        o = Obj(box(.4, .2, .28, .04).at(0, .92, 0).c("gunmetal"))
        o.node("torso", box(.6, .55, .38, .08, 1.15).at(0, 1.12, 0).c(c) + box(.26, .16, .05, .02).at(0, 1.4, .2).c("glow_red") + box(.3, .3, .16, .03).at(0, 1.25, -.24).c("gunmetal"), (0, 1.1, 0))
        o.node("head", box(.26, .24, .28, .05).at(0, 1.74, 0).c(c) + box(.22, .06, .05).at(0, 1.85, .13).c("glow_red") + cyl(.07, .08, 7).at(0, 1.66, 0).c("gunmetal"), (0, 1.7, 0), "torso")
        for s, n in ((1, "l"), (-1, "r")):
            o.node(f"arm_{n}", (ico(.13, 1).at(s * .44, 1.58, 0) + box(.12, .34, .14, .02).at(s * .47, 1.22, 0)).c(c) + ico(.07, 1).at(s * .47, 1.2, 0).c("gunmetal"), (s * .42, 1.58, 0), "torso")
            o.node(f"forearm_{n}", box(.16, .34, .18, .03).at(s * .47, .84, .02).c(c) + box(.12, .12, .12, .02).at(s * .47, .72, .02).c("gunmetal"), (s * .47, 1.2, 0), f"arm_{n}")
            o.node(f"leg_{n}", box(.17, .4, .2, .03).at(s * .15, .5, 0).c(c) + ico(.09, 1).at(s * .15, .48, 0).c("gunmetal"), (s * .15, .92, 0))
            o.node(f"shin_{n}", box(.19, .36, .22, .03).at(s * .15, .1, 0).c(c) + box(.2, .1, .36, .02).at(s * .15, 0, .05).c("gunmetal"), (s * .15, .48, 0), f"leg_{n}")
        return walk(o)
    if k == 2:
        o = Obj(cyl(.22, .5, 10, .24).at(0, .32, 0).c(c) + pipe(.235, .2, .05, 10).at(0, .5, 0).c("white") + box(.16, .12, .03).at(0, .62, .21).c("glow_green"))
        o.node("wheel", torus(.16, .08, 14, 6).rz(90).at(0, .24, 0).c("rubber") + cyl(.1, .1, 8).at(0, -.05, 0).rz(90).at(0, .24, 0).c("gray"), (0, .24, 0)).node("head", dome(.24, 12, 4).at(0, .85, 0).c(c) + cyl(.24, .04, 12).at(0, .83, 0).c("gray") + cyl(.07, .06, 9).rx(90).at(.05, .95, .19).c("black") + cyl(.045, .07, 9).rx(90).at(.05, .95, .19).c("glow_blue"), (0, .85, 0))
        return o.anim("drive", {"wheel": [(i * .25, (90 * i, 0, 0)) for i in range(5)], "head": [(0, (0, 0, 0)), (.25, (0, 30, 0)), (.75, (0, -30, 0)), (1, (0, 0, 0))]})
    if k == 3:
        o = Obj(ico(.32, 1).c(c) + torus(.36, .05, 16, 5).c("gunmetal") + cyl(.14, .1, 10).rx(90).at(0, 0, .26).c("black") + cyl(.09, .12, 10).rx(90).at(0, 0, .26).c("glow_red") + rod((.1, .28, 0), (.16, .5, -.05), .01, 4).mx().c("gray") + (cyl(.04, .3, 7).rx(90).at(.2, -.25, .0)).mx().c("gunmetal"))
        return o.node("ring", box(.12, .03, .2).at(0, 0, .5).rad(4).c("gray") + torus(.5, .015, 20, 4).c("glow_cyan"), (0, 0, 0)).anim("hover", {"ring": [(i * .5, (0, 90 * i, 0)) for i in range(5)]})
    if k == 4:
        o = Obj(ico(.35, 1).sc(1, .55, 1.15).at(0, .55, 0).c(c) + sum(ico(r, 1).at(x, .6, .36) for r, x in ((.06, .08), (.06, -.08), (.035, .18), (.035, -.18))).c("glow_red") + cyl(.12, .1, 8).at(0, .7, -.05).c("gunmetal"))
        an = {}
        for i, a in enumerate((35, 75, 110, 145)):
            for s, n in ((1, "l"), (-1, "r")):
                q = tube([(0, .55, .25), (0, .95, .6), (0, .45, .95), (0, 0, 1.1)], [.05, .045, .035, .012], 5).ry(s * a).c("gunmetal")
                p = (math.sin(math.radians(s * a)) * .25, .55, math.cos(math.radians(a)) * .25)
                o.node(f"leg_{n}{i}", q, p)
                f = 1 if (i % 2 == 0) == (s > 0) else -1
                an[f"leg_{n}{i}"] = [(0, (0, 14 * f, 0)), (.2, (0, 0, -s * 14 if f > 0 else 0)), (.4, (0, -14 * f, 0)), (.6, (0, 0, -s * 14 if f < 0 else 0)), (.8, (0, 14 * f, 0))]
        return o.anim("walk", an)
    if k == 5:
        o = Obj(box(.55, .65, .4, .03).at(0, .55, 0).c(c) + box(.36, .26, .03).at(0, .78, .2).c("cream") + sum(cyl(.03, .02, 7).rx(90).at(-.1 + i * .1, .66, .2).c(q) for i, q in enumerate(("glow_red", "glow_yellow", "glow_green"))) + rod((-.06, .84, .22), (.05, .95, .22), .01, 4).c("red"))
        o.node("head", box(.38, .32, .32, .03).at(0, 1.26, 0).c(c) + cyl(.1, .1, 8).at(0, 1.18, 0).c("gray") + cyl(.06, .04, 9).rx(90).at(.09, 1.45, .15).mx().c("glow_yellow") + box(.22, .05, .02).at(0, 1.31, .16).c("black") + rod((0, 1.58, 0), (0, 1.78, 0), .012, 5).c("gray") + ico(.035, 1).at(0, 1.8, 0).c("red") + cyl(.05, .05, 7).rz(-90).at(.19, 1.42, 0).mx().c("gray"), (0, 1.2, 0))
        for s, n in ((1, "l"), (-1, "r")):
            o.node(f"arm_{n}", sum(torus(.055, .025, 8, 4).at(s * .36, 1.08 - i * .06, 0) for i in range(8)).c("gray") + torus(.05, .02, 8, 4, 250).rx(90).at(s * .36, .54, 0).c("red"), (s * .3, 1.1, 0))
            o.node(f"leg_{n}", sum(torus(.06, .028, 8, 4).at(s * .15, .5 - i * .065, 0) for i in range(6)).c("gray") + box(.2, .12, .32, .03).at(s * .15, 0, .04).c(c), (s * .15, .55, 0))
        return o.anim("walk", {"arm_l": swing(30), "arm_r": swing(-30), "leg_l": swing(-28), "leg_r": swing(28)})
    return cyl(.17, .08, 18, b=.01).c(c) + cyl(.1, .02, 14).at(0, .075, 0).c("charcoal") + box(.1, .03, .02).at(0, .03, .165).c("black") + ico(.01, 0).at(0, .1, 0).c("glow_green")


def swing(a, t=.4):
    return [(0, (a, 0, 0)), (t, (-a, 0, 0)), (2 * t, (a, 0, 0))]


def walk(o):
    """Walk and idle loops for anything with arm_/leg_/shin_/forearm_ parts."""
    o.anim("walk", {"leg_l": swing(28), "leg_r": swing(-28), "shin_r": [(0, (5, 0, 0)), (.4, (10, 0, 0)), (.6, (45, 0, 0)), (.8, (5, 0, 0))], "shin_l": [(0, (10, 0, 0)), (.2, (45, 0, 0)), (.4, (5, 0, 0)), (.8, (10, 0, 0))],
                    "arm_l": swing(-26), "arm_r": swing(26), "forearm_l": [(0, (-18, 0, 0)), (.8, (-18, 0, 0))], "forearm_r": [(0, (-18, 0, 0)), (.8, (-18, 0, 0))]})
    return o.anim("idle", {"torso": [(0, (0, 0, 0)), (1, (2, 0, 0)), (2, (0, 0, 0))], "arm_l": [(0, (0, 0, 3)), (1, (0, 0, 6)), (2, (0, 0, 3))], "arm_r": [(0, (0, 0, -3)), (1, (0, 0, -6)), (2, (0, 0, -3))]})


@model("mech robot vehicle war scifi", v={"walker": dict(k=0, c="olive"), "heavy": dict(k=1, c="red_dark"), "blue": dict(k=1, c="blue_dark")}, limit=5000)
def mech(k, c):
    o = Obj(box(1.1, .4, .8, .06).at(0, 2.6, 0).c("gunmetal"))
    if k == 0:
        o.node("torso", sect([(-1.1, 2.9, 4.1, 1.5), (.6, 2.9, 4.2, 1.7), (1.4, 3.1, 3.7, 1.2)], .12).c(c) + sect([(.7, 3.5, 4.12, 1.2, .9), (1.38, 3.4, 3.72, 1.0, .8)], .1).at(0, .05, .06).c("glass_amber") + box(.5, .7, 1.2, .06).at(1.2, 3.4, -.1).mx().c(c) + cyl(.09, .1, 7).rx(90).cen(2, .24).rep(2, 0, .25, 0).at(1.2, 3.62, .45).mx().c("black") + cyl(.12, 1.4, 8).rx(90).at(.55, 2.9, .6).mx().c("gunmetal"), (0, 2.9, 0))
    else:
        o.node("torso", box(2.0, 1.4, 1.3, .2, 1.15).at(0, 3.0, 0).c(c) + box(.7, .5, .3, .08).at(0, 3.7, .65).c("gunmetal") + box(.5, .14, .32).at(0, 3.9, .66).c("glow_yellow") + box(.7, .6, .6, .08).at(0, 4.4, 0).c(c) + box(.5, .12, .1).at(0, 4.65, .3).c("glow_cyan") + (cyl(.2, 1.0, 8).rx(-10).at(.6, 4.0, -.7)).mx().c("gunmetal"), (0, 3.0, 0))
        for s, n in ((1, "l"), (-1, "r")):
            o.node(f"arm_{n}", box(.8, .7, .9, .15).at(s * 1.55, 3.9, 0).c(c) + box(.4, .9, .45, .05).at(s * 1.55, 3.1, 0).c("gunmetal"), (s * 1.3, 4.2, 0), "torso")
            hand = box(.6, 1.1, .65, .1).at(s * 1.55, 2.1, .05).c(c) + (cyl(.2, 1.2, 8).rx(60).at(s * 1.55, 2.2, .1).c("gunmetal") + cyl(.13, .06, 8).rx(60).at(s * 1.55, 1.62, 1.12).c("glow_orange") if s > 0 else box(.5, .4, .5, .06).at(s * 1.55, 1.75, .1).c("gunmetal"))
            o.node(f"forearm_{n}", hand, (s * 1.55, 3.1, 0), f"arm_{n}")
    for s, n in ((1, "l"), (-1, "r")):
        o.node(f"leg_{n}", ico(.32, 1).at(s * .75, 2.7, 0).c("gunmetal") + beam((s * .75, 2.7, 0), (s * .85, 1.5, .35), .5, .55).c(c), (s * .75, 2.7, 0))
        o.node(f"shin_{n}", ico(.28, 1).at(s * .85, 1.5, .35).c("gunmetal") + beam((s * .85, 1.55, .35), (s * .85, .3, -.05), .55, .6).c(c) + box(.85, .3, 1.5, .08).at(s * .85, 0, .15).c("gunmetal"), (s * .85, 1.5, .35), f"leg_{n}")
    tr = {"leg_l": swing(22, .7), "leg_r": swing(-22, .7), "shin_r": [(0, (0, 0, 0)), (.7, (8, 0, 0)), (1.05, (32, 0, 0)), (1.4, (0, 0, 0))], "shin_l": [(0, (8, 0, 0)), (.35, (32, 0, 0)), (.7, (0, 0, 0)), (1.4, (8, 0, 0))]}
    if k:
        tr |= {"arm_l": swing(-12, .7), "arm_r": swing(12, .7)}
    return o.anim("walk", tr)


@model("turret weapon defense scifi tower", v={"laser": dict(k=0), "gatling": dict(k=1), "missile": dict(k=2), "tesla": dict(k=3), "flak": dict(k=4)}, limit=3000)
def turret(k):
    base = lathe([(.7, 0), (.65, .2), (.4, .35), (.35, .6)], 10).c("darkgray") + box(.12, .1, .3).at(0, 0, .72).rad(5).c("gunmetal")
    if k == 3:
        return base + cyl(.18, 1.6, 8, .1).at(0, .6, 0).c("gunmetal") + sum(torus(.3 - i * .04, .05, 12, 5).at(0, .8 + i * .28, 0) for i in range(4)).c("copper") + ico(.28, 1).at(0, 2.3, 0).c("glow_blue") + sum(tube([(0, 2.4, .2), (.1, 2.6, .5), (-.08, 2.5, .7), (.05, 2.75, .95)], .015, 3).ry(a) for a in (20, 140, 260)).c("glow_cyan")
    hd = {0: box(.6, .5, .9, .08).at(0, .7, 0).c("white") + (cyl(.09, 1.0, 8).rx(90).at(.17, .95, .4).c("gunmetal") + cyl(.06, .05, 8).rx(90).at(.17, .95, 1.38).c("glow_red")).mx() + box(.62, .08, .5).at(0, .88, 0).c("glow_red"),
          1: box(.5, .5, .8, .06).at(0, .7, -.05).c("olive") + cyl(.1, .1, 8).at(0, 0, 0).at(0, 1.2, -.2).c("gunmetal") + box(.3, .4, .5, .03).at(.4, .72, 0).c("moss"),
          2: box(.3, .6, .4).at(0, .6, 0).c("gunmetal") + (box(.5, .55, 1.1, .05).c("lightgray") + cyl(.09, .06, 8).rx(90).cen(2, .22).rep(2, 0, .22, 0).at(0, .17, .52).c("black") + cone(.08, .14, 7).rx(90).cen(2, .22).rep(2, 0, .22, 0).at(0, .17, .53).c("red")).rx(-20).at(.42, .85, 0).mx(),
          4: box(.7, .5, .8, .06).at(0, .65, 0).c("slate") + (cyl(.07, 1.6, 8).rx(90).at(.15, .8, .3).rx(-25) + cyl(.1, .2, 8).rx(90).at(.15, .8, 1.75).rx(-25)).at(0, .15, 0).mx().c("gunmetal")}[k]
    o = Obj(base).node("head", hd, (0, .6, 0)).anim("scan", {"head": [(0, (0, 0, 0)), (1.5, (0, 60, 0)), (4.5, (0, -60, 0)), (6, (0, 0, 0))]})
    if k == 1:
        o.node("barrels", (cyl(.035, 1.0, 6).rx(90).at(0, .08, 0).rz(0) + Mesh() + sum(cyl(.035, 1.0, 6).rx(90).at(0, .08, 0).rz(a) for a in (60, 120, 180, 240, 300)) + cyl(.12, .06, 10).rx(90).at(0, 0, .25) + cyl(.12, .06, 10).rx(90).at(0, 0, .8)).at(0, .95, .35).c("gunmetal"), (0, .95, .35), "head").anim("fire", {"barrels": [(i * .08, (0, 0, 90 * i)) for i in range(5)]})
    return o


@model("planet space sky background", v={"earth": dict(a="water", b="grass", k=1), "mars": dict(a="clay", b="brick", k=1), "gas": dict(a="sandstone", b="cream", k=2), "ringed": dict(a="wheat", b="amber", k=3), "ice": dict(a="ice", b="white", k=1), "lava": dict(a="charcoal", b="lava", k=1), "purple": dict(a="purple", b="violet", k=2), "moon": dict(a="lightgray", b="gray", k=1), "star": dict(a="glow_yellow", b="glow_orange", k=1), "black_hole": dict(a="black", b="glow_orange", k=4)}, pivot="center", limit=4000)
def planet(a, b, k):
    m = ico(2, 3).c(a)
    if k == 1:
        s = {"grass": 1, "brick": 5, "white": 9, "lava": 12, "gray": 7, "glow_orange": 4}.get(b, 3)
        f = lambda x, y, z: math.sin(x * 1.7 + s) + math.sin(y * 2.1 + s * 2) + math.sin(z * 1.9 + s * 3) + .5 * math.sin(x * 4 + z * 3) > .7
        m = m.cif(b, f)
        return m.cif("snow", lambda x, y, z: abs(y) > 1.75) if b == "grass" else m
    if k == 2:
        return ball(2, 24, 14).cif(b, lambda x, y, z: int((y + 2) * 3.1) % 2 == 0)
    if k == 3:
        return ball(1.6, 22, 12).c(a).cif(b, lambda x, y, z: int((y + 2) * 3.5) % 3 == 0) + (pipe(2.9, 2.1, .03, 40).c("sandstone") + pipe(3.5, 3.0, .03, 40).c("cream")).rx(18).rz(8)
    return ico(1.1, 2).c("black") + sum(pipe(r + .22, r, .03, 36).at(0, i * .01, 0).c(q) for i, (r, q) in enumerate(((1.35, "glow_white"), (1.6, "glow_yellow"), (1.85, "glow_orange"), (2.1, "glow_red"), (2.4, "red_dark")))).rx(12) + torus(1.2, .06, 30, 5).rx(90).c("glow_yellow")


@model("asteroid space rock", v={"small": dict(r=.6, s=1), "medium": dict(r=1.2, s=2), "large": dict(r=2.4, s=3), "ore": dict(r=1.2, s=4, o="glow_cyan"), "gold": dict(r=1.2, s=5, o="gold")}, pivot="center")
def asteroid(r, s, o=None):
    m = ico(r, 2).sc(1.2, .9, 1).jit(r * .09, s).c("cobble")
    m = m.map(lambda x, y, z: tuple(q * (1 + .16 * math.sin(x / r * 3 + s) * math.cos(z / r * 2.6 + s)) for q in (x, y, z))).cif("stone_dark", lambda x, y, z: math.sin(x / r * 4 + s) + math.cos(y / r * 5) > 1.1)
    return m + (m.stud(cyl(r * .1, r * .3, 5, .01).at(0, -r * .05, 0), 14, s).c(o) if o else Mesh())


@model("space exploration prop", v={n: dict(k=i) for i, n in enumerate(("rover", "satellite", "rocket", "launch_pad", "dome", "lander", "flag", "antenna", "cryopod", "telescope", "station_ring"))}, limit=5000)
def space(k):
    if k == 0:
        o = Obj(box(1.4, .35, 2.0, .05).at(0, .75, 0).c("white") + box(1.3, .04, 1.2).at(0, 1.1, -.35).c("navy") + rod((.4, 1.1, .8), (.4, 1.9, .8), .04, 6).c("gray") + box(.36, .2, .2, .03).at(.4, 1.85, .82).c("white") + cyl(.05, .05, 8).rx(90).at(.3, 1.95, .92).c("black") + cyl(.05, .05, 8).rx(90).at(.5, 1.95, .92).c("black") + lathe([(0, 0), (.25, .08), (.3, .14)], 9).rx(-20).at(-.4, 1.25, -.7).c("lightgray") + tube([(-.4, .9, 1.0), (-.4, 1.2, 1.5), (-.4, .6, 1.9)], .04, 5).c("gray"))
        for i, z in enumerate((.95, 0, -.95)):
            for s, n in ((1, "l"), (-1, "r")):
                o.body += rod((s * .5, .8, z * .6), (s * .85, .3, z), .04, 5).c("gray")
                o.node(f"wheel_{i}{n}", (pipe(.3, .22, .24, 10).at(0, -.12, 0).c("gunmetal") + cyl(.1, .26, 6).at(0, -.13, 0).c("gray") + box(.04, .05, .5).at(0, -.02, 0).rad(3).c("gray")).rz(90).at(s * .95, .3, z), (s * .95, .3, z))
        return o.anim("drive", {n[0]: [(i * .4, (90 * i, 0, 0)) for i in range(5)] for n in o.nodes})
    if k == 1:
        return box(.9, 1.2, .9, .05).c("gold") + (box(2.6, .05, .9).at(1.9, .55, 0).c("navy") + box(.04, .07, .9).at(.8, .54, 0).rep(5, .6).c("silver") + rod((.4, .57, 0), (.7, .57, 0), .04, 5).c("gray")).mx() + lathe([(0, 0), (.4, .1), (.55, .25), (.5, .26), (0, .06)], 12).at(0, 1.3, 0).c("white") + rod((0, 1.3, 0), (0, 1.75, 0), .02, 5).c("gray") + cone(.2, .25, 9).at(0, -.2, 0).c("gunmetal")
    if k == 2:
        return tube([(0, y, 0) for y in (1.4, 2, 5, 8, 9.6, 10.6, 11)], [.9, 1.1, 1.25, 1.1, .7, .25, .03], 14).c("white") + tube([(0, y, 0) for y in (8.6, 9.6, 10.6, 11.05)], [.98, .715, .27, .04], 14).sc(1.02, 1, 1.02).c("red") + (extrude([(1.0, 3.2), (2.3, 1.2), (2.3, 0), (1.0, 1.4)], .16, .03)).rad(4).c("red") + cyl(.38, .2, 12).rx(90).at(0, 6.8, 1.02).c("steel") + cyl(.28, .24, 12).rx(90).at(0, 6.8, 1.02).c("glass_blue") + cyl(.7, .7, 10, .45).at(0, .7, 0).c("gunmetal") + pipe(1.27, 1.2, .3, 14).at(0, 4.4, 0).c("red")
    if k == 3:
        return cyl(4, .4, 16).c("concrete") + pipe(3.4, 3.1, .42, 20).c("yellow") + box(1.4, .02, .4).at(0, .4, 0).c("white") + box(.4, .02, 2.2).at(.7, .4, 0).mx().c("white") + (box(.2, 12, .2).at(.8, 0, .8).mx().mz() + sum(beam((-.8, i * 1.5, .8), (.8, i * 1.5 + 1.5, .8), .1) + box(1.7, .12, .1).at(0, i * 1.5, .8) for i in range(8)).rad(4)).at(-4.6, 0, 0).c("red") + box(3, .3, .6).at(-2.8, 7, 0).c("gray") + box(3, .3, .6).at(-2.8, 3.6, 0).c("gray")
    if k == 4:
        d = dome(3, 14, 5)
        fr = sum(rod(d.v[f[a]], d.v[f[(a + 1) % 3]], .035, 4) for f in d.f[::2] for a in (0, 1) if d.v[f].min() > -9).c("white")
        return cyl(3.2, .3, 14).c("gray") + d.at(0, .3, 0).c("glass_blue") + fr.at(0, .3, 0) + cyl(2.9, .05, 14).at(0, .3, 0).c("grass") + box(1.4, 2.0, 1.4, .1).at(0, 0, 3.2).c("white") + box(.9, 1.6, .1).at(0, .2, 3.9).c("blue_dark") + (cyl(.1, .9, 5).c("bark") + ico(.55, 1).at(0, 1.2, 0).c("leaf")).at(-1.2, .3, -.6) + sum(ico(.25, 1).at(math.sin(i) * 1.7, .45, math.cos(i * 1.3) * 1.3).c("leaf_dark") for i in range(5))
    if k == 5:
        return cyl(1.1, .9, 8).at(0, .9, 0).c("gold") + box(1.5, 1.2, 1.4, .3).at(0, 1.8, 0).c("lightgray") + box(.4, .3, .06).rx(-20).at(.35, 2.4, .7).mx().c("black") + box(.6, .8, .06).at(0, 1.75, .72).c("gray") + (rod((0, 1.6, 1.0), (0, .1, 2.0), .06, 6) + rod((0, .95, 1.0), (0, .1, 2.0), .04, 5) + cyl(.32, .08, 10).at(0, 0, 2.0)).ry(45).rad(4).c("gold") + cone(.5, .6, 10).at(0, .35, 0).c("gunmetal") + (rod((0, .2, 1.4), (0, 1.7, .95), .03, 5).cen(2, .5)).c("gray") + lathe([(0, 0), (.3, .1), (.36, .18)], 9).rx(30).at(.5, 3.1, 0).c("white")
    if k == 6:
        return cyl(.025, 2.2, 6).c("silver") + box(1.2, .75, .02).at(.62, 1.4, 0).jit(.0, 1).c("blue") + extrude(star(5, .2, .08), .03).at(.62, 1.78, 0).c("white") + cyl(.12, .04, 8).c("gray")
    if k == 7:
        return box(1.6, .4, 1.6).c("concrete") + (beam((.6, .4, .6), (.12, 6, .12), .1)).mx().mz().c("red") + sum(box(1.2 - i * .2, .07, .07).at(0, 1.2 + i * 1.1, .55 - i * .1).rad(4) for i in range(5)).c("white") + lathe([(0, 0), (.6, .15), (.85, .4), (.8, .4), (0, .06)], 12).rx(70).at(0, 4.6, .4).c("white") + cyl(.04, 1.6, 5).at(0, 6, 0).c("gray") + ico(.1, 1).at(0, 7.6, 0).c("glow_red")
    if k == 8:
        return Obj(box(1.1, .5, 2.4, .1).c("lightgray") + box(.9, .06, 2.1).at(0, .48, 0).c("sky") + box(1.14, .08, 2.44).at(0, .3, 0).c("glow_cyan") + box(1.0, .7, .3, .06).at(0, .3, -1.2).c("gray") + box(.5, .3, .03).at(0, .65, -1.04).c("screen")).node("lid", extrude(arc2(.5, 0, 180, 8, 0, 0, .55) + [(-.5, 0), (.5, 0)], 2.1).at(0, .5, .02).c("glass_blue") + (extrude(arc2(.53, 0, 180, 8, 0, 0, .58) + arc2(.47, 180, 0, 8, 0, 0, .52), .08).cen(3, 0, 0, 1.0)).at(0, .5, .02).c("gray"), (0, .5, -1.05)).anim("open", {"lid": [(0, (0, 0, 0)), (1.2, (-65, 0, 0))]})
    if k == 9:
        return cyl(2, 1.6, 14).c("white") + box(.9, 1.4, .1).at(0, 0, 1.98).c("gray") + (dome(2.05, 14, 5).at(0, 1.6, 0).c("lightgray").cif("charcoal", lambda x, y, z: abs(x) < .35 and z > 0)) + (cyl(.45, 2.4, 10).c("white") + cyl(.5, .2, 10).at(0, 2.3, 0).c("gunmetal") + cyl(.4, .04, 10).at(0, 2.48, 0).c("glass_blue")).rx(50).at(0, 2.2, .3)
    return torus(6, .7, 24, 8).c("lightgray") + cyl(1.2, 3, 12).at(0, -1.5, 0).c("white") + (cyl(.3, 5, 8).rx(90).at(0, 0, 1)).rad(4).c("gray") + sum(box(.5, .3, .1).at(0, .1, 6.68).ry(a) for a in range(0, 360, 15)).c("glow_yellow") + cyl(.5, 1.2, 9).at(0, 1.4, 0).c("gunmetal") + (box(5, .06, 1.6).at(3.4, 3.2, 0).mx()).c("navy") + cyl(.1, 1.4, 6).at(0, 2.2, 0).c("gray")


@model("alien plant scifi", v={"tentacle": dict(k=0), "bulb": dict(k=1), "spore": dict(k=2), "egg": dict(k=3), "eye": dict(k=4), "coil": dict(k=5)})
def alien_plant(k):
    if k == 0:
        return sum(tube([(0, 0, .1), (.05, .5, .35), (.2, .9, .3), (.1, 1.3 + i % 3 * .15, .5), (-.1, 1.2 + i % 3 * .15, .75)], [.1, .08, .06, .04, .015], 6).ry(i * 60).c("purple" if i % 2 else "violet") for i in range(6))
    if k == 1:
        return sum((tube([(0, 0, 0), (.1, h * .5, 0), (0, h, 0)], .035, 5).c("teal") + ico(.17, 1).sc(1, 1.2, 1).at(0, h + .1, 0).c("glow_pink")).ry(i * 100).at(math.sin(i * 1.6) * .25, 0, math.cos(i * 1.6) * .25) for i, h in enumerate((1.2, .8, .95, .5)))
    if k == 2:
        return lathe([(.3, 0), (.15, .3), (.12, 1.0), (.5, 1.3), (.45, 1.4), (0, 1.25)], 9).c("teal") + sum(ico(.05, 0).at(math.sin(i * 2.4) * .35, 1.5 + i * .09, math.cos(i * 2.4) * .35) for i in range(9)).c("glow_green")
    if k == 3:
        return lathe([(.25, 0), (.42, .25), (.45, .5), (.3, .8), (.08, .95), (.0, .9)], 9).jit(.015, 1).c("olive") + (extrude([(0, 0), (.14, .12), (.05, .3), (-.05, .3), (-.14, .12)], .05).rx(-35).at(0, .82, .1)).rad(4).c("moss") + ico(.12, 1).at(0, .85, 0).c("glow_green") + tube([(.3, .05, 0), (.6, .03, .1), (.9, .02, -.05)], [.06, .04, .01], 5).rad(5).c("moss")
    if k == 4:
        return tube([(0, 0, 0), (.15, .5, 0), (0, 1.0, .1)], [.14, .07, .09], 7).c("maroon") + ico(.26, 2).at(0, 1.2, .1).c("white") + cyl(.13, .04, 10).rx(90).at(0, 1.2, .32).c("glow_green") + cyl(.05, .05, 8).rx(90).at(0, 1.2, .33).c("black") + tube([(0, 0, .1), (0, .12, .4), (0, 0, .7)], [.07, .05, .01], 5).rad(5).c("maroon")
    return sum(tube([(math.sin(j * .7) * (.3 - j * .015), .1 + j * .06, math.cos(j * .7) * (.3 - j * .015)) for j in range(18)], [.05 - j * .0022 for j in range(18)], 5).ry(i * 180).c(("cyan", "hotpink")[i]) for i in range(2)) + ico(.08, 1).at(0, 1.2, 0).c("glow_yellow")
