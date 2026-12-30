#!/usr/bin/env python3
"""
V2 Production Character Casting Pipeline (60 Assets across 10 MV Projects):
  - Stage 1: 20 Distinct Master Close-Up Portraits (1024x1536)
      Each driven by a unique non-overlapping actor portrait in _casting_refs/
      using 75% craniofacial bone-structure inspiration + 25% subtle original 3D cinema character variation.
  - Stage 2: 40 Head-to-Toe Full-Body Multi-Outfit Standing References (1024x1536)
      Every full-body outfit (Look 1, Look 2, and Look 3) strictly face-locked to THAT character's
      own Stage 1 Master Close-Up Portrait via /v1/images/edits.

Rate-limit hygiene for Mengma AI:
  - Concurrency cap: 4 workers
  - Start-rate pacer: >= 6.5s between request launches (~9.2 req/min < 10 req/min key limit)
  - Smart 429 / 524 / 5xx retries (up to 3 retries)
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import requests
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
REF_DIR = ROOT / "_casting_refs"
REPORT_PATH = ROOT / "casting_v2_report.json"
REPORT_LOCK = threading.Lock()
PACE_LOCK = threading.Lock()
_LAST_START_TS = 0.0

STYLE_3D_BASE = (
    "Hyper-realistic 3D CGI cinema character reference sheet, Unreal Engine 5 MetaHuman & Octane Render "
    "film-grade quality, true-to-life East Asian adult anatomical proportions (7.5-head realistic ratio, "
    "NOT Pixar/cartoon/anime/doll), photorealistic human skin subsurface scattering with fine natural pores, "
    "subtle peach fuzz, realistic iris reflections, individual hair strands with natural flyaways, "
    "physically based realistic fabric weave and natural garment drape, shot on 85mm cinema prime lens f/2.0, "
    "soft three-point studio key light with gentle rim light, clean neutral warm-gray seamless studio backdrop, "
    "sharp focus on eyes, 8k ultra-detailed CG film still."
)

PORTRAIT_FRAMING = (
    "Medium close-up to chest-up character master reference portrait (head and shoulders to mid-torso), "
    "facing camera at a natural slight 15-degree three-quarter angle with authentic gaze, neutral studio "
    "lighting so facial bone structure and outfit colors stay 100% accurate for downstream video reference."
)

FULLBODY_FRAMING = (
    "COMPLETE HEAD-TO-TOE FULL-BODY STANDING CHARACTER REFERENCE (1024x1536 vertical frame): entire body "
    "from the very top of the head all the way down to the complete shoes standing naturally on a subtle "
    "studio floor shadow, centered in frame with generous 10% empty neutral warm-gray headroom above hair "
    "and 10% empty studio floor space below shoes so ZERO part of the head or shoes is cropped, relaxed "
    "natural standing posture at a slight 15-degree angle, arms hanging naturally at sides (or holding "
    "specified prop cleanly), neutral even three-point studio lighting."
)

BONE_TRANSFER_CLAUSE = (
    "DISTINCT FACIAL ARCHETYPE TRANSFER (75% structural inspiration + 25% subtle original 3D character "
    "refinement): Strongly capture the unique craniofacial bone structure, eye shape, jawline contour, "
    "nose bridge, cheekbone prominence, brow shape, skin undertone, and distinctive charisma of the person "
    "in the reference photograph so this character looks completely distinct and never like a generic AI face, "
    "while introducing subtle 25% original 3D cinema character refinement (NOT an exact photo clone). "
    "Completely discard any event clothing, stage background, microphones, earrings, hats, or accessories "
    "from the reference photo and render cleanly on a neutral warm-gray seamless studio backdrop."
)

IDENTITY_LOCK_CLAUSE = (
    "STRICT 100% SAME-CHARACTER IDENTITY LOCK: Preserve the EXACT SAME 3D cinema character's facial bone "
    "structure, eye shape, eyebrows, nose, lips, jawline, skin tone, and proportions from the provided "
    "Stage 1 master portrait reference with 100% fidelity; expand smoothly into a complete head-to-toe "
    "full-body standing shot wearing the exact outfit and hairstyle specified below."
)

NEGATIVE_PROMPT = (
    "generic AI influencer face, same-face syndrome, Pixar style, Disney 3D, cartoon, anime, chibi, "
    "big head, oversized eyes, plastic skin, wax figure, over-smoothed airbrushed face, uncanny valley, "
    "heavy makeup, tight skinny pants, clothing clipping, distorted hands, extra fingers, cropped head, "
    "cropped feet, missing shoes, low-cut neckline, revealing cleavage, text, letters, logos, watermark, "
    "subtitles, busy background, microphone, outdoor weather"
)

# ---------------------------------------------------------------------------
# STAGE 1: 20 Master Close-Up Portraits (each anchored to its unique ref photo)
# ---------------------------------------------------------------------------
STAGE1_PORTRAITS: list[dict[str, Any]] = [
    {
        "id": "S1_01_YELAN",
        "num": 1,
        "stage": 1,
        "song": "不流泪的机场",
        "char_id": "@CHAR_YELAN",
        "label": "叶澜 · 主特写",
        "archetype": "小松菜奈骨相（26岁冷感清瘦高级眼）",
        "ref_image": "_casting_refs/01_YELAN.jpg",
        "output_path": "不流泪的机场/assets/01_refs/CAST_CHAR_YELAN_3D.png",
        "prompt_detail": (
            "Distinctive youthful 26-year-old East Asian woman bone structure: sleek expressive slightly "
            "cool almond eyes, slender youthful oval face, refined straight nose, natural muted pale-rose "
            "bare lips (NO heavy red lipstick, NO blunt bangs from reference photo), fresh youthful smooth "
            "natural skin with faint under-eye tiredness. Ye Lan, 26-year-old female air traffic controller, "
            "neat low black ponytail with soft side-parted framing strands by her ears. Wearing a structured "
            "dark navy stand-collar ATC uniform jacket over a crisp modest white collared shirt, matte black "
            "single-ear aviation headset with thin boom mic (ZERO text or letters on badges). Calm composed gaze."
        ),
    },
    {
        "id": "S1_02_CHENYU",
        "num": 2,
        "stage": 1,
        "song": "不流泪的机场",
        "char_id": "@CHAR_CHENYU",
        "label": "陈屿 · 主特写",
        "archetype": "许凯骨相（28岁剑眉星目年轻机长）",
        "ref_image": "_casting_refs/02_CHENYU.jpg",
        "output_path": "不流泪的机场/assets/01_refs/CAST_CHAR_CHENYU_3D.png",
        "prompt_detail": (
            "Distinctive handsome youthful 28-year-old East Asian man bone structure: sharp sculpted youthful "
            "jawline, crisp defined masculine eyebrows, high straight nose bridge, steady expressive dark eyes "
            "with subtle long-haul flight fatigue, fresh clean healthy skin (decidedly youthful late-20s, NOT "
            "middle-aged). Chen Yu, 28-year-old airline captain, neat textured short black hair. Wearing a crisp "
            "dark charcoal double-breasted pilot uniform overcoat with minimal pure gold horizontal geometric "
            "shoulder stripes (zero letters or logos), white dress shirt, solid dark navy tie. Steady composed gaze."
        ),
    },
    {
        "id": "S1_03_QIAONIAN",
        "num": 3,
        "stage": 1,
        "song": "可以不是你",
        "char_id": "@CHAR_QIAONIAN_GRAY",
        "label": "乔念23岁失色期 · 主特写",
        "archetype": "刘浩存骨相（23岁清冷文艺电影脸）",
        "ref_image": "_casting_refs/03_QIAONIAN.jpg",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_GRAY_3D.png",
        "prompt_detail": (
            "Distinctive youthful 23-year-old cinema East Asian woman bone structure: delicate youthful small "
            "oval face, clear soulful expressive almond eyes, refined petite nose, fresh smooth porcelain 23-year-"
            "old skin. Qiao Nian at 23, young female painter in her desaturated muted phase, heavy straight long "
            "black hair falling past her chest, downcast quiet dark eyes. Wearing a muted cold-gray structured "
            "long wool coat over a plain modest black mock-neck knit top. Restrained slightly weary quiet "
            "expression, zero smile, muted desaturated studio lighting."
        ),
    },
    {
        "id": "S1_04_FUMINGLANG",
        "num": 4,
        "stage": 1,
        "song": "可以不是你",
        "char_id": "@CHAR_FUMINGLANG",
        "label": "傅明朗 · 主特写",
        "archetype": "南柱赫骨相（28岁温暖清爽修长暖男）",
        "ref_image": "_casting_refs/04_FUMINGLANG.jpg",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_FUMINGLANG_3D.png",
        "prompt_detail": (
            "Distinctive youthful 28-year-old warm East Asian man bone structure: clean slender facial lines, "
            "gentle narrow approachable eyes, straight clean nose, soft youthful fresh skin (NOT middle-aged, "
            "zero deep aging lines). Fu Minglang, 28-year-old ancient wood-craft restorer, softly tousled natural "
            "dark hair, relaxed gentle smile. Wearing an oversized warm cream chunky-knit crewneck sweater. "
            "Authentic warm approachable cinema presence."
        ),
    },
    {
        "id": "S1_05_ZHOUYE",
        "num": 5,
        "stage": 1,
        "song": "解药",
        "char_id": "@CHAR_ZHOUYE",
        "label": "周野 · 主特写",
        "archetype": "坂口健太郎骨相（28岁盐系复古清瘦青年）",
        "ref_image": "_casting_refs/05_ZHOUYE.jpg",
        "output_path": "解药/assets/01_refs/CAST_CHAR_ZHOUYE_3D.png",
        "prompt_detail": (
            "Distinctive youthful 28-year-old salt-系 retro East Asian man bone structure: clean lean narrow "
            "sculpted face, quiet soulful monolid/hooded dark eyes, clean shaven smooth youthful skin (NOT "
            "middle-aged, NO wrinkles or heavy stubble), understated artistic melancholic charm. Zhou Ye, young "
            "vintage mechanical watchmaker, retro slightly textured dark-black short hair. Wearing a structured "
            "dark charcoal mid-length vintage double-breasted wool overcoat over a charcoal ribbed turtleneck "
            "sweater. Quiet brooding authentic expression, zero smile."
        ),
    },
    {
        "id": "S1_06_TANGWEI",
        "num": 6,
        "stage": 1,
        "song": "解药",
        "char_id": "@CHAR_TANGWEI_22",
        "label": "唐微22岁离别期 · 主特写",
        "archetype": "裴秀智骨相（22岁国民初恋清纯明眸）",
        "ref_image": "_casting_refs/06_TANGWEI.jpg",
        "output_path": "解药/assets/01_refs/CAST_CHAR_TANGWEI_22_3D.png",
        "prompt_detail": (
            "Distinctive youthful 22-year-old first-love East Asian woman bone structure: soft luminous youthful "
            "oval face with natural 22-year-old cheek fullness, bright clear gentle eyes, delicate straight nose, "
            "fresh translucent fair skin. Tang Wei at 22, loose long dark-black hair. Wearing a muted pale-beige "
            "wool trench coat wrapped snugly with a deep burgundy knitted scarf. Soft bittersweet restrained gaze."
        ),
    },
    {
        "id": "S1_07_WENNING",
        "num": 7,
        "stage": 1,
        "song": "如果有一天",
        "char_id": "@CHAR_WENNING",
        "label": "温宁 · 主特写",
        "archetype": "周冬雨骨相（娇小内双单眼皮V脸）",
        "ref_image": "_casting_refs/07_WENNING.jpg",
        "output_path": "如果有一天/assets/01_refs/CAST_CHAR_WENNING_3D.png",
        "prompt_detail": (
            "Distinctive petite literary East Asian woman bone structure: small delicate V-oval face, unmistakable "
            "narrow inner-double / monolid expressive eyes (NOT large round eyes), petite fine nose, delicate "
            "stubborn quiet mouth, clear fair skin. Wen Ning, 25-year-old book editor, natural warm dark-brown "
            "shoulder-length softly wavy hair. Wearing an unbuttoned flowing light oatmeal-beige mid-length trench "
            "coat over a warm caramel modest crewneck knit sweater, thin white wired earphones draped naturally. "
            "Quiet tender restrained gaze."
        ),
    },
    {
        "id": "S1_08_CHENGAN",
        "num": 8,
        "stage": 1,
        "song": "如果有一天",
        "char_id": "@CHAR_CHENGAN",
        "label": "程安 · 主特写",
        "archetype": "刘昊然骨相（盐系清瘦单眼皮少年）",
        "ref_image": "_casting_refs/08_CHENGAN.jpg",
        "output_path": "如果有一天/assets/01_refs/CAST_CHAR_CHENGAN_3D.png",
        "prompt_detail": (
            "Distinctive clean salt-系 young East Asian man bone structure: unmistakable crisp monolid / slim "
            "narrow dark eyes, lean youthful oval-long face, clean straight nose, restrained slightly nostalgic "
            "boyish jawline. Cheng An, 26-year-old film photographer, softly tousled short black hair. Wearing a "
            "relaxed vintage deep navy cotton utility field jacket over an off-white cotton crewneck shirt, a "
            "minimalist silver-and-black vintage 35mm film camera (zero logos or letters) hanging on a brown "
            "leather strap around his neck, thin black wired earphones. Quiet nostalgic gaze."
        ),
    },
    {
        "id": "S1_09_LUYUAN",
        "num": 9,
        "stage": 1,
        "song": "相信爱",
        "char_id": "@CHAR_LUYUAN",
        "label": "陆远 · 主特写",
        "archetype": "车银优骨相（26岁清爽精致海岸青年）",
        "ref_image": "_casting_refs/09_LUYUAN.jpg",
        "output_path": "相信爱/assets/01_refs/CAST_CHAR_LUYUAN_3D.png",
        "prompt_detail": (
            "Distinctive youthful 26-year-old sculpted East Asian man bone structure: clean balanced youthful "
            "oval-chiseled face, clear calm deep dark eyes, straight neat brows, refined straight nose, smooth "
            "fresh 26-year-old skin. Lu Yuan, 26-year-old coastal lighthouse weather observer, slightly wind-"
            "tousled natural short black hair. Wearing an unbuttoned relaxed deep ocean-navy hooded waterproof "
            "parka over a warm light-oatmeal chunky knit turtleneck sweater. Thoughtful quiet eyes holding gentle "
            "melancholy."
        ),
    },
    {
        "id": "S1_10_SHENHE",
        "num": 10,
        "stage": 1,
        "song": "相信爱",
        "char_id": "@CHAR_SHENHE",
        "label": "沈禾 · 主特写",
        "archetype": "谭松韵骨相（甜美圆脸明亮大鹿眼）",
        "ref_image": "_casting_refs/10_SHENHE.jpg",
        "output_path": "相信爱/assets/01_refs/CAST_CHAR_SHENHE_3D.png",
        "prompt_detail": (
            "Distinctive youthful sunny East Asian woman bone structure: soft rounded heart-shaped cheeks with "
            "natural youthful fullness, notably large bright round sparkling deer eyes, cute soft-tipped nose, "
            "warm lively smile-ready mouth. Shen He, 25-year-old coastal watercolor artist, breeze-swept "
            "shoulder-length wavy deep chestnut-brown hair. Wearing a cheerful relaxed butter-yellow hooded "
            "waterproof rain jacket over a crisp modest white knit sweater, natural wooden plein-air paint box "
            "strap over her shoulder. Bright warm authentic expression."
        ),
    },
    {
        "id": "S1_11_HEZHE",
        "num": 11,
        "stage": 1,
        "song": "我信有天",
        "char_id": "@CHAR_HEZHE",
        "label": "何哲 · 主特写",
        "archetype": "山崎贤人骨相（凌厉港日风摇滚狼尾）",
        "ref_image": "_casting_refs/11_HEZHE.jpg",
        "output_path": "我信有天/assets/01_refs/CAST_CHAR_HEZHE_3D.png",
        "prompt_detail": (
            "Distinctive edgy indie-rock East Asian young man bone structure: lean angular lower face, intense "
            "piercing dark eyes under strong straight brows, high straight nose bridge, slight rebellious raw "
            "youthful charisma (clean shaven or barest peach fuzz, NO glasses). He Zhe, 23-year-old indie band "
            "guitarist and vocalist, slightly messy Hong Kong style short wolf-cut black hair framing temples. "
            "Wearing a relaxed washed charcoal-black workwear jacket over a plain heavy white drop-shoulder "
            "crewneck T-shirt, matte guitar strap across shoulder (zero letters or logos). Fierce determined gaze."
        ),
    },
    {
        "id": "S1_12_LUOXIAO",
        "num": 12,
        "stage": 1,
        "song": "我信有天",
        "char_id": "@CHAR_LUOXIAO",
        "label": "罗骁 · 主特写",
        "archetype": "欧豪骨相（寸头宽颌小麦肌硬汉）",
        "ref_image": "_casting_refs/12_LUOXIAO.jpg",
        "output_path": "我信有天/assets/01_refs/CAST_CHAR_LUOXIAO_3D.png",
        "prompt_detail": (
            "Distinctive athletic rugged East Asian young man bone structure: broad strong masculine jaw and "
            "chin, prominent cheekbones, crisp energetic narrow-set sharp eyes, healthy sun-tanned warm bronze "
            "skin tone (distinctly darker and more rugged than pale studio boys), crisp ultra-short buzz-cut "
            "black hair. Luo Xiao, 24-year-old band drummer. Wearing an oversized retro deep burgundy-and-navy "
            "varsity jacket (zero letters or patches) over a black hoodie. Confident loyal resilient expression."
        ),
    },
    {
        "id": "S1_13_JIANGCHENG",
        "num": 13,
        "stage": 1,
        "song": "如果你还爱我",
        "char_id": "@CHAR_JIANGCHENG",
        "label": "江澄 · 主特写",
        "archetype": "许光汉骨相（清瘦破碎都市文艺脸）",
        "ref_image": "_casting_refs/13_JIANGCHENG.jpg",
        "output_path": "如果你还爱我/assets/01_refs/CAST_CHAR_JIANGCHENG_3D.png",
        "prompt_detail": (
            "Distinctive tender melancholic East Asian man bone structure: expressive slightly elongated single-"
            "creased warm eyes, clean sculpted lean cheek plane, distinctive poised cupid-bow lips, refined "
            "modern Taiwanese-cinema urban sensibility. Jiang Cheng, 28-year-old lighting designer, soft slightly "
            "textured short dark-black hair. Wearing a tailored relaxed muted oatmeal-gray double-faced wool "
            "overcoat over a dark charcoal fine-knit crewneck sweater. Gentle quietly melancholic restrained "
            "expression, zero smile."
        ),
    },
    {
        "id": "S1_14_MENGZHI",
        "num": 14,
        "stage": 1,
        "song": "如果你还爱我",
        "char_id": "@CHAR_MENGZHI",
        "label": "孟致 · 主特写",
        "archetype": "韩素希骨相（26岁冷艳锐利年轻职场女）",
        "ref_image": "_casting_refs/14_MENGZHI.jpg",
        "output_path": "如果你还爱我/assets/01_refs/CAST_CHAR_MENGZHI_3D.png",
        "prompt_detail": (
            "Distinctive sharp cool youthful 26-year-old East Asian woman bone structure: sleek slender angular "
            "face, crisp cool aloof dark eyes, high refined nose bridge, poised natural lips (NO party earrings "
            "or gown from ref), luminous pale youthful skin. Meng Zhi, 26-year-old corporate lawyer, sleek "
            "straight shoulder-length black hair. Wearing a structured muted mist-gray long wool blazer overcoat "
            "over a plain modest white collared blouse. Emotionally drained distant cool gaze, zero smile."
        ),
    },
    {
        "id": "S1_15_XIEXING",
        "num": 15,
        "stage": 1,
        "song": "童话",
        "char_id": "@CHAR_XIEXING",
        "label": "谢星 · 主特写",
        "archetype": "吴磊骨相（阳光诚恳大眼犬系暖男）",
        "ref_image": "_casting_refs/15_XIEXING.jpg",
        "output_path": "童话/assets/01_refs/CAST_CHAR_XIEXING_3D.png",
        "prompt_detail": (
            "Distinctive earnest bright East Asian young man bone structure: clear lively large double-eyelid "
            "eyes with sincere golden-retriever warmth, crisp straight brows, balanced straight nose, clean "
            "energetic youthful jawline. Xie Xing, 25-year-old stage lighting installation artist, soft slightly "
            "tousled warm dark-brown short hair. Wearing a cozy oversized light-camel chunky-knit cable sweater "
            "layered under an unbuttoned relaxed off-white canvas work jacket. Earnest warm sincere expression."
        ),
    },
    {
        "id": "S1_16_BAISHURAN",
        "num": 16,
        "stage": 1,
        "song": "童话",
        "char_id": "@CHAR_BAISHURAN_REHAB",
        "label": "白舒然康复期 · 主特写",
        "archetype": "滨边美波骨相（23岁清透日系治愈少女）",
        "ref_image": "_casting_refs/16_BAISHURAN.jpg",
        "output_path": "童话/assets/01_refs/CAST_CHAR_BAISHURAN_REHAB_3D.png",
        "prompt_detail": (
            "Distinctive delicate youthful 23-year-old Japanese-cinema translucent East Asian woman bone "
            "structure: petite delicate fair oval face, large expressive crystal-clear dark eyes carrying gentle "
            "vulnerability, delicate straight nose, soft natural bare lips (NO red lipstick or pearl earrings "
            "from ref), translucent pale 23-year-old skin. Bai Shuran, 23-year-old picture-book illustrator in "
            "hospital recovery, chest-length softly wavy dark-brown hair. Wearing a soft oversized light-oatmeal "
            "cotton home cardigan over a modest plain high-crewneck off-white cotton lounge top, a minimalist "
            "plain blank white hospital wristband visible on her left wrist (zero text). Delicate pale tired gaze."
        ),
    },
    {
        "id": "S1_17_SONGCHE",
        "num": 17,
        "stage": 1,
        "song": "第一次",
        "char_id": "@CHAR_SONGCHE",
        "label": "宋澈 · 主特写",
        "archetype": "朴宝剑骨相（白净青涩校园学长）",
        "ref_image": "_casting_refs/17_SONGCHE.jpg",
        "output_path": "第一次/assets/01_refs/CAST_CHAR_SONGCHE_3D.png",
        "prompt_detail": (
            "Distinctive pure youthful college-boy East Asian bone structure: bright clean fair youthful face, "
            "clear gentle slightly wide deer eyes, soft neat brows, slim youthful neck and delicate chin, faint "
            "natural blush at the tips of his ears. Song Che, 21-year-old architecture junior, soft neat short "
            "black hair. Wearing an unbuttoned relaxed pale sky-blue cotton button-up shirt over a crisp plain "
            "white crew-neck T-shirt. Shy earnest youthful expression."
        ),
    },
    {
        "id": "S1_18_LITONG",
        "num": 18,
        "stage": 1,
        "song": "第一次",
        "char_id": "@CHAR_LITONG",
        "label": "黎桐 · 主特写",
        "archetype": "赵露思骨相（甜美青春深酒窝女孩）",
        "ref_image": "_casting_refs/18_LITONG.jpg",
        "output_path": "第一次/assets/01_refs/CAST_CHAR_LITONG_3D.png",
        "prompt_detail": (
            "Distinctive radiant sweet college-girl East Asian bone structure: soft youthful round-oval face with "
            "healthy collagen fullness, sparkling crescent smiling eyes, cute refined nose, unmistakable deep "
            "charming dimples on both cheeks as she smiles gently. Li Tong, 20-year-old ceramics sophomore, "
            "bouncy high dark-brown ponytail tied with a plain butter-yellow fabric ribbon. Wearing a modest "
            "breezy cream-white cotton sundress with subtle pale-yellow floral pattern under a lightweight short "
            "white knit cardigan (modest neckline, zero cleavage). Warm luminous gentle smile showing deep dimples."
        ),
    },
    {
        "id": "S1_19_XUZHIXIA",
        "num": 19,
        "stage": 1,
        "song": "雨天",
        "char_id": "@CHAR_XUZHIXIA",
        "label": "许知夏 · 主特写",
        "archetype": "文淇骨相（高眉骨深邃忧郁电影脸）",
        "ref_image": "_casting_refs/19_XUZHIXIA.jpg",
        "output_path": "雨天/assets/01_refs/CAST_CHAR_XUZHIXIA_3D.png",
        "prompt_detail": (
            "Distinctive arthouse cinema East Asian woman bone structure: structured slightly higher brow bone "
            "with deep soulful melancholic eyes, slender slightly short resolute chin, expressive storytelling "
            "quiet vulnerability, natural pale skin with faint cool redness at nose tip. Xu Zhixia, 25-year-old "
            "urban copywriter, shoulder-length straight dark-black hair. Wearing a relaxed mid-length mist-gray "
            "waterproof trench coat over a modest off-white crewneck knit sweater. Quiet vulnerable restrained "
            "expression, zero smile."
        ),
    },
    {
        "id": "S1_20_LIANGYAN",
        "num": 20,
        "stage": 1,
        "song": "雨天",
        "char_id": "@CHAR_LIANGYAN",
        "label": "梁言 · 主特写",
        "archetype": "李到晛骨相（26岁斯文克制清冷建筑师）",
        "ref_image": "_casting_refs/20_LIANGYAN.jpg",
        "output_path": "雨天/assets/01_refs/CAST_CHAR_LIANGYAN_3D.png",
        "prompt_detail": (
            "Distinctive refined youthful 26-year-old East Asian man bone structure: clean sculpted narrow jaw, "
            "expressive slightly cool elongated restrained eyes, straight refined nose, composed poised lips, "
            "smooth clean 26-year-old skin. Liang Yan, 26-year-old structural architect, clean neat short black "
            "hair. Wearing a structured deep charcoal-black long waterproof trench coat over a light-gray "
            "turtleneck knit. Polite distant composed restrained expression, zero smile."
        ),
    },
]

# ---------------------------------------------------------------------------
# STAGE 2: 40 Full-Body Multi-Outfit Standing References (locked to Stage 1!)
# ---------------------------------------------------------------------------
STAGE2_FULLBODY: list[dict[str, Any]] = [
    # --- 1. 不流泪的机场 (4) ---
    {
        "id": "S2_01_YELAN_L1",
        "num": 21,
        "stage": 2,
        "song": "不流泪的机场",
        "char_id": "@CHAR_YELAN (L1 塔台主装)",
        "ref_image": "不流泪的机场/assets/01_refs/CAST_CHAR_YELAN_3D.png",
        "output_path": "不流泪的机场/assets/01_refs/CAST_CHAR_YELAN_FULL_L1_ATC_3D.png",
        "prompt_detail": (
            "Ye Lan, 26-year-old female air traffic controller, neat low black ponytail with stray strands, "
            "wearing matte black single-ear aviation headset with thin boom mic. FULL-BODY OUTFIT (Tower Duty "
            "Look 1): structured dark navy stand-collar short ATC uniform jacket over crisp white collared shirt, "
            "tailored loose-fit charcoal gray wool straight trousers, polished black low-heel leather dress shoes. "
            "Zero text or letters on badges. Calm authentic stance."
        ),
    },
    {
        "id": "S2_02_YELAN_L2",
        "num": 22,
        "stage": 2,
        "song": "不流泪的机场",
        "char_id": "@CHAR_YELAN (L2 廊桥风衣)",
        "ref_image": "不流泪的机场/assets/01_refs/CAST_CHAR_YELAN_3D.png",
        "output_path": "不流泪的机场/assets/01_refs/CAST_CHAR_YELAN_FULL_L2_TRENCH_3D.png",
        "prompt_detail": (
            "Ye Lan, exact same face and neat low black ponytail as reference (NO aviation headset in this "
            "jetbridge farewell outfit). FULL-BODY OUTFIT (Jetbridge Look 2, V02-V04): unbuttoned relaxed pale "
            "slate-blue mid-length loose trench coat layered over her dark navy stand-collar ATC uniform jacket "
            "and crisp white shirt, tailored loose-fit charcoal gray wool straight trousers, black low-heel "
            "leather shoes. Calm restrained gaze."
        ),
    },
    {
        "id": "S2_03_CHENYU_L1",
        "num": 23,
        "stage": 2,
        "song": "不流泪的机场",
        "char_id": "@CHAR_CHENYU (L1 机长大衣)",
        "ref_image": "不流泪的机场/assets/01_refs/CAST_CHAR_CHENYU_3D.png",
        "output_path": "不流泪的机场/assets/01_refs/CAST_CHAR_CHENYU_FULL_L1_CAPTAIN_3D.png",
        "prompt_detail": (
            "Chen Yu, 28-year-old airline captain, exact same face and short black hair as reference. FULL-BODY "
            "OUTFIT (Captain Overcoat Look 1): crisp dark charcoal double-breasted pilot uniform overcoat with "
            "minimal pure gold horizontal geometric shoulder stripes (zero letters or logos), white dress shirt, "
            "solid dark navy tie, tailored loose-fit black straight dress trousers, polished black leather dress "
            "shoes. Tall steady authentic posture."
        ),
    },
    {
        "id": "S2_04_CHENYU_L2",
        "num": 24,
        "stage": 2,
        "song": "不流泪的机场",
        "char_id": "@CHAR_CHENYU (L2 酒店白衬衫)",
        "ref_image": "不流泪的机场/assets/01_refs/CAST_CHAR_CHENYU_3D.png",
        "output_path": "不流泪的机场/assets/01_refs/CAST_CHAR_CHENYU_FULL_L2_HOTEL_3D.png",
        "prompt_detail": (
            "Chen Yu, exact same face and neat short black hair as reference. FULL-BODY OUTFIT (Layover Hotel "
            "Look 2, V10): pilot overcoat and tie completely removed, wearing a crisp long-sleeve white dress "
            "shirt with the top collar button undone and sleeves neatly rolled to forearms, tucked into tailored "
            "loose-fit black straight dress trousers with minimalist black belt, black leather dress shoes. "
            "Subtle weary calm expression."
        ),
    },
    # --- 2. 可以不是你 (4) ---
    {
        "id": "S2_05_QIAONIAN_L1",
        "num": 25,
        "stage": 2,
        "song": "可以不是你",
        "char_id": "@CHAR_QIAONIAN (L1 23岁失色期)",
        "ref_image": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_GRAY_3D.png",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_FULL_L1_GRAY23_3D.png",
        "prompt_detail": (
            "Qiao Nian at 23, exact same face and heavy straight long black hair falling past her chest as "
            "reference. FULL-BODY OUTFIT (Muted Gray Phase Look 1, V02-V05): muted cold-gray structured "
            "below-knee long wool coat worn over a plain black mock-neck knit top, loose charcoal wide-leg "
            "tailored trousers, minimalist black flat leather loafers, clean bare hands with zero paint. "
            "Quiet restrained weary expression, zero smile, muted desaturated studio tone."
        ),
    },
    {
        "id": "S2_06_QIAONIAN_L2",
        "num": 26,
        "stage": 2,
        "song": "可以不是你",
        "char_id": "@CHAR_QIAONIAN (L2 28岁画室装)",
        "ref_image": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_GRAY_3D.png",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png",
        "prompt_detail": (
            "Qiao Nian at 28, EXACT SAME FACE as reference now warm, confident and luminous, hair cut into "
            "breezy shoulder-length layered dark-brown-black short hair. FULL-BODY OUTFIT (Radiant Studio Look 2, "
            "V06-V22): relaxed loose pure-white linen shirt with sleeves rolled to forearms, worn under a natural "
            "beige thick canvas painter's apron splattered organically with cobalt blue, ochre yellow, and "
            "vermilion oil paint streaks, loose light-wash straight blue jeans, worn white canvas sneakers. "
            "Warm confident subtle smile, clean bright studio light."
        ),
    },
    {
        "id": "S2_07_QIAONIAN_L3",
        "num": 27,
        "stage": 2,
        "song": "可以不是你",
        "char_id": "@CHAR_QIAONIAN (L3 28岁书咖装)",
        "ref_image": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_GRAY_3D.png",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_QIAONIAN_FULL_L3_COLOR28_CAFE_3D.png",
        "prompt_detail": (
            "Qiao Nian at 28, EXACT SAME FACE as reference now warm and peaceful, breezy shoulder-length layered "
            "dark-brown-black short hair. FULL-BODY OUTFIT (Book Cafe Look 3, V01/V17-V18): painter apron "
            "completely removed, wearing an unbuttoned warm oatmeal-beige relaxed chunky knit cardigan layered "
            "over a crisp loose white linen shirt, loose light-wash straight blue jeans, clean worn white canvas "
            "sneakers. Warm relaxed gentle expression."
        ),
    },
    {
        "id": "S2_08_FUMINGLANG_L1",
        "num": 28,
        "stage": 2,
        "song": "可以不是你",
        "char_id": "@CHAR_FUMINGLANG (L1 修复师主装)",
        "ref_image": "可以不是你/assets/01_refs/CAST_CHAR_FUMINGLANG_3D.png",
        "output_path": "可以不是你/assets/01_refs/CAST_CHAR_FUMINGLANG_FULL_L1_RESTORER_3D.png",
        "prompt_detail": (
            "Fu Minglang, 29-year-old ancient wood-craft restorer, exact same face and tousled dark hair as "
            "reference. FULL-BODY OUTFIT (Look 1): oversized warm cream chunky-knit crewneck sweater with "
            "casually pushed-up sleeves, thin plain leather cord bracelet on right wrist, loose light-khaki "
            "straight utility trousers, worn light-brown suede desert boots. Warm relaxed gentle smile."
        ),
    },
    # --- 3. 解药 (4) ---
    {
        "id": "S2_09_ZHOUYE_L1",
        "num": 29,
        "stage": 2,
        "song": "解药",
        "char_id": "@CHAR_ZHOUYE (L1 码头大衣装)",
        "ref_image": "解药/assets/01_refs/CAST_CHAR_ZHOUYE_3D.png",
        "output_path": "解药/assets/01_refs/CAST_CHAR_ZHOUYE_FULL_L1_COAT_3D.png",
        "prompt_detail": (
            "Zhou Ye, 30-year-old vintage mechanical watchmaker, exact same weathered sculpted face and retro "
            "short black hair as reference. FULL-BODY OUTFIT (Pier Coat Look 1, V02-V03 & V11-V22): structured "
            "dark charcoal mid-length vintage double-breasted wool overcoat over a dark-charcoal ribbed "
            "turtleneck sweater, loose dark-charcoal wool straight trousers, vintage dark-brown lace-up leather "
            "boots. Quiet composed restrained expression."
        ),
    },
    {
        "id": "S2_10_ZHOUYE_L2",
        "num": 30,
        "stage": 2,
        "song": "解药",
        "char_id": "@CHAR_ZHOUYE (L2 工坊皮围裙)",
        "ref_image": "解药/assets/01_refs/CAST_CHAR_ZHOUYE_3D.png",
        "output_path": "解药/assets/01_refs/CAST_CHAR_ZHOUYE_FULL_L2_WORKSHOP_3D.png",
        "prompt_detail": (
            "Zhou Ye, exact same face and retro short black hair as reference. FULL-BODY OUTFIT (Watchmaker "
            "Workshop Look 2, V04-V11): overcoat removed, wearing a washed dark-brown vintage corduroy button-up "
            "shirt with sleeves neatly rolled to forearms, under a heavy worn dark-espresso canvas-and-leather "
            "watchmaker tool apron with neat pocket stitching (zero text), loose dark-charcoal wool straight "
            "trousers, vintage dark-brown lace-up leather boots. Quiet focused expression."
        ),
    },
    {
        "id": "S2_11_TANGWEI_L1",
        "num": 31,
        "stage": 2,
        "song": "解药",
        "char_id": "@CHAR_TANGWEI (L1 22岁离别装)",
        "ref_image": "解药/assets/01_refs/CAST_CHAR_TANGWEI_22_3D.png",
        "output_path": "解药/assets/01_refs/CAST_CHAR_TANGWEI_FULL_L1_AGE22_3D.png",
        "prompt_detail": (
            "Tang Wei at 22, exact same gentle face and loose long dark-black hair as reference. FULL-BODY "
            "OUTFIT (Farewell Look 1, V02-V03): muted pale-beige mid-length wool trench coat wrapped snugly with "
            "a deep burgundy knitted long scarf, loose cream-gray straight wool trousers, dark-brown low-heel "
            "ankle boots. Soft bittersweet restrained expression."
        ),
    },
    {
        "id": "S2_12_TANGWEI_L2",
        "num": 32,
        "stage": 2,
        "song": "解药",
        "char_id": "@CHAR_TANGWEI (L2 32岁跨年重逢)",
        "ref_image": "解药/assets/01_refs/CAST_CHAR_TANGWEI_22_3D.png",
        "output_path": "解药/assets/01_refs/CAST_CHAR_TANGWEI_FULL_L2_AGE32_3D.png",
        "prompt_detail": (
            "Tang Wei at 32, EXACT SAME GENTLE FACE as reference now mature, peaceful and radiant, long dark "
            "hair gathered neatly into a soft elegant low bun. FULL-BODY OUTFIT (New Year Reunion Look 2, "
            "V13/V16): warm creamy-camel long cashmere overcoat paired with a soft wide ivory cashmere scarf, "
            "loose cream wool straight trousers, warm dark-brown low-heel leather ankle boots. Peaceful serene "
            "gentle smile."
        ),
    },
    # --- 4. 如果有一天 (4) ---
    {
        "id": "S2_13_WENNING_L1",
        "num": 33,
        "stage": 2,
        "song": "如果有一天",
        "char_id": "@CHAR_WENNING (L1 燕麦风衣)",
        "ref_image": "如果有一天/assets/01_refs/CAST_CHAR_WENNING_3D.png",
        "output_path": "如果有一天/assets/01_refs/CAST_CHAR_WENNING_FULL_L1_TRENCH_3D.png",
        "prompt_detail": (
            "Wen Ning, 25-year-old book editor, exact same petite monolid face and warm dark-brown wavy "
            "shoulder-length hair as reference. FULL-BODY OUTFIT (Coastal Trench Look 1): unbuttoned flowing "
            "light oatmeal-beige mid-length trench coat over a warm caramel crewneck fine-knit sweater, loose "
            "deep-khaki pleated midi skirt, vintage brown leather low-heel loafers, thin white wired earphones "
            "draped naturally. Calm gentle gaze."
        ),
    },
    {
        "id": "S2_14_WENNING_L2",
        "num": 34,
        "stage": 2,
        "song": "如果有一天",
        "char_id": "@CHAR_WENNING (L2 室内针织)",
        "ref_image": "如果有一天/assets/01_refs/CAST_CHAR_WENNING_3D.png",
        "output_path": "如果有一天/assets/01_refs/CAST_CHAR_WENNING_FULL_L2_KNIT_3D.png",
        "prompt_detail": (
            "Wen Ning, exact same face and warm dark-brown shoulder-length wavy hair as reference. FULL-BODY "
            "OUTFIT (Train/Indoor Look 2): trench coat removed, wearing the warm caramel crewneck fine-knit "
            "long-sleeve sweater neatly paired with the loose deep-khaki pleated midi skirt, vintage brown "
            "leather low-heel loafers, thin white wired earphones draped over shoulders. Quiet tender expression."
        ),
    },
    {
        "id": "S2_15_CHENGAN_L1",
        "num": 35,
        "stage": 2,
        "song": "如果有一天",
        "char_id": "@CHAR_CHENGAN (L1 深蓝夹克)",
        "ref_image": "如果有一天/assets/01_refs/CAST_CHAR_CHENGAN_3D.png",
        "output_path": "如果有一天/assets/01_refs/CAST_CHAR_CHENGAN_FULL_L1_JACKET_3D.png",
        "prompt_detail": (
            "Cheng An, 26-year-old film photographer, exact same clean monolid face and tousled short black "
            "hair as reference. FULL-BODY OUTFIT (Outdoor Jacket Look 1): relaxed vintage deep navy cotton "
            "utility field jacket over an off-white cotton crewneck shirt, loose charcoal-gray straight casual "
            "trousers, worn off-white vintage canvas sneakers, minimalist silver-and-black vintage 35mm film "
            "camera (zero logos or letters) hanging on a brown leather strap around his neck."
        ),
    },
    {
        "id": "S2_16_CHENGAN_L2",
        "num": 36,
        "stage": 2,
        "song": "如果有一天",
        "char_id": "@CHAR_CHENGAN (L2 轻装打底)",
        "ref_image": "如果有一天/assets/01_refs/CAST_CHAR_CHENGAN_3D.png",
        "output_path": "如果有一天/assets/01_refs/CAST_CHAR_CHENGAN_FULL_L2_TEE_3D.png",
        "prompt_detail": (
            "Cheng An, exact same face and tousled short black hair as reference. FULL-BODY OUTFIT (Indoor / "
            "Memory Look 2): navy jacket removed, wearing a relaxed heavy off-white long-sleeve cotton crewneck "
            "shirt (sleeves slightly pushed up), loose charcoal-gray straight casual trousers, worn off-white "
            "canvas sneakers, minimalist silver-and-black vintage 35mm film camera (zero logos) hanging on a "
            "brown leather strap around his neck."
        ),
    },
    # --- 5. 相信爱 (4) ---
    {
        "id": "S2_17_LUYUAN_L1",
        "num": 37,
        "stage": 2,
        "song": "相信爱",
        "char_id": "@CHAR_LUYUAN (L1 深蓝冲锋衣)",
        "ref_image": "相信爱/assets/01_refs/CAST_CHAR_LUYUAN_3D.png",
        "output_path": "相信爱/assets/01_refs/CAST_CHAR_LUYUAN_FULL_L1_PARKA_3D.png",
        "prompt_detail": (
            "Lu Yuan, 27-year-old coastal lighthouse weather observer, exact same sculpted calm face and "
            "wind-tousled short black hair as reference. FULL-BODY OUTFIT (Coastal Parka Look 1): unbuttoned "
            "relaxed deep ocean-navy hooded waterproof parka over a warm light-oatmeal chunky knit turtleneck "
            "sweater, loose dark-charcoal straight utility trousers, worn dark-brown waterproof leather boots."
        ),
    },
    {
        "id": "S2_18_LUYUAN_L2",
        "num": 38,
        "stage": 2,
        "song": "相信爱",
        "char_id": "@CHAR_LUYUAN (L2 灯塔室内毛衣)",
        "ref_image": "相信爱/assets/01_refs/CAST_CHAR_LUYUAN_3D.png",
        "output_path": "相信爱/assets/01_refs/CAST_CHAR_LUYUAN_FULL_L2_SWEATER_3D.png",
        "prompt_detail": (
            "Lu Yuan, exact same face and natural short black hair as reference. FULL-BODY OUTFIT (Lighthouse "
            "Indoor Look 2): navy parka completely removed, wearing the cozy relaxed warm light-oatmeal chunky "
            "knit turtleneck sweater, loose dark-charcoal straight utility trousers, worn dark-brown leather "
            "boots. Calm hopeful gentle gaze."
        ),
    },
    {
        "id": "S2_19_SHENHE_L1",
        "num": 39,
        "stage": 2,
        "song": "相信爱",
        "char_id": "@CHAR_SHENHE (L1 鹅黄雨衣)",
        "ref_image": "相信爱/assets/01_refs/CAST_CHAR_SHENHE_3D.png",
        "output_path": "相信爱/assets/01_refs/CAST_CHAR_SHENHE_FULL_L1_RAINCOAT_3D.png",
        "prompt_detail": (
            "Shen He, 25-year-old coastal watercolor artist, exact same round-cheeked bright deer-eyed face and "
            "wavy chestnut-brown hair as reference. FULL-BODY OUTFIT (Coastal Rain Jacket Look 1): cheerful "
            "relaxed butter-yellow hooded waterproof rain jacket worn open over a crisp white knit sweater, "
            "loose light-wash straight blue jeans, off-white canvas sneakers, compact natural wooden plein-air "
            "paint box hanging at her hip on a shoulder strap."
        ),
    },
    {
        "id": "S2_20_SHENHE_L2",
        "num": 40,
        "stage": 2,
        "song": "相信爱",
        "char_id": "@CHAR_SHENHE (L2 放晴纯白针织)",
        "ref_image": "相信爱/assets/01_refs/CAST_CHAR_SHENHE_3D.png",
        "output_path": "相信爱/assets/01_refs/CAST_CHAR_SHENHE_FULL_L2_SUNNY_3D.png",
        "prompt_detail": (
            "Shen He, exact same bright expressive face and wavy chestnut-brown shoulder-length hair as "
            "reference. FULL-BODY OUTFIT (Sunny Clearing Look 2): yellow rain jacket removed, wearing a crisp "
            "relaxed pure-white cotton knit crewneck sweater, loose light-wash straight blue jeans, clean "
            "off-white canvas sneakers. Warm radiant cheerful expression."
        ),
    },
    # --- 6. 我信有天 (4) ---
    {
        "id": "S2_21_HEZHE_L1",
        "num": 41,
        "stage": 2,
        "song": "我信有天",
        "char_id": "@CHAR_HEZHE (L1 严冬夹克)",
        "ref_image": "我信有天/assets/01_refs/CAST_CHAR_HEZHE_3D.png",
        "output_path": "我信有天/assets/01_refs/CAST_CHAR_HEZHE_FULL_L1_WINTER_3D.png",
        "prompt_detail": (
            "He Zhe, 23-year-old indie band guitarist, exact same angular rock face and Hong Kong short wolf-cut "
            "black hair as reference. FULL-BODY OUTFIT (Winter Rehearsal Look 1, V02-V14): relaxed washed "
            "charcoal-black workwear jacket over a plain heavy white drop-shoulder T-shirt, loose dark "
            "olive-green multi-pocket cargo straight trousers, worn black high-top canvas sneakers, white "
            "athletic tape wrapped around his right index and middle fingers, plain dark guitar strap across "
            "shoulder (zero letters or logos)."
        ),
    },
    {
        "id": "S2_22_HEZHE_L2",
        "num": 42,
        "stage": 2,
        "song": "我信有天",
        "char_id": "@CHAR_HEZHE (L2 盛夏舞台白T)",
        "ref_image": "我信有天/assets/01_refs/CAST_CHAR_HEZHE_3D.png",
        "output_path": "我信有天/assets/01_refs/CAST_CHAR_HEZHE_FULL_L2_SUMMER_3D.png",
        "prompt_detail": (
            "He Zhe, exact same angular face and short wolf-cut black hair as reference. FULL-BODY OUTFIT "
            "(Summer Festival Stage Look 2, V15-V22): jacket completely removed, wearing ONLY a crisp plain "
            "heavy white drop-shoulder short-sleeve cotton T-shirt (zero print or logos), loose dark olive-green "
            "multi-pocket cargo straight trousers, worn black high-top canvas sneakers, white athletic tape "
            "wrapped around his right index and middle fingers. Determined energetic rock frontman stance."
        ),
    },
    {
        "id": "S2_23_LUOXIAO_L1",
        "num": 43,
        "stage": 2,
        "song": "我信有天",
        "char_id": "@CHAR_LUOXIAO (L1 严冬棒球服)",
        "ref_image": "我信有天/assets/01_refs/CAST_CHAR_LUOXIAO_3D.png",
        "output_path": "我信有天/assets/01_refs/CAST_CHAR_LUOXIAO_FULL_L1_WINTER_3D.png",
        "prompt_detail": (
            "Luo Xiao, 24-year-old drummer, exact same broad rugged tanned face and crisp buzz-cut short black "
            "hair as reference. FULL-BODY OUTFIT (Winter Look 1, V03-V14): oversized retro deep burgundy-and-"
            "navy varsity jacket (zero letters or patches) over a black pullover hoodie, loose washed light-gray "
            "wide-leg denim jeans, scuffed retro skate sneakers."
        ),
    },
    {
        "id": "S2_24_LUOXIAO_L2",
        "num": 44,
        "stage": 2,
        "song": "我信有天",
        "char_id": "@CHAR_LUOXIAO (L2 盛夏舞台黑T)",
        "ref_image": "我信有天/assets/01_refs/CAST_CHAR_LUOXIAO_3D.png",
        "output_path": "我信有天/assets/01_refs/CAST_CHAR_LUOXIAO_FULL_L2_SUMMER_3D.png",
        "prompt_detail": (
            "Luo Xiao, exact same rugged tanned face and crisp buzz-cut hair as reference. FULL-BODY OUTFIT "
            "(Summer Festival Stage Look 2, V15-V22): varsity jacket and hoodie completely removed, wearing an "
            "oversized washed charcoal-black heavy short-sleeve cotton T-shirt (zero print or logos), loose "
            "washed light-gray wide-leg denim jeans, scuffed retro skate sneakers, holding a pair of scuffed "
            "natural wooden drumsticks casually in his right hand."
        ),
    },
    # --- 7. 如果你还爱我 (4) ---
    {
        "id": "S2_25_JIANGCHENG_L1",
        "num": 45,
        "stage": 2,
        "song": "如果你还爱我",
        "char_id": "@CHAR_JIANGCHENG (L1 室外大衣)",
        "ref_image": "如果你还爱我/assets/01_refs/CAST_CHAR_JIANGCHENG_3D.png",
        "output_path": "如果你还爱我/assets/01_refs/CAST_CHAR_JIANGCHENG_FULL_L1_OVERCOAT_3D.png",
        "prompt_detail": (
            "Jiang Cheng, 28-year-old lighting designer, exact same slender tender melancholic face and short "
            "dark-black hair as reference. FULL-BODY OUTFIT (Outdoor Departure Look 1, V08-V22): tailored "
            "relaxed mid-length muted oatmeal-gray double-faced wool overcoat over a dark charcoal fine-knit "
            "crewneck sweater, loose dark-charcoal wool straight trousers, black winter leather boots, plain "
            "worn deep-navy canvas duffel travel bag slung over his right shoulder. Quietly melancholic, zero smile."
        ),
    },
    {
        "id": "S2_26_JIANGCHENG_L2",
        "num": 46,
        "stage": 2,
        "song": "如果你还爱我",
        "char_id": "@CHAR_JIANGCHENG (L2 室内毛衣)",
        "ref_image": "如果你还爱我/assets/01_refs/CAST_CHAR_JIANGCHENG_3D.png",
        "output_path": "如果你还爱我/assets/01_refs/CAST_CHAR_JIANGCHENG_FULL_L2_INDOOR_3D.png",
        "prompt_detail": (
            "Jiang Cheng, exact same face and short dark-black hair as reference. FULL-BODY OUTFIT (Indoor "
            "Apartment Look 2, V01-V07): overcoat and travel bag completely removed, wearing a dark charcoal "
            "fine-knit crewneck cashmere sweater, loose dark-charcoal wool straight trousers, minimalist dark "
            "slip-on leather shoes. Quietly restrained tired expression, zero smile."
        ),
    },
    {
        "id": "S2_27_MENGZHI_L1",
        "num": 47,
        "stage": 2,
        "song": "如果你还爱我",
        "char_id": "@CHAR_MENGZHI (L1 西装大衣)",
        "ref_image": "如果你还爱我/assets/01_refs/CAST_CHAR_MENGZHI_3D.png",
        "output_path": "如果你还爱我/assets/01_refs/CAST_CHAR_MENGZHI_FULL_L1_BLAZER_3D.png",
        "prompt_detail": (
            "Meng Zhi, 27-year-old corporate lawyer, exact same high-cheekbone sharp cool face and sleek "
            "straight shoulder-length black hair as reference. FULL-BODY OUTFIT (Executive Coat Look 1): "
            "structured muted mist-gray long wool blazer overcoat over a plain modest white blouse, loose "
            "dark-gray tailored straight trousers, sleek black low-heel leather shoes. Cool distant gaze, zero smile."
        ),
    },
    {
        "id": "S2_28_MENGZHI_L2",
        "num": 48,
        "stage": 2,
        "song": "如果你还爱我",
        "char_id": "@CHAR_MENGZHI (L2 室内白衬衫)",
        "ref_image": "如果你还爱我/assets/01_refs/CAST_CHAR_MENGZHI_3D.png",
        "output_path": "如果你还爱我/assets/01_refs/CAST_CHAR_MENGZHI_FULL_L2_BLOUSE_3D.png",
        "prompt_detail": (
            "Meng Zhi, exact same sharp cool face and sleek straight shoulder-length black hair as reference. "
            "FULL-BODY OUTFIT (Indoor Look 2): wool overcoat removed, wearing a crisp modest plain white "
            "long-sleeve tailored silk-cotton blouse neatly tucked into loose dark-gray straight tailored "
            "trousers, sleek black low-heel leather shoes. Composed distant tired gaze, zero smile."
        ),
    },
    # --- 8. 童话 (4) ---
    {
        "id": "S2_29_XIEXING_L1",
        "num": 49,
        "stage": 2,
        "song": "童话",
        "char_id": "@CHAR_XIEXING (L1 外出工装)",
        "ref_image": "童话/assets/01_refs/CAST_CHAR_XIEXING_3D.png",
        "output_path": "童话/assets/01_refs/CAST_CHAR_XIEXING_FULL_L1_JACKET_3D.png",
        "prompt_detail": (
            "Xie Xing, 25-year-old stage lighting installation artist, exact same earnest bright-eyed face and "
            "warm dark-brown tousled hair as reference. FULL-BODY OUTFIT (Outdoor Jacket Look 1, V04 & V09-V21): "
            "unbuttoned relaxed off-white canvas work jacket layered over a cozy oversized light-camel "
            "chunky-knit cable crewneck sweater, loose dark-brown corduroy straight trousers, worn brown leather "
            "work boots."
        ),
    },
    {
        "id": "S2_30_XIEXING_L2",
        "num": 50,
        "stage": 2,
        "song": "童话",
        "char_id": "@CHAR_XIEXING (L2 施工创可贴)",
        "ref_image": "童话/assets/01_refs/CAST_CHAR_XIEXING_3D.png",
        "output_path": "童话/assets/01_refs/CAST_CHAR_XIEXING_FULL_L2_WORK_3D.png",
        "prompt_detail": (
            "Xie Xing, exact same earnest warm face and warm dark-brown short hair as reference. FULL-BODY "
            "OUTFIT (Workshop Building Look 2, V05-V08): canvas work jacket completely removed, wearing the "
            "cozy oversized light-camel chunky-knit cable sweater with sleeves casually pushed up to forearms, "
            "two small plain beige adhesive bandages neatly wrapped around his right index and middle fingers, "
            "loose dark-brown corduroy straight trousers, worn brown leather work boots."
        ),
    },
    {
        "id": "S2_31_BAISHURAN_L1",
        "num": 51,
        "stage": 2,
        "song": "童话",
        "char_id": "@CHAR_BAISHURAN (L1 康复居家装)",
        "ref_image": "童话/assets/01_refs/CAST_CHAR_BAISHURAN_REHAB_3D.png",
        "output_path": "童话/assets/01_refs/CAST_CHAR_BAISHURAN_FULL_L1_REHAB_3D.png",
        "prompt_detail": (
            "Bai Shuran, 24-year-old picture-book illustrator, exact same delicate pale downturned-eye face and "
            "chest-length softly wavy dark-brown hair as reference. FULL-BODY OUTFIT (Rehab Room Look 1, "
            "V01-V03): soft oversized light-oatmeal cotton home cardigan worn over a modest plain high-crewneck "
            "off-white cotton top and loose plain off-white cotton lounge trousers, soft pale-beige indoor flat "
            "slip-on shoes, a minimalist plain blank white hospital wristband clearly visible on her left wrist "
            "(zero text). Delicate pale tired expression."
        ),
    },
    {
        "id": "S2_32_BAISHURAN_L2",
        "num": 52,
        "stage": 2,
        "song": "童话",
        "char_id": "@CHAR_BAISHURAN (L2 康复星光装)",
        "ref_image": "童话/assets/01_refs/CAST_CHAR_BAISHURAN_REHAB_3D.png",
        "output_path": "童话/assets/01_refs/CAST_CHAR_BAISHURAN_FULL_L2_OUT_3D.png",
        "prompt_detail": (
            "Bai Shuran, EXACT SAME DELICATE FACE and softly wavy dark-brown hair as reference, now healthier "
            "and softly luminous, HOSPITAL WRISTBAND COMPLETELY REMOVED (both wrists 100% bare). FULL-BODY "
            "OUTFIT (Recovered Starlight Look 2, V09-V21): cozy cream-white long knit cardigan layered over a "
            "modest soft mist-blue cotton midi dress, wrapped warmly around her shoulders in a large warm-apricot "
            "woven shawl scarf, flat cream round-toe leather shoes. Healthy warm luminous gentle smile."
        ),
    },
    # --- 9. 第一次 (4) ---
    {
        "id": "S2_33_SONGCHE_L1",
        "num": 53,
        "stage": 2,
        "song": "第一次",
        "char_id": "@CHAR_SONGCHE (L1 浅蓝衬衫装)",
        "ref_image": "第一次/assets/01_refs/CAST_CHAR_SONGCHE_3D.png",
        "output_path": "第一次/assets/01_refs/CAST_CHAR_SONGCHE_FULL_L1_SHIRT_3D.png",
        "prompt_detail": (
            "Song Che, 21-year-old college junior, exact same bright clean youthful face, soft short black hair "
            "and faintly blushing ear tips as reference. FULL-BODY OUTFIT (Summer Main Look 1, V01-V16): "
            "unbuttoned relaxed pale sky-blue cotton button-up shirt with sleeves rolled to forearms over a "
            "crisp plain white crew-neck T-shirt, loose off-white straight cotton chino trousers, clean white "
            "low-top canvas sneakers."
        ),
    },
    {
        "id": "S2_34_SONGCHE_L2",
        "num": 54,
        "stage": 2,
        "song": "第一次",
        "char_id": "@CHAR_SONGCHE (L2 清晨纯白T)",
        "ref_image": "第一次/assets/01_refs/CAST_CHAR_SONGCHE_3D.png",
        "output_path": "第一次/assets/01_refs/CAST_CHAR_SONGCHE_FULL_L2_TEE_3D.png",
        "prompt_detail": (
            "Song Che, exact same bright youthful face and short black hair as reference. FULL-BODY OUTFIT "
            "(Sunrise Look 2, V17-V22): pale blue outer shirt completely removed, wearing ONLY the crisp plain "
            "white short-sleeve cotton crew-neck T-shirt (zero logos), loose off-white straight cotton chino "
            "trousers, clean white low-top canvas sneakers. Shy warm gentle smile."
        ),
    },
    {
        "id": "S2_35_LITONG_L1",
        "num": 55,
        "stage": 2,
        "song": "第一次",
        "char_id": "@CHAR_LITONG (L1 碎花裙开衫)",
        "ref_image": "第一次/assets/01_refs/CAST_CHAR_LITONG_3D.png",
        "output_path": "第一次/assets/01_refs/CAST_CHAR_LITONG_FULL_L1_DRESS_3D.png",
        "prompt_detail": (
            "Li Tong, 20-year-old college sophomore, exact same radiant youthful face with deep charming dimples "
            "on both cheeks and bouncy high dark-brown ponytail tied with a plain butter-yellow fabric ribbon as "
            "reference. FULL-BODY OUTFIT (Summer Main Look 1, V01-V16): modest breezy cream-white cotton midi "
            "dress with subtle pale-yellow floral pattern under a lightweight short white knit cardigan, small "
            "light-brown woven straw crossbody bag, clean white canvas sneakers. Warm gentle dimpled smile."
        ),
    },
    {
        "id": "S2_36_LITONG_L2",
        "num": 56,
        "stage": 2,
        "song": "第一次",
        "char_id": "@CHAR_LITONG (L2 披浅蓝衬衫)",
        "ref_image": "第一次/assets/01_refs/CAST_CHAR_LITONG_3D.png",
        "output_path": "第一次/assets/01_refs/CAST_CHAR_LITONG_FULL_L2_DRAPED_3D.png",
        "prompt_detail": (
            "Li Tong, exact same radiant youthful face with deep dimples and bouncy high dark-brown ponytail "
            "with butter-yellow ribbon as reference. FULL-BODY OUTFIT (Sunrise Look 2, V17-V22): wearing the "
            "modest cream-white pale-yellow floral cotton midi dress, now with an oversized pale sky-blue men's "
            "cotton button-up shirt draped warmly over her shoulders (replacing the white knit cardigan), clean "
            "white canvas sneakers. Cozy blissful warm dimpled smile."
        ),
    },
    # --- 10. 雨天 (4) ---
    {
        "id": "S2_37_XUZHIXIA_L1",
        "num": 57,
        "stage": 2,
        "song": "雨天",
        "char_id": "@CHAR_XUZHIXIA (L1 雾灰风衣)",
        "ref_image": "雨天/assets/01_refs/CAST_CHAR_XUZHIXIA_3D.png",
        "output_path": "雨天/assets/01_refs/CAST_CHAR_XUZHIXIA_FULL_L1_TRENCH_3D.png",
        "prompt_detail": (
            "Xu Zhixia, 25-year-old urban copywriter, exact same soulful deep-eyed melancholic face and "
            "shoulder-length straight dark-black hair as reference. FULL-BODY OUTFIT (Rainy Street Look 1): "
            "relaxed mid-length mist-gray waterproof trench coat worn unbuttoned with loose belt hanging, over "
            "an off-white crewneck knit sweater, loose charcoal-gray straight trousers, matte black waterproof "
            "Chelsea ankle boots. Quiet vulnerable expression, zero smile."
        ),
    },
    {
        "id": "S2_38_XUZHIXIA_L2",
        "num": 58,
        "stage": 2,
        "song": "雨天",
        "char_id": "@CHAR_XUZHIXIA (L2 室内毛衣)",
        "ref_image": "雨天/assets/01_refs/CAST_CHAR_XUZHIXIA_3D.png",
        "output_path": "雨天/assets/01_refs/CAST_CHAR_XUZHIXIA_FULL_L2_INDOOR_3D.png",
        "prompt_detail": (
            "Xu Zhixia, exact same soulful melancholic face and shoulder-length straight dark-black hair as "
            "reference. FULL-BODY OUTFIT (Indoor / Memory Look 2): trench coat completely removed, wearing the "
            "soft off-white cotton crewneck fine-knit sweater, loose charcoal-gray straight trousers, matte "
            "black Chelsea ankle boots. Quiet gentle restrained gaze."
        ),
    },
    {
        "id": "S2_39_LIANGYAN_L1",
        "num": 59,
        "stage": 2,
        "song": "雨天",
        "char_id": "@CHAR_LIANGYAN (L1 炭黑风衣长伞)",
        "ref_image": "雨天/assets/01_refs/CAST_CHAR_LIANGYAN_3D.png",
        "output_path": "雨天/assets/01_refs/CAST_CHAR_LIANGYAN_FULL_L1_TRENCH_3D.png",
        "prompt_detail": (
            "Liang Yan, 27-year-old structural architect, exact same refined deep-set restrained face and neat "
            "short black hair as reference. FULL-BODY OUTFIT (Rainy Street Look 1): structured deep charcoal-"
            "black long waterproof trench coat over a light-gray turtleneck knit sweater, loose black straight "
            "tailored trousers, polished black leather dress shoes, holding a closed deep navy-blue long "
            "umbrella with a curved natural wood handle vertically at his side. Composed polite distant gaze, "
            "zero smile."
        ),
    },
    {
        "id": "S2_40_LIANGYAN_L2",
        "num": 60,
        "stage": 2,
        "song": "雨天",
        "char_id": "@CHAR_LIANGYAN (L2 室内高领)",
        "ref_image": "雨天/assets/01_refs/CAST_CHAR_LIANGYAN_3D.png",
        "output_path": "雨天/assets/01_refs/CAST_CHAR_LIANGYAN_FULL_L2_INDOOR_3D.png",
        "prompt_detail": (
            "Liang Yan, exact same refined composed face and neat short black hair as reference. FULL-BODY "
            "OUTFIT (Indoor / Memory Look 2): overcoat and umbrella completely removed, wearing a crisp fine-knit "
            "light-gray turtleneck sweater, loose black straight tailored trousers, polished black leather dress "
            "shoes. Calm refined composed expression."
        ),
    },
]

ALL_TASKS = STAGE1_PORTRAITS + STAGE2_FULLBODY


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def pace_request(min_interval: float) -> None:
    """Thread-safe start pacer so we stay safely under Mengma AI's 10 req/min limit."""
    global _LAST_START_TS
    if min_interval <= 0:
        return
    with PACE_LOCK:
        now = time.time()
        wait = _LAST_START_TS + min_interval - now
        if wait > 0:
            time.sleep(wait)
        _LAST_START_TS = time.time()


def build_prompt(task: dict[str, Any]) -> str:
    if task["stage"] == 1:
        return (
            f"{STYLE_3D_BASE} {PORTRAIT_FRAMING} {BONE_TRANSFER_CLAUSE} "
            f"{task['prompt_detail']} Strictly avoid: {NEGATIVE_PROMPT}."
        )
    return (
        f"{STYLE_3D_BASE} {FULLBODY_FRAMING} {IDENTITY_LOCK_CLAUSE} "
        f"{task['prompt_detail']} Strictly avoid: {NEGATIVE_PROMPT}."
    )


def prepare_ref_upload(ref_path: Path, max_edge: int = 1200) -> tuple[str, io.BytesIO, str]:
    im = Image.open(ref_path).convert("RGB")
    w, h = im.size
    if max(w, h) > max_edge:
        scale = max_edge / max(w, h)
        im = im.resize((int(w * scale), int(h * scale)), getattr(Image, "Resampling", Image).LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=92, optimize=True)
    buf.seek(0)
    return (ref_path.with_suffix(".jpg").name, buf, "image/jpeg")


def extract_image_bytes(resp_json: dict[str, Any], timeout: int = 120) -> bytes:
    data = resp_json.get("data")
    if not data or not isinstance(data, list):
        raise RuntimeError(f"Unexpected API response: {str(resp_json)[:400]}")
    item = data[0]
    if item.get("b64_json"):
        return base64.b64decode(item["b64_json"])
    if item.get("url"):
        r = requests.get(item["url"], timeout=timeout)
        r.raise_for_status()
        return r.content
    raise RuntimeError(f"Missing b64_json/url: {str(item)[:400]}")


def ensure_valid_png(raw_bytes: bytes) -> tuple[bytes, int, int]:
    if not raw_bytes or len(raw_bytes) < 1024:
        raise RuntimeError(f"Empty image bytes ({len(raw_bytes)})")
    im = Image.open(io.BytesIO(raw_bytes))
    im.load()
    w, h = im.size
    if w < 256 or h < 256:
        raise RuntimeError(f"Resolution too small: {w}x{h}")
    if im.format == "PNG":
        return raw_bytes, w, h
    out = io.BytesIO()
    im.save(out, format="PNG", optimize=True)
    return out.getvalue(), w, h


def generate_one(
    task: dict[str, Any],
    base_url: str,
    api_key: str,
    model: str,
    size: str,
    quality: str,
    retries: int,
    min_interval: float,
    overwrite: bool,
    existing_rec: dict[str, Any] | None,
    timeout: int = 240,
) -> dict[str, Any]:
    out_path = ROOT / task["output_path"]
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if out_path.exists() and not overwrite and out_path.stat().st_size > 10240:
        if existing_rec and existing_rec.get("status") == "OK":
            return existing_rec
        im = Image.open(out_path)
        w, h = im.size
        return {
            "num": task["num"],
            "id": task["id"],
            "stage": task["stage"],
            "song": task["song"],
            "char_id": task["char_id"],
            "output_path": task["output_path"],
            "ref_image": task["ref_image"],
            "status": "OK",
            "elapsed_sec": 0.0,
            "size_px": f"{w}x{h}",
            "size_kb": round(out_path.stat().st_size / 1024, 1),
            "attempts": 0,
            "quality": "cached",
            "error": "",
        }

    ref_path = ROOT / task["ref_image"]
    if not ref_path.exists() or ref_path.stat().st_size < 1024:
        raise FileNotFoundError(f"Missing reference image for {task['id']}: {ref_path}")

    headers = {"Authorization": "Bearer " + api_key}
    prompt = build_prompt(task)
    cur_quality = quality
    t0 = time.time()
    last_err = ""

    for attempt in range(1, retries + 2):
        pace_request(min_interval)
        try:
            url = f"{base_url.rstrip('/')}/images/edits"
            fname, buf, mime = prepare_ref_upload(ref_path)
            data_fields = {
                "model": model,
                "prompt": prompt,
                "size": size,
                "quality": cur_quality,
                "background": "opaque",
                "output_format": "png",
            }
            resp = requests.post(
                url,
                headers=headers,
                data=data_fields,
                files=[("image", (fname, buf, mime))],
                timeout=timeout,
            )

            if resp.status_code in (429, 500, 502, 503, 504, 520, 522, 524) and attempt <= retries:
                body_low = resp.text.lower()
                if resp.status_code == 524 and cur_quality == "high":
                    cur_quality = "medium"
                wait_s = 16 if "rate_limit" in body_low else (10 if resp.status_code == 429 else 6 * attempt)
                print(
                    f"  [WARN] #{task['num']:02d} {task['id']} HTTP {resp.status_code} "
                    f"(try {attempt}/{retries+1}), retry in {wait_s}s...",
                    flush=True,
                )
                time.sleep(wait_s)
                continue

            if resp.status_code >= 400:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:350]}")

            raw_bytes = extract_image_bytes(resp.json(), timeout=120)
            png_bytes, w, h = ensure_valid_png(raw_bytes)
            out_path.write_bytes(png_bytes)
            elapsed = round(time.time() - t0, 2)
            size_kb = round(len(png_bytes) / 1024, 1)
            print(
                f"  [OK]   #{task['num']:02d} {task['id']:22s} -> {task['output_path']} "
                f"({w}x{h}, {size_kb} KB, {elapsed}s, q={cur_quality}, try={attempt})",
                flush=True,
            )
            return {
                "num": task["num"],
                "id": task["id"],
                "stage": task["stage"],
                "song": task["song"],
                "char_id": task["char_id"],
                "output_path": task["output_path"],
                "ref_image": task["ref_image"],
                "status": "OK",
                "elapsed_sec": elapsed,
                "size_px": f"{w}x{h}",
                "size_kb": size_kb,
                "attempts": attempt,
                "quality": cur_quality,
                "error": "",
            }
        except Exception as exc:
            last_err = str(exc)
            if attempt <= retries:
                wait_s = 6 * attempt
                print(
                    f"  [WARN] #{task['num']:02d} {task['id']} err: {last_err[:150]} "
                    f"(try {attempt}/{retries+1}), retry in {wait_s}s...",
                    flush=True,
                )
                time.sleep(wait_s)
            else:
                break

    elapsed = round(time.time() - t0, 2)
    print(f"  [FAIL] #{task['num']:02d} {task['id']} ({elapsed}s): {last_err}", flush=True)
    return {
        "num": task["num"],
        "id": task["id"],
        "stage": task["stage"],
        "song": task["song"],
        "char_id": task["char_id"],
        "output_path": task["output_path"],
        "ref_image": task["ref_image"],
        "status": "FAIL",
        "elapsed_sec": elapsed,
        "size_px": "-",
        "size_kb": 0.0,
        "attempts": retries + 1,
        "quality": cur_quality,
        "error": last_err,
    }


def make_qc_sheets(qc_dir: Path) -> list[Path]:
    qc_dir.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []

    def render_grid(items: list[tuple[str, Path]], cols: int, filename: str, cw: int = 300, ch: int = 450) -> Path | None:
        existing = [(lbl, p) for lbl, p in items if p.exists() and p.stat().st_size > 1024]
        if not existing:
            return None
        hh, pad = 34, 12
        rows = (len(existing) + cols - 1) // cols
        canvas = Image.new("RGB", (cols * cw + (cols + 1) * pad, rows * (ch + hh) + (rows + 1) * pad), (22, 24, 28))
        draw = ImageDraw.Draw(canvas)
        for idx, (lbl, path) in enumerate(existing):
            r, c = divmod(idx, cols)
            x = pad + c * (cw + pad)
            y = pad + r * (ch + hh + pad)
            draw.rectangle([x, y, x + cw, y + hh], fill=(42, 46, 54))
            draw.text((x + 6, y + 10), lbl.encode("ascii", "ignore").decode()[:34], fill=(240, 240, 240))
            im = Image.open(path).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS)
            canvas.paste(im, (x, y + hh))
        dest = qc_dir / filename
        canvas.save(dest, format="JPEG", quality=88)
        return dest

    # Stage 1: all 20 distinct master faces in 2 clean sheets of 10 (5x2)
    s1_a = [(t["id"], ROOT / t["output_path"]) for t in STAGE1_PORTRAITS[:10]]
    s1_b = [(t["id"], ROOT / t["output_path"]) for t in STAGE1_PORTRAITS[10:]]
    for items, fname in [(s1_a, "v2_s1_faces_01_10.jpg"), (s1_b, "v2_s1_faces_11_20.jpg")]:
        p = render_grid(items, 5, fname)
        if p:
            saved.append(p)

    # Stage 2: 40 full-body outfits in 4 clean sheets of 10 (5x2)
    for idx in range(4):
        chunk = STAGE2_FULLBODY[idx * 10 : (idx + 1) * 10]
        items = [(t["id"], ROOT / t["output_path"]) for t in chunk]
        p = render_grid(items, 5, f"v2_s2_fullbody_{idx*10+1:02d}_{(idx+1)*10:02d}.jpg")
        if p:
            saved.append(p)

    return saved


def save_report(results: dict[str, dict[str, Any]], model: str, size: str) -> None:
    with REPORT_LOCK:
        ordered = [results[t["id"]] for t in ALL_TASKS if t["id"] in results]
        REPORT_PATH.write_text(
            json.dumps(
                {
                    "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "model": model,
                    "size": size,
                    "total": len(ordered),
                    "ok": sum(1 for r in ordered if r["status"] == "OK"),
                    "fail": sum(1 for r in ordered if r["status"] != "OK"),
                    "results": ordered,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )


def main() -> int:
    load_dotenv(ROOT / ".env")
    parser = argparse.ArgumentParser(description="Generate V2 60 distinct-face + multi-outfit full-body casting assets.")
    parser.add_argument("--stage", choices=["1", "2", "all"], default="all")
    parser.add_argument("--ids", default="", help="Comma-separated task IDs or numbers")
    parser.add_argument("--concurrency", type=int, default=4, help="Concurrent workers (max 4 for key)")
    parser.add_argument("--min-interval", type=float, default=6.5, help="Min seconds between request starts")
    parser.add_argument("--model", default=os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst"))
    parser.add_argument("--base-url", default=os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1"))
    parser.add_argument("--size", default="1024x1536")
    parser.add_argument("--quality", default="high", choices=["low", "medium", "high"])
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--qc-dir", default="/root/.gemini/antigravity/brain/b506c8eb-6e9f-4f4b-918b-666cf3198821/scratch/qc")
    args = parser.parse_args()

    api_key = os.environ.get("GPT_IMAGE_API_KEY", "").strip()
    if not api_key:
        print("ERROR: GPT_IMAGE_API_KEY missing", file=sys.stderr)
        return 1

    results: dict[str, dict[str, Any]] = {}
    if REPORT_PATH.exists():
        try:
            prev = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
            for r in prev.get("results", []):
                results[r["id"]] = r
        except Exception:
            pass

    wanted = {x.strip() for x in args.ids.split(",") if x.strip()} if args.ids else None

    def select(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
        if wanted is None:
            return tasks
        return [t for t in tasks if t["id"] in wanted or str(t["num"]) in wanted or f"{t['num']:02d}" in wanted]

    print(
        f"=== V2 60-Asset Casting Generator | model={args.model} | size={args.size} | "
        f"quality={args.quality} | concurrency={args.concurrency} | pace={args.min_interval}s ===",
        flush=True,
    )

    t_all = time.time()

    def run_stage(label: str, tasks: list[dict[str, Any]]) -> None:
        if not tasks:
            return
        print(f"\n--- {label}: {len(tasks)} tasks (concurrency={args.concurrency}) ---", flush=True)
        with ThreadPoolExecutor(max_workers=min(args.concurrency, len(tasks))) as pool:
            futs = {
                pool.submit(
                    generate_one,
                    t,
                    args.base_url,
                    api_key,
                    args.model,
                    args.size,
                    args.quality,
                    args.retries,
                    args.min_interval,
                    args.overwrite,
                    results.get(t["id"]),
                ): t["id"]
                for t in tasks
            }
            for fut in as_completed(futs):
                res = fut.result()
                results[res["id"]] = res
                save_report(results, args.model, args.size)

    if args.stage in ("1", "all"):
        run_stage("Stage 1 (20 Distinct Master Close-Up Portraits)", select(STAGE1_PORTRAITS))
    if args.stage in ("2", "all"):
        run_stage("Stage 2 (40 Multi-Outfit Full-Body Standing Shots)", select(STAGE2_FULLBODY))

    sheets = make_qc_sheets(Path(args.qc_dir))
    elapsed = round(time.time() - t_all, 1)
    ok_cnt = sum(1 for t in ALL_TASKS if t["id"] in results and results[t["id"]]["status"] == "OK")
    fail_cnt = sum(1 for t in ALL_TASKS if t["id"] in results and results[t["id"]]["status"] != "OK")
    print(f"\n=== Completed in {elapsed}s | OK={ok_cnt}, FAIL={fail_cnt} ===", flush=True)
    if sheets:
        print("QC Sheets:", ", ".join(str(p) for p in sheets), flush=True)
    return 0 if fail_cnt == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
