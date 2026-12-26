"""Racing: snap-together track pieces on a 10 m grid (8 m wide road), pit and trackside props, kart-racer items."""
from font import text
from kit import *

W = 4.0


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def arc(cx, cz, r, a0, a1, n):
    return [(cx + math.cos(a) * r, 0, cz + math.sin(a) * r) for a in np.radians(np.linspace(a0, a1, n + 1))]


def line(z0, z1, n=1, x=0):
    return [(x, 0, z) for z in np.linspace(z0, z1, n + 1)]


def track(P, ups=None, c="asphalt", curb=("red", "white"), dash="white", w=W, lines=True, loop=False):
    """Road surface at y = .3 with striped curbs, edge lines and a dashed centre line."""
    P = [tuple(p) for p in P]
    n = len(P)
    m = sweep(P, rect(-w, w, 0, .3), ups, loop).c(c)
    if lines:
        m += (sweep(P, rect(-w + .55, -w + .7, .25, .315), ups, loop) + sweep(P, rect(w - .7, w - .55, .25, .315), ups, loop)).c("white")
    R, V, _ = frames(P, ups, loop)
    A = np.array(P)
    at = lambda i, x, y: tuple(A[i % n] + R[i % n] * x + V[i % n] * y)
    seg = lambda i, r: (lambda q: q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm))(loft([[at(i, x, y) for x, y in r], [at(i + 1, x, y) for x, y in r]]))
    for i in range(n if loop else n - 1):
        if curb:
            m += (seg(i, rect(-w, -w + .45, .28, .4)) + seg(i, rect(w - .45, w, .28, .4))).c(curb[i % len(curb)])
        if dash and i % 2:
            m += seg(i, rect(-.09, .09, .25, .315)).c(dash)
    return m


def checker(w, d, nx, nz, y=0):
    s = sum(box(w / nx, .012, d / nz).at((i - (nx - 1) / 2) * w / nx, y, (j - (nz - 1) / 2) * d / nz) for i in range(nx) for j in range(nz) if (i + j) % 2)
    return box(w, .01, d).at(0, y, 0).c("white") + s.c("black")


@model("racing race track piece modular road", v={n: dict(k=i) for i, n in enumerate(("straight", "straight_long", "curve", "curve_wide", "curve_45", "s_bend", "start_grid", "finish_line", "hill", "crest", "ramp_jump", "bank_curve", "loop", "corkscrew", "crossing", "split", "bridge", "tunnel", "pit_lane", "narrow", "boost", "oval", "dirt_straight", "dirt_curve", "dirt_whoops", "dirt_jump", "ice_straight", "ice_curve", "rainbow_straight", "rainbow_curve", "rainbow_wave", "neon_straight", "neon_curve", "wall_ride", "grass_tile", "sand_trap"))}, limit=9000)
def track_piece(k):
    small = lambda n=8: arc(-5, -5, 5, 0, 90, n)[::1]
    S, L = line(-5, 5, 6), line(-10, 10, 12)
    sm = lambda t: t * t * (3 - 2 * t)
    if k == 0:
        return track(S)
    if k == 1:
        return track(L)
    if k == 2:
        return track(small(8))
    if k == 3:
        return track(arc(-10, -10, 15, 0, 90, 16))
    if k == 4:
        return track(arc(-15, -5, 15, 0, 45, 8))
    if k == 5:
        return track([(5 - 10 * sm(t), 0, -10 + 20 * t) for t in np.linspace(0, 1, 17)])
    if k == 6:
        return track(L, dash=None) + sum((box(2.0, .01, .12).at(0, 0, 1.2) + (box(.12, .01, .9).at(.95, 0, .8)).mx()).at(x, .31, z).c("white") for z, x in zip(np.linspace(-8.5, 5.5, 7), (1.6, -1.6) * 4)) + box(6.8, .01, .4).at(0, .31, 8.6).c("white")
    if k == 7:
        return track(S, dash=None) + checker(6.8, 1.7, 16, 4, .31)
    if k in (8, 9):
        h = 3.0 if k == 8 else 2.0
        P = [(0, h * (sm(t) if k == 8 else (1 - math.cos(t * math.tau)) / 2), -10 + 20 * t) for t in np.linspace(0, 1, 17)]
        base = (lambda q: q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm))(loft([[(x, 0, z), (x, max(y, .01), z), (-x, max(y, .01), z), (-x, 0, z)] for x in (W - .1,) for _, y, z in P]))
        return track(P) + base.c("grass_dark")
    if k == 10:
        P = [(0, 1.8 * t * t, -5 + 8 * t) for t in np.linspace(0, 1, 9)]
        return track(P, dash=None) + loft([[(W - .1, 0, z), (W - .1, max(y, .01), z), (-W + .1, max(y, .01), z), (-W + .1, 0, z)] for _, y, z in P]).c("steel") + sum(extrude([(-.5, 0), (0, .8), (.5, 0), (.5, .5), (0, 1.3), (-.5, .5)][::-1], .02).rx(-90 + a).at(x, y, z).c("yellow") for x in (-2, 0, 2) for y, z, a in ((.76, -.9, -13),)) + box(8.1, 1.7, .1).at(0, 0, 3.0).c("steel") + sum(box(.4, 1.72, .02).at(-3.6 + i * 1.03, 0, 3.05) for i in range(8)).c("yellow")
    if k == 11:
        P = arc(-10, -10, 15, 0, 90, 18)
        U = []
        Q = []
        for i, (x, y, z) in enumerate(P):
            b = math.radians(26) * math.sin(math.pi * i / 18) ** .8
            d = np.array((x + 10, 0, z + 10)) / 15
            U.append(tuple(np.array((0, math.cos(b), 0)) - d * math.sin(b)))
            Q.append((x, math.sin(b) * W, z))
        base = sum((lambda q: q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm))(loft([[(-10 + math.cos(a) * r, 0, -10 + math.sin(a) * r), (-10 + math.cos(a) * r, max(.01, y * 2 - .02), -10 + math.sin(a) * r), (-10 + math.cos(a) * 11.3, .01, -10 + math.sin(a) * 11.3), (-10 + math.cos(a) * 11.3, 0, -10 + math.sin(a) * 11.3)] for a, y, r in zip(np.radians(np.linspace(0, 90, 19)), [q[1] for q in Q], [15 + 4 * math.sqrt(max(0, 1 - (q[1] / 4) ** 2)) for q in Q])])) for _ in range(1))
        return track(Q, U) + base.c("concrete")
    if k == 12:
        n = 32
        r = 6
        P = [(-4.6 + 9.2 * t, r - r * math.cos(t * math.tau), r * math.sin(t * math.tau)) for t in np.linspace(0, 1, n + 1)]
        U = [(0, math.cos(t * math.tau), -math.sin(t * math.tau)) for t in np.linspace(0, 1, n + 1)]
        P = [(-4.6, 0, -10), (-4.6, 0, -5)] + P + [(4.6, 0, 5), (4.6, 0, 10)]
        U = [(0, 1, 0)] * 2 + U + [(0, 1, 0)] * 2
        return track(P, U, curb=("orange", "yellow"), dash=None) + (cyl(.25, 12.2, 8).at(9.4, 0, 0) + rod((9.4, 12.1, 0), (0, 12.6, 0), .2, 6) + rod((9.4, 0, 0), (6.5, 6, 5.8), .15, 5)).mx().c("steel")
    if k == 13:
        n = 32
        P = [(0, 0, -16 + 32 * t) for t in np.linspace(0, 1, n + 1)]
        a = [math.tau * sm(t) for t in np.linspace(0, 1, n + 1)]
        U = [(math.sin(b), math.cos(b), 0) for b in a]
        P = [(-math.sin(b) * 3.2, 3.2 - math.cos(b) * 3.2, z) for b, (_, _, z) in zip(a, P)]
        return track(P, U, curb=("violet", "white"), dash="yellow", w=2.8) + sum((pipe(4.6, 4.35, .3, 24).rx(90)).at(0, 3.35, z).c("steel") for z in (-7, 0, 7))
    if k == 14:
        return box(8, .3, 10).c("asphalt") + box(10, .3, 8).c("asphalt") + (box(1.0, .4, 1.0, .1).at(4.5, 0, 4.5)).mx().mz().c("red") + (box(.8, .012, .3).cen(4, 1.6)).at(0, .3, 4.4).mz().c("white") + (box(.3, .012, .8).cen(4, 0, 0, 1.6)).at(4.4, .3, 0).mx().c("white") + (box(.1, .012, 1.2).cen(3, 0, 0, 2.6)).at(0, .3, 0).c("yellow")
    if k == 15:
        a = [(0 + 5 * sm(t), 0, -10 + 20 * t) for t in np.linspace(0, 1, 15)]
        return track(a, curb=None, dash=None, lines=False, c="asphalt") + track([(-x, 0, z) for x, _, z in a], curb=None, dash=None, lines=False).at(0, .004, 0) + extrude([(1.0, 10), (-1.0, 10), (0, 3.2)], .15).rx(90).at(0, .33, 0).c("yellow") + (sum(sweep([(x + 3.78, 0, z), (X + 3.78, 0, Z)], rect(-.22, .22, .2, .42)).c(("red", "white")[i % 2]) for i, ((x, _, z), (X, _, Z)) in enumerate(zip(a, a[1:])))).mx() + (cyl(.35, 1.0, 12).at(0, .3, 3.9).c("orange") + cyl(.355, .25, 12).at(0, .7, 3.9).c("white"))
    if k == 16:
        return track(L, dash="yellow").at(0, 4, 0) + (box(.3, 1.0, 20).at(4.1, 4, 0)).mx().c("concrete") + (box(1.0, 4, 1.0).at(2.6, 0, 6)).mx().mz().c("concrete") + (box(8.6, .8, 1.3).at(0, 3.3, 6)).mz().c("concrete") + (box(1.8, .4, 1.8).at(2.6, 0, 6)).mx().mz().c("stone_dark")
    if k == 17:
        O = [(math.cos(a) * 5.2, max(0, math.sin(a) * 5.2 + .8)) for a in np.linspace(-.15, math.pi + .15, 17)]
        I = [(x * .88, y * .92) for x, y in O]
        return track(L) + sum(extrude([O[i], O[i + 1], I[i + 1], I[i]], 20) for i in range(16)).c("concrete") + (box(1.4, .08, .3).at(0, 5.42, 0).cen(5, 0, 0, 4)).c("glow_yellow") + sum(extrude([(O[i][0] * 1.1, O[i][1] * 1.08), (O[i + 1][0] * 1.1, O[i + 1][1] * 1.08), I[i + 1], I[i]], .8) for i in range(16)).c("stone").at(0, 0, 10).mz() + (box(.1, .5, 20).at(4.55, .8, 0)).mx().c("yellow")
    if k == 18:
        return track(L) + box(7, .28, 20).at(7.5, 0, 0).c("concrete") + box(.12, .012, 20).at(4.4, .28, 0).c("white") + sum((box(3.0, .012, .12).at(9.2, .28, z) + box(.12, .012, 4.4).at(7.7, .28, z + 2.2)).c("yellow") for z in (-9.5, -4.5, .5, 5.5)) + (box(.25, .8, 14).at(4.15, .28, 0)).c("white") + text("PIT", 1.6, .02).rx(-90).at(6.0, .28, 9.0).c("white")
    if k == 19:
        P = line(-10, 10, 16)
        ws = [W - 1.6 * (sm(t * 3) if t < 1 / 3 else 1 if t < 2 / 3 else sm(3 - 3 * t)) for t in np.linspace(0, 1, 17)]
        m = Mesh()
        for i in range(16):
            a, b, z0, z1 = ws[i], ws[i + 1], P[i][2], P[i + 1][2]
            m += slab([(-a, z0), (-b, z1), (b, z1), (a, z0)], .3).c("asphalt") + (slab([(a - .45, z0), (b - .45, z1), (b, z1), (a, z0)], .4)).mx().c(("red", "white")[i % 2])
            if i % 2:
                m += box(.18, .315, 1.25).at(0, 0, (z0 + z1) / 2).c("white")
        return m + (cyl(.22, .7, 9).at(3.0, 0, 0).cen(5, 0, 0, 1.2)).mx().c("orange")
    if k == 20:
        ch = lambda c: extrude([(-1.6, 0), (0, 1.1), (1.6, 0), (1.6, .8), (0, 1.9), (-1.6, .8)][::-1], .02).rx(-90).c(c)
        return track(S, dash=None, curb=("orange", "yellow")) + box(4.2, .02, 8.4).at(0, .3, 0).c("navy") + sum((lambda q: Mesh(q.v * np.array((1, 1, -1)), q.f[:, ::-1], q.col, q.sm))(ch(("glow_orange", "glow_yellow")[i % 2])).at(0, .33, -3.7 + i * 1.7) for i in range(4))
    if k == 21:
        P = arc(0, 14, 14, 0, 180, 18) + arc(0, -14, 14, 180, 360, 18)
        return track(P, loop=True) + slab([(x * .72, z * .72 if abs(z) < 14 else (abs(z) - 14) * .72 * np.sign(z) + 14 * np.sign(z)) for x, _, z in P[::-1]], .2).c("grass") + checker(6.8, 1.2, 16, 3, .31).at(14, 0, 0)
    D = dict(c="dirt", curb=None, dash=None, lines=False)
    berm = lambda P: sweep(P, [(-W - .9, 0), (-W + .3, 0), (-W + .1, .34), (-W - .35, .6)]).c("mud") + sweep(P, [(W - .3, 0), (W + .9, 0), (W + .35, .6), (W - .1, .34)]).c("mud")
    ruts = lambda P: (sweep(P, rect(-1.5, -.9, .2, .315)) + sweep(P, rect(.9, 1.5, .2, .315))).c("mud")
    if k == 22:
        return track(S, **D) + berm(S) + ruts(S) + sum(rock(.2, i).at(4.6 * (-1) ** i, .2, -4 + i * 1.3) for i in range(7)).c("stone")
    if k == 23:
        return track(small(10), **D) + berm(small(10)) + ruts(small(10))
    if k == 24:
        P = [(0, .45 * (1 - math.cos(t * math.tau * 5)) / 2, -5 + 10 * t) for t in np.linspace(0, 1, 41)]
        return track(P, **D) + box(8, .1, 10).c("mud") + berm(S)
    if k == 25:
        P = [(0, y, z) for z, y in ((-10, 0), (-7, .1), (-5, .6), (-3, 1.5), (-1.6, 2.1), (1.2, 2.1), (3, 1.4), (5.5, .5), (8, .08), (10, 0))]
        return track(P, **D) + loft([[(W - .05, 0, z), (W - .05, max(y, .01) + .1, z), (-W + .05, max(y, .01) + .1, z), (-W + .05, 0, z)] for _, y, z in P]).c("mud") + (cyl(.05, 1.6, 5).at(4.3, 0, -1.6).c("white") + box(.03, .5, .8).at(4.3, 1.1, -1.2).c("orange")).mx()
    if k in (26, 27):
        P = S if k == 26 else small(10)
        return track(P, c="ice", curb=None, dash=None, lines=False) + sweep(P, [(-W - .8, 0), (-W + .4, 0), (-W + .2, .5), (-W - .3, .75)]).c("snow") + sweep(P, [(W - .4, 0), (W + .8, 0), (W + .3, .75), (W - .2, .5)]).c("snow") + sum(sweep([P[i], P[i + 2]], rect(x, x + .1, .2, .312)) for i, x in ((0, -1.6), (2, .9), (4, -.4))).c("white")
    if k in (28, 29, 30):
        P = S if k == 28 else small(12) if k == 29 else [(0, 1.2 * math.sin(t * math.tau), -10 + 20 * t) for t in np.linspace(0, 1, 21)]
        cs = ("red", "orange", "yellow", "lime", "cyan", "blue", "violet", "hotpink")
        return sum(sweep(P, rect(-W + i, -W + i + 1, 0, .3)).c(c) for i, c in enumerate(cs)) + (sweep(P, rect(-W - .3, -W, 0, .45)) + sweep(P, rect(W, W + .3, 0, .45))).c("glow_white") + sum(extrude(star(5, .3, .13), .02).rx(-90).at(P[j][0] + x, P[j][1] + .33, P[j][2]).c("glow_white") for j, x in ((1, -2), (3, 1.5), (5, -.5)) if k != 30)
    if k in (31, 32):
        P = S if k == 31 else small(12)
        g = sum(sweep(P, rect(x - .04, x + .04, .2, .312)) for x in (-2, 0, 2)).c("glow_purple")
        R, _, _ = frames(P)
        return track(P, c="black", curb=None, dash=None, lines=False) + (sweep(P, rect(-W, -W + .2, 0, .5))).c("glow_cyan") + sweep(P, rect(W - .2, W, 0, .5)).c("glow_pink") + g + sum(sweep([tuple(np.array(p) - r * 3.8 + (0, .0, 0)), tuple(np.array(p) + r * 3.8)], rect(-.04, .04, .2, .311)) for p, r in zip(P[1::2], R[1::2])).c("glow_purple")
    if k == 33:
        return track(L, dash=None) + sum((lambda q: q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm))(loft([[(W + math.sin(a) * 5, .3 + 5 - math.cos(a) * 5, z) for a in (t0, t1)] + [(W + math.sin(a) * 5.35, .3 + 5 - math.cos(a) * 5.35, z) for a in (t1, t0)] for z in (-10, 10)])).c(c) for t0, t1, c in ((0, .32, "asphalt"), (.32, .64, "asphalt"), (.64, .96, "steel"), (.96, 1.28, "steel"), (1.28, 1.6, "orange"))) + (rod((9.3, 5.2, 0), (9.6, 0, 0), .15, 5) + rod((8.2, 2.4, 0), (9.6, 0, 0), .1, 5)).cen(5, 0, 0, 4.6).c("steel")
    g = rng(4)
    if k == 34:
        return box(10, .25, 10).c("dirt") + box(10, .08, 10).at(0, .22, 0).c("grass") + sum(cone(.05, .25, 3).at(float(x), .3, float(z)) for x, z in g.uniform(-4.7, 4.7, (40, 2))).c("grass_dark")
    return box(10, .2, 10).c("dirt") + ground(10, 10, 14, lambda x, z: .08 * math.sin(z * 3.1) * (abs(x) < 4.8), .15).at(0, .25, 0).c("sand") + (torus(.32, .13, 12, 6).at(0, .33, 4.7).cen(13, .74)).c("rubber")


@model("racing race trackside pit prop", v={n: dict(k=i) for i, n in enumerate(("tire_wall", "tire_wall_painted", "barrier_red", "barrier_curve", "guardrail", "hay_bales", "chevron_sign", "corner_sign", "brake_boards", "start_gantry", "finish_arch", "start_lights", "grandstand", "grandstand_small", "podium", "pit_garage", "pit_wall", "pit_crew_jack", "tool_trolley", "fuel_rig", "tire_rack", "wheel_gun", "timing_tower", "marshal_post", "flag_checkered", "flag_yellow", "flag_red", "flag_green", "banner_fence", "camera_tower", "ad_blimp_sign", "helmet", "steering_wheel", "race_wheel", "engine_block", "trophy_race", "lap_board", "tent_team", "transporter_ramp", "floodlight_race"))}, limit=9000)
def raceway(k):
    tire = lambda c="rubber": torus(.24, .1, 14, 6).at(0, .1, 0).c(c)
    if k in (0, 1):
        return sum(tire("rubber" if k == 0 else ("red", "white")[(i // 2) % 2]).at(-1.7 + i * .68, y * .2, 0) for i in range(6) for y in range(5))
    if k == 2:
        return sum(extrude([(-.3, 0), (.3, 0), (.28, .15), (.12, .35), (.08, .8), (-.08, .8), (-.12, .35), (-.28, .15)], 1.0).at(0, 0, -1.5 + i).c(("red", "white")[i % 2]) for i in range(4)).ry(90)
    if k == 3:
        P = arc(-5, -5, 9.6, 0, 90, 12)
        return sum(sweep(P[i:i + 2], [(-.3, 0), (.3, 0), (.28, .15), (.12, .35), (.08, .8), (-.08, .8), (-.12, .35), (-.28, .15)]).c(("red", "white")[i % 2]) for i in range(12))
    if k == 4:
        return sum(extrude([(-.0, 0), (.06, .08), (0, .16), (.06, .24), (0, .32), (-.03, .32), (.03, .24), (-.03, .16), (.03, .08), (-.03, 0)], 4).ry(90).at(0, y, .1) for y in (.2, .6)).c("silver") + (box(.12, 1.0, .1).cen(3, 1.8)).c("steel")
    if k == 5:
        return sum((box(1.1, .5, .55, .04).c("straw") + (box(.02, .505, .56).at(.28, 0, 0)).mx().c("wood")).at(x, y, z) for x, y, z in ((-1.15, 0, 0), (0, 0, 0), (1.15, 0, 0), (-.58, .5, 0), (.58, .5, 0)))
    if k == 6:
        return box(2.4, .9, .08).at(0, .6, 0).c("yellow") + sum(extrude([(0, 0), (.3, 0), (.6, .4), (.3, .8), (0, .8), (.3, .4)], .02).at(-1.05 + i * .55, .65, .045).c("black") for i in range(4)) + (box(.1, .7, .08).at(.9, 0, 0)).mx().c("steel")
    if k == 7:
        A = curve([(-.35, .1, 0), (-.35, .5, 0), (-.1, .7, 0), (.25, .7, 0)])
        return box(1.4, 1.1, .06, .02).at(0, 1.2, 0).c("white") + tube(A, .06, 5).at(0, 1.35, .04).c("red") + cone(.17, .25, 3).rz(-90).at(.25, 2.05, .04).c("red") + (box(.08, 1.3, .06).at(.5, 0, 0)).mx().c("steel") + text("3", .4, .02).at(.15, 1.38, .03).c("black")
    if k == 8:
        return sum((box(.7, 1.2, .06).at(0, .5, 0).c("white") + text(t, .32, .02).at(0, .9, .03).c("black") + (box(.62, .08, .02).at(0, .6, .03)).c("red") + box(.08, .5, .05).c("steel")).at(x, 0, 0) for x, t in ((-1, "150"), (0, "100"), (1, "50")))
    if k in (9, 10):
        c, t = (("charcoal", "START") if k == 9 else ("red", "FINISH"))
        leg = sum(rod((x, 0, z), (x, 6, z), .07, 5) for x in (4.6, 5.4) for z in (-.4, .4)) + sum(rod((4.6, y, .4), (5.4, y + .9, .4), .04, 4) + rod((4.6, y + .9, -.4), (5.4, y, -.4), .04, 4) + rod((5.4, y, .4), (5.4, y + .9, -.4), .04, 4) for y in np.arange(0, 5.5, .95))
        return leg.mx().c("steel") + box(11.4, 1.6, .9, .05).at(0, 5.6, 0).c(c) + text(t, 1.0, .05).at(0, 5.9, .45).c("white") + text(t, 1.0, .05).at(0, 5.9, .45).ry(180).c("white") + (checker(3.2, 1.2, 8, 3).rx(90).at(3.9, 6.4, .46) if k == 10 else Mesh()).mx() + (box(1.3, .3, 1.5).at(5, 0, 0)).mx().c("concrete") + (sum(cyl(.17, .12, 12).rx(90).at(-1.2 + i * .6, 5.35, .4) for i in range(5)).c("glow_red") + box(3.2, .5, .3).at(0, 5.1, .2).c("black") if k == 9 else sum(box(.3, .6, .02).at(-4.4 + i * .8, 5.0, .4) for i in range(12)).c("gold"))
    if k == 11:
        return cyl(.09, 3.0, 8).c("steel") + box(.6, .15, .6).c("concrete") + box(2.6, .9, .25, .03).at(0, 2.7, .05).c("black") + sum(cyl(.17, .06, 14).rx(90).at(-1.0 + i * .5, y, .17).c("glow_red" if y > 3.1 else "charcoal") for i in range(5) for y in (3.35, 2.93)) + sum(pipe(.2, .18, .14, 12).rx(90).at(-1.0 + i * .5, y, .17) for i in range(5) for y in (3.35, 2.93)).c("gray")
    if k in (12, 13):
        n, w = (9, 14) if k == 12 else (5, 7)
        g = rng(3)
        m = sum(box(w, .45 * (i + 1), .85).at(0, 0, -i * .85) for i in range(n)).c("concrete") + sum(box(.5, .08, .4).at(x, .45 * (i + 1) + .3, -i * .85 - .1) + box(.5, .4, .07).at(x, .45 * (i + 1) + .35, -i * .85 - .3) for i in range(n) for x in np.arange(-w / 2 + .5, w / 2 - .3, 1.0)).c("blue" if k == 12 else "red")
        ppl = Mesh()
        for i in range(n):
            for x in np.arange(-w / 2 + .5, w / 2 - .3, 1.0):
                if g.random() < .55:
                    y, z = .45 * (i + 1) + .38, -i * .85 - .08
                    ppl += (box(.34, .45, .22).at(x, y, z)).c(("red", "yellow", "white", "blue_dark", "lime", "orange")[int(g.integers(6))]) + box(.2, .22, .2).at(x, y + .47, z).c(("skin1", "skin2", "skin3", "skin4")[int(g.integers(4))])
        roofz = -n * .85
        return m + ppl + (box(w + .4, .2, n * .85 + 1).rx(-6).at(0, .45 * n + 3.2, -n * .42)).c("white") + (box(.2, .45 * n + 3.2, .2).at(0, 0, roofz + .3).cen(4, (w - .5) / 3)).c("steel") + box(w, .45 * n + .8, .12).at(0, 0, roofz + .45).c("lightgray") + sum(box(w / 7 - .05, .7, .05).at(-w / 2 + w / 14 + i * w / 7, .0, .47).c(("red", "white")[i % 2]) for i in range(7))
    if k == 14:
        return (box(1.4, 1.0, 1.2, .02).c("gold") + text("1", .6, .03).at(0, .2, .6).c("white")) + (box(1.4, .7, 1.2, .02).c("silver") + text("2", .45, .03).at(0, .13, .6).c("white")).at(-1.42, 0, 0) + (box(1.4, .5, 1.2, .02).c("bronze") + text("3", .34, .03).at(0, .08, .6).c("white")).at(1.42, 0, 0) + box(5, 3, .1).at(0, 0, -1.0).c("navy") + text("WINNERS", .5, .03).at(0, 2.3, -.95).c("gold") + checker(5, .4, 24, 2).rx(90).at(0, 2.0, -.94)
    if k == 15:
        return box(7, .15, 7).c("concrete") + (box(.25, 3.6, 7).at(3.4, 0, 0)).mx().c("white") + box(7, 3.6, .2).at(0, 0, -3.4).c("white") + box(7.4, .3, 7.6).at(0, 3.6, .1).c("charcoal") + box(7.4, .9, .2).at(0, 3.3, 3.95).c("red") + text("PIT 1", .5, .05).at(0, 3.5, 4.05).c("white") + raceway(18).at(-2.6, .15, -2.4) + raceway(20).at(2.4, .15, -2.7) + box(2.4, .02, 4.6).at(0, .15, .3).c("gray") + (box(.12, .03, 4.6).at(1.2, .15, .3)).mx().c("yellow") + (box(1.6, .06, .2).at(0, 3.5, 0).cen(3, 0, 0, 2)).c("glow_white") + box(1.5, .9, .06).at(0, 1.6, -3.28).c("screen")
    if k == 16:
        return box(5, 1.0, .3).c("white") + box(5.02, .2, .32).at(0, .5, 0).c("red") + (box(.05, 1.5, 1.0).at(2.4, 1.0, -.6)).mx().c("steel") + box(5, .08, 1.6).at(0, 2.5, -.5).c("red") + box(4.6, .06, .5).at(0, 1.1, -.4).c("gray") + sum((box(.6, .42, .05).at(0, 1.4, -.25).c("black") + box(.54, .36, .055).at(0, 1.43, -.25).rx(0).c("screen")) .at(x, 0, 0) for x in (-1.5, -.75, 0, .75, 1.5)) + sum((cyl(.18, .06, 10).at(0, .85, 0).c("black") + cyl(.03, .85, 6).c("steel")).at(x, 0, -1.0) for x in (-1.5, -.5, .5, 1.5))
    if k == 17:
        return box(.5, .08, 1.0, .02).at(0, .06, 0).c("red") + rod((0, .12, -.45), (0, 1.0, -1.1), .025, 6).c("silver") + rod((-.2, 1.0, -1.1), (.2, 1.0, -1.1), .025, 6).c("black") + box(.35, .06, .25, .01).at(0, .16, .4).c("steel") + (cyl(.07, .06, 10).rz(-90).at(.22, .07, .35) + cyl(.09, .06, 10).rz(-90).at(.22, .09, -.4)).mx().c("rubber")
    if k == 18:
        return box(.8, .85, .5, .015).at(0, .12, 0).c("red") + sum(box(.72, .02, .02).at(0, .25 + i * .14, .26) for i in range(5)).c("silver") + box(.84, .03, .54).at(0, .97, 0).c("charcoal") + (ico(.06, 1).at(.32, .06, .18)).mx().mz().c("black") + box(.3, .1, .2, .01).at(-.15, 1.0, 0).c("blue") + rod((.1, 1.02, -.1), (.32, 1.02, .12), .015, 5).c("silver")
    if k == 19:
        return cyl(.35, 1.4, 14).at(0, .3, 0).c("yellow") + dome(.35, 14, 3, .15).at(0, 1.7, 0).c("yellow") + (rod((.28, .4, 0), (.4, 0, 0), .03, 5)).rad(4).c("steel") + tube(curve([(0, .5, .35), (.2, .2, .7), (.5, .1, .9), (.7, .6, .8), (.8, .9, .6)]), .04, 6).c("black") + cyl(.06, .3, 8).rz(-40).at(.75, .85, .6).c("red") + text("FUEL", .2, .02).at(0, 1.0, .35).c("black")
    if k == 20:
        return (box(.05, 1.5, .05).at(.8, 0, .22)).mx().mz().c("steel") + (rod((-.8, .25, .15), (.8, .25, .15), .02, 5) + rod((-.8, .9, .15), (.8, .9, .15), .02, 5)).mz().c("steel") + sum(raceway(33).ry(90).at(-.6 + i * .4, y, 0) for i in range(4) for y in (.27, .92))
    if k == 21:
        return cyl(.05, .22, 10).rx(90).at(0, .2, -.08).c("red") + cyl(.025, .1, 8).rx(90).at(0, .2, .14).c("steel") + extrude(ngon(6, .035), .05).at(0, .2, .25).c("silver") + box(.05, .17, .07, .015).rx(-10).at(0, .02, -.02).c("black") + tube(curve([(0, .03, -.03), (0, -.0, -.15), (.1, .0, -.35), (.3, .01, -.4)]), .012, 5).c("yellow")
    if k == 22:
        return box(1.2, 9, 1.2).c("charcoal") + sum((box(1.1, .55, .05).at(0, 1.5 + i * .72, .6).c("black") + text(f"{10 - i} {n}", .25, .02).at(0, 1.65 + i * .72, .62).c("glow_yellow")) for i, n in zip(range(10), ("07", "44", "12", "88", "23", "05", "61", "99", "31", "16"))) + box(1.4, .7, 1.4).at(0, 9, 0).c("red") + text("LAP", .4, .03).at(0, 9.15, .7).c("white") + box(1.8, .4, 1.8).c("concrete")
    if k == 23:
        return box(2, .12, 2).at(0, 1.5, 0).c("wood") + (box(.12, 3.8, .12).at(.9, 0, .9)).mx().mz().c("steel") + box(2.3, .1, 2.3).at(0, 3.8, 0).c("orange") + (box(2, .08, .06).at(0, 2.4, .95) + box(2, .08, .06).at(0, 2.0, .95)).c("steel") + (box(.06, .08, 2).at(.95, 2.4, 0)).mx().c("steel") + (rod((.3, 0, -1.6), (.3, 1.6, -1.0), .03, 4)).mx().c("steel") + sum(box(.6, .04, .1).at(0, .25 + i * .3, -1.5 + i * .11) for i in range(5)).c("steel") + cyl(.02, 1.0, 5).at(.8, 1.6, .9).c("white") + box(.5, .35, .02).at(1.05, 2.25, .9).c("yellow")
    if k in (24, 25, 26, 27):
        n = 8
        c = {25: "yellow", 26: "red", 27: "green"}.get(k)
        f = Mesh()
        for i in range(n):
            for j in range(6):
                x0, x1 = i * .11, (i + 1) * .11
                z = lambda x: .06 * math.sin(x * 8) * x * 1.2
                q = loft([[(x, .75 + j * .11, z(x) - .004), (x, .86 + j * .11, z(x) - .004), (x, .86 + j * .11, z(x) + .004), (x, .75 + j * .11, z(x) + .004)] for x in (x0, x1)])
                f += (q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm)).c(c or ("black", "white")[(i + j) % 2])
        return Obj(cyl(.018, 1.45, 7).c("wood_light") + ico(.028, 1).at(0, 1.45, 0).c("gold")).node("flag", f, (0, 1, 0)).anim("wave", {"flag": [(0, (0, 0, 0)), (.25, (0, 40, 8)), (.75, (0, -40, -8)), (1, (0, 0, 0))]})
    if k == 28:
        return (cyl(.04, 1.3, 6).cen(4, 2)).c("steel") + sum((box(1.96, 1.0, .03).at(-2 + i * 2, .2, .05).c(c) + text(t, .4, .02).at(-2 + i * 2, .5, .065).c(d)) for i, (c, d, t) in enumerate((("blue", "white", "TURBO"), ("yellow", "black", "ZOOM"), ("red", "white", "DRIFT"))))
    if k == 29:
        return (rod((.9, 0, .9), (.6, 5, .6), .06, 5)).mx().mz().c("steel") + sum((rod((-.85 + y * .055, y, .85 - y * .055), (.85 - y * .055 - .06, y + 1.2, .85 - y * .055 - .06), .035, 4)).rad(4) for y in (0, 1.25, 2.5, 3.75)).c("steel") + box(1.8, .1, 1.8).at(0, 5, 0).c("steel") + (box(1.8, .05, .05).at(0, 5.9, .87) + box(.05, .9, .05).at(.87, 5, .87)).rad(4).c("yellow") + (box(.3, .35, .7, .03).rx(12).at(0, 6.1, .2) + cyl(.12, .3, 10).rx(102).at(0, 6.18, .5) + rod((0, 5.1, .1), (0, 6.1, .1), .05, 6)).c("black") + box(.3, .5, .2).at(.0, 5.1, -.5).c("blue")
    if k == 30:
        return cyl(.25, 8, 10).c("steel") + box(5, 2.6, .5, .05).at(0, 7.5, 0).c("navy") + text("GRAND", .7, .05).at(0, 8.9, .25).c("yellow") + text("PRIX", .7, .05).at(0, 7.9, .25).c("white") + sum(ico(.09, 0).at(x, y, .26) for x, y in [(-2.3 + i * .46, 7.65) for i in range(11)] + [(-2.3 + i * .46, 9.95) for i in range(11)]).c("glow_yellow") + box(1.4, .4, 1.4).c("concrete")
    if k == 31:
        return ico(.15, 2).sc(.95, 1, 1.1).at(0, .15, 0).c("red").cif("white", lambda x, y, z: abs(x) < .035) + wrap(box(.24, .085, .012), .17).at(0, .125, -.02).c("glass_dark") + torus(.11, .02, 14, 5).at(0, .03, 0).c("black") + box(.12, .04, .05, .01).at(0, .05, .135).c("black") + (cyl(.02, .01, 8).rz(-90).at(.14, .17, 0)).mx().c("silver")
    if k == 32:
        return (extrude([(-.14, -.06), (-.1, -.09), (.1, -.09), (.14, -.06), (.14, .06), (.1, .09), (-.1, .09), (-.14, .06)], .03, .008).c("charcoal") + (box(.045, .14, .045, .012).at(.15, -.07, 0)).mx().c("black") + box(.12, .05, .01).at(0, .015, .017).c("screen") + sum(cyl(.01, .012, 7).rx(90).at(x, y, .015).c(c) for x, y, c in ((-.08, -.03, "red"), (.08, -.03, "blue"), (-.09, .05, "yellow"), (.09, .05, "green"), (-.04, -.06, "orange"), (.04, -.06, "white"))) + cyl(.03, .1, 8).rx(-90).c("steel")).at(0, .1, 0)
    if k == 33:
        return (lathe([(.17, -.13), (.27, -.13), (.3, -.1), (.3, .1), (.27, .13), (.17, .13), (.17, -.13)], 18, True).c("rubber") + pipe(.18, .165, .2, 18).at(0, -.1, 0).c("steel") + (box(.03, .03, .16).at(0, .08, .09)).rad(5).c("silver") + cyl(.04, .05, 8).at(0, .07, 0).c("gold") + pipe(.302, .295, .04, 18).at(0, -.02, 0).c("charcoal") + (torus(.235, .006, 18, 3).at(0, .131, 0)).c("yellow")).rx(90).at(0, .3, 0)
    if k == 34:
        return box(.4, .35, .6, .02).at(0, .15, 0).c("gray") + (box(.22, .16, .56, .02).rz(-35).at(.17, .46, 0)).mx().c("red") + box(.2, .14, .4, .03).at(0, .6, 0).c("silver") + cyl(.12, .06, 14).at(0, .74, 0).c("chrome") + sum(tube([(.24, .4, z), (.36, .36, z), (.38, .22, z - .05)], .025, 5) for z in (-.2, -.07, .07, .2)).mx().c("bronze") + (cyl(.1, .04, 12).at(0, .25, 0) + cyl(.07, .04, 12).at(0, .5, 0) + cyl(.06, .04, 12).at(.14, .4, 0)).rx(0).map(lambda x, y, z: (x, .25 + z, .31 + y * .05)).c("steel") + (box(.06, .15, .06).at(.15, 0, .2)).mx().mz().c("steel")
    if k == 35:
        return box(.24, .08, .24, .01).c("black") + box(.12, .03, .01).at(0, .03, .12).c("gold") + cyl(.03, .1, 9).at(0, .08, 0).c("gold") + lathe([(.03, .18), (.1, .24), (.14, .36), (.15, .5), (.135, .5), (.125, .37), (.09, .26), (0, .22)], 14).c("gold") + (tube(curve([(.13, .46, 0), (.22, .47, 0), (.22, .34, 0), (.11, .28, 0)]), .012, 5)).mx().c("gold") + raceway(33).sc(.28).at(0, .32, .13).ry(0)
    if k == 36:
        return box(.8, 1.1, .04).at(0, .6, 0).c("black") + text("LAP 3", .16, .01).at(0, 1.45, .02).c("yellow") + text("P1", .26, .01).at(0, 1.08, .02).c("white") + text("+2.4", .2, .01).at(0, .72, .02).c("lime") + cyl(.02, .7, 6).c("steel") + cyl(.012, .3, 5).rx(0).at(0, .45, 0).c("steel")
    if k == 37:
        return (cyl(.05, 2.6, 6).at(2, 0, 2)).mx().mz().c("white") + hip(4.4, 1.2, 4.4).at(0, 2.6, 0).c("red") + (box(4.4, .4, .04).at(0, 2.3, 2.18)).rad(4).c("white") + text("TEAM RACE", .24, .02).at(0, 2.38, 2.2).c("red") + box(4, 2.2, .04).at(0, .2, -2).c("white") + box(2.4, .05, .8).at(0, .8, -1.2).c("charcoal") + (box(.05, .8, .05).at(1.1, 0, -1.2)).mx().c("steel")
    if k == 38:
        return (box(.5, .08, 4).rx(14).at(.75, .5, 0)).mx().c("steel") + (box(.5, .02, .06).rep(13, 0, 0, .3).at(0, .08, -1.8)).rx(14).at(.75, .5, 0).mx().c("gray") + (box(.4, .95, .1).at(.75, 0, -1.9)).mx().c("yellow")
    return (box(.3, 12, .3).c("steel") + box(3, 1.8, .2).rx(12).at(0, 11.4, .3).c("charcoal") + (cyl(.3, .1, 10).rx(102).at(0, 0, 0).cen(4, .7).cen(2, 0, .8)).at(0, 12.3, .45).c("glow_white") + box(1.2, .4, 1.2).c("concrete"))


@model("racing kart powerup item", v={n: dict(k=i) for i, n in enumerate(("banana_peel", "oil_slick", "rocket", "rocket_triple", "spike_shell", "bomb_kart", "nitro", "bubble_shield", "ink", "lightning", "horn", "ghost", "item_ring", "coin_line", "drift_smoke", "boost_flame"))}, limit=5000)
def kart_item(k):
    if k == 0:
        return (tube([(0, .28, 0), (.03, .2, 0), (.12, .06, 0), (.24, .02, 0), (.3, .03, 0)], [.03, .05, .06, .045, .01], 6).map(lambda x, y, z: (x, max(0, y), z * 1.3))).rad(4).c("yellow") + cyl(.022, .1, 6).at(0, .27, 0).c("wood")
    if k == 1:
        g = rng(3)
        P = [(math.cos(a) * r, math.sin(a) * r) for a, r in zip(np.linspace(math.tau, 0, 17)[:-1], g.uniform(.55, .95, 16))]
        return slab(P, .02).c("black") + slab([(x * .55 + .1, z * .45) for x, z in P], .024).c("violet") + slab([(x * .35 + .12, z * .28) for x, z in P], .028).c("navy") + ico(.1, 1).sc(1.3, .3, 1).at(1.0, 0, .3).c("black")
    rk = lambda: lathe([(.05, -.3), (.09, -.25), (.1, 0), (.09, .15), (.05, .28), (0, .34)], 11).c("red").cif("white", lambda x, y, z: y > .16) + pipe(.101, .095, .04, 11).at(0, .05, 0).c("yellow") + (extrude([(.08, -.28), (.22, -.34), (.2, -.2), (.09, -.08)], .02)).rad(4).c("blue") + cone(.05, .2, 6).rx(180).at(0, -.3, 0).c("glow_orange") + (ico(.02, 0).at(.04, .2, .07)).mx().c("black")
    if k == 2:
        return rk().rx(90)
    if k == 3:
        return sum(rk().rx(90).at(math.sin(a) * .24, .25 + math.cos(a) * .24, 0) for a in (0, 2.1, 4.2))
    if k == 4:
        return dome(.3, 14, 4, .26).at(0, .1, 0).c("blue") + lathe([(.0, .04), (.26, .03), (.34, .08), (.32, .13), (0, .13)], 14).c("cream") + sum(cone(.05, .14, 6).rx(t).ry(a).at(math.sin(math.radians(a)) * math.sin(math.radians(t)) * .27, .1 + math.cos(math.radians(t)) * .24, math.cos(math.radians(a)) * math.sin(math.radians(t)) * .27) for t, a in [(0, 0)] + [(52, i * 60) for i in range(6)]).c("white")
    if k == 5:
        return ico(.24, 2).at(0, .3, 0).c("black").smooth(60) + cyl(.07, .06, 10).at(0, .52, 0).c("silver") + tube([(0, .57, 0), (.03, .66, 0), (.1, .68, 0)], .015, 5).c("wheat") + ico(.04, 0).at(.11, .69, 0).c("glow_orange") + (ico(.05, 1).sc(.6, 1.2, .4).at(.075, .33, .22)).mx().c("white") + (ico(.06, 1).sc(1, .6, 1.4).at(.1, .04, .04)).mx().c("orange")
    if k == 6:
        return cyl(.1, .42, 14, b=.02).at(0, .02, 0).c("blue") + dome(.1, 14, 3, .06).at(0, .43, 0).c("blue") + cyl(.03, .08, 8).at(0, .48, 0).c("silver") + torus(.05, .012, 10, 4).at(0, .57, 0).c("red") + pipe(.102, .095, .14, 14).at(0, .15, 0).c("white") + wrap(text("N2O", .09, .003), .102).at(0, .175, 0).c("red")
    if k == 7:
        return ico(.9, 2).at(0, .9, 0).c("glass_blue").smooth(60) + tube(arc(0, 0, .82, 200, 250, 6), .025, 5).rx(-90).at(0, .9, .3).c("glow_white")
    if k == 8:
        return ico(.2, 2).sc(1, 1.1, 1).at(0, .42, 0).c("violet") + sum(tube(curve([(math.sin(a) * .13, .28, math.cos(a) * .13), (math.sin(a) * .2, .1, math.cos(a) * .2), (math.sin(a) * .34, .03, math.cos(a) * .34), (math.sin(a) * .38, .12, math.cos(a) * .38)], 1), [.06, .055, .05, .045, .035, .028, .015], 6) for a in np.linspace(.3, math.tau + .3, 9)[:-1]).c("violet") + (ico(.05, 1).at(.08, .45, .17).c("white") + ico(.025, 1).at(.085, .45, .215).c("black")).mx()
    if k == 9:
        return extrude([(.02, .6), (.22, .6), (.1, .36), (.24, .36), (-.1, -.05), (.0, .24), (-.14, .24)], .1, .02).at(0, .05, 0).c("glow_yellow")
    if k == 10:
        return lathe([(.03, 0), (.03, .1), (.05, .2), (.16, .34), (.14, .33), (.02, .2), (0, .2)], 12).rx(90).at(0, .2, 0).c("gold") + tube(curve([(0, .2, 0), (0, .2, -.15), (0, .32, -.2), (0, .32, -.02), (0, .2, -.05)]), .02, 5).c("gold") + ico(.09, 1).at(0, .2, -.26).c("red")
    if k == 11:
        return lathe([(.17, 0), (.21, .08), (.2, .3), (.13, .46), (0, .52)], 12).map(lambda x, y, z: (x, y + (.05 * math.sin(math.atan2(x, z) * 5) if y < .04 else 0), z)).at(0, .06, 0).c("white") + (ico(.035, 1).sc(1, 1.5, .5).at(.07, .38, .15)).mx().c("black") + ico(.04, 1).sc(1.2, .8, .5).at(0, .26, .19).c("hotpink") + (ico(.06, 1).sc(1.2, .7, .8).at(.22, .25, .05)).mx().c("white")
    if k == 12:
        return Obj(None).node("ring", torus(.8, .07, 28, 6).rx(90).at(0, 1, 0).c("glow_yellow") + (extrude(star(5, .1, .045), .03).at(0, .8, 0)).rx(0).at(0, 1, 0).c("gold"), (0, 1, 0)).anim("spin", {"ring": [(i * .5, (0, 90 * i, 0)) for i in range(5)]})
    if k == 13:
        return sum(cyl(.25, .06, 16, b=.01).at(0, -.03, 0).rx(90).ry(30).at(0, .35, -2 + i).c("gold") + cyl(.17, .065, 14).at(0, -.0325, 0).rx(90).ry(30).at(0, .35, -2 + i).c("yellow") for i in range(5))
    g = rng(6)
    if k == 14:
        return sum(ico(float(r), 1).at(float(x) * .5 * (1 + i * .1), float(r) * .8, -i * .16).c("white" if i % 3 else "lightgray") for i, (r, x) in enumerate(zip(np.linspace(.08, .32, 12), g.uniform(-.6, .6, 12))))
    return (cone(.12, .8, 8).rx(-90).c("glow_orange") + cone(.08, .5, 8).rx(-90).at(0, 0, .01).c("glow_yellow") + cone(.04, .28, 7).rx(-90).at(0, 0, .02).c("glow_white")).at(.0, .12, 0)
