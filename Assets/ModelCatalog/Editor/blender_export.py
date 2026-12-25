"""Runs inside Blender. Turns the open .blend into <out>/<name>.fbx + <out>/Textures.

blender -b model.blend --python blender_export.py -- <out folder> <name> [--archive]

--archive also saves a self-contained copy (textures packed) to <out>/Source~/<name>.blend.
Results, or the reason for failing, go to <out>/report.json.
"""
import json
import os
import shutil
import sys
import traceback

import bpy

GEOMETRY = {"MESH", "CURVE", "SURFACE", "FONT", "META"}
UNITY_IMAGES = {".png", ".jpg", ".jpeg", ".tga", ".tif", ".tiff", ".psd", ".bmp", ".exr", ".hdr"}


def main(out, name, archive):
    warnings = []
    os.makedirs(out, exist_ok=True)

    if bpy.context.object and bpy.context.object.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")

    if archive:
        save_archive(os.path.join(out, "Source~", name + ".blend"), warnings)

    objects = objects_to_export(warnings)
    textures = export_textures(objects, os.path.join(out, "Textures"), warnings)
    export_fbx(objects, os.path.join(out, name + ".fbx"))
    return {"error": "", "warnings": warnings, "textures": textures}


def save_archive(path, warnings):
    """Packs textures and linked files so the stored .blend works on any machine."""
    for pack in (bpy.ops.file.pack_all, bpy.ops.file.pack_libraries):
        try:
            pack()
        except RuntimeError:
            pass  # Missing files; the ones the model uses are reported by export_textures.
    for library in bpy.data.libraries:
        if not library.packed_file:
            warnings.append("Linked file not found: " + library.filepath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=path, check_existing=False, copy=True, compress=True)


def objects_to_export(warnings):
    """Everything visible, plus any hidden armature a visible mesh depends on."""
    keep, skipped = [], []
    for obj in bpy.context.view_layer.objects:
        if obj.type not in GEOMETRY | {"ARMATURE", "EMPTY"}:
            continue
        collections = obj.users_collection
        render_off = obj.hide_render or (collections and all(c.hide_render for c in collections))
        if obj.visible_get() and not (render_off and obj.type in GEOMETRY):
            keep.append(obj)
        elif obj.type in GEOMETRY:
            skipped.append(obj.name)

    if not any(obj.type in GEOMETRY or obj.instance_type == "COLLECTION" for obj in keep):
        raise RuntimeError("No visible geometry in this file.")
    if skipped:
        warnings.append("Skipped hidden objects: " + ", ".join(sorted(skipped)))

    for obj in list(keep):
        rigs = [m.object for m in obj.modifiers if m.type == "ARMATURE"]
        rigs.append(obj.parent)
        for rig in rigs:
            if rig and rig.type == "ARMATURE" and rig not in keep:
                root = bpy.context.scene.collection
                if rig.name not in root.objects:
                    root.objects.link(rig)
                rig.hide_viewport = False
                rig.hide_set(False)
                keep.append(rig)
    return keep


def export_textures(objects, folder, warnings):
    """Writes every image the materials use into folder and points Blender at the copies."""
    images = {}
    objects = set(objects)
    for instance in bpy.context.evaluated_depsgraph_get().object_instances:
        owner = instance.parent if instance.is_instance else instance.object
        if owner and owner.original in objects:
            for slot in instance.object.material_slots:
                if slot.material and slot.material.node_tree:
                    find_images(slot.material.original.node_tree, images, set())

    textures, used = [], set()
    for image, is_normal in images.items():
        if image.source not in {"FILE", "GENERATED"}:
            warnings.append(f"Texture '{image.name}' was not exported ({image.source.lower()} images are not supported).")
            continue

        path = bpy.path.abspath(image.filepath, library=image.library) if image.filepath else ""
        if path and not image.packed_file and not os.path.exists(path):
            # A stored .blend can't pack textures owned by files it links; those are in the model's folder.
            stored = os.path.join(os.path.dirname(bpy.data.filepath), "..", "Textures", os.path.basename(path.replace("\\", "/")))
            path = stored if os.path.exists(stored) else path
        stem, ext = os.path.splitext(os.path.basename(path.replace("\\", "/")) or bpy.path.clean_name(image.name))
        convert = ext.lower() not in UNITY_IMAGES or image.source == "GENERATED" or image.is_dirty
        if convert:
            ext = ".png"
        file, n = stem + ext, 2
        while file.lower() in used:
            file, n = f"{stem}_{n}{ext}", n + 1
        target = os.path.join(folder, file)

        os.makedirs(folder, exist_ok=True)
        try:
            if convert:
                copy = image.copy()
                copy.filepath_raw, copy.file_format = target, "PNG"
                copy.save()
            elif image.packed_file:
                with open(target, "wb") as stream:
                    stream.write(image.packed_file.data)
            else:
                shutil.copyfile(path, target)
        except (OSError, RuntimeError):
            warnings.append(f"Texture '{image.name}' not found: {path or 'no file path'}")
            continue

        used.add(file.lower())
        kind = "normal" if is_normal else "data" if image.colorspace_settings.name == "Non-Color" else "color"
        textures.append({"file": file, "kind": kind})
        if image.packed_file:
            image.unpack(method="REMOVE")
        image.source = "FILE"
        image.filepath = target
    return textures


def find_images(tree, images, visited):
    if tree in visited:
        return
    visited.add(tree)
    for node in tree.nodes:
        if node.type == "GROUP" and node.node_tree:
            find_images(node.node_tree, images, visited)
        elif node.type == "TEX_IMAGE" and node.image:
            is_normal = any(link.to_node.type == "NORMAL_MAP" for out in node.outputs for link in out.links)
            images[node.image] = images.get(node.image, False) or is_normal


def export_fbx(objects, path):
    objects = set(objects)
    for obj in bpy.context.view_layer.objects:
        obj.select_set(obj in objects)

    rigged = any(obj.type == "ARMATURE" for obj in objects)
    animated = rigged or any(
        data and data.animation_data and (data.animation_data.action or data.animation_data.nla_tracks)
        for obj in objects
        for data in (obj, getattr(obj.data, "shape_keys", None))
    )
    fix_nested_parts()
    bpy.ops.export_scene.fbx(
        filepath=path,
        check_existing=False,
        use_selection=True,
        object_types={"ARMATURE", "EMPTY", "MESH", "OTHER"},
        use_mesh_modifiers=True,
        mesh_smooth_type="OFF",
        use_custom_props=True,
        add_leaf_bones=False,
        # Scale 1 in Unity. Static models also get rotation 0; Blender can't bake that for animated ones.
        apply_scale_options="FBX_SCALE_ALL",
        bake_space_transform=not animated,
        bake_anim=animated,
        bake_anim_use_nla_strips=False,
        bake_anim_use_all_actions=rigged,
        path_mode="RELATIVE",
        colors_type="LINEAR",  # Unity shaders use vertex colours as they are, without converting from sRGB.
    )


def fix_nested_parts():
    """Blender's exporter misplaces parts two or more levels deep when it bakes the axes:
    asked for a part's local matrix, it returns one already moved into the parent's FBX space."""
    from io_scene_fbx.fbx_utils import ObjectWrapper
    original = ObjectWrapper.fbx_object_matrix
    if original.__name__ == "local_or_original":
        return

    def local_or_original(self, scene_data, rest=False, local_space=False, global_space=False):
        if local_space and self.use_bake_space_transform(scene_data):
            matrix = self.matrix_rest_local if rest else self.matrix_local
            return matrix @ scene_data.settings.global_matrix_inv
        return original(self, scene_data, rest=rest, local_space=local_space, global_space=global_space)

    ObjectWrapper.fbx_object_matrix = local_or_original


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    try:
        report = main(args[0], args[1], "--archive" in args[2:])
    except Exception as e:
        traceback.print_exc()
        report = {"error": str(e) or type(e).__name__, "warnings": [], "textures": []}
    with open(os.path.join(args[0], "report.json"), "w", encoding="utf-8") as stream:
        json.dump(report, stream)
