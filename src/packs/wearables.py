"""Clothing and gear that snaps onto the people in the characters pack: hats, hair, face items, back gear, tops, gloves and shoes. Parent the model to the body part named in its pivot (head, torso, arm, forearm, shin, hips) at position 0,0,0 and it fits. Left side shown; scale x by -1 for the right."""
from creature import hair as _hair
from font import text
from kit import *

HC = {"brown": "hair_brown", "black": "hair_black", "blond": "hair_blond", "red": "hair_red", "gray": "hair_gray", "pink": "hotpink", "blue": "blue"}
crownh = lambda c, r=.152, h=.14, y=.2: lathe([(r, 0), (r * .99, h * .5), (r * .9, h * .78), (r * .6, h * 1.02), (0, h * 1.1)], 14).at(0, y, -.008).c(c)  # steep sides clear the fringe


@model("wearable hair hairstyle head", v={f"{s}_{c}": dict(s=s, c=c) for s in ("short", "long", "bun", "pony", "spiky", "mohawk", "afro", "bob", "curly", "braids") for c in HC}, pivot="head")
def hair(s, c):
    c = HC[c]
    if s in ("bob", "curly", "braids"):
        m = dome(.146, 12, 3, .15).at(0, .185, -.012) + box(.28, .14, .13, .03).at(0, .07, -.085)
        if s == "bob":
            return (m + (box(.05, .25, .17, .02).at(.135, .0, -.03)).mx() + box(.24, .05, .05, .02).at(0, .235, .115)).c(c)
        if s == "curly":
            g = rng(4)
            return (m + sum(ico(float(g.uniform(.045, .065)), 1).at(math.sin(a) * r, y, math.cos(a) * r - .015) for y, r, n, o in ((.33, .06, 5, 0), (.27, .125, 9, 0), (.17, .15, 7, 1), (.08, .15, 6, 1)) for a in (np.linspace(0, math.tau, n + 1)[:-1] if not o else np.linspace(1.1, math.tau - 1.1, n)))).c(c)
        return m.c(c) + box(.24, .04, .05, .015).at(0, .25, .11).c(c) + (sum(ico(.035 - i * .002, 1).at(.13 + .006 * i, .05 - i * .052, -.03 + i * .004) for i in range(7)).c(c) + torus(.02, .01, 8, 4).at(.17, -.3, -.005).c("red") + cone(.02, .06, 6).rx(180).at(.172, -.31, -.005).c(c)).mx()
    return _hair(s, c).at(0, -1.48, 0)


def _hat(k):
    a, _, b = k.partition("_")
    rim = lambda r, c, y=.21, up=0: lathe([(r, up), (r, up + .014), (.13, .014), (.13, 0)], 20, loop=True).at(0, y, -.005).c(c)
    if a == "cap":
        return crownh(b) + box(.2, .016, .14, .007).rx(8).at(0, .212, .19).c(b) + ico(.012, 0).at(0, .356, -.008).c(b) + cyl(.035, .01, 12).rx(86).at(0, .275, .142).c("white" if b != "white" else "red")
    if a == "beanie":
        return crownh(b, .155, .17, .19) + torus(.15, .024, 16, 5).at(0, .2, -.008).c("white") + ico(.04, 1).at(0, .39, -.008).c("white")
    if k == "top_hat":
        return rim(.23, "black") + cyl(.14, .24, 18, .155).at(0, .21, -.005).c("black") + pipe(.146, .13, .045, 18).at(0, .22, -.005).c("red")
    if k == "bowler":
        return rim(.21, "charcoal", up=.02) + crownh("charcoal", .15, .16, .21) + pipe(.153, .13, .03, 16).at(0, .215, -.008).c("black")
    if k == "fedora":
        return rim(.23, "leather", up=-.01) + loft([[(x * w, y, z * d) for x, z in ngon(14)] for y, w, d in ((.21, .15, .155), (.33, .125, .14), (.35, .08, .1), (.325, .03, .08))]).c("leather") + pipe(.153, .13, .035, 16).at(0, .215, -.002).c("wood_dark")
    if k == "cowboy":
        return flip(loft([[(math.sin(t) * r, .205 + (abs(math.sin(t)) ** 3) * u, math.cos(t) * r * 1.1 - .005) for t in np.linspace(0, math.tau, 21)[:-1]] for r, u in ((.13, 0), (.27, .1))] + [[(math.sin(t) * r, .22 + (abs(math.sin(t)) ** 3) * u, math.cos(t) * r * 1.1 - .005) for t in np.linspace(0, math.tau, 21)[:-1]] for r, u in ((.27, .1), (.13, 0))])).c("leather") + loft([[(x * w, y, z * d) for x, z in ngon(14)] for y, w, d in ((.2, .15, .155), (.35, .12, .145), (.38, .08, .12), (.345, .02, .1))]).c("leather") + pipe(.153, .13, .025, 16).at(0, .222, -.002).c("leather_dark")
    if k == "sombrero":
        return lathe([(.4, .07), (.38, .05), (.13, 0), (.13, .02), (.36, .07)], 22, loop=True).at(0, .2, -.005).c("wheat") + torus(.395, .015, 22, 5).at(0, .265, -.005).c("red") + lathe([(.15, 0), (.13, .12), (.07, .26), (0, .28)], 16).at(0, .2, -.005).c("wheat") + sum(torus(r, .012, 16, 4).at(0, y, -.005).c(c) for r, y, c in ((.15, .225, "red"), (.143, .25, "green"), (.137, .275, "red")))
    if k in ("straw", "sun_hat"):
        c, d = ("straw", "red") if k == "straw" else ("cream", "pink")
        m = rim(.25 if k == "straw" else .32, c, up=0 if k == "straw" else -.03) + crownh(c, .15, .13, .21) + pipe(.154, .13, .035, 16).at(0, .218, -.008).c(d)
        return m + ((sum(ico(.022, 0).at(math.sin(t) * .03, math.cos(t) * .03, 0) for t in np.linspace(0, math.tau, 6)[:-1]).c("yellow") + ico(.02, 0).c("orange")).ry(40).at(.105, .245, .12) if k == "sun_hat" else Mesh())
    if k == "beret":
        return ico(.18, 2).sc(1.05, .35, 1).rz(-9).at(.025, .27, -.02).c("red") + torus(.14, .014, 16, 4).at(0, .22, -.008).c("maroon") + cyl(.005, .025, 5).at(.035, .325, -.02).c("red")
    if k == "chef":
        return cyl(.148, .13, 16).at(0, .2, -.008).c("white") + ico(.1, 1).at(0, .4, 0).c("white") + sum(ico(.085, 1).at(math.sin(t) * .11, .37, math.cos(t) * .11) for t in np.linspace(0, math.tau, 8)[:-1]).c("white")
    if a == "hard":
        c = b.split("_")[1]
        return crownh(c, .16, .15, .205) + cyl(.175, .014, 16).at(0, .2, .012).c(c) + box(.03, .035, .27, .01).at(0, .34, -.008).c(c) + (box(.02, .02, .22, .008).at(.07, .315, -.008)).mx().c(c)
    if k in ("police", "captain"):
        c, d = ("navy", "black") if k == "police" else ("white", "navy")
        return cyl(.146, .05, 16).at(0, .2, -.008).c("black") + lathe([(.146, 0), (.2, .06), (.19, .09), (0, .1)], 18).sc(1, 1, 1.04).at(0, .245, -.01).rx(4).c(c) + box(.2, .014, .1, .006).rx(22).at(0, .19, .165).c("black") + extrude(star(6, .035, .02) if k == "police" else star(5, .032, .014), .012).rx(-8).at(0, .275, .165).c("gold") + tube([(-.13, .222, .06), (0, .222, .145), (.13, .222, .06)], .006, 4).c("gold")
    if k == "sailor":
        return cyl(.135, .06, 16).at(0, .23, -.008).c("white") + lathe([(.14, 0), (.165, .06), (.15, .065), (.128, .01)], 18, loop=True).at(0, .21, -.008).c("white") + torus(.142, .007, 18, 4).at(0, .218, -.008).c("navy")
    if k == "tricorn":
        T = np.linspace(0, math.tau, 25)[:-1]
        up = lambda t: .1 * (.5 + .5 * math.cos(3 * t + math.pi))
        R = lambda t: .27 - .09 * (.5 + .5 * math.cos(3 * t + math.pi))
        return flip(loft([[(math.sin(t) * .135, .2, math.cos(t) * .135) for t in T], [(math.sin(t) * R(t), .205 + up(t), math.cos(t) * R(t)) for t in T], [(math.sin(t) * R(t), .22 + up(t), math.cos(t) * R(t)) for t in T], [(math.sin(t) * .135, .215, math.cos(t) * .135) for t in T]])).c("black") + tube([(math.sin(t) * R(t), .213 + up(t), math.cos(t) * R(t)) for t in T], .009, 4, loop=True).c("gold") + crownh("black", .148, .13, .2)
    if k in ("wizard", "witch"):
        c, d = ("blue", "gold") if k == "wizard" else ("black", "purple")
        m = rim(.27, c, .2) + tube([(0, .21, -.005), (0, .34, -.005), (.02, .48, -.03), (.07, .57, -.06), (.12, .59, -.08)], [.148, .105, .055, .03, .004], 12).c(c) + pipe(.15, .12, .035, 14).at(0, .213, -.005).c(d)
        return m + (sum(extrude(star(5, r, r * .42), .008).rx(-14).ry(q).at(math.sin(math.radians(q)) * z, y, math.cos(math.radians(q)) * z - .005) for r, q, y, z in ((.03, 20, .29, .128), (.022, -40, .33, .115), (.02, 70, .36, .1), (.02, -10, .39, .092))).c("gold") if k == "wizard" else box(.05, .05, .012).at(0, .23, .147).c("gold") + box(.03, .03, .014).at(0, .23, .147).c(d))
    if k == "santa":
        return tube([(0, .2, -.008), (0, .3, -.006), (.04, .4, -.04), (.13, .4, -.08), (.19, .3, -.1)], [.148, .143, .08, .045, .02], 12).c("red") + torus(.146, .03, 16, 5).at(0, .205, -.008).c("white") + ico(.04, 1).at(.2, .275, -.1).c("white")
    if k == "party":
        return cone(.085, .24, 12).at(0, .3, 0).c("cyan") + sum(torus(.085 * (1 - y / .24) + .003, .007, 12, 4).rx(8).at(0, .3 + y, 0).c(c) for y, c in ((.03, "yellow"), (.09, "hotpink"), (.15, "yellow"))) + ico(.026, 1).at(0, .55, 0).c("hotpink")
    if a == "crown":
        return pipe(.15, .138, .06, 16).at(0, .205, -.005).c(b) + sum(extrude([(-.03, 0), (.03, 0), (0, .075)], .012).at(0, .262, .143).ry(q) + ico(.013, 0).at(0, .345, .143).ry(q) for q in range(0, 360, 45)).at(0, 0, -.005).c(b) + sum(ico(.014, 0).at(0, .235, .152).ry(q).c(("red", "blue")[(q // 45) % 2]) for q in range(0, 360, 45))
    if k == "tiara":
        return tube([(math.sin(t) * .148, .23, math.cos(t) * .148 - .008) for t in np.linspace(-1.5, 1.5, 13)], .008, 5).c("silver") + sum(rod((math.sin(t) * .148, .23, math.cos(t) * .148 - .008), (math.sin(t) * .148, .23 + h, math.cos(t) * .148 - .008), .006, 4).c("silver") + ico(.012, 0).at(math.sin(t) * .148, .24 + h, math.cos(t) * .148 - .008).c("cyan") for t, h in ((-.8, .02), (-.4, .04), (0, .07), (.4, .04), (.8, .02)))
    if k == "viking":
        return crownh("steel", .155, .16, .195) + pipe(.16, .14, .035, 16).at(0, .19, -.008).c("gold") + box(.025, .015, .2, .005).at(0, .37, -.008).c("gold") + (box(.02, .17, .02, .006).at(0, .2, .148)).c("gold") + (tube([(.145, .25, 0), (.23, .27, 0), (.27, .36, 0), (.25, .45, 0)], [.035, .03, .02, .003], 7).c("bone") + torus(.036, .008, 9, 4).rz(-80).at(.15, .25, 0).c("gold")).mx()
    if k == "astronaut":
        return ico(.225, 3).at(0, .15, 0).c("glass_blue") + pipe(.17, .12, .05, 18).at(0, -.06, 0).c("white") + ico(.24, 2).sc(1, 1, .7).at(0, .16, -.085).c("white") + (cyl(.05, .04, 10).rz(-90).at(.215, .13, -.02).c("gray") + ico(.02, 0).at(.17, .33, .02).c("glow_yellow")).mx()
    if k == "motorbike":
        return ico(.2, 2).sc(.95, 1, 1.05).at(0, .16, -.01).c("red") + box(.3, .11, .07, .03).at(0, .115, .165).c("glass_dark") + box(.24, .07, .1, .03).at(0, .0, .15).c("red") + box(.035, .02, .34, .008).at(0, .345, -.02).c("white") + (cyl(.025, .02, 9).rz(-90).at(.185, .16, .08)).mx().c("charcoal")
    if k == "headband":
        return torus(.146, .02, 16, 5).sc(1, 1.2, 1).at(0, .225, -.005).c("red") + (box(.035, .16, .01).rz(12).at(.03, .06, -.165)).mx().c("red")
    if a in ("bunny", "cat", "devil"):
        bd = tube([(math.sin(t) * .15, .17 + math.cos(t) * .165, 0) for t in np.linspace(-1.5, 1.5, 11)], .009, 5).c("black")
        e = {"bunny": ico(.05, 2).sc(.8, 2.6, .45).rz(-10).at(.07, .45, 0).c("white") + ico(.03, 1).sc(.8, 2.8, .3).rz(-10).at(.07, .45, .015).c("pink"), "cat": extrude([(-.05, 0), (.05, 0), (.01, .11)], .03, .006).rz(-18).at(.085, .3, 0).c("black") + extrude([(-.028, .012), (.028, .012), (.006, .075)], .034).rz(-18).at(.085, .3, 0).c("pink"), "devil": tube([(.07, .31, 0), (.11, .37, .01), (.115, .44, .03)], [.03, .02, .002], 7).c("red")}[a]
        return bd + e.mx()
    if k == "halo":
        return torus(.13, .016, 22, 6).at(0, .43, 0).c("glow_yellow")
    if k == "flower_crown":
        return torus(.147, .012, 18, 5).at(0, .22, -.005).c("leaf") + sum((sum(ico(.018, 0).at(math.sin(t) * .022, math.cos(t) * .022, 0) for t in np.linspace(0, math.tau, 6)[:-1]).c(("pink", "white", "yellow", "violet", "red")[i % 5]) + ico(.015, 0).at(0, 0, .006).c("orange")).at(0, .225, .155).ry(i * 36).at(0, 0, -.005) for i in range(10))
    if k == "graduation":
        return cyl(.148, .08, 16).at(0, .2, -.008).c("black") + box(.36, .014, .36).ry(45).at(0, .29, -.008).c("black") + ico(.012, 0).at(0, .308, -.008).c("gold") + tube([(0, .307, -.008), (.17, .307, .05), (.2, .29, .06), (.2, .2, .06)], .004, 4).c("gold") + cone(.014, .06, 6).at(.2, .15, .06).c("gold")
    if k == "propeller":
        cp = crownh("red", .162).cif("blue", lambda x, y, z: x * z > 0).cif("yellow", lambda x, y, z: x > 0 and z > 0) + box(.2, .016, .12, .007).rx(8).at(0, .212, .18).c("yellow")
        return Obj(cp + cyl(.006, .06, 5).at(0, .345, -.008).c("gold")).node("prop", box(.26, .008, .035, .003).at(0, .405, -.008).c("yellow") + ico(.014, 0).at(0, .41, -.008).c("red"), (0, .405, -.008)).anim("spin", {"prop": [(i * .1, (0, 90 * i, 0)) for i in range(5)]})
    if k == "jester":
        L = lambda p, c: tube(p, [.075, .06, .04, .015], 8).c(c) + ico(.022, 1).at(*p[-1]).c("gold")
        return crownh("purple", .152, .1, .2) + L([(.05, .26, 0), (.16, .36, 0), (.25, .32, 0), (.29, .23, 0)], "red") + L([(-.05, .26, 0), (-.16, .36, 0), (-.25, .32, 0), (-.29, .23, 0)], "yellow") + L([(0, .28, -.03), (0, .42, -.05), (0, .46, .05), (0, .4, .12)], "green") + torus(.15, .015, 16, 4).at(0, .205, -.008).c("gold")
    if k == "turban":
        return sum(torus(.12 - i * .012, .045, 16, 6).rx(8 * (-1) ** i).rz(6 * (-1) ** i).at(0, .23 + i * .045, -.01) for i in range(3)).c("white") + ico(.09, 1).at(0, .33, -.01).c("white") + ico(.022, 1).at(0, .28, .15).c("red") + extrude([(0, 0), (.03, .06), (0, .14), (-.02, .06)], .008).at(0, .3, .15).c("cyan")
    if k == "ushanka":
        return cyl(.155, .14, 16, .15).at(0, .2, -.008).c("wood_dark") + box(.26, .11, .05, .02).at(0, .22, .135).c("wood") + (box(.05, .22, .15, .02).at(.15, .02, -.02)).mx().c("wood") + extrude(star(5, .03, .012), .01).at(0, .275, .163).c("red")
    if k == "nurse":
        return extrude([(-.13, 0), (.13, 0), (.15, .1), (-.15, .1)], .03, .004).rx(-10).at(0, .27, .07).c("white") + (box(.05, .016, .01) + box(.016, .05, .01).at(0, -.017, 0)).rx(-10).at(0, .32, .078).c("red")
    if k == "bandana":
        return crownh("red", .152, .13, .195) + (ico(.012, 0).at(0, .25, .14)).rad(9).c("white") + ico(.025, 1).at(0, .2, -.165).c("red") + (box(.04, .13, .01).rz(20).at(.03, .07, -.17)).mx().c("red")
    if k == "earmuffs":
        return tube([(math.sin(t) * .16, .15 + math.cos(t) * .19, -.005) for t in np.linspace(-1.5, 1.5, 11)], .011, 5).c("red") + (ico(.055, 1).sc(.6, 1, 1).at(.155, .13, -.005)).mx().c("white")
    if k == "antlers":
        return tube([(math.sin(t) * .15, .17 + math.cos(t) * .165, 0) for t in np.linspace(-1.5, 1.5, 11)], .009, 5).c("wood_dark") + (tube([(.06, .33, 0), (.11, .43, 0), (.18, .5, 0), (.2, .62, 0)], [.02, .016, .013, .004], 6) + tube([(.1, .41, 0), (.06, .5, .01), (.07, .57, .01)], [.013, .01, .003], 5) + tube([(.17, .49, 0), (.26, .53, 0), (.29, .6, 0)], [.012, .01, .003], 5)).mx().c("wood")
    if k == "unicorn_horn":
        return tube([(math.sin(t) * .15, .17 + math.cos(t) * .165, .02) for t in np.linspace(-1.5, 1.5, 11)], .009, 5).c("pink") + cone(.035, .24, 9).twist(200).at(0, .33, .02).c("gold") + (extrude([(-.035, 0), (.035, 0), (.005, .08)], .02).rz(-15).at(.09, .3, .01)).mx().c("white")
    if k == "mushroom":
        return lathe([(.14, .19), (.3, .18), (.33, .24), (.27, .38), (.14, .46), (0, .48)], 16).c("red") + (cyl(.05, .012, 10).rx(48).at(0, .37, .275)).rad(6).c("white") + cyl(.04, .012, 10).at(0, .472, 0).c("white")
    if k == "pumpkin":
        return sum(ico(.13, 2).sc(.7, 1.25, 1).at(0, .15, .1).ry(q) for q in range(0, 360, 45)).c("orange") + cyl(.025, .08, 6, .018).at(0, .29, 0).c("green") + (extrude([(-.035, 0), (.035, 0), (0, .06)], .02).at(.075, .17, .218)).mx().c("black") + extrude([(-.09, .03), (-.05, 0), (.05, 0), (.09, .03), (.04, .02), (-.04, .02)], .02).at(0, .07, .228).c("black")
    if k == "cardboard_box":
        return box(.42, .42, .42).at(0, -.04, 0).c("wood_light") + (box(.07, .07, .01).at(.09, .15, .21)).mx().c("black") + box(.16, .025, .01).at(0, .06, .21).c("black") + box(.06, .425, .425).at(0, -.04, 0).c("sand") + (box(.2, .01, .42).rz(35).at(.28, .42, 0)).mx().c("wood_light")
    if k == "fez":
        return cyl(.125, .16, 16, .1).at(0, .24, -.008).c("red_dark") + tube([(0, .402, -.008), (.08, .405, .02), (.125, .37, .04), (.13, .28, .045)], .004, 4).c("black") + cone(.012, .05, 6).at(.13, .23, .045).c("black")
    if k == "spartan":
        return ico(.175, 2).sc(.95, 1.05, 1.05).at(0, .17, -.01).c("bronze") + box(.03, .16, .03, .006).at(0, .08, .17).c("bronze") + (box(.11, .22, .035, .012).ry(28).at(.1, -.05, .135).c("bronze") + ico(.035, 1).sc(1.3, .6, .5).at(.062, .165, .155).c("black")).mx() + sum(box(.035, .09, .055).at(0, .17, 0).rx(q) for q in range(-115, 50, 12)).at(0, .17, -.01).c("red")
    if k == "robot_head":
        return box(.34, .34, .32, .03).at(0, -.01, 0).c("silver") + (cyl(.05, .02, 12).rx(90).at(.08, .2, .155).c("glow_cyan") + cyl(.05, .04, 10).rz(-90).at(.17, .16, 0).c("gray")).mx() + box(.18, .05, .015).at(0, .06, .155).c("black") + (box(.02, .05, .02).cen(5, .036)).at(0, .06, .156).c("silver") + cyl(.008, .1, 5).at(0, .33, 0).c("steel") + ico(.025, 1).at(0, .44, 0).c("glow_red")
    g = torus(.14, .03, 16, 6).sc(1, 1.15, 1.02)
    return ico(.21, 2).sc(.95, 1, 1.05).at(0, .17, -.06).c("gray") + g.rx(80).at(0, .14, .11).c("white") + cyl(.13, .01, 16).rx(90).at(0, .14, .1).c("maroon") + sum(cone(.018, .05, 4).rx(180).at(-.09 + i * .036, .265 - abs(i - 2.5) * .012, .14) for i in range(6)).c("white") + extrude([(0, 0), (-.12, .14), (-.17, .14), (-.13, 0)], .03, .006).ry(-90).at(0, .34, .02).c("gray") + (ico(.022, 1).at(.13, .28, .07)).mx().c("black")


@model("wearable hat headwear helmet clothing", v={n: dict(k=n) for n in ("cap_red", "cap_blue", "cap_black", "cap_green", "cap_white", "beanie_red", "beanie_blue", "beanie_gray", "top_hat", "bowler", "fedora", "cowboy", "sombrero", "straw", "sun_hat", "beret", "chef", "hard_hat_yellow", "hard_hat_white", "police", "sailor", "captain", "tricorn", "wizard", "witch", "santa", "party", "crown_gold", "crown_silver", "tiara", "viking", "astronaut", "motorbike", "headband", "bunny_ears", "cat_ears", "devil_horns", "halo", "flower_crown", "graduation", "propeller", "jester", "turban", "ushanka", "nurse", "bandana", "earmuffs", "antlers", "unicorn_horn", "mushroom", "pumpkin", "cardboard_box", "fez", "spartan", "robot_head", "shark")}, pivot="head")
def hat(k):
    m = _hat(k)
    return m if isinstance(m, Obj) else m.sc(1.08, 1, 1.08)  # room for hair


@model("wearable face glasses mask beard", v={n: dict(k=n) for n in ("glasses_round", "glasses_square", "glasses_sun", "glasses_aviator", "glasses_heart", "glasses_3d", "glasses_star", "glasses_pixel", "monocle", "eyepatch", "goggles", "goggles_ski", "vr_headset", "visor_scifi", "clown_nose", "mask_medical", "mask_gas", "mask_ninja", "mask_bandit", "mask_masquerade", "mask_skull", "mask_hero", "moustache", "moustache_curly", "beard_full", "beard_long", "goatee", "headphones", "headset", "snorkel", "disguise", "earrings")}, pivot="head")
def face(k):
    E, Y, Z = .058, .166, .138
    arms = lambda c: (rod((.115, Y + .01, Z - .002), (.133, Y + .01, -.02), .005, 4)).mx().c(c)
    lens = lambda sh, c: (extrude(sh, .008).at(E, Y, Z).c(c)).mx()
    br = lambda c: rod((-.02, Y + .008, Z), (.02, Y + .008, Z), .005, 4).c(c)
    ring = lambda sh, c: (tube([(x + E, y + Y, Z) for x, y in sh], .005, 4, loop=True)).mx().c(c)
    circ = [(x * .042, y * .042) for x, y in ngon(14)]
    if k.startswith("glasses"):
        t = k[8:]
        sq = [(.045, .032), (-.04, .03), (-.036, -.028), (.04, -.03)]
        if t == "round":
            return ring(circ, "black") + lens(circ, "glass") + br("black") + arms("black")
        if t == "square":
            return ring(sq, "wood_dark") + lens(sq, "glass") + br("wood_dark") + arms("wood_dark")
        if t == "sun":
            return lens(sq, "black") + br("black") + arms("black")
        if t == "aviator":
            P = [(.046, .026), (-.036, .028), (-.034, -.01), (-.01, -.038), (.03, -.034), (.046, -.008)]
            return ring(P, "gold") + lens(P, "glass_amber") + br("gold") + arms("gold")
        if t == "heart":
            return (extrude(HEART, .012).sc(.1, .1, 1).at(E, Y, Z)).mx().c("hotpink") + br("hotpink") + arms("hotpink")
        if t == "star":
            return lens(star(5, .058, .028), "yellow") + br("yellow") + arms("yellow")
        if t == "3d":
            return box(.24, .075, .008).at(0, Y - .037, Z).c("white") + box(.075, .045, .01).at(E, Y - .022, Z).c("red") + box(.075, .045, .01).at(-E, Y - .022, Z).c("cyan") + arms("white")
        return box(.25, .022, .012).at(0, Y + .012, Z).c("black") + (box(.075, .022, .012).at(E, Y - .01, Z) + box(.05, .022, .012).at(E, Y - .032, Z) + box(.018, .012, .014).at(E - .018, Y - .004, Z).c("white")).mx().cif("black", lambda x, y, z: abs(abs(x) - .04) > .012 or y < Y - .006) + arms("black")
    if k == "monocle":
        return tube([(x + E, y + Y, Z) for x, y in circ], .006, 4, loop=True).c("gold") + extrude(circ, .006).at(E, Y, Z).c("glass") + tube([(E + .03, Y - .03, Z), (E + .05, .06, Z - .01), (E + .06, -.06, .11)], .003, 3).c("gold")
    if k == "eyepatch":
        return extrude([(-.036, .03), (.036, .03), (.034, -.01), (0, -.036), (-.034, -.01)][::-1], .012, .003).at(E, Y, .134).c("black") + tube([(E + .03, Y + .03, .134), (.133, Y + .055, .05), (.133, Y + .07, -.06), (0, Y + .09, -.155), (-.133, Y + .09, -.06), (-.133, Y + .085, .05), (0, Y + .06, .135), (E - .03, Y + .03, .134)], .006, 4).c("black")
    if k in ("goggles", "goggles_ski", "snorkel"):
        band = tube([(math.sin(t) * .148, Y, math.cos(t) * .142 - .005) for t in np.linspace(.85, math.tau - .85, 15)], .014, 5).sc(1, 1.3, 1).at(0, -Y * .3, 0)
        if k == "goggles":
            return band.c("leather") + (cyl(.046, .05, 14).at(0, 0, 0).rx(90).at(E, Y, .115).c("brass") + cyl(.036, .008, 14).rx(90).at(E, Y, .162).c("glass_green")).mx() + box(.03, .02, .02).at(0, Y - .01, .14).c("leather_dark")
        m = band.c("black") + box(.27, .11, .05, .02).at(0, Y - .055, .115).c("orange" if k == "goggles_ski" else "blue") + box(.235, .078, .05, .015).at(0, Y - .04, .123).c("glass_amber" if k == "goggles_ski" else "glass_blue")
        return m if k == "goggles_ski" else m + tube([(.0, .05, .16), (.1, .04, .15), (.17, .1, .06), (.18, .3, .0), (.17, .45, -.03)], .014, 7).c("yellow") + torus(.015, .006, 8, 4).at(.17, .45, -.03).c("red")
    if k == "vr_headset":
        return box(.25, .13, .1, .02).at(0, Y - .065, .13).c("white") + box(.22, .1, .02, .01).at(0, Y - .05, .175).c("black") + (box(.02, .035, .22).at(.133, Y - .015, .02) + box(.02, .06, .03).at(.133, Y - .03, -.08)).mx().c("gray") + tube([(math.sin(t) * .14, Y, math.cos(t) * .14 - .01) for t in np.linspace(1.8, math.tau - 1.8, 9)], .015, 5).c("gray") + box(.035, .012, .3).at(0, .337, -.0).c("gray") + box(.03, .01, .01).at(0, Y - .03, .187).c("glow_cyan")
    if k == "visor_scifi":
        return sweep([(math.sin(t) * .15, Y, math.cos(t) * .155 - .005) for t in np.linspace(-1.35, 1.35, 13)], [(-.006, -.03), (.006, -.03), (.006, .03), (-.006, .03)]).c("glow_cyan") + (cyl(.035, .025, 12).rz(-90).at(.135, Y, .02)).mx().c("charcoal") + sweep([(math.sin(t) * .154, Y + .034, math.cos(t) * .159 - .005) for t in np.linspace(-1.35, 1.35, 13)], [(-.008, -.006), (.008, -.006), (.008, .006), (-.008, .006)]).c("charcoal")
    if k == "clown_nose":
        return ico(.038, 2).at(0, .12, .16).c("red")
    if k == "mask_medical":
        return box(.2, .12, .05, .02).at(0, .025, .115).c("sky") + sum(box(.19, .005, .006).at(0, .05 + i * .025, .141) for i in range(3)).c("white") + (rod((.1, .13, .12), (.14, .12, -.02), .003, 3) + rod((.1, .04, .12), (.14, .08, -.02), .003, 3)).mx().c("white")
    if k == "mask_gas":
        return ico(.15, 2).sc(.95, 1.05, .8).at(0, .13, .045).c("charcoal") + (cyl(.045, .03, 14).rx(75).ry(18).at(.06, .16, .14).c("gunmetal") + cyl(.036, .034, 14).rx(75).ry(18).at(.06, .16, .14).c("glass_green") + cyl(.04, .06, 12).rx(90).ry(48).at(.075, .035, .13).c("olive")).mx() + cyl(.045, .05, 12).rx(90).at(0, .06, .16).c("gunmetal")
    if k in ("mask_ninja", "mask_bandit"):
        c = "black" if k == "mask_ninja" else "red"
        if k == "mask_ninja":
            return box(.275, .13, .27, .05).at(0, .005, 0).c(c) + box(.27, .085, .27, .04).at(0, .2, 0).c(c) + crownh(c, .15, .12, .24) + box(.2, .025, .02).at(0, .215, .132).c("steel") + (box(.03, .16, .012).rz(18).at(.03, .04, -.16)).mx().c(c)
        return loft([[(x * w, y, z * d) for x, z in ngon(14)] for y, w, d in ((-.06, .06, .1), (.03, .14, .15), (.125, .145, .148))]).c(c) + (ico(.01, 0).at(0, .08, .15)).rad(5, 110, -44).c("white") + ico(.025, 1).at(0, .1, -.155).c(c)
    if k in ("mask_masquerade", "mask_hero"):
        c = "purple" if k == "mask_masquerade" else "red"
        P = [(0, .02), (.05, .05), (.13, .045), (.135, 0), (.09, -.04), (.03, -.03), (0, -.01)]
        o = extrude([(x, y) for x, y in P] + [(-x, y) for x, y in P[::-1] if x], .014, .003).at(0, Y, .135)
        return flip(o).c(c) + (ico(.022, 1).sc(1.4, .7, .5).at(E, Y, .143)).mx().c("white") + ((sum(extrude([(0, 0), (.022, .08), (0, .2), (-.018, .08)], .005).rz(q).at(-.12, Y + .03, .135).c(d) for q, d in ((10, "cyan"), (30, "hotpink"), (50, "gold"))) + ico(.016, 0).at(0, Y + .035, .145).c("gold")) if k == "mask_masquerade" else Mesh())
    if k == "mask_skull":
        return box(.265, .2, .06, .03).at(0, .1, .11).c("bone") + box(.18, .09, .05, .02).at(0, .02, .115).c("bone") + (ico(.04, 1).sc(1, 1, .5).at(E, Y, .14)).mx().c("black") + cone(.018, .04, 3).at(0, .1, .142).c("black") + (box(.004, .045, .01).cen(6, .024)).at(0, .035, .139).c("black") + box(.13, .004, .01).at(0, .056, .139).c("black")
    if k == "moustache":
        return (tube([(0, .078, .14), (.04, .082, .138), (.085, .062, .125)], [.016, .018, .004], 6)).mx().c("hair_brown")
    if k == "moustache_curly":
        return (tube(curve([(0, .078, .14), (.05, .07, .138), (.1, .075, .125), (.12, .11, .12), (.1, .118, .122)], 1), [.014, .017, .016, .013, .01, .007, .005, .004, .003], 6)).mx().c("hair_black")
    if k in ("beard_full", "beard_long"):
        h = .13 if k == "beard_full" else .3
        return extrude([(-.12, .1), (.12, .1), (.115, 0), (.05, -h), (-.05, -h), (-.115, 0)][::-1], .06, .015).at(0, .01, .11).c("hair_brown" if k == "beard_full" else "hair_gray") + (tube([(0, .078, .14), (.04, .082, .138), (.085, .06, .13)], [.018, .02, .01], 6) + box(.03, .14, .1, .01).at(.122, .04, .06)).mx().c("hair_brown" if k == "beard_full" else "hair_gray") + box(.05, .014, .01).at(0, .05, .142).c("clay")
    if k == "goatee":
        return cone(.03, .07, 6).rx(180).at(0, .03, .125).c("hair_black") + (tube([(0, .078, .137), (.035, .076, .135), (.045, .035, .13)], [.009, .009, .006], 5)).mx().c("hair_black")
    if k in ("headphones", "headset"):
        c = "red" if k == "headphones" else "black"
        m = tube([(math.sin(t) * .16, .15 + math.cos(t) * .2, 0) for t in np.linspace(-1.5, 1.5, 13)], .013, 6).c(c) + (cyl(.055, .035, 14).rz(-90).at(.135, .13, 0).c("black") + cyl(.04, .04, 14).rz(-90).at(.138, .13, 0).c(c)).mx()
        return m if k == "headphones" else m + tube([(.165, .12, .01), (.16, .05, .1), (.06, .035, .165)], .006, 5).c("gray") + ico(.016, 1).at(.055, .035, .167).c("glow_green")
    if k == "disguise":
        return ring(circ, "black") + br("black") + arms("black") + tube([(0, .17, .15), (0, .115, .185), (0, .1, .17)], [.012, .026, .012], 7).c("skin2") + (tube([(0, .078, .16), (.045, .075, .15), (.075, .055, .14)], [.016, .02, .006], 6) + rod((.03, .225, .14), (.095, .23, .13), .009, 5)).mx().c("black")
    return (torus(.022, .004, 12, 4).rx(90).at(.138, .085, 0).c("gold") + ico(.007, 0).at(.142, .11, 0).c("cyan")).mx()


@model("wearable back backpack cape wings", v={n: dict(k=n) for n in ("backpack_red", "backpack_blue", "backpack_hiking", "backpack_kitty", "cape_red", "cape_blue", "cape_black", "cape_royal", "wings_angel", "wings_bat", "wings_butterfly", "wings_dragon", "wings_fairy", "wings_mech", "jetpack", "quiver", "turtle_shell", "swords", "greatsword", "shield", "oxygen_tank", "parachute", "scroll", "katanas", "balloon_pack")}, pivot="torso")
def back(k):
    a, _, b = k.partition("_")
    B = -.11
    strap = lambda c: (tube([(.1, .44, B), (.11, .49, 0), (.11, .4, .125), (.12, .2, .125), (.15, .08, B)], .014, 5)).mx().c(c)
    if a == "backpack":
        if b == "hiking":
            return strap("black") + box(.32, .46, .18, .04).at(0, .05, B - .1).c("green") + box(.33, .1, .2, .04).at(0, .48, B - .1).c("olive") + box(.24, .2, .06, .02).at(0, .1, B - .21).c("olive") + (box(.06, .18, .12, .02).at(.18, .1, B - .1)).mx().c("olive") + cyl(.065, .4, 10).at(0, -.2, 0).rz(90).at(0, .64, B - .1).c("orange") + cyl(.06, .38, 10).at(0, -.19, 0).rz(90).at(0, .0, B - .1).c("blue")
        c = {"red": "red", "blue": "blue", "kitty": "pink"}[b]
        m = strap("charcoal" if b != "kitty" else "hotpink") + box(.28, .34, .14, .045).at(0, .08, B - .08).c(c) + box(.22, .16, .05, .02).at(0, .1, B - .165).c("charcoal" if b != "kitty" else "white") + tube([(-.04, .42, B - .06), (0, .46, B - .06), (.04, .42, B - .06)], .008, 4).c("black")
        return m + ((cone(.05, .09, 4).at(.09, .4, B - .08).c("pink") + ico(.013, 0).at(.05, .19, B - .19).c("black")).mx() + ico(.01, 0).at(0, .165, B - .192).c("hotpink") if b == "kitty" else box(.18, .012, .01).at(0, .235, B - .187).c("gray"))
    if a == "cape":
        c = {"red": "red", "blue": "blue", "black": "black", "royal": "purple"}[b]
        N = 9
        rows = []
        for y, w, z in ((.47, .17, -.105), (.3, .21, -.15), (0, .27, -.19), (-.4, .34, -.25), (-.75, .4, -.32)):
            rows.append([(-w + 2 * w * i / (N - 1), y, z + .025 * math.cos(i * math.pi) * (0.47 - y)) for i in range(N)] + [(-w + 2 * w * i / (N - 1), y, z - .014 + .025 * math.cos(i * math.pi) * (0.47 - y)) for i in range(N - 1, -1, -1)])
        m = flip(loft(rows)).c(c)
        if b == "royal":
            m = m.cif("white", lambda x, y, z: y < -.62)
        z = (0, 0, 0)
        return Obj((tube([(.17, .47, -.1), (.17, .5, 0), (.09, .46, .115)], .02, 5)).mx().c("white" if b == "royal" else c) + (ico(.024, 1).at(.09, .455, .12)).mx().c("gold") + rod((-.09, .455, .125), (.09, .455, .125), .006, 4).c("gold")).node("cloth", m, (0, .47, -.1)).anim("flow", {"cloth": [(0, (6, 0, 0)), (.6, (18, 0, 2)), (1.2, (6, 0, 0)), (1.8, (14, 0, -2)), (2.4, (6, 0, 0))]})
    if a == "wings":
        if b == "angel":
            w = sum(flip(extrude([(0, 0), (.05, .03), (.05 + l, -.01), (.05 + l * 1.05, -.05), (.05 + l, -.08), (0, -.07)][::-1], .016)).rz(q).at(.05 + i * .035, .36 + i * .03, B - .03 - i * .003) for i, (l, q) in enumerate(((.28, -62), (.38, -48), (.46, -33), (.52, -18), (.54, -3), (.5, 12)))).c("white") + tube([(.02, .33, B - .03), (.15, .5, B - .04), (.35, .62, B - .04), (.55, .6, B - .04)], [.03, .045, .04, .02], 7).c("snow")
        elif b in ("bat", "dragon"):
            c, d = ("charcoal", "purple") if b == "bat" else ("red_dark", "orange")
            s = 1 if b == "bat" else 1.35
            tip = [(.75, .62), (.72, .12), (.5, -.08), (.27, -.02), (.05, .1)]
            j = (.33, .68)
            mem = [(.02, .3), j, tip[0], (.66, .38), tip[1], (.56, .15), tip[2], (.38, .14), tip[3], (.17, .15), tip[4]]
            w = (flip(extrude([(x, y) for x, y in mem][::-1], .012)).c(d) + (tube([(.02, .3, 0), (j[0], j[1], 0), (*tip[0], 0)], [.028, .024, .004], 6) + sum(rod((j[0], j[1], 0), (*t, 0), .014, 5) for t in tip[1:4]) + cone(.02, .07, 5).at(j[0], j[1], 0)).c(c)).at(0, -.3, 0).sc(s).at(0, .32, B - .03)
        elif b in ("butterfly", "fairy"):
            up = [(0, 0), (.12, .2), (.32, .38), (.5, .4), (.55, .26), (.45, .08), (.2, -.02)]
            lo = [(0, 0), (.2, -.03), (.38, -.12), (.4, -.27), (.28, -.4), (.14, -.32)]
            c = ("orange", "black", "yellow") if b == "butterfly" else ("glass_blue", "glow_cyan", "glow_pink")
            ins = lambda P, f: [(x * f + .035, y * f) for x, y in P]
            w = (sum((flip(extrude(P[::-1], .008)).c(c[1] if b == "butterfly" else c[0]) + (flip(extrude(ins(P, .8)[::-1], .014)).c(c[0]) if b == "butterfly" else tube([(x, y, 0) for x, y in P], .008, 4, loop=True).c(c[1]))) for P in (up, lo)) + sum(cyl(.03, .02, 9).rx(90).at(x, y, -.01).c(c[2]) for x, y in ((.4, .29), (.28, -.24)))).at(.02, .28, B - .02)
        else:
            w = sum(flip(extrude([(0, 0), (l, .02), (l + .08, -.05), (l, -.09), (0, -.07)][::-1], .02, .004)).rz(q).at(.12, .4, B - .06 - i * .012).c("steel" if i % 2 else "gunmetal") for i, (l, q) in enumerate(((.35, -58), (.5, -36), (.6, -14), (.62, 8)))) + box(.14, .1, .06, .015).at(.09, .34, B - .06).c("charcoal") + (cyl(.02, .025, 8).rx(90).at(.12, .4, B - .03)).c("glow_cyan") + ico(.025, 0).at(.72, .47, B - .1).c("glow_cyan")
        o = Obj(box(.12, .16, .03, .01).at(0, .25, B - .01).c("white" if b == "angel" else "charcoal"))
        A = [(0, (0, 0, 0)), (.3, (0, 38, 12)), (.6, (0, -12, -8)), (.9, (0, 0, 0))]
        return o.node("wing_l", w, (.02, .3, B)).node("wing_r", w.flip("x"), (-.02, .3, B)).anim("flap", {"wing_l": A, "wing_r": [(t, (x, -y, -z)) for t, (x, y, z) in A]})
    if k in ("jetpack", "oxygen_tank"):
        c = "red" if k == "jetpack" else "yellow"
        t = cyl(.075, .34, 12).at(.09, .08, B - .09).c(c) + dome(.075, 12, 3, .06).at(.09, .42, B - .09).c("silver") + (cone(.06, .07, 10).at(.09, .02, B - .09).c("charcoal") + cone(.05, .16, 7).rx(180).at(.09, .02, B - .09).c("glow_orange") if k == "jetpack" else cyl(.05, .02, 9).at(.09, .06, B - .09).c("charcoal") + torus(.077, .008, 12, 4).at(.09, .3, B - .09).c("black"))
        return strap("black") + t.mx() + box(.1, .26, .08, .015).at(0, .12, B - .05).c("gray") + ((extrude([(0, 0), (.1, -.06), (.1, -.13), (0, -.12)][::-1], .016).at(.16, .25, B - .09)).mx().c("white") if k == "jetpack" else tube([(.09, .49, B - .09), (.16, .52, B), (.16, .56, .08), (.05, .56, .16)], .012, 6).c("black"))
    if k == "quiver":
        return (cyl(.06, .42, 10, .075).c("leather") + torus(.077, .01, 10, 4).at(0, .41, 0).c("gold") + sum(rod((x, .2, z), (x, .55, z), .006, 4).c("wood_light") + (box(.03, .08, .003) + box(.003, .08, .03)).at(x, .48, z).c(c) for x, z, c in ((.03, .02, "red"), (-.03, .02, "white"), (0, -.035, "red"), (.02, -.02, "white")))).at(0, -.15, 0).rz(24).at(-.02, .2, B - .08) + tube([(-.13, .47, -.09), (-.14, .48, .05), (0, .28, .13), (.16, .06, .1), (.16, .02, -.1)], .012, 5).c("leather_dark")
    if k == "turtle_shell":
        return strap("wood") + ico(.25, 2).sc(.95, 1.15, .55).at(0, .22, B - .03).c("green") + torus(.24, .025, 18, 5).rx(90).sc(.98, 1.18, 1).at(0, .22, B - .02).c("cream") + sum(cyl(.06, .015, 6).rx(-90).at(x, y, z).c("leaf_dark") for x, y, z in ((0, .24, B - .16), (.1, .36, B - .125), (-.1, .36, B - .125), (.1, .1, B - .125), (-.1, .1, B - .125)))
    if k in ("swords", "katanas", "greatsword"):
        def sw_(L, c):
            return extrude([(-.022, 0), (.022, 0), (.022, L - .06), (0, L), (-.022, L - .06)], .012, .004).rz(180).c("leather_dark" if c == "red" else c) + box(.12, .02, .03, .005).c("gold") + cyl(.013, .14, 7).c(c) + ico(.02, 1).at(0, .15, 0).c("gold")
        if k == "greatsword":
            return (extrude([(-.05, 0), (.05, 0), (.045, 1.0), (0, 1.12), (-.045, 1.0)], .02, .006).rz(180).c("steel") + box(.24, .035, .04, .008).c("gold") + cyl(.016, .26, 7).c("leather") + ico(.03, 1).at(0, .27, 0).c("red")).rz(-35).at(.24, .58, B - .04) + tube([(-.13, .47, -.09), (-.14, .48, .05), (0, .28, .13), (.16, .06, .1), (.16, .02, -.1)], .012, 5).c("leather_dark")
        c = "red" if k == "swords" else "black"
        return sw_(.75, c).rz(-38).at(.2, .52, B - .04) + sw_(.75, c).rz(38).at(-.2, .52, B - .07) + ico(.035, 1).sc(1, 1, .5).at(0, .27, B - .09).c("gold")
    if k == "shield":
        return cyl(.27, .03, 20).rx(-90).at(0, .22, B - .02).c("blue") + torus(.27, .02, 20, 5).rx(90).at(0, .22, B - .045).c("steel") + dome(.08, 12, 3, .05).rx(-90).at(0, .22, B - .05).c("steel") + (box(.03, .5, .01).at(0, -.03, B - .053) + box(.5, .03, .01).at(0, .205, B - .053)).c("white")
    if k == "parachute":
        return strap("black") + box(.3, .38, .13, .04).at(0, .05, B - .07).c("orange") + (box(.28, .02, .135).at(0, .15, B - .072) + box(.28, .02, .135).at(0, .3, B - .072)).c("black") + torus(.025, .006, 9, 4).rx(90).at(.16, .25, .12).c("red")
    if k == "scroll":
        return (cyl(.055, .5, 12).at(0, -.25, 0).rz(65).c("cream") + pipe(.058, .04, .1, 12).at(0, -.05, 0).rz(65).c("red") + (cyl(.03, .05, 8).at(0, .25, 0) + cyl(.03, .05, 8).at(0, -.3, 0)).rz(65).c("wood_dark")).at(0, .24, B - .06) + tube([(-.13, .47, -.09), (-.14, .48, .05), (0, .28, .13), (.16, .06, .1), (.16, .02, -.1)], .012, 5).c("red")
    return strap("wood") + box(.2, .2, .08, .02).at(0, .1, B - .05).c("wood") + sum(rod((0, .25, B - .05), (x, y - .12, z), .004, 3).c("white") + ico(.12, 2).sc(1, 1.2, 1).at(x, y, z).c(c) for x, y, z, c in ((-.2, .85, -.2, "red"), (.05, 1.0, -.25, "yellow"), (.24, .82, -.15, "blue"), (-.02, .78, -.38, "green"), (.12, .72, -.05, "pink")))


@model("wearable top armor vest necklace clothing", v={n: dict(k=n) for n in ("breastplate_iron", "breastplate_gold", "breastplate_leather", "vest_bullet", "vest_hivis", "vest_fishing", "life_jacket", "scarf_red", "scarf_blue", "necklace_gold", "necklace_pearl", "amulet", "tie_red", "tie_blue", "bow_tie", "medal", "apron", "sash", "lei", "bandolier", "badge", "camera", "collar_ruff", "hoodie_hood", "chain_heavy", "lab_coat_collar")}, pivot="torso")
def top(k):
    tor = lambda g=1.08, y0=.01, y1=.47: sect([(-.108 * g, y0 + .02, y1 - .04, .28, .35), (-.02, y0, y1, .345, .43), (.05, y0, y1 - .02, .345, .41), (.118 * g, y0 + .03, y1 - .1, .28, .32)], .2)
    neckl = lambda r=.1, d=.1: [(math.sin(t) * r, .48 - d * max(0, math.cos(t)) ** 1.3, math.cos(t) * r + .045 * max(0, math.cos(t)) ** .3) for t in np.linspace(0, math.tau, 21)[:-1]]
    a, _, b = k.partition("_")
    if a == "breastplate":
        c, d = {"iron": ("steel", "gold"), "gold": ("gold", "red"), "leather": ("leather", "bronze")}[b]
        return tor(1.12).c(c) + (ico(.09, 1).sc(1, .75, .35).at(.085, .32, .115)).mx().c(c) + box(.012, .34, .02).at(0, .06, .128).c(d) + torus(.105, .016, 14, 4).at(0, .465, 0).c(d) + (box(.3, .025, .27, .008).at(0, .02, 0)).c(d) + (sum(ico(.01, 0).at(.13, y, .125) for y in (.08, .16)) if b == "leather" else Mesh()).mx().c(d)
    if a == "vest":
        c, d = {"bullet": ("charcoal", "black"), "hivis": ("orange", "yellow"), "fishing": ("olive", "sand")}[b]
        m = tor().c(c)
        if b == "hivis":
            return m + (box(.365, .035, .285, .03).at(0, .1, .004) + box(.04, .42, .29, .01).at(.11, .03, .002).mx()).c("yellow") + box(.008, .4, .01).at(0, .04, .135).c("black")
        if b == "bullet":
            return m + sum(box(.08, .11, .035, .008).at(-.1 + i * .1, .06, .135) for i in range(3)).c(d) + box(.2, .06, .012).at(0, .27, .128).c(d) + (box(.05, .03, .3).at(.13, .44, 0)).mx().c(d) + cyl(.018, .1, 7).at(.13, .28, .135).c("gray") + box(.36, .05, .28, .02).at(0, .17, 0).c(d)
        return m + (box(.09, .08, .03, .008).at(.09, .07, .13) + box(.08, .06, .03, .008).at(.09, .24, .13)).mx().c(d) + torus(.02, .005, 8, 3).rx(90).at(.09, .33, .135).c("silver") + rod((-.09, .36, .13), (-.09, .32, .14), .004, 3).c("red")
    if k == "life_jacket":
        return tor(1.25).c("orange") + (box(.13, .36, .06, .025).at(.09, .04, .13)).mx().c("orange") + (box(.33, .03, .3, .02).at(0, .1, .02) + box(.33, .03, .3, .02).at(0, .24, .02)).c("black") + (box(.05, .035, .01).at(0, .1, .175) + box(.05, .035, .01).at(0, .24, .175)).c("silver") + torus(.12, .04, 14, 6).at(0, .46, -.02).c("orange")
    if a == "scarf":
        return torus(.095, .045, 14, 6).sc(1.1, 1, 1.15).at(0, .485, .0).c(b) + torus(.1, .035, 14, 6).rx(10).at(0, .455, .01).c(b) + box(.08, .32, .03, .01).rz(5).at(.07, .14, .15).c(b) + box(.082, .03, .032, .008).rz(5).at(.075, .18, .15).c("white") + (box(.01, .04, .01).cen(5, .016)).at(.085, .1, .15).c("white")
    if k == "necklace_gold":
        return tube(neckl(.1, .14), .007, 5, loop=True).c("gold")
    if k == "necklace_pearl":
        return sum(ico(.014, 1).at(*p) for p in neckl(.095, .1)).c("white")
    if k == "amulet":
        return tube(neckl(.095, .16), .005, 4, loop=True).c("wood_dark") + cyl(.035, .01, 6).rx(90).at(0, .27, .135).c("gold") + ico(.02, 1).at(0, .27, .147).c("glow_green")
    if a == "tie":
        return extrude([(-.02, .4), (.02, .4), (.014, .37), (.034, .1), (0, .06), (-.034, .1), (-.014, .37)][::-1], .012, .003).at(0, .03, .132).c(b) + sum(box(.05, .01, .013).rz(-30).at(0, .16 + i * .06, .133) for i in range(4)).c("white" if b == "red" else "yellow") + box(.2, .03, .2, .01).at(0, .45, .01).c("white")
    if k == "bow_tie":
        return (extrude([(0, .012), (.06, .035), (.06, -.035), (0, -.012)][::-1], .025, .005)).mx().at(0, .44, .13).c("red") + box(.022, .03, .032, .005).at(0, .425, .13).c("red_dark")
    if k == "medal":
        return (box(.03, .16, .006).rz(16).at(.035, .27, .13)).mx().c("blue") + cyl(.045, .012, 18).rx(90).at(0, .22, .13).c("gold") + extrude(star(5, .025, .011), .006).at(0, .22, .145).c("orange")
    if k == "apron":
        return box(.26, .4, .02, .006).at(0, .0, .128).c("white") + box(.34, .4, .02, .006).rx(4).at(0, -.42, .13).c("white") + box(.36, .03, .27, .02).at(0, .01, 0).c("red") + (tube([(.11, .39, .13), (.1, .47, .05), (0, .47, -.1)], .01, 4)).mx().c("red") + box(.18, .1, .012).at(0, -.2, .15).c("red")
    if k == "sash":
        return sweep([(-.14, .47, -.02), (-.13, .44, .09), (-.05, .32, .135), (.08, .12, .135), (.165, .02, .06), (.17, -.0, -.05), (.08, .14, -.125), (-.06, .34, -.125), (-.14, .47, -.02)], [(-.035, 0), (.035, 0), (.035, .012), (-.035, .012)], ups=[(0, 1, 0), (0, .3, 1), (0, 0, 1), (0, 0, 1), (1, 0, .5), (1, 0, -.5), (0, 0, -1), (0, 0, -1), (0, 1, 0)]).c("red") + ico(.03, 1).sc(1, 1, .5).at(.0, .235, .15).c("gold")
    if k == "lei":
        return sum(ico(.032, 0).at(*p).c(("hotpink", "yellow", "white", "orange", "violet")[i % 5]) for i, p in enumerate(neckl(.115, .2)))
    if k in ("bandolier", "chain_heavy"):
        P = [(-.14, .47, -.02), (-.13, .44, .09), (-.05, .32, .14), (.08, .12, .14), (.17, .02, .06)]
        if k == "bandolier":
            return tube(P, .02, 5).c("leather_dark") + sum(cyl(.011, .06, 7).at(0, -.03, 0).rz(-57).at(-.09 + i * .03, .385 - i * .047, .155) for i in range(6)).c("brass") + tube([(.17, .02, .06), (.17, .02, -.06), (0, .24, -.14), (-.14, .47, -.02)], .02, 5).c("leather_dark")
        return sum(torus(.022, .007, 9, 4).rx(90 if i % 2 else 0).rz(0 if i % 2 else 90).at(*p) for i, p in enumerate(neckl(.11, .2))).c("gold") + plaque("G").at(0, .16, .15)
    if k == "badge":
        return extrude(star(6, .045, .026), .01).at(.09, .31, .132).c("gold") + ico(.014, 1).at(.09, .31, .14).c("blue")
    if k == "camera":
        return tube(neckl(.1, .22), .006, 4, loop=True).c("black") + box(.13, .085, .05, .01).at(0, .13, .165).c("charcoal") + cyl(.034, .05, 14).rx(90).at(0, .17, .185).c("black") + cyl(.026, .052, 14).rx(90).at(0, .17, .185).c("glass_blue") + box(.05, .02, .04).at(0, .215, .165).c("silver")
    if k == "collar_ruff":
        return sum(box(.05, .035, .09, .008).rz(18 * (-1) ** i).at(0, 0, .13).ry(i * 20) for i in range(18)).at(0, .46, 0).c("white")
    if k == "hoodie_hood":
        return torus(.12, .05, 16, 6).sc(1.05, 1, 1).rx(-14).at(0, .46, -.045).c("gray") + ico(.12, 1).sc(1, .75, .5).at(0, .42, -.15).c("gray") + (rod((.03, .42, .125), (.03, .27, .14), .005, 4) + ico(.008, 0).at(.03, .265, .14)).mx().c("white")
    return (extrude([(0, 0), (.075, .03), (.1, .2), (.03, .24), (.0, .1)][::-1], .016).at(.012, .22, .13)).mx().c("white") + torus(.09, .02, 14, 5).at(0, .47, -.01).c("white") + box(.07, .06, .012).at(.1, .16, .13).c("white") + rod((.09, .18, .14), (.09, .25, .14), .005, 4).c("blue") + rod((.11, .18, .14), (.11, .245, .14), .005, 4).c("red")


def plaque(s):
    return extrude([(-.045, -.045), (.045, -.045), (.045, .045), (-.045, .045)], .012, .004).c("gold") + text(s, .06, .008).at(0, -.03, .008).c("yellow")


@model("wearable armor shoulder pauldron", v={n: dict(k=n) for n in ("iron", "gold", "spike", "fur", "scifi")}, pivot="arm")
def shoulder(k):
    c = {"iron": "steel", "gold": "gold", "spike": "charcoal", "fur": "wood", "scifi": "white"}[k]
    if k == "fur":
        g = rng(3)
        return ico(.1, 1).sc(1.1, .8, 1.1).at(0, .02, 0).c("wood_dark") + sum(cone(.025, .09, 4).rz(-60 - 25 * float(g.uniform(0, 1))).ry(float(q)).at(math.cos(math.radians(q)) * .06, .03, -math.sin(math.radians(q)) * .06) for q in range(0, 360, 30)).c("wood")
    m = dome(.115, 12, 3, .09).rz(-18).at(.012, .0, 0).c(c) + (pipe(.105, .085, .05, 12).rz(-10).at(.015, -.05, 0)).c(c)
    if k == "spike":
        return m + cone(.025, .14, 6).rz(-30).at(.03, .08, 0).c("steel") + cone(.02, .1, 6).rz(-55).at(.08, .05, 0).c("steel") + cone(.02, .1, 6).rz(-5).at(-.02, .085, 0).c("steel")
    if k == "scifi":
        return box(.2, .07, .21, .025).rz(-14).at(.02, .02, 0).c("white") + box(.05, .11, .19, .02).at(.1, -.07, 0).c("white") + box(.012, .05, .12).at(.128, -.04, 0).c("glow_cyan")
    return m + torus(.115, .01, 12, 4).rz(-18).at(.012, .0, 0).c("gold" if k == "iron" else "red") + ico(.018, 1).at(.045, .088, 0).c("gold" if k == "iron" else "red")


@model("wearable glove hand wrist", v={n: dict(k=n) for n in ("boxing", "mitten", "gauntlet", "work", "watch", "bracelet", "claws", "gadget", "wrist_guard", "foam_finger", "puppet_sock")}, pivot="forearm")
def hand(k):
    X, Y, Z = .003, -.31, .025
    if k == "boxing":
        return ico(.085, 2).sc(.9, 1.1, 1.1).at(X, Y + .035, Z + .01).c("red") + ico(.035, 1).at(X - .055, Y + .05, Z + .045).c("red") + cyl(.052, .07, 11).at(X, -.21, Z - .005).c("white")
    if k == "mitten":
        return box(.085, .125, .1, .03).at(X, Y - .01, Z).c("red") + ico(.028, 1).sc(1, 1.4, 1).at(X - .005, Y + .06, Z + .06).c("red") + torus(.04, .016, 10, 5).at(X, -.2, Z - .005).c("white")
    if k in ("gauntlet", "work"):
        c, d = ("steel", "gold") if k == "gauntlet" else ("yellow", "leather")
        return box(.08, .115, .095, .018).at(X, Y - .007, Z).c(c) + cyl(.045, .12, 10, .062).at(X + .002, -.22, Z - .008).c(c if k == "gauntlet" else d) + torus(.06, .008, 10, 4).at(X + .002, -.105, Z - .008).c(d) + (sum(box(.084, .012, .022, .004).at(X, Y + .01 + i * .03, Z + .038) for i in range(3)).c("iron") if k == "gauntlet" else Mesh())
    if k == "watch":
        return torus(.04, .01, 12, 4).sc(1, 1.4, 1).at(X, -.2, Z - .008).c("black") + cyl(.024, .014, 14).rz(-90).at(X + .036, -.2, Z - .008).c("gold") + cyl(.02, .016, 14).rz(-90).at(X + .036, -.2, Z - .008).c("white")
    if k == "bracelet":
        return sum(torus(.04, .006, 12, 4).at(X, -.2 + i * .018, Z - .008).c(c) for i, c in enumerate(("gold", "hotpink", "cyan")))
    if k == "claws":
        return box(.08, .05, .09, .012).at(X, Y + .04, Z).c("gunmetal") + sum(cone(.008, .2, 4).rx(180).at(X, Y + .05, Z - .03 + i * .03) for i in range(3)).c("steel")
    if k == "gadget":
        return box(.09, .12, .1, .02).at(X, -.17, .012).c("charcoal") + box(.012, .08, .065).at(X + .045, -.15, .012).c("glow_green") + cyl(.006, .06, 4).at(X, -.06, -.03).c("silver") + ico(.012, 0).at(X, 0, -.03).c("glow_red")
    if k == "wrist_guard":
        return cyl(.045, .14, 10, .055).at(X, -.2, .012).c("leather") + sum(torus(r, .005, 10, 3).at(X, y, .012) for r, y in ((.048, -.18), (.051, -.14), (.054, -.1))).c("gold")
    if k == "foam_finger":
        return box(.14, .17, .06, .02).rz(180).at(X, Y + .09, Z).c("blue") + box(.05, .22, .055, .018).at(X - .02, Y - .28, Z).c("blue") + box(.05, .09, .055, .015).rz(50).at(X + .06, Y + .0, Z).c("blue") + extrude(star(5, .035, .015), .064).at(X, Y, Z).c("yellow")
    return cyl(.045, .16, 10).at(X, -.24, .015).c("green") + ico(.065, 2).sc(.9, .9, 1.2).at(X, -.29, .04).c("green") + (ico(.02, 1).at(X + .03, -.245, .07).c("white") + ico(.01, 0).at(X + .03, -.245, .09).c("black")).mx() + box(.07, .012, .05).at(X, -.31, .09).c("red") + sum(cone(.012, .04, 4).rx(-60).at(X, -.2 - i * .03, -.02) for i in range(3)).c("yellow")


@model("wearable shoes boots footwear", v={n: dict(k=n) for n in ("sneaker_red", "sneaker_blue", "sneaker_white", "sneaker_neon", "boot_brown", "boot_black", "boot_cowboy", "boot_rain", "boot_iron", "boot_fur", "boot_rocket", "boot_ski", "dress", "heel", "sandal", "flip_flop", "bunny_slipper", "roller_skate", "ice_skate", "flipper", "clown", "elf")}, pivot="shin")
def shoe(k):
    G, X = -.48, -.004
    foot = lambda c, w=.118, h=.115, L=0: sect([(-.082, G, G + h, w * .95, w * .9), (.03, G, G + h, w, w * .9), (.12 + L, G, G + .078, w, w * .85), (.178 + L, G, G + .045, w * .5, w * .4)], .25).at(X, 0, 0).c(c)
    sole = lambda c, w=.126, h=.025, L=0: flip(slab([(-w / 2, .085), (-w / 2, -.12 - L), (-w * .3, -.18 - L), (w * .3, -.18 - L), (w / 2, -.12 - L), (w / 2, .085)], h)).at(X, G, 0).c(c)
    shaft = lambda c, h, r=.063, r2=.075: cyl(r, h, 11, r2).at(X, G + .08, -.018).c(c)
    a, _, b = k.partition("_")
    if a == "sneaker":
        c, d = {"red": ("red", "white"), "blue": ("blue", "white"), "white": ("white", "gray"), "neon": ("glow_green", "black")}[b]
        return foot(c) + sole(d, h=.03) + sum(box(.06, .006, .01).at(X, G + .112 - i * .012, .035 + i * .024) for i in range(3)).c(d) + torus(.052, .012, 11, 4).at(X, G + .118, -.02).c(d) + (box(.006, .025, .08).rx(-18).at(.058, G + .05, .02)).c(d).at(X, 0, 0) + (box(.006, .025, .08).rx(-18).at(-.058, G + .05, .02)).c(d).at(X, 0, 0)
    if a == "boot":
        c, d, h = {"brown": ("leather", "wood_dark", .2), "black": ("black", "charcoal", .24), "cowboy": ("leather", "leather_dark", .26), "rain": ("yellow", "charcoal", .24), "iron": ("steel", "iron", .26), "fur": ("wood_light", "wood", .2), "rocket": ("red", "charcoal", .22), "ski": ("white", "blue", .25)}[b]
        m = foot(c, .122) + sole(d) + shaft(c, h)
        top_ = G + .08 + h
        if b == "fur":
            return m + torus(.075, .03, 11, 5).at(X, top_, -.018).c("cream")
        if b == "cowboy":
            return m + box(.09, .05, .05).at(X, G, -.055).c(d) + extrude(star(5, .03, .013), .006).at(X, top_ - .09, .055).c("gold") + ico(.02, 0).at(X, G + .06, -.115).c("silver") + torus(.077, .007, 11, 4).at(X, top_, -.018).c("gold")
        if b == "iron":
            return m + sum(torus(.066 + i * .003, .007, 11, 4).at(X, G + .12 + i * .06, -.018) for i in range(4)).c("gold") + ico(.045, 1).sc(1, 1, .5).at(X, top_, .055).c("iron")
        if b == "rocket":
            return m + (cyl(.025, .09, 8).at(.085, G + .1, -.03).c("silver") + cone(.02, .07, 6).rx(180).at(.085, G + .1, -.03).c("glow_orange")).at(X, 0, 0) + (cyl(.025, .09, 8).at(-.085, G + .1, -.03).c("silver") + cone(.02, .07, 6).rx(180).at(-.085, G + .1, -.03).c("glow_orange")).at(X, 0, 0)
        if b == "ski":
            return m + sum(box(.15, .02, .03, .005).at(X, G + .1 + i * .06, .045) for i in range(4)).c("black")
        return m + (sum(rod((X - .035, G + .14 + i * .035, .055), (X + .035, G + .15 + i * .035, .055), .005, 4) for i in range(4)).c("wheat") if b in ("brown", "black") else torus(.077, .008, 11, 4).at(X, top_, -.018).c("amber"))
    if k == "dress":
        return foot("black", .114, .1) + sole("wood_dark", .118, .018) + box(.09, .02, .05).at(X, G, -.055).c("black") + (rod((X - .02, G + .1, .05), (X + .02, G + .1, .05), .004, 4)).c("charcoal")
    if k == "heel":
        return sect([(-.075, G + .07, G + .13, .08, .07), (.0, G + .05, G + .085, .075, .07), (.1, G, G + .05, .09, .075), (.165, G, G + .025, .035, .03)], .25).at(X, 0, 0).c("red") + cone(.02, .08, 6).rx(180).at(X, G + .08, -.062).c("black")
    if k in ("sandal", "flip_flop"):
        c = "leather" if k == "sandal" else "cyan"
        return sole(c, .12, .02) + (tube([(X - .058, G + .02, .09), (X, G + .075, .085), (X + .058, G + .02, .09)], .011, 5) + tube([(X - .058, G + .02, -.02), (X, G + .11, .03), (X + .058, G + .02, -.02)], .011, 5)).c("leather_dark") if k == "sandal" else sole(c, .12, .02) + (tube([(X - .058, G + .02, .02), (X - .03, G + .07, .08), (X, G + .02, .13)], .008, 5) + tube([(X + .058, G + .02, .02), (X + .03, G + .07, .08), (X, G + .02, .13)], .008, 5)).c("hotpink")
    if k == "bunny_slipper":
        return ico(.1, 2).sc(.75, .6, 1.4).at(X, G + .055, .05).c("pink") + (ico(.03, 1).sc(.7, 2.2, .5).rx(-30).at(.03, G + .15, .1).c("pink") + ico(.01, 0).at(.03, G + .09, .16).c("black")).mx().at(X, 0, 0) + ico(.012, 0).at(X, G + .07, .185).c("hotpink") + ico(.03, 1).at(X, G + .06, -.1).c("white")
    if a in ("roller", "ice"):
        w = foot("white", .118) + shaft("white", .15) + sum(rod((X - .035, G + .13 + i * .03, .05), (X + .035, G + .14 + i * .03, .05), .005, 4) for i in range(4)).c("red")
        if a == "ice":
            return w + box(.008, .05, .3, .002).at(X, G - .05, .045).c("silver") + (box(.05, .02, .05).at(X, G - .012, -.04) + box(.05, .02, .05).at(X, G - .012, .11)).c("black")
        return w + box(.09, .015, .24).at(X, G - .015, .04).c("silver") + sum(cyl(.03, .028, 10).at(0, -.014, 0).rz(-90).at(X + x, G - .035, z) for x in (-.045, .045) for z in (-.03, .12)).c("red") + cyl(.018, .03, 8).at(X, G - .04, .175).c("orange")
    if k == "flipper":
        return foot("blue", .12, .1) + flip(slab([(-.05, .06), (-.06, -.08), (-.13, -.4), (-.1, -.44), (.1, -.44), (.13, -.4), (.06, -.08), (.05, .06)], .018)).at(X, G, 0).c("blue") + sum(rod((X + x * .4, G + .02, .1), (X + x, G + .02, .42), .009, 4) for x in (-.09, 0, .09)).c("yellow")
    if k == "clown":
        return foot("red", .16, .12, .12) + sole("yellow", .17, .025, .12) + ico(.03, 1).at(X, G + .125, .05).c("yellow")
    return foot("green", .118) + tube([(X, G + .05, .15), (X, G + .06, .21), (X, G + .12, .24), (X, G + .14, .21)], [.03, .022, .014, .008], 7).c("green") + ico(.018, 1).at(X, G + .14, .205).c("gold") + sum(cone(.025, .05, 4).at(0, 0, .055).ry(q) for q in range(0, 360, 45)).at(X, G + .1, -.018).c("red")


@model("wearable belt waist", v={n: dict(k=n) for n in ("tool", "champion", "holster", "pouch", "ninja", "utility", "grass_skirt", "tutu", "kilt", "swim_ring")}, pivot="hips")
def belt(k):
    bd = lambda c, h=.05, y=.03: box(.325, h, .215, .012).at(0, y, 0).c(c)
    if k == "tool":
        return bd("leather") + box(.06, .05, .02).at(0, .03, .108).c("silver") + box(.05, .13, .1, .01).at(.175, -.08, .02).c("leather_dark") + cyl(.01, .12, 6).at(.18, .0, .04).c("wood") + box(.025, .03, .07, .005).at(.18, .11, .04).c("steel") + rod((.18, .02, .0), (.18, .12, .0), .01, 5).c("red") + box(.05, .1, .1, .01).at(-.175, -.05, .02).c("leather_dark") + torus(.03, .012, 10, 4).rz(90).at(-.2, -.0, .02).c("yellow")
    if k == "champion":
        return bd("black", .07) + cyl(.085, .02, 18).rx(90).at(0, .065, .105).c("gold") + extrude(star(5, .05, .022), .01).at(0, .065, .13).c("red") + (cyl(.04, .015, 12).rx(90).at(.12, .065, .105)).mx().c("gold")
    if k == "holster":
        return bd("leather") + box(.06, .05, .02).at(0, .03, .108).c("gold") + extrude([(-.03, 0), (.035, 0), (.045, .15), (-.045, .15)], .04, .008).ry(90).at(.185, -.15, .01).c("leather_dark") + box(.03, .09, .04, .008).rx(-15).at(.185, -.0, -.01).c("wood") + (cyl(.007, .04, 5).cen(6, .02)).at(-.1, .02, .112).c("brass")
    if k == "pouch":
        return bd("leather_dark") + box(.1, .1, .05, .015).at(.09, -.05, .12).c("leather") + box(.1, .04, .055, .01).at(.09, .02, .12).c("wood_dark") + ico(.01, 0).at(.09, .02, .15).c("gold") + ico(.045, 1).sc(1, 1.1, .8).at(-.1, -.03, .125).c("sand") + torus(.018, .006, 8, 4).at(-.1, .015, .125).c("red")
    if k == "ninja":
        return bd("black") + box(.05, .055, .03, .01).at(0, .03, .11).c("black") + (box(.035, .2, .012).rz(12).at(.03, -.16, .118)).mx().c("black")
    if k == "utility":
        return bd("yellow") + cyl(.035, .02, 14).rx(90).at(0, .055, .11).c("black") + sum(box(.045, .06, .04, .006).at(x, .015, z) for x, z in ((.085, .115), (.14, .11), (-.085, .115), (-.14, .11), (.17, 0), (-.17, 0))).c("yellow")
    if k in ("grass_skirt", "tutu", "kilt"):
        if k == "tutu":
            return sum(lathe([(.16, 0), (r, -.02 - i * .02), (r, -.03 - i * .02), (.16, -.02)], 20, loop=True).at(0, .04 - i * .03, 0).c(("pink", "rose", "white")[i]) for i, r in enumerate((.32, .35, .3))) + bd("hotpink", .04, .03)
        if k == "kilt":
            return lathe([(.23, -.34), (.17, .06)], 16).sc(1, 1, .8).c("red").cif("green", lambda x, y, z: int((math.atan2(z, x) + math.pi) / math.tau * 16) % 2 == 0) + bd("black", .05, .04) + ico(.045, 1).sc(1, 1.1, .5).at(0, -.06, .16).c("wood_dark")
        return bd("wood", .035, .04) + sum(box(.035, .4, .012).at(0, -.38, 0).rx(-7).at(0, .05, .13).ry(q).sc(1.25, 1, .95) for q in range(0, 360, 15)).c("straw") + sum(box(.03, .34, .012).at(0, -.32, 0).rx(-5).at(0, .05, .13).ry(q + 7).sc(1.28, 1, .98) for q in range(0, 360, 15)).c("leaf_light")
    return torus(.26, .09, 18, 8).at(0, .0, 0).c("yellow") + ico(.08, 2).at(0, .19, .3).c("yellow") + tube([(0, .02, .27), (0, .12, .3)], .055, 8).c("yellow") + box(.07, .025, .07, .01).at(0, .17, .39).c("orange") + (ico(.012, 0).at(.04, .22, .365)).mx().c("black")
