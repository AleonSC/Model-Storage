"""Post-apocalyptic and survival: ruins, shelters, scrap barricades, rusted wrecks, survival gear, crafting stations, supplies and radiation props."""
from font import text
from kit import *


def ruin_wall(w, h, seed, t=.25, holes=(), c="concrete"):
    """Wall with a jagged broken top; holes = (x, y, w, h) windows."""
    g = rng(seed)
    n = max(4, int(w / .4))
    m = Mesh()
    xs = np.linspace(-w / 2, w / 2, n + 1)
    ys = [h * float(g.uniform(.78, 1)) if g.random() < .7 else h * float(g.uniform(.5, .7)) for _ in range(n + 1)]
    for i in range(n):
        a, b = xs[i], xs[i + 1]
        cut = [(y, y + q) for x, y, ww, q in holes if x - ww / 2 < (a + b) / 2 < x + ww / 2]
        lo = 0
        for y0, y1 in sorted(cut):
            if y0 > lo:
                m += box(b - a, y0 - lo, t).at((a + b) / 2, lo, 0)
            lo = y1
        p, q = max(ys[i], lo + .06), max(ys[i + 1], lo + .06)
        m += extrude([(a, lo), (b, lo), (b, q), ((a + b) / 2, (p + q) / 2 + float(g.uniform(-.12, .12)) * (min(p, q) > lo + .3)), (a, p)], t)
    rb = sum(rod((float(x), h * .5, 0), (float(x) + float(g.uniform(-.1, .1)), h * .98, float(g.uniform(-.08, .08))), .012, 4) for x in g.uniform(-w / 2 + .1, w / 2 - .1, max(2, n // 2)))
    return m.c(c) + rb.c("rust")


def rubble(r, n, seed, c="concrete"):
    g = rng(seed)
    return sum(box(*(float(q) for q in g.uniform(.08, .38, 3) * r), .01).rx(float(g.uniform(-40, 40))).ry(float(g.uniform(0, 180))).at(math.sin(a) * q, float(g.uniform(0, .12)) * r, math.cos(a) * q).c(c if i % 4 else "brick") for i, (a, q) in enumerate(zip(g.uniform(0, math.tau, n), r * np.sqrt(g.uniform(0, 1, n)))))


def sheet(w, h, seed=0, c="rust"):
    """Corrugated metal panel."""
    n = int(w / .07)
    P = [(-w / 2 + w * i / n, .014 * (1 if i % 2 else -1)) for i in range(n + 1)]
    return extrude(P + [(x, y + .012) for x, y in P[::-1]], h).rx(-90).at(0, h / 2, 0).c(c)


@model("post apocalyptic ruin wasteland building", v={n: dict(k=i) for i, n in enumerate(("wall", "wall_window", "wall_corner", "house", "apartment", "store", "gas_station", "overpass", "tower_radio", "rubble_small", "rubble_big", "crater", "road_cracked", "shack", "shack_tall", "camp_gate", "watch_post", "bus_shelter", "container_home", "bunker_door", "vault_door", "silo_hatch", "fence_scrap", "fence_chain", "barbed_wire", "barricade_wood", "barricade_cars", "barricade_spikes", "sandbag_nest", "tent_survivor"))}, limit=9000)
def ruin(k):
    if k == 0:
        return ruin_wall(4, 2.8, 1) + rubble(.8, 14, 2).sc(1.6, 1, .8)
    if k == 1:
        return ruin_wall(4, 2.9, 3, .25, ((-.9, .9, .9, 1.0), (.9, .9, .9, 1.0))) + rubble(.7, 10, 4).at(.6, 0, .5)
    if k == 2:
        return ruin_wall(3, 2.8, 5).at(0, 0, -1.4) + ruin_wall(3, 2.4, 6, .25, ((0, .9, .9, 1.0),)).ry(90).at(-1.4, 0, 0) + rubble(1.0, 16, 7).at(-.3, 0, -.3)
    if k == 3:
        return box(5, .15, 5).c("concrete") + ruin_wall(5, 2.8, 8, .2, ((-1.3, .9, 1, 1),), "brick").at(0, .15, 2.4) + ruin_wall(5, 3.2, 9, .2, (), "brick").at(0, .15, -2.4) + ruin_wall(5, 2.9, 10, .2, ((.8, .9, 1, 1),), "brick").ry(90).at(-2.4, .15, 0) + ruin_wall(5, 1.8, 11, .2, (), "brick").ry(90).at(2.4, .15, 0) + beam((-2.4, 3.0, -1.2), (1.6, .2, .4), .18, .18).c("wood_dark") + beam((-2.4, 2.9, -.2), (2.0, 2.0, -2.0), .16, .16).c("wood_dark") + rubble(1.4, 24, 12, "brick").at(.6, .15, .2) + box(1.3, .7, .7, .05).jit(.03, 1).at(-1.4, .15, -1.4).c("olive")
    if k == 4:
        g = rng(3)
        m = Mesh()
        for f in range(4):
            h = 2.6
            w = 6 - (f == 3) * 2.4
            m += (box(w, .25, 5).at(-(6 - w) / 2, f * h, 0)).c("concrete") + sum(box(.35, h, .35).at(x, f * h, z) for x in (-2.7, 0, 2.7) for z in (-2.2, 2.2) if not (f >= 2 and x > 2)).c("concrete")
            m += ruin_wall(w, h, 20 + f, .15, ((-1.5, .9, 1.1, 1.2), (.2, .9, 1.1, 1.2), (1.9, .9, 1.1, 1.2)), "plaster").at(-(6 - w) / 2, f * h + .25, -2.4)
            if f < 3:
                m += ruin_wall(w * .55, h, 30 + f, .15, ((-.5, .9, .9, 1.2),), "plaster").at(-w * .2, f * h + .25, 2.4)
            m += ruin_wall(5, h, 40 + f, .15, ((-1, .9, 1.1, 1.2), (1, .9, 1.1, 1.2)), "plaster").ry(90).at(-2.92, f * h + .25, 0)
        return m + rubble(1.8, 34, 5).at(2.4, 0, 1.8) + rubble(.9, 9, 6).at(-1, 7.9, 0)
    if k == 5:
        return box(6, .15, 5).c("concrete") + ruin_wall(6, 3, 14).at(0, .15, -2.4) + (box(.2, 3, 5).at(2.9, .15, 0)).mx().c("plaster") + box(6.1, .8, .2).at(0, 2.6, 2.4).rz(3).c("red_dark") + text("MARKET", .5, .05).rz(3).at(-.1, 2.75, 2.5).c("cream") + box(6.2, .15, 3.2).rx(6).at(0, 3.1, -.6).c("darkgray") + (box(1.2, 1.4, .3).at(-1.5, .15, -.4) + box(1.2, .05, .7).at(-1.5, .6, -.4) + box(1.2, .05, .7).at(-1.5, 1.05, -.4)).c("gray") + box(1.2, 1.4, .3).rx(75).at(.8, .3, 0).c("gray") + rubble(1.0, 14, 5).at(1.4, .15, 1.4) + (box(.08, 2.4, .08).cen(4, 1.8)).at(0, .15, 2.4).c("charcoal") + extrude([(-.8, 0), (.8, 0), (.5, .5), (.1, .3), (-.4, .9), (-.8, .6)], .02).at(-1.8, .15, 2.4).c("glass")
    if k == 6:
        return box(8, .15, 6).c("asphalt") + (cyl(.18, 3.5, 9).at(-2, .15, 0) + cyl(.18, 3.5, 9).rz(-6).at(2, .15, 0)).c("white") + box(6, .45, 4).rz(-5).at(0, 3.55, 0).c("red_dark") + box(6.05, .18, 4.05).rz(-5).at(0, 3.68, 0).c("cream") + sum(box(.5, 1.5, .35, .03).rz(a).at(x, .3, 0).c("rust") + box(.4, .35, .37).rz(a).at(x, 1.2, 0).c("charcoal") + tube([(x + .25, 1.3, 0), (x + .4, .8, .2), (x + .42, .3, .3)], .025, 5).c("black") for x, a in ((-.7, 0), (.7, 9))) + box(3.4, .15, .9).at(0, .15, 0).c("concrete") + (cyl(.09, 4.6, 8).rz(8).at(3.4, .15, 2.2).c("rust") + (box(1.2, .8, .2).c("red_dark") + text("GAS", .4, .03).at(0, .2, .1).c("cream")).rz(18).at(2.8, 4.3, 2.2)) + rubble(.6, 8, 3).at(-3, .15, 2)
    if k == 7:
        return (box(5, .5, 6).at(0, 4, -2.5) + box(5, .4, 2.6).rx(28).at(0, 3.0, 1.6)).c("concrete") + (box(.15, .7, 6).at(2.4, 4.5, -2.5)).mx().c("lightgray") + box(4.6, .02, 6).at(0, 4.5, -2.5).c("asphalt") + sum(box(.12, .01, .9).at(0, 4.52, -4.8 + i * 1.6) for i in range(3)).c("yellow") + (box(.9, 4, .9).at(1.5, 0, -4) + box(4.4, .5, 1.1).at(0, 3.6, -4)).mx().c("concrete") + sum(rod((x, 4.15, .4), (x + .1, 3.95 + (i % 3) * .1, 1.1), .025, 4) for i, x in enumerate(np.linspace(-2.2, 2.2, 10))).c("rust") + rubble(2.2, 26, 9).at(0, 0, 2.8)
    if k == 8:
        tw = rod((.8, 0, .8), (.12, 9, .12), .06, 5).mx().mz()
        w = lambda y: .8 - y * .68 / 9
        for i in range(7):
            a, b = i * 1.25, (i + 1) * 1.25
            tw += (rod((-w(a), a, w(a)), (w(b), b, w(b)), .03, 3) + rod((-w(b), b, w(b)), (w(b), b, w(b)), .03, 3)).rad(4)
        return tw.c("rust") + cyl(.04, 1.8, 5).at(0, 9, 0).c("rust") + ico(.09, 0).at(0, 10.8, 0).c("glow_red") + (dome(.5, 12, 3, .16).rx(75).at(.2, 6.5, .5) + dome(.35, 12, 3, .12).rx(75).ry(120).at(.2, 7.6, -.2)).c("lightgray") + box(1.2, .8, .8).at(1.6, 0, 0).c("olive") + box(2.0, .15, 2.0).c("concrete")
    if k == 9:
        return rubble(.7, 16, 21)
    if k == 10:
        return rubble(1.7, 46, 22).map(lambda x, y, z: (x, y + .75 * max(0, 1 - math.hypot(x, z) / 1.7), z)) + ico(1.5, 1).sc(1.1, .35, 1).jit(.1, 2).map(lambda x, y, z: (x, max(0, y), z)).c("stone") + sum(rod((x, .3, z), (x + .3, 1.3 + x * .2, z - .2), .02, 4) for x, z in ((-.5, .2), (.1, -.4), (.6, .3), (-.2, .6))).c("rust") + beam((-1.4, .1, .4), (.9, 1.1, -.2), .2).c("steel")
    if k == 11:
        return ground(6, 6, 16, lambda x, z: (lambda q: .55 * math.exp(-((q - 1.9) / .45) ** 2) + .05 * math.sin(x * 5) * math.sin(z * 4) * (q < 2.6))(math.hypot(x, z)), .1).c("mud").cif("charcoal", lambda x, y, z: math.hypot(x, z) < 1.75) + ico(.12, 0).at(.2, .05, .1).c("glow_orange") + sum(rock(.22, i).at(math.sin(i * 1.7) * 2.3, .25, math.cos(i * 1.7) * 2.3) for i in range(7)).c("stone_dark")
    if k == 12:
        g = rng(5)
        m = Mesh()
        for i in range(4):
            for j in range(4):
                x, z = -1.5 + i, -1.5 + j
                m += box(.97, .1, .97).rx(float(g.uniform(-4, 4))).rz(float(g.uniform(-4, 4))).ry(float(g.uniform(-2, 2))).at(x, float(g.uniform(0, .07)), z)
        return box(4, .05, 4).c("dirt") + m.c("asphalt") + sum(box(.12, .012, .6).at(.0, .17, z) for z in (-1.4, .4, 1.5)).c("yellow") + sum(cone(.015, float(h), 3).at(float(x), .05, float(z)) for x, z, h in zip(g.choice([-1, 0, 1], 24) + g.uniform(-.03, .03, 24), g.uniform(-1.9, 1.9, 24), g.uniform(.2, .4, 24))).c("moss")
    if k in (13, 14):
        n = 1 if k == 13 else 2
        f = lambda y, s: (sheet(2.8, 2.1).at(0, y, -1.2) + sheet(2.4, 2.1, 0, "steel").ry(90).at(1.4, y, 0) + sheet(2.4, 2.1).ry(90).at(-1.4, y, 0) + sheet(1.7, 2.1, 0, "teal").at(-.55, y, 1.2) + (box(.1, 2.2, .1).at(1.4, y, 1.2)).mx().mz().c("wood_dark") + box(.95, .7, .05).rz(4).at(-.7, y + .9, 1.24).c("wood") + (box(1.3, 2.0, .03).at(.95, y, 1.18).sc(.7, 1, 1)).c("maroon"))
        m = sum(f(i * 2.25, i) for i in range(n))
        rf = sheet(3.3, 3.0, 0, "rust").rx(-83).at(0, n * 2.25 - .15, 1.5)
        if n == 2:
            m += box(3.0, .12, 3.4).at(0, 2.12, .4).c("wood_dark") + (box(.05, .7, .05).cen(6, .56)).at(0, 2.2, 2.0).c("wood_dark") + box(2.9, .06, .06).at(0, 2.9, 2.0).c("wood_dark") + (rod((1.75, 0, 2.2), (1.75, 2.9, 1.9), .03, 4) + rod((2.15, 0, 2.2), (2.15, 2.9, 1.9), .03, 4)).c("wood") + sum(box(.44, .04, .05).at(1.95, .3 + i * .33, 2.18 - i * .034) for i in range(8)).c("wood")
        return m + rf + cyl(.1, 1.0, 8).at(.9, n * 2.25, -.6).c("charcoal") + cone(.16, .12, 8).at(.9, n * 2.25 + 1.0, -.6).c("charcoal") + (pipe(.3, .15, .22, 12).c("rubber")).at(-.6, n * 2.25 + .05, .2) + cyl(.28, .85, 12).at(-1.9, 0, .5).c("blue_dark")
    if k == 15:
        lf = lambda s: sheet(1.8, 2.6, 0, "rust" if s > 0 else "steel").at(.92 * s, .1, 0) + (box(1.8, .12, .1).at(.92 * s, .3, .08) + box(1.8, .12, .1).at(.92 * s, 2.2, .08)).c("wood_dark") + (cone(.05, .3, 5).at(.92 * s, 2.7, 0).cen(5, .38)).c("steel")
        return Obj((box(.4, 4, .4).at(2.1, 0, 0).c("wood_dark") + sum(torus(.32, .13, 12, 6).at(2.1, .15 + i * .27, 0) for i in range(4)).c("rubber")).mx() + box(4.8, .3, .3).at(0, 3.7, 0).c("wood_dark") + box(2.6, .7, .06).rz(-2).at(0, 3.55, .2).c("wood") + text("HAVEN", .42, .03).rz(-2).at(0, 3.7, .24).c("white")).node("gate_l", lf(1), (1.85, 0, 0)).node("gate_r", lf(-1), (-1.85, 0, 0)).anim("open", {"gate_l": [(0, (0, 0, 0)), (1.5, (0, 95, 0))], "gate_r": [(0, (0, 0, 0)), (1.5, (0, -95, 0))]})
    if k == 16:
        return (rod((1.0, 0, 1.0), (.85, 3.0, .85), .08, 6)).mx().mz().c("wood_dark") + (rod((-.98, .3, .98), (.86, 2.8, .88), .05, 5)).rad(4).c("wood") + box(2.2, .12, 2.2).at(0, 3.0, 0).c("wood") + sheet(2.1, .9).at(0, 3.1, 1.05) + sheet(2.1, .9, 0, "steel").at(0, 3.1, -1.05) + (sheet(2.1, .9, 0, "olive").ry(90).at(1.05, 3.1, 0)).mx() + (box(.08, 2.0, .08).at(1.0, 3.1, 1.0)).mx().mz().c("wood_dark") + sheet(2.6, 2.6).rx(-84).at(0, 5.0, 1.3) + (cyl(.16, .3, 10).rx(100).at(0, 4.3, 1.1).c("charcoal") + cyl(.14, .02, 10).rx(100).at(0, 4.25, 1.4).c("glow_yellow")) + (rod((.2, 0, -1.4), (.2, 3.1, -1.15), .03, 4)).mx().c("wood") + sum(box(.44, .04, .05).at(0, .3 + i * .33, -1.38 + i * .027) for i in range(9)).c("wood")
    if k == 17:
        return box(3.2, .12, 1.6).c("concrete") + (box(.08, 2.4, .08).at(1.5, .1, .65)).mx().mz().c("rust") + box(3.3, .1, 1.7).rz(4).at(0, 2.5, 0).c("darkgray") + box(2.9, 1.0, .03).at(0, 1.3, -.65).c("glass") + box(1.8, .06, .4).at(-.3, .5, -.35).c("wood_dark") + (box(.06, .4, .35).at(-.3, .1, -.35)).cen(2, 1.5).c("rust") + extrude([(0, 0), (.5, 0), (.4, .7), (.1, .4)], .02).at(.4, .12, -.55).c("glass") + box(.75, 1.3, .08).rz(8).at(1.4, .6, .5).ry(0).c("red_dark") + rubble(.4, 6, 2).at(-1, .1, .4)
    if k == 18:
        return box(2.4, 2.5, 6, .02).c("teal") + (box(.03, 2.3, .12).cen(14, 0, 0, .42).at(1.21, .1, 0)).mx().c("teal").cif("rust", lambda x, y, z: z > 1.4) + (box(.12, 2.5, .12).at(1.17, 0, 2.97)).mx().mz().c("rust") + box(.9, 2.0, .06).at(-.5, .05, 3.0).c("rust") + box(.7, .6, .05).at(.6, 1.2, 3.0).c("glass_amber") + box(.8, .06, .3).at(.6, 1.1, 3.1).c("wood") + beam((0, 2.5, 3.0), (0, 2.2, 4.6), 2.4, .05).c("olive") + (cyl(.04, 2.2, 6).at(1.1, 0, 4.5)).mx().c("wood_dark") + box(1.4, .06, 1.0).rx(-20).at(0, 2.75, -1.2).c("navy") + (box(.02, .07, 1.0).cen(5, .28)).rx(-20).at(0, 2.75, -1.2).c("silver") + (pipe(.32, .16, .22, 12).at(-.6, 2.5, 1.2) + pipe(.32, .16, .22, 12).at(-.6, 2.72, 1.2)).c("rubber") + cyl(.3, .9, 12).at(1.6, 0, 3.6).c("rust")
    if k == 19:
        return Obj(ico(3, 2).sc(1.1, .6, .9).at(0, 0, -1.2).map(lambda x, y, z: (x, max(0, y), min(z, .6))).c("moss") + box(3.2, 2.8, 1.2, .05).at(0, 0, .2).c("concrete") + box(1.8, 2.2, .1).at(0, .05, .78).c("black") + box(2.1, .25, .3).at(0, 2.3, .8).c("concrete") + (box(.3, .6, .02).rz(0).at(1.2, 1.4, .81).c("yellow"))).node("door", box(1.8, 2.2, .18, .03).at(0, .05, .85).c("olive") + torus(.28, .035, 14, 5).rx(90).at(.35, 1.15, 1.0).c("steel") + (rod((-.27, 0, 0), (.27, 0, 0), .02, 4) + rod((0, -.27, 0), (0, .27, 0), .02, 4)).at(.35, 1.15, 1.0).c("steel") + (box(.35, .15, .1).at(-.75, .4, .92) + box(.35, .15, .1).at(-.75, 1.7, .92)).c("iron") + text("07", .4, .02).at(-.3, 1.0, .94).c("yellow"), (-.9, 0, .85)).anim("open", {"door": [(0, (0, 0, 0)), (1.8, (0, -110, 0))]})
    if k == 20:
        g = extrude(gear(14, 1.35, 1.15), .35).at(0, 1.5, .35).c("steel") + pipe(.95, .8, .4, 20).rx(90).at(0, 1.5, .33).c("yellow") + cyl(.4, .45, 14).rx(90).at(0, 1.5, .3).c("gunmetal") + (box(.16, .5, .1).at(0, .42, 0)).rz(0).at(0, 1.5, .5).c("gunmetal") + text("13", .5, .04).at(0, 1.27, .755).c("yellow")
        return Obj(extrude([(-2, 0), (2, 0), (2, 3.3), (-2, 3.3)], .3).c("concrete").sc(1, 1, .5) + (box(.6, 3.3, .5).at(1.75, 0, 0)).mx().c("gunmetal") + box(4.1, .5, .5).at(0, 3.1, 0).c("gunmetal") + cyl(1.2, .02, 18).rx(90).at(0, 1.5, .08).c("black") + sum(box(.35, .5, .02).rz(30).at(-1.6 + i * .6, 3.12, .26) for i in range(6)).c("yellow")).node("door", g, (0, 1.5, .35)).anim("open", {"door": [(0, (0, 0, 0), (0, 0, 0)), (.8, (0, 0, 0), (0, 0, .6)), (2.4, (0, 0, -150), (2.9, 0, .6))]})
    if k == 21:
        return Obj(cyl(1.3, .35, 18, b=.05).c("concrete") + cyl(.95, .36, 18).c("black") + (box(.35, .02, .1).at(1.1, .35, 0)).rad(10).c("yellow") + (box(.06, .5, .06).at(.2, .35, -1.15)).mx().c("steel")).node("lid", cyl(1.0, .12, 18, b=.03).at(0, .38, 0).c("olive") + torus(.25, .04, 12, 5).at(0, .56, 0).c("red") + cyl(.05, .12, 7).at(0, .48, 0).c("steel") + (rod((-.24, .56, 0), (.24, .56, 0), .02, 4)).c("red") + box(.4, .1, .3).at(0, .4, -.95).c("iron"), (0, .45, -1.05)).anim("open", {"lid": [(0, (0, 0, 0)), (1.4, (-105, 0, 0))]})
    if k == 22:
        return sheet(1.0, 1.9).rz(2).at(-1.0, 0, 0) + sheet(.9, 1.6, 0, "steel").rz(-3).at(-.15, 0, .03) + box(.7, 1.7, .05).rz(4).at(.6, 0, 0).c("wood") + sheet(.8, 2.0, 0, "teal").at(1.15, 0, .02) + (box(3.1, .1, .08).rz(1).at(0, .5, -.06) + box(3.1, .1, .08).rz(-1).at(0, 1.3, -.06) + (box(.12, 2.1, .12).cen(3, 1.4)).at(0, 0, -.12)).c("wood_dark") + sum(torus(.09, .008, 8, 3).rz(90).ry(20).at(-1.5 + i * .13, 1.95, 0) for i in range(24)).c("steel")
    if k == 23:
        return (cyl(.04, 2.2, 7).at(1.45, 0, 0)).mx().c("steel") + (rod((-1.45, 2.15, 0), (1.45, 2.15, 0), .025, 5) + rod((-1.45, .08, 0), (1.45, .08, 0), .02, 5)).c("steel") + sum(rod((max(-1.45, x), .08 + max(0, -1.45 - x), 0), (min(1.45, x + 2.07), .08 + min(2.07, 1.45 - x), 0), .006, 3) for x in np.linspace(-3.3, 1.3, 22) if min(1.45, x + 2.07) > max(-1.45, x)).mx().c("silver") + (rod((1.45, 2.15, 0), (1.45, 2.5, .3), .02, 4)).mx().c("steel") + sum(rod((-1.45, 2.27 + i * .11, .1 + i * .095), (1.45, 2.27 + i * .11, .1 + i * .095), .006, 3) for i in range(3)).c("silver")
    if k == 24:
        return (rod((.3, 0, .3), (-.3, .8, -.3), .035, 5) + rod((-.3, 0, .3), (.3, .8, -.3), .035, 5)).ry(45).at(1.2, 0, 0).mx().c("wood_dark") + sum(torus(.25, .009, 12, 3).rz(90).ry(14 * (i % 2 * 2 - 1)).at(-1.15 + i * .105, .42, 0) for i in range(23)).c("steel") + sum((cone(.008, .06, 3).rx(90 * (i % 4))).at(-1.15 + i * .105, .42 + .25 * math.cos(i * 1.7), .25 * math.sin(i * 1.7)) for i in range(23)).c("silver")
    if k == 25:
        return sum(box(1.9, .16, .04).rz(a).at(0, y, .0 + i * .012) for i, (y, a) in enumerate(((.25, 4), (.55, -6), (.85, 3), (1.15, -3)))).c("wood") + (beam((.75, 0, -.5), (.75, 1.4, -.03), .1)).mx().c("wood_dark") + (box(.1, 1.5, .08).at(.75, 0, -.05)).mx().c("wood_dark") + sum(cone(.05, .55, 5).rx(60).at(-.75 + i * .3, .7, .05) for i in range(6)).c("wood_light")
    if k == 26:
        def wreck(c):
            b = sect([(-2.0, .35, .85, 1.6, 1.5), (-1.2, .3, .95, 1.7, 1.6), (1.1, .3, .9, 1.7, 1.6), (2.0, .35, .75, 1.6, 1.4)], .2).c(c) + sect([(-1.4, .9, .95, 1.4, 1.35), (-.8, .9, 1.4, 1.45, 1.15), (.3, .9, 1.4, 1.45, 1.15), (.95, .9, .95, 1.4, 1.35)], .2).c("glass_dark" if c != "rust" else "charcoal") + box(1.2, .05, 1.1).at(0, 1.38, -.25).c(c)
            return b + (cyl(.3, .2, 12).rz(-90).at(.72, .3, 1.25) + cyl(.3, .2, 12).rz(-90).at(.72, .3, -1.25)).mx().c("rubber")
        return wreck("rust").ry(82) + wreck("olive").rx(0).rz(12).ry(95).at(.1, 1.35, -.1) + wreck("maroon").rz(90).ry(5).at(3.0, .85, .2) + torus(.3, .12, 12, 6).at(-1.4, .12, 1.4).c("rubber") + torus(.3, .12, 12, 6).at(-1.4, .36, 1.4).c("rubber") + box(1.2, .8, .05).rx(-20).at(1.0, 0, 1.3).c("steel")
    if k == 27:
        return (rod((-1.2, .5, 0), (1.2, .5, 0), .07, 7)).c("wood_dark") + sum((rod((0, 0, .5), (0, 1.0, -.5), .045, 6) + cone(.045, .15, 6).rx(-45).at(0, 1.0, -.5)).ry(180 * (i % 2)).at(-1.0 + i * .285, 0, 0) for i in range(8)).c("wood") + sum(torus(.085, .015, 7, 4).rz(90).at(-1.0 + i * .285, .5, 0) for i in range(8)).c("wheat")
    if k == 28:
        bag = lambda: box(.5, .18, .28, .07).c("sand")
        m = Mesh()
        for r in range(4):
            for i in range(9):
                a = -100 + i * 25 + (r % 2) * 12
                if r < 3 or i % 2 == 0:
                    m += bag().at(0, r * .165, 1.15).ry(a)
        return m + (tube([(0, .75, 1.0), (0, .8, 1.9)], .035, 7).c("gunmetal") + box(.14, .18, .5).at(0, .7, .75).c("gunmetal") + (rod((0, .7, .9), (.25, 0, .6), .02, 4)).mx().c("gunmetal")) + box(.35, .22, .2, .01).at(-.45, 0, .5).c("olive")
    return extrude([(-1.3, 0), (1.3, 0), (0, 1.6)], 2.4).c("olive") + extrude([(-.6, 0), (.6, 0), (0, 1.2)], .03).at(0, 0, 1.2).c("charcoal") + extrude([(-1.33, -.02), (-1.2, -.02), (0, 1.45), (1.2, -.02), (1.33, -.02), (0, 1.66)], 2.5).at(0, .02, 0).c("moss") + (rod((0, 1.6, 1.2), (0, 0, 2.2), .008, 3)).mz().c("wheat") + box(.7, .08, 1.8, .03).at(.2, .01, .9).c("blue_dark") + box(.4, .1, .25, .04).at(.2, .08, .15).c("cream") + (box(.3, .5, .3, .06).c("red_dark") + box(.24, .18, .1, .03).at(0, .1, .18).c("red_dark")).at(-1.3, 0, 1.5)


@model("post apocalyptic survival gear supplies craft", v={n: dict(k=i) for i, n in enumerate(("barrel_toxic", "barrel_rust", "barrel_fire", "barrel_leak", "tire", "tire_pile", "scrap_pile", "scrap_metal", "pipe_pile", "car_battery", "jerry_can", "propane", "canned_food", "canned_beans", "can_open", "water_jug", "water_filter", "medkit", "bandage", "pills", "radio_hand", "geiger", "gas_mask_filter", "backpack", "bedroll_camp", "crowbar", "wrench_pipe", "bat_nails", "machete_scrap", "spear_scrap", "shield_scrap", "shield_sign", "axe_fire", "crossbow_scrap", "molotov", "pipe_bomb", "trap_spike_board", "workbench", "furnace", "campfire_barrel", "rain_collector", "solar_panel", "wind_turbine", "generator_scrap", "loot_crate", "airdrop", "duct_tape", "nails_box", "toolbox_red", "matches", "lighter", "map_folded", "sign_radiation", "sign_keep_out", "sign_biohazard", "skeleton_seated", "shopping_cart", "mushroom_mutant", "barrel_ooze", "teddy_dirty"))}, limit=5500)
def survival(k):
    drum = lambda c, c2=None: cyl(.29, .88, 16).c(c) + sum(torus(.292, .013, 16, 4).at(0, y, 0) for y in (.02, .3, .58, .86)).c(c2 or c) + cyl(.045, .02, 8).at(.16, .875, 0).c("charcoal")
    trefoil = lambda r, d=.01: sum(extrude([(math.sin(a) * q * r, math.cos(a) * q * r) for q, aa in ((.28, (.52, 0, -.52)), (1, (-.52, -.26, 0, .26, .52))) for a in aa], d).rz(b) for b in (60, 180, 300)) + extrude(ngon(10, r * .17), d)
    if k == 0:
        return drum("yellow", "charcoal") + box(.36, .3, .01).at(0, .3, .29).c("charcoal") + trefoil(.12).at(0, .45, .3).c("yellow")
    if k == 1:
        return drum("rust", "leather_dark")
    if k == 2:
        return drum("rust", "leather_dark") + cyl(.26, .01, 14).at(0, .875, 0).c("charcoal") + sum(cone(.1, h, 6).at(x, .85, z).c(c) for h, x, z, c in ((.5, 0, 0, "glow_orange"), (.35, .12, .05, "lava"), (.38, -.11, -.04, "glow_orange"), (.3, .02, .12, "glow_yellow"), (.28, -.05, -.13, "glow_red"))) + sum(ico(.025, 0).at(math.sin(i * 1.05) * .295, .25 + (i % 2) * .15, math.cos(i * 1.05) * .295) for i in range(6)).c("glow_orange")
    if k == 3:
        return drum("olive", "charcoal").rz(90).at(.44, .3, 0).ry(20) + slab([(math.cos(a) * r, math.sin(a) * r) for a, r in zip(np.linspace(math.tau, 0, 13)[:-1], (.5, .4, .52, .38, .55, .42, .5, .45, .36, .5, .4, .45))], .012).at(-.55, 0, .1).c("glow_green") + ico(.05, 1).sc(1, .5, 1).at(-.5, .01, .2).c("glow_green")
    ty = lambda: torus(.27, .1, 18, 7).c("rubber") + (box(.035, .16, .025).at(0, -.08, .355)).rad(20).c("charcoal")
    if k == 4:
        return ty().at(0, .1, 0)
    if k == 5:
        return ty().at(0, .1, 0) + ty().at(.03, .3, .02) + ty().at(-.02, .5, 0) + ty().at(.72, .1, .1) + ty().at(.7, .3, .12) + ty().rx(72).at(.3, .36, .6)
    if k in (6, 7):
        g = rng(4 + k)
        n = 26 if k == 6 else 6
        r = .75 if k == 6 else .22
        P = [(sheet(.5, .35, 0, "rust"), box(.4, .06, .06), cyl(.04, .5, 7), extrude(gear(9, .14, .1), .04), box(.35, .02, .28), pipe(.1, .07, .3, 8))[i % 6].c(("rust", "steel", "iron", "gray", "rust", "leather_dark")[(i * 5) % 6]).rx(float(g.uniform(-70, 70))).ry(float(g.uniform(0, 360))).at(math.sin(a) * q, .06 + max(0, .35 * (1 - q / r)) * (k == 6) + .05 * (i % 2), math.cos(a) * q) for i, (a, q) in enumerate(zip(g.uniform(0, math.tau, n), r * np.sqrt(g.uniform(0, 1, n))))]
        return sum(P) + (ico(.6, 1).sc(1, .45, 1).jit(.05, 1).map(lambda x, y, z: (x, max(0, y), z)).c("rust") if k == 6 else Mesh())
    if k == 8:
        return sum((pipe(.09, .07, 1.6, 10).at(0, -.8, 0).rx(90)).at(x, y, 0).c("rust" if i % 2 else "iron") for i, (x, y) in enumerate(((-.19, .09), (0, .09), (.19, .09), (-.095, .25), (.095, .25), (0, .41))))
    if k == 9:
        return box(.24, .16, .17, .008).c("charcoal") + box(.245, .03, .175, .006).at(0, .15, 0).c("red_dark") + (cyl(.018, .03, 8).at(.08, .18, .04)).c("silver") + cyl(.018, .03, 8).at(-.08, .18, .04).c("silver") + text("+", .03, .003).rx(-90).at(.08, .181, -.02).c("white") + extrude([(.01, .1), (.03, .1), (0, .02), (.01, .06), (-.02, .06), (-.005, .1)][::-1], .004).at(0, .02, .086).c("yellow")
    if k == 10:
        return extrude([(-.17, 0), (.17, 0), (.17, .38), (.1, .45), (-.1, .45), (-.17, .38)], .16, .012).c("red_dark") + beam((-.12, .08, .083), (.12, .34, .083), .03, .012).c("red_dark") + beam((.12, .08, .083), (-.12, .34, .083), .03, .012).c("red_dark") + (box(.16, .02, .03).at(0, .49, 0) + box(.02, .05, .03).at(.07, .44, 0) + box(.02, .05, .03).at(-.07, .44, 0)).c("red_dark") + cyl(.03, .05, 9).rz(-40).at(.14, .41, 0).c("yellow")
    if k == 11:
        return lathe([(.1, 0), (.16, .06), (.16, .34), (.12, .42), (0, .44)], 14).c("white") + pipe(.11, .1, .08, 12).at(0, .42, 0).c("white") + cyl(.03, .07, 8).at(0, .43, 0).c("brass") + cyl(.12, .03, 14).c("gray") + box(.1, .06, .005).at(0, .2, .16).c("red") + torus(.161, .005, 14, 3).at(0, .2, 0).c("lightgray")
    if k in (12, 13, 14):
        c = {12: "red", 13: "teal", 14: "silver"}[k]
        m = cyl(.038, .105, 14).c("silver") + (pipe(.0385, .036, .085, 14).at(0, .01, 0).c(c)) + torus(.0375, .002, 14, 3).at(0, .104, 0).c("silver")
        if k == 12:
            return m + wrap(text("SOUP", .02, .001), .0385).at(0, .045, 0).c("white")
        if k == 13:
            return m + wrap(text("BEANS", .018, .001), .0385).at(0, .045, 0).c("yellow")
        return pipe(.038, .035, .105, 14).c("silver") + cyl(.036, .06, 14).c("tomato") + cyl(.037, .002, 14).rx(-65).at(0, .12, -.05).c("silver") + sum(ico(.007, 0).at(math.sin(i * 2.4) * .02, .062, math.cos(i * 2.4) * .02) for i in range(7)).c("orange")
    if k == 15:
        return box(.24, .34, .17, .03).c("glass_blue") + box(.21, .24, .14, .02).at(0, .012, 0).c("water") + cyl(.03, .05, 10).at(-.06, .335, 0).c("white") + tube([(.0, .33, 0), (.02, .4, 0), (.09, .4, 0), (.11, .32, 0)], .012, 5).c("glass_blue")
    if k == 16:
        return cyl(.2, .4, 14).at(0, .35, 0).c("blue") + cyl(.205, .03, 14).at(0, .74, 0).c("white") + (rod((.16, .36, 0), (.24, 0, 0), .02, 5)).rad(4).c("wood") + cyl(.02, .08, 7).rx(90).at(0, .42, .18).c("brass") + lathe([(.05, 0), (.06, .11), (.055, .11), (.045, .01), (0, .01)], 10).at(0, .02, .26).c("silver") + cyl(.055, .02, 10).at(0, .08, .26).c("water") + sum(cyl(.202, .05, 14).at(0, .5 + i * .05, 0).c(c) for i, c in enumerate(("sand", "charcoal", "stone")))
    if k == 17:
        return box(.34, .2, .12, .015).c("white") + (box(.05, .13, .01) + box(.13, .05, .01).at(0, .04, 0)).at(0, .035, .06).c("red") + tube([(-.05, .2, 0), (-.045, .235, 0), (.045, .235, 0), (.05, .2, 0)], .01, 5).c("charcoal") + box(.345, .008, .125).at(0, .13, 0).c("gray") + (box(.03, .035, .015).at(.11, .115, .06)).mx().c("silver")
    if k == 18:
        return cyl(.035, .06, 14).at(0, -.03, 0).rx(90).at(0, .035, 0).c("cream") + (torus(.018, .002, 12, 3).rx(90) + torus(.027, .002, 12, 3).rx(90)).at(0, .035, .03).c("sand") + box(.13, .004, .058).at(.07, 0, 0).c("cream") + (box(.015, .0045, .004) + box(.004, .0045, .015)).at(.1, .0005, 0).c("red")
    if k == 19:
        return cyl(.022, .055, 12).c("glass_amber") + cyl(.024, .018, 12).at(0, .055, 0).c("white") + pipe(.0228, .021, .03, 12).at(0, .01, 0).c("cream") + (box(.004, .014, .003) + box(.014, .004, .003).at(0, .005, 0)).at(0, .018, .023).c("red") + sum(tube([(0, 0, -.006), (0, 0, .006)], .004, 6).ry(a).at(x, .004, z).c("white") for a, x, z in ((20, .04, .02), (80, .05, .0), (140, .035, -.02)))
    if k == 20:
        return box(.07, .17, .04, .006).c("olive") + cyl(.006, .17, 6).at(.022, .17, 0).c("black") + cyl(.01, .02, 7).at(-.018, .17, 0).c("charcoal") + (box(.04, .004, .005).rep(5, 0, .01, 0)).at(-.005, .035, .02).c("black") + box(.04, .025, .004).at(-.004, .11, .02).c("glow_green") + box(.012, .05, .02).at(-.038, .08, 0).c("black")
    if k == 21:
        return box(.2, .1, .11, .01).c("yellow") + tube([(-.07, .1, 0), (-.06, .15, 0), (.06, .15, 0), (.07, .1, 0)], .01, 5).c("black") + cyl(.035, .008, 14).at(-.04, .1, .0).rx(0).c("cream") + box(.002, .003, .028).at(-.04, .108, -.01).c("red") + cyl(.012, .015, 8).at(.05, .1, .025).c("black") + (cyl(.018, .16, 9).c("steel")).rx(78).at(.16, .02, .0) + tube(curve([(.1, .05, 0), (.15, .1, -.05), (.18, .04, -.04), (.16, .02, 0)]), .004, 4).c("black") + trefoil(.03, .004).at(.0, .05, .056).c("black")
    if k == 22:
        return cyl(.045, .05, 14).c("olive") + cyl(.04, .055, 14).c("charcoal") + (box(.004, .002, .06).cen(6, .011)).at(0, .054, 0).c("black") + cyl(.028, .02, 12).at(0, -.018, 0).c("gray") + pipe(.0458, .044, .014, 14).at(0, .018, 0).c("yellow")
    if k == 23:
        return box(.34, .48, .2, .05).c("olive") + box(.28, .2, .1, .03).at(0, .05, .13).c("moss") + box(.35, .12, .22, .04).at(0, .4, .01).c("moss") + (box(.05, .35, .03, .01).at(.1, .08, -.11)).mx().c("leather_dark") + cyl(.07, .4, 10).at(0, -.2, 0).rz(90).at(0, .56, 0).c("blue_dark") + (torus(.072, .008, 10, 3).rz(90).at(.12, .56, 0)).mx().c("leather") + (box(.02, .14, .012).at(.09, .35, .125)).mx().c("leather") + lathe([(.03, 0), (.035, .1), (.015, .13), (0, .13)], 9).at(.2, .08, .03).c("silver")
    if k == 24:
        return cyl(.11, .55, 12).at(0, -.275, 0).rz(90).at(0, .11, 0).c("moss") + (torus(.112, .012, 12, 4).rz(90).at(.15, .11, 0)).mx().c("leather") + cyl(.07, .56, 10).at(0, -.28, 0).rz(90).at(0, .11, 0).c("orange") + box(.45, .03, .3, .012).at(0, 0, .2).c("moss")
    if k == 25:
        return tube(curve([(0, 0, 0), (0, .5, 0), (.01, .58, 0), (.06, .61, 0), (.11, .57, 0)], 1), .012, 6).c("red") + box(.035, .06, .012).rz(18).at(-.005, -.05, 0).c("red") + extrude([(-.02, 0), (.02, 0), (.025, -.05), (.005, -.03), (-.0, -.03), (-.018, -.05)][::-1], .01).at(.11, .57, 0).c("steel")
    if k == 26:
        return box(.028, .3, .018, .004).c("red") + (box(.035, .1, .025, .004).at(.0, .28, 0) + box(.085, .025, .025, .004).at(.025, .37, 0) + box(.03, .045, .025, .003).at(.05, .3, 0)).c("steel") + cyl(.025, .025, 10).at(0, .275, 0).c("silver") + box(.02, .04, .024).at(.065, .335, 0).c("steel")
    if k == 27:
        return lathe([(.02, -.13), (.024, -.12), (.015, -.105), (.013, .05), (.018, .25), (.032, .5), (.034, .65), (.028, .7), (0, .705)], 12).c("wood") + sum((rod((0, 0, .02), (0, 0, .085), .004, 4) + cyl(.008, .004, 6).rx(90).at(0, 0, .083)).ry(i * 137).at(0, .4 + i * .021, 0) for i in range(13)).c("steel") + sum(torus(.0165, .0035, 8, 3).at(0, y, 0) for y in np.linspace(-.08, .06, 8)).c("cream")
    if k == 28:
        return box(.03, .14, .02, .005).c("wood_dark") + sum(torus(.0185, .004, 6, 3).at(0, y, 0) for y in (.02, .05, .08, .11)).c("cream") + extrude([(-.015, .13), (.018, .13), (.05, .3), (.045, .38), (.055, .44), (.02, .6), (-.02, .5), (-.012, .4), (-.02, .3)], .008).c("rust") + extrude([(.0, .42), (.035, .42), (.015, .57), (-.012, .5)], .0095).c("steel")
    if k == 29:
        return cyl(.016, 1.7, 7).at(0, -.8, 0).c("wood") + extrude([(-.035, .85), (0, .8), (.035, .85), (.03, 1.0), (0, 1.15), (-.03, .98)], .01).c("steel") + sum(torus(.02, .005, 7, 3).at(0, y, 0) for y in np.linspace(.72, .84, 6)).c("wheat") + extrude([(0, 0), (.16, -.04), (.1, -.1), (.17, -.16), (0, -.12)][::-1], .006).at(.012, .7, 0).c("red_dark")
    if k == 30:
        return (extrude([(-.28, .1), (.22, 0), (.3, .5), (.18, .85), (-.22, .8), (-.3, .45)], .02).c("rust") + extrude([(-.1, .1), (.25, .15), (.2, .5), (-.12, .48)], .03).at(0, 0, .005).c("steel") + box(.55, .05, .035).rz(20).at(0, .55, .005).c("iron") + (cyl(.014, .05, 6).rx(90)).at(0, 0, -.01).cen(4, .13).at(0, .3, 0).c("silver") + cone(.05, .16, 8).rx(90).at(-.05, .62, .01).c("steel") + tube([(-.08, .35, -.01), (-.08, .35, -.07), (.08, .35, -.07), (.08, .35, -.01)], .013, 5).c("leather")).at(0, -.42, 0)
    if k == 31:
        return (extrude(ngon(8, .4, math.pi / 8), .015).c("red") + extrude(ngon(8, .37, math.pi / 8), .017).c("white") + extrude(ngon(8, .35, math.pi / 8), .019).c("red") + text("STOP", .2, .006).at(0, -.1, .009).c("white") + tube([(-.08, 0, -.005), (-.08, 0, -.07), (.08, 0, -.07), (.08, 0, -.005)], .013, 5).c("leather") + beam((-.3, -.2, .012), (-.02, -.3, .012), .02, .01).c("rust"))
    if k == 32:
        return tube([(0, 0, 0), (.012, .3, 0), (-.005, .6, 0), (0, .82, 0)], .018, 7).c("red_dark") + box(.04, .1, .035).at(0, .7, 0).c("red") + extrude([(.015, .7), (.13, .65), (.15, .75), (.13, .84), (.015, .79)], .024).c("red").cif("steel", lambda x, y, z: x > .1) + cone(.022, .13, 4).rz(90).at(-.015, .75, 0).c("red") + torus(.02, .005, 7, 3).at(0, .05, 0).c("cream")
    if k == 33:
        return box(.04, .06, .7, .008).c("wood") + box(.035, .11, .14, .01).at(0, -.05, -.36).c("wood_dark") + extrude([(-.02, 0), (.02, 0), (.01, -.1), (-.025, -.1)][::-1], .03).ry(90).at(0, 0, -.12).c("wood_dark") + (tube([(0, .05, .32), (.16, .05, .28), (.3, .05, .16)], [.018, .015, .009], 5) + rod((.3, .05, .16), (0, .065, -.05), .003, 3)).mx().c("steel") + rod((0, .07, -.05), (0, .07, .42), .006, 5).c("wood_light") + cone(.012, .05, 4).rx(90).at(0, .07, .42).c("steel") + tube([(0, .06, -.02), (0, .1, -.02), (0, .1, -.15), (0, .06, -.15)], .01, 5).c("black") + torus(.045, .008, 8, 3).rx(90).ry(90).at(0, -.02, .0).c("cream")
    if k == 34:
        return lathe([(.036, 0), (.038, .01), (.038, .13), (.014, .19), (.013, .24), (.017, .25), (0, .25)], 12).c("glass_green") + cyl(.033, .1, 12).at(0, .006, 0).c("amber") + tube([(0, .24, 0), (.015, .29, 0), (.05, .28, .01), (.06, .22, .01)], [.012, .016, .014, .008], 5).c("cream") + cone(.025, .09, 6).at(.03, .28, 0).c("glow_orange")
    if k == 35:
        return cyl(.022, .16, 10).at(0, -.08, 0).rz(90).at(0, .025, 0).c("iron") + (cyl(.027, .025, 8).rz(-90).at(.07, .025, 0)).mx().c("rust") + tube([(.03, .045, 0), (.04, .08, 0), (.07, .1, .01)], .003, 4).c("wheat") + ico(.008, 0).at(.072, .102, .01).c("glow_orange") + (torus(.024, .004, 10, 3).rz(90).at(.02, .025, 0)).mx().c("charcoal")
    if k == 36:
        return box(1.2, .05, .22, .005).c("wood") + (cone(.012, .11, 5).at(0, .05, 0).cen(9, .13).cen(2, 0, 0, .1)).c("steel") + sum(cone(.012, .1, 5).rz(8).at(-.45 + i * .3, .05, 0) for i in range(4)).c("rust") + (box(.05, .055, .23).at(.5, 0, 0)).mx().c("iron")
    if k == 37:
        return box(1.7, .08, .75, .01).at(0, .82, 0).c("wood") + (box(.09, .82, .09).at(.75, 0, .3)).mx().mz().c("wood_dark") + box(1.5, .05, .6).at(0, .25, 0).c("wood_dark") + box(1.7, .8, .04).at(0, .9, -.36).c("wood_dark") + (survival(26).sc(.9).at(-.6, 1.1, -.32) + survival(25).sc(.7).at(-.35, 1.15, -.32) + survival(32).sc(.6).at(0, 1.05, -.32)) + (box(.14, .1, .12).at(.62, .9, .15).c("steel") + box(.14, .1, .06).at(.62, .98, .23).c("steel") + rod((.62, .95, .26), (.62, .95, .4), .012, 5).c("steel")) + survival(48).at(.35, .9, -.1) + survival(9).at(-.5, .3, 0) + survival(7).at(.3, .3, 0) + box(.3, .02, .22).ry(12).at(-.3, .9, .1).c("cream") + extrude(gear(10, .08, .06), .03).rx(-90).at(-.65, .92, .1).c("steel")
    if k == 38:
        return box(.9, 1.0, .8, .06).jit(.02, 3).c("stone") + box(.5, .4, .1).at(0, .15, .38).c("black") + sum(cone(.08, h, 5).at(x, .17, .38) for x, h in ((-.12, .22), (.02, .3), (.14, .2))).c("glow_orange") + box(.62, .08, .14).at(0, .56, .4).c("stone_dark") + cyl(.18, .9, 9, .15).at(0, .95, -.1).c("rust") + cone(.24, .15, 9).at(0, 1.95, -.1).c("rust") + (rod((.13, 1.8, -.1), (.2, 2.0, -.1), .012, 3)).mx().c("rust") + box(.8, .06, .4).at(0, .0, .6).c("stone_dark") + sum(ico(.05, 0).at(x, .08, .6) for x in (-.2, -.08, .1, .22)).c("charcoal")
    if k == 39:
        return survival(2) + (rod((.5, 0, .1), (.46, 1.2, 0), .02, 5) + rod((.42, 0, -.1), (.46, 1.2, 0), .02, 5)).mx().c("steel") + rod((-.55, 1.15, 0), (.55, 1.15, 0), .015, 5).c("steel") + tube([(-.12, 1.15, 0), (0, 1.13, 0), (.12, 1.16, 0)], [.03, .075, .03], 7).c("meat_cooked")
    if k == 40:
        return (rod((.75, 0, .75), (.75, 1.8, .75), .04, 5)).mx().mz().c("wood_dark") + lathe([(.12, 1.25), (1.05, 1.8), (1.05, 1.83), (.1, 1.29)], 4, True).ry(45).c("blue") + cyl(.28, .8, 14).c("blue_dark") + torus(.29, .02, 14, 4).at(0, .78, 0).c("blue_dark") + cyl(.26, .72, 14).at(0, .05, 0).c("water") + cyl(.02, .1, 6).rx(90).at(0, .12, .26).c("brass")
    if k == 41:
        return (box(1.6, .05, 1.0).c("navy") + (box(.012, .056, 1.0).cen(7, .23) + box(1.6, .056, .012).cen(5, 0, 0, .2)).c("silver") + (box(1.66, .07, .05).at(0, -.01, .5)).mz().c("steel") + (box(.05, .07, 1.0).at(.81, -.01, 0)).mx().c("steel")).rx(35).at(0, .55, 0) + (rod((.6, 0, -.35), (.6, .85, -.35), .03, 5) + rod((.6, 0, .35), (.6, .3, .35), .03, 5) + rod((.6, .02, -.35), (.6, .02, .35), .03, 5)).mx().c("rust") + tube([(.5, .5, -.2), (.7, .1, -.5), (1.0, .02, -.5)], .015, 4).c("black")
    if k == 42:
        bl = lambda: extrude([(-.04, .08), (.05, .08), (.1, .3), (.03, 1.1), (-.03, 1.1)], .025).ry(12)
        return Obj(cyl(.06, 3.6, 8, .045).c("rust") + (rod((0, 1.6, 0), (0, 0, .8), .015, 4)).rad(3).c("steel") + box(.12, .14, .5, .03).at(0, 3.55, -.05).c("olive") + extrude([(0, 0), (.5, -.05), (.6, .35), (.1, .1)], .02).ry(90).at(0, 3.6, -.3).c("red_dark") + box(.5, .1, .5).c("wood_dark") + survival(9).at(.35, 0, .1)).node("rotor", sum(bl().rz(a) for a in (0, 120, 240)).at(0, 3.62, .28).c("lightgray") + cone(.08, .14, 8).rx(90).at(0, 3.62, .22).c("rust"), (0, 3.62, .28)).anim("spin", {"rotor": [(i * .3, (0, 0, -90 * i)) for i in range(5)]})
    if k == 43:
        return box(1.0, .1, .6).at(0, .05, 0).c("wood_dark") + box(.45, .4, .42, .03).at(-.2, .15, 0).c("rust") + (box(.47, .02, .44).rep(5, 0, .06, 0)).at(-.2, .22, 0).c("iron") + cyl(.15, .3, 12).rz(-90).at(.05, .35, 0).c("copper") + survival(9).at(.36, .15, .16) + survival(10).sc(.8).at(.32, .15, -.14) + tube([(-.35, .5, -.1), (-.35, .75, -.1), (-.45, .85, -.1)], .03, 6).c("charcoal") + tube([(.1, .4, .1), (.3, .5, .15), (.32, .32, .18)], .01, 4).c("red") + extrude(gear(12, .13, .1), .04).ry(90).at(.37, .37, 0).c("steel") + (cyl(.1, .06, 10).rz(-90).at(.48, .1, .22)).mx().mz().c("rubber")
    if k == 44:
        return Obj(box(.9, .45, .55, .01).c("olive") + (box(.06, .46, .57).at(.3, 0, 0)).mx().c("moss") + (tube([(.46, .2, -.08), (.5, .2, -.08), (.5, .2, .08), (.46, .2, .08)], .012, 5)).mx().c("black") + text("SUPPLY", .1, .008).at(0, .15, .276).c("cream")).node("lid", box(.92, .1, .57, .01).at(0, .45, 0).c("moss") + (box(.06, .08, .02).at(.3, .42, .29)).mx().c("silver"), (0, .47, -.28)).anim("open", {"lid": [(0, (0, 0, 0)), (.5, (-105, 0, 0))]})
    if k == 45:
        return box(1.0, .8, 1.0, .02).c("wood") + (box(1.03, .08, .08).at(0, 0, .48) + box(1.03, .08, .08).at(0, .73, .48)).mz().c("wood_dark") + (box(.08, .8, .08).at(.48, 0, .48)).mx().mz().c("wood_dark") + (box(.5, .1, .012) + box(.1, .5, .012).at(0, -.2, 0)).at(0, .4, .505).c("red") + (box(1.02, .82, .06).at(0, 0, 0) + box(.06, .82, 1.02)).c("sand") + sum((lambda a: rod((math.sin(a) * .1, .85, math.cos(a) * .1), (math.sin(a) * 1.5, 2.8, math.cos(a) * 1.5), .008, 3))(a) for a in np.linspace(0, math.tau, 13)[:-1]).c("cream") + lathe([(1.55, 2.75), (1.45, 3.2), (1.05, 3.6), (.5, 3.8), (0, 3.85), (0, 3.8), (.5, 3.75), (1.02, 3.55), (1.42, 3.18), (1.52, 2.75)], 12).c("red").cif("white", lambda x, y, z: int((math.atan2(x, z) + math.pi) / math.tau * 12 - 1e-6) % 2 == 0)
    if k == 46:
        return pipe(.05, .035, .05, 18).c("silver") + pipe(.038, .032, .051, 18).c("cream") + extrude([(0, 0), (.05, 0), (.053, .006), (.047, .012), (.053, .02), (.047, .028), (.053, .036), (.047, .043), (.05, .05), (0, .05)], .002).ry(0).at(.0, 0, .05).c("silver")
    if k == 47:
        g = rng(2)
        return box(.09, .06, .06, .001).c("wood_light") + box(.08, .03, .061).at(0, .015, 0).c("red") + text("NAILS", .018, .001).at(0, .021, .0305).c("white") + sum((cyl(.0015, .035, 4) + cyl(.004, .0015, 6).at(0, .035, 0)).rz(90).ry(float(g.uniform(0, 360))).at(float(g.uniform(-.09, .09)), .004, .06 + float(g.uniform(-.01, .05))) for _ in range(12)).c("steel")
    if k == 48:
        return box(.36, .15, .17, .01).c("red") + box(.34, .05, .15, .02).at(0, .15, 0).c("red_dark") + tube([(-.09, .19, 0), (-.08, .24, 0), (.08, .24, 0), (.09, .19, 0)], .011, 5).c("black") + (box(.035, .05, .015).at(.11, .125, .085)).mx().c("silver")
    if k == 49:
        return box(.055, .014, .035, .001).c("red") + box(.05, .011, .034).at(.018, .0015, 0).c("cream") + sum((box(.002, .002, .03).at(0, 0, 0).c("wood_light") + box(.0032, .0032, .005).at(0, -.0005, .016).c("red_dark")).at(.026 + i * .004, .0125, 0) for i in range(4)) + (box(.002, .002, .04).c("wood_light") + ico(.003, 0).at(0, .001, .021).c("red_dark")).ry(60).at(-.01, 0, .045)
    if k == 50:
        return Obj(box(.036, .04, .012, .002).c("silver") + box(.03, .016, .01).at(0, .038, 0).c("steel") + cyl(.004, .01, 6).rx(90).at(.008, .046, .004).c("charcoal") + cone(.006, .025, 6).at(-.004, .052, 0).c("glow_orange")).node("lid", box(.036, .02, .012, .002).at(.0, .04, 0).rz(-110).at(.055, .06, 0).c("silver"), (.018, .04, 0))
    if k == 51:
        return sum(box(.075, .003, .2).rz(8 if i % 2 else -8).at(-.15 + i * .075, .006, 0).c("cream" if i % 2 else "sand") for i in range(5)) + tube([(-.16, .013, .05), (-.05, .012, -.03), (.06, .014, .03), (.13, .012, -.05)], .003, 3).c("red") + (box(.03, .003, .006).ry(45) + box(.03, .003, .006).ry(-45)).at(.13, .013, -.05).c("red") + box(.05, .002, .06).at(-.07, .012, .05).c("leaf") + box(.05, .002, .05).at(.07, .012, -.06).c("water")
    if k in (52, 53, 54):
        post = cyl(.03, 1.7, 6).rz(-4).c("rust")
        if k == 52:
            return post + (extrude([(-.36, -.2), (.36, -.2), (0, .42)], .02).c("black") + extrude([(-.33, -.18), (.33, -.18), (0, .38)], .024).c("yellow") + trefoil(.14, .03).at(0, .02, 0).c("black")).rz(-4).at(.1, 1.45, .035)
        if k == 53:
            return post + (box(.8, .5, .02).c("wood_light") + text("KEEP", .16, .01).at(0, .27, .01).c("red_dark") + text("OUT!", .16, .01).at(0, .06, .01).c("red_dark")).rz(3).at(.08, 1.15, .035)
        bz = sum((torus(.075, .018, 14, 4, arc=290).rx(90).rz(35).at(0, .085, 0)).rz(a) for a in (0, 120, 240)) + torus(.045, .008, 12, 4).rx(90)
        return post + (extrude(ngon(4, .42), .02).c("black") + extrude(ngon(4, .385), .024).c("orange") + bz.at(0, -.01, .012).c("black")).rz(-4).at(.1, 1.45, .035)
    if k == 55:
        b = lambda a, c, r=.02: rod(a, c, r, 5) + ico(r * 1.6, 0).at(*a) + ico(r * 1.6, 0).at(*c)
        sk = ico(.1, 1).sc(.95, .95, 1).at(0, .13, 0).c("bone") + box(.1, .07, .1, .015).at(0, .01, .03).c("bone") + (ico(.028, 1).sc(1, 1, .5).at(.038, .125, .088)).mx().c("black") + (box(.004, .03, .004).cen(4, .02)).at(0, .012, .08).c("black")
        return (b((0, .08, -.15), (0, .5, -.25), .022) + sum(torus(.12 - abs(i - 1) * .012, .011, 10, 4).sc(1, 1, .75).at(0, .28 + i * .07, -.2) for i in range(4)) + b((-.09, .07, -.12), (.09, .07, -.12), .03) + b((.13, .5, -.24), (.22, .28, -.15)) + b((.22, .28, -.15), (.17, .05, .05)) + b((-.13, .5, -.24), (-.24, .3, -.2)) + b((-.24, .3, -.2), (-.3, .04, -.05)) + b((-.13, .5, -.24), (.13, .5, -.24)) + b((.08, .07, -.1), (.12, .3, .2)) + b((.12, .3, .2), (.12, .03, .45)) + b((-.08, .07, -.1), (-.14, .05, .32)) + b((-.14, .05, .32), (-.16, .04, .7)) + ico(.045, 0).sc(.7, .6, 1.5).at(.12, .03, .5) + ico(.045, 0).sc(.7, 1.5, .6).at(-.16, .07, .74)).c("bone") + sk.rx(18).rz(14).at(.02, .53, -.22) + survival(23).sc(.8).at(-.5, 0, -.2) + box(.3, .02, .06).at(.2, .02, .1).ry(20).c("charcoal")
    if k == 56:
        bk = Mesh()
        T, B = [(-.28, .95, .5), (.28, .95, .5), (.28, 1.0, -.4), (-.28, 1.0, -.4)], [(-.2, .48, .35), (.2, .48, .35), (.23, .48, -.35), (-.23, .48, -.35)]
        L = lambda t: [tuple(np.array(b) * (1 - t) + np.array(a) * t) for a, b in zip(T, B)]
        for t in np.linspace(0, 1, 6):
            q = L(t)
            bk += sum(rod(q[i], q[(i + 1) % 4], .012 if t in (0, 1) else .005, 4) for i in range(4))
        for i in range(4):
            for u in np.linspace(0, 1, 7)[:-1]:
                f = lambda P: tuple(np.array(P[i]) * (1 - u) + np.array(P[(i + 1) % 4]) * u)
                bk += rod(f(B), f(T), .005, 3)
        bk += sum(rod((x, .48, .35), (x, .48, -.35), .005, 3) for x in np.linspace(-.18, .18, 7))
        return (bk + (rod((.2, .15, .42), (.22, .45, -.3), .014, 5) + rod((.22, .15, -.38), (.23, .5, -.36), .014, 5) + rod((.2, .15, .42), (.22, .15, -.38), .014, 5)).mx() + rod((-.27, 1.02, -.46), (.27, 1.02, -.46), .014, 5)).c("steel") + (cyl(.06, .03, 10).rz(-90).at(.19, .06, .4) + cyl(.06, .03, 10).rz(-90).at(.21, .06, -.36)).mx().c("rubber") + (rod((.2, .06, .4), (.2, .16, .4), .012, 4) + rod((.22, .06, -.36), (.22, .16, -.36), .012, 4)).mx().c("steel") + cyl(.02, .4, 8).at(0, -.2, 0).rz(90).at(0, 1.02, -.46).c("red")
    if k == 57:
        def ms(h, r, c):
            return lathe([(r * .3, 0), (r * .22, h * .5), (r * .25, h * .8), (0, h * .8)], 8).c("cream") + lathe([(r * .25, h * .72), (r, h * .7), (r * .9, h * .85), (r * .5, h), (0, h * 1.04)], 11).c(c) + sum(ico(r * .13, 1).sc(1, .6, 1).at(math.sin(a) * r * q, h * (1.03 - q * q * .22), math.cos(a) * r * q) for a, q in ((0, .7), (1.3, .6), (2.5, .75), (3.7, .6), (5, .75), (.5, .1))).c("glow_green")
        return ms(.8, .4, "purple") + ms(.45, .22, "teal").rz(-12).at(.35, 0, .15) + ms(.35, .18, "purple").rz(14).at(-.3, 0, .2) + ms(.22, .12, "teal").at(.1, 0, .4) + rock(.3, 1).sc(1.4, .3, 1.2).c("mud")
    if k == 58:
        return drum("charcoal", "glow_green") + trefoil(.14).at(0, .45, .29).c("glow_green") + cyl(.27, .02, 14).at(0, .875, 0).c("glow_green") + sum(tube([(math.sin(a) * .28, .89, math.cos(a) * .28), (math.sin(a) * .31, .85, math.cos(a) * .31), (math.sin(a) * .305, .85 - L, math.cos(a) * .305)], [.03, .035, .02], 5) for a, L in ((.9, .4), (1.4, .25), (2.8, .55), (4.4, .35), (5.4, .5))).c("glow_green") + cyl(.42, .015, 12).c("glow_green")
    b = ico(.1, 1).sc(1, 1.1, .9).at(0, .12, 0) + ico(.085, 1).at(0, .29, .01) + (ico(.045, 1).sc(1, .9, 1.7).at(.07, .04, .08) + ico(.035, 1).sc(1, 1.8, 1).rz(20).at(.11, .14, .02)).mx() + ico(.035, 1).sc(1, 1, .6).at(.065, .36, 0)
    return b.c("mud") + ico(.035, 1).sc(1.1, .9, .8).at(0, .275, .08).c("sand") + ico(.012, 0).at(0, .288, .108).c("black") + ico(.011, 0).at(.032, .31, .083).c("black") + (box(.03, .005, .004).rz(45) + box(.03, .005, .004).rz(-45)).at(-.032, .308, .088).c("black") + box(.05, .05, .01).rz(12).at(.03, .12, .085).c("maroon") + ico(.03, 0).at(-.065, .355, 0).c("cream") + sum(box(.02, .003, .003).at(-.03, .09 + i * .02, .09) for i in range(4)).c("black")
