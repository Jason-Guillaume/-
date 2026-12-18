#!/usr/bin/env python3
"""
Batch asset generator for 《挚友 · 路灯熄灭在天亮之前》
Uses Mengma AI OpenAI-compatible endpoint with gpt-image-2.6-sunburst.

Features:
  - Reads .env (GPT_IMAGE_BASE_URL, GPT_IMAGE_API_KEY, GPT_IMAGE_MODEL)
  - Reads assets_manifest.json (59 assets across 4 phases)
  - Supports /v1/images/generations and /v1/images/edits (multi-reference + transparent PNG)
  - Enforces strict global call cap (default: 100 calls) tracked in assets/call_ledger.json
  - Checkpoint resume (skips already generated files unless --overwrite is passed)

Usage:
  python3 generate_assets.py --ids REF_01
  python3 generate_assets.py --phase 1
  python3 generate_assets.py --phase all
  python3 generate_assets.py --ids KEY_07 --overwrite --extra-note "make rain streaks slightly lighter"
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
from PIL import Image

ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = ROOT / "assets_manifest.json"
ASSETS_DIR = ROOT / "assets"
LEDGER_PATH = ASSETS_DIR / "call_ledger.json"
LEDGER_LOCK = threading.Lock()


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def load_ledger() -> dict[str, Any]:
    if LEDGER_PATH.exists():
        return json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    return {"total_calls": 0, "history": []}


def save_ledger(ledger: dict[str, Any]) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    LEDGER_PATH.write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")


def asset_output_path(asset: dict[str, Any]) -> Path:
    folder_map = {
        "角色参考表": "01_refs",
        "复用纯背景": "02_backgrounds",
        "透明底道具": "03_props_png",
        "透明底人物": "04_characters_png",
        "关键名场面全图": "05_keyframes",
    }
    sub = folder_map.get(asset["category"], "misc")
    return ASSETS_DIR / sub / f"{asset['id']}.png"


def extract_image_bytes(resp_json: dict[str, Any], timeout: int = 120) -> bytes:
    data = resp_json.get("data")
    if not data or not isinstance(data, list):
        raise RuntimeError(f"Unexpected API response (missing data list): {str(resp_json)[:400]}")
    item = data[0]
    if item.get("b64_json"):
        return base64.b64decode(item["b64_json"])
    if item.get("url"):
        r = requests.get(item["url"], timeout=timeout)
        r.raise_for_status()
        return r.content
    raise RuntimeError(f"API response item has neither b64_json nor url: {str(item)[:400]}")


def prepare_ref_upload(rp: Path, max_edge: int = 1024) -> tuple[str, io.BytesIO, str]:
    """Compress opaque reference uploads to crisp JPEG (<=1024px) to cut upload latency ~15x while keeping transparent PNGs intact."""
    im = Image.open(rp)
    w, h = im.size
    if max(w, h) > max_edge:
        scale = max_edge / max(w, h)
        im = im.resize((int(w * scale), int(h * scale)), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    if im.mode == "RGBA":
        im.save(buf, format="PNG", optimize=True)
        buf.seek(0)
        return (rp.name, buf, "image/png")
    im.convert("RGB").save(buf, format="JPEG", quality=88, optimize=True)
    buf.seek(0)
    return (rp.with_suffix(".jpg").name, buf, "image/jpeg")


def call_image_api(
    asset: dict[str, Any],
    all_assets: dict[str, dict[str, Any]],
    base_url: str,
    api_key: str,
    model: str,
    extra_note: str = "",
    quality_override: str | None = None,
    retries: int = 3,
    timeout: int = 300,
) -> bytes:
    headers = {"Authorization": f"Bearer {api_key}"}
    prompt = asset["prompt"]
    if extra_note:
        prompt = f"{prompt} Additional refinement: {extra_note}"

    ref_ids = asset.get("ref_images", [])
    endpoint = asset.get("endpoint", "generations")
    quality = quality_override or asset.get("quality", "high")

    last_err: Exception | None = None
    for attempt in range(retries + 1):
        try:
            if endpoint == "edits" and ref_ids:
                url = f"{base_url.rstrip('/')}/images/edits"
                ref_paths: list[Path] = []
                for rid in ref_ids:
                    rp = asset_output_path(all_assets[rid])
                    if not rp.exists():
                        raise FileNotFoundError(
                            f"Missing prerequisite reference image {rid} at {rp}. Generate {rid} first!"
                        )
                    ref_paths.append(rp)

                data_fields = {
                    "model": model,
                    "prompt": prompt,
                    "size": asset["size"],
                    "quality": quality,
                    "background": asset.get("background", "opaque"),
                    "output_format": "png",
                }
                field_key = "image[]" if len(ref_paths) > 1 else "image"
                for fk_try in ([field_key, "image"] if field_key == "image[]" else [field_key]):
                    multipart_files = []
                    for rp in ref_paths:
                        fname, buf, mime = prepare_ref_upload(rp)
                        multipart_files.append((fk_try, (fname, buf, mime)))
                    resp = requests.post(
                        url, headers=headers, data=data_fields, files=multipart_files, timeout=timeout
                    )
                    if resp.status_code != 400:
                        break
            else:
                url = f"{base_url.rstrip('/')}/images/generations"
                payload = {
                    "model": model,
                    "prompt": prompt,
                    "size": asset["size"],
                    "quality": quality,
                    "background": asset.get("background", "opaque"),
                    "output_format": "png",
                }
                resp = requests.post(url, headers=headers, json=payload, timeout=timeout)

            if resp.status_code in (429, 502, 503, 504, 524) and attempt < retries:
                # If Cloudflare 524 timed out on high, step down to medium on retry to beat 100s edge limit
                if resp.status_code == 524 and quality == "high":
                    quality = "medium"
                wait_s = 3 * (attempt + 1)
                print(
                    f"    WARN {asset['id']} HTTP {resp.status_code}, retrying ({attempt+1}/{retries}, quality={quality}) in {wait_s}s...",
                    flush=True,
                )
                time.sleep(wait_s)
                continue

            if resp.status_code >= 400:
                raise RuntimeError(f"HTTP {resp.status_code} from {url}: {resp.text[:400]}")

            return extract_image_bytes(resp.json(), timeout=timeout)
        except requests.RequestException as exc:
            last_err = exc
            if attempt < retries:
                wait_s = 3 * (attempt + 1)
                print(f"    WARN {asset['id']} network error ({exc}), retrying in {wait_s}s...", flush=True)
                time.sleep(wait_s)
                continue
            raise
    raise RuntimeError(f"Failed {asset['id']} after retries: {last_err}")


def main() -> int:
    load_dotenv(ROOT / ".env")

    parser = argparse.ArgumentParser(description="Generate 《挚友》 layered animation assets.")
    parser.add_argument("--phase", default=None, help="Phase to run: 1, 2, 3, 4, or all")
    parser.add_argument("--ids", default=None, help="Comma-separated asset IDs (e.g. REF_01,REF_02)")
    parser.add_argument("--overwrite", action="store_true", help="Regenerate even if PNG already exists")
    parser.add_argument("--dry-run", action="store_true", help="Print plan without calling API")
    parser.add_argument("--max-calls", type=int, default=100, help="Global hard call budget cap")
    parser.add_argument("--extra-note", default="", help="Optional refinement appended to prompt")
    parser.add_argument("--quality", default=None, help="Override quality (low|medium|high)")
    parser.add_argument("--workers", type=int, default=1, help="Concurrent worker count for independent assets")
    parser.add_argument("--retries", type=int, default=2, help="Retries on 524/5xx/429")
    parser.add_argument("--delay", type=float, default=0.5, help="Seconds to wait between sequential calls")
    args = parser.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    assets_list: list[dict[str, Any]] = manifest["assets"]
    all_assets = {a["id"]: a for a in assets_list}

    if args.ids:
        wanted = [x.strip() for x in args.ids.split(",") if x.strip()]
        targets = [all_assets[w] for w in wanted]
    elif args.phase:
        if args.phase == "all":
            targets = assets_list
        else:
            p_num = int(args.phase)
            targets = [a for a in assets_list if a["phase"] == p_num]
    else:
        parser.error("Please specify --ids or --phase (1|2|3|4|all)")
        return 2

    base_url = os.environ.get("GPT_IMAGE_BASE_URL", manifest["base_url"])
    api_key = os.environ.get("GPT_IMAGE_API_KEY", "")
    model = os.environ.get("GPT_IMAGE_MODEL", manifest["model"])

    if not api_key and not args.dry_run:
        print("ERROR: GPT_IMAGE_API_KEY not found in environment or .env", file=sys.stderr)
        return 1

    ledger = load_ledger()
    print(
        f"Model: {model} | Endpoint: {base_url} | Quality: {args.quality or 'manifest'} | "
        f"Workers: {args.workers} | Budget: {ledger['total_calls']}/{args.max_calls}",
        flush=True,
    )
    print(f"Queued targets ({len(targets)}): {', '.join(a['id'] for a in targets)}", flush=True)

    def run_one(asset: dict[str, Any]) -> tuple[str, bool, str]:
        out_path = asset_output_path(asset)
        if out_path.exists() and not args.overwrite:
            return (asset["id"], True, f"SKIP {asset['id']} (exists)")

        with LEDGER_LOCK:
            cur = load_ledger()
            if cur["total_calls"] >= args.max_calls:
                return (asset["id"], False, f"STOP: budget cap {args.max_calls} reached")

        refs = ",".join(asset["ref_images"]) or "none"
        print(
            f"  GEN  {asset['id']} ({asset['category']} | {asset['size']} | "
            f"{asset['background']} | refs={refs}) ...",
            flush=True,
        )
        if args.dry_run:
            return (asset["id"], True, f"DRY  {asset['id']}")

        t0 = time.time()
        try:
            img_bytes = call_image_api(
                asset=asset,
                all_assets=all_assets,
                base_url=base_url,
                api_key=api_key,
                model=model,
                extra_note=args.extra_note,
                quality_override=args.quality,
                retries=args.retries,
            )
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(img_bytes)
            elapsed = round(time.time() - t0, 2)
            with LEDGER_LOCK:
                cur = load_ledger()
                cur["total_calls"] += 1
                cur["history"].append(
                    {
                        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                        "id": asset["id"],
                        "model": model,
                        "endpoint": asset["endpoint"],
                        "size": asset["size"],
                        "background": asset["background"],
                        "quality": args.quality or asset.get("quality", "high"),
                        "bytes": len(img_bytes),
                        "elapsed_sec": elapsed,
                    }
                )
                save_ledger(cur)
                used = cur["total_calls"]
            return (
                asset["id"],
                True,
                f"OK   {asset['id']} -> {out_path.relative_to(ROOT)} ({len(img_bytes)//1024} KB, {elapsed}s) [budget {used}/{args.max_calls}]",
            )
        except Exception as exc:
            return (asset["id"], False, f"FAIL {asset['id']}: {exc}")

    # Group into topological waves so parallel workers never race prerequisite refs
    pending = list(targets)
    failed: list[str] = []
    while pending:
        ready = []
        deferred = []
        pending_ids = {a["id"] for a in pending}
        for a in pending:
            unmet = [r for r in a["ref_images"] if r in pending_ids]
            if not unmet:
                ready.append(a)
            else:
                deferred.append(a)
        if not ready:
            print("ERROR: Circular or unmet dependency among remaining targets.", file=sys.stderr)
            return 1

        if args.workers <= 1 or len(ready) == 1:
            for a in ready:
                aid, ok, msg = run_one(a)
                print(f"  {msg}", flush=True)
                if not ok:
                    failed.append(aid)
                    return 1
                if args.delay > 0 and not msg.startswith("SKIP"):
                    time.sleep(args.delay)
        else:
            with ThreadPoolExecutor(max_workers=args.workers) as pool:
                futs = {pool.submit(run_one, a): a["id"] for a in ready}
                for fut in as_completed(futs):
                    aid, ok, msg = fut.result()
                    print(f"  {msg}", flush=True)
                    if not ok:
                        failed.append(aid)
            if failed:
                print(f"Wave finished with failures: {', '.join(failed)}", file=sys.stderr)
                return 1
        pending = deferred

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
