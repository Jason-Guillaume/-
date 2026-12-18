#!/usr/bin/env python3
"""
Generate 3 single-character Pixar/Blind-Box 3D A-Pose modeling images optimized
for Hunyuan3D / Tripo3D / Meshy 3D reconstruction + Mixamo auto-rigging.
Saves to blender-3d/ref_3d_sheets/ and logs calls into assets/call_ledger.json.
"""
from __future__ import annotations

import base64
import io
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests
from PIL import Image

PROJECT_ROOT = Path("/Users/a1/Desktop/视频制作/挚友")
OUT_DIR = PROJECT_ROOT / "blender-3d" / "ref_3d_sheets"
OUT_DIR.mkdir(parents=True, exist_ok=True)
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


def prepare_ref_upload(rp: Path, max_edge: int = 1024) -> tuple[str, io.BytesIO, str]:
    im = Image.open(rp).convert("RGB")
    w, h = im.size
    if max(w, h) > max_edge:
        s = max_edge / max(w, h)
        im = im.resize((int(w * s), int(h * s)), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=90, optimize=True)
    buf.seek(0)
    return (rp.with_suffix(".jpg").name, buf, "image/jpeg")


def log_call(asset_id: str, elapsed: float, nbytes: int) -> int:
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8")) if LEDGER_PATH.exists() else {"total_calls": 0, "history": []}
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


def generate_one(asset_id: str, prompt: str, ref_path: Path | None = None) -> Path:
    base_url = os.environ["GPT_IMAGE_BASE_URL"].rstrip("/")
    api_key = os.environ["GPT_IMAGE_API_KEY"]
    model = os.environ["GPT_IMAGE_MODEL"]
    headers = {"Authorization": f"Bearer {api_key}"}

    out_path = OUT_DIR / f"{asset_id}.png"
    t0 = time.time()
    for attempt in range(4):
        try:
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
                fname, buf, mime = prepare_ref_upload(ref_path)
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
                print(f"  WARN {asset_id} HTTP {resp.status_code}, retrying...", flush=True)
                time.sleep(3 * (attempt + 1))
                continue
            if resp.status_code >= 400:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:400]}")
            item = resp.json()["data"][0]
            if item.get("b64_json"):
                img_bytes = base64.b64decode(item["b64_json"])
            else:
                r2 = requests.get(item["url"], timeout=120)
                r2.raise_for_status()
                img_bytes = r2.content
            out_path.write_bytes(img_bytes)
            used = log_call(asset_id, time.time() - t0, len(img_bytes))
            print(f"  OK {asset_id} -> {out_path} ({len(img_bytes)//1024} KB, {time.time()-t0:.1f}s) [budget {used}/100]", flush=True)
            return out_path
        except requests.RequestException as exc:
            if attempt < 3:
                time.sleep(3 * (attempt + 1))
                continue
            raise exc
    raise RuntimeError(f"Failed {asset_id}")


COMMON_3D_RULES = (
    "Single full-body stylized 3D character render designed specifically for 3D mesh reconstruction and auto-rigging, "
    "Pixar and Pop Mart healing designer-toy 3D aesthetic, appealing 3-head-tall stylized proportions, "
    "front-facing symmetrical orthographic-like camera view, standing upright in a clean standard A-POSE: "
    "arms relaxed and spread cleanly outward at 40 degrees away from torso, open palms facing gently downward with clear fingers, "
    "legs straight and slightly apart with clear gap between legs and feet planted flat. "
    "Soft smooth matte vinyl-clay & fine woven fabric PBR textures, expressive warm 3D anime-Pixar eyes with soft subtle cornea catchlights, "
    "even neutral studio softbox lighting with ZERO harsh shadows and ZERO floor shadow, centered with generous clean margin on a pure solid flat white (#FFFFFF) background. "
    "STRICT RULES: NO held props, NO umbrellas, NO loose hanging bags or long straps, NO pedestal/stand, NO multiple views, NO text or letters."
)

PROMPT_LINYU = (
    f"{COMMON_3D_RULES} "
    "Character: Lin Yu, a gentle, refined 24-year-old East Asian young man. "
    "Sculpted fluffy wavy dark-brown short hair with soft wispy bangs, wearing delicate thin round silver wire-rimmed eyeglasses, "
    "warm restrained soft smile. Wearing a cozy warm beige (#EFE2CB) chunky-knit open cardigan over a crisp white crew-neck cotton tee, "
    "neatly tailored muted slate-blue straight trousers, and clean off-white minimalist sneakers."
)

PROMPT_SUQING = (
    "Match the EXACT Pixar/Pop Mart 3D rendering style, 3-head-tall stylized proportions, vinyl-clay skin shader, "
    "woven fabric PBR texture, neutral shadowless studio lighting, pure solid #FFFFFF background, and strict front-facing A-POSE "
    "(arms spread 40 degrees outward, legs straight slightly apart, ZERO held props, ZERO bag straps, ZERO text) of the reference image, "
    "creating a NEW single full-body 3D character: Su Qing, a bright, warm 24-year-old East Asian young woman. "
    "Sculpted warm chestnut-brown shoulder-length wavy hair tied neatly in a soft low ponytail with cute wispy bangs, "
    "wearing a tiny delicate golden four-pointed star hairclip on her hair and a tiny silver star ear stud on her left ear, "
    "warm friendly smile with big expressive brown eyes. Wearing a neat butter-yellow (#FCE49B) ribbed knit sweater under a tailored "
    "warm caramel cropped trench jacket (unbuttoned cleanly), a neat cozy cream-plaid scarf tucked snugly around her neck (no loose dangling tails), "
    "clean cream-white straight casual trousers, and warm beige loafers. NO bag, NO props, NO floor shadow, NO text."
)

PROMPT_GUCHUAN = (
    "Match the EXACT Pixar/Pop Mart 3D rendering style, 3-head-tall stylized proportions, vinyl-clay skin shader, "
    "woven fabric PBR texture, neutral shadowless studio lighting, pure solid #FFFFFF background, and strict front-facing A-POSE "
    "(arms spread 40 degrees outward, legs straight slightly apart, ZERO held props, ZERO text) of the reference image, "
    "creating a NEW single full-body 3D character: Gu Chuan, a mature, calm, gentlemanly 27-year-old East Asian man. "
    "CRITICAL DISTINCTION: He wears NO GLASSES AT ALL (completely bare warm gentle dark-brown eyes, NEVER eyeglasses), "
    "sculpted neat sleek side-parted dark charcoal-black short hair (straight and tidy, NOT fluffy curly), calm warm subtle smile. "
    "Wearing a clean tailored deep-navy (#2C3E55) mid-length wool coat buttoned neatly over a white collared shirt, a tidy light-gray cashmere scarf "
    "wrapped neatly around his neck (no long dangling ends), tailored dark charcoal-brown straight trousers, and polished dark brown leather derby shoes. "
    "NO umbrella, NO props, NO glasses, NO floor shadow, NO text."
)


def main() -> int:
    load_dotenv(PROJECT_ROOT / ".env")
    print("=== Step 1: Generating 3D_LINYU (Pixar/Blind-Box 3D Style Anchor) ===", flush=True)
    linyu_path = generate_one("3D_LINYU", PROMPT_LINYU, ref_path=None)

    print("=== Step 2: Generating 3D_SUQING (ref=3D_LINYU) ===", flush=True)
    suqing_path = generate_one("3D_SUQING", PROMPT_SUQING, ref_path=linyu_path)

    print("=== Step 3: Generating 3D_GUCHUAN (ref=3D_SUQING, zero glasses bleed!) ===", flush=True)
    generate_one("3D_GUCHUAN", PROMPT_GUCHUAN, ref_path=suqing_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
