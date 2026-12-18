#!/usr/bin/env python3
"""
Auto-import VRoid Studio .vrm characters (linyu.vrm, suqing.vrm, guchuan.vrm)
into our Blender 4.5 LTS 3D Rainy-Night 07 Streetlamp Scene, apply natural
arm/head poses + facial BlendShape expressions (blink, gentle smile, sad/teary),
and render a verification 3D cinema frame (and optional animation clip!).

Run via:
  /Applications/Blender.app/Contents/MacOS/Blender -b -P import_vrm_scene.py
"""
from __future__ import annotations

import math
from pathlib import Path

import bpy
from mathutils import Euler, Vector

ROOT = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d")
MODELS_DIR = ROOT / "models"
BASE_BLEND = ROOT / "zhiyou_07_busstop.blend"
OUT_BLEND = ROOT / "zhiyou_07_with_vrm_cast.blend"
OUT_PNG = ROOT / "preview_07_vrm_cast.png"


def import_vrm(path: Path, name_prefix: str, location: tuple[float, float, float], rot_z_deg: float):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.vrm(filepath=str(path))
    added = [o for o in bpy.data.objects if o not in before]
    armature = next((o for o in added if o.type == "ARMATURE"), None)
    if armature:
        armature.name = f"{name_prefix}_Rig"
        armature.location = Vector(location)
        armature.rotation_euler = Euler((0, 0, math.radians(rot_z_deg)), "XYZ")
        # Relax A-pose arms naturally down by sides in Pose Mode
        bpy.context.view_layer.objects.active = armature
        bpy.ops.object.mode_set(mode="POSE")
        for bname, angles in [
            ("J_Bip_L_UpperArm", (0, 0, -52)),
            ("J_Bip_R_UpperArm", (0, 0, 52)),
            ("leftUpperArm", (0, 0, -52)),
            ("rightUpperArm", (0, 0, 52)),
            ("J_Bip_C_Head", (5, 0, 0)),
            ("head", (5, 0, 0)),
        ]:
            pb = armature.pose.bones.get(bname)
            if pb:
                pb.rotation_mode = "XYZ"
                pb.rotation_euler = Euler([math.radians(a) for a in angles], "XYZ")
        bpy.ops.object.mode_set(mode="OBJECT")
    return armature, added


def set_shape_key(objs: list[bpy.types.Object], keywords: tuple[str, ...], value: float) -> None:
    for obj in objs:
        if obj.type != "MESH" or not obj.data.shape_keys:
            continue
        for kb in obj.data.shape_keys.key_blocks:
            low = kb.name.lower()
            if any(k in low for k in keywords):
                kb.value = value


def main() -> int:
    if not BASE_BLEND.exists():
        raise FileNotFoundError(f"Missing base scene {BASE_BLEND}")

    bpy.ops.wm.open_mainfile(filepath=str(BASE_BLEND))
    scene = bpy.context.scene

    cast = [
        ("linyu", MODELS_DIR / "linyu.vrm", (-0.55, 2.05, 0.18), -168.0, ("smile", "joy", "happy"), 0.35),
        ("suqing", MODELS_DIR / "suqing.vrm", (0.55, 2.15, 0.18), 165.0, ("smile", "joy", "happy"), 0.55),
        ("guchuan", MODELS_DIR / "guchuan.vrm", (2.65, 2.55, 0.18), 195.0, ("smile", "calm"), 0.25),
    ]

    loaded = 0
    for name, fpath, loc, rz, expr_keys, expr_val in cast:
        if not fpath.exists():
            print(f"SKIP {name}: {fpath} not found yet")
            continue
        print(f"IMPORTING {name} from {fpath} ...")
        _, objs = import_vrm(fpath, name, loc, rz)
        set_shape_key(objs, expr_keys, expr_val)
        loaded += 1

    if loaded == 0:
        print("No .vrm files found in blender-3d/models/ yet. Place linyu.vrm / suqing.vrm / guchuan.vrm first.")
        return 0

    scene.frame_set(45)
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT_BLEND))
    scene.render.filepath = str(OUT_PNG)
    bpy.ops.render.render(write_still=True)
    print(f"DONE! Loaded {loaded} VRM characters -> {OUT_PNG}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
