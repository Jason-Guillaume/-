#!/usr/bin/env python3
"""Encode rendered 3D PNG sequence into a cinema-grade 1080p 30fps H.264 MP4 using Remotion's bundled FFmpeg."""
from pathlib import Path
import shutil
import subprocess

FFMPEG = Path("/Users/a1/Desktop/视频制作/挚友/remotion-app/node_modules/@remotion/compositor-darwin-x64/ffmpeg")
FRAMES_DIR = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d/renders/cinema_demo_frames")
OUT_MP4 = Path("/Users/a1/Desktop/视频制作/挚友/blender-3d/renders/zhiyou_3d_cinema_demo_10s.mp4")

cmd = [
    str(FFMPEG),
    "-y",
    "-framerate", "30",
    "-i", str(FRAMES_DIR / "frame_%04d.png"),
    "-c:v", "libx264",
    "-preset", "medium",
    "-crf", "17",
    "-pix_fmt", "yuv420p",
    "-movflags", "+faststart",
    str(OUT_MP4),
]
print("Running:", " ".join(cmd))
subprocess.run(cmd, check=True)
cover = FRAMES_DIR / "frame_0045.png"
if cover.exists():
    shutil.copy2(cover, OUT_MP4.with_name("zhiyou_3d_cinema_demo_cover.png"))
print(f"DONE -> {OUT_MP4} ({OUT_MP4.stat().st_size / (1024*1024):.2f} MB)")
