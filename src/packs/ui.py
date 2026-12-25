"""Interface: chunky 3D icons, letters, digits, words, controller and keyboard buttons, emoji faces, weather, currency and rank badges. All face +Z."""
from font import text
from kit import *


def flip(q):
    return q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm)


def poly(P, d=.16, b=.02):
    """Extrude an outline given in either winding order."""
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]))
    return extrude(P if a > 0 else P[::-1], d, b)


H = np.array(HEART, float)
H = (H - (0, (H[:, 1].max() + H[:, 1].min()) / 2)) / (H[:, 0].max() - H[:, 0].min())


def heart(s=.9, d=.24, b=.05):
    return extrude([(x * s, y * s) for x, y in H], d, b)


def disc(r, d=.12, n=24, b=.02):
    return cyl(r, d, n, b=b).at(0, -d / 2, 0).rx(90)


def ringz(R, r, n=24, arc=360):
    return torus(R, r, n, 6, arc=arc).rx(90)


COL = ("red", "orange", "yellow", "lime", "cyan", "blue", "violet", "hotpink")
SYM = {"!": "exclaim", "?": "question", "+": "plus", "-": "minus", "&": "and", "#": "hash", "$": "dollar", "%": "percent", "/": "slash", ":": "colon", ".": "dot", "*": "star"}


@model("letter alphabet text font 3d word", v={**{f"{c.lower()}": dict(c=c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}, **{f"num_{c}": dict(c=c) for c in "0123456789"}, **{f"sym_{n}": dict(c=c) for c, n in SYM.items()}})
def letter(c):
    """1 m tall, .72 m wide pixel letters, white so they can be tinted."""
    return text(c, 1, .22).c("white")


@model("word sign title text ui", v={w.lower().replace(" ", "_").strip("!"): dict(w=w, i=i) for i, w in enumerate(("PLAY", "START", "PAUSE", "GAME OVER", "YOU WIN!", "YOU LOSE", "LEVEL UP!", "READY", "GO!", "FINISH", "BONUS", "COMBO", "PERFECT!", "GREAT!", "GOOD", "MISS", "NEW", "SALE", "BOSS", "SHOP", "MENU", "EXIT", "SAVE", "LOAD", "WOW!", "BOOM!", "KO", "CRIT!", "MAX", "FREE"))}, limit=9000)
def word(w, i):
    c = COL[i % 8]
    d = {"red": "maroon", "orange": "red_dark", "yellow": "orange", "lime": "green", "cyan": "blue", "blue": "navy", "violet": "purple", "hotpink": "maroon"}[c]
    return text(w, 1, .2).at(0, 0, .06).c(c) + text(w, 1, .2).at(.06, -.06, -.06).c(d)


@model("ui icon hud menu", v={n: dict(k=n) for n in ("heart", "heart_half", "heart_empty", "heart_broken", "star", "star_empty", "star_half", "coin", "coin_silver", "coin_bronze", "coins_stack", "gem", "gem_red", "gem_green", "bag_money", "cash", "lock", "unlock", "key_ui", "gear", "wrench_ui", "home", "search", "bell", "envelope", "chat", "trash", "cart_shop", "bag_shop", "gift_ui", "trophy_ui", "medal_gold", "medal_silver", "medal_bronze", "crown_ui", "flag_ui", "pin", "map_ui", "compass_ui", "clock", "hourglass", "calendar", "camera_ui", "music", "music_off", "sound", "sound_mute", "mic", "wifi", "battery_full", "battery_low", "signal", "cloud_save", "download", "upload", "refresh", "share", "link", "user", "users", "eye", "eye_off", "pencil", "book_ui", "scroll_ui", "sword_ui", "swords", "shield_ui", "bow_ui", "skull_ui", "bomb_ui", "fire", "water_drop", "leaf", "snowflake_ui", "bolt", "sun", "moon", "cloud", "rain", "storm", "wind", "boot", "potion_ui", "food_ui", "backpack_ui", "fist", "target", "brain", "bulb", "magnet_ui", "puzzle", "dice_ui", "gamepad", "tv", "phone_ui", "chart", "infinity")}, limit=3500)
def icon(k):
    bar = lambda x, y, w, h, a=0, d=.16: box(w, h, d, .02).cen(1).at(0, -h / 2, 0).rz(a).at(x, y, 0)
    if k == "heart":
        return heart().c("red") + ico(.08, 1).sc(1.2, .8, .4).rz(35).at(-.22, .17, .12).c("white")
    if k == "heart_half":
        P = [(x * .9, y * .9) for x, y in H]
        return poly([p for p in P if p[0] <= 1e-6], .24, .02).c("red") + poly([p for p in P if p[0] >= -1e-6], .22, .02).c("charcoal")
    if k == "heart_empty":
        return heart(.9, .16, .02).c("gray") + heart(.68, .18, .01).c("charcoal")
    if k == "heart_broken":
        P = [(x * .9, y * .9) for x, y in H]
        zz = [(0, .27), (.09, .12), (-.07, 0), (.07, -.14), (0, -.42)]
        L = [p for p in P if p[0] < -.02]
        L.sort(key=lambda p: math.atan2(p[1] + .02, p[0]) % math.tau)
        R = [(-x, y) for x, y in L][::-1]
        return poly(L + zz[::-1], .22, .015).rz(9).at(-.06, 0, 0).c("red") + poly(R + zz, .22, .015).rz(-9).at(.06, 0, 0).c("red_dark")
    st = star(5, .5, .22)
    if k == "star":
        return extrude(st, .24, .05).c("yellow")
    if k == "star_empty":
        return extrude(st, .16, .02).c("gray") + extrude(star(5, .37, .163), .18, .01).c("charcoal")
    if k == "star_half":
        P = [(float(x), float(y)) for x, y in st]
        cut = lambda s: poly([p for p in P if p[0] * s > -1e-6], .22, .015)
        return cut(-1).c("yellow") + cut(1).c("charcoal")
    if k.startswith("coin") and k != "coins_stack":
        c, d = {"coin": ("gold", "yellow"), "coin_silver": ("steel", "silver"), "coin_bronze": ("bronze", "copper")}[k]
        return disc(.46, .14).c(c) + disc(.36, .16, 24, .01).c(d) + extrude(star(5, .22, .1), .2, .01).c(c)
    if k == "coins_stack":
        g = rng(2)
        return sum(cyl(.24, .08, 18, b=.012).at(float(g.uniform(-.02, .02)) + x, -.4 + i * .085, z).c("gold" if i % 2 else "yellow") for x, z, n in ((-.2, 0, 9), (.26, .05, 6), (.02, .32, 3)) for i in range(n))
    if k.startswith("gem"):
        c = {"gem": "cyan", "gem_red": "red", "gem_green": "green"}[k]
        return flip(loft([[(math.cos(a) * r, y, math.sin(a) * r * .6) for a in np.linspace(math.tau, 0, 9)[:-1]] for y, r in ((-.42, .01), (.12, .46), (.32, .3))])).c(c).ctop("white" if k == "gem" else c, .9)
    if k == "bag_money":
        return lathe([(.24, -.45), (.38, -.3), (.36, 0), (.17, .2), (.13, .26), (.22, .4), (.18, .41), (0, .3)], 14).c("wood_light") + torus(.14, .03, 14, 5).at(0, .25, 0).c("wood_dark") + text("$", .32, .05).at(0, -.28, .36).c("green")
    if k == "cash":
        return sum(box(.95, .07, .5, .01).ry(a).at(0, -.18 + i * .08, 0).c("green" if i % 2 else "mint") for i, a in enumerate((0, 3, -4, 2))) + box(.95, .07, .5, .01).at(0, .14, 0).c("green") + cyl(.15, .075, 16).at(0, .14, 0).c("mint") + text("$", .2, .01).rx(-90).at(0, .215, .1).c("green") + box(.16, .4, .52).at(0, -.185, 0).c("cream")
    if k in ("lock", "unlock"):
        s = tube([(-.2, 0, 0), (-.2, .2, 0)] + [(-math.cos(a) * .2, .2 + math.sin(a) * .22, 0) for a in np.linspace(.3, math.pi - .3, 7)] + [(.2, .2, 0), (.2, 0, 0)], .055, 7).c("silver")
        return (s if k == "lock" else s.ry(-35).at(0, .1, 0)) + box(.66, .52, .26, .05).at(0, -.45, 0).c("gold") + cyl(.07, .02, 12).rx(90).at(0, -.13, .125).c("charcoal") + box(.05, .18, .02).at(0, -.32, .13).c("charcoal")
    if k == "key_ui":
        return (ringz(.2, .06, 18).at(-.28, 0, 0) + bar(.17, 0, .56, .1) + bar(.4, -.11, .07, .16) + bar(.27, -.1, .07, .13)).c("gold")
    if k == "gear":
        return extrude(gear(9, .46, .35), .2, .02).c("gray") + ringz(.2, .05).at(0, 0, .09).c("steel") + disc(.16, .24, 16, 0).c("charcoal")
    if k == "wrench_ui":
        w = poly([(-.07, -.3), (.07, -.3), (.07, .18), (.2, .28), (.2, .46), (.08, .36), (-.08, .36), (-.2, .46), (-.2, .28), (-.07, .18)], .14, .02)
        return (w + disc(.13, .14).at(0, -.34, 0)).rz(-35).c("silver") + disc(.05, .16, 10, 0).at(0, -.34, 0).rz(-35).c("charcoal")
    if k == "home":
        return poly([(-.32, -.42), (.32, -.42), (.32, .06), (0, .34), (-.32, .06)], .2, .02).c("cream") + poly([(-.52, -.02), (0, .46), (.52, -.02), (.43, -.1), (0, .3), (-.43, -.1)], .26, .02).c("red") + box(.2, .32, .22).at(0, -.42, .01).c("wood")
    if k == "search":
        return ringz(.27, .055).at(-.08, .1, 0).c("steel") + disc(.25, .04, 20, 0).at(-.08, .1, 0).c("glass_blue") + rod((.12, -.1, 0), (.42, -.4, 0), .07, 8).c("wood")
    if k == "bell":
        return lathe([(0, .38), (.1, .36), (.2, .24), (.24, 0), (.36, -.2), (.36, -.26), (0, -.26)][::-1], 16).c("yellow") + ico(.09, 1).at(0, -.31, 0).c("orange") + ico(.06, 1).at(0, .42, 0).c("orange")
    if k == "envelope":
        return box(.95, .64, .12, .02).at(0, -.32, 0).c("cream") + poly([(-.45, .3), (0, -.08), (.45, .3)], .04, .005).at(0, 0, .06).c("wheat") + disc(.08, .04, 12, 0).at(0, -.03, .09).c("red")
    if k == "chat":
        return poly(rrect(.95, .62, .14), .18, .02).at(0, .08, 0).c("white") + poly([(-.26, -.2), (-.02, -.2), (-.3, -.45)], .18, .01).c("white") + (disc(.06, .05, 12, 0).cen(3, .24)).at(0, .08, .09).c("blue")
    if k == "trash":
        return cyl(.26, .6, 14, .32).at(0, -.45, 0).c("gray") + (box(.03, .5, .02).at(0, -.4, .29)).rx(-6).rad(8).c("darkgray") + cyl(.36, .07, 14, b=.01).at(0, .17, 0).c("steel") + tube([(-.1, .22, 0), (-.08, .32, 0), (.08, .32, 0), (.1, .22, 0)], .03, 5).c("steel")
    if k == "cart_shop":
        return poly([(-.3, .22), (.45, .22), (.34, -.12), (-.2, -.12)], .34, .02).c("orange") + tube([(-.5, .36, 0), (-.36, .36, 0), (-.18, -.24, 0), (.36, -.24, 0)], .035, 6).c("charcoal") + (disc(.075, .1, 12).at(-.12, -.36, 0) + disc(.075, .1, 12).at(.28, -.36, 0)).c("charcoal")
    if k == "bag_shop":
        return poly([(-.34, -.45), (.34, -.45), (.28, .2), (-.28, .2)], .3, .02).c("hotpink") + (tube([(-.14, .18, .1), (-.12, .4, .1), (.12, .4, .1), (.14, .18, .1)], .025, 5)).mz().c("white") + heart(.26, .04, .005).at(0, -.12, .155).c("white")
    if k == "gift_ui":
        return box(.7, .5, .5, .02).at(0, -.45, 0).c("red") + box(.8, .16, .58, .02).at(0, .03, 0).c("red_dark") + box(.14, .66, .6).at(0, -.46, 0).c("yellow") + (tube(curve([(0, .18, 0), (.14, .42, 0), (.32, .4, 0), (.28, .22, 0)], 1, True), .04, 5)).mx().c("yellow")
    if k == "trophy_ui":
        return lathe([(.2, -.45), (.2, -.36), (.06, -.3), (.06, -.12), (.22, 0), (.3, .22), (.32, .42), (.27, .42), (.24, .22), (0, .05)], 16).c("gold") + (tube(curve([(.28, .34, 0), (.46, .34, 0), (.44, .1, 0), (.22, .02, 0)]), .03, 5)).mx().c("gold") + box(.46, .12, .4, .02).at(0, -.55, 0).c("wood_dark") + extrude(star(5, .11, .05), .05).at(0, .2, .29).c("yellow")
    if k.startswith("medal_"):
        c = {"gold": "gold", "silver": "silver", "bronze": "bronze"}[k[6:]]
        return (poly([(.02, .02), (.2, .5), (.38, .5), (.18, -.02)], .06, .005)).mx().c("blue") + disc(.3, .12).at(0, -.2, 0).c(c) + ringz(.28, .03).at(0, -.2, .05).c("cream") + text({"gold": "1", "silver": "2", "bronze": "3"}[k[6:]], .28, .04).at(0, -.34, .07).c("white")
    if k == "crown_ui":
        return poly([(-.42, -.3), (.42, -.3), (.48, .26), (.22, 0), (0, .38), (-.22, 0), (-.48, .26)], .2, .02).c("gold") + sum(ico(.065, 1).at(x, y, 0) for x, y in ((-.48, .3), (0, .42), (.48, .3))).c("red") + (ico(.05, 0).cen(3, .24)).at(0, -.18, .1).c("cyan")
    if k == "flag_ui":
        return cyl(.035, .95, 7).at(-.35, -.48, 0).c("wood") + poly([(-.32, .44), (.4, .36), (.24, .16), (.4, -.04), (-.32, .02)], .06, .01).c("red")
    if k == "pin":
        return lathe([(0, -.5), (.12, -.2), (.28, .06), (.3, .24), (.22, .42), (0, .5)], 14).c("red").smooth(50) + disc(.12, .1, 14).at(0, .22, .27).c("white")
    if k == "map_ui":
        return sum(poly([(-.45 + i * .3, -.3 + .06 * (i % 2)), (-.15 + i * .3, -.24 - .06 * (i % 2)), (-.15 + i * .3, .36 - .06 * (i % 2)), (-.45 + i * .3, .3 + .06 * (i % 2))], .06, 0).c(c) for i, c in enumerate(("leaf_light", "sand", "sky"))) + sum(disc(.03, .08, 8, 0).at(x, y, 0) for x, y in ((-.32, -.15), (-.2, -.03), (-.05, 0), (.08, .08))).c("red") + (bar(.27, .12, .18, .045, 45, .09) + bar(.27, .12, .18, .045, -45, .09)).c("red")
    if k == "compass_ui":
        return disc(.46, .14).c("brass") + disc(.38, .16, 24, 0).c("cream") + poly([(0, .32), (.08, 0), (-.08, 0)], .03, 0).rz(-30).at(0, 0, .09).c("red") + poly([(0, -.32), (.08, 0), (-.08, 0)], .03, 0).rz(-30).at(0, 0, .09).c("blue") + disc(.04, .06, 10, 0).at(0, 0, .09).c("brass")
    if k == "clock":
        return disc(.46, .14).c("blue") + disc(.39, .16, 24, 0).c("white") + sum(bar(math.sin(a) * .32, math.cos(a) * .32, .035, .08, -math.degrees(a), .02).at(0, 0, .08) for a in np.linspace(0, math.tau, 13)[:-1]).c("charcoal") + (bar(0, .11, .045, .24, 0, .03) + bar(.08, -.03, .045, .18, 70, .03)).at(0, 0, .09).c("red")
    if k == "hourglass":
        return (cyl(.3, .08, 14, b=.01).at(0, .38, 0)).c("wood") + cyl(.3, .08, 14, b=.01).at(0, -.46, 0).c("wood") + lathe([(0, -.38), (.24, -.38), (.22, -.2), (.04, 0), (.22, .2), (.24, .38), (0, .38)], 14).c("glass") + cone(.2, .22, 12).at(0, -.37, 0).c("yellow") + cone(.14, .14, 12).rx(180).at(0, .17, 0).c("yellow") + (rod((.27, -.4, 0), (.27, .4, 0), .025, 5)).rad(3).c("wood")
    if k == "calendar":
        return box(.8, .74, .12, .02).at(0, -.42, 0).c("white") + box(.82, .2, .14, .02).at(0, .16, 0).c("red") + (cyl(.035, .16, 7).at(.22, .28, 0)).mx().c("steel") + sum(box(.1, .09, .02).at(-.27 + i * .18, -.32 + j * .15, .06).c("red" if (i, j) == (2, 1) else "lightgray") for i in range(4) for j in range(3))
    if k == "camera_ui":
        return box(.9, .56, .24, .04).at(0, -.32, 0).c("charcoal") + box(.34, .12, .2, .02).at(0, .22, 0).c("charcoal") + pipe(.22, .17, .16, 18).rx(90).at(0, -.04, .1).c("silver") + cyl(.17, .1, 18).rx(90).at(0, -.04, .1).c("glass_dark") + box(.12, .08, .02).at(-.32, .1, .12).c("yellow") + cyl(.05, .05, 10).at(.32, .23, 0).c("red")
    if k in ("music", "music_off"):
        m = (ico(.14, 1).sc(1.2, .85, .7).rz(20).at(-.24, -.32, 0) + ico(.14, 1).sc(1.2, .85, .7).rz(20).at(.26, -.22, 0) + bar(-.12, .05, .06, .7, 0, .1) + bar(.38, .15, .06, .7, 0, .1) + poly([(-.15, .4), (.41, .5), (.41, .34), (-.15, .24)], .1, .01)).c("violet" if k == "music" else "gray")
        return m + (Mesh() if k == "music" else bar(0, 0, .1, 1.1, 45, .24).c("red"))
    if k in ("sound", "sound_mute", "mic"):
        if k == "mic":
            return ico(.2, 2).sc(1, 1.4, 1).at(0, .22, 0).c("steel") + torus(.2, .03, 14, 5).at(0, .12, 0).c("red") + tube([(-.28, .15, 0), (-.27, 0, 0), (-.15, -.16, 0), (0, -.2, 0), (.15, -.16, 0), (.27, 0, 0), (.28, .15, 0)], .03, 5).c("charcoal") + cyl(.03, .24, 6).at(0, -.44, 0).c("charcoal") + cyl(.2, .05, 14).at(0, -.48, 0).c("charcoal")
        m = box(.2, .3, .24, .02).at(-.36, -.15, 0).c("charcoal") + poly([(-.26, -.15), (0, -.4), (0, .4), (-.26, .15)], .24, .02).c("gray")
        return m + (sum(tube([(math.cos(a) * r + .0, math.sin(a) * r, 0) for a in np.linspace(-.7, .7, 7)], .04, 5) for r in (.2, .36, .52)).c("cyan") if k == "sound" else (bar(.3, 0, .09, .42, 45) + bar(.3, 0, .09, .42, -45)).c("red"))
    if k == "wifi":
        return ico(.09, 1).at(0, -.35, 0).c("blue") + sum(tube([(math.sin(a) * r, -.35 + math.cos(a) * r, 0) for a in np.linspace(-.78, .78, 9)], .05, 6) for r in (.28, .5, .72)).c("blue")
    if k.startswith("battery"):
        f = k.endswith("full")
        return box(.86, .46, .24, .04).at(-.05, -.23, 0).c("charcoal") + box(.1, .2, .16, .02).at(.43, -.1, 0).c("charcoal") + sum(box(.17, .34, .26).at(-.36 + i * .205, -.17, 0) for i in range(4 if f else 1)).c("lime" if f else "red")
    if k == "signal":
        return sum(box(.16, .2 + i * .22, .16, .02).at(-.36 + i * .24, -.44, 0) for i in range(4)).c("lime")
    cl = lambda c="white": (ico(.22, 2).at(-.24, -.02, 0) + ico(.3, 2).at(.04, .1, 0) + ico(.2, 2).at(.32, -.04, 0) + box(.6, .24, .3, .08).at(.02, -.24, 0)).sc(1, 1, .6).c(c)
    ar = lambda c: (bar(0, .06, .12, .34) + poly([(-.2, -.08), (.2, -.08), (0, -.34)], .16, .015)).c(c)
    if k == "cloud_save":
        return cl("sky") + ar("white").rz(180).sc(.7).at(0, -.02, .16)
    if k in ("download", "upload"):
        return (ar("green").at(0, .16, 0) if k == "download" else ar("orange").rz(180).at(0, .1, 0)) + (box(.9, .1, .2, .02).at(0, -.46, 0) + (box(.1, .24, .2, .02).at(.4, -.46, 0)).mx()).c("gray")
    if k == "refresh":
        q = tube([(math.sin(a) * .34, math.cos(a) * .34, 0) for a in np.linspace(.3, 2.6, 9)], .055, 6) + poly([(-.15, 0), (.15, 0), (0, .24)], .16, .01).rz(75).at(math.sin(.1) * .34, .34, 0)
        return (q + q.rz(180)).c("green")
    if k == "share":
        return (rod((-.28, 0, 0), (.28, .3, 0), .045, 6) + rod((-.28, 0, 0), (.28, -.3, 0), .045, 6)).c("gray") + (ico(.15, 1).at(-.3, 0, 0) + ico(.15, 1).at(.3, .32, 0) + ico(.15, 1).at(.3, -.32, 0)).c("blue")
    if k == "link":
        L = torus(.17, .055, 16, 6).rx(90).sc(1.5, 1, 1)
        return (L.at(-.2, 0, 0) + L.at(.2, 0, .03)).rz(35).c("steel")
    if k in ("user", "users"):
        u = lambda c: ico(.2, 2).at(0, .22, 0).c("skin2") + lathe([(.34, -.45), (.34, -.3), (.24, -.08), (0, -.02)], 16).sc(1, 1, .6).c(c)
        return u("blue") if k == "user" else u("green").sc(.8).at(-.3, .02, -.18) + u("red").sc(.8).at(.3, .02, -.18) + u("blue")
    if k in ("eye", "eye_off"):
        E = [(math.cos(a) * .5, math.sin(a) * .3 * abs(math.sin(a)) ** .3) for a in np.linspace(0, math.tau, 25)[:-1]]
        return poly(E, .12, .015).c("white") + disc(.2, .16, 18).c("blue" if k == "eye" else "gray") + disc(.1, .18, 14, 0).c("black") + ico(.035, 1).at(-.07, .08, .09).c("white") + (Mesh() if k == "eye" else bar(0, 0, .09, 1.0, 45, .26).c("red"))
    if k == "pencil":
        return (box(.18, .6, .18, .01).at(0, -.2, 0).c("yellow") + box(.19, .06, .19).at(0, .38, 0).c("silver") + box(.18, .1, .18, .02).at(0, .43, 0).c("pink") + cone(.12, .24, 4).ry(45).rx(180).at(0, -.2, 0).c("wood_light") + cone(.045, .09, 4).ry(45).rx(180).at(0, -.36, 0).c("black")).rz(-40)
    if k == "book_ui":
        return box(.66, .86, .06, .01).at(0, -.43, .1).c("blue") + box(.66, .86, .06, .01).at(0, -.43, -.1).c("blue") + box(.62, .8, .15).at(.02, -.4, 0).c("cream") + box(.08, .86, .24, .02).at(-.32, -.43, 0).c("blue_dark") + extrude(star(5, .16, .07), .03).at(.02, .02, .135).c("gold")
    if k == "scroll_ui":
        return box(.6, .72, .05).at(0, -.36, 0).c("cream") + (cyl(.08, .78, 10).at(0, -.39, 0).rz(90).at(0, .38, .03) + cyl(.08, .78, 10).at(0, -.39, 0).rz(90).at(0, -.38, .03)).c("wheat") + (box(.42, .035, .02).rep(4, 0, .13, 0)).at(0, -.2, .03).c("wood")
    sw = lambda: poly([(-.06, -.12), (.06, -.12), (.06, .4), (0, .52), (-.06, .4)], .06, .015).c("silver") + box(.32, .07, .1, .02).at(0, -.18, 0).c("gold") + cyl(.035, .2, 7).at(0, -.38, 0).c("leather") + ico(.055, 1).at(0, -.41, 0).c("gold")
    if k == "sword_ui":
        return sw().rz(-40)
    if k == "swords":
        return sw().rz(-40).at(0, 0, .05) + sw().rz(40).at(0, 0, -.05)
    if k == "shield_ui":
        S = [(0, -.5), (.36, -.2), (.4, .32), (0, .46), (-.4, .32), (-.36, -.2)]
        return poly(S, .14, .03).c("silver") + poly([(x * .82, y * .82) for x, y in S], .17, .01).c("blue") + extrude(star(5, .18, .08), .2, .01).c("gold")
    if k == "bow_ui":
        return tube(curve([(.1, -.48, 0), (-.16, -.24, 0), (-.24, 0, 0), (-.16, .24, 0), (.1, .48, 0)]), .035, 6).c("wood") + rod((.1, -.48, 0), (.1, .48, 0), .01, 4).c("white") + cyl(.018, .7, 6).rz(90).at(.35, 0, 0).c("wood_light") + cone(.06, .14, 5).rz(90).at(-.33, 0, 0).c("steel") + (poly([(.28, 0), (.4, .08), (.46, .08), (.38, 0)], .02, 0)).c("red") + poly([(.28, 0), (.4, -.08), (.46, -.08), (.38, 0)], .02, 0).c("red")
    if k == "skull_ui":
        return ico(.36, 2).sc(1, .92, .75).at(0, .1, 0).c("bone") + box(.36, .24, .34, .04).at(0, -.4, .02).c("bone") + (ico(.11, 1).sc(1, 1.1, .5).at(.15, .06, .23)).mx().c("black") + poly([(-.05, -.14), (.05, -.14), (0, -.03)], .06, 0).at(0, 0, .26).c("black") + (box(.025, .13, .02).cen(4, .085)).at(0, -.4, .19).c("black")
    if k == "bomb_ui":
        return ico(.34, 2).at(-.05, -.12, 0).c("black").smooth(60) + cyl(.12, .12, 12).rz(-35).at(.13, .15, 0).c("gray") + tube([(.17, .24, 0), (.24, .36, 0), (.36, .38, 0)], .025, 5).c("wheat") + sum(cone(.04, .12, 4).rz(a).at(.4, .38, 0) for a in range(0, 360, 60)).c("glow_orange") + ico(.06, 1).at(-.17, .03, .26).c("white")
    if k == "fire":
        F = curve([(0, -.45), (.28, -.35), (.34, -.05), (.2, .15), (.16, .02), (.04, .5), (-.16, .2), (-.32, -.05), (-.28, -.35)], 1, True)
        P = [(p[0], p[1]) for p in F]
        return poly(P, .16, .02).c("red") + poly([(x * .72, -.12 + y * .68) for x, y in P], .2, .01).c("orange") + poly([(x * .42, -.24 + y * .4) for x, y in P], .24, .01).c("yellow")
    if k == "water_drop":
        return lathe([(0, .5), (.08, .3), (.24, 0), (.3, -.18), (.24, -.36), (.12, -.46), (0, -.48)][::-1], 18).c("blue").smooth(60) + ico(.06, 1).sc(1, 1.6, .6).rz(-15).at(-.12, -.12, .23).c("white")
    if k == "leaf":
        return poly([(-.36, -.38), (-.38, .0), (-.18, .32), (.2, .46), (.42, .42), (.44, .14), (.3, -.2), (0, -.4)], .1, .02).c("leaf") + rod((-.46, -.48, .03), (.3, .3, .04), .03, 5).c("leaf_light") + rod((-.12, -.13, .04), (-.14, .14, .05), .018, 4).c("leaf_light") + rod((.05, .04, .04), (.26, 0, .05), .018, 4).c("leaf_light")
    if k == "snowflake_ui":
        return (box(.07, .48, .1, .01) + (box(.06, .18, .1, .01).rz(-50).at(0, .26, 0)).mx()).rz(0).c("cyan") + sum((box(.07, .48, .1, .01) + (box(.06, .18, .1, .01).rz(-50).at(0, .26, 0)).mx()).rz(a) for a in range(60, 360, 60)).c("cyan")
    if k == "bolt":
        return poly([(.06, .5), (.28, .5), (.12, .12), (.3, .12), (-.14, -.5), (-.02, -.04), (-.22, -.04)], .16, .025).c("yellow")
    if k == "sun":
        return ico(.27, 2).c("yellow").smooth(60) + sum(poly([(-.07, .34), (.07, .34), (0, .52)], .12, .01).rz(a) for a in range(0, 360, 45)).c("orange")
    if k == "moon":
        A = np.linspace(-1.9, 1.9, 17)
        return poly([(-math.cos(a) * .46, math.sin(a) * .46) for a in A] + [(-math.cos(a) * .34 + .16, math.sin(a) * .345) for a in np.linspace(1.72, -1.72, 15)], .18, .02).c("cream") + extrude(star(5, .1, .045), .08).at(.24, .16, 0).c("yellow")
    if k == "cloud":
        return cl()
    if k == "rain":
        return cl("lightgray").at(0, .16, 0) + sum(lathe([(0, .12), (.045, 0), (.03, -.05), (0, -.06)][::-1], 8).at(x, y, 0) for x, y in ((-.26, -.28), (0, -.36), (.26, -.28))).c("blue")
    if k == "storm":
        return cl("gray").at(0, .18, 0) + poly([(.04, -.06), (.18, -.06), (.08, -.22), (.18, -.22), (-.08, -.52), (0, -.3), (-.1, -.3)], .14, .01).at(0, 0, .04).c("yellow")
    if k == "wind":
        return sum(tube(curve([(-.48, y, 0), (x - .1, y, 0), (x + .1, y + .07 * s, 0), (x + .05, y + .19 * s, 0), (x - .07, y + .15 * s, 0)]), .04, 5) for x, y, s in ((.3, .1, 1), (.12, -.08, -1))).c("sky") + rod((-.3, .01, 0), (.44, .01, 0), .035, 5).c("sky")
    if k == "boot":
        return poly([(-.24, -.4), (-.24, .42), (.08, .42), (.08, -.06), (.36, -.14), (.42, -.4)], .3, .05).c("leather") + box(.72, .08, .34, .02).at(.09, -.48, 0).c("leather_dark") + box(.38, .1, .34, .02).at(-.08, .34, 0).c("wheat") + poly([(-.26, .02), (-.5, .2), (-.52, .06), (-.46, -.04), (-.4, -.12), (-.26, -.12)], .06, .01).c("white")
    if k == "potion_ui":
        return ico(.32, 2).at(0, -.14, 0).c("glass").smooth(60) + ico(.29, 2).at(0, -.16, 0).map(lambda x, y, z: (x, min(y, -.04), z)).c("red") + cyl(.1, .24, 12).at(0, .14, 0).c("glass") + torus(.1, .03, 12, 5).at(0, .37, 0).c("glass") + cyl(.08, .14, 10).at(0, .33, 0).c("wood")
    if k == "food_ui":
        return tube([(-.05, -.1, 0), (.02, .02, 0), (.12, .14, 0), (.2, .24, 0)], [.17, .25, .24, .12], 10).c("meat_cooked") + rod((-.05, -.1, 0), (-.28, -.36, 0), .05, 7).c("bone") + (ico(.075, 1).at(-.34, -.36, 0) + ico(.075, 1).at(-.27, -.43, 0)).c("bone")
    if k == "backpack_ui":
        return box(.64, .74, .36, .1).at(0, -.46, 0).c("leather") + box(.5, .3, .14, .05).at(0, -.4, .2).c("leather_dark") + box(.66, .24, .4, .08).at(0, .12, .01).c("wood") + tube([(-.12, .34, 0), (-.1, .46, 0), (.1, .46, 0), (.12, .34, 0)], .03, 5).c("leather_dark") + box(.08, .08, .04, .01).at(0, .12, .21).c("gold")
    if k == "fist":
        return box(.46, .44, .36, .08).at(0, -.2, 0).c("skin2") + sum(box(.13, .24, .16, .04).at(-.19 + i * .127, 0, .16) for i in range(4)).c("skin1") + box(.16, .14, .34, .04).rz(8).at(.12, -.18, .13).c("skin1") + box(.36, .24, .3, .04).at(0, -.44, -.02).c("red")
    if k == "target":
        return sum(disc(r, .1 + i * .03, 24, .005).c(c) for i, (r, c) in enumerate(((.46, "red"), (.35, "white"), (.24, "red"), (.12, "white")))) + rod((.02, .02, .1), (.32, .3, .5), .02, 5).c("wood_light") + (poly([(0, 0), (.09, .03), (.09, .13), (0, .1)], .015, 0)).at(.26, .24, .43).c("blue")
    if k == "brain":
        g = rng(3)
        return (ico(.24, 1).sc(.8, 1, 1.1).at(.13, 0, 0) + sum(ico(float(r), 1).at(.12 + float(math.cos(a)) * .16, math.sin(a) * .25, float(z)) for a, r, z in zip(np.linspace(-1.5, 2.2, 9), g.uniform(.1, .14, 9), g.uniform(-.05, .15, 9))) + sum(ico(.1, 1).at(.12, y, z) for y, z in ((-.12, .2), (.06, .22), (.2, .1)))).mx().c("pink") + cyl(.07, .2, 8).at(0, -.45, -.1).c("rose")
    if k == "bulb":
        return lathe([(0, .48), (.16, .44), (.28, .28), (.29, .12), (.2, -.08), (.13, -.2), (0, -.2)][::-1], 16).c("glow_yellow").smooth(60) + cyl(.13, .2, 12).at(0, -.4, 0).c("silver") + sum(torus(.13, .02, 12, 4).at(0, y, 0) for y in (-.36, -.29, -.22)).c("gray") + cyl(.06, .05, 8).at(0, -.45, 0).c("charcoal")
    if k == "magnet_ui":
        A = np.linspace(math.pi, math.tau, 13)
        return poly([(math.cos(a) * .4, -.05 + math.sin(a) * .4) for a in A] + [(.4, .2), (.18, .2)] + [(math.cos(a) * .18, -.05 + math.sin(a) * .18) for a in A[::-1]] + [(-.18, .2), (-.4, .2)], .2, .02).c("red") + (box(.23, .2, .21, .01).at(.29, .2, 0)).mx().c("silver")
    if k == "puzzle":
        A = lambda x, y, s, e: [(x + math.cos(a) * .11, y + math.sin(a) * .11) for a in np.linspace(s, e, 9)]
        q = 2.6
        return poly([(-.36, -.36), (.28, -.36), (.28, -.1)] + A(.36, .0, -q, q) + [(.28, .1), (.28, .28), (.02, .28)] + A(-.04, .37, -math.pi / 2 + .55, math.pi * 1.5 - .55) + [(-.1, .28), (-.36, .28)], .18, .015).c("green")
    if k == "dice_ui":
        dt = lambda P: sum(cyl(.06, .01, 10).at(x, .3, z) for x, z in P)
        return (box(.6, .6, .6, .06).at(0, -.3, 0).c("white") + (dt(((0, 0),)) + dt(((-.15, -.15), (.15, .15), (0, 0))).rx(90) + dt(((-.15, -.15), (.15, .15), (-.15, .15), (.15, -.15), (0, 0))).rz(-90)).c("red")).rx(12).rz(-10)
    if k == "gamepad":
        return poly(curve([(-.3, .22), (.3, .22), (.46, .1), (.52, -.24), (.4, -.32), (.2, -.12), (-.2, -.12), (-.4, -.32), (-.52, -.24), (-.46, .1)], 1, True), .2, .03).c("charcoal") + (box(.2, .065, .04).at(-.26, .03, .1) + box(.065, .2, .04).at(-.26, -.035, .1)).c("lightgray") + sum(disc(.04, .05, 10, 0).at(.26 + x, .065 + y, .11).c(c) for x, y, c in ((0, .08, "yellow"), (.08, 0, "red"), (0, -.08, "green"), (-.08, 0, "blue"))) + (disc(.065, .1, 12).at(.12, -.05, .11)).mx().c("gray")
    if k == "tv":
        return box(.96, .62, .14, .03).at(0, -.24, 0).c("charcoal") + box(.86, .5, .02).at(0, -.18, .065).c("screen") + poly([(-.1, -.02), (.12, .1), (-.1, .22)], .03, 0).at(0, -.03, .085).c("white") + box(.08, .14, .08).at(0, -.36, 0).c("charcoal") + box(.4, .04, .24, .01).at(0, -.4, 0).c("charcoal")
    if k == "phone_ui":
        return poly(rrect(.5, .96, .08), .1, .01).c("charcoal") + poly(rrect(.43, .82, .04), .11, 0).at(0, .02, 0).c("screen") + sum(box(.09, .09, .02, .01).at(-.13 + i * .13, .2 - j * .14, .055).c(COL[(i + j * 3) % 8]) for i in range(3) for j in range(3)) + disc(.03, .115, 10, 0).at(0, -.43, 0).c("gray")
    if k == "chart":
        return sum(box(.16, h, .16, .015).at(-.3 + i * .2, -.42, 0).c(c) for i, (h, c) in enumerate(((.25, "red"), (.42, "orange"), (.36, "yellow"), (.68, "green")))) + (rod((-.36, .0, .12), (-.1, .16, .12), .03, 5) + rod((-.1, .16, .12), (.1, .08, .12), .03, 5) + rod((.1, .08, .12), (.34, .42, .12), .03, 5)).c("blue") + poly([(.2, .4), (.42, .5), (.42, .28)], .06, 0).at(0, 0, .12).c("blue") + box(.95, .06, .2, .01).at(0, -.48, 0).c("charcoal")
    return tube([(math.sin(t) * .44, math.sin(2 * t) * .22, math.cos(t) * .03) for t in np.linspace(0, math.tau, 41)[:-1]], .06, 7, loop=True).c("violet")


BTN = {"play": "green", "pause_btn": "orange", "stop": "red", "next": "blue", "prev": "blue", "fast_forward": "violet", "check": "green", "cross": "red", "plus": "green", "minus": "red", "arrow_up": "yellow", "arrow_down": "yellow", "arrow_left": "yellow", "arrow_right": "yellow", "menu": "gray", "grid": "gray", "question": "blue", "exclaim": "orange", "info": "cyan", "back": "gray"}


@model("ui button menu press", v={f"{n}{s}": dict(n=n, r=s == "_round") for n in BTN for s in ("", "_round")}, limit=2500)
def button(n, r):
    c = BTN[n]
    d = {"green": "leaf_dark", "orange": "red_dark", "red": "maroon", "blue": "navy", "violet": "purple", "yellow": "orange", "gray": "charcoal", "cyan": "blue"}[c]
    bk = disc(.5, .14, 28).c(d) if r else poly(rrect(1, 1, .18), .14, .02).c(d)
    fr = disc(.44, .12, 28).c(c) if r else poly(rrect(.9, .9, .15), .12, .02).c(c)
    f = .06
    A = lambda a: (box(.13, .3, f, .01).at(0, -.27, 0) + poly([(-.24, 0), (.24, 0), (0, .28)], f, .01)).rz(a)
    tri = poly([(-.14, -.22), (.24, 0), (-.14, .22)], f, .01)
    q = {"play": lambda: tri, "pause_btn": lambda: (box(.13, .42, f, .01).at(.13, -.21, 0)).mx(), "stop": lambda: box(.36, .36, f, .02).at(0, -.18, 0), "next": lambda: tri.sc(.9, 1, 1).at(-.08, 0, 0) + box(.08, .42, f, .01).at(.2, -.21, 0), "prev": lambda: (tri.sc(.9, 1, 1).at(-.08, 0, 0) + box(.08, .42, f, .01).at(.2, -.21, 0)).rz(180), "fast_forward": lambda: tri.sc(.8, .9, 1).at(-.13, 0, 0) + tri.sc(.8, .9, 1).at(.12, 0, 0), "check": lambda: poly([(-.26, 0), (-.16, .1), (-.06, 0), (.18, .24), (.28, .14), (-.06, -.2)], f, .01), "cross": lambda: box(.13, .54, f, .01).at(0, -.27, 0).rz(45) + box(.13, .54, f, .01).at(0, -.27, 0).rz(-45), "plus": lambda: box(.14, .5, f, .01).at(0, -.25, 0) + box(.5, .14, f, .01).at(0, -.07, 0), "minus": lambda: box(.5, .14, f, .01).at(0, -.07, 0), "arrow_up": lambda: A(0), "arrow_left": lambda: A(90), "arrow_down": lambda: A(180), "arrow_right": lambda: A(-90), "menu": lambda: (box(.5, .09, f, .01).rep(3, 0, .165, 0)).at(0, -.21, 0), "grid": lambda: sum(box(.13, .13, f, .01).at(-.18 + i * .18, -.245 + j * .18, 0) for i in range(3) for j in range(3)), "question": lambda: text("?", .5, f).at(0, -.25, -.03), "exclaim": lambda: text("!", .5, f).at(0, -.25, -.03), "info": lambda: box(.12, .28, f, .01).at(0, -.24, 0) + disc(.075, f, 12, 0).at(0, .17, 0), "back": lambda: tube([(.2, -.18, 0), (.24, 0, 0), (.14, .1, 0), (-.08, .1, 0)], .05, 5) + poly([(-.06, -.08), (-.06, .28), (-.28, .1)], f, .01)}[n]()
    return Obj(bk.at(0, 0, -.06)).node("cap", fr.at(0, 0, .06) + q.at(0, 0, .14).c("white"), (0, 0, 0)).anim("press", {"cap": [(0, (0, 0, 0), (0, 0, 0)), (.08, (0, 0, 0), (0, 0, -.07)), (.22, (0, 0, 0), (0, 0, 0))]})


KEYS = [("w", "W", 1), ("a", "A", 1), ("s", "S", 1), ("d", "D", 1), ("e", "E", 1), ("q", "Q", 1), ("r", "R", 1), ("f", "F", 1), ("x", "X", 1), ("1", "1", 1), ("2", "2", 1), ("3", "3", 1), ("4", "4", 1), ("esc", "ESC", 1.4), ("tab", "TAB", 1.6), ("shift", "SHIFT", 2.4), ("ctrl", "CTRL", 1.7), ("alt", "ALT", 1.5), ("enter", "ENTER", 2.4), ("space", "SPACE", 4), ("blank", "", 1)]


@model("input prompt keyboard controller button key", v={**{f"key_{n}": dict(t=t, w=w) for n, t, w in KEYS}, **{f"key_{n}": dict(t=n, w=0) for n in ("up", "down", "left", "right")}, **{f"pad_{n}": dict(t=n, w=-1) for n in ("a", "b", "x", "y", "l1", "r1", "l2", "r2", "start", "dpad", "stick", "circle", "cross", "square", "triangle")}, **{f"mouse_{n}": dict(t=n, w=-2) for n in ("left", "right", "middle", "move")}, **{f"touch_{n}": dict(t=n, w=-3) for n in ("tap", "swipe", "pinch", "joystick")}}, limit=3000)
def prompt(t, w):
    if w >= 0:
        W = max(w, 1)
        m = poly(rrect(W, 1, .14), .2, .02).at(0, 0, -.1).c("gray") + poly(rrect(W - .14, .86, .12), .16, .03).at(0, .03, .04).c("white")
        if w == 0:
            return m + (box(.1, .26, .04).at(0, -.24, 0) + poly([(-.18, 0), (.18, 0), (0, .22)], .04, 0)).rz({"up": 0, "left": 90, "down": 180, "right": -90}[t]).at(0, .03, .14).c("charcoal")
        return m + (text(t, .5 if len(t) == 1 else .3, .04).at(0, -.22 if len(t) == 1 else -.12, .12).c("charcoal") if t else Mesh())
    if w == -1:
        if t in "abxy":
            c = {"a": "green", "b": "red", "x": "blue", "y": "yellow"}[t]
            return disc(.5, .16, 28).at(0, 0, -.05).c("charcoal") + disc(.42, .2, 28, .04).at(0, 0, .04).c(c) + text(t, .46, .04).at(0, -.23, .13).c("white")
        if t in ("circle", "cross", "square", "triangle"):
            s = {"circle": ringz(.2, .035, 20).c("red"), "cross": (box(.07, .5, .06, .01).at(0, -.25, 0).rz(45) + box(.07, .5, .06, .01).at(0, -.25, 0).rz(-45)).c("sky"), "square": (torus(.25, .035, 4, 6).ry(45).rx(90)).c("pink"), "triangle": (torus(.23, .035, 3, 6).ry(180).rx(90)).at(0, -.04, 0).c("green")}[t]
            return disc(.5, .16, 28).at(0, 0, -.05).c("black") + disc(.42, .2, 28, .04).at(0, 0, .04).c("charcoal") + s.at(0, 0, .15)
        if t in ("l1", "r1", "l2", "r2"):
            P = [(-.6, -.25), (.6, -.25), (.6, .1), (.3, .28), (-.6, .28)] if t[1] == "1" else [(-.4, -.4), (.4, -.4), (.42, .2), (.2, .42), (-.4, .42)]
            P = P if t[0] == "r" else [(-x, y) for x, y in P]
            return poly(P, .2, .04).c("charcoal") + text(t, .3, .04).at(0, -.15, .1).c("white")
        if t == "start":
            return poly(rrect(1.1, .5, .24), .2, .03).c("charcoal") + (box(.44, .055, .04).rep(3, 0, .1, 0)).at(0, -.13, .1).c("white")
        if t == "dpad":
            return (box(1, .34, .2, .04).at(0, -.17, 0) + box(.34, 1, .2, .04).at(0, -.5, 0)).c("charcoal") + sum(poly([(-.08, .3), (.08, .3), (0, .42)], .04, 0).rz(a) for a in range(0, 360, 90)).at(0, 0, .1).c("lightgray") + disc(.1, .22, 16, .02).c("gray")
        return Obj(disc(.5, .16, 28).at(0, 0, -.1).c("charcoal")).node("stick", cyl(.12, .25, 12).rx(90).c("gray") + disc(.32, .14, 24, .04).at(0, 0, .28).c("black") + ringz(.22, .025, 20).at(0, 0, .35).c("gray"), (0, 0, 0)).anim("roll", {"stick": [(i * .25, (18 * math.sin(i * math.pi / 2), 18 * math.cos(i * math.pi / 2), 0)) for i in range(5)]})
    if w == -2:
        L = [(-.3, .06), (-.3, .28), (-.16, .46), (-.02, .5), (-.02, .06)]
        b = poly([(-.32, .02), (-.3, -.3), (-.16, -.5), (.16, -.5), (.3, -.3), (.32, .02)], .3, .06).c("white") + poly(L, .3, .04).c("red" if t == "left" else "lightgray") + poly([(-x, y) for x, y in L], .3, .04).c("red" if t == "right" else "lightgray") + box(.08, .2, .1, .02).at(0, .14, .13).c("red" if t == "middle" else "charcoal")
        return b + (sum(poly([(-.1, .6), (.1, .6), (0, .74)], .1, 0).rz(a) for a in range(0, 360, 90)).c("cyan") if t == "move" else Mesh())
    hand = lambda: box(.13, .5, .13, .05).at(0, -.1, 0).c("skin2") + box(.42, .36, .16, .06).at(.12, -.42, -.03).c("skin2") + sum(box(.11, .16, .14, .04).at(.12 + i * .11, -.14, 0) for i in range(3)).c("skin1") + box(.12, .3, .13, .04).rz(40).at(-.05, -.38, .02).c("skin2") + box(.38, .16, .2, .03).at(.12, -.56, -.03).c("blue")
    if t == "tap":
        return hand().at(0, -.05, 0) + (ringz(.16, .02) + ringz(.27, .018)).at(0, .36, 0).c("cyan")
    if t == "swipe":
        return hand().at(0, -.05, 0) + (box(.5, .07, .06).at(-.3, .46, 0) + poly([(-.55, .34), (-.55, .66), (-.78, .5)], .06, 0)).c("cyan")
    if t == "pinch":
        return hand().rz(-25) + box(.12, .4, .13, .05).rz(35).at(-.02, -.22, .05).c("skin2") + (box(.06, .22, .05).at(0, .1, 0) + poly([(-.11, .3), (.11, .3), (0, .46)], .05, 0)).rz(35).at(-.15, .2, 0).c("cyan") + (box(.06, .22, .05).at(0, .1, 0) + poly([(-.11, .3), (.11, .3), (0, .46)], .05, 0)).rz(-65).at(.2, .3, 0).c("cyan")
    return disc(.5, .06, 32).at(0, 0, -.05).c("glass_dark") + ringz(.5, .03, 32).at(0, 0, -.04).c("white") + disc(.22, .16, 24, .04).at(.1, .12, .06).c("white") + sum(poly([(-.06, .34), (.06, .34), (0, .43)], .05, 0).rz(a) for a in range(0, 360, 90)).c("white")


@model("emoji face emote reaction", v={n: dict(k=n) for n in ("smile", "grin", "laugh", "wink", "love", "cool", "sad", "cry", "angry", "surprised", "sleepy", "sick", "scared", "silly", "neutral", "dizzy", "star_eyes", "rich", "robot_face", "cat_face", "poop", "thumbs_up", "thumbs_down", "clap", "zzz", "sweat", "anger", "speech_dots", "speech_exclaim", "speech_heart")}, limit=3500)
def emoji(k):
    c = {"angry": "red", "sick": "lime", "scared": "sky"}.get(k, "yellow")
    z = lambda x, y: math.sqrt(max(0, .25 - x * x - y * y))
    on = lambda m, x, y, d=0: m.at(x, y, z(x, y) + d)
    ball_ = ico(.5, 3).c(c).smooth(60)
    ey = lambda s=1: (on(ico(.06, 1).sc(.9, 1.5 * s, .5), .16, .12)).mx().c("black")
    arc_ = lambda r, y0, a0, a1, t=.028: tube([(lambda x, y: (x, y, z(x, y)))(math.sin(a) * r, y0 - math.cos(a) * r) for a in np.linspace(a0, a1, 11)], t, 5).c("black")
    mouth = lambda w, h, y, c="maroon": poly([(math.cos(a) * w, math.sin(a) * h) for a in np.linspace(math.pi, math.tau, 13)], .06, 0).at(0, y, z(0, y) - .01).c(c)
    shut = lambda s: (tube([(x, .12 + s * .05 * math.cos((x - .16) / .09 * math.pi / 2), z(x, .12)) for x in np.linspace(.07, .25, 7)], .025, 5)).mx().c("black")
    if k in ("smile", "wink", "cool", "love", "star_eyes", "neutral", "sad", "cry", "angry", "sick", "surprised", "scared", "silly", "grin", "laugh", "sleepy", "dizzy", "rich"):
        m = ball_
        if k == "smile":
            m += ey() + arc_(.26, .05, -1.0, 1.0)
        elif k == "grin":
            m += ey() + mouth(.26, .24, -.04) + box(.44, .07, .03).at(0, -.12, .47).c("white")
        elif k == "laugh":
            m += shut(1) + mouth(.27, .27, -.02) + poly([(math.cos(a) * .15, math.sin(a) * .09) for a in np.linspace(0, math.pi, 9)], .03, 0).at(0, -.26, .44).c("red") + (lathe([(0, .09), (.05, -.02), (0, -.06)][::-1], 8).rz(40).at(.42, .02, .25)).mx().c("blue")
        elif k == "wink":
            m += on(ico(.06, 1).sc(.9, 1.5, .5), -.16, .12).c("black") + tube([(x, .12 + .04 * math.cos((x - .16) / .09 * math.pi / 2), z(x, .12)) for x in np.linspace(.07, .25, 7)], .025, 5).c("black") + arc_(.26, .05, -.8, 1.1)
        elif k == "love":
            m += (heart(.24, .08, .015).at(.17, .13, .44)).mx().c("red") + mouth(.24, .22, -.06)
        elif k == "star_eyes":
            m += (extrude(star(5, .14, .065), .08).at(.17, .13, .45)).mx().c("orange") + mouth(.24, .22, -.06)
        elif k == "rich":
            m += (text("$", .2, .05).at(.17, .04, .44)).c("green") + text("$", .2, .05).at(-.17, .04, .44).c("green") + arc_(.26, .05, -1.0, 1.0)
        elif k == "cool":
            m += (poly([(.02, .2), (.32, .2), (.28, .04), (.1, .02)], .08, .01).at(0, 0, .44)).mx().c("black") + box(.5, .04, .06).at(0, .17, .44).c("black") + (rod((.32, .18, .42), (.46, .16, .1), .02, 4)).mx().c("black") + arc_(.26, .05, -.7, 1.0)
        elif k == "neutral":
            m += ey() + box(.3, .05, .04, .01).at(0, -.2, .45).c("black")
        elif k in ("sad", "cry"):
            m += ey() + tube([(x, -.18 - x * x * 2.4 + .02, z(x, -.2)) for x in np.linspace(-.17, .17, 9)], .028, 5).c("black") + (Mesh() if k == "sad" else (box(.09, .3, .04, .015).at(.17, -.3, .42)).mx().c("sky")) + (rod((.08, .3, .42), (.26, .22, .42), .02, 4)).mx().c("black")
        elif k == "angry":
            m += ey(.8) + (rod((.05, .2, .47), (.27, .32, .38), .032, 5)).mx().c("black") + tube([(x, -.18 - x * x * 2.4 + .02, z(x, -.2)) for x in np.linspace(-.17, .17, 9)], .03, 5).c("black")
        elif k == "sick":
            m += (rod((.08, .2, .46), (.24, .1, .43), .022, 4) + rod((.24, .2, .41), (.08, .1, .48), .022, 4)).mx().c("black") + tube([(x, -.2 + .03 * math.sin(x * 32), z(x, -.2)) for x in np.linspace(-.2, .2, 17)], .025, 4).c("black") + box(.1, .16, .04, .02).at(.05, -.4, .37).c("green")
        elif k == "surprised":
            m += ey(1.1) + poly([(math.cos(a) * .11, math.sin(a) * .15) for a in np.linspace(0, math.tau, 17)[:-1]], .06, 0).at(0, -.2, .44).c("maroon") + (rod((.08, .34, .37), (.24, .36, .28), .02, 4)).mx().c("black")
        elif k == "scared":
            m += (disc(.12, .06, 16, .01).at(.17, .12, .43).c("white") + disc(.04, .03, 10, 0).at(.17, .12, .475).c("black")).mx() + box(.34, .13, .05, .02).at(0, -.27, .42).c("white") + (box(.015, .13, .055).cen(5, .065)).at(0, -.27, .42).c("black") + box(.35, .015, .055).at(0, -.21, .42).c("black") + (rod((.08, .34, .37), (.24, .4, .24), .02, 4)).mx().c("black")
        elif k == "silly":
            m += on(ico(.06, 1).sc(.9, 1.5, .5), -.16, .12).c("black") + disc(.12, .06, 16, .01).at(.17, .14, .43).c("white") + disc(.05, .03, 10, 0).at(.17, .14, .475).c("black") + mouth(.24, .14, -.1) + box(.16, .24, .06, .04).at(.05, -.4, .42).c("hotpink")
        elif k == "sleepy":
            m += shut(-1) + ico(.06, 1).at(0, -.2, .45).c("maroon") + text("Z", .2, .04).at(.42, .36, .2).c("blue") + text("Z", .14, .04).at(.6, .6, .2).c("blue")
        else:
            m += (tube([(.16 + math.cos(a) * a * .011, .12 + math.sin(a) * a * .011, .47 - .005 * a) for a in np.linspace(0, 11, 26)], .012, 4)).mx().c("black") + arc_(.1, -.14, -math.pi, math.pi, .02) + sum(extrude(star(5, .08, .035), .04).at(math.sin(a) * .5, .5 + .05 * math.cos(a), math.cos(a) * .4) for a in np.linspace(0, math.tau, 6)[:-1]).c("orange")
        return m
    if k == "robot_face":
        return box(.86, .74, .6, .06).at(0, -.4, 0).c("silver") + box(.7, .3, .04, .02).at(0, -.06, .3).c("black") + (disc(.09, .05, 14, 0).at(.17, .09, .33)).mx().c("glow_cyan") + box(.44, .12, .03).at(0, -.29, .3).c("charcoal") + (box(.05, .12, .04).cen(5, .09)).at(0, -.29, .31).c("white") + cyl(.03, .16, 6).at(0, .33, 0).c("gray") + ico(.07, 1).at(0, .52, 0).c("glow_red") + (cyl(.1, .08, 10).rz(-90).at(.43, 0, 0)).mx().c("gray")
    if k == "cat_face":
        return ico(.45, 2).sc(1.1, .92, .85).c("orange") + (cone(.18, .3, 4).rz(-22).at(.27, .28, 0).c("orange") + cone(.1, .2, 4).rz(-22).at(.275, .3, .05).c("pink")).mx() + (ico(.06, 1).sc(.9, 1.5, .5).at(.17, .07, .36)).mx().c("black") + ico(.04, 0).at(0, -.05, .385).c("pink") + (tube([(0, -.09, .38), (.06, -.15, .37), (.13, -.12, .355)], .014, 4) + rod((.2, -.06, .34), (.5, -.02, .3), .008, 3) + rod((.2, -.11, .33), (.5, -.14, .28), .008, 3)).mx().c("black")
    if k == "poop":
        return sum(torus(R, r, 18, 7).at(0, y, 0) for R, r, y in ((.27, .17, -.32), (.18, .14, -.1), (.09, .11, .1))).c("wood") + cone(.1, .24, 8).at(0, .16, 0).c("wood") + ico(.24, 1).at(0, -.24, 0).c("wood") + (disc(.09, .06, 14, .01).at(.12, -.08, .3).c("white") + disc(.04, .03, 10, 0).at(.12, -.08, .345).c("black")).mx() + tube([(-.13, -.25, .43), (0, -.32, .44), (.13, -.25, .43)], .025, 5).c("cream")
    if k in ("thumbs_up", "thumbs_down"):
        m = box(.46, .46, .26, .07).at(.06, -.38, 0).c("yellow") + (box(.24, .1, .3, .035).rep(4, 0, .115, 0)).at(.22, -.38, .01).c("yellow") + box(.17, .5, .22, .06).rz(8).at(-.04, 0, 0).c("yellow") + box(.16, .52, .34, .03).at(-.3, -.42, 0).c("blue")
        return m if k == "thumbs_up" else m.rx(180)
    if k == "clap":
        h = lambda: box(.36, .4, .12, .05).at(0, -.2, 0) + sum(box(.085, .3, .1, .03).at(-.135 + i * .09, .14 - abs(i - 1.5) * .02, 0) for i in range(4)) + box(.1, .28, .1, .03).rz(35).at(-.16, -.12, 0)
        return h().ry(20).rz(-18).at(.04, -.05, .1).c("yellow") + h().ry(-15).rz(12).at(-.05, -.05, -.05).c("orange") + sum(rod((math.sin(a) * .5, .1 + math.cos(a) * .5, 0), (math.sin(a) * .66, .1 + math.cos(a) * .66, 0), .025, 4) for a in (-.9, -.45, 0, .45, .9)).c("white")
    if k == "zzz":
        return text("Z", .5, .12).at(-.25, -.45, 0).c("blue") + text("Z", .38, .1).at(.12, -.05, 0).c("sky") + text("Z", .26, .08).at(.4, .28, 0).c("cyan")
    if k == "sweat":
        return sum(lathe([(0, .3), (.06, .15), (.13, 0), (.1, -.1), (0, -.13)][::-1], 12).sc(s).rz(a).at(x, y, 0) for s, a, x, y in ((1, 0, 0, .05), (.75, 35, -.32, -.1), (.75, -35, .32, -.1))).c("sky")
    if k == "anger":
        q = tube([(.1, .44, 0), (.12, .2, 0), (.2, .12, 0), (.44, .1, 0)], .05, 6)
        return sum(q.rz(a) for a in range(0, 360, 90)).c("red")
    b = poly(rrect(.96, .66, .2), .16, .02).at(0, .08, 0).c("white") + poly([(-.2, -.2), (.06, -.2), (-.24, -.46)], .16, .01).c("white")
    if k == "speech_dots":
        return b + (disc(.07, .05, 12, 0).cen(3, .24)).at(0, .08, .09).c("charcoal")
    if k == "speech_exclaim":
        return b + text("!", .42, .05).at(0, -.13, .08).c("red")
    return b + heart(.4, .06, .01).at(0, .07, .1).c("red")


@model("rank badge level emblem league", v={**{f"{n}": dict(k=n) for n in ("bronze", "silver", "gold", "platinum", "diamond", "master", "champion", "legend")}, **{f"chevron_{i}": dict(k=i) for i in range(1, 6)}, **{f"stars_{i}": dict(k=10 + i) for i in range(0, 4)}, "verified": dict(k="v"), "new": dict(k="n"), "ribbon_blue": dict(k="b"), "ribbon_red": dict(k="r")}, limit=3500)
def rank(k):
    if isinstance(k, int) and k < 10:
        return sum(poly([(-.42, -.12), (0, .16), (.42, -.12), (.42, .06), (0, .34), (-.42, .06)], .1, .015).at(0, -.45 + i * .24, 0) for i in range(k)).c("gold")
    if isinstance(k, int):
        return sum(extrude(star(5, r, r * .45), .14, .025).at(x, y, 0).c("yellow" if i < k - 10 else "charcoal") for i, (x, y, r) in enumerate(((-.48, -.06, .26), (0, .06, .33), (.48, -.06, .26))))
    if k == "v":
        return extrude(star(10, .46, .38), .16, .02).c("blue") + poly([(-.22, 0), (-.13, .09), (-.05, .01), (.15, .21), (.24, .12), (-.05, -.17)], .06, 0).at(0, 0, .1).c("white")
    if k == "n":
        return extrude(star(12, .5, .38), .14, .02).c("red") + text("NEW", .2, .05).at(0, -.1, .07).c("yellow")
    if k in ("b", "r"):
        c, d = ("blue", "navy") if k == "b" else ("red", "maroon")
        return (poly([(.02, -.1), (.2, -.62), (.12, -.55), (.02, -.6)], .06, 0).at(.03, 0, -.04)).mx().c(d) + extrude(star(14, .42, .35), .12, .015).c(c) + disc(.27, .16, 24).c("cream") + text("1", .3, .04).at(0, -.15, .08).c(d)
    c, d, g, n = {"bronze": ("bronze", "leather_dark", None, 0), "silver": ("silver", "gray", None, 1), "gold": ("gold", "orange", None, 2), "platinum": ("mint", "teal", None, 3), "diamond": ("cyan", "blue", "ice", 3), "master": ("violet", "purple", "hotpink", 4), "champion": ("red", "maroon", "yellow", 5), "legend": ("glow_yellow", "red_dark", "glow_white", 6)}[k]
    S = [(0, -.48), (.34, -.2), (.38, .3), (0, .44), (-.38, .3), (-.34, -.2)]
    m = poly(S, .16, .03).c(c) + poly([(x * .8, y * .8) for x, y in S], .19, .01).c(d)
    m += (extrude(star(5, .2, .09), .24, .01).c(c) if not g else flip(loft([[(math.cos(a) * r, y, math.sin(a) * r * .7) for a in np.linspace(math.tau, 0, 7)[:-1]] for y, r in ((-.22, .01), (.05, .2), (.16, .13))])).at(0, .02, .08).c(g))
    m += (sum(poly([(.34 + i * .05, -.2 + i * .13), (.62 + i * .04, .02 + i * .15), (.36 + i * .05, -.06 + i * .13)], .08, .005) for i in range(min(n, 4)))).mx().c(c) if n else Mesh()
    if n >= 4:
        m += poly([(-.22, .44), (.22, .44), (.28, .68), (.12, .56), (0, .76), (-.12, .56), (-.28, .68)], .14, .015).c("gold")
    return m + (sum(ico(.05, 0).at(x, y, .02) for x, y in ((0, .8), (-.3, .71), (.3, .71))).c("red") if n >= 5 else Mesh())
