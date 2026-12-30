#!/usr/bin/env python3
"""
Song #2 《可以不是你 · 把色彩还给自己》 Final 1080p Cinema MV Assembler (4:55 / 295.42s)
Uses the exact verified LRC timestamps from 张远 - 可以不是你.lrc + subtle 2021/2026 corner year stamps.
"""
from __future__ import annotations

import json
import re
import subprocess
import time
from pathlib import Path
from PIL import Image, ImageDraw

SONG_DIR = Path(__file__).resolve().parent
CLIP_DIR = SONG_DIR / "clips"
KF_DIR = SONG_DIR / "keyframes"
OUT_DIR = SONG_DIR / "out"
OUT_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_PATH = SONG_DIR / "audio" / "song_master.mp3"
LRC_PATH = SONG_DIR / "张远 - 可以不是你.lrc"
FINAL_MP4 = OUT_DIR / "可以不是你_3D电影版_4m55s_1080p.mp4"
ASS_PATH = OUT_DIR / "lyrics.ass"
QC_12_PATH = OUT_DIR / "qc_final_mv_12frames.jpg"

FPS = 24
XFADE = 0.70


def probe_dur(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(path)], text=True
    )
    return float(json.loads(out)["format"]["duration"])


def ass_time(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def parse_lrc(path: Path) -> list[tuple[float, float, str]]:
    raw_lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)", line.strip())
        if not m:
            continue
        ts = int(m.group(1)) * 60 + float(m.group(2))
        txt = m.group(3).strip()
        # Skip intro credit metadata before 18.0s
        if ts < 18.0 or not txt:
            continue
        raw_lines.append((ts, txt))
    lyrics: list[tuple[float, float, str]] = []
    for i, (t0, txt) in enumerate(raw_lines):
        nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 5.5
        t1 = min(nxt - 0.15, t0 + 6.5)
        lyrics.append((t0, max(t0 + 1.5, t1), txt))
    return lyrics


def write_ass(path: Path, lyrics: list[tuple[float, float, str]]) -> None:
    header = """[Script Info]
Title: 可以不是你 - AI 3D Cinema MV
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Noto Serif CJK SC,46,&H00F8F6F0,&H000000FF,&H7010141C,&H90080A0E,0,0,0,0,100,100,3.5,0,1,2.2,1.8,2,80,80,54,1
Style: Title,Noto Serif CJK SC,76,&H00FFFBF2,&H000000FF,&H5010141C,&H80080A0E,1,0,0,0,100,100,14,0,1,2.5,2.5,5,80,80,40,1
Style: SubTitle,Noto Sans CJK SC,28,&H30F0E8DC,&H000000FF,&H6010141C,&H80080A0E,0,0,0,0,100,100,6,0,1,1.6,1.2,5,80,80,40,1
Style: YearStamp,Noto Sans CJK SC,32,&H20F2EDE4,&H000000FF,&H7010141C,&H80080A0E,0,0,0,0,100,100,8,0,1,1.8,1.2,9,60,72,54,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    # Opening title card (00:03.5 - 00:12.5, finishes well before first lyric at 00:18.69)
    lines.append(r"Dialogue: 0,0:00:03.50,0:00:12.50,Title,,0,0,0,,{\fad(1200,1500)\pos(960,470)}可以不是你")
    lines.append(r"Dialogue: 0,0:00:04.70,0:00:12.00,SubTitle,,0,0,0,,{\fad(1000,1500)\pos(960,555)}张远  ·  3D 电影版 MV")
    # Minimalist in-world year stamps matching script Section 3.2 (2021 at V03, 2026 at V15)
    lines.append(r"Dialogue: 1,0:00:29.50,0:00:35.50,YearStamp,,0,0,0,,{\fad(600,800)}2021")
    lines.append(r"Dialogue: 1,0:03:20.00,0:03:26.00,YearStamp,,0,0,0,,{\fad(600,800)}2026")
    for t0, t1, txt in lyrics:
        lines.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Lyric,,0,0,0,,{{\\fad(200,200)}}{txt}")
    # Clean closing mark after final lyric (04:43.77-04:49)
    lines.append(r"Dialogue: 0,0:04:49.50,0:04:54.50,SubTitle,,0,0,0,,{\fad(1000,1400)\pos(960,540)}可以不是你  ·  终")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    t0 = time.time()
    audio_dur = probe_dur(AUDIO_PATH)
    print(f"Song #2 Master Audio: {AUDIO_PATH.name} ({audio_dur:.2f}s)", flush=True)
    lyrics = parse_lrc(LRC_PATH)
    print(f"Loaded {len(lyrics)} LRC lyric lines ({lyrics[0][0]:.2f}s .. {lyrics[-1][0]:.2f}s)", flush=True)

    # Beat-locked linear story timeline covering exact 295.42s (with 0.70s xfade overlaps)
    plan = [
        # (id, kind, src, start, raw, out_dur, kb_zoom)
        ("P_INTRO", "kb",   "V01.png", 0.0, 0.0, 12.5, "in"),   # 00:00.0 - 00:12.5 (Title 00:03.5-00:12.5)
        ("V01",     "clip", "V01.mp4", 0.1, 4.9, 10.0, ""),     # 00:11.8 - 00:21.8 (00:18.7 要不是一首老歌 落针!)
        ("V02",     "clip", "V02.mp4", 0.1, 4.9, 8.2,  ""),     # 00:21.1 - 00:29.3 (00:25.1 搓洗钴蓝颜料!)
        ("V03",     "clip", "V03.mp4", 0.1, 9.8, 12.2, ""),     # 00:28.6 - 00:40.8 (2021! 盖白布+前任摔门)
        ("V04",     "clip", "V04.mp4", 0.1, 4.9, 8.2,  ""),     # 00:40.1 - 00:48.3 (吹灭孤单蜡烛)
        ("V05",     "clip", "V05.mp4", 0.1, 9.8, 13.0, ""),     # 00:47.6 - 01:00.6 (00:50.7 把我还给自己 镜前剪发!)
        ("V06",     "clip", "V06.mp4", 0.1, 4.9, 6.2,  ""),     # 00:59.9 - 01:06.1 (推窗迎秋风)
        ("V07",     "clip", "V07.mp4", 0.1, 4.9, 5.2,  ""),     # 01:05.4 - 01:10.6 (扯飞防尘白布!)
        ("V08",     "clip", "V08.mp4", 0.1, 9.8, 18.0, ""),     # 01:09.9 - 01:27.9 (01:09.3 PEAK 1 副歌1 油画泼彩大笑!)
        ("V09",     "clip", "V09.mp4", 0.1, 4.9, 10.0, ""),     # 01:27.2 - 01:37.2 (厚涂油画波浪过渡真实大海)
        ("V10",     "clip", "V10.mp4", 0.1, 4.9, 12.0, ""),     # 01:36.5 - 01:48.5 (盛秋悬崖海边背画箱自由行走)
        ("P_COAST", "kb",   "V21.png", 0.0, 0.0, 14.5, "out"),  # 01:47.8 - 02:02.3 (间奏过渡: 绚烂海边画意)
        ("P_SEA",   "kb",   "V10.png", 0.0, 0.0, 13.0, "in"),   # 02:01.6 - 02:14.6 (02:00-02:13 间奏海风)
        ("V11",     "clip", "V11.mp4", 0.1, 9.8, 18.0, ""),     # 02:13.9 - 02:31.9 (02:13.9 主歌2 傅明朗扶画架递鹅卵石!)
        ("V12",     "clip", "V12.mp4", 0.1, 4.9, 9.0,  ""),     # 02:31.2 - 02:40.2 (下意识擦颜料旧习惯)
        ("V13",     "clip", "V13.mp4", 0.1, 9.8, 19.5, ""),     # 02:39.5 - 02:59.0 (02:38.9 副歌2 互点暖金颜料大笑!)
        ("V14",     "clip", "V14.mp4", 0.1, 4.9, 13.5, ""),     # 02:58.3 - 03:11.8 (03:04.4 后来他保护着我 挡风点蜡烛!)
        ("V15",     "clip", "V15.mp4", 0.1, 4.9, 14.5, ""),     # 03:11.1 - 03:25.6 (2026! 金色仙女棒璀璨绽放!)
        ("P_GOLD",  "kb",   "V09.png", 0.0, 0.0, 17.5, "in"),   # 03:24.9 - 03:42.4 (03:29.7-03:43.3 都会过去 间奏蓄力)
        ("V16",     "clip", "V16.mp4", 0.1, 9.8, 26.0, ""),     # 03:41.7 - 04:07.7 (03:43.3 PEAK 2 终极副歌 仙女棒许愿吹烛!)
        ("V17",     "clip", "V17.mp4", 0.1, 4.9, 10.5, ""),     # 04:07.0 - 04:17.5 (04:14.9 那首歌可以不是可惜不是你 抬唱针!)
        ("V18",     "clip", "V18.mp4", 0.1, 9.8, 14.5, ""),     # 04:16.8 - 04:31.3 (玻璃倒影和解推门走入阳光!)
        ("V19",     "clip", "V19.mp4", 0.1, 4.9, 7.2,  ""),     # 04:30.6 - 04:37.8 (沾彩五指迎朝阳张开!)
        ("V20",     "clip", "V20.mp4", 0.1, 9.8, 10.2, ""),     # 04:37.1 - 04:47.3 (04:37.8-04:43.8 此刻面对过去的我/都已过去 并肩望海!)
        ("V21",     "clip", "V21.mp4", 0.1, 4.9, 5.2,  ""),     # 04:46.6 - 04:51.8 (完工金色大海油画!)
        ("V22",     "clip", "V22.mp4", 0.1, 4.9, 6.0,  ""),     # 04:51.1 - 04:57.1 (拉远落幕，自动对齐 audio_dur)
    ]

    total_video = sum(x[5] for x in plan) - (len(plan) - 1) * XFADE
    diff = audio_dur - total_video
    last = list(plan[-1])
    last[5] = round(max(4.5, last[5] + diff), 2)
    plan[-1] = tuple(last)
    total_video = sum(x[5] for x in plan) - (len(plan) - 1) * XFADE
    print(f"Calibrated S2 timeline: {total_video:.2f}s vs audio {audio_dur:.2f}s ({len(plan)} segments)", flush=True)

    used_clips = set()
    for seg_id, kind, src, st, raw, out_d, _ in plan:
        if kind == "clip":
            assert src not in used_clips, f"Clip reused: {src}"
            used_clips.add(src)
            p = CLIP_DIR / src
            real_d = probe_dur(p)
            assert st + raw <= real_d - 0.10, f"Overrun on {seg_id}: {st}+{raw} > {real_d}"
        else:
            assert (KF_DIR / src).exists(), f"Missing KF {src}"
    print(f"SOP Math Gate PASSED: {len(used_clips)} unique AI clips, zero reuse, zero tail freeze!", flush=True)

    write_ass(ASS_PATH, lyrics)

    seg_dir = OUT_DIR / "_segs"
    seg_dir.mkdir(parents=True, exist_ok=True)
    seg_files: list[tuple[Path, float]] = []
    cursor = 0.0

    for idx, (seg_id, kind, src, st, raw, out_d, kb_zoom) in enumerate(plan):
        seg_mp4 = seg_dir / f"{idx:02d}_{seg_id}.mp4"
        if kind == "clip":
            src_path = CLIP_DIR / src
            pts_factor = out_d / raw
            vf = (
                f"trim=start={st:.3f}:duration={raw:.3f},setpts=(PTS-STARTPTS)*{pts_factor:.6f},"
                f"fps={FPS},scale=1920:1080:flags=lanczos,unsharp=5:5:0.42:5:5:0.0,"
                f"setsar=1,format=yuv420p"
            )
            cmd = [
                "ffmpeg", "-y", "-v", "error", "-i", str(src_path),
                "-an", "-vf", vf, "-t", f"{out_d:.3f}",
                "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
                str(seg_mp4),
            ]
        else:
            src_path = KF_DIR / src
            nframes = int(round(out_d * FPS))
            z_expr = f"1.0+0.08*on/{nframes}" if kb_zoom == "in" else f"1.08-0.08*on/{nframes}"
            vf = (
                f"scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440,"
                f"zoompan=z='{z_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nframes}:s=1920x1080:fps={FPS},"
                f"unsharp=5:5:0.35:5:5:0.0,setsar=1,format=yuv420p"
            )
            cmd = [
                "ffmpeg", "-y", "-v", "error", "-i", str(src_path),
                "-an", "-vf", vf, "-t", f"{out_d:.3f}",
                "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
                str(seg_mp4),
            ]
        subprocess.run(cmd, check=True)
        actual_d = probe_dur(seg_mp4)
        print(f"  [{idx+1:02d}/{len(plan)}] {seg_id:8s} @ {cursor:6.1f}s -> {cursor+actual_d:6.1f}s (dur={actual_d:.2f}s)", flush=True)
        seg_files.append((seg_mp4, actual_d))
        cursor += actual_d - (XFADE if idx < len(plan) - 1 else 0.0)

    print("\nStitching 26 segments with true xfade + synced LRC + 320kbps master audio...", flush=True)
    inputs: list[str] = []
    for p, _ in seg_files:
        inputs += ["-i", str(p)]
    inputs += ["-i", str(AUDIO_PATH)]

    fc_parts: list[str] = []
    cur_label = "[0:v]"
    offset = seg_files[0][1] - XFADE
    for i in range(1, len(seg_files)):
        out_label = f"[v{i}]"
        fc_parts.append(f"{cur_label}[{i}:v]xfade=transition=fade:duration={XFADE:.3f}:offset={offset:.3f}{out_label}")
        cur_label = out_label
        offset += seg_files[i][1] - XFADE

    total_out = offset + XFADE
    ass_escaped = str(ASS_PATH).replace("\\", "\\\\").replace(":", "\\:")
    fc_parts.append(
        f"{cur_label}fade=t=in:st=0:d=1.2,fade=t=out:st={max(0, total_out-3.5):.2f}:d=3.5,"
        f"ass='{ass_escaped}',format=yuv420p[vout]"
    )

    audio_idx = len(seg_files)
    cmd = [
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(fc_parts),
        "-map", "[vout]", "-map", f"{audio_idx}:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-shortest",
        str(FINAL_MP4),
    ]
    subprocess.run(cmd, check=True)
    final_dur = probe_dur(FINAL_MP4)
    final_mb = FINAL_MP4.stat().st_size / (1024 * 1024)
    print(f"SONG2 FINAL MV SAVED: {FINAL_MP4} ({final_dur:.2f}s, {final_mb:.2f} MB, elapsed={time.time()-t0:.1f}s)", flush=True)

    sample_ts = [7, 25, 34, 52, 76, 102, 142, 170, 200, 236, 260, 286]
    qc_tmp = OUT_DIR / "_qc12"
    qc_tmp.mkdir(parents=True, exist_ok=True)
    cw, ch, hh, pad = 420, 236, 26, 10
    canvas = Image.new("RGB", (4 * cw + 5 * pad, 3 * (ch + hh) + 4 * pad), (18, 20, 24))
    draw = ImageDraw.Draw(canvas)
    for idx, ts in enumerate(sample_ts):
        jpg = qc_tmp / f"f_{idx:02d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(ts), "-i", str(FINAL_MP4), "-frames:v", "1", "-q:v", "3", str(jpg)], check=True)
        r, c = divmod(idx, 4)
        x = pad + c * (cw + pad)
        y = pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 50))
        draw.text((x + 8, y + 6), f"T={ts//60:02d}:{ts%60:02d} ({ts}s)", fill=(245, 245, 245))
        canvas.paste(Image.open(jpg).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
    canvas.save(QC_12_PATH, quality=88)
    print(f"SONG2 FINAL 12-FRAME QC SHEET: {QC_12_PATH}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
