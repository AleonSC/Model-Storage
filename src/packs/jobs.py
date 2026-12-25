"""Trades and industry: hand tools, power tools, workshop machines, factory parts, science lab and clinic. For crafting, simulator, builder, hospital and factory games. Hand tools have their origin at the grip and point up; power tools point along +Z."""
from font import text
from kit import *

Z0 = (0, 0, 0)
spin = lambda axis, sec, turns=1: [(i * sec / 4, tuple(90 * i * turns * a for a in axis)) for i in range(5)]
legs = lambda w, d, h, t=.05: (box(t, h, t).at(w / 2 - t / 2, 0, d / 2 - t / 2)).mx().mz()


@model("tool hand craft repair workshop", v={n: dict(k=n) for n in ("claw_hammer", "sledgehammer", "rubber_mallet", "screwdriver_flat", "screwdriver_phillips", "adjustable_wrench", "spanner", "pipe_wrench", "pliers", "wire_cutters", "handsaw", "hacksaw", "wood_chisel", "file", "crowbar", "utility_knife", "paint_roller", "paint_brush", "brick_trowel", "clamp", "hex_key", "plunger", "caulk_gun", "hand_drill", "scraper", "socket_wrench", "hatchet", "soldering_iron", "stud_finder")}, pivot="grip")
def tool(k):
    grip = lambda c, h=.13, r=.017, y=-.06: lathe([(0, y), (r, y), (r * .85, y + h * .5), (r, y + h), (0, y + h)], 8).c(c)
    shaft = lambda c, y0, y1, r=.008: cyl(r, y1 - y0, 6).at(0, y0, 0).c(c)
    if k == "claw_hammer":
        return grip("red", .15) + shaft("silver", .08, .26, .01) + cyl(.02, .035, 10).rx(90).at(0, .27, .035).c("steel") + box(.024, .028, .06).at(0, .256, .01).c("steel") + (tube([(.006, .27, -.015), (.011, .272, -.05), (.014, .25, -.085)], [.011, .009, .003], 5)).mx().c("steel")
    if k == "sledgehammer":
        return cyl(.018, .8, 8, .016).at(0, -.25, 0).c("wood") + cyl(.022, .16, 8).at(0, -.26, 0).c("black") + extrude(ngon(8, .05), .2, .008).at(0, .56, 0).c("gunmetal")
    if k == "rubber_mallet":
        return grip("wood", .16) + shaft("wood", .09, .22, .011) + cyl(.038, .1, 14).rx(90).at(0, .25, -.05).c("black")
    if k.startswith("screwdriver"):
        c = "red" if k.endswith("flat") else "yellow"
        return lathe([(0, -.05), (.013, -.05), (.018, -.03), (.014, .02), (.018, .05), (.01, .06), (0, .06)], 8).c(c) + (box(.004, .08, .012).at(.015, -.035, 0)).rad(4).c("black") + shaft("silver", .06, .2, .005) + (extrude([(-.005, 0), (.005, 0), (.008, .02), (-.008, .02)], .003).at(0, .195, 0) if k.endswith("flat") else cone(.007, .02, 4).at(0, .195, 0) + cyl(.007, .006, 6).at(0, .19, 0)).c("steel")
    if k == "adjustable_wrench":
        return extrude([(-.012, -.1), (.012, -.1), (.014, .1), (.03, .13), (.036, .175), (.02, .2), (.012, .155), (-.012, .15), (-.022, .2), (-.036, .18), (-.03, .13), (-.014, .1)], .012, .002).c("steel") + cyl(.008, .02, 8).rz(90).at(.01, .13, 0).c("gunmetal") + cyl(.006, .014, 8).at(0, -.085, 0).c("black")
    if k == "spanner":
        jaw = [(-.011, 0), (.011, 0), (.026, .02), (.027, .045), (.013, .062), (.01, .032), (-.01, .032), (-.013, .062), (-.027, .045), (-.026, .02)]
        return box(.018, .2, .008, .002).at(0, -.1, 0).c("silver") + extrude(jaw, .011, .002).rz(-12).at(0, .09, 0).c("silver") + pipe(.024, .013, .011, 12).at(0, -.0055, 0).rx(90).at(0, -.115, 0).c("silver")
    if k == "pipe_wrench":
        return extrude([(-.012, -.13), (.012, -.13), (.015, .1), (.018, .15), (-.014, .15), (-.014, .1)], .02, .003).c("red") + box(.05, .02, .022, .003).at(.012, .15, 0).c("steel") + extrude([(.028, .19), (.04, .19), (.04, .24), (-.03, .25), (-.032, .22), (.02, .215)], .02, .003).c("steel") + box(.012, .13, .014).at(.038, .08, 0).c("steel") + cyl(.015, .02, 10).at(.036, .12, 0).c("gunmetal")
    if k in ("pliers", "wire_cutters"):
        c = "blue" if k == "pliers" else "red"
        L = .07 if k == "pliers" else .035
        a = tube(curve([(.03, -.08, 0), (.034, -.02, 0), (.016, .05, 0)], 1), .009, 6).c(c) + extrude([(0, .045), (.018, .05), (.014, .075), (.007, .08 + L), (0, .08 + L)], .012, .002).c("steel")
        return a.mx() + cyl(.011, .016, 10).at(0, -.008, 0).rx(90).at(0, .06, 0).c("gunmetal")
    if k == "handsaw":
        t = [(.0 + .02 * i, -.005 if i % 2 else .004) for i in range(23)]
        blade = extrude([(x, y) for x, y in t] + [(.44, .05), (0, .12)], .003).c("silver")
        h = extrude([(-.09, -.02), (.01, -.02), (.02, .13), (-.05, .14), (-.1, .11)], .022, .004).c("wood") + extrude([(-.07, .015), (-.02, .02), (-.02, .095), (-.06, .095)], .024).c("wood_dark")
        return (blade + h + (cyl(.006, .026, 8).at(0, -.013, 0).rx(90).at(0, .02, 0) + cyl(.006, .026, 8).at(0, -.013, 0).rx(90).at(0, .1, 0)).c("gold")).rz(90).ry(90).at(0, 0, .055)
    if k == "hacksaw":
        return (tube([(0, 0, 0), (0, .09, 0), (.33, .09, 0), (.33, 0, 0)], .007, 5).c("red") + box(.33, .015, .003).at(.165, -.005, 0).c("silver") + tube([(0, .02, 0), (-.03, .02, 0), (-.035, -.09, 0), (0, -.09, 0), (0, .0, 0)], .013, 6).c("black")).rz(90).ry(90).at(0, .03, .0)
    if k == "wood_chisel":
        return grip("orange", .11) + cyl(.012, .012, 8).at(0, .05, 0).c("gold") + shaft("steel", .06, .1, .008) + extrude([(-.012, .1), (.012, .1), (.013, .2), (-.013, .2)], .005).c("silver")
    if k == "file":
        return grip("wood", .1) + box(.024, .22, .006, .001).at(0, .04, 0).c("gray") + (box(.022, .003, .008).rz(20).rep(12, 0, .016, 0)).at(0, .06, 0).c("gunmetal")
    if k == "crowbar":
        return tube(curve([(0, -.25, .02), (0, -.21, 0), (0, .27, 0), (0, .35, .03), (0, .34, .09), (0, .29, .1)], 1), .012, 6).c("red") + box(.03, .035, .006).rx(20).at(0, .26, .1).c("steel") + box(.026, .03, .006).rx(-30).at(0, -.275, .03).c("steel")
    if k == "utility_knife":
        return extrude([(-.012, -.07), (.012, -.07), (.014, .06), (.004, .085), (-.012, .085)], .016, .003).c("yellow") + extrude([(-.01, .08), (.004, .08), (-.01, .115)], .002).c("silver") + box(.008, .02, .02).at(0, .03, 0).c("black")
    if k == "paint_roller":
        return grip("orange") + tube([(0, .07, 0), (0, .12, 0), (.13, .16, 0), (.13, .23, 0), (.1, .23, 0)], .005, 5).c("silver") + cyl(.03, .2, 12).rz(90).at(.1, .23, 0).c("white") + cyl(.031, .12, 12).rz(90).at(.06, .23, 0).c("blue")
    if k == "paint_brush":
        return extrude([(-.008, -.09), (.008, -.09), (.014, -.02), (.009, .03), (.024, .06), (-.024, .06), (-.009, .03), (-.014, -.02)], .014, .003).c("wood") + box(.052, .03, .017).at(0, .06, 0).c("silver") + box(.05, .05, .014, .003).at(0, .09, 0).c("straw") + box(.05, .02, .015, .003).at(0, .125, 0).c("red")
    if k == "brick_trowel":
        return grip("wood") + tube([(0, .07, 0), (0, .1, 0), (0, .11, .03), (0, .14, .03)], .006, 5).c("steel") + extrude([(0, .32), (.055, .16), (.03, .13), (-.03, .13), (-.055, .16)], .004).at(0, 0, .03).c("silver")
    if k == "clamp":
        return extrude([(-.02, -.08), (.09, -.08), (.09, -.06), (.0, -.055), (.0, .08), (.09, .085), (.09, .105), (-.02, .105)], .018, .003).c("blue") + cyl(.007, .15, 7).at(.075, -.15, 0).c("silver") + cyl(.014, .008, 10).at(.075, -.004, 0).c("silver") + rod((.04, -.145, 0), (.11, -.145, 0), .005, 5).c("silver") + cyl(.014, .008, 10).at(.075, .078, 0).c("silver")
    if k == "hex_key":
        return tube([(0, -.08, 0), (0, .06, 0), (.008, .072, 0), (.05, .075, 0)], .005, 6).c("gunmetal")
    if k == "plunger":
        return cyl(.013, .5, 8).at(0, -.05, 0).rx(180).c("wood") + lathe([(.02, -.42), (.035, -.44), (.075, -.5), (.08, -.56), (.07, -.56), (.0, -.46)], 14).c("red")
    if k == "caulk_gun":
        return Obj(grip("black", .1) + pipe(.03, .025, .25, 12).rx(90).at(0, .07, .02).c("orange") + cyl(.024, .24, 12).rx(90).at(0, .07, .03).c("white") + cone(.012, .07, 8).rx(90).at(0, .07, .27).c("white") + rod((0, .07, .02), (0, .07, -.12), .004, 5).c("silver")).node("trigger", box(.01, .09, .012).rx(15).at(0, -.04, .045).c("silver"), (0, .05, .04)).anim("squeeze", {"trigger": [(0, Z0), (.2, (18, 0, 0)), (.4, Z0)]})
    if k == "hand_drill":
        return Obj(grip("wood", .1, y=.1) + shaft("steel", -.1, .1, .008) + cyl(.012, .03, 8).at(0, -.12, 0).c("silver") + shaft("gunmetal", -.2, -.12, .004)).node("wheel", cyl(.05, .012, 18).rz(-90).at(.012, 0, 0).c("red") + rod((.03, 0, 0), (.03, .06, 0), .005, 5).c("steel") + rod((.03, .06, 0), (.07, .06, 0), .01, 6).c("wood"), Z0).anim("turn", {"wheel": spin((1, 0, 0), 1)})
    if k == "scraper":
        return grip("green") + extrude([(-.012, .07), (.012, .07), (.045, .15), (.045, .17), (-.045, .17), (-.045, .15)], .003).c("silver")
    if k == "socket_wrench":
        return grip("black", .1) + box(.014, .1, .01, .002).at(0, .04, 0).c("silver") + cyl(.022, .02, 12).at(0, -.01, 0).rx(90).at(0, .15, 0).c("silver") + pipe(.015, .009, .04, 10).rx(90).at(0, .15, .008).c("chrome")
    if k == "hatchet":
        return tube(curve([(0, -.1, .01), (0, .0, 0), (0, .15, .006), (0, .27, 0)], 1), .014, 6).c("wood") + extrude([(-.02, .215), (.04, .2), (.09, .17), (.095, .28), (.04, .262), (-.02, .26)], .022, .006).ry(-90).c("red") + extrude([(.075, .178), (.1, .165), (.105, .285), (.075, .272)], .012, .004).ry(-90).c("silver")
    if k == "soldering_iron":
        return lathe([(0, -.07), (.012, -.07), (.014, .03), (.02, .045), (.012, .05), (0, .05)], 9).c("blue") + shaft("steel", .05, .12, .006) + cone(.004, .03, 6).at(0, .12, 0).c("glow_orange") + tube(curve([(0, -.07, 0), (.01, -.13, 0), (.07, -.15, .02), (.1, -.1, .05)], 1), .004, 5).c("black")
    return box(.075, .17, .03, .01).at(0, -.05, 0).c("yellow") + box(.045, .03, .01).at(0, .07, .012).c("black") + sum(ico(.005, 0).at(0, .02 + i * .013, .017).c(c) for i, c in enumerate(("glow_green", "glow_yellow", "glow_red")))


@model("tool supply hardware craft repair", v={n: dict(k=n) for n in ("tape_measure", "spirit_level", "square", "nail", "nail_pile", "screw", "bolt", "nut", "washer", "duct_tape", "paint_can_red", "paint_can_blue", "paint_can_open", "paint_tray", "wood_glue", "sandpaper", "plumb_bob", "saw_blade", "drill_bits", "chain_coil", "rope_coil", "cement_bag", "lumber_stack", "brick_stack", "pipe_stack", "sheet_metal", "toolbox_open", "tool_chest", "pegboard", "blueprint_roll", "blueprint_flat", "padlock_pair", "battery_pack", "wire_spool", "hinge")})
def supply(k):
    if k == "tape_measure":
        return box(.075, .07, .035, .012).c("yellow") + cyl(.024, .038, 14).at(0, -.019, 0).rx(90).at(0, .037, 0).c("black") + box(.12, .002, .022).at(.095, .008, 0).c("yellow") + sum(box(.002, .003, .01 if i % 5 else .02).at(.045 + i * .01, .008, 0) for i in range(11)).c("black") + box(.003, .015, .024).at(.155, .0, 0).c("silver")
    if k == "spirit_level":
        return box(.6, .055, .025, .004).c("orange") + (box(.05, .03, .027).at(.24, .012, 0)).mx().c("black") + box(.07, .025, .028).at(0, .018, 0).c("glow_green") + (box(.003, .026, .029).at(.012, .018, 0)).mx().c("black")
    if k == "square":
        return extrude([(0, 0), (.3, 0), (.3, .035), (.035, .035), (.035, .22), (0, .22)], .003).rx(-90).at(-.12, .0025, .08).c("silver") + box(.03, .02, .22).at(-.115, 0, -.03).c("wood")
    if k in ("nail", "nail_pile"):
        n = lambda: cyl(.0025, .07, 5).c("steel") + cyl(.006, .002, 8).at(0, .07, 0).c("steel") + cone(.0025, .008, 5).rx(180).c("steel")
        if k == "nail":
            return n().sc(1.5)
        g = rng(6)
        return sum(n().at(0, -.035, 0).rz(90).ry(float(g.uniform(0, 180))).rz(float(g.uniform(-12, 12))).at(float(g.uniform(-.045, .045)), .004 + i * .0011, float(g.uniform(-.045, .045))) for i in range(26))
    if k == "screw":
        return cyl(.003, .06, 6).at(0, .008, 0).c("gold") + sum(torus(.0036, .001, 8, 3).rx(8).at(0, .012 + i * .006, 0) for i in range(8)).c("brass") + cone(.003, .01, 6).rx(180).at(0, .009, 0).c("gold") + cyl(.003, .005, 10, .008).at(0, .068, 0).c("gold") + (box(.011, .002, .002) + box(.002, .002, .011)).at(0, .0725, 0).c("black")
    if k in ("bolt", "nut", "washer"):
        if k == "bolt":
            return cyl(.02, .016, 6).c("steel") + cyl(.011, .06, 10).at(0, .016, 0).c("silver") + sum(torus(.0113, .0015, 10, 3).at(0, .034 + i * .006, 0) for i in range(7)).c("gray")
        return pipe(.022 if k == "nut" else .026, .0115, .016 if k == "nut" else .003, 6 if k == "nut" else 18).c("steel" if k == "nut" else "silver")
    if k == "duct_tape":
        return pipe(.06, .04, .05, 22).c("silver") + pipe(.04, .036, .051, 22).c("sand")
    if k.startswith("paint_can"):
        c = {"red": "red", "blue": "blue", "open": "green"}[k[10:]]
        m = cyl(.085, .19, 18).c("silver") + cyl(.087, .11, 18).at(0, .035, 0).c("white") + box(.1, .06, .02).at(0, .06, .078).c(c) + tube([(math.cos(t) * .09, .17 - math.sin(t) * .07, .02) for t in np.linspace(0, math.pi, 9)], .003, 4).c("gray") + torus(.083, .005, 18, 4).at(0, .19, 0).c("silver")
        return m + (cyl(.078, .004, 18).at(0, .187, 0).c(c) + box(.03, .1, .006).at(.04, .1, .088).c(c) + cyl(.085, .008, 18).at(.2, 0, .04).c("silver") + cyl(.06, .01, 12).at(.2, .0, .04).c(c) if k.endswith("open") else cyl(.075, .004, 18).at(0, .19, 0).c("gray"))
    if k == "paint_tray":
        return flip(loft([[(-.14, .0, -.2), (.14, .0, -.2), (.14, .0, .2), (-.14, 0, .2)], [(-.16, .07, -.22), (.16, .07, -.22), (.16, .07, .22), (-.16, .07, .22)], [(-.15, .07, -.21), (.15, .07, -.21), (.15, .07, .21), (-.15, .07, .21)], [(-.13, .01, -.19), (.13, .01, -.19), (.13, .055, .19), (-.13, .055, .19)]])).c("gunmetal") + box(.25, .01, .16).at(0, .025, -.1).c("sky")
    if k == "wood_glue":
        return loft([[(x * w, y, z * w * .7) for x, z in ngon(12)] for y, w in ((0, .035), (.1, .035), (.13, .012), (.14, .012))]).c("yellow") + cone(.01, .04, 8).at(0, .14, 0).c("orange") + box(.05, .05, .045).at(0, .03, 0).c("red")
    if k == "sandpaper":
        return sum(box(.23, .002, .28).ry(q).at(0, i * .002, 0).c(c) for i, (q, c) in enumerate(((0, "bark"), (8, "clay"), (-6, "sandstone"))))
    if k == "plumb_bob":
        return lathe([(0, 0), (.018, .05), (.02, .07), (.008, .085), (.006, .1), (0, .1)], 10).c("brass") + rod((0, .1, 0), (0, .5, 0), .002, 4).c("white")
    if k == "saw_blade":
        return (extrude(gear(24, .14, .125), .004).c("silver") + cyl(.045, .006, 16).at(0, -.003, 0).rx(90).c("red") + cyl(.012, .008, 10).at(0, -.004, 0).rx(90).c("black")).rx(-90).at(0, .004, 0)
    if k == "drill_bits":
        return box(.16, .025, .05, .004).c("red") + sum(cyl(.002 + i * .0008, .05 + i * .008, 7).twist(400).at(-.06 + i * .02, .025, 0) for i in range(7)).c("steel")
    if k == "chain_coil":
        g = [(math.cos(t) * r, .02 + y, math.sin(t) * r) for r, y, a in ((.13, 0, 0), (.11, .035, 1), (.09, .07, 2)) for t in np.linspace(0, math.tau, 13)[:-1] + a * .3]
        return sum(torus(.022, .007, 8, 4).sc(1.3, 1, .9).rx(0 if i % 2 else 75).ry(-math.degrees(math.atan2(z, x)) + 90).at(x, y, z) for i, (x, y, z) in enumerate(g)).c("iron")
    if k == "rope_coil":
        return sum(torus(.16 - .004 * (i % 2), .02, 20, 6).ry(i * 7).at(0, .02 + i * .034, 0) for i in range(5)).c("straw") + (torus(.07, .022, 12, 5).sc(1, 1.3, 1).rx(90).at(0, .09, .16)).rad(3).c("sand")
    if k == "cement_bag":
        return box(.42, .13, .6, .05).c("lightgray") + box(.3, .004, .3).at(0, .129, 0).c("orange") + text("CEMENT", .06, .003).rx(-90).at(0, .135, .03).c("white")
    if k == "lumber_stack":
        g = rng(3)
        return sum(box(.14, .045, 2.4 + float(g.uniform(-.06, .06)), .003).at(-.32 + i * .16, .08 + j * .05, float(g.uniform(-.04, .04))).c(("plank", "wood_light", "birch")[int(g.integers(3))]) for i in range(5) for j in range(6)) + (box(.85, .08, .08).at(0, 0, .8)).mz().c("wood_dark")
    if k == "brick_stack":
        return sum(box(.21, .065, .1, .004).at(-.33 + i * .22, .12 + j * .068, -.27 + l * .108).c(("brick", "clay", "red_dark")[(i * 3 + j * 5 + l * 2) % 3]) for i in range(4) for j in range(5) for l in range(6)) + box(.95, .03, .72).at(0, .09, 0).c("wood") + (box(.95, .09, .08).at(0, 0, .3)).mz().c("wood") + box(.95, .09, .08).c("wood")
    if k == "pipe_stack":
        return sum(pipe(.08, .065, 2.4, 14).at(0, -1.2, 0).rx(90).at((i - (3 - j) / 2) * .16, .08 + j * .139, 0) for j in range(3) for i in range(4 - j)).c("steel") + (box(.06, .14, .1).at(.34, 0, .8)).mx().mz().c("wood")
    if k == "sheet_metal":
        return sum(box(1.0, .006, 2.0).ry(q).at(0, .05 + i * .008, 0).c(c) for i, (q, c) in enumerate(((0, "steel"), (2, "silver"), (-1.5, "steel"), (1, "silver")))) + (box(1.0, .05, .08).at(0, 0, .7)).mz().c("wood")
    if k == "toolbox_open":
        o = Obj(box(.45, .02, .22).c("red") + (box(.45, .16, .012).at(0, .02, .104)).mz().c("red") + (box(.012, .16, .2).at(.219, .02, 0)).mx().c("red") + rod((-.12, .06, 0), (.15, .15, .02), .012, 6).c("steel") + rod((-.15, .16, -.03), (.02, .05, -.03), .014, 6).c("yellow") + box(.09, .05, .05).at(.14, .1, -.04).c("orange") + cyl(.012, .2, 7).rz(80).at(.12, .1, .06).c("wood") + (box(.04, .04, .01).at(.13, .11, .112)).mx().c("silver"))
        return o.node("lid", box(.46, .07, .23, .01).at(0, .18, 0).c("red_dark") + tube([(-.08, .25, 0), (-.08, .29, 0), (.08, .29, 0), (.08, .25, 0)], .01, 6).c("black"), (0, .18, -.11)).anim("open", {"lid": [(0, Z0), (.5, (-105, 0, 0))]})
    if k == "tool_chest":
        H = [.1, .1, .14, .14, .2]
        o = Obj(box(.8, .78, .45, .01).at(0, .12, 0).c("red") + (cyl(.05, .04, 12).at(0, -.02, 0).rz(90).at(.33, .05, .16)).mx().mz().c("black") + (box(.06, .06, .06).at(.33, .07, .16)).mx().mz().c("gunmetal") + box(.82, .02, .47).at(0, .9, 0).c("black") + rod((.44, .75, -.15), (.44, .75, .15), .012, 6).c("silver"))
        y = .87
        for i, h in enumerate(H):
            y -= h + .012
            o.node(f"drawer_{i + 1}", box(.74, h, .42).at(0, y, .016).c("red_dark") + box(.7, .014, .02).at(0, y + h - .025, .233).c("silver"), Z0)
        return o.anim("open_top", {"drawer_1": [(0, Z0, Z0), (.5, Z0, (0, 0, .32))]})
    if k == "pegboard":
        T = [("claw_hammer", -.45, .75), ("handsaw", -.15, .4), ("adjustable_wrench", .12, .8), ("screwdriver_flat", .28, .8), ("screwdriver_phillips", .38, .8), ("pliers", .52, .82), ("spanner", -.48, .35), ("paint_brush", .2, .42), ("crowbar", .42, .38)]
        m = box(1.3, 1.0, .03).at(0, .1, 0).c("wood_light") + sum(box(.012, .012, .004).at(-.6 + i * .1, .15 + j * .1, .015) for i in range(13) for j in range(10)).c("wood_dark")
        for n, x, y in T:
            t = tool(n)
            t = t.all() if isinstance(t, Obj) else t
            t = t.ry(-90) if n in ("claw_hammer", "handsaw", "crowbar") else t
            m += t.at(x, y, .045) + box(.03, .012, .04).at(x, y + .03, .03).c("silver")
        return m
    if k == "blueprint_roll":
        return (cyl(.03, .6, 12).c("blue") + pipe(.031, .02, .01, 12).at(0, .592, 0).c("sky") + cyl(.032, .02, 12).at(0, .29, 0).c("red")).at(0, -.3, 0).rz(90).at(0, .03, 0)
    if k == "blueprint_flat":
        L = lambda x0, z0, x1, z1: beam((x0, .006, z0), (x1, .006, z1), .006, .003)
        return box(.7, .004, .5).c("blue") + (cyl(.015, .5, 9).at(0, -.25, 0).rx(90).at(.35, .015, 0)).mx().c("blue") + (L(-.28, -.18, .28, -.18) + L(-.28, .18, .28, .18) + L(-.28, -.18, -.28, .18) + L(.28, -.18, .28, .18) + L(-.05, -.18, -.05, .06) + L(-.05, .06, .12, .06) + L(.12, -.18, .12, .0) + L(-.28, .02, -.15, .02)).c("white")
    if k == "padlock_pair":
        one = lambda c, x, q: (box(.06, .05, .025, .005).c(c) + tube([(.018, .05, 0), (.018, .075, 0), (0, .09, 0), (-.018, .075, 0), (-.018, .05, 0)], .005, 6).c("silver") + cyl(.007, .006, 8).rx(90).at(0, .025, .01).c("black")).ry(q).at(x, 0, 0)
        return one("gold", -.045, 15) + one("steel", .045, -20)
    if k == "battery_pack":
        return box(.08, .06, .11, .008).c("black") + box(.06, .02, .07).at(0, .06, -.01).c("yellow") + (box(.01, .008, .06).at(.02, .08, -.01)).mx().c("gold") + sum(box(.01, .006, .004).at(-.02 + i * .014, .03, .055) for i in range(4)).c("glow_green")
    if k == "wire_spool":
        return (cyl(.09, .012, 18) + cyl(.09, .012, 18).at(0, .1, 0)).c("wood") + cyl(.065, .09, 18).at(0, .011, 0).c("orange") + sum(torus(.066, .004, 18, 4).at(0, .02 + i * .012, 0) for i in range(7)).c("red") + tube([(.066, .06, 0), (.12, .03, .04), (.17, .004, .03)], .004, 5).c("red")
    pl = lambda: box(.05, .1, .004).at(.028, 0, 0).c("brass") + sum(cyl(.005, .003, 8).rx(90).at(.03, y, .002) for y in (.02, .05, .08)).c("gunmetal")
    return Obj(pl() + cyl(.006, .1, 8).c("gold")).node("leaf", pl().flip("x"), Z0).anim("fold", {"leaf": [(0, Z0), (.6, (0, -88, 0)), (1.2, Z0)]})


@model("power tool electric craft repair", v={n: dict(k=n) for n in ("drill", "impact_driver", "circular_saw", "jigsaw", "angle_grinder", "sander", "nail_gun", "leaf_blower", "heat_gun", "chainsaw_orange", "jackhammer", "hedge_trimmer", "string_trimmer", "paint_sprayer")}, pivot="grip")
def power(k):
    H = lambda c, q=-12: box(.036, .13, .045, .01).at(0, -.11, 0).rx(q).c(c)
    bat = lambda c: box(.06, .035, .1, .008).at(0, -.145, .015).c(c)
    if k in ("drill", "impact_driver"):
        c = "yellow" if k == "drill" else "teal"
        o = Obj(H("black") + bat("black") + box(.07, .008, .11).at(0, -.112, .015).c(c) + cyl(.033, .15, 12).rx(90).at(0, .045, -.07).c(c) + cyl(.034, .02, 12).rx(90).at(0, .045, -.03).c("black") + box(.012, .03, .015).at(0, -.005, .03).c("red"))
        return o.node("chuck", cyl(.026, .05, 10, .014).rx(90).at(0, .045, .08).c("black") + (cyl(.004, .1, 6).twist(500).rx(90).at(0, .045, .12) if k == "drill" else cyl(.007, .05, 6).rx(90).at(0, .045, .12)).c("silver"), (0, .045, 0)).anim("spin", {"chuck": spin((0, 0, 1), .4)})
    if k == "circular_saw":
        o = Obj(tube([(0, .0, -.12), (0, .045, -.05), (0, .035, .04), (0, -.02, .07)], .02, 7).c("black") + cyl(.06, .12, 14).rz(-90).at(.02, -.07, .0).c("blue") + pipe(.115, .09, .03, 20).rz(-90).at(-.045, -.07, 0).map(lambda x, y, z: (x, max(y, -.08), z)).c("blue") + box(.2, .008, .32).at(.02, -.13, .02).c("silver"))
        return o.node("blade", extrude(gear(20, .1, .088), .004).ry(90).at(-.03, -.07, 0).c("steel") + cyl(.02, .012, 10).rz(-90).at(-.036, -.07, 0).c("gunmetal"), (0, -.07, 0)).anim("spin", {"blade": spin((1, 0, 0), .4)})
    if k == "jigsaw":
        return tube([(0, .0, -.09), (0, .05, -.04), (0, .05, .06), (0, .0, .09)], .02, 7).c("red") + box(.06, .09, .2, .015).at(0, -.1, .0).c("red") + box(.062, .03, .12).at(0, -.07, -.03).c("black") + box(.07, .006, .18).at(0, -.13, .03).c("silver") + box(.003, .11, .012).at(0, -.21, .085).c("steel")
    if k == "angle_grinder":
        o = Obj(cyl(.03, .2, 10, .034).rx(90).at(0, 0, -.12).c("green") + box(.06, .06, .07, .01).at(0, -.03, .11).c("gunmetal") + rod((-.03, 0, .12), (-.13, .02, .12), .014, 7).c("black") + pipe(.066, .06, .025, 16).at(0, -.05, .14).c("black").map(lambda x, y, z: (x, y, min(z, .15))))
        return o.node("disc", cyl(.06, .005, 20).at(0, -.05, .14).c("rust") + cyl(.015, .012, 8).at(0, -.054, .14).c("silver"), (0, 0, .14)).anim("spin", {"disc": spin((0, 1, 0), .3)})
    if k == "sander":
        return box(.11, .02, .2, .004).at(0, -.12, 0).c("sandstone") + box(.105, .05, .19, .015).at(0, -.1, 0).c("orange") + tube([(0, -.05, -.07), (0, .0, -.06), (0, .01, .02), (0, -.05, .07)], .02, 7).c("black") + box(.05, .06, .05, .01).at(0, -.09, -.12).c("black")
    if k == "nail_gun":
        return H("black") + box(.05, .07, .18, .012).at(0, .01, .0).c("yellow") + box(.045, .11, .05, .01).at(0, -.07, .1).c("gunmetal") + box(.024, .06, .17).rx(-20).at(0, -.13, .03).c("gray") + box(.02, .04, .02).at(0, -.1, .1).c("silver") + cyl(.012, .03, 8).at(0, -.14, -.02).c("brass")
    if k == "leaf_blower":
        return tube([(0, .0, -.07), (0, .04, -.03), (0, .04, .05), (0, .0, .09)], .018, 7).c("black") + ico(.1, 2).sc(.8, .9, 1).at(0, -.09, 0).c("red") + cyl(.05, .03, 14).rz(-90).at(.07, -.09, 0).c("black") + tube([(0, -.12, .05), (0, -.13, .25), (0, -.14, .6)], [.055, .045, .04], 10).c("black") + box(.12, .02, .05, .008).at(0, -.17, .62).c("black")
    if k == "heat_gun":
        return H("red") + cyl(.035, .15, 12, .03).rx(90).at(0, .045, -.08).c("red") + cyl(.022, .07, 10).rx(90).at(0, .045, .07).c("silver") + cyl(.018, .004, 10).rx(90).at(0, .045, .138).c("glow_orange") + tube([(0, -.11, -.02), (0, -.17, -.05), (.04, -.2, -.12)], .005, 5).c("black")
    if k == "chainsaw_orange":
        B = extrude([(0, -.035), (.38, -.035), (.42, -.015), (.42, .015), (.38, .035), (0, .035)], .008).ry(-90)
        return tube([(0, -.02, -.1), (0, .04, -.06), (0, .04, .03), (0, -.02, .06)], .018, 7).c("black") + box(.1, .13, .24, .03).at(0, -.16, .04).c("orange") + box(.102, .04, .1).at(0, -.1, .02).c("white") + tube([(-.07, -.13, .1), (-.07, .06, .12), (.06, .06, .12), (.06, -.06, .1)], .014, 6).c("black") + B.at(.03, -.09, .16).c("silver") + sum(box(.012, .012, .014).at(.03, -.09 + s * .037 - .006, .19 + i * .035) for i in range(11) for s in (-1, 1)).c("gunmetal") + box(.02, .09, .012).rx(-15).at(0, -.03, .17).c("black")
    if k == "jackhammer":
        o = Obj(rod((-.22, 0, 0), (.22, 0, 0), .02, 7).c("black") + cyl(.05, .1, 10).at(0, -.11, 0).c("yellow") + box(.13, .4, .13, .03).at(0, -.5, 0).c("yellow") + cyl(.045, .12, 10).at(0, -.6, 0).c("gunmetal") + (cyl(.015, .35, 7).at(.08, -.48, 0)).mx().c("silver") + tube([(.05, -.15, -.03), (.15, -.2, -.15), (.2, -.5, -.2)], .014, 6).c("black"))
        return o.node("bit", cyl(.018, .3, 6).at(0, -.88, 0).c("steel") + cone(.018, .06, 6).rx(180).at(0, -.88, 0).c("steel"), Z0).anim("hammer", {"bit": [(0, Z0, Z0), (.05, Z0, (0, -.04, 0)), (.1, Z0, Z0)]})
    if k == "hedge_trimmer":
        return tube([(0, .0, -.1), (0, .05, -.05), (0, .05, .05), (0, 0, .09)], .018, 7).c("black") + box(.09, .1, .22, .02).at(0, -.12, 0).c("green") + tube([(-.08, -.08, .1), (-.08, .08, .13), (.08, .08, .13), (.08, -.08, .1)], .014, 6).c("black") + box(.03, .012, .55).at(0, -.09, .38).c("silver") + (box(.05, .006, .012).rep(13, 0, 0, .04).at(.03, -.087, .15)).mx().c("steel")
    if k == "string_trimmer":
        o = Obj(tube([(0, .25, -.6), (0, -.65, .55)], .014, 7).c("silver") + box(.09, .12, .18, .02).rx(38).at(0, .22, -.62).c("orange") + tube([(-.1, .1, .0), (-.1, .0, -.02), (.1, .0, -.02), (.1, .1, .0)], .012, 6).at(0, -.02, -.05).c("black") + dome(.13, 14, 3, .05).at(0, -.68, .56).c("orange") + cyl(.02, .06, 7).rx(38).at(0, -.68, .56).c("black"))
        return o.node("head", cyl(.05, .04, 12).at(0, -.73, .56).c("black") + (rod((.04, -.72, .56), (.2, -.725, .56), .003, 4)).c("glow_green") + (rod((-.04, -.72, .56), (-.2, -.725, .56), .003, 4)).c("glow_green"), (0, 0, .56)).anim("spin", {"head": spin((0, 1, 0), .4)})
    return H("blue", -8) + box(.05, .06, .13, .012).at(0, .01, .02).c("blue") + cyl(.02, .03, 9, .01).rx(90).at(0, .04, .085).c("yellow") + cyl(.05, .1, 12).at(0, -.11, .1).c("white") + cyl(.052, .02, 12).at(0, -.02, .1).c("black") + tube([(0, -.11, -.01), (0, -.2, -.02), (.05, -.3, -.1)], .007, 5).c("black")


@model("workshop machine garage industrial", v={n: dict(k=n) for n in ("workbench", "table_saw", "drill_press", "band_saw", "lathe", "bench_grinder", "vise", "welder", "generator", "air_compressor", "pressure_washer", "shop_vac", "sawhorse", "step_ladder", "work_light", "extension_reel", "hand_truck", "wheel_dolly", "engine_hoist", "car_lift", "furnace_forge", "kiln", "printer_3d", "cnc_mill", "press_drill_stand")}, limit=7000)
def shopfloor(k):
    if k == "workbench":
        v = shopfloor("vise").all().sc(.8).at(.6, .9, .2)
        return box(1.8, .08, .7, .008).at(0, .82, 0).c("plank") + legs(1.7, .6, .82, .1).c("wood") + box(1.6, .04, .55).at(0, .2, 0).c("wood") + v + tool("claw_hammer").rx(90).ry(60).at(-.45, .915, .1) + tool("screwdriver_flat").rx(90).ry(-20).at(-.1, .918, .15) + supply("paint_can_red").at(-.7, .9, -.15) + box(.5, .28, .4, .01).at(-.4, .24, 0).c("red") + supply("wood_glue").at(.15, .9, -.2)
    if k == "table_saw":
        o = Obj(box(.55, .5, .55, .01).at(0, .35, 0).c("blue") + legs(.6, .6, .36, .05).c("gunmetal") + box(1.0, .04, .75, .004).at(0, .85, 0).c("silver") + box(.06, .05, .78).at(.28, .89, 0).c("orange") + box(.03, .006, .36).at(0, .887, 0).c("black") + cyl(.09, .03, 14).rx(90).at(0, .55, .28).c("black") + box(.05, .05, .02).at(.2, .7, .28).c("red") + box(.05, .05, .02).at(.12, .7, .28).c("green"))
        return o.node("blade", extrude(gear(24, .16, .145), .006).ry(90).at(0, .85, 0).c("steel"), (0, .85, 0)).anim("spin", {"blade": spin((1, 0, 0), .5)})
    if k == "drill_press":
        o = Obj(box(.35, .06, .5, .01).c("green") + cyl(.04, 1.5, 12).at(0, .06, -.12).c("silver") + box(.3, .03, .3).at(0, .7, .05).c("gunmetal") + box(.1, .06, .12).at(0, .67, -.1).c("green") + box(.2, .28, .5, .03).at(0, 1.3, .0).c("green") + cyl(.09, .16, 14).at(0, 1.56, -.14).c("black") + box(.06, .04, .02).at(0, 1.45, .25).c("red"))
        return o.node("spindle", cyl(.03, .12, 10).at(0, 1.19, .14).c("silver") + cyl(.012, .16, 7).twist(500).at(0, 1.04, .14).c("steel"), (0, 1.2, .14)).node("handle", (rod((.12, 1.36, .1), (.12, 1.36, .28), .008, 5) + ico(.02, 1).at(.12, 1.36, .29).c("black")).c("silver") + (rod((.12, 1.36, .1), (.12, 1.26, -.02), .008, 5) + rod((.12, 1.36, .1), (.12, 1.5, .0), .008, 5) + rod((.1, 1.36, .1), (.13, 1.36, .1), .02, 8)).c("silver"), (.12, 1.36, .1)).anim("drill", {"spindle": [(0, (0, 0, 0), Z0), (.5, (0, 170, 0), (0, -.1, 0)), (1, (0, 340, 0), (0, -.16, 0)), (1.5, (0, 510, 0), Z0)], "handle": [(0, Z0), (1, (80, 0, 0)), (1.5, Z0)]})
    if k == "band_saw":
        return box(.5, .7, .45, .01).c("gunmetal") + box(.6, .4, .3, .06).at(0, .7, 0).c("orange") + box(.13, .6, .28, .01).at(-.23, 1.05, 0).c("orange") + box(.6, .4, .3, .08).at(0, 1.5, 0).c("orange") + box(.55, .03, .5).at(.1, 1.12, 0).c("silver") + box(.004, .4, .02).at(.12, 1.12, 0).c("steel") + box(.05, .16, .06).at(.12, 1.36, 0).c("black")
    if k == "lathe":
        o = Obj((box(.4, .65, .4, .01).at(.55, 0, 0)).mx().c("gray") + box(1.7, .1, .35).at(0, .65, 0).c("gunmetal") + box(.4, .42, .4, .02).at(-.62, .75, 0).c("green") + box(.2, .28, .22, .02).at(.65, .75, 0).c("green") + cyl(.03, .15, 9).rz(90).at(.56, .95, 0).c("silver") + box(.16, .12, .4).at(.1, .75, .0).c("gray") + cyl(.06, .03, 12).rx(90).at(.1, .8, .2).c("silver") + (ico(.022, 1).at(-.7, 1.05, .2) + ico(.022, 1).at(-.62, 1.05, .2)).c("glow_red"))
        return o.node("spindle", cyl(.1, .08, 14).rz(-90).at(-.42, .95, 0).c("silver") + (box(.08, .04, .05).at(-.33, .98, 0) + box(.08, .04, .05).at(-.33, .88, 0)).c("steel") + cyl(.045, .7, 12, .03).rz(-90).at(-.34, .95, 0).c("wood_light"), (0, .95, 0)).anim("spin", {"spindle": spin((1, 0, 0), .5)})
    if k == "bench_grinder":
        o = Obj(box(.2, .04, .16, .008).c("gunmetal") + box(.08, .09, .1).at(0, .03, 0).c("gunmetal") + cyl(.07, .2, 14).at(0, -.1, 0).rz(90).at(0, .17, 0).c("blue") + (box(.06, .01, .06).at(.15, .13, .11)).mx().c("silver"))
        return o.node("wheels", (cyl(.09, .03, 18).rz(-90).at(.135, .17, 0)).mx().c("stone") + rod((-.18, .17, 0), (.18, .17, 0), .01, 6).c("silver") + (box(.002, .05, .01).at(.167, .2, 0)).mx().c("red"), (0, .17, 0)).anim("spin", {"wheels": spin((1, 0, 0), .4)})
    if k == "vise":
        return Obj(cyl(.09, .03, 12).c("blue") + box(.1, .12, .16, .01).at(0, .03, -.02).c("blue") + box(.18, .07, .05, .008).at(0, .13, -.02).c("blue") + box(.17, .04, .01).at(0, .155, .008).c("silver")).node("jaw", box(.18, .1, .05, .008).at(0, .1, .1).c("blue") + box(.17, .04, .01).at(0, .155, .073).c("silver") + cyl(.013, .2, 8).rx(90).at(0, .08, .02).c("silver") + rod((-.08, .08, .22), (.08, .08, .22), .007, 6).c("silver"), Z0).anim("close", {"jaw": [(0, Z0, Z0), (.8, Z0, (0, 0, -.05))]})
    if k == "welder":
        return box(.3, .4, .5, .02).at(0, .12, 0).c("red") + (cyl(.06, .03, 12).at(0, -.015, 0).rz(90).at(.15, .06, -.18) + cyl(.04, .03, 10).at(0, -.015, 0).rz(90).at(.12, .04, .18)).mx().c("black") + box(.22, .13, .01).at(0, .35, .25).c("black") + (cyl(.025, .02, 10).rx(90).at(.05, .4, .25)).mx().c("silver") + box(.1, .03, .012).at(0, .44, .25).c("glow_green") + tube([(-.06, .52, -.15), (-.06, .57, -.12), (-.06, .57, .12), (-.06, .52, .15)], .012, 6).at(.06, 0, 0).c("black") + tube(curve([(.05, .2, .25), (.1, .15, .4), (.3, .02, .45), (.4, .02, .2), (.32, .04, .0)], 1), .011, 6).c("black") + rod((.32, .03, .0), (.3, .08, -.13), .016, 6).c("orange") + rod((.3, .08, -.13), (.3, .06, -.17), .006, 5).c("brass")
    if k == "generator":
        return (tube([(.27, .06, -.35), (.27, .5, -.35), (.27, .5, .35), (.27, .06, .35)], .02, 6, loop=True)).mx().c("yellow") + (rod((-.27, .5, .3), (.27, .5, .3), .02, 6) + rod((-.27, .06, .3), (.27, .06, .3), .02, 6)).mz().c("yellow") + box(.4, .16, .55, .03).at(0, .34, 0).c("red") + cyl(.03, .02, 10).at(0, .5, 0).c("black") + box(.36, .24, .3, .02).at(0, .1, -.12).c("gunmetal") + cyl(.13, .2, 14).rx(90).at(0, .21, .06).c("silver") + box(.3, .14, .02).at(0, .18, .29).c("black") + (box(.06, .06, .01).at(.08, .22, .305)).mx().c("orange") + sum(box(.37, .01, .31).at(0, .14 + i * .03, -.12) for i in range(5)).c("black")
    if k == "air_compressor":
        return cyl(.17, .8, 16).at(0, -.4, 0).rz(90).at(0, .3, 0).c("red") + (dome(.17, 16, 3, .08).rz(-90).at(.4, .3, 0)).mx().c("red") + (cyl(.1, .05, 14).at(0, -.025, 0).rx(90).at(-.3, .1, .16)).mz().c("black") + box(.06, .15, .2).at(.32, 0, 0).c("black") + box(.45, .03, .25).at(0, .46, 0).c("gunmetal") + cyl(.08, .2, 12).rz(90).at(.2, .58, 0).c("gray") + box(.14, .22, .16, .02).at(-.1, .49, 0).c("gunmetal") + sum(box(.16, .012, .18).at(-.1, .55 + i * .03, 0) for i in range(5)).c("silver") + (cyl(.035, .02, 12).rx(90).at(.1, .43, .15) + cyl(.035, .02, 12).rx(90).at(.2, .43, .15)).c("white") + tube([(-.42, .4, .1), (-.55, .6, .1), (-.55, .6, -.1), (-.42, .4, -.1)], .014, 6).c("black")
    if k == "pressure_washer":
        return box(.32, .4, .3, .04).at(0, .1, 0).c("yellow") + box(.33, .1, .31, .03).at(0, .4, 0).c("black") + (cyl(.1, .05, 14).at(0, -.025, 0).rz(90).at(.18, .1, -.08)).mx().c("black") + tube([(-.13, .4, -.15), (-.13, .85, -.2), (.13, .85, -.2), (.13, .4, -.15)], .014, 6).c("black") + rod((.2, .15, .1), (.2, .95, .02), .012, 6).c("silver") + box(.03, .14, .05, .008).at(.2, .3, .08).c("black") + (torus(.1, .013, 16, 5).rx(90).at(0, .62, -.16) + torus(.09, .013, 16, 5).rx(90).at(0, .62, -.14)).c("black") + text("H2O", .08, .01).at(0, .24, .15).c("black")
    if k == "shop_vac":
        return cyl(.2, .32, 16, .22).at(0, .08, 0).c("black") + dome(.22, 16, 3, .16).at(0, .4, 0).c("orange") + pipe(.225, .2, .04, 16).at(0, .39, 0).c("gray") + (ico(.04, 1).at(.17, .04, .1)).mx().mz().c("gray") + tube(curve([(0, .25, .2), (0, .28, .38), (.3, .4, .4), (.42, .25, .2), (.42, .05, .2)], 1), .025, 8).c("gunmetal") + box(.24, .03, .08, .008).at(.42, .01, .2).c("black") + tube([(-.06, .54, 0), (-.05, .6, 0), (.05, .6, 0), (.06, .54, 0)], .012, 6).c("black")
    if k == "sawhorse":
        return box(1.1, .1, .09).at(0, .66, 0).c("plank") + (rod((.42, .7, .03), (.5, 0, .26), .035, 4)).mx().mz().c("wood") + (beam((.45, .32, .15), (.45, .32, -.15), .03, .08)).mx().c("wood_dark")
    if k == "step_ladder":
        return (beam((.2, .0, .35), (.17, 1.5, .02), .03, .07)).mx().c("orange") + (beam((.2, .0, -.38), (.17, 1.5, -.02), .025, .04)).mx().c("silver") + sum(box(.36, .025, .12).at(0, .3 + i * .28, .28 - i * .062) for i in range(4)).c("silver") + box(.38, .03, .16).at(0, 1.48, 0).c("orange") + (rod((.19, .7, .2), (.19, .7, -.2), .008, 5)).mx().c("silver") + (rod((-.19, .4, -.27), (.19, .4, -.27), .01, 5) + rod((-.18, 1.0, -.13), (.18, 1.0, -.13), .01, 5)).c("silver")
    if k == "work_light":
        return (rod((0, .5, 0), (0, 0, .4), .015, 6)).rad(3).c("yellow") + cyl(.02, 1.2, 8).at(0, .4, 0).c("black") + rod((-.25, 1.6, 0), (.25, 1.6, 0), .015, 6).c("yellow") + (box(.24, .18, .08, .015).at(.16, 1.58, .03).c("yellow") + box(.2, .14, .02).at(.16, 1.6, .065).c("glow_white")).mx() + (box(.22, .02, .02).at(.16, 1.78, 0)).mx().c("black")
    if k == "extension_reel":
        return (cyl(.17, .015, 20).rx(90).at(0, .24, .05) + cyl(.17, .015, 20).rx(90).at(0, .24, -.065)).c("black") + cyl(.13, .1, 18).rx(90).at(0, .24, -.05).c("orange") + (tube([(-.16, 0, .09), (0, .47, .09), (.16, 0, .09)], .012, 6)).mz().c("silver") + rod((0, .47, -.09), (0, .47, .09), .016, 7).c("black") + cyl(.07, .01, 14).rx(90).at(0, .24, .065).c("yellow") + (ico(.012, 0).at(.03, .27, .076) + ico(.012, 0).at(.03, .21, .076)).mx().c("black") + tube([(.12, .18, 0), (.25, .03, .05), (.4, .01, .1)], .009, 5).c("orange") + box(.05, .03, .03).at(.42, 0, .11).c("black")
    if k == "hand_truck":
        return (tube([(.16, .06, 0), (.17, 1.1, -.05), (.17, 1.2, -.15)], .016, 6)).mx().c("red") + sum(rod((-.165, y, z), (.165, y, z), .013, 6) for y, z in ((.3, -.01), (.55, -.02), (.8, -.035), (1.05, -.045))).c("red") + box(.42, .012, .24).at(0, .015, .12).c("steel") + (cyl(.11, .05, 14).at(0, -.025, 0).rz(90).at(.23, .11, -.1) + cyl(.04, .06, 9).at(0, -.03, 0).rz(90).at(.23, .11, -.1).c("silver")).mx().c("black") + rod((-.2, .11, -.1), (.2, .11, -.1), .012, 6).c("silver") + (rod((.16, .4, -.02), (.18, .11, -.1), .01, 5)).mx().c("red") + (rod((.17, 1.2, -.15), (.17, 1.2, -.27), .02, 7)).mx().c("black")
    if k == "wheel_dolly":
        return box(.6, .03, .4, .006).at(0, .1, 0).c("wood") + (cyl(.035, .025, 10).at(0, -.0125, 0).rz(90).at(.24, .035, .14)).mx().mz().c("black") + (box(.04, .05, .04).at(.24, .055, .14)).mx().mz().c("steel") + (box(.61, .012, .08).at(0, .13, .14)).mz().c("gunmetal")
    if k == "engine_hoist":
        return (box(.08, .08, 1.4).at(.35, .08, .1)).mx().c("red") + box(.78, .08, .08).at(0, .08, -.55).c("red") + box(.09, 1.4, .09).at(0, .1, -.55).c("red") + beam((0, 1.45, -.6), (0, 1.75, .6), .07, .1).c("red") + rod((0, .6, -.5), (0, 1.5, -.1), .035, 8).c("black") + rod((0, 1.1, -.28), (0, 1.55, -.07), .02, 7).c("silver") + rod((0, 1.7, .58), (0, 1.3, .58), .008, 5).c("iron") + torus(.04, .012, 10, 5, arc=270).rx(90).at(0, 1.26, .58).c("iron") + (cyl(.05, .04, 10).at(0, -.02, 0).rz(90).at(.35, .05, .75) + cyl(.05, .04, 10).at(0, -.02, 0).rz(90).at(.35, .05, -.55)).mx().c("black")
    if k == "car_lift":
        o = Obj((box(.3, 2.8, .25, .01).at(1.6, 0, 0) + box(.5, .03, .5).at(1.6, 0, 0)).mx().c("blue") + box(3.4, .1, .2).at(0, 2.8, 0).c("blue") + box(.16, .3, .1).at(1.6, 1.3, .15).c("gunmetal") + (ico(.025, 1).at(1.56, 1.52, .2) + ico(.025, 1).at(1.64, 1.52, .2)).c("glow_green"))
        return o.node("arms", (box(.36, .3, .32).at(1.55, .12, 0).c("yellow") + beam((1.45, .2, .1), (.6, .2, .9), .1, .08).c("gunmetal") + beam((1.45, .2, -.1), (.6, .2, -.9), .1, .08).c("gunmetal") + (cyl(.08, .07, 10).at(.6, .23, .9)).mz().c("black")).mx(), Z0).anim("lift", {"arms": [(0, Z0, Z0), (3, Z0, (0, 1.6, 0))]})
    if k == "furnace_forge":
        A = arc2(.32, 0, 180, 9, 0, .75)
        return flip(extrude([(-.7, 0), (.7, 0), (.7, 1.3), (.45, 1.6), (-.45, 1.6), (-.7, 1.3)], 1.0)).c("stone_dark") + extrude([(.32, .6)] + A + [(-.32, .6)], .04).at(0, 0, .5).c("lava") + extrude([(.22, .6)] + arc2(.22, 0, 180, 9, 0, .72) + [(-.22, .6)], .06).at(0, 0, .5).c("glow_yellow") + sum(box(.12, .1, .08).at(0, .4, 0).rz(q).at(0, .75, .5) for q in range(-90, 91, 22)).c("stone_light") + box(.9, .1, .25).at(0, .5, .55).c("stone") + box(.5, 1.0, .5).at(0, 1.6, -.1).c("brick") + box(.6, .1, .6).at(0, 2.6, -.1).c("stone_dark")
    if k == "kiln":
        return cyl(.4, .7, 14).at(0, .2, 0).c("silver") + sum(torus(.4, .012, 14, 4).at(0, y, 0) for y in (.3, .55, .8)).c("steel") + cyl(.42, .1, 14).at(0, .9, 0).c("sandstone") + (cyl(.02, .2, 6).at(.25, 0, 0)).rad(4, start=45).c("gunmetal") + box(.2, .4, .1, .01).at(0, .35, .42).c("black") + box(.12, .06, .02).at(0, .64, .47).c("glow_red") + cyl(.025, .02, 10).rx(90).at(0, .5, .47).c("silver") + cyl(.03, .03, 8).rx(90).at(.28, .6, .28).c("glow_orange")
    if k == "printer_3d":
        o = Obj(box(.44, .06, .44, .008).c("black") + (box(.03, .5, .03).at(.19, .06, -.05)).mx().c("orange") + box(.44, .03, .04).at(0, .54, -.05).c("orange") + box(.12, .05, .02).at(.1, .01, .22).c("glow_blue") + pipe(.09, .03, .05, 16).at(0, -.025, 0).rz(90).at(0, .66, -.05).c("red") + tube([(0, .7, .0), (0, .6, .06), (0, .44, .03)], .003, 4).c("red"))
        return o.node("bed", box(.26, .012, .26).at(0, .09, 0).c("gunmetal") + (cyl(.05, .05, 12).at(0, .102, 0) + cyl(.035, .04, 12).at(0, .152, 0)).c("red"), Z0).node("head", box(.38, .03, .03).at(0, .24, -.05).c("silver") + box(.07, .08, .06, .006).at(0, .22, -.01).c("black") + cone(.012, .025, 6).rx(180).at(0, .22, -.01).c("brass"), Z0).anim("print", {"bed": [(0, Z0, (0, 0, -.04)), (.5, Z0, (0, 0, .04)), (1, Z0, (0, 0, -.04))], "head": [(0, Z0, (0, 0, 0)), (1, Z0, (0, .012, 0))]})
    if k == "cnc_mill":
        o = Obj(box(1.6, .7, 1.1, .02).c("gray") + box(1.6, 1.4, .08).at(0, .7, -.5).c("white") + (box(.08, 1.4, 1.1).at(.76, .7, 0)).mx().c("white") + box(1.6, .15, 1.1).at(0, 2.05, 0).c("blue") + box(.75, 1.3, .03).at(-.33, .72, .52).c("glass") + box(.3, .5, .12, .01).at(.95, 1.3, .5).c("gunmetal") + box(.22, .18, .02).at(.95, 1.56, .56).c("glow_cyan") + box(1.2, .08, .6).at(0, .7, 0).c("steel") + box(.25, .12, .2).at(0, .78, 0).c("silver") + cyl(.03, .3, 8).at(.7, 2.2, -.4).c("gray") + cyl(.045, .1, 10).at(.7, 2.45, -.4).c("glow_green"))
        return o.node("spindle", box(.3, .5, .3, .02).at(0, 1.4, -.05).c("gunmetal") + cyl(.05, .2, 10).at(0, 1.22, -.05).c("silver") + cyl(.014, .18, 6).at(0, 1.06, -.05).c("steel"), Z0).anim("mill", {"spindle": [(0, Z0, (-.2, 0, 0)), (.6, Z0, (-.2, -.14, 0)), (1.8, Z0, (.2, -.14, 0)), (2.4, Z0, (.2, 0, 0)), (3.2, Z0, (-.2, 0, 0))]})
    return box(.3, .03, .3).c("gunmetal") + cyl(.015, .5, 8).at(0, .03, -.1).c("silver") + box(.08, .07, .16, .01).at(0, .32, -.05).c("red") + cyl(.03, .16, 10).at(0, .24, .05).c("yellow") + cyl(.005, .1, 6).at(0, .14, .05).c("silver") + rod((.04, .36, -.02), (.16, .3, .06), .008, 5).c("black")


@model("factory industrial machine automation tycoon", v={n: dict(k=n) for n in ("conveyor_straight", "conveyor_curve", "conveyor_ramp", "conveyor_end", "robot_arm", "robot_gripper", "press", "mixer_tank", "hopper", "silo_small", "storage_tank", "boiler", "smokestack", "cooling_tower", "pipe_straight", "pipe_elbow", "pipe_tee", "pipe_valve", "pipe_gauge", "pallet", "pallet_boxes", "pallet_jack", "drum_steel", "drum_toxic", "gear_big", "gear_train", "piston", "control_console", "fuse_box", "transformer", "warning_light", "emergency_stop", "exhaust_fan", "overhead_crane", "cable_spool_big", "i_beam", "steel_coil", "crucible", "ingot_mold", "catwalk", "assembly_station", "packaging_machine", "scanner_gate", "shelf_rack", "belt_sorter")}, limit=7000)
def factory(k):
    if k.startswith("conveyor"):
        t = k[9:]
        if t == "curve":
            A = [math.radians(a) for a in range(0, 91, 10)]
            arc = lambda r0, r1, y0, y1: flip(slab([(r1 * math.cos(a), r1 * math.sin(a)) for a in A] + [(r0 * math.cos(a), r0 * math.sin(a)) for a in A[::-1]], y1 - y0)).at(0, y0, 0)
            return (arc(.6, 1.4, .62, .7).c("rubber") + (arc(1.4, 1.5, .56, .76) + arc(.5, .6, .56, .76)).c("yellow") + sum(rod((.62 * math.cos(a), .702, -.62 * math.sin(a)), (1.38 * math.cos(a), .702, -1.38 * math.sin(a)), .01, 4) for a in A[1:-1]).c("gray") + sum(cyl(.03, .56, 7).at(r * math.cos(a), 0, -r * math.sin(a)) for r in (.55, 1.45) for a in (A[1], A[-2])).c("gunmetal")).at(-1, 0, 1)
        L = 2 if t != "end" else 1
        belt = box(.8, .08, L).at(0, .62, 0).c("rubber") + (box(.1, .2, L).at(.45, .56, 0)).mx().c("yellow") + sum(box(.78, .012, .02).at(0, .698, -L / 2 + .125 + i * .25) for i in range(int(L * 4))).c("gray") + (box(.02, .08, .16).at(.505, .62, -L / 2 + .25).rep(L * 2, 0, 0, .5)).mx().c("black")
        lg = (box(.06, .58, .06).at(.45, 0, L / 2 - .2)).mx().mz().c("gunmetal") + (box(.84, .05, .05).at(0, .2, L / 2 - .2)).mz().c("gunmetal")
        if t == "ramp":
            r = math.degrees(math.atan2(1, 2))
            return belt.at(0, -.66, 0).sc(1, 1, 1.118).rx(r).at(0, 1.16, 0) + (box(.06, .75, .06).at(.45, 0, .8) + box(.06, 1.5, .06).at(.45, 0, -.8)).mx().c("gunmetal")
        if t == "end":
            return belt + lg + (cyl(.075, .8, 12).at(0, -.4, 0).rz(90).at(0, .635, .5)).c("silver") + box(.12, .16, .14).at(.55, .56, .3).c("blue")
        return belt + lg
    if k in ("robot_arm", "robot_gripper"):
        o = Obj(cyl(.35, .1, 18).c("gunmetal") + cyl(.25, .15, 16).at(0, .1, 0).c("black"))
        o.node("base", cyl(.22, .25, 14).at(0, .25, 0).c("orange") + (box(.08, .35, .3, .03).at(.15, .45, 0)).mx().c("orange"), Z0)
        o.node("lower", box(.2, .95, .22, .05).at(0, .6, 0).c("orange") + cyl(.13, .4, 14).at(0, -.2, 0).rz(90).at(0, .65, 0).c("black") + tube([(-.13, .75, -.08), (-.15, 1.1, -.12), (-.13, 1.45, -.08)], .02, 6).c("black"), (0, .65, 0), "base")
        o.node("upper", box(.18, .2, .85, .05).at(0, 1.42, .3).c("orange") + cyl(.12, .34, 14).at(0, -.17, 0).rz(90).at(0, 1.5, 0).c("black"), (0, 1.5, 0), "lower")
        o.node("wrist", cyl(.07, .12, 12).rx(90).at(0, 1.52, .72).c("gunmetal") + cyl(.1, .04, 12).rx(90).at(0, 1.52, .84).c("silver") + (cone(.03, .22, 8).rx(90).at(0, 1.52, .88).c("brass") + ico(.025, 0).at(0, 1.52, 1.1).c("glow_orange") if k == "robot_arm" else (box(.03, .08, .2).at(.07, 1.48, .88)).mx().c("silver") + (box(.03, .08, .05).at(.05, 1.48, 1.04)).mx().c("black")), (0, 1.52, .72), "upper")
        return o.anim("work", {"base": [(0, Z0), (1, (0, 70, 0)), (2.2, (0, 70, 0)), (3.2, Z0), (4.4, Z0)], "lower": [(0, (20, 0, 0)), (1, (-5, 0, 0)), (1.6, (30, 0, 0)), (2.2, (-5, 0, 0)), (3.2, (0, 0, 0)), (3.8, (35, 0, 0)), (4.4, (20, 0, 0))], "upper": [(0, (10, 0, 0)), (1, (-10, 0, 0)), (1.6, (25, 0, 0)), (2.2, (-10, 0, 0)), (3.8, (25, 0, 0)), (4.4, (10, 0, 0))], "wrist": [(0, Z0), (1.6, (25, 0, 0)), (2.2, Z0), (3.8, (25, 0, 0)), (4.4, Z0)]})
    if k == "press":
        o = Obj(box(1.4, .6, 1.0, .02).c("green") + (box(.2, 1.5, .8, .02).at(.58, .6, 0)).mx().c("green") + box(1.4, .4, 1.0, .02).at(0, 2.1, 0).c("green") + box(.8, .06, .7).at(0, .6, 0).c("steel") + sum(box(.18, .1, .02).at(-.6 + i * .24, 2.12, .5).c("yellow" if i % 2 else "black") for i in range(6)) + (cyl(.03, .02, 10).rx(90).at(.58, 1.1, .4).c("glow_red") + cyl(.03, .02, 10).rx(90).at(.58, 1.0, .4).c("glow_green")))
        return o.node("ram", cyl(.14, .5, 14).at(0, 1.7, 0).c("silver") + box(.75, .2, .65, .02).at(0, 1.5, 0).c("gunmetal"), Z0).anim("press", {"ram": [(0, Z0, Z0), (.25, Z0, (0, -.78, 0)), (.45, Z0, (0, -.78, 0)), (1.2, Z0, Z0)]})
    if k == "mixer_tank":
        o = Obj(pipe(.7, .66, 1.1, 20).at(0, .5, 0).c("silver") + cyl(.66, .05, 20).at(0, .5, 0).c("silver") + cyl(.66, .02, 20).at(0, 1.4, 0).c("chocolate") + (cyl(.05, .5, 8).at(.55, 0, 0)).rad(4, start=45).c("steel") + box(1.5, .1, .16).at(0, 1.62, 0).c("steel") + cyl(.13, .3, 12).at(0, 1.72, 0).c("blue") + tube([(0, .5, .3), (0, .3, .4), (0, .3, .8)], .05, 8).c("steel"))
        return o.node("paddle", cyl(.03, 1.05, 8).at(0, .6, 0).c("steel") + (box(.45, .3, .03).rx(20).at(.25, 1.25, 0)).rad(3).c("gray"), Z0).anim("stir", {"paddle": spin((0, 1, 0), 2)})
    if k in ("hopper", "silo_small"):
        if k == "hopper":
            return flip(loft([[(-.15, .9, -.15), (.15, .9, -.15), (.15, .9, .15), (-.15, .9, .15)], [(-.7, 1.7, -.7), (.7, 1.7, -.7), (.7, 1.7, .7), (-.7, 1.7, .7)], [(-.7, 2.0, -.7), (.7, 2.0, -.7), (.7, 2.0, .7), (-.7, 2.0, .7)], [(-.62, 2.0, -.62), (.62, 2.0, -.62), (.62, 2.0, .62), (-.62, 2.0, .62)], [(-.62, 1.75, -.62), (.62, 1.75, -.62), (.62, 1.75, .62), (-.62, 1.75, .62)]])).c("yellow") + ground(1.2, 1.2, 5, lambda x, z: .18 * math.cos(x * 2) * math.cos(z * 2), .05).at(0, 1.78, 0).c("bronze") + legs(1.4, 1.4, 1.75, .09).c("gunmetal") + box(.34, .12, .34).at(0, .8, 0).c("gunmetal") + (beam((.65, .3, .65), (.65, 1.4, -.65), .05, .05)).mx().c("gunmetal")
        return cyl(.8, 2.2, 20).at(0, 1.2, 0).c("silver") + cone(.86, .5, 20).at(0, 3.4, 0).c("gray") + cone(.8, .8, 20).rx(180).at(0, 1.2, 0).c("gray") + (cyl(.06, 1.6, 8).at(.75, 0, 0)).rad(4, start=45).c("steel") + sum(torus(.8, .025, 20, 4).at(0, y, 0) for y in (1.3, 1.9, 2.5, 3.1)).c("gray") + (rod((.12, .3, .84), (.12, 3.5, .84), .015, 5)).mx().c("yellow") + sum(rod((-.12, .4 + i * .3, .84), (.12, .4 + i * .3, .84), .012, 5) for i in range(11)).c("yellow")
    if k == "storage_tank":
        return (cyl(.6, 2.2, 18).at(0, -1.1, 0).rz(90) + (dome(.6, 18, 4, .25).rz(-90).at(1.1, 0, 0)).mx()).at(0, .95, 0).c("white") + (box(.15, .5, 1.0).at(.7, 0, 0)).mx().c("concrete") + (torus(.605, .025, 18, 4).rz(90).at(.7, .95, 0)).mx().c("steel") + cyl(.15, .15, 12).at(0, 1.5, 0).c("gray") + tube([(.3, 1.5, 0), (.3, 1.75, 0), (1.6, 1.75, 0), (1.6, 0, 0)], .05, 8).c("yellow") + box(.36, .36, .02).at(0, -.18, 0).rz(45).at(0, .95, .61).c("red") + text("GAS", .12, .01).at(0, .89, .62).c("white")
    if k == "boiler":
        return cyl(.5, 1.5, 18).at(0, .2, 0).c("copper") + dome(.5, 18, 4, .3).at(0, 1.7, 0).c("copper") + sum(torus(.5, .03, 18, 4).at(0, y, 0) for y in (.25, .95, 1.68)).c("brass") + (box(.1, .22, .1).at(.33, 0, .33)).mx().mz().c("iron") + box(.4, .3, .06, .01).at(0, .4, .48).c("iron") + box(.28, .16, .02).at(0, .47, .51).c("glow_orange") + (cyl(.1, .04, 14).rx(90).at(0, 1.2, .49).c("brass") + cyl(.085, .01, 14).rx(90).at(0, 1.2, .53).c("white") + rod((0, 1.2, .545), (.05, 1.25, .545), .006, 4).c("red")) + tube([(0, 1.95, 0), (0, 2.3, 0), (.5, 2.3, 0), (.8, 2.3, 0)], .07, 8).c("brass") + torus(.1, .018, 12, 5).rx(90).at(.4, 1.3, .38).c("red")
    if k in ("smokestack", "cooling_tower"):
        if k == "smokestack":
            return lathe([(1.0, 0), (.6, 12), (.72, 12), (.72, 12.3), (.5, 12.3), (.5, 11.8), (0, 11.8)], 18).c("brick") + box(2.4, .6, 2.4).c("concrete") + sum(pipe(.62 + (11 - y) * .034, .5, .7, 18).at(0, y, 0).c("white") for y in (8.2, 10.2))
        P = [(4, 0), (3.2, 2.5), (2.6, 5.5), (2.5, 7), (2.8, 9)]
        return lathe(P + [(r - .2, y) for r, y in P[::-1]], 28, loop=True).at(0, .8, 0).c("concrete") + (box(.2, 1.0, .2).at(3.9, 0, 0)).rad(16).c("gray") + pipe(2.83, 2.5, .3, 28).at(0, 9.6, 0).c("red") + cyl(3.8, .1, 28).c("water")
    fl = lambda: pipe(.21, .1, .05, 14)
    if k.startswith("pipe_"):
        t = k[5:]
        if t == "elbow":
            return pipe(.15, .13, .6, 14).c("teal") + tube([(math.cos(a) * .4 - .4, .6 + math.sin(a) * .4, 0) for a in np.linspace(0, math.pi / 2, 7)], .15, 14).c("teal") + pipe(.15, .13, .6, 14).rz(90).at(-.4, 1.0, 0).c("teal") + (fl() + fl().at(0, .55, 0) + fl().rz(90).at(-.95, 1.0, 0) + fl().rz(90).at(-.4, 1.0, 0)).c("gunmetal")
        m = pipe(.15, .13, 2, 14).at(0, -1, 0).rz(90).at(0, .21, 0).c("teal") + (fl().rz(90).at(1.0, .21, 0) + fl().rz(90).at(-.95, .21, 0)).c("gunmetal")
        if t == "straight":
            return m + fl().rz(90).at(.025, .21, 0).c("gunmetal")
        if t == "tee":
            return m + pipe(.15, .13, .8, 14).at(0, .21, 0).c("teal") + fl().at(0, .96, 0).c("gunmetal")
        if t == "valve":
            return Obj(m + ico(.22, 2).at(0, .21, 0).c("teal") + cyl(.05, .25, 9).at(0, .4, 0).c("gunmetal")).node("wheel", torus(.16, .022, 18, 6).at(0, .68, 0).c("red") + (rod((0, .68, 0), (.16, .68, 0), .014, 5)).rad(4).c("red") + cyl(.03, .06, 8).at(0, .64, 0).c("gunmetal"), Z0).anim("turn", {"wheel": spin((0, 1, 0), 2)})
        return Obj(m + cyl(.03, .25, 8).at(0, .33, 0).c("brass") + cyl(.15, .06, 18).rx(90).at(0, .7, -.03).c("brass") + cyl(.13, .01, 18).rx(90).at(0, .7, .03).c("white") + sum(box(.012, .03, .006).at(0, .09, .042).rz(q).at(0, .7, 0) for q in range(-120, 121, 30)).c("black")).node("needle", box(.012, .1, .008).at(0, .7, .045).c("red"), (0, .7, 0)).anim("rise", {"needle": [(0, (0, 0, 110)), (1.5, (0, 0, -60)), (1.7, (0, 0, -50)), (3, (0, 0, 110))]})
    if k in ("pallet", "pallet_boxes"):
        p = (box(1.2, .02, .1).at(0, .12, -.45).rep(7, 0, 0, .15) + (box(.1, .1, 1.0).at(.5, .02, 0)).mx() + box(.1, .1, 1.0).at(0, .02, 0) + (box(1.2, .02, .1).at(0, 0, .43)).mz() + box(1.2, .02, .1)).c("plank")
        if k == "pallet":
            return p
        return p + sum((box(.38, .3, .48, .005).c("wood_light") + box(.385, .01, .06).at(0, .298, 0).c("sand") + box(.06, .302, .485).c("sand")).at(x, .14 + y * .305, z) for x in (-.39, 0, .39) for z in (-.245, .245) for y in range(3) if not (y == 2 and x > .3))
    if k == "pallet_jack":
        return (box(.16, .06, 1.15, .01).at(.18, .06, .3)).mx().c("yellow") + box(.55, .3, .2, .02).at(0, .06, -.35).c("yellow") + cyl(.05, .3, 10).at(0, .3, -.4).c("silver") + rod((0, .3, -.45), (0, 1.15, -.75), .02, 7).c("yellow") + torus(.09, .016, 12, 5).sc(1.3, 1, 1).rx(70).at(0, 1.24, -.78).c("black") + (cyl(.09, .05, 12).at(0, -.025, 0).rz(90).at(.05, .09, -.45)).mx().c("black") + (cyl(.04, .1, 9).at(0, -.05, 0).rz(90).at(.18, .04, .8)).mx().c("black")
    if k in ("drum_steel", "drum_toxic"):
        c = "blue" if k == "drum_steel" else "yellow"
        m = cyl(.29, .88, 18).c(c) + sum(torus(.29, .012, 18, 4).at(0, y, 0) for y in (.01, .3, .59, .87)).c(c) + cyl(.035, .015, 9).at(.17, .88, 0).c("silver")
        return m + (box(.26, .22, .05).at(0, .34, .28).c("black") + (extrude(arc2(.09, 60, 120, 5) + [(.012, .02), (-.012, .02)], .01) + extrude(arc2(.09, 180, 240, 5) + [(-.01, -.012), (-.02, .008)], .01) + extrude(arc2(.09, 300, 360, 5) + [(.02, .008), (.01, -.012)], .01) + cyl(.012, .01, 8).at(0, -.005, 0).rx(90)).at(0, .45, .312).c("yellow") if k == "drum_toxic" else Mesh())
    G = lambda r, n, t, c: (extrude(gear(n, r, r * .86), t).c(c) + cyl(r * .55, t * 1.15, 18).at(0, -t * .575, 0).rx(90).c("gunmetal") + cyl(r * .16, t * 1.4, 10).at(0, -t * .7, 0).rx(90).c("silver"))
    if k == "gear_big":
        return Obj(None).node("gear", G(.6, 18, .16, "steel").at(0, .6, 0), (0, .6, 0)).anim("turn", {"gear": spin((0, 0, 1), 4)})
    if k == "gear_train":
        o = Obj(box(1.9, .12, .3).c("gunmetal") + (box(.1, .7, .06).at(-.42, .1, -.1) + box(.1, .75, .06).at(.42, .1, -.1)).c("gunmetal"))
        a = [(0, Z0), (1.5, (0, 0, 90)), (3, (0, 0, 180)), (4.5, (0, 0, 270)), (6, (0, 0, 360))]
        o.node("gear_a", G(.5, 16, .1, "brass").at(-.42, .72, 0), (-.42, .72, 0)).node("gear_b", G(.25, 8, .1, "steel").rz(22.5).at(.27, .72, 0), (.27, .72, 0)).node("gear_c", G(.36, 12, .1, "copper").rz(15).at(.27 + .56 * math.cos(.9), .72 + .56 * math.sin(.9), 0), (.27 + .56 * math.cos(.9), .72 + .56 * math.sin(.9), 0))
        return o.anim("turn", {"gear_a": a, "gear_b": [(t / 2, (0, 0, -z)) for t, (x, y, z) in a] + [(3 + t / 2, (0, 0, -360 - z)) for t, (x, y, z) in a[1:]], "gear_c": [(t * .75, (0, 0, z)) for t, (x, y, z) in a] + [(6, (0, 0, 480))]})
    if k == "piston":
        return Obj(pipe(.2, .16, .6, 16).c("silver") + cyl(.22, .06, 16).c("gunmetal")).node("rod", cyl(.155, .14, 16).at(0, .3, 0).c("steel") + cyl(.05, .6, 9).at(0, .4, 0).c("chrome") + box(.3, .08, .3, .02).at(0, 1.0, 0).c("orange"), Z0).anim("pump", {"rod": [(0, Z0, Z0), (.4, Z0, (0, -.22, 0)), (.8, Z0, Z0)]})
    if k == "control_console":
        g = rng(8)
        pan = box(1.4, .04, .55).c("gunmetal") + sum((cyl(.02, .02, 8) if g.random() < .5 else box(.035, .025, .035)).at(-.6 + i * .1, .04, -.18 + j * .1).c(("glow_red", "glow_green", "glow_yellow", "glow_blue", "white")[int(g.integers(5))]) for i in range(7) for j in range(4)) + (box(.02, .012, .3).at(.2, .04, 0) + box(.02, .012, .3).at(.3, .04, 0) + box(.02, .012, .3).at(.4, .04, 0)).c("black") + (box(.05, .04, .03).at(.2, .045, .05) + box(.05, .04, .03).at(.3, .045, -.08) + box(.05, .04, .03).at(.4, .045, .1)).c("red") + cyl(.05, .04, 12).at(.58, .04, .1).c("red") + cyl(.06, .015, 12).at(.58, .04, .1).c("yellow")
        return box(1.4, .75, .5, .01).at(0, 0, -.05).c("gray") + pan.rx(18).at(0, .82, .02) + box(1.4, .7, .1, .01).at(0, .85, -.3).c("gray") + (box(.4, .28, .02).at(-.42, 1.12, -.245).c("glow_green") + box(.4, .28, .02).at(.02, 1.12, -.245).c("glow_blue")) + (cyl(.09, .02, 14).rx(90).at(.45, 1.35, -.25).c("white") + rod((.45, 1.35, -.22), (.5, 1.4, -.22), .006, 4).c("red"))
    if k == "fuse_box":
        o = Obj(box(.4, .55, .1).c("gray") + box(.34, .48, .01).at(0, .035, .05).c("gunmetal") + sum(box(.1, .035, .025).at(x, .08 + i * .055, .055).c("black") for x in (-.07, .07) for i in range(7)) + sum(box(.025, .02, .03).at(x * .6, .087 + i * .055, .06).c("orange") for x in (-.07, .07) for i in range(7)) + cyl(.02, .3, 7).at(0, .55, 0).c("silver"))
        return o.node("door", box(.4, .55, .02).at(0, 0, .09).c("gray") + extrude([(0, 0), (.05, .07), (.015, .07), (.04, .15), (-.03, .06), (.005, .06)], .01).at(-.01, .22, .105).c("yellow") + box(.02, .06, .02).at(.16, .25, .105).c("silver"), (-.2, 0, .08)).anim("open", {"door": [(0, Z0), (.6, (0, -115, 0))]})
    if k == "transformer":
        return box(1.2, 1.1, .8, .02).at(0, .15, 0).c("green") + box(1.4, .15, 1.0).c("concrete") + (box(.02, .9, .12).at(.62, .25, -.3).rep(5, 0, 0, .15)).mx().c("grass_dark") + sum(lathe([(.06, 0), (.1, .05), (.06, .08), (.1, .13), (.06, .16), (.1, .21), (.05, .25), (.03, .4), (0, .4)], 10).at(x, 1.25, 0) for x in (-.35, 0, .35)).c("bark") + box(.3, .3, .012).at(0, .6, .4).c("yellow") + extrude([(0, 0), (.06, .1), (.02, .1), (.05, .22), (-.05, .08), (.0, .08)], .012).at(0, .64, .41).c("black")
    if k == "warning_light":
        return Obj(cyl(.12, .06, 14).c("gunmetal") + dome(.1, 14, 4, .16).at(0, .06, 0).c("glass_amber")).node("beacon", box(.1, .1, .02).at(0, .07, 0).c("glow_orange") + cyl(.03, .1, 8).at(0, .07, 0).c("glow_yellow"), Z0).anim("spin", {"beacon": spin((0, 1, 0), 1)})
    if k == "emergency_stop":
        return Obj(box(.16, .16, .08, .01).c("yellow") + cyl(.05, .02, 14).rx(90).at(0, .08, .04).c("black")).node("button", cyl(.02, .03, 8).rx(90).at(0, .08, .05).c("silver") + cyl(.045, .025, 14, .04).rx(90).at(0, .08, .075).c("red"), Z0).anim("press", {"button": [(0, Z0, Z0), (.1, Z0, (0, 0, -.025)), (.6, Z0, (0, 0, -.025)), (.75, Z0, Z0)]})
    if k == "exhaust_fan":
        fr = (box(1.0, .06, .25) + box(1.0, .06, .25).at(0, .94, 0) + (box(.06, 1.0, .25).at(.47, 0, 0)).mx()).c("steel")
        return Obj(fr + pipe(.47, .43, .2, 22).rx(90).at(0, .5, -.1).c("gray") + (rod((-.45, .5, -.1), (.45, .5, -.1), .012, 5) + rod((0, .05, -.1), (0, .95, -.1), .012, 5)).c("steel") + (box(.1, .1, .22).at(.43, 0, 0)).mx().c("steel")).node("blades", cyl(.08, .1, 10).rx(90).at(0, .5, -.03).c("gunmetal") + sum(box(.14, .36, .015).ry(25).at(0, .05, 0).rz(q).at(0, .5, .02) for q in range(0, 360, 72)).c("silver"), (0, .5, 0)).anim("spin", {"blades": spin((0, 0, 1), .8)})
    if k == "overhead_crane":
        o = Obj((extrude([(-.12, 0), (.12, 0), (.12, .05), (.03, .05), (.03, .35), (.12, .35), (.12, .4), (-.12, .4), (-.12, .35), (-.03, .35), (-.03, .05), (-.12, .05)], 4).at(2.5, 3.6, 0)).mx().c("gunmetal") + (box(.25, 3.6, .25).at(2.5, 0, 1.8)).mx().mz().c("gunmetal"))
        o.node("bridge", (box(4.8, .3, .15).at(0, 4.05, .35)).mz().c("yellow") + (box(.3, .3, 1.0).at(2.45, 4.0, 0)).mx().c("yellow") + sum(box(.2, .302, .152).at(-2 + i * 1.0, 4.05, .35) for i in range(5)).c("black"), Z0)
        o.node("trolley", box(.6, .3, .9, .02).at(0, 4.35, 0).c("red") + (rod((.06, 4.3, 0), (.06, 2.4, 0), .015, 5)).mx().c("black"), Z0, "bridge").node("hook", box(.25, .25, .15, .02).at(0, 2.2, 0).c("yellow") + tube([(0, 2.2, 0), (0, 2.08, 0), (.08, 1.98, 0), (.04, 1.88, 0), (-.05, 1.9, 0), (-.08, 1.98, 0)], [.03, .03, .035, .03, .025, .008], 7).c("steel"), Z0, "trolley")
        return o.anim("travel", {"bridge": [(0, Z0, (0, 0, -.9)), (2, Z0, (0, 0, .9)), (4, Z0, (0, 0, -.9))], "trolley": [(0, Z0, (-1.2, 0, 0)), (2, Z0, (1.2, 0, 0)), (4, Z0, (-1.2, 0, 0))]})
    if k == "cable_spool_big":
        return (pipe(.6, .08, .06, 22).rx(90).at(0, .6, .3) + pipe(.6, .08, .06, 22).rx(90).at(0, .6, -.36)).c("plank") + cyl(.38, .62, 20).rx(90).at(0, .6, -.31).c("black") + sum(torus(.385, .02, 20, 4).rx(90).at(0, .6, -.27 + i * .06) for i in range(10)).c("charcoal") + (cyl(.02, .01, 6).rx(90).at(0, .42, .36)).c("steel")
    if k == "i_beam":
        return extrude([(-.1, 0), (.1, 0), (.1, .025), (.015, .025), (.015, .215), (.1, .215), (.1, .24), (-.1, .24), (-.1, .215), (-.015, .215), (-.015, .025), (-.1, .025)], 3).c("red_dark")
    if k == "steel_coil":
        return pipe(.6, .25, 1.0, 26).at(0, -.5, 0).rz(90).at(0, .6, 0).c("silver") + (pipe(.5, .48, 1.004, 26) + pipe(.4, .38, 1.004, 26)).at(0, -.502, 0).rz(90).at(0, .6, 0).c("steel") + torus(.602, .012, 26, 4).rz(90).at(0, .6, 0).c("black") + (wedge(1.0, .15, .25).at(0, 0, .42)).mz().c("wood")
    if k == "crucible":
        o = Obj((box(.12, 1.5, .3).at(.75, 0, 0) + box(.3, .08, .7).at(.75, 0, 0)).mx().c("gunmetal"))
        return o.node("pot", lathe([(0, .7), (.35, .72), (.5, 1.1), (.55, 1.6), (.47, 1.6), (.44, 1.45), (0, 1.45)], 16).c("iron") + cyl(.45, .02, 16).at(0, 1.47, 0).c("lava") + (cyl(.06, .3, 9).rz(-90).at(.5, 1.3, 0)).mx().c("steel") + box(.16, .06, .2).at(0, 1.55, .52).c("iron"), (0, 1.3, 0)).anim("pour", {"pot": [(0, Z0), (1.5, (75, 0, 0)), (2.5, (75, 0, 0)), (4, Z0)]})
    if k == "ingot_mold":
        return sum((box(.12, .08, .32).at(x, 0, 0)).c("gunmetal") + box(.08, .012, .27).at(x, .072, 0).c(c) for x, c in ((-.13, "lava"), (0, "glow_orange"), (.13, "gold"))) + (box(.02, .05, .06).at(.2, .02, 0)).mx().c("iron")
    if k == "catwalk":
        return box(1.2, .05, 3).at(0, 1.2, 0).c("steel") + sum(box(1.18, .012, .02).at(0, 1.25, -1.4 + i * .2) for i in range(15)).c("gunmetal") + (sum(rod((.58, 1.2, z), (.58, 2.2, z), .02, 6) for z in (-1.45, 0, 1.45)) + rod((.58, 2.2, -1.45), (.58, 2.2, 1.45), .025, 6) + rod((.58, 1.75, -1.45), (.58, 1.75, 1.45), .018, 6)).mx().c("yellow") + (box(.08, 1.2, .08).at(.52, 0, 1.4)).mx().mz().c("gunmetal")
    if k == "assembly_station":
        return box(1.4, .05, .7).at(0, .9, 0).c("white") + legs(1.4, .7, .9, .06).c("blue") + (box(.05, 1.1, .05).at(.65, .95, -.32)).mx().c("blue") + box(1.35, .03, .25).at(0, 1.45, -.25).c("steel") + sum((box(.2, .12, .22, .01).c(c) + box(.16, .02, .18).at(0, .11, 0).c("black")).at(x, 1.48, -.24) for x, c in ((-.5, "red"), (-.25, "yellow"), (0, "blue"), (.25, "green"), (.5, "orange"))) + box(1.2, .04, .1).at(0, 2.0, -.2).c("glow_white") + box(1.35, .06, .16).at(0, 2.02, -.2).c("gray") + box(.4, .02, .3).at(0, .95, .1).c("teal") + box(.2, .06, .14).at(0, .97, .1).c("gunmetal") + sum(ico(.012, 0).at(-.06 + i * .04, 1.035, .12) for i in range(4)).c("glow_green")
    if k == "packaging_machine":
        return factory("conveyor_straight").sc(1, 1, 1.4) + box(1.3, 1.1, 1.2, .02).at(0, .85, 0).c("white") + box(.8, .45, 1.22).at(0, .72, 0).c("black") + box(1.32, .12, 1.22).at(0, 1.6, 0).c("orange") + box(.3, .25, .03).at(.4, 1.3, .6).c("glow_cyan") + (cyl(.03, .02, 9).rx(90).at(-.3, 1.4, .6).c("red") + cyl(.03, .02, 9).rx(90).at(-.4, 1.4, .6).c("green")) + (box(.4, .3, .35, .005).c("wood_light") + box(.41, .01, .06).at(0, .298, 0).c("sand")).at(0, .7, 1.1) + cyl(.04, .3, 8).at(-.5, 1.95, -.4).c("gray") + cyl(.05, .1, 9).at(-.5, 2.25, -.4).c("glow_green")
    if k == "scanner_gate":
        return (box(.2, 2.1, .5, .02).at(.6, 0, 0)).mx().c("gray") + box(1.4, .25, .5, .02).at(0, 2.1, 0).c("gray") + (box(.02, 1.6, .3).at(.495, .3, 0)).mx().c("glow_blue") + text("SCAN", .13, .02).at(0, 2.16, .25).c("glow_green") + box(.95, .02, .5).c("rubber")
    if k == "shelf_rack":
        return (box(.08, 3, .08).at(1.3, 0, .45)).mx().mz().c("blue") + sum((box(2.6, .12, .06).at(0, y, .45)).mz().c("orange") + box(2.5, .03, .9).at(0, y + .1, 0).c("plank") for y in (.15, 1.15, 2.15)) + (beam((1.3, .2, .45), (1.3, 1.1, -.45), .03, .03) + beam((1.3, 1.2, -.45), (1.3, 2.1, .45), .03, .03)).mx().c("blue") + sum(box(w, h, .6, .008).at(x, y + .13, 0).c(c) + box(w * .15, h + .004, .61).at(x, y + .13, 0).c("sand") for x, y, w, h, c in ((-.8, .15, .7, .6, "wood_light"), (.1, .15, .6, .45, "plank"), (.8, .15, .6, .7, "wood_light"), (-.6, 1.15, .9, .5, "plank"), (.6, 1.15, .7, .6, "wood_light"), (-.7, 2.15, .6, .4, "wood_light"), (.4, 2.15, .8, .5, "plank")))
    o = Obj(factory("conveyor_straight") + box(.2, 1.0, .3, .01).at(-.62, .3, 0).c("gunmetal") + box(.1, .1, .02).at(-.62, 1.15, .15).c("glow_green"))
    return o.node("arm", box(.7, .12, .05, .01).at(-.2, .8, 0).c("red") + cyl(.06, .2, 10).at(-.55, .74, 0).c("silver"), (-.55, 0, 0)).anim("sort", {"arm": [(0, (0, 65, 0)), (.3, (0, 0, 0)), (1, (0, 0, 0)), (1.3, (0, 65, 0)), (2, (0, 65, 0))]})


@model("science lab laboratory chemistry", v={n: dict(k=n) for n in ("microscope", "beaker_blue", "beaker_green", "flask_conical_red", "flask_conical_purple", "flask_round", "test_tube", "test_tube_rack", "bunsen_burner", "petri_dish", "measuring_cylinder", "pipette", "burette_stand", "centrifuge", "hotplate", "balance_scale", "digital_scale", "fume_hood", "bench", "dna_model", "atom_model", "molecule_water", "molecule_methane", "specimen_jar", "tesla_coil", "plasma_ball", "magnet", "prism", "newtons_cradle", "solar_system", "incubator", "cryo_tube", "goggles_box", "chalk_formula", "periodic_table", "distillation_set", "geiger_counter", "volcano_model")}, limit=7000)
def lab(k):
    gl = "glass"
    if k == "microscope":
        return box(.16, .025, .22, .008).c("charcoal") + tube(curve([(0, .02, -.08), (0, .15, -.1), (0, .26, -.06), (0, .28, .0)], 1), .02, 7).c("white") + box(.12, .012, .12).at(0, .11, .02).c("black") + cyl(.02, .02, 10).at(0, .025, .03).c("glow_white") + (cyl(.022, .1, 10).at(0, -.06, 0).c("white") + cyl(.018, .05, 10).at(0, .04, 0).c("black") + cyl(.026, .02, 12).at(0, -.075, 0).c("silver") + (cyl(.007, .035, 7, .009).at(.013, -.11, 0)).rad(3).c("silver")).rx(-18).at(0, .27, .03) + (cyl(.022, .012, 12).rz(-90).at(.02, .12, -.09)).mx().c("gray") + box(.05, .002, .02).at(0, .122, .025).c("glass_blue")
    if k.startswith("beaker"):
        c = "glow_blue" if k.endswith("blue") else "glow_green"
        return pipe(.05, .046, .13, 16).c(gl) + cyl(.046, .07, 16).at(0, .004, 0).c(c) + torus(.05, .003, 16, 4).at(0, .13, 0).c("white") + sum(box(.018, .002, .003).at(.0, .03 + i * .02, .05) for i in range(5)).c("white")
    if k.startswith("flask"):
        if k == "flask_round":
            return ico(.06, 2).at(0, .06, 0).c(gl) + dome(.052, 14, 4).rx(180).at(0, .06, 0).c("glow_orange") + pipe(.016, .013, .09, 12).at(0, .11, 0).c(gl) + torus(.017, .003, 12, 4).at(0, .2, 0).c("white") + pipe(.045, .036, .015, 14).c("bark")
        c = "red" if k.endswith("red") else "purple"
        return lathe([(.055, 0), (.06, .01), (.018, .1), (.018, .15), (.022, .155), (.014, .155), (.014, .1), (.05, .012), (0, .012)], 16).c(gl) + lathe([(0, .013), (.049, .013), (.03, .06), (0, .06)], 16).c(c) + sum(ico(.005, 0).at(x, .065 + i * .008, z).c(c) for i, (x, z) in enumerate(((.01, 0), (-.008, .006), (0, -.008))))
    if k == "test_tube":
        return pipe(.011, .0095, .1, 10).at(0, .011, 0).c(gl) + dome(.011, 10, 3).rx(180).at(0, .011, 0).c(gl) + cyl(.0092, .05, 10).at(0, .008, 0).c("glow_green") + cyl(.011, .016, 10, .009).rx(180).at(0, .125, 0).c("bark")
    if k == "test_tube_rack":
        return (box(.26, .012, .06) + box(.26, .01, .06).at(0, .07, 0) + (box(.012, .08, .06).at(.124, 0, 0)).mx()).c("wood") + sum(pipe(.011, .0095, .1, 9).at(x, .02, 0).c(gl) + cyl(.0092, h, 9).at(x, .02, 0).c(c) for x, h, c in ((-.095, .05, "red"), (-.057, .07, "glow_yellow"), (-.019, .04, "glow_blue"), (.019, .06, "purple"), (.057, .03, "glow_green"), (.095, .055, "orange")))
    if k == "bunsen_burner":
        return cyl(.045, .012, 14).c("gunmetal") + cyl(.01, .12, 10).at(0, .012, 0).c("brass") + cyl(.015, .02, 10).at(0, .03, 0).c("silver") + tube([(.01, .025, 0), (.05, .025, 0), (.1, .01, .03), (.15, .008, .02)], .005, 6).c("orange") + lathe([(0, .13), (.013, .145), (.009, .18), (0, .21)], 8).c("glow_blue") + lathe([(0, .135), (.006, .145), (0, .17)], 7).c("glow_cyan")
    if k == "petri_dish":
        return pipe(.045, .043, .012, 18).c(gl) + cyl(.043, .005, 18).c("cream") + sum(cyl(r, .002, 9).at(x, .005, z).c(c) for x, z, r, c in ((.01, .01, .012, "green"), (-.018, .008, .008, "olive"), (.012, -.02, .006, "purple"), (-.012, -.018, .009, "green"), (.028, -.002, .005, "yellow")))
    if k == "measuring_cylinder":
        return cyl(.035, .008, 6).c(gl) + pipe(.018, .016, .2, 14).at(0, .008, 0).c(gl) + cyl(.0155, .11, 14).at(0, .009, 0).c("glow_blue") + sum(box(.014 if i % 2 else .02, .0015, .002).at(0, .03 + i * .016, .018) for i in range(10)).c("white")
    if k == "pipette":
        return (cyl(.003, .1, 7).c(gl) + cyl(.006, .08, 8).at(0, .1, 0).c(gl) + ico(.014, 1).sc(1, 1.6, 1).at(0, .2, 0).c("red")).rz(75).at(.1, .016, 0)
    if k == "burette_stand":
        return box(.16, .015, .22).c("white") + cyl(.007, .6, 8).at(0, .015, -.08).c("silver") + rod((0, .5, -.08), (0, .5, .02), .006, 5).c("silver") + box(.03, .03, .03).at(0, .485, -.08).c("gunmetal") + pipe(.009, .0075, .35, 10).at(0, .25, .03).c(gl) + cyl(.0074, .22, 10).at(0, .25, .03).c("pink") + rod((-.02, .24, .03), (.02, .24, .03), .005, 5).c("blue") + cyl(.003, .05, 6).at(0, .19, .03).c(gl) + lab("flask_conical_red").at(0, .015, .03)
    if k == "centrifuge":
        return Obj(cyl(.2, .2, 18, .18).c("white") + pipe(.18, .15, .02, 18).at(0, .2, 0).c("blue") + box(.16, .08, .06, .01).rx(-20).at(0, .06, .18).c("gray") + box(.08, .03, .02).at(0, .1, .215).c("glow_green")).node("rotor", cyl(.14, .02, 18).at(0, .185, 0).c("gunmetal") + (cyl(.013, .04, 8).rz(-20).at(.09, .19, 0)).rad(6).c("red"), Z0).node("lid", dome(.18, 18, 3, .05).at(0, .22, 0).c("glass_blue"), (0, .22, -.18)).anim("spin", {"rotor": spin((0, 1, 0), .4)}).anim("open", {"lid": [(0, Z0), (.5, (-80, 0, 0))]})
    if k == "hotplate":
        return box(.2, .07, .22, .01).c("white") + box(.17, .008, .15).at(0, .07, -.025).c("charcoal") + (cyl(.018, .015, 10).rx(90).at(.055, .035, .11)).mx().c("black") + box(.05, .02, .003).at(0, .03, .111).c("glow_red") + lab("beaker_blue").at(0, .078, -.025)
    if k == "balance_scale":
        o = Obj(cyl(.09, .02, 16).c("brass") + lathe([(.012, 0), (.012, .3), (.02, .32), (0, .34)], 9).at(0, .02, 0).c("brass"))
        pan = lambda s: rod((s * .18, .32, 0), (s * .18 + .05, .14, 0), .002, 3).c("gold") + rod((s * .18, .32, 0), (s * .18 - .05, .14, 0), .002, 3).c("gold") + lathe([(0, .125), (.05, .135), (.06, .145), (.045, .14), (0, .133)], 14).at(s * .18, 0, 0).c("gold")
        o.node("beam", rod((-.18, .32, 0), (.18, .32, 0), .007, 6).c("gold") + ico(.013, 1).at(0, .32, 0).c("gold"), (0, .32, 0)).node("pan_l", pan(1), (.18, .32, 0), "beam").node("pan_r", pan(-1), (-.18, .32, 0), "beam")
        A = [(0, 8), (1, -8), (2, 5), (3, 0), (4, 8)]
        return o.anim("weigh", {"beam": [(t, (0, 0, a)) for t, a in A], "pan_l": [(t, (0, 0, -a)) for t, a in A], "pan_r": [(t, (0, 0, -a)) for t, a in A]})
    if k == "digital_scale":
        return box(.2, .04, .24, .008).c("lightgray") + cyl(.075, .01, 18).at(0, .045, -.025).c("silver") + box(.08, .002, .025).at(-.03, .04, .085).c("glow_green") + (box(.018, .004, .015).at(.045, .04, .085) + box(.018, .004, .015).at(.07, .04, .085)).c("blue")
    if k == "fume_hood":
        return box(1.4, .85, .7, .01).c("white") + box(1.45, .05, .75).at(0, .85, 0).c("charcoal") + box(1.4, 1.3, .05).at(0, .9, -.32).c("lightgray") + (box(.1, 1.3, .7).at(.65, .9, 0)).mx().c("white") + box(1.4, .3, .7).at(0, 2.2, 0).c("white") + box(1.2, .6, .02).at(0, 1.6, .33).c("glass") + box(1.2, .04, .04).at(0, 1.58, .34).c("silver") + (box(.55, .7, .02).at(.31, .08, .35)).mx().c("lightgray") + (box(.02, .16, .02).at(.06, .4, .37)).mx().c("silver") + cyl(.15, .4, 12).at(0, 2.5, 0).c("silver") + lab("flask_conical_purple").at(-.25, .9, 0) + lab("test_tube_rack").at(.2, .9, 0)
    if k == "bench":
        return box(2.4, .8, .7, .01).c("white") + box(2.5, .05, .8).at(0, .8, 0).c("charcoal") + (box(.55, .3, .02).at(-.87, .45, .35) + box(.55, .3, .02).at(-.87, .1, .35) + box(.55, .3, .02).at(.0, .45, .35) + box(.55, .3, .02).at(0, .1, .35)).c("lightgray") + (box(.16, .02, .02).at(-.87, .6, .37) + box(.16, .02, .02).at(-.87, .25, .37) + box(.16, .02, .02).at(0, .6, .37) + box(.16, .02, .02).at(0, .25, .37)).c("silver") + box(.45, .01, .4).at(.85, .846, .05).c("gray") + tube([(.85, .85, -.25), (.85, 1.15, -.25), (.85, 1.18, -.15), (.85, 1.1, -.08)], .012, 6).c("silver") + lab("microscope").at(-.8, .85, .05) + lab("test_tube_rack").at(-.35, .85, .1) + lab("beaker_green").at(.0, .85, 0) + lab("flask_conical_red").at(.2, .85, .1)
    if k == "dna_model":
        m = cyl(.09, .02, 14).c("wood_dark")
        for i in range(16):
            a, y = i * .45, .06 + i * .032
            p, q = (math.cos(a) * .07, y, math.sin(a) * .07), (-math.cos(a) * .07, y, -math.sin(a) * .07)
            c = (("red", "yellow"), ("blue", "green"))[i % 2]
            m += rod(p, (0, y, 0), .005, 5).c(c[0]) + rod(q, (0, y, 0), .005, 5).c(c[1]) + ico(.014, 1).at(*p).c("purple") + ico(.014, 1).at(*q).c("orange")
        return m + cyl(.004, .52, 5).at(0, .02, 0).c("silver")
    if k == "atom_model":
        o = Obj(cyl(.09, .02, 14).c("black") + cyl(.006, .22, 6).at(0, .02, 0).c("silver") + sum(ico(.028, 1).at(*p).c("red" if i % 2 else "blue") for i, p in enumerate(((.02, .27, 0), (-.02, .27, .01), (0, .3, .015), (0, .25, -.015), (.01, .285, -.02), (-.015, .265, .025)))))
        an = {}
        for i, (rz, c) in enumerate(((0, "glow_cyan"), (60, "glow_yellow"), (-60, "glow_pink"))):
            o.body += (torus(.18, .003, 26, 4).rz(rz)).at(0, .27, 0).c("silver")
            pts = [(j * .15, (0, 0, 0), tuple(float(w) for w in (math.cos(j * math.tau / 12) * .18 * math.cos(math.radians(rz)) - .18 * math.cos(math.radians(rz)), math.cos(j * math.tau / 12) * .18 * math.sin(math.radians(rz)) - .18 * math.sin(math.radians(rz)), math.sin(j * math.tau / 12) * .18))) for j in range(13)]
            o.node(f"electron_{i + 1}", ico(.013, 1).at(.18 * math.cos(math.radians(rz)), .27 + .18 * math.sin(math.radians(rz)), 0).c(c), Z0)
            an[f"electron_{i + 1}"] = pts
        return o.anim("orbit", an)
    if k == "molecule_water":
        a = math.radians(37)
        return ico(.06, 2).at(0, .1, 0).c("red") + (ico(.04, 2).at(math.cos(a) * .12, .1 - math.sin(a) * .1, 0) + rod((0, .1, 0), (math.cos(a) * .12, .1 - math.sin(a) * .1, 0), .012, 7)).mx().c("white")
    if k == "molecule_methane":
        P = [(0, .13, 0)] + [(math.cos(a) * .12, -.045, math.sin(a) * .12) for a in (.5, 2.6, 4.7)]
        return ico(.055, 2).at(0, .08, 0).c("charcoal") + sum(ico(.036, 2).at(x, y + .08, z).c("white") + rod((0, .08, 0), (x, y + .08, z), .011, 6).c("gray") for x, y, z in P)
    if k == "specimen_jar":
        return cyl(.07, .2, 16).at(0, .01, 0).c("glass_green") + cyl(.075, .015, 16).c("black") + cyl(.075, .03, 16).at(0, .21, 0).c("black") + ico(.035, 1).sc(1, 1.2, 1).at(0, .13, 0).c("pink") + sum(tube([(math.cos(a) * .015, .11, math.sin(a) * .015), (math.cos(a) * .03, .07, math.sin(a) * .03), (math.cos(a) * .02, .03, math.sin(a) * .035)], [.008, .006, .003], 5) for a in np.linspace(0, math.tau, 7)[:-1]).c("pink") + (ico(.009, 0).at(.014, .14, .03)).mx().c("black") + box(.06, .04, .004).at(0, .16, .07).c("white")
    if k == "tesla_coil":
        g = rng(2)
        bolt = lambda a: tube([(math.cos(a) * r, 1.5 + float(g.uniform(-.07, .07)) + r * .1, math.sin(a) * r + float(g.uniform(-.06, .06))) for r in (.28, .4, .52, .64, .78)], [.012, .01, .008, .006, .002], 4).c("glow_purple")
        return box(.5, .3, .5, .01).c("wood_dark") + cyl(.3, .06, 20).at(0, .3, 0).c("wood") + sum(torus(.26 + i * .02, .012, 20, 4).at(0, .38 + i * .02, 0) for i in range(4)).c("copper") + cyl(.09, .95, 16).at(0, .36, 0).c("copper") + sum(torus(.091, .006, 16, 3).at(0, .42 + i * .05, 0) for i in range(17)).c("bronze") + torus(.2, .08, 22, 8).at(0, 1.42, 0).c("chrome") + sum(bolt(a) for a in (.4, 2.0, 3.4, 5.2))
    if k == "plasma_ball":
        g = rng(5)
        return cyl(.09, .07, 16, .07).c("black") + ico(.13, 3).at(0, .19, 0).c("glass_purple") + ico(.03, 1).at(0, .19, 0).c("glow_pink") + sum(tube([(0, .19, 0)] + [(math.cos(a) * math.cos(b) * r + float(g.uniform(-.01, .01)), .19 + math.sin(b) * r, math.sin(a) * math.cos(b) * r) for r in (.05, .085, .12)], [.006, .005, .004, .002], 4) for a, b in ((0, .4), (1.2, -.2), (2.3, .7), (3.5, 0), (4.4, .9), (5.4, -.3))).c("glow_purple")
    if k == "magnet":
        P = [(.06, .0), (.06, .07)] + [(math.cos(t) * .06, .07 + math.sin(t) * .06) for t in np.linspace(.3, math.pi - .3, 7)] + [(-.06, .07), (-.06, 0)]
        return sweep([(x, y, 0) for x, y in P], [(-.018, -.018), (.018, -.018), (.018, .018), (-.018, .018)], ups=[(0, 0, 1)] * len(P)).c("red") + (box(.037, .035, .037).at(.06, 0, 0)).mx().c("silver")
    if k == "prism":
        R = ("red", "orange", "yellow", "green", "blue", "violet")
        return extrude([(-.06, 0), (.06, 0), (0, .1)], .1).c("glass_blue") + rod((-.25, .02, 0), (-.03, .05, 0), .004, 4).c("glow_white") + sum(flip(extrude([(.03, .045 - i * .002), (.28, .06 - i * .018), (.28, .042 - i * .018), (.03, .043 - i * .002)][::-1], .006)).at(0, .05, 0).c(c) for i, c in enumerate(R))
    if k == "newtons_cradle":
        o = Obj(box(.2, .015, .13, .004).c("wood_dark") + (tube([(.085, .015, .05), (.085, .16, .05), (-.085, .16, .05), (-.085, .015, .05)], .004, 5)).mz().c("silver"))
        for i in range(5):
            x = -.048 + i * .024
            o.node(f"ball_{i + 1}", ico(.012, 2).at(x, .05, 0).c("chrome") + (rod((x, .06, 0), (x, .16, .05), .0008, 3)).mz().c("white"), (x, .16, 0))
        return o.anim("swing", {"ball_1": [(0, (0, 0, -35)), (.3, Z0), (.9, Z0), (1.2, (0, 0, -35))], "ball_5": [(0, Z0), (.3, Z0), (.6, (0, 0, 35)), (.9, Z0), (1.2, Z0)]})
    if k == "solar_system":
        o = Obj(cyl(.12, .03, 16).c("wood_dark") + cyl(.01, .3, 7).at(0, .03, 0).c("brass") + ico(.07, 2).at(0, .36, 0).c("glow_yellow"))
        an = {}
        for i, (r, s, c, h, T) in enumerate(((.13, .014, "sandstone", .1, 3), (.19, .02, "orange", .13, 5), (.26, .022, "blue", .16, 7), (.33, .018, "red", .19, 9), (.44, .045, "sand", .22, 14), (.56, .036, "wheat", .25, 18))):
            a = i * 1.3
            x, z = math.cos(a) * r, math.sin(a) * r
            o.node(f"planet_{i + 1}", rod((0, h, 0), (x, h, z), .004, 4).c("brass") + rod((x, h, z), (x, .36 - s, z), .003, 4).c("brass") + ico(s, 2 if s > .03 else 1).at(x, .36, z).c(c) + (pipe(.065, .046, .004, 18).rx(15).at(x, .36, z).c("cream") if i == 5 else Mesh()), Z0)
            an[f"planet_{i + 1}"] = [(j * T / 4, (0, -90 * j, 0)) for j in range(5)]
        return o.anim("orbit", an)
    if k == "incubator":
        return box(.7, .8, .6, .02).at(0, .08, 0).c("white") + box(.5, .5, .02).at(0, .2, .3).c("glass_amber") + box(.6, .1, .02).at(0, .75, .3).c("charcoal") + box(.12, .05, .022).at(-.15, .775, .3).c("glow_red") + (cyl(.02, .02, 9).rx(90).at(.1, .8, .305)).cen(2, .08).c("silver") + box(.02, .3, .03).at(.28, .3, .315).c("silver") + (cyl(.025, .08, 8).at(.28, 0, .22)).mx().mz().c("black") + sum(ico(.05, 1).sc(.8, 1, .8).at(-.15 + i * .1, .27 + .2 * j, .28).c("cream") for i in range(4) for j in range(2))
    if k == "cryo_tube":
        return cyl(.55, .3, 18).c("gunmetal") + cyl(.45, 1.8, 18).at(0, .3, 0).c("glass_blue") + cyl(.55, .3, 18).at(0, 2.1, 0).c("gunmetal") + (box(.08, 1.8, .06).at(0, .3, .47)).rad(4, start=45).c("steel") + torus(.5, .03, 18, 5).at(0, .33, 0).c("glow_cyan") + torus(.5, .03, 18, 5).at(0, 2.08, 0).c("glow_cyan") + box(.34, .22, .06).at(0, .04, .53).c("black") + box(.26, .06, .02).at(0, .15, .56).c("glow_green") + (ico(.12, 2).sc(.9, 1.15, 1).at(0, 1.75, 0) + box(.4, .6, .2, .06).at(0, 1.0, 0) + (box(.14, .6, .15, .04).at(.1, .4, 0)).mx() + (box(.1, .6, .12, .04).at(.26, .98, 0)).mx()).c("teal")
    if k == "goggles_box":
        return box(.3, .2, .16, .006).c("yellow") + box(.26, .1, .17).at(0, .08, .0).c("black") + text("SAFETY", .035, .004).at(0, .03, .08).c("black") + box(.14, .06, .02, .008).at(0, .095, .08).c("glass_blue")
    if k == "chalk_formula":
        return box(1.8, 1.1, .05).c("grass_dark") + (box(1.86, .06, .08) + box(1.86, .06, .08).at(0, 1.08, 0) + (box(.06, 1.14, .08).at(.92, 0, 0)).mx()).c("wood") + (text("E=MC", .22, .01).at(-.25, .72, .025) + text("2", .1, .01).at(.18, .88, .025) + text("A+B=C", .14, .01).at(-.4, .4, .025) + text("X/Y", .14, .01).at(.5, .45, .025)).c("white") + (torus(.1, .006, 18, 4).sc(1.4, 1, .6).rx(90).rz(40).at(.55, .8, .03) + torus(.1, .006, 18, 4).sc(1.4, 1, .6).rx(90).rz(-40).at(.55, .8, .03)).c("yellow") + ico(.02, 0).at(.55, .8, .03).c("red") + box(.8, .015, .06).at(0, .04, .05).c("wood_dark") + box(.1, .04, .04).at(.2, .055, .06).c("black") + (cyl(.008, .07, 6).rz(90).at(-.1, .063, .06)).c("white")
    if k == "periodic_table":
        m = box(1.9, 1.1, .02).c("white")
        for r in range(7):
            for c in range(18):
                if (r == 0 and 0 < c < 17) or (r in (1, 2) and 1 < c < 12):
                    continue
                col = "red" if c == 0 else "orange" if c == 1 else "yellow" if c < 12 else "green" if c < 15 else "cyan" if c < 17 else "violet"
                m += box(.09, .09, .008).at(-.85 + c * .1, .92 - r * .1, .01).c(col)
        return m + sum(box(.09, .09, .008).at(-.55 + c * .1, .14 - r * .1, .01).c("pink" if r else "blue") for c in range(14) for r in range(2))
    if k == "distillation_set":
        return lab("bunsen_burner") + (rod((0, .22, 0), (0, 0, .1), .005, 5)).rad(3).c("gunmetal") + torus(.06, .005, 14, 4).at(0, .22, 0).c("gunmetal") + ico(.06, 2).at(0, .28, 0).c(gl) + dome(.05, 12, 3).rx(180).at(0, .28, 0).c("purple") + tube(curve([(0, .33, 0), (0, .42, 0), (.06, .43, 0), (.3, .28, 0), (.36, .24, 0)], 1), .012, 8).c(gl) + rod((.1, .4, 0), (.28, .29, 0), .025, 10).c("glass_blue") + lab("beaker_blue").at(.36, .08, 0) + box(.14, .08, .14).at(.36, 0, 0).c("wood") + cyl(.006, .4, 6).at(.2, 0, -.05).c("silver") + box(.12, .01, .12).at(.2, 0, -.05).c("gunmetal")
    if k == "geiger_counter":
        return Obj(box(.12, .08, .2, .008).c("yellow") + tube([(0, .08, -.07), (0, .12, -.05), (0, .12, .05), (0, .08, .07)], .008, 6).c("black") + box(.08, .003, .05).at(0, .08, .068).c("white") + tube(curve([(.05, .04, .1), (.1, .04, .16), (.17, .02, .1), (.17, .02, 0)], 1), .005, 5).c("black") + cyl(.014, .13, 9).rx(90).at(.17, .02, -.12).c("silver") + extrude(star(3, .025, .008), .003).rx(90).ry(-90).at(-.061, .04, 0).c("black")).node("needle", box(.002, .002, .035).at(0, .083, .07).c("red"), (0, 0, .09)).anim("tick", {"needle": [(0, (0, 40, 0)), (.3, (0, -10, 0)), (.4, (0, 15, 0)), (.7, (0, -35, 0)), (.9, (0, -20, 0)), (1.4, (0, 40, 0))]})
    return box(.6, .03, .6).c("plank") + lathe([(.26, 0), (.18, .1), (.08, .24), (.06, .24), (.05, .2), (0, .2)], 12).jit(.012, 4).at(0, .03, 0).c("bark") + cyl(.055, .02, 10).at(0, .235, 0).c("lava") + (tube([(0, .27, .05), (.02, .2, .12), (.0, .1, .2), (.03, .045, .26)], [.018, .022, .026, .035], 6)).c("lava") + tube([(.05, .27, 0), (.12, .18, -.02), (.19, .1, -.04)], [.015, .02, .012], 6).c("lava") + sum(ico(.05 - i * .004, 1).at(.02 * (-1) ** i, .3 + i * .05, 0) for i in range(4)).c("snow") + sum(cone(.03, .07, 6).at(x, .03, z) for x, z in ((.24, .2), (-.24, .22), (-.22, -.22))).c("leaf")


@model("medical hospital clinic doctor health", v={n: dict(k=n) for n in ("stethoscope", "syringe", "thermometer", "bandage_roll", "band_aid", "pill_bottle", "pill_capsule", "pill_blister", "first_aid_case", "iv_stand", "hospital_bed", "exam_table", "stretcher", "crutch", "ecg_monitor", "defibrillator", "xray_light", "mri_scanner", "xray_machine", "dentist_chair", "tooth", "surgical_lamp", "scalpel", "forceps", "blood_bag", "eye_chart", "body_scale", "medicine_cabinet", "organ_heart", "organ_brain", "organ_lungs", "organ_stomach", "organ_kidney", "organ_liver", "operating_table", "screen_curtain", "reflex_hammer", "blood_pressure_cuff", "oxygen_mask_set", "instrument_tray", "ultrasound_cart", "baby_incubator", "vaccine_vial", "medical_cross_sign", "plaster_cast_leg")}, limit=7000)
def med(k):
    cross = lambda s, d, c="red": (box(s, s / 3, d).at(0, s / 3, 0) + box(s / 3, s, d)).c(c)
    if k == "stethoscope":
        return tube(curve([(.05, .008, -.12), (.07, .008, 0), (.03, .008, .09), (-.03, .008, .09), (-.07, .008, 0), (-.05, .008, -.12)], 1), .006, 6).c("blue") + (tube([(.05, .008, -.12), (.035, .008, -.18), (.012, .008, -.19)], .004, 5).c("silver") + ico(.008, 1).at(.012, .008, -.19).c("black")).mx() + tube(curve([(0, .008, .09), (0, .008, .16), (.06, .008, .2), (.1, .008, .15)], 1), .006, 6).c("blue") + cyl(.025, .012, 14).at(.105, .002, .13).c("silver") + cyl(.02, .003, 14).at(.105, .014, .13).c("white")
    if k == "syringe":
        return (cyl(.012, .1, 12).c("glass") + cyl(.011, .05, 12).at(0, .001, 0).c("glow_green") + cyl(.0015, .05, 5).at(0, -.055, 0).c("silver") + cyl(.005, .01, 8).at(0, -.01, 0).c("blue") + cyl(.02, .004, 12).at(0, .1, 0).c("white") + cyl(.005, .06, 6).at(0, .06, 0).c("white") + cyl(.014, .004, 10).at(0, .12, 0).c("white") + sum(box(.008, .001, .002).at(0, .02 + i * .015, .012) for i in range(5)).c("black")).rz(90).at(.03, .02, 0)
    if k == "thermometer":
        return box(.13, .008, .018, .003).c("white") + box(.04, .002, .012).at(.03, .008, 0).c("lime") + cyl(.004, .03, 8).rz(90).at(-.06, .004, 0).c("silver") + cyl(.005, .003, 8).at(-.005, .007, 0).c("blue")
    if k == "bandage_roll":
        return pipe(.035, .01, .07, 18).at(0, -.035, 0).rz(90).at(0, .035, 0).c("white") + box(.07, .003, .1).at(0, 0, .05).c("white") + pipe(.025, .022, .071, 18).at(0, -.0355, 0).rz(90).at(0, .035, 0).c("lightgray")
    if k == "band_aid":
        return flip(slab(rrect(.07, .02, .008), .002)).c("skin3") + box(.022, .001, .018).at(0, .002, 0).c("cream") + sum(ico(.0012, 0).at(x, .002, z) for x in (.018, .024, -.018, -.024) for z in (-.004, .004)).c("skin4")
    if k == "pill_bottle":
        return cyl(.025, .06, 14).c("glass_amber") + cyl(.021, .035, 14).at(0, .003, 0).c("white") + cyl(.027, .018, 14).at(0, .06, 0).c("white") + pipe(.0255, .024, .03, 14).at(0, .015, 0).c("white") + box(.02, .012, .003).at(0, .022, .0245).c("red")
    if k == "pill_capsule":
        return (cyl(.008, .012, 12).c("red") + dome(.008, 12, 3).at(0, .012, 0).c("red") + (cyl(.0078, .012, 12) + dome(.0078, 12, 3).at(0, .012, 0)).rx(180).c("white")).rz(90).at(0, .008, 0)
    if k == "pill_blister":
        return box(.055, .002, .09).c("silver") + sum(ico(.007, 1).sc(1, .6, 1.3).at(x, .003, -.032 + i * .016) for x in (-.014, .014) for i in range(5)).c("pink")
    if k == "first_aid_case":
        o = Obj(box(.32, .09, .24, .015).c("red") + (box(.09, .05, .05).at(-.08, .06, .03) + box(.05, .05, .08).at(.02, .055, .02)).c("white") + cyl(.02, .06, 10).at(.1, .06, .05).c("amber"))
        return o.node("lid", box(.32, .07, .24, .015).at(0, .09, 0).c("red") + cross(.11, .004, "white").rx(-90).at(0, .162, .055) + tube([(-.05, .1, .12), (-.05, .1, .15), (.05, .1, .15), (.05, .1, .12)], .007, 6).c("white"), (0, .09, -.12)).anim("open", {"lid": [(0, Z0), (.5, (-110, 0, 0))]})
    if k == "iv_stand":
        return (rod((0, .06, 0), (.25, .05, 0), .014, 6) + ico(.03, 1).at(.25, .03, 0).c("black")).rad(5).c("silver") + cyl(.012, 1.8, 8).at(0, .06, 0).c("silver") + (tube([(0, 1.85, 0), (.12, 1.88, 0), (.14, 1.84, 0)], .006, 5)).mx().c("silver") + med("blood_bag").at(0, -.1, 0).sc(1.1).at(.14, 1.62, 0) + (box(.1, .17, .03, .012).at(-.14, 1.62, 0)).c("glass_blue") + box(.1, .16, .08, .01).at(0, 1.1, .04).c("white") + box(.07, .04, .01).at(0, 1.19, .08).c("glow_green") + tube(curve([(-.14, 1.62, 0), (-.14, 1.3, .02), (-.03, 1.15, .06), (.1, .8, .1), (.2, .6, .1)], 1), .004, 5).c("glass")
    if k == "hospital_bed":
        return box(.9, .08, 2.0, .01).at(0, .45, 0).c("gray") + box(.86, .14, 1.35, .03).at(0, .53, .32).c("white") + box(.86, .14, .7, .03).rx(25).at(0, .64, -.62).c("white") + box(.5, .1, .3, .04).rx(25).at(0, .8, -.68).c("snow") + box(.88, .06, .95, .02).at(0, .64, .5).c("sky") + (box(.95, .55, .05, .02).at(0, .4, -1.02) + box(.95, .4, .05, .02).at(0, .4, 1.02)).c("lightgray") + (rod((.47, .85, -.55), (.47, .85, .25), .015, 6) + sum(rod((.47, .5, z), (.47, .85, z), .012, 5) for z in (-.5, -.15, .2))).mx().c("silver") + (cyl(.07, .04, 12).at(0, -.02, 0).rz(90).at(.38, .07, .85) + box(.05, .4, .05).at(.38, .08, .85)).mx().mz().c("gunmetal") + box(.3, .12, .08).at(0, .5, 1.03).c("white")
    if k == "exam_table":
        return box(.65, .55, 1.3, .02).at(0, .1, .1).c("white") + box(.68, .1, 1.35, .03).at(0, .65, .1).c("teal") + box(.68, .1, .6, .03).rx(30).at(0, .8, -.76).c("teal") + box(.6, .04, .3).at(0, .22, .85).c("gray") + box(.5, .012, 1.3).at(0, .75, .12).c("snow") + (box(.55, .2, .02).at(0, .38, .76) + box(.55, .2, .02).at(0, .14, .76)).c("lightgray") + cyl(.05, .5, 10).at(0, -.25, 0).rz(90).at(0, .98, -1.0).c("snow")
    if k == "stretcher":
        return box(.55, .06, 1.9, .02).at(0, .75, 0).c("orange") + (rod((.29, .77, -1.05), (.29, .77, 1.05), .018, 6)).mx().c("silver") + (beam((.24, .75, .6), (.24, .1, -.5), .03, .03) + beam((.24, .75, -.6), (.24, .1, .5), .03, .03)).mx().c("silver") + (cyl(.08, .04, 12).at(0, -.02, 0).rz(90).at(.24, .08, .55)).mx().mz().c("black") + box(.45, .08, .3, .03).at(0, .81, -.72).c("white") + (box(.57, .02, .07).at(0, .805, .3) + box(.57, .02, .07).at(0, .805, -.25)).c("black") + (box(.06, .03, .08).at(0, .815, .3) + box(.06, .03, .08).at(0, .815, -.25)).c("red")
    if k == "crutch":
        return (rod((.02, .4, 0), (.07, 1.22, 0), .013, 6)).mx().c("silver") + cyl(.015, .42, 7).c("silver") + cyl(.022, .04, 8).c("black") + box(.2, .05, .05, .02).at(0, 1.2, 0).c("gray") + rod((-.05, .85, 0), (.05, .85, 0), .018, 7).c("gray")
    if k == "ecg_monitor":
        L = [(-.13, 0), (-.08, 0), (-.06, .03), (-.04, -.02), (-.02, .09), (0, -.05), (.02, .015), (.06, 0), (.13, 0)]
        return box(.42, .32, .18, .02).at(0, 1.0, 0).c("white") + box(.32, .22, .01).at(-.03, 1.06, .09).c("black") + tube([(x - .03, 1.2 + y, .098) for x, y in L], .004, 4).c("glow_green") + tube([(-.16 + i * .029, 1.11 + (.02 if i % 3 == 1 else 0), .098) for i in range(10)], .003, 4).c("glow_cyan") + sum(cyl(.013, .01, 8).rx(90).at(.17, 1.07 + i * .05, .09) for i in range(4)).c("gray") + cyl(.02, .95, 8).at(0, .05, 0).c("silver") + (rod((0, .06, 0), (.25, .05, 0), .015, 6) + ico(.03, 1).at(.25, .03, 0).c("black")).rad(5).c("silver") + box(.3, .1, .2).at(0, .6, 0).c("silver")
    if k == "defibrillator":
        pad = lambda s: (box(.07, .02, .1, .008) + tube([(0, .02, -.03), (0, .06, -.02), (0, .06, .02), (0, .02, .03)], .009, 6).c("black")).c("red").at(s * .07, .2, .02) + box(.05, .03, .02).at(s * .07, .21, .08).c("yellow")
        return box(.32, .2, .24, .02).c("white") + pad(-1) + pad(1) + box(.14, .09, .01).at(-.06, .08, .12).c("black") + tube([(-.12, .11, .128), (-.08, .11, .128), (-.07, .15, .128), (-.06, .1, .128), (.0, .11, .128)], .003, 4).c("glow_green") + cyl(.02, .02, 12).rx(90).at(.08, .13, .12).c("glow_red") + extrude([(0, 0), (.025, .035), (.008, .035), (.02, .07), (-.015, .03), (.002, .03)], .006).at(.08, .03, .121).c("orange") + (tube(curve([(.1, .2, -.02), (.2, .15, -.02), (.2, .03, .02), (.15, .03, .06)], 1), .006, 5)).c("black")
    if k == "xray_light":
        ribs = sum((tube([(0, .52 - i * .05, .032), (.09, .53 - i * .05, .032), (.11, .48 - i * .05, .032), (.03, .45 - i * .05, .032)], .006, 4)).mx() for i in range(5))
        return box(.5, .7, .05, .008).c("white") + box(.42, .6, .01).at(0, .05, .025).c("charcoal") + (ribs + box(.014, .4, .006).at(0, .15, .031) + (rod((0, .57, .032), (.13, .58, .032), .008, 4)).mx() + (tube([(0, .17, .032), (.08, .2, .032), (.09, .12, .032), (.03, .09, .032)], .012, 4)).mx()).c("ice")
    if k == "mri_scanner":
        return Obj(pipe(1.0, .4, 1.3, 26).at(0, -.65, 0).rx(90).at(0, 1.05, -.6).c("white") + box(1.5, .3, 1.3).at(0, 0, -.6).c("lightgray") + torus(.42, .03, 26, 5).rx(90).at(0, 1.05, .06).c("glow_blue") + box(.25, .14, .02).at(.65, 1.45, .06).c("black") + box(.2, .1, .022).at(.65, 1.47, .06).c("glow_cyan") + box(.4, .65, 1.6, .02).at(0, 0, 1.1).c("lightgray")).node("bed", box(.5, .08, 2.0, .02).at(0, .72, 1.05).c("sky") + box(.36, .07, .25, .03).at(0, .8, .25).c("white"), Z0).anim("scan", {"bed": [(0, Z0, Z0), (2.5, Z0, (0, 0, -1.3)), (4, Z0, (0, 0, -1.3)), (6.5, Z0, Z0)]})
    if k == "xray_machine":
        return box(.5, .08, .7, .01).at(0, .04, -.2).c("gray") + box(.2, 2.0, .2, .01).at(0, .1, -.4).c("white") + box(.12, .12, .9).at(0, 1.6, .05).c("white") + box(.3, .25, .3, .03).at(0, 1.45, .5).c("lightgray") + cone(.13, .16, 4).ry(45).at(0, 1.32, .5).c("gunmetal") + (tube([(.17, 1.55, .5), (.24, 1.55, .5), (.24, 1.55, .65), (.17, 1.55, .65)], .012, 5)).mx().c("blue") + (cyl(.06, .04, 10).at(0, -.02, 0).rz(90).at(.2, .06, .1)).mx().c("black") + box(.02, .04, .02).at(0, 1.3, .5).c("glow_red")
    if k == "dentist_chair":
        return cyl(.35, .06, 18).c("gray") + cyl(.1, .4, 12).at(0, .06, 0).c("silver") + box(.55, .12, .6, .04).at(0, .46, .05).c("mint") + box(.5, .1, .85, .04).rx(55).at(0, .82, -.45).c("mint") + box(.45, .1, .65, .04).rx(20).at(0, .36, .62).c("mint") + box(.28, .09, .22, .04).rx(55).at(0, 1.24, -.8).c("mint") + (box(.08, .05, .4, .02).at(.32, .72, -.05) + box(.05, .22, .05).at(.32, .5, -.05)).mx().c("white") + tube([(.35, .1, -.3), (.6, .9, -.3), (.6, 1.8, -.2), (.2, 1.9, .1)], .022, 7).c("white") + cyl(.13, .07, 14, .09).at(.15, 1.83, .12).c("white") + cyl(.11, .01, 14).at(.15, 1.823, .12).c("glow_yellow") + tube([(-.4, .3, 0), (-.6, .9, .1), (-.45, .95, .3)], .02, 7).c("white") + box(.35, .02, .25).at(-.42, .96, .35).c("silver") + sum(rod((-.52 + i * .06, .985, .3), (-.52 + i * .06, .985, .42), .006, 5) for i in range(4)).c("steel")
    if k == "tooth":
        return loft([[(x * w, y, z * w * .85) for x, z in ngon(10)] for y, w in ((.05, .05), (.09, .062), (.13, .06), (.15, .045))]).c("white") + (ico(.022, 1).at(.028, .145, .02)).mx().mz().c("white") + (cone(.026, .075, 7).rx(180).rz(8).at(.028, .062, 0)).mx().c("cream")
    if k == "surgical_lamp":
        return cyl(.12, .06, 14).at(0, 2.6, 0).c("white") + cyl(.03, .5, 8).at(0, 2.1, 0).c("white") + tube([(0, 2.15, 0), (.6, 2.15, 0), (.7, 1.95, .1)], .028, 7).c("white") + (lathe([(.3, 0), (.32, .05), (.12, .14), (0, .15)], 18).c("white") + (cyl(.06, .02, 10).at(.18, -.008, 0)).rad(6).c("glow_white") + cyl(.06, .02, 10).at(0, -.008, 0).c("glow_white") + cyl(.02, .12, 7).at(0, -.12, 0).c("gray")).rx(12).rz(-10).at(.72, 1.8, .15) + tube([(0, 2.25, 0), (-.5, 2.25, -.1), (-.6, 2.0, 0)], .028, 7).c("white") + (lathe([(.2, 0), (.22, .04), (.08, .1), (0, .11)], 16).c("white") + cyl(.17, .01, 16).at(0, -.005, 0).c("glow_white")).rz(12).at(-.62, 1.88, 0)
    if k == "scalpel":
        return box(.11, .004, .012, .001).at(.01, 0, 0).c("silver") + extrude([(-.045, -.006), (-.045, .006), (-.075, .006), (-.09, -.006)], .001).rx(-90).at(0, .002, 0).c("steel") + sum(box(.002, .005, .012).at(.0 + i * .006, 0, 0) for i in range(6)).c("gray")
    if k == "forceps":
        return (tube([(.03, .004, .085), (.006, .004, 0), (.0, .004, -.07)], [.004, .004, .0015], 5) + torus(.014, .003, 12, 4).at(.038, .004, .098)).mx().c("silver") + cyl(.006, .008, 8).at(.0, 0, .01).c("steel")
    if k == "blood_bag":
        return box(.12, .17, .03, .012).at(0, .03, 0).c("red") + box(.12, .05, .022, .01).at(0, .19, 0).c("glass") + box(.08, .07, .032).at(0, .09, 0).c("white") + cross(.035, .034).at(0, .107, 0) + (cyl(.004, .035, 6).at(.02, 0, 0)).mx().c("white") + torus(.012, .003, 8, 4).rx(90).at(0, .245, 0).c("white")
    if k == "eye_chart":
        return box(.5, .8, .02).c("white") + (text("E", .15, .006).at(0, .6, .01) + text("F P", .1, .006).at(0, .46, .01) + text("T O Z", .07, .006).at(0, .36, .01) + text("L P E D", .05, .006).at(0, .28, .01) + text("P E C F D", .035, .006).at(0, .215, .01)).c("black") + box(.4, .012, .006).at(0, .19, .01).c("green") + box(.4, .012, .006).at(0, .12, .01).c("red") + text("E D F C Z P", .025, .006).at(0, .15, .01).c("black")
    if k == "body_scale":
        return box(.4, .07, .5, .015).c("white") + box(.34, .012, .4).at(0, .068, .02).c("black") + box(.06, 1.3, .05).at(0, .07, -.22).c("white") + box(.4, .06, .04).at(0, 1.32, -.21).c("silver") + box(.05, .09, .06).at(.06, 1.3, -.21).c("black") + (rod((.0, 1.37, -.22), (0, 1.8, -.22), .008, 6) + rod((0, 1.8, -.22), (0, 1.8, .0), .008, 6)).c("silver")
    if k == "medicine_cabinet":
        o = Obj((box(.5, .02, .16) + box(.5, .02, .16).at(0, .58, 0) + box(.5, .02, .15).at(0, .2, 0) + box(.5, .02, .15).at(0, .4, 0) + box(.5, .6, .012).at(0, 0, -.075) + (box(.02, .6, .16).at(.24, 0, 0)).mx()).c("white") + sum((cyl(.025, h, 9).c(c) + cyl(.02, .02, 9).at(0, h, 0).c("white")).at(x, y, 0) for x, y, h, c in ((-.18, .02, .1, "amber"), (-.1, .02, .13, "blue"), (0, .02, .08, "green"), (.12, .02, .12, "red"), (-.15, .22, .1, "white"), (-.05, .22, .12, "amber"), (.08, .22, .09, "purple"), (.17, .22, .1, "amber"), (-.1, .42, .1, "teal"), (.05, .42, .08, "orange"))))
        return o.node("door", box(.5, .6, .015).at(0, 0, .088).c("glass_blue") + cross(.12, .01).at(0, .24, .098) + box(.012, .1, .02).at(.21, .25, .1).c("silver"), (-.25, 0, .08)).anim("open", {"door": [(0, Z0), (.6, (0, -110, 0))]})
    if k == "organ_heart":
        return Obj(None).node("heart", ico(.06, 2).sc(1, 1.25, .85).rz(20).at(.01, .075, 0).c("red") + ico(.035, 1).at(-.035, .115, .01).c("red_dark") + ico(.035, 1).at(.035, .12, 0).c("red") + tube(curve([(0, .12, 0), (.0, .17, 0), (.03, .19, 0), (.055, .165, -.01)], 1), .014, 8).c("red") + tube([(-.03, .11, 0), (-.035, .18, 0)], .012, 7).c("blue") + tube([(.0, .12, .02), (-.02, .16, .02), (-.06, .165, .01)], .011, 7).c("blue") + tube([(.02, .12, .05), (.03, .08, .055), (.015, .03, .04)], [.004, .004, .002], 4).c("yellow"), (0, .075, 0)).anim("beat", {"heart": [(0, Z0, Z0), (.12, (0, 0, 4), (0, .006, 0)), (.24, Z0, Z0), (.34, (0, 0, 3), (0, .004, 0)), (.46, Z0, Z0), (.9, Z0, Z0)]})
    if k == "organ_brain":
        g = rng(11)
        return (ico(.075, 2).sc(.62, .85, 1.1).at(.042, .09, 0) + sum(tube([(.042 + math.sin(t) * .045 * w, .09 + math.cos(t) * .062 * w, z + float(g.uniform(-.008, .008))) for t in np.linspace(-.5, 1.9, 7)], .009, 5) for z in (-.06, -.036, -.012, .012, .036, .06) for w in (math.sqrt(1 - (z / .0825) ** 2),))).mx().c("pink") + ico(.035, 1).sc(1.3, .8, 1).at(0, .045, -.06).c("rose") + tube([(0, .06, -.02), (0, .02, -.035), (0, 0, -.04)], .014, 7).c("rose")
    if k == "organ_lungs":
        return (loft([[(x * w + .055 + ox, y, z * w * .75) for x, z in ngon(10)] for y, w, ox in ((0, .05, .01), (.05, .055, .006), (.12, .046, 0), (.18, .022, -.01), (.195, .006, -.012))]).c("rose") + tube([(0, .17, 0), (.03, .14, .01), (.05, .1, .03)], [.011, .009, .004], 6).c("cream")).mx() + tube([(0, .17, 0), (0, .25, 0)], .013, 8).c("cream") + sum(torus(.0135, .003, 9, 4).at(0, .185 + i * .015, 0) for i in range(5)).c("white")
    if k == "organ_stomach":
        return tube(curve([(.02, .2, 0), (.025, .16, 0), (.05, .12, 0), (.035, .06, 0), (-.03, .045, 0), (-.06, .07, 0), (-.075, .06, 0)], 1), [.012, .014, .028, .045, .05, .052, .048, .042, .034, .024, .018, .014], 9).c("salmon")
    if k == "organ_kidney":
        return (tube(curve([(.02, .1, 0), (.05, .085, 0), (.055, .05, 0), (.02, .03, 0)], 1), [.015, .026, .03, .031, .03, .027, .016], 9).c("maroon") + tube([(.03, .065, 0), (.0, .06, 0), (-.005, .0, 0)], [.008, .007, .004], 6).c("yellow")).at(.03, 0, 0).mx()
    if k == "organ_liver":
        return flip(extrude([(-.11, .03), (-.1, .1), (-.02, .11), (.1, .09), (.12, .07), (.03, .04), (-.05, .0)][::-1], .07, .02)).c("maroon") + ico(.018, 1).sc(1, 1.6, 1).at(-.04, .02, .035).c("green")
    if k == "operating_table":
        return box(.6, .08, 1.9, .03).at(0, .85, 0).c("teal") + box(.5, .06, 1.9).at(0, .8, 0).c("silver") + box(.3, .7, .35, .02).at(0, .1, 0).c("silver") + box(.6, .1, .8, .02).c("gray") + box(.4, .07, .25, .03).at(0, .92, -.75).c("teal") + (box(.35, .05, .12, .02).at(.5, .86, -.35)).mx().c("teal") + box(.06, .08, .03).at(.3, .8, .5).c("black")
    if k == "screen_curtain":
        P = [(-.9 + i * .06, .03 * math.cos(i * math.pi)) for i in range(31)]
        return flip(extrude([(x, z + .006) for x, z in P] + [(x, z - .006) for x, z in P[::-1]], 1.5)).rx(-90).at(0, 1.05, 0).c("mint") + (cyl(.015, 1.9, 7).at(.93, 0, 0) + rod((.93, .05, -.25), (.93, .05, .25), .015, 6) + (ico(.03, 1).at(.93, .03, .25)).mz().c("black")).mx().c("silver") + rod((-.93, 1.88, 0), (.93, 1.88, 0), .013, 6).c("silver")
    if k == "reflex_hammer":
        return rod((0, .012, .1), (0, .012, -.08), .005, 6).c("silver") + rod((0, .012, .1), (0, .012, .05), .008, 7).c("black") + extrude([(-.03, 0), (.03, 0), (.012, .035), (-.012, .035)], .02, .004).rx(-90).at(0, .012, -.07).c("orange")
    if k == "blood_pressure_cuff":
        return pipe(.055, .048, .13, 16).at(0, -.065, 0).rz(90).at(0, .055, 0).c("navy") + tube(curve([(.05, .05, .05), (.1, .02, .12), (.16, .02, .08), (.18, .03, .0)], 1), .005, 5).c("black") + cyl(.035, .02, 14).at(.18, .0, -.03).c("silver") + cyl(.03, .003, 14).at(.18, .02, -.03).c("white") + rod((.18, .025, -.03), (.195, .025, -.045), .002, 3).c("red") + tube(curve([(-.05, .05, .05), (-.08, .02, .12), (-.02, .02, .16)], 1), .005, 5).c("black") + ico(.024, 1).sc(1.5, 1, 1).at(.01, .024, .165).c("black")
    if k == "oxygen_mask_set":
        return cyl(.08, .5, 14).c("green") + dome(.08, 14, 3, .05).at(0, .5, 0).c("green") + cyl(.02, .05, 8).at(0, .54, 0).c("brass") + cyl(.03, .015, 10).rx(90).at(0, .57, .02).c("white") + tube(curve([(0, .57, 0), (.12, .6, .02), (.2, .3, .08), (.22, .06, .1)], 1), .006, 5).c("glass") + lathe([(.05, 0), (.045, .04), (.015, .07), (0, .07)], 12).at(.22, .0, .1).c("glass_green") + torus(.05, .006, 12, 4).at(.22, .006, .1).c("white")
    if k == "instrument_tray":
        return box(.45, .012, .3).at(0, .85, 0).c("silver") + (box(.45, .025, .008).at(0, .85, .146)).mz().c("silver") + (box(.008, .025, .3).at(.221, .85, 0)).mx().c("silver") + cyl(.015, .8, 8).at(0, .05, -.1).c("silver") + (box(.04, .04, .5).at(.18, .02, .0)).mx().c("silver") + box(.4, .04, .04).at(0, .02, -.1).c("silver") + med("scalpel").ry(90).at(-.15, .863, 0) + med("forceps").at(-.05, .863, 0) + med("syringe").ry(70).at(.06, .863, 0) + med("bandage_roll").sc(.8).at(.16, .863, -.05) + box(.2, .003, .28).at(-.1, .861, 0).c("teal")
    if k == "ultrasound_cart":
        return box(.45, .08, .5, .02).at(0, .06, 0).c("lightgray") + (cyl(.05, .03, 10).at(0, -.015, 0).rz(90).at(.19, .05, .2)).mx().mz().c("black") + box(.3, .6, .3, .02).at(0, .14, -.05).c("white") + box(.5, .06, .4, .02).rx(8).at(0, .78, .05).c("lightgray") + sum(box(.03, .01, .03).at(-.16 + i * .045, .845 - j * .006, .04 + j * .05) for i in range(8) for j in range(3)).c("gray") + ico(.025, 1).at(0, .84, .2).c("blue") + box(.05, .3, .05).at(0, .82, -.12).c("gray") + box(.44, .34, .04, .01).at(0, 1.08, -.1).c("charcoal") + box(.38, .28, .01).at(0, 1.11, -.08).c("black") + extrude([(-.05, .1), (.05, .1), (.14, -.1), (-.14, -.1)], .008).at(0, 1.25, -.075).c("gray") + ico(.035, 1).sc(1.3, 1, .3).at(0, 1.24, -.07).c("white") + tube(curve([(.25, .75, .1), (.34, .4, .15), (.3, .5, .25), (.27, .78, .2)], 1), .008, 5).c("black") + box(.04, .1, .04, .01).at(.27, .78, .18).c("white")
    if k == "baby_incubator":
        return box(.55, .75, .9, .03).at(0, .1, 0).c("white") + box(.6, .06, .95, .02).at(0, .85, 0).c("sky") + box(.5, .06, .8, .02).at(0, .91, 0).c("snow") + box(.55, .4, .88, .06).at(0, .91, 0).c("glass") + (torus(.08, .012, 14, 4).rz(90).at(.278, 1.1, .2)).mx().mz().c("blue") + (ico(.055, 2).at(0, 1.03, -.2).c("skin2") + ico(.07, 1).sc(1, .7, 1.8).at(0, 1.0, .0).c("mint")) + (cyl(.06, .04, 10).at(0, -.02, 0).rz(90).at(.22, .06, .36)).mx().mz().c("black") + box(.2, .08, .02).at(0, .65, .45).c("black") + box(.14, .04, .022).at(0, .67, .45).c("glow_green")
    if k == "vaccine_vial":
        return cyl(.012, .025, 12).c("glass") + cyl(.0112, .016, 12).at(0, .001, 0).c("glow_blue") + lathe([(.012, .025), (.007, .031), (.007, .036), (0, .036)], 12).c("glass") + cyl(.009, .008, 12).at(0, .035, 0).c("silver") + cyl(.005, .001, 10).at(0, .043, 0).c("red") + pipe(.0125, .0118, .01, 12).at(0, .008, 0).c("white")
    if k == "medical_cross_sign":
        return box(.12, 2.2, .12).c("gray") + cross(.9, .16, "glow_green").at(0, 2.2, 0) + cross(.7, .18, "white").at(0, 2.3, 0)
    return loft([[(x * w, y, z * w + oz) for x, z in ngon(12)] for y, w, oz in ((.09, .06, 0), (.2, .055, 0), (.4, .075, 0), (.45, .078, 0))]).c("white") + sect([(-.07, 0, .12, .11), (.06, 0, .11, .12), (.13, 0, .07, .12), (.16, .01, .05, .08)], .3).c("white") + (ico(.012, 0).at(.0, .035, .17)).cen(4, .022).c("skin2") + text("GET WELL", .025, .003).at(0, .3, .07).c("blue") + extrude(HEART, .006).sc(.05, .05, 1).at(0, .22, .058).c("red") + torus(.076, .008, 12, 4).at(0, .45, 0).c("cream")
