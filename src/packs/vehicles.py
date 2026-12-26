"""Cars, trucks, bikes, trains, aircraft, boats and heavy machines. Wheels, rotors, turrets and doors are separate parts that spin around their own pivot."""
from kit import *


def wheel(r, w, hub="lightgray", n=14):
    """Tyre with rim, axle along X, centred."""
    t = lathe([(r * .62, -w / 2), (r * .92, -w / 2), (r, -w * .3), (r, w * .3), (r * .92, w / 2), (r * .62, w / 2)], n).c("rubber")
    rim = cyl(r * .63, w * 1.04, n).at(0, -w * .52, 0).c(hub) + cyl(r * .2, w * 1.16, 6).at(0, -w * .58, 0).c("gunmetal")
    return (t + rim).rz(90)


SPIN = [(i * .25, (90 * i, 0, 0)) for i in range(5)]


def wheels(o, r, w, x, zs, hub="lightgray", drive=True):
    tr = {}
    for i, z in enumerate(zs):
        tag = "f" if i == 0 else "b" if i == len(zs) - 1 else f"m{i}"
        for s, side in ((1, "l"), (-1, "r")):
            n = f"wheel_{tag}{side}"
            o.node(n, wheel(r, w, hub).at(s * x, r, z), (s * x, r, z))
            tr[n] = SPIN
    return o.anim("drive", tr) if drive else o


def lights(x, y, z, zb, w=.28, h=.14):
    return (box(w, h, .06, .01).at(x, y, z).c("glow_white") + box(w, h, .06, .01).at(x, y, zb).c("glow_red")).mx()


def arches(x, zs, r, w=.1):
    return sum(extrude(arc2(r * 1.22, 0, 180, 8) + arc2(r * 1.06, 180, 0, 8), w).ry(90).at(x, r, z) for z in zs).mx().c("charcoal")


def cabin(rows, body, glass="glass_dark", inset=.03):
    """Glasshouse: slices (z, y0, y1, w bottom, w top) with coloured roof."""
    top = max(r[2] for r in rows)
    return sect(rows, .12).c(glass).cif(body, lambda x, y, z: y > top - .035)


def carbody(L, W, base, hood, c, nose=.12, tail=.1, belt=None):
    return sect([(-L / 2, base + .12, hood - tail, W * .9), (-L / 2 + .12, base, hood, W), (L * .2, base, hood, W), (L / 2 - .25, base, hood - nose, W * .97), (L / 2, base + .1, hood - nose - .12, W * .86)], .14).c(c)


CARS = {
    "sedan": dict(c="blue"), "sedan_red": dict(c="red"), "sedan_white": dict(c="white"), "taxi": dict(c="yellow", kind="taxi"), "police": dict(c="white", kind="police"),
    "hatchback": dict(c="orange", L=3.7, cab=(-1.75, -1.2, .35, 1.0)), "suv": dict(c="pine", L=4.6, h=.35, cab=(-2.2, -1.9, .4, 1.1)), "wagon": dict(c="teal", L=4.6, cab=(-2.2, -1.9, .3, 1.0)),
    "sports": dict(c="red", L=4.3, low=1, cab=(-1.3, -.5, .15, 1.0)), "sports_yellow": dict(c="yellow", L=4.3, low=1, cab=(-1.3, -.5, .15, 1.0)), "muscle": dict(c="purple", L=4.8, cab=(-1.5, -.8, .1, .7), stripe="white"), "wreck": dict(c="rust", kind="wreck"),
    "coupe_pink": dict(c="hotpink", L=4.0, cab=(-1.4, -.7, .3, 1.0)), "sedan_gray": dict(c="gray"),
}


@model("vehicle car road city", v=CARS, limit=5000)
def car(c, L=4.4, h=0, low=0, cab=(-1.5, -.9, .4, 1.05), kind=None, stripe=None):
    W, r = 1.8, .33 + h * .2
    base, hood = .26 + h * .4, (.72 if low else .86) + h
    roof_y = (1.16 if low else 1.42) + h * 1.2
    b = carbody(L, W, base, hood, c)
    b += cabin([(cab[0], hood - .05, hood, W * .88, W * .8), (cab[1], hood - .05, roof_y, W * .88, W * .68), (cab[2], hood - .05, roof_y, W * .88, W * .68), (cab[3], hood - .05, hood - .02, W * .88, W * .8)], c)
    zf, zb = L / 2 - .8, -L / 2 + .78
    b += lights(W * .33, hood - .3, L / 2 - .03, -L / 2 + .03) + box(W * .5, .14, .06).at(0, base + .16, L / 2 - .02).c("black") + (box(W * .92, .13, .16, .03).at(0, base + .02, L / 2 - .02) + box(W * .92, .13, .16, .03).at(0, base + .02, -L / 2 + .04)).c("charcoal" if not low else c)
    b += arches(W / 2 - .02, (zf, zb), r) + box(.1, .1, .16, .02).at(W / 2 + .06, hood + .02, cab[3] - .25).mx().c(c) + box(.02, .04, .16).at(W / 2, hood - .16, -.25).mx().c("chrome") + box(.4, .1, .03).at(0, hood - .42, -L / 2 - .01).c("white")
    if low:
        b += box(W * .9, .04, .28).at(0, hood + .2, -L / 2 + .2).c(c) + box(.05, .22, .1).at(.55, hood, -L / 2 + .22).mx().c("black") + cyl(.05, .1, 7).rx(-90).at(.4, base + .04, -L / 2).mx().c("chrome")
    if stripe:
        b += box(.18, .02, L * .3).at(.16, hood - .02, L * .27).rx(1.5).mx().c(stripe) + box(.5, .1, .5, .03).at(0, hood - .03, L * .28).c("black")
    if kind == "taxi":
        b += box(.6, .16, .22, .02).at(0, roof_y, -.3).c("glow_white") + sum(box(.02, .1, .1).at(W / 2 + .005, hood - .3 + (i % 2) * .1, -1.0 + i * .1) for i in range(20)).mx().c("black")
    if kind == "police":
        b += box(.5, .12, .22, .03).at(.27, roof_y, -.25).c("glow_blue") + box(.5, .12, .22, .03).at(-.27, roof_y, -.25).c("glow_red") + box(.02, .42, 1.5).at(W / 2 + .003, base + .1, -.25).mx().c("black") + (box(.05, .3, .05).at(.4, base + .05, L / 2 + .06).mx() + box(1, .05, .05).at(0, base + .3, L / 2 + .06)).c("gunmetal")
    if kind == "wreck":
        b = b.jit(.05, 4).cif("charcoal", lambda x, y, z: z > 1.2 and y > .6)
        return b + (wheel(r, .22, "rust").at(.8, r, zb) + wheel(r, .22, "rust").rz(80).at(-1.3, .12, 1.2) + box(.5, .3, .5).at(.8, 0, zf).c("concrete"))
    return wheels(Obj(b), r, .22, W / 2 - .1, (zf, zb))


@model("vehicle truck road city", v={"pickup": dict(k=0, c="red"), "pickup_old": dict(k=0, c="teal"), "van": dict(k=1, c="white"), "delivery": dict(k=2, c="wood"), "ambulance": dict(k=3, c="white"), "fire": dict(k=4, c="red"), "garbage": dict(k=5, c="green"), "dump": dict(k=6, c="yellow"), "semi": dict(k=7, c="blue"), "tanker": dict(k=8, c="orange"), "icecream": dict(k=9, c="pink"), "military": dict(k=10, c="olive"), "monster": dict(k=11, c="purple"), "camper": dict(k=12, c="cream"), "tow": dict(k=13, c="orange")}, limit=6000)
def truck(k, c):
    if k in (0, 11, 13):
        lift = .95 if k == 11 else .1
        r = .75 if k == 11 else .38
        b = sect([(-2.4, .4, .95, 1.8), (.0, .35, .98, 1.86), (2.0, .35, .92, 1.8), (2.4, .45, .78, 1.65)], .1).c(c) + cabin([(-.45, .93, .97, 1.6, 1.5), (-.35, .93, 1.6, 1.6, 1.35), (.55, .93, 1.6, 1.6, 1.35), (1.05, .93, .95, 1.6, 1.5)], c)
        b += box(1.5, .02, 1.75).at(0, .97, -1.45).c("charcoal") + (box(.12, .32, 1.95).at(.86, .93, -1.42).mx() + box(1.84, .32, .1).at(0, .93, -2.38)).c(c) + lights(.66, .62, 2.36, -2.42) + box(1.0, .2, .06).at(0, .58, 2.38).c("chrome") + box(1.8, .16, .16, .03).at(0, .32, 2.42).c("chrome")
        if k == 11:
            b += box(.2, .12, .2).at(.45, 1.62, .1).mx().at(0, 0, 0).c("glow_yellow") + (extrude([(0, 0), (1.3, .1), (.8, .22), (.5, .16), (.3, .3)], .03).ry(-90).at(.92, .5, -.6).mx()).c("glow_orange")
        if k == 13:
            b += (beam((0, 1, -.9), (0, 2.1, -2.6), .16)).c("gunmetal") + rod((0, 2.1, -2.6), (0, 1.1, -2.75), .02, 4).c("black") + torus(.09, .025, 8, 4, 260).rx(90).at(0, 1.0, -2.75).c("steel") + box(1.0, .12, .2).at(0, 1.6, .1).c("glow_yellow")
        return wheels(Obj(b.at(0, lift, 0)), r, .55 if k == 11 else .26, 1.05 if k == 11 else .8, (1.5, -1.45))
    if k in (1, 2, 3, 9, 12):
        h = {1: 2.0, 2: 2.5, 3: 2.3, 9: 2.3, 12: 2.5}[k]
        b = sect([(1.0, .35, h - .1, 1.9, 1.7), (1.55, .35, 1.75, 1.88, 1.6), (2.15, .35, 1.12, 1.84, 1.7), (2.5, .42, .85, 1.7)], .08).c(c if k != 12 else "white") + box(2.0, h - .35, 3.6, .06).at(0, .35, -.8).c(c)
        b += sect([(1.42, 1.18, h - .28, 1.7, 1.52), (1.63, 1.18, 1.72, 1.7, 1.5), (2.12, 1.14, 1.16, 1.66, 1.6)], .02).at(0, .015, .035).c("glass_dark") + box(.02, .5, .6).at(.95, 1.15, 1.15).mx().c("glass_dark") + lights(.66, .62, 2.46, -2.62) + box(1.7, .18, .16, .03).at(0, .32, 2.48).c("charcoal") + box(1.8, .05, .04).at(0, .4, -2.62).c("charcoal") + box(.03, h - .6, .03).at(0, .45, -2.61).c("darkgray")
        if k == 2:
            b += box(2.02, .3, 2.6).at(0, 1.2, -.9).c("amber")
        if k == 3:
            b += box(2.03, .22, 3.62).at(0, 1.0, -.8).c("red") + (box(.04, .6, .18).at(1.0, 1.45, -.8) + box(.04, .18, .6).at(1.0, 1.66, -.8)).mx().c("red") + box(.6, .16, .24, .02).at(.4, h, .8).c("glow_red") + box(.6, .16, .24, .02).at(-.4, h, .8).c("glow_blue")
        if k == 9:
            b += box(.05, .8, 1.5).at(1.0, 1.2, -.6).c("charcoal") + extrude([(0, 0), (.7, -.2), (.7, -.12), (0, .08)], 1.7).at(1.0, 2.05, -.6).c("white") + (cone(.28, .8, 9).rx(180).at(0, .8, 0).c("bread") + ico(.33, 1).at(0, .95, 0).c("frosting") + ico(.08, 1).at(0, 1.3, 0).c("red")).at(0, h - .1, .4) + box(2.03, .12, 3.62).at(0, .9, -.8).c("white")
        if k == 12:
            b += box(2.03, .16, 3.62).at(0, 1.1, -.8).c("orange") + box(2.03, .1, 3.62).at(0, .95, -.8).c("wood") + box(2.03, .55, .9).at(0, 1.4, -1.5).c("glass_blue") + box(1.9, .5, 1.1, .1).at(0, 2.3, 1.1).c("cream") + box(.7, .1, .7).at(0, h, -1).c("lightgray")
        return wheels(Obj(b), .38, .26, .85, (1.65, -1.6))
    cabz = 2.6
    cb = box(2.3, 2.0, 1.7, .1, (.97, .9)).at(0, .8, cabz).c(c) + box(2.0, .75, .1).rx(-3).at(0, 1.85, cabz + .8).c("glass_dark") + box(2.32, .65, .8).at(0, 1.85, cabz + .15).c("glass_dark") + lights(.85, 1.1, cabz + .84, -3.9) + box(1.3, .5, .08).at(0, 1.0, cabz + .84).c("charcoal") + box(2.3, .3, .25, .04).at(0, .55, cabz + .85).c("chrome") + box(1.0, .25, 7).at(0, .6, -.4).c("charcoal")
    zs = (2.6, -1.9, -2.95)
    if k == 4:
        o = Obj(cb + box(2.35, 1.6, 5.2, .04).at(0, .85, -1.2).c("red") + box(2.4, .16, 5.25).at(0, 1.2, -1.2).c("white") + box(2.38, .9, .9).cen(3, 0, 0, 1.3).at(0, 1.45, -1.3).c("lightgray") + box(.8, .2, .3).at(.6, 2.82, 2.6).c("glow_red") + box(.8, .2, .3).at(-.6, 2.82, 2.6).c("glow_blue") + cyl(.5, .4, 10).at(0, 2.45, -2.6).c("gunmetal"))
        lad = (box(.08, .12, 5.6).at(.36, 0, 0).mx() + box(.7, .05, .05).at(0, .04, 0).cen(14, 0, 0, .4)).at(0, 2.95, .1).c("chrome")
        return wheels(o.node("ladder", lad, (0, 2.9, -2.6)), .5, .32, 1.02, zs)
    if k == 5:
        b = cb + extrude([(1.5, .9), (-3.2, .9), (-3.9, 1.7), (-3.3, 3.2), (1.5, 3.2)], 2.35, .05).ry(-90).c(c) + box(2.0, 1.3, .3).at(0, 1.1, -3.75).c("charcoal") + sum(box(2.42, 2.2, .1).at(0, .95, z) for z in (-2.2, -1, .2, 1.3)).c("pine")
        return wheels(Obj(b), .5, .32, 1.02, zs)
    if k == 6:
        bed = loft([[(-w, y, a), (w, y, a), (w, y, z), (-w, y, z)] for y, w, a, z in ((.95, .9, -3.6, 1.4), (2.6, 1.25, -4.1, 1.6), (2.6, 1.15, -4.0, 1.5), (1.05, .8, -3.5, 1.3))], cap=False, loop=True).c(c) + box(2.2, .1, 1.2).at(0, 2.7, 2.2).c(c) + ico(1, 1).sc(1.0, .55, 2.2).at(0, 2.0, -1.2).c("dirt")
        return wheels(Obj(cb).node("bed", bed, (0, .95, -3.4)).anim("dump", {"bed": [(0, (0, 0, 0)), (2, (-48, 0, 0)), (3, (-48, 0, 0)), (5, (0, 0, 0))]}), .55, .36, 1.02, zs)
    if k == 7:
        b = cb.at(0, 0, 3.2) + (cyl(.1, 2.6, 8).at(1.05, .9, 4.6).mx()).c("chrome") + box(2.45, 2.9, 10.5, .03).at(0, 1.15, -1.6).c("white") + box(2.48, .5, 10.5).at(0, 1.6, -1.6).c(c) + box(1, .25, 9).at(0, .7, -2).c("charcoal") + box(2.3, .9, 1.2, .2).at(0, 2.75, 5.6).c(c) + (box(.3, .14, .06).at(.9, .95, -6.86)).mx().c("glow_red")
        return wheels(Obj(b), .5, .32, 1.02, (5.9, 2.6, 1.5, -5, -6.1))
    if k == 8:
        b = cb + cyl(1.15, 5.4, 14).rx(90).sc(1, .85, 1).at(0, 1.95, -3.8).c("chrome") + box(.7, .15, 4.6).at(0, 2.9, -1.1).c("gunmetal") + pipe(1.17, 1.1, .16, 14).rx(90).sc(1, .85, 1).at(0, 1.95, -3.6).rep(4, 0, 0, 1.6).c(c)
        return wheels(Obj(b), .5, .32, 1.02, zs)
    b = cb + box(2.4, .5, 5.0).at(0, .95, -1.3).c(c) + extrude([(-1.18, 0), (1.18, 0)] + arc2(1.18, 0, 180, 8, 0, .7, .65), 4.9).at(0, 1.45, -1.3).c("moss") + extrude(star(5, .3, .12), .05).ry(90).at(1.16, 1.2, 2.6).mx().c("white")
    return wheels(Obj(b), .6, .36, 1.02, zs)


@model("vehicle bus road city", v={"city": dict(c="red", k=0), "school": dict(c="amber", k=1), "double": dict(c="red", k=2), "tram": dict(c="green", k=3)}, limit=5000)
def bus(c, k):
    h = 4.3 if k == 2 else 2.9
    b = box(2.5, h - .4, 9.4, .12).at(0, .4, 0).c(c) + box(2.54, .85, 8.6).at(0, 1.45, -.1).c("glass_dark") + sum(box(2.56, .9, .1).at(0, 1.43, -4 + i * 1.33) for i in range(7)).c(c) + box(2.2, 1.1, .1).at(0, 1.3, 4.68).c("glass_dark") + lights(.9, .75, 4.7, -4.7) + box(1.6, .3, .1).at(0, 2.5, 4.7).c("glow_orange") + box(2.52, .12, 9.42).at(0, .8, 0).c("white" if k != 1 else "black")
    if k == 2:
        b += box(2.54, .85, 8.9).at(0, 3.0, 0).c("glass_dark") + sum(box(2.56, .9, .1).at(0, 2.98, -4 + i * 1.33) for i in range(7)).c(c)
    if k == 1:
        b += sect([(4.6, .45, 1.45, 2.2), (5.6, .5, 1.3, 2.0), (5.9, .6, 1.1, 1.8)], .1).c(c) + lights(.8, .85, 5.88, -4.7) + extrude(ngon(8, .28), .05).ry(90).at(1.3, 1.1, 1.5).c("red") + box(2.3, .3, .3).at(0, 2.85, 4.4).c("glow_red")
    if k == 3:
        return Obj(b + (beam((0, 2.9, 0), (0, 3.7, -.7), .06) + beam((0, 3.7, -.7), (0, 4.3, 0), .06) + box(1.6, .06, .1).at(0, 4.3, 0)).c("gunmetal") + (box(2.3, .4, 2).at(0, .1, 2.8).mz() + cyl(.3, .1, 10).rz(90).at(.75, .3, 2.3).mx().mz()).c("charcoal"))
    return wheels(Obj(b), .48, .3, 1.12, (3.1, -2.9))


@model("vehicle bike motorcycle", v={"sport": dict(k=0, c="red"), "cruiser": dict(k=1, c="black"), "dirt": dict(k=2, c="lime"), "scooter": dict(k=3, c="mint")}, limit=4000)
def motorcycle(k, c):
    r = {3: .22, 2: .33}.get(k, .32)
    L = {0: .7, 1: .85, 2: .7, 3: .62}[k]
    o = Obj()
    if k == 3:
        o.body = sect([(-.75, .35, .72, .3), (-.3, .25, .74, .36), (-.1, .25, .4, .3)], .2).c(c) + box(.32, .06, .5, .02).at(0, .24, .12).c("charcoal") + loft([[(-.18, y, z), (.18, y, z), (.14, y, z + .06), (-.14, y, z + .06)] for y, z in ((.26, .3), (.95, .42))]).c(c) + box(.3, .08, .6, .03).at(0, .74, -.42).c("wood_dark")
    else:
        o.body = box(.24, .32, .36, .03).at(0, .32, .03).c("gunmetal") + sect([(-.1, .68, .8, .16), (.12, .66, .94, .3), (.38, .7, .9, .2)], .3).c(c) + sect([(-.75, .8 if k != 1 else .62, .86 if k != 1 else .7, .14), (-.35, .68 if k != 1 else .55, .8 if k != 1 else .68, .26), (-.05, .68, .78, .2)], .2).c("black") + beam((.08, .36, -.05), (.08, r, -L), .05).mx().c("darkgray") + tube([(.14, .4, .15), (.16, .22, .05), (.16, .24, -.4), (.17, .34, -.85)], [.03, .035, .045, .05], 7).c("chrome")
    if k == 0:
        o.body += sect([(.28, .55, .98, .3), (.55, .62, .98, .26), (.8, .7, .8, .1)], .2).c(c) + extrude([(.3, .96), (.62, .96), (.35, 1.14)], .2).ry(-90).c("glass_dark") + sect([(-.95, .92, .96, .06), (-.45, .72, .86, .2)], .2).c(c)
    fk = beam((.09, r, L), (.08, .95, L - .3), .04).mx().c("chrome") + (rod((-.34, 1.0 if k != 1 else 1.1, L - .42), (.34, 1.0 if k != 1 else 1.1, L - .42), .018, 6)).c("black") + (ico(.08, 1).at(0, .88, L - .18)).c("glow_white") + sect([(L - .25, r * 2 + .0, r * 2 + .03, .12), (L, r * 2 + .05, r * 2 + .08, .13), (L + .2, r * 2 - .03, r * 2, .1)], .1).at(0, .02 if k != 2 else .14, 0).c(c) + box(.07, .05, .03).at(.36, 1.1, L - .42).mx().c("black")
    wh = lambda z: (torus(r - .06, .06, 16, 6).rz(90).c("rubber") + pipe(r - .1, r - .14, .05, 14).at(0, -.025, 0).rz(90).c("chrome") + cyl(.05, .12, 8).at(0, -.06, 0).rz(90).c("chrome") + box(.02, .018, r * 1.7).rz(0).rad(3).rz(90).c("chrome")).at(0, r, z)
    return o.node("steer", fk, (0, .95, L - .3)).node("wheel_f", wh(L), (0, r, L), "steer").node("wheel_b", wh(-L), (0, r, -L)).anim("drive", {"wheel_f": SPIN, "wheel_b": SPIN})


@model("vehicle bike", v={"road": dict(c="red"), "kids": dict(c="hotpink", s=.65), "blue": dict(c="blue")}, limit=4000)
def bicycle(c, s=1):
    r = .33
    a, b, hd, seat = (0, r, -.5), (0, .3, 0), (0, .85, .4), (0, .82, -.18)
    f = sum(rod(p, q, .02, 6) for p, q in ((b, seat), (b, hd), (seat, (0, .8, .39)), (b, a), (a, (0, .75, -.16)))).c(c) + rod((0, .8, -.17), (0, .95, -.2), .014, 5).c("steel") + sect([(-.36, .95, 1.0, .16), (-.2, .95, .99, .1), (-.06, .94, .97, .04)], .2).c("black")
    st = rod((0, r, .55), (0, .9, .39), .018, 6).c(c) + rod((0, .9, .39), (0, .98, .37), .013, 5).c("steel") + rod((-.25, 1.0, .33), (.25, 1.0, .33), .014, 6).c("black")
    wh = lambda z: (torus(r - .015, .016, 20, 5).c("rubber") + sum(rod((0, 0, 0), (0, 0, r - .02), .004, 3).ry(i * 45) for i in range(8)).c("silver") + cyl(.03, .08, 7).at(0, -.04, 0).c("steel")).rz(90).at(0, r, z)
    pd = (cyl(.09, .015, 12).rz(90) + box(.02, .17, .02).at(.05, 0, 0) + box(.02, .17, .02).at(-.05, -.17, 0)).at(0, .3, 0).c("steel") + (box(.09, .02, .07).at(.1, .46, 0) + box(.09, .02, .07).at(-.1, .13, 0)).c("black")
    o = Obj(f).node("steer", st, (0, .9, .39)).node("wheel_f", wh(.55), (0, r, .55), "steer").node("wheel_b", wh(-.5), (0, r, -.5)).node("pedals", pd, (0, .3, 0)).anim("ride", {"wheel_f": SPIN, "wheel_b": SPIN, "pedals": [(i * .3, (90 * i, 0, 0)) for i in range(5)]})
    if s != 1:
        q = Obj(o.body.sc(s))
        q.nodes = [(n, m.sc(s), tuple(x * s for x in p), pa) for n, m, p, pa in o.nodes]
        q.anims = o.anims
        return q
    return o


@model("vehicle race car racing", v={"formula": dict(k=0, c="red"), "formula_blue": dict(k=0, c="blue"), "kart": dict(k=1, c="green"), "kart_red": dict(k=1, c="red"), "buggy": dict(k=2, c="orange"), "hotrod": dict(k=3, c="black"), "rally": dict(k=4, c="sky")}, limit=5000)
def racer(k, c):
    if k == 0:
        b = sect([(-2.0, .2, .6, .5), (-1.0, .12, .85, .7, .4), (-.2, .12, .62, .8), (.6, .14, .55, .6), (2.3, .16, .3, .25)], .2).c(c) + box(.55, .4, 1.6, .08).at(.6, .12, -.7).mx().c(c) + ico(.17, 1).at(0, .72, -.05).c("yellow") + box(.5, .04, .7).at(0, .6, -.05).c("black") + torus(.25, .025, 10, 5, 180).ry(90).rx(-90).ry(90).at(0, .78, .0).c("gunmetal")
        b += box(1.9, .04, .4).at(0, .14, 2.3).c("white") + box(.04, .2, .45).at(.95, .12, 2.3).mx().c(c) + box(1.2, .05, .35).at(0, .95, -2.15).c("white") + box(.04, .5, .45).at(.6, .55, -2.15).mx().c(c) + (rod((.3, .3, 1.5), (.75, .33, 1.5), .02, 4) + rod((.3, .3, -1.6), (.72, .35, -1.6), .025, 4)).mx().c("black") + extrude(ngon(12, .16), .02).ry(90).at(.88, .32, -.7).mx().c("white")
        return wheels(Obj(b), .33, .36, .85, (1.5, -1.6))
    if k == 1:
        b = box(.9, .06, 1.4, .02).at(0, .1, 0).c("gunmetal") + box(.5, .1, .45, .03).at(0, .16, -.3).c("black") + box(.5, .5, .1, .03).rx(-12).at(0, .2, -.52).c("black") + sect([(.55, .1, .3, 1.0), (.75, .08, .3, .8), (.95, .1, .16, .5)], .2).c(c) + box(.18, .16, .8, .04).at(.5, .1, 0).mx().c(c) + rod((0, .25, .5), (0, .52, .2), .02, 5).c("gray") + torus(.12, .018, 12, 5).rx(60).at(0, .54, .18).c("black") + box(.3, .24, .25, .02).at(.25, .16, -.65).c("gray") + cyl(.09, .015, 10).rx(90).at(0, .27, .82).c("white")
        return wheels(Obj(b), .15, .16, .55, (.55, -.55), "yellow")
    if k == 2:
        cage = tube([(.55, .5, 1.0), (.5, 1.4, .3), (.5, 1.45, -.6), (.55, .6, -1.3)], .035, 6).mx() + sum(rod((-.5, y, z), (.5, y, z), .03, 5) for y, z in ((1.4, .3), (1.45, -.6), (.6, -1.3)))
        b = cage.c("gunmetal") + sect([(-1.2, .4, .6, .8), (.4, .35, .65, 1.0), (1.4, .45, .7, .6), (1.7, .5, .6, .4)], .15).c(c) + (box(.4, .1, .4, .03) + box(.4, .55, .1, .03).at(0, 0, -.2)).at(.24, .62, -.3).mx().c("black") + box(.6, .4, .5, .03).at(0, .55, -1.2).c("gray") + ico(.1, 1).at(.3, 1.5, .3).mx().c("glow_yellow") + box(.1, .1, 1).at(0, .4, 1.4).c("gunmetal")
        return wheels(Obj(b), .42, .34, .9, (1.35, -1.2), "yellow")
    if k == 3:
        b = sect([(-1.7, .4, .9, 1.2), (-.2, .35, 1.0, 1.3), (.0, .35, .85, 1.0), (1.6, .4, .8, .7)], .15).c(c) + cabin([(-1.3, .9, 1.0, 1.15, 1.0), (-1.05, .9, 1.45, 1.15, .95), (-.35, .9, 1.45, 1.15, .95), (-.1, .9, 1.0, 1.15, 1.0)], c) + box(.55, .3, .7, .03).at(0, .85, .8).c("chrome") + cyl(.12, .22, 9, .16).at(0, 1.15, .6).rep(2, 0, 0, .38).c("chrome") + tube([(.3, .7, .9), (.6, .6, .8), (.65, .4, 0), (.65, .4, -1.2)], .055, 7).mx().c("chrome") + (extrude([(0, 0), (1.0, -.05), (1.0, .05), (.4, .16), (0, .12)], .03).ry(90).at(.36, .55, 1.55).mx()).c("glow_orange") + box(.6, .5, .06).at(0, .4, 1.62).c("chrome") + ico(.1, 1).at(.4, .8, 1.6).mx().c("glow_white")
        return wheels(Obj(b), .42, .34, .82, (1.25, -1.2), "red")
    o = car(c, 4.1, .08, 0, (-1.6, -1.0, .35, 1.0))
    o.body += (box(1.6, .05, .35).at(0, 1.55, -1.75) + box(.05, .4, .3).at(.7, 1.2, -1.75).mx()).c("white") + box(.5, .3, .02).at(0, 0, 0).at(0, .55, 0).ry(90).at(.92, 0, -.1).mx().c("white") + (cyl(.1, .08, 10).rx(90).at(.18, .55, 2.05) + cyl(.1, .08, 10).rx(90).at(.45, .55, 2.0)).mx().c("glow_yellow")
    return o


@model("vehicle heavy machine farm construction", v={"tractor": dict(k=0, c="green"), "tractor_red": dict(k=0, c="red"), "bulldozer": dict(k=1, c="yellow"), "excavator": dict(k=2, c="amber"), "forklift": dict(k=3, c="orange"), "roller": dict(k=4, c="yellow"), "harvester": dict(k=5, c="red"), "mower": dict(k=6, c="lime")}, limit=6000)
def machine(k, c):
    track = lambda L, r, w, x: extrude(arc2(r, 90, 270, 6, -L / 2, r) + arc2(r, -90, 90, 6, L / 2, r), w).ry(90).at(x, 0, 0).c("charcoal") + sum(cyl(r * .6, w * 1.06, 9).at(0, -w * .53, 0).rz(90).at(x, r, -L / 2 + L * i / 3) for i in range(4)).c("gray") + box(w * 1.04, .05, .12).cen(int(L / .24), 0, 0, .24).at(x, 2 * r - .01, 0).c("black")
    cab = lambda w, h, d: box(w, h, d, .03).c("glass_dark") + box(w + .15, .08, d + .2, .02).at(0, h, 0).c(c) + box(.08, h, .08).at(w / 2, 0, d / 2).mx().mz().c(c)
    if k == 0:
        b = sect([(.1, .75, 1.45, .7), (1.7, .75, 1.35, .62), (1.9, .85, 1.25, .5)], .12).c(c) + box(.5, .5, 2.4).at(0, .5, .4).c("charcoal") + cab(1.2, 1.2, 1.1).at(0, 1.25, -.55) + box(.35, .12, 1.3, .04).at(.85, 1.42, -.7).mx().c(c) + cyl(.045, .8, 7).at(.2, 1.4, 1.2).c("black") + ico(.08, 1).at(.22, 1.1, 1.9).mx().c("glow_white") + box(.5, .5, .06).at(0, .85, 1.9).c("black")
        o = Obj(b)
        for s, n in ((1, "l"), (-1, "r")):
            o.node(f"wheel_f{n}", wheel(.42, .28, "yellow").at(s * .62, .42, 1.35), (s * .62, .42, 1.35)).node(f"wheel_b{n}", wheel(.78, .42, "yellow", 18).at(s * .85, .78, -.7), (s * .85, .78, -.7))
        return o.anim("drive", {n[0]: SPIN for n in o.nodes})
    if k == 1:
        b = track(2.6, .42, .5, .95) + track(2.6, .42, .5, -.95) + box(1.3, .7, 2.6, .05).at(0, .5, 0).c(c) + box(1.1, .6, 1.2, .05).at(0, 1.2, .7).c(c) + cab(1.3, 1.1, 1.1).at(0, 1.2, -.55) + cyl(.06, .7, 7).at(.35, 1.75, .8).c("black")
        return Obj(b).node("blade", extrude([(0, 0), (.14, .1), (.02, .6), (.16, 1.2), (.04, 1.2), (-.12, .6), (-.02, 0)], 3.0).ry(-90).at(0, .05, 2.2).c("steel") + beam((1.25, .4, 0), (1.25, .45, 2.15), .12).mx().c(c), (0, .4, 0)).anim("lift", {"blade": [(0, (0, 0, 0)), (1, (-22, 0, 0)), (2, (0, 0, 0))]})
    if k == 2:
        o = Obj(track(2.8, .4, .5, 1.0) + track(2.8, .4, .5, -1.0) + box(1.6, .3, 1.6).at(0, .45, 0).c("gunmetal") + cyl(.6, .2, 12).at(0, .7, 0).c("gunmetal"))
        o.node("body", box(2.2, .5, 2.4, .05).at(0, .9, -.3).c(c) + box(2.2, .7, .9, .1).at(0, 1.3, -1.2).c(c) + cab(.95, 1.3, 1.2).at(-.6, 1.35, .3), (0, .9, 0))
        o.node("boom", tube([(.35, 1.4, .8), (.35, 3.2, 1.8), (.35, 3.6, 3.2)], [.2, .24, .16], 4).c(c), (.35, 1.4, .8), "body")
        o.node("arm", beam((.35, 3.75, 3.0), (.35, 1.6, 4.0), .24, .3).c(c) + rod((.35, 3.6, 2.3), (.35, 3.9, 3.1), .06, 6).c("chrome"), (.35, 3.6, 3.2), "boom")
        o.node("bucket", extrude([(0, .3), (.5, .2), (.55, -.35), (.1, -.6), (-.25, -.5), (.2, -.2), (.1, .0)], .8).ry(-90).at(.35, 1.5, 3.8).c("gunmetal") + cone(.06, .2, 4).rx(200).cen(4, .22).at(.35, 1.0, 3.6).c("steel"), (.35, 1.6, 4.0), "arm")
        return o.anim("dig", {"body": [(0, (0, 0, 0)), (4, (0, 0, 0)), (5.5, (0, 80, 0)), (7, (0, 80, 0)), (8.5, (0, 0, 0))], "boom": [(0, (0, 0, 0)), (1.5, (18, 0, 0)), (3.5, (-8, 0, 0)), (8.5, (0, 0, 0))], "arm": [(0, (0, 0, 0)), (1.5, (-20, 0, 0)), (3, (25, 0, 0)), (8.5, (0, 0, 0))], "bucket": [(0, (0, 0, 0)), (1.5, (-20, 0, 0)), (3, (50, 0, 0)), (5.5, (50, 0, 0)), (6.5, (-30, 0, 0)), (8.5, (0, 0, 0))]})
    if k == 3:
        b = box(1.1, .6, 1.6, .06).at(0, .25, -.2).c(c) + box(1.1, .5, .6, .08).at(0, .8, -.8).c(c) + (box(.07, 1.3, .07).at(.5, .8, .5).mx() + box(.07, 1.2, .07).at(.5, .9, -.7).mx()).c("black") + box(1.15, .06, 1.35).at(0, 2.1, -.1).c("black") + box(.5, .12, .5, .03).at(0, .88, -.3).c("black") + box(.5, .45, .1, .03).at(0, .95, -.55).c("black") + (box(.1, 2.3, .12).at(.32, .1, .78)).mx().c("gunmetal")
        return wheels(Obj(b).node("forks", (box(.12, .05, 1.1).at(.28, .08, 1.45).mx() + box(.9, .5, .06).at(0, .08, .9)).c("steel"), (0, .1, .9)).anim("lift", {"forks": [(0, (0, 0, 0), (0, 0, 0)), (1.5, (0, 0, 0), (0, 1.7, 0)), (3, (0, 0, 0), (0, 0, 0))]}), .28, .2, .5, (.4, -.75), drive=False)
    if k == 4:
        b = box(1.4, .6, 1.7, .06).at(0, .8, -.9).c(c) + cab(1.2, 1.1, 1.0).at(0, 1.4, -.6) + (beam((.95, .7, -.2), (.95, .65, 1.4), .14).mx() + box(2.0, .14, .14).at(0, .65, -.1)).c(c)
        o = Obj(b).node("drum", (cyl(.65, 1.7, 18).at(0, -.85, 0).c("gunmetal")).rz(90).at(0, .65, 1.4), (0, .65, 1.4))
        for s, n in ((1, "l"), (-1, "r")):
            o.node(f"wheel_{n}", wheel(.6, .45, "yellow").at(s * .8, .6, -1.1), (s * .8, .6, -1.1))
        return o.anim("drive", {n[0]: SPIN for n in o.nodes})
    if k == 5:
        b = box(2.2, 1.8, 3.6, .1).at(0, 1.0, -.8).c(c) + cab(1.5, 1.3, 1.2).at(0, 1.9, 1.5) + box(1.9, .5, 1.8, .05, 1.1).at(0, 2.8, -1).c(c) + tube([(1.1, 2.4, -1), (1.3, 3.4, -1), (3.0, 3.5, -1)], .16, 8).c("yellow") + beam((0, 1.0, 1.8), (0, .5, 2.9), 1.0, .4).c(c) + box(4.4, .7, .5, .04).at(0, .2, 2.9).c(c)
        o = Obj(b).node("reel", (cyl(.08, 4.2, 6).at(0, -2.1, 0) + box(.05, 4.2, .1).at(0, -2.1, .5).rad(6) + pipe(.53, .47, .05, 12).at(0, -2.1, 0) + pipe(.53, .47, .05, 12).at(0, 2.05, 0)).rz(90).at(0, .85, 3.5).c("yellow"), (0, .85, 3.5)).anim("harvest", {"reel": SPIN})
        for s, n in ((1, "l"), (-1, "r")):
            o.node(f"wheel_f{n}", wheel(.8, .5, "yellow").at(s * 1.3, .8, .8), (s * 1.3, .8, .8)).node(f"wheel_b{n}", wheel(.5, .3, "yellow").at(s * 1.0, .5, -2.1), (s * 1.0, .5, -2.1))
        return o
    b = sect([(.2, .3, .75, .55), (.8, .3, .7, .5), (.95, .35, .6, .4)], .15).c(c) + box(.4, .1, .4, .03).at(0, .62, -.35).c("black") + box(.4, .35, .08, .03).at(0, .7, -.55).c("black") + box(.6, .3, .7, .05).at(0, .3, -.4).c(c) + box(1.2, .16, .7, .05).at(0, .12, .1).c("charcoal") + torus(.14, .015, 10, 5).rx(50).at(0, .92, .1).c("black") + rod((0, .7, .25), (0, .92, .1), .02, 5).c("black")
    o = Obj(b)
    for s, n in ((1, "l"), (-1, "r")):
        o.node(f"wheel_f{n}", wheel(.18, .14).at(s * .38, .18, .75), (s * .38, .18, .75)).node(f"wheel_b{n}", wheel(.27, .2).at(s * .42, .27, -.5), (s * .42, .27, -.5))
    return o


@model("vehicle military tank war", v={"green": dict(k=0, c="olive"), "desert": dict(k=0, c="sand"), "jeep": dict(k=1, c="olive"), "apc": dict(k=2, c="moss"), "missile": dict(k=3, c="olive"), "ww": dict(k=4, c="slate")}, limit=6000)
def tank(k, c):
    if k == 1:
        b = box(1.6, .45, 3.2, .04).at(0, .5, 0).c(c) + box(1.4, .25, 1.0, .04).at(0, .92, 1.05).c(c) + box(1.4, .5, .05).rx(-12).at(0, .95, .5).c("glass") + (box(.45, .12, .45, .03) + box(.45, .5, .1, .03).at(0, .05, -.22)).at(.38, .95, -.15).mx().c("moss") + box(.3, .3, .5, .03).at(0, .95, -1.1).c("moss") + lights(.55, .72, 1.6, -1.6, .2, .16) + box(.7, .3, .04).at(0, .65, 1.6).c("black") + extrude(star(5, .2, .08), .02).rx(-90).at(0, 1.18, 1.05).c("white") + wheel(.36, .2).ry(90).at(0, .85, -1.72)
        return wheels(Obj(b), .38, .24, .78, (1.05, -1.0), "olive")
    if k == 2:
        b = sect([(-2.8, .7, 1.9, 2.3, 1.7), (1.4, .6, 1.95, 2.4, 1.8), (2.6, .8, 1.3, 2.2, 1.9), (3.0, .9, 1.1, 1.8)], .1).c(c) + box(.5, .2, .06).rx(-50).at(.45, 1.6, 2.1).mx().c("glass_dark")
        return wheels(Obj(b).node("turret", cyl(.55, .4, 8, .4).at(0, 1.95, -.2).c(c) + cyl(.05, 1.3, 7).rx(90).at(0, 2.15, .1).c("gunmetal"), (0, 1.95, -.2)), .5, .34, 1.2, (2, .7, -.7, -2), "olive")
    if k == 3:
        b = box(2.3, .9, 6.5, .05).at(0, .8, 0).c(c) + box(2.2, 1.1, 1.4, .08, (.95, .85)).at(0, 1.6, 2.5).c(c) + box(2.0, .5, .08).rx(-6).at(0, 2.0, 3.12).c("glass_dark")
        ms = cyl(.24, 3.4, 10).c("white") + cone(.24, .7, 10).at(0, 3.4, 0).c("red") + box(.02, .4, .3).at(0, .05, .3).rad(4).c("red")
        return wheels(Obj(b).node("launcher", box(2.0, .15, 4.2).at(0, 1.8, -1.0).c("gunmetal") + ms.rx(90).at(0, 2.2, -3).cen(3, .65), (0, 1.75, -2.8)).anim("raise", {"launcher": [(0, (0, 0, 0)), (2, (-45, 0, 0))]}), .5, .34, 1.1, (2.4, .9, -.9, -2.2), "olive")
    L, r = 4.4, .45
    side = extrude(arc2(r, 90, 270, 6, -L / 2, r) + arc2(r * .85, -90, 90, 6, L / 2, r * 1.05), .55).ry(-90).at(1.15, 0, 0).c("charcoal") + sum(cyl(r * .72, .6, 10).at(0, -.3, 0).rz(90).at(1.15, r * .85, -L / 2 + .2 + i * .8) for i in range(6)).c(c) + box(.58, .06, .14).cen(18, 0, 0, .25).at(1.15, r * 2 - .02, 0).c("black")
    hull = sect([(-2.5, .55, 1.15, 2.0), (1.6, .45, 1.2, 2.0), (2.6, .7, .85, 1.9)], .05).c(c) + box(.75, .1, 4.8, .02).at(1.15, .98, 0).mx().c(c) + ico(.09, 1).at(.8, 1.1, 2.35).mx().c("glow_white")
    if k == 4:
        tu = lathe([(.95, 1.15), (.9, 1.6), (.7, 1.75), (0, 1.75)], 8).c(c) + cyl(.3, .25, 8).at(-.3, 1.75, -.2).c(c) + cyl(.08, 2.4, 8, .06).rx(90).at(0, 1.45, .7).c("gunmetal") + box(.5, .4, .3, .05).at(0, 1.25, .85).c(c)
    else:
        tu = sect([(-1.4, 1.25, 1.6, 1.5), (-.6, 1.2, 1.85, 1.9, 1.6), (.7, 1.2, 1.8, 1.8, 1.3), (1.2, 1.3, 1.55, 1.0)], .1).c(c) + cyl(.11, 3.0, 8, .09).rx(90).at(0, 1.5, 1.1).c(c) + cyl(.14, .35, 8).rx(90).at(0, 1.5, 3.0).c(c) + cyl(.16, .4, 8).rx(90).at(0, 1.5, 4.05).c("gunmetal") + cyl(.32, .12, 9).at(-.35, 1.83, -.2).c("moss") + rod((.6, 1.7, -1.1), (.6, 3.0, -1.3), .012, 4).c("black") + (beam((-.35, 2.05, -.2), (-.35, 2.05, .6), .06).c("gunmetal"))
    return Obj(side.mx() + hull).node("turret", tu, (0, 1.2, 0)).anim("scan", {"turret": [(0, (0, 0, 0)), (2, (0, 40, 0)), (6, (0, -40, 0)), (8, (0, 0, 0))]})


@model("vehicle train rail", v={"steam": dict(k=0, c="black"), "steam_red": dict(k=0, c="red"), "diesel": dict(k=1, c="blue"), "bullet": dict(k=2, c="white"), "passenger": dict(k=3, c="pine"), "boxcar": dict(k=4, c="brick"), "tanker": dict(k=5, c="charcoal"), "coal": dict(k=6, c="slate"), "track": dict(k=7, c=None), "track_curve": dict(k=8, c=None), "minecart": dict(k=9, c="rust")}, limit=6000)
def train(k, c):
    if k == 7:
        return box(2.4, .12, .24, .02).cen(9, 0, 0, .667).c("wood_dark") + (box(.08, .14, 6).at(.72, .12, 0).mx() + box(.18, .03, 6).at(.72, .1, 0).mx()).c("iron")
    if k == 8:
        R = 12
        m = sum(box(2.4, .12, .24, .02).at(R, 0, 0).ry(-a) for a in np.linspace(1.5, 28.5, 10)).c("wood_dark")
        for r in (R - .72, R + .72):
            m += extrude(arc2(r + .04, 0, 30, 10) + arc2(r - .04, 30, 0, 10), .16).rx(90).at(0, .18, 0).c("iron")
        return m.at(-R, 0, 0)
    if k == 9:
        return wheels(Obj(loft([[(-w, y, -z), (w, y, -z), (w, y, z), (-w, y, z)] for y, w, z in ((.25, .4, .55), (.9, .52, .7), (.9, .46, .64), (.32, .35, .5))]).c(c) + (box(.08, .08, 1.44).at(.5, .86, 0).mx() + box(1.08, .08, .08).at(0, .86, .68).mz()).c("gunmetal") + box(1.02, .4, .06).at(0, .4, .62).mz().c("gunmetal") + (cyl(.03, .9, 5).c("iron")).at(0, .1, .8)), .17, .1, .42, (.35, -.35), "iron")
    rw = lambda r, zs, x=.72: sum((cyl(r, .12, 14).at(0, -.06, 0) + cyl(r * .3, .2, 7).at(0, -.1, 0)).rz(90).at(x, r, z) for z in zs).mx().c("gunmetal")
    fr = box(1.9, .3, 1).c("charcoal")
    if k == 0:
        b = cyl(.68, 3.6, 14).rx(90).at(0, 1.75, -.6).c(c) + sum(pipe(.71, .66, .1, 14).rx(90).at(0, 1.75, z) for z in (-.3, .8, 1.9)).c("brass") + cyl(.72, .5, 14).rx(90).at(0, 1.75, 2.6).c("gunmetal") + cyl(.5, .06, 12).rx(90).at(0, 1.75, 3.1).c("brass") + lathe([(.2, 2.3), (.18, 3.0), (.34, 3.3), (.3, 3.35), (0, 3.3)], 10).at(0, 0, 2.5).c("gunmetal") + dome(.28, 10, 3).at(0, 2.35, 1.2).c("brass") + dome(.24, 10, 3).at(0, 2.35, .2).c("brass")
        b += box(1.9, 1.9, 1.7).at(0, 1.1, -1.5).c(c) + box(2.2, .12, 2.1, .03).at(0, 3.0, -1.5).c("gunmetal") + box(1.94, .7, .8).at(0, 1.95, -1.4).c("glass_dark") + box(1.7, .25, 6).at(0, .85, .2).c("red_dark") + extrude([(0, 0), (.8, 0), (0, .8)], 1.8).ry(-90).at(0, .1, 3.1).c("red_dark") + ico(.16, 1).at(0, 2.6, 3.0).c("glow_yellow")
        b += box(1.8, 1.0, 1.9, .03).at(0, .95, -3.6).c(c) + ico(.8, 1).sc(1, .4, 1.1).at(0, 1.95, -3.6).c("black") + rw(.35, (-4.2, -3.0)) + rw(.33, (2.2, 2.9))
        o = Obj(b)
        for i, z in enumerate((-1.6, -.4, .8)):
            for s, n in ((1, "l"), (-1, "r")):
                o.node(f"wheel_{i}{n}", (cyl(.55, .12, 16).at(0, -.06, 0).c("red") + box(.12, .14, .9).rad(3).at(0, -.07, 0).c("gunmetal") + pipe(.57, .48, .14, 16).at(0, -.07, 0).c("gunmetal")).rz(90).at(s * .78, .55, z), (s * .78, .55, z))
        return o.anim("drive", {n[0]: SPIN for n in o.nodes})
    if k == 1:
        return Obj(box(2.2, 2.0, 7, .06).at(0, 1.0, -.4).c(c) + box(2.2, 2.5, 1.8, .06).at(0, 1.0, 2.3).c(c) + sect([(3.1, 1, 2.3, 2.0), (3.9, 1, 2.0, 1.8)], .1).c("yellow") + box(1.9, .6, .08).at(0, 2.6, 3.2).c("glass_dark") + box(2.24, .55, .9).at(0, 2.6, 2.3).c("glass_dark") + box(2.24, .3, 7.02).at(0, 1.5, -.4).c("yellow") + (box(1.8, .4, 2.0).at(0, .5, 2.2).mz() + box(1.9, .3, 7.4).at(0, .8, 0)).c("charcoal") + cyl(.4, .1, 10).cen(3, 0, 0, 1.4).at(0, 3.0, -1.8).c("gunmetal") + ico(.12, 1).at(.4, 2.1, 3.9).mx().c("glow_white") + rw(.4, (-2.9, -1.7, 1.7, 2.9)))
    if k == 2:
        return Obj(sect([(-5, .5, 3.0, 2.4, 2.1), (1.5, .5, 3.0, 2.4, 2.1), (3.2, .5, 2.6, 2.3, 1.7), (4.6, .5, 1.6, 1.9, 1.1), (5.3, .6, .9, 1.0, .7)], .15).c(c) + box(2.44, .5, 6.2).at(0, 1.8, -1.8).c("glass_dark") + sect([(1.9, 2.3, 2.88, 2.1, 1.85), (3.2, 2.0, 2.62, 1.9, 1.5), (4.0, 1.9, 2.05, 1.3, 1.1)], .1).at(0, .03, .05).c("glass_dark") + box(2.45, .2, 6.4).at(0, 1.35, -1.8).c("blue") + ico(.12, 1).sc(1.6, .6, 1).at(.55, 1.2, 4.95).mx().c("glow_white") + box(2.0, .3, 9).at(0, .25, -.4).c("charcoal") + rw(.33, (-4, -3, 2, 3)))
    base = box(2.2, .25, 7.4).at(0, .8, 0).c("charcoal") + rw(.4, (-2.9, -2, 2, 2.9)) + (box(.3, .2, .5).at(0, .8, 3.9)).mz().c("gunmetal")
    if k == 3:
        return Obj(base + box(2.3, 2.1, 7.2, .05).at(0, 1.05, 0).c(c) + box(2.34, .8, .8).cen(6, 0, 0, 1.1).at(0, 1.95, 0).c("glass_blue") + extrude([(-1.25, 0), (1.25, 0), (.8, .4), (-.8, .4)], 7.4).at(0, 3.12, 0).c("darkgray") + box(2.33, .12, 7.22).at(0, 1.7, 0).c("gold"))
    if k == 4:
        return Obj(base + box(2.3, 2.4, 7.2, .04).at(0, 1.05, 0).c(c) + box(2.35, 2.2, .1).cen(9, 0, 0, .85).at(0, 1.1, 0).c("red_dark") + box(2.4, .15, 7.4).at(0, 3.45, 0).c("charcoal")).node("door", box(2.42, 2.0, 1.9, .02).at(0, 1.15, 0).c("rust"), (0, 1.15, 0))
    if k == 5:
        return Obj(base + cyl(1.1, 6.8, 14).rx(90).at(0, 2.05, -3.4).c(c) + cyl(.35, .4, 9).at(0, 3.05, 0).c("gray") + box(.5, .1, 6).at(0, 3.12, 0).c("gray") + pipe(1.13, 1.05, .16, 14).rx(90).at(0, 2.05, -2.5).rep(3, 0, 0, 2.4).c("yellow"))
    return Obj(base + (box(2.3, 1.7, .1).at(0, 1.05, 3.55).mz() + box(.1, 1.7, 7.2).at(1.1, 1.05, 0).mx() + box(2.36, 1.75, .12).cen(6, 0, 0, 1.4).at(0, 1.03, 0)).c(c) + ico(1, 1).sc(1.05, .7, 3.4).jit(.06, 1).at(0, 2.4, 0).c("black"))


def prop(r, n, c="black"):
    return (box(r, .14, .04).at(r / 2, -.07, 0).rx(18)).c(c) if n == 1 else sum((box(.16, r, .04, 0, .7).ry(20)).rz(i * 360 / n) for i in range(n)).c(c) + cone(.14, .25, 8).rx(90).c("gray")


FLY = [(i * .1, (0, 0, 90 * i)) for i in range(5)]


@model("vehicle aircraft plane sky", v={"biplane": dict(k=0, c="red"), "light": dict(k=1, c="white"), "fighter_prop": dict(k=2, c="moss"), "jet": dict(k=3, c="gray"), "stealth": dict(k=4, c="charcoal"), "airliner": dict(k=5, c="white"), "cargo": dict(k=6, c="olive"), "glider": dict(k=7, c="white"), "private": dict(k=8, c="white"), "seaplane": dict(k=9, c="yellow")}, limit=6000)
def plane(k, c):
    wing = lambda s, c0, c1, y, z, sweep, th=.12, dih=0: loft([[(0, y, z + c0 / 2), (0, y + th, z + c0 * .2), (0, y, z - c0 / 2)], [(s, y + dih, z + c1 / 2 - sweep), (s, y + dih + th * .4, z + c1 * .2 - sweep), (s, y + dih, z - c1 / 2 - sweep)]]).mx()
    fin = lambda h, c0, c1, y, z, sweep: extrude([(z + c0 / 2, y), (z + c1 / 2 - sweep, y + h), (z - c1 / 2 - sweep, y + h), (z - c0 / 2, y)], .1).ry(-90)
    if k in (0, 1, 2, 9):
        y = 1.2 if k != 9 else 1.7
        fus = sect([(-3.4, y + .15, y + .4, .2), (-1.2, y - .3, y + .45, .8), (1.0, y - .45, y + .5, 1.0), (2.0, y - .38, y + .4, .85), (2.2, y - .28, y + .3, .7)], .25).c(c)
        b = fus + wing(1.5, .9, .5, y + .25, -3.0, .2).c(c if k != 1 else "red") + fin(1.1, 1.0, .5, y + .3, -3.0, .35).c("white" if k == 0 else c if k != 1 else "red")
        if k == 0:
            b += (wing(4.2, 1.3, 1.2, y - .35, .7, 0) + wing(4.4, 1.3, 1.2, y + 1.25, .9, 0)).c("cream") + (rod((2.8, y - .3, 1.0), (2.8, y + 1.3, 1.2), .035, 5) + rod((2.8, y - .3, .4), (2.8, y + 1.3, .6), .035, 5) + rod((.35, y + .4, 1.1), (.5, y + 1.3, 1.1), .03, 5)).mx().c("wood") + box(.5, .2, .6).at(0, y + .4, -.4).c("black") + extrude([(0, 0), (.25, 0), (0, .25)], .5).ry(90).at(0, y + .45, .0).c("glass")
        elif k == 1:
            b += wing(5, 1.4, 1.0, y + .62, .4, .1).c("white") + box(.95, .5, 1.6, .05, .9).at(0, y + .2, .3).c("glass_dark") + rod((.5, y - .3, .4), (2.4, y + .65, .4), .04, 5).mx().c("gray") + box(1.03, .12, 3.0).at(0, y - .05, .2).c("red")
        elif k == 2:
            b += wing(4.6, 1.7, .7, y - .2, .5, .3, .15, .3).c(c) + sect([(-1.1, y + .4, y + .42, .4), (-.6, y + .4, y + .8, .55, .3), (.2, y + .4, y + .8, .55, .3), (.6, y + .4, y + .44, .5)], .2).c("glass_blue") + (cyl(.45, .02, 12).at(3, y + .16, .3).c("white") + cyl(.28, .03, 12).at(3, y + .16, .3).c("blue")).mx() + sect([(1.9, y - .4, y + .42, .88), (2.22, y - .28, y + .3, .7)], .25).sc(1.03).at(0, -.04, -.0).c("yellow") + rod((1.6, y, 1.0), (1.6, y, 1.7), .04, 6).mx().c("gunmetal")
        else:
            b += wing(5, 1.5, 1.1, y + .62, .4, .1).c("white") + box(.95, .4, 1.4, .05, .9).at(0, y + .25, .4).c("glass_dark") + sect([(-2.0, .35, .5, .2), (-.5, .0, .5, .5), (1.4, 0, .5, .5), (2.4, .35, .5, .2)], .2).at(1.1, 0, 0).mx().c("red") + (rod((1.1, .4, .8), (.4, y - .2, .6), .05, 5) + rod((1.1, .4, -.4), (.4, y - .2, -.2), .05, 5)).mx().c("gray")
        if k != 9:
            b += (wheel(.3, .14).at(.75, .3, 1.1) + rod((.75, .3, 1.1), (.3, y - .3, .9), .04, 5).c("gray")).mx() + wheel(.12, .08).at(0, y - .1, -3.1) if k != 1 else (wheel(.25, .14).at(.9, .25, .0) + rod((.9, .25, 0), (.3, y - .3, .2), .04, 5).c("gray")).mx() + wheel(.22, .12).at(0, .22, 1.8) + rod((0, .22, 1.8), (0, y - .3, 1.7), .04, 5).c("gray")
        return Obj(b).node("propeller", prop(1.1, 3 if k == 2 else 2).at(0, y, 2.35), (0, y, 2.35)).anim("fly", {"propeller": FLY})
    if k == 3:
        b = sect([(-4.5, 1.2, 1.9, 1.5), (-1, 1.1, 1.95, 1.7, 1.2), (1.5, 1.2, 1.9, 1.2, .8), (3.5, 1.3, 1.75, .6), (5.0, 1.45, 1.55, .08)], .25).c(c) + wing(4, 4, .8, 1.4, -1.5, 1.6).c(c) + wing(2.2, 1.6, .6, 1.4, -4.2, .9).c(c) + fin(1.8, 1.9, .7, 1.7, -3.6, .9).at(.65, 0, 0).rz(-14).mx().c(c) + sect([(-.2, 1.8, 1.9, .5), (.8, 1.8, 2.35, .7, .3), (1.8, 1.75, 2.2, .6, .25), (2.8, 1.65, 1.7, .3)], .25).c("glass_amber") + cyl(.38, .5, 10, .3).rx(-90).at(.4, 1.55, -4.4).mx().c("gunmetal") + cyl(.27, .05, 10).rx(-90).at(.4, 1.55, -4.86).mx().c("glow_orange") + box(.45, .5, .1).at(.75, 1.15, 1.2).mx().c("black")
        return b + (cyl(.09, 2, 7).rx(90).at(2.4, 1.2, -2.2).c("white") + cone(.09, .3, 7).rx(90).at(2.4, 1.2, -.2).c("red") + extrude(star(5, .4, .16), .02).rx(-90).at(2.2, 1.55, -2.0).c("white")).mx() + (wheel(.25, .16).at(.9, .25, -1.5) + rod((.9, .25, -1.5), (.7, 1.2, -1.5), .06, 5).c("gray")).mx() + wheel(.2, .12).at(0, .2, 2.6) + rod((0, .2, 2.6), (0, 1.3, 2.6), .05, 5).c("gray")
    if k == 4:
        o = [(0, 3), (5.5, -2.2), (4.8, -3.0), (3.2, -1.9), (1.8, -3.2), (0, -2.1)]
        o = o + [(-x, y) for x, y in o[-2:0:-1]]
        return loft([[(x, .9, -y) for x, y in o], [(x * 1.0, 1.0, -y) for x, y in o], [(x * .55, 1.45, -(y * .6 - .1)) for x, y in o], [(x * .2, 1.7, -(y * .4 + .1)) for x, y in o]]).ry(180).c(c) + sect([(.2, 1.5, 1.6, .5), (.8, 1.45, 1.8, .7, .4), (1.6, 1.3, 1.4, .5)], .2).c("glass_amber")
    if k in (5, 6, 8):
        s = {5: 1.0, 6: .8, 8: .42}[k]
        L, r = 14, 1.6
        fus = tube([(0, 3, z) for z in (-15, -13, -8, 8, 11.5, 13.5, 14.5)], [.25, .8, r, r, r * .95, r * .6, .1], 14).c(c)
        b = fus + (wing(15, 5.5, 1.6, 2.2 if k != 6 else 4.4, 0, 5, .35, 1.0) + wing(5.5, 2.6, 1.0, 3.4 if k != 6 else 7.2, -13, 2, .2, .4)).c("lightgray" if k != 6 else c) + fin(4.5, 3.6, 1.6, 4.0, -12.5, 2.4).c("blue" if k == 5 else "red" if k == 8 else c)
        en = lathe([(.7, 0), (.95, .3), (.9, 2.4), (.6, 3.0), (.3, 3.2)], 12).rx(-90)
        if k == 6:
            pr = [((x, 3.9, 3.4 - x * .33), i) for i, x in enumerate((4.2, 8.4, -4.2, -8.4))]
            o = Obj()
            for (x, y, z), i in pr:
                b += cyl(.5, 2.8, 9, .35).rx(90).at(x, y, z + (abs(x) - x) * -.33 - 2.8).c("gunmetal")
            o.body = b + box(2.2, 1.0, .5).rx(-20).at(0, 3.5, 12.3).c("glass_dark") + sum(wheel(.6, .5).at(1.4, .6, z) for z in (-1.5, 0)).mx() + wheel(.5, .4).at(0, .5, 9.5) + (box(.9, 1.4, 3.2, .1).at(1.4, .9, -.7).mx() + box(.3, 1.5, .4).at(0, .6, 9.5)).c(c)
            for (x, y, z), i in pr:
                o.node(f"propeller_{i}", prop(1.8, 4).at(x, y, z + (abs(x) - x) * -.33 + .1), (x, y, z + (abs(x) - x) * -.33 + .1))
            return scale(o, s).anim("fly", {f"propeller_{i}": FLY for i in range(4)})
        ex = (4.8,) if k == 5 else ()
        for x in ex:
            b += (en.at(x, 1.7, 2.2) + box(.25, .9, 2.4).at(x, 2.2, .3)).mx().c("lightgray") + (cyl(.72, .05, 12).rx(90).at(x, 1.7, 2.18)).mx().c("charcoal")
        if k == 8:
            b += (en.at(2.5, 4.0, -6)).mx().c("blue_dark") + box(3.4, .3, 1).at(0, 3.9, -7.6).c(c)
        b += box(2 * r + .06, .45, .35).cen(17 if k == 5 else 8, 0, 0, 1.0 if k == 5 else 1.5).at(0, 3.3, 0).c("glass_dark") + box(2.0, .7, .5).rx(-25).at(0, 3.6, 12.6).c("glass_dark") + box(2 * r + .04, .3, 20).at(0, 2.7, -1).c("blue" if k == 5 else "gold")
        b += (sum(wheel(.6, .4).at(1.8 + i * .5, .6, -1.5) for i in (0, 1)) + box(.25, 2.0, .3).at(2.05, .6, -1.5).c("gray")).mx() + wheel(.5, .35).at(0, .5, 9.5) + box(.25, 1.6, .3).at(0, .5, 9.5).c("gray")
        return b.sc(s)
    return sect([(-3.5, .75, .85, .1), (-1, .55, .9, .3), (1, .35, 1.0, .6, .4), (2.2, .45, .8, .3)], .25).c(c) + wing(7.5, .8, .35, .85, .3, .1, .08, .3).c(c) + wing(1.3, .5, .3, 1.75, -3.3, .1, .05).c(c) + fin(1.0, .7, .5, .8, -3.2, .15).c("red") + sect([(.3, .85, .95, .35), (.9, .8, 1.12, .45, .25), (1.7, .7, .85, .3)], .25).c("glass_blue") + wheel(.15, .08).at(0, .15, .6) + box(.7, .02, .3).at(7.0, 1.17, .2).mx().c("red")


def scale(o, s):
    q = Obj(o.body.sc(s))
    q.nodes = [(n, m.sc(s), tuple(x * s for x in p), pa) for n, m, p, pa in o.nodes]
    q.anims = {a: {n: [(k[0], k[1], tuple(x * s for x in k[2])) if len(k) > 2 else k for k in ks] for n, ks in t.items()} for a, t in o.anims.items()}
    return q


@model("vehicle aircraft helicopter sky", v={"civil": dict(k=0, c="red"), "police": dict(k=0, c="navy"), "attack": dict(k=1, c="olive"), "rescue": dict(k=0, c="orange"), "drone": dict(k=2, c="white"), "balloon": dict(k=3, c="red"), "balloon_rainbow": dict(k=3, c=None), "blimp": dict(k=4, c="silver"), "ufo": dict(k=5, c="lime")}, limit=5000)
def aircraft(k, c):
    ro = [(i * .12, (0, 90 * i, 0)) for i in range(5)]
    if k in (0, 1):
        if k == 0:
            b = sect([(-1.4, .9, 2.1, .9), (-.5, .55, 2.35, 1.5), (.8, .55, 2.3, 1.5, 1.2), (1.8, .65, 1.5, 1.1, .9), (2.2, .8, 1.1, .6)], .2).c(c) + sect([(.75, 1.2, 2.25, 1.53, 1.23), (1.75, 1.05, 1.5, 1.13, .95), (2.1, 1.0, 1.1, .7)], .2).at(0, .03, .04).c("glass_dark") + box(1.54, .6, .8).at(0, 1.35, 0).c("glass_dark")
        else:
            b = sect([(-1.6, .9, 1.9, .8), (-.5, .7, 2.2, 1.1), (.6, .7, 2.0, 1.0), (2.4, .8, 1.3, .7), (2.9, .95, 1.15, .4)], .15).c(c) + sect([(.0, 1.9, 2.3, .7, .5), (.8, 1.7, 2.3, .75, .45), (1.5, 1.3, 1.9, .7, .4), (2.3, 1.2, 1.3, .5)], .15).c("glass_dark") + box(3.2, .1, .6, .02).at(0, 1.2, -.3).c(c) + (cyl(.16, 1.2, 8).rx(90).at(1.0, 1.0, -.9) + cyl(.16, 1.2, 8).rx(90).at(1.5, 1.0, -.9)).mx().c("gunmetal") + cyl(.04, .8, 6).rx(90).at(0, .75, 2.4).c("gunmetal")
        b += tube([(0, 1.75, -1.2), (0, 1.9, -5)], [.38, .13], 8).c(c) + extrude([(-5.4, 1.7), (-4.8, 1.8), (-5.1, 2.9), (-5.5, 2.9)], .1).ry(-90).c(c if k else "white") + box(1.5, .06, .4).at(0, 1.85, -4.3).c(c) + cyl(.12, .5, 7).at(0, 2.3, -.3).c("gunmetal")
        b += (tube([(.8, .25, 1.6), (.8, .08, 1.3), (.8, .08, -1.0), (.8, .1, -1.2)], .045, 6) + rod((.8, .1, .8), (.5, .65, .7), .035, 5) + rod((.8, .1, -.5), (.5, .65, -.4), .035, 5)).mx().c("gunmetal")
        o = Obj(b).node("rotor", (box(.24, .04, 4.4).at(0, 0, 2.3).rad(2 if k == 0 else 4) + cyl(.2, .1, 8).at(0, -.04, 0)).at(0, 2.8, -.3).c("charcoal"), (0, 2.8, -.3)).node("tail_rotor", (box(.03, .12, 1.5).at(0, -.06, 0) + box(.03, 1.5, .12).at(0, -.75, 0)).at(.12, 2.4, -5.2).c("charcoal"), (.12, 2.4, -5.2))
        return o.anim("fly", {"rotor": ro, "tail_rotor": [(i * .08, (90 * i, 0, 0)) for i in range(5)]})
    if k == 2:
        o = Obj(sect([(-.14, .1, .17, .1), (0, .08, .19, .16), (.16, .1, .16, .1)], .25).c(c) + (beam((.05, .13, .05), (.24, .15, .2), .025) + beam((.05, .13, -.05), (.24, .15, -.2), .025) + cyl(.025, .05, 8).at(.24, .13, .2).mz() + rod((.07, .1, 0), (.1, 0, 0), .008, 4) + rod((.1, .005, -.1), (.1, .005, .1), .008, 4)).mx().c("darkgray") + ico(.035, 1).at(0, .07, .12).c("black") + ico(.012, 0).at(.03, .14, .165).mx().c("glow_green"))
        an = {}
        for n, x, z in (("fl", .24, .2), ("fr", -.24, .2), ("bl", .24, -.2), ("br", -.24, -.2)):
            o.node(f"rotor_{n}", (box(.24, .005, .022) + cyl(.01, .012, 6)).at(x, .185, z).c("black"), (x, .185, z))
            an[f"rotor_{n}"] = ro
        return o.anim("fly", an)
    if k == 3:
        cols = ("red", "orange", "yellow", "green", "blue", "purple")
        pr = [(.55, 2.6), (1.4, 3.6), (2.3, 5.2), (2.55, 6.6), (2.1, 8.0), (1.2, 8.9), (0, 9.2)]
        m = Mesh()
        for i in range(12):
            a0, a1 = math.tau * i / 12, math.tau * (i + 1) / 12
            v, f = [], []
            for r, y in pr:
                v += [(r * math.sin(a0), y, r * math.cos(a0)), (r * math.sin(a1), y, r * math.cos(a1))]
            for j in range(len(pr) - 1):
                f += [(2 * j, 2 * j + 1, 2 * j + 3), (2 * j, 2 * j + 3, 2 * j + 2)]
            m += Mesh(v, f).c(cols[i % 6] if c is None else (c if i % 2 else "white"))
        return m + cyl(.56, .02, 12).at(0, 2.6, 0).c("charcoal") + (box(1.1, .75, 1.1, .05, 1.08).c("wood") + box(1.25, .1, 1.25, .03).at(0, .72, 0).c("leather_dark")) + rod((.5, .75, .5), (.42, 2.6, .42), .02, 4).mx().mz().c("straw") + cyl(.12, .3, 7).at(0, 1.9, 0).c("gunmetal") + cone(.09, .4, 6).at(0, 2.2, 0).c("glow_orange")
    if k == 4:
        o = Obj(tube([(0, 5, z) for z in (-9, -8, -5, 0, 5, 8, 9)], [.1, 1.2, 2.3, 2.7, 2.3, 1.2, .1], 14).c(c) + extrude([(-9.4, 0), (-7, 0), (-6, 1.9), (-8, 2.6), (-9.4, 2.6)], .15).ry(-90).at(0, .6, 0).rz(0).at(0, 0, 0).rad(1).at(0, 5, 0).c("red") + (box(2.6, .15, 2.2).at(2.0, 4.95, -7.6)).mx().c("red") + sect([(-2, 1.6, 2.5, 1.0), (1.2, 1.5, 2.5, 1.2), (2.0, 1.8, 2.5, .8)], .2).c("blue_dark") + box(1.24, .4, 2.4).at(0, 1.95, -.3).c("glass_blue") + sum(torus(r, .04, 14, 4).rx(90).at(0, 5, z) for r, z in ((2.52, -3.5), (2.72, 0), (2.52, 3.5))).c("gray"))
        return o.node("propeller", prop(.9, 3).ry(180).at(0, 2.0, -2.2), (0, 2.0, -2.2)).anim("fly", {"propeller": FLY})
    o = Obj(lathe([(.4, .5), (1.6, .75), (2.2, 1.0), (1.6, 1.25), (.9, 1.4)], 16).c("steel") + dome(.9, 14, 4, .8).at(0, 1.38, 0).c("glass_green") + ico(.18, 1).at(0, 1.85, 0).c(c) + ico(.13, 1).sc(1, 1.4, 1).at(0, 1.55, 0).c(c) + rod((.9, .65, .5), (1.4, 0, .8), .05, 5).rad(3).c("gunmetal") + cyl(.38, .06, 12).at(0, .46, 0).c("glow_cyan"))
    return o.node("lights", ico(.11, 1).at(0, 1.0, 2.15).rad(10).c("glow_yellow"), (0, 1, 0)).anim("spin", {"lights": [(i, (0, 90 * i, 0)) for i in range(5)]})


@model("vehicle boat ship water ocean", v={"rowboat": dict(k=0), "sailboat": dict(k=1), "speedboat": dict(k=2), "pirate": dict(k=3), "viking": dict(k=4), "tug": dict(k=5), "cargo": dict(k=6), "submarine": dict(k=7), "raft": dict(k=8), "canoe": dict(k=9), "yacht": dict(k=10), "battleship": dict(k=11), "jetski": dict(k=12), "fishing": dict(k=13), "submarine_yellow": dict(k=7, c="yellow")}, limit=6000)
def boat(k, c="gunmetal"):
    def hull(L, w, h, col, inner="wood_light", rise=.3, stern=.7, th=.12, deck=.55, keel=.35):
        zs = np.linspace(-1, 1, 9)
        wd = [w / 2 * (stern + (1 - stern) * min(1, (z + 1) * 1.6)) if z < 0 else w / 2 * max(.02, 1 - z ** 2.4) for z in zs]
        top = [h + rise * abs(z) ** 2.5 for z in zs]
        m = Mesh()
        rings = [[(-a * keel, 0 + (.35 * h * max(0, z) ** 3), z * L / 2 * .94), (a * keel, .35 * h * max(0, z) ** 3, z * L / 2 * .94), (a, t, z * L / 2), (a - min(th, a * .8), t, z * L / 2), (a - min(th, a * .8), h * deck, z * L / 2 * .97), (-a + min(th, a * .8), h * deck, z * L / 2 * .97), (-a + min(th, a * .8), t, z * L / 2), (-a, t, z * L / 2)] for z, a, t in zip(zs, wd, top)]
        m = loft(rings).c(col)
        n = m.normals()
        return m.cif(inner, lambda x, y, z: abs(y - h * deck) < .02)
    if k in (0, 9):
        b = hull(3.2 if k == 0 else 4.4, 1.3 if k == 0 else .85, .5, "wood" if k == 0 else "red", rise=.12 if k == 0 else .25, stern=.75 if k == 0 else .1, th=.05, deck=.15) + box(1.1 if k == 0 else .7, .05, .25).at(0, .36, -.5).c("wood_dark") + box(1.1 if k == 0 else .7, .05, .25).at(0, .36, .6).c("wood_dark")
        oar = rod((.4, .5, 0), (1.7, .35, -.6), .022, 5).c("wood_light") + extrude([(0, -.07), (.4, -.09), (.4, .09), (0, .07)], .02).rx(90).ry(25).at(1.65, .355, -.57).c("wood_light")
        return b + (oar.mx() if k == 0 else oar)
    if k == 1:
        return hull(5.5, 1.9, .8, "white", rise=.2, deck=.7) + box(1.0, .35, 1.6, .06).at(0, .6, .6).c("white") + box(1.03, .14, 1.0).at(0, .7, .6).c("glass_dark") + cyl(.05, 6.5, 7).at(0, .6, .5).c("silver") + rod((0, 1.4, .5), (0, 1.35, -2.3), .035, 6).c("silver") + loft([[(-.01, 1.5, .4), (.01, 1.5, .4), (.12, 1.5, -1), (.01, 1.45, -2.2), (-.01, 1.45, -2.2)], [(-.005, 4, .42), (.005, 4, .42), (.12, 4, -.3), (.005, 4, -.9), (-.005, 4, -.9)], [(-.002, 6.9, .44), (.002, 6.9, .44), (.01, 6.9, .42), (.002, 6.9, .4), (-.002, 6.9, .4)]]).c("white") + extrude([(.6, 1.2), (2.6, 1.05), (.55, 5.8)], .02).ry(-90).c("red")
    if k == 2:
        return hull(5.2, 2.0, .85, "red", "cream", rise=.25, deck=.6) + sect([(.3, .7, .95, 1.5), (1.8, .8, 1.0, .9), (2.4, .95, 1.05, .2)], .1).c("white") + extrude([(0, 0), (.15, .4), (.2, .4), (.7, 0)], 1.4).ry(-90).at(0, .95, .1).c("glass_dark") + (box(.5, .3, .5, .05) + box(.5, .5, .12, .04).at(0, .2, -.2)).at(.4, .55, -.7).mx().c("white") + box(.5, .7, .4, .08).at(0, .6, -2.6).c("charcoal") + cyl(.06, .6, 6).at(0, .1, -2.7).c("gray")
    if k in (3, 4):
        if k == 4:
            b = hull(9, 2.4, 1.0, "wood", rise=1.0, stern=.15, deck=.4, th=.1)
            hd = tube([(0, 1.7, 4.3), (0, 2.6, 4.8), (0, 3.4, 4.6), (0, 3.7, 4.9), (0, 3.6, 5.3)], [.18, .16, .14, .18, .07], 6).c("wood_dark") + tube([(0, 1.7, -4.3), (0, 2.6, -4.7), (0, 3.2, -4.3)], [.16, .12, .04], 6).c("wood_dark")
            sh = sum((cyl(.33, .05, 10).rz(-90).at(1.22 - (abs(z) / 4) ** 2 * .35, 1.05, z).c(cc) + ico(.08, 0).at(1.29 - (abs(z) / 4) ** 2 * .35, 1.05, z).c("iron")) for z, cc in zip(np.linspace(-2.8, 2.8, 7), ("red", "yellow", "blue", "red", "yellow", "blue", "red"))).mx()
            sail = loft([[(-1.9, y, z), (1.9, y, z), (1.9, y, z + .05), (-1.9, y, z + .05)] for y, z in ((1.9, .3), (2.7, .75), (3.6, .8), (4.5, .3))])
            return b + hd + sh + cyl(.09, 5, 7).at(0, .4, .2).c("wood_dark") + cyl(.06, 4, 6).at(0, -2, 0).rz(90).at(0, 4.5, .25).c("wood_dark") + sum(sail.cif("red", lambda x, y, z: True).sc(.2, 1, 1).at(-1.52 + i * .76, 0, .01) for i in range(5)).c("red") + sail.c("cream") + sum(rod((1.0, .8, z), (2.8, .1, z - .4), .03, 4) for z in (-2, -1, 0, 1, 2)).mx().c("wood_light")
        b = hull(13, 4.2, 2.4, "wood_dark", "wood", rise=1.1, stern=.75, deck=.75, th=.2) + box(3.3, 1.6, 2.8, .05, 1.04).at(0, 1.9, -4.9).c("wood") + box(3.6, .14, 3.1).at(0, 3.5, -4.9).c("wood_dark") + box(2.6, .6, .1).at(0, 2.5, -6.36).c("glow_yellow") + sum(box(.1, .65, .16).at(x, 2.48, -6.36) for x in (-1.3, -.65, 0, .65, 1.3)).c("wood_dark") + (box(.1, .6, 3.1).at(1.75, 3.6, -4.9).mx() + box(3.6, .1, .1).at(0, 4.1, -3.4)).c("wood_dark")
        b += rod((0, 3.0, 5.8), (0, 4.3, 9), .13, 6, .06).c("wood")
        for z, h, w in ((-2.6, 9, 3.6), (1.8, 10.5, 4.4)):
            b += cyl(.18, h, 8, .11).at(0, 1.8, z).c("wood")
            for j, (y0, y1, q) in enumerate(((.32, .62, 1), (.67, .9, .72))):
                a = [(1.8 + h * y0, z + .25), (1.8 + h * (y0 + y1) / 2, z + .85), (1.8 + h * y1, z + .25)]
                b += loft([[(-w / 2 * q * s, y, zz), (w / 2 * q * s, y, zz), (w / 2 * q * s, y, zz + .06), (-w / 2 * q * s, y, zz + .06)] for (y, zz), s in zip(a, (1.08, 1.05, 1))]).c("cream" if j else "white") + cyl(.08, w * q * 1.1, 6).at(0, -w * q * .55, 0).rz(90).at(0, 1.8 + h * y1, z + .2).c("wood_dark")
            b += lathe([(.3, 0), (.5, .5), (.44, .5), (.26, .05)], 9).at(0, 1.8 + h * .92, z).c("wood_dark")
        b += extrude([(0, 0), (1.5, .1), (1.4, .85), (0, .9)], .04).ry(180).at(0, 12.2, 1.8).ry(0).c("black") + (ico(.2, 1).at(-.7, 12.72, 1.8)).c("white")
        b += (box(.12, .5, .5).at(2.02, 1.35, 0).c("charcoal") + cyl(.13, .7, 8).rz(-90).at(1.7, 1.58, 0).c("gunmetal")).cen(4, 0, 0, 1.7).at(-.03, 0, -.5).mx()
        return b
    if k == 5:
        return hull(7, 3, 1.4, "red_dark", rise=.6, deck=.75) + box(1.9, 1.5, 2.2, .06).at(0, 1.05, .5).c("white") + box(1.94, .5, 2.0).at(0, 1.8, .5).c("glass_dark") + box(2.2, .12, 2.6).at(0, 2.55, .5).c("red") + cyl(.35, 1.4, 10).at(0, 2.0, -1.2).c("black") + pipe(.38, .33, .3, 10).at(0, 2.8, -1.2).c("yellow") + sum(torus(.28, .09, 10, 5).rz(90).at(1.45 - abs(z) * .05, 1.15, z) for z in (-2, -1, 0, 1)).mx().c("black") + cyl(.04, 1.4, 5).at(0, 2.6, 1).c("gray")
    if k == 6:
        g = rng(5)
        cols = ("red", "blue", "green", "orange", "teal", "yellow", "gray")
        b = hull(40, 7, 3.4, "blue_dark", "gray", rise=1.2, stern=.95, deck=.8, th=.3, keel=.8) + box(6, 6.5, 3.4, .05).at(0, 2.7, -16).c("white") + box(6.1, .8, 3.45).at(0, 7.7, -16).c("glass_dark") + cyl(.9, 2.4, 10).at(0, 9, -17).c("orange")
        for z in range(9):
            for x in (-1, 0, 1):
                for y in range(int(g.integers(1, 5))):
                    b += box(1.95, 1.5, 2.9, .02).at(x * 2, 2.75 + y * 1.52, -12 + z * 3).c(cols[int(g.integers(7))])
        return b
    if k == 7:
        b = tube([(0, 1.6, z) for z in (-6, -5, -3, 3, 4.6, 5.4, 5.7)], [.2, .8, 1.3, 1.3, 1.05, .6, .1], 14).c(c) + sect([(-1, 2.6, 4.0, .7, .5), (1.2, 2.6, 4.0, .8, .5), (1.6, 2.6, 3.6, .4)], .25).c(c) + rod((0, 4, .3), (0, 5, .3), .06, 6).c("gray") + box(.14, .14, .3).at(0, 4.95, .4).c("gray") + box(3.6, .1, .8).at(0, 1.55, -5).c("red" if c == "yellow" else "charcoal") + box(.1, 3.0, .8).at(0, .1, -5).c("red" if c == "yellow" else "charcoal") + cyl(.3, .06, 12).rz(-90).at(1.28, 1.7, 0).cen(4, 0, 0, 1.4).mx().c("glass_blue" if c == "yellow" else "glow_yellow") + box(2.2, .08, .7).at(0, 3.4, .4).c(c)
        return Obj(b).node("propeller", sum(box(.3, .9, .05, 0, .6).ry(30).rz(i * 90) for i in range(4)).at(0, 1.6, -6.2).c("brass"), (0, 1.6, -6.2)).anim("move", {"propeller": FLY})
    if k == 8:
        return cyl(.16, 2.6, 8).rx(90).at(0, .16, -1.3).cen(7, .32).c("bark") + box(2.3, .06, .2).at(0, .3, .9).mz().c("wood_light") + cyl(.05, 2.2, 6).at(0, .3, .2).c("wood") + extrude([(-.8, .9), (.8, .9), (.65, 2.2), (-.65, 2.2)], .03).at(0, .2, .28).c("cream") + box(.4, .35, .4, .02).at(.6, .33, -.7).c("wood_light")
    if k == 10:
        return hull(14, 4, 2.0, "white", "wood_light", rise=.7, stern=.85, deck=.8) + sect([(-4, 1.6, 3.0, 3.2), (1.8, 1.6, 3.0, 3.0), (4.2, 1.7, 1.8, 1.8)], .1).c("white") + sect([(-3.6, 2.1, 2.7, 3.24), (1.7, 2.1, 2.7, 3.06), (3.2, 2.05, 2.2, 2.3)], .02).c("glass_dark") + sect([(-3, 3.0, 4.2, 2.4), (.4, 3.0, 4.2, 2.2), (1.8, 3.0, 3.1, 1.6)], .1).c("white") + sect([(-2.4, 3.4, 3.9, 2.44), (.4, 3.4, 3.9, 2.26), (1.2, 3.3, 3.5, 1.9)], .02).c("glass_dark") + cyl(.06, 1.4, 5).at(0, 4.2, -1.6).c("gray") + dome(.35, 9, 3).at(0, 4.2, -.6).c("lightgray")
    if k == 11:
        b = hull(34, 5, 2.6, "slate", "gray", rise=1.0, stern=.7, deck=.9, th=.1) + box(3.4, 2, 8, .1).at(0, 2.3, -1).c("gray") + box(2.6, 2, 4, .1).at(0, 4.3, .5).c("gray") + box(2.65, .4, 3).at(0, 5.5, .8).c("glass_dark") + cyl(.8, 2.4, 10).at(0, 4.3, -3).c("darkgray") + cyl(.15, 5, 6).at(0, 6.3, 0).c("darkgray") + box(2, .1, .1).at(0, 9, 0).c("darkgray")
        o = Obj(b)
        gun = lambda: cyl(1.4, .5, 10).c("darkgray") + sect([(-1.2, .5, 1.3, 2.2), (.9, .5, 1.4, 2.2), (1.4, .5, 1.0, 1.8)], .1).c("gray") + cyl(.14, 3.4, 7).rx(90).at(0, 1.0, 1.2).cen(3, .6).c("darkgray")
        for i, (z, a) in enumerate(((10, 0), (6, 0), (-9, 180))):
            o.node(f"turret_{i}", gun().ry(a).at(0, 2.35 + (.9 if i == 1 else 0), z), (0, 2.35, z))
        o.body += cyl(1.3, .9, 10).at(0, 2.35, 6).c("gray")
        return o
    if k == 12:
        return sect([(-1.2, .15, .5, .9), (0, .1, .55, .95), (1.0, .2, .55, .6), (1.4, .4, .5, .1)], .2).c("white") + sect([(-1.1, .5, .8, .4), (-.1, .5, .85, .45), (.3, .5, 1.0, .5), (.9, .5, .6, .3)], .25).c("cyan") + sect([(-1.05, .78, .9, .36), (-.15, .8, .92, .3)], .2).c("black") + rod((-.35, 1.1, .2), (.35, 1.1, .2), .025, 6).c("black") + rod((0, .9, .3), (0, 1.1, .2), .04, 6).c("black")
    return hull(8, 2.8, 1.3, "teal", rise=.6, deck=.7) + box(1.7, 1.5, 1.8, .05).at(0, .9, 1.2).c("white") + box(1.74, .5, 1.5).at(0, 1.6, 1.25).c("glass_dark") + box(2.0, .1, 2.2).at(0, 2.4, 1.2).c("orange") + (cyl(.06, 3.2, 6).at(0, .9, -1.2) + rod((0, 1.4, -1.2), (0, 3.8, -3.6), .05, 5)).c("wood") + rod((0, 4.0, -1.2), (0, 3.8, -3.6), .012, 3).c("black") + torus(.25, .06, 10, 5).rz(90).at(.9, 1.6, .6).mx().c("orange") + ico(.5, 1).sc(1, .4, 1).at(0, 1.0, -2.4).c("sky") + box(.6, .4, .6, .02).at(.6, .9, -.4).c("wood_light")
