#!/usr/bin/env python3
"""
Unified AI 3D Cinema MV Factory Engine (ai-mv-studio)
Drives any song that has a `storyboard_manifest.json` through:
  1. --phase keyframes : Mengma AI gpt-image-2.6-sunburst (concurrency=4, pace=6.5s, 1536x1024) + Gate-1 sheet
  2. --phase videos    : Local A800 GPU ComfyUI MiniMax H3 FL2VA I2V (1024x576, 4-step Turbo) + Gate-2 sheets
  3. --phase assemble  : FFmpeg 1080p true-xfade + muted AI audio + 320kbps master MP3 + Noto Serif CJK SC lyrics + Gate-3 12-frame sheet
  4. --phase queue-gpu : Continuous consumer queue running `videos` -> `assemble` across multiple songs back-to-back on local A800 GPU + CPU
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

GLOBAL_STYLE_3D = (
    "Hyper-realistic 3D CGI modern cinema film still, Unreal Engine 5 MetaHuman & Octane Render "
    "feature-film quality, true-to-life East Asian 7.5-head adult anatomical proportions (NOT Pixar/cartoon/anime), "
    "photorealistic skin subsurface scattering with fine natural pores, realistic iris reflections, individual "
    "hair strands, physically based realistic fabric weave and textures, 16:9 widescreen anamorphic cinema "
    "aspect ratio, natural film grain, shallow depth of field. STRICTLY ZERO text, ZERO letters, ZERO numbers, "
    "ZERO logos, ZERO watermarks, ZERO subtitles anywhere in the frame."
)

GLOBAL_NEG = (
    "Pixar, cartoon, anime, plastic skin, text, letters, numbers, readable displays, Roman numerals, "
    "Arabic digits, watermarks, subtitles, logos, extra fingers, distorted hands, tight skinny pants, "
    "low-cut neckline, revealing cleavage"
)

I2V_SILENT_SUFFIX = (
    " Hyper-realistic 3D cinema film motion, smooth unbroken single camera take, natural physics, "
    "no jump cuts, no split screen, no speaking, no subtitles, no on-screen text, no watermark, "
    "natural gaze away from camera."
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
    im.save(buf, format="JPEG", quality=90, optimize=True)
    buf.seek(0)
    return (rp.with_suffix(".jpg").name, buf, "image/jpeg")


def probe_dur(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(path)], text=True
    )
    return float(json.loads(out)["format"]["duration"])


def load_manifest(song: str) -> tuple[Path, dict[str, Any]]:
    sd = STUDIO_ROOT / song
    mp = sd / "storyboard_manifest.json"
    if not mp.exists():
        raise FileNotFoundError(f"Missing manifest: {mp}")
    return sd, json.loads(mp.read_text(encoding="utf-8"))


# ---------------- PHASE 1: KEYFRAMES ----------------
def gen_keyframe_one(
    song_dir: Path,
    manifest: dict[str, Any],
    shot: dict[str, Any],
    base_url: str,
    api_key: str,
    model: str,
    quality: str,
    min_interval: float,
    retries: int,
    overwrite: bool,
) -> dict[str, Any]:
    kf_dir = song_dir / "keyframes"
    kf_dir.mkdir(parents=True, exist_ok=True)
    out_path = kf_dir / f"{shot['id']}.png"
    if out_path.exists() and not overwrite and out_path.stat().st_size > 10240:
        im = Image.open(out_path)
        return {"id": shot["id"], "status": "OK", "cached": True, "size": f"{im.size[0]}x{im.size[1]}"}

    refs_dir = song_dir / "assets" / "01_refs"
    ref_paths = [refs_dir / r for r in shot.get("refs", [])]
    for rp in ref_paths:
        if not rp.exists():
            raise FileNotFoundError(f"Missing ref for {manifest['song']} {shot['id']}: {rp}")

    style_extra = manifest.get("style_extra", "")
    neg_extra = manifest.get("negative_extra", "")
    neg = f"{GLOBAL_NEG}, {neg_extra}" if neg_extra else GLOBAL_NEG
    prompt = f"{GLOBAL_STYLE_3D} {style_extra} {shot['key_prompt']} Strictly avoid: {neg}."
    headers = {"Authorization": "Bearer " + api_key}
    cur_q = quality
    t0 = time.time()
    last_err = ""

    for attempt in range(1, retries + 2):
        pace_request(min_interval)
        try:
            if ref_paths:
                url = f"{base_url.rstrip('/')}/images/edits"
                fk_primary = "image[]" if len(ref_paths) > 1 else "image"
                data_fields = {
                    "model": model,
                    "prompt": prompt,
                    "size": "1536x1024",
                    "quality": cur_q,
                    "background": "opaque",
                    "output_format": "png",
                }
                resp = None
                for fk in ([fk_primary, "image"] if fk_primary == "image[]" else [fk_primary]):
                    files = []
                    for rp in ref_paths:
                        fn, buf, mime = prepare_ref(rp)
                        files.append((fk, (fn, buf, mime)))
                    resp = requests.post(url, headers=headers, data=data_fields, files=files, timeout=240)
                    if resp.status_code != 400:
                        break
                assert resp is not None
            else:
                url = f"{base_url.rstrip('/')}/images/generations"
                resp = requests.post(
                    url,
                    headers=headers,
                    json={
                        "model": model,
                        "prompt": prompt,
                        "size": "1536x1024",
                        "quality": cur_q,
                        "background": "opaque",
                        "output_format": "png",
                    },
                    timeout=240,
                )

            if resp.status_code in (429, 500, 502, 503, 504, 520, 522, 524) and attempt <= retries:
                if resp.status_code == 524 and cur_q == "high":
                    cur_q = "medium"
                wait_s = 16 if "rate_limit" in resp.text.lower() else 8 * attempt
                print(f"  [WARN] [{manifest['song']}] KF {shot['id']} HTTP {resp.status_code} (try {attempt}), retry in {wait_s}s...", flush=True)
                time.sleep(wait_s)
                continue

            if resp.status_code >= 400:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:300]}")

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
            print(f"  [OK]   [{manifest['song']}] KF {shot['id']} ({im.size[0]}x{im.size[1]}, {len(raw)//1024} KB, {dt}s, refs={len(ref_paths)})", flush=True)
            return {"id": shot["id"], "status": "OK", "cached": False, "size": f"{im.size[0]}x{im.size[1]}", "elapsed_s": dt}
        except Exception as exc:
            last_err = str(exc)
            if attempt <= retries:
                time.sleep(6 * attempt)
            else:
                break
    dt = round(time.time() - t0, 1)
    print(f"  [FAIL] [{manifest['song']}] KF {shot['id']} ({dt}s): {last_err}", flush=True)
    return {"id": shot["id"], "status": "FAIL", "error": last_err, "elapsed_s": dt}


def build_kf_sheet(song_dir: Path, shots: list[dict[str, Any]]) -> Path | None:
    kf_dir = song_dir / "keyframes"
    imgs = [(s["id"], kf_dir / f"{s['id']}.png") for s in shots if (kf_dir / f"{s['id']}.png").exists()]
    if not imgs:
        return None
    cols, cw, ch, hh, pad = 4, 360, 240, 28, 10
    rows = (len(imgs) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cw + (cols + 1) * pad, rows * (ch + hh) + (rows + 1) * pad), (20, 22, 26))
    draw = ImageDraw.Draw(canvas)
    for idx, (sid, p) in enumerate(imgs):
        r, c = divmod(idx, cols)
        x = pad + c * (cw + pad)
        y = pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(40, 44, 52))
        draw.text((x + 6, y + 7), sid, fill=(240, 240, 240))
        im = Image.open(p).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS)
        canvas.paste(im, (x, y + hh))
    dest = song_dir / "qc_keyframes.jpg"
    canvas.save(dest, quality=88)
    return dest


def run_keyframes(song: str, wanted: set[str] | None, concurrency: int, min_interval: float, quality: str, retries: int, overwrite: bool) -> int:
    song_dir, manifest = load_manifest(song)
    api_key = os.environ["GPT_IMAGE_API_KEY"]
    base_url = os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1")
    model = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst")
    shots = [s for s in manifest["shots"] if wanted is None or s["id"] in wanted]
    t0 = time.time()
    print(f"\n=== [{song}] Keyframes ({len(shots)} shots | concurrency={concurrency} | q={quality}) ===", flush=True)
    res_list = []
    with ThreadPoolExecutor(max_workers=min(concurrency, max(1, len(shots)))) as pool:
        futs = [pool.submit(gen_keyframe_one, song_dir, manifest, s, base_url, api_key, model, quality, min_interval, retries, overwrite) for s in shots]
        for fut in as_completed(futs):
            res_list.append(fut.result())
    sheet = build_kf_sheet(song_dir, manifest["shots"])
    ok = sum(1 for r in res_list if r["status"] == "OK")
    print(f"=== [{song}] Keyframes Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | Sheet={sheet} ===", flush=True)
    return 0 if ok == len(shots) else 1


# ---------------- PHASE 2: LOCAL A800 GPU VIDEOS ----------------
def duration_to_frames(duration: float) -> int:
    raw = max(5, round(duration * 24))
    return raw + (5 - (raw % 17)) % 17


def upload_image_to_comfy(img_path: Path, tag: str) -> str:
    with img_path.open("rb") as f:
        resp = requests.post(
            f"{COMFY_BASE_URL}/upload/image",
            files={"image": (f"{tag}_{img_path.name}", f, "image/png")},
            data={"overwrite": "true"},
            timeout=30,
        )
    resp.raise_for_status()
    return resp.json()["name"]


def build_i2v_workflow(uploaded_img: str, prompt: str, width: int, height: int, frames: int, seed: int, filename_prefix: str, steps: int = 4) -> dict[str, Any]:
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": DEFAULT_UNET, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": DEFAULT_CLIP, "type": "minimax", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_VIDEO_VAE}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_AUDIO_VAE}},
        "5": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": DEFAULT_TURBO_LORA, "strength_model": 1.0}},
        "16": {"class_type": "LoadImage", "inputs": {"image": uploaded_img}},
        "6": {
            "class_type": "MiniMaxH3ImageToVideo",
            "inputs": {"clip": ["2", 0], "vae": ["3", 0], "prompt": prompt, "width": width, "height": height, "length": frames, "first_frame": ["16", 0]},
        },
        "7": {"class_type": "BasicGuider", "inputs": {"model": ["5", 0], "conditioning": ["6", 0]}},
        "8": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
        "9": {"class_type": "BasicScheduler", "inputs": {"model": ["5", 0], "scheduler": "simple", "steps": steps, "denoise": 1.0}},
        "10": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "11": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["10", 0], "guider": ["7", 0], "sampler": ["8", 0], "sigmas": ["9", 0], "latent_image": ["6", 1]}},
        "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["3", 0]}},
        "13": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["11", 0], "vae": ["4", 0]}},
        "14": {
            "class_type": "CreateVideo",
            "inputs": {"images": ["12", 0], "audio": ["13", 0], "fps": 24.0, "bit_depth": 8, "color_space": "sRGB", "chroma_subsampling": "auto", "codec": "none"},
        },
        "15": {"class_type": "SaveVideo", "inputs": {"video": ["14", 0], "filename_prefix": filename_prefix, "format": "mp4", "codec": "h264"}},
    }


def gen_video_one(song_dir: Path, tag: str, shot: dict[str, Any], width: int, height: int, overwrite: bool) -> dict[str, Any]:
    clip_dir = song_dir / "clips"
    clip_dir.mkdir(parents=True, exist_ok=True)
    out_mp4 = clip_dir / f"{shot['id']}.mp4"
    if out_mp4.exists() and not overwrite and out_mp4.stat().st_size > 50000:
        return {"id": shot["id"], "status": "OK", "cached": True}

    kf_path = song_dir / "keyframes" / f"{shot['id']}.png"
    if not kf_path.exists():
        raise FileNotFoundError(f"Missing keyframe: {kf_path}")

    frames = duration_to_frames(float(shot["dur"]))
    uploaded = upload_image_to_comfy(kf_path, tag)
    seed = random.randint(1, 2**53 - 1)
    prefix = f"{tag}_{shot['id']}_{uuid.uuid4().hex[:6]}"
    full_prompt = f"{shot['vid_prompt']}{I2V_SILENT_SUFFIX}"

    t0 = time.time()
    wf = build_i2v_workflow(uploaded, full_prompt, width, height, frames, seed, prefix)
    q = requests.post(f"{COMFY_BASE_URL}/prompt", json={"prompt": wf, "client_id": f"{tag}-{shot['id']}"}, timeout=30)
    q.raise_for_status()
    pid = q.json()["prompt_id"]
    print(f"  [GPU]  [{tag}] Queued {shot['id']} ({width}x{height}, {frames}f/{shot['dur']}s, pid={pid[:8]})...", flush=True)

    deadline = time.time() + 1200
    saved_file: Path | None = None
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
            raise RuntimeError(f"ComfyUI error on {shot['id']}: {st.get('messages')}")
        node_out = entry.get("outputs", {}).get("15", {})
        cands = []
        for k in ("videos", "images", "gifs"):
            if isinstance(node_out.get(k), list):
                cands.extend(node_out[k])
        if cands:
            item = cands[0]
            sub = item.get("subfolder", "")
            saved_file = (COMFY_OUT_DIR / sub / item["filename"]) if sub else (COMFY_OUT_DIR / item["filename"])
            break
        if st.get("completed"):
            break

    if not saved_file or not saved_file.exists():
        matches = sorted(COMFY_OUT_DIR.rglob(f"{prefix}*.mp4"))
        if matches:
            saved_file = matches[-1]
        else:
            raise TimeoutError(f"No video produced for {shot['id']}")

    shutil.copy2(saved_file, out_mp4)
    dt = round(time.time() - t0, 1)
    kb = out_mp4.stat().st_size // 1024
    print(f"  [OK]   [{tag}] VID {shot['id']} -> clips/{out_mp4.name} ({width}x{height}, {frames}f, {kb} KB, {dt}s)", flush=True)
    return {"id": shot["id"], "status": "OK", "cached": False, "elapsed_s": dt}


def build_video_qc_sheets(song_dir: Path, shots: list[dict[str, Any]]) -> list[Path]:
    clip_dir = song_dir / "clips"
    tmp_dir = song_dir / "_vid_qc_tmp"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    rows_meta = []
    for s in shots:
        vid = s["id"]
        mp4 = clip_dir / f"{vid}.mp4"
        if not mp4.exists() or mp4.stat().st_size < 50000:
            continue
        dur = probe_dur(mp4)
        sz_mb = mp4.stat().st_size / (1024 * 1024)
        frames = []
        for tag, ts in [("head", 0.25), ("mid", dur * 0.5), ("tail", max(0.3, dur - 0.3))]:
            jpg = tmp_dir / f"{vid}_{tag}.jpg"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.2f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "4", str(jpg)], check=True)
            frames.append(jpg)
        rows_meta.append((vid, dur, sz_mb, frames))

    def render(chunk, fname):
        if not chunk:
            return None
        cw, ch, hh, pad = 320, 180, 24, 8
        canvas = Image.new("RGB", (3 * cw + 4 * pad, len(chunk) * (ch + hh) + (len(chunk) + 1) * pad), (18, 20, 24))
        draw = ImageDraw.Draw(canvas)
        for r_idx, (vid, dur, sz_mb, frames) in enumerate(chunk):
            y = pad + r_idx * (ch + hh + pad)
            labels = [f"{vid} HEAD (0.2s)", f"{vid} MID ({dur/2:.1f}s)", f"{vid} TAIL ({dur:.1f}s | {sz_mb:.1f}MB)"]
            for c_idx, (fp, lbl) in enumerate(zip(frames, labels)):
                x = pad + c_idx * (cw + pad)
                draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 50))
                draw.text((x + 6, y + 6), lbl, fill=(240, 240, 240))
                canvas.paste(Image.open(fp).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
        dest = song_dir / fname
        canvas.save(dest, quality=85)
        return dest

    mid = (len(rows_meta) + 1) // 2
    sheets = [p for p in [render(rows_meta[:mid], "qc_videos_part1.jpg"), render(rows_meta[mid:], "qc_videos_part2.jpg")] if p]
    shutil.rmtree(tmp_dir, ignore_errors=True)
    return sheets


def run_videos(song: str, wanted: set[str] | None, width: int, height: int, overwrite: bool) -> int:
    song_dir, manifest = load_manifest(song)
    tag = manifest.get("slug", "mv")
    shots = [s for s in manifest["shots"] if wanted is None or s["id"] in wanted]
    t0 = time.time()
    print(f"\n=== [{song}] Local A800 MiniMax H3 I2V ({len(shots)} clips | {width}x{height}) ===", flush=True)
    ok = 0
    for s in shots:
        try:
            r = gen_video_one(song_dir, tag, s, width, height, overwrite)
            if r["status"] == "OK":
                ok += 1
        except Exception as exc:
            print(f"  [WARN] [{song}] {s['id']} failed at {width}x{height}: {str(exc)[:160]} — retrying at 832x480...", flush=True)
            try:
                r = gen_video_one(song_dir, tag, s, 832, 480, True)
                if r["status"] == "OK":
                    ok += 1
            except Exception as exc2:
                print(f"  [FAIL] [{song}] {s['id']}: {exc2}", flush=True)
    sheets = build_video_qc_sheets(song_dir, manifest["shots"])
    print(f"=== [{song}] Videos Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | QC={[str(x) for x in sheets]} ===", flush=True)
    return 0 if ok == len(shots) else 1


# ---------------- PHASE 3: 1080P FINAL MV ASSEMBLY ----------------
def ass_time(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def parse_lrc_file(path: Path, offset_sec: float = 0.0, skip_before: float = 0.0) -> list[tuple[float, float, str]]:
    raw_lines = []
    meta_pat = re.compile(r"(作词|作曲|词[:：]|曲[:：]|制作人|编曲|混音|和声|吉他|录音|弦乐|出品|未经|版权|母带|监制|企划|统筹|配唱|音频编辑|^-)")
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        for m in re.finditer(r"\[(\d+):(\d+(?:\.\d+)?)\]", line):
            ts = int(m.group(1)) * 60 + float(m.group(2)) + offset_sec
            txt = re.sub(r"\[\d+:\d+(?:\.\d+)?\]", "", line).strip()
            if not txt or ts < skip_before:
                continue
            if ts < 22.0 and (meta_pat.search(txt) or " - " in txt or ("-" in txt and len(txt) < 22)):
                continue
            raw_lines.append((ts, txt))
    raw_lines.sort(key=lambda x: x[0])
    lyrics: list[tuple[float, float, str]] = []
    for i, (t0, txt) in enumerate(raw_lines):
        nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 5.5
        t1 = min(nxt - 0.12, t0 + 6.5)
        lyrics.append((max(0.0, t0), max(t0 + 1.4, t1), txt))
    return lyrics


def run_assemble(song: str) -> int:
    song_dir, manifest = load_manifest(song)
    clip_dir = song_dir / "clips"
    kf_dir = song_dir / "keyframes"
    out_dir = song_dir / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    audio_path = song_dir / "audio" / "song_master.mp3"
    audio_dur = probe_dur(audio_path)
    t0 = time.time()

    fps = 24
    xfade = 0.70

    # Load lyrics (prefer explicit manifest["lyrics"], else local *.lrc)
    lyrics: list[tuple[float, float, str]] = []
    if manifest.get("lyrics"):
        lyrics = [(float(a), float(b), str(c)) for a, b, c in manifest["lyrics"]]
    else:
        lrcs = list(song_dir.glob("*.lrc"))
        if lrcs:
            offset_sec = float(manifest.get("lrc_offset_sec", 0.0))
            skip_before = float(manifest.get("lrc_skip_before", 5.0))
            lyrics = parse_lrc_file(lrcs[0], offset_sec=offset_sec, skip_before=skip_before)

    # Write ASS subtitles
    ass_path = out_dir / "lyrics.ass"
    title = manifest.get("title", song)
    artist = manifest.get("artist", "")
    sub_line = f"{artist}  ·  3D 电影版 MV" if artist else "3D 电影版 MV"
    first_lyric_t = lyrics[0][0] if lyrics else 18.0
    title_end = min(11.5, max(5.5, first_lyric_t - 1.5))

    ass_lines = [
        """[Script Info]
Title: """ + title + """ - AI 3D Cinema MV
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Noto Serif CJK SC,46,&H00F8F6F0,&H000000FF,&H7010141C,&H90080A0E,0,0,0,0,100,100,3.5,0,1,2.2,1.8,2,80,80,54,1
Style: Title,Noto Serif CJK SC,76,&H00FFFBF2,&H000000FF,&H5010141C,&H80080A0E,1,0,0,0,100,100,14,0,1,2.5,2.5,5,80,80,40,1
Style: SubTitle,Noto Sans CJK SC,28,&H30F0E8DC,&H000000FF,&H6010141C,&H80080A0E,0,0,0,0,100,100,6,0,1,1.6,1.2,5,80,80,40,1
Style: YearStamp,Noto Sans CJK SC,32,&H20F2EDE4,&H000000FF,&H7010141C,&H80080A0E,0,0,0,0,100,100,8,0,1,1.8,1.2,9,60,72,54,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""
    ]
    ass_lines.append(f"Dialogue: 0,{ass_time(2.2)},{ass_time(title_end)},Title,,0,0,0,,{{\\fad(900,1200)\\pos(960,470)}}{title}")
    ass_lines.append(f"Dialogue: 0,{ass_time(3.0)},{ass_time(title_end - 0.3)},SubTitle,,0,0,0,,{{\\fad(800,1200)\\pos(960,555)}}{sub_line}")
    for y_start, y_end, y_txt in manifest.get("year_stamps", []):
        ass_lines.append(f"Dialogue: 1,{ass_time(y_start)},{ass_time(y_end)},YearStamp,,0,0,0,,{{\\fad(600,800)}}{y_txt}")
    for l0, l1, txt in lyrics:
        ass_lines.append(f"Dialogue: 0,{ass_time(l0)},{ass_time(l1)},Lyric,,0,0,0,,{{\\fad(200,200)}}{txt}")
    outro_t0 = max((lyrics[-1][1] + 1.2) if lyrics else (audio_dur - 8.0), audio_dur - 8.5)
    if outro_t0 < audio_dur - 2.0:
        ass_lines.append(f"Dialogue: 0,{ass_time(outro_t0)},{ass_time(audio_dur - 1.0)},SubTitle,,0,0,0,,{{\\fad(900,1200)\\pos(960,540)}}{title}  ·  终")
    ass_path.write_text("\n".join(ass_lines) + "\n", encoding="utf-8")

    # Build monotonic zero-reuse timeline proportional to shot weights covering exact audio_dur
    shots = manifest["shots"]
    clip_specs = []
    for s in shots:
        mp4 = clip_dir / f"{s['id']}.mp4"
        real_d = probe_dur(mp4)
        safe_raw = round(min(real_d - 0.20, float(s.get("safe_max_sec", real_d - 0.20))), 2)
        clip_specs.append((
            s["id"], mp4, safe_raw, float(s["dur"]),
            bool(s.get("reverse", False)), bool(s.get("hard_cut_before", False)),
        ))

    total_raw = sum(x[2] for x in clip_specs)
    # Use gentle intro/outro/interlude atmospheric Ken Burns plates ONLY if audio_dur > total_raw * 1.75
    # Tuple: (sid, kind, src_path, st, raw, out_d, zm_or_rev, hard_cut_before)
    plan: list[tuple[str, str, Path, float, float, float, str, bool]] = []
    need_total_with_xfade = audio_dur + (len(clip_specs) - 1) * xfade
    max_clip_budget = total_raw * 1.78
    extra_needed = max(0.0, need_total_with_xfade - max_clip_budget)

    kb_plates: list[tuple[int, str, str, float, str]] = []  # (insert_before_idx, id, kf_name, dur, zoom)
    # Pick non-adjacent or seamless edge zoom directions (P_INTRO zooms out to 1.0 matching V01 start)
    kb_candidates = manifest.get("kb_plates", [
        ("P_INTRO", shots[0]["id"] + ".png", "out"),
        ("P_OUTRO", shots[-1]["id"] + ".png", "in"),
        ("P_MID1", shots[0]["id"] + ".png", "in"),
        ("P_MID2", shots[-1]["id"] + ".png", "out"),
    ])
    if extra_needed > 10.0:
        n_kb = min(len(kb_candidates), max(1, int(round(extra_needed / 14.0))))
        per_kb = round(min(18.0, (extra_needed + n_kb * xfade) / n_kb), 2)
        insert_positions = [0, len(clip_specs), len(clip_specs)//3, (2*len(clip_specs))//3]
        for k_i in range(n_kb):
            pid, kfn, zm = kb_candidates[k_i]
            kb_plates.append((insert_positions[k_i], pid, kfn, per_kb, zm))

    total_kb_dur = sum(k[3] for k in kb_plates)
    total_segs = len(clip_specs) + len(kb_plates)
    hard_cuts = sum(1 for x in clip_specs if x[5])
    total_xfade_loss = (total_segs - 1 - hard_cuts) * xfade + hard_cuts * 0.04
    clip_budget = audio_dur + total_xfade_loss - total_kb_dur
    scale_ratio = clip_budget / total_raw

    # Assemble ordered plan
    kb_by_pos: dict[int, list] = {}
    for pos, pid, kfn, dur, zm in kb_plates:
        kb_by_pos.setdefault(pos, []).append((pid, kfn, dur, zm))

    for idx, (sid, mp4, safe_raw, _, is_rev, is_hc) in enumerate(clip_specs):
        for pid, kfn, kdur, zm in kb_by_pos.get(idx, []):
            plan.append((pid, "kb", kf_dir / kfn, 0.0, 0.0, kdur, zm, False))
        out_d = round(max(3.5, safe_raw * scale_ratio), 2)
        plan.append((sid, "clip", mp4, 0.08, round(safe_raw - 0.08, 2), out_d, "rev" if is_rev else "", is_hc))
    for pid, kfn, kdur, zm in kb_by_pos.get(len(clip_specs), []):
        plan.append((pid, "kb", kf_dir / kfn, 0.0, 0.0, kdur, zm, False))

    # Snap final segment to exact audio_dur
    calc_loss = sum(0.04 if plan[i][7] else xfade for i in range(1, len(plan)))
    calc_dur = sum(x[5] for x in plan) - calc_loss
    diff = audio_dur - calc_dur
    last = list(plan[-1])
    last[5] = round(max(3.8, last[5] + diff), 2)
    plan[-1] = tuple(last)
    calc_dur = sum(x[5] for x in plan) - calc_loss
    print(f"\n=== [{song}] Assembling 1080p MV | {calc_dur:.2f}s vs audio {audio_dur:.2f}s ({len(plan)} segs, {len(lyrics)} lyrics, slow-factor={scale_ratio:.2f}) ===", flush=True)

    seg_dir = out_dir / "_segs"
    seg_dir.mkdir(parents=True, exist_ok=True)
    seg_files: list[tuple[Path, float, bool]] = []

    for idx, (sid, kind, src_path, st, raw, out_d, zm, is_hc) in enumerate(plan):
        seg_mp4 = seg_dir / f"{idx:02d}_{sid}.mp4"
        if kind == "clip":
            pts_factor = out_d / raw
            rev_f = "reverse," if zm == "rev" else ""
            vf = (
                f"trim=start={st:.3f}:duration={raw:.3f},setpts=PTS-STARTPTS,{rev_f}setpts=PTS*{pts_factor:.6f},"
                f"fps={fps},scale=1920:1080:flags=lanczos,unsharp=5:5:0.42:5:5:0.0,"
                f"setsar=1,format=yuv420p"
            )
            cmd = [
                "ffmpeg", "-y", "-v", "error", "-i", str(src_path),
                "-an", "-vf", vf, "-t", f"{out_d:.3f}",
                "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
                str(seg_mp4),
            ]
        else:
            nframes = int(round(out_d * fps))
            z_expr = f"1.0+0.08*on/{nframes}" if zm == "in" else f"1.08-0.08*on/{nframes}"
            vf = (
                f"scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440,"
                f"zoompan=z='{z_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nframes}:s=1920x1080:fps={fps},"
                f"unsharp=5:5:0.35:5:5:0.0,setsar=1,format=yuv420p"
            )
            cmd = [
                "ffmpeg", "-y", "-v", "error", "-i", str(src_path),
                "-an", "-vf", vf, "-t", f"{out_d:.3f}",
                "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
                str(seg_mp4),
            ]
        subprocess.run(cmd, check=True)
        seg_files.append((seg_mp4, probe_dur(seg_mp4), is_hc))

    mm, ss = int(audio_dur // 60), int(audio_dur % 60)
    final_mp4 = out_dir / f"{song}_3D电影版_{mm}m{ss:02d}s_1080p.mp4"

    inputs: list[str] = []
    for p, _, _ in seg_files:
        inputs += ["-i", str(p)]
    inputs += ["-i", str(audio_path)]

    fc_parts: list[str] = []
    cur_label = "[0:v]"
    cur_len = seg_files[0][1]
    for i in range(1, len(seg_files)):
        xf = 0.04 if seg_files[i][2] else xfade
        offset = cur_len - xf
        out_label = f"[v{i}]"
        fc_parts.append(f"{cur_label}[{i}:v]xfade=transition=fade:duration={xf:.3f}:offset={offset:.3f}{out_label}")
        cur_label = out_label
        cur_len = offset + seg_files[i][1]

    total_out = cur_len
    ass_esc = str(ass_path).replace("\\", "\\\\").replace(":", "\\:")
    fc_parts.append(
        f"{cur_label}fade=t=in:st=0:d=1.2,fade=t=out:st={max(0, total_out-3.5):.2f}:d=3.5,"
        f"ass='{ass_esc}',format=yuv420p[vout]"
    )

    cmd = [
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(fc_parts),
        "-map", "[vout]", "-map", f"{len(seg_files)}:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-shortest",
        str(final_mp4),
    ]
    subprocess.run(cmd, check=True)
    fdur = probe_dur(final_mp4)
    fmb = final_mp4.stat().st_size / (1024 * 1024)
    print(f"  [OK] [{song}] FINAL 1080p MV -> {final_mp4.name} ({fdur:.2f}s, {fmb:.2f} MB, {time.time()-t0:.1f}s)", flush=True)

    # Gate-3 12-frame final delivery sheet
    qc_tmp = out_dir / "_qc12"
    qc_tmp.mkdir(parents=True, exist_ok=True)
    cw, ch, hh, pad = 420, 236, 26, 10
    canvas = Image.new("RGB", (4 * cw + 5 * pad, 3 * (ch + hh) + 4 * pad), (18, 20, 24))
    draw = ImageDraw.Draw(canvas)
    for idx in range(12):
        ts = int(5 + idx * (fdur - 12) / 11)
        jpg = qc_tmp / f"f_{idx:02d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(ts), "-i", str(final_mp4), "-frames:v", "1", "-q:v", "3", str(jpg)], check=True)
        r, c = divmod(idx, 4)
        x = pad + c * (cw + pad)
        y = pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 50))
        draw.text((x + 8, y + 6), f"T={ts//60:02d}:{ts%60:02d} ({ts}s)", fill=(245, 245, 245))
        canvas.paste(Image.open(jpg).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
    qc12 = out_dir / "qc_final_mv_12frames.jpg"
    canvas.save(qc12, quality=88)
    shutil.rmtree(qc_tmp, ignore_errors=True)
    shutil.rmtree(seg_dir, ignore_errors=True)
    print(f"  [QC] [{song}] 12-frame sheet -> {qc12}", flush=True)
    return 0


def main() -> int:
    load_dotenv(STUDIO_ROOT / ".env")
    p = argparse.ArgumentParser()
    p.add_argument("--phase", choices=["keyframes", "videos", "assemble", "queue-gpu"], required=True)
    p.add_argument("--song", default="")
    p.add_argument("--songs", default="", help="Comma-separated songs for keyframes or queue-gpu")
    p.add_argument("--ids", default="")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--min-interval", type=float, default=6.5)
    p.add_argument("--quality", default="medium", choices=["low", "medium", "high"])
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--width", type=int, default=1024)
    p.add_argument("--height", type=int, default=576)
    p.add_argument("--overwrite", action="store_true")
    args = p.parse_args()

    wanted = {x.strip().upper() for x in args.ids.split(",") if x.strip()} if args.ids else None
    song_list = [x.strip() for x in (args.songs or args.song).split(",") if x.strip()]
    if not song_list:
        print("ERROR: specify --song or --songs", file=sys.stderr)
        return 2

    rc = 0
    if args.phase == "keyframes":
        for s in song_list:
            r = run_keyframes(s, wanted, args.concurrency, args.min_interval, args.quality, args.retries, args.overwrite)
            rc = rc or r
    elif args.phase == "videos":
        for s in song_list:
            r = run_videos(s, wanted, args.width, args.height, args.overwrite)
            rc = rc or r
    elif args.phase == "assemble":
        for s in song_list:
            r = run_assemble(s)
            rc = rc or r
    elif args.phase == "queue-gpu":
        for s in song_list:
            r1 = run_videos(s, None, args.width, args.height, args.overwrite)
            if r1 == 0:
                r2 = run_assemble(s)
                rc = rc or r2
            else:
                rc = 1
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
