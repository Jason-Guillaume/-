#!/usr/bin/env python3
"""Extract 12 act-by-act verification frames from the final 5:13 1080p MP4 and stitch a 4x3 master contact sheet."""
from __future__ import annotations

import os
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path("/Users/a1/Desktop/视频制作/挚友")
FFMPEG_DIR = ROOT / "remotion-app/node_modules/@remotion/compositor-darwin-x64"
FFMPEG = FFMPEG_DIR / "ffmpeg"
MP4 = ROOT / "out/挚友_3D电影版_5m13s_1080p.mp4"
OUT_SHEET = ROOT / "wan_3d_film/final_film_12act_check.png"

if not MP4.exists():
    raise SystemExit(f"Missing final MP4: {MP4}")

env = os.environ.copy()
env["DYLD_LIBRARY_PATH"] = str(FFMPEG_DIR)

# Probe stream info
proc = subprocess.run([str(FFMPEG), "-i", str(MP4)], env=env, capture_output=True, text=True)
for line in proc.stderr.splitlines():
    if any(k in line for k in ("Duration:", "Stream #", "Video:", "Audio:")):
        print("FINAL MEDIA:", line.strip())

checkpoints = [
    ("00:11 Ch1 Pinned Big Card", "11.5"),
    ("00:46 Ch1 Recall Big Card", "46.0"),
    ("01:57 Ch2 V07 Clean NoSub", "117.0"),
    ("02:16 Ch2 Bus+Drift Chat", "136.0"),
    ("02:23 Ch3 Umbrella Twist", "143.0"),
    ("02:38 Ch3 Cafe Bottom Card", "158.0"),
    ("02:56 Ch3 V11 Clean NoGrin", "176.0"),
    ("03:40 Ch3 Unpin+Box", "220.0"),
    ("03:54 Ch4 Gift Clean RightPill", "234.0"),
    ("04:30 Ch4 Farewell Forward", "270.0"),
    ("05:03 Ch5 NoBlackDissolve", "303.0"),
    ("05:10 Ch5 Sky Closing Title", "310.5"),
]

tmp_dir = ROOT / "wan_3d_film/_final_checks"
tmp_dir.mkdir(exist_ok=True)
imgs = []
for lbl, ts in checkpoints:
    fp = tmp_dir / f"t_{ts}.png"
    subprocess.run([str(FFMPEG), "-y", "-ss", ts, "-i", str(MP4), "-frames:v", "1", str(fp)], env=env, capture_output=True, check=True)
    imgs.append((lbl, Image.open(fp).convert("RGB")))

cols, rows = 4, 3
w, h, pad, hdr = 480, 270, 12, 34
sheet = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + hdr + pad) + pad), (16, 18, 24))
draw = ImageDraw.Draw(sheet)
for idx, (lbl, im) in enumerate(imgs):
    r, c = divmod(idx, cols)
    x = pad + c * (w + pad)
    y = pad + r * (h + hdr + pad)
    sheet.paste(im.resize((w, h), Image.Resampling.LANCZOS), (x, y + hdr))
    draw.rectangle([x, y, x + w, y + hdr], fill=(32, 36, 46))
    draw.text((x + 10, y + 9), lbl, fill=(255, 236, 192))

sheet.save(OUT_SHEET, quality=92)
print(f"SAVED 12-ACT MASTER CHECK -> {OUT_SHEET} ({MP4.stat().st_size / (1024*1024):.1f} MB)")
