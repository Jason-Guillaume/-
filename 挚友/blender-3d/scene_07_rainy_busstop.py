#!/usr/bin/env python3
"""
《挚友》Blender 4.5 LTS 3D Cinema Starter Scene:
  07 号雨夜暖黄路灯公交站（EEVEE Next 实时体积光 + 湿滑路面反射 + 透明长柄伞 + 3D 摄影机运镜）

Run headless via:
  /Applications/Blender.app/Contents/MacOS/Blender -b -P scene_07_rainy_busstop.py
"""
import math
import random
from pathlib import Path

import bpy
from mathutils import Euler, Vector

OUT_DIR = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d")
OUT_DIR.mkdir(parents=True, exist_ok=True)
BLEND_PATH = OUT_DIR / "zhiyou_07_busstop.blend"
PREVIEW_PNG = OUT_DIR / "preview_07_busstop_3d.png"

# 1. Clean scene reset
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# 2. Configure EEVEE Next + AgX Filmic Look (fast & cinematic on macOS)
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 90

scene.view_settings.view_transform = "AgX"
try:
    scene.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
scene.view_settings.exposure = 0.25

if hasattr(scene, "eevee"):
    scene.eevee.taa_render_samples = 48
    scene.eevee.use_raytracing = True
    scene.eevee.use_volumetric_shadows = True
    scene.eevee.volumetric_tile_size = "4"
    scene.eevee.volumetric_end = 45.0

# 3. Night Rainy World + Volumetric Mist
world = bpy.data.worlds.new("RainyNightWorld")
scene.world = world
world.use_nodes = True
wnodes = world.node_tree.nodes
wlinks = world.node_tree.links
wnodes.clear()

w_out = wnodes.new("ShaderNodeOutputWorld")
w_bg = wnodes.new("ShaderNodeBackground")
w_bg.inputs["Color"].default_value = (0.018, 0.028, 0.055, 1.0)  # Deep slate-blue night
w_bg.inputs["Strength"].default_value = 0.9

w_vol = wnodes.new("ShaderNodeVolumeScatter")
w_vol.inputs["Color"].default_value = (0.55, 0.68, 0.88, 1.0)
w_vol.inputs["Density"].default_value = 0.024
w_vol.inputs["Anisotropy"].default_value = 0.62

wlinks.new(w_bg.outputs["Background"], w_out.inputs["Surface"])
wlinks.new(w_vol.outputs["Volume"], w_out.inputs["Volume"])


def make_pbr_mat(
    name: str,
    color: tuple[float, float, float, float],
    roughness: float = 0.5,
    metallic: float = 0.0,
    emission: tuple[float, float, float, float] | None = None,
    emission_strength: float = 0.0,
    transmission: float = 0.0,
    alpha: float = 1.0,
):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if emission is not None and "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = emission
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    if transmission > 0 and "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = transmission
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
    return mat


def make_wet_asphalt_mat():
    mat = bpy.data.materials.new("WetAsphaltPuddles")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.028, 0.032, 0.042, 1.0)
    bsdf.inputs["Specular IOR Level"].default_value = 0.65

    tex_coord = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.35
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.62

    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.36
    ramp.color_ramp.elements[0].color = (0.03, 0.03, 0.03, 1.0)  # Mirror-wet puddles!
    ramp.color_ramp.elements[1].position = 0.64
    ramp.color_ramp.elements[1].color = (0.48, 0.48, 0.48, 1.0)  # Damp coarse asphalt

    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.14

    links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Roughness"])
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


# Materials
mat_road = make_wet_asphalt_mat()
mat_sidewalk = make_pbr_mat("WetSidewalk", (0.14, 0.14, 0.16, 1.0), roughness=0.22)
mat_iron = make_pbr_mat("DarkIron", (0.06, 0.07, 0.09, 1.0), roughness=0.34, metallic=0.85)
mat_wood = make_pbr_mat("WarmWetWood", (0.28, 0.15, 0.07, 1.0), roughness=0.28)
mat_bulb = make_pbr_mat(
    "WarmAmberBulb",
    (1.0, 0.85, 0.52, 1.0),
    roughness=0.15,
    emission=(1.0, 0.72, 0.30, 1.0),
    emission_strength=26.0,
)
mat_window_glow = make_pbr_mat(
    "ApartmentWindowGlow",
    (1.0, 0.82, 0.48, 1.0),
    roughness=0.2,
    emission=(1.0, 0.72, 0.34, 1.0),
    emission_strength=4.5,
)
mat_building = make_pbr_mat("OldTownWall", (0.12, 0.14, 0.19, 1.0), roughness=0.78)
mat_sign_face = make_pbr_mat("BusSignCream", (0.76, 0.72, 0.64, 1.0), roughness=0.38)
mat_sign_top = make_pbr_mat("BusSignBlue", (0.18, 0.32, 0.46, 1.0), roughness=0.35)
mat_zebra = make_pbr_mat("ZebraPaint", (0.62, 0.65, 0.70, 1.0), roughness=0.18)
mat_clear_umbrella = make_pbr_mat(
    "ClearUmbrellaPVC",
    (0.86, 0.94, 1.0, 1.0),
    roughness=0.06,
    transmission=0.86,
    alpha=0.45,
)
mat_white_handle = make_pbr_mat("WhiteHandle", (0.92, 0.90, 0.86, 1.0), roughness=0.25)
mat_rain = make_pbr_mat(
    "RainStreak",
    (0.75, 0.88, 1.0, 1.0),
    roughness=0.05,
    emission=(0.55, 0.72, 0.95, 1.0),
    emission_strength=0.65,
    alpha=0.38,
)
mat_leaf = make_pbr_mat("AutumnLeaf", (0.46, 0.24, 0.08, 1.0), roughness=0.3)

# 4. Ground: Wet Reflective Road + Raised Sidewalk + Zebra Stripes
bpy.ops.mesh.primitive_plane_add(size=44, location=(0, 0, 0))
road = bpy.context.active_object
road.name = "WetRoad"
road.data.materials.append(mat_road)

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 3.8, 0.09))
sidewalk = bpy.context.active_object
sidewalk.name = "Sidewalk"
sidewalk.scale = (36.0, 5.2, 0.18)
sidewalk.data.materials.append(mat_sidewalk)

# Zebra crossing stripes in foreground left-right
for i in range(-4, 5):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(i * 1.35 - 3.6, -1.6, 0.008))
    z_obj = bpy.context.active_object
    z_obj.scale = (0.58, 2.4, 1.0)
    z_obj.data.materials.append(mat_zebra)

# 5. Hero 07 Vintage Streetlamp (x = -1.2, y = 1.65)
lamp_x, lamp_y = -1.25, 1.65

# Base pedestal + tapered pole
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.14, depth=0.85, location=(lamp_x, lamp_y, 0.58))
o = bpy.context.active_object
o.data.materials.append(mat_iron)

bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.055, depth=4.4, location=(lamp_x, lamp_y, 2.6))
o = bpy.context.active_object
o.data.materials.append(mat_iron)

# Decorative bracket neck
bpy.ops.mesh.primitive_torus_add(
    major_radius=0.38,
    minor_radius=0.036,
    location=(lamp_x + 0.36, lamp_y, 4.75),
    rotation=(math.radians(90), 0, 0),
)
arc = bpy.context.active_object
arc.data.materials.append(mat_iron)

# Lantern head + glowing amber bulb
lantern_pos = (lamp_x + 0.72, lamp_y, 4.46)
bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.28, radius2=0.06, depth=0.24, location=(lantern_pos[0], lantern_pos[1], lantern_pos[2] + 0.24))
o = bpy.context.active_object
o.data.materials.append(mat_iron)

bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.17, depth=0.36, location=lantern_pos)
bulb = bpy.context.active_object
bulb.name = "Lamp07Bulb"
bulb.data.materials.append(mat_bulb)

# 3D Text "07" on pole plate
bpy.ops.mesh.primitive_cube_add(size=1, location=(lamp_x, lamp_y - 0.075, 1.95))
plate = bpy.context.active_object
plate.scale = (0.24, 0.03, 0.20)
plate.data.materials.append(mat_sign_face)

bpy.ops.object.text_add(location=(lamp_x - 0.085, lamp_y - 0.098, 1.89), rotation=(math.radians(90), 0, 0))
txt = bpy.context.active_object
txt.data.body = "07"
txt.data.size = 0.14
txt.data.extrude = 0.008
txt.data.materials.append(mat_iron)

# Hero Volumetric Amber Spotlight under Lamp 07
bpy.ops.object.light_add(type="SPOT", location=(lantern_pos[0], lantern_pos[1], lantern_pos[2] - 0.18))
spot = bpy.context.active_object
spot.name = "Lamp07Spot"
spot.data.energy = 1200.0
spot.data.color = (1.0, 0.70, 0.32)
spot.data.spot_size = math.radians(68)
spot.data.spot_blend = 0.65
spot.data.shadow_soft_size = 0.22
spot.rotation_euler = Euler((0, 0, 0), "XYZ")

# Soft omni fill from lantern glass
bpy.ops.object.light_add(type="POINT", location=lantern_pos)
pt = bpy.context.active_object
pt.data.energy = 140.0
pt.data.color = (1.0, 0.74, 0.38)
pt.data.shadow_soft_size = 0.35

# Cool blue moonlight directional rim light
bpy.ops.object.light_add(type="SUN", location=(6, -6, 12))
sun = bpy.context.active_object
sun.data.energy = 0.55
sun.data.color = (0.48, 0.66, 1.0)
sun.rotation_euler = Euler((math.radians(48), math.radians(-22), math.radians(32)), "XYZ")

# 6. Wooden Bus-Stop Bench (x = 1.05, y = 2.45)
bench_x, bench_y = 1.05, 2.45
for slat_idx in range(3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(bench_x, bench_y - 0.18 + slat_idx * 0.18, 0.64))
    slat = bpy.context.active_object
    slat.scale = (2.15, 0.14, 0.05)
    slat.data.materials.append(mat_wood)
for back_idx in range(2):
    bpy.ops.mesh.primitive_cube_add(
        size=1,
        location=(bench_x, bench_y + 0.28, 0.94 + back_idx * 0.22),
        rotation=(math.radians(-12), 0, 0),
    )
    bslat = bpy.context.active_object
    bslat.scale = (2.15, 0.05, 0.16)
    bslat.data.materials.append(mat_wood)
for lx in (-0.9, 0.9):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(bench_x + lx, bench_y, 0.42))
    leg = bpy.context.active_object
    leg.scale = (0.07, 0.54, 0.48)
    leg.data.materials.append(mat_iron)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(bench_x + lx, bench_y + 0.26, 0.90))
    back_post = bpy.context.active_object
    back_post.scale = (0.06, 0.06, 0.74)
    back_post.data.materials.append(mat_iron)

# Bus stop sign beside lamp
sign_x, sign_y = -0.25, 2.25
bpy.ops.mesh.primitive_cylinder_add(radius=0.032, depth=2.35, location=(sign_x, sign_y, 1.32))
bpy.context.active_object.data.materials.append(mat_iron)
bpy.ops.mesh.primitive_cube_add(size=1, location=(sign_x, sign_y, 2.22))
sb = bpy.context.active_object
sb.scale = (0.62, 0.06, 0.72)
sb.data.materials.append(mat_sign_face)
bpy.ops.mesh.primitive_cube_add(size=1, location=(sign_x, sign_y, 2.48))
st = bpy.context.active_object
st.scale = (0.64, 0.07, 0.20)
st.data.materials.append(mat_sign_top)

# 7. Stylized Clear Transparent Umbrella leaning gently on the right end of bench!
umb_x, umb_y, umb_z = 1.65, 2.32, 0.96
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.58, location=(umb_x, umb_y, umb_z + 0.25))
canopy = bpy.context.active_object
canopy.name = "ClearUmbrellaCanopy"
# Cut lower hemisphere to make open umbrella dome
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="DESELECT")
bpy.ops.object.mode_set(mode="OBJECT")
for v in canopy.data.vertices:
    if v.co.z < 0.14:
        v.select = True
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.delete(type="VERT")
bpy.ops.object.mode_set(mode="OBJECT")
canopy.rotation_euler = Euler((math.radians(24), math.radians(-18), 0), "XYZ")
canopy.data.materials.append(mat_clear_umbrella)

bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=0.92, location=(umb_x + 0.12, umb_y - 0.12, umb_z + 0.08))
stick = bpy.context.active_object
stick.rotation_euler = Euler((math.radians(24), math.radians(-18), 0), "XYZ")
stick.data.materials.append(mat_white_handle)

# 8. Background Old-Town Apartment Facade + Glowing Warm Windows + Distant Streetlights
for bx, by, bw, bh in [(-4.2, 7.6, 5.4, 7.8), (1.8, 7.8, 5.8, 8.6), (7.8, 8.2, 5.4, 7.2)]:
    bpy.ops.mesh.primitive_cube_add(size=1, location=(bx, by, bh / 2))
    bld = bpy.context.active_object
    bld.scale = (bw, 3.0, bh)
    bld.data.materials.append(mat_building)
    # Glowing windows grid
    for row in range(3):
        for col in range(-1, 2):
            if (row + col + int(bx)) % 2 == 0:
                bpy.ops.mesh.primitive_plane_add(
                    size=1,
                    location=(bx + col * 1.45, by - 1.52, 2.2 + row * 1.85),
                    rotation=(math.radians(90), 0, 0),
                )
                win = bpy.context.active_object
                win.scale = (0.78, 1.08, 1.0)
                win.data.materials.append(mat_window_glow)

# Distant warm bokeh streetlamps fading down the rainy avenue
for dx in (-7.5, 6.2, 11.5):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=4.4, location=(dx, 3.0, 2.2))
    bpy.context.active_object.data.materials.append(mat_iron)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(dx, 3.0, 4.4))
    bpy.context.active_object.data.materials.append(mat_bulb)
    bpy.ops.object.light_add(type="POINT", location=(dx, 2.8, 4.1))
    dl = bpy.context.active_object
    dl.data.energy = 180.0
    dl.data.color = (1.0, 0.72, 0.35)

# 9. Scattered wet fallen autumn leaves + 3D slanted rain streaks catching amber light!
rng = random.Random(42)
for _ in range(28):
    lx = rng.uniform(-3.2, 3.4)
    ly = rng.uniform(1.3, 3.4)
    bpy.ops.mesh.primitive_circle_add(vertices=6, radius=rng.uniform(0.05, 0.09), fill_type="NGON", location=(lx, ly, 0.19))
    lf = bpy.context.active_object
    lf.rotation_euler = Euler((0, 0, rng.uniform(0, 6.28)), "XYZ")
    lf.data.materials.append(mat_leaf)

for _ in range(95):
    rx = rng.uniform(-4.5, 4.5)
    ry = rng.uniform(-1.5, 4.8)
    rz = rng.uniform(0.5, 5.2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=4, radius=0.0045, depth=rng.uniform(0.22, 0.42), location=(rx, ry, rz))
    drop = bpy.context.active_object
    drop.rotation_euler = Euler((0, math.radians(10), 0), "XYZ")
    drop.data.materials.append(mat_rain)

# 10. Animated Cinema Camera (35mm focal length, shallow DoF on bench & Lamp 07)
bpy.ops.object.camera_add(location=(-2.8, -5.2, 1.55))
cam = bpy.context.active_object
cam.name = "CinemaCamera"
scene.camera = cam
cam.data.lens = 38.0
cam.data.dof.use_dof = True
cam.data.dof.focus_distance = 7.4
cam.data.dof.aperture_fstop = 2.8

# Aim camera cleanly at bench + 07 lamp center
target = Vector((0.15, 2.1, 1.65))
direction = target - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

# Keyframe gentle 3D dolly push-in across frames 1..90
cam.keyframe_insert(data_path="location", frame=1)
cam.location = Vector((-1.95, -4.35, 1.62))
direction2 = target - cam.location
cam.rotation_euler = direction2.to_track_quat("-Z", "Y").to_euler()
cam.keyframe_insert(data_path="location", frame=90)
cam.keyframe_insert(data_path="rotation_euler", frame=90)

# Render middle hero frame 45 & save editable .blend project
scene.frame_set(45)
bpy.ops.wm.save_as_mainfile(filepath=str(BLEND_PATH))

scene.render.filepath = str(PREVIEW_PNG)
scene.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
print(f"SAVED BLEND: {BLEND_PATH}")
print(f"RENDERED 3D PREVIEW: {PREVIEW_PNG}")
