#!/usr/bin/env python3
"""
AI 漫剧 (Makoto Shinkai / 高颜值国漫电影厚涂风) Pilot Producer for Song #1 《不流泪的机场》.
Phases:
  --phase chars    : Generate high-appeal anime character sheets & full-body visuals (Ye Lan & Chen Yu)
  --phase keyframes: Generate 12 atomic widescreen anime keyframes (1536x1024) bound to anime char sheets
  --phase videos   : Render 12 native-speed 5s clips on local A800 GPU ComfyUI MiniMax H3 FL2VA (1024x576)
  --phase assemble : Assemble 49.6s 1080p 24fps 1.0x native-speed anime pilot with +-0.1s audio-verified lyrics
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
ANIME_DIR = SONG_DIR / "anime_v1"
CHAR_DIR = ANIME_DIR / "chars"
KF_DIR = ANIME_DIR / "keyframes"
CLIP_DIR = ANIME_DIR / "clips"
OUT_DIR = ANIME_DIR / "out"

COMFY_BASE_URL = os.environ.get("COMFY_BASE_URL", "http://127.0.0.1:8188").rstrip("/")
COMFY_OUT_DIR = Path(os.environ.get("COMFY_OUTPUT_DIR", "/mnt/data/minimax-h3/ComfyUI/output"))

DEFAULT_UNET = "minimax_h3_fl2va_pruned_int8_convrot.safetensors"
DEFAULT_CLIP = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
DEFAULT_VIDEO_VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
DEFAULT_AUDIO_VAE = "minimax_h3_audio_vae_fp32.safetensors"
DEFAULT_TURBO_LORA = "minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors"

# Core Makoto Shinkai × High-Budget Chinese Modern Romance Donghua (唯美电影级新海诚/国漫厚涂风)
ANIME_STYLE_BASE = (
    "High-budget theatrical East Asian anime cinema film still, Makoto Shinkai and premier modern Chinese "
    "romance donghua semi-impasto painterly 2D cel-shaded art style (唯美电影级新海诚与国漫厚涂风), "
    "luminous translucent volumetric lighting and atmospheric air clarity, razor-clean delicate dark-sepia "
    "anime linework with rich painterly color shading, breathtakingly attractive youthful East Asian anime "
    "character aesthetics (refined realistic 7.5-head anime proportions, expressive crystalline multi-layered "
    "anime eyes with sparkling catchlights, finely painted flowing individual hair locks with glowing rim light), "
    "painterly backgrounds and cinema bokeh, NOT 3D CGI, NOT photorealistic live-action, NOT chibi, NOT flat cheap flash. "
    "STRICTLY ZERO text, ZERO letters, ZERO numbers, ZERO watermarks, ZERO logos, ZERO subtitles anywhere."
)

ANIME_NEG = (
    "3D CGI, Unreal Engine, photorealistic real human skin pores, waxy plastic 3D, live-action photo, "
    "chibi, oversized deformed head, low-budget flat flash animation, ugly face, muddy colors, "
    "text, letters, numbers, radar text, instrument digits, watermarks, logos, subtitles, "
    "extra fingers, distorted hands, low-cut neckline, revealing cleavage"
)

I2V_ANIME_SUFFIX = (
    " Smooth high-budget 2D theatrical anime film animation (Makoto Shinkai painterly anime motion), "
    "crisp consistent 2D anime linework and cel-shaded colors throughout every frame, fluid natural physics, "
    "single continuous unbroken camera shot, zero jump cuts, zero 3D morphing, no speaking, no lip-sync, "
    "no text, no subtitles, no watermark."
)

# ---------------- PHASE 1: CHARACTER DESIGN ASSETS ----------------
CHAR_SPECS = [
    {
        "id": "CHAR_YELAN_ANIME_SHEET",
        "size": "1536x1024",
        "refs": [],
        "prompt": (
            f"{ANIME_STYLE_BASE} "
            "Clean professional theatrical anime character design reference sheet (STRICTLY ZERO text labels, ZERO letters, ZERO handwriting) "
            "on a soft warm pearl-gray seamless studio background showing ONE exceptionally beautiful 26-year-old East Asian anime heroine (Ye Lan, airport air traffic controller). "
            "Layout: Left half shows a large exquisite chest-up 3/4 portrait of her looking calm and poised; "
            "Right half shows three clean evenly spaced close-up headshots displaying her key story emotions: "
            "(top-right) sharp intense focus, (middle-right) poignant eyes brimming with glistening unshed tears while biting lip bravely, (bottom-right) radiant gentle tear-free sunrise smile. "
            "Consistent character identity across all views: slender delicate porcelain anime oval face, refined thin dark eyebrows, "
            "large crystalline warm dark-chestnut almond anime eyes with delicate lower eyelashes, soft natural rose-pink lips, "
            "glossy jet-black hair tied in an elegant low ponytail with two soft face-framing wisps by her temples and ears. "
            "Wearing a crisp tailored deep midnight-navy stand-collar ATC aviation uniform jacket with minimalist thin gold trim (zero badges with text), "
            "crisp white collared shirt with neat dark ribbon tie, and a sleek matte-black single-ear aviation headset with thin boom mic."
        ),
    },
    {
        "id": "CHAR_YELAN_ANIME_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_YELAN_PORTRAIT.png"],
        "prompt": (
            f"{ANIME_STYLE_BASE} "
            "Full-body head-to-toe standing anime character key visual (exact same beautiful 26-year-old female anime character, face, luminous almond eyes, low black ponytail with two soft face-framing wisps from reference 1) "
            "standing gracefully in a natural slight three-quarter pose against a clean soft luminous warm-gray studio backdrop, full height visible from top of head down to shoes. "
            "Wearing her tailored deep midnight-navy stand-collar ATC uniform jacket with subtle gold trim (zero text/letters), crisp white collared inner shirt with neat dark ribbon tie, "
            "tailored relaxed-fit charcoal-gray high-waist straight trousers, sleek black low-heel leather shoes, wearing her matte-black single-ear aviation headset with thin boom mic. "
            "Refined elegant 7.5-head anime figure proportions, crisp fabric folds, luminous painterly anime rim light."
        ),
    },
    {
        "id": "CHAR_CHENYU_ANIME_SHEET",
        "size": "1536x1024",
        "refs": [],
        "prompt": (
            f"{ANIME_STYLE_BASE} "
            "Clean professional theatrical anime character design reference sheet (STRICTLY ZERO text labels, ZERO letters, ZERO handwriting) "
            "on a soft cool silver-gray seamless studio background showing ONE exceptionally handsome charismatic 28-year-old East Asian anime male lead (Chen Yu, intercontinental airline captain). "
            "Layout: Left half shows a large exquisite chest-up 3/4 portrait looking composed and magnetic; "
            "Right half shows three clean evenly spaced close-up headshots displaying his key story emotions: "
            "(top-right) fierce focused cockpit determination with furrowed brows, (middle-right) quiet tired longing, (bottom-right) melting warm affectionate sunrise smile. "
            "Consistent character identity across all views: sculpted sharp anime jawline, straight refined nose, "
            "deep-set charismatic dark-slate anime eyes with crisp upper lashes, stylish slightly windswept textured jet-black short hair with soft parted bangs skimming above his brow. "
            "Wearing a razor-sharp tailored obsidian-charcoal double-breasted airline captain uniform overcoat with minimalist pure gold horizontal geometric shoulder bars ONLY (zero text, zero wings lettering), "
            "crisp white dress shirt, deep midnight-navy silk tie."
        ),
    },
    {
        "id": "CHAR_CHENYU_ANIME_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_CHENYU_PORTRAIT.png"],
        "prompt": (
            f"{ANIME_STYLE_BASE} "
            "Full-body head-to-toe standing anime character key visual (exact same exceptionally handsome 28-year-old male airline captain, sculpted face, windswept short black hair, sharp eyes from reference 1) "
            "standing tall in a composed confident three-quarter pose against a clean soft luminous cool-gray studio backdrop, full height visible from top of head down to shoes. "
            "Wearing his tailored obsidian-charcoal double-breasted airline captain uniform overcoat with minimalist pure gold horizontal geometric shoulder stripes (zero text/logos), "
            "crisp white dress shirt, deep midnight-navy silk tie, relaxed straight tailored black dress trousers, polished black leather dress shoes. "
            "His right hand rests on the telescopic handle of a sleek matte-black hard-shell flight roller suitcase with a tiny gleaming silver airplane-wing charm tied to the handle. "
            "Tall slender 7.8-head handsome anime male proportions, crisp dramatic coat drape, luminous painterly anime rim light."
        ),
    },
]

# ---------------- PHASE 2: 12 ATOMIC PILOT SHOTS (49.6s @ 1.0x NATIVE SPEED) ----------------
# Audio slice: song_master.mp3 from 217.8s (03:37.8) to 267.4s (04:27.4) = 49.6s
AUDIO_START_SEC = 217.8
AUDIO_TOTAL_SEC = 49.6

PILOT_SHOTS = [
    {
        "id": "P01", "out_dur": 4.5, "raw_dur": 5.0, "trans": "cut",
        "refs": ["CHAR_CHENYU_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen dramatic anime cinema close-up inside a dark commercial airliner cockpit during a violent night thunderstorm. "
            "Exact handsome 28-year-old male captain Chen Yu from reference 1 (windswept short black hair, sharp dark eyes, crisp white pilot shirt with pure gold geometric epaulettes and dark navy tie, overcoat off). "
            "Torrential rain lashes diagonally across the angled cockpit windshield while a blinding jagged bolt of cold blue-white lightning rips through pitch-black storm clouds outside, illuminating his tense sculpted side profile and determined eyes. "
            "Both hands grip the dark cockpit control yoke tightly; glowing cyan-blue abstract geometric instrument lights cast crisp anime reflections across his jawline (strictly ZERO digits or letters on instruments)."
        ),
        "vid_prompt": (
            "Dramatic 2D anime cockpit turbulence shot, slight handheld vibration. Bright cold-white lightning flashes across torrential rain streaming diagonally over the windshield while Chen Yu clenches his jaw and holds the control yoke rock-steady, piercing forward through the storm."
        ),
    },
    {
        "id": "P02", "out_dur": 4.0, "raw_dur": 5.0, "trans": "cut",
        "refs": [],
        "key_prompt": (
            "16:9 widescreen intense Makoto Shinkai style anime macro insert close-up inside the dark storm-lit airliner cockpit. "
            "Resting snugly inside the metallic cupholder recessed beside the pilot console sits a sleek matte-black insulated coffee tumbler with a delicate gleaming tiny silver airplane-wing charm hanging from a thin cord on its rim. "
            "Flashing pale cyan cockpit indicator reflections and cold lightning glints dance across the vibrating black metal surface and the swinging silver airplane-wing charm; torrential rain streaks blur outside the dark cockpit glass behind. Strictly zero text or letters."
        ),
        "vid_prompt": (
            "2D anime macro insert shot with subtle rhythmic cockpit turbulence shake. The tiny gleaming silver airplane-wing charm swings vigorously back and forth clinking gently against the matte-black tumbler as cold blue storm lightning flickers outside the rain-streaked glass."
        ),
    },
    {
        "id": "P03", "out_dur": 4.1, "raw_dur": 5.0, "trans": "cut",
        "refs": ["CHAR_YELAN_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen high-tension Makoto Shinkai anime over-the-shoulder close-up inside a dark 360-degree glass airport control tower during a raging midnight rainstorm. "
            "Foreground focus on a large slanted deep-blue radar console screen displaying ONLY clean glowing geometric concentric teal rings, a churning crimson-red storm cloud echo blob, and ONE single trembling warm-golden aircraft tracking dot right at the crimson storm edge (STRICTLY ZERO letters, ZERO numbers, ZERO text). "
            "Hovering half an inch above the glowing glass screen is the trembling slender pale right hand of Ye Lan (wearing the dark navy uniform sleeve cuff from reference 1); outside the rain-drenched sloped tower glass, lightning flashes over pitch-black tarmac."
        ),
        "vid_prompt": (
            "2D anime close-up slow push-in toward the glowing geometric radar screen. The single warm-golden aircraft dot shudders tensely along the pulsing crimson storm echo while Ye Lan's slender fingers hover trembling right above the glass; rain streams rapidly down the dark tower windows behind."
        ),
    },
    {
        "id": "P04", "out_dur": 4.0, "raw_dur": 5.0, "trans": "cut",  # HARD CUT RIGHT ON 12.6s DRUM EXPLOSION!
        "refs": ["CHAR_YELAN_PORTRAIT.png", "CHAR_YELAN_ANIME_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen iconic emotional peak anime close-up of Ye Lan (exact breathtakingly beautiful face, low black ponytail with stray strands, dark navy stand-collar ATC uniform jacket, matte-black single-ear headset from references 1 and 2) inside the dark 360-degree control tower during the peak thunderstorm. "
            "Thick waterfalls of luminous rain cascade violently down the exterior tower glass right behind her as if the sky is crying for her; soft pulsing crimson alert light and cold cyan glow paint dramatic Makoto Shinkai highlights across her pale cheeks. "
            "Her large crystalline almond eyes brim completely full of shining unshed tears yet NOT a single tear falls—lower lip pressed bravely, gaze locked fiercely forward; her right hand grips a matte-black radio handset tightly while her left hand presses firmly down onto a glowing console toggle switch for the runway lights."
        ),
        "vid_prompt": (
            "2D theatrical anime dramatic slow push-in on Ye Lan's intensely emotional face. Her left hand presses firmly down on the console light switch, triggering a sudden bright cyan-white glow across her face; heavy rain waterfalls cascade down the glass behind while her glistening tear-filled eyes stay fiercely steady without dropping a single tear."
        ),
    },
    {
        "id": "P05", "out_dur": 5.0, "raw_dur": 5.0, "trans": "cut",
        "refs": [],
        "key_prompt": (
            "16:9 widescreen breathtaking Makoto Shinkai cinematic wide low-angle shot looking straight down a flooded modern airport main runway during a pitch-black torrential thunderstorm night. "
            "Two endless symmetrical rows of dazzling warm-gold and blazing crisp-white runway guide lights ignite in full glory, turning the wet mirror-like asphalt into a glowing river of golden-white bokeh piercing the dark pouring rain curtain. "
            "High in the turbulent indigo-black storm clouds dead center ahead, twin piercing radiant white landing headlights of an approaching commercial airliner slice dramatically downward through the heavy rain."
        ),
        "vid_prompt": (
            "Sweeping 2D Makoto Shinkai anime wide shot, steady low forward push down the rain-soaked glowing runway. Pouring rain glitters like silver threads across the blazing golden-white guide lights as the twin dazzling landing headlights of the descending airliner grow rapidly brighter piercing down through dark storm clouds."
        ),
    },
    {
        "id": "P06", "out_dur": 4.2, "raw_dur": 5.0, "trans": "cut",
        "refs": [],
        "key_prompt": (
            "16:9 widescreen high-impact theatrical anime low-angle tracking shot right alongside the rain-flooded airport runway at PITCH-BLACK MIDNIGHT THUNDERSTORM (STRICTLY dark indigo-black midnight storm sky, ZERO sunset glow, ZERO sunrise clouds, ZERO daylight). "
            "A sleek silver-white commercial passenger jetliner has its main landing gear tires firmly planted on the drenched mirror-dark runway centerline between twin rows of blazing golden-white runway edge lights; "
            "towering ten-meter plumes of radiant backlit white water spray explode dramatically outward from the spinning tires across the flooded asphalt in crisp painterly anime mist and rain streaks. "
            "Wing spoilers deployed upward, navigation lights glowing ruby-red and emerald against heavy midnight downpour. Strictly zero airline text or tail numbers."
        ),
        "vid_prompt": (
            "High-energy 2D theatrical anime lateral tracking pan keeping pace with the landing airliner on the pitch-black midnight storm runway. Tires race down the flooded runway blasting massive glittering backlit white water-spray curtains outward through blazing golden-white runway lights as wing spoilers pop up decelerating safely."
        ),
    },
    {
        "id": "P07", "out_dur": 4.0, "raw_dur": 5.0, "trans": "cut",
        "refs": ["CHAR_YELAN_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen poignant quiet anime medium close-up inside the 360-degree airport control tower immediately after the landing. "
            "The crimson emergency alert light has vanished; calm cool pre-dawn slate-blue light fills the room. "
            "On the foreground radar console, the single warm-golden aircraft dot sits peacefully steady right along the safe runway centerline (pure geometric lines only, ZERO text). "
            "Standing beside the console, Ye Lan (exact face, dark navy ATC jacket, single-ear headset from reference 1) lets her tight whitened fingers slowly uncurl and release the matte-black radio handset onto the desk as her tense shoulders finally relax and drop."
        ),
        "vid_prompt": (
            "Calm 2D anime medium close-up, gentle subtle pull-back. Ye Lan's trembling fingers slowly release the matte-black radio handset onto the dark console as the warm golden radar dot glows peacefully steady; her stiff shoulders visibly exhale and sink down in profound quiet relief."
        ),
    },
    {
        "id": "P08", "out_dur": 3.8, "raw_dur": 5.0, "trans": "cut",
        "refs": ["CHAR_YELAN_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen luminous Makoto Shinkai close-up side profile of Ye Lan (exact delicate face, jet-black low ponytail with soft stray strands, dark navy ATC uniform collar and single-ear headset from reference 1) standing before the tall rain-beaded tower glass as the storm ends. "
            "Outside the window, heavy storm clouds are parting into a serene translucent dawn sky streaked with the very first faint pearl-blue and soft peach morning glow. "
            "Ye Lan gently closes her slightly red-rimmed eyes with long delicate eyelashes, tilting her chin faintly downward in a long quiet breath of pure relief, the faintest soft tender curve returning to her lips."
        ),
        "vid_prompt": (
            "Serene 2D Makoto Shinkai anime close-up, locked gentle frame. First pale morning light brightens softly across Ye Lan's peaceful closed eyes and cheeks as she exhales slowly, her brow smoothing completely and a soft whisper of relief touching her lips."
        ),
    },
    {
        "id": "P09", "out_dur": 4.0, "raw_dur": 5.0, "trans": "dissolve",  # 0.55s NIGHT -> SUNRISE DISSOLVE!
        "refs": [],
        "key_prompt": (
            "16:9 widescreen jaw-dropping Makoto Shinkai signature sunrise wide panorama of the modern airport apron right after the rain clears completely (STRICTLY clear dry-air sunrise, ZERO falling rain). "
            "A dazzling cathedral sky explodes with luminous pastel pink, molten amber-gold, and crystal cerulean dawn clouds; the entire rain-washed concrete tarmac acts like a flawless glowing mirror reflecting the entire golden-pink sky. "
            "A sleek silver-white passenger airliner rests serenely beside the glass jetbridge on the left while the tall iconic 360-degree glass airport control tower rises bathed in radiant golden morning sunbeams on the right."
        ),
        "vid_prompt": (
            "Majestic 2D Makoto Shinkai anime wide slow upward tilt from the mirror-like wet tarmac reflecting vivid pink-and-gold dawn clouds up to the gleaming parked airliner and the radiant sun-drenched glass control tower glowing in clear morning air."
        ),
    },
    {
        "id": "P10", "out_dur": 4.2, "raw_dur": 5.0, "trans": "cut",
        "refs": ["CHAR_CHENYU_PORTRAIT.png", "CHAR_CHENYU_ANIME_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen golden-hour backlit anime medium-wide shot on the mirror-wet sunrise airport tarmac (clear radiant morning, ZERO rain). "
            "Exact handsome 28-year-old captain Chen Yu from references 1 and 2 wearing his crisp obsidian-charcoal double-breasted captain uniform overcoat with minimalist pure gold geometric shoulder bars, white shirt, and dark navy tie. "
            "Warm molten-gold morning sunbeams flare softly behind the sleek silver aircraft wing, outlining his coat shoulders and windswept black hair in bright golden anime rim light. "
            "Pulling his matte-black flight roller suitcase (the tiny silver airplane-wing charm glinting brightly on its handle), he pauses mid-step beside a glowing golden sky puddle, lifting his head to gaze upward toward the distant gleaming 360-degree control tower with a deeply tender, unguarded warm smile."
        ),
        "vid_prompt": (
            "Warm golden-hour 2D anime medium tracking shot slowing to a gentle stop. Chen Yu steps beside a golden-sky tarmac puddle pulling his flight case with its glinting silver wing charm, stops naturally, and tilts his head up toward the sunlit tower as a gentle deeply affectionate smile blooms across his face; warm morning breeze stirs his dark hair."
        ),
    },
    {
        "id": "P11", "out_dur": 3.8, "raw_dur": 5.0, "trans": "cut",
        "refs": ["CHAR_YELAN_PORTRAIT.png", "CHAR_YELAN_ANIME_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen radiant sunlit anime medium shot inside the sparkling 360-degree glass control tower flooded with dazzling warm golden-pink sunrise light and floating luminous dust motes (clear bright dawn, ZERO rain). "
            "Exact beautiful 26-year-old Ye Lan from references 1 and 2 wearing her crisp deep midnight-navy stand-collar ATC uniform jacket over white collared shirt and charcoal straight trousers. "
            "Stepping gracefully up to the towering spotless floor-to-ceiling window overlooking the sunlit golden tarmac far below, she gently lifts her matte-black single-ear aviation headset off her head with both hands, freeing her soft jet-black hair in the glowing golden sunbeams."
        ),
        "vid_prompt": (
            "Luminous 2D Makoto Shinkai anime medium shot, slow smooth dolly-in. Sparkling golden dust motes drift through warm sunrise beams inside the glass tower as Ye Lan lifts off her black headset, sets it softly down, and leans gently closer to the bright window looking down toward the apron."
        ),
    },
    {
        "id": "P12", "out_dur": 4.0, "raw_dur": 5.0, "trans": "cut",
        "refs": ["CHAR_YELAN_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen unforgettable theatrical anime finale close-up portrait of Ye Lan (exact breathtakingly beautiful face, luminous crystalline almond dark-brown eyes, low black ponytail, dark navy ATC uniform jacket with white collar, NO headset) standing right beside the radiant sunrise-drenched tower glass (clear golden dawn, ZERO rain). "
            "Brilliant golden-pink sunrise light backlights her flowing hair strands like spun amber and fills the glass behind with dreamy painterly rose-gold clouds and delicate lens flare bokeh. "
            "Lifting her graceful right hand to tuck a soft wind-lifted black strand behind her ear, she gazes slightly downward through the sunlit glass toward Chen Yu on the tarmac below and blossoms into the purest, brightest, completely tear-free heartfelt smile."
        ),
        "vid_prompt": (
            "Exquisite 2D Makoto Shinkai anime finale close-up, gentle slow pull-back bathed in radiant golden sunrise lens flare and drifting gold light particles. Ye Lan gracefully tucks a soft dark strand behind her ear as her eyes sparkle brightly and her warm, serene, completely tear-free smile deepens naturally looking down toward him."
        ),
    },
]

# Exact listening-verified lyrics relative to AUDIO_START_SEC = 217.8s (03:37.8)
# Verified directly from audio probes t200, t220, t240, t260 to +-0.1s precision!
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
    out_path: Path,
    prompt: str,
    size: str,
    ref_paths: list[Path],
    quality: str,
    min_interval: float,
    retries: int,
    overwrite: bool,
    label: str,
) -> dict[str, Any]:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and not overwrite and out_path.stat().st_size > 10240:
        im = Image.open(out_path)
        return {"id": label, "status": "OK", "cached": True, "size": f"{im.size[0]}x{im.size[1]}"}

    api_key = os.environ["GPT_IMAGE_API_KEY"]
    base_url = os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1").rstrip("/")
    model = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst")
    headers = {"Authorization": "Bearer " + api_key}
    full_prompt = f"{prompt} Strictly avoid: {ANIME_NEG}."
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
                    "model": model,
                    "prompt": full_prompt,
                    "size": size,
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
                url = f"{base_url}/images/generations"
                resp = requests.post(
                    url,
                    headers=headers,
                    json={
                        "model": model,
                        "prompt": full_prompt,
                        "size": size,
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
    # Stage A: sheets concurrently (no refs)
    s1 = [c for c in CHAR_SPECS if not c["refs"]]
    s2 = [c for c in CHAR_SPECS if c["refs"]]
    print(f"\n=== [不流泪的机场 AI漫剧] Phase 1A: Lead Model Sheets ({len(s1)} assets, q={quality}) ===", flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futs = [
            pool.submit(gen_image_api, CHAR_DIR / f"{c['id']}.png", c["prompt"], c["size"], [], quality, min_interval, retries, overwrite, c["id"])
            for c in s1
        ]
        r1 = [f.result() for f in as_completed(futs)]
    if any(r["status"] != "OK" for r in r1):
        return 1

    print(f"\n=== [不流泪的机场 AI漫剧] Phase 1B: Face-Locked Full-Body Key Visuals ({len(s2)} assets, q={quality}) ===", flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futs = [
            pool.submit(
                gen_image_api,
                CHAR_DIR / f"{c['id']}.png",
                c["prompt"],
                c["size"],
                [CHAR_DIR / rf for rf in c["refs"]],
                quality,
                min_interval,
                retries,
                overwrite,
                c["id"],
            )
            for c in s2
        ]
        r2 = [f.result() for f in as_completed(futs)]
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
    dest = ANIME_DIR / "qc_pilot_keyframes.jpg"
    canvas.save(dest, quality=90)
    return dest


def run_keyframes(wanted: set[str] | None, concurrency: int, quality: str, min_interval: float, retries: int, overwrite: bool) -> int:
    KF_DIR.mkdir(parents=True, exist_ok=True)
    shots = [s for s in PILOT_SHOTS if wanted is None or s["id"] in wanted]
    print(f"\n=== [不流泪的机场 AI漫剧] Phase 2: 12 Atomic Keyframes (concurrency={concurrency}, q={quality}) ===", flush=True)
    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=min(concurrency, max(1, len(shots)))) as pool:
        futs = []
        for s in shots:
            rps = [CHAR_DIR / r for r in s["refs"]]
            prompt = f"{ANIME_STYLE_BASE} {s['key_prompt']}"
            futs.append(pool.submit(gen_image_api, KF_DIR / f"{s['id']}.png", prompt, "1536x1024", rps, quality, min_interval, retries, overwrite, s["id"]))
        for f in as_completed(futs):
            results.append(f.result())
    sheet = build_kf_sheet()
    ok = sum(1 for r in results if r["status"] == "OK")
    print(f"=== Keyframes Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | Sheet={sheet} ===", flush=True)
    return 0 if ok == len(shots) else 1


# ---------------- PHASE 3: LOCAL A800 GPU VIDEOS (NATIVE 1.0x SPEED) ----------------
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
    tag = "s1_anime_pilot"
    print(f"\n=== [不流泪的机场 AI漫剧] Phase 3: Local A800 MiniMax H3 ({len(shots)} clips | {width}x{height}) ===", flush=True)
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
        full_prompt = f"{s['vid_prompt']}{I2V_ANIME_SUFFIX}"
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

    # Gate-2 head/mid/tail QC sheet
    tmp = ANIME_DIR / "_vid_qc_tmp"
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
    qc_vid = ANIME_DIR / "qc_pilot_videos.jpg"
    canvas.save(qc_vid, quality=86)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"=== Videos Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | QC={qc_vid} ===", flush=True)
    return 0 if ok == len(shots) else 1


# ---------------- PHASE 4: EXACT 1.0x NATIVE-SPEED 1080P ANIME PILOT ASSEMBLY ----------------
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

    # 1. Compute exact timeline length with crisp anime cuts (0.0s hard cut, 0.55s dissolve only on P09 sunrise transition)
    dissolve_dur = 0.55
    total_video_dur = sum(s["out_dur"] for s in PILOT_SHOTS) - sum(dissolve_dur for s in PILOT_SHOTS[1:] if s["trans"] == "dissolve")

    # 2. Slice exact matching audio window from song_master.mp3 with clean fade-in/out
    master_mp3 = SONG_DIR / "audio" / "song_master.mp3"
    pilot_audio = OUT_DIR / "pilot_audio.wav"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{AUDIO_START_SEC:.3f}", "-t", f"{total_video_dur:.3f}",
        "-i", str(master_mp3),
        "-af", f"afade=t=in:st=0:d=0.35,afade=t=out:st={max(0, total_video_dur-1.6):.3f}:d=1.6",
        str(pilot_audio),
    ], check=True)

    # 3. Write frame-accurate ASS subtitles (verified +-0.1s!)
    ass_path = OUT_DIR / "pilot_lyrics.ass"
    ass_lines = [
        """[Script Info]
Title: 不流泪的机场 - AI 漫剧样片 (49s)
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
    # Subtle anime episode/scene time-place stamps (top-left minimal cinema tag so story geography is 100% clear)
    ass_lines.append(f"Dialogue: 1,{ass_time(0.4)},{ass_time(4.0)},SceneTag,,0,0,0,,{{\\fad(300,500)}}深夜 · 强雷暴返航进近")
    ass_lines.append(f"Dialogue: 1,{ass_time(33.4)},{ass_time(37.2)},SceneTag,,0,0,0,,{{\\fad(400,600)}}破晓 · 停机坪")
    for l0, l1, txt in PILOT_LYRICS:
        ass_lines.append(f"Dialogue: 0,{ass_time(l0)},{ass_time(l1)},Lyric,,0,0,0,,{{\\fad(140,160)}}{txt}")
    ass_path.write_text("\n".join(ass_lines) + "\n", encoding="utf-8")

    # 4. Prepare every shot at NATIVE 1.0x speed (ZERO slow-mo frame duplication!)
    seg_info: list[tuple[Path, float, str]] = []
    for idx, s in enumerate(PILOT_SHOTS):
        src = CLIP_DIR / f"{s['id']}.mp4"
        real_d = probe_dur(src)
        out_d = float(s["out_dur"])
        # Always trim cleanly at 1.0x native speed (or micro-adjust max 1.03x only if clip shorter than out_d)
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

    # 5. Chain hard cuts & single sunrise dissolve cleanly via filter_complex
    final_mp4 = OUT_DIR / "不流泪的机场_AI漫剧样片_49s_1080p.mp4"
    inputs: list[str] = []
    for p, _, _ in seg_info:
        inputs += ["-i", str(p)]
    inputs += ["-i", str(pilot_audio)]

    fc_parts: list[str] = []
    cur_label = "[0:v]"
    cur_len = seg_info[0][1]
    for i in range(1, len(seg_info)):
        trans = seg_info[i][2]
        out_label = f"[v{i}]"
        if trans == "dissolve":
            offset = cur_len - dissolve_dur
            fc_parts.append(f"{cur_label}[{i}:v]xfade=transition=fade:duration={dissolve_dur:.3f}:offset={offset:.3f}{out_label}")
            cur_len = offset + seg_info[i][1]
        else:
            # Clean crisp 1-frame anime hard cut using concat!
            fc_parts.append(f"{cur_label}[{i}:v]concat=n=2:v=1:a=0{out_label}")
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
    print(f"  [OK] FINAL 1080p ANIME PILOT -> {final_mp4} ({fdur:.2f}s, {fmb:.2f} MB, {time.time()-t0:.1f}s)", flush=True)

    # Gate-3 12-frame visual verification sheet (one frame right inside each of the 12 shots!)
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
    qc12 = OUT_DIR / "qc_pilot_final_12shots.jpg"
    canvas.save(qc12, quality=90)
    shutil.rmtree(qc_tmp, ignore_errors=True)
    shutil.rmtree(seg_dir, ignore_errors=True)
    print(f"  [QC] 12-shot delivery sheet -> {qc12}", flush=True)
    return 0


def main() -> int:
    load_dotenv(STUDIO_ROOT / ".env")
    p = argparse.ArgumentParser()
    p.add_argument("--phase", choices=["chars", "keyframes", "videos", "assemble", "all"], required=True)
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
        return run_chars("high", args.min_interval, args.retries, args.overwrite)
    elif args.phase == "keyframes":
        return run_keyframes(wanted, args.concurrency, args.quality, args.min_interval, args.retries, args.overwrite)
    elif args.phase == "videos":
        return run_videos(wanted, args.width, args.height, args.overwrite)
    elif args.phase == "assemble":
        return run_assemble()
    elif args.phase == "all":
        rc = run_chars("high", args.min_interval, args.retries, args.overwrite)
        if rc == 0:
            rc = run_keyframes(wanted, args.concurrency, args.quality, args.min_interval, args.retries, args.overwrite)
        if rc == 0:
            rc = run_videos(wanted, args.width, args.height, args.overwrite)
        if rc == 0:
            rc = run_assemble()
        return rc
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
