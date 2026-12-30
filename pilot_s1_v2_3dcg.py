#!/usr/bin/env python3
"""
V2 Masterpiece 3D Dynamic AI-Manju Pilot for Song #1 《不流泪的机场》 (49.6s, 16 high-density shots, avg 3.1s/shot).
Zero style mixing (100% locked FF7R/Love-and-Deepspace 3D CG donghua shader + Makoto Shinkai luminous lighting).
Zero stiff motion (Local A800 MiniMax H3 20-step NON-TURBO full model + <Picture 1> + [0s-Xs] bold 3D physical timeline).
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import os
import random
import shutil
import subprocess
import sys
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import requests
from PIL import Image, ImageDraw

STUDIO_ROOT = Path(__file__).resolve().parent
SONG_DIR = STUDIO_ROOT / "不流泪的机场"
CHAR_DIR = SONG_DIR / "anime_3d_v1" / "chars"
PREV_3D_KF = SONG_DIR / "anime_3d_v1" / "keyframes"
TEST20_P01 = Path("/root/.gemini/antigravity/brain/b506c8eb-6e9f-4f4b-918b-666cf3198821/scratch/test20_P01.mp4")

V2_DIR = SONG_DIR / "pilot_v2_3dcg"
KF_DIR = V2_DIR / "keyframes"
CLIP_DIR = V2_DIR / "clips"
OUT_DIR = V2_DIR / "out"

COMFY_BASE_URL = os.environ.get("COMFY_BASE_URL", "http://127.0.0.1:8188").rstrip("/")
COMFY_OUT_DIR = Path(os.environ.get("COMFY_OUTPUT_DIR", "/mnt/data/minimax-h3/ComfyUI/output"))

DEFAULT_UNET = "minimax_h3_fl2va_pruned_int8_convrot.safetensors"
DEFAULT_CLIP = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
DEFAULT_VIDEO_VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
DEFAULT_AUDIO_VAE = "minimax_h3_audio_vae_fp32.safetensors"

# Strictly locked single 3D CG Donghua shader matching CHAR_YELAN_3D_PORTRAIT / CHAR_CHENYU_3D_PORTRAIT / P01 / P04
STYLE_LOCK_3DCG = (
    "Match the EXACT theatrical 3D CG stylized Chinese donghua rendering shader of the character reference images "
    "(Love and Deepspace / Final Fantasy VII Remake high-budget 3D CG character modeling set inside a breathtaking "
    "Makoto Shinkai luminous cinematic anime drama world). "
    "STRICTLY ZERO 2D black ink outlines, ZERO flat cel-shaded cartoon lines, ZERO uncanny real-human photo pores, ZERO Pixar caricature. "
    "Luminous flawless translucent 3D porcelain skin subsurface shading, individually rendered 3D volumetric silk hair strands, "
    "deep glassy 3D eyes with catchlights, physically woven 3D wool/cotton uniform fabrics and metallic gold trim, "
    "anamorphic cinema depth of field, atmospheric volumetric light shafts. "
    "STRICTLY ZERO text, ZERO letters, ZERO numbers, ZERO watermarks, ZERO logos, ZERO subtitles anywhere."
)

NEG_LOCK = (
    "2D black ink outlines, flat 2D anime linework, manga sketch lines, cel-shaded 2D cartoon, "
    "uncanny real-human pores, Pixar big round eyes, chibi, text, letters, numbers, radar labels, "
    "watermarks, logos, subtitles, extra fingers, distorted hands, low-cut neckline, revealing cleavage"
)

AUDIO_START_SEC = 217.8

# 16 high-density action-matched shots (total video dur = 49.6s - 0.45s dissolve = 49.15s)
SHOTS = [
    # --- ACT A: STORMY LANDING CRISIS (0.0s - 25.6s, 8 shots, avg 3.2s/shot) ---
    {
        "id": "S01", "out_dur": 3.6, "trans": "cut", "reuse_kf": PREV_3D_KF / "P01.png", "reuse_clip": TEST20_P01,
        "refs": [], "key_prompt": "", "vid_prompt": "", "is_char": True,
    },
    {
        "id": "S02", "out_dur": 2.6, "trans": "cut", "reuse_kf": PREV_3D_KF / "P02.png", "reuse_clip": None,
        "refs": [], "key_prompt": "", "is_char": False,
        "vid_prompt": (
            "High-budget 3D theatrical cinema macro insert shot. The matte-black insulated tumbler with the metallic silver airplane-wing charm from <Picture 1> sitting in the dark cockpit cupholder.\n\n"
            "Timeline:\n"
            "[0s-1.2s] Violent cabin turbulence shakes the dark console sharply; the tiny silver airplane-wing charm swings hard left slapping against the black metal tumbler rim as bright blue lightning flashes across pouring rain outside the windshield.\n"
            "[1.2s-2.5s] Another heavy jolt whips the silver wing charm swinging right across the glinting rim while blue instrument lights flicker on the wet metal.\n"
            "[2.5s-3.7s] The camera pushes smoothly closer onto the swinging silver wing charm silhouetted against a second dazzling blue-white lightning bolt outside.\n\n"
            "Locked tight macro framing strictly on the tumbler and silver wing charm ONLY. STRICTLY ZERO humans, ZERO faces, ZERO camera cuts, no text, no subtitles."
        ),
    },
    {
        "id": "S03", "out_dur": 3.2, "trans": "cut", "reuse_kf": PREV_3D_KF / "P03.png", "reuse_clip": None,
        "refs": [], "key_prompt": "", "is_char": True,
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua cinema shot (FF7R / Love and Deepspace 3D CG). The 3D female controller Ye Lan from <Picture 1> in the stormy dark airport control tower.\n\n"
            "Timeline:\n"
            "[0s-1.2s] Ye Lan leans urgently closer over the slanted glowing radar console, her 3D right hand trembling as her fingertips press close above the shuddering warm-golden aircraft dot trapped inside the churning crimson storm echo.\n"
            "[1.2s-2.5s] Jagged blue-white lightning flashes outside the rain-lashed glass illuminating her glossy 3D ponytail and intense anxious profile as the golden dot flickers alarmingly near the red vortex.\n"
            "[2.5s-3.7s] She suddenly draws back her right hand into a tight fist and snaps her head sharply upward toward the pitch-black runway outside.\n\n"
            "Smooth 3D camera push-in past her shoulder with rich depth parallax, single unbroken shot, strictly closed mouth, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S04", "out_dur": 3.2, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_YELAN_3D_PORTRAIT.png", PREV_3D_KF / "P04.png"],
        "key_prompt": (
            "16:9 widescreen urgent dynamic 3D CG donghua medium shot inside the dark 360-degree glass airport control tower during a violent midnight thunderstorm. "
            "Exact 3D CG Ye Lan from references 1 and 2 (midnight-navy gold-piped stand-collar ATC jacket, white shirt with dark ribbon tie, glossy jet-black low ponytail, matte-black single-ear headset, ZERO 2D black outlines). "
            "Seen at a dynamic three-quarter angle striding urgently along the glowing dark console toward the main runway-lighting master switch panel; "
            "her right hand lifts the black coiled-cord radio handset while her left hand reaches decisively forward to flip open a clear safety cover guarding a glowing crimson master toggle switch. "
            "Outside the towering curved glass wall behind her, torrential rain sheets down in lightning flashes over pitch-black invisible runway tarmac. Strictly zero text or labels on switches."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua cinema shot (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> moving urgently inside the stormy midnight control tower.\n\n"
            "Timeline:\n"
            "[0s-1.2s] Ye Lan strides decisively forward along the dark console, hair ponytail swaying dynamically in 3D space as she brings the matte-black radio handset firmly up near her chest.\n"
            "[1.2s-2.4s] Leaning over the master panel under flashing red alert reflections and lightning, her left fingers swiftly flip open the transparent protective cover above the glowing red master switch.\n"
            "[2.4s-3.7s] She plants her left hand poised squarely over the glowing red switch, shoulders taut, gazing fiercely out into the rain-drenched blackness, lips pressed tightly closed.\n\n"
            "Dynamic 3D lateral tracking camera matching her urgent stride, single unbroken shot, strictly closed mouth, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S05", "out_dur": 3.4, "trans": "cut", "reuse_kf": PREV_3D_KF / "P04.png", "reuse_clip": None,
        "refs": [], "key_prompt": "", "is_char": True,
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua emotional peak close-up (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> in the stormy midnight control tower.\n\n"
            "Timeline:\n"
            "[0s-1.0s] With fierce resolve, Ye Lan slams her right hand decisively straight down onto the glowing crimson master switch on the console; bright white-gold illumination suddenly surges upward across her 3D face and navy uniform.\n"
            "[1.0s-2.4s] Camera sweeps smoothly closer toward her exquisite 3D face; her left hand clutches the radio handset tighter as torrential rain cascades down the dark glass behind like falling tears.\n"
            "[2.4s-3.7s] Her large crystalline 3D eyes brim completely full of shining unshed tears yet NOT a single tear drops—she raises her chin subtly and presses her lips firmly together in unyielding courage.\n\n"
            "Fluid unbroken cinematic 3D push-in, zero angle cuts, strictly closed mouth, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S06", "out_dur": 3.2, "trans": "cut", "reuse_kf": PREV_3D_KF / "P05.png", "reuse_clip": None,
        "refs": [], "key_prompt": "", "is_char": False,
        "vid_prompt": (
            "High-budget 3D theatrical cinema wide low-angle shot down the storm-drenched midnight airport runway from <Picture 1>.\n\n"
            "Timeline:\n"
            "[0s-1.2s] Twin symmetrical rows of blazing golden-white runway edge lights flare intensely brighter sequentially down the wet mirror-black asphalt, cutting a brilliant luminous corridor through pouring midnight rain.\n"
            "[1.2s-2.6s] Ahead in the raging dark storm clouds illuminated by blue-white lightning, the silver commercial airliner drops rapidly lower on final approach, its twin dazzling white landing headlights piercing the heavy rain curtains.\n"
            "[2.6s-3.7s] Camera glides swiftly forward over the shimmering flooded centerline as the giant airliner sweeps dramatically closer overhead with landing gear extended.\n\n"
            "Rich 3D volumetric rain streaks and realistic light reflections, STRICTLY ZERO humans, single unbroken camera push, no text, no subtitles."
        ),
    },
    {
        "id": "S07", "out_dur": 3.0, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_CHENYU_3D_PORTRAIT.png", PREV_3D_KF / "P01.png"],
        "key_prompt": (
            "16:9 widescreen dramatic front-three-quarter 3D CG donghua close-up inside the stormy dark commercial airliner cockpit right on final landing approach. "
            "Exact handsome 3D CG captain Chen Yu from references 1 and 2 (windswept volumetric jet-black short hair, crisp white pilot shirt, brushed gold 4-stripe shoulder epaulettes, dark navy silk tie, ZERO 2D black outlines). "
            "Heavy rain streaks blur across the windshield ahead, where the brilliant newly lit golden-white airport runway light corridor finally glows through the dark storm clouds—casting warm molten-gold light reflections directly into his wide focused 3D eyes and across his sculpted cheekbones. "
            "Both 3D hands hold the control yoke steady and level, intense relief and laser focus replacing tension, jaw firm, strictly closed mouth. Strictly zero text or digits on cockpit instruments."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua cockpit shot (FF7R / Love and Deepspace 3D CG). 3D Captain Chen Yu from <Picture 1> spotting the lit runway through the storm.\n\n"
            "Timeline:\n"
            "[0s-1.1s] Windshield wipers sweep rain aside as warm golden runway light reflections suddenly surge bright across Chen Yu's handsome 3D face and eyes.\n"
            "[1.1s-2.4s] His furrowed brows lift slightly in sharp relief and laser concentration; leaning firmly forward, he pulls smoothly back and levels the cockpit control yoke with both hands to align the jet's nose.\n"
            "[2.4s-3.7s] Holding rock-steady through light vibration as golden light streams across his shoulders, he keeps his intense eyes locked dead ahead, mouth strictly closed.\n\n"
            "Dynamic subtle handheld 3D camera push-in, single unbroken shot, strictly closed mouth, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S08", "out_dur": 3.4, "trans": "cut", "reuse_kf": PREV_3D_KF / "P06.png", "reuse_clip": None,
        "refs": [], "key_prompt": "", "is_char": False,
        "vid_prompt": (
            "High-budget 3D theatrical cinema low rear-three-quarter tracking shot of the landing commercial airliner on the flooded midnight storm runway from <Picture 1>.\n\n"
            "Timeline:\n"
            "[0s-1.2s] Main landing gear tires slam cleanly onto the mirror-black rain-flooded runway, blasting massive translucent 3D plumes of backlit golden-white water spray and fine sparkling mist symmetrically outward.\n"
            "[1.2s-2.5s] Top wing spoilers snap dramatically upward into the storm wind as ruby-red and emerald wingtip lights slice forward through sheets of falling rain beneath jagged lightning.\n"
            "[2.5s-3.7s] Camera tracks smoothly forward alongside the decelerating silver fuselage gliding steadily straight down the blazing golden runway centerline.\n\n"
            "Realistic volumetric 3D translucent water mist (NO flat white cartoon blocks), STRICTLY ZERO humans, single unbroken tracking shot, no text, no subtitles."
        ),
    },

    # --- ACT B: RELIEF & DAWN TRANSITION (25.6s - 34.6s, 3 shots, avg 3.0s/shot) ---
    {
        "id": "S09", "out_dur": 3.0, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_YELAN_3D_PORTRAIT.png", PREV_3D_KF / "P04.png"],
        "key_prompt": (
            "16:9 widescreen deeply emotional 3D CG donghua medium close-up inside the 360-degree glass airport control tower immediately after safe touchdown. "
            "Exact 3D CG Ye Lan from references 1 and 2 (luminous porcelain 3D skin, glossy jet-black low ponytail with soft loose wisps, midnight-navy gold-piped ATC jacket, white shirt with dark ribbon, matte-black single-ear headset, ZERO 2D black outlines). "
            "The crimson emergency alert light is completely extinguished; calm cool slate-blue pre-dawn stillness fills the room as the rain subsides on the outer glass. "
            "On the foreground radar screen sits the single warm-golden aircraft dot glowing peacefully steady at the center (pure geometric rings ONLY, ZERO text). "
            "Ye Lan sets the matte-black radio handset down onto the desk, her tense shoulders dropping visibly as her eyes softly close in profound tear-free relief."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua shot (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> releasing all tension inside the quiet control tower.\n\n"
            "Timeline:\n"
            "[0s-1.2s] Ye Lan slowly uncurls her fingers and lays the matte-black radio handset gently down onto the dark console beside the calm glowing golden radar dot.\n"
            "[1.2s-2.5s] Her stiff shoulders visibly drop downward as she leans slightly back, closing her reddened 3D eyes peacefully and exhaling a long deep breath of relief.\n"
            "[2.5s-3.7s] Soft pale pre-dawn sky glow outside the rain-beaded window gently brightens her 3D hair and serene relaxed face, lips softly closed.\n\n"
            "Gentle unbroken 3D camera pull-back, zero cuts, strictly closed mouth, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S10", "out_dur": 2.8, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_YELAN_3D_PORTRAIT.png", PREV_3D_KF / "P04.png"],
        "key_prompt": (
            "16:9 widescreen luminous Makoto Shinkai golden-dawn 3D CG donghua close-up side profile of Ye Lan standing right beside the tall rain-beaded 360-degree control tower window as the storm clears completely. "
            "Exact 3D CG Ye Lan from references 1 and 2 (flawless translucent 3D porcelain profile, long delicate 3D eyelashes, glossy volumetric jet-black low ponytail, midnight-navy gold-piped collar, black single-ear headset, ZERO 2D black outlines). "
            "Outside the glass, parting clouds reveal a radiant first burst of warm pink-gold sunrise breaking across the wet airport apron far below, washing bright amber-gold 3D rim light across her cheek and eyelashes. "
            "Her clear dark-brown 3D eyes are softly open, gazing downward toward the sunlit tarmac with a sudden tender spark of recognition and a soft warm closed-lips smile."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua close-up (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> by the sunlit dawn tower window.\n\n"
            "Timeline:\n"
            "[0s-1.2s] Radiant pink-gold sunrise sunlight sweeps brightly across Ye Lan's 3D profile and glistening hair strands as her peaceful eyes open wide looking out over the clearing sky.\n"
            "[1.2s-2.5s] Her gaze shifts swiftly downward through the tall window toward the sunlit tarmac far below; her crystalline 3D eyes suddenly light up with joyful recognition.\n"
            "[2.5s-3.7s] A bright tender closed-lips smile breaks warmly across her face as she begins turning eagerly away from the glass.\n\n"
            "Smooth 3D micro-arc camera movement, warm sunlit dust motes drifting in air, single unbroken shot, strictly closed mouth, no text, no subtitles."
        ),
    },
    {
        "id": "S11", "out_dur": 3.2, "trans": "dissolve", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_CHENYU_3D_DONGHUA_FULLBODY.png", PREV_3D_KF / "P01.png"],
        "key_prompt": (
            "16:9 widescreen breathtaking Makoto Shinkai pink-and-gold sunrise panorama on the rain-washed mirror-like airport tarmac (clear radiant dry morning, ZERO falling rain). "
            "Exact handsome 3D CG captain Chen Yu from references 1 and 2 wearing his crisp 3D obsidian-charcoal double-breasted airline captain overcoat with metallic pure-gold four-stripe shoulder bars, white shirt, dark navy tie, straight black trousers (ZERO 2D black outlines). "
            "Huge blazing pink-gold dawn clouds mirror flawlessly across the wet tarmac around a sleek parked silver airliner on the left and the towering 360-degree glass control tower gleaming in golden sunbeams on the right. "
            "Pulling his matte-black flight roller suitcase with the tiny metallic silver airplane-wing charm glinting on its handle, 3D Chen Yu pauses mid-stride across a glowing sky puddle, tilting his handsome head high up toward the sunlit tower with a warm tender smile."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua wide-to-medium shot (FF7R / Love and Deepspace 3D CG). 3D Captain Chen Yu from <Picture 1> on the golden-pink sunrise mirror tarmac.\n\n"
            "Timeline:\n"
            "[0s-1.4s] 3D Chen Yu takes two brisk confident strides forward across the glowing mirror-wet tarmac pulling his matte-black flight suitcase, his tailored dark wool coat hem and short black hair flowing smoothly in the crisp morning breeze.\n"
            "[1.4s-2.6s] He slows cleanly to a stop beside a bright golden reflection puddle and lifts his head high toward the gleaming sunlit glass control tower in the background.\n"
            "[2.6s-3.7s] Golden morning sunflare blooms over the tower roof as a deeply warm, unguarded closed-lips smile softens his sculpted 3D face, then he steps purposefully onward toward the glass terminal skybridge.\n\n"
            "Sweeping 3D cinema lateral-to-dolly tracking camera, radiant Makoto Shinkai dawn atmosphere, strictly closed mouth, no speaking, no text, no subtitles."
        ),
    },

    # --- ACT C: SUNRISE RUN & TEAR-FREE GLASS REUNION (34.6s - 49.6s, 5 shots, avg 3.0s/shot) ---
    {
        "id": "S12", "out_dur": 3.0, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_YELAN_3D_PORTRAIT.png", CHAR_DIR / "CHAR_YELAN_3D_DONGHUA_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen sunlit energetic 3D CG donghua medium shot inside the bright 360-degree glass airport control tower flooded with blazing warm golden-pink sunrise beams and floating luminous dust motes (clear bright dawn, ZERO rain). "
            "Exact breathtakingly beautiful 3D CG Ye Lan from references 1 and 2 wearing her crisp tailored 3D midnight-navy gold-piped stand-collar ATC jacket, white collared shirt with dark ribbon tie, high-waist charcoal trousers (ZERO 2D black outlines). "
            "Caught mid-motion lifting her matte-black single-ear aviation headset swiftly off her head with both graceful 3D hands, her glossy jet-black low ponytail fanning dynamically in backlit golden sunbeams as she pivots eagerly toward the tower exit door with glowing eyes and a joyful closed-lips smile."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua waist-up medium shot (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> inside the sunlit golden dawn control tower.\n\n"
            "Timeline:\n"
            "[0s-1.3s] Ye Lan swiftly lifts the matte-black aviation headset completely off her head with both hands and lowers it smoothly down onto the console.\n"
            "[1.3s-2.5s] Staying in one continuous waist-up medium shot (STRICTLY NO wide cut, NO angle jump), she turns eagerly toward the right as her glossy 3D low ponytail swings gracefully through sparkling golden dust motes.\n"
            "[2.5s-3.7s] Moving briskly forward right across the sunlit tower toward the glass door, her midnight-navy jacket and dark hair catch warm morning rays, radiant closed-lips smile.\n\n"
            "Single continuous unbroken medium tracking camera, strictly closed mouth, zero cuts, zero wardrobe change, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S13", "out_dur": 3.0, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_YELAN_3D_PORTRAIT.png", CHAR_DIR / "CHAR_YELAN_3D_DONGHUA_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen kinetic radiant 3D CG donghua medium tracking shot inside a towering sunlit glass airport jetbridge skybridge bathed in blindingly beautiful Makoto Shinkai golden-pink sunrise light (clear radiant dawn, ZERO rain). "
            "Exact 3D CG Ye Lan from references 1 and 2 wearing ONLY her tailored 3D midnight-navy gold-piped stand-collar ATC uniform jacket, white shirt with dark ribbon tie, and charcoal straight trousers (NO headset, NO trench coat, NO tumbler, matching S12 exact continuity, ZERO 2D black outlines). "
            "Leaning forward in an eager, graceful run straight down the luminous glass-walled corridor toward camera, her glossy volumetric 3D jet-black ponytail and loose cheek wisps streaming backward in golden morning backlight; sunlit parked airliners and radiant pink-gold dawn clouds blur past outside the floor-to-ceiling windows."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua forward-leading tracking shot (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> running gracefully down the golden sunrise glass skybridge.\n\n"
            "Timeline:\n"
            "[0s-1.5s] Ye Lan runs briskly and naturally forward down the sun-drenched glass airport corridor, shoulders moving fluidly, glossy 3D ponytail and dark hair wisps streaming in glowing golden morning backlight; her poised joyful gaze stays fixed slightly off-axis ahead (NOT staring into camera).\n"
            "[1.5s-2.7s] Sunlit glass window pillars and golden tarmac bokeh glide swiftly past behind her as she leans eagerly forward wearing a serene, restrained, completely closed-lips gentle smile (STRICTLY NO open mouth, NO wide grin).\n"
            "[2.7s-3.7s] She eases smoothly out of her run slowing gracefully toward a gentle breathless stop, lips softly closed, eyes glowing warmly.\n\n"
            "Smooth cinema stabilizer backward-tracking 3D camera, single unbroken shot, strictly closed mouth, no open-mouth laughing, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S14", "out_dur": 3.0, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_CHENYU_3D_PORTRAIT.png", CHAR_DIR / "CHAR_CHENYU_3D_DONGHUA_FULLBODY.png"],
        "key_prompt": (
            "16:9 widescreen radiant golden-sunrise 3D CG donghua medium reverse-shot inside the exact same luminous glass airport skybridge corridor (clear bright pink-gold sunrise pouring through tall windows, ZERO rain). "
            "Exact handsome 3D CG captain Chen Yu from references 1 and 2 wearing his sculpted 3D obsidian-charcoal double-breasted airline captain overcoat with metallic pure-gold four-stripe shoulder bars, white shirt, dark navy tie, pulling his matte-black flight roller suitcase with the tiny metallic silver airplane-wing charm (ZERO 2D black outlines). "
            "Caught mid-turn pivoting smoothly around toward camera upon hearing footsteps—golden dawn sunbeams flaring around his windswept 3D black hair and broad wool coat shoulders as his deep slate-gray 3D eyes widen softly with tender joy and a melting warm closed-lips smile blooms on his face."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua shot (FF7R / Love and Deepspace 3D CG). 3D Captain Chen Yu from <Picture 1> turning around in the golden sunrise glass corridor.\n\n"
            "Timeline:\n"
            "[0s-1.2s] Hearing running footsteps, Chen Yu halts his black flight roller suitcase and pivots his upper body and head swiftly around toward camera, his dark wool overcoat flaring smoothly in 3D motion.\n"
            "[1.2s-2.5s] Seeing her ahead through the sunlit glass corridor, all overnight flight fatigue vanishes instantly from his handsome 3D face; his eyes soften warmly and a deeply loving closed-lips smile blossoms.\n"
            "[2.5s-3.7s] Letting go of the suitcase handle slightly, he takes a natural eager step forward into the golden morning light beams.\n\n"
            "Smooth 3D dolly-in camera with golden morning sunflare parallax, single unbroken shot, strictly closed mouth, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S15", "out_dur": 3.0, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_YELAN_3D_PORTRAIT.png", CHAR_DIR / "CHAR_CHENYU_3D_PORTRAIT.png"],
        "key_prompt": (
            "16:9 widescreen iconic romantic theatrical 3D CG donghua two-shot at the sparkling transparent glass airside divider inside the golden-sunrise airport skybridge (Makoto Shinkai glowing pink-amber sunrise light & floating gold light motes, ZERO rain). "
            "On the left stands exact 3D CG Ye Lan from reference 1 (midnight-navy gold-piped ATC jacket, white shirt with dark ribbon, glossy low black ponytail, NO headset); on the right just across the crystal-clear vertical glass partition stands exact handsome 3D CG captain Chen Yu from reference 2 (obsidian-charcoal double-breasted captain overcoat with pure-gold 4-stripe shoulder bars, white shirt, dark navy tie). "
            "BOTH rendered in the EXACT same seamless FF7R / Love and Deepspace 3D CG shader (ZERO 2D black outlines). "
            "Gazing deeply into each other's smiling eyes from inches apart across the sunlit glass, Chen Yu gently presses his right palm flat against his side of the warm golden glass while Ye Lan lifts her slender right hand matching palm-to-palm against his hand across the glass—both radiating pure, relieved, completely tear-free smiles."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua romantic two-shot (FF7R / Love and Deepspace 3D CG). 3D Ye Lan and 3D Chen Yu from <Picture 1> meeting across the sunlit golden airport glass.\n\n"
            "Timeline:\n"
            "[0s-1.4s] Standing inches apart across the sunlit clear glass divider, Chen Yu warmly steadies his palm against the glass while Ye Lan slowly raises her graceful right hand until their fingers and palms align softly palm-to-palm through the golden reflection.\n"
            "[1.4s-2.6s] Warm pink-gold sunrise rays flare gently through the glass between their matching palms as both lean half an inch closer, eyes shining with quiet unspoken devotion.\n"
            "[2.6s-3.7s] Their tender closed-lips smiles deepen simultaneously as sunlit dust motes shimmer around their 3D hair and uniforms.\n\n"
            "Slow graceful 3D orbital camera arc around the sunlit glass partition, single unbroken shot, strictly closed mouths, no speaking, no text, no subtitles."
        ),
    },
    {
        "id": "S16", "out_dur": 3.0, "trans": "cut", "reuse_kf": None, "reuse_clip": None, "is_char": True,
        "refs": [CHAR_DIR / "CHAR_YELAN_3D_PORTRAIT.png", PREV_3D_KF / "P04.png"],
        "key_prompt": (
            "16:9 widescreen unforgettable theatrical 3D CG donghua finale close-up portrait of Ye Lan standing inside the golden sunrise glass skybridge (clear radiant dawn, ZERO rain). "
            "Exact breathtakingly beautiful 3D CG Ye Lan from references 1 and 2 (flawless translucent 3D porcelain face, luminous sparkling warm-chestnut 3D almond eyes, glossy volumetric jet-black low ponytail backlit like spun gold, midnight-navy gold-piped ATC jacket with white collar and dark ribbon, NO headset, ZERO 2D black outlines). "
            "Through the spotless floor-to-ceiling skybridge glass behind her blazes a breathtaking Makoto Shinkai rose-gold and cerulean morning sky where a gleaming silver airliner lifts smoothly off the runway into the sunrise. "
            "Gracefully tucking a soft sunlit black strand behind her ear with her slender 3D right hand, she looks softly off-camera right toward Chen Yu and blossoms into the purest, warmest, completely tear-free radiant smile."
        ),
        "vid_prompt": (
            "High-budget theatrical 3D stylized Chinese donghua finale close-up (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> bathed in radiant golden sunrise light.\n\n"
            "Timeline:\n"
            "[0s-1.4s] Ye Lan gracefully lifts her 3D right hand and tucks a sunlit stray black hair lock smoothly behind her ear while golden morning light shimmers across her hair and eyes.\n"
            "[1.4s-2.6s] Lowering her hand softly, she tilts her head subtly toward off-camera right as a genuinely radiant, completely tear-free closed-lips smile blooms brightly across her face.\n"
            "[2.6s-3.7s] Behind the sparkling glass window, a distant silver airliner climbs smoothly upward into the glowing golden-pink sunrise clouds as drifting gold light particles float peacefully across frame.\n\n"
            "Poetic slow 3D cinema pull-back bathed in warm sunrise lens flare, single unbroken shot, strictly closed mouth, no speaking, no text, no subtitles."
        ),
    },
]

PILOT_LYRICS = [
    (0.50,  5.35, "爱 三万里程的孤单"),
    (5.80,  8.95, "闪着等待的泪光"),
    (9.20, 12.25, "眺望可能的远方"),
    (12.60, 17.80, "Oh 爱 再远都在你身旁"),
    (18.20, 21.85, "心疼了解的目光"),
    (22.25, 25.45, "不流泪的机场"),
    (25.70, 29.45, "划下或多或少的伤"),
    (29.95, 33.20, "或真或假的谎"),
    (33.75, 36.95, "只求不忘了我"),
    (37.20, 41.40, "最真的模样"),
    (43.55, 48.50, "最真的微笑"),
]

PACE_LOCK = threading.Lock()
_LAST_START = 0.0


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
    im.save(buf, format="JPEG", quality=92, optimize=True)
    buf.seek(0)
    return (rp.with_suffix(".jpg").name, buf, "image/jpeg")


def probe_dur(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(path)], text=True
    )
    return float(json.loads(out)["format"]["duration"])


def gen_keyframe_one(s: dict[str, Any], quality: str, min_interval: float, retries: int, overwrite: bool) -> dict[str, Any]:
    out_path = KF_DIR / f"{s['id']}.png"
    if s["reuse_kf"] is not None:
        if not out_path.exists() or overwrite:
            shutil.copy2(s["reuse_kf"], out_path)
        return {"id": s["id"], "status": "OK", "cached": True}
    if out_path.exists() and not overwrite and out_path.stat().st_size > 10240:
        return {"id": s["id"], "status": "OK", "cached": True}

    api_key = os.environ["GPT_IMAGE_API_KEY"]
    base_url = os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1").rstrip("/")
    model = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst")
    headers = {"Authorization": "Bearer " + api_key}
    full_prompt = f"{STYLE_LOCK_3DCG} {s['key_prompt']} Strictly avoid: {NEG_LOCK}."
    ref_paths: list[Path] = s["refs"]
    cur_q = quality
    t0 = time.time()
    last_err = ""

    for attempt in range(1, retries + 2):
        pace_request(min_interval)
        try:
            url = f"{base_url}/images/edits"
            fk = "image[]" if len(ref_paths) > 1 else "image"
            files = [(fk, prepare_ref(rp)) for rp in ref_paths]
            resp = requests.post(
                url, headers=headers,
                data={"model": model, "prompt": full_prompt, "size": "1536x1024", "quality": cur_q, "background": "opaque", "output_format": "png"},
                files=files, timeout=240,
            )
            if resp.status_code == 400 and fk == "image[]":
                files = [("image", prepare_ref(rp)) for rp in ref_paths]
                resp = requests.post(
                    url, headers=headers,
                    data={"model": model, "prompt": full_prompt, "size": "1536x1024", "quality": cur_q, "background": "opaque", "output_format": "png"},
                    files=files, timeout=240,
                )
            if resp.status_code in (429, 500, 502, 503, 504, 520, 522, 524) and attempt <= retries:
                wait_s = 16 if "rate_limit" in resp.text.lower() else 8 * attempt
                print(f"  [WARN] V2 KF {s['id']} HTTP {resp.status_code} (try {attempt}), retry in {wait_s}s...", flush=True)
                time.sleep(wait_s)
                continue
            if resp.status_code >= 400:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:250]}")
            item = resp.json()["data"][0]
            raw = base64.b64decode(item["b64_json"]) if item.get("b64_json") else requests.get(item["url"], timeout=120).content
            im = Image.open(io.BytesIO(raw))
            im.load()
            if im.format != "PNG":
                buf = io.BytesIO()
                im.save(buf, format="PNG", optimize=True)
                raw = buf.getvalue()
            out_path.write_bytes(raw)
            print(f"  [OK]   V2 KF {s['id']} ({im.size[0]}x{im.size[1]}, {len(raw)//1024} KB, {time.time()-t0:.1f}s)", flush=True)
            return {"id": s["id"], "status": "OK", "cached": False}
        except Exception as exc:
            last_err = str(exc)
            if attempt <= retries:
                time.sleep(6 * attempt)
            else:
                break
    print(f"  [FAIL] V2 KF {s['id']}: {last_err}", flush=True)
    return {"id": s["id"], "status": "FAIL", "error": last_err}


def build_kf_sheet() -> Path:
    imgs = [(s["id"], KF_DIR / f"{s['id']}.png", s["out_dur"]) for s in SHOTS if (KF_DIR / f"{s['id']}.png").exists()]
    cols, cw, ch, hh, pad = 4, 384, 256, 26, 10
    rows = (len(imgs) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cw + (cols + 1) * pad, rows * (ch + hh) + (rows + 1) * pad), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)
    for idx, (sid, p, od) in enumerate(imgs):
        r, c = divmod(idx, cols)
        x = pad + c * (cw + pad)
        y = pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
        draw.text((x + 8, y + 6), f"{sid} ({od}s 3D-CG)", fill=(245, 245, 245))
        canvas.paste(Image.open(p).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
    dest = V2_DIR / "qc_v2_keyframes_16.jpg"
    canvas.save(dest, quality=90)
    return dest


def run_keyframes(wanted: set[str] | None, concurrency: int, quality: str, min_interval: float, retries: int, overwrite: bool) -> int:
    KF_DIR.mkdir(parents=True, exist_ok=True)
    # Always copy reusable 3D CG keyframes immediately
    for s in SHOTS:
        if s["reuse_kf"] is not None:
            dst = KF_DIR / f"{s['id']}.png"
            if not dst.exists() or overwrite:
                shutil.copy2(s["reuse_kf"], dst)
    shots = [s for s in SHOTS if (s["reuse_kf"] is None) and (wanted is None or s["id"] in wanted)]
    print(f"\n=== [不流泪的机场 V2 3D精模漫剧] Keyframes ({len(shots)} new | concurrency={concurrency} | q={quality}) ===", flush=True)
    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=min(concurrency, max(1, len(shots)))) as pool:
        futs = [pool.submit(gen_keyframe_one, s, quality, min_interval, retries, overwrite) for s in shots]
        for f in as_completed(futs):
            results.append(f.result())
    sheet = build_kf_sheet()
    ok = sum(1 for r in results if r["status"] == "OK")
    print(f"=== V2 Keyframes Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | Sheet={sheet} ===", flush=True)
    return 0 if ok == len(shots) else 1


# ---------------- PHASE 2: LOCAL A800 20-STEP NON-TURBO FULL-MODEL VIDEOS ----------------
def upload_image(img_path: Path, tag: str) -> str:
    with img_path.open("rb") as f:
        r = requests.post(
            f"{COMFY_BASE_URL}/upload/image",
            files={"image": (f"{tag}_{img_path.name}", f, "image/png")},
            data={"overwrite": "true"}, timeout=30,
        )
    r.raise_for_status()
    return r.json()["name"]


def build_20step_workflow(uploaded_img: str, prompt: str, width: int, height: int, frames: int, steps: int, seed: int, prefix: str) -> dict[str, Any]:
    # Full undistilled MiniMax H3 FL2VA (NO 4-step Turbo LoRA!) -> dramatically richer 3D acting & fluid physics!
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": DEFAULT_UNET, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": DEFAULT_CLIP, "type": "minimax", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_VIDEO_VAE}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_AUDIO_VAE}},
        "16": {"class_type": "LoadImage", "inputs": {"image": uploaded_img}},
        "6": {
            "class_type": "MiniMaxH3ImageToVideo",
            "inputs": {"clip": ["2", 0], "vae": ["3", 0], "prompt": prompt, "width": width, "height": height, "length": frames, "first_frame": ["16", 0]},
        },
        "7": {"class_type": "BasicGuider", "inputs": {"model": ["1", 0], "conditioning": ["6", 0]}},
        "8": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
        "9": {"class_type": "BasicScheduler", "inputs": {"model": ["1", 0], "scheduler": "simple", "steps": steps, "denoise": 1.0}},
        "10": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "11": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["10", 0], "guider": ["7", 0], "sampler": ["8", 0], "sigmas": ["9", 0], "latent_image": ["6", 1]}},
        "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["3", 0]}},
        "13": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["11", 0], "vae": ["4", 0]}},
        "14": {
            "class_type": "CreateVideo",
            "inputs": {"images": ["12", 0], "audio": ["13", 0], "fps": 24.0, "bit_depth": 8, "color_space": "sRGB", "chroma_subsampling": "auto", "codec": "none"},
        },
        "15": {"class_type": "SaveVideo", "inputs": {"video": ["14", 0], "filename_prefix": prefix, "format": "mp4", "codec": "h264"}},
    }


def build_video_qc_sheets() -> list[Path]:
    tmp = V2_DIR / "_vid_qc_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    rows = []
    for s in SHOTS:
        mp4 = CLIP_DIR / f"{s['id']}.mp4"
        if not mp4.exists() or mp4.stat().st_size < 40000:
            continue
        d = probe_dur(mp4)
        mb = mp4.stat().st_size / (1024 * 1024)
        fs = []
        for lbl, tpos in [("h", 0.2), ("m", d * 0.5), ("t", max(0.3, d - 0.3))]:
            jpg = tmp / f"{s['id']}_{lbl}.jpg"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{tpos:.2f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "4", str(jpg)], check=True)
            fs.append(jpg)
        rows.append((s["id"], d, mb, fs))

    def render(chunk, fname):
        if not chunk:
            return None
        cw, ch, hh, pad = 320, 180, 24, 8
        canvas = Image.new("RGB", (3 * cw + 4 * pad, len(chunk) * (ch + hh) + (len(chunk) + 1) * pad), (18, 20, 26))
        draw = ImageDraw.Draw(canvas)
        for ri, (vid, d, mb, fs) in enumerate(chunk):
            y = pad + ri * (ch + hh + pad)
            for ci, (fp, lbl) in enumerate(zip(fs, [f"{vid} HEAD", f"{vid} MID ({d/2:.1f}s)", f"{vid} TAIL ({d:.1f}s|{mb:.1f}MB)"])):
                x = pad + ci * (cw + pad)
                draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
                draw.text((x + 6, y + 6), lbl, fill=(245, 245, 245))
                canvas.paste(Image.open(fp).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
        dest = V2_DIR / fname
        canvas.save(dest, quality=86)
        return dest

    mid = (len(rows) + 1) // 2
    out = [p for p in [render(rows[:mid], "qc_v2_videos_part1.jpg"), render(rows[mid:], "qc_v2_videos_part2.jpg")] if p]
    shutil.rmtree(tmp, ignore_errors=True)
    return out


def run_videos(wanted: set[str] | None, width: int, height: int, steps: int, overwrite: bool) -> int:
    CLIP_DIR.mkdir(parents=True, exist_ok=True)
    # Reuse S01 verified 20-step test clip immediately
    for s in SHOTS:
        if s["reuse_clip"] is not None and Path(s["reuse_clip"]).exists():
            dst = CLIP_DIR / f"{s['id']}.mp4"
            if not dst.exists() or overwrite:
                shutil.copy2(s["reuse_clip"], dst)
    shots = [s for s in SHOTS if (s["reuse_clip"] is None) and (wanted is None or s["id"] in wanted)]
    tag = "s1_v2_20step"
    print(f"\n=== [不流泪的机场 V2 3D精模漫剧] Local A800 20-step NON-TURBO ({len(shots)} clips | {width}x{height} | 90f/3.75s) ===", flush=True)
    t0 = time.time()
    ok = 0
    for s in shots:
        out_mp4 = CLIP_DIR / f"{s['id']}.mp4"
        if out_mp4.exists() and not overwrite and out_mp4.stat().st_size > 40000:
            ok += 1
            print(f"  [CACHED] {s['id']}", flush=True)
            continue
        kf = KF_DIR / f"{s['id']}.png"
        if not kf.exists():
            if s["reuse_kf"] is not None and Path(s["reuse_kf"]).exists():
                KF_DIR.mkdir(parents=True, exist_ok=True)
                shutil.copy2(s["reuse_kf"], kf)
            else:
                raise FileNotFoundError(f"Missing keyframe: {kf}")
        frames = 90  # 90 % 17 == 5 -> exact 3.75s at 24fps (ample room for 2.6s-3.6s 1.0x shots!)
        up = upload_image(kf, tag)
        seed = random.randint(1, 2**52)
        prefix = f"{tag}_{s['id']}_{uuid.uuid4().hex[:6]}"
        ts = time.time()
        wf = build_20step_workflow(up, s["vid_prompt"], width, height, frames, steps, seed, prefix)
        q = requests.post(f"{COMFY_BASE_URL}/prompt", json={"prompt": wf, "client_id": f"{tag}-{s['id']}"}, timeout=30)
        q.raise_for_status()
        pid = q.json()["prompt_id"]
        print(f"  [GPU]  Queued {s['id']} ({width}x{height}, 90f/3.75s, {steps} steps, pid={pid[:8]})...", flush=True)
        deadline = time.time() + 900
        saved = None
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
                raise RuntimeError(f"ComfyUI error on {s['id']}: {st.get('messages')}")
            no = entry.get("outputs", {}).get("15", {})
            cands = (no.get("videos") or []) + (no.get("images") or []) + (no.get("gifs") or [])
            if cands:
                it = cands[0]
                saved = (COMFY_OUT_DIR / it["subfolder"] / it["filename"]) if it.get("subfolder") else (COMFY_OUT_DIR / it["filename"])
                break
            if st.get("completed"):
                break
        if not saved or not saved.exists():
            ms = sorted(COMFY_OUT_DIR.rglob(f"{prefix}*.mp4"))
            saved = ms[-1] if ms else None
        if not saved or not saved.exists():
            print(f"  [FAIL] {s['id']}: timeout", flush=True)
            continue
        shutil.copy2(saved, out_mp4)
        ok += 1
        print(f"  [OK]   VID {s['id']} ({out_mp4.stat().st_size//1024} KB, {time.time()-ts:.1f}s)", flush=True)

    sheets = build_video_qc_sheets()
    print(f"=== V2 Videos Done in {time.time()-t0:.1f}s | OK={ok}/{len(shots)} | QC={[str(x) for x in sheets]} ===", flush=True)
    return 0 if ok == len(shots) else 1


# ---------------- PHASE 3: 1080P 1.0x HIGH-DENSITY ASSEMBLY ----------------
def ass_time(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def run_assemble() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    seg_dir = OUT_DIR / "_segs"
    seg_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    fps = 24
    dissolve_dur = 0.45
    total_video_dur = sum(s["out_dur"] for s in SHOTS) - sum(dissolve_dur for s in SHOTS[1:] if s["trans"] == "dissolve")

    master_mp3 = SONG_DIR / "audio" / "song_master.mp3"
    pilot_audio = OUT_DIR / "pilot_audio.wav"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{AUDIO_START_SEC:.3f}", "-t", f"{total_video_dur:.3f}",
        "-i", str(master_mp3),
        "-af", f"afade=t=in:st=0:d=0.35,afade=t=out:st={max(0, total_video_dur-1.6):.3f}:d=1.6",
        str(pilot_audio),
    ], check=True)

    ass_path = OUT_DIR / "pilot_v2_lyrics.ass"
    ass_lines = [
        """[Script Info]
Title: 不流泪的机场 - V2 3D精模动态漫剧样片 (49s)
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Noto Serif CJK SC,48,&H00FFFFFF,&H000000FF,&H400A101C,&H8004060A,0,0,0,0,100,100,3.5,0,1,2.6,1.6,2,80,80,52,1
Style: SceneTag,Noto Sans CJK SC,26,&H25F2F5FA,&H000000FF,&H500A101C,&H8004060A,0,0,0,0,100,100,5,0,1,1.6,1.0,7,68,60,44,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""
    ]
    ass_lines.append(f"Dialogue: 1,{ass_time(0.3)},{ass_time(3.5)},SceneTag,,0,0,0,,{{\\fad(250,450)}}深夜 · 强雷暴返航迫降")
    ass_lines.append(f"Dialogue: 1,{ass_time(31.2)},{ass_time(34.5)},SceneTag,,0,0,0,,{{\\fad(350,500)}}破晓 · 廊桥重逢")
    for l0, l1, txt in PILOT_LYRICS:
        ass_lines.append(f"Dialogue: 0,{ass_time(l0)},{ass_time(l1)},Lyric,,0,0,0,,{{\\fad(120,140)}}{txt}")
    ass_path.write_text("\n".join(ass_lines) + "\n", encoding="utf-8")

    seg_info: list[tuple[Path, float, str]] = []
    for idx, s in enumerate(SHOTS):
        src = CLIP_DIR / f"{s['id']}.mp4"
        real_d = probe_dur(src)
        out_d = float(s["out_dur"])
        trim_st = 0.05
        avail = real_d - trim_st - 0.04
        if avail >= out_d:
            vf = (
                f"trim=start={trim_st:.3f}:duration={out_d:.3f},setpts=PTS-STARTPTS,"
                f"fps={fps},scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0.0,"
                f"setsar=1,format=yuv420p"
            )
        else:
            factor = out_d / max(0.5, avail)
            vf = (
                f"trim=start={trim_st:.3f}:duration={avail:.3f},setpts=(PTS-STARTPTS)*{factor:.6f},"
                f"fps={fps},scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:5:5:0.0,"
                f"setsar=1,format=yuv420p"
            )
        seg_mp4 = seg_dir / f"{idx:02d}_{s['id']}.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", str(src),
            "-an", "-vf", vf, "-t", f"{out_d:.3f}",
            "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p",
            str(seg_mp4),
        ], check=True)
        seg_info.append((seg_mp4, probe_dur(seg_mp4), s["trans"]))

    final_mp4 = OUT_DIR / "不流泪的机场_V2统一3D精模动态漫剧样片_49s_1080p.mp4"
    inputs: list[str] = []
    for p, _, _ in seg_info:
        inputs += ["-i", str(p)]
    inputs += ["-i", str(pilot_audio)]

    fc_parts: list[str] = []
    for i in range(len(seg_info)):
        fc_parts.append(f"[{i}:v]fps={fps},settb=1/24000,setpts=PTS-STARTPTS[s{i}]")
    cur_label = "[s0]"
    cur_len = seg_info[0][1]
    for i in range(1, len(seg_info)):
        trans = seg_info[i][2]
        out_label = f"[v{i}]"
        if trans == "dissolve":
            offset = cur_len - dissolve_dur
            fc_parts.append(f"{cur_label}[s{i}]xfade=transition=fade:duration={dissolve_dur:.3f}:offset={offset:.3f},settb=1/24000{out_label}")
            cur_len = offset + seg_info[i][1]
        else:
            fc_parts.append(f"{cur_label}[s{i}]concat=n=2:v=1:a=0,settb=1/24000{out_label}")
            cur_len += seg_info[i][1]
        cur_label = out_label

    ass_esc = str(ass_path).replace("\\", "\\\\").replace(":", "\\:")
    fc_parts.append(
        f"{cur_label}fade=t=in:st=0:d=0.40,fade=t=out:st={max(0, cur_len-1.6):.2f}:d=1.6,"
        f"ass='{ass_esc}',format=yuv420p[vout]"
    )

    subprocess.run([
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(fc_parts),
        "-map", "[vout]", "-map", f"{len(seg_info)}:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-shortest",
        str(final_mp4),
    ], check=True)

    fdur = probe_dur(final_mp4)
    fmb = final_mp4.stat().st_size / (1024 * 1024)
    print(f"  [OK] V2 FINAL 1080p PILOT -> {final_mp4} ({fdur:.2f}s, {fmb:.2f} MB, {time.time()-t0:.1f}s)", flush=True)

    qc_tmp = OUT_DIR / "_qc16"
    qc_tmp.mkdir(parents=True, exist_ok=True)
    cw, ch, hh, pad = 384, 216, 26, 10
    canvas = Image.new("RGB", (4 * cw + 5 * pad, 4 * (ch + hh) + 5 * pad), (18, 20, 26))
    draw = ImageDraw.Draw(canvas)
    t_cursor = 0.0
    for idx, s in enumerate(SHOTS):
        if idx > 0 and s["trans"] == "dissolve":
            t_cursor -= dissolve_dur
        sample_ts = min(fdur - 0.35, t_cursor + s["out_dur"] * 0.55)
        jpg = qc_tmp / f"f_{idx:02d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{sample_ts:.2f}", "-i", str(final_mp4), "-frames:v", "1", "-q:v", "3", str(jpg)], check=True)
        r, c = divmod(idx, 4)
        x = pad + c * (cw + pad)
        y = pad + r * (ch + hh + pad)
        draw.rectangle([x, y, x + cw, y + hh], fill=(38, 42, 54))
        draw.text((x + 8, y + 6), f"{s['id']} @ {sample_ts:.1f}s ({s['out_dur']}s 1.0x)", fill=(245, 245, 245))
        canvas.paste(Image.open(jpg).convert("RGB").resize((cw, ch), getattr(Image, "Resampling", Image).LANCZOS), (x, y + hh))
        t_cursor += s["out_dur"]
    qc16 = OUT_DIR / "qc_v2_final_16shots.jpg"
    canvas.save(qc16, quality=90)
    shutil.rmtree(qc_tmp, ignore_errors=True)
    shutil.rmtree(seg_dir, ignore_errors=True)
    print(f"  [QC] 16-shot delivery sheet -> {qc16}", flush=True)
    return 0


def main() -> int:
    load_dotenv(STUDIO_ROOT / ".env")
    p = argparse.ArgumentParser()
    p.add_argument("--phase", choices=["keyframes", "videos", "assemble"], required=True)
    p.add_argument("--ids", default="")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--min-interval", type=float, default=6.5)
    p.add_argument("--quality", default="medium", choices=["low", "medium", "high"])
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--width", type=int, default=1024)
    p.add_argument("--height", type=int, default=576)
    p.add_argument("--steps", type=int, default=20)
    p.add_argument("--overwrite", action="store_true")
    args = p.parse_args()
    wanted = {x.strip().upper() for x in args.ids.split(",") if x.strip()} if args.ids else None

    if args.phase == "keyframes":
        return run_keyframes(wanted, args.concurrency, args.quality, args.min_interval, args.retries, args.overwrite)
    elif args.phase == "videos":
        return run_videos(wanted, args.width, args.height, args.steps, args.overwrite)
    elif args.phase == "assemble":
        return run_assemble()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
