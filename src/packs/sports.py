"""Sports and gym: balls, rackets, bats, goals, courts and pitches, gym machines, winter and water sports, podiums, scoreboards and stands."""
from font import text
from kit import *


def lines(*ps):
    """Flat painted boxes on the ground: (x, z, width, depth)."""
    return sum(box(w, .02, d).at(x, .11, z) for x, z, w, d in ps).c("white")


def ringline(r, x=0, z=0, a0=0, a1=360, w=.1, n=28):
    return extrude([(math.cos(math.radians(a)) * q + x, math.sin(math.radians(a)) * q + z) for q, r2 in ((r + w / 2, 0), (r - w / 2, 1)) for a in np.linspace(a0, a1, n + 1)[::(-1 if r2 else 1)]], .006).rx(90).at(0, .127, 0).c("white")


@model("sport ball", v={n: dict(k=i) for i, n in enumerate(("soccer", "basketball", "football", "baseball", "tennis", "volleyball", "golf", "bowling", "beach", "rugby", "ping_pong", "cricket", "medicine", "dodgeball", "puck", "shuttlecock", "exercise", "pool_eight", "frisbee", "lacrosse"))}, limit=2600)
def ball_sport(k):
    seam = lambda R, r, c, rots: sum(torus(R, r, 24, 4).rx(a).rz(b) for a, b in rots).c(c)
    if k == 0:
        p = ico(1, 0).v
        m = ico(.11, 3)
        near = lambda x, y, z: (p @ np.array((x, y, z))).max() / .11 > .925
        return m.c("white").cif("black", near).at(0, .11, 0)
    if k == 1:
        r = .12
        curve_ = lambda s: tube([(math.sin(t) * r * .82, math.cos(t) * r * .82, s * r * (.42 + .16 * math.cos(2 * t))) for t in np.linspace(0, math.tau, 21)[:-1]], .0022, 4, loop=True)
        cv = sum(curve_(s) for s in (-1, 1)).map(lambda x, y, z: tuple(np.array((x, y, z)) / math.sqrt(x * x + y * y + z * z) * r * 1.002))
        return (ico(r, 2).c("orange").smooth(60) + seam(r * 1.0, .0025, "black", ((0, 0), (90, 0))) + cv.c("black")).at(0, r, 0)
    if k in (2, 9):
        b = tube([(0, 0, z) for z in (-.14, -.125, -.09, -.04, 0, .04, .09, .125, .14)] if k == 2 else [(0, 0, z) for z in (-.14, -.13, -.1, -.05, 0, .05, .1, .13, .14)], [.004, .025, .058, .08, .085, .08, .058, .025, .004] if k == 2 else [.02, .045, .072, .09, .095, .09, .072, .045, .02], 12)
        if k == 2:
            return (b.c("wood") + sum(pipe(.0668, .055, .012, 12).rx(90).at(0, 0, z - .006) for z in (-.08, .08)).c("white") + box(.006, .006, .08).at(0, .081, 0).c("white") + box(.03, .006, .006).cen(6, 0, 0, .013).at(0, .083, 0).c("white")).at(0, .085, 0)
        return (b.c("white").cif("blue", lambda x, y, z: abs(z) > .075) + text("RUGBY", .03, .004).ry(90).at(.091, -.015, 0).c("blue")).at(0, .095, 0)
    if k in (3, 11):
        r = .037
        c = "white" if k == 3 else "red_dark"
        if k == 11:
            return (ico(r, 2).c(c).smooth(60) + seam(r, .0012, "white", ((0, 0),)) + (torus(r * .985, .0008, 24, 4).at(0, .004, 0)).c("white") + torus(r * .985, .0008, 24, 4).at(0, -.004, 0).c("white")).at(0, r, 0)
        st = lambda s: [np.array((s * (.36 + .34 * math.cos(2 * t)), math.cos(t) * .9, math.sin(t) * .9)) for t in np.linspace(0, math.tau, 29)[:-1]]
        cv = sum(tube([tuple(q / np.linalg.norm(q) * r) for q in st(s)], .001, 4, loop=True) for s in (-1, 1))
        return (ico(r, 2).c(c).smooth(60) + cv.c("red")).at(0, r, 0)
    if k == 4:
        r = .034
        cv = sum(tube([tuple(q / np.linalg.norm(q) * r) for q in [np.array((s * (.36 + .34 * math.cos(2 * t)), math.cos(t) * .9, math.sin(t) * .9)) for t in np.linspace(0, math.tau, 29)[:-1]]], .0014, 4, loop=True) for s in (-1, 1))
        return (ico(r, 2).c("lime").smooth(60) + cv.c("white")).at(0, r, 0)
    if k == 5:
        r = .105
        return (ico(r, 3).c("white").cif("blue", lambda x, y, z: max(abs(x), abs(y), abs(z)) == abs(x) and abs(y) < abs(x) * .33 or max(abs(x), abs(y), abs(z)) == abs(y) and abs(z) < abs(y) * .33 or max(abs(x), abs(y), abs(z)) == abs(z) and abs(x) < abs(z) * .33).cif("yellow", lambda x, y, z: max(abs(x), abs(y), abs(z)) == abs(x) and y > abs(x) * .33 or max(abs(x), abs(y), abs(z)) == abs(y) and z > abs(y) * .33 or max(abs(x), abs(y), abs(z)) == abs(z) and x > abs(z) * .33)).at(0, r, 0)
    if k == 6:
        b = ico(.0215, 2)
        return (b.c("white") + b.stud(cyl(.0026, .0004, 6), 70, 1).c("lightgray")).at(0, .034, 0) + cone(.002, .02, 6).rx(180).at(0, .02, 0).c("red") + cyl(.006, .002, 8, .0075).at(0, .0125, 0).c("red")
    if k == 7:
        return (ico(.108, 2).c("purple").smooth(60) + (cyl(.013, .004, 9).at(0, .1055, 0)).rx(28).c("black") + (cyl(.013, .004, 9).at(0, .1055, 0)).rx(14).rz(12).c("black") + (cyl(.013, .004, 9).at(0, .1055, 0)).rx(14).rz(-12).c("black")).at(0, .108, 0)
    if k == 8:
        cs = ("red", "white", "blue", "white", "yellow", "white")
        m = lathe([(max(.0, math.sin(a)) * .2, -math.cos(a) * .2) for a in np.linspace(0, math.pi, 11)], 24)
        for i, c in enumerate(cs):
            m = m.cif(c, lambda x, y, z: int((math.atan2(x, z) + math.pi) / math.tau * 6 - 1e-9) == i)
        return (m + (cyl(.03, .004, 10).at(0, .197, 0)).c("white")).at(0, .2, 0)
    if k == 10:
        return ico(.02, 2).at(0, .02, 0).c("orange").smooth(60)
    if k == 12:
        return (ico(.14, 2).c("leather_dark").smooth(60) + seam(.14, .004, "wheat", ((0, 0), (90, 0), (90, 90)))).at(0, .14, 0) + text("5KG", .05, .006).at(0, .115, .136).c("wheat")
    if k == 13:
        return ico(.11, 2).at(0, .11, 0).c("red").smooth(60)
    if k == 14:
        return cyl(.038, .025, 18, b=.003).c("black") + (box(.004, .018, .003).at(0, .0035, .0375)).rad(18).c("charcoal")
    if k == 15:
        return ico(.014, 1).sc(1, .9, 1).at(0, .0125, 0).c("white") + pipe(.0145, .012, .003, 10).at(0, .014, 0).c("red") + (extrude([(-.0035, 0), (.0035, 0), (.009, .05), (.006, .062), (-.006, .062), (-.009, .05)], .0008).rx(16).at(0, .016, .009)).rad(12).c("white") + torus(.017, .0008, 12, 4).at(0, .04, 0).c("lightgray")
    if k == 16:
        return ico(.325, 2).at(0, .325, 0).c("teal").smooth(60) + sum(torus(math.sqrt(.325 ** 2 - y * y), .004, 28, 4).at(0, .325 + y, 0) for y in (-.12, -.04, .04, .12)).c("teal")
    if k == 17:
        return ico(.029, 2).at(0, .029, 0).c("black").smooth(60) + cyl(.013, .002, 14).rx(90).at(0, .029, .0265).c("white") + text("8", .014, .001).at(0, .022, .0288).c("black")
    if k == 18:
        return lathe([(.135, 0), (.137, .012), (.12, .024), (0, .026), (0, .022), (.118, .02), (.13, .01), (.13, 0)], 22).c("cyan") + pipe(.075, .068, .0275, 22).c("white")
    return ico(.032, 2).at(0, .032, 0).c("orange").smooth(60) + rod((0, .06, 0), (0, .06, 0.001), .001, 3).c("orange")


@model("sport equipment racket bat", v={n: dict(k=i) for i, n in enumerate(("tennis_racket", "badminton_racket", "paddle", "baseball_bat", "bat_metal", "cricket_bat", "hockey_stick", "lacrosse_stick", "golf_driver", "golf_iron", "golf_putter", "golf_bag", "pool_cue", "bow", "arrow", "javelin", "discus", "hammer_throw", "shot_put", "fencing_foil", "paddle_kayak", "ski_pole", "boomerang", "dart"))}, pivot="grip", limit=2000)
def gear_sport(k):
    def racket(w, h, sh, c, n):
        hd = tube([(math.sin(a) * w, sh + h + math.cos(a) * h, 0) for a in np.linspace(0, math.tau, 21)[:-1]], .009, 6, loop=True).c(c)
        st = Mesh()
        for i in range(-n, n + 1):
            x = i / (n + 1) * w
            q = h * math.sqrt(1 - (x / w) ** 2)
            st += box(.0016, 2 * q, .0016).at(x, sh + h - q, 0)
            y = i / (n + 1) * h
            q = w * math.sqrt(1 - (y / h) ** 2)
            st += box(2 * q, .0016, .0016).at(0, sh + h + y, 0)
        return hd + st.c("white")
    grip = lambda a, b, r, c="black": cyl(r, b - a, 8).at(0, a, 0).c(c) + sum(torus(r, .0015, 8, 4).at(0, y, 0) for y in np.linspace(a + .02, b - .02, 5)).c("darkgray") + cyl(r * 1.15, .012, 8).at(0, a - .01, 0).c("darkgray")
    if k == 0:
        return racket(.125, .165, .27, "red", 7) + grip(-.1, .11, .016) + (rod((0, .11, 0), (.055, .29, 0), .008, 6)).mx().c("red") + rod((0, .11, 0), (0, .16, 0), .012, 6).c("red")
    if k == 1:
        return racket(.09, .12, .4, "blue", 6) + grip(-.08, .08, .012, "white") + cyl(.004, .33, 6).at(0, .08, 0).c("silver")
    if k == 2:
        return extrude([(math.sin(a) * .076, .13 + math.cos(a) * .08) for a in np.linspace(-2.6, 2.6, 15)], .006).c("wood_light") + (extrude([(math.sin(a) * .074, .13 + math.cos(a) * .078) for a in np.linspace(-2.45, 2.45, 15)], .002).at(0, 0, .004)).c("red") + extrude([(math.sin(a) * .074, .13 + math.cos(a) * .078) for a in np.linspace(-2.45, 2.45, 15)], .002).at(0, 0, -.004).c("black") + box(.028, .13, .022, .006).at(0, -.065, 0).c("wood")
    if k in (3, 4):
        c = "wood_light" if k == 3 else "silver"
        b = lathe([(.02, -.13), (.024, -.12), (.015, -.105), (.013, .05), (.018, .25), (.032, .5), (.034, .65), (.028, .7), (0, .705)], 12)
        return b.c(c).cif("black" if k == 4 else "wood_dark", lambda x, y, z: y < .12) + pipe(.033, .028, .05, 12).at(0, .52, 0).c("red" if k == 3 else "blue")
    if k == 5:
        return grip(-.12, .18, .016, "blue") + extrude([(-.018, .18), (.018, .18), (.052, .26), (.054, .72), (-.054, .72), (-.052, .26)], .035, .008).c("wheat") + box(.03, .4, .02, .008).at(0, .3, -.018).c("wheat") + box(.06, .1, .037).at(0, .55, 0).c("red")
    if k == 6:
        return box(.022, 1.2, .032, .004).at(0, -.35, 0).c("black") + box(.024, .2, .034, .004).at(0, .66, 0).c("white") + (box(.024, .07, .28, .004).rx(-6).at(0, -.41, .13)).c("black") + box(.026, .072, .1).rx(-6).at(0, -.408, .16).c("white")
    if k == 7:
        return cyl(.013, 1.0, 8).at(0, -.4, 0).c("blue") + tube([(-.012, .6, 0), (-.05, .7, 0), (-.08, .82, 0), (-.04, .87, 0), (.04, .87, 0), (.08, .82, 0), (.05, .7, 0), (.012, .6, 0)], .009, 5).c("white") + sum(rod((-.06 + i * .02, .68 + (i % 2) * .02, 0), (-.05 + i * .02, .85, -.05), .003, 3) for i in range(6)).c("white") + (box(.13, .003, .003).at(0, .74, -.02).rep(3, 0, .035, -.01)).c("white") + grip(-.42, -.2, .015)
    if k in (8, 9, 10):
        sh = cyl(.006, .9, 7).at(0, -.8, 0).c("silver") + grip(0, .24, .012)
        hd = {8: ico(.05, 1).sc(1.05, .55, 1).at(.02, -.8, .02).c("black") + box(.09, .042, .006).at(.02, -.82, .066).c("silver"), 9: extrude([(-.008, 0), (.075, 0), (.08, .045), (.06, .05), (-.008, .025)], .012, .002).rx(-20).at(0, -.825, 0).c("silver"), 10: box(.11, .028, .022, .004).at(.035, -.825, 0).c("red") + box(.05, .006, .05, .002).at(.035, -.825, -.03).c("red")}[k]
        return sh + hd
    if k == 11:
        cl = lambda x, z, h, m: cyl(.006, h, 5).at(x, .5, z).c("silver") + m.at(x, .5 + h, z)
        return (cyl(.13, .85, 12, .14).c("blue") + cyl(.135, .06, 12).c("black") + torus(.14, .015, 12, 5).at(0, .85, 0).c("black") + box(.16, .35, .08, .02).at(0, .12, .13).c("navy") + box(.12, .16, .06, .02).at(0, .55, .13).c("navy") + tube([(-.13, .75, 0), (-.24, .55, 0), (-.24, .35, 0), (-.13, .2, 0)], .018, 5).c("black") + cl(.05, .04, .5, ico(.045, 1).sc(1, .7, 1.1).c("red")) + cl(-.06, .03, .46, ico(.04, 1).sc(1, .7, 1.1).c("black")) + cl(0, -.06, .4, box(.07, .05, .012, .003).c("silver")) + cl(.07, -.05, .38, box(.07, .05, .012, .003).c("silver")) + (rod((.05, .6, -.13), (.12, 0, -.32), .008, 5)).mx().c("silver")).at(0, -.45, 0)
    if k == 12:
        return tube([(0, -.4, 0), (0, .1, 0), (0, 1.0, 0)], [.015, .012, .006], 8).c("wood_light").cif("wood_dark", lambda x, y, z: y < .1) + cyl(.0065, .015, 8).at(0, .99, 0).c("white") + cyl(.0165, .02, 8).at(0, -.41, 0).c("black")
    if k == 13:
        return tube(curve([(0, -.78, .1), (0, -.68, .02), (0, -.4, -.02), (0, -.12, .06), (0, .12, .06), (0, .4, -.02), (0, .68, .02), (0, .78, .1)]), .012, 6).c("red") + box(.035, .22, .06, .01).at(0, -.11, .055).c("wood_dark") + rod((0, -.77, .095), (0, .77, .095), .0015, 3).c("white") + box(.004, .1, .1).at(.022, .04, .09).c("black") + rod((0, .0, .1), (0, 0, .4), .005, 5).c("gray")
    if k == 14:
        return cyl(.004, .7, 6).at(0, -.35, 0).c("yellow") + cone(.006, .03, 6).at(0, .35, 0).c("silver") + (extrude([(.004, 0), (.02, -.01), (.02, .05), (.004, .07)], .0012).at(0, -.34, 0)).rad(3).c("red") + cyl(.005, .012, 6).at(0, -.36, 0).c("black")
    if k == 15:
        return tube([(0, 0, -1.2), (0, 0, -.8), (0, 0, 0), (0, 0, .8), (0, 0, 1.0), (0, 0, 1.3)], [.004, .01, .013, .011, .008, .001], 7).c("yellow").cif("silver", lambda x, y, z: z > 1.0) + sum(torus(.0135, .002, 7, 4).rx(90).at(0, 0, z) for z in np.linspace(-.08, .08, 7)).c("red")
    if k == 16:
        return lathe([(0, 0), (.05, 0), (.105, .02), (.105, .026), (.05, .046), (0, .046)], 20).at(0, -.023, 0).c("wood") + pipe(.112, .1, .01, 20).at(0, -.005, 0).c("silver") + (cyl(.025, .048, 12).at(0, -.024, 0)).c("silver")
    if k == 17:
        return ico(.06, 2).at(0, -.95, 0).c("gray").smooth(60) + rod((0, -.9, 0), (0, -.06, 0), .003, 5).c("silver") + tube([(0, -.06, 0), (.06, .0, 0), (-.06, 0, 0), (0, -.06, 0)], .008, 6).c("black")
    if k == 18:
        return ico(.06, 2).c("gunmetal").smooth(60)
    if k == 19:
        return cyl(.0035, .9, 5, .002).at(0, .05, 0).c("silver") + ico(.006, 0).at(0, .95, 0).c("red") + dome(.055, 14, 3, .025).rx(180).at(0, .06, 0).c("silver") + cyl(.013, .14, 7).at(0, -.11, 0).c("black") + ico(.017, 0).at(0, -.12, 0).c("silver")
    if k == 20:
        bl = lambda: extrude([(-.02, 0), (.02, 0), (.09, .12), (.1, .36), (.04, .47), (-.04, .47), (-.1, .36), (-.09, .12)], .012, .003)
        return cyl(.015, 1.3, 8).at(0, -.65, 0).c("charcoal") + bl().at(0, .6, 0).c("orange") + bl().rx(180).at(0, -.6, 0).ry(0).c("orange") + (torus(.018, .005, 8, 4).at(0, .45, 0)).c("black") + torus(.018, .005, 8, 4).at(0, -.45, 0).c("black")
    if k == 21:
        return cyl(.007, 1.0, 6, .009).at(0, -.95, 0).c("blue") + grip(-.07, .07, .015) + cone(.007, .05, 6).rx(180).at(0, -.95, 0).c("silver") + (rod((0, -.88, 0), (0, -.88, .05), .003, 4)).rad(6).c("black") + torus(.05, .005, 14, 4).at(0, -.88, 0).c("black") + tube([(0, .07, 0), (.03, .02, 0), (.03, -.08, 0), (0, -.03, 0)], .004, 4).c("black")
    if k == 22:
        return extrude([(-.02, 0), (0, .02), (.02, .015), (.26, -.12), (.28, -.15), (.26, -.17), (.0, -.045), (-.0, -.045), (-.26, -.17), (-.28, -.15), (-.26, -.12), (-.03, .01)], .012, .003).rx(90).c("wood") + (box(.012, .014, .05).ry(-28).at(.14, -.007, -.09)).mx().c("red") + (box(.012, .014, .05).ry(-28).at(.18, -.007, -.11)).mx().c("yellow")
    return cone(.0015, .035, 6).at(0, .06, 0).c("silver") + tube([(0, -.02, 0), (0, 0, 0), (0, .04, 0), (0, .06, 0)], [.003, .0055, .0055, .002], 8).c("gold") + cyl(.0025, .04, 6).at(0, -.06, 0).c("black") + (extrude([(.001, 0), (.016, -.005), (.016, .025), (.001, .035)], .0008).at(0, -.1, 0)).rad(4).c("red") + cyl(.0025, .04, 6).at(0, -.1, 0).c("black")


@model("sport goal net stadium field", v={n: dict(k=i) for i, n in enumerate(("soccer_goal", "basketball_hoop", "football_post", "hockey_goal", "tennis_net", "volleyball_net", "corner_flag", "cone", "hurdle", "starting_block", "high_jump", "podium", "scoreboard", "bleachers", "floodlight", "judge_chair", "lane_rope", "diving_board", "boxing_ring", "bowling_pin", "bowling_rack", "bowling_lane", "dugout", "finish_line", "archery_target", "balance_beam", "vault", "rings", "pommel", "climbing_wall", "halfpipe", "skate_rail", "golf_flag", "gate_slalom", "water_cooler", "bench_team"))}, limit=6000)
def stadium(k):
    def net(w, h, n, m, r=.004):
        return (box(r * 2, h, r).cen(n, w / (n - 1)) + sum(box(w, r * 2, r).at(0, h * i / (m - 1) - r, 0) for i in range(m))).c("white")
    post = lambda x, h, r=.05, c="white", z=0: cyl(r, h, 9).at(x, 0, z).c(c)
    if k == 0:
        W, H, D = 5, 2.2, 1.6
        fr = (cyl(.06, H, 10).at(W / 2, 0, 0) + rod((W / 2, H, 0), (W / 2, H, -.6), .03, 6) + rod((W / 2, H, -.6), (W / 2, 0, -D), .03, 6) + rod((W / 2, .03, 0), (W / 2, .03, -D), .03, 6)).mx() + cyl(.06, W + .12, 10).at(0, -W / 2 - .06, 0).rz(90).at(0, H, 0) + rod((-W / 2, .03, -D), (W / 2, .03, -D), .03, 6) + rod((-W / 2, H, -.6), (W / 2, H, -.6), .03, 6)
        L = math.hypot(H, D - .6)
        bk = net(W, L, 21, 10).rx(math.degrees(math.atan2(D - .6, H))).at(0, 0, -D)
        tp = net(W, .6, 21, 4).rx(-90).at(0, H, 0)
        sd = sum(rod((W / 2, y, 0), (W / 2, y, -.6 - (H - y) / H * (D - .6)), .004, 3) for y in np.linspace(.2, H, 9)) + sum(rod((W / 2, 0, -z), (W / 2, H if z <= .6 else H * (D - z) / (D - .6), -z), .004, 3) for z in np.linspace(.2, D - .1, 7))
        return fr.c("white") + bk + tp + sd.mx().c("white")
    if k == 1:
        return post(0, 2.6, .09, "charcoal", -1.0) + rod((0, 2.6, -1.0), (0, 3.2, -.12), .07, 8).c("charcoal") + box(.8, .1, .8, .02).at(0, 0, -1.0).c("charcoal") + box(1.8, 1.05, .05, .01).at(0, 2.9, 0).c("white") + (box(.6, .04, .01).at(0, 3.05, .026) + box(.6, .04, .01).at(0, 3.46, .026) + box(.04, .45, .01).at(.28, 3.05, .026).mx() + box(1.8, .05, .01).at(0, 2.9, .026) + box(1.8, .05, .01).at(0, 3.9, .026) + box(.05, 1.05, .01).at(.875, 2.9, .026).mx()).c("red") + torus(.23, .015, 18, 5).at(0, 3.05, .3).c("orange") + box(.1, .06, .08).at(0, 3.02, .05).c("orange") + sum(rod((math.sin(a) * .23, 3.05, .3 + math.cos(a) * .23), (math.sin(a + s) * .17, 2.83, .3 + math.cos(a + s) * .17), .005, 3) + rod((math.sin(a) * .17, 2.83, .3 + math.cos(a) * .17), (math.sin(a + s) * .13, 2.62, .3 + math.cos(a + s) * .13), .005, 3) for a in np.linspace(0, math.tau, 11)[:-1] for s in (.31, -.31)).c("white")
    if k == 2:
        return tube([(0, 0, -.8), (0, 2.2, -.8), (0, 2.7, -.5), (0, 3, 0)], .12, 9).c("yellow") + cyl(.08, 5.6, 9).at(0, -2.8, 0).rz(90).at(0, 3, 0).c("yellow") + (cyl(.06, 6, 8).at(2.8, 3, 0)).mx().c("yellow") + cyl(.2, 1.6, 12).at(0, 0, -.8).c("blue") + (box(.02, .3, .12).at(2.8, 9, .06)).mx().c("orange")
    if k == 3:
        return (cyl(.035, 1.2, 8).at(.9, 0, 0)).mx().c("red") + cyl(.035, 1.87, 8).at(0, -.935, 0).rz(90).at(0, 1.2, 0).c("red") + net(1.8, 1.3, 13, 9).rx(22).at(0, 0, -.7).c("white") + (tube([(.9, .03, 0), (.75, .03, -.5), (.3, .03, -.7), (0, .03, -.7)], .03, 6)).mx().c("red") + (sum(rod((.9, y, 0), (.86, y, -.65 + y * .4), .004, 3) for y in np.linspace(.15, 1.15, 7)) + sum(rod((.9 - z * .06, 0, -z), (.9 - z * .06, 1.2, -z), .004, 3) for z in (.12, .24))).mx().c("white")
    if k in (4, 5):
        W, y0, h = (8, .05, .9) if k == 4 else (6, 1.3, .95)
        n = net(W, h, 41 if k == 4 else 31, 8).at(0, y0, 0).c("black" if k == 4 else "white")
        return n + box(W, .06, .015).at(0, y0 + h - .03, 0).c("white") + (cyl(.05, y0 + h + .05, 10).at(W / 2 + .05, 0, 0)).mx().c("green" if k == 4 else "blue") + (box(.05, .9, .015).c("white") if k == 4 else (box(W, .05, .015).at(0, y0 - .02, 0).c("yellow") + (cyl(.14, 1.4, 9).at(W / 2 + .05, 0, 0)).mx().c("blue_dark")))
    if k == 6:
        return cyl(.02, 1.5, 7).c("yellow") + loft([[(.02 + x, 1.48 - x * .3, .012 + .04 * math.sin(x * 8)), (.02 + x, 1.48 - x * .3, -.012 + .04 * math.sin(x * 8)), (.02 + x, 1.12 + x * .3, -.012 + .04 * math.sin(x * 8)), (.02 + x, 1.12 + x * .3, .012 + .04 * math.sin(x * 8))][::-1] for x in np.linspace(0, .45, 5)]).c("red")
    if k == 7:
        return cone(.12, .3, 14).at(0, .015, 0).c("orange") + box(.3, .02, .3, .005).c("orange") + lathe([(.078, .13), (.055, .19)], 14, ).c("white") + cyl(.021, .04, 9, .012).at(0, .265, 0).c("orange")
    if k == 8:
        return (box(.04, .95, .04).at(.55, .02, 0) + box(.05, .04, .7).at(.55, 0, .3)).mx().c("silver") + box(1.2, .1, .03, .005).at(0, .92, 0).c("white") + sum(box(.12, .102, .031).at(x, .919, 0) for x in (-.45, -.15, .15, .45)).c("red")
    if k == 9:
        return box(.08, .03, .8).c("silver") + (wedge(.12, .18, .22).ry(180).at(.09, .03, .15).c("red") + wedge(.12, .18, .22).ry(180).at(-.09, .03, -.1).c("red")) + box(.25, .02, .08).at(0, 0, .38).c("black") + box(.25, .02, .08).at(0, 0, -.38).c("black")
    if k == 10:
        return (cyl(.03, 2.4, 8).at(2, 0, 0) + box(.4, .05, .4).at(2, 0, 0)).mx().c("silver") + cyl(.015, 4, 7).at(0, -2, 0).rz(90).at(0, 1.9, .04).c("white") + sum(cyl(.0155, .3, 7).at(0, -.15, 0).rz(90).at(x, 1.9, .04) for x in (-1.7, -.6, .6, 1.7)).c("red") + box(3.6, .6, 2.2, .06).at(0, 0, -1.4).c("blue") + box(3.62, .1, 2.22, .03).at(0, .25, -1.4).c("yellow")
    if k == 11:
        return sum(box(1, h, .9, .02).at(x, 0, 0).c(c) + box(1.02, .05, .92).at(x, h - .04, 0).c("white") + text(t, .34, .03).at(x, h * .5 - .14, .45).c("white") for x, h, c, t in ((0, 1.0, "gold", "1"), (-1, .7, "gray", "2"), (1, .5, "bronze", "3")))
    if k == 12:
        return (cyl(.12, 3.4, 9).at(1.8, 0, 0)).mx().c("charcoal") + box(5, 2.2, .3, .03).at(0, 2.4, 0).c("navy") + text("HOME", .3, .03).at(-1.4, 4.1, .16).c("white") + text("GUEST", .3, .03).at(1.4, 4.1, .16).c("white") + text("21", .8, .03).at(-1.4, 3.0, .16).c("glow_yellow") + text("14", .8, .03).at(1.4, 3.0, .16).c("glow_yellow") + text("08:42", .4, .03).at(0, 2.5, .16).c("glow_red") + (ico(.05, 0).rep(3, .14)).at(-.14, 3.4, .16).c("glow_green")
    if k == 13:
        return sum(box(5, .06, .5).at(0, .45 + i * .4, -i * .75).c("blue" if i % 2 == 0 else "sky") + box(5, .05, .4).at(0, .1 + i * .4, -i * .75 + .42).c("lightgray") for i in range(5)) + sum((beam((x, .05, .6), (x, 2.0, -3.1), .06, .08) + beam((x, 0, -3.1), (x, 2.1, -3.1), .08, .08) + beam((x, 0, .6), (x, 0.0, -3.1), .06, .06) + beam((x, 0, -1.2), (x, 1.05, -1.2), .06, .06)) for x in (-2.4, 0, 2.4)).c("steel") + (rod((2.45, 1.0, -.0), (2.45, 3.0, -3.2), .025, 5) + rod((2.45, 0, .2), (2.45, 1.0, 0), .025, 5) + rod((2.45, 2, -3.2), (2.45, 3.0, -3.2), .025, 5)).mx().c("silver") + (rod((-2.45, 3.0, -3.2), (2.45, 3.0, -3.2), .025, 5) + rod((-2.45, 2.5, -3.2), (2.45, 2.5, -3.2), .025, 5)).c("silver")
    if k == 14:
        return cyl(.22, 9, 9, .12).c("gray") + box(.8, .15, .8, .02).c("stone") + (box(2.4, 1.5, .1).at(0, 9, .05)).c("charcoal") + (cyl(.22, .16, 12).rx(90).cen(4, .56).rep(3, 0, .48, 0)).at(0, 9.27, .1).c("silver") + (cyl(.19, .17, 12).rx(90).cen(4, .56).rep(3, 0, .48, 0)).at(0, 9.27, .1).c("glow_white")
    if k == 15:
        return (rod((.32, 0, .4), (.25, 1.7, 0), .03, 5) + rod((.32, 0, -.4), (.25, 1.7, 0), .03, 5) + rod((.31, .5, .28), (.31, .5, -.28), .02, 5)).mx().c("white") + box(.62, .04, .06).rep(5, 0, .32, -.075).at(0, .2, .37).c("white") + box(.55, .06, .5, .02).at(0, 1.7, -.02).c("green") + box(.55, .5, .05, .02).at(0, 1.76, -.25).c("green") + (box(.05, .05, .45, .01).at(.28, 1.98, -.02)).mx().c("white") + tube([(.0, 3.2, -.28), (0, 1.7, -.28)], .02, 5).c("silver") + cone(.9, .35, 8).at(0, 2.95, -.2).c("green")
    if k == 16:
        return sum(cyl(.06, .1, 9).at(0, -.05, 0).rz(90).at(-1.9 + i * .125, .06, 0).c(("red", "white", "blue")[i // 4 % 3]) for i in range(31)) + rod((-2.05, .06, 0), (2.05, .06, 0), .008, 4).c("silver")
    if k == 17:
        return Obj((rod((.35, 0, -1.6), (.35, 3, -1.6), .04, 6) + rod((.35, 0, -.4), (.35, 3, -.4), .04, 6)).mx().c("steel") + box(.8, .1, 2.0).at(0, 3, -1.0).c("lightgray") + (box(.6, .04, .06).rep(9, 0, .33, 0)).at(0, .2, -2.0).c("silver") + (rod((.3, 0, -2.0), (.3, 3.9, -2.0), .025, 5)).mx().c("silver") + (tube([(.4, 3.1, -1.9), (.4, 3.9, -1.9), (.4, 3.9, -.2), (.4, 3.1, -.2)], .022, 5)).mx().c("silver") + cyl(.08, .6, 9).at(0, -.3, 0).rz(90).at(0, 3.12, -.4).c("gray")).node("board", box(.5, .06, 3.2, .01).at(0, 3.2, .6).c("sky") + box(.45, .005, .6).at(0, 3.26, 1.85).c("white"), (0, 3.2, -.9)).anim("bounce", {"board": [(0, (0, 0, 0)), (.12, (6, 0, 0)), (.28, (-5, 0, 0)), (.42, (3, 0, 0)), (.56, (-1, 0, 0)), (.7, (0, 0, 0))]})
    if k == 18:
        S = 2.4
        cs = ("red", "blue", "white", "white")
        return box(2 * S + .8, .9, 2 * S + .8, .02).c("navy") + box(2 * S + .7, .04, 2 * S + .7).at(0, .9, 0).c("sky") + sum((cyl(.06, 1.5, 9).at(x * S, .9, z * S).c("steel") + box(.24, 1.2, .24, .04).ry(45).at(x * (S - .06), 1.05, z * (S - .06)).c(cs[i])) for i, (x, z) in enumerate(((1, 1), (-1, -1), (1, -1), (-1, 1)))) + sum((rod((-S, y, S), (S, y, S), .02, 5) + rod((-S, y, -S), (S, y, -S), .02, 5) + rod((S, y, -S), (S, y, S), .02, 5) + rod((-S, y, -S), (-S, y, S), .02, 5)).c(c) for y, c in ((1.3, "red"), (1.7, "white"), (2.1, "blue"))) + sum(box(.9, .2 * (3 - i), .3).at(0, 0, S + .55 + i * .3) for i in range(3)).c("steel") + extrude(star(5, .8, .36), .01).rx(-90).at(0, .945, 0).c("yellow")
    pin = lambda: lathe([(.025, 0), (.03, .02), (.055, .1), (.058, .13), (.045, .19), (.025, .24), (.022, .27), (.032, .33), (.026, .365), (0, .38)], 12).c("white") + (torus(.0235, .003, 12, 4).at(0, .255, 0) + torus(.0235, .003, 12, 4).at(0, .275, 0)).c("red")
    rack = lambda: sum(pin().at((j - i / 2) * .3, 0, -i * .26) for i in range(4) for j in range(i + 1))
    if k == 19:
        return pin()
    if k == 20:
        return rack()
    if k == 21:
        return box(1.05, .08, 9).c("wood_light") + (box(.03, .002, 9).cen(6, .17)).at(0, .08, 0).c("wood") + (box(.24, .04, 9).at(.65, 0, 0)).mx().c("charcoal") + (box(.06, .14, 9.2).at(.8, 0, 0)).mx().c("wood_dark") + (extrude([(-.03, 0), (.03, 0), (0, .16)], .003).rx(-90)).cen(5, .17).at(0, .081, 1.0).c("red") + box(1.05, .004, .04).at(0, .08, 4.0).c("black") + rack().at(0, .08, -3.5) + box(1.66, 1.0, .1).at(0, .6, -3.1).c("purple") + extrude(star(5, .3, .13), .03).at(0, 1.1, -3.04).c("yellow") + box(1.66, 1.6, .1).at(0, 0, -4.6).c("black")
    if k == 22:
        return box(5, .15, 2).c("concrete") + box(5, 2.2, .15).at(0, .1, -.95).c("blue_dark") + (box(.15, 2.2, 1.6).at(2.45, .1, -.2)).mx().c("blue_dark") + box(5.3, .15, 2.2).rx(5).at(0, 2.35, 0).c("blue") + box(4.4, .08, .4).at(0, .55, -.6).c("wood_light") + box(4.4, .4, .06).at(0, .7, -.8).c("wood_light") + (box(.1, .45, .35).at(1.8, .1, -.6)).mx().c("steel") + rod((-2.4, .6, .95), (2.4, .6, .95), .03, 5).c("silver") + rod((-2.4, 1.0, .95), (2.4, 1.0, .95), .03, 5).c("silver") + (cyl(.03, .9, 5).cen(4, 1.6)).at(0, .12, .95).c("silver")
    if k == 23:
        return (cyl(.08, 3.4, 9).at(3, 0, 0) + box(.8, .1, .8).at(3, 0, 0)).mx().c("silver") + box(6.2, .9, .12, .01).at(0, 2.7, 0).c("red") + text("FINISH", .55, .04).at(0, 2.87, .06).c("white") + sum(box(.25, .02, .25).at(-2.875 + i * .25, .0, -.25 + j * .25).c("white" if (i + j) % 2 else "black") for i in range(24) for j in range(3)) + sum(box(.15, .15, .125).at(-3.02 + i * .15, 2.7 + j * .75, 0).c("white" if (i + j) % 2 else "black") for i in range(41) for j in range(2))
    if k == 24:
        return (rod((.45, 0, .1), (.1, 1.9, -.05), .035, 6)).mx().c("wood") + rod((0, 0, -.8), (0, 1.7, -.1), .035, 6).c("wood") + sum(cyl(r, .1 + i * .006, 24).at(0, -.05, 0).rx(90).at(0, 1.15, .1).c(c) for i, (r, c) in enumerate(((.61, "white"), (.49, "black"), (.37, "blue"), (.25, "red"), (.13, "yellow")))) + gear_sport(14).rx(-90).at(.05, 1.2, .5) + gear_sport(14).rx(-86).at(-.12, 1.05, .5)
    if k == 25:
        return box(.1, .16, 5, .02).at(0, 1.1, 0).c("wood_light") + (rod((.4, 0, 0), (.04, 1.12, 0), .04, 6)).mx().at(0, 0, 2.0).mz().c("steel") + (box(1.0, .04, .12).at(0, 0, 2.0)).mz().c("steel")
    if k == 26:
        return box(.9, .2, 1.2, .08).at(0, 1.15, 0).c("blue") + cyl(.09, 1.0, 9).at(0, .15, -.1).c("silver") + box(.8, .15, 1.0, .03).c("charcoal") + wedge(1.0, .22, 1.1).at(0, 0, 1.6).c("wood_light")
    if k == 27:
        return (cyl(.05, 4.5, 8).at(1.1, 0, 0) + box(.1, .08, 1.6).at(1.1, 0, 0)).mx().c("yellow") + cyl(.05, 2.3, 8).at(0, -1.15, 0).rz(90).at(0, 4.5, 0).c("yellow") + (rod((.25, 4.45, 0), (.25, 2.75, 0), .012, 5).c("cream") + torus(.11, .016, 16, 6).rx(90).at(.25, 2.62, 0).c("wood_light")).mx()
    if k == 28:
        return tube([(0, 0, -.8), (0, 0, -.6), (0, 0, .6), (0, 0, .8)], [.16, .2, .2, .16], 12).at(0, 1.1, 0).c("leather") + (tube([(0, 1.27, .22), (0, 1.42, .22), (0, 1.42, .22)], .02, 6) + tube([(-.1, 1.27, .22), (-.1, 1.42, .22), (.1, 1.42, .22), (.1, 1.27, .22)], .022, 6)).mz().c("white") + (rod((.35, 0, .6), (.05, .95, .45), .035, 6)).mx().mz().c("steel")
    if k == 29:
        g = rng(5)
        cs = ("red", "yellow", "blue", "lime", "orange", "hotpink", "cyan")
        return box(3, 4, .3, .02).at(0, 0, -.15).c("lightgray") + extrude([(0, 0), (.9, .0), (.9, 1.0), (0, 1.8)], 1.4).ry(-90).rx(0).at(.6, 1.4, 0).c("gray") + sum((ico(g.uniform(.05, .11), 0).sc(1.2, .9, .8).at(g.uniform(-1.4, -.2) if i % 3 else g.uniform(-1.4, 1.4), .3 + i * .1, .02)).c(cs[int(g.integers(7))]) for i in range(36)) + box(3.2, .25, 1.2, .04).at(0, 0, .6).c("blue")
    if k == 30:
        pr = [(0, 0), (0, .1)] + [(x, y) for x, y in arc2(2.2, 270, 356, 10, .9, 2.3)] + [(3.9, 2.15), (3.9, 0)]
        return (extrude(pr, 5).c("wood_light").cif("gray", lambda x, y, z: x > 3.85 or abs(z) > 2.49) + cyl(.04, 5, 8).at(0, -2.5, 0).rx(90).at(3.1, 2.17, 0).c("silver") + box(.05, 1.0, 5).at(3.88, 2.15, 0).c("steel")).mx()
    if k == 31:
        return rod((0, .5, -1.6), (0, .5, 1.6), .035, 8).c("yellow") + (cyl(.03, .5, 7).at(0, 0, 1.3) + box(.5, .03, .12).at(0, 0, 1.3)).mz().c("charcoal")
    if k == 32:
        return cyl(.8, .04, 20).c("lime") + cyl(.06, .005, 12).at(0, .04, 0).c("black") + cyl(.012, 2.0, 6).c("white") + extrude([(0, 0), (.5, .15), (0, .32)], .015).at(.012, 1.66, 0).c("red") + ball_sport(6).sc(1).at(.35, .03, .2)
    if k == 33:
        return (cyl(.02, 1.8, 7).at(.35, 0, 0)).mx().c("red") + box(.7, .5, .015).at(0, 1.15, 0).c("red") + box(.7, .1, .018).at(0, 1.35, 0).c("white")
    if k == 34:
        return cyl(.22, .55, 14, .24).at(0, .5, 0).c("orange") + cyl(.25, .06, 14).at(0, 1.05, 0).c("white") + pipe(.236, .22, .12, 14).at(0, .72, 0).c("white") + cyl(.02, .05, 7).rx(90).at(0, .58, .23).c("red") + box(.6, .5, .6, .02).c("charcoal") + (cyl(.035, .09, 9, .04).cen(3, .1)).at(0, .5, .26).at(0, 0, .0).c("white")
    return box(2.2, .06, .4, .01).at(0, .45, 0).c("wood_light") + (box(.06, .45, .35).at(.9, 0, 0)).mx().c("steel") + (box(.35, .02, .25).at(-.6, .51, 0).c("white") + ball_sport(1).at(.1, .51, 0)) + box(.35, .25, .22, .04).at(.6, .51, 0).c("red") + tube([(.48, .76, 0), (.5, .85, 0), (.7, .85, 0), (.72, .76, 0)], .012, 5).c("black")


@model("sport court field pitch ground", v={n: dict(k=i) for i, n in enumerate(("soccer", "basketball", "tennis", "football", "baseball", "volleyball_beach", "ice_rink", "running_track", "golf_hole", "swimming_pool"))}, limit=6000)
def field(k):
    striped = lambda w, d, n: sum(box(w, .1, d / n).at(0, 0, -d / 2 + d / n * (i + .5)).c("grass" if i % 2 else "green") for i in range(n))
    if k == 0:
        W, D = 20, 30
        o = [(0, z * (D / 2 - 1), W - 2, .1) for z in (1, -1)] + [(x * (W / 2 - 1), 0, .1, D - 2) for x in (1, -1)] + [(0, 0, W - 2, .1)]
        for z in (1, -1):
            o += [(0, z * (D / 2 - 5), 11, .1), (5.5, z * (D / 2 - 3), .1, 4), (-5.5, z * (D / 2 - 3), .1, 4), (0, z * (D / 2 - 2.6), 5, .1), (2.5, z * (D / 2 - 1.8), .1, 1.6), (-2.5, z * (D / 2 - 1.8), .1, 1.6)]
        return striped(W, D, 10) + lines(*o) + ringline(2.6) + cyl(.15, .006, 9).at(0, .1, 0).c("white") + sum(cyl(.12, .006, 9).at(0, .1, z * (D / 2 - 3.8)) for z in (1, -1)).c("white")
    if k == 1:
        W, D = 9, 16
        return box(W + 1.5, .1, D + 1.5).c("blue_dark") + box(W, .11, D).c("wood_light") + sum(box(2.6, .12, 3.6).at(0, 0, z * (D / 2 - 1.8)) for z in (1, -1)).c("orange") + (lines((0, D / 2, W, .08), (0, -D / 2, W, .08), (W / 2, 0, .08, D), (-W / 2, 0, .08, D), (0, 0, W, .08), *[(x * 1.3, z * (D / 2 - 1.8), .08, 3.6) for x in (1, -1) for z in (1, -1)], *[(0, z * (D / 2 - 3.6), 2.6, .08) for z in (1, -1)]) + ringline(1.2, w=.08) + sum(ringline(1.2, 0, z * (D / 2 - 3.6), (180 if z > 0 else 0), (360 if z > 0 else 180), .08, 14) + ringline(4.0, 0, z * (D / 2 - 1.0), (180 if z > 0 else 0), (360 if z > 0 else 180), .08, 20) for z in (1, -1))).at(0, .01, 0)
    if k == 2:
        W, D = 8.2, 18
        return box(W + 4, .1, D + 5).c("green") + box(W + .1, .115, D + .1).c("blue") + lines((0, D / 2, W, .1), (0, -D / 2, W, .1), *[(x, 0, .08, D) for x in (W / 2, -W / 2, 3.1, -3.1)], (0, 4.8, 6.2, .08), (0, -4.8, 6.2, .08), (0, 0, .08, 9.6)).at(0, .01, 0) + stadium(4).at(0, .1, 0)
    if k == 3:
        W, D = 14, 32
        e = sum(box(W, .115, 3).at(0, 0, z * (D / 2 - 1.5)).c(c) + text(t, 1.6, .01).rx(-90).ry(0 if z > 0 else 180).at(0, .12, z * (D / 2 - 1.5) + z * .8).c("white") for z, c, t in ((1, "red", "HOME"), (-1, "blue", "AWAY")))
        nums = sum((text(n, 1.0, .01).rx(-90).ry(90).at(4.8, .106, z) + text(n, 1.0, .01).rx(-90).ry(-90).at(-4.8, .106, z)) for z, n in ((0, "50"), (5.2, "30"), (-5.2, "30"), (10.4, "10"), (-10.4, "10"))).c("white")
        return striped(W, D, 10) + e + lines((W / 2, 0, .15, D), (-W / 2, 0, .15, D), (0, D / 2, W, .15), (0, -D / 2, W, .15), *[(0, z, W, .1) for z in np.linspace(-13, 13, 11)], *[(x, z, .4, .06) for x in (1.6, -1.6) for z in np.linspace(-12, 12, 21)]) + nums
    if k == 4:
        d = 7.0
        bs = lambda x, z: box(.5, .06, .5).ry(45).at(x, .12, z).c("white")
        sq = [(0, d), (d, 0), (0, -d), (-d, 0)]
        return extrude([(0, d + 1.5)] + [(math.cos(math.radians(a)) * 20, d + 1.5 + math.sin(math.radians(a)) * 20) for a in np.linspace(-45, -135, 13)], .1).rx(90).at(0, .05, 0).c("grass") + extrude([(0, d + 1.0)] + [(math.cos(math.radians(a)) * 12.5, d + 1 + math.sin(math.radians(a)) * 12.5) for a in np.linspace(-45, -135, 11)], .104).rx(90).at(0, .052, 0).c("clay") + extrude([(x * .82, y * .82) for x, y in sq], .108).rx(90).at(0, .054, 0).c("grass") + cyl(1.3, .11, 16).at(0, 0, d - .3).c("clay") + dome(1.0, 14, 2, .16).at(0, .1, 0).c("clay") + bs(0, -d + .5) + bs(d - .5, 0) + bs(-d + .5, 0) + extrude([(-.25, -.2), (.25, -.2), (.25, .1), (0, .3), (-.25, .1)], .05).rx(90).at(0, .13, d - .4).c("white") + box(.6, .05, .15).at(0, .25, 0).c("white") + (box(.08, .006, 18.6).ry(135).at(6.6, .1, .4)).mx().c("white")
    if k == 5:
        return ground(9, 14, 10, lambda x, z: .08 + .03 * math.sin(x * 2.3) * math.cos(z * 1.7), .1).c("sand") + (box(.06, .03, 11).at(3, .11, 0).mx() + box(6, .03, .06).at(0, .11, 5.5).mz()).c("blue") + stadium(5).at(0, .1, 0)
    if k == 6:
        r = [(x, y) for cx, cy, a in ((4.5, 9.5, 0), (-4.5, 9.5, 90), (-4.5, -9.5, 180), (4.5, -9.5, 270)) for x, y in arc2(2.5, a, a + 90, 5, cx, cy)]
        loop = lambda s, y: [(x * s, y, z * (1 + (s - 1) * .6)) for x, z in r]
        bd = lambda y0, y1, s0, s1: (lambda m: m if m.volume() > 0 else Mesh(m.v, m.f[:, ::-1], m.col, m.sm))(loft([loop(s0, y0), loop(s1, y0), loop(s1, y1), loop(s0, y1)], loop=True))
        return extrude(r, .1).rx(90).at(0, .05, 0).c("ice") + bd(0, 1.0, 1.0, 1.02).c("white") + bd(1.0, 1.08, .998, 1.022).c("blue") + bd(.05, .2, .997, 1.021).c("yellow") + (box(13.9, .006, .3).at(0, .1, 0).c("red") + (box(13.9, .006, .3).at(0, .1, 4)).mz().c("blue") + (box(12.4, .006, .08).at(0, .1, 9.6)).mz().c("red")) + ringline(2.0).c("blue") + sum(ringline(1.6, x, z, n=20) for x in (3.8, -3.8) for z in (7, -7)).c("red") + stadium(3).ry(0).at(0, .1, -9.6) + stadium(3).ry(180).at(0, .1, 9.6)
    if k == 7:
        ov = lambda q, n=14: [(x, z) for x, z in arc2(5 + q, 0, 180, n, 0, 7)] + [(x, z) for x, z in arc2(5 + q, 180, 360, n, 0, -7)]
        m = extrude(ov(5), .1).rx(90).at(0, .05, 0).c("clay") + extrude(ov(0), .11).rx(90).at(0, .055, 0).c("grass")
        ln = Mesh()
        for q in (0, 1, 2, 3, 4, 4.94):
            a, b = ov(q), ov(q + .06)
            t = loft([[(x, y, z) for x, z in p] for p, y in ((a, .098), (b, .098), (b, .106 if q else .112), (a, .106 if q else .112))], loop=True)
            ln += t if t.volume() > 0 else Mesh(t.v, t.f[:, ::-1], t.col, t.sm)
        return m + ln.c("white") + box(5, .01, .12).at(7.5, .1, 0).c("white") + sum(text(str(i + 1), .6, .006).rx(-90).at(5.5 + i, .102, .9) for i in range(5)).c("white")
    if k == 8:
        rg = extrude(curve([(-4, -9), (3, -10), (5, -4), (3, 1), (5, 6), (2, 10), (-3, 9), (-4, 3), (-2, -2), (-5, -5)][::-1], 2, True), .1).rx(90).at(0, .05, 0)
        blob = lambda cx, cz, r, s, n=9: curve([(cx + math.sin(a) * r * q, cz + math.cos(a) * r * q * s) for a, q in zip(np.linspace(0, math.tau, n + 1)[:-1], (1, .8, 1.1, .9, 1.05, .85, 1, .9, 1.1))][::-1], 1, True)
        return box(14, .08, 24).c("leaf") + rg.c("grass") + extrude(blob(0, -7, 2.6, 1), .12).rx(90).at(0, .06, 0).c("lime") + extrude(blob(-3.6, -7.5, 1.1, 1.5), .13).rx(90).at(0, .065, 0).c("sand") + extrude(blob(3.7, -5, .9, 1.4), .13).rx(90).at(0, .065, 0).c("sand") + extrude(blob(-4.6, 3, 1.8, 1.7), .12).rx(90).at(0, .06, 0).c("water") + box(1.6, .15, 1.6, .02).at(0, 0, 9).c("lime") + (cyl(.02, 2.2, 6).c("white") + extrude([(0, 0), (.7, .2), (0, .45)], .02).at(.02, 1.75, 0).c("red") + cyl(.1, .01, 10).at(0, .02, 0).c("black")).at(.4, .11, -7.2)
    return (box(11, .5, 1).at(0, 0, 13).mz() + box(1, .5, 25).at(5, 0, 0).mx()).at(0, 0, 0).c("lightgray") + box(9, .05, 25).c("sky") + box(9, .35, 25).at(0, .05, 0).c("water") + sum(box(.2, .056, 22).at(-3.6 + i * 1.8, 0, 0) for i in range(5)).c("navy") + sum(sum(cyl(.06, .5, 6).rx(90).at(-2.7 + i * 1.8, .41, -12.25 + j * .5).c("red" if j % 4 < 2 else "white") for j in range(49)) for i in range(4)) + (sum(box(.6, .5, .6, .02).at(-3.6 + i * 1.8, .5, 13).c("blue") + text(str(i + 1), .3, .02).at(-3.6 + i * 1.8, .6, 13.3).c("white") for i in range(5)))


@model("gym fitness exercise", v={n: dict(k=i) for i, n in enumerate(("dumbbell", "dumbbell_hex", "barbell", "kettlebell", "bench", "bench_press", "squat_rack", "treadmill", "bike", "elliptical", "rower", "punching_bag", "speed_bag", "yoga_mat", "dumbbell_rack", "plate", "pullup_bar", "leg_press", "jump_rope", "gym_ball", "water_bottle", "foam_roller", "battle_rope", "protein_tub"))}, limit=4500)
def gym(k):
    pl = lambda r, w, c: cyl(r, w, 16, b=min(.008, w / 3)).at(0, -w / 2, 0).rz(90).c(c)
    def bar(L, ps, y=0):
        b = rod((-L / 2, 0, 0), (L / 2, 0, 0), .014, 8).c("silver")
        x = L / 2 - .32
        b += (cyl(.03, .02, 10).rz(-90).at(x - .02, 0, 0)).mx().c("silver")
        for r, w, c in ps:
            b += (pl(r, w, c).at(x + w / 2, 0, 0)).mx() + (cyl(r * .3, .002, 12).rz(-90).at(x + w, 0, 0)).mx().c("silver")
            x += w + .004
        return b + (cyl(.026, .03, 9).rz(-90).at(x, 0, 0)).mx().c("silver")
    P = ((.225, .05, "red"), (.225, .04, "blue"), (.16, .03, "yellow"))
    db = lambda c="charcoal": rod((-.07, .06, 0), (.07, .06, 0), .013, 7).c("silver") + (cyl(.06, .07, 6, b=.006).rz(-90).at(.07, .06, 0)).mx().rx(30).at(0, .008, -.03).c(c)
    if k == 0:
        return rod((-.17, .075, 0), (.17, .075, 0), .012, 7).c("silver") + (pl(.075, .035, "charcoal").at(.095, .075, 0) + pl(.075, .035, "red").at(.132, .075, 0)).mx() + (cyl(.022, .02, 8).rz(-90).at(.15, .075, 0)).mx().c("silver")
    if k == 1:
        return db()
    if k == 2:
        return bar(2.1, P).at(0, .225, 0)
    if k == 3:
        return ico(.1, 2).at(0, .095, 0).map(lambda x, y, z: (x, max(0, y), z)).c("purple").smooth(50) + tube([(-.06, .16, 0), (-.075, .23, 0), (-.05, .27, 0), (.05, .27, 0), (.075, .23, 0), (.06, .16, 0)], .016, 7).c("silver") + text("16", .05, .01).at(0, .07, .094).c("white")
    bn = lambda: box(.32, .07, 1.2, .02).at(0, .42, 0).c("red") + box(.06, .06, 1.1).at(0, .36, 0).c("charcoal") + (box(.5, .05, .06).at(0, 0, .5) + box(.06, .4, .06).at(0, 0, .5)).mz().c("charcoal")
    if k == 4:
        return bn()
    if k == 5:
        return bn() + (box(.05, 1.1, .05).at(.5, 0, -.45) + box(.05, .05, .5).at(.5, 0, -.45) + box(.06, .08, .12).at(.5, 1.02, -.42)).mx().c("charcoal") + box(1.0, .05, .05).at(0, .1, -.65).c("charcoal") + bar(2.1, P).at(0, 1.12, -.4)
    if k == 6:
        return ((box(.07, 2.2, .07).at(.6, 0, .4)).mz() + box(.07, .07, .9).at(.6, 0, 0) + box(.07, .07, .9).at(.6, 2.15, 0) + box(.05, .05, .8).at(.6, .75, 0) + box(.06, .1, .14).at(.6, 1.4, .47)).mx().c("charcoal") + (box(1.2, .06, .06).at(0, 2.17, .4)).mz().c("red") + bar(2.2, P).at(0, 1.52, .5) + (cyl(.02, .2, 7).rz(-90).at(.63, .6, -.4)).mx().c("silver")
    if k == 7:
        return box(.75, .18, 1.75, .02).at(0, .04, 0).c("charcoal") + box(.5, .01, 1.5).at(0, .22, .06).c("black") + (box(.1, .02, 1.6).at(.31, .22, .05)).mx().c("silver") + (box(.07, 1.2, .1, .01).rx(-8).at(.34, .2, -.7)).mx().c("gray") + box(.75, .3, .08, .02).rx(-25).at(0, 1.3, -.85).c("charcoal") + box(.35, .2, .085).rx(-25).at(0, 1.36, -.845).c("screen") + (cyl(.02, .5, 7).rx(90).at(.34, 1.1, -.8)).mx().c("black") + box(.03, .02, .02).at(0, 1.33, -.8).c("glow_red") + box(.5, .16, .25, .04).at(0, .2, -.75).c("gray")
    if k == 8:
        return Obj((box(.5, .06, .1, .01).at(0, 0, .5)).mz().c("charcoal") + rod((0, .06, .5), (0, .5, .05), .04, 7).c("red") + rod((0, .06, -.5), (0, .5, -.05), .04, 7).c("red") + rod((0, .4, .1), (0, .95, .28), .03, 7).c("red") + rod((0, .4, -.1), (0, 1.15, -.42), .03, 7).c("red") + box(.2, .06, .25, .02).at(0, .95, .3).c("black") + tube([(-.22, 1.2, -.25), (-.22, 1.2, -.42), (.22, 1.2, -.42), (.22, 1.2, -.25)], .017, 6).c("black") + box(.18, .12, .03).rx(-25).at(0, 1.2, -.46).c("screen")).node("wheel", pl(.24, .05, "charcoal").at(0, .34, -.36) + pipe(.2, .17, .055, 16).at(0, -.0275, 0).rz(90).at(0, .34, -.36).c("silver"), (0, .34, -.36)).node("pedals", rod((.09, .32, .02), (.09, .16, .02), .012, 5).c("silver") + box(.1, .03, .08).at(.15, .145, .02).c("black") + rod((-.09, .32, .02), (-.09, .48, .02), .012, 5).c("silver") + box(.1, .03, .08).at(-.15, .465, .02).c("black") + rod((-.09, .32, .02), (.09, .32, .02), .015, 6).c("silver"), (0, .32, .02)).anim("pedal", {"wheel": [(i * .12, (90 * i, 0, 0)) for i in range(9)], "pedals": [(i * .24, (90 * i, 0, 0)) for i in range(5)]})
    if k == 9:
        return (box(.5, .06, .1, .01).at(0, 0, .75)).mz().c("charcoal") + box(.1, .08, 1.5).at(0, .05, 0).c("charcoal") + pl(.32, .1, "red").at(0, .42, -.5) + rod((0, .1, -.35), (0, 1.5, -.35), .04, 7).c("gray") + (rod((.2, .3, -.35), (.24, 1.0, -.3), .02, 6) + rod((.24, 1.0, -.3), (.22, 1.65, -.1), .02, 6)).mx().c("silver") + (rod((.2, .3, -.35), (.2, .3, .6), .025, 6).c("silver") + box(.14, .04, .36, .01).at(.2, .33, .3).c("black")).mx() + box(.3, .22, .06, .01).rx(-20).at(0, 1.45, -.38).c("screen")
    if k == 10:
        return box(.08, .08, 2.0, .01).at(0, .25, .2).c("silver") + (box(.5, .05, .08).at(0, 0, 1.15) + box(.06, .25, .06).at(0, 0, 1.15)).c("charcoal") + box(.5, .05, .08).at(0, 0, -.75).c("charcoal") + pl(.28, .16, "charcoal").at(0, .32, -.8) + box(.24, .06, .22, .02).at(0, .4, .7).c("black") + box(.1, .06, .16).at(0, .34, .7).c("charcoal") + (box(.12, .3, .03).rx(-40).at(.13, .25, -.4)).mx().c("black") + rod((-.25, .45, -.4), (.25, .45, -.4), .016, 6).c("wood_light") + rod((0, .45, -.4), (0, .38, -.6), .005, 4).c("black") + box(.2, .15, .02).rx(-20).at(0, .75, -.72).c("screen") + rod((0, .5, -.8), (0, .8, -.74), .015, 5).c("gray")
    if k == 11:
        return Obj(box(.4, .08, .4, .01).at(0, 2.7, 0).c("charcoal")).node("bag", (rod((.15, 2.1, 0), (0, 2.55, 0), .01, 4)).rad(4).c("silver") + rod((0, 2.55, 0), (0, 2.7, 0), .01, 4).c("silver") + cyl(.19, 1.25, 14, b=.04).at(0, .85, 0).c("red") + pipe(.195, .17, .08, 14).at(0, 2.0, 0).c("black") + pipe(.195, .17, .08, 14).at(0, .92, 0).c("black") + box(.2, .2, .02).at(0, 1.4, .185).c("white"), (0, 2.7, 0)).anim("hit", {"bag": [(0, (0, 0, 0)), (.15, (-18, 0, 0)), (.55, (12, 0, 0)), (.95, (-7, 0, 0)), (1.3, (3, 0, 0)), (1.6, (0, 0, 0))]})
    if k == 12:
        return Obj(cyl(.35, .05, 18).at(0, 2.0, 0).c("wood") + box(.1, .1, .6).at(0, 2.05, -.2).c("charcoal")).node("bag", lathe([(0, 0), (.08, .04), (.11, .12), (.07, .24), (.02, .3), (0, .3)], 12).at(0, 1.68, 0).c("red"), (0, 2.0, 0)).anim("hit", {"bag": [(0, (0, 0, 0)), (.05, (-75, 0, 0)), (.15, (60, 0, 0)), (.25, (-60, 0, 0)), (.35, (40, 0, 0)), (.45, (0, 0, 0))]})
    if k == 13:
        return box(.62, .012, 1.35).at(0, 0, .1).c("violet") + tube([(0, .012 + .055 + math.cos(a) * (.02 + a * .0025), -.6 + math.sin(a) * (.02 + a * .0025)) for a in np.linspace(0, 14, 30)], .006, 4).sc(1, 1, 1).c("violet") + cyl(.055, .62, 14).at(0, -.31, 0).rz(90).at(0, .06, -.6).c("violet")
    if k == 14:
        return (box(.06, 1.0, .5).at(.95, 0, 0)).mx().c("charcoal") + (box(1.9, .04, .2).rx(15)).rep(3, 0, .33, -.04).at(0, .2, .1).c("gray") + sum(db(c).ry(90).at(-.72 + i * .29, .235 + r * .33, .1 - r * .04) for r, c in enumerate(("charcoal", "blue", "red")) for i in range(6))
    if k == 15:
        return (pipe(.225, .025, .045, 24).c("red") + pipe(.226, .19, .055, 24).at(0, -.005, 0).c("red") + (cyl(.02, .05, 8).at(0, -.0025, .12)).rad(3).c("red_dark") + pipe(.05, .025, .056, 14).at(0, -.0055, 0).c("silver") + text("20", .05, .004).rx(-90).at(0, .045, -.09).c("white")).rx(75).at(0, .22, 0)
    if k == 16:
        return ((rod((.6, 0, -.5), (.6, 2.2, 0), .035, 7) + rod((.6, 0, .5), (.6, 2.2, 0), .035, 7) + rod((.6, .02, -.5), (.6, .02, .5), .03, 6))).mx().c("charcoal") + rod((-.85, 2.2, 0), (.85, 2.2, 0), .022, 8).c("silver") + (rod((.6, 2.2, 0), (.85, 2.1, .18), .02, 6)).mx().c("black")
    if k == 17:
        return (beam((.35, .1, -1.0), (.35, 1.3, .6), .08, .08)).mx().c("charcoal") + (box(.08, 1.35, .08).at(.35, 0, .6) + box(.08, .08, 1.9).at(.35, 0, -.15)).mx().c("charcoal") + box(.8, .06, .6).rx(-53).at(0, .9, -.05).c("gray") + (pl(.225, .05, "blue").at(.55, 1.1, .1) + pl(.225, .05, "red").at(.61, 1.1, .1)).mx() + rod((-.7, 1.1, .1), (.7, 1.1, .1), .02, 7).c("silver") + box(.5, .1, .5, .03).at(0, .3, -1.1).c("red") + box(.5, .8, .1, .04).rx(-45).at(0, .32, -1.25).c("red")
    if k == 18:
        return (tube(curve([(.35, .02, .3), (.5, .015, 0), (.3, .015, -.35), (-.2, .015, -.4), (-.5, .015, -.1), (-.3, .015, .15), (.1, .015, .05), (-.1, .015, .32), (-.35, .02, .35)]), .006, 5)).c("cyan") + (cyl(.015, .14, 8).rx(90)).at(.35, .02, .3).c("black") + (cyl(.015, .14, 8).rx(90)).at(-.35, .02, .34).c("black")
    if k == 19:
        return ball_sport(16).c("hotpink")
    if k == 20:
        return cyl(.036, .17, 12).c("glass_blue") + cyl(.032, .13, 12).at(0, .004, 0).c("water") + cyl(.037, .035, 12).at(0, .17, 0).c("black") + tube([(-.02, .205, 0), (-.018, .225, 0), (.018, .225, 0), (.02, .205, 0)], .005, 5).c("black") + pipe(.0365, .034, .04, 12).at(0, .06, 0).c("lime")
    if k == 21:
        return pipe(.07, .035, .45, 14).at(0, -.225, 0).rz(90).at(0, .07, 0).c("orange") + (torus(.07, .006, 14, 4).rz(90).cen(9, .05)).at(0, .07, 0).c("black")
    if k == 22:
        w = lambda s: tube([(s * .25 + .05 * math.sin(z * 5), .03 + .22 * max(0, math.sin(z * 3.2 + s)) * (z > .3), z) for z in np.linspace(0, 3, 22)], .025, 6)
        return (w(1) + w(-1)).c("black") + torus(.12, .03, 12, 6).rx(90).at(0, .1, -.05).c("silver") + (box(.7, .1, .3).at(0, 0, -.2)).c("charcoal") + sum(cyl(.027, .2, 8).rx(90).at(s * .25 + .05 * math.sin(15), .03 + .22 * max(0, math.sin(9.6 + s)), 2.9) for s in (1, -1)).c("red")
    return cyl(.11, .24, 14).c("black") + cyl(.115, .05, 14).at(0, .24, 0).c("red") + pipe(.112, .1, .15, 14).at(0, .04, 0).c("red") + wrap(text("WHEY", .055, .003), .112).at(0, .09, 0).c("white")


@model("sport wear clothing equipment", v={n: dict(k=i) for i, n in enumerate(("football_helmet", "baseball_glove", "baseball_cap", "boxing_gloves", "jersey_red", "jersey_blue", "cleats", "ice_skates", "roller_skates", "skateboard", "snowboard", "skis", "surfboard", "longboard", "goalie_mask", "hockey_helmet", "swim_goggles", "snorkel", "flippers", "whistle", "stopwatch", "medal_gold", "medal_silver", "medal_bronze", "trophy_cup", "trophy_star", "sport_bag", "life_ring", "karate_belt", "scooter_helmet"))}, limit=3000)
def sportwear(k):
    hel = lambda c, r=.13: ico(r, 2).sc(.92, 1, 1.12).at(0, .12, 0).map(lambda x, y, z: (x, max(y, .03 if z < .05 else .1), z))
    if k == 0:
        return hel("red").c("red") + box(.03, .02, .25, .004).at(0, .24, -.02).c("white") + (cyl(.02, .01, 9).rz(-90).at(.118, .1, .02)).mx().c("silver") + (tube([(.115, .09, .05), (.09, .07, .17), (0, .065, .2)], .007, 5) + tube([(.115, .06, .04), (.085, .03, .16), (0, .025, .19)], .007, 5) + rod((.06, .068, .185), (.055, .028, .175), .006, 4)).mx().c("gray")
    if k == 1:
        f = lambda x, a, h: box(.035, h, .04, .014).rz(a).at(x, .11, 0)
        return (f(-.055, 14, .13) + f(-.02, 5, .15) + f(.018, -4, .145) + f(.055, -14, .12) + box(.04, .13, .045, .015).rz(-48).at(.075, .05, .01) + box(.14, .13, .05, .02)).c("leather") + extrude([(.05, .1), (.1, .12), (.12, .17), (.07, .2)], .012).c("leather_dark") + ico(.045, 1).sc(1, 1, .5).at(0, .08, .025).c("leather_dark") + ball_sport(3).at(0, .05, .045)
    if k == 2:
        return dome(.1, 14, 5, .1).sc(.95, 1, 1.08).at(0, .01, 0).c("blue") + extrude([(-.08, 0)] + arc2(.08, 0, 180, 9, 0, .0, .1)[::-1][1:-1] + [(.08, 0)], .008).rx(90).at(0, .015, .08).c("red") + ico(.01, 0).at(0, .112, 0).c("red") + text("B", .045, .006).rx(-18).at(0, .04, .098).c("white")
    if k == 3:
        g = ico(.075, 2).sc(.9, 1.05, 1.15).at(0, .16, .01) + ico(.035, 1).sc(.8, 1.3, 1).at(.058, .15, .035) + cyl(.05, .1, 12, .055).at(0, .02, 0)
        return (g.c("red") + pipe(.056, .05, .035, 12).at(0, .02, 0).c("white")).at(-.09, 0, 0) + ((g.c("red") + pipe(.056, .05, .035, 12).at(0, .02, 0).c("white")).flip("x")).at(.09, 0, 0)
    if k in (4, 5):
        c = "red" if k == 4 else "blue"
        return extrude([(-.22, 0), (.22, 0), (.23, .42), (.36, .36), (.42, .48), (.2, .64), (.08, .66), (0, .6), (-.08, .66), (-.2, .64), (-.42, .48), (-.36, .36), (-.23, .42)], .06, .015).c(c) + (text("10" if k == 4 else "7", .24, .01)).at(0, .2, .03).c("white") + (text("10" if k == 4 else "7", .24, .01)).ry(180).at(0, .2, -.03).c("white") + (beam((.36, .365, 0), (.415, .47, 0), .02, .064)).mx().c("white")
    sh = lambda c, s="white": sect([(-.13, .025, .12, .075, .06), (-.05, .025, .12, .075, .055), (0, .025, .085, .085, .06), (.08, .025, .06, .09, .06), (.14, .025, .045, .07, .04)], .3).c(c) + sect([(-.135, .01, .03, .08), (0, .01, .03, .085), (.08, .01, .03, .095), (.145, .01, .03, .07)], .2).c(s)
    pair = lambda m: m.at(.065, 0, 0) + m.flip("x").at(-.065, 0, 0)
    if k == 6:
        return pair(sh("orange", "black") + (cone(.007, .014, 5).rx(180).at(0, .012, 0)).cen(2, .045).cen(4, 0, 0, .07).c("black") + (box(.045, .004, .006).cen(4, 0, 0, .022)).rx(18).at(0, .088, .03).c("white") + extrude([(0, 0), (.05, .02), (.06, .012), (.01, -.006)], .003).ry(-90).at(.046, .045, -.02).c("white"))
    if k in (7, 8):
        bt = sh("white" if k == 7 else "hotpink", "black") + cyl(.045, .1, 10, .05).sc(.8, 1, 1).at(0, .1, -.08).c("white" if k == 7 else "hotpink") + (box(.045, .005, .006).cen(5, 0, 0, .022)).rx(35).at(0, .115, .0).c("red" if k == 7 else "white")
        if k == 7:
            return pair(bt.at(0, .045, 0) + box(.006, .025, .33).at(0, 0, .01).c("silver") + (box(.015, .04, .04).at(0, .02, .08)).c("silver") + box(.015, .04, .04).at(0, .02, -.09).c("silver"))
        w = cyl(.028, .025, 10).rz(-90)
        return pair(bt.at(0, .055, 0) + ((w.at(.022, .028, .09) + w.at(.022, .028, -.09))).mx().c("yellow") + box(.05, .015, .26).at(0, .052, 0).c("silver") + cyl(.018, .025, 8).rx(60).at(0, .03, .15).c("red"))
    dk = lambda L, w, c, lift: loft([[(-q, y, z), (q, y, z), (q, y + .012, z), (-q, y + .012, z)] for z, y, q in ((-L / 2, lift, w * .28), (-L / 2 + .05, lift * .55, w * .44), (-L / 2 + .15, 0, w * .5), (L / 2 - .15, 0, w * .5), (L / 2 - .05, lift * .55, w * .44), (L / 2, lift, w * .28))])
    if k in (9, 13):
        L, w, c, li = (.8, .2, "red", .06) if k == 9 else (1.1, .23, "teal", .0)
        tr = (cyl(.027, .035, 12).rz(-90).at(.07, .027, 0)).mx().c("white" if k == 9 else "orange") + rod((-.09, .027, 0), (.09, .027, 0), .008, 6).c("silver") + box(.05, .05, .06).at(0, .03, 0).c("silver")
        d = dk(L, w, c, li)
        return d.at(0, .085, 0).c("wood_light").ctop("black" if k == 9 else c, .3) + (tr.at(0, 0, L / 2 - .2)).mz() + (sum(box(.02, .001, .2).at(x, .0975, 0) for x in (-.03, .03)).c("white") if k == 13 else extrude(star(5, .06, .026), .002).rx(-90).at(0, .098, 0).c("yellow"))
    if k == 10:
        return (dk(1.5, .28, "blue", .1).c("blue").ctop("cyan", .3) + (box(.24, .03, .1, .01).ry(12).at(0, .012, .25) + box(.24, .03, .1, .01).ry(-12).at(0, .012, -.25)).c("black") + ((box(.16, .02, .05, .008)).at(0, .05, .25) + box(.16, .02, .05, .008).at(0, .05, -.25)).c("charcoal") + (box(.02, .1, .03).at(.1, .01, .25)).mx().mz().c("charcoal"))
    if k == 11:
        s = loft([[(-w, y, z), (w, y, z), (w, y + .012, z), (-w, y + .012, z)] for z, y, w in ((-.85, 0, .04), (-.3, .0, .038), (.6, 0, .042), (.78, .03, .042), (.88, .09, .02))]).c("red") + box(.055, .03, .12, .008).at(0, .012, -.02).c("black") + box(.055, .05, .06, .01).at(0, .012, -.18).c("black") + box(.04, .002, .35).at(0, .012, .35).c("white")
        return s.at(.07, 0, 0) + s.at(-.07, 0, 0)
    if k == 12:
        z = np.linspace(-1, 1, 13)
        return loft([[(-q, y, a), (0, y - .02, a), (q, y, a), (q * .8, y + .035, a), (-q * .8, y + .035, a)][::-1] for a, q, y in ((t, max(.012, .27 * (1 - abs(t) ** 2.6) ** .6), .05 + .14 * max(0, t) ** 3) for t in z)]).c("white").cif("cyan", lambda x, y, zz: -.05 < x - zz * .15 < .09) + (extrude([(0, 0), (.12, 0), (.02, -.16)], .012).ry(90).at(0, .04, -.72)).c("orange") + (extrude([(0, 0), (.09, 0), (.02, -.1)], .01).ry(90).at(.13, .045, -.55)).mx().c("orange")
    if k == 14:
        return extrude([(math.sin(a) * .12, .15 + math.cos(a) * .15) for a in np.linspace(0, math.tau, 13)[:-1]], .06, .02).c("white") + (ico(.022, 1).sc(1.3, .9, .5).at(.045, .19, .03)).mx().c("black") + (cyl(.006, .062, 6).rx(90).cen(3, .03).rep(3, 0, -.03, 0)).at(0, .1, -.029).c("black") + (extrude([(.05, .2), (.1, .23), (.09, .27)], .064)).mx().c("red") + extrude([(-.02, .25), (.02, .25), (0, .21)], .064).c("blue")
    if k in (15, 29):
        c = "black" if k == 15 else "lime"
        return hel(c).c(c) + ((box(.12, .055, .01, .004).rx(-8).at(0, .075, .145)).c("glass_blue") if k == 15 else sum(box(.018, .02, .15, .006).at(x, .225 - abs(x) * .5, -.01) for x in (-.05, 0, .05)).c("black")) + (tube([(.11, .05, .02), (.07, -.02, .05), (0, -.04, .06)], .005, 4)).mx().c("darkgray")
    if k == 16:
        return ((torus(.028, .008, 12, 5).rx(90).sc(1.15, .85, 1).at(.036, .03, 0)).c("blue") + cyl(.027, .006, 12).at(0, -.003, 0).rx(90).sc(1.15, .85, 1).at(.036, .03, 0).c("glass_blue") + tube([(.066, .03, 0), (.09, .03, -.05), (.07, .03, -.12), (0, .03, -.14)], .006, 4).c("black")).mx() + rod((-.008, .03, 0), (.008, .03, 0), .005, 4).c("blue")
    if k == 17:
        return box(.16, .09, .05, .02).at(0, .04, 0).c("yellow") + (box(.06, .055, .01, .004).at(.038, .06, .022)).mx().c("glass_blue") + box(.03, .04, .04, .01).at(0, .03, .03).c("yellow") + tube(curve([(.0, .0, .05), (.06, -.01, .05), (.105, .02, .02), (.11, .12, 0), (.105, .3, -.02)]), .012, 7).c("orange") + cyl(.0125, .03, 7).at(.105, .28, -.018).c("red") + box(.03, .015, .02, .004).at(-.005, -.005, .05).c("black")
    if k == 18:
        f = loft([[(-w, .02, z), (w, .02, z), (w, .02 + h, z), (-w, .02 + h, z)] for z, w, h in ((-.15, .035, .05), (-.02, .05, .065), (.05, .055, .02), (.4, .1, .008))]).c("blue") + (box(.012, .012, .34).ry(8).at(.045, .025, .22)).mx().c("black") + box(.075, .04, .02).at(0, .04, -.16).c("black")
        return f.ry(-6).at(.12, 0, 0) + f.ry(6).at(-.12, 0, 0)
    if k == 19:
        return cyl(.018, .022, 14).at(0, -.011, 0).rz(90).at(0, .018, 0).c("silver") + box(.018, .012, .035, .002).at(0, .022, .022).c("silver") + box(.012, .008, .008).at(0, .03, .008).c("black") + torus(.007, .0018, 8, 4).rz(90).at(0, .043, 0).c("silver") + tube(curve([(0, .048, 0), (.05, .02, -.04), (.09, .004, .02), (.04, .004, .09), (-.05, .004, .07), (-.06, .02, -.02), (0, .048, 0)]), .0025, 4).c("red")
    if k == 20:
        return (cyl(.035, .014, 18, b=.003).c("silver") + cyl(.03, .0145, 18).c("white") + (box(.0025, .0005, .005).at(0, .0146, .026)).rad(12).c("black") + rod((0, .0155, 0), (.004, .0155, -.024), .0012, 4).c("red")).rx(90).at(0, .037, 0) + cyl(.006, .012, 8).at(0, .072, -.007).c("silver") + (cyl(.004, .009, 7).at(0, .037, 0)).rz(38).at(0, .037, -.007).c("silver") + (cyl(.004, .009, 7).at(0, .037, 0)).rz(-38).at(0, .037, -.007).c("silver") + torus(.01, .0018, 10, 4).rx(90).at(0, .092, -.007).c("silver")
    if k in (21, 22, 23):
        c = ("gold", "silver", "bronze")[k - 21]
        return cyl(.04, .006, 20, b=.0015).rx(90).at(0, .04, 0).c(c) + text(str(k - 20), .035, .002).at(0, .023, .0065).c("white" if c != "silver" else "blue") + torus(.036, .0015, 20, 4).rx(90).at(0, .04, .0062).c(c) + (extrude([(-.0125, 0), (.0125, 0), (.0125, .24), (-.0125, .24)], .002).rz(-13).at(0, .078, .003)).c("red") + (extrude([(-.0125, 0), (.0125, 0), (.0125, .24), (-.0125, .24)], .002).rz(13).at(0, .078, .001)).c("blue") + torus(.007, .0018, 9, 4).rx(90).at(0, .083, .003).c(c)
    if k == 24:
        return box(.14, .07, .14, .008).c("wood_dark") + box(.08, .03, .01).at(0, .02, .07).c("gold") + lathe([(.05, .07), (.05, .08), (.015, .1), (.013, .17), (.05, .2), (.08, .28), (.09, .38), (.082, .38), (.07, .28), (0, .22)], 16).c("gold") + (tube([(.085, .36, 0), (.14, .36, 0), (.145, .29, 0), (.07, .24, 0)], .008, 6)).mx().c("gold") + extrude(star(5, .035, .015), .006).at(0, .3, .083).c("white")
    if k == 25:
        return cyl(.07, .03, 14).c("black") + cyl(.05, .03, 14).at(0, .03, 0).c("black") + cyl(.012, .16, 8).at(0, .06, 0).c("gold") + extrude(star(5, .1, .045), .03, .008).at(0, .3, 0).c("gold")
    if k == 26:
        return tube([(-.28, 0, 0), (-.25, 0, 0), (.25, 0, 0), (.28, 0, 0)], [.1, .14, .14, .1], 12).at(0, .14, 0).c("blue") + (tube([(.12, .1, .13), (.12, .28, .08), (.05, .38, .05), (-.05, .38, .05), (-.12, .28, .08), (-.12, .1, .13)], .012, 5)).mz().c("white") + box(.3, .1, .01).at(0, .07, .138).c("navy") + box(.5, .01, .015).at(0, .275, 0).c("silver") + text("TEAM", .06, .006).at(0, .09, .144).c("white")
    if k == 27:
        return torus(.3, .075, 24, 8).rx(90).at(0, .375, 0).c("white").cif("red", lambda x, y, z: int((math.atan2(y - .375, x) + math.pi) / math.tau * 8 - 1e-6) % 2 == 0) + torus(.385, .008, 24, 4).rx(90).at(0, .375, 0).c("cream")
    return (tube([(-.1, .02, 0), (0, .03, 0), (.1, .02, 0)], .02, 6).sc(1, 1, .6) + ico(.03, 1).at(0, .03, .01) + rod((.0, .02, .01), (.12, .01, .2), .017, 5) + rod((0, .02, .01), (-.09, .01, .22), .017, 5) + tube([(-.1, .02, 0), (-.2, .02, -.08), (-.12, .02, -.2), (.12, .02, -.2), (.2, .02, -.08), (.1, .02, 0)], .02, 6)).sc(1, 1, 1).c("black")
