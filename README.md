# Model Storage

Low-poly 3D models for any kind of game, in two libraries. Search both before making something new, because some things are in both.

| Library | Models | Where | Best for |
| --- | --- | --- | --- |
| [Unity](#unity-library) | 2,907 | `Assets/Models/` | Unity games. FBX with materials set up, most with an editable `.blend` |
| [GLB](#glb-library) | 4,845, 960 of them animated | `packs/` | Any engine. One `.glb` file per model |

## Unity library

A searchable catalog inside Unity. Keep models from past games here and send them to new ones.

**Needs:** Unity 6000.7.1f1, [Git LFS](https://git-lfs.com) (run `git lfs install` once), and Blender on any computer that imports `.blend` files.

Open this folder as a project in Unity Hub, then **Window > Model Catalog**.

| To | Do |
| --- | --- |
| Add models | Drop `.blend` / `.fbx` files or a whole folder on the window, set game, category and tags, **Import** |
| Find one | Search any words, or filter by game and category |
| Use one in a game | Select it, **Send to Project…** (copies model + textures; send again to update) |
| Edit one | **Open in Blender**, save, then **Rebuild from Blender File** |

Then commit and push `Assets/Models` to share them.

### Good to know

- Only what is visible in Blender is imported. Cameras, lights and hidden objects are left out.
- Base colour and normal textures connect automatically. Other maps (roughness, metallic…) are copied too, but need assigning by hand.
- Each model is one folder, `Assets/Models/<Game>/<Model>/`: the FBX, `Textures/`, its catalog card (`.asset`), and the original `.blend` with textures packed in, under `Source~/` (hidden from Unity's Project window).
- The 2,115 models from our games come with materials already set up, in `Materials/`. 190 of them have no `.blend`, because their game only kept the FBX.
- `General` holds 792 simple low-poly models for any game: animals, sea life, dinosaurs, food, kitchen, clothes, toys, sports, board games, vehicles, music, tools, science, space, landmarks, flags, shapes and more.
- `Tokyo Walk` holds 20 realistic people (about 6,500 to 12,500 triangles, 80 bones), not low-poly ones. To play walks and other shared animations on them, set the FBX's Rig type to Humanoid. They are Microsoft Rocketbox avatars under the MIT License: keep the `LICENSE.txt` in each folder with the model.
- Some games keep textures used by several models once, in `Assets/Models/<Game>/Shared Textures/`. Sending a model takes the ones it needs along.
- Their `.blend` files were saved with Blender 5.3. Use that version or newer to edit or rebuild them.

## GLB library

![Sample](previews/_hero.jpg)

- **Browse:** open the picture sheets in [`previews/`](previews).
- **Search:** `python3 find.py sword gold`
- **Use:** copy the `.glb` files you need from `packs/<pack>/`. Each file stands alone, with its texture inside.
- **Get more:** ask Claude Code in this repo for a model or a whole pack. `CLAUDE.md` tells it how.

### Engines

| Engine | How |
|---|---|
| Unity | Install the `com.unity.cloud.gltfast` package, then drop the `.glb` files into `Assets` |
| Godot 4, Blender, three.js, Babylon.js | Opens `.glb` as is |
| Unreal 5 | Import with the built-in glTF importer |

Metres, Y up, models face +Z. All models share one small palette texture, so a whole scene needs only two materials.

### Packs

| Pack | Models | Pictures | What is in it |
|---|---|---|---|
| `ancient` | 155 | [1](previews/ancient_1.jpg) [2](previews/ancient_2.jpg) | Greek and Roman, Egyptian, Japanese, Chinese, Aztec and Maya, Norse, and stone-age buildings, statues and props |
| `animals` | 106 | [view](previews/animals.jpg) | Pets, farm, forest and safari animals, small critters and birds at real size |
| `arcade` | 188 | [1](previews/arcade_1.jpg) [2](previews/arcade_2.jpg) | Platformer blocks and platforms, spinning pickups, animated hazards, springs, pipes, goals, match-3 gems, falling blocks and arcade cabinets |
| `building` | 222 | [1](previews/building_1.jpg) [2](previews/building_2.jpg) [3](previews/building_3.jpg) | Snap-together walls, floors, roofs and stairs in seven styles, separate working doors, and plain blockout shapes for prototyping levels |
| `characters` | 81 | [view](previews/characters.jpg) | Low-poly people, heroes and monsters, about 1.8 m tall |
| `city` | 92 | [view](previews/city.jpg) | Skyscrapers, shops, houses, 8 m road tiles, street furniture, signs and construction gear |
| `creatures` | 75 | [view](previews/creatures.jpg) | Slimes, dragons, dinosaurs, bugs, elementals, bosses and other non-human enemies, all animated |
| `dungeon` | 88 | [view](previews/dungeon.jpg) | Modular 2 m dungeon kit (floors, walls, doors, stairs) plus traps, altars, graves, bones and spooky props |
| `effects` | 144 | [1](previews/effects_1.jpg) [2](previews/effects_2.jpg) | Explosions, smoke, impacts, slashes, muzzle flashes, projectiles, magic circles, auras, beams, weather |
| `fantasy_weapons` | 145 | [view](previews/fantasy_weapons.jpg) | Swords, axes, bows, staffs, shields and tools, many in six metal tiers (bronze, iron, steel, cobalt, gold, obsidian) |
| `farm` | 124 | [1](previews/farm_1.jpg) [2](previews/farm_2.jpg) | Barns, silos, coops, fields, crops in growth stages, tools, hay, irrigation, beehives and greenhouse |
| `food` | 206 | [1](previews/food_1.jpg) [2](previews/food_2.jpg) | Fruit, vegetables, meals, fast food, bakery, sweets, drinks and shop groceries at real size |
| `holiday` | 110 | [view](previews/holiday.jpg) | Christmas, New Year, Easter, Valentine, birthday, wedding, Hanukkah, Lunar New Year, Thanksgiving, summer and fireworks |
| `horror` | 112 | [1](previews/horror_1.jpg) [2](previews/horror_2.jpg) | Haunted houses, asylum and hospital props, creepy dolls, blood, ritual items, graveyard pieces, jack-o-lanterns and candy |
| `interior` | 214 | [1](previews/interior_1.jpg) [2](previews/interior_2.jpg) | Living room, bedroom, kitchen, bathroom, office, electronics, lamps, decor and 2 m room walls/floors |
| `jobs` | 231 | [1](previews/jobs_1.jpg) [2](previews/jobs_2.jpg) [3](previews/jobs_3.jpg) | Hand tools, power tools, workshop machines, factory parts, science lab and clinic |
| `modern_weapons` | 93 | [view](previews/modern_weapons.jpg) | Generic modern and sci-fi guns, grenades, ammo, gear and survival items for shooters |
| `music` | 128 | [1](previews/music_1.jpg) [2](previews/music_2.jpg) | Strings, brass, woodwind, keyboards, percussion, electronic gear and stage equipment |
| `nature` | 138 | [view](previews/nature.jpg) | Trees, rocks, plants, mushrooms, crystals and terrain tiles for any outdoor scene |
| `ocean` | 24 | [view](previews/ocean.jpg) | Fish, whales, sharks, octopus, crabs and other sea life with swim animations |
| `pirate` | 96 | [view](previews/pirate.jpg) | Treasure, cannons, docks, modular ship parts, wrecks, forts, lighthouse, tiki props and pirate gear |
| `racing` | 92 | [view](previews/racing.jpg) | Snap-together track pieces on a 10 m grid (8 m wide road), pit and trackside props, kart-racer items |
| `rpg_items` | 135 | [view](previews/rpg_items.jpg) | Loot, ores, bars, gems, potions, crafting stations and skilling gear for RPG and survival games |
| `scifi` | 95 | [view](previews/scifi.jpg) | Spaceships, space station kit (2 m modules), robots, mechs, consoles, energy props, planets and alien plants |
| `sports` | 144 | [1](previews/sports_1.jpg) [2](previews/sports_2.jpg) | Balls, rackets, bats, goals, courts and pitches, gym machines, winter and water sports, podiums, scoreboards and stands |
| `strategy` | 169 | [1](previews/strategy_1.jpg) [2](previews/strategy_2.jpg) | Upgradeable towers (levels 1-3), path tiles, hex map tiles, RTS bases, resources and map markers |
| `tabletop` | 188 | [1](previews/tabletop_1.jpg) [2](previews/tabletop_2.jpg) | Chess, checkers, dice, playing cards, chips, dominoes, tiles, meeples, slot machine, roulette, building blocks, toy train |
| `themepark` | 122 | [1](previews/themepark_1.jpg) [2](previews/themepark_2.jpg) | Snap-together roller coaster track and trains, working rides, fairground stalls, circus gear and play equipment |
| `ui` | 315 | [1](previews/ui_1.jpg) [2](previews/ui_2.jpg) [3](previews/ui_3.jpg) | Chunky 3D icons, letters, digits, words, controller and keyboard buttons, emoji faces, weather, currency and rank badges |
| `vehicles` | 106 | [view](previews/vehicles.jpg) | Cars, trucks, bikes, trains, aircraft, boats and heavy machines |
| `village` | 77 | [view](previews/village.jpg) | Medieval and fantasy buildings, castle parts, market stalls, fences, bridges, carts and camp gear |
| `wasteland` | 90 | [view](previews/wasteland.jpg) | Ruins, shelters, scrap barricades, rusted wrecks, survival gear, crafting stations, supplies and radiation props |
| `wearables` | 257 | [1](previews/wearables_1.jpg) [2](previews/wearables_2.jpg) [3](previews/wearables_3.jpg) | Hats, hair, face items, back gear, tops, gloves and shoes |
| `western` | 84 | [view](previews/western.jpg) | Frontier town buildings, saloon and jail props, mining, railroad, cowboy gear and desert rocks |
| `workplaces` | 199 | [1](previews/workplaces_1.jpg) [2](previews/workplaces_2.jpg) | Office, school, shop, bank, film studio, art room, laundry, barber, post and emergency service props |
