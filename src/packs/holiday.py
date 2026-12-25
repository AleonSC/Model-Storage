"""Holidays and celebrations: Christmas, New Year, Easter, Valentine, birthday, wedding, Hanukkah, Lunar New Year, Thanksgiving, summer and fireworks."""
from font import text
from kit import *


def gift(w, h, d, c, r, bow=True):
    m = box(w, h, d, .004).c(c) + (box(w * .16, h + .004, d + .004).at(0, -.002, 0) + box(w + .004, h + .004, d * .16 * w / d).at(0, -.002, 0)).c(r) + box(w * 1.05, h * .16, d * 1.05, .004).at(0, h * .86, 0).c(c) + (box(w * .165, h * .17, d * 1.06).at(0, h * .86, 0) + box(w * 1.06, h * .17, w * .165).at(0, h * .86, 0)).c(r)
    q = w * .5
    if bow:
        m += (tube(curve([(0, 0, 0), (q * .35, q * .3, 0), (q * .7, q * .25, 0), (q * .55, q * .02, 0)], 1, True), q * .07, 4, loop=True).sc(1, 1, 2)).at(0, h * 1.03, 0).mx().c(r) + ico(q * .14, 1).at(0, h * 1.05, 0).c(r)
    return m


def fir(h, r, n=5, c="pine", snow=False, k=10):
    m = cyl(r * .16, h * .2, 8).c("bark")
    for i in range(n):
        t = i / n
        y = h * (.12 + .8 * t)
        q = r * (1 - t * .85)
        a = [(math.sin(j * math.pi / k) * q * (1 if j % 2 else .78), y - (.06 * h / n if j % 2 else -.02), math.cos(j * math.pi / k) * q * (1 if j % 2 else .78)) for j in range(2 * k)]
        cn = loft([a, [(x * .25, y + h * 1.12 / n, z * .25) for x, _, z in a]])
        cn = cn if cn.volume() > 0 else Mesh(cn.v, cn.f[:, ::-1], cn.col, cn.sm)
        m += cn.c(c) if not snow else cn.c(c).ctop("snow", .35) if i % 2 == 0 else cn.c(c)
    return m + cone(r * .16, h * .14, 8).at(0, h * .9, 0).c(c)


@model("christmas winter holiday", v={n: dict(k=i) for i, n in enumerate(("tree", "tree_plain", "tree_snowy", "tree_small", "tree_gold", "gift_red", "gift_green", "gift_blue", "gift_gold", "gift_tall", "gift_pile", "sack", "sleigh", "cracker", "snowman", "snowman_family", "stocking", "wreath", "candy_cane", "candy_cane_big", "bauble_red", "bauble_gold", "bauble_blue", "star_top", "bell", "bells_holly", "holly", "mistletoe", "lights", "santa_hat", "elf_hat", "elf_shoes", "nutcracker", "gingerbread_man", "gingerbread_house", "fireplace", "snow_globe", "candle_advent", "snowflake", "ice_rink", "snow_fort", "snowball_pile", "sled", "mug_cocoa", "milk_cookies", "mailbox_santa", "north_pole", "workshop", "train_toy", "toy_soldier", "polar_bear", "penguin_scarf", "igloo", "icicles", "santa_stop"))}, limit=9000)
def christmas(k):
    baub = lambda c, r=.04: ico(r, 1).c(c) + cyl(r * .25, r * .25, 7).at(0, r * .95, 0).c("gold") + torus(r * .16, r * .05, 7, 3).rx(90).at(0, r * 1.3, 0).c("gold")
    star_ = lambda s=1: extrude(star(5, .12 * s, .055 * s), .04 * s, .012 * s).c("gold")

    def decor(h, r, cs, n):
        m = Mesh()
        for i in range(n):
            t = (i + .5) / n
            a = i * 2.4
            q = r * (1 - t * .85) * .93
            m += baub(cs[i % len(cs)], r * .055).at(math.sin(a) * q, h * (.13 + .78 * t), math.cos(a) * q)
        return m
    def tins(h, r, c, turns=6):
        n = turns * 14
        return tube([(math.sin(t * turns * math.tau) * r * (1 - t * .85) * .9, h * (.15 + .78 * t), math.cos(t * turns * math.tau) * r * (1 - t * .85) * .9) for t in np.linspace(0, .97, n)], r * .018, 4).c(c)
    if k == 0:
        return fir(2.4, .9, 6) + decor(2.4, .9, ("red", "gold", "blue", "hotpink"), 44) + tins(2.4, .9, "glow_yellow") + star_(1.5).at(0, 2.55, 0) + gift(.35, .25, .3, "red", "gold").at(.6, 0, .65) + gift(.25, .3, .25, "blue", "white").at(-.55, 0, .7) + gift(.4, .16, .28, "green", "red").ry(30).at(.0, 0, .95) + cyl(1.0, .02, 20).c("red")
    if k == 1:
        return fir(2.4, .9, 6)
    if k == 2:
        return fir(2.8, 1.0, 6, "pine", True) + ico(1.0, 1).sc(1, .12, 1).c("snow")
    if k == 3:
        return fir(.7, .25, 5).at(0, .14, 0) + cyl(.09, .16, 10, .11).c("red") + decor(.7, .25, ("gold", "red"), 14).at(0, .14, 0) + star_(.5).at(0, .87, 0)
    if k == 4:
        return fir(2.4, .8, 6, "white") + decor(2.4, .8, ("gold", "amber", "silver"), 40) + tins(2.4, .8, "gold", 5) + star_(1.5).at(0, 2.55, 0) + cyl(.3, .25, 12, .36).c("gold")
    G = {5: (.35, .25, .35, "red", "white"), 6: (.35, .25, .35, "green", "red"), 7: (.35, .25, .35, "blue", "silver"), 8: (.35, .25, .35, "gold", "red"), 9: (.22, .55, .22, "purple", "yellow")}
    if k in G:
        return gift(*G[k])
    if k == 10:
        return sum(gift(w, h, d, c, r).ry(a).at(x, y, z) for w, h, d, c, r, a, x, y, z in ((.4, .3, .4, "red", "gold", 0, 0, 0, 0), (.3, .2, .25, "green", "white", 20, .4, 0, .1), (.25, .35, .25, "blue", "yellow", -15, -.38, 0, .05), (.3, .2, .3, "hotpink", "white", 30, 0, .32, 0), (.35, .15, .2, "gold", "red", -20, .1, 0, .4), (.2, .2, .2, "purple", "lime", 10, -.25, 0, .4)))
    if k == 11:
        return lathe([(.28, 0), (.42, .15), (.45, .4), (.3, .75), (.22, .85), (.34, .95), (.3, .97), (.2, .87), (0, .85)], 13).jit(.015, 2).c("red") + torus(.24, .025, 12, 5).at(0, .84, 0).c("wheat") + gift(.22, .2, .22, "green", "white").rz(15).at(.05, .9, 0) + gift(.2, .15, .2, "blue", "gold").ry(30).at(.55, 0, .2) + christmas(18).sc(1.6).rz(-15).at(-.12, .85, .02)
    if k == 12:
        sd = [(-1.2, .3), (.8, .3), (1.15, .55), (1.3, 1.0), (1.1, 1.05), (.8, .75), (.2, .7), (-.2, .85), (-.6, 1.25), (-1.35, 1.5), (-1.4, .8)]
        rn = tube(curve([(.42, .04, -1.4), (.42, .04, 0), (.42, .04, 1.2), (.42, .18, 1.6), (.42, .5, 1.7), (.42, .6, 1.5)], 1), .03, 6)
        return (extrude(sd, .06).ry(-90).at(.45, 0, 0)).mx().c("red") + extrude([(-1.2, .3), (.8, .3), (.8, .36), (-1.2, .36)], .9).ry(-90).c("wood") + box(.9, .75, .08).rx(12).at(0, .5, -1.25).c("red") + box(.88, .35, .06).rx(-25).at(0, .32, .95).c("red") + box(.86, .1, .4, .03).at(0, .72, -.75).c("maroon") + box(.86, .5, .1, .03).rx(12).at(0, .78, -1.05).c("maroon") + rn.mx().c("gold") + (rod((.42, .06, -.9), (.42, .32, -.9), .02, 5) + rod((.42, .06, .6), (.42, .32, .6), .02, 5)).mx().c("gold") + (tube([(.46, 1.5, -1.37), (.46, 1.25, -.62), (.46, .87, -.2), (.46, .72, .2), (.46, .77, .8), (.46, 1.05, 1.12)], .022, 5)).mx().c("gold") + christmas(11).sc(.8).at(0, .36, -1.7) + box(1.0, .05, .7).at(0, .33, -1.7).c("wood")
    if k == 13:
        return (cyl(.03, .12, 12).at(0, -.06, 0).c("green") + pipe(.031, .028, .05, 12).at(0, -.025, 0).c("gold") + sum((lathe([(.03, .06), (.008, .085), (.032, .13), (.029, .13), (0, .088), (0, .06)], 12).c("red") + torus(.012, .004, 9, 4).at(0, .085, 0).c("gold")).rx(a) for a in (0, 180))).rz(90).at(0, .032, 0)
    if k == 14:
        return snowman()
    if k == 15:
        return snowman() + snowman("hotpink", False).sc(.8).at(1.0, 0, .1) + snowman("yellow", True).sc(.45).at(.5, 0, .55)
    if k == 16:
        return extrude([(-.08, .16), (.08, .16), (.08, .4), (-.08, .4)], .06, .015).c("red") + extrude([(-.08, .18), (-.08, .06), (-.04, 0), (.12, 0), (.17, .05), (.14, .12), (.08, .18)], .06, .015).c("red") + box(.19, .08, .085, .02).at(0, .37, 0).c("snow") + torus(.025, .006, 8, 3).rx(90).at(-.07, .47, 0).c("wheat") + (box(.06, .06, .065).at(.13, .0, 0)).c("green") + christmas(18).sc(.6).at(.03, .42, 0) + ico(.03, 1).at(-.03, .47, 0).c("wood")
    if k == 17:
        g = rng(2)
        return torus(.3, .06, 20, 6).rx(90).at(0, .36, 0).c("pine") + sum(leafy(.11, "pine" if i % 2 else "leaf_dark").rx(float(g.uniform(-50, 50))).rz(float(g.uniform(0, 360))).at(math.sin(a) * .3, .36 + math.cos(a) * .3, float(g.uniform(-.02, .06))) for i, a in enumerate(np.linspace(0, math.tau * 3, 76)[:-1])) + sum(ico(.022, 1).at(math.sin(a) * .3, .36 + math.cos(a) * .3, .07) for a in np.linspace(0, math.tau, 13)[:-1]).c("red") + (extrude([(0, 0), (.13, .07), (.13, -.07)][::-1], .04).at(.01, .08, .08)).mx().c("red") + (extrude([(0, 0), (.09, -.15), (.04, -.17)][::-1], .02).at(0, .08, .08)).mx().c("red") + ico(.03, 1).at(0, .08, .1).c("gold")
    cane = lambda s: tube([(0, 0, 0), (0, .14, 0)] + [(.04 - math.cos(a) * .04, .16 + math.sin(a) * .04, 0) for a in np.linspace(0, 2.7, 7)], .012, 8).c("white") + sum(torus(.0118, .0035, 8, 4).rx(18).at(0, y, 0) for y in np.linspace(.012, .135, 6)).c("red") + sum(torus(.0118, .0035, 8, 4).rz(-a).at(.04 - math.cos(math.radians(a)) * .04, .16 + math.sin(math.radians(a)) * .04, 0) for a in (20, 65, 110, 150)).c("red")
    if k == 18:
        return cane(1)
    if k == 19:
        return cane(1).sc(9) + ico(.35, 1).sc(1, .25, 1).c("snow") + (extrude([(0, 0), (.2, .11), (.2, -.11)][::-1], .06).at(0, .95, .12)).mx().c("green") + ico(.05, 1).at(0, .95, .14).c("gold")
    if k in (20, 21, 22):
        c = {20: "red", 21: "gold", 22: "blue"}[k]
        return ico(.05, 2).at(0, .05, 0).c(c).smooth(60) + pipe(.0505, .045, .012, 20).at(0, .044, 0).c("white" if k != 21 else "red") + cyl(.013, .012, 9).at(0, .098, 0).c("gold") + torus(.009, .002, 8, 3).rx(90).at(0, .117, 0).c("gold")
    if k == 23:
        return star_(1.6).at(0, .28, 0) + lathe([(.05, 0), (.03, .1), (0, .1)], 9).c("gold")
    if k in (24, 25):
        bl = lathe([(.0, .125), (.02, .125), (.04, .1), (.045, .05), (.065, .01), (.065, 0), (.055, .0), (.035, .05), (0, .1)][::-1], 14).c("gold") + ico(.014, 0).at(0, .005, 0).c("brass") + torus(.013, .004, 8, 4).rx(90).at(0, .133, 0).c("gold")
        if k == 24:
            return bl + (extrude([(0, 0), (.06, .035), (.06, -.035)][::-1], .02).at(0, .135, .02)).mx().c("red")
        return bl.rz(-22).at(.05, 0, 0) + bl.rz(22).at(-.05, 0, .01) + christmas(26).at(0, .14, .03) + (extrude([(0, 0), (.07, .04), (.07, -.04)][::-1], .02).at(0, .15, .0)).mx().c("red")
    if k == 26:
        lf = extrude([(0, 0), (.02, .012), (.015, .025), (.032, .035), (.022, .05), (.032, .065), (.012, .08), (0, .11), (-.012, .08), (-.032, .065), (-.022, .05), (-.032, .035), (-.015, .025), (-.02, .012)], .005)
        return lf.rz(-65).c("leaf_dark") + lf.rz(65).c("leaf_dark") + lf.rz(0).c("leaf") + sum(ico(.013, 1).at(x, y, .01) for x, y in ((-.013, 0), (.013, 0), (0, .018))).c("red")
    if k == 27:
        lf = extrude([(0, 0), (.018, .03), (.02, .06), (0, .08), (-.02, .06), (-.018, .03)], .005)
        return (sum(lf.rz(180 + a).at(x, y, z) for a, x, y, z in ((30, 0, .2, 0), (-30, 0, .2, .01), (55, .02, .24, -.01), (-55, -.02, .24, .0), (10, .02, .17, .012), (-12, -.02, .17, -.012)))).c("leaf_light") + sum(ico(.009, 0).at(x, y, z) for x, y, z in ((0, .19, .015), (.012, .175, .01), (-.012, .18, .012), (.004, .16, -.008))).c("white") + rod((0, .2, 0), (0, .34, 0), .004, 4).c("moss") + (extrude([(0, 0), (.045, .025), (.045, -.025)][::-1], .015).at(0, .26, .005)).mx().c("red")
    if k == 28:
        n = 13
        P = [(-1.2 + 2.4 * i / (n - 1), 1 - .22 * (1 - ((i % 6) / 3 - 1) ** 2), 0) for i in range(n)]
        return tube(P, .007, 4).c("green") + sum(lathe([(0, -.085), (.022, -.05), (.018, -.015), (.012, 0), (0, 0)], 7).at(*p).c(("glow_red", "glow_green", "glow_blue", "glow_yellow", "glow_pink")[i % 5]) + cyl(.012, .02, 6).at(*p).c("green") for i, p in enumerate(P))
    if k in (29, 30):
        c, t = ("red", "snow") if k == 29 else ("green", "red")
        return tube([(0, 0, 0), (0, .1, 0), (.03, .2, 0), (.11, .25, 0), (.18, .2, 0)], [.115, .1, .065, .035, .012], 12).c(c) + (torus(.115, .028, 14, 6).at(0, .02, 0).c("snow") if k == 29 else (extrude([(-.025, 0), (.025, 0), (0, -.06)][::-1], .012).at(0, .02, .115)).rad(9).c("red") + pipe(.12, .1, .025, 12).at(0, .005, 0).c("red")) + (ico(.032, 1) if k == 29 else ico(.018, 1)).at(.19, .18, 0).c("snow" if k == 29 else "gold") + (Mesh() if k == 29 else (extrude([(0, 0), (.09, .06), (.03, .05)], .015).at(.11, -.01, 0)).mx().c("skin1"))
    if k == 31:
        s = tube([(0, .035, -.06), (0, .035, .02), (0, .03, .1), (0, .06, .17), (0, .11, .17), (0, .12, .14)], [.045, .045, .038, .022, .013, .01], 8).c("green") + cyl(.043, .07, 9, .05).at(0, .05, -.05).c("green") + (cone(.014, .04, 4).rx(150).at(0, .125, -.002)).rad(6).at(0, 0, -.05).c("red") + ico(.015, 1).at(0, .115, .125).c("gold")
        return s.at(.065, 0, 0) + s.at(-.065, 0, .02)
    if k in (32, 49):
        c, p = ("red", "navy") if k == 32 else ("blue", "white")
        b = box(.3, .05, .22, .01).c("wood_dark") + (box(.07, .22, .08, .015).at(.05, .1, 0).c(p) + box(.08, .06, .12, .015).at(.05, .05, .015).c("black")).mx() + box(.2, .24, .13, .025).at(0, .3, 0).c(c) + box(.205, .03, .135).at(0, .32, 0).c("black") + box(.04, .035, .14).at(0, .318, 0).c("gold") + (tube([(.12, .5, 0), (.15, .4, .01), (.13, .3, .03)], .03, 7).c(c) + ico(.04, 1).sc(1, .5, .8).at(.115, .52, 0).c("gold")).mx() + box(.02, .15, .01).cen(2, .08).at(0, .36, .066).c("gold") + cyl(.07, .13, 12).at(0, .54, 0).c("skin1")
        f = (ico(.012, 0).at(.027, .625, .062)).mx().c("black") + (tube([(.0, .59, .07), (.035, .592, .07), (.055, .605, .055)], [.01, .009, .002], 5)).mx().c("hair_black" if k == 49 else "white") + box(.05, .022, .02).at(0, .562, .064).c("white") + ico(.013, 0).at(0, .607, .072).c("skin2")
        h = cyl(.075, .13, 12, .08).at(0, .67, 0).c("black") + box(.13, .012, .06).at(0, .665, .06).c("black") + extrude(star(5, .025, .011), .01).at(0, .73, .08).c("gold") + ico(.02, 1).sc(1, 2, 1).at(0, .83, .05).c("red")
        return b + f + h + (cyl(.012, .5, 6).at(.17, .1, .06).c("wood") + cone(.014, .06, 5).at(.17, .6, .06).c("silver") if k == 49 else box(.05, .12, .02).at(0, .4, -.08).c("wood"))
    if k == 33:
        g = [(-.02, .1), (-.045, .0), (-.085, .0), (-.08, .06), (-.055, .12), (-.055, .16), (-.12, .15), (-.13, .19), (-.055, .215), (-.03, .22), (-.05, .26), (-.045, .3), (0, .325)]
        P = g + [(-x, y) for x, y in g[:-1][::-1]] 
        return extrude(P[::-1], .025, .007).c("crust") + (tube([(-.075, .015, .014), (-.055, .015, .014)], .004, 4)).mx().c("white") + (ico(.007, 0).at(.017, .275, .013)).mx().c("chocolate") + tube([(-.02, .25, .013), (0, .24, .014), (.02, .25, .013)], .0035, 4).c("white") + (ico(.009, 0).at(0, .19, .013).c("red") + ico(.009, 0).at(0, .155, .013).c("green")) + (tube([(-.115, .16, .013), (-.105, .175, .013), (-.115, .19, .013)], .003, 4) + tube([(-.075, .02, .013), (-.06, .032, .013), (-.048, .02, .013)], .003, 4)).mx().c("white")
    if k == 34:
        return cyl(.45, .03, 18).c("snow") + box(.45, .3, .4).at(0, .03, 0).c("crust") + gable(.45, .25, .4).at(0, .33, 0).c("crust") + roof(.45, .25, .4, .035, .05).at(0, .33, 0).c("white") + sum(ico(.017, 0).at(s * x, .33 + .25 * (1 - x / .225) + .045, z).c(("red", "green", "yellow", "hotpink", "blue")[(i + j) % 5]) for s in (1, -1) for i, x in enumerate((.05, .13, .21)) for j, z in enumerate((-.16, -.05, .06, .17))) + box(.11, .19, .02).at(0, .03, .2).c("chocolate") + torus(.03, .006, 9, 4).rx(90).at(0, .43, .2).c("red") + ico(.007, 0).at(.035, .12, .212).c("yellow") + (box(.085, .09, .012).at(.15, .15, .2).c("yellow") + (box(.085, .008, .016).at(.15, .19, .2) + box(.008, .09, .016).at(.15, .15, .2)).c("white")).mx() + (cane(1).sc(1.0).at(.1, .03, .27)).mx() + sum(tube([(-.225 + i * .045, .33, .203), (-.21 + i * .045, .305, .205), (-.18 + i * .045, .33, .203)], .006, 3) for i in range(10)).c("white") + fir(.3, .09, 4).at(-.32, .03, .1) + box(.07, .14, .07).at(.12, .5, -.08).c("chocolate") + box(.08, .02, .08).at(.12, .635, -.08).c("white")
    if k == 35:
        return extrude([(-.8, 0), (-.45, 0), (-.45, .65), (.45, .65), (.45, 0), (.8, 0), (.8, 1.15), (-.8, 1.15)], .45).c("brick") + (box(1.62, .02, .46).rep(6, 0, .17, 0)).at(0, .15, 0).sc(.985, 1, .99).c("cream") + box(.95, .7, .1).at(0, 0, -.18).c("charcoal") + box(1.9, .1, .6, .02).at(0, 1.15, .02).c("wood_dark") + box(1.8, .06, .75).at(0, -.0, .1).c("stone") + box(1.2, 1.2, .4).at(0, 1.25, -.02).c("brick") + (tube([(-.3, .1, .05), (.3, .1, .05)], .05, 7) + tube([(-.25, .1, -.08), (.25, .12, -.05)], .05, 7) + tube([(-.2, .19, -.02), (.2, .19, 0)], .045, 7)).c("bark") + sum(cone(.08, h, 5).at(x, .2, z) for x, h, z in ((0, .35, 0), (-.13, .25, .03), (.13, .28, -.03))).c("glow_orange") + sum(cone(.05, h, 5).at(x, .2, .05) for x, h in ((.03, .22), (-.08, .16))).c("glow_yellow") + sum(christmas(16).sc(.8).at(-.5 + i * .5, .74, .3) for i in range(3)) + christmas(17).sc(.75).at(0, 1.45, .2) + sum((cyl(.03, h, 8).c("cream") + cone(.012, .04, 5).at(0, h, 0).c("glow_yellow")).at(x, 1.25, .1) for x, h in ((-.75, .16), (-.62, .1), (.75, .14)))
    if k == 36:
        return lathe([(.11, 0), (.12, .015), (.1, .05), (.08, .07), (0, .07)], 16).c("red") + ico(.1, 2).at(0, .15, 0).c("glass").smooth(60) + cyl(.075, .012, 14).at(0, .07, 0).c("snow") + fir(.11, .035, 4).at(-.02, .08, -.01) + snowman().sc(.05).at(.035, .08, .02) + sum(ico(.004, 0).at(math.sin(i * 2.4) * .06, .11 + (i * 7 % 11) * .01, math.cos(i * 2.4) * .06) for i in range(14)).c("snow") + torus(.095, .005, 16, 4).at(0, .045, 0).c("gold")
    if k == 37:
        return torus(.17, .03, 18, 6).at(0, .03, 0).c("pine") + sum(leafy(.08, "pine" if i % 2 else "leaf_dark").rx(60 + (i % 3) * 25).ry(i * 41).at(math.sin(i * .7) * .17, .045, math.cos(i * .7) * .17) for i in range(27)) + sum((cyl(.022, h, 9).c("purple" if i != 2 else "pink") + cone(.009, .035, 5).at(0, h, 0).c("glow_orange")).at(math.sin(i * math.tau / 4) * .17, .05, math.cos(i * math.tau / 4) * .17) for i, h in enumerate((.12, .15, .18, .2))) + (ico(.012, 0).at(0, .06, .2)).rad(9, start=20).c("red") + cyl(.03, .22, 9).c("white") + cone(.01, .035, 5).at(0, .22, 0).c("glow_orange")
    if k == 38:
        return sum(((box(.02, .5, .03) + (box(.02, .14, .03).rz(-50).at(0, .28, 0) + box(.02, .1, .03).rz(-50).at(0, .38, 0)).mx())).rz(a) for a in range(0, 360, 60)).at(0, .5, 0).c("ice") + extrude(ngon(6, .07), .035).at(0, .5, 0).c("ice")
    if k == 39:
        P = [(math.cos(a) * 2.6, math.sin(a) * 1.8) for a in np.linspace(math.tau, 0, 21)[:-1]]
        return slab([(x * 1.18, z * 1.24) for x, z in P], .12).c("snow") + slab(P, .13).c("ice") + sum(ico(.3, 1).sc(1.2, .6, 1).at(x * 1.12, .1, z * 1.17) for x, z in P[::2]).c("snow") + sum(rod((-1.4 + i * .5, .135, -.6 + i * .2), (-.5 + i * .5, .135, .5 - i * .15), .008, 3) for i in range(4)).c("white") + fir(1.4, .5, 5, "pine", True).at(-2.9, .1, -1.6) + fir(1.0, .4, 5, "pine", True).at(2.9, .1, -1.4) + (box(.05, .6, .05).at(2.2, .1, 1.9) + box(.7, .35, .04).at(2.2, .5, 1.92)).c("wood") + text("SKATE", .13, .01).at(2.2, .6, 1.95).c("blue_dark")
    if k == 40:
        return sum(box(.38, .22, .3, .04).at(-1.0 + j * .4 + (i % 2) * .2 - .1, i * .22, .0).c("snow") for i in range(4) for j in range(6)) + sum(box(.3, .22, .38, .04).at(s * 1.15, i * .22, .35 + j * .4).c("snow") for i in range(3) for j in range(2) for s in (1, -1)) + (cyl(.02, .9, 5).at(-1.1, .8, 0).c("wood") + extrude([(0, 0), (.4, .13), (0, .26)], .02).at(-1.08, 1.42, 0).c("red")) + christmas(41).at(.2, 0, .5)
    if k == 41:
        q = lambda n, y: sum(ico(.08, 1).at((i - (n - 1) / 2) * .15, y, (j - (n - 1) / 2) * .15) for i in range(n) for j in range(n))
        return (q(3, .075) + q(2, .185) + q(1, .29)).c("snow")
    if k == 42:
        return (box(.08, .02, 1.0).cen(4, .1)).at(0, .16, 0).c("wood_light") + (box(.42, .03, .05).at(0, .13, .35)).mz().c("wood") + (tube(curve([(.18, .015, -.55), (.18, .015, .4), (.18, .06, .62), (.18, .2, .68), (.18, .2, .5)], 1), .014, 5) + rod((.18, .02, .35), (.18, .14, .35), .012, 4) + rod((.18, .02, -.35), (.18, .14, -.35), .012, 4)).mx().c("red") + box(.5, .025, .05).at(0, .19, .5).c("wood") + tube([(-.22, .21, .5), (-.1, .2, .95), (.1, .2, .95), (.22, .21, .5)], .008, 4).c("wheat")
    if k == 43:
        return cyl(.05, .11, 14).c("red") + pipe(.051, .045, .02, 14).at(0, .05, 0).c("white") + cyl(.045, .005, 14).at(0, .1075, 0).c("chocolate") + tube([(.045, .09, 0), (.085, .085, 0), (.085, .035, 0), (.045, .025, 0)], .009, 6).c("red") + sum(box(.022, .018, .022, .004).ry(i * 35).at(x, .108, z) for i, (x, z) in enumerate(((.012, .01), (-.015, .012), (0, -.018)))).c("white") + cane(1).sc(.55).rz(-20).at(-.025, .06, -.01)
    if k == 44:
        return cyl(.13, .012, 18, .15).c("white") + (cyl(.035, .012, 11).c("crust") + sum(ico(.006, 0).at(math.sin(a) * .018, .013, math.cos(a) * .018) for a in (0, 1.4, 2.7, 4, 5.2)).c("chocolate")).at(.05, .013, .03) + (cyl(.035, .012, 11).c("crust") + sum(ico(.006, 0).at(math.sin(a) * .018, .013, math.cos(a) * .018) for a in (0, 1.4, 2.7, 4, 5.2)).c("chocolate")).rx(12).at(.02, .02, -.04) + extrude(star(5, .038, .02), .012).rx(-90).at(-.06, .013, .05).c("wheat") + cyl(.032, .1, 12, .038).at(-.2, 0, 0).c("glass") + cyl(.029, .075, 12, .034).at(-.2, .006, 0).c("white") + box(.14, .002, .09).ry(15).at(.02, 0, .2).c("cream") + text("SANTA", .022, .001).rx(-90).ry(15).at(.02, .002, .2).c("red")
    if k == 45:
        return box(.08, .9, .08).c("white") + sum(torus(.0565, .012, 4, 4).at(0, y, 0) for y in (.15, .35, .55, .75)).c("red") + box(.32, .22, .5, .01).at(0, .9, 0).c("red") + tube([(0, 0, -.25), (0, 0, .25)], .16, 12).map(lambda x, y, z: (x, max(0, y), z)).at(0, 1.11, 0).c("red") + (tube([(0, 0, -.26), (0, 0, .2)], .17, 12).map(lambda x, y, z: (x, max(.04, y), z))).at(0, 1.115, 0).c("snow") + box(.26, .25, .02).at(0, .93, .25).c("white") + box(.05, .03, .04).at(0, 1.05, .26).c("gold") + text("SANTA", .06, .01).ry(90).at(.16, 1.0, 0).c("white") + (box(.02, .16, .03).at(.17, 1.05, -.15) + box(.02, .06, .1).at(.17, 1.15, -.12)).c("gold") + ico(.35, 1).sc(1, .25, 1).c("snow") + box(.02, .1, .14).ry(0).at(.03, .97, .3).c("cream")
    if k == 46:
        return cyl(.09, 2.2, 12).c("white") + tube([(math.sin(a) * .092, .02 + a * .11, math.cos(a) * .092) for a in np.linspace(0, 19.5, 60)], .028, 4).c("red") + ico(.16, 1).at(0, 2.32, 0).c("gold") + box(.95, .25, .06, .01).at(0, 1.65, .12).c("wood_light") + text("NORTH POLE", .1, .01).at(0, 1.725, .155).c("red") + box(.97, .05, .1, .02).at(0, 1.89, .12).c("snow") + ico(.5, 1).sc(1, .3, 1).c("snow")
    if k == 47:
        return box(3.2, 2.0, 2.6).c("wood") + (box(3.22, .03, 2.62).rep(6, 0, .32, 0)).at(0, .2, 0).c("wood_dark") + gable(3.2, 1.7, 2.6).at(0, 2.0, 0).c("wood") + roof(3.2, 1.7, 2.6, .2, .35).at(0, 2.0, 0).c("snow") + box(.9, 1.6, .08).at(0, 0, 1.31).c("red") + (box(.1, 1.7, .12).at(.5, 0, 1.31).mx() + box(1.1, .12, .12).at(0, 1.65, 1.31)).c("green") + christmas(17).sc(.55).at(0, .85, 1.36) + (box(.6, .6, .08).at(1.1, .8, 1.3).c("glow_yellow") + (box(.05, .6, .1).at(1.1, .8, 1.3) + box(.6, .05, .1).at(1.1, 1.08, 1.3)).c("white") + box(.7, .08, .16).at(1.1, .74, 1.34).c("snow")).mx() + box(1.7, .32, .06).at(0, 2.15, 1.32).c("green") + text("TOY SHOP", .19, .02).at(0, 2.215, 1.35).c("white") + box(.5, 1.1, .5).at(.9, 2.7, -.5).c("brick") + box(.6, .1, .6, .02).at(.9, 3.8, -.5).c("snow") + sum(ico(.05, 1).at(-1.9 + i * .38 if i < 6 else 1.9 - (i - 6) * .38, 1.98 + (i % 6) * .37, 1.7).c(("glow_red", "glow_green", "glow_blue", "glow_yellow")[i % 4]) for i in range(12)) + ico(2.4, 2).sc(1.1, .06, .95).c("snow") + (cane(1).sc(4).at(.65, 0, 1.6)).mx() + christmas(10).sc(.8).at(-1.2, .05, 1.9)
    if k == 48:
        wh = lambda r: (cyl(r, .03, 12).c("yellow") + cyl(r * .4, .034, 8).c("red")).rz(-90)
        car = lambda c, z: box(.16, .05, .22, .01).at(0, .06, z).c("green") + (box(.16, .07, .22, .01).at(0, .1, z)).c(c) + (wh(.03).at(.07, .03, z + .07) + wh(.03).at(.07, .03, z - .07)).mx() + box(.03, .02, .06).at(0, .065, z + .13).c("black")
        return box(.16, .05, .32, .01).at(0, .06, .3).c("green") + cyl(.065, .2, 12).rx(90).at(0, .175, .26).c("red") + cyl(.067, .02, 12).rx(90).at(0, .175, .45).c("gold") + box(.15, .2, .12, .01).at(0, .1, .2).c("blue") + box(.17, .02, .15, .005).at(0, .3, .2).c("yellow") + cyl(.02, .07, 8, .03).at(0, .235, .4).c("gold") + ico(.02, 1).at(0, .25, .31).c("gold") + (wh(.05).at(.07, .05, .2) + wh(.03).at(.07, .03, .33) + wh(.03).at(.07, .03, .41)).mx() + car("yellow", -.02) + car("hotpink", -.28) + gift(.1, .09, .1, "red", "white").at(0, .17, -.02) + gift(.09, .07, .09, "blue", "yellow").at(0, .17, -.32) + ico(.03, 1).at(.02, .19, -.22).c("orange")
    if k == 50:
        return sect([(-.75, .5, 1.0, .5, .35), (-.4, .4, 1.15, .7, .5), (.2, .42, 1.1, .65, .45), (.55, .55, 1.1, .45, .35)], .35).c("snow") + (cyl(.13, .55, 8, .15).at(.2, 0, .3) + cyl(.13, .55, 8, .16).at(.2, 0, -.5) + ico(.15, 1).sc(1, .5, 1.3).at(.2, .05, .35) + ico(.15, 1).sc(1, .5, 1.3).at(.2, .05, -.45)).mx().c("snow") + ico(.23, 1).sc(1, .9, 1.05).at(0, 1.05, .8).c("snow") + box(.17, .13, .2, .04).at(0, .93, .97).c("snow") + ico(.035, 0).at(0, 1.05, 1.08).c("black") + (ico(.022, 0).at(.09, 1.12, 1.0) + ico(.07, 1).sc(1, 1, .5).at(.15, 1.25, .75).c("snow")).mx().cif("black", lambda x, y, z: z > .95) + torus(.23, .05, 12, 5).rx(70).at(0, .95, .6).c("red") + box(.12, .4, .05, .01).rx(-8).at(.1, .5, .72).c("red") + ico(.07, 0).at(0, .85, -.8).c("snow")
    if k == 51:
        return lathe([(.1, .02), (.15, .1), (.15, .25), (.1, .38), (0, .4)], 11).c("black") + ico(.13, 1).sc(1, 1.15, .6).at(0, .2, .075).c("white") + ico(.105, 1).at(0, .45, 0).c("black") + (ico(.05, 1).sc(1, 1.1, .5).at(.035, .45, .08)).mx().c("white") + (ico(.014, 0).at(.035, .46, .107)).mx().c("black") + cone(.025, .07, 6).rx(90).at(0, .43, .1).c("orange") + (extrude([(-.045, 0), (.045, 0), (.06, .1), (.0, .12), (-.06, .1)], .02).rx(90).at(.06, .012, 0)).mx().c("orange") + (tube([(.12, .33, 0), (.19, .24, .02), (.2, .12, .03)], [.035, .035, .015], 6)).mx().c("black") + torus(.105, .028, 12, 5).at(0, .365, 0).c("red") + box(.06, .17, .03, .008).rz(-8).at(.07, .19, .13).c("red") + christmas(29).sc(.75).at(0, .52, 0)
    if k == 52:
        rows = ((12, 1.3, 0, 0), (12, 1.24, .28, 12), (11, 1.1, .55, 20), (9, .85, .8, 32), (6, .5, 1.0, 50))
        m = ico(1.28, 2).sc(1, .92, 1).map(lambda x, y, z: (x, max(0, y), z)).c("ice")
        for n, r, y, tl in rows:
            for i in range(n):
                a = i * 360 / n + (y * 47 % 1) * 360 / n
                if y < .5 and (a < 24 or a > 336):
                    continue
                m += box(r * math.tau / n * .95, .27, .16, .04).rx(-tl).at(0, y, r).ry(a).c("snow")
        tun = [(math.cos(a) * .55, math.sin(a) * .62) for a in np.linspace(0, math.pi, 9)]
        return m + extrude(tun + [(x * .7, y * .72) for x, y in tun[::-1]], .7).at(0, 0, 1.45).c("snow") + extrude([(x * .7, y * .72) for x, y in tun], .1).at(0, 0, 1.3).c("charcoal")
    if k == 53:
        g = rng(2)
        return box(2, .08, .16, .02).at(0, .72, 0).c("snow") + sum(cone(float(r), float(h), 6).rx(180).at(-.93 + i * .143, .74, float(z)) for i, (r, h, z) in enumerate(zip(g.uniform(.03, .06, 14), g.uniform(.2, .7, 14), g.uniform(-.04, .04, 14)))).c("ice")
    return cyl(.03, 1.5, 7).c("white") + torus(.033, .01, 7, 4).cen(1).rep(6, 0, .22, 0).at(0, .1, 0).c("red") + box(.75, .45, .05, .01).at(0, .95, .03).c("red") + box(.69, .39, .055).at(0, .98, .03).c("white") + text("SANTA", .12, .01).at(0, 1.18, .058).c("green") + text("STOP HERE", .08, .01).at(0, 1.05, .058).c("red") + box(.78, .06, .1, .02).at(0, 1.38, .03).c("snow") + ico(.25, 1).sc(1, .3, 1).c("snow")


def leafy(L, c):
    return extrude([(0, 0), (L * .22, L * .4), (0, L), (-L * .22, L * .4)], .006).c(c)


def snowman(sc="red", hat=True):
    m = ico(.42, 2).at(0, .36, 0).map(lambda x, y, z: (x, max(0, y), z)).c("snow") + ico(.3, 2).at(0, .92, 0).c("snow") + ico(.21, 2).at(0, 1.35, 0).c("snow")
    m += (ico(.026, 0).at(.075, 1.41, .19)).mx().c("black") + cone(.03, .2, 7).rx(92).at(0, 1.35, .19).c("carrot") + sum(ico(.016, 0).at(math.sin(a) * .11, 1.31 - math.cos(a) * .07, .185) for a in (-.9, -.45, 0, .45, .9)).c("black") + sum(ico(.027, 0).at(0, y, z) for y, z in ((.8, .285), (.93, .3), (1.05, .27))).c("black")
    m += torus(.2, .05, 14, 6).at(0, 1.17, 0).c(sc) + box(.1, .35, .05, .015).rx(-6).at(.12, .83, .27).c(sc)
    m += (rod((.25, 1.0, 0), (.68, 1.25, .08), .02, 5) + rod((.55, 1.17, .05), (.62, 1.33, .02), .012, 4) + rod((.55, 1.17, .05), (.7, 1.16, .15), .012, 4)).mx().c("bark")
    if hat:
        m += cyl(.26, .025, 14).at(0, 1.49, 0).c("black") + cyl(.17, .24, 14, .18).at(0, 1.5, 0).c("black") + pipe(.176, .16, .05, 14).at(0, 1.515, 0).c(sc)
    else:
        m += dome(.2, 12, 3, .17).at(0, 1.46, 0).c(sc) + torus(.2, .035, 14, 5).at(0, 1.47, 0).c("white") + ico(.05, 1).at(0, 1.65, 0).c("white")
    return m


@model("holiday party celebration festival", v={n: dict(k=i) for i, n in enumerate(("easter_egg_pink", "easter_egg_blue", "easter_egg_yellow", "easter_basket", "easter_bunny_chocolate", "easter_nest", "carrot_big", "heart_box", "heart_balloon", "rose_bouquet", "love_letter", "teddy_heart", "cupid_arrow", "ring_diamond", "ring_box", "wedding_cake", "wedding_arch", "wedding_rings", "champagne", "champagne_glass", "birthday_cake", "birthday_table", "party_hat", "balloon_red", "balloon_blue", "balloon_yellow", "balloon_bunch", "balloon_arch", "pinata", "party_popper", "confetti", "banner_bunting", "banner_birthday", "firework_rocket", "firework_box", "firework_burst_red", "firework_burst_blue", "firework_burst_gold", "sparkler", "firecrackers", "lantern_red", "lantern_sky", "dragon_head", "red_envelope", "gold_ingot", "drum_festival", "menorah", "dreidel", "turkey_table", "cornucopia", "disco_ball", "crown_party", "dj_booth", "stage", "party_table"))}, limit=9000)
def party(k):
    def egg(c, d, s=1):
        m = lathe([(math.sin(a) * .05 * (1 + .12 * math.cos(a)), .065 - math.cos(a) * .065) for a in np.linspace(0, math.pi, 13)], 14)
        return m.c(c).cif(d, lambda x, y, z: abs(y - .06 - .008 * math.sin(math.atan2(x, z) * 6)) < .011).cif("white", lambda x, y, z: .085 < y < .097 or .028 < y < .038).sc(s)
    if k < 3:
        return egg(*(("hotpink", "yellow"), ("sky", "white"), ("yellow", "violet"))[k])
    if k == 3:
        return lathe([(.11, 0), (.16, .12), (.17, .12), (.17, .14), (.15, .14), (.1, .02), (0, .02)], 14).sc(1.25, 1, 1).c("wood_light") + (torus(.135, .006, 14, 4).at(0, .05, 0) + torus(.15, .006, 14, 4).at(0, .09, 0)).sc(1.25, 1, 1).c("wood") + tube(curve([(0, .13, -.16), (0, .3, -.12), (0, .36, 0), (0, .3, .12), (0, .13, .16)]), .01, 5).c("wood") + cyl(.14, .02, 12).sc(1.25, 1, 1).at(0, .1, 0).c("grass") + sum(egg(c, d, .9).rz(a).at(x, .11, z) for c, d, a, x, z in (("hotpink", "yellow", 20, .09, .03), ("sky", "white", -20, -.09, .04), ("yellow", "violet", 10, 0, -.06), ("lime", "orange", -8, 0, .08), ("violet", "pink", 30, .1, -.06), ("orange", "white", -30, -.1, -.06))) + (extrude([(0, 0), (.07, .04), (.07, -.04)][::-1], .02).at(0, .35, .0)).mx().c("hotpink")
    if k == 4:
        return (ico(.09, 1).sc(1, 1.15, .9).at(0, .1, 0) + ico(.065, 1).at(0, .23, .01) + (ico(.025, 1).sc(.8, 2.8, .5).rz(-8).at(.028, .33, 0) + ico(.03, 1).sc(1, .7, 1.6).at(.05, .02, .05) + ico(.022, 1).sc(1, 1.4, 1).at(.055, .13, .07)).mx() + ico(.03, 1).at(0, .07, -.085)).c("chocolate") + (ico(.009, 0).at(.025, .245, .068)).mx().c("white") + ico(.008, 0).at(0, .225, .075).c("pink") + (extrude([(0, 0), (.05, .03), (.05, -.03)][::-1], .018).at(0, .175, .06)).mx().c("hotpink")
    if k == 5:
        g = rng(1)
        return sum(torus(.13 + float(g.uniform(-.02, .02)), .012, 12, 4).rx(float(g.uniform(-12, 12))).rz(float(g.uniform(-12, 12))).at(0, .02 + i * .012, 0) for i in range(7)).c("straw") + cyl(.12, .02, 12).c("wood_light") + egg("sky", "white").rz(70).ry(30).at(.03, .06, .03) + egg("hotpink", "yellow").rz(-75).at(.0, .06, -.04) + egg("lime", "white").rx(70).at(-.04, .06, .0)
    if k == 6:
        return tube([(0, 0, 0), (0, .1, 0), (0, .35, 0), (0, .5, 0), (0, .54, 0)], [.005, .04, .085, .09, .05], 11).c("carrot") + sum(torus(r, .004, 11, 3, arc=140).ry(a).at(0, y, 0) for y, r, a in ((.2, .057, 0), (.3, .076, 120), (.42, .087, 220))).c("orange") + sum(tube([(0, .52, 0), (math.sin(a) * .06, .68, math.cos(a) * .06), (math.sin(a) * .14, .8, math.cos(a) * .14)], [.015, .035, .005], 5) for a in np.linspace(0, math.tau, 7)[:-1]).c("leaf")
    hrt = lambda s, d, b=0: extrude([(x * s, y * s) for x, y in HEART], d, b)
    H = np.array(HEART)
    hs = 1 / (H[:, 0].max() - H[:, 0].min())
    if k == 7:
        return hrt(.34 * hs, .06, .008).rx(-90).at(0, .03, 0).c("red") + hrt(.36 * hs, .025, .008).rx(-90).at(0, .065, 0).c("red") + box(.37, .003, .03).at(0, .078, 0).c("hotpink") + (extrude([(0, 0), (.06, .035), (.06, -.035)][::-1], .02).rx(-90).at(0, .09, .0)).mx().c("hotpink")
    if k == 8:
        return Obj(None).node("balloon", hrt(.4 * hs, .16, .06).at(0, 1.4 - H[:, 1].mean() * .4 * hs, 0).c("red") + rod((0, .1, 0), (0, 1.22, 0), .004, 3).c("white"), (0, 0, 0)).anim("float", {"balloon": [(0, (3, 0, 4)), (1.3, (-3, 0, -4), (0, .05, 0)), (2.6, (3, 0, 4))]})
    rose = lambda c="red": sum(tube([(math.sin(t) * r, .0 + y, math.cos(t) * r) for t in np.linspace(o, o + 4.4, 7)], .012, 4).sc(1, 2.4, 1) for r, y, o in ((.012, .012, 0), (.026, .008, 2), (.038, .004, 4))).c(c) + ico(.03, 1).sc(1, .7, 1).at(0, .008, 0).c(c)
    if k == 9:
        P = [(0, 0)] + [(math.sin(a) * .08, math.cos(a) * .08) for a in np.linspace(0, math.tau, 7)[:-1]] + [(math.sin(a) * .15, math.cos(a) * .15) for a in np.linspace(.3, math.tau + .3, 11)[:-1]]
        return sum(rose("red" if i % 4 else "pink").at(x, .4 - (x * x + z * z) * 2, z) + rod((x * .2, .1, z * .2), (x, .39 - (x * x + z * z) * 2, z), .005, 3).c("leaf") for i, (x, z) in enumerate(P)) + lathe([(.035, 0), (.04, .1), (.15, .33), (.2, .37), (.14, .33), (.035, .11), (0, .1)], 11).c("cream") + torus(.045, .012, 11, 4).at(0, .11, 0).c("hotpink") + (leafy(.1, "leaf").rx(50).at(0, .33, .14)).rad(7)
    if k == 10:
        return box(.2, .13, .008, .001).c("cream") + (extrude([(-.1, .13), (0, .045), (.1, .13)], .004).at(0, 0, .005)).c("pink") + hrt(.045 * hs, .01).at(0, .06 - H[:, 1].mean() * .045 * hs, .008).c("red")
    if k == 11:
        b = ico(.1, 1).sc(1, 1.1, .9).at(0, .12, 0) + ico(.085, 1).at(0, .29, .01) + (ico(.035, 1).sc(1, 1, .6).at(.065, .36, 0) + ico(.045, 1).sc(1, .9, 1.7).at(.07, .04, .08) + ico(.035, 1).sc(1, 1, 1.8).rx(10).at(.085, .17, .07)).mx()
        return b.c("wood_light") + ico(.035, 1).sc(1.1, .9, .8).at(0, .275, .08).c("cream") + ico(.012, 0).at(0, .288, .108).c("black") + (ico(.011, 0).at(.032, .31, .083)).mx().c("black") + hrt(.13 * hs, .05, .015).at(0, .15 - H[:, 1].mean() * .13 * hs, .135).c("red")
    if k == 12:
        return cyl(.008, .7, 6).rz(-90).at(-.35, .08, 0).c("gold") + hrt(.11 * hs, .025, .006).rz(90).at(.38 + H[:, 1].mean() * .11 * hs, .08, 0).c("red") + sum((extrude([(0, 0), (.06, .05), (.06, .015)][::-1], .006).at(-.35 + i * .04, .085, 0) + extrude([(0, 0), (.06, -.05), (.06, -.015)], .006).at(-.35 + i * .04, .075, 0)) for i in range(3)).c("pink")
    ringm = lambda c="gold": torus(.03, .0045, 20, 6).rx(90).c(c)
    dia = lambda s: (cyl(.012, .006, 8, .008).at(0, 0, 0) + cone(.012, .014, 8).rx(180)).sc(s)
    if k == 13:
        return ringm().at(0, .034, 0) + dia(1.2).at(0, .083, 0).c("ice") + (rod((0, .064, .006), (0, .084, .013), .002, 4)).rad(4).c("gold")
    if k == 14:
        return Obj(box(.075, .035, .075, .006).c("maroon") + box(.066, .004, .066).at(0, .034, 0).c("cream") + (ringm().sc(.75).at(0, .045, 0) + dia(1.1).at(0, .082, 0).c("ice"))).node("lid", box(.075, .035, .075, .006).at(0, 0, .0375).rx(-100).at(0, .036, -.036).c("maroon"), (0, .036, -.0375)).anim("open", {"lid": [(0, (100, 0, 0)), (.6, (0, 0, 0))]})
    if k == 15:
        t = lambda r, y, h: cyl(r, h, 18, b=.01).at(0, y, 0).c("white") + sum(ico(.02, 0).at(math.sin(a) * r, y + .01, math.cos(a) * r) for a in np.linspace(0, math.tau, int(r * 100))[:-1]).c("frosting") + sum(tube([(math.sin(a) * r, y + h - .01, math.cos(a) * r), (math.sin(a + .16) * r * 1.02, y + h - .05, math.cos(a + .16) * r * 1.02), (math.sin(a + .31) * r, y + h - .01, math.cos(a + .31) * r)], .006, 3) for a in np.linspace(0, math.tau, 21)[:-1]).c("pink")
        return cyl(.4, .02, 20).c("silver") + t(.34, .02, .2) + t(.24, .22, .18) + t(.15, .4, .16) + sum(rose("rose").at(math.sin(a) * r, y, math.cos(a) * r) for a, r, y in ((.4, .28, .23), (.65, .28, .23), (2.8, .19, .41), (3.1, .19, .41), (5, .28, .23))) + (cyl(.022, .09, 8).at(-.03, .56, 0) + cyl(.022, .015, 8, .015).at(-.03, .65, 0)).c("black") + ico(.02, 1).at(-.03, .675, 0).c("skin1") + cone(.045, .1, 9).at(.03, .56, 0).c("snow") + ico(.02, 1).at(.03, .67, 0).c("skin1") + dome(.023, 8, 2).at(.03, .672, -.004).c("hair_brown")
    if k == 16:
        g = rng(4)
        A = curve([(-1.0, 0, 0), (-1.0, 1.6, 0), (-.6, 2.3, 0), (0, 2.5, 0), (.6, 2.3, 0), (1.0, 1.6, 0), (1.0, 0, 0)])
        return (tube(A, .035, 6).at(0, 0, .25)).mz().c("white") + (box(.35, .05, .8).at(1.0, 0, 0)).mx().c("white") + sum(rose(("red", "pink", "white", "frosting")[i % 4]).sc(2.0).rx(70).ry(float(g.uniform(-50, 50))).at(*(np.array(A[2 + i * (len(A) - 5) // 24]) + np.array((float(g.uniform(-.08, .08)), float(g.uniform(-.08, .08)), .28)))) for i in range(25)) + sum(leafy(.22, "leaf").rx(40).rz(i * 51).at(*(np.array(A[2 + i * (len(A) - 5) // 30]) + np.array((0, 0, .26)))) for i in range(31))
    if k == 17:
        return ringm().rx(-90).at(0, .0045, 0) + ringm("silver").rx(-78).at(.032, .01, .01) + dia(.9).at(-.0, .012, .035).c("ice")
    if k == 18:
        return lathe([(.045, 0), (.047, .01), (.045, .15), (.018, .23), (.016, .3), (.02, .3), (.02, .315), (0, .315)], 13).c("glass_green") + lathe([(.0195, .225), (.018, .33), (0, .335)], 11).c("gold") + ico(.02, 1).at(0, .335, 0).c("gold") + pipe(.0475, .044, .07, 13).at(0, .045, 0).c("cream") + wrap(text("BRUT", .02, .0015), .0475).at(0, .07, 0).c("gold")
    if k == 19:
        return cyl(.03, .004, 14).c("glass") + cyl(.004, .09, 6).c("glass") + lathe([(.004, .09), (.02, .11), (.024, .15), (.022, .21), (.02, .21), (.022, .15), (0, .1)], 12).c("glass") + lathe([(.0, .102), (.018, .115), (.021, .15), (.0205, .185), (0, .185)], 12).c("glass_amber") + sum(ico(.0018, 0).at(math.sin(i * 2) * .01, .12 + i * .009, math.cos(i * 2) * .01) for i in range(7)).c("glow_white")
    def cake():
        return cyl(.2, .012, 18).c("silver") + cyl(.17, .1, 18, b=.012).at(0, .012, 0).c("frosting") + pipe(.1715, .16, .022, 18).at(0, .05, 0).c("chocolate") + sum(ico(.017, 1).at(math.sin(a) * .15, .117, math.cos(a) * .15) for a in np.linspace(0, math.tau, 15)[:-1]).c("white") + (cyl(.006, .07, 6).at(0, .11, .085).c("sky") + cone(.006, .022, 5).at(0, .18, .085).c("glow_orange")).rad(7) + sum(ico(.012, 1).at(math.sin(a) * .15, .137, math.cos(a) * .15) for a in np.linspace(0, math.tau, 8)[:-1]).c("red")
    if k == 20:
        return cake()
    if k in (21, 54):
        ppl = box(1.8, .05, .85, .01).at(0, .72, 0).c("white") + (box(1.82, .22, .87).at(0, .54, 0)).c("sky" if k == 21 else "purple") + (box(.06, .7, .06).at(.8, 0, .33)).mx().mz().c("wood")
        m = ppl + sum((cyl(.1, .01, 14).c("white") + cyl(.03, .08, 9, .036).at(.14, 0, .03).c(c)).at(x, .77, z) for x, z, c in ((-.6, .25, "red"), (.6, .25, "yellow"), (-.6, -.25, "blue"), (.45, -.25, "lime")))
        if k == 21:
            return m + cake().at(0, .77, 0) + gift(.2, .15, .2, "hotpink", "white").at(-.3, .77, -.15) + sum(party(22).at(x, .78, z) for x, z in ((-.62, .22), (.58, .22))) + (rod((-.88, .75, -.4), (-1.0, 1.6, -.5), .003, 3) + rod((-.88, .75, -.4), (-.75, 1.7, -.45), .003, 3)).c("white") + ico(.14, 1).sc(1, 1.15, 1).at(-1.0, 1.74, -.5).c("red") + ico(.14, 1).sc(1, 1.15, 1).at(-.74, 1.84, -.45).c("yellow")
        return m + party(18).at(-.2, .77, -.1) + party(18).at(-.05, .77, -.18) + sum(party(19).at(.12 + (i % 3) * .08, .77, -.15 + (i // 3) * .1) for i in range(6)) + lathe([(.12, 0), (.18, .08), (.17, .08), (.11, .01), (0, .01)], 14).at(-.2, .77, .2).c("glass") + sum(ico(.035, 1).at(-.2 + math.sin(i * 2.4) * .08, .83, .2 + math.cos(i * 2.4) * .08) for i in range(7)).c("orange") + cyl(.06, .02, 12).at(.75, .77, -.28).c("gold")
    if k == 22:
        return cone(.07, .17, 12).c("hotpink") + sum(tube([(math.sin(a + p) * .07 * (1 - a / 9), a * .0189, math.cos(a + p) * .07 * (1 - a / 9)) for a in np.linspace(.2, 8, 22)], .005, 3) for p in (0, 3.14)).c("yellow") + ico(.022, 1).at(0, .175, 0).c("white") + torus(.07, .008, 12, 4).at(0, .006, 0).c("white")
    bal = lambda c, L=1.0: tube([(0, L, 0), (0, L + .05, 0), (0, L + .17, 0), (0, L + .28, 0), (0, L + .35, 0), (0, L + .38, 0)], [.02, .07, .145, .155, .1, .03], 12).c(c).smooth(60) + cone(.022, .03, 6).at(0, L - .015, 0).c(c)
    if k in (23, 24, 25):
        c = ("red", "blue", "yellow")[k - 23]
        return Obj(None).node("balloon", bal(c) + tube(curve([(0, 0, 0), (.03, .35, .02), (-.03, .7, 0), (0, 1, 0)]), .003, 3).c("white"), (0, 0, 0)).anim("float", {"balloon": [(0, (3, 0, 4)), (1.2, (-3, 0, -4), (0, .06, 0)), (2.4, (3, 0, 4))]})
    if k == 26:
        g = rng(3)
        m = Mesh()
        for i, c in enumerate(("red", "blue", "yellow", "lime", "hotpink", "orange", "violet", "cyan")):
            a = i * 2.4
            r = .16 * math.sqrt(i)
            x, z, y = math.sin(a) * r, math.cos(a) * r, 1.35 - r * .55
            m += bal(c, 0).at(x, y, z) + rod((0, 0, 0), (x, y, z), .0025, 3).c("white")
        return m + gift(.12, .08, .12, "gold", "red")
    if k == 27:
        P = curve([(-1.4, 0, 0), (-1.45, 1.2, 0), (-1.0, 2.1, 0), (0, 2.5, 0), (1.0, 2.1, 0), (1.45, 1.2, 0), (1.4, 0, 0)])
        A = np.array(P)
        L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))])
        n = 38
        P = [tuple(np.interp(t, L, A[:, q]) for q in range(3)) for t in np.linspace(0, L[-1], n)]
        return sum(ico(.17, 1).sc(1, 1.1, 1).at(*(np.array(P[i]) + np.array((.09 * math.sin(i * 2.1), .06 * math.sin(i), .11 * math.cos(i * 2.1))))).c(("hotpink", "gold", "white", "pink", "violet")[i % 5]) for i in range(n)) + sum(ico(.08, 1).at(*(np.array(P[i]) + np.array((.0, .0, .2)))).c(("white", "yellow", "hotpink")[i % 3]) for i in range(0, n, 2))
    if k == 28:
        cs = ("hotpink", "yellow", "cyan", "orange", "lime")
        b = box(.24, .24, .5, .03).at(0, .3, 0) + (box(.09, .3, .09, .01).at(.075, 0, .19)).mx().mz() + box(.15, .32, .15, .02).rx(-18).at(0, .48, .24) + box(.14, .15, .27, .02).at(0, .72, .3) + (box(.03, .1, .02).at(.05, .86, .2)).mx()
        return Obj(None).node("body", b.c("hotpink").cif("yellow", lambda x, y, z: int(y * 17) % 5 == 1).cif("cyan", lambda x, y, z: int(y * 17) % 5 == 2).cif("orange", lambda x, y, z: int(y * 17) % 5 == 3).cif("lime", lambda x, y, z: int(y * 17) % 5 == 4) + sum(box(.27, .012, .52).at(0, .32 + i * .05, 0).c(cs[i]) for i in range(5)) + (ico(.018, 0).at(.075, .82, .34)).mx().c("black") + sum(rod((0, .35, -.25), (math.sin(i) * .06, .15, -.36), .008, 3).c(cs[i % 5]) for i in range(6)) + rod((0, .54, 0), (0, 1.7, 0), .008, 4).c("wheat"), (0, 1.7, 0)).anim("swing", {"body": [(0, (0, 0, 0)), (.2, (0, 0, 24)), (.7, (0, 0, -18)), (1.2, (0, 0, 10)), (1.6, (0, 0, -5)), (1.9, (0, 0, 0))]})
    if k == 29:
        g = rng(2)
        return (cone(.05, .16, 11).rx(180).at(0, .16, 0).c("purple") + pipe(.051, .042, .015, 11).at(0, .15, 0).c("gold") + torus(.035, .004, 9, 3).at(0, .09, 0).c("gold") + sum(box(.014, .003, .014).rx(float(g.uniform(0, 90))).ry(float(g.uniform(0, 90))).at(float(g.uniform(-.12, .12)), float(g.uniform(.2, .42)), float(g.uniform(-.1, .1))).c(("red", "yellow", "cyan", "lime", "hotpink")[i % 5]) for i in range(24)) + sum(tube([(math.sin(a) * (.02 + .015 * t) + .008 * math.sin(t * 5), .16 + t * .03, math.cos(a) * (.02 + .015 * t)) for t in range(7)], .003, 3).c(c) for a, c in ((0, "red"), (2, "yellow"), (4, "cyan"))))
    if k == 30:
        g = rng(7)
        return sum(box(.025, .002, .018).rx(float(g.uniform(-40, 40))).ry(float(g.uniform(0, 180))).at(float(g.uniform(-.6, .6)), .012 + float(g.uniform(0, .03)), float(g.uniform(-.6, .6))).c(("red", "yellow", "cyan", "lime", "hotpink", "gold")[i % 6]) for i in range(90))
    if k == 31:
        n = 11
        P = [(-1.5 + 3 * i / (n - 1), 1 - .3 * (1 - (2 * i / (n - 1) - 1) ** 2), 0) for i in range(n)]
        return tube(P, .008, 4).c("white") + sum(extrude([(-.12, 0), (0, -.25), (.12, 0)], .008).at((P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2 + .01, 0).c(("red", "yellow", "blue", "green", "orange")[i % 5]) for i in range(n - 1))
    if k == 32:
        return box(2.9, .5, .02).c("sky") + (box(2.9, .03, .025) + box(2.9, .03, .025).at(0, .47, 0)).c("hotpink") + text("HAPPY BIRTHDAY", .22, .012).at(0, .14, .01).c("white") + (rod((1.44, .45, 0), (1.7, .75, 0), .008, 3) + ico(.05, 1).at(1.38, .4, .02)).mx().c("yellow")
    if k == 33:
        return cyl(.03, .2, 10).at(0, .25, 0).c("red") + cone(.04, .08, 10).at(0, .45, 0).c("yellow") + sum(torus(.031, .004, 10, 3).at(0, y, 0) for y in (.29, .35, .41)).c("yellow") + cyl(.006, .45, 5).at(.032, 0, 0).c("wood_light") + rod((0, .25, 0), (-.01, .2, .02), .003, 3).c("cream") + extrude(star(5, .02, .009), .006).at(0, .34, .032).c("white")
    if k == 34:
        return box(.34, .2, .34, .005).c("navy") + (cyl(.035, .1, 9).cen(3, .1).cen(3, 0, 0, .1)).at(0, .15, 0).c("red") + (cyl(.026, .103, 9).cen(3, .1).cen(3, 0, 0, .1)).at(0, .15, 0).c("black") + text("BOOM", .1, .01).at(0, .05, .17).c("yellow") + extrude(star(8, .06, .03), .008).ry(90).at(.17, .1, 0).c("orange") + tube([(.05, .15, .17), (.08, .1, .2), (.12, .02, .24)], .004, 3).c("cream")
    if k in (35, 36, 37):
        c, d = (("glow_red", "glow_orange"), ("glow_blue", "glow_cyan"), ("glow_yellow", "glow_white"))[k - 35]
        m = Mesh()
        seen = []
        for v in ico(1, 1).v:
            if not any(np.allclose(v, s) for s in seen):
                seen.append(v)
        for i, v in enumerate(seen):
            L = 1.0 if i % 2 else .8
            m += rod(tuple(v * .25), tuple(v * L), .008, 3, .022).c(c) + ico(.035, 0).at(*(v * (L + .06))).c(d)
        return Obj(None).node("burst", m.at(0, 1.1, 0), (0, 1.1, 0)).anim("rise", {"burst": [(0, (0, 0, 0), (0, -.9, 0)), (.5, (0, 60, 0), (0, 0, 0)), (1.5, (0, 90, 0), (0, -.15, 0))]})
    if k == 38:
        return rod((0, 0, 0), (0, .35, 0), .003, 4).c("steel") + cyl(.005, .15, 6).at(0, .15, 0).c("gray") + sum(rod((0, .31, 0), tuple(np.array((0, .31, 0)) + v * .09), .0018, 3) for v in [np.array(q) for q in rng(3).normal(size=(26, 3)) / 1.7]).c("glow_yellow") + ico(.013, 0).at(0, .31, 0).c("glow_white")
    if k == 39:
        return tube([(0, .8, 0), (0, .05, 0)], .005, 4).c("wheat") + sum((cyl(.017, .07, 8).rz(-55).at(.01, .1 + i * .055, 0).c("red") + cyl(.0175, .008, 8).rz(-55).at(.01, .1 + i * .055, 0).c("gold")).ry(i * 90 % 360 + (i % 2) * 20) for i in range(12)) + box(.06, .06, .02).at(0, .78, 0).c("gold")
    if k == 40:
        return Obj(None).node("lantern", ico(.2, 2).sc(1.15, .85, 1.15).at(0, .62, 0).c("red") + (tube([(0, .46, .1), (0, .53, .2), (0, .62, .235), (0, .71, .2), (0, .78, .1)], .006, 3)).rad(12).c("gold") + cyl(.09, .04, 12).at(0, .78, 0).c("gold") + cyl(.09, .04, 12).at(0, .43, 0).c("gold") + rod((0, .8, 0), (0, 1.1, 0), .006, 4).c("gold") + ico(.025, 0).at(0, .4, 0).c("red") + sum(rod((math.sin(a) * .01, .39, math.cos(a) * .01), (math.sin(a) * .025, .12, math.cos(a) * .025), .005, 3) for a in np.linspace(0, math.tau, 9)[:-1]).c("red"), (0, 1.1, 0)).anim("sway", {"lantern": [(0, (4, 0, 5)), (1.1, (-4, 0, -5)), (2.2, (4, 0, 5))]})
    if k == 41:
        return Obj(None).node("lantern", lathe([(.14, 0), (.2, .25), (.19, .4), (.1, .48), (0, .49)], 10).c("glow_orange") + torus(.14, .008, 10, 4).c("wood") + (rod((.14, 0, 0), (-.14, 0, 0), .005, 3) + rod((0, 0, .14), (0, 0, -.14), .005, 3)).c("wood") + cone(.03, .07, 6).c("glow_yellow"), (0, .2, 0)).anim("float", {"lantern": [(0, (2, 0, 2)), (1.5, (-2, 45, -2), (0, .15, 0)), (3, (2, 90, 2))]})
    if k == 42:
        h = box(.7, .4, .6, .08).at(0, .5, 0).c("red") + box(.62, .14, .5, .04).at(0, .5, .42).c("red") + (ico(.1, 1).at(.16, .72, .62)).c("red").mx() + (ico(.05, 0).at(.16, .72, .7)).mx().c("black") + (ico(.13, 1).at(.2, .92, .24).c("white") + ico(.07, 1).at(.21, .93, .34).c("black") + extrude([(-.14, 0), (.16, .05), (.2, .14), (-.1, .06)], .05).at(.2, 1.03, .26).c("gold")).mx() + (tube([(.18, .95, -.1), (.3, 1.2, -.25), (.24, 1.4, -.2)], [.06, .045, .01], 6)).mx().c("gold")
        return Obj(h + (cone(.03, .1, 4).rx(180).cen(6, .1)).at(0, .5, .64).c("white") + (extrude([(0, 0), (.25, .1), (.2, .22), (.35, .3), (0, .4)], .04).at(.33, .5, -.05)).mx().c("gold") + (tube([(.28, .6, .66), (.5, .75, .85), (.62, .6, 1.0)], [.02, .015, .004], 4)).mx().c("gold") + sum(ico(.05, 0).at(x, .92, .02) for x in (-.05, .05)).c("yellow")).node("jaw", box(.58, .1, .5, .04).at(0, .28, .38).c("red") + box(.3, .04, .5, .02).at(0, .37, .42).c("hotpink") + (cone(.03, .08, 4).cen(5, .1)).at(0, .37, .6).c("white") + (tube([(0, .3, .6), (0, .12, .72), (.05, 0, .66)], [.06, .05, .01], 5)).c("white"), (0, .45, .1)).anim("chomp", {"jaw": [(0, (0, 0, 0)), (.15, (20, 0, 0)), (.3, (0, 0, 0)), (.45, (20, 0, 0)), (.6, (0, 0, 0))]})
    if k == 43:
        return box(.09, .17, .006, .001).c("red") + extrude([(-.045, .17), (0, .13), (.045, .17)], .004).at(0, 0, .004).c("red_dark") + cyl(.022, .003, 14).rx(90).at(0, .08, .003).c("gold") + text("$", .025, .002).at(0, .068, .006).c("red") + (box(.092, .004, .008).at(0, .012, 0) + box(.092, .004, .008).at(0, .16, 0)).c("gold")
    if k == 44:
        return loft([[(x * w, y, z * d) for x, z in ((1, 0), (.8, .7), (0, 1), (-.8, .7), (-1, 0), (-.8, -.7), (0, -1), (.8, -.7))][::-1] for y, w, d in ((0, .05, .035), (.02, .08, .05), (.045, .11, .05), (.06, .12, .045))]).c("gold") + ico(.045, 2).sc(1, .8, 1).at(0, .06, 0).c("gold")
    if k == 45:
        return tube([(0, 0, -.32), (0, 0, -.25), (0, 0, 0), (0, 0, .25), (0, 0, .32)], [.33, .38, .42, .38, .33], 16).at(0, .85, 0).c("red") + (cyl(.335, .02, 16).rx(90).at(0, .85, .315)).c("cream") + (cyl(.335, .02, 16).rx(-90).at(0, .85, -.315)).c("cream") + (torus(.335, .025, 16, 4).rx(90).at(0, .85, .3)).mz().c("gold") + (rod((.42, 0, .28), (-.35, .62, .2), .035, 6) + rod((-.42, 0, .28), (.35, .62, .2), .035, 6)).mz().c("wood_dark") + (rod((.18, 1.25, .35), (.05, .95, .4), .015, 6) + ico(.03, 1).at(.05, .95, .4)).mx().c("wood_light") + rod((-.4, .06, 0), (.4, .06, 0), .03, 6).c("wood_dark") + extrude(ngon(16, .13), .01).at(0, .85, .33).c("red")
    if k == 46:
        arm = lambda r: tube([(r, .32, 0)] + [(math.cos(a) * r, .32 - math.sin(a) * r * .85, 0) for a in np.linspace(.2, math.pi / 2, 6)], .011, 6)
        cd = lambda x, h: cyl(.018, .025, 8, .022).at(x, h, 0).c("gold") + cyl(.009, .08, 7).at(x, h + .02, 0).c("sky") + cone(.008, .03, 5).at(x, h + .1, 0).c("glow_orange")
        return lathe([(.09, 0), (.09, .015), (.03, .035), (.015, .06), (0, .06)], 12).c("gold") + cyl(.012, .36, 8).at(0, .03, 0).c("gold") + sum(arm(r).mx() for r in (.06, .12, .18, .24)).c("gold") + sum(cd(s * r, .32) for s in (1, -1) for r in (.06, .12, .18, .24)) + cd(0, .37)
    if k == 47:
        return (cone(.035, .035, 4).rx(180).ry(45).at(0, .035, 0) + box(.05, .05, .05, .003).at(0, .034, 0)).c("blue") + cyl(.007, .035, 7).at(0, .083, 0).c("wood_light") + sum(text(t, .032, .003).at(0, .043, .025).ry(a) for t, a in (("N", 0), ("G", 90), ("H", 180), ("S", 270))).c("gold")
    if k == 48:
        return cyl(.24, .015, 18, .26).sc(1.25, 1, 1).c("silver") + (ico(.13, 2).sc(1, .8, 1.3).at(0, .12, 0) + (tube([(.09, .1, .1), (.14, .13, .05), (.11, .14, -.08)], [.03, .055, .02], 7) + tube([(.07, .1, -.1), (.1, .11, -.2), (.09, .12, -.26)], [.055, .04, .018], 7)).mx()).c("meat_cooked") + (rod((.09, .12, -.25), (.09, .125, -.31), .012, 5) + ico(.017, 0).at(.09, .125, -.31)).mx().c("bone") + sum(ico(.035, 1).at(math.sin(a) * .24, .04, math.cos(a) * .19) for a in np.linspace(.3, math.tau + .3, 9)[:-1]).c("orange") + (leafy(.09, "leaf").rx(75).at(0, .02, .2)).rad(9).sc(1.2, 1, 1)
    if k == 49:
        P = curve([(-.32, .12, -.2), (-.3, .2, -.12), (-.18, .18, -.02), (0, .16, .05), (.16, .16, .12)])
        return tube(P, [.012 + .148 * (q / (len(P) - 1)) ** 1.2 for q in range(len(P))], 11).c("wood_light") + torus(.16, .02, 14, 5).rx(90).ry(66).at(.16, .16, .12).c("wood") + ico(.1, 1).sc(1, .8, 1).at(.32, .09, .2).c("pumpkin") + sum(ico(.045, 1).at(x, y, z) for x, y, z in ((.24, .2, .17), (.2, .05, .28), (.36, .045, .06))).c("red") + sum(ico(.024, 0).at(.23 + math.sin(i * 2.4) * .05, .1 + (i % 4) * .025, .24 + math.cos(i * 2.4) * .05) for i in range(14)).c("grape") + tube([(.2, .22, .1), (.4, .2, .22)], [.03, .01], 7).c("yellow") + tube([(.15, .12, .2), (.32, .03, .4)], [.028, .012], 7).c("yellow") + ico(.05, 1).at(.44, .05, .28).c("orange") + (leafy(.13, "leaf_dark").rz(-70).at(.2, .02, .35) + leafy(.13, "orange").rz(-40).at(.35, .02, .3))
    if k == 50:
        m = Mesh()
        R = .2
        for i in range(8):
            t = -math.pi / 2 + math.pi * (i + .5) / 8
            n = max(4, int(16 * math.cos(t)))
            for j in range(n):
                m += box(math.tau * R * math.cos(t) / n * .88, .068, .012).at(0, -.034, 0).rx(-math.degrees(t)).at(0, math.sin(t) * R, math.cos(t) * R).ry(360 * j / n).c(("silver", "chrome", "steel", "ice")[(i * 3 + j * 5) % 4])
        return Obj(None).node("ball", m.at(0, .22, 0) + ico(R * .97, 1).at(0, .22, 0).c("steel") + cyl(.03, .03, 8).at(0, .42, 0).c("silver") + rod((0, .44, 0), (0, .9, 0), .006, 4).c("steel"), (0, .22, 0)).anim("spin", {"ball": [(i * 1.0, (0, 90 * i, 0)) for i in range(5)]})
    if k == 51:
        return pipe(.09, .084, .04, 14).c("gold") + (extrude([(-.02, 0), (.02, 0), (0, .06)], .006).at(0, .04, .087)).rad(7).c("gold") + (ico(.009, 0).at(0, .105, .087)).rad(7).c("hotpink") + (ico(.007, 0).at(0, .02, .092)).rad(7).c("cyan")
    if k == 52:
        return box(1.8, .9, .6, .02).c("charcoal") + text("DJ", .4, .02).at(0, .28, .3).c("glow_pink") + (box(1.6, .03, .01).at(0, .12, .3) + box(1.6, .03, .01).at(0, .78, .3)).c("glow_cyan") + (cyl(.18, .04, 18).at(.5, .9, 0).c("gray") + cyl(.15, .045, 18).at(.5, .9, 0).c("black") + cyl(.05, .047, 12).at(.5, .9, 0).c("red") + rod((.68, .96, -.15), (.58, .955, .05), .008, 4).c("silver")).mx() + box(.45, .07, .4, .01).at(0, .9, 0).c("gray") + sum(box(.02, .02, .04).at(-.15 + i * .075, .97, -.05 + (i * 7 % 5) * .025).c("glow_green") for i in range(5)) + sum(cyl(.012, .015, 7).at(-.15 + i * .075, .97, -.13).c("white") for i in range(5)) + (box(.55, 1.5, .5, .02).at(1.35, 0, -.1).c("black") + cyl(.2, .02, 16).rx(90).at(1.35, .4, .15).c("gray") + cyl(.2, .02, 16).rx(90).at(1.35, .9, .15).c("gray") + cyl(.07, .03, 12).rx(90).at(1.35, .4, .155).c("charcoal") + cyl(.07, .03, 12).rx(90).at(1.35, .9, .155).c("charcoal") + cyl(.09, .02, 12).rx(90).at(1.35, 1.3, .15).c("gray")).mx()
    tr = lambda a, b: beam(a, b, .22, .22).c("steel")
    return box(6, .7, 4).c("charcoal") + box(6.05, .06, 4.05).at(0, .68, 0).c("wood") + (box(.05, .45, 4.0).at(3.01, .1, 0)).mx().c("navy") + box(5.8, .08, .02).at(0, .4, 2.02).c("glow_cyan") + ((cyl(.09, 3.8, 8).at(2.8, .7, 1.7) + cyl(.09, 3.8, 8).at(2.8, .7, -1.7) + rod((2.8, 4.4, -1.7), (2.8, 4.4, 1.7), .09, 7)).mx() + (rod((-2.8, 4.4, 1.7), (2.8, 4.4, 1.7), .09, 7)).mz()).c("steel") + box(5, 2.8, .1).at(0, 1.1, -1.75).c("screen") + extrude(star(5, .9, .4), .05).at(0, 2.5, -1.68).c("glow_pink") + sum((cyl(.13, .25, 9).rx(155).at(x, 4.35, 1.7).c("black") + cyl(.11, .03, 9).rx(155).at(x, 4.13, 1.8).c(c)) for x, c in ((-2, "glow_pink"), (-1, "glow_yellow"), (0, "glow_cyan"), (1, "glow_yellow"), (2, "glow_pink"))) + (box(.7, 1.6, .6, .02).at(2.2, .74, 1.2).c("black") + (cyl(.22, .02, 14).rx(90).at(2.2, 1.15, 1.5) + cyl(.22, .02, 14).rx(90).at(2.2, 1.75, 1.5)).c("gray")).mx() + (cyl(.015, 1.3, 6).at(0, .74, 1.2) + cyl(.12, .03, 10).at(0, .74, 1.2) + ico(.045, 1).at(0, 2.08, 1.2)).c("black") + sum(box(1.0, .23 * (3 - i), .3).at(-1.8, 0, 2.15 + i * .3) for i in range(3)).c("wood_dark")
