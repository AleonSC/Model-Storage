"""Wild West: frontier town buildings, saloon and jail props, mining, railroad, cowboy gear and desert rocks."""
from font import text
from kit import *


def facade(w, h, d, c, trim="white", sign=None, porch=True, fh=1.2, door="wood", swing=False, wins=1, sc_="wood_dark"):
    """False-front frontier building; +Z is the street side."""
    b = box(w, h, d).c(c) + box(w + .03, .03, d + .03).cen(1).rep(int(h / .34), 0, .34, 0).at(0, .3, 0).c(c).ctop(trim if trim != "white" else "wood_light", 2)
    b += beam((0, h + .05, -d / 2 - .1), (0, h + .5, d / 2), w + .1, .1).c("wood_dark")
    b += box(w + .1, fh + .5, .14).at(0, h, d / 2 - .05).c(c) + box(w + .4, .14, .34).at(0, h + fh + .5, d / 2 - .03).c(trim) + box(w + .25, .08, .24).at(0, h + fh + .4, d / 2 - .03).c(trim)
    b += (box(.14, h + fh + .5, .2).at(w / 2, 0, d / 2)).mx().c(trim)
    if sign:
        L = min(1.0, (w - .7) / (len(sign) * .5))
        b += box(w - .4, .85, .08).at(0, h + .5, d / 2 + .06).c(sc_) + text(sign, .5 * L, .04).at(0, h + .92 - .25 * L, d / 2 + .1).c("cream")
    z = d / 2
    if porch:
        b += box(w + .2, .18, 1.5).at(0, 0, z + .75).c("wood") + (box(.04, .005, 1.5).cen(int(w / .3), .3)).at(0, .18, z + .75).c("wood_dark") + beam((0, h - .15, z), (0, h - .4, z + 1.55), w + .3, .08).c("wood_dark") + (box(.14, h - .55, .14).cen(3 if w > 5 else 2, (w - .1) / (2 if w > 5 else 1))).at(0, .18, z + 1.4).c(trim) + (rod((w / 2 - .3, h - .8, z + 1.4), (w / 2, h - .45, z + 1.4), .03, 4)).mx().c(trim)
    y = .18 if porch else 0
    if not swing:
        b += box(1.0, 2.05, .08).at(0, y, z + .01).c(door) + box(1.16, 2.15, .05).at(0, y, z).c(trim) + (box(.3, .6, .1).at(.22, y + 1.2, z + .01)).mx().c("glass_dark") + ico(.04, 0).at(.38, y + .95, z + .07).c("brass")
    else:
        b += box(1.4, 2.2, .05).at(0, y, z).c("black") + (box(.1, 2.25, .12).at(.72, y, z)).mx().c(trim) + box(1.54, .1, .12).at(0, y + 2.2, z).c(trim)
    win = lambda: box(.95, 1.15, .06).c(trim) + box(.8, 1.0, .08).at(0, .07, 0).c("glass_amber") + (box(.05, 1.0, .1).at(0, .07, 0) + box(.8, .05, .1).at(0, .55, 0)).c(trim)
    if wins:
        b += (win().at((w / 2 + .5) / 2 + .1, y + .8, z + .01)).mx()
    if h > 4.5:
        b += sum(win().at(x, 3.7, z + .01) for x in ((-w / 3, 0, w / 3)))
    return b


def batwing(z, y=.18):
    lf = lambda: box(.66, 1.0, .05, .01).c("wood") + sum(box(.5, .05, .07).rx(25).at(0, .12 + i * .13, 0) for i in range(6)).c("wood_dark") + box(.66, .08, .06).at(0, .95, 0).c("wood_dark")
    return lf().at(.34, y + .55, z), lf().at(-.34, y + .55, z)


@model("western wild west building town", v={n: dict(k=i) for i, n in enumerate(("saloon", "sheriff", "bank", "general_store", "hotel", "barber", "undertaker", "livery", "schoolhouse", "cabin", "train_station", "water_tower", "mine_entrance", "oil_derrick", "gallows", "ranch_gate", "corral", "stage_sign", "boardwalk", "jail_cell", "adobe", "fort_wall"))}, limit=9000)
def western_building(k):
    if k == 0:
        L, R = batwing(3.02)
        return Obj(facade(6.5, 5.2, 6, "wood", "cream", "SALOON", swing=True, sc_="red_dark") + (box(6.4, .06, .06).at(0, 5.6 - 1.55, 4.45) + box(.05, .6, .05).cen(20, .33).at(0, 3.5, 4.45)).c("cream")).node("door_l", L, (.68, 0, 3.02)).node("door_r", R, (-.68, 0, 3.02)).anim("swing", {"door_l": [(0, (0, 0, 0)), (.25, (0, -75, 0)), (.6, (0, 40, 0)), (.95, (0, -20, 0)), (1.25, (0, 8, 0)), (1.5, (0, 0, 0))], "door_r": [(0, (0, 0, 0)), (.25, (0, 75, 0)), (.6, (0, -40, 0)), (.95, (0, 20, 0)), (1.25, (0, -8, 0)), (1.5, (0, 0, 0))]})
    if k == 1:
        return facade(4.5, 3, 5, "wood_light", "wood_dark", "SHERIFF", sc_="navy") + extrude(star(5, .28, .12), .05).at(0, 4.75, 2.6).c("gold") + box(.04, .9, .8).at(2.25, 1.0, -1.2).c("black") + (cyl(.02, .9, 5).cen(5, 0, 0, .16)).at(2.29, 1.0, -1.2).c("iron")
    if k == 2:
        return facade(5, 3.6, 5.5, "brick", "cream", "BANK", porch=False, sc_="slate") + (cyl(.2, 2.6, 12, .17).at(1.1, .2, 3.3) + box(.5, .2, .5).at(1.1, 0, 3.3) + box(.5, .15, .5).at(1.1, 2.8, 3.3)).mx().c("marble") + box(3.2, .35, 1.0).at(0, 2.95, 3.2).c("cream") + gable(3.2, .7, 1.0).at(0, 3.3, 3.2).c("cream") + text("$", .45, .04).at(0, 3.36, 3.7).c("gold")
    if k == 3:
        return facade(6, 3.2, 5.5, "teal", "cream", "GENERAL STORE") + lathe([(.25, 0), (.32, .3), (.25, .6), (0, .6)], 12).at(2.2, .18, 3.5).c("wood") + lathe([(.25, 0), (.32, .3), (.25, .6), (0, .6)], 12).at(1.6, .18, 3.35).c("wood") + box(.8, .4, .5).at(-2.0, .18, 3.4).c("wood_light") + sum(ico(.09, 1).at(-2.25 + i * .17, .62, 3.4 + (i % 2) * .1) for i in range(4)).c("red") + ico(.25, 1).sc(1, 1.2, .8).at(-1.2, .45, 3.3).c("sand")
    if k == 4:
        return facade(6.5, 5.6, 6, "straw", "white", "HOTEL", sc_="maroon") + (box(6.6, .06, .06).at(0, 6.0 - 1.55, 4.4) + box(.05, .6, .05).cen(20, .33).at(0, 3.85, 4.4)).c("white")
    if k == 5:
        return facade(3.6, 3, 4.5, "white", "red", "BARBER", sc_="navy", wins=0) + (cyl(.09, .8, 10).at(1.3, 1.2, 2.45).c("white") + sum(tube([(1.3 + math.sin(a + p) * .092, 1.2 + a * .125, 2.45 + math.cos(a + p) * .092) for a in np.linspace(0, 6.28, 13)], .018, 4).c(c) for p, c in ((0, "red"), (3.14, "blue"))) + ico(.11, 1).at(1.3, 2.05, 2.45).c("gold") + cyl(.11, .06, 10).at(1.3, 1.15, 2.45).c("gold"))
    if k == 6:
        cf = extrude([(-.22, 0), (.22, 0), (.34, 1.4), (.2, 1.9), (-.2, 1.9), (-.34, 1.4)], .35)
        return facade(4, 3, 5, "gray", "black", "UNDERTAKER", sc_="black") + cf.rx(-8).at(1.4, .18, 2.75).c("wood") + (box(.05, .6, .02).at(0, .95, .18) + box(.3, .05, .02).at(0, 1.35, .18)).rx(-8).at(1.4, .18, 2.75).c("wood_dark")
    if k == 7:
        return facade(6, 3.8, 6.5, "red_dark", "white", "LIVERY", porch=False, wins=0) + box(3.0, 3.0, .1).at(0, 0, 3.25).c("black") + (box(1.45, 2.95, .1).c("wood") + (beam((-.65, .1, .06), (.65, 2.8, .06), .12, .06) + box(1.45, .12, .13) + box(1.45, .12, .13).at(0, 2.83, 0)).c("white")).ry(-65).at(1.85, 0, 3.9) + (box(1.45, 2.95, .1).c("wood") + (beam((.65, .1, .06), (-.65, 2.8, .06), .12, .06) + box(1.45, .12, .13) + box(1.45, .12, .13).at(0, 2.83, 0)).c("white")).ry(65).at(-1.85, 0, 3.9) + box(1.0, .5, .55, .04).at(-2.4, 0, 3.9).c("straw")
    if k == 8:
        return box(4, 2.8, 6).c("white") + gable(4, 1.5, 6).at(0, 2.8, 0).c("white") + roof(4, 1.5, 6, .12, .3).at(0, 2.8, 0).c("slate") + box(1.1, 1.5, 1.1).at(0, 3.9, 2.2).c("white") + (box(.6, .7, 1.12) + box(1.12, .7, .6)).at(0, 4.5, 2.2).c("black") + lathe([(.0, .28), (.06, .27), (.13, .1), (.17, 0), (0, 0)][::-1], 10).at(0, 4.7, 2.2).c("brass") + box(1.25, .1, 1.25).at(0, 4.4, 2.2).c("lightgray") + hip(1.1, 1.0, 1.1, .15, 0).at(0, 5.4, 2.2).c("slate") + box(1.2, 2.1, .1).at(0, .3, 3.0).c("red_dark") + box(1.6, .3, .9).at(0, 0, 3.4).c("wood") + (sum(box(.8, 1.3, .1).at(0, 1.0, 0).ry(90).at(2.0, 0, z) for z in (-1.8, 0, 1.8))).mx().c("glass_blue")
    if k == 9:
        lg = lambda L: cyl(.13, L, 7).at(0, -L / 2, 0).rz(90)
        w = sum(lg(4.4).at(0, .13 + i * .24, 1.6) + lg(4.4).at(0, .13 + i * .24, -1.6) + lg(3.6).ry(90).at(2.0, .25 + i * .24, 0) + lg(3.6).ry(90).at(-2.0, .25 + i * .24, 0) for i in range(9)).c("wood")
        return w + gable(4.0, 1.3, 3.2).ry(0).at(0, 2.2, 0).c("wood_dark") + roof(4.0, 1.3, 3.2, .14, .4).at(0, 2.2, 0).c("bark") + box(.95, 1.8, .1).at(-.5, 0, 1.75).c("wood_dark") + box(.7, .65, .1).at(1.0, .95, 1.74).c("wood_dark") + box(.55, .5, .12).at(1.0, 1.02, 1.74).c("glass_amber") + sum(rock(.32, i).at(-1.2 + .1 * (i % 2), .2 + i * .38, -1.75) for i in range(9)).c("stone") + (box(.3, .06, .02).at(0, 0, 0) + rod((-.2, 0, 0), (-.3, .2, 0), .02, 4)).at(-.5, 1.95, 1.8).c("bone")
    if k == 10:
        return box(9, .5, 5).c("wood") + box(5, 3, 3).at(-1.2, .5, -.6).c("amber") + hip(5.2, 1.4, 3.2, .8, 2.4).at(-1.2, 3.5, -.6).c("red_dark") + (box(1.0, 2.1, .1).at(-1.2, .5, .92).c("wood_dark") + (box(.9, 1.1, .1).at(1.5, 1.3, .92).c("cream") + box(.75, .95, .12).at(1.5, 1.37, .92).c("glass_amber")).mx().at(-1.2, 0, 0)) + (box(.14, 2.9, .14).cen(4, 2.8)).at(0, .5, 2.2).c("cream") + beam((0, 3.5, .7), (0, 3.3, 2.6), 9, .1).c("red_dark") + box(3, .5, .08).at(0, 3.0, 2.65).c("cream") + text("DEADWOOD", .28, .02).at(0, 3.1, 2.69).c("black") + cyl(.35, .06, 16).rx(90).at(2.4, 2.4, 2.0).c("cream") + (box(2.0, .06, .45).at(0, .45, 0) + box(2.0, .4, .05).at(0, .6, -.2) + box(.08, .45, .4).at(.85, 0, 0).mx()).at(2.9, .5, .6).c("wood_dark") + box(9, .25, .6).at(0, 0, 2.8).c("wood_dark")
    if k == 11:
        return (rod((1.1, 0, 1.1), (.9, 4, .9), .1, 7)).mx().mz().c("wood_dark") + sum(rod((-1.05, y, 1.05), (.95, y + 1.7, .95), .04, 5).rad(4) + rod((1.05, y, 1.05), (-.95, y + 1.7, .95), .04, 5).rad(4) for y in (.3, 2.1)).c("wood") + box(2.6, .15, 2.6).at(0, 3.95, 0).c("wood_dark") + cyl(1.25, 2.2, 16).at(0, 4.1, 0).c("wood") + sum(torus(1.26, .03, 16, 4).at(0, y, 0) for y in (4.3, 5.0, 5.7, 6.2)).c("iron") + cone(1.45, .8, 16).at(0, 6.3, 0).c("wood_dark") + tube([(0, 4.4, 1.2), (0, 4.4, 1.7), (0, 3.4, 2.0), (0, 2.9, 2.0)], .12, 8).c("iron") + (box(.04, 6.2, .04).at(.2, 0, -1.32)).mx().c("wood") + (box(.4, .04, .04).rep(18, 0, .33, 0)).at(0, .3, -1.32).c("wood")
    if k == 12:
        g = rng(2)
        return sum(rock(float(g.uniform(.9, 1.5)), i, .25, 1.0).at(x, y, z) for i, (x, y, z) in enumerate(((-2.1, 0, -.6), (2.1, 0, -.6), (-1.7, 1.4, -1), (1.7, 1.4, -1), (0, 2.5, -1), (-.9, 2.3, -1.4), (1, 2.4, -1.5), (0, 1.2, -2.4), (-2.3, .3, -1.8), (2.3, .3, -1.8)))).c("clay") + box(2.0, 2.2, 1.2).at(0, 0, -.35).c("black") + (box(.28, 2.4, .28).at(1.05, 0, .35)).mx().c("wood") + box(2.7, .3, .32).at(0, 2.35, .35).c("wood") + (beam((1.0, 1.9, .35), (.65, 2.35, .35), .15)).mx().c("wood_dark") + box(1.0, .4, .06).at(0, 2.75, .45).c("wood_light") + text("MINE", .24, .02).at(0, 2.83, .48).c("black") + (box(.07, .08, 3).at(.4, .06, 1.2)).mx().c("iron") + (box(1.2, .06, .18).cen(6, 0, 0, .5)).at(0, 0, 1.3).c("wood_dark") + lathe([(.06, 0), (.08, .12), (.05, .2)], 8).at(.8, 1.6, .55).c("glow_yellow")
    if k == 13:
        tw = (rod((1.4, 0, 1.4), (.35, 8, .35), .09, 6)).mx().mz()
        w = lambda y: 1.4 - y * 1.05 / 8
        for i in range(5):
            y0, y1 = i * 1.55, (i + 1) * 1.55
            tw += (rod((-w(y0), y0, w(y0)), (w(y1), y1, w(y1)), .045, 4) + rod((w(y0), y0, w(y0)), (-w(y1), y1, w(y1)), .045, 4) + rod((-w(y1), y1, w(y1)), (w(y1), y1, w(y1)), .05, 4)).rad(4)
        ar = lambda: beam((0, 1.6, -1.5), (0, 1.6, 1.5), .18, .22).c("wood_dark") + box(.24, .5, .4).at(0, 1.4, 1.5).c("iron") + box(.3, .5, .4).at(0, 1.3, -1.5).c("iron")
        return Obj(tw.c("wood") + box(1.0, .15, 1.0).at(0, 7.9, 0).c("wood_dark") + pipe(.4, .3, .15, 12).rx(90).at(0, 8.4, 0).c("iron") + cyl(.12, 1.0, 8).c("iron") + rod((0, 1.0, 0), (0, 8.3, 0), .03, 4).c("iron") + box(.3, 1.65, .3).at(2.6, 0, 0).c("wood_dark") + box(1.0, .1, 1.0).at(2.6, 0, 0).c("wood")).node("beam", ar().ry(90).at(2.6, 0, 0), (2.6, 1.6, 0)).anim("pump", {"beam": [(0, (0, 0, 12)), (1, (0, 0, -12)), (2, (0, 0, 12))]})
    if k == 14:
        return box(3, .15, 2.4).at(0, 1.6, 0).c("wood") + (box(.18, 1.6, .18).at(1.35, 0, 1.05)).mx().mz().c("wood_dark") + sum(beam((-1.35, .1, z), (1.35, 1.5, z), .1, .08) for z in (1.05, -1.05)).c("wood_dark") + box(.2, 3.0, .2).at(-1.1, 1.7, -.5).c("wood_dark") + box(2.0, .2, .2).at(-.2, 4.6, -.5).c("wood_dark") + beam((-1.1, 4.0, -.5), (-.5, 4.65, -.5), .14).c("wood_dark") + rod((.45, 4.6, -.5), (.45, 3.75, -.5), .02, 5).c("wood_light") + torus(.13, .02, 12, 5).rx(90).at(.45, 3.62, -.5).c("wood_light") + sum(box(.8, .08, .28).at(-.9, .2 + i * .28, 2.5 - i * .26) for i in range(5)).c("wood") + (box(.06, .9, .06).cen(4, .95).at(0, 1.75, -1.15) + box(3, .06, .06).at(0, 2.6, -1.15)).c("wood_dark") + box(.7, .02, .7).at(.45, 1.75, -.5).c("wood_dark")
    if k == 15:
        return (cyl(.17, 4, 9).at(2.3, 0, 0)).mx().c("wood") + cyl(.14, 5.6, 9).at(0, -2.8, 0).rz(90).at(0, 3.8, 0).c("wood") + box(2.6, .55, .08).at(0, 2.95, 0).c("wood_dark") + text("RANCH", .34, .03).at(0, 3.05, .04).c("cream") + text("RANCH", .34, .03).ry(180).at(0, 3.05, -.04).c("cream") + (rod((1.1, 3.5, 0), (1.1, 3.75, 0), .015, 4)).mx().c("iron") + cowskull().sc(1.4).at(0, 4.0, .14) + wheel(.55).rx(90).at(2.3, .55, .25)
    if k == 16:
        P = [(math.sin(a) * 3, math.cos(a) * 3) for a in np.linspace(0, math.tau, 11)[:-1]]
        m = sum(cyl(.1, 1.4, 7).at(x, 0, z) for x, z in P).c("wood_dark")
        for i in range(10):
            if i:
                (a, b), (c, d) = P[i], P[(i + 1) % 10]
                m += sum(rod((a, y, b), (c, y, d), .055, 5) for y in (.4, .8, 1.2)).c("wood")
        (a, b), (c, d) = P[0], P[1]
        return Obj(m).node("gate", sum(rod((a, y, b), (a * .06 + c * .94, y, b * .06 + d * .94), .045, 5) for y in (.35, .75, 1.15)).c("wood_light") + rod((a * .1 + c * .9, .35, b * .1 + d * .9), (a * .9 + c * .1, 1.15, b * .9 + d * .1), .04, 5).c("wood_light"), (a, 0, b)).anim("open", {"gate": [(0, (0, 0, 0)), (1, (0, -85, 0))]})
    if k == 17:
        return cyl(.08, 2.6, 7).c("wood") + sum((extrude([(-.7, 0), (.55, 0), (.75, .13), (.55, .26), (-.7, .26)], .05).c("wood_light") + text(t, .15, .01).at(-.05, .055, .025).c("black") + text(t, .15, .01).ry(180).at(-.05, .055, -.025).c("black")).ry(a).at(0, y, 0).at(0, 0, .09) for t, y, a in (("TOMBSTONE", 2.15, 8), ("DODGE", 1.8, 168), ("EL PASO", 1.45, -12))) + rock(.3, 1).c("sandstone")
    if k == 18:
        return box(2, .06, 1.5).at(0, .12, 0).c("wood") + (box(.02, .065, 1.5).cen(7, .28)).at(0, .12, 0).c("wood_dark") + (box(.12, .12, 1.4).at(.8, 0, 0)).mx().c("wood_dark")
    if k == 19:
        bars = lambda n, w: cyl(.02, 2.4, 6).cen(n, w / (n - 1)) + (box(w, .05, .06).at(0, .05, 0) + box(w, .05, .06).at(0, 1.2, 0) + box(w, .05, .06).at(0, 2.35, 0))
        return Obj(box(3, .06, 2.5).c("wood_dark") + bars(18, 2.96).at(0, 0, -1.2).c("iron") + (bars(15, 2.4).ry(90).at(1.48, 0, 0)).mx().c("iron") + (bars(6, .95).at(1.0, 0, 1.2)).mx().c("iron") + box(3, .08, 2.5).at(0, 2.4, 0).c("wood_dark") + box(.7, .06, 1.8).at(-1.05, .5, -.2).c("wood") + box(.6, .1, 1.7).at(-1.05, .56, -.2).c("cream") + (box(.06, .5, .06).at(-1.35, 0, .6) + box(.06, .5, .06).at(-1.35, 0, -1.0) + box(.06, .5, .06).at(-.75, 0, .6)).c("wood") + lathe([(.12, 0), (.16, .25), (.14, .25), (.1, .02), (0, .02)], 10).at(1.1, .06, -.8).c("wood")).node("door", bars(7, .98).at(0, 0, 1.2).c("steel") + box(.12, .2, .1).at(.42, 1.1, 1.2).c("iron"), (-.5, 0, 1.2)).anim("open", {"door": [(0, (0, 0, 0)), (.8, (0, -100, 0))]})
    if k == 20:
        return box(4, 2.6, 3.6, .15).c("sandstone") + box(2.4, 1.8, 2.4, .12).at(-.5, 2.6, -.4).c("sandstone") + (cyl(.07, .6, 6).rx(90).cen(6, .65)).at(0, 2.25, 1.5).c("wood_dark") + (cyl(.06, .5, 6).rx(90).cen(4, .55)).at(-.5, 4.05, .55).c("wood_dark") + box(.95, 1.8, .1).at(-.8, 0, 1.78).c("teal") + (box(.6, .6, .1).at(.9, 1.0, 1.78)).c("wood_dark") + box(.55, .6, .1).at(-.5, 3.1, .78).c("wood_dark") + (box(.05, 2.7, .05).at(1.55, 0, 2.2) + box(.05, 2.7, .05).at(1.2, 0, 2.2)).rx(-7).at(0, .0, .1).c("wood") + (box(.4, .04, .04).rep(8, 0, .32, 0)).at(1.375, .3, 2.2).rx(-7).at(0, 0, .1).c("wood") + lathe([(.1, 0), (.22, .2), (.2, .4), (.1, .5), (.13, .56), (.1, .56), (.07, .5), (0, .45)], 10).at(.2, 0, 2.1).c("clay")
    lg = lambda i, h: cyl(.14, h, 7).c("wood" if i % 3 else "wood_dark") + cone(.14, .28, 7).at(0, h, 0).c("wood_light")
    return sum(lg(i, 3.2 + (i * 7 % 5) * .05).at(-1.86 + i * .285, 0, 0) for i in range(14)) + (box(4, .14, .12).at(0, 1.1, -.18) + box(4, .14, .12).at(0, 2.6, -.18)).c("wood_dark")


def cowskull():
    return (extrude([(-.06, 0), (.06, 0), (.07, .12), (.12, .24), (.1, .36), (-.1, .36), (-.12, .24), (-.07, .12)], .1, .02) + (tube([(.08, .32, 0), (.24, .34, 0), (.36, .42, .02), (.38, .56, .04)], [.035, .032, .022, .004], 6)).mx()).c("bone") + (ico(.028, 1).sc(1, 1.2, .5).at(.065, .22, .05)).mx().c("black") + (box(.02, .05, .02).at(.022, .03, .045)).mx().c("black")


def wheel(r):
    return (pipe(r, r * .87, .07, 18).c("wood") + (rod((0, .035, .06), (0, .035, r * .9), .02, 5)).rad(10).c("wood") + cyl(r * .17, .13, 10).at(0, -.03, 0).c("wood_dark") + pipe(r * 1.02, r * .99, .06, 18).at(0, .005, 0).c("iron")).at(0, -.035, 0)


@model("western cowboy prop gear", v={n: dict(k=i) for i, n in enumerate(("hat", "hat_black", "boots", "spur", "lasso", "badge", "holster_belt", "wanted_poster", "horseshoe", "saddle", "wagon_wheel", "dynamite", "dynamite_bundle", "plunger", "gold_nugget", "gold_pan", "gold_cart", "cow_skull", "tumbleweed", "whiskey", "shot_glass", "spittoon", "safe", "money_bag", "cash_stack", "gatling", "telegraph_pole", "campfire_pot", "bedroll", "canteen", "hitching_post", "bandana", "swing_door", "stagecoach", "handcar", "rail_signal", "rail_bumper", "totem", "drum", "cards_poker", "banjo", "harmonica", "washboard", "branding_iron", "lantern_rail", "tnt_crate"))}, limit=7000)
def western(k):
    if k in (0, 1):
        c, b = ("leather", "wood_dark") if k == 0 else ("black", "gold")
        br = loft([[(math.sin(a) * r, y + .07 * abs(math.sin(a)) ** 3 * (r / .2), math.cos(a) * r * 1.1) for a in np.linspace(0, math.tau, 21)[:-1]] for r, y in ((.09, .01), (.2, 0), (.2, .012), (.09, .025))], loop=True)
        br = br if br.volume() > 0 else Mesh(br.v, br.f[:, ::-1], br.col, br.sm)
        cr = lathe([(.1, 0), (.098, .08), (.08, .14), (0, .145)], 14).sc(.92, 1, 1.12).map(lambda x, y, z: (x, y - .035 * max(0, 1 - abs(x) / .05) * (y > .12), z))
        return br.c(c) + cr.at(0, .015, 0).c(c) + pipe(.103, .09, .025, 14).sc(.92, 1, 1.12).at(0, .025, 0).c(b)
    if k == 2:
        bt = sect([(-.09, .03, .12, .07, .06), (0, .02, .12, .075, .06), (.08, .012, .075, .075, .06), (.17, .02, .05, .04, .03)], .3) + cyl(.048, .24, 10, .062).at(0, .1, -.045)
        return (bt.c("leather") + box(.055, .035, .06).at(0, 0, -.06).c("wood_dark") + torus(.06, .006, 10, 4).at(0, .335, -.045).c("wheat") + (extrude(star(5, .025, .011), .004).ry(90).at(.056, .22, -.045)).mx().c("wheat")).at(.08, 0, 0) + (bt.c("leather") + box(.055, .035, .06).at(0, 0, -.06).c("wood_dark") + torus(.06, .006, 10, 4).at(0, .335, -.045).c("wheat")).at(-.08, 0, .03)
    if k == 3:
        return tube([(.035, .03, .05), (.036, .03, .0), (0, .03, -.045), (-.036, .03, 0), (-.035, .03, .05)], .006, 5).c("silver") + rod((0, .03, -.045), (0, .03, -.08), .006, 5).c("silver") + extrude(star(8, .028, .013), .004).ry(90).at(0, .03, -.095).c("silver")
    if k == 4:
        return sum(torus(.16 - i * .006, .009, 20, 5).rx(4 * i).at(.0, .012 + i * .016, 0) for i in range(6)).c("wheat") + tube(curve([(.15, .05, 0), (.3, .02, .1), (.35, .01, .3), (.2, .01, .4), (.05, .01, .32)]), .009, 5).c("wheat") + torus(.02, .008, 8, 4).at(.05, .01, .31).c("wheat")
    if k == 5:
        return (extrude(star(5, .05, .024), .008, .002) + sum(ico(.008, 0).at(math.sin(a) * .05, math.cos(a) * .05, 0) for a in np.linspace(0, math.tau, 6)[:-1]) + extrude(ngon(12, .018), .012)).at(0, .05, 0).c("gold")
    if k == 6:
        return torus(.2, .02, 20, 4).sc(1, 1.2, .75).at(0, .16, 0).c("leather") + box(.06, .055, .015).at(0, .135, .158).c("silver") + (box(.012, .02, .012).at(0, .16, .152)).c("leather_dark") + sum(cyl(.006, .035, 6).at(math.sin(a) * .222, .145, math.cos(a) * .167) for a in np.linspace(1.9, 4.3, 12)).c("brass") + (extrude([(-.05, .14), (.05, .14), (.045, 0), (.02, -.1), (-.03, -.1), (-.04, 0)], .045, .01).ry(75).at(.21, .05, .02).c("leather_dark") + box(.03, .09, .03, .008).rx(-15).at(.215, .19, .0).c("wood") + ico(.018, 0).at(.21, .17, .035).c("steel"))
    if k == 7:
        return box(.42, .58, .01).at(0, 0, 0).c("wheat") + text("WANTED", .075, .004).at(0, .47, .005).c("black") + box(.24, .22, .004).at(0, .21, .005).c("cream") + (ico(.055, 1).sc(.9, 1.1, .1).at(0, .32, .01).c("skin2") + box(.16, .012, .008).at(0, .36, .008).c("black") + box(.085, .045, .008).at(0, .37, .008).c("black") + extrude([(-.05, 0), (.05, 0), (0, -.07)], .004).at(0, .31, .014).c("red") + box(.15, .05, .004).at(0, .212, .009).c("blue_dark")) + text("$5000", .07, .004).at(0, .1, .005).c("red_dark") + text("REWARD", .035, .004).at(0, .035, .005).c("black") + (cyl(.008, .008, 6).rx(90).at(.18, .55, .004)).mx().c("iron")
    if k == 8:
        return (extrude([(math.sin(a) * .07, -math.cos(a) * .08) for a in np.linspace(.55, math.tau - .55, 15)][::-1] + [(math.sin(a) * .045, -math.cos(a) * .055) for a in np.linspace(.6, math.tau - .6, 15)], .012)).at(0, .08, 0).c("iron") + (cyl(.004, .014, 5).rx(90).at(.058, .06, -.007) + cyl(.004, .014, 5).rx(90).at(.058, .09, -.007) + cyl(.004, .014, 5).rx(90).at(.045, .12, -.007)).mx().c("black")
    if k == 9:
        st = loft([[(-w, y - .1, z), (0, y, z), (w, y - .1, z), (w, y - .13, z), (0, y - .04, z), (-w, y - .13, z)][::-1] for z, y, w in ((-.28, .74, .2), (-.18, .63, .24), (0, .58, .23), (.14, .62, .2), (.2, .72, .12))])
        return st.c("leather") + (extrude([(-.1, 0), (.12, 0), (.14, -.3), (0, -.36), (-.12, -.28)], .02).ry(90).rz(8).at(.24, .5, 0)).mx().c("leather_dark") + cyl(.02, .08, 7).at(0, .7, .19).c("wood") + cyl(.04, .015, 9).at(0, .78, .19).c("leather_dark") + (rod((.24, .3, 0), (.28, .12, 0), .012, 4) + torus(.05, .012, 10, 4).rz(90).rx(0).at(.29, .07, 0)).mx().c("wood_dark") + (rod((.34, 0, .3), (0, .5, .25), .035, 6) + rod((.34, 0, -.3), (0, .5, -.25), .035, 6)).mx().c("wood") + tube([(0, .5, -.35), (0, .5, .35)], .06, 7).c("wood") + box(.46, .02, .6).at(0, .45, 0).c("red")
    if k == 10:
        return wheel(.55).rx(80).at(0, .55, 0)
    if k == 11:
        return cyl(.02, .2, 9).c("red") + pipe(.0205, .018, .06, 9).at(0, .07, 0).c("cream") + tube([(0, .2, 0), (.01, .24, 0), (.04, .26, .01)], .003, 4).c("wheat") + ico(.01, 0).at(.043, .262, .01).c("glow_orange")
    if k == 12:
        P = [(0, 0)] + [(math.sin(a) * .041, math.cos(a) * .041) for a in np.linspace(0, math.tau, 7)[:-1]]
        return sum(cyl(.02, .2, 8).at(x, 0, z) for x, z in P).c("red") + (pipe(.064, .058, .02, 12).at(0, .05, 0) + pipe(.064, .058, .02, 12).at(0, .13, 0)).c("wood_light") + sum(tube([(x, .2, z), (x * .4, .24, z * .4), (0, .27, 0)], .003, 3) for x, z in P[1:]).c("wheat") + tube([(0, .27, 0), (.02, .32, .01), (.06, .34, .02)], .004, 4).c("wheat") + ico(.012, 0).at(.063, .342, .02).c("glow_orange")
    if k == 13:
        return Obj(box(.3, .28, .22, .01).c("wood") + (box(.32, .03, .24).at(0, 0, 0) + box(.32, .03, .24).at(0, .25, 0)).c("wood_dark") + text("TNT", .1, .01).at(0, .09, .11).c("red") + tube(curve([(.14, .06, .1), (.25, .02, .16), (.3, .01, .3), (.5, .01, .35)]), .008, 4).c("black")).node("handle", cyl(.014, .24, 7).at(0, .28, 0).c("iron") + cyl(.018, .26, 7).at(0, -.13, 0).rz(90).at(0, .52, 0).c("wood_dark"), (0, .28, 0)).anim("push", {"handle": [(0, (0, 0, 0), (0, 0, 0)), (.18, (0, 0, 0), (0, -.2, 0)), (.8, (0, 0, 0), (0, -.2, 0)), (1.2, (0, 0, 0), (0, 0, 0))]})
    nug = lambda s, r: ico(r, 1).sc(1.2, .85, 1).jit(r * .22, s).c("gold")
    if k == 14:
        return nug(4, .06).at(0, .05, 0)
    if k == 15:
        return lathe([(.12, 0), (.2, .06), (.21, .06), (.21, .07), (.19, .07), (.115, .012), (0, .012)], 18).c("iron") + cyl(.15, .012, 16).at(0, .012, 0).c("water") + sum(nug(i, .014).at(math.sin(i * 2.4) * .08, .026, math.cos(i * 2.4) * .08) for i in range(8)) + ico(.08, 1).sc(1.2, .25, 1).at(-.03, .015, .04).c("sand")
    if k == 16:
        return loft([[(-w, y, d), (w, y, d), (w, y, -d), (-w, y, -d)] for y, w, d in ((.22, .32, .45), (.75, .42, .58))]).c("iron") + (box(.9, .06, .05).at(0, .72, .58)).mz().c("steel") + (box(.05, .06, 1.2).at(.43, .72, 0)).mx().c("steel") + (cyl(.13, .06, 12).rz(-90).at(.3, .13, .28)).mx().mz().c("charcoal") + box(.5, .1, .8).at(0, .14, 0).c("wood_dark") + sum(nug(i, .13).at(-.25 + (i % 3) * .25, .78 + (.09 if i in (4, 7) else 0), -.4 + (i // 3) * .27) for i in range(12))
    if k == 17:
        return cowskull()
    if k == 18:
        g = rng(6)
        m = Mesh()
        for i in range(22):
            a = np.array(g.normal(size=3)); a /= np.linalg.norm(a)
            b = np.cross(a, g.normal(size=3)); b /= np.linalg.norm(b)
            r = .3 * float(g.uniform(.72, 1.05))
            t0 = float(g.uniform(0, 6))
            m += tube([tuple((a * math.cos(t) + b * math.sin(t)) * r * (1 - .12 * j)) for j, t in enumerate(np.linspace(t0, t0 + 3.6, 7))], .007, 3)
        return Obj(None).node("weed", m.at(0, .32, 0).c("wood_light"), (0, .32, 0)).anim("roll", {"weed": [(i * .3, (90 * i, 0, 0), (0, .18 * (i % 2), 0)) for i in range(5)]})
    if k == 19:
        return box(.08, .16, .08, .012).c("glass_amber") + cyl(.016, .06, 8).at(0, .16, 0).c("glass_amber") + cyl(.018, .025, 8).at(0, .21, 0).c("black") + box(.065, .07, .084).at(0, .045, 0).c("cream") + text("XXX", .026, .002).at(0, .066, .042).c("black")
    if k == 20:
        return lathe([(.02, 0), (.027, .06), (.023, .06), (.017, .012), (0, .012)], 10).c("glass") + cyl(.0185, .028, 10, .021).at(0, .012, 0).c("glass_amber")
    if k == 21:
        return lathe([(.09, 0), (.11, .05), (.09, .13), (.05, .16), (.12, .22), (.11, .225), (.035, .165), (0, .15)], 14).c("brass")
    if k == 22:
        return Obj(box(.7, .9, .6, .03).at(0, .08, 0).c("gunmetal") + (cyl(.05, .08, 8).at(.27, 0, .2)).mx().mz().c("black") + box(.56, .74, .02).at(0, .16, .295).c("black") + text("BANK", .08, .01).at(0, .99 - .09, .3).c("gold")).node("door", box(.56, .72, .05, .01).at(0, .17, .32).c("slate") + torus(.09, .014, 12, 4).rx(90).at(.08, .53, .37).c("brass") + sum(rod((.08, .53, .37), (.08 + math.sin(a) * .1, .53 + math.cos(a) * .1, .37), .01, 4) for a in (0, 2.1, 4.2)).c("brass") + cyl(.05, .03, 12).rx(90).at(-.12, .53, .345).c("silver") + (box(.03, .1, .06).at(-.28, .25, .32) + box(.03, .1, .06).at(-.28, .7, .32)).c("iron"), (-.28, .5, .32)).anim("open", {"door": [(0, (0, 0, 0)), (1, (0, -115, 0))]})
    if k == 23:
        return lathe([(.09, 0), (.15, .06), (.15, .16), (.07, .27), (.05, .29), (.08, .34), (.06, .34), (.03, .3), (0, .3)], 11).jit(.005, 1).c("cream") + torus(.052, .01, 10, 4).at(0, .29, 0).c("wood") + wrap(text("$", .12, .008), .148).at(0, .07, 0).c("green")
    if k == 24:
        return sum(box(.16, .018, .075).ry(a).at(x, y, z).c("leaf") + box(.03, .0195, .077).ry(a).at(x, y - .0005, z).c("cream") for x, y, z, a in ((0, 0, 0, 0), (0, .019, 0, 4), (0, .038, 0, -3), (.05, 0, .1, 25), (.05, .019, .1, 20)))
    if k == 25:
        bb = sum(cyl(.017, .85, 7).rx(90).at(math.sin(a) * .06, math.cos(a) * .06, 0) for a in np.linspace(0, math.tau, 9)[:-1]).c("gunmetal") + (cyl(.09, .04, 12).rx(90).at(0, 0, .1) + cyl(.09, .04, 12).rx(90).at(0, 0, .75)).c("brass")
        return Obj((wheel(.5).rz(90).at(.55, .5, 0)).mx() + cyl(.04, 1.1, 7).at(0, -.55, 0).rz(90).at(0, .5, 0).c("iron") + beam((0, .5, 0), (0, .06, -1.3), .12, .14).c("wood_dark") + box(.1, .4, .12).at(0, .5, 0).c("brass") + cyl(.11, .4, 12).rx(90).at(0, .95, -.35).c("brass") + box(.08, .28, .1).at(0, 1.02, -.12).c("gunmetal") + (rod((.1, .95, -.25), (.2, .95, -.25), .015, 5) + rod((.2, .95, -.25), (.2, .82, -.25), .015, 5)).c("iron")).node("barrels", bb.at(0, .95, .05), (0, .95, 0)).anim("fire", {"barrels": [(i * .08, (0, 0, 90 * i)) for i in range(9)]})
    if k == 26:
        return cyl(.12, 5.5, 8, .09).c("wood_dark") + (box(1.6, .1, .1).at(0, 4.9, .1) + box(1.2, .1, .1).at(0, 4.4, .1)).c("wood") + (cyl(.03, .1, 7).at(.7, 5.0, .1) + cyl(.03, .1, 7).at(.4, 5.0, .1) + cyl(.03, .1, 7).at(.5, 4.5, .1)).mx().c("glass_blue") + (rod((.08, 4.55, .1), (.5, 4.9, .1), .02, 4)).mx().c("iron")
    if k == 27:
        fire = sum(cone(.09 - i * .012, .32 - i * .04, 6).at(math.sin(i * 2) * .06, .04, math.cos(i * 2) * .06).c(("glow_orange", "glow_yellow", "lava", "glow_red")[i % 4]) for i in range(5))
        return (rock(.09, 2)).at(0, 0, .3).rad(9).c("stone") + sum(rod((math.sin(a) * .24, .03, math.cos(a) * .24), (-math.sin(a) * .05, .12, -math.cos(a) * .05), .035, 6) for a in np.linspace(0, math.tau, 6)[:-1]).c("bark") + fire + (rod((.5, 0, .05), (.44, .95, 0), .02, 5) + rod((.38, 0, -.05), (.46, .95, 0), .02, 5)).mx().c("wood_dark") + rod((-.55, .88, 0), (.55, .88, 0), .018, 5).c("iron") + lathe([(.08, 0), (.13, .06), (.14, .15), (.12, .19), (.14, .2), (.12, .2), (.1, .17), (0, .16)], 12).at(0, .5, 0).c("charcoal") + tube([(-.13, .69, 0), (-.08, .82, 0), (0, .87, 0), (.08, .82, 0), (.13, .69, 0)], .008, 4).c("iron") + cyl(.115, .01, 10).at(0, .67, 0).c("chocolate")
    if k == 28:
        return cyl(.12, .6, 12).at(0, -.3, 0).rz(90).at(0, .12, 0).c("blue_dark") + (cyl(.085, .61, 12).at(0, -.305, 0).c("cream") + cyl(.05, .62, 12).at(0, -.31, 0).c("blue")).rz(90).at(0, .12, 0) + (pipe(.126, .115, .03, 12).rz(90).at(.2, .12, 0)).mx().c("leather") + (box(.035, .035, .015).at(.185, .11, .125)).mx().c("brass")
    if k == 29:
        return cyl(.1, .06, 14, b=.015).rx(90).at(0, .11, -.03).c("leather") + torus(.095, .008, 14, 4).rx(90).at(0, .11, 0).c("wood_dark") + cyl(.02, .04, 8).at(0, .205, 0).c("silver") + tube(curve([(-.06, .19, 0), (-.13, .32, 0), (0, .42, 0), (.13, .32, 0), (.06, .19, 0)]), .006, 4).c("leather_dark") + extrude(star(5, .045, .02), .006).at(0, .11, .031).c("wheat")
    if k == 30:
        return (cyl(.08, 1.1, 8).at(.9, 0, 0)).mx().c("wood_dark") + cyl(.06, 2.3, 8).at(0, -1.15, 0).rz(90).at(0, .95, 0).c("wood") + torus(.075, .015, 8, 4).rz(90).at(.2, .95, 0).c("wheat") + tube(curve([(.2, .88, .04), (.25, .6, .1), (.18, .4, .06), (.3, .25, .14)]), .012, 4).c("wheat")
    if k == 31:
        return extrude([(-.16, .12), (.16, .12), (0, -.09)], .012).at(0, .1, .06).c("red") + torus(.1, .018, 14, 5).rx(8).at(0, .22, -.03).c("red") + (box(.02, .02, .003).rz(45).cen(3, .08)).at(0, .165, .068).c("white") + box(.02, .02, .003).rz(45).at(0, .1, .068).c("white") + (cone(.02, .09, 4).rx(200).rz(20).at(.02, .22, -.14)).mx().c("red")
    if k == 32:
        L, R = batwing(0, 0)
        return Obj((box(.12, 2.3, .16).at(.76, 0, 0)).mx().c("wood_dark") + box(1.8, .16, .18).at(0, 2.25, 0).c("wood_dark")).node("door_l", L, (.68, 0, 0)).node("door_r", R, (-.68, 0, 0)).anim("swing", {"door_l": [(0, (0, 0, 0)), (.25, (0, -75, 0)), (.6, (0, 40, 0)), (.95, (0, -20, 0)), (1.25, (0, 8, 0)), (1.5, (0, 0, 0))], "door_r": [(0, (0, 0, 0)), (.25, (0, 75, 0)), (.6, (0, -40, 0)), (.95, (0, 20, 0)), (1.25, (0, -8, 0)), (1.5, (0, 0, 0))]})
    if k == 33:
        pr = [(-.8, .1), (.8, .1), (1.1, .75), (1.05, 1.5), (-1.05, 1.5), (-1.1, .75)]
        b = extrude(pr, 1.3, .04).ry(90).at(0, .75, 0).c("red_dark") + box(1.45, .1, 2.5, .03).at(0, 2.24, 0).c("wood_dark") + (box(.03, .5, .4).at(.66, 1.65, .65) + box(.03, .5, .4).at(.66, 1.65, -.65)).mx().c("cream") + (box(.04, .6, .5).at(.66, 1.6, 0)).mx().c("black") + (box(.03, .7, .55).at(.67, .9, 0)).mx().c("maroon") + (box(.05, .03, 2.0).at(.66, 1.55, 0)).mx().c("gold")
        b += box(1.3, .08, .5).at(0, 1.75, 1.35).c("wood_dark") + box(1.3, .5, .08).at(0, 1.4, 1.62).rx(0).c("wood_dark") + box(1.1, .5, .5).at(0, .95, -1.35).c("leather_dark") + (box(.5, .3, .8).at(0, 2.34, -.4).c("leather") + box(.4, .25, .4).at(.3, 2.34, .5).c("wood")) + box(.12, .12, 3.6).at(0, .62, .1).c("wood_dark") + box(1.5, .1, .12).at(0, .5, 1.3).c("wood_dark") + box(1.5, .1, .12).at(0, .6, -1.2).c("wood_dark") + rod((0, .55, 1.6), (0, .5, 3.4), .05, 6).c("wood")
        fw = lambda x: wheel(.45).rz(90).at(x, .45, 1.3)
        bw = lambda x: wheel(.6).rz(90).at(x, .6, -1.2)
        spin = [(i * .25, (90 * i, 0, 0)) for i in range(5)]
        return Obj(b).node("wheel_fl", fw(.82), (.82, .45, 1.3)).node("wheel_fr", fw(-.82), (-.82, .45, 1.3)).node("wheel_bl", bw(.82), (.82, .6, -1.2)).node("wheel_br", bw(-.82), (-.82, .6, -1.2)).anim("drive", {w: spin for w in ("wheel_fl", "wheel_fr", "wheel_bl", "wheel_br")})
    if k == 34:
        return Obj(box(1.4, .1, 1.9).at(0, .5, 0).c("wood") + (cyl(.25, .07, 14).rz(-90).at(.68, .25, .6) + cyl(.25, .07, 14).rz(-90).at(.68, .25, -.6)).mx().c("iron") + (box(.08, .12, 1.7).at(.6, .4, 0)).mx().c("wood_dark") + (beam((.2, .6, .3), (0, 1.35, 0), .08) + beam((.2, .6, -.3), (0, 1.35, 0), .08)).mx().c("wood_dark")).node("lever", beam((0, 1.4, -.8), (0, 1.4, .8), .08, .1).c("iron") + (cyl(.025, .8, 7).at(0, -.4, 0).rz(90).at(0, 1.42, .8)).mz().c("wood"), (0, 1.4, 0)).anim("pump", {"lever": [(0, (18, 0, 0)), (.5, (-18, 0, 0)), (1, (18, 0, 0))]})
    if k == 35:
        return cyl(.08, 3.6, 9).c("white") + box(.5, .1, .5).c("concrete") + (box(1.8, .2, .04).rz(45) + box(1.8, .2, .04).rz(-45)).at(0, 2.75, .1).c("white") + text("RAILROAD", .13, .01).rz(-45).at(0, 2.86, .13).c("black") + (cyl(.18, .06, 12).rx(90).at(.35, 2.1, .06)).mx().c("black") + (cyl(.12, .07, 12).rx(90).at(.35, 2.1, .08)).mx().c("glow_red") + box(.7, .06, .06).at(0, 2.07, 0).c("black")
    if k == 36:
        return (box(.08, .14, 1.6).at(.72, 0, 0)).mx().c("iron") + (beam((.72, .1, -.7), (.72, 1.0, .3), .12) + box(.14, 1.1, .14).at(.72, 0, .3)).mx().c("wood_dark") + box(2.2, .4, .2).at(0, .85, .4).c("red") + sum(extrude([(-.12, 0), (.05, 0), (.17, .4), (0, .4)], .21).at(-.75 + i * .5, .85, .4) for i in range(4)).c("white") + (box(2, .08, .2).cen(3, 0, 0, .6)).c("wood")
    if k == 37:
        f = lambda c, y, i: box(.55, .8, .5, .06).at(0, y, 0).c(c) + (cyl(.09, .04, 10).rx(90).at(.13, y + .52, .25)).mx().c("white") + (cyl(.045, .06, 8).rx(90).at(.13, y + .52, .25)).mx().c("black") + box(.36, .1, .06).at(0, y + .14, .25).c(("red", "yellow", "black")[i]) + (box(.2, .05, .07).rz(14).at(.14, y + .65, .25)).mx().c("black") + (cone(.08, .25, 4).rx(90).at(0, y + .37, .24)).c(("yellow", "black", "yellow")[i])
        return f("wood", 0, 0) + f("teal", .8, 1) + f("red_dark", 1.6, 2) + (extrude([(0, 0), (.9, .22), (.95, .45), (.6, .4), (.55, .55), (.25, .42), (0, .5)], .1).at(.25, 1.75, -.05)).mx().c("wood_light").cif("teal", lambda x, y, z: abs(x) > .75) + (cone(.09, .22, 5).at(.17, 2.4, 0)).mx().c("red_dark")
    if k == 38:
        return cyl(.2, .35, 14, .22).c("leather") + cyl(.215, .03, 14).at(0, .34, 0).c("cream") + sum(rod((math.sin(a) * .222, .33, math.cos(a) * .222), (math.sin(a + .22) * .203, .02, math.cos(a + .22) * .203), .006, 3) + rod((math.sin(a) * .222, .33, math.cos(a) * .222), (math.sin(a - .22) * .203, .02, math.cos(a - .22) * .203), .006, 3) for a in np.linspace(0, math.tau, 15)[:-1]).c("wheat") + torus(.218, .012, 14, 4).at(0, .325, 0).c("red") + (rod((-.15, .385, .1), (.12, .385, .02), .008, 5) + ico(.025, 1).at(.13, .39, .02)).c("wood_light") + (rod((-.12, .385, -.1), (.13, .385, -.08), .008, 5) + ico(.025, 1).at(.14, .39, -.08)).c("wood_light")
    if k == 39:
        cd = lambda t, c: box(.063, .001, .088, 0).c("white") + text(t, .035, .0006).rx(-90).at(0, .001, .015).c(c)
        return sum(cd(t, c).at(0, 0, -.12).ry(a).at(0, i * .0012, .12) for i, (t, c, a) in enumerate((("A", "black", 36), ("A", "black", 18), ("8", "black", 0), ("8", "black", -18), ("Q", "red", -36))))
    if k == 40:
        return cyl(.15, .05, 20, b=.006).rx(90).at(0, .16, -.025).c("cream") + pipe(.157, .148, .045, 20).rx(90).at(0, .16, -.0225).c("wood_dark") + box(.035, .5, .02, .004).at(0, .3, .01).c("wood_dark") + box(.055, .11, .018, .004).at(0, .78, .005).c("wood") + (cyl(.006, .03, 6).rz(-90).at(.025, .81, .005) + cyl(.006, .03, 6).rz(-90).at(.025, .86, .005)).mx().c("silver") + sum(rod((x, .1, .032), (x, .8, .024), .0009, 3) for x in (-.0105, -.0035, .0035, .0105)).c("silver") + box(.05, .01, .012).at(0, .11, .025).c("wood") + (box(.036, .0025, .022).rep(9, 0, .045, 0)).at(0, .34, .012).c("silver")
    if k == 41:
        return box(.1, .008, .026, .002).c("silver") + box(.1, .008, .024).at(0, .008, 0).c("wood") + (box(.005, .006, .025).cen(10, .0088)).at(0, .009, 0).c("black") + box(.1, .008, .026, .002).at(0, .016, 0).c("silver")
    if k == 42:
        return (box(.03, .6, .03).at(.15, 0, 0)).mx().c("wood") + (box(.3, .03, .03).at(0, .53, 0) + box(.3, .07, .025).at(0, .08, 0)).c("wood") + box(.28, .37, .012).at(0, .16, 0).c("silver") + (cyl(.008, .28, 5).at(0, -.14, 0).rz(90).rep(15, 0, .024, 0)).at(0, .175, .006).c("steel")
    if k == 43:
        return cyl(.012, .8, 7).at(0, .08, 0).c("iron") + torus(.04, .01, 9, 4).rx(90).at(0, .92, 0).c("iron") + text("R", .12, .02).at(0, -.04, 0).c("glow_orange") + torus(.09, .01, 14, 4).rx(90).at(0, .02, .01).c("glow_orange")
    if k == 44:
        return cyl(.08, .05, 10).c("red_dark") + cyl(.06, .12, 10).at(0, .05, 0).c("glass_red") + ico(.03, 0).at(0, .1, 0).c("glow_yellow") + cone(.08, .06, 10).at(0, .17, 0).c("red_dark") + (rod((.075, .04, 0), (.075, .18, 0), .005, 4)).rad(4).c("iron") + tube([(-.075, .17, 0), (-.05, .3, 0), (.05, .3, 0), (.075, .17, 0)], .006, 4).c("iron")
    return (box(.6, .1, .03).rep(3, 0, .115, 0).at(0, .02, .2)).mz().c("wood") + (box(.03, .1, .4).rep(3, 0, .115, 0).at(.285, .02, 0)).mx().c("wood") + box(.6, .02, .4).c("wood") + (box(.04, .37, .04).at(.27, 0, .17)).mx().mz().c("wood_dark") + text("TNT", .16, .01).at(0, .1, .215).c("red") + sum(western(11).rx(90).at(-.21 + i * .07, .27 + (i % 2) * .02, -.12) for i in range(7)) + ico(.3, 1).sc(.85, .3, .55).at(0, .2, 0).c("straw")


@model("western desert rock canyon terrain", v={n: dict(k=i) for i, n in enumerate(("mesa", "butte", "arch", "hoodoo", "canyon_wall", "balanced", "boulder_red", "cracked_ground", "dune", "dry_bush", "joshua_tree", "agave", "prickly_pear", "vulture_branch", "ribcage", "oasis"))}, limit=5000)
def desert(k):
    def strata(prof, n, j, s, sx=1, sz=1):
        m = lathe(prof, n).sc(sx, 1, sz).jit(j, s).map(lambda x, y, z: (x, max(0, y), z))
        return m.c("clay").cif("sandstone", lambda x, y, z: math.sin(y * 3.4 / max(1, prof[-1][1] / 6) + math.sin(math.atan2(x, z) * 2) * .3) > .35).cif("brick", lambda x, y, z: math.sin(y * 3.4 / max(1, prof[-1][1] / 6) + math.sin(math.atan2(x, z) * 2) * .3) < -.75)
    H = lambda ws, h: [(w, h * i / (len(ws) - 1)) for i, w in enumerate(ws)] + [(0, h)]
    if k == 0:
        return strata(H((7, 6, 5, 4.4, 4.3, 4.1, 4.2, 4.0, 4.0), 8), 15, .25, 1, 1.3, 1)
    if k == 1:
        return strata(H((4, 3.2, 2.3, 1.6, 1.5, 1.35, 1.4, 1.3, 1.25, 1.2), 10), 13, .18, 2)
    if k == 2:
        P = curve([(-3, -.3, 0), (-2.9, 2, .1), (-1.9, 3.9, .1), (0, 4.6, 0), (2.0, 3.8, -.1), (3.0, 1.9, 0), (3.1, -.3, 0)], 1)
        m = tube(P, [1.15 - .5 * math.sin(math.pi * i / (len(P) - 1)) for i in range(len(P))], 9).jit(.13, 3).map(lambda x, y, z: (x, max(0, y), z))
        return m.c("clay").cif("sandstone", lambda x, y, z: math.sin(y * 3.2) > .3).cif("brick", lambda x, y, z: math.sin(y * 3.2) < -.8)
    if k == 3:
        return strata([(1.2, 0), (.8, .5), (.6, 1.2), (.42, 1.8), (.7, 2.2), (.75, 2.6), (.42, 3.0), (.36, 3.6), (.62, 4.0), (.66, 4.5), (.3, 4.9), (.75, 5.2), (.85, 5.7), (.5, 6.1), (0, 6.2)], 10, .05, 4)
    if k == 4:
        n = 17
        R = [[(x, y, z) for y, z in ((0, .9 + .25 * math.sin(x * 1.3)), (1.4, .6 + .25 * math.sin(x * 1.3 + 1)), (1.7, .85 + .2 * math.sin(x * 1.7)), (3.2, .5 + .25 * math.sin(x * 1.1 + 2)), (3.5, .75 + .2 * math.sin(x * 1.9 + 1)), (5, .5 + .2 * math.sin(x * 1.5)))] + [(x, 5, -.8), (x, 0, -.8)] for x in np.linspace(-4, 4, n)]
        m = loft(R)
        m = m if m.volume() > 0 else Mesh(m.v, m.f[:, ::-1], m.col, m.sm)
        return m.c("clay").cif("sandstone", lambda x, y, z: 1.4 < y < 1.8 or 3.1 < y < 3.6).cif("brick", lambda x, y, z: y < .8)
    if k == 5:
        return strata([(1.0, 0), (.6, .6), (.35, 1.5), (.3, 2.0), (0, 2.1)], 10, .05, 5) + ico(1.2, 2).sc(1.25, .8, 1).jit(.09, 3).at(.15, 2.85, 0).c("clay").cif("sandstone", lambda x, y, z: y > 3.1)
    if k == 6:
        return rock(.9, 7, .2, .8, 2).c("clay") + rock(.45, 3).at(.95, 0, .4).c("brick") + rock(.3, 5).at(-.8, 0, .55).c("sandstone")
    if k == 7:
        g = rng(3)
        m = box(3.96, .06, 3.96).c("clay")
        for i in range(6):
            for j in range(6):
                x, z = -1.65 + i * .66, -1.65 + j * .66
                m += slab([(x + math.cos(a) * float(g.uniform(.27, .36)), z + math.sin(a) * float(g.uniform(.27, .36))) for a in np.linspace(0, math.tau, 7)[:-1]], .03).at(0, .06, 0).c("sandstone" if g.random() > .25 else "sand")
        return m
    if k == 8:
        return ground(8, 8, 14, lambda x, z: max(0, 1.4 * math.exp(-((x + .8 + z * .2) / (1.6 if x < -.8 else .9)) ** 2) * math.exp(-(z / 3) ** 2)) + .05 * math.sin(z * 3 + x), .1).c("sand")
    if k == 9:
        g = rng(1)
        return sum(tube([(0, 0, 0), (math.sin(a) * .15, h * .5, math.cos(a) * .15), (math.sin(a + .4) * .4, h, math.cos(a + .4) * .4)], [.018, .012, .003], 4) + tube([(math.sin(a) * .15, h * .5, math.cos(a) * .15), (math.sin(a - .6) * .35, h * .8, math.cos(a - .6) * .35)], [.01, .003], 3) for a, h in zip(np.linspace(0, math.tau, 15)[:-1], g.uniform(.3, .75, 14))).c("wood_light")
    if k == 10:
        t = tube([(0, 0, 0), (.05, 1.0, 0), (0, 1.8, 0)], [.2, .15, .13], 7) + tube([(0, 1.6, 0), (.5, 2.1, .1), (.6, 2.8, .1)], [.12, .1, .09], 6) + tube([(0, 1.7, 0), (-.45, 2.3, .2), (-.5, 2.7, .2)], [.12, .1, .09], 6) + tube([(0, 1.5, 0), (-.1, 1.9, -.5), (-.05, 2.4, -.6)], [.1, .09, .08], 6)
        tf = sum(cone(.03, .45, 4).rx(ph).ry(a) for a, ph in [(i * 137, 15 + (i * 29) % 100) for i in range(26)])
        return t.c("bark") + (tf.at(.6, 2.8, .1) + tf.at(-.5, 2.7, .2) + tf.at(-.05, 2.4, -.6)).c("moss")
    if k == 11:
        return sum(tube([(0, 0, 0), (0, .12 + ph * .12, .14), (0, .2 + ph * .4, .34 - ph * .14)], [.05, .075, .004], 4).sc(1, 1, 1).ry(i * 137) for i, ph in ((j, j / 18) for j in range(18))).c("teal").cif("mint", lambda x, y, z: y > .3)
    if k == 12:
        pd = lambda s: extrude([(math.sin(a) * .2, .24 + math.cos(a) * .24) for a in np.linspace(0, math.tau, 13)[:-1]], .07, .02).sc(s)
        m = pd(1.2) + pd(1).rz(-28).at(.1, .5, 0) + pd(.9).rz(32).at(-.12, .48, .02) + pd(.7).rz(12).at(-.4, .85, .02) + pd(.7).rz(-10).at(.36, .9, 0) + pd(.8).ry(70).rz(-45).at(.12, .15, .05) + pd(.6).rz(-50).at(.3, .8, 0)
        return m.c("green") + m.stud(cone(.004, .035, 3), 90, 2).c("cream") + sum(ico(.035, 1).sc(1, 1.4, 1).at(x, y, .01) for x, y in ((-.5, 1.18), (-.42, 1.2), (.44, 1.25), (.36, 1.27), (.66, 1.02), (.15, 1.0))).c("hotpink")
    if k == 13:
        return tube([(0, 0, 0), (.1, 1, 0), (0, 2, .1), (.2, 2.8, .1)], [.2, .15, .1, .03], 7).c("wood_light") + (tube([(.05, 1.6, .05), (.6, 2.0, .1), (1.3, 2.05, .1)], [.08, .06, .02], 5) + tube([(.02, 1.9, .1), (-.5, 2.4, 0), (-.7, 2.9, 0)], [.07, .05, .01], 5)).c("wood_light") + (ico(.2, 1).sc(.85, 1.2, 1.1).at(.85, 2.3, .1).c("black") + tube([(.85, 2.45, .15), (.85, 2.62, .3), (.85, 2.6, .4)], [.05, .035, .04], 6).c("pink") + torus(.06, .035, 8, 4).at(.85, 2.48, .18).c("cream") + cone(.025, .1, 5).rx(110).at(.85, 2.6, .43).c("bone") + (extrude([(0, 0), (.09, -.1), (.05, -.45), (-.08, -.2)], .05).ry(90).at(.16, .15, 0)).mx().at(.85, 2.3, .05).c("charcoal"))
    if k == 14:
        return sum((tube([(0, .75, z), (.38 * s, .7, z), (.5 * s, .35, z + .05), (.42 * s, 0, z + .08)], [.05, .045, .035, .012], 5)).mx() for z, s in ((-.75, .7), (-.38, .9), (0, 1), (.38, .95), (.75, .75))).c("bone") + tube([(0, .3, -1.6), (0, .6, -1.2), (0, .78, -.6), (0, .78, .6), (0, .6, 1.2)], [.03, .06, .08, .08, .06], 6).c("bone") + cowskull().rx(-60).sc(1.4).at(0, .15, 1.45)
    return ico(3, 2).sc(1.2, .06, 1).c("sand") + cyl(1.5, .03, 18).sc(1.2, 1, 1).at(0, .17, 0).c("water") + pipe(1.8, 1.5, .02, 18).sc(1.2, 1, 1).at(0, .17, 0).c("grass") + sum(palm_small(2.0 + i * .4).ry(i * 130).at(x, .15, z) for i, (x, z) in enumerate(((-1.9, -.6), (1.8, -1.0), (.2, -1.9)))) + rock(.35, 1).at(1.9, .1, .9).c("sandstone") + sum(cone(.02, .5, 3).rx(8).at(math.sin(a) * 1.9, .15, math.cos(a) * 1.55) for a in np.linspace(.2, 1.5, 9)).c("leaf")


def palm_small(h):
    lf = tube([(0, 0, 0), (0, .28, .45), (0, .2, .9), (0, -.15, 1.2)], [.03, .15, .12, .01], 4).sc(1, .35, 1)
    return tube([(0, 0, 0), (.15, h * .5, 0), (.5, h, 0)], [.13, .1, .08], 7).c("wood") + sum(lf.ry(i * 51).at(.5, h, 0).c("leaf" if i % 2 else "leaf_dark") for i in range(7))
