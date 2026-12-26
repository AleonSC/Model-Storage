"""Generic modern and sci-fi guns, grenades, ammo, gear and survival items for shooters. Guns point along +Z with the origin at the grip; magazines, slides and triggers' moving parts are separate."""
from font import text
from kit import *


def prof(pts, w, b=.004):
    """Side profile (z, y) extruded to width w."""
    return extrude(pts, w, b).ry(-90)


def barrel(r, z0, z1, y, n=8, c="gunmetal"):
    return (cyl(r, z1 - z0, n).rx(90).at(0, y, z0)).c(c) + cyl(r * .55, .004, n).rx(90).at(0, y, z1).c("black")


def pistol_grip(h=.11, c="charcoal", tilt=.035, z=0):
    return prof([(z - .025 - tilt, -h), (z + .022 - tilt, -h), (z + .03, 0), (z - .025, 0)], .032).c(c)


def guard(z0, z1, y, d=.035):
    return tube([(0, y, z0), (0, y - d, z0 + .005), (0, y - d, z1 - .01), (0, y, z1)], .004, 4).c("black") + box(.006, .022, .008).at(0, y - .025, (z0 + z1) / 2 - .005).c("black")


FIRE = [(0, (0, 0, 0), (0, 0, 0)), (.04, (0, 0, 0), (0, 0, -.035)), (.12, (0, 0, 0), (0, 0, 0))]


@model("gun ranged held shooter weapon", v={"pistol": dict(k=0), "pistol_silver": dict(k=0, a="steel", g="wood_dark"), "pistol_gold": dict(k=0, a="gold", g="black"), "pistol_silenced": dict(k=0, s=1), "revolver": dict(k=1), "revolver_long": dict(k=1, L=.24, a="gunmetal"), "machine_pistol": dict(k=2), "flare": dict(k=3), "flintlock": dict(k=4), "derringer": dict(k=5)}, pivot="grip")
def handgun(k, a="charcoal", g="black", s=0, L=.13):
    if k in (0, 2):
        o = Obj(pistol_grip(.11, g) + prof([(-.03, 0), (.14, 0), (.14, .018), (-.035, .018)], .026).c("darkgray" if a == "charcoal" else a) + guard(.028, .085, 0))
        sl = prof([(-.045, .018), (.145, .018), (.15, .024), (.15, .052), (-.045, .052)], .029, .004).c(a) + box(.004, .007, .008).at(0, .052, .135).c("white") + box(.016, .007, .008).at(0, .052, -.035).c("black") + box(.031, .022, .003).cen(5, 0, 0, .007).at(0, .024, -.028).c("darkgray") + cyl(.006, .004, 7).rx(90).at(0, .037, .148).c("black")
        o.node("slide", sl, (0, .035, 0)).node("magazine", prof([(-.052, -.118), (-.02, -.118), (.0, -.02), (-.02, -.02)], .022).c("gunmetal") + box(.034, .008, .05).at(0, -.12, -.036).c("black"), (0, -.06, -.02))
        if s:
            o.body += cyl(.017, .14, 10).rx(90).at(0, .037, .15).c("black")
        if k == 2:
            o.body += box(.022, .12, .03, .003).at(0, -.24, -.045).c("gunmetal") + cyl(.012, .05, 8).rx(90).at(0, .037, .15).c("black")
        return o.anim("fire", {"slide": FIRE})
    if k == 1:
        a = "steel" if a == "charcoal" else a
        o = Obj(prof([(-.07, -.1), (-.03, -.11), (.005, -.03), (.02, 0), (-.02, .03), (-.035, 0)], .03, .006).c("wood") + prof([(-.02, .0), (.075, .0), (.075, .056), (-.02, .056)], .018).c(a) + guard(.025, .075, 0) + barrel(.011, .07, .07 + L, .042, 8, a) + box(.007, .01, L).at(0, .05, .07 + L / 2).c(a) + box(.008, .016, L * .8).at(0, .018, .07 + L * .4).c(a) + box(.004, .012, .012).at(0, .058, .06 + L).c("red"))
        return o.node("cylinder", (cyl(.024, .042, 10).c(a) + cyl(.0055, .043, 6).at(0, 0, .015).rad(6).c("black")).rx(90).at(0, .03, .022), (0, .03, .04)).node("hammer", prof([(-.03, .04), (-.015, .04), (-.025, .072), (-.045, .078)], .008).c(a), (0, .04, -.02)).anim("fire", {"cylinder": [(0, (0, 0, 0)), (.15, (0, 0, 60))], "hammer": [(0, (0, 0, 0)), (.1, (-35, 0, 0)), (.13, (0, 0, 0))]})
    if k == 3:
        return pistol_grip(.1, "orange") + prof([(-.03, 0), (.05, 0), (.05, .05), (-.03, .05)], .034).c("orange") + barrel(.022, .04, .15, .03, 10, "orange") + guard(.028, .07, 0) + prof([(-.03, .045), (-.02, .045), (-.035, .07)], .01).c("black")
    if k == 4:
        return tube([(0, -.09, -.07), (0, -.03, -.03), (0, .01, .02), (0, .015, .15), (0, .015, .24)], [.02, .017, .018, .014, .012], 7).c("wood") + barrel(.011, .02, .32, .035, 8, "steel") + ico(.022, 1).at(0, -.095, -.073).c("brass") + guard(.0, .05, -.005) + prof([(-.02, .03), (.0, .03), (.01, .07), (-.005, .075)], .008).at(.016, 0, .0).c("steel") + pipe(.017, .012, .015, 8).rx(90).at(0, .03, .2).c("brass") + rod((0, .012, .1), (0, .012, .31), .004, 5).c("wood_dark")
    return prof([(-.04, -.07), (-.01, -.075), (.012, 0), (-.015, .02)], .024, .005).c("wood") + prof([(-.015, 0), (.04, 0), (.04, .035), (-.015, .035)], .02).c("silver") + barrel(.008, .03, .09, .028, 8, "silver") + barrel(.008, .03, .09, .011, 8, "silver") + box(.004, .015, .006).at(0, -.02, .02).c("black")


@model("gun ranged held shooter weapon rifle", v={"smg": dict(k=0), "smg_compact": dict(k=1), "assault": dict(k=2), "assault_tan": dict(k=2, c="sand"), "battle": dict(k=3), "bullpup": dict(k=4), "shotgun": dict(k=5), "shotgun_tactical": dict(k=6), "double_barrel": dict(k=7), "sniper": dict(k=8), "sniper_heavy": dict(k=9), "lmg": dict(k=10), "minigun": dict(k=11), "hunting": dict(k=12), "musket": dict(k=13), "tommy": dict(k=14), "carbine": dict(k=15)}, pivot="grip", limit=2500)
def long_gun(k, c="charcoal"):
    d, m = "black", "gunmetal"
    mag = lambda z, L=.16, w=.022, curve=.03, dep=.045: prof([(z - dep / 2, 0), (z + dep / 2, 0), (z + dep / 2 + curve * .3, -L * .5), (z + dep / 2 + curve, -L), (z - dep / 2 + curve, -L * 1.03), (z - dep / 2 + curve * .3, -L * .5)], w, .003).c(m)
    stock = lambda z0, L, y=.03, h=.1, col=c: prof([(z0, y + .02), (z0, y - .025), (z0 - L * .6, y - .03), (z0 - L + .01, y - h), (z0 - L, y - h), (z0 - L, y + .025), (z0 - L * .5, y + .02)], .034, .006).c(col)
    rail = lambda z0, z1, y: box(.018, .008, z1 - z0).at(0, y, (z0 + z1) / 2).c(d) + box(.024, .005, .006).cen(int((z1 - z0) / .014), 0, 0, .014).at(0, y + .007, (z0 + z1) / 2).c(d)
    scope = lambda z, y, L=.2, r=.018: (cyl(r * .75, L, 10).rx(90).at(0, y, z - L / 2) + cyl(r * 1.25, L * .25, 10).rx(90).at(0, y, z + L * .3) + cyl(r, L * .2, 10).rx(90).at(0, y, z - L * .55) + box(.012, .03, .02).at(0, y - .03, z - L * .25) + box(.012, .03, .02).at(0, y - .03, z + L * .2) + cyl(.008, .02, 6).at(0, y + r * .6, z)).c(d) + cyl(r * 1.1, .002, 10).rx(90).at(0, y, z + L * .552).c("glass_blue")
    dot = lambda z, y: (box(.03, .012, .05).at(0, y, z) + pipe(.018, .014, .03, 10).rx(90).at(0, y + .026, z - .015)).c(d) + cyl(.014, .002, 10).rx(90).at(0, y + .026, z).c("glass_red")
    if k == 0:
        return Obj(prof([(-.06, 0), (.24, 0), (.24, .07), (-.06, .07)], .038, .006).c(c) + pistol_grip(.1, d) + guard(.03, .085, 0) + barrel(.011, .24, .34, .045) + prof([(.12, -.005), (.24, -.005), (.24, .0), (.12, .0)], .044).c(d) + (rod((.014, .05, -.06), (.014, .05, -.24), .005, 5)).mx().c(m) + box(.036, .1, .012, .003).at(0, -.02, -.245).c(d) + rail(-.04, .22, .072) + dot(.05, .085)).node("magazine", mag(.1, .19, .02, .02, .034), (0, 0, .1))
    if k == 1:
        return Obj(prof([(-.07, .0), (.16, .0), (.16, .07), (-.07, .07)], .04, .005).c(c) + barrel(.012, .16, .21, .035) + guard(.03, .08, 0) + box(.01, .012, .01).at(0, .07, .15).c(d) + box(.03, .012, .012).at(0, .07, -.05).c(d)).node("magazine", pistol_grip(.12, d, .0) + box(.022, .09, .03).at(0, -.2, 0).c(m), (0, 0, 0))
    if k in (2, 15):
        hl = .22 if k == 2 else .14
        o = Obj(prof([(-.07, .005), (.17, .005), (.17, .062), (-.07, .062)], .036, .005).c(c) + pistol_grip(.1, d) + guard(.03, .085, .005) + prof([(.085, -.03), (.14, -.03), (.145, .01), (.08, .01)], .03).c(c) + prof([(.17, .01), (.17 + hl, .014), (.17 + hl, .058), (.17, .06)], .04, .008).c(d if c == "charcoal" else c) + barrel(.008, .17 + hl, .27 + hl + .06, .038) + cyl(.012, .05, 8).rx(90).at(0, .038, .28 + hl).c(d) + prof([(.15 + hl, .06), (.17 + hl, .06), (.162 + hl, .095)], .01).c(d) + rail(-.06, .17, .064) + cyl(.014, .1, 8).rx(-90).at(0, .035, -.07).c(d) + stock(-.12, .16, .035, .09, d if c == "charcoal" else c) + (dot(.03, .078) if k == 2 else box(.03, .02, .02).at(0, .07, -.04).c(d)))
        return o.node("magazine", mag(.112, .17, .022, .03), (0, -.02, .11)).node("bolt", box(.05, .012, .02).at(0, .045, -.06).c(m), (0, .05, -.06)).anim("fire", {"bolt": FIRE})
    if k == 3:
        return Obj(prof([(-.05, 0), (.2, 0), (.2, .06), (-.05, .055)], .036, .005).c(m) + pistol_grip(.1, "wood") + guard(.03, .09, 0) + prof([(.2, .0), (.38, .008), (.38, .035), (.2, .035)], .042, .008).c("wood") + prof([(.2, .037), (.36, .037), (.36, .062), (.2, .062)], .034, .006).c("wood") + barrel(.009, .38, .58, .022) + cyl(.009, .14, 7).rx(90).at(0, .05, .36).c(m) + prof([(.52, .03), (.54, .03), (.535, .075)], .008).c(m) + stock(-.05, .24, .02, .1, "wood") + box(.02, .012, .04).at(0, .06, .16).c(d)).node("magazine", mag(.12, .2, .024, .08, .05), (0, 0, .12))
    if k == 4:
        return Obj(prof([(-.3, -.05), (-.3, .06), (-.02, .075), (.2, .07), (.26, .05), (.26, .0), (.06, .0), (-.02, -.03), (-.18, -.03), (-.24, -.06)], .042, .008).c("olive") + pistol_grip(.1, d, .03, .06) + guard(.085, .15, 0) + barrel(.009, .26, .42, .035) + cyl(.013, .05, 8).rx(90).at(0, .035, .4).c(d) + scope(.02, .11, .16) + prof([(.18, -.06), (.21, -.06), (.23, .0), (.18, .0)], .026).c(d)).node("magazine", mag(-.12, .15, .022, .02).at(0, -.03, 0), (0, -.03, -.12))
    if k in (5, 6):
        t = k == 6
        col = d if t else "wood"
        o = Obj(prof([(-.05, -.005), (.17, -.005), (.17, .055), (-.05, .05)], .038, .006).c(m) + guard(.02, .08, -.005) + barrel(.012, .17, .62 if not t else .52, .042) + barrel(.012, .17, .52 if not t else .46, .015) + pipe(.018, .012, .015, 8).sc(1, 1, 1.7).rx(90).at(0, .028, .47 if not t else .42).c(m) + ico(.005, 0).at(0, .058, .6 if not t else .5).c("gold") + (stock(-.05, .28, .02, .1, "wood") if not t else pistol_grip(.1, d) + stock(-.1, .2, .02, .08, d) + rail(-.02, .16, .055) + box(.02, .025, .08).at(-.028, .01, .1).c("red")))
        return o.node("pump", prof([(.24, -.006), (.4, -.006), (.4, .03), (.24, .03)], .045, .009).c(col) + box(.047, .004, .006).cen(6, 0, 0, .02).at(0, .01, .32).c(d), (0, .015, .32)).anim("pump", {"pump": [(0, (0, 0, 0), (0, 0, 0)), (.2, (0, 0, 0), (0, 0, -.08)), (.4, (0, 0, 0), (0, 0, 0))]})
    if k == 7:
        return Obj(prof([(-.05, 0), (.06, 0), (.06, .05), (-.05, .045)], .046, .006).c("steel") + guard(.0, .07, 0) + stock(-.05, .28, .015, .1, "wood")).node("barrels", (barrel(.0135, .06, .58, .036).at(.0135, 0, 0) + barrel(.0135, .06, .58, .036).at(-.0135, 0, 0) + prof([(.06, .0), (.26, .01), (.26, .026), (.06, .026)], .046, .008).c("wood") + ico(.004, 0).at(0, .05, .57).c("gold")), (0, .01, .06)).anim("open", {"barrels": [(0, (0, 0, 0)), (.3, (38, 0, 0))]})
    if k in (8, 9):
        L = .85 if k == 8 else 1.05
        col = "olive" if k == 8 else "sand"
        bp = (rod((.012, .01, .36), (.09, -.18, .42), .005, 5)).mx().c(m)
        return Obj(prof([(-.06, .0), (.38, .0), (.38, .035), (-.06, .04)], .044, .008).c(col) + pistol_grip(.1, col) + guard(.03, .085, 0) + stock(-.06, .3, .015, .1, col) + box(.03, .03, .12, .008).at(0, .035, -.24).c(d) + prof([(-.02, .035), (.18, .035), (.18, .062), (-.02, .062)], .032, .005).c(m) + barrel(.0105 if k == 8 else .014, .18, L, .05) + cyl(.019 if k == 9 else .014, .08, 8).rx(90).at(0, .05, L - .06).c(d) + scope(.07, .105, .3, .022) + bp).node("bolt", rod((.016, .05, .0), (.055, .035, -.005), .005, 5).c("steel") + ico(.01, 1).at(.057, .034, -.005).c("steel"), (0, .05, 0)).node("magazine", box(.024, .07, .07, .003).at(0, -.07, .12).c(m), (0, 0, .12)).anim("bolt", {"bolt": [(0, (0, 0, 0), (0, 0, 0)), (.15, (0, 0, 60), (0, 0, 0)), (.35, (0, 0, 60), (0, 0, -.08)), (.55, (0, 0, 60), (0, 0, 0)), (.7, (0, 0, 0), (0, 0, 0))]})
    if k == 10:
        return Obj(prof([(-.08, 0), (.24, 0), (.24, .075), (-.08, .07)], .05, .006).c(c) + pistol_grip(.1, d) + guard(.03, .09, 0) + stock(-.08, .24, .03, .1, d) + barrel(.012, .24, .74, .04) + cyl(.017, .06, 8).rx(90).at(0, .04, .7).c(d) + prof([(.24, .0), (.42, .0), (.42, .03), (.24, .03)], .046, .006).c(d) + tube([(0, .075, .12), (0, .12, .15), (0, .12, .24), (0, .075, .27)], .007, 5).c(d) + (rod((.015, .02, .5), (.11, -.18, .56), .006, 5)).mx().c(m)).node("magazine", box(.1, .11, .12, .006).at(.03, -.115, .13).c("olive") + sum(cyl(.005, .05, 6).rx(90).at(.055 + .012 * abs(i - 2) * -.4, -.0 + i * .012, .11) for i in range(5)).c("brass"), (0, 0, .13))
    if k == 11:
        br = sum(cyl(.012, .55, 7).rx(90).at(0, .045, .18).rz(a) for a in range(0, 360, 60)).c(m) + sum(cyl(.065, .02, 12).rx(90).at(0, 0, z) for z in (.2, .42, .68)).c(d)
        return Obj(cyl(.075, .24, 12).rx(90).at(0, 0, -.08).c(c) + box(.12, .1, .16, .01).at(0, -.05, -.2).c("gray") + tube([(0, .06, -.1), (0, .16, -.06), (0, .16, .08), (0, .06, .12)], .012, 6).c(d) + box(.14, .16, .16, .01).at(.15, -.15, -.02).c("olive") + tube([(.12, 0, 0), (.09, .06, .04), (.05, .05, .06)], .018, 4).c("brass") + tube([(0, -.06, -.16), (0, -.16, -.18)], .016, 7).c(d)).node("barrels", br, (0, 0, .2)).anim("fire", {"barrels": [(i * .05, (0, 0, 90 * i)) for i in range(5)]})
    if k in (12, 13):
        L = .72 if k == 12 else 1.05
        return Obj(prof([(-.3, -.08), (-.31, .02), (-.12, .02), (-.02, .035), (L * .62, .035), (L * .62, .012), (.08, .0), (.0, -.01), (-.06, -.03), (-.12, -.035)], .036, .008).c("wood" if k == 12 else "wood_dark") + barrel(.0095 if k == 12 else .012, .0, L, .045) + guard(.0, .07, .0) + (scope(.05, .09, .22, .018) if k == 12 else (prof([(-.02, .04), (.0, .04), (.01, .08), (-.005, .085)], .008).at(.02, 0, 0).c("steel") + sum(pipe(.024, .018, .015, 8).rx(90).at(0, .034, z) for z in (.3, .55)).c("brass") + rod((0, .022, .3), (0, .022, L - .05), .004, 5).c("steel")))).node("bolt", rod((.012, .045, .0), (.05, .03, -.005), .005, 5).c("steel") + ico(.009, 1).at(.05, .03, -.005).c("steel"), (0, .045, 0))
    return Obj(prof([(-.05, 0), (.2, 0), (.2, .055), (-.05, .055)], .036, .005).c(m) + pistol_grip(.1, "wood") + guard(.03, .08, 0) + stock(-.05, .24, .02, .09, "wood") + barrel(.011, .2, .46, .04) + pipe(.018, .011, .006, 9).rx(90).at(0, .04, .22).rep(9, 0, 0, .015).c(m) + tube([(0, .0, .22), (0, -.09, .24)], .016, 7).c("wood") + cyl(.016, .05, 8).rx(90).at(0, .04, .42).c(d)).node("magazine", (cyl(.075, .05, 14).at(0, -.025, 0).rz(90)).at(0, -.06, .13).c(d) + cyl(.02, .055, 8).at(0, -.0275, 0).rz(90).at(0, -.06, .13).c(m), (0, -.02, .13))


@model("gun ranged held heavy explosive", v={"rocket_launcher": dict(k=0), "grenade_launcher": dict(k=1), "flamethrower": dict(k=2), "bazooka": dict(k=3), "harpoon_gun": dict(k=4), "nailgun": dict(k=5), "mortar": dict(k=6)}, pivot="grip", limit=2500)
def heavy_gun(k):
    if k == 0:
        return Obj(pipe(.05, .042, 1.0, 12).rx(90).at(0, .08, -.45).c("olive") + pipe(.075, .045, .12, 12).rx(90).at(0, .08, -.56).c("gunmetal") + pistol_grip(.1, "black") + pistol_grip(.1, "wood", .0, .22) + guard(.03, .08, .02) + box(.02, .05, .1).at(.05, .12, .1).c("black") + pipe(.054, .05, .2, 12).rx(90).at(0, .08, -.15).c("wood")).node("rocket", (cyl(.03, .12, 9).c("gunmetal") + lathe([(.03, .1), (.065, .2), (.06, .28), (.015, .42), (0, .43)], 10).c("moss")).rx(90).at(0, .08, .45), (0, .08, .55))
    if k == 1:
        return Obj(pistol_grip(.1, "black") + guard(.03, .08, 0) + prof([(-.05, 0), (.03, 0), (.03, .08), (-.05, .06)], .04).c("charcoal") + prof([(-.05, .05), (-.05, .0), (-.28, -.05), (-.28, .06)], .034, .006).c("black") + barrel(.03, .16, .4, .045, 10, "charcoal") + pistol_grip(.09, "black", 0, .28)).node("drum", (cyl(.07, .12, 12).c("gunmetal") + cyl(.02, .122, 8).at(0, 0, .042).rad(6).c("olive")).rx(90).at(0, .025, .035), (0, .025, .09)).anim("fire", {"drum": [(0, (0, 0, 0)), (.2, (0, 0, 60))]})
    if k == 2:
        return pistol_grip(.1, "black") + guard(.03, .08, 0) + cyl(.035, .3, 10).rx(90).at(0, .03, -.1).c("red_dark") + barrel(.016, .2, .6, .03, 8) + pipe(.028, .018, .08, 10).rx(90).at(0, .03, .55).c("gunmetal") + (cyl(.06, .26, 10) + dome(.06, 10, 3, .04).at(0, .26, 0)).rx(90).at(0, -.07, .08).c("red") + tube([(0, .03, -.1), (0, .0, -.22), (.06, -.15, -.25)], .012, 6).c("black") + cone(.012, .05, 5).rx(90).at(0, .06, .62).c("glow_orange") + rod((0, .055, .3), (0, .06, .62), .005, 5).c("brass")
    if k == 3:
        return pipe(.06, .05, 1.3, 12).rx(90).at(0, .1, -.6).c("moss") + pipe(.08, .055, .06, 12).rx(90).at(0, .1, .68).c("moss") + pistol_grip(.1, "wood") + guard(.03, .08, .035) + prof([(-.3, -.06), (-.16, -.06), (-.14, .05), (-.32, .05)], .03).c("wood") + box(.01, .06, .06).at(.06, .14, .3).c("black")
    if k == 4:
        return pistol_grip(.1, "black") + guard(.03, .08, 0) + prof([(-.05, 0), (.4, .01), (.4, .04), (-.05, .05)], .04, .008).c("cyan") + rod((0, .055, -.02), (0, .055, .75), .006, 6).c("steel") + cone(.018, .07, 5).rx(90).at(0, .055, .74).c("steel") + tube([(.0, .05, .38), (.06, .05, .2), (.0, .055, .02), (-.06, .05, .2), (0, .05, .38)], .006, 4).c("black") + torus(.05, .012, 10, 5).rz(90).at(0, -.03, .2).c("orange")
    if k == 5:
        return pistol_grip(.12, "orange") + prof([(-.06, 0), (.08, 0), (.08, .07), (-.02, .09), (-.06, .06)], .05, .008).c("orange") + box(.03, .1, .04, .004).at(0, -.07, .08).c("gunmetal") + prof([(-.02, -.14), (.03, -.13), (.09, -.07), (.09, -.04), (.02, -.1), (-.02, -.12)], .02).c("gray") + guard(.02, .06, 0)
    return (cyl(.05, .8, 12, .045).c("olive") + pipe(.055, .04, .05, 12).at(0, .78, 0).c("gunmetal")).rx(25).at(0, .06, 0) + cyl(.18, .04, 12).c("gunmetal") + (rod((0, .45, .28), (.25, 0, .5), .015, 5)).mx().c("gunmetal")


@model("gun scifi laser ranged held", v={"pistol": dict(k=0, g="glow_red"), "pistol_blue": dict(k=0, g="glow_cyan"), "rifle": dict(k=1, g="glow_cyan"), "rifle_red": dict(k=1, g="glow_red"), "plasma": dict(k=2, g="glow_green"), "railgun": dict(k=3, g="glow_blue"), "ray": dict(k=4, g="glow_green"), "saber_blue": dict(k=5, g="glow_blue"), "saber_red": dict(k=5, g="glow_red"), "saber_green": dict(k=5, g="glow_green"), "gravity": dict(k=6, g="glow_orange")}, pivot="grip", limit=2000)
def blaster(k, g):
    if k == 0:
        return pistol_grip(.1, "black") + prof([(-.05, 0), (.12, .0), (.16, .02), (.16, .05), (.02, .065), (-.05, .055)], .036, .008).c("white") + box(.038, .012, .13).at(0, .028, .06).c(g) + barrel(.013, .15, .22, .035, 8) + cyl(.01, .004, 8).rx(90).at(0, .035, .222).c(g) + guard(.028, .08, 0)
    if k == 1:
        return Obj(prof([(-.3, -.06), (-.3, .05), (-.1, .06), (.3, .075), (.38, .05), (.38, .0), (.1, .0), (-.06, -.01), (-.2, -.02)], .046, .01).c("white") + pistol_grip(.1, "black") + guard(.03, .09, 0) + box(.05, .014, .3).at(0, .032, .2).c(g) + barrel(.014, .38, .55, .03, 8) + torus(.02, .006, 10, 4).rx(90).cen(3, 0, 0, .04).at(0, .03, .46).c(g) + box(.02, .03, .12).at(0, .075, .05).c("black") + cyl(.012, .1, 8).rx(90).at(0, .11, .0).c("black")).node("cell", box(.03, .08, .06, .006).at(0, -.07, .14).c("charcoal") + box(.032, .05, .02).at(0, -.06, .14).c(g), (0, 0, .14))
    if k == 2:
        return pistol_grip(.1, "black") + guard(.03, .09, 0) + prof([(-.2, -.02), (-.2, .08), (.12, .1), (.2, .06), (.2, -.0), (.0, .0)], .07, .015).c("slate") + ico(.055, 1).at(0, .06, .12).c(g) + sum(pipe(.05 - i * .006, .03, .025, 10).rx(90).at(0, .035, .2 + i * .05) for i in range(4)).c("gunmetal") + cyl(.028, .2, 8).rx(90).at(0, .035, .2).c(g) + tube([(.03, .06, -.15), (.06, .08, 0), (.03, .05, .15)], .01, 5).mx().c("orange")
    if k == 3:
        return pistol_grip(.1, "black") + guard(.03, .09, 0) + prof([(-.32, -.06), (-.32, .06), (.1, .07), (.18, .05), (.18, .0), (-.06, .0), (-.2, -.03)], .05, .01).c("charcoal") + (box(.014, .035, .7).at(.018, .015, .5)).mx().c("steel") + box(.02, .01, .66).at(0, .028, .5).c(g) + box(.06, .05, .03, .004).cen(4, 0, 0, .19).at(0, .008, .5).c("gunmetal") + cyl(.02, .2, 8).rx(90).at(0, .1, -.05).c("black") + box(.052, .02, .1).at(0, .02, .0).c(g)
    if k == 4:
        return pistol_grip(.1, "red") + ico(.05, 1).sc(1, 1, 1.5).at(0, .04, .03).c("silver") + sum(cyl(.045 - i * .008, .008, 12).rx(90).at(0, .04, .11 + i * .035) for i in range(4)).c("red") + rod((0, .04, .08), (0, .04, .27), .01, 7).c("silver") + ico(.018, 1).at(0, .04, .28).c(g) + guard(.02, .07, .0) + extrude([(-.05, 0), (.02, 0), (-.05, .06)], .008).ry(-90).at(0, .085, 0).c("red")
    if k == 5:
        return cyl(.017, .24, 10).at(0, -.12, 0).c("steel") + (pipe(.02, .016, .02, 10).at(0, .1, 0) + pipe(.02, .016, .012, 10).rep(4, 0, .024, 0).at(0, -.1, 0)).c("black") + box(.008, .02, .012).at(0, .04, .018).c("red") + Mesh() + (cyl(.014, .9, 8).at(0, .12, 0) + dome(.014, 8, 2, .02).at(0, 1.02, 0)).c(g)
    return pistol_grip(.1, "black") + prof([(-.18, -.02), (-.18, .08), (.15, .09), (.22, .05), (.22, .0), (.0, .0)], .09, .02).c("white") + ico(.04, 1).at(0, .045, .34).c(g) + sum(tube([(0, .045 + .05, .2), (0, .045 + .11, .3), (0, .045 + .06, .42)], [.014, .012, .005], 5).at(0, -.045, 0).rz(a).at(0, .045, 0) for a in (0, 120, 240)).c("orange") + guard(.03, .09, 0) + box(.094, .02, .12).at(0, .03, -.05).c(g)


@model("grenade explosive throwable held", v={n: dict(k=i) for i, n in enumerate(("frag", "smoke", "flash", "sticky", "dynamite", "c4", "mine", "claymore", "nuke", "tnt_bundle", "sci_orb"))}, pivot="center")
def explosive(k):
    pin = cyl(.013, .02, 7).at(0, .045, 0).c("gunmetal") + beam((0, .068, -.005), (0, .0, .042), .01, .004).c("gray") + torus(.012, .002, 9, 4).rx(90).at(-.025, .058, 0).c("steel")
    if k == 0:
        return lathe([(0, -.048), (.022, -.045), (.035, -.02), (.035, .015), (.022, .042), (0, .046)], 8).c("olive") + box(.004, .06, .073).at(0, -.03, 0).rad(4).c("moss") + pin
    if k in (1, 2):
        return cyl(.026, .1, 10).at(0, -.05, 0).c("gray" if k == 1 else "charcoal") + pipe(.0272, .02, .018, 10).at(0, .01, 0).c("yellow" if k == 1 else "white") + pin.at(0, .008, 0)
    if k == 3:
        return ico(.038, 1).c("black") + ico(.02, 0).at(0, .03, .0).rad(1).c("glow_green") + cone(.007, .02, 5).at(0, .036, 0).rx(90).rad(6).c("glow_green")
    if k in (4, 9):
        s = cyl(.016, .18, 9).at(0, -.09, 0).c("red") + cyl(.0163, .012, 9).at(0, -.03, 0).c("cream")
        f = tube([(0, .09, 0), (.005, .12, .005), (.02, .135, .01)], .003, 4).c("cream")
        if k == 4:
            return s + f + ico(.007, 0).at(.021, .137, .01).c("glow_orange")
        return s + s.at(.033, 0, 0).rad(6) + (pipe(.054, .048, .014, 12).at(0, .03, 0) + pipe(.054, .048, .014, 12).at(0, -.05, 0)).c("black") + box(.05, .08, .02, .003).at(0, -.05, .058).c("charcoal") + text("0:07", .018, .004).at(0, .002, .07).c("glow_red") + tube([(-.02, .03, .06), (-.03, .11, .03), (0, .09, 0)], .003, 4).c("blue") + tube([(.02, .03, .06), (.03, .12, .02), (.03, .09, 0)], .003, 4).c("yellow")
    if k == 5:
        return box(.14, .05, .2, .006).at(0, -.025, 0).c("cream") + box(.144, .052, .02).at(0, -.026, .06).mz().c("black") + box(.06, .015, .07, .003).at(0, .024, 0).c("charcoal") + box(.04, .003, .02).at(0, .039, -.012).c("glow_red") + (tube([(.03, .03, .02), (.055, .045, .04), (.05, .02, .08)], .003, 4).c("red") + tube([(-.03, .03, .02), (-.05, .05, .0), (-.05, .02, -.07)], .003, 4).c("blue"))
    if k == 6:
        return cyl(.15, .06, 14, .13).c("olive") + cyl(.07, .02, 12).at(0, .058, 0).c("moss") + cyl(.02, .02, 8).at(0, .075, 0).c("glow_red") + box(.03, .02, .02).at(0, .05, .12).rad(6).c("moss")
    if k == 7:
        return loft([[(x, y, -.0 + abs(x) ** 2 * 1.5 + z) for x, z in ((-.11, 0), (0, 0), (.11, 0), (.11, .03), (0, .03), (-.11, .03))] for y in (.06, .16)]).c("olive") + rod((.06, .06, .02), (.09, 0, .06), .004, 4).mx().c("black") + rod((.06, .06, .02), (.09, 0, -.03), .004, 4).mx().c("black") + box(.03, .015, .02).at(0, .16, .015).c("black") + text("FRONT", .025, .004).ry(180).at(0, .1, -.002).c("yellow")
    if k == 8:
        return lathe([(0, -.9), (.3, -.75), (.4, -.4), (.4, .3), (.25, .75), (.2, .9)], 12).c("olive") + pipe(.41, .38, .1, 12).at(0, -.1, 0).c("yellow") + (extrude([(.2, .4), (.45, .7), (.45, 1.1), (.2, 1.0)], .03)).rad(4).c("moss") + pipe(.42, .38, .25, 12).at(0, .9, 0).c("moss") + extrude(ngon(3, .14, 0), .02).at(0, .15, .4).c("yellow")
    return ico(.045, 1).c("gunmetal") + torus(.046, .006, 16, 4).c("glow_cyan") + torus(.046, .004, 16, 4).rx(90).c("glow_cyan") + cyl(.012, .012, 8).at(0, .04, 0).c("red")


@model("ammo shooter pickup", v={n: dict(k=i) for i, n in enumerate(("bullet", "shell", "sniper_round", "rocket", "box_pistol", "box_rifle", "box_shells", "crate", "belt", "energy", "arrow_bundle"))}, limit=2500)
def ammo(k):
    bl = lambda r, h, c="copper": cyl(r, h * .65, 9).c("brass") + lathe([(r * .92, h * .65), (r * .85, h * .8), (0, h)], 9).c(c)
    if k == 0:
        return bl(.006, .03)
    if k == 1:
        return cyl(.0105, .012, 10).c("brass") + cyl(.01, .055, 10).at(0, .01, 0).c("red")
    if k == 2:
        return cyl(.0075, .055, 9).c("brass") + cyl(.0075, .01, 9, .005).at(0, .055, 0).c("brass") + lathe([(.005, .065), (.0048, .08), (0, .1)], 9).c("copper")
    if k == 3:
        return lathe([(.03, 0), (.03, .3), (.065, .38), (.06, .46), (0, .62)], 10).c("moss") + extrude([(.02, 0), (.09, -.03), (.09, .06), (.02, .1)], .006).rad(4).c("gunmetal") + pipe(.034, .02, .03, 10).at(0, .28, 0).c("yellow")
    if k in (4, 5, 6):
        c, it = {4: ("blue", bl(.009, .045)), 5: ("olive", bl(.008, .08)), 6: ("red", cyl(.0165, .015, 8).c("brass") + cyl(.016, .06, 8).at(0, .01, 0).c("red_dark"))}[k]
        s = .036 if k == 6 else .022
        n = 4 if k == 6 else 7
        return (box(.18, .06, .006).at(0, 0, .055).mz() + box(.006, .06, .11).at(.087, 0, 0).mx() + box(.18, .005, .11)).c(c) + box(.17, .02, .1).at(0, .005, 0).c("charcoal") + it.cen(n, s).cen(3 if k == 6 else 4, 0, 0, s).at(0, .02, 0) + box(.18, .005, .11).at(0, 0, .0).rx(-110).at(0, .06, -.1).c(c)
    if k == 7:
        return Obj(box(.6, .28, .3, .01).c("olive") + box(.61, .04, .31).at(0, .05, 0).c("moss") + text("AMMO", .08, .01).at(0, .13, .15).c("yellow") + tube([(.3, .18, -.06), (.34, .18, -.06), (.34, .18, .06), (.3, .18, .06)], .01, 5).mx().c("black")).node("lid", box(.62, .05, .32, .01).at(0, .28, 0).c("olive") + box(.05, .07, .015).at(.18, .24, .16).mx().c("gunmetal"), (0, .28, -.15)).anim("open", {"lid": [(0, (0, 0, 0)), (.4, (-105, 0, 0))]})
    if k == 8:
        return sum((bl(.008, .07).rx(90).at(0, 0, -.03) + box(.02, .006, .012).at(0, -.003, -.01).c("gunmetal")).rz(math.sin(i * .5) * 20).at(-.2 + i * .021, .012 + .03 * math.sin(i * .5) ** 2, 0) for i in range(20))
    if k == 9:
        return box(.1, .16, .06, .01).c("charcoal") + box(.07, .1, .064).at(0, .03, 0).c("glow_cyan") + box(.05, .02, .04).at(0, .16, 0).c("copper") + box(.102, .01, .062).cen(1).rep(3, 0, .03, 0).at(0, .05, 0).c("charcoal")
    a = cyl(.005, .7, 5).c("wood_light") + cone(.012, .05, 4).at(0, .7, 0).c("iron") + extrude([(0, 0), (.022, .02), (.022, .1), (0, .12)], .002).rad(3).at(0, .02, 0).c("white")
    return (a + sum(a.at(math.sin(i * 1.05) * .02, i % 2 * .02, math.cos(i * 1.05) * .02) for i in range(6)) + (torus(.028, .006, 9, 4).at(0, .3, 0) + torus(.028, .006, 9, 4).at(0, .5, 0)).c("leather")).rx(90).at(0, .04, -.35)


@model("gear survival military pickup equipment", v={n: dict(k=i) for i, n in enumerate(("medkit", "bandage", "syringe", "pills", "helmet", "vest", "gas_mask", "binoculars", "radio", "flashlight", "compass", "canteen", "parachute", "jerrycan", "toolbox", "map", "goggles", "dog_tag", "rations", "matches", "lighter", "backpack_military", "sleeping_bag", "detonator", "handcuffs", "metal_detector"))}, limit=2500)
def gear(k):
    cross = lambda s: box(s, s / 3, .01).at(0, -s / 6, 0) + box(s / 3, s, .01).at(0, -s / 2, 0)
    if k == 0:
        return box(.36, .26, .13, .02).c("white") + cross(.14).at(0, .13, .065).c("red") + tube([(-.06, .25, 0), (-.06, .3, 0), (.06, .3, 0), (.06, .25, 0)], .01, 5).c("red") + box(.365, .012, .135).at(0, .18, 0).c("lightgray")
    if k == 1:
        return cyl(.04, .07, 12).at(0, -.035, 0).rz(90).at(0, .04, 0).c("white") + cyl(.012, .072, 8).at(0, -.036, 0).rz(90).at(0, .04, 0).c("cream") + box(.07, .003, .09).at(0, 0, .04).c("white") + (box(.03, .004, .01) + box(.01, .004, .03)).at(0, .003, .06).c("red")
    if k == 2:
        return (cyl(.012, .08, 9).c("glass") + cyl(.01, .05, 9).at(0, .005, 0).c("glow_green") + cyl(.002, .05, 5).at(0, -.05, 0).c("steel") + cyl(.005, .04, 6).at(0, .08, 0).c("white") + cyl(.013, .004, 9).at(0, .118, 0).c("white") + box(.04, .004, .012).at(0, .08, 0).c("white")).rz(90).at(0, .015, 0)
    if k == 3:
        return cyl(.03, .07, 11).c("orange") + cyl(.032, .022, 11).at(0, .07, 0).c("white") + pipe(.0308, .028, .035, 11).at(0, .015, 0).c("white") + (cyl(.006, .012, 7).rz(90).at(.05, .006, .03) + cyl(.006, .012, 7).rz(90).ry(60).at(.06, .006, -.01)).c("red")
    if k == 4:
        return lathe([(.15, 0), (.145, .02), (.135, .1), (.09, .16), (0, .18)], 12).sc(1, 1, 1.15).c("olive") + box(.09, .02, .06).at(0, .035, .16).c("moss") + tube([(.14, .02, 0), (.09, -.1, .06), (0, -.13, .08)], .008, 4).mx().c("black") + pipe(.146, .13, .025, 12).sc(1, 1, 1.15).at(0, .03, 0).c("moss")
    if k == 5:
        return sect([(-.12, 0, .5, .4, .34), (.1, 0, .5, .4, .34), (.14, .05, .42, .34, .28)], .15).c("olive") + (box(.08, .12, .05, .01).cen(4, .095).at(0, .06, .14)).c("moss") + box(.1, .04, .24).at(.11, .49, 0).mx().c("olive") + box(.2, .08, .03).at(0, .32, .13).c("black")
    if k == 6:
        return ico(.12, 1).sc(.95, 1.15, 1).at(0, .14, 0).c("black") + cyl(.045, .02, 12).rx(90).at(.05, .17, .095).mx().c("glass_dark") + pipe(.05, .042, .03, 12).rx(90).at(.05, .17, .09).mx().c("gunmetal") + cyl(.035, .06, 10).rx(90).at(0, .08, .09).c("gunmetal") + cyl(.04, .05, 10).rz(-60).rx(20).at(.06, .06, .08).mx().c("olive")
    if k == 7:
        return (cyl(.025, .14, 10).rx(90).at(.032, .04, -.07) + cyl(.034, .05, 10).rx(90).at(.034, .04, .04) + cyl(.03, .02, 10).rx(90).at(.032, .04, -.08)).mx().c("charcoal") + box(.03, .02, .08).at(0, .035, 0).c("black") + cyl(.03, .002, 10).rx(90).at(.034, .04, .09).mx().c("glass_blue")
    if k == 8:
        return box(.07, .16, .04, .006).c("olive") + cyl(.006, .14, 5).at(-.02, .16, 0).c("black") + cyl(.01, .015, 7).at(.02, .16, 0).c("black") + box(.045, .03, .004).at(0, .11, .02).c("glow_green") + box(.045, .008, .004).rep(5, 0, .012, 0).at(0, .03, .02).c("black") + box(.012, .05, .012).at(-.038, .07, 0).c("red")
    if k == 9:
        return (cyl(.018, .14, 10).c("black") + cyl(.018, .03, 10, .028).at(0, .14, 0).c("black") + cyl(.028, .02, 10).at(0, .17, 0).c("black") + cyl(.025, .003, 10).at(0, .189, 0).c("glow_white") + box(.01, .02, .006).at(0, .1, .017).c("red")).rx(90).at(0, .028, -.1)
    if k == 10:
        return cyl(.05, .016, 14).c("brass") + cyl(.043, .018, 14).c("white") + box(.006, .003, .035).at(0, .018, .0175).c("red") + box(.006, .003, .035).at(0, .018, -.0175).c("blue_dark") + torus(.012, .003, 9, 4).at(0, .008, -.06).c("brass") + text("N", .01, .002).rx(-90).at(0, .018, -.028).c("black")
    if k == 11:
        return cyl(.09, .06, 14).at(0, -.03, 0).rx(90).at(0, .1, 0).c("olive") + pipe(.092, .08, .02, 14).at(0, -.01, 0).rx(90).at(0, .1, 0).c("moss") + cyl(.02, .04, 8).at(0, .185, 0).c("black") + tube([(-.09, .1, 0), (-.13, .24, 0), (0, .34, 0), (.13, .24, 0), (.09, .1, 0)], .007, 4).c("moss")
    if k == 12:
        m = Mesh()
        n = 12
        for i in range(n):
            a0, a1 = math.tau * i / n, math.tau * (i + 1) / n
            pr = [(2.2, 3.4), (1.9, 4.2), (1.1, 4.8), (0, 5.0)]
            v = [q for r, y in pr for q in ((r * math.sin(a0), y, r * math.cos(a0)), (r * math.sin(a1), y, r * math.cos(a1)))]
            f = [t for j in range(3) for t in ((2 * j, 2 * j + 1, 2 * j + 3), (2 * j, 2 * j + 3, 2 * j + 2))]
            m += Mesh(v, f).c("orange" if i % 2 else "white") + Mesh(v, [t[::-1] for t in f]).c("orange" if i % 2 else "white")
        return m + sum(rod((0, .3, 0), (2.2 * math.sin(a), 3.4, 2.2 * math.cos(a)), .008, 3) for a in np.linspace(0, math.tau, n + 1)[:-1]).c("cream") + box(.4, .5, .2, .04).c("olive")
    if k == 13:
        return box(.34, .44, .16, .03).c("red") + (beam((-.12, .06, .08), (.12, .36, .08), .02, .012) + beam((.12, .06, .08), (-.12, .36, .08), .02, .012)).mz().c("red_dark") + tube([(-.1, .43, 0), (-.08, .5, 0), (.05, .5, 0), (.07, .43, 0)], .014, 5).c("red") + cyl(.025, .06, 8).rz(-30).at(.13, .42, 0).c("black")
    if k == 14:
        return Obj(box(.45, .16, .22, .01).c("red") + box(.02, .04, .005).at(.1, .13, .112).mx().c("steel")).node("lid", extrude([(-.11, 0), (.11, 0), (.07, .06), (-.07, .06)], .45).ry(90).at(0, .16, 0).c("red") + tube([(-.08, .21, 0), (-.08, .27, 0), (.08, .27, 0), (.08, .21, 0)], .01, 5).c("black"), (0, .16, -.11)).anim("open", {"lid": [(0, (0, 0, 0)), (.4, (-100, 0, 0))]})
    if k == 15:
        return sum(loft([[(x0, y0, -.2), (x0 + .1, y1, -.2), (x0 + .1, y1, .2), (x0, y0, .2)], [(x0, y0 + .002, -.2), (x0 + .1, y1 + .002, -.2), (x0 + .1, y1 + .002, .2), (x0, y0 + .002, .2)]]) for x0, y0, y1 in ((-.2, 0, .02), (-.1, .02, 0), (0, 0, .02), (.1, .02, 0))).c("cream") + box(.09, .002, .12).rz(11).at(-.15, .013, -.05).c("grass") + box(.09, .002, .14).rz(-11).at(.15, .013, .05).c("water") + (box(.05, .002, .01).ry(45) + box(.05, .002, .01).ry(-45)).rz(-11).at(-.05, .014, .1).c("red")
    if k == 16:
        return extrude(rrect(.19, .08, .02), .06, .01).at(0, .05, 0).c("black") + extrude(rrect(.16, .055, .015), .066, .008).at(0, .05, .003).c("glass_amber") + torus(.1, .012, 14, 4, 200).ry(170).at(0, .05, -.01).c("olive")
    if k == 17:
        return (extrude(rrect(.03, .05, .012), .002) + extrude(rrect(.03, .05, .012), .002).rz(18).at(.018, -.003, .003)).at(0, .025, 0).c("silver") + tube([(0, .045, 0), (-.05, .1, 0), (-.03, .17, 0), (.04, .17, 0), (.05, .1, 0), (0, .045, 0)], .0015, 3).c("steel")
    if k == 18:
        return box(.18, .05, .12, .004).c("sand") + text("MRE", .03, .003).rx(-90).at(0, .051, .015).c("charcoal") + cyl(.035, .09, 10).at(.14, 0, 0).c("steel") + pipe(.0355, .03, .05, 10).at(.14, .02, 0).c("green")
    if k == 19:
        return box(.055, .015, .035).c("red") + box(.04, .012, .034).at(.03, .0015, 0).c("cream") + (rod((.03, .016, -.01), (.075, .016, -.005), .0015, 4)).c("wood_light") + ico(.003, 0).at(.077, .016, -.005).c("red") + rod((.1, .002, 0), (.07, .002, .04), .0015, 4).c("wood_light") + ico(.003, 0).at(.1, .002, 0).c("red")
    if k == 20:
        return Obj(box(.036, .036, .012, .002).c("silver") + cyl(.007, .012, 7).at(-.004, .036, 0).c("gray") + cone(.005, .022, 5).at(-.004, .048, 0).c("glow_orange")).node("lid", box(.036, .018, .012, .002).rz(110).at(.03, .046, 0).c("silver"), (.018, .036, 0))
    if k == 21:
        return sect([(-.12, 0, .55, .36, .3), (.08, 0, .55, .36, .3), (.13, .04, .45, .3, .22)], .2).c("olive") + box(.22, .22, .09, .02).at(0, .06, .15).c("moss") + box(.08, .24, .16, .02).at(.21, .06, 0).mx().c("moss") + cyl(.07, .42, 10).at(0, -.21, 0).rz(90).at(0, .61, 0).c("sand") + box(.05, .5, .03).at(.1, .03, -.14).mx().c("black")
    if k == 22:
        return cyl(.13, .5, 12).at(0, -.25, 0).rz(90).at(0, .13, 0).c("blue_dark") + (pipe(.135, .12, .03, 12).at(0, -.015, 0).rz(90).at(.13, .13, 0)).mx().c("black") + cyl(.08, .504, 10).at(0, -.252, 0).rz(90).at(0, .13, 0).c("orange")
    if k == 23:
        return Obj(box(.05, .1, .04, .006).c("olive") + cyl(.003, .1, 5).at(.015, .1, 0).c("black")).node("trigger", cyl(.012, .015, 8).at(-.008, .1, 0).c("red"), (-.008, .1, 0))
    if k == 24:
        return (torus(.04, .006, 14, 5).at(.07, .008, 0) + box(.02, .02, .03, .003).at(.03, 0, 0)).mx().c("steel") + sum(torus(.008, .0025, 7, 4).rx(90 * (i % 2)).at(-.016 + i * .016, .01, 0) for i in range(3)).c("steel")
    return rod((0, .05, .55), (0, .95, -.35), .015, 6).c("black") + (pipe(.15, .11, .02, 16).at(0, 0, .6)).c("charcoal") + box(.06, .05, .12, .01).rx(-45).at(0, .7, -.12).c("green") + torus(.05, .01, 10, 5, 200).rx(45).at(0, .96, -.38).c("black") + box(.05, .02, .1).rx(45).at(0, .85, -.32).c("black")
