#!/usr/bin/env python3
"""
Song #2 《可以不是你 · 把色彩还给自己》 End-to-End Keyframe + Local A800 MiniMax H3 I2V Pipeline.

- Strict 3-act color & weather isolation (ZERO rain anywhere in this MV!):
    * V01, V17, V18: Warm sunlit corner vintage book cafe (Qiao Nian 28yo short hair, Look 3 cardigan)
    * V02-V05: Severely desaturated cold monochrome gray apartment/bathroom, dry overcast (Qiao Nian 23yo long hair, Look 1 gray coat)
    * V06-V09: Vivid golden-sunbeam studio paint-splash awakening (Qiao Nian 28yo short hair, Look 2 white linen + paint apron)
    * V10-V16, V19-V22: Crisp clear sunny autumn coastal cliff meadow & sunset sparklers (Qiao Nian Look 2 + Fu Minglang Look 1)
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import os
import random
import shutil
import sys
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import requests
from PIL import Image, ImageDraw

SONG_DIR = Path(__file__).resolve().parent
STUDIO_ROOT = SONG_DIR.parent
REFS_DIR = SONG_DIR / "assets" / "01_refs"
KEY_DIR = SONG_DIR / "keyframes"
CLIP_DIR = SONG_DIR / "clips"

COMFY_BASE_URL = os.environ.get("COMFY_BASE_URL", "http://127.0.0.1:8188").rstrip("/")
COMFY_OUT_DIR = Path(os.environ.get("COMFY_OUTPUT_DIR", "/mnt/data/minimax-h3/ComfyUI/output"))

DEFAULT_UNET = "minimax_h3_fl2va_pruned_int8_convrot.safetensors"
DEFAULT_CLIP = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
DEFAULT_VIDEO_VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
DEFAULT_AUDIO_VAE = "minimax_h3_audio_vae_fp32.safetensors"
DEFAULT_TURBO_LORA = "minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors"

PACE_LOCK = threading.Lock()
_LAST_START = 0.0

GLOBAL_STYLE_3D = (
    "Hyper-realistic 3D CGI modern urban cinema film still, Unreal Engine 5 MetaHuman & Octane Render "
    "feature-film quality, true-to-life East Asian 7.5-head adult anatomical proportions (NOT Pixar/cartoon/anime), "
    "photorealistic skin subsurface scattering with fine natural pores, realistic iris reflections, individual "
    "hair strands, rich tactile canvas and fabric textures, 16:9 widescreen anamorphic cinema aspect ratio, "
    "natural film grain, shallow depth of field. STRICTLY ZERO text, ZERO letters, ZERO numbers, ZERO logos, "
    "ZERO watermarks, ZERO subtitles anywhere in the frame."
)

NEGATIVE_TAIL = (
    " Strictly avoid: rain, rainstorm, wet umbrella, Pixar, cartoon, anime, plastic skin, text, letters, "
    "numbers, readable vinyl labels, dates, watermarks, subtitles, logos, extra fingers, distorted hands."
)

I2V_SILENT_SUFFIX = (
    " Hyper-realistic 3D cinema film motion, smooth natural physics, no speaking, no subtitles, "
    "no on-screen text, no watermark, natural gaze away from camera."
)

SHOTS: list[dict[str, Any]] = [
    {
        "id": "V01", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L3_COLOR28_CAFE_3D.png"],
        "key_prompt": (
            "Warm afternoon sunlit vintage corner book cafe interior, shot on 85mm lens. Golden sunbeams slant "
            "across a rich dark walnut wooden counter with floating dust motes. In the left foreground, a sleek "
            "retro vinyl turntable spins a black record with a plain matte terracotta-red paper center circle "
            "(STRICTLY zero letters or text), metal tonearm resting cleanly on the grooves. In the softly sunlit "
            "midground by the window sits the 28-year-old woman (exact face, breezy shoulder-length dark short hair, "
            "warm oatmeal knit cardigan over white linen shirt from reference 1), pausing gracefully with a ceramic "
            "coffee cup near her hand, lips curving in a serene peaceful nostalgic half-smile."
        ),
        "vid_prompt": (
            "85mm lens, slow smooth pull-back from the spinning black vinyl record as the metallic tonearm "
            "settles softly onto the grooves, revealing the short-haired woman by the sunlit window pausing "
            "over her steaming coffee cup with a serene peaceful knowing half-smile."
        ),
    },
    {
        "id": "V02", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_GRAY_3D.png"],
        "key_prompt": (
            "Severely desaturated cold monochrome gray minimalist bathroom sink scene, flat dull overcast light, "
            "dry cold pale-gray ceramic tiles, shot on 50mm lens. Viewed from slightly above over her shoulder, "
            "the 23-year-old woman with heavy long straight black hair and plain black mock-neck top (exact face "
            "and long hair from reference 1) keeps her head bowed sorrowfully, furiously scrubbing a single vibrant "
            "streak of cobalt blue oil paint off her left index finger and knuckle using a plain white bar of soap "
            "under cold running tap water, pale blue-tinted water swirling into the stark white porcelain drain. "
            "Zero smile, somber self-erasing mood."
        ),
        "vid_prompt": (
            "50mm fixed steady camera. Cold tap water runs steadily over her pale chilled fingers as she scrubs "
            "harder with the white soap bar until the last bright cobalt blue paint streak washes completely down "
            "the drain, leaving her hands starkly pale and bare before she shuts the metal faucet tightly. zero smile."
        ),
    },
    {
        "id": "V03", "dur": 10, "refs": ["CAST_CHAR_QIAONIAN_FULL_L1_GRAY23_3D.png"],
        "key_prompt": (
            "Severely desaturated cold monochrome gray minimalist apartment living room, flat bleak overcast "
            "dry daylight through bare windows (ZERO rain), shot on 35mm lens. In the left corner, the pale 23-year-"
            "old woman with heavy long straight black hair wearing her muted cold-gray long coat over black knit "
            "and dark wide trousers (exact face and Look 1 outfit from reference 1) slowly drapes a large plain "
            "white dust sheet completely over a wooden painting easel, burying the last trace of canvas color. "
            "Across the bleak room stands a cold empty gray dining table set for two with one small plain white "
            "birthday cake and a half-burned solitary candle; near the dim doorway on the far right, an out-of-focus "
            "cold dark-gray back silhouette of a man carrying a bag walks out without looking back. Zero smile."
        ),
        "vid_prompt": (
            "35mm lens, slow solemn horizontal pan across the cold desaturated apartment. The long-haired woman "
            "drapes the heavy white dust cloth completely over the painting easel, then turns toward the empty "
            "dining table with its lonely burning candle as the blurred dark male back silhouette walks out the "
            "door and pulls it shut, leaving her half-raised hand frozen in mid-air before dropping helplessly. zero smile."
        ),
    },
    {
        "id": "V04", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_GRAY_3D.png"],
        "key_prompt": (
            "Severely desaturated cold bleak apartment dining table close-up, shot on 50mm lens. Almost entire "
            "room is cold gray dusk except one tiny weak flickering yellow flame on a short solitary candle stuck "
            "in a plain white cake. Sitting alone behind the table, the 23-year-old woman with heavy long straight "
            "black hair and cold-gray coat over black knit (exact face from reference 1) has faintly reddened "
            "glistening eyes without crying aloud, leaning subtly forward to blow out the lonely candle. Zero smile."
        ),
        "vid_prompt": (
            "50mm lens, slow quiet dolly-in. Eyes faintly reddened yet completely silent, the long-haired woman "
            "leans slightly forward and softly blows out the tiny candle flame; a thin straight trail of cold gray "
            "smoke curls upward into the dim air as she bows her head quietly into her dark collar. zero smile."
        ),
    },
    {
        "id": "V05", "dur": 10, "refs": ["CAST_CHAR_QIAONIAN_GRAY_3D.png"],
        "key_prompt": (
            "Over-the-shoulder close-up facing a crisp clean rectangular bathroom mirror in fresh pale cool "
            "morning daylight, shot on 50mm lens. A clean shaft of morning light cuts across the sterile pale-gray "
            "bathroom, breaking the gloom. Reflected clearly in the mirror is the 23-year-old woman (exact face "
            "from reference 1) in plain black knit top holding a section of her heavy long straight black hair "
            "in her left hand and sleek silver tailor scissors cleanly poised in her right hand at shoulder length, "
            "her dark eyes calm, awake, and resolutely decided. Zero smile, quiet fierce clarity."
        ),
        "vid_prompt": (
            "50mm lens, slow steady push-in toward her reflection in the morning mirror. She gazes steadily into "
            "her own eyes for two calm beats, then crisply snips the silver scissors cleanly through the heavy "
            "black hair; severed long locks flutter lightly down into the white basin as her shoulders relax and "
            "her eyes shine with quiet resolute clarity."
        ),
    },
    {
        "id": "V06", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png"],
        "key_prompt": (
            "Bright uplifting medium shot inside the sunlit apartment beside tall floor-to-ceiling glass windows "
            "opening to a crisp clear golden autumn sky (ZERO rain), shot on 35mm lens. Now sporting breezy "
            "shoulder-length layered dark short hair and wearing her crisp loose white linen shirt with rolled "
            "sleeves, beige canvas painter's apron, and light-wash jeans (exact face and Look 2 outfit from "
            "reference 1), the young woman pushes both tall glass window doors wide open as bright warm golden "
            "autumn sunlight and fresh breeze flood the room, lifting her short hair and blowing blank loose "
            "papers off a side table."
        ),
        "vid_prompt": (
            "35mm lens, dynamic forward tracking push as she pushes both tall glass windows wide open. Brilliant "
            "golden autumn sunlight and brisk breeze rush into the room, tossing her shoulder-length short hair "
            "and scattering blank dust-covered sheets across the floor as she lifts her face and breathes deeply."
        ),
    },
    {
        "id": "V07", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png"],
        "key_prompt": (
            "Heroic low-angle medium shot inside the sunlit wooden-floor studio corner bathed in a thick beam of "
            "warm late-afternoon golden sun, shot on 35mm lens. Standing before the tall painting easel covered "
            "by the dusty white sheet, the short-haired woman in rolled-sleeve white linen shirt and beige canvas "
            "painter apron (exact face and Look 2 outfit from reference 1) grips the corner of the white cloth "
            "mid-pull, yanking it sharply upward so the white sheet billows dramatically airborne in golden "
            "backlight amid thousands of sparkling swirling golden dust motes, revealing vivid bursts of cobalt "
            "blue and cadmium yellow canvas beneath."
        ),
        "vid_prompt": (
            "35mm low-angle slow-motion camera. She grips the corner of the dusty white cloth and yanks it boldly "
            "backward; the giant white sheet billows airborne in dazzling golden backlight as sparkling golden dust "
            "explodes into the sunbeam, unveiling the brilliant colorful oil canvas beneath."
        ),
    },
    {
        "id": "V08", "dur": 10, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png"],
        "key_prompt": (
            "Exhilarating dynamic medium close-up inside the sunlit afternoon art studio (Peak 1), shot on 40mm "
            "anamorphic lens. Intense golden sunbeams slice across swirling dust and flying glossy paint droplets. "
            "The short-haired woman in white linen rolled-sleeve shirt and paint-splattered beige canvas apron "
            "(exact face and Look 2 outfit from reference 1) swings a wide bristle brush loaded with vivid impasto "
            "cobalt blue, cadmium yellow, and vermilion oil paint across a huge upright canvas; bright blue and "
            "yellow paint specks splash organically across her rolled white sleeve and cheekbone. Her eyes glisten "
            "with raw emotional release as she breaks into a radiant, fearless, liberating laugh."
        ),
        "vid_prompt": (
            "40mm anamorphic slow-motion orbital arc around her in the sunlit studio. She sweeps the wide loaded "
            "brush boldly across the giant canvas, sending vivid ribbons of cobalt blue, bright yellow, and crimson "
            "paint flying through golden sunbeams; tears catch light on her lashes as she throws her head slightly "
            "back in a joyful unrestrained laugh, short hair flying freely."
        ),
    },
    {
        "id": "V09", "dur": 5, "refs": [],
        "key_prompt": (
            "Rich artistic close-up filling the entire 16:9 frame with thick luminous impasto oil painting "
            "brushstrokes on textured linen canvas bathed in warm sunlight, shot on 50mm macro lens. Swirling "
            "vibrant cobalt blue ocean waves, glowing golden-amber sun reflections, and crisp white seafoam "
            "sculpted with heavy palette-knife texture; a clean wooden-handled metal palette knife glides across "
            "the lower right edge smearing a gleam of bright sunlit gold. Zero text."
        ),
        "vid_prompt": (
            "50mm lens, slow smooth push-in across the luminous impasto cobalt-blue and golden-amber painted "
            "ocean waves as the palette knife draws one final gleaming golden stroke, the painted sunlit sparkles "
            "softening into dreamy shimmering golden bokeh ready to dissolve into the real sea."
        ),
    },
    {
        "id": "V10", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png"],
        "key_prompt": (
            "Expansive wide establishing shot on a crisp clear sunny autumn coastal cliff meadow overlooking a "
            "deep sparkling cobalt-blue ocean with white surf and big puffy white clouds in a clear blue sky "
            "(ZERO rain), shot on 24mm anamorphic lens. Golden-green autumn grass ripples in brisk sea wind. "
            "Walking lightly along the cliff path carrying a compact vintage wooden plein-air paint box on her "
            "shoulder strap is the short-haired woman in her white linen shirt, paint-splattered beige canvas apron, "
            "light-wash jeans, and white sneakers (exact Look 2 from reference 1), short hair catching bright sea wind."
        ),
        "vid_prompt": (
            "24mm wide anamorphic lens, smooth gentle pull-back opening the vast sunlit autumn coastal cliff and "
            "sparkling blue sea. Carrying her wooden paint box along the windy grass path, the short-haired woman "
            "steps lightly toward the cliff edge and spreads her arms gently to embrace the clear ocean breeze."
        ),
    },
    {
        "id": "V11", "dur": 10, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png", "CAST_CHAR_FUMINGLANG_FULL_L1_RESTORER_3D.png"],
        "key_prompt": (
            "Natural bright sunlit autumn coastal cliff meadow medium two-shot (clear sunny sky, deep blue sea "
            "behind, ZERO rain), shot on 35mm lens. Strong sea wind tilts a wooden field painting easel whose "
            "canvas paper flutters wildly. On the left, the short-haired painter in white linen shirt and "
            "paint-splattered canvas apron (exact face and Look 2 from reference 1) hurries to steady the leaning "
            "board; from the right steps in the warm 28-year-old male wood-craft restorer in his oversized warm "
            "cream chunky-knit crewneck sweater with pushed-up sleeves, leather wrist cord, and light-khaki utility "
            "trousers (exact face and outfit from reference 2), firmly steadying the top corner of the easel while "
            "smiling warmly and offering a smooth seaside pebble to weigh down her sketching paper."
        ),
        "vid_prompt": (
            "35mm lens, gentle subtle pan in brisk sunlit ocean wind. As the wooden easel tilts in the gust, the "
            "young man in the cream chunky-knit sweater steps smoothly in to steady the frame top, picks up a "
            "smooth coastal pebble and hands it to her; both exchange an effortless warm genuine smile in the sea breeze."
        ),
    },
    {
        "id": "V12", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png"],
        "key_prompt": (
            "Warm sunlit close-up of hands over a wooden painter's palette beside the seaside easel on a clear "
            "sunny autumn afternoon (ZERO rain), shot on 85mm lens. Wearing her rolled-sleeve white linen shirt "
            "cuff and paint-splattered canvas apron edge (reference 1), the young woman notices a fresh vivid "
            "cobalt-blue paint smudge across the back of her hand and nervously pulls out a plain white paper "
            "tissue, rubbing anxiously at the blue paint out of old conditioned habit."
        ),
        "vid_prompt": (
            "85mm fixed close-up in warm seaside sunlight. Looking down at the fresh blue paint streak on the "
            "back of her hand, she tensely grips a white tissue and tries anxiously to scrub the paint off until "
            "a warm gentle male hand enters from the right and softly holds her wrist to stop her."
        ),
    },
    {
        "id": "V13", "dur": 10, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png", "CAST_CHAR_FUMINGLANG_FULL_L1_RESTORER_3D.png"],
        "key_prompt": (
            "Radiant sunlit medium close-up two-shot beside the wooden easel on the breezy autumn coastal cliff "
            "(clear sunny autumn sky, sparkling ocean blurred behind, ZERO rain), shot on 50mm lens. On the right, "
            "the warm young man in oversized cream chunky-knit sweater with pushed-up sleeves (exact face and "
            "outfit from reference 2) smiles warmly with a matching smear of warm gold paint on the back of his "
            "own hand, gently holding her wrist and playfully dabbing a tiny dot of warm golden-yellow oil paint "
            "onto the tip of her nose. On the left, the short-haired woman in white linen shirt and paint apron "
            "(exact face from reference 1) widens her eyes in delighted surprise and bursts into a bright sunlit "
            "laugh, autumn wind lifting her hair."
        ),
        "vid_prompt": (
            "50mm lens, lively gentle handheld breath in bright coastal sunlight. Smiling warmly, the man playfully "
            "dabs a tiny dot of warm golden paint onto the tip of her nose; startled into pure delight, she drops "
            "the tissue, dips her fingertip into blue paint, and swipes a playful streak across his cheek as both "
            "laugh freely in the golden sea breeze."
        ),
    },
    {
        "id": "V14", "dur": 5, "refs": ["CAST_CHAR_FUMINGLANG_FULL_L1_RESTORER_3D.png", "CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png"],
        "key_prompt": (
            "Warm sunset medium shot at a weathered rustic wooden table on the autumn coastal cliff overlooking "
            "a glowing orange-pink sunset ocean (clear sunset sky, ZERO rain), shot on 50mm lens. On the rustic "
            "table sits a simple elegant small white frosted birthday cake with a single candle and two slender "
            "unlit sparklers. Leaning gently over the cake in his warm cream chunky-knit sweater (exact face from "
            "reference 1), the young man cups both broad hands shield-like around the flame to block the strong "
            "sea breeze as he lights the candle with a small metallic lighter; beside him sits the short-haired "
            "woman (reference 2) watching with warm glowing eyes."
        ),
        "vid_prompt": (
            "50mm fixed warm sunset camera. Autumn coastal wind rustles the tall cliff grass as the man in the "
            "cream sweater leans gently forward, cupping both warm hands steadily around the candle to shield it "
            "from the breeze until a bright steady golden flame catches cleanly."
        ),
    },
    {
        "id": "V15", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png"],
        "key_prompt": (
            "Extreme macro close-up focusing strictly on hands and wrists ONLY (NO face, NO torso, NO chest, "
            "NO bare shoulders — ONLY slender hands emerging from rolled-up modest white linen shirt sleeves "
            "from reference 1) holding two burning golden sparklers beside a minimalist small white frosted "
            "birthday cake on a weathered wooden cliffside table against a blurred orange-pink sunset ocean "
            "(ZERO rain), shot on 100mm macro lens. Hundreds of brilliant warm-gold sparks spray crisply across "
            "the sunset dusk over her paint-flecked fingertips. Strictly zero text, zero dates, zero cleavage."
        ),
        "vid_prompt": (
            "100mm macro fixed lens. The lighter flame touches the sparkler tip and both golden sparklers burst "
            "violently into dazzling crackling showers of warm golden sparks spraying across the sunset dusk over "
            "her paint-flecked fingertips."
        ),
    },
    {
        "id": "V16", "dur": 10, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png", "CAST_CHAR_FUMINGLANG_FULL_L1_RESTORER_3D.png"],
        "key_prompt": (
            "Luminous emotional close-up at the cliffside wooden table during warm golden-orange sunset (Peak 2, "
            "ZERO rain), shot on 85mm lens. Sparkling golden sparkler firelight and warm sunset glow illuminate "
            "the radiant face of the 28-year-old short-haired woman in white linen shirt and paint-splattered apron "
            "(exact face from reference 1, faint playful dot of golden paint near her cheek). Eyes closed in a "
            "serene joyful birthday wish over the lit cake candle and glowing sparklers, with the young man in "
            "cream sweater (reference 2) softly visible beside her smiling gently in warm sunset backlight."
        ),
        "vid_prompt": (
            "85mm lens, slow graceful push-in bathed in sparkling golden sparkler light. The short-haired woman "
            "smiles peacefully with eyes closed, lightly blows out the birthday candle, then opens clear steady "
            "radiant eyes—glancing first out across the vast glowing ocean and then warmly toward the smiling man "
            "beside her with calm, self-assured happiness."
        ),
    },
    {
        "id": "V17", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L3_COLOR28_CAFE_3D.png"],
        "key_prompt": (
            "Warm sunlit macro-to-close-up inside the afternoon vintage corner book cafe (matching V01 warm golden "
            "wood light, ZERO rain), shot on 85mm lens. The sleek black vinyl record spins near its final inner "
            "grooves around its plain matte terracotta-red paper center circle (STRICTLY zero text or logos). "
            "Wearing the oatmeal knit cardigan cuff over white linen shirt (reference 1), the young woman's slender "
            "right hand cleanly lifts the metallic tonearm off the record with crisp calm grace."
        ),
        "vid_prompt": (
            "85mm fixed camera in warm afternoon cafe light. Her slender fingers gently and decisively lift the "
            "metallic tonearm off the spinning black vinyl record and set it neatly onto the rest as the turntable "
            "slows calmly to a complete stop."
        ),
    },
    {
        "id": "V18", "dur": 10, "refs": ["CAST_CHAR_QIAONIAN_FULL_L3_COLOR28_CAFE_3D.png", "CAST_CHAR_FUMINGLANG_FULL_L1_RESTORER_3D.png"],
        "key_prompt": (
            "Warm sunlit medium shot at the glass entrance door of the vintage corner book cafe opening onto a "
            "bright golden-autumn tree-lined street (ZERO rain), shot on 50mm lens. Carrying a plain beige canvas "
            "tote bag in her oatmeal knit cardigan, white linen shirt, and light-wash jeans (exact face and Look 3 "
            "from reference 1), the 28-year-old short-haired woman pauses for a beat before the sunlit glass door "
            "where her own radiant reflection glows warmly. Just outside in bright autumn sunlight stands the young "
            "man in cream chunky-knit sweater (reference 2) holding two plain takeaway warm cups, waving cheerfully."
        ),
        "vid_prompt": (
            "50mm lens, smooth gentle forward follow. Pausing half a second at the sunlit glass door, she meets "
            "her own bright reflection with a soft peaceful smile of closure, then crisply pushes open the glass "
            "door—golden sunlight flooding over her as she steps joyfully out onto the autumn street toward him."
        ),
    },
    {
        "id": "V19", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png"],
        "key_prompt": (
            "Poetic pure hand-and-sky backlit macro close-up ONLY (NO face, NO body, NO shoulders, NO chest — "
            "ONLY a single slender right hand and rolled-up modest white linen shirt cuff from reference 1 rising "
            "into frame from the bottom edge) raised open against a radiant golden morning sun over a sparkling "
            "blue autumn ocean horizon (ZERO rain), shot on 85mm lens. Delicate flecks of cobalt blue and warm "
            "golden oil paint dot her fingers and knuckles as all five fingers spread wide letting bright golden "
            "sunbeams burst gently between them."
        ),
        "vid_prompt": (
            "85mm backlit fixed camera. Her slender paint-flecked hand rises gently against the golden morning sun "
            "above the sparkling blue sea, slowly spreading all five fingers wide as radiant sunrise rays stream "
            "freely through her open hand."
        ),
    },
    {
        "id": "V20", "dur": 10, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png", "CAST_CHAR_FUMINGLANG_FULL_L1_RESTORER_3D.png"],
        "key_prompt": (
            "Serene backlit medium two-shot from behind on the sunny golden-autumn coastal cliff meadow (clear "
            "bright sunrise sky, ZERO rain), shot on 35mm lens. Below the grassy cliff edge stretches a vast deep "
            "blue ocean crossed by a shimmering golden sunrise path. Standing calmly side by side gazing out at "
            "the horizon—holding hands naturally—are the short-haired woman in white linen shirt, paint-splattered "
            "beige canvas apron, and light jeans (reference 1) and the young man in oversized warm cream chunky-"
            "knit sweater and light-khaki trousers (reference 2), brisk morning wind fluttering her short hair and apron hem."
        ),
        "vid_prompt": (
            "35mm lens, ultra-smooth slow lateral glide behind the couple standing at the sunlit cliff edge. He "
            "naturally holds her paint-flecked hand as both stand comfortably side by side gazing out over the "
            "shimmering golden sunrise ocean while morning sea wind softly ripples the grass, her hair, and apron."
        ),
    },
    {
        "id": "V21", "dur": 5, "refs": [],
        "key_prompt": (
            "Warm sunlit medium close-up of a weathered wooden field painting easel standing firmly on the golden-"
            "green autumn coastal cliff meadow overlooking the sparkling morning ocean (clear sunny sky, ZERO rain), "
            "shot on 50mm lens. Resting on the easel is the glorious completed large impasto oil painting: radiant "
            "golden sunrise breaking over surging cobalt-blue waves with tiny white seabirds gliding through glowing "
            "amber clouds. Soft morning light highlights every rich oil brushstroke."
        ),
        "vid_prompt": (
            "50mm steady serene camera. Warm sunrise light glows across the rich impasto brushstrokes of the "
            "completed golden ocean oil painting on the cliffside easel while gentle morning breeze softly flutters "
            "the cloth tie strap on the wooden frame and waves shimmer far behind."
        ),
    },
    {
        "id": "V22", "dur": 5, "refs": ["CAST_CHAR_QIAONIAN_FULL_L2_COLOR28_STUDIO_3D.png", "CAST_CHAR_FUMINGLANG_FULL_L1_RESTORER_3D.png"],
        "key_prompt": (
            "Breathtaking sweeping wide farewell shot across the sun-drenched autumn coastal cliff meadow and "
            "endless golden-blue morning sea beneath vast soft clouds (ZERO rain), shot on 24mm anamorphic lens. "
            "In the warm sunlit left midground stands the wooden painting easel displaying the radiant finished "
            "golden-ocean canvas; further along the breezy cliff edge on the right, the two small figures of the "
            "woman in white shirt and apron (reference 1) and the man in cream sweater (reference 2) stand peacefully "
            "side by side bathed in boundless golden sunrise light."
        ),
        "vid_prompt": (
            "24mm wide anamorphic lens, slow majestic pull-back across the sunlit autumn coastal cliff meadow. "
            "The colorful completed canvas stands proud in the breeze while the two peaceful figures side by side "
            "melt softly into the vast golden morning ocean horizon."
        ),
    },
]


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
    global _LAST_START
    if min_interval <= 0:
        return
    with PACE_LOCK:
        now = time.time()
        wait = _LAST_START + min_interval - now
        if wait > 0:
            time.sleep(wait)
        _LAST_START = time.time()


def prepare_ref(rp: Path, max_edge: int = 1024) -> tuple[str, io.BytesIO, str]:
    im = Image.open(rp).convert("RGB")
    w, h = im.size
    if max(w, h) > max_edge:
        sc = max_edge / max(w, h)
        im = im.resize((int(w * sc), int(h * sc)), getattr(Image, "Resampling", Image).LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=90, optimize=True)
    buf.seek(0)
    return (rp.with_suffix(".jpg").name, buf, "image/jpeg")


def gen_keyframe(shot: dict[str, Any], base_url: str, api_key: str, model: str, quality: str, min_interval: float, retries: int, overwrite: bool) -> dict[str, Any]:
    KEY_DIR.mkdir(parents=True, exist_ok=True)
    out_path = KEY_DIR / f"{shot['id']}.png"
    if out_path.exists() and not overwrite and out_path.stat().st_size > 10240:
        im = Image.open(out_path)
        return {"id": shot["id"], "status": "OK", "cached": True, "size": f"{im.size[0]}x{im.size[1]}", "elapsed_s": 0.0}

    prompt = f"{GLOBAL_STYLE_3D} {shot['key_prompt']}{NEGATIVE_TAIL}"
    headers = {"Authorization": "Bearer " + api_key}
    ref_paths = [REFS_DIR / r for r in shot["refs"]]
    for rp in ref_paths:
        if not rp.exists():
            raise FileNotFoundError(f"Missing ref for {shot['id']}: {rp}")

    t0 = time.time()
    cur_q = quality
    last_err = ""
    for attempt in range(1, retries + 2):
        pace_request(min_interval)
        try:
            if ref_paths:
                url = f"{base_url.rstrip('/')}/images/edits"
                field_key = "image[]" if len(ref_paths) > 1 else "image"
                data_fields = {
                    "model": model,
                    "prompt": prompt,
                    "size": "1536x1024",
                    "quality": cur_q,
                    "background": "opaque",
                    "output_format": "png",
                }
                resp = None
                for fk in ([field_key, "image"] if field_key == "image[]" else [field_key]):
                    files = []
                    for rp in ref_paths:
                        fn, buf, mime = prepare_ref(rp)
                        files.append((fk, (fn, buf, mime)))
                    resp = requests.post(url, headers=headers, data=data_fields, files=files, timeout=240)
                    if resp.status_code != 400:
                        break
                assert resp is not None
            else:
                url = f"{base_url.rstrip('/')}/images/generations"
                resp = requests.post(
                    url,
                    headers=headers,
                    json={
                        "model": model,
                        "prompt": prompt,
                        "size": "1536x1024",
                        "quality": cur_q,
                        "background": "opaque",
                        "output_format": "png",
                    },
                    timeout=240,
                )

            if resp.status_code in (429, 500, 502, 503, 504, 520, 522, 524) and attempt <= retries:
                if resp.status_code == 524 and cur_q == "high":
                    cur_q = "medium"
                wait_s = 16 if "rate_limit" in resp.text.lower() else 8 * attempt
                print(f"  [WARN] S2-KF {shot['id']} HTTP {resp.status_code} (try {attempt}), retry in {wait_s}s...", flush=True)
                time.sleep(wait_s)
                continue

            if resp.status_code >= 400:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:300]}")

            item = resp.json()["data"][0]
            raw = base64.b64decode(item["b64_json"]) if item.get("b64_json") else requests.get(item["url"], timeout=120).content
            im = Image.open(io.BytesIO(raw))
            im.load()
            if im.format != "PNG":
                buf = io.BytesIO()
                im.save(buf, format="PNG", optimize=True)
                raw = buf.getvalue()
            out_path.write_bytes(raw)
            dt = round(time.time() - t0, 1)
            print(f"  [OK]   S2-KF {shot['id']} ({im.size[0]}x{im.size[1]}, {len(raw)//1024} KB, {dt}s, refs={len(ref_paths)})", flush=True)
            return {"id": shot["id"], "status": "OK", "cached": False, "size": f"{im.size[0]}x{im.size[1]}", "elapsed_s": dt}
        except Exception as exc:
            last_err = str(exc)
            if attempt <= retries:
                time.sleep(6 * attempt)
            else:
                break
    dt = round(time.time() - t0, 1)
    print(f"  [FAIL] S2-KF {shot['id']} ({dt}s): {last_err}", flush=True)
    return {"id": shot["id"], "status": "FAIL", "error": last_err, "elapsed_s": dt}


def build_kf_contact_sheet() -> Path | None:
    imgs = [(s["id"], KEY_DIR / f"{s['id']}.png") for s in SHOTS if (KEY_DIR / f"{s['id']}.png").exists()]
    if not imgs:
        return None
    cols, cw, ch, hh, pad = 4, 360, 240, 28, 10
    rows = (len(imgs) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cw + (cols + 1) * pad, rows * (ch + hh) + (rows + 1) * pad), (20, 22, 26))
    draw = ImageDraw.Draw(canvas)
    for idx, (sid, p) in enumerate(imgs):
        r, c = divmod(idx, cols)
        x = pad + c * (cw + pad)
        y = pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(40, 44, 52))
        draw.text((x + 6, y + 7), sid, fill=(240, 240, 240))
        im = Image.open(p).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS)
        canvas.paste(im, (x, y + hh))
    dest = SONG_DIR / "qc_keyframes_22.jpg"
    canvas.save(dest, quality=88)
    return dest


def duration_to_frames(duration: float) -> int:
    raw = max(5, round(duration * 24))
    return raw + (5 - (raw % 17)) % 17


def upload_image_to_comfy(img_path: Path) -> str:
    with img_path.open("rb") as f:
        resp = requests.post(
            f"{COMFY_BASE_URL}/upload/image",
            files={"image": (f"song2_{img_path.name}", f, "image/png")},
            data={"overwrite": "true"},
            timeout=30,
        )
    resp.raise_for_status()
    return resp.json()["name"]


def build_i2v_workflow(uploaded_img: str, prompt: str, width: int, height: int, frames: int, seed: int, filename_prefix: str, steps: int = 4) -> dict[str, Any]:
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": DEFAULT_UNET, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": DEFAULT_CLIP, "type": "minimax", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_VIDEO_VAE}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_AUDIO_VAE}},
        "5": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": DEFAULT_TURBO_LORA, "strength_model": 1.0}},
        "16": {"class_type": "LoadImage", "inputs": {"image": uploaded_img}},
        "6": {
            "class_type": "MiniMaxH3ImageToVideo",
            "inputs": {"clip": ["2", 0], "vae": ["3", 0], "prompt": prompt, "width": width, "height": height, "length": frames, "first_frame": ["16", 0]},
        },
        "7": {"class_type": "BasicGuider", "inputs": {"model": ["5", 0], "conditioning": ["6", 0]}},
        "8": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
        "9": {"class_type": "BasicScheduler", "inputs": {"model": ["5", 0], "scheduler": "simple", "steps": steps, "denoise": 1.0}},
        "10": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "11": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["10", 0], "guider": ["7", 0], "sampler": ["8", 0], "sigmas": ["9", 0], "latent_image": ["6", 1]}},
        "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["3", 0]}},
        "13": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["11", 0], "vae": ["4", 0]}},
        "14": {
            "class_type": "CreateVideo",
            "inputs": {"images": ["12", 0], "audio": ["13", 0], "fps": 24.0, "bit_depth": 8, "color_space": "sRGB", "chroma_subsampling": "auto", "codec": "none"},
        },
        "15": {"class_type": "SaveVideo", "inputs": {"video": ["14", 0], "filename_prefix": filename_prefix, "format": "mp4", "codec": "h264"}},
    }


def gen_video_comfy(shot: dict[str, Any], width: int, height: int, overwrite: bool) -> dict[str, Any]:
    CLIP_DIR.mkdir(parents=True, exist_ok=True)
    out_mp4 = CLIP_DIR / f"{shot['id']}.mp4"
    if out_mp4.exists() and not overwrite and out_mp4.stat().st_size > 50000:
        return {"id": shot["id"], "status": "OK", "cached": True, "size_kb": out_mp4.stat().st_size // 1024, "elapsed_s": 0.0}

    kf_path = KEY_DIR / f"{shot['id']}.png"
    if not kf_path.exists():
        raise FileNotFoundError(f"Missing keyframe {kf_path}")

    frames = duration_to_frames(float(shot["dur"]))
    uploaded = upload_image_to_comfy(kf_path)
    seed = random.randint(1, 2**53 - 1)
    prefix = f"song2_{shot['id']}_{uuid.uuid4().hex[:6]}"
    full_prompt = f"{shot['vid_prompt']}{I2V_SILENT_SUFFIX}"

    t0 = time.time()
    wf = build_i2v_workflow(uploaded, full_prompt, width, height, frames, seed, prefix)
    q = requests.post(f"{COMFY_BASE_URL}/prompt", json={"prompt": wf, "client_id": f"s2-{shot['id']}"}, timeout=30)
    q.raise_for_status()
    pid = q.json()["prompt_id"]
    print(f"  [GPU]  S2 Queued {shot['id']} ({width}x{height}, {frames}f/{shot['dur']}s, pid={pid[:8]})...", flush=True)

    deadline = time.time() + 1200
    saved_file: Path | None = None
    while time.time() < deadline:
        time.sleep(3.0)
        hr = requests.get(f"{COMFY_BASE_URL}/history/{pid}", timeout=15)
        if hr.status_code != 200:
            continue
        hist = hr.json()
        if pid not in hist:
            continue
        entry = hist[pid]
        st = entry.get("status", {})
        if st.get("status_str") == "error":
            raise RuntimeError(f"ComfyUI error on {shot['id']}: {st.get('messages')}")
        node_out = entry.get("outputs", {}).get("15", {})
        cands = []
        for k in ("videos", "images", "gifs"):
            if isinstance(node_out.get(k), list):
                cands.extend(node_out[k])
        if cands:
            item = cands[0]
            sub = item.get("subfolder", "")
            saved_file = (COMFY_OUT_DIR / sub / item["filename"]) if sub else (COMFY_OUT_DIR / item["filename"])
            break
        if st.get("completed"):
            break

    if not saved_file or not saved_file.exists():
        matches = sorted(COMFY_OUT_DIR.rglob(f"{prefix}*.mp4"))
        if matches:
            saved_file = matches[-1]
        else:
            raise TimeoutError(f"No video produced for {shot['id']}")

    shutil.copy2(saved_file, out_mp4)
    dt = round(time.time() - t0, 1)
    kb = out_mp4.stat().st_size // 1024
    print(f"  [OK]   S2-VID {shot['id']} -> clips/{out_mp4.name} ({width}x{height}, {frames}f, {kb} KB, {dt}s)", flush=True)
    return {"id": shot["id"], "status": "OK", "cached": False, "frames": frames, "size_kb": kb, "elapsed_s": dt}


def main() -> int:
    load_dotenv(STUDIO_ROOT / ".env")
    p = argparse.ArgumentParser()
    p.add_argument("--phase", choices=["keyframes", "videos"], required=True)
    p.add_argument("--ids", default="")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--min-interval", type=float, default=6.5)
    p.add_argument("--quality", default="medium", choices=["low", "medium", "high"])
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--width", type=int, default=1024)
    p.add_argument("--height", type=int, default=576)
    p.add_argument("--overwrite", action="store_true")
    args = p.parse_args()

    wanted = {x.strip().upper() for x in args.ids.split(",") if x.strip()} if args.ids else None
    targets = [s for s in SHOTS if wanted is None or s["id"] in wanted]

    t0 = time.time()
    if args.phase == "keyframes":
        api_key = os.environ["GPT_IMAGE_API_KEY"]
        base_url = os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1")
        model = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst")
        print(f"=== Song #2 《可以不是你》 Keyframes ({len(targets)} shots | concurrency={args.concurrency} | q={args.quality}) ===", flush=True)
        res_list = []
        with ThreadPoolExecutor(max_workers=min(args.concurrency, len(targets))) as pool:
            futs = [pool.submit(gen_keyframe, s, base_url, api_key, model, args.quality, args.min_interval, args.retries, args.overwrite) for s in targets]
            for fut in as_completed(futs):
                res_list.append(fut.result())
        sheet = build_kf_contact_sheet()
        ok = sum(1 for r in res_list if r["status"] == "OK")
        print(f"=== S2 Keyframes Done in {time.time()-t0:.1f}s | OK={ok}/{len(targets)} | Sheet={sheet} ===", flush=True)
        return 0 if ok == len(targets) else 1

    print(f"=== Song #2 《可以不是你》 Local A800 MiniMax H3 I2V ({len(targets)} clips | {args.width}x{args.height}) ===", flush=True)
    ok = 0
    for s in targets:
        try:
            r = gen_video_comfy(s, args.width, args.height, args.overwrite)
            if r["status"] == "OK":
                ok += 1
        except Exception as exc:
            print(f"  [WARN] S2-VID {s['id']} failed at {args.width}x{args.height}: {str(exc)[:180]} — retrying at 832x480...", flush=True)
            try:
                r = gen_video_comfy(s, 832, 480, True)
                if r["status"] == "OK":
                    ok += 1
            except Exception as exc2:
                print(f"  [FAIL] S2-VID {s['id']}: {exc2}", flush=True)
    print(f"=== S2 Videos Done in {time.time()-t0:.1f}s | OK={ok}/{len(targets)} ===", flush=True)
    return 0 if ok == len(targets) else 1


if __name__ == "__main__":
    raise SystemExit(main())
