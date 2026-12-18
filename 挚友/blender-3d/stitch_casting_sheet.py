#!/usr/bin/env python3
"""Stitch vrm_pool/previews/*.png into a single labeled contact sheet PNG."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PREVIEWS = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d/vrm_pool/previews")
OUT = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d/vrm_pool/casting_sheet.png")

imgs = sorted(PREVIEWS.glob("*.png"))
if not imgs:
    raise SystemExit("No preview PNGs found.")

cols = 3
rows = (len(imgs) + cols - 1) // cols
w, h = 480, 640
pad = 16
header = 44

sheet = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + header + pad) + pad), (24, 26, 34))
draw = ImageDraw.Draw(sheet)

for idx, p in enumerate(imgs):
    r, c = divmod(idx, cols)
    x = pad + c * (w + pad)
    y = pad + r * (h + header + pad)
    im = Image.open(p).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
    sheet.paste(im, (x, y + header))
    draw.rectangle([x, y, x + w, y + header], fill=(38, 42, 56))
    draw.text((x + 12, y + 12), f"{idx+1}. {p.stem}", fill=(255, 236, 190))

sheet.save(OUT)
print(f"Saved {OUT} ({sheet.size[0]}x{sheet.size[1]}, {len(imgs)} cards)")
