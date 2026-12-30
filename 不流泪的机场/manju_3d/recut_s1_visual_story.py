#!/usr/bin/env python3
"""
Song #1 (不流泪的机场) — Pure-Visual Storytelling Director's Edition (v4)
100% CPU-only FFmpeg + animated split-screen compositing (zero GPU impact on Song #2).

Core Pure-Visual Storytelling Upgrades (ZERO explanatory SceneTag text needed!):
1. COLD-OPEN COUPLE HOOK (0:04-0:08): Opens on golden airport sunset (title ONLY: "不流泪的机场"),
   then immediately flashes a warm golden-hour close-up of Ye Lan straightening Captain Chen Yu's
   pilot tie & smiling tenderly into his eyes -> viewer INSTANTLY knows they are lovers in 4 seconds!
2. ANIMATED SPLIT-SCREEN RACE TO THE GATE (0:14-0:26.5):
   Left panel: Ye Lan capping hot coffee & rushing through sunlit glass corridor (M04->M05->M06)
   Right panel: Captain Chen Yu striding toward his boarding gate checking his watch (M07)
   At 26.50s (exact first lyric beat!), the split screen WIPES OPEN into full-screen M08 as she catches up
   and hands him the hot coffee tumbler!
3. TOWER <-> COCKPIT PARALLEL SPLIT-SCREENS (Act 2: 01:12-01:48):
   Visually links Ye Lan guiding radar on the ground (Left) with Captain Chen Yu flying in the starry night
   cockpit drinking from the EXACT silver-wing tumbler she gave him (Right) -> unmistakable ATC-Pilot link!
4. TWO-CITIES LONELY NIGHT SPLIT-SCREEN (02:08-02:20):
   Eliminates the confusing hotel jump by pairing Chen Yu exhausted in his rainy foreign hotel (Left)
   with Ye Lan keeping solitary night vigil in the tower back home (Right)!
5. STORM CLIMAX RADIO-GUIDANCE SPLIT-SCREEN (03:42-03:54):
   Left panel: Ye Lan gripping the ATC radio handset guiding him through blinding lightning (M62->S04->S05)
   Right panel: Captain Chen Yu fighting the cockpit yoke with the swaying silver-wing tumbler (S01->S07)
   -> snaps to full-screen touchdown explosion & radiant golden sunrise reunion callback!
6. ZERO explanatory SceneTags, ZERO "AI 漫剧" subtitle — ONLY clean "不流泪的机场" title + synced lyrics!
"""
import json
import subprocess
import time
from pathlib import Path
from PIL import Image, ImageDraw

SONG_DIR = Path("/root/.gemini/antigravity/scratch/ai-mv-studio/不流泪的机场")
WORK_DIR = SONG_DIR / "manju_3d"
CLIP_DIR = WORK_DIR / "clips"
KF_DIR = WORK_DIR / "keyframes"
OUT_DIR = WORK_DIR / "out"
SEG_DIR = OUT_DIR / "_v4_segs"
AUDIO_PATH = SONG_DIR / "audio" / "song_master.mp3"
EXPORT_LINK = Path("/root/.gemini/antigravity/scratch/ai-mv-studio/exports/01_buliulei_de_jichang_1080p.mp4")

FPS = 24
XFADE_DUR = 0.45

GRADES = {
    "sunset": "eq=contrast=1.04:saturation=1.08:brightness=0.01,colorbalance=rs=0.035:gs=0.01:bs=-0.03,vignette=angle=PI/7",
    "memory": "eq=contrast=1.02:saturation=1.12:brightness=0.025,colorbalance=rs=0.06:gs=0.025:bs=-0.045,vignette=angle=PI/5.2",
    "night":  "eq=contrast=1.05:saturation=1.04:brightness=0.00,colorbalance=rs=-0.02:gs=0.00:bs=0.035,vignette=angle=PI/7",
    "storm":  "eq=contrast=1.07:saturation=1.02:brightness=-0.01,colorbalance=rs=-0.025:gs=0.005:bs=0.045,vignette=angle=PI/6.5",
    "dawn":   "eq=contrast=1.04:saturation=1.09:brightness=0.015,colorbalance=rs=0.045:gs=0.02:bs=-0.035,vignette=angle=PI/7.5",
}


def probe_dur(p: Path) -> float:
    return float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(p)]
        ).decode().strip()
    )


def ass_time(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def make_kenburns_seg(kf_png: Path, out_mp4: Path, dur: float, grade: str, mode: str = "zoom_in"):
    frames = max(12, int(round(dur * FPS)))
    if mode == "climb_right":
        zp = f"zoompan=z='1.02+0.08*on/{frames}':x='(iw-iw/zoom)*0.35+(iw-iw/zoom)*0.45*on/{frames}':y='(ih-ih/zoom)*0.65-(ih-ih/zoom)*0.35*on/{frames}':d={frames}:s=1920x1080:fps={FPS}"
    elif mode == "pan_glide":
        zp = f"zoompan=z='1.06+0.05*on/{frames}':x='(iw-iw/zoom)*0.25+(iw-iw/zoom)*0.50*on/{frames}':y='(ih-ih/zoom)*0.50':d={frames}:s=1920x1080:fps={FPS}"
    elif mode == "descent_push":
        zp = f"zoompan=z='1.0+0.10*on/{frames}':x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)*0.42+(ih-ih/zoom)*0.16*on/{frames}':d={frames}:s=1920x1080:fps={FPS}"
    else:
        zp = f"zoompan=z='1+0.09*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1920x1080:fps={FPS}"
    vf = (
        f"scale=2400:1350:force_original_aspect_ratio=increase,crop=2400:1350,"
        f"{zp},unsharp=5:5:0.45:5:5:0.0,{GRADES[grade]},setsar=1,format=yuv420p"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", str(kf_png),
         "-vf", vf, "-t", f"{dur:.3f}", "-r", str(FPS),
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(out_mp4)],
        check=True,
    )


def make_video_seg(src_mp4: Path, out_mp4: Path, t0: float, t1: float, out_dur: float, grade: str, crop: str | None = None):
    avail = max(0.4, t1 - t0)
    parts = [f"trim=start={t0:.3f}:end={t1:.3f}", "setpts=PTS-STARTPTS"]
    if abs(out_dur - avail) > 0.03:
        parts.append(f"setpts=PTS*{out_dur / avail:.6f}")
    if crop:
        parts.append(crop)
    parts.extend([
        f"fps={FPS}",
        "scale=1920:1080:flags=lanczos",
        "unsharp=5:5:0.45:5:5:0.0",
        GRADES[grade],
        "setsar=1",
        "format=yuv420p",
    ])
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(src_mp4),
         "-vf", ",".join(parts), "-t", f"{out_dur:.3f}", "-r", str(FPS),
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(out_mp4)],
        check=True,
    )


def make_split_seg(
    left_spec: tuple, right_spec: tuple, out_mp4: Path, out_dur: float,
    left_grade: str, right_grade: str, border_color: str = "0x10141C"
):
    """
    Cinema 1920x1080 dual-panel vertical split-screen (Left 956x1080 | 8px matte divider | Right 956x1080).
    Each side spec = (sid, t0, t1, x_bias) where x_bias in [0..1] centers the subject cleanly in the 956x1080 crop!
    """
    lsid, lt0, lt1, lxb = left_spec
    rsid, rt0, rt1, rxb = right_spec
    lav = max(0.4, lt1 - lt0)
    rav = max(0.4, rt1 - rt0)
    lfac = out_dur / lav
    rfac = out_dur / rav

    # Scale each 16:9 clip to height 1080 (width 1920), then crop clean 956x1080 centered on subject (x_bias)
    lx = int(round((1920 - 956) * lxb))
    rx = int(round((1920 - 956) * rxb))

    fc = (
        f"[0:v]trim=start={lt0:.3f}:end={lt1:.3f},setpts=PTS-STARTPTS,setpts=PTS*{lfac:.6f},"
        f"fps={FPS},scale=1920:1080:flags=lanczos,crop=956:1080:{lx}:0,"
        f"unsharp=5:5:0.45:5:5:0.0,{GRADES[left_grade]},setsar=1[L];"
        f"[1:v]trim=start={rt0:.3f}:end={rt1:.3f},setpts=PTS-STARTPTS,setpts=PTS*{rfac:.6f},"
        f"fps={FPS},scale=1920:1080:flags=lanczos,crop=956:1080:{rx}:0,"
        f"unsharp=5:5:0.45:5:5:0.0,{GRADES[right_grade]},setsar=1[R];"
        f"color=c={border_color}:s=8x1080:r={FPS}:d={out_dur:.3f}[DIV];"
        f"[L][DIV][R]hstack=inputs=3,format=yuv420p[V]"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error",
         "-i", str(CLIP_DIR / f"{lsid}.mp4"),
         "-i", str(CLIP_DIR / f"{rsid}.mp4"),
         "-filter_complex", fc, "-map", "[V]",
         "-t", f"{out_dur:.3f}", "-r", str(FPS),
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(out_mp4)],
        check=True,
    )


def main():
    t_start = time.time()
    audio_dur = probe_dur(AUDIO_PATH)
    lyrics = json.loads((WORK_DIR / "verified_full_lyrics.json").read_text(encoding="utf-8"))

    # Visual Storytelling Master Edit List:
    # ("vid", sid, t0, t1, out_dur, trans, grade, crop_or_none)
    # ("kb",  sid, 0,  0,  out_dur, trans, grade, kb_mode)
    # ("spl", (lsid, lt0, lt1, lxb), (rsid, rt0, rt1, rxb), out_dur, trans, (lgrade, rgrade), label)
    plan = [
        # === COLD OPEN: ESTABLISH AIRPORT + LOVERS IMMEDIATELY (0.0s -> 14.5s) ===
        ("vid", "M01", 0.05, 4.35, 4.30, "cut",      "sunset", None),  # Golden sunset airport + clean title "不流泪的机场"
        ("vid", "M10", 0.40, 3.60, 3.40, "dissolve", "memory", None),  # WARM COUPLE HOOK: Ye Lan straightening Captain Chen Yu's tie & smiling -> instantly establishes they are lovers!
        ("vid", "M02", 0.20, 3.80, 3.55, "dissolve", "sunset", None),  # Push-in to 360 ATC tower
        ("vid", "M03", 0.05, 3.65, 3.60, "cut",      "sunset", None),  # Ye Lan checks watch, removes headset, rushes out of tower!

        # === ANIMATED SPLIT-SCREEN RACE TO CATCH HIS FLIGHT (13.95s -> 26.50s!) ===
        # Left: Ye Lan prepares coffee & races down corridor | Right: Chen Yu strides toward boarding gate checking watch!
        ("spl", ("M04", 0.05, 3.65, 0.50), ("M07", 0.05, 3.65, 0.50), 3.60, "cut", ("sunset", "sunset"), "race1"),
        ("spl", ("M05", 0.05, 2.45, 0.50), ("M07", 0.80, 3.40, 0.50), 3.00, "cut", ("sunset", "sunset"), "race2"),
        ("spl", ("M06", 0.05, 2.55, 0.50), ("M07", 1.50, 3.70, 0.50), 3.10, "cut", ("sunset", "sunset"), "race3"),
        ("vid", "M06", 0.05, 2.55, 2.85, "cut",      "sunset", None),  # Breaks out of split-screen running up right to him!

        # === FULL-SCREEN REUNION & FAREWELL AT GATE (26.50s EXACTLY ON FIRST LYRIC!) ===
        ("vid", "M08", 0.05, 1.85, 2.30, "wipe",     "sunset", None),  # Wipes open into full-screen: hands him hot coffee!
        ("vid", "M09", 0.05, 3.65, 3.60, "cut",      "sunset", None),  # Close-up: hands clasp over silver-wing tumbler
        ("vid", "M10", 0.05, 3.65, 3.60, "cut",      "sunset", None),  # Straightens his tie, hides unshed tears
        ("vid", "M11", 0.05, 2.30, 2.55, "cut",      "sunset", None),  # Brave smile urging him toward boarding gate
        ("vid", "M12", 0.05, 3.65, 3.60, "cut",      "sunset", None),  # Chen Yu walks away down boarding tunnel
        ("vid", "M13", 0.05, 2.85, 3.10, "cut",      "sunset", "crop=iw*0.74:ih*0.74:0:ih*0.08"),  # Look-back promise (cropped dry!)
        ("vid", "M14", 0.05, 1.25, 1.80, "cut",      "sunset", None),  # Ye Lan waving behind glass (100% dry!)
        ("vid", "M15", 1.90, 3.60, 2.25, "dissolve", "sunset", "crop=iw*0.78:ih*0.78:iw*0.08:ih*0.08"),  # Secretly wiping tear
        ("vid", "M16", 0.05, 3.65, 3.60, "cut",      "sunset", None),  # Returns up glass stairs to tower
        ("vid", "M17", 0.05, 3.65, 3.60, "cut",      "night",  None),  # Puts ATC headset back on at console
        ("vid", "M18", 0.05, 1.85, 2.35, "cut",      "sunset", None),  # Chen Yu in cockpit throttling up (100% dry!)
        ("kb",  "M19", 0.00, 0.00, 4.10, "cut",      "sunset", "climb_right"),  # 1080p dry jet takeoff climb
        ("vid", "M20", 0.05, 4.35, 4.30, "dissolve", "night",  None),  # Ye Lan watches HIS jet streak across dusk sky!

        # === ACT 2: TOWER <-> COCKPIT PARALLEL NIGHT SHIFT (66.3s -> 112.5s) ===
        ("vid", "M21", 0.05, 3.65, 3.60, "cut",      "night",  None),  # Ye Lan focused at night radar
        ("vid", "M23", 0.05, 3.65, 3.60, "cut",      "night",  None),  # Spotless glowing green flight track on radar
        # PARALLEL SPLIT-SCREEN A: Left = Ye Lan tracking radar in tower | Right = Chen Yu flying in starry cockpit!
        ("spl", ("M21", 0.20, 3.60, 0.45), ("M26", 0.05, 1.85, 0.50), 3.60, "cut", ("night", "night"), "atc_link1"),
        ("spl", ("M22", 0.05, 1.35, 0.45), ("M27", 0.05, 1.35, 0.50), 3.20, "cut", ("night", "night"), "atc_link2"),
        ("kb",  "M25", 0.00, 0.00, 3.80, "dissolve", "night",  "pan_glide"),  # High-altitude cruise above moonlit clouds
        ("vid", "M28", 0.05, 4.25, 4.20, "cut",      "night",  None),  # Chen Yu sipping her warm black coffee above stars
        ("vid", "M30", 0.05, 3.65, 3.60, "cut",      "night",  None),  # Ye Lan pouring warm herbal tea back in tower
        # PARALLEL SPLIT-SCREEN B: Left = Ye Lan gazing up at starry night sky | Right = Chen Yu gazing out at same starry sky!
        ("spl", ("M31", 0.05, 3.65, 0.52), ("M28", 0.40, 4.20, 0.50), 4.00, "dissolve", ("night", "night"), "same_sky"),
        ("vid", "M24", 0.05, 4.15, 4.10, "cut",      "night",  None),  # Ye Lan quiet silhouette by night glass
        ("vid", "M29", 0.05, 1.35, 2.00, "cut",      "night",  None),  # Chen Yu calm gaze over cloud sea
        ("vid", "M31", 0.20, 3.65, 3.45, "cut",      "night",  None),  # Ye Lan's gentle longing gaze
        ("kb",  "M32", 0.00, 0.00, 3.90, "cut",      "night",  "descent_push"),  # Jet descending over foreign night city lights

        # === ACT 3A: FOREIGN RAINY LAYOVER & DISTANCE SPLIT-SCREEN (109.5s -> 141.5s) ===
        ("vid", "M33", 0.05, 3.65, 3.60, "dissolve", "storm",  None),  # Rain starts cleanly ONLY HERE in foreign city!
        ("vid", "M34", 0.05, 3.65, 3.60, "cut",      "storm",  None),  # Chen Yu steps out into pouring foreign rain
        ("vid", "M35", 0.05, 3.55, 3.50, "dissolve", "storm",  None),  # Rainy car window bokeh
        ("vid", "M36", 0.05, 3.65, 3.60, "cut",      "storm",  None),  # Exhausted resting head in car
        ("vid", "M37", 0.05, 3.65, 3.60, "cut",      "night",  None),  # Enters lonely dim foreign hotel room
        # TWO-CITIES LONELY NIGHT SPLIT-SCREEN: Left = Chen Yu exhausted in foreign hotel | Right = Ye Lan alone at home tower!
        ("spl", ("M38", 0.05, 2.55, 0.48), ("M24", 0.20, 4.00, 0.45), 3.60, "cut", ("night", "night"), "distance1"),
        ("spl", ("M39", 0.05, 2.30, 0.55), ("M23", 0.20, 3.50, 0.50), 3.20, "cut", ("night", "night"), "distance2"),
        ("vid", "M40", 0.05, 3.65, 3.60, "cut",      "night",  None),  # Draws hotel blackout curtains against jetlag

        # === ACT 3B: RETURN FLIGHT INTO VIOLENT TYPHOON STORM (137.0s -> 247.5s) ===
        ("vid", "M41", 0.05, 3.60, 3.55, "dissolve", "storm",  None),
        ("vid", "M42", 0.05, 3.60, 3.55, "dissolve", "storm",  None),  # Red typhoon warning on radar!
        ("vid", "M43", 0.05, 3.65, 3.60, "cut",      "storm",  None),  # Ye Lan shocked seeing storm cell
        ("vid", "M44", 0.05, 3.65, 3.60, "cut",      "storm",  None),  # Chen Yu cockpit hits turbulence
        ("vid", "M45", 0.05, 3.65, 3.60, "cut",      "storm",  None),
        ("vid", "M46", 0.05, 3.45, 3.40, "cut",      "storm",  None),
        ("vid", "M47", 0.05, 3.65, 3.60, "cut",      "storm",  None),  # Fixed spotless M47
        ("vid", "M48", 0.05, 3.55, 3.50, "cut",      "storm",  None),
        ("vid", "M49", 0.05, 3.60, 3.55, "cut",      "storm",  None),
        ("vid", "M50", 0.05, 3.60, 3.55, "cut",      "storm",  None),
        ("vid", "M51", 0.05, 3.65, 3.60, "cut",      "storm",  None),
        ("vid", "M52", 0.05, 3.60, 3.55, "cut",      "storm",  None),
        ("vid", "M53", 0.05, 3.60, 3.55, "cut",      "storm",  None),
        ("vid", "M54", 0.05, 3.65, 3.60, "cut",      "storm",  None),
        ("vid", "M55", 0.05, 3.65, 3.60, "cut",      "storm",  None),
        ("vid", "M56", 0.05, 3.65, 3.60, "cut",      "storm",  None),
        ("vid", "M57", 0.05, 3.70, 3.65, "cut",      "storm",  None),
        ("vid", "M58", 0.05, 3.65, 3.60, "cut",      "storm",  None),
        ("vid", "M59", 0.05, 1.85, 2.35, "dissolve", "memory", None),  # Warm sunlit memory flash in middle of storm!
        ("vid", "M60", 0.05, 3.65, 3.60, "cut",      "storm",  None),  # Fixed spotless M60
        ("vid", "M61", 0.05, 3.65, 3.60, "cut",      "storm",  None),  # Fixed spotless M61
        ("vid", "M62", 0.05, 3.70, 3.65, "cut",      "storm",  None),  # Ye Lan seizes radio handset
        ("vid", "M63", 0.05, 3.85, 3.80, "cut",      "storm",  None),  # Jet breaks through black storm clouds
        # CLIMAX RADIO-GUIDANCE SPLIT-SCREEN (right on Final Chorus peak!):
        # Left = Ye Lan gripping radio handset guiding him down | Right = Chen Yu gripping cockpit yoke!
        ("spl", ("S04", 0.05, 3.50, 0.50), ("S01", 0.05, 3.55, 0.52), 3.65, "cut", ("storm", "storm"), "climax_link1"),
        ("vid", "S02", 0.05, 2.95, 2.90, "cut",      "storm",  None),  # Silver wing charm on her tumbler trembling in cockpit!
        ("vid", "S03", 0.05, 3.50, 3.45, "cut",      "storm",  None),  # Ye Lan tracking red radar descent
        ("spl", ("S05", 0.05, 3.55, 0.52), ("S07", 0.05, 3.25, 0.52), 3.70, "cut", ("storm", "storm"), "climax_link2"),
        ("vid", "S05", 0.30, 3.60, 3.30, "cut",      "storm",  None),  # Ye Lan emotional voice close-up (spotless!)
        ("vid", "S06", 0.05, 3.50, 3.45, "cut",      "storm",  None),  # Runway lights glowing ahead in pouring storm!
        ("vid", "S07", 0.05, 3.30, 3.25, "cut",      "storm",  None),  # Chen Yu final flare eyes locked on runway
        ("vid", "S08", 0.05, 3.60, 3.55, "cut",      "storm",  None),  # Touchdown massive water spray!
        ("vid", "S09", 0.05, 3.35, 3.30, "cut",      "storm",  None),  # Ye Lan closes eyes exhaling relief

        # === ACT 4: RADIANT GOLDEN DAWN REUNION CALLBACK (247.5s -> 288.03s) ===
        ("vid", "S10", 0.05, 3.05, 3.00, "dissolve", "dawn",   None),  # Storm clears -> golden sunrise shines on Ye Lan!
        ("vid", "S11", 0.05, 3.35, 3.30, "dissolve", "dawn",   None),  # Chen Yu stands on sunlit tarmac looking up at tower
        ("vid", "S12", 0.05, 3.15, 3.10, "cut",      "dawn",   None),  # Ye Lan rips off headset beaming with joy
        ("vid", "S13", 0.05, 3.15, 3.10, "cut",      "dawn",   None),  # Visual callback: running down sunlit jetbridge!
        ("vid", "S14", 0.05, 3.15, 3.10, "cut",      "dawn",   None),  # Chen Yu turns with radiant smile
        ("vid", "S15", 0.05, 3.25, 3.20, "cut",      "dawn",   None),  # Iconic palm-to-palm through golden sunrise glass!
        ("vid", "S16", 0.05, 3.25, 3.20, "cut",      "dawn",   None),  # Tears of joy sparkling in sunrise
        ("vid", "M64", 0.05, 4.15, 4.10, "cut",      "dawn",   None),  # Stepping together into golden morning light
        ("vid", "M65", 0.05, 4.15, 4.10, "cut",      "dawn",   None),  # Warm tender dawn embrace
        ("vid", "M66", 0.05, 2.30, 2.65, "cut",      "dawn",   None),  # Silver wing charm on suitcase (100% dry!)
        ("vid", "M67", 0.05, 4.25, 4.20, "cut",      "dawn",   None),  # Shoulders together watching airport wake up
        ("vid", "M68", 0.05, 4.95, 4.90, "dissolve", "dawn",   None),  # Grand golden sunrise aerial farewell!
    ]

    # Normalize into uniform list of dicts so duration & transition math is crystal clear
    def get_dur(x): return x[3] if x[0] == "spl" else x[4]
    def get_tr(x):  return x[4] if x[0] == "spl" else x[5]
    def set_dur(x, v):
        it = list(x)
        if it[0] == "spl": it[3] = v
        else: it[4] = v
        return tuple(it)

    # Compute exact net duration & lock to master audio (288.03s)
    xf_types = {"dissolve", "wipe"}
    xf_cnt = sum(1 for x in plan[1:] if get_tr(x) in xf_types)
    net = sum(get_dur(x) for x in plan) - xf_cnt * XFADE_DUR
    diff = audio_dur - net
    print(f"Plan items={len(plan)}, xfades={xf_cnt}, net={net:.2f}s, audio={audio_dur:.2f}s, diff={diff:+.2f}s", flush=True)
    # Spread diff gently across clean long clips
    adj_idxs = [i for i, x in enumerate(plan) if x[0] == "vid" and x[1] in ("M24", "M44", "M54", "M64", "M65", "M67", "M68")]
    per = diff / max(1, len(adj_idxs))
    for k in adj_idxs:
        plan[k] = set_dur(plan[k], round(max(2.4, get_dur(plan[k]) + per), 2))

    t = 0.0
    for idx, x in enumerate(plan):
        tr = get_tr(x)
        d = get_dur(x)
        if idx > 0 and tr in xf_types:
            t -= XFADE_DUR
        lbl = x[6] if x[0] == "spl" else x[1]
        if x[0] == "spl" or lbl in ("M01", "M10", "M08", "M20", "M33", "M42", "S06", "S10", "M68"):
            print(f"  #{idx+1:02d} {x[0]:3s} {str(lbl):12s} @ {t:6.2f}s (dur={d:.2f}s, tr={tr})", flush=True)
        t += d
    print(f"Locked total duration: {t:.2f}s (audio={audio_dur:.2f}s)", flush=True)

    # 1. Write PURE CINEMA ASS: ONLY clean title "不流泪的机场" + synced lyrics (ZERO explanatory SceneTags!)
    ass_path = OUT_DIR / "lyrics_v4.ass"
    ass_lines = ["""[Script Info]
Title: 不流泪的机场
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Noto Serif CJK SC,48,&H00FFFFFF,&H000000FF,&H400A101C,&H8004060A,0,0,0,0,100,100,3.5,0,1,2.6,1.6,2,80,80,52,1
Style: Title,Noto Serif CJK SC,86,&H00FFFBF2,&H000000FF,&H5010141C,&H80080A0E,1,0,0,0,100,100,18,0,1,2.8,2.8,5,80,80,40,1
Style: EndTitle,Noto Serif CJK SC,42,&H20FFFBF2,&H000000FF,&H5010141C,&H80080A0E,0,0,0,0,100,100,12,0,1,2.0,1.8,5,80,80,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""]
    ass_lines.append(f"Dialogue: 0,{ass_time(1.0)},{ass_time(4.4)},Title,,0,0,0,,{{\\fad(700,900)\\pos(960,520)}}不流泪的机场")
    for l0, l1, txt in lyrics:
        ass_lines.append(f"Dialogue: 0,{ass_time(float(l0))},{ass_time(float(l1))},Lyric,,0,0,0,,{{\\fad(140,160)}}{txt}")
    ass_lines.append(f"Dialogue: 0,{ass_time(audio_dur - 6.8)},{ass_time(audio_dur - 1.2)},EndTitle,,0,0,0,,{{\\fad(900,1200)\\pos(960,540)}}不流泪的机场")
    ass_path.write_text("\n".join(ass_lines) + "\n", encoding="utf-8")

    # 2. Render all 1080p graded segments (normal + Ken Burns + animated split-screens)
    if SEG_DIR.exists():
        for f in SEG_DIR.glob("*.mp4"):
            f.unlink()
    SEG_DIR.mkdir(parents=True, exist_ok=True)
    seg_info = []
    for idx, item in enumerate(plan):
        kind = item[0]
        if kind == "spl":
            _, lspec, rspec, dur, tr, (lg, rg), lbl = item
            seg_mp4 = SEG_DIR / f"{idx:03d}_spl_{lbl}.mp4"
            make_split_seg(lspec, rspec, seg_mp4, dur, lg, rg)
        elif kind == "kb":
            _, sid, _, _, dur, tr, grade, mode = item
            seg_mp4 = SEG_DIR / f"{idx:03d}_kb_{sid}.mp4"
            make_kenburns_seg(KF_DIR / f"{sid}.png", seg_mp4, dur, grade, mode=mode)
        else:
            _, sid, t0, t1, dur, tr, grade, crop = item
            seg_mp4 = SEG_DIR / f"{idx:03d}_{sid}.mp4"
            make_video_seg(CLIP_DIR / f"{sid}.mp4", seg_mp4, t0, t1, dur, grade, crop=crop)
        seg_info.append((seg_mp4, dur, tr))
    print(f"Rendered {len(seg_info)} visual-story segments in {time.time()-t_start:.1f}s", flush=True)

    # 3. Assemble xfade blocks (supports both smooth 'fade' dissolve and horizontal 'horzopen' wipe-open!)
    blocks = []
    cur = [seg_info[0]]
    for it in seg_info[1:]:
        if it[2] in xf_types:
            cur.append(it)
        else:
            blocks.append(cur)
            cur = [it]
    blocks.append(cur)

    block_mp4s = []
    for bi, blk in enumerate(blocks):
        if len(blk) == 1:
            block_mp4s.append(blk[0][0])
            continue
        b_out = SEG_DIR / f"_blk_{bi:03d}.mp4"
        cmd = ["ffmpeg", "-y", "-v", "error"]
        for p, _, _ in blk:
            cmd += ["-i", str(p)]
        fc = []
        acc_dur = blk[0][1]
        prev = "[0:v]"
        for j in range(1, len(blk)):
            off = max(0.1, acc_dur - XFADE_DUR)
            out_lbl = f"[v{j}]"
            xtype = "horzopen" if blk[j][2] == "wipe" else "fade"
            fc.append(f"{prev}[{j}:v]xfade=transition={xtype}:duration={XFADE_DUR:.3f}:offset={off:.3f}{out_lbl}")
            prev = out_lbl
            acc_dur = off + blk[j][1]
        cmd += [
            "-filter_complex", ";".join(fc), "-map", prev,
            "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(b_out)
        ]
        subprocess.run(cmd, check=True)
        block_mp4s.append(b_out)

    concat_txt = SEG_DIR / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in block_mp4s) + "\n", encoding="utf-8")
    raw_mp4 = SEG_DIR / "_raw.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(raw_mp4)],
        check=True,
    )

    # 4. Final Cinema Master Encode
    final_mp4 = OUT_DIR / "不流泪的机场_3D动态AI漫剧_4m48s_1080p.mp4"
    fade_out_st = max(0.0, audio_dur - 1.6)
    vf_final = f"fade=t=in:st=0:d=0.8,fade=t=out:st={fade_out_st:.2f}:d=1.6,ass={ass_path}"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(raw_mp4), "-i", str(AUDIO_PATH),
            "-map", "0:v:0", "-map", "1:a:0",
            "-vf", vf_final,
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "320k",
            "-movflags", "+faststart", "-shortest",
            str(final_mp4),
        ],
        check=True,
    )
    EXPORT_LINK.parent.mkdir(parents=True, exist_ok=True)
    if EXPORT_LINK.exists() or EXPORT_LINK.is_symlink():
        EXPORT_LINK.unlink()
    EXPORT_LINK.symlink_to(final_mp4)

    # 5. Build 32-frame visual verification sheets (covering every split-screen + act!)
    qc_dir = OUT_DIR / "_qc32_v4"
    qc_dir.mkdir(parents=True, exist_ok=True)
    final_dur = probe_dur(final_mp4)
    thumbs = []
    for k in range(32):
        ts = 2.5 + k * (final_dur - 5.0) / 31.0
        img_p = qc_dir / f"f_{k:02d}.jpg"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.2f}", "-i", str(final_mp4), "-frames:v", "1", "-q:v", "3", str(img_p)],
            check=True,
        )
        im = Image.open(img_p).resize((440, 248), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 120, 22], fill=(0, 0, 0))
        d.text((6, 4), f"{int(ts//60):02d}:{int(ts%60):02d} ({int(ts)}s)", fill=(255, 255, 0))
        thumbs.append(im)
    for part in range(2):
        sheet = Image.new("RGB", (4 * 440, 4 * 248), (12, 12, 16))
        for idx, im in enumerate(thumbs[part*16:(part+1)*16]):
            r, c = divmod(idx, 4)
            sheet.paste(im, (c * 440, r * 248))
        sheet.save(OUT_DIR / f"qc_v4_32f_part{part+1}.jpg", quality=90)
    mb = final_mp4.stat().st_size / (1024 * 1024)
    print(f"[DONE] Song 1 Pure-Visual v4 -> {final_mp4.name} ({final_dur:.2f}s, {mb:.2f} MB) in {time.time()-t_start:.1f}s", flush=True)


if __name__ == "__main__":
    main()
