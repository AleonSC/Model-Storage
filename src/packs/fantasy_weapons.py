"""Swords, axes, bows, staffs, shields and tools, many in six metal tiers (bronze, iron, steel, cobalt, gold, obsidian). Held items have their origin at the grip and point up."""
from kit import *

TIERS = {"bronze": dict(m="bronze", g="wood_dark"), "iron": dict(m="iron", g="leather"), "steel": dict(m="steel", g="leather_dark"),
         "cobalt": dict(m="cobalt", g="navy"), "gold": dict(m="gold", g="maroon"), "obsidian": dict(m="obsidian", g="charcoal", x="glow_purple")}


def blade(w, h, th=.022, tip=.16, base=1.0, y=0):
    """Diamond-section blade rising from y."""
    def ring(s, yy):
        return [(s * w / 2, yy, 0), (0, yy, th / 2 * max(s, .02)), (-s * w / 2, yy, 0), (0, yy, -th / 2 * max(s, .02))]
    return loft([ring(base, y), ring(1, y + h * .12), ring(.86, y + h - tip), ring(.01, y + h)])


def grip(h, r=.016, y=0, c="leather"):
    return cyl(r, h, 8).at(0, y, 0).c(c)


@model("melee held tier blade", v=TIERS, pivot="grip")
def dagger(m, g, x=None):
    return grip(.1, .013, -.05, g) + box(.1, .018, .026, .005).at(0, .05, 0).c(m) + blade(.038, .23, .014, .08, y=.065).c(m) + ico(.018, 1).at(0, -.06, 0).c(x or m)


@model("melee held tier blade", v=TIERS, pivot="grip")
def sword(m, g, x=None):
    return grip(.14, .016, -.07, g) + box(.2, .028, .036, .008).at(0, .07, 0).c(m) + blade(.055, .74, y=.095).c(m) + ico(.028, 1).at(0, -.085, 0).c(x or m) + (box(.012, .5, .026).at(0, .1, 0).c(x) if x else Mesh())


@model("melee held tier blade twohanded", v=TIERS, pivot="grip")
def greatsword(m, g, x=None):
    guard = extrude([(-.17, .03), (-.15, -.01), (.15, -.01), (.17, .03), (.05, .035), (-.05, .035)], .04, .008).at(0, .15, 0)
    return grip(.3, .018, -.15, g) + guard.c(m) + blade(.095, 1.25, .03, .22, 1.15, .18).c(m) + ico(.036, 1).at(0, -.17, 0).c(x or m) + box(.02, .95, .034).at(0, .19, 0).c(x or "darkgray")


@model("melee held tier blade", v=TIERS, pivot="grip")
def scimitar(m, g, x=None):
    out = [(-.022, 0), (.026, 0), (.05, .22), (.085, .42), (.13, .58), (.19, .7), (.06, .56), (.0, .36), (-.018, .16)]
    return grip(.13, .015, -.065, g) + box(.13, .022, .04, .006).at(0, .065, 0).c(m) + extrude(out, .016, .006).at(0, .085, 0).c(m) + ico(.025, 1).at(0, -.075, 0).c(x or m)


def axe_head(w, h, th=.03):
    return extrude([(.01, h * .22), (w * .55, h * .32), (w, h * .5), (w * 1.08, 0), (w, -h * .5), (w * .55, -h * .28), (.01, -h * .22)], th, th * .35)


@model("melee held tier axe", v=TIERS, pivot="grip")
def battleaxe(m, g, x=None):
    return cyl(.018, .85, 8).at(0, -.2, 0).c("wood") + grip(.18, .021, -.1, g) + axe_head(.2, .34).mx().at(0, .5, 0).c(m) + cone(.02, .1, 6).at(0, .65, 0).c(m) + cyl(.03, .12, 8).at(0, .44, 0).c(x or "darkgray")


@model("melee tool held tier axe woodcutting", v=TIERS, pivot="grip")
def hatchet(m, g, x=None):
    return tube([(0, -.12, 0), (.01, .15, 0), (0, .42, 0)], .016, 7).c("wood") + grip(.12, .019, -.09, g).at(.002) + axe_head(.13, .17).at(.005, .36, 0).c(m) + box(.05, .06, .036, .008).at(-.01, .33, 0).c(x or m)


@model("tool held tier mining", v=TIERS, pivot="grip")
def pickaxe(m, g, x=None):
    head = tube([(-.32, -.09, 0), (-.18, .0, 0), (0, .035, 0), (.18, 0, 0), (.32, -.09, 0)], [.004, .022, .03, .022, .004], 4)
    return cyl(.018, .78, 7).at(0, -.18, 0).c("wood") + grip(.15, .021, -.1, g) + head.at(0, .54, 0).c(m) + box(.06, .07, .06, .01).at(0, .53, 0).c(x or m)


@model("melee held tier blunt", v=TIERS, pivot="grip")
def mace(m, g, x=None):
    fl = extrude([(.02, 0), (.055, .03), (.07, .08), (.055, .14), (.02, .17)], .014, .004)
    return cyl(.015, .5, 8).at(0, -.1, 0).c("wood_dark") + grip(.14, .019, -.07, g) + cyl(.032, .17, 8).at(0, .38, 0).c(m) + fl.rad(6).at(0, .38, 0).c(m) + ico(.03, 1).at(0, .57, 0).c(x or m)


@model("melee held tier blunt twohanded", v=TIERS, pivot="grip")
def warhammer(m, g, x=None):
    hd = box(.13, .15, .15, .025).rz(90)
    return cyl(.02, 1.05, 8).at(0, -.25, 0).c("wood") + grip(.25, .024, -.13, g) + (hd.at(.2, .75, 0) + hd.flip("x").at(-.2, .75, 0)).c(m) + box(.2, .1, .1, .01).at(0, .7, 0).c(x or "darkgray") + cone(.025, .1, 6).at(0, .8, 0).c(m)


@model("melee held tier polearm", v=TIERS, pivot="grip")
def spear(m, g, x=None):
    return cyl(.017, 1.9, 7).at(0, -.85, 0).c("wood") + grip(.25, .021, -.12, g) + blade(.075, .3, .024, .2, .5, 1.05).c(m) + cyl(.024, .07, 8).at(0, 1.0, 0).c(x or m)


@model("melee held tier polearm", v=TIERS, pivot="grip")
def halberd(m, g, x=None):
    return cyl(.018, 2.0, 7).at(0, -.8, 0).c("wood_dark") + grip(.25, .022, -.12, g) + axe_head(.2, .32).at(0, 1.08, 0).c(m) + extrude([(0, .05), (-.16, 0), (0, -.05)], .02, .006).at(0, 1.08, 0).c(m) + blade(.05, .34, .022, .2, 1, 1.18).c(m) + cyl(.025, .2, 8).at(0, .98, 0).c(x or m)


@model("armor held tier defense", v=TIERS, pivot="grip")
def shield_kite(m, g, x=None):
    o = [(0, -.48), (.17, -.22), (.27, .08), (.27, .3), (0, .36), (-.27, .3), (-.27, .08), (-.17, -.22)]
    inner = [(px * .84, py * .86 - .005) for px, py in o]
    return extrude(o, .04, .012).c(m) + extrude(inner, .05, .012).c(g) + extrude([(px * .3, py * .3 + .03) for px, py in o], .075, .015).c(x or m) + box(.05, .2, .03).at(0, -.1, -.04).c("leather_dark")


@model("armor held tier defense", v=TIERS, pivot="grip")
def shield_round(m, g, x=None):
    return cyl(.34, .035, 14).rx(90).c(g) + pipe(.36, .3, .055, 14).rx(90).at(0, 0, -.008).c(m) + dome(.09, 10, 3, .07).rx(90).at(0, 0, .035).c(x or m) + box(.05, .2, .03).at(0, -.1, -.03).c("leather_dark")


@model("armor tier defense head", v=TIERS)
def helmet_knight(m, g, x=None):
    h = lathe([(.115, 0), (.125, .06), (.13, .17), (.1, .26), (0, .3)], 10).c(m)
    return h + box(.2, .022, .04).at(0, .15, .105).c("black") + extrude([(-.1, -.02), (.1, -.02), (.07, -.11), (0, -.15), (-.07, -.11)], .03, .008).rx(-8).at(0, .145, .125).c(m) + extrude([(-.13, 0), (.13, 0), (.1, .09), (0, .13), (-.16, .06)], .02).ry(90).at(0, .27, -.01).c(x or g)


@model("armor tier defense body", v=TIERS)
def chestplate(m, g, x=None):
    b = sect([(-.13, .06, .5, .34, .4), (-.09, 0, .56, .38, .46), (.08, 0, .55, .38, .46), (.15, .1, .46, .3, .36)], .2).c(m)
    p = ball(.13, 9, 5, .09).at(.27, .5, 0).mx().c(m)
    return b + p + box(.4, .05, .27, .01).at(0, .0, .01).c(g) + (ico(.04, 1).at(0, .32, .16).c(x) if x else box(.02, .3, .03).at(0, .12, .145).c("darkgray"))


@model("armor tier defense legs", v=TIERS)
def armor_boots(m, g, x=None):
    return (cyl(.065, .28, 8, .08).at(0, .05, 0).c(m) + sect([(-.08, 0, .13, .12), (.04, 0, .13, .13), (.15, 0, .07, .1), (.19, 0, .03, .05)]).c(m) + pipe(.09, .07, .04, 8).at(0, .3, 0).c(x or g)).at(.12, 0, 0).mx()


@model("melee held blade japanese", v={"red": dict(g="red_dark"), "black": dict(g="black"), "glow": dict(g="navy", m="glow_blue")}, pivot="grip")
def katana(g, m="steel"):
    pts = [(-.015, 0), (.015, 0), (.02, .35), (.045, .7), (.03, .74), (.01, .68), (-.012, .35)]
    return box(.026, .26, .032, .006).at(0, -.16, 0).c(g) + cyl(.045, .012, 10).at(0, .1, 0).c("gold") + extrude(pts, .012, .004).at(0, .11, 0).c(m)


@model("melee held blade", pivot="grip")
def rapier():
    return grip(.12, .012, -.07, "black") + blade(.02, .95, .014, .1, y=.05).c("steel") + dome(.06, 10, 3, -.04).at(0, .08, 0).c("gold") + torus(.05, .006, 10, 4, 180).rx(90).rz(-90).at(.02, 0, 0).c("gold") + ico(.018, 1).at(0, -.08, 0).c("gold")


@model("melee held farm reaper horror", pivot="grip")
def scythe():
    return tube([(0, -.8, 0), (.06, -.2, 0), (-.02, .4, 0), (0, 1.0, 0)], .018, 7).c("wood_dark") + extrude(arc2(.75, 90, 160, 8, 0, .27) + arc2(.62, 157, 92, 8, 0, .3), .018, .006).at(0, 0, 0).c("steel") + rod((.05, -.1, 0), (.05, -.1, .15), .014, 6).c("wood")


@model("melee held blunt", v={"wood": dict(k=0), "spiked": dict(k=1), "bone": dict(k=2)}, pivot="grip")
def club(k):
    if k == 2:
        return cyl(.025, .5, 7).at(0, -.1, 0).c("bone") + (ico(.045, 1).at(.03, .42, 0).mx() + ico(.035, 1).at(.025, -.12, 0).mx()).c("bone")
    m = lathe([(.02, -.1), (.02, .1), (.055, .45), (.05, .55), (0, .58)], 8).jit(.004, 2).c("wood_dark")
    return m + (cone(.012, .05, 5).rx(90).at(0, 0, .045).rad(6).rep(3, 0, .08, 0).at(0, .32, 0).c("iron") if k else Mesh())


@model("melee held blunt chain", pivot="grip")
def flail():
    m = cyl(.017, .45, 8).at(0, -.15, 0).c("wood_dark") + cyl(.022, .04, 8).at(0, .29, 0).c("iron")
    for i in range(6):
        m += torus(.018, .005, 8, 4).rx(90).ry(90 * (i % 2)).at(.03 * i, .33 - .003 * i * i, 0).c("iron")
    ball_ = ico(.07, 1) + cone(.015, .05, 5).at(0, .06, 0) + cone(.015, .05, 5).at(0, .06, 0).rx(90).rad(6) + cone(.015, .05, 5).at(0, .06, 0).rx(180)
    return m + ball_.at(.2, .17, 0).c("steel")


@model("melee held polearm ocean", v={"iron": dict(m="iron"), "gold": dict(m="gold")}, pivot="grip")
def trident(m):
    t = blade(.03, .3, .02, .1)
    return cyl(.016, 1.7, 7).at(0, -.8, 0).c("teal" if m == "gold" else "wood") + (t.at(0, 1.0, 0) + t.sc(1, .8, 1).at(.1, .95, 0).mx() + box(.23, .03, .03, .005).at(0, .92, 0)).c(m)


def limb(R, h, n=9):
    return [(R * math.cos(a) - R, h * math.sin(a), 0) for a in np.linspace(-1.35, 1.35, n)]


@model("ranged held archery", v={"wood": dict(w="wood"), "dark": dict(w="wood_dark", h=.75), "elven": dict(w="gold", s="ice"), "magic": dict(w="purple", s="glow_cyan"), "short": dict(w="wood_light", h=.42)}, pivot="grip")
def bow(w, s="cream", h=.62):
    p = limb(.32, h)
    return tube(p, [.006, .011, .015, .018, .02, .018, .015, .011, .006], 6).c(w) + cyl(.024, .12, 7).at(0, -.06, 0).c("leather_dark") + rod(p[0], p[-1], .0025, 4).c(s)


@model("ranged held archery", v={"wood": dict(w="wood", m="iron"), "dark": dict(w="charcoal", m="steel")}, pivot="grip")
def crossbow(w, m):
    b = sect([(-.3, -.05, .02, .05), (-.1, -.03, .03, .05), (.4, 0, .03, .045)], .15).c(w) + box(.035, .13, .05, .008).rx(-15).at(0, -.13, -.08).c(w)
    p = [(x, .035, .38 - x * x * 1.7) for x in np.linspace(-.32, .32, 9)]
    return b + tube(p, [.006, .01, .013, .016, .018, .016, .013, .01, .006], 5).c(m) + tube([p[0], (0, .035, .0), p[-1]], .003, 4).c("cream") + rod((0, .04, 0), (0, .04, .45), .006, 5).c("wood_light") + cone(.012, .04, 5).rx(90).at(0, .04, .45).c(m) + torus(.03, .006, 8, 4).rz(90).at(0, -.05, .0).c(m)


@model("ranged ammo archery", v={"iron": dict(m="iron"), "fire": dict(m="glow_orange"), "gold": dict(m="gold"), "poison": dict(m="lime")}, pivot="center")
def arrow(m):
    return cyl(.005, .7, 5).at(0, -.35, 0).c("wood_light") + blade(.028, .06, .01, .05, .8, .34).c(m) + extrude([(0, 0), (.022, .02), (.022, .1), (0, .12)], .002).rad(3).at(0, -.34, 0).c("red")


@model("ranged ammo archery container")
def quiver():
    m = pipe(.07, .055, .5, 8).c("leather") + cyl(.06, .03, 8).c("leather_dark") + (pipe(.076, .06, .04, 8).at(0, .46, 0) + pipe(.076, .06, .04, 8).at(0, .1, 0)).c("leather_dark")
    for i in range(6):
        m += (cyl(.005, .6, 4).c("wood_light") + extrude([(0, 0), (.022, .02), (.022, .1), (0, .12)], .002).rad(3).at(0, .48, 0).c("red" if i % 2 else "white")).at(math.sin(i) * .03, .03, math.cos(i * 1.7) * .03)
    return m


GEMS = {"fire": dict(g="glow_orange", w="wood_dark"), "ice": dict(g="glow_cyan", w="ice"), "nature": dict(g="glow_green", w="wood"), "arcane": dict(g="glow_purple", w="navy"), "holy": dict(g="glow_yellow", w="white"), "blood": dict(g="glow_red", w="black")}


@model("magic held wizard", v=GEMS, pivot="grip")
def staff(g, w):
    claw = tube([(.02, 0, 0), (.075, .06, 0), (.07, .14, 0), (.03, .2, 0)], [.014, .012, .01, .003], 5).rad(4)
    return tube([(0, -.9, 0), (.015, -.3, 0), (-.01, .3, 0), (0, .8, 0)], [.018, .02, .02, .024], 7).c(w) + claw.at(0, .78, 0).c("gold") + ico(.05, 1).at(0, .9, 0).c(g) + cyl(.028, .04, 8).at(0, .74, 0).c("gold")


@model("magic held wizard", v=GEMS, pivot="grip")
def wand(g, w):
    return tube([(0, -.08, 0), (0, .05, 0), (.005, .2, 0), (0, .3, 0)], [.013, .011, .008, .006], 6).c(w) + ico(.018, 0).at(0, .315, 0).c(g) + cyl(.015, .02, 7).at(0, .04, 0).c("gold") + ico(.015, 0).at(0, -.085, 0).c("gold")


@model("magic held wizard book", v=GEMS, pivot="grip")
def spellbook(g, w):
    pg = loft([[(0, 0, z), (.02, .03, z), (.1, .035, z), (.19, .015, z), (.19, 0, z)] for z in (-.13, .13)]).mx().c("cream")
    return pg.at(0, .01, 0) + box(.41, .012, .29, .004).c(w) + (box(.05, .003, .16).at(-.1, .045, 0) + torus(.05, .005, 12, 4).at(.1, .044, 0)).c(g)


@model("ranged held throwing", v={"star": dict(k=0), "kunai": dict(k=1), "axe": dict(k=2), "boomerang": dict(k=3), "bomb": dict(k=4), "molotov": dict(k=5)}, pivot="center")
def thrown(k):
    if k == 0:
        return extrude(star(4, .07, .025), .008, .003).c("steel") + pipe(.015, .008, .01, 8).rx(90).at(0, 0, -.005).c("darkgray")
    if k == 1:
        return blade(.04, .15, .012, .1, .5).c("gunmetal") + cyl(.008, .1, 6).at(0, -.1, 0).c("red_dark") + torus(.015, .004, 8, 4).rx(90).at(0, -.112, 0).c("gunmetal")
    if k == 2:
        return cyl(.012, .3, 6).at(0, -.18, 0).c("wood") + axe_head(.09, .12, .02).at(0, .09, 0).c("iron")
    if k == 3:
        return extrude([(-.2, -.12), (-.17, -.15), (0, .06), (.17, -.15), (.2, -.12), (.03, .13), (-.03, .13)], .015, .005).c("wood_light").cif("red", lambda x, y, z: abs(x) > .11)
    if k == 4:
        return ico(.09, 2).c("black") + cyl(.03, .03, 8).at(0, .08, 0).c("gunmetal") + tube([(0, .1, 0), (.01, .14, 0), (.04, .16, 0)], .005, 5).c("cream") + ico(.015, 0).at(.043, .165, 0).c("glow_orange")
    return lathe([(.04, 0), (.042, .02), (.042, .13), (.015, .18), (.015, .23)], 9).at(0, -.1, 0).c("glass_green") + cyl(.037, .09, 9).at(0, -.095, 0).c("glass_amber") + box(.02, .08, .02).jit(.006, 1).at(0, .11, 0).c("cream") + cone(.02, .06, 5).at(0, .18, 0).c("glow_orange")


@model("display storage", v={"empty": dict(), "full": dict(full=1)})
def weapon_rack(full=0):
    m = (box(.08, 1.3, .08, .01).at(.75, 0, 0).mx() + box(.1, .06, .5, .01).at(.75, 0, 0).mx() + box(1.6, .08, .05, .01).at(0, 1.1, .04) + box(1.6, .1, .12, .01).at(0, .25, .06)).c("wood")
    if full:
        for i, w in enumerate((sword("steel", "leather"), battleaxe("iron", "leather"), spear("bronze", "wood_dark"), mace("steel", "leather_dark"), sword("gold", "maroon"))):
            m += w.at(0, -w.lo[1], 0).rx(-6).at(-.55 + i * .27, .33, .12)
    return m
