#!/usr/bin/env python3
"""
3D 动态 AI 漫剧 (Makoto Shinkai Luminous Cinema World × 3D Stylized Donghua Characters)
Pilot Producer for Song #1 《不流泪的机场》 (49.6s native 1.0x 24fps, +-0.1s verified lyrics).
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import os
import random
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
SONG_DIR = STUDIO_ROOT / "不流泪的机场"
PREV_KF_DIR = SONG_DIR / "anime_v1" / "keyframes"
WORK_DIR = SONG_DIR / "anime_3d_v1"
CHAR_DIR = WORK_DIR / "chars"
KF_DIR = WORK_DIR / "keyframes"
CLIP_DIR = WORK_DIR / "clips"
OUT_DIR = WORK_DIR / "out"

COMFY_BASE_URL = os.environ.get("COMFY_BASE_URL", "http://127.0.0.1:8188").rstrip("/")
COMFY_OUT_DIR = Path(os.environ.get("COMFY_OUTPUT_DIR", "/mnt/data/minimax-h3/ComfyUI/output"))

DEFAULT_UNET = "minimax_h3_fl2va_pruned_int8_convrot.safetensors"
DEFAULT_CLIP = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
DEFAULT_VIDEO_VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
DEFAULT_AUDIO_VAE = "minimax_h3_audio_vae_fp32.safetensors"
DEFAULT_TURBO_LORA = "minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors"

# 3D Stylized Donghua Cinema Characters inside Luminous AI-Manju / Makoto Shinkai Atmosphere
DONGHUA_3D_STYLE = (
    "High-budget theatrical 3D stylized Chinese donghua cinema film still (Light Chaser Animation White Snake, "
    "Love and Deepspace, and Makoto Shinkai luminous romantic cinema aesthetic — 唯美AI漫剧光影与高颜值3D国漫立体精模人物), "
    "fully sculpted 3D volumetric stylized anime character models rendered in Unreal Engine 5 & Octane 3D donghua shader "
    "(STRICTLY NO flat 2D black ink outlines, NO flat cel-shaded cartoon cutout look, NO uncanny photorealistic real-human pores/wrinkles), "
    "luminous flawless porcelain 3D donghua skin with soft translucent subsurface glow, crystalline multi-layered 3D anime eyes with sparkling catchlights, "
    "individually sculpted 3D volumetric flowing hair strands catching atmospheric rim light, refined realistic 7.5-head handsome/beautiful East Asian donghua proportions, "
    "physically shaded 3D tailored fabric folds, breathtaking Makoto Shinkai painterly volumetric skies, atmospheric rain, and cinema bokeh depth of field. "
    "STRICTLY ZERO text, ZERO letters, ZERO numbers, ZERO watermarks, ZERO logos, ZERO subtitles anywhere."
)

DONGHUA_3D_NEG = (
    "flat 2D anime linework, black ink outlines, flat cel-shaded 2D cartoon, manga sketch lines, paper cutout, "
    "uncanny photorealistic real human skin pores, waxy old 3D photo, live-action photo, Western Pixar big nose, chibi, "
    "text, letters, numbers, radar text, instrument digits, watermarks, logos, subtitles, "
    "extra fingers, distorted hands, low-cut neckline, revealing cleavage"
)

I2V_3D_DONGHUA_SUFFIX = (
    " High-budget 3D stylized Chinese donghua theatrical animation (Love and Deepspace / FF7 Remake 3D CG character dynamics in Makoto Shinkai cinema lighting), "
    "true 3D volumetric sculpted character motion with smooth 3D head rotation, subtle 3D body weight shift, 3D flowing hair strands and tailored coat fabric physics, "
    "rich 3D spatial camera parallax and cinematic depth of field, NO flat 2D linework, "
    "strictly closed mouth, silent acting, no speaking, no talking, no lip-sync, single continuous unbroken camera take, zero jump cuts, no text, no subtitles, no watermark."
)

I2V_3D_SCENERY_SUFFIX = (
    " High-budget 3D theatrical cinema CGI environment and object animation, rich volumetric 3D lighting, realistic translucent water mist and atmospheric rain/cloud physics, "
    "smooth single continuous unbroken camera movement, STRICTLY ZERO humans, ZERO people, ZERO faces, ZERO characters entering frame, "
    "zero jump cuts, zero scene changes, no flat cartoon white shapes, no text, no subtitles, no watermark."
)

CHAR_SPECS = [
    {
        "id": "CHAR_YELAN_3D_DONGHUA_SHEET",
        "size": "1536x1024",
        "refs": [],
        "prompt": (
            f"{DONGHUA_3D_STYLE} "
            "Clean theatrical 3D donghua character design model sheet (STRICTLY ZERO text labels, ZERO letters, ZERO numbers) "
            "against a soft luminous pearl-gray studio backdrop showcasing ONE breathtakingly beautiful 26-year-old East Asian 3D stylized donghua heroine (Ye Lan, airport air traffic controller). "
            "Layout: Left half displays an exquisite chest-up 3D three-quarter studio portrait with calm graceful poise; "
            "Right half displays three clean evenly spaced 3D close-up expression renders: "
            "(top-right) sharp focused intensity, (middle-right) luminous eyes brimming with glistening unshed tears while biting lip bravely, (bottom-right) radiant gentle tear-free golden sunrise smile. "
            "Consistent 3D sculpted identity across all views: flawless porcelain stylized 3D donghua oval face (NO 2D ink outlines, soft 3D facial sculpting), "
            "large crystalline warm chestnut-brown 3D anime eyes with glossy tear-duct catchlights, delicate natural rose lips, "
            "individually rendered volumetric glossy jet-black hair tied in a graceful low ponytail with two soft flowing 3D face-framing strands. "
            "Wearing a razor-tailored 3D deep midnight-navy stand-collar ATC uniform jacket with fine metallic gold edge piping (zero text/badges), "
            "crisp white collared shirt with neat dark ribbon tie, and a sleek sculpted matte-black single-ear aviation headset with thin boom mic."
        ),
    },
    {
        "id": "CHAR_YELAN_3D_DONGHUA_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_YELAN_3D_DONGHUA_SHEET.png"],
        "prompt": (
            f"{DONGHUA_3D_STYLE} "
            "Full-body head-to-toe standing 3D stylized donghua character render (exact same breathtakingly beautiful 26-year-old 3D donghua heroine, sculpted face, crystalline eyes, low black ponytail with soft face-framing strands from reference 1) "
            "standing gracefully in a natural slight three-quarter pose against a clean luminous warm-gray studio cyclorama, full body visible from top of head to black low-heel leather shoes. "
            "Wearing her tailored 3D deep midnight-navy stand-collar ATC uniform jacket with subtle metallic gold trim (zero text), crisp white collared inner shirt with neat dark ribbon tie, "
            "tailored relaxed-fit high-waist charcoal straight wool trousers, sleek matte-black single-ear aviation headset with thin boom mic. "
            "True 3D volumetric lighting, sculpted fabric drape, NO 2D black outlines, refined elegant 7.5-head 3D donghua proportions."
        ),
    },
    {
        "id": "CHAR_CHENYU_3D_DONGHUA_SHEET",
        "size": "1536x1024",
        "refs": [],
        "prompt": (
            f"{DONGHUA_3D_STYLE} "
            "Clean theatrical 3D donghua character design model sheet (STRICTLY ZERO text labels, ZERO letters, ZERO numbers) "
            "against a soft luminous cool silver-gray studio backdrop showcasing ONE exceptionally handsome charismatic 28-year-old East Asian 3D stylized donghua male lead (Chen Yu, intercontinental airline captain). "
            "Layout: Left half displays an exquisite chest-up 3D three-quarter studio portrait with calm magnetic presence; "
            "Right half displays three clean evenly spaced 3D close-up expression renders: "
            "(top-right) intense determined cockpit focus with furrowed brows, (middle-right) restrained tired longing, (bottom-right) melting warm affectionate golden sunrise smile. "
            "Consistent 3D sculpted identity across all views: chiseled clean stylized 3D donghua jawline and high nose bridge (NO 2D black ink outlines, refined 3D male donghua rendering like Love and Deepspace), "
            "deep charismatic cool dark-slate 3D anime eyes, individually rendered volumetric windswept jet-black short hair with soft parted bangs above his brows. "
            "Wearing a sculpted 3D obsidian-charcoal double-breasted airline captain uniform overcoat with crisp metallic pure-gold four-stripe geometric shoulder bars ONLY (zero letters/logos), "
            "crisp white dress shirt, deep midnight-navy silk tie."
        ),
    },
    {
        "id": "CHAR_CHENYU_3D_DONGHUA_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_CHENYU_3D_DONGHUA_SHEET.png"],
        "prompt": (
            f"{DONGHUA_3D_STYLE} "
            "Full-body head-to-toe standing 3D stylized donghua character render (exact same exceptionally handsome 28-year-old 3D donghua airline captain, chiseled face, windswept short black hair, sharp eyes from reference 1) "
            "standing tall in a composed confident three-quarter pose against a clean luminous cool-gray studio cyclorama, full height visible from top of head to polished black leather dress shoes. "
            "Wearing his sculpted 3D obsidian-charcoal double-breasted captain uniform overcoat with minimalist pure gold geometric shoulder stripes (zero text/logos), "
            "crisp white dress shirt, deep midnight-navy silk tie, relaxed straight tailored black dress trousers. "
            "His right hand rests on the telescopic handle of a sleek matte-black hard-shell flight roller suitcase with a tiny gleaming silver airplane-wing metallic charm hanging from the zipper. "
            "Tall refined 7.8-head 3D donghua male proportions, true 3D volumetric rim lighting, NO 2D black outlines."
        ),
    },
]

AUDIO_START_SEC = 217.8

PILOT_SHOTS = [
    {
        "id": "P01", "out_dur": 4.5, "raw_dur": 5.0, "trans": "cut", "reuse_prev": False,
        "refs": ["CHAR_CHENYU_3D_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen dramatic 3D stylized donghua cinema close-up inside a dark commercial airliner cockpit during a violent night thunderstorm. "
            "Exact handsome 3D donghua captain Chen Yu from reference 1 (sculpted 3D face, windswept volumetric black hair, crisp white 3D pilot shirt with metallic pure-gold geometric epaulettes and dark navy tie, overcoat off, NO 2D black outlines). "
            "Torrential rain lashes diagonally across the angled cockpit windshield while a blinding jagged bolt of cold blue-white lightning rips through pitch-black storm clouds outside, sculpting bright cyan-white 3D rim light across his chiseled cheek and intense eyes. "
            "Both 3D hands grip the dark cockpit control yoke rock-steady; glowing cyan-blue abstract geometric instrument lights cast luminous 3D reflections across his jaw (strictly ZERO digits or letters on instruments)."
        ),
        "vid_prompt": (
            "Dynamic 3D stylized donghua cockpit turbulence shot with subtle 3D camera shake and depth parallax. Bright cold-white lightning flashes across rain streaming down the glass while 3D Chen Yu leans forward against turbulence, gripping the control yoke tighter and turning his head slightly toward the storm runway ahead, jaw firmly clenched, lips tightly shut."
        ),
    },
    {
        "id": "P02", "out_dur": 4.0, "raw_dur": 5.0, "trans": "cut", "reuse_prev": True,
        "refs": [],
        "key_prompt": "",
        "vid_prompt": (
            "Locked tight macro close-up camera staying strictly focused ONLY on the matte-black insulated tumbler sitting inside the dark aircraft cockpit cupholder (ZERO camera cut, ZERO people, ZERO pilot). Subtle rhythmic cockpit turbulence makes the tiny gleaming metallic silver airplane-wing charm swing lively back and forth tapping the black tumbler rim while bright blue lightning flashes across pouring rain outside the dark cockpit windshield."
        ),
    },
    {
        "id": "P03", "out_dur": 4.1, "raw_dur": 5.0, "trans": "cut", "reuse_prev": False,
        "refs": ["CHAR_YELAN_3D_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen high-tension 3D stylized donghua over-the-shoulder close-up inside a dark 360-degree glass airport control tower during a raging midnight rainstorm. "
            "Exact 3D stylized donghua heroine Ye Lan from reference 1 (NO 2D ink outlines, luminous 3D porcelain side profile, glossy volumetric low black ponytail, dark navy ATC jacket, sleek black single-ear headset). "
            "Foreground focus on a large slanted deep-blue radar console screen displaying ONLY clean glowing geometric concentric teal rings, a churning crimson-red storm echo cloud, and ONE single trembling warm-golden aircraft dot right at the crimson storm edge (STRICTLY ZERO letters, ZERO numbers, ZERO text). "
            "Her slender 3D right hand hovers trembling half an inch above the glowing radar glass while lightning splits the rain-drenched tower glass behind."
        ),
        "vid_prompt": (
            "3D stylized donghua dramatic camera dolly-in past Ye Lan's 3D shoulder toward the glowing geometric radar screen. The warm-golden aircraft dot shudders tensely along the pulsing red storm echo while her slender 3D fingers tremble slightly in midair and rain sheets dynamically down the dark tower windows behind."
        ),
    },
    {
        "id": "P04", "out_dur": 4.0, "raw_dur": 5.0, "trans": "cut", "reuse_prev": False,
        "refs": ["CHAR_YELAN_3D_PORTRAIT.png", "CHAR_YELAN_3D_DONGHUA_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen iconic emotional peak 3D stylized donghua close-up of Ye Lan (exact breathtakingly beautiful 3D sculpted face, volumetric jet-black low ponytail with soft loose strands, tailored 3D deep navy stand-collar ATC jacket, white shirt with dark ribbon, matte-black single-ear headset from references 1 and 2, NO 2D black outlines) inside the dark 360-degree control tower during the peak thunderstorm. "
            "Thick luminous waterfalls of rain pour down the exterior tower glass right behind her; pulsing crimson alert light and cold cyan radar glow sculpt dramatic 3D highlights across her cheeks. "
            "Her large crystalline 3D eyes brim completely full of shining unshed tears yet NOT a single tear falls—lips pressed tightly together bravely, gaze locked fiercely forward; her right hand grips a matte-black radio handset tightly while her left hand presses firmly down onto a glowing console toggle switch."
        ),
        "vid_prompt": (
            "Gentle continuous slow push-in toward Ye Lan's 3D face (STRICTLY one continuous unbroken camera framing, NO angle jump, NO scene cut). Her finger presses firmly down onto the glowing red console switch while lightning flashes and thick waterfalls of rain pour down the tower glass behind; her glistening tear-filled 3D eyes remain fiercely steady, lips firmly closed, hair wisps stirring subtly."
        ),
    },
    {
        "id": "P05", "out_dur": 5.0, "raw_dur": 5.0, "trans": "cut", "reuse_prev": True,
        "refs": [],
        "key_prompt": "",
        "vid_prompt": (
            "Sweeping 3D cinema wide low-angle camera gliding swiftly forward down the flooded midnight airport runway. Pouring rain streaks glitter through blazing golden-white runway guide lights as the twin piercing landing headlights of the descending airliner sweep rapidly down through dark storm clouds toward camera."
        ),
    },
    {
        "id": "P06", "out_dur": 4.2, "raw_dur": 5.0, "trans": "cut", "reuse_prev": True,
        "refs": [],
        "key_prompt": "",
        "vid_prompt": (
            "High-budget 3D theatrical cinema low rear-three-quarter tracking shot racing smoothly behind the silver-white commercial jetliner rolling rapidly down the flooded midnight airport runway. Spinning landing gear tires kick up finely textured translucent backlit mist and sparkling water droplets illuminated warm gold by twin runway light rows as jagged lightning forks across dark indigo storm clouds and heavy rain streaks diagonally past."
        ),
    },
    {
        "id": "P07", "out_dur": 4.0, "raw_dur": 5.0, "trans": "cut", "reuse_prev": False,
        "refs": ["CHAR_YELAN_3D_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen poignant quiet 3D stylized donghua medium close-up inside the 360-degree airport control tower right after safe touchdown. "
            "Crimson emergency light is completely gone; calm cool pale pre-dawn slate-blue morning glow washes across the glass tower. "
            "On the foreground radar screen, the single warm-golden aircraft dot glows calmly steady right at the center of the geometric rings (ZERO text). "
            "Standing beside the console, 3D Ye Lan (exact sculpted 3D face, glossy low ponytail, dark navy ATC jacket, single-ear headset from reference 1, NO 2D black outlines) slowly uncurls her tense fingers releasing the matte-black radio handset onto the desk as her tight shoulders finally soften."
        ),
        "vid_prompt": (
            "Serene 3D stylized donghua medium close-up with gentle smooth pull-back (STRICTLY single unbroken camera framing, NO angle jump, NO scene cut). Ye Lan slowly relaxes her grip from the desk console, her 3D shoulders visibly exhaling and sinking down in profound relief as the warm golden radar dot glows steadily and cool pale dawn light brightens through the window, mouth softly closed."
        ),
    },
    {
        "id": "P08", "out_dur": 3.8, "raw_dur": 5.0, "trans": "cut", "reuse_prev": False,
        "refs": ["CHAR_YELAN_3D_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen luminous 3D stylized donghua close-up side profile of Ye Lan (exact sculpted porcelain 3D face, long delicate 3D eyelashes, volumetric jet-black low ponytail, dark navy ATC uniform collar and single-ear headset from reference 1, NO 2D black outlines) standing before the tall rain-beaded tower window as the storm passes. "
            "Outside the glass, parting storm clouds reveal a breathtaking Makoto Shinkai pale pearl-blue and soft peach dawn sky. "
            "Ye Lan gently closes her slightly red-rimmed eyes, inhaling peacefully as first warm dawn rim light traces her cheekbone and flowing hair strands, the faintest tender curve of relief resting on her closed lips."
        ),
        "vid_prompt": (
            "Exquisite 3D stylized donghua side-profile close-up with very gentle slow push-in (STRICTLY single unbroken framing, NO angle cut). Warm first peach dawn sunlight gradually brightens across Ye Lan's sculpted face and softly fluttering hair wisps as her long eyelashes stay peacefully closed, exhaling a quiet breath of relief with her brow completely smooth and closed lips softening gently."
        ),
    },
    {
        "id": "P09", "out_dur": 4.0, "raw_dur": 5.0, "trans": "dissolve", "reuse_prev": True,
        "refs": [],
        "key_prompt": "",
        "vid_prompt": (
            "Majestic Makoto Shinkai 3D cinema wide crane tilt sweeping smoothly upward from the mirror-wet concrete airport tarmac reflecting blazing pink-and-gold sunrise clouds up to the gleaming parked airliner and the radiant sunlit 360-degree glass control tower in crystal clear dawn air."
        ),
    },
    {
        "id": "P10", "out_dur": 4.2, "raw_dur": 5.0, "trans": "cut", "reuse_prev": False,
        "refs": ["CHAR_CHENYU_3D_PORTRAIT.png", "CHAR_CHENYU_3D_DONGHUA_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen golden-hour backlit 3D stylized donghua medium-wide shot on the mirror-wet sunrise airport tarmac (clear radiant dry morning, ZERO rain). "
            "Exact exceptionally handsome 3D donghua captain Chen Yu from references 1 and 2 wearing his sculpted 3D obsidian-charcoal double-breasted captain overcoat with pure-gold geometric four-stripe shoulder bars, crisp white shirt, and dark navy tie (NO 2D black outlines). "
            "Radiant molten-gold sunrise sunbeams flare behind the sleek aircraft wing, sculpting bright golden 3D rim light along his coat hem and windswept black hair. "
            "Pulling his matte-black flight roller suitcase with the tiny gleaming silver airplane-wing charm visible on its handle, he pauses beside a glowing sky-mirror puddle and tilts his handsome head upward toward the gleaming distant 360-degree control tower on the right with a warm, unguarded, deeply affectionate smile."
        ),
        "vid_prompt": (
            "Golden-hour 3D stylized donghua smooth gentle camera dolly-in (single unbroken camera move, NO angle cut). Standing beside the glowing sky-mirror tarmac puddle holding his black flight roller case, 3D Chen Yu slowly tilts his handsome head slightly higher toward the sunlit control tower as a deeply tender closed-lips gentle smile softens his eyes and face (mouth stays strictly closed), morning breeze flowing smoothly through his dark hair and coat hem."
        ),
    },
    {
        "id": "P11", "out_dur": 3.8, "raw_dur": 5.0, "trans": "cut", "reuse_prev": False,
        "refs": ["CHAR_YELAN_3D_PORTRAIT.png", "CHAR_YELAN_3D_DONGHUA_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen radiant sunlit 3D stylized donghua medium shot inside the sparkling 360-degree glass control tower flooded with dazzling warm golden-pink sunrise beams and floating luminous dust motes (clear bright dawn, ZERO rain). "
            "Exact breathtakingly beautiful 3D donghua Ye Lan from references 1 and 2 wearing her crisp sculpted 3D midnight-navy stand-collar ATC jacket over white collared shirt and charcoal straight trousers (NO 2D black outlines). "
            "Stepping gracefully toward the towering spotless floor-to-ceiling glass window overlooking the sunlit golden tarmac far below, she gently lifts her matte-black single-ear aviation headset off her head with both graceful 3D hands as her glossy dark hair catches sparkling golden morning light."
        ),
        "vid_prompt": (
            "Luminous 3D stylized donghua medium shot with smooth gentle dolly-in (STRICTLY single unbroken camera framing, NO angle cut). Sparkling golden sunrise dust motes float through warm morning sunbeams inside the bright glass tower as Ye Lan fluidly lifts off her black aviation headset with both hands and lowers it gracefully while looking softly down toward the sunlit tarmac, warm closed-lips smile."
        ),
    },
    {
        "id": "P12", "out_dur": 4.0, "raw_dur": 5.0, "trans": "cut", "reuse_prev": False,
        "refs": ["CHAR_YELAN_3D_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen unforgettable theatrical 3D stylized donghua finale close-up portrait of Ye Lan (exact breathtakingly beautiful sculpted 3D porcelain face, luminous crystalline almond brown eyes, volumetric glossy low black ponytail, dark navy ATC jacket with gold trim and white collar, NO headset, NO 2D black outlines) standing right beside the radiant sunrise-drenched tower glass (clear golden dawn, ZERO rain). "
            "Brilliant golden-pink sunrise sunlight backlights her floating 3D hair strands like spun amber and fills the glass behind with dreamy Makoto Shinkai rose-gold dawn clouds, lens flare bokeh, and the sunlit airport apron below. "
            "Lifting her graceful 3D right hand to gently tuck a wind-lifted strand behind her ear, she gazes slightly downward through the sunlit glass toward Chen Yu below and blossoms into the purest, brightest, completely tear-free heartfelt smile."
        ),
        "vid_prompt": (
            "Exquisite 3D stylized donghua finale close-up with gentle smooth pull-back bathed in golden sunrise lens flare and drifting gold light particles (STRICTLY single unbroken framing, NO angle jump). Ye Lan gracefully tucks a soft dark strand behind her ear, gazing slightly downward through the radiant sunrise glass as her eyes sparkle brightly and a pure, gentle, completely tear-free closed-lips smile blooms naturally across her face."
        ),
    },
]

PILOT_LYRICS = [
    (0.50,  5.35, "爱 三万里程的孤单"),
    (5.80,  8.95, "闪着等待的泪光"),
    (9.20, 12.25, "眺望可能的远方"),
    (12.60, 17.80, "Oh 爱 再远都在你身旁"),
    (18.20, 21.85, "心疼了解的目光"),
    (22.25, 25.45, "不流泪的机场"),
    (25.70, 29.45, "划下或多或少的伤"),
    (29.95, 33.20, "或真或假的谎"),
    (33.75, 36.95, "只求不忘了我"),
    (37.20, 41.40, "最真的模样"),
    (43.55, 48.50, "最真的微笑"),
]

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


def gen_image_api(
    out_path: Path, prompt: str, size: str, ref_paths: list[Path],
    quality: str, min_interval: float, retries: int, overwrite: bool, label: str,
) -> dict[str, Any]:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and not overwrite and out_path.stat().st_size > 10240:
        im = Image.open(out_path)
        return {"id": label, "status": "OK", "cached": True, "size": f"{im.size[0]}x{im.size[1]}"}

    api_key = os.environ["GPT_IMAGE_API_KEY"]
    base_url = os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1").rstrip("/")
    model = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst")
    headers = {"Authorization": "Bearer " + api_key}
    full_prompt = f"{prompt} Strictly avoid: {DONGHUA_3D_NEG}."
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
                    files = []
                    for rp in ref_paths:
                        fn, buf, mime = prepare_ref(rp)
                        files.append((fk, (fn, buf, mime)))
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
                wait_s = 16 if "rate_limit" in resp.text.lower() else 8 * attempt
                print(f"  [WARN] {label} HTTP {resp.status_code} (try {attempt}), retry in {wait_s}s...", flush=True)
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
            print(f"  [OK]   {label} ({im.size[0]}x{im.size[1]}, {len(raw)//1024} KB, {dt}s, refs={len(ref_paths)})", flush=True)
            return {"id": label, "status": "OK", "cached": False, "size": f"{im.size[0]}x{im.size[1]}", "elapsed_s": dt}
        except Exception as exc:
            last_err = str(exc)
            if attempt <= retries:
                time.sleep(6 * attempt)
            else:
                break
    dt = round(time.time() - t0, 1)
    print(f"  [FAIL] {label} ({dt}s): {last_err}", flush=True)
    return {"id": label, "status": "FAIL", "error": last_err, "elapsed_s": dt}


def run_chars(quality: str, min_interval: float, retries: int, overwrite: bool) -> int:
    CHAR_DIR.mkdir(parents=True, exist_ok=True)
    s1 = [c for c in CHAR_SPECS if not c["refs"]]
    s2 = [c for c in CHAR_SPECS if c["refs"]]
    print(f"\n=== [不流泪的机场 3D动态漫剧] Phase 1A: 3D Donghua Lead Sheets ({len(s1)}, q={quality}) ===", flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        r1 = [f.result() for f in as_completed([
            pool.submit(gen_image_api, CHAR_DIR / f"{c['id']}.png", c["prompt"], c["size"], [], quality, min_interval, retries, overwrite, c["id"])
            for c in s1
        ])]
    if any(r["status"] != "OK" for r in r1):
        return 1

    # Crop clean borderless left-half portraits for Stage 2 & Keyframe refs!
    for src, dst, xr in [
        ("CHAR_YELAN_3D_DONGHUA_SHEET.png", "CHAR_YELAN_3D_PORTRAIT.png", 0.55),
        ("CHAR_CHENYU_3D_DONGHUA_SHEET.png", "CHAR_CHENYU_3D_PORTRAIT.png", 0.55),
    ]:
        im = Image.open(CHAR_DIR / src)
        w, h = im.size
        im.crop((0, 0, int(w * xr), h)).save(CHAR_DIR / dst)

    print(f"\n=== [不流泪的机场 3D动态漫剧] Phase 1B: 3D Donghua Full-Body Renders ({len(s2)}, q={quality}) ===", flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        r2 = [f.result() for f in as_completed([
            pool.submit(
                gen_image_api, CHAR_DIR / f"{c['id']}.png", c["prompt"], c["size"],
                [CHAR_DIR / ("CHAR_YELAN_3D_PORTRAIT.png" if "YELAN" in c["id"] else "CHAR_CHENYU_3D_PORTRAIT.png")],
                quality, min_interval, retries, overwrite, c["id"],
            )
            for c in s2
        ])]
    return 0 if all(r["status"] == "OK" for r in r2) else 1


def build_kf_sheet() -> Path:
    imgs = [(s["id"], KF_DIR / f"{s['id']}.png") for s in PILOT_SHOTS if (KF_DIR / f"{s['id']}.png").exists()]
    cols, cw, ch, hh, pad = 4, 384, 256, 28, 10
    rows = (len(imgs) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cw + (cols + 1) * pad, rows * (ch + hh) + (rows + 1) * pad), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)
    for idx, (sid, p) in enumerate(imgs):
        r, c = divmod(idx, cols)
        x = pad + c * (cw + pad)
        y = pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
        draw.text((x + 8, y + 7), f"{sid} ({PILOT_SHOTS[idx]['out_dur']}s)", fill=(245, 245, 245))
        im = Image.open(p).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS)
        canvas.paste(im, (x, y + hh))
    dest = WORK_DIR / "qc_pilot_3d_keyframes.jpg"
    canvas.save(dest, quality=90)
    return dest


def run_keyframes(wanted: set[str] | None, concurrency: int, quality: str, min_interval: float, retries: int, overwrite: bool) -> int:
    KF_DIR.mkdir(parents=True, exist_ok=True)
    # Reuse the 4 pure-scenery/prop volumetric keyframes (P02, P05, P06, P09) from anime_v1
    for s in PILOT_SHOTS:
        if s["reuse_prev"]:
            src = PREV_KF_DIR / f"{s['id']}.png"
            dst = KF_DIR / f"{s['id']}.png"
            if src.exists() and (overwrite or not dst.exists()):
                shutil.copy2(src, dst)
                print(f"  [REUSE] {s['id']} volumetric scenery/prop copied from anime_v1", flush=True)

    shots = [s for s in PILOT_SHOTS if (not s["reuse_prev"]) and (wanted is None or s["id"] in wanted)]
    print(f"\n=== [不流泪的机场 3D动态漫剧] Phase 2: {len(shots)} 3D-Donghua Character Keyframes (concurrency={concurrency}, q={quality}) ===", flush=True)
    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=min(concurrency, max(1, len(shots)))) as pool:
        futs = []
        for s in shots:
            rps = [CHAR_DIR / r for r in s["refs"]]
            prompt = f"{DONGHUA_3D_STYLE} {s['key_prompt']}"
            futs.append(pool.submit(gen_image_api, KF_DIR / f"{s['id']}.png", prompt, "1536x1024", rps, quality, min_interval, retries, overwrite, s["id"]))
        for f in as_completed(futs):
            results.append(f.result())
    sheet = build_kf_sheet()
    ok = sum(1 for r in results if r["status"] == "OK")
    print(f"=== Keyframes Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | Sheet={sheet} ===", flush=True)
    return 0 if ok == len(shots) else 1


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


def run_videos(wanted: set[str] | None, width: int, height: int, overwrite: bool) -> int:
    CLIP_DIR.mkdir(parents=True, exist_ok=True)
    shots = [s for s in PILOT_SHOTS if wanted is None or s["id"] in wanted]
    tag = "s1_3ddonghua"
    print(f"\n=== [不流泪的机场 3D动态漫剧] Phase 3: Local A800 MiniMax H3 ({len(shots)} clips | {width}x{height}) ===", flush=True)
    t0 = time.time()
    ok = 0
    for s in shots:
        out_mp4 = CLIP_DIR / f"{s['id']}.mp4"
        if out_mp4.exists() and not overwrite and out_mp4.stat().st_size > 50000:
            ok += 1
            print(f"  [CACHED] {s['id']}", flush=True)
            continue
        kf = KF_DIR / f"{s['id']}.png"
        frames = duration_to_frames(float(s["raw_dur"]))
        uploaded = upload_image_to_comfy(kf, tag)
        seed = random.randint(1, 2**53 - 1)
        prefix = f"{tag}_{s['id']}_{uuid.uuid4().hex[:6]}"
        suffix = I2V_3D_SCENERY_SUFFIX if not s["refs"] else I2V_3D_DONGHUA_SUFFIX
        full_prompt = f"{s['vid_prompt']}{suffix}"
        ts = time.time()
        wf = build_i2v_workflow(uploaded, full_prompt, width, height, frames, seed, prefix)
        q = requests.post(f"{COMFY_BASE_URL}/prompt", json={"prompt": wf, "client_id": f"{tag}-{s['id']}"}, timeout=30)
        q.raise_for_status()
        pid = q.json()["prompt_id"]
        print(f"  [GPU]  Queued {s['id']} ({width}x{height}, {frames}f, pid={pid[:8]})...", flush=True)
        deadline = time.time() + 900
        saved_file = None
        while time.time() < deadline:
            time.sleep(2.5)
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
                print(f"  [FAIL] {s['id']}: timeout", flush=True)
                continue
        shutil.copy2(saved_file, out_mp4)
        ok += 1
        print(f"  [OK]   VID {s['id']} ({out_mp4.stat().st_size//1024} KB, {time.time()-ts:.1f}s)", flush=True)

    tmp = WORK_DIR / "_vid_qc_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    rows_meta = []
    for s in PILOT_SHOTS:
        mp4 = CLIP_DIR / f"{s['id']}.mp4"
        if not mp4.exists():
            continue
        d = probe_dur(mp4)
        mb = mp4.stat().st_size / (1024 * 1024)
        fs = []
        for lbl, tpos in [("h", 0.25), ("m", d * 0.5), ("t", max(0.3, d - 0.35))]:
            jpg = tmp / f"{s['id']}_{lbl}.jpg"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{tpos:.2f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "4", str(jpg)], check=True)
            fs.append(jpg)
        rows_meta.append((s["id"], d, mb, fs))
    cw, ch, hh, pad = 320, 180, 24, 8
    canvas = Image.new("RGB", (3 * cw + 4 * pad, len(rows_meta) * (ch + hh) + (len(rows_meta) + 1) * pad), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)
    for r_i, (vid, d, mb, fs) in enumerate(rows_meta):
        y = pad + r_i * (ch + hh + pad)
        for c_i, (fp, lbl) in enumerate(zip(fs, [f"{vid} HEAD", f"{vid} MID ({d/2:.1f}s)", f"{vid} TAIL ({d:.1f}s|{mb:.1f}MB)"])):
            x = pad + c_i * (cw + pad)
            draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
            draw.text((x + 6, y + 6), lbl, fill=(245, 245, 245))
            canvas.paste(Image.open(fp).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
    qc_vid = WORK_DIR / "qc_pilot_3d_videos.jpg"
    canvas.save(qc_vid, quality=86)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"=== Videos Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | QC={qc_vid} ===", flush=True)
    return 0 if ok == len(shots) else 1


def ass_time(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def run_assemble() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    seg_dir = OUT_DIR / "_segs"
    seg_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    fps = 24
    dissolve_dur = 0.55
    total_video_dur = sum(s["out_dur"] for s in PILOT_SHOTS) - sum(dissolve_dur for s in PILOT_SHOTS[1:] if s["trans"] == "dissolve")

    master_mp3 = SONG_DIR / "audio" / "song_master.mp3"
    pilot_audio = OUT_DIR / "pilot_audio.wav"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{AUDIO_START_SEC:.3f}", "-t", f"{total_video_dur:.3f}",
        "-i", str(master_mp3),
        "-af", f"afade=t=in:st=0:d=0.35,afade=t=out:st={max(0, total_video_dur-1.6):.3f}:d=1.6",
        str(pilot_audio),
    ], check=True)

    ass_path = OUT_DIR / "pilot_lyrics.ass"
    ass_lines = [
        """[Script Info]
Title: 不流泪的机场 - 3D动态AI漫剧样片 (49s)
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Noto Serif CJK SC,48,&H00FFFFFF,&H000000FF,&H400A101C,&H8004060A,0,0,0,0,100,100,3.5,0,1,2.6,1.6,2,80,80,52,1
Style: SceneTag,Noto Sans CJK SC,26,&H25F2F5FA,&H000000FF,&H500A101C,&H8004060A,0,0,0,0,100,100,5,0,1,1.6,1.0,7,68,60,44,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""
    ]
    ass_lines.append(f"Dialogue: 1,{ass_time(0.4)},{ass_time(4.0)},SceneTag,,0,0,0,,{{\\fad(300,500)}}深夜 · 强雷暴返航进近")
    ass_lines.append(f"Dialogue: 1,{ass_time(33.4)},{ass_time(37.2)},SceneTag,,0,0,0,,{{\\fad(400,600)}}破晓 · 停机坪")
    for l0, l1, txt in PILOT_LYRICS:
        ass_lines.append(f"Dialogue: 0,{ass_time(l0)},{ass_time(l1)},Lyric,,0,0,0,,{{\\fad(140,160)}}{txt}")
    ass_path.write_text("\n".join(ass_lines) + "\n", encoding="utf-8")

    seg_info: list[tuple[Path, float, str]] = []
    for idx, s in enumerate(PILOT_SHOTS):
        src = CLIP_DIR / f"{s['id']}.mp4"
        real_d = probe_dur(src)
        out_d = float(s["out_dur"])
        trim_st = 0.08
        avail = real_d - trim_st - 0.05
        if avail >= out_d:
            vf = (
                f"trim=start={trim_st:.3f}:duration={out_d:.3f},setpts=PTS-STARTPTS,"
                f"fps={fps},scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0.0,"
                f"setsar=1,format=yuv420p"
            )
        else:
            factor = out_d / max(0.5, avail)
            vf = (
                f"trim=start={trim_st:.3f}:duration={avail:.3f},setpts=(PTS-STARTPTS)*{factor:.6f},"
                f"fps={fps},scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0.0,"
                f"setsar=1,format=yuv420p"
            )
        seg_mp4 = seg_dir / f"{idx:02d}_{s['id']}.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", str(src),
            "-an", "-vf", vf, "-t", f"{out_d:.3f}",
            "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p",
            str(seg_mp4),
        ], check=True)
        seg_info.append((seg_mp4, probe_dur(seg_mp4), s["trans"]))

    final_mp4 = OUT_DIR / "不流泪的机场_3D动态AI漫剧样片_49s_1080p.mp4"
    inputs: list[str] = []
    for p, _, _ in seg_info:
        inputs += ["-i", str(p)]
    inputs += ["-i", str(pilot_audio)]

    fc_parts: list[str] = []
    for i in range(len(seg_info)):
        fc_parts.append(f"[{i}:v]fps={fps},settb=1/24000,setpts=PTS-STARTPTS[s{i}]")
    cur_label = "[s0]"
    cur_len = seg_info[0][1]
    for i in range(1, len(seg_info)):
        trans = seg_info[i][2]
        out_label = f"[v{i}]"
        if trans == "dissolve":
            offset = cur_len - dissolve_dur
            fc_parts.append(f"{cur_label}[s{i}]xfade=transition=fade:duration={dissolve_dur:.3f}:offset={offset:.3f},settb=1/24000{out_label}")
            cur_len = offset + seg_info[i][1]
        else:
            fc_parts.append(f"{cur_label}[s{i}]concat=n=2:v=1:a=0,settb=1/24000{out_label}")
            cur_len += seg_info[i][1]
        cur_label = out_label

    ass_esc = str(ass_path).replace("\\", "\\\\").replace(":", "\\:")
    fc_parts.append(
        f"{cur_label}fade=t=in:st=0:d=0.45,fade=t=out:st={max(0, cur_len-1.6):.2f}:d=1.6,"
        f"ass='{ass_esc}',format=yuv420p[vout]"
    )

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(fc_parts),
        "-map", "[vout]", "-map", f"{len(seg_info)}:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-shortest",
        str(final_mp4),
    ], check=True)

    fdur = probe_dur(final_mp4)
    fmb = final_mp4.stat().st_size / (1024 * 1024)
    print(f"  [OK] FINAL 1080p 3D-DONGHUA PILOT -> {final_mp4} ({fdur:.2f}s, {fmb:.2f} MB, {time.time()-t0:.1f}s)", flush=True)

    qc_tmp = OUT_DIR / "_qc12"
    qc_tmp.mkdir(parents=True, exist_ok=True)
    cw, ch, hh, pad = 420, 236, 26, 10
    canvas = Image.new("RGB", (4 * cw + 5 * pad, 3 * (ch + hh) + 4 * pad), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)
    t_cursor = 0.0
    for idx, s in enumerate(PILOT_SHOTS):
        if idx > 0 and s["trans"] == "dissolve":
            t_cursor -= dissolve_dur
        sample_ts = min(fdur - 0.5, t_cursor + s["out_dur"] * 0.55)
        jpg = qc_tmp / f"f_{idx:02d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{sample_ts:.2f}", "-i", str(final_mp4), "-frames:v", "1", "-q:v", "3", str(jpg)], check=True)
        r, c = divmod(idx, 4)
        x = pad + c * (cw + pad)
        y = pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
        draw.text((x + 8, y + 6), f"{s['id']} @ {sample_ts:.1f}s ({s['out_dur']}s 1.0x)", fill=(245, 245, 245))
        canvas.paste(Image.open(jpg).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
        t_cursor += s["out_dur"]
    qc12 = OUT_DIR / "qc_pilot_3d_final_12shots.jpg"
    canvas.save(qc12, quality=90)
    shutil.rmtree(qc_tmp, ignore_errors=True)
    shutil.rmtree(seg_dir, ignore_errors=True)
    print(f"  [QC] 12-shot delivery sheet -> {qc12}", flush=True)
    return 0


def main() -> int:
    load_dotenv(STUDIO_ROOT / ".env")
    p = argparse.ArgumentParser()
    p.add_argument("--phase", choices=["chars", "keyframes", "videos", "assemble"], required=True)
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

    if args.phase == "chars":
        return run_chars(args.quality, args.min_interval, args.retries, args.overwrite)
    elif args.phase == "keyframes":
        return run_keyframes(wanted, args.concurrency, args.quality, args.min_interval, args.retries, args.overwrite)
    elif args.phase == "videos":
        return run_videos(wanted, args.width, args.height, args.overwrite)
    elif args.phase == "assemble":
        return run_assemble()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
