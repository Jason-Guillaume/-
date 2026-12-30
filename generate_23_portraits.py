#!/usr/bin/env python3
"""
Two-stage concurrent batch generator for 23 Hyper-Realistic 3D Cinema Character Portraits
across 10 song projects in ai-mv-studio.

Backend: Mengma AI OpenAI-compatible Image API (https://mengmaai.pro/v1)
Model:   gpt-image-2.6-sunburst (latest & highest-fidelity detail + face-consistency model)
Stages:
  - Stage 1: 20 independent base character portraits via /v1/images/generations (concurrent)
  - Stage 2: 3 cross-stage face-locked variants via /v1/images/edits with ref_image (concurrent, after Stage 1)
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import requests
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
REPORT_PATH = ROOT / "portrait_generation_report.json"
REPORT_LOCK = threading.Lock()

STYLE_3D_REALISTIC_BASE = (
    "Hyper-realistic 3D CGI cinema character portrait, Unreal Engine 5 MetaHuman & Octane Render "
    "film-grade quality, true-to-life East Asian adult anatomical proportions (7.5-head realistic ratio, "
    "NOT Pixar/cartoon/anime/doll), photorealistic human skin subsurface scattering with fine natural pores, "
    "subtle peach fuzz, realistic iris reflections, individual hair strands with natural flyaways, "
    "physically based realistic fabric weave and natural garment drape, shot on 85mm cinema prime lens f/2.0, "
    "soft three-point studio key light with gentle rim light, clean neutral warm-gray seamless studio backdrop, "
    "sharp focus on eyes, 8k ultra-detailed CG film still."
)

FRAMING_SPEC = (
    "Medium close-up to chest-up character reference portrait (head and shoulders to mid-torso), "
    "facing camera at a natural slight 15-degree three-quarter angle with calm authentic gaze, "
    "neutral studio lighting so outfit colors and facial geometry stay 100% accurate for downstream video reference."
)

NEGATIVE_PROMPT = (
    "Pixar style, Disney 3D, cartoon, anime, chibi, big head, oversized eyes, plastic skin, wax figure, "
    "over-smoothed airbrushed face, uncanny valley, internet celebrity V-shape chin, heavy makeup, "
    "tight skinny pants, clothing clipping, distorted hands, extra fingers, text, letters, logos, "
    "watermark, subtitles, busy background, dramatic rain or outdoor weather, looking away completely, "
    "low-cut neckline, revealing cleavage, plunging collar"
)

STAGE1_TASKS: list[dict[str, Any]] = [
    {
        "num": "01",
        "stage": 1,
        "song": "不流泪的机场",
        "char_id": "@CHAR_YELAN",
        "label": "叶澜 · 女主",
        "output_path": "不流泪的机场/assets/01_refs/CAST_CHAR_YELAN_3D.png",
        "char_prompt": (
            "Ye Lan, a 26-year-old East Asian female air traffic controller, slender oval face, calm almond "
            "dark-brown eyes, neat low black ponytail with two soft stray strands by her ears, light natural "
            "skin with subtle under-eye tiredness. Wearing a structured dark navy stand-collar ATC uniform "
            "jacket over a crisp white collared shirt, tailored loose-fit charcoal gray straight trousers, "
            "matte black single-ear aviation headset with thin boom mic. No text or letters on uniform badges. "
            "Natural calm authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "02",
        "stage": 1,
        "song": "不流泪的机场",
        "char_id": "@CHAR_CHENYU",
        "label": "陈屿 · 男主",
        "output_path": "不流泪的机场/assets/01_refs/CAST_CHAR_CHENYU_3D.png",
        "char_prompt": (
            "Chen Yu, a 28-year-old East Asian male airline captain, defined jawline, neat textured short "
            "black hair, deep-set steady eyes showing subtle fatigue from long-haul flights. Wearing a crisp "
            "dark charcoal double-breasted pilot uniform overcoat with minimal pure gold horizontal geometric "
            "shoulder stripes (no letters or logos), white dress shirt, solid dark navy tie, loose-fit black "
            "straight dress trousers. Natural calm authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "03",
        "stage": 1,
        "song": "可以不是你",
        "char_id": "@CHAR_QIAONIAN_GRAY",
        "label": "乔念 23 岁失色期 · 女主",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_GRAY_3D.png",
        "char_prompt": (
            "Qiao Nian at 23, East Asian female painter, pale restrained oval face, downcast dark eyes, "
            "heavy straight long black hair falling past her chest. Wearing a muted cold-gray structured "
            "long coat over a plain black knit top and loose charcoal wide-leg trousers, bare clean hands "
            "with zero paint. Restrained, slightly weary quiet expression, zero smile, muted desaturated "
            "studio lighting."
        ),
    },
    {
        "num": "04",
        "stage": 1,
        "song": "可以不是你",
        "char_id": "@CHAR_FUMINGLANG",
        "label": "傅明朗 · 男主",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_FUMINGLANG_3D.png",
        "char_prompt": (
            "Fu Minglang, a 29-year-old East Asian male craft restorer, warm approachable features, softly "
            "tousled short dark hair, relaxed gentle smile. Wearing an oversized warm cream chunky-knit "
            "crewneck sweater with casually pushed-up sleeves, loose light khaki straight utility trousers. "
            "Natural calm authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "05",
        "stage": 1,
        "song": "解药",
        "char_id": "@CHAR_ZHOUYE",
        "label": "周野 · 男主",
        "output_path": "解药/assets/01_refs/CAST_CHAR_ZHOUYE_3D.png",
        "char_prompt": (
            "Zhou Ye, a 30-year-old East Asian male vintage mechanical watchmaker, lean sculpted jawline, "
            "quiet deep-set dark eyes, slightly textured retro short black hair. Wearing a structured dark "
            "charcoal mid-length vintage wool overcoat over a charcoal ribbed turtleneck sweater, loose dark "
            "wool straight trousers. Natural calm authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "06",
        "stage": 1,
        "song": "解药",
        "char_id": "@CHAR_TANGWEI_22",
        "label": "唐微 22 岁离别期 · 女主",
        "output_path": "解药/assets/01_refs/CAST_CHAR_TANGWEI_22_3D.png",
        "char_prompt": (
            "Tang Wei at 22, East Asian female, gentle oval face, soft bittersweet eyes, loose long "
            "dark-black hair. Wearing a muted pale-beige wool trench coat wrapped with a deep burgundy "
            "knitted scarf. Soft bittersweet restrained expression, youthful 22-year-old facial fullness."
        ),
    },
    {
        "num": "07",
        "stage": 1,
        "song": "如果有一天",
        "char_id": "@CHAR_WENNING",
        "label": "温宁 · 女主",
        "output_path": "如果有一天/assets/01_refs/CAST_CHAR_WENNING_3D.png",
        "char_prompt": (
            "Wen Ning, a 25-year-old East Asian female book editor, gentle delicate oval face, clear "
            "expressive almond eyes, natural warm dark-brown shoulder-length softly wavy hair. Wearing an "
            "unbuttoned flowing light oatmeal-beige mid-length trench coat over a warm caramel crewneck "
            "knit sweater, loose deep-khaki midi skirt, thin white wired earphones draped naturally. "
            "Natural calm authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "08",
        "stage": 1,
        "song": "如果有一天",
        "char_id": "@CHAR_CHENGAN",
        "label": "程安 · 男主",
        "output_path": "如果有一天/assets/01_refs/CAST_CHAR_CHENGAN_3D.png",
        "char_prompt": (
            "Cheng An, a 26-year-old East Asian male film photographer, clean slender facial features, "
            "softly tousled short black hair, restrained nostalgic dark eyes. Wearing a relaxed vintage "
            "deep navy cotton utility field jacket over an off-white cotton crewneck shirt, loose "
            "charcoal-gray straight casual trousers. A minimalist silver-and-black vintage 35mm film camera "
            "(zero logos or letters) hangs on a brown leather strap around his neck. Natural calm authentic "
            "expression, subtle cinematic presence."
        ),
    },
    {
        "num": "09",
        "stage": 1,
        "song": "相信爱",
        "char_id": "@CHAR_LUYUAN",
        "label": "陆远 · 男主",
        "output_path": "相信爱/assets/01_refs/CAST_CHAR_LUYUAN_3D.png",
        "char_prompt": (
            "Lu Yuan, a 27-year-old East Asian male coastal lighthouse weather observer, clean calm facial "
            "features, slightly wind-tousled natural short black hair, thoughtful quiet eyes holding gentle "
            "melancholy. Wearing an unbuttoned relaxed deep ocean-navy hooded waterproof parka over a warm "
            "light-oatmeal chunky knit turtleneck sweater, loose dark-charcoal straight utility trousers. "
            "Natural calm authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "10",
        "stage": 1,
        "song": "相信爱",
        "char_id": "@CHAR_SHENHE",
        "label": "沈禾 · 女主",
        "output_path": "相信爱/assets/01_refs/CAST_CHAR_SHENHE_3D.png",
        "char_prompt": (
            "Shen He, a 25-year-old East Asian female coastal watercolor artist, bright expressive oval face, "
            "lively clear dark eyes, breeze-swept shoulder-length wavy deep chestnut-brown hair. Wearing a "
            "cheerful relaxed butter-yellow hooded waterproof rain jacket over a crisp white knit sweater, "
            "loose light-wash straight blue jeans, carrying a compact natural wooden plein-air paint box "
            "strap over her shoulder. Natural calm authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "11",
        "stage": 1,
        "song": "我信有天",
        "char_id": "@CHAR_HEZHE",
        "label": "何哲 · 主角 A",
        "output_path": "我信有天/assets/01_refs/CAST_CHAR_HEZHE_3D.png",
        "char_prompt": (
            "He Zhe, a 23-year-old East Asian male indie band guitarist, lean angular youthful features, "
            "slightly messy Hong Kong style short wolf-cut black hair, fierce determined eyes, white athletic "
            "tape wrapped around his right index and middle fingers. Wearing a relaxed washed charcoal-black "
            "workwear jacket over a plain heavy white drop-shoulder T-shirt, loose dark olive-green cargo "
            "straight trousers, guitar strap across shoulder (zero letters or brand logos). Natural determined "
            "authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "12",
        "stage": 1,
        "song": "我信有天",
        "char_id": "@CHAR_LUOXIAO",
        "label": "罗骁 · 主角 B",
        "output_path": "我信有天/assets/01_refs/CAST_CHAR_LUOXIAO_3D.png",
        "char_prompt": (
            "Luo Xiao, a 24-year-old East Asian male drummer, strong friendly jawline, crisp buzz-cut short "
            "black hair, energetic resilient gaze. Wearing an oversized retro deep burgundy-and-navy varsity "
            "jacket (zero letters or patches) over a black hoodie, loose washed gray wide-leg denim jeans. "
            "Natural confident authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "13",
        "stage": 1,
        "song": "如果你还爱我",
        "char_id": "@CHAR_JIANGCHENG",
        "label": "江澄 · 男主",
        "output_path": "如果你还爱我/assets/01_refs/CAST_CHAR_JIANGCHENG_3D.png",
        "char_prompt": (
            "Jiang Cheng, a 28-year-old East Asian male lighting designer, slender composed facial structure, "
            "soft slightly textured short dark-black hair, gentle dark eyes marked by quiet restraint and "
            "fatigue. Wearing a tailored relaxed mid-length muted oatmeal-gray double-faced wool overcoat "
            "over a dark charcoal fine-knit crewneck sweater, loose dark charcoal wool straight trousers. "
            "Gentle, quietly melancholic composed expression, zero smile."
        ),
    },
    {
        "num": "14",
        "stage": 1,
        "song": "如果你还爱我",
        "char_id": "@CHAR_MENGZHI",
        "label": "孟致 · 女主",
        "output_path": "如果你还爱我/assets/01_refs/CAST_CHAR_MENGZHI_3D.png",
        "char_prompt": (
            "Meng Zhi, a 27-year-old East Asian female corporate lawyer, cool sharp slender features, sleek "
            "straight shoulder-length black hair, emotionally drained distant gaze. Wearing a structured "
            "muted mist-gray long wool blazer overcoat over a plain white blouse and loose dark-gray "
            "straight trousers. Cool, composed, subtly distant expression, zero smile."
        ),
    },
    {
        "num": "15",
        "stage": 1,
        "song": "童话",
        "char_id": "@CHAR_XIEXING",
        "label": "谢星 · 男主",
        "output_path": "童话/assets/01_refs/CAST_CHAR_XIEXING_3D.png",
        "char_prompt": (
            "Xie Xing, a 25-year-old East Asian male lighting installation artist, earnest warm facial "
            "features, soft slightly tousled warm dark-brown short hair, gentle focused eyes. Wearing a "
            "cozy oversized light-camel chunky-knit crewneck sweater layered under an unbuttoned relaxed "
            "off-white canvas work jacket, loose dark-brown corduroy straight trousers. Natural warm "
            "authentic expression, subtle cinematic presence."
        ),
    },
    {
        "num": "16",
        "stage": 1,
        "song": "童话",
        "char_id": "@CHAR_BAISHURAN_REHAB",
        "label": "白舒然康复期 · 女主",
        "output_path": "童话/assets/01_refs/CAST_CHAR_BAISHURAN_REHAB_3D.png",
        "char_prompt": (
            "Bai Shuran, a 24-year-old East Asian female picture-book illustrator, delicate pale oval face, "
            "large expressive dark eyes shadowed by exhaustion, chest-length softly wavy dark-brown hair. "
            "Wearing a soft oversized light-oatmeal cotton home cardigan over plain off-white lounge top, "
            "a minimalist plain blank white hospital wristband on her left wrist (zero text). Delicate, "
            "slightly pale and tired expression."
        ),
    },
    {
        "num": "17",
        "stage": 1,
        "song": "第一次",
        "char_id": "@CHAR_SONGCHE",
        "label": "宋澈 · 男主",
        "output_path": "第一次/assets/01_refs/CAST_CHAR_SONGCHE_3D.png",
        "char_prompt": (
            "Song Che, a 21-year-old East Asian male college student, bright clean youthful face, soft neat "
            "short black hair, shy earnest dark eyes, faint blush at the tips of his ears. Wearing an "
            "unbuttoned relaxed pale sky-blue cotton button-up shirt with rolled sleeves over a crisp plain "
            "white crew-neck T-shirt, loose off-white straight chino trousers. Natural shy authentic "
            "expression, subtle cinematic presence."
        ),
    },
    {
        "num": "18",
        "stage": 1,
        "song": "第一次",
        "char_id": "@CHAR_LITONG",
        "label": "黎桐 · 女主",
        "output_path": "第一次/assets/01_refs/CAST_CHAR_LITONG_3D.png",
        "char_prompt": (
            "Li Tong, a 20-year-old East Asian female college student, lively luminous face, sparkling "
            "smiling eyes, bouncy high dark-brown ponytail tied with a plain butter-yellow fabric ribbon, "
            "distinctive deep charming dimples on both cheeks whenever she smiles. Wearing a breezy "
            "cream-white cotton midi dress with subtle pale-yellow floral pattern under a lightweight short "
            "white knit cardigan. Showing a warm, natural gentle smile that clearly reveals her distinctive "
            "deep dimples on both cheeks."
        ),
    },
    {
        "num": "19",
        "stage": 1,
        "song": "雨天",
        "char_id": "@CHAR_XUZHIXIA",
        "label": "许知夏 · 女主",
        "output_path": "雨天/assets/01_refs/CAST_CHAR_XUZHIXIA_3D.png",
        "char_prompt": (
            "Xu Zhixia, a 25-year-old East Asian woman, delicate slender oval face, expressive almond eyes "
            "carrying quiet vulnerability and restraint, shoulder-length straight dark-black hair, natural "
            "pale skin. Wearing a relaxed mid-length mist-gray waterproof trench coat over an off-white "
            "crewneck knit sweater, loose charcoal-gray straight trousers. Quiet vulnerable restrained "
            "expression, zero smile."
        ),
    },
    {
        "num": "20",
        "stage": 1,
        "song": "雨天",
        "char_id": "@CHAR_LIANGYAN",
        "label": "梁言 · 男主",
        "output_path": "雨天/assets/01_refs/CAST_CHAR_LIANGYAN_3D.png",
        "char_prompt": (
            "Liang Yan, a 27-year-old East Asian man, clean neat short black hair, composed refined facial "
            "features, gentle yet politely distant eyes. Wearing a structured deep charcoal-black long "
            "waterproof trench coat over a light-gray turtleneck knit, loose black straight trousers. "
            "Natural composed restrained expression, zero smile."
        ),
    },
]

STAGE2_TASKS: list[dict[str, Any]] = [
    {
        "num": "21",
        "stage": 2,
        "song": "可以不是你",
        "char_id": "@CHAR_QIAONIAN_COLOR",
        "label": "乔念 28 岁焕彩期",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_COLOR_3D.png",
        "ref_image": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_GRAY_3D.png",
        "char_prompt": (
            "Qiao Nian at 28, same East Asian female face as reference now warm and luminous, breezy "
            "shoulder-length layered dark-brown-black short hair, clear confident eyes. Wearing a relaxed "
            "loose white linen shirt with rolled sleeves under a natural beige canvas painter's apron "
            "splattered organically with cobalt blue, ochre yellow, and vermilion oil paint streaks, loose "
            "light-wash straight blue jeans. Warm, confident, luminous relaxed expression with subtle "
            "natural smile, clean bright studio key light."
        ),
    },
    {
        "num": "22",
        "stage": 2,
        "song": "解药",
        "char_id": "@CHAR_TANGWEI_32",
        "label": "唐微 32 岁跨年重逢期",
        "output_path": "解药/assets/01_refs/CAST_CHAR_TANGWEI_32_3D.png",
        "ref_image": "解药/assets/01_refs/CAST_CHAR_TANGWEI_22_3D.png",
        "char_prompt": (
            "Tang Wei at 32, same gentle East Asian female face as reference now mature, peaceful and "
            "radiant, dark hair gathered neatly into a soft low bun. Wearing a warm creamy-camel cashmere "
            "overcoat with a soft ivory scarf. Peaceful, mature, radiant 32-year-old expression with gentle "
            "warmth."
        ),
    },
    {
        "num": "23",
        "stage": 2,
        "song": "童话",
        "char_id": "@CHAR_BAISHURAN_OUT",
        "label": "白舒然康复后星光期",
        "output_path": "童话/assets/01_refs/CAST_CHAR_BAISHURAN_OUT_3D.png",
        "ref_image": "童话/assets/01_refs/CAST_CHAR_BAISHURAN_REHAB_3D.png",
        "char_prompt": (
            "Bai Shuran, same East Asian female face as reference now healthier and luminous, hospital "
            "wristband completely removed. Wearing a cozy cream-white long knit cardigan over a soft "
            "mist-blue cotton midi dress, wrapped warmly in a large warm-apricot woven shawl scarf. "
            "Healthy, luminous gentle expression, left wrist completely bare without wristband."
        ),
    },
]

ALL_TASKS = STAGE1_TASKS + STAGE2_TASKS


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def build_prompt(task: dict[str, Any]) -> str:
    if task.get("ref_image"):
        lock_clause = (
            "STRICT IDENTITY LOCK: Keep the exact same East Asian woman's facial bone structure, eye shape, "
            "nose bridge, lips, and proportions from the reference portrait image; ONLY update her hairstyle, "
            "age expression, lighting warmth, and outfit as specified."
        )
        return (
            f"{STYLE_3D_REALISTIC_BASE} {FRAMING_SPEC} {lock_clause} "
            f"{task['char_prompt']} Strictly avoid: {NEGATIVE_PROMPT}."
        )
    return (
        f"{STYLE_3D_REALISTIC_BASE} {FRAMING_SPEC} "
        f"{task['char_prompt']} Strictly avoid: {NEGATIVE_PROMPT}."
    )


def extract_image_bytes(resp_json: dict[str, Any], timeout: int = 120) -> bytes:
    data = resp_json.get("data")
    if not data or not isinstance(data, list):
        raise RuntimeError(f"Unexpected API response (missing data): {str(resp_json)[:400]}")
    item = data[0]
    if item.get("b64_json"):
        return base64.b64decode(item["b64_json"])
    if item.get("url"):
        r = requests.get(item["url"], timeout=timeout)
        r.raise_for_status()
        return r.content
    raise RuntimeError(f"API response missing b64_json and url: {str(item)[:400]}")


def prepare_ref_upload(ref_path: Path, max_edge: int = 1280) -> tuple[str, io.BytesIO, str]:
    im = Image.open(ref_path).convert("RGB")
    w, h = im.size
    if max(w, h) > max_edge:
        scale = max_edge / max(w, h)
        im = im.resize((int(w * scale), int(h * scale)), getattr(Image, "Resampling", Image).LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=92, optimize=True)
    buf.seek(0)
    return (ref_path.with_suffix(".jpg").name, buf, "image/jpeg")


def ensure_valid_png(raw_bytes: bytes) -> tuple[bytes, int, int]:
    if not raw_bytes or len(raw_bytes) < 1024:
        raise RuntimeError(f"Returned image bytes empty or too small ({len(raw_bytes)} bytes)")
    im = Image.open(io.BytesIO(raw_bytes))
    im.load()
    w, h = im.size
    if w < 256 or h < 256:
        raise RuntimeError(f"Returned image resolution suspiciously small: {w}x{h}")
    if im.format == "PNG":
        return raw_bytes, w, h
    out = io.BytesIO()
    im.save(out, format="PNG", optimize=True)
    return out.getvalue(), w, h


def generate_one(
    task: dict[str, Any],
    base_url: str,
    api_key: str,
    model: str,
    size: str,
    quality: str,
    retries: int,
    overwrite: bool,
    timeout: int = 240,
) -> dict[str, Any]:
    out_path = ROOT / task["output_path"]
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if out_path.exists() and not overwrite and out_path.stat().st_size > 10240:
        im = Image.open(out_path)
        w, h = im.size
        return {
            "num": task["num"],
            "stage": task["stage"],
            "song": task["song"],
            "char_id": task["char_id"],
            "output_path": task["output_path"],
            "status": "OK",
            "skipped": True,
            "elapsed_sec": 0.0,
            "size_px": f"{w}x{h}",
            "size_kb": round(out_path.stat().st_size / 1024, 1),
            "attempts": 0,
            "quality": "cached",
            "error": "",
        }

    headers = {"Authorization": f"Bearer {api_key}"}
    prompt = build_prompt(task)
    ref_rel = task.get("ref_image")
    cur_quality = quality
    t0 = time.time()
    last_err = ""

    for attempt in range(1, retries + 2):
        try:
            if ref_rel:
                ref_path = ROOT / ref_rel
                if not ref_path.exists() or ref_path.stat().st_size < 1024:
                    raise FileNotFoundError(f"Missing prerequisite reference image: {ref_path}")
                url = f"{base_url.rstrip('/')}/images/edits"
                fname, buf, mime = prepare_ref_upload(ref_path)
                data_fields = {
                    "model": model,
                    "prompt": prompt,
                    "size": size,
                    "quality": cur_quality,
                    "background": "opaque",
                    "output_format": "png",
                }
                resp = requests.post(
                    url,
                    headers=headers,
                    data=data_fields,
                    files=[("image", (fname, buf, mime))],
                    timeout=timeout,
                )
            else:
                url = f"{base_url.rstrip('/')}/images/generations"
                payload = {
                    "model": model,
                    "prompt": prompt,
                    "size": size,
                    "quality": cur_quality,
                    "background": "opaque",
                    "output_format": "png",
                }
                resp = requests.post(url, headers=headers, json=payload, timeout=timeout)

            if resp.status_code in (429, 500, 502, 503, 504, 520, 522, 524) and attempt <= retries:
                if resp.status_code == 524 and cur_quality == "high":
                    cur_quality = "medium"
                wait_s = 4 * attempt
                print(
                    f"  [WARN] #{task['num']} {task['char_id']} HTTP {resp.status_code} "
                    f"(attempt {attempt}/{retries+1}), retry in {wait_s}s with quality={cur_quality}...",
                    flush=True,
                )
                time.sleep(wait_s)
                continue

            if resp.status_code >= 400:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:350]}")

            raw_bytes = extract_image_bytes(resp.json(), timeout=120)
            png_bytes, w, h = ensure_valid_png(raw_bytes)
            out_path.write_bytes(png_bytes)
            elapsed = round(time.time() - t0, 2)
            size_kb = round(len(png_bytes) / 1024, 1)
            print(
                f"  [OK]   #{task['num']} {task['song']} {task['char_id']} -> {task['output_path']} "
                f"({w}x{h}, {size_kb} KB, {elapsed}s, q={cur_quality}, try={attempt})",
                flush=True,
            )
            return {
                "num": task["num"],
                "stage": task["stage"],
                "song": task["song"],
                "char_id": task["char_id"],
                "output_path": task["output_path"],
                "status": "OK",
                "skipped": False,
                "elapsed_sec": elapsed,
                "size_px": f"{w}x{h}",
                "size_kb": size_kb,
                "attempts": attempt,
                "quality": cur_quality,
                "error": "",
            }
        except Exception as exc:
            last_err = str(exc)
            if attempt <= retries:
                wait_s = 4 * attempt
                print(
                    f"  [WARN] #{task['num']} {task['char_id']} error: {last_err[:160]} "
                    f"(attempt {attempt}/{retries+1}), retry in {wait_s}s...",
                    flush=True,
                )
                time.sleep(wait_s)
            else:
                break

    elapsed = round(time.time() - t0, 2)
    print(f"  [FAIL] #{task['num']} {task['char_id']} ({elapsed}s): {last_err}", flush=True)
    return {
        "num": task["num"],
        "stage": task["stage"],
        "song": task["song"],
        "char_id": task["char_id"],
        "output_path": task["output_path"],
        "status": "FAIL",
        "skipped": False,
        "elapsed_sec": elapsed,
        "size_px": "-",
        "size_kb": 0.0,
        "attempts": retries + 1,
        "quality": cur_quality,
        "error": last_err,
    }


def make_contact_sheets(out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []

    def render_grid(items: list[tuple[str, Path]], cols: int, filename: str) -> Path | None:
        existing = [(lbl, p) for lbl, p in items if p.exists() and p.stat().st_size > 1024]
        if not existing:
            return None
        cell_w, cell_h, hdr_h, pad = 340, 510, 36, 14
        rows = (len(existing) + cols - 1) // cols
        W = cols * cell_w + (cols + 1) * pad
        H = rows * (cell_h + hdr_h) + (rows + 1) * pad
        canvas = Image.new("RGB", (W, H), (24, 24, 28))
        draw = ImageDraw.Draw(canvas)
        for idx, (lbl, path) in enumerate(existing):
            r, c = divmod(idx, cols)
            x = pad + c * (cell_w + pad)
            y = pad + r * (cell_h + hdr_h + pad)
            draw.rectangle([x, y, x + cell_w, y + hdr_h], fill=(42, 44, 52))
            draw.text((x + 8, y + 10), lbl, fill=(240, 240, 240))
            im = Image.open(path).convert("RGB").resize((cell_w, cell_h), getattr(Image, "Resampling", Image).LANCZOS)
            canvas.paste(im, (x, y + hdr_h))
        dest = out_dir / filename
        canvas.save(dest, format="JPEG", quality=88)
        return dest

    s1_a = [(f"#{t['num']} {t['char_id']}", ROOT / t["output_path"]) for t in STAGE1_TASKS[:10]]
    s1_b = [(f"#{t['num']} {t['char_id']}", ROOT / t["output_path"]) for t in STAGE1_TASKS[10:]]
    s2_pairs: list[tuple[str, Path]] = []
    for t in STAGE2_TASKS:
        s2_pairs.append((f"REF {Path(t['ref_image']).stem}", ROOT / t["ref_image"]))
        s2_pairs.append((f"#{t['num']} {t['char_id']}", ROOT / t["output_path"]))

    for items, cols, fname in [
        (s1_a, 5, "qc_stage1_01_10.jpg"),
        (s1_b, 5, "qc_stage1_11_20.jpg"),
        (s2_pairs, 2, "qc_stage2_facelock.jpg"),
    ]:
        p = render_grid(items, cols, fname)
        if p:
            saved.append(p)
    return saved


def save_report(results: dict[str, dict[str, Any]], model: str, size: str) -> None:
    with REPORT_LOCK:
        ordered = [results[t["num"]] for t in ALL_TASKS if t["num"] in results]
        REPORT_PATH.write_text(
            json.dumps(
                {
                    "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "model": model,
                    "size": size,
                    "total": len(ordered),
                    "ok": sum(1 for r in ordered if r["status"] == "OK"),
                    "fail": sum(1 for r in ordered if r["status"] != "OK"),
                    "results": ordered,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )


def main() -> int:
    load_dotenv(ROOT / ".env")
    parser = argparse.ArgumentParser(description="Batch generate 23 3D cinema character portraits.")
    parser.add_argument("--stage", choices=["1", "2", "all"], default="all")
    parser.add_argument("--nums", default="", help="Comma-separated task numbers e.g. 01,02")
    parser.add_argument("--concurrency", type=int, default=5, help="Stage 1 concurrent workers (default 5)")
    parser.add_argument("--stage2-concurrency", type=int, default=3, help="Stage 2 concurrent workers (default 3)")
    parser.add_argument("--model", default=os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst"))
    parser.add_argument("--base-url", default=os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1"))
    parser.add_argument("--size", default="1024x1536")
    parser.add_argument("--quality", default="high", choices=["low", "medium", "high"])
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--qc-dir", default="/root/.gemini/antigravity/brain/b506c8eb-6e9f-4f4b-918b-666cf3198821/scratch/qc")
    args = parser.parse_args()

    api_key = os.environ.get("GPT_IMAGE_API_KEY", "").strip()
    if not api_key:
        print("ERROR: GPT_IMAGE_API_KEY is missing in environment / .env", file=sys.stderr)
        return 1

    # Load existing report if present so partial runs merge cleanly
    results: dict[str, dict[str, Any]] = {}
    if REPORT_PATH.exists():
        try:
            prev = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
            for r in prev.get("results", []):
                results[r["num"]] = r
        except Exception:
            pass

    wanted_nums = {x.strip().zfill(2) for x in args.nums.split(",") if x.strip()} if args.nums else None

    def select(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if wanted_nums is None:
            return tasks
        return [t for t in tasks if t["num"] in wanted_nums]

    print(
        f"=== 23-Portrait Batch Generator | model={args.model} | size={args.size} | "
        f"quality={args.quality} | retries={args.retries} ===",
        flush=True,
    )

    t_all = time.time()

    if args.stage in ("1", "all"):
        s1_list = select(STAGE1_TASKS)
        if s1_list:
            print(f"\n--- Stage 1: {len(s1_list)} base portraits (concurrency={args.concurrency}) ---", flush=True)
            with ThreadPoolExecutor(max_workers=min(args.concurrency, len(s1_list))) as pool:
                futs = {
                    pool.submit(
                        generate_one,
                        t,
                        args.base_url,
                        api_key,
                        args.model,
                        args.size,
                        args.quality,
                        args.retries,
                        args.overwrite,
                    ): t["num"]
                    for t in s1_list
                }
                for fut in as_completed(futs):
                    res = fut.result()
                    results[res["num"]] = res
                    save_report(results, args.model, args.size)

    if args.stage in ("2", "all"):
        s2_list = select(STAGE2_TASKS)
        if s2_list:
            print(
                f"\n--- Stage 2: {len(s2_list)} face-locked variants (concurrency={args.stage2_concurrency}) ---",
                flush=True,
            )
            with ThreadPoolExecutor(max_workers=min(args.stage2_concurrency, len(s2_list))) as pool:
                futs = {
                    pool.submit(
                        generate_one,
                        t,
                        args.base_url,
                        api_key,
                        args.model,
                        args.size,
                        args.quality,
                        args.retries,
                        args.overwrite,
                    ): t["num"]
                    for t in s2_list
                }
                for fut in as_completed(futs):
                    res = fut.result()
                    results[res["num"]] = res
                    save_report(results, args.model, args.size)

    sheets = make_contact_sheets(Path(args.qc_dir))
    total_elapsed = round(time.time() - t_all, 1)

    print(f"\n=== Completed in {total_elapsed}s | Summary ===", flush=True)
    ok_cnt = 0
    fail_cnt = 0
    for t in ALL_TASKS:
        if t["num"] not in results:
            continue
        r = results[t["num"]]
        if r["status"] == "OK":
            ok_cnt += 1
        else:
            fail_cnt += 1
        print(
            f"  #{r['num']} | S{r['stage']} | {r['status']:4s} | {r['elapsed_sec']:6.1f}s | "
            f"{r['size_px']:9s} | {r['size_kb']:6.1f} KB | {r['output_path']}",
            flush=True,
        )
    print(f"OK={ok_cnt}, FAIL={fail_cnt}", flush=True)
    if sheets:
        print("QC Contact Sheets:", ", ".join(str(p) for p in sheets), flush=True)
    return 0 if fail_cnt == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
