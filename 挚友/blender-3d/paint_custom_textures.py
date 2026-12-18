#!/usr/bin/env python3
"""
High-craft UV Texture Atelier for 《挚友》 3D Cast:
- Su Qing: Couture autumn puff-sleeve ivory/camel bodice + mocha-cream rose tartan flared skirt,
           smooth sheer warm-cocoa tights, chestnut leather heels, warm chestnut hair, amber irises.
- Lin Yu: Warm cream-oatmeal knit cardigan, muted slate-blue trousers, off-white sneakers, warm brown hair.
- Gu Chuan: Crisp white Oxford shirt + heather-grey V-neck vest + deep-navy silk tie, charcoal dress pants,
            mahogany leather shoes, sleek jet-black hair, mature warm wheat skin & deep ink irises.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d")
UV = ROOT / "uv_inspect"
FAB = ROOT / "vroid_textures"
OUT = ROOT / "custom_textures"
for sub in ("suqing", "linyu", "guchuan"):
    (OUT / sub).mkdir(parents=True, exist_ok=True)


def load_rgba(path: Path) -> Image.Image:
    return Image.open(path).convert("RGBA")


def tile_image(tile: Image.Image, w: int, h: int, scale: float = 1.0) -> Image.Image:
    tw = max(16, int(tile.width * scale))
    th = max(16, int(tile.height * scale))
    t = tile.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (w, h))
    for y in range(0, h, th):
        for x in range(0, w, tw):
            canvas.paste(t, (x, y))
    return canvas


def tint_grayscale_hair(src_path: Path, dark_rgb: tuple, mid_rgb: tuple, hi_rgb: tuple, out_path: Path):
    """Map luminance cleanly to a rich 3-stop anime hair gradient preserving strand detail & alpha."""
    im = load_rgba(src_path)
    arr = np.asarray(im, dtype=np.float32) / 255.0
    lum = 0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2]
    # Normalize lum across non-transparent pixels for crisp dynamic range
    mask = arr[..., 3] > 0.05
    if mask.any():
        p5, p98 = np.percentile(lum[mask], [4, 98])
        lum = np.clip((lum - p5) / max(1e-4, p98 - p5), 0.0, 1.0)
    d = np.array(dark_rgb, dtype=np.float32) / 255.0
    m = np.array(mid_rgb, dtype=np.float32) / 255.0
    h = np.array(hi_rgb, dtype=np.float32) / 255.0

    out = np.zeros_like(arr)
    low_t = np.clip(lum / 0.58, 0.0, 1.0)[..., None]
    hi_t = np.clip((lum - 0.58) / 0.42, 0.0, 1.0)[..., None]
    low_c = d * (1.0 - low_t) + m * low_t
    hi_c = m * (1.0 - hi_t) + h * hi_t
    rgb = np.where((lum <= 0.58)[..., None], low_c, hi_c)
    out[..., :3] = np.clip(rgb, 0.0, 1.0)
    out[..., 3] = arr[..., 3]
    Image.fromarray((out * 255).astype(np.uint8), "RGBA").save(out_path)


def recolor_iris(src_path: Path, dark_rgb: tuple, bright_rgb: tuple, out_path: Path):
    """Recolor anime iris preserving specular catchlights and pupil contrast."""
    im = load_rgba(src_path)
    arr = np.asarray(im, dtype=np.float32) / 255.0
    lum = 0.299 * arr[..., 0] + 0.587 * arr[..., 1] + 0.114 * arr[..., 2]
    d = np.array(dark_rgb, dtype=np.float32) / 255.0
    b = np.array(bright_rgb, dtype=np.float32) / 255.0
    # Keep very bright catchlights white and very dark pupils deep
    t = np.clip((lum - 0.08) / 0.72, 0.0, 1.0)[..., None]
    col = d * (1.0 - t) + b * t
    # Preserve pure highlights
    hi_mask = np.clip((lum - 0.85) / 0.15, 0.0, 1.0)[..., None]
    col = col * (1.0 - hi_mask) + np.array([1.0, 0.99, 0.96]) * hi_mask
    # Deepen pupil center
    pup_mask = np.clip((0.18 - lum) / 0.18, 0.0, 1.0)[..., None]
    col = col * (1.0 - pup_mask * 0.65)
    out = np.concatenate([np.clip(col, 0, 1), arr[..., 3:4]], axis=-1)
    Image.fromarray((out * 255).astype(np.uint8), "RGBA").save(out_path)


def adjust_skin(src_path: Path, target_tint: tuple, warm_shift: float, out_path: Path):
    """Subtle clean skin tone shift keeping blush and soft anime face shading intact."""
    im = load_rgba(src_path)
    arr = np.asarray(im, dtype=np.float32) / 255.0
    rgb = arr[..., :3]
    tint = np.array(target_tint, dtype=np.float32) / 255.0
    rgb = rgb * (1.0 - warm_shift) + (rgb * tint) * warm_shift
    out = np.concatenate([np.clip(rgb, 0, 1), arr[..., 3:4]], axis=-1)
    Image.fromarray((out * 255).astype(np.uint8), "RGBA").save(out_path)


def build_suqing_textures():
    """Paint Su Qing's couture autumn dress, sheer cocoa tights, chestnut heels, chestnut hair & amber eyes."""
    d_out = OUT / "suqing"

    # 1. COUTURE AUTUMN DRESS (2048x2048 aligned strictly to Darkness_Shibu's 17_F00_002_Onepiece_01.png UV islands!)
    orig = load_rgba(UV / "Darkness_Shibu" / "17_F00_002_Onepiece_01.png")
    W, H = orig.size  # 2048x2048
    orig_arr = np.asarray(orig, dtype=np.float32) / 255.0
    orig_alpha = orig_arr[..., 3]

    # Build fresh clean couture canvas (zero gothic grunge!)
    canvas = Image.new("RGB", (W, H), (246, 237, 224))
    draw = ImageDraw.Draw(canvas)

    # --- A) LEFT & RIGHT PUFF SLEEVES (x: 0..530 and 1518..2048, y: 0..1045) ---
    # Soft warm ivory cashmere with subtle vertical silk sheen & delicate cuff trim
    knit = tile_image(Image.open(FAB / "linyu_beige_knit.png"), W, H, scale=0.35)
    knit_arr = np.asarray(knit, dtype=np.float32) / 255.0

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # Soft vertical silk-fold shading across sleeves
    sleeve_fold = 0.94 + 0.06 * np.sin((xx / W) * 48.0 * np.pi) * (0.6 + 0.4 * np.sin((yy / H) * 6.0 * np.pi))
    ivory_base = np.array([251, 243, 231], dtype=np.float32) / 255.0
    sleeve_rgb = np.clip(ivory_base * (0.86 + 0.14 * knit_arr) * sleeve_fold[..., None], 0.0, 1.0)
    canvas = Image.fromarray((sleeve_rgb * 255).astype(np.uint8), "RGB")
    draw = ImageDraw.Draw(canvas)

    # Delicate camel-gold & dusty-rose buttoned cuff trim at bottom of sleeves (y: 950..1038)
    for sx0, sx1 in [(0, 535), (1513, 2048)]:
        draw.rectangle([sx0, 955, sx1, 1045], fill=(214, 174, 140))  # oatmeal camel cuff
        draw.rectangle([sx0, 955, sx1, 964], fill=(168, 108, 92))   # dusty-rose piping
        draw.rectangle([sx0, 1024, sx1, 1034], fill=(247, 238, 224))  # cream lace edge
        # Tiny gold cuff buttons
        for bx in range(sx0 + 130, sx1 - 100, 140):
            draw.ellipse([bx - 8, 984, bx + 8, 1000], fill=(235, 205, 145), outline=(165, 128, 76), width=2)

    # --- B) CHOKER COLLAR STRIPS (y: 360..515, x: 640..1410) ---
    draw.rectangle([620, 360, 1428, 515], fill=(182, 124, 104))  # rose-mocha velvet ribbon collar
    draw.rectangle([620, 398, 1428, 408], fill=(245, 222, 176))  # fine champagne-gold satin trim
    draw.rectangle([620, 456, 1428, 466], fill=(245, 222, 176))

    # --- C) BODICE PANEL (x: 530..1518, y: 515..1048) ---
    # Upper ivory sheer-lace sweetheart yoke (y: 515..780)
    draw.rectangle([530, 515, 1518, 1048], fill=(252, 246, 236))
    # Delicate fine lace polka/diamond lattice on upper yoke (y: 520..760)
    for ly in range(525, 760, 18):
        for lx in range(535, 1515, 18):
            off = 9 if ((ly // 18) % 2) else 0
            draw.ellipse([lx + off - 2, ly - 2, lx + off + 2, ly + 2], fill=(233, 220, 204))
    # Subtle scalloped ivory lace neckline collar border at top of bodice
    draw.rectangle([530, 520, 1518, 542], fill=(244, 233, 218))
    draw.line([(530, 542), (1518, 542)], fill=(208, 172, 140), width=4)

    # Tailored Sweetheart Corset Bodice (warm milk-tea camel cashmere #D9AE8B)
    # Build smooth sweetheart curve on center front (x=1024) and back edges (x=530, 1518)
    bod_arr = np.asarray(canvas, dtype=np.float32) / 255.0
    xs = np.arange(W, dtype=np.float32)[None, :]
    ys = np.arange(H, dtype=np.float32)[:, None]
    # Front sweetheart peak around x=910 & x=1138 dipping gently at x=1024
    # Center front panel is ~740..1308; back panels are 530..740 and 1308..1518
    dx_c = np.abs(xs - 1024.0)
    sweet_y = 740.0 - 42.0 * np.exp(-((dx_c - 115.0) / 85.0) ** 2) + 32.0 * np.exp(-(dx_c / 48.0) ** 2)
    # Back panels higher straight-soft curve around y=690
    in_bod_x = (xs >= 530) & (xs <= 1518)
    bod_top = np.where(dx_c < 290, sweet_y, 685.0 + 35.0 * np.clip((290.0 - dx_c) / 80.0, 0, 1))
    in_corset = in_bod_x & (ys >= bod_top) & (ys <= 1048)

    # Camel cashmere color with subtle princess-seam shading
    camel = np.array([218, 176, 142], dtype=np.float32) / 255.0
    seam_shade = 0.93 + 0.07 * np.cos((xs - 1024.0) / 115.0 * np.pi)
    corset_rgb = np.clip(camel * (0.90 + 0.10 * knit_arr) * seam_shade[..., None], 0.0, 1.0)
    bod_arr[in_corset] = corset_rgb[in_corset]

    # Cream satin piping right along the sweetheart edge!
    on_pipe = in_bod_x & (np.abs(ys - bod_top) <= 6.5)
    bod_arr[on_pipe] = np.array([252, 245, 234], dtype=np.float32) / 255.0
    on_gold = in_bod_x & (np.abs(ys - (bod_top + 9.0)) <= 2.5)
    bod_arr[on_gold] = np.array([205, 162, 114], dtype=np.float32) / 255.0

    canvas = Image.fromarray((bod_arr * 255).astype(np.uint8), "RGB")
    draw = ImageDraw.Draw(canvas)

    # Princess seam vertical decorative stitch lines + 3 luminous pearl buttons down center front
    for sx in (895, 1153):
        draw.line([(sx, 720), (sx, 990)], fill=(186, 140, 108), width=3)
    draw.line([(1024, 778), (1024, 988)], fill=(192, 148, 116), width=3)
    for by in (818, 875, 932):
        draw.ellipse([1012, by - 11, 1036, by + 11], fill=(253, 248, 240), outline=(196, 158, 112), width=3)
        draw.ellipse([1018, by - 6, 1025, by + 1], fill=(255, 255, 255))

    # Cinched Dusty-Rose / Terracotta Satin Waist Ribbon Belt (y: 985..1048)
    draw.rectangle([530, 986, 1518, 1048], fill=(166, 102, 92))
    draw.rectangle([530, 986, 1518, 994], fill=(238, 212, 174))  # champagne gold top edge
    draw.rectangle([530, 1039, 1518, 1047], fill=(238, 212, 174))
    # Subtle golden buckle / brooch center accent on waist
    draw.rounded_rectangle([996, 996, 1052, 1038], radius=8, fill=(238, 206, 152), outline=(145, 98, 60), width=3)
    draw.rounded_rectangle([1006, 1005, 1042, 1029], radius=4, fill=(166, 102, 92))

    # --- D) FLARED A-LINE MIDI SKIRT (y: 1048..2048, x: 0..2048) ---
    plaid = tile_image(Image.open(FAB / "suqing_mocha_plaid_skirt.png"), W, H - 1048, scale=0.52)
    plaid_arr = np.asarray(plaid, dtype=np.float32) / 255.0
    # Add graceful soft pleated vertical light/shadow waves across the skirt!
    sy, sx = np.mgrid[0:(H - 1048), 0:W].astype(np.float32)
    pleat_wave = 0.90 + 0.10 * np.sin((sx / W) * 32.0 * np.pi)
    # Soft vertical waist shadow (slightly warmer deeper shadow right beneath waist belt)
    waist_ao = 0.80 + 0.20 * np.clip(sy / 140.0, 0.0, 1.0)
    skirt_rgb = np.clip(plaid_arr * pleat_wave[..., None] * waist_ao[..., None], 0.0, 1.0)
    skirt_im = Image.fromarray((skirt_rgb * 255).astype(np.uint8), "RGB")
    sdraw = ImageDraw.Draw(skirt_im)
    sh = H - 1048  # 1000px
    # Elegant couture satin hem ribbon + champagne gold stripe + scalloped ivory lace edge!
    sdraw.rectangle([0, sh - 125, W, sh - 86], fill=(162, 100, 90))   # dusty rose-terracotta velvet stripe
    sdraw.rectangle([0, sh - 130, W, sh - 123], fill=(242, 216, 174))  # fine gold top piping
    sdraw.rectangle([0, sh - 88, W, sh - 81], fill=(242, 216, 174))   # fine gold bottom piping
    sdraw.rectangle([0, sh - 38, W, sh], fill=(250, 242, 230))        # ivory hem lace band
    for lx in range(0, W, 32):
        sdraw.ellipse([lx + 4, sh - 46, lx + 28, sh - 22], fill=(250, 242, 230), outline=(218, 198, 175), width=2)
    canvas.paste(skirt_im, (0, 1048))

    # Re-apply original crisp UV alpha mask so cutouts match mesh cleanly
    final_arr = np.asarray(canvas, dtype=np.uint8)
    alpha_u8 = (np.clip(orig_alpha, 0.0, 1.0) * 255).astype(np.uint8)
    dress_rgba = np.dstack([final_arr, alpha_u8])
    Image.fromarray(dress_rgba, "RGBA").save(d_out / "dress_couture.png")

    # 2. CLEAN SILKY BODY + WARM SHEER COCOA TIGHTS (remove gothic grunge speckles from 15_F00_002_Body_00.png!)
    body_orig = load_rgba(UV / "Darkness_Shibu" / "15_F00_002_Body_00.png")
    barr = np.asarray(body_orig, dtype=np.float32) / 255.0
    blum = 0.299 * barr[..., 0] + 0.587 * barr[..., 1] + 0.114 * barr[..., 2]
    H_b, W_b = blum.shape
    yb, xb = np.mgrid[0:H_b, 0:W_b]
    # Lower half legs/hips (with dark tights) -> smooth silky warm sheer cocoa (#5C443A -> #927060)
    # Use smooth spatial mask + blurred luminance so zero bright orange grunge dots ever survive on legs!
    in_leg_panel = (yb > int(H_b * 0.48)) & ((xb < int(W_b * 0.245)) | (xb > int(W_b * 0.755)))
    tights_mask = ((blum < 0.52) | in_leg_panel) & (barr[..., 3] > 0.5)
    smooth_lum = np.asarray(body_orig.convert("L").filter(ImageFilter.GaussianBlur(radius=24)), dtype=np.float32) / 255.0
    cocoa_dark = np.array([72, 52, 46], dtype=np.float32) / 255.0
    cocoa_sheer = np.array([144, 110, 95], dtype=np.float32) / 255.0
    sheer_t = np.clip((smooth_lum - 0.06) / 0.28, 0.0, 1.0)[..., None]
    smooth_tights = cocoa_dark * (1.0 - sheer_t) + cocoa_sheer * sheer_t
    # Healthy warm rosy peach-ivory skin (matching warmed face!)
    skin_rgb = np.clip(barr[..., :3] * np.array([1.0, 0.94, 0.90]), 0.0, 1.0)
    out_body = np.where(tights_mask[..., None], smooth_tights, skin_rgb)
    Image.fromarray((np.concatenate([out_body, barr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "body_tights.png")

    # 2b. HEALTHY WARM ROSY PEACH-IVORY FACE (remove Darkness_Shibu pale goth-lavender cast!)
    face_orig = load_rgba(UV / "Darkness_Shibu" / "11_F00_000_Face_00.png")
    farr = np.asarray(face_orig, dtype=np.float32) / 255.0
    # Warm pale lavender-white skin gently into healthy anime peach-cream (#FFEFE5) + soft rosy cheek blush
    fw, fh = face_orig.size
    frgb = np.clip(farr[..., :3] * np.array([1.03, 0.95, 0.90]), 0.0, 1.0)
    Image.fromarray((np.concatenate([frgb, farr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "face_warm.png")

    # 3. CHESTNUT CARAMEL ANKLE-STRAP HEELS (18_F00_002_Shoes_01.png)
    shoe_orig = load_rgba(UV / "Darkness_Shibu" / "18_F00_002_Shoes_01.png")
    sh_w, sh_h = shoe_orig.size
    sh_arr = np.asarray(shoe_orig, dtype=np.float32) / 255.0
    sh_lum = 0.299 * sh_arr[..., 0] + 0.587 * sh_arr[..., 1] + 0.114 * sh_arr[..., 2]
    # Map shoe leather to rich glossy chestnut caramel (#7A4B32 -> #B8805C), bottom band to deep walnut sole (#3E251A)
    y_sh = np.arange(sh_h, dtype=np.float32)[:, None]
    chestnut_lo = np.array([92, 54, 36], dtype=np.float32) / 255.0
    chestnut_hi = np.array([186, 134, 96], dtype=np.float32) / 255.0
    t_sh = np.clip(sh_lum, 0.0, 1.0)[..., None]
    shoe_rgb = chestnut_lo * (1.0 - t_sh) + chestnut_hi * t_sh
    sole_mask = y_sh > (sh_h * 0.82)
    shoe_rgb = np.where(sole_mask[..., None], np.array([66, 40, 28], dtype=np.float32) / 255.0, shoe_rgb)
    # Gold rim trim along sole edge
    rim_mask = (y_sh >= sh_h * 0.81) & (y_sh <= sh_h * 0.84)
    shoe_rgb = np.where(rim_mask[..., None], np.array([224, 190, 136], dtype=np.float32) / 255.0, shoe_rgb)
    Image.fromarray((np.concatenate([shoe_rgb, sh_arr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "shoes_chestnut.png")

    # 4. WARM CHESTNUT-CARAMEL LONG FLOWING HAIR (Sendagaya_Shino hair UV maps)
    for src_name, dst_name in [
        ("22_F00_000_HairBack_00.png", "hair_back.png"),
        ("25_F00_000_Hair_00_01.png", "hair_01.png"),
        ("28_F00_000_Hair_00_02.png", "hair_02.png"),
    ]:
        tint_grayscale_hair(
            UV / "Sendagaya_Shino" / src_name,
            dark_rgb=(74, 44, 30),
            mid_rgb=(126, 80, 56),
            hi_rgb=(188, 136, 98),
            out_path=d_out / dst_name,
        )
    # 5. LUMINOUS WARM AMBER-CARAMEL EYES + SOFT WARM BROWS
    recolor_iris(UV / "Darkness_Shibu" / "09_F00_000_EyeIris_00.png", (72, 40, 22), (192, 132, 74), d_out / "iris_amber.png")
    tint_grayscale_hair(UV / "Darkness_Shibu" / "08_F00_000_FaceBrow_00.png", (96, 62, 46), (124, 82, 60), (150, 104, 78), d_out / "brow_chestnut.png")
    print("OK Su Qing couture textures built.")


def build_linyu_textures():
    """Paint Lin Yu's warm cream-oatmeal knit cardigan, muted slate-blue trousers, ivory sneakers & warm brown hair."""
    d_out = OUT / "linyu"

    # 1. WARM OATMEAL KNIT CARDIGAN (aligned to AvatarSample_C/17_M00_008_03_Tops_01.png)
    orig = load_rgba(UV / "AvatarSample_C" / "17_M00_008_03_Tops_01.png")
    W, H = orig.size
    oarr = np.asarray(orig, dtype=np.float32) / 255.0
    oalpha = oarr[..., 3]

    knit = tile_image(Image.open(FAB / "linyu_beige_knit.png"), W, H, scale=0.55)
    karr = np.asarray(knit, dtype=np.float32) / 255.0

    # Extract smooth cloth fold shading ONLY from low-frequency blurred luminance (removing racing stripes & VRoid logo)
    # Better: build clean warm cream-oatmeal cardigan with soft taupe inner panel & collar
    base = np.ones((H, W, 3), dtype=np.float32) * (np.array([239, 226, 204], dtype=np.float32) / 255.0)
    # Blend knit texture cleanly
    rgb = np.clip(base * (0.86 + 0.14 * karr), 0.0, 1.0)
    im = Image.fromarray((rgb * 255).astype(np.uint8), "RGB")
    draw = ImageDraw.Draw(im)

    # Soft ribbed warm camel-taupe collar (top center y: 70..410, x: 780..1260)
    draw.rectangle([780, 70, 1260, 410], fill=(214, 194, 166))
    # Subtle soft white inner shirt peeking at very top of V/zip placket
    draw.rectangle([945, 420, 1103, 560], fill=(250, 249, 245))
    # Warm camel vertical ribbed cardigan placket + 5 wooden horn buttons down center front (x=1024, y: 550..1240)
    draw.rectangle([992, 550, 1056, 1260], fill=(218, 198, 170))
    draw.line([(992, 550), (992, 1260)], fill=(190, 168, 140), width=3)
    draw.line([(1056, 550), (1056, 1260)], fill=(190, 168, 140), width=3)
    for by in (635, 760, 885, 1010, 1135):
        draw.ellipse([1011, by - 13, 1037, by + 13], fill=(128, 94, 68), outline=(88, 62, 42), width=3)
    # Soft ribbed cardigan hem & sleeve cuffs
    draw.rectangle([380, 1190, 1668, 1260], fill=(218, 198, 170))
    for rx in range(385, 1668, 14):
        draw.line([(rx, 1192), (rx, 1258)], fill=(202, 180, 152), width=2)
    # Soft chest welt pocket on wearer's left (x ~1095..1175)
    draw.rounded_rectangle([1095, 755, 1185, 774], radius=4, fill=(210, 188, 160), outline=(182, 160, 134), width=2)

    out_arr = np.dstack([np.asarray(im, dtype=np.uint8), (np.clip(oalpha, 0, 1) * 255).astype(np.uint8)])
    Image.fromarray(out_arr, "RGBA").save(d_out / "tops_cardigan.png")

    # 2. MUTED SLATE-BLUE TROUSERS (18_M00_008_01_Bottoms_01.png)
    bot = load_rgba(UV / "AvatarSample_C" / "18_M00_008_01_Bottoms_01.png")
    barr = np.asarray(bot, dtype=np.float32) / 255.0
    blum = 0.299 * barr[..., 0] + 0.587 * barr[..., 1] + 0.114 * barr[..., 2]
    # Lift dark cargo black into clean muted slate-blue denim (#4E637B -> #6E859E)
    bl = np.clip(blum / max(0.35, np.percentile(blum[barr[..., 3] > 0.1], 95)), 0.0, 1.0)[..., None]
    slate_lo = np.array([62, 80, 102], dtype=np.float32) / 255.0
    slate_hi = np.array([116, 138, 162], dtype=np.float32) / 255.0
    bot_rgb = slate_lo * (1.0 - bl) + slate_hi * bl
    Image.fromarray((np.concatenate([bot_rgb, barr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "bottoms_slate.png")

    # 3. CLEAN OFF-WHITE CANVAS SNEAKERS (19_M00_007_01_Shoes_01.png)
    sh = load_rgba(UV / "AvatarSample_C" / "19_M00_007_01_Shoes_01.png")
    sarr = np.asarray(sh, dtype=np.float32) / 255.0
    slum = 0.299 * sarr[..., 0] + 0.587 * sarr[..., 1] + 0.114 * sarr[..., 2]
    sl = np.clip(slum / max(0.35, np.percentile(slum[sarr[..., 3] > 0.1], 95)), 0.0, 1.0)[..., None]
    sn_lo = np.array([196, 188, 176], dtype=np.float32) / 255.0
    sn_hi = np.array([248, 245, 239], dtype=np.float32) / 255.0
    sh_rgb = sn_lo * (1.0 - sl) + sn_hi * sl
    Image.fromarray((np.concatenate([sh_rgb, sarr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "shoes_sneakers.png")

    # 4. SOFT WARM CHESTNUT-BROWN HAIR + WARM BROWN EYES + CLEAN BARE HANDS (remove black fingerless gloves!)
    tint_grayscale_hair(UV / "AvatarSample_C" / "20_F00_000_Hair_00.png", (62, 42, 32), (104, 72, 54), (154, 114, 86), d_out / "hair_brown.png")
    recolor_iris(UV / "AvatarSample_C" / "05_M00_000_00_EyeIris_00.png", (64, 42, 28), (156, 108, 72), d_out / "iris_warmbrown.png")
    # Remove dark sporty fingerless gloves painted on AvatarSample_C/15_M00_000_00_Body_00.png
    lb = load_rgba(UV / "AvatarSample_C" / "15_M00_000_00_Body_00.png")
    lbarr = np.asarray(lb, dtype=np.float32) / 255.0
    lblum = 0.299 * lbarr[..., 0] + 0.587 * lbarr[..., 1] + 0.114 * lbarr[..., 2]
    # Sample healthy skin color from upper chest/arms (bright skin pixels)
    skin_pix = lbarr[(lblum > 0.65) & (lbarr[..., 3] > 0.8), :3]
    mean_skin = np.median(skin_pix, axis=0) if len(skin_pix) > 100 else np.array([0.96, 0.84, 0.77], dtype=np.float32)
    # Replace dark glove/sock areas on body map with clean matching warm skin!
    dark_cloth = (lblum < 0.45) & (lbarr[..., 3] > 0.3)
    clean_body = np.where(dark_cloth[..., None], mean_skin * 0.96, lbarr[..., :3])
    Image.fromarray((np.concatenate([np.clip(clean_body, 0, 1), lbarr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "body_clean.png")
    print("OK Lin Yu textures built.")


def build_guchuan_textures():
    """Paint Gu Chuan's crisp white Oxford shirt + heather-grey vest + deep-navy tie,
    charcoal dress pants, mahogany shoes, jet-black sleek hair, warmer mature wheat skin & deep ink eyes."""
    d_out = OUT / "guchuan"

    # 1. CRISP WHITE OXFORD SHIRT + DOVE-GREY MERINO VEST (Sakurada_Fumiriya/18_M00_001_Tops_01.png)
    orig = load_rgba(UV / "Sakurada_Fumiriya" / "18_M00_001_Tops_01.png")
    W, H = orig.size
    oarr = np.asarray(orig, dtype=np.float32) / 255.0
    olum = 0.299 * oarr[..., 0] + 0.587 * oarr[..., 1] + 0.114 * oarr[..., 2]
    ys, xs = np.mgrid[0:H, 0:W]

    # Top ~36% (and collar V down to y=990 in center x=850..1195) is white shirt; lower body is V-neck vest
    # Detect bright/bluish shirt pixels vs dark navy vest pixels directly from original!
    is_shirt = (ys < int(H * 0.365)) | ((ys < int(H * 0.51)) & (xs > int(W * 0.41)) & (xs < int(W * 0.59)) & ((oarr[..., 2] > 0.48) | (olum > 0.45)))

    # Crisp warm white Oxford shirt (#E3E7EE -> #FAFBFD, clean neutral shading, NO purple-blue!)
    shirt_t = np.clip((olum - 0.15) / 0.80, 0.0, 1.0)[..., None]
    shirt_rgb = (np.array([212, 218, 226]) / 255.0) * (1.0 - shirt_t) + (np.array([250, 251, 253]) / 255.0) * shirt_t

    # Refined warm dove-grey knit sweater vest (#78808C -> #C4CBD4)
    vest_t = np.clip((olum - 0.10) / 0.42, 0.0, 1.0)[..., None]
    vest_rgb = (np.array([104, 110, 120]) / 255.0) * (1.0 - vest_t) + (np.array([190, 196, 206]) / 255.0) * vest_t

    out_rgb = np.where(is_shirt[..., None], shirt_rgb, vest_rgb)
    # Hide flared short-sleeve wings (x < 31% or x > 69% in top 36.5%) so they never clip through Gu Chuan's long wool coat sleeves!
    out_alpha = oarr[..., 3].copy()
    short_sleeve_mask = (ys < int(H * 0.365)) & ((xs < int(W * 0.31)) | (xs > int(W * 0.69)))
    out_alpha[short_sleeve_mask] = 0.0
    Image.fromarray((np.concatenate([np.clip(out_rgb, 0, 1), out_alpha[..., None]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "tops_shirt_vest.png")

    # 2. DEEP SLATE-NAVY SILK NECKTIE (19_M00_001_Accessory_01.png)
    acc = load_rgba(UV / "Sakurada_Fumiriya" / "19_M00_001_Accessory_01.png")
    aarr = np.asarray(acc, dtype=np.float32) / 255.0
    alum = 0.299 * aarr[..., 0] + 0.587 * aarr[..., 1] + 0.114 * aarr[..., 2]
    at = np.clip(alum, 0.0, 1.0)[..., None]
    tie_rgb = (np.array([22, 34, 54]) / 255.0) * (1.0 - at) + (np.array([56, 78, 108]) / 255.0) * at
    Image.fromarray((np.concatenate([tie_rgb, aarr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "tie_navy.png")

    # 3. CHARCOAL DRESS TROUSERS (20_M00_001_Bottoms_01.png)
    bot = load_rgba(UV / "Sakurada_Fumiriya" / "20_M00_001_Bottoms_01.png")
    barr = np.asarray(bot, dtype=np.float32) / 255.0
    blum = 0.299 * barr[..., 0] + 0.587 * barr[..., 1] + 0.114 * barr[..., 2]
    bt = np.clip(blum / 0.55, 0.0, 1.0)[..., None]
    b_rgb = (np.array([34, 34, 38]) / 255.0) * (1.0 - bt) + (np.array([64, 66, 74]) / 255.0) * bt
    Image.fromarray((np.concatenate([b_rgb, barr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "bottoms_charcoal.png")

    # 4. POLISHED DARK MAHOGANY LEATHER SHOES (21_M00_001_Shoes_01.png)
    sh = load_rgba(UV / "Sakurada_Fumiriya" / "21_M00_001_Shoes_01.png")
    sarr = np.asarray(sh, dtype=np.float32) / 255.0
    slum = 0.299 * sarr[..., 0] + 0.587 * sarr[..., 1] + 0.114 * sarr[..., 2]
    st = np.clip(slum / 0.55, 0.0, 1.0)[..., None]
    sh_rgb = (np.array([52, 28, 20]) / 255.0) * (1.0 - st) + (np.array([108, 62, 44]) / 255.0) * st
    Image.fromarray((np.concatenate([sh_rgb, sarr[..., 3:4]], axis=-1) * 255).astype(np.uint8), "RGBA").save(d_out / "shoes_mahogany.png")

    # 5. SLEEK JET-BLACK HAIR (HairSample_Male/20_F00_000_Hair_00.png + Sakurada HairBack)
    tint_grayscale_hair(UV / "HairSample_Male" / "20_F00_000_Hair_00.png", (18, 22, 30), (34, 40, 52), (76, 86, 108), d_out / "hair_jetblack.png")
    tint_grayscale_hair(UV / "Sakurada_Fumiriya" / "22_M00_000_HairBack_00.png", (18, 22, 30), (34, 40, 52), (72, 82, 102), d_out / "hair_back_black.png")

    # 6. MATURE WARMER WHEAT SKIN + DEEP CALM INK-CHARCOAL EYES + THICK DARK BROWS
    adjust_skin(UV / "Sakurada_Fumiriya" / "09_M00_000_Face_00.png", (242, 214, 190), 0.72, d_out / "face_wheat.png")
    adjust_skin(UV / "Sakurada_Fumiriya" / "16_M00_001_Body_00.png", (242, 214, 190), 0.72, d_out / "body_wheat.png")
    recolor_iris(UV / "Sakurada_Fumiriya" / "06_M00_000_EyeIris_00.png", (22, 22, 26), (72, 68, 76), d_out / "iris_ink.png")
    tint_grayscale_hair(UV / "Sakurada_Fumiriya" / "00_M00_000_FaceBrow_00.png", (20, 22, 28), (32, 36, 44), (50, 54, 64), d_out / "brow_black.png")
    print("OK Gu Chuan textures built.")


if __name__ == "__main__":
    build_suqing_textures()
    build_linyu_textures()
    build_guchuan_textures()
    print("ALL CUSTOM CAST TEXTURES COMPLETE!")
