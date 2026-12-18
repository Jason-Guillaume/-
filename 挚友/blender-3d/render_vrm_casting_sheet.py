#!/usr/bin/env python3
"""
Fast, artifact-free Headless Blender 4.5 VRM Casting Sheet & Inventory Renderer.
Imports every .vrm in blender-3d/vrm_pool/ cleanly via glTF 2.0 (VRM is glTF .glb),
fixes EEVEE Next anime shading & alpha cleanly (zero MToon outline Z-fighting),
relaxes arms via exact rest-matrix math, renders all 12 models, and writes inventory.json.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import bpy
from mathutils import Euler, Matrix, Quaternion, Vector

ROOT = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d")
POOL = ROOT / "vrm_pool"
PREVIEWS = POOL / "previews"
PREVIEWS.mkdir(parents=True, exist_ok=True)


def reset_scene():
    bpy.ops.wm.read_homefile(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.eevee.taa_render_samples = 16
    scene.render.resolution_x = 480
    scene.render.resolution_y = 640
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "Standard"  # True anime colors without muddying pastel skin

    world = bpy.data.worlds.new("StudioWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.86, 0.88, 0.92, 1.0)
        bg.inputs[1].default_value = 0.72

    def add_light(name, kind, loc, energy, color=(1, 1, 1), size=2.4):
        ldata = bpy.data.lights.new(name, type=kind)
        ldata.energy = energy
        ldata.color = color
        if kind == "AREA":
            ldata.size = size
        lobj = bpy.data.objects.new(name, ldata)
        scene.collection.objects.link(lobj)
        lobj.location = Vector(loc)
        return lobj

    key = add_light("Key", "AREA", (1.6, -2.4, 2.3), 130, (1.0, 0.97, 0.94), 2.8)
    fill = add_light("Fill", "AREA", (-1.9, -2.0, 1.5), 65, (0.90, 0.95, 1.0), 3.2)
    rim = add_light("Rim", "AREA", (0.2, 2.2, 2.2), 85, (1.0, 0.96, 0.88), 2.2)

    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = 58
    cam = bpy.data.objects.new("Cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    return scene, cam, key, fill, rim


def clean_vrm_materials():
    """Rebuild clean, bright, artifact-free anime shaders for EEVEE Next."""
    for mat in bpy.data.materials:
        if not mat.use_nodes:
            continue
        low = mat.name.lower()
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links

        # Find primary color texture
        tex_img = None
        for n in nodes:
            if n.type == "TEX_IMAGE" and n.image is not None:
                iname = n.image.name.lower()
                if "nml" not in iname and "normal" not in iname and "spe" not in iname and "rim" not in iname and "none" not in iname:
                    tex_img = n.image
                    break
        if tex_img is None:
            for n in nodes:
                if n.type == "TEX_IMAGE" and n.image is not None:
                    tex_img = n.image
                    break

        nodes.clear()
        out = nodes.new("ShaderNodeOutputMaterial")
        bsdf = nodes.new("ShaderNodeBsdfPrincipled")
        bsdf.inputs["Roughness"].default_value = 0.72
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.22
        if "hair" in low:
            bsdf.inputs["Roughness"].default_value = 0.45
            if "Specular IOR Level" in bsdf.inputs:
                bsdf.inputs["Specular IOR Level"].default_value = 0.35
        elif "skin" in low or "face" in low:
            bsdf.inputs["Roughness"].default_value = 0.65
            if "Subsurface Weight" in bsdf.inputs:
                bsdf.inputs["Subsurface Weight"].default_value = 0.12
            if "Subsurface Radius" in bsdf.inputs:
                bsdf.inputs["Subsurface Radius"].default_value = (0.8, 0.35, 0.22)

        links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

        needs_alpha = any(k in low for k in [
            "highlight", "eyelash", "eyeline", "brow", "extra", "hair", "cloth", "top", "bottom", "shoe", "acc", "glass"
        ])
        soft_blend = any(k in low for k in ["highlight", "eyelash", "eyeline", "brow", "extra", "glass"])

        if tex_img is not None:
            tex = nodes.new("ShaderNodeTexImage")
            tex.image = tex_img
            links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
            # Subtle self-illumination lift so anime face & eyes stay bright and expressive
            if any(k in low for k in ["face", "eye", "skin", "mouth"]):
                if "Emission Color" in bsdf.inputs:
                    links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
                    bsdf.inputs["Emission Strength"].default_value = 0.16 if "eye" in low else 0.08
            if needs_alpha:
                if soft_blend:
                    links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
                    mat.surface_render_method = "BLENDED"
                    mat.use_transparency_overlap = False
                else:
                    # Crisp alpha cutoff for clothing cutouts & hair cards (zero dither noise!)
                    gt = nodes.new("ShaderNodeMath")
                    gt.operation = "GREATER_THAN"
                    gt.inputs[1].default_value = 0.45
                    links.new(tex.outputs["Alpha"], gt.inputs[0])
                    links.new(gt.outputs["Value"], bsdf.inputs["Alpha"])
                    mat.surface_render_method = "DITHERED"
            else:
                mat.surface_render_method = "DITHERED"
        mat.use_backface_culling = False


def rotate_bone_world(arm, bone_names: tuple[str, ...], axis_world: Vector, deg: float):
    """Rotate a pose bone cleanly around a world-space axis regardless of bone roll."""
    pb = None
    for n in bone_names:
        pb = arm.pose.bones.get(n)
        if pb:
            break
    if not pb:
        return
    # Convert world rotation axis into bone rest-local space
    rest_mat = (arm.matrix_world @ pb.bone.matrix_local).to_3x3()
    local_axis = rest_mat.inverted() @ axis_world.normalized()
    q = Quaternion(local_axis, math.radians(deg))
    pb.rotation_mode = "QUATERNION"
    pb.rotation_quaternion = q @ pb.rotation_quaternion


def relax_pose(arm, front_y: float):
    if not arm:
        return
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="POSE")
    # Front vector points along (0, front_y, 0).
    # Rotate L arm down (-58 deg around +front_y or -front_y depending on side)
    # Check actual L arm direction vector to be 100% sure!
    l_pb = arm.pose.bones.get("J_Bip_L_UpperArm") or arm.pose.bones.get("leftUpperArm")
    if l_pb:
        l_dir = (arm.matrix_world @ l_pb.bone.tail_local) - (arm.matrix_world @ l_pb.bone.head_local)
        sign = 1.0 if l_dir.x > 0 else -1.0
        # Rotating (+X) vector around +Y by +angle moves it toward -Z (down!)
        rotate_bone_world(arm, ("J_Bip_L_UpperArm", "leftUpperArm"), Vector((0, 1, 0)), 62.0 * sign)
        rotate_bone_world(arm, ("J_Bip_R_UpperArm", "rightUpperArm"), Vector((0, 1, 0)), -62.0 * sign)
        rotate_bone_world(arm, ("J_Bip_L_LowerArm", "leftLowerArm"), Vector((0, 1, 0)), 10.0 * sign)
        rotate_bone_world(arm, ("J_Bip_R_LowerArm", "rightLowerArm"), Vector((0, 1, 0)), -10.0 * sign)
    bpy.ops.object.mode_set(mode="OBJECT")


def point_at(obj, target: Vector):
    obj.rotation_euler = (target - obj.location).to_track_quat("-Z", "Y").to_euler()


def inspect_and_render(vrm_path: Path) -> dict:
    scene, cam, key, fill, rim = reset_scene()
    bpy.ops.import_scene.gltf(filepath=str(vrm_path))

    # Remove any collider empties or MToon outline artifacts
    for obj in list(bpy.data.objects):
        if obj.type == "MESH":
            for mod in list(obj.modifiers):
                if "outline" in mod.name.lower():
                    obj.modifiers.remove(mod)

    clean_vrm_materials()

    arm = next((o for o in bpy.data.objects if o.type == "ARMATURE"), None)
    meshes = [o for o in bpy.data.objects if o.type == "MESH"]

    # Detect front direction from eye vs head bone
    front_y = -1.0
    if arm:
        eye_b = arm.pose.bones.get("J_Adj_L_FaceEye") or arm.pose.bones.get("leftEye")
        head_b = arm.pose.bones.get("J_Bip_C_Head") or arm.pose.bones.get("head")
        if eye_b and head_b:
            ey = (arm.matrix_world @ eye_b.bone.head_local).y
            hy = (arm.matrix_world @ head_b.bone.head_local).y
            front_y = 1.0 if ey > hy else -1.0

    relax_pose(arm, front_y)
    bpy.context.view_layer.update()

    mins = Vector((1e9, 1e9, 1e9))
    maxs = Vector((-1e9, -1e9, -1e9))
    for m in meshes:
        for corner in m.bound_box:
            wc = m.matrix_world @ Vector(corner)
            mins.x, mins.y, mins.z = min(mins.x, wc.x), min(mins.y, wc.y), min(mins.z, wc.z)
            maxs.x, maxs.y, maxs.z = max(maxs.x, wc.x), max(maxs.y, wc.y), max(maxs.z, wc.z)

    height = maxs.z - mins.z
    center_z = (mins.z + maxs.z) * 0.51
    target = Vector((0.0, 0.0, center_z))

    dist = max(2.2, height * 1.65)
    cam.location = Vector((0.0, front_y * dist, center_z + 0.06))
    point_at(cam, target)

    key.location = Vector((1.5, front_y * 2.4, 2.3))
    point_at(key, target)
    fill.location = Vector((-1.8, front_y * 2.0, 1.5))
    point_at(fill, target)
    rim.location = Vector((0.2, -front_y * 2.1, 2.2))
    point_at(rim, target)

    out_png = PREVIEWS / f"{vrm_path.stem}.png"
    scene.render.filepath = str(out_png)
    bpy.ops.render.render(write_still=True)

    shape_keys = []
    for m in meshes:
        if m.data.shape_keys:
            shape_keys.extend([kb.name for kb in m.data.shape_keys.key_blocks])

    info = {
        "file": vrm_path.name,
        "height_m": round(height, 3),
        "front_y": front_y,
        "meshes": [m.name for m in meshes],
        "materials": [mat.name for mat in bpy.data.materials],
        "shape_key_count": len(shape_keys),
        "sample_shape_keys": shape_keys[:20],
    }
    print(f"OK {vrm_path.name}: h={height:.2f}m front_y={front_y} mats={len(info['materials'])} sk={len(shape_keys)}")
    return info


def main():
    vrms = sorted([p for p in POOL.glob("*.vrm") if p.stat().st_size > 100_000])
    inventory = []
    for p in vrms:
        try:
            inventory.append(inspect_and_render(p))
        except Exception as e:
            print(f"ERROR {p.name}: {e}")
    (POOL / "inventory.json").write_text(json.dumps(inventory, indent=2, ensure_ascii=False))
    print(f"FINISHED {len(inventory)}/{len(vrms)} models.")


if __name__ == "__main__":
    main()
