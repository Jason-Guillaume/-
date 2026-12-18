#!/usr/bin/env python3
"""
《挚友 · 路灯熄灭在天亮之前》Full 5:13 (313s) Eastern 3D Donghua Cinema Production Pipeline
Powered by Alibaba Cloud Token Plan:
  - wan2.7-image-pro (1280*720 reference-locked keyframes referencing V2/V3 cast sheets)
  - wan3.0-video     (720P 30fps 16:9 continuous cinema shots: 20x10s + 1x5s = 205s bespoke 3D footage)

Cost-Efficiency Discipline:
  - Resumable checkpoint ledger (production_ledger.json) — never regenerates completed assets
  - Strict Gate-1 visual inspection contact sheet of ALL 21 keyframes BEFORE spending video credits
  - Strict anti-gibberish prompt hygiene (no random background text/signs except crisp "07" on Streetlamp 07)
  - Exact Eric Chou 《挚友》 5:13 LRC emotional arc & beat-locked climax mirror callbacks!

Usage:
  python3 produce_3d_film.py --phase keyframes --workers 3
  python3 produce_3d_film.py --phase keyframes --only V05,V09
  python3 produce_3d_film.py --phase videos --workers 3
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import subprocess
import threading
import time
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path("/Users/a1/Desktop/视频制作/挚友")
PILOT = ROOT / "wan_3d_pilot"
OUT = ROOT / "wan_3d_film"
KEY_DIR = OUT / "keyframes"
VID_DIR = OUT / "videos"
LOG_DIR = OUT / "raw_logs"
for d in (OUT, KEY_DIR, VID_DIR, LOG_DIR):
    d.mkdir(parents=True, exist_ok=True)

ENV = dict(line.split("=", 1) for line in (ROOT / ".env.tokenplan").read_text().splitlines() if "=" in line)
KEY = ENV["TOKENPLAN_API_KEY"]
HOST = ENV["TOKENPLAN_HOST"]
LEDGER_PATH = OUT / "production_ledger.json"
LEDGER_LOCK = threading.Lock()


def get_cast_urls() -> dict[str, str]:
    def load_u(fname: str) -> str:
        j = json.loads((PILOT / fname).read_text())
        return j["output"]["choices"][0]["message"]["content"][0]["image"]
    return {
        "suqing": load_u("suqing_v2_result.json"),
        "linyu": load_u("linyu_v3_result.json"),
        "guchuan": load_u("guchuan_v2_result.json"),
    }


STYLE_BASE = (
    "顶级现代都市东方美型3D动画电影剧照渲染（高预算当代都市浪漫3D CG电影精雕美学，7.5头身修长优雅比例，"
    "细腻柔和东亚瓷感次表面散射肌肤、根根分明丝滑发丝、16:9宽银幕电影镜头、浅景深梦幻散景、电影级物理光影，纯现代都市写实建筑与服装、绝无任何古风或古装元素，零低模穿模瑕疵。"
    "严格要求：画面中绝不出现任何字幕、水印或乱码招牌，远处店招只保留柔和模糊的纯暖色灯光光斑）。"
)

CHAR_DESC = {
    "suqing": "女孩【苏晴】（严格保持参考图长相与穿搭：巴掌瓜子瘦脸、清澈琥珀大杏眼、焦糖栗色微卷中长半扎发、左侧鎏金四角星发夹、奶驼小香风珍珠扣短外套、象牙白高领针织、高腰摩卡玫瑰格纹百褶中长裙、暖可可丝袜、栗棕系带小短靴）",
    "linyu": "男生【林屿】（严格保持参考图长相与穿搭：清秀书卷瘦鹅蛋脸、蓬松暖栗褐碎刘海短发、极细浅银圆框眼镜、温柔微垂暖棕双眸、燕麦米白木扣粗针织开衫、白T内搭、宽松垂坠雾霾灰蓝直筒休闲长裤、米白帆布鞋）",
    "guchuan": "轻熟男神【顾川】（严格保持参考图长相与穿搭：高大挺拔186cm宽肩修长身形、清瘦立体下颌线、剑眉星目、露额微偏分利落炭黑色短发、严格绝不戴眼镜、深炭藏蓝双排扣羊绒长大衣敞开、浅烟灰高领毛衣、腕间银色机械表、炭黑西裤、酒红棕切尔西皮靴）",
}

# Master 21-Shot Beat-Locked Cinema Plan (20x10s + 1x5s = 205s bespoke wan3.0-video 720P!)
SHOTS: list[dict] = [
    # --- ACT 1 · 前奏 Intro (0:00.0–0:15.86, 15.86s) ---
    {
        "id": "V01", "act": "第一幕·前奏", "duration": 10, "refs": [],
        "key_prompt": (
            STYLE_BASE +
            "【纯粹无人物空镜·秋夜独灯与桌边星光】严格要求：画面中绝对不要出现任何人影、不要出现任何人物！纯室内窗景与静物电影空镜：从一间现代都市单身青年卧室雨夜窗前向外望去，玻璃窗面密布晶莹雨滴与滑落水痕；窗台内侧柔和暖灯下的木质书桌上，静静放着半杯红酒、一枚泛着微光的银色小星星旧钥匙扣，以及一部屏幕正静静亮起柔光的现代智能手机；窗外深蓝细雨笼罩的现代城市老街角，正下方矗立着一盏孤零零亮着温暖琥珀光的复古铁艺路灯，灯杆清晰挂着深色铁牌“07”，湿漉漉的雨夜柏油路拉出长长金色倒影。"
        ),
        "vid_prompt": (
            "顶级现代都市东方美型3D动画电影实拍质感，纯粹无人物空镜的极度缓慢沉静推进镜头：深夜细雨不断斜落打在卧室玻璃窗上，几道晶莹水痕顺着玻璃缓缓滑落；窗外孤零零的复古07号路灯散发出温暖琥珀色光晕在细雨中微微呼吸，湿润路面金色倒影轻轻摇曳；镜头缓慢推进至窗边空无一人的木桌，银色星星钥匙扣泛着微光，桌上手机屏幕柔和亮起微弱蓝白光。"
        ),
    },
    # --- ACT 2 · 主歌 1 (0:15.86–1:06.18, 50.32s) ---
    {
        "id": "V02", "act": "第二幕·主歌1", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【想当星辰却像路灯】{CHAR_DESC['linyu']}独自坐在雨夜卧室窗边书桌旁，侧身靠在椅背上，窗外07号暖黄路灯光透过雨雾洒在他的侧脸与浅银细圆框眼镜上。他一手轻握半杯微醺红酒，另一只手拿着亮起微光的手机，眼神望向窗外那盏孤零零的路灯，眉宇间藏着说不出口的温柔与淡淡怅然，桌面放着微光的星星钥匙扣，冷暖光影层次极富电影感。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，缓慢贴近的电影弧线推镜：雨夜窗外细雨绵绵，暖黄路灯光轻柔映在林屿清秀的脸庞和细银圆框眼镜镜片上；林屿轻轻晃了一下手中的酒杯，浅抿一口，微微垂眸看向手中亮起的手机屏幕，指尖悬在屏幕上方轻轻敲打又犹豫停住，轻轻叹息一声，自然眨眼，眼底满是温柔隐忍的深情，动作细腻真实、零穿模。"
        ),
    },
    {
        "id": "V03", "act": "第二幕·主歌1", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【酒后传的讯息你别当真】近景特写：{CHAR_DESC['linyu']}在昏暗暖灯书桌前微微泛着一抹淡淡酒后微醺红晕，双手捧着发出柔和微光的手机，屏幕光线映亮他精致清秀的眉眼与银框眼镜。他神色瞬间带着几分慌乱与懊悔，指尖急切地轻点屏幕撤回刚发出的消息，嘴角抿起一丝苦涩又克制的自嘲，背景是雨珠滑落的深蓝夜窗。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，细腻情绪特写微推镜头：林屿低头盯着亮起的手机屏幕，瞳孔微微一缩流露出慌乱与懊恼，右手拇指飞快轻点屏幕完成撤回，随后紧绷的肩膀微微垮下，缓缓闭上眼睛抬手轻轻揉了揉眉心，再睁眼时眼底浮起一抹无奈克制的苦笑，窗外细雨光影在背景微微流动，面部微表情自然丝滑。"
        ),
    },
    {
        "id": "V04", "act": "第二幕·主歌1", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【翻开尘封交集】俯拍斜侧暖光中近景：{CHAR_DESC['linyu']}坐在暖黄台灯下的书桌前，双手轻轻揭开一个质感温润的牛皮纸旧铁盒盒盖，盒内整齐叠放着发黄的旧电影票根、几张拍立得合照背影、手写便签与一枚银色小星星吊坠。一股仿佛带着多年时光温度的璀璨暖金色微尘光晕正从盒中溢出，照亮林屿温柔怀念的眼眸与眼镜反光。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，富有魔幻浪漫转场感的缓慢推镜：林屿修长的手指轻柔揭开牛皮纸时光盒的盒盖，小心翼翼拿起最上面一张旧电影票根与银色小星星挂坠，眼底闪过深切的怀念；随着镜头缓缓推进盒中旧物，空气中浮起细腻璀璨的暖金色浮尘光斑，整个画面温暖光晕逐渐明亮柔和，宛如推开时光回忆的大门。"
        ),
    },
    # --- ACT 3 · 副歌 1 (1:06.18–2:01.00, 54.82s — 暖色回忆蒙太奇：4大高甜名场面，后续高潮镜像回调！) ---
    {
        "id": "V05", "act": "第三幕·副歌1", "duration": 10, "refs": ["suqing", "linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【晴朗落日天台·差一厘米的靠近】天气晴朗干燥、绝无任何雨滴或雨丝！烂漫暖橘金色晴朗黄昏下的现代城市校园天台，漫天清透粉橘晚霞与温暖逆光夕阳洒满干爽地面。{CHAR_DESC['suqing']}与{CHAR_DESC['linyu']}并肩倚靠在天台铁艺栏杆旁，两人正共享一副白色有线耳机，苏晴笑眼弯弯迎着清爽晚风，焦糖栗色微卷长发与左侧金色星星发夹在金色阳光中闪闪发亮，她转头朝林屿露出灿烂明媚的笑容；林屿侧目含笑凝望她，两人在栏杆上的手背仅相距一厘米，青春甜度与晴朗暖光拉满。"
        ),
        "vid_prompt": (
            "顶级现代都市东方美型3D动画电影质感，天气晴朗干燥无雨，温暖如诗的黄昏逆光缓慢横移镜头：金色晚霞与温暖晴朗晚风轻柔拂过天台，苏晴焦糖栗色长发随风轻扬，她戴着一只耳机听着歌开怀浅笑，微微偏头朝身旁的林屿眨眼说话；林屿温柔含笑注视着她，右手在栏杆上微微朝她指尖挪近半寸又克制停住，橘金色逆光光晕在两人发梢与肩头流淌。"
        ),
    },
    {
        "id": "V06", "act": "第三幕·副歌1", "duration": 10, "refs": ["suqing", "linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【07号路灯同伞·经典偏心倾伞】傍晚微雨中的东亚老城街角，左侧复古铁艺路灯挂着清晰铁牌“07”并亮起温暖琥珀光柱，湿润石砖路铺满几片金黄银杏叶，远处暖灯模糊散景。{CHAR_DESC['linyu']}撑着一把晶莹挂满水珠的透明长柄伞，刻意将绝大部分伞面温柔倾斜遮在{CHAR_DESC['suqing']}头顶，自己半边米色开衫肩头微微沾雨；苏晴捧着温热纸杯咖啡俏皮抬头望他，笑眼盈盈、神态明媚动人，林屿透过银框眼镜低头满眼宠溺地看着她。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，电影级缓慢推近环绕镜头：傍晚细雨飘落，晶莹雨滴从透明伞檐滑落闪烁金光；苏晴双手捧着冒着细腻热气的纸杯咖啡，自然眨眼露出明媚甜美的笑意，微卷长发随夜风轻轻拂动；林屿温柔含笑低头凝望她，右手又悄悄把透明雨伞往她肩头轻轻倾过一寸，眼眸满是藏不住的温柔与守护，动作流畅零穿模。"
        ),
    },
    {
        "id": "V07", "act": "第三幕·副歌1", "duration": 10, "refs": ["suqing", "linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【暖黄咖啡馆·咫尺天涯的距离】傍晚温馨治愈的木质街角甜品咖啡馆靠窗双人座，温暖吊灯与窗外金色夕阳交织，木桌上摆着两杯热拿铁和一块点缀草莓的奶油小蛋糕。{CHAR_DESC['suqing']}坐在右侧笑得眉眼弯弯，手拿小银叉正开心地把草莓蛋糕推向对面分享；{CHAR_DESC['linyu']}坐在左侧托腮含笑静静凝望她，镜头略带隔着玻璃窗的诗意层次，两人近在一桌之间却仿佛隔着一层说不破的温柔距离。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，轻柔缓慢的电影横向滑轨镜头：温馨暖灯下的咖啡馆窗边，苏晴眉眼弯弯笑着将小蛋糕盘子轻推给林屿，指尖轻点桌面俏皮聊天，长发在暖光中泛着焦糖柔光；林屿嘴角一直挂着温柔纵容的浅笑，自然眨眼轻点下头，目光始终专注停留在她脸上，随后微微垂眸看了一眼桌上的咖啡杯，藏起心底那一丝克制与酸涩。"
        ),
    },
    {
        "id": "V08", "act": "第三幕·副歌1", "duration": 10, "refs": ["suqing", "linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【公交站台挥别·车窗里的背影】暮色深蓝华灯初上的现代都市街边公交站（秋夜微凉无雨），画面左侧前景挂着清晰铁牌“07”的复古暖黄路灯下，只有{CHAR_DESC['linyu']}一个人独自站在人行道旁，右手举起轻轻挥别；画面右侧马路上，一辆亮着暖黄室内灯的现代城市公交车正缓缓驶离站台，透过明亮的公交车车尾玻璃窗可以清晰看见坐在车厢内的{CHAR_DESC['suqing']}正隔着玻璃回头笑着朝他挥手告别，路边地面飘落几片干爽金黄秋叶，一留一走的距离感拉满。"
        ),
        "vid_prompt": (
            "顶级现代都市东方美型3D动画电影质感，富有情感余韵的缓慢拉远镜头：暖灯通明的城市公交车缓缓加速驶离公交站，车尾明亮玻璃窗内苏晴回头挥手的温暖身影随着车尾红色光斑渐渐远去；独自留在07号路灯人行道上的林屿目送公交车消失在街角，举起挥别的手缓缓垂落身侧，一阵秋风吹动他的栗色刘海与衣角，他安静站在暖黄光柱里轻轻眨眼，孤单却温柔。"
        ),
    },
    # --- ACT 4 · 间奏 1 (2:01.00–2:14.49, 13.49s — 季节转冷，平衡打破) ---
    {
        "id": "V09", "act": "第四幕·间奏1", "duration": 10, "refs": ["suqing", "guchuan", "linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【雨夜十字路口·另一个稳稳接住她的人】冷色调深秋细雨的傍晚街角十字路口，湿漉漉的柏油路面反射着冷蓝与暖橙交错的车灯散景。画面近景左侧雨雾中，{CHAR_DESC['linyu']}撑着透明长柄伞停在斑马线一端，略带怔忡地望向街对面；街对面暖光下，高大挺拔、严格不戴眼镜的{CHAR_DESC['guchuan']}正撑着一把宽大稳重的深松绿绅士长柄伞，温柔地侧身护着身旁的{CHAR_DESC['suqing']}，细心为她拢好衣领避雨，苏晴仰头对他露出安心幸福的温暖笑颜。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，缓慢平移切换焦点的电影长镜头：深秋冷雨淅淅沥沥落下，街对面暖光中，高大温柔的顾川稳稳举着深绿长柄伞护住苏晴，轻柔抬手替她拂去肩头雨丝，苏晴含笑抬头望向顾川、眼神充满信任与喜悦；镜头缓缓移焦回近景透明伞下的林屿，林屿握伞的手微微一紧，透过镜片安静凝视这一幕，神情由微怔缓缓转为沉默克制。"
        ),
    },
    # --- ACT 5 · 主歌 2 (2:14.49–2:39.40, 24.91s — 全片最痛转折：顾川体面温柔找到林屿) ---
    {
        "id": "V10", "act": "第五幕·主歌2", "duration": 10, "refs": ["guchuan", "linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【你正全心对待的人·温柔体面的会面】安静雅致的雨天午后复古木质咖啡馆靠窗位，窗外冷雨顺着玻璃缓缓滑落。高大清俊、露额偏分炭黑短发且严格不戴眼镜的{CHAR_DESC['guchuan']}坐在右侧，大衣利落搭在椅背，他微微前倾身体，双手将一杯冒着暖气的热茶礼貌诚恳地推向对面的{CHAR_DESC['linyu']}；顾川神情温和真诚、带着几分体面歉意与尊重，毫无敌意或傲慢；林屿低垂眼眸坐在左侧，银框眼镜映着窗外雨光，气氛克制安静却直击人心。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，沉静克制的双人中近景缓慢推进镜头：窗外细雨划过玻璃，顾川神态从容真诚，轻轻将热茶推向林屿面前，微微颔首语气温和诚恳地开口交谈，眼神流露出对苏晴的真心珍视与对林屿的礼貌歉意；对面的林屿静静聆听，手指轻轻摩挲微热的杯壁，缓慢眨眼，神情体面平静却难掩眼底深处的一丝酸楚。"
        ),
    },
    {
        "id": "V11", "act": "第五幕·主歌2", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【从此默不出声是我的责任】极富感染力的电影近景特写：{CHAR_DESC['linyu']}坐在雨天咖啡馆窗边，冷蓝雨光与室内微弱暖灯在他清瘦的侧脸交织，银色细圆框眼镜镜片微微映出窗外滑落的雨滴。他垂下长睫看着面前那杯温热的茶水，嘴角勉强牵起一抹极轻、极体面又令人心碎的释然浅笑，连吃醋的立场都没有，决定从此保持沉默。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，极具电影张力的缓慢推近特写镜头：窗外雨滴不断滑落，林屿静静低垂视线盯着温热的茶面，喉结极轻地滚动了一下，慢慢眨了眨眼将眼底微微泛起的水光压回心底，随后抬起头对着画面外礼貌而平静地轻轻点了点头，露出一个克制体面、让人瞬间破防的温柔浅笑，全程细腻真实。"
        ),
    },
    # --- ACT 6 · 副歌 2 & 桥段自省 (2:39.40–3:18.99, 39.59s — 看见苏晴也进退不得 → 决心替她松绑) ---
    {
        "id": "V12", "act": "第六幕·副歌2", "duration": 10, "refs": ["suqing"],
        "key_prompt": (
            STYLE_BASE +
            f"【害你受困·隔窗看见她的为难】隔着布满细密雨珠的咖啡馆落地玻璃窗向内窥视的诗意电影中近景：暖黄室内光下，{CHAR_DESC['suqing']}独自坐在窗边座位，低头盯着桌上手机屏幕，秀气的眉头微微蹙起，指尖在屏幕边缘犹豫徘徊，琥珀色眼眸满是不忍、愧疚与左右为难的柔软忧郁，玻璃上的雨痕仿佛隔开了两人的世界。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，隔窗缓慢侧移的电影镜头：玻璃窗外雨滴缓缓滑下，窗内暖灯下的苏晴轻咬下唇，看着手机里与林屿的聊天框满眼心疼与为难，指尖轻轻抬起想要打字又无奈放下，微微叹气望向雨雾迷蒙的窗外，眼神柔软愧疚、情绪层次极其动人。"
        ),
    },
    {
        "id": "V13", "act": "第六幕·桥段", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【我也清楚你是怎样的人·怨念消散】雨夜玻璃窗外近景特写：{CHAR_DESC['linyu']}站在细雨薄雾中撑着透明长柄伞，透过咖啡馆温暖的玻璃反光注视着窗内为难的苏晴。室内暖光照亮他被雨气微湿的额发与清澈眼眸，原本微蹙的眉头缓缓舒展，所有不甘与委屈在这一刻彻底化为心疼与真正的成全。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，情绪递进的缓慢推近特写：细雨飘落在林屿透明伞面上，暖光映亮他清秀的脸庞；他静静注视着窗内，微紧的眉宇一点点温柔舒展开来，眼底的委屈逐渐褪去，取而代之的是一种深沉清醒的心疼与温柔决意，轻轻眨眼后嘴角露出一抹极轻的释然浅笑，转身准备离开。"
        ),
    },
    {
        "id": "V14", "act": "第六幕·桥段高潮", "duration": 5, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【进退不得·决意松手】富有戏剧张力的广角电影镜头：深蓝雨夜空旷的十字路口，远处红黄车灯光斑拉出梦幻浅景深散景，{CHAR_DESC['linyu']}撑着透明长柄伞独自站在湿滑反光路面中央，微微抬头望向细雨飘落的夜空，深吸一口气，衣摆在微风中轻动，画面寂静却蓄满即将松手的决然力量。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，卡点重音缓慢拉远镜头：雨丝在暖黄与冷蓝城市光斑中倾泻而下，林屿在路口微微闭目深吸一口气，随后睁开清澈坚定的双眸，微微调整透明雨伞，迈开平稳从容的步伐转身走入夜色雨幕。"
        ),
    },
    # --- ACT 7 · 间奏 2 Solo (3:18.99–3:31.67, 12.68s — 仪式感松手前奏) ---
    {
        "id": "V15", "act": "第七幕·间奏2", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【仪式感收纳·封存五年交集】温暖台灯照亮的深夜书桌中近景：{CHAR_DESC['linyu']}神色平静温柔地站在书桌旁，双手将一枚银色星星钥匙扣、一叠旧电影票根与照片整齐放进牛皮纸时光收纳盒内，轻轻合上盒盖并准备拉上牛皮纸胶带封箱；桌旁已包好一只精致小巧的奶油色迷你星星礼盒与一张叠好的素白便签纸，充满克制告别仪式的电影质感。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，行云流水的一镜到底连续动作镜头：暖黄台灯下，林屿修长干净的双手轻柔把银色星星挂坠和电影票根妥帖放进牛皮纸盒，合上盒盖，顺滑地贴上一道牛皮封箱胶带将回忆封存，随后拿起桌旁包装精致的小小奶油礼盒与透明雨伞，平静转身推开房门步入夜色走廊。"
        ),
    },
    # --- ACT 8 · 终极高潮副歌 3 (3:31.67–4:28.00, 56.33s — 镜像泪点核爆：把"等"变成"再见"！) ---
    {
        "id": "V16", "act": "第八幕·终极高潮", "duration": 10, "refs": ["suqing", "linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【镜像回调·07号路灯最后一次告别】与V06完全呼应的现代老城雨夜街角构图：挂着清晰“07”铁牌的暖黄复古路灯严格位于画面最左侧边缘（绝不要放在两人中间！），深秋细雨斜落，湿润砖地映着璀璨金光。画面中左侧的{CHAR_DESC['linyu']}右手撑着一把晶莹挂满雨珠的透明长柄伞，左手大方温柔地递出一只精致小巧的奶油色迷你星星礼盒，脸上绽放出全片最坦荡释然的“挚友”微笑；画面中右侧面对他站立的{CHAR_DESC['suqing']}（两人之间空旷无遮挡、保留克制的一步距离）微微仰起巴掌小脸，双手准备接过礼盒，清澈琥珀眼眸泛起惊喜感动的水光。"
        ),
        "vid_prompt": (
            "顶级现代都市东方美型3D动画电影质感，全片情绪爆发点的电影级缓慢环绕推进镜头：左侧07号路灯金色光柱穿透细雨洒在两人身上，林屿撑着透明伞大方而温柔地笑着，将小小奶油色星星祝福礼盒稳稳递到苏晴手中，眼神澄澈温暖没有一丝纠缠与哀怨；苏晴双手接过礼盒，清澈琥珀双眸微微泛红含着晶莹泪光，唇角扬起感激又动容的笑容，雨滴从透明伞檐滑落闪烁金光。"
        ),
    },
    {
        "id": "V17", "act": "第八幕·终极高潮", "duration": 10, "refs": ["suqing", "guchuan", "linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【体面交接·把你交给能给你幸福的人】07号暖黄路灯与雨夜街角全景中景：画面左侧路灯下，{CHAR_DESC['linyu']}撑着透明长柄伞微笑挥手目送；画面右侧几步外，高大清俊、露额黑发且严格不戴眼镜的{CHAR_DESC['guchuan']}撑着宽大深松绿绅士长柄伞静静等候，{CHAR_DESC['suqing']}捧着小礼盒步入顾川的深绿伞下，回头朝林屿深深挥手展露温柔释然的笑颜；顾川则微微侧身，神态诚挚尊重地朝林屿颔首致意，三个人都没有错，体面与温柔直击泪腺。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，荡气回肠的电影缓移长镜头：细雨中，苏晴手捧小星星礼盒，最后回头朝林屿绽放出真挚感激的温柔笑容并轻轻挥手，随即转身稳稳步入顾川宽大的深绿雨伞下；高大绅士的顾川温柔轻护苏晴肩头，同时朝林屿礼貌郑重地微微颔首致意，随后两人并肩向暖光街角缓缓走去；左侧07号路灯下的林屿始终微笑挥手送别，极其克制体面。"
        ),
    },
    {
        "id": "V18", "act": "第八幕·泪点巅峰", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            f"【放任我等·转身后的那一滴泪】全片最催泪电影特写中近景：背景远处暖色虚化雨夜光斑中，一对共撑深绿伞的依偎背影渐渐走远消散在柔美金光里；前景07号路灯琥珀光柱下，{CHAR_DESC['linyu']}独自撑着透明长柄伞缓缓转过身背对他们，清秀脸庞被暖光照亮，直到此刻他脸上的笑容才缓缓卸下，一滴晶莹剔透的泪珠顺着细腻脸颊悄然滑过细银圆框眼镜下沿，唯美隐忍到让人瞬间破防。"
        ),
        "vid_prompt": (
            "顶级东方美型3D国漫电影质感，极致戳心的高潮慢镜特写：背景深绿雨伞的成双身影温柔消失在雨夜暖黄光斑尽头；前景中林屿一直强撑的挥手缓缓垂落，他轻轻转过身，紧绷的微笑终于松开，长睫轻轻颤动，一滴晶莹清澈的泪珠滑过微红的眼眶与银框眼镜下方，他静静停顿半秒，随即抬手用指背温柔拭去泪痕，嘴角重新泛起一抹如释重负的平静浅笑。"
        ),
    },
    # --- ACT 9 · 超长尾奏 Outro (4:28.00–5:13.00, 45.00s — 电影级温柔闭环：路灯熄灭在天亮之前) ---
    {
        "id": "V19", "act": "尾声·雨过天晴", "duration": 10, "refs": [],
        "key_prompt": (
            STYLE_BASE +
            "【纯粹无人物现代街景空镜·路灯熄灭在天亮之前】严格要求：画面中绝对不要出现任何人影、绝对不要出现任何古装人物！天气万里无云、晴朗干爽、绝无一丝雨丝！同一个现代都市街角与挂着清晰“07”铁牌的复古深铁艺路灯：清澈透亮的春日晴朗破晓清晨，天际铺满温柔玫瑰金与湛蓝色的晴空朝阳，现代咖啡馆外墙、现代柏油马路与砖砌人行道完全干爽洁净，路旁现代行道树枝头绽放清新粉白春花，几瓣花瓣在温暖金色晨风中轻轻飘舞；07号路灯那盏守候了一整夜的暖黄灯泡正随着灿烂朝阳洒满街道而悄然熄灭。"
        ),
        "vid_prompt": (
            "顶级现代都市东方美型3D动画电影质感，纯粹无人物空镜，晴朗干燥无雨，诗意唯美的晨曦渐变长镜头：湛蓝透亮的春日破晓晴空被温暖玫瑰金色朝阳逐渐点亮，璀璨金色阳光缓缓漫过现代街角屋檐与干爽洁净的街道；07号复古路灯微弱的最后一点暖黄余光悄然彻底熄灭，温暖晨风吹起几片粉白樱花花瓣迎着金色阳光轻盈飘飞，宣告漫长等待彻底翻篇。"
        ),
    },
    {
        "id": "V20", "act": "尾声·新生清晨", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            "【晴朗春日清晨·走出阴影】严格要求：万里无云的晴朗干爽春日清晨，空气通透清澈、地面完全干燥、画面中绝对不要出现任何雨滴或雨丝！洒满灿烂温暖金色晨光的现代林荫大道中景：严格保持参考图男生【林屿】的清秀面容、蓬松暖栗褐碎刘海与极细浅银圆框眼镜完全一致，换上一身清爽明快的现代春日新穿搭——浅蓝洗水牛仔夹克内搭干净白T恤、宽松垂坠卡其色日系直筒休闲长裤、米白帆布鞋。他手拿一杯清爽冰美式，迎着清澈明媚的金色朝阳步伐轻快从容地沿街向前行走，脸上洋溢着真正释怀、自在明亮的温柔微笑，几片粉白花瓣在微风中飘落。"
        ),
        "vid_prompt": (
            "顶级现代都市东方美型3D动画电影质感，晴朗干燥无雨，轻快明朗的电影跟拍推镜：沐浴在春日明媚金色朝阳里的林屿换上清爽浅蓝牛仔夹克，手握冰美式步伐轻盈从容地走在干爽洁净的阳光林荫大道上，微风轻扬他的栗色刘海与衣角，粉白春日花瓣在身旁轻轻飘落；他自然眨眼，嘴角扬起发自内心轻松温暖的笑意，自在明媚。"
        ),
    },
    {
        "id": "V21", "act": "尾声·星辰与路灯终极彩蛋", "duration": 10, "refs": ["linyu"],
        "key_prompt": (
            STYLE_BASE +
            "【终极Call-back·晴朗晨空与启明星】严格要求：万里无云的晴朗透亮春日清晨，空气极其清澈纯净、绝对不要出现任何雨滴或雨丝！电影史诗级收尾仰拍镜头：沐浴在清澈金蓝朝阳中的现代都市街角，严格保持参考图男生【林屿】的清秀侧脸、蓬松暖栗褐碎刘海与极细浅银圆框眼镜，身穿浅蓝牛仔夹克，在已经熄灭的复古“07”号路灯旁轻轻驻足，面带平静释然的温柔微笑缓缓仰起头望向广阔无垠、金蓝交织的清澈晴朗晨空——高远湛蓝的天际微光云海间，一颗明亮而温柔的启明星仍在朝阳余晖里清透闪烁，治愈、开阔、后劲绵长。"
        ),
        "vid_prompt": (
            "顶级现代都市东方美型3D动画电影质感，晴朗干燥无雨，大气治愈的电影摇臂升镜：林屿在已熄灭的07号路灯旁平静浅笑，微微颔首作别过去，随后从容仰起头望向清澈辽阔的金蓝色破晓晴空，清秀眼眸倒映着璀璨晨光；摄影机顺着他的视线丝滑向上缓缓摇起，掠过微风里轻舞的春日花瓣与金色云霞，最终定格在辽阔清澈天际那一颗温柔闪耀的启明星上，余韵悠长。"
        ),
    },
]


def load_ledger() -> dict:
    if LEDGER_PATH.exists():
        return json.loads(LEDGER_PATH.read_text())
    return {"keyframes": {}, "videos": {}}


def save_ledger(data: dict) -> None:
    LEDGER_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False))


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


def poll_task(task_id: str, label: str, interval: float = 4.0, max_polls: int = 160) -> dict:
    for i in range(1, max_polls + 1):
        time.sleep(interval)
        j = curl_json("GET", f"{HOST}/api/v1/tasks/{task_id}")
        st = j.get("output", {}).get("task_status", "UNKNOWN")
        if i == 1 or i % 6 == 0 or st in ("SUCCEEDED", "FAILED", "CANCELED"):
            print(f"  [{label}] poll {i}: {st}", flush=True)
        if st in ("SUCCEEDED", "FAILED", "CANCELED"):
            return j
    raise TimeoutError(f"Timeout on {label} ({task_id})")


def run_keyframe(shot: dict, cast_urls: dict[str, str], force: bool = False) -> dict:
    sid = shot["id"]
    dest = KEY_DIR / f"{sid}.png"
    with LEDGER_LOCK:
        ledger = load_ledger()
        if not force and sid in ledger["keyframes"] and dest.exists() and dest.stat().st_size > 50_000:
            print(f"SKIP keyframe {sid} (already done)", flush=True)
            return ledger["keyframes"][sid]

    t0 = time.time()
    content = [{"image": cast_urls[r]} for r in shot["refs"]]
    content.append({"text": shot["key_prompt"]})
    payload = {
        "model": "wan2.7-image-pro",
        "input": {"messages": [{"role": "user", "content": content}]},
        "parameters": {"size": "1280*720", "n": 1, "watermark": False, "thinking_mode": True},
    }
    print(f">>> [KEY {sid}] submitting (refs={shot['refs']}) ...", flush=True)
    sub = curl_json("POST", f"{HOST}/api/v1/services/aigc/image-generation/generation", payload, async_hdr=True)
    tid = sub.get("output", {}).get("task_id")
    if not tid:
        raise RuntimeError(f"Keyframe submit failed {sid}: {sub}")
    res = poll_task(tid, f"KEY {sid}", interval=3.0, max_polls=70)
    (LOG_DIR / f"{sid}_key_result.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    if res.get("output", {}).get("task_status") != "SUCCEEDED":
        raise RuntimeError(f"Keyframe failed {sid}: {res}")
    url = res["output"]["choices"][0]["message"]["content"][0]["image"]
    subprocess.run(["curl", "-sSL", "--max-time", "60", url, "-o", str(dest)], check=True)
    dt = round(time.time() - t0, 1)
    rec = {
        "id": sid,
        "act": shot["act"],
        "file": str(dest),
        "oss_url": url,
        "task_id": tid,
        "request_id": res.get("request_id"),
        "usage": res.get("usage"),
        "elapsed_s": dt,
    }
    with LEDGER_LOCK:
        ledger = load_ledger()
        ledger["keyframes"][sid] = rec
        save_ledger(ledger)
    print(f"OK [KEY {sid}] -> {dest.name} ({dest.stat().st_size//1024} KB, {dt}s)", flush=True)
    return rec


def run_video(shot: dict, force: bool = False) -> dict:
    sid = shot["id"]
    dest = VID_DIR / f"{sid}.mp4"
    with LEDGER_LOCK:
        ledger = load_ledger()
        if not force and sid in ledger["videos"] and dest.exists() and dest.stat().st_size > 200_000:
            print(f"SKIP video {sid} (already done)", flush=True)
            return ledger["videos"][sid]
        krec = ledger["keyframes"].get(sid)
    if not krec or not krec.get("oss_url"):
        raise RuntimeError(f"Missing keyframe OSS URL for {sid}; run --phase keyframes first!")

    t0 = time.time()
    payload = {
        "model": "wan3.0-video",
        "input": {
            "prompt": shot["vid_prompt"],
            "media": [{"type": "first_frame", "url": krec["oss_url"]}],
        },
        "parameters": {
            "resolution": "720P",
            "ratio": "16:9",
            "duration": shot["duration"],
            "prompt_extend": True,
        },
    }
    print(f">>> [VID {sid}] submitting wan3.0-video (720P, {shot['duration']}s) ...", flush=True)
    sub = curl_json("POST", f"{HOST}/api/v1/services/aigc/video-generation/video-synthesis", payload, async_hdr=True)
    tid = sub.get("output", {}).get("task_id")
    if not tid:
        raise RuntimeError(f"Video submit failed {sid}: {sub}")
    res = poll_task(tid, f"VID {sid}", interval=5.0, max_polls=160)
    (LOG_DIR / f"{sid}_vid_result.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    if res.get("output", {}).get("task_status") != "SUCCEEDED":
        raise RuntimeError(f"Video failed {sid}: {res}")
    vurl = res.get("output", {}).get("video_url")
    if not vurl:
        for ch in res.get("output", {}).get("choices", []):
            for c in ch.get("message", {}).get("content", []):
                if isinstance(c, dict) and c.get("video"):
                    vurl = c["video"]
                    break
    if not vurl:
        raise RuntimeError(f"No video_url in {sid}: {res}")
    subprocess.run(["curl", "-sSL", "--max-time", "120", vurl, "-o", str(dest)], check=True)
    dt = round(time.time() - t0, 1)
    rec = {
        "id": sid,
        "act": shot["act"],
        "duration": shot["duration"],
        "file": str(dest),
        "oss_url": vurl,
        "task_id": tid,
        "request_id": res.get("request_id"),
        "usage": res.get("usage"),
        "elapsed_s": dt,
    }
    with LEDGER_LOCK:
        ledger = load_ledger()
        ledger["videos"][sid] = rec
        save_ledger(ledger)
    print(f"OK [VID {sid}] -> {dest.name} ({dest.stat().st_size//1024} KB, {dt}s) usage={res.get('usage')}", flush=True)
    return rec


def stitch_keyframes_grid():
    imgs = [(s["id"], s["act"], KEY_DIR / f"{s['id']}.png") for s in SHOTS if (KEY_DIR / f"{s['id']}.png").exists()]
    if not imgs:
        return
    cols = 3
    rows = (len(imgs) + cols - 1) // cols
    w, h, pad, hdr = 480, 270, 14, 34
    sheet = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + hdr + pad) + pad), (20, 22, 28))
    draw = ImageDraw.Draw(sheet)
    for idx, (sid, act, p) in enumerate(imgs):
        r, c = divmod(idx, cols)
        x = pad + c * (w + pad)
        y = pad + r * (h + hdr + pad)
        im = Image.open(p).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
        sheet.paste(im, (x, y + hdr))
        draw.rectangle([x, y, x + w, y + hdr], fill=(36, 40, 50))
        draw.text((x + 10, y + 9), f"{sid} | {act}", fill=(255, 234, 186))
    # Split into 2 crisp readable grids (V01-V12 and V13-V21) + full grid so inspection is crystal-clear!
    grid_all = KEY_DIR / "keyframes_grid_all.png"
    sheet.save(grid_all, quality=92)
    for part_name, subset in [("keyframes_grid_part1.png", imgs[:12]), ("keyframes_grid_part2.png", imgs[12:])]:
        if not subset:
            continue
        pr = (len(subset) + cols - 1) // cols
        sh = Image.new("RGB", (cols * (w + pad) + pad, pr * (h + hdr + pad) + pad), (20, 22, 28))
        dr = ImageDraw.Draw(sh)
        for idx, (sid, act, p) in enumerate(subset):
            r, c = divmod(idx, cols)
            x = pad + c * (w + pad)
            y = pad + r * (h + hdr + pad)
            im = Image.open(p).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
            sh.paste(im, (x, y + hdr))
            dr.rectangle([x, y, x + w, y + hdr], fill=(36, 40, 50))
            dr.text((x + 10, y + 9), f"{sid} | {act}", fill=(255, 234, 186))
        sh.save(KEY_DIR / part_name, quality=92)
    print(f"SAVED KEYFRAME GRIDS ({len(imgs)} shots) -> {grid_all}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", choices=["keyframes", "videos"], required=True)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--only", type=str, default="")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    # Always write master film_plan.json for Remotion consumption
    (OUT / "film_plan.json").write_text(json.dumps(SHOTS, indent=2, ensure_ascii=False))

    only_set = {x.strip() for x in args.only.split(",") if x.strip()}
    targets = [s for s in SHOTS if not only_set or s["id"] in only_set]
    cast_urls = get_cast_urls()

    t_start = time.time()
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {}
        for s in targets:
            if args.phase == "keyframes":
                futs[ex.submit(run_keyframe, s, cast_urls, args.force)] = s["id"]
            else:
                futs[ex.submit(run_video, s, args.force)] = s["id"]
        for fut in concurrent.futures.as_completed(futs):
            sid = futs[fut]
            try:
                fut.result()
            except Exception as e:
                print(f"ERROR on {sid}: {e}", flush=True)
                errors.append((sid, str(e)))

    if args.phase == "keyframes":
        stitch_keyframes_grid()

    print(f"\nPHASE [{args.phase}] COMPLETE in {time.time() - t_start:.1f}s | errors={len(errors)}", flush=True)
    if errors:
        for sid, msg in errors:
            print(f"  FAIL {sid}: {msg}", flush=True)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
