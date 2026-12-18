#!/usr/bin/env python3
"""
《挚友》Alibaba Token Plan (wan2.7-image-pro + wan3.0-video) 3D Cinema Pilot Pipeline:
  1. Generate Lin Yu (3D_LINYU_PRO.png) & Gu Chuan (3D_GUCHUAN_PRO.png) matching Su Qing's 3D cinema universe
     with unmistakable 6-axis visual contrast (zero same-face risk!).
  2. Generate Hero 3D Rainy-Night 07 Streetlamp Keyframe (3D_KEY_07_RAIN.png) using Su Qing + Lin Yu reference URLs.
  3. Generate 1x 5-second 720P Cinema 3D Movie Test Clip (PILOT_07_RAIN_3D_5S.mp4) via wan3.0-video
     using 3D_KEY_07_RAIN.png as first_frame.
  4. Record full usage / request_id / timing ledger in usage_ledger.json.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path("/Users/a1/Desktop/视频制作/挚友")
ENV = dict(line.split("=", 1) for line in (ROOT / ".env.tokenplan").read_text().splitlines() if "=" in line)
KEY = ENV["TOKENPLAN_API_KEY"]
HOST = ENV["TOKENPLAN_HOST"]
OUT = ROOT / "wan_3d_pilot"
OUT.mkdir(parents=True, exist_ok=True)
LEDGER_PATH = OUT / "usage_ledger.json"


def load_ledger() -> list[dict]:
    if LEDGER_PATH.exists():
        return json.loads(LEDGER_PATH.read_text())
    return []


def save_ledger(items: list[dict]) -> None:
    LEDGER_PATH.write_text(json.dumps(items, indent=2, ensure_ascii=False))


def curl_json(method: str, url: str, body: dict | None = None, async_hdr: bool = False) -> tuple[str, dict]:
    cmd = [
        "curl", "-sS", "-i", "--max-time", "90", "-X", method,
        "-H", f"Authorization: Bearer {KEY}",
        "-H", "Content-Type: application/json",
    ]
    if async_hdr:
        cmd += ["-H", "X-DashScope-Async: enable"]
    if body is not None:
        cmd += ["-d", json.dumps(body, ensure_ascii=False)]
    cmd.append(url)
    raw = subprocess.check_output(cmd).decode("utf-8", errors="replace")
    parts = raw.split("\r\n\r\n")
    hdrs = parts[-2] if len(parts) >= 2 else ""
    bstr = parts[-1]
    try:
        j = json.loads(bstr)
    except Exception:
        j = {"raw": bstr[:1000]}
    return hdrs, j


def poll_task(task_id: str, label: str, max_polls: int = 120, interval: float = 4.0) -> dict:
    for i in range(1, max_polls + 1):
        time.sleep(interval)
        _, j = curl_json("GET", f"{HOST}/api/v1/tasks/{task_id}")
        st = j.get("output", {}).get("task_status", "UNKNOWN")
        print(f"  [{label}] poll {i}: {st}", flush=True)
        if st in ("SUCCEEDED", "FAILED", "CANCELED"):
            return j
    raise TimeoutError(f"Task {task_id} ({label}) timed out.")


def extract_image_url(res: dict) -> str | None:
    out = res.get("output", {})
    if "choices" in out:
        for ch in out["choices"]:
            for c in ch.get("message", {}).get("content", []):
                if isinstance(c, dict) and c.get("image"):
                    return c["image"]
    if "results" in out and out["results"]:
        return out["results"][0].get("url")
    return None


def extract_video_url(res: dict) -> str | None:
    out = res.get("output", {})
    if out.get("video_url"):
        return out["video_url"]
    if "choices" in out:
        for ch in out["choices"]:
            for c in ch.get("message", {}).get("content", []):
                if isinstance(c, dict) and c.get("video"):
                    return c["video"]
    if "results" in out and out["results"]:
        return out["results"][0].get("url") or out["results"][0].get("video_url")
    return None


def gen_image(label: str, filename: str, prompt: str, ref_urls: list[str] | None = None, size: str = "2K") -> tuple[Path, str]:
    t0 = time.time()
    content = []
    if ref_urls:
        for u in ref_urls:
            content.append({"image": u})
    content.append({"text": prompt})

    payload = {
        "model": "wan2.7-image-pro",
        "input": {"messages": [{"role": "user", "content": content}]},
        "parameters": {"size": size, "n": 1, "watermark": False, "thinking_mode": True},
    }
    print(f"\n>>> Submitting image [{label}] (refs={len(ref_urls or [])}) ...", flush=True)
    _, sub = curl_json("POST", f"{HOST}/api/v1/services/aigc/image-generation/generation", payload, async_hdr=True)
    task_id = sub.get("output", {}).get("task_id")
    if not task_id:
        raise RuntimeError(f"Image submit failed for {label}: {json.dumps(sub, ensure_ascii=False)}")
    res = poll_task(task_id, label, max_polls=60, interval=3.0)
    (OUT / f"{label}_result.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    if res.get("output", {}).get("task_status") != "SUCCEEDED":
        raise RuntimeError(f"Image failed for {label}: {json.dumps(res, ensure_ascii=False)}")
    url = extract_image_url(res)
    if not url:
        raise RuntimeError(f"No image URL in result for {label}: {json.dumps(res, ensure_ascii=False)}")
    dest = OUT / filename
    subprocess.run(["curl", "-sSL", "--max-time", "60", url, "-o", str(dest)], check=True)
    dt = round(time.time() - t0, 1)
    ledger = load_ledger()
    ledger.append({
        "label": label,
        "model": "wan2.7-image-pro",
        "size": size,
        "task_id": task_id,
        "request_id": res.get("request_id"),
        "usage": res.get("usage"),
        "elapsed_s": dt,
        "file": str(dest),
        "oss_url": url,
    })
    save_ledger(ledger)
    print(f"OK [{label}] -> {dest.name} ({dest.stat().st_size//1024} KB, {dt}s) usage={res.get('usage')}", flush=True)
    return dest, url


def gen_video(label: str, filename: str, prompt: str, first_frame_url: str, ref_urls: list[str] | None = None, resolution: str = "720P", duration: int = 5) -> Path:
    t0 = time.time()
    media = [{"type": "first_frame", "url": first_frame_url}]
    for u in (ref_urls or []):
        media.append({"type": "reference_image", "url": u})

    payload = {
        "model": "wan3.0-video",
        "input": {
            "prompt": prompt,
            "media": media,
        },
        "parameters": {
            "resolution": resolution,
            "ratio": "16:9",
            "duration": duration,
            "prompt_extend": True,
        },
    }
    print(f"\n>>> Submitting wan3.0-video [{label}] ({resolution}, {duration}s) ...", flush=True)
    _, sub = curl_json("POST", f"{HOST}/api/v1/services/aigc/video-generation/video-synthesis", payload, async_hdr=True)
    task_id = sub.get("output", {}).get("task_id")
    if not task_id:
        raise RuntimeError(f"Video submit failed for {label}: {json.dumps(sub, ensure_ascii=False)}")
    res = poll_task(task_id, label, max_polls=120, interval=5.0)
    (OUT / f"{label}_result.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    if res.get("output", {}).get("task_status") != "SUCCEEDED":
        raise RuntimeError(f"Video failed for {label}: {json.dumps(res, ensure_ascii=False)}")
    vurl = extract_video_url(res)
    if not vurl:
        raise RuntimeError(f"No video URL in result for {label}: {json.dumps(res, ensure_ascii=False)}")
    dest = OUT / filename
    subprocess.run(["curl", "-sSL", "--max-time", "120", vurl, "-o", str(dest)], check=True)
    dt = round(time.time() - t0, 1)
    ledger = load_ledger()
    ledger.append({
        "label": label,
        "model": "wan3.0-video",
        "resolution": resolution,
        "duration": duration,
        "task_id": task_id,
        "request_id": res.get("request_id"),
        "usage": res.get("usage"),
        "elapsed_s": dt,
        "file": str(dest),
        "oss_url": vurl,
    })
    save_ledger(ledger)
    print(f"OK [{label}] -> {dest.name} ({dest.stat().st_size//1024} KB, {dt}s) usage={res.get('usage')}", flush=True)
    return dest


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "males_and_video"
    # Load Su Qing's OSS URL from suqing_result.json
    sq_res = json.loads((OUT / "suqing_result.json").read_text())
    sq_url = extract_image_url(sq_res)
    if not sq_url:
        raise RuntimeError("Missing Su Qing OSS URL in suqing_result.json")

    # Ensure Su Qing is logged in usage_ledger.json
    ledger = load_ledger()
    if not any(x["label"] == "suqing" for x in ledger):
        ledger.append({
            "label": "suqing",
            "model": "wan2.7-image-pro",
            "size": "2K",
            "task_id": sq_res.get("output", {}).get("task_id"),
            "request_id": sq_res.get("request_id"),
            "usage": sq_res.get("usage"),
            "file": str(OUT / "3D_SUQING_PRO.png"),
            "oss_url": sq_url,
        })
        save_ledger(ledger)

    if mode in ("males", "males_and_video"):
        # 1. Lin Yu (Gentle boyish bookish lead, round silver glasses, fluffy chestnut bangs, oatmeal knit cardigan)
        p_linyu = (
            "保持与参考图完全一致的院线级高预算3D动画电影渲染风格（追光动画 × 皮克斯电影级3D CG质感，细腻柔和次表面散射肌肤、丝滑发丝、电影棚拍柔和轮廓光，浅奶杏色干净背景，画面无任何文字或水印）。"
            "左侧全身微侧站姿，右侧肩部以上近景特写。"
            "角色【林屿】（与另一位男主形成极致反差）：22岁清秀温柔书卷感中国青年，身高约173cm偏清瘦柔和身形，柔和鹅蛋脸、清透偏白肌肤、温和略微下垂的暖棕色狗狗眼，带着克制害羞的温柔浅笑。"
            "发型为蓬松微卷遮眉的暖栗褐色碎刘海短发；必戴一副纤细浅银色细圆框眼镜（镜片清澈透出暖棕双眸）。"
            "穿搭：宽松温暖的燕麦米白色粗针织木扣开衫，内搭纯白圆领棉T恤，下身穿雾霾灰蓝色直筒休闲长裤，脚穿简约米白色帆布板鞋，整体散发青梅竹马般的温柔少年气息。"
        )
        _, ly_url = gen_image("linyu", "3D_LINYU_PRO.png", p_linyu, ref_urls=[sq_url], size="2K")

        # 2. Gu Chuan (Tall 185cm broad-shouldered mature gentleman, sharp sculpted jaw, exposed forehead sleek jet-black hair, NO GLASSES!)
        p_guchuan = (
            "保持与参考图完全一致的院线级高预算3D动画电影渲染风格（追光动画 × 皮克斯电影级3D CG质感，细腻真实次表面散射肌肤、丝滑分明发丝、电影棚拍立体轮廓光，浅奶杏色干净背景，画面无任何文字或水印）。"
            "左侧全身微侧站姿，右侧肩部以上近景特写。"
            "角色【顾川】（务必与清秀圆眼镜少年彻底区分、绝不撞脸）：26岁高大挺拔的轻熟绅士，身高约186cm宽肩长腿可靠体型，立体棱角分明的修长下颌线与高鼻梁，健康暖小麦肤色，浓密平直剑眉，狭长沉稳的深墨黑色丹凤眼，神态从容温和且真诚可靠。"
            "严格绝对不戴眼镜！脸上没有任何眼镜！"
            "发型为利落干练的露额头七三偏分炭黑色短背头（露出饱满额头与浓眉，绝不是齐刘海卷发）。"
            "穿搭：挺括修身的深炭藏蓝色羊绒长款双排扣风衣大衣（敞开），内搭浅烟灰色精致高领羊绒毛衣与隐约可见的银色机械腕表，下身配深炭黑西装长裤与抛光深红棕色切尔西皮靴，成熟绅士气场十足。"
        )
        _, gc_url = gen_image("guchuan", "3D_GUCHUAN_PRO.png", p_guchuan, ref_urls=[sq_url], size="2K")

        if mode == "males":
            return

    if mode in ("video", "males_and_video"):
        ledger = load_ledger()
        ly_url = next(x["oss_url"] for x in ledger if x["label"] == "linyu")
        # 3. Hero 16:9 Cinema 3D Keyframe under Lamp 07 in Evening Rain (referencing BOTH Su Qing & Lin Yu!)
        p_key = (
            "院线级高预算3D动画电影剧照（追光动画 × 皮克斯 × 新海诚雨夜电影光影，16:9宽银幕电影构图，极高精细度3D CG渲染，浅景深电影散景，零低模瑕疵，无任何文字字幕）。"
            "严格保持图1女孩【苏晴】（焦糖栗色微卷长发、左侧金色四角星发夹、象牙白高领内搭、奶驼小香风短外套、摩卡玫瑰格纹百褶中长裙、手捧暖光便利店热咖啡杯）与图2男生【林屿】（暖栗褐蓬松刘海短发、浅银细圆框眼镜、暖米白木扣针织开衫、雾霾蓝长裤）的长相与穿搭完全一致。"
            "场景：秋夜细雨中的东亚老城街角公交站，画面左侧矗立着一盏复古深铁艺路灯，灯杆挂着清晰复古铁牌“07”，顶部的六角玻璃灯罩散发出温暖琥珀金色丁达尔体积光柱穿透绵绵雨丝；湿漉漉的深蓝沥青路面与砖砌人行道倒映着金黄路灯与远处暖色调24H便利店的梦幻圆形光斑，几片湿润金黄银杏叶贴在路面。"
            "中景构图：林屿微微侧身站在苏晴身旁，右手撑着一把晶莹剔透、挂满晶莹水珠的透明长柄伞，刻意将大半伞面温柔倾斜向苏晴头顶，自己半边米色开衫肩头微微被雨星打湿，透过圆框眼镜温柔克制地凝望她；苏晴双手捧着温热的纸杯咖啡微微抬头望向他，露出清甜明媚的笑意，发丝微湿，电影级氛围与宿命感拉满。"
        )
        _, key_url = gen_image("key_07_rain", "3D_KEY_07_RAIN.png", p_key, ref_urls=[sq_url, ly_url], size="1920*1080")

        # 4. 5-Second 720P Cinema 3D Movie Test Clip via wan3.0-video!
        p_vid = (
            "院线级高预算3D动画电影实拍质感（追光动画 × 皮克斯电影级3D渲染），严格锁定首帧的人物面容、服饰与雨夜07号路灯光影。"
            "缓慢丝滑的电影推进环绕运镜：绵绵秋雨持续斜落，雨滴轻轻击打在晶莹透明的长柄伞面上溅起细微水雾，湿滑路面水洼泛起细腻涟漪，路灯07温暖的琥珀色光晕在细雨中轻轻呼吸。"
            "画面中女孩苏晴捧着热咖啡轻轻眨眼，嘴角漾开更温柔明亮的笑意，微卷焦糖栗色长发随夜风轻柔拂动，微微侧头含笑看向身旁的林屿；"
            "林屿微微低头回以克制温柔的浅笑，自然眨眼，右手将透明雨伞又轻柔地往她肩头倾过一寸，眼神里满是隐忍的深情与守护，动作流畅自然、神态细腻真实、完全无画面变形或穿模。"
        )
        gen_video("pilot_07_rain_5s", "PILOT_07_RAIN_3D_5S.mp4", p_vid, first_frame_url=key_url, resolution="720P", duration=5)


if __name__ == "__main__":
    main()
