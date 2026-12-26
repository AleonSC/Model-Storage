"""Board, card and casino games plus toys: chess, checkers, dice, playing cards, chips, dominoes, tiles, meeples, slot machine, roulette, building blocks, toy train."""
from font import text
from kit import *

SIDES = dict(white=("cream", "wheat"), black=("charcoal", "darkgray"))


@model("chess board game piece", v={f"{p}_{s}": dict(p=p, s=s) for p in ("pawn", "rook", "knight", "bishop", "queen", "king") for s in SIDES}, limit=1500)
def chess(p, s):
    c, d = SIDES[s]
    base = [(.019, 0), (.019, .006), (.016, .009), (.016, .013), (.011, .017)]
    col = lambda h, top: lathe(base + [(.0075, h * .55), (.0085, h * .8), (.013, h * .84), (.013, h * .87)] + top, 12).c(c)
    ring = torus(.0165, .0018, 12, 4).at(0, .011, 0).c(d)
    if p == "pawn":
        return col(.045, [(.008, .041)]) + ico(.0105, 1).at(0, .047, 0).c(c) + ring
    if p == "rook":
        return lathe(base + [(.01, .035), (.0145, .041), (.0145, .054), (.0105, .054), (.0105, .049), (0, .049)], 12).c(c) + (box(.006, .005, .0045).at(0, .053, .0122)).rad(6).c(c) + ring
    if p == "knight":
        o = [(-.013, 0), (.012, 0), (.01, .012), (.006, .02), (.019, .0205), (.021, .027), (.009, .042), (.004, .049), (.001, .042), (-.009, .036), (-.015, .02)]
        return lathe(base + [(.013, .018), (0, .018)], 12).c(c) + extrude(o, .013, .003).ry(-90).at(0, .015, 0).c(c) + (ico(.0017, 0).at(.0066, .049, .008)).mx().c(d) + ring + box(.004, .026, .006).rx(-18).at(0, .025, -.0125).c(d)
    if p == "bishop":
        return col(.062, [(.007, .056), (.0115, .064), (.009, .074), (.002, .082), (0, .082)]) + ico(.0032, 0).at(0, .084, 0).c(d) + box(.003, .014, .016).rx(35).at(0, .066, .0065).c(d) + ring
    if p == "queen":
        return col(.075, [(.008, .068), (.015, .083), (.011, .083), (0, .079)]) + (cone(.0035, .008, 4).at(0, .081, .0125)).rad(8).c(c) + ico(.005, 1).at(0, .087, 0).c(d) + ring
    return col(.08, [(.009, .073), (.0145, .088), (.006, .092), (0, .092)]) + (box(.0045, .017, .0045).at(0, .09, 0) + box(.0125, .0045, .0045).at(0, .097, 0)).c(d) + ring


def squares(n, s, y, a, b, h=.002):
    return sum(box(s, h, s).at((i - n / 2 + .5) * s, y, (j - n / 2 + .5) * s).c(a if (i + j) % 2 else b) for i in range(n) for j in range(n))


@model("board game table", v={n: dict(k=i) for i, n in enumerate(("chess", "chess_set", "checkers", "backgammon", "go", "tictactoe", "connect", "path", "dartboard", "snakes", "hex", "score", "bingo", "memory"))}, limit=14500)
def board(k):
    fr = lambda w, d, c="wood_dark", h=.02: box(w, h, d, .004).c(c)
    if k in (0, 1, 2):
        b = fr(.46, .46) + squares(8, .05, .02, "wheat", "wood")
        if k == 1:
            order = ("rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook")
            for s, z, q in (("white", 1, 180), ("black", -1, 0)):
                b += sum(chess(p, s).ry(q).at((i - 3.5) * .05, .022, z * .175) + chess("pawn", s).at((i - 3.5) * .05, .022, z * .125) for i, p in enumerate(order))
        if k == 2:
            b += sum(checker("red" if j < 3 else "black").at((i - 3.5) * .05, .022, (j - 3.5) * .05) for i in range(8) for j in (0, 1, 2, 5, 6, 7) if (i + j) % 2 == 0)
        return b
    if k == 3:
        b = (box(.5, .035, .02).at(0, 0, .19).mz() + box(.02, .035, .4).at(.24, 0, 0).mx() + box(.03, .035, .4) + box(.5, .01, .4)).c("wood_dark") + (box(.215, .003, .36).at(.122, .01, 0)).mx().c("green")
        b += sum((extrude([(-.0165, 0), (.0165, 0), (0, .15)], .002).rx(-90).at(0, .014, .178)).at((.03 + (i % 6 + .5) * .0345) * (1 if i < 6 else -1), 0, 0).c("cream" if i % 2 else "red_dark") for i in range(12))
        b += sum((extrude([(-.0165, 0), (.0165, 0), (0, .15)], .002).rx(90).at(0, .014, -.178)).at((.03 + (i % 6 + .5) * .0345) * (1 if i < 6 else -1), 0, 0).c("red_dark" if i % 2 else "cream") for i in range(12))
        return b + sum(cyl(.015, .008, 12, b=.002).at((.047 + i * .0345) * s, .015, z * (.163 - j * .031)).c(c) for i, s, z, n, c in ((5, 1, 1, 2, "white"), (0, 1, -1, 5, "white"), (0, -1, 1, 5, "black"), (5, 1, -1, 2, "black"), (4, -1, -1, 3, "white"), (4, -1, 1, 3, "black")) for j in range(n))
    if k == 4:
        b = box(.45, .06, .48, .006).c("wheat") + (cyl(.02, .03, 8, .025).at(.18, -.03, .19)).mx().mz().c("wood_dark")
        b += (box(.0018, .001, .396).cen(13, .033) + box(.396, .001, .0018).cen(13, 0, 0, .033)).at(0, .06, 0).c("black")
        g = rng(6)
        pts = [(i, j) for i in range(13) for j in range(13)]
        g.shuffle(pts)
        return b + sum(dome(.0145, 9, 2, .005).at((i - 6) * .033, .061, (j - 6) * .033).c("black" if n % 2 else "white") for n, (i, j) in enumerate(pts[:44]))
    if k == 5:
        X = (beam((-.03, .012, -.03), (.03, .012, .03), .014, .008) + beam((.03, .012, -.03), (-.03, .012, .03), .014, .008)).c("red")
        O = torus(.028, .007, 14, 5).at(0, .016, 0).c("blue")
        return box(.3, .01, .3, .003).c("wood_light") + (box(.006, .004, .28).at(.048, .01, 0).mx() + box(.28, .004, .006).at(0, .01, .048).mz()).c("wood_dark") + sum(m.at(x * .096, 0, z * .096) for m, x, z in ((X, 0, 0), (O, -1, 0), (X, 1, -1), (O, 1, 0), (X, -1, 1), (O, 1, 1)))
    if k == 6:
        g = rng(2)
        w, s = 7, .045
        b = Mesh()
        for i in range(w):
            for j in range(6):
                b += pipe(.026, .0175, .02, 10).at(0, -.01, 0).rx(90).at((i - 3) * s, .06 + j * s, 0).c("blue")
        b += (box(.012, .36, .06, .004).at(.168, 0, 0)).mx().c("blue_dark") + (box(.33, .012, .022).at(0, .022, 0) + box(.33, .008, .022).at(0, .315, 0)).c("blue")
        return b + sum(cyl(.019, .008, 12).at(0, -.004, 0).rx(90).at((i - 3) * s, .06 + j * s, 0).c("red" if (i * 3 + j * 5) % 3 else "yellow") for i, h in enumerate((1, 3, 4, 2, 5, 1, 0)) for j in range(h))
    if k == 7:
        cs = ("red", "yellow", "blue", "green", "orange", "violet")
        P = [(-5, y) for y in range(-5, 6)] + [(x, 5) for x in range(-4, 6)] + [(5, y) for y in range(4, -6, -1)] + [(x, -5) for x in range(4, -5, -1)]
        return box(.5, .012, .5, .004).c("cream") + sum(box(.039, .003, .039).at(x * .042, .012, y * .042).c(cs[i % 6] if i % 5 else "white") for i, (x, y) in enumerate(P)) + box(.36, .002, .36).at(0, .012, 0).c("mint") + sum(cyl(.03, .003, 12).at(x, .014, z).c(c) for x, z, c in ((-.1, -.1, "red"), (.1, .1, "blue"))) + (text("GO", .05, .003).rx(-90)).at(0, .015, .025).c("navy") + sum(pawn(c).at(x, .015, z) for c, x, z in (("red", -.21, -.21), ("blue", -.21, -.126), ("green", -.08, .21), ("yellow", .21, .04))) + box(.09, .02, .06, .002).at(-.1, .014, .1).c("orange")
    if k == 8:
        b = cyl(.225, .03, 40).rx(90).at(0, .225, -.03).c("black")
        for i in range(20):
            for r0, r1, z in ((.016, .1, .002), (.1, .108, .004), (.108, .162, .002), (.162, .17, .004)):
                cs = (("black", "cream"), ("red", "green"))[z > .003]
                a = i * 18
                b += extrude([(math.sin(math.radians(a + q)) * r, math.cos(math.radians(a + q)) * r) for r, q in ((r0, 9), (r1, 9), (r1, 0), (r1, -9), (r0, -9))][::-1], z).at(0, .225, z / 2).c(cs[i % 2])
        nums = (20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5)
        b += sum(text(str(n), .022, .003).at(math.sin(math.radians(i * 18)) * .195, .225 + math.cos(math.radians(i * 18)) * .195 - .011, .001) for i, n in enumerate(nums)).c("white")
        return b + cyl(.016, .006, 12).rx(90).at(0, .225, 0).c("green") + cyl(.007, .008, 10).rx(90).at(0, .225, 0).c("red")
    if k == 9:
        cs = ("yellow", "sky", "pink", "mint", "wheat")
        b = fr(.5, .5, "blue_dark", .012) + sum(box(.046, .002, .046).at((i - 4.5) * .047, .012, (4.5 - j) * .047).c(cs[(i * 3 + j * 2) % 5]) for i in range(10) for j in range(10))
        lad = lambda a, b2: beam((a[0] - .008, .017, a[1]), (b2[0] - .008, .017, b2[1]), .004, .004) + beam((a[0] + .008, .017, a[1]), (b2[0] + .008, .017, b2[1]), .004, .004) + sum(box(.018, .003, .004).at(a[0] + (b2[0] - a[0]) * t, .016, a[1] + (b2[1] - a[1]) * t) for t in np.linspace(.1, .9, 6))
        sn = lambda a, b2, w=.02: tube([(a[0] + (b2[0] - a[0]) * t + w * math.sin(t * 12), .02, a[1] + (b2[1] - a[1]) * t) for t in np.linspace(0, 1, 14)], [.009, .008] + [.006] * 10 + [.004, .001], 5)
        return b + (lad((-.15, .15), (-.1, -.02)) + lad((.12, .2), (.16, .0)) + lad((0, .0), (-.05, -.18))).c("wood_dark") + sn((.1, -.18), (.02, .15)).c("green") + sn((-.17, -.15), (-.19, .1)).c("red") + sn((.2, -.12), (.1, .08), .012).c("purple")
    if k == 10:
        cs = ("wheat", "grass", "clay", "leaf_dark", "stone", "sand")
        H = [(q, r) for q in range(-2, 3) for r in range(-2, 3) if abs(q + r) <= 2]
        g = rng(4)
        return extrude(ngon(6, .235, 0), .008).rx(90).at(0, .004, 0).c("water") + sum(extrude(ngon(6, .044), .01).rx(90).at((q + r / 2) * .08, .013, r * .0693).c(cs[int(g.integers(6))]) + cyl(.011, .003, 10).at((q + r / 2) * .08, .018, r * .0693).c("cream") for q, r in H) + sum((box(.012, .01, .016).c(c) + gable(.012, .006, .016).at(0, .01, 0).c(c)).at(x, .018, z) for c, x, z in (("red", .04, .023), ("blue", -.04, -.046), ("red", -.08, .046), ("orange", .08, -.046)))
    if k == 11:
        return box(.5, .3, .03, .005).at(0, .03, 0).c("black") + (box(.05, .03, .12)).at(.18, 0, 0).mx().c("gray") + text("HOME", .04, .004).at(-.12, .27, .015).c("white") + text("AWAY", .04, .004).at(.12, .27, .015).c("white") + text("07", .13, .004).at(-.12, .09, .015).c("glow_red") + text("05", .13, .004).at(.12, .09, .015).c("glow_red") + box(.015, .015, .004).at(0, .13, .015).rep(2, 0, .04, 0).c("glow_yellow")
    if k == 12:
        g = rng(1)
        return box(.2, .006, .24, .002).c("white") + text("BINGO", .034, .002).rx(-90).at(0, .006, -.075).c("red") + sum((box(.034, .001, .034).at((i - 2) * .036, .006, -.045 + j * .036).c("sky" if (i + j) % 2 else "ice") + (text(str(int(g.integers(1, 15)) + i * 15), .013, .001).rx(-90).at((i - 2) * .036, .0075, -.039 + j * .036).c("navy") if (i, j) != (2, 2) else extrude(star(5, .014, .006), .001).rx(-90).at(0, .0075, .027).c("red"))) for i in range(5) for j in range(5)) + sum(cyl(.013, .004, 10).at((i - 2) * .036, .007, -.045 + j * .036).c("glass_red") for i, j in ((0, 1), (3, 2), (1, 4)))
    return sum((box(.06, .008, .06, .002).c("blue") + box(.05, .0085, .05).c("sky") if (i * j + i) % 4 else box(.06, .008, .06, .002).c("white") + (extrude(star(5, .02, .009), .002) if (i + j) % 2 else extrude([(x * .04, y * .04) for x, y in HEART], .002)).rx(-90).at(0, .009, 0).c("red" if (i + j) % 2 == 0 else "yellow")).at((i - 1.5) * .07, 0, (j - 1) * .07) for i in range(4) for j in range(3))


@model("board game checkers piece", v={"red": dict(c="red"), "black": dict(c="black"), "white": dict(c="cream"), "king_red": dict(c="red", n=2), "king_black": dict(c="black", n=2)})
def checker(c, n=1):
    one = cyl(.019, .008, 16, b=.0015).c(c) + pipe(.0145, .0125, .001, 16).at(0, .008, 0).c({"red": "red_dark", "black": "darkgray"}.get(c, "wheat"))
    return one.rep(n, 0, .008, 0) + (extrude([(-.007, -.004), (.007, -.004), (.009, .005), (.004, .001), (0, .007), (-.004, .001), (-.009, .005)], .001).rx(-90).at(0, n * .008 + .001, 0).c("gold") if n > 1 else Mesh())


@model("board game pawn token player", v={c: dict(c=c) for c in ("red", "blue", "green", "yellow", "purple", "white", "black")})
def pawn(c):
    return lathe([(.013, 0), (.013, .004), (.009, .01), (.0045, .024), (.007, .026), (0, .027)], 12).c(c) + ico(.0085, 1).at(0, .033, 0).c(c)


@model("board game meeple person worker token", v={c: dict(c=c) for c in ("red", "blue", "green", "yellow", "orange", "black")})
def meeple(c):
    p = [(-.013, 0), (-.003, 0), (0, .005), (.003, 0), (.013, 0), (.008, .011), (.015, .015), (.0145, .019), (.0065, .021)] + arc2(.0062, -30, 210, 7, 0, .0245) + [(-.0065, .021), (-.0145, .019), (-.015, .015), (-.008, .011)]
    return extrude(p, .01, .001).c(c)


def pips(n, s):
    q = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}[n]
    return sum(cyl(s * .1, s * .02, 8).at(x * s * .26, 0, y * s * .26) for x, y in q)


@model("dice random board game rpg", v={**{f"d{n}": dict(n=n) for n in (4, 6, 8, 10, 12, 20)}, "d6_red": dict(n=6, c="red", d="white"), "d6_black": dict(n=6, c="black", d="white"), "d20_gold": dict(n=20, c="gold"), "pair": dict(n=0), "cup": dict(n=-1)}, limit=3200)
def dice(n, c=None, d="black"):
    def label(m, nums, h):
        """Put a number on every flat side."""
        faces = {}
        for t, nn in zip(m.v[m.f], m.normals()):
            key = tuple(np.round(nn, 2) + 0.)
            faces.setdefault(key, []).append(t)
        for i, (nn, ts) in enumerate(faces.items()):
            pts = np.unique(np.round(np.concatenate(ts), 6), axis=0)
            ce, nn = pts.mean(0), np.array(nn) / np.linalg.norm(nn)
            u = np.cross((0, 1, 0), nn) if abs(nn[1]) < .95 else np.array((1., 0, 0))
            u = u / np.linalg.norm(u)
            w = np.cross(nn, u)
            tx = text(str(nums[i % len(nums)]), h, h * .06).at(0, -h / 2, 0)
            yield tx.map(lambda x, y, z: tuple(ce + u * x + w * y + nn * z))
    p = (1 + 5 ** .5) / 2
    if n == 6:
        s = .02
        b = box(s, s, s, .0022).at(0, -s / 2, 0).c(c or "white")
        f = lambda k: pips(k, s).at(0, s / 2 - s * .005, 0)
        return (b + (f(1) + f(6).rx(180) + f(2).rx(90) + f(5).rx(-90) + f(3).rz(90) + f(4).rz(-90)).c(d)).at(0, s / 2, 0)
    if n == 0:
        return dice(6).ry(20).at(-.016, 0, 0) + dice(6, "red", "white").at(0, -.01, 0).rx(90).ry(-35).at(.017, .01, .008)
    if n == -1:
        return lathe([(.03, 0), (.032, .004), (.038, .09), (.04, .092), (.04, .096), (.035, .096), (.03, .01), (0, .01)], 14).c("leather") + pipe(.0375, .03, .006, 14).at(0, .07, 0).c("gold") + dice(6).ry(30).at(.06, 0, .02) + dice(6).ry(-10).at(.055, 0, -.02)
    r = .013
    if n == 4:
        m = convex([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
    elif n == 8:
        m = convex([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)])
    elif n == 10:
        a = [i * math.tau / 10 for i in range(10)]
        z = (1 - math.cos(math.pi / 5)) / (1 + math.cos(math.pi / 5))
        m = convex([(math.cos(q), z * (1 if i % 2 else -1), math.sin(q)) for i, q in enumerate(a)] + [(0, 1.0, 0), (0, -1.0, 0)])
    elif n == 12:
        m = convex([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)] + [q for a in (-1 / p, 1 / p) for b in (-p, p) for q in ((0, a, b), (a, b, 0), (b, 0, a))])
    else:
        m = ico(1, 0)
    m = Mesh(m.v / np.abs(np.linalg.norm(m.v, axis=1)).max() * r, m.f)
    # rest on a flat side
    nn = m.normals()[0]
    ax = np.cross(nn, (0, -1, 0))
    if np.linalg.norm(ax) > 1e-6:
        ax, an = ax / np.linalg.norm(ax), math.acos(np.clip(nn @ np.array((0, -1, 0)), -1, 1))
        K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
        m = Mesh(m.v @ (np.eye(3) + math.sin(an) * K + (1 - math.cos(an)) * K @ K).T, m.f)
    c = c or {4: "green", 8: "blue", 10: "orange", 12: "purple", 20: "red"}[n]
    nums = list(range(1, n + 1)) if n != 10 else list(range(10))
    return m.c(c) + sum(label(m, nums, {4: .007, 8: .0065, 10: .0055, 12: .0055, 20: .0042}[n])).c("white" if c != "gold" else "black")


SUIT = dict(heart=("red", [(x, y) for x, y in HEART]), diamond=("red", [(0, -.5), (.36, 0), (0, .5), (-.36, 0)]),
            spade=("black", [(-x, -y) for x, y in HEART]), club=("black", None))


def suit(s, h):
    c, p = SUIT[s]
    if s == "club":
        m = sum(extrude([(x * h, y * h) for x, y in arc2(.21, 0, 360, 7, cx, cy)[:-1]], .0008) for cx, cy in ((0, .22), (-.24, -.08), (.24, -.08)))
    else:
        m = extrude([(x * h, y * h) for x, y in p], .0008)
    if c == "black":
        m += extrude([(-.05 * h, 0), (.05 * h, 0), (.16 * h, -.5 * h), (-.16 * h, -.5 * h)][::-1], .0008)
    return m.c(c)


def card(v, s):
    """Standing card facing +Z, 63 x 88 mm."""
    c = SUIT[s][0] if s else "red"
    b = extrude(rrect(.063, .088, .005), .0006).c("white")
    if v == "back":
        return b + extrude(rrect(.056, .081, .003), .0009).c("blue") + extrude([(0, -.03), (.02, 0), (0, .03), (-.02, 0)], .0012).c("white") + extrude([(0, -.02), (.013, 0), (0, .02), (-.013, 0)], .0015).c("blue")
    z = .0006
    corner = text(v, .0095, .0006).sc(.75 if v == "10" else 1, 1, 1).at(-.0255, .0305, z).c(c) + suit(s, .0075).at(-.0255, .0245, z)
    m = b + corner + corner.rz(180)
    if v == "A":
        return m + suit(s, .034).at(0, 0, z)
    if v in "JQK":
        k = extrude(rrect(.034, .06, .002), .0003).at(0, 0, z / 2 + .0002).c("cream") + ico(.0085, 1).sc(1, 1.1, .08).at(0, .004, .0012).c("skin2") + extrude([(-.015, -.028), (.015, -.028), (.012, -.01), (-.012, -.01)], .001).at(0, 0, z).c("red" if c == "red" else "blue")
        hat = extrude([(-.011, 0), (.011, 0), (.014, .013), (.006, .006), (0, .014), (-.006, .006), (-.014, .013)], .001).at(0, .012, z + .0003).c("gold") if v != "J" else extrude([(-.012, 0), (.012, 0), (.009, .009), (-.013, .007)], .001).at(0, .011, z + .0003).c("purple")
        hair = (extrude([(.007, .008), (.012, .008), (.0135, -.012), (.0085, -.012)], .0008).at(0, 0, z).mx().c("hair_blond") if v == "Q" else (extrude([(-.007, .002), (.007, .002), (.005, -.009), (0, -.013), (-.005, -.009)], .0008).at(0, 0, z + .0006).c("hair_gray") if v == "K" else Mesh()))
        return m + k + hat + hair + (ico(.0011, 0).sc(1, 1, .3).at(.003, .006, .002)).mx().c("black") + suit(s, .01).at(0, -.02, z + .0008)
    L = {2: [(0, 1), (0, -1)], 3: [(0, 1), (0, 0), (0, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (-1, -1), (1, -1), (0, 0)], 6: [(-1, 1), (1, 1), (-1, -1), (1, -1), (-1, 0), (1, 0)], 7: [(-1, 1), (1, 1), (-1, -1), (1, -1), (-1, 0), (1, 0), (0, .5)], 8: [(-1, 1), (1, 1), (-1, -1), (1, -1), (-1, 0), (1, 0), (0, .5), (0, -.5)], 9: [(q, t) for q in (-1, 1) for t in (-1, -.33, .33, 1)] + [(0, 0)], 10: [(q, t) for q in (-1, 1) for t in (-1, -.33, .33, 1)] + [(0, .66), (0, -.66)]}[int(v)]
    return m + sum(suit(s, .0115).at(x * .0098, y * .029, z) for x, y in L)


CARDS = {f"{n}_{s}s": dict(v=v, s=s) for s in SUIT for n, v in [("ace", "A"), ("king", "K"), ("queen", "Q"), ("jack", "J")] + [(str(i), str(i)) for i in range(2, 11)]}


@model("card playing cards casino poker", v={**CARDS, "back": dict(v="back", s=None)}, pivot="center", limit=1600)
def playing_card(v, s):
    return card(v, s)


@model("card playing cards casino poker", v={"deck": dict(k=0), "hand": dict(k=1), "fan_back": dict(k=2), "box": dict(k=3), "house": dict(k=4), "shoe": dict(k=5)}, limit=5000)
def cards(k):
    lay = lambda m: m.rx(-90)
    if k == 0:
        return box(.063, .018, .088).c("white") + lay(card("back", None)).at(0, .0185, 0) + lay(card("A", "spade")).ry(20).at(.075, .0006, .01)
    if k in (1, 2):
        h = [("A", "spade"), ("K", "spade"), ("Q", "spade"), ("J", "spade"), ("10", "spade")] if k == 1 else [("back", None)] * 5
        return sum(card(*q).at(0, .07, 0).rz(28 - i * 14).at(0, 0, i * .0025) for i, q in enumerate(h)).at(0, 0, 0)
    if k == 3:
        return box(.066, .09, .02, .001).c("red") + box(.05, .07, .021).at(0, .01, 0).c("white") + suit("spade", .03).at(0, .05, .0107)
    if k == 4:
        A = lambda: (card("back", None).at(0, .044, 0).rx(-24).at(0, 0, .036)) + (card("back", None).ry(180).at(0, .044, 0).rx(24).at(0, 0, -.036))
        flat = lambda: lay(card("back", None).rz(90))
        return A().at(0, 0, -.075) + A() + A().at(0, 0, .075) + flat().at(0, .082, -.04) + flat().at(0, .082, .04) + A().at(0, .083, -.0375) + A().at(0, .083, .0375) + flat().at(0, .165, 0) + A().at(0, .166, 0)
    return extrude([(-.12, 0), (.12, 0), (.12, .03), (.0, .1), (-.12, .1)], .09, .003).ry(-90).c("black") + box(.064, .05, .06).at(0, .055, -.05).c("white") + lay(card("back", None)).rx(28).at(0, .055, .055)


@model("casino poker chip money", v={**{c: dict(c=c) for c in ("white", "red", "blue", "green", "black", "purple", "gold")}, "stack_red": dict(c="red", n=10), "stack_blue": dict(c="blue", n=8), "stack_mixed": dict(c=None, n=12), "pile": dict(c=None, n=0)}, limit=6000)
def chip(c, n=1):
    def one(c):
        return cyl(.0195, .0033, 20).c(c) + (box(.006, .0035, .0045).at(0, 0, .0177)).rad(6).c("white" if c != "white" else "blue") + cyl(.0115, .0037, 14).c("white" if c != "white" else "gray")
    g = rng(3)
    cs = ("red", "blue", "green", "black", "purple")
    if n == 0:
        return sum(one(cs[int(g.integers(5))]).rx(g.uniform(-14, 14)).rz(g.uniform(-14, 14)).at(g.uniform(-.045, .045) * (1 - i / 30), .003 + i * .0011, g.uniform(-.045, .045) * (1 - i / 30)) for i in range(26))
    return sum(one(c or cs[i // 3 % 5]).ry(g.uniform(0, 60)).at(g.uniform(-.001, .001) * (n > 1), i * .0034, g.uniform(-.001, .001) * (n > 1)) for i in range(n))


@model("casino gambling machine table", v={n: dict(k=i) for i, n in enumerate(("slot_machine", "slot_modern", "roulette_wheel", "roulette_table", "poker_table", "blackjack_table", "craps_table", "wheel_fortune", "bingo_cage", "lottery", "dealer_button", "money_stack", "gold_bars", "rope_barrier", "stool"))}, limit=12500)
def casino(k):
    seven = lambda: text("7", .1, .01).c("red")
    felt = lambda pts, h=.02: extrude(pts, h).rx(90)
    oval = lambda a, b, n=28: [(math.cos(t) * a, math.sin(t) * b) for t in np.linspace(0, math.tau, n + 1)[:-1]]
    if k in (0, 1):
        if k == 1:
            return box(.65, .75, .6, .02).c("purple") + box(.65, 1.0, .35, .03).at(0, .75, -.12).c("charcoal") + box(.55, .42, .02).at(0, .85, .055).c("screen") + box(.55, .3, .02).at(0, 1.36, .055).c("glow_purple") + text("LUCKY", .12, .02).at(0, 1.45, .065).c("yellow") + sum(m.at(-.17 + i * .17, 1.0, .066) for i, m in enumerate((seven(), (ico(.04, 1).at(0, .04, 0)).c("red"), seven()))) + box(.6, .04, .22).rx(12).at(0, .74, .2).c("black") + sum(cyl(.025, .02, 9).rx(12).at(-.2 + i * .1, .775, .24).c(q) for i, q in enumerate(("glow_red", "glow_yellow", "glow_green", "glow_blue", "glow_white"))) + (box(.02, 1.0, .02).at(.325, .75, .06)).mx().c("glow_pink") + cyl(.05, .12, 9).at(0, 1.73, -.12).c("glow_red")
        o = Obj(box(.6, .5, .5, .03).c("red") + box(.56, .75, .42, .04).at(0, .5, -.03).c("red") + dome(.28, 16, 4, .2).sc(1, 1, .7).at(0, 1.25, -.03).c("gold") + box(.5, .28, .03, .01).at(0, .72, .18).c("gold") + box(.46, .22, .035).at(0, .75, .18).c("white") + box(.4, .06, .14, .01).at(0, .32, .3).c("gold") + text("JACKPOT", .07, .02).at(0, 1.1, .185).c("yellow") + cyl(.05, .05, 10).rz(-90).at(.28, .75, 0).c("gold"))
        for i in range(3):
            r = cyl(.1, .13, 12).at(0, -.065, 0).rz(90).c("white") + sum((seven().sc(.9) if j % 2 == 0 else extrude([(x * .08, y * .08) for x, y in HEART], .01).at(0, .05, 0).c("hotpink")).at(0, -.045, .098).rx(j * 60) for j in range(6))
            o.node(f"reel_{i}", r.at(-.15 + i * .15, .86, .11), (-.15 + i * .15, .86, .11))
        o.node("arm", rod((.35, .78, 0), (.35, 1.15, 0), .016, 6).c("silver") + ico(.045, 1).at(.35, 1.18, 0).c("red"), (.35, .78, 0))
        return o.anim("pull", {"arm": [(0, (0, 0, 0)), (.3, (75, 0, 0)), (.8, (0, 0, 0))], **{f"reel_{i}": [(.3 + j * .1, (90 * j, 0, 0)) for j in range(9 + i * 4)] for i in range(3)}})
    def wheel():
        w = Mesh()
        for i in range(37):
            a0, a1 = (math.radians(i * 360 / 37), math.radians((i + 1) * 360 / 37))
            c = "green" if i == 0 else ("red" if i % 2 else "black")
            w += extrude([(math.sin(a) * r, math.cos(a) * r) for r, a in ((.2, a0), (.27, a0), (.27, a1), (.2, a1))][::-1], .02).rx(90).at(0, .05, 0).c(c)
        return w + lathe([(.2, .045), (.12, .06), (.04, .1), (.02, .14), (0, .14)], 18).c("wood") + (rod((0, .13, 0), (.09, .12, 0), .008, 5) + ico(.014, 0).at(.09, .12, 0)).rad(4).c("gold") + ico(.02, 1).at(0, .15, 0).c("gold") + pipe(.205, .195, .014, 37).at(0, .05, 0).c("gold")
    if k == 2:
        return Obj(lathe([(.3, 0), (.4, .02), (.4, .1), (.37, .11), (.28, .055), (.27, .04), (0, .04)], 28).c("wood_dark") + pipe(.4, .375, .012, 28).at(0, .1, 0).c("gold")).node("wheel", wheel(), (0, 0, 0)).node("ball", ico(.011, 1).at(.3, .082, 0).c("white"), (0, 0, 0)).anim("spin", {"wheel": [(i * .5, (0, 90 * i, 0)) for i in range(9)], "ball": [(i * .35, (0, -90 * i, 0)) for i in range(12)]})
    if k == 3:
        t = box(2.4, .1, 1.2, .03).at(0, .72, 0).c("wood_dark") + box(2.26, .02, 1.06).at(0, .81, 0).c("green") + (box(.14, .72, .14, .01).at(.95, 0, .42)).mx().mz().c("wood_dark")
        g = sum((box(.095, .004, .15).at(-.12 + i * .1, .83, -.25 + j * .16).c("red" if (i + j) % 2 else "black")) for i in range(12) for j in range(3)) + box(.095, .004, .47).at(-.22, .83, -.09).c("lime") + (box(.395, .004, .1).at(.03, .83, .23) + box(.395, .004, .1).at(.43, .83, .23) + box(.395, .004, .1).at(.83, .83, .23)).c("leaf_dark")
        wh = lathe([(.3, 0), (.4, .02), (.4, .1), (.37, .11), (.28, .055), (.27, .04), (0, .04)], 24).c("wood_dark") + wheel()
        return t + g + wh.at(-.75, .8, 0) + chip("red", 6).sc(1.3).at(.1, .83, -.1) + chip("blue", 4).sc(1.3).at(.6, .83, .07) + chip("black", 8).sc(1.3).at(.4, .83, .4) + chip("green", 5).sc(1.3).at(.5, .83, .4)
    if k == 4:
        t = felt(oval(1.25, .7), .1).at(0, .72, 0).c("wood_dark") + torus(1, .06, 32, 6).sc(1.2, 1, .66).at(0, .78, 0).c("black") + felt(oval(1.16, .62)).at(0, .78, 0).c("green") + extrude(oval(.75, .32), .004).rx(90).at(0, .792, 0).c("leaf_dark") + (cyl(.09, .6, 10, .07).at(.6, .06, 0) + box(.12, .08, .8, .02).at(.6, 0, 0)).mx().c("wood_dark")
        cd = lambda v, s: card(v, s).rx(-90)
        return t + sum(cd(v, s).at(-.16 + i * .08, .796, 0) for i, (v, s) in enumerate((("A", "heart"), ("K", "spade"), ("7", "diamond"), ("J", "club"), ("10", "heart")))) + sum((cd("back", None).ry(8).at(-.03, 0, 0) + cd("back", None).ry(-8).at(.035, .001, 0)).at(0, .793, .48).ry(a) for a in (50, 0, -50, 130, 230)) + sum(chip(c, n).sc(1.2).at(x, .793, z) for c, n, x, z in (("red", 7, .18, .42), ("blue", 5, .25, .42), ("black", 9, -.7, .3), ("green", 4, .7, -.28), ("red", 6, -.62, -.35), ("purple", 3, .02, -.14), ("red", 2, .07, -.12)))
    if k == 5:
        h = [(-1.0, -.35), (1.0, -.35), (.95, 0)] + arc2(.95, 0, 180, 14, 0, 0, .75)[1:-1] + [(-.95, 0)]
        t = felt(h, .1).at(0, .85, 0).c("wood_dark") + felt([(x * .92, y * .9) for x, y in h]).at(0, .9, 0).c("blue_dark") + (cyl(.08, .8, 9)).at(.45, 0, .1).mx().c("wood_dark") + box(1.3, .05, .5, .02).at(0, 0, .1).c("wood_dark")
        return t + sum(extrude(rrect(.09, .12, .01), .002).rx(90).at(math.sin(a) * .7, .912, math.cos(a) * .52).c("sky") for a in (-1.1, -.55, 0, .55, 1.1)) + cards(5).at(.6, .91, -.2) + box(.5, .02, .1).at(-.15, .91, -.24).c("black") + sum(cyl(.02, .07, 10).at(0, -.035, 0).rz(90).at(-.34 + i * .085, .935, -.24).c(q) for i, q in enumerate(("red", "green", "black", "blue", "purple"))) + (card("A", "spade").rx(-90).at(0, .913, .5) + card("J", "heart").rx(-90).at(.025, .915, .48)) + text("21", .12, .003).rx(-90).at(0, .912, .15).c("gold")
    if k == 6:
        o = oval(1.4, .6, 32)
        ring = [(x, y) for x, y in o]
        w = loft([[(x * s, y, z * s) for x, z in ring] for s, y in ((1, .7), (1, 1.0), (.92, 1.0), (.92, .74))][::-1])
        w = w if w.volume() > 0 else Mesh(w.v, w.f[:, ::-1], w.col, w.sm)
        return w.c("wood_dark") + felt([(x * .92, y * .92) for x, y in o]).at(0, .745, 0).c("green") + (box(.16, .7, .5, .01).at(.8, 0, 0)).mx().c("wood_dark") + (box(.5, .003, .012).at(.45, .756, .2)).mx().mz().c("white") + text("PASS LINE", .09, .003).rx(-90).at(0, .756, .44).c("white") + sum(box(.12, .003, .15).at(-.36 + i * .14, .756, -.2).c("cream") + text(str(n), .07, .003).rx(-90).at(-.36 + i * .14, .7595, -.165).c("red") for i, n in enumerate((4, 5, 6, 8, 9, 10))) + dice(6, "red", "white").sc(2).ry(20).at(.8, .756, .05) + dice(6, "red", "white").sc(2).ry(-30).at(.88, .756, -.03) + chip("red", 5).sc(1.3).at(-.1, .757, .1) + chip("black", 3).sc(1.3).at(.2, .757, .12)
    if k == 7:
        cs = ("red", "yellow", "blue", "green", "hotpink", "orange", "violet", "cyan")
        P = ("100", "5", "200", "10", "500", "20", "X2", "1000")
        w = sum(extrude([(0, 0)] + [(math.sin(math.radians(i * 30 + q)) * .8, math.cos(math.radians(i * 30 + q)) * .8) for q in (-15, 0, 15)][::-1], .06).c(cs[i % 8]) + text(P[i % 8], .1, .02).at(0, .58, .035).rz(-i * 30).c("white") for i in range(12)) + torus(.8, .035, 24, 5).rx(90).c("gold") + (cyl(.012, .06, 5).rx(90).at(0, .8, .03)).rz(15).c("white") + sum(cyl(.012, .06, 5).rx(90).at(0, .8, .03).rz(15 + i * 30) for i in range(12)).c("white") + cyl(.12, .1, 14).rx(90).at(0, 0, 0).c("gold")
        return Obj((rod((.5, 0, -.1), (0, 1.1, -.12), .05, 6)).mx().c("wood_dark") + box(1.3, .08, .5, .02).at(0, 0, -.1).c("wood_dark")).node("wheel", w.at(0, 1.1, 0), (0, 1.1, 0)).node("pointer", extrude([(-.05, .12), (.05, .12), (0, -.1)], .04).at(0, 2.0, .06).c("red") + box(.08, .1, .14).at(0, 2.05, -.02).c("wood_dark"), (0, 2.05, .06)).anim("spin", {"wheel": [(0, (0, 0, 0)), (.3, (0, 0, -90)), (.55, (0, 0, -180)), (.8, (0, 0, -270)), (1.1, (0, 0, -360)), (1.5, (0, 0, -450)), (2.2, (0, 0, -540)), (3.2, (0, 0, -600))]})
    if k == 8:
        g = rng(2)
        cg = sum(torus(.14, .003, 20, 4).rz(90).ry(a) for a in range(0, 180, 30)) + torus(.14, .004, 20, 4)
        return Obj(box(.36, .03, .22, .005).c("wood_dark") + (rod((.17, .03, 0), (.17, .22, 0), .01, 5)).mx().c("gold")).node("cage", (cg.rx(90).c("gold") + sum(ico(.017, 1).at(g.uniform(-.07, .07), -.09 + g.uniform(0, .05), g.uniform(-.06, .06)).c(("red", "blue", "yellow", "white", "green")[i % 5]) for i in range(18)) + rod((-.17, 0, 0), (.22, 0, 0), .006, 5).c("silver") + rod((.22, 0, 0), (.22, -.06, 0), .006, 5).c("silver") + cyl(.012, .04, 7).rz(-90).at(.22, -.06, 0).c("black")).at(0, .22, 0), (0, .22, 0)).anim("spin", {"cage": [(i * .35, (90 * i, 0, 0)) for i in range(5)]})
    if k == 9:
        g = rng(4)
        return cyl(.3, .5, 18).c("blue") + cyl(.32, .04, 18).at(0, .5, 0).c("gold") + sum((ico(.045, 1)).at(math.sin(i * 2.4) * .19 * (i % 9 / 9) ** .5, .62 + (i // 9) * .07, math.cos(i * 2.4) * .19 * (i % 9 / 9) ** .5).c(("red", "blue", "yellow", "white", "green", "orange")[i % 6]) for i in range(27)) + ico(.33, 2).at(0, .84, 0).c("glass") + cyl(.05, .25, 9).at(0, 1.14, 0).c("glass") + wrap(text("LOTTO", .13, .02), .297).at(0, .2, 0).c("yellow")
    if k == 10:
        return cyl(.03, .008, 20, b=.002).c("white") + text("DEALER", .0095, .001).rx(-90).at(0, .008, .005).c("black")
    if k == 11:
        nt = lambda: box(.156, .011, .066).c("cream") + box(.154, .0112, .064).c("green") + box(.03, .0122, .067).c("cream") + cyl(.016, .0123, 12).at(0, 0, 0).c("leaf_dark")
        return sum(nt().ry((i * 37) % 11 - 5).at((i % 2) * .003, i * .0118, 0) for i in range(7))
    if k == 12:
        b = lambda: loft([[(-.09, 0, .035), (.09, 0, .035), (.09, 0, -.035), (-.09, 0, -.035)], [(-.08, .04, .026), (.08, .04, .026), (.08, .04, -.026), (-.08, .04, -.026)]]).c("gold") + box(.09, .001, .025).at(0, .04, 0).c("yellow")
        return b().cen(3, 0, 0, .074) + b().ry(90).at(-.05, .041, 0) + b().ry(90).at(.03, .041, 0) + b().at(-.01, .082, 0)
    if k == 13:
        return (cyl(.16, .03, 14).c("gold") + cyl(.025, .95, 8).at(0, .03, 0).c("gold") + ico(.05, 1).at(0, 1.02, 0).c("gold") + cyl(.04, .05, 9).at(0, .86, 0).c("gold")).cen(2, 1.4) + tube([(-.7 + 1.4 * t, .87 - .25 * math.sin(t * math.pi), 0) for t in np.linspace(0, 1, 11)], .028, 6).c("red_dark")
    return cyl(.2, .03, 14).c("gold") + cyl(.03, .65, 8).c("gold") + cyl(.2, .08, 14, .21, b=.02).at(0, .65, 0).c("red_dark") + torus(.15, .012, 14, 5).at(0, .22, 0).c("gold") + box(.36, .3, .05, .02).rx(-8).at(0, .73, -.18).c("red_dark")


@model("board game tile domino mahjong", v={"domino_65": dict(a=6, b=5), "domino_33": dict(a=3, b=3), "domino_12": dict(a=1, b=2), "domino_44": dict(a=4, b=4), "domino_row": dict(k=1), "domino_black": dict(a=5, b=2, c="black", d="white"), "mahjong_dragon": dict(k=2, c="red"), "mahjong_bamboo": dict(k=2, c="green"), "mahjong_circle": dict(k=2, c="blue"), "letter_a": dict(k=3, t="A"), "letter_q": dict(k=3, t="Q"), "word": dict(k=4)}, limit=2500)
def tile(k=0, a=0, b=0, c="cream", d="black", t=""):
    if k == 0:
        s = .024
        return box(.0245, .008, .049, .0015).c(c) + (pips(a, s).at(0, .0079, -.0122) + pips(b, s).at(0, .0079, .0122) + box(.02, .0004, .001).at(0, .008, 0)).c(d)
    if k == 1:
        return sum(tile(0, a, b).rx(90).at(0, .0245, 0).rx(q).at(0, 0, i * .03) for i, (a, b, q) in enumerate(((6, 1, 0), (2, 4, 0), (3, 5, 0), (1, 1, 14), (6, 6, 32), (4, 2, 55))))
    if k == 2:
        m = box(.026, .035, .014, .002).c("cream") + box(.026, .035, .007, .002).at(0, 0, -.0045).c("green")
        z = .0071
        if c == "red":
            return m + (box(.003, .026, .0006).at(0, .0045, z) + box(.015, .003, .0006).at(0, .0125, z) + box(.015, .003, .0006).at(0, .021, z) + box(.003, .0115, .0006).at(.006, .0125, z).mx()).c("red")
        if c == "green":
            return m + (cyl(.0014, .011, 6).at(0, .0045, z) + cyl(.0014, .011, 6).at(0, .019, z)).cen(3, .006).c("green")
        return m + (cyl(.0045, .0006, 10).rx(90).cen(2, .011).rep(3, 0, .0105, 0)).at(0, .007, z).c("blue") + (cyl(.002, .0009, 8).rx(90).cen(2, .011).rep(3, 0, .0105, 0)).at(0, .007, z).c("red")
    one = lambda ch, p: box(.02, .005, .02, .001).c("wheat") + (text(ch, .012, .0006).rx(-90).at(-.001, .0052, .006) + text(str(p), .0038, .0006).rx(-90).at(.0075, .0052, .0082)).c("black")
    if k == 3:
        return one(t, 1 if t == "A" else 10)
    return sum(one(ch, p).at((i - 1.5) * .0205, 0, 0) for i, (ch, p) in enumerate((("P", 3), ("L", 1), ("A", 1), ("Y", 4)))) + one("W", 4).at(-.5 * .0205, 0, -.0205).at(0, 0, 0) + one("N", 1).at(-.5 * .0205, 0, .0205)


@model("toy kids play", v={n: dict(k=i) for i, n in enumerate(("train", "train_wagon", "train_track", "blocks_abc", "robot", "duck", "rocking_horse", "top", "yoyo", "kite", "cube_puzzle", "jigsaw", "brick_red", "brick_tower", "doll", "jack_box", "ball", "xylophone", "soldier", "car", "plane", "rocket", "stacking_rings", "marbles", "pinwheel", "snow_globe", "music_box", "slinky", "bucket_spade", "tumble_tower", "hourglass", "dinosaur", "water_gun", "drum", "abacus", "hoop"))}, limit=4000)
def toy(k):
    wh = lambda r, w=.02: cyl(r, w, 12).at(0, -w / 2, 0).rz(90)
    if k in (0, 1):
        w = (wh(.025).at(.045, .025, .06) + wh(.025).at(.045, .025, -.05)).mx().c("yellow") + (wh(.01, .024).at(.045, .025, .06) + wh(.01, .024).at(.045, .025, -.05)).mx().c("red")
        if k == 1:
            return w + box(.08, .012, .17, .003).at(0, .025, 0).c("wood") + (box(.006, .04, .17).at(.037, .035, 0).mx() + box(.08, .04, .006).at(0, .035, .082).mz()).c("green") + (cyl(.014, .15, 8).at(0, -.075, 0).rx(90).cen(3, .024).at(0, .05, 0) + cyl(.014, .15, 8).at(0, -.075, 0).rx(90).cen(2, .024).at(0, .07, 0)).c("bark") + cyl(.005, .03, 6).rx(90).at(0, .03, .085).c("silver")
        return w + box(.08, .015, .2, .003).at(0, .025, 0).c("blue") + cyl(.032, .11, 12).rx(90).at(0, .072, -.02).c("red") + box(.08, .09, .06, .004).at(0, .04, -.065).c("red") + box(.095, .01, .075, .003).at(0, .13, -.065).c("blue") + box(.05, .035, .064).at(0, .085, -.065).c("sky") + cyl(.01, .04, 8, .016).at(0, .1, .065).c("yellow") + ico(.012, 1).at(0, .105, .02).c("yellow") + cyl(.026, .004, 12).rx(90).at(0, .072, .09).c("yellow")
    if k == 2:
        return (extrude([(math.sin(a) * r, math.cos(a) * r) for r, a in [(.22, q) for q in np.linspace(0, math.pi / 2, 9)] + [(.3, q) for q in np.linspace(math.pi / 2, 0, 9)]], .012).rx(90).at(-.26, .006, 0)).at(0, 0, -.13).c("wood_light") + sum(extrude([(math.sin(a) * r, math.cos(a) * r) for r, a in [(r0, q) for q in np.linspace(0, math.pi / 2, 9)] + [(r0 + .008, q) for q in np.linspace(math.pi / 2, 0, 9)]], .002).rx(90).at(-.26, .0125, -.13) for r0 in (.234, .278)).c("wood_dark")
    if k == 3:
        one = lambda ch, c: box(.04, .04, .04, .003).c("wood_light") + sum(box(.033, .033, .001).at(0, .0035, .02).ry(a) for a in range(0, 360, 90)).c(c) + sum(text(ch, .022, .001).at(0, .009, .0205).ry(a) for a in range(0, 360, 90)).c("white")
        return one("A", "red").at(-.022, 0, 0) + one("B", "blue").ry(12).at(.024, 0, .004) + one("C", "green").ry(-10).at(0, .04, 0)
    if k == 4:
        return Obj(box(.09, .09, .06, .004).at(0, .07, 0).c("silver") + box(.06, .05, .01).at(0, .085, .028).c("red") + (cyl(.007, .006, 8).rx(90).at(.015, .115, .033)).mx().c("yellow") + box(.03, .012, .008).at(0, .095, .031).c("glow_green")).node("head", box(.06, .05, .05, .004).at(0, .168, 0).c("silver") + (cyl(.009, .008, 9).rx(90).at(.014, .2, .025)).mx().c("glow_yellow") + box(.03, .006, .006).at(0, .178, .025).c("black") + cyl(.002, .02, 4).at(0, .218, 0).c("silver") + ico(.006, 0).at(0, .24, 0).c("red"), (0, .165, 0)).node("arm_l", box(.018, .07, .025, .003).at(.056, .08, 0).c("blue") + torus(.012, .004, 8, 4, 270).rx(90).at(.056, .07, 0).c("silver"), (.05, .145, 0)).node("arm_r", box(.018, .07, .025, .003).at(-.056, .08, 0).c("blue") + torus(.012, .004, 8, 4, 270).rx(90).at(-.056, .07, 0).c("silver"), (-.05, .145, 0)).node("leg_l", box(.028, .07, .035, .003).at(.024, 0, 0).c("blue") + box(.034, .02, .06, .004).at(.024, 0, .008).c("red"), (.024, .07, 0)).node("leg_r", box(.028, .07, .035, .003).at(-.024, 0, 0).c("blue") + box(.034, .02, .06, .004).at(-.024, 0, .008).c("red"), (-.024, .07, 0)).anim("walk", {"leg_l": [(0, (25, 0, 0)), (.3, (-25, 0, 0)), (.6, (25, 0, 0))], "leg_r": [(0, (-25, 0, 0)), (.3, (25, 0, 0)), (.6, (-25, 0, 0))], "arm_l": [(0, (-30, 0, 0)), (.3, (30, 0, 0)), (.6, (-30, 0, 0))], "arm_r": [(0, (30, 0, 0)), (.3, (-30, 0, 0)), (.6, (30, 0, 0))]})
    if k == 5:
        return ico(.04, 1).sc(1, .75, 1.25).at(0, .03, 0).c("yellow") + cone(.02, .035, 6).rx(-55).at(0, .04, -.04).c("yellow") + ico(.028, 1).at(0, .075, .025).c("yellow") + box(.022, .006, .02, .002).at(0, .068, .052).c("orange") + (ico(.005, 0).at(.013, .083, .046)).mx().c("black") + (ico(.02, 1).sc(.4, .7, 1.3).at(.037, .038, -.005)).mx().c("amber")
    if k == 6:
        return Obj(None).node("horse", (tube([(.1, .1, -.3), (.1, .02, -.15), (.1, 0, 0), (.1, .02, .15), (.1, .1, .3)], .018, 5) + rod((.1, .02, .14), (.07, .3, .1), .02, 5) + rod((.1, .02, -.14), (.07, .3, -.1), .02, 5)).mx().c("red") + ico(.13, 1).sc(.7, .75, 1.4).at(0, .36, 0).c("wood_light") + box(.09, .2, .11, .03).rx(25).at(0, .4, .13).c("wood_light") + sect([(.12, .53, .63, .09), (.2, .52, .63, .09), (.29, .5, .57, .07)], .3).c("wood_light") + box(.03, .2, .05, .01).rx(20).at(0, .45, .08).c("wood_dark") + box(.13, .03, .12, .01).at(0, .45, -.01).c("blue") + cyl(.012, .24, 6).at(0, -.12, 0).rz(90).at(0, .53, .16).c("yellow") + (cone(.015, .04, 4).at(.025, .62, .15)).mx().c("wood_light") + (ico(.01, 0).at(.045, .59, .22)).mx().c("black") + tube([(0, .4, -.17), (0, .38, -.24), (0, .27, -.27)], [.02, .03, .008], 5).c("wood_dark"), (0, 0, 0)).anim("rock", {"horse": [(0, (0, 0, 0)), (.4, (12, 0, 0)), (1.2, (-12, 0, 0)), (1.6, (0, 0, 0))]})
    if k == 7:
        return Obj(None).node("top", lathe([(0, 0), (.006, .008), (.035, .035), (.04, .045), (.03, .055), (.008, .06), (.006, .085), (0, .086)], 14).c("red").cif("yellow", lambda x, y, z: .035 < y < .05).cif("blue", lambda x, y, z: y > .056), (0, 0, 0)).anim("spin", {"top": [(i * .08, (4, 90 * i, 0)) for i in range(5)]})
    if k == 8:
        return (cyl(.03, .013, 16, b=.004).at(0, .003, 0)).rx(90).c("red").mz() + (cyl(.016, .0135, 12).at(0, .003, 0)).rx(90).mz().c("yellow") + cyl(.008, .008, 8).at(0, -.004, 0).rx(90).c("wood") + tube([(.008, .0, 0), (.02, .06, 0), (.015, .12, 0)], .0012, 4).c("white") + torus(.01, .0015, 9, 4).rx(90).at(.015, .13, 0).c("white")
    if k == 9:
        kt = lambda p, c: extrude(p, .01).c(c)
        b = kt([(0, -.4), (.28, .1), (0, .1)][::1], "red") + kt([(0, .1), (.28, .1), (0, .38)], "yellow") + kt([(0, .38), (-.28, .1), (0, .1)], "blue") + kt([(0, .1), (-.28, .1), (0, -.4)], "green")
        T = [(0, -.4, 0), (.05, -.55, .02), (-.05, -.72, .04), (.04, -.9, .06), (-.02, -1.05, .08)]
        return b + (box(.012, .78, .012).at(0, -.4, -.01) + box(.56, .012, .012).at(0, .094, -.01)).c("wood_light") + tube(curve(T), .004, 4).c("white") + sum((cone(.03, .05, 4).rz(90).at(.05, 0, 0).mx()).at(*p).c(c) for p, c in zip(T[1:4], ("hotpink", "orange", "cyan")))
    if k == 10:
        g = rng(1)
        cs = ("red", "blue", "green", "yellow", "white", "orange")
        st = lambda y: sum((extrude(rrect(.0165, .0165, .002), .001).at((i - 1) * .019, (j - 1) * .019, .0288).c(cs[int(g.integers(6))])) for i in range(3) for j in range(3))
        cc = lambda: st(0)
        return (box(.0185, .0185, .057, .001).cen(3, .019).at(0, -.00925, 0).rep(3, 0, .019, 0).at(0, -.019, 0).c("black") + cc() + cc().ry(90) + cc().ry(180) + cc().ry(270) + cc().rx(90) + cc().rx(-90)).at(0, .0285, 0)
    if k == 11:
        a = lambda cx, cy, r=.009: [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in np.linspace(0, math.tau, 9)[:-1]]
        T = lambda: [(-.025, -.025), (-.006, -.025), (-.008, -.017), (0, -.011), (.008, -.017), (.006, -.025), (.025, -.025), (.025, -.006), (.033, -.008), (.039, 0), (.033, .008), (.025, .006), (.025, .025), (.006, .025), (.008, .033), (0, .039), (-.008, .033), (-.006, .025), (-.025, .025), (-.025, .006), (-.017, .008), (-.011, 0), (-.017, -.008), (-.025, -.006)]
        p = lambda c: extrude(T(), .008, .001).rx(90).at(0, .004, 0).c(c)
        return p("blue").at(-.0255, 0, 0) + p("yellow").at(.0255, 0, 0) + p("red").ry(25).at(.0, 0, -.07) + p("green").ry(-50).at(.075, 0, -.05)
    br = lambda w, d, c, h=.0096: box(w * .008 - .0002, h, d * .008 - .0002).c(c) + (cyl(.0024, .0018, 8).cen(w, .008).cen(d, 0, 0, .008)).at(0, h, 0).c(c)
    if k == 12:
        return br(4, 2, "red")
    if k == 13:
        return sum(br(*b).at(x * .008, y * .0096, z * .008) for x, y, z, b in ((0, 0, 0, (4, 2, "red")), (-2, 0, 2, (2, 2, "blue")), (1, 0, 2, (4, 2, "yellow")), (-1, 1, 1, (4, 2, "green")), (2, 1, 1, (2, 4, "white")), (0, 2, 1, (4, 2, "orange")), (0, 3, 1, (2, 2, "red")), (0, 4, 1, (2, 2, "blue"))))
    if k == 14:
        return cone(.06, .13, 14).at(0, .03, 0).c("hotpink") + (cyl(.012, .05, 7).at(.02, 0, 0)).mx().c("skin1") + (box(.02, .012, .03, .003).at(.02, 0, .005)).mx().c("red") + (rod((.02, .13, 0), (.06, .085, .01), .009, 6)).mx().c("skin1") + ico(.042, 1).at(0, .185, 0).c("skin1") + ico(.046, 1).at(0, .194, -.008).map(lambda x, y, z: (x, max(y, .175), min(z, .022))).c("hair_blond") + (tube([(.04, .19, -.01), (.06, .17, -.01), (.058, .13, -.005)], [.014, .016, .006], 6)).mx().c("hair_blond") + (ico(.005, 0).at(.015, .18, .039)).mx().c("black") + tube([(-.01, .167, .039), (0, .163, .041), (.01, .167, .039)], .0018, 4).c("red") + (cone(.014, .022, 5).rz(90).at(.022, .232, 0)).mx().c("red")
    if k == 15:
        co = tube([(math.sin(a) * .035, .1 + a / math.tau * .025, math.cos(a) * .035) for a in np.linspace(0, math.tau * 4, 37)], .004, 4).c("silver")
        return Obj((box(.13, .11, .006).at(0, 0, .062).mz() + box(.006, .11, .13).at(.062, 0, 0).mx() + box(.13, .006, .13)).c("red") + sum(extrude(star(5, .035, .015), .002).at(0, .055, .066).ry(a) for a in range(0, 360, 90)).c("yellow") + rod((.065, .05, 0), (.085, .05, 0), .004, 5).c("silver") + rod((.085, .05, 0), (.085, .08, 0), .004, 5).c("silver") + ico(.009, 0).at(.085, .085, 0).c("yellow")).node("lid", box(.13, .13, .008).at(0, .11, -.068).c("blue"), (0, .11, -.065)).node("clown", co + ico(.035, 1).at(0, .235, 0).c("cream") + ico(.01, 0).at(0, .235, .036).c("red") + (ico(.018, 0).at(.035, .245, 0)).mx().c("orange") + cone(.028, .06, 8).at(0, .262, 0).c("blue") + ico(.01, 0).at(0, .325, 0).c("yellow") + (ico(.005, 0).at(.013, .247, .03)).mx().c("black") + (extrude(ngon(10, .045), .008).rx(90)).at(0, .2, 0).c("yellow"), (0, .1, 0)).anim("pop", {"clown": [(0, (0, 0, 0), (0, -.2, 0)), (.12, (0, 0, 8), (0, .05, 0)), (.3, (0, 0, -8), (0, -.02, 0)), (.5, (0, 0, 5), (0, .01, 0)), (.7, (0, 0, 0), (0, 0, 0))], "lid": [(0, (90, 0, 0)), (.08, (0, 0, 0))]})
    if k == 16:
        return ico(.11, 2).at(0, .11, 0).c("red").cif("blue", lambda x, y, z: y < .075).cif("white", lambda x, y, z: .075 < y < .13)
    if k == 17:
        cs = ("red", "orange", "yellow", "lime", "green", "cyan", "blue", "violet")
        return (beam((-.16, .012, .06), (.16, .012, .03), .012, .012) + beam((-.16, .012, -.06), (.16, .012, -.03), .012, .012)).c("wood_light") + sum(box(.034, .006, .19 - i * .014, .002).at(-.147 + i * .042, .02, 0).c(c) for i, c in enumerate(cs)) + (rod((-.05, .035, .11), (.07, .035, .13), .003, 5).c("wood") + ico(.011, 1).at(.07, .035, .13).c("red"))
    if k == 18:
        return cyl(.035, .006, 12).c("green") + (cyl(.009, .045, 7).at(.011, .006, 0)).mx().c("navy") + cyl(.02, .045, 9, .022).at(0, .05, 0).c("red") + (beam((.018, .092, .0215), (-.012, .055, .021), .005, .003)).mx().c("white") + (cyl(.007, .042, 6).at(.028, .052, 0)).mx().c("red") + ico(.014, 1).at(0, .108, 0).c("skin1") + cyl(.015, .035, 9, .016).at(0, .113, 0).c("black") + box(.004, .07, .004).at(-.03, .06, .012).c("wood_dark") + box(.006, .02, .008).at(-.03, .05, .012).c("wood_dark")
    if k == 19:
        return box(.06, .025, .13, .008).at(0, .012, 0).c("red") + box(.05, .022, .065, .008).at(0, .036, -.005).c("sky") + box(.046, .004, .055).at(0, .058, -.005).c("red") + (wh(.018).at(.032, .018, .042) + wh(.018).at(.032, .018, -.042)).mx().c("black") + (wh(.008, .023).at(.032, .018, .042) + wh(.008, .023).at(.032, .018, -.042)).mx().c("yellow") + (ico(.007, 0).at(.018, .026, .064)).mx().c("yellow")
    if k == 20:
        return Obj(tube([(0, .05, -.1), (0, .045, -.05), (0, .04, .03), (0, .04, .06)], [.008, .02, .026, .022], 9).c("yellow") + (box(.22, .006, .045, .002).at(0, .025, .015) + box(.22, .006, .045, .002).at(0, .085, .015)).c("red") + (rod((.08, .03, .015), (.08, .086, .015), .003, 4)).mx().c("wood") + box(.09, .005, .025).at(0, .052, -.09).c("red") + box(.004, .035, .03).at(0, .055, -.09).c("red") + (wh(.013, .008).at(.035, .013, .03)).mx().c("black") + rod((-.035, .013, .03), (.035, .013, .03), .003, 4).c("silver") + ico(.012, 1).at(0, .075, -.01).c("skin1")).node("prop", box(.08, .009, .003).at(0, .0355, .066).c("wood_dark") + ico(.007, 0).at(0, .04, .067).c("silver"), (0, .04, .066)).anim("fly", {"prop": [(i * .04, (0, 0, 90 * i)) for i in range(5)]})
    if k == 21:
        return lathe([(.018, .02), (.03, .05), (.03, .12), (.018, .165), (0, .19)], 12).c("white") + lathe([(.0245, .14), (.018, .166), (0, .191)], 12).sc(1.02, 1, 1.02).c("red") + (extrude([(0, 0), (.035, -.03), (.035, .015), (0, .05)], .005).at(.025, .035, 0)).rad(4).c("red") + cyl(.01, .004, 10).rx(90).at(0, .11, .029).c("sky") + cone(.013, .03, 7).rx(180).at(0, .022, 0).c("orange")
    if k == 22:
        return cyl(.055, .012, 14, b=.003).c("white") + cyl(.008, .13, 8).c("white") + sum(torus(.04 - i * .0045, .0135, 14, 7).at(0, .026 + i * .024, 0).c(c) for i, c in enumerate(("red", "orange", "yellow", "green", "blue"))) + ico(.012, 1).at(0, .14, 0).c("red")
    if k == 23:
        return sum((ico(.008, 1).c(c) + ico(.0055, 0).c("white")).at(x, .008, z) for c, x, z in (("glass_blue", 0, 0), ("glass_red", .018, .006), ("glass_green", -.013, .013), ("glass_amber", .006, -.018), ("glass_purple", -.02, -.009), ("glass_blue", .022, -.012)))
    if k == 24:
        b = sum((extrude([(0, 0), (.06, 0), (.06, .035)], .003).rz(a).c(c) + extrude([(0, 0), (.06, .035), (.03, .045)], .008).rz(a).c("white")) for a, c in ((0, "red"), (90, "yellow"), (180, "blue"), (270, "green")))
        return Obj(cyl(.004, .28, 6).c("wood_light")).node("wheel", b.at(0, .28, .01) + ico(.008, 0).at(0, .28, .016).c("gold"), (0, .28, .01)).anim("spin", {"wheel": [(i * .25, (0, 0, 90 * i)) for i in range(5)]})
    if k == 25:
        return cyl(.045, .03, 14, .038, b=.003).c("red") + cyl(.036, .012, 14).at(0, .03, 0).c("snow") + (cone(.012, .025, 7).at(0, .04, 0) + cone(.009, .02, 7).at(0, .053, 0)).at(.012, 0, -.004).c("pine") + (box(.016, .012, .014).at(0, .04, 0).c("wood") + gable(.018, .009, .016).at(0, .052, 0).c("red")).at(-.012, 0, .003) + sum(ico(.0014, 0).at(math.sin(i * 2.4) * .024, .055 + i % 5 * .007, math.cos(i * 2.4) * .024) for i in range(14)).c("white") + ico(.04, 2).at(0, .062, 0).c("glass")
    if k == 26:
        return Obj(box(.12, .05, .09, .004).c("wood_dark") + box(.1, .002, .07).at(0, .05, 0).c("red") + rod((.06, .025, 0), (.075, .025, 0), .003, 5).c("gold") + box(.004, .02, .004).at(.075, .018, 0).c("gold")).node("lid", box(.12, .09, .012, .003).at(0, .05, -.05).c("wood_dark") + box(.1, .07, .013).at(0, .06, -.0495).c("ice"), (0, .05, -.045)).node("dancer", cyl(.012, .003, 10).at(0, .052, 0).c("gold") + cone(.016, .014, 10).at(0, .068, 0).c("pink") + rod((0, .055, 0), (0, .07, 0), .002, 4).c("skin1") + cyl(.004, .014, 6).at(0, .08, 0).c("pink") + ico(.005, 1).at(0, .099, 0).c("skin1") + tube([(-.004, .092, 0), (-.01, .105, 0), (0, .112, 0)], .0014, 4).mx().c("skin1"), (0, .05, 0)).anim("play", {"dancer": [(i * .5, (0, 90 * i, 0)) for i in range(5)]})
    if k == 27:
        pts = []
        for a in np.linspace(0, math.tau * 14, 150):
            t = a / (math.tau * 14) * math.pi
            cx, cy = -.07 * math.cos(t), .035 + .08 * math.sin(t)
            r = .032
            nx, ny = -math.cos(t), math.sin(t)
            pts.append((cx + nx * r * math.cos(a), cy + ny * r * math.cos(a), r * math.sin(a)))
        return tube(pts, .0022, 3).c("violet")
    if k == 28:
        return lathe([(.05, 0), (.07, .11), (.075, .11), (.075, .12), (.065, .12), (.046, .006), (0, .006)], 14).c("blue") + tube([(-.07, .115, 0), (-.05, .18, 0), (.05, .18, 0), (.07, .115, 0)], .004, 5).c("yellow") + cyl(.062, .005, 14).at(0, .095, 0).c("sand") + (extrude([(-.025, 0), (.025, 0), (.02, -.05), (0, -.065), (-.02, -.05)], .005).c("red") + cyl(.005, .1, 6).c("red") + box(.035, .009, .009, .002).at(0, .1, 0).c("red")).rx(-90).ry(20).at(.12, .006, .02) + extrude(star(5, .03, .013), .012, .003).rx(90).at(-.11, .006, .05).c("orange")
    if k == 29:
        g = rng(3)
        b = Mesh()
        for l in range(13):
            m = Mesh()
            for i in range(3):
                if (l, i) in ((4, 0), (6, 2), (8, 0), (9, 2), (11, 1)):
                    continue
                m += box(.0245, .0148, .075, .0012).at((i - 1) * .025, 0, float(g.uniform(-.002, .002))).c("wood_light" if (l + i) % 3 else "wheat")
            b += (m if l % 2 else m.ry(90)).at(0, l * .015, 0)
        return b + box(.0245, .0148, .075, .0012).ry(35).at(.08, 0, .02).c("wood_light")
    if k == 30:
        return (cyl(.04, .01, 12) + cyl(.04, .01, 12).at(0, .13, 0) + (cyl(.004, .12, 6).at(.032, .01, 0)).rad(3)).c("wood_dark") + lathe([(.024, .01), (.026, .035), (.004, .07), (.026, .105), (.024, .13)], 12).c("glass") + lathe([(0, .011), (.023, .011), (.02, .025), (0, .04)], 12).c("sand") + lathe([(0, .072), (.004, .072), (.017, .09), (0, .09)], 12).c("sand")
    if k == 31:
        return tube([(0, .09, -.13), (0, .08, -.06), (0, .09, 0), (0, .13, .05), (0, .165, .06)], [.004, .028, .04, .026, .018], 8).c("green") + sect([(.04, .15, .185, .03), (.075, .15, .19, .036), (.11, .152, .175, .03)], .3).c("green") + (cyl(.013, .07, 7, .02).at(.022, 0, -.005)).mx().c("green") + (box(.024, .012, .04, .004).at(.022, 0, .007)).mx().c("lime") + (rod((.02, .11, .045), (.024, .09, .08), .006, 5)).mx().c("green") + (ico(.005, 0).at(.017, .178, .085)).mx().c("black") + sum(cone(.01, .022, 4).at(0, y, z) for y, z in ((.1, -.06), (.12, -.025), (.135, .005), (.165, .035))).c("orange")
    if k == 32:
        return box(.03, .05, .15, .008).at(0, .05, 0).c("lime") + box(.026, .06, .03, .006).rx(-15).at(0, 0, -.045).c("orange") + ico(.035, 1).sc(.8, 1, 1.1).at(0, .125, -.03).c("glass_blue") + cyl(.01, .04, 8).rx(90).at(0, .078, .075).c("orange") + cyl(.012, .015, 8).at(0, .098, -.03).c("orange") + torus(.014, .004, 8, 4).rz(90).at(0, .045, -.015).c("orange") + (box(.032, .008, .04).cen(2, 0, 0, .06)).at(0, .066, .02).c("yellow")
    if k == 33:
        return cyl(.09, .1, 16).c("red") + (torus(.091, .006, 16, 5).at(0, .006, 0) + torus(.091, .006, 16, 5).at(0, .096, 0)).c("yellow") + cyl(.086, .003, 16).at(0, .1, 0).c("white") + sum((beam((0, .012, .091), (.035, .09, .084), .004, .003) + beam((.07, .012, .058), (.035, .09, .084), .004, .003)).ry(a) for a in range(0, 360, 50)).c("white") + (rod((-.05, .112, .03), (.1, .118, .05), .004, 5) + ico(.007, 0).at(-.05, .112, .03) + rod((-.03, .112, -.04), (.11, .118, -.03), .004, 5) + ico(.007, 0).at(-.03, .112, -.04)).c("wood")
    if k == 34:
        cs = ("red", "orange", "yellow", "green", "blue")
        return (box(.012, .2, .02).at(.12, 0, 0).mx() + box(.25, .012, .02).at(0, .19, 0) + box(.25, .012, .06) + sum(cyl(.002, .24, 5).at(0, -.12, 0).rz(90).at(0, .045 + i * .034, 0) for i in range(5))).c("wood_light") + sum(ico(.0125, 1).at(-.1 + j * .024 + (.055 if j > i + 2 else 0), .045 + i * .034, 0).c(c) for i, c in enumerate(cs) for j in range(7))
    return torus(.4, .012, 28, 6).rx(90).at(0, .41, 0).c("hotpink").cif("white", lambda x, y, z: int(math.atan2(y - .41, x) * 28 / math.tau + 28) // 2 % 2 == 0)
