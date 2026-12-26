"""Farm and gardening: barns, silos, coops, fields, crops in growth stages, tools, hay, irrigation, beehives and greenhouse. For farming, tycoon and life sims."""
from font import text
from kit import *

leaf = lambda L, w, c="leaf": extrude([(0, 0), (w, L * .4), (0, L), (-w, L * .4)], .008).c(c)


@model("farm building barn", v={n: dict(k=i) for i, n in enumerate(("barn_red", "barn_open", "silo", "silo_grain", "coop", "stable", "pigsty", "greenhouse", "shed", "windpump", "water_tank", "farmhouse", "outhouse", "doghouse", "beehive_box", "well_pump", "market_stand", "scarecrow", "fence_wood", "fence_gate", "trough", "feeder", "milking_stool", "nest_box"))}, limit=5000)
def farm_building(k):
    if k in (0, 1):
        c = "red_dark" if k == 0 else "wood"
        prof = lambda w: [(-w, 0), (w, 0), (w, 3.2), (w * .62, 4.8), (0, 5.6), (-w * .62, 4.8), (-w, 3.2)]
        rf = sum(beam((x0, y0, 0), (x1, y1, 0), 8.8, .16) for x0, y0, x1, y1 in ((3.35, 3.0, 2.08, 4.95), (2.15, 4.85, 0, 5.75))).mx().c("gray" if k == 0 else "wood_dark")
        if k == 0:
            b = extrude(prof(3.2), 8).c(c)
            tr = (box(.14, 3.2, .1).at(3.12, 0, 4.02).mx() + box(6.3, .14, .1).at(0, 3.1, 4.02) + box(1.4, .12, .1).at(0, 4.9, 4.02) + box(1.4, .12, .1).at(0, 3.8, 4.02) + box(.12, 1.2, .1).at(.65, 3.8, 4.02).mx()).c("white")
            wn = (box(.9, .9, .08).c("white") + box(.7, .7, .1).at(0, .1, 0).c("glass_blue") + box(.06, .7, .12).at(0, .1, 0).c("white")).ry(90)
            dr = lambda: box(1.35, 2.6, .1).at(.68, 0, 0).c("red") + (box(.12, 2.6, .12).at(.06, 0, 0) + box(.12, 2.6, .12).at(1.3, 0, 0) + box(1.3, .12, .12).at(.68, 0, 0) + box(1.3, .12, .12).at(.68, 2.48, 0) + beam((.1, .1, .02), (1.26, 2.5, .02), .12, .1)).c("white")
            return Obj(b + rf + tr + box(1.2, 1.0, .08).at(0, 3.9, 4.01).c("black") + (wn.at(3.2, 1.2, 2) + wn.at(3.2, 1.2, 0) + wn.at(3.2, 1.2, -2)).mx() + box(2.7, 2.6, .04).at(0, 0, 4.0).c("black")).node("door_l", dr().at(0, 0, 4.08), (1.35, 0, 4.08)).node("door_r", dr().flip("x").at(0, 0, 4.08), (-1.35, 0, 4.08)).anim("open", {"door_l": [(0, (0, 0, 0)), (.9, (0, 115, 0))], "door_r": [(0, (0, 0, 0)), (.9, (0, -115, 0))]})
        fr = lambda z: ((box(.25, 3.2, .25).at(3.1, 0, 0) + beam((3.1, 3.1, 0), (1.95, 4.75, 0), .2) + beam((1.95, 4.75, 0), (0, 5.55, 0), .2)).mx() + box(6.2, .2, .2).at(0, 3.1, 0)).at(0, 0, z)
        return sum(fr(z) for z in (-4, -1.35, 1.35, 4)).c("wood") + rf + box(6.2, 3.2, .1).at(0, 0, -4).c("wood") + (box(.1, 1.2, 8).at(3.15, 0, 0)).mx().c("wood") + sum(hay().ry(90).at(x, y, z) for x, y, z in ((-2.3, 0, -3), (-2.3, 0, -1.9), (-2.3, .5, -2.4), (-1.3, 0, -3)))
    if k == 2:
        return cyl(1.5, 7, 16).c("lightgray") + sum(torus(1.51, .035, 16, 4).at(0, y, 0) for y in np.linspace(.6, 6.6, 9)).c("gray") + dome(1.55, 16, 4).at(0, 7, 0).c("red_dark") + (box(.05, 7, .05).at(.2, 0, 1.6)).mx().c("steel") + (box(.4, .05, .05).rep(20, 0, .35, 0)).at(0, .2, 1.6).c("steel") + cyl(.12, .3, 8).at(0, 8.5, 0).c("gray") + box(1.0, 1.6, .5, .02).at(1.0, 0, 1.1).ry(20).c("steel")
    if k == 3:
        return cyl(1.8, 3.5, 18).at(0, 1.4, 0).c("silver") + sum(pipe(1.83, 1.75, .06, 18).at(0, y, 0) for y in np.linspace(1.6, 4.7, 8)).c("gray") + cone(1.9, 1.1, 18).at(0, 4.9, 0).c("silver") + cone(1.8, 1.1, 18).rx(180).at(0, 1.45, 0).c("gray") + (cyl(.08, 1.6, 7).at(0, 0, 1.6)).rad(6).c("steel") + tube([(0, 6.0, 0), (1.4, 5.8, 0), (3.2, .3, 0)], .1, 7).c("yellow") + (box(.05, 5, .05).at(.18, 0, 1.95)).mx().c("steel") + (box(.36, .04, .04).rep(14, 0, .35, 0)).at(0, .2, 1.95).c("steel")
    if k == 4:
        b = box(2, 1.4, 1.6).at(0, .6, 0).c("cream") + gable(2.0, .7, 1.6).at(0, 2.0, 0).c("cream") + roof(2.0, .7, 1.6, .1, .25).at(0, 2.0, 0).c("red_dark") + (box(.12, .7, .12).at(.9, 0, .7)).mx().mz().c("wood") + (box(.08, 1.4, .06).at(.98, .6, .8)).mx().c("wood") + box(.5, .7, .04).at(-.4, .65, .8).c("black") + extrude(ngon(8, .2), .06).at(.45, 1.6, .81).c("sky") + extrude(ngon(8, .26), .04).at(.45, 1.6, .81).c("wood")
        return b + beam((-.4, .62, .85), (-.4, .03, 1.9), .42, .05).c("wood_light") + sum(box(.42, .04, .05).at(-.4, .6 - i * .115, .95 + i * .2) for i in range(5)).c("wood") + box(1.0, .4, .5).at(0, .8, -1.0).c("wood") + box(1.1, .06, .6).rx(12).at(0, 1.22, -1.05).c("red_dark")
    if k == 5:
        b = box(6, 2.6, .1).at(0, 0, -1.4).c("wood") + (box(.1, 2.6, 2.8).at(2.95, 0, 0)).mx().c("wood") + (box(.1, 1.8, 2.8).at(1, 0, 0)).mx().c("wood") + (box(.18, 2.6, .18).at(1, 0, 1.35) + box(.18, 2.6, .18).at(2.92, 0, 1.35)).mx().c("wood_dark") + beam((0, 2.5, -1.7), (0, 3.1, 1.9), 6.5, .14).c("moss") + box(6, .3, .14).at(0, 2.5, 1.4).c("wood_dark")
        half = box(1.7, 1.2, .08).c("wood_light") + (box(1.7, .1, .1) + box(1.7, .1, .1).at(0, 1.1, 0) + beam((-.8, .1, 0), (.8, 1.1, 0), .1)).c("wood_dark")
        return b + sum(half.at(x, .05, 1.38) for x in (-1.96, 0, 1.96)) + sum(ico(.5, 1).sc(1.3, .3, 1).jit(.04, i).at(x, .1, -.6) for i, x in enumerate((-1.96, 0, 1.96))).c("straw")
    if k == 6:
        f = lambda w: box(w, .12, .06).rep(3, 0, .26, 0).at(0, .12, 0)
        return box(4, .06, 3).c("bark") + sum(ico(.5, 1).sc(1.2, .12, .9).at(x, .06, z) for x, z in ((.8, .6), (-.6, .9))).c("wood_dark") + (f(4).at(0, 0, 1.45) + f(4).at(0, 0, -1.45) + (f(3).ry(90).at(1.95, 0, 0)).mx() + (box(.12, 1.0, .12).at(1.95, 0, 1.45)).mx().mz() + box(.12, 1.0, .12).at(0, 0, 1.45)).c("wood_light") + box(1.4, 1.0, 1.3).at(-1.15, 0, -.7).c("wood") + box(.6, .7, .04).at(-1.15, .05, -.04).c("black") + beam((-1.15, 1.0, -1.45), (-1.15, 1.25, .1), 1.7, .08).c("gray") + farm_building(20).sc(.7).at(1.0, .05, -.9)
    if k == 7:
        W, D, H = 3, 5, 2.0
        fr = Mesh()
        for z in np.linspace(-D / 2, D / 2, 5):
            fr += (box(.07, H, .07).at(W / 2, 0, z) + beam((W / 2, H, z), (0, H + .9, z), .07)).mx()
        fr += (box(.07, .07, D).at(W / 2, H, 0) + box(.07, .07, D).at(W / 2, 1.0, 0) + box(.12, .4, D).at(W / 2, 0, 0)).mx() + box(.09, .09, D).at(0, H + .87, 0) + (box(W, .4, .1).at(0, 0, D / 2) + box(W, .07, .07).at(0, H, D / 2)).mz() + (box(.06, H, .06).at(.5, 0, D / 2)).mx()
        gl = (box(.02, H - .4, D).at(W / 2, .4, 0)).mx() + (box(W, H - .4, .02).at(0, .4, -D / 2)) + (box(1.0, H - .4, .02).at(1.0, .4, D / 2)).mx() + (beam((W / 2, H + .03, 0), (0, H + .93, 0), D, .02)).mx() + (extrude([(-W / 2, 0), (W / 2, 0), (0, .9)], .02).at(0, H, D / 2)).mz()
        return fr.c("white") + (box(.7, .5, D - .6).at(.95, 0, 0)).mx().c("wood") + (box(.6, .02, D - .7).at(.95, .5, 0)).mx().c("bark") + sum(crop("tomato", 3).sc(.8).at(s * .95, .5, z) for s in (-1, 1) for z in (-1.6, 1.2)) + sum(crop("lettuce", 3).at(s * .95, .5, z) for s in (-1, 1) for z in (-.6, .3)) + gl.c("glass")
    if k == 8:
        return box(2, 1.9, 1.6).c("wood") + box(.05, 1.9, 1.62).cen(9, .22).c("wood_dark") + gable(2.0, .6, 1.6).at(0, 1.9, 0).c("wood") + roof(2.0, .6, 1.6, .08, .2).at(0, 1.9, 0).c("slate") + box(.9, 1.6, .06).at(0, 0, .81).c("green") + (box(.06, 1.6, .08).at(.42, 0, .81).mx() + box(.9, .06, .08).at(0, .75, .81)).c("white") + ico(.03, 0).at(.3, .8, .87).c("gold")
    if k == 9:
        leg = lambda y0, y1: beam((.9 * (1 - y0 / 7), y0, .9 * (1 - y0 / 7)), (.9 * (1 - y1 / 7), y1, .9 * (1 - y1 / 7)), .09)
        tw = leg(0, 6.2).mx().mz()
        for i in range(4):
            a, b = .9 * (1 - (i * 1.5 + .4) / 7), .9 * (1 - (i * 1.5 + 1.9) / 7)
            y0, y1 = i * 1.5 + .4, i * 1.5 + 1.9
            tw += (rod((a, y0, a), (-b, y1, b), .02, 4) + rod((-a, y0, a), (b, y1, b), .02, 4) + rod((-a, y0, a), (a, y0, a), .03, 4)).rad(4)
        bl = sum(extrude([(-.1, .25), (.1, .25), (.2, 1.15), (-.2, 1.15)], .02).ry(20).rz(a) for a in range(0, 360, 30)).c("silver") + torus(.75, .02, 24, 4).rx(90).c("steel")
        return Obj(tw.c("steel") + rod((0, 0, 0), (0, 6.4, 0), .03, 5).c("steel") + box(.05, .05, 1.5).at(0, 6.4, -.4).c("steel") + extrude([(-1.2, -.1), (-.5, .0), (-.5, .15), (-1.2, .5)], .03).ry(-90).at(0, 6.4, 0).c("red") + pipe(.8, .72, .6, 14).at(1.8, 0, 0).c("gray") + cyl(.73, .5, 14).at(1.8, 0, 0).c("water") + tube([(0, .8, 0), (1.0, .8, 0), (1.3, .7, 0)], .04, 6).c("steel")).node("rotor", bl.at(0, 6.4, .45) + cyl(.12, .2, 9).rx(90).at(0, 6.4, .35).c("red"), (0, 6.4, .45)).anim("spin", {"rotor": [(i * .7, (0, 0, -90 * i)) for i in range(5)]})
    if k == 10:
        return pipe(1.2, 1.1, 1.2, 18).c("steel") + cyl(1.12, 1.0, 18).c("water") + (torus(1.21, .03, 18, 4).rep(3, 0, .55, 0)).at(0, .05, 0).c("gray") + tube([(1.0, 1.7, 0), (1.35, 1.7, 0), (1.35, 0, 0)][::-1], .04, 6).c("red") + cyl(.06, .15, 7).at(1.0, 1.55, 0).c("red")
    if k == 11:
        return box(6, 3, 5).c("white") + (box(6.02, .03, 5.02).rep(9, 0, .33, 0)).at(0, .2, 0).c("lightgray") + gable(6, 2.0, 5).at(0, 3, 0).c("white") + roof(6, 2.0, 5, .14, .35).at(0, 3, 0).c("slate") + box(6.4, .15, 1.8).at(0, .25, 3.3).c("wood") + (box(.14, 2.3, .14).cen(4, 1.95)).at(0, .4, 4.1).c("white") + beam((0, 2.9, 2.4), (0, 2.65, 4.5), 6.6, .1).c("slate") + (box(6.2, .06, .06).at(0, 1.1, 4.1) + box(.04, .7, .04).cen(24, .26).at(0, .4, 4.1)).c("white") + box(1.6, .25, .5).at(0, 0, 4.4).c("wood_light") + box(1.0, 2.1, .1).at(0, .4, 2.5).c("red") + (box(1.0, 1.1, .1).at(1.9, 1.2, 2.5).c("wood_dark") + box(.84, .94, .12).at(1.9, 1.28, 2.5).c("glass_blue")).mx() + box(1.0, 1.0, .1).at(0, 3.5, 2.5).c("wood_dark") + box(.84, .84, .12).at(0, 3.58, 2.5).c("glass_blue") + (box(1.0, 1.1, .1).c("wood_dark") + box(.84, .94, .12).at(0, .08, 0).c("glass_blue")).ry(90).at(3.0, 1.2, .8).mx() + box(.7, 2.4, .7).at(-1.8, 3.4, -1).c("brick")
    if k == 12:
        return box(1.1, 2.1, 1.1).c("wood") + (box(.04, 2.1, 1.12).cen(5, .24)).c("wood_dark") + beam((0, 2.05, -.75), (0, 2.45, .8), 1.35, .08).c("wood_dark") + box(.75, 1.8, .06).at(0, .05, .56).c("wood_light") + extrude([(.1 * math.cos(a) - .03, .1 * math.sin(a)) for a in np.linspace(1.0, 5.3, 9)] + [(.06 * math.cos(a) + .0, .075 * math.sin(a)) for a in np.linspace(5.0, 1.3, 9)], .02).at(0, 1.5, .6).c("black") + ico(.03, 0).at(.28, .9, .6).c("iron")
    if k == 13:
        return box(.9, .6, 1.0).at(0, .06, 0).c("red") + gable(.9, .4, 1.0).at(0, .66, 0).c("red") + roof(.9, .4, 1.0, .06, .12).at(0, .66, 0).c("slate") + extrude([(-.2, 0), (.2, 0), (.2, .28)] + arc2(.2, 0, 180, 7, 0, .28)[1:-1] + [(-.2, .28)], .04).at(0, .06, .5).c("black") + text("REX", .1, .02).at(0, .66, .51).c("white") + box(1.0, .06, 1.1).c("wood")
    if k == 14:
        return (box(.06, .25, .06).at(.2, 0, .2)).mx().mz().c("wood_dark") + box(.5, .3, .5, .01).at(0, .25, 0).c("white") + box(.5, .22, .5, .01).at(0, .56, 0).c("yellow") + box(.5, .22, .5, .01).at(0, .79, 0).c("white") + box(.56, .06, .56, .01).at(0, 1.01, 0).c("silver") + box(.3, .03, .02).at(0, .28, .25).c("black") + box(.4, .02, .12).at(0, .25, .3).c("wood") + (box(.12, .03, .02).at(0, .66, .255).mz() + box(.12, .03, .02).at(0, .9, .255).mz()).c("wood_dark") + sum(ico(.018, 0).sc(1, .8, 1.4).at(x, y, z) for x, y, z in ((.2, .5, .4), (-.1, .7, .45), (.35, .9, .2))).c("yellow")
    if k == 15:
        return box(.5, .08, .5, .01).c("stone") + cyl(.08, .9, 9).at(0, .08, 0).c("red") + cyl(.1, .08, 9).at(0, .95, 0).c("red") + tube([(0, .8, .05), (0, .85, .25), (0, .7, .32)], .035, 7).c("red") + tube([(0, 1.0, 0), (0, 1.12, -.1), (0, .8, -.5), (0, .5, -.6)], .02, 6).c("red") + lathe([(.12, 0), (.16, .22), (.15, .22), (.1, .02), (0, .02)], 12).at(0, .08, .33).c("wood") + cyl(.14, .01, 12).at(0, .26, .33).c("water")
    if k == 16:
        st = sum(box(.25, .03, 1.5).rx(20).at(-1 + i * .25, 2.2, 0).c("red" if i % 2 else "white") for i in range(9))
        return box(2.1, .8, .8).c("wood") + (box(.04, .8, .82).cen(9, .25)).c("wood_dark") + (box(.07, 2.4, .07).at(1.0, 0, -.4) + box(.07, 2.0, .07).at(1.0, 0, .6)).mx().c("wood_dark") + st + box(1.2, .3, .04).at(0, 1.75, .62).c("wood_light") + text("FRESH", .16, .02).at(0, 1.82, .65).c("leaf_dark") + sum(ico(.09, 1).at(-.8 + (i % 4) * .16, .86 + (i // 4 % 2) * .02, -.2 + (i // 4) * .17).c(c) for i in range(12) for c in ("red",)) + sum(ico(.13, 1).sc(1, .8, 1).at(-.05 + (i % 2) * .26, .88, -.15 + (i // 2) * .28) for i in range(4)).c("pumpkin") + sum(ico(.1, 1).at(.55 + (i % 2) * .22, .88, -.2 + (i // 2) * .2) for i in range(6)).c("lettuce")
    if k == 17:
        g = rng(2)
        st = lambda x, y, z, a: sum(cone(.012, .22, 3).rx(180).rz(a + float(g.uniform(-25, 25))).rx(float(g.uniform(-25, 25))).at(x, y, z) for _ in range(7))
        return box(.08, 2.0, .08).c("wood") + box(1.6, .07, .07).at(0, 1.42, 0).c("wood") + sect([(-.12, .85, 1.5, .4, .5), (.12, .85, 1.5, .4, .5)], .2).c("red") + box(.05, .62, .26).cen(3, .13).at(0, .86, 0).c("red_dark") + (sect([(-.09, 1.34, 1.52, .5), (.09, 1.34, 1.52, .5)], .2).at(.45, 0, 0)).mx().c("red") + sect([(-.1, .3, .88, .38, .4), (.1, .3, .88, .38, .4)], .2).c("blue_dark") + ico(.2, 1).at(0, 1.7, 0).c("wheat") + (box(.05, .05, .02).at(.07, 1.73, .18)).mx().c("black") + tube([(-.08, 1.63, .18), (0, 1.6, .2), (.08, 1.63, .18)], .008, 4).c("black") + cone(.03, .12, 5).rx(90).at(0, 1.68, .18).c("orange") + cyl(.34, .02, 14).at(0, 1.82, 0).c("wood_light") + cone(.2, .25, 12).at(0, 1.83, 0).c("wood_light") + st(.72, 1.42, 0, 90).c("straw") + st(-.72, 1.42, 0, -90).c("straw") + st(.1, .32, 0, 0).c("straw") + st(-.1, .32, 0, 0).c("straw") + box(.1, .1, .22).at(.1, 1.0, .02).c("yellow")
    if k in (18, 19):
        rail = lambda: box(2, .12, .05, .01).at(0, .3, .05) + box(2, .12, .05, .01).at(0, .7, .05)
        if k == 18:
            return (box(.12, 1.0, .12, .01).at(.95, 0, 0)).mx().c("wood_dark") + rail().c("wood")
        return Obj((box(.16, 1.3, .16, .01).at(1.08, 0, 0)).mx().c("wood_dark")).node("gate", (box(1.95, .1, .05).rep(4, 0, .26, 0).at(0, .15, 0) + (box(.08, .95, .07).at(.94, .1, 0)).mx() + beam((-.9, .2, .03), (.9, 1.0, .03), .08, .04)).c("white"), (-1.0, 0, 0)).anim("open", {"gate": [(0, (0, 0, 0)), (.8, (0, 100, 0))]})
    if k == 20:
        s = loft([[(-.9, y, -w), (.9, y, -w), (.9, y, w), (-.9, y, w)][::-1] for y, w in ((.12, .14), (.5, .28))])
        return s.c("wood") + box(1.7, .02, .48).at(0, .49, 0).c("water") + (box(.06, .5, .6).at(.85, 0, 0)).mx().c("wood_dark") + (box(1.84, .04, .05).at(0, .5, .28)).mz().c("wood_dark")
    if k == 21:
        return cyl(.3, .06, 14).c("red") + lathe([(.3, 0), (.32, .1), (.3, .1), (.28, .04), (0, .04)], 14).c("red") + cyl(.16, .4, 12).at(0, .08, 0).c("white") + cone(.2, .15, 12).at(0, .48, 0).c("red") + pipe(.29, .17, .02, 14).at(0, .05, 0).c("wheat") + torus(.05, .01, 8, 4).rx(90).at(0, .66, 0).c("silver")
    if k == 22:
        return cyl(.17, .04, 12).at(0, .3, 0).c("wood_light") + (rod((.08, .3, .05), (.16, 0, .1), .02, 6)).rad(3).c("wood")
    return (box(1.5, .04, .5).rep(2, 0, .5, 0).at(0, .3, 0) + box(1.5, .04, .5).at(0, 1.3, 0) + (box(.04, 1.05, .5).cen(4, .487)).at(0, .3, 0) + box(1.5, 1.05, .03).at(0, .3, -.25) + (box(.06, .3, .06).at(.7, 0, .2)).mx().mz() + (box(1.5, .1, .03)).rep(2, 0, .5, 0).at(0, .33, .25)).c("wood") + sum(ico(.2, 1).sc(1, .35, .9).at(-.49 + i * .49, .4 + j * .5, 0) for i in range(3) for j in range(2)).c("straw") + sum(ico(.03, 1).sc(1, 1.3, 1).at(-.49 + i * .49 + dx, .48 + j * .5, .05) for i, j, dx in ((0, 0, 0), (0, 0, .07), (2, 1, 0), (1, 1, -.05), (1, 1, .04))).c("cream")


def hay(L=1.0):
    b = box(L, .5, .55, .04).c("straw")
    g = rng(4)
    return b + b.stud(cone(.012, .07, 3), 36, 2).c("wheat") + (box(.03, .515, .565).at(L * .25, -.007, 0)).mx().c("wood")


CROPS = dict(wheat=0, corn=1, carrot=2, tomato=3, pumpkin=4, lettuce=5, potato=6, strawberry=7, sunflower=8, cotton=9, grape=10, rice=11, beet=12, onion=13, cabbage=14, watermelon=15)


@model("farm crop plant growth stage field", v={f"{n}_{s}": dict(n=n, s=s) for n in CROPS for s in (1, 2, 3)}, limit=2500)
def crop(n, s):
    """Growth stages: 1 sprout, 2 growing, 3 ripe."""
    g = rng(CROPS[n])
    if s == 1:
        c = "lime" if n in ("lettuce", "cabbage", "carrot", "rice", "wheat") else "leaf"
        if n in ("wheat", "rice", "onion", "corn"):
            return sum(cone(.012, float(g.uniform(.1, .17)), 3).rx(float(g.uniform(-15, 15))).rz(float(g.uniform(-15, 15))).at(float(g.uniform(-.12, .12)), 0, float(g.uniform(-.12, .12))) for _ in range(9)).c(c)
        return cyl(.008, .07, 5).c(c) + (leaf(.09, .03, c).rx(60).at(0, .065, 0)).rad(2)
    f = 1.0 if s == 3 else .6
    ripe = s == 3
    if n in ("wheat", "rice"):
        m = Mesh()
        c = ("wheat" if n == "wheat" else "straw") if ripe else "grass"
        for i in range(14 if ripe else 10):
            x, z = float(g.uniform(-.18, .18)), float(g.uniform(-.18, .18))
            a, b, h = float(g.uniform(-9, 9)), float(g.uniform(-9, 9)), .7 * f * float(g.uniform(.85, 1.1))
            st = cone(.012, h, 3).c("straw" if ripe else c)
            if ripe:
                st += (ico(.028, 0).sc(.8, 2.6, .8).at(0, h, 0).c(c) if n == "wheat" else tube([(0, h * .95, 0), (.05, h * 1.05, 0), (.12, h * .9, 0)], [.012, .022, .008], 4).c(c))
            m += st.rx(a).rz(b).ry(i * 40).at(x, 0, z)
        return m
    if n == "corn":
        h = 1.9 * f
        m = cyl(.03, h, 6, .015).c("leaf") + sum((tube([(0, 0, .02), (0, .22, .18), (0, .2, .42), (0, .02, .58)], [.02, .045, .035, .004], 4).sc(1, 1, 1)).ry(i * 137).at(0, .15 + i * h * .13, 0) for i in range(6)).c("leaf" if s == 2 else "leaf_dark")
        if ripe:
            m += sum((tube([(0, 0, 0), (0, .12, .03), (0, .28, .06)], [.035, .045, .012], 7).c("yellow") + tube([(0, -.02, 0), (0, .12, .02)], [.04, .05], 7).c("lime")).ry(a).at(0, y, 0) for a, y in ((20, .75), (200, .95))) + sum(rod((0, h, 0), (math.sin(a) * .1, h + .22, math.cos(a) * .1), .006, 3) for a in np.linspace(0, math.tau, 6)[:-1]).c("wheat")
        return m
    if n in ("carrot", "beet", "onion"):
        c = {"carrot": "leaf", "beet": "leaf_dark", "onion": "grass"}[n]
        m = sum(tube([(0, 0, 0), (math.sin(a) * .04 * f, .18 * f, math.cos(a) * .04 * f), (math.sin(a) * .13 * f, .3 * f, math.cos(a) * .13 * f)], [.008, .02 if n != "onion" else .012, .003], 4) for a in np.linspace(0, math.tau, 8)[:-1]).c(c)
        if n == "beet":
            m += sum(leaf(.16 * f, .05 * f, "leaf_dark").rx(25).ry(a).at(math.sin(math.radians(a)) * .06, .14 * f, math.cos(math.radians(a)) * .06) for a in range(0, 360, 72))
        return m + (dome(.045 if n == "carrot" else .065, 9, 3).at(0, -.005, 0).c({"carrot": "carrot", "beet": "maroon", "onion": "clay"}[n]) if ripe else Mesh())
    if n in ("lettuce", "cabbage"):
        c = "lime" if n == "lettuce" else "mint"
        lf = lambda r, t: extrude([(0, 0), (.09 * f, .06 * f), (.08 * f, .15 * f), (0, .19 * f), (-.08 * f, .15 * f), (-.09 * f, .06 * f)], .012).rx(t)
        m = sum(lf(0, 62).ry(a).at(0, .02, 0) for a in range(0, 360, 60)).c(c if n == "lettuce" else "leaf") + sum(lf(0, 32).ry(a + 30).at(0, .03, 0) for a in range(0, 360, 60)).c("lettuce" if n == "lettuce" else c)
        return m + (ico(.1, 1).sc(1, .85, 1).at(0, .09, 0).c("lettuce") if ripe and n == "cabbage" else ico(.055 * f, 1).at(0, .07 * f, 0).c("lettuce"))
    if n in ("tomato", "cotton", "grape"):
        h = (1.1 if n != "cotton" else .8) * f
        m = cyl(.02, h, 5, .01).c("leaf") + sum(leaf(.22 * f, .07 * f, "leaf" if i % 2 else "leaf_dark").rx(60 + (i % 3) * 12).ry(i * 137).at(0, .12 + i * h / 13, 0) for i in range(12))
        if n != "cotton":
            m += box(.03, h + .1, .03).at(.04, 0, -.03).c("wood") + (box(.5, .02, .02).at(.04, h * .8, -.03).c("wood") if n == "grape" else Mesh())
        if ripe:
            P = [(math.sin(i * 2.4) * .13, .3 + i * .1, math.cos(i * 2.4) * .13) for i in range(7)]
            m += sum(ico(.05, 1).at(*p) for p in P).c("tomato") if n == "tomato" else (sum(ico(.055, 1).jit(.006, i).at(p[0] * 1.2, .35 + i * .07, p[2] * 1.2) for i, p in enumerate(P)).c("snow") if n == "cotton" else sum(sum(ico(.024, 0).at(math.sin(j * 2.4) * .03 * (1 - j / 11), -j * .013, math.cos(j * 2.4) * .03 * (1 - j / 11)) for j in range(10)).at(p[0], p[1] + .15, p[2]) for p in P[1:6]).c("grape"))
        return m
    if n in ("pumpkin", "watermelon", "strawberry", "potato"):
        R = {"pumpkin": .4, "watermelon": .4, "strawberry": .22, "potato": .25}[n] * (1 if ripe else .7)
        m = sum((leaf(R * .7, R * .3, "leaf" if i % 2 else "leaf_dark").rx(65 - (i % 3) * 14)).ry(i * 45).at(math.sin(i * .79) * R * .3, .05 + .06 * (i % 2) * f, math.cos(i * .79) * R * .3) for i in range(9))
        if n == "potato":
            m += cyl(.015, .25 * f, 5).c("leaf") + sum(leaf(.14, .05, "leaf").rx(50).ry(i * 90).at(0, .22 * f, 0) for i in range(4)) + (sum(ico(.018, 0).at(math.sin(a) * .03, .27 * f, math.cos(a) * .03) for a in (0, 2, 4)).c("white") + sum(ico(.05, 1).sc(1.3, .7, 1).at(x, .015, z) for x, z in ((.16, .1), (-.14, .13), (.02, -.18))).c("sand") if ripe else Mesh())
        elif n == "strawberry":
            m += (sum((cone(.028, .055, 7).rx(180).at(0, .055, 0).c("red") + cone(.02, .012, 5).at(0, .052, 0).c("leaf")).at(math.sin(a) * .17, .01, math.cos(a) * .17) for a in (0, 1.4, 2.6, 3.9, 5.1)) if ripe else sum(ico(.018, 0).at(math.sin(a) * .1, .1, math.cos(a) * .1) for a in (0, 2, 4)).c("white"))
        else:
            m += tube(curve([(0, .03, 0), (.25, .05, .1), (.35, .03, .35), (.1, .04, .5)]), .012, 4).c("leaf") + ico(.03, 0).at(.1, .06, .5).c("yellow")
            if ripe:
                m += (sum(ico(.17, 1).sc(.6, .85, 1).at(0, .15, .1).ry(a) for a in range(0, 360, 60)).c("pumpkin") + tube([(0, .27, 0), (.02, .36, .02)], [.03, .02], 5).c("moss")).at(.28, 0, -.12) if n == "pumpkin" else ico(.2, 2).sc(1.3, .9, 1).at(.3, .17, -.1).c("green").cif("lime", lambda x, y, z: math.sin(math.atan2(y - .17, z + .1) * 7) > .4)
        return m
    h = 1.6 * f
    m = cyl(.025, h, 6, .02).c("leaf") + sum(leaf(.3 * f, .11 * f, "leaf" if i % 2 else "leaf_dark").rx(65).ry(i * 137).at(0, .2 + i * h / 9, 0) for i in range(7))
    if ripe:
        return m + (sum(extrude([(-.03, .1), (.03, .1), (.04, .2), (0, .27), (-.04, .2)], .008).rz(a) for a in range(0, 360, 24)).c("yellow") + cyl(.12, .05, 14).at(0, -.02, 0).rx(90).c("wood_dark") + dome(.09, 12, 2, .02).at(0, .025, 0).rx(90).c("bark")).rx(-15).at(0, h, .04)
    return m + ico(.06, 1).at(0, h, 0).c("lime")


@model("farm field soil ground tile", v={n: dict(k=i) for i, n in enumerate(("tilled", "watered", "seeded", "raised_bed", "raised_bed_veg", "path", "wheat", "corn", "orchard_apple", "orchard_orange", "vine_row", "flowerbed", "rice_paddy", "compost", "hay_bale", "hay_round", "hay_pile", "hay_stack", "feed_sack", "seed_bag", "milk_can", "apple_basket", "egg_crate", "honey_jar", "wool_bale", "manure"))}, limit=9000)
def farmland(k):
    row = lambda c: box(1.96, .06, 1.96).c("bark") + sum(tube([(-.98, 0, 0), (.98, 0, 0)], .15, 8).sc(1, .7, 1).at(0, .05, -.72 + i * .48) for i in range(4)).c(c)
    if k in (0, 1, 2):
        return row("wood_dark" if k != 1 else "bark").ctop("wood_dark" if k != 1 else "bark", .2) + (sum(ico(.022, 0).at(-.8 + j * .4, .155, -.72 + i * .48) for i in range(4) for j in range(5)).c("wheat") if k == 2 else Mesh())
    if k in (3, 4):
        b = (box(1.8, .3, .06, .01).at(0, 0, .57).mz() + box(.06, .3, 1.2, .01).at(.87, 0, 0).mx()).c("wood") + (box(.09, .34, .09).at(.86, 0, .56)).mx().mz().c("wood_dark") + box(1.7, .26, 1.1).c("bark")
        return b if k == 3 else b + sum(crop("lettuce", 3).sc(.8).at(-.6 + i * .4, .26, .3) for i in range(4)) + sum(crop("carrot", 3).at(-.6 + i * .3, .26, -.05) for i in range(5)) + sum(crop("tomato", 3).sc(.7).at(-.5 + i * .5, .26, -.36) for i in range(3))
    if k == 5:
        g = rng(3)
        return box(2, .05, 2).c("sand") + sum(cyl(float(g.uniform(.12, .2)), .03, 7).at(-.8 + (i % 4) * .53 + float(g.uniform(-.06, .06)), .04, -.8 + (i // 4) * .53 + float(g.uniform(-.06, .06))) for i in range(16)).c("stone")
    if k in (6, 7):
        n = "wheat" if k == 6 else "corn"
        q = 5 if k == 6 else 3
        g = rng(1)
        return row("wood_dark") + sum(crop(n, 3).ry(float(g.uniform(0, 360))).at(-.8 + i * 1.6 / (q - 1), .1, -.72 + j * .48) for i in range(q) for j in range(4 if k == 7 else 4) if not (k == 6 and (i + j) % 2))
    if k in (8, 9):
        c = "red" if k == 8 else "orange"
        cr = ico(.95, 2).sc(1, .85, 1).jit(.07, 3).at(0, 1.95, 0)
        return tube([(0, 0, 0), (.05, .7, 0), (0, 1.5, 0)], [.14, .1, .07], 7).c("bark") + (rod((0, 1.0, 0), (.4, 1.6, .1), .05, 5)).mx().c("bark") + cr.c("leaf" if k == 8 else "leaf_dark") + cr.stud(ico(.08, 1), 22, 4, lambda x, y, z: y < 2.5).c(c) + cyl(.6, .04, 14).c("bark")
    if k == 10:
        return (box(.08, 1.6, .08).at(.95, 0, 0) + box(.08, 1.6, .08).at(0, 0, 0)).mx().c("wood") + rod((-1, 1.4, 0), (1, 1.4, 0), .01, 4).c("steel") + rod((-1, .8, 0), (1, .8, 0), .01, 4).c("steel") + sum((tube(curve([(0, 0, 0), (.04, .5, .03), (-.03, .9, 0), (.05, 1.4, 0)]), .03, 5).c("bark")).at(x, 0, 0) for x in (-.5, .5)) + sum(leaf(.24, .11, "leaf" if i % 3 else "leaf_dark").rx(30 + i % 4 * 25).ry(i * 73).at(-.9 + i * .06, .75 + (i * 7 % 9) * .09, 0) for i in range(31)) + sum(sum(ico(.03, 0).at(math.sin(j * 2.4) * .045 * (1 - j / 13), -j * .016, math.cos(j * 2.4) * .045 * (1 - j / 13)) for j in range(12)).at(x, y, z) for x, y, z in ((-.7, 1.0, .12), (-.3, 1.2, -.12), (.1, .95, .13), (.45, 1.15, .1), (.8, 1.0, -.1))).c("grape")
    if k == 11:
        cs = ("red", "yellow", "hotpink", "violet", "white", "orange")
        fl = lambda c, h: cyl(.008, h, 4).c("leaf") + (extrude([(0, 0), (.022, .03), (0, .055), (-.022, .03)], .008).rx(65)).rad(6).at(0, h, 0).c(c) + ico(.02, 0).at(0, h + .01, 0).c("yellow" if c != "yellow" else "wood") + leaf(.09, .02).rx(50).ry(40).at(0, h * .3, 0)
        return (box(1.8, .12, .08, .02).at(0, 0, .4).mz() + box(.08, .12, .88, .02).at(.88, 0, 0).mx()).c("stone") + box(1.7, .1, .8).c("bark") + sum(fl(cs[(i + j) % 6], .2 + .05 * ((i * 3 + j) % 3)).ry(i * 40).at(-.7 + i * .2, .1, -.27 + j * .27) for i in range(8) for j in range(3))
    if k == 12:
        return box(2, .06, 2).c("bark") + (box(2, .16, .14, .03).at(0, 0, .93).mz() + box(.14, .16, 2, .03).at(.93, 0, 0).mx()).c("grass") + box(1.74, .05, 1.74).at(0, .06, 0).c("water") + sum(crop("rice", 2).sc(.7).at(-.6 + i * .4, .05, -.6 + j * .4) for i in range(4) for j in range(4))
    if k == 13:
        g = rng(5)
        return ((box(1.2, .09, .04).rep(5, 0, .17, 0).at(0, .05, .58)).mz() + (box(.04, .09, 1.2).rep(5, 0, .17, 0).at(.58, .05, 0)).mx()).c("wood") + (box(.09, .95, .09).at(.55, 0, .55)).mx().mz().c("wood_dark") + ico(.6, 2).sc(.88, .7, .88).jit(.03, 1).at(0, .4, 0).c("bark") + sum((ico(.05, 0) if i % 2 else leaf(.12, .04, "leaf").rx(80)).at(float(g.uniform(-.35, .35)), .76, float(g.uniform(-.35, .35))).c(("orange", "leaf", "red", "lime", "wheat")[i % 5]) for i in range(16))
    if k == 14:
        return hay()
    if k == 15:
        return cyl(.65, 1.2, 18).at(0, -.6, 0).rz(90).at(0, .65, 0).c("straw") + (torus(.655, .015, 18, 4).rz(90).cen(4, .3)).at(0, .65, 0).c("wheat") + sum((tube([(.605, .65 + math.sin(a) * a * .03, math.cos(a) * a * .03) for a in np.linspace(1, 19, 40)], .012, 3)).flip("x") if q else tube([(.605, .65 + math.sin(a) * a * .03, math.cos(a) * a * .03) for a in np.linspace(1, 19, 40)], .012, 3) for q in (0, 1)).c("wood")
    if k == 16:
        m = ico(.9, 2).sc(1, .6, 1).jit(.05, 2).at(0, .1, 0).map(lambda x, y, z: (x, max(0, y), z)).c("straw")
        return m + m.stud(cone(.015, .16, 3), 90, 3, lambda x, y, z: y > .05).c("wheat") + (cyl(.018, 1.4, 6).c("wood") + (box(.3, .03, .03).at(0, 1.4, 0) + (cone(.012, .3, 4).at(.13, 1.42, 0)).mx() + cone(.012, .3, 4).at(0, 1.42, 0)).c("iron")).rx(180).at(0, 1.7, 0).rz(-14).at(.2, 0, .3)
    if k == 17:
        return sum(hay().at(x, y, z) for x, y, z in ((-.52, 0, 0), (.52, 0, 0), (0, .5, 0), (-.52, 0, -.58), (.52, 0, -.58), (0, .5, -.58))) + hay().ry(25).at(.0, 1.0, -.3)
    if k in (18, 19):
        c, t, q = ("cream", "FEED", "red") if k == 18 else ("sand", "SEED", "leaf_dark")
        return loft([[(-w, y, d), (w, y, d), (w, y, -d), (-w, y, -d)] for y, w, d in ((0, .2, .12), (.1, .24, .15), (.45, .23, .14), (.6, .19, .06), (.66, .21, .05))]).c(c) + box(.3, .16, .01).at(0, .22, .148).c(q) + text(t, .1, .01).at(0, .25, .155).c("white") + tube([(-.19, .605, .05), (.19, .605, .05)], .012, 4).c("wood")
    if k == 20:
        return lathe([(.17, 0), (.18, .02), (.18, .4), (.1, .52), (.1, .58), (.13, .62), (0, .62)], 14).c("silver") + cyl(.135, .05, 14, .11).at(0, .62, 0).c("gray") + (tube([(.17, .42, 0), (.24, .44, 0), (.24, .32, 0), (.18, .3, 0)], .012, 5)).mx().c("gray") + torus(.18, .008, 14, 4).at(0, .1, 0).c("gray")
    if k == 21:
        return lathe([(.17, 0), (.24, .26), (.25, .26), (.25, .29), (.22, .29), (.16, .03), (0, .03)], 14).c("wood_light") + torus(.245, .012, 14, 4).at(0, .15, 0).sc(.9, 1, .9).c("wood") + tube([(-.24, .27, 0), (-.18, .5, 0), (.18, .5, 0), (.24, .27, 0)], .012, 5).c("wood") + sum(ico(.05, 1).at(math.sin(i * 2.4) * .13 * (i < 8), .28 + (i > 7) * .06 + i % 2 * .01, math.cos(i * 2.4) * .13 * (i < 8)).c("red" if i % 3 else "lime") for i in range(9))
    if k == 22:
        return (box(.5, .1, .02).at(0, 0, .16).mz() + box(.02, .1, .32).at(.24, 0, 0).mx() + box(.5, .02, .32)).c("wood_light") + ico(.27, 1).sc(.9, .2, .55).at(0, .06, 0).c("straw") + sum(ico(.032, 1).sc(1, 1.3, 1).rz(70).ry(i * 50).at(-.17 + (i % 5) * .085, .1, -.08 + (i // 5) * .08).c("cream" if i % 3 else "wheat") for i in range(15))
    if k == 23:
        return lathe([(.06, 0), (.08, .03), (.08, .12), (.06, .15)], 12).c("amber") + cyl(.065, .02, 12).at(0, .15, 0).c("cream") + (cyl(.008, .2, 6).c("wood_light") + sum(torus(.022, .007, 8, 4).at(0, i * .014, 0) for i in range(4)).c("wood_light")).rz(-60).at(.12, .03, .05) + extrude(ngon(6, .035), .01).at(0, .07, .078).c("yellow")
    if k == 24:
        return box(.7, .5, .5, .1).jit(.01, 1).c("snow") + (box(.04, .515, .515).at(.18, -.007, 0)).mx().c("wood") + (box(.715, .515, .04).at(0, -.007, 0)).c("wood")
    return ico(.45, 1).sc(1.1, .5, 1).jit(.05, 3).at(0, .05, 0).map(lambda x, y, z: (x, max(0, y), z)).c("bark") + ico(.25, 1).sc(1, .7, 1).jit(.03, 2).at(.05, .25, 0).c("wood_dark") + sum(ico(.012, 0).at(math.sin(i * 1.9) * .35, .35 + i % 3 * .08, math.cos(i * 1.9) * .35) for i in range(5)).c("black")


@model("farm tool garden equipment", v={n: dict(k=i) for i, n in enumerate(("watering_can", "pitchfork", "rake", "spade", "trowel", "pruner", "axe_garden", "hoe_garden", "scythe", "basket", "wheelbarrow_red", "hose_reel", "sprinkler", "lawnmower", "bucket_metal", "gloves", "seed_packet", "flower_pots", "gnome", "birdhouse", "birdbath", "garden_arch", "trellis", "swing_bench", "rubber_boots", "lantern_barn"))}, limit=3000)
def farm_tool(k):
    han = lambda h=1.3: cyl(.018, h, 7).c("wood_light")
    if k == 0:
        return cyl(.12, .22, 12, .11).c("teal") + tube([(0, .05, .1), (0, .18, .26), (0, .3, .34)], [.03, .022, .02], 7).c("teal") + (cyl(.06, .015, 10, .05).at(0, 0, 0)).rx(45).at(0, .305, .345).c("silver") + tube([(0, .2, -.1), (0, .3, -.17), (0, .2, -.22), (0, .06, -.115)], .013, 5).c("teal") + tube([(0, .21, .09), (0, .32, .03), (0, .32, -.04), (0, .21, -.09)], .012, 5).c("teal")
    if k == 1:
        return han(1.2).at(0, .35, 0) + box(.02, .1, .02).at(0, .28, 0).c("iron") + tube([(-.1, 0, 0), (-.1, .25, 0), (0, .3, 0), (.1, .25, 0), (.1, 0, 0)], .008, 5).c("iron") + (rod((.035, .0, 0), (.035, .28, 0), .008, 5)).mx().c("iron")
    if k == 2:
        return han(1.4).at(0, .05, 0) + box(.4, .03, .03).at(0, .04, 0).c("red") + (box(.012, .012, .08).cen(9, .045)).at(0, .035, .05).c("red")
    if k == 3:
        return han(1.0).at(0, .32, 0) + extrude([(-.09, .32), (.09, .32), (.09, .1), (0, 0), (-.09, .1)], .012).c("steel") + tube([(-.05, 1.42, 0), (-.05, 1.36, 0), (0, 1.31, 0), (.05, 1.36, 0), (.05, 1.42, 0), (-.05, 1.42, 0)], .012, 5).c("wood")
    if k == 4:
        return cyl(.015, .12, 7).at(0, .17, 0).c("red") + rod((0, .12, 0), (0, .18, 0), .006, 5).c("steel") + extrude([(-.03, .12), (.03, .12), (.032, .05), (0, 0), (-.032, .05)], .006).c("steel")
    if k == 5:
        bl = extrude([(0, 0), (.015, .005), (.02, .05), (.005, .08), (-.005, .03)], .006).c("steel") + tube([(0, 0, 0), (-.03, -.05, 0), (-.03, -.13, 0)], .008, 5).c("red")
        return (bl.rz(-8) + bl.flip("x").at(0, 0, .006).rz(8) + cyl(.008, .02, 8).rx(90).at(0, 0, -.007).c("silver")).at(0, .13, 0)
    if k == 6:
        return han(.7) + extrude([(-.03, .6), (.03, .6), (.03, .7), (-.03, .7)], .05).c("steel") + extrude([(.02, .61), (.12, .55), (.14, .65), (.12, .75), (.02, .69)], .02).c("steel")
    if k == 7:
        return han(1.3).at(0, .05, 0) + rod((0, .05, 0), (0, .02, .08), .01, 5).c("iron") + box(.16, .012, .1).rx(35).at(0, .0, .12).c("iron")
    if k == 8:
        return tube([(0, 0, 0), (.03, .5, 0), (-.02, 1.1, 0), (0, 1.5, 0)], .018, 6).c("wood_light") + rod((0, .9, 0), (.12, .92, .05), .013, 5).c("wood") + extrude([(0, 0)] + [(math.cos(a) * .8 - .75, math.sin(a) * .5) for a in np.linspace(.05, 1.1, 8)] + [(math.cos(a) * .72 - .75, math.sin(a) * .42) for a in np.linspace(1.1, .1, 8)], .01).flip("x").rz(-15).at(0, 1.47, 0).c("steel")
    if k == 9:
        return lathe([(.14, 0), (.19, .16), (.2, .16), (.2, .18), (.18, .18), (.13, .02), (0, .02)], 14).sc(1.3, 1, 1).c("wood_light") + (torus(.165, .006, 14, 4).at(0, .06, 0) + torus(.18, .006, 14, 4).at(0, .12, 0)).sc(1.3, 1, 1).c("wood") + tube([(0, .17, -.18), (0, .36, -.12), (0, .36, .12), (0, .17, .18)], .01, 5).c("wood")
    if k == 10:
        return loft([[(-w, y, z0), (w, y, z0), (w, y, z1), (-w, y, z1)] for y, w, z0, z1 in ((.3, .18, .35, -.15), (.6, .32, .62, -.35))]).c("red") + box(.56, .02, .85).at(0, .59, .13).c("bark") + (rod((.16, .28, .5), (.26, .55, -1.0), .02, 6)).mx().c("wood_light") + cyl(.17, .08, 14).at(0, -.04, 0).rz(90).at(0, .17, .52).c("black") + cyl(.07, .09, 10).at(0, -.045, 0).rz(90).at(0, .17, .52).c("silver") + (rod((.07, .17, .52), (.16, .3, .35), .015, 5) + rod((.2, .32, -.2), (.22, 0, -.28), .018, 5)).mx().c("steel")
    if k == 11:
        return (rod((.14, 0, .15), (.14, .5, 0), .015, 5) + rod((.14, 0, -.15), (.14, .5, 0), .015, 5)).mx().c("steel") + (cyl(.22, .02, 14).at(0, .13, 0).rz(-90)).at(0, .3, 0).mx().c("red") + sum(torus(.12 + j * .035, .018, 16, 5).rz(90).at(-.08 + i * .04, .3, 0) for i in range(5) for j in range(2)).c("green") + tube([(.0, .15, .1), (.0, .03, .3), (.1, .02, .5)], .018, 5).c("green") + cyl(.025, .06, 7).rx(90).at(.1, .02, .5).c("yellow")
    if k == 12:
        return Obj(box(.3, .02, .06).c("green") + box(.06, .02, .3).c("green") + cyl(.02, .12, 7).c("brass")).node("arm", tube([(-.15, .13, .02), (-.08, .13, 0), (.08, .13, 0), (.15, .13, -.02)], .009, 5).c("brass") + cyl(.02, .02, 7).at(0, .12, 0).c("brass") + sum(ico(.01, 0).at(s * (.17 + i * .06), .15 + .05 * math.sin(i * .9), -s * (.03 + i * .02)) for i in range(5) for s in (1, -1)).c("ice"), (0, .13, 0)).anim("spin", {"arm": [(i * .2, (0, 90 * i, 0)) for i in range(5)]})
    if k == 13:
        return box(.48, .14, .6, .04).at(0, .08, 0).c("red") + box(.24, .16, .26, .03).at(0, .22, .05).c("black") + cyl(.07, .03, 10).at(0, .38, .05).c("silver") + (cyl(.09, .05, 12).at(0, -.025, 0).rz(90).at(.26, .09, .24) + cyl(.09, .05, 12).at(0, -.025, 0).rz(90).at(.26, .09, -.24)).mx().c("black") + (rod((.2, .2, -.25), (.2, .95, -.75), .013, 6)).mx().c("silver") + rod((-.2, .95, -.75), (.2, .95, -.75), .018, 6).c("black") + loft([[(-w, y, z), (w, y, z), (w, y + h, z), (-w, y + h, z)] for z, w, y, h in ((-.3, .16, .1, .15), (-.75, .2, .1, .32))]).c("leaf_dark")
    if k == 14:
        return lathe([(.1, 0), (.14, .25), (.15, .25), (.15, .265), (.13, .265), (.09, .015), (0, .015)], 14).c("silver") + tube([(-.145, .25, 0), (-.11, .37, 0), (.11, .37, 0), (.145, .25, 0)], .006, 4).c("gray") + (torus(.118, .004, 14, 4).at(0, .1, 0)).c("gray")
    if k == 15:
        g = lambda: box(.08, .1, .025, .01).at(0, .06, 0).c("green") + (box(.018, .07, .022, .007).cen(4, .02)).at(0, .15, 0).c("green") + box(.02, .06, .022, .007).rz(-35).at(.045, .1, 0).c("green") + box(.085, .05, .03, .008).at(0, .01, 0).c("cream")
        return g().rx(-90).at(-.06, .015, .08) + g().flip("x").rx(-90).ry(15).at(.08, .015, .08)
    if k == 16:
        return box(.1, .15, .004).c("cream") + box(.1, .035, .005).at(0, .115, 0).c("leaf_dark") + text("SEEDS", .018, .003).at(0, .124, .0025).c("white") + tube([(0, .02, .003), (0, .06, .004)], [.001, .013], 6).c("carrot") + (leaf(.04, .008, "leaf")).rz(0).at(0, .06, .004) + leaf(.035, .008, "leaf").rz(30).at(0, .06, .004) + leaf(.035, .008, "leaf").rz(-30).at(0, .06, .004)
    if k == 17:
        p = lambda r: lathe([(r * .7, 0), (r * .95, r * 1.3), (r * 1.08, r * 1.3), (r * 1.08, r * 1.6), (r * .9, r * 1.6), (r * .85, r * 1.35), (0, r * 1.35)], 12)
        return p(.12).c("clay") + cyl(.1, .01, 12).at(0, .165, 0).c("bark") + sum(leaf(.18, .04, "leaf").rx(25).ry(a).at(0, .17, 0) for a in range(0, 360, 60)) + p(.08).rx(90).at(.22, .08, .0).c("clay") + p(.08).rx(90).at(.22, .08, .05).c("clay") + p(.1).at(-.24, 0, .03).c("clay") + ico(.03, 0).at(0, .38, 0).c("hotpink") + rod((0, .17, 0), (0, .36, 0), .006, 4).c("leaf")
    if k == 18:
        return cyl(.1, .03, 10).c("leaf") + (box(.06, .04, .1, .015).at(.035, .02, .02)).mx().c("wood_dark") + lathe([(.06, .05), (.09, .1), (.08, .22), (.05, .27), (0, .28)], 11).c("blue") + pipe(.095, .08, .02, 11).at(0, .13, 0).c("black") + (tube([(.07, .23, 0), (.12, .17, .02), (.09, .13, .08)], .02, 6)).mx().c("blue") + ico(.06, 1).at(0, .31, 0).c("skin1") + cone(.06, .15, 8).rx(180).at(0, .32, .035).c("white") + ico(.018, 1).at(0, .315, .06).c("skin2") + (ico(.006, 0).at(.02, .335, .053)).mx().c("black") + cone(.07, .2, 11).at(0, .34, 0).c("red")
    if k == 19:
        return cyl(.03, 1.5, 7).c("wood") + box(.24, .26, .22).at(0, 1.5, 0).c("sky") + gable(.24, .13, .22).at(0, 1.76, 0).c("sky") + roof(.24, .13, .22, .025, .05).at(0, 1.76, 0).c("red") + cyl(.04, .02, 12).rx(90).at(0, 1.66, .105).c("black") + cyl(.008, .07, 5).rx(90).at(0, 1.58, .11).c("wood") + box(.3, .02, .28).at(0, 1.49, 0).c("white")
    if k == 20:
        return lathe([(.2, 0), (.2, .05), (.08, .1), (.06, .5), (.1, .6), (.35, .68), (.37, .74), (.33, .74), (.1, .66), (0, .66)], 16).c("stone") + cyl(.3, .01, 16).at(0, .71, 0).c("water") + (ico(.04, 1).sc(.9, .9, 1.3) + ico(.028, 1).at(0, .035, .045) + cone(.009, .02, 4).rx(90).at(0, .035, .07)).at(.3, .78, .1).c("blue")
    if k == 21:
        ar = [(1.0 * math.cos(a), 1.4 + 1.0 * math.sin(a)) for a in np.linspace(0, math.pi, 11)]
        P = [(1.0, 0)] + ar + [(-1.0, 0)]
        fr = tube([(x, y, .3) for x, y in P], .03, 5).mz() + sum(rod((x, y, -.3), (x, y, .3), .02, 4) for x, y in [(1, .4), (1, .9), (-1, .4), (-1, .9)] + ar)
        g = rng(3)
        return fr.c("white") + sum(leaf(.18, .07, "leaf" if i % 2 else "leaf_dark").rx(float(g.uniform(20, 120))).ry(float(g.uniform(0, 360))).at(x, y, float(g.uniform(-.3, .3))) for i in range(70) for x, y in [ar[int(g.integers(11))] if i % 3 else ((1, float(g.uniform(.1, 1.4))) if i % 2 else (-1, float(g.uniform(.1, 1.4))))]) + sum(ico(.05, 0).at(ar[i % 11][0] * 1.04, ar[i % 11][1] * 1.02, -.25 + (i * 5 % 7) * .08) for i in range(16)).c("hotpink")
    if k == 22:
        return (box(.03, 1.6, .02).cen(5, .25) + box(1.1, .03, .02).rep(5, 0, .32, 0).at(0, .2, .012)).c("wood_light") + sum(leaf(.16, .06, "leaf" if i % 2 else "leaf_dark").rx(10 + i % 5 * 8).rz(i * 47).at(-.5 + (i * 7 % 11) * .1, .15 + (i * 5 % 13) * .09, .04) for i in range(26)) + sum(ico(.035, 0).at(-.4 + (i * 3 % 7) * .13, .4 + i * .13, .07) for i in range(8)).c("violet")
    if k == 23:
        return Obj((beam((.95, 0, .5), (.95, 2.0, 0), .08) + beam((.95, 0, -.5), (.95, 2.0, 0), .08) + beam((.95, .8, .3), (.95, .8, -.3), .06)).mx().c("wood") + box(2.1, .1, .1).at(0, 1.98, 0).c("wood")).node("seat", (box(1.4, .03, .09).cen(4, 0, 0, .11).at(0, .5, .02) + (box(1.4, .08, .03).rep(4, 0, .11, -.02).at(0, .58, -.2)) + (box(.05, .3, .45).at(.7, .5, 0)).mx()).c("wood_light") + (rod((.7, .78, .18), (.7, 1.98, 0), .008, 4) + rod((.7, .95, -.24), (.7, 1.98, 0), .008, 4)).mx().c("steel"), (0, 2.0, 0)).anim("swing", {"seat": [(0, (10, 0, 0)), (.9, (-10, 0, 0)), (1.8, (10, 0, 0))]})
    if k == 24:
        bt = sect([(-.05, .0, .1, .09, .08), (.02, 0, .09, .09, .07), (.12, 0, .06, .09, .06), (.17, 0, .035, .06, .03)], .3) + cyl(.045, .26, 10, .055).at(0, .06, -.01) + pipe(.058, .045, .02, 10).at(0, .31, -.01)
        return (bt.at(.07, 0, 0) + bt.at(-.07, 0, .03)).c("yellow") + (box(.095, .015, .24).at(.07, -.008, .06) + box(.095, .015, .24).at(-.07, -.008, .09)).c("wood_dark")
    return cyl(.09, .05, 12).c("red") + cyl(.07, .02, 12).at(0, .05, 0).c("red") + lathe([(.05, .07), (.07, .14), (.05, .22)], 12).c("glass") + cone(.02, .07, 6).at(0, .09, 0).c("glow_orange") + cone(.07, .06, 12).at(0, .22, 0).c("red") + (rod((.085, .05, 0), (.075, .25, 0), .006, 4)).mx().c("silver") + tube([(-.075, .25, 0), (-.05, .36, 0), (.05, .36, 0), (.075, .25, 0)], .005, 4).c("silver")
