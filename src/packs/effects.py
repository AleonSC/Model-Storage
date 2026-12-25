"""Visual effects as meshes: explosions, smoke, impacts, slashes, muzzle flashes, projectiles, magic circles, auras, beams, weather. Scale or fade them in code; many have a clip."""
from kit import *


def flip(q):
    return q if q.volume() > 0 else Mesh(q.v, q.f[:, ::-1], q.col, q.sm)


def poly(P, d=.05, b=0):
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]))
    return extrude(P if a > 0 else P[::-1], d, b)


def sph(n, seed=0):
    """n roughly even directions on a sphere."""
    i = np.arange(n) + .5
    p, t = np.arccos(1 - 2 * i / n), math.pi * (1 + 5 ** .5) * i + seed
    return np.stack([np.cos(t) * np.sin(p), np.cos(p), np.sin(t) * np.sin(p)], 1)


def spike(v, r0, r1, w, n=4):
    v = np.array(v, float)
    return rod(tuple(v * r0), tuple(v * r1), w, n, .002)


def one(name, mesh, clip, keys, pv=(0, 0, 0)):
    return Obj(None).node(name, mesh, pv).anim(clip, {name: keys})


SPIN = [(i * .5, (0, 90 * i, 0)) for i in range(5)]
FIRE = ("glow_red", "glow_orange", "glow_yellow", "glow_white")


@model("vfx effect explosion smoke impact particle", v={n: dict(k=n) for n in ("explosion_small", "explosion_big", "explosion_mushroom", "explosion_ring", "explosion_cartoon", "explosion_blue", "explosion_toxic", "smoke_puff", "smoke_cloud", "smoke_column", "smoke_ring", "smoke_dark", "dust_puff", "dust_land", "impact_star", "impact_comic", "impact_sparks", "impact_blood", "impact_crack", "impact_wood", "impact_ice", "impact_water", "debris_rock", "debris_wood", "debris_metal", "debris_glass", "shockwave", "speed_lines", "stars_dizzy", "sparkle", "sparkle_cluster", "heal_plus", "levelup_beam", "coin_burst", "confetti_burst", "leaves_swirl", "poof_magic", "bubbles", "hearts_float", "music_float")}, limit=6000)
def fx(k):
    if k in ("explosion_small", "explosion_big", "explosion_blue", "explosion_toxic"):
        c = {"explosion_blue": ("blue", "glow_blue", "glow_cyan", "glow_white"), "explosion_toxic": ("moss", "leaf_dark", "glow_green", "glow_white")}.get(k, FIRE)
        n, R = (14, .5) if k == "explosion_small" else (26, 1.0)
        g = rng(n)
        D = sph(n, 1)
        m = sum(ico(R * float(g.uniform(.28, .48)), 1).at(*(v * R * float(g.uniform(.5, .75)))).c(c[i % 3]) for i, v in enumerate(D)) + ico(R * .55, 1).c(c[2])
        m += sum(spike(v, R * .6, R * float(g.uniform(1.3, 1.8)), R * .09).c(c[3 if i % 2 else 2]) for i, v in enumerate(sph(n // 2, 2)))
        if k == "explosion_big":
            m += sum(ico(.2, 1).at(*(v * 1.35)) for v in sph(12, 5)).c("charcoal")
        return one("blast", m.at(0, R, 0), "burst", [(0, (0, 0, 0)), (.4, (0, 60, 0))], (0, R, 0))
    if k == "explosion_mushroom":
        return lathe([(1.0, 0), (.5, .4), (.32, 1.0), (.36, 2.0), (.6, 2.3)], 12).c("glow_orange") + sum(ico(.55, 1).at(math.sin(a) * .8, 2.6 + .1 * (i % 2), math.cos(a) * .8).c(("gray", "glow_orange", "darkgray")[i % 3]) for i, a in enumerate(np.linspace(0, math.tau, 10)[:-1])) + ico(1.0, 1).sc(1, .7, 1).at(0, 3.0, 0).c("gray") + ico(.6, 1).at(.2, 3.4, .2).c("lightgray") + sum(ico(.35, 1).sc(1.2, .7, 1).at(math.sin(a) * 1.2, .2, math.cos(a) * 1.2) for a in np.linspace(.2, math.tau + .2, 12)[:-1]).c("darkgray") + torus(.62, .1, 16, 6).at(0, 1.7, 0).c("lightgray")
    if k == "explosion_ring":
        return torus(1.0, .14, 28, 6).at(0, .4, 0).c("glow_orange") + torus(1.05, .07, 28, 5).at(0, .4, 0).c("glow_yellow") + ico(.45, 1).at(0, .4, 0).c("glow_white") + sum(spike(v, .4, .8, .06).at(0, .4, 0) for v in sph(16)).c("glow_yellow")
    if k == "explosion_cartoon":
        return (extrude(star(12, 1.0, .62), .16, .02).c("red") + extrude(star(11, .78, .48), .22, .02).rz(12).c("orange") + extrude(star(10, .52, .32), .28, .02).c("yellow") + extrude(star(9, .28, .17), .32, .01).c("white")).at(0, 1, 0)
    if k in ("smoke_puff", "smoke_cloud", "smoke_dark", "dust_puff"):
        c = {"smoke_dark": ("charcoal", "darkgray", "gray"), "dust_puff": ("sand", "wheat", "cream")}.get(k, ("white", "lightgray", "white"))
        n, R = (18, 1.0) if k in ("smoke_cloud", "smoke_dark") else (9, .4)
        g = rng(n)
        return sum(ico(R * float(g.uniform(.3, .5)), 1).at(*(v * R * .62)).c(c[i % 3]) for i, v in enumerate(sph(n, 3))) + ico(R * .5, 1).c(c[0])
    if k == "smoke_column":
        g = rng(2)
        return sum(ico(.16 + i * .035, 1).at(float(g.uniform(-.1, .1)) * (1 + i * .3), .15 + i * .24, float(g.uniform(-.1, .1)) * (1 + i * .3)).c(("darkgray", "gray", "lightgray")[min(2, i // 4)]) for i in range(12))
    if k == "smoke_ring":
        return sum(ico(.13, 1).at(math.sin(a) * .5, .13, math.cos(a) * .5) for a in np.linspace(0, math.tau, 17)[:-1]).c("white")
    if k == "dust_land":
        return sum(ico(.16 * s, 1).at(math.sin(a) * r, .1, math.cos(a) * r).c("cream" if i % 2 else "sand") for i, (a, r, s) in enumerate((a, .5 + .16 * (i % 2), 1 - .35 * (i % 2)) for i, a in enumerate(np.linspace(0, math.tau, 19)[:-1])))
    if k == "impact_star":
        return extrude(star(8, .5, .18), .05, .01).c("glow_yellow") + extrude(star(8, .3, .11), .08, .01).rz(22).c("glow_white")
    if k == "impact_comic":
        return extrude(star(10, .6, .34), .06, .01).c("black") + extrude(star(10, .53, .29), .09, .01).c("yellow") + extrude(star(9, .33, .19), .12, .01).c("red") + extrude(star(8, .17, .1), .15, .01).c("white")
    if k == "impact_sparks":
        g = rng(4)
        return sum(spike((v[0], abs(v[1]) + .1, v[2]), .08, float(g.uniform(.3, .75)), .014, 3).c("glow_yellow" if i % 3 else "glow_orange") for i, v in enumerate(sph(26, 1))) + ico(.07, 1).at(0, .03, 0).c("glow_white")
    if k == "impact_blood":
        g = rng(6)
        return sum(spike((v[0], abs(v[1]) + .15, v[2]), .02, float(g.uniform(.25, .55)), .03, 5) + ico(float(g.uniform(.02, .045)), 1).at(*(np.array((v[0], abs(v[1]) + .15, v[2])) * float(g.uniform(.4, .7)))) for v in sph(14, 2)).c("red_dark") + ico(.09, 1).at(0, .05, 0).c("red")
    if k == "impact_crack":
        g = rng(3)
        m = Mesh()
        for a in np.linspace(0, math.tau, 9)[:-1]:
            P = [(0, 0, 0)]
            for j in range(4):
                a2 = a + float(g.uniform(-.35, .35))
                P.append((P[-1][0] + math.sin(a2) * .22, 0, P[-1][2] + math.cos(a2) * .22))
            m += tube(P, [.045, .04, .03, .018, .003], 4).sc(1, .3, 1)
        return m.c("black") + cyl(.16, .02, 9).c("charcoal")
    if k in ("impact_wood", "debris_wood", "debris_metal", "debris_rock", "debris_glass", "impact_ice"):
        g = rng(len(k))
        cs = {"impact_wood": ("wood", "wood_light", "wood_dark"), "debris_wood": ("wood", "plank", "wood_dark"), "debris_metal": ("steel", "rust", "gunmetal"), "debris_rock": ("stone", "stone_dark", "stone_light"), "debris_glass": ("glass", "glass", "glass"), "impact_ice": ("ice", "cyan", "white")}[k]
        m = Mesh()
        for i, v in enumerate(sph(16, 1)):
            v = np.array((v[0], abs(v[1]) + .15, v[2]))
            q = v * float(g.uniform(.25, .75))
            if "rock" in k:
                p = rock(float(g.uniform(.06, .15)), i)
            elif "wood" in k:
                p = box(.04, float(g.uniform(.15, .35)), .025).cen(1)
            elif "metal" in k:
                p = (box(.16, .015, .11), extrude(gear(8, .08, .055), .02), cyl(.02, .2, 6), box(.05, .05, .02))[i % 4]
            else:
                p = poly([(0, 0), (.14, .04), (.05, .2)], .02)
            m += p.rx(float(g.uniform(0, 360))).ry(float(g.uniform(0, 360))).at(*q).c(cs[i % 3])
        return one("debris", m, "tumble", [(0, (0, 0, 0), (0, -.1, 0)), (.3, (20, 40, 0), (0, .35, 0)), (.7, (40, 80, 0), (0, -.1, 0))])
    if k == "impact_water":
        return lathe([(.26, 0), (.3, .2), (.44, .42), (.4, .4), (.25, .2), (.2, 0), (.26, 0)], 14, True).c("water") + sum(lathe([(0, .09), (.035, 0), (0, -.04)][::-1], 7).at(math.sin(a) * r, h, math.cos(a) * r) for a, r, h in zip(np.linspace(0, math.tau, 13)[:-1], (.5, .4, .55) * 4, (.5, .66, .42, .58) * 3)).c("sky") + pipe(.62, .52, .02, 20).c("white") + lathe([(.09, 0), (.05, .25), (.06, .42), (0, .5)], 9).c("water")
    if k == "shockwave":
        return one("wave", lathe([(.7, 0), (1.0, .02), (.98, .16), (.84, .06), (.7, 0)], 32, True).c("glow_white") + pipe(.6, .52, .02, 32).c("glow_cyan"), "spin", SPIN)
    if k == "speed_lines":
        g = rng(5)
        return sum(rod((math.cos(a) * r, 1 + math.sin(a) * r, float(z)), (math.cos(a) * r, 1 + math.sin(a) * r, float(z) - float(L)), .012, 3, .001) for a, r, z, L in zip(np.linspace(0, math.tau, 25)[:-1], g.uniform(.6, 1.0, 24), g.uniform(.2, 1, 24), g.uniform(.6, 1.6, 24))).c("glow_white")
    if k == "stars_dizzy":
        return one("stars", sum(extrude(star(5, .1, .045), .04, .008).at(math.sin(a) * .35, .1, math.cos(a) * .35) for a in np.linspace(0, math.tau, 6)[:-1]).c("glow_yellow") + torus(.35, .008, 24, 4).at(0, .1, 0).c("glow_white"), "spin", SPIN)
    tw = lambda s: (cone(.1, .5, 4) + cone(.1, .5, 4).rx(180) + cone(.1, .5, 4).rz(90) + cone(.1, .5, 4).rz(-90)).sc(s, s, s * .5)
    if k == "sparkle":
        return one("spark", tw(1).c("glow_white"), "twinkle", [(0, (0, 0, 0)), (.5, (0, 0, 45)), (1, (0, 0, 90))])
    if k == "sparkle_cluster":
        return sum(tw(s).at(x, y, z).c(c) for s, x, y, z, c in ((.6, 0, .5, 0, "glow_yellow"), (.3, .4, .8, .1, "glow_white"), (.35, -.4, .7, 0, "glow_yellow"), (.22, .3, .2, .1, "glow_white"), (.25, -.3, .15, -.1, "glow_yellow"), (.18, .05, 1.05, 0, "glow_white")))
    if k == "heal_plus":
        q = lambda s: (box(.1, .3, .06, .01).at(0, -.15, 0) + box(.3, .1, .06, .01).at(0, -.05, 0)).sc(s)
        return one("plus", sum(q(s).ry(a).at(x, y, z) for s, a, x, y, z in ((1, 0, 0, .9, .3), (.7, 40, .4, .5, 0), (.8, -30, -.4, .6, .1), (.6, 90, .1, .3, -.4), (.55, 10, -.2, 1.25, -.1), (.5, -60, .3, 1.15, -.2))).c("glow_green") + pipe(.55, .48, .02, 24).c("glow_green"), "rise", [(0, (0, 0, 0), (0, -.1, 0)), (1, (0, 90, 0), (0, .3, 0))])
    if k == "levelup_beam":
        return pipe(.62, .58, 2.4, 20).c("glass_amber") + pipe(.7, .6, .04, 24).c("glow_yellow") + pipe(.5, .44, .05, 24).c("glow_white") + sum(poly([(-.12, 0), (0, .12), (.12, 0), (.12, .1), (0, .22), (-.12, .1)], .03).at(0, y, .3).ry(a) for a, y in ((0, .5), (90, .9), (180, 1.3), (270, 1.7), (45, 1.95), (200, .3))).c("glow_yellow")
    if k == "coin_burst":
        g = rng(2)
        return sum(cyl(.09, .025, 12).rx(float(g.uniform(0, 180))).ry(float(g.uniform(0, 180))).at(v[0] * .5, .25 + abs(v[1]) * .8, v[2] * .5) for v in sph(16, 1)).c("gold") + sum(cyl(.09, .025, 12).at(x, i * .025, z) for i, (x, z) in enumerate(((0, 0), (.1, .05), (-.09, .04), (.02, -.1)))).c("yellow")
    if k == "confetti_burst":
        g = rng(3)
        return sum(box(.06, .004, .04).rx(float(g.uniform(0, 180))).ry(float(g.uniform(0, 180))).at(*(np.array((v[0], abs(v[1]) * 1.3, v[2])) * float(g.uniform(.4, 1.0)))).c(("red", "yellow", "cyan", "lime", "hotpink", "violet")[i % 6]) for i, v in enumerate(sph(70, 1)))
    if k == "leaves_swirl":
        lf = poly([(0, 0), (.045, .06), (0, .15), (-.045, .06)], .006)
        return one("leaves", sum(lf.rx(i * 47).ry(i * 73).at(math.sin(i * .8) * (.2 + i * .03), .1 + i * .07, math.cos(i * .8) * (.2 + i * .03)).c(("leaf", "leaf_light", "orange", "leaf_dark")[i % 4]) for i in range(18)), "swirl", SPIN)
    if k == "poof_magic":
        return sum(ico(.2, 1).at(*(v * .42)).c(("violet", "lavender", "pink")[i % 3]) for i, v in enumerate(sph(14))) + ico(.32, 1).c("lavender") + sum(extrude(star(5, .09, .04), .03).at(*(v * .78)) for v in sph(9, 2)).c("glow_yellow")
    if k == "bubbles":
        g = rng(3)
        return one("bubbles", sum((ico(r, 1).c("glass_blue") + ico(r * .16, 0).at(-r * .4, r * .45, r * .65).c("white")).at(float(g.uniform(-.35, .35)), .12 + i * .12, float(g.uniform(-.3, .3))) for i, r in enumerate((.12, .07, .1, .05, .13, .06, .09, .04, .08))), "rise", [(0, (0, 0, 0), (0, -.15, 0)), (1.5, (0, 90, 0), (0, .3, 0))])
    if k == "hearts_float":
        H = np.array(HEART, float) / (np.array(HEART)[:, 0].max() * 2)
        q = lambda s: extrude([(x * s, y * s) for x, y in H], s * .3, s * .06)
        return one("hearts", sum(q(s).ry(a).at(x, y, z).c(c) for s, a, x, y, z, c in ((.3, 0, 0, .4, .1, "red"), (.2, 30, .35, .7, 0, "hotpink"), (.22, -25, -.32, .75, 0, "pink"), (.15, 10, .1, 1.05, 0, "red"), (.12, -20, -.15, 1.25, .05, "hotpink"))), "rise", [(0, (0, 0, 0), (0, -.1, 0)), (1, (0, 20, 0), (0, .3, 0))])
    n = lambda: ico(.07, 1).sc(1.2, .85, .7).c("black") + rod((.07, 0, 0), (.07, .32, 0), .014, 4).c("black") + poly([(.06, .32), (.2, .2), (.18, .12), (.06, .22)], .03).c("black")
    return one("notes", n().at(0, .3, 0).c("violet") + n().sc(.8).rz(-15).at(.35, .55, 0).c("cyan") + n().sc(.9).rz(12).at(-.35, .65, 0).c("hotpink") + n().sc(.7).at(.1, .95, 0).c("lime"), "rise", [(0, (0, 0, 0), (0, -.1, 0)), (1, (0, 25, 0), (0, .3, 0))])


ELEM = {"fire": ("glow_orange", "glow_yellow", "glow_red"), "ice": ("glow_cyan", "ice", "glow_blue"), "lightning": ("glow_yellow", "glow_white", "glow_orange"), "poison": ("glow_green", "leaf_dark", "lime"), "arcane": ("glow_purple", "glow_pink", "violet"), "holy": ("glow_white", "gold", "glow_yellow"), "shadow": ("purple", "black", "violet"), "water": ("water", "sky", "blue")}


@model("vfx magic spell skill element projectile", v={f"{s}_{e}": dict(s=s, e=e) for s in ("bolt", "orb", "circle", "slash", "shield", "aura", "burst") for e in ELEM}, limit=5000)
def spell(s, e):
    """bolt = projectile flying +Z, circle = ground rune, slash = sword arc, shield = bubble, aura = around a character."""
    a, b, c = ELEM[e]
    if s == "bolt":
        core = ico(.16, 1).sc(1, 1, 1.4).c(a) + ico(.1, 1).at(0, 0, .06).c(b)
        if e == "ice":
            core = (cone(.12, .45, 6).rx(90) + cone(.12, .3, 6).rx(-90)).c(a) + sum(cone(.05, .22, 5).rx(110).at(0, .1, -.05).rz(q) for q in (0, 120, 240)).c(b)
        if e == "lightning":
            core = tube([(0, 0, .5), (.09, .05, .25), (-.06, -.03, .1), (.08, .02, -.15), (-.04, 0, -.35), (0, 0, -.6)], [.004, .04, .05, .045, .03, .004], 4).c(a) + tube([(0, 0, .4), (-.1, .06, .15), (.05, .1, 0), (-.08, .05, -.3)], [.003, .02, .02, .003], 3).c(b)
        tail = sum(rod((math.sin(q) * .1, math.cos(q) * .1, -.05), (math.sin(q + .5) * .05, math.cos(q + .5) * .05, -.55 - .15 * (i % 2)), .05, 5, .003) for i, q in enumerate(np.linspace(0, math.tau, 6)[:-1])).c(c) + sum(ico(.03, 0).at(math.sin(i * 2) * .13, math.cos(i * 2) * .13, -.3 - i * .08) for i in range(5)).c(b)
        return one("bolt", core + (tail if e != "lightning" else Mesh()), "spin", [(i * .15, (0, 0, 90 * i)) for i in range(5)])
    if s == "orb":
        m = ico(.2, 2).c(a) + torus(.32, .018, 24, 4).rx(25).c(b) + torus(.32, .018, 24, 4).rx(-50).rz(40).c(b) + sum(ico(.035, 0).at(*(v * .36)) for v in sph(8)).c(c)
        return one("orb", m.at(0, .4, 0), "spin", SPIN, (0, .4, 0))
    if s == "circle":
        g = 6 if e in ("arcane", "ice", "water") else 5 if e in ("fire", "shadow") else 4
        P = [(math.cos(q) * .78, 0, math.sin(q) * .78) for q in np.linspace(0, math.tau, g + 1)[:-1]]
        st = 2 if g > 4 else 1
        m = (pipe(1.0, .94, .03, 32) + pipe(.84, .8, .03, 32)).c(a) + sum(beam(P[i], P[(i + st) % g], .035, .03) for i in range(g)).at(0, .015, 0).c(b) + pipe(.3, .26, .03, 20).c(a)
        m += sum((box(.02, .03, .09) + box(.06, .03, .02).at(0, 0, (.03, -.03, 0)[i % 3])).at(0, 0, .89).ry(i * 30) for i in range(12)).c(b) + extrude(star(4, .16, .06), .03).rx(-90).at(0, .015, 0).c(c)
        return one("rune", m, "spin", [(i, (0, 90 * i, 0)) for i in range(5)])
    if s == "slash":
        def crescent(r, w, y, a0, a1, h=.02):
            t = np.linspace(a0, a1, 19)
            o = [(math.sin(q) * r, math.cos(q) * r) for q in t]
            i = [(math.sin(q) * (r - w * math.sin(math.pi * (q - a0) / (a1 - a0)) ** .8), math.cos(q) * (r - w * math.sin(math.pi * (q - a0) / (a1 - a0)) ** .8)) for q in t[1:-1]]
            return poly(o + i[::-1], h).rx(90).at(0, y, 0)
        return one("slash", crescent(1.2, .42, 0, -1.4, 1.4).c(a) + crescent(1.22, .16, .004, -1.2, 1.2, .034).c(b) + sum(ico(.035, 0).at(math.sin(q) * 1.32, .02, math.cos(q) * 1.32) for q in (-1, -.5, .1, .6, 1.1)).c(c), "swing", [(0, (0, -80, 0)), (.18, (0, 60, 0))])
    if s == "shield":
        gl = {"fire": "glass_amber", "ice": "glass_blue", "lightning": "glass_amber", "poison": "glass_green", "arcane": "glass_purple", "holy": "glass", "shadow": "glass_dark", "water": "glass_blue"}[e]
        return one("shield", ico(1.0, 2).at(0, 1, 0).c(gl) + torus(1.02, .025, 32, 4).at(0, 1, 0).c(a) + torus(1.02, .02, 32, 4).rx(60).at(0, 1, 0).c(b) + torus(1.02, .02, 32, 4).rx(-60).at(0, 1, 0).c(b), "spin", SPIN, (0, 1, 0))
    if s == "aura":
        m = sum(rod((math.sin(q) * .55, 0, math.cos(q) * .55), (math.sin(q + .3) * .6, h, math.cos(q + .3) * .6), .07, 5, .004).c(a if i % 2 else c) for i, (q, h) in enumerate(zip(np.linspace(0, math.tau, 13)[:-1], (.9, .5, .7, 1.1, .6, .8) * 2))) + pipe(.62, .5, .03, 24).c(b)
        m += sum(ico(.035, 0).at(math.sin(i * 2.4) * .5, .5 + i * .14, math.cos(i * 2.4) * .5) for i in range(9)).c(b)
        return one("aura", m, "spin", SPIN)
    g = rng(5)
    return ico(.3, 1).at(0, .5, 0).c(b) + sum(spike(v, .2, float(g.uniform(.6, 1.0)), .09, 5).at(0, .5, 0).c((a, c)[i % 2]) for i, v in enumerate(sph(22, 1))) + sum(ico(.05, 0).at(v[0] * .85, .5 + v[1] * .85, v[2] * .85) for v in sph(12, 4)).c(b) + pipe(.8, .72, .03, 24).at(0, .5, 0).c(a)


@model("vfx gun projectile beam weapon effect", v={n: dict(k=n) for n in ("muzzle_flash", "muzzle_flash_big", "muzzle_flash_blue", "bullet_tracer", "laser_red", "laser_green", "laser_blue", "plasma_ball", "beam_red", "beam_blue", "beam_heal", "rocket_trail", "thruster_flame", "thruster_blue", "lightning_strike", "lightning_chain", "electric_ball", "flame_jet", "tractor_beam", "scan_cone", "target_lock", "hologram_base", "portal_swirl", "black_hole_fx", "force_wall", "sonic_wave", "net_shot", "spark_ring")}, limit=5000)
def shot(k):
    if k.startswith("muzzle"):
        c, d, w = ("glow_blue", "glow_cyan", "glow_white") if k.endswith("blue") else ("glow_orange", "glow_yellow", "glow_white")
        s = 1.8 if k.endswith("big") else 1
        return (cone(.1, .5, 6).rx(90).c(d) + sum(cone(.06, .3, 5).rx(90 - 55).at(0, 0, .04).rz(a) for a in range(0, 360, 72)).c(c) + ico(.08, 1).at(0, 0, .04).c(w)).sc(s)
    if k == "bullet_tracer":
        return rod((0, 0, -.8), (0, 0, .1), .003, 5, .02).c("glow_yellow") + cone(.02, .08, 6).rx(90).at(0, 0, .1).c("brass")
    if k.startswith("laser"):
        return cyl(.03, 1.0, 8).at(0, -.5, 0).rx(90).c({"red": "glow_red", "green": "glow_green", "blue": "glow_blue"}[k[6:]]) + cyl(.014, 1.06, 6).at(0, -.53, 0).rx(90).c("glow_white")
    if k in ("plasma_ball", "electric_ball"):
        c, d = ("glow_green", "glow_white") if k == "plasma_ball" else ("glow_blue", "glow_cyan")
        arcs = Mesh()
        for v in sph(10):
            t = np.cross(v, (.3, .9, .2))
            t = t / np.linalg.norm(t)
            arcs += tube([tuple(v * .18), tuple(v * .26 + t * .05), tuple(v * .3 - t * .04), tuple(v * (.4 if k == "electric_ball" else .3))], [.018, .016, .012, .002], 3)
        return one("ball", ico(.18, 2).c(c) + ico(.11, 1).at(.06, .06, .08).c(d) + arcs.c(d), "spin", [(i * .2, (90 * i, 45 * i, 0)) for i in range(5)])
    if k.startswith("beam"):
        c, d = {"red": ("glow_red", "glow_orange"), "blue": ("glow_blue", "glow_cyan"), "heal": ("glow_green", "glow_white")}[k[5:]]
        tw = lambda p: tube([(math.sin(t * 6 + p) * .13, math.cos(t * 6 + p) * .13, t) for t in np.linspace(0, 4, 41)], .02, 4)
        return cyl(.07, 4, 10).rx(90).c(c) + (tw(0) + tw(math.pi)).c(d) + ico(.18, 1).c(d) + extrude(star(8, .34, .12), .05).at(0, 0, 4).c(d)
    if k in ("rocket_trail", "thruster_flame", "thruster_blue"):
        c = ("glow_blue", "glow_cyan", "glow_white") if k.endswith("blue") else ("glow_red", "glow_orange", "glow_yellow")
        m = lathe([(.1, 0), (.17, -.2), (.12, -.7), (0, -1.2)][::-1], 10).c(c[0]) + cone(.075, .3, 8).rx(180).at(0, .02, 0).c(c[2])
        m = m + torus(.13, .03, 12, 4).at(0, -.3, 0).c(c[1]) + torus(.1, .025, 12, 4).at(0, -.6, 0).c(c[1])
        m = m.rx(90)
        if k == "rocket_trail":
            g = rng(4)
            m += sum(ico(.1 + i * .03, 1).at(float(g.uniform(-.08, .08)), float(g.uniform(-.08, .08)), -1.0 - i * .24).c("white" if i % 2 else "lightgray") for i in range(9))
        return m
    if k in ("lightning_strike", "lightning_chain"):
        g = rng(3)
        n = 9
        L = 6.0 if k == "lightning_strike" else 3.0
        P = [(float(g.uniform(-.3, .3)) * (0 < i < n), L * (1 - i / n), float(g.uniform(-.2, .2)) * (0 < i < n)) for i in range(n + 1)]
        m = tube(P, [.09] * n + [.02], 4).c("glow_yellow") + tube([(x, y, z + .02) for x, y, z in P], [.045] * n + [.01], 4).c("glow_white")
        for i in (2, 4, 6):
            x, y, z = P[i]
            s = 1 if i % 4 else -1
            m += tube([(x, y, z), (x + .3 * s, y - .3, z), (x + .35 * s, y - .6, z + .1), (x + .65 * s, y - .85, z)], [.05, .04, .03, .003], 3).c("glow_yellow")
        return m + pipe(.7, .6, .03, 20).c("glow_yellow") + sum(spike((math.sin(a), .5, math.cos(a)), .1, .6, .04) for a in np.linspace(0, math.tau, 9)[:-1]).c("glow_white") if k == "lightning_strike" else (m.at(0, -L / 2, 0).rx(90).at(0, 0, L / 2) + ico(.14, 0).c("glow_white") + ico(.14, 0).at(0, 0, L).c("glow_white"))
    if k == "flame_jet":
        g = rng(6)
        return sum(ico(.08 + i * .035, 1).at(float(g.uniform(-.05, .05)) * i * .5, float(g.uniform(-.04, .06)) * i * .5, .1 + i * .2).c(("glow_white", "glow_yellow", "glow_yellow", "glow_orange", "glow_orange", "glow_orange", "glow_red", "glow_red", "darkgray", "gray")[i]) for i in range(10)) + sum(spike((math.sin(a) * .22, math.cos(a) * .22, 1), .3, 1.5, .06) for a in np.linspace(0, math.tau, 7)[:-1]).c("glow_orange")
    if k in ("tractor_beam", "scan_cone"):
        gl, c = ("glass_green", "glow_green") if k == "tractor_beam" else ("glass_blue", "glow_cyan")
        return one("beam", lathe([(1.0, 0), (.25, 3), (.23, 3), (.98, 0), (1.0, 0)], 20, True).c(gl) + sum(torus(1.0 - y * .25, .025, 24, 4).at(0, y, 0) for y in (.05, .8, 1.5, 2.2)).c(c), "pulse", [(0, (0, 0, 0)), (.6, (0, 90, 0)), (1.2, (0, 180, 0))])
    if k == "target_lock":
        return one("lock", (poly([(.3, .5), (.5, .5), (.5, .3), (.44, .3), (.44, .44), (.3, .44)], .03).mx() + (poly([(.3, -.5), (.5, -.5), (.5, -.3), (.44, -.3), (.44, -.44), (.3, -.44)], .03)).mx() + poly([(-.06, .24), (.06, .24), (0, .12)], .03)).c("glow_red") + sum(poly([(-.06, .24), (.06, .24), (0, .12)], .03).rz(a) for a in (90, 180, 270)).c("glow_red") + torus(.03, .012, 12, 4).rx(90).c("glow_red"), "spin", [(0, (0, 0, 0)), (.3, (0, 0, 90)), (.8, (0, 0, 90))])
    if k == "hologram_base":
        return cyl(.5, .1, 16, .42).c("gunmetal") + pipe(.4, .3, .11, 20).c("glow_cyan") + lathe([(.34, .1), (.55, 1.1), (.53, 1.1), (.32, .1), (.34, .1)], 20, True).c("glass_blue") + sum(torus(.36 + i * .06, .008, 24, 3).at(0, .3 + i * .27, 0) for i in range(4)).c("glow_cyan")
    if k in ("portal_swirl", "black_hole_fx"):
        c, d, e = ("glow_purple", "glow_pink", "violet") if k == "portal_swirl" else ("glow_orange", "glow_yellow", "red_dark")
        arm = lambda o, r, col: tube([(math.cos(t + o) * (.12 + t * .16), math.sin(t + o) * (.12 + t * .16), .02 * t) for t in np.linspace(0, 5, 22)], list(np.linspace(.02, r, 22)), 5).c(col)
        m = sum(arm(o, .09, col) for o, col in zip(np.linspace(0, math.tau, 5)[:-1], (c, d, c, e))) + (ico(.22, 2).c("black") if k == "black_hole_fx" else cyl(.12, .04, 16).rx(90).c("glow_white")) + torus(1.0, .05, 32, 5).rx(90).c(e)
        return one("swirl", m.at(0, 1.05, 0), "spin", [(i * .5, (0, 0, 90 * i)) for i in range(5)], (0, 1.05, 0))
    if k == "force_wall":
        return box(3, 2.2, .04).at(0, .1, 0).c("glass_blue") + (box(.16, 2.5, .16, .02).at(1.55, 0, 0)).mx().c("gunmetal") + (box(.05, 2.2, .18).at(1.47, .1, 0)).mx().c("glow_cyan") + sum(torus(.2, .012, 6, 3).rx(90).rz(30).at(x + (j % 2) * .185, .35 + j * .33, 0) for j in range(6) for x in np.arange(-1.2, 1.2, .37)).c("glow_cyan")
    if k == "sonic_wave":
        return sum(torus(.2 + i * .16, .03, 24, 5, arc=360).rx(90).sc(1, 1, .6).at(0, 0, i * .3) for i in range(4)).c("glow_white") + sum(torus(.28 + i * .16, .015, 24, 4).rx(90).at(0, 0, .15 + i * .3) for i in range(3)).c("glow_cyan")
    if k == "net_shot":
        P = lambda a, r: (math.cos(a) * r, math.sin(a) * r, -.35 * r * r)
        A = np.linspace(0, math.tau, 13)[:-1]
        return (sum(rod(P(A[i], r), P(A[(i + 1) % 12], r), .012, 3) for i in range(12) for r in (.3, .6, .9)) + sum(tube([P(a, r) for r in (0, .3, .6, .9)], .012, 3) for a in A)).c("wheat") + sum(ico(.05, 1).at(*P(a, .94)) for a in A[::2]).c("iron")
    return one("ring", torus(.6, .03, 32, 5).c("glow_yellow") + sum(spike((math.sin(a + .5), .15, math.cos(a + .5)), 0, .35, .025, 3).at(math.sin(a) * .6, 0, math.cos(a) * .6) for a in np.linspace(0, math.tau, 21)[:-1]).c("glow_orange"), "spin", [(i * .15, (0, 90 * i, 0)) for i in range(5)])


@model("vfx weather environment ambient", v={n: dict(k=n) for n in ("rain_patch", "snow_patch", "tornado", "dust_devil", "meteor", "aurora", "god_rays", "fireflies", "fog_low", "lava_splash", "ripple", "waterfall", "geyser", "ember", "campfire_flame", "torch_flame", "candle_flame", "blue_flame", "rainbow", "shooting_star")}, limit=6000)
def ambient(k):
    g = rng(len(k))
    if k == "rain_patch":
        return sum(rod((x, y, z), (x + .02, y + .28, z), .006, 3) for x, y, z in zip(*[map(float, g.uniform(a, b, 60)) for a, b in ((-1, 1), (.1, 2.6), (-1, 1))])).c("sky") + sum(pipe(.09, .075, .008, 8).at(float(x), 0, float(z)) for x, z in g.uniform(-1, 1, (12, 2))).c("sky")
    if k == "snow_patch":
        return sum(ico(float(r), 0).at(x, y, z) for r, x, y, z in zip(g.uniform(.015, .035, 70), *[map(float, g.uniform(a, b, 70)) for a, b in ((-1, 1), (.05, 2.6), (-1, 1))])).c("white")
    if k in ("tornado", "dust_devil"):
        c, d, H, R = ("gray", "darkgray", 6, 1.8) if k == "tornado" else ("sand", "wheat", 2, .6)
        r = lambda t: R * (.12 + .88 * t ** 1.6)
        m = lathe([(r(t), t * H) for t in np.linspace(0, 1, 9)] + [(r(t) * .92, t * H) for t in np.linspace(1, 0, 9)], 16, True).c(c)
        m += sum(tube([(math.sin(a + o) * r(t) * 1.04, t * H, math.cos(a + o) * r(t) * 1.04) for t, a in zip(np.linspace(0, 1, 26), np.linspace(0, 11, 26))], list(np.linspace(.03, .12, 26) * R), 4) for o in (0, 2.1, 4.2)).c(d)
        m += sum(ico(.2 * R, 1).at(math.sin(a) * R * .5, .1 * R, math.cos(a) * R * .5) for a in np.linspace(0, math.tau, 9)[:-1]).c(c)
        if k == "tornado":
            m += sum(box(.18, .05, .12).rx(i * 40).ry(i * 70).at(math.sin(i * 1.3) * r(.2 + i * .07) * 1.35, H * (.2 + i * .07), math.cos(i * 1.3) * r(.2 + i * .07) * 1.35) for i in range(10)).c("wood")
        return one("funnel", m, "spin", [(i * .3, (0, 90 * i, 0)) for i in range(5)])
    if k == "meteor":
        return (rock(.4, 2).c("charcoal") + sum(ico(.09, 0).at(*(np.array(v) * .36)) for v in sph(9)).c("lava") + sum(rod((math.sin(a) * .3, .1, math.cos(a) * .3), (math.sin(a + .4) * .12, 1.2 + .5 * (i % 3), math.cos(a + .4) * .12), .16, 5, .004).c(("glow_orange", "glow_yellow", "glow_red")[i % 3]) for i, a in enumerate(np.linspace(0, math.tau, 9)[:-1]))).rz(-30)
    if k == "aurora":
        def rib(o, h, c, z):
            P = [(x, math.sin(x * 1.1 + o) * .5 + z) for x in np.linspace(-4, 4, 25)]
            return flip(loft([[(x, 0, q - .015), (x, 0, q + .015), (x, h + .3 * math.sin(x * 2 + o), q + .015), (x, h + .3 * math.sin(x * 2 + o), q - .015)] for x, q in P])).c(c)
        return rib(0, 1.6, "glow_green", 0) + rib(1, 1.2, "glow_cyan", .7).at(0, .3, 0) + rib(2, 1.0, "glow_purple", -.7).at(0, .5, 0)
    if k == "god_rays":
        return sum(flip(loft([[(x - w, 3, -.02), (x + w, 3, -.02), (x + w, 3, .02), (x - w, 3, .02)], [(x + 1.0 - w * 2.4, 0, -.05), (x + 1.0 + w * 2.4, 0, -.05), (x + 1.0 + w * 2.4, 0, .05), (x + 1.0 - w * 2.4, 0, .05)]])).at(0, 0, z) for x, w, z in ((-1.2, .1, 0), (-.7, .16, .3), (-.1, .08, -.2), (.3, .14, .1), (.8, .07, -.1))).c("glass_amber")
    if k == "fireflies":
        return one("flies", sum(ico(.03, 1).at(x, y, z) for x, y, z in zip(*[map(float, g.uniform(a, b, 16)) for a, b in ((-.9, .9), (.2, 1.5), (-.9, .9))])).c("glow_yellow"), "drift", [(0, (0, 0, 0)), (1.5, (0, 30, 0), (0, .15, 0)), (3, (0, 0, 0))])
    if k == "fog_low":
        return sum(ico(float(r), 1).sc(1.8, .3, 1.4).at(float(x), .12, float(z)) for r, x, z in zip(g.uniform(.4, .8, 9), g.uniform(-1.4, 1.4, 9), g.uniform(-1.2, 1.2, 9))).c("white")
    if k in ("lava_splash", "geyser"):
        c, d = ("lava", "glow_yellow") if k == "lava_splash" else ("water", "white")
        H = 1 if k == "lava_splash" else 2.6
        return lathe([(.3, 0), (.16, H * .3), (.14, H * .7), (.26, H * .9), (0, H)], 11).c(c) + sum(tube([(0, H * .85, 0), (math.sin(a) * .3, H * 1.05, math.cos(a) * .3), (math.sin(a) * .55, H * .8, math.cos(a) * .55)], [.09, .07, .02], 5) for a in np.linspace(0, math.tau, 8)[:-1]).c(d) + sum(ico(.05, 1).at(math.sin(i * 2.4) * .6, H * (.4 + .06 * i), math.cos(i * 2.4) * .6) for i in range(9)).c(c) + (pipe(.7, .5, .03, 18).c(c) if k == "lava_splash" else pipe(.6, .32, .16, 12).jit(.03, 1).c("stone") + sum(ico(.2, 1).at(math.sin(a) * .55, .2, math.cos(a) * .55) for a in (0, 2, 4)).c("white"))
    if k == "ripple":
        return sum(torus(r, .015, 28, 4).sc(1, .5, 1) for r in (.2, .45, .75)).c("white")
    if k == "waterfall":
        P = lambda y: .05 + .5 * (1 - y / 3) ** .5 if y < 3 else 0
        m = flip(loft([[(-.9, y, P(y)), (-.9, y, P(y) + .08), (.9, y, P(y) + .08), (.9, y, P(y))] for y in np.linspace(0, 3, 9)])).c("water")
        return m + sum(flip(loft([[(x - .04, y, P(y) + .07), (x - .04, y, P(y) + .1), (x + .04, y, P(y) + .1), (x + .04, y, P(y) + .07)] for y in np.linspace(a, b, 5)])) for x, a, b in ((-.7, .3, 2.4), (-.4, 1, 2.9), (-.1, .2, 1.6), (.2, 1.4, 2.95), (.45, .3, 2.0), (.72, .9, 2.7))).c("white") + sum(ico(float(r), 1).at(x, .08, .65 + (i % 2) * .15) for i, (x, r) in enumerate(zip(np.linspace(-.9, .9, 9), g.uniform(.16, .26, 9)))).c("white")
    if k == "ember":
        return one("embers", sum(ico(float(r), 0).at(x, y, z).c("glow_orange" if i % 3 else "glow_yellow") for i, (r, x, y, z) in enumerate(zip(g.uniform(.01, .03, 24), *[map(float, g.uniform(a, b, 24)) for a, b in ((-.35, .35), (.05, 1.4), (-.35, .35))]))), "rise", [(0, (0, 0, 0), (0, -.1, 0)), (1, (0, 60, 0), (0, .4, 0))])
    if k.endswith("flame"):
        c = ("glow_blue", "glow_cyan", "glow_white") if k == "blue_flame" else ("glow_red", "glow_orange", "glow_yellow")
        s = {"campfire_flame": .6, "torch_flame": .28, "candle_flame": .06, "blue_flame": .4}[k]
        f = lambda h, r: lathe([(0, 0), (r * .8, h * .1), (r, h * .28), (r * .6, h * .6), (0, h)], 8)
        m = f(1.5, .5).c(c[0]) + f(1.2, .36).at(0, .02, .16).c(c[1]) + f(.8, .24).at(0, .02, .3).c(c[2])
        if k == "campfire_flame":
            m += f(1.0, .32).at(.4, 0, .05).c(c[1]) + f(.9, .3).at(-.42, 0, .02).c(c[0]) + f(.7, .25).at(-.2, 0, .4).c(c[1]) + f(.6, .22).at(.2, 0, -.35).c(c[0])
        return one("flame", m.sc(s), "flicker", [(0, (0, 0, 4)), (.15, (5, 30, -4)), (.3, (-4, -20, 5)), (.45, (3, 10, -3)), (.6, (0, 0, 4))])
    if k == "rainbow":
        cs = ("red", "orange", "yellow", "green", "blue", "violet")
        A = np.linspace(0, math.pi, 25)
        return sum(poly([(math.cos(a) * (3 - i * .16), math.sin(a) * (3 - i * .16)) for a in A] + [(math.cos(a) * (2.84 - i * .16), math.sin(a) * (2.84 - i * .16)) for a in A[::-1]], .1).c(c) for i, c in enumerate(cs)) + (sum(ico(r, 1).at(x, y, 0) for r, x, y in ((.45, 2.6, .25), (.35, 3.05, .2), (.35, 2.15, .15)))).mx().c("white")
    return extrude(star(5, .22, .1), .08, .015).c("glow_yellow") + sum(rod((0, y, 0), (-1.8 + abs(y), .6 + y * .4, 0), w, 4, .002) for y, w in ((0, .06), (.08, .03), (-.08, .03))).c("glow_white")
