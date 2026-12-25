"""House interiors: living room, bedroom, kitchen, bathroom, office, electronics, lamps, decor and 2 m room walls/floors. For life sims, horror, tycoon and any indoor scene."""
from font import text
from kit import *

legs4 = lambda w, d, h, r=.025, c="wood": (cyl(r, h, 6, r * 1.2).at(w / 2, 0, d / 2)).mx().mz().c(c)


def panel(w, h, c, d=.02, kn="gold", kx=0, inset=.03):
    """Drawer/door front in the XY plane, bottom centre at the origin, with a knob."""
    return box(w, h, d, .005).c(c) + ico(.014, 0).at(kx, h / 2, d / 2 + .012).c(kn)


@model("furniture seat living room indoor", v={"wood": dict(k=0, c="wood"), "white": dict(k=0, c="white"), "cushion": dict(k=0, c="wood_dark", s="red"), "dining": dict(k=1), "modern": dict(k=2, c="orange"), "office": dict(k=3), "gaming": dict(k=3, c="red"), "armchair": dict(k=4, c="teal"), "armchair_brown": dict(k=4, c="leather"), "recliner": dict(k=4, c="maroon", f=1), "beanbag": dict(k=5), "rocking": dict(k=6), "folding": dict(k=7), "wheelchair": dict(k=8), "bar_stool": dict(k=9), "highchair": dict(k=10)}, limit=2500)
def chair(k, c="charcoal", s=None, f=0):
    if k in (0, 1):
        b = box(.44, .04, .42, .01).at(0, .44, 0).c(c if k == 0 else "wood_dark") + legs4(.38, .36, .44, .02, c if k == 0 else "wood_dark")
        b += (box(.04, .52, .035).at(.19, .46, -.19).mx() + box(.42, .09, .03, .01).at(0, .86, -.19)).c(c if k == 0 else "wood_dark")
        b += (box(.05, .36, .02).cen(3, .1).at(0, .5, -.19).c(c) if k == 0 else box(.34, .3, .04, .015).at(0, .54, -.19).c("cream") + box(.42, .05, .4, .02).at(0, .47, .01).c("cream"))
        return b + (box(.4, .05, .38, .02).at(0, .475, .01).c(s) if s else Mesh())
    if k == 2:
        sh = loft([[(-w, y, z), (w, y, z), (w, y - .03, z - .012), (-w, y - .03, z - .012)] for w, y, z in ((.18, .46, .24), (.24, .43, .1), (.24, .45, -.12), (.23, .6, -.24), (.17, .84, -.28))])
        return sh.c(c) + (rod((.1, .43, .08), (.2, 0, .2), .014, 5).mx().mz()).c("wood_light")
    if k == 3:
        g = c != "charcoal"
        b = (box(.34, .035, .06, .01).at(.17, .07, 0) + ico(.035, 1).sc(.7, 1, 1).at(.32, .035, 0)).rad(5).c("black") + cyl(.03, .35, 8).at(0, .08, 0).c("gray") + box(.5, .08, .48, .03).at(0, .43, 0).c(c if g else "charcoal")
        bk = extrude([(-.22, 0), (.22, 0), (.24, .3), (.2, .68), (.14, .84), (-.14, .84), (-.2, .68), (-.24, .3)] if g else [(-.2, 0), (.2, 0), (.23, .3), (.18, .52), (-.18, .52), (-.23, .3)], .07, .02).rx(-8).at(0, .52, -.22)
        return b + bk.c(c if g else "charcoal") + (box(.08, .7, .08, .01).rx(-8).at(.1, .56, -.215).mx().c("black") if g else Mesh()) + (box(.04, .2, .04).at(.28, .46, 0) + box(.07, .03, .26, .01).at(.28, .65, 0)).mx().c("black")
    if k == 4:
        b = box(.9, .22, .8, .04).at(0, .1, 0).c(c) + box(.16, .52, .8, .05).at(.4, .1, 0).mx().c(c) + box(.7, .68, .2, .07).rx(-8).at(0, .3, -.3).c(c) + box(.6, .16, .6, .05).at(0, .31, .07).c(c) + cyl(.03, .1, 6).at(.38, 0, .33).mx().mz().c("wood_dark")
        return b + ((box(.6, .1, .5, .04).at(0, .34, .66).c(c) + box(.5, .06, .04).at(0, .28, .42).c("gray")) if f else Mesh())
    if k == 5:
        return ico(.42, 2).sc(1, .75, 1).map(lambda x, y, z: (x, y + (.18 * max(0, -z) if y > 0 else 0), z)).at(0, .27, 0).map(lambda x, y, z: (x, max(0, y), z)).c("purple")
    if k == 6:
        b = box(.5, .04, .46, .01).at(0, .4, 0).c("wood") + (box(.04, .75, .04).rx(-10).at(.22, .42, -.2) + box(.04, .36, .04).at(.22, .08, .18) + box(.04, .36, .04).at(.22, .08, -.18) + box(.05, .03, .46, .01).at(.24, .64, -.02) + box(.035, .22, .035).at(.24, .43, .17)).mx().c("wood") + box(.03, .6, .02).rx(-10).cen(5, .08).at(0, .46, -.2).c("wood_light") + box(.5, .1, .04, .01).rx(-10).at(0, 1.05, -.31).c("wood")
        return b + (tube([(.22, .16, -.5), (.22, .04, -.25), (.22, 0, 0), (.22, .04, .25), (.22, .16, .45)], .025, 5)).mx().c("wood_dark")
    if k == 7:
        return box(.42, .03, .4, .01).at(0, .44, 0).c("blue") + box(.4, .22, .03, .01).at(0, .62, -.24).c("blue") + (rod((.2, 0, .22), (.2, .86, -.26), .014, 5) + rod((.2, 0, -.2), (.2, .46, .16), .014, 5)).mx().c("gray")
    if k == 8:
        return box(.46, .06, .44, .02).at(0, .48, 0).c("black") + box(.44, .46, .05, .02).at(0, .54, -.22).c("black") + (torus(.3, .02, 18, 5).rz(90).at(.3, .3, -.08) + cyl(.04, .04, 8).at(0, -.02, 0).rz(90).at(.3, .3, -.08) + torus(.08, .022, 10, 5).rz(90).at(.25, .09, .34)).mx().c("charcoal") + (rod((.3, .3, -.08), (.3, .3 + .28, -.08), .006, 4) + rod((.3, .3, -.08), (.3, .02, -.08), .006, 4) + rod((.3, .3, -.36), (.3, .3, .2), .006, 4) + rod((.24, .1, .34), (.24, .72, .12), .014, 5) + rod((.24, .72, .12), (.24, .72, -.22), .014, 5) + rod((.24, .5, -.24), (.24, 1.0, -.24), .014, 5) + rod((.24, 1.0, -.24), (.24, 1.0, -.36), .018, 5)).mx().c("silver") + box(.15, .02, .16, .005).at(.12, .1, .46).mx().c("gray") + rod((.12, .46, .22), (.12, .12, .42), .012, 5).mx().c("silver")
    if k == 9:
        return cyl(.2, .03, 14).c("chrome") + cyl(.025, .72, 8).c("chrome") + torus(.14, .012, 14, 5).at(0, .25, 0).c("chrome") + cyl(.18, .07, 14, .19).at(0, .7, 0).c("red") + pipe(.195, .17, .025, 14).at(0, .7, 0).c("chrome")
    return (rod((.12, .9, .1), (.24, 0, .24), .018, 5).mx().mz()).c("wood_light") + box(.32, .04, .3, .01).at(0, .62, 0).c("white") + box(.32, .4, .04, .02).at(0, .64, -.15).c("mint") + box(.42, .03, .22, .01).at(0, .84, .2).c("white") + box(.03, .24, .3).at(.16, .62, 0).mx().c("white") + box(.24, .03, .12).at(0, .36, .2).c("white")


@model("furniture seat living room indoor", v={"gray": dict(c="gray"), "red": dict(c="red"), "blue": dict(c="blue_dark"), "corner": dict(c="cream", k=1), "chesterfield": dict(c="leather_dark", k=2), "loveseat": dict(c="hotpink", w=1.4), "ottoman": dict(c="gray", k=3)})
def sofa(c, k=0, w=2.0):
    if k == 3:
        return box(.7, .28, .5, .06).at(0, .1, 0).c(c) + legs4(.55, .35, .1, .025, "wood_dark")
    b = box(w, .24, .85, .04).at(0, .1, 0).c(c) + box(.2, .5 if k != 2 else .64, .85, .07).at(w / 2 - .1, .1, 0).mx().c(c) + box(w - .3, .66, .22, .07).rx(-6).at(0, .22, -.32).c(c)
    n = 3 if w > 1.5 else 2
    cw = (w - .4) / n
    b += (box(cw - .01, .16, .62, .05).cen(n, cw).at(0, .33, .08) + box(cw - .01, .42, .16, .06).rx(-10).cen(n, cw).at(0, .47, -.2)).c(c)
    if k == 2:
        b += cyl(.11, .85, 10).rx(90).at(w / 2 - .09, .74, -.425).mx().c(c) + ico(.014, 0).cen(9, .18).rep(2, 0, .14, 0).at(0, .56, -.1).c("gold")
    else:
        b += box(.36, .36, .12, .05).rx(-20).rz(8).at(w / 2 - .42, .5, -.02).c("yellow" if c != "cream" else "teal")
    if k == 1:
        b += box(.85, .24, .9, .04).at(w / 2 - .425, .1, .8).c(c) + box(.62, .16, .85, .05).at(w / 2 - .52, .33, .8).c(c) + box(.2, .5, .9, .07).at(w / 2 - .1, .1, .8).c(c)
    return b + legs4(w - .15, .7, .1, .025, "wood_dark")


@model("furniture table living room indoor", v={"dining": dict(k=0), "round": dict(k=1), "coffee": dict(k=2), "coffee_glass": dict(k=3), "side": dict(k=4), "desk": dict(k=5), "desk_office": dict(k=6), "standing": dict(k=7), "tv_stand": dict(k=8), "vanity": dict(k=9), "workbench": dict(k=10), "kids": dict(k=11), "pool": dict(k=12), "foosball": dict(k=13), "ping_pong": dict(k=14), "cloth": dict(k=15)}, limit=3500)
def table(k):
    if k == 0:
        return box(1.8, .06, .95, .015).at(0, .7, 0).c("wood") + box(1.6, .08, .78).at(0, .62, 0).c("wood_dark") + (box(.09, .7, .09, .01).at(.8, 0, .38)).mx().mz().c("wood_dark")
    if k == 1:
        return cyl(.6, .05, 18, b=.01).at(0, .7, 0).c("wood_light") + lathe([(.3, 0), (.28, .04), (.06, .1), (.05, .4), (.08, .7)], 10).c("wood_light")
    if k == 2:
        return box(1.1, .05, .6, .01).at(0, .38, 0).c("wood") + box(1.0, .03, .5).at(0, .14, 0).c("wood") + box(.06, .4, .06).at(.5, 0, .25).mx().mz().c("wood_dark")
    if k == 3:
        return box(1.1, .02, .6).at(0, .4, 0).c("glass_blue") + (rod((.45, .4, .22), (.52, 0, .27), .015, 5)).mx().mz().c("chrome") + box(.9, .015, .45).at(0, .15, 0).c("glass")
    if k == 4:
        return cyl(.25, .03, 14).at(0, .55, 0).c("white") + (rod((0, .55, .12), (0, 0, .24), .012, 5)).rad(3).c("wood")
    if k in (5, 6):
        o = k == 6
        c, d = ("white", "gray") if o else ("wood", "wood_dark")
        return box(1.5, .04, .7, .008).at(0, .71, 0).c(c) + box(.4, .7, .64).at(.52, .01, 0).c(d) + sum(panel(.36, .2, c, .02, "silver" if o else "gold").at(.52, .05 + i * .22, .325) for i in range(3)) + (box(.04, .71, .64).at(-.7, 0, 0).c(d)) + box(1.0, .35, .02).at(-.18, .34, -.3).c(d)
    if k == 7:
        return box(1.4, .04, .7, .01).at(0, 1.02, 0).c("wood_light") + (box(.08, 1.0, .1).at(.5, .02, 0) + box(.09, .03, .65, .01).at(.5, 0, 0)).mx().c("charcoal") + box(1.0, .06, .04).at(0, .94, 0).c("charcoal") + box(.12, .03, .03).at(.55, 1.0, .34).c("black")
    if k == 8:
        return box(1.7, .4, .42, .01).at(0, .1, 0).c("wood_dark") + (panel(.4, .32, "wood", .02, "gold", .15)).at(-.58, .14, .21) + panel(.4, .32, "wood", .02, "gold", -.15).at(.58, .14, .21) + box(.68, .14, .02).at(0, .15, .205).c("black") + box(.68, .14, .02).at(0, .32, .205).c("black") + legs4(1.5, .3, .1, .025, "gold")
    if k == 9:
        return box(1.0, .04, .45, .01).at(0, .72, 0).c("white") + box(.96, .16, .42).at(0, .56, 0).c("white") + panel(.44, .13, "white").at(.24, .575, .21).mx() + legs4(.88, .34, .56, .025, "white") + cyl(.32, .03, 18).rx(90).at(0, 1.12, -.2).c("gold") + cyl(.29, .035, 18).rx(90).at(0, 1.12, -.2).c("ice") + (cyl(.025, .08, 7).at(.35, .76, .05).c("hotpink") + cyl(.02, .05, 7).at(.28, .76, .08).c("gold") + box(.06, .04, .06).at(-.33, .76, .05).c("violet"))
    if k == 10:
        return box(1.8, .08, .75, .01).at(0, .82, 0).c("wood") + (box(.1, .82, .1).at(.8, 0, .3)).mx().mz().c("wood_dark") + box(1.6, .04, .6).at(0, .2, 0).c("wood_dark") + box(1.8, .9, .04).at(0, .9, -.36).c("wood_light") + (box(.03, .34, .03).c("wood") + box(.14, .06, .05).at(0, .32, 0).c("iron")).at(-.6, 1.15, -.31) + (box(.03, .4, .02).c("steel") + torus(.04, .014, 8, 4, 270).rx(90).at(0, .42, 0).c("steel")).at(-.3, 1.15, -.32) + (extrude([(0, 0), (.45, 0), (.45, .07), (0, .14)], .01).c("steel") + box(.1, .14, .03).at(-.03, 0, 0).c("red")).at(.05, 1.3, -.32) + (box(.12, .1, .16).c("iron") + box(.12, .1, .05).at(0, .08, .1).c("iron") + box(.12, .1, .05).at(0, .08, .0).c("iron") + rod((0, .12, .12), (0, .12, .28), .012, 5).c("steel")).at(.65, .9, .2) + box(.4, .2, .25, .01).at(-.4, .24, 0).c("red")
    if k == 11:
        return cyl(.4, .04, 14).at(0, .44, 0).c("yellow") + (cyl(.03, .45, 7).at(.28, 0, 0)).rad(4).c("blue") + (cyl(.13, .03, 10).at(.0, .26, 0).c("red") + (cyl(.015, .26, 6).at(.08, 0, 0)).rad(3).c("green")).at(.62, 0, .1)
    if k == 12:
        bed = box(2.3, .16, 1.25, .02).at(0, .68, 0).c("wood_dark") + box(2.05, .02, 1.0).at(0, .825, 0).c("green") + (box(2.3, .06, .13, .015).at(0, .83, .56).mz() + box(.13, .06, 1.25, .015).at(1.085, .83, 0).mx()).c("wood_dark")
        g = rng(1)
        cols = ("yellow", "blue", "red", "purple", "orange", "green", "maroon", "black", "yellow", "blue")
        balls = sum(ico(.03, 1).at(.5 + i * .054, .872, (j - i / 2) * .062).c(cols[(i * (i + 1) // 2 + j) % 10]) for i in range(4) for j in range(i + 1)) + ico(.03, 1).at(-.55, .872, 0).c("white")
        return bed + cyl(.065, .012, 10).at(1.0, .885, .48).mx().mz().c("black") + cyl(.06, .012, 10).at(0, .885, .53).mz().c("black") + balls + (cyl(.09, .7, 8, .12).at(.95, 0, .42)).mx().mz().c("wood") + tube([(-1.3, .9, .15), (-.6, .885, .02)], [.014, .006], 6).c("wood_light")
    if k == 13:
        b = box(1.3, .3, .75, .01).at(0, .6, 0).c("wood") + box(1.16, .02, .6).at(0, .84, 0).c("green") + (box(1.3, .12, .04).at(0, .86, .355).mz() + box(.04, .12, .75).at(.63, .86, 0).mx()).c("wood") + (box(.08, .62, .08).at(.55, 0, .28)).mx().mz().c("charcoal")
        for i, (n, c) in enumerate(((1, "red"), (2, "red"), (3, "blue"), (5, "red"), (5, "blue"), (3, "red"), (2, "blue"), (1, "blue"))):
            x = -.5 + i * .143
            b += rod((x, .95, -.52), (x, .95, .52), .008, 5).c("chrome") + (box(.025, .09, .03).at(0, .865, 0) + ico(.018, 0).at(0, .97, 0)).cen(n, 0, 0, .11).at(x, 0, 0).c(c) + cyl(.018, .1, 7).rx(90).at(x, .95, .5 if c == "red" else -.6).c("black")
        return b
    if k == 14:
        return box(2.74, .04, 1.52).at(0, .72, 0).c("blue_dark") + (box(2.74, .004, .03).at(0, .76, .74).mz() + box(.03, .004, 1.52).at(1.35, .76, 0).mx() + box(2.74, .004, .015).at(0, .76, 0)).c("white") + box(.015, .15, 1.7).at(0, .76, 0).c("lightgray") + rod((.5, .72, .55), (.9, 0, .6), .025, 5).mx().mz().c("gray") + (cyl(.085, .015, 12).c("red") + box(.03, .02, .1).at(0, 0, .12).c("wood")).ry(30).at(-.9, .765, .3) + ico(.02, 1).at(-.6, .785, .1).c("white")
    w = [(math.sin(a) * r, y, math.cos(a) * r) for r, y in ((.62, .74), (.66, .3)) for a in np.linspace(0, math.tau, 17)[:-1]]
    ring = lambda r, y, k2=0: [(math.sin(a) * (r + (k2 if i % 2 else -k2)), y, math.cos(a) * (r + (k2 if i % 2 else -k2))) for i, a in enumerate(np.linspace(0, math.tau, 21)[:-1])]
    return loft([ring(.66, .12, .03), ring(.62, .7), ring(.6, .74)]).c("white") + cyl(.05, .1, 8).at(0, .74, 0).c("glass") + cyl(.03, .15, 7).at(.05, 0, 0).c("wood_dark") + ico(.05, 1).at(0, .94, 0).c("red") + cyl(.006, .15, 4).at(0, .78, 0).c("leaf")


@model("furniture bedroom indoor", v={"single": dict(w=1.0, c="blue"), "double": dict(w=1.7, c="red"), "king": dict(w=2.0, c="violet", k=1), "canopy": dict(w=1.7, c="hotpink", k=2), "bunk": dict(w=1.0, c="green", k=3), "kids": dict(w=.9, c="red", k=4), "crib": dict(w=.7, c="mint", k=5), "hospital": dict(w=.95, c="white", k=6), "mattress": dict(w=1.0, c="white", k=7), "hammock": dict(w=1.0, c="orange", k=8), "sleeping": dict(w=.8, c="moss", k=9)}, limit=2500)
def bed(w, c, k=0):
    def bedding(y, L=2.0, pil=None):
        return box(w - .06, .2, L - .08, .05).at(0, y, 0).c("white") + box(w, .15, L * .68, .05).at(0, y + .08, L * .15).c(c) + box(w * 1.01, .06, .24, .02).at(0, y + .18, -L * .14).c("white") + (box(.52 if w > 1.2 else w * .7, .12, .34, .05).at(w / 4 if w > 1.2 else 0, y + .19, -L * .38)).c("cream") + (box(.52, .12, .34, .05).at(-w / 4, y + .19, -L * .38).c("cream") if w > 1.2 else Mesh())
    if k in (0, 1, 2):
        b = box(w + .06, .22, 2.06, .02).at(0, .1, 0).c("wood") + legs4(w - .05, 1.9, .12, .04, "wood_dark") + bedding(.3)
        b += (box(w + .1, .75, .08, .02).at(0, .2, -1.03).c("wood_dark") + box(w + .1, .2, .06, .02).at(0, .25, 1.03).c("wood_dark")) if k != 1 else (extrude([(-w / 2 - .1, 0), (w / 2 + .1, 0), (w / 2 + .1, .85), (w * .25, 1.05), (0, 1.12), (-w * .25, 1.05), (-w / 2 - .1, .85)], .12, .04).at(0, .15, -1.05).c("purple") + ico(.018, 0).cen(7, w / 8).rep(3, 0, .2, 0).at(0, .55, -.98).c("gold"))
        if k == 2:
            b += (box(.07, 2.1, .07).at(w / 2, 0, 1.0)).mx().mz().c("wood_dark") + box(w + .15, .08, 2.15, .02).at(0, 2.1, 0).c("wood_dark") + (box(.05, 1.75, .3, .02).at(w / 2, .35, -.8)).mx().c("pink") + (box(w + .1, .25, .03).at(0, 1.88, 1.03).mz() + box(.03, .25, 2.1).at(w / 2 + .02, 1.88, 0).mx()).c("pink")
        return b
    if k == 3:
        fr = box(w + .06, .12, 2.04, .01)
        return (fr.at(0, .3, 0) + fr.at(0, 1.35, 0) + (box(.07, 1.95, .07).at(w / 2, 0, .98)).mx().mz() + box(.05, .05, 1.95).at(w / 2, 1.75, 0).mx()).c("wood_light") + bedding(.4, 1.95) + bedding(1.45, 1.95).c("sky") + (rod((w / 2 + .08, 0, .5), (w / 2 + .08, 1.7, .5), .02, 5) + rod((w / 2 + .08, 0, .85), (w / 2 + .08, 1.7, .85), .02, 5) + rod((w / 2 + .08, .25, .5), (w / 2 + .08, .25, .85), .016, 5).rep(5, 0, .28, 0)).c("gray")
    if k == 4:
        car = extrude([(-.95, .1), (1.05, .1), (1.15, .25), (1.1, .42), (.6, .5), (.55, .4), (-.6, .4), (-.75, .75), (-1.0, .75)], .07, .02).ry(-90)
        wh = cyl(.2, .1, 12).rz(-90)
        return car.at(w / 2, 0, 0).mx().c("red") + box(w, .3, .06).at(0, .12, 1.1).c("red") + box(w, .62, .06).at(0, .12, -.96).c("red") + (wh.at(w / 2 + .02, .2, .65) + wh.at(w / 2 + .02, .2, -.6)).mx().c("black") + (cyl(.1, .13, 9).rz(-90).at(w / 2 + .02, .2, .65) + cyl(.1, .13, 9).rz(-90).at(w / 2 + .02, .2, -.6)).mx().c("silver") + ico(.07, 1).at(.28, .3, 1.13).mx().c("yellow") + bedding(.25, 1.9).c("white").at(0, 0, .05) + box(w - .05, .12, 1.1, .04).at(0, .41, .4).c("blue")
    if k == 5:
        bars = cyl(.012, .55, 5)
        return (box(w, .04, 1.2).at(0, .35, 0) + box(.05, .95, .05).at(w / 2 - .02, 0, .58).mx().mz() + (box(.04, .04, 1.2).at(w / 2 - .02, .9, 0) + bars.cen(11, 0, 0, .1).at(w / 2 - .02, .37, 0)).mx() + (box(w, .04, .04).at(0, .9, .58) + bars.cen(6, .1).at(0, .37, .58)).mz()).c("white") + box(w - .06, .1, 1.12, .03).at(0, .39, 0).c("cream") + box(w - .08, .06, .7, .02).at(0, .47, .18).c(c) + ico(.07, 1).at(.1, .55, -.35).c("wood") + ico(.03, 0).at(.06, .62, -.35).c("wood") + ico(.03, 0).at(.14, .62, -.35).c("wood")
    if k == 6:
        return box(w, .08, 2.0, .01).at(0, .5, 0).c("lightgray") + bedding(.58, 1.95).cif("sky", lambda x, y, z: y > .72 and z > -.3) + (box(w, .45, .04, .01).at(0, .6, -1.02) + box(w, .3, .04, .01).at(0, .5, 1.02)).c("lightgray") + (rod((w / 2 + .02, .95, -.5), (w / 2 + .02, .95, .35), .016, 5) + rod((w / 2 + .02, .82, -.5), (w / 2 + .02, .82, .35), .012, 5) + rod((w / 2 + .02, .6, -.5), (w / 2 + .02, .95, -.5), .016, 5) + rod((w / 2 + .02, .6, .35), (w / 2 + .02, .95, .35), .016, 5)).mx().c("silver") + (cyl(.02, .45, 5).at(w / 2 - .1, .08, .85) + ico(.05, 0).at(w / 2 - .1, .05, .85)).mx().mz().c("gray") + rod((.6, .5, -.95), (.6, 1.9, -.95), .014, 5).c("silver") + box(.12, .2, .05, .02).at(.6, 1.65, -.95).c("glass_blue")
    if k == 7:
        return box(w, .2, 2.0, .05).c("cream") + (box(w * 1.004, .015, 2.004).at(0, .05, 0) + box(w * 1.004, .015, 2.004).at(0, .14, 0)).c("sky")
    if k == 8:
        s = loft([[(x, .9 - .45 * math.cos(z * 1.35) * (1 - .55 * (x / .4) ** 2), z) for x in (-.4, -.2, 0, .2, .4)] + [(x, .885 - .45 * math.cos(z * 1.35) * (1 - .55 * (x / .4) ** 2), z) for x in (.4, .2, 0, -.2, -.4)] for z in np.linspace(-1.05, 1.05, 11)])
        s = s if s.volume() > 0 else Mesh(s.v, s.f[:, ::-1], s.col, s.sm)
        return s.c("orange").cif("cream", lambda x, y, z: math.sin(z * 9) > .3) + (box(.1, 1.5, .1).at(0, 0, 1.55) + beam((0, .05, 1.55), (0, .05, .9), .08) + beam((0, .7, 1.5), (0, .05, 1.0), .06) + box(1.0, .06, .1).at(0, 0, 1.5)).mz().c("wood") + (rod((.38, .86, 1.03), (0, 1.3, 1.52), .008, 3).mx() + rod((0, .8, 1.03), (0, 1.3, 1.52), .008, 3)).mz().c("cream")
    return box(w, .1, 1.9, .05).c(c) + box(w * .8, .1, .35, .05).at(0, .06, -.72).c("cream") + box(.02, .03, 1.2).at(.12, .09, .2).c("yellow")


@model("furniture bedroom storage indoor", v={"wardrobe": dict(k=0), "wardrobe_white": dict(k=0, c="white", d="lightgray"), "dresser": dict(k=1), "nightstand": dict(k=2), "shelf": dict(k=3), "shelf_books": dict(k=4), "shelf_wall": dict(k=5), "filing": dict(k=6), "locker": dict(k=7), "shoe_rack": dict(k=8), "coat_rack": dict(k=9), "toy_box": dict(k=10), "safe": dict(k=11), "box_open": dict(k=12), "box_closed": dict(k=13), "laundry_basket": dict(k=14), "suitcase": dict(k=15)}, limit=3500)
def storage(k, c="wood", d="wood_dark"):
    if k == 0:
        dr = lambda s: panel(.56, 1.8, d, .03, "gold", -s * .22)
        o = Obj(box(1.2, 2.0, .6, .01).c(c) + box(1.26, .06, .66, .01).at(0, 2.0, 0).c(d) + box(1.14, 1.84, .02).at(0, .1, .3).c("black"))
        return o.node("door_l", dr(1).at(.285, .12, .32), (.57, .1, .31)).node("door_r", dr(-1).at(-.285, .12, .32), (-.57, .1, .31)).anim("open", {"door_l": [(0, (0, 0, 0)), (.6, (0, 100, 0))], "door_r": [(0, (0, 0, 0)), (.6, (0, -100, 0))]})
    if k in (1, 2):
        w, n = (1.1, 3) if k == 1 else (.45, 2)
        o = Obj(box(w, n * .24 + .06, .45, .01).at(0, .08, 0).c("wood") + box(w + .05, .03, .48, .008).at(0, n * .24 + .13, 0).c("wood_dark") + legs4(w - .1, .34, .1, .025, "wood_dark"))
        for i in range(n):
            f = box(w - .06, .2, .025, .006).c("wood_light") + (ico(.018, 0).at(w * .22 if k == 1 else 0, .1, .025).mx() if k == 1 else ico(.018, 0).at(0, .1, .025)).c("gold") + box(w - .1, .14, .36).at(0, .02, -.19).c("wood_dark")
            y = .12 + i * .24
            o.node(f"drawer_{i}", f.at(0, y, .235), (0, y, .235)).anim(f"open_{i}", {f"drawer_{i}": [(0, (0, 0, 0), (0, 0, 0)), (.4, (0, 0, 0), (0, 0, .26))]})
        return o
    if k in (3, 4):
        b = (box(.03, 1.8, .32).at(.45, 0, 0).mx() + box(.9, .03, .32).rep(5, 0, .43, 0).at(0, .05, 0) + box(.9, 1.8, .015).at(0, 0, -.155)).c("white")
        if k == 3:
            return b
        g = rng(4)
        cs = ("red", "blue", "green", "amber", "purple", "teal", "maroon", "cream", "navy", "orange")
        for r in range(4):
            x = -.42
            while x < (.42 if r != 2 else .05):
                t = g.uniform(.03, .055)
                b += box(t * .94, g.uniform(.24, .34), .22).at(x + t / 2, .08 + r * .43, .02).c(cs[int(g.integers(10))])
                x += t
        return b + (cyl(.06, .12, 8, .08).c("cream") + ico(.11, 1).at(0, .2, 0).c("leaf")).at(.28, .94, .02)
    if k == 5:
        return box(1.0, .04, .25, .005).c("wood") + box(.03, .14, .18).at(.38, -.14, -.02).mx().c("black") + sum(box(.04, h, .17).at(-.42 + i * .043, .04, 0).c(q) for i, (h, q) in enumerate(((.24, "red"), (.2, "teal"), (.26, "navy"), (.22, "amber")))) + (cyl(.05, .1, 8, .06).c("white") + ico(.08, 1).at(0, .16, 0).c("green")).at(.3, .04, 0) + (box(.16, .2, .02).c("gold") + box(.12, .16, .025).at(0, .02, 0).c("sky")).rx(-8).at(.02, .04, -.03)
    if k == 6:
        o = Obj(box(.46, 1.3, .6, .01).c("gray"))
        for i in range(4):
            o.node(f"drawer_{i}", (box(.42, .29, .03, .005).c("lightgray") + box(.14, .025, .03).at(0, .2, .025).c("chrome") + box(.1, .05, .01).at(0, .12, .018).c("white") + box(.38, .22, .5).at(0, .02, -.26).c("darkgray")).at(0, .03 + i * .315, .31), (0, .03 + i * .315, .31)).anim(f"open_{i}", {f"drawer_{i}": [(0, (0, 0, 0), (0, 0, 0)), (.4, (0, 0, 0), (0, 0, .42))]})
        return o
    if k == 7:
        o = Obj((box(.02, 1.9, .45).at(.19, 0, 0).mx() + box(.4, .02, .45) + box(.4, .02, .45).at(0, 1.88, 0) + box(.4, .02, .45).at(0, 1.5, 0) + box(.4, 1.9, .02).at(0, 0, -.215)).c("blue_dark"))
        return o.node("door", (box(.36, 1.84, .02, .004).c("blue") + box(.2, .015, .01).rep(4, 0, .04, 0).at(0, 1.6, .012).c("navy") + box(.2, .015, .01).rep(4, 0, .04, 0).at(0, .15, .012).c("navy") + box(.03, .12, .03).at(.13, .95, .015).c("silver")).at(0, .03, .215), (-.18, .03, .215)).anim("open", {"door": [(0, (0, 0, 0)), (.5, (0, -110, 0))]})
    if k == 8:
        sh = lambda c: (sect([(-.13, 0, .1, .08, .07), (0, 0, .07, .08, .06), (.1, 0, .05, .09, .07), (.14, 0, .02, .05)], .2).at(.05, 0, 0).mx()).c(c)
        return (box(.03, .7, .3).at(.4, 0, 0).mx() + box(.8, .025, .3).rx(12).rep(3, 0, .27, 0).at(0, .06, 0)).c("wood") + sum(sh(q).rx(12).at(x, .1 + r * .27, 0) for r, x, q in ((0, -.22, "red"), (0, .2, "white"), (1, -.2, "black"), (1, .22, "leather"), (2, 0, "blue")))
    if k == 9:
        return cyl(.03, 1.7, 8).c("wood_dark") + (rod((0, .25, 0), (.28, 0, 0), .022, 5)).rad(4).c("wood_dark") + (tube([(0, 1.45, 0), (.14, 1.5, 0), (.18, 1.62, 0)], .013, 5)).rad(4).c("wood_dark") + ico(.045, 1).at(0, 1.72, 0).c("wood_dark") + loft([[(-.09, 1.52, .16), (.09, 1.52, .16), (.09, 1.52, .22), (-.09, 1.52, .22)][::-1], [(-.2, .75, .12), (.2, .75, .12), (.2, .75, .26), (-.2, .75, .26)][::-1]]).c("red") + (cyl(.16, .015, 12).rx(90) + cyl(.09, .1, 10, .08).rx(90)).rz(0).ry(90).at(.2, 1.58, 0).c("leather")
    if k == 10:
        return box(.9, .45, .5, .02).c("sky") + box(.92, .05, .52, .01).at(0, .4, 0).c("yellow") + extrude(star(5, .13, .055), .01).at(-.22, .2, .255).c("yellow") + (ico(.12, 1).at(-.25, .5, 0).c("red") + (ico(.13, 1).at(0, .52, .05) + ico(.09, 1).at(0, .7, .05) + ico(.035, 0).at(.07, .78, .05).mx()).at(.1, 0, 0).c("wood") + box(.13, .13, .13).ry(25).rz(15).at(.32, .42, -.03).c("green"))
    if k == 11:
        o = Obj(box(.7, .8, .6, .03).c("darkgray") + box(.12, .06, .12).at(.26, -.0, .2).mx().mz().c("black"))
        return o.node("door", (box(.6, .68, .06, .02).c("gunmetal") + cyl(.07, .04, 12).rx(90).at(0, .42, .03).c("silver") + cyl(.03, .06, 8).rx(90).at(0, .42, .03).c("black") + (box(.02, .2, .02).at(0, -.1, 0) + box(.2, .02, .02).at(0, -.01, 0)).at(0, .2, .06).c("silver")).at(0, .06, .31), (-.3, .06, .31)).anim("open", {"door": [(0, (0, 0, 0)), (.7, (0, -110, 0))]})
    if k in (12, 13):
        b = (box(.5, .4, .012).at(0, 0, .2).mz() + box(.012, .4, .4).at(.25, 0, 0).mx() + box(.5, .012, .4)).c("wood_light")
        if k == 13:
            return b + box(.5, .012, .4).at(0, .4, 0).c("wood_light") + (box(.06, .004, .41).at(0, .412, 0) + box(.06, .1, .004).at(0, .31, .208).mz()).c("cream") + text("FRAGILE", .05, .004).at(0, .15, .208).c("red")
        return b + (box(.5, .012, .2).at(0, 0, .1).rx(35).at(0, .4, .2)).mz().c("wood_light") + (box(.012, .2, .4).rz(-40).at(.25, .4, 0)).mx().c("wood_light") + box(.46, .02, .36).at(0, .3, 0).c("cream")
    if k == 14:
        return pipe(.26, .24, .5, 12).c("white") + cyl(.24, .04, 12).c("white") + sum(pipe(.265, .25, .03, 12).at(0, y, 0) for y in (.05, .25, .47)).c("sky") + sum(rock(.13, i, sub=1).at(x, .47, z).c(q) for i, (x, z, q) in enumerate(((.08, .05, "red"), (-.1, .02, "white"), (.02, -.1, "blue"), (0, .1, "yellow"))))
    return Obj(box(.5, .7, .24, .03).at(0, .05, 0).c("teal") + box(.02, .72, .25).at(.12, .04, 0).mx().c("cyan") + cyl(.035, .03, 8).at(0, -.015, 0).rz(90).at(.2, .035, .08).mx().mz().c("black") + (box(.02, .3, .02).at(.1, .74, -.08).mx() + box(.22, .03, .03, .01).at(0, 1.03, -.08)).c("gray"))


@model("kitchen appliance indoor", v={"counter": dict(k=0), "counter_corner": dict(k=1), "sink": dict(k=2), "stove": dict(k=3), "fridge": dict(k=4), "fridge_retro": dict(k=4, c="mint"), "dishwasher": dict(k=5), "cabinet_wall": dict(k=6), "hood": dict(k=7), "island": dict(k=8), "microwave": dict(k=9), "toaster": dict(k=10), "kettle": dict(k=11), "coffee_machine": dict(k=12), "blender": dict(k=13), "pot": dict(k=14), "pan": dict(k=15), "knife_block": dict(k=16), "cutting_board": dict(k=17), "plate": dict(k=18), "bowl": dict(k=19), "mug": dict(k=20), "glass": dict(k=21), "wine_glass": dict(k=22), "utensils": dict(k=23), "rolling_pin": dict(k=24), "scale": dict(k=25), "stand_mixer": dict(k=26), "trash_bin": dict(k=27), "spatula": dict(k=28), "whisk": dict(k=29)}, limit=2500)
def kitchen(k, c="lightgray"):
    base = lambda w=.6: box(w, .78, .58).at(0, .08, 0).c("white") + box(w, .08, .5).c("charcoal")
    top = lambda w=.6: box(w, .04, .64, .005).at(0, .86, .02).c("charcoal")
    if k == 0:
        return Obj(base() + top()).node("drawer", panel(.56, .16, "cream", .02, "gold").at(0, .68, .3), (0, .68, .3)).node("door", panel(.56, .54, "cream", .02, "gold", .2).at(0, .11, .3), (-.28, .11, .3)).anim("open", {"door": [(0, (0, 0, 0)), (.4, (0, -95, 0))]})
    if k == 1:
        return box(.9, .78, .58).at(.15, .08, 0).c("white") + box(.58, .78, .9).at(-.01, .08, .15).at(0, 0, .0).c("white") + extrude([(-.32, -.3), (.6, -.3), (.6, .34), (.34, .34), (.34, .6), (-.32, .6)], .04).rx(90).flip("z").at(0, .88, 0).c("charcoal") + panel(.24, .72, "cream", .02, "gold").at(.46, .11, .3) + panel(.24, .72, "cream", .02, "gold").ry(90).at(.29, .11, .46)
    if k == 2:
        w = .8
        return box(w, .78, .58).at(0, .08, 0).c("white") + box(w, .08, .5).c("charcoal") + (box(w, .04, .12).at(0, .86, .28) + box(w, .04, .14).at(0, .86, -.23) + box(.1, .04, .64).at(.35, .86, .02).mx()).c("charcoal") + (box(.6, .16, .02).at(0, .74, .21).mz() + box(.02, .16, .42).at(.29, .74, .02).mx() + box(.6, .02, .42).at(0, .72, .02)).c("steel") + tube([(0, .9, -.22), (0, 1.15, -.22), (0, 1.2, -.12), (0, 1.12, -.02)], .016, 6).c("chrome") + cyl(.02, .05, 7).at(.12, .9, -.22).mx().c("chrome") + panel(.38, .72, "cream", .02, "gold", -.14).at(.195, .11, .3) + panel(.38, .72, "cream", .02, "gold", .14).at(-.195, .11, .3)
    if k == 3:
        o = Obj(box(.6, .86, .6, .01).at(0, .02, 0).c("lightgray") + box(.6, .025, .6).at(0, .88, 0).c("black") + (torus(.085, .012, 12, 4).at(.14, .91, .13)).mx().mz().c("darkgray") + box(.6, .16, .05).at(0, .9, -.28).c("lightgray") + cyl(.022, .025, 8).rx(90).cen(5, .1).at(0, .8, .3).c("black") + box(.16, .07, .01).at(0, .95, -.253).c("screen"))
        return o.node("door", (box(.56, .48, .03, .01).c("lightgray") + box(.42, .28, .035).at(0, .08, 0).c("glass_dark") + rod((-.22, .43, .04), (.22, .43, .04), .012, 5).c("chrome")).at(0, .2, .31), (0, .2, .31)).anim("open", {"door": [(0, (0, 0, 0)), (.5, (85, 0, 0))]})
    if k == 4:
        d = "steel" if c == "lightgray" else c
        o = Obj(box(.74, 1.8, .62, .02 if c == "lightgray" else .06).at(0, .02, 0).c(d) + box(.66, 1.68, .02).at(0, .08, .305).c("white") + box(.6, .02, .1).rep(4, 0, .28, 0).at(0, .25, .27).c("glass_blue"))
        hn = lambda h: rod((-.3, .1, .05), (-.3, .1 + h, .05), .014, 5).c("chrome")
        return o.node("door", (box(.72, 1.15, .07, .015).c(d) + hn(.6).at(0, .4, .02)).at(0, .04, .35), (.36, .04, .35)).node("freezer", (box(.72, .56, .07, .015).c(d) + hn(.3).at(0, 0, .02)).at(0, 1.22, .35), (.36, 1.22, .35)).anim("open", {"door": [(0, (0, 0, 0)), (.6, (0, 110, 0))]})
    if k == 5:
        return Obj(box(.6, .82, .56).at(0, .04, 0).c("lightgray") + top()).node("door", (box(.58, .7, .03, .008).c("steel") + box(.58, .1, .032).at(0, .6, 0).c("charcoal") + box(.05, .02, .01).at(.18, .64, .018).c("glow_green") + rod((-.2, .54, .04), (.2, .54, .04), .011, 5).c("chrome")).at(0, .1, .3), (0, .1, .3)).anim("open", {"door": [(0, (0, 0, 0)), (.5, (88, 0, 0))]})
    if k == 6:
        return Obj(box(.8, .7, .32).c("white")).node("door_l", panel(.39, .66, "cream", .02, "gold", -.15).at(.198, .02, .17), (.39, .02, .17)).node("door_r", panel(.39, .66, "cream", .02, "gold", .15).at(-.198, .02, .17), (-.39, .02, .17)).anim("open", {"door_l": [(0, (0, 0, 0)), (.4, (0, 100, 0))], "door_r": [(0, (0, 0, 0)), (.4, (0, -100, 0))]})
    if k == 7:
        return loft([[(-.3, 0, .28), (.3, 0, .28), (.3, 0, -.22), (-.3, 0, -.22)], [(-.3, .06, .28), (.3, .06, .28), (.3, .06, -.22), (-.3, .06, -.22)], [(-.14, .28, .02), (.14, .28, .02), (.14, .28, -.22), (-.14, .28, -.22)], [(-.14, .8, .02), (.14, .8, .02), (.14, .8, -.22), (-.14, .8, -.22)]]).c("steel") + box(.12, .01, .06).at(.15, -.008, .1).mx().c("glow_white")
    if k == 8:
        return box(1.6, .8, .7).at(0, .08, 0).c("teal") + box(1.5, .08, .6).c("charcoal") + box(1.8, .06, .95, .01).at(0, .88, .05).c("marble") + sum(panel(.36, .7, "teal", .02, "gold", .13).ry(180).at(x, .13, -.355) for x in (-.58, -.19, .19, .58))
    if k == 9:
        return Obj(box(.5, .3, .36, .01).c("lightgray") + box(.12, .26, .01).at(.18, .02, .18).c("charcoal") + box(.08, .035, .012).at(.18, .22, .183).c("glow_green") + box(.02, .02, .012).cen(3, .03).rep(3, 0, .035, 0).at(.18, .08, .183).c("white")).node("door", (box(.36, .28, .02, .005).c("charcoal") + box(.27, .19, .022).at(0, .045, 0).c("glass_dark") + box(.015, .22, .03).at(.16, .03, .015).c("silver")).at(-.065, .01, .185), (-.245, .01, .185)).anim("open", {"door": [(0, (0, 0, 0)), (.4, (0, -100, 0))]})
    if k == 10:
        return box(.3, .18, .17, .03).at(0, .01, 0).c("red") + (box(.22, .02, .03).at(0, .18, .035)).mz().c("black") + (extrude(rrect(.13, .13, .03), .015).at(0, .19, .035)).mz().c("bread") + box(.03, .02, .03).at(.16, .12, 0).c("black") + cyl(.015, .02, 7).rz(-90).at(.15, .06, .04).c("silver")
    if k == 11:
        return lathe([(.1, 0), (.11, .02), (.105, .12), (.07, .19), (.0, .2)], 12).c("teal") + ico(.018, 0).at(0, .215, 0).c("black") + tube([(0, .08, .09), (0, .12, .16), (0, .17, .2)], [.025, .018, .012], 6).c("teal") + tube([(0, .17, -.07), (0, .28, -.07), (0, .3, .02), (0, .24, .07)], .011, 5).c("black")
    if k == 12:
        return box(.26, .04, .32, .01).c("charcoal") + box(.26, .36, .14, .01).at(0, .03, -.09).c("charcoal") + box(.26, .1, .3, .01).at(0, .3, -.01).c("charcoal") + cyl(.03, .04, 8).at(0, .26, .06).c("chrome") + (lathe([(.05, 0), (.06, .03), (.055, .1), (.04, .12)], 9).c("glass") + cyl(.052, .06, 9).at(0, .01, 0).c("chocolate") + tube([(.05, .1, 0), (.09, .09, 0), (.055, .03, 0)], .008, 4).c("black")).at(0, .045, .06) + box(.04, .02, .01).at(-.06, .34, .143).c("glow_red") + box(.08, .03, .01).at(.05, .335, .143).c("screen")
    if k == 13:
        return lathe([(.09, 0), (.09, .04), (.065, .13), (.05, .15)], 10).c("red") + lathe([(.05, .15), (.075, .38), (.075, .4)], 10).c("glass") + cyl(.052, .15, 10, .065).at(0, .16, 0).c("hotpink") + cyl(.078, .03, 10).at(0, .4, 0).c("black") + box(.02, .2, .02).at(.1, .18, 0).c("glass") + cyl(.02, .015, 8).rx(90).at(0, .07, .08).c("silver")
    if k == 14:
        return Obj(pipe(.13, .12, .15, 14).c("steel") + cyl(.125, .1, 14).at(0, .005, 0).c("orange") + (box(.05, .015, .06, .005).at(.15, .11, 0)).mx().c("black")).node("lid", lathe([(.132, .15), (.13, .16), (.06, .18), (0, .185)], 14).c("steel") + ico(.018, 0).at(0, .2, 0).c("black"), (0, .15, 0))
    if k == 15:
        return lathe([(0, .008), (.115, .008), (.14, .045), (.145, .045), (.12, 0), (0, 0)][::-1], 14).c("charcoal") + beam((0, .035, .13), (0, .06, .34), .025, .015).c("wood_dark")
    if k == 16:
        return box(.1, .2, .14, .01).rx(-18).c("wood") + (box(.018, .1, .024, .004).cen(3, .03).rep(2, 0, -.02, .045)).rx(-18).at(0, .19, -.08).c("black")
    if k == 17:
        return box(.38, .02, .25, .008).c("wood_light") + (cyl(.032, .012, 10).c("tomato")).rep(4, .035).rz(0).at(-.1, .02, .04) + ico(.035, 1).at(.12, .05, .06).c("tomato") + (extrude([(0, 0), (.17, 0), (.17, .015), (.12, .035), (0, .035)], .004).c("steel") + box(.1, .025, .014, .004).at(-.05, .006, 0).c("black")).rx(-90).ry(12).at(.0, .024, -.05)
    if k == 18:
        return lathe([(0, .004), (.07, .004), (.115, .018), (.12, .014), (.075, 0), (0, 0)][::-1], 18).c("white") + pipe(.112, .104, .001, 18).at(0, .0155, 0).c("blue")
    if k == 19:
        return lathe([(0, .012), (.05, .015), (.085, .07), (.09, .07), (.06, .008), (.035, 0), (0, 0)][::-1], 14).c("sky")
    if k == 20:
        return pipe(.04, .035, .09, 12).c("red") + cyl(.037, .075, 12).at(0, .002, 0).c("chocolate") + torus(.026, .006, 9, 5, 180).rz(-90).rx(0).at(.038, .045, 0).c("red")
    if k == 21:
        return pipe(.034, .03, .12, 12).c("glass") + cyl(.031, .08, 12).at(0, .005, 0).c("water")
    if k == 22:
        return lathe([(.035, 0), (.034, .003), (.005, .008), (.004, .09), (.012, .1), (.038, .13), (.036, .19), (.034, .19), (.035, .13), (0, .105)], 12).c("glass") + lathe([(0, .106), (.032, .132), (.034, .15), (0, .15)], 12).c("maroon")
    if k == 23:
        fk = box(.012, .003, .13, .001) + box(.024, .003, .03).at(0, 0, .075) + box(.004, .003, .04).cen(4, .0065).at(0, 0, .105)
        kn = box(.014, .005, .09, .001).at(0, 0, -.02) + extrude([(-.007, 0), (.009, 0), (.011, .09), (.004, .12), (-.007, .11)], .002).rx(90).at(0, .003, .025)
        sp = box(.01, .003, .13, .001) + ico(.02, 1).sc(.9, .25, 1.4).at(0, .003, .085)
        return (fk.at(-.05, 0, 0) + kn + sp.at(.05, 0, 0)).c("silver")
    if k == 24:
        return (cyl(.03, .26, 10).at(0, -.13, 0) + (cyl(.012, .07, 7).at(0, .13, 0) + ico(.014, 0).at(0, .2, 0)).mz().rx(0)).rz(90).at(0, .03, 0).c("wood_light") + cyl(.012, .4, 7).at(0, -.2, 0).rz(90).at(0, .03, 0).c("wood")
    if k == 25:
        return box(.2, .06, .22, .015).c("white") + cyl(.09, .01, 14).at(0, .07, -.02).c("steel") + cyl(.02, .02, 7).at(0, .055, -.02).c("gray") + box(.08, .025, .005).rx(-25).at(0, .02, .108).c("glow_green")
    if k == 26:
        return box(.2, .05, .36, .02).c("red") + box(.12, .26, .12, .03).at(0, .03, -.12).c("red") + ico(.1, 1).sc(.75, .75, 1.8).at(0, .34, 0).c("red") + cyl(.02, .1, 7).at(0, .19, .09).c("chrome") + lathe([(.05, .05), (.1, .12), (.11, .2), (.105, .2), (.09, .12), (0, .07)], 12).at(0, 0, .09).c("steel") + cyl(.015, .02, 7).rz(-90).at(.07, .34, -.02).c("black")
    if k == 27:
        return Obj(cyl(.17, .55, 12, .18).at(0, .02, 0).c("steel") + cyl(.175, .03, 12).c("black") + box(.1, .02, .08).at(0, .01, .2).c("black")).node("lid", lathe([(.185, .57), (.18, .6), (.1, .65), (0, .66)], 12).c("charcoal"), (0, .57, -.18)).anim("open", {"lid": [(0, (0, 0, 0)), (.3, (-75, 0, 0))]})
    if k == 28:
        return beam((0, .01, -.2), (0, .02, .06), .02, .01).c("black") + box(.07, .004, .1, .001).at(0, .006, .1).c("steel") + (box(.006, .006, .06).cen(3, .018).at(0, .0055, .1)).c("charcoal")
    return cyl(.01, .13, 7).c("steel") + sum(tube([(0, .12, 0), (.03, .18, 0), (.034, .24, 0), (0, .29, 0), (-.034, .24, 0), (-.03, .18, 0), (0, .12, 0)], .0022, 3).ry(a) for a in (0, 45, 90, 135)).c("silver")


@model("bathroom indoor", v={n: dict(k=i) for i, n in enumerate(("toilet", "bathtub", "bathtub_claw", "shower", "sink", "mirror", "towel_rack", "toilet_paper", "washing_machine", "dryer", "plunger", "scale", "soap", "toothbrush", "medicine_cabinet", "rubber_mat"))}, limit=2500)
def bath(k):
    if k == 0:
        o = Obj(lathe([(.13, 0), (.11, .1), (.16, .28), (.2, .36), (.2, .39), (.14, .39), (.1, .25), (0, .2)], 12).sc(.95, 1, 1.25).at(0, 0, .08).c("white") + cyl(.12, .01, 10).at(0, .27, .08).c("water") + box(.4, .36, .17, .02).at(0, .38, -.24).c("white") + box(.42, .035, .19, .01).at(0, .74, -.24).c("white") + box(.06, .015, .02).at(-.14, .68, -.15).c("chrome") + box(.22, .38, .2).at(0, 0, -.14).c("white"))
        return o.node("lid", cyl(.205, .02, 14).sc(.95, 1, 1.25).at(0, .41, .08).c("white"), (0, .4, -.14)).anim("open", {"lid": [(0, (0, 0, 0)), (.4, (-100, 0, 0))]})
    if k in (1, 2):
        w = "white"
        f = lambda s, y: [(math.copysign(abs(math.cos(a)) ** .5, math.cos(a)) * .85 * s, y, math.copysign(abs(math.sin(a)) ** .5, math.sin(a)) * .4 * s) for a in np.linspace(0, -math.tau, 21)[:-1]]
        y0 = .02 if k == 1 else .15
        tb = loft([f(.8 if k == 2 else 1, y0), f(1, y0 + (.5 if k == 2 else .54)), f(1.03, y0 + .55), f(.95, y0 + .55), f(.9, y0 + .3), f(.72, y0 + .1)])
        return tb.c(w) + loft([f(.7, y0 + .1), f(.92, y0 + .42)]).c("water") + sum(ico(r, 1).at(x, y0 + .44, z) for x, z, r in ((-.4, .1, .09), (-.28, -.08, .11), (-.5, -.1, .08), (-.15, .12, .07))).c("snow") + (tube([(.88, y0 + .5, 0), (.88, y0 + .75, 0), (.76, y0 + .75, 0), (.74, y0 + .66, 0)], .02, 6) + cyl(.02, .06, 7).at(.86, y0 + .56, .12).mz()).c("chrome" if k == 1 else "gold") + (sum(ico(.05, 1).sc(1, 1.8, 1).at(x, .08, z) for x in (-.55, .55) for z in (-.22, .22)).c("gold") if k == 2 else Mesh())
    if k == 3:
        return box(.9, .08, .9, .01).c("white") + cyl(.04, .005, 9).at(0, .08, 0).c("chrome") + box(.9, 2.0, .02).at(0, .08, -.44).c("lightgray") + box(.02, 1.9, .9).at(-.44, .08, 0).c("glass_blue") + box(.45, 1.9, .02).at(-.21, .08, .44).c("glass_blue") + (box(.03, 1.95, .03).at(-.44, .08, .44) + box(.02, .3, .03).at(-.02, .9, .46)).c("chrome") + (rod((0, 1.0, -.42), (0, 2.0, -.42), .014, 5) + rod((0, 2.0, -.42), (0, 1.98, -.15), .014, 5) + cyl(.1, .02, 12).at(0, 1.95, -.15) + cyl(.03, .04, 8).rx(90).at(0, 1.05, -.43)).c("chrome")
    if k == 4:
        return box(.75, .7, .45, .01).at(0, .06, 0).c("wood") + box(.8, .04, .5, .01).at(0, .76, 0).c("marble") + panel(.35, .6, "wood_light", .02, "gold", -.13).at(.18, .1, .23) + panel(.35, .6, "wood_light", .02, "gold", .13).at(-.18, .1, .23) + lathe([(.12, .79), (.21, .9), (.2, .9), (.13, .82), (0, .81)], 14).at(0, 0, .02).c("white") + tube([(0, .8, -.2), (0, 1.02, -.2), (0, 1.02, -.08), (0, .98, -.06)], .014, 6).c("chrome")
    if k == 5:
        return box(.7, .9, .03, .008).c("gold") + box(.62, .82, .035).at(0, .04, 0).c("ice") + beam((-.15, .5, .019), (.1, .75, .019), .04, .002).c("white") + beam((-.1, .42, .019), (.18, .7, .019), .02, .002).c("white")
    if k == 6:
        return (cyl(.025, .05, 8).rx(90).at(.3, .5, 0) + ico(.02, 0).at(.3, .5, .06)).mx().c("chrome") + rod((-.3, .5, .06), (.3, .5, .06), .01, 6).c("chrome") + (box(.36, .5, .012).at(0, .02, .075) + box(.36, .3, .012).at(0, .22, .045) + cyl(.02, .36, 6).at(0, -.18, 0).rz(90).at(0, .505, .06)).c("hotpink") + box(.362, .04, .014).at(0, .08, .075).c("white")
    if k == 7:
        return (pipe(.055, .02, .1, 12).at(0, -.05, 0).rz(90)).at(0, .1, .06).c("white") + box(.1, .1, .004).at(0, .01, .113).c("white") + rod((-.07, .1, .06), (.07, .1, .06), .008, 5).c("chrome") + rod((-.07, .1, .06), (-.07, .1, 0), .008, 5).c("chrome") + cyl(.02, .01, 8).rx(90).at(-.07, .1, -.005).c("chrome")
    if k in (8, 9):
        o = Obj(box(.6, .85, .58, .015).c("white") + box(.58, .1, .01).at(0, .74, .29).c("lightgray") + cyl(.03, .025, 10).rx(90).at(.2, .79, .29).c("chrome") + box(.14, .04, .015).at(0, .77, .29).c("screen") + box(.16, .07, .015).at(-.2, .755, .29).c("lightgray") + cyl(.19, .02, 16).rx(90).at(0, .4, .285).c("charcoal"))
        o.node("drum", (cyl(.15, .02, 14).c("gray") + ico(.05, 1).at(.05, .02, .05).c("red") + ico(.06, 1).at(-.05, .02, -.03).c("sky") + ico(.045, 1).at(.02, .02, -.07).c("yellow")).rx(90).at(0, .4, .295), (0, .4, .29)).node("door", (pipe(.21, .15, .04, 16).c("lightgray" if k == 8 else "charcoal") + cyl(.16, .03, 16).c("glass_blue" if k == 8 else "glass_dark")).rx(90).at(0, .4, .3), (-.21, .4, .3))
        return o.anim("spin", {"drum": [(i * .15, (0, 0, 90 * i)) for i in range(5)]}).anim("open", {"door": [(0, (0, 0, 0)), (.4, (0, -110, 0))]})
    if k == 10:
        return lathe([(.07, 0), (.075, .02), (.05, .06), (.02, .08), (.0, .09)], 10).c("red_dark") + cyl(.012, .45, 6).at(0, .07, 0).c("wood_light")
    if k == 11:
        return box(.3, .035, .3, .02).c("white") + box(.26, .003, .26).at(0, .035, 0).c("lightgray") + box(.09, .004, .04).at(0, .037, -.09).c("glow_green")
    if k == 12:
        return box(.12, .02, .09, .008).c("mint") + box(.08, .025, .05, .01).at(0, .015, 0).c("pink") + (lathe([(.03, 0), (.033, .02), (.033, .1), (.015, .12), (.012, .14)], 9).c("teal") + cyl(.005, .03, 5).at(0, .14, 0).c("white") + box(.012, .012, .05).at(0, .165, .015).c("white")).at(.13, 0, 0)
    if k == 13:
        return pipe(.035, .03, .09, 10).c("glass") + (box(.008, .15, .006).c("blue") + box(.009, .025, .014).at(0, .125, .006).c("white")).rz(10).at(.01, .01, 0) + (box(.008, .15, .006).c("red") + box(.009, .025, .014).at(0, .125, .006).c("white")).rz(-12).at(-.01, .01, .01) + (box(.03, .12, .02, .004).c("white") + box(.031, .04, .021).at(0, .04, 0).c("cyan") + cyl(.01, .015, 7).at(0, .12, 0).c("red")).rx(90).at(.09, .01, -.05)
    if k == 14:
        return Obj(box(.45, .6, .14, .005).c("white") + box(.4, .55, .01).at(0, .025, .066).c("lightgray") + sum(cyl(.02, .07, 7).at(x, y, .04).c(q) for x, y, q in ((-.12, .05, "orange"), (-.05, .05, "white"), (.1, .05, "green"), (-.1, .3, "red"), (.05, .3, "blue")))).node("door", box(.44, .59, .02, .004).at(0, .005, .08).c("ice") + (box(.08, .025, .01).at(0, .29, .09) + box(.025, .08, .01).at(0, .263, .09)).c("red"), (-.22, .3, .08)).anim("open", {"door": [(0, (0, 0, 0)), (.4, (0, -100, 0))]})
    return box(.7, .03, .45, .01).c("sky") + ico(.03, 0).sc(1, .4, 1).cen(6, .11).cen(4, 0, 0, .1).at(0, .03, 0).c("white")


@model("electronics indoor office", v={n: dict(k=i) for i, n in enumerate(("tv", "tv_retro", "monitor", "computer", "laptop", "keyboard", "mouse", "gaming_pc", "console", "gamepad", "phone", "tablet", "speaker", "stereo", "headphones", "camera", "printer", "router", "radio_retro", "record_player", "telephone", "projector", "vr_headset", "fan", "clock_alarm", "arcade_stick", "microphone", "remote", "boombox", "typewriter", "handheld", "sewing_machine"))}, limit=3000)
def device(k):
    if k == 0:
        return box(1.3, .76, .05, .008).at(0, .1, 0).c("black") + box(1.26, .7, .01).at(0, .13, .023).c("screen") + box(.5, .02, .22, .005).c("charcoal") + box(.12, .12, .04).c("charcoal")
    if k == 1:
        return box(.7, .5, .42, .04).at(0, .1, 0).c("wood") + box(.44, .36, .03, .02).at(-.09, .17, .2).c("cream") + box(.38, .3, .04, .04).at(-.09, .2, .2).c("screen") + cyl(.03, .03, 8).rx(90).rep(2, 0, .1, 0).at(.24, .37, .2).c("black") + box(.12, .01, .02).rep(4, 0, .03, 0).at(.24, .2, .205).c("wood_dark") + (rod((0, .6, 0), (.22, .95, -.05), .007, 4)).mx().c("silver") + (cyl(.02, .12, 6).rz(8).at(.27, 0, .13)).mx().mz().c("wood_dark")
    if k == 2:
        return box(.6, .36, .03, .006).at(0, .14, 0).c("black") + box(.57, .32, .005).at(0, .165, .014).c("screen") + box(.05, .16, .03).at(0, .01, -.03).c("gray") + box(.22, .012, .16, .003).c("gray")
    if k == 3:
        return box(.48, .4, .4, .02).at(0, .16, 0).c("cream") + box(.36, .28, .02).at(0, .22, .195).c("charcoal") + box(.32, .24, .025).at(0, .24, .195).c("screen") + text(">_", .06, .005).at(-.08, .38, .209).c("glow_green") + box(.52, .15, .44, .01).c("cream") + box(.16, .025, .01).at(.12, .08, .22).c("black") + box(.16, .025, .01).at(.12, .03, .22).c("black") + box(.03, .02, .01).at(-.18, .05, .22).c("glow_green")
    if k == 4:
        return Obj(box(.34, .015, .24, .003).c("lightgray") + box(.3, .003, .1).at(0, .015, -.04).c("black") + box(.1, .002, .06).at(0, .015, .07).c("gray")).node("screen", (box(.34, .22, .01, .003).c("lightgray") + box(.32, .195, .002).at(0, .013, .006).c("screen")).rx(-15).at(0, .015, -.12), (0, .015, -.12)).anim("close", {"screen": [(0, (0, 0, 0)), (.5, (104, 0, 0))]})
    if k == 5:
        b = box(.44, .02, .15, .005).c("charcoal") + (box(.022, .01, .022, .003).cen(15, .0275).cen(4, 0, 0, .029)).at(0, .018, -.012).c("white") + box(.16, .01, .022, .003).at(0, .018, .058).c("white")
        return b + box(.022, .0105, .022, .003).at(-.192, .018, -.056).c("red")
    if k == 6:
        return ico(.05, 1).sc(.65, .5, 1.1).at(0, .012, 0).map(lambda x, y, z: (x, max(0, y), z)).c("black") + box(.006, .01, .02).at(0, .033, .025).c("glow_cyan") + tube([(0, .01, .05), (.02, .004, .12), (-.02, .004, .2)], .003, 4).c("black")
    if k == 7:
        return box(.22, .46, .45, .01).at(0, .02, 0).c("black") + box(.005, .4, .38).at(.112, .05, 0).c("glass_blue") + (torus(.055, .008, 12, 4).rx(90).rep(3, 0, .135, 0).at(0, .11, .226)).c("glow_cyan") + (cyl(.05, .01, 10).rx(90).rep(3, 0, .135, 0).at(0, .11, .22)).c("charcoal") + box(.006, .02, .3).at(.115, .2, 0).c("glow_purple") + box(.18, .02, .4).c("charcoal")
    if k == 8:
        return box(.32, .06, .26, .01).c("black") + box(.325, .008, .265).at(0, .026, 0).c("glow_blue") + cyl(.012, .004, 9).rx(90).at(.12, .045, .13).c("glow_white") + box(.14, .006, .004).at(-.05, .045, .13).c("charcoal")
    if k == 9:
        return (ico(.03, 1).sc(1, .8, 1.5).rx(-15).ry(-14).at(.058, .025, .025)).mx().c("white") + box(.11, .03, .06, .01).at(0, .015, -.01).c("white") + (cyl(.013, .014, 9).at(.026, .045, .014) + cyl(.006, .012, 7).at(.026, .038, .014)).mx().c("black") + (box(.03, .006, .01) + box(.01, .006, .03)).at(-.052, .046, -.012).c("black") + sum(ico(.006, 0).at(.052 + x, .049, -.012 + z).c(q) for x, z, q in ((.012, 0, "red"), (-.012, 0, "blue"), (0, .012, "green"), (0, -.012, "yellow"))) + ico(.007, 0).at(0, .047, -.02).c("glow_blue")
    if k in (10, 11):
        w, h = (.075, .15) if k == 10 else (.18, .25)
        return extrude(rrect(w, h, .01), .008).at(0, h / 2, 0).c("black") + extrude(rrect(w * .93, h * .93, .008), .001).at(0, h / 2, .0045).c("screen") + sum(box(w * .16, w * .16, .001).at(-w * .3 + (i % 4) * w * .2, h * .78 - i // 4 * w * .24, .0052).c(q) for i, q in enumerate(("red", "green", "yellow", "white", "orange", "hotpink", "cyan", "violet"))) + cyl(.008, .003, 8).rx(90).at(-w * .3, h * .9, -.007).c("darkgray")
    if k == 12:
        return box(.24, .4, .24, .01).c("charcoal") + (torus(.075, .012, 14, 5).rx(90).at(0, .14, .12) + torus(.035, .008, 12, 5).rx(90).at(0, .31, .12)).c("gray") + (cone(.075, .02, 14).rx(90).at(0, .14, .115) + cone(.035, .012, 12).rx(90).at(0, .31, .115)).c("black")
    if k == 13:
        return box(.42, .12, .3, .01).c("black") + box(.2, .04, .01).at(-.05, .06, .15).c("screen") + cyl(.03, .02, 12).rx(90).at(.14, .07, .15).c("silver") + box(.02, .012, .012).cen(6, .032).at(-.05, .025, .15).c("silver")
    if k == 14:
        return torus(.08, .008, 16, 5, 180).rx(-90).rz(90).at(0, .085, 0).c("black") + (cyl(.04, .03, 12).rz(-90).at(.07, .07, 0).c("black") + cyl(.036, .015, 12).rz(90).at(.07, .07, 0).c("charcoal") + cyl(.03, .003, 12).rz(-90).at(.1, .07, 0).c("glow_purple")).mx()
    if k == 15:
        return box(.14, .09, .05, .008).c("black") + box(.05, .025, .04, .006).at(0, .088, 0).c("black") + cyl(.035, .05, 12).rx(90).at(0, .045, .02).c("charcoal") + cyl(.028, .053, 12).rx(90).at(0, .045, .02).c("glass_blue") + cyl(.009, .012, 8).at(-.05, .088, 0).c("silver") + box(.142, .02, .051).at(0, .03, 0).c("leather") + box(.02, .012, .004).at(.05, .072, .026).c("white")
    if k == 16:
        return box(.45, .18, .36, .02).c("lightgray") + box(.42, .03, .3, .01).at(0, .18, -.02).c("charcoal") + box(.32, .02, .14).at(0, .03, .2).c("gray") + box(.22, .003, .14).at(0, .052, .2).c("white") + box(.22, .22, .004).rx(-15).at(0, .2, -.16).c("white") + box(.07, .04, .01).rx(-30).at(.15, .13, .18).c("screen")
    if k == 17:
        return box(.24, .035, .16, .01).c("black") + (cyl(.006, .17, 5).at(.1, .03, -.07)).mx().c("black") + cyl(.006, .17, 5).at(0, .03, -.07).c("black") + box(.01, .006, .004).cen(5, .025).at(0, .015, .08).c("glow_green")
    if k == 18:
        return box(.36, .2, .15, .03).at(0, .01, 0).c("wood") + box(.16, .13, .01).at(-.08, .045, .073).c("cream") + box(.14, .008, .012).rep(5, 0, .022, 0).at(-.08, .06, .075).c("wood_dark") + box(.13, .04, .01).at(.09, .13, .073).c("wheat") + box(.003, .035, .012).at(.07, .132, .075).c("red") + cyl(.022, .02, 9).rx(90).cen(2, .07).at(.09, .07, .073).c("gold") + tube([(-.14, .21, 0), (-.12, .26, 0), (.12, .26, 0), (.14, .21, 0)], .01, 5).c("wood_dark")
    if k == 19:
        return Obj(box(.44, .1, .36, .01).c("wood") + cyl(.015, .01, 7).at(.17, .1, .13).c("silver") + cyl(.02, .04, 8).at(.16, .1, -.12).c("silver")).node("disc", cyl(.14, .012, 24).at(-.05, .1, 0).c("black") + cyl(.045, .014, 14).at(-.05, .1, 0).c("red") + box(.02, .0145, .004).at(-.02, .1, 0).c("white"), (-.05, .1, 0)).node("arm", rod((.16, .135, -.12), (.1, .13, .06), .005, 5).c("silver") + box(.018, .012, .03).ry(-20).at(.095, .12, .07).c("black"), (.16, .13, -.12)).anim("play", {"disc": [(i * .45, (0, -90 * i, 0)) for i in range(5)]})
    if k == 20:
        return loft([[(-.1, 0, .1), (.1, 0, .1), (.1, 0, -.1), (-.1, 0, -.1)], [(-.1, .03, .1), (.1, .03, .1), (.1, .03, -.1), (-.1, .03, -.1)], [(-.07, .1, .0), (.07, .1, .0), (.07, .1, -.07), (-.07, .1, -.07)]]).c("red") + (cyl(.05, .01, 14).c("white") + cyl(.02, .012, 10).c("red") + (cyl(.008, .012, 6).at(0, 0, .036)).rad(10).c("black")).rx(38).at(0, .06, .055) + (rod((-.09, .13, -.035), (.09, .13, -.035), .013, 6) + (ico(.028, 1).sc(1, .7, 1).at(.1, .118, -.035)).mx()).c("red") + sum(torus(.01, .003, 6, 4).rx(90).at(-.1 - i * .012, .01, .02) for i in range(7)).c("black")
    if k == 21:
        return box(.34, .1, .26, .02).at(0, .02, 0).c("white") + cyl(.035, .04, 12).rx(90).at(.08, .075, .12).c("charcoal") + cyl(.028, .042, 12).rx(90).at(.08, .075, .12).c("glow_white") + box(.1, .004, .015).rep(3, 0, 0, .03).at(-.06, .12, -.03).c("gray") + cyl(.015, .02, 7).at(.12, 0, .08).mx().mz().c("black")
    if k == 22:
        return box(.18, .1, .09, .025).at(0, .02, .05).c("white") + box(.13, .06, .01, .004).at(0, .04, .093).c("charcoal") + ico(.007, 0).at(.075, .1, .094).mx().c("black") + torus(.085, .01, 16, 4).sc(1, 2.2, 1.1).at(0, .07, -.03).c("charcoal") + box(.02, .01, .16).at(0, .125, -.03).c("charcoal")
    if k == 23:
        return Obj(cyl(.13, .025, 14).c("white") + cyl(.015, .35, 7).c("white") + cyl(.04, .09, 10).rx(90).at(0, .4, -.08).c("white") + sum(torus(r, .004, 18, 4).rx(90).at(0, .4, .05) for r in (.07, .11, .15, .17)).c("lightgray") + sum(rod((0, 0, .055), (math.sin(a) * .17, math.cos(a) * .17, .05), .003, 3) for a in np.linspace(0, math.tau, 9)[:-1]).at(0, .4, 0).c("lightgray")).node("blades", sum(extrude([(-.015, .02), (.03, .02), (.07, .12), (.0, .15), (-.035, .1)], .006).ry(18).rz(a) for a in (0, 120, 240)).at(0, .4, .025).c("sky") + cyl(.022, .03, 9).rx(90).at(0, .4, .01).c("blue"), (0, .4, .025)).anim("spin", {"blades": [(i * .06, (0, 0, -90 * i)) for i in range(5)]})
    if k == 24:
        return (cyl(.06, .045, 14).rx(90).c("red") + cyl(.052, .047, 14).rx(90).c("white")).at(0, .08, -.02) + (rod((0, .08, .029), (0, .112, .029), .003, 3) + rod((0, .08, .029), (.024, .08, .029), .003, 3)).c("black") + (dome(.028, 9, 2).rz(-28).at(.036, .135, 0) + rod((.035, .035, 0), (.055, 0, .0), .007, 5)).mx().c("gold") + tube([(-.02, .15, 0), (0, .165, 0), (.02, .15, 0)], .004, 4).c("gold")
    if k == 25:
        return box(.34, .06, .22, .01).c("black") + box(.32, .005, .2).at(0, .06, 0).c("blue") + cyl(.006, .06, 5).at(-.1, .06, 0).c("silver") + ico(.02, 1).at(-.1, .135, 0).c("red") + sum(cyl(.016, .012, 9).at(.0 + i % 3 * .045, .064, -.03 + i // 3 * .05 - (i % 3 == 1) * .012).c(q) for i, q in enumerate(("red", "yellow", "green", "blue", "white", "orange")))
    if k == 26:
        return cyl(.07, .015, 12).c("black") + cyl(.008, .16, 6).c("gray") + cyl(.022, .1, 9).at(0, .15, 0).c("charcoal") + dome(.022, 9, 3).at(0, .25, 0).c("silver") + pipe(.024, .02, .012, 9).at(0, .2, 0).c("glow_red")
    if k == 27:
        return box(.045, .018, .16, .006).c("black") + cyl(.006, .004, 7).at(-.01, .017, -.065).c("red") + (cyl(.004, .004, 6).cen(3, .012).cen(4, 0, 0, .015)).at(0, .017, .0).c("white") + cyl(.013, .003, 10).at(0, .017, .055).c("gray")
    if k == 28:
        return box(.5, .22, .13, .015).c("charcoal") + (torus(.075, .01, 14, 4).rx(90).at(.16, .11, .065).c("silver") + cone(.07, .02, 12).rx(90).at(.16, .11, .06).c("black")).mx() + box(.13, .07, .01).at(0, .1, .065).c("gray") + cyl(.013, .012, 8).rx(90).cen(2, .05).at(0, .135, .065).c("white") + box(.018, .015, .01).cen(5, .025).at(0, .05, .065).c("silver") + tube([(-.2, .21, 0), (-.18, .29, 0), (.18, .29, 0), (.2, .21, 0)], .011, 5).c("silver")
    if k == 29:
        return extrude([(-.16, 0), (.17, 0), (.17, .03), (.02, .1), (-.02, .12), (-.16, .12)], .32, .01).ry(-90).c("teal") + sum((cyl(.009, .008, 7).cen(10 - r, .026)).at(0, .038 + r * .014, .15 - r * .035) for r in range(4)).c("cream") + cyl(.022, .36, 9).at(0, -.18, 0).rz(90).at(0, .135, -.07).c("black") + cyl(.012, .42, 7).at(0, -.21, 0).rz(90).at(0, .135, -.07).c("silver") + box(.2, .18, .002).rx(-12).at(0, .13, -.09).c("white")
    if k == 30:
        return extrude(rrect(.09, .15, .012), .025, .004).at(0, .075, 0).c("lavender") + box(.066, .055, .003).at(0, .078, .0125).c("charcoal") + box(.052, .044, .004).at(0, .083, .013).c("mint") + (box(.024, .008, .005).at(0, -.004, 0) + box(.008, .024, .005).at(0, -.012, 0)).at(-.022, .047, .014).c("black") + cyl(.007, .005, 8).rx(90).at(.03, .055, .012).c("maroon") + cyl(.007, .005, 8).rx(90).at(.014, .043, .012).c("maroon") + (box(.013, .004, .004).rz(25).cen(2, .018)).at(-.003, .018, .013).c("gray")
    return box(.4, .06, .18, .01).c("black") + box(.09, .2, .12, .02).at(.14, .05, 0).c("black") + box(.36, .07, .1, .02).at(-.01, .22, 0).c("black") + box(.07, .12, .1, .02).at(-.15, .14, 0).c("black") + cyl(.004, .09, 4).at(-.15, .06, 0).c("silver") + torus(.05, .012, 12, 5).rz(90).at(.21, .24, 0).c("gold") + cyl(.02, .04, 8).at(.08, .29, 0).c("red") + box(.12, .003, .1).at(-.13, .062, .0).c("gold")


@model("light lamp indoor", v={"floor": dict(k=0), "table": dict(k=1), "desk": dict(k=2), "ceiling": dict(k=3), "chandelier": dict(k=4), "bulb": dict(k=5), "lava": dict(k=6), "paper": dict(k=7), "neon_open": dict(k=8), "string_lights": dict(k=9), "wall": dict(k=10), "fluorescent": dict(k=11)}, pivot="base")
def lamp(k):
    if k == 0:
        return cyl(.16, .025, 14).c("black") + cyl(.012, 1.45, 6).c("black") + pipe(.2, .19, .28, 14).map(lambda x, y, z: (x * (1 - y * 1.1), y, z * (1 - y * 1.1))).at(0, 1.35, 0).c("cream") + ico(.06, 1).at(0, 1.48, 0).c("glow_yellow")
    if k == 1:
        return lathe([(.08, 0), (.08, .02), (.04, .05), (.09, .15), (.06, .25), (.015, .29), (.012, .36)], 10).c("teal") + pipe(.17, .16, .2, 14).map(lambda x, y, z: (x * (1 - y * 1.6), y, z * (1 - y * 1.6))).at(0, .32, 0).c("cream") + ico(.045, 1).at(0, .42, 0).c("glow_yellow")
    if k == 2:
        return cyl(.09, .02, 12).c("red") + rod((0, .02, 0), (0, .22, -.12), .01, 5).c("silver") + rod((0, .22, -.12), (0, .42, .05), .01, 5).c("silver") + ico(.016, 0).at(0, .22, -.12).c("red") + (cone(.075, .12, 12).c("red") + cyl(.06, .004, 12).at(0, -.003, 0).c("glow_yellow")).rx(-25).at(0, .34, .1)
    if k == 3:
        return cyl(.05, .03, 10).at(0, .67, 0).c("black") + cyl(.006, .4, 4).at(0, .28, 0).c("black") + lathe([(.2, 0), (.17, .1), (.06, .22), (.03, .28), (0, .28)], 14).c("yellow") + cyl(.17, .01, 14).at(0, .01, 0).c("glow_yellow")
    if k == 4:
        return cyl(.05, .03, 10).at(0, 1.05, 0).c("gold") + cyl(.012, .5, 5).at(0, .55, 0).c("gold") + lathe([(0, 0), (.05, .06), (.03, .15), (.08, .25), (.04, .4), (.02, .55)], 10).c("gold") + (tube([(0, .25, .05), (0, .12, .25), (0, .2, .42), (0, .3, .42)], .012, 5).c("gold") + cyl(.04, .015, 8).at(0, .3, .42).c("gold") + cyl(.014, .1, 6).at(0, .31, .42).c("cream") + cone(.014, .045, 5).at(0, .41, .42).c("glow_yellow") + cone(.015, .05, 5).rx(180).at(0, .12, .26).c("ice")).rad(8)
    if k == 5:
        return cyl(.014, .03, 8).c("silver") + lathe([(.014, .03), (.032, .07), (.03, .1), (.018, .118), (0, .122)], 10).c("glow_yellow")
    if k == 6:
        return lathe([(.07, 0), (.04, .08), (.055, .12)], 12).c("silver") + lathe([(.055, .12), (.065, .18), (.035, .38), (.03, .4)], 12).c("glass_purple") + ico(.03, 1).at(0, .2, 0).c("glow_orange") + ico(.02, 1).at(.01, .28, 0).c("glow_orange") + ico(.013, 0).at(-.005, .34, 0).c("glow_orange") + cyl(.035, .06, 12, .015).at(0, .4, 0).c("silver")
    if k == 7:
        return ball(.25, 14, 10).at(0, .25, 0).c("white").cif("cream", lambda x, y, z: int(y * 18) % 2 == 0) + cyl(.004, .3, 4).at(0, .5, 0).c("black")
    if k == 8:
        return box(1.0, .4, .04, .01).c("black") + text("OPEN", .2, .03).at(0, .1, .03).c("glow_red") + (box(.86, .015, .02).at(0, .04, .03) + box(.86, .015, .02).at(0, .345, .03) + box(.015, .32, .02).at(.44, .04, .03).mx()).c("glow_blue")
    if k == 9:
        P = lambda t: (-1 + 2 * t, .35 - .3 * math.sin(t * math.pi), 0)
        return tube([P(i / 12) for i in range(13)], .006, 4).c("black") + sum(cyl(.01, .02, 5).at(P(i / 10)[0], P(i / 10)[1] - .02, 0).c("black") + ico(.025, 1).sc(1, 1.4, 1).at(P(i / 10)[0], P(i / 10)[1] - .05, 0).c(("glow_yellow", "glow_red", "glow_green", "glow_blue")[i % 4]) for i in range(1, 10))
    if k == 10:
        return box(.1, .2, .03, .01).at(0, .02, 0).c("gold") + tube([(0, .1, .01), (0, .06, .1), (0, .13, .13)], .01, 5).c("gold") + lathe([(.05, .13), (.075, .24), (.07, .24), (.04, .14)], 10).at(0, 0, .13).c("cream") + ico(.03, 1).at(0, .19, .13).c("glow_yellow")
    return box(1.2, .06, .16, .01).at(0, .03, 0).c("white") + cyl(.018, 1.1, 8).at(0, -.55, 0).rz(90).at(0, .018, .035).mz().c("glow_white")


@model("decor indoor prop home", v={n: dict(k=i) for i, n in enumerate(("rug", "rug_round", "painting", "painting_abstract", "photo_frame", "poster", "vase", "plant_pot", "cactus_pot", "monstera", "bonsai", "clock_wall", "clock_grandfather", "globe", "piano", "guitar_acoustic", "guitar_electric", "drum_kit", "fireplace", "aquarium", "curtains", "blinds", "books_stack", "candle_jar", "teddy", "mirror_standing", "trophy_shelf", "whiteboard", "umbrella_stand", "pillow", "laundry_line", "broom_bucket", "vacuum", "iron_board", "ladder", "fire_extinguisher", "tool_wall", "ceiling_fan", "door_mat", "pet_bed"))}, limit=4000)
def decor(k):
    ext = lambda p, d, b=0: extrude(p, d, b)
    if k == 0:
        return box(2.0, .015, 1.3).c("red_dark") + box(1.8, .017, 1.1).c("cream") + box(1.66, .019, .96).c("red_dark") + ext(ngon(4, .4, 0), .021).rx(90).at(0, .0105, 0).c("gold") + ext(ngon(4, .25, 0), .023).rx(90).at(0, .0115, 0).c("navy") + box(.03, .01, .05).cen(24, .083).at(0, 0, .675).mz().rad(1).c("cream")
    if k == 1:
        return cyl(.9, .015, 24).c("teal") + cyl(.72, .017, 24).c("white") + cyl(.55, .019, 24).c("salmon") + cyl(.35, .021, 24).c("white") + cyl(.18, .023, 24).c("teal")
    if k in (2, 3, 4, 5):
        w, h = {2: (.9, .65), 3: (.6, .8), 4: (.2, .26), 5: (.5, .75)}[k]
        fr = "gold" if k == 2 else ("black" if k != 4 else "wood")
        b = box(w, h, .03, .005).c(fr if k != 5 else "navy") + box(w - .08 if k != 4 else w - .03, h - .08 if k != 4 else h - .03, .034).at(0, .04 if k != 4 else .015, 0).c({2: "sky", 3: "white", 4: "cream", 5: "navy"}[k])
        z = .018
        if k == 2:
            return b + ext([(-.41, .04), (.41, .04), (.41, .22), (.15, .3), (-.1, .2), (-.41, .26)], .002).at(0, 0, z).c("grass") + ext([(-.3, .24), (-.05, .5), (.15, .27)], .0015).at(0, 0, z).c("slate") + ext([(-.1, .45), (-.05, .5), (.0, .44)], .003).at(0, 0, z).c("white") + cyl(.05, .002, 12).rx(90).at(.25, .5, z).c("yellow")
        if k == 3:
            return b + cyl(.16, .002, 16).rx(90).at(-.06, .5, z).c("red") + box(.3, .12, .003).at(.06, .3, z).c("blue") + ext(ngon(3, .13, 0), .004).at(.1, .55, z).c("yellow") + box(.03, .5, .005).at(-.15, .14, z).c("black")
        if k == 4:
            return b.rx(-10) + (ico(.03, 1).sc(1, 1.1, .1).at(-.03, .15, .02).c("skin2") + ico(.03, 1).sc(1, 1.1, .1).at(.04, .14, .02).c("skin1") + box(.07, .06, .004).at(-.03, .05, .018).c("blue") + box(.06, .05, .004).at(.04, .05, .018).c("red")).rx(-10) + beam((0, .15, -.03), (0, 0, -.1), .04, .008).c("wood")
        return b + ext(star(5, .16, .07), .003).at(0, .45, z).c("yellow") + text("HERO", .1, .003).at(0, .12, z).c("white")
    if k == 6:
        return lathe([(.05, 0), (.09, .1), (.08, .2), (.035, .27), (.05, .31), (.04, .31), (.025, .27), (0, .26)], 12).c("blue_dark") + pipe(.094, .085, .02, 12).at(0, .12, 0).c("gold") + sum((cyl(.004, .25, 4).c("leaf") + ico(.035, 1).at(0, .26, 0).c(q)).rz(a).rx(b2).at(0, .27, 0) for a, b2, q in ((0, 10, "red"), (22, -5, "hotpink"), (-20, 0, "yellow"), (10, -22, "white")))
    if k in (7, 8, 9, 10):
        pot = lathe([(.1, 0), (.14, .2), (.155, .2), (.155, .24), (.13, .24), (.125, .2), (0, .2)], 12).c({7: "white", 8: "clay", 9: "charcoal", 10: "slate"}[k]) + cyl(.128, .01, 12).at(0, .205, 0).c("wood_dark")
        if k == 7:
            return pot + sum(ext([(0, 0), (.05, .15), (.04, .4), (0, .55), (-.04, .4), (-.05, .15)], .012).rx(12 + i % 3 * 10).ry(i * 51).at(0, .2, 0).c("leaf" if i % 2 else "leaf_dark") for i in range(9))
        if k == 8:
            return pot + ico(.09, 1).sc(1, 1.6, 1).at(0, .34, 0).c("green") + tube([(.08, .34, 0), (.15, .36, 0), (.16, .46, 0)], [.03, .032, .028], 6).c("green") + ico(.03, 0).at(0, .5, 0).c("hotpink")
        if k == 9:
            lf = ext([(0, 0), (.1, .02), (.16, .12), (.08, .13), (.15, .2), (.07, .2), (.1, .28), (0, .36), (-.1, .28), (-.07, .2), (-.15, .2), (-.08, .13), (-.16, .12), (-.1, .02)], .01)
            return pot + sum((tube([(0, 0, 0), (0, .3 + i % 3 * .12, .05), (0, .45 + i % 3 * .15, .15)], .008, 4).c("leaf_dark") + lf.rx(70).at(0, .45 + i % 3 * .15, .15).c("leaf" if i % 2 else "green")).ry(i * 60).at(0, .2, 0) for i in range(6))
        return box(.4, .08, .28, .02).c("slate") + box(.36, .01, .24).at(0, .078, 0).c("moss") + tube([(0, .08, 0), (.05, .16, 0), (-.03, .25, .01), (.06, .34, 0)], [.035, .028, .022, .015], 6).c("bark") + sum(ico(r, 1).sc(1, .55, 1).jit(.008, i).at(x, y, z) for i, (x, y, z, r) in enumerate(((.07, .37, 0, .1), (-.09, .29, .02, .08), (.13, .27, -.03, .07)))).c("leaf_dark")
    if k == 11:
        return cyl(.16, .03, 20).rx(90).at(0, .16, -.015).c("black") + cyl(.145, .032, 20).rx(90).at(0, .16, -.015).c("white") + (box(.008, .02, .004).at(0, .12, .018)).rad(1).c("black") + sum(box(.008, .02, .004).at(0, .115, 0).rz(a) for a in range(0, 360, 30)).at(0, .16, .018).c("black") + rod((0, .16, .02), (.05, .2, .02), .005, 3).c("black") + rod((0, .16, .022), (-.02, .265, .022), .004, 3).c("black") + rod((0, .16, .024), (.03, .06, .024), .002, 3).c("red")
    if k == 12:
        o = Obj(box(.5, .3, .32, .01).c("wood_dark") + box(.36, 1.1, .26, .01).at(0, .3, 0).c("wood") + box(.26, .95, .01).at(0, .38, .13).c("black") + box(.5, .5, .32, .01).at(0, 1.4, 0).c("wood_dark") + ext([(-.27, 0), (.27, 0), (.18, .12), (0, .2), (-.18, .12)], .34, .01).at(0, 1.9, 0).c("wood_dark") + cyl(.19, .02, 18).rx(90).at(0, 1.65, .15).c("cream") + pipe(.2, .185, .025, 18).rx(90).at(0, 1.65, .15).c("gold") + sum(box(.012, .03, .004).at(0, .14, 0).rz(a) for a in range(0, 360, 30)).at(0, 1.65, .172).c("black") + rod((0, 1.65, .175), (.07, 1.7, .175), .006, 3).c("black") + rod((0, 1.65, .177), (-.03, 1.78, .177), .005, 3).c("black"))
        return o.node("pendulum", cyl(.006, .6, 5).at(0, .7, .14).c("gold") + cyl(.06, .012, 12).rx(90).at(0, .68, .135).c("gold"), (0, 1.3, .14)).anim("tick", {"pendulum": [(0, (0, 0, 7)), (1, (0, 0, -7)), (2, (0, 0, 7))]})
    if k == 13:
        gl = ico(.14, 2).c("water").cif("grass", lambda x, y, z: math.sin(x * 22 + 1) + math.sin(y * 18 + 2) + math.cos(z * 20) > .8)
        return Obj(cyl(.09, .02, 12).c("wood") + cyl(.012, .07, 6).c("gold") + torus(.16, .007, 16, 4, 200).rx(90).rz(-90).at(0, .23, 0).c("gold")).node("globe", gl.at(0, .23, 0), (0, .23, 0)).anim("spin", {"globe": [(i, (0, 90 * i, 0)) for i in range(5)]})
    if k == 14:
        return box(1.5, 1.2, .35, .01).at(0, 0, -.1).c("black") + box(1.5, .1, .32, .01).at(0, .64, .2).c("black") + box(1.36, .02, .14).at(0, .735, .28).c("white") + sum(box(.018, .025, .09).at(-.66 + i * .0357, .75, .25) for i in range(38) if i % 7 not in (2, 6)).c("black") + box(.08, .64, .28).at(.7, 0, .2).mx().c("black") + box(.6, .3, .02).rx(-12).at(0, .85, .1).c("black") + box(.22, .28, .004).rx(-12).at(.12, .87, .115).mx().c("white") + (cyl(.015, .02, 6).at(0, .06, .12)).cen(3, .08).c("gold") + box(.7, .06, .32, .02).at(0, .46, .75).c("maroon") + legs4(.6, .24, .46, .025, "black").at(0, 0, .75)
    if k in (15, 16):
        ac = k == 15
        bd = ext([(-.1, 0), (.1, 0), (.17, .08), (.17, .16), (.11, .24), (.14, .34), (.1, .42), (-.1, .42), (-.14, .34), (-.11, .24), (-.17, .16), (-.17, .08)], .09, .01) if ac else ext([(-.05, 0), (.08, .0), (.16, .08), (.12, .2), (.15, .36), (.1, .4), (.05, .3), (-.05, .3), (-.13, .44), (-.17, .4), (-.12, .2), (-.16, .08)], .04, .008)
        y0 = .4 if ac else .3
        return bd.c("orange" if ac else "red") + (cyl(.05, .004, 14).rx(90).at(0, .27, .044).c("black") + box(.1, .015, .01).at(0, .12, .047).c("wood_dark") if ac else ext([(-.04, .06), (.1, .1), (.08, .24), (.0, .28), (-.04, .2)], .002).at(0, 0, .021).c("white") + (box(.075, .018, .01).at(0, .13, .022) + box(.075, .018, .01).at(0, .2, .022)).c("black") + cyl(.008, .012, 7).rx(90).at(.09, .09, .02).c("gold")) + box(.045, .5, .025, .004).at(0, y0, .025 if ac else .01).c("wood_dark") + box(.046, .004, .002).rep(10, 0, .045, 0).at(0, y0 + .03, .038 if ac else .023).c("silver") + ext([(-.025, 0), (.025, 0), (.04, .13), (-.04, .13)] if ac else [(-.022, 0), (.022, 0), (.05, .1), (.03, .16), (-.03, .11)], .02).at(0, y0 + .5, .02 if ac else .005).c("wood") + (cyl(.008, .025, 6).rz(-90).at(.03, 0, 0).rep(3, 0, .035, 0).at(0, y0 + .525, .02)).mx().c("gold") + box(.002, y0 + .39, .002).cen(6, .006).at(0, .12, .05 if ac else .033).c("silver")
    if k == 17:
        dr = lambda r, h, c="red": cyl(r, h, 14).c(c) + cyl(r * .98, .006, 14).at(0, h, 0).c("white") + pipe(r * 1.03, r * .95, .015, 14).at(0, h - .012, 0).c("silver") + pipe(r * 1.03, r * .95, .015, 14).c("silver")
        cy = lambda h, r: cyl(.008, h, 5).c("silver") + lathe([(0, .02), (r * .3, .015), (r, 0), (r, -.004), (0, .012)][::-1], 14).at(0, h, 0).c("gold") + (rod((0, .15, 0), (.14, 0, 0), .008, 4)).rad(3).c("silver")
        return dr(.28, .4).rx(90).at(0, .28, -.2) + text("ROCK", .1, .004).at(0, .24, .205).c("black") + dr(.15, .16).rx(15).at(-.16, .6, .0) + dr(.15, .16).rx(15).at(.17, .6, .0) + dr(.2, .22).at(.45, .28, -.25) + dr(.17, .1, "silver").at(-.45, .45, -.25) + cy(.95, .2).at(-.5, 0, .15) + cy(1.05, .24).at(.5, 0, .15) + cyl(.15, .06, 12).at(0, .42, -.7).c("black") + cyl(.02, .42, 6).at(0, 0, -.7).c("silver") + (rod((-.45, .45, -.25), (-.5, 0, -.2), .012, 4) + rod((-.45, .45, -.25), (-.38, 0, -.3), .012, 4) + rod((.38, .3, -.35), (.35, 0, -.4), .01, 4)).c("silver")
    if k == 18:
        return ext([(-.8, 0), (-.8, 1.1), (.8, 1.1), (.8, 0), (.45, 0), (.45, .75), (-.45, .75), (-.45, 0)][::-1], .5).c("brick") + box(.92, .78, .05).at(0, 0, -.22).c("black") + box(1.8, .08, .62, .01).at(0, 1.1, .02).c("wood_dark") + box(1.1, 1.1, .4).at(0, 1.18, -.05).c("brick") + box(1.7, .06, .75).at(0, -.0, .1).c("stone") + (cyl(.06, .6, 8).at(0, -.3, 0).rz(90).ry(12).at(0, .13, .0) + cyl(.06, .6, 8).at(0, -.3, 0).rz(90).ry(-14).at(0, .13, .08) + cyl(.055, .5, 8).at(0, -.25, 0).rz(90).at(.03, .23, .04)).c("bark") + (cone(.12, .4, 6).at(0, .22, .02).c("glow_orange") + cone(.08, .3, 5).at(.13, .2, .05).c("glow_red") + cone(.08, .28, 5).at(-.14, .2, .02).c("glow_yellow"))
    if k == 19:
        return box(1.0, .6, .4).at(0, .6, 0).c("glass_blue") + box(1.02, .04, .42).at(0, .58, 0).c("black") + box(1.02, .05, .42).at(0, 1.2, 0).c("black") + box(.98, .06, .38).at(0, .61, 0).c("sand") + box(1.0, .55, .4, .01).at(0, .02, 0).c("wood_dark") + panel(.46, .47, "wood", .02, "gold", -.17).at(.24, .05, .2) + panel(.46, .47, "wood", .02, "gold", .17).at(-.24, .05, .2) + sum((ico(.05, 1).sc(.5, .8, 1).c(q) + cone(.03, .05, 3).rx(-90).at(0, 0, -.045).c(q)).ry(a).at(x, y, z) for x, y, z, a, q in ((-.2, .95, 0, 90, "orange"), (.15, .85, .05, -90, "yellow"), (.3, 1.05, -.05, -80, "hotpink"))) + sum(tube([(x, .65, z), (x + .03, .8, z), (x - .02, .95, z)], [.02, .018, .004], 4) for x, z in ((-.38, .05), (-.33, -.08), (.4, .08), (.05, -.1))).c("green") + rock(.08, 3, sub=0).at(.1, .7, .08).c("stone")
    if k == 20:
        f = lambda: loft([[(x, y, .03 * math.sin(i * math.pi / 1.0 + math.pi / 2)) for i, x in enumerate(np.linspace(.75, .22 if y > .9 else .42, 9))] + [(x, y, .03 * math.sin(i * math.pi + math.pi / 2) - .015) for i, x in list(enumerate(np.linspace(.75, .22 if y > .9 else .42, 9)))[::-1]] for y in (0, 1.0, 2.0)])
        m = f()
        m = m if m.volume() > 0 else Mesh(m.v, m.f[:, ::-1], m.col, m.sm)
        return m.mx().c("red") + rod((-.9, 2.03, 0), (.9, 2.03, 0), .018, 6).c("gold") + ico(.04, 1).at(.92, 2.03, 0).mx().c("gold") + torus(.028, .005, 8, 4).rz(90).cen(4, .15).at(.5, 2.03, 0).mx().c("gold")
    if k == 21:
        return box(1.0, .05, .06, .005).at(0, 1.15, 0).c("white") + box(.98, .004, .05).rx(25).rep(22, 0, .05, 0).at(0, .05, 0).c("white") + box(.98, .02, .05).at(0, .01, 0).c("white") + (cyl(.002, 1.15, 3).at(.4, .02, .02)).mx().c("lightgray") + cyl(.003, .6, 3).at(-.45, .55, .04).c("lightgray") + ico(.012, 0).at(-.45, .55, .04).c("white")
    if k == 22:
        return sum(box(.17 - i % 2 * .02, h, .24 - i % 3 * .015, .003).ry(a).at(0, y, 0).c(q) + box(.16 - i % 2 * .02, h * .7, .242 - i % 3 * .015).ry(a).at(.008, y + h * .15, 0).c("cream") for i, (y, h, a, q) in enumerate(((0, .04, 0, "red"), (.04, .03, 8, "blue"), (.07, .045, -6, "green"), (.115, .025, 15, "amber"), (.14, .035, -3, "purple"))))
    if k == 23:
        return pipe(.045, .04, .09, 12).c("glass") + cyl(.041, .06, 12).at(0, .004, 0).c("cream") + cyl(.002, .015, 4).at(0, .064, 0).c("black") + cone(.008, .025, 5).at(0, .075, 0).c("glow_yellow") + box(.05, .03, .002).at(0, .025, .0445).c("white")
    if k == 24:
        return ico(.13, 1).sc(1, 1.1, .9).at(0, .14, 0).c("wood") + ico(.08, 1).sc(1, 1.1, .5).at(0, .14, .08).c("wood_light") + ico(.11, 1).at(0, .33, 0).c("wood") + ico(.04, 1).at(.085, .42, 0).mx().c("wood") + ico(.045, 1).sc(1, .8, .8).at(0, .305, .09).c("wood_light") + ico(.014, 0).at(0, .32, .13).c("black") + ico(.012, 0).at(.04, .355, .095).mx().c("black") + (ico(.055, 1).sc(1, 1, 1.4).at(.09, .05, .1) + ico(.05, 1).sc(.8, 1.4, .9).rz(35).at(.14, .19, .02)).mx().c("wood") + (cone(.03, .05, 4).rz(90).at(.05, .235, .1)).mx().c("red") + ico(.014, 0).at(0, .235, .105).c("red")
    if k == 25:
        return ext(rrect(.6, 1.6, .1), .04, .01).rx(-6).at(0, .88, 0).c("wood_dark") + ext(rrect(.52, 1.52, .08), .045).rx(-6).at(0, .88, .001).c("ice") + beam((0, 1.2, -.08), (0, 0, -.4), .04).c("wood_dark") + (beam((-.12, .75, .037), (.1, 1.15, .001), .05, .004)).c("white")
    if k == 26:
        return box(.9, .04, .25, .005).c("wood") + (box(.12, .03, .12).c("black") + cyl(.012, .05, 6).at(0, .03, 0).c("gold") + lathe([(.02, .07), (.055, .12), (.06, .19), (.05, .19), (0, .1)], 10).c("gold")).at(-.28, .04, 0) + (box(.1, .03, .1).c("black") + extrude(star(5, .06, .027), .015).at(0, .1, 0).c("silver") + cyl(.01, .04, 5).at(0, .02, 0).c("silver")).at(0, .04, 0) + (cyl(.06, .012, 14).rx(90).at(0, .1, 0).c("bronze") + (box(.03, .06, .004).rz(12).at(.02, .14, -.004)).mx().c("red")).at(.28, .0, .02)
    if k == 27:
        return box(1.6, 1.0, .03, .005).at(0, .8, 0).c("silver") + box(1.52, .92, .034).at(0, .84, 0).c("white") + box(1.0, .02, .06).at(0, .8, .04).c("silver") + (tube([(-.6, 1.1, .02), (-.35, 1.35, .02), (-.1, 1.2, .02), (.15, 1.55, .02)], .008, 4)).c("red") + text("PLAN", .12, .003).at(.45, 1.55, .019).c("blue") + (box(.25, .012, .003).rep(4, 0, .09, 0)).at(.45, 1.1, .019).c("black") + (box(.04, 1.8, .03).at(.78, .05, 0) + box(.04, .04, .5).at(.78, .0, 0)).mx().c("silver") + box(.1, .03, .04).at(-.3, .82, .045).c("blue")
    if k == 28:
        um = lambda c: cyl(.006, .5, 5).c("black") + cone(.035, .4, 6).rx(180).at(0, .44, 0).c(c) + tube([(0, .5, 0), (0, .58, 0), (.03, .61, 0), (.06, .58, 0)], .01, 5).c("wood")
        return pipe(.12, .11, .45, 12).c("bronze") + cyl(.11, .02, 12).c("bronze") + um("red").rz(8).at(-.03, .12, .02) + um("blue").rz(-9).at(.04, .12, -.02)
    if k == 29:
        return box(.45, .45, .14, .06).c("violet") + box(.2, .2, .145, .06).at(0, .125, 0).c("yellow")
    if k == 30:
        return (box(.07, 1.8, .07).at(1.5, 0, 0) + box(.07, .06, .6).at(1.5, 1.72, 0)).mx().c("wood") + (rod((-1.5, 1.76, .25), (1.5, 1.76, .25), .005, 4)).mz().c("white") + (ext([(-.2, 0), (.2, 0), (.2, .38), (.34, .3), (.4, .42), (.2, .56), (-.2, .56), (-.4, .42), (-.34, .3), (-.2, .38)], .015).at(-.9, 1.2, .25).c("red") + ext([(-.18, 0), (-.03, 0), (0, .45), (.03, 0), (.18, 0), (.2, .65), (-.2, .65)], .015).at(-.1, 1.1, .25).c("blue") + box(.8, .6, .012).at(.85, 1.16, .25).c("white") + box(.6, .4, .012).at(.4, 1.36, -.25).c("yellow") + (ext([(-.04, 0), (.1, 0), (.1, .06), (.04, .09), (.04, .25), (-.04, .25)], .012).rep(2, .2)).at(-.8, 1.5, -.25).c("green"))
    if k == 31:
        return lathe([(.12, 0), (.16, .26), (.165, .26), (.165, .28), (.15, .28), (.11, .02), (0, .02)], 12).c("blue") + cyl(.145, .01, 12).at(0, .2, 0).c("water") + tube([(-.16, .27, 0), (-.13, .4, 0), (.13, .4, 0), (.16, .27, 0)], .006, 4).c("silver") + (cyl(.012, 1.2, 6).c("wood_light") + loft([[(-.03, 0, -.02), (.03, 0, -.02), (.03, 0, .02), (-.03, 0, .02)][::-1], [(-.14, -.25, -.03), (.14, -.25, -.03), (.14, -.25, .03), (-.14, -.25, .03)][::-1]]).c("straw")).rz(-10).at(.32, .25, 0)
    if k == 32:
        return box(.28, .09, .22, .02).c("red") + box(.2, .5, .16, .06).rx(-20).at(0, .08, -.05).c("red") + box(.14, .3, .08, .03).rx(-20).at(0, .2, .02).c("glass_dark") + rod((0, .5, -.2), (0, 1.05, -.4), .015, 6).c("silver") + box(.05, .14, .05, .015).rx(-20).at(0, 1.0, -.39).c("black") + cyl(.04, .03, 9).rz(-90).at(.13, .04, -.08).mx().c("black") + box(.24, .02, .01).at(0, .05, .11).c("glow_white")
    if k == 33:
        return ext([(-.6, -.17), (.35, -.17), (.6, -.05), (.65, 0), (.6, .05), (.35, .17), (-.6, .17)], .03, .008).rx(90).at(0, .85, 0).c("sky") + (rod((-.4, .83, .1), (.4, 0, .15), .013, 5) + rod((.4, .83, .1), (-.4, 0, .15), .013, 5)).mz().c("silver") + (ext([(-.11, -.055), (.02, -.055), (.12, 0), (.02, .055), (-.11, .055)], .02, .004).rx(90).c("silver") + box(.16, .045, .08, .02).at(-.02, .01, 0).c("orange") + tube([(-.09, .04, 0), (-.07, .11, 0), (.04, .11, 0), (.06, .05, 0)], .012, 5).c("orange")).at(-.35, .875, 0)
    if k == 34:
        return ((beam((.24, 0, .45), (.15, 1.8, .02), .06, .03).mx() + sum(box(.44 - i * .025, .025, .08).at(0, .28 + i * .3, .38 - i * .072) for i in range(5))) + beam((.24, 0, -.45), (.15, 1.8, -.02), .05, .025).mx() + box(.4, .025, .03).at(0, .5, -.33)).c("silver") + box(.36, .04, .16, .01).at(0, 1.8, 0).c("red")
    if k == 35:
        return cyl(.07, .4, 12).at(0, .02, 0).c("red") + dome(.07, 12, 3, .05).at(0, .42, 0).c("red") + cyl(.02, .04, 7).at(0, .46, 0).c("black") + beam((0, .5, -.02), (0, .54, .1), .025, .012).c("black") + tube([(0, .48, .02), (.08, .46, .02), (.1, .3, .02), (.09, .14, .02)], [.01, .01, .01, .018], 5).c("black") + box(.08, .1, .005).at(0, .2, .069).c("white") + cyl(.012, .01, 8).rx(90).at(-.03, .49, 0).c("silver")
    if k == 36:
        return box(1.0, .7, .03).c("wood_light") + ((box(.03, .28, .025).c("wood") + box(.13, .05, .04).at(0, .26, 0).c("iron")).at(-.38, .2, .035) + (box(.025, .32, .015) + torus(.028, .01, 8, 4, 270).rx(90).rz(0).at(0, .34, 0)).at(-.2, .18, .03).c("steel") + (cyl(.014, .12, 7).c("red") + cyl(.005, .16, 5).at(0, -.16, 0).c("steel")).at(-.05, .4, .03) + (extrude([(0, 0), (.32, 0), (.32, .05), (0, .1)], .006).c("steel") + box(.08, .1, .02).at(-.03, 0, 0).c("orange")).rz(0).at(.1, .42, .03) + (rod((-.03, 0, 0), (.02, .16, 0), .01, 4) + rod((.03, 0, 0), (-.02, .16, 0), .01, 4)).at(.15, .12, .03).c("blue") + cyl(.05, .02, 12).rx(90).at(.34, .2, .02).c("yellow"))
    if k == 37:
        return Obj(cyl(.07, .04, 10).at(0, .36, 0).c("bronze") + cyl(.015, .25, 6).at(0, .13, 0).c("bronze") + cyl(.1, .1, 12, .08).at(0, .05, 0).c("bronze")).node("blades", (box(.13, .012, .6, .004).at(0, .1, .42)).rad(5).c("wood") + cyl(.11, .03, 12).at(0, .09, 0).c("bronze") + dome(.08, 12, 3).rx(180).at(0, .05, 0).c("glow_yellow"), (0, .1, 0)).anim("spin", {"blades": [(i * .2, (0, 90 * i, 0)) for i in range(5)]})
    if k == 38:
        return box(.7, .02, .42).c("wood_light") + text("WELCOME", .09, .006).rx(-90).at(0, .021, .045).c("wood_dark") + box(.66, .021, .01).at(0, 0, .18).mz().c("wood_dark")
    return torus(.3, .09, 14, 6).at(0, .07, 0).c("blue") + cyl(.28, .06, 14).c("cream") + (extrude([(-.05, -.015), (.05, -.015), (.05, .015), (-.05, .015)], .02).rx(90) + ico(.02, 0).at(.05, 0, .012).mx().mz()).ry(25).at(.05, .08, .02).c("white")


@model("room modular wall floor indoor house", v={n: dict(k=i) for i, n in enumerate(("wall", "wall_window", "wall_door", "wall_brick", "wall_wallpaper", "wall_tile", "floor_wood", "floor_tile", "floor_carpet", "door", "door_glass", "window", "stairs", "corner", "baseboard", "ceiling"))}, limit=3000)
def room(k):
    T = .12
    base = lambda x0=-1, x1=1: box(x1 - x0, .1, T + .03).at((x0 + x1) / 2, 0, 0).c("white")
    if k == 0:
        return box(2, 2.6, T).c("plaster") + base()
    if k == 1:
        return box(2, .9, T).c("plaster") + box(2, .5, T).at(0, 2.1, 0).c("plaster") + box(.4, 1.2, T).at(.8, .9, 0).mx().c("plaster") + base() + window_(.0, .9)
    if k == 2:
        return box(.5, 2.6, T).at(.75, 0, 0).mx().c("plaster") + box(1.0, .5, T).at(0, 2.1, 0).c("plaster") + box(.51, .1, T + .03).at(.745, 0, 0).mx().c("white") + (box(.06, 2.1, T + .05).at(.5, 0, 0).mx() + box(1.06, .06, T + .05).at(0, 2.07, 0)).c("white")
    if k == 3:
        m = box(2, 2.6, T - .02).c("cream")
        return m + sum(box(.235, .115, T).at(-1 + .125 + i * .25 - (r % 2) * .125 + (.0625 if (r % 2 and i == 0) else 0), .008 + r * .13, 0).sc(1) if not (r % 2 and i in (0, 8)) else box(.11, .115, T).at(-.9375 if i == 0 else .9375, .008 + r * .13, 0) for r in range(20) for i in range(8 + r % 2)).c("brick")
    if k == 4:
        return box(2, 2.6, T).c("teal") + box(.1, 2.6, T + .004).cen(10, .2).c("mint") + box(2, .06, T + .03).at(0, .9, 0).c("white") + box(2, .9, T + .01).c("wood") + box(.34, .6, T + .02).cen(5, .4).at(0, .2, 0).c("wood_light") + base() + box(2, .08, T + .04).at(0, 2.52, 0).c("white")
    if k == 5:
        return box(2, 2.6, T).c("lightgray") + box(.19, .19, T + .01).cen(10, .2).rep(7, 0, .2, 0).at(0, .005, 0).c("white") + box(2, .05, T + .02).at(0, 1.4, 0).c("cyan") + box(2, 1.15, T + .005).at(0, 1.45, 0).c("ice")
    if k == 6:
        return box(2, .08, 2).c("wood_dark") + sum(box(.195, .02, 2 * f - .006).at(-.9 + i * .2, .075, z).c("wood" if (i + int(z > 0)) % 3 else "wood_light") for i in range(10) for f, z in (((.62, -.38), (.38, .62)) if i % 2 else ((.35, -.65), (.65, .35))))
    if k == 7:
        return box(2, .08, 2).c("gray") + sum(box(.49, .02, .49).at(-.75 + i * .5, .075, -.75 + j * .5).c("white" if (i + j) % 2 else "charcoal") for i in range(4) for j in range(4))
    if k == 8:
        return box(2, .1, 2).c("maroon")
    if k in (9, 10):
        d = box(.96, 2.04, .05, .005).at(.48, 0, 0).c("wood" if k == 9 else "white")
        d += (box(.34, .75, .06, .01).at(.26, .15, 0) + box(.34, .75, .06, .01).at(.7, .15, 0) + box(.34, .85, .06, .01).at(.26, 1.05, 0) + box(.34, .85, .06, .01).at(.7, 1.05, 0)).c("wood_light") if k == 9 else sum(box(.24, .4, .056).at(.22 + i * .26, .25 + j * .44, 0) for i in range(3) for j in range(4)).c("glass_blue")
        d += (cyl(.02, .06, 7).rx(90).at(.88, 1.0, .02) + ico(.035, 1).at(.88, 1.0, .09)).mz().c("gold")
        return Obj(None).node("door", d, (0, 0, 0)).anim("open", {"door": [(0, (0, 0, 0)), (.6, (0, -95, 0))]})
    if k == 11:
        return window_(0, 0)
    if k == 12:
        return sum(box(1.0, .2, .28).at(0, i * .2, 1.12 - i * .28).c("wood") + box(1.04, .03, .32).at(0, .18 + i * .2, 1.13 - i * .28).c("wood_light") for i in range(10)).at(0, 0, .28) + (sum(box(.04, .85, .04).at(.48, .2 + i * .4, 1.4 - i * .56) for i in range(5)) + beam((.48, 1.05, 1.45), (.48, 2.68, -.85), .06, .05)).c("white")
    if k == 13:
        return box(T, 2.6, T).c("plaster") + box(T + .03, .1, T + .03).c("white")
    if k == 14:
        return box(2, .12, .03, .005).c("white")
    return box(2, .08, 2).c("white") + (box(2, .05, .06).at(0, -.05, .97).mz() + box(.06, .05, 2).at(.97, -.05, 0).mx()).c("cream")


def window_(x, y):
    f = (box(.07, 1.2, .16).at(.565, 0, 0).mx() + box(1.2, .07, .16) + box(1.2, .07, .16).at(0, 1.13, 0) + box(.04, 1.1, .06).at(0, .05, 0) + box(1.1, .04, .06).at(0, .58, 0) + box(1.3, .04, .26, .005).at(0, -.02, .04)).c("white")
    return (f + box(1.1, 1.1, .02).at(0, .05, 0).c("glass_blue")).at(x, y, 0)
