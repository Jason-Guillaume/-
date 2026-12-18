#!/usr/bin/env python3
"""
《挚友》Cinema-Grade 3D Rainy-Night 07 Streetlamp Scene & 10-Second Continuous Acting Demo (300 frames @ 30fps):
  - Cut 1 (f1..105):   Lin Yu & Su Qing sharing a clear 3D umbrella under glowing Lamp 07 (breathing, blinking, warm smiles, coffee cup)
  - Cut 2 (f106..205): Gu Chuan (1.85m, navy overcoat, dark-green umbrella) walks smoothly in with animated stride & greets Su Qing
  - Cut 3 (f206..300): Intimate bokeh close-up pull-back on Lin Yu beneath Lamp 07 as his smile softly transitions to quiet acceptance

Usage:
  # Fast 3-keyframe visual verification (~12s):
  /Applications/Blender.app/Contents/MacOS/Blender -b -P build_cinema_3d_demo.py -- --check
  # Full 300-frame 1080p render (~3-5 min):
  /Applications/Blender.app/Contents/MacOS/Blender -b -P build_cinema_3d_demo.py -- --render
"""
from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Euler, Matrix, Quaternion, Vector

ROOT = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d")
CAST = ROOT / "cast"
RENDERS = ROOT / "renders"
FRAMES_DIR = RENDERS / "cinema_demo_frames"
CHECKS_DIR = RENDERS / "cinema_demo_checks"
FRAMES_DIR.mkdir(parents=True, exist_ok=True)
CHECKS_DIR.mkdir(parents=True, exist_ok=True)
BLEND_OUT = ROOT / "zhiyou_cinema_3d_demo.blend"

SIDEWALK_Z = 0.16


def parse_mode() -> str:
    argv = sys.argv
    if "--" in argv:
        extra = argv[argv.index("--") + 1 :]
        if "--render" in extra:
            return "render"
    return "check"


def make_mat(
    name: str,
    color: tuple,
    roughness: float = 0.5,
    metallic: float = 0.0,
    emission: tuple | None = None,
    emission_strength: float = 0.0,
    alpha: float = 1.0,
    specular: float = 0.5,
    blended: bool = False,
):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = specular
    if emission is not None and "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = emission
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        if blended:
            mat.surface_render_method = "BLENDED"
            mat.use_transparency_overlap = False
    return mat


def make_wet_asphalt_mat():
    mat = bpy.data.materials.new("CinemaWetAsphalt")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.022, 0.026, 0.036, 1.0)
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.80
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.85
        bsdf.inputs["Coat Roughness"].default_value = 0.04

    tc = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.2
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.6

    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.38
    ramp.color_ramp.elements[0].color = (0.025, 0.025, 0.025, 1.0)
    ramp.color_ramp.elements[1].position = 0.66
    ramp.color_ramp.elements[1].color = (0.42, 0.42, 0.42, 1.0)

    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.09
    links.new(tc.outputs["Object"], noise.inputs["Vector"])
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Roughness"])
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_wet_tile_sidewalk_mat():
    mat = bpy.data.materials.new("WetTiledSidewalk")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.72
        bsdf.inputs["Coat Roughness"].default_value = 0.08

    tc = nodes.new("ShaderNodeTexCoord")
    brick = nodes.new("ShaderNodeTexBrick")
    brick.offset = 0.5
    brick.inputs["Scale"].default_value = 14.0
    brick.inputs["Mortar Size"].default_value = 0.018
    brick.inputs["Color1"].default_value = (0.11, 0.115, 0.135, 1.0)
    brick.inputs["Color2"].default_value = (0.145, 0.142, 0.158, 1.0)
    brick.inputs["Mortar"].default_value = (0.04, 0.045, 0.055, 1.0)

    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.6
    noise.inputs["Detail"].default_value = 5.0
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = (0.06, 0.06, 0.06, 1.0)
    ramp.color_ramp.elements[1].position = 0.72
    ramp.color_ramp.elements[1].color = (0.35, 0.35, 0.35, 1.0)

    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.08
    links.new(tc.outputs["Object"], brick.inputs["Vector"])
    links.new(tc.outputs["Object"], noise.inputs["Vector"])
    links.new(brick.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(brick.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Roughness"])
    return mat


def add_box(name, loc, scale, mat, rot_deg=(0, 0, 0), bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=[math.radians(a) for a in rot_deg])
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(mat)
    if bevel > 0:
        b = o.modifiers.new("Bevel", type="BEVEL")
        b.width = bevel
        b.segments = 2
    return o


def build_rainy_street_environment():
    """Build Makoto Shinkai / Donghua 3D Rainy-Night 07 Streetlamp corner with bus shelter, 24H shop, ginkgo tree & bokeh."""
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.fps = 30
    scene.frame_start = 1
    scene.frame_end = 300

    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Punchy"
    except Exception:
        pass
    scene.view_settings.exposure = 0.15

    if hasattr(scene, "eevee"):
        scene.eevee.taa_render_samples = 24
        scene.eevee.use_raytracing = True
        scene.eevee.use_volumetric_shadows = True
        scene.eevee.volumetric_tile_size = "4"
        scene.eevee.volumetric_end = 42.0

    # Deep Indigo-Teal Rainy Night Sky + Soft Atmospheric Mist
    world = bpy.data.worlds.new("CinemaRainyNight")
    scene.world = world
    world.use_nodes = True
    wn = world.node_tree.nodes
    wl = world.node_tree.links
    wn.clear()
    w_out = wn.new("ShaderNodeOutputWorld")
    w_bg = wn.new("ShaderNodeBackground")
    w_bg.inputs["Color"].default_value = (0.025, 0.042, 0.082, 1.0)
    w_bg.inputs["Strength"].default_value = 1.05
    w_vol = wn.new("ShaderNodeVolumeScatter")
    w_vol.inputs["Color"].default_value = (0.58, 0.72, 0.92, 1.0)
    w_vol.inputs["Density"].default_value = 0.018
    w_vol.inputs["Anisotropy"].default_value = 0.68
    wl.new(w_bg.outputs["Background"], w_out.inputs["Surface"])
    wl.new(w_vol.outputs["Volume"], w_out.inputs["Volume"])

    # Materials palette
    mat_road = make_wet_asphalt_mat()
    mat_sidewalk = make_wet_tile_sidewalk_mat()
    mat_curb = make_mat("StoneCurb", (0.20, 0.21, 0.24, 1.0), roughness=0.28)
    mat_iron = make_mat("DarkCastIron", (0.045, 0.052, 0.068, 1.0), roughness=0.30, metallic=0.88)
    mat_wood = make_mat("WarmOakBench", (0.30, 0.16, 0.075, 1.0), roughness=0.28)
    mat_glass = make_mat("ShelterGlass", (0.72, 0.86, 0.96, 1.0), roughness=0.06, alpha=0.22, specular=0.85, blended=True)
    mat_bulb = make_mat("Lamp07Glow", (1.0, 0.88, 0.56, 1.0), roughness=0.10, emission=(1.0, 0.72, 0.30, 1.0), emission_strength=32.0)
    mat_plaque = make_mat("Plate07", (0.86, 0.81, 0.72, 1.0), roughness=0.35)
    mat_lightbox = make_mat("RouteLightbox", (0.96, 0.86, 0.68, 1.0), roughness=0.35, emission=(1.0, 0.80, 0.48, 1.0), emission_strength=1.55)
    mat_bldg_a = make_mat("FacadeSlate", (0.09, 0.11, 0.16, 1.0), roughness=0.78)
    mat_bldg_b = make_mat("FacadeWarmBrick", (0.14, 0.12, 0.13, 1.0), roughness=0.80)
    mat_curtain_warm = make_mat("CurtainWarm", (1.0, 0.84, 0.58, 1.0), roughness=0.6, emission=(1.0, 0.74, 0.38, 1.0), emission_strength=2.2)
    mat_curtain_cool = make_mat("CurtainSoftBlue", (0.72, 0.86, 1.0, 1.0), roughness=0.6, emission=(0.56, 0.76, 1.0, 1.0), emission_strength=1.5)
    mat_shop_warm = make_mat("Shop24HGlow", (1.0, 0.94, 0.82, 1.0), roughness=0.2, emission=(1.0, 0.88, 0.66, 1.0), emission_strength=4.2)
    mat_awning_teal = make_mat("AwningTeal", (0.12, 0.42, 0.46, 1.0), roughness=0.45, emission=(0.08, 0.36, 0.42, 1.0), emission_strength=1.6)
    mat_awning_cream = make_mat("AwningCream", (0.94, 0.90, 0.82, 1.0), roughness=0.45, emission=(0.95, 0.86, 0.70, 1.0), emission_strength=1.8)
    mat_zebra = make_mat("ZebraWhite", (0.64, 0.68, 0.74, 1.0), roughness=0.14)
    mat_trunk = make_mat("GinkgoBark", (0.12, 0.09, 0.07, 1.0), roughness=0.85)
    mat_ginkgo_gold = make_mat("GinkgoGold", (0.76, 0.52, 0.10, 1.0), roughness=0.48, emission=(0.42, 0.24, 0.04, 1.0), emission_strength=0.18)
    mat_ginkgo_amber = make_mat("GinkgoAmber", (0.62, 0.34, 0.07, 1.0), roughness=0.52)

    # 1. Ground: Wet Reflective Street + Tiled Raised Sidewalk + Beveled Curbstones
    bpy.ops.mesh.primitive_plane_add(size=56, location=(0, 2, 0))
    road = bpy.context.active_object
    road.name = "WetRoad"
    road.data.materials.append(mat_road)

    add_box("Sidewalk", (0, -2.5, SIDEWALK_Z * 0.5), (44.0, 5.4, SIDEWALK_Z), mat_sidewalk)
    # Beveled curb stones along y = +0.20 (street is +Y, sidewalk & bus shelter are -Y, characters face +Y toward camera!)
    for cx in range(-12, 13):
        add_box(f"Curb_{cx}", (cx * 1.02, 0.22, SIDEWALK_Z * 0.52), (0.98, 0.22, SIDEWALK_Z * 1.04), mat_curb, bevel=0.015)

    # Zebra stripes on wet foreground street (+Y = 1.8)
    for zi in range(-4, 5):
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(zi * 1.25 - 3.8, 2.2, 0.005))
        zobj = bpy.context.active_object
        zobj.scale = (0.52, 2.2, 1.0)
        zobj.data.materials.append(mat_zebra)

    # 2. Hero 07 Vintage Streetlamp (x = 1.45, y = -0.35 — camera-left when camera looks from +Y toward -Y!)
    lx, ly = 1.45, -0.35
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.12, depth=0.72, location=(lx, ly, SIDEWALK_Z + 0.36))
    bpy.context.active_object.data.materials.append(mat_iron)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.048, depth=3.45, location=(lx, ly, SIDEWALK_Z + 1.85))
    bpy.context.active_object.data.materials.append(mat_iron)

    # Graceful curved bracket reaching toward (-X) over the characters!
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.38, minor_radius=0.032,
        location=(lx - 0.36, ly, SIDEWALK_Z + 3.55),
        rotation=(math.radians(90), 0, 0),
    )
    bpy.context.active_object.data.materials.append(mat_iron)

    # Vintage 6-sided glowing lantern head (Z ~ 3.45m, beautifully visible in wide & medium shots!)
    head_pos = Vector((lx - 0.72, ly, SIDEWALK_Z + 3.28))
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.25, radius2=0.05, depth=0.22, location=head_pos + Vector((0, 0, 0.22)))
    bpy.context.active_object.data.materials.append(mat_iron)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.145, depth=0.32, location=head_pos)
    bulb = bpy.context.active_object
    bulb.name = "Lamp07Bulb"
    bulb.data.materials.append(mat_bulb)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.165, depth=0.04, location=head_pos + Vector((0, 0, -0.17)))
    bpy.context.active_object.data.materials.append(mat_iron)

    # Embossed "07" sign plaque facing +Y camera!
    add_box("Lamp07Plate", (lx, ly + 0.068, SIDEWALK_Z + 1.72), (0.22, 0.025, 0.18), mat_plaque, bevel=0.008)
    bpy.ops.object.text_add(location=(lx + 0.078, ly + 0.085, SIDEWALK_Z + 1.66), rotation=(math.radians(90), 0, math.radians(180)))
    t07 = bpy.context.active_object
    t07.data.body = "07"
    t07.data.size = 0.125
    t07.data.extrude = 0.006
    t07.data.materials.append(mat_iron)

    # Hero Volumetric Amber Spotlight under Lamp 07
    bpy.ops.object.light_add(type="SPOT", location=head_pos + Vector((0, 0, -0.18)))
    spot = bpy.context.active_object
    spot.name = "Lamp07Spot"
    spot.data.energy = 1150.0
    spot.data.color = (1.0, 0.72, 0.34)
    spot.data.spot_size = math.radians(74)
    spot.data.spot_blend = 0.70
    spot.data.shadow_soft_size = 0.28
    spot.rotation_euler = Euler((math.radians(-6), math.radians(-10), 0), "XYZ")

    # Soft warm key fill on faces so anime skin glows warmly under the lamp!
    bpy.ops.object.light_add(type="AREA", location=(0.8, 2.3, 2.45))
    face_key = bpy.context.active_object
    face_key.name = "CinemaWarmKey"
    face_key.data.energy = 85.0
    face_key.data.color = (1.0, 0.84, 0.62)
    face_key.data.size = 2.2
    face_key.rotation_euler = (Vector((0.0, -0.8, 1.35)) - face_key.location).to_track_quat("-Z", "Y").to_euler()

    # Cool rainy-night cyan-blue rim fill from right/back (+3D separation!)
    bpy.ops.object.light_add(type="AREA", location=(-3.2, 1.8, 2.5))
    cool_fill = bpy.context.active_object
    cool_fill.name = "RainyCoolRim"
    cool_fill.data.energy = 65.0
    cool_fill.data.color = (0.58, 0.78, 1.0)
    cool_fill.data.size = 3.0
    cool_fill.rotation_euler = (Vector((0.0, -0.8, 1.35)) - cool_fill.location).to_track_quat("-Z", "Y").to_euler()

    # Soft lantern ambient point
    bpy.ops.object.light_add(type="POINT", location=head_pos)
    lp = bpy.context.active_object
    lp.data.energy = 130.0
    lp.data.color = (1.0, 0.76, 0.42)
    lp.data.shadow_soft_size = 0.35

    # 3. Sleek Glass & Steel Bus Shelter + Glowing Route Lightbox + Oak Bench (behind characters at y = -2.25)
    sh_x, sh_y = -0.35, -2.35
    # Shelter posts
    for px in (-1.65, 0.0, 1.65):
        add_box(f"ShelterPost_{px}", (sh_x + px, sh_y, SIDEWALK_Z + 1.28), (0.075, 0.075, 2.56), mat_iron)
    # Curved sleek canopy roof + glowing under-strip
    add_box("ShelterRoof", (sh_x, sh_y + 0.55, SIDEWALK_Z + 2.58), (3.75, 1.45, 0.09), mat_iron, rot_deg=(4, 0, 0), bevel=0.02)
    add_box("ShelterUnderLED", (sh_x, sh_y + 0.55, SIDEWALK_Z + 2.51), (2.8, 0.08, 0.025), mat_lightbox)
    # Tempered glass back panels
    add_box("ShelterGlassL", (sh_x - 0.82, sh_y, SIDEWALK_Z + 1.35), (1.55, 0.02, 2.15), mat_glass)
    add_box("ShelterGlassR", (sh_x + 0.82, sh_y, SIDEWALK_Z + 1.35), (1.55, 0.02, 2.15), mat_glass)
    # Glowing vertical Route Map Lightbox on right side of shelter (x = -2.1)
    add_box("RouteBoxFrame", (sh_x - 1.85, sh_y + 0.45, SIDEWALK_Z + 1.32), (0.14, 1.02, 1.88), mat_iron, bevel=0.015)
    add_box("RouteBoxFace", (sh_x - 1.77, sh_y + 0.45, SIDEWALK_Z + 1.32), (0.02, 0.86, 1.66), mat_lightbox)
    # Warm glow point from route lightbox
    bpy.ops.object.light_add(type="AREA", location=(sh_x - 1.55, sh_y + 0.45, SIDEWALK_Z + 1.4))
    rbl = bpy.context.active_object
    rbl.data.energy = 38.0
    rbl.data.color = (1.0, 0.86, 0.62)
    rbl.data.size = 1.0
    rbl.rotation_euler = (Vector((0.0, -1.0, 1.2)) - rbl.location).to_track_quat("-Z", "Y").to_euler()

    # Slatted Warm-Oak Bench inside bus shelter
    bx, by = sh_x + 0.15, sh_y + 0.48
    for si in range(3):
        add_box(f"BenchSeat_{si}", (bx, by + si * 0.15 - 0.15, SIDEWALK_Z + 0.46), (2.05, 0.12, 0.04), mat_wood, bevel=0.008)
    for bi in range(2):
        add_box(f"BenchBack_{bi}", (bx, by - 0.24, SIDEWALK_Z + 0.72 + bi * 0.19), (2.05, 0.04, 0.14), mat_wood, rot_deg=(12, 0, 0), bevel=0.008)
    for legx in (-0.82, 0.82):
        add_box(f"BenchLeg_{legx}", (bx + legx, by, SIDEWALK_Z + 0.24), (0.06, 0.48, 0.46), mat_iron)

    # 4. Lush 3D Autumn Ginkgo Tree beside Lamp 07 (x = 3.15, y = -1.65)
    tx, ty = 3.25, -1.65
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.14, depth=2.6, location=(tx, ty, SIDEWALK_Z + 1.3))
    bpy.context.active_object.data.materials.append(mat_trunk)
    rng = random.Random(77)
    # Branches + rich layered golden ginkgo leaf clusters catching warm lamp rim light!
    for br_ang, br_tilt, br_len in [(0.4, 34, 1.6), (2.1, 38, 1.5), (3.8, 32, 1.7), (5.2, 40, 1.4)]:
        bx2 = tx + math.cos(br_ang) * 0.55
        by2 = ty + math.sin(br_ang) * 0.55
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=8, radius=0.055, depth=br_len,
            location=(bx2, by2, SIDEWALK_Z + 2.8),
            rotation=(math.radians(br_tilt * math.sin(br_ang)), math.radians(br_tilt * math.cos(br_ang)), 0),
        )
        bpy.context.active_object.data.materials.append(mat_trunk)
    for ci in range(36):
        ang = rng.uniform(0, 6.28)
        rad = rng.uniform(0.25, 1.65)
        cz = SIDEWALK_Z + rng.uniform(2.65, 4.45)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rng.uniform(0.24, 0.46), location=(tx + math.cos(ang) * rad, ty + math.sin(ang) * rad, cz))
        cl = bpy.context.active_object
        cl.scale = (1.25, 1.15, 0.72)
        cl.data.materials.append(mat_ginkgo_gold if ci % 3 != 0 else mat_ginkgo_amber)

    # 5. Cozy Background 24H Corner Shop & Framed Old-Town Apartment Windows (NO flat yellow rectangles!)
    # Shopfront at x = -4.2, y = -6.2
    add_box("ShopBuilding", (-4.2, -7.2, 4.2), (6.2, 3.2, 8.4), mat_bldg_a)
    # Warm recessed shop display window with vertical dark mullions & glowing awning!
    add_box("ShopInterior", (-4.2, -5.58, 1.55), (4.6, 0.12, 2.45), mat_shop_warm)
    for mx in (-6.4, -5.0, -3.4, -2.0):
        add_box(f"ShopMullion_{mx}", (mx, -5.50, 1.55), (0.09, 0.14, 2.55), mat_iron)
    add_box("ShopTransom", (-4.2, -5.50, 2.15), (4.65, 0.14, 0.08), mat_iron)
    # Glowing teal & cream 24H convenience store sign fascia!
    add_box("Sign24HTop", (-4.2, -5.32, 3.08), (5.0, 0.24, 0.34), mat_awning_teal)
    add_box("Sign24HMid", (-4.2, -5.30, 2.82), (5.0, 0.26, 0.22), mat_awning_cream)
    bpy.ops.object.light_add(type="AREA", location=(-4.2, -4.6, 2.2))
    sl = bpy.context.active_object
    sl.data.energy = 140.0
    sl.data.color = (0.85, 0.94, 1.0)
    sl.data.size = 3.6
    sl.rotation_euler = (Vector((-2.5, 0.0, 0.5)) - sl.location).to_track_quat("-Z", "Y").to_euler()

    # Right-back & center-back old-town apartment buildings with framed mullioned windows & balconies
    for bx_p, by_p, bw, bh, bmat in [(2.4, -7.8, 6.2, 9.2, mat_bldg_b), (8.6, -8.2, 5.8, 8.2, mat_bldg_a)]:
        add_box(f"Apt_{bx_p}", (bx_p, by_p, bh * 0.5), (bw, 3.2, bh), bmat)
        for row in range(3):
            for col in (-1, 0, 1):
                wx = bx_p + col * 1.75
                wz = 2.6 + row * 2.15
                wy = by_p + 1.62
                # Dark recessed frame + mullions + soft curtain glow (not every window lit!)
                add_box(f"WFrame_{bx_p}_{row}_{col}", (wx, wy, wz), (1.02, 0.12, 1.24), mat_iron)
                if (row + col + int(bx_p)) % 2 == 0:
                    wmat = mat_curtain_warm if (row + col) % 3 != 0 else mat_curtain_cool
                    add_box(f"WPane_{bx_p}_{row}_{col}", (wx, wy + 0.03, wz), (0.86, 0.04, 1.08), wmat)
                    # Center vertical & horizontal window muntins so windows look architecturally real!
                    add_box(f"WMulV_{bx_p}_{row}_{col}", (wx, wy + 0.07, wz), (0.045, 0.05, 1.12), mat_iron)
                    add_box(f"WMulH_{bx_p}_{row}_{col}", (wx, wy + 0.07, wz + 0.12), (0.90, 0.05, 0.045), mat_iron)
                # Balcony sill ledge
                add_box(f"WSill_{bx_p}_{row}_{col}", (wx, wy + 0.16, wz - 0.64), (1.18, 0.28, 0.08), mat_curb)

    # 6. Dreamy Out-of-Focus Distant Bokeh Streetlamps & Traffic Orbs (y = -11m..-20m)
    bokeh_colors = [
        (1.0, 0.74, 0.34, 1.0),
        (1.0, 0.62, 0.30, 1.0),
        (0.45, 0.86, 0.96, 1.0),
        (1.0, 0.86, 0.62, 1.0),
    ]
    for bi in range(18):
        b_col = bokeh_colors[bi % len(bokeh_colors)]
        bmat = make_mat(f"Bokeh_{bi}", b_col, emission=b_col, emission_strength=16.0)
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=12, ring_count=8,
            radius=rng.uniform(0.14, 0.28),
            location=(rng.uniform(-11.5, 10.5), rng.uniform(-12.5, -18.5), rng.uniform(1.4, 5.2)),
        )
        bpy.context.active_object.data.materials.append(bmat)

    # 7. Animated 3D Ultra-Fine Falling Rain Streaks + Expanding Puddle Ripples!
    mat_rain = make_mat("FineRainStreak", (0.82, 0.92, 1.0, 1.0), roughness=0.05, emission=(0.76, 0.88, 1.0, 1.0), emission_strength=0.95, alpha=0.24, blended=True)
    rain_objs = []
    for ri in range(170):
        rx = rng.uniform(-4.8, 4.8)
        ry = rng.uniform(-3.6, 3.6)
        z0 = rng.uniform(0.3, 4.8)
        bpy.ops.mesh.primitive_cylinder_add(vertices=4, radius=0.0014, depth=rng.uniform(0.22, 0.38), location=(rx, ry, z0))
        drop = bpy.context.active_object
        drop.name = f"Rain_{ri:03d}"
        drop.rotation_euler = Euler((0, math.radians(-7), 0), "XYZ")
        drop.data.materials.append(mat_rain)
        rain_objs.append((drop, rx, ry, z0, rng.uniform(0.22, 0.34)))

    # Keyframe smooth falling rain across 300 frames (step every 3 frames with clean wrap!)
    for drop, rx, ry, z0, speed in rain_objs:
        for f in range(1, 305, 5):
            z = 0.25 + ((z0 - f * speed) % 4.6)
            drop.location = Vector((rx + (4.8 - z) * 0.12, ry, z))
            drop.keyframe_insert("location", frame=f)

    # Expanding wet puddle ripple rings on foreground wet asphalt!
    mat_rip = make_mat("PuddleRipple", (0.78, 0.88, 1.0, 1.0), emission=(0.70, 0.82, 0.96, 1.0), emission_strength=0.9, alpha=0.28, blended=True)
    for pi in range(14):
        px = rng.uniform(-3.2, 3.2)
        py = rng.uniform(0.45, 2.8)
        bpy.ops.mesh.primitive_torus_add(major_segments=24, minor_segments=6, major_radius=0.14, minor_radius=0.004, location=(px, py, 0.008))
        ring = bpy.context.active_object
        ring.data.materials.append(mat_rip)
        phase = (pi * 17) % 36
        for f in range(1, 305, 4):
            t = ((f + phase) % 36) / 36.0
            sc = 0.15 + 1.45 * t
            ring.scale = Vector((sc, sc, 0.35))
            ring.keyframe_insert("scale", frame=f)

    # Scattered realistic small fallen golden ginkgo leaves on wet sidewalk
    for li in range(26):
        lx_p = rng.uniform(-3.2, 3.4)
        ly_p = rng.uniform(-2.0, 0.05)
        bpy.ops.mesh.primitive_circle_add(vertices=5, radius=rng.uniform(0.032, 0.055), fill_type="NGON", location=(lx_p, ly_p, SIDEWALK_Z + 0.004))
        lf = bpy.context.active_object
        lf.scale = (1.3, 0.85, 1.0)
        lf.rotation_euler = Euler((0, 0, rng.uniform(0, 6.28)), "XYZ")
        lf.data.materials.append(mat_ginkgo_gold if li % 2 == 0 else mat_ginkgo_amber)


def create_umbrella(name: str, is_clear: bool) -> bpy.types.Object:
    """Create a detailed 3D open umbrella (8-panel curved dome, metal ribs, shaft & curved J-handle) with origin at grip handle!"""
    parts = []
    mat_metal = make_mat(f"{name}_Ribs", (0.76, 0.78, 0.82, 1.0), roughness=0.22, metallic=0.92)
    if is_clear:
        mat_canopy = make_mat(f"{name}_PVC", (0.88, 0.95, 1.0, 1.0), roughness=0.06, specular=0.92, alpha=0.26, blended=True)
        mat_handle = make_mat(f"{name}_Handle", (0.94, 0.92, 0.88, 1.0), roughness=0.25)
        rad = 0.56
        shaft_len = 0.86
    else:
        mat_canopy = make_mat(f"{name}_DarkPine", (0.065, 0.17, 0.125, 1.0), roughness=0.45, specular=0.35)
        mat_handle = make_mat(f"{name}_Walnut", (0.24, 0.12, 0.06, 1.0), roughness=0.32)
        rad = 0.64
        shaft_len = 0.92

    # Curved umbrella dome (origin at grip Z=0, canopy sits near Z=shaft_len)
    bm = bmesh.new()
    segs = 16
    rings = 7
    ring_verts = []
    top_v = bm.verts.new((0.0, 0.0, shaft_len + 0.08))
    for r_i in range(1, rings + 1):
        t = r_i / rings
        ang = t * (math.pi * 0.42)
        rr = rad * math.sin(ang)
        zz = shaft_len + 0.08 - rad * 0.42 * (1.0 - math.cos(ang))
        row = []
        for s_i in range(segs):
            th = (s_i / segs) * 2.0 * math.pi
            # Slight scalloped rib silhouette at outer rim
            scallop = 1.0 + (0.025 if s_i % 2 == 0 else -0.015) * t
            row.append(bm.verts.new((rr * math.cos(th) * scallop, rr * math.sin(th) * scallop, zz)))
        ring_verts.append(row)
    for s_i in range(segs):
        ns = (s_i + 1) % segs
        bm.faces.new((top_v, ring_verts[0][s_i], ring_verts[0][ns]))
    for r_i in range(len(ring_verts) - 1):
        for s_i in range(segs):
            ns = (s_i + 1) % segs
            bm.faces.new((ring_verts[r_i][s_i], ring_verts[r_i + 1][s_i], ring_verts[r_i + 1][ns], ring_verts[r_i][ns]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    cmesh = bpy.data.meshes.new(f"{name}_CanopyMesh")
    bm.to_mesh(cmesh)
    bm.free()
    for p in cmesh.polygons:
        p.use_smooth = True
    canopy = bpy.data.objects.new(f"{name}_Canopy", cmesh)
    bpy.context.scene.collection.objects.link(canopy)
    canopy.data.materials.append(mat_canopy)
    sol = canopy.modifiers.new("Thick", type="SOLIDIFY")
    sol.thickness = 0.003
    parts.append(canopy)

    # Central shaft + finial tip
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.0085, depth=shaft_len + 0.14, location=(0, 0, shaft_len * 0.5 + 0.05))
    shaft = bpy.context.active_object
    shaft.data.materials.append(mat_metal)
    parts.append(shaft)

    # Grip handle cylinder at Z=0
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.014, depth=0.14, location=(0, 0, -0.04))
    hdl = bpy.context.active_object
    hdl.data.materials.append(mat_handle)
    parts.append(hdl)

    # 8 radial metallic ribs visible cleanly under transparent canopy!
    for ri in range(8):
        th = (ri / 8.0) * 2.0 * math.pi
        p0 = Vector((0, 0, shaft_len + 0.07))
        p1 = Vector((rad * 0.96 * math.cos(th), rad * 0.96 * math.sin(th), shaft_len - 0.14))
        mid = (p0 + p1) * 0.5
        vec = p1 - p0
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.0032, depth=vec.length, location=mid)
        rib = bpy.context.active_object
        rib.rotation_euler = vec.to_track_quat("Z", "Y").to_euler()
        rib.data.materials.append(mat_metal)
        parts.append(rib)

    # Parent all parts cleanly to a root Empty at grip origin (0,0,0)
    root = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(root)
    for p in parts:
        p.parent = root
    return root


def create_coffee_cup(name: str) -> bpy.types.Object:
    """Create a cozy warm convenience-store paper coffee cup with kraft sleeve & sip lid."""
    root = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(root)
    mat_cup = make_mat(f"{name}_Paper", (0.96, 0.93, 0.87, 1.0), roughness=0.72)
    mat_kraft = make_mat(f"{name}_Kraft", (0.62, 0.44, 0.28, 1.0), roughness=0.82)
    mat_lid = make_mat(f"{name}_Lid", (0.14, 0.11, 0.10, 1.0), roughness=0.35)

    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.030, radius2=0.041, depth=0.12, location=(0, 0, 0))
    cup = bpy.context.active_object
    cup.data.materials.append(mat_cup)
    cup.parent = root

    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.036, radius2=0.040, depth=0.052, location=(0, 0, 0.004))
    slv = bpy.context.active_object
    slv.data.materials.append(mat_kraft)
    slv.parent = root

    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.043, depth=0.018, location=(0, 0, 0.066))
    lid = bpy.context.active_object
    lid.data.materials.append(mat_lid)
    lid.parent = root
    return root


def append_cast_member(blend_name: str, rig_name: str) -> tuple[bpy.types.Object, list[bpy.types.Object]]:
    bpath = CAST / blend_name
    before = set(bpy.data.objects)
    with bpy.data.libraries.load(str(bpath), link=False) as (data_from, data_to):
        data_to.objects = list(data_from.objects)
    for o in data_to.objects:
        if o is not None:
            bpy.context.scene.collection.objects.link(o)
    added = [o for o in bpy.data.objects if o not in before]
    arm = bpy.data.objects.get(rig_name)
    return arm, added


def get_arm_sign(arm: bpy.types.Object) -> float:
    """Detect whether J_Bip_L_UpperArm sits on +X or -X in character rest space.
    In glTF VRM import (facing +Y), Left arm is at -X, so returns -1.0; rotating around +Y by (+deg * sign)
    ALWAYS swings Left arm DOWN toward -Z, and (-deg * sign) ALWAYS swings Right arm DOWN toward -Z!"""
    b = arm.data.bones.get("J_Bip_L_UpperArm")
    if not b:
        return -1.0
    return 1.0 if b.head_local.x > 0 else -1.0


def set_bone_local_world_rot(arm: bpy.types.Object, bone_name: str, rotations: list[tuple[Vector, float]], frame: int):
    """Apply rotations specified in the character's OWN upright rest frame (X=right/left, Y=front, Z=up) cleanly!"""
    pb = arm.pose.bones.get(bone_name)
    if not pb:
        return
    rest_inv = pb.bone.matrix_local.to_3x3().inverted()
    q_total = Quaternion((1, 0, 0, 0))
    for axis_char, deg in rotations:
        if abs(deg) < 1e-4:
            continue
        local_axis = (rest_inv @ axis_char.normalized()).normalized()
        q_total = Quaternion(local_axis, math.radians(deg)) @ q_total
    pb.rotation_mode = "QUATERNION"
    pb.rotation_quaternion = q_total
    pb.keyframe_insert("rotation_quaternion", frame=frame)


def curl_hand_fingers(arm: bpy.types.Object, side: str, curl_deg: float, frame: int):
    """Softly curl fingers downward toward palm (-Z in T-pose) for natural relaxed hands or gripping props."""
    sgn = get_arm_sign(arm) * (1.0 if side == "L" else -1.0)
    for finger in ("Index", "Middle", "Ring", "Little"):
        for seg, mult in (("1", 0.85), ("2", 1.05), ("3", 0.75)):
            bname = f"J_Bip_{side}_{finger}{seg}"
            set_bone_local_world_rot(arm, bname, [(Vector((0, 1, 0)), curl_deg * mult * sgn)], frame)
    set_bone_local_world_rot(arm, f"J_Bip_{side}_Thumb1", [(Vector((0, 0, 1)), 22.0 * sgn)], frame)
    set_bone_local_world_rot(arm, f"J_Bip_{side}_Thumb2", [(Vector((0, 0, 1)), 26.0 * sgn)], frame)


def key_vrm_expr(arm: bpy.types.Object, preset: str, strength: float, frame: int):
    for obj in bpy.data.objects:
        if obj.parent == arm and obj.type == "MESH" and obj.data.shape_keys and "vrm_expr_map" in obj:
            emap = json.loads(obj["vrm_expr_map"])
            for idx, weight in emap.get(preset, []):
                kb = obj.data.shape_keys.key_blocks.get(f"target_{idx}")
                if kb:
                    kb.value = min(1.0, (weight / 100.0) * strength)
                    kb.keyframe_insert("value", frame=frame)


def add_blink(arm: bpy.types.Object, blink_frame: int):
    """Natural 8-frame human eye blink (open -> crisp close -> soft open)."""
    key_vrm_expr(arm, "blink", 0.0, blink_frame - 3)
    key_vrm_expr(arm, "blink", 1.0, blink_frame)
    key_vrm_expr(arm, "blink", 0.0, blink_frame + 5)


def animate_cast_and_camera():
    linyu, _ = append_cast_member("linyu.blend", "LinYu_Rig")
    suqing, _ = append_cast_member("suqing.blend", "SuQing_Rig")
    guchuan, _ = append_cast_member("guchuan.blend", "GuChuan_Rig")

    # Prevent harsh white specular wash on EyeExtra overlay (keeps dark irises crisp & soulful under bright backlight!)
    for mat in bpy.data.materials:
        if "eyeextra" in mat.name.lower() and mat.use_nodes:
            bsdf = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
            if bsdf:
                bsdf.inputs["Alpha"].default_value = 0.0
                if "Specular IOR Level" in bsdf.inputs:
                    bsdf.inputs["Specular IOR Level"].default_value = 0.0

    # Ensure pose mode access & smooth breathing/acting across frames 1..300!
    # Coordinate reminder: Sidewalk sits at y in [-2.5, +0.2], Z = SIDEWALK_Z = 0.16.
    # Lamp 07 is at (+1.45, -0.35), its golden pool centers near (+0.72, -0.55).
    # Camera sits at +Y looking toward -Y, so +X is SCREEN-LEFT and -X is SCREEN-RIGHT!

    # Create Hero 3D Props & attach directly to character hand bones!
    clear_umb = create_umbrella("LinYu_ClearUmbrella", is_clear=True)
    green_umb = create_umbrella("GuChuan_DarkGreenUmbrella", is_clear=False)
    coffee_cup = create_coffee_cup("SuQing_CoffeeCup")

    # Position Characters for Cut 1 (f1..105): Lin Yu & Su Qing standing warmly under Lamp 07!
    # Lin Yu at x=+0.48 (screen-left under lamp), Su Qing at x=-0.06 (snuggled right beside him under shared umbrella!)
    linyu.location = Vector((0.52, -0.78, SIDEWALK_Z))
    linyu.rotation_euler = Euler((0, 0, math.radians(-16)), "XYZ")
    linyu.keyframe_insert("location", frame=1)
    linyu.keyframe_insert("rotation_euler", frame=1)

    suqing.location = Vector((-0.02, -0.82, SIDEWALK_Z))
    suqing.rotation_euler = Euler((0, 0, math.radians(18)), "XYZ")
    suqing.keyframe_insert("location", frame=1)
    suqing.keyframe_insert("rotation_euler", frame=1)

    # Gu Chuan starts offscreen right (x = -3.85) during Cut 1, walks smoothly into light during Cut 2 (f106..185)!
    guchuan.location = Vector((-3.85, -0.88, SIDEWALK_Z))
    guchuan.rotation_euler = Euler((0, 0, math.radians(85)), "XYZ")
    guchuan.keyframe_insert("location", frame=1)
    guchuan.keyframe_insert("location", frame=105)
    guchuan.keyframe_insert("rotation_euler", frame=105)

    # Cut 2 (f106..205): Gu Chuan walks smoothly from x=-2.45 -> x=-0.82 beside Su Qing and turns gracefully toward her!
    guchuan.location = Vector((-2.45, -0.86, SIDEWALK_Z))
    guchuan.rotation_euler = Euler((0, 0, math.radians(78)), "XYZ")
    guchuan.keyframe_insert("location", frame=106)
    guchuan.keyframe_insert("rotation_euler", frame=106)

    guchuan.location = Vector((-0.82, -0.84, SIDEWALK_Z))
    guchuan.rotation_euler = Euler((0, 0, math.radians(42)), "XYZ")
    guchuan.keyframe_insert("location", frame=178)
    guchuan.keyframe_insert("rotation_euler", frame=178)

    guchuan.location = Vector((-0.80, -0.84, SIDEWALK_Z))
    guchuan.rotation_euler = Euler((0, 0, math.radians(32)), "XYZ")
    guchuan.keyframe_insert("location", frame=205)
    guchuan.keyframe_insert("rotation_euler", frame=205)

    # Su Qing turns softly toward Gu Chuan during Cut 2 (f145 -> f195)
    suqing.location = Vector((-0.02, -0.82, SIDEWALK_Z))
    suqing.rotation_euler = Euler((0, 0, math.radians(18)), "XYZ")
    suqing.keyframe_insert("location", frame=130)
    suqing.keyframe_insert("rotation_euler", frame=130)
    suqing.location = Vector((-0.14, -0.82, SIDEWALK_Z))
    suqing.rotation_euler = Euler((0, 0, math.radians(-26)), "XYZ")
    suqing.keyframe_insert("location", frame=185)
    suqing.keyframe_insert("rotation_euler", frame=185)
    suqing.keyframe_insert("location", frame=205)
    suqing.keyframe_insert("rotation_euler", frame=205)

    # Cut 3 (f206..300): Lin Yu stands alone beneath Lamp 07 in foreground; Su Qing & Gu Chuan walk peacefully away down misty sidewalk in background!
    linyu.location = Vector((0.52, -0.78, SIDEWALK_Z))
    linyu.rotation_euler = Euler((0, 0, math.radians(-14)), "XYZ")
    linyu.keyframe_insert("location", frame=205)
    linyu.keyframe_insert("rotation_euler", frame=205)
    linyu.location = Vector((0.62, -0.74, SIDEWALK_Z))
    linyu.rotation_euler = Euler((0, 0, math.radians(-8)), "XYZ")
    linyu.keyframe_insert("location", frame=206)
    linyu.keyframe_insert("rotation_euler", frame=206)
    linyu.keyframe_insert("location", frame=300)
    linyu.keyframe_insert("rotation_euler", frame=300)

    # Su Qing & Gu Chuan departing gently together in soft out-of-focus background during Cut 3
    suqing.location = Vector((-2.35, -1.35, SIDEWALK_Z))
    suqing.rotation_euler = Euler((0, 0, math.radians(-105)), "XYZ")
    suqing.keyframe_insert("location", frame=206)
    suqing.keyframe_insert("rotation_euler", frame=206)
    suqing.location = Vector((-3.55, -1.50, SIDEWALK_Z))
    suqing.keyframe_insert("location", frame=300)

    guchuan.location = Vector((-2.72, -1.25, SIDEWALK_Z))
    guchuan.rotation_euler = Euler((0, 0, math.radians(-105)), "XYZ")
    guchuan.keyframe_insert("location", frame=206)
    guchuan.keyframe_insert("rotation_euler", frame=206)
    guchuan.location = Vector((-3.92, -1.40, SIDEWALK_Z))
    guchuan.keyframe_insert("location", frame=300)

    # --- CONTINUOUS BONE-LEVEL ACTING ACROSS ALL 300 FRAMES (character-local upright frame -> zero axis twist!) ---
    bpy.context.view_layer.update()
    ly_s = get_arm_sign(linyu)
    sq_s = get_arm_sign(suqing)
    gc_s = get_arm_sign(guchuan)

    # Set natural curled fingers cleanly once (gripping umbrella handles & coffee cup, relaxed on free hands!)
    for f_hand in (1, 106, 206, 300):
        curl_hand_fingers(linyu, "L", 22.0, f_hand)
        curl_hand_fingers(linyu, "R", 68.0, f_hand)
        curl_hand_fingers(suqing, "L", 28.0, f_hand)
        curl_hand_fingers(suqing, "R", 58.0, f_hand)
        curl_hand_fingers(guchuan, "L", 68.0, f_hand)
        curl_hand_fingers(guchuan, "R", 20.0, f_hand)

    for f in range(1, 302, 6):
        t = f / 30.0
        breath = math.sin(t * 2.1)

        # Verified by exact vector measurement on linyu.blend (facing +Y, L arm at -X so s = -1.0):
        # - UpperArm DOWN: L = (+deg * s) around +Y; R = (-deg * s) around +Y
        # - UpperArm FORWARD (after dropping down): (+deg) around +X swings elbow forward toward +Y!
        # - LowerArm ELBOW BEND FORWARD (in T-pose before parent UpperArm drops):
        #     L forearm (-X -> +Y): (+deg * s) around +Z (i.e. -deg around +Z)
        #     R forearm (+X -> +Y): (-deg * s) around +Z (i.e. +deg around +Z)

        # 1) LIN YU ACTING: Left arm relaxed naturally down at side; Right arm dropped & elbow bent 95 deg forward holding clear umbrella upright!
        set_bone_local_world_rot(linyu, "J_Bip_C_UpperChest", [(Vector((1, 0, 0)), 1.4 * breath)], f)
        set_bone_local_world_rot(linyu, "J_Bip_L_UpperArm", [(Vector((0, 1, 0)), 74.0 * ly_s), (Vector((1, 0, 0)), 5.0 + 1.5 * breath)], f)
        set_bone_local_world_rot(linyu, "J_Bip_L_LowerArm", [(Vector((0, 0, 1)), 16.0 * ly_s)], f)
        # Right arm holding clear umbrella comfortably in front of right chest!
        umb_sway = 2.5 * math.sin(t * 1.1)
        set_bone_local_world_rot(linyu, "J_Bip_R_UpperArm", [(Vector((0, 1, 0)), -62.0 * ly_s), (Vector((1, 0, 0)), 22.0 + umb_sway)], f)
        set_bone_local_world_rot(linyu, "J_Bip_R_LowerArm", [(Vector((0, 0, 1)), -92.0 * ly_s), (Vector((0, 1, 0)), -12.0 * ly_s)], f)

        if f <= 105:
            hyaw = -16.0 - 4.0 * math.sin(t * 0.9)
            hpitch = 4.0 + 1.5 * breath
        elif f <= 205:
            hyaw = -24.0 - 5.0 * ((f - 105) / 100.0)
            hpitch = 3.0
        else:
            u = (f - 206) / 94.0
            hyaw = -10.0 + 14.0 * math.sin(u * math.pi * 0.65)
            hpitch = 12.0 * math.sin(u * math.pi) - 7.0 * max(0.0, u - 0.55) * 2.0
        set_bone_local_world_rot(linyu, "J_Bip_C_Head", [(Vector((0, 0, 1)), hyaw), (Vector((1, 0, 0)), hpitch)], f)

        # 2) SU QING ACTING: Both arms gracefully lowered, forearms bent gently inward cradling warm coffee cup at chest!
        set_bone_local_world_rot(suqing, "J_Bip_C_UpperChest", [(Vector((1, 0, 0)), 1.6 * math.sin(t * 2.3 + 0.7))], f)
        if f <= 205:
            # Right arm cradling warm coffee cup gently in front of bodice
            set_bone_local_world_rot(suqing, "J_Bip_R_UpperArm", [(Vector((0, 1, 0)), -66.0 * sq_s), (Vector((1, 0, 0)), 18.0)], f)
            set_bone_local_world_rot(suqing, "J_Bip_R_LowerArm", [(Vector((0, 0, 1)), -96.0 * sq_s), (Vector((0, 1, 0)), -26.0 * sq_s)], f)
            # Left arm soft and cozy cradling near cup / waist
            set_bone_local_world_rot(suqing, "J_Bip_L_UpperArm", [(Vector((0, 1, 0)), 70.0 * sq_s), (Vector((1, 0, 0)), 14.0)], f)
            set_bone_local_world_rot(suqing, "J_Bip_L_LowerArm", [(Vector((0, 0, 1)), 80.0 * sq_s), (Vector((0, 1, 0)), 22.0 * sq_s)], f)
            if f <= 135:
                sq_yaw = 14.0 + 5.0 * math.sin(t * 1.2)
                sq_pitch = -5.0 + 2.0 * math.cos(t * 1.1)
                sq_roll = -5.0 * math.sin(t * 0.9)
            else:
                sq_yaw = -20.0
                sq_pitch = -7.0
                sq_roll = 4.0
            set_bone_local_world_rot(suqing, "J_Bip_C_Head", [(Vector((0, 0, 1)), sq_yaw), (Vector((1, 0, 0)), sq_pitch), (Vector((0, 1, 0)), sq_roll)], f)
            set_bone_local_world_rot(suqing, "J_Bip_L_UpperLeg", [], f)
            set_bone_local_world_rot(suqing, "J_Bip_R_UpperLeg", [], f)
            set_bone_local_world_rot(suqing, "J_Bip_L_LowerLeg", [], f)
            set_bone_local_world_rot(suqing, "J_Bip_R_LowerLeg", [], f)
        else:
            w_cyc = math.sin(t * 5.2)
            set_bone_local_world_rot(suqing, "J_Bip_L_UpperLeg", [(Vector((1, 0, 0)), 16.0 * w_cyc)], f)
            set_bone_local_world_rot(suqing, "J_Bip_R_UpperLeg", [(Vector((1, 0, 0)), -16.0 * w_cyc)], f)
            set_bone_local_world_rot(suqing, "J_Bip_L_LowerLeg", [(Vector((1, 0, 0)), min(0.0, -22.0 * w_cyc))], f)
            set_bone_local_world_rot(suqing, "J_Bip_R_LowerLeg", [(Vector((1, 0, 0)), min(0.0, 22.0 * w_cyc))], f)
            set_bone_local_world_rot(suqing, "J_Bip_L_UpperArm", [(Vector((0, 1, 0)), 74.0 * sq_s), (Vector((1, 0, 0)), -12.0 * w_cyc)], f)
            set_bone_local_world_rot(suqing, "J_Bip_R_UpperArm", [(Vector((0, 1, 0)), -74.0 * sq_s), (Vector((1, 0, 0)), 12.0 * w_cyc)], f)
            set_bone_local_world_rot(suqing, "J_Bip_L_LowerArm", [(Vector((0, 0, 1)), 16.0 * sq_s)], f)
            set_bone_local_world_rot(suqing, "J_Bip_R_LowerArm", [(Vector((0, 0, 1)), -16.0 * sq_s)], f)

        # 3) GU CHUAN ACTING: Left arm dropped & bent 90 deg forward holding wide dark-pine umbrella; Right arm relaxed & swinging smoothly with stride!
        set_bone_local_world_rot(guchuan, "J_Bip_C_UpperChest", [(Vector((1, 0, 0)), 1.3 * math.sin(t * 1.9 + 1.2))], f)
        set_bone_local_world_rot(guchuan, "J_Bip_L_UpperArm", [(Vector((0, 1, 0)), 62.0 * gc_s), (Vector((1, 0, 0)), 22.0)], f)
        set_bone_local_world_rot(guchuan, "J_Bip_L_LowerArm", [(Vector((0, 0, 1)), 90.0 * gc_s), (Vector((0, 1, 0)), 10.0 * gc_s)], f)
        is_walking = (106 <= f <= 176) or (f >= 206)
        w_amp = 1.0 if is_walking else 0.0
        if 164 <= f <= 178:
            w_amp = max(0.0, (178 - f) / 14.0)
        gc_cyc = math.sin(t * 5.0) * w_amp
        set_bone_local_world_rot(guchuan, "J_Bip_R_UpperArm", [(Vector((0, 1, 0)), -74.0 * gc_s), (Vector((1, 0, 0)), 14.0 * gc_cyc)], f)
        set_bone_local_world_rot(guchuan, "J_Bip_R_LowerArm", [(Vector((0, 0, 1)), -(16.0 + max(0.0, 10.0 * gc_cyc)) * gc_s)], f)
        set_bone_local_world_rot(guchuan, "J_Bip_L_UpperLeg", [(Vector((1, 0, 0)), 20.0 * gc_cyc)], f)
        set_bone_local_world_rot(guchuan, "J_Bip_R_UpperLeg", [(Vector((1, 0, 0)), -20.0 * gc_cyc)], f)
        set_bone_local_world_rot(guchuan, "J_Bip_L_LowerLeg", [(Vector((1, 0, 0)), min(0.0, -24.0 * gc_cyc))], f)
        set_bone_local_world_rot(guchuan, "J_Bip_R_LowerLeg", [(Vector((1, 0, 0)), min(0.0, 24.0 * gc_cyc))], f)
        gc_pitch = 7.0 if (172 <= f <= 205) else 2.0
        gc_yaw = 12.0 if (172 <= f <= 205) else 0.0
        set_bone_local_world_rot(guchuan, "J_Bip_C_Head", [(Vector((0, 0, 1)), gc_yaw), (Vector((1, 0, 0)), gc_pitch)], f)

    # --- FACIAL BLENDSHAPE ACTING (Natural Blinks + Micro-Expression Transitions!) ---
    # Su Qing: bright gentle smile + natural blinks
    key_vrm_expr(suqing, "fun", 0.30, 1)
    key_vrm_expr(suqing, "fun", 0.42, 60)
    key_vrm_expr(suqing, "fun", 0.25, 130)
    key_vrm_expr(suqing, "fun", 0.45, 185)
    for bf in (34, 86, 148, 194):
        add_blink(suqing, bf)

    # Lin Yu: soft tender smile in Cut 1 -> restrained quiet stillness in Cut 2 -> poignant sorrowful acceptance in Cut 3!
    key_vrm_expr(linyu, "fun", 0.28, 1)
    key_vrm_expr(linyu, "fun", 0.22, 105)
    key_vrm_expr(linyu, "fun", 0.08, 165)
    key_vrm_expr(linyu, "fun", 0.0, 220)
    key_vrm_expr(linyu, "sorrow", 0.0, 175)
    key_vrm_expr(linyu, "sorrow", 0.22, 206)
    key_vrm_expr(linyu, "sorrow", 0.52, 255)
    key_vrm_expr(linyu, "sorrow", 0.34, 298)
    for bf in (52, 136, 236, 282):
        add_blink(linyu, bf)

    # Gu Chuan: calm sincere warm smile
    key_vrm_expr(guchuan, "fun", 0.20, 106)
    key_vrm_expr(guchuan, "fun", 0.30, 185)
    for bf in (152, 198):
        add_blink(guchuan, bf)

    # --- ATTACH 3D PROPS DIRECTLY TO POSED HANDS (at frame 45 & 180) ---
    bpy.context.scene.frame_set(45)
    bpy.context.view_layer.update()

    def parent_prop_to_hand(prop: bpy.types.Object, arm: bpy.types.Object, bone_name: str, world_offset: Vector, world_rot_deg: tuple):
        pb = arm.pose.bones[bone_name]
        hand_w = arm.matrix_world @ pb.head
        prop.location = hand_w + world_offset
        prop.rotation_euler = Euler([math.radians(a) for a in world_rot_deg], "XYZ")
        bpy.context.view_layer.update()
        mw = prop.matrix_world.copy()
        prop.parent = arm
        prop.parent_type = "BONE"
        prop.parent_bone = bone_name
        prop.matrix_world = mw

    # Clear umbrella gripped in Lin Yu's right hand, canopy arching gracefully over BOTH Lin Yu & Su Qing!
    parent_prop_to_hand(clear_umb, linyu, "J_Bip_R_Hand", Vector((-0.02, 0.03, 0.04)), (4, 14, 0))
    # Coffee cup nestled warmly inside Su Qing's right hand!
    parent_prop_to_hand(coffee_cup, suqing, "J_Bip_R_Hand", Vector((0.0, 0.03, 0.01)), (4, 3, 0))

    bpy.context.scene.frame_set(180)
    bpy.context.view_layer.update()
    # Dark-pine umbrella held high & steady in Gu Chuan's left hand!
    parent_prop_to_hand(green_umb, guchuan, "J_Bip_L_Hand", Vector((0.02, 0.03, 0.08)), (3, -6, 0))

    # --- 3-CUT CINEMA CAMERA CHOREOGRAPHY (Instant Step Cut at f106 & f206, Silky Dolly within each Cut!) ---
    cam_d = bpy.data.cameras.new("CinemaCam")
    cam_d.lens = 38.0
    cam_d.dof.use_dof = True
    cam_d.dof.aperture_fstop = 2.6
    cam = bpy.data.objects.new("CinemaCam", cam_d)
    bpy.context.scene.collection.objects.link(cam)
    bpy.context.scene.camera = cam

    def key_cam(frame: int, loc: tuple, target: tuple, lens: float, focus_dist: float | None = None):
        cam.location = Vector(loc)
        cam.rotation_euler = (Vector(target) - cam.location).to_track_quat("-Z", "Y").to_euler()
        cam_d.lens = lens
        cam_d.dof.focus_distance = focus_dist if focus_dist else (Vector(target) - cam.location).length
        cam.keyframe_insert("location", frame=frame)
        cam.keyframe_insert("rotation_euler", frame=frame)
        cam_d.keyframe_insert("lens", frame=frame)
        cam_d.dof.keyframe_insert("focus_distance", frame=frame)

    # Cut 1 (f1..105): Romantic medium-wide push-in framing Lamp 07 plaque/glow, transparent umbrella canopy, Lin Yu & Su Qing!
    key_cam(1, (0.58, 3.15, 1.56), (0.30, -0.78, 1.54), 36.0)
    key_cam(105, (0.32, 2.58, 1.52), (0.24, -0.80, 1.52), 40.0)

    # Cut 2 (f106..205): Cinematic 3-shot tracking Gu Chuan walking smoothly into light beside Su Qing with BOTH umbrellas in frame!
    key_cam(106, (-0.75, 3.45, 1.60), (-0.55, -0.84, 1.56), 38.0)
    key_cam(205, (-0.30, 3.05, 1.58), (-0.28, -0.82, 1.56), 42.0)

    # Cut 3 (f206..300): Intimate 54mm medium-close-up slow pull-back on Lin Yu beneath clear umbrella & Lamp 07 golden cone!
    key_cam(206, (0.48, 1.48, 1.68), (0.58, -0.74, 1.64), 54.0)
    key_cam(300, (0.22, 2.25, 1.64), (0.52, -0.74, 1.60), 46.0)

    # Enforce CONSTANT interpolation right at cut boundaries (f105->f106 and f205->f206) so camera cuts cleanly on 1 frame!
    for anim_obj in (cam, cam_d, cam_d.dof):
        ad = getattr(anim_obj, "animation_data", None)
        if not ad or not ad.action:
            continue
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points:
                if int(round(kp.co.x)) in (105, 205):
                    kp.interpolation = "CONSTANT"
                else:
                    kp.interpolation = "BEZIER"

    # Also enforce CONSTANT interpolation on character cut-boundary teleports (f105->f106, f205->f206)!
    for rig in (linyu, suqing, guchuan):
        ad = rig.animation_data
        if ad and ad.action:
            for fc in ad.action.fcurves:
                if fc.data_path in ("location", "rotation_euler"):
                    for kp in fc.keyframe_points:
                        if int(round(kp.co.x)) in (105, 205):
                            kp.interpolation = "CONSTANT"


def main():
    mode = parse_mode()
    bpy.ops.wm.read_homefile(use_empty=True)
    build_rainy_street_environment()
    animate_cast_and_camera()

    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND_OUT))
    print(f"SAVED {BLEND_OUT}")

    scene = bpy.context.scene
    if mode == "check":
        # Render 3 hero verification frames (1 from each cut!) in ~10s total
        for tag, f in [("cut1_f045", 45), ("cut2_f175", 175), ("cut3_f258", 258)]:
            scene.frame_set(f)
            scene.render.filepath = str(CHECKS_DIR / f"{tag}.png")
            bpy.ops.render.render(write_still=True)
            print(f"CHECK RENDERED: {tag}.png")
    else:
        # Full 300-frame 1080p PNG sequence render
        scene.eevee.taa_render_samples = 20
        scene.render.image_settings.file_format = "PNG"
        scene.render.filepath = str(FRAMES_DIR / "frame_")
        bpy.ops.render.render(animation=True)
        print("FULL 300-FRAME SEQUENCE RENDERED!")


if __name__ == "__main__":
    main()
