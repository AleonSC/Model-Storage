"""Fruit, vegetables, meals, fast food, bakery, sweets, drinks and shop groceries at real size. For cooking, survival, farming, shop and restaurant games."""
from font import text
from kit import *

stemc = lambda h=.02, r=.004, c="wood_dark": tube([(0, 0, 0), (.003, h * .6, 0), (.008, h, 0)], [r, r * .8, r], 4).c(c)
leafc = lambda L=.05, w=.02, c="leaf": extrude([(0, 0), (L * .5, w), (L, 0), (L * .5, -w)], .002).c(c)


def body(rows, n=10, c="red"):
    return lathe([(r, y) for r, y in rows], n).c(c)


@model("food fruit healthy", v={n: dict(k=i) for i, n in enumerate(("apple", "apple_green", "banana", "bananas", "orange", "lemon", "lime", "pear", "peach", "cherries", "grapes", "strawberry", "watermelon", "watermelon_slice", "pineapple", "coconut", "coconut_half", "kiwi", "mango", "avocado", "blueberries", "raspberry", "plum", "dragonfruit", "orange_slice", "apple_core", "melon", "fig"))}, limit=2000)
def fruit(k):
    ap = [(0, .008), (.02, 0), (.035, .015), (.041, .04), (.034, .065), (.018, .073), (0, .062)]
    if k in (0, 1):
        return body(ap, 10, "red" if k == 0 else "lime") + stemc().at(0, .062, 0) + leafc(.03, .01).rz(20).at(.004, .075, 0)
    ban = tube([(-.075, .03, 0), (-.07, .02, 0), (-.04, .004, 0), (0, 0, 0), (.04, .008, 0), (.068, .028, 0), (.08, .045, 0)], [.004, .012, .017, .018, .017, .011, .005], 6).at(0, .018, 0)
    if k == 2:
        return ban.c("yellow").cif("wood_dark", lambda x, y, z: x > .071)
    if k == 3:
        b = tube([(0, 0, 0), (0, -.02, .035), (0, -.065, .055), (0, -.115, .05), (0, -.15, .03)], [.007, .015, .018, .016, .004], 6).c("yellow")
        return sum(b.ry(a) for a in (-50, -25, 0, 25, 50)) + cyl(.012, .03, 6).at(0, -.005, 0).c("wood")
    if k == 4:
        return ico(.038, 1).at(0, .036, 0).c("orange") + cyl(.005, .004, 5).at(0, .07, 0).c("leaf")
    if k in (5, 6):
        return tube([(-.045, 0, 0), (-.035, 0, 0), (-.018, 0, 0), (.018, 0, 0), (.035, 0, 0), (.046, 0, 0)], [.004, .013, .027, .027, .013, .005], 8).at(0, .027, 0).c("yellow" if k == 5 else "green")
    if k == 7:
        return body([(0, .004), (.022, 0), (.037, .02), (.036, .042), (.02, .072), (.013, .09), (0, .094)], 10, "lime") + stemc().at(0, .092, 0)
    if k == 8:
        return ico(.036, 1).sc(1, .95, 1).at(0, .034, 0).c("salmon").cif("red", lambda x, y, z: x > .012) + stemc(.01).at(0, .066, 0) + leafc(.035, .011).rz(15).at(.003, .07, 0)
    if k == 9:
        return (ico(.013, 1).at(.018, .013, 0) + ico(.013, 1).at(-.018, .013, .006)).c("red_dark") + tube([(.018, .025, 0), (.01, .06, 0), (0, .08, 0)], .0015, 3).c("leaf") + tube([(-.018, .025, .006), (-.008, .06, 0), (0, .08, 0)], .0015, 3).c("leaf") + leafc(.035, .011).rz(-15).at(0, .08, 0)
    if k == 10:
        g = Mesh()
        for r, (y, n, R) in enumerate(((.11, 7, .032), (.09, 7, .034), (.07, 6, .028), (.05, 5, .021), (.032, 3, .012), (.016, 1, 0))):
            g += sum(ico(.0135, 0).at(math.sin(math.tau * (i + r / 2) / n) * R, y, math.cos(math.tau * (i + r / 2) / n) * R) for i in range(n))
        return g.c("grape") + ico(.02, 0).at(0, .1, 0).c("grape") + stemc(.035, .003, "wood").at(0, .115, 0) + leafc(.045, .02).rz(10).at(0, .13, 0)
    if k == 11:
        b = body([(0, 0), (.008, .004), (.018, .022), (.02, .034), (.012, .042), (0, .042)], 9, "red")
        return b + b.stud(ico(.0014, 0), 28, 2, lambda x, y, z: y < .036).c("wheat") + (leafc(.018, .006)).rz(-12).rad(6).at(0, .043, 0)
    if k == 12:
        return ico(.14, 2).sc(1, .92, 1.15).at(0, .128, 0).c("green").cif("lime", lambda x, y, z: math.sin(math.atan2(y - .128, x) * 8) > .35)
    if k == 13:
        w = lambda r, d: extrude(arc2(r, 180, 360, 12), d)
        return w(.13, .022).at(0, .13, 0).c("green") + w(.122, .0222).at(0, .13, 0).c("white") + w(.113, .0226).at(0, .13, 0).c("red") + sum(ico(.004, 0).sc(.7, 1.3, 1).at(math.sin(a) * r, .13 - math.cos(a) * r, .0115).mz() for a, r in ((-.9, .08), (-.4, .09), (0, .07), (.45, .09), (.95, .08), (-.5, .045), (.5, .045))).c("black")
    if k == 14:
        b = tube([(0, y, 0) for y in (0, .02, .07, .12, .155, .165)], [.03, .055, .063, .058, .04, .02], 9)
        return b.c("amber") + b.stud(cone(.007, .012, 4).at(0, -.002, 0), 60, 3).c("wood") + sum((extrude([(-.012, 0), (.012, 0), (.008, .06), (0, .1), (-.008, .06)], .003).rx(q).ry(i * 60 + q).at(0, .155, 0)).c("leaf_dark" if q > 20 else "leaf") for q in (40, 14) for i in range(6))
    if k == 15:
        return ico(.06, 2).at(0, .057, 0).jit(.002, 1).c("wood_dark") + sum(ico(.007, 0).at(math.sin(a) * .015, .113, math.cos(a) * .015) for a in (0, 2.1, 4.2)).c("black")
    if k == 16:
        return lathe([(0, 0), (.03, .004), (.055, .03), (.06, .058), (.056, .058), (.05, .058), (.044, .03), (.02, .014), (0, .012)], 14).c("wood_dark").cif("white", lambda x, y, z: math.hypot(x, z) < .052 and y > .012) + cyl(.043, .004, 14).at(0, .04, 0).c("ice")
    if k == 17:
        return ico(.028, 1).sc(1, .9, 1.25).at(0, .025, 0).c("wood") + (cyl(.027, .012, 12).c("wood") + cyl(.025, .0125, 12).c("lime") + cyl(.007, .013, 8).c("cream") + (box(.002, .0132, .004).at(0, 0, .013)).rad(10).c("black")).rx(65).at(.06, .01, 0)
    if k == 18:
        return ico(.042, 1).sc(.85, .85, 1.25).at(0, .034, 0).c("orange").cif("green", lambda x, y, z: x < -.012).cif("red", lambda x, y, z: x > .018) + stemc(.008).rx(90).at(0, .04, .05)
    if k == 19:
        h = lathe([(0, 0), (.03, 0), (.036, .012)], 12)
        p = [(math.sin(a) * .033 * (1 - .28 * math.cos(a)), math.cos(a) * .05) for a in np.linspace(0, math.tau, 17)[:-1]]
        half = extrude(p, .03, .01).c("moss") + extrude([(x * .88, y * .88) for x, y in p], .0305).at(0, 0, .0006).c("lime") + extrude([(x * .7, y * .7) for x, y in p], .031).at(0, 0, .001).c("yellow")
        return (half.rx(-90) + ico(.015, 1).at(0, .014, .013).c("wood")).at(-.04, .015, 0) + ico(.034, 1).sc(1, .95, 1.4).at(.045, .032, 0).c("leaf_dark")
    if k == 20:
        return sum((ico(.008, 1) + cyl(.0035, .002, 5).at(0, .007, 0)).at(math.sin(i * 2.4) * .006 * i ** .7, .008 + (.011 if i < 3 else 0), math.cos(i * 2.4) * .006 * i ** .7) for i in range(12)).c("blue_dark")
    if k == 21:
        return sum(ico(.0045, 0).at(math.sin(i * 2.4) * r, y, math.cos(i * 2.4) * r) for i, (r, y) in enumerate([(.011 * math.sin(.4 + t * 2.4), .028 * t + .003) for t in np.linspace(0, 1, 34)])).c("hotpink") + ico(.011, 0).at(0, .015, 0).c("hotpink") + leafc(.014, .004).rad(5).at(0, .031, 0)
    if k == 22:
        return ico(.028, 1).sc(.95, 1.05, 1).at(0, .028, 0).c("purple") + stemc(.012).at(0, .055, 0)
    if k == 23:
        b = ico(.045, 1).sc(1, 1.25, 1).at(0, .055, 0).c("hotpink")
        return b + b.stud(cone(.01, .028, 3).at(0, -.003, 0), 16, 3).c("lime")
    if k == 24:
        return cyl(.036, .008, 16).c("orange") + cyl(.033, .0085, 16).c("white") + sum(extrude([(-.0045, .004), (.0045, .004), (.011, .029), (-.011, .029)], .009).rx(90).ry(i * 45).at(0, .0046, 0) for i in range(8)).c("amber")
    if k == 25:
        return body([(0, .01), (.02, 0), (.032, .012), (.03, .02), (.012, .03), (.012, .045), (.028, .056), (.03, .064), (.016, .07), (0, .062)], 9, "red").cif("cream", lambda x, y, z: .02 < y < .054) + stemc().at(0, .062, 0) + ico(.004, 0).at(.0, .037, .012).c("wood_dark")
    if k == 26:
        return ico(.085, 2).at(0, .083, 0).c("wheat").cif("sand", lambda x, y, z: math.sin(math.atan2(x, z) * 9) > .6) + cyl(.006, .012, 6).at(0, .165, 0).c("leaf")
    return body([(0, 0), (.02, .004), (.028, .02), (.018, .042), (.006, .056), (0, .058)], 9, "purple") + (cyl(.026, .01, 10).c("purple") + cyl(.023, .0105, 10).c("cream") + cyl(.017, .011, 10).c("rose")).at(.055, 0, .01)


@model("food vegetable healthy farm", v={n: dict(k=i) for i, n in enumerate(("carrot", "potato", "tomato", "onion", "garlic", "corn", "cucumber", "eggplant", "broccoli", "cauliflower", "lettuce", "cabbage", "pepper_red", "pepper_green", "pepper_yellow", "chili", "pumpkin", "radish", "beet", "turnip", "leek", "celery", "peas", "mushroom", "asparagus", "sweet_potato", "ginger", "zucchini"))}, limit=2000)
def veg(k):
    if k == 0:
        return tube([(0, 0, 0), (0, .03, 0), (0, .1, 0), (0, .15, 0), (0, .158, 0)], [.001, .008, .016, .019, .01], 8).c("carrot") + sum(tube([(0, .155, 0), (math.sin(a) * .015, .2, math.cos(a) * .015), (math.sin(a) * .035, .24, math.cos(a) * .035)], [.003, .008, .002], 4) for a in (0, 1.3, 2.5, 3.8, 5)).c("leaf")
    if k in (1, 25):
        return ico(.038, 1).sc(1.35 if k == 1 else 1.9, .85, 1).jit(.003, 3).at(0, .032, 0).c("sand" if k == 1 else "clay")
    if k == 2:
        return body([(0, .008), (.02, 0), (.036, .015), (.038, .032), (.028, .05), (.01, .054), (0, .05)], 10, "tomato") + leafc(.022, .005).rad(5).at(0, .054, 0) + stemc(.01, .003, "leaf").at(0, .052, 0)
    if k == 3:
        return body([(0, .004), (.01, 0), (.034, .018), (.036, .034), (.02, .056), (.006, .066), (.004, .085), (0, .086)], 10, "clay").cif("wheat", lambda x, y, z: int(math.atan2(x, z) * 3.2) % 2 == 0)
    if k == 4:
        return sum(ico(.014, 1).sc(.9, 1.35, 1).at(0, .018, .012) .ry(a) for a in range(0, 360, 60)).c("white") + tube([(0, .02, 0), (0, .045, 0), (0, .065, 0)], [.018, .008, .004], 7).c("cream")
    if k == 5:
        b = tube([(0, y, 0) for y in (.01, .05, .12, .17, .19)], [.018, .024, .022, .012, .002], 10)
        return b.c("yolk") + b.stud(box(.007, .004, .007), 110, 4, lambda x, y, z: .03 < y).c("yellow") + sum(extrude([(-.012, 0), (.012, 0), (.022, .06), (0, .13), (-.022, .06)], .003).rx(14).ry(a).at(math.sin(math.radians(a)) * .016, 0, math.cos(math.radians(a)) * .016) for a in (0, 120, 240)).c("leaf")
    if k in (6, 27):
        return tube([(-.1, .005, 0), (-.09, 0, 0), (0, 0, .005), (.09, 0, 0), (.1, .003, 0)], [.006, .017, .021, .017, .006], 9).at(0, .02, 0).c("green" if k == 6 else "leaf_dark").cif("leaf_dark" if k == 6 else "leaf", lambda x, y, z: math.sin(math.atan2(y - .02, z) * 5) > .3) + cyl(.006, .015, 6).rz(-90).at(.098, .022, 0).c("lime")
    if k == 7:
        return tube([(0, .03, .0), (0, .035, .02), (0, .035, .07), (0, .03, .12), (0, .028, .135)], [.004, .032, .034, .022, .012], 10).rx(0).c("purple") + cone(.02, .02, 6).rx(90).at(0, .029, .128).c("leaf") + cyl(.005, .03, 5).rx(90).at(0, .029, .14).c("leaf")
    if k in (8, 9):
        h = "leaf_dark" if k == 8 else "white"
        return tube([(0, 0, 0), (0, .05, 0)], [.018, .015], 7).c("lime") + sum(rod((0, .035, 0), (math.sin(a) * .035, .068, math.cos(a) * .035), .009, 5) for a in np.linspace(0, math.tau, 7)[:-1]).c("lime") + sum(ico(r, 1).jit(.003, i).at(x, y, z) for i, (x, y, z, r) in enumerate([(0, .1, 0, .034)] + [(math.sin(a) * .04, .08, math.cos(a) * .04, .025) for a in np.linspace(0, math.tau, 7)[:-1]])).c(h) + (sum(extrude([(-.02, 0), (.02, 0), (.028, .05), (0, .075), (-.028, .05)], .003).rx(38).ry(a).at(math.sin(math.radians(a)) * .018, .01, math.cos(math.radians(a)) * .018) for a in range(0, 360, 60)).c("leaf") if k == 9 else Mesh())
    if k in (10, 11):
        lf = lambda s, t, c: sum(loft([[(-.02 * s, 0, 0), (.02 * s, 0, 0), (.02 * s, 0, .004), (-.02 * s, 0, .004)], [(-.05 * s, .05 * s, .03 * s), (.05 * s, .05 * s, .03 * s), (.05 * s, .05 * s, .034 * s), (-.05 * s, .05 * s, .034 * s)], [(-.03 * s, .09 * s, t * s), (.03 * s, .09 * s, t * s), (.03 * s, .09 * s, (t + .004) * s), (-.03 * s, .09 * s, (t + .004) * s)]]).ry(a + s * 40).at(math.sin(math.radians(a + s * 40)) * .03 * s, 0, math.cos(math.radians(a + s * 40)) * .03 * s).c(c) for a in range(0, 360, 60))
        if k == 10:
            return lf(1.15, .045, "leaf") + lf(.85, .03, "lettuce") + ico(.04, 1).at(0, .05, 0).jit(.004, 1).c("lime")
        return ico(.075, 1).sc(1, .88, 1).at(0, .068, 0).c("lettuce") + lf(1.35, .012, "leaf")
    if k in (12, 13, 14):
        c = ("red", "green", "yellow")[k - 12]
        return sum(ico(.024, 1).sc(1, 1.7, 1).at(math.sin(a) * .016, .042, math.cos(a) * .016) for a in (0, math.pi / 2, math.pi, math.pi * 1.5)).c(c) + tube([(0, .07, 0), (.002, .09, 0), (.012, .102, 0)], [.009, .006, .007], 6).c("leaf")
    if k == 15:
        return tube([(-.05, .002, 0), (-.03, 0, .008), (0, .002, .01), (.03, .003, .004), (.04, .003, 0)], [.001, .006, .009, .009, .005], 7).at(0, .009, 0).c("red") + tube([(.038, .012, 0), (.05, .014, 0), (.062, .02, 0)], [.007, .003, .003], 5).c("leaf")
    if k == 16:
        return sum(ico(.075, 1).sc(.62, .92, 1).at(0, .07, .055).ry(a) for a in range(0, 360, 45)).c("pumpkin") + ico(.09, 1).at(0, .07, 0).c("pumpkin") + tube([(0, .13, 0), (.005, .165, 0), (.03, .185, 0)], [.016, .011, .012], 6).c("moss") + leafc(.07, .03).rz(15).at(.0, .14, .02)
    if k in (17, 18, 19):
        c, r = {17: ("hotpink", .02), 18: ("maroon", .036), 19: ("violet", .045)}[k]
        return body([(0, -.05 * r / .03), (r * .12, -.02 * r / .03), (r * .8, r * .35), (r, r), (r * .75, r * 1.65), (r * .2, r * 1.9), (0, r * 1.9)], 10, c).cif("white", lambda x, y, z: k != 18 and y < r * .75) + sum(tube([(0, r * 1.8, 0), (math.sin(a) * r * .4, r * 3, math.cos(a) * r * .4), (math.sin(a) * r * .9, r * 4.4, math.cos(a) * r * .9)], [.003, .005, .002], 4) + extrude([(0, 0), (.4 * r, .8 * r), (0, 1.6 * r), (-.4 * r, .8 * r)], .002).ry(math.degrees(a)).at(math.sin(a) * r * .6, r * 3.2, math.cos(a) * r * .6) for a in (0, 1.6, 3.1, 4.7)).c("leaf")
    if k == 20:
        return tube([(0, 0, 0), (0, .1, 0), (0, .17, 0)], [.016, .014, .015], 9).c("white").cif("lime", lambda x, y, z: y > .1) + sum(extrude([(-.012, 0), (.012, 0), (.01, .1), (0, .14)], .003).rx(q).ry(a).at(0, .165, 0) for a, q in ((0, 14), (180, 18), (90, 8), (270, 10))).c("leaf_dark")
    if k == 21:
        return sum(tube([(math.sin(a) * .012, 0, math.cos(a) * .012), (math.sin(a) * .016, .16, math.cos(a) * .016), (math.sin(a) * .03, .22, math.cos(a) * .03)], [.012, .009, .005], 6).c("lettuce") + ico(.018, 0).at(math.sin(a) * .032, .235, math.cos(a) * .032).c("leaf") for a in (0, 1.2, 2.5, 3.8, 5.0))
    if k == 22:
        return tube([(-.05, .004, 0), (-.03, 0, 0), (.03, 0, 0), (.05, .004, 0)], [.002, .012, .012, .002], 6).sc(1, .6, 1).at(0, .008, 0).c("leaf") + ico(.0085, 1).cen(5, .015).at(0, .013, .002).c("lime") + tube([(.048, .012, 0), (.062, .018, 0)], [.002, .002], 4).c("leaf")
    if k == 23:
        return tube([(0, 0, 0), (0, .03, 0)], [.011, .01], 8).c("cream") + dome(.03, 11, 3, .024).at(0, .025, 0).c("wood_light") + cyl(.028, .003, 11).at(0, .023, 0).c("wood")
    if k == 24:
        a = tube([(0, 0, 0), (0, .13, 0), (0, .16, 0), (0, .185, 0)], [.006, .006, .009, .001], 6).c("lime").cif("leaf_dark", lambda x, y, z: y > .14)
        return sum(a.rz(q).at(x, 0, z) for x, z, q in ((0, 0, 0), (.012, .003, -2), (-.012, .002, 2), (.006, -.011, -1), (-.006, -.011, 1), (.006, .012, 0))) + pipe(.024, .02, .015, 9).at(0, .06, 0).c("red")
    return (tube([(-.05, 0, 0), (-.02, .003, 0), (.02, 0, .005), (.05, .003, .0)], [.012, .019, .017, .01], 7) + tube([(0, 0, 0), (.005, .005, .035)], [.014, .011], 6) + tube([(-.02, 0, 0), (-.03, .015, -.03)], [.013, .009], 6)).at(0, .018, 0).c("sand")


@model("food meat protein cooked raw", v={n: dict(k=i) for i, n in enumerate(("steak", "steak_raw", "drumstick", "roast_chicken", "bacon", "sausage", "ham", "ribs", "meat_bone", "fish_whole", "fish_fillet", "shrimp", "egg", "egg_fried", "egg_boiled", "eggs_carton", "cheese", "cheese_wheel", "cheese_slice", "butter", "milk_carton", "milk_bottle", "yogurt", "tofu", "turkey_roast", "kebab"))}, limit=2500)
def protein(k):
    st = [(-.07, -.03), (-.03, -.052), (.03, -.045), (.075, -.02), (.07, .025), (.02, .05), (-.05, .045), (-.08, .01)]
    if k in (0, 1):
        a, b = ("meat_cooked", "wood_dark") if k == 0 else ("meat", "white")
        m = extrude(st, .025, .006).rx(90).at(0, .0125, 0).c("cream" if k else "wood") + extrude([(x * .9, y * .88) for x, y in st], .0256, .006).rx(90).at(0, .0128, 0).c(a)
        return m + (box(.11, .002, .005).cen(4, 0, 0, .022).ry(25).at(0, .0255, 0).c(b) if k == 0 else (tube([(-.05, .026, -.01), (-.01, .027, .015), (.04, .026, .0)], .003, 4) + tube([(0, .026, .012), (.02, .026, .035)], .002, 4)).c(b))
    if k == 2:
        return tube([(0, 0, -.06), (0, .003, -.045), (0, .003, -.01), (0, 0, .03), (0, 0, .045)], [.012, .032, .035, .018, .009], 9).at(0, .035, 0).c("crust") + rod((0, .035, .035), (0, .035, .085), .007, 6).c("bone") + (ico(.01, 0).at(.007, .035, .088)).mx().c("bone")
    if k in (3, 24):
        s = 1 if k == 3 else 1.5
        m = ico(.075, 2).sc(1, .8, 1.2).at(0, .075, 0).c("crust") + (ico(.035, 1).sc(.9, .9, 1.6).rx(-20).at(.055, .06, .06) + ico(.025, 1).sc(.7, .8, 1.8).ry(20).at(.075, .075, -.03)).mx().c("crust") + (rod((.052, .075, .1), (.045, .09, .135), .006, 5) + ico(.009, 0).at(.044, .092, .138)).mx().c("bone")
        return m.sc(s) + cyl(.15 * s, .008, 18).c("white") + sum((ico(.018, 0).c("tomato") if i % 3 == 0 else extrude([(0, 0), (.025, .012), (.05, 0), (.025, -.012)], .004).rx(80).c("lettuce")).ry(-i * 40).at(math.sin(i * .7) * .12 * s, .012, math.cos(i * .7) * .12 * s) for i in range(9))
    if k == 4:
        s = lambda c, w, x: loft([[(x - w, .004 + .006 * math.sin(i * 1.4), -.08 + i * .016), (x + w, .004 + .006 * math.sin(i * 1.4), -.08 + i * .016), (x + w, .007 + .006 * math.sin(i * 1.4), -.08 + i * .016), (x - w, .007 + .006 * math.sin(i * 1.4), -.08 + i * .016)] for i in range(11)]).c(c)
        one = s("meat_cooked", .014, 0) + s("cream", .003, .005).at(0, .0005, 0) + s("cream", .002, -.008).at(0, .0005, 0)
        return one.at(-.017, .004, 0) + one.ry(8).at(.02, .006, .005)
    if k == 5:
        return tube([(-.06, .012, 0), (-.05, .004, 0), (0, 0, 0), (.05, .004, 0), (.06, .012, 0)], [.004, .015, .016, .015, .004], 8).at(0, .016, 0).c("clay") + (box(.004, .004, .02).ry(25).cen(3, .03).at(0, .029, 0)).c("wood_dark")
    if k == 6:
        return tube([(-.13, 0, 0), (-.11, 0, 0), (-.04, 0, 0), (.06, 0, 0), (.1, 0, 0)], [.06, .085, .09, .05, .02], 11).at(0, .09, 0).c("rose") + cyl(.06, .004, 11).rz(90).at(-.128, .09, 0).c("pink") + cyl(.014, .006, 7).rz(90).at(-.13, .09, 0).c("bone") + rod((.09, .09, 0), (.17, .09, 0), .013, 7).c("bone") + ico(.02, 0).at(.17, .098, 0).c("bone") + ico(.02, 0).at(.17, .08, 0).c("bone")
    if k == 7:
        return loft([[(x, .012 + .02 * math.sin((x + .12) * 13) + d, z) for x, d in ((-.12, -.01), (-.04, -.012), (.04, -.012), (.12, -.01), (.12, .012), (.04, .014), (-.04, .014), (-.12, .012))] for z in (-.05, .05)]).c("meat_cooked") + sum(rod((-.1 + i * .034, .012 + .02 * math.sin((.02 + i * .034) * 13) , .045), (-.1 + i * .034, .012 + .02 * math.sin((.02 + i * .034) * 13), .075), .007, 5) for i in range(7)).c("bone")
    if k == 8:
        return tube([(-.05, 0, 0), (-.04, 0, 0), (0, 0, 0), (.04, 0, 0), (.05, 0, 0)], [.03, .042, .046, .042, .03], 10).at(0, .046, 0).c("meat_cooked") + (rod((.04, .046, 0), (.095, .046, 0), .011, 6) + ico(.015, 0).at(.1, .055, 0) + ico(.015, 0).at(.1, .037, 0)).mx().c("bone")
    if k == 9:
        return tube([(-.13, 0, 0), (-.1, 0, 0), (-.02, 0, 0), (.06, 0, 0), (.1, 0, 0), (.115, 0, 0)], [.006, .015, .03, .028, .016, .005], 8).sc(1, 1.2, .55).at(0, .036, 0).c("slate").cif("silver", lambda x, y, z: y < .03) + extrude([(-.12, 0), (-.16, .035), (-.15, 0), (-.16, -.035)], .004).at(0, .036, 0).c("slate") + extrude([(-.02, .03), (.04, .035), (.0, .052)], .003).at(0, .034, 0).c("slate") + ico(.005, 0).at(.085, .043, .01).mz().c("white")
    if k == 10:
        return extrude([(-.08, -.02), (-.03, -.035), (.05, -.03), (.08, -.01), (.08, .015), (.04, .032), (-.04, .03), (-.08, .012)], .022, .007).rx(90).at(0, .011, 0).c("salmon") + sum(tube([(-.055 + i * .025, .0225, -.026), (-.045 + i * .025, .0228, 0), (-.055 + i * .025, .0225, .025)], .0012, 3) for i in range(5)).c("white")
    if k == 11:
        return tube([(math.cos(a) * .03, .03 + math.sin(a) * .03, 0) for a in np.linspace(-.8, 2.9, 11)], [.004, .007, .009, .011, .012, .0125, .012, .011, .01, .008, .005], 7).c("salmon").cif("white", lambda x, y, z: math.sin(math.atan2(y - .03, x) * 9) > .4) + extrude([(0, 0), (.018, .008), (.02, -.004), (.012, -.012)], .004).rz(-60).at(.022, .01, 0).c("orange") + ico(.0025, 0).at(-.028, .044, .006).mz().c("black") + rod((-.03, .038, 0), (-.055, .06, .01), .0008, 3).c("orange")
    if k == 12:
        return lathe([(0, 0), (.012, .003), (.021, .016), (.021, .028), (.013, .046), (.005, .055), (0, .056)], 11).c("cream")
    if k == 13:
        g = rng(3)
        p = [(math.sin(a) * (.05 + g.uniform(-.008, .012)), math.cos(a) * (.05 + g.uniform(-.008, .012))) for a in np.linspace(0, math.tau, 13)[:-1]]
        return extrude(p, .005, .002).rx(90).at(0, .0025, 0).c("white") + dome(.02, 11, 3, .013).at(.004, .004, .002).c("yolk")
    if k == 14:
        return lathe([(0, 0), (.012, .003), (.021, .016), (.021, .028), (.013, .046), (0, .056)], 11).c("white").rz(80).at(.035, .021, 0) + (lathe([(0, 0), (.018, .008), (.021, .02), (0, .02)], 11).sc(1, 1, 1.3).c("white") + cyl(.0105, .0025, 10).at(0, .019, .002).c("yolk")).at(-.03, 0, .005)
    if k == 15:
        return box(.3, .04, .11, .008).c("gray") + (lathe([(.012, 0), (.021, .016), (.021, .028), (.013, .046), (.005, .055), (0, .056)], 9).c("cream")).cen(6, .046).cen(2, 0, 0, .048).at(0, .02, 0) + box(.3, .012, .11, .004).rx(-105).at(0, .045, -.06).c("gray")
    if k in (16, 17, 18):
        if k == 16:
            return extrude([(0, 0), (.13, 0), (0, .075)], .065).rx(90).at(0, .0325, -.03).c("cheese") + (cyl(.01, .002, 9).rx(90).at(.03, .045, .0) + cyl(.007, .002, 9).rx(90).at(.06, .02, 0) + cyl(.006, .002, 9).rx(90).at(.09, .045, 0) + cyl(.006, .002, 9).rx(90).at(.015, .018, 0)).at(0, 0, -.0305).ry(0).c("amber") + (cyl(.009, .002, 9).at(.03, .0645, -.0) + cyl(.006, .002, 9).at(.06, .0645, -.012)).c("amber")
        if k == 17:
            return extrude([(0, 0)] + arc2(.13, 40, 360, 16), .08, .006).rx(90).at(0, .04, 0).c("red") + extrude([(0, 0)] + arc2(.122, 41, 359, 16), .0805).rx(90).at(0, .0401, 0).c("cheese").sc(1, 1.004, 1) + extrude([(.02, .008)] + arc2(.13, 5, 35, 4), .08).rx(90).at(.05, .04, -.02).c("cheese")
        return box(.09, .004, .09).c("cheese") + (cyl(.008, .0045, 8).at(.02, 0, .02) + cyl(.006, .0045, 8).at(-.02, 0, -.01) + cyl(.005, .0045, 8).at(-.005, 0, .028) + cyl(.007, .0045, 8).at(.015, 0, -.025)).c("amber")
    if k == 19:
        return box(.17, .01, .09, .003).c("white") + box(.1, .035, .045, .003).at(-.015, .01, 0).c("yellow") + box(.008, .035, .045, .001).rz(-20).at(.055, .012, 0).c("yellow")
    if k == 20:
        return box(.075, .17, .075).c("white") + box(.076, .05, .076).at(0, .05, 0).c("blue") + gable(.075, .04, .075).at(0, .17, 0).c("white") + box(.075, .018, .004).ry(90).at(0, .2, 0).c("white") + text("MILK", .025, .002).at(0, .125, .037).c("blue")
    if k == 21:
        return lathe([(.035, 0), (.038, .005), (.038, .11), (.018, .16), (.018, .185), (0, .185)], 12).c("white") + cyl(.02, .015, 12).at(0, .18, 0).c("red") + pipe(.0385, .036, .03, 12).at(0, .05, 0).c("sky")
    if k == 22:
        return cyl(.03, .07, 12, .037).c("white") + pipe(.036, .03, .025, 12).at(0, .022, 0).c("hotpink") + cyl(.039, .003, 12).at(0, .07, 0).c("silver") + box(.012, .002, .02).at(0, .071, .042).c("silver")
    if k == 23:
        return box(.1, .045, .08, .004).c("snow") + box(.03, .03, .03, .003).ry(20).at(.085, 0, .02).c("snow") + box(.03, .03, .03, .003).ry(-10).at(.08, 0, -.025).c("snow")
    return rod((-.13, .02, 0), (.13, .02, 0), .002, 4).c("wood_light") + sum((box(.022, .032, .03, .006).c("meat_cooked") if i % 2 == 0 else box(.007, .036, .034, .003).c(("green", "red", "white")[i // 2 % 3])).at(-.075 + i * .0165, .004, 0) for i in range(10))


@model("food meal fast cooked restaurant", v={n: dict(k=i) for i, n in enumerate(("burger", "cheeseburger_double", "hotdog", "fries", "pizza", "pizza_slice", "pizza_box", "taco", "burrito", "sandwich", "sub", "sushi_roll", "sushi_salmon", "sushi_set", "ramen", "noodles_box", "rice_bowl", "onigiri", "dumplings", "spaghetti", "salad", "soup", "curry", "pancakes", "waffle", "toast", "nuggets", "popcorn", "nachos", "pie_pot", "stew", "bento"))}, limit=3000)
def meal(k):
    bowl = lambda r, h, c: lathe([(0, h * .12), (r * .5, h * .12), (r * .95, h), (r, h), (r * .6, .0), (0, 0)][::-1], 16).c(c)
    bun = lambda r=.055: dome(r, 12, 4, r * .62).c("crust")
    seed = lambda r=.055: sum(ico(.0025, 0).sc(1, .6, 1.5).at(math.sin(a * 2.4) * r * .16 * a ** .6, r * .62 * math.sqrt(max(0, 1 - (.16 * a ** .6) ** 2)), math.cos(a * 2.4) * r * .16 * a ** .6) for a in range(1, 13)).c("cream")
    ruf = lambda r, c: extrude([(math.sin(t) * (r + (.005 if i % 2 else -.002)), math.cos(t) * (r + (.005 if i % 2 else -.002))) for i, t in enumerate(np.linspace(0, math.tau, 25)[:-1])], .005).rx(90).at(0, .0025, 0).c(c)
    if k in (0, 1):
        m = cyl(.055, .018, 12, .057, b=.004).c("crust")
        y = .018
        for _ in range(k + 1):
            m += cyl(.057, .015, 12, b=.003).at(0, y, 0).c("meat_cooked")
            y += .015
            m += box(.092, .003, .092).ry(45).at(0, y, 0).c("cheese")
            y += .003
        return m + cyl(.05, .005, 12).at(0, y, 0).c("tomato") + ruf(.058, "lettuce").at(0, y + .005, 0) + (bun() + seed()).at(0, y + .01, 0)
    if k == 2:
        b = lambda q: tube([(-.075, 0, 0), (-.06, 0, 0), (.06, 0, 0), (.075, 0, 0)], [.008, .022, .022, .008], 8).at(0, .022, q * .017).c("crust")
        return b(1) + b(-1) + tube([(-.09, .036, 0), (-.08, .034, 0), (.08, .034, 0), (.09, .036, 0)], [.005, .014, .014, .005], 8).c("clay") + tube([(-.07 + i * .01, .049, .007 * (-1) ** i) for i in range(15)], .003, 4).c("yellow")
    if k == 3:
        g = rng(2)
        return loft([[(-.032, 0, .018), (.032, 0, .018), (.032, 0, -.018), (-.032, 0, -.018)], [(-.045, .085, .026), (.045, .085, .026), (.045, .1, -.026), (-.045, .1, -.026)]]).c("red") + extrude(star(5, .016, .007), .004).rx(-5).at(0, .045, .023).c("yellow") + sum(box(.0085, g.uniform(.07, .1), .0085).rz(g.uniform(-9, 9)).rx(g.uniform(-8, 8)).at(-.034 + (i % 8) * .0097, .05, -.014 + (i // 8) * .013).c("yolk" if i % 3 else "yellow") for i in range(24))
    if k in (4, 5, 6):
        g = rng(5)
        def pz(a0, a1, n, tp):
            w = lambda r, h, y, c: extrude(([(0, 0)] if a1 - a0 < 360 else []) + arc2(r, a0, a1, n)[:None if a1 - a0 < 360 else -1], h).rx(90).at(0, y + h / 2, 0).c(c)
            cr = sum(rod((math.cos(math.radians(p)) * .152, .011, math.sin(math.radians(p)) * .152), (math.cos(math.radians(q)) * .152, .011, math.sin(math.radians(q)) * .152), .0105, 6) for p, q in zip(np.linspace(a0, a1, n + 1)[:-1], np.linspace(a0, a1, n + 1)[1:])).c("crust")
            return w(.152, .009, 0, "crust") + w(.144, .003, .009, "tomato") + w(.138, .003, .011, "cheese") + cr + tp
        tops = lambda pts: sum(cyl(.017, .003, 9).at(x, .014, z).c("red_dark") for x, z in pts)
        if k == 5:
            return pz(65, 115, 4, tops(((-.008, .118), (.02, .085), (-.012, .068)))).at(0, 0, -.08)
        full = pz(0, 360, 20, tops([(math.sin(a) * r, math.cos(a) * r) for a, r in ((0, .1), (1, .07), (1.9, .105), (2.9, .06), (3.6, .11), (4.6, .08), (5.5, .1), (.4, .025))]) + sum(extrude([(0, 0), (.01, .006), (.02, 0), (.01, -.006)], .002).rx(90).ry(i * 70).at(math.sin(i * 1.3 + .5) * .08, .0155, math.cos(i * 1.3 + .5) * .08) for i in range(7)).c("leaf") + sum(torus(.009, .002, 8, 4).at(math.sin(i * 1.7) * .1, .015, math.cos(i * 1.7) * .1) for i in range(5)).c("black"))
        if k == 4:
            return full
        return Obj((box(.36, .035, .01).at(0, 0, .175).mz() + box(.01, .035, .36).at(.175, 0, 0).mx() + box(.36, .004, .36)).c("wood_light") + full.at(0, .004, 0)).node("lid", box(.36, .004, .36).at(0, .035, 0).c("wood_light") + text("PIZZA", .07, .002).rx(-90).at(0, .039, .03).c("red"), (0, .035, -.18)).anim("open", {"lid": [(0, (0, 0, 0)), (.5, (-110, 0, 0))]})
    if k == 7:
        sh = extrude(arc2(.065, 0, 180, 12) + arc2(.061, 180, 0, 12), .035)
        s2 = extrude(arc2(.068, 0, 180, 12), .003)
        return (s2.rx(-14).at(0, 0, .017) + s2.rx(14).at(0, 0, -.017)).c("yolk") + extrude(arc2(.062, 0, 180, 10), .022).c("meat_cooked").at(0, .003, 0) + sum(ico(.011, 0).at(math.cos(a) * .058, math.sin(a) * .058 + .006, 0).c(q) for a, q in zip(np.linspace(.35, 2.8, 9), ("lettuce", "tomato", "lettuce", "cheese", "lettuce", "tomato", "cheese", "lettuce", "tomato")))
    if k == 8:
        return tube([(-.08, 0, 0), (-.07, 0, 0), (.055, 0, 0), (.06, 0, 0)], [.01, .025, .027, .024], 9).at(0, .026, 0).c("bread") + cyl(.023, .003, 9).rz(-90).at(.06, .026, 0).c("meat_cooked") + sum(ico(.007, 0).at(.063, .026 + y, z).c(q) for y, z, q in ((.01, .005, "lettuce"), (-.008, .008, "tomato"), (.0, -.011, "cheese"), (-.012, -.006, "lettuce"))) + tube([(-.082, 0, 0), (-.07, 0, 0), (0, 0, 0)], [.012, .0265, .0275], 9).at(0, .026, 0).c("silver")
    if k == 9:
        t = lambda h, y, c, e=1: extrude([(-.055 * e, -.0275 * e), (.055 * e, -.0275 * e), (0, .055 * e)], h).rx(90).at(0, y + h / 2, 0).c(c)
        return (t(.013, 0, "bread") + t(.004, .013, "lettuce", 1.08) + t(.005, .017, "tomato") + t(.003, .022, "cheese", 1.06) + t(.005, .025, "rose") + t(.013, .03, "bread")).rx(90).at(0, .0275, 0)
    if k == 10:
        b = lambda y: hull_(.085, .028, .014).at(0, y, 0)
        return b(.012).c("crust") + box(.15, .004, .058).at(0, .018, 0).c("lettuce") + cyl(.02, .004, 9).cen(4, .036).at(0, .022, 0).c("tomato") + box(.036, .003, .06).ry(8).cen(4, .037).at(0, .026, 0).c("cheese") + cyl(.022, .004, 9).cen(4, .034).at(.005, .029, 0).c("rose") + b(.042).c("crust")
    roll = lambda: cyl(.018, .022, 12).c("black") + cyl(.0165, .0225, 12).c("white") + cyl(.0065, .023, 7).c("salmon") + box(.005, .023, .004).at(.007, 0, .003).c("lime")
    nig = lambda c="salmon": box(.022, .016, .05, .006).c("white") + loft([[(-.013, y0, z), (.013, y0, z), (.012, y0 + .006, z), (-.012, y0 + .006, z)] for z, y0 in ((-.03, .01), (-.02, .015), (.02, .015), (.03, .01))]).c(c)
    if k == 11:
        return roll()
    if k == 12:
        return nig() + sum(beam((-.011, .0213, z), (.011, .0213, z + .006), .0015, .001) for z in (-.016, -.004, .008)).c("white")
    if k == 13:
        return box(.24, .012, .12, .003).at(0, .012, 0).c("wood_dark") + box(.02, .012, .11).at(.08, 0, 0).mx().c("wood_dark") + (roll().cen(3, .04).cen(2, 0, 0, .042)).at(-.05, .024, -.01) + nig().at(.035, .024, -.02) + nig("tomato").at(.065, .024, -.02) + nig("yolk").at(.095, .024, -.02) + ico(.009, 0).at(.035, .03, .036).c("lime") + ico(.009, 0).at(.055, .03, .038).c("pink") + (rod((-.1, .028, .052), (.02, .028, .052), .002, 4) + rod((-.1, .028, .046), (.02, .028, .049), .002, 4)).c("red")
    if k == 14:
        return bowl(.09, .07, "red") + cyl(.082, .003, 16).at(0, .055, 0).c("amber") + sum(torus(.03 + i % 3 * .012, .003, 14, 4).rx(8 * (-1) ** i).at(-.02 + .02 * (i % 2), .06, .01 * (i % 3)) for i in range(6)).c("yolk") + (ico(.018, 1).sc(1, .5, 1.3).at(.035, .062, -.03).c("white") + ico(.009, 1).sc(1, .5, 1).at(.035, .071, -.03).c("yolk")) + cyl(.02, .005, 10).at(-.03, .062, -.04).c("rose") + box(.03, .045, .002).rx(-12).at(.02, .055, -.07).c("black") + cyl(.013, .004, 9).at(.05, .062, .02).c("white") + ico(.004, 0).at(.05, .066, .02).c("hotpink") + sum(cyl(.004, .003, 5).at(math.sin(i) * .05, .065, math.cos(i * 1.7) * .045) for i in range(7)).c("leaf") + (rod((.02, .075, .1), (-.06, .085, -.12), .0025, 4) + rod((.035, .075, .1), (-.04, .085, -.125), .0025, 4)).c("wood")
    if k == 15:
        return loft([[(-.032, 0, .032), (.032, 0, .032), (.032, 0, -.032), (-.032, 0, -.032)], [(-.045, .085, .045), (.045, .085, .045), (.045, .085, -.045), (-.045, .085, -.045)]]).c("white") + (extrude([(-.045, 0), (.045, 0), (.03, .03), (-.03, .03)], .002).rx(25).at(0, .085, .045)).rad(4).c("white") + cyl(.018, .002, 10).rx(82).at(0, .045, .039).c("red") + sum(torus(.02 + i * .004, .0035, 10, 4).rx(20 * (-1) ** i).at(.004 * i - .01, .09, 0) for i in range(5)).c("yolk") + ico(.01, 0).at(.015, .1, .01).c("green") + ico(.01, 0).at(-.015, .1, -.01).c("carrot") + (rod((.01, .08, 0), (.06, .19, -.03), .0025, 4) + rod((.0, .08, 0), (.045, .195, -.035), .0025, 4)).c("wood_light")
    if k == 16:
        return bowl(.06, .05, "blue_dark") + ico(.052, 2).sc(1, .55, 1).at(0, .045, 0).jit(.0015, 2).c("white")
    if k == 17:
        return extrude([(-.035, 0), (.035, 0), (.04, .012), (.008, .062), (-.008, .062), (-.04, .012)], .03, .008).c("white") + box(.03, .026, .0315, .001).c("black")
    if k == 18:
        d = lambda: ico(.022, 1).sc(1, .8, 1).at(0, .017, 0).c("cream") + sum(rod((math.sin(a) * .013, .028, math.cos(a) * .013), (0, .039, 0), .003, 4) for a in np.linspace(0, math.tau, 7)[:-1]).c("cream")
        return pipe(.08, .072, .035, 14).c("wood_light") + cyl(.074, .012, 14).c("wood") + (d().at(0, .012, .038)).rad(5) + d().at(0, .012, 0)
    if k in (19, 20, 21, 22, 30):
        if k == 19:
            return lathe([(0, .004), (.07, .006), (.115, .02), (.12, .016), (.07, 0), (0, 0)][::-1], 18).c("white") + sum(torus(.02 + i * .008, .0045, 14, 4).rx(9 * (-1) ** i).at(.006 * (-1) ** i, .02 + (6 - i) * .003, .004 * (i % 3)) for i in range(7)).c("yolk") + ico(.035, 1).sc(1, .5, 1).jit(.003, 1).at(0, .04, 0).c("tomato") + ico(.014, 1).at(.01, .058, .005).c("meat_cooked") + ico(.014, 1).at(-.016, .055, -.004).c("meat_cooked") + ico(.013, 1).at(.002, .056, -.02).c("meat_cooked") + extrude([(0, 0), (.01, .006), (.02, 0), (.01, -.006)], .002).rx(80).at(-.005, .07, .0).c("leaf")
        if k == 20:
            return bowl(.09, .06, "wood") + ico(.08, 1).sc(1, .4, 1).jit(.008, 4).at(0, .05, 0).c("lettuce") + sum((ico(.013, 1).c("tomato") if i % 3 == 0 else (cyl(.014, .004, 9).rx(30).c("lime") if i % 3 == 1 else box(.012, .012, .012, .002).c("crust"))).at(math.sin(i * 2.4) * (.015 + i * .0045), .082 - i * .0015, math.cos(i * 2.4) * (.015 + i * .0045)) for i in range(11))
        c, s = {21: ("teal", "orange"), 22: ("white", "amber"), 30: ("iron", "clay")}[k]
        m = bowl(.08, .055, c) + cyl(.073, .003, 16).at(0, .042, 0).c(s)
        if k == 21:
            return m + torus(.022, .003, 12, 4).at(0, .0445, 0).c("cream") + leafc(.025, .009).rx(80).at(-.01, .049, 0) + (ico(.016, 1).sc(1, .3, 1.4).at(0, 0, 0) + rod((0, .002, .02), (0, .02, .1), .003, 4)).at(.05, .058, .02).c("silver")
        if k == 22:
            return m + ico(.06, 1).sc(.6, .5, 1).at(-.035, .042, 0).c("white") + sum(box(.016, .014, .016, .003).ry(i * 40).at(.03 + .02 * math.sin(i * 2), .04, .035 * math.cos(i * 1.5)).c(("carrot", "wheat", "meat_cooked")[i % 3]) for i in range(8))
        return m + sum(box(.016, .014, .016, .003).ry(i * 40).at(.045 * math.sin(i * 2.4), .04, .045 * math.cos(i * 2.4)).c(("carrot", "wheat", "meat_cooked", "green")[i % 4]) for i in range(10))
    if k == 23:
        return cyl(.1, .006, 18).c("white") + cyl(.06, .011, 14, b=.004).rep(5, 0, .0115, 0).jit(.001, 1).at(0, .006, 0).c("crust") + box(.022, .008, .022, .002).ry(15).at(0, .064, 0).c("yellow") + extrude([(math.sin(a) * r, math.cos(a) * r) for a, r in zip(np.linspace(0, math.tau, 13)[:-1], (.04, .03, .05, .03, .04, .028, .052, .03, .042, .03, .05, .028))], .002).rx(90).at(0, .065, 0).c("chocolate") + sum(ico(.007, 1).at(math.sin(a) * .08, .012, math.cos(a) * .08) for a in (.5, .7, .6, 3, 3.2)).c("blue_dark")
    if k == 24:
        return cyl(.06, .01, 16).c("crust") + sum(box(.004, .008, 2 * math.sqrt(.056 ** 2 - x * x)).at(x, .008, 0) + box(2 * math.sqrt(.056 ** 2 - x * x), .008, .004).at(0, .008, x) for x in (-.04, -.02, 0, .02, .04)).c("yolk") + box(.018, .007, .018, .002).at(0, .016, 0).c("yellow") + pipe(.061, .055, .016, 16).c("crust")
    if k == 25:
        return extrude(rrect(.1, .1, .022), .014).rx(90).at(0, .007, 0).c("crust") + extrude(rrect(.088, .088, .018), .0145).rx(90).at(0, .0075, 0).c("bread") + box(.022, .006, .022, .002).ry(20).at(.0, .0148, 0).c("yellow")
    if k == 26:
        return box(.12, .018, .08, .004).c("red") + sum(ico(.018, 1).sc(1.25, .7, 1).jit(.002, i).ry(i * 50).at(-.03 + (i % 3) * .03, .022 + (i // 6) * .014, -.018 + (i // 3 % 2) * .034) for i in range(8)).c("yolk") + cyl(.02, .015, 10).at(.085, 0, .02).c("white") + cyl(.017, .0155, 10).at(.085, 0, .02).c("tomato")
    if k == 27:
        g = rng(1)
        return loft([[(-.035, 0, .035), (.035, 0, .035), (.035, 0, -.035), (-.035, 0, -.035)], [(-.05, .13, .05), (.05, .13, .05), (.05, .13, -.05), (-.05, .13, -.05)]]).c("white") + sum(loft([[(x * .7 - .005, 0, .0355), (x * .7 + .005, 0, .0355), (x * .7 + .005, 0, .034), (x * .7 - .005, 0, .034)], [(x - .007, .13, .0505), (x + .007, .13, .0505), (x + .007, .13, .049), (x - .007, .13, .049)]]) for x in (-.04, -.013, .013, .04)).rad(4).c("red") + sum(ico(.013, 0).jit(.003, i).at(g.uniform(-.04, .04), .13 + g.uniform(0, .025), g.uniform(-.04, .04)).c("cream" if i % 3 else "yellow") for i in range(26))
    if k == 28:
        g = rng(4)
        return lathe([(0, .004), (.07, .006), (.115, .02), (.12, .016), (.07, 0), (0, 0)][::-1], 18).c("blue") + sum(extrude([(-.022, -.013), (.022, -.013), (0, .026)], .003).rx(-90 + g.uniform(-35, 35)).ry(g.uniform(0, 360)).at(g.uniform(-.055, .055), .016 + g.uniform(0, .03), g.uniform(-.055, .055)).c("yolk") for _ in range(22)) + ico(.04, 1).sc(1, .35, 1).jit(.004, 1).at(0, .042, 0).c("cheese") + ico(.012, 0).cen(3, .03).at(0, .055, .01).c("tomato") + torus(.006, .002, 7, 4).cen(2, .035).at(0, .056, -.015).c("green")
    if k == 29:
        return lathe([(.09, .0), (.115, .035), (.12, .035), (.12, .038), (0, .038)], 18).c("silver") + dome(.115, 18, 3, .03).at(0, .036, 0).c("crust") + sum(ico(.011, 0).at(math.sin(a) * .115, .04, math.cos(a) * .115) for a in np.linspace(0, math.tau, 25)[:-1]).c("crust") + (box(.004, .004, .03).at(0, .064, .028)).rad(5).c("wood_dark")
    if k == 31:
        return box(.2, .035, .14, .006).c("black") + box(.09, .03, .125).at(-.047, .008, 0).c("white") + box(.086, .03, .06).at(.046, .008, .032).c("red_dark") + box(.086, .03, .058).at(.046, .008, -.031).c("red_dark") + ico(.008, 0).at(-.047, .04, 0).c("red") + (ico(.012, 1).cen(3, .024)).at(.046, .036, .03).c("crust") + ico(.014, 0).jit(.002, 1).at(.028, .038, -.03).c("green") + box(.022, .012, .03, .004).cen(2, .024).at(.062, .032, -.03).c("yolk")
    raise ValueError(k)


def hull_(L, w, h):
    return tube([(-L, 0, 0), (-L * .85, 0, 0), (L * .85, 0, 0), (L, 0, 0)], [w * .45, w, w, w * .45], 10).sc(1, h / w, 1)


@model("food sweet dessert bakery candy", v={n: dict(k=i) for i, n in enumerate(("bread", "baguette", "croissant", "bagel", "pretzel", "donut_pink", "donut_chocolate", "donut_glazed", "cookie", "cupcake", "muffin", "cake", "cake_slice", "cake_birthday", "cake_wedding", "pie", "ice_cream_cone", "ice_cream_double", "popsicle", "sundae", "chocolate_bar", "candy", "lollipop", "candy_cane", "gummy_bear", "macaron", "jelly", "pudding", "marshmallow", "cotton_candy", "gingerbread", "cinnamon_roll", "eclair", "candy_corn", "jar_cookies", "gumball_machine"))}, limit=3000)
def sweet(k):
    if k == 0:
        return hull_(.12, .055, .05).at(0, .045, 0).c("crust") + (box(.006, .004, .05).ry(25).cen(4, .045).at(0, .092, 0)).c("bread")
    if k == 1:
        return hull_(.28, .035, .03).at(0, .03, 0).c("crust") + (box(.006, .003, .045).ry(50).cen(7, .068).at(0, .058, 0)).c("bread")
    if k == 2:
        return tube([(math.sin(a) * .055, .02, math.cos(a) * .055 - .03) for a in np.linspace(-1.75, 1.75, 12)], [.005, .014, .012, .022, .02, .028, .028, .02, .022, .012, .014, .005], 8).c("crust")
    if k == 3:
        return torus(.036, .02, 16, 8).at(0, .02, 0).c("crust") + torus(.036, .02, 16, 8).at(0, .02, 0).stud(ico(.0018, 0), 60, 1, lambda x, y, z: y > .03).c("cream")
    if k == 4:
        return tube(curve([(-.03, .004, .046), (-.02, .006, .02), (.02, .006, 0), (.066, 0, -.01), (.06, 0, -.06), (.018, 0, -.066), (0, 0, -.02), (-.018, 0, -.066), (-.06, 0, -.06), (-.066, 0, -.01), (-.02, 0, 0), (.02, 0, .02), (.03, .004, .046)]), .0075, 6).at(0, .01, 0).c("wood") + sum(box(.003, .003, .003).at(x, .018, z) for x, z in ((.05, -.03), (-.05, -.03), (.02, -.053), (-.025, -.053), (0, .013), (.02, .035), (-.02, .035), (.045, -.05))).c("white")
    if k in (5, 6, 7):
        c = ("hotpink", "chocolate", "white")[k - 5]
        t = torus(.034, .0185, 16, 8).at(0, .0185, 0)
        ic = torus(.034, .0195, 16, 8).at(0, .0195, 0)
        sp = t.stud(box(.0022, .002, .007).at(0, .0012, 0), 34, 3, lambda x, y, z: y > .03)
        cs = ("yellow", "cyan", "white", "lime")
        return t.c("bread") + ic.map(lambda x, y, z: (x, max(y, .02 + .0022 * math.sin(math.atan2(x, z) * 7)), z)).c(c) + (sum(t.stud(box(.0022, .003, .007), 12, 5 + i, lambda x, y, z: y > .03).at(0, .001, 0).c(q) for i, q in enumerate(cs)) if k != 7 else Mesh())
    if k == 8:
        b = cyl(.035, .009, 13, b=.003).jit(.001, 2).c("crust")
        return b + sum(ico(.005, 0).at(math.sin(i * 2.4) * .008 * i ** .75, .009, math.cos(i * 2.4) * .008 * i ** .75) for i in range(8)).c("chocolate")
    if k in (9, 10):
        cup = extrude([(math.sin(a) * (.026 + (.0015 if i % 2 else 0)), math.cos(a) * (.026 + (.0015 if i % 2 else 0))) for i, a in enumerate(np.linspace(0, math.tau, 25)[:-1])], .032).rx(90).at(0, .016, 0).map(lambda x, y, z: (x * (.78 + y * 7), y, z * (.78 + y * 7)))
        if k == 10:
            return cup.c("wood_light") + ico(.032, 1).sc(1, .7, 1).at(0, .034, 0).jit(.001, 1).c("crust") + ico(.032, 1).sc(1, .7, 1).at(0, .034, 0).stud(ico(.0045, 0), 12, 3, lambda x, y, z: y > .042).c("blue_dark")
        return cup.c("sky") + sum(torus(.02 - i * .0065, .009, 10, 6).at(0, .038 + i * .011, 0) for i in range(3)).c("frosting") + cone(.008, .014, 6).at(0, .066, 0).c("frosting") + ico(.007, 1).at(0, .081, 0).c("red") + rod((0, .085, 0), (.004, .1, 0), .0008, 3).c("leaf")
    if k in (11, 13):
        b = cyl(.12, .08, 20).at(0, .012, 0).c("frosting" if k == 11 else "white") + cyl(.15, .006, 20).c("sky" if k == 11 else "gold") + cyl(.02, .006, 8).at(0, .004, 0).c("white") + torus(.115, .008, 24, 5).at(0, .016, 0).c("white" if k == 11 else "hotpink") + (ico(.012, 1).sc(1, .8, 1).at(0, .096, .1)).rad(12).c("white" if k == 11 else "hotpink")
        if k == 11:
            return b + (ico(.01, 1).at(0, .107, .1)).rad(12).c("red") + torus(.121, .004, 24, 4).at(0, .05, 0).c("chocolate")
        cs = ("red", "yellow", "cyan", "lime", "orange")
        return b + sum((cyl(.004, .05, 6).c(cs[i]) + cone(.004, .012, 5).at(0, .052, 0).c("glow_yellow")).at(math.sin(math.tau * i / 5) * .055, .092, math.cos(math.tau * i / 5) * .055) for i in range(5)) + sum(ico(.004, 0).at(math.sin(i * 1.9) * .12, .035 + i % 4 * .013, math.cos(i * 1.9) * .12).c(cs[i % 5]) for i in range(26))
    if k == 12:
        w = lambda r, h, y, c: extrude([(0, 0)] + arc2(r, 70, 110, 4), h).rx(90).at(0, y + h / 2, .06).c(c)
        return w(.12, .022, 0, "bread") + w(.12, .006, .022, "hotpink") + w(.12, .022, .028, "bread") + w(.12, .006, .05, "hotpink") + w(.12, .02, .056, "bread") + w(.123, .006, .076, "frosting") + extrude(arc2(.125, 69, 111, 4) + arc2(.119, 111, 69, 4), .082).rx(90).at(0, .041, .06).c("frosting") + ico(.012, 1).at(0, .092, .15).c("red")
    if k == 14:
        t = lambda r, h, y: cyl(r, h, 22).at(0, y, 0).c("white") + torus(r, .009, 26, 5).at(0, y + .004, 0).c("pink") + (ico(.01, 0).at(0, y + h, r - .008)).rad(int(r * 90)).c("white")
        return cyl(.24, .015, 24).c("gold") + t(.21, .12, .015) + t(.15, .11, .135) + t(.09, .1, .245) + sum(ico(.018, 1).at(math.sin(a) * (.19 - y * .35), y + .02, math.cos(a) * (.19 - y * .35)).c(q) for a, y, q in ((.3, .13, "red"), (.5, .13, "hotpink"), (.42, .15, "pink"), (3.4, .245, "red"), (3.7, .245, "hotpink"), (1.0, .245, "pink"))) + (cyl(.016, .045, 7).at(-.018, .345, 0) + ico(.011, 1).at(-.018, .4, 0)).c("black") + (cone(.024, .05, 8).at(.018, .345, 0) + ico(.011, 1).at(.018, .4, 0)).c("snow")
    if k == 15:
        lat = sum(box(.012, .004, .2 * math.sqrt(max(.05, 1 - (x / .1) ** 2))).at(x, .037, 0) for x in np.linspace(-.08, .08, 5))
        return lathe([(.08, 0), (.115, .032), (.12, .032), (.12, .035), (0, .035)], 18).c("silver") + cyl(.108, .003, 18).at(0, .034, 0).c("red_dark") + (lat + lat.ry(90).at(0, .002, 0)).c("crust") + sum(ico(.012, 0).at(math.sin(a) * .113, .038, math.cos(a) * .113) for a in np.linspace(0, math.tau, 25)[:-1]).c("crust")
    if k in (16, 17):
        co = cone(.028, .1, 10).rx(180).at(0, .1, 0).c("wheat") + sum(tube([(math.sin(a) * .0275, .098, math.cos(a) * .0275), (math.sin(a + .9) * .015, .05, math.cos(a + .9) * .015), (0, .004, 0)], .0015, 3) for a in np.linspace(0, math.tau, 6)[:-1]).c("wood_light")
        sc = lambda c: ico(.032, 1).c(c) + torus(.027, .008, 12, 5).at(0, -.012, 0).jit(.002, 1).c(c)
        if k == 16:
            return co + sc("pink").at(0, .118, 0) + ico(.008, 1).at(0, .152, 0).c("red")
        return co + sc("chocolate").at(0, .118, 0) + sc("mint").sc(.92).at(0, .16, 0) + box(.012, .045, .012).rz(-25).rx(-15).at(.01, .17, 0).c("crust") + sum(ico(.0025, 0).at(math.sin(i * 2.1) * .028, .165 + (i % 3) * .006, math.cos(i * 2.1) * .028) for i in range(9)).c("chocolate")
    if k == 18:
        return extrude([(-.028, 0), (.028, 0)] + arc2(.028, 0, 180, 8, 0, .02), .02, .004).at(0, .105, 0).c("red") + (box(.056, .032, .02, .003).at(0, .077, 0).c("white") + box(.056, .034, .02, .003).at(0, .046, 0).c("blue")) + box(.012, .06, .004, .001).c("wood_light")
    if k == 19:
        return lathe([(.035, 0), (.035, .004), (.007, .012), (.007, .035), (.03, .05), (.045, .1), (.047, .1), (.047, .102), (0, .06)], 12).c("glass") + cyl(.03, .04, 12, .04).at(0, .052, 0).c("pink") + ico(.024, 1).at(.018, .108, .008).c("cream") + ico(.024, 1).at(-.018, .108, .008).c("chocolate") + ico(.022, 1).at(0, .106, -.018).c("hotpink") + ico(.02, 1).sc(1, .7, 1).at(0, .13, 0).c("white") + ico(.007, 1).at(0, .147, 0).c("red") + cyl(.003, .1, 5).rz(-22).at(.02, .1, -.015).c("red")
    if k == 20:
        return box(.075, .01, .15, .001).c("chocolate") + box(.02, .005, .022, .003).cen(3, .024).cen(3, 0, 0, .026).at(0, .009, -.034).c("chocolate") + box(.078, .012, .075, .002).at(0, 0, .04).c("red") + box(.079, .0125, .02).at(0, 0, .045).c("gold") + box(.078, .0122, .008).at(0, 0, -.001).c("silver")
    if k == 21:
        return ico(.014, 1).at(0, .014, 0).c("red") + cone(.014, .02, 7).rz(90).at(.03, .014, 0).mx().c("red") + torus(.0135, .002, 10, 4).rz(90).at(0, .014, 0).c("white")
    if k == 22:
        sp = [(math.cos(a) * (.003 + a * .0021), .11 + math.sin(a) * (.003 + a * .0021), 0) for a in np.linspace(0, 14, 40)]
        return cyl(.033, .008, 18).rx(90).at(0, .11, -.004).c("white") + tube(sp, .0035, 4).at(0, 0, .0035).mz().c("red") + cyl(.0025, .08, 5).c("white")
    if k == 23:
        q = [(0, y, 0) for y in np.linspace(0, .11, 14)] + [(.02 - .02 * math.cos(a), .11 + .02 * math.sin(a), 0) for a in np.linspace(.3, 3.4, 9)]
        return tube(q, .0065, 8).c("white").cif("red", lambda x, y, z: math.sin((y - x * 1.5) * 260 + math.atan2(x if y < .11 else 0, z)) > .1)
    if k == 24:
        c = "glass_red"
        return (ico(.012, 1).sc(1, 1.1, .8).at(0, .016, 0) + ico(.0095, 1).at(0, .034, 0) + ico(.0038, 0).at(.007, .042, 0).mx() + ico(.0055, 1).at(.01, .021, .004).mx() + ico(.006, 1).at(.007, .005, .005).mx()).c(c)
    if k == 25:
        m = lambda c: cyl(.021, .009, 13, b=.003).c(c) + cyl(.0195, .006, 13).at(0, .008, 0).c("cream") + cyl(.021, .009, 13, b=.003).at(0, .013, 0).c(c)
        return m("pink") + m("mint").at(.046, 0, .01) + m("lavender").rx(75).at(.02, .021, .04)
    if k == 26:
        return extrude([(math.sin(a) * (.042 + (.005 if i % 2 else 0)), math.cos(a) * (.042 + (.005 if i % 2 else 0))) for i, a in enumerate(np.linspace(0, math.tau, 17)[:-1])], .045).rx(90).at(0, .0225, 0).map(lambda x, y, z: (x * (1.08 - y * 9), y, z * (1.08 - y * 9))).at(0, .005, 0).c("glass_red") + cyl(.065, .005, 16).c("white") + ico(.008, 1).at(0, .055, 0).c("cream")
    if k == 27:
        return cyl(.065, .005, 16).c("white") + cyl(.043, .045, 14, .033).at(0, .005, 0).c("yolk") + cyl(.0335, .006, 14).at(0, .048, 0).c("crust") + cyl(.049, .003, 14).at(0, .005, 0).c("crust")
    if k == 28:
        return cyl(.012, .02, 10, b=.003).c("white") + cyl(.012, .02, 10, b=.003).rz(80).at(.036, .012, .005).c("pink") + cyl(.012, .02, 10, b=.003).at(.012, 0, .026).c("white") + cyl(.0035, .16, 4).rz(78).at(.075, .004, .035).c("wood_light")
    if k == 29:
        return cone(.014, .14, 7).rx(180).at(0, .14, 0).c("white") + sum(ico(r, 1).jit(r * .08, i).at(x, y, z) for i, (x, y, z, r) in enumerate(((0, .19, 0, .06), (.03, .17, .02, .04), (-.03, .175, -.01, .043), (.0, .235, .005, .042), (.02, .215, -.025, .038)))).c("pink")
    if k == 30:
        p = [(-.02, 0), (-.006, 0), (0, .02), (.006, 0), (.02, 0), (.018, .035), (.04, .042), (.04, .056), (.016, .058)] + arc2(.019, -40, 220, 9, 0, .078) + [(-.016, .058), (-.04, .056), (-.04, .042), (-.018, .035)]
        return extrude(p, .008, .002).c("wood") + (ico(.003, 0).at(.007, .084, .004).mx() + tube([(-.007, .074, .004), (0, .071, .004), (.007, .074, .004)], .0012, 3) + box(.008, .002, .002).at(.034, .048, .004).mx() + box(.01, .002, .002).at(.012, .006, .004).mx()).c("white") + (ico(.0028, 0).rep(2, 0, .012, 0).at(0, .035, .004)).c("red") + box(.014, .004, .002).at(0, .057, .004).c("red")
    if k == 31:
        sp = [(math.cos(a) * (.005 + a * .0027), .014, math.sin(a) * (.005 + a * .0027)) for a in np.linspace(0, 13, 34)]
        return tube(sp, .0125, 6).c("crust") + tube([(x, .027, z) for x, y, z in sp[4:-3]], .003, 4).c("white")
    if k == 32:
        return hull_(.065, .017, .014).at(0, .014, 0).c("crust") + hull_(.06, .0165, .008).at(0, .023, 0).c("chocolate") + tube([(-.05 + i * .01, .031, .006 * (-1) ** i) for i in range(11)], .0015, 4).c("cream")
    if k == 33:
        return loft([[(math.sin(a) * r, y, math.cos(a) * r * .75) for a in np.linspace(0, -math.tau, 10)[:-1]] for r, y in ((.007, 0), (.013, .001), (.0135, .008), (.011, .015), (.007, .023), (.003, .029))]).c("orange").cif("yellow", lambda x, y, z: y < .009).cif("white", lambda x, y, z: y > .019)
    if k == 34:
        ck = lambda: cyl(.032, .009, 11, b=.003).c("crust") + sum(ico(.0045, 0).at(math.sin(i * 2.4) * .018, .009, math.cos(i * 2.4) * .018) for i in range(5)).c("chocolate")
        return lathe([(.07, 0), (.08, .01), (.08, .13), (.06, .15), (.06, .16)], 14).c("glass") + ck().rx(70).at(.02, .05, .02) + ck().rx(-60).at(-.03, .05, -.01) + ck().at(.01, .02, -.01) + ck().rx(40).at(-.01, .09, .01) + ck().rz(60).at(.03, .08, -.03) + cyl(.066, .02, 14).at(0, .155, 0).c("red") + ico(.012, 1).at(0, .182, 0).c("red") + wrap(text("COOKIES", .022, .002), .0795).at(0, .06, 0).c("red")
    g = rng(7)
    cs = ("red", "yellow", "blue", "green", "orange", "white", "hotpink")
    return cyl(.1, .03, 12).c("red") + cyl(.07, .5, 10).at(0, .03, 0).c("red_dark") + box(.2, .2, .2, .02).at(0, .5, 0).c("red") + box(.07, .06, .02).at(0, .53, .1).c("silver") + cyl(.02, .03, 8).rx(90).at(0, .64, .1).c("silver") + box(.035, .008, .01).at(0, .636, .13).c("silver") + sum(ico(.022, 0).at(*(np.array([math.sin(i * 2.4) * r, y, math.cos(i * 2.4) * r]))).c(cs[int(g.integers(7))]) for i, (r, y) in enumerate([(.115 * math.sqrt((j % 17 + 1) / 17), .74 + (j // 17) * .038) for j in range(68)])) + ico(.155, 2).at(0, .84, 0).c("glass") + cyl(.08, .04, 12, .06).at(0, .97, 0).c("red") + ico(.018, 1).at(0, 1.02, 0).c("silver")


@model("drink food bottle beverage", v={n: dict(k=i) for i, n in enumerate(("soda_can", "soda_can_blue", "soda_bottle", "water_bottle", "beer_bottle", "beer_mug", "wine_bottle", "champagne", "whiskey", "cocktail", "martini", "juice_glass", "juice_box", "coffee_paper", "coffee_cup", "tea", "teapot", "milkshake", "smoothie", "bubble_tea", "hot_chocolate", "energy_drink", "coconut_drink", "wine_barrel", "keg", "soda_cup"))}, limit=2500)
def drink(k):
    can = lambda c, h=.12, r=.032: lathe([(r * .8, 0), (r, .008), (r, h - .012), (r * .82, h), (r * .75, h), (r * .72, h - .004), (0, h - .004)], 14).c("silver") + pipe(r * 1.004, r * .9, h - .024, 14).at(0, .01, 0).c(c) + box(.01, .002, .016).at(0, h - .003, .004).c("silver")
    bot = lambda r, h, c, nk=.3, nr=.35: lathe([(0, .003), (r * .8, 0), (r, .008), (r, h * (.9 - nk)), (r * nr, h * (1.05 - nk * .7)), (r * nr, h), (0, h)], 12).c(c)
    if k in (0, 1):
        return can("red" if k == 0 else "blue") + (extrude([(-.012, .02), (.012, .035), (.016, .075), (-.008, .06)], .003).at(0, .01, .0315).c("white") if k == 0 else extrude(star(5, .016, .007), .003).at(0, .06, .0315).c("white"))
    if k == 2:
        return bot(.035, .23, "chocolate", .3, .33) + pipe(.0355, .033, .05, 12).at(0, .08, 0).c("red") + cyl(.014, .016, 10).at(0, .226, 0).c("red")
    if k == 3:
        return bot(.033, .21, "glass_blue", .28, .38) + pipe(.0335, .031, .04, 12).at(0, .08, 0).c("blue") + cyl(.0145, .014, 10).at(0, .206, 0).c("white")
    if k == 4:
        return bot(.031, .22, "glass_amber", .42, .4) + pipe(.0315, .029, .055, 12).at(0, .04, 0).c("cream") + pipe(.032, .029, .012, 12).at(0, .062, 0).c("red") + cyl(.0145, .008, 10).at(0, .217, 0).c("gold")
    if k == 5:
        return cyl(.042, .13, 12).c("glass") + cyl(.038, .105, 12).at(0, .006, 0).c("amber") + sum(ico(.018, 1).at(math.sin(a) * .024, .128, math.cos(a) * .024) for a in np.linspace(0, math.tau, 7)[:-1]).c("snow") + ico(.026, 1).at(0, .13, 0).c("snow") + tube([(.04, .11, 0), (.075, .1, 0), (.075, .035, 0), (.04, .025, 0)], .007, 6).c("glass")
    if k == 6:
        return bot(.037, .3, "maroon", .33, .38) + pipe(.0375, .035, .08, 12).at(0, .05, 0).c("cream") + box(.03, .01, .002).at(0, .095, .037).c("gold") + cyl(.0155, .045, 10).at(0, .26, 0).c("gold")
    if k == 7:
        return bot(.043, .3, "pine", .42, .36) + pipe(.0435, .04, .06, 12).at(0, .05, 0).c("cream") + cyl(.0175, .07, 10).at(0, .235, 0).c("gold") + ico(.018, 1).at(0, .31, 0).c("wood_light")
    if k == 8:
        return box(.075, .13, .075, .01).c("glass_amber") + box(.066, .08, .066, .006).at(0, .006, 0).c("amber") + cyl(.014, .03, 8).at(0, .13, 0).c("glass_amber") + cyl(.018, .025, 9).at(0, .155, 0).c("wood_dark") + box(.055, .05, .001).at(0, .04, .038).c("cream")
    if k in (9, 10):
        if k == 10:
            return lathe([(.035, 0), (.034, .003), (.003, .008), (.003, .09), (.055, .15), (.053, .15), (0, .094)], 14).c("glass") + lathe([(0, .096), (.044, .143), (0, .143)], 14).c("glass_green") + rod((-.03, .145, 0), (.035, .165, 0), .001, 3).c("wood") + ico(.008, 1).at(0, .154, 0).c("green") + ico(.003, 0).at(.007, .156, 0).c("red")
        return lathe([(.032, 0), (.031, .003), (.004, .008), (.004, .05), (.02, .06), (.035, .1), (.028, .16), (.033, .18), (.031, .18), (0, .062)], 14).c("glass") + lathe([(0, .064), (.018, .064), (.032, .1), (.027, .15), (0, .15)], 14).c("orange").cif("red", lambda x, y, z: y < .1) + cyl(.002, .13, 4).rz(-14).at(-.005, .1, 0).c("hotpink") + (cyl(.022, .003, 14).c("orange") + cyl(.019, .0035, 14).c("yellow")).rx(90).at(-.03, .18, 0) + cone(.03, .012, 8).rz(20).at(.012, .215, .01).c("hotpink") + rod((.012, .14, .01), (.01, .22, .01), .001, 3).c("wood")
    if k == 11:
        return pipe(.034, .031, .12, 12).c("glass") + cyl(.0315, .1, 12).at(0, .004, 0).c("orange") + cyl(.0025, .15, 5).rz(-10).at(-.008, .01, 0).c("red") + (cyl(.02, .003, 14).c("orange") + cyl(.017, .0035, 14).c("amber")).rx(90).ry(90).at(.034, .12, 0)
    if k == 12:
        return box(.05, .09, .032, .002).c("lime") + box(.0505, .04, .0325).at(0, .025, 0).c("white") + ico(.013, 1).sc(1, 1, .3).at(0, .045, .017).c("red") + leafc(.012, .004).rz(30).at(0, .058, .017) + tube([(.015, .088, 0), (.015, .115, 0), (.032, .125, 0)], .0022, 4).c("white")
    if k in (13, 25):
        c = k == 13
        return cyl(.028, .11 if c else .15, 14, .04).c("white" if c else "red") + (pipe(.0385, .03, .045, 14).at(0, .035, 0).c("wood") if c else pipe(.037, .03, .03, 14).at(0, .06, 0).c("white")) + cyl(.042, .008, 14, .041).at(0, .108 if c else .148, 0).c("charcoal" if c else "white") + (cyl(.034, .006, 14).at(0, .115, 0).c("charcoal") + box(.01, .002, .004).at(0, .121, .02).c("black") if c else tube([(.005, .15, 0), (.005, .2, 0), (.025, .22, 0)], .0035, 5).c("red"))
    if k in (14, 15, 20):
        cu = {14: "white", 15: "mint", 20: "red"}[k]
        m = lathe([(0, .004), (.045, .004), (.065, .012), (.066, .009), (.04, 0), (0, 0)][::-1], 16).c(cu) + lathe([(.022, .006), (.036, .035), (.038, .06), (.035, .06), (.02, .012), (0, .012)], 14).c(cu) + cyl(.034, .003, 14).at(0, .05, 0).c({14: "chocolate", 15: "amber", 20: "chocolate"}[k]) + torus(.014, .0035, 9, 4, 200).rz(-90).rx(0).at(.036, .036, 0).c(cu)
        if k == 14:
            return m + ico(.016, 1).sc(1, .15, 1).at(0, .053, 0).c("cream") + (ico(.007, 0).sc(1, .4, 1.4) + rod((0, .001, .008), (0, .004, .05), .0015, 4)).ry(60).at(.03, .016, .035).c("silver")
        if k == 15:
            return m + tube([(-.02, .052, 0), (-.045, .062, .01), (-.055, .03, .012)], .0008, 3).c("white") + box(.012, .014, .001).at(-.056, .018, .013).c("red") + cyl(.012, .003, 10).at(.01, .052, .01).c("yellow")
        return m + ico(.009, 0).at(0, .057, .008).c("white") + ico(.009, 0).at(.014, .056, -.006).c("pink") + ico(.009, 0).at(-.013, .056, -.008).c("white")
    if k == 16:
        return ico(.06, 2).sc(1, .8, 1).at(0, .055, 0).c("sky") + cyl(.035, .008, 12).c("sky") + cyl(.03, .008, 12).at(0, .1, 0).c("blue") + ico(.01, 1).at(0, .116, 0).c("gold") + tube([(.05, .04, 0), (.085, .06, 0), (.1, .1, 0)], [.014, .01, .007], 7).c("sky") + torus(.032, .006, 12, 5, 200).rz(90).rx(0).ry(180).at(0, 0, 0).rz(0).at(-.055, .06, 0).c("blue")
    if k in (17, 18, 19):
        c, d = {17: ("pink", "white"), 18: ("lime", "white"), 19: ("wood_light", "black")}[k]
        m = lathe([(.024, 0), (.037, .13), (.035, .13), (.022, .006), (0, .006)], 14).c("glass") + cyl(.0225, .115, 14, .034).at(0, .006, 0).c(c)
        if k == 17:
            return m + torus(.02, .013, 11, 6).at(0, .135, 0).c("white") + cone(.018, .03, 8).at(0, .14, 0).c("white") + ico(.008, 1).at(0, .172, 0).c("red") + cyl(.0035, .13, 5).rz(-12).at(.0, .06, -.01).c("red")
        if k == 18:
            return m + cyl(.0035, .16, 5).rz(-12).at(.0, .02, 0).c("green") + (cyl(.02, .003, 12).c("wood") + cyl(.018, .0035, 12).c("lime")).rx(90).ry(60).at(.03, .13, .01)
        return m + sum(ico(.0055, 0).at(math.sin(i * 2.4) * (.006 + i % 3 * .006), .012 + i // 5 * .009, math.cos(i * 2.4) * (.006 + i % 3 * .006)) for i in range(15)).c("black") + sum(ico(.0055, 0).at(math.sin(i * 1.3) * .0235, .012 + i // 5 * .009, math.cos(i * 1.3) * .0235) for i in range(15)).c("black") + dome(.038, 14, 3, .025).at(0, .13, 0).c("glass") + cyl(.006, .17, 6).at(.004, .03, 0).c("hotpink")
    if k == 21:
        return can("black", .15, .026) + extrude([(-.004, 0), (.008, .025), (.001, .025), (.008, .055), (-.01, .02), (-.002, .02)], .003).at(0, .045, .0255).c("glow_green")
    if k == 22:
        return ico(.06, 2).at(0, .055, 0).c("wood_dark").cif("white", lambda x, y, z: y > .1) + cyl(.03, .004, 12).at(0, .107, 0).c("ice") + tube([(0, .1, 0), (.01, .15, 0), (.035, .175, 0)], .004, 5).c("red") + cone(.032, .012, 8).rz(-18).at(-.02, .15, .005).c("yellow") + rod((-.015, .1, .005), (-.018, .158, .005), .001, 3).c("wood") + ico(.012, 0).at(.03, .115, .02).c("hotpink")
    if k == 23:
        return lathe([(.17, -.27), (.21, -.12), (.22, 0), (.21, .12), (.17, .27)], 14).rx(90).at(0, .28, 0).c("wood") + sum(pipe(.226 - abs(z) * .12, .19, .025, 14).rx(90).at(0, .28, z - .0125) for z in (-.2, -.08, .08, .2)).c("iron") + (box(.05, .08, .42).at(.13, 0, 0)).mx().c("wood_dark") + box(.36, .05, .06).at(0, .04, .16).mz().c("wood_dark") + (cyl(.012, .05, 7).rx(90) + cyl(.006, .03, 5).at(0, .008, .035)).at(0, .15, .265).c("gold")
    return lathe([(.17, 0), (.19, .03), (.19, .13), (.2, .15), (.19, .17), (.19, .33), (.2, .35), (.19, .37), (.19, .5), (.17, .53), (.17, .56), (.15, .56), (.14, .53), (0, .53)], 16).c("silver") + cyl(.02, .1, 8).at(0, .52, 0).c("black") + tube([(0, .6, 0), (.1, .6, .06), (.16, .5, .18)], .01, 5).c("black") + box(.02, .07, .03, .005).at(.16, .45, .19).c("red")


@model("food grocery shop kitchen pantry", v={n: dict(k=i) for i, n in enumerate(("canned_soup", "canned_beans", "canned_fish", "cereal", "pasta_box", "rice_bag", "flour_bag", "sugar_bag", "ketchup", "mustard", "mayo", "honey", "jam", "peanut_butter", "salt", "pepper", "oil", "soy_sauce", "chips", "crackers", "egg_basket", "fruit_bowl", "fruit_crate", "veg_crate", "bread_basket", "shopping_basket", "shopping_cart", "paper_bag", "lunchbox", "picnic_basket"))}, limit=4000)
def grocery(k):
    if k in (0, 1):
        c, t = ("red", "SOUP") if k == 0 else ("teal", "BEANS")
        return cyl(.036, .1, 14).c("silver") + pipe(.0365, .033, .084, 14).at(0, .008, 0).c(c) + pipe(.037, .033, .032, 14).at(0, .034, 0).c("cream") + wrap(text(t, .016, .0015), .0365).at(0, .042, 0).c(c) + pipe(.037, .033, .004, 14).at(0, .097, 0).c("silver")
    if k == 2:
        return extrude(rrect(.11, .07, .025), .025, .003).rx(90).at(0, .0125, 0).c("silver") + extrude(rrect(.095, .056, .02), .0255).rx(90).at(0, .0133, 0).c("blue") + tube([(-.03, .026, 0), (-.01, .026, 0), (.015, .026, 0), (.025, .026, 0)], [.002, .009, .008, .001], 6).sc(1, .3, 1).at(0, .0185, 0).c("white") + torus(.008, .0015, 8, 4).at(.04, .027, 0).c("silver")
    if k == 3:
        return box(.19, .28, .065, .001).c("amber") + box(.191, .06, .066).at(0, .2, 0).c("red") + text("CRUNCH", .03, .002).at(0, .215, .033).c("white") + ico(.055, 1).sc(1, .6, .15).at(0, .07, .034).c("white") + sum(torus(.01, .004, 8, 4).rx(90).at(x, y, .04) for x, y in ((-.03, .1), (0, .108), (.03, .1), (-.015, .12), (.018, .122))).c("crust")
    if k == 4:
        return box(.09, .24, .04, .001).c("blue_dark") + box(.06, .1, .041).at(0, .04, 0).c("glass") + (box(.004, .095, .042).cen(12, .005)).at(0, .042, 0).c("yolk") + text("PASTA", .022, .002).at(0, .18, .02).c("white")
    if k in (5, 6, 7):
        c, t, q = (("cream", "RICE", "green"), ("white", "FLOUR", "blue"), ("sky", "SUGAR", "white"))[k - 5]
        return loft([[(-w, y, d), (w, y, d), (w, y, -d), (-w, y, -d)] for y, w, d in ((0, .065, .04), (.05, .072, .048), (.16, .068, .042), (.2, .062, .012), (.215, .062, .008))]).c(c) + box(.11, .06, .002).at(0, .06, .046).c(q) + text(t, .024, .003).at(0, .078, .0475).c("white" if q != "white" else "blue")
    if k in (8, 9, 10):
        c = ("red", "yellow", "cream")[k - 8]
        return lathe([(.026, 0), (.03, .01), (.03, .1), (.02, .14), (.014, .15), (0, .15)], 12).sc(1, 1, .8).c(c) + cyl(.015, .015, 10).at(0, .148, 0).c("white" if k != 10 else "blue") + cone(.01, .03, 8).at(0, .163, 0).c("white" if k != 10 else "blue") + box(.034, .045, .002).at(0, .04, .0235).c("white" if k != 10 else "blue") + ico(.01, 1).sc(1, 1, .3).at(0, .062, .025).c(("tomato", "yolk", "white")[k - 8])
    if k in (11, 12, 13):
        c, l = (("glass_amber", "gold"), ("glass_red", "red"), ("wood", "blue"))[k - 11]
        i = ("amber", "red_dark", "wood")[k - 11]
        m = lathe([(.033, 0), (.038, .008), (.038, .07), (.031, .08)], 12).c(c if k < 13 else "wood") + (cyl(.034, .064, 12).at(0, .005, 0).c(i) if k < 13 else Mesh()) + cyl(.034, .018, 12).at(0, .08, 0).c(l) + pipe(.0385, .035, .032, 12).at(0, .022, 0).c("cream")
        return m + (extrude(ngon(6, .009), .002).at(0, .038, .038).c("amber") if k == 11 else ico(.009, 1).sc(1, 1, .3).at(0, .038, .038).c("red" if k == 12 else "crust"))
    if k in (14, 15):
        return lathe([(.018, 0), (.02, .005), (.014, .05), (.016, .055)], 10).c("glass" if k == 14 else "wood_dark") + cyl(.014, .035, 10, .012).at(0, .004, 0).c("white" if k == 14 else "charcoal") + dome(.0165, 10, 3, .014).at(0, .055, 0).c("silver") + sum(ico(.0015, 0).at(math.sin(a) * .006, .068, math.cos(a) * .006) for a in (0, 2.1, 4.2)).c("black")
    if k == 16:
        return lathe([(.03, 0), (.034, .01), (.034, .14), (.012, .19), (.012, .22), (0, .22)], 12).c("glass_amber") + cyl(.03, .12, 12).at(0, .005, 0).c("yellow") + cyl(.014, .02, 10).at(0, .218, 0).c("green") + pipe(.0345, .032, .06, 12).at(0, .04, 0).c("green") + ico(.01, 1).sc(1, 1.3, .3).at(0, .07, .034).c("moss")
    if k == 17:
        return lathe([(.026, 0), (.027, .01), (.024, .06), (.012, .1), (.011, .12), (0, .12)], 10).c("black") + cyl(.013, .022, 10).at(0, .118, 0).c("red") + pipe(.0265, .022, .03, 10).at(0, .02, 0).c("red")
    if k == 18:
        return loft([[(-w, y, d), (w, y, d), (w, y, -d), (-w, y, -d)] for y, w, d in ((0, .08, .002), (.012, .08, .006), (.06, .074, .035), (.16, .074, .035), (.21, .08, .006), (.222, .08, .002))]).c("red") + ico(.045, 1).sc(1, .6, .15).at(0, .1, .034).c("yellow") + text("CHIPS", .026, .003).at(0, .15, .035).c("white") + ico(.03, 1).sc(1, .7, .2).at(0, .08, .038).c("yolk")
    if k == 19:
        return box(.16, .05, .06, .002).c("green") + box(.05, .006, .05, .001).at(.11, 0, .03).c("crust") + box(.05, .006, .05, .001).ry(25).at(.115, .006, .025).c("crust") + (ico(.0025, 0).cen(3, .014).cen(3, 0, 0, .014)).ry(25).at(.115, .0125, .025).c("wood") + text("SNAX", .024, .002).at(0, .014, .03).c("white")
    if k == 20:
        return lathe([(.07, 0), (.1, .05), (.105, .05), (.105, .055), (.09, .055), (.06, .012), (0, .012)], 14).c("wood_light") + tube([(-.1, .05, 0), (-.08, .16, 0), (.08, .16, 0), (.1, .05, 0)], .007, 5).c("wood") + sum(lathe([(0, 0), (.021, .016), (.021, .028), (.013, .046), (0, .056)], 9).rz(70).ry(i * 60).at(math.sin(i * 1.05) * .045, .035, math.cos(i * 1.05) * .045).c("cream" if i % 2 else "wheat") for i in range(6)) + lathe([(0, 0), (.021, .016), (.021, .028), (.013, .046), (0, .056)], 9).at(0, .035, 0).c("white")
    if k == 21:
        return lathe([(.05, 0), (.045, .01), (.12, .06), (.125, .06), (.125, .065), (.11, .065), (.04, .018), (0, .018)], 16).c("white") + fruit(0).at(.04, .04, .03) + fruit(1).at(-.04, .04, .045) + fruit(4).at(.03, .04, -.045) + fruit(4).at(-.055, .045, -.03) + fruit(2).ry(30).at(0, .09, 0)
    cr = lambda: (box(.4, .055, .012).at(0, 0, .13).rep(3, 0, .062, 0).mz() + box(.012, .055, .26).at(.194, 0, 0).rep(3, 0, .062, 0).mx() + box(.4, .01, .27)).c("wood_light") + (box(.025, .18, .025).at(.175, 0, .11)).mx().mz().c("wood")
    if k == 22:
        g = rng(3)
        return cr() + sum(ico(.036, 1).at(-.13 + i * .066, .15 + (i + j) % 2 * .012, -.075 + j * .073).c(("red", "red", "lime")[int(g.integers(3))]) for i in range(5) for j in range(3))
    if k == 23:
        return cr() + sum(tube([(0, 0, .08), (0, 0, -.05), (0, .0, -.07)], [.002, .017, .01], 7).at(-.14 + i * .035, .16, .0).c("carrot") for i in range(4)) + sum(sum(tube([(0, 0, -.06), (q * .02, .02, -.12)], [.004, .002], 4) for q in (-1, 0, 1)).at(-.14 + i * .035, .16, 0) for i in range(4)).c("leaf") + ico(.055, 1).at(.04, .17, .05).c("lettuce") + ico(.055, 1).at(.06, .17, -.055).c("lettuce") + ico(.035, 1).cen(3, 0, 0, .07).at(.145, .165, 0).c("tomato")
    if k == 24:
        return lathe([(.08, 0), (.12, .07), (.13, .07), (.13, .08), (.11, .08), (.07, .012), (0, .012)], 14).sc(1.3, 1, 1).c("wood_light") + hull_(.16, .03, .026).rz(12).ry(20).at(0, .1, -.02).c("crust") + hull_(.15, .03, .026).rz(8).ry(-15).at(.02, .1, .035).c("crust") + hull_(.07, .04, .035).at(-.06, .085, .02).c("bread")
    if k == 25:
        return (box(.42, .2, .01).at(0, 0, .14).mz() + box(.01, .2, .28).at(.205, 0, 0).mx() + box(.42, .01, .28)).c("red") + (box(.44, .02, .02).at(0, .19, .145).mz() + box(.02, .02, .3).at(.21, .19, 0).mx()).c("red_dark") + (tube([(.2, .2, .1), (.17, .33, .03), (-.17, .33, .03), (-.2, .2, .1)], .008, 5)).mz().c("black")
    if k == 26:
        w = lambda: cyl(.05, .03, 10).rz(90).at(.015, .05, 0).c("black")
        cage = sum(rod((-.24, y, .4), (.24, y, .4), .005, 4) + rod((.24, y, .4), (.21, y, -.35), .005, 4) + rod((-.24, y, .4), (-.21, y, -.35), .005, 4) + rod((-.21, y, -.35), (.21, y, -.35), .005, 4) for y in (.52, .62, .72, .82, .92)) + sum(rod((x, .52, .4), (x, .92, .4), .003, 3) for x in np.linspace(-.24, .24, 9)) + sum(rod((s * (.225 + .02 * z), .52, z), (s * (.225 + .02 * z), .92, z), .003, 3) for z in np.linspace(-.3, .35, 9) for s in (-1, 1)) + sum(rod((x, .52, -.35), (x, .52, .4), .003, 3) for x in np.linspace(-.2, .2, 8))
        return cage.c("silver") + (rod((.23, .55, .35), (.22, .12, .4), .01, 5) + rod((.21, .55, -.3), (.22, .12, -.35), .01, 5) + rod((.22, .14, -.35), (.22, .14, .4), .01, 5) + rod((.21, .92, -.35), (.21, 1.02, -.5), .01, 5)).mx().c("silver") + cyl(.016, .44, 8).at(0, -.22, 0).rz(90).at(0, 1.02, -.5).c("red") + (w().at(.215, 0, .4) + w().at(.215, 0, -.35)).mx()
    if k == 27:
        return loft([[(-w, y, d), (w, y, d), (w, y, -d), (-w, y, -d)] for y, w, d in ((0, .13, .08), (.3, .14, .085))]).c("wood_light") + sweet(1).rz(80).at(.05, .24, -.02) + ico(.05, 1).at(-.06, .31, .02).c("lettuce") + fruit(0).at(0, .29, .04) + veg(0).rz(-30).at(-.04, .22, -.04)
    if k == 28:
        return Obj(box(.22, .1, .15, .015).c("blue") + extrude(star(5, .035, .015), .003).at(0, .05, .076).c("yellow")).node("lid", box(.222, .035, .152, .012).at(0, .1, 0).c("red") + tube([(-.05, .13, 0), (-.045, .16, 0), (.045, .16, 0), (.05, .13, 0)], .007, 5).c("yellow") + box(.03, .035, .01).at(0, .09, .076).c("yellow"), (0, .1, -.075)).anim("open", {"lid": [(0, (0, 0, 0)), (.4, (-105, 0, 0))]})
    return Obj(box(.42, .22, .28, .02).c("wood_light") + sum(box(.425, .012, .285).at(0, .03 + i * .045, 0) for i in range(5)).c("wood") + (box(.2, .1, .004).at(.08, .14, .142).c("red") + sum(box(.022, .1, .005).at(.0 + i * .044, .14, .142) for i in range(5)).c("white"))).node("lid_l", box(.2, .02, .29, .005).at(.105, .22, 0).c("wood"), (0, .22, 0)).node("lid_r", box(.2, .02, .29, .005).at(-.105, .22, 0).c("wood"), (0, .22, 0)).node("handle", tube([(0, .2, .145), (0, .38, .1), (0, .38, -.1), (0, .2, -.145)], .01, 5).c("wood_dark"), (0, .2, 0)).anim("open", {"lid_l": [(0, (0, 0, 0)), (.4, (0, 0, 80))]})
