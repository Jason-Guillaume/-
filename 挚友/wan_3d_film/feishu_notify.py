#!/usr/bin/env python3
"""
Package the final 5:13 1080p 3D Cinema MP4 + key cast/inspection sheets into a clean ZIP archive
and push a rich completion notification card to the user's Feishu custom bot webhook.
"""
from __future__ import annotations

import json
import subprocess
import zipfile
from pathlib import Path

ROOT = Path("/Users/a1/Desktop/视频制作/挚友")
OUT_DIR = ROOT / "out"
MP4 = OUT_DIR / "挚友_3D电影版_5m13s_1080p.mp4"
ZIP_PATH = OUT_DIR / "挚友_3D电影版_5m13s_1080p.zip"
WEBHOOK = "https://open.feishu.cn/open-apis/bot/v2/hook/9664d138-ddb1-400f-aa13-dde058d7365a"


def build_zip() -> Path:
    if not MP4.exists():
        raise FileNotFoundError(f"Missing rendered MP4: {MP4}")
    extras = [
        ("cast_lineup_v3.png", ROOT / "wan_3d_pilot/3D_CAST_LINEUP_V3.png"),
        ("keyframes_grid_all.png", ROOT / "wan_3d_film/keyframes/keyframes_grid_all.png"),
        ("final_film_12act_check.png", ROOT / "wan_3d_film/final_film_12act_check.png"),
    ]
    # Use ZIP_STORED for MP4 (H.264 is already compressed; avoids wasting minutes re-compressing!) and ZIP_DEFLATED for PNGs
    with zipfile.ZipFile(ZIP_PATH, "w") as zf:
        zf.write(MP4, arcname=MP4.name, compress_type=zipfile.ZIP_STORED)
        for arc, p in extras:
            if p.exists():
                zf.write(p, arcname=f"preview_sheets/{arc}", compress_type=zipfile.ZIP_DEFLATED)
    print(f"PACKAGED ZIP -> {ZIP_PATH} ({ZIP_PATH.stat().st_size / (1024*1024):.2f} MB)")
    return ZIP_PATH


def push_feishu_card(zip_path: Path, note: str = "") -> dict:
    mp4_mb = MP4.stat().st_size / (1024 * 1024)
    zip_mb = zip_path.stat().st_size / (1024 * 1024)
    ledger_p = ROOT / "wan_3d_film/production_ledger.json"
    vid_count = 0
    key_count = 0
    if ledger_p.exists():
        ld = json.loads(ledger_p.read_text())
        key_count = len(ld.get("keyframes", {}))
        vid_count = len(ld.get("videos", {}))

    card = {
        "msg_type": "interactive",
        "card": {
            "header": {
                "title": {"tag": "plain_text", "content": "🎞️ 《挚友》5:13 V5 纯影像去解说版（Show Don't Tell 影院终极版）已更新打包"},
                "template": "wathet",
            },
            "elements": [
                {
                    "tag": "markdown",
                    "content": (
                        f"**V5 纯影像电影版升级（0 云端额度，纯本地重渲）**：\n"
                        f"1. **彻底删光所有“说明书式”旁白与解说词**：移除片头「暗恋发小苏晴的第 6 年 · 深夜雨」、微信浮卡内全部评论标签与脚注（如「已置顶6年/慌忙圆场/苏晴的正牌男友/体面退场/备注已改为全名」等）、转折旁白句与尾声 3 句说明词；\n"
                        f"2. **只保留戏内真实存在的元素**：纯净片名《挚友》、干净无注释的大字真实微信交互、手写便签、角落极简年份数字（`2020–2025` / `半年后`）与原曲歌词，让人物眼神、动作与音乐留白自己说话；\n"
                        f"3. **完整继承 V4 全部排雷成果**：零 AI 烤入乱码字幕（`V07` 无痕重构图）、零假票根/零笑场穿帮（`V04/V03/V11` 精确裁净）、全片真叠化零掉黑帧、正向连贯不跳戏。\n"
                        f"**成片规格**：`1920×1080` · `30fps` · `5分13秒`（周兴哲 `320kbps` 原版《挚友》立体声人声）\n"
                        f"**成片体积**：MP4 `{mp4_mb:.1f} MB` ｜ ZIP 打包 `{zip_mb:.1f} MB`\n"
                        f"**本地压缩包路径**：`{zip_path}`\n"
                        f"**本地成片路径**：`{MP4}`\n"
                        + (f"\n**备注**：{note}\n" if note else "")
                        + "\n> 说明：V5 纯影像去解说终极版成片与 ZIP 已覆盖至你的 Mac 本地目录，直接打开即可带声观看。"
                    ),
                }
            ],
        },
    }
    raw = subprocess.check_output([
        "curl", "-sS", "--max-time", "20", "-X", "POST",
        "-H", "Content-Type: application/json",
        "-d", json.dumps(card, ensure_ascii=False),
        WEBHOOK,
    ]).decode("utf-8", errors="replace")
    print("FEISHU RESPONSE:", raw)
    return json.loads(raw) if raw.strip().startswith("{") else {"raw": raw}


if __name__ == "__main__":
    zp = build_zip()
    push_feishu_card(zp)
