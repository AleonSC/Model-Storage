"""Music: strings, brass, woodwind, keyboards, percussion, electronic gear and stage equipment."""
from kit import *


def shape(pts, n=2):
    """Smooth mirrored outline from right-hand (half width, y) points, bottom to top."""
    P = [(x, y, 0) for x, y in pts]
    P = [(p[0], p[1]) for p in curve(P, n)]
    return P + [(-x, y) for x, y in P[::-1] if x > 1e-3]


def strings(n, w0, y0, w1, y1, z0, z1, r=.0012, c="silver"):
    return sum(rod((-w0 / 2 + w0 * i / (n - 1), y0, z0), (-w1 / 2 + w1 * i / (n - 1), y1, z1), r, 3) for i in range(n)).c(c)


def neck(y0, y1, w, z, n=12, c="wood_dark", head="wood", pegs=3, sides=2, hw=.07, hh=.16):
    """Fretted neck with a peg head on top."""
    m = extrude([(-w * .6, y0), (w * .6, y0), (w * .5, y1), (-w * .5, y1)], .022).at(0, 0, z).c(c) + sum(box(w * 1.1, .003, .004).at(0, y0 + (y1 - y0) * (1 - .92 ** i) * 1.6, z + .012) for i in range(n) if (1 - .92 ** i) * 1.6 < .97).c("silver")
    m += extrude([(-w * .5, y1), (w * .5, y1), (hw * .5, y1 + hh * .3), (hw * .5, y1 + hh), (-hw * .5, y1 + hh), (-hw * .5, y1 + hh * .3)], .018).at(0, 0, z - .004).c(head)
    pg = sum(rod((hw * .5, y1 + hh * (.35 + .55 * i / max(1, pegs - 1)), z), (hw * .5 + .025, y1 + hh * (.35 + .55 * i / max(1, pegs - 1)), z), .004, 4) + ico(.009, 0).at(hw * .5 + .028, y1 + hh * (.35 + .55 * i / max(1, pegs - 1)), z) for i in range(pegs)).c("silver")
    return m + (pg.mx() if sides == 2 else pg)


@model("music string instrument", v={n: dict(k=n) for n in ("guitar_classic", "guitar_strat_red", "guitar_strat_blue", "guitar_paul_gold", "guitar_v", "guitar_star", "bass_electric", "guitar_double", "ukulele", "banjo", "mandolin", "lute", "sitar", "violin", "cello", "double_bass", "bow", "harp", "lyre", "erhu", "koto", "shamisen", "balalaika", "guitar_case", "violin_case")}, limit=7000)
def strung(k):
    if k in ("guitar_classic", "ukulele"):
        s = 1 if k == "guitar_classic" else .6
        P = shape([(0, 0), (.12, .01), (.19, .1), (.17, .2), (.125, .27), (.14, .36), (.12, .43), (0, .46)])
        c = "orange" if k == "guitar_classic" else "wood_light"
        m = extrude(P, .1).c("wood") + extrude(P, .012).at(0, 0, .05).c(c) + cyl(.045, .004, 16).rx(90).at(0, .29, .056).c("black") + torus(.052, .006, 18, 4).rx(90).at(0, .29, .058).c("wood_dark") + box(.14, .02, .015).at(0, .11, .058).c("wood_dark")
        return (m + neck(.35, .8, .055, .066, 13, hw=.075, pegs=3 if s == 1 else 2) + strings(6 if s == 1 else 4, .05, .12, .04, .8, .076, .08)).sc(s)
    body = {"s": [(0, .02), (.1, .0), (.165, .07), (.155, .17), (.12, .24), (.14, .33), (.15, .42), (.09, .39), (.045, .36)], "p": [(0, 0), (.12, .015), (.175, .1), (.155, .2), (.115, .27), (.13, .35), (.1, .41), (.045, .4)]}
    def elec(P, c, y=.37, n=.62, w=.05, pg="white", st=6, d=.045, head="wood", sides=1, hh=.17):
        return extrude(P, d, .008).c(c) + (extrude([(x * .62, .06 + (y_ - .06) * .82) for x, y_ in P], .004).at(0, .01, d / 2).c(pg) if pg else Mesh()) + sum(box(.08, .022, .012, .003).at(0, y_, d / 2 + .002) for y_ in (.15, .21, .27)).c("black") + box(.085, .03, .014).at(0, .09, d / 2 + .002).c("silver") + cyl(.011, .012, 8).rx(90).at(.1, .1, d / 2).c("silver") + cyl(.011, .012, 8).rx(90).at(.115, .15, d / 2).c("silver") + neck(y - .06, y + n - .14, w, d / 2 + .006, 14, head=head, pegs=6 if sides == 1 else 3, sides=sides, hw=.065, hh=hh) + strings(st, w * .85, .1, w * .7, y + n - .14, d / 2 + .02, d / 2 + .02)
    if k.startswith("guitar_strat"):
        return elec(shape(body["s"]), k.split("_")[-1])
    if k == "guitar_paul_gold":
        return elec(shape(body["p"]), "gold", pg=None, head="black", sides=2, d=.05)
    if k == "guitar_v":
        return elec([(.03, .16), (.2, -.12), (.26, -.05), (.07, .42), (-.07, .42), (-.26, -.05), (-.2, -.12), (-.03, .16)], "red", pg=None, head="red", sides=2).at(0, .12, 0)
    if k == "guitar_star":
        return elec([(.05, .1), (.2, -.1), (.13, .17), (.26, .4), (.05, .36), (-.05, .36), (-.2, .3), (-.13, .15), (-.24, -.02)], "purple", pg=None, head="purple").at(0, .1, 0)
    if k == "bass_electric":
        return elec(shape(body["s"]), "charcoal", n=.8, st=4, pg="brick", w=.055, hh=.19)
    if k == "guitar_double":
        a = neck(.31, .85, .05, .03, 14, pegs=3) + strings(6, .042, .1, .035, .85, .045, .045)
        return extrude(shape([(0, 0), (.18, .015), (.24, .1), (.215, .2), (.19, .27), (.21, .35), (.16, .4), (.1, .37)]), .05, .008).c("maroon") + a.rz(-4).at(.08, 0, 0) + a.rz(4).at(-.08, 0, 0) + (sum(box(.07, .02, .012).at(.09, y, .025) for y in (.17, .26)).c("black") + box(.075, .025, .014).at(.09, .1, .025).c("gold")).mx()
    if k == "banjo":
        return cyl(.15, .06, 22).rx(90).at(0, .16, -.03).c("wood_dark") + cyl(.14, .064, 22).rx(90).at(0, .16, -.03).c("cream") + torus(.15, .009, 22, 5).rx(90).at(0, .16, .03).c("silver") + sum(box(.008, .03, .02).at(0, .152, 0).rz(a) for a in range(0, 360, 24)).at(0, .16, .015).c("silver") + box(.05, .012, .014).at(0, .1, .038).c("wood") + neck(.29, .78, .042, .035, 14, pegs=2, hw=.06, hh=.12) + strings(5, .035, .05, .03, .78, .05, .05)
    if k in ("mandolin", "lute"):
        s = 1 if k == "lute" else .72
        P = shape([(0, 0), (.11, .02), (.165, .13), (.14, .25), (.07, .36), (.03, .42)])
        m = extrude(P, .02).c("orange") + loft([[(x * w, .02 + (y - .02) * (.9 + .1 * w) + (1 - w) * .06, -.01 - d) for x, y in P] for w, d in ((1, 0), (.92, .06), (.6, .12), (.1, .14))]).c("wood")
        m = flip(m) + cyl(.035, .004, 14).rx(90).at(0, .24, .012).c("black") + torus(.04, .005, 14, 4).rx(90).at(0, .24, .013).c("wood_dark") + box(.1, .012, .012).at(0, .09, .014).c("wood_dark")
        hd = box(.05, .18, .016).rx(-75 if k == "lute" else -14).at(0, .72, .015).c("wood") if k == "lute" else Mesh()
        return (m + (neck(.36, .72, .05, .016, 9, pegs=4, hh=.001 if k == "lute" else .13) if k != "lute" else extrude([(-.03, .36), (.03, .36), (.024, .72), (-.024, .72)], .022).at(0, 0, .014).c("wood_dark") + sum(rod((-.05, .725, -.03 - i * .025), (.05, .725, -.03 - i * .025), .004, 4) for i in range(5)).c("wood_dark")) + hd + strings(8, .045, .095, .034, .72, .026, .03)).sc(s)
    if k == "sitar":
        return ico(.16, 2).sc(1, 1, .8).at(0, .16, -.03).c("wood") + cyl(.145, .02, 18).rx(90).at(0, .17, .06).c("wood_light") + box(.08, 1.0, .05, .012).at(0, .26, .05).c("wood_dark") + ico(.09, 2).at(0, 1.02, -.03).c("wood") + sum(tube([(-.045, .42 + i * .055, .08), (0, .42 + i * .055, .1), (.045, .42 + i * .055, .08)], .004, 4) for i in range(13)).c("gold") + sum(rod((.04, 1.02 + i * .05, .05), (.1, 1.02 + i * .05, .05), .007, 5) + ico(.013, 0).at(.105, 1.02 + i * .05, .05) for i in range(4)).c("cream") + strings(7, .05, .1, .05, 1.24, .1, .09) + box(.07, .012, .04).at(0, .12, .085).c("bone") + (extrude(star(8, .04, .02), .004).at(0, .22, .072)).c("gold")
    if k in ("violin", "cello", "double_bass"):
        s = dict(violin=1, cello=2.05, double_bass=3.0)[k]
        P = shape([(0, 0), (.07, .005), (.103, .06), (.095, .11), (.062, .15), (.056, .19), (.078, .235), (.083, .29), (.055, .34), (0, .355)])
        c = "brick" if k == "violin" else "wood" if k == "cello" else "wood_dark"
        m = extrude(P, .032, .005).c(c) + extrude([(x * .93, .012 + y * .93) for x, y in P], .04, .004).c("orange" if k == "violin" else "wood_light" if k == "cello" else "wood")
        m += (tube([(.045, .125, .021), (.05, .15, .021), (.042, .175, .021), (.046, .2, .021)], .003, 4)).mx().c("black") + extrude([(-.022, 0), (.022, 0), (.016, .032), (-.016, .032)], .004).at(0, .16, .024).c("wood_light")
        m += extrude([(-.018, .03), (.018, .03), (.012, .125), (-.012, .125)], .008).at(0, 0, .034).c("black") + extrude([(-.02, .22), (.02, .22), (.013, .5), (-.013, .5)], .01).rx(-2).at(0, 0, .046).c("black") + extrude([(-.012, .34), (.012, .34), (.011, .5), (-.011, .5)], .025).at(0, 0, .015).c(c)
        m += box(.022, .07, .028).at(0, .49, .012).c(c) + torus(.014, .009, 10, 5).rz(90).at(0, .575, .008).c(c) + sum(rod((-.035 if i % 2 else 0, .51 + i * .013, .012), (0 if i % 2 else .035, .51 + i * .013, .012), .003, 4) + ico(.007, 0).at(-.037 if i % 2 else .037, .51 + i * .013, .012) for i in range(4)).c("black") + strings(4, .024, .12, .018, .5, .042, .05, .0009)
        m = m.sc(s)
        return m + (cyl(.035, .012, 10).rx(90).at(-.04, .02, .025).c("black") if k == "violin" else rod((0, 0, 0), (0, -.28 if k == "cello" else -.2, .02), .008, 5).c("silver"))
    if k == "bow":
        return tube([(0, 0, 0), (.012, .35, 0), (0, .74, 0)], .0045, 6).c("wood_dark") + box(.02, .05, .012).at(-.012, .02, 0).c("black") + rod((-.022, .06, 0), (-.022, .73, 0), .0028, 4).c("cream") + box(.026, .018, .01).at(-.01, .725, 0).c("bone") + cyl(.0055, .05, 6).at(0, .06, 0).c("silver")
    if k == "harp":
        c = "gold"
        nk = curve([(-.42, 1.5, 0), (-.2, 1.42, 0), (.05, 1.3, 0), (.25, 1.4, 0), (.38, 1.66, 0)], 2)
        so = [(-.4, 1.46), (.3, .12)]
        m = tube([(.38, .1, 0), (.42, .8, 0), (.38, 1.66, 0)], [.045, .035, .045], 8).c(c) + tube(nk, .035, 7).c(c) + tube([(-.42, 1.48, 0), (-.05, .7, 0), (.3, .12, 0)], [.05, .1, .14], 8).c("wood") + box(.6, .1, .36, .02).at(.15, 0, 0).c(c) + torus(.06, .025, 10, 5).rx(90).at(.38, 1.74, 0).c(c)
        st = Mesh()
        for i in range(18):
            t = (i + 1) / 20
            p = nk[int(t * (len(nk) - 1))]
            u = min(.97, t * 1.0)
            q = (so[0][0] + (so[1][0] - so[0][0]) * u + .06, so[0][1] + (so[1][1] - so[0][1]) * u + .04, 0)
            st += rod((p[0], p[1], 0), q, .002, 3).c("red" if i % 7 == 0 else "cream")
        return m + st
    if k == "lyre":
        return extrude(shape([(0, 0), (.09, .01), (.12, .08), (.08, .14)]), .05, .008).c("gold") + (tube(curve([(.07, .12, 0), (.15, .2, 0), (.1, .32, 0), (.15, .46, 0), (.18, .44, 0)]), [.018 - .0005 * i for i in range(17)], 7)).mx().c("gold") + rod((-.15, .4, 0), (.15, .4, 0), .012, 6).c("gold") + strings(7, .08, .07, .13, .4, .03, .012, .0015, "white") + box(.1, .012, .015).at(0, .065, .028).c("wood_dark")
    if k == "erhu":
        return cyl(.045, .12, 6).rx(90).at(0, .06, -.06).c("wood_dark") + cyl(.042, .004, 6).rx(90).at(0, .06, .06).c("cream") + cyl(.009, .75, 6).at(0, .08, 0).c("wood_dark") + sum(rod((0, y, -.02), (0, y, .09), .008, 5) for y in (.68, .74)).c("wood_dark") + tube([(0, .82, 0), (0, .86, .015), (0, .87, .04)], .012, 5).c("wood_dark") + strings(2, .008, .06, .008, .7, .062, .02) + rod((-.3, .09, .05), (.35, .11, .05), .004, 4).c("wood_light")
    if k == "koto":
        return tube([(-.9, .1, 0), (-.5, .115, 0), (.5, .115, 0), (.9, .1, 0)], .13, 12).map(lambda x, y, z: (x, .1 + (y - .1) * .35, z)).c("wood_light") + (box(.05, .09, .22).at(.75, 0, 0)).mx().c("wood_dark") + sum(rod((-.85, .155, -.09 + i * .015), (.85, .155, -.09 + i * .015), .0014, 3) for i in range(13)).c("cream") + sum(extrude([(-.012, 0), (.012, 0), (0, .03)], .006).at(-.5 + i * .085, .14, -.09 + i * .015) for i in range(13)).c("bone")
    if k == "shamisen":
        return box(.18, .2, .09, .02).c("wood_dark") + box(.165, .185, .094, .01).at(0, .0075, 0).c("cream") + box(.026, .68, .025).at(0, .2, .0).c("wood_dark") + box(.03, .1, .03).rx(-18).at(0, .87, 0).c("wood_dark") + sum(rod((-.06 if i % 2 else 0, .9 + i * .022, -.01), (0 if i % 2 else .06, .9 + i * .022, -.01), .006, 5) for i in range(3)).c("cream") + strings(3, .02, .04, .016, .88, .055, .018) + box(.04, .01, .012).at(0, .06, .05).c("bone") + extrude([(-.05, 0), (.05, 0), (.015, .12), (-.015, .12)], .006).rz(150).at(.2, .15, 0).c("bone")
    if k == "balalaika":
        return extrude([(-.21, 0), (.21, 0), (.02, .34), (-.02, .34)], .07, .008).c("wood") + extrude([(-.19, .01), (.19, .01), (.018, .32), (-.018, .32)], .076).c("wood_light") + cyl(.018, .004, 12).rx(90).at(0, .17, .038).c("black") + neck(.3, .62, .03, .034, 12, pegs=2, hw=.05, hh=.1) + strings(3, .02, .06, .018, .62, .046, .046) + box(.06, .01, .012).at(0, .055, .04).c("wood_dark")
    if k == "guitar_case":
        P = [(x * 1.18, y * 1.08 - .02) for x, y in shape([(0, 0), (.12, .01), (.19, .1), (.17, .2), (.135, .27), (.15, .36), (.1, .45), (.05, .56), (.055, .8), (.06, .95), (0, .97)])]
        return extrude(P, .14, .02).c("black") + extrude([(x * 1.01, y) for x, y in P], .012).c("silver") + torus(.05, .01, 10, 4, arc=360).rx(90).ry(90).at(.22, .35, 0).c("leather") + (box(.02, .05, .03).at(.21, .12, 0) + box(.02, .05, .03).at(.1, .6, 0)).mx().c("gold")
    return box(.82, .12, .28, .04).c("brick") + box(.83, .012, .29, .004).at(0, .06, 0).c("gold") + tube([(-.07, .08, .14), (-.05, .08, .18), (.05, .08, .18), (.07, .08, .14)], .01, 5).c("black") + (box(.05, .04, .015).at(.26, .045, .14)).mx().c("gold")


@model("music brass woodwind wind instrument", v={n: dict(k=n) for n in ("trumpet", "trombone", "french_horn", "tuba", "saxophone", "bugle", "clarinet", "oboe", "flute", "piccolo", "recorder", "pan_flute", "ocarina", "harmonica", "bagpipes", "didgeridoo", "shakuhachi", "vuvuzela", "alphorn", "kazoo", "whistle")}, limit=6000)
def wind(k):
    bell = lambda r, l, n=16: lathe([(.012, 0), (.018, l * .5), (r * .45, l * .85), (r, l), (r * .94, l), (r * .4, l * .85), (0, l * .55)], n)
    if k in ("trumpet", "bugle"):
        m = rod((0, .06, -.24), (0, .06, .1), .0065, 7) + bell(.062, .26).rx(90).at(0, 0, .02) + rod((0, 0, -.12), (0, 0, .03), .0085, 7) + tube([(0, .06, .1), (0, .055, .145), (0, .03, .16), (0, .005, .145), (0, 0, .1)], .0065, 7) + tube([(0, .06, -.14), (0, .055, -.175), (0, .03, -.185), (0, .005, -.175), (0, 0, -.12)], .0075, 7) + rod((0, 0, .1), (0, 0, .0), .0065, 6) + cone(.014, .03, 9).rx(90).at(0, .06, -.262)
        if k == "trumpet":
            m += sum(cyl(.013, .11, 9).at(0, -.025, -.035 + i * .032) + cyl(.004, .02, 5).at(0, .085, -.035 + i * .032) + cyl(.01, .005, 8).at(0, .105, -.035 + i * .032) for i in range(3)) + torus(.013, .004, 8, 4).rz(90).at(0, -.01, .055)
        else:
            m += tube([(0, 0, -.1), (0, -.07, 0), (0, 0, .1)], .008, 5).c("red")
        return m.c("gold") if k == "trumpet" else m.c("brass")
    if k == "trombone":
        return Obj((bell(.105, .5).rx(90).at(.05, 0, -.05) + tube([(.05, 0, -.04), (.05, 0, -.42), (.035, 0, -.47), (.0, 0, -.48), (-.035, 0, -.47), (-.05, 0, -.42), (-.05, 0, -.1)], .009, 7) + rod((-.05, 0, -.1), (.05, 0, -.1), .006, 5) + rod((-.05, .0, -.13), (-.05, .0, .45), .0065, 6) + rod((-.05, -.08, -.13), (-.05, -.08, .45), .0065, 6) + rod((-.05, .0, -.12), (-.05, -.08, -.12), .006, 5) + cone(.015, .035, 9).rx(90).at(-.05, -.08, -.165)).c("gold")).node("slide", (rod((-.05, 0, .0), (-.05, 0, .5), .009, 7) + rod((-.05, -.08, .0), (-.05, -.08, .5), .009, 7) + tube([(-.05, 0, .5), (-.05, -.012, .53), (-.05, -.04, .54), (-.05, -.068, .53), (-.05, -.08, .5)], .009, 7) + rod((-.05, 0, .02), (-.05, -.08, .02), .006, 5)).c("brass"), (0, 0, 0)).anim("slide", {"slide": [(0, (0, 0, 0), (0, 0, 0)), (.4, (0, 0, 0), (0, 0, .3)), (.7, (0, 0, 0), (0, 0, .1)), (1.2, (0, 0, 0), (0, 0, 0))]})
    if k == "french_horn":
        return (torus(.13, .014, 24, 7).rx(90) + torus(.1, .011, 22, 6).rx(90).at(.01, 0, .02) + torus(.075, .01, 20, 6).rx(90).at(0, .02, -.02) + tube([(.1, .08, 0), (.16, .02, .02), (.17, -.07, .04)], [.015, .025, .045], 9) + lathe([(.045, 0), (.07, .05), (.15, .1), (.14, .1), (.05, .05), (0, .04)], 18).rx(65).rz(200).at(.16, -.08, .05) + tube([(-.12, .05, 0), (-.16, .15, 0), (-.15, .24, 0)], .006, 6) + cone(.012, .03, 8).rx(180).at(-.15, .27, 0) + sum(cyl(.016, .05, 8).rx(90).at(-.03 + i * .035, .02, 0) + rod((-.03 + i * .035, .02, .05), (-.08 + i * .035, -.03, .06), .004, 4) for i in range(3))).c("brass").at(0, .2, 0)
    if k == "tuba":
        return (tube(curve([(.12, .1, 0), (.12, .55, 0), (.12, .7, 0)]), [.045 + .004 * i for i in range(9)], 12) + lathe([(.075, 0), (.1, .08), (.2, .16), (.185, .16), (.08, .08), (0, .06)], 18).at(.12, .7, 0) + tube(curve([(.12, .1, 0), (.08, .03, 0), (0, .0, 0), (-.08, .03, 0), (-.12, .12, 0), (-.12, .5, 0), (-.06, .6, 0), (0, .5, .02), (0, .2, .03)], 1), .035, 9) + sum(cyl(.02, .18, 9).at(-.05 + i * .045, .24, .07) + cyl(.006, .03, 5).at(-.05 + i * .045, .42, .07) + cyl(.013, .008, 8).at(-.05 + i * .045, .45, .07) for i in range(3)) + tube([(0, .5, .05), (-.03, .6, .1), (-.02, .66, .18)], .009, 6) + cone(.018, .04, 9).rx(100).at(-.02, .66, .2)).c("gold").at(0, .06, 0)
    if k == "saxophone":
        P = [(0, .62, 0), (0, .3, 0), (0, .08, .0), (0, .0, .05), (0, .02, .13), (0, .15, .17), (0, .27, .2)]
        P = curve(P, 1)
        return (tube(P, [.012 + .0022 * i for i in range(len(P))], 10) + lathe([(.04, 0), (.052, .05), (.08, .09), (.072, .09), (.045, .05), (0, .03)], 16).rx(14).at(0, .27, .2) + tube([(0, .62, 0), (0, .69, -.01), (0, .71, -.05), (0, .68, -.11)], .011, 7) + sum(cyl(.014 + .0015 * i, .012, 9).rx(90).at(0, .56 - i * .055, .018 + .002 * i) for i in range(8)) + rod((.025, .1, .01), (.025, .58, .01), .004, 4) + rod((-.025, .1, .01), (-.025, .55, .01), .004, 4) + (cyl(.02, .01, 9).rz(-90).at(.045, .12, .16) + cyl(.018, .01, 9).rz(-90).at(.045, .19, .18))).c("gold") + tube([(0, .68, -.11), (0, .655, -.17)], [.013, .009], 7).c("black")
    if k in ("clarinet", "oboe", "flute", "piccolo", "recorder", "shakuhachi"):
        L, r, c = {"clarinet": (.62, .013, "black"), "oboe": (.56, .011, "wood_dark"), "flute": (.62, .0095, "silver"), "piccolo": (.32, .008, "silver"), "recorder": (.36, .013, "cream"), "shakuhachi": (.52, .019, "straw")}[k]
        m = cyl(r, L, 10).c(c)
        if k in ("clarinet", "oboe"):
            m += lathe([(r, 0), (r * 1.4, -.04), (r * 2.4, -.07), (r * 2.2, -.07), (0, -.04)][::-1], 12).c(c) + cyl(r * .75, .07, 8, r * .35).at(0, L, 0).c("black" if k == "clarinet" else "straw") + sum(torus(r, .003, 10, 4).at(0, y, 0) for y in (.02, L * .5, L * .75, L)).c("silver")
        if k == "recorder":
            m += lathe([(r, 0), (r * 1.5, .02), (r * 1.2, .05), (r, .07)], 10).c("wood") + box(.018, .05, .014).at(0, L, -.004).c("cream") + torus(r, .004, 10, 4).at(0, L * .75, 0).c("wood") + box(.012, .006, .004).at(0, L * .92, r).c("black")
        if k in ("flute", "piccolo"):
            m += ico(.012, 1).sc(1.2, 1.5, .6).at(0, L * .88, r).c("silver") + cyl(r * 1.05, .02, 9).at(0, L, 0).c("gold")
        if k in ("recorder", "shakuhachi"):
            m += sum(cyl(.0045, .002, 7).rx(90).at(0, L * (.15 + i * .1), r) for i in range(6 if k == "recorder" else 4)).c("black") + (sum(torus(r, .003, 10, 4).at(0, L * y, 0) for y in (.03, .35, .62, .97)).c("wood") if k == "shakuhachi" else Mesh())
        else:
            m += sum(cyl(r * .75, .005, 8).rx(90).at(0, L * (.1 + i * .065), r * .95) for i in range(11)).c("silver") + (rod((r * 1.1, L * .1, r * .4), (r * 1.1, L * .72, r * .4), .0025, 4)).mx().c("silver")
        return m
    if k == "pan_flute":
        return sum(cyl(.012, .22 - i * .015, 8).at(-.115 + i * .025, .02 + i * .015, 0).c("straw") + cyl(.009, .001, 8).at(-.115 + i * .025, .24, 0).c("black") for i in range(10)) + box(.25, .02, .034).at(0, .17, 0).c("red") + box(.25, .012, .034).at(0, .2, 0).c("wood")
    if k == "ocarina":
        return ico(.05, 2).sc(1.3, .75, .8).c("blue") + tube([(.0, .01, .02), (.0, .05, .05)], [.022, .014], 7).c("blue") + cone(.02, .05, 7).rz(-90).at(.055, 0, 0).c("blue") + sum(cyl(.005, .004, 7).at(x, .036, z) for x, z in ((-.03, -.012), (-.01, -.018), (.012, -.018), (.032, -.01))).c("black") + (extrude([(0, .012), (.012, -.008), (-.012, -.008)][::-1], .003).at(0, -.0, .042)).c("gold")
    if k == "harmonica":
        return box(.12, .012, .028, .003).at(0, .009, 0).c("red") + (box(.115, .009, .03, .004).at(0, 0, 0) + box(.115, .009, .03, .004).at(0, .021, 0)).c("silver") + (box(.006, .008, .004).cen(10, .011)).at(0, .011, .0135).c("black")
    if k == "bagpipes":
        p = lambda L: cyl(.014, L, 8).c("black") + cyl(.02, .03, 8).at(0, L * .5, 0).c("bone") + cyl(.022, .03, 8).at(0, L, 0).c("bone") + cyl(.02, .02, 8).at(0, .06, 0).c("bone")
        return ico(.15, 2).sc(1.5, .8, .6).at(0, .28, 0).c("green").cif("red", lambda x, y, z: int((x + 9) * 14) % 4 == 0 or int((y + 9) * 14) % 4 == 0) + p(.62).rz(12).at(-.1, .36, 0) + p(.42).rz(-4).at(.0, .38, 0) + p(.42).rz(-20).at(.09, .36, 0) + rod((.2, .3, .02), (.3, .5, .1), .011, 7).c("black") + rod((.12, .2, .06), (.14, -.12, .16), .012, 7).c("black") + cyl(.025, .02, 8).at(.14, -.13, .16).c("bone")
    if k == "didgeridoo":
        return tube([(0, 0, 0), (.01, .5, 0), (0, 1.0, 0), (0, 1.35, 0)], [.055, .042, .035, .028], 10).c("wood") + sum(torus(r, .006, 10, 4).at(.005, y, 0).c(c) for y, r, c in ((.1, .053, "red"), (.14, .052, "yellow"), (.18, .051, "red"), (.6, .041, "white"), (.65, .041, "red"), (.7, .04, "white"), (1.2, .032, "yellow"))) + sum(ico(.007, 0).at(math.sin(i * 1.3) * .047, .27 + i * .018, math.cos(i * 1.3) * .047) for i in range(16)).c("cream")
    if k == "vuvuzela":
        return lathe([(.012, 0), (.02, .02), (.013, .05), (.02, .35), (.03, .52), (.06, .6), (.055, .6), (0, .5)], 14).c("yellow")
    if k == "alphorn":
        P = curve([(0, .06, 1.2), (0, .05, .8), (0, .35, .2), (0, .9, -.6), (0, 1.4, -1.3)], 1)
        return tube(P, [.075, .065, .055, .048, .042, .036, .03, .025, .02][:len(P)] + [.02] * max(0, len(P) - 9), 9).c("wood_light") + tube([(0, .06, 1.2), (0, .16, 1.4), (0, .3, 1.5)], [.075, .095, .13], 12).c("wood_light") + cyl(.115, .005, 12).rx(45).at(0, .3, 1.5).c("black") + box(.12, .06, .1).at(0, 0, .75).c("wood")
    if k == "kazoo":
        return tube([(0, .02, -.06), (0, .02, -.02), (0, .02, .06)], [.01, .018, .012], 9).sc(1.2, 1, 1).c("red") + cyl(.012, .015, 10).at(0, .033, 0).c("yellow")
    return cyl(.022, .02, 14).c("silver") + box(.05, .012, .018, .003).at(.035, .008, -.012).c("silver") + box(.012, .004, .014).at(.012, .02, -.008).c("black") + torus(.009, .0025, 9, 4).rx(90).at(-.028, .01, 0).c("silver")


@model("music keyboard piano", v={n: dict(k=n) for n in ("grand_piano", "grand_piano_white", "synth", "synth_stand", "keytar", "organ_pipe", "accordion", "concertina", "toy_piano", "piano_bench", "harpsichord", "controller_pads")}, limit=8000)
def keys(k):
    def kb(n, w, d):
        """n white keys, w wide each, front at z=0, going back."""
        W = n * w
        m = sum(box(w * .92, w * .5, d).at(-W / 2 + w * (i + .5), 0, -d / 2) for i in range(n)).c("white")
        return m + sum(box(w * .55, w * .5, d * .6).at(-W / 2 + w * (i + 1), w * .45, -d * .7) for i in range(n - 1) if i % 7 not in (2, 6)).c("black")
    if k.startswith("grand_piano") or k == "harpsichord":
        c = "white" if k.endswith("white") else "black" if k[0] == "g" else "wood"
        P = [(-.75, 0), (.75, 0), (.75, .35), (.72, .75), (.5, 1.05), (.2, 1.25), (-.05, 1.6), (-.4, 1.8), (-.68, 1.7), (-.75, 1.5)]
        body = flip(slab(P, .3)).at(0, .62, .3).c(c) + flip(slab([(x * .94, .18 + y * .88) for x, y in P], .02)).at(0, .91, .3).c("gold") + sum(rod((-.62 + i * .1, .935, .1), (-.62 + i * .085, .935, .1 - (1.45 - i * .095)), .003, 3) for i in range(13)).c("silver")
        body += box(1.5, .12, .35).at(0, .62, .45).c(c) + kb(35, .039, .15).at(0, .74, .6) + (box(.07, .16, .35).at(.72, .68, .45)).mx().c(c) + box(1.4, .18, .05).at(0, .74, .4).c(c) + (cyl(.05, .62, 8, .07).at(.62, 0, .35)).mx().c(c) + cyl(.05, .62, 8, .07).at(-.35, 0, -1.1).c(c) + box(.3, .4, .06).at(0, .2, .3).c(c) + (box(.05, .02, .14).at(0, .1, .38)).cen(3, .09).c("gold") + box(.7, .3, .02).rx(-15).at(0, .95, .2).c(c)
        lid = flip(slab(P, .03)).at(0, .92, .3).c(c)
        return Obj(body + rod((.6, .92, -.2), (.35, 1.75, -.25), .015, 5).c(c)).node("lid", lid.at(.75, -.92, 0).rz(42).at(-.75, .95, 0), (-.75, .95, 0)).anim("close", {"lid": [(0, (0, 0, 0)), (1.2, (0, 0, -42))]})
    if k in ("synth", "synth_stand"):
        s = box(1.05, .09, .32, .01).c("charcoal") + kb(28, .034, .14).at(0, .085, .15) + sum(cyl(.012, .02, 8).at(-.45 + i * .06, .09, -.04) for i in range(8)).c("silver") + box(.2, .01, .08).at(.12, .088, -.07).c("screen") + sum(box(.03, .012, .02).at(.28 + (i % 6) * .038, .088, -.04 - (i // 6) * .035).c(("glow_red", "glow_green", "glow_blue", "glow_yellow")[i % 4]) for i in range(12)) + (box(.02, .01, .06).at(-.42 + 0, .09, -.11)).rep(6, .05, 0, 0).c("gray") + (box(.02, .095, .32).at(.53, 0, 0)).mx().c("wood")
        return s if k == "synth" else s.at(0, .8, 0) + (rod((.42, .03, .2), (-.42, .8, .1), .02, 5) + rod((.42, .03, -.2), (-.42, .8, -.1), .02, 5)).mx().c("black") + (rod((.42, .03, -.28), (.42, .03, .28), .02, 5)).mx().c("black")
    if k == "keytar":
        return box(.75, .13, .05, .02).at(.12, 0, 0).c("hotpink") + kb(20, .032, .09).rx(90).at(.13, .015, .025) + box(.42, .05, .035, .01).rz(6).at(-.42, .05, 0).c("black") + (box(.025, .025, .01).at(-.56, .075, .02)).rep(5, .055, .005, 0).c("glow_cyan") + torus(.012, .004, 7, 3).rx(90).at(-.64, .06, 0).c("silver")
    if k == "organ_pipe":
        pp = lambda h, r=.06: cyl(r * .5, .15, 9, r).c("gold") + cyl(r, h, 9).at(0, .15, 0).c("gold") + box(r * 1.1, .05, .02).at(0, .22, r * .9).c("black") + cyl(r * .85, .005, 9).at(0, h + .148, 0).c("black")
        hs = [1.4, 1.6, 1.8, 2.0, 2.3, 2.0, 1.8, 1.6, 1.4]
        return box(2.6, 1.6, .9).c("wood_dark") + box(2.8, .12, 1.0).at(0, 1.6, 0).c("wood") + sum(pp(h).at(-1.08 + i * .27, 1.72, .15) for i, h in enumerate(hs)) + sum(pp(h * .75, .045).at(-1.08 + .135 + i * .27, 1.72, -.15) for i, h in enumerate(hs[:-1])) + (box(.28, 3.6, .8).at(1.42, 0, 0) + cone(.28, .5, 4).ry(45).at(1.42, 3.6, 0)).mx().c("wood_dark") + sum(kb(28, .034, .16).at(0, .8 + i * .13, .75 - i * .17) + box(1.1, .1, .2).at(0, .72 + i * .13, .66 - i * .17).c("wood") for i in range(3)) + (box(.12, .75, .3).at(.62, 0, .55)).mx().c("wood") + sum(box(.03, .03, .3).at(-.4 + i * .08, .05, .6) for i in range(11)).c("wood_light") + (cyl(.016, .04, 7).rx(90).at(.64, .85, .45)).rep(5, 0, .09, 0).mx().c("cream") + box(1.1, .5, .3).at(0, 0, 1.15).c("wood") + (box(.2, 1.0, .03).at(.7, .3, .45)).mx().c("gold")
    if k in ("accordion", "concertina"):
        if k == "concertina":
            return (cyl(.09, .05, 6).rz(-90).at(.07, .09, 0).c("wood") + sum(cyl(.006, .01, 5).rz(-90).at(.12, .09 + math.sin(a) * .05, math.cos(a) * .05) for a in np.linspace(0, math.tau, 7)[:-1]).c("cream")).mx() + sum(cyl(.085 if i % 2 else .075, .02, 6).rz(-90).at(-.07 + i * .02, .09, 0) for i in range(7)).c("red")
        return box(.12, .4, .2, .02).at(.18, 0, 0).c("red") + box(.12, .4, .2, .02).at(-.18, 0, 0).c("red") + sum(box(.024, .37 if i % 2 else .39, .17 if i % 2 else .19).at(-.108 + i * .024, .01 if i % 2 else .005, 0) for i in range(10)).c("black") + kb(14, .025, .07).rz(90).at(-.245, .2, .06) + sum(ico(.007, 0).at(.245, .06 + i * .035, -.05 + j * .033) for i in range(8) for j in range(4)).c("white") + (box(.08, .3, .01).at(.18, .05, .1)).mx().c("gold") + (tube([(.12, .38, -.1), (.12, .28, -.2), (.12, .08, -.1)], .012, 5)).mx().c("leather")
    if k == "toy_piano":
        return box(.4, .28, .16, .01).at(0, .04, -.04).c("red") + box(.4, .04, .12).at(0, .12, .08).c("red") + kb(12, .029, .08).at(0, .16, .135) + (box(.03, .16, .03).at(.18, 0, .12) + box(.03, .05, .15).at(.18, 0, -.04)).mx().c("red") + (extrude(star(5, .03, .012), .004).at(0, .25, .042)).cen(3, .1).c("yellow")
    if k == "piano_bench":
        return box(.8, .08, .36, .02).at(0, .42, 0).c("black") + box(.78, .06, .34).at(0, .37, 0).c("wood_dark") + (box(.05, .38, .05).at(.35, 0, .14)).mx().mz().c("wood_dark")
    return box(.32, .035, .3, .01).c("charcoal") + sum(box(.032, .008, .032, .002).at(-.13 + i * .037, .034, -.05 + j * .037).c(("glow_pink", "glow_cyan", "glow_green", "glow_orange", "gray", "glow_purple")[(i * 3 + j * 5) % 6]) for i in range(8) for j in range(5)) + sum(cyl(.009, .018, 8).at(-.13 + i * .037, .034, -.12) for i in range(8)).c("silver")


@model("music percussion drum", v={n: dict(k=n) for n in ("drum_kit", "drum_kit_blue", "snare", "bongos", "congas", "timpani", "marching_bass", "xylophone", "glockenspiel_toy", "tambourine", "maracas", "castanets", "triangle", "cymbals_pair", "cymbal_stand", "hihat", "cowbell", "steel_pan", "cajon", "tubular_bells", "gong_small", "drumsticks", "mallets", "drum_pad_electric", "hand_bell", "wood_block", "rain_stick", "kalimba")}, limit=12000)
def perc(k):
    def drum(r, h, c, n=18, head="white"):
        return cyl(r, h, n).c(c) + cyl(r * .97, .004, n).at(0, h, 0).c(head) + (torus(r, r * .035 + .004, n, 4).at(0, h, 0) + torus(r, r * .035 + .004, n, 4)).c("silver") + (box(.014, h * .7, .014).at(0, h * .15, r)).rad(8 if r > .2 else 6).c("silver")
    cym = lambda r: lathe([(0, .018), (r * .15, .016), (r * .2, .004), (r, -.012), (r * .98, -.015), (0, 0)], 20).c("gold")
    tri = lambda h, r=.3: cyl(.013, h, 6).c("silver") + (rod((0, h * .35, 0), (0, 0, r), .01, 4)).rad(3).c("silver")
    if k.startswith("drum_kit"):
        c = "blue" if k.endswith("blue") else "red"
        return drum(.28, .4, c).rx(90).at(0, .3, -.2) + cyl(.275, .005, 18).rx(90).at(0, .3, .2).c("white") + extrude(star(5, .13, .055), .006).at(0, .3, .21).c(c) + (rod((.2, .15, .15), (.35, 0, .25), .01, 4)).mx().c("silver") + drum(.13, .18, c).rx(14).at(.15, .68, -.02) + drum(.14, .2, c).rx(14).at(-.15, .68, -.02) + rod((0, .5, 0), (0, .75, 0), .015, 5).c("silver") + drum(.2, .36, c).at(-.52, .14, -.4) + (rod((.2, .3, 0), (.2, 0, 0), .009, 4)).rad(3).at(-.52, 0, -.4).c("silver") + drum(.17, .13, "silver").at(.42, .48, -.42) + tri(.48, .22).at(.42, 0, -.42) + tri(1.15).at(.62, 0, .05) + cym(.24).rz(8).at(.62, 1.15, .05) + tri(1.2).at(-.62, 0, .05) + cym(.27).rz(-8).at(-.62, 1.2, .05) + perc("hihat").at(.72, 0, -.45) + cyl(.17, .08, 14).at(0, .48, -.85).c("black") + tri(.48, .24).at(0, 0, -.85) + (rod((.38, .625, -.35), (.5, .64, -.5), .008, 4)).c("wood_light")
    if k == "snare":
        return drum(.18, .14, "silver").at(0, .55, 0) + tri(.55, .25) + rod((-.05, .705, .1), (.15, .705, -.1), .007, 5).c("wood_light") + rod((.05, .705, .1), (.16, .705, -.04), .007, 5).c("wood_light")
    if k in ("bongos", "congas"):
        s, h = (1, .17) if k == "bongos" else (1.35, .72)
        d = lambda r, c: lathe([(r * .75, 0), (r * (1.12 if h > .5 else .95), h * .55), (r, h), (0, h)], 16).c(c) + cyl(r * .96, .004, 16).at(0, h, 0).c("cream") + torus(r, .008, 16, 4).at(0, h - .008, 0).c("silver") + (box(.01, h * .4, .01).at(0, h * .6, r * 1.02)).rad(6).c("silver") + torus(r * .78, .007, 16, 4).at(0, .01, 0).c("silver")
        return d(.1 * s, "wood" if h < .5 else "red").at(.115 * s, 0, 0) + d(.085 * s, "wood" if h < .5 else "red").at(-.1 * s, 0, 0) + box(.05, .05, .04).at(.012, h * .55, 0).c("wood_dark")
    if k == "timpani":
        return dome(.33, 20, 5, .32).rx(180).at(0, .78, 0).c("copper") + cyl(.32, .01, 20).at(0, .78, 0).c("cream") + torus(.33, .015, 20, 5).at(0, .78, 0).c("silver") + (tube([(0, .78, .35), (0, .4, .32), (0, .08, .12)], .012, 5) + rod((0, .08, .1), (0, 0, .3), .012, 5) + cyl(.03, .03, 8).at(0, 0, .3)).rad(4).c("silver") + cyl(.07, .1, 8).at(0, .05, 0).c("charcoal")
    if k == "marching_bass":
        return drum(.33, .3, "blue", 20).rx(90).at(0, .35, -.15) + cyl(.32, .005, 20).rx(90).at(0, .35, .152).c("white") + extrude(star(8, .16, .08), .006).at(0, .35, .16).c("gold") + rod((.2, .72, .3), (.38, .5, .24), .01, 5).c("wood") + ico(.05, 1).at(.19, .74, .3).c("cream") + (tube([(.18, .62, -.1), (.16, .8, -.25), (.16, .4, -.32)], .012, 4)).mx().c("black")
    if k in ("xylophone", "glockenspiel_toy"):
        n = 15 if k == "xylophone" else 8
        w = .055
        R = ("red", "orange", "yellow", "green", "cyan", "blue", "purple", "pink")
        b = sum(box(w * .85, .018, .34 - i * .24 / n).at(-n * w / 2 + w * (i + .5), 0, 0).c("wood" if n == 15 else R[i]) for i in range(n))
        fr = sum(beam((-n * w / 2, -.03, s * .12), (n * w / 2, -.03, s * .06), .03, .03) for s in (1, -1)).c("wood_dark" if n == 15 else "white")
        ml = rod((0, .04, .05), (.25, .06, .2), .006, 4).c("wood_light") + ico(.018, 1).at(0, .04, .05).c("red")
        if n == 8:
            return b + fr + ml
        return (b + fr + sum(cyl(.02, .42 - i * .02, 8).at(-n * w / 2 + w * (i + .5), -.46 + i * .02, 0) for i in range(n)).c("gold")).at(0, .8, 0) + ml.at(0, .8, 0) + (beam((.38, 0, -.2), (.38, .78, -.1), .04, .04) + beam((.38, 0, .2), (.38, .78, .1), .04, .04) + box(.05, .05, .42).at(.38, .1, 0)).mx().c("wood_dark")
    if k == "tambourine":
        return pipe(.12, .105, .045, 22).at(0, 0, 0).c("wood") + cyl(.108, .003, 22).at(0, .042, 0).c("cream") + sum((cyl(.017, .002, 9).at(0, .018, 0) + cyl(.017, .002, 9).at(0, .025, 0)).at(0, 0, .113).ry(a) for a in range(0, 360, 45)).c("gold")
    if k == "maracas":
        m = cyl(.011, .16, 7).c("wood_light") + ico(.045, 2).sc(1, 1.25, 1).at(0, .2, 0).c("red") + sum(torus(.044, .004, 14, 4).at(0, y, 0).c(c) for y, c in ((.19, "yellow"), (.21, "green")))
        return m.rz(-14).at(.03, 0, 0) + m.rz(18).at(-.06, 0, .05)
    if k == "castanets":
        s = ico(.032, 2).sc(1, 1, .4)
        return (s.at(0, .035, .012) + s.at(0, .035, -.014).rx(-8) + box(.03, .015, .02).at(0, .064, 0)).c("wood_dark") + tube([(-.02, .075, 0), (0, .1, 0), (.02, .075, 0)], .003, 4).c("red")
    if k == "triangle":
        return tube([(-.02, 0, 0), (-.09, 0, 0), (0, .155, 0), (.09, 0, 0), (.015, 0, 0)], .005, 6).c("silver") + tube([(0, .155, 0), (0, .21, 0)], .0015, 3).c("red") + rod((.03, .04, .03), (.16, .08, .05), .004, 5).c("silver")
    if k == "cymbals_pair":
        one = cym(.18) + tube([(0, .02, -.03), (0, .06, 0), (0, .02, .03)], .008, 5).c("leather")
        return one.rz(-80).at(.03, .18, 0) + one.rz(70).at(-.05, .18, 0)
    if k == "cymbal_stand":
        return Obj(tri(1.1)).node("cymbal", cym(.25).at(0, 1.1, 0) + cyl(.012, .025, 7).at(0, 1.115, 0).c("black"), (0, 1.1, 0)).anim("hit", {"cymbal": [(0, (0, 0, 0)), (.08, (16, 0, 5)), (.25, (-11, 0, -4)), (.45, (7, 0, 2)), (.7, (-4, 0, 0)), (1, (0, 0, 0))]})
    if k == "hihat":
        return tri(.85, .24) + cym(.16).at(0, .85, 0) + cym(.16).flip().rx(180).at(0, .835, 0) + box(.07, .012, .22).rx(8).at(0, .03, .15).c("charcoal")
    if k == "cowbell":
        return loft([[(x * w, y, z * d) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w, d in ((0, .055, .035), (.13, .035, .02))]).c("bronze") + box(.09, .004, .055).at(0, -.001, 0).c("black") + tube([(-.018, .13, 0), (-.018, .155, 0), (.018, .155, 0), (.018, .13, 0)], .005, 4).c("bronze")
    if k == "steel_pan":
        return pipe(.29, .275, .15, 22).at(0, .75, 0).c("silver") + dome(.28, 22, 3, .1).rx(180).at(0, .885, 0).c("steel") + sum(ico(.055, 1).sc(1, .3, 1).at(math.sin(a) * .18, .865 - .025, math.cos(a) * .18) for a in np.linspace(0, math.tau, 9)[:-1]).c("silver") + sum(ico(.04, 1).sc(1, .3, 1).at(math.sin(a) * .07, .8, math.cos(a) * .07) for a in np.linspace(0, math.tau, 4)[:-1]).c("silver") + (rod((.32, .92, 0), (.32, .4, 0), .013, 5) + rod((.32, .4, 0), (.38, 0, .25), .013, 5) + rod((.32, .4, 0), (.38, 0, -.25), .013, 5)).mx().c("black")
    if k == "cajon":
        return box(.3, .48, .3, .01).c("wood") + box(.29, .47, .01).at(0, .005, .15).c("wood_light") + cyl(.06, .01, 14).rx(-90).at(0, .3, -.15).c("black") + sum(ico(.006, 0).at(x, y, .156) for x in (-.13, .13) for y in (.03, .16, .3, .45)).c("silver")
    if k == "tubular_bells":
        return (box(.05, 1.8, .05).at(.5, 0, 0) + box(.06, .06, .6).at(.5, 0, 0)).mx().c("black") + box(1.1, .08, .12).at(0, 1.72, 0).c("black") + sum(cyl(.022, 1.4 - i * .06, 9).at(-.4 + i * .073, .27 + i * .06, 0) for i in range(12)).c("gold")
    if k == "gong_small":
        return (box(.04, .55, .04).at(.24, 0, 0) + box(.05, .03, .22).at(.24, 0, 0)).mx().c("wood_dark") + box(.56, .04, .05).at(0, .54, 0).c("wood_dark") + cyl(.17, .02, 20).rx(90).at(0, .29, -.01).c("gold") + dome(.05, 10, 2, .02).rx(90).at(0, .29, .01).c("brass") + (rod((.1, .43, 0), (.12, .55, 0), .003, 3)).mx().c("red")
    if k in ("drumsticks", "mallets"):
        s = tube([(0, 0, 0), (0, .32, 0), (0, .38, 0)], [.008, .008, .005], 7).c("wood_light" if k == "drumsticks" else "wood") + (ico(.008, 1).at(0, .385, 0).c("wood_light") if k == "drumsticks" else ico(.024, 1).at(0, .39, 0).c("red"))
        return s.rz(-10).at(.02, 0, 0) + s.rz(12).at(-.05, 0, .02)
    if k == "drum_pad_electric":
        pd = lambda r: cyl(r, .03, 14).c("black") + cyl(r * .85, .034, 14).c("charcoal") + torus(r, .008, 14, 4).at(0, .03, 0).c("glow_cyan")
        return (rod((.4, 0, .1), (.4, .85, .1), .018, 6) + rod((.4, 0, .1), (.4, 0, .4), .018, 5)).mx().c("silver") + tube([(-.4, .85, .1), (0, .85, -.02), (.4, .85, .1)], .018, 6).c("silver") + sum(pd(r).rx(18).at(x, y, z) for r, x, y, z in ((.13, .15, .88, .05), (.13, -.15, .88, .05), (.14, .45, .68, .3), (.14, -.45, .68, .3), (.12, .5, 1.05, -.05), (.12, -.5, 1.05, -.05))) + box(.18, .12, .05).at(-.35, .95, .1).c("charcoal") + box(.1, .06, .052).at(-.35, .99, .1).c("screen") + box(.2, .3, .3).at(0, 0, .15).c("black")
    if k == "hand_bell":
        return lathe([(.05, 0), (.052, .01), (.035, .05), (.028, .08), (0, .09)], 14).c("gold") + cyl(.009, .09, 7).at(0, .085, 0).c("wood_dark") + ico(.014, 1).at(0, .18, 0).c("wood_dark") + ico(.013, 1).at(0, .005, 0).c("bronze")
    if k == "wood_block":
        return box(.18, .06, .07, .008).c("wood") + box(.15, .012, .072).at(0, .035, 0).c("black") + rod((.02, .075, 0), (.2, .1, .08), .006, 5).c("wood_light") + ico(.015, 1).at(.02, .075, 0).c("wood_light")
    if k == "rain_stick":
        return cyl(.03, .7, 10).c("wood_light") + sum(torus(.03, .004, 10, 4).at(0, .06 + i * .04, 0).c(("red", "teal", "yellow", "brick")[i % 4]) for i in range(4)) + sum(torus(.03, .004, 10, 4).at(0, .52 + i * .04, 0).c(("red", "teal", "yellow", "brick")[i % 4]) for i in range(4)) + sum(ico(.005, 0).at(math.sin(i * 1.9) * .031, .25 + i * .014, math.cos(i * 1.9) * .031) for i in range(18)).c("wood_dark")
    return box(.13, .16, .035, .012).c("wood") + cyl(.018, .002, 12).rx(90).at(0, .05, .018).c("black") + box(.1, .01, .01).at(0, .115, .02).c("silver") + sum(box(.008, .085 - abs(i - 4) * .008, .003).at(-.044 + i * .011, .045 + abs(i - 4) * .008, .026) for i in range(9)).c("steel")


@model("music stage audio concert dj", v={n: dict(k=n) for n in ("mic", "mic_stand", "mic_studio", "amp_guitar", "amp_stack", "speaker_tower", "speaker_wedge", "subwoofer", "dj_deck", "dj_booth", "turntable", "mixer", "vinyl", "vinyl_crate", "cassette", "cd_case", "boombox_retro", "gramophone", "metronome", "music_stand", "sheet_music", "baton", "stage_small", "stage_big", "truss", "truss_corner", "light_spot", "light_bar", "light_laser", "disco_ball", "dance_floor", "smoke_machine", "crowd_barrier", "pedal", "pedalboard", "cable_jack", "jukebox_classic", "walkman", "radio_mic_pack", "music_award", "gold_record", "led_wall")}, limit=12000)
def stage(k):
    mic_ = lambda: tube([(0, 0, 0), (0, .16, 0)], [.011, .018], 9).c("black") + ico(.028, 1).at(0, .185, 0).c("silver") + torus(.022, .005, 10, 4).at(0, .166, 0).c("gold")
    spk = lambda r, z: cyl(r, .02, 16).rx(90).at(0, 0, z - .012).c("charcoal") + torus(r, r * .12, 16, 4).rx(90).at(0, 0, z + .008).c("gray") + ico(r * .32, 1).sc(1, 1, .5).at(0, 0, z + .01).c("gray")
    if k == "mic":
        return mic_()
    if k == "mic_stand":
        return (cyl(.14, .025, 16) + cyl(.011, 1.35, 6)).c("black") + mic_().rx(35).at(0, 1.33, .02)
    if k == "mic_studio":
        return cyl(.09, .02, 14).c("black") + cyl(.009, .22, 6).c("black") + torus(.05, .006, 14, 4).rx(90).at(0, .28, 0).c("black") + cyl(.028, .1, 12).at(0, .2, 0).c("charcoal") + cyl(.028, .06, 12).at(0, .3, 0).c("silver") + dome(.028, 12, 2, .02).at(0, .36, 0).c("silver") + cyl(.07, .004, 16).rx(90).at(0, .32, .09).c("black") + torus(.07, .005, 16, 4).rx(90).at(0, .32, .09).c("gray")
    if k in ("amp_guitar", "amp_stack"):
        cab = lambda h: box(.6, h, .3, .015).c("black") + box(.54, h - .06, .01).at(0, .03, .15).c("charcoal")
        head = box(.6, .2, .26, .015).c("black") + box(.54, .07, .01).at(0, .1, .13).c("gold") + sum(cyl(.013, .015, 8).rx(90).at(-.2 + i * .06, .135, .135) for i in range(7)).c("black") + ico(.01, 0).at(.23, .135, .137).c("glow_red") + tube([(-.1, .2, 0), (-.08, .235, 0), (.08, .235, 0), (.1, .2, 0)], .012, 5).c("leather")
        if k == "amp_guitar":
            return cab(.42) + spk(.14, .155).at(0, .2, 0) + head.at(0, .42, 0)
        return sum(cab(.7).at(0, y, 0) + sum(spk(.12, .155).at(x, y + z, 0) for x in (-.14, .14) for z in (.19, .5)) for y in (0, .7)) + head.at(0, 1.4, 0)
    if k == "speaker_tower":
        return box(.55, 1.5, .5, .02).c("black") + spk(.2, .26).at(0, .32, 0) + spk(.2, .26).at(0, .82, 0) + box(.4, .22, .02).at(0, 1.17, .25).c("charcoal") + cone(.09, .06, 10).rx(-90).at(0, 1.28, .27).c("gray") + (box(.02, .12, .08).at(.28, 1.0, 0)).mx().c("gray")
    if k == "speaker_wedge":
        return extrude([(-.22, 0), (.22, 0), (.22, .1), (-.05, .38), (-.22, .38)], .6).ry(-90).c("black") + spk(.13, 0).rx(-44).at(0, .25, .095)
    if k == "subwoofer":
        return box(.7, .6, .65, .02).c("black") + spk(.25, .335).at(0, .3, 0) + (cyl(.05, .02, 9).rx(90).at(.28, .08, .325)).mx().c("gray")
    dk = lambda: box(.4, .07, .36, .012).c("charcoal") + cyl(.15, .02, 22).at(-.03, .07, 0).c("silver") + cyl(.145, .006, 22).at(-.03, .09, 0).c("black") + cyl(.05, .003, 14).at(-.03, .096, 0).c("red") + cyl(.02, .02, 8).at(.155, .07, -.12).c("silver") + tube([(.155, .1, -.12), (.15, .1, .05), (.09, .1, .08)], .006, 4).c("silver") + box(.02, .012, .12).at(.17, .07, .1).c("gray")
    mx = lambda: box(.28, .08, .36, .01).c("black") + sum(cyl(.012, .018, 7).at(-.1 + i * .05, .08, -.14 + j * .05) for i in range(5) for j in range(3)).c("silver") + sum(box(.006, .002, .1).at(-.08 + i * .08, .081, .06).c("gray") + box(.022, .014, .012).at(-.08 + i * .08, .081, .04 + i * .02).c("white") for i in range(3)) + box(.14, .002, .008).at(0, .081, .15).c("gray") + box(.014, .014, .024).at(.02, .081, .15).c("red") + sum(box(.006, .002, .008).at(.125, .081, -.13 + i * .015).c("glow_green" if i > 3 else "glow_red") for i in range(10))
    if k == "turntable":
        return dk()
    if k == "mixer":
        return box(.9, .1, .6, .015).rx(4).c("charcoal") + sum(cyl(.011, .016, 6).at(-.4 + i * .06, .1, -.24 + j * .05).c(("red", "blue", "yellow", "white")[j % 4]) for i in range(14) for j in range(6)) + sum(box(.006, .003, .15).at(-.4 + i * .06, .092, .17).c("black") + box(.025, .018, .03).at(-.4 + i * .06, .09, .12 + ((i * 5) % 7) * .016).c("white") for i in range(14))
    if k in ("dj_deck", "dj_booth"):
        d = dk().at(-.36, 0, 0) + mx() + dk().at(.36, 0, 0)
        if k == "dj_deck":
            return d
        return box(1.8, 1.0, .08).at(0, 0, .3).c("black") + (box(.08, 1.0, .7).at(.88, 0, 0)).mx().c("black") + box(1.8, .06, .7).at(0, .88, 0).c("charcoal") + d.at(0, .94, -.02) + sum(box(.1, .05 + .07 * ((i * 7) % 9), .02).at(-.78 + i * .13, .2, .345).c(("glow_pink", "glow_purple", "glow_cyan")[i % 3]) for i in range(13)) + box(1.84, .03, .1).at(0, 1.0, .3).c("glow_purple") + box(.34, .02, .24).at(0, 1.1, -.3).c("silver") + box(.34, .22, .015).rx(12).at(0, 1.11, -.2).c("silver")
    if k == "vinyl":
        return cyl(.15, .003, 28).c("black") + sum(torus(r, .0012, 28, 3).at(0, .003, 0) for r in (.07, .09, .11, .13)).c("charcoal") + cyl(.05, .004, 18).c("red") + cyl(.005, .0045, 7).c("white")
    if k == "vinyl_crate":
        return box(.4, .02, .36).c("wood") + (box(.4, .08, .02).at(0, .02, .17) + box(.4, .08, .02).at(0, .15, .17)).mz().c("wood_light") + (box(.02, .24, .36).at(.19, 0, 0)).mx().c("wood_light") + sum(box(.33, .3, .009).rx(-6 - i % 3).at(0, .02, -.12 + i * .021).c(("red", "blue", "yellow", "black", "teal", "orange", "white", "purple")[i % 8]) for i in range(13))
    if k == "cassette":
        return box(.1, .064, .012, .002).c("charcoal") + box(.085, .036, .013).at(0, .02, 0).c("orange") + box(.05, .016, .0135).at(0, .028, 0).c("white") + (cyl(.006, .0145, 8).at(0, -.00725, 0).rx(90).at(.017, .036, 0)).mx().c("black") + extrude([(-.032, 0), (.032, 0), (.028, .012), (-.028, .012)], .015).c("gray")
    if k == "cd_case":
        return box(.142, .125, .01, .001).c("glass") + box(.12, .115, .006).at(.006, .005, 0).c("purple") + cyl(.055, .002, 22).rx(90).at(.03, .065, .008).c("silver") + cyl(.008, .003, 9).rx(90).at(.03, .065, .008).c("white")
    if k == "boombox_retro":
        return box(.6, .26, .14, .015).c("silver") + (spk(.085, .075).at(.2, .12, 0)).mx() + box(.16, .1, .01).at(0, .04, .07).c("black") + box(.12, .06, .012).at(0, .06, .07).c("glass_dark") + box(.5, .035, .01).at(0, .21, .068).c("black") + box(.3, .02, .012).at(0, .217, .068).c("glow_orange") + sum(box(.025, .02, .02).at(-.075 + i * .03, .15, .07).c("red" if i == 0 else "gray") for i in range(6)) + (box(.02, .08, .03).at(.25, .26, 0)).mx().c("charcoal") + box(.52, .025, .03, .008).at(0, .33, 0).c("charcoal") + rod((.26, .26, -.05), (.42, .55, -.05), .003, 4).c("silver")
    if k == "gramophone":
        return box(.36, .14, .36, .015).c("wood") + box(.39, .03, .39, .01).c("wood_dark") + cyl(.15, .015, 22).at(0, .14, 0).c("black") + cyl(.045, .018, 12).at(0, .14, 0).c("red") + tube(curve([(.12, .16, -.14), (.12, .4, -.18), (.05, .52, -.12)]), [.012, .012, .014, .015, .017, .019, .021, .024, .03], 9).c("brass") + lathe([(.03, 0), (.06, .1), (.12, .2), (.24, .28), (.225, .28), (.1, .19), (0, .08)], 10).rx(62).ry(-18).at(.05, .52, -.12).c("gold") + rod((.12, .18, -.14), (.05, .165, .03), .008, 5).c("brass") + tube([(.18, .08, 0), (.25, .08, 0), (.25, .08, .07)], .008, 5).c("brass")
    if k == "metronome":
        return Obj(loft([[(x * w, y, z * w) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((0, .065), (.03, .062), (.22, .028))]).c("wood") + extrude([(-.035, .04), (.035, .04), (.015, .2), (-.015, .2)], .004).rx(-9.5).at(0, .005, .066).c("cream") + cone(.02, .02, 4).ry(45).at(0, .22, 0).c("wood_dark")).node("arm", (rod((0, .04, .072), (0, .22, .05), .002, 4).c("silver") + box(.018, .02, .01).at(0, .16, .058).c("gold")), (0, .04, .07)).anim("tick", {"arm": [(0, (0, 0, 24)), (.5, (0, 0, -24)), (1, (0, 0, 24))]})
    if k in ("music_stand", "sheet_music"):
        sh = lambda: box(.42, .3, .003).c("white") + sum(box(.17, .002, .001).at(s * .1, .05 + j * .05 + i * .008, .002) for s in (-1, 1) for j in range(5) for i in range(4)).c("gray") + sum(ico(.005, 0).at(s * .1 - .07 + i * .025, .055 + j * .05 + (i * 3 % 4) * .007, .003) for s in (-1, 1) for j in range(5) for i in range(6)).c("black") + box(.002, .3, .004).c("gray")
        return sh().rx(-90) if k == "sheet_music" else (rod((0, .3, 0), (0, 0, .24), .009, 4)).rad(3).c("black") + cyl(.01, 1.05, 6).at(0, .1, 0).c("black") + (box(.5, .33, .012).c("black") + box(.5, .02, .05).at(0, 0, .025).c("black") + sh().at(0, .02, .008)).rx(-22).at(0, 1.05, 0)
    if k == "baton":
        return tube([(0, .03, 0), (0, .38, 0)], [.004, .002], 6).c("white") + ico(.014, 1).sc(1, 1.8, 1).at(0, .015, 0).c("wood")
    tr = lambda L: (rod((.13, .13, -L / 2), (.13, .13, L / 2), .02, 6) + rod((.13, -.13, -L / 2), (.13, -.13, L / 2), .02, 6)).mx().c("silver") + sum(rod(a, b, .01, 4) for i in range(int(L / .5)) for z in (-L / 2 + i * .5,) for a, b in (((.13, .13, z), (.13, -.13, z + .5)), ((-.13, -.13, z), (-.13, .13, z + .5)), ((.13, .13, z), (-.13, .13, z + .5)), ((-.13, -.13, z), (.13, -.13, z + .5)))).c("silver")
    spot = lambda c="glow_yellow": box(.03, .16, .03).at(0, -.16, 0).c("black") + (box(.02, .16, .04).at(.1, -.3, 0)).mx().c("black") + box(.2, .02, .04).at(0, -.16, 0).c("black") + (tube([(0, 0, -.12), (0, 0, .08), (0, 0, .13)], [.07, .09, .1], 10).c("black") + cyl(.085, .01, 12).rx(90).at(0, 0, .13).c(c)).rx(40).at(0, -.27, 0)
    if k == "truss":
        return tr(3).ry(90).at(0, .15, 0)
    if k == "truss_corner":
        return tr(.5).ry(90).at(.4, .15, 0) + tr(.5).at(0, .15, .4) + (rod((.13, 0, .13), (.13, .3, .13), .02, 5)).mx().mz().c("silver") + ((rod((.13, .02, -.13), (.13, .02, .13), .02, 5) + rod((.13, .28, -.13), (.13, .28, .13), .02, 5))).rad(4).c("silver")
    if k == "light_spot":
        return spot().at(0, .45, 0)
    if k == "light_bar":
        return box(1.2, .06, .08, .01).at(0, .03, 0).c("black") + sum(cyl(.035, .012, 10).rx(90).at(-.5 + i * .143, .06, .038).c(("glow_red", "glow_green", "glow_blue", "glow_yellow")[i % 4]) for i in range(8)) + (box(.03, .08, .04).at(.5, 0, 0)).mx().c("gray")
    if k == "light_laser":
        return box(.3, .14, .22, .015).c("black") + sum(cyl(.02, .02, 8).rx(90).at(x, .07, .11).c(c) + rod((x, .07, .12), (x * 9, 1.4 + abs(x) * 2, 2.0), .008, 4).c(c) + rod((x, .07, .12), (x * 5, .5, 2.2), .008, 4).c(c) for x, c in ((-.08, "glow_green"), (.08, "glow_pink")))
    if k == "disco_ball":
        b = ico(.25, 2).c("silver")
        m = b.cif("white", lambda x, y, z: int(abs(x * 91 + y * 57 + z * 33)) % 3 == 0).cif("sky", lambda x, y, z: int(abs(x * 47 + y * 83 + z * 61)) % 6 == 0).cif("pink", lambda x, y, z: int(abs(x * 67 + y * 23 + z * 79)) % 7 == 0)
        return Obj(cyl(.07, .04, 10).at(0, .62, 0).c("black")).node("ball", m.at(0, .26, 0) + rod((0, .5, 0), (0, .63, 0), .008, 4).c("steel") + cyl(.04, .03, 8).at(0, .5, 0).c("steel"), (0, 0, 0)).anim("spin", {"ball": [(i * 1.0, (0, 90 * i, 0)) for i in range(5)]})
    if k == "dance_floor":
        g = rng(6)
        return box(4.1, .1, 4.1).c("black") + sum(box(.62, .03, .62).at(-1.65 + i * .66, .09, -1.65 + j * .66).c(("glow_pink", "glow_cyan", "glow_yellow", "glow_green", "glow_purple", "glow_blue")[int(g.integers(6))]) for i in range(6) for j in range(6))
    if k == "smoke_machine":
        return box(.4, .18, .24, .02).at(0, .03, 0).c("black") + cyl(.03, .06, 9).rz(-90).at(.2, .1, 0).c("silver") + tube([(-.1, .21, 0), (-.08, .27, 0), (.08, .27, 0), (.1, .21, 0)], .01, 5).c("gray") + sum(ico(r, 1).at(x, y, z) for r, x, y, z in ((.06, .33, .1, 0), (.09, .45, .13, .03), (.12, .62, .17, -.03), (.15, .82, .22, .03))).c("snow") + ico(.012, 0).at(-.12, .12, .125).c("glow_green") + box(.12, .08, .01).at(.04, .08, .12).c("glass_blue")
    if k == "crowd_barrier":
        return tube([(-1.0, .12, 0), (-1.0, 1.05, 0), (1.0, 1.05, 0), (1.0, .12, 0)], .02, 6, loop=True).c("silver") + (cyl(.01, .93, 5).at(0, .12, 0)).cen(13, .152).c("silver") + (rod((.7, .13, 0), (.7, 0, .3), .018, 5) + rod((.7, .13, 0), (.7, 0, -.3), .018, 5)).mx().c("silver")
    if k == "pedal":
        return box(.075, .035, .12, .004).c("orange") + (cyl(.009, .014, 8).at(.02, .035, -.035)).mx().c("black") + cyl(.009, .012, 8).at(0, .035, .035).c("silver") + ico(.004, 0).at(0, .037, 0).c("glow_red") + (cyl(.007, .012, 7).rz(-90).at(.037, .018, -.02)).mx().c("silver")
    if k == "pedalboard":
        return box(.66, .04, .3, .008).rx(5).c("black") + sum((box(.075, .035, .12, .004).c(c) + (cyl(.009, .014, 8).at(.02, .035, -.035)).mx().c("black") + cyl(.009, .012, 8).at(0, .035, .035).c("silver") + ico(.004, 0).at(0, .037, 0).c("glow_red")).at(-.26 + i * .105, .045, .02 - .04 * (i % 2)) for i, c in enumerate(("orange", "green", "blue", "yellow", "purple", "red"))) + tube([(-.24, .06, -.1), (-.1, .075, -.12), (.05, .06, -.1), (.2, .075, -.12)], .005, 4).c("charcoal")
    if k == "cable_jack":
        return tube([(math.sin(a) * (.12 + .004 * a), .012 + .0025 * a, math.cos(a) * (.12 + .004 * a)) for a in np.linspace(0, math.tau * 3, 50)], .006, 5).c("black") + (cyl(.009, .05, 8).c("silver") + cyl(.004, .03, 6).at(0, .05, 0).c("gold")).rx(80).at(.02, .06, .17)
    if k == "jukebox_classic":
        A = [(math.cos(a) * .42, 1.05 + math.sin(a) * .42) for a in np.linspace(0, math.pi, 13)]
        R = lambda s: [(.42 * s, .0)] + [(x * s, y) for x, y in A] + [(-.42 * s, 0)]
        return extrude(R(1), .5).c("wood") + tube([(x * .92, y - .02, .25) for x, y in [(.42, .1)] + A + [(-.42, .1)]], .045, 7).c("glow_orange") + tube([(x * .74, y - .06, .25) for x, y in [(.42, .1)] + A + [(-.42, .1)]], .03, 6).c("glow_pink") + box(.5, .3, .02).at(0, .85, .25).c("glass_dark") + cyl(.12, .01, 18).rx(90).at(0, 1.02, .258).c("black") + cyl(.04, .012, 12).rx(90).at(0, 1.02, .26).c("red") + box(.5, .14, .06).rx(-20).at(0, .68, .26).c("cream") + sum(box(.04, .025, .01).at(-.19 + i * .055, .74, .315).c("red") for i in range(8)) + box(.44, .45, .02).at(0, .12, .25).c("maroon") + (box(.02, .4, .03).cen(5, .09)).at(0, .15, .25).c("gold") + box(.9, .1, .54).c("wood_dark")
    if k == "walkman":
        return box(.09, .13, .032, .005).c("blue") + box(.07, .05, .033).at(0, .05, .001).c("glass_dark") + box(.09, .02, .034).at(0, .11, 0).c("silver") + sum(box(.012, .008, .008).at(-.03 + i * .017, .13, 0).c("silver") for i in range(4)) + torus(.075, .005, 16, 4, arc=180).rx(90).rz(90).at(.0, .16, -.02).c("silver") + (cyl(.025, .015, 10).rz(-90).at(.066, .16, -.02)).mx().c("orange") + tube([(.03, .13, 0), (.09, .11, .02), (.075, .14, -.02)], .002, 3).c("black")
    if k == "radio_mic_pack":
        return box(.065, .1, .025, .004).c("charcoal") + box(.035, .02, .026).at(0, .065, 0).c("glow_green") + rod((.02, .1, 0), (.02, .18, 0), .002, 4).c("black") + tube([(-.02, .1, 0), (-.06, .15, .01), (-.09, .1, .02), (-.12, .13, .02)], .002, 3).c("black") + ico(.006, 1).at(-.12, .135, .02).c("black")
    if k == "music_award":
        return box(.12, .06, .12, .006).c("black") + box(.08, .015, .002).at(0, .02, .06).c("gold") + strung("guitar_strat_red").c("gold").sc(.32).at(0, .06, 0)
    if k == "gold_record":
        return box(.5, .6, .03, .006).c("wood_dark") + box(.44, .54, .032).at(0, .03, 0).c("cream") + cyl(.16, .01, 26).rx(90).at(0, .36, .015).c("gold") + sum(torus(r, .0015, 24, 3).rx(90).at(0, .36, .0255) for r in (.08, .11, .14)).c("brass") + cyl(.05, .012, 14).rx(90).at(0, .36, .015).c("red") + box(.2, .07, .01).at(0, .08, .016).c("gold")
    if k == "led_wall":
        g = rng(5)
        return box(4, 2.25, .1).at(0, .3, 0).c("black") + sum(box(.3, .2, .02).at(-1.76 + i * .32, .38 + j * .23, .05).c(("glow_purple", "glow_pink", "glow_blue", "glow_cyan")[int((i + j * 2 + int(g.integers(2))) % 4)]) for i in range(12) for j in range(9)) + (box(.1, 2.4, .1).at(1.7, 0, -.1) + box(.12, .06, .9).at(1.7, 0, -.3)).mx().c("gray")
    if k == "stage_small":
        return box(4, .5, 3).c("charcoal") + box(4.05, .05, 3.05).at(0, .5, 0).c("plank") + sum(box(.9, .14 * (3 - i), .28).at(1.3, 0, 1.64 + i * .28) for i in range(3)).c("black") + (box(.02, .3, .02).at(0, .15, 1.51)).cen(9, .45).c("glow_purple")
    H = 5
    m = box(9, 1.0, 6).c("black") + box(9.1, .06, 6.1).at(0, 1.0, 0).c("charcoal") + sum(tr(H).rx(90).at(x, 1 + H / 2, z) for x in (-4.3, 4.3) for z in (-2.7, 2.7)) + tr(9).ry(90).at(0, 1 + H, 2.7) + tr(9).ry(90).at(0, 1 + H, -2.7) + (tr(6).at(4.3, 1 + H, 0)).mx() + box(9.4, .1, 6.6).at(0, 1.2 + H, 0).c("gray")
    m += sum(spot(c).at(x, .9 + H, 2.7) for x, c in ((-3, "glow_red"), (-1.5, "glow_yellow"), (0, "glow_blue"), (1.5, "glow_yellow"), (3, "glow_red"))) + stage("led_wall").sc(1.4).at(0, 1.06, -2.5) + (sum(box(.8, .6, .7).at(5.2, 2.8 + i * .62, 2.4) for i in range(4)).c("black") + sum(spk(.24, .36).at(5.2, 3.1 + i * .62, 2.4) for i in range(4)) + rod((5.2, 5.3, 2.4), (4.4, 6.0, 2.6), .03, 4).c("steel")).mx() + (stage("speaker_wedge").at(1.8, 1.06, 2.4)).mx() + sum(box(1.2, .2 * (5 - i), .3).at(-5.2, 0, -.6 + i * .3) for i in range(5)).c("gray")
    return m
