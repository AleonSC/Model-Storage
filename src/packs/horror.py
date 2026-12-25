"""Horror and Halloween: haunted houses, asylum and hospital props, creepy dolls, blood, ritual items, graveyard pieces, jack-o-lanterns and candy."""
from font import text
from kit import *


def jack(face, r=.2, lit=True, c="pumpkin"):
    b = sum(ico(r * .72, 1).sc(.62, .92, 1).at(0, r * .72, r * .42).ry(a) for a in range(0, 360, 45)).c(c)
    b += tube([(0, r * 1.25, 0), (r * .08, r * 1.6, 0), (r * .3, r * 1.75, 0)], [r * .15, r * .1, r * .09], 6).c("moss")
    g = "glow_yellow" if lit else "black"
    z = r * 1.02
    f = lambda p: extrude([(x * r, y * r) for x, y in p], r * .3)
    e = {0: [(-.22, 0), (.22, 0), (0, .36)], 1: [(-.28, .2), (.2, 0), (.28, .1), (-.2, .38)][::-1], 2: [(math.cos(t) * .2, .15 + math.sin(t) * .22) for t in np.linspace(0, math.tau, 9)[:-1]], 3: [(-.22, .0), (.22, .0), (.22, .1), (-.22, .1)]}[face]
    m = {0: [(-.55, .3), (-.35, .12), (-.2, .2), (-.1, .06), (.1, .06), (.2, .2), (.35, .12), (.55, .3), (.35, -.12), (.18, -.02), (.05, -.2), (-.12, -.06), (-.35, -.12)], 1: [(-.55, .3), (-.42, .12), (-.28, .26), (-.14, .08), (0, .24), (.14, .08), (.28, .26), (.42, .12), (.55, .3), (.38, -.16), (.2, -.02), (.06, -.2), (-.08, -.04), (-.22, -.2), (-.38, -.12)], 2: [(math.cos(t) * .2, .08 + math.sin(t) * .26) for t in np.linspace(0, math.tau, 9)[:-1]], 3: [(-.5, .28), (-.3, .1), (.3, .1), (.5, .28), (.3, -.08), (-.3, -.08)]}[face]
    if face == 0 or face == 1 or face == 3:
        m = m if sum(m[i][0] * m[(i + 1) % len(m)][1] - m[(i + 1) % len(m)][0] * m[i][1] for i in range(len(m))) > 0 else m[::-1]
    return b + (f(e).ry(24).at(r * .38, r * .85, z * .87)).mx().c(g) + f(m).at(0, r * .48, z * .93).c(g) + extrude([(-r * .09, 0), (r * .09, 0), (0, r * .18)], r * .2).at(0, r * .72, z).c(g)


def splat(r, seed, c="red_dark", y=0):
    g = rng(seed)
    n = 18
    P = [(math.cos(t) * q, math.sin(t) * q) for t, q in zip(np.linspace(0, math.tau, n + 1)[:-1], [r * float(g.uniform(.55, .75)) if i % 2 else r * float(g.uniform(.75, 1.15)) for i in range(n)])]
    return slab(P, .008).at(0, y, 0).c(c) + sum(cyl(float(g.uniform(.03, .09)) * r, .007, 7).at(math.cos(t) * q, y, math.sin(t) * q) for t, q in zip(g.uniform(0, math.tau, 9), g.uniform(1.15, 1.6, 9) * r)).c(c)


@model("horror halloween spooky prop", v={n: dict(k=i) for i, n in enumerate(("jack_classic", "jack_evil", "jack_scream", "jack_grumpy", "jack_unlit", "jack_stack", "candy_bucket", "candy_corn", "lollipop_eye", "cauldron", "cauldron_big", "witch_hat", "broom", "spell_book", "crystal_ball", "ouija", "candle_skull", "candles_melted", "skull_pile", "skull_spike", "skeleton_hanging", "spider_big", "spider_web_wall", "bat", "bat_swarm", "zombie_hand", "coffin_bat", "cross_broken", "crow", "black_cat", "eyeball", "brain_jar", "eye_jar", "hand_jar", "heart", "potion_bubbling", "scarecrow_jack", "ghost_sheet", "bone", "bone_cross", "mummy_wrap", "tombstone_rip", "tombstone_hand", "garland"))}, limit=6500)
def horror(k):
    sk = lambda s=1: (ico(.1, 1).sc(.95, .95, 1).at(0, .13, 0).c("bone") + box(.1, .07, .1, .015).at(0, .01, .03).c("bone") + (ico(.028, 1).sc(1, 1, .5).at(.038, .125, .088)).mx().c("black") + cone(.013, .025, 3).at(0, .075, .09).c("black") + (box(.004, .03, .004).cen(4, .02)).at(0, .012, .08).c("black")).sc(s)
    jar = lambda c, r=.1, h=.24: cyl(r, h, 14).c(c) + cyl(r * 1.05, .035, 14).at(0, h, 0).c("iron") + cyl(r * 1.05, .015, 14).c("wood_dark")
    if k < 4:
        return jack(k)
    if k == 4:
        return jack(0, lit=False)
    if k == 5:
        return jack(1, .24) + jack(3, .18).ry(-15).at(.02, .36, 0) + jack(2, .13).ry(20).at(0, .64, 0)
    if k == 6:
        return lathe([(.09, 0), (.13, .05), (.14, .15), (.125, .2), (.115, .2), (.12, .15), (0, .14)], 14).c("pumpkin") + (extrude([(-.025, 0), (.025, 0), (0, .04)], .02).at(.045, .12, .125)).mx().c("black") + extrude([(-.06, .035), (-.03, .015), (0, .03), (.03, .015), (.06, .035), (.035, -.01), (-.035, -.01)][::-1], .02).at(0, .06, .127).c("black") + tube(curve([(-.125, .19, 0), (-.1, .34, 0), (.1, .34, 0), (.125, .19, 0)]), .006, 4).c("black") + sum(ico(.028, 0).sc(1.3, .8, .8).ry(i * 50).at(math.sin(i * 2.4) * .07, .19 + (i % 3) * .02, math.cos(i * 2.4) * .07).c(("red", "yellow", "purple", "lime", "hotpink", "cyan")[i % 6]) for i in range(11))
    if k == 7:
        return sum((cyl(.03, .025, 8, .021).c("yellow") + cyl(.021, .025, 8, .012).at(0, .025, 0).c("orange") + cyl(.012, .025, 8, .002).at(0, .05, 0).c("white")).rx(a).ry(b).at(x, .02, z) for a, b, x, z in ((80, 0, 0, 0), (85, 130, .06, .06), (82, 250, -.05, .07)))
    if k == 8:
        return cyl(.006, .2, 6).c("white") + ico(.05, 2).at(0, .24, 0).c("white").smooth(60) + cyl(.024, .004, 14).rx(90).at(0, .24, .046).c("green") + cyl(.012, .005, 10).rx(90).at(0, .24, .0475).c("black") + sum(rod((math.sin(a) * .046, .24 + math.cos(a) * .02, .02), (math.sin(a) * .028, .24 + math.cos(a) * .028, .041), .0012, 3) for a in np.linspace(0, math.tau, 8)[:-1]).c("red")
    if k in (9, 10):
        c = lathe([(.1, .06), (.24, .14), (.28, .28), (.24, .42), (.27, .47), (.24, .47), (.21, .42), (0, .4)], 16).c("charcoal") + (cone(.03, .1, 6).rx(180).at(0, .1, .17)).rad(3).c("charcoal") + (torus(.04, .01, 9, 4).rx(90).ry(90).at(.285, .33, 0)).mx().c("iron") + cyl(.21, .01, 14).at(0, .41, 0).c("glow_green") + sum(ico(.02 + .013 * (i % 3), 1).at(math.sin(i * 2.4) * .13, .42 + (i % 3) * .015, math.cos(i * 2.4) * .13) for i in range(8)).c("glow_green")
        if k == 9:
            return c
        return Obj(c.sc(2).at(0, .15, 0) + sum(rod((math.sin(a) * .7, .06, math.cos(a) * .7), (math.sin(a) * .1, .14, math.cos(a) * .1), .07, 6) for a in np.linspace(0, math.tau, 8)[:-1]).c("bark") + sum(cone(.1, .3, 5).at(math.sin(a) * .35, .08, math.cos(a) * .35) for a in np.linspace(.3, math.tau + .3, 8)[:-1]).c("glow_green")).node("ladle", rod((.1, .95, .1), (.42, 1.75, .3), .03, 6).c("wood"), (0, 1.0, 0)).anim("stir", {"ladle": [(i * .5, (0, 90 * i, 0)) for i in range(5)]})
    if k == 11:
        return lathe([(.3, 0), (.3, .008), (.13, .02), (.1, .16), (0, .17)], 16).c("black") + tube([(0, .14, 0), (.01, .28, 0), (.05, .4, -.02), (.12, .46, -.03)], [.1, .06, .032, .004], 10).c("black") + pipe(.128, .1, .04, 16).at(0, .02, 0).c("purple") + box(.05, .05, .015).at(0, .015, .125).c("gold") + box(.03, .03, .02).at(0, .025, .125).c("black")
    if k == 12:
        g = rng(3)
        return tube([(0, .45, 0), (.03, 1.0, 0), (-.01, 1.6, 0)], .016, 6).c("wood") + sum(tube([(0, .48, 0), (math.sin(a) * .07, .3, math.cos(a) * .07), (math.sin(a) * q, 0, math.cos(a) * q)], [.014, .012, .004], 3) for a, q in zip(np.linspace(0, math.tau * 3, 27)[:-1], g.uniform(.05, .14, 26))).c("straw") + (torus(.045, .01, 10, 4).at(0, .43, 0) + torus(.058, .01, 10, 4).at(0, .37, 0)).c("purple")
    if k == 13:
        return box(.26, .02, .34, .005).c("maroon") + box(.24, .05, .32).at(.005, .02, 0).c("cream") + box(.26, .02, .34, .005).at(0, .07, 0).c("maroon") + box(.02, .09, .34, .005).at(-.13, 0, 0).c("maroon") + ico(.035, 1).sc(1, .6, .65).at(.0, .09, 0).c("white") + ico(.017, 1).sc(1, .5, 1).at(0, .108, 0).c("glow_red") + (box(.04, .022, .04).at(.11, .07, .15)).mz().c("gold") + (torus(.06, .006, 12, 4).at(0, .09, 0)).c("gold") + box(.05, .03, .03).at(.13, .03, 0).c("gold")
    if k == 14:
        return lathe([(.1, 0), (.1, .02), (.06, .04), (.05, .06), (.075, .09), (.06, .09), (0, .07)], 12).c("brass") + ico(.12, 2).at(0, .2, 0).c("glass_purple").smooth(60) + tube([(math.sin(a) * a * .012, .13 + a * .012, math.cos(a) * a * .012) for a in np.linspace(.5, 9, 18)], .008, 4).c("glow_pink") + (cone(.012, .04, 4).rx(35).at(0, .085, .07)).rad(6).c("brass")
    if k == 15:
        return box(.5, .015, .34, .004).c("wood_light") + text("ABCDEFGHIJKLM", .032, .002).rx(-90).at(0, .015, -.02).c("black") + text("NOPQRSTUVWXYZ", .032, .002).rx(-90).at(0, .015, .035).c("black") + text("1234567890", .03, .002).rx(-90).at(0, .015, .085).c("black") + text("YES", .035, .002).rx(-90).at(-.17, .015, -.1).c("black") + text("NO", .035, .002).rx(-90).at(.18, .015, -.1).c("black") + text("GOODBYE", .025, .002).rx(-90).at(0, .015, .14).c("black") + (extrude([(0, .075), (.05, .02), (.04, -.04), (-.04, -.04), (-.05, .02)][::-1], .008).rx(-90).at(0, .028, 0).c("cream") + cyl(.02, .01, 12).at(0, .024, -.01).c("glass_dark") + (cyl(.006, .01, 6).at(.03, .015, .025)).mx().c("wood")).ry(18).at(.06, 0, .02)
    if k == 16:
        return sk(1) + cyl(.03, .1, 9).at(0, .21, 0).c("cream") + sum(ico(.013, 0).sc(1, 2.2, 1).at(math.sin(a) * .04, .21 - i * .008, math.cos(a) * .035) for i, a in enumerate(np.linspace(0, math.tau, 7)[:-1])).c("cream") + cone(.011, .045, 6).at(0, .31, 0).c("glow_orange")
    if k == 17:
        cd = lambda h, r: cyl(r, h, 9, r * .92).c("red_dark") + cone(r * .35, r * 1.6, 6).at(0, h, 0).c("glow_orange") + sum(ico(r * .35, 0).sc(1, 2.5, 1).at(math.sin(a) * r, h - r * .9 - (i % 2) * r * .5, math.cos(a) * r) for i, a in enumerate((0, 1.3, 2.5, 4, 5.2))).c("red_dark")
        return cd(.22, .035) + cd(.14, .04).at(.09, 0, .03) + cd(.09, .035).at(.0, 0, .1) + cd(.17, .03).at(-.08, 0, .02) + splat(.13, 3).at(0, 0, .02)
    if k == 18:
        return sk().at(-.13, 0, .06) + sk().ry(25).at(.1, 0, .1) + sk().ry(-50).at(.0, 0, -.12) + sk().ry(-10).at(-.01, .17, .02) + sk(.9).rz(80).ry(30).at(.33, .09, -.02)
    if k == 19:
        return cyl(.035, 1.8, 7).c("wood_dark") + cone(.035, .25, 7).at(0, 1.8, 0).c("wood_dark") + sk(1.3).at(0, 1.6, 0) + splat(.09, 2).sc(1, .5, 1).at(0, 1.6, 0) + (rod((-.18, 1.35, .03), (.18, 1.45, .03), .018, 5)).mx().c("bone") + rock(.15, 1).c("stone")
    if k == 20:
        b = lambda a, c, r=.018: rod(a, c, r, 5) + ico(r * 1.6, 0).at(*a) + ico(r * 1.6, 0).at(*c)
        m = (sk(1).rx(18).at(0, 1.37, .03).c("bone") + (ico(.028, 1).sc(1, 1, .5).at(.038, 1.48, .16)).mx().c("black")) + (b((0, .85, 0), (0, 1.36, 0), .022) + sum(torus(.12 - abs(i - 1) * .012, .011, 10, 4).sc(1, 1, .75).at(0, 1.07 + i * .08, .02) for i in range(4)) + b((-.09, .85, 0), (.09, .85, 0), .03) + (b((0, 1.32, 0), (.15, 1.3, 0)) + b((.15, 1.3, 0), (.19, 1.05, 0)) + b((.19, 1.05, 0), (.2, .8, .02)) + b((.07, .83, 0), (.09, .5, .02)) + b((.09, .5, .02), (.1, .15, 0)) + ico(.04, 0).sc(.8, .5, 1.6).at(.1, .1, .04)).mx()).c("bone")
        return Obj(None).node("body", m + rod((0, 1.62, 0), (0, 2.6, 0), .012, 5).c("wood_light") + torus(.06, .012, 10, 4).at(0, 1.38, .01).c("wood_light"), (0, 2.6, 0)).anim("sway", {"body": [(0, (4, 0, 5)), (1.2, (-3, 25, -5)), (2.4, (4, 0, 5))]})
    if k == 21:
        lg = lambda a: tube([(.1, .2, 0), (.35, .5, 0), (.65, .35, 0), (.8, 0, 0)], [.03, .03, .022, .006], 5).ry(a)
        body = ico(.26, 1).sc(1, .85, 1.25).at(0, .32, -.32).c("black") + ico(.16, 1).sc(1, .8, 1.1).at(0, .25, .05).c("black") + sum(ico(.022, 0).at(x, y, .2) for x, y in ((.04, .31), (-.04, .31), (.09, .29), (-.09, .29), (.03, .26), (-.03, .26))).c("glow_red") + (cone(.025, .1, 5).rx(170).at(.045, .19, .19)).mx().c("bone") + extrude([(-.07, -.1), (.07, -.1), (.02, 0), (.07, .1), (-.07, .1), (-.02, 0)], .02).rx(-90).at(0, .53, -.32).c("red")
        o = Obj(body)
        for i, a in enumerate((-50, -18, 14, 46)):
            o.node(f"leg_l{i}", lg(a).c("black"), (.08, .22, 0)).node(f"leg_r{i}", lg(180 - a).c("black"), (-.08, .22, 0))
        tr = {}
        for i in range(4):
            for s, q in (("l", 1), ("r", -1)):
                p = 1 if (i + (s == "r")) % 2 else -1
                tr[f"leg_{s}{i}"] = [(0, (0, 14 * p, 0)), (.15, (0, 0, 14 * q * (p > 0))), (.3, (0, -14 * p, 0)), (.45, (0, 0, 14 * q * (p < 0))), (.6, (0, 14 * p, 0))]
        return o.anim("walk", tr)
    if k == 22:
        n = 10
        A = [i * math.tau / n for i in range(n)]
        return (sum(rod((0, 1, 0), (math.cos(a) * 1.0, 1 + math.sin(a) * 1.0, 0), .006, 3) for a in A) + sum(rod((math.cos(a) * r, 1 + math.sin(a) * r, 0), (math.cos(a + math.tau / n) * r, 1 + math.sin(a + math.tau / n) * r, 0), .005, 3) for a in A for r in (.15, .3, .46, .62, .8))).c("lightgray") + (ico(.05, 1).sc(1, 1.3, .7).at(.25, .8, .03) + ico(.03, 0).at(.25, .72, .04)).c("black") + sum(tube([(.25, .77, .03), (.25 + math.cos(a) * .08, .79 + math.sin(a) * .06, .07), (.25 + math.cos(a) * .15, .76 + math.sin(a) * .1, .01)], .005, 3) for a in (-.7, -.25, .2, .7, 2.4, 2.9, 3.4, 3.85)).c("black")
    def bat(s=1):
        w = extrude([(0, .05), (.12, .12), (.3, .1), (.44, 0), (.34, -.02), (.3, -.1), (.2, -.04), (.13, -.12), (.07, -.05), (0, -.07)][::-1], .01).c("charcoal")
        return (ico(.06, 1).sc(1, 1.3, .9).c("black") + ico(.045, 1).at(0, .09, .02).c("black") + (cone(.02, .05, 4).at(.025, .11, .02)).mx().c("black") + (ico(.009, 0).at(.018, .1, .058)).mx().c("glow_red") + (cone(.005, .015, 3).rx(180).at(.01, .078, .058)).mx().c("white")).sc(s), w.at(.04, .02, 0).sc(s), w.flip("x").at(-.04, .02, 0).sc(s)
    if k == 23:
        b, l, r = bat(1)
        return Obj(None).node("body", b.at(0, 1, 0), (0, 1, 0)).node("wing_l", l.at(0, 1, 0), (.04, 1.02, 0), "body").node("wing_r", r.at(0, 1, 0), (-.04, 1.02, 0), "body").anim("fly", {"body": [(0, (0, 0, 0), (0, 0, 0)), (.12, (0, 0, 0), (0, .05, 0)), (.24, (0, 0, 0), (0, 0, 0))], "wing_l": [(0, (0, 45, 0)), (.12, (0, -45, 0)), (.24, (0, 45, 0))], "wing_r": [(0, (0, -45, 0)), (.12, (0, 45, 0)), (.24, (0, -45, 0))]})
    if k == 24:
        g = rng(4)
        return sum((sum(bat(float(g.uniform(.6, 1.1))))).ry(float(g.uniform(-60, 60))).rz(float(g.uniform(-25, 25))).at(*(float(g.uniform(-1.2, 1.2)), float(g.uniform(.6, 2.4)), float(g.uniform(-.6, .6)))) for _ in range(11))
    if k == 25:
        return Obj(rock(.2, 3).c("mud") + sum(rock(.07, i).at(math.sin(i * 1.3) * .22, 0, math.cos(i * 1.3) * .22) for i in range(5)).c("mud")).node("hand", cyl(.045, .32, 8, .038).at(0, .05, 0).c("skin_green") + box(.1, .1, .04, .012).at(0, .36, 0).c("skin_green") + sum((tube([(0, 0, 0), (0, .06, .01), (0, .1, .045)], [.013, .012, .007], 5)).rz(-a).at(x, y, 0) for x, y, a in ((-.038, .45, -14), (-.013, .46, -4), (.013, .46, 5), (.038, .45, 14))).c("skin_green") + (tube([(0, 0, 0), (0, .05, .01), (0, .08, .04)], [.014, .012, .006], 5)).rz(-55).at(.045, .39, 0).c("skin_green") + pipe(.055, .04, .09, 8).at(0, .1, 0).c("wood_dark"), (0, .05, 0)).anim("grab", {"hand": [(0, (0, 0, 0), (0, -.35, 0)), (.4, (0, 0, 0), (0, 0, 0)), (.7, (15, 0, 15)), (1.0, (10, 0, -15)), (1.3, (0, 0, 0))]})
    if k == 26:
        cf = [(-.25, 0), (.25, 0), (.4, 1.4), (.25, 1.95), (-.25, 1.95), (-.4, 1.4)]
        return Obj(extrude(cf, .5).at(0, 0, 0).c("black") + extrude([(x * .85, y * .97 + .03) for x, y in cf], .02).at(0, 0, .245).c("maroon")).node("lid", extrude(cf, .06).at(0, 0, .285).c("wood_dark") + extrude([(x * .85, y * .95 + .05) for x, y in cf], .02).at(0, 0, .32).c("black") + (sum(bat(.7))).at(0, 1.2, .34).c("gold"), (-.3, 0, .28)).anim("open", {"lid": [(0, (0, 0, 0)), (1.2, (0, -110, 0))]})
    if k == 27:
        return (box(.14, 1.0, .12, .01) + box(.5, .14, .12, .01).at(.05, .66, 0)).rz(-14).c("stone") + rock(.25, 1).c("moss") + box(.2, .13, .12, .01).rz(20).ry(30).at(-.45, 0, .2).c("stone")
    if k == 28:
        return ico(.09, 1).sc(.8, .9, 1.4).rx(-25).at(0, .16, 0).c("black") + ico(.055, 1).at(0, .26, .09).c("black") + cone(.018, .08, 5).rx(95).at(0, .26, .13).c("charcoal") + (ico(.008, 0).at(.035, .275, .125)).mx().c("glow_yellow") + box(.08, .015, .16).rx(-20).at(0, .1, -.16).c("black") + (extrude([(0, .05), (.09, .02), (.18, -.06), (.05, -.08), (-.06, -.02)][::-1], .02).ry(90).at(.075, .17, -.02)).mx().c("charcoal") + (rod((.03, 0, .02), (.03, .09, 0), .006, 4) + box(.03, .006, .05).at(.03, 0, .03)).mx().c("charcoal")
    if k == 29:
        return sect([(-.18, .16, .3, .1, .08), (-.08, .16, .34, .12, .1), (.05, .16, .4, .12, .1), (.13, .2, .4, .09, .08)], .3).c("black") + (box(.035, .18, .04, .01).at(.04, 0, .09) + box(.035, .18, .04, .01).at(.04, 0, -.13)).mx().c("black") + ico(.075, 1).sc(1, .9, .95).at(0, .43, .16).c("black") + (cone(.028, .06, 4).at(.04, .48, .15)).mx().c("black") + (ico(.015, 1).sc(1, 1.1, .5).at(.03, .44, .225)).mx().c("glow_yellow") + ico(.009, 0).at(0, .415, .235).c("pink") + tube(curve([(0, .3, -.17), (0, .45, -.26), (0, .6, -.2), (0, .68, -.28)]), [.02, .02, .02, .02, .02, .02, .02, .022, .02, .008], 5).c("black")
    if k == 30:
        return ico(.05, 2).at(0, .05, 0).c("white").smooth(60) + (cyl(.022, .003, 14).rx(90).at(0, 0, .046).c("blue") + cyl(.011, .004, 10).rx(90).at(0, 0, .0475).c("black")).rx(-20).at(0, .05, 0) + tube([(0, .045, -.045), (.02, .02, -.09), (0, .008, -.14)], [.013, .009, .004], 5).c("red") + sum(rod((math.sin(a) * .035, .05 + math.cos(a) * .035, -.02), (math.sin(a) * .049, .05 + math.cos(a) * .042, .008), .0015, 3) for a in np.linspace(0, math.tau, 8)[:-1]).c("red")
    if k == 31:
        return jar("glass_green") + (ico(.07, 2).sc(1, .8, 1.15).at(0, .13, 0).jit(.006, 2)).c("pink") + sum(torus(.045, .008, 10, 4, arc=180).rx(90).ry(90).at(x, .14, 0) for x in (-.03, .0, .03)).c("rose") + rod((0, .09, -.03), (0, .02, -.02), .012, 5).c("pink") + text("BRAIN", .025, .003).at(0, .03, .1).c("cream")
    if k == 32:
        return jar("glass", .08, .2) + sum((ico(.024, 1).c("white") + cyl(.01, .003, 9).rx(90).at(0, 0, .022).c(c) + cyl(.005, .004, 7).rx(90).at(0, 0, .0235).c("black")).rx(a).ry(b).at(math.sin(i * 2.1) * .042, .035 + i * .022, math.cos(i * 2.1) * .042) for i, (c, a, b) in enumerate((("blue", 0, 0), ("green", -20, 60), ("wood", 10, -40), ("blue", -30, 20), ("green", 0, -20), ("wood", -60, 0))))
    if k == 33:
        return jar("glass_amber", .09, .26) + (box(.07, .075, .028, .008).at(0, .1, 0) + cyl(.024, .06, 8).at(0, .045, 0) + sum((cyl(.009, .065, 6, .007)).rz(-a).at(x, .17, 0) for x, a in ((-.026, -10), (-.009, -3), (.009, 3), (.026, 10))) + (cyl(.01, .05, 6, .008)).rz(-55).at(.032, .125, 0)).c("skin_gray") + cyl(.012, .003, 6).at(0, .044, 0).c("bone")
    if k == 34:
        return ico(.07, 2).sc(1, 1.15, .85).at(0, .085, 0).map(lambda x, y, z: (x * (.65 + 4 * y if y < .09 else 1.0), y, z)).c("red_dark") + tube([(.015, .14, 0), (.02, .19, 0), (-.03, .21, -.02)], .018, 7).c("red") + tube([(-.025, .13, .01), (-.03, .18, .02)], .013, 6).c("blue") + tube([(.045, .13, .0), (.06, .16, 0)], .011, 6).c("blue") + tube([(.0, .13, .058), (.02, .09, .064), (.0, .05, .055)], .005, 4).c("blue") + splat(.09, 5)
    if k == 35:
        return lathe([(.05, 0), (.09, .04), (.09, .08), (.03, .13), (.025, .2), (.035, .2), (.035, .215), (0, .215)], 12).c("glass_purple") + ico(.075, 1).sc(1, .55, 1).at(0, .05, 0).c("glow_purple") + sum(ico(r, 1).at(x, y, z) for r, x, y, z in ((.014, .01, .23, 0), (.02, -.015, .26, .01), (.012, .02, .29, 0), (.016, 0, .32, -.01), (.01, -.01, .1, .02))).c("glow_purple") + box(.06, .04, .005).at(0, .035, .085).c("cream") + (cyl(.008, .003, 6).rx(90).at(0, .058, .0885)).c("black")
    if k == 36:
        st = lambda a: sum(cone(.012, .2, 3).rx(180).rz(a + i * 9 - 27).rx((i % 3 - 1) * 15) for i in range(7)).c("straw")
        return cyl(.04, 2.0, 7).c("wood_dark") + box(1.5, .06, .06).at(0, 1.42, 0).c("wood_dark") + sect([(-.12, .75, 1.5, .5, .5), (.12, .75, 1.5, .5, .5)], .2).c("black") + (sect([(-.08, 1.34, 1.5, .5), (.08, 1.34, 1.5, .5)], .2).at(.45, 0, 0)).mx().c("black") + (extrude([(-.12, 0), (.12, 0), (.1, -.25), (.03, -.12), (-.02, -.3), (-.08, -.14)][::-1], .1).at(0, .78, 0)).c("black").cen(2, .24) + st(90).at(.72, 1.42, 0) + st(-90).at(-.72, 1.42, 0) + jack(1, .19).at(0, 1.5, 0) + horror(11).sc(.65).at(0, 1.77, -.02) + (box(.06, .06, .02).at(.0, 1.05, .125) + box(.05, .05, .02).at(.12, .9, .125)).c("purple")
    if k == 37:
        m = lathe([(.0, 1.25), (.13, 1.2), (.17, 1.05), (.2, .85), (.26, .5), (.33, .15), (.3, .15), (0, 1.0)][::-1], 14).map(lambda x, y, z: (x * (1 + .12 * math.sin(math.atan2(x, z) * 5) * (y < .6)), y + .05 * math.sin(math.atan2(x, z) * 7) * (y < .3), z * (1 + .12 * math.sin(math.atan2(x, z) * 5) * (y < .6))))
        return Obj(None).node("ghost", m.c("white") + (ico(.035, 1).sc(1, 1.4, .5).at(.06, 1.06, .155)).mx().c("black") + ico(.03, 1).sc(1, 1.6, .5).at(0, .95, .18).c("black") + (tube([(.17, .9, .03), (.35, .85, .1), (.45, .95, .15)], [.06, .055, .03], 6)).mx().c("white"), (0, .7, 0)).anim("float", {"ghost": [(0, (0, -8, 0), (0, 0, 0)), (1, (4, 8, 0), (0, .15, 0)), (2, (0, -8, 0), (0, 0, 0))]})
    bone = lambda L: rod((-L / 2, 0, 0), (L / 2, 0, 0), L * .06, 7).c("bone") + (ico(L * .09, 1).at(L / 2, 0, L * .055)).mx().mz().c("bone")
    if k == 38:
        return bone(.4).at(0, .035, 0)
    if k == 39:
        return bone(.5).ry(40).at(0, .045, 0) + bone(.5).ry(-40).at(0, .1, 0)
    if k == 40:
        return cyl(.06, .07, 12).at(0, -.035, 0).rz(90).at(0, .06, 0).c("cream") + sum(torus(.03 + i * .012, .003, 12, 3).rz(90).at(.036, .06, 0) for i in range(3)).c("sand") + tube(curve([(0, .003, .02), (.02, .004, .15), (-.03, .015, .3), (.03, .004, .45)]), .032, 4).sc(1, .12, 1).c("cream")
    if k in (41, 42):
        st = extrude([(-.3, 0), (.3, 0), (.3, .6)] + arc2(.3, 0, 180, 9, 0, .6)[1:-1] + [(-.3, .6)], .14, .015).c("stone") + text("RIP", .18, .02).at(0, .48, .07).c("charcoal") + box(.75, .1, .3, .02).c("stone_dark")
        g = ico(.7, 2).sc(.6, .16, 1).at(0, 0, .75).map(lambda x, y, z: (x, max(0, y), z)).c("mud")
        return st.rz(3) + g + (sum(cone(.012, .12, 3).at(x, 0, z) for x, z in ((-.35, .1), (.36, .16), (.4, .05), (-.4, .2))).c("leaf") if k == 41 else horror(25).all().at(.05, .03, .7))
    n = 9
    P = [(-1.2 + 2.4 * i / (n - 1), 1 - .3 * (1 - (2 * i / (n - 1) - 1) ** 2), 0) for i in range(n)]
    return tube(P, .008, 4).c("black") + sum((jack(i % 3, .075).at(0, -.14, 0) if i % 2 else sum(bat(.45)).at(0, -.08, 0)).at(*P[i]) for i in range(1, n - 1))


@model("horror asylum hospital abandoned", v={n: dict(k=i) for i, n in enumerate(("wheelchair", "gurney", "iv_stand", "surgery_table", "surgery_lamp", "tool_tray", "saw_bone", "syringe", "scalpel", "straitjacket_rack", "electric_chair", "bathtub_blood", "morgue_drawer", "body_bag", "curtain", "doll", "doll_chair", "music_box", "rocking_chair", "rocking_horse", "mirror_cracked", "tv_static", "phone_old", "radio_old", "typewriter", "crib", "cage_hanging", "meat_hook", "chainsaw", "cleaver", "machete", "axe_bloody", "mask_hockey", "mask_plague", "gas_mask", "blood_pool", "blood_splat", "blood_trail", "handprint", "door_boarded", "window_boarded", "door_metal", "ritual_circle", "noticeboard", "locker_dented", "flashlight", "fuse_box", "valve_pipe", "generator", "note_paper", "key_old", "cassette"))}, limit=5500)
def asylum(k):
    wh = lambda r, t, c="rubber": (pipe(r, r * .86, t, 18).at(0, -t / 2, 0).c(c) + (rod((0, 0, 0), (0, 0, r * .9), r * .02, 3)).rad(12).c("silver") + cyl(r * .1, t * 1.3, 8).at(0, -t * .65, 0).c("steel")).rz(90)
    if k == 0:
        return Obj((rod((.24, .5, -.25), (.24, .95, -.3), .013, 6) + rod((.24, .5, -.25), (.24, .5, .25), .013, 6) + rod((.24, .5, .25), (.24, .12, .42), .013, 6) + rod((.24, .7, -.27), (.24, .7, .15), .013, 6) + rod((.24, .7, .15), (.24, .5, .15), .013, 6) + rod((.24, .95, -.3), (.24, .97, -.42), .013, 6)).mx().c("steel") + (box(.05, .03, .3, .008).at(.24, .71, -.05) + box(.04, .03, .1).at(.24, .955, -.4)).mx().c("black") + box(.46, .04, .46).at(0, .5, 0).c("maroon") + box(.46, .42, .03).rx(-7).at(0, .54, -.27).c("maroon") + (box(.16, .02, .2).at(.13, .1, .45)).mx().c("charcoal") + (wh(.09, .03).at(.22, .09, .28)).mx()).node("wheel_l", wh(.3, .03).at(.29, .3, -.15), (.29, .3, -.15)).node("wheel_r", wh(.3, .03).at(-.29, .3, -.15), (-.29, .3, -.15)).anim("roll", {w: [(i * .4, (90 * i, 0, 0)) for i in range(5)] for w in ("wheel_l", "wheel_r")})
    if k == 1:
        return box(.7, .05, 1.9).at(0, .7, 0).c("steel") + box(.64, .1, 1.8, .03).at(0, .75, 0).c("white") + box(.5, .08, .3, .03).at(0, .85, -.7).c("white") + (rod((.3, .1, .8), (.3, .7, -.6), .018, 5) + rod((.3, .1, -.8), (.3, .7, .6), .018, 5) + rod((.36, .72, -.5), (.36, .95, -.5), .012, 5) + rod((.36, .72, .4), (.36, .95, .4), .012, 5) + rod((.36, .95, -.5), (.36, .95, .4), .012, 5)).mx().c("steel") + (wh(.08, .03).at(.3, .08, .8)).mx().mz() + (box(.7, .012, .07).at(0, .845, .3) + box(.7, .012, .07).at(0, .845, -.3)).c("leather") + splat(.16, 4).sc(1, .6, 1).at(.05, .852, .1)
    if k == 2:
        return (rod((0, .1, 0), (0, .06, .28), .013, 5) + wh(.03, .02).at(0, .03, .28)).rad(5).c("silver") + cyl(.013, 1.75, 7).at(0, .1, 0).c("silver") + tube([(-.15, 1.8, 0), (-.13, 1.85, 0), (.13, 1.85, 0), (.15, 1.8, 0)], .009, 5).c("silver") + box(.12, .2, .04, .015).at(-.14, 1.58, 0).c("glass_red") + tube(curve([(-.14, 1.58, 0), (-.13, 1.2, .05), (.05, 1.0, .1), (.15, .7, .05)]), .005, 4).c("red_dark")
    if k == 3:
        return box(.6, .06, 1.9, .015).at(0, .85, 0).c("steel") + box(.5, .06, 1.85, .02).at(0, .91, 0).c("teal") + cyl(.12, .7, 10).at(0, .15, 0).c("steel") + box(.6, .15, .8, .03).c("lightgray") + (box(.25, .04, .1).rz(-8).at(.42, .9, -.45).c("teal")).mx() + (box(.62, .07, .05).at(0, .915, -.4) + box(.62, .07, .05).at(0, .915, .5)).c("leather_dark") + splat(.2, 7).at(0, .972, .0)
    if k == 4:
        return cyl(.12, .06, 12).at(0, 2.6, 0).c("lightgray") + tube([(0, 2.6, 0), (0, 2.3, 0), (.5, 2.2, 0), (.55, 1.95, 0)], .025, 6).c("silver") + dome(.35, 16, 3, .14).at(.55, 1.85, 0).c("lightgray") + cyl(.33, .01, 16).at(.55, 1.84, 0).c("glass") + (cyl(.075, .015, 10).at(0, 0, .19)).rad(6).at(.55, 1.835, 0).c("glow_white") + cyl(.07, .015, 10).at(.55, 1.835, 0).c("glow_white") + cyl(.015, .12, 6).at(.55, 1.72, 0).c("silver")
    if k == 5:
        return box(.55, .02, .38, .005).at(0, .85, 0).c("silver") + (box(.55, .04, .015).at(0, .85, .19)).mz().c("silver") + (rod((.25, .06, .16), (.25, .85, .16), .012, 5)).mx().mz().c("silver") + box(.5, .015, .34).at(0, .3, 0).c("silver") + (ico(.03, 0).at(.25, .03, .16)).mx().mz().c("rubber") + asylum(8).rx(90).ry(10).at(-.2, .875, 0) + asylum(8).rx(90).ry(-5).at(-.12, .875, 0) + asylum(7).rz(90).ry(80).at(.05, .885, 0) + asylum(6).rx(90).sc(.7).at(.18, .88, .05) + splat(.05, 2).at(-.05, .872, .1)
    if k == 6:
        return box(.3, .1, .004).at(.0, 0, 0).c("steel") + (extrude([(-.008, 0), (.008, 0), (0, -.014)][::-1], .004).cen(19, .0155)).c("steel") + box(.3, .015, .012).at(0, .095, 0).c("silver") + tube([(-.15, .09, 0), (-.24, .1, 0), (-.27, .05, 0), (-.23, .0, 0), (-.15, .01, 0)], .012, 6).c("black") + splat(.03, 1).rx(90).at(.08, .04, .004)
    if k == 7:
        return cyl(.012, .09, 10).c("glass") + cyl(.01, .05, 10).at(0, .002, 0).c("glow_green") + cyl(.003, .05, 5).at(0, .055, 0).c("silver") + cyl(.012, .003, 9).at(0, .104, 0).c("silver") + box(.035, .003, .012).at(0, .088, 0).c("lightgray") + cone(.004, .015, 6).rx(180).at(0, 0, 0).c("lightgray") + cyl(.0009, .05, 4).at(0, -.06, 0).c("silver") + (box(.006, .001, .001).rep(6, 0, .012, 0)).at(0, .015, .0118).c("black")
    if k == 8:
        return box(.008, .1, .004, .001).c("silver") + extrude([(-.004, .1), (.004, .1), (.005, .13), (-.004, .15)], .002).c("steel")
    if k == 9:
        return cyl(.02, 1.75, 7).c("wood_dark") + (rod((0, .1, 0), (0, 0, .25), .018, 5)).rad(4).c("wood_dark") + sect([(-.11, .75, 1.5, .42, .5), (.11, .75, 1.5, .42, .5)], .25).c("cream") + (tube([(.2, 1.42, 0), (.3, 1.15, .08), (.08, 1.0, .18), (-.18, 1.03, .16)], [.075, .07, .065, .055], 7).c("cream")) + (tube([(.2, 1.42, 0), (.3, 1.15, .08), (.08, 1.08, .16), (-.18, 1.12, .12)], [.075, .07, .06, .05], 7).c("cream")).flip("x") + (box(.46, .04, .25).rep(3, 0, .22, 0)).at(0, .8, 0).c("leather") + (box(.05, .05, .02).rep(3, 0, .22, 0)).at(0, .795, .125).c("brass")
    if k == 10:
        return box(.6, .08, .55).at(0, .45, 0).c("wood") + box(.6, 1.0, .08).at(0, .5, -.27).c("wood") + (box(.08, .45, .08).at(.26, 0, .23) + box(.08, .45, .08).at(.26, 0, -.27) + box(.08, .28, .08).at(.27, .5, .2) + box(.1, .06, .55).at(.27, .76, -.02) + box(.12, .05, .06).at(.27, .81, .12)).mx().c("wood_dark") + (torus(.05, .012, 9, 4).rx(90).at(.27, .84, .12)).mx().c("leather") + box(.5, .06, .05).at(0, 1.05, -.2).c("leather") + dome(.12, 12, 3, .1).at(0, 1.38, -.1).c("copper") + tube(curve([(0, 1.48, -.1), (.05, 1.75, -.25), (.3, 1.6, -.4), (.45, .9, -.4), (.5, .3, -.35)]), .015, 5).c("black") + box(.25, .5, .2, .02).at(.55, 0, -.35).c("gray") + ico(.02, 0).at(.5, .42, -.24).c("glow_red") + box(.03, .12, .03).at(.6, .3, -.24).c("red")
    if k == 11:
        r = lambda s, y: [(math.copysign(abs(math.cos(a)) ** .5, math.cos(a)) * .38 * s, y, math.copysign(abs(math.sin(a)) ** .5, math.sin(a)) * .8 * s) for a in np.linspace(0, math.tau, 17)[:-1]][::-1]
        return loft([r(.6, .12), r(.85, .25), r(1, .62), r(1.06, .64), r(1.04, .67), r(.94, .64), r(.8, .5), r(.0001, .5)]).c("cream").cif("red_dark", lambda x, y, z: y < .53 and abs(x) < .3 and abs(z) < .66 and y > .49) + (ico(.07, 1).at(.22, .06, .5)).mx().mz().c("brass") + (cyl(.02, .2, 7).at(.08, .6, -.8) + cyl(.035, .03, 8).at(.08, .78, -.8)).mx().c("brass") + tube([(0, .72, -.8), (0, .8, -.75), (0, .74, -.66)], .02, 6).c("brass") + splat(.18, 6).at(.55, 0, .35) + sum(box(.02, float(h), .02).at(.4, .64 - float(h), z) for h, z in ((.25, .2), (.4, .3), (.18, .38))).c("red_dark") + (box(.07, .18, .025, .01).rx(0).at(.36, .6, -.2)).c("skin_gray")
    if k == 12:
        dr = lambda: box(.72, .72, .06, .01).c("steel") + box(.25, .04, .05).at(0, .32, .05).c("charcoal") + box(.2, .1, .02).at(0, .5, .035).c("white")
        return Obj(box(2.4, 1.7, 2.0).c("lightgray") + sum(dr().at(-.77 + i * .77, .08 + j * .78, 1.02) for i in range(3) for j in range(2) if (i, j) != (1, 0)) + box(.72, .72, .02).at(0, .08, 1.0).c("black")).node("drawer", dr().at(0, .08, 1.02) + box(.6, .04, 1.8).at(0, .16, .1).c("steel") + ico(.5, 2).sc(.5, .22, 1.6).at(0, .26, .1).c("white") + (box(.09, .16, .06, .02).at(.08, .24, .82)).mx().c("skin_gray") + box(.06, .09, .005).at(-.08, .22, .87).c("cream"), (0, .4, 1.0)).anim("open", {"drawer": [(0, (0, 0, 0), (0, 0, 0)), (1.2, (0, 0, 0), (0, 0, 1.6))]})
    if k == 13:
        return tube([(0, .1, -.95), (0, .14, -.75), (0, .19, -.3), (0, .15, .3), (0, .12, .8), (0, .08, .95)], [.1, .19, .26, .22, .17, .1], 9).map(lambda x, y, z: (x, max(0, y * .9), z)).c("charcoal") + tube([(0, .28, -.85), (0, .39, -.35), (0, .32, .3), (0, .25, .8)], .01, 4).c("silver") + (torus(.05, .01, 8, 4).at(.24, .15, -.5) + torus(.05, .01, 8, 4).at(.22, .12, .45)).mx().c("black")
    if k == 14:
        f = [(x, .06 * math.sin(x * 14)) for x in np.linspace(-.9, .9, 34)]
        return (cyl(.018, 1.9, 7).at(.95, .05, 0) + box(.06, .04, .5).at(.95, 0, 0)).mx().c("silver") + rod((-.95, 1.93, 0), (.95, 1.93, 0), .015, 6).c("silver") + extrude([(x, y) for x, y in f] + [(x, y - .012) for x, y in f[::-1]], 1.6).rx(-90).at(0, 1.1, 0).c("mint") + splat(.17, 3).rx(90).at(.3, .9, .07)
    def doll():
        return ico(.075, 2).sc(1, 1.05, .95).at(0, .37, 0).c("skin1") + (ico(.018, 1).sc(1, 1, .5).at(.03, .375, .066)).mx().c("black") + (ico(.006, 0).at(.03, .378, .076)).mx().c("glow_red") + tube([(-.02, .335, .066), (0, .33, .07), (.02, .335, .066)], .004, 4).c("red_dark") + rod((.02, .42, .06), (.045, .345, .062), .0025, 3).c("charcoal") + dome(.082, 12, 3, .062).rx(-14).at(0, .395, -.012).c("hair_black") + (tube([(.075, .39, 0), (.1, .33, .01), (.09, .25, .02)], [.025, .025, .01], 5)).mx().c("hair_black") + lathe([(.11, .1), (.05, .26), (.035, .3), (0, .3)], 10).c("cream") + pipe(.112, .09, .02, 10).at(0, .1, 0).c("red_dark") + (tube([(.04, .28, 0), (.09, .22, .02), (.1, .15, .05)], .017, 5)).mx().c("skin1") + (rod((.035, .13, .02), (.04, .09, .16), .02, 6) + ico(.025, 0).at(.04, .1, .18)).mx().c("skin1")
    if k == 15:
        return doll().at(0, -.07, 0)
    if k == 16:
        return (box(.03, .28, .03).at(.13, 0, .12) + box(.03, .6, .03).at(.13, 0, -.13)).mx().c("wood_dark") + box(.3, .03, .3).at(0, .28, 0).c("wood") + (box(.26, .05, .02).rep(2, 0, .13, 0)).at(0, .4, -.13).c("wood") + doll().sc(.95).at(0, .22, -.03)
    if k == 17:
        return Obj(box(.2, .1, .15, .008).c("maroon") + box(.17, .01, .12).at(0, .1, 0).c("gold") + (rod((.1, .05, 0), (.13, .05, 0), .005, 4) + rod((.13, .05, 0), (.13, .09, 0), .005, 4) + ico(.01, 0).at(.13, .095, 0)).c("brass") + box(.2, .015, .15, .004).rx(-100).at(0, .11, -.07).c("maroon") + (box(.012, .012, .012).at(.09, 0, .065)).mx().mz().c("gold")).node("dancer", cone(.025, .035, 9).rx(180).at(0, .17, 0).at(0, .0, 0).c("pink") + cyl(.004, .035, 5).at(0, .11, 0).c("skin1") + cyl(.009, .035, 7).at(0, .165, 0).c("pink") + ico(.012, 1).at(0, .215, 0).c("skin1") + ico(.007, 0).at(0, .229, 0).c("hair_brown") + (tube([(.008, .195, 0), (.022, .215, 0), (.004, .245, 0)], .003, 4)).mx().c("skin1"), (0, .11, 0)).anim("turn", {"dancer": [(i * .6, (0, 90 * i, 0)) for i in range(5)]})
    if k == 18:
        rk = [(math.sin(a) * 1.0, 1.0 - math.cos(a) * 1.0) for a in np.linspace(-.42, .42, 9)]
        return Obj(None).node("chair", (tube([(.24, y + .02, z) for z, y in rk], .02, 6) + rod((.22, .06, .2), (.21, .42, .2), .018, 6) + rod((.22, .06, -.2), (.2, 1.05, -.32), .02, 6) + rod((.21, .42, .2), (.21, .62, .18), .016, 6) + box(.05, .025, .42).at(.21, .62, -.02)).mx().c("wood_dark") + box(.46, .03, .44).at(0, .42, 0).c("wood") + (rod((0, .45, -.21), (0, 1.0, -.31), .01, 5)).cen(6, .07).c("wood_dark") + box(.46, .1, .025).rx(-10).at(0, .97, -.31).c("wood_dark"), (0, .3, 0)).anim("rock", {"chair": [(0, (9, 0, 0)), (.8, (-9, 0, 0)), (1.6, (9, 0, 0))]})
    if k == 19:
        rk = [(math.sin(a) * .9, .9 - math.cos(a) * .9) for a in np.linspace(-.5, .5, 9)]
        return Obj(None).node("horse", (tube([(.13, y + .02, z) for z, y in rk], .02, 6) + rod((.12, .07, .27), (.07, .4, .18), .025, 6) + rod((.12, .07, -.27), (.07, .4, -.18), .025, 6)).mx().c("red_dark") + tube([(0, .45, -.28), (0, .47, -.15), (0, .47, .15), (0, .5, .25)], [.07, .12, .12, .09], 9).c("cream") + tube([(0, .5, .2), (0, .72, .32), (0, .8, .34)], [.09, .07, .06], 8).c("cream") + tube([(0, .8, .3), (0, .76, .45), (0, .73, .5)], [.06, .045, .035], 7).c("cream") + (cone(.02, .06, 4).at(.03, .85, .3)).mx().c("cream") + (ico(.015, 0).at(.05, .8, .38)).mx().c("black") + sum(box(.03, .09, .05).at(0, .6 + i * .07, .16 + i * .035) for i in range(4)).c("hair_black") + tube([(0, .52, -.27), (0, .42, -.4), (0, .28, -.42)], [.04, .035, .01], 5).c("hair_black") + box(.2, .05, .2, .02).at(0, .57, -.02).c("maroon") + (rod((0, .78, .3), (.12, .78, .3), .014, 6)).mx().c("wood"), (0, .4, 0)).anim("rock", {"horse": [(0, (11, 0, 0)), (.6, (-11, 0, 0)), (1.2, (11, 0, 0))]})
    if k == 20:
        ov = lambda s: [(math.cos(a) * .35 * s, .95 + math.sin(a) * .65 * s) for a in np.linspace(0, math.tau, 21)[:-1]]
        return extrude(ov(1), .05, .01).c("wood_dark") + extrude(ov(.88), .055).c("ice") + sum(rod((.05, 1.05, .029), (.05 + math.cos(a) * r, 1.05 + math.sin(a) * r * 1.5, .029), .003, 3) for a, r in ((.3, .25), (1.2, .3), (2.1, .3), (2.9, .33), (3.8, .3), (4.6, .35), (5.5, .27))).c("charcoal") + sum(rod((.05 + math.cos(a) * .12, 1.05 + math.sin(a) * .17, .029), (.05 + math.cos(b) * .12, 1.05 + math.sin(b) * .17, .029), .002, 3) for a, b in ((.3, 1.2), (1.2, 2.1), (2.9, 3.8), (4.6, 5.5))).c("charcoal") + (box(.05, .05, .5).at(.28, 0, 0) + box(.05, .95, .05).at(.34, 0, 0)).mx().c("wood_dark") + ico(.05, 1).at(0, 1.64, 0).c("gold") + splat(.05, 1).rx(90).at(-.12, .72, .028)
    if k == 21:
        g = rng(2)
        return box(.6, .5, .45, .03).at(0, .1, 0).c("wood_dark") + box(.4, .36, .02, .005).at(-.06, .17, .225).c("black") + sum(box(.037, .037, .012).at(-.06 - .16 + i * .04, .185 + j * .042, .235).c(("white", "lightgray", "gray", "charcoal", "glow_white")[int(g.integers(5))]) for i in range(9) for j in range(8)) + (cyl(.025, .03, 9).rx(90).at(.23, .48, .22) + cyl(.025, .03, 9).rx(90).at(.23, .38, .22)).c("silver") + (box(.07, .008, .02).rep(4, 0, .025, 0)).at(.23, .2, .22).c("black") + (rod((0, .6, 0), (.25, .95, 0), .006, 4)).mx().c("silver") + (rod((.2, .12, .12), (.26, 0, .16), .018, 5)).mx().mz().c("wood")
    if k == 22:
        return lathe([(.11, 0), (.1, .04), (.06, .09), (.045, .11), (0, .11)], 12).c("black") + cyl(.055, .02, 14).rx(65).at(0, .055, .075).c("cream") + (cyl(.009, .023, 7).at(0, 0, .037)).rad(10).rx(65).at(0, .055, .075).c("black") + tube([(-.12, .15, 0), (-.09, .17, 0), (.09, .17, 0), (.12, .15, 0)], .016, 7).c("black") + (cyl(.035, .03, 10, .03).at(.12, .12, 0)).mx().c("black") + (box(.02, .05, .02).at(.05, .1, 0)).mx().c("brass") + tube(curve([(.1, .02, 0), (.2, .01, .05), (.22, .01, .15), (.12, .01, .22)]), .005, 4).c("wood")
    if k == 23:
        return extrude([(-.2, 0), (.2, 0), (.2, .22)] + arc2(.2, 0, 180, 9, 0, .22)[1:-1] + [(-.2, .22)], .2, .01).c("wood") + cyl(.13, .01, 16).rx(90).at(0, .25, .1).c("straw") + sum(box(.015, .26, .015).at(x, .12, .108) for x in (-.08, 0, .08)).c("wood_dark") + box(.22, .05, .01).at(0, .06, .1).c("glow_yellow") + (cyl(.022, .025, 9).rx(90).at(.15, .06, .1)).mx().c("brass")
    if k == 24:
        return box(.34, .07, .3, .01).c("charcoal") + wedge(.34, .06, .14).at(0, .04, .1).c("charcoal") + sum(cyl(.011, .014, 7).at(-.13 + i * .029 + j * .008, .06 + (3 - j) * .014, .15 - (3 - j) * .032).c("cream") for i in range(10) for j in range(4)) + box(.16, .012, .02).at(0, .058, .175).c("cream") + cyl(.025, .4, 10).at(0, -.2, 0).rz(90).at(0, .13, -.08).c("black") + (cyl(.03, .02, 9).rz(-90).at(.2, .13, -.08)).mx().c("silver") + box(.22, .2, .003).rx(-12).at(0, .13, -.09).c("cream") + (box(.16, .004, .004).rep(4, 0, .022, -.005)).at(0, .22, -.105).c("black")
    if k == 25:
        return (box(.04, .9, .04).at(.55, 0, .3)).mx().mz().c("white") + (box(1.1, .04, .04).at(0, .85, .3) + box(1.1, .04, .04).at(0, .25, .3) + cyl(.012, .58, 5).cen(11, .1).at(0, .28, .3)).mz().c("white") + (box(.04, .04, .6).at(.55, .85, 0) + box(.04, .04, .6).at(.55, .25, 0) + cyl(.012, .58, 5).cen(5, 0, 0, .1).at(.55, .28, 0)).mx().c("white") + box(1.05, .1, .56, .03).at(0, .28, 0).c("cream") + splat(.12, 3).at(.1, .381, .02) + rod((.55, .9, 0), (.55, 1.4, 0), .012, 5).c("white") + rod((.55, 1.4, 0), (0, 1.45, 0), .012, 5).c("white") + (rod((0, 1.45, 0), (0, 1.3, .15), .003, 3) + ico(.03, 0).at(0, 1.28, .15)).rad(4).c("rose")
    if k == 26:
        return Obj(None).node("cage", (cyl(.35, .04, 14) + pipe(.355, .325, .03, 14).at(0, .6, 0) + (cyl(.013, .95, 5).at(0, .03, .335)).rad(14) + (tube([(0, .97, .335), (0, 1.15, .22), (0, 1.22, 0)], .013, 4)).rad(14) + pipe(.355, .325, .03, 14).at(0, .96, 0) + torus(.05, .012, 9, 4).rx(90).at(0, 1.27, 0)).c("iron") + sum(torus(.03, .008, 7, 3).rx(90).ry(90 * (i % 2)).at(0, 1.35 + i * .045, 0) for i in range(14)).c("iron") + horror(18).sc(.8).at(-.03, .04, 0), (0, 2.0, 0)).anim("sway", {"cage": [(0, (5, 0, 4)), (1.3, (-5, 20, -4)), (2.6, (5, 0, 4))]})
    if k == 27:
        return (torus(.03, .008, 8, 3).rx(90).at(0, .78, 0) + sum(torus(.03, .008, 7, 3).rx(90).ry(90 * (i % 2)).at(0, .83 + i * .045, 0) for i in range(8)) + tube(curve([(0, .76, 0), (0, .5, 0), (0, .3, 0), (.06, .2, 0), (.14, .25, 0), (.15, .34, 0)]), .013, 6)).c("steel") + tube([(.07, .3, 0), (.09, .1, 0), (.06, -.2, 0), (.05, -.3, 0)], [.06, .13, .1, .03], 8).at(0, 0, 0).c("meat") + (torus(.12, .012, 10, 4).at(.09, .08, 0) + torus(.12, .012, 10, 4).at(.08, -.05, 0)).c("cream")
    if k == 28:
        return box(.28, .18, .16, .02).c("orange") + box(.2, .05, .17, .01).at(0, .18, 0).c("charcoal") + box(.06, .012, .012).at(0, 0, 0).c("black") + extrude([(-.05, -.05), (.0, -.05), (.0, .05), (-.05, .05)], .02).at(.18, .08, 0).c("charcoal") + extrude([(0, -.045), (.5, -.04)] + arc2(.04, -90, 90, 6, .5, 0) + [(.5, .04), (0, .045)], .012).at(.14, .08, 0).c("steel") + (box(.014, .014, .016).cen(17, .03)).at(.42, .122, 0).c("charcoal") + (box(.014, .014, .016).cen(17, .03)).at(.42, .024, 0).c("charcoal") + tube([(-.05, .1, .08), (.02, .28, .1), (.02, .28, -.1), (-.05, .1, -.08)], .014, 6).c("black") + tube([(-.13, .15, 0), (-.26, .15, 0), (-.28, .05, 0), (-.13, .03, 0)], .018, 6).c("black") + splat(.05, 1).rx(90).at(.4, .08, .008)
    if k == 29:
        return box(.03, .16, .022, .006).at(0, -.02, 0).c("wood_dark") + (cyl(.005, .024, 6).rx(90).at(0, .03, -.012) + cyl(.005, .024, 6).rx(90).at(0, .1, -.012)).c("brass") + extrude([(-.02, .14), (.1, .14), (.1, .37), (-.02, .37)], .006).c("steel") + splat(.035, 4).rx(90).at(.05, .26, .004) + cyl(.01, .0065, 8).rx(90).at(.075, .345, -.0032).c("black")
    if k == 30:
        return box(.032, .15, .022, .006).c("black") + extrude([(-.015, .14), (.018, .14), (.045, .45), (.035, .62), (-.02, .56), (-.015, .3)], .005).c("steel") + splat(.035, 6).rx(90).at(.01, .42, .004)
    if k == 31:
        return tube([(0, 0, 0), (.01, .3, 0), (0, .75, 0)], .018, 7).c("wood") + box(.05, .07, .035).at(0, .66, 0).c("red_dark") + extrude([(.02, .665), (.14, .6), (.16, .7), (.14, .8), (.02, .725)], .02).c("steel") + extrude([(.13, .605), (.14, .6), (.163, .7), (.14, .8), (.13, .795), (.15, .7)][::1], .022).c("red_dark") + splat(.04, 6).rx(90).at(.09, .7, .011)
    if k == 32:
        return extrude([(math.sin(a) * .11, .14 + math.cos(a) * .14) for a in np.linspace(0, math.tau, 13)[:-1]], .05, .018).c("cream") + (ico(.02, 1).sc(1.3, 1, .5).at(.04, .17, .025)).mx().c("black") + sum(cyl(.005, .052, 6).rx(90).at(x, y, -.026) for x, y in ((0, .09), (.025, .08), (-.025, .08), (0, .06), (.03, .11), (-.03, .11), (0, .22), (.02, .235), (-.02, .235))).c("black") + (extrude([(-.012, 0), (.012, 0), (0, -.05)][::-1], .052).at(.06, .13, 0)).mx().c("red_dark") + extrude([(-.016, .27), (0, .22), (.016, .27)][::-1], .052).c("red_dark") + (box(.03, .012, .05).at(.11, .15, -.01)).mx().c("leather")
    if k == 33:
        return ico(.11, 2).sc(.9, 1.1, .95).at(0, .15, 0).c("leather_dark") + tube([(0, .13, .08), (0, .12, .18), (0, .07, .3)], [.05, .035, .006], 8).c("leather_dark") + (cyl(.03, .02, 12).rx(90).at(.042, .175, .085)).mx().c("brass") + (cyl(.023, .022, 12).rx(90).at(.042, .175, .086)).mx().c("glass_red") + cyl(.2, .012, 16).at(0, .235, 0).c("black") + cyl(.1, .11, 14, .095).at(0, .24, 0).c("black") + pipe(.103, .09, .02, 14).at(0, .247, 0).c("leather") + (ico(.004, 0).at(.032, .11, .14)).mx().c("black")
    if k == 34:
        return ico(.11, 2).sc(.9, 1.1, .8).at(0, .14, 0).c("olive") + (cyl(.034, .025, 12).rx(90).at(.043, .165, .065)).mx().c("black") + (cyl(.027, .027, 12).rx(90).at(.043, .165, .066)).mx().c("glass_dark") + cyl(.03, .05, 10).rx(90).at(0, .09, .07).c("black") + cyl(.045, .07, 12).rx(105).at(0, .08, .1).c("gray") + cyl(.036, .005, 12).rx(105).at(0, .062, .168).c("charcoal") + (rod((.095, .15, .0), (.09, .16, -.1), .008, 4)).mx().c("leather")
    if k == 35:
        return splat(.5, 8) + splat(.2, 4).at(.55, 0, .3)
    if k == 36:
        return splat(.22, 9) + splat(.08, 3).at(.3, 0, -.1) + splat(.06, 5).at(-.22, 0, .22)
    if k == 37:
        g = rng(8)
        return splat(.25, 1).at(0, 0, -.9) + slab([(-.12, -.9), (.1, -.9), (.13, -.4), (.08, .1), (.11, .6), (.03, .95), (-.06, .9), (-.05, .4), (-.12, 0), (-.08, -.5)][::-1], .007).c("red_dark") + sum(cyl(float(g.uniform(.01, .03)), .007, 6).at(float(g.uniform(-.25, .25)), 0, float(g.uniform(-.8, 1.0))) for _ in range(14)).c("red_dark")
    if k == 38:
        return (slab([(-.04, 0), (.04, 0), (.045, .06), (0, .075), (-.045, .06)][::-1], .006) + sum(slab([(math.cos(a) * r, math.sin(a) * r) for a in np.linspace(math.tau, 0, 9)[:-1]], .006).sc(.6, 1, 1.9).ry(b).at(x, 0, z) for x, z, b, r in ((-.036, .11, 12, .018), (-.012, .13, 4, .018), (.013, .13, -4, .018), (.038, .11, -12, .018), (.068, .05, -50, .018)))).rx(-90).at(0, .02, 0).c("red_dark") + (box(.008, .06, .006).at(-.02, -.045, .003) + box(.006, .035, .006).at(.022, -.02, .003)).c("red_dark")
    if k in (39, 40):
        bd = lambda w, a, y: (box(w, .16, .03).rz(a).at(0, y, .1) ).c("wood") + (cyl(.012, .01, 6).rx(90).at(w * .42, y + .08 + math.sin(math.radians(a)) * w * .42, .115) + cyl(.012, .01, 6).rx(90).at(-w * .42, y + .08 - math.sin(math.radians(a)) * w * .42, .115)).c("iron")
        if k == 39:
            return (box(.1, 2.2, .16).at(.55, 0, 0)).mx().c("wood_dark") + box(1.2, .12, .16).at(0, 2.1, 0).c("wood_dark") + box(1.0, 2.1, .06).c("maroon") + (box(.36, .75, .07).at(.22, .2, 0) + box(.36, .75, .07).at(.22, 1.15, 0)).mx().c("red_dark") + ico(.035, 1).at(.4, 1.0, .06).c("brass") + bd(1.35, 12, 1.5) + bd(1.35, -15, .95) + bd(1.35, 6, .4)
        return (box(.1, 1.3, .16).at(.6, 0, 0)).mx().c("wood_dark") + (box(1.3, .1, .18) + box(1.3, .1, .18).at(0, 1.25, 0)).c("wood_dark") + box(1.1, 1.2, .02).at(0, .08, 0).c("glass_dark") + (box(.05, 1.2, .05).at(0, .08, 0) + box(1.1, .05, .05).at(0, .65, 0)).c("wood_dark") + bd(1.5, 9, .85) + bd(1.5, -12, .5) + bd(1.45, 4, .15)
    if k == 41:
        return Obj((box(.12, 2.3, .2).at(.62, 0, 0)).mx().c("charcoal") + box(1.36, .14, .2).at(0, 2.2, 0).c("charcoal")).node("door", box(1.1, 2.18, .08, .01).c("rust") + (box(1.1, .1, .1).rep(3, 0, .95, 0)).at(0, .1, 0).c("iron") + box(.4, .16, .1).at(0, 1.62, 0).c("black") + (box(.02, .16, .11).cen(5, .08)).at(0, 1.62, 0).c("iron") + torus(.14, .018, 12, 5).rx(90).at(.3, 1.02, .1).c("steel") + (rod((-.13, 0, 0), (.13, 0, 0), .012, 4) + rod((0, -.13, 0), (0, .13, 0), .012, 4)).at(.3, 1.02, .1).c("steel") + (cyl(.015, .012, 6).rx(90).cen(5, .22)).rep(3, 0, .95, 0).at(0, .15, .05).c("steel"), (-.55, 0, 0)).anim("open", {"door": [(0, (0, 0, 0)), (1.4, (0, -95, 0))]})
    if k == 42:
        P = [(math.sin(a) * .95, -math.cos(a) * .95) for a in np.linspace(0, math.tau, 6)[:-1]]
        ln = lambda a, b: beam((a[0], .006, a[1]), (b[0], .006, b[1]), .05, .012)
        return (pipe(1.05, .98, .012, 28) + pipe(1.3, 1.25, .012, 28) + sum(ln(P[i], P[(i + 2) % 5]) for i in range(5))).c("red_dark") + sum((cyl(.05, .14, 8).c("black") + cone(.018, .07, 6).at(0, .14, 0).c("glow_orange") + cyl(.08, .01, 8).c("red_dark")).at(x * 1.24, 0, z * 1.24) for x, z in P) + sum(box(.04, .012, .11).ry(a).at(math.sin(math.radians(a)) * 1.15, 0, math.cos(math.radians(a)) * 1.15) for a in range(18, 360, 24)).c("red_dark") + horror(16)
    if k == 43:
        g = rng(5)
        return box(1.4, 1.0, .03).c("wood_light") + (box(1.46, .05, .05).at(0, -.02, 0) + box(1.46, .05, .05).at(0, .98, 0) + (box(.05, 1.0, .05).at(.71, 0, 0)).mx()).c("wood_dark") + sum(box(w, h, .004).rz(a).at(x, y, .017 + i * .0005).c(c) + ico(.014, 0).at(x, y + h * .9, .028).c("red") for i, (x, y, w, h, a, c) in enumerate(((-.5, .6, .24, .3, 5, "cream"), (-.12, .62, .3, .22, -6, "white"), (.35, .55, .26, .32, 4, "wheat"), (-.4, .15, .3, .24, -8, "white"), (.05, .12, .24, .3, 3, "cream"), (.45, .15, .2, .24, 9, "white")))) + (ico(.05, 1).sc(1, 1.2, .1).at(-.12, .75, .022) + ico(.05, 1).sc(1, 1.2, .1).at(-.4, .29, .022)).c("black") + sum(rod(a, b, .004, 3) for a, b in (((-.5, .87, .035), (.35, .84, .035)), ((.35, .84, .035), (.05, .39, .035)), ((.05, .39, .035), (-.4, .36, .035)), ((-.12, .82, .035), (.45, .36, .035)))).c("red") + torus(.09, .008, 12, 4).rx(90).at(.35, .7, .02).c("red")
    if k == 44:
        return box(.5, 1.8, .5, .01).jit(.008, 3).c("teal") + box(.44, 1.68, .02).at(0, .06, .25).c("slate") + (box(.28, .012, .03).rep(4, 0, .04, 0)).at(0, 1.45, .25).c("black") + (box(.28, .012, .03).rep(4, 0, .04, 0)).at(0, .2, .25).c("black") + box(.03, .12, .04).at(.16, .9, .26).c("silver") + text("13", .08, .01).at(0, 1.3, .26).c("white") + splat(.1, 3).rx(90).at(-.05, 1.0, .263)
    if k == 45:
        return tube([(0, 0, -.1), (0, 0, .06), (0, 0, .08), (0, 0, .13)], [.018, .018, .03, .032], 11).at(0, .032, 0).c("charcoal") + cyl(.027, .003, 11).rx(90).at(0, .032, .129).c("glow_yellow") + box(.012, .008, .025).at(0, .048, .02).c("red") + (torus(.0185, .002, 10, 3).rx(90).cen(4, 0, 0, .014)).at(0, .032, -.05).c("black")
    if k == 46:
        return Obj(box(.45, .65, .14, .01).c("gray") + box(.38, .55, .02).at(0, .05, .07).c("charcoal") + sum((box(.05, .08, .03).c("black") + box(.02, .035, .03).at(0, .03 if (i + j) % 3 else .01, .015).c("red" if (i + j) % 3 == 0 else "white")).at(-.12 + i * .08, .1 + j * .13, .085) for i in range(4) for j in range(3)) + sum(cyl(.02, .06, 7).at(-.12 + i * .08, .5, .1).c("brass") for i in range(4))).node("door", box(.45, .65, .02, .005).at(0, 0, .15).c("lightgray") + extrude([(.02, .1), (.05, .1), (0, .0), (-.03, -.02), (-.0, -.02), (-.03, -.12), (.05, .02), (.02, .02)][::-1], .01).at(0, .35, .165).c("yellow") + box(.03, .08, .02).at(.18, .3, .165).c("black"), (-.225, .3, .15)).anim("open", {"door": [(0, (0, 0, 0)), (.7, (0, -120, 0))]})
    if k == 47:
        return Obj(cyl(.09, 1.6, 10).at(0, -.8, 0).rz(90).at(0, .7, 0).c("rust") + (cyl(.13, .05, 10).rz(-90).at(.55, .7, 0)).mx().c("iron") + cyl(.07, .25, 9).at(0, .7, 0).c("rust") + (cyl(.06, .7, 8).at(.75, 0, 0)).mx().c("rust") + cyl(.12, .1, 10).at(0, .82, 0).c("iron")).node("wheel", torus(.18, .022, 14, 6).at(0, 1.05, 0).c("red") + (rod((0, 1.05, 0), (0, 1.05, .17), .014, 5)).rad(4).c("red") + cyl(.02, .2, 6).at(0, .88, 0).c("steel"), (0, 1.05, 0)).anim("turn", {"wheel": [(i * .4, (0, 90 * i, 0)) for i in range(5)]})
    if k == 48:
        return (rod((.42, .05, .3), (.42, .75, .3), .025, 6) + rod((.42, .05, -.3), (.42, .75, -.3), .025, 6) + rod((.42, .05, -.3), (.42, .05, .3), .025, 6) + rod((.42, .75, -.3), (.42, .75, .3), .025, 6)).mx().c("yellow") + (rod((-.42, .75, .3), (.42, .75, .3), .025, 6) + rod((-.42, .05, .3), (.42, .05, .3), .025, 6)).mz().c("yellow") + box(.7, .2, .45, .04).at(0, .52, 0).c("red") + box(.35, .4, .4, .02).at(-.18, .1, 0).c("charcoal") + cyl(.17, .3, 12).rz(-90).at(.02, .3, 0).c("gray") + box(.2, .18, .03).at(.25, .32, .2).c("black") + (cyl(.025, .01, 8).rx(90).cen(2, .08)).at(.25, .43, .215).c("cream") + cyl(.04, .03, 9).at(.1, .72, 0).c("black") + box(.12, .1, .2).at(-.42, .3, 0).c("iron") + (wh(.12, .06)).at(.48, .12, -.3)
    if k == 49:
        return box(.21, .003, .29).c("cream") + sum(box(float(w), .0045, .005).at(-.085 + float(w) / 2, 0, -.11 + i * .02) for i, w in enumerate(rng(4).uniform(.08, .17, 11))).c("navy") + splat(.03, 2).at(.05, .003, .09) + slab([(.105, .145), (.05, .145), (.105, .08)], .008).c("sand")
    if k == 50:
        return (torus(.022, .005, 12, 4).rx(90).at(0, .1, 0) + (torus(.01, .004, 8, 4).rx(90).at(.02, .115, 0)).mx() + cyl(.005, .085, 7).at(0, 0, 0) + torus(.007, .003, 8, 4).at(0, .07, 0) + box(.02, .012, .005).at(.012, .004, 0) + box(.014, .01, .005).at(.01, .022, 0)).c("bronze")
    return box(.1, .064, .012, .003).c("charcoal") + box(.085, .035, .013, .001).at(0, .022, 0).c("cream") + (pipe(.009, .005, .0135, 9).rx(90).at(.021, .034, -.0067)).mx().c("black") + box(.02, .012, .0132).at(0, .028, 0).c("glass_dark") + box(.05, .012, .0135).at(0, .002, 0).c("black") + text("PLAY", .008, .0005).at(0, .048, .0065).c("red_dark")


@model("horror haunted house building graveyard", v={n: dict(k=i) for i, n in enumerate(("mansion", "house_abandoned", "crypt", "chapel_ruined", "gate_iron", "fence_iron_spiked", "tree_dead", "tree_face", "tree_hanging", "swamp_pool", "well_haunted", "carnival_tent", "shed_killer", "fog_patch", "stairs_broken", "lamp_post_old"))}, limit=9000)
def haunted(k):
    win = lambda lit=True, w=.6, h=.9: box(w + .16, h + .16, .06).c("wood_dark") + box(w, h, .08).at(0, .08, 0).c("glow_yellow" if lit else "black") + (box(.04, h, .1).at(0, .08, 0) + box(w, .04, .1).at(0, .08 + h / 2, 0)).c("wood_dark")
    if k == 0:
        b = box(6, 5.2, 5).c("slate") + (box(6.04, .03, 5.04).rep(13, 0, .38, 0)).at(0, .3, 0).c("charcoal")
        b += hip(6, 2.6, 5, .5, 1.6).at(0, 5.2, 0).c("navy")
        t = box(2.4, 7.6, 2.4).at(3.1, 0, 1.6).c("slate") + (box(2.44, .03, 2.44).rep(19, 0, .38, 0)).at(3.1, .3, 1.6).c("charcoal") + hip(2.4, 3.4, 2.4, .35, 0).at(3.1, 7.6, 1.6).c("navy") + cyl(.03, .9, 5).at(3.1, 10.9, 1.6).c("iron") + box(.5, .04, .04).at(3.1, 11.4, 1.6).c("iron")
        p = box(3.8, .3, 1.6).at(-.6, 0, 3.2).c("wood_dark") + (cyl(.09, 2.5, 7).cen(3, 1.7)).at(-.6, .3, 3.8).c("charcoal") + beam((-.6, 3.05, 2.4), (-.6, 2.75, 4.15), 4.1, .12).c("navy") + (box(.05, .6, .05).cen(9, .2)).at(-1.6, .3, 3.85).c("charcoal") + box(1.7, .06, .07).at(-1.6, .9, 3.85).c("charcoal") + sum(box(1.3, .1, .3).at(.25, .2 - i * .1, 4.1 + i * .28) for i in range(3)).c("wood_dark")
        w = win().at(-2, 1.3, 2.52) + win(False).at(.9, 1.3, 2.52) + win(False).at(-2, 3.6, 2.52) + win().at(-.6, 3.6, 2.52) + win().at(.9, 3.6, 2.52) + win(True, .7, 1.1).at(3.1, 1.3, 2.82) + win(False, .7, 1.1).at(3.1, 3.5, 2.82) + win(True, .7, 1.1).at(3.1, 5.7, 2.82) + (win(True) + win(False).at(0, 2.3, 0)).ry(-90).at(-3.02, 1.3, .8) + (win(False) + win(True).at(0, 2.3, 0)).ry(-90).at(-3.02, 1.3, -1.2) + (win(True, .7, 1.1).ry(90).at(4.32, 5.7, 1.6)) + win(False).ry(90).at(3.02, 1.3, -1.4)
        return b + t + p + w + box(1.0, 2.1, .1).at(-.6, .3, 2.5).c("red_dark") + box(1.2, 2.25, .06).at(-.6, .3, 2.5).c("wood_dark") + (box(.7, 2.2, .7).c("brick") + box(.85, .15, .85).at(0, 2.2, 0).c("brick")).at(-1.9, 6.2, -.8) + box(1.6, 1.6, 1.4).at(-1.2, 5.6, 1.5).c("slate") + gable(1.8, 1.0, 1.6).at(-1.2, 7.1, 1.5).c("navy") + win(True, .5, .7).at(-1.2, 6.0, 2.22)
    if k == 1:
        r = roof(5, 2.0, 5.6, .14, .35).c("wood_dark")
        return (box(5, 2.8, 5.6).c("gray") + (box(5.03, .03, 5.63).rep(8, 0, .33, 0)).at(0, .2, 0).c("darkgray") + gable(5, 2.0, 5.6).at(0, 2.8, 0).c("gray") + r.at(0, 2.8, 0)).jit(.035, 4) + box(1.0, .04, 1.2).rz(39).at(1.35, 3.88, .6).c("black") + box(1.0, 2.0, .08).at(-1.0, 0, 2.82).c("black") + box(.95, 1.95, .06).rz(7).ry(-35).at(-1.1, .05, 3.15).c("wood_dark") + asylum(40).at(1.1, .9, 2.82) + asylum(40).ry(90).at(2.55, .9, -.8) + win(False, .6, .6).at(0, 3.4, 2.83) + sum(box(float(w), .05, .2).ry(a).at(x, 0, z) for w, a, x, z in ((1.2, 20, 1.6, 3.8), (1.0, -40, .5, 3.6), (.8, 70, -2.0, 3.7))).c("wood") + sum(cone(.03, .4, 3).at(x, 0, 2.95) for x in np.linspace(-2.4, 2.4, 14)).c("moss")
    if k == 2:
        return box(3.2, .3, 3.8).c("stone_dark") + box(2.6, 2.4, 3.2).at(0, .3, 0).c("stone") + (cyl(.16, 2.2, 10).at(1.15, .3, 1.75)).mx().c("stone_light") + box(3.0, .3, 3.9).at(0, 2.6, .1).c("stone_dark") + gable(3.0, 1.0, 3.9).at(0, 2.9, .1).c("stone") + roof(3.0, 1.0, 3.9, .12, .15).at(0, 2.9, .1).c("stone_dark") + box(1.1, 1.9, .1).at(0, .3, 1.6).c("black") + (cyl(.02, 1.8, 5).cen(6, .18)).at(0, .3, 1.68).c("iron") + (box(1.0, .05, .05).at(0, .8, 1.68) + box(1.0, .05, .05).at(0, 1.6, 1.68)).c("iron") + (box(.1, .55, .1) + box(.35, .1, .1).at(0, .32, 0)).at(0, 3.95, 2.0).c("stone_light") + text("REST", .22, .03).at(0, 2.65, 2.05).c("charcoal") + sum(ico(.3, 1).sc(1.3, .5, 1).at(x, y, z) for x, y, z in ((1.0, 3.35, .8), (-1.1, 3.3, -.6), (1.35, .4, 1.4))).c("moss") + (sum(box(1.6, .15, .3).at(0, .15 - i * .15, 2.05 + i * .3) for i in range(2))).c("stone_dark")
    if k == 3:
        wl = lambda pts: extrude(pts, .4)
        side = wl([(-3, 0), (3, 0), (3, 1.2), (2.3, 1.9), (1.7, 1.5), (1.0, 2.9), (.2, 3.4), (-.6, 3.1), (-1.2, 3.6), (-3, 3.6)]).ry(90)
        front = wl([(-2, 0), (-.6, 0), (-.6, 1.8), (0, 2.5), (.6, 1.8), (.6, 0), (2, 0), (2, 3.6), (1.3, 4.6), (.9, 4.4), (0, 6), (-2, 3.6)])
        return (side.at(1.8, 0, 0) + side.flip("x").at(-1.8, 0, 0) + wl([(-2, 0), (2, 0), (2, 3.6), (.6, 5.2), (.1, 4.3), (-.5, 4.6), (-2, 3.0)]).at(0, 0, -3) + front.at(0, 0, 3)).c("stone") + (box(.1, 1.0, .1) + box(.6, .1, .1).at(0, .6, 0)).rz(-15).at(-.1, 5.9, 3).c("iron") + sum((box(.44, 1.5, .5).at(x, 1.0, z)).c("glass_blue") for x, z in ((-1.8, -1.5), (-1.8, 0), (1.8, -1.5))) + sum(rock(.4, i).at(x, 0, z) for i, (x, z) in enumerate(((1.0, 1.6), (.5, 2.0), (2.4, 2.0), (-.9, -1.2), (.4, -2.2)))).c("stone_dark") + sum(box(1.2, .4, .3).at(-.5, 0, z) for z in (-.6, .4)).c("wood_dark") + box(3.6, .05, 6).c("moss") + cyl(.35, .06, 14).rx(90).at(0, 3.6, 3.2).c("glass_purple") + pipe(.42, .33, .1, 14).rx(90).at(0, 3.6, 3.16).c("stone_dark")
    sp = lambda x, h: cyl(.022, h, 6).at(x, 0, 0) + cone(.045, .16, 4).at(x, h, 0)
    if k == 4:
        lf = lambda s: sum(sp(s * (.15 + i * .22), 1.9 + .5 * (i / 6) ** 2 if s else 0) for i in range(7)) + (box(1.45, .05, .05).at(s * .78, .25, 0) + box(1.45, .05, .05).at(s * .78, 1.6, 0)) + torus(.25, .015, 12, 4).rx(90).at(s * .78, .92, 0)
        return Obj((box(.55, 2.9, .55).at(1.95, 0, 0).c("stone_dark") + box(.7, .15, .7).at(1.95, 2.9, 0).c("stone") + ico(.22, 1).at(1.95, 3.25, 0).c("stone")).mx() + tube([(1.7, 2.7, 0), (1.0, 3.3, 0), (0, 3.55, 0), (-1.0, 3.3, 0), (-1.7, 2.7, 0)], .03, 5).c("iron") + (sum(bat_flat())).at(0, 3.5, 0).c("iron")).node("gate_l", lf(1).c("iron"), (1.62, 0, 0)).node("gate_r", lf(-1).c("iron"), (-1.62, 0, 0)).anim("open", {"gate_l": [(0, (0, 0, 0)), (1.8, (0, 80, 0))], "gate_r": [(0, (0, 0, 0)), (1.8, (0, -80, 0))]})
    if k == 5:
        return sum(sp(-.88 + i * .22, 1.4 + (.15 if i % 2 else 0)) for i in range(9)).c("iron") + (box(2, .05, .05).at(0, .2, 0) + box(2, .05, .05).at(0, 1.15, 0)).c("iron") + (torus(.08, .012, 9, 4).rx(90).cen(8, .22)).at(0, 1.05, 0).c("iron")
    def dead(seed, h=4, face=False):
        g = rng(seed)
        P = [(0, 0, 0), (.1, h * .25, .05), (-.05, h * .5, 0), (.1, h * .75, .1)]
        m = tube(P, [.42, .3, .24, .13], 8) + sum(tube([(0, .25, 0), (math.sin(a) * .5, .1, math.cos(a) * .5), (math.sin(a) * .85, -.02, math.cos(a) * .85)], [.14, .1, .02], 5) for a in np.linspace(0, math.tau, 7)[:-1])
        for i in range(8):
            a = i * 2.4 + float(g.uniform(-.3, .3))
            y = h * float(g.uniform(.42, .74))
            L = float(g.uniform(.9, 1.5))
            q = lambda t, up: (math.sin(a) * t * L, y + up, math.cos(a) * t * L)
            m += tube([(0, y - .1, 0), q(.45, .35), q(.75, .4), q(1.0, .95)], [.11, .08, .05, .008], 5) + tube([q(.45, .35), q(.8, .1), q(1.05, .3)], [.05, .03, .005], 4)
        return m.map(lambda x, y, z: (x, max(0, y), z))
    if k in (6, 7, 8):
        t = dead(k + 3).c("bark")
        if k == 7:
            t += (ico(.09, 1).sc(1.1, 1.3, .5).rz(15).at(.14, 1.55, .27)).mx().c("black") + (ico(.03, 0).at(.13, 1.55, .32)).mx().c("glow_red") + extrude([(-.22, .1), (-.12, .02), (-.05, .09), (.03, .0), (.1, .08), (.2, .0), (.24, .12), (.12, -.14), (.03, -.06), (-.06, -.16), (-.15, -.08)][::-1], .12).at(0, 1.15, .3).c("black")
        if k == 8:
            t += sum(rod((x, y, z), (x, y - L, z), .012, 4).c("wood_light") + torus(.12, .015, 10, 4).rx(90).at(x, y - L - .12, z).c("wood_light") for x, y, z, L in ((.75, 2.6, .3, .8), (-.7, 2.7, .2, .6))) + horror(28).at(-.1, 3.0, .15)
        return t
    if k == 9:
        g = rng(2)
        P = curve([(math.cos(a) * r, math.sin(a) * r) for a, r in zip(np.linspace(math.tau, 0, 10)[:-1], (1.6, 1.3, 1.7, 1.4, 1.2, 1.6, 1.3, 1.5, 1.4))], 1, True)
        return slab([(x * 1.18, z * 1.18) for x, z in P], .06).c("mud") + slab(P, .07).c("moss") + sum(ico(r, 1).sc(1, .6, 1).at(x, .07, z) for r, x, z in ((.09, .3, .2), (.06, .45, .35), (.12, -.5, -.2), (.05, -.3, -.4))).c("glow_green") + sum(cone(.025, float(h), 3).at(math.cos(a) * 1.65, .03, math.sin(a) * 1.55) for a, h in zip(g.uniform(0, math.tau, 24), g.uniform(.3, .8, 24))).c("moss") + tube([(-1.1, .05, .5), (-.4, .22, .3), (.4, .1, .5)], [.13, .12, .08], 7).c("bark") + horror(25).all().at(.5, .02, -.5)
    if k == 10:
        g = rng(6)
        return sum(box(.36, .2, .22, .03).ry(j * 36 + i * 18).at(math.sin(math.radians(j * 36 + i * 18)) * .62, i * .2, math.cos(math.radians(j * 36 + i * 18)) * .62).c("stone" if g.random() > .3 else "moss") for i in range(4) for j in range(10)) + cyl(.52, .3, 14).c("black") + (box(.1, 1.8, .1).at(.62, .3, 0)).mx().c("wood_dark") + roof(1.5, .5, 1.1, .06, .1).at(0, 1.95, 0).c("wood_dark") + cyl(.06, 1.24, 8).at(0, -.62, 0).rz(90).at(0, 1.55, 0).c("wood") + rod((0, 1.5, .05), (0, .9, .05), .012, 4).c("wood_light") + (tube([(.12, .8, .5), (.12, .85, .62), (.12, .72, .72)], .02, 5) + sum(rod((x, .74, .72), (x * 1.3, .6, .76), .009, 4) for x in (.1, .12, .14))).mx().c("skin_gray") + ico(.1, 1).sc(1, 1.2, 1).at(0, .85, .38).c("hair_black") + (ico(.012, 0).at(.03, .87, .475)).mx().c("glow_white")
    if k == 11:
        n = 12
        R = 2.6
        m = Mesh()
        for i in range(n):
            a, b = math.tau * i / n, math.tau * (i + 1) / n
            c = "maroon" if i % 2 else "cream"
            p = lambda t, r, y: (math.sin(t) * r, y, math.cos(t) * r)
            if i not in (0, n - 1):
                m += convex([p(a, R, 0), p(b, R, 0), p(a, R, 2.3), p(b, R, 2.3), p(a, R - .05, 0), p(b, R - .05, 0), p(a, R - .05, 2.3), p(b, R - .05, 2.3)]).c(c)
            m += convex([p(a, R + .15, 2.25), p(b, R + .15, 2.25), p(a, .12, 4.6), p(b, .12, 4.6), p(a, R + .1, 2.2), p(b, R + .1, 2.2), p(a, .05, 4.5)]).c(c)
        return m + (cyl(.05, 2.4, 6).at(0, 0, R)).rad(12).c("wood_dark") + cyl(.05, 1.2, 6).at(0, 4.3, 0).c("wood_dark") + extrude([(0, 0), (.7, .2), (0, .4)], .02).at(.04, 5.05, 0).c("red_dark") + box(1.8, .55, .08).at(0, 2.45, 2.85).c("wood_dark") + text("CARNIVAL", .24, .02).at(0, 2.6, 2.89).c("glow_red") + jack(1, .3).at(1.6, 0, 2.9)
    if k == 12:
        return (box(3, 2.2, 2.4).c("wood_dark") + (box(.04, 2.2, 2.44).cen(12, .26)).c("bark") + beam((0, 2.15, -1.5), (0, 2.75, 1.5), 3.4, .1).c("rust")).jit(.02, 2) + box(.9, 1.8, .06).at(-.7, 0, 1.22).c("black") + box(.9, 1.8, .06).ry(-50).at(-1.35, 0, 1.6).c("wood") + splat(.25, 4).rx(90).at(-1.33, 1.0, 1.66).ry(0) + win(True, .5, .5).at(.75, 1.1, 1.22) + asylum(31).rz(-60).at(.9, .1, 1.5) + sum(rod((x, 2.2, 1.35), (x, 1.75 + d, 1.35), .008, 3).c("iron") for x, d in ((.2, 0), (.45, .1))) + (tube([(.2, 1.75, 1.35), (.22, 1.68, 1.35), (.27, 1.72, 1.35)], .012, 4)).c("steel") + splat(.4, 8).at(-.7, .002, 1.9)
    if k == 13:
        g = rng(7)
        return sum(ico(float(r), 1).sc(1.6, .35, 1.2).at(float(x), .12, float(z)) for r, x, z in zip(g.uniform(.35, .75, 11), g.uniform(-1.3, 1.3, 11), g.uniform(-.9, .9, 11))).c("glass")
    if k == 14:
        g = rng(3)
        return sum((box(1.4, .06, .34).rz(float(g.uniform(-3, 3))).at(0, .2 + i * .2, -i * .3).c("wood") if i not in (3, 6) else (box(.5, .06, .32).rz(-9).at(-.45, .2 + i * .2, -i * .3).c("wood") + box(.35, .06, .32).rz(14).at(.5, .17 + i * .2, -i * .3).c("wood"))) for i in range(9)) + (beam((.62, 0, .35), (.62, 1.85, -2.5), .08, .2)).mx().c("wood_dark") + (sum(box(.05, .85, .05).rz(float(g.uniform(-7, 7))).at(.68, .22 + i * .2, -i * .3) for i in range(9) if i not in (2, 5)) + rod((.68, 1.08, 0), (.68, 2.68, -2.4), .035, 6)).c("wood_dark") + ico(.09, 1).at(.68, 1.15, 0).c("wood_dark") + horror(22).sc(.35).at(-.35, .0, -1.4) + box(.15, 1.8, .15).at(.62, 0, -2.4).mx().c("wood_dark")
    return lathe([(.2, 0), (.2, .1), (.1, .2), (.07, .5), (.055, 2.5), (.09, 2.6), (0, 2.6)], 9).c("iron") + lathe([(.08, 2.6), (.17, 3.0)], 6).c("glass_amber") + cone(.06, .22, 6).at(0, 2.68, 0).c("glow_orange") + cone(.23, .25, 6).at(0, 3.0, 0).c("iron") + ico(.04, 0).at(0, 3.28, 0).c("iron") + tube([(.05, 2.3, 0), (.35, 2.4, 0), (.4, 2.3, 0)], .02, 5).c("iron") + horror(28).sc(.9).at(.28, 2.4, 0) + horror(22).sc(.25).at(-.15, 2.1, 0)


def bat_flat():
    w = extrude([(0, .05), (.12, .12), (.3, .1), (.44, 0), (.34, -.02), (.3, -.1), (.2, -.04), (.13, -.12), (.07, -.05), (0, -.07)][::-1], .03)
    return [w, w.flip("x"), ico(.06, 1).at(0, .02, 0)]
