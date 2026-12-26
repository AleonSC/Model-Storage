"""Office, school, shop, bank, film studio, art room, laundry, barber, post and emergency service props. For tycoon, simulator, school, detective and city games."""
from font import text
from kit import *

Z0 = (0, 0, 0)
spin = lambda axis, sec, turns=1: [(i * sec / 4, tuple(90 * i * turns * a for a in axis)) for i in range(5)]
legs = lambda w, d, h, t=.05: (box(t, h, t).at(w / 2 - t / 2, 0, d / 2 - t / 2)).mx().mz()
wheel = lambda r=.05, t=.03, n=12: cyl(r, t, n).at(0, -t / 2, 0).rz(90)


@model("office school stationery desk supply", v={n: dict(k=n) for n in ("pencil", "pen", "marker", "highlighter", "eraser", "ruler", "protractor", "compass", "scissors", "stapler", "tape_dispenser", "paperclip", "pushpin", "notebook", "binder", "clipboard", "folder", "sticky_notes", "paper_stack", "paper_ball", "paper_plane", "calculator", "hole_punch", "rubber_stamp", "pencil_cup", "crayon_box", "glue_stick", "chalk_box", "abacus", "lunchbox", "globe_desk", "bell_desk", "name_plate", "mail_tray", "briefcase", "id_badge", "envelope", "letter_open", "newspaper", "report_card", "sharpener", "magnifier")})
def desk_item(k):
    lay = lambda m, h: m.rx(90).at(0, h, 0)
    if k == "pencil":
        return lay(cyl(.004, .15, 6).c("yellow") + cone(.004, .018, 6).at(0, .15, 0).c("wheat") + cone(.0015, .006, 5).at(0, .163, 0).c("black") + cyl(.0042, .012, 8).at(0, -.012, 0).c("silver") + cyl(.004, .012, 8).at(0, -.024, 0).c("pink"), .004).at(0, 0, -.07)
    if k in ("pen", "marker", "highlighter"):
        c, r = {"pen": ("blue", .0045), "marker": ("red", .009), "highlighter": ("glow_yellow", .009)}[k]
        return lay(cyl(r, .1, 9).c("white" if k == "marker" else c) + cyl(r * 1.12, .04, 9).at(0, -.04, 0).c(c if k != "highlighter" else "black") + box(.003, .03, .003).at(0, -.035, r * 1.2).c("silver" if k == "pen" else c) + cone(r * .8, .02, 9).at(0, .1, 0).c("silver" if k == "pen" else "gray") + cyl(r * .3, .008, 6).at(0, .112, 0).c("black" if k == "pen" else c), r * 1.1).at(0, 0, -.03)
    if k == "eraser":
        return box(.05, .014, .024, .003).c("pink") + box(.032, .0155, .0255).at(0, -.0007, 0).c("blue")
    if k == "ruler":
        return box(.3, .003, .03).c("wood_light") + sum(box(.001, .001, .012 if i % 5 == 0 else .007).at(-.14 + i * .01, .003, .015 - (.006 if i % 5 == 0 else .0035)) for i in range(29)).c("black")
    if k == "protractor":
        return flip(slab(arc2(.06, 0, 180, 17) + [(-.06, 0)] + arc2(.04, 180, 0, 13, 0, .008), .002)).c("glass_blue") + sum(box(.001, .0025, .006).at(0, 0, -.056).ry(q) for q in range(-90, 91, 10)).c("black")
    if k == "compass":
        return (rod((0, .13, 0), (.035, .01, 0), .004, 6).c("silver") + rod((0, .13, 0), (-.035, .015, 0), .004, 6).c("silver") + cone(.002, .012, 5).rx(180).at(.0375, .012, 0).c("steel") + cyl(.0035, .05, 6).at(0, -.02, 0).rz(-14).at(-.036, .02, 0).c("yellow") + cyl(.008, .02, 8).at(0, .13, 0).c("silver") + cyl(.009, .01, 10).at(0, -.005, 0).rx(90).at(0, .125, 0).c("gray"))
    if k == "scissors":
        half = extrude([(-.004, .0), (.008, 0), (.002, .1), (-.003, .1)], .002).c("silver") + torus(.016, .004, 12, 5).sc(1, 1, 1.3).rx(90).at(-.016, -.045, 0).c("orange") + rod((.002, .002, 0), (-.01, -.027, 0), .004, 5).c("orange")
        o = Obj((cyl(.004, .006, 8).rx(90).at(0, 0, -.003).c("gray") + half.rz(-9).at(0, 0, .0012)).rx(-90).at(0, .006, 0))
        return o.node("blade", half.flip("x").rz(9).at(0, 0, -.0012).rx(-90).at(0, .006, 0), (0, .006, 0)).anim("cut", {"blade": [(0, Z0), (.25, (0, -18, 0)), (.5, Z0)]})
    if k == "stapler":
        return Obj(box(.035, .01, .16, .003).c("black") + box(.014, .006, .02).at(0, .01, .06).c("silver")).node("arm", box(.032, .03, .15, .008).at(0, .02, .003).rx(-3).c("red") + box(.018, .01, .14).at(0, .014, .004).c("silver"), (0, .015, -.07)).anim("staple", {"arm": [(0, Z0), (.12, (6, 0, 0)), (.3, Z0)]})
    if k == "tape_dispenser":
        return flip(extrude([(-.03, 0), (.08, 0), (.08, .035), (.06, .035), (.045, .015), (.02, .02), (-.01, .06), (-.04, .06)], .035, .004)).c("black") + pipe(.034, .02, .02, 18).at(0, -.01, 0).rx(90).at(-.002, .05, 0).c("glass_amber") + cyl(.02, .024, 12).at(0, -.012, 0).rx(90).at(-.002, .05, 0).c("white") + box(.004, .008, .022).at(.079, .034, 0).c("silver")
    if k == "paperclip":
        return tube([(.012, .001, 0), (.012, .001, .035), (.006, .001, .042), (0, .001, .035), (0, .001, -.01), (.005, .001, -.016), (.009, .001, -.01), (.009, .001, .028), (.006, .001, .032), (.003, .001, .028), (.003, .001, .0)], .001, 4).c("silver")
    if k == "pushpin":
        return cone(.001, .014, 5).rx(180).at(0, .014, 0).c("silver") + lathe([(0, .013), (.007, .013), (.004, .017), (.004, .025), (.007, .029), (0, .03)], 10).c("red")
    if k == "notebook":
        return box(.15, .014, .21).c("white") + box(.155, .003, .215).at(0, .014, 0).c("blue") + box(.155, .003, .215).at(0, -.003, 0).c("blue") + sum(torus(.008, .0015, 8, 3).rx(90).at(-.077, .007, -.09 + i * .02) for i in range(10)).c("silver") + box(.08, .001, .04).at(.01, .017, -.05).c("white")
    if k == "binder":
        return box(.06, .31, .004).at(0, 0, .14).c("red") + (box(.004, .31, .28).at(.028, 0, 0)).mx().c("red") + box(.044, .29, .23).at(0, .008, -.005).c("white") + box(.04, .1, .002).at(0, .15, .143).c("white") + cyl(.01, .003, 10).rx(90).at(0, .05, .142).c("black")
    if k == "clipboard":
        return box(.23, .005, .32, .002).c("wood") + box(.21, .003, .28).at(0, .005, .01).c("white") + box(.09, .012, .03, .003).at(0, .006, -.14).c("silver") + sum(box(.15, .001, .004).at(.015, .008, -.08 + i * .03) for i in range(6)).c("gray") + sum(box(.012, .001, .012).at(-.08, .008, -.08 + i * .03) for i in range(6)).c("blue")
    if k == "folder":
        return box(.24, .002, .31).c("wheat") + box(.22, .006, .29).at(.004, .002, 0).c("white") + box(.24, .002, .3).rz(3).at(0, .014, .005).c("wheat") + box(.002, .012, .08).at(.12, .0, -.1).c("wheat") + box(.02, .002, .08).at(.128, .002, -.1).c("red")
    if k == "sticky_notes":
        return sum(box(.076, .008, .076).ry(q).at(0, i * .008, 0).c(c) for i, (q, c) in enumerate(((4, "hotpink"), (-3, "lime"), (2, "yellow")))) + box(.076, .001, .05).rx(-20).at(0, .026, .012).ry(2).c("yellow")
    if k == "paper_stack":
        return sum(box(.21, .012, .297).ry(q).at(0, i * .012, 0) for i, q in enumerate((0, 2, -1.5, 1, -3))).c("white") + sum(box(.15, .001, .005).at(-.01, .0605, -.1 + i * .022).ry(-3) for i in range(9)).c("lightgray")
    if k == "paper_ball":
        return rock(.035, 5, .35, 1, 2).c("white")
    if k == "paper_plane":
        w = lambda s: convex([(0, 0, .14), (s * .07, .012, -.1), (0, .0, -.1), (0, .002, -.1), (s * .07, .014, -.1)])
        return (w(1) + w(-1)).at(0, .03, 0).c("white") + convex([(0, .03, .14), (.002, .03, -.1), (-.002, .03, -.1), (0, .0, -.1)]).c("lightgray")
    if k == "calculator":
        return box(.08, .014, .14, .004).c("charcoal") + box(.064, .001, .024).at(0, .014, -.045).c("lime") + sum(box(.013, .003, .01, .001).at(-.024 + i * .016, .014, -.015 + j * .017).c("orange" if i == 3 else "red" if (i, j) == (0, 0) else "lightgray") for i in range(4) for j in range(5)) + text("42", .012, .001).rx(-90).at(.02, .0155, -.04).c("black")
    if k == "hole_punch":
        return box(.12, .015, .1, .004).c("gunmetal") + (box(.025, .03, .05).at(.035, .015, -.01)).mx().c("silver") + box(.11, .012, .11, .004).rx(14).at(0, .055, -.01).c("blue")
    if k == "rubber_stamp":
        return box(.05, .015, .03, .002).c("wood") + box(.046, .004, .026).at(0, -.003, 0).c("red") + lathe([(.008, .015), (.006, .03), (.014, .05), (.012, .065), (0, .07)], 10).c("wood_dark")
    if k == "pencil_cup":
        return pipe(.04, .036, .1, 14).c("teal") + cyl(.036, .005, 14).c("teal") + sum((cyl(.004, .17, 6).c(c) + cone(.004, .012, 6).at(0, .17, 0).c("wheat")).rz(a).ry(b).at(x, .008, z) for c, a, b, x, z in (("yellow", -8, 0, 0, 0), ("red", 10, 40, 0, .01), ("green", -7, 110, .01, -.01), ("blue", 9, 200, -.01, 0))) + desk_item("ruler").sc(.6, 1, .6).rz(80).at(.01, .1, -.01)
    if k == "crayon_box":
        return box(.09, .08, .025).c("yellow") + box(.09, .02, .026).at(0, .03, 0).c("green") + sum((cyl(.005, .03, 7).at(0, .07, 0) + cone(.005, .012, 7).at(0, .1, 0)).at(-.036 + i * .012, (i % 3) * .003, 0).c(c) for i, c in enumerate(("red", "orange", "yellow", "green", "blue", "purple", "bark")))
    if k == "glue_stick":
        return cyl(.013, .07, 12).c("white") + cyl(.0135, .03, 12).at(0, .02, 0).c("orange") + cyl(.0105, .012, 12).at(0, .07, 0).c("lavender") + cyl(.0135, .03, 12).at(.04, 0, 0).c("orange") + cyl(.014, .008, 10).at(0, -.004, 0).c("orange")
    if k == "chalk_box":
        return box(.12, .05, .07).c("sky") + box(.1, .001, .05).at(0, .05, 0).c("navy") + sum(cyl(.005, .07, 7).rz(90).at(.035, .055 + (i % 2) * .008, -.02 + i * .009).c(c) for i, c in enumerate(("white", "pink", "white", "yellow", "white"))) + cyl(.005, .05, 7).rx(90).ry(30).at(.09, .005, .0).c("white")
    if k == "abacus":
        return ((box(.02, .22, .03).at(.15, 0, 0)).mx() + box(.32, .02, .04) + box(.32, .02, .03).at(0, .2, 0)).c("wood") + sum(rod((-.14, .045 + j * .036, 0), (.14, .045 + j * .036, 0), .002, 4).c("steel") + sum(ico(.012, 1).sc(.8, 1.2, 1.2).at((-.125 + i * .02) if i < 3 + j else (.125 - (9 - i) * .02), .045 + j * .036, 0) for i in range(10)).c(("red", "yellow", "green", "blue", "purple")[j]) for j in range(5))
    if k == "lunchbox":
        return Obj(box(.24, .1, .11, .012).c("red") + (box(.03, .025, .01).at(.07, .085, .056)).mx().c("silver")).node("lid", box(.24, .06, .11, .02).at(0, .1, 0).c("red") + extrude(star(5, .035, .015), .004).rx(-90).at(0, .162, 0).c("yellow") + tube([(-.05, .15, 0), (-.05, .19, 0), (.05, .19, 0), (.05, .15, 0)], .007, 6).c("white"), (0, .1, -.055)).anim("open", {"lid": [(0, Z0), (.5, (-110, 0, 0))]})
    if k == "globe_desk":
        g = ico(.12, 3)
        land = g.cif("green", lambda x, y, z: math.sin(x * 31 + 1) + math.sin(y * 27 + z * 19) + math.cos(z * 33 - x * 12) > .85)
        return Obj(cyl(.08, .02, 16).c("wood_dark") + cyl(.01, .04, 8).at(0, .02, 0).c("gold") + tube([(math.sin(t) * .135, .19 - math.cos(t) * .135, 0) for t in np.linspace(-.4, math.pi - .4, 13)], .006, 5).c("gold")).node("globe", Mesh(g.v, g.f, np.where(land.col == SLOT["green"], SLOT["green"], SLOT["blue"]), g.sm).cif("white", lambda x, y, z: abs(y) > .107).rz(-23).at(0, .19, 0), (0, .19, 0)).anim("spin", {"globe": spin((0, 1, 0), 4)})
    if k == "bell_desk":
        return Obj(cyl(.05, .012, 18).c("wood_dark") + dome(.042, 18, 5, .035).at(0, .014, 0).c("gold")).node("button", cyl(.004, .012, 7).at(0, .047, 0).c("silver") + ico(.007, 1).at(0, .06, 0).c("silver"), Z0).anim("ding", {"button": [(0, Z0, Z0), (.08, Z0, (0, -.006, 0)), (.2, Z0, Z0)]})
    if k == "name_plate":
        return wedge(.24, .06, .05).c("wood_dark") + box(.2, .003, .045).rx(50).at(0, .032, .006).c("gold") + text("BOSS", .025, .003).rx(-40).at(0, .0271, .0161).c("black")
    if k == "mail_tray":
        return sum((box(.26, .004, .33).c("black") + (box(.004, .05, .33).at(.128, 0, 0)).mx().c("black") + box(.26, .05, .004).at(0, 0, -.163).c("black") + box(.21, h, .297).ry(q).at(0, .004, 0).c("white")).at(0, .01 + i * .075, 0) for i, (h, q) in enumerate(((.02, 2), (.008, -3), (.03, 1)))) + (rod((.125, 0, -.15), (.125, .2, -.15), .004, 5) + rod((.125, 0, .14), (.125, .2, .14), .004, 5)).mx().c("silver")
    if k == "briefcase":
        return Obj(box(.42, .3, .06, .01).at(0, 0, -.02).c("leather_dark") + (box(.03, .02, .004).at(.13, .26, .042)).mx().c("gold")).node("lid", box(.42, .3, .045, .01).at(0, 0, .035).c("leather") + tube([(-.06, .3, .02), (-.05, .34, .02), (.05, .34, .02), (.06, .3, .02)], .01, 6).c("black") + (box(.03, .03, .006).at(.13, .25, .058)).mx().c("gold"), (0, 0, .012)).anim("open", {"lid": [(0, Z0), (.6, (100, 0, 0))]})
    if k == "id_badge":
        return box(.055, .003, .085, .001).c("white") + box(.055, .001, .02).at(0, .003, -.032).c("blue") + box(.025, .001, .028).at(-.01, .003, -.003).c("sky") + cyl(.006, .001, 9).at(-.01, .004, -.007).c("skin2") + box(.014, .001, .008).at(-.01, .004, .005).c("red") + sum(box(.035, .001, .003).at(0, .003, .02 + i * .007) for i in range(3)).c("gray") + tube([(0, .002, -.042), (.03, .002, -.1), (.03, .002, -.22), (0, .002, -.26), (-.03, .002, -.22), (-.03, .002, -.1), (0, .002, -.042)], .0025, 4).c("red")
    if k in ("envelope", "letter_open"):
        e = box(.22, .004, .12).c("cream") + (rod((-.11, .0045, -.06), (0, .0045, .015), .0012, 3) + rod((.11, .0045, -.06), (0, .0045, .015), .0012, 3)).c("bark")
        if k == "envelope":
            return e + cyl(.013, .004, 12).at(0, .003, .012).c("red")
        return box(.22, .003, .12).c("cream") + extrude([(-.11, 0), (.11, 0), (0, .075)], .001).rx(-90).at(0, .002, -.06).c("cream") + box(.2, .002, .14).at(0, .003, -.03).c("white") + sum(box(.15, .001, .004).at(-.015, .005, -.085 + i * .015) for i in range(6)).c("gray")
    if k == "newspaper":
        return box(.28, .012, .38, .002).c("lightgray") + text("NEWS", .05, .002).rx(-90).at(0, .013, -.12).c("black") + box(.24, .001, .003).at(0, .012, -.1).c("black") + box(.11, .001, .1).at(-.06, .012, -.03).c("gray") + sum(box(.1, .001, .006).at(.065, .012, -.075 + i * .014) for i in range(8)).c("gray") + sum(box(.1, .001, .006).at(x, .012, .05 + i * .014) for x in (-.06, .065) for i in range(8)).c("gray")
    if k == "report_card":
        return box(.21, .003, .28).c("cream") + box(.18, .001, .03).at(0, .003, -.11).c("navy") + sum(box(.1, .001, .006).at(-.035, .003, -.06 + i * .035).c("gray") + text(g, .02, .001).rx(-90).at(.07, .004, -.05 + i * .035).c("red" if g == "F" else "green") for i, g in enumerate(("A", "B+", "A", "C", "F"))) + extrude(star(5, .02, .009), .002).rx(-90).at(.075, .004, .11).c("gold")
    if k == "sharpener":
        return wedge(.016, .014, .026).c("silver") + box(.016, .012, .012).at(0, 0, -.007).c("silver") + box(.008, .001, .02).rx(28).at(0, .009, .001).c("steel") + cyl(.004, .002, 8).rx(-90).at(0, .007, -.0125).c("black")
    return torus(.045, .005, 20, 5).at(0, .012, -.05).c("black") + cyl(.043, .004, 20).at(0, .01, -.05).c("glass_blue") + cyl(.008, .09, 8, .01).rx(90).at(0, .012, .0).c("wood_dark") + cyl(.0085, .012, 8).rx(90).at(0, .012, -.006).c("gold")


@model("office school furniture workplace", v={n: dict(k=n) for n in ("school_desk", "teacher_desk", "chalkboard", "whiteboard", "lockers", "locker_open", "water_cooler", "filing_cabinet", "photocopier", "printer", "shredder", "cubicle", "conference_table", "projector", "projector_screen", "reception_desk", "coat_rack", "notice_board", "server_rack", "time_clock", "suggestion_box", "podium", "school_bell", "bookcase_school", "science_poster", "flip_chart", "partition", "swivel_stool", "safe_office", "paper_bin")}, limit=7000)
def office(k):
    if k == "school_desk":
        return box(.65, .03, .45, .006).at(0, .68, .1).c("wood_light") + box(.58, .12, .4).at(0, .55, .1).c("gray") + (tube([(.28, .6, .28), (.28, .02, .3), (.28, .02, -.45), (.2, .42, -.45)], .014, 6)).mx().c("silver") + box(.42, .03, .38, .01).at(0, .42, -.4).c("blue") + box(.42, .28, .03, .01).rx(-8).at(0, .55, -.6).c("blue") + (rod((.17, .42, -.55), (.17, .75, -.62), .012, 5)).mx().c("silver") + desk_item("notebook").ry(8).at(-.1, .713, .1) + desk_item("pencil").ry(-15).at(.12, .71, .12)
    if k == "teacher_desk":
        return box(1.5, .05, .7, .008).at(0, .72, 0).c("wood") + (box(.4, .68, .62).at(.52, .04, 0)).mx().c("wood_dark") + (box(.34, .18, .02).at(.52, .5, -.31) + box(.34, .18, .02).at(.52, .28, -.31) + box(.34, .18, .02).at(.52, .06, -.31)).mx().c("wood") + box(.7, .4, .03).at(0, .3, .28).c("wood_dark") + (ico(.018, 0).at(.52, .59, -.33) + ico(.018, 0).at(.52, .37, -.33) + ico(.018, 0).at(.52, .15, -.33)).mx().c("gold") + ico(.045, 2).sc(1, .9, 1).at(.5, .81, .05).c("red") + cyl(.004, .03, 5).at(.5, .845, .05).c("bark") + sum(box(.2, .035, .26).ry(q).at(-.5, .77 + i * .035, .0).c(c) for i, (q, c) in enumerate(((3, "red"), (-5, "blue"), (6, "green")))) + desk_item("name_plate").at(0, .77, .25)
    if k in ("chalkboard", "whiteboard"):
        a, b = ("grass_dark", "wood") if k == "chalkboard" else ("white", "silver")
        m = box(2.4, 1.2, .03).at(0, .9, 0).c(a) + (box(2.46, .05, .05).at(0, .88, 0) + box(2.46, .05, .05).at(0, 2.08, 0) + (box(.05, 1.25, .05).at(1.21, .88, 0)).mx() + box(2.0, .02, .08).at(0, .88, .06)).c(b)
        if k == "chalkboard":
            return m + (text("ABC", .22, .006).at(-.7, 1.65, .017) + text("1+2=3", .16, .006).at(-.55, 1.2, .017)).c("white") + (torus(.16, .008, 16, 4).rx(90).at(.65, 1.55, .018) + rod((.55, 1.2, .018), (.9, 1.2, .018), .007, 4) + rod((.9, 1.2, .018), (.9, 1.38, .018), .007, 4) + rod((.9, 1.38, .018), (.55, 1.2, .018), .007, 4)).c("yellow") + box(.14, .04, .05).at(.6, .9, .06).c("black") + cyl(.007, .07, 6).rz(90).at(0, .908, .06).c("white")
        return m + (box(.5, .02, .006).at(-.7, 1.75, .017) + box(.8, .012, .006).at(-.55, 1.6, .017) + box(.65, .012, .006).at(-.62, 1.5, .017)).c("blue") + sum(box(.1, h, .006).at(.4 + i * .16, 1.2, .017).c(c) for i, (h, c) in enumerate(((.2, "red"), (.35, "green"), (.28, "blue"), (.5, "orange")))) + (box(.75, .012, .006).at(.64, 1.18, .017) + box(.012, .6, .006).at(.3, 1.18, .017)).c("black") + sum(cyl(.01, .11, 8).rz(90).at(-.3 + i * .18, .912, .07).c(c) for i, c in enumerate(("red", "blue", "green"))) + (rod((1.1, .9, 0), (1.1, .05, 0), .02, 6) + rod((1.1, .05, -.3), (1.1, .05, .3), .02, 6)).mx().c("silver")
    if k in ("lockers", "locker_open"):
        cols = ("blue", "blue", "red", "blue") if k == "lockers" else ("blue",)
        n = len(cols)
        face = lambda c: box(.34, 1.7, .02).c(c) + sum(box(.2, .012, .006).at(0, 1.4 + i * .04, .011) for i in range(5)).c("navy") + box(.03, .12, .025).at(.12, .85, .015).c("silver") + box(.1, .05, .006).at(0, 1.25, .011).c("white")
        shell = (box(.38 * n, .08, .5) + box(.38 * n, .04, .5).at(0, 1.8, 0) + box(.38 * n, 1.8, .02).at(0, 0, -.24) + sum(box(.03, 1.8, .5).at(-.19 * n + i * .38, 0, 0) for i in range(n + 1))).c("gunmetal")
        if n > 1:
            return shell + sum(face(c).at(-.19 * n + .19 + i * .38, .09, .24) for i, c in enumerate(cols))
        return Obj(shell + box(.34, .02, .44).at(0, 1.45, 0).c("gunmetal") + sum(box(.04, .22, .16).at(-.12 + i * .045, 1.47, 0).c(c) for i, c in enumerate(("red", "green", "yellow", "purple"))) + box(.26, .32, .16, .04).at(0, .1, 0).c("orange") + box(.2, .5, .04).at(0, .85, -.1).c("teal")).node("door", face("blue").at(0, .09, .24) + box(.15, .2, .004).at(0, 1.2, .228).c("hotpink"), (-.17, 0, .24)).anim("open", {"door": [(0, Z0), (.5, (0, -110, 0))]})
    if k == "water_cooler":
        return box(.32, .95, .32, .02).c("white") + box(.22, .2, .1).at(0, .62, .12).c("gray") + (box(.03, .04, .05).at(.05, .77, .17)).c("red") + (box(.03, .04, .05).at(-.05, .77, .17)).c("blue") + box(.2, .015, .1).at(0, .62, .17).c("black") + lathe([(.05, .95), (.06, 1.0), (.14, 1.05), (.14, 1.35), (.12, 1.4), (0, 1.4)], 16).c("glass_blue") + (torus(.141, .008, 16, 4).at(0, 1.15, 0) + torus(.141, .008, 16, 4).at(0, 1.27, 0)).c("glass_blue") + cyl(.035, .3, 10).at(.2, .55, .0).c("white")
    if k == "filing_cabinet":
        o = Obj(box(.45, 1.3, .58, .008).at(0, .02, -.02).c("gray") + desk_item("binder").rz(90).ry(20).at(.05, 1.35, 0))
        for i in range(4):
            o.node(f"drawer_{i + 1}", box(.41, .29, .5).at(0, .05 + i * .315, .03).c("lightgray") + box(.12, .02, .03).at(0, .22 + i * .315, .29).c("silver") + box(.1, .04, .01).at(0, .27 + i * .315, .28).c("white") + (sum(box(.36, .2, .012).at(0, .12 + i * .315, -.18 + j * .05).c(("wheat", "cream")[j % 2]) for j in range(8)) if i == 3 else Mesh()), Z0)
        return o.anim("open", {"drawer_4": [(0, Z0, Z0), (.6, Z0, (0, 0, .42))]})
    if k == "photocopier":
        return box(.65, .75, .6, .015).c("lightgray") + sum(box(.56, .16, .01).at(0, .06 + i * .19, .3).c("gray") + box(.16, .02, .02).at(0, .17 + i * .19, .31).c("black") for i in range(3)) + box(.7, .12, .62, .01).at(0, .82, 0).c("white") + box(.65, .08, .55).at(0, .75, 0).c("gunmetal") + box(.6, .06, .5, .01).at(-.04, .94, -.04).c("gray") + box(.18, .02, .1).rx(15).at(.24, .945, .27).c("glow_blue") + box(.25, .03, .5).at(-.44, .7, 0).c("gray") + box(.21, .02, .3).at(-.44, .73, 0).c("white")
    if k == "printer":
        return box(.42, .18, .34, .015).c("charcoal") + box(.36, .02, .2).at(0, .18, -.04).c("black") + box(.28, .18, .01).rx(-20).at(0, .17, -.13).c("white") + box(.26, .01, .16).at(0, .04, .22).c("gray") + box(.21, .006, .15).at(0, .05, .23).c("white") + box(.08, .012, .03).at(.13, .18, .12).c("glow_green") + box(.3, .03, .01).at(0, .06, .168).c("black")
    if k == "shredder":
        return box(.32, .4, .24, .01).c("black") + box(.36, .16, .28, .02).at(0, .4, 0).c("gunmetal") + box(.24, .005, .02).at(0, .56, 0).c("black") + box(.21, .14, .004).at(0, .5, 0).c("white") + box(.15, .22, .245).at(0, .06, 0).c("glass") + sum(box(.006, .1 + (i % 3) * .03, .006).rz(8 * (-1) ** i).at(-.06 + i * .012, .08, .1) for i in range(11)).c("white") + box(.03, .015, .03).at(.13, .56, .08).c("glow_green")
    if k in ("cubicle", "partition"):
        W = lambda w: box(w, 1.35, .05).at(0, .05, 0).c("teal") + (box(w + .02, .04, .07).at(0, 1.38, 0) + box(w + .02, .06, .07) + (box(.04, 1.42, .07).at(w / 2, 0, 0)).mx()).c("gray")
        if k == "partition":
            return W(1.5) + (box(.06, .03, .5).at(.65, 0, 0)).mx().c("gray")
        return W(2).at(0, 0, -1) + (W(2).ry(90).at(1, 0, 0)).mx() + box(1.9, .04, .7).at(0, .72, -.62).c("birch") + box(.4, .66, .55).at(.7, .04, -.65).c("lightgray") + box(.6, .36, .04, .008).at(-.2, .9, -.75).c("charcoal") + box(.54, .3, .01).at(-.2, .93, -.727).c("glow_blue") + box(.08, .16, .06).at(-.2, .76, -.77).c("charcoal") + box(.42, .02, .14).at(-.2, .76, -.45).c("black") + desk_item("pencil_cup").at(.3, .76, -.7) + desk_item("paper_stack").at(.7, .76, -.6) + (box(.12, .12, .006).c("yellow") + box(.12, .12, .006).at(.18, .05, 0).c("hotpink")).at(-.75, 1.1, -.968) + cyl(.03, .4, 8).at(-.2, .05, .15).c("silver") + cyl(.25, .06, 14).at(-.2, .45, .15).c("black") + box(.42, .45, .06, .03).at(-.2, .6, .38).c("black") + (rod((0, .05, 0), (.25, .04, 0), .02, 5)).rad(5).at(-.2, 0, .15).c("gunmetal")
    if k == "conference_table":
        ch = box(.45, .08, .45, .03).at(0, .43, 0).c("black") + box(.45, .5, .06, .03).at(0, .55, -.22).c("black") + cyl(.03, .38, 8).at(0, .06, 0).c("silver") + (rod((0, .06, 0), (.24, .03, 0), .018, 5)).rad(5).c("silver")
        return flip(slab(arc2(.6, 0, 180, 9, 0, .9) + arc2(.6, 180, 360, 9, 0, -.9), .05)).at(0, .7, 0).c("wood") + (box(.5, .7, .1).at(0, 0, .8)).mz().c("wood_dark") + sum(ch.ry(-90).at(1.0, 0, z) + ch.ry(90).at(-1.0, 0, z) for z in (-.7, 0, .7)) + ch.at(0, 0, -1.8) + ch.ry(180).at(0, 0, 1.8) + sum(box(.21, .004, .297).ry(q).at(x, .75, z) for x, z, q in ((.35, .7, 90), (-.35, 0, 92), (.35, -.7, 85))).c("white") + cyl(.1, .03, 14).at(0, .75, 0).c("black")
    if k == "projector":
        return box(.32, .1, .26, .015).at(0, .02, 0).c("white") + cyl(.04, .05, 14).rx(90).at(.07, .07, .12).c("gray") + cyl(.032, .004, 14).rx(90).at(.07, .07, .169).c("glow_white") + sum(box(.1, .006, .004).at(-.08, .05 + i * .012, .129) for i in range(5)).c("gray") + (cyl(.012, .02, 8).at(.12, 0, .09)).mx().mz().c("black") + sum(cyl(.008, .004, 8).at(-.06 + i * .03, .12, -.05) for i in range(4)).c("gray")
    if k == "projector_screen":
        return box(1.9, 1.2, .01).at(0, .9, 0).c("white") + (box(1.96, 1.26, .008).at(0, .87, -.004)).c("black") + cyl(.04, 2.0, 10).at(0, -1.0, 0).rz(90).at(0, 2.17, 0).c("gray") + cyl(.018, 2.1, 8).at(0, 0, -.05).c("silver") + (rod((0, .35, -.05), (.5, .02, .2), .015, 5) + rod((0, .35, -.05), (-.5, .02, .2), .015, 5) + rod((0, .35, -.05), (0, .02, -.55), .015, 5)).c("silver") + text("Q4", .4, .006).at(-.4, 1.4, .006).c("blue") + sum(box(.14, .15 + i * .14, .004).at(.2 + i * .2, 1.1, .006) for i in range(3)).c("orange")
    if k == "reception_desk":
        A = [math.radians(a) for a in range(-60, 61, 12)]
        ring = lambda r0, r1, h: flip(slab([(math.sin(a) * r1, -math.cos(a) * r1) for a in A] + [(math.sin(a) * r0, -math.cos(a) * r0) for a in A[::-1]], h))
        return (ring(1.5, 1.6, 1.1).c("white") + ring(1.1, 1.65, .04).at(0, 1.1, 0).c("wood") + ring(1.0, 1.5, .04).at(0, .72, 0).c("wood_light") + ring(1.6, 1.62, .1).at(0, .1, 0).c("glow_blue")).at(0, 0, -1.2) + text("HELLO", .16, .02).at(0, .6, .41).c("blue") + desk_item("bell_desk").all().at(.45, 1.14, .1) + box(.4, .28, .03).at(-.3, .86, .0).c("charcoal")
    if k == "coat_rack":
        return cyl(.03, 1.75, 9).c("wood_dark") + ico(.045, 1).at(0, 1.78, 0).c("wood_dark") + (rod((0, .25, 0), (.28, .02, 0), .02, 6)).rad(4).c("wood_dark") + (tube([(0, 1.55, 0), (.12, 1.6, 0), (.16, 1.7, 0)], .013, 6)).rad(6).c("wood_dark") + loft([[(x * w + .2, y, z * d) for x, z in ngon(9)] for y, w, d in ((.75, .16, .1), (1.2, .12, .08), (1.5, .14, .07), (1.6, .05, .04))]).c("navy") + ico(.09, 1).sc(1, .6, 1).at(-.16, 1.72, 0).c("red")
    if k == "notice_board":
        g = rng(4)
        return box(1.4, .9, .03).at(0, .9, 0).c("sand") + (box(1.46, .05, .05).at(0, .87, 0) + box(1.46, .05, .05).at(0, 1.78, 0) + (box(.05, .95, .05).at(.71, .87, 0)).mx()).c("wood") + sum((box(w, h, .004).c(c) + ico(.012, 0).at(0, h - .02, .008).c("red")).rz(float(g.uniform(-9, 9))).at(x, y, .018) for x, y, w, h, c in ((-.5, 1.4, .2, .26, "white"), (-.2, 1.45, .15, .15, "yellow"), (.05, 1.35, .22, .3, "sky"), (.4, 1.4, .25, .2, "white"), (-.45, 1.0, .28, .2, "pink"), (-.05, 1.0, .15, .22, "white"), (.2, .98, .15, .15, "lime"), (.48, 1.0, .2, .28, "cream")))
    if k == "server_rack":
        g = rng(9)
        return box(.6, 1.9, .8, .01).c("black") + sum(box(.52, .11, .02).at(0, .1 + i * .145, .4).c("gunmetal") + sum(ico(.008, 0).at(-.22 + j * .03, .155 + i * .145, .412).c(("glow_green", "glow_blue", "glow_orange")[int(g.integers(3))]) for j in range(6)) + box(.2, .05, .01).at(.12, .13 + i * .145, .41).c("charcoal") for i in range(12)) + (box(.03, 1.86, .03).at(.28, .02, .4)).mx().c("gray")
    if k == "time_clock":
        return box(.26, .36, .12, .01).c("gray") + cyl(.09, .015, 18).rx(90).at(0, .25, .06).c("white") + (box(.008, .06, .004).at(0, .25, .078) + box(.045, .008, .004).at(.02, .246, .078)).c("black") + box(.12, .01, .03).at(0, .1, .06).c("black") + box(.09, .1, .004).at(0, .1, .066).c("cream") + (box(.04, .3, .06).at(.17, .03, 0)).c("gunmetal") + sum(box(.03, .05, .05).at(.17, .05 + i * .06, .012) for i in range(5)).c("cream")
    if k == "suggestion_box":
        return box(.25, .3, .2, .008).c("wood") + box(.16, .006, .02).at(0, .3, 0).c("black") + box(.12, .1, .004).rz(8).at(0, .27, 0).c("white") + box(.16, .08, .004).at(0, .12, .1).c("gold") + text("IDEAS", .035, .004).at(0, .145, .103).c("black") + box(.03, .04, .02).at(0, .03, .105).c("steel")
    if k == "podium":
        return box(.6, .06, .5, .01).c("wood_dark") + box(.45, .95, .35).at(0, .06, 0).c("wood") + wedge(.62, .12, .48).ry(180).at(0, 1.01, 0).c("wood_dark") + cyl(.1, .015, 18).rx(90).at(0, .65, .175).c("gold") + extrude(star(5, .07, .03), .01).at(0, .65, .195).c("blue") + tube([(.12, 1.1, .1), (.12, 1.28, .12), (.1, 1.36, .0)], .007, 5).c("black") + ico(.022, 1).at(.1, 1.37, -.01).c("charcoal") + box(.21, .004, .28).rx(-14).at(-.05, 1.08, -.02).c("white")
    if k == "school_bell":
        return Obj(box(.2, .26, .02).c("wood_dark") + box(.08, .08, .05, .008).at(0, .03, .03).c("black") + cyl(.09, .03, 20, .075).rx(90).at(0, .16, .03).c("red") + dome(.075, 20, 3, .015).rx(90).at(0, .16, .06).c("red") + ico(.012, 1).at(0, .16, .078).c("silver")).node("striker", rod((0, .07, .045), (.07, .1, .045), .003, 4).c("silver") + ico(.011, 1).at(.074, .102, .045).c("silver"), (0, .07, .045)).anim("ring", {"striker": [(0, Z0), (.04, (0, 0, 12)), (.08, Z0)]})
    if k == "bookcase_school":
        g = rng(12)
        m = (box(1.2, .03, .3) + box(1.2, .03, .3).at(0, .42, 0) + box(1.2, .03, .3).at(0, .84, 0) + (box(.03, .87, .3).at(.585, 0, 0)).mx() + box(1.2, .87, .015).at(0, 0, -.14)).c("birch")
        for y in (.03, .45):
            x = -.55
            while x < .5:
                w, h = float(g.uniform(.02, .05)), float(g.uniform(.22, .33))
                m += box(w, h, .2).at(x + w / 2, y, .0).c(("red", "blue", "green", "yellow", "purple", "orange", "teal", "hotpink")[int(g.integers(8))])
                x += w + .003
        return m + desk_item("globe_desk").all().at(-.35, .87, 0) + ico(.11, 2).at(.35, .98, 0).c("orange") + torus(.111, .004, 20, 3).at(.35, .98, 0).c("black") + torus(.111, .004, 20, 3).rx(90).at(.35, .98, 0).c("black")
    if k == "science_poster":
        return box(.7, 1.0, .01).c("navy") + box(.7, .14, .012).at(0, .86, 0).c("yellow") + text("SPACE", .08, .004).at(0, .89, .006).c("navy") + sum(ico(r, 1).sc(1, 1, .3).at(x, y, .008).c(c) for x, y, r, c in ((-.2, .2, .1, "yellow"), (-.02, .33, .03, "gray"), (.07, .42, .045, "orange"), (.16, .53, .05, "sky"), (.23, .65, .035, "red"), (.05, .7, .06, "sand"))) + pipe(.09, .07, .003, 18).rx(70).at(.05, .7, .02).c("cream") + sum(ico(.006, 0).at(x, y, .008) for x, y in ((-.25, .75), (-.1, .8), (.28, .3), (.2, .15), (-.28, .5), (0, .1))).c("white")
    if k == "flip_chart":
        return (beam((.3, 0, .25), (.05, 1.8, 0), .035, .02)).mx().c("silver") + beam((0, 0, -.45), (0, 1.8, 0), .035, .02).c("silver") + box(.7, .04, .04).at(0, 1.72, .04).c("gray") + box(.66, .9, .012).rx(-6).at(0, .83, .14).c("white") + box(.6, .02, .06).at(0, .8, .17).c("gray") + (text("PLAN", .12, .006).at(0, .72, .008).c("red") + sum(box(.04, .04, .005).at(-.24, .56 - i * .14, .008).c("blue") + box(.4, .014, .005).at(.03, .57 - i * .14, .008).c("gray") for i in range(4))).rx(-6).at(0, .83, .14)
    if k == "swivel_stool":
        return cyl(.2, .06, 16).at(0, .5, 0).c("red") + torus(.2, .015, 16, 5).at(0, .52, 0).c("chrome") + cyl(.025, .42, 9).at(0, .08, 0).c("chrome") + (rod((0, .08, 0), (.25, .05, 0), .018, 6) + ico(.03, 1).at(.25, .03, 0).c("black")).rad(5).c("chrome")
    if k == "safe_office":
        return Obj(box(.6, .7, .04).at(0, .05, -.28).c("gunmetal") + (box(.05, .7, .56).at(.275, .05, 0)).mx().c("gunmetal") + (box(.6, .05, .56).at(0, .05, 0) + box(.6, .05, .56).at(0, .7, 0) + box(.5, .02, .5).at(0, .4, 0)).c("gunmetal") + (cyl(.03, .05, 8).at(.24, 0, .22)).mx().mz().c("black") + sum(box(.09, .025, .16).at(-.12 + (i % 3) * .11, .1 + (i // 3) * .027, .0) for i in range(9)).c("green") + sum(box(.12, .04, .06).at(-.1 + (i % 2) * .14, .42 + (i // 2) * .042, .02) for i in range(4)).c("gold")).node("door", box(.6, .7, .06, .01).at(0, .05, .31).c("gray") + cyl(.06, .03, 16).rx(90).at(-.08, .42, .34).c("black") + cyl(.02, .02, 10).rx(90).at(-.08, .42, .37).c("silver") + sum(rod((.12, .42, .37), (.12 + math.sin(a) * .07, .42 + math.cos(a) * .07, .37), .009, 5) for a in (0, 2.1, 4.2)).c("silver"), (-.3, 0, .28)).anim("open", {"door": [(0, Z0), (.9, (0, -115, 0))]})
    return flip(loft([[(x * w, y, z * w) for x, z in ngon(14)] for y, w in ((0, .12), (.3, .16), (.3, .152), (.01, .112))])).c("gunmetal") + sum(desk_item("paper_ball").ry(i * 70).at(math.sin(i * 2) * .07, .24 + (i % 2) * .05, math.cos(i * 2) * .07) for i in range(5)) + desk_item("paper_ball").at(.24, .03, .1)


@model("shop store supermarket retail bank money", v={n: dict(k=n) for n in ("cash_register", "card_reader", "barcode_scanner", "shopping_cart", "shopping_basket", "gondola_empty", "gondola_food", "gondola_drinks", "drinks_fridge", "freezer_chest", "checkout_counter", "produce_apples", "produce_oranges", "produce_lettuce", "produce_carrots", "bakery_case", "deli_scale", "gumball_machine", "price_tag", "sale_sign", "open_sign", "closed_sign", "paper_bag", "shopping_bag", "gift_card", "receipt", "mannequin", "clothes_rack", "shoe_wall", "jewelry_case", "turnstile", "atm", "teller_window", "money_counter", "money_stack", "coin_roll", "piggy_bank", "anti_theft_gate", "awning", "sandwich_board", "fitting_room", "basket_stack", "newspaper_rack", "flower_stand", "lemonade_stand")}, limit=8000)
def shop(k):
    if k == "cash_register":
        return Obj(box(.42, .12, .42, .008).c("charcoal") + box(.38, .1, .3, .015).at(0, .12, -.04).c("gray") + sum(box(.03, .02, .03, .004).at(-.13 + i * .04, .213, -.08 + j * .042).c("red" if i == 4 else "green" if (i, j) == (3, 3) else "white") for i in range(5) for j in range(4)) + box(.2, .13, .03, .006).rx(-12).at(.06, .24, -.17).c("charcoal") + box(.17, .09, .005).rx(-12).at(.06, .262, -.151).c("glow_green") + box(.06, .1, .004).at(-.14, .22, -.15).c("white") + box(.09, .05, .08).at(-.14, .2, -.17).c("charcoal")).node("drawer", box(.38, .08, .38).at(0, .02, .01).c("gunmetal") + box(.4, .1, .012).at(0, .01, .205).c("gray") + sum(box(.055, .02, .12).at(-.14 + i * .07, .095, -.05) for i in range(5)).c("green") + sum(cyl(.022, .02, 9).at(-.14 + i * .07, .095, .1) for i in range(5)).c("gold"), Z0).anim("open", {"drawer": [(0, Z0, Z0), (.25, Z0, (0, 0, .3))]})
    if k == "card_reader":
        return box(.08, .05, .16, .01).c("charcoal") + box(.06, .003, .04).at(0, .05, -.045).c("glow_blue") + sum(box(.014, .005, .01).at(-.02 + i * .02, .05, .0 + j * .016) for i in range(3) for j in range(3)).c("white") + sum(box(.014, .005, .01).at(-.02 + i * .02, .05, .05).c(c) for i, c in enumerate(("red", "yellow", "green"))) + box(.054, .002, .06).at(0, .015, .1).c("gold")
    if k == "barcode_scanner":
        return box(.035, .13, .04, .01).rx(-12).c("black") + box(.06, .05, .13, .015).at(0, .12, .03).c("red") + box(.045, .025, .01).at(0, .135, .094).c("glow_red") + box(.01, .025, .012).at(0, .09, .03).c("gray") + tube([(0, .0, .02), (0, -.02, .0), (.03, -.02, -.08)], .005, 5).c("black")
    if k == "shopping_cart":
        g = lambda a, b: rod(a, b, .005, 4)
        T, B = [(-.26, .95, -.42), (.26, .95, -.42), (.2, .85, .45), (-.2, .85, .45)], [(-.2, .5, -.36), (.2, .5, -.36), (.16, .52, .38), (-.16, .52, .38)]
        L = lambda p, q, t: tuple(p[i] + (q[i] - p[i]) * t for i in range(3))
        m = sum(rod(T[i], T[(i + 1) % 4], .01, 5) + rod(B[i], B[(i + 1) % 4], .008, 5) for i in range(4))
        for i in range(4):
            j = (i + 1) % 4
            m += sum(g(L(T[i], T[j], t), L(B[i], B[j], t)) for t in np.linspace(0, 1, 9 if i % 2 else 6)) + sum(g(L(B[i], T[i], t), L(B[j], T[j], t)) for t in (.33, .66))
        m += sum(g(L(B[0], B[1], t), L(B[3], B[2], t)) for t in np.linspace(.15, .85, 6))
        return m.c("silver") + (tube([(.2, .5, -.36), (.22, .2, -.4), (.18, .16, .45)], .014, 6) + rod((.26, .95, -.42), (.26, 1.02, -.52), .012, 5)).mx().c("silver") + rod((-.27, 1.02, -.52), (.27, 1.02, -.52), .018, 7).c("red") + (wheel(.06).at(.2, .06, -.38) + wheel(.06).at(.18, .06, .42)).mx().c("black") + (box(.03, .1, .03).at(.2, .08, -.38) + box(.03, .1, .03).at(.18, .08, .42)).mx().c("gray") + sum(rod((-.2 + i * .1, .2, -.38), (-.17 + i * .085, .17, .42), .006, 4) for i in range(5)).c("silver")
    if k in ("shopping_basket", "basket_stack"):
        b = flip(loft([[(x * w, y, z * w * .68) for x, z in rrect(2, 2, .3)] for y, w in ((0, .17), (.22, .22), (.22, .21), (.01, .16))])).c("red") + sum(box(.02, .12, .002).at(-.13 + i * .043, .06, .137) for i in range(7)).c("red_dark")
        if k == "shopping_basket":
            return b + (tube([(-.2, .22, .05), (-.18, .36, .02), (.18, .36, .02), (.2, .22, .05)], .008, 5) + tube([(-.2, .22, -.05), (-.18, .36, -.02), (.18, .36, -.02), (.2, .22, -.05)], .008, 5)).c("black")
        return sum(b.at(0, .08 + i * .09, 0) for i in range(6)) + box(.5, .05, .4, .01).at(0, .03, 0).c("gunmetal") + (wheel(.03, .02, 9).at(.2, .03, .15)).mx().mz().c("black")
    if k.startswith("gondola"):
        t = k[8:]
        m = box(1.2, 1.6, .05).at(0, .05, -.22).c("lightgray") + box(1.2, .15, .45).c("gray") + sum(box(1.18, .025, .38).at(0, .45 + i * .38, -.02) for i in range(3)).c("white") + sum(box(1.18, .04, .006).at(0, .45 + i * .38, .172) for i in range(3)).c("red") + (box(.03, 1.65, .06).at(.6, 0, -.22)).mx().c("gray") + box(1.2, .15, .04).at(0, 1.6, -.2).c("red") + sum(box(.06, .03, .004).at(-.42 + j * .28, .455 + i * .38, .176) for i in range(3) for j in range(4)).c("white")
        if t == "empty":
            return m
        g = rng(7 if t == "food" else 8)
        P = ("red", "yellow", "blue", "green", "orange", "purple", "hotpink", "teal")
        for i, y in enumerate((.15, .475, .855, 1.235)):
            for s in range(3):
                c = P[int(g.integers(8))]
                h, x0 = float(g.uniform(.17, .26)), -.39 + s * .39
                for j in range(3):
                    for z in (.07, -.08):
                        x = x0 + (j - 1) * .115
                        if t == "food":
                            m += (box(.095, h, .1).c(c) + box(.06, h * .3, .102).at(0, h * .4, 0).c("white")).at(x, y, z) if (i + s) % 2 else (cyl(.045, h * .6, 9).c("silver") + cyl(.046, h * .4, 9).at(0, h * .1, 0).c(c)).at(x, y, z)
                        else:
                            m += (cyl(.036, h * .7, 8).c(c) + cyl(.036, h * .3, 8, .013).at(0, h * .7, 0).c(c) + cyl(.015, .02, 6).at(0, h, 0).c("white") + cyl(.037, h * .25, 8).at(0, h * .3, 0).c("white")).at(x, y, z)
        return m
    if k == "drinks_fridge":
        g = rng(3)
        m = box(.7, 1.9, .05).at(0, .1, -.28).c("white") + (box(.05, 1.9, .6).at(.325, .1, 0)).mx().c("blue") + box(.7, .15, .6).c("black") + box(.7, .25, .62).at(0, 1.8, 0).c("blue") + text("COLD", .13, .012).at(0, 1.86, .31).c("white") + sum(box(.6, .015, .48).at(0, .15 + i * .4, 0) for i in range(4)).c("silver")
        for i in range(4):
            for j in range(5):
                c = ("red", "orange", "green", "blue", "yellow", "purple")[int(g.integers(6))]
                m += (cyl(.045, .18, 9).c(c) + cyl(.045, .07, 9, .015).at(0, .18, 0).c(c) + cyl(.018, .025, 7).at(0, .25, 0).c("white")).at(-.24 + j * .12, .165 + i * .4, .12)
        return Obj(m + box(.02, 1.55, .02).at(.28, .18, .22).c("glow_white")).node("door", box(.62, 1.62, .02).at(0, .16, .29).c("glass") + (box(.05, 1.64, .035).at(.3, .15, .29)).mx().c("gray") + (box(.64, .05, .035).at(0, .15, .29) + box(.64, .05, .035).at(0, 1.74, .29)).c("gray") + box(.02, .4, .04).at(.28, .8, .33).c("silver"), (-.32, 0, .29)).anim("open", {"door": [(0, Z0), (.6, (0, -95, 0))]})
    if k == "freezer_chest":
        g = rng(6)
        return box(1.6, .75, .75, .03).at(0, .06, 0).c("white") + box(1.45, .02, .6).at(0, .8, 0).c("ice") + (box(1.6, .1, .08).at(0, .8, .335)).mz().c("blue") + (box(.08, .1, .75).at(.76, .8, 0)).mx().c("blue") + sum(box(.2, .05, .14).ry(float(g.uniform(-15, 15))).at(-.6 + (i % 6) * .24, .8, -.18 + (i // 6) * .19).c(("red", "yellow", "hotpink", "green", "sky", "orange")[int(g.integers(6))]) for i in range(18)) + (box(.75, .012, .62).at(-.37, .9, 0) + box(.75, .012, .62).at(.37, .915, 0)).c("glass") + text("ICE CREAM", .13, .01).at(0, .4, .376).c("blue")
    if k == "checkout_counter":
        return box(2.4, .8, .6, .01).c("lightgray") + box(2.45, .04, .7).at(0, .8, 0).c("gray") + box(1.3, .01, .45).at(-.45, .84, 0).c("rubber") + box(.35, .012, .35).at(.42, .84, 0).c("silver") + box(.2, .014, .2).at(.42, .84, 0).c("glass_red") + shop("cash_register").all().ry(90).at(.95, .84, .0) + shop("card_reader").at(.6, .84, .28) + sum((box(w, h, .1).c(c)).at(x, .85, z) for x, z, w, h, c in ((-.9, .05, .12, .2, "red"), (-.7, -.08, .08, .14, "yellow"), (-.5, .08, .14, .09, "green"))) + cyl(.045, .17, 9).at(-.3, .85, -.05).c("orange") + cyl(.015, 1.1, 7).at(1.15, .84, -.28).c("gray") + box(.25, .25, .06).at(1.15, 1.9, -.28).c("glow_green") + text("1", .17, .01).at(1.15, 1.94, -.25).c("white") + box(2.4, .1, .01).at(0, .4, .3).c("red")
    if k.startswith("produce"):
        t = k[8:]
        m = box(.9, .04, .6).rx(22).at(0, .55, 0).c("wood") + (box(.04, .16, .62).rx(22).at(.45, .53, 0)).mx().c("wood_dark") + box(.94, .16, .04).at(0, .42, .3).c("wood_dark") + box(.94, .16, .04).at(0, .64, -.28).c("wood_dark") + legs(.9, .5, .45, .06).c("wood_dark") + box(.8, .3, .4).at(0, .15, 0).c("wood")
        c = {"apples": "red", "oranges": "orange", "lettuce": "lettuce", "carrots": "carrot"}[t]
        g = rng(5)
        for i in range(8 if t != "lettuce" else 5):
            for j in range(5 if t != "lettuce" else 3):
                if t == "carrots":
                    f = cone(.025, .2, 6).rx(90).at(0, 0, -.08).c(c) + sum(cone(.012, .08, 3).rx(-90 + q).at(0, 0, -.08) for q in (-15, 15)).c("leaf")
                    if j > 2:
                        continue
                    p = (-.36 + i * .103, .03 + (i % 2) * .02, -.16 + j * .17)
                elif t == "lettuce":
                    f = ico(.075, 1).jit(.012, i * 7 + j).c(c) + ico(.055, 1).at(0, .03, 0).c("lime")
                    p = (-.33 + i * .165, .06, -.18 + j * .17)
                else:
                    f = ico(.048, 1).sc(1, .93, 1).c(c) + cyl(.004, .02, 4).at(0, .04, 0).c("bark" if t == "apples" else "leaf")
                    p = (-.36 + i * .103, .045 + (.045 if (i + j) % 3 == 0 else 0), -.21 + j * .103)
                y = p[1] * math.cos(math.radians(22)) - p[2] * math.sin(math.radians(22))
                z = p[1] * math.sin(math.radians(22)) + p[2] * math.cos(math.radians(22))
                m += f.rx(22).at(p[0], .57 + y, z)
        return m + box(.2, .12, .01).at(.3, .75, -.27).c("black") + text("$2", .07, .004).at(.3, .775, -.262).c("white")
    if k == "bakery_case":
        return box(1.4, .5, .6, .01).c("wood") + (box(1.4, .02, .55).at(0, .5, 0) + box(1.4, .02, .45).at(0, .8, -.05)).c("silver") + box(1.4, .7, .02).at(0, .5, -.29).c("wood_dark") + box(1.45, .05, .5).at(0, 1.2, -.06).c("wood_dark") + box(1.4, .68, .012).rx(-12).at(0, .51, .29).c("glass") + (box(.012, .68, .5).at(.695, .51, -.04)).mx().c("glass") + sum(torus(.05, .024, 12, 6).at(-.55 + i * .13, .545, z).c(("pink", "chocolate", "white", "yellow")[(i + j) % 4]) for i in range(4) for j, z in enumerate((-.12, .05))) + sum(ico(.055, 1).sc(1.5, .7, .8).at(.15 + i * .18, .55, z).c("bread") for i in range(3) for z in (-.12, .03)) + sum((cyl(.09, .07, 14).c(c) + cyl(.091, .015, 14).at(0, .07, 0).c("white") + ico(.018, 1).at(0, .095, 0).c("red")).at(-.45 + i * .3, .82, -.06) for i, c in enumerate(("pink", "chocolate", "yellow", "mint")))
    if k == "deli_scale":
        return box(.3, .1, .28, .015).c("white") + cyl(.13, .015, 18).at(0, .12, -.02).c("silver") + cyl(.02, .03, 8).at(0, .1, -.02).c("gray") + box(.03, .35, .03).at(0, .1, -.15).c("white") + box(.2, .09, .05, .008).at(0, .42, -.15).c("white") + box(.16, .05, .01).at(0, .44, -.122).c("glow_green") + sum(box(.018, .008, .014).at(-.1 + i * .028, .1, .11) for i in range(8)).c("gray") + ico(.05, 1).at(-.03, .185, 0).c("red") + ico(.045, 1).at(.05, .18, -.04).c("red")
    if k == "gumball_machine":
        g = rng(4)
        pts = []
        while len(pts) < 60:
            p = g.uniform(-.13, .13, 3)
            if np.linalg.norm(p) < .135 and p[1] < .05 and np.linalg.norm(p) > .085:
                pts.append(p)
        return cyl(.16, .03, 16).c("red") + cyl(.03, .55, 10).at(0, .03, 0).c("red") + loft([[(x * w, y, z * w) for x, z in ngon(14)] for y, w in ((.55, .1), (.6, .13), (.78, .12), (.82, .09))]).c("red") + box(.06, .05, .03).at(0, .6, .125).c("silver") + cyl(.03, .02, 12).rx(90).at(0, .72, .115).c("gold") + box(.012, .05, .02).at(0, .695, .135).c("silver") + ico(.165, 3).at(0, .96, 0).c("glass") + sum(ico(.024, 1).at(float(p[0]), .96 + float(p[1]), float(p[2])).c(("red", "yellow", "green", "blue", "hotpink", "white", "orange")[i % 7]) for i, p in enumerate(pts)) + dome(.09, 14, 3, .06).at(0, 1.1, 0).c("red") + ico(.02, 1).at(0, 1.17, 0).c("gold")
    if k == "price_tag":
        return flip(extrude([(-.03, 0), (.03, 0), (.03, .08), (.012, .1), (-.012, .1), (-.03, .08)], .003)).c("yellow") + cyl(.005, .004, 8).rx(90).at(0, .085, -.002).c("white") + text("$5", .035, .002).at(0, .025, .002).c("red") + tube([(0, .087, 0), (.01, .13, 0), (-.005, .15, 0), (-.012, .125, 0), (0, .087, 0)], .001, 3).c("white")
    if k in ("sale_sign", "open_sign", "closed_sign"):
        if k == "sale_sign":
            return extrude(star(14, .36, .29), .03).at(0, 1.35, 0).c("red") + text("SALE", .15, .012).at(0, 1.33, .02).c("white") + text("50%", .11, .012).at(0, 1.18, .02).c("yellow") + cyl(.015, 1.05, 8).c("gray") + cyl(.16, .02, 16).c("gray")
        c, w = ("green", "OPEN") if k == "open_sign" else ("red", "CLOSED")
        return box(.4, .2, .012, .002).c("white") + box(.37, .17, .014).at(0, .015, 0).c(c) + text(w, .08 if w == "OPEN" else .065, .006).at(0, .06, .007).c("white") + (rod((.15, .2, 0), (0, .32, 0), .003, 4)).mx().c("wheat") + ico(.01, 0).at(0, .32, 0).c("silver")
    if k == "paper_bag":
        return box(.3, .38, .18).c("sand") + box(.301, .02, .003).at(0, .34, .09).c("wood_light") + cyl(.03, .45, 8).rz(-8).at(.08, .1, 0).c("bread") + cyl(.032, .1, 8).at(-.06, .36, 0).c("white") + ico(.05, 1).at(0, .4, .03).c("red") + sum(cone(.03, .12, 4).rz(q).at(-.1, .37, -.03) for q in (-20, 0, 20)).c("lettuce")
    if k == "shopping_bag":
        return box(.28, .32, .12).c("hotpink") + (tube([(-.06, .31, .055), (-.05, .42, .055), (.05, .42, .055), (.06, .31, .055)], .005, 5)).mz().c("white") + extrude(HEART, .004).sc(.14, .14, 1).at(0, .15, .061).c("white") + box(.24, .06, .1).rz(4).at(0, .3, 0).c("snow")
    if k == "gift_card":
        return box(.086, .002, .054, .0008).c("purple") + box(.012, .001, .054).at(-.018, .002, 0).c("gold") + box(.086, .001, .01).at(0, .002, 0).c("gold") + (torus(.007, .002, 8, 4).sc(1.4, 1, .8).at(-.008, .004, 0) + torus(.007, .002, 8, 4).sc(1.4, 1, .8).at(-.028, .004, 0)).c("gold")
    if k == "receipt":
        return box(.08, .001, .2).c("white") + text("TOTAL", .012, .001).rx(-90).at(0, .0015, .06).c("black") + sum(box(.035, .001, .004).at(-.015, .001, -.07 + i * .015) for i in range(7)).c("gray") + sum(box(.012, .001, .004).at(.025, .001, -.07 + i * .015) for i in range(7)).c("gray") + sum(box(.0015 + .001 * (i % 3), .001, .016).at(-.028 + i * .0045, .001, .083) for i in range(13)).c("black")
    if k == "mannequin":
        return cyl(.2, .02, 18).c("silver") + cyl(.012, .5, 7).at(.08, .02, 0).c("silver") + (loft([[(x * w + .08, y, z * w) for x, z in ngon(9)] for y, w in ((.05, .035), (.45, .055), (.85, .08))])).mx().c("white") + sect([(-.09, .8, 1.35, .3, .38), (.09, .8, 1.33, .28, .34)], .35).c("blue") + cyl(.04, .1, 9).at(0, 1.33, 0).c("white") + ico(.1, 2).sc(.85, 1.2, 1).at(0, 1.55, 0).c("white") + (rod((.2, 1.28, 0), (.27, 1.0, .02), .04, 8).c("blue") + rod((.27, 1.0, .02), (.22, .75, .1), .028, 7).c("white")).mx() + lathe([(.24, .6), (.15, .88)], 14).c("yellow")
    if k == "clothes_rack":
        P = ("red", "yellow", "blue", "white", "green", "hotpink", "black", "orange", "teal")
        return (rod((.7, .05, 0), (.7, 1.5, 0), .018, 7) + rod((.7, .05, -.25), (.7, .05, .25), .018, 7) + (wheel(.03, .02, 9).at(.7, .03, .24)).mz().c("black")).mx().c("chrome") + rod((-.7, 1.5, 0), (.7, 1.5, 0), .018, 7).c("chrome") + sum((extrude([(-.13, 0), (.13, 0), (.13, .45), (.2, .35), (.26, .42), (.14, .6), (-.14, .6), (-.26, .42), (-.2, .35), (-.13, .45)], .03, .006).c(c) + tube([(0, .6, 0), (0, .66, 0), (.02, .69, 0)], .004, 4).c("silver")).ry(82).at(-.52 + i * .13, .82, 0) for i, c in enumerate(P))
    if k == "shoe_wall":
        sh = lambda c: sect([(-.1, 0, .09, .08), (-.02, 0, .09, .085), (.07, 0, .055, .09), (.14, 0, .035, .05)], .3).c(c) + box(.09, .015, .26, .005).at(0, -.012, .015).c("white")
        return box(1.4, 1.6, .05).c("lightgray") + sum(box(1.3, .025, .3).at(0, .2 + i * .42, .15).c("wood_light") + sum(((sh(c).at(.055, 0, 0)).mx()).at(-.45 + j * .45, .24 + i * .42, .15) for j, c in enumerate(cs)) for i, cs in enumerate((("red", "black", "blue"), ("white", "green", "hotpink"), ("orange", "navy", "yellow"))))
    if k == "jewelry_case":
        return box(1.0, .75, .5, .01).c("wood_dark") + box(.94, .02, .44).at(0, .75, 0).c("purple") + box(1.0, .3, .5).at(0, .75, 0).c("glass") + ((rod((.49, .75, .24), (.49, 1.05, .24), .008, 4)).mx().mz() + (rod((-.49, 1.05, .24), (.49, 1.05, .24), .008, 4)).mz() + (rod((.49, 1.05, -.24), (.49, 1.05, .24), .008, 4)).mx()).c("gold") + sum((box(.08, .06, .08).c("black") + torus(.018, .004, 12, 4).rx(90).at(0, .08, 0).c("gold") + ico(.012, 0).at(0, .1, 0).c(c)).at(-.35 + i * .2, .77, .08) for i, c in enumerate(("cyan", "red", "green", "white"))) + cone(.06, .15, 9).at(.33, .77, -.02).c("black") + torus(.04, .008, 12, 4).at(.33, .83, -.02).c("gold") + sum(ico(.012, 1).at(-.3 + math.cos(a) * .07, .78, -.12 + math.sin(a) * .05) for a in np.linspace(0, math.tau, 13)[:-1]).c("white")
    if k == "turnstile":
        o = Obj(box(.25, .95, .8, .04).at(-.35, 0, 0).c("silver") + box(.2, .01, .3).at(-.35, .95, .15).c("black") + box(.1, .012, .1).at(-.35, .952, .2).c("glow_green") + cyl(.06, .08, 12).rz(-90).at(-.24, .75, 0).c("gunmetal"))
        arms = sum(rod((-.18, .75, 0), tuple(float(q) for q in np.array([-.18, .75, 0]) + .55 * d), .018, 7) for d in (np.array([1, 0, 0]), np.array([-.28, -.6, .74]), np.array([-.28, -.6, -.74])))
        return o.node("arms", arms.c("chrome"), (-.18, .75, 0)).anim("turn", {"arms": [(0, Z0), (.4, (-60, 0, 0)), (.8, (-120, 0, 0))]})
    if k == "atm":
        return box(.7, 1.0, .55, .02).c("blue") + box(.7, .8, .35, .02).at(0, 1.0, -.1).c("blue") + box(.72, .2, .4).at(0, 1.75, -.06).c("navy") + text("ATM", .13, .015).at(0, 1.78, .14).c("white") + box(.42, .32, .02).at(0, 1.25, .08).c("black") + box(.36, .26, .02).at(0, 1.28, .088).c("glow_cyan") + box(.6, .05, .25, .01).rx(8).at(0, 1.0, .18).c("silver") + sum(box(.03, .015, .025).at(-.05 + i * .04, 1.052, .12 + j * .035) for i in range(3) for j in range(4)).c("white") + box(.1, .02, .01).at(.22, 1.3, .1).c("glow_green") + box(.3, .04, .02).at(0, .8, .275).c("black") + box(.16, .004, .08).at(0, .815, .31).c("green") + box(.5, .3, .01).at(0, .3, .276).c("navy")
    if k == "teller_window":
        return box(2.0, 1.0, .5, .01).c("wood") + box(2.1, .05, .65).at(0, 1.0, 0).c("marble") + (box(.12, 1.2, .12).at(.95, 1.05, 0)).mx().c("wood_dark") + box(2.1, .25, .2).at(0, 2.2, 0).c("wood_dark") + text("BANK", .16, .015).at(0, 2.24, .1).c("gold") + box(1.8, .95, .02).at(0, 1.25, 0).c("glass") + box(.35, .02, .3).at(0, 1.05, 0).c("silver") + sum(cyl(.02, .024, 8).at(0, -.012, 0).rx(90).at(math.cos(a) * .07, 1.65 + math.sin(a) * .07, 0) for a in np.linspace(0, math.tau, 7)[:-1]).c("gray") + (box(.35, .7, .02).at(.45, .15, .25)).mx().c("wood_dark") + box(.16, .06, .08).at(.4, 1.05, .15).c("green")
    if k == "money_counter":
        return box(.28, .2, .24, .02).c("gray") + box(.18, .1, .12).rx(-25).at(0, .19, -.05).c("charcoal") + box(.16, .07, .02).rx(-25).at(0, .24, -.04).c("green") + box(.1, .04, .01).at(-.06, .14, .122).c("glow_red") + sum(ico(.01, 0).at(.04 + i * .03, .15, .122) for i in range(3)).c("white") + box(.18, .03, .1).at(0, .02, .15).c("charcoal") + box(.16, .04, .07).at(0, .05, .15).c("green") + box(.05, .042, .072).at(0, .05, .15).c("white")
    if k == "money_stack":
        g = rng(2)
        return sum((box(.15, .022, .066).c("green") + box(.04, .023, .067).c("white")).ry(float(g.uniform(-5, 5))).at((i % 3 - 1) * .16, (i // 12) * .023 + .0, ((i // 3) % 4 - 1.5) * .072) for i in range(36)) + sum((box(.15, .022, .066).c("green") + box(.04, .023, .067).c("gold")).ry(q).at(x, .069, z) for q, x, z in ((30, -.06, .02), (-15, .1, -.04), (80, .02, .08)))
    if k == "coin_roll":
        return (cyl(.013, .05, 14).c("sand") + cyl(.012, .052, 14).at(0, -.001, 0).c("silver")).rz(90).at(.025, .013, 0) + sum(cyl(.012, .003, 14).at(x, y, z) for x, y, z in ((-.03, 0, .02), (-.028, .003, .021), (-.032, .006, .019), (.01, 0, .035), (-.045, 0, -.01))).c("silver")
    if k == "piggy_bank":
        return ico(.1, 2).sc(.85, .85, 1.1).at(0, .13, 0).c("pink") + cyl(.04, .03, 10).rx(90).at(0, .13, .1).c("rose") + (ico(.008, 0).at(.014, .135, .132).c("maroon") + ico(.011, 1).at(.04, .17, .085).c("black") + cone(.03, .05, 4).rx(20).at(.045, .2, .05).c("rose") + cyl(.022, .06, 8).at(.045, 0, .055).c("rose") + cyl(.022, .06, 8).at(.045, 0, -.055).c("rose")).mx() + box(.05, .006, .008).ry(90).at(0, .213, -.01).c("black") + torus(.015, .004, 9, 4).rz(90).at(0, .15, -.115).c("rose") + cyl(.018, .003, 12).at(0, -.0015, 0).rx(90).ry(90).at(0, .222, -.01).c("gold")
    if k == "anti_theft_gate":
        return (box(.06, .04, .45).at(.6, 0, 0).c("gray") + tube([(.6, .04, -.2), (.6, 1.4, -.17), (.6, 1.5, -.08), (.6, 1.5, .08), (.6, 1.4, .17), (.6, .04, .2)], .02, 6).c("gray") + box(.012, 1.2, .3).at(.6, .15, 0).c("glass_blue") + box(.05, .05, .1).at(.6, 1.45, 0).c("glow_red")).mx()
    if k == "awning":
        return sum((extrude([(.55, 0), (0, .45), (0, .48), (.55, .03)], .25).ry(-90) + box(.25, .16, .015).at(0, -.13, .54) + cyl(.125, .015, 12).at(0, -.0075, 0).rx(90).at(0, -.13, .54)).at(-1.125 + i * .25, 0, 0).c("red" if i % 2 else "white") for i in range(10)) + (rod((1.2, -.02, .0), (1.2, .02, .53), .015, 5)).mx().c("gray") + box(2.5, .04, .04).at(0, .45, 0).c("gray")
    if k == "sandwich_board":
        f = box(.55, .9, .025).c("wood") + box(.48, .75, .03).at(0, .1, 0).c("black") + (text("TODAY", .07, .006).at(0, .72, .015).c("yellow") + text("SOUP", .1, .006).at(0, .53, .015).c("white") + text("$4", .12, .006).at(0, .35, .015).c("hotpink") + tube([(-.12, .25, .017), (-.06, .2, .017), (.06, .2, .017), (.12, .25, .017)], .005, 4).c("white"))
        return f.rx(-13).at(0, 0, .22) + f.ry(180).rx(13).at(0, 0, -.22) + (rod((.26, .4, .13), (.26, .4, -.13), .005, 4)).mx().c("silver")
    if k == "fitting_room":
        return (box(.05, 2.1, 1.0).at(.5, 0, 0)).mx().c("birch") + box(1.05, 2.1, .05).at(0, 0, -.5).c("birch") + box(1.05, .06, 1.05).at(0, 2.1, 0).c("wood") + box(.5, 1.5, .02).at(-.05, .3, -.47).c("silver") + rod((-.5, 1.95, .48), (.5, 1.95, .48), .015, 6).c("gold") + flip(extrude([(.0 + i * .035, .02 * (i % 2)) for i in range(15)] + [(.0 + i * .035, .02 * (i % 2) - .012) for i in range(14, -1, -1)], 1.7)).rx(-90).at(0, 1.08, .48).c("red") + box(.35, .05, .3).at(.3, .45, -.3).c("wood") + sum(rod((x, 1.6, -.47), (x, 1.62, -.4), .01, 5) for x in (.32, .42)).c("gold")
    if k == "newspaper_rack":
        return box(.45, .75, .4, .02).at(0, .35, 0).c("red") + legs(.42, .36, .36, .04).c("black") + box(.36, .3, .02).at(0, .62, .2).c("glass") + box(.3, .24, .01).at(0, .65, .195).c("lightgray") + text("NEWS", .06, .004).at(0, .82, .2).c("black") + box(.1, .12, .06).at(.12, 1.1, .1).c("silver") + box(.012, .05, .01).at(.12, 1.14, .13).c("black") + box(.2, .03, .03).at(0, .96, .215).c("silver") + text("DAILY", .08, .008).at(0, .45, .2).c("white")
    if k == "flower_stand":
        g = rng(9)
        m = sum(box(1.2, .04, .28).at(0, .25 + i * .22, .28 - i * .26) for i in range(3)).c("wood_light") + (beam((.57, 0, .42), (.57, .72, -.42), .04, .05) + box(.05, .75, .05).at(.57, 0, -.36)).mx().c("wood")
        for i in range(3):
            for j in range(4):
                c = ("red", "yellow", "hotpink", "violet", "white", "orange")[int(g.integers(6))]
                x, y, z = -.44 + j * .29, .29 + i * .22, .28 - i * .26
                m += (cyl(.065, .16, 9, .085).c("gray") + sum(rod((0, .12, 0), (math.cos(a) * .07, .3, math.sin(a) * .07), .005, 3).c("leaf") + ico(.035, 1).at(math.cos(a) * .07, .31, math.sin(a) * .07).c(c) for a in np.linspace(0, math.tau, 6)[:-1]) + rod((0, .12, 0), (0, .33, 0), .005, 3).c("leaf") + ico(.038, 1).at(0, .34, 0).c(c)).at(x, y, z)
        return m
    if k == "lemonade_stand":
        return box(1.4, .85, .5, .008).c("plank") + box(1.5, .05, .6).at(0, .85, 0).c("wood") + (box(.05, 2.0, .05).at(.68, 0, .2)).mx().mz().c("wood") + sum(box(1.5 / 8, .03, .75).rx(8).at(-.656 + i * .1875, 2.0, 0).c("yellow" if i % 2 else "white") for i in range(8)) + box(1.3, .28, .03).at(0, 1.65, .24).c("white") + text("LEMONADE", .13, .01).at(0, 1.73, .256).c("orange") + cyl(.09, .22, 12, .08).at(-.4, .9, 0).c("glass_amber") + torus(.05, .01, 10, 4).rx(90).at(-.5, 1.0, 0).c("glass_amber") + sum(cyl(.032, .1, 9, .038).at(-.1 + i * .1, .9, .05) for i in range(3)).c("white") + sum(ico(.04, 1).sc(1.25, 1, 1).at(.35 + (i % 3) * .08, .93 + (i // 3) * .06, -.03 + (i % 2) * .06) for i in range(6)).c("yellow") + text("25", .16, .01).at(0, .4, .25).c("red")
    raise KeyError(k)


@model("film art craft studio creative", v={n: dict(k=n) for n in ("easel", "canvas_landscape", "palette_paint", "paint_tube", "brush_jar", "pottery_wheel", "clay_vase", "sculpture_bust", "yarn_ball", "knitting", "thread_spool", "button", "needle_thread", "loom", "dress_form", "spinning_wheel", "tripod_camera", "dslr_camera", "film_camera", "clapperboard", "directors_chair", "film_reel", "film_strip", "softbox", "ring_light", "green_screen", "boom_mic", "spray_can", "picture_frame", "polaroid", "origami_crane", "photo_backdrop", "teleprompter", "color_wheel")}, limit=7000)
def studio(k):
    if k in ("easel", "canvas_landscape"):
        cv = box(.7, .55, .025).c("white") + box(.66, .22, .004).at(0, .29, .014).c("sky") + box(.66, .26, .004).at(0, .03, .014).c("grass") + extrude([(-.28, .2), (0, .43), (.12, .32), (.2, .38), (.33, .2)], .005).at(0, .04, .016).c("violet") + cyl(.045, .006, 14).rx(90).at(.2, .46, .014).c("yellow") + extrude([(-.06, .03), (.08, .03), (.01, .24), (-.01, .24)], .006).at(0, 0, .016).c("water")
        if k == "canvas_landscape":
            return cv
        return (beam((.32, 0, .25), (.04, 1.75, 0), .035, .03)).mx().c("wood") + beam((0, 0, -.45), (0, 1.6, -.02), .035, .03).c("wood") + box(.8, .04, .08).at(0, .68, .17).c("wood") + cv.rx(-8).at(0, .72, .16)
    if k == "palette_paint":
        P = [(math.cos(t) * (.17 + .02 * math.sin(3 * t)), math.sin(t) * (.12 + .015 * math.cos(2 * t))) for t in np.linspace(0, math.tau, 21)[:-1]]
        return flip(slab(P, .01)).c("wood_light") + cyl(.02, .011, 12).at(.1, 0, .05).c("wood_dark") + sum(ico(.02, 1).sc(1, .5, 1).at(x, .012, z).c(c) for x, z, c in ((-.12, .02, "red"), (-.1, -.045, "orange"), (-.045, -.08, "yellow"), (.02, -.085, "green"), (.085, -.065, "blue"), (-.06, .06, "white"))) + cyl(.004, .2, 6).rx(90).ry(40).at(-.05, .02, -.05).c("wood_dark")
    if k == "paint_tube":
        return loft([[(x * w, y, z * d) for x, z in ngon(12)] for y, w, d in ((0, .026, .002), (.06, .022, .012), (.1, .018, .018), (.108, .008, .008))]).rx(90).at(0, .018, -.05).c("silver") + pipe(.0225, .019, .035, 12).sc(1, 1, .75).at(0, .045, 0).rx(90).at(0, .016, -.05).c("red") + cyl(.009, .02, 9).rx(90).at(0, .018, .055).c("black")
    if k == "brush_jar":
        return pipe(.045, .041, .1, 14).c("glass") + cyl(.041, .05, 14).at(0, .003, 0).c("glass_blue") + sum((cyl(.004, .16, 6).c("wood") + cyl(.005, .02, 7).at(0, .16, 0).c("silver") + cone(.007, .035, 7).at(0, .18, 0).c(c)).rz(a).ry(b).at(0, .006, 0) for a, b, c in ((-12, 0, "red"), (14, 60, "blue"), (-10, 140, "bark"), (12, 200, "yellow"), (-6, 280, "green")))
    if k == "pottery_wheel":
        o = Obj(box(.8, .5, .6, .03).c("gray") + pipe(.33, .3, .1, 20).at(0, .5, 0).c("blue") + cyl(.3, .02, 20).at(0, .5, 0).c("blue") + box(.1, .03, .2).rx(12).at(.3, .02, .4).c("black"))
        return o.node("wheel", cyl(.2, .02, 22).at(0, .54, 0).c("silver") + lathe([(.07, .56), (.1, .62), (.11, .7), (.07, .78), (.085, .82), (.07, .82), (.055, .78), (.09, .7), (.08, .63), (0, .6)], 16).c("clay") + box(.02, .005, .06).at(.15, .56, 0).c("clay"), Z0).anim("spin", {"wheel": spin((0, 1, 0), .8)})
    if k == "clay_vase":
        return lathe([(.06, 0), (.12, .1), (.13, .2), (.05, .33), (.07, .38), (.055, .38), (.035, .33), (.0, .2)], 16).c("clay") + (torus(.131, .006, 16, 4).at(0, .19, 0) + torus(.128, .006, 16, 4).at(0, .14, 0)).c("white") + (ico(.012, 0).at(0, .165, .131)).rad(12).c("blue")
    if k == "sculpture_bust":
        return box(.3, .9, .3, .01).c("marble") + box(.36, .06, .36, .01).at(0, .9, 0).c("marble") + cyl(.08, .06, 12).at(0, .96, 0).c("white") + sect([(-.09, 1.02, 1.2, .3, .36), (.08, 1.02, 1.18, .26, .3)], .4).c("white") + cyl(.05, .1, 9).at(0, 1.17, 0).c("white") + ico(.11, 2).sc(.85, 1.2, 1).at(0, 1.38, 0).c("white") + cone(.022, .06, 4).rx(10).at(0, 1.35, .1).c("white") + sum(ico(.035, 1).at(math.cos(a) * .085, 1.45 + b, math.sin(a) * .1 - .02) for a in np.linspace(0, math.tau, 9)[:-1] for b in (0, .04)).c("snow")
    if k == "yarn_ball":
        return ico(.06, 2).at(0, .06, 0).c("hotpink") + sum(torus(.061, .004, 20, 4).rx(a).rz(b).at(0, .06, 0) for a, b in ((0, 0), (15, 8), (-15, 5), (80, 30), (95, 40), (65, 30), (40, 80), (55, 90), (30, 75))).c("pink") + tube(curve([(.05, .01, .03), (.12, .004, .06), (.16, .004, .0), (.22, .004, .03)], 1), .004, 5).c("hotpink")
    if k == "knitting":
        return studio("yarn_ball") + (rod((.02, .13, .1), (-.2, .02, .16), .005, 6) + ico(.01, 0).at(-.2, .02, .16) + rod((-.16, .14, .1), (.06, .02, .17), .005, 6) + ico(.01, 0).at(.06, .02, .17)).c("wood_light") + sum(box(.15, .012, .03).at(-.08, .004 + (i % 2) * .003, .2 + i * .028) for i in range(6)).c("hotpink")
    if k == "thread_spool":
        return (cyl(.018, .005, 14) + cyl(.018, .005, 14).at(0, .045, 0) + cyl(.008, .05, 10)).c("wood_light") + cyl(.014, .04, 14).at(0, .005, 0).c("red") + sum(torus(.0142, .001, 14, 3).at(0, .009 + i * .005, 0) for i in range(8)).c("red_dark")
    if k == "button":
        return pipe(.013, .01, .004, 16).c("blue") + cyl(.011, .0025, 16).c("blue") + (cyl(.0018, .003, 7).at(.003, 0, .003)).mx().mz().c("navy")
    if k == "needle_thread":
        return rod((-.03, .002, 0), (.03, .002, 0), .0009, 5).c("silver") + torus(.0025, .0006, 8, 3).sc(1.6, 1, .8).at(.032, .002, 0).c("silver") + tube(curve([(.032, .001, 0), (.05, .001, .02), (.03, .001, .04), (0, .001, .03), (-.02, .001, .05)], 2), .0007, 4).c("red")
    if k == "loom":
        return (box(.05, 1.2, .05).at(.5, 0, -.2) + box(.05, .8, .05).at(.5, 0, .3) + box(.05, .05, .55).at(.5, .72, .05) + box(.05, .05, .55).at(.5, .15, .05)).mx().c("wood") + (rod((-.5, 1.15, -.2), (.5, 1.15, -.2), .03, 8) + rod((-.5, .75, .3), (.5, .75, .3), .035, 8) + rod((-.5, .2, -.2), (.5, .2, -.2), .03, 8)).c("wood_dark") + sum(rod((-.38 + i * .04, .78, .3), (-.38 + i * .04, 1.15, -.2), .002, 3) for i in range(20)).c("white") + sum(beam((-.4, .775 + i * .02, .29 - i * .027), (.4, .775 + i * .02, .29 - i * .027), .03, .02).c(("red", "yellow", "blue", "cream")[i % 4]) for i in range(8)) + box(.9, .06, .02).at(0, .98, .02).c("wood_light") + box(1.0, .05, .25).at(0, .45, .75).c("wood") + (box(.05, .45, .2).at(.45, 0, .75)).mx().c("wood")
    if k == "dress_form":
        return (rod((0, .12, 0), (.22, .0, 0), .015, 5)).rad(3).c("wood_dark") + cyl(.018, .8, 8).at(0, .1, 0).c("wood_dark") + loft([[(x * w, y, z * w * .75) for x, z in ngon(12)] for y, w in ((.82, .15), (.95, .17), (1.1, .12), (1.25, .15), (1.38, .16), (1.45, .06), (1.52, .05))]).c("sand") + ico(.03, 1).at(0, 1.54, 0).c("wood_dark") + rod((0, .85, .127), (0, 1.38, .118), .003, 3).c("red") + tube([(math.cos(a) * .125, 1.1, math.sin(a) * .095) for a in np.linspace(0, math.tau, 15)], .006, 4).c("yellow")
    if k == "spinning_wheel":
        sp = sum(rod((0, .75, 0), (0, .75 + math.sin(a) * .35, math.cos(a) * .35), .01, 5) for a in np.linspace(0, math.tau, 9)[:-1])
        return Obj(box(.14, .05, .9).rx(10).at(0, .32, .1).c("wood") + (rod((.05, .32, -.25), (.14, 0, -.35), .018, 6) + rod((.05, .32, .4), (.14, 0, .5), .018, 6)).mx().c("wood_dark") + (rod((.06, .38, -.05), (.05, .8, 0), .016, 6)).mx().c("wood_dark") + cyl(.018, .35, 7).at(0, .25, .5).c("wood_dark") + cyl(.03, .12, 9).at(0, .55, .5).c("cream") + tube([(0, .6, .5), (0, .95, .22), (0, 1.09, .05)], .003, 4).c("cream")).node("wheel", torus(.36, .022, 26, 6).rz(90).at(0, .75, 0).c("wood") + sp.c("wood") + cyl(.04, .1, 10).at(0, -.05, 0).rz(90).at(0, .75, 0).c("wood_dark"), (0, .75, 0)).anim("spin", {"wheel": spin((1, 0, 0), 1.5)})
    if k in ("dslr_camera", "tripod_camera"):
        c = box(.14, .09, .06, .012).c("black") + box(.05, .03, .05, .006).at(0, .09, 0).c("black") + cyl(.036, .08, 16).rx(90).at(0, .045, .03).c("charcoal") + (torus(.036, .004, 16, 4).rx(90).at(0, .045, .06) + torus(.036, .004, 16, 4).rx(90).at(0, .045, .09)).c("gray") + cyl(.03, .003, 16).rx(90).at(0, .045, .109).c("glass_blue") + cyl(.01, .008, 9).at(-.052, .09, .01).c("red") + cyl(.013, .01, 10).at(.05, .09, -.005).c("gray") + box(.1, .06, .004).at(0, .015, -.032).c("glow_blue")
        return c if k == "dslr_camera" else c.at(0, 1.38, 0) + cyl(.02, .5, 8).at(0, .88, 0).c("gray") + (rod((0, .95, 0), (.0, .0, .45), .016, 6)).rad(3).c("black") + (rod((0, .55, 0), (0, .5, .2), .008, 5)).rad(3).c("gray") + cyl(.04, .04, 10).at(0, 1.34, 0).c("gray") + rod((0, 1.35, -.02), (.05, 1.25, -.25), .01, 6).c("black")
    if k == "film_camera":
        return Obj(box(.18, .28, .45, .02).at(0, 1.2, 0).c("black") + cyl(.05, .16, 14, .06).rx(90).at(0, 1.33, .22).c("charcoal") + box(.22, .16, .02).at(0, 1.25, .4).c("black") + cyl(.045, .004, 14).rx(90).at(0, 1.33, .385).c("glass_blue") + rod((-.12, 1.4, .1), (-.12, 1.4, -.25), .025, 8).c("gray") + (rod((0, 1.05, 0), (.0, .0, .5), .022, 6)).rad(3).c("gunmetal") + cyl(.07, .16, 10).at(0, 1.04, 0).c("gunmetal")).node("reel_a", cyl(.14, .06, 18).at(0, -.03, 0).rz(90).at(0, 1.6, .1).c("gray") + (cyl(.03, .064, 8).at(0, -.032, .08)).rad(4).rz(90).at(0, 1.6, .1).c("black"), (0, 1.6, .1)).node("reel_b", cyl(.14, .06, 18).at(0, -.03, 0).rz(90).at(0, 1.6, -.17).c("gray") + (cyl(.03, .064, 8).at(0, -.032, .08)).rad(4).rz(90).at(0, 1.6, -.17).c("black"), (0, 1.6, -.17)).anim("roll", {"reel_a": spin((1, 0, 0), 2), "reel_b": spin((1, 0, 0), 2)})
    if k == "clapperboard":
        st = lambda: sum(extrude([(-.13 + i * .06, 0), (-.1 + i * .06, 0), (-.08 + i * .06, .035), (-.11 + i * .06, .035)], .014).c("white") for i in range(4))
        return Obj(box(.3, .2, .012).c("black") + box(.3, .035, .013).at(0, .2, 0).c("black") + st().at(0, .2, 0) + (text("SCENE", .02, .003).at(-.08, .16, .006) + text("TAKE 1", .02, .003).at(.07, .16, .006) + box(.27, .003, .003).at(0, .14, .007) + box(.27, .003, .003).at(0, .08, .007) + text("ACTION", .035, .003).at(0, .092, .006)).c("white")).node("clap", (box(.3, .035, .013).c("black") + st()).at(0, .237, 0).at(.145, -.237, 0).rz(-14).at(-.145, .237, 0), (-.145, .237, 0)).anim("clap", {"clap": [(0, Z0), (.12, (0, 0, 14)), (.4, (0, 0, 14)), (.8, Z0)]})
    if k == "directors_chair":
        return (beam((.28, .02, .22), (-.28, .55, .22), .03, .03) + beam((-.28, .02, .22), (.28, .55, .22), .03, .03)).mz().c("wood") + (box(.04, .03, .55).at(.28, 0, 0) + box(.04, .03, .55).at(.28, .55, 0) + box(.05, .03, .5).at(.29, .78, 0) + rod((.28, .55, .2), (.28, .78, .2), .015, 5) + box(.035, .55, .035).at(.28, .57, -.24)).mx().c("wood") + box(.56, .015, .44).at(0, .56, 0).c("black") + box(.6, .2, .015).at(0, .9, -.24).c("black") + text("DIRECTOR", .06, .004).ry(180).at(0, .97, -.25).c("white") + text("DIRECTOR", .06, .004).at(0, .97, -.232).c("white")
    if k == "film_reel":
        a = cyl(.045, .03, 12)
        ring = pipe(.18, .15, .006, 24) + pipe(.06, .01, .006, 14) + sum(box(.03, .006, .11).at(0, 0, .105).ry(q) for q in range(0, 360, 60))
        return ring.c("silver") + ring.at(0, .03, 0).c("silver") + a.c("silver") + cyl(.14, .022, 24).at(0, .007, 0).c("black") + box(.03, .001, .12).at(.22, .0, .06).c("black")
    if k == "film_strip":
        P = [(math.sin(t * 1.1) * .05, t * .12) for t in np.linspace(-2, 2, 17)]
        m = flip(extrude([(z, y + .055) for y, z in P] + [(z, y + .053) for y, z in P[::-1]], .07)).ry(-90).c("black")
        for i in range(5):
            z = -.19 + i * .095
            y = math.sin(z / .12 * 1.1) * .05 + .0555
            s = -math.degrees(math.atan(math.cos(z / .12 * 1.1) * .05 * 1.1 / .12))
            m += (box(.044, .002, .065).c(("sky", "orange", "pink", "mint", "yellow")[i]) + sum((box(.006, .002, .01).at(.03, 0, -.03 + j * .02)).mx() for j in range(4)).c("white")).rx(s).at(0, y, z)
        return m.ry(90)
    if k == "softbox":
        return (rod((0, .5, 0), (0, 0, .4), .014, 6)).rad(3).c("black") + cyl(.016, 1.4, 8).at(0, .4, 0).c("gray") + (loft([[(-.08, 0, -.08), (.08, 0, -.08), (.08, 0, .08), (-.08, 0, .08)], [(-.3, .3, -.3), (.3, .3, -.3), (.3, .3, .3), (-.3, .3, .3)]]).c("black") + box(.56, .01, .56).at(0, .3, 0).c("glow_white") + cyl(.07, .15, 12).at(0, -.13, 0).c("charcoal")).rx(105).at(0, 1.85, .0)
    if k == "ring_light":
        return (rod((0, .35, 0), (0, 0, .3), .012, 6)).rad(3).c("black") + cyl(.013, 1.15, 8).at(0, .25, 0).c("black") + torus(.22, .03, 26, 6).sc(1, .7, 1).rx(90).at(0, 1.62, 0).c("glow_white") + torus(.22, .032, 26, 6).sc(1, .6, 1).rx(90).at(0, 1.62, -.012).c("white") + box(.08, .15, .01).at(0, 1.545, .0).c("black") + box(.07, .13, .004).at(0, 1.555, .006).c("glow_blue")
    if k in ("green_screen", "photo_backdrop"):
        c = "lime" if k == "green_screen" else "lavender"
        P = [(-.02, 2.1), (-.02, .3), (.05, .1), (.25, .01), (1.4, .01)]
        return sweep([(0, y, z) for z, y in P], [(-1.1, 0), (1.1, 0), (1.1, .008), (-1.1, .008)], ups=[(0, 0, 1), (0, 0, 1), (0, .7, .7), (0, 1, .2), (0, 1, 0)]).c(c) + (cyl(.018, 2.15, 7).at(1.2, 0, -.05) + (rod((1.2, .4, -.05), (1.2, .02, .25), .014, 5) + rod((1.2, .4, -.05), (1.2, .02, -.35), .014, 5) + rod((1.2, .4, -.05), (1.5, .02, -.05), .014, 5))).mx().c("black") + rod((-1.25, 2.13, -.05), (1.25, 2.13, -.05), .03, 8).c("gray")
    if k == "boom_mic":
        return rod((0, 1.0, -1.2), (0, 1.9, 1.0), .013, 7).c("black") + rod((0, 1.0, -1.2), (0, 1.12, -.9), .02, 7).c("rubber") + cyl(.055, .3, 12).rx(90).at(0, 1.75, .9).c("gray") + ico(.055, 1).at(0, 1.75, 1.2).c("gray") + ico(.055, 1).at(0, 1.75, .9).c("gray") + tube([(0, 1.9, 1.0), (0, 1.85, 1.05)], .012, 5).c("silver") + (rod((0, .8, -.3), (0, 0, .15), .016, 5)).at(0, 0, .3).rad(3).at(0, 0, -.4).c("black") + cyl(.018, .55, 7).at(0, .8, -.4).c("gray")
    if k == "spray_can":
        return cyl(.033, .15, 14).c("purple") + cyl(.034, .03, 14).at(0, .05, 0).c("white") + dome(.033, 14, 3, .015).at(0, .15, 0).c("silver") + cyl(.01, .015, 9).at(0, .163, 0).c("white") + box(.004, .004, .004).at(0, .17, .01).c("black") + torus(.033, .002, 14, 4).at(0, .15, 0).c("silver")
    if k == "picture_frame":
        return (box(.5, .05, .03, .008) + box(.5, .05, .03, .008).at(0, .55, 0) + (box(.05, .6, .03, .008).at(.225, 0, 0)).mx()).c("gold") + box(.42, .52, .01).at(0, .04, 0).c("cream") + box(.34, .42, .012).at(0, .09, 0).c("teal") + ico(.07, 2).sc(.85, 1.15, .1).at(0, .36, .008).c("skin2") + ico(.12, 2).sc(1.1, 1, .06).at(0, .17, .007).c("red_dark") + ico(.075, 2).sc(1, .6, .1).at(0, .425, .009).c("hair_black")
    if k == "polaroid":
        return box(.088, .002, .107).c("white") + box(.076, .001, .076).at(0, .002, -.01).c("sky") + box(.076, .001, .025).at(0, .0025, .0155).c("grass") + cyl(.008, .001, 10).at(.02, .003, -.03).c("yellow") + box(.012, .001, .02).at(-.015, .003, .01).c("red") + cyl(.006, .001, 8).at(-.015, .003, -.005).c("skin2")
    if k == "origami_crane":
        return convex([(0, .05, .05), (.025, .06, 0), (-.025, .06, 0), (0, .05, -.05), (0, .02, 0)]).c("red") + (convex([(0, .055, .03), (0, .055, -.03), (.12, .1, -.01), (.12, .098, -.012)])).mx().c("red") + convex([(0, .045, .04), (.004, .05, .05), (-.004, .05, .05), (0, .12, .1), (0, .115, .1)]).c("red_dark") + convex([(0, .12, .1), (.003, .118, .1), (-.003, .118, .1), (0, .1, .13)]).c("red_dark") + convex([(0, .045, -.04), (.004, .05, -.05), (-.004, .05, -.05), (0, .12, -.12), (0, .118, -.12)]).c("red_dark")
    if k == "teleprompter":
        return (rod((0, .5, 0), (0, 0, .4), .014, 6)).rad(3).c("black") + cyl(.016, .85, 8).at(0, .4, 0).c("gray") + box(.4, .03, .3).at(0, 1.2, .1).c("black") + box(.36, .008, .26).at(0, 1.23, .1).c("glow_blue") + box(.42, .36, .012).rx(-40).at(0, 1.25, .22).c("glass") + box(.3, .3, .25).at(0, 1.2, -.18).c("black")
    P = ("red", "orange", "yellow", "lime", "green", "teal", "cyan", "blue", "purple", "violet", "hotpink", "rose")
    return Obj(cyl(.2, .01, 24).c("white")).node("disc", sum(flip(slab([(0, 0)] + arc2(.19, i * 30 + 1, i * 30 + 29, 4), .006)).at(0, .01, 0).c(c) for i, c in enumerate(P)) + cyl(.03, .02, 12).at(0, .008, 0).c("black"), Z0).anim("spin", {"disc": spin((0, 1, 0), 2)})


@model("cleaning laundry barber post police fire service", v={n: dict(k=n) for n in ("mop", "mop_bucket", "dustpan", "vacuum", "spray_bottle", "sponge", "feather_duster", "wet_floor_sign", "laundry_basket", "clothes_iron", "ironing_board", "trash_bag", "squeegee", "detergent", "cleaning_cart", "clothesline", "barber_pole", "barber_chair", "hair_dryer", "comb", "razor", "hairbrush", "lipstick", "perfume", "nail_polish", "mirror_vanity", "post_box", "parcel", "parcel_stack", "mail_bag", "postage_stamp", "fire_hose", "fire_axe", "fire_helmet_stand", "smoke_detector", "fire_alarm", "handcuffs", "police_badge", "radar_gun", "baton", "traffic_wand", "evidence_marker", "evidence_bag", "crime_tape", "fingerprint_card", "jail_door", "interrogation_table", "mugshot_board")}, limit=7000)
def service(k):
    if k == "mop":
        return cyl(.012, 1.3, 7).at(0, .12, 0).c("wood_light") + box(.2, .05, .05, .01).at(0, .09, 0).c("blue") + sum(tube([(x, .1, z * .3), (x * 1.25, .04, z), (x * 1.4, .01, z * 1.8)], [.012, .013, .008], 5) for x in np.linspace(-.09, .09, 7) for z in (-.05, .05)).c("white")
    if k == "mop_bucket":
        return flip(loft([[(x * w, y, z * w * .75) for x, z in rrect(2, 2, .4)] for y, w in ((.06, .18), (.36, .22), (.36, .2), (.08, .165))])).c("yellow") + box(.34, .01, .25).at(0, .26, 0).c("water") + (wheel(.03, .025, 9).at(.15, .03, .11)).mx().mz().c("black") + box(.2, .16, .12, .01).at(0, .32, -.1).c("yellow") + sum(box(.19, .015, .125).at(0, .35 + i * .035, -.1) for i in range(4)).c("orange") + rod((.1, .45, -.1), (.16, .75, -.12), .01, 6).c("black") + text("!", .1, .006).at(0, .14, .155).c("red")
    if k == "dustpan":
        return flip(loft([[(-.12, 0, .12), (.12, 0, .12), (.12, .006, .12), (-.12, .006, .12)], [(-.11, 0, -.08), (.11, 0, -.08), (.11, .006, -.08), (-.11, .006, -.08)]])).c("green") + (box(.008, .05, .2).at(.115, 0, .02)).mx().c("green") + box(.23, .07, .008).at(0, 0, -.08).c("green") + box(.035, .02, .15, .006).rx(12).at(0, .045, -.15).c("green") + box(.18, .03, .04).at(0, .03, .22).c("wood_light") + box(.17, .035, .035).at(0, 0, .22).c("straw") + cyl(.012, .14, 7).rz(-90).at(.09, .045, .22).c("wood_light")
    if k == "vacuum":
        return box(.3, .08, .25, .02).at(0, .01, .1).c("red") + box(.26, .02, .02).at(0, .035, .23).c("glow_white") + (cyl(.09, .5, 12).at(0, .08, 0).c("red") + cyl(.07, .25, 12).at(0, .18, .035).c("glass_blue") + cyl(.015, .5, 7).at(0, .55, -.02).c("silver") + tube([(0, 1.05, -.02), (0, 1.12, -.02), (0, 1.12, .1), (0, 1.02, .08)], .015, 6).c("black") + tube(curve([(0, .15, -.09), (.1, .3, -.12), (.08, .7, -.06), (0, .95, -.04)], 1), .012, 6).c("black")).rx(-15).at(0, .02, .02) + (wheel(.05, .03).at(.15, .05, -.02)).mx().c("black")
    if k == "spray_bottle":
        return loft([[(x * w, y, z * w * .65) for x, z in ngon(12)] for y, w in ((0, .045), (.11, .045), (.15, .018), (.165, .018))]).c("glass_blue") + cyl(.04, .07, 12).sc(1, 1, .65).at(0, .004, 0).c("cyan") + cyl(.02, .02, 10).at(0, .165, 0).c("white") + box(.025, .035, .09, .006).at(0, .185, .015).c("red") + box(.01, .05, .012).rx(-15).at(0, .14, .045).c("red") + cyl(.008, .012, 8).rx(90).at(0, .203, .058).c("white")
    if k == "sponge":
        return box(.11, .025, .07, .004).c("yellow") + box(.112, .008, .072, .002).at(0, .025, 0).c("green") + sum(ico(.005, 0).at(-.045 + i * .013, .012, .035).c("amber") for i in range(8)) + sum(ico(r, 1).at(x, .035 + r * .5, z).c("snow") for x, z, r in ((.02, 0, .014), (-.01, .01, .018), (.035, .015, .01), (-.03, -.012, .012)))
    if k == "feather_duster":
        return cyl(.01, .28, 7).c("wood_dark") + sum(cone(.03, .16, 4).rx(q).ry(a).at(0, .28 + h, 0) for q, h, n in ((75, .0, 9), (50, .04, 9), (25, .08, 7)) for a in np.linspace(0, 360, n + 1)[:-1]).c("hotpink") + cone(.03, .16, 5).at(0, .36, 0).c("pink")
    if k == "wet_floor_sign":
        f = flip(extrude([(-.15, 0), (.15, 0), (.1, .62), (-.1, .62)], .015)).c("yellow") + extrude([(-.085, 0), (.085, 0), (0, .15)], .006).at(0, .36, .009).c("black") + text("!", .09, .004).at(0, .375, .012).c("yellow") + text("WET", .07, .005).at(0, .22, .008).c("black") + text("FLOOR", .055, .005).at(0, .13, .008).c("black")
        return f.rx(-14).at(0, 0, .15) + f.ry(180).rx(14).at(0, 0, -.15) + box(.12, .04, .04, .01).at(0, .59, 0).c("yellow")
    if k == "laundry_basket":
        return flip(loft([[(x * w, y, z * w * .7) for x, z in rrect(2, 2, .4)] for y, w in ((0, .22), (.28, .29), (.28, .275), (.02, .21))])).c("sky") + sum(box(.025, .14, .004).rx(-10).at(-.18 + i * .06, .07, .178) for i in range(7)).c("white") + sum(ico(.1, 1).sc(1.1, .6, .8).at(x, .27, z).c(c) for x, z, c in ((-.12, .03, "red"), (.08, -.05, "white"), (.12, .07, "navy"), (-.03, -.08, "yellow"), (0, .06, "white")))
    if k == "clothes_iron":
        return flip(slab([(-.05, .1), (.05, .1), (.055, 0), (.0, -.13), (-.055, 0)][::-1], .015)).c("silver") + flip(slab([(-.045, .095), (.045, .095), (.05, 0), (.0, -.11), (-.05, 0)][::-1], .04)).at(0, .015, 0).c("teal") + tube([(0, .05, .07), (0, .11, .05), (0, .115, -.06), (0, .06, -.085)], .014, 7).c("white") + cyl(.015, .012, 10).at(0, .054, .02).c("red") + tube(curve([(0, .11, -.07), (0, .16, -.12), (.08, .08, -.16), (.14, .01, -.12)], 1), .005, 5).c("black")
    if k == "ironing_board":
        return flip(slab([(-.17, .6), (.17, .6), (.18, -.2), (.08, -.62), (-.08, -.62), (-.18, -.2)][::-1], .03)).at(0, .85, 0).c("sky") + (beam((.14, .0, .45), (.05, .85, -.4), .025, .025) + beam((.14, 0, -.45), (.05, .85, .4), .025, .025)).mx().c("silver") + (rod((-.15, .02, .45), (.15, .02, .45), .013, 6)).mz().c("silver") + service("clothes_iron").ry(180).at(0, .88, -.35)
    if k == "trash_bag":
        return ico(.24, 2).sc(1, .95, 1).jit(.018, 5).at(0, .22, 0).c("black") + lathe([(.09, .4), (.03, .46), (.07, .53), (0, .5)], 9).c("black") + torus(.035, .01, 9, 4).at(0, .46, 0).c("yellow")
    if k == "squeegee":
        return cyl(.014, .2, 8).c("orange") + cyl(.008, .06, 6).at(0, .2, 0).c("silver") + box(.3, .025, .02, .004).at(0, .25, 0).c("silver") + box(.3, .025, .005).at(0, .272, 0).c("black")
    if k == "detergent":
        return box(.18, .2, .08, .02).c("orange") + box(.14, .05, .075, .02).at(-.02, .19, 0).c("orange") + cyl(.028, .04, 12).at(.05, .2, 0).c("blue") + tube([(-.07, .2, 0), (-.085, .24, 0), (-.02, .26, 0), (.0, .21, 0)], .013, 6).c("orange") + box(.13, .11, .082).at(0, .05, 0).c("white") + extrude(star(9, .04, .028), .084).at(0, .105, 0).c("blue")
    if k == "cleaning_cart":
        return box(.5, .04, .9, .01).at(0, .12, 0).c("gray") + (wheel(.06, .03).at(.2, .06, .38)).mx().mz().c("black") + (cyl(.015, .85, 7).at(.22, .15, .1)).mx().c("silver") + (cyl(.015, .85, 7).at(.22, .15, -.4)).mx().c("silver") + (box(.48, .03, .54).at(0, .5, -.15) + box(.48, .03, .54).at(0, .85, -.15)).c("gray") + box(.4, .55, .02).at(0, .45, .42).c("gray") + box(.38, .7, .3, .06).at(0, .25, .27).c("yellow") + torus(.17, .02, 12, 5).sc(1.1, 1, .85).at(0, .95, .27).c("gray") + service("spray_bottle").at(-.12, .53, -.2) + service("spray_bottle").at(0, .53, -.2) + service("detergent").sc(.8).at(.12, .88, -.2) + (cyl(.05, .1, 10).at(-.12, .88, -.2) + cyl(.05, .1, 10).at(-.12, .88, -.05)).c("white") + service("mop").rx(-8).at(-.3, .1, -.2) + sum(box(.15, .03, .15).at(.1, .53 + i * .03, -.2).c(c) for i, c in enumerate(("white", "sky", "white")))
    if k == "clothesline":
        sh = lambda c: extrude([(-.13, 0), (.13, 0), (.13, .3), (.2, .24), (.25, .3), (.14, .42), (-.14, .42), (-.25, .3), (-.2, .24), (-.13, .3)], .012).c(c)
        return (cyl(.035, 1.8, 8).at(1.5, 0, 0) + rod((1.5, 1.75, -.3), (1.5, 1.75, .3), .025, 6)).mx().c("wood") + tube([(-1.5, 1.75, 0), (-.7, 1.69, 0), (0, 1.67, 0), (.7, 1.69, 0), (1.5, 1.75, 0)], .006, 4).c("white") + sh("red").at(-.95, 1.29, 0) + sh("sky").at(-.35, 1.27, 0) + box(.5, .7, .008).at(.35, .98, 0).c("white") + extrude([(-.1, 0), (-.02, 0), (0, .3), (.02, 0), (.1, 0), (.12, .4), (-.12, .4)], .012).at(.95, 1.31, 0).c("navy") + sum(box(.012, .05, .02).at(x, y, 0) for x, y in ((-1.05, 1.7), (-.85, 1.69), (-.45, 1.67), (-.25, 1.66), (.13, 1.66), (.57, 1.67), (.88, 1.7), (1.02, 1.7))).c("wood_light")
    if k == "barber_pole":
        hel = lambda c, o: tube([(math.cos(t) * .066, .2 + t / (math.tau * 1.5) * .5, math.sin(t) * .066) for t in np.linspace(0, math.tau * 1.5, 31)], .012, 5).ry(o).c(c)
        return Obj(cyl(.08, .06, 16).at(0, .13, 0).c("chrome") + cyl(.08, .06, 16).at(0, .7, 0).c("chrome") + ico(.07, 2).at(0, .1, 0).c("chrome") + ico(.075, 2).at(0, .81, 0).c("glow_white") + box(.06, .7, .02).at(0, .1, -.11).c("chrome") + (box(.04, .04, .06).at(0, .14, -.08) + box(.04, .04, .06).at(0, .71, -.08)).c("chrome")).node("stripes", cyl(.065, .52, 16).at(0, .19, 0).c("white") + hel("red", 0) + hel("blue", 180), Z0).anim("spin", {"stripes": spin((0, 1, 0), 3)})
    if k == "barber_chair":
        return cyl(.3, .05, 18).c("chrome") + cyl(.08, .35, 12).at(0, .05, 0).c("chrome") + box(.55, .14, .5, .04).at(0, .42, .02).c("red") + box(.52, .55, .12, .04).rx(-10).at(0, .55, -.25).c("red") + box(.28, .16, .1, .04).rx(-10).at(0, 1.12, -.36).c("red") + (tube([(.3, .5, -.15), (.3, .72, -.2), (.3, .74, .2), (.3, .5, .22)], .022, 6).c("chrome") + box(.07, .04, .4, .015).at(.3, .74, 0).c("red")).mx() + box(.4, .03, .22, .01).rx(20).at(0, .14, .5).c("chrome") + (rod((.12, .42, .25), (.15, .17, .45), .014, 6)).mx().c("chrome") + rod((.05, .25, -.05), (.3, .35, -.2), .012, 6).c("chrome")
    if k == "hair_dryer":
        return box(.035, .13, .04, .012).rx(8).at(0, 0, -.01).c("hotpink") + ico(.05, 2).at(0, .16, -.02).c("hotpink") + cyl(.04, .1, 14, .032).rx(90).at(0, .16, .0).c("hotpink") + cyl(.034, .03, 14).rx(90).at(0, .16, .1).c("black") + cyl(.03, .01, 12).rx(-90).at(0, .16, -.063).c("gray") + box(.015, .03, .008).at(0, .07, .02).c("white") + tube(curve([(0, .0, -.01), (0, -.04, -.02), (.06, -.06, -.06), (.12, -.05, -.02)], 1), .005, 5).c("black")
    if k == "comb":
        return box(.17, .006, .012, .002).at(0, 0, -.012).c("black") + sum(box(.002, .004, .026).at(-.075 + i * .005, .001, .005) for i in range(31)).c("black")
    if k == "razor":
        return cyl(.006, .11, 8, .008).rx(90).at(0, .01, -.09).c("blue") + box(.042, .008, .014, .002).at(0, .012, .028).c("white") + sum(box(.038, .002, .002).at(0, .006, .022 + i * .004) for i in range(3)).c("silver")
    if k == "hairbrush":
        return box(.055, .014, .1, .006).at(0, .02, .05).c("purple") + cyl(.009, .11, 8, .012).rx(-90).at(0, .027, .0).c("purple") + sum(cyl(.0012, .02, 4).at(-.018 + i * .009, .001, .01 + j * .011) for i in range(5) for j in range(8)).c("black")
    if k == "lipstick":
        return cyl(.011, .03, 12).c("black") + cyl(.0095, .015, 12).at(0, .03, 0).c("gold") + extrude([(-.0075, 0), (.0075, 0), (.0075, .012), (-.0075, .024)], .015, .003).at(0, .045, 0).c("red") + cyl(.0115, .04, 12).rz(90).at(.045, .0115, .02).c("black")
    if k == "perfume":
        return box(.06, .06, .03, .008).c("glass_purple") + box(.05, .035, .022, .004).at(0, .004, 0).c("pink") + cyl(.009, .012, 10).at(0, .06, 0).c("gold") + ico(.018, 1).at(0, .086, 0).c("gold")
    if k == "nail_polish":
        return cyl(.012, .03, 10).c("hotpink") + cyl(.007, .004, 9).at(0, .03, 0).c("glass") + cyl(.007, .035, 9, .005).at(0, .034, 0).c("black")
    if k == "mirror_vanity":
        return box(1.1, .04, .45, .008).at(0, .74, 0).c("white") + legs(1.0, .4, .74, .05).c("white") + box(.9, .12, .4).at(0, .62, 0).c("white") + (ico(.015, 1).at(.22, .68, .205)).mx().c("gold") + box(.8, .75, .04, .01).at(0, .8, -.18).c("white") + box(.64, .6, .01).at(0, .88, -.157).c("silver") + (ico(.03, 1).at(.36, .88, -.14).rep(4, 0, .19, 0)).mx().c("glow_yellow") + ico(.03, 1).cen(4, .19).at(0, 1.52, -.14).c("glow_yellow") + service("lipstick").at(-.3, .78, 0) + service("perfume").at(.3, .78, 0) + service("nail_polish").at(.2, .78, .08) + service("hairbrush").ry(70).at(-.05, .78, .08)
    if k == "post_box":
        return cyl(.24, .12, 18).c("black") + cyl(.21, 1.1, 18).at(0, .12, 0).c("red") + cyl(.25, .06, 18).at(0, 1.22, 0).c("red") + dome(.24, 18, 3, .1).at(0, 1.28, 0).c("red") + box(.24, .04, .03).at(0, 1.05, .195).c("black") + box(.16, .2, .02).at(0, .75, .205).c("white") + text("POST", .055, .006).at(0, .92, .21).c("white") + sum(box(.11, .008, .004).at(0, .78 + i * .025, .216) for i in range(6)).c("gray") + box(.28, .5, .015).at(0, .2, .2).c("red_dark")
    if k == "parcel":
        return box(.36, .24, .28, .003).c("wood_light") + box(.06, .242, .282).c("sand") + box(.1, .003, .07).at(.11, .24, .06).c("white") + sum(box(.07, .001, .005).at(.11, .243, .045 + i * .014) for i in range(3)).c("gray") + box(.07, .07, .003).at(-.11, .13, .14).c("red") + text("UP", .035, .003).at(-.11, .148, .142).c("white")
    if k == "parcel_stack":
        return service("parcel").sc(1.3).ry(4) + service("parcel").ry(-14).at(.05, .312, 0) + service("parcel").sc(.7).ry(24).at(-.02, .552, .02) + service("parcel").sc(.8).ry(60).at(.42, 0, .08)
    if k == "mail_bag":
        return ico(.2, 2).sc(1, .95, .6).at(0, .19, 0).c("leather") + box(.36, .16, .05, .02).at(0, .22, .1).c("leather_dark") + box(.05, .05, .02).at(0, .2, .13).c("gold") + tube(curve([(-.18, .28, 0), (-.16, .55, 0), (.16, .55, 0), (.18, .28, 0)], 1), .015, 5).c("leather_dark") + sum(box(.14, .1, .004).rz(q).at(x, .32, z).c(c) for q, x, z, c in ((8, -.05, .02, "white"), (-12, .06, 0, "cream"), (3, 0, -.03, "sky")))
    if k == "postage_stamp":
        return box(.024, .0006, .03).c("white") + sum((cyl(.0014, .0006, 6).at(-.012 + i * .004, 0, .015)).mz() for i in range(7)).c("white") + sum((cyl(.0014, .0006, 6).at(.012, 0, -.012 + i * .004)).mx() for i in range(7)).c("white") + box(.02, .0004, .026).at(0, .0006, 0).c("red") + ico(.005, 1).sc(1, .15, 1.2).at(0, .0011, -.001).c("white") + box(.012, .0004, .005).at(0, .0009, .0085).c("white")
    if k == "fire_hose":
        return pipe(.3, .06, .08, 24).at(0, -.04, 0).rx(90).at(0, .3, 0).c("wheat") + sum(torus(r, .008, 24, 3).rx(90).at(0, .3, .041) for r in (.12, .18, .24, .29)).c("sand") + tube([(.29, .3, 0), (.32, .1, .02), (.4, .05, .1), (.5, .05, .12)], .035, 8).c("wheat") + cyl(.04, .1, 10, .022).rz(-90).at(.5, .05, .12).c("gold") + cyl(.06, .1, 10).at(0, -.05, 0).rx(90).at(0, .3, 0).c("red")
    if k == "fire_axe":
        return tube(curve([(0, -.35, .02), (0, -.3, 0), (0, .1, .0), (0, .5, 0)], 1), .017, 6).c("wood_light") + extrude([(-.03, .4), (.05, .38), (.14, .33), (.15, .53), (.05, .47), (-.03, .46), (-.13, .42)], .03, .008).ry(-90).c("red") + extrude([(.12, .34), (.16, .32), (.17, .54), (.12, .515)], .014, .005).ry(-90).c("silver") + box(.036, .08, .04, .006).at(0, -.33, .01).c("yellow")
    if k == "fire_helmet_stand":
        return cyl(.12, .02, 14).c("wood_dark") + cyl(.015, .2, 7).at(0, .02, 0).c("wood_dark") + dome(.15, 16, 4, .15).at(0, .22, 0).c("red") + flip(slab([(math.cos(t) * .19, -.03 + math.sin(t) * (.2 if math.sin(t) > 0 else .28)) for t in np.linspace(0, math.tau, 21)[:-1]], .015)).ry(180).at(0, .21, 0).c("red") + box(.025, .025, .28, .008).at(0, .35, 0).c("red_dark") + extrude([(-.05, 0), (.05, 0), (.05, .08), (0, .12), (-.05, .08)], .012).rx(-14).at(0, .25, .155).c("gold") + text("7", .06, .004).rx(-14).at(0, .27, .16).c("black")
    if k == "smoke_detector":
        return cyl(.065, .025, 18).c("white") + cyl(.05, .015, 18, .045).at(0, .025, 0).c("snow") + sum(box(.012, .012, .004).at(0, .026, .049).ry(q) for q in range(0, 360, 30)).c("gray") + ico(.005, 0).at(.03, .04, 0).c("glow_red")
    if k == "fire_alarm":
        return Obj(box(.12, .16, .04, .008).c("red") + text("FIRE", .028, .004).at(0, .12, .02).c("white") + box(.08, .09, .006).at(0, .02, .02).c("white")).node("handle", box(.07, .03, .012, .003).at(0, .07, .026).c("red") + box(.014, .035, .01).at(0, .04, .026).c("red"), (0, .1, .026)).anim("pull", {"handle": [(0, Z0), (.2, (-55, 0, 0))]})
    if k == "handcuffs":
        return (torus(.035, .006, 18, 5).at(.055, .006, 0) + box(.018, .012, .03, .003).at(.02, 0, 0)).mx().c("silver") + (torus(.006, .002, 8, 4).at(.007, .006, 0)).mx().c("steel") + ico(.003, 0).at(.02, .012, .008).c("black")
    if k == "police_badge":
        return extrude([(0, 0), (.03, .015), (.04, .045), (.035, .075), (.045, .085), (.02, .09), (0, .105), (-.02, .09), (-.045, .085), (-.035, .075), (-.04, .045), (-.03, .015)], .008, .002).c("gold") + cyl(.02, .004, 16).rx(90).at(0, .05, .004).c("blue") + extrude(star(5, .014, .006), .004).at(0, .05, .009).c("gold") + box(.05, .008, .003).at(0, .078, .005).c("blue")
    if k == "radar_gun":
        return box(.035, .13, .045, .01).rx(-10).c("black") + cyl(.045, .12, 14, .05).rx(90).at(0, .16, .0).c("gray") + cyl(.046, .01, 14).rx(90).at(0, .16, .115).c("black") + box(.07, .07, .06, .01).at(0, .125, -.03).c("gray") + box(.05, .035, .004).at(0, .145, -.062).c("glow_red") + text("88", .022, .002).ry(180).at(0, .152, -.064).c("black") + box(.01, .025, .012).at(0, .09, .03).c("red")
    if k == "baton":
        return cyl(.016, .15, 9).c("rubber") + sum(torus(.0165, .002, 9, 3).at(0, .015 + i * .02, 0) for i in range(6)).c("black") + cyl(.02, .01, 9).at(0, .15, 0).c("black") + cyl(.012, .4, 9, .014).at(0, .16, 0).c("black") + rod((0, .13, 0), (0, .13, .1), .013, 7).c("black")
    if k == "traffic_wand":
        return cyl(.018, .16, 10).c("black") + cyl(.024, .02, 10).at(0, .16, 0).c("black") + cyl(.02, .3, 12, .017).at(0, .18, 0).c("glow_orange") + dome(.017, 12, 3).at(0, .48, 0).c("glow_orange") + box(.01, .02, .008).at(0, .1, .017).c("red")
    if k == "evidence_marker":
        return extrude([(-.07, 0), (.07, 0), (0, .15)], .1).ry(90).c("yellow") + (text("7", .07, .004).rx(-25).at(0, .025, .063)).c("black") + (text("7", .07, .004).rx(-25).at(0, .025, .063)).ry(180).c("black")
    if k == "evidence_bag":
        return box(.2, .26, .012, .004).c("glass") + box(.2, .05, .014).at(0, .22, 0).c("red") + box(.16, .06, .015).at(0, .15, 0).c("white") + text("EVIDENCE", .02, .004).at(0, .18, .006).c("red") + sum(box(.12, .003, .016).at(0, .158 + i * .008, 0) for i in range(2)).c("gray") + tube([(-.05, .05, 0), (-.02, .06, 0), (-.02, .09, 0), (-.05, .1, 0)], .005, 5).c("gold") + rod((-.05, .06, 0), (.06, .08, 0), .005, 5).c("gold")
    if k == "crime_tape":
        return (cyl(.04, 1.0, 8).at(1.2, 0, 0) + cyl(.15, .04, 12).at(1.2, 0, 0)).mx().c("gunmetal") + (box(2.4, .08, .006).at(0, .85, 0) + beam((-1.2, .7, .01), (1.2, .55, .01), .006, .08)).c("yellow") + (text("DO NOT CROSS", .05, .003).at(0, .865, .003) + text("POLICE LINE", .05, .003).rz(-3.6).at(0, .605, .014)).c("black")
    if k == "fingerprint_card":
        w = lambda x, z: sum(torus(.004 + i * .0035, .0007, 12, 3).sc(.8, 1, 1.15).at(x, .0025, z) for i in range(4)).c("black")
        return box(.2, .002, .13).c("white") + sum(w(-.076 + i * .038, z) for i in range(5) for z in (-.028, .022)) + box(.18, .001, .001).at(0, .002, -.003).c("gray") + box(.18, .001, .008).at(0, .002, -.054).c("blue")
    if k == "jail_door":
        bars = sum(cyl(.018, 2.1, 7).at(-.4 + i * .16, .05, 0) for i in range(6)).c("gunmetal")
        fr = (box(1.0, .06, .06) + box(1.0, .06, .06).at(0, 1.05, 0) + box(1.0, .06, .06).at(0, 2.1, 0) + (box(.06, 2.16, .06).at(.47, 0, 0)).mx()).c("gray")
        return Obj((box(.1, 2.4, .12).at(.57, 0, 0)).mx().c("gray") + box(1.24, .12, .12).at(0, 2.3, 0).c("gray")).node("door", bars + fr + box(.14, .22, .09, .01).at(.38, .95, 0).c("steel") + cyl(.015, .01, 8).rx(90).at(.38, 1.05, .043).c("black"), Z0).anim("open", {"door": [(0, Z0, Z0), (1.2, Z0, (-.95, 0, .1))]})
    if k == "interrogation_table":
        ch = box(.42, .04, .42).at(0, .45, 0).c("gray") + box(.42, .4, .03).at(0, .55, -.2).c("gray") + legs(.4, .4, .45, .03).c("gunmetal")
        return box(1.3, .04, .7).at(0, .74, 0).c("steel") + legs(1.25, .65, .74, .05).c("gunmetal") + ch.at(0, 0, -.7) + ch.ry(180).at(0, 0, .7) + torus(.04, .008, 12, 4).rx(90).at(.35, .8, 0).c("silver") + desk_item("folder").ry(20).at(-.2, .78, .1) + cyl(.035, .09, 10).at(.2, .78, .2).c("white") + rod((0, 2.6, 0), (0, 2.1, 0), .008, 5).c("black") + lathe([(.05, 2.12), (.2, 1.98), (.19, 1.98), (.04, 2.1)], 16).c("gunmetal") + ico(.05, 1).at(0, 2.0, 0).c("glow_yellow") + box(.12, .05, .08, .008).at(-.45, .78, -.15).c("black")
    return box(1.4, 1.9, .03).c("white") + sum(box(1.4, .012, .004).at(0, .3 + i * .2, .017) for i in range(8)).c("black") + sum(text(str(3 + i // 2) + ("" if i % 2 == 0 else ".5"), .06, .004).at(-.58, .32 + i * .2, .017) for i in range(8)).c("black") + box(.36, .22, .015).at(0, .95, .12).c("black") + text("1234", .08, .005).at(0, 1.02, .128).c("white") + rod((0, 1.05, .02), (0, 1.05, .12), .008, 5).c("gray")
