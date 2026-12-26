"""Modular building kit: snap-together walls, floors, roofs and stairs in seven styles, separate working doors, and plain blockout shapes for prototyping levels. Grid: walls are 2 m wide, 3 m tall, 0.2 m thick; floors are 2 x 2 m; put walls on the floor edges."""
from font import text
from kit import *

ST = {  # wall, trim, floor, roof
    "brick": ("brick", "cream", "wood", "slate"),
    "wood": ("plank", "wood_dark", "wood_light", "wood_dark"),
    "stone": ("stone", "stone_dark", "cobble", "slate"),
    "tudor": ("plaster", "wood_dark", "wood", "clay"),
    "modern": ("white", "charcoal", "concrete", "charcoal"),
    "metal": ("gray", "gunmetal", "asphalt", "rust"),
    "clay": ("sandstone", "wood", "sand", "straw"),
}


def fill(w, h, hole=None, t=.2):
    """Wall panel boxes around an opening (x0, x1, y0, y1)."""
    if not hole:
        return box(w, h, t)
    x0, x1, y0, y1 = hole
    m = box(x0 + w / 2, h, t).at((x0 - w / 2) / 2, 0, 0) + box(w / 2 - x1, h, t).at((x1 + w / 2) / 2, 0, 0) + box(x1 - x0, h - y1, t).at((x0 + x1) / 2, y1, 0)
    return m + (box(x1 - x0, y0, t).at((x0 + x1) / 2, 0, 0) if y0 > 0 else Mesh())


def skin(s, w, h, hole=None):
    """Surface detail for both faces of a wall panel."""
    c, tr, *_ = ST[s]
    free = lambda x, y, a, b: not hole or x + a / 2 < hole[0] or x - a / 2 > hole[1] or y + b < hole[2] or y > hole[3]
    g = rng(int(w * 10 + h))
    m = Mesh()
    if s == "brick":
        for j in range(int(h / .2)):
            for i in range(int(w / .4)):
                x = -w / 2 + .2 + i * .4 + (.1 if j % 2 else -.05)
                if g.random() < .3 and abs(x) + .19 < w / 2 and free(x, j * .2, .34, .16):
                    m += box(.34, .15, .02).at(x, j * .2 + .03, .1).c("red_dark" if g.random() < .5 else "clay")
    elif s == "stone":
        for j in range(int(h / .4)):
            for i in range(int(w / .5)):
                x = -w / 2 + .25 + i * .5 + (.08 if j % 2 else -.02)
                if g.random() < .5 and abs(x) + .2 < w / 2 and free(x, j * .4, .4, .34):
                    m += box(.4, .32, .05, .02).at(x, j * .4 + .04, .1).c("stone_light" if g.random() < .5 else "stone_dark")
    elif s in ("wood", "metal"):
        n = int(w / (.25 if s == "wood" else .2))
        for i in range(n):
            x = -w / 2 + (i + .5) * w / n
            seg = [(0, h)] if not hole or not (hole[0] - .02 < x < hole[1] + .02) else [(0, hole[2]), (hole[3], h)]
            for a, b in seg:
                if b - a > .05:
                    m += box(.02 if s == "wood" else .07, b - a, .03).at(x + (w / n / 2 if s == "wood" and i < n - 1 else 0), a, .1).c("wood" if s == "wood" else "silver")
    elif s == "tudor":
        for x in ((-w / 2 + .08, w / 2 - .08) if w > 1 else (0,)):
            m += box(.16, h, .05).at(x, 0, .1).c(tr)
        m += (box(w, .16, .05).at(0, h - .16, .1) + (box(w, .16, .05).at(0, 0, .1) if not hole or hole[2] > 0 else Mesh())).c(tr)
        if not hole and w > 1 and h > 2:
            m += beam((-w / 2 + .15, .15, .105), (w / 2 - .15, h - .15, .105), .04, .14).c(tr)
        elif hole:
            m += box(w, .12, .05).at(0, hole[3] + .08, .1).c(tr)
    elif s == "modern":
        m += box(w, .1, .03).at(0, 0, .1).c(tr) + (box(w, .02, .012).at(0, h * .5, .1).c("gray") if not hole else Mesh())
    else:
        for i in range(3):
            x = -w / 2 + w * (i + .5) / 3
            if h > 2:
                m += rod((x, h - .25, .08), (x, h - .25, .26), .05, 6).c("wood_dark")
        for i in range(4):
            x, y = float(g.uniform(-w / 2 + .3, w / 2 - .3)), float(g.uniform(.3, h - .6))
            if free(x, y, .4, .2):
                m += box(.3, .1, .015).at(x, y, .1).c("clay")
    return m + m.ry(180) if m else m


PIECES = ("wall", "wall_half", "wall_low", "wall_window", "wall_window_wide", "wall_door", "wall_arch", "wall_garage", "post", "floor", "roof", "roof_end", "roof_corner", "roof_flat", "stairs", "railing", "balcony")


@model("modular building kit house wall floor roof construct", v={f"{s}_{p}": dict(s=s, p=p) for s in ST for p in PIECES}, limit=5000)
def mod(s, p):
    c, tr, fl, rf = ST[s]
    H = 3.0
    if p in ("wall", "wall_half", "wall_low"):
        w, h = {"wall": (2, H), "wall_half": (1, H), "wall_low": (2, 1)}[p]
        return fill(w, h).c(c) + skin(s, w, h) + (box(w, .08, .28).at(0, h, 0).c(tr) if p == "wall_low" else Mesh())
    if p.startswith("wall_window"):
        a = .5 if p == "wall_window" else .8
        ho = (-a, a, 1.0, 2.2)
        fr = lambda W, h, t, d: (box(t, h, d).at(W / 2 - t / 2, 0, 0)).mx() + box(W, t, d) + box(W, t, d).at(0, h - t, 0)
        m = fill(2, H, ho).c(c) + skin(s, 2, H, ho) + fr(2 * a, 1.2, .07, .26).at(0, 1.0, 0).c(tr) + box(2 * a - .1, 1.1, .03).at(0, 1.05, 0).c("glass_blue") + box(2 * a + .16, .06, .36).at(0, .95, 0).c(tr)
        return m + (box(.04, 1.1, .06).at(0, 1.05, 0) + box(2 * a - .1, .04, .06).at(0, 1.6, 0) if a < .6 else (box(.05, 1.1, .06).at(.27, 1.05, 0)).mx()).c(tr)
    if p == "wall_door":
        ho = (-.5, .5, 0, 2.2)
        return fill(2, H, ho).c(c) + skin(s, 2, H, ho) + ((box(.08, 2.2, .26).at(.54, 0, 0)).mx() + box(1.16, .1, .26).at(0, 2.2, 0)).c(tr)
    if p == "wall_arch":
        A = [(math.cos(a) * .7, 1.6 + math.sin(a) * .7) for a in np.linspace(math.pi, 0, 11)]
        m = flip(extrude([(1, 0), (1, H), (-1, H), (-1, 0), (-.7, 0)] + A + [(.7, 0)], .2)).c(c)
        return m + sum(box(.2, .13, .26, .01).at(0, .68, 0).rz(a).at(0, 1.6, 0) for a in range(-90, 91, 18)).c(tr) + (box(.13, 1.55, .26).at(.75, 0, 0)).mx().c(tr)
    if p == "wall_garage":
        ho = (-1.7, 1.7, 0, 2.4)
        return Obj(fill(4, H, ho).c(c) + skin(s, 4, H, ho) + ((box(.1, 2.4, .26).at(1.75, 0, 0)).mx() + box(3.6, .1, .26).at(0, 2.4, 0)).c(tr)).node("door", box(3.4, 2.4, .06).c(tr if s != "tudor" else "wood") + (box(3.4, .03, .02).rep(5, 0, .48, 0).at(0, .24, .03)).c("gray") + box(.4, .05, .06).at(0, .3, .05).c("silver") + (box(.6, .3, .02).at(0, 1.95, .03)).cen(4, .8).c("glass_blue"), (0, 2.4, 0)).anim("open", {"door": [(0, (0, 0, 0), (0, 0, 0)), (1.6, (-88, 0, 0), (0, 0, 0))]})
    if p == "post":
        return box(.24, H, .24, .01).c(tr) + box(.3, .15, .3).c(tr) + box(.3, .12, .3).at(0, H - .12, 0).c(tr)
    if p == "floor":
        m = box(2, .1, 2).c(fl)
        d = {"wood": "wood_dark", "wood_light": "wood", "cobble": "stone_light", "concrete": "gray", "asphalt": "yellow", "sand": "sandstone"}[fl]
        if fl.startswith("wood"):
            return m + sum(box(1.99, .004, .012).at(0, .1, -.8 + i * .2) for i in range(9)).c(d) + sum(box(.012, .004, .2).at(-.5 + (i % 3) * .6, .1, -.9 + i * .2) for i in range(10)).c(d)
        if fl == "cobble":
            g = rng(2)
            return m + sum(box(.42, .03, .42, .012).at(-.75 + i * .5, .09, -.75 + j * .5).c("stone_light" if g.random() < .5 else "stone") for i in range(4) for j in range(4))
        return m + (box(.96, .012, .96, .004).at(.5, .1, .5)).mx().mz().c({"concrete": "concrete", "asphalt": "gunmetal", "sand": "sandstone"}[fl])
    rise = 1.4
    if p in ("roof", "roof_corner", "roof_end"):
        if p == "roof_end":
            win = lambda r, d: cyl(r, d, 16).at(0, -d / 2, 0).rx(90).at(0, .55, 0)
            return extrude([(-2, 0), (2, 0), (0, rise)], .2).c(c) + (beam((-2.1, .04, 0), (0, rise + .11, 0), .32, .14)).mx().c(tr) + win(.28, .24).c(tr) + win(.2, .26).c("glass_blue")
        alt = {"slate": "charcoal", "clay": "brick", "wood_dark": "wood", "charcoal": "gunmetal", "rust": "clay", "straw": "wheat"}[rf]
        n = 5
        m = Mesh()
        for i in range(n):
            y, z = rise * i / n, 1 - 2 * i / n
            a = 2 / n
            sl = [(z + .05, y - .02), (z + .05, y + .1), (z - a, y + rise / n + .1), (z - a, y + rise / n - .02)]
            if p == "roof":
                m += flip(extrude(sl, 2)).ry(-90).c(rf if i % 2 == 0 else alt)
            else:
                hi, lo = z - a, z + .05
                m += flip(loft([[(-1, yy - .02, -1), (q, yy - .02, -1), (q, yy - .02, q), (-1, yy - .02, q)] for q, yy in ((lo, y), (max(hi, -.98), y + rise / n))] + [[(-1, yy, -1), (q, yy, -1), (q, yy, q), (-1, yy, q)] for q, yy in ((max(hi, -.98), y + rise / n + .1),)])).c(rf if i % 2 == 0 else alt)
        return m
    if p == "roof_flat":
        return box(2, .16, 2).c(tr if s in ("modern", "metal") else fl) + box(2, .35, .16).at(0, .16, .92).c(c) + box(2, .07, .24).at(0, .51, .92).c(tr)
    if p == "stairs":
        n = 12
        return sum(box(1.4, H / n * (i + 1) if s not in ("wood", "metal", "tudor") else .07, 4 / n + .02).at(0, 0 if s not in ("wood", "metal", "tudor") else H / n * (i + 1) - .07, 2 - (i + .5) * 4 / n) for i in range(n)).c({"brick": "concrete", "stone": "stone", "clay": "sandstone", "modern": "concrete"}.get(s, fl if s != "metal" else "gunmetal")) + (beam((.72, .0, 2.0), (.72, H - .1, -2.0), .08, .3)).mx().c(tr) + (sum(rod((.72, H * t, 2 - 4 * t), (.72, H * t + .95, 2 - 4 * t), .025, 5) for t in np.linspace(.05, .95, 6)) + rod((.72, H * .05 + .95, 1.8), (.72, H * .95 + .95, -1.8), .035, 6)).mx().c(tr)
    if p == "railing":
        b = {"stone": 5, "brick": 5, "clay": 5}.get(s, 9)
        post = lathe([(.05, 0), (.035, .2), (.07, .4), (.04, .7), (.055, .8), (0, .8)], 7) if b == 5 else box(.04, .82, .04) if s != "metal" else cyl(.02, .82, 6)
        if s == "modern":
            return box(1.9, .75, .03).at(0, .1, 0).c("glass_blue") + box(2, .06, .07).at(0, .9, 0).c(tr) + (box(.05, .92, .06).at(.95, 0, 0)).mx().c(tr)
        return post.cen(b, 1.9 / b).at(0, .08, 0).c(tr) + box(2, .08, .14).c(tr) + box(2, .08, .14, .01).at(0, .88, 0).c(tr)
    return box(2, .14, 1.2).at(0, 0, .6).c(fl) + mod(s, "railing").at(0, .14, 1.12) + (mod(s, "railing").sc(.55, 1, 1).ry(90).at(.93, .14, .58)).mx() + (extrude([(0, 0), (0, -.6), (.7, 0)][::-1], .1).ry(-90).at(.7, 0, 0)).mx().c(tr)


@model("door modular building openable", v={n: dict(k=n) for n in ("wood", "red", "blue", "green", "glass", "double_glass", "steel", "medieval", "saloon", "barn_slide", "elevator", "security", "white_panel", "french", "bank_vault", "shutter", "portal_iron", "pet_flap")})
def door(k):
    """Fits the 1.0 x 2.2 m opening of the wall_door pieces (wide ones stand alone)."""
    D = lambda c, w=.96: box(w, 2.16, .06, .004).at(w / 2, .02, 0).c(c)
    knob = lambda x=.86, c="gold": (ico(.035, 1).at(x, 1.05, .055) + ico(.035, 1).at(x, 1.05, -.055)).c(c)
    swing = lambda m, w=.48, d=95: Obj(None).node("door", m.at(-w, 0, 0), (-w, 0, 0)).anim("open", {"door": [(0, (0, 0, 0)), (.7, (0, -d, 0))]})
    panels = lambda c: sum((box(.32, h, .012, .003).at(x, y, .03) + box(.32, h, .012, .003).at(x, y, -.03)) for x in (.27, .69) for y, h in ((.2, .7), (1.05, .45), (1.62, .4))).c(c)
    if k in ("red", "blue", "green", "white_panel", "wood"):
        c, d = {"red": ("red", "red_dark"), "blue": ("blue", "navy"), "green": ("green", "grass_dark"), "white_panel": ("white", "lightgray"), "wood": ("wood", "wood_dark")}[k]
        return swing(D(c) + panels(d) + knob() + (box(.24, .05, .012).at(.48, 1.52, .032).c("gold") if k in ("red", "blue") else Mesh()))
    if k == "pet_flap":
        return swing(D("white") + knob() + (box(.34, .4, .08, .01).at(.48, .1, 0)).c("gray") + box(.26, .32, .085).at(.48, .14, 0).c("glass_dark") + (ico(.03, 0).sc(1, 1, .3)).at(.48, .4, .045).c("black"))
    if k == "glass":
        return swing(box(.96, 2.16, .03).at(.48, .02, 0).c("glass") + (box(.08, 2.16, .06).at(.04, .02, 0) + box(.08, 2.16, .06).at(.92, .02, 0) + box(.96, .1, .06).at(.48, .02, 0) + box(.96, .1, .06).at(.48, 2.08, 0)).c("charcoal") + (cyl(.015, .6, 6).at(.84, .8, .07) + cyl(.015, .6, 6).at(.84, .8, -.07)).c("silver"))
    two = lambda m, w, d=95, sl=0: Obj(None).node("door_l", m.at(-w, 0, 0), (-w, 0, 0)).node("door_r", m.flip("x").at(w, 0, 0), (w, 0, 0)).anim("open", {"door_l": [(0, (0, 0, 0), (0, 0, 0)), (.8, (0, 0 if sl else -d, 0), (-sl, 0, 0))], "door_r": [(0, (0, 0, 0), (0, 0, 0)), (.8, (0, 0 if sl else d, 0), (sl, 0, 0))]})
    if k == "double_glass":
        return two(box(.94, 2.2, .03).at(.47, 0, 0).c("glass_blue") + (box(.06, 2.2, .06).at(.03, 0, 0) + box(.06, 2.2, .06).at(.91, 0, 0) + box(.94, .08, .06).at(.47, 0, 0) + box(.94, .08, .06).at(.47, 2.12, 0)).c("silver"), .94, sl=.88)
    if k == "french":
        return two(box(.48, 2.16, .05).at(.24, 0, 0).c("white") + sum(box(.16, .3, .055).at(.13 + i * .21, .5 + j * .39, 0).c("glass_blue") for i in range(2) for j in range(4)) + ico(.025, 1).at(.45, 1.0, .05).c("gold"), .48)
    if k == "saloon":
        P = [(0, .55), (.47, .5), (.47, 1.35), (.3, 1.42), (0, 1.65)]
        o = two(flip(extrude(P, .04)).c("wood") + sum(box(.36, .03, .05).rx(20).at(.23, .65 + i * .1, 0) for i in range(6)).c("wood_dark"), .48)
        o.anims.clear()
        sw = lambda s: [(0, (0, 0, 0)), (.3, (0, -70 * s, 0)), (.8, (0, 40 * s, 0)), (1.2, (0, -20 * s, 0)), (1.6, (0, 0, 0))]
        return o.anim("swing", {"door_l": sw(1), "door_r": sw(-1)})
    if k == "steel":
        return swing(D("steel") + (box(.8, .012, .012).at(.48, 1.1, .032)).c("gray") + box(.22, .4, .07).at(.62, 1.5, 0).c("glass_dark") + (box(.7, .06, .05).at(.48, 1.0, .06)).c("red") + sum(ico(.014, 0).at(x, y, .034) for x in (.06, .9) for y in (.1, .6, 1.3, 2.1)).c("gunmetal"))
    if k == "medieval":
        return swing(sum(box(.19, 2.14 + .02 * (i % 2), .08, .004).at(.1 + i * .19, .02, 0) for i in range(5)).c("wood_dark") + sum(box(.8, .08, .1).at(.42, y, 0) for y in (.4, 1.7)).c("iron") + sum(ico(.022, 0).at(.12 + i * .2, y + .04, .055) for i in range(4) for y in (.4, 1.7)).c("steel") + torus(.06, .014, 12, 4).rx(90).at(.82, 1.0, .06).c("iron"))
    if k == "barn_slide":
        return Obj(box(2.6, .06, .04).at(.6, 2.42, 0).c("black")).node("door", box(1.2, 2.3, .06).c("red") + ((box(.12, 2.3, .08).at(.54, 0, 0)).mx() + box(1.2, .12, .08) + box(1.2, .12, .08).at(0, 1.09, 0) + box(1.2, .12, .08).at(0, 2.18, 0) + beam((-.5, .1, 0), (.5, 1.1, 0), .08, .1) + beam((.5, 1.2, 0), (-.5, 2.2, 0), .08, .1)).c("white") + (box(.04, .3, .03).at(.4, 2.2, .04) + cyl(.06, .03, 12).rx(90).at(.4, 2.47, .03)).mx().c("black"), (0, 0, 0)).anim("open", {"door": [(0, (0, 0, 0), (0, 0, 0)), (1, (0, 0, 0), (1.2, 0, 0))]})
    if k == "elevator":
        o = two(box(.6, 2.2, .05).at(.3, 0, 0).c("silver") + box(.02, 2.2, .055).at(.59, 0, 0).c("gray"), .6, sl=.56)
        o.body = (box(.2, 2.5, .3).at(.72, 0, -.1)).mx().c("gunmetal") + box(1.64, .35, .3).at(0, 2.2, -.1).c("gunmetal") + box(.3, .16, .02).at(0, 2.3, .05).c("black") + text("3", .12, .01).at(0, 2.32, .06).c("glow_red") + box(.1, .2, .02).at(.73, 1.0, .05).c("silver") + (cyl(.025, .02, 10).rx(90).at(.73, 1.13, .06) + cyl(.025, .02, 10).rx(90).at(.73, 1.06, .06)).c("glow_yellow")
        return o
    if k == "security":
        o = two(box(.7, 2.3, .14).at(.35, 0, 0).c("gunmetal") + beam((.02, .3, .075), (.68, .8, .075), .02, .16).c("yellow") + beam((.02, .8, .075), (.68, 1.3, .075), .02, .16).c("black") + box(.1, .5, .16).at(.62, 1.4, 0).c("glow_red"), .7, sl=.66)
        o.body = (box(.25, 2.7, .4).at(.84, 0, 0)).mx().c("steel") + box(1.93, .4, .4).at(0, 2.3, 0).c("steel") + (ico(.07, 1).at(.84, 2.55, .2)).mx().c("glow_red") + text("SECTOR 7", .17, .02).at(0, 2.42, .2).c("white")
        return o
    if k == "bank_vault":
        d = cyl(.95, .3, 24).rx(90).at(0, 1.15, 0).c("steel") + cyl(.75, .06, 24).rx(90).at(0, 1.15, .3).c("silver") + torus(.3, .03, 18, 5).rx(90).at(0, 1.15, .45).c("gold") + sum(rod((0, 1.15, .45), (math.sin(a) * .42, 1.15 + math.cos(a) * .42, .45), .025, 5) + ico(.045, 1).at(math.sin(a) * .42, 1.15 + math.cos(a) * .42, .45) for a in np.linspace(0, math.tau, 6)[:-1]).c("gold") + cyl(.08, .16, 10).rx(90).at(0, 1.15, .33).c("gold") + sum(cyl(.05, .04, 8).rx(90).at(math.sin(a) * .85, 1.15 + math.cos(a) * .85, .29) for a in np.linspace(0, math.tau, 13)[:-1]).c("gunmetal")
        P = [(math.cos(a) * 1.0, 1.15 + math.sin(a) * 1.0) for a in np.linspace(-math.pi / 2, math.pi * 1.5, 25)]
        fr = flip(extrude([(0, 0), (1.5, 0), (1.5, 2.6), (-1.5, 2.6), (-1.5, 0), (-.001, 0)] + P[::-1][:-1] + [(.001, .15)], .3)).c("gray")
        return Obj(fr + box(.12, 1.2, .2).at(1.05, .55, .2).c("gunmetal")).node("door", d.at(0, 0, .02), (1.05, 0, .2)).anim("open", {"door": [(0, (0, 0, 0)), (2.5, (0, 105, 0))]})
    if k == "shutter":
        sl = sum(box(2.0, .105, .04, .01).at(0, i * .11, 0).c("silver" if i % 2 else "gray") for i in range(20)) + box(2.0, .06, .07).c("gunmetal")
        return Obj((box(.08, 2.3, .14).at(1.03, 0, 0)).mx().c("gunmetal") + box(2.2, .32, .34, .03).at(0, 2.25, 0).c("gunmetal")).node("shutter", sl, (0, 2.25, 0)).anim("open", {"shutter": [(0, (0, 0, 0), (0, 0, 0)), (1.6, (0, 0, 0), (0, 2.0, 0))]})
    bars = sum(cyl(.018, 2.1, 6).at(.1 + i * .15, .03, 0) for i in range(6)).c("black") + (box(.96, .05, .05).at(.48, .3, 0) + box(.96, .05, .05).at(.48, 1.7, 0)).c("black") + sum(cone(.035, .12, 4).at(.1 + i * .15, 2.1, 0) for i in range(6)).c("gold") + box(.1, .16, .06).at(.85, 1.0, 0).c("gold")
    return swing(bars)


COL = {"gray": ("lightgray", "gray"), "orange": ("orange", "white"), "blue": ("blue", "white"), "green": ("green", "white"), "dark": ("charcoal", "gray")}


def grid(m, w, h, d, c, step=1.0):
    """Metre lines on the faces of a blockout box w x h x d."""
    t, e = .012, .004
    n = lambda s: [i * step for i in range(int(s / step) + 1)]
    for x in n(w):
        m += box(t, h + e, d + e).at(-w / 2 + x, -e / 2, 0).c(c) if 0 < x < w else Mesh()
    for y in n(h):
        m += box(w + e, t, d + e).at(0, y - t / 2, 0).c(c) if 0 < y < h else Mesh()
    for z in n(d):
        m += box(w + e, h + e, t).at(0, -e / 2, -d / 2 + z).c(c) if 0 < z < d else Mesh()
    return m


@model("prototype blockout greybox level design shape", v={**{f"{n}_{c}": dict(k=n, c=c) for n in ("cube", "block", "slab", "wall", "ramp", "stairs", "pillar", "floor") for c in COL}, **{n: dict(k=n) for n in ("sphere", "capsule", "cylinder", "cone", "pyramid", "ring", "tube_open", "half_pipe", "arch", "wall_door", "wall_window", "corner_round", "quarter_bowl", "wedge_corner", "ledge", "ladder", "tunnel", "bridge", "platform_moving", "platform_rotating", "platform_falling", "door_sliding", "button_floor", "lever", "target_dummy", "arrow", "axis", "scale_human", "checkpoint", "spawn_point", "trigger_zone", "kill_zone", "goal_ring", "pickup_generic", "waypoint_path", "camera_marker", "light_marker", "sound_marker")}}, limit=5000)
def proto(k, c="gray"):
    a, b = COL[c]
    if k == "cube":
        return grid(box(1, 1, 1).c(a), 1, 1, 1, b, .5)
    if k == "block":
        return grid(box(2, 2, 2).c(a), 2, 2, 2, b)
    if k == "slab":
        return grid(box(4, .5, 4).c(a), 4, .5, 4, b)
    if k == "wall":
        return grid(box(4, 3, .2).c(a), 4, 3, .2, b)
    if k == "pillar":
        return grid(box(1, 4, 1).c(a), 1, 4, 1, b)
    if k == "floor":
        return grid(box(10, .1, 10).c(a), 10, .1, 10, b)
    if k == "ramp":
        return wedge(2, 2, 4).c(a) + sum(rod((-1, .5 * i, 2 - i), (1, .5 * i, 2 - i), .008, 4) for i in range(1, 4)).c(b)
    if k == "stairs":
        return sum(box(2, .25 * (i + 1), .5).at(0, 0, 1.75 - i * .5) for i in range(8)).c(a) + sum(box(2.004, .02, .06).at(0, .25 * (i + 1) - .01, 1.97 - i * .5) for i in range(8)).c(b)
    G = "lightgray"
    if k == "sphere":
        return ico(.5, 3).c(G)
    if k == "capsule":
        return lathe([(math.cos(t) * .4, .4 + math.sin(t) * .4) for t in np.linspace(-math.pi / 2, 0, 6)][1:] + [(math.cos(t) * .4, 1.4 + math.sin(t) * .4) for t in np.linspace(0, math.pi / 2, 6)][:-1] + [(0, 1.8)], 18).c("orange") + box(.3, .1, .1, .02).at(0, 1.35, .38).c("charcoal")
    if k == "cylinder":
        return cyl(.5, 1, 24).c(G)
    if k == "cone":
        return cone(.5, 1, 24).c(G)
    if k == "pyramid":
        return cone(math.sqrt(2) / 2 * 2, 1.5, 4).ry(45).c(G)
    if k == "ring":
        return torus(.5, .12, 24, 8).c(G)
    if k == "tube_open":
        return pipe(1, .85, 2, 24).c(G)
    if k == "half_pipe":
        A = np.linspace(0, math.pi, 15)
        return flip(extrude([(2.4, 0), (2.4, 2)] + [(math.cos(t) * 2, 2 - math.sin(t) * 1.8) for t in A] + [(-2.4, 2), (-2.4, 0)], 4)).c(G)
    if k == "arch":
        return flip(extrude([(1, 0), (2, 0), (2, 3), (-2, 3), (-2, 0), (-1, 0)] + [(math.cos(t), 1.5 + math.sin(t)) for t in np.linspace(math.pi, 0, 13)], .5)).c(G)
    if k == "wall_door":
        return fill(4, 3, (-.6, .6, 0, 2.2)).c(G)
    if k == "wall_window":
        return fill(4, 3, (-1, 1, 1, 2.2)).c(G)
    if k == "corner_round":
        A = np.linspace(0, math.pi / 2, 9)
        return flip(slab([(math.cos(t) * 2, math.sin(t) * 2) for t in A] + [(math.cos(t) * 1.8, math.sin(t) * 1.8) for t in A[::-1]], 3)).c(G)
    if k == "quarter_bowl":
        A = np.linspace(0, math.pi / 2, 9)
        return flip(extrude([(-2.2, 0), (2, 0)] + [(2 - math.sin(t) * 4, .1 + (1 - math.cos(t)) * 2) for t in A] + [(-2.2, 2.1)], 4)).ry(90).c(G)
    if k == "wedge_corner":
        return convex([(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1), (-1, 1, -1)]).c(G)
    if k == "ledge":
        return box(3, .3, 1).c(G) + box(3, .05, .06).at(0, .27, .49).c("yellow")
    if k == "ladder":
        return (box(.06, 3, .1).at(.3, 0, 0)).mx().c("yellow") + sum(rod((-.3, .25 + i * .3, 0), (.3, .25 + i * .3, 0), .025, 5) for i in range(10)).c("yellow")
    if k == "tunnel":
        return flip(extrude([(1.5, 0), (2, 0), (2, 3), (-2, 3), (-2, 0), (-1.5, 0), (-1.5, 2.5), (1.5, 2.5)], 4)).c(G)
    if k == "bridge":
        return box(2, .3, 6).at(0, .7, 0).c(G) + (box(.12, .6, 6).at(.94, 1.0, 0)).mx().c("orange") + (box(2, .7, .5).at(0, 0, 2.75)).mz().c("gray")
    z = (0, 0, 0)
    if k == "platform_moving":
        return Obj(None).node("platform", box(2, .3, 2).c("blue") + (extrude([(-.25, 0), (.25, 0), (0, .35)], .02).rx(-90).at(0, .31, 0)).ry(-90).at(.6, 0, 0).mx().c("white"), z).anim("move", {"platform": [(0, z, (-2, 0, 0)), (2, z, (2, 0, 0)), (4, z, (-2, 0, 0))]})
    if k == "platform_rotating":
        return Obj(cyl(.3, .4, 12).c("gray")).node("platform", box(5, .3, 1).at(0, .4, 0).c("blue") + (box(.3, .02, 1.0).at(2, .69, 0)).mx().c("white"), z).anim("spin", {"platform": [(i * 1.5, (0, 90 * i, 0)) for i in range(5)]})
    if k == "platform_falling":
        return Obj(None).node("platform", box(2, .3, 2).c("red") + sum(box(.03, .01, .6).ry(q).at(x, .3, w) for q, x, w in ((30, .3, .2), (-50, -.2, .1), (100, .1, -.4), (10, -.5, -.3))).c("black"), z).anim("fall", {"platform": [(0, z, z), (.1, (2, 0, 2), z), (.2, (-2, 0, -2), z), (.3, (2, 0, -2), z), (.4, z, z), (1.4, z, (0, -6, 0))]})
    if k == "door_sliding":
        return Obj(fill(4, 3, (-1, 1, 0, 2.4)).c(G)).node("door", box(2, 2.4, .1).c("blue") + box(.1, .6, .14).at(-.7, .9, 0).c("white"), z).anim("open", {"door": [(0, z, z), (.7, z, (1.9, 0, 0))]})
    if k == "button_floor":
        return Obj(box(1, .08, 1, .01).c("gray")).node("button", box(.8, .1, .8, .01).at(0, .06, 0).c("red"), z).anim("press", {"button": [(0, z, z), (.12, z, (0, -.07, 0)), (.5, z, (0, -.07, 0)), (.7, z, z)]})
    if k == "lever":
        return Obj(box(.3, .15, .4, .01).c("gray")).node("lever", rod((0, .12, 0), (0, .75, 0), .03, 6).rx(-35).at(0, .05, .05).c("steel") + ico(.08, 1).at(0, .66, -.38).c("red"), (0, .12, 0)).anim("pull", {"lever": [(0, z), (.35, (70, 0, 0))]})
    if k == "target_dummy":
        return cyl(.35, .08, 14).c("gray") + cyl(.05, .9, 7).at(0, .08, 0).c("gray") + ico(.28, 2).sc(1, 1.25, .8).at(0, 1.15, 0).c("orange") + ico(.16, 2).at(0, 1.65, 0).c("orange") + (rod((.2, 1.3, 0), (.6, 1.3, 0), .06, 6)).mx().c("orange") + sum(cyl(r, .02 + .005 * i, 14).rx(90).at(0, 1.18, .21).c(c) for i, (r, c) in enumerate(((.16, "white"), (.1, "red"), (.05, "white"))))
    if k == "arrow":
        return (box(.4, .15, 1.2).at(0, 0, -.3) + extrude([(-.5, 0), (.5, 0), (0, .7)], .15).rx(90).at(0, .075, .3)).c("glow_green")
    if k == "axis":
        ar = rod((0, 0, 0), (0, 1, 0), .02, 6) + cone(.06, .18, 8).at(0, 1, 0)
        return ico(.05, 1).c("white") + ar.c("green") + ar.rz(-90).c("red") + ar.rx(90).c("blue")
    if k == "scale_human":
        return box(.34, .85, .2, .04).c("blue") + box(.46, .6, .24, .05).at(0, .85, 0).c("blue") + ico(.13, 2).sc(.9, 1.15, 1).at(0, 1.65, 0).c("blue") + (box(.1, .62, .12, .03).at(.29, .82, 0)).mx().c("blue") + box(.03, 1.8, .03).at(.6, 0, 0).c("white") + sum(box(.12, .01, .03).at(.64, i * .2, 0) for i in range(10)).c("red") + text("1.8M", .1, .01).at(.75, 1.82, 0).c("red")
    if k == "checkpoint":
        return cyl(.25, .08, 12).c("gray") + cyl(.03, 2, 6).c("white") + sum(box(.2, .16, .02).at(.13 + i * .2, 1.45 + j * .16, 0).c("black" if (i + j) % 2 else "white") for i in range(4) for j in range(3))
    if k == "spawn_point":
        return cyl(.8, .04, 24).c("glow_cyan") + cyl(.68, .05, 24).c("charcoal") + (box(.12, .055, .5).at(0, 0, .1) + extrude([(-.2, 0), (.2, 0), (0, .25)], .055).rx(90).at(0, .0275, .32)).c("glow_cyan")
    if k in ("trigger_zone", "kill_zone"):
        g, e = ("glass_green", "glow_green") if k == "trigger_zone" else ("glass_red", "glow_red")
        ed = (rod((1, 0, -1), (1, 0, 1), .015, 4) + rod((1, 2, -1), (1, 2, 1), .015, 4) + rod((1, 0, 1), (1, 2, 1), .015, 4)).rad(4)
        return box(1.98, 1.98, 1.98).at(0, .01, 0).c(g) + ed.c(e)
    if k == "goal_ring":
        return Obj(cyl(.5, .1, 14).c("gray") + cyl(.06, .4, 8).c("gray")).node("ring", torus(.8, .08, 28, 7).rx(90).at(0, 1.25, 0).c("glow_yellow"), z).anim("spin", {"ring": [(i * .7, (0, 90 * i, 0)) for i in range(5)]})
    if k == "pickup_generic":
        return Obj(None).node("item", box(.4, .4, .4, .03).rx(35).rz(45).at(0, .55, 0).c("glow_yellow"), z).anim("float", {"item": [(i * .5, (0, 90 * i, 0), (0, .1 * (i % 2), 0)) for i in range(5)]})
    if k == "waypoint_path":
        P = [(-1.5, 0, 1.5), (-.5, 0, .5), (.6, 0, .7), (1.4, 0, -.8)]
        return sum(cone(.14, .4, 8).rx(180).at(x, .55, w) + ico(.14, 1).at(x, .57, w) for x, _, w in P).c("glow_orange") + sum(rod((p[0] + (q[0] - p[0]) * t, .03, p[2] + (q[2] - p[2]) * t), (p[0] + (q[0] - p[0]) * (t + .12), .03, p[2] + (q[2] - p[2]) * (t + .12)), .025, 4) for p, q in zip(P, P[1:]) for t in (.05, .3, .55, .8)).c("white")
    if k == "camera_marker":
        return box(.3, .3, .5, .02).at(0, 1.0, 0).c("charcoal") + cone(.16, .2, 12).rx(-90).at(0, 1.15, .42).c("gray") + (cyl(.13, .08, 14).rx(90).at(0, 1.42, .1) + cyl(.13, .08, 14).rx(90).at(0, 1.42, -.18)).c("charcoal") + (rod((0, 1.0, 0), (0, 0, .5), .025, 5)).rad(3).c("gray") + sum(rod((0, 1.15, .4), (x, y, 1.4), .006, 3) for x in (-.6, .6) for y in (.75, 1.55)).c("glow_yellow")
    if k == "light_marker":
        return ico(.2, 2).at(0, .6, 0).c("glow_yellow") + cyl(.1, .16, 10).at(0, .3, 0).c("gray") + sum(rod((math.sin(t) * .28, .6 + math.cos(t) * .28, 0), (math.sin(t) * .42, .6 + math.cos(t) * .42, 0), .018, 4) for t in np.linspace(-2.2, 2.2, 8)).c("glow_yellow")
    return box(.14, .22, .2).at(-.15, .29, 0).c("gray") + cone(.26, .24, 4).rz(90).at(.12, .4, 0).c("gray") + sum(tube([(.2 + r * math.cos(t), .4 + r * math.sin(t), 0) for t in np.linspace(-.8, .8, 7)], .018, 4) for r in (.12, .24, .36)).c("glow_cyan")


@model("modular example house assembled building", v={s: dict(s=s) for s in ST}, limit=30000)
def example_house(s):
    """Shows how the kit snaps: floors at odd x/z, walls on the 4 x 4 m edge, posts on corners, storeys every 3 m, roof rows rise 1.4 m."""
    al = lambda o: o.all() if isinstance(o, Obj) else o
    P = lambda p, x, y, z, r=0: al(mod(s, p)).ry(r).at(x, y, z)
    m = al(door({"modern": "glass", "metal": "steel", "stone": "medieval", "wood": "green"}.get(s, "red"))).at(-1, 0, 2) + P("balcony", -1, 3, 2.1) + P("stairs", -1, 0, 0)
    for y in (0, 3):
        for x in (-1, 1):
            m += sum(P("floor", x, y, z) for z in (-1, 1) if y == 0 or x == 1) or Mesh()
            m += P("wall_window", x, y, -2, 180)
        m += P("wall_arch" if y else "wall_door", -1, y, 2) + P("wall_window_wide" if y else "wall_window", 1, y, 2)
        m += sum(P("wall", 2, y, z, 90) + P("wall_window", -2, y, z, -90) for z in (-1, 1))
        m += sum(P("post", x, y, z) for x in (-2, 2) for z in (-2, 2))
    if s in ("brick", "clay"):
        return m + sum(P("roof_corner", x, 6, z, r) for x, z, r in ((1, 1, 0), (1, -1, 90), (-1, -1, 180), (-1, 1, 270)))
    if s in ("modern", "metal"):
        return m + sum(P("roof_flat", x, 6, z, 90 - 90 * z) for x in (-1, 1) for z in (-1, 1))
    return m + sum(P("roof", x, 6, z, 90 - 90 * z) for x in (-1, 1) for z in (-1, 1)) + P("roof_end", 2, 6, 0, 90) + P("roof_end", -2, 6, 0, -90)
