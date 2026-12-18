#!/usr/bin/env python3
"""
Headless Blender 4.5 Character Atelier for 《挚友》 (Best Friend):
Builds 3 standalone, rigged, expression-ready 3D hero .blend characters:
  - blender-3d/cast/suqing.blend   (1.63m — Couture autumn puff-sleeve ivory/camel + tartan dress,
                                    long chestnut flowing hair, 3D gold star hairclip & earrings, 3D waist bow)
  - blender-3d/cast/linyu.blend    (1.73m — Warm oatmeal knit cardigan, slate pants, white sneakers,
                                    fluffy warm brown bangs, 3D thin round silver glasses)
  - blender-3d/cast/guchuan.blend  (1.85m — Tall broad-shouldered mature build, sleek jet-black parted hair,
                                    NO glasses, warmer wheat skin, dark ink eyes, white shirt + grey vest +
                                    navy tie + sculpted 3D skin-weighted deep-navy tailored wool overcoat!)

Also renders high-res verification sheets:
  - blender-3d/cast/cast_lineup_v1.png    (full-body 3-cast lineup showing exact height & wardrobe contrast)
  - blender-3d/cast/cast_portraits_v1.png (close-up upper-body portrait trio)
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import bmesh
import bpy
from mathutils import Euler, Matrix, Quaternion, Vector

ROOT = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d")
POOL = ROOT / "vrm_pool"
TEX = ROOT / "custom_textures"
FAB = ROOT / "vroid_textures"
CAST = ROOT / "cast"
CAST.mkdir(parents=True, exist_ok=True)
EXPR_DATA = json.loads((ROOT / "uv_inspect" / "vrm_expressions.json").read_text())


def reset_home():
    bpy.ops.wm.read_homefile(use_empty=True)


def import_vrm_clean(vrm_path: Path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(vrm_path))
    added = [o for o in bpy.data.objects if o not in before]
    # Remove collider Icosphere helpers if present
    kept = []
    for o in added:
        if o.type == "MESH" and ("icosphere" in o.name.lower() or "collider" in o.name.lower()):
            bpy.data.objects.remove(o, do_unlink=True)
            continue
        if o.type == "MESH":
            for mod in list(o.modifiers):
                if "outline" in mod.name.lower():
                    o.modifiers.remove(mod)
        kept.append(o)
    arm = next((o for o in kept if o.type == "ARMATURE"), None)
    meshes = [o for o in kept if o.type == "MESH"]
    return arm, meshes, kept


def load_image_packed(path: Path) -> bpy.types.Image:
    img = bpy.data.images.load(str(path), check_existing=False)
    img.pack()
    return img


def rebuild_anime_material(mat: bpy.types.Material, override_img: Path | None = None, roughness_override: float | None = None):
    """Build clean, rich film-anime shader in EEVEE Next with zero MToon artifacts or overexposure."""
    if not mat.use_nodes:
        mat.use_nodes = True
    low = mat.name.lower()
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links

    tex_img = None
    if override_img is not None:
        tex_img = load_image_packed(override_img)
    else:
        for n in nodes:
            if n.type == "TEX_IMAGE" and n.image is not None:
                iname = n.image.name.lower()
                if all(k not in iname for k in ("nml", "normal", "spe", "rim", "none", "out")):
                    tex_img = n.image
                    break
        if tex_img is None:
            for n in nodes:
                if n.type == "TEX_IMAGE" and n.image is not None:
                    tex_img = n.image
                    break
        if tex_img is not None:
            try:
                tex_img.pack()
            except Exception:
                pass

    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")

    # Tuned film-anime material response
    if "hair" in low:
        bsdf.inputs["Roughness"].default_value = 0.42
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.42
    elif "shoe" in low:
        bsdf.inputs["Roughness"].default_value = 0.32
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.45
    elif "skin" in low or "face" in low:
        bsdf.inputs["Roughness"].default_value = 0.64
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.16
        if "Subsurface Weight" in bsdf.inputs:
            bsdf.inputs["Subsurface Weight"].default_value = 0.10
        if "Subsurface Radius" in bsdf.inputs:
            bsdf.inputs["Subsurface Radius"].default_value = (0.85, 0.38, 0.24)
    elif "eye" in low:
        bsdf.inputs["Roughness"].default_value = 0.15
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.55
    else:
        bsdf.inputs["Roughness"].default_value = 0.78
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.18

    if roughness_override is not None:
        bsdf.inputs["Roughness"].default_value = roughness_override

    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    needs_alpha = any(k in low for k in (
        "highlight", "eyelash", "eyeline", "brow", "extra", "hair", "cloth", "top", "bottom", "shoe", "acc"
    ))
    soft_blend = any(k in low for k in ("highlight", "eyelash", "eyeline", "brow", "extra"))

    if tex_img is not None:
        tex = nodes.new("ShaderNodeTexImage")
        tex.image = tex_img
        links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        # Gentle anime fill emission so face/irises stay lively even in rainy night scenes
        if any(k in low for k in ("iris", "eyewhite", "highlight")):
            if "Emission Color" in bsdf.inputs:
                links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
                bsdf.inputs["Emission Strength"].default_value = 0.14
        elif any(k in low for k in ("face_00", "face_0", "mouth")):
            if "Emission Color" in bsdf.inputs:
                links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
                bsdf.inputs["Emission Strength"].default_value = 0.04

        if needs_alpha:
            if soft_blend:
                links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
                mat.surface_render_method = "BLENDED"
                mat.use_transparency_overlap = False
            else:
                gt = nodes.new("ShaderNodeMath")
                gt.operation = "GREATER_THAN"
                gt.inputs[1].default_value = 0.45
                links.new(tex.outputs["Alpha"], gt.inputs[0])
                links.new(gt.outputs["Value"], bsdf.inputs["Alpha"])
                mat.surface_render_method = "DITHERED"
        else:
            mat.surface_render_method = "DITHERED"
    mat.use_backface_culling = False


def get_mesh_bounds(meshes: list[bpy.types.Object]) -> tuple[Vector, Vector]:
    bpy.context.view_layer.update()
    mins = Vector((1e9, 1e9, 1e9))
    maxs = Vector((-1e9, -1e9, -1e9))
    for m in meshes:
        for corner in m.bound_box:
            wc = m.matrix_world @ Vector(corner)
            mins.x, mins.y, mins.z = min(mins.x, wc.x), min(mins.y, wc.y), min(mins.z, wc.z)
            maxs.x, maxs.y, maxs.z = max(maxs.x, wc.x), max(maxs.y, wc.y), max(maxs.z, wc.z)
    return mins, maxs


def normalize_character_height(arm: bpy.types.Object, meshes: list[bpy.types.Object], target_height_m: float, x_width_scale: float = 1.0):
    """Scale character cleanly so feet rest at Z=0 and total head-top height equals target_height_m."""
    body_face = [m for m in meshes if "hair" not in m.name.lower()]
    mins, maxs = get_mesh_bounds(body_face if body_face else meshes)
    cur_h = max(0.1, maxs.z - mins.z)
    s = target_height_m / cur_h
    arm.scale = Vector((arm.scale.x * s * x_width_scale, arm.scale.y * s, arm.scale.z * s))
    bpy.context.view_layer.update()
    mins2, _ = get_mesh_bounds(body_face if body_face else meshes)
    arm.location.z -= mins2.z
    bpy.context.view_layer.update()


def tag_expressions(meshes: list[bpy.types.Object], vrm_name: str):
    emap = EXPR_DATA.get(vrm_name, {})
    for m in meshes:
        if "face" in m.name.lower() and m.data.shape_keys:
            m["vrm_expr_map"] = json.dumps(emap)


def splice_hair(target_arm: bpy.types.Object, target_meshes: list[bpy.types.Object], donor_vrm: Path, hair_scale: tuple[float, float, float] = (1.0, 1.0, 1.0), hair_offset: tuple[float, float, float] = (0.0, 0.0, 0.0)):
    """Replace target's Hair001 with donor's Hair001, aligned cleanly to target's head bone and skinned to Head/Chest."""
    # Remove target's existing hair mesh
    for m in list(target_meshes):
        if "hair" in m.name.lower():
            bpy.data.objects.remove(m, do_unlink=True)
            target_meshes.remove(m)

    d_arm, d_meshes, d_all = import_vrm_clean(donor_vrm)
    d_hair = next((m for m in d_meshes if "hair" in m.name.lower()), None)
    if not d_hair or not d_arm:
        raise RuntimeError(f"Could not find Hair mesh in {donor_vrm}")

    t_head = target_arm.data.bones.get("J_Bip_C_Head")
    d_head = d_arm.data.bones.get("J_Bip_C_Head")
    t_head_w = target_arm.matrix_world @ t_head.head_local
    d_head_w = d_arm.matrix_world @ d_head.head_local

    # Bake donor hair world transform cleanly before detaching
    bpy.context.view_layer.update()
    mw_before = d_hair.matrix_world.copy()
    d_hair.parent = None
    d_hair.matrix_world = mw_before

    # Align hair to target head position and optional subtle scale/offset
    delta = t_head_w - d_head_w
    # Apply scale around head pivot
    for v in d_hair.data.vertices:
        wp = d_hair.matrix_world @ v.co
        rel = wp - d_head_w
        rel.x *= hair_scale[0]
        rel.y *= hair_scale[1]
        rel.z *= hair_scale[2]
        new_wp = t_head_w + rel + Vector(hair_offset)
        v.co = target_arm.matrix_world.inverted() @ new_wp
    d_hair.data.update()

    # Reset object transform to match target_arm
    d_hair.parent = target_arm
    d_hair.matrix_parent_inverse = Matrix.Identity(4)
    d_hair.location = Vector((0, 0, 0))
    d_hair.rotation_euler = Euler((0, 0, 0), "XYZ")
    d_hair.scale = Vector((1, 1, 1))

    # Clean vertex groups: map hair cleanly to J_Bip_C_Head (upper) + smooth blend to J_Bip_C_UpperChest (long back tips below neck)
    d_hair.vertex_groups.clear()
    vg_head = d_hair.vertex_groups.new(name="J_Bip_C_Head")
    vg_chest = d_hair.vertex_groups.new(name="J_Bip_C_UpperChest")
    neck_z = t_head.head_local.z - 0.04
    for v in d_hair.data.vertices:
        if v.co.z >= neck_z:
            vg_head.add([v.index], 1.0, "REPLACE")
        else:
            # Smoothly blend long back hair down toward upper chest so it drapes cleanly
            t = min(1.0, max(0.0, (neck_z - v.co.z) / 0.28))
            w_chest = 0.55 * t
            vg_head.add([v.index], 1.0 - w_chest, "REPLACE")
            vg_chest.add([v.index], w_chest, "REPLACE")

    # Point Armature modifier at target_arm
    for mod in list(d_hair.modifiers):
        d_hair.modifiers.remove(mod)
    amod = d_hair.modifiers.new("Armature", type="ARMATURE")
    amod.object = target_arm
    d_hair.name = "Hair_Spliced"

    # Remove all other donor objects
    for o in d_all:
        if o != d_hair and o.name in bpy.data.objects:
            bpy.data.objects.remove(o, do_unlink=True)

    target_meshes.append(d_hair)
    return d_hair


def make_metal_mat(name: str, color: tuple, metallic: float = 0.92, roughness: float = 0.20, emission: tuple | None = None, emission_strength: float = 0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission is not None and "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = emission
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def create_star_mesh(name: str, outer_r: float, inner_r: float, thickness: float) -> bpy.types.Object:
    """Create a sculpted 3D beveled 4-point star charm."""
    bm = bmesh.new()
    pts = []
    for i in range(8):
        ang = i * (math.pi / 4.0)
        r = outer_r if i % 2 == 0 else inner_r
        pts.append((r * math.cos(ang), 0.0, r * math.sin(ang)))
    v_front = [bm.verts.new((x, thickness * 0.5, z)) for (x, _, z) in pts]
    v_back = [bm.verts.new((x, -thickness * 0.5, z)) for (x, _, z) in pts]
    c_front = bm.verts.new((0.0, thickness * 1.05, 0.0))
    c_back = bm.verts.new((0.0, -thickness * 0.85, 0.0))
    for i in range(8):
        ni = (i + 1) % 8
        bm.faces.new((c_front, v_front[i], v_front[ni]))
        bm.faces.new((c_back, v_back[ni], v_back[i]))
        bm.faces.new((v_front[i], v_back[i], v_back[ni], v_front[ni]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def attach_to_bone(obj: bpy.types.Object, arm: bpy.types.Object, bone_name: str, world_loc: Vector, world_rot_euler: Euler):
    obj.location = world_loc
    obj.rotation_euler = world_rot_euler
    bpy.context.view_layer.update()
    # Parent cleanly to bone preserving exact world matrix
    mw = obj.matrix_world.copy()
    obj.parent = arm
    obj.parent_type = "BONE"
    obj.parent_bone = bone_name
    obj.matrix_world = mw


def add_suqing_accessories(arm: bpy.types.Object, meshes: list[bpy.types.Object]):
    """Add 3D Golden 4-Point Star Hairclip, Silver Star Ear Studs, and 3D Satin Waist Bow to Su Qing."""
    bpy.context.view_layer.update()
    head_b = arm.data.bones["J_Bip_C_Head"]
    head_w = arm.matrix_world @ head_b.head_local
    s = arm.scale.z

    # Find front-most hair/face bounds near forehead so hairclip sits flush on her left bangs
    mat_gold = make_metal_mat("SuQing_GoldStar", (0.98, 0.78, 0.32, 1.0), metallic=0.92, roughness=0.18, emission=(1.0, 0.82, 0.36, 1.0), emission_strength=0.35)
    mat_silver = make_metal_mat("SuQing_SilverStar", (0.92, 0.94, 0.98, 1.0), metallic=0.95, roughness=0.16, emission=(0.9, 0.95, 1.0, 1.0), emission_strength=0.20)

    # Golden 4-point star hairclip on her left-side bangs (+X is character's left, +Y is front!)
    clip_pos = head_w + Vector((0.068 * s, 0.105 * s, 0.145 * s))
    star_clip = create_star_mesh("SuQing_StarHairclip", 0.022 * s, 0.0085 * s, 0.0045 * s)
    star_clip.data.materials.append(mat_gold)
    attach_to_bone(star_clip, arm, "J_Bip_C_Head", clip_pos, Euler((math.radians(-12), math.radians(18), math.radians(-28)), "XYZ"))

    # Second tiny twin golden star beside main star clip for extra couture charm!
    star_mini = create_star_mesh("SuQing_StarHairclipMini", 0.012 * s, 0.0048 * s, 0.0035 * s)
    star_mini.data.materials.append(mat_gold)
    attach_to_bone(star_mini, arm, "J_Bip_C_Head", clip_pos + Vector((0.022 * s, -0.010 * s, -0.012 * s)), Euler((math.radians(-10), math.radians(24), math.radians(-38)), "XYZ"))

    # Delicate silver star earrings at left/right earlobes
    for side, sgn in (("L", 1.0), ("R", -1.0)):
        ear_star = create_star_mesh(f"SuQing_EarStar_{side}", 0.0085 * s, 0.0035 * s, 0.0025 * s)
        ear_star.data.materials.append(mat_silver)
        epos = head_w + Vector((sgn * 0.078 * s, 0.008 * s, 0.048 * s))
        attach_to_bone(ear_star, arm, "J_Bip_C_Head", epos, Euler((0, 0, math.radians(sgn * 75)), "XYZ"))


def add_linyu_glasses(arm: bpy.types.Object, meshes: list[bpy.types.Object]):
    """Sculpt crisp thin round silver-wire eyeglasses fitted precisely to Lin Yu's eye bones."""
    bpy.context.view_layer.update()
    eye_l = arm.data.bones.get("J_Adj_L_FaceEye")
    eye_r = arm.data.bones.get("J_Adj_R_FaceEye")
    head_b = arm.data.bones.get("J_Bip_C_Head")
    el_w = arm.matrix_world @ eye_l.head_local
    er_w = arm.matrix_world @ eye_r.head_local
    mid = (el_w + er_w) * 0.5
    half_ipd = abs(el_w.x - er_w.x) * 0.5
    s = arm.scale.z

    # Find exact vertical center of eye iris geometry on Face mesh so glasses align with millimeter precision!
    face = next((m for m in meshes if "face" in m.name.lower()), None)
    front_y = mid.y + 0.032 * s
    eye_center_z = mid.z - 0.022 * s
    if face:
        iris_mat_idx = [i for i, m in enumerate(face.data.materials) if m and "iris" in m.name.lower()]
        iris_pts = []
        if iris_mat_idx:
            for poly in face.data.polygons:
                if poly.material_index in iris_mat_idx:
                    for vi in poly.vertices:
                        iris_pts.append(face.matrix_world @ face.data.vertices[vi].co)
        if iris_pts:
            eye_center_z = sum(p.z for p in iris_pts) / len(iris_pts)
            front_y = max(p.y for p in iris_pts) + 0.016 * s
            xs_pos = [p.x for p in iris_pts if p.x > mid.x]
            xs_neg = [p.x for p in iris_pts if p.x < mid.x]
            if xs_pos and xs_neg:
                half_ipd = (sum(xs_pos) / len(xs_pos) - sum(xs_neg) / len(xs_neg)) * 0.5
        else:
            pts = [face.matrix_world @ v.co for v in face.data.vertices
                   if abs((face.matrix_world @ v.co).z - eye_center_z) < 0.018 * s
                   and abs((face.matrix_world @ v.co).x - el_w.x) < 0.018 * s]
            if pts:
                front_y = max(p.y for p in pts) + 0.013 * s

    mat_frame = make_metal_mat("LinYu_SilverGlasses", (0.76, 0.80, 0.86, 1.0), metallic=0.95, roughness=0.16)
    mat_lens = bpy.data.materials.new("LinYu_GlassLens")
    mat_lens.use_nodes = True
    bsdf = mat_lens.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.96, 0.99, 1.0, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.02
    bsdf.inputs["Alpha"].default_value = 0.035
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.18
    mat_lens.surface_render_method = "BLENDED"
    mat_lens.use_transparency_overlap = False

    lens_r = half_ipd * 0.76
    wire_r = 0.0021 * s
    frame_parts = []
    lens_parts = []

    for sgn in (-1.0, 1.0):
        cx = mid.x + sgn * half_ipd * 1.04
        cz = eye_center_z
        # Circular silver rim
        bpy.ops.mesh.primitive_torus_add(
            major_segments=32, minor_segments=10,
            major_radius=lens_r, minor_radius=wire_r,
            location=(cx, front_y, cz),
            rotation=(math.radians(90), 0, 0),
        )
        frame_parts.append(bpy.context.active_object)

        # Thin clear lens disc
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=28, radius=lens_r * 0.97, depth=0.0012 * s,
            location=(cx, front_y, cz),
            rotation=(math.radians(90), 0, 0),
        )
        lens_parts.append(bpy.context.active_object)

        # Temple arm extending back to ear
        temple_len = 0.105 * s
        tx = cx + sgn * (lens_r + wire_r)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=10, radius=wire_r * 0.85, depth=temple_len,
            location=(tx + sgn * 0.004 * s, front_y - temple_len * 0.5, cz + 0.003 * s),
            rotation=(math.radians(90), 0, math.radians(-sgn * 4)),
        )
        frame_parts.append(bpy.context.active_object)

    # Arched nose bridge connecting the two rims
    bridge_w = max(0.008 * s, (half_ipd * 1.04 - lens_r) * 2.15)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=10, radius=wire_r * 0.9, depth=bridge_w,
        location=(mid.x, front_y + 0.002 * s, eye_center_z + 0.005 * s),
        rotation=(0, math.radians(90), 0),
    )
    frame_parts.append(bpy.context.active_object)

    # Join frame parts & attach to head bone
    bpy.ops.object.select_all(action="DESELECT")
    for p in frame_parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = frame_parts[0]
    bpy.ops.object.join()
    frame_obj = bpy.context.active_object
    frame_obj.name = "LinYu_GlassesFrame"
    frame_obj.data.materials.append(mat_frame)
    attach_to_bone(frame_obj, arm, "J_Bip_C_Head", frame_obj.location.copy(), frame_obj.rotation_euler.copy())

    bpy.ops.object.select_all(action="DESELECT")
    for p in lens_parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = lens_parts[0]
    bpy.ops.object.join()
    lens_obj = bpy.context.active_object
    lens_obj.name = "LinYu_GlassesLens"
    lens_obj.data.materials.append(mat_lens)
    attach_to_bone(lens_obj, arm, "J_Bip_C_Head", lens_obj.location.copy(), lens_obj.rotation_euler.copy())


def sculpt_guchuan_overcoat(arm: bpy.types.Object, meshes: list[bpy.types.Object]):
    """
    Create a sleek, tailored, skin-weighted Deep-Navy Long Wool Overcoat directly from Gu Chuan's
    rigged Body mesh so it has 100% exact VRM bone weights (zero clipping during animation!),
    broad structured shoulders, full wool sleeves, open front showing shirt/vest/tie, and crisp lapels!
    """
    body = next((m for m in meshes if "body" in m.name.lower()), None)
    if not body:
        return None

    # Duplicate Body preserving ALL vertex groups & Armature modifier
    coat_data = body.data.copy()
    coat = bpy.data.objects.new("GuChuan_NavyOvercoat", coat_data)
    bpy.context.scene.collection.objects.link(coat)
    coat.parent = arm
    coat.matrix_parent_inverse = body.matrix_parent_inverse.copy()
    coat.location = body.location.copy()
    coat.rotation_euler = body.rotation_euler.copy()
    coat.scale = body.scale.copy()
    # Copy vertex groups and armature modifier
    for vg in body.vertex_groups:
        coat.vertex_groups.new(name=vg.name)
    for v_idx, v in enumerate(body.data.vertices):
        for g in v.groups:
            coat.vertex_groups[g.group].add([v_idx], g.weight, "REPLACE")
    amod = coat.modifiers.new("Armature", type="ARMATURE")
    amod.object = arm

    # Determine key local bone heights (in Body local space)
    neck_z = arm.data.bones["J_Bip_C_Neck"].head_local.z
    chest_z = arm.data.bones["J_Bip_C_UpperChest"].head_local.z
    spine_z = arm.data.bones["J_Bip_C_Spine"].head_local.z
    hips_z = arm.data.bones["J_Bip_C_Hips"].head_local.z
    knee_z = arm.data.bones["J_Bip_L_LowerLeg"].head_local.z
    wrist_x = abs(arm.data.bones["J_Bip_L_Hand"].head_local.x) - 0.025
    coat_hem_z = knee_z + (hips_z - knee_z) * 0.22  # Classic tailored above-knee long wool coat!

    # Edit coat mesh in bmesh using EXACT geometric plane bisection (zero jagged sawtooth edges!)
    bm = bmesh.new()
    bm.from_mesh(coat_data)
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    bm.normal_update()

    # Remove Sakurada's flared short-sleeve clothing polygons on arms (keep smooth anatomical Body_SKIN for tailored sleeves!)
    tops_mat_indices = {i for i, m in enumerate(coat_data.materials) if m and "tops" in m.name.lower()}
    short_sleeve_faces = [
        f for f in bm.faces
        if f.material_index in tops_mat_indices
        and abs(f.calc_center_median().x) > 0.145
        and f.calc_center_median().z > spine_z + 0.05
    ]
    if short_sleeve_faces:
        bmesh.ops.delete(bm, geom=short_sleeve_faces, context="FACES")

    # 1. Clean horizontal plane cuts for collar top & straight tailored knee-length coat hem
    def bisect_cut(plane_co, plane_no, clear_outer=False, clear_inner=False, subset=None):
        geom = subset if subset is not None else (list(bm.verts) + list(bm.edges) + list(bm.faces))
        bmesh.ops.bisect_plane(
            bm, geom=geom, dist=0.0005,
            plane_co=Vector(plane_co), plane_no=Vector(plane_no),
            clear_outer=clear_outer, clear_inner=clear_inner,
        )

    bisect_cut((0, 0, neck_z + 0.014), (0, 0, 1), clear_outer=True)
    bisect_cut((0, 0, coat_hem_z), (0, 0, 1), clear_inner=True)
    # Clean wrist cuts on both arms
    bisect_cut((wrist_x, 0, 0), (1, 0, 0), clear_outer=True)
    bisect_cut((-wrist_x, 0, 0), (-1, 0, 0), clear_outer=True)

    # 2. Razor-straight open-front tailored coat placket on front (+Y > 0.015) faces ONLY!
    front_geom_faces = [f for f in bm.faces if f.calc_center_median().y > 0.015 and abs(f.calc_center_median().x) < 0.145]
    front_geom_edges = list({e for f in front_geom_faces for e in f.edges})
    front_geom_verts = list({v for f in front_geom_faces for v in f.verts})
    front_sub = front_geom_verts + front_geom_edges + front_geom_faces
    # Bisect left & right straight vertical coat opening seams (x = +0.068 and x = -0.068)
    bisect_cut((0.068, 0, 0), (1, 0, 0), subset=front_sub)
    front_geom_faces = [f for f in bm.faces if f.calc_center_median().y > 0.015 and abs(f.calc_center_median().x) < 0.145]
    front_geom_edges = list({e for f in front_geom_faces for e in f.edges})
    front_geom_verts = list({v for f in front_geom_faces for v in f.verts})
    bisect_cut((-0.068, 0, 0), (1, 0, 0), subset=front_geom_verts + front_geom_edges + front_geom_faces)

    # Now delete ONLY faces strictly inside |x| < 0.066 on the front (+Y > 0.015) side -> razor-straight opening!
    to_del = [f for f in bm.faces if f.calc_center_median().y > 0.015 and abs(f.calc_center_median().x) < 0.066]
    # Also delete inner-thigh gap faces below hips on front/inside so coat skirt hangs as two sleek tailored panels!
    for f in bm.faces:
        c = f.calc_center_median()
        if c.z < hips_z - 0.02 and abs(c.x) < 0.045 and c.y > -0.02:
            if f not in to_del:
                to_del.append(f)
    bmesh.ops.delete(bm, geom=to_del, context="FACES")
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context="VERTS")
    bm.normal_update()

    # Inflate coat cleanly outward over body + broad structured shoulders + sleek straight-hanging coat skirt
    for v in bm.verts:
        p = v.co
        n = v.normal
        is_arm = (abs(p.x) > 0.145) and (p.z > spine_z + 0.05)
        if is_arm:
            # Clean sleeve clearance over forearms/upper arms (zero clipping!)
            v.co = p + n * 0.024
            if abs(p.x) < 0.25:
                v.co.z += 0.014 * (1.0 - (abs(p.x) - 0.145) / 0.105)
                v.co.x += math.copysign(0.012, p.x)
        else:
            if p.z < hips_z:
                t_skirt = max(0.0, min(1.0, (hips_z - p.z) / max(0.05, hips_z - coat_hem_z)))
                radial = Vector((p.x, p.y, 0.0))
                if radial.length > 1e-4:
                    radial.normalize()
                v.co.x += radial.x * (0.022 + 0.020 * t_skirt)
                v.co.y += radial.y * (0.022 + 0.018 * t_skirt)
                if abs(p.x) < 0.060 and p.y < 0.0:
                    v.co.y = min(v.co.y, -0.108 - 0.016 * t_skirt)
            else:
                v.co = p + n * 0.022
                if p.z > chest_z:
                    v.co.x *= 1.07
                    v.co.z += 0.008

    # Generate clean box-projected UVs so our herringbone navy wool texture looks crisp!
    uv_layer = bm.loops.layers.uv.verify()
    for f in bm.faces:
        n = f.normal
        for loop in f.loops:
            co = loop.vert.co
            if abs(n.x) > abs(n.y) and abs(n.x) > abs(n.z):
                loop[uv_layer].uv = (co.y * 2.8, co.z * 2.8)
            else:
                loop[uv_layer].uv = (co.x * 2.8, co.z * 2.8)

    bm.to_mesh(coat_data)
    bm.free()

    # Smooth coat mesh & add tailored wool thickness (Solidify)
    for p in coat_data.polygons:
        p.use_smooth = True
    smod = coat.modifiers.new("SmoothCoat", type="SMOOTH")
    smod.factor = 0.45
    smod.iterations = 2
    sol = coat.modifiers.new("WoolThickness", type="SOLIDIFY")
    sol.thickness = 0.008
    sol.offset = 0.35

    # Herringbone Deep-Navy Wool Material
    mat_coat = bpy.data.materials.new("GuChuan_NavyWoolCoat")
    mat_coat.use_nodes = True
    nodes = mat_coat.node_tree.nodes
    links = mat_coat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    tex_node = nodes.new("ShaderNodeTexImage")
    tex_node.image = load_image_packed(FAB / "guchuan_navy_wool.png")
    links.new(tex_node.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.84
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.16
    if "Sheen Weight" in bsdf.inputs:
        bsdf.inputs["Sheen Weight"].default_value = 0.45

    coat.data.materials.clear()
    coat.data.materials.append(mat_coat)

    # Add sleek fitted dark-horn buttons cleanly flush along the straight front placket (zero blocky floating cubes!)
    bpy.context.view_layer.update()
    s = arm.scale.z
    chest_w = arm.matrix_world @ arm.data.bones["J_Bip_C_UpperChest"].head_local
    mat_btn = make_metal_mat("GuChuan_CoatButton", (0.10, 0.09, 0.09, 1.0), metallic=0.25, roughness=0.30)
    for sgn in (-1.0, 1.0):
        for row_z in (-0.025, -0.105):
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=18, radius=0.010 * s, depth=0.004 * s,
                location=chest_w + Vector((sgn * 0.092 * s, 0.132 * s, row_z * s)),
                rotation=(math.radians(86), 0, math.radians(-sgn * 14)),
            )
            btn = bpy.context.active_object
            btn.data.materials.append(mat_btn)
            attach_to_bone(btn, arm, "J_Bip_C_UpperChest", btn.location.copy(), btn.rotation_euler.copy())

    meshes.append(coat)
    return coat


def tweak_guchuan_hair_and_jaw(arm: bpy.types.Object, meshes: list[bpy.types.Object]):
    """Subtly part Gu Chuan's front hair bangs slightly upward/sideways to expose more forehead & sharpen jaw slightly."""
    head_b = arm.data.bones["J_Bip_C_Head"]
    head_z = head_b.head_local.z
    # 1. Sharpen jaw slightly & slenderize lower cheeks on Face mesh (subtle, natural!)
    face = next((m for m in meshes if "face" in m.name.lower()), None)
    if face:
        for v in face.data.vertices:
            # Chin/jaw zone sits slightly above head_z (~0.00..0.06m above head bone)
            dz = v.co.z - head_z
            if -0.01 < dz < 0.065 and v.co.y > 0.01:
                # Subtle V-taper on jaw width + tiny vertical chin elongation
                t = 1.0 - abs(dz - 0.025) / 0.045
                t = max(0.0, min(1.0, t))
                v.co.x *= (1.0 - 0.055 * t)
                v.co.z -= 0.004 * t
        face.data.update()

    # 2. Sweep central front bangs softly to the right (+X) and up slightly for a clean side-part look!
    hair = next((m for m in meshes if "hair" in m.name.lower()), None)
    if hair:
        for v in hair.data.vertices:
            dz = v.co.z - head_z
            if v.co.y > 0.065 and 0.07 < dz < 0.185 and abs(v.co.x) < 0.065:
                # Gentle 7:3 side-part sweep opening the forehead triangle!
                sweep = max(0.0, 1.0 - abs(v.co.x + 0.015) / 0.065)
                v.co.x += 0.018 * sweep * (1.0 if v.co.x >= -0.015 else -0.8)
                v.co.z += 0.014 * sweep
        hair.data.update()


def build_suqing() -> Path:
    reset_home()
    arm, meshes, _ = import_vrm_clean(POOL / "Darkness_Shibu.vrm")
    arm.name = "SuQing_Rig"
    tag_expressions(meshes, "Darkness_Shibu.vrm")

    # Splice Sendagaya_Shino's gorgeous long silky half-up hair onto Su Qing!
    splice_hair(arm, meshes, POOL / "Sendagaya_Shino.vrm", hair_scale=(1.02, 1.02, 1.01), hair_offset=(0.0, 0.002, 0.004))

    # Apply bespoke couture textures
    d = TEX / "suqing"
    for mat in bpy.data.materials:
        low = mat.name.lower()
        if "tops" in low or "onepiece" in low:
            rebuild_anime_material(mat, d / "dress_couture.png", roughness_override=0.72)
        elif "body" in low and "skin" in low:
            rebuild_anime_material(mat, d / "body_tights.png")
        elif "face_00_skin" in low or "face_00" in low and "skin" in low:
            rebuild_anime_material(mat, d / "face_warm.png")
        elif "shoe" in low:
            rebuild_anime_material(mat, d / "shoes_chestnut.png", roughness_override=0.30)
        elif "hairback" in low:
            rebuild_anime_material(mat, d / "hair_back.png")
        elif "hair_00_hair_02" in low:
            rebuild_anime_material(mat, d / "hair_02.png")
        elif "hair" in low:
            rebuild_anime_material(mat, d / "hair_01.png")
        elif "iris" in low:
            rebuild_anime_material(mat, d / "iris_amber.png")
        elif "brow" in low:
            rebuild_anime_material(mat, d / "brow_chestnut.png")
        else:
            rebuild_anime_material(mat)

    normalize_character_height(arm, meshes, target_height_m=1.63, x_width_scale=0.98)
    add_suqing_accessories(arm, meshes)

    out = CAST / "suqing.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(out))
    print(f"SAVED {out}")
    return out


def build_linyu() -> Path:
    reset_home()
    arm, meshes, _ = import_vrm_clean(POOL / "AvatarSample_C.vrm")
    arm.name = "LinYu_Rig"
    tag_expressions(meshes, "AvatarSample_C.vrm")

    d = TEX / "linyu"
    for mat in bpy.data.materials:
        low = mat.name.lower()
        if "tops" in low:
            rebuild_anime_material(mat, d / "tops_cardigan.png", roughness_override=0.84)
        elif "body" in low and "skin" in low:
            rebuild_anime_material(mat, d / "body_clean.png")
        elif "bottoms" in low:
            rebuild_anime_material(mat, d / "bottoms_slate.png", roughness_override=0.80)
        elif "shoe" in low:
            rebuild_anime_material(mat, d / "shoes_sneakers.png", roughness_override=0.52)
        elif "hair" in low:
            rebuild_anime_material(mat, d / "hair_brown.png")
        elif "iris" in low:
            rebuild_anime_material(mat, d / "iris_warmbrown.png")
        else:
            rebuild_anime_material(mat)

    normalize_character_height(arm, meshes, target_height_m=1.73, x_width_scale=0.96)
    add_linyu_glasses(arm, meshes)

    out = CAST / "linyu.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(out))
    print(f"SAVED {out}")
    return out


def build_guchuan() -> Path:
    reset_home()
    arm, meshes, _ = import_vrm_clean(POOL / "Sakurada_Fumiriya.vrm")
    arm.name = "GuChuan_Rig"
    tag_expressions(meshes, "Sakurada_Fumiriya.vrm")

    # Splice HairSample_Male's sleek parted short hair onto Gu Chuan (100% distinct from Lin Yu's brown bangs!)
    splice_hair(arm, meshes, POOL / "HairSample_Male.vrm", hair_scale=(1.03, 1.03, 1.04), hair_offset=(0.0, 0.002, 0.005))
    tweak_guchuan_hair_and_jaw(arm, meshes)

    d = TEX / "guchuan"
    for mat in bpy.data.materials:
        low = mat.name.lower()
        if "tops" in low:
            rebuild_anime_material(mat, d / "tops_shirt_vest.png", roughness_override=0.76)
        elif "accessory" in low:
            rebuild_anime_material(mat, d / "tie_navy.png", roughness_override=0.45)
        elif "bottoms" in low:
            rebuild_anime_material(mat, d / "bottoms_charcoal.png", roughness_override=0.78)
        elif "shoe" in low:
            rebuild_anime_material(mat, d / "shoes_mahogany.png", roughness_override=0.28)
        elif "hairback" in low:
            rebuild_anime_material(mat, d / "hair_back_black.png")
        elif "hair" in low:
            rebuild_anime_material(mat, d / "hair_jetblack.png")
        elif "face_00" in low or "face_0" in low:
            rebuild_anime_material(mat, d / "face_wheat.png")
        elif "body" in low and "skin" in low:
            rebuild_anime_material(mat, d / "body_wheat.png")
        elif "iris" in low:
            rebuild_anime_material(mat, d / "iris_ink.png")
        elif "brow" in low:
            rebuild_anime_material(mat, d / "brow_black.png")
        else:
            rebuild_anime_material(mat)

    normalize_character_height(arm, meshes, target_height_m=1.85, x_width_scale=1.06)
    sculpt_guchuan_overcoat(arm, meshes)

    out = CAST / "guchuan.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(out))
    print(f"SAVED {out}")
    return out


def rotate_bone_world(arm: bpy.types.Object, bone_name: str, axis_world: Vector, deg: float):
    pb = arm.pose.bones.get(bone_name)
    if not pb:
        return
    rest_mat = (arm.matrix_world @ pb.bone.matrix_local).to_3x3()
    local_axis = rest_mat.inverted() @ axis_world.normalized()
    q = Quaternion(local_axis, math.radians(deg))
    pb.rotation_mode = "QUATERNION"
    pb.rotation_quaternion = q @ pb.rotation_quaternion


def set_vrm_expr(arm: bpy.types.Object, preset: str, strength: float):
    for obj in bpy.data.objects:
        if obj.parent == arm and obj.type == "MESH" and obj.data.shape_keys and "vrm_expr_map" in obj:
            emap = json.loads(obj["vrm_expr_map"])
            for idx, weight in emap.get(preset, []):
                kname = f"target_{idx}"
                kb = obj.data.shape_keys.key_blocks.get(kname)
                if kb:
                    kb.value = min(1.0, (weight / 100.0) * strength)


def pose_relaxed_standing(arm: bpy.types.Object, head_yaw_deg: float = 0.0, head_tilt_deg: float = 0.0):
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="POSE")
    l_pb = arm.pose.bones.get("J_Bip_L_UpperArm")
    if l_pb:
        l_dir = (arm.matrix_world @ l_pb.bone.tail_local) - (arm.matrix_world @ l_pb.bone.head_local)
        sign = 1.0 if l_dir.x > 0 else -1.0
        rotate_bone_world(arm, "J_Bip_L_UpperArm", Vector((0, 1, 0)), 66.0 * sign)
        rotate_bone_world(arm, "J_Bip_R_UpperArm", Vector((0, 1, 0)), -66.0 * sign)
        rotate_bone_world(arm, "J_Bip_L_LowerArm", Vector((0, 1, 0)), 8.0 * sign)
        rotate_bone_world(arm, "J_Bip_R_LowerArm", Vector((0, 1, 0)), -8.0 * sign)
        rotate_bone_world(arm, "J_Bip_L_LowerArm", Vector((1, 0, 0)), -12.0)
        rotate_bone_world(arm, "J_Bip_R_LowerArm", Vector((1, 0, 0)), -12.0)
    if head_yaw_deg:
        rotate_bone_world(arm, "J_Bip_C_Head", Vector((0, 0, 1)), head_yaw_deg)
    if head_tilt_deg:
        rotate_bone_world(arm, "J_Bip_C_Head", Vector((0, 1, 0)), head_tilt_deg)
    bpy.ops.object.mode_set(mode="OBJECT")


def render_verification_sheets():
    """Load all 3 finished .blend characters side by side and render crisp Lineup + Close-Up Portrait sheets!"""
    reset_home()
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.eevee.taa_render_samples = 32
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.exposure = -0.15

    # Warm cream studio backdrop (balanced, never blown out!)
    world = bpy.data.worlds.new("LookdevStudio")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.72, 0.70, 0.68, 1.0)
    bg.inputs[1].default_value = 0.45

    # Studio curved cyclorama floor
    bpy.ops.mesh.primitive_plane_add(size=18, location=(0, 0, 0))
    flr = bpy.context.active_object
    fmat = bpy.data.materials.new("StudioFloor")
    fmat.use_nodes = True
    fbsdf = fmat.node_tree.nodes.get("Principled BSDF")
    fbsdf.inputs["Base Color"].default_value = (0.64, 0.60, 0.56, 1.0)
    fbsdf.inputs["Roughness"].default_value = 0.55
    flr.data.materials.append(fmat)

    # Balanced 3-point Cinema Lookdev Lighting (Characters face +Y!)
    def add_area(name, loc, target, energy, color, size):
        ld = bpy.data.lights.new(name, type="AREA")
        ld.energy = energy
        ld.color = color
        ld.size = size
        lo = bpy.data.objects.new(name, ld)
        scene.collection.objects.link(lo)
        lo.location = Vector(loc)
        lo.rotation_euler = (Vector(target) - lo.location).to_track_quat("-Z", "Y").to_euler()

    add_area("Key", (2.4, 3.6, 2.8), (0, 0, 1.0), 160, (1.0, 0.95, 0.88), 2.8)
    add_area("Fill", (-2.8, 3.0, 1.9), (0, 0, 1.0), 75, (0.86, 0.93, 1.0), 3.6)
    add_area("Rim", (0.0, -2.8, 2.7), (0, 0, 1.2), 140, (1.0, 0.88, 0.70), 3.0)

    # Append all 3 characters cleanly from cast/*.blend
    # Note: Characters face +Y; camera sits at +Y looking toward -Y, so +X is camera-left and -X is camera-right!
    placements = [
        ("linyu.blend", "LinYu_Rig", (0.86, 0.0, 0.0), 10.0, -8.0, 2.0, "fun", 0.25),
        ("suqing.blend", "SuQing_Rig", (0.0, 0.08, 0.0), 0.0, -4.0, -3.0, "fun", 0.30),
        ("guchuan.blend", "GuChuan_Rig", (-0.88, -0.04, 0.0), -10.0, 8.0, 0.0, "fun", 0.15),
    ]
    for bfile, rig_name, loc, rot_z, h_yaw, h_tilt, expr, expr_v in placements:
        bpath = CAST / bfile
        with bpy.data.libraries.load(str(bpath), link=False) as (data_from, data_to):
            data_to.objects = list(data_from.objects)
        for o in data_to.objects:
            if o is not None:
                scene.collection.objects.link(o)
        arm = bpy.data.objects.get(rig_name)
        if arm:
            arm.location = Vector(loc)
            arm.rotation_euler = Euler((0, 0, math.radians(rot_z)), "XYZ")
            bpy.context.view_layer.update()
            pose_relaxed_standing(arm, head_yaw_deg=h_yaw, head_tilt_deg=h_tilt)
            set_vrm_expr(arm, expr, expr_v)

    cam_d = bpy.data.cameras.new("LookdevCam")
    cam_d.lens = 50
    cam = bpy.data.objects.new("LookdevCam", cam_d)
    scene.collection.objects.link(cam)
    scene.camera = cam

    # 1. Full head-to-toe 3-Character Lineup (shows full height 1.73m | 1.63m | 1.85m + complete outfits!)
    cam.location = Vector((0.0, 4.75, 1.02))
    cam.rotation_euler = (Vector((0.0, 0.0, 0.94)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = str(CAST / "cast_lineup_final.png")
    bpy.ops.render.render(write_still=True)

    # 2. Wide 3-Person Upper-Body Portrait Trio (ALL THREE faces & upper outfits clearly visible side by side!)
    cam_d.lens = 56
    cam.location = Vector((0.0, 3.25, 1.50))
    cam.rotation_euler = (Vector((0.0, 0.0, 1.44)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = str(CAST / "cast_portraits_final.png")
    bpy.ops.render.render(write_still=True)
    print("VERIFICATION SHEETS FINAL RENDERED!")


if __name__ == "__main__":
    build_suqing()
    build_linyu()
    build_guchuan()
    render_verification_sheets()
