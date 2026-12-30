# Model-Storage

A reusable low-poly 3D model library for all kinds of games. Goal: build once, reuse in every later game, so search here before modelling anything.

There are two libraries. This file covers the GLB one (`packs/`), and `find.py` searches only that. The Unity one is 2,907 FBX models in `Assets/Models/<Game>/<Model>/`: search it with `ls -d Assets/Models/*/*/ | grep -i sword`, and see `README.md` for how it works.

## Find and use a model (cheap: never read `catalog.json` whole)

- `python3 find.py` lists the packs. `python3 find.py sword gold` finds models matching every word. `-v` adds size, parts, animations.
- Copy `packs/<pack>/<name>.glb` into the game. Each file stands alone.
- `catalog.json` has, per model: `pack tags size tris pivot parts anims`.
- To look at models: `cd tools && node previews.mjs --only name1,name2`, then open `previews/_only.jpg`. Whole packs are in `previews/<pack>.jpg` (or `_1`, `_2`, `_3`).

## Conventions

- Metres, +Y up, models face +Z, so +X is the model's **left**. Flat-shaded low poly.
- `pivot`: `base` stands on y=0, `grip` is held (tools and blades point up, guns along +Z), `center`, `wall` has its back at z=0, `top` hangs from y=0. Wearables name the body part they attach to.
- Moving parts are separate named nodes with their own pivot. Animations are inside the file.
- **Characters** (1.8 m): nodes `hips torso head arm_l arm_r forearm_l forearm_r leg_* shin_*`. Hold an item by parenting it to `forearm_r`.
- **Wearables**: parent to the node named in `pivot` at 0,0,0. The left side is modelled, so use scale x −1 for the right.
- **Building kit** (`mod_<style>_<piece>`): walls 2 m wide × 3 m tall × 0.2 m on floor edges, floors 2×2 m, a new storey every 3 m. `example_house_<style>` shows it assembled.
- Dungeon and room kits use a 2 m grid, city roads 8 m tiles, race track a 10 m grid.
- All models share one palette texture and two materials (`Palette`, `PaletteGlass`). Texture filter must be point/nearest.

## Add models

1. Check `find.py` first. Names must be unique across all packs.
2. Edit or add `src/packs/<pack>.py`. The file's docstring is the pack description.
3. `python3 build.py <pack>` builds one pack and lists problems. `python3 build.py` builds all in about 12 s and also catches name clashes.
4. `cd tools && npm i` (once), then `node previews.mjs <pack>`, and **look at the sheet**. Fix what looks wrong. `--anim <name>` shows an animation as frames in `previews/_only_anim.jpg`.
5. Commit sources, `packs/`, `previews/` and `catalog.json` together.

The user browses both libraries in their "Model Storage browser" artifact (search, filters, a picture of every model). It does not update itself, so after adding models, offer to update it: `python3 tools/browser/build.py` (its docstring has the set-up) writes the page to `export/browser/` (not committed), about 220 files. Look at a few sheets in `img/`, then republish that folder over the artifact. New Unity categories and GLB packs can be given a page category at the top of `build.py`.

`node previews.mjs --gallery` writes a separate, GLB-only web page to `export/gallery/` (not committed). Never publish it over the browser artifact: that would drop the Unity models.

Never edit files in `packs/` or `catalog.json` by hand; they are generated.

```python
"""Pack description."""
from kit import *

@model("tag tag", v={"small": dict(h=1), "big": dict(h=2)}, pivot="base", limit=6000)
def crate(h):                                  # makes crate_small, crate_big
    lid = box(h, .1, h).at(0, h, 0).c("wood_dark")
    return Obj(box(h, h, h).c("wood")).node("lid", lid, (0, h, -h / 2)).anim(
        "open", {"lid": [(0, (0, 0, 0)), (.5, (-100, 0, 0))]})   # (time, rotation in degrees[, offset])
```

Helpers, all in `src/kit.py` (read its docstrings before a new pack):

- Shapes: `box cyl cone ball ico dome pipe torus lathe extrude slab loft tube rod beam wedge gable hip roof rock sect sweep convex ground`. `box`, `cyl`, `cone` sit on y=0; `extrude` is centred on z.
- Outlines: `ngon star gear rrect arc2 archway HEART`. Smooth paths: `curve`. Fix an inside-out shape: `flip`.
- Chain methods: `.c(colour) .ctop .cif .at .rx .ry .rz .sc .mx .mz .rep .cen .rad .jit .smooth`. `.mx()`/`.mz()` add a mirrored copy. Combine with `+` or `sum(...)`.
- `Obj` has no `.at`/`.sc`: call `.all()` first to flatten it.
- Rotations: `rx(90)` turns +Y to +Z, `rz(-90)` turns +Y to +X. Keep each animation step under 180°.
- `src/creature.py`: `sw`, `quad`, `hull`, `eyes`, `hair` for animals and people. `src/font.py`: `text("STOP", height, depth)`.

Colours are names in `src/palette.py`. **Only append new colours at the end**, because slot numbers are baked into every model. `glow_*` colours emit light and `glass*` are transparent.
