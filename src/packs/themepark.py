"""Theme park, circus and playground: snap-together roller coaster track and trains, working rides, fairground stalls, circus gear and play equipment."""
from font import text
from kit import *

C = ("red", "yellow", "blue", "green", "purple", "orange", "cyan", "pink")


def track(P, ups=None, c="red", rail="white", posts=(), every=1):
    """Coaster track along P: two rails 0.8 m apart, a spine and cross ties. Supports go down to y=0 at the listed points."""
    R, U, _ = frames(P, ups)
    P = np.array(P, float)
    rl = lambda s: tube([tuple(p + r * .4 * s) for p, r in zip(P, R)], .05, 6).c(rail)
    m = rl(1) + rl(-1) + tube([tuple(p - u * .28) for p, u in zip(P, U)], .11, 7).c(c)
    m += sum(rod(tuple(p + r * .4 * s), tuple(p - u * .28), .04, 4) for p, r, u in list(zip(P, R, U))[::every] for s in (1, -1)).c(c)
    for i in posts:
        q = P[i] - U[i] * .3
        if q[1] > .25:
            m += rod(tuple(q), (q[0], 0, q[2]), .1, 7).c(rail) + cyl(.22, .08, 8).at(q[0], 0, q[2]).c("concrete")
    return m


@model("roller coaster track theme park tile rail", v={n: dict(k=n) for n in ("straight", "straight_long", "slope_start", "slope", "slope_end", "curve", "curve_wide", "curve_banked", "bank_in", "hill", "dip", "loop", "corkscrew", "helix", "chain_lift", "brake", "station", "end_buffer")}, limit=12000)
def coaster(k):
    """Pieces start at the origin side (rails 1 m up) heading +Z. Slopes are 45 degrees; curves bend towards +X, scale x by -1 for the other way."""
    L = lambda n, l: [(0, 1, l * i / n) for i in range(n + 1)]
    if k in ("straight", "straight_long", "chain_lift", "brake", "end_buffer"):
        l = 8 if k == "straight_long" else 4
        m = track(L(l, l), posts=(l // 2,))
        if k == "chain_lift":
            return m + sum(box(.06, .05, .14).at(0, .93, .1 + i * .2) for i in range(20)).c("charcoal") + (box(.16, .06, 4).at(0, .82, 2)).c("steel") + (box(.35, .06, 4).at(.85, .7, 2) + rod((1.0, .7, .1), (1.0, 1.6, .1), .025, 4) + rod((1.0, .7, 3.9), (1.0, 1.6, 3.9), .025, 4) + rod((1.0, 1.6, .1), (1.0, 1.6, 3.9), .025, 4)).c("yellow")
        if k == "brake":
            return m + (box(.05, .22, .8).at(.12, .85, 0).cen(3, 0, 0, 1.2)).mx().at(0, 0, 2).c("orange") + (box(.12, .12, .8).at(.2, .72, 0).cen(3, 0, 0, 1.2)).mx().at(0, 0, 2).c("steel")
        if k == "end_buffer":
            return m + box(1.3, 1.3, .3).at(0, 0, 4).c("concrete") + (box(.3, .3, .02).rz(45).at(0, .95, 3.84)).cen(3, .42).c("yellow") + (cyl(.12, .4, 8).rx(-90).at(.4, 1.1, 3.85)).mx().c("charcoal")
        return m
    a45 = math.pi / 4
    r = 4 / math.sin(a45)
    up = [(0, 1 + r - r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, a45, 7)]
    if k == "slope_start":
        return track(up, posts=(4,))
    if k == "slope":
        return track([(0, 1 + i * .8, i * .8) for i in range(6)], posts=(3,))
    if k == "slope_end":
        z1, y1 = up[-1][2], up[-1][1]
        return track([(0, 1 + (y1 - y), z1 - z) for _, y, z in up[::-1]], posts=(3, 6))
    if k in ("curve", "curve_wide", "curve_banked"):
        r = 8 if k == "curve_wide" else 4
        n = 14 if k == "curve_wide" else 9
        A = np.linspace(0, math.pi / 2, n)
        P = [(r - r * math.cos(t), 1.4 if k == "curve_banked" else 1, r * math.sin(t)) for t in A]
        ups = [(math.cos(t) * .8, 1, -math.sin(t) * .8) for t in A] if k == "curve_banked" else None
        return track(P, ups, posts=(n // 2,))
    if k == "bank_in":
        n = 6
        return track([(0, 1 + .4 * (3 * (i / n) ** 2 - 2 * (i / n) ** 3), 4 * i / n) for i in range(n + 1)], [(.8 * i / n, 1, 0) for i in range(n + 1)], posts=(3,))
    if k in ("hill", "dip"):
        h = 3 if k == "hill" else -2.2
        b = 1 if k == "hill" else 3.2
        return track([(0, b + h * (1 - math.cos(math.tau * t)) / 2, 12 * t) for t in np.linspace(0, 1, 19)], posts=(3, 6, 9, 12, 15) if k == "hill" else (0, 18))
    if k == "loop":
        n = 28
        R = 3.6
        P, U = [(0, 1, -3 + i) for i in range(3)], [(0, 1, 0)] * 3
        for i in range(n + 1):
            t = i / n
            a = t * math.tau
            sq = 1 + .18 * (1 - math.cos(a)) / 2
            P.append((1.8 * (3 * t * t - 2 * t ** 3), 1 + R * sq * (1 - math.cos(a)), R * math.sin(a) * (1 - .12 * (1 - math.cos(a)))))
            U.append((0, math.cos(a), -math.sin(a)))
        P += [(1.8, 1, i + 1.) for i in range(3)]
        U += [(0, 1, 0)] * 3
        top = max(p[1] for p in P)
        return track(P, U, "red") + (rod((3.0, 0, 0), (1.7, top + .35, 0), .14, 7) + rod((-1.2, 0, 0), (.1, top + .35, 0), .14, 7) + rod((.1, top + .35, 0), (1.7, top + .35, 0), .14, 7)).c("white")
    if k == "corkscrew":
        n = 24
        P, U = [], []
        for i in range(n + 1):
            t = i / n
            a = t * math.tau
            P.append((1.3 * math.sin(a), 2.4 - 1.4 * math.cos(a), 12 * t))
            U.append((-math.sin(a), math.cos(a), 0))
        m = track(P, U, "blue", "yellow")
        return m + (rod((2.2, 0, 6), (2.2, 4.6, 6), .13, 7) + rod((-2.2, 0, 6), (-2.2, 4.6, 6), .13, 7) + rod((-2.2, 4.6, 6), (2.2, 4.6, 6), .13, 7)).c("yellow")
    if k == "helix":
        n = 40
        A = np.linspace(0, math.tau, n + 1)
        return track([(4 - 4 * math.cos(t), 1.4 + 2.6 * t / math.tau, 4 * math.sin(t)) for t in A], [(math.cos(t) * .7, 1, -math.sin(t) * .7) for t in A], "purple", posts=(8, 16, 24, 32))
    m = track(L(10, 10), posts=(3, 7))
    return m + (box(2.0, .9, 10).at(1.75, 0, 5).c("concrete") + box(2.0, .06, 10).at(1.75, .9, 5).c("plank") + box(.12, .02, 10).at(.85, .95, 5).c("yellow")).mx() + (cyl(.08, 3.2, 7).at(2.5, .9, 1) + cyl(.08, 3.2, 7).at(2.5, .9, 9)).mx().c("white") + extrude([(-3, 0), (3, 0), (2.4, .7), (-2.4, .7)], 10.4).at(0, 4.1, 5).c("red") + box(6.1, .12, 10.6).at(0, 4.05, 5).c("white") + (rod((.8, .95, 0), (.8, 1.9, 0), .03, 4) + rod((.8, 1.4, 0), (.8, 1.4, 1.2), .03, 4) + rod((.8, 1.9, 0), (.8, 1.9, 1.2), .03, 4) + rod((.8, .95, 1.2), (.8, 1.9, 1.2), .03, 4)).rep(5, 0, 0, 2.1).at(0, 0, .2).mx().c("steel") + text("COASTER", .55, .06).at(0, 4.2, 10.2).c("yellow")


@model("roller coaster car train ride vehicle theme park", v={n: dict(k=n) for n in ("front_red", "car_red", "front_blue", "car_blue", "mine_cart", "log_flume", "bumper_red", "bumper_blue", "bumper_yellow", "swan_boat", "teacup_pink", "mini_train", "monorail")}, limit=6000)
def ridecar(k):
    seat = lambda c="charcoal": box(.36, .1, .4, .03).at(0, .1, 0).c(c) + box(.36, .6, .1, .03).rx(-8).at(0, .12, -.2).c(c)
    wheel = lambda r, w=.08: cyl(r, w, 10).at(0, -w / 2, 0).rz(-90).c("rubber") + cyl(r * .5, w * 1.1, 8).at(0, -w * .55, 0).rz(-90).c("steel")
    if k.startswith(("front", "car")):
        c = k.split("_")[1]
        m = sect([(-.95, .12, .62, 1.0, 1.1), (.4, .12, .6, 1.0, 1.1), (.95, .12, .45 if k[0] == "f" else .55, .9, 1.0)], .25).c(c) + box(1.12, .06, 1.9).at(0, .4, 0).c("white")
        m += sum((seat("black") + tube([(-.13, .72, -.08), (-.13, .62, .12), (0, .42, .18), (.13, .62, .12), (.13, .72, -.08)], .035, 5).c("yellow")).at(x, .42, z) for x in (-.24, .24) for z in (.35, -.5))
        if k[0] == "f":
            m += sect([(.9, .12, .5, .9, 1.0), (1.4, .16, .38, .6, .6), (1.65, .2, .28, .2, .2)], .3).c(c) + (ico(.09, 1).at(.3, .4, 1.25).c("glow_yellow")).mx() + extrude(star(5, .16, .07), .04).rx(-60).at(0, .42, 1.3).c("yellow")
        return m + (wheel(.09).at(.42, .1, .65) + wheel(.09).at(.42, .1, -.65)).mx() + box(.1, .06, .3).at(0, .15, -1.05).c("steel")
    if k == "mine_cart":
        return loft([[(x * w, y, z * d) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w, d in ((.2, .42, .7), (.8, .55, .9), (.8, .49, .84), (.26, .38, .66))]).c("wood") + (box(1.14, .07, .08).at(0, .76, .88)).mz().c("iron") + (box(.08, .07, 1.8).at(.54, .76, 0)).mx().c("iron") + (box(.07, .6, .07).rz(-12).at(.5, .2, .55)).mx().mz().c("iron") + (wheel(.17).at(.42, .17, .45)).mx().mz() + sum(box(.7, .08, .25).at(0, .42, z) + box(.7, .4, .06).at(0, .45, z - .14) for z in (.25, -.4)).c("leather") + (rod((.35, .8, .8), (.35, 1.15, .8), .02, 4) + ico(.08, 1).at(.35, 1.2, .8)).c("glow_orange")
    if k == "log_flume":
        return tube([(0, .4, -1.5), (0, .4, 1.4), (0, .45, 1.6)], [.45, .45, .38], 12).c("bark") + (cyl(.4, .02, 12).rx(90).at(0, .42, 1.6)).c("wood_light") + cyl(.42, .02, 12).rx(-90).at(0, .4, -1.5).c("wood_light") + box(.6, .1, 2.4, .05).at(0, .79, -.1).c("black") + sum(box(.52, .4, .1, .03).at(0, .7, z) for z in (-1.2, -.4, .4)).c("red") + rod((-.35, 1.0, 1.0), (.35, 1.0, 1.0), .03, 5).c("steel") + (rod((.35, .75, 1.0), (.35, 1.0, 1.0), .03, 5)).mx().c("steel") + rod((.3, .65, -.9), (.55, .8, -1.0), .05, 5).c("bark")
    if k.startswith("bumper"):
        c = k.split("_")[1]
        P = [(math.sin(a) * .55, .1, math.cos(a) * .85) for a in np.linspace(0, math.tau, 17)[:-1]]
        return tube([(x, .2, z) for x, _, z in P], .1, 7, loop=True).c("rubber") + sect([(-.75, .15, .5, .6, .7), (-.3, .15, .5, .95, 1.0), (.35, .15, .55, .95, .95), (.78, .15, .42, .5, .5)], .3).c(c) + box(.7, .1, .7, .03).at(0, .5, -.15).c("black") + seat("cream").sc(1.7, 1, 1).at(0, .42, -.3) + (rod((0, .5, .35), (0, .72, .15), .025, 5) + torus(.13, .022, 12, 4).rx(-50).at(0, .74, .13)).c("black") + rod((0, .5, -.72), (0, 2.4, -.72), .025, 5).c("steel") + box(.06, .04, .3).at(0, 2.38, -.72).c("copper") + (ico(.09, 1).at(.22, .42, .7).c("glow_yellow")).mx() + extrude(star(5, .15, .07), .02).ry(90).at(.5, .38, 0).mx().c("white")
    if k == "swan_boat":
        return sect([(-1.1, 0, .6, .7, 1.1), (0, 0, .5, 1.1, 1.4), (1.0, 0, .55, .6, .8)], .35).c("white") + tube(curve([(0, .4, .9), (0, 1.0, 1.35), (0, 1.6, 1.0), (0, 1.75, 1.35)]), [.24, .22, .2, .18, .17, .16, .15, .15, .15, .16, .17, .17, .15], 9).c("white") + cone(.09, .3, 6).rx(100).at(0, 1.73, 1.45).c("orange") + (ico(.035, 0).at(.13, 1.82, 1.42).c("black") + extrude([(0, 0), (.9, .2), (1.3, .6), (.8, .6), (.2, .45)], .14, .03).ry(90).at(.72, .3, .55).c("snow")).mx() + cone(.3, .6, 5).rx(-60).at(0, .4, -1.0).c("snow") + box(.95, .08, .4).at(0, .55, -.35).c("red") + box(.95, .5, .08).at(0, .55, -.56).c("red") + box(.95, .02, 1.2).at(0, .5, .1).c("wood")
    if k == "teacup_pink":
        return cyl(1.0, .08, 20).c("white") + lathe([(.55, .08), (.75, .2), (.95, .85), (.88, .85), (.65, .25), (0, .22)], 18).c("pink") + torus(.915, .035, 18, 5).at(0, .85, 0).c("gold") + torus(.22, .06, 12, 6).rx(90).at(1.02, .5, 0).c("pink") + cyl(.05, .6, 7).at(0, .2, 0).c("steel") + torus(.24, .035, 14, 5).at(0, .82, 0).c("gold") + pipe(.76, .45, .2, 18).at(0, .25, 0).c("rose") + (extrude(HEART, .02).sc(.18, .18, 1).at(0, .5, .87)).rad(6, 300, 30).c("white")
    if k == "mini_train":
        return box(.8, .15, 1.9).at(0, .22, 0).c("black") + tube([(0, .68, -.1), (0, .68, .85)], .3, 12).c("green") + torus(.3, .03, 12, 4).rx(90).at(0, .68, .3).c("gold") + cyl(.22, .02, 12).rx(90).at(0, .68, .85).c("black") + cyl(.09, .35, 8, .13).at(0, .93, .6).c("black") + dome(.11, 9, 2, .13).at(0, .95, .15).c("gold") + box(.8, .75, .08).at(0, .37, -.85).c("red") + (box(.06, .4, .7).at(.37, .37, -.5) + box(.06, 1.0, .06).at(.37, .37, -.18) + box(.06, .6, .06).at(.37, .75, -.84)).mx().c("red") + box(.95, .06, .95).at(0, 1.37, -.5).c("green") + wedge(.75, .25, .3).at(0, .05, 1.08).c("red") + (wheel(.18).at(.42, .18, .55) + wheel(.18).at(.42, .18, .05) + wheel(.18).at(.42, .18, -.6)).mx() + ico(.08, 1).at(0, 1.0, .85).c("glow_yellow")
    return sect([(-3, .4, 2.2, 1.4, 1.2), (2.0, .4, 2.2, 1.4, 1.2), (3.2, .5, 1.6, 1.1, .8)], .3).c("white") + (box(.03, .7, 4.6).at(.68, 1.2, -.4)).mx().c("glass_dark") + box(1.42, .18, 5.4).at(0, .75, -.2).c("blue") + box(.9, .5, .05).rx(-28).at(0, 1.4, 2.88).c("glass_dark") + (box(.2, .5, 4).at(.5, 0, 0)).mx().c("gray") + (box(.02, 1.4, .8).at(.71, .6, -.8)).mx().c("silver") + (ico(.09, 1).at(.35, .85, 3.12).c("glow_yellow")).mx()


def spin(axis, t):
    return [(i * t / 4, tuple(90 * i if j == axis else 0 for j in range(3))) for i in range(5)]


@model("theme park ride fair attraction", v={n: dict(k=n) for n in ("ferris_wheel", "carousel", "drop_tower", "pirate_swing", "swing_carousel", "teacups", "spinner_rockets", "pendulum", "helter_skelter", "haunted_house", "water_slide", "bouncy_castle", "observation_tower", "gravity_wheel", "tunnel_of_love", "mini_golf_windmill")}, limit=16000)
def ride(k):
    if k == "ferris_wheel":
        H, R, n = 7.2, 6, 12
        w = sum(torus(r, .07, 36, 4).rx(90).at(0, H, z).c(c) for r, c in ((R, "white"), (R * .7, "red")) for z in (.6, -.6))
        w += sum((rod((0, H, z), (math.cos(a) * R, H + math.sin(a) * R, z), .05, 4)) for a in np.linspace(0, math.tau, n + 1)[:-1] for z in (.6, -.6)).c("white")
        w += sum(rod((math.cos(a) * R, H + math.sin(a) * R, -.6), (math.cos(a) * R, H + math.sin(a) * R, .6), .06, 5) for a in np.linspace(0, math.tau, n + 1)[:-1]).c("yellow")
        w += sum(ico(.1, 0).at(math.cos(a) * R, H + math.sin(a) * R, .7).c("glow_yellow" if i % 2 else "glow_pink") for i, a in enumerate(np.linspace(0, math.tau, 37)[:-1])) + cyl(.4, 1.7, 12).at(0, -.85, 0).rx(90).at(0, H, 0).c("red") + extrude(star(8, .9, .4), .08).at(0, H, .85).c("yellow")
        o = Obj((rod((3.0, 0, 1.5), (0, H, 1.0), .16, 7) + rod((3.0, 0, -1.5), (0, H, -1.0), .16, 7)).mx().c("blue") + box(7.5, .3, 4).c("concrete") + box(2.2, .3, 1.4).at(0, .3, 1.4).c("plank") + rod((0, H, -1.1), (0, H, 1.1), .2, 8).c("steel"))
        o.node("wheel", w, (0, H, 0))
        t = 16
        an = {"wheel": spin(2, t)}
        for i in range(n):
            a = i * math.tau / n
            x, y = math.cos(a) * R, H + math.sin(a) * R
            cab = lathe([(.0, -1.35), (.42, -1.3), (.5, -.95), (.45, -.92), (0, -1.2)], 8).c(C[i % 8]) + (rod((.42, -.95, 0), (.42, -.3, 0), .025, 4)).rad(4).c("white") + cone(.6, .28, 8).at(0, -.32, 0).c(C[i % 8]) + rod((0, -.1, 0), (0, 0, 0), .04, 4).c("steel")
            o.node(f"cabin_{i + 1}", cab.at(x, y, 0), (x, y, 0), "wheel")
            an[f"cabin_{i + 1}"] = [(q, (0, 0, -r[2])) for q, r in spin(2, t)]
        return o.anim("turn", an)
    if k == "carousel":
        horse = lambda c, s: (tube([(0, .8, -.32), (0, .82, 0), (0, .9, .28), (0, 1.15, .42), (0, 1.28, .5)], [.12, .15, .14, .09, .07], 8) + tube([(0, 1.3, .46), (0, 1.22, .62), (0, 1.16, .7)], [.065, .05, .035], 6) + (tube([(.08, .75, .28), (.1, .5, .45), (.1, .38, .3)], [.05, .04, .035], 5) + tube([(.08, .72, -.3), (.1, .45, -.45), (.1, .3, -.38)], [.06, .04, .035], 5) + cone(.02, .07, 4).at(.03, 1.34, .44)).mx()).c(c) + sum(ico(.05, 0).at(0, 1.33 - i * .09, .4 - i * .045) for i in range(5)).c(s) + tube([(0, .85, -.42), (0, .8, -.58), (0, .5, -.6)], [.04, .06, .015], 5).c(s) + box(.3, .05, .3, .02).at(0, .95, -.02).c(s) + rod((0, .35, 0), (0, 2.75, 0), .025, 5).c("gold")
        o = Obj(cyl(3.6, .2, 24).c("stone_light"))
        p = cyl(3.3, .15, 24).at(0, .2, 0).c("plank") + cyl(.75, 2.5, 12).at(0, .35, 0).c("cream") + sum(box(.36, 1.2, .03).at(0, .9, .74).ry(a) for a in range(0, 360, 60)).c("glass") + sum(box(.4, .15, .06).at(0, .5, .74).ry(a) for a in range(0, 360, 60)).c("gold") + pipe(3.35, 3.2, .5, 24).at(0, 2.85, 0).c("red") + (extrude([(-.42, 0), (.42, 0), (0, -.3)][::-1], .05).at(0, 2.86, 3.3)).rad(24).c("yellow") + sum(ico(.06, 0).at(math.sin(a) * 3.36, 3.12, math.cos(a) * 3.36) for a in np.linspace(0, math.tau, 25)[:-1]).c("glow_yellow") + cone(3.5, 1.4, 24).at(0, 3.35, 0).c("cream").cif("red", lambda x, y, z: int((math.atan2(z, x) + math.pi) / math.tau * 12) % 2 == 0) + ico(.2, 1).at(0, 4.85, 0).c("gold") + extrude([(0, 0), (.6, .15), (0, .3)], .02).at(0, 5.0, 0).c("red")
        o.node("platform", p, (0, 0, 0))
        an = {"platform": spin(1, 12)}
        for i in range(8):
            a = i * math.tau / 8
            r = 2.5 if i % 2 else 1.7
            o.node(f"horse_{i + 1}", horse(("white", "wood", "black", "cream")[i % 4], C[i]).ry(90).at(0, .1, r).ry(math.degrees(a)), (0, 0, 0), "platform")
            an[f"horse_{i + 1}"] = [(j * .75, (0, 0, 0), (0, .16 * (1 if (j + i) % 2 else -1), 0)) for j in range(17)]
        return o.anim("turn", an)
    if k == "drop_tower":
        H = 13
        o = Obj(box(3.6, .3, 3.6).c("concrete") + (box(.14, H, .14).at(.45, .3, .45)).mx().mz().c("blue") + sum((rod((-.45, .3 + i, .45), (.45, 1.3 + i, .45), .04, 4) + rod((-.45, 1.3 + i, .45), (.45, 1.3 + i, .45), .05, 4)).rad(4) for i in range(H)).c("white") + box(1.5, .5, 1.5).at(0, H + .3, 0).c("yellow") + cone(.9, 1.2, 4).ry(45).at(0, H + .8, 0).c("red") + ico(.18, 1).at(0, H + 2.1, 0).c("glow_red"))
        g = pipe(.95, .7, .5, 8).at(0, 1.2, 0).c("red") + (box(.42, .1, .4, .03).at(0, 1.0, 1.15).c("black") + box(.42, .9, .12, .04).at(0, 1.05, .98).c("black") + tube([(-.14, 1.75, 1.02), (-.14, 1.65, 1.25), (0, 1.3, 1.32), (.14, 1.65, 1.25), (.14, 1.75, 1.02)], .035, 4).c("yellow")).rad(8)
        z = (0, 0, 0)
        return o.node("gondola", g, z).anim("drop", {"gondola": [(0, z, z), (5, z, (0, H - 3, 0)), (6.5, z, (0, H - 3, 0)), (7.4, z, (0, 1.2, 0)), (7.8, z, (0, 1.6, 0)), (8.6, z, z), (10, z, z)]})
    if k == "pirate_swing":
        H = 5.2
        hull_ = flip(loft([[(-w, y1, z), (-w * .7, y0, z), (w * .7, y0, z), (w, y1, z)] for z, y0, y1, w in ((-3.2, 2.0, 2.9, .3), (-2.2, 1.2, 2.2, .8), (0, .8, 1.8, .95), (2.2, 1.2, 2.2, .8), (3.2, 2.0, 2.9, .3))])).c("wood")
        s = hull_ + (tube([(.96, 1.85, 0), (.82, 2.25, 2.2), (.3, 2.95, 3.2)], .06, 5) + tube([(.96, 1.85, 0), (.82, 2.25, -2.2), (.3, 2.95, -3.2)], .06, 5)).mx().c("gold") + sum(box(1.4, .5, .1).at(0, 1.75 + abs(z) * .17, z) for z in (-1.8, -1.0, 1.0, 1.8)).c("red") + (rod((.9, 1.8, 1.3), (.7, H, 0), .07, 5) + rod((.9, 1.8, -1.3), (.7, H, 0), .07, 5)).mx().c("yellow") + ico(.3, 1).at(0, 3.0, 3.3).c("gold") + tube([(0, 2.4, -3.1), (0, 3.4, -3.6), (0, 3.8, -3.2)], [.18, .12, .03], 6).c("gold")
        o = Obj((rod((1.5, 0, 2.2), (1.2, H, 0), .15, 7) + rod((1.5, 0, -2.2), (1.2, H, 0), .15, 7)).mx().c("blue") + rod((-1.4, H, 0), (1.4, H, 0), .18, 8).c("steel") + box(4, .2, 6).c("concrete") + (box(.9, .5, 3).at(1.9, .2, 0)).mx().c("plank"))
        return o.node("ship", s, (0, H, 0)).anim("swing", {"ship": [(i * .35, (60 * math.sin(i / 8 * math.tau), 0, 0)) for i in range(9)]})
    if k == "swing_carousel":
        o = Obj(cyl(1.6, .3, 18).c("stone_light") + cyl(.6, 5, 12).at(0, .3, 0).c("red") + sum(torus(.6, .06, 12, 4).at(0, y, 0) for y in (1.2, 2.6, 4.0)).c("gold"))
        top = lathe([(.6, 5.2), (2.4, 5.6), (2.5, 6.1), (0, 6.9)], 16).c("cream").cif("red", lambda x, y, z: y > 6.15) + (extrude([(-.45, 0), (.45, 0), (0, -.35)][::-1], .04).at(0, 5.75, 2.48)).rad(16).c("yellow") + ico(.22, 1).at(0, 7.0, 0).c("gold")
        o.node("top", top, (0, 0, 0))
        an = {"top": spin(1, 6)}
        for i in range(10):
            a = i * 36
            ch = (rod((.18, 2.0, 2.1), (.18, 5.65, 2.1), .012, 3)).mx().c("steel") + box(.42, .06, .36, .02).at(0, 1.6, 2.1).c(C[i % 8]) + box(.42, .4, .05).at(0, 1.62, 1.92).c(C[i % 8]) + (rod((.2, 1.62, 2.1), (.18, 2.0, 2.1), .02, 4)).mx().c("steel")
            q = math.radians(a)
            pv = (math.sin(q) * 2.1, 5.65, math.cos(q) * 2.1)
            o.node(f"seat_{i + 1}", ch.ry(a), pv, "top")
            an[f"seat_{i + 1}"] = [(0, (-28 * math.cos(q), 0, 28 * math.sin(q))), (6, (-28 * math.cos(q), 0, 28 * math.sin(q)))]
        return o.anim("fly", an)
    if k == "teacups":
        o = Obj(cyl(3.8, .2, 28).c("stone_light"))
        o.node("disc", cyl(3.6, .1, 28).at(0, .2, 0).c("cream") + pipe(3.6, 3.4, .11, 28).at(0, .2, 0).c("rose") + lathe([(.3, .3), (.55, .7), (.5, 1.1), (.3, 1.25), (.36, 1.35), (0, 1.5)], 12).c("teal") + tube([(.45, .8, 0), (.8, 1.1, 0), (.9, 1.3, 0)], [.1, .07, .05], 6).c("teal"), (0, 0, 0))
        an = {"disc": spin(1, 10)}
        cup = ridecar("teacup_pink")
        for i in range(6):
            a = i * math.tau / 6
            x, z = math.sin(a) * 2.35, math.cos(a) * 2.35
            m = Mesh(cup.v, cup.f, [("pink", "sky", "yellow", "mint", "lavender", "orange")[i] if c == "pink" else c for c in cup.col], cup.sm) if isinstance(cup.col, list) else cup
            o.node(f"cup_{i + 1}", m.at(x, .3, z), (x, 0, z), "disc")
            an[f"cup_{i + 1}"] = [(j * .75, (0, -90 * j, 0)) for j in range(13)]
        return o.anim("turn", an)
    if k == "spinner_rockets":
        o = Obj(cyl(1.4, .3, 18).c("stone_light") + cyl(.5, 1.9, 12).at(0, .3, 0).c("purple"))
        o.node("hub", cyl(.7, .4, 12).at(0, 2.0, 0).c("yellow") + ico(.45, 2).at(0, 2.8, 0).c("cyan") + torus(.75, .05, 18, 4).rx(18).at(0, 2.8, 0).c("gold"), (0, 0, 0))
        an = {"hub": spin(1, 7)}
        rk = lambda c: tube([(0, 0, -.7), (0, 0, -.3), (0, 0, .4), (0, 0, .95)], [.2, .3, .28, .02], 10).c("white").cif(c, lambda x, y, z: z > .4) + (extrude([(0, 0), (.4, -.3), (.4, -.5), (0, -.35)][::-1], .05).rx(90).at(.22, 0, -.2).c(c)).mx() + extrude([(0, 0), (-.35, .35), (-.55, .35), (-.4, 0)], .05).ry(-90).at(0, .2, -.2).c(c) + box(.36, .06, .5).at(0, .27, -.05).c("black") + box(.34, .3, .07).at(0, .28, -.3).c(c) + cone(.15, .4, 7).rx(-90).at(0, 0, -.7).c("glow_orange")
        for i in range(6):
            a = i * 60
            q = math.radians(a)
            pv = (math.sin(q) * .6, 2.2, math.cos(q) * .6)
            o.node(f"arm_{i + 1}", (rod((0, 2.2, .6), (0, 2.2, 3.0), .07, 6).c("steel") + rk(C[i]).ry(90).at(0, 2.45, 3.1)).ry(a), pv, "hub")
            lift = lambda d: (-d * math.cos(q), 0, d * math.sin(q))
            an[f"arm_{i + 1}"] = [(0, lift(0)), (1.75, lift(18 if i % 2 else 8)), (3.5, lift(6)), (5.25, lift(8 if i % 2 else 18)), (7, lift(0))]
        return o.anim("fly", an)
    if k == "pendulum":
        H = 7
        o = Obj((rod((2.6, 0, 1.6), (0, H, .7), .16, 7) + rod((2.6, 0, -1.6), (0, H, -.7), .16, 7)).mx().c("green") + rod((0, H, -.9), (0, H, .9), .3, 10).c("steel") + box(6.5, .25, 5).c("concrete"))
        o.node("arm", rod((0, H, 0), (0, 1.9, 0), .2, 8).c("yellow") + cyl(.3, 1.4, 8).at(0, H + .2, 0).c("charcoal"), (0, H, 0))
        o.node("ring", pipe(1.5, 1.25, .25, 18).at(0, 1.7, 0).c("purple") + rod((-1.3, 1.85, 0), (1.3, 1.85, 0), .08, 5).c("purple") + rod((0, 1.85, -1.3), (0, 1.85, 1.3), .08, 5).c("purple") + (box(.36, .08, .34).at(0, 1.35, 1.7).c("black") + box(.36, .75, .1).at(0, 1.4, 1.54).c("black") + tube([(-.12, 2.0, 1.56), (0, 1.6, 1.82), (.12, 2.0, 1.56)], .03, 4).c("yellow")).rad(12), (0, 1.85, 0), "arm")
        return o.anim("swing", {"arm": [(i * .4, (0, 0, 75 * math.sin(i / 8 * math.tau))) for i in range(9)], "ring": spin(1, 3.2)})
    if k == "helter_skelter":
        P = [(math.sin(a) * (2.0 - .55 * a / (math.tau * 3)), .4 + 5.2 * a / (math.tau * 3), math.cos(a) * (2.0 - .55 * a / (math.tau * 3))) for a in np.linspace(0, math.tau * 3, 64)]
        return lathe([(1.5, 0), (1.0, 6.2), (0, 6.2)], 16).c("cream").cif("red", lambda x, y, z: int((math.atan2(z, x) + math.pi) / math.tau * 16) % 2 == 0) + sweep(P, [(-.38, 0), (.38, 0), (.42, .22), (.36, .22), (.32, .07), (-.32, .07), (-.36, .22), (-.42, .22)]).c("yellow") + cyl(1.3, .12, 16).at(0, 6.1, 0).c("blue") + (cyl(.05, 1.3, 5).at(0, 6.2, 1.15)).rad(8).c("white") + cone(1.5, 1.6, 16).at(0, 7.4, 0).c("red") + ico(.15, 1).at(0, 9.05, 0).c("gold") + box(.8, 1.4, .1).at(0, 0, -1.42).c("black") + box(1.2, .1, 1.6).at(.3, .3, 2.2).c("yellow")
    if k == "haunted_house":
        w = lambda x, y, c="glow_yellow": box(.7, 1.0, .06).at(x, y, 2.52).c("black") + box(.24, .4, .08).at(x - .15, y + .08, 2.52).c(c) + box(.24, .4, .08).at(x + .15, y + .08, 2.52).c(c) + box(.24, .35, .08).at(x + .15, y + .55, 2.52).c(c) + box(1.0, .1, .08).rz(12).at(x, y + .5, 2.56).c("wood")
        return box(8, 3.2, 5).c("purple") + box(8.4, .25, 5.4).at(0, 3.2, 0).c("charcoal") + hip(8.2, 1.6, 5.2, .3).at(0, 3.4, 0).c("charcoal") + box(2.4, 5.4, 2.2).at(-2.6, 0, 1.6).c("purple") + cone(2.0, 2.6, 4).ry(45).at(-2.6, 5.4, 1.6).c("charcoal") + w(2.6, 1.6, "glow_green").at(0, 0, 0) + w(-2.6, 3.6).at(0, 0, .2) + w(-2.6, 1.4, "glow_green").at(0, 0, .2) + ico(1.0, 2).sc(1.3, 1.3, .4).at(.6, 1.35, 2.5).c("bone") + (ico(.26, 1).sc(1, 1.2, .4).at(.5, 0, 0)).mx().at(.6, 2.0, 2.84).c("black") + cone(.12, .24, 4).at(.6, 1.52, 2.9).c("black") + box(1.4, 1.2, .3).at(.6, 0, 2.85).c("black") + sum(box(.16, .22, .1).at(.6 + (i - 2.5) * .24, 1.08, 2.98) for i in range(6)).c("bone") + text("SPOOKY", .7, .08).at(1.2, 3.55, 2.75).c("glow_green") + (box(.2, .6, .1).at(3.9, 0, 3.3) + box(1.0, .08, .06).at(3.4, .4, 3.3)).c("wood") + track([(.35, .3, 2.6), (.35, .3, 4.4)], c="iron", rail="steel")
    if k == "water_slide":
        P = curve([(0, 5.0, -3), (0, 4.8, -1.8), (2.0, 4.0, -.5), (2.2, 3.1, 1.8), (0, 2.4, 2.6), (-1.8, 1.7, 1.2), (-1.4, 1.0, -.6), (-1.0, .55, -2.0), (-1.0, .45, -3.2)], 2)
        ha = np.linspace(-math.pi * .5, math.pi * .5, 8)
        prof = [(math.sin(a) * .55, .55 - math.cos(a) * .55) for a in ha] + [(math.sin(a) * .47, .55 - math.cos(a) * .47) for a in ha[::-1]]
        return sweep(P, prof).c("cyan") + sweep(P, [(-.3, .1), (.3, .1), (.3, .14), (-.3, .14)]).c("water") + box(1.8, .15, 1.6).at(0, 4.8, -3.7).c("plank") + (box(.12, 4.8, .12).at(.8, 0, .7)).mx().mz().at(0, 0, -3.7).c("yellow") + (rod((.85, 4.95, -4.4), (.85, 5.9, -4.4), .04, 4) + rod((.85, 5.9, -4.4), (.85, 5.9, -3.0), .04, 4) + rod((.85, 4.95, -3.0), (.85, 5.9, -3.0), .04, 4)).mx().c("yellow") + sum(box(.9, .06, .3).at(0, .3 + i * .3, -7.3 + i * .18) for i in range(16)).c("plank") + (beam((.45, .1, -7.4), (.45, 4.9, -4.5), .08, .2)).mx().c("yellow") + sum(rod(p, (p[0], 0, p[2]), .07, 5) for p in P[6::6] if p[1] > .9).c("white") + (pipe(1.6, 1.45, .5, 18).c("blue") + cyl(1.5, .4, 18).c("water")).at(-1.0, 0, -4.4)
    if k == "bouncy_castle":
        t = lambda x, z: cyl(.42, 2.4, 10).at(x, 0, z).c("blue") + cone(.55, .9, 10).at(x, 2.4, z).c("red") + sum(torus(.42, .06, 10, 5).at(x, y, z) for y in (.6, 1.2, 1.8)).c("yellow")
        return box(4, .5, 4, .15).c("yellow") + sum(tube([(x, .5, -1.8), (x, .5, 1.8)], .2, 8) for x in np.linspace(-1.6, 1.6, 7)).c("orange") + t(1.75, 1.75) + t(-1.75, 1.75) + t(1.75, -1.75) + t(-1.75, -1.75) + (box(.35, 1.4, 3.1, .12).at(1.75, .4, 0)).mx().c("green") + box(3.1, 1.4, .35, .12).at(0, .4, -1.75).c("green") + box(3.0, .35, .7, .12).at(0, 0, 2.3).c("red") + tube([(math.cos(a) * 1.6, 2.2 + math.sin(a) * 1.1, 1.75) for a in np.linspace(0, math.pi, 13)], .25, 8).c("pink") + extrude(star(5, .4, .17), .12, .03).at(0, 3.35, 2.0).c("yellow")
    if k == "observation_tower":
        o = Obj(cyl(2.2, .4, 18).c("concrete") + cyl(.6, 14, 14, .45).at(0, .4, 0).c("white") + cyl(.08, 2, 6).at(0, 14.4, 0).c("red") + sum(torus(.58 - i * .03, .05, 14, 4).at(0, 2 + i * 3, 0) for i in range(4)).c("blue"))
        z = (0, 0, 0)
        return o.node("cabin", pipe(2.0, .75, .15, 18).at(0, .6, 0).c("blue") + pipe(1.9, 1.84, 1.3, 18).at(0, .75, 0).c("glass_blue") + pipe(2.0, .75, .15, 18).at(0, 2.05, 0).c("blue") + pipe(1.95, .7, .02, 18).at(0, 2.2, 0).c("white") + (box(.08, 1.3, .08).at(0, .75, 1.88)).rad(9).c("white"), z).anim("ride", {"cabin": [(0, z, z), (6, (0, 180, 0), (0, 10, 0)), (9, (0, 270, 0), (0, 10, 0)), (15, (0, 360, 0), z)]})
    if k == "gravity_wheel":
        o = Obj(cyl(2.4, .4, 24).c("charcoal") + (box(.3, 1.6, .8).at(2.3, 0, 0)).rad(4).c("steel"))
        return o.node("drum", cyl(2.6, .15, 24).at(0, 1.2, 0).c("steel") + pipe(2.7, 2.55, 1.9, 24).at(0, 1.2, 0).c("cyan").cif("purple", lambda x, y, z: int((math.atan2(z, x) + math.pi) / math.tau * 12) % 2 == 0) + (box(.5, 1.6, .08).at(0, 1.4, -2.48).c("red")).rad(12) + torus(2.65, .08, 24, 5).at(0, 3.1, 0).c("glow_yellow") + (ico(.08, 0).at(0, 2.9, 2.74)).rad(24).c("glow_pink"), (0, 0, 0)).anim("spin", {"drum": spin(1, 2)})
    if k == "tunnel_of_love":
        big = extrude(HEART, .6).sc(5.0, 5.0, 1)
        lo = float(big.lo[1])
        return big.at(0, -lo - .6, 0).c("rose") + extrude(HEART, .7).sc(4.2, 4.2, 1).at(0, -lo * .84 - .2, .02).c("pink") + extrude([(-1.1, 0), (1.1, 0), (1.1, 1.2)] + [(math.cos(a) * 1.1, 1.2 + math.sin(a) * 1.1) for a in np.linspace(.3, math.pi - .3, 7)] + [(-1.1, 1.2)], .8).at(0, 0, .02).c("black") + box(7, .3, 4).at(0, -.3, 1.5).c("grass") + box(2.0, .06, 3.6).at(0, 0, 1.9).c("water") + (box(.25, .25, 3.6).at(1.15, 0, 1.9)).mx().c("marble") + ridecar("swan_boat").sc(.7).at(0, 0, 2.4) + text("LOVE", .75, .1).at(0, 2.75, .4).c("red") + (ico(.45, 1).at(2.4, .2, 1.2).c("leaf") + ico(.12, 0).at(2.3, .55, 1.6).c("red") + ico(.12, 0).at(2.65, .4, 1.55).c("pink")).mx()
    o = Obj(box(1.6, .06, 5).c("grass") + (box(.12, .16, 5).at(.8, 0, 0)).mx().c("wood") + (box(1.72, .16, .12).at(0, 0, 2.5)).mz().c("wood") + cyl(.09, .08, 10).at(0, 0, -2.0).c("black") + cyl(.02, .9, 5).at(0, 0, -2.0).c("white") + extrude([(0, 0), (.3, .1), (0, .2)], .01).at(0, .7, -2.0).c("red") + loft([[(x * w, y, z * w) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, w in ((0, .62), (1.5, .42))]).c("cream") + cone(.62, .5, 4).ry(45).at(0, 1.5, 0).c("red") + box(.35, .3, 1.3).at(0, .02, 0).c("black") + ico(.045, 1).at(.2, .1, 1.8).c("white") + box(.7, .02, .1).at(0, .06, 2.1).c("white"))
    return o.node("sails", sum((box(.05, 1.0, .03).c("wood") + box(.24, .75, .015).at(.1, .22, 0).c("white")).rz(a) for a in (0, 90, 180, 270)).at(0, 1.35, .56) + cyl(.07, .12, 8).rx(90).at(0, 1.35, .5).c("red"), (0, 1.35, .56)).anim("turn", {"sails": spin(2, 4)})


@model("fair carnival theme park stall game", v={n: dict(k=n) for n in ("ticket_booth", "gate", "popcorn_cart", "cotton_candy_cart", "hotdog_cart", "ice_cream_cart", "balloon_cart", "duck_shoot", "ring_toss", "can_knockdown", "strength_tester", "prize_wheel", "photo_board", "whack_mole", "dunk_tank", "prize_shelf", "fortune_teller", "queue_barrier", "turnstile", "map_board", "bench_fair", "bin_clown", "lamp_fair", "string_lights", "flag_pole_fair", "loudspeaker", "face_paint_stand", "claw_prize_bear")}, limit=10000)
def fair(k):
    def awn(w, d, a="red", b="white", n=8):
        return sum(box(w / n, .05, d).rx(14).at(-w / 2 + w / n * (i + .5), 0, 0).c(a if i % 2 else b) + extrude([(-w / n / 2, 0), (w / n / 2, 0), (w / n / 2, -.14), (0, -.22), (-w / n / 2, -.14)][::-1], .02).at(-w / 2 + w / n * (i + .5), -d * .121 + .02, d * .485).c(a if i % 2 else b) for i in range(n))
    def cart(c, sign, a="red"):
        w = pipe(.32, .26, .05, 16).at(0, -.025, 0).rz(-90).c("wood_dark") + sum(rod((0, 0, 0), (0, math.cos(q) * .28, math.sin(q) * .28), .018, 4) for q in np.linspace(0, math.tau, 9)[:-1]).c("gold")
        return box(1.5, .75, .8, .02).at(0, .35, 0).c(c) + box(1.6, .06, .9).at(0, 1.1, 0).c("white") + (w.at(.62, .32, .45) + cyl(.03, 1.2, 6).at(.7, 1.1, .35) + cyl(.03, 1.2, 6).at(.7, 1.1, -.35)).mx() + awn(1.8, 1.2, a).at(0, 2.35, 0) + (tube([(-.75, .8, -.3), (-1.1, .95, -.3)], .025, 5) + tube([(-.75, .8, .3), (-1.1, .95, .3)], .025, 5) + rod((-1.1, .95, -.3), (-1.1, .95, .3), .025, 5)).c("steel") + text(sign, .22, .02).at(0, .62, .41).c("yellow")
    def booth(w, d, c, sign, a="red"):
        return box(w, .95, .12).at(0, 0, d / 2).c(c) + (box(.12, .95, d).at(w / 2 - .06, 0, 0) + box(.1, 2.5, .1).at(w / 2 - .06, 0, d / 2) + box(.1, 2.7, .1).at(w / 2 - .06, 0, -d / 2)).mx().c(c) + box(w, 2.6, .08).at(0, 0, -d / 2).c(c) + box(w + .1, .06, .45).at(0, .95, d / 2 - .1).c("wood_light") + awn(w + .4, d + .8, a).at(0, 2.75, 0) + box(w, .45, .06).at(0, 2.9, d / 2 - .1).c("yellow") + text(sign, .3, .03).at(0, 2.97, d / 2 - .05).c("red")
    if k == "ticket_booth":
        return box(1.6, 1.0, 1.6, .03).c("red") + (box(.12, 1.5, .12).at(.74, 1.0, .74)).mx().mz().c("white") + box(1.5, 1.4, 1.5).at(0, 1.0, 0).c("glass") + box(1.7, .06, .3).at(0, 1.0, .85).c("white") + box(1.75, .3, 1.75).at(0, 2.4, 0).c("yellow") + text("TICKETS", .2, .02).at(0, 2.45, .88).c("red") + cone(1.25, .8, 4).ry(45).at(0, 2.7, 0).c("red") + ico(.1, 1).at(0, 3.52, 0).c("gold") + (box(.2, 1.0, .03).at(0, 0, .8).cen(4, .4)).c("white") + cyl(.12, .02, 10).rx(90).at(0, 1.6, .76).c("steel")
    if k == "gate":
        tw = lambda x: cyl(.9, 4.5, 14).at(x, 0, 0).c("cream") + cone(1.2, 1.8, 14).at(x, 4.5, 0).c("blue") + ico(.14, 1).at(x, 6.35, 0).c("gold") + sum(torus(.9, .07, 14, 4).at(x, y, 0) for y in (.4, 3.0, 4.4)).c("red") + box(.5, .9, .1).at(x, 1.6, .88).c("blue_dark")
        return tw(3.4) + tw(-3.4) + tube([(math.cos(a) * 3.4, 3.4 + math.sin(a) * 1.7, 0) for a in np.linspace(0, math.pi, 17)], .3, 8).c("red") + (box(6.0, .95, .3).at(0, 3.5, 0)).c("yellow") + text("FUN PARK", .65, .08).at(0, 3.65, .19).c("red") + sum(ico(.09, 0).at(math.cos(a) * 3.4, 3.4 + math.sin(a) * 1.7, .32) for a in np.linspace(.1, math.pi - .1, 19)).c("glow_yellow") + extrude(star(5, .5, .22), .15, .03).at(0, 5.5, .1).c("gold") + (rod((-2.4, .95, 0), (-.9, .95, 0), .04, 5) + rod((-.9, 0, 0), (-.9, 1.0, 0), .06, 6)).mx().c("steel")
    if k == "popcorn_cart":
        return cart("red", "POPCORN") + box(.9, .85, .6).at(0, 1.16, 0).c("glass") + box(.96, .08, .66).at(0, 2.0, 0).c("red") + box(.86, .25, .56).at(0, 1.17, 0).c("cream") + sum(ico(.05, 0).at(math.sin(i * 2.4) * .38, 1.42, math.cos(i * 3.1) * .24) for i in range(26)).c("wheat") + cyl(.15, .15, 10).at(0, 1.72, 0).c("steel")
    if k == "cotton_candy_cart":
        cc = lambda c: cone(.03, .25, 6).rx(180).at(0, .25, 0).c("white") + ico(.12, 1).sc(1, 1.2, 1).at(0, .32, 0).c(c)
        return cart("pink", "CANDY", "hotpink") + cyl(.35, .18, 16).at(-.25, 1.16, 0).c("steel") + pipe(.42, .4, .2, 16).at(-.25, 1.3, 0).c("glass") + ico(.16, 1).sc(1.5, .5, 1.5).at(-.25, 1.36, 0).c("pink") + sum(cc(c).at(x, 1.25, z) for x, z, c in ((.4, .2, "pink"), (.6, 0, "sky"), (.4, -.2, "lavender")))
    if k == "hotdog_cart":
        hd = box(.22, .06, .08, .025).c("bread") + tube([(-.13, .06, 0), (0, .055, 0), (.13, .06, 0)], .025, 6).c("red_dark") + tube([(-.1 + i * .033, .088, .012 * (-1) ** i) for i in range(7)], .006, 3).c("yellow")
        return cart("orange", "HOT DOG", "yellow") + box(.7, .15, .5).at(-.3, 1.16, 0).c("steel") + sum(tube([(-.5 + i * .1, 1.33, -.18), (-.5 + i * .1, 1.33, .18)], .03, 6) for i in range(5)).c("red_dark") + hd.at(.4, 1.16, .15) + hd.at(.4, 1.16, -.1) + sum(cone(.035, .2, 7).at(x, 1.16, .32).c(c) for x, c in ((.62, "red"), (.7, "yellow")))
    if k == "ice_cream_cart":
        cn = cone(.18, .5, 10).rx(180).at(0, .5, 0).c("bread") + ico(.2, 1).at(0, .58, 0).c("pink") + ico(.16, 1).at(0, .8, 0).c("cream") + ico(.05, 1).at(0, .98, 0).c("red")
        return cart("sky", "ICE CREAM", "blue") + (cyl(.14, .05, 12).at(0, 1.15, 0).c("steel") + dome(.12, 10, 2, .06).at(0, 1.19, 0).c("chocolate")).cen(4, .33) + cn.at(1.02, .75, .2)
    if k == "balloon_cart":
        m = box(.8, .5, .6, .02).at(0, .25, 0).c("purple") + (cyl(.2, .06, 12).at(0, -.03, 0).rz(-90).at(.44, .2, 0).c("black")).mx() + cyl(.12, .8, 9).at(0, .75, 0).c("green") + rod((-.5, .7, 0), (-.4, .7, 0), .02, 4).c("steel")
        for i in range(14):
            x, y, z = math.sin(i * 2.4) * (.2 + .035 * i), 2.6 + (i % 4) * .28, math.cos(i * 2.4) * (.2 + .035 * i)
            m += ico(.2, 1).sc(1, 1.2, 1).at(x, y, z).c(C[i % 8]) + rod((0, 1.5, 0), (x, y - .23, z), .005, 3).c("white")
        return m
    if k == "duck_shoot":
        dk = ico(.12, 1).sc(1.3, .8, .7).c("yellow") + ico(.07, 1).at(.12, .12, 0).c("yellow") + cone(.025, .06, 5).rz(-90).at(.18, .12, 0).c("orange") + ico(.012, 0).at(.14, .15, .055).c("black") + cyl(.05, .01, 12).rx(90).at(0, 0, .085).c("red")
        o = Obj(booth(3, 2, "blue", "DUCK SHOOT") + sum(box(2.8, .35, .06).at(0, .75 + i * .55, -.5 - i * .2).c(c) for i, c in enumerate(("water", "sky", "water"))) + (box(.05, .05, .6).at(.5, 1.08, .8).c("black") + box(.05, .15, .08).at(.5, .98, .6).c("wood")).mx())
        for i in range(3):
            o.node(f"ducks_{i + 1}", sum(dk.at(-1.0 + j * .62, 1.2 + i * .55, -.55 - i * .2) for j in range(4)), (0, 0, 0))
        z = (0, 0, 0)
        return o.anim("move", {f"ducks_{i + 1}": [(0, z, (-.15 * (-1) ** i, 0, 0)), (1, z, (.15 * (-1) ** i, .05, 0)), (2, z, (-.15 * (-1) ** i, 0, 0))] for i in range(3)})
    if k == "ring_toss":
        bt = lathe([(.05, 0), (.05, .16), (.018, .24), (.018, .3), (0, .3)], 9)
        return booth(3, 2, "green", "RING TOSS") + box(1.8, .5, 1.1).at(0, .3, -.3).c("wood") + sum(bt.at(-.7 + i * .2, .8, -.7 + j * .2).c(("glass_green", "glass_amber", "glass_blue")[(i + j) % 3]) for i in range(8) for j in range(5)) + sum(torus(.06, .012, 10, 4).at(x, 1.02, z).c(c) for x, z, c in ((-.8, .85, "red"), (-.6, .9, "yellow"), (.7, .85, "blue"))) + torus(.06, .012, 10, 4).rx(12).at(-.1, 1.02, -.3).c("red")
    if k == "can_knockdown":
        cn = cyl(.07, .17, 12).c("silver") + pipe(.0715, .06, .1, 12).at(0, .035, 0).c("red")
        return booth(3, 2, "orange", "CAN SMASH", "blue") + (box(.7, .8, .3).at(0, .3, -.6)).cen(3, .95).c("wood") + (sum(cn.at((j - (2 - i) / 2) * .15, 1.1 + i * .172, -.6) for i in range(3) for j in range(3 - i))).cen(3, .95) + sum(ico(.045, 1).at(-.9 + i * .1, 1.05, .9) for i in range(4)).c("white")
    if k == "strength_tester":
        o = Obj(box(.9, .2, .9).c("red") + cyl(.22, .12, 12).at(0, .2, .2).c("black") + box(.5, 3.6, .12).at(0, .2, -.3).c("yellow") + box(.12, 3.2, .02).at(0, .4, -.235).c("black") + sum(box(.36, .03, .02).at(0, .6 + i * .32, -.235).c(("green", "green", "yellow", "yellow", "orange", "orange", "red", "red", "red")[i]) for i in range(9)) + dome(.3, 14, 3, .2).rx(90).at(0, 4.0, -.28).c("gold") + extrude(star(8, .5, .3), .08).at(0, 4.0, -.35).c("red") + text("HIT", .22, .02).at(0, .3, .46).c("white") + cyl(.03, 1.1, 6).rz(20).at(.75, 0, .1).c("wood") + cyl(.13, .35, 10).at(0, -.17, 0).rz(-70).at(.38, 1.08, .1).c("wood_dark"))
        z = (0, 0, 0)
        return o.node("puck", box(.2, .12, .06, .01).at(0, .45, -.2).c("glow_red"), z).anim("hit", {"puck": [(0, z, z), (.45, z, (0, 3.2, 0)), (.6, z, (0, 3.2, 0)), (1.4, z, z)]})
    if k == "prize_wheel":
        o = Obj((rod((.6, 0, .3), (0, 1.5, -.05), .05, 6) + rod((.6, 0, -.4), (0, 1.5, -.1), .05, 6)).mx().c("wood_dark") + extrude([(-.08, .16), (.08, .16), (0, -.04)], .04).at(0, 2.32, .08).c("red"))
        n = 12
        w = sum(extrude([(0, 0)] + [(math.sin(a) * .8, math.cos(a) * .8) for a in np.linspace(i * math.tau / n, (i + 1) * math.tau / n, 3)][::-1], .06).c(C[i % 6]) for i in range(n)) + torus(.8, .04, 24, 5).rx(90).c("gold") + sum(ico(.025, 0).at(math.sin(a) * .77, math.cos(a) * .77, .04) for a in np.linspace(0, math.tau, n + 1)[:-1]).c("white") + cyl(.12, .06, 12).rx(90).at(0, 0, .02).c("gold") + sum(ico(.05, 0).sc(1, 1, .3).at(math.sin(a) * .55, math.cos(a) * .55, .035) for a in np.linspace(math.pi / n, math.tau + math.pi / n, n + 1)[:-1]).c("white")
        return o.node("wheel", w.at(0, 1.5, 0), (0, 1.5, 0)).anim("spin", {"wheel": [(0, (0, 0, 0)), (.2, (0, 0, -120)), (.42, (0, 0, -240)), (.68, (0, 0, -360)), (1.0, (0, 0, -480)), (1.5, (0, 0, -600)), (2.4, (0, 0, -705))]})
    if k == "photo_board":
        return flip(extrude([(-.9, .1), (.9, .1), (.9, 2.1), (-.9, 2.1)], .06)).c("sky") + box(1.8, .5, .07).at(0, .1, 0).c("green") + (cyl(.16, .075, 16).at(0, -.0375, 0).rx(90).at(.4, 1.5, 0).c("black") + box(.5, .75, .075, .02).at(.4, .55, 0).c("red") + torus(.17, .03, 16, 4).rx(90).at(.4, 1.5, .02).c("hair_brown") + (box(.1, .5, .075).rz(30).at(.7, .8, 0)).c("red")) + (cyl(.16, .075, 16).at(0, -.0375, 0).rx(90).at(-.4, 1.5, 0).c("black") + extrude([(-.3, 0), (.3, 0), (.12, .7), (-.12, .7)], .075).at(-.4, .55, 0).c("pink") + torus(.17, .03, 16, 4).rx(90).at(-.4, 1.5, .02).c("yellow") + (cone(.05, .12, 4).cen(3, .1)).at(-.4, 1.66, 0).c("gold")) + (rod((.8, 1.4, -.03), (.8, 0, -.7), .04, 5)).mx().c("wood") + text("SMILE", .22, .02).at(0, .22, .04).c("white")
    if k == "whack_mole":
        ml = ico(.1, 1).sc(1, 1.3, 1).c("wood") + ico(.025, 0).at(0, .03, .1).c("pink") + (ico(.015, 0).at(.035, .07, .085)).mx().c("black") + box(.03, .03, .01).at(0, -.02, .098).c("white")
        o = Obj(box(1.2, .8, .9, .04).c("green") + box(1.24, .06, .94).at(0, .8, 0).c("leaf_light") + box(1.2, 1.0, .12, .03).at(0, .8, -.42).c("red") + text("WHACK", .2, .02).at(0, 1.45, -.35).c("yellow") + sum(torus(.12, .02, 12, 4).at(x, .865, z).c("dirt") + cyl(.115, .01, 12).at(x, .857, z).c("black") for x in (-.38, 0, .38) for z in (.22, -.12)) + cyl(.018, .35, 6).rz(-60).at(.2, .98, .42).c("wood") + cyl(.07, .18, 10).at(0, -.09, 0).rz(30).at(.53, 1.15, .42).c("red"))
        z = (0, 0, 0)
        an = {}
        for i in range(6):
            x, w = (-.38, 0, .38)[i % 3], (.22, -.12)[i // 3]
            o.node(f"mole_{i + 1}", ml.at(x, .92, w), z)
            t = i * .5
            an[f"mole_{i + 1}"] = [(0, z, (0, -.24, 0))] + ([(t, z, (0, -.24, 0))] if t else []) + [(t + .15, z, z), (t + .6, z, z), (t + .75, z, (0, -.24, 0)), (3.5, z, (0, -.24, 0))]
        return o.anim("pop", an)
    if k == "dunk_tank":
        o = Obj(box(2.0, .3, 1.6).c("blue") + box(1.9, 1.3, 1.5).at(0, .3, 0).c("glass_blue") + box(1.84, 1.0, 1.44).at(0, .3, 0).c("water") + (box(.08, 2.6, .08).at(.96, 0, .76)).mx().mz().c("white") + box(2.0, 1.3, .06).at(0, 1.5, -.78).c("yellow") + text("DUNK", .4, .03).at(0, 2.0, -.74).c("red") + rod((.95, 1.8, .2), (1.7, 1.8, .2), .04, 5).c("steel") + cyl(.28, .05, 16).rx(90).at(1.8, 1.8, .2).c("white") + cyl(.19, .06, 16).rx(90).at(1.8, 1.8, .2).c("red") + cyl(.09, .07, 12).rx(90).at(1.8, 1.8, .2).c("yellow"))
        return o.node("seat", box(.7, .06, .4).at(0, 1.62, 0).c("wood") + box(.06, .06, .9).at(0, 1.58, -.3).c("steel"), (0, 1.62, -.2)).anim("drop", {"seat": [(0, (0, 0, 0)), (.15, (85, 0, 0)), (1.5, (85, 0, 0)), (2, (0, 0, 0))]})
    bear = lambda c: ico(.12, 1).sc(1, 1.1, .9).at(0, .12, 0).c(c) + ico(.09, 1).at(0, .29, .01).c(c) + ico(.04, 1).at(0, .27, .085).c("cream") + ico(.014, 0).at(0, .285, .125).c("black") + (ico(.035, 1).at(.07, .37, 0).c(c) + ico(.045, 1).sc(1, 1, 1.5).at(.08, .04, .1).c(c) + ico(.04, 1).sc(1, 1.6, 1).at(.12, .17, .04).c(c) + ico(.012, 0).at(.035, .32, .08).c("black")).mx()
    if k == "prize_shelf":
        return box(2.4, 2.2, .06).at(0, 0, -.25).c("purple") + sum(box(2.4, .05, .5).at(0, y, 0) for y in (0, .7, 1.4)).c("wood_light") + (box(.06, 2.2, .5).at(1.2, 0, 0)).mx().c("wood_light") + sum(bear(C[(i * 3 + j) % 8]).at(-.84 + i * .56, .05 + j * .7, 0) for i in range(4) for j in range(3))
    if k == "claw_prize_bear":
        return bear("pink").sc(1.6) + extrude(HEART, .03).sc(.12, .12, 1).at(0, .22, .18).c("red") + (extrude([(0, 0), (.09, .05), (.09, -.05)], .03)).mx().at(0, .37, .13).c("red")
    if k == "fortune_teller":
        return box(.9, .9, .8, .02).c("purple") + box(.86, 1.1, .76).at(0, .9, 0).c("glass") + (box(.06, 1.1, .06).at(.42, .9, .37)).mx().mz().c("gold") + box(1.0, .35, .9, .02).at(0, 2.0, 0).c("purple") + text("FORTUNE", .15, .02).at(0, 2.1, .46).c("gold") + box(.4, .4, .28, .06).at(0, .92, -.1).c("maroon") + box(.22, .24, .22, .05).at(0, 1.35, -.1).c("skin3") + ico(.16, 1).sc(1, .8, 1).at(0, 1.62, -.1).c("teal") + ico(.03, 0).at(0, 1.64, .04).c("glow_red") + (ico(.018, 0).at(.05, 1.48, .015)).mx().c("black") + box(.16, .09, .05, .01).at(0, 1.36, .0).c("black") + (tube([(.2, 1.2, -.1), (.28, 1.02, .05), (.12, 1.0, .18)], [.06, .05, .035], 6)).mx().c("maroon") + ico(.1, 2).at(0, 1.05, .2).c("glow_cyan") + cyl(.07, .05, 10).at(0, .92, .2).c("gold") + box(.16, .03, .02).at(.2, .7, .41).c("black") + extrude(star(5, .12, .05), .02).at(-.2, .55, .41).c("gold")
    if k == "queue_barrier":
        return (cyl(.18, .05, 12).at(1, 0, 0) + cyl(.03, .95, 7).at(1, 0, 0) + ico(.06, 1).at(1, 1.0, 0)).mx().c("gold") + tube([(-1, .85, 0), (-.5, .62, 0), (0, .55, 0), (.5, .62, 0), (1, .85, 0)], .035, 6).c("red")
    if k == "turnstile":
        o = Obj((box(.25, 1.0, 1.0, .03).at(.55, 0, 0)).mx().c("steel") + (box(.27, .05, 1.02).at(.55, 1.0, 0)).mx().c("red") + box(.02, .1, .15).at(.42, .85, .2).c("glow_green"))
        return o.node("arms", ico(.07, 1).at(-.4, .85, 0).c("charcoal") + rod((-.4, .85, 0), (.32, .85, 0), .02, 5).c("silver") + rod((-.4, .85, 0), (-.05, .45, .45), .02, 5).c("silver") + rod((-.4, .85, 0), (-.05, .45, -.45), .02, 5).c("silver"), (-.4, .85, 0)).anim("turn", {"arms": [(0, (0, 0, 0)), (.25, (60, 0, 0)), (.5, (0, 0, 0))]})
    if k == "map_board":
        return (box(.1, 1.9, .1).at(.8, 0, 0)).mx().c("wood_dark") + box(1.7, 1.1, .06).at(0, .75, .03).c("leaf_light") + (box(1.8, .06, .1).at(0, .72, .03) + box(1.8, .06, .1).at(0, 1.83, .03)).c("wood") + tube([(-.7, .9, .065), (-.3, 1.2, .065), (.1, 1.1, .065), (.4, 1.5, .065), (.7, 1.6, .065)], .02, 4).c("sand") + cyl(.18, .01, 14).rx(90).at(-.35, 1.5, .062).c("water") + sum((box(.12, .1, .02) + extrude([(-.08, .1), (.08, .1), (0, .18)], .02)).at(x, y, .07).c(c) for x, y, c in ((-.55, 1.05, "red"), (.15, 1.25, "purple"), (.55, 1.2, "blue"), (.3, .85, "orange"))) + cone(.04, .1, 7).rx(180).at(.05, 1.12, .1).c("red") + ico(.045, 1).at(.05, 1.14, .1).c("red") + roof(2.0, .3, .4, .05, .1).at(0, 1.95, 0).c("red")
    if k == "bench_fair":
        return sum(box(1.6, .05, .11).at(0, .42, .12 - i * .13).c(C[i]) for i in range(3)) + sum(box(1.6, .11, .04).rx(-8).at(0, .56 + i * .15, -.24 - i * .02).c(C[3 + i]) for i in range(3)) + (tube([(.65, 0, .2), (.65, .42, .16), (.65, .42, -.2), (.65, .95, -.28)], .03, 5) + rod((.65, .42, -.18), (.65, 0, -.28), .03, 5)).mx().c("white")
    if k == "bin_clown":
        return cyl(.32, .85, 14).c("blue").cif("yellow", lambda x, y, z: int((math.atan2(z, x) + math.pi) / math.tau * 14) % 2 == 0) + ico(.36, 2).at(0, 1.12, 0).c("white") + cyl(.16, .3, 12).rx(90).at(0, 1.05, .1).c("black") + torus(.17, .04, 14, 5).rx(90).at(0, 1.05, .36).c("red") + ico(.07, 1).at(0, 1.27, .36).c("red") + (ico(.045, 1).sc(1, 1.4, .5).at(.13, 1.32, .29).c("black") + ico(.16, 1).at(.34, 1.25, -.02).c("orange")).mx() + cone(.18, .4, 10).at(0, 1.44, 0).c("yellow") + ico(.05, 1).at(0, 1.86, 0).c("red")
    if k == "lamp_fair":
        return cyl(.2, .15, 10).c("blue") + cyl(.06, 3.2, 8).at(0, .15, 0).c("blue") + sum(tube([(0, 2.8, 0), (.35 * s, 3.1, 0), (.55 * s, 2.95, 0)], .03, 5).c("blue") + ico(.17, 1).at(.55 * s, 2.8, 0).c("glow_yellow") for s in (1, -1)) + ico(.2, 1).at(0, 3.5, 0).c("glow_yellow") + sum(torus(.075, .025, 8, 4).at(0, y, 0) for y in (.8, 1.4, 2.0)).c("gold")
    if k == "string_lights":
        P = [(x, 2.8 - .45 * (1 - (x / 2.5) ** 2), 0) for x in np.linspace(-2.5, 2.5, 21)]
        return tube(P, .012, 3).c("black") + sum(ico(.055, 0).sc(1, 1.4, 1).at(x, y - .08, 0).c(("glow_yellow", "glow_red", "glow_blue", "glow_green")[i % 4]) for i, (x, y, _) in enumerate(P[1:-1])) + (cyl(.05, 2.9, 6).at(2.5, 0, 0)).mx().c("white")
    if k == "flag_pole_fair":
        return cyl(.05, 3.6, 6).c("white") + ico(.09, 1).at(0, 3.65, 0).c("gold") + sum(rod((0, 3.5, 0), (math.sin(a) * 2.4, .8, math.cos(a) * 2.4), .01, 3).c("white") + sum(extrude([(-.12, 0), (.12, 0), (0, -.25)][::-1], .01).ry(math.degrees(a)).at(math.sin(a) * 2.4 * t, 3.5 - 2.7 * t, math.cos(a) * 2.4 * t).c(C[(i + j) % 8]) for j, t in enumerate(np.linspace(.12, .92, 7))) for i, a in enumerate(np.linspace(0, math.tau, 7)[:-1]))
    if k == "loudspeaker":
        return cyl(.05, 3.0, 6).c("white") + sum((cone(.24, .35, 12).rx(-90).at(0, 0, .42).c("red") + cyl(.07, .15, 8).rx(90).at(0, 0, -.02).c("charcoal") + cyl(.2, .01, 12).rx(90).at(0, 0, .42).c("charcoal")).ry(a).at(0, 2.9, 0) for a in (40, 220))
    return box(1.0, .7, .5, .02).c("cyan") + box(1.1, .05, .6).at(0, .7, 0).c("white") + sum(cyl(.045, .05, 9).at(-.4 + i * .12, .75, .15).c(C[i]) for i in range(7)) + box(.45, .6, .04).rx(-8).at(-.2, .75, -.15).c("gold") + box(.38, .52, .045).rx(-8).at(-.2, .79, -.145).c("glass") + sum(rod((.3 + i * .04, .8, -.1), (.28 + i * .06, 1.05, -.12), .01, 4).c("wood") for i in range(3)) + cyl(.05, .12, 9).at(.34, .75, -.1).c("pink") + text("FACE PAINT", .11, .015).at(0, .4, .255).c("yellow") + (cyl(.17, .06, 12).at(0, .45, 0).c("red") + cyl(.03, .45, 6).c("steel") + cyl(.16, .03, 12).c("steel")).at(0, 0, .7)


@model("circus big top clown acrobat", v={n: dict(k=n) for n in ("tent_big", "tent_small", "ring", "podium", "cannon", "trapeze", "tightrope", "hoop_fire", "unicycle", "juggling_balls", "juggling_clubs", "top_hat", "magic_table", "magic_box", "cage_wagon", "clown_car", "clown_shoes", "seal_ball", "whip", "megaphone", "trampoline", "stilts", "wagon_calliope", "balloon_dog", "stool_star")}, limit=8000)
def circus(k):
    if k.startswith("tent"):
        n = 20 if k == "tent_big" else 12
        R, h, H = (7, 3, 4) if k == "tent_big" else (2.4, 1.9, 1.7)
        st = lambda x, y, z: int((math.atan2(z, x) + math.pi) / math.tau * n + .01) % 2 == 0
        A = [math.pi / 2 + (i + .5) * math.tau / n for i in range(n)]
        wall_ = sum(flip(loft([[(math.cos(a) * r, y, math.sin(a) * r) for a, r in ((A[i], R), (A[(i + 1) % n], R), (A[(i + 1) % n], R - .08), (A[i], R - .08))] for y in (0, h)])).c("red" if i % 2 else "white") for i in range(n - 1))
        m = wall_ + lathe([(R + .25, h - .05), (R * .5, h + H * .42), (R * .1, h + H * .95), (0, h + H)], n).c("white").cif("red", st) + (extrude([(-R * .16, 0), (R * .16, 0), (0, -R * .09)][::-1], .05).at(0, h, R + .22)).rad(n).c("yellow") + cyl(.07, R * .28, 6).at(0, h + H * .9, 0).c("gold") + extrude([(0, 0), (R * .14, R * .035), (0, R * .07)], .03).at(0, h + H * .9 + R * .2, 0).c("blue")
        return m + (rod((0, h, R + .2), (0, 0, R + 1.2 if k == "tent_big" else R + .7), .025, 4)).rad(n // 2, 360, 360 / n * 1.0).c("wheat")
    if k == "ring":
        return cyl(3.2, .06, 28).c("sand") + sum((box(.78, .4, .3, .04).at(0, 0, 3.3)).ry(i * 360 / 28).c("red" if i % 2 else "white") for i in range(28) if i not in (0, 27)) + extrude(star(5, 1.6, .7), .02).rx(-90).at(0, .07, 0).c("yellow")
    if k in ("podium", "seal_ball", "stool_star"):
        m = cyl(.6, .5, 16, .48).c("blue") + cyl(.52, .08, 16).at(0, .5, 0).c("red") + torus(.53, .03, 16, 4).at(0, .54, 0).c("gold") + (extrude(star(5, .14, .06), .02).rx(-13).at(0, .26, .55)).rad(6).c("yellow")
        return m if k == "podium" else m.sc(.6) if k == "stool_star" else m + ico(.4, 2).at(0, .97, 0).c("red").cif("white", lambda x, y, z: int((math.atan2(z, x) + math.pi) / math.tau * 6) % 2 == 0)
    if k == "cannon":
        return Obj((pipe(.55, .45, .12, 16).at(0, -.06, 0).rz(-90).at(.62, .55, 0).c("yellow") + sum(rod((.62, .55, 0), (.62, .55 + math.cos(a) * .48, math.sin(a) * .48), .035, 5) for a in np.linspace(0, math.tau, 9)[:-1]).c("yellow")).mx() + rod((-.7, .55, 0), (.7, .55, 0), .06, 6).c("gold") + (beam((.35, .55, 0), (.35, .1, -1.4), .1, .2)).mx().c("yellow")).node("barrel", tube([(0, .9, -.9), (0, .9, -.6), (0, .9, 1.2), (0, .9, 1.35)], [.3, .42, .36, .42], 14).c("red") + cyl(.31, .02, 14).rx(90).at(0, .9, 1.35).c("black") + sum(torus(r, .035, 14, 4).rx(90).at(0, .9, z) for r, z in ((.41, -.3), (.39, .4))).c("gold") + (extrude(star(5, .18, .08), .03).ry(90).at(.4, .9, .05)).mx().c("yellow") + tube([(0, 1.2, -.75), (0, 1.4, -.8), (.05, 1.5, -.75)], .015, 4).c("white"), (0, .7, 0)).anim("fire", {"barrel": [(0, (0, 0, 0)), (.8, (-35, 0, 0)), (1.2, (-35, 0, 0), (0, 0, 0)), (1.28, (-35, 0, 0), (0, -.12, -.18)), (1.7, (-35, 0, 0), (0, 0, 0)), (2.4, (0, 0, 0))]})
    if k == "trapeze":
        return Obj((rod((2, 0, .8), (2, 4.5, 0), .05, 6) + rod((2, 0, -.8), (2, 4.5, 0), .05, 6)).mx().c("red") + rod((-2.1, 4.5, 0), (2.1, 4.5, 0), .06, 6).c("white") + (box(1.0, .06, .7).at(2.4, 3.0, 0)).mx().c("plank")).node("bar", (rod((.35, 4.5, 0), (.35, 2.4, 0), .012, 4)).mx().c("wheat") + rod((-.42, 2.4, 0), (.42, 2.4, 0), .025, 6).c("wood_light"), (0, 4.5, 0)).anim("swing", {"bar": [(i * .3, (45 * math.sin(i / 8 * math.tau), 0, 0)) for i in range(9)]})
    if k == "tightrope":
        return (rod((3, 0, .5), (3, 3, 0), .05, 6) + rod((3, 0, -.5), (3, 3, 0), .05, 6) + sum(rod((3, i * .4, .5 - i * .066), (3, i * .4, -.5 + i * .066), .025, 4) for i in range(1, 7)) + box(.8, .06, .7).at(3.3, 3.0, 0)).mx().c("red") + tube([(-3, 3.05, 0), (0, 2.98, 0), (3, 3.05, 0)], .02, 4).c("wheat") + rod((3.6, 3, 0), (4.6, 0, 0), .015, 3).mx().c("wheat")
    if k == "hoop_fire":
        return cyl(.35, .08, 12).c("red") + cyl(.05, .7, 6).at(0, .08, 0).c("red") + torus(.75, .05, 22, 5).rx(90).at(0, 1.5, 0).c("gold") + sum((cone(.09, .32, 5).c("glow_orange") + cone(.05, .2, 5).at(0, 0, .05).c("glow_yellow")).at(math.sin(a) * .78, 1.5 + math.cos(a) * .78, 0) for a in np.linspace(0, math.tau, 17)[:-1])
    if k == "unicycle":
        return Obj((rod((.07, .33, 0), (.07, .72, 0), .015, 5)).mx().c("red") + cyl(.02, .3, 6).at(0, .72, 0).c("silver") + box(.09, .025, .06).at(0, .71, 0).c("red") + box(.14, .06, .3, .025).at(0, 1.0, 0).c("black")).node("wheel", torus(.31, .025, 22, 5).rz(90).at(0, .33, 0).c("rubber") + sum(rod((0, .33, 0), (0, .33 + math.cos(a) * .3, math.sin(a) * .3), .004, 3) for a in np.linspace(0, math.tau, 13)[:-1]).c("silver") + rod((-.12, .33, 0), (.12, .33, 0), .015, 5).c("steel") + (rod((.12, .33, 0), (.12, .2, 0), .012, 4) + box(.1, .025, .07).at(.17, .19, 0)).c("charcoal") + (rod((-.12, .33, 0), (-.12, .46, 0), .012, 4) + box(.1, .025, .07).at(-.17, .45, 0)).c("charcoal"), (0, .33, 0)).anim("roll", {"wheel": spin(0, 1.2)})
    if k == "juggling_balls":
        b = lambda c, d: ico(.05, 2).c(c).cif(d, lambda x, y, z: x * z > 0)
        o = Obj(None)
        P = [(.22, 1.0), (.12, 1.35), (0, 1.5), (-.12, 1.35), (-.22, 1.0), (0, .92)]
        an = {}
        for i, (c, d) in enumerate((("red", "white"), ("blue", "yellow"), ("green", "white"))):
            o.node(f"ball_{i + 1}", b(c, d).at(P[i * 2][0], P[i * 2][1] - .85, 0), (0, 0, 0))
            an[f"ball_{i + 1}"] = [(j * .15, (0, 0, 0), (P[(i * 2 + j) % 6][0] - P[i * 2][0], P[(i * 2 + j) % 6][1] - P[i * 2][1], 0)) for j in range(7)]
        return o.anim("juggle", an)
    if k == "juggling_clubs":
        cl = lambda c: tube([(0, 0, 0), (0, .03, 0), (0, .2, 0), (0, .34, 0), (0, .46, 0), (0, .5, 0)], [.018, .012, .015, .045, .035, .012], 9).c("white").cif(c, lambda x, y, z: y > .22)
        return cl("red") + cl("blue").rz(-18).at(.1, 0, 0) + cl("yellow").rz(18).at(-.1, 0, 0)
    if k == "top_hat":
        return cyl(.16, .015, 18).c("black") + cyl(.105, .17, 16, .115).at(0, .01, 0).c("black") + pipe(.112, .1, .035, 16).at(0, .02, 0).c("red") + (ico(.05, 1).sc(.8, 1, .8).at(0, .2, 0).c("white") + (ico(.025, 1).sc(.6, 2.4, .5).at(.022, .29, 0).c("white") + ico(.006, 0).at(.018, .215, .038).c("black")).mx() + ico(.008, 0).at(0, .2, .042).c("pink"))
    if k == "magic_table":
        return cyl(.3, .04, 12).c("black") + cyl(.03, .8, 7).c("gold") + box(.7, .04, .5).at(0, .8, 0).c("black") + (extrude([(-.35, 0), (.35, 0), (0, -.35)][::-1], .01).at(0, .82, .255)).c("purple") + extrude(star(5, .07, .03), .012).at(0, .7, .26).c("gold") + circus("top_hat").at(-.12, .84, 0) + rod((.1, .85, .1), (.3, .85, -.1), .01, 5).c("black") + rod((.28, .85, -.08), (.3, .85, -.1), .011, 5).c("white") + sum(box(.06, .003, .09).ry(i * 14).at(.2 + i * .012, .842 + i * .003, .14) for i in range(4)).c("white")
    if k == "magic_box":
        o = Obj(box(1.0, .15, 1.0).c("gold") + box(.95, 2.0, .06).at(0, .15, -.45).c("purple") + (box(.06, 2.0, .95).at(.45, .15, 0)).mx().c("purple") + box(1.05, .12, 1.05).at(0, 2.15, 0).c("gold") + (extrude(star(5, .22, .1), .02).ry(90).at(.485, 1.2, 0)).mx().c("yellow"))
        return o.node("door", box(.88, 1.98, .05).at(0, .16, .45).c("purple") + sum(extrude(star(5, r, r * .43), .02).at(x, y, .48) for r, x, y in ((.2, 0, 1.35), (.09, -.25, .8), (.11, .22, .6), (.08, .25, 1.8))).c("yellow") + ico(.03, 0).at(.36, 1.1, .49).c("gold"), (-.44, 0, .45)).anim("open", {"door": [(0, (0, 0, 0)), (.8, (0, -110, 0))]})
    if k in ("cage_wagon", "wagon_calliope"):
        w = pipe(.38, .3, .08, 16).at(0, -.04, 0).rz(-90).c("yellow") + sum(rod((0, 0, 0), (0, math.cos(a) * .33, math.sin(a) * .33), .03, 4) for a in np.linspace(0, math.tau, 9)[:-1]).c("red") + cyl(.08, .1, 8).at(0, -.05, 0).rz(-90).c("gold")
        m = box(2.6, .2, 1.4).at(0, .55, 0).c("red") + (w.at(0, .38, 0).ry(90).at(.9, 0, .72)).mx().mz() + box(2.7, .12, 1.5).at(0, 2.2, 0).c("red") + tube([(-1.3, 2.32, 0), (1.3, 2.32, 0)], .7, 12).map(lambda x, y, z: (x, 2.32 + max(0, y - 2.32) * .4, z)).c("yellow") + (box(.12, 1.5, .12).at(1.22, .72, .62)).mx().mz().c("gold") + rod((1.3, .6, 0), (2.2, .35, 0), .05, 5).c("wood_dark")
        if k == "cage_wagon":
            return m + ((cyl(.02, 1.45, 5).at(0, .75, .65)).cen(11, .22)).mz().c("iron") + ((cyl(.02, 1.45, 5).at(1.25, .75, 0)).cen(5, 0, 0, .24)).mx().c("iron") + box(2.4, .04, 1.2).at(0, .74, 0).c("straw")
        return m + box(2.2, .7, .9).at(0, .75, -.1).c("purple") + sum((cyl(.06, .45 + .35 * (1 - abs(i - 4) / 4), 8).at(-.9 + i * .225, 1.42, -.2) + cone(.085, .1, 8).at(-.9 + i * .225, 1.86 + .35 * (1 - abs(i - 4) / 4) - .02, -.2)) for i in range(9)).c("gold") + box(1.4, .05, .22).at(0, 1.2, .4).c("white") + (box(.03, .04, .12).at(0, 1.24, .42)).cen(12, .11).c("black")
    if k == "clown_car":
        wl = cyl(.24, .16, 12).at(0, -.08, 0).rz(-90).c("rubber") + cyl(.14, .17, 10).at(0, -.085, 0).rz(-90).c("yellow")
        return sect([(-.95, .3, .75, 1.0, .9), (-.5, .25, .85, 1.15, 1.05), (.5, .25, .8, 1.15, 1.0), (.95, .3, .62, .95, .8)], .3).c("red") + sect([(-.7, .8, 1.1, .85, .7), (-.4, .8, 1.35, .95, .75), (.15, .8, 1.35, .95, .75), (.45, .8, 1.0, .9, .7)], .25).c("yellow") + (box(.02, .3, .5).at(.44, .95, -.12)).mx().c("glass_dark") + box(.7, .3, .02).rx(-32).at(0, .97, .37).c("glass_dark") + (wl.at(.52, .24, .6) + wl.at(.52, .24, -.6) + ico(.11, 1).at(.32, .68, .88).c("glow_yellow") + ico(.09, 1).at(.35, .55, -.95).c("glow_red")).mx() + ico(.12, 1).at(0, .55, 1.0).c("red_dark") + sum(cyl(.09, .02, 10).rz(-90).at(x, y, z).c(c) for x, y, z, c in ((.56, .5, .15, "blue"), (.55, .65, -.25, "green"), (.56, .42, -.2, "white"))) + tube([(.42, 1.0, .5), (.55, 1.05, .5), (.55, 1.05, .75)], [.02, .03, .09], 7).c("gold") + cyl(.02, .6, 5).at(-.3, 1.3, -.4).c("steel") + extrude([(0, 0), (.3, .08), (0, .18)], .015).at(-.3, 1.7, -.4).c("cyan")
    if k == "clown_shoes":
        return (sect([(-.12, .02, .16, .12, .11), (.02, .02, .15, .13, .11), (.2, .02, .16, .2, .14), (.32, .02, .1, .16, .08)], .3).c("red") + box(.15, .025, .3).at(0, 0, .0).c("yellow") + box(.21, .025, .22, .01).at(0, 0, .2).c("yellow") + ico(.04, 1).at(0, .16, .1).c("yellow") + pipe(.06, .045, .06, 9).at(0, .14, -.06).c("white")).at(.14, 0, 0).mx()
    if k == "whip":
        return cyl(.018, .3, 7).c("leather_dark") + sum(torus(.0185, .004, 7, 3).at(0, y, 0) for y in np.linspace(.03, .27, 8)).c("gold") + tube(curve([(0, .3, 0), (.1, .5, 0), (.35, .5, .05), (.45, .25, .08), (.3, .1, .1), (.25, .3, .12), (.5, .42, .14), (.8, .3, .1)]), [.014 - .0004 * i for i in range(29)], 5).c("leather")
    if k == "megaphone":
        return tube([(0, .1, -.12), (0, .1, .05), (0, .1, .26)], [.03, .05, .13], 14).c("white").cif("red", lambda x, y, z: z > .05) + cyl(.115, .005, 14).rx(90).at(0, .1, .262).c("charcoal") + torus(.13, .01, 14, 4).rx(90).at(0, .1, .26).c("red") + box(.03, .12, .04, .01).at(0, -.05, -.02).c("black") + cyl(.035, .03, 10).rx(90).at(0, .1, -.15).c("black")
    if k == "trampoline":
        return cyl(1.3, .03, 22).at(0, .7, 0).c("black") + pipe(1.6, 1.28, .05, 22).at(0, .69, 0).c("blue") + (rod((1.5, 0, .4), (1.5, .7, .4), .04, 5) + rod((1.5, 0, -.4), (1.5, .7, -.4), .04, 5) + rod((1.5, .04, -.4), (1.5, .04, .4), .04, 5)).rad(4).c("steel")
    if k == "stilts":
        return (box(.06, 1.9, .06).c("wood") + box(.08, .05, .16).at(0, .7, .1).c("red") + torus(.05, .012, 9, 4).at(0, 1.3, .05).c("leather") + box(.07, .06, .07).c("rubber")).at(.18, 0, 0).mx()
    bl = lambda a, b, r=.055: tube([a, tuple((np.array(a) * .9 + np.array(b) * .1)), tuple((np.array(a) * .1 + np.array(b) * .9)), b], [r * .55, r, r, r * .55], 8)
    return (bl((0, .28, -.2), (0, .28, .16)) + bl((0, .26, .16), (0, .48, .22), .045) + bl((0, .46, .2), (0, .43, .44), .045) + (bl((.02, .48, .2), (.06, .64, .12), .035) + bl((.03, .26, .14), (.06, 0, .2), .042) + bl((.03, .26, -.18), (.06, 0, -.22), .042)).mx() + bl((0, .3, -.2), (0, .52, -.3), .035) + ico(.018, 0).at(0, .43, .46)).c("red")


@model("playground park kids play equipment", v={n: dict(k=n) for n in ("slide", "slide_tube", "swings", "seesaw", "roundabout", "climbing_frame", "climbing_dome", "monkey_bars", "sandbox", "spring_horse", "spring_duck", "playhouse", "rope_bridge", "tire_swing", "balance_beam", "hopscotch", "tunnel", "fort", "zip_line", "basket_swing", "chalk_board", "stepping_stones")}, limit=6000)
def play(k):
    if k in ("slide", "slide_tube"):
        lad = (rod((.35, 0, -1.5), (.35, 1.9, -.95), .035, 5) + rod((.35, 1.6, -.95), (.35, 2.4, -.95), .035, 5)).mx().c("blue") + sum(rod((-.35, .3 + i * .3, -1.41 + i * .087), (.35, .3 + i * .3, -1.41 + i * .087), .03, 5) for i in range(5)).c("yellow") + box(.8, .06, .8).at(0, 1.62, -.6).c("green") + (cyl(.04, 2.5, 5).at(.38, 0, -.24) + rod((.36, 2.4, -.95), (.38, 2.5, -.24), .035, 5)).mx().c("blue")
        if k == "slide":
            return lad + sweep([(0, 1.7, -.25), (0, 1.55, .1), (0, .9, .9), (0, .4, 1.55), (0, .25, 2.0), (0, .25, 2.3)], [(-.36, 0), (.36, 0), (.36, .22), (.31, .22), (.31, .05), (-.31, .05), (-.31, .22), (-.36, .22)]).c("red") + (cyl(.035, .25, 5).at(.2, 0, 2.1)).mx().c("blue")
        A = np.linspace(0, math.pi * 1.5, 22)
        P = [(0, 2.05, -.25)] + [(1.3 - math.cos(a) * 1.3, 2.0 - a / (math.pi * 1.5) * 1.55, math.sin(a) * 1.3 + .1) for a in A]
        ci = np.linspace(0, math.tau, 13)
        prof = [(math.cos(a) * .45, math.sin(a) * .45) for a in ci] + [(math.cos(a) * .39, math.sin(a) * .39) for a in ci[::-1]]
        return lad + sweep(P, prof).c("yellow") + rod((2.6, 1.2, .1), (2.6, 0, .1), .05, 6).c("blue")
    fr = lambda w, h=2.3: (rod((w, 0, .8), (w, h, 0), .045, 6) + rod((w, 0, -.8), (w, h, 0), .045, 6)).mx().c("red") + rod((-w, h, 0), (w, h, 0), .05, 6).c("yellow")
    sw = lambda x, h=2.3: (rod((x - .2, h, 0), (x - .2, .5, 0), .01, 3) + rod((x + .2, h, 0), (x + .2, .5, 0), .01, 3)).c("steel") + box(.5, .04, .22, .01).at(x, .47, 0).c("black")
    if k == "swings":
        S = lambda s: [(i * .3, (34 * s * math.sin(i / 8 * math.tau), 0, 0)) for i in range(9)]
        return Obj(fr(1.6)).node("swing_l", sw(.7), (.7, 2.3, 0)).node("swing_r", sw(-.7), (-.7, 2.3, 0)).anim("swing", {"swing_l": S(1), "swing_r": S(-1)})
    if k in ("tire_swing", "basket_swing"):
        s = torus(.38, .13, 16, 7).at(0, .5, 0).c("rubber") if k == "tire_swing" else torus(.55, .05, 18, 5).at(0, .5, 0).c("blue") + sum(rod((-math.sqrt(.3 - x * x), .5, x), (math.sqrt(.3 - x * x), .5, x), .012, 3) + rod((x, .5, -math.sqrt(.3 - x * x)), (x, .5, math.sqrt(.3 - x * x)), .012, 3) for x in np.linspace(-.4, .4, 6)).c("wheat")
        r = .38 if k == "tire_swing" else .55
        return Obj(fr(1.2)).node("swing", s + (rod((r, .55, 0), (0, 2.3, 0), .012, 3)).rad(4).c("steel"), (0, 2.3, 0)).anim("swing", {"swing": [(i * .3, (26 * math.sin(i / 8 * math.tau), 0, 0)) for i in range(9)]})
    if k == "seesaw":
        return Obj((rod((.16, 0, .25), (0, .5, 0), .04, 5) + rod((.16, 0, -.25), (0, .5, 0), .04, 5)).mx().c("blue") + rod((-.18, .5, 0), (.18, .5, 0), .05, 6).c("blue")).node("plank", box(.26, .06, 3.0, .01).at(0, .5, 0).c("red") + ((box(.3, .05, .34, .02).at(0, .56, 1.3).c("yellow")) + (rod((.0, .55, 1.0), (0, .85, 1.0), .02, 4) + rod((-.17, .85, 1.0), (.17, .85, 1.0), .02, 4)).c("steel")).mz(), (0, .5, 0)).anim("rock", {"plank": [(0, (16, 0, 0)), (.9, (-16, 0, 0)), (1.8, (16, 0, 0))]})
    if k == "roundabout":
        return Obj(cyl(.3, .1, 10).c("concrete")).node("disc", cyl(1.2, .08, 18).at(0, .15, 0).c("red") + pipe(1.22, 1.1, .1, 18).at(0, .14, 0).c("yellow") + (tube([(.25, .2, 0), (.25, .95, 0), (1.05, .95, 0), (1.05, .2, 0)], .03, 5)).rad(6).c("blue") + cyl(.12, .9, 8).at(0, .2, 0).c("yellow"), (0, 0, 0)).anim("spin", {"disc": spin(1, 3)})
    if k == "climbing_frame":
        m = Mesh()
        for a in (-.7, 0, .7):
            for b in (-.7, 0, .7):
                m += rod((a, 0, b), (a, 2.1 if a == b == 0 else 1.4, b), .03, 5).c("red")
            for y in (.7, 1.4):
                m += rod((-.7, y, a), (.7, y, a), .03, 5).c("yellow") + rod((a, y, -.7), (a, y, .7), .03, 5).c("blue")
        return m + (rod((.7, 1.4, 0), (0, 2.1, 0), .03, 5)).rad(4).c("green")
    if k == "climbing_dome":
        R = 1.7
        n = 10
        pt = lambda i, j: (math.sin((i + .5 * (j % 2)) * math.tau / n) * R * math.cos(j * .39), R * math.sin(j * .39), math.cos((i + .5 * (j % 2)) * math.tau / n) * R * math.cos(j * .39))
        m = Mesh()
        for j in range(4):
            for i in range(n):
                if j:
                    m += rod(pt(i, j), pt(i + 1, j), .025, 4).c(C[j])
                d = 1 if j % 2 else -1
                if j < 3:
                    m += rod(pt(i, j), pt(i, j + 1), .025, 4).c("red") + rod(pt(i, j), pt(i + d, j + 1), .025, 4).c("red")
                else:
                    m += rod(pt(i, j), (0, R, 0), .025, 4).c("red") if i % 2 == 0 else Mesh()
        return m + ico(.06, 1).at(0, R, 0).c("yellow")
    if k == "monkey_bars":
        return (cyl(.045, 2.1, 6).at(.45, 0, 1.4) + rod((.45, 2.05, -1.4), (.45, 2.05, 1.4), .045, 6)).mx().c("blue") + (cyl(.045, 2.1, 6).at(.45, 0, -1.4)).mx().c("blue") + sum(rod((-.45, 2.05, z), (.45, 2.05, z), .03, 5) for z in np.linspace(-1.2, 1.2, 9)).c("yellow") + (sum(rod((-.45, .35 + i * .4, 1.4), (.45, .35 + i * .4, 1.4), .03, 5) for i in range(4))).mz().c("red")
    if k == "sandbox":
        return (box(2.0, .25, .15).at(0, 0, .95)).rad(4).c("wood") + (box(.4, .05, .4).at(.85, .25, .85)).rad(4).c("wood_light") + box(1.85, .16, 1.85).c("sand") + ico(.35, 1).sc(1, .6, 1).at(-.3, .14, -.2).c("sand") + (cyl(.09, .16, 10, .12).c("red") + tube([(-.11, .16, 0), (0, .28, 0), (.11, .16, 0)], .008, 4).c("white")).at(.4, .16, .3) + (cyl(.012, .2, 5).rx(70).at(-.1, .2, .4).c("yellow") + box(.09, .02, .12).at(-.1, .19, .36).c("yellow")) + sum(cyl(.11, .15, 10, .08).at(x, .16, z) for x, z in ((.35, -.35), (.6, -.3))).c("sand") + (box(.12, .08, .2).at(-.55, .2, .45).c("yellow") + (cyl(.05, .04, 9).rz(-90).at(-.5, .2, .38) + cyl(.05, .04, 9).rz(-90).at(-.5, .2, .52)).c("black"))
    if k in ("spring_horse", "spring_duck"):
        sp = tube([(math.sin(a) * .13, .06 + a * .0125, math.cos(a) * .13) for a in np.linspace(0, math.tau * 4, 40)], .022, 5).c("steel") + cyl(.3, .06, 12).c("concrete")
        hd = rod((-.22, .85, .22), (.22, .85, .22), .02, 5).c("steel") + rod((-.25, .42, .05), (.25, .42, .05), .025, 5).c("steel")
        if k == "spring_horse":
            b = extrude([(-.45, .42), (.3, .42), (.36, .8), (.62, .82), (.62, .98), (.4, 1.15), (.28, 1.12), (.12, .72), (-.35, .72), (-.5, .6)], .12, .02).ry(-90).c("wood_light") + extrude([(.12, .74), (.28, 1.14), (.38, 1.18), (.26, 1.2), (.02, .76)], .14).ry(-90).c("brick") + (cyl(.03, .13, 8).rz(-90).at(-.065, 1.0, .46)).c("black") + box(.26, .06, .3, .02).at(0, .72, -.12).c("red")
        else:
            b = ico(.35, 2).sc(.7, .65, 1.1).at(0, .62, -.05).c("yellow") + ico(.17, 2).at(0, 1.02, .28).c("yellow") + box(.14, .05, .16, .02).at(0, .97, .46).c("orange") + (ico(.025, 0).at(.09, 1.07, .41)).mx().c("black") + cone(.12, .25, 5).rx(-50).at(0, .7, -.35).c("yellow") + (ico(.18, 1).sc(.3, .7, 1.1).at(.24, .64, -.08)).mx().c("amber")
        return Obj(sp).node("body", b + hd, (0, .2, 0)).anim("rock", {"body": [(i * .15, (11 * math.sin(i / 4 * math.tau), 0, 0)) for i in range(5)]})
    if k == "playhouse":
        return box(1.6, 1.2, 1.4).c("yellow") + gable(1.6, .6, 1.4).at(0, 1.2, 0).c("yellow") + roof(1.6, .6, 1.4, .08, .15).at(0, 1.2, 0).c("red") + box(.55, 1.0, .06).at(-.3, 0, .7).c("blue") + ico(.03, 0).at(-.1, .5, .74).c("gold") + (box(.42, .42, .06).at(.42, .55, .7).c("white") + box(.34, .34, .08).at(.42, .59, .7).c("glass_blue") + box(.5, .12, .16).at(.42, .4, .75).c("green") + sum(ico(.05, 0).at(.27 + i * .1, .56, .77).c(c) for i, c in enumerate(("red", "pink", "white", "orange")))) + (box(.06, .42, .42).at(.78, .5, 0).c("white") + box(.08, .34, .34).at(.78, .54, 0).c("glass_blue")).mx()
    if k == "rope_bridge":
        P = [(0, 1.1 - .3 * (1 - (z / 2) ** 2), z) for z in np.linspace(-2, 2, 13)]
        return (cyl(.07, 2.1, 7).at(.5, 0, 2)).mx().mz().c("wood_dark") + sum(box(.8, .05, .24).at(0, y - .03, z) for _, y, z in P).c("plank") + (tube([(.5, y + .85, z) for _, y, z in P], .025, 4) + tube([(.42, y, z) for _, y, z in P], .025, 4) + sum(rod((.5, a[1] + .85, a[2]), (.42, b[1], b[2]), .012, 3) for a, b in zip(P, P[1:])) + sum(rod((.42, a[1], a[2]), (.5, b[1] + .85, b[2]), .012, 3) for a, b in zip(P, P[1:]))).mx().c("wheat") + (box(1.1, .1, .7).at(0, 1.02, 2.35) + (cyl(.07, 1.05, 7).at(.45, 0, 2.6)).mx()).mz().c("wood")
    if k == "balance_beam":
        return box(.14, .1, 2.4, .02).at(0, .3, 0).c("wood_light") + (box(.4, .3, .12).at(0, 0, .95)).mz().c("red")
    if k == "hopscotch":
        m = Mesh()
        cells = [(0, 0), (0, 1), (-.5, 2), (.5, 2), (0, 3), (-.5, 4), (.5, 4), (0, 5)]
        for i, (x, z) in enumerate(cells):
            m += box(.46, .012, .46).at(x * .48, 0, 1.2 - z * .48).c(C[i]) + text(str(i + 1), .26, .006).rx(-90).at(x * .48, .014, 1.32 - z * .48).c("white")
        return m + box(1.3, .006, 3.2).at(0, 0, 0).c("asphalt")
    if k == "tunnel":
        return pipe(.7, .6, 1.8, 16).at(0, -.9, 0).rx(90).at(0, .62, 0).c("blue") + (pipe(.76, .58, .12, 16).at(0, -.06, 0).rx(90).at(0, .62, .85)).mz().c("yellow") + (box(.4, .2, .3).at(.45, 0, .5)).mx().mz().c("concrete") + sum(cyl(.14, .03, 10).rz(-90).at(.69, .7, z) for z in (-.4, .1, .45)).mx().c("red")
    if k == "fort":
        return (box(.14, 2.9, .14).at(.75, 0, .75)).mx().mz().c("wood_dark") + box(1.7, .1, 1.7).at(0, 1.3, 0).c("plank") + (box(1.5, .1, .08).at(0, 2.0, .75) + (box(.1, .6, .05).at(0, 1.4, .75)).cen(7, .22)).rad(4, 270, 90).c("wood") + cone(1.45, 1.0, 4).ry(45).at(0, 2.85, 0).c("green") + sweep([(-.75, 1.4, 0), (-1.1, 1.3, 0), (-2.0, .6, 0), (-2.6, .25, 0), (-3.0, .22, 0)], [(-.35, 0), (.35, 0), (.35, .22), (.3, .22), (.3, .05), (-.3, .05), (-.3, .22), (-.35, .22)]).c("yellow") + (beam((.3, 0, 1.6), (.3, 1.4, .85), .06, .08)).mx().c("wood_dark") + sum(rod((-.3, .2 + i * .28, 1.5 - i * .15), (.3, .2 + i * .28, 1.5 - i * .15), .03, 5) for i in range(5)).c("wood_light") + torus(.16, .025, 12, 4).rx(60).at(.35, 2.2, .82).c("red") + box(1.4, .9, .06).at(0, .2, -.75).c("wood") + sum(ico(.07, 0).at(-.5 + (i * .37) % 1.1, .35 + (i % 4) * .22, -.8).c(C[i % 8]) for i in range(9)) + cyl(.02, .6, 4).at(0, 3.75, 0).c("wood_dark") + extrude([(0, 0), (.4, .12), (0, .24)], .02).at(0, 4.05, 0).c("red")
    if k == "zip_line":
        o = Obj((rod((.9, 0, 0), (0, 3, 0), .08, 6)).mx().at(0, 0, -4).c("wood") + (rod((.9, 0, 0), (0, 2.4, 0), .08, 6)).mx().at(0, 0, 4).c("wood") + rod((0, 3, -4), (0, 2.4, 4), .015, 4).c("steel") + box(1.2, .9, 1.2).at(0, 0, -4.6).c("wood_light"))
        z = (0, 0, 0)
        return o.node("seat", box(.1, .1, .2).at(0, 2.83, -3).c("charcoal") + rod((0, 2.85, -3), (0, .8, -3), .015, 4).c("wheat") + cyl(.2, .06, 12).at(0, .75, -3).c("red"), z).anim("ride", {"seat": [(0, z, z), (2.2, z, (0, -.45, 6)), (3, z, (0, -.45, 6)), (6, z, z)]})
    if k == "chalk_board":
        return (rod((.55, 0, .3), (.5, 1.3, 0), .035, 5) + rod((.55, 0, -.3), (.5, 1.3, 0), .035, 5)).mx().c("wood") + box(1.0, .75, .04).rx(-13).at(0, .5, .13).c("green") + (cyl(.1, .01, 12).rx(77).at(.22, 1.0, .055).c("yellow") + (box(.2, .2, .01) + extrude([(-.14, .2), (.14, .2), (0, .34)], .01)).rx(-13).at(-.2, .65, .135).c("white")) + box(1.0, .04, .08).at(0, .46, .17).c("wood")
    return sum(cyl(.24, .15 + .12 * (i % 3), 10).at(math.sin(i * .9) * .35, 0, -1.6 + i * .55).c(C[i]) + cyl(.2, .02, 10).at(math.sin(i * .9) * .35, .15 + .12 * (i % 3), -1.6 + i * .55).c("white") for i in range(7))
