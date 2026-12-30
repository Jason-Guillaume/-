#!/usr/bin/env python3
"""
Unified 3D Dynamic AI-Manju (3D 国漫精模 × 新海诚唯美漫剧光影) Production Factory.
Features:
  - 100% locked FF7R / Love-and-Deepspace 3D CG donghua character shader (zero 2D black outlines, zero style drift).
  - Local A800 MiniMax H3 20-step NON-TURBO full model + <Picture 1> + [0s-Xs] bold physical acting timeline.
  - Mandatory active environmental physics (continuously falling/streaking rain, drifting clouds, moving water/wind - NEVER frozen rain/snow).
  - Native 1.0x 24fps crisp anime editing (hard cuts inside scenes, 0.45s dissolves only at scene/time transitions).
  - Exact +-0.1s audio-verified lyrics + minimal top-left SceneTag stamps.
  - Dual-engine pipelining: --phase chars | keyframes | videos | assemble | watch-gpu.
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import os
import random
import re
import shutil
import subprocess
import sys
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import requests
from PIL import Image, ImageDraw

STUDIO_ROOT = Path(__file__).resolve().parent
COMFY_BASE_URL = os.environ.get("COMFY_BASE_URL", "http://127.0.0.1:8188").rstrip("/")
COMFY_OUT_DIR = Path(os.environ.get("COMFY_OUTPUT_DIR", "/mnt/data/minimax-h3/ComfyUI/output"))

DEFAULT_UNET = "minimax_h3_fl2va_pruned_int8_convrot.safetensors"
DEFAULT_CLIP = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
DEFAULT_VIDEO_VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
DEFAULT_AUDIO_VAE = "minimax_h3_audio_vae_fp32.safetensors"
DEFAULT_TURBO_LORA = "minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors"

STYLE_LOCK_3DCG = (
    "High-budget theatrical 3D CG stylized Chinese donghua film still (Love and Deepspace / Final Fantasy VII Remake "
    "sculpted 3D CG character modeling set inside a breathtaking Makoto Shinkai luminous cinematic anime drama world). "
    "Match the EXACT 3D CG rendering shader of the character reference images: STRICTLY ZERO 2D black ink outlines, "
    "ZERO flat cel-shaded cartoon lines, ZERO Pixar big-eyed caricature, ZERO uncanny weathered live-action pores. "
    "Luminous flawless translucent 3D porcelain skin subsurface glow, individually rendered volumetric 3D silk hair strands, "
    "deep glassy 3D eyes with crisp catchlights, physically woven 3D fabric drape and metallic sheen, "
    "cinematic anamorphic depth of field, atmospheric volumetric lighting. "
    "STRICTLY ZERO text, ZERO letters, ZERO numbers, ZERO watermarks, ZERO logos, ZERO subtitles anywhere."
)

STYLE_LOCK_3DCG_SCENE = (
    "High-budget theatrical 3D CG animated feature-film environment & prop cinematography still "
    "(Unreal Engine 5 filmic ray-traced 3D world inside a breathtaking Makoto Shinkai luminous cinematic anime drama world — "
    "pure scenery / object photography ONLY: STRICTLY ZERO humans, ZERO people, ZERO women, ZERO men, ZERO faces, ZERO silhouettes). "
    "STRICTLY ZERO 2D black ink outlines, ZERO flat cel-shaded cartoon lines, ZERO comic sketch lines. "
    "Physically based 3D glass, metal, wood, water, clouds, rain streaks, and atmospheric volumetric god-rays, "
    "rich anamorphic depth of field matching theatrical 3D Chinese donghua cinema color grading. "
    "STRICTLY ZERO text, ZERO letters, ZERO numbers, ZERO watermarks, ZERO logos, ZERO subtitles anywhere."
)

NEG_LOCK_3DCG = (
    "2D black ink outlines, flat 2D anime linework, manga sketch lines, cel-shaded 2D cartoon, "
    "Pixar caricature, chibi, uncanny weathered real-human skin pores, waxy old 3D photo, "
    "text, letters, numbers, digits, readable displays, watermarks, logos, subtitles, "
    "extra fingers, distorted hands, low-cut neckline, revealing cleavage"
)

PACE_LOCK = threading.Lock()
_LAST_START = 0.0


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def pace_request(min_interval: float) -> None:
    global _LAST_START
    if min_interval <= 0:
        return
    with PACE_LOCK:
        now = time.time()
        wait = _LAST_START + min_interval - now
        if wait > 0:
            time.sleep(wait)
        _LAST_START = time.time()


def prepare_ref(rp: Path, max_edge: int = 1024) -> tuple[str, io.BytesIO, str]:
    im = Image.open(rp).convert("RGB")
    w, h = im.size
    if max(w, h) > max_edge:
        sc = max_edge / max(w, h)
        im = im.resize((int(w * sc), int(h * sc)), getattr(Image, "Resampling", Image).LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=92, optimize=True)
    buf.seek(0)
    return (rp.with_suffix(".jpg").name, buf, "image/jpeg")


def probe_dur(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(path)], text=True
    )
    return float(json.loads(out)["format"]["duration"])


def load_manifest(song: str) -> tuple[Path, Path, dict[str, Any]]:
    song_dir = STUDIO_ROOT / song
    work_dir = song_dir / "manju_3d"
    mp = work_dir / "manifest.json"
    if not mp.exists():
        raise FileNotFoundError(f"Missing manifest: {mp}")
    return song_dir, work_dir, json.loads(mp.read_text(encoding="utf-8"))


def call_mengma_image(
    out_path: Path,
    prompt: str,
    size: str,
    ref_paths: list[Path],
    quality: str,
    min_interval: float,
    retries: int,
    overwrite: bool,
    label: str,
    neg_extra: str = "",
) -> dict[str, Any]:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and not overwrite and out_path.stat().st_size > 10240:
        im = Image.open(out_path)
        return {"id": label, "status": "OK", "cached": True, "size": f"{im.size[0]}x{im.size[1]}"}

    api_key = os.environ["GPT_IMAGE_API_KEY"]
    base_url = os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1").rstrip("/")
    model = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst")
    headers = {"Authorization": "Bearer " + api_key}
    neg = f"{NEG_LOCK_3DCG}, {neg_extra}" if neg_extra else NEG_LOCK_3DCG
    full_prompt = f"{prompt} Strictly avoid: {neg}."
    cur_q = quality
    t0 = time.time()
    last_err = ""

    for attempt in range(1, retries + 2):
        pace_request(min_interval)
        try:
            if ref_paths:
                url = f"{base_url}/images/edits"
                fk_primary = "image[]" if len(ref_paths) > 1 else "image"
                data_fields = {
                    "model": model, "prompt": full_prompt, "size": size,
                    "quality": cur_q, "background": "opaque", "output_format": "png",
                }
                resp = None
                for fk in ([fk_primary, "image"] if fk_primary == "image[]" else [fk_primary]):
                    files = [(fk, prepare_ref(rp)) for rp in ref_paths]
                    resp = requests.post(url, headers=headers, data=data_fields, files=files, timeout=240)
                    if resp.status_code != 400:
                        break
                assert resp is not None
            else:
                url = f"{base_url}/images/generations"
                resp = requests.post(
                    url, headers=headers,
                    json={
                        "model": model, "prompt": full_prompt, "size": size,
                        "quality": cur_q, "background": "opaque", "output_format": "png",
                    },
                    timeout=240,
                )

            if resp.status_code in (429, 500, 502, 503, 504, 520, 522, 524) and attempt <= retries:
                if resp.status_code == 524 and cur_q == "high":
                    cur_q = "medium"
                wait_s = 16 if "rate_limit" in resp.text.lower() else 10 * attempt
                print(f"  [WARN] {label} HTTP {resp.status_code} (try {attempt}), retry in {wait_s}s...", flush=True)
                time.sleep(wait_s)
                continue
            if resp.status_code >= 400:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:250]}")

            item = resp.json()["data"][0]
            raw = base64.b64decode(item["b64_json"]) if item.get("b64_json") else requests.get(item["url"], timeout=120).content
            im = Image.open(io.BytesIO(raw))
            im.load()
            if im.format != "PNG":
                buf = io.BytesIO()
                im.save(buf, format="PNG", optimize=True)
                raw = buf.getvalue()
            out_path.write_bytes(raw)
            dt = round(time.time() - t0, 1)
            print(f"  [OK]   {label} ({im.size[0]}x{im.size[1]}, {len(raw)//1024} KB, {dt}s, refs={len(ref_paths)})", flush=True)
            return {"id": label, "status": "OK", "cached": False, "size": f"{im.size[0]}x{im.size[1]}", "elapsed_s": dt}
        except Exception as exc:
            last_err = str(exc)
            if "HTTP 402" in last_err or "insufficient_balance" in last_err or "HTTP 401" in last_err:
                break
            if attempt <= retries:
                time.sleep(8 * attempt)
            else:
                break
    print(f"  [FAIL] {label} ({time.time()-t0:.1f}s): {last_err}", flush=True)
    return {"id": label, "status": "FAIL", "error": last_err}


# ---------------- PHASE 0: 3D CG DONGHUA CHARACTER SHEETS ----------------
def run_chars(song: str, quality: str, min_interval: float, retries: int, overwrite: bool) -> int:
    song_dir, work_dir, manifest = load_manifest(song)
    char_dir = work_dir / "chars"
    char_dir.mkdir(parents=True, exist_ok=True)
    chars = manifest.get("characters", [])
    if not chars:
        print(f"[{song}] No character specs in manifest (using pre-existing chars).", flush=True)
        return 0

    def resolve_ref(r: str) -> Path:
        p = Path(r)
        if p.is_absolute():
            return p
        for base in (char_dir, work_dir, song_dir, STUDIO_ROOT):
            if (base / r).exists():
                return base / r
        return char_dir / r

    pending = list(chars)
    wave_idx = 0
    while pending:
        wave_idx += 1
        # Auto-crop any already-cached sheets before checking readiness
        for c in chars:
            if c.get("crop_portrait"):
                src_p = char_dir / f"{c['id']}.png"
                dst_p = char_dir / c["crop_portrait"]
                if src_p.exists() and (overwrite or not dst_p.exists()):
                    im = Image.open(src_p)
                    w, h = im.size
                    im.crop((0, 0, int(w * 0.55), h)).save(dst_p)
        ready = [c for c in pending if all(resolve_ref(r).exists() for r in c.get("refs", []))]
        if not ready:
            ready = pending
        pending = [c for c in pending if c not in ready]
        print(f"\n=== [{song}] Phase 0 Wave {wave_idx}: 3D Donghua Characters ({len(ready)}, q={quality}) ===", flush=True)
        with ThreadPoolExecutor(max_workers=min(4, len(ready))) as pool:
            futs = [
                pool.submit(
                    call_mengma_image,
                    char_dir / f"{c['id']}.png",
                    f"{STYLE_LOCK_3DCG} {c['prompt']}",
                    c.get("size", "1024x1536" if c.get("refs") else "1536x1024"),
                    [resolve_ref(r) for r in c.get("refs", [])],
                    quality, min_interval, retries, overwrite, f"[{song}] {c['id']}", manifest.get("negative_extra", ""),
                )
                for c in ready
            ]
            rw = [f.result() for f in as_completed(futs)]
        if any(x["status"] != "OK" for x in rw):
            return 1
        for c in ready:
            if c.get("crop_portrait"):
                src_p = char_dir / f"{c['id']}.png"
                dst_p = char_dir / c["crop_portrait"]
                im = Image.open(src_p)
                w, h = im.size
                im.crop((0, 0, int(w * 0.55), h)).save(dst_p)

    # Build character QC sheet
    imgs = [(c["id"], char_dir / f"{c['id']}.png") for c in chars if (char_dir / f"{c['id']}.png").exists()]
    if imgs:
        cols, cw, ch, hh, pad = min(4, len(imgs)), 380, 380, 26, 10
        rows = (len(imgs) + cols - 1) // cols
        canvas = Image.new("RGB", (cols * cw + (cols + 1) * pad, rows * (ch + hh) + (rows + 1) * pad), (18, 20, 26))
        draw = ImageDraw.Draw(canvas)
        for i, (cid, p) in enumerate(imgs):
            r, c = divmod(i, cols)
            x, y = pad + c * (cw + pad), pad + r * (ch + hh + pad)
            draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
            draw.text((x + 6, y + 6), cid[:44], fill=(245, 245, 245))
            im = Image.open(p).convert("RGB")
            im.thumbnail((cw, ch), getattr(Image, "Resampling", Image).LANCZOS)
            ox = x + (cw - im.size[0]) // 2
            oy = y + hh + (ch - im.size[1]) // 2
            canvas.paste(im, (ox, oy))
        dest = work_dir / "qc_chars_3d.jpg"
        canvas.save(dest, quality=90)
        print(f"  [QC] [{song}] Character sheet -> {dest}", flush=True)
    return 0


# ---------------- PHASE 1: UNIFIED 3D CG KEYFRAMES ----------------
def build_kf_sheets(work_dir: Path, shots: list[dict[str, Any]]) -> list[Path]:
    kf_dir = work_dir / "keyframes"
    imgs = [(s["id"], kf_dir / f"{s['id']}.png", s["out_dur"]) for s in shots if (kf_dir / f"{s['id']}.png").exists()]
    if not imgs:
        return []
    out_sheets = []
    chunk_sz = 20  # 4x5 grids -> super sharp and easy to inspect!
    for part_i in range(0, len(imgs), chunk_sz):
        chunk = imgs[part_i:part_i + chunk_sz]
        cols, cw, ch, hh, pad = 4, 384, 256, 26, 10
        rows = (len(chunk) + cols - 1) // cols
        canvas = Image.new("RGB", (cols * cw + (cols + 1) * pad, rows * (ch + hh) + (rows + 1) * pad), (18, 20, 26))
        draw = ImageDraw.Draw(canvas)
        for idx, (sid, p, od) in enumerate(chunk):
            r, c = divmod(idx, cols)
            x, y = pad + c * (cw + pad), pad + r * (ch + hh + pad)
            draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
            draw.text((x + 8, y + 6), f"{sid} ({od}s)", fill=(245, 245, 245))
            canvas.paste(Image.open(p).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
        dest = work_dir / f"qc_kf_part{part_i // chunk_sz + 1}.jpg"
        canvas.save(dest, quality=88)
        out_sheets.append(dest)
    return out_sheets


def run_keyframes(song: str, wanted: set[str] | None, concurrency: int, quality: str, min_interval: float, retries: int, overwrite: bool) -> int:
    song_dir, work_dir, manifest = load_manifest(song)
    kf_dir = work_dir / "keyframes"
    char_dir = work_dir / "chars"
    kf_dir.mkdir(parents=True, exist_ok=True)
    style_extra = manifest.get("style_extra", "")
    neg_extra = manifest.get("negative_extra", "")

    def resolve_path(r: str) -> Path:
        p = Path(r)
        if p.is_absolute():
            return p
        for base in (char_dir, kf_dir, work_dir, song_dir, STUDIO_ROOT):
            if (base / r).exists():
                return base / r
        return char_dir / r

    # Copy any pre-verified reusable keyframes first
    for s in manifest["shots"]:
        if s.get("reuse_kf"):
            src = resolve_path(s["reuse_kf"])
            dst = kf_dir / f"{s['id']}.png"
            if src.exists() and (overwrite or not dst.exists()):
                shutil.copy2(src, dst)

    shots = [s for s in manifest["shots"] if (not s.get("reuse_kf")) and (wanted is None or s["id"] in wanted)]
    print(f"\n=== [{song}] Keyframes ({len(shots)} to check/gen | concurrency={concurrency} | q={quality}) ===", flush=True)
    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=min(concurrency, max(1, len(shots)))) as pool:
        futs = []
        for s in shots:
            rps = [resolve_path(r) for r in s.get("refs", [])]
            is_char = bool(s.get("is_char", True))
            allow_human_kf = is_char or bool(s.get("kf_allow_human", False))
            base_style = STYLE_LOCK_3DCG if allow_human_kf else STYLE_LOCK_3DCG_SCENE
            shot_neg = neg_extra if allow_human_kf else (f"humans, people, person, woman, man, girl, face, portrait, character, {neg_extra}".strip(", "))
            extra_neg = s.get("extra_neg", "")
            if extra_neg:
                shot_neg = f"{extra_neg}, {shot_neg}".strip(", ")
            prompt = f"{base_style} {style_extra} {s['key_prompt']}"
            futs.append(pool.submit(
                call_mengma_image, kf_dir / f"{s['id']}.png", prompt, "1536x1024",
                rps, quality, min_interval, retries, overwrite, f"[{song}] KF {s['id']}", shot_neg,
            ))
        for f in as_completed(futs):
            results.append(f.result())
    sheets = build_kf_sheets(work_dir, manifest["shots"])
    ok = sum(1 for r in results if r["status"] == "OK")
    print(f"=== [{song}] Keyframes Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | Sheets={[x.name for x in sheets]} ===", flush=True)
    return 0 if ok == len(shots) else 1


# ---------------- PHASE 2: LOCAL A800 20-STEP NON-TURBO VIDEOS ----------------
def upload_image(img_path: Path, tag: str) -> str:
    with img_path.open("rb") as f:
        r = requests.post(
            f"{COMFY_BASE_URL}/upload/image",
            files={"image": (f"{tag}_{img_path.name}", f, "image/png")},
            data={"overwrite": "true"}, timeout=30,
        )
    r.raise_for_status()
    return r.json()["name"]


def duration_to_frames(dur: float) -> int:
    # 90f = 3.75s, 107f = 4.46s, 124f = 5.17s (17k+5 grid)
    need = max(90, int(round((dur + 0.25) * 24)))
    return need + (5 - (need % 17)) % 17


def build_video_workflow(
    uploaded_img: str, prompt: str, width: int, height: int, frames: int, steps: int, seed: int, prefix: str,
    use_turbo: bool = False, lora_strength: float = 1.0,
) -> dict[str, Any]:
    wf: dict[str, Any] = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": DEFAULT_UNET, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": DEFAULT_CLIP, "type": "minimax", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_VIDEO_VAE}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_AUDIO_VAE}},
        "16": {"class_type": "LoadImage", "inputs": {"image": uploaded_img}},
    }
    if use_turbo:
        wf["5"] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": ["1", 0], "lora_name": DEFAULT_TURBO_LORA, "strength_model": lora_strength},
        }
        model_ref = ["5", 0]
    else:
        model_ref = ["1", 0]
    wf.update({
        "6": {
            "class_type": "MiniMaxH3ImageToVideo",
            "inputs": {"clip": ["2", 0], "vae": ["3", 0], "prompt": prompt, "width": width, "height": height, "length": frames, "first_frame": ["16", 0]},
        },
        "7": {"class_type": "BasicGuider", "inputs": {"model": model_ref, "conditioning": ["6", 0]}},
        "8": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
        "9": {"class_type": "BasicScheduler", "inputs": {"model": model_ref, "scheduler": "simple", "steps": steps, "denoise": 1.0}},
        "10": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "11": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["10", 0], "guider": ["7", 0], "sampler": ["8", 0], "sigmas": ["9", 0], "latent_image": ["6", 1]}},
        "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["3", 0]}},
        "13": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["11", 0], "vae": ["4", 0]}},
        "14": {
            "class_type": "CreateVideo",
            "inputs": {"images": ["12", 0], "audio": ["13", 0], "fps": 24.0, "bit_depth": 8, "color_space": "sRGB", "chroma_subsampling": "auto", "codec": "none"},
        },
        "15": {"class_type": "SaveVideo", "inputs": {"video": ["14", 0], "filename_prefix": prefix, "format": "mp4", "codec": "h264"}},
    })
    return wf


def build_video_qc_sheets(work_dir: Path, shots: list[dict[str, Any]]) -> list[Path]:
    clip_dir = work_dir / "clips"
    tmp = work_dir / "_vid_qc_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    rows = []
    for s in shots:
        mp4 = clip_dir / f"{s['id']}.mp4"
        if not mp4.exists() or mp4.stat().st_size < 40000:
            continue
        d = probe_dur(mp4)
        mb = mp4.stat().st_size / (1024 * 1024)
        fs = []
        for lbl, tpos in [("h", 0.2), ("m", d * 0.5), ("t", max(0.3, d - 0.3))]:
            jpg = tmp / f"{s['id']}_{lbl}.jpg"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{tpos:.2f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "4", str(jpg)], check=True)
            fs.append(jpg)
        rows.append((s["id"], d, mb, fs))

    out_sheets = []
    chunk_sz = 12
    for pi in range(0, len(rows), chunk_sz):
        chunk = rows[pi:pi + chunk_sz]
        cw, ch, hh, pad = 320, 180, 24, 8
        canvas = Image.new("RGB", (3 * cw + 4 * pad, len(chunk) * (ch + hh) + (len(chunk) + 1) * pad), (18, 20, 26))
        draw = ImageDraw.Draw(canvas)
        for ri, (vid, d, mb, fs) in enumerate(chunk):
            y = pad + ri * (ch + hh + pad)
            for ci, (fp, lbl) in enumerate(zip(fs, [f"{vid} HEAD", f"{vid} MID ({d/2:.1f}s)", f"{vid} TAIL ({d:.1f}s|{mb:.1f}MB)"])):
                x = pad + ci * (cw + pad)
                draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
                draw.text((x + 6, y + 6), lbl, fill=(245, 245, 245))
                canvas.paste(Image.open(fp).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
        dest = work_dir / f"qc_vid_part{pi // chunk_sz + 1}.jpg"
        canvas.save(dest, quality=85)
        out_sheets.append(dest)
    shutil.rmtree(tmp, ignore_errors=True)
    return out_sheets


def render_one_clip(
    work_dir: Path, tag: str, s: dict[str, Any], width: int, height: int, steps: int, overwrite: bool,
    use_turbo: bool = False,
) -> bool:
    clip_dir = work_dir / "clips"
    kf_dir = work_dir / "keyframes"
    clip_dir.mkdir(parents=True, exist_ok=True)
    out_mp4 = clip_dir / f"{s['id']}.mp4"

    if s.get("reuse_clip") and not overwrite:
        src = Path(s["reuse_clip"])
        if src.exists():
            if not out_mp4.exists():
                shutil.copy2(src, out_mp4)
                print(f"  [REUSE] [{tag}] {s['id']} <- {src.name}", flush=True)
            return True

    if out_mp4.exists() and not overwrite and out_mp4.stat().st_size > 40000:
        return True

    kf = kf_dir / f"{s['id']}.png"
    if not kf.exists():
        return False

    frames = duration_to_frames(float(s["out_dur"]))
    up = upload_image(kf, tag)
    seed = random.randint(1, 2**52)
    prefix = f"{tag}_{s['id']}_{uuid.uuid4().hex[:6]}"

    # Weather-aware living atmosphere rule: strict word-boundary regex so words like
    # "restrained / drains / train / grain / strain" NEVER trigger rain on sunny/indoor clips!
    vp_low = re.sub(r"\b(no|zero|without|after the|cleared|passed)\s+(rain|storm|snow)\b", "", s["vid_prompt"].lower())
    has_rain = bool(re.search(
        r"\b(rain|raining|rainy|raindrops?|rainwater|downpour|drizzle|storm|stormy|thunderstorm|umbrella|puddles?|typhoon|wipers?|wet glass|pouring rain)\b",
        vp_low,
    ))
    has_snow = bool(re.search(
        r"\b(snow|snowing|snowy|snowflakes?|blizzard|flurry|flurries)\b",
        vp_low,
    ))
    if has_rain and not has_snow:
        env_rule = (
            " Active living storm physics across every frame: continuous fast-falling rain streaks and flowing water streams on glass (never paused or frozen drops)."
        )
    elif has_snow and not has_rain:
        env_rule = (
            " Active living winter physics across every frame: continuous gently drifting falling dry snowflakes in cold air (strictly dry winter air)."
        )
    elif has_rain and has_snow:
        env_rule = (
            " Active living weather physics across every frame: continuous falling precipitation and wind motion."
        )
    else:
        env_rule = (
            " Crisp clear dry atmosphere matching the exact scene lighting: completely clear dry air and spotless clean dry glass, natural subtle motion of air, light, cloth, and hair only."
        )
    if s.get("is_char", True):
        tail_rule = env_rule + " Single unbroken smooth 3D camera take, natural subtle acting with closed lips unless brief surprise, clean borderless cinema frame."
    else:
        tail_rule = env_rule + " Pure tranquil scenery and still objects only across the entire take, completely empty serene environment, single unbroken smooth 3D cinema camera glide."

    full_prompt = s["vid_prompt"].rstrip() + "\n\n" + tail_rule.strip()
    ts = time.time()
    wf = build_video_workflow(up, full_prompt, width, height, frames, steps, seed, prefix, use_turbo=use_turbo)
    q = requests.post(f"{COMFY_BASE_URL}/prompt", json={"prompt": wf, "client_id": f"{tag}-{s['id']}"}, timeout=30)
    q.raise_for_status()
    pid = q.json()["prompt_id"]
    mtag = "T4" if use_turbo else f"{steps}stp"
    print(f"  [GPU]  [{tag}] {s['id']} ({width}x{height}, {frames}f, {mtag}, pid={pid[:8]})...", flush=True)

    deadline = time.time() + 900
    saved = None
    while time.time() < deadline:
        time.sleep(3.0)
        hr = requests.get(f"{COMFY_BASE_URL}/history/{pid}", timeout=15)
        if hr.status_code != 200:
            continue
        hist = hr.json()
        if pid not in hist:
            continue
        entry = hist[pid]
        st = entry.get("status", {})
        if st.get("status_str") == "error":
            raise RuntimeError(f"ComfyUI error on {s['id']}: {st.get('messages')}")
        no = entry.get("outputs", {}).get("15", {})
        cands = (no.get("videos") or []) + (no.get("images") or []) + (no.get("gifs") or [])
        if cands:
            it = cands[0]
            saved = (COMFY_OUT_DIR / it["subfolder"] / it["filename"]) if it.get("subfolder") else (COMFY_OUT_DIR / it["filename"])
            break
        if st.get("completed"):
            break
    if not saved or not saved.exists():
        ms = sorted(COMFY_OUT_DIR.rglob(f"{prefix}*.mp4"))
        saved = ms[-1] if ms else None
    if not saved or not saved.exists():
        print(f"  [FAIL] [{tag}] {s['id']}: timeout", flush=True)
        return False
    shutil.copy2(saved, out_mp4)
    print(f"  [OK]   [{tag}] VID {s['id']} ({out_mp4.stat().st_size//1024} KB, {time.time()-ts:.1f}s)", flush=True)
    return True


def run_videos(
    song: str, wanted: set[str] | None, width: int, height: int, steps: int, overwrite: bool,
    wait_kf: bool = False, mode: str = "full", char_steps: int = 12,
) -> int:
    song_dir, work_dir, manifest = load_manifest(song)
    tag = manifest.get("slug", "manju")
    shots = [s for s in manifest["shots"] if wanted is None or s["id"] in wanted]
    if mode == "hybrid":
        # Two contiguous passes so ComfyUI patches/unpatches Turbo LoRA only ONCE per song!
        scenery_shots = [s for s in shots if not s.get("is_char", True)]
        char_shots = [s for s in shots if s.get("is_char", True)]
        ordered = [(s, True, 4) for s in scenery_shots] + [(s, False, char_steps) for s in char_shots]
        label = f"HYBRID Plan-A (scenery={len(scenery_shots)}@T4, char={len(char_shots)}@{char_steps}stp)"
    elif mode == "turbo":
        ordered = [(s, True, 4) for s in shots]
        label = "TURBO 4-step"
    else:
        ordered = [(s, False, steps) for s in shots]
        label = f"{steps}-step NON-TURBO"
    print(f"\n=== [{song}] Local A800 {label} ({len(shots)} clips | {width}x{height} | wait_kf={wait_kf}) ===", flush=True)
    t0 = time.time()
    pending = list(ordered)
    ok_ids: set[str] = set()
    idle_loops = 0
    while pending:
        progressed = False
        next_pending = []
        for s, ut, stp in pending:
            if render_one_clip(work_dir, tag, s, width, height, stp, overwrite, use_turbo=ut):
                ok_ids.add(s["id"])
                progressed = True
            else:
                next_pending.append((s, ut, stp))
        pending = next_pending
        if not pending:
            break
        if not wait_kf:
            print(f"  [SKIP] {len(pending)} clips missing keyframes: {[x[0]['id'] for x in pending[:8]]}", flush=True)
            break
        if progressed:
            idle_loops = 0
        else:
            idle_loops += 1
            if idle_loops > 120:  # 10 min without new keyframes -> bail
                print(f"  [TIMEOUT] Waiting for keyframes: {[x[0]['id'] for x in pending[:8]]}", flush=True)
                break
            time.sleep(5.0)

    sheets = build_video_qc_sheets(work_dir, manifest["shots"])
    print(f"=== [{song}] Videos Done in {time.time()-t0:.1f}s | OK={len(ok_ids)}/{len(shots)} | QC={[x.name for x in sheets]} ===", flush=True)
    return 0 if len(ok_ids) == len(shots) else 1


# ---------------- PHASE 3: 1080P 1.0x NATIVE-SPEED FINAL MV ASSEMBLY ----------------
def ass_time(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def run_assemble(song: str) -> int:
    song_dir, work_dir, manifest = load_manifest(song)
    clip_dir = work_dir / "clips"
    out_dir = work_dir / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    audio_path = song_dir / "audio" / "song_master.mp3"
    audio_dur = probe_dur(audio_path)
    t0 = time.time()

    fps = 24
    dissolve_dur = 0.45
    shots = manifest["shots"]

    # Load verified lyrics
    lyrics: list[tuple[float, float, str]] = []
    if manifest.get("lyrics_file"):
        lp = Path(manifest["lyrics_file"])
        if not lp.is_absolute():
            lp = work_dir / lp
        lyrics = [(float(a), float(b), str(c)) for a, b, c in json.loads(lp.read_text(encoding="utf-8"))]
    elif manifest.get("lyrics"):
        lyrics = [(float(a), float(b), str(c)) for a, b, c in manifest["lyrics"]]

    # Exact duration snapping on final shot so video matches audio_dur to +-0.05s at native 1.0x speed
    dissolve_cnt = sum(1 for s in shots[1:] if s.get("trans") == "dissolve")
    planned_dur = sum(float(s["out_dur"]) for s in shots) - dissolve_cnt * dissolve_dur
    diff = audio_dur - planned_dur
    if abs(diff) > 0.05:
        # Spread any small drift gently across last 3 shots (max +-0.5s each)
        per = diff / min(3, len(shots))
        for k in range(1, min(3, len(shots)) + 1):
            shots[-k]["out_dur"] = round(max(2.2, float(shots[-k]["out_dur"]) + per), 2)

    # Write ASS subtitles (clean cinema title ONLY — no "AI 漫剧" meta subtitle)
    ass_path = out_dir / "lyrics.ass"
    title = manifest.get("title", song)
    first_lyric_t = lyrics[0][0] if lyrics else 20.0
    title_end = min(8.5, max(5.0, first_lyric_t - 1.5))

    ass_lines = [
        f"""[Script Info]
Title: {title}
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Noto Serif CJK SC,48,&H00FFFFFF,&H000000FF,&H400A101C,&H8004060A,0,0,0,0,100,100,3.5,0,1,2.6,1.6,2,80,80,52,1
Style: Title,Noto Serif CJK SC,82,&H00FFFBF2,&H000000FF,&H5010141C,&H80080A0E,1,0,0,0,100,100,16,0,1,2.6,2.6,5,80,80,40,1
Style: SubTitle,Noto Sans CJK SC,28,&H30F0E8DC,&H000000FF,&H6010141C,&H80080A0E,0,0,0,0,100,100,6,0,1,1.6,1.2,5,80,80,40,1
Style: SceneTag,Noto Sans CJK SC,26,&H25F2F5FA,&H000000FF,&H500A101C,&H8004060A,0,0,0,0,100,100,5,0,1,1.6,1.0,7,68,60,44,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""
    ]
    ass_lines.append(f"Dialogue: 0,{ass_time(1.6)},{ass_time(title_end)},Title,,0,0,0,,{{\\fad(800,1100)\\pos(960,520)}}{title}")
    for st0, st1, stxt in manifest.get("scene_tags", []):
        ass_lines.append(f"Dialogue: 1,{ass_time(st0)},{ass_time(st1)},SceneTag,,0,0,0,,{{\\fad(350,550)}}{stxt}")
    for l0, l1, txt in lyrics:
        ass_lines.append(f"Dialogue: 0,{ass_time(l0)},{ass_time(l1)},Lyric,,0,0,0,,{{\\fad(140,160)}}{txt}")
    outro_t0 = max((lyrics[-1][1] + 2.5) if lyrics else (audio_dur - 7.5), audio_dur - 7.5)
    if outro_t0 < audio_dur - 1.8:
        ass_lines.append(f"Dialogue: 0,{ass_time(outro_t0)},{ass_time(audio_dur - 0.8)},SubTitle,,0,0,0,,{{\\fad(900,1200)\\pos(960,540)}}{title}")
    ass_path.write_text("\n".join(ass_lines) + "\n", encoding="utf-8")

    # Render each shot into 1920x1080 native 1.0x speed 24fps segment (with optional reverse)
    seg_dir = out_dir / "_segs"
    seg_dir.mkdir(parents=True, exist_ok=True)
    seg_info: list[tuple[Path, float, str]] = []
    for idx, s in enumerate(shots):
        src = clip_dir / f"{s['id']}.mp4"
        real_d = probe_dur(src)
        out_d = float(s["out_dur"])
        trim_st = 0.05
        avail = real_d - trim_st - 0.04
        rev_f = "reverse," if s.get("reverse") else ""
        if avail >= out_d:
            vf = (
                f"trim=start={trim_st:.3f}:duration={out_d:.3f},setpts=PTS-STARTPTS,{rev_f}"
                f"fps={fps},scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0.0,"
                f"setsar=1,format=yuv420p"
            )
        else:
            factor = out_d / max(0.5, avail)
            vf = (
                f"trim=start={trim_st:.3f}:duration={avail:.3f},setpts=PTS-STARTPTS,{rev_f}setpts=PTS*{factor:.6f},"
                f"fps={fps},scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0.0,"
                f"setsar=1,format=yuv420p"
            )
        seg_mp4 = seg_dir / f"{idx:03d}_{s['id']}.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", str(src),
            "-an", "-vf", vf, "-t", f"{out_d:.3f}",
            "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p",
            str(seg_mp4),
        ], check=True)
        seg_info.append((seg_mp4, probe_dur(seg_mp4), s.get("trans", "cut")))

    # Group consecutive hard-cut shots into super-blocks (concat demuxer = instant & tiny RAM!), then xfade ONLY across dissolve boundaries!
    blocks: list[tuple[Path, float]] = []
    cur_group: list[Path] = [seg_info[0][0]]
    cur_dur = seg_info[0][1]

    def flush_group(grp: list[Path], b_idx: int) -> tuple[Path, float]:
        if len(grp) == 1:
            return grp[0], probe_dur(grp[0])
        lst = seg_dir / f"blk_{b_idx:02d}.txt"
        lst.write_text("\n".join(f"file '{p.resolve()}'" for p in grp) + "\n", encoding="utf-8")
        bmp4 = seg_dir / f"blk_{b_idx:02d}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(bmp4)], check=True)
        return bmp4, probe_dur(bmp4)

    for i in range(1, len(seg_info)):
        p, d, tr = seg_info[i]
        if tr == "dissolve":
            blocks.append(flush_group(cur_group, len(blocks)))
            cur_group = [p]
            cur_dur = d
        else:
            cur_group.append(p)
            cur_dur += d
    blocks.append(flush_group(cur_group, len(blocks)))

    mm, ss = int(audio_dur // 60), int(audio_dur % 60)
    final_mp4 = out_dir / f"{song}_3D动态AI漫剧_{mm}m{ss:02d}s_1080p.mp4"

    inputs: list[str] = []
    for bp, _ in blocks:
        inputs += ["-i", str(bp)]
    inputs += ["-i", str(audio_path)]

    fc_parts: list[str] = []
    for i in range(len(blocks)):
        fc_parts.append(f"[{i}:v]fps={fps},settb=1/24000,setpts=PTS-STARTPTS[b{i}]")
    cur_lbl = "[b0]"
    cur_len = blocks[0][1]
    for i in range(1, len(blocks)):
        offset = cur_len - dissolve_dur
        out_lbl = f"[x{i}]"
        fc_parts.append(f"{cur_lbl}[b{i}]xfade=transition=fade:duration={dissolve_dur:.3f}:offset={offset:.3f},settb=1/24000{out_lbl}")
        cur_lbl = out_lbl
        cur_len = offset + blocks[i][1]

    ass_esc = str(ass_path).replace("\\", "\\\\").replace(":", "\\:")
    fc_parts.append(
        f"{cur_lbl}fade=t=in:st=0:d=1.0,fade=t=out:st={max(0, cur_len-3.0):.2f}:d=3.0,"
        f"ass='{ass_esc}',format=yuv420p[vout]"
    )

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(fc_parts),
        "-map", "[vout]", "-map", f"{len(blocks)}:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-shortest",
        str(final_mp4),
    ], check=True)

    fdur = probe_dur(final_mp4)
    fmb = final_mp4.stat().st_size / (1024 * 1024)
    print(f"  [OK] [{song}] FINAL 1080p 3D-MANJU MV -> {final_mp4.name} ({fdur:.2f}s, {fmb:.2f} MB, {len(shots)} shots, {len(blocks)} blocks, {time.time()-t0:.1f}s)", flush=True)

    # Gate-3 16-frame full-song final delivery sheet
    qc_tmp = out_dir / "_qc16"
    qc_tmp.mkdir(parents=True, exist_ok=True)
    cw, ch, hh, pad = 420, 236, 26, 10
    canvas = Image.new("RGB", (4 * cw + 5 * pad, 4 * (ch + hh) + 5 * pad), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)
    for idx in range(16):
        ts = int(4 + idx * (fdur - 10) / 15)
        jpg = qc_tmp / f"f_{idx:02d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(ts), "-i", str(final_mp4), "-frames:v", "1", "-q:v", "3", str(jpg)], check=True)
        r, c = divmod(idx, 4)
        x, y = pad + c * (cw + pad), pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
        draw.text((x + 8, y + 6), f"T={ts//60:02d}:{ts%60:02d} ({ts}s)", fill=(245, 245, 245))
        canvas.paste(Image.open(jpg).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
    qc16 = out_dir / "qc_final_mv_16frames.jpg"
    canvas.save(qc16, quality=88)
    shutil.rmtree(qc_tmp, ignore_errors=True)
    shutil.rmtree(seg_dir, ignore_errors=True)
    print(f"  [QC] [{song}] Final 16-frame sheet -> {qc16}", flush=True)
    return 0


def main() -> int:
    load_dotenv(STUDIO_ROOT / ".env")
    p = argparse.ArgumentParser()
    p.add_argument("--phase", choices=["chars", "keyframes", "videos", "assemble", "watch-gpu"], required=True)
    p.add_argument("--song", default="")
    p.add_argument("--songs", default="")
    p.add_argument("--ids", default="")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--min-interval", type=float, default=6.5)
    p.add_argument("--quality", default="medium", choices=["low", "medium", "high"])
    p.add_argument("--retries", type=int, default=4)
    p.add_argument("--width", type=int, default=1024)
    p.add_argument("--height", type=int, default=576)
    p.add_argument("--steps", type=int, default=20)
    p.add_argument("--mode", default="full", choices=["full", "hybrid", "turbo"])
    p.add_argument("--char-steps", type=int, default=12)
    p.add_argument("--overwrite", action="store_true")
    args = p.parse_args()

    wanted = {x.strip().upper() for x in args.ids.split(",") if x.strip()} if args.ids else None
    song_list = [x.strip() for x in (args.songs or args.song).split(",") if x.strip()]
    if not song_list:
        print("ERROR: specify --song or --songs", file=sys.stderr)
        return 2

    rc = 0
    for s in song_list:
        if args.phase == "chars":
            rc = rc or run_chars(s, args.quality, args.min_interval, args.retries, args.overwrite)
        elif args.phase == "keyframes":
            rc = rc or run_keyframes(s, wanted, args.concurrency, args.quality, args.min_interval, args.retries, args.overwrite)
        elif args.phase == "videos":
            rc = rc or run_videos(s, wanted, args.width, args.height, args.steps, args.overwrite, wait_kf=False, mode=args.mode, char_steps=args.char_steps)
        elif args.phase == "watch-gpu":
            r1 = run_videos(s, wanted, args.width, args.height, args.steps, args.overwrite, wait_kf=True, mode=args.mode, char_steps=args.char_steps)
            if r1 == 0:
                rc = rc or run_assemble(s)
            else:
                rc = 1
        elif args.phase == "assemble":
            rc = rc or run_assemble(s)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
