"""Pirates and tropical islands: treasure, cannons, docks, modular ship parts, wrecks, forts, lighthouse, tiki props and pirate gear."""
from font import text
from kit import *

gold = lambda n, r, seed, y=0, h=.1: sum(cyl(.022, .006, 8).rx(float(a)).ry(float(b)).at(math.sin(t) * q, y + h * (1 - q / r) + .004, math.cos(t) * q) for a, b, t, q in zip(rng(seed).uniform(-50, 50, n), rng(seed + 1).uniform(0, 360, n), rng(seed + 2).uniform(0, math.tau, n), rng(seed + 3).uniform(0, r, n))).c("gold")
skull = lambda s=1, c="bone": (ico(.1, 1).sc(.95, .95, 1).at(0, .13, 0).c(c) + box(.1, .07, .1, .015).at(0, .01, .03).c(c) + (ico(.028, 1).sc(1, 1, .5).at(.038, .125, .088)).mx().c("black") + cone(.013, .025, 3).at(0, .075, .09).c("black") + (box(.004, .03, .004).cen(4, .02)).at(0, .012, .08).c("black")).sc(s)
skullflat = lambda s=1: (extrude(ngon(10, .12), .02).at(0, .08, 0).c("white") + box(.12, .09, .02).at(0, -.07, 0).c("white") + (extrude(ngon(7, .035), .024).at(.045, .07, 0)).mx().c("black") + extrude([(-.015, 0), (.015, 0), (0, .035)], .024).at(0, .0, 0).c("black") + (box(.36, .035, .015).rz(28).at(0, -.05, -.004) + box(.36, .035, .015).rz(-28).at(0, -.05, -.004)).c("white")).sc(s)


def plank(w, d, n, y=0, th=.06, c="wood", seed=0):
    g = rng(seed)
    q = w / n
    return sum(box(q * .94, th, d + float(g.uniform(-.06, .02))).at(-w / 2 + q * (i + .5), y, 0).c(c if g.random() > .3 else "plank") for i in range(n))


@model("pirate treasure loot", v={n: dict(k=i) for i, n in enumerate(("chest_big", "chest_closed", "chest_sunken", "pile_small", "pile_big", "pile_mountain", "map", "map_rolled", "coin_doubloon", "coin_stack", "sack_gold", "crown_jewels", "goblet", "idol", "x_mark", "dig_spot", "bottle_message", "pearl_clam", "necklace", "gold_bars_crate"))}, limit=10000)
def treasure(k):
    def chest(c="wood", m="gold", full=True):
        W, H, D = .9, .42, .55
        b = (box(W, .05, D) + box(W, H, .05).at(0, 0, D / 2 - .025).mz() + box(.05, H, D).at(W / 2 - .025, 0, 0).mx()).c(c)
        b += (box(.07, H, .02).at(W / 2 - .03, 0, D / 2 + .008).mx().mz() + box(.02, H, .07).at(W / 2 + .006, 0, 0).mx() + box(W + .02, .05, .02).at(0, H - .05, D / 2 + .005).mz() + box(W + .02, .05, .02).at(0, 0, D / 2 + .005).mz()).c(m)
        R = D / 2
        arc = [(math.cos(a) * R, math.sin(a) * R * .75) for a in np.linspace(0, math.pi, 8)]
        sh = arc + [(x * .88, y * .86) for x, y in arc[::-1]]
        lid = extrude(sh, W).ry(90).c(c) + (extrude(arc, .04).ry(90).at(W / 2 - .02, 0, 0)).mx().c(c) + sum(extrude([(x * 1.04, y * 1.05) for x, y in arc] + [(x * .99, y * .99) for x, y in arc[::-1]], .07).ry(90).at(x, 0, 0) for x in (-W / 2 + .03, 0, W / 2 - .03)).c(m)
        lid = lid.at(0, H, 0) + box(.12, .14, .03, .006).at(0, H - .05, D / 2 + .015).c(m) + box(.02, .045, .035).at(0, H - .02, D / 2 + .016).c("black")
        o = Obj(b + ((box(W - .1, H - .1, D - .1).at(0, .05, 0).c("amber") + gold(90, .24, 3, H - .05, .1).sc(1.6, 1, .95) + gems(6, .2, H)) if full else Mesh()))
        o.node("lid", lid, (0, H, -D / 2)).anim("open", {"lid": [(0, (0, 0, 0)), (.5, (-112, 0, 0)), (.62, (-104, 0, 0))]})
        return o
    def gems(n, r, y):
        g = rng(7)
        return sum(ico(.035, 0).sc(1, .8, 1).at(float(g.uniform(-r, r)) * 1.4, y + .06, float(g.uniform(-r, r))).c(("glass_red", "glass_green", "glass_blue", "glass_purple")[i % 4]) for i in range(n))
    if k == 0:
        return chest()
    if k == 1:
        return chest("wood_dark", "iron", False)
    if k == 2:
        m = chest("moss", "copper", True).all()
        return m.rx(-12).rz(8).at(0, .02, 0) + rock(.35, 2).at(-.6, 0, -.2).c("stone") + ico(.6, 2).sc(1.3, .2, 1).c("sand") + tube(curve([(.5, 0, .3), (.55, .3, .25), (.45, .55, .3), (.55, .8, .28)]), .02, 4).c("leaf")
    pile = lambda r, h, n, s: cone(r, h, 14).jit(.02, s).at(0, .0, 0).c("amber") + sum(cyl(.022, .006, 7).rx(float(a)).ry(float(b)).at(math.sin(t) * q * r, h * (1 - q) + .006, math.cos(t) * q * r) for a, b, t, q in zip(rng(s).uniform(-45, 45, n), rng(s + 1).uniform(0, 360, n), rng(s + 2).uniform(0, math.tau, n), np.sqrt(rng(s + 3).uniform(.01, 1.1, n)))).c("gold")
    if k == 3:
        return pile(.22, .1, 60, 1) + ico(.03, 0).at(.06, .09, .06).c("glass_red") + ico(.03, 0).at(-.1, .06, .08).c("glass_blue")
    if k == 4:
        return pile(.6, .3, 170, 2) + gems(9, .22, .12) + cup("gold").sc(1.1).rz(35).at(.25, .16, .18) + cup("gold").rx(80).at(-.3, .14, .2)
    if k == 5:
        m = pile(1.4, .8, 210, 5) + chest().all().sc(.9).rx(-8).ry(20).at(.1, .45, .25) + chest("wood_dark", "gold", False).all().sc(.7).rz(14).ry(-30).at(-.8, .25, .3)
        return m + sum(ico(.06, 0).sc(1, .8, 1).at(math.sin(i * 2.4) * .8, .37, math.cos(i * 2.4) * .8).c(("glass_red", "glass_green", "glass_blue", "glass_purple")[i % 4]) for i in range(10)) + cup("gold").sc(1.6).rz(-20).at(.7, .35, .5) + skull(1.2).ry(-20).at(-.35, .5, .55)
    if k == 6:
        return paper(.42, .3) + map_marks().at(0, .009, 0)
    if k == 7:
        return cyl(.028, .32, 12).at(0, -.16, 0).rz(90).at(0, .03, 0).c("wheat") + cyl(.022, .33, 10).at(0, -.165, 0).rz(90).at(0, .03, 0).c("cream") + pipe(.031, .02, .03, 12).at(0, -.015, 0).rz(90).at(0, .03, 0).c("red") + (box(.02, .003, .08).ry(20)).at(.02, .012, .05).c("red") + ico(.014, 0).sc(1, 1, .5).at(0, .03, .031).c("red_dark")
    if k == 8:
        return Obj(None).node("coin", cyl(.14, .025, 16, b=.006).rx(90).at(0, .16, -.0125 + .0).c("gold") + skullflat(.55).at(0, .165, .018).c("amber") + torus(.12, .006, 16, 4).rx(90).at(0, .16, .025).c("amber") + torus(.12, .006, 16, 4).rx(90).at(0, .16, 0).c("amber"), (0, .16, 0)).anim("spin", {"coin": [(i * .35, (0, 90 * i, 0)) for i in range(5)]})
    if k == 9:
        g = rng(3)
        return sum(cyl(.06, .015, 12, b=.003).at(float(g.uniform(-.008, .008)) + x, i * .0155, float(g.uniform(-.008, .008)) + z) for x, z, n in ((0, 0, 12), (.13, .02, 7), (.05, .12, 4)) for i in range(n)).c("gold")
    if k == 10:
        return lathe([(.1, 0), (.17, .06), (.18, .16), (.1, .28), (.055, .32), (.09, .38), (.07, .38), (.04, .33), (0, .33)], 11).jit(.006, 1).c("leather") + torus(.06, .012, 10, 4).at(0, .32, 0).c("wood_light") + text("$", .12, .01).at(0, .1, .172).c("gold") + gold(12, .12, 4, 0, .01).at(.17, 0, .12)
    if k == 11:
        return pipe(.13, .118, .07, 14).at(0, .05, 0).c("gold") + (extrude([(-.02, 0), (.02, 0), (0, .09)], .012).at(0, .11, .124)).rad(8).c("gold") + (ico(.014, 0).at(0, .205, .124)).rad(8).c("glass_red") + (ico(.014, 0).at(0, .085, .13)).rad(8, start=22.5).c("glass_blue") + cyl(.2, .05, 14, b=.02).c("purple") + torus(.19, .01, 14, 4).at(0, .025, 0).c("gold")
    if k == 12:
        return cup("gold").sc(1.4)
    if k == 13:
        return box(.18, .06, .18, .01).c("stone") + lathe([(.05, .06), (.08, .1), (.07, .2), (.05, .24)], 9).c("gold") + box(.14, .15, .12, .03).at(0, .23, 0).c("gold") + (ico(.022, 0).at(.035, .32, .06)).mx().c("glass_green") + box(.08, .025, .02).at(0, .255, .06).c("black") + (box(.015, .02, .024).cen(4, .02)).at(0, .258, .061).c("white") + (tube([(.07, .2, 0), (.11, .15, .02), (.05, .12, .07)], .016, 5)).mx().c("gold") + (extrude([(-.02, 0), (.02, 0), (.03, .09), (0, .13), (-.03, .09)], .015).rz(0).at(0, .37, 0) + (extrude([(-.02, 0), (.02, 0), (0, .1)], .015).rz(-30).at(.05, .37, 0)).mx()).c("gold") + (cyl(.02, .02, 8).rz(90).at(.08, .28, 0)).mx().c("amber")
    if k == 14:
        return (box(1.1, .04, .22, .015).ry(45) + box(1.1, .041, .22, .015).ry(-45)).jit(.012, 1).c("red")
    if k == 15:
        return ico(.7, 2).sc(1.1, .28, 1).jit(.03, 1).map(lambda x, y, z: (x, max(0, y - max(0, .22 - (x * x + z * z) * 1.4)), z)).c("sand") + cyl(.35, .012, 12).at(0, .008, 0).c("mud") + (cyl(.018, .8, 6).at(0, .25, 0).c("wood") + extrude([(-.1, .3), (.1, .3), (.09, .08), (0, 0), (-.09, .08)], .015).c("iron") + box(.13, .03, .03).at(0, 1.05, 0).c("wood")).rx(14).rz(-10).at(.55, .1, -.2) + box(.4, .12, .24, .02).rx(8).at(-.02, .0, 0).c("wood") + box(.05, .125, .245, .02).rx(8).cen(2, .28).at(-.02, 0, 0).c("gold")
    if k == 16:
        return tube([(0, 0, -.13), (0, 0, -.125), (0, 0, .02), (0, 0, .06), (0, 0, .12), (0, 0, .13)], [.035, .042, .042, .016, .014, .017], 11).at(0, .042, 0).c("glass_green") + cyl(.012, .04, 8).rx(90).at(0, .042, .12).c("wood_light") + cyl(.018, .13, 9).rx(90).at(0, .035, -.11).c("cream") + pipe(.0195, .015, .015, 9).rx(90).at(0, .035, -.05).c("red")
    if k == 17:
        sh = lambda: dome(.2, 14, 3, .09).map(lambda x, y, z: (x, y * (1 + .22 * math.cos(math.atan2(x, z) * 14)) if y < .08 else y, z)).sc(1.15, 1, 1)
        return Obj(sh().rx(180).at(0, .1, 0).c("lavender") + ico(.12, 1).sc(1.3, .25, 1).at(0, .095, 0).c("pink") + ico(.045, 2).at(0, .15, .03).c("marble").smooth(60)).node("lid", sh().at(0, .1, 0).c("lavender").rx(-38).at(0, .04, -.12), (0, .1, -.19)).anim("snap", {"lid": [(0, (0, 0, 0)), (.12, (38, 0, 0)), (.7, (38, 0, 0)), (1.6, (0, 0, 0))]})
    if k == 18:
        P = curve([(math.sin(a) * .1, .006, math.cos(a) * .13) for a in np.linspace(0, math.tau, 11)[:-1]], 1, True)
        return sum(ico(.0085, 0).at(*p) for p in P).c("gold") + ico(.028, 0).sc(1, .6, 1.3).at(0, .014, .165).c("glass_red") + torus(.024, .005, 10, 4).sc(1, 1, 1.3).at(0, .008, .165).c("gold") + (ico(.013, 0).at(.035, .01, .125)).mx().c("glass_blue")
    ing = extrude([(-.035, 0), (.035, 0), (.024, .035), (-.024, .035)], .15).c("gold")
    return (box(.5, .06, .02).rep(3, 0, .075, 0).at(0, .02, .19).mz() + box(.02, .06, .36).rep(3, 0, .075, 0).at(.24, .02, 0).mx() + box(.5, .02, .38)).c("wood") + (box(.035, .24, .035).at(.225, 0, .17)).mx().mz().c("wood_dark") + sum(ing.at(-.17 + i * .085, .02 + j * .037, -.085 + q * .17) for i in range(5) for j in range(5) for q in range(2))


def cup(c):
    return lathe([(.045, 0), (.045, .01), (.012, .025), (.012, .07), (.035, .09), (.05, .16), (.043, .16), (.03, .1), (0, .095)], 12).c(c) + (ico(.01, 0).at(0, .125, .044)).rad(5).c("glass_red")


def paper(w, d):
    return box(w, .005, d).c("wheat") + (box(w, .012, .012, .004).at(0, 0, d / 2)).mz().c("sand")


def map_marks():
    return (extrude([(-.12, -.05), (-.02, -.08), (.09, -.04), (.13, .05), (.03, .09), (-.08, .06)], .002).rx(-90).c("leaf") + sum(box(.014, .002, .005).ry(-a).at(x, .002, z) for x, z, a in ((-.14, .1, 10), (-.11, .07, 60), (-.09, .035, 50), (-.055, .02, 0), (-.02, .025, -20), (.015, .015, 40), (.035, -.012, 50))).c("red") + (box(.045, .003, .009).ry(45) + box(.045, .003, .009).ry(-45)).at(.06, .002, -.035).c("red") + sum(extrude([(-.012, 0), (.012, 0), (0, .024)], .003).rx(-90).at(x, .002, z) for x, z in ((-.03, -.03), (-.01, -.04), (.0, -.02))).c("wood_dark") + torus(.022, .002, 10, 3).at(-.16, .001, -.1).c("wood_dark") + extrude(star(4, .02, .005), .003).rx(-90).at(-.16, .002, -.1).c("wood_dark"))


@model("pirate ship weapon gear prop", v={n: dict(k=i) for i, n in enumerate(("cannon", "cannon_fort", "cannonballs", "cannonball", "powder_keg", "ship_wheel", "anchor", "telescope", "compass", "flag_jolly", "banner", "hook_hand", "peg_leg", "eyepatch", "hat_captain", "bandana", "rum", "mug_grog", "rope_coil", "net", "hammock", "parrot_perch", "chart_table", "harpoon", "lifeboat", "bell", "lantern_ship", "sextant", "skull_rock", "bones_chained"))}, limit=5000)
def pirate(k):
    barrel_ = lambda c: tube([(0, 0, -.55), (0, 0, -.5), (0, 0, -.2), (0, 0, .5), (0, 0, .55), (0, 0, .62)], [.08, .15, .145, .1, .13, .13], 14).c(c) + sum(torus(r, .014, 14, 4).rx(90).at(0, 0, z) for z, r in ((-.35, .148), (-.05, .14), (.2, .125))).c(c) + ico(.05, 1).at(0, 0, -.6).c(c) + cyl(.085, .01, 12).rx(90).at(0, 0, .612).c("black") + (cyl(.035, .5, 8).at(0, -.25, 0)).rz(90).c(c) + rod((0, .14, -.42), (0, .2, -.44), .008, 4).c("cream")
    if k == 0:
        ca = (extrude([(-.5, .1), (.35, .1), (.35, .4), (.05, .4), (.05, .32), (-.2, .32), (-.2, .24), (-.5, .24)], .09).ry(-90).at(.17, 0, 0)).mx().c("wood_dark") + box(.3, .06, .5).at(0, .1, -.05).c("wood_dark") + (cyl(.09, .07, 12).rz(-90).at(.21, .09, .25) + cyl(.08, .07, 12).rz(-90).at(.21, .08, -.35)).mx().c("wood") + (cyl(.02, .02, 6).rz(-90).at(.28, .09, .25)).mx().c("iron")
        return Obj(ca).node("barrel", barrel_("gunmetal").at(0, .45, .1), (0, .45, .1)).anim("fire", {"barrel": [(0, (0, 0, 0)), (.05, (-6, 0, 0), (0, 0, -.25)), (.6, (0, 0, 0), (0, 0, 0))]})
    if k == 1:
        wh = lambda: pipe(.4, .33, .07, 18).c("wood") + (box(.04, .34, .05).at(0, .03, .035).rx(0)).rx(-90).at(0, .035, 0).rad(8).c("wood") + cyl(.07, .1, 10).at(0, -.015, 0).c("iron") + pipe(.415, .395, .05, 18).at(0, .01, 0).c("iron")
        return Obj((wh().rz(-90).at(.32, .41, .1)).mx() + cyl(.03, .7, 8).at(0, -.35, 0).rz(90).at(0, .41, .1).c("iron") + (beam((.14, .5, .3), (.1, .06, -1.1), .08, .16)).mx().c("wood_dark") + box(.24, .08, .2).at(0, .04, -1.05).c("wood_dark")).node("barrel", barrel_("bronze").sc(1.2).rx(-8).at(0, .62, .15), (0, .6, .1)).anim("fire", {"barrel": [(0, (0, 0, 0)), (.05, (-8, 0, 0), (0, 0, -.12)), (.5, (0, 0, 0), (0, 0, 0))]})
    if k == 2:
        q = lambda n, y: sum(ico(.075, 1).at((i - (n - 1) / 2) * .15, y, (j - (n - 1) / 2) * .15) for i in range(n) for j in range(n))
        return (q(3, .085) + q(2, .19) + q(1, .295)).c("gunmetal").smooth(60) + box(.5, .02, .5).c("wood") + (box(.5, .05, .03).at(0, 0, .24).mz() + box(.03, .05, .5).at(.24, 0, 0).mx()).c("wood_dark")
    if k == 3:
        return ico(.075, 2).at(0, .075, 0).c("gunmetal").smooth(60)
    if k == 4:
        return lathe([(.13, 0), (.17, .12), (.175, .2), (.17, .28), (.13, .4), (0, .4)], 14).c("red_dark") + sum(torus(r, .01, 14, 4).at(0, y, 0) for y, r in ((.05, .15), (.13, .172), (.27, .172), (.35, .15))).c("iron") + skullflat(.6).at(0, .2, .172) + tube([(0, .4, 0), (.02, .47, .02), (.07, .5, 0)], .008, 4).c("cream") + ico(.02, 0).at(.075, .505, 0).c("glow_orange")
    if k == 5:
        wh = torus(.36, .03, 20, 6).rx(90).c("wood") + torus(.36, .012, 20, 4).rx(90).at(0, 0, .03).c("gold") + sum((cyl(.018, .56, 7, .014).at(0, 0, 0) + ico(.028, 1).sc(1, 1.4, 1).at(0, .56, 0)).rz(a) for a in range(0, 360, 45)).c("wood_dark") + cyl(.09, .09, 12).at(0, -.045, 0).rx(90).c("wood_dark") + cyl(.05, .11, 10).at(0, -.055, 0).rx(90).c("gold")
        return Obj(box(.22, .9, .16, .03).at(0, 0, -.18).c("wood_dark") + box(.4, .08, .3, .02).at(0, 0, -.18).c("wood") + cyl(.04, .24, 8).rx(90).at(0, .8, -.2).c("iron")).node("wheel", wh.at(0, .8, 0), (0, .8, 0)).anim("turn", {"wheel": [(0, (0, 0, 0)), (.7, (0, 0, 70)), (1.6, (0, 0, -50)), (2.3, (0, 0, 0))]})
    if k == 6:
        return (cyl(.045, 1.15, 8, .035).at(0, .15, 0) + torus(.1, .025, 12, 5).rx(90).at(0, 1.4, 0) + tube([(-.5, .42, 0), (-.42, .2, 0), (-.22, .06, 0), (0, .04, 0), (.22, .06, 0), (.42, .2, 0), (.5, .42, 0)], [.02, .04, .055, .06, .055, .04, .02], 7) + (extrude([(-.1, -.02), (.1, -.02), (0, .16)], .05).rz(-18).at(.47, .32, 0)).mx()).c("iron") + cyl(.04, .7, 7).at(0, -.35, 0).rz(90).at(0, 1.18, 0).c("wood_dark") + tube(curve([(0, 1.5, 0), (.08, 1.35, .06), (-.06, 1.0, .09), (.09, .7, -.06), (-.05, .4, .08), (.12, .03, .15), (.4, .02, .3)]), .016, 5).c("wood_light")
    if k == 7:
        return (tube([(0, 0, -.2), (0, 0, -.06)], .022, 10).c("brass") + tube([(0, 0, -.07), (0, 0, .07)], .028, 10).c("wood_dark") + tube([(0, 0, .06), (0, 0, .2)], .034, 10).c("brass") + sum(torus(r, .004, 10, 4).rx(90).at(0, 0, z) for z, r in ((-.2, .022), (-.07, .027), (.06, .033), (.2, .034))).c("gold") + cyl(.03, .004, 10).rx(90).at(0, 0, .199).c("glass_blue")).at(0, .036, 0)
    if k == 8:
        return Obj(cyl(.05, .018, 16, b=.004).c("brass") + cyl(.042, .0185, 16).c("cream") + (box(.002, .0005, .006).at(0, .0186, .036)).rad(12).c("black") + (torus(.012, .003, 9, 4).rx(90).at(0, .012, -.06)).c("brass") + text("N", .01, .0006).rx(-90).at(0, .0188, -.022).c("red") + dome(.048, 14, 2, .012).at(0, .018, 0).c("glass") + (cyl(.05, .008, 16, b=.002).c("brass") + cyl(.04, .0085, 16).c("wood_dark")).rx(-70).at(0, .035, -.07)).node("needle", extrude([(-.006, 0), (.006, 0), (0, .03)], .002).rx(-90).at(0, .021, 0).c("red") + extrude([(.006, 0), (-.006, 0), (0, -.03)], .002).rx(-90).at(0, .021, 0).c("navy"), (0, .02, 0)).anim("seek", {"needle": [(0, (0, 0, 0)), (.4, (0, 70, 0)), (.9, (0, -40, 0)), (1.3, (0, 20, 0)), (1.6, (0, -8, 0)), (1.8, (0, 0, 0))]})
    if k in (9, 10):
        fl = lambda: loft([[(x, .45 + .03 * x, .05 * math.sin(x * 7) - .012), (x, .45 + .03 * x, .05 * math.sin(x * 7) + .012), (x, -.45 + .03 * x, .05 * math.sin(x * 7) + .012), (x, -.45 + .03 * x, .05 * math.sin(x * 7) - .012)] for x in np.linspace(0, 1.4, 10)])
        if k == 9:
            return Obj(cyl(.035, 3.0, 8).c("wood") + ico(.06, 1).at(0, 3.02, 0).c("gold")).node("flag", fl().at(.03, 2.5, 0).c("black") + skullflat(1.3).at(.62, 2.52, .045) + skullflat(1.3).ry(180).at(.62, 2.52, -.095), (0, 2.5, 0)).anim("wave", {"flag": [(0, (0, 10, 0)), (.6, (0, -12, 0)), (1.2, (0, 10, 0))]})
        return cyl(.03, 1.3, 7).at(0, -.65, 0).rz(90).at(0, 2.2, 0).c("wood") + (ico(.045, 1).at(.66, 2.2, 0)).mx().c("gold") + extrude([(-.5, 2.2), (-.5, .7), (-.35, .82), (-.2, .62), (0, .8), (.2, .6), (.36, .84), (.5, .66), (.5, 2.2)], .03).c("black") + skullflat(1.7).at(0, 1.6, .02) + (box(.05, 1.45, .035).at(.47, .75, 0)).mx().c("red")
    if k == 11:
        return tube(curve([(0, 0, 0), (0, .06, 0), (.03, .11, 0), (.085, .12, 0), (.11, .075, 0), (.085, .035, 0)], 1), .009, 6).at(0, .1, 0).c("steel") + cyl(.05, .1, 10, .04).c("leather") + torus(.05, .006, 10, 4).at(0, .01, 0).c("gold") + cyl(.02, .02, 8).at(0, .1, 0).c("gold")
    if k == 12:
        return lathe([(.02, 0), (.025, .02), (.03, .28), (.05, .32), (.07, .42), (.06, .42), (.04, .34), (0, .34)], 10).c("wood") + torus(.066, .008, 10, 4).at(0, .39, 0).c("leather_dark") + torus(.028, .006, 8, 4).at(0, .02, 0).c("iron")
    if k == 13:
        return extrude([(-.035, .01), (0, 0), (.035, .01), (.04, .045), (0, .06), (-.04, .045)], .008, .002).at(0, .03, .08).c("black") + torus(.085, .004, 18, 4).rx(8).at(0, .078, 0).c("black")
    if k == 14:
        br = [(math.sin(a) * (.2 + .05 * abs(math.cos(a * 1.5))), math.cos(a) * (.17 + .05 * abs(math.cos(a * 1.5)))) for a in np.linspace(0, math.tau, 19)[:-1]]
        return dome(.11, 12, 4, .13).at(0, .03, 0).c("black") + extrude([(-.25, .03), (.25, .03), (.27, .07), (.12, .17), (0, .22), (-.12, .17), (-.27, .07)], .03, .008).at(0, 0, .11).c("black") + extrude([(-.25, .03), (.25, .03), (.27, .07), (.12, .15), (0, .18), (-.12, .15), (-.27, .07)], .03, .008).at(0, 0, -.1).c("black") + tube([(-.27, .075, .11), (-.12, .175, .11), (0, .225, .11), (.12, .175, .11), (.27, .075, .11)], .01, 5).c("gold") + skullflat(.42).at(0, .1, .13) + tube([(.13, .15, .05), (.2, .3, -.02), (.12, .36, -.1)], [.01, .035, .005], 6).c("red")
    if k == 15:
        return dome(.11, 12, 4, .1).c("red") + torus(.108, .014, 14, 5).at(0, .012, 0).c("red_dark") + ico(.025, 0).at(.03, .02, -.115).c("red_dark") + (cone(.025, .12, 4).rx(150).at(.03, .02, -.13) + cone(.025, .1, 4).rx(165).rz(25).at(.05, .02, -.12)).c("red") + sum(ico(.011, 0).at(math.sin(a) * .09 * c, .03 + .078 * math.sqrt(1 - c * c * .72), math.cos(a) * .09 * c) for a, c in ((0, .95), (1.2, .8), (2.4, .95), (3.7, .8), (5, .95), (.6, .4), (3, .4))).c("white")
    if k == 16:
        return lathe([(.05, 0), (.055, .01), (.055, .13), (.02, .18), (.018, .25), (.023, .25), (.023, .265), (0, .265)], 11).c("glass_amber") + cyl(.014, .03, 7).at(0, .26, 0).c("wood_light") + pipe(.0565, .05, .07, 11).at(0, .04, 0).c("cream") + wrap(text("RUM", .028, .002), .0565).at(0, .06, 0).c("black")
    if k == 17:
        return lathe([(.055, 0), (.06, .01), (.055, .13), (.047, .13), (.047, .02), (0, .02)], 11).c("wood") + (torus(.059, .004, 11, 4).at(0, .03, 0) + torus(.057, .004, 11, 4).at(0, .105, 0)).c("iron") + tube([(.055, .11, 0), (.1, .1, 0), (.1, .04, 0), (.055, .03, 0)], .009, 5).c("wood_dark") + dome(.05, 10, 2, .03).at(0, .12, 0).c("cream")
    if k == 18:
        return sum(torus(.2 - i % 2 * .02, .025, 18, 5).at(0, .025 + i * .042, 0) for i in range(5)).c("wood_light") + sum(torus(.12 - j * .045, .025, 14, 5).at(0, .025, 0) for j in range(2)).c("wood_light") + tube([(.2, .22, 0), (.26, .15, .1), (.3, .025, .2), (.42, .025, .3)], .022, 5).c("wood_light")
    if k == 19:
        g = lambda x, z: .15 + .1 * math.sin(x * 5) * math.cos(z * 4)
        return sum(tube([(x, g(x, z), z) for z in np.linspace(-.5, .5, 8)], .008, 3) for x in np.linspace(-.6, .6, 11)).c("wood_light") + sum(tube([(x, g(x, z), z) for x in np.linspace(-.6, .6, 9)], .008, 3) for z in np.linspace(-.5, .5, 9)).c("wood_light") + sum(ico(.05, 1).at(x, g(x, z), z) for x, z in ((-.6, -.5), (.6, .5), (-.6, .5), (.6, -.5), (0, .5))).c("orange")
    if k == 20:
        z = np.linspace(-1, 1, 9)
        cl = loft([[(-w, .55 + .45 * t * t + .1, t), (0, .55 + .45 * t * t - .06 * (1 - t * t), t), (w, .55 + .45 * t * t + .1, t), (w, .55 + .45 * t * t + .13, t), (0, .58 + .45 * t * t - .06 * (1 - t * t), t), (-w, .55 + .45 * t * t + .13, t)] for t, w in ((a, .06 + .3 * (1 - a * a) ** .5) for a in z)])
        return Obj((cyl(.05, 1.3, 7).at(0, 0, 1.35) + box(.4, .06, .4).at(0, 0, 1.35) + cyl(.05, .1, 7, .06).at(0, 1.25, 1.35)).mz().c("wood_dark")).node("cloth", (cl if cl.volume() > 0 else Mesh(cl.v, cl.f[:, ::-1], cl.col, cl.sm)).c("cream") + (sum(rod((x, 1.08, .98), (0, 1.15, 1.32), .007, 4) for x in (-.05, 0, .05))).mz().c("wood_light") + ico(.12, 1).sc(1.6, .5, .8).at(0, .78, -.62).c("red"), (0, 1.15, 0)).anim("sway", {"cloth": [(0, (0, 0, 7)), (1.1, (0, 0, -7)), (2.2, (0, 0, 7))]})
    if k == 21:
        b = lambda: ico(.07, 1).sc(.9, 1.35, .9).rx(-15).at(0, 1.2, 0).c("red") + ico(.055, 1).at(0, 1.33, .03).c("red") + (extrude([(0, 0), (.035, .02), (.03, .06), (0, .05)], .025).ry(-90).at(0, 1.3, .07).c("cream")) + (ico(.014, 0).at(.045, 1.345, .05)).mx().c("white") + (ico(.007, 0).at(.057, 1.345, .055)).mx().c("black") + tube([(0, 1.13, -.05), (0, .98, -.13), (0, .85, -.15)], [.03, .025, .01], 5).c("blue") + (rod((.025, 1.12, .01), (.025, 1.08, .02), .008, 4)).mx().c("yellow")
        wg = extrude([(0, .06), (.05, .02), (.04, -.1), (0, -.16), (-.03, -.05)], .015).ry(90).at(.066, 1.22, -.01)
        return Obj(cyl(.15, .04, 12).c("wood_dark") + cyl(.02, 1.05, 7).at(0, .03, 0).c("wood") + cyl(.02, .36, 7).at(0, -.18, 0).rz(90).at(0, 1.07, .01).c("wood") + cyl(.03, .04, 8).at(.15, 1.08, .01).c("iron")).node("body", b(), (0, 1.09, .01)).node("wing_l", wg.c("green").ctop("yellow", .9), (.06, 1.28, 0), "body").node("wing_r", wg.flip("x").c("green"), (-.06, 1.28, 0), "body").anim("squawk", {"body": [(0, (0, 0, 0)), (.2, (-12, 0, 0)), (.4, (10, 0, 0)), (.7, (0, 0, 0))], "wing_l": [(0, (0, 0, 0)), (.2, (0, 0, 70)), (.4, (0, 0, 10)), (.55, (0, 0, 55)), (.7, (0, 0, 0))], "wing_r": [(0, (0, 0, 0)), (.2, (0, 0, -70)), (.4, (0, 0, -10)), (.55, (0, 0, -55)), (.7, (0, 0, 0))]})
    if k == 22:
        return box(1.4, .06, .85, .01).at(0, .74, 0).c("wood") + (box(.08, .74, .08).at(.62, 0, .35)).mx().mz().c("wood_dark") + (paper(.42, .3) + map_marks().at(0, .009, 0)).sc(1.7).at(-.2, .8, 0) + treasure(7).ry(30).at(.45, .8, -.2) + pirate(8).all().sc(1.2).at(.4, .8, .18) + pirate(7).ry(70).at(-.35, .82, .32) + (cyl(.02, .1, 8).c("cream") + cone(.008, .03, 5).at(0, .1, 0).c("glow_orange") + cyl(.05, .01, 10).c("brass")).at(.62, .8, .3) + rod((.1, .82, .1), (.16, .98, .02), .004, 4).c("white")
    if k == 23:
        return cyl(.018, 1.8, 7).c("wood") + cone(.035, .2, 4).at(0, 1.9, 0).c("steel") + (extrude([(0, 0), (.06, -.05), (.012, .09)], .012).at(.01, 1.92, 0)).mx().c("steel") + cyl(.012, .15, 6).at(0, 1.78, 0).c("steel") + tube(curve([(.018, .5, 0), (.12, .3, .04), (.05, .1, .1), (.2, .01, .15), (.4, .01, .05)]), .008, 4).c("wood_light") + torus(.022, .008, 8, 4).at(0, .5, 0).c("wood_light")
    if k == 24:
        r = [(z, .62 * max(.06, (1 - abs(z / 1.75) ** 2.4)) ** .7, .1 + .14 * (z / 1.7) ** 2) for z in np.linspace(-1.7, 1.7, 11)]
        o = loft([[(-w, .62 + y * .6, z), (-w * .55, y * 1.1, z), (0, y * .5, z), (w * .55, y * 1.1, z), (w, .62 + y * .6, z), (w * .88, .62 + y * .6, z), (w * .48, y * 1.1 + .06, z), (0, y * .5 + .06, z), (-w * .48, y * 1.1 + .06, z), (-w * .88, .62 + y * .6, z)] for z, w, y in r])
        o = o if o.volume() > 0 else Mesh(o.v, o.f[:, ::-1], o.col, o.sm)
        return o.c("wood") + sum(box(1.05 * q, .04, .24).at(0, .45, z) for z, q in ((-.8, .8), (0, 1), (.8, .8))).c("wood_light") + (tube([(.6, .7, .1), (1.2, .55, .5)], .02, 6).c("wood_light") + box(.12, .02, .4).ry(37).at(1.42, .5, .66).c("wood_light")).mx() + (cyl(.015, .12, 6).at(.6, .62, .1)).mx().c("iron")
    if k == 25:
        return Obj((box(.08, .75, .08).at(.28, 0, 0) + box(.12, .05, .3).at(.28, 0, 0)).mx().c("wood_dark") + box(.7, .08, .1).at(0, .72, 0).c("wood_dark")).node("bell", lathe([(.0, .3), (.04, .3), (.07, .24), (.09, .1), (.14, .02), (.14, 0), (.12, .0), (.07, .1), (0, .22)][::-1], 14).at(0, .38, 0).c("brass") + torus(.04, .01, 8, 4).rx(90).at(0, .7, 0).c("brass") + ico(.03, 1).at(0, .38, 0).c("iron") + rod((0, .36, 0), (0, .22, 0), .008, 4).c("wood_light"), (0, .72, 0)).anim("ring", {"bell": [(0, (0, 0, 0)), (.2, (28, 0, 0)), (.55, (-26, 0, 0)), (.9, (18, 0, 0)), (1.2, (-10, 0, 0)), (1.5, (0, 0, 0))]})
    if k == 26:
        return cyl(.09, .03, 8).c("brass") + cyl(.07, .02, 8).at(0, .03, 0).c("brass") + cyl(.065, .17, 8).at(0, .05, 0).c("glass_amber") + cone(.025, .1, 6).at(0, .06, 0).c("glow_orange") + (rod((.072, .04, 0), (.072, .23, 0), .008, 4)).rad(4).c("brass") + cone(.095, .09, 8).at(0, .22, 0).c("brass") + torus(.035, .007, 10, 4).rx(90).at(0, .335, 0).c("brass")
    if k == 27:
        return (tube([(math.sin(a) * .16, -math.cos(a) * .16 + .18, 0) for a in np.linspace(-.6, .6, 9)], .008, 5)).c("brass") + (rod((0, .2, 0), (.09, .048, 0), .006, 5)).mx().c("brass") + rod((0, .2, 0), (.03, .02, .012), .007, 5).c("gold") + tube([(-.07, .13, .02), (.0, .14, .02)], .013, 8).c("brass") + (box(.035, .03, .004).at(.05, .12, .015)).c("glass_blue") + (box(.025, .03, .004).at(.0, .2, .015)).c("glass_blue") + cyl(.012, .05, 7).rx(90).at(.02, .09, -.055).c("wood_dark")
    if k == 28:
        g = ico(2.0, 2).sc(1, 1.05, 1).jit(.1, 3).at(0, 2.2, 0).map(lambda x, y, z: (x * (1 if y > 1.3 else .72), max(0, y), z * (1 if y > 1.3 else .85)))
        return g.c("stone") + box(1.9, 1.3, 1.2, .3).jit(.06, 1).at(0, .1, .95).c("stone") + (ico(.52, 1).sc(1, 1.1, .5).at(.72, 2.2, 1.62)).mx().c("black") + extrude([(-.25, 0), (.25, 0), (0, .55)], .3).at(0, 1.45, 1.75).c("black") + extrude([(-.55, 0), (.55, 0), (.4, .7), (-.4, .7)], .2).at(0, .05, 1.52).c("black") + (extrude([(-.09, 0), (.09, 0), (.07, .28), (-.07, .28)], .14).cen(4, .24).at(0, .55, 1.62)).c("stone_light") + sum(ico(.35, 1).sc(1.4, .5, 1.2).at(x, y, z) for x, y, z in ((-.7, 3.9, .3), (.6, 4.1, -.2), (1.6, 2.6, -.6))).c("moss") + ico(2.6, 2).sc(1.1, .09, 1.1).c("sand")
    b = lambda a, c, r=.018: rod(a, c, r, 5) + ico(r * 1.6, 0).at(*a) + ico(r * 1.6, 0).at(*c)
    return (skull(1).at(0, .74, .02) + (b((0, .2, 0), (0, .72, 0), .022) + sum(torus(.12 - abs(i - 1) * .012, .011, 10, 4).sc(1, 1, .75).at(0, .42 + i * .08, .02) for i in range(4)) + b((-.09, .2, 0), (.09, .2, 0), .03) + (b((.14, .66, 0), (.32, .85, 0)) + b((.32, .85, 0), (.34, 1.12, 0)) + b((.07, .18, .02), (.12, .1, .35)) + b((.12, .1, .35), (.14, .04, .68)) + b((.0, .67, 0), (.14, .66, 0))).mx()).c("bone")) + (torus(.035, .012, 8, 4).at(.34, 1.1, 0)).mx().c("iron") + (sum(torus(.025, .007, 6, 3).rx(90).ry(90 * (i % 2)).at(.34, 1.16 + i * .04, 0) for i in range(9))).mx().c("iron")


@model("pirate dock harbor island building", v={n: dict(k=i) for i, n in enumerate(("dock_straight", "dock_end", "dock_corner", "dock_ladder", "dock_post", "lighthouse", "fort_wall", "fort_tower", "fort_gate", "watchtower", "hut_beach", "hut_stilts", "tavern_wreck", "shipwreck", "island_small", "island_palm", "tiki_torch", "tiki_totem", "tiki_mask", "tiki_bar", "boardwalk", "jetty_crane", "fish_rack", "barrel_fish", "buoy_red", "coconut", "coconut_drink", "beach_umbrella", "beach_chair", "sandcastle"))}, limit=8000)
def pirate_town(k):
    post = lambda x, z, h=1.3, y=-.3: cyl(.09, h, 7).at(x, y + .3, z).c("wood_dark") + torus(.095, .015, 7, 4).at(x, y + h + .12, z).c("wood_light")
    if k in (0, 1, 2, 3, 4):
        if k == 4:
            return cyl(.11, 1.5, 8).c("wood_dark") + sum(torus(.115, .02, 8, 4).at(0, .9 + i * .035, 0) for i in range(4)).c("wood_light") + cyl(.12, .06, 8).at(0, 1.5, 0).c("wood") + tube(curve([(.11, .95, 0), (.3, .7, .05), (.5, .3, .02), (.7, .02, .1)]), .018, 5).c("wood_light")
        if k == 2:
            return plank(2, 2, 9, .8, .07, seed=4) + box(2, .12, .12).at(0, .68, .8).mz().c("wood_dark") + sum(post(x, z, 1.35) for x, z in ((.9, .9), (-.9, -.9), (.9, -.9), (-.9, .9)))
        b = plank(2, 2, 9, .8, .07, seed=k).ry(90) + (box(.12, .12, 2).at(.8, .68, 0)).mx().c("wood_dark") + sum(post(x, z, 1.15 if k == 0 else 1.35) for x in (.9, -.9) for z in ((0,) if k == 0 else (.85, -.85)))
        if k == 3:
            b += (rod((.25, 0, 1.12), (.25, 1.0, 1.04), .03, 5)).mx().c("wood") + (box(.5, .04, .06).rep(4, 0, .22, 0)).at(0, .1, 1.09).c("wood")
        return b
    if k == 5:
        b = cyl(1.3, 6, 16, .8).c("white")
        b = sum(cyl(1.3 - i * .1, 1.2, 16, 1.2 - i * .1).at(0, .4 + i * 1.2, 0).c("white" if i % 2 else "red") for i in range(5))
        return Obj(cyl(1.7, .4, 16, b=.08).c("stone") + b + cyl(1.05, .15, 16).at(0, 6.4, 0).c("charcoal") + (cyl(.02, .5, 5).at(0, 6.55, .98)).rad(12).c("charcoal") + torus(.98, .025, 16, 4).at(0, 7.05, 0).c("charcoal") + cyl(.55, .9, 10).at(0, 6.55, 0).c("glass") + (box(.05, .9, .05).at(0, 6.55, .55)).rad(6).c("charcoal") + cone(.75, .6, 12).at(0, 7.45, 0).c("red") + ico(.09, 1).at(0, 8.1, 0).c("gold") + extrude([(-.35, 0), (.35, 0), (.35, .9)] + arc2(.35, 0, 180, 7, 0, .9)[1:-1] + [(-.35, .9)], .2).at(0, .4, 1.22).c("wood_dark") + sum((box(.32, .5, .1).c("glass_dark")).at(0, y, r).ry(a) for y, r, a in ((2.6, 1.1, 40), (4.1, .98, 0), (5.2, .9, -40)))).node("lamp", ico(.18, 1).at(0, 7.0, 0).c("glow_yellow") + (cone(.3, .3, 8).rx(-90).at(0, 7.0, .42)).mz().c("glow_yellow"), (0, 7.0, 0)).anim("spin", {"lamp": [(i * 1.0, (0, 90 * i, 0)) for i in range(5)]})
    logs = lambda n, h, x0=0, seed=0: sum((cyl(.12, h + float(rng(seed + i).uniform(-.12, .1)), 7) + cone(.12, .22, 7).at(0, h + .0, 0)).at(x0 + (i - (n - 1) / 2) * .235, 0, 0).c("wood" if i % 3 else "wood_dark") for i in range(n))
    if k == 6:
        return logs(13, 2.6) + (box(3.05, .12, .1).at(0, .8, -.14) + box(3.05, .12, .1).at(0, 1.9, -.14)).c("wood_dark") + plank(3.05, .8, 14, 1.4, .06).at(0, 0, -.55) + (box(.12, 1.4, .12).cen(3, 1.3).at(0, 0, -.85)).c("wood_dark")
    if k == 7:
        return sum(logs(9, 3.4, 0, i).at(0, 0, 1.05).ry(i * 90) for i in range(4)) + plank(2.2, 2.2, 10, 2.5, .08) + hip(2.6, .9, 2.6, .2, 0).at(0, 4.4, 0).c("straw") + (box(.1, 2.0, .1).at(.95, 2.5, .95)).mx().mz().c("wood_dark") + pirate(9).all().sc(.6).at(0, 5.1, 0)
    if k == 8:
        dr = lambda s: logs(6, 2.4, .7 * s, 3) + (box(1.4, .12, .08).at(.7 * s, .5, .14) + box(1.4, .12, .08).at(.7 * s, 1.8, .14)).c("iron")
        return Obj((cyl(.2, 3.6, 9).at(1.65, 0, 0)).mx().c("wood_dark") + cyl(.15, 4.0, 8).at(0, -2, 0).rz(90).at(0, 3.3, 0).c("wood_dark") + skull(3.2).at(0, 3.3, .12) + (pirate_town(16).at(1.65, 0, .5).sc(1)).mx()).node("door_l", dr(1).at(-.0, 0, 0), (1.45, 0, 0)).node("door_r", dr(-1), (-1.45, 0, 0)).anim("open", {"door_l": [(0, (0, 0, 0)), (1.2, (0, 95, 0))], "door_r": [(0, (0, 0, 0)), (1.2, (0, -95, 0))]})
    if k == 9:
        return (rod((1.0, 0, 1.0), (.75, 4, .75), .09, 7)).mx().mz().c("wood") + sum((rod((.95, y, .95), (-.85, y + 1.5, .85), .04, 5) + rod((-.95, y, .95), (.85, y + 1.5, .85), .04, 5)).rad(4) for y in (.4, 2.0)).c("wood_dark") + plank(2.1, 2.1, 9, 4, .08) + (box(2.1, .06, .06).at(0, 4.7, 1.0).rad(4) + (box(.07, .7, .07).cen(5, .5).at(0, 4.05, 1.0)).rad(4) + box(.09, 1.9, .09).at(.95, 4, .95).mx().mz()).c("wood_dark") + hip(2.2, .9, 2.2, .25, 0).at(0, 5.9, 0).c("straw") + (rod((.22, 0, 1.45), (.22, 4.1, 1.05), .03, 5)).mx().c("wood") + sum(box(.44, .04, .05).at(0, .3 + i * .33, 1.42 - i * .033) for i in range(12)).c("wood")
    hut = lambda y: box(2.6, 2.0, 2.2).at(0, y, 0).c("straw") + (cyl(.045, 2.0, 6).cen(12, .23).at(0, y, 1.12)).mz().c("wood_light") + (cyl(.045, 2.0, 6).cen(9, .27).ry(90).at(1.32, y, 0)).mx().c("wood_light") + hip(2.8, 1.5, 2.4, .45, .8).at(0, y + 2.0, 0).c("wheat") + hip(2.8, .5, 2.4, .5, 1.6).at(0, y + 1.88, 0).c("straw") + box(.85, 1.6, .1).at(-.4, y, 1.15).c("wood_dark") + box(.6, .5, .08).at(.75, y + .9, 1.15).c("black") + box(.7, .06, .1).at(.75, y + .85, 1.17).c("wood_dark") + beam((.75, y + 1.42, 1.17), (.75, y + 1.62, 1.6), .7, .04).c("wood")
    if k == 10:
        return hut(.12) + box(3.4, .12, 3.0).c("wood") + pirate(9).all().sc(.5).at(-1.5, .1, 1.3)
    if k == 11:
        return hut(1.4) + plank(3.6, 3.6, 14, 1.3, .1).at(0, 0, .4) + (cyl(.09, 1.4, 7).at(1.6, 0, 1.9) + cyl(.09, 1.4, 7).at(1.6, 0, .3) + cyl(.09, 1.4, 7).at(1.6, 0, -1.2)).mx().c("wood_dark") + sum(box(.9, .06, .2).at(-.4, 1.1 - i * .23, 2.35 + i * .2) for i in range(5)).c("wood") + (box(.05, .6, .05).cen(6, .68).at(0, 1.4, 2.1) + box(3.5, .05, .06).at(0, 2.0, 2.1)).c("wood_dark")
    if k == 12:
        h = hullm(5.2, 1.5, 1.7)
        return h.rx(180).at(0, 3.0, 0).c("wood").cif("wood_dark", lambda x, y, z: int(y * 5) % 3 == 0) + (box(.15, 1.4, .15).at(1.25, 0, 1.9)).mx().mz().c("wood_dark") + box(1.0, 1.35, .12).at(0, 0, 2.0).c("black") + box(2.5, 1.4, .1).at(0, 0, 2.0).c("wood") + (box(.1, 1.4, 4).at(1.25, 0, 0)).mx().c("wood") + box(2.5, 1.4, .1).at(0, 0, -2.0).c("wood") + box(1.6, .45, .08).at(0, 1.7, 2.35).c("wood_light") + text("GROG", .28, .03).at(0, 1.79, 2.39).c("red_dark") + pirate(26).sc(1.4).at(.95, .95, 2.15) + pirate(4).at(-1.0, 0, 2.4)
    if k == 13:
        h = hullm(6, 1.7, 1.9)
        return (h.at(0, 0, 0).c("wood_dark").cif("wood", lambda x, y, z: int(y * 4) % 2 == 0) + rod((0, .3, .6), (.4, 3.4, .9), .11, 8).c("wood") + rod((-.7, 2.4, .8), (1.3, 2.8, .85), .06, 6).c("wood") + extrude([(-.6, 0), (-.5, -1.1), (-.1, -.7), (.1, -1.4), (.5, -.6), (.75, -1.0), (.8, 0)], .03).at(.25, 2.55, .95).c("cream")).rz(-22).rx(6).at(0, -.2, 0).map(lambda x, y, z: (x, max(y, 0), z)) + ico(3.4, 2).sc(1, .09, 1.25).c("sand") + (extrude([(-.5, 0), (.4, 0), (.5, .4), (.1, .7), (-.3, .5)], .4).ry(80).at(-1.2, .55, .9)).c("black") + plank(1.2, .3, 3).rx(20).ry(40).at(2.0, .22, 1.8) + treasure(3).at(1.5, .28, -1.4) + rock(.5, 4).at(2.0, .1, .1).c("stone")
    if k in (14, 15):
        r = 2.4 if k == 14 else 1.8
        m = ico(r, 2).sc(1.15, .22, 1).jit(.05, k).map(lambda x, y, z: (x, max(0, y), z)).c("sand") + cyl(r * 1.35, .02, 24).c("water") + cyl(r * 1.22, .03, 24).c("ice")
        if k == 15:
            return m + palmtree(2.6).at(0, .3, 0)
        return m + ico(1.4, 2).sc(1.1, .3, .9).jit(.04, 1).at(-.2, .33, -.2).c("grass") + palmtree(2.8).at(-.5, .55, -.3) + palmtree(2.2).ry(130).at(.4, .55, -.7) + rock(.4, 1).at(1.4, .35, .5).c("stone") + treasure(1).all().sc(.8).ry(-20).at(.5, .45, 1.0)
    if k == 16:
        return cyl(.05, 1.7, 7, .06).c("wood_light") + sum(torus(.06, .01, 7, 4).at(0, y, 0) for y in (.4, .8, 1.2)).c("wood_dark") + lathe([(.06, 1.65), (.12, 1.95), (.1, 1.95), (0, 1.75)], 9).c("wood_dark") + cone(.09, .35, 7).at(0, 1.88, 0).c("glow_orange") + cone(.05, .22, 6).at(0, 1.9, 0).c("glow_yellow")
    if k in (17, 18):
        def face(c, w=.5, h=.75, mc="black"):
            return box(w, h, w * .9, .05).c(c) + (box(w * .3, h * .16, .06).rz(-12).at(w * .24, h * .6, w * .44)).mx().c("white") + (box(w * .13, h * .12, .07).at(w * .24, h * .6, w * .445)).mx().c("black") + (box(w * .4, h * .07, .1).rz(16).at(w * .24, h * .8, w * .44)).mx().c("wood_dark") + box(w * .2, h * .34, w * .25, .02).at(0, h * .33, w * .5).c(c) + box(w * .7, h * .2, .08).at(0, h * .08, w * .43).c(mc) + (box(w * .1, h * .09, .1).cen(5, w * .13).at(0, h * .185, w * .43) + box(w * .1, h * .08, .1).cen(4, w * .15).at(0, h * .08, w * .43)).c("white")
        if k == 17:
            return face("wood") + face("red_dark").at(0, .75, 0) + face("teal").at(0, 1.5, 0) + (extrude([(0, 0), (.6, .15), (.65, .4), (.35, .35), (0, .45)], .08).at(.22, 1.85, 0)).mx().c("orange") + (extrude([(-.05, 0), (.05, 0), (.07, .4), (0, .55), (-.07, .4)], .04)).cen(5, .11).at(0, 2.25, 0).c("leaf")
        return (face("wood", .4, .7) + sum(extrude([(-.045, 0), (.045, 0), (.06, .28), (0, .4), (-.06, .28)], .03).rz(a).at(-math.sin(math.radians(a)) * .12, .62, 0).c(c) for a, c in ((0, "red"), (28, "yellow"), (-28, "yellow"), (56, "leaf"), (-56, "leaf"))) + (box(.05, .2, .05).at(.24, .2, 0) + torus(.05, .014, 9, 4).rx(90).at(.24, .16, 0)).mx().c("wood_dark"))
    if k == 19:
        return box(2.4, 1.0, .5).at(0, 0, .5).c("straw") + (cyl(.04, 1.0, 6).cen(16, .152)).at(0, 0, .76).c("wood_light") + box(2.7, .08, .75, .02).at(0, 1.0, .52).c("wood") + (cyl(.07, 2.5, 7).at(1.25, 0, .8) + cyl(.07, 2.5, 7).at(1.25, 0, -.8)).mx().c("wood_dark") + hip(2.9, 1.0, 2.0, .35, 1.2).at(0, 2.45, 0).c("wheat") + hip(2.9, .3, 2.0, .4, 2.0).at(0, 2.35, 0).c("straw") + box(2.2, .06, .3).at(0, 1.1, -.75).c("wood") + box(2.2, .06, .3).at(0, 1.55, -.75).c("wood") + sum(pirate(16).c(c).at(-.9 + i * .26, 1.16 + (i % 2) * .45, -.75) for i, c in enumerate(("glass_amber", "glass_green", "glass_blue", "glass_red") * 2)) + pirate_town(26).at(.5, 1.08, .55) + pirate_town(26).at(-.4, 1.08, .6) + (cyl(.18, .06, 10).at(0, .7, 0) + (rod((.12, .7, 0), (.17, 0, 0), .025, 5)).rad(3)).at(-.6, 0, 1.3).c("wood_light") + (cyl(.18, .06, 10).at(0, .7, 0) + (rod((.12, .7, 0), (.17, 0, 0), .025, 5)).rad(3)).at(.5, 0, 1.3).c("wood_light") + box(1.0, .3, .05).at(0, 2.35, 1.35).c("wood") + text("TIKI", .2, .02).at(0, 2.4, 1.38).c("yellow")
    if k == 20:
        return plank(2, 2, 10, .08, .05, seed=9).ry(90) + (box(.12, .08, 2).at(.7, 0, 0)).mx().c("wood_dark")
    if k == 21:
        return box(1.0, .15, 1.0).c("stone") + box(.3, 3.2, .3).at(0, .1, 0).c("wood_dark") + beam((0, 3.1, -.6), (0, 3.6, 2.6), .22, .22).c("wood") + beam((0, 1.6, .1), (0, 3.3, 1.3), .14, .14).c("wood") + pipe(.18, .1, .1, 12).rz(90).at(.05, 3.55, 2.45).c("iron") + rod((0, 3.5, 2.6), (0, 1.5, 2.6), .02, 4).c("wood_light") + tube([(0, 1.5, 2.6), (.05, 1.4, 2.6), (0, 1.32, 2.6), (-.05, 1.38, 2.6)], .018, 5).c("iron") + (box(.55, .5, .55, .02).c("wood") + (box(.57, .05, .57).at(0, .02, 0) + box(.57, .05, .57).at(0, .43, 0)).c("wood_dark")).at(0, .55, 2.6) + (rod((.27, 1.05, 2.87), (0, 1.34, 2.6), .012, 4) + rod((.27, 1.05, 2.33), (0, 1.34, 2.6), .012, 4)).mx().c("wood_light") + cyl(.2, .6, 12).at(0, -.3, 0).rz(90).at(0, 1.2, -.3).c("wood") + (cyl(.02, .5, 5).at(0, -.25, 0)).rx(0).at(.33, 1.2, -.3).c("iron")
    if k == 22:
        fs = lambda: ico(.13, 1).sc(.4, 1.5, .9).c("steel") + extrude([(-.02, 0), (.02, 0), (.08, .1), (-.08, .1)], .012).ry(90).at(0, .15, 0).c("steel") + (ico(.015, 0).at(.045, -.11, .03)).mx().c("black")
        return (rod((.9, 0, .4), (.9, 1.6, -.02), .04, 6) + rod((.9, 0, -.4), (.9, 1.6, .02), .04, 6)).mx().c("wood") + rod((-1.05, 1.52, 0), (1.05, 1.52, 0), .03, 6).c("wood_dark") + sum(fs().at(-.7 + i * .28, 1.18, 0) + rod((-.7 + i * .28, 1.4, 0), (-.7 + i * .28, 1.55, 0), .008, 3).c("cream") for i in range(6))
    if k == 23:
        fs = ico(.09, 1).sc(.45, 1.6, .9).c("steel") + extrude([(-.02, 0), (.02, 0), (.06, .08), (-.06, .08)], .01).ry(90).at(0, .12, 0).c("steel")
        return lathe([(.22, 0), (.29, .2), (.3, .35), (.28, .62), (.25, .62), (.26, .5), (0, .5)], 14).c("wood") + sum(torus(r, .012, 14, 4).at(0, y, 0) for y, r in ((.08, .255), (.22, .294), (.5, .294))).c("iron") + sum(fs.rx(a).rz(b).at(x, .62, z) for a, b, x, z in ((10, 20, -.12, .05), (-15, -12, .08, .1), (5, -25, .13, -.06), (-10, 8, -.04, -.12), (12, 0, 0, .02)))
    if k == 24:
        return Obj(None).node("buoy", lathe([(.1, 0), (.4, .15), (.45, .35), (.4, .5), (.25, .55), (.1, 1.4), (0, 1.4)], 12).c("red").cif("white", lambda x, y, z: .85 < y < 1.12) + (rod((.35, .5, 0), (.09, 1.4, 0), .02, 5)).rad(4).c("white") + ico(.09, 1).at(0, 1.48, 0).c("glow_yellow") + torus(.44, .025, 14, 4).at(0, .32, 0).c("charcoal"), (0, .2, 0)).anim("bob", {"buoy": [(0, (8, 0, 5)), (.9, (-6, 0, -7), (0, .08, 0)), (1.8, (8, 0, 5), (0, 0, 0))]})
    if k == 25:
        return ico(.09, 1).sc(1, 1.1, 1).jit(.004, 1).at(0, .095, 0).c("wood_dark") + (ico(.012, 0).at(0, .165, .055)).rad(3).c("black") + (lathe([(0, 0), (.06, .02), (.09, .09), (.084, .09), (.056, .024), (0, .006)], 12).c("wood_dark") + lathe([(0, .008), (.055, .026), (.083, .092), (.066, .092), (.04, .037), (0, .032)], 12).c("white")).at(.22, 0, .05)
    if k == 26:
        return lathe([(0, 0), (.05, .015), (.08, .08), (.065, .125), (.055, .125), (.065, .08), (0, .07)], 12).c("wood_dark").cif("white", lambda x, y, z: y > .118) + cyl(.055, .01, 12).at(0, .105, 0).c("cream") + rod((.01, .06, 0), (.05, .24, .0), .006, 6).c("red") + rod((-.02, .1, 0), (-.05, .2, 0), .002, 3).c("wood_light") + cone(.06, .03, 8).rz(16).at(-.052, .185, 0).c("hotpink") + cyl(.03, .008, 10).rx(90).rz(0).at(.055, .13, .02).c("orange")
    if k == 27:
        w = [(1.1 * math.sin(a), 1.1 * math.cos(a)) for a in np.linspace(0, math.tau, 11)[:-1]]
        m = Mesh()
        for i in range(10):
            a, b = w[i], w[(i + 1) % 10]
            m += convex([(a[0], 2.0, a[1]), (b[0], 2.0, b[1]), (0, 2.45, 0), (a[0], 1.97, a[1]), (b[0], 1.97, b[1]), (0, 2.41, 0)]).c("red" if i % 2 else "white")
        return m + cyl(.03, 2.42, 7).c("wood_light") + ico(.05, 1).at(0, 2.48, 0).c("wood_light") + ico(.35, 1).sc(1, .25, 1).c("sand")
    if k == 28:
        return (beam((.32, .28, -.35), (.32, .3, .75), .05) + rod((.32, 0, .65), (.32, .29, .65), .03, 5) + rod((.32, 0, -.3), (.32, .29, -.3), .03, 5) + beam((.32, .28, -.35), (.32, .8, -.85), .05)).mx().c("white") + (box(.62, .03, .09).cen(9, 0, 0, .118)).at(0, .3, .18).c("cyan") + sum(box(.62, .03, .09).rx(46).at(0, .35 + i * .085, -.4 - i * .083) for i in range(6)).c("cyan") + box(.4, .08, .16, .03).rx(46).at(0, .75, -.74).c("white")
    tw = lambda h, r: cyl(r, h, 10, r * .85) + (box(.03, .035, .02).at(0, h, r * .74)).rad(6)
    return (box(.5, .2, .5, .01).at(0, 0, 0) + tw(.36, .09).at(.25, 0, .25).mx().mz() + tw(.5, .13).at(0, 0, 0) + (box(.04, .04, .03).cen(5, .08).at(0, .2, .24)).rad(4) + ico(.6, 2).sc(1, .08, 1)).c("sand") + extrude([(-.05, 0), (.05, 0), (.05, .08), (0, .13), (-.05, .08)], .02).at(0, 0, .25).c("wood_dark") + rod((0, .5, 0), (0, .68, 0), .006, 4).c("wood") + extrude([(0, 0), (.1, .03), (0, .06)], .006).at(.005, .61, 0).c("red") + (cyl(.06, .09, 10, .08).c("red") + tube([(-.075, .085, 0), (0, .17, 0), (.075, .085, 0)], .005, 4).c("white")).at(.46, .02, .4)


def palmtree(h=2.6):
    tr = tube([(0, 0, 0), (.08, h * .25, 0), (.2, h * .5, 0), (.38, h * .76, 0), (.6, h, 0)], [.14, .11, .1, .09, .08], 7)
    lf = tube([(0, 0, 0), (0, .28, .45), (0, .22, .95), (0, -.15, 1.4)], [.03, .16, .13, .01], 4).sc(1, .35, 1)
    return tr.c("wood_light") + sum(torus(r, .018, 7, 4).at(x, y * h, 0) for x, y, r in ((.05, .15, .125), (.12, .33, .112), (.22, .53, .1), (.34, .7, .095), (.48, .87, .09))).c("wood") + sum(lf.sc(1, 1 + (i % 2) * .5, .9 + (i % 3) * .1).ry(i * 45).at(.6, h - .02, 0).c("leaf" if i % 2 else "leaf_dark") for i in range(8)) + sum(ico(.08, 1).at(.6 + math.sin(a) * .1, h - .1, math.cos(a) * .1) for a in (0, 2, 4)).c("wood_dark")


def hullm(L, w, h, n=12):
    """Open wooden hull along +Z (bow forward)."""
    R = []
    for t in np.linspace(-1, 1, n):
        q = w * (max(.05, 1 - max(0, t) ** 2.4) ** .8) * (1 - .22 * max(0, -t))
        y1 = h * (1 + .28 * abs(t) ** 2.2)
        y0 = .42 * h * max(0, t) ** 3
        z = t * L / 2
        R.append([(-q, y1, z), (-q * .92, y1 * .5, z), (-q * .35, y0 + .05, z), (0, y0, z), (q * .35, y0 + .05, z), (q * .92, y1 * .5, z), (q, y1, z), (q * .92, y1, z), (q * .84, max(y0, y1 * .5), z), (q * .3, y0 + .14, z), (0, y0 + .12, z), (-q * .3, y0 + .14, z), (-q * .84, max(y0, y1 * .5), z), (-q * .92, y1, z)])
    m = loft(R)
    return m if m.volume() > 0 else Mesh(m.v, m.f[:, ::-1], m.col, m.sm)


@model("pirate ship boat sail", v={n: dict(k=i) for i, n in enumerate(("sloop", "galleon", "galleon_black", "ghost", "royal", "mast", "mast_nest", "hull_small", "gangplank", "deck_hatch", "figurehead", "sail", "crow_nest", "stern_window", "raft_log", "outrigger"))}, limit=16000)
def pirate_ship(k):
    def sq(w, h, y, z, c, emb=None):
        n = 7
        R = [[(-w / 2 * q, y + h * t, z + .28 * math.sin(t * math.pi)), (w / 2 * q, y + h * t, z + .28 * math.sin(t * math.pi)), (w / 2 * q, y + h * t, z + .28 * math.sin(t * math.pi) + .03), (-w / 2 * q, y + h * t, z + .28 * math.sin(t * math.pi) + .03)] for t in np.linspace(0, 1, n) for q in (1 - .14 * t,)]
        m = loft(R)
        m = (m if m.volume() > 0 else Mesh(m.v, m.f[:, ::-1], m.col, m.sm)).c(c)
        if emb is not None:
            m += emb.sc(h * 1.5).at(0, y + h * .52, z + .3)
        return m + cyl(.05, w * 1.08, 7).at(0, -w * .54, 0).rz(90).at(0, y + h, z).c("wood_dark") + cyl(.045, w * 1.08, 7).at(0, -w * .54, 0).rz(90).at(0, y, z).c("wood_dark")
    mast = lambda h, z, r=.1: cyl(r, h, 8, r * .6).at(0, .4, z).c("wood_dark")
    nest = lambda y, z: lathe([(.12, 0), (.32, .08), (.4, .45), (.36, .45), (.28, .12), (0, .1)], 10).at(0, y, z).c("wood")
    def rig(y, z, w):
        s = (rod((w, 2.0, z - .35), (.05, y, z), .012, 3) + rod((w, 2.0, z), (.05, y, z), .012, 3) + rod((w, 2.0, z + .35), (.05, y, z), .012, 3)).c("wood_light")
        q = sum(rod((w + (.05 - w) * t, 2.0 + (y - 2.0) * t, z - .35 * (1 - t)), (w + (.05 - w) * t, 2.0 + (y - 2.0) * t, z + .35 * (1 - t)), .009, 3) for t in np.linspace(.08, .8, 8)).c("wood_light")
        return (s + q).mx()
    if k == 0:
        h = hullm(5, .95, 1.0).c("wood").cif("white", lambda x, y, z: y > .95)
        tri = lambda p, c: extrude(p, .03).ry(-90).c(c)
        return h + box(1.6, .05, 4.0).at(0, .62, -.3).c("plank") + mast(4.2, -.2, .07) + tri([(-.3, 1.15), (-.3, 4.2), (-1.2, 3.2), (-2.35, 1.25)], "cream") + tri([(.0, 4.0), (2.7, 1.35), (.15, 1.2)], "red") + rod((0, 1.1, -.2), (0, 1.2, -2.4), .035, 6).c("wood_dark") + rod((0, 1.25, 2.2), (0, 1.6, 3.2), .05, 6).c("wood_dark") + pirate(9).all().sc(.45).at(0, 4.0, -.2) + box(.05, .8, .4).at(0, .1, -2.6).c("wood_dark") + box(.8, .4, .6).at(0, .66, -1.4).c("wood_dark")
    if k in (1, 2, 3, 4):
        hc, sc, tr = {1: ("wood", "cream", "gold"), 2: ("charcoal", "black", "red_dark"), 3: ("teal", "mint", "glow_cyan"), 4: ("wood_dark", "white", "blue")}[k]
        dk = {1: "wood_dark", 2: "black", 3: "slate", 4: "navy"}[k]
        L, W, H = 9, 1.5, 1.9
        h = hullm(L, W, H, 14).c(hc).cif(dk, lambda x, y, z: y < .55 or 1.1 < y < 1.28)
        d = box(2.5, .06, 6.6).at(0, 1.4, -.4).c("plank") + box(2.1, .9, 1.9).at(0, 1.4, -3.35).c(hc) + box(2.25, .08, 2.1).at(0, 2.3, -3.3).c("plank") + box(1.9, .5, .9).at(0, 1.4, 2.9).c(hc) + box(1.95, .07, 1.0).at(0, 1.9, 2.9).c("plank")
        rl = (box(.05, .3, .05).cen(5, 0, 0, .5).at(1.08, 2.35, -3.3) + box(.07, .06, 2.15).at(1.08, 2.63, -3.3)).mx() + box(2.2, .06, .07).at(0, 2.63, -4.35) + (box(.05, .3, .05).cen(5, .5)).at(0, 2.35, -4.35)
        tr_ = box(2.0, 1.4, .3, .04).at(0, 1.3, -4.4).c(hc) + sum(box(.36, .45, .1).at(x, 1.75, -4.56) for x in (-.6, 0, .6)).c("glow_yellow" if k != 3 else "glow_cyan") + sum(box(.44, .06, .12).at(x, y, -4.56) for x in (-.6, 0, .6) for y in (1.7, 2.18)).c(tr) + (box(.08, 1.4, .34).at(.98, 1.3, -4.4)).mx().c(tr)
        gp = (sum(box(.06, .28, .32).at(1.42 if z > -2 else 1.3, .72, z) for z in (-2.1, -1.2, -.3, .6, 1.5)).c("black") + sum(cyl(.07, .4, 8).rz(-90).at(1.3 if z > -2 else 1.18, .87, z) for z in (-2.1, -1.2, -.3, .6, 1.5)).c("gunmetal")).mx()
        emb = skullflat(1) if k != 4 else (extrude([(-.035, -.16), (.035, -.16), (.035, .16), (-.035, .16)], .02) + extrude([(-.13, .03), (.13, .03), (.13, .1), (-.13, .1)], .02)).c("blue")
        if k == 3:
            emb = emb.cif("glow_cyan", lambda x, y, z: True)
        s = sq(2.9, 1.5, 2.6, .55, sc, emb) + sq(2.3, 1.2, 4.35, .55, sc) + sq(2.4, 1.2, 2.5, 2.7, sc) + sq(1.9, 1.0, 3.9, 2.7, sc) + sq(2.2, 1.2, 3.4, -2.2, sc)
        m = mast(6.0, .4) + mast(5.0, 2.55) + mast(5.0, -2.35) + nest(5.75, .4) + rod((0, 1.9, 4.0), (0, 2.9, 6.2), .08, 7).c("wood_dark") + (extrude([(2.75, 4.7), (5.9, 2.85), (3.6, 2.4)], .03).ry(-90)).c(sc)
        fig = tube([(0, 1.7, 4.4), (0, 2.0, 4.75), (0, 2.3, 4.85)], [.16, .14, .1], 7).c(tr) + (skull(1.3, "bone").at(0, 2.3, 4.85) if k in (1, 2, 3) else ico(.13, 1).at(0, 2.42, 4.9).c("gold"))
        fl = pirate(9).all().sc(.45).at(0, 6.2, .4) if k != 4 else cyl(.02, .9, 5).at(0, 6.3, .4).c("wood") + box(.7, .4, .02).at(.36, 6.7, .4).c("blue")
        return h + d + rl.c(tr) + tr_ + gp + s + m + fig + fl + rig(5.6, .4, 1.4) + rig(4.8, -2.35, 1.1) + pirate(5).all().sc(.7).at(0, 2.36, -2.7) + pirate(26).sc(2).at(0, 2.68, -4.4) + (box(.7, .08, .7).at(0, 1.45, -.8)).c("wood_dark")
    if k in (5, 6):
        m = cyl(.14, 6, 9, .08).c("wood") + (cyl(.06, 3.0, 7).at(0, -1.5, 0).rz(90).at(0, 3.4, .1) + cyl(.05, 2.2, 7).at(0, -1.1, 0).rz(90).at(0, 5.0, .1)).c("wood_dark") + cyl(.22, .2, 9).c("wood_dark")
        return m + (nest(4.2, 0) + (box(.36, .03, .03).rep(14, 0, .28, 0)).at(0, .4, .17).c("wood_light") if k == 6 else (sq(2.8, 1.5, 1.9, .12, "cream")))
    if k == 7:
        return hullm(3.4, .75, .8).c("wood").cif("wood_dark", lambda x, y, z: y > .76) + sum(box(1.1 * q, .05, .25).at(0, .5, z) for z, q in ((-1, .85), (0, 1), (.8, .85))).c("wood_light")
    if k == 8:
        return plank(.7, 3.2, 4, 0, .06).rx(14).at(0, .4, 0) + sum(box(.7, .03, .05).rx(14).at(0, .46 - z * .249, z) for z in np.linspace(-1.4, 1.4, 9)).c("wood_dark")
    if k == 9:
        return box(1.2, .12, 1.2).c("wood_dark") + box(1.0, .13, 1.0).c("black") + (box(.06, .14, 1.0).cen(6, .19) + box(1.0, .145, .06).cen(6, 0, 0, .19)).c("wood")
    if k == 10:
        return tube([(0, 0, -.5), (0, .3, 0), (0, .8, .25), (0, 1.1, .3)], [.22, .26, .2, .12], 9).c("gold") + ico(.16, 1).at(0, 1.32, .33).c("gold") + sum(tube([(0, 1.4, .3), (math.sin(a) * .2, 1.35, .1 + .1 * math.cos(a)), (math.sin(a) * .3, 1.0, -.1)], [.05, .06, .02], 5) for a in (-1.4, -.7, 0, .7, 1.4)).c("amber") + (tube([(.18, .95, .28), (.35, .75, .25), (.25, .5, .3)], .05, 6)).mx().c("gold")
    if k == 11:
        return sq(3, 2, .1, 0, "cream", skullflat(1).c("charcoal"))
    if k == 12:
        return lathe([(.2, 0), (.5, .1), (.62, .8), (.57, .8), (.46, .15), (0, .13)], 12).c("wood") + (torus(.59, .025, 12, 4).at(0, .55, 0) + torus(.63, .025, 12, 4).at(0, .8, 0)).c("wood_dark") + pirate(7).ry(20).rx(-8).at(.35, .84, .3)
    if k == 13:
        return box(3, 2, .2).c("wood") + (box(.12, 2.1, .3).cen(4, .96)).c("gold") + (box(3.1, .12, .32).at(0, 0, 0) + box(3.1, .12, .32).at(0, 1.95, 0) + box(3.1, .1, .3).at(0, .55, 0)).c("gold") + sum(box(.7, 1.1, .22).at(x, .75, 0).c("glow_yellow") + (box(.04, 1.1, .25).at(x, .75, 0) + box(.7, .04, .25).at(x, 1.28, 0)).c("wood_dark") for x in (-.96, 0, .96)) + (pirate(26).sc(1.8).at(1.5, 2.05, 0)).mx()
    if k == 14:
        return sum(tube([(0, 0, -1.3 + (i % 2) * .08), (0, 0, 1.3 - (i % 3) * .06)], .13, 8).at(-.78 + i * .26, .13, 0).c("wood" if i % 2 else "bark") for i in range(7)) + (box(1.85, .06, .1).at(0, .24, .8)).mz().c("wood_dark") + cyl(.05, 2.2, 7).at(0, .2, 0).c("wood") + sq(1.4, 1.1, .9, .06, "cream") + pirate(4).at(.5, .26, -.7) + rod((-.6, .3, -1.6), (-.3, .8, -.5), .025, 5).c("wood_light")
    return hullm(3.6, .32, .5).c("wood") + tube([(0, 0, -1.2), (0, 0, -1.0), (0, 0, 1.0), (0, 0, 1.3)], [.03, .1, .1, .02], 7).at(1.3, .12, 0).c("wood_light") + (tube([(0, .5, 0), (.7, .6, 0), (1.3, .2, 0)], .03, 6).at(0, 0, .6)).mz().c("wood_dark") + cyl(.04, 2.4, 6).at(0, .1, .2).c("wood_dark") + (extrude([(0, .7), (0, 2.5), (-1.3, 2.7), (-.9, 1.4)], .03).ry(-90)).at(0, 0, .2).c("orange")
