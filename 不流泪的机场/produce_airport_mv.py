#!/usr/bin/env python3
"""
Song #1 《不流泪的机场》 End-to-End Keyframe + Local A800 MiniMax H3 I2V Video Pipeline.

- --phase keyframes : Generates all 22 widescreen 16:9 cinema keyframes (1536x1024)
                      via Mengma AI gpt-image-2.6-sunburst (concurrency=4, paced 6.5s),
                      strictly binding youthful Ye Lan & Chen Yu Look1/Look2 refs.
- --phase videos    : Drives LOCAL NVIDIA A800 GPU ComfyUI MiniMax H3 FL2VA (http://127.0.0.1:8188)
                      using native first_frame I2V + 4-step Turbo LoRA to render V01.mp4 .. V22.mp4.
                      Zero cloud video cost; runs concurrently while cloud image API generates Songs #2-#10!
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
REPORT_PATH = SONG_DIR / "mv_pipeline_report.json"

COMFY_BASE_URL = os.environ.get("COMFY_BASE_URL", "http://127.0.0.1:8188").rstrip("/")
COMFY_OUT_DIR = Path(os.environ.get("COMFY_OUTPUT_DIR", "/mnt/data/minimax-h3/ComfyUI/output"))

DEFAULT_UNET = "minimax_h3_fl2va_pruned_int8_convrot.safetensors"
DEFAULT_CLIP = "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"
DEFAULT_VIDEO_VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
DEFAULT_AUDIO_VAE = "minimax_h3_audio_vae_fp32.safetensors"
DEFAULT_TURBO_LORA = "minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors"

PACE_LOCK = threading.Lock()
REPORT_LOCK = threading.Lock()
_LAST_START = 0.0

GLOBAL_STYLE_3D = (
    "Hyper-realistic 3D CGI modern urban cinema film still, Unreal Engine 5 MetaHuman & Octane Render "
    "feature-film quality, true-to-life East Asian 7.5-head adult anatomical proportions (NOT Pixar/cartoon/anime), "
    "photorealistic skin subsurface scattering with fine natural pores, realistic iris reflections, individual "
    "hair strands, physically based realistic fabric weave and reflections, 16:9 widescreen anamorphic cinema "
    "aspect ratio, natural film grain, shallow depth of field. STRICTLY ZERO text, ZERO letters, ZERO numbers, "
    "ZERO logos, ZERO watermarks, ZERO subtitles anywhere in the frame."
)

NEGATIVE_TAIL = (
    " Strictly avoid: Pixar, cartoon, anime, plastic skin, text, letters, numbers, readable screens, "
    "watermarks, subtitles, logos, extra fingers, distorted hands, tight skinny pants."
)

I2V_SILENT_SUFFIX = (
    " Hyper-realistic 3D cinema film motion, smooth natural physics, silent acting, closed mouth, "
    "no speaking, no subtitles, no on-screen text, no watermark, natural gaze."
)

# Exact 22-shot linear storyboard from 《不流泪的机场》完整故事文档与逐镜分镜剧本.md
SHOTS: list[dict[str, Any]] = [
    {
        "id": "V01", "dur": 5, "refs": [],
        "key_prompt": (
            "Wide establishing shot of a vast modern international airport at deep blue twilight dusk, shot on "
            "24mm anamorphic lens. Thousands of warm amber and crisp white runway guidance lights stretch into "
            "a river of stars across the tarmac. In the upper-right third stands a tall solitary 360-degree "
            "sloped-glass airport air traffic control tower glowing faintly from within. Far down the apron, a "
            "silver-white commercial airliner taxis with faint heat haze shimmering behind its engines."
        ),
        "vid_prompt": (
            "24mm anamorphic lens, slow steady dolly push-in across the twilight airport runway light sea toward "
            "the solitary glowing 360-degree glass control tower. Distant commercial airliner taxis smoothly "
            "along the apron with faint shimmering engine heat haze and blinking navigation lights."
        ),
    },
    {
        "id": "V02", "dur": 5, "refs": ["CAST_CHAR_CHENYU_FULL_L1_CAPTAIN_3D.png", "CAST_CHAR_YELAN_FULL_L2_TRENCH_3D.png"],
        "key_prompt": (
            "Medium tracking shot inside a cool-white narrow glass airport staff jetbridge corridor at dusk, "
            "shot on 35mm lens. The young male airline captain (exact face and dark charcoal double-breasted "
            "pilot overcoat with pure gold horizontal stripes from reference 1) strides briskly from left to "
            "right pulling a matte-black hard-shell flight roller suitcase with a tiny silver airplane-wing "
            "metal charm tied to the handle, glancing down at his wristwatch. Further ahead by the right glass "
            "corner stands the young female controller (exact face and pale slate-blue loose trench coat over "
            "dark navy uniform from reference 2) waiting quietly, dusk tarmac lights glowing outside the glass."
        ),
        "vid_prompt": (
            "35mm lens, smooth side tracking camera following the airline captain striding briskly down the "
            "cool-white glass jetbridge pulling his black roller suitcase, glancing briefly at his wristwatch "
            "before coming to a stop half a step in front of the waiting woman in her pale slate-blue trench coat."
        ),
    },
    {
        "id": "V03", "dur": 10, "refs": ["CAST_CHAR_YELAN_FULL_L2_TRENCH_3D.png", "CAST_CHAR_CHENYU_FULL_L1_CAPTAIN_3D.png"],
        "key_prompt": (
            "Intimate medium close-up two-shot inside the cool-white glass airport jetbridge corner at dusk, "
            "shot on 50mm lens. On the left, the young woman (exact face, neat low ponytail, and unbuttoned "
            "pale slate-blue trench coat over dark navy uniform from reference 1) hands a matte-black insulated "
            "tumbler with a tiny silver airplane-wing charm to the young male captain on the right (exact face "
            "and dark charcoal double-breasted pilot overcoat from reference 2). His larger hand gently covers "
            "her fingers around the black tumbler. Her eyes glisten slightly at the lower rim while holding back "
            "tears, lips curving into a brave warm restrained smile. Soft dusk tarmac lights blur through glass behind."
        ),
        "vid_prompt": (
            "50mm lens, slow subtle dolly-in on the two characters in the glass jetbridge. The captain gently "
            "presses his warm hand over her fingers around the matte-black tumbler with tiny silver wing charm; "
            "she tilts her chin slightly up and blinks twice to hold back tears, keeping a warm brave smile as "
            "she lightly nudges his forearm toward the boarding gate. A soft beam of tarmac light sweeps across the glass."
        ),
    },
    {
        "id": "V04", "dur": 5, "refs": ["CAST_CHAR_YELAN_FULL_L2_TRENCH_3D.png", "CAST_CHAR_CHENYU_FULL_L1_CAPTAIN_3D.png"],
        "key_prompt": (
            "Medium close-up static shot inside the cool-white airport glass corridor, shot on 85mm lens. In the "
            "foreground right, the young woman (exact face, low ponytail, pale slate-blue trench coat over dark "
            "navy uniform from reference 1) holds up one hand in a brave restrained farewell wave, keeping a "
            "gentle smile while her glass reflection shows quiet loneliness. In the dim recessed boarding tunnel "
            "behind her on the left, the tall back silhouette of the pilot in dark charcoal overcoat (reference 2) "
            "walks away pulling his flight suitcase."
        ),
        "vid_prompt": (
            "85mm fixed camera. As the airline captain's back disappears around the dim boarding tunnel corner, "
            "the woman's raised waving hand drops immediately to her side; her smile vanishes, she turns slightly "
            "away from the corridor and presses her knuckle gently against the corner of her reddened eye, holding back tears."
        ),
    },
    {
        "id": "V05", "dur": 10, "refs": ["CAST_CHAR_YELAN_3D.png"],
        "key_prompt": (
            "Atmospheric medium close-up inside a dark modern 360-degree airport air traffic control tower at "
            "night, shot on 85mm lens. Illuminated only by soft cool-blue console glow, the young female air "
            "traffic controller (exact face, neat low ponytail, dark navy stand-collar ATC uniform, and matte "
            "black single-ear aviation headset from reference 1; trench coat removed) gazes intensely at a sloped "
            "dark console display showing ONLY clean abstract geometric concentric blue radar rings with a single "
            "warm golden glowing dot moving toward the outer ring (STRICTLY zero letters, zero numbers, zero text). "
            "Her left thumb rests thoughtfully on the headset cord switch."
        ),
        "vid_prompt": (
            "85mm lens, ONE continuous unbroken static-to-slow-push shot (STRICTLY NO jump cuts, NO split screen, "
            "NO double exposure, single person only). The female air traffic controller remains calmly seated "
            "watching the glowing blue concentric radar ring as the single golden dot drifts smoothly while her "
            "left thumb gently rubs the headset cord switch in quiet solitude."
        ),
    },
    {
        "id": "V06", "dur": 5, "refs": ["CAST_CHAR_YELAN_FULL_L1_ATC_3D.png"],
        "key_prompt": (
            "Over-the-shoulder medium wide shot inside the dark control tower at night, shot on 35mm lens. "
            "Standing straight before the massive sloped 360-degree glass window, the young female controller "
            "(exact hairstyle, dark navy stand-collar ATC uniform, charcoal straight trousers, and single-ear "
            "headset from reference 1) gazes out into the vast ink-blue night sky where a single tiny distant "
            "airplane taillight glows like a faint star above the clouds. Her translucent reflection floats dimly "
            "in the cold glass."
        ),
        "vid_prompt": (
            "35mm lens, slow subtle pull-back widening the solitary negative space around the controller at the "
            "tall dark tower window. The tiny distant airplane taillight fades into dark night clouds; her straight "
            "shoulders subtly drop an inch as she exhales a faint wisp of mist onto the cool glass."
        ),
    },
    {
        "id": "V07", "dur": 5, "refs": ["CAST_CHAR_CHENYU_3D.png"],
        "key_prompt": (
            "Cinematic medium wide shot inside a sleek modern commercial airliner cockpit cruising at 35,000 feet "
            "at night, shot on 24mm anamorphic lens. Beyond the wide cockpit windshield stretches an endless deep "
            "midnight-blue sea of clouds beneath crisp stars. Soft muted cool-blue instrument lights glow gently "
            "with ONLY abstract geometric horizon bars (STRICTLY zero letters or readable numbers). In the left "
            "captain seat, the young male pilot (exact face and dark uniform from reference 1) rests hands calmly "
            "near the controls looking toward the distant horizon; resting in the side cup recess is the matte-black "
            "insulated tumbler with its tiny silver airplane-wing charm."
        ),
        "vid_prompt": (
            "24mm lens, slow smooth push-in inside the quiet midnight stratosphere cockpit toward the side console "
            "recess holding the matte-black tumbler with tiny silver wing charm. Outside the windshield, distant "
            "stars and cloud sea glide smoothly as the captain turns his head subtly and reaches toward the tumbler."
        ),
    },
    {
        "id": "V08", "dur": 10, "refs": ["CAST_CHAR_CHENYU_3D.png"],
        "key_prompt": (
            "Intimate close-up inside the dim cool-blue night cockpit, shot on 50mm lens. The young male airline "
            "captain (exact face, textured short black hair, crisp white collared shirt, dark navy tie, and "
            "charcoal pilot jacket from reference 1) holds the open matte-black insulated tumbler (tiny silver "
            "airplane-wing charm hanging gently from the strap) near his lips as a delicate curl of warm white "
            "tea steam rises softly through the cold cockpit air, gently catching the light across his tired "
            "eyes and softening his brow."
        ),
        "vid_prompt": (
            "50mm fixed steady camera in the dim cockpit. The captain lifts the open matte-black tumbler to his "
            "lips and takes a slow sip of hot tea; soft warm white steam curls upward past his eyelashes, his "
            "tensed brow softens noticeably as he swallows and calmly sets the tumbler back into the side recess."
        ),
    },
    {
        "id": "V09", "dur": 5, "refs": ["CAST_CHAR_CHENYU_3D.png"],
        "key_prompt": (
            "Moody cinematic side close-up inside the backseat of a car driving through a foreign city street "
            "after rain at night, shot on 50mm lens. The young male captain (exact face and dark charcoal pilot "
            "overcoat from reference 1) rests his forehead lightly against the rain-beaded side car window, "
            "looking down briefly at his silver wristwatch with jet-lag exhaustion. Blurred crimson traffic lights "
            "outside stretch into glowing red bokeh streaks across the wet glass and reflect faintly across his cheek."
        ),
        "vid_prompt": (
            "50mm lens, subtle handheld car motion. Blurred red streetlights glide smoothly past the rain-beaded "
            "window as the weary captain lowers his wrist, gently closes his eyes against the cool glass for two "
            "quiet beats in jet-lag fatigue."
        ),
    },
    {
        "id": "V10", "dur": 10, "refs": ["CAST_CHAR_CHENYU_FULL_L2_HOTEL_3D.png"],
        "key_prompt": (
            "Quiet melancholic medium shot inside an unfamiliar minimalist foreign business hotel room, shot on "
            "35mm lens. A dim warm amber bedside lamp illuminates crisp white hotel sheets while gray overcast "
            "early morning daylight filters through sheer window curtains (disorienting jet-lag day-night reversal). "
            "The young male captain (exact face and Look 2 outfit from reference 1: pilot overcoat and tie removed, "
            "wearing crisp white dress shirt with top collar button undone and rolled sleeves, black straight dress "
            "trousers) sits quietly on the edge of the bed rubbing his tired brow, staring down at his still-packed "
            "black hard-shell flight roller suitcase with its tiny silver wing charm resting beside the bed."
        ),
        "vid_prompt": (
            "35mm lens, slow horizontal pan across the quiet empty hotel room. Sitting on the bed edge in his "
            "unbuttoned white dress shirt, the captain rubs the bridge of his tired eyes, looks briefly at his "
            "unpacked black flight suitcase, then slowly stands and walks toward the window to pull the heavy "
            "curtains shut against the pale gray daylight."
        ),
    },
    {
        "id": "V11", "dur": 5, "refs": ["CAST_CHAR_YELAN_3D.png"],
        "key_prompt": (
            "Tense medium shot inside the quiet 3:00 AM airport control tower, shot on 35mm lens. Through the huge "
            "sloped tower glass behind her, massive dark indigo thunderclouds roll menacingly low over the runway "
            "as a sharp cold-white flash of distant lightning illuminates the cloud bellies. The young female "
            "controller (exact face, neat low ponytail, dark navy ATC uniform, single-ear headset from reference 1) "
            "sits by the console holding a ceramic mug of cold tea (zero steam), eyes locked intently on the "
            "approaching storm front with growing unease."
        ),
        "vid_prompt": (
            "35mm fixed camera inside the silent 3AM control tower. The controller takes a small sip of cold tea, "
            "sets the cup down, and abruptly straightens up in alert tension as a sudden bright cold-white "
            "lightning bolt flashes through the dark rolling storm clouds outside the massive glass."
        ),
    },
    {
        "id": "V12", "dur": 5, "refs": ["CAST_CHAR_CHENYU_3D.png"],
        "key_prompt": (
            "Dramatic medium close-up inside the airliner cockpit plunging through a severe night thunderstorm, "
            "shot on 28mm lens. Heavy sheets of torrential rain slam violently against the windshield as jagged "
            "white lightning tears across pitch-black storm clouds outside, casting harsh stark silver highlights "
            "over the cockpit. The young male captain (exact face and dark pilot jacket/white shirt/navy tie from "
            "reference 1) leans slightly forward with clenched jaw and fierce unwavering focus staring into the "
            "blinding rainstorm ahead."
        ),
        "vid_prompt": (
            "28mm handheld turbulence camera shaking noticeably with airflow jolts. Torrential rain slams across "
            "the cockpit windshield under flashing white lightning; the captain's shoulders jolt forward half an "
            "inch before he clenches his jaw, steadies himself, and stares fiercely through the storm seeking the runway."
        ),
    },
    {
        "id": "V13", "dur": 10, "refs": ["CAST_CHAR_CHENYU_3D.png"],
        "key_prompt": (
            "Intense close-up across the turbulent night cockpit control yoke and captain's profile, shot on 50mm "
            "lens. Flickering cool instrument lights (abstract geometric lines only, ZERO readable text or digits) "
            "illuminate the captain's tense hands firmly gripping the matte-black control yoke, a fine bead of "
            "sweat gliding down his temple (exact face from reference 1). In the lower foreground side console "
            "recess, the matte-black insulated tumbler vibrates sharply with its tiny silver airplane-wing charm "
            "swinging against the side."
        ),
        "vid_prompt": (
            "50mm tight handheld camera vibrating with severe turbulence. The captain's tensed hands make rapid "
            "precise adjustments on the control yoke as sweat beads at his temple; in the side slot, the black "
            "tumbler trembles and its tiny silver wing charm swings rapidly until he draws a deep steady breath "
            "and locks the yoke smoothly onto the final approach glide."
        ),
    },
    {
        "id": "V14", "dur": 5, "refs": ["CAST_CHAR_YELAN_FULL_L1_ATC_3D.png"],
        "key_prompt": (
            "Urgent medium shot inside the storm-battered control tower at night, shot on 35mm lens. Heavy rain "
            "lashes violently across the exterior 360-degree glass, nearly swallowing the distant runway lights in "
            "storm mist. The young female controller (exact face, low ponytail, dark navy ATC uniform, charcoal "
            "trousers, and single-ear headset from reference 1) has pushed back her chair and leans urgently over "
            "the console, right hand hovering half an inch above an abstract geometric radar screen where a single "
            "warm golden dot trembles at the edge of swirling crimson storm echoes (ZERO letters or numbers)."
        ),
        "vid_prompt": (
            "35mm lens, brisk dolly push-in as heavy rain sheets down the tower glass. The female controller leans "
            "urgently over the console, her hovering fingers trembling slightly above the glowing golden radar dot "
            "jittering at the edge of red storm echoes."
        ),
    },
    {
        "id": "V15", "dur": 5, "refs": [],
        "key_prompt": (
            "Extreme macro close-up shot focusing strictly on a young woman's slender left hand and dark navy "
            "long-sleeve aviation uniform jacket cuff hovering over a sleek matte-black metallic aviation lighting "
            "console toggle switch inside a dark control tower, shot on 100mm macro lens. Pure dark matte console "
            "and dark blurred tower glass background ONLY (NO exposed shoulder, NO dress, NO bare skin except hand "
            "and fingers). Subtle dim red emergency glow reflects along the metallic bezel of the minimalist "
            "unlabelled toggle switch (STRICTLY ZERO text, ZERO printed labels, ZERO numbers). Taut dramatic stillness."
        ),
        "vid_prompt": (
            "100mm macro fixed lens, breathless calm pause. Under faint pulsing red console light, the slender "
            "hand hovers half an inch above the dark metallic toggle switch with a barely perceptible tremor, "
            "then steadies completely as her fingertips settle firmly onto the switch ready to press down."
        ),
    },
    {
        "id": "V16", "dur": 10, "refs": ["CAST_CHAR_YELAN_3D.png"],
        "key_prompt": (
            "Emotional tight close-up of the young female air traffic controller (exact face, neat low black "
            "ponytail, dark navy stand-collar ATC uniform, single-ear aviation headset from reference 1) inside "
            "the dark 360-degree control tower during the peak night rainstorm, shot on 85mm lens. Behind her "
            "shoulder, sheets of heavy rainwater cascade violently down the exterior glass like weeping tears. "
            "Subtle red warning light grazes her cheekbone. Her right hand grips a matte-black radio handset with "
            "whitened knuckles while her left hand presses down on the console switch. Her almond eyes brim with "
            "bright unshed tears, lower lip pressed firmly, chin tilted slightly up, refusing to let a single tear "
            "fall as she stares fiercely toward the runway. Solemn resolute expression, zero smile."
        ),
        "vid_prompt": (
            "85mm lens, slow steady dramatic push-in on the controller's face. Her left hand firmly throws the "
            "console switch lighting up a cool glow across her jaw; her right knuckles whiten gripping the black "
            "radio handset. Torrents of rainwater cascade down the glass right behind her like falling tears while "
            "her red-rimmed eyes glisten with unshed tears, jaw steady, never blinking away from the dark runway, zero smile."
        ),
    },
    {
        "id": "V17", "dur": 10, "refs": [],
        "key_prompt": (
            "Epic low-angle wide shot along a flooded international airport main runway during a pitch-black "
            "thunderstorm night, shot on 24mm anamorphic lens. Twin blazing rows of warm amber and brilliant white "
            "high-intensity runway guidance lights burst to full brightness stretching into the dark storm, "
            "reflecting intensely across the rain-flooded asphalt. Descending sharply out of low dark storm clouds, "
            "a large silver-white commercial passenger airliner pierces the pouring rain curtain with two dazzling "
            "white landing headlights just meters above touchdown."
        ),
        "vid_prompt": (
            "24mm anamorphic lens, steady low tracking pan along the flooded storm runway. Twin blazing landing "
            "lights slice through pouring night rain as the commercial airliner's main landing gear touches down "
            "heavily on the wet asphalt, instantly erupting a towering ten-meter backlit wall of white tire spray; "
            "wing spoilers deploy upward as the plane decelerates steadily down the bright golden runway centerline."
        ),
    },
    {
        "id": "V18", "dur": 5, "refs": ["CAST_CHAR_YELAN_3D.png"],
        "key_prompt": (
            "Quiet front close-up inside the control tower console area at the very break of pre-dawn, shot on "
            "85mm lens. Red warning lights are completely turned off; a faint cool pale-blue first light of dawn "
            "filters softly through clearing glass behind her. The young female controller (exact face, low "
            "ponytail, dark navy ATC uniform, single-ear headset from reference 1) has her eyes gently closed "
            "exhaling in deep physical relief, tense shoulders dropping down softly, fingers slowly releasing "
            "their tight grip on the matte-black radio handset."
        ),
        "vid_prompt": (
            "85mm fixed calm camera. As soft pale pre-dawn light replaces the dark night inside the tower, the "
            "exhausted controller's tense shoulders sink downward in visible relief; she keeps her eyes closed "
            "exhaling a long quiet breath as her fingers loosen one by one off the radio handset, a tiny hint of "
            "relief easing her lips."
        ),
    },
    {
        "id": "V19", "dur": 5, "refs": [],
        "key_prompt": (
            "Breathtaking wide shot across the clean airport tarmac at clear golden sunrise after rain, shot on "
            "24mm anamorphic lens. Clear post-storm sunrise sky with ZERO rain and ZERO falling drops; vast "
            "pink-gold and warm amber dawn clouds reflect crisply like mirrors across calm shallow puddles on "
            "the clean concrete apron. A silver-white commercial airliner rests peacefully at its gate while the "
            "tall 360-degree glass control tower glows softly in warm morning gold in the background."
        ),
        "vid_prompt": (
            "24mm anamorphic lens, slow serene steady wide shot (NO extra aircraft entering frame, NO airplanes "
            "flying overhead, keep ONLY the single stationary parked silver airliner at the gate). Calm pink-gold "
            "sunrise clouds drift slowly across the sky while gentle morning breeze ripples across the mirror-like "
            "puddles reflecting the parked airliner and tall control tower."
        ),
    },
    {
        "id": "V20", "dur": 5, "refs": ["CAST_CHAR_CHENYU_FULL_L1_CAPTAIN_3D.png"],
        "key_prompt": (
            "Warm golden backlit medium shot on the clear sunlit airport tarmac at dawn (ZERO rain, clean clear "
            "morning air), shot on 50mm lens. Low amber sunrise light rims the shoulders of the young male airline "
            "captain (exact face and crisp dark charcoal double-breasted pilot overcoat with pure gold horizontal "
            "stripes from reference 1) as he walks beside a parked aircraft wing pulling his matte-black flight "
            "roller suitcase (tiny silver airplane-wing charm catching morning gold) past calm sunlit puddles. He "
            "pauses and tilts his head warmly upward gazing toward the distant sunlit control tower with a soft "
            "affectionate smile."
        ),
        "vid_prompt": (
            "50mm lens, warm backlit side tracking shot on the golden sunrise tarmac. The captain walks past "
            "glowing morning puddles pulling his black flight suitcase, pauses beside the aircraft wing, and "
            "tilts his head warmly upward toward the distant control tower, a gentle relieved smile forming on his face."
        ),
    },
    {
        "id": "V21", "dur": 10, "refs": ["CAST_CHAR_YELAN_3D.png"],
        "key_prompt": (
            "Radiant golden-hour medium close-up inside the spotless 360-degree glass control tower at bright "
            "clear sunrise (ZERO rain), shot on 85mm lens. Rich warm amber morning sunlight floods through the "
            "tall clear glass, illuminating tiny floating golden dust motes and rim-lighting her hair. The young "
            "female controller (exact face, neat low black ponytail, dark navy stand-collar ATC uniform over crisp "
            "white shirt from reference 1 — aviation headset COMPLETELY REMOVED and resting nearby on the console) "
            "stands relaxed beside the sunlit glass looking warmly down toward the golden tarmac below, lifting "
            "one hand to tuck a soft stray hair strand behind her ear with a completely relaxed, bright, genuine "
            "tear-free smile."
        ),
        "vid_prompt": (
            "85mm lens, slow gentle pull-back in rich golden morning backlight. Standing headset-free by the "
            "sun-drenched tower glass with floating golden dust motes, the young woman gently tucks a loose strand "
            "of hair behind her ear while gazing warmly down toward the tarmac, her genuine bright tear-free smile "
            "deepening naturally in the warm sunrise."
        ),
    },
    {
        "id": "V22", "dur": 5, "refs": [],
        "key_prompt": (
            "Sweeping aerial wide farewell shot above the sunlit international airport at golden sunrise (clear "
            "bright sky, ZERO rain), shot on 24mm anamorphic lens. The golden morning sun rises above the distant "
            "runway horizon, bathing the solitary glass control tower, glistening wet tarmac, and long sweeping "
            "runways in warm amber light. On a parallel runway in the distance, another sleek silver-white "
            "commercial jet lifts gracefully nose-up into the clear bright sunrise sky."
        ),
        "vid_prompt": (
            "24mm aerial wide lens, slow majestic ascending pull-back over the golden morning airport and sunlit "
            "control tower as a distant silver commercial airliner climbs smoothly into the clear warm sunrise sky."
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


def gen_keyframe(
    shot: dict[str, Any],
    base_url: str,
    api_key: str,
    model: str,
    quality: str,
    min_interval: float,
    retries: int,
    overwrite: bool,
) -> dict[str, Any]:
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
                print(f"  [WARN] KF {shot['id']} HTTP {resp.status_code} (try {attempt}), retry in {wait_s}s...", flush=True)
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
            print(f"  [OK]   KF {shot['id']} ({im.size[0]}x{im.size[1]}, {len(raw)//1024} KB, {dt}s, refs={len(ref_paths)})", flush=True)
            return {"id": shot["id"], "status": "OK", "cached": False, "size": f"{im.size[0]}x{im.size[1]}", "elapsed_s": dt}
        except Exception as exc:
            last_err = str(exc)
            if attempt <= retries:
                time.sleep(6 * attempt)
            else:
                break
    dt = round(time.time() - t0, 1)
    print(f"  [FAIL] KF {shot['id']} ({dt}s): {last_err}", flush=True)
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


# ---- Local A800 GPU MiniMax H3 FL2VA I2V via ComfyUI ----
def duration_to_frames(duration: float) -> int:
    raw = max(5, round(duration * 24))
    return raw + (5 - (raw % 17)) % 17


def upload_image_to_comfy(img_path: Path) -> str:
    with img_path.open("rb") as f:
        resp = requests.post(
            f"{COMFY_BASE_URL}/upload/image",
            files={"image": (f"airport_{img_path.name}", f, "image/png")},
            data={"overwrite": "true"},
            timeout=30,
        )
    resp.raise_for_status()
    return resp.json()["name"]


def build_i2v_workflow(
    uploaded_img: str,
    prompt: str,
    width: int,
    height: int,
    frames: int,
    seed: int,
    filename_prefix: str,
    steps: int = 4,
) -> dict[str, Any]:
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": DEFAULT_UNET, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": DEFAULT_CLIP, "type": "minimax", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_VIDEO_VAE}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": DEFAULT_AUDIO_VAE}},
        "5": {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {"model": ["1", 0], "lora_name": DEFAULT_TURBO_LORA, "strength_model": 1.0},
        },
        "16": {"class_type": "LoadImage", "inputs": {"image": uploaded_img}},
        "6": {
            "class_type": "MiniMaxH3ImageToVideo",
            "inputs": {
                "clip": ["2", 0],
                "vae": ["3", 0],
                "prompt": prompt,
                "width": width,
                "height": height,
                "length": frames,
                "first_frame": ["16", 0],
            },
        },
        "7": {"class_type": "BasicGuider", "inputs": {"model": ["5", 0], "conditioning": ["6", 0]}},
        "8": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "res_multistep"}},
        "9": {"class_type": "BasicScheduler", "inputs": {"model": ["5", 0], "scheduler": "simple", "steps": steps, "denoise": 1.0}},
        "10": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "11": {
            "class_type": "SamplerCustomAdvanced",
            "inputs": {"noise": ["10", 0], "guider": ["7", 0], "sampler": ["8", 0], "sigmas": ["9", 0], "latent_image": ["6", 1]},
        },
        "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["3", 0]}},
        "13": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["11", 0], "vae": ["4", 0]}},
        "14": {
            "class_type": "CreateVideo",
            "inputs": {
                "images": ["12", 0],
                "audio": ["13", 0],
                "fps": 24.0,
                "bit_depth": 8,
                "color_space": "sRGB",
                "chroma_subsampling": "auto",
                "codec": "none",
            },
        },
        "15": {
            "class_type": "SaveVideo",
            "inputs": {"video": ["14", 0], "filename_prefix": filename_prefix, "format": "mp4", "codec": "h264"},
        },
    }


def gen_video_comfy(shot: dict[str, Any], width: int, height: int, overwrite: bool, cap_dur: float | None = None) -> dict[str, Any]:
    CLIP_DIR.mkdir(parents=True, exist_ok=True)
    out_mp4 = CLIP_DIR / f"{shot['id']}.mp4"
    if out_mp4.exists() and not overwrite and out_mp4.stat().st_size > 50000:
        return {"id": shot["id"], "status": "OK", "cached": True, "size_kb": out_mp4.stat().st_size // 1024, "elapsed_s": 0.0}

    kf_path = KEY_DIR / f"{shot['id']}.png"
    if not kf_path.exists():
        raise FileNotFoundError(f"Missing keyframe {kf_path}")

    dur = min(float(shot["dur"]), cap_dur) if cap_dur else float(shot["dur"])
    frames = duration_to_frames(dur)
    uploaded = upload_image_to_comfy(kf_path)
    seed = random.randint(1, 2**53 - 1)
    prefix = f"airport_{shot['id']}_{uuid.uuid4().hex[:6]}"
    full_prompt = f"{shot['vid_prompt']}{I2V_SILENT_SUFFIX}"

    t0 = time.time()
    wf = build_i2v_workflow(uploaded, full_prompt, width, height, frames, seed, prefix)
    q = requests.post(f"{COMFY_BASE_URL}/prompt", json={"prompt": wf, "client_id": f"mv-{shot['id']}"}, timeout=30)
    q.raise_for_status()
    pid = q.json()["prompt_id"]
    print(f"  [GPU]  Queued {shot['id']} ({width}x{height}, {frames}f/{dur:.0f}s, pid={pid[:8]})...", flush=True)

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
    print(f"  [OK]   VID {shot['id']} -> clips/{out_mp4.name} ({width}x{height}, {frames}f, {kb} KB, {dt}s)", flush=True)
    return {"id": shot["id"], "status": "OK", "cached": False, "frames": frames, "size_kb": kb, "elapsed_s": dt, "seed": seed}


def main() -> int:
    load_dotenv(STUDIO_ROOT / ".env")
    p = argparse.ArgumentParser()
    p.add_argument("--phase", choices=["keyframes", "videos"], required=True)
    p.add_argument("--ids", default="", help="Comma-separated shot IDs e.g. V01,V02")
    p.add_argument("--concurrency", type=int, default=4)
    p.add_argument("--min-interval", type=float, default=6.5)
    p.add_argument("--quality", default="medium", choices=["low", "medium", "high"])
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--width", type=int, default=1024)
    p.add_argument("--height", type=int, default=576)
    p.add_argument("--cap-dur", type=float, default=None, help="Optional max duration per shot in seconds")
    p.add_argument("--overwrite", action="store_true")
    args = p.parse_args()

    wanted = {x.strip().upper() for x in args.ids.split(",") if x.strip()} if args.ids else None
    targets = [s for s in SHOTS if wanted is None or s["id"] in wanted]

    t0 = time.time()
    if args.phase == "keyframes":
        api_key = os.environ["GPT_IMAGE_API_KEY"]
        base_url = os.environ.get("GPT_IMAGE_BASE_URL", "https://mengmaai.pro/v1")
        model = os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2.6-sunburst")
        print(f"=== Song #1 《不流泪的机场》 Keyframes ({len(targets)} shots | concurrency={args.concurrency} | q={args.quality}) ===", flush=True)
        res_list = []
        with ThreadPoolExecutor(max_workers=min(args.concurrency, len(targets))) as pool:
            futs = [pool.submit(gen_keyframe, s, base_url, api_key, model, args.quality, args.min_interval, args.retries, args.overwrite) for s in targets]
            for fut in as_completed(futs):
                res_list.append(fut.result())
        sheet = build_kf_contact_sheet()
        ok = sum(1 for r in res_list if r["status"] == "OK")
        print(f"=== Keyframes Done in {time.time()-t0:.1f}s | OK={ok}/{len(targets)} | Sheet={sheet} ===", flush=True)
        return 0 if ok == len(targets) else 1

    # Videos run sequentially on single A800 GPU (ComfyUI executes 1 heavy MiniMax H3 job at a time)
    print(f"=== Song #1 《不流泪的机场》 Local A800 MiniMax H3 I2V ({len(targets)} clips | {args.width}x{args.height}) ===", flush=True)
    ok = 0
    for s in targets:
        try:
            r = gen_video_comfy(s, args.width, args.height, args.overwrite, args.cap_dur)
            if r["status"] == "OK":
                ok += 1
        except Exception as exc:
            print(f"  [WARN] VID {s['id']} failed at {args.width}x{args.height}: {str(exc)[:180]} — retrying at 832x480...", flush=True)
            try:
                r = gen_video_comfy(s, 832, 480, True, args.cap_dur)
                if r["status"] == "OK":
                    ok += 1
            except Exception as exc2:
                print(f"  [FAIL] VID {s['id']}: {exc2}", flush=True)
    print(f"=== Videos Done in {time.time()-t0:.1f}s | OK={ok}/{len(targets)} ===", flush=True)
    return 0 if ok == len(targets) else 1


if __name__ == "__main__":
    raise SystemExit(main())
