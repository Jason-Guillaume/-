#!/usr/bin/env python3
"""
Regenerate upgraded 3D_SUQING_V2 (much prettier high-fashion healing autumn outfit)
and 3D_GUCHUAN_V2 (completely distinct mature face, exposed-forehead hairstyle,
sharper jawline, narrower calm eyes, taller broader silhouette — zero twin look with Lin Yu!).
"""
from __future__ import annotations

import base64
import io
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests
from PIL import Image

PROJECT_ROOT = Path("/Users/a1/Desktop/视频制作/挚友")
OUT_DIR = PROJECT_ROOT / "blender-3d" / "ref_3d_sheets"
LEDGER_PATH = PROJECT_ROOT / "assets" / "call_ledger.json"


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def prepare_ref(rp: Path) -> tuple[str, io.BytesIO, str]:
    im = Image.open(rp).convert("RGB")
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=90, optimize=True)
    buf.seek(0)
    return (rp.with_suffix(".jpg").name, buf, "image/jpeg")


def log_call(asset_id: str, elapsed: float, nbytes: int) -> int:
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    ledger["total_calls"] += 1
    ledger["history"].append({
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "id": asset_id,
        "model": os.environ["GPT_IMAGE_MODEL"],
        "size": "1024x1024",
        "quality": "medium",
        "bytes": nbytes,
        "elapsed_sec": round(elapsed, 2),
    })
    LEDGER_PATH.write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    return ledger["total_calls"]


def generate(asset_id: str, prompt: str, ref_path: Path | None = None) -> Path:
    base_url = os.environ["GPT_IMAGE_BASE_URL"].rstrip("/")
    api_key = os.environ["GPT_IMAGE_API_KEY"]
    model = os.environ["GPT_IMAGE_MODEL"]
    headers = {"Authorization": f"Bearer {api_key}"}
    out_path = OUT_DIR / f"{asset_id}.png"
    t0 = time.time()
    for attempt in range(4):
        if ref_path is None:
            resp = requests.post(
                f"{base_url}/images/generations",
                headers=headers,
                json={
                    "model": model,
                    "prompt": prompt,
                    "size": "1024x1024",
                    "quality": "medium",
                    "background": "opaque",
                    "output_format": "png",
                },
                timeout=300,
            )
        else:
            fname, buf, mime = prepare_ref(ref_path)
            resp = requests.post(
                f"{base_url}/images/edits",
                headers=headers,
                data={
                    "model": model,
                    "prompt": prompt,
                    "size": "1024x1024",
                    "quality": "medium",
                    "background": "opaque",
                    "output_format": "png",
                },
                files=[("image", (fname, buf, mime))],
                timeout=300,
            )
        if resp.status_code in (429, 502, 503, 504, 524) and attempt < 3:
            time.sleep(3 * (attempt + 1))
            continue
        if resp.status_code >= 400:
            raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:400]}")
        item = resp.json()["data"][0]
        img_bytes = (
            base64.b64decode(item["b64_json"])
            if item.get("b64_json")
            else requests.get(item["url"], timeout=120).content
        )
        out_path.write_bytes(img_bytes)
        used = log_call(asset_id, time.time() - t0, len(img_bytes))
        print(f"  OK {asset_id} -> {out_path} ({len(img_bytes)//1024} KB, {time.time()-t0:.1f}s) [budget {used}/100]", flush=True)
        return out_path
    raise RuntimeError(f"Failed {asset_id}")


PROMPT_SUQING_V2 = (
    "Match the exact high-end Pixar and Japanese-Korean 3D animated romance movie rendering quality, smooth matte PBR fabric shaders, "
    "shadowless neutral studio lighting, pure flat #FFFFFF white background, and strict symmetrical front-facing A-POSE "
    "(arms spread 40 degrees outward, open relaxed fingers, legs cleanly separated, ZERO held props, ZERO floor shadow, ZERO text) of the reference image. "
    "Redesign female lead Su Qing (24-year-old bright warm East Asian woman) with a MUCH PRETTIER, CHIC, ROMANTIC AUTUMN-WINTER DESIGNER OUTFIT: "
    "Soft warm chestnut wavy half-up hair secured with a delicate creamy satin ribbon bow and a tiny sparkling golden four-pointed star hairclip, "
    "radiant expressive warm amber-brown eyes, subtle delicate rose-gold tiny star pendant necklace and tiny silver star ear stud. "
    "OUTFIT: A gorgeous layered Korean-Japanese autumn romance ensemble — a soft ivory fine-ribbed cashmere mock-neck sweater tucked into a tailored "
    "high-waisted mocha-and-cream tartan pleated A-line midi skirt (knee-length, sleek crisp pleats) with a slender warm-caramel leather belt and tiny brass buckle, "
    "topped with a flattering cropped dusty-rose/oatmeal-camel wool capelet-collar jacket worn neatly open, sheer warm cocoa tights, and chic lace-up chestnut leather heeled ankle boots. "
    "Ultra-refined, stylish, photogenic heroine silhouette. Pure white background, NO bag, NO props, NO text."
)

# Deliberately do NOT pass 3D_LINYU as ref so Gu Chuan has 0% face/proportion bleed with Lin Yu!
PROMPT_GUCHUAN_V2 = (
    "Single full-body stylized 3D character render in high-end Pixar / Light Chaser 3D animated romance movie aesthetic, "
    "pure flat #FFFFFF white background, shadowless even neutral studio softbox lighting, strict front-facing symmetrical A-POSE "
    "(arms spread cleanly 40 degrees outward, legs straight and slightly apart, ZERO held props, ZERO floor shadow, ZERO text). "
    "Character: Gu Chuan, a MATURE, TALL, REFINED 28-YEAR-OLD EAST ASIAN GENTLEMAN — deliberately designed to look COMPLETELY DIFFERENT from a boyish round-faced youth: "
    "Taller slender-athletic 6.5-head stylized adult movie proportions (broader tailored shoulders, longer legs, sculpted defined angular jawline and higher straight nose bridge), "
    "slightly warmer sun-kissed healthy skin tone, COMPLETELY BARE EYES (STRICTLY NO GLASSES!), calm slightly narrower almond-shaped phoenix eyes with thick neat masculine straight eyebrows, "
    "and sleek, styled exposed-forehead 7/3 side-swept dark espresso-black short hair (neat comma-part showing forehead, NOT full curly bangs). "
    "Calm, composed, reassuring gentle half-smile. "
    "OUTFIT: Sharp minimalist dark-charcoal-navy double-breasted wool trench coat worn neatly tailored over a crisp pale-gray mock-neck knit sweater, "
    "subtle silver wristwatch peeking at left wrist, sleek dark espresso tailored wool trousers, and polished oxblood-brown leather Chelsea boots. "
    "Sophisticated, mature, trustworthy male lead vibe. Pure solid white background, NO umbrella, NO glasses, NO text."
)

if __name__ == "__main__":
    load_dotenv(PROJECT_ROOT / ".env")
    with ThreadPoolExecutor(max_workers=2) as pool:
        futs = [
            pool.submit(generate, "3D_SUQING_V2", PROMPT_SUQING_V2, OUT_DIR / "3D_SUQING.png"),
            pool.submit(generate, "3D_GUCHUAN_V2", PROMPT_GUCHUAN_V2, None),
        ]
        for fut in as_completed(futs):
            fut.result()
