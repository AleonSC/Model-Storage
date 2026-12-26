"""Loot, ores, bars, gems, potions, crafting stations and skilling gear for RPG and survival games."""
from kit import *

ORES = {"copper": "copper", "tin": "silver", "iron": "rust", "coal": "black", "silver": "chrome", "gold": "gold", "cobalt": "cobalt", "obsidian": "obsidian", "emerald": "glow_green", "ruby": "glow_red"}


@model("ore mining item", v={k: dict(c=v) for k, v in ORES.items()})
def ore(c):
    m = rock(.13, 4, flat=.8).c("stone_dark")
    return m + sum(ico(.035, 0).jit(.008, i).at(0, 0, .1).rx(-a).ry(b).at(0, .08, 0) for i, (a, b) in enumerate(((10, 0), (40, 70), (20, 140), (50, 200), (15, 260), (70, 320), (45, 20)))).c(c)


@model("ore mining node rock", v={**{k: dict(c=v) for k, v in ORES.items()}, "empty": dict(c=None)})
def ore_vein(c):
    m = (rock(.75, 11, flat=.9) + rock(.45, 5).at(.6, 0, .25) + rock(.4, 8).at(-.6, 0, .2)).c("stone")
    chunk = ico(.12, 0).jit(.03, 2).sc(1, .8, 1)
    return m + m.stud(chunk, 16, 7, lambda x, y, z: y > .15 and math.hypot(x, z) > .3).c(c) if c else m


@model("bar ingot smithing item", v={k: dict(c=k) for k in ("bronze", "iron", "steel", "silver", "gold", "cobalt", "obsidian", "copper")})
def ingot(c):
    return box(.1, .05, .24, .008, (.72, .88)).c(c)


@model("bar ingot smithing treasure", v={k: dict(c=k) for k in ("iron", "gold", "silver")})
def ingot_stack(c):
    i = ingot(c)
    return i.cen(3, .115) + i.cen(2, .115).at(0, .052, 0) + i.at(0, .104, 0)


CUT = {"ruby": "red", "emerald": "green", "sapphire": "blue", "topaz": "yellow", "amethyst": "purple", "diamond": "ice", "onyx": "black"}


@model("gem jewel treasure item", v={k: dict(c=v) for k, v in CUT.items()}, pivot="center")
def gem(c):
    return lathe([(0, -.05), (.05, .005), (.05, .015), (.03, .035)], 8).c(c)


@model("treasure money item", v={k: dict(c=k) for k in ("gold", "silver", "copper")}, pivot="center")
def coin(c):
    return cyl(.045, .008, 14, b=.002).rx(90).at(0, 0, -.004).c(c) + pipe(.045, .038, .012, 14).rx(90).at(0, 0, -.006).c(c) + extrude(star(5, .034, .015), .022, .006).c(c)


@model("treasure money item", v={"few": dict(n=5), "small": dict(n=24), "large": dict(n=90)}, limit=9000)
def coin_pile(n):
    g, m, R = rng(n), Mesh(), .045 * n ** .5
    c = cyl(.045, .009, 9).c("gold")
    if n > 20:
        m += cone(R * .95, R * .55, 11).jit(R * .04, 1).c("gold")
    for _ in range(n):
        d, t = R * math.sqrt(g.uniform(0, 1)), g.uniform(0, 360)
        y = (R * .55 * max(0, 1 - d / (R * .95))) if n > 20 else 0
        m += c.rx(g.uniform(0, 34) if n > 20 else g.uniform(0, 5)).at(0, y, d).ry(t)
    return m


def flask(shape):
    return {"round": [(.03, 0), (.065, .02), (.08, .07), (.06, .12), (.022, .145), (.022, .19), (.03, .2)],
            "cone": [(.085, 0), (.085, .015), (.022, .14), (.022, .19), (.03, .2)],
            "vial": [(.03, 0), (.035, .01), (.035, .15), (.022, .17), (.022, .19), (.028, .2)],
            "square": [(.06, 0), (.065, .01), (.065, .11), (.022, .14), (.022, .19), (.03, .2)]}[shape]


@model("potion alchemy item consumable", v={"health": dict(c="red"), "mana": dict(c="blue"), "stamina": dict(c="green", s="cone"), "poison": dict(c="purple", s="cone"), "speed": dict(c="yellow", s="vial"),
                                            "strength": dict(c="orange", s="square"), "invisible": dict(c="ice", s="vial"), "love": dict(c="hotpink"), "empty": dict(c=None)})
def potion(c, s="round"):
    p = flask(s)
    n = 4 if s == "square" else 10
    m = lathe(p, n).c("glass")
    if c:
        top = .1
        m += lathe([(r * .86, y + .006) for r, y in p if y < top] + [(np.interp(top, [y for _, y in p], [r for r, _ in p]) * .86, top)], n).c(c)
    return m + cyl(.02, .04, 7, .024).at(0, .185, 0).c("wood_light") + pipe(.027, .02, .012, 8).at(0, .16, 0).c("leather")


@model("magic paper item", v={"rolled": dict(k=0), "open": dict(k=1), "map": dict(k=2)})
def scroll(k):
    if k == 0:
        return (cyl(.025, .26, 9).at(0, -.13, 0).c("cream") + cyl(.028, .02, 9).at(0, -.01, 0).c("red") + cyl(.012, .32, 7).at(0, -.16, 0).c("wood_dark")).rz(90)
    m = box(.3, .004, .38).at(0, .003, 0).c("cream") + (cyl(.018, .32, 8).at(0, -.16, 0).rz(90).at(0, .018, .19) + cyl(.018, .32, 8).at(0, -.16, 0).rz(90).at(0, .018, -.19)).c("straw")
    if k == 1:
        return m + sum(box(.2 - (i % 3) * .03, .003, .008).at(0, .006, -.12 + i * .035) for i in range(7)).c("leather_dark")
    return m + slab([(-.1, -.08), (0, -.12), (.09, -.05), (.1, .08), (0, .13), (-.08, .06)], .003).at(0, .006, 0).c("moss") + sum(box(.012, .003, .02).ry(i * 25).at(-.06 + i * .025, .01, .06 - i * .02) for i in range(5)).c("leather_dark") + (box(.05, .003, .01).ry(45) + box(.05, .003, .01).ry(-45)).at(.06, .01, -.05).c("red")


@model("treasure container storage", v={"wood": dict(w="wood", m="iron"), "gold": dict(w="maroon", m="gold"), "dark": dict(w="wood_dark", m="gunmetal"), "full": dict(w="wood", m="gold", loot=1)})
def chest(w, m, loot=0):
    b = (pipe4(.8, .4, .5, .05)).c(w) + box(.72, .05, .42).c(w) + (box(.06, .41, .52, .01).at(.3, 0, 0).mx() + box(.82, .05, .52, .01).at(0, .36, 0)).c(m)
    arch = [(-.25, 0)] + [(-x, y) for x, y in arc2(.25, 0, 180, 6, ry=.2)][1:-1] + [(.25, 0)]
    lid = extrude(arch, .8).ry(90).c(w) + extrude([(x * 1.04, y * 1.06) for x, y in arch], .06).ry(90).at(.3, 0, 0).mx().c(m) + box(.82, .04, .52, .01).c(m) + box(.1, .12, .03, .01).at(0, -.06, .255).c("gold")
    o = Obj(b)
    if loot:
        g = rng(3)
        o.body += sum(cyl(.045, .009, 8).rx(g.uniform(0, 40)).ry(g.uniform(0, 360)).at(g.uniform(-.3, .3), .37 + g.uniform(0, .07), g.uniform(-.16, .16)) for _ in range(60)).c("gold") + box(.72, .3, .42).c("gold") + gem("red").at(.1, .49, .05) + gem("green").at(-.15, .49, 0) + gem("blue").at(.0, .48, .12)
        lid = lid.at(0, 0, .25).rx(-105).at(0, 0, -.25)
    o.node("lid", lid.at(0, .4, 0), (0, .4, -.25))
    if not loot:
        o.anim("open", {"lid": [(0, (0, 0, 0)), (.4, (-115, 0, 0)), (.55, (-105, 0, 0))]})
    return o


def pipe4(w, h, d, t):
    """Open rectangular tub."""
    return (box(w, h, t).at(0, 0, d / 2 - t / 2).mz() + box(t, h, d - 2 * t).at(w / 2 - t / 2, 0, 0).mx())


@model("key item lock", v={"gold": dict(c="gold"), "silver": dict(c="silver"), "rusty": dict(c="rust"), "skull": dict(c="bone", k=1)}, pivot="center")
def key(c, k=0):
    top = torus(.03, .008, 12, 5).rx(90).at(0, .08, 0) if not k else ico(.03, 1).sc(1, 1.1, 1).at(0, .08, 0)
    m = top + cyl(.007, .13, 7).at(0, -.08, 0) + (box(.03, .012, .008).at(.017, -.078, 0) + box(.022, .012, .008).at(.014, -.052, 0)) + cyl(.012, .012, 7).at(0, .04, 0)
    return m.c(c) + (ico(.009, 0).at(.012, .083, .025).mx().c("black") if k else Mesh())


@model("container item", v={"small": dict(k=0), "gold": dict(k=0, g=1), "backpack": dict(k=1), "grain": dict(k=2)})
def bag(k, g=0):
    if k == 1:
        return sect([(-.1, 0, .42, .3, .26), (.06, 0, .44, .32, .26), (.12, .03, .36, .28, .2)]).c("leather") + sect([(.02, .28, .46, .33, .27), (.14, .26, .43, .31, .24)]).c("leather_dark") + box(.2, .16, .07, .02).at(0, .04, .14).c("leather_dark") + cyl(.06, .36, 8).at(0, -.18, 0).rz(90).at(0, .5, -.02).c("olive") + box(.04, .05, .02).at(0, .25, .15).c("brass")
    m = lathe([(.08, 0), (.12, .05), (.115, .12), (.045, .19), (.04, .2), (.07, .25)], 9).jit(.004, 2).c("leather" if k == 0 else "straw") + torus(.045, .009, 9, 5).at(0, .195, 0).c("wood_dark" if k == 0 else "wood")
    if k == 2:
        m = m.sc(2.2, 2.4, 2.2)
    if g:
        m += extrude(star(4, .03, .013), .01).at(0, .1, .118).c("gold") + sum(cyl(.03, .008, 8).at(x, 0, z) for x, z in ((.15, .06), (.13, .12), (-.14, .09))).c("gold")
    return m


@model("magic rune stone item", v={"fire": dict(g="glow_orange", k=0), "water": dict(g="glow_blue", k=1), "earth": dict(g="glow_green", k=2), "air": dict(g="glow_white", k=3), "death": dict(g="glow_red", k=4), "chaos": dict(g="glow_purple", k=5)})
def rune(g, k):
    s = lathe([(.05, 0), (.075, .012), (.075, .028), (.05, .04)], 9).jit(.004, k).c("stone_light")
    ln = [[(-.03, -.03), (0, .035), (.03, -.03)], [(-.035, 0), (-.01, .02), (.01, -.02), (.035, 0)], [(-.03, .03), (.03, .03), (0, -.035), (-.03, .03)], [(-.03, .015), (.03, .015), (-.02, -.015), (.02, -.015)], [(0, .04), (0, -.04), (0, .01), (.025, .01), (-.025, .01)], [(-.03, -.03), (.03, .03), (0, 0), (-.03, .03), (.03, -.03)]][k]
    return s + sum(beam((a[0], .041, -a[1]), (b[0], .041, -b[1]), .009, .006) for a, b in zip(ln, ln[1:])).c(g)


@model("jewelry magic item", v={"ruby": dict(g="red"), "sapphire": dict(g="blue"), "emerald": dict(g="green"), "plain": dict(g=None)}, pivot="center")
def ring(g):
    return torus(.012, .0025, 16, 6).rx(90).c("gold") + (lathe([(0, 0), (.005, .005), (.0035, .008)], 6).at(0, .013, 0).c(g) if g else Mesh())


@model("jewelry magic item", v={"ruby": dict(g="red"), "sapphire": dict(g="blue"), "holy": dict(g="glow_yellow"), "skull": dict(g="bone")}, pivot="center")
def amulet(g):
    ch = tube([(math.sin(a) * .085, .1 - math.cos(a) * .11, 0) for a in np.linspace(.12, math.tau - .12, 18)], .004, 5).c("gold")
    return ch + cyl(.028, .01, 10).rx(90).at(0, -.035, -.005).c("gold") + ico(.018, 1).sc(1, 1.2, .8).at(0, -.035, .006).c(g)


@model("royal jewelry head", v={"king": dict(c="gold", g="red"), "queen": dict(c="silver", g="blue"), "bone": dict(c="bone", g="glow_green")})
def crown(c, g):
    m = pipe(.1, .092, .05, 16) + extrude([(-.018, 0), (.018, 0), (0, .06)], .008).at(0, .05, .095).rad(8) + ico(.009, 0).at(0, .112, .095).rad(8)
    return m.c(c) + ico(.012, 0).at(0, .025, .1).rad(8, start=22.5).c(g)


@model("food fish item raw cooked", v={"trout": dict(c="moss"), "tuna": dict(c="blue_dark"), "salmon": dict(c="salmon"), "cooked": dict(c="meat_cooked"), "burnt": dict(c="black"), "golden": dict(c="gold")})
def fish_item(c):
    b = sect([(.2, .035, .045, .01), (.13, .015, .075, .045), (.02, 0, .1, .06), (-.1, .025, .075, .035), (-.15, .035, .06, .012)], .3).c(c).cif("cream" if c not in ("black", "meat_cooked", "gold") else c, lambda x, y, z: y < .025)
    return b + extrude([(0, 0), (-.07, .05), (-.05, 0), (-.07, -.05)], .008).ry(-90).at(0, .047, -.145).c(c) + extrude([(-.04, 0), (.05, 0), (-.02, .04)], .006).ry(-90).at(0, .095, .0).c(c) + ico(.008, 0).at(.022, .055, .145).mx().c("white")


@model("tool fishing skilling", v={"rod": dict(k=0), "net": dict(k=1), "harpoon": dict(k=2)}, pivot="grip")
def fishing(k):
    if k == 0:
        return tube([(0, -.25, 0), (0, .5, 0), (.05, 1.2, 0), (.2, 1.75, 0)], [.014, .011, .007, .003], 6).c("wood") + cyl(.017, .28, 7).at(0, -.26, 0).c("leather_dark") + cyl(.03, .03, 9).rx(90).at(.03, .08, 0).c("iron") + rod((.2, 1.75, 0), (.2, .7, 0), .0015, 3).c("white") + ico(.02, 1).at(.2, .7, 0).c("red") + torus(.01, .002, 6, 4, 220).rx(90).at(.2, .62, 0).c("steel")
    if k == 1:
        m = cyl(.012, .8, 6).at(0, -.3, 0).c("wood") + torus(.16, .009, 14, 5).rx(90).at(0, .66, 0).c("wood_dark")
        return m + sum(tube([(math.sin(a) * .16, .66 + math.cos(a) * .16, 0), (math.sin(a) * .1, .62 + math.cos(a) * .1, -.16), (0, .6, -.24)], .003, 3) for a in np.linspace(0, math.tau, 13)[:-1]).c("cream") + torus(.105, .003, 12, 3).rx(90).at(0, .625, -.15).c("cream")
    return cyl(.014, 1.3, 7).at(0, -.6, 0).c("wood") + extrude([(-.012, 0), (.012, 0), (.012, .12), (.04, .08), (0, .25), (-.04, .08), (-.012, .12)], .014, .004).at(0, .68, 0).c("iron") + torus(.025, .005, 10, 4).rx(90).at(0, -.62, 0).c("cream")


@model("tool held crafting", v={"hammer": dict(k=0), "shovel": dict(k=1), "hoe": dict(k=2), "sickle": dict(k=3), "saw": dict(k=4), "chisel": dict(k=5), "tongs": dict(k=6), "needle": dict(k=7)}, pivot="grip")
def tool(k):
    if k == 0:
        return cyl(.013, .32, 7).at(0, -.1, 0).c("wood") + box(.045, .045, .13, .008).at(0, .19, 0).c("iron")
    if k == 1:
        return cyl(.015, 1.0, 7).at(0, -.45, 0).c("wood") + cyl(.014, .14, 6).at(0, -.07, 0).rz(90).at(0, -.45, 0).c("wood_dark") + loft([[(-w, y, z), (w, y, z), (w, y, z + .008), (-w, y, z + .008)] for y, w, z in ((.5, .09, 0), (.72, .1, .02), (.82, .05, .015), (.86, .005, .01))]).c("iron")
    if k == 2:
        return cyl(.014, 1.2, 7).at(0, -.5, 0).c("wood") + box(.16, .012, .1, .003).rx(12).at(0, .67, .06).c("iron") + box(.03, .05, .04).at(0, .65, .0).c("iron")
    if k == 3:
        return cyl(.015, .15, 7).at(0, -.08, 0).c("wood") + extrude(arc2(.15, -90, 130, 12, 0, .2) + arc2(.125, 125, -80, 12, -.005, .205), .008, .003).c("steel")
    if k == 4:
        return extrude([(-.03, -.05), (.03, -.05), (.04, .06), (-.04, .06)], .025, .006).c("wood") + extrude([(-.035, .06), (.05, .06), (.05, .5), (.0, .5)] + [(-.0365 + .036 * (y - .06) / .44 - (.012 if i % 2 else 0), y) for i, y in enumerate(np.linspace(.49, .07, 25))], .004).c("steel")
    if k == 5:
        return cyl(.014, .1, 7, .018).at(0, -.05, 0).c("wood_light") + box(.02, .13, .006, .001).at(0, .05, 0).c("steel")
    if k == 6:
        return tube([(.03, -.25, 0), (.02, 0, 0), (-.012, .1, 0), (-.03, .2, 0), (0, .28, 0)], .007, 5).mx().c("gunmetal") + cyl(.012, .025, 7).rx(90).at(0, .085, -.012).c("iron")
    return cone(.003, .08, 6).c("steel") + torus(.004, .0012, 8, 4).rx(90).at(0, -.003, 0).c("steel")


@model("wood item resource", v={"single": dict(n=1), "bundle": dict(n=5)})
def logs(n):
    L = cyl(.07, .7, 8).at(0, -.35, 0).rz(90).c("bark").cif("wood_light", lambda x, y, z: abs(x) > .349)
    if n == 1:
        return L.at(0, .07, 0)
    return L.at(0, .07, 0).cen(3, 0, 0, .14).at(0, 0, 0) + L.at(0, .19, .07).mz()


@model("wood item resource building", v={"planks": dict(k=0), "bricks": dict(k=1), "cloth": dict(k=2), "rope": dict(k=3), "hide": dict(k=4), "feather": dict(k=5), "bone": dict(k=6), "string": dict(k=7)})
def material(k):
    if k == 0:
        return box(.9, .04, .16, .004).cen(3, 0, 0, .17).rep(2, 0, .045, 0).c("plank") + box(.9, .04, .16, .004).ry(8).at(0, .09, 0).c("wood_light")
    if k == 1:
        b = box(.2, .07, .1, .006)
        return (b.cen(3, .21).rep(1) + b.cen(3, .21).at(0, 0, .11) + b.cen(2, .21).at(0, .072, .05) + b.ry(20).at(0, .144, .05)).c("brick")
    if k == 2:
        return (cyl(.07, .5, 10).at(0, -.25, 0).rz(90).at(0, .07, 0).c("red") + cyl(.07, .5, 10).at(0, -.25, 0).rz(90).at(0, .07, .15).c("blue") + cyl(.07, .5, 10).at(0, -.25, 0).rz(90).at(0, .195, .075).c("cream"))
    if k == 3:
        return sum(torus(.14 - i % 2 * .02, .022, 14, 5).at(0, .022 + i * .036, 0) for i in range(4)).c("straw") + rod((.14, .02, 0), (.2, .02, .22), .02, 5).c("straw")
    if k == 4:
        return slab([(-.1, -.4), (.1, -.4), (.18, -.25), (.38, -.34), (.4, -.24), (.25, -.1), (.25, .15), (.42, .3), (.33, .38), (.14, .26), (.05, .42), (-.05, .42), (-.14, .26), (-.33, .38), (-.42, .3), (-.25, .15), (-.25, -.1), (-.4, -.24), (-.38, -.34), (-.18, -.25)], .02, .006).c("wood")
    if k == 5:
        return slab([(0, -.12), (.02, -.07), (.03, .02), (.015, .1), (0, .12), (-.02, .06), (-.022, -.05)], .003).c("white") + rod((0, .003, .16), (0, .003, -.1), .002, 4).c("cream")
    if k == 6:
        return (cyl(.014, .18, 7).at(0, -.09, 0) + ico(.022, 1).at(.014, .1, 0).mx() + ico(.022, 1).at(.014, -.1, 0).mx()).rx(90).at(0, .02, 0).c("bone")
    return cyl(.03, .08, 8).c("wood_light") + sum(torus(.032, .005, 9, 4).at(0, .015 + i * .009, 0) for i in range(6)).c("red")


@model("station smithing crafting", v={"": {}, "stump": dict(s=1)})
def anvil(s=0):
    a = (box(.34, .08, .24, .015, .85) + box(.16, .16, .13, .01).at(0, .08, 0) + box(.46, .12, .17, .012).at(0, .22, 0)).c("gunmetal") + lathe([(.08, 0), (.05, .15), (0, .24)], 7).sc(1, 1, .75).rz(-90).at(.22, .285, 0).c("gunmetal")
    return a.at(0, .42, 0) + cyl(.27, .42, 9, .25).c("bark").ctop("wood_light", .9) if s else a


@model("station smithing crafting fire", limit=2500)
def furnace():
    m = box(1.4, 1.3, 1.2, .06, .9).c("cobble") + box(.7, 1.2, .7, .04, .75).at(0, 1.25, -.1).c("cobble") + box(.6, .1, .6, .02).at(0, 2.42, -.1).c("stone_dark")
    m += extrude(archway(.95, .85, .6, .62, 8), .16, .02).at(0, .15, .56).c("stone_dark") + extrude(arc2(.29, 0, 180, 8, 0, .3) + [(-.29, 0), (.29, 0)], .05).at(0, .17, .56).c("glow_orange") + sum(rock(.09, i, sub=0).at(-.2 + i * .13, .17, .62) for i in range(4)).c("charcoal")
    return m + sum(box(.28, .13, .05, .01).at(x, y, .6 - y * .045) for x, y in ((-.5, .95), (.45, 1.05), (.52, .3), (-.52, .4))).c("stone")


@model("station crafting", v={"wood": dict(k=0), "alchemy": dict(k=1), "enchanting": dict(k=2), "loom": dict(k=3)}, limit=3000)
def workbench(k):
    t = (box(1.5, .08, .75, .01).at(0, .8, 0) + box(.09, .8, .09).at(.65, 0, .28).mx().mz() + box(1.25, .05, .5).at(0, .22, 0)).c("wood")
    if k == 0:
        return t + (box(.12, .1, .2, .01).at(.6, .88, .2)).c("iron") + box(.5, .03, .12).ry(15).at(-.3, .88, 0).c("wood_light") + tool(0).rz(90).ry(30).at(.2, .9, -.1) + tool(4).rx(90).ry(70).at(-.1, .9, .2)
    if k == 1:
        return t + potion("red").at(-.55, .88, .1) + potion("green", "cone").at(-.3, .88, -.15) + potion("purple", "vial").at(.6, .88, -.2) + lathe([(.05, 0), (.11, .05), (.12, .1), (.1, .1), (.09, .05), (0, .04)], 9).at(.3, .88, .1).c("stone_light") + rod((.3, .93, .1), (.4, 1.08, .15), .015, 6).c("stone") + spell_open().at(0, .88, .15)
    if k == 2:
        return box(1.1, .9, .7, .04, .85).c("obsidian") + box(1.1, .06, .75, .015).at(0, .9, 0).c("maroon") + spell_open().sc(1.3).at(0, 1.15, 0).rx(0) + crystal(.05, .3).at(.4, .96, .2).mx().c("glow_purple") + torus(.32, .01, 20, 4).at(0, .97, 0).c("glow_cyan")
    m = (box(.08, 1.5, .08).at(.55, 0, 0).mx() + box(.1, .06, .6).at(.55, 0, 0).mx() + cyl(.04, 1.2, 8).at(0, -.6, 0).rz(90).rep(2, 0, .95, 0).at(0, .45, 0)).c("wood")
    return m + sum(rod((x, .45, .04), (x, 1.4, .04), .006, 3) for x in np.linspace(-.42, .42, 18)).c("cream") + box(.86, .4, .02).at(0, .47, .04).c("red") + (box(.86, .05, .024).at(0, .6, .04) + box(.86, .03, .024).at(0, .72, .04)).c("gold")


def crystal(r, h):
    return lathe([(r * .7, 0), (r, h * .65), (0, h)], 6)


def spell_open():
    return loft([[(0, 0, z), (.02, .03, z), (.1, .035, z), (.16, .015, z), (.16, 0, z)] for z in (-.11, .11)]).mx().at(0, .01, 0).c("cream") + box(.34, .012, .24, .004).c("maroon")


@model("station cooking fire camp", v={"unlit": dict(f=0), "lit": dict(f=1), "cooking": dict(f=2)}, limit=2500)
def campfire(f):
    m = sum(rock(.11, i, sub=0).at(0, 0, .42).ry(i * 36) for i in range(10)).c("stone") + cyl(.36, .03, 10).c("charcoal")
    m += cyl(.05, .55, 6).rx(62).at(0, .04, -.22).rad(5).c("bark")
    if f:
        m += lathe([(.12, .05), (.18, .15), (.1, .38), (0, .62)], 6).jit(.025, 1).c("glow_orange") + lathe([(.08, .1), (.11, .2), (0, .45)], 5).at(.02, .02, .08).c("glow_yellow")
    if f == 2:
        m += (rod((-.6, 0, .0), (-.55, .95, 0), .025, 5) + rod((.6, 0, 0), (.55, .95, 0), .025, 5) + rod((-.7, .93, 0), (.7, .93, 0), .02, 5)).c("wood") + lathe([(0, 0), (.13, .02), (.18, .12), (.16, .24), (.19, .26), (.14, .24), (0, .2)], 10).at(0, .55, 0).c("gunmetal") + cyl(.15, .02, 10).at(0, .76, 0).c("pumpkin") + torus(.16, .008, 10, 4, 180).rx(-90).at(0, .78, 0).c("gunmetal")
    return m


@model("station alchemy witch cooking", v={"green": dict(c="glow_green"), "purple": dict(c="glow_purple"), "stew": dict(c="pumpkin"), "empty": dict(c=None)})
def cauldron(c):
    m = lathe([(.0, .08), (.28, .12), (.42, .32), (.4, .55), (.34, .64), (.4, .7), (.36, .7), (.3, .62), (.34, .5), (0, .3)], 12).c("gunmetal") + cone(.05, .16, 6).rx(180).at(0, .17, .28).rad(3).c("gunmetal") + torus(.08, .014, 8, 5).rx(90).ry(90).at(.44, .5, 0).mx().c("iron")
    if c:
        m += cyl(.35, .04, 12).at(0, .54, 0).c(c) + sum(ico(r, 1).at(x, .59, z) for r, x, z in ((.05, .1, .1), (.035, -.12, .05), (.06, -.05, -.15), (.03, .18, -.08))).c(c)
    return m


@model("magic portal teleport", v={"blue": dict(g="glow_blue"), "purple": dict(g="glow_purple"), "green": dict(g="glow_green"), "red": dict(g="glow_red")})
def waystone(g):
    return lathe([(.8, 0), (.75, .15), (.55, .15), (.55, .28), (.5, .3)], 8).c("stone_dark") + torus(.65, .015, 24, 4).at(0, .16, 0).c(g) + lathe([(.0, 0), (.22, .3), (.2, 1.2), (0, 1.65)], 6).at(0, .45, 0).c(g) + rock(.12, 2, sub=0).at(.6, .6, 0).rad(3).c("stone")


@model("book item", v={"red": dict(c="red_dark"), "blue": dict(c="blue_dark"), "green": dict(c="pine"), "stack": dict(c=None)})
def book(c):
    def one(c):
        return (box(.16, .008, .22, .002).c(c) + box(.16, .008, .22, .002).at(0, .037, 0).c(c) + box(.012, .045, .22, .003).at(-.078, 0, 0).c(c) + box(.145, .03, .205).at(.0, .008, 0).c("cream") + box(.06, .002, .06).ry(45).at(0, .045, 0).c("gold"))
    return one(c) if c else one("red_dark") + one("blue_dark").ry(12).at(0, .046, 0) + one("pine").ry(-20).at(.01, .092, 0)
