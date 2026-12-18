#!/usr/bin/env python3
"""Inspect PILOT_07_RAIN_3D_5S.mp4 metadata, extract 4 temporal frames (0.3s/1.8s/3.3s/4.7s), stitch 2x2 sheet, and print usage ledger."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path("/Users/a1/Desktop/视频制作/挚友/wan_3d_pilot")
FFMPEG = Path("/Users/a1/Desktop/视频制作/挚友/remotion-app/node_modules/@remotion/compositor-darwin-x64/ffmpeg")
MP4 = OUT / "PILOT_07_RAIN_3D_5S.mp4"

if not MP4.exists():
    raise SystemExit(f"Missing {MP4}")

# 1. Print ffmpeg stream info
proc = subprocess.run([str(FFMPEG), "-i", str(MP4)], capture_output=True, text=True)
for line in proc.stderr.splitlines():
    if any(k in line for k in ("Duration:", "Stream #", "Video:", "Audio:")):
        print("MEDIA:", line.strip())

# 2. Extract 4 timestamps and stitch 2x2 contact sheet
stamps = [("0.3s", "0.3"), ("1.8s", "1.8"), ("3.3s", "3.3"), ("4.7s", "4.7")]
frames = []
for lbl, ts in stamps:
    fp = OUT / f"_check_{ts}.png"
    subprocess.run([str(FFMPEG), "-y", "-ss", ts, "-i", str(MP4), "-frames:v", "1", str(fp)], capture_output=True, check=True)
    frames.append((lbl, Image.open(fp).convert("RGB")))

w, h = 640, 360
pad, hdr = 12, 34
sheet = Image.new("RGB", (2 * w + 3 * pad, 2 * (h + hdr) + 3 * pad), (24, 24, 28))
draw = ImageDraw.Draw(sheet)
for i, (lbl, im) in enumerate(frames):
    r, c = divmod(i, 2)
    x = pad + c * (w + pad)
    y = pad + r * (h + hdr + pad)
    sheet.paste(im.resize((w, h), Image.Resampling.LANCZOS), (x, y + hdr))
    draw.rectangle([x, y, x + w, y + hdr], fill=(40, 44, 54))
    draw.text((x + 12, y + 10), f"PILOT_07_RAIN_3D_5S.mp4 @ {lbl}", fill=(255, 234, 186))
sheet_path = OUT / "PILOT_07_RAIN_3D_5S_frames.png"
sheet.save(sheet_path)
print("SAVED SHEET:", sheet_path)

# 3. Print full usage ledger
ledger = json.loads((OUT / "usage_ledger.json").read_text())
print("\n=== USAGE LEDGER ===")
for item in ledger:
    print(f"  - {item['label']:18s} | {item['model']:16s} | usage={item.get('usage')} | elapsed={item.get('elapsed_s')}s")
