#!/usr/bin/env python3
"""
Regenerate all 3 《挚友》 hero character sheets in ultra-refined Eastern 3D Donghua Cinema style
(Light Chaser / White Snake × Modern Urban Romance 3D CG aesthetics — slender 7.5-head proportions,
delicate V-oval Eastern faces, zero chubby Pixar cheeks, zero blocky Western uncle jaws!).
"""
from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path("/Users/a1/Desktop/视频制作/挚友")
ENV = dict(line.split("=", 1) for line in (ROOT / ".env.tokenplan").read_text().splitlines() if "=" in line)
KEY = ENV["TOKENPLAN_API_KEY"]
HOST = ENV["TOKENPLAN_HOST"]
OUT = ROOT / "wan_3d_pilot"
LEDGER_PATH = OUT / "usage_ledger.json"


def curl_json(method: str, url: str, body: dict | None = None, async_hdr: bool = False) -> dict:
    cmd = [
        "curl", "-sS", "--max-time", "90", "-X", method,
        "-H", f"Authorization: Bearer {KEY}",
        "-H", "Content-Type: application/json",
    ]
    if async_hdr:
        cmd += ["-H", "X-DashScope-Async: enable"]
    if body is not None:
        cmd += ["-d", json.dumps(body, ensure_ascii=False)]
    cmd.append(url)
    raw = subprocess.check_output(cmd).decode("utf-8", errors="replace")
    return json.loads(raw)


def poll_task(task_id: str, label: str) -> dict:
    for i in range(1, 70):
        time.sleep(3.0)
        j = curl_json("GET", f"{HOST}/api/v1/tasks/{task_id}")
        st = j.get("output", {}).get("task_status", "UNKNOWN")
        print(f"  [{label}] poll {i}: {st}", flush=True)
        if st in ("SUCCEEDED", "FAILED", "CANCELED"):
            return j
    raise TimeoutError(f"Timeout on {label}")


def extract_img_url(res: dict) -> str | None:
    out = res.get("output", {})
    for ch in out.get("choices", []):
        for c in ch.get("message", {}).get("content", []):
            if isinstance(c, dict) and c.get("image"):
                return c["image"]
    return None


def gen_sheet(label: str, filename: str, prompt: str, ref_urls: list[str] | None = None) -> tuple[Path, str]:
    t0 = time.time()
    content = [{"image": u} for u in (ref_urls or [])]
    content.append({"text": prompt})
    payload = {
        "model": "wan2.7-image-pro",
        "input": {"messages": [{"role": "user", "content": content}]},
        "parameters": {"size": "2K", "n": 1, "watermark": False, "thinking_mode": True},
    }
    print(f"\n>>> Submitting {label} (refs={len(ref_urls or [])}) ...", flush=True)
    sub = curl_json("POST", f"{HOST}/api/v1/services/aigc/image-generation/generation", payload, async_hdr=True)
    tid = sub.get("output", {}).get("task_id")
    if not tid:
        raise RuntimeError(f"Submit failed for {label}: {sub}")
    res = poll_task(tid, label)
    (OUT / f"{label}_result.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    if res.get("output", {}).get("task_status") != "SUCCEEDED":
        raise RuntimeError(f"Failed {label}: {res}")
    url = extract_img_url(res)
    dest = OUT / filename
    subprocess.run(["curl", "-sSL", "--max-time", "60", url, "-o", str(dest)], check=True)
    dt = round(time.time() - t0, 1)

    ledger = json.loads(LEDGER_PATH.read_text()) if LEDGER_PATH.exists() else []
    ledger.append({
        "label": label,
        "model": "wan2.7-image-pro",
        "size": "2K",
        "task_id": tid,
        "request_id": res.get("request_id"),
        "usage": res.get("usage"),
        "elapsed_s": dt,
        "file": str(dest),
        "oss_url": url,
    })
    LEDGER_PATH.write_text(json.dumps(ledger, indent=2, ensure_ascii=False))
    print(f"OK [{label}] -> {dest.name} ({dest.stat().st_size//1024} KB, {dt}s)", flush=True)
    return dest, url


def main():
    STYLE_CORE = (
        "顶级东方美型3D国漫电影角色定妆CG渲染（参考追光动画《白蛇：浮生》与顶级国产3D恋爱番剧精雕建模美学，7.5头身修长优雅电影比例，"
        "绝非欧美皮克斯大头娃娃、绝无婴儿肥圆脸、绝无欧美粗犷方腮！细腻通透的东亚瓷感次表面散射肌肤、根根分明的丝滑发丝、"
        "电影级高级柔光棚拍质感，温暖极简浅奶杏色纯色背景，左半侧为全身优雅站姿、右半侧为肩部以上高精面部特写，画面零文字零水印）。"
    )

    # 1. SU QING V2 — Ultra-refined slender V-oval Eastern goddess face, ZERO chubby cheeks!
    p_suqing = (
        STYLE_CORE +
        "角色【苏晴】：22岁绝美清纯明媚的中国初恋系女孩，身材纤细高挑匀称（7.5头身，修长天鹅颈与精致锁骨线条）。"
        "面部极度精致：标准纤巧的东亚巴掌瓜子瘦脸（下颌线纤细流畅、微尖下巴，脸颊清瘦紧致绝不圆胖、绝无肉感肥脸），"
        "精致秀气的小巧高鼻梁，盈盈清澈的暖琥珀焦糖大杏眼（自然纤长卷翘睫毛、柔和细腻眼波），温柔娇俏的淡粉花瓣唇微笑。"
        "发型：飘逸柔顺的焦糖栗棕色中长微卷半扎发，轻盈空气八字刘海修饰小脸，左侧发丝间点缀一枚精巧鎏金四角星星发夹，耳垂戴微型银色星星耳钉。"
        "高定秋冬日系轻奢穿搭：内搭象牙白修身软糯高领羊绒打底衫，外搭剪裁利落的奶驼色短款小香风粗花呢短外套（敞开，饰温润珍珠金扣，拉长纤细高腰线），"
        "下身穿高腰摩卡奶油与干枯玫瑰棕细格纹百褶中长裙，配焦糖细皮带与精致小金扣，腿穿均匀通透暖可可色薄丝袜，脚穿栗棕色修脚系带小高跟皮短靴，优雅绝美、气质拉满。"
    )
    _, sq_url = gen_sheet("suqing_v2", "3D_SUQING_V2.png", p_suqing)

    # 2. GU CHUAN V2 — Ultra-handsome refined Eastern male lead (25yo slender sharp idol/donghua prince, ZERO blocky uncle look, ZERO glasses!)
    p_guchuan = (
        "严格延续图1的顶级东方美型3D国漫电影精雕建模画风（追光动画 × 顶级国产3D美型动画电影质感，7.8头身修长挺拔男模比例，"
        "绝非欧美皮克斯方脸糙大叔！细腻干净的东亚清俊瓷感肌肤、零粗糙胡茬、零法令纹、丝滑分明发丝，温暖浅奶杏色干净背景，左全身右近景特写，零文字零水印）。"
        "角色【顾川】：25岁颜值天花板级清俊温柔的东亚轻熟男神（像顶级国漫/韩剧清冷温柔男主），身高186cm宽肩窄腰大长腿修长衣架子体型。"
        "面部极度英俊清贵：清瘦修长的东亚刀削俊脸，精致流畅的微尖清冷下颌线（绝不是大方脸/宽腮帮！），高挺纤细的完美直鼻梁，白皙微暖的干净肌肤，"
        "俊逸修长的利落剑眉（绝不粗黑笨重），深邃迷人、清澈狭长的深墨黑色瑞凤眼，薄厚适中的优雅唇形带着真诚温和的浅浅笑意，令人如沐春风、极具安全感。"
        "严格绝不戴眼镜！脸上没有任何眼镜！"
        "发型：极具少年与轻熟平衡感的利落露额微偏分炭黑色短发（精致三七分轻盈空气逗号刘海，露出大半光洁饱满额头与英俊眉眼，发丝蓬松有层次、绝不油腻贴头皮）。"
        "高定穿搭：垂坠极佳的深炭藏蓝色修身长款双排扣羊绒大衣（敞开），内搭浅烟灰色精致贴身高领羊绒衫，左手腕隐约露出一枚极简银色机械腕表，下身配垂感炭黑修身西装长裤与抛光深酒红棕修脚切尔西皮靴。"
    )
    _, gc_url = gen_sheet("guchuan_v2", "3D_GUCHUAN_V2.png", p_guchuan, ref_urls=[sq_url])

    # 3. LIN YU V2 — Ultra-refined slender bookish Eastern 3D boyish male lead (harmonized with Su Qing & Gu Chuan's 7.5-head Donghua beauty, 100% distinct from Gu Chuan!)
    p_linyu = (
        "严格延续图1的顶级东方美型3D国漫电影精雕建模画风（追光动画 × 顶级国产3D美型动画电影质感，7.5头身清瘦修长少年比例，"
        "绝非欧美皮克斯大头娃娃！细腻通透东亚白皙肌肤、丝滑分明发丝，温暖浅奶杏色干净背景，左全身右近景特写，零文字零水印）。"
        "角色【林屿】（与图2清冷黑发露额轻熟男神形成鲜明温柔少年反差、绝不撞脸）：22岁清秀俊朗的东亚书卷系美少年，身高175cm清瘦柔韧的少年体型。"
        "面部清秀干净：精致纤瘦的东亚少年鹅蛋脸（下颌秀气清瘦、绝无婴儿肥圆胖），秀挺精致鼻梁，清透白皙肌肤，温柔略微下垂的澄澈暖棕色杏眼，眼神藏着克制深情与淡淡少年羞涩浅笑。"
        "发型与标志物：柔软蓬松微卷的暖栗褐色碎刘海短发（轻薄碎刘海温柔垂落眉眼间，与图2露额黑发截然不同）；必戴一副极细超精致的浅银色圆框眼镜（清澈透明镜片透出温柔暖棕双眸）。"
        "穿搭：柔软垂坠的燕麦米白色粗针织木扣开衫（敞开穿出修长感），内搭干净纯白圆领棉T恤，下身穿雾霾灰蓝色修身直筒休闲长裤，脚穿简约米白帆布鞋，清澈温柔的初恋学长/青梅竹马气质拉满。"
    )
    _, ly_url = gen_sheet("linyu_v2", "3D_LINYU_V2.png", p_linyu, ref_urls=[sq_url, gc_url])

    # Stitch 3-way lineup comparison card
    cards = [
        ("Lin Yu V2 (22yo Bookish / Fluffy Brown Bangs / Silver Glasses)", OUT / "3D_LINYU_V2.png"),
        ("Su Qing V2 (22yo Slender V-Oval / Chanel Tweed & Tartan Skirt)", OUT / "3D_SUQING_V2.png"),
        ("Gu Chuan V2 (25yo Refined Prince / Exposed Black Part / NO Glasses)", OUT / "3D_GUCHUAN_V2.png"),
    ]
    w, h, pad, hdr = 960, 960, 24, 56
    canvas = Image.new("RGB", (3 * w + 4 * pad, h + hdr + 2 * pad), (242, 232, 218))
    draw = ImageDraw.Draw(canvas)
    for i, (lbl, path) in enumerate(cards):
        x = pad + i * (w + pad)
        im = Image.open(path).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
        canvas.paste(im, (x, pad + hdr))
        draw.rectangle([x, pad, x + w, pad + hdr], fill=(38, 34, 32))
        draw.text((x + 18, pad + 20), lbl, fill=(252, 236, 204))
    lineup = OUT / "3D_CAST_LINEUP_V2.png"
    canvas.save(lineup, quality=95)
    print("SAVED LINEUP V2:", lineup)


if __name__ == "__main__":
    main()
