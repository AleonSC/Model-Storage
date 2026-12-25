"""Low-poly people, heroes and monsters, about 1.8 m tall. Every one has separate jointed parts (torso, head, arm_/forearm_/leg_/shin_ l and r) and walk, run, idle, attack, jump, wave, sit and die animations. Hold an item by parenting it to forearm_r."""
from kit import *


def sw(a, t):
    return [(0, (a, 0, 0)), (t, (-a, 0, 0)), (2 * t, (a, 0, 0))]


def animate(o, zombie=False):
    """Clips shared by every humanoid. All loop except attack, jump and die."""
    z = (0, 0, 0)
    knee = lambda t, a, b, first: [(0, (b, 0, 0)), (t * .5, (a, 0, 0)), (t, (b, 0, 0)), (2 * t, (b, 0, 0))] if first else [(0, (b, 0, 0)), (t, (b, 0, 0)), (t * 1.5, (a, 0, 0)), (2 * t, (b, 0, 0))]
    arms = {"arm_l": [(0, (-85, 0, 4)), (.5, (-78, 0, 4)), (1, (-85, 0, 4))], "arm_r": [(0, (-78, 0, -4)), (.5, (-85, 0, -4)), (1, (-78, 0, -4))], "forearm_l": [(0, (-5, 0, 0)), (1, (-5, 0, 0))], "forearm_r": [(0, (-12, 0, 0)), (1, (-12, 0, 0))]}
    walk = {"leg_l": sw(28, .5), "leg_r": sw(-28, .5), "shin_l": knee(.5, 42, 4, True), "shin_r": knee(.5, 42, 4, False), "hips": [(t, z, (0, -.07 if i % 2 == 0 else 0, 0)) for i, t in enumerate((0, .25, .5, .75, 1))], "torso": [(0, (2, 4, 0)), (.5, (2, -4, 0)), (1, (2, 4, 0))]}
    walk |= arms if zombie else {"arm_l": sw(-26, .5), "arm_r": sw(26, .5), "forearm_l": [(0, (-16, 0, 0)), (1, (-16, 0, 0))], "forearm_r": [(0, (-16, 0, 0)), (1, (-16, 0, 0))]}
    o.anim("walk", walk)
    o.anim("run", {"leg_l": sw(46, .28), "leg_r": sw(-46, .28), "shin_l": knee(.28, 85, 15, True), "shin_r": knee(.28, 85, 15, False), "torso": [(0, (12, 7, 0)), (.28, (12, -7, 0)), (.56, (12, 7, 0))],
                  "arm_l": sw(-48, .28), "arm_r": sw(48, .28), "forearm_l": [(0, (-80, 0, 0)), (.56, (-80, 0, 0))], "forearm_r": [(0, (-80, 0, 0)), (.56, (-80, 0, 0))]})
    idle = {"torso": [(0, z), (1.2, (1.5, 0, 0)), (2.4, z)], "head": [(0, z), (1.2, (-1.5, 3, 0)), (2.4, z)]}
    idle |= arms if zombie else {"arm_l": [(0, (0, 0, 5)), (1.2, (0, 0, 8)), (2.4, (0, 0, 5))], "arm_r": [(0, (0, 0, -5)), (1.2, (0, 0, -8)), (2.4, (0, 0, -5))]}
    o.anim("idle", idle)
    o.anim("attack", {"arm_r": [(0, z), (.18, (-165, 0, -10)), (.32, (-35, 0, 12)), (.6, z)], "forearm_r": [(0, (-15, 0, 0)), (.18, (-60, 0, 0)), (.32, (-5, 0, 0)), (.6, (-15, 0, 0))], "torso": [(0, z), (.18, (-6, 22, 0)), (.32, (14, -24, 0)), (.6, z)], "leg_l": [(0, z), (.32, (-18, 0, 0)), (.6, z)]})
    o.anim("jump", {"hips": [(0, z, z), (.15, z, (0, -.12, 0)), (.45, z, (0, .75, 0)), (.75, z, (0, 0, 0)), (.85, z, (0, -.08, 0)), (1, z, z)], "leg_l": [(0, z), (.15, (-30, 0, 0)), (.45, (-20, 0, 0)), (.85, (-25, 0, 0)), (1, z)], "leg_r": [(0, z), (.15, (-30, 0, 0)), (.45, (12, 0, 0)), (.85, (-25, 0, 0)), (1, z)], "shin_l": [(0, z), (.15, (55, 0, 0)), (.45, (50, 0, 0)), (.85, (45, 0, 0)), (1, z)], "shin_r": [(0, z), (.15, (55, 0, 0)), (.45, (30, 0, 0)), (.85, (45, 0, 0)), (1, z)], "arm_l": [(0, z), (.15, (35, 0, 10)), (.45, (-140, 0, 15)), (1, z)], "arm_r": [(0, z), (.15, (35, 0, -10)), (.45, (-140, 0, -15)), (1, z)]})
    o.anim("wave", {"arm_r": [(0, z), (.3, (0, 0, -140)), (1.5, (0, 0, -140)), (1.8, z)], "forearm_r": [(0, z), (.3, (0, 0, -10)), (.6, (0, 0, 35)), (.9, (0, 0, -10)), (1.2, (0, 0, 35)), (1.5, (0, 0, -10)), (1.8, z)], "head": [(0, z), (.3, (0, 0, 6)), (1.5, (0, 0, 6)), (1.8, z)]})
    o.anim("sit", {"hips": [(0, z, (0, -.42, 0)), (2, z, (0, -.42, 0))], "leg_l": [(0, (-88, 0, 0)), (2, (-88, 0, 0))], "leg_r": [(0, (-88, 0, 0)), (2, (-88, 0, 0))], "shin_l": [(0, (86, 0, 0)), (2, (86, 0, 0))], "shin_r": [(0, (86, 0, 0)), (2, (86, 0, 0))], "arm_l": [(0, (-30, 0, 4)), (2, (-30, 0, 4))], "arm_r": [(0, (-30, 0, -4)), (2, (-30, 0, -4))], "forearm_l": [(0, (-40, 0, 0)), (2, (-40, 0, 0))], "forearm_r": [(0, (-40, 0, 0)), (2, (-40, 0, 0))]})
    return o.anim("die", {"hips": [(0, z, z), (.3, (-15, 0, 0), (0, -.1, 0)), (.7, (-90, 0, 0), (0, -.78, -.2)), (2, (-90, 0, 0), (0, -.78, -.2))], "arm_l": [(0, z), (.5, (-60, 0, 40)), (.8, (-10, 0, 55)), (2, (-10, 0, 55))], "arm_r": [(0, z), (.5, (-60, 0, -40)), (.8, (-10, 0, -45)), (2, (-10, 0, -45))], "shin_l": [(0, z), (.4, (40, 0, 0)), (.8, (12, 0, 0)), (2, (12, 0, 0))]})


def hair(style, c):
    base = dome(.142, 9, 3, .15).at(0, 1.665, -.012) + box(.27, .12, .12, .03).at(0, 1.56, -.085)
    if style == "short":
        top = base + box(.24, .05, .06, .02).at(0, 1.72, .11)
    elif style == "long":
        top = base + box(.28, .38, .1, .04, .85).at(0, 1.33, -.1) + box(.05, .3, .1, .02).at(.128, 1.4, -.03).mx() + box(.22, .05, .05, .02).at(.02, 1.73, .11)
    elif style == "bun":
        top = base + ico(.075, 1).at(0, 1.80, -.09) + box(.24, .04, .05, .015).at(0, 1.735, .11)
    elif style == "pony":
        top = base + tube([(0, 1.72, -.13), (0, 1.70, -.22), (0, 1.52, -.24), (0, 1.36, -.2)], [.035, .055, .05, .012], 6) + box(.24, .04, .05, .015).at(0, 1.735, .11)
    elif style == "spiky":
        top = base + sum(cone(.05, .15, 5).rx(a).rz(b).at(math.sin(math.radians(-b)) * .1, 1.77, math.sin(math.radians(a)) * .1) for a, b in ((0, 0), (40, 0), (-40, 0), (0, 40), (0, -40), (35, 35), (35, -35), (-35, 35), (-35, -35)))
    elif style == "mohawk":
        top = extrude([(.12, 1.72), (.13, 1.86), (.03, 1.94), (-.1, 1.9), (-.17, 1.76), (-.14, 1.6), (0, 1.74)], .04, .01).ry(-90)
    elif style == "afro":
        top = ico(.21, 1).at(0, 1.73, -.05)
    elif style == "bald":
        return Mesh()
    return top.c(c)


BEARD = extrude([(-.1, .06), (.1, .06), (.09, -.06), (0, -.13), (-.09, -.06)], .07, .015).at(0, 1.56, .1)


def human(skin="skin1", shirt="blue", pants="navy", shoes="wood_dark", hr="hair_brown", style="short", sleeves=1, skirt=None, beard=None, fat=1.0, eyes="black", gloves=None, belt=None,
          head=None, torso=None, arm=None, leg=None, back=None, zombie=False, s=1.0, wide=1.0, hs=1.0, face=True):
    """Build a person. head/torso/arm/leg/back are extra meshes in model space (arm/leg: left side, mirrored)."""
    e = lambda m: m if m is not None else Mesh()
    o = Obj()
    f, w = fat, wide
    hips = box(.30 * f * w, .16, .19 * f, .035).at(0, .84, 0).c(pants)
    if belt:
        hips += box(.31 * f * w, .05, .2 * f, .01).at(0, .975, 0).c(belt) + box(.06, .055, .02).at(0, .972, .1 * f).c("gold")
    if skirt:
        hips += lathe([(.27 * f, .5), (.17 * f, 1.0)], 9).sc(w, 1, .85).c(skirt)
    o.node("hips", hips, (0, .92, 0))
    body = sect([(-.10 * f, .99, 1.42, .27 * f, .34), (-.02, .97, 1.46, .32 * f, .40), (.05, .97, 1.44, .32 * f, .38), (.11 * f, 1.0, 1.36, .26 * f, .3)], .2).sc(w, 1, 1).c(shirt)
    o.node("torso", body + cyl(.055, .1, 7).at(0, 1.43, -.005).c(skin) + e(torso) + e(back), (0, .98, 0), "hips")
    hd = box(.255 * hs, .27 * hs, .25 * hs, .06, 1.04).at(0, 1.5, 0).c(skin)
    if face:
        hd += box(.032, .042, .012).at(.058 * hs, 1.625, .125 * hs).mx().c(eyes) + box(.03, .04, .03, .008).at(0, 1.585, .128 * hs).c(skin) + box(.022 * hs, .055, .05).at(.13 * hs, 1.59, -.005).mx().c(skin)
    if beard:
        hd += BEARD.c(beard)
    o.node("head", hd + (hair(style, hr).at(0, -1.5, 0).sc(hs).at(0, 1.5, 0) if style != "bald" else Mesh()) + e(head), (0, 1.48, 0), "torso")
    sx = .235 * w * max(1, (1 + f) / 2)
    ex = {"arm": e(arm), "leg": e(leg)}
    split = lambda m, y, above: _part(m, lambda c: (c[1] >= y) == above)
    for q, n in ((1, "l"), (-1, "r")):
        fl = (lambda m: m) if q > 0 else (lambda m: m.flip("x") if m else m)
        up = tube([(0, 0, 0), (.012, -.14, 0), (.015, -.27, 0)], [.065 * f, .052 * f, .046], 7).c(shirt if sleeves else skin) + ico(.07 * f, 1).c(shirt)
        lo = tube([(.015, -.27, 0), (.018, -.4, .012), (.018, -.49, .02)], [.046, .042, .034], 7).c(shirt if sleeves == 1 else skin) + box(.062, .1, .075, .018).at(.018, -.58, .025).c(gloves or skin)
        o.node(f"arm_{n}", fl(up.at(sx, 1.38, 0) + split(ex["arm"], 1.11, True)), (q * sx, 1.38, 0), "torso")
        o.node(f"forearm_{n}", fl(lo.at(sx, 1.38, 0) + split(ex["arm"], 1.11, False)), (q * (sx + .015), 1.11, 0), f"arm_{n}")
        hx = .085 * w * (1 + (f - 1) * .5)
        th = tube([(0, .9, 0), (.004, .68, .005), (.004, .48, 0)], [.088 * f, .075, .06], 7).c(pants)
        sh = tube([(.004, .48, 0), (.004, .3, -.008), (.004, .08, 0)], [.06, .057, .045], 7).c(pants) + sect([(-.07, 0, .1, .1), (.03, 0, .105, .105), (.12, 0, .07, .1), (.165, 0, .03, .06)], .2).c(shoes)
        o.node(f"leg_{n}", fl(th.at(hx, 0, 0) + split(ex["leg"], .48, True)), (q * hx, .9, 0), "hips")
        o.node(f"shin_{n}", fl(sh.at(hx, 0, 0) + split(ex["leg"], .48, False)), (q * (hx + .004), .48, 0), f"leg_{n}")
    animate(o, zombie)
    return resize(o, s) if s != 1 else o


def _part(m, keep):
    if not m:
        return m
    k = np.array([keep(c) for c in m.v[m.f].mean(1)])
    return Mesh(m.v, m.f[k], m.col[k], m.sm[k]) if k.any() else Mesh()


def resize(o, s):
    q = Obj(o.body.sc(s) if o.body else o.body)
    q.nodes = [(n, m.sc(s) if m else m, tuple(x * s for x in p), pa) for n, m, p, pa in o.nodes]
    q.anims = {a: {n: [(k[0], k[1], tuple(x * s for x in k[2])) if len(k) > 2 else k for k in ks] for n, ks in t.items()} for a, t in o.anims.items()}
    return q


# accessories, all in model space of a 1.8 m person -------------------------------
def brim(c, r=.24, h=.14, top=.13, band=None, y=1.755):
    m = cyl(r, .018, 12).at(0, y, 0).c(c) + cyl(.135, h, 10, top).at(0, y, 0).c(c)
    return m + (pipe(.14, .12, .035, 10).at(0, y + .015, 0).c(band) if band else Mesh())


def capb(c, y=1.70):
    return dome(.148, 9, 3, .12).at(0, y, -.005).c(c) + box(.2, .015, .13, .005).at(0, y + .005, .17).c(c)


def hardhat(c):
    return dome(.155, 10, 3, .13).at(0, 1.715, 0).c(c) + cyl(.175, .015, 12).at(0, 1.71, .015).c(c) + box(.03, .04, .3, .01).at(0, 1.82, 0).c(c)


def cape(c):
    return loft([[(-.17, 1.43, -.1), (.17, 1.43, -.1), (.17, 1.43, -.12), (-.17, 1.43, -.12)], [(-.24, 1.0, -.17), (.24, 1.0, -.17), (.24, 1.0, -.19), (-.24, 1.0, -.19)], [(-.3, .35, -.25), (.3, .35, -.25), (.3, .35, -.27), (-.3, .35, -.27)]]).c(c)


def helm(c, plume=None, visor=True):
    m = box(.29, .31, .29, .06, .9).at(0, 1.5, 0).c(c) + dome(.13, 9, 2, .06).at(0, 1.79, 0).c(c)
    if visor:
        m += box(.22, .026, .03).at(0, 1.635, .14).c("black") + box(.025, .13, .03).at(0, 1.51, .14).c("darkgray")
    if plume:
        m += extrude([(-.02, 1.82), (.07, 1.86), (.04, 1.98), (-.12, 1.98), (-.22, 1.82), (-.2, 1.7), (-.12, 1.82)], .045, .01).ry(-90).c(plume)
    return m


def pauldron(c, r=.105):
    return ico(r, 1).sc(1, .8, 1).at(.25, 1.41, 0).c(c)


def vestm(c, z=.02):
    return sect([(-.115, 1.02, 1.42, .3, .33), (0, 1.0, 1.45, .345, .345), (.125, 1.02, 1.36, .29, .28)], .15).c(c)


TIE = extrude([(-.02, 1.4), (.02, 1.4), (.028, 1.14), (0, 1.09), (-.028, 1.14)], .012).rx(0).at(0, 0, .118)
COLLAR = extrude([(-.07, 1.44), (.07, 1.44), (0, 1.3)], .014).at(0, 0, .108).c("white")
GLASSES = (pipe(.034, .026, .01, 9).rx(90).at(.056, 1.622, .134).mx() + box(.04, .008, .008).at(0, 1.622, .138) + box(.006, .008, .13).at(.13, 1.63, .07).mx()).c("black")
SHADES = box(.095, .05, .015, .005).at(.056, 1.595, .138).mx().c("black") + box(.26, .012, .012).at(0, 1.635, .14).c("black") + box(.006, .012, .13).at(.132, 1.635, .07).mx().c("black")

EVERYDAY = {
    "man_casual": dict(shirt="red", pants="blue_dark", shoes="white", hr="hair_brown", sleeves=.5),
    "man_hoodie": dict(skin="skin3", shirt="gray", pants="charcoal", hr="hair_black", torso=box(.26, .1, .1, .03).at(0, 1.4, -.12).c("gray") + box(.18, .1, .03, .01).at(0, 1.04, .12).c("darkgray")),
    "man_old": dict(shirt="olive", pants="wood", hr="hair_gray", style="bald", beard="hair_gray", head=GLASSES, torso=vestm("leather").sc(1, .98, 1)),
    "man_suit": dict(skin="skin2", shirt="charcoal", pants="charcoal", shoes="black", hr="hair_black", torso=COLLAR + TIE.c("red")),
    "man_beach": dict(skin="skin4", shirt="skin4", pants="orange", shoes="skin4", hr="hair_black", sleeves=0, style="afro", head=SHADES),
    "man_punk": dict(shirt="black", pants="red_dark", shoes="black", hr="lime", style="mohawk", sleeves=0, torso=vestm("charcoal")),
    "man_big": dict(skin="skin2", shirt="green", pants="navy", hr="hair_red", fat=1.35, beard="hair_red", sleeves=.5),
    "woman_casual": dict(shirt="hotpink", pants="blue", shoes="white", hr="hair_blond", style="long", wide=.92, sleeves=.5),
    "woman_dress": dict(skin="skin4", shirt="yellow", skirt="yellow", pants="skin4", shoes="red", hr="hair_black", style="bun", wide=.9, sleeves=0, belt="red"),
    "woman_sporty": dict(skin="skin3", shirt="cyan", pants="charcoal", shoes="hotpink", hr="hair_brown", style="pony", wide=.92, sleeves=0),
    "woman_suit": dict(skin="skin2", shirt="navy", skirt="navy", pants="skin2", shoes="black", hr="hair_red", style="bun", wide=.92, torso=COLLAR, head=GLASSES),
    "woman_winter": dict(skin="skin1", shirt="teal", pants="darkgray", hr="hair_brown", style="long", wide=.98, fat=1.1, gloves="red", torso=torus(.1, .04, 9, 5).at(0, 1.44, 0).c("red") + box(.06, .22, .03, .01).at(.06, 1.2, .13).c("red"), head=dome(.155, 9, 3, .14).at(0, 1.68, -.005).c("red") + ico(.045, 1).at(0, 1.84, 0).c("white")),
    "woman_old": dict(shirt="lavender", skirt="purple", pants="skin1", hr="hair_gray", style="bun", wide=.95, fat=1.1, head=GLASSES),
    "student": dict(skin="skin2", shirt="white", skirt="blue_dark", pants="skin2", shoes="black", hr="hair_black", style="long", wide=.88, s=.92, torso=extrude([(-.1, 1.43), (.1, 1.43), (0, 1.22)], .014).at(0, 0, .11).c("blue_dark") + box(.09, .045, .02).at(0, 1.24, .125).c("red"), back=box(.26, .32, .12, .03).at(0, 1.08, -.17).c("red")),
    "student_boy": dict(shirt="white", pants="blue_dark", shoes="black", hr="hair_black", style="spiky", s=.95, torso=TIE.c("blue_dark"), back=box(.26, .32, .12, .03).at(0, 1.08, -.17).c("blue")),
    "kid_boy": dict(shirt="orange", pants="blue", shoes="red", hr="hair_blond", s=.68, hs=1.22, sleeves=.5, style="short", head=capb("red", 1.70).at(0, -1.5, 0).sc(1.24).at(0, 1.5, 0)),
    "kid_girl": dict(skin="skin3", shirt="violet", skirt="violet", pants="skin3", shoes="white", hr="hair_black", style="pony", s=.68, hs=1.2, wide=.92, sleeves=.5),
}

JOBS = {
    "police": dict(skin="skin2", shirt="blue_dark", pants="navy", shoes="black", belt="black", hr="hair_black", sleeves=.5, head=cyl(.16, .06, 10, .175).at(0, 1.74, 0).c("navy") + box(.18, .012, .1).at(0, 1.74, .17).c("black") + ico(.02, 0).at(0, 1.775, .165).c("gold"), torso=extrude(star(5, .035, .015), .012).at(.09, 1.3, .12).c("gold")),
    "firefighter": dict(shirt="amber", pants="amber", shoes="black", gloves="black", hr="hair_brown", torso=(box(.36, .035, .245).at(0, 1.08, 0) + box(.4, .035, .235).at(0, 1.26, 0)).c("lime"), head=hardhat("red") + box(.09, .1, .02).at(0, 1.74, .15).c("gold"), leg=pipe(.068, .05, .04, 8).at(.09, .3, 0).c("lime")),
    "doctor": dict(skin="skin3", shirt="white", skirt="white", pants="teal", shoes="white", hr="hair_black", torso=extrude([(-.06, 1.44), (.06, 1.44), (0, 1.25)], .014).at(0, 0, .108).c("teal") + tube([(-.07, 1.45, .05), (-.07, 1.3, .13), (.02, 1.2, .135), (.07, 1.3, .13), (.07, 1.45, .05)], .009, 5).c("charcoal") + cyl(.02, .015, 8).rx(90).at(.02, 1.19, .13).c("silver")),
    "nurse": dict(skin="skin2", shirt="sky", pants="sky", shoes="white", hr="hair_brown", style="bun", wide=.93, sleeves=.5, head=box(.16, .07, .03, .01).at(0, 1.78, .08).c("white") + (box(.05, .015, .035).at(0, 1.805, .082) + box(.015, .05, .035).at(0, 1.788, .082)).c("red")),
    "chef": dict(shirt="white", pants="charcoal", shoes="black", hr="hair_black", fat=1.2, head=cyl(.14, .1, 10, .135).at(0, 1.74, 0).c("white") + ico(.17, 1).sc(1, .6, 1).at(0, 1.9, 0).c("white") + box(.1, .025, .03, .01).at(.0, 1.555, .14).c("hair_black"), torso=torus(.07, .025, 9, 5).at(0, 1.46, 0).c("red") + sum(ico(.012, 0).at(x, y, .137) for x in (-.05, .05) for y in (1.1, 1.2, 1.3)).c("charcoal")),
    "builder": dict(skin="skin2", shirt="sky", pants="blue_dark", shoes="amber", belt="leather", hr="hair_brown", beard="hair_brown", sleeves=.5, wide=1.08, head=hardhat("yellow"), torso=vestm("orange") + box(.35, .035, .255).at(0, 1.14, 0).c("lime")),
    "farmer": dict(shirt="red", pants="blue", shoes="leather", hr="hair_red", head=brim("straw", .27, .11, band="red"), torso=(box(.22, .2, .02).at(0, 1.0, .118) + box(.035, .3, .02).at(.09, 1.15, .112).mx() + box(.035, .3, .02).at(.09, 1.13, -.105).mx()).c("blue")),
    "astronaut": dict(shirt="white", pants="white", shoes="gray", gloves="gray", fat=1.25, hr="hair_brown", back=box(.34, .5, .18, .04).at(0, 1.0, -.22).c("lightgray"), head=ico(.215, 2).at(0, 1.63, 0).c("glass_blue") + torus(.17, .03, 14, 5).at(0, 1.47, 0).c("gray"), torso=box(.2, .13, .05, .01).at(0, 1.16, .15).c("gray") + ico(.014, 0).cen(3, .05).at(0, 1.23, .178).c("glow_red")),
    "scientist": dict(shirt="white", skirt="white", pants="wood", shoes="black", hr="hair_gray", style="spiky", head=GLASSES, torso=COLLAR + TIE.c("purple")),
    "soldier": dict(skin="skin2", shirt="olive", pants="olive", shoes="black", gloves="black", belt="moss", hr="hair_brown", head=dome(.165, 10, 3, .16).at(0, 1.66, 0).c("moss") + pipe(.17, .155, .025, 10).at(0, 1.65, 0).c("olive"), torso=vestm("moss") + box(.07, .1, .04, .01).cen(4, .078).at(0, 1.03, .14).c("olive"), leg=box(.05, .13, .1, .015).at(.17, .62, 0).c("moss")),
    "swat": dict(skin="skin2", shirt="navy", pants="navy", shoes="black", gloves="black", belt="black", style="bald", head=box(.28, .3, .28, .06, .95).at(0, 1.5, 0).c("black") + box(.2, .055, .03).at(0, 1.6, .13).c("skin2") + box(.03, .04, .035).at(.055, 1.607, .131).mx().c("black") + dome(.165, 10, 3, .13).at(0, 1.7, 0).c("navy"), torso=vestm("black"), leg=box(.09, .1, .04, .01).at(.09, .45, .06).c("black")),
    "mechanic": dict(skin="skin3", shirt="blue_dark", pants="blue_dark", shoes="black", belt="leather", hr="hair_black", sleeves=.5, head=capb("orange"), torso=box(.08, .04, .01).at(.08, 1.32, .125).c("orange")),
    "racer": dict(shirt="red", pants="red", shoes="white", gloves="black", style="bald", torso=box(.1, .42, .02).at(0, 1.0, .115).c("white"), head=box(.33, .36, .36, .09, .94).at(0, 1.475, 0).c("white") + box(.29, .11, .06, .02).at(0, 1.6, .16).c("black") + box(.07, .02, .3, .005).at(0, 1.825, 0).c("red")),
    "athlete": dict(skin="skin4", shirt="green", pants="white", shoes="black", hr="hair_black", sleeves=.5, torso=box(.1, .1, .012).at(0, 1.2, .125).c("white"), leg=pipe(.066, .05, .1, 8).at(.09, .22, 0).c("green")),
    "waiter": dict(skin="skin2", shirt="white", pants="black", shoes="black", hr="hair_black", torso=vestm("black").sc(1, .93, 1.0).at(0, .04, 0) + box(.09, .035, .02, .005).at(0, 1.42, .11).c("black") + COLLAR),
    "clown": dict(skin="white", shirt="yellow", pants="purple", shoes="red", gloves="white", hr="red", style="afro", fat=1.1, head=ico(.035, 1).at(0, 1.59, .145).c("red") + cone(.07, .14, 8).at(0, 1.9, -.03).c("cyan") + box(.12, .02, .02).at(0, 1.535, .125).c("red"), torso=ico(.03, 1).rep(3, 0, .11, 0).at(0, 1.1, .13).c("red") + torus(.11, .04, 10, 5).at(0, 1.45, 0).c("white")),
    "thief": dict(shirt="black", pants="charcoal", shoes="black", gloves="black", hr="hair_brown", torso=sum(box(.37 - abs(i - 2) * .01, .035, .24).at(0, 1.03 + i * .08, 0) for i in range(5)).c("white"), head=box(.262, .06, .02).at(0, 1.6, .122).c("black") + box(.03, .035, .025).at(.058, 1.612, .125).mx().c("white") + dome(.15, 9, 3, .13).at(0, 1.68, 0).c("black")),
    "santa": dict(shirt="red", pants="red", shoes="black", gloves="white", belt="black", beard="white", hr="white", fat=1.4, torso=box(.08, .42, .02).at(0, 1.0, .155).c("white"), head=pipe(.165, .13, .05, 10).at(0, 1.7, 0).c("white") + tube([(0, 1.73, 0), (0, 1.86, -.02), (.05, 1.95, -.08), (.13, 1.92, -.13)], [.14, .1, .06, .02], 8).c("red") + ico(.04, 1).at(.15, 1.91, -.14).c("white"), leg=pipe(.075, .05, .05, 8).at(.095, .24, 0).c("white")),
}

FANTASY = {
    "knight": dict(shirt="steel", pants="steel", shoes="iron", gloves="iron", belt="leather", style="bald", head=helm("steel", "red"), torso=vestm("silver"), arm=pauldron("silver"), leg=box(.09, .09, .05, .015).at(.09, .45, .06).c("silver")),
    "knight_gold": dict(shirt="gold", pants="bronze", shoes="gold", gloves="gold", belt="maroon", style="bald", head=helm("gold", "blue"), torso=vestm("gold"), arm=pauldron("brass", .12), back=cape("blue"), leg=box(.09, .09, .05, .015).at(.09, .45, .06).c("gold")),
    "knight_dark": dict(shirt="obsidian", pants="black", shoes="black", gloves="black", belt="red_dark", style="bald", wide=1.1, head=helm("obsidian") + cone(.035, .2, 6).rz(-28).at(.12, 1.76, 0).mx().c("black") + box(.06, .025, .035).at(.055, 1.636, .142).mx().c("glow_red"), torso=vestm("charcoal"), arm=pauldron("obsidian", .125) + cone(.035, .13, 5).rz(-30).at(.3, 1.46, 0).c("black"), back=cape("red_dark")),
    "king": dict(shirt="red_dark", skirt="red_dark", pants="maroon", shoes="gold", belt="gold", hr="hair_gray", beard="hair_gray", head=(pipe(.15, .13, .06, 12).at(0, 1.74, 0) + cone(.028, .08, 4).at(0, 1.79, .14).rad(7)).c("gold"), torso=torus(.15, .055, 11, 5).sc(1.15, 1, .85).at(0, 1.43, 0).c("white"), back=cape("red")),
    "queen": dict(shirt="purple", skirt="purple", pants="purple", shoes="gold", belt="gold", hr="hair_blond", style="long", wide=.9, head=(pipe(.13, .115, .04, 12).at(0, 1.77, 0) + cone(.022, .09, 4).at(0, 1.8, .12).rad(7)).c("gold"), torso=extrude([(-.07, 1.43), (.07, 1.43), (0, 1.3)], .014).at(0, 0, .108).c("skin1"), back=cape("violet")),
    "princess": dict(skin="skin3", shirt="pink", skirt="pink", pants="pink", shoes="hotpink", hr="hair_black", style="long", wide=.87, s=.95, sleeves=0, head=cone(.03, .07, 4).at(0, 1.8, .1).c("gold") + torus(.12, .012, 14, 4).at(0, 1.78, 0).c("gold")),
    "wizard": dict(shirt="blue_dark", skirt="blue_dark", pants="navy", belt="gold", hr="hair_gray", beard="white", style="long", head=cyl(.27, .02, 12).at(0, 1.74, 0).c("blue_dark") + tube([(0, 1.75, 0), (0, 1.9, 0), (.03, 2.08, -.03), (.12, 2.2, -.08)], [.15, .1, .06, .01], 9).c("blue_dark") + pipe(.155, .13, .035, 9).at(0, 1.76, 0).c("gold"), torso=extrude([(-.07, 1.5), (.07, 1.5), (.05, 1.2), (0, 1.1), (-.05, 1.2)], .04, .01).at(0, 0, .13).c("white")),
    "witch": dict(skin="skin_green", shirt="purple", skirt="black", pants="black", shoes="black", belt="gold", hr="orange", style="long", wide=.92, head=cyl(.27, .02, 12).at(0, 1.74, 0).c("black") + tube([(0, 1.75, 0), (0, 1.92, 0), (-.03, 2.08, -.04), (-.13, 2.16, -.08)], [.15, .09, .05, .01], 9).c("black") + pipe(.155, .13, .035, 9).at(0, 1.76, 0).c("purple") + cone(.022, .07, 5).rx(100).at(0, 1.59, .13).c("skin_green")),
    "archer": dict(shirt="moss", pants="leather", shoes="leather_dark", gloves="leather_dark", belt="leather_dark", hr="hair_brown", back=(cyl(.055, .4, 8).at(0, 0, 0).c("leather") + sum(rod((math.sin(i) * .025, .3, math.cos(i) * .025), (math.sin(i) * .03, .52, math.cos(i) * .03), .006, 4) for i in range(5)).c("red")).rz(18).at(.06, 1.05, -.18) + cape("pine").sc(.85, .8, 1).at(0, .3, .01), head=lathe([(.0, 1.88), (.1, 1.82), (.165, 1.68), (.165, 1.55), (.14, 1.48)][::-1], 9).c("pine").at(0, 0, -.04)),
    "rogue": dict(skin="skin2", shirt="charcoal", pants="black", shoes="leather_dark", gloves="leather_dark", belt="leather", hr="hair_black", torso=beam((-.15, 1.42, .12), (.14, 1.04, .13), .05, .02).c("leather"), head=lathe([(.14, 1.47), (.168, 1.55), (.168, 1.68), (.1, 1.83), (0, 1.88)], 9).at(0, 0, -.045).c("slate") + box(.24, .09, .03, .01).at(0, 1.5, .12).c("red_dark"), back=cape("slate")),
    "elf": dict(shirt="mint", pants="pine", shoes="leather", belt="gold", hr="hair_blond", style="long", wide=.92, s=1.03, head=extrude([(0, -.03), (.13, .06), (0, .04)], .015).ry(-25).at(.13, 1.61, 0).mx().c("skin1") + torus(.133, .008, 12, 4).at(0, 1.72, 0).c("gold")),
    "dwarf": dict(shirt="brick", pants="leather", shoes="iron", belt="gold", hr="hair_red", s=.74, wide=1.3, fat=1.3, hs=1.25, torso=extrude([(-.15, 1.58), (.15, 1.58), (.13, 1.25), (0, 1.05), (-.13, 1.25)], .08, .02).at(0, 0, .17).c("hair_red"), head=dome(.18, 10, 3, .17).at(0, 1.72, 0).c("iron") + pipe(.188, .165, .04, 10).at(0, 1.71, 0).c("gold") + tube([(.16, 1.78, 0), (.27, 1.82, 0), (.3, 1.95, .02)], [.04, .03, .005], 6).mx().c("bone"), arm=pauldron("iron", .11)),
    "monk": dict(skin="skin2", shirt="orange", skirt="orange", pants="orange", shoes="wood", style="bald", belt="red_dark", sleeves=.5, torso=torus(.13, .022, 14, 5).rx(25).at(0, 1.36, .04).c("wood_dark")),
    "ninja": dict(shirt="black", pants="black", shoes="black", gloves="charcoal", belt="red", style="bald", head=box(.275, .29, .27, .06, 1.02).at(0, 1.492, 0).c("black") + box(.21, .055, .03).at(0, 1.605, .125).c("skin1") + box(.03, .035, .035).at(.056, 1.612, .127).mx().c("black") + pipe(.15, .13, .035, 8).at(0, 1.685, 0).c("red") + box(.04, .015, .2).rx(15).at(.02, 1.68, -.22).c("red"), back=(box(.03, .7, .02).c("black") + box(.05, .02, .05).at(0, .7, 0).c("gold") + box(.026, .18, .026).at(0, .72, 0).c("red_dark")).rz(35).at(.2, .95, -.15)),
    "samurai": dict(skin="skin2", shirt="red_dark", skirt="charcoal", pants="charcoal", shoes="black", gloves="black", belt="gold", hr="hair_black", style="bald", torso=vestm("black") + sum(box(.36, .02, .26).at(0, 1.05 + i * .08, 0) for i in range(4)).c("gold"), arm=(box(.05, .2, .2, .015).rz(12).at(.3, 1.24, 0)).c("red_dark") + box(.055, .02, .205).rz(12).at(.3, 1.32, 0).c("gold"), head=dome(.165, 10, 3, .15).at(0, 1.69, 0).c("black") + lathe([(.155, 1.7), (.25, 1.58), (.24, 1.56), (.15, 1.67)], 10, loop=True).c("black").at(0, 0, -.03) + extrude([(-.02, 0), (-.13, .2), (-.03, .07), (.03, .07), (.13, .2), (.02, 0)], .012).at(0, 1.76, .15).c("gold")),
    "viking": dict(shirt="leather", pants="wood_dark", shoes="leather_dark", belt="iron", hr="hair_blond", beard="hair_blond", style="long", wide=1.15, sleeves=0, torso=torus(.16, .06, 10, 5).sc(1.15, 1, .85).at(0, 1.42, 0).c("hair_brown"), head=dome(.16, 10, 3, .15).at(0, 1.69, 0).c("iron") + tube([(.15, 1.75, 0), (.25, 1.78, 0), (.28, 1.9, .02)], [.035, .028, .005], 6).mx().c("bone") + box(.03, .1, .02).at(0, 1.62, .15).c("iron")),
    "pirate": dict(skin="skin2", shirt="white", pants="leather_dark", shoes="black", belt="gold", hr="hair_black", beard="hair_black", style="long", torso=vestm("red_dark"), head=(extrude([(-.27, 0), (.27, 0), (.2, .1), (0, .17), (-.2, .1)], .035, .01).at(0, 1.72, .1) + dome(.16, 9, 3, .12).at(0, 1.71, -.01) + extrude([(-.24, 0), (.24, 0), (.16, .08), (-.16, .08)], .03, .01).at(0, 1.72, -.13)).c("black") + ico(.03, 0).at(0, 1.8, .13).c("white") + box(.06, .055, .015).at(.058, 1.6, .13).c("black") + box(.27, .012, .01).rz(8).at(0, 1.65, .128).c("black")),
    "pirate_mate": dict(skin="skin3", shirt="white", pants="blue_dark", shoes="wood_dark", hr="hair_black", style="bald", sleeves=.5, torso=sum(box(.37 - abs(i - 2) * .01, .035, .24).at(0, 1.03 + i * .08, 0) for i in range(5)).c("red"), head=dome(.148, 9, 3, .11).at(0, 1.685, 0).c("red") + box(.05, .16, .02).rx(15).at(.05, 1.52, -.16).c("red")),
    "cowboy": dict(shirt="brick", pants="blue_dark", shoes="leather", belt="leather_dark", hr="hair_brown", torso=vestm("leather") + extrude([(-.09, 1.45), (.09, 1.45), (0, 1.3)], .03).at(0, 0, .13).c("red"), head=brim("leather", .25, .15, .115, "wood_dark").map(lambda x, y, z: (x, y + (abs(x) / .25) ** 3 * .07 if y < 1.8 else y, z))),
    "sheriff": dict(shirt="wood_light", pants="charcoal", shoes="black", belt="leather_dark", hr="hair_gray", beard="hair_gray", torso=vestm("black") + extrude(star(5, .045, .02), .015).at(.08, 1.32, .14).c("gold"), head=brim("black", .25, .15, .115, "gold").map(lambda x, y, z: (x, y + (abs(x) / .25) ** 3 * .07 if y < 1.8 else y, z))),
    "superhero": dict(shirt="blue", pants="blue", shoes="red", gloves="red", belt="yellow", hr="hair_black", wide=1.18, torso=extrude(star(5, .085, .036), .014).at(0, 1.27, .125).c("yellow"), back=cape("red")),
    "villain": dict(shirt="charcoal", pants="black", shoes="purple", gloves="purple", belt="lime", hr="lime", style="spiky", wide=1.05, torso=extrude(ngon(3, .08, 60), .014).at(0, 1.26, .125).c("lime"), back=cape("purple"), head=box(.262, .06, .02).at(0, 1.6, .122).c("purple") + box(.035, .02, .03).at(.058, 1.62, .125).mx().c("white")),
    "angel": dict(skin="skin1", shirt="white", skirt="white", pants="white", shoes="gold", belt="gold", hr="hair_blond", style="long", wide=.92, head=torus(.13, .014, 16, 5).at(0, 1.93, 0).c("glow_yellow"), back=extrude([(.04, 1.3), (.3, 1.75), (.75, 1.9), (.85, 1.5), (.7, 1.2), (.55, 1.0), (.35, .85), (.1, 1.05)], .035, .01).ry(18).at(0, 0, -.12).mx().c("snow")),
    "demon": dict(skin="red", shirt="red", pants="charcoal", shoes="black", sleeves=0, style="bald", eyes="glow_yellow", wide=1.15, belt="black", head=tube([(.08, 1.74, .05), (.15, 1.86, .06), (.12, 1.98, .02)], [.035, .026, .004], 6).mx().c("black"), back=extrude([(.05, 1.3), (.35, 1.8), (.95, 1.85), (.75, 1.55), (.72, 1.25), (.5, 1.3), (.4, 1.0), (.2, 1.1)], .03, .008).ry(18).at(0, 0, -.12).mx().c("red_dark")),
}

MONSTERS = {
    "zombie": dict(skin="skin_green", shirt="teal", pants="wood_dark", shoes="leather_dark", hr="hair_black", eyes="glow_yellow", zombie=True, sleeves=.5, torso=box(.09, .12, .03).rz(20).at(.06, 1.12, .11).c("red_dark"), head=box(.09, .03, .02).at(.02, 1.535, .125).c("maroon")),
    "zombie_suit": dict(skin="skin_gray", shirt="charcoal", pants="charcoal", shoes="black", style="bald", eyes="glow_red", zombie=True, torso=COLLAR + TIE.c("maroon"), head=box(.1, .06, .1, .02).at(.05, 1.72, .03).c("hotpink") + box(.1, .04, .02).at(0, 1.53, .125).c("maroon")),
    "zombie_big": dict(skin="skin_green", shirt="gray", pants="navy", shoes="black", style="bald", eyes="glow_yellow", zombie=True, fat=1.5, wide=1.2, s=1.3, sleeves=0, head=box(.11, .04, .02).at(0, 1.53, .125).c("maroon"), torso=box(.15, .1, .03).at(-.05, 1.1, .16).c("red_dark")),
    "goblin": dict(skin="lime", shirt="leather", pants="leather_dark", shoes="lime", sleeves=0, style="bald", s=.62, hs=1.35, eyes="glow_red", belt="wood", head=extrude([(0, -.05), (.27, .07), (0, .06)], .02).ry(-20).at(.16, 1.63, 0).mx().c("lime") + cone(.03, .11, 5).rx(100).at(0, 1.6, .16).c("lime") + cone(.012, .04, 4).at(.04, 1.53, .165).mx().c("white")),
    "orc": dict(skin="skin_green", shirt="skin_green", pants="leather_dark", shoes="iron", sleeves=0, style="pony", hr="hair_black", s=1.12, wide=1.35, fat=1.25, hs=1.08, belt="iron", torso=beam((-.18, 1.42, .14), (.18, 1.02, .15), .07, .03).c("leather"), arm=pauldron("iron", .14) + cone(.03, .1, 5).at(.3, 1.5, 0).c("bone"), head=cone(.018, .07, 5).at(.055, 1.52, .14).mx().c("bone") + box(.17, .06, .06, .015).at(0, 1.49, .12).c("skin_green") + box(.2, .025, .03).at(0, 1.66, .13).c("skin_green")),
    "troll": dict(skin="slate", shirt="slate", pants="leather", shoes="slate", sleeves=0, hr="pine", style="mohawk", s=1.6, wide=1.35, fat=1.35, eyes="glow_yellow", head=cone(.05, .14, 6).rx(110).at(0, 1.6, .13).c("slate") + cone(.02, .09, 5).at(.06, 1.51, .13).mx().c("bone") + box(.05, .14, .03).at(.15, 1.55, 0).mx().c("slate")),
    "vampire": dict(skin="skin_gray", shirt="white", pants="black", shoes="black", hr="hair_black", eyes="glow_red", torso=vestm("red_dark"), head=(cone(.007, .03, 4).rx(180).at(.022, 1.545, .13)).mx().c("white") + extrude([(-.05, 0), (.05, 0), (0, -.05)], .02).at(0, 1.735, .115).c("hair_black"), back=cape("black") + extrude([(.04, 1.4), (.24, 1.42), (.22, 1.62), (.1, 1.5)], .02).at(0, 0, -.1).mx().c("red")),
    "werewolf": dict(skin="gray", shirt="gray", pants="wood_dark", shoes="darkgray", gloves="darkgray", sleeves=1, style="bald", s=1.12, wide=1.25, fat=1.15, eyes="glow_yellow", head=box(.13, .1, .16, .03, .8).at(0, 1.52, .17).c("lightgray") + ico(.028, 0).at(0, 1.6, .25).c("black") + cone(.05, .14, 4).at(.085, 1.75, -.02).mx().c("darkgray") + cone(.01, .035, 4).rx(180).at(.04, 1.53, .24).mx().c("white"), torso=extrude(star(8, .16, .09), .05).at(0, 1.3, .09).c("lightgray"), arm=(cone(.011, .06, 4).rx(180).cen(3, .024)).at(.27, .8, .03).c("black"), back=tube([(0, .98, -.1), (0, .85, -.28), (0, .9, -.42), (0, 1.0, -.5)], [.04, .07, .08, .01], 6).c("darkgray")),
    "mummy": dict(skin="cream", shirt="cream", pants="cream", shoes="wheat", style="bald", eyes="glow_green", zombie=True, torso=sum(box(.36, .025, .25).rz((-1) ** i * 7).at(0, 1.03 + i * .09, 0) for i in range(5)).c("wheat"), head=sum(box(.272, .025, .265).rz((-1) ** i * 6).at(0, 1.52 + i * .08, 0) for i in range(3)).c("wheat") + box(.2, .05, .02).at(0, 1.6, .124).c("charcoal"), arm=sum(pipe(.062, .04, .025, 7).at(.248, .92 + i * .1, .008) for i in range(4)).c("wheat"), leg=sum(pipe(.078 - .002 * i, .04, .03, 7).at(.09, .7 - i * .12, 0) for i in range(5)).c("wheat"), back=box(.05, .3, .015).at(.1, .8, -.13).c("cream")),
    "alien": dict(skin="mint", shirt="mint", pants="mint", shoes="mint", style="bald", s=.8, wide=.75, fat=.8, face=False, head=ico(.2, 1).sc(1, 1.05, 1).at(0, 1.72, -.01).c("mint") + ico(.075, 1).sc(.8, 1.2, .5).rz(-25).at(.09, 1.67, .15).mx().c("black")),
    "alien_soldier": dict(skin="purple", shirt="slate", pants="charcoal", shoes="black", gloves="black", style="bald", eyes="glow_green", wide=1.1, torso=vestm("teal"), head=ico(.03, 0).at(0, 1.7, .13).c("glow_green") + tube([(0, 1.75, .02), (0, 1.86, -.1), (0, 1.8, -.25)], [.11, .08, .02], 7).c("purple"), arm=pauldron("teal", .11)),
    "golem": dict(skin="stone", shirt="stone", pants="stone_dark", shoes="stone_dark", gloves="stone_dark", style="bald", eyes="glow_cyan", s=1.5, wide=1.5, fat=1.5, torso=sum(rock(.12, i, sub=0).at(x, y, z) for i, (x, y, z) in enumerate(((-.2, 1.3, .1), (.18, 1.15, .12), (.1, 1.36, -.12)))).c("stone_light") + extrude([(-.05, 0), (.05, 0), (.03, .12), (-.03, .12)], .02).at(0, 1.2, .17).c("glow_cyan"), arm=rock(.16, 7, sub=0).at(.33, 1.34, 0).c("stone_light") + rock(.12, 9, sub=0).at(.33, .85, .0).c("stone_light"), head=box(.27, .06, .08, .02).at(0, 1.68, .1).c("stone_dark")),
    "golem_ice": dict(skin="ice", shirt="ice", pants="sky", shoes="sky", gloves="sky", style="bald", eyes="glow_blue", s=1.5, wide=1.45, fat=1.45, arm=sum(cone(.05, .22, 5).rz(-35 + i * 20).at(.33, 1.4, 0) for i in range(3)).c("glow_cyan"), back=sum(cone(.06, .3, 5).rx(-50).at(x, 1.35, -.13) for x in (-.14, 0, .14)).c("glow_cyan")),
    "golem_lava": dict(skin="charcoal", shirt="charcoal", pants="charcoal", shoes="lava", gloves="lava", style="bald", eyes="glow_yellow", s=1.5, wide=1.5, fat=1.5, torso=sum(beam(a, b, .03, .02) for a, b in (((-.2, 1.35, .17), (0, 1.15, .18)), ((0, 1.15, .18), (.18, 1.3, .17)), ((0, 1.15, .18), (.04, 1.0, .17)))).c("lava"), arm=rock(.15, 4, sub=0).at(.33, 1.36, 0).c("lava")),
    "scarecrow": dict(skin="straw", shirt="olive", pants="leather", shoes="straw", gloves="straw", hr="straw", style="long", eyes="black", head=brim("wood_dark", .26, .16, .08), torso=box(.08, .08, .012).rz(10).at(.08, 1.15, .125).c("red")),
}


@model("character person people npc human modern", v=EVERYDAY, limit=5000)
def npc(**kw):
    return human(**kw)


@model("character person people npc human job modern", v=JOBS, limit=5000)
def worker(**kw):
    return human(**kw)


@model("character person hero fantasy rpg npc human", v=FANTASY, limit=5000)
def hero(**kw):
    return human(**kw)


@model("character monster enemy horror fantasy rpg", v=MONSTERS, limit=5000)
def monster(**kw):
    return human(**kw)


@model("character monster enemy undead horror fantasy rpg", v={"plain": dict(), "warrior": dict(a=1), "king": dict(a=2)}, limit=5000)
def skeleton(a=0):
    o = human(skin="bone", shirt="bone", pants="bone", shoes="bone", style="bald", face=False)
    b = lambda p, q, r=.022: (rod(p, q, r, 6) + ico(r * 1.6, 0).at(*p) + ico(r * 1.6, 0).at(*q)).c("bone")
    parts = {
        "hips": box(.24, .1, .12, .03).at(0, .87, 0).c("bone"),
        "torso": rod((0, .95, -.02), (0, 1.5, -.02), .024, 6).c("bone") + sum(torus(.135 - abs(i - 2) * .008, .013, 10, 4, 310).ry(25).sc(1.15, 1, .8).at(0, 1.13 + i * .065, 0) for i in range(5)).c("bone") + b((-.2, 1.42, 0), (.2, 1.42, 0), .018),
        "head": ico(.13, 1).at(0, 1.66, 0).c("bone") + box(.14, .08, .13, .02).at(0, 1.5, .035).c("bone") + ico(.036, 0).at(.05, 1.645, .11).mx().c("black") + cone(.017, .035, 3).at(0, 1.575, .115).c("black") + box(.006, .04, .006).cen(5, .025).at(0, 1.515, .1).c("black"),
        "arm": b((.235, 1.38, 0), (.25, 1.11, 0)), "forearm": b((.25, 1.11, 0), (.253, .88, .02), .017) + box(.05, .09, .03, .01).at(.253, .79, .025).c("bone"),
        "leg": b((.085, .88, 0), (.089, .48, 0), .026), "shin": b((.089, .48, 0), (.089, .08, 0), .021) + box(.07, .04, .19, .015).at(.089, 0, .04).c("bone")}
    if a:
        parts["head"] += (dome(.15, 10, 3, .13).at(0, 1.69, 0).c("rust") + pipe(.157, .14, .03, 10).at(0, 1.68, 0).c("iron")) if a == 1 else (pipe(.14, .12, .05, 12).at(0, 1.74, 0) + cone(.026, .08, 4).at(0, 1.78, .13).rad(7)).c("gold") + ico(.018, 0).at(.05, 1.645, .135).mx().c("glow_red")
        parts["arm"] += pauldron("rust" if a == 1 else "gold", .09)
        parts["torso"] += vestm("rust").sc(.95, .5, 1).at(0, .52, 0) if a == 1 else cape("purple")
    o.nodes = [(n, (lambda m: m.flip("x") if n.endswith("_r") else m)(parts[n.split("_")[0]]), p, q) for n, m, p, q in o.nodes]
    return o


@model("character monster ghost spirit horror", v={"white": dict(c="white"), "blue": dict(c="glass_blue"), "angry": dict(c="glass_red", m=1), "cute": dict(c="lavender", m=2)})
def ghost(c, m=0):
    n = 12
    rings = []
    for r, y in ((0, .1), (.36, .16), (.3, .6), (.29, 1.0), (.25, 1.25), (.14, 1.42), (0, 1.47)):
        rings.append([(math.sin(math.tau * i / n) * r * (1.12 if i % 2 and y < .3 else 1), y - (.14 if i % 2 and 0 < r and y < .3 else 0), math.cos(math.tau * i / n) * r * (1.12 if i % 2 and y < .3 else 1)) for i in range(n)])
    b = loft(rings, cap=False).c(c) + tube([(.27, .95, 0), (.42, .85, .12), (.46, .95, .25)], [.08, .06, .03], 6).mx().c(c)
    ey = ico(.05, 1).sc(.8, 1.4, .5).at(.09, 1.17, .255).mx().c("black") + ico(.055, 1).sc(.9, 1.2, .5).at(0, 1.0, .29).c("black")
    if m == 1:
        ey = extrude([(-.05, -.03), (.05, .0), (.05, .05), (-.05, .07)], .02).rz(180).at(.09, 1.18, .265).mx().c("glow_yellow") + box(.16, .06, .02).at(0, .98, .29).c("black") + cone(.02, .04, 4).cen(3, .05).at(0, .98, .3).c("white")
    if m == 2:
        ey = ico(.045, 1).at(.09, 1.13, .25).mx().c("black") + ico(.014, 0).at(.1, 1.15, .29).mx().c("white") + ico(.03, 0).sc(1.2, .6, .5).at(.16, 1.06, .235).mx().c("hotpink") + ico(.018, 0).at(0, 1.06, .285).c("black")
    return Obj().node("body", b + ey, (0, .8, 0)).anim("float", {"body": [(0, (0, 0, 0), (0, 0, 0)), (1, (4, 0, 0), (0, .15, 0)), (2, (0, 0, 0), (0, 0, 0))]})
