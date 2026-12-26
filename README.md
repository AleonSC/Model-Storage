# Model Storage

A searchable catalog of our 3D models, inside Unity. Keep models from past games here and send them to new ones.

**Needs:** Unity 6000.7.1f1, [Git LFS](https://git-lfs.com) (run `git lfs install` once), and Blender on any computer that imports `.blend` files.

Open this folder as a project in Unity Hub, then **Window > Model Catalog**.

| To | Do |
| --- | --- |
| Add models | Drop `.blend` / `.fbx` files or a whole folder on the window, set game, category and tags, **Import** |
| Find one | Search any words, or filter by game and category |
| Use one in a game | Select it, **Send to Project…** (copies model + textures; send again to update) |
| Edit one | **Open in Blender**, save, then **Rebuild from Blender File** |

Then commit and push `Assets/Models` to share them.

## Good to know

- Only what is visible in Blender is imported. Cameras, lights and hidden objects are left out.
- Base colour and normal textures connect automatically. Other maps (roughness, metallic…) are copied too, but need assigning by hand.
- Each model is one folder, `Assets/Models/<Game>/<Model>/`: the FBX, `Textures/`, its catalog card (`.asset`), and the original `.blend` with textures packed in, under `Source~/` (hidden from Unity's Project window).
- The 2,087 models from our earlier games come with materials already set up, in `Materials/`. 190 of them have no `.blend`, because their game only kept the FBX.
- `General` holds 792 simple low-poly models for any game: animals, sea life, dinosaurs, food, kitchen, clothes, toys, sports, board games, vehicles, music, tools, science, space, landmarks, flags, shapes and more.
- Some games keep textures used by several models once, in `Assets/Models/<Game>/Shared Textures/`. Sending a model takes the ones it needs along.
- Their `.blend` files were saved with Blender 5.3. Use that version or newer to edit or rebuild them.
