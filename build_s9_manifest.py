#!/usr/bin/env python3
"""Generate Song #9 《第一次》 complete 75-shot (4:23.39 / 263.39s) 3D Dynamic AI-Manju manifest + listening-verified lyrics."""
import json
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "第一次"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Exact audio-verified lyrics directly transcribed from song_master.mp3 probes (s9_000..s9_345, +-0.1s)
VERIFIED_LYRICS = [
    [8.8, 12.1, "当你看着我"],
    [12.1, 16.5, "我没有开口已被你猜透"],
    [18.8, 21.6, "还是没把握"],
    [21.6, 26.2, "还是没有符合你的要求"],
    [28.0, 31.3, "是我自己想得太多"],
    [31.3, 35.6, "还是你也在闪躲"],
    [36.8, 40.3, "如果真的选择是我"],
    [40.3, 44.3, "我鼓起勇气去接受"],
    [44.5, 51.2, "不知不觉让视线开始闪烁"],
    [53.2, 57.8, "喔 第一次我说爱你的时候"],
    [57.8, 62.1, "呼吸难过 心不停地颤抖"],
    [62.2, 66.8, "喔 第一次我牵起你的双手"],
    [66.8, 71.4, "失去方向 不知该往哪儿走"],
    [71.6, 76.2, "那是一起相爱的理由"],
    [76.2, 80.5, "那是一起厮守"],
    [80.8, 85.4, "喔 第一次吻你深深的酒窝"],
    [85.4, 89.8, "想要清醒却冲昏了头"],
    [90.0, 94.6, "喔 第一次你躺在我的胸口"],
    [94.6, 99.3, "二十四小时没有分开过"],
    [99.5, 106.5, "那是第一次知道天长地久"],
    [118.8, 122.4, "是我自己想得太多"],
    [122.4, 126.8, "还是你也在闪躲"],
    [127.8, 131.6, "如果真的选择是我"],
    [131.6, 135.4, "我鼓起勇气去接受"],
    [135.6, 143.0, "不知不觉让视线开始闪烁"],
    [144.4, 149.2, "喔 第一次我说爱你的时候"],
    [149.2, 153.6, "呼吸难过 心不停地颤抖"],
    [153.8, 158.4, "喔 第一次我牵起你的双手"],
    [158.4, 163.0, "失去方向 不知该往哪儿走"],
    [163.2, 167.4, "那是一起相爱的理由"],
    [167.4, 171.8, "对我"],
    [173.4, 177.2, "感觉你属于我"],
    [177.2, 181.2, "感觉你的眼眸"],
    [181.5, 189.2, "第一次就决定绝不会错"],
    [190.4, 195.2, "喔 第一次我说爱你的时候"],
    [195.2, 199.6, "呼吸难过 心不停地颤抖"],
    [199.8, 204.4, "喔 第一次我牵起你的双手"],
    [204.4, 209.0, "失去方向 不知该往哪儿走"],
    [209.2, 213.6, "那是一起相爱的理由"],
    [213.6, 217.8, "那是一起厮守"],
    [218.0, 222.6, "喔 第一次吻你深深的酒窝"],
    [222.6, 227.2, "想要清醒却冲昏了头"],
    [227.4, 232.0, "喔 第一次你躺在我的胸口"],
    [232.0, 236.8, "二十四小时没有分开过"],
    [237.2, 246.5, "那是第一次知道天长地久"],
]
(WORK / "verified_full_lyrics.json").write_text(json.dumps(VERIFIED_LYRICS, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Youthful Campus-Summer 3D CG Donghua Lead Character Specs (ZERO resemblance to Songs 1-8!)
CHARACTERS = [
    {
        "id": "CHAR_SONGCHE_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_SONGCHE_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male college-youth model sheet (STRICTLY ZERO text labels, ZERO letters) on a sunny bright summer sky-cream backdrop "
            "showing ONE distinct 21-year-old East Asian 3D stylized donghua male college junior (Song Che). "
            "Layout: Left half large 3/4 chest-up portrait with bright clean bashful earnest smile and faint rosy blush at his ear tips; Right half three expression renders (top-right flustered shy blush avoiding gaze, middle-right brave nervous heart-pounding look, bottom-right adoring sunlit tender smile). "
            "Distinctive fresh young collegiate appearance (YOUNGER & softer than mature pilots/designers): bright clear fair youthful skin, soft neat airy short natural jet-black collegiate hair with light brow-skimming bangs, sparkling shy dark eyes, faint rosy ear-tip blush. "
            "Wearing an unbuttoned relaxed pale sky-blue cotton button-up shirt with neatly rolled sleeves over a crisp plain white crewneck T-shirt."
        ),
    },
    {
        "id": "CHAR_SONGCHE_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_SONGCHE_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 21-year-old male college student from reference 1 (fresh youthful boyish face, airy neat short black collegiate hair, bright shy earnest eyes, faint rosy blush at ear tips) "
            "against a crisp sunny cream-blue studio backdrop. Wearing his unbuttoned relaxed pale sky-blue cotton button-up shirt with rolled sleeves over a crisp plain white crewneck T-shirt, loose off-white straight cotton chino trousers, clean white low-top canvas sneakers, "
            "holding an unbranded embossed clear glass bottle of sparkling orange soda (zero paper label or text). Youthful 7.5-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
    {
        "id": "CHAR_LITONG_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_LITONG_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua female college-youth model sheet (STRICTLY ZERO text labels, ZERO letters) on a luminous bright sunny summer pastel-peach backdrop "
            "showing ONE distinct 20-year-old East Asian 3D stylized donghua female college sophomore (Li Tong). "
            "Layout: Left half large 3/4 chest-up portrait showing a radiant sweet gentle smile that CLEARLY reveals her distinctive DEEP CHARMING DIMPLES on BOTH cheeks; Right half three expression renders (top-right teasing playful dimpled smirk peeking sideways, middle-right glowing blushing surprise with deep dimples, bottom-right sleepy sweet sunrise smile showing dimples). "
            "Distinctive unmistakable sunny college girl silhouette (100% DIFFERENT from every other female lead): lively luminous petite oval face, sparkling crescent smiling eyes, bouncy high chestnut-brown ponytail tied with a bright plain BUTTER-YELLOW fabric ribbon, unmistakable DEEP CHARMING DIMPLES on both cheeks. "
            "Wearing a breezy cream-white cotton sundress with delicate pale-yellow floral sprigs layered under a lightweight short white knit cardigan."
        ),
    },
    {
        "id": "CHAR_LITONG_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_LITONG_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 20-year-old female college student from reference 1 (bouncy high chestnut-brown ponytail tied with a bright butter-yellow fabric ribbon, sparkling smiling eyes, unmistakable deep charming dimples on both cheeks) "
            "against a crisp bright sunny cream studio backdrop. Wearing her breezy cream-white cotton midi dress with subtle pale-yellow floral pattern under a lightweight short white knit cardigan, small woven straw crossbody bag, clean white canvas sneakers. "
            "Lively 7.3-head youthful 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
]

SC = "CHAR_SONGCHE_PORTRAIT.png"
SCF = "CHAR_SONGCHE_FULLBODY.png"
LT = "CHAR_LITONG_PORTRAIT.png"
LTF = "CHAR_LITONG_FULLBODY.png"

D_SC_BLUE = "exact 21-year-old 3D CG donghua male college student Song Che from references (fresh youthful boyish face, airy neat short black collegiate hair, bright shy earnest eyes, faint rosy ear-tip blush, unbuttoned relaxed pale sky-blue cotton button-up shirt with rolled sleeves over crisp plain white T-shirt, loose off-white chino trousers, ZERO 2D outlines)"
D_SC_WHITE = "exact 21-year-old 3D CG donghua male college student Song Che from references (fresh youthful face, airy neat short black hair, warm adoring eyes, sky-blue shirt removed wearing ONLY crisp plain white crewneck T-shirt and loose off-white chino trousers, ZERO 2D outlines)"
D_LT_DRESS = "exact 20-year-old 3D CG donghua female college student Li Tong from references (bouncy high chestnut-brown ponytail tied with a plain bright butter-yellow fabric ribbon, sparkling eyes, distinctive deep charming dimples on both cheeks when smiling, breezy cream-white floral cotton midi dress under lightweight short white knit cardigan, small straw crossbody bag, ZERO 2D outlines)"
D_LT_SHIRT = "exact 20-year-old 3D CG donghua female college student Li Tong from references (bouncy high chestnut-brown ponytail with butter-yellow ribbon, sweet dimpled cheeks, wearing Song Che's oversized pale sky-blue cotton button-up shirt draped warmly over her cream floral dress and white cardigan, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp):
    return {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}

# 75 shots | 5 dissolves (5*0.45 = 2.25s) | raw sum = 265.60s -> net = 263.35s (exact match to 263.39s!)
SHOTS = [
    # === ACT 1 (17:30 GOLDEN SUMMER SUNSET SLOPE): ORANGE SODA & ELECTRIC FINGERTIP BRUSH (0:00 - 0:53, 15 shots) ===
    shot("F01", 3.6, "cut", False, [],
         "16:9 widescreen vivid sunny 17:30 golden-orange summer sunset macro shot beside a clean retro coastal street vending machine (zero text or logos, zero rain). Sunlight blazes warmly through two chilled unbranded embossed clear glass bottles of bright sparkling orange soda beaded with crisp cold condensation droplets as lively golden bubbles fizz steadily upward inside!",
         "3D cinema sparkling-orange-soda establishing shot from <Picture 1>.\n[0s-1.8s] Hundreds of sparkling golden soda bubbles fizz briskly upward inside the two chilled embossed clear glass orange soda bottles while bright sunset rays glitter through cool water droplets.\n[1.8s-3.7s] Camera glides gently back as Song Che's hand lifts one chilled glowing bottle neatly into warm sunlit air."),

    shot("F02", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen radiant 17:30 golden summer sunset 3D CG donghua medium two-shot at the breezy tree-shaded coastal hillside corner. Ears flushed faintly pink with shyness, {D_SC_BLUE} awkwardly holds out a chilled sparkling glass bottle of orange soda; {D_LT_DRESS} beams joyfully showing her deep charming cheek dimples as she reaches out gladly to accept it.",
         "3D stylized donghua handing-soda shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.6s] Golden summer sunbeams dance through swaying green tree leaves as Song Che nervously extends the chilled glass orange soda bottle with faintly blushing ears.\n[1.6s-3.7s] Li Tong catches the bottle happily, her sparkling eyes curving into crescents with unmistakable deep dimples blooming on both cheeks."),

    shot("F03", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen sunny 17:30 dappled-shade 3D CG donghua side-tracking medium shot walking down a sunlit Japanese-inspired seaside downhill road overlooking glittering orange ocean (zero rain). Walking slightly stiffly holding his orange soda straight ahead, {D_SC_BLUE} tries hard not to stare while playful {D_LT_DRESS} leans her head mischievously sideways peeking straight at his pink ears with teasing cheek dimples.",
         "3D stylized donghua slope-stroll shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Dappled golden leaf shadows skip cheerfully across their summer clothes and white sneakers as they stroll down the sunlit seaside slope.\n[1.8s-3.7s] Li Tong tilts her ponytail playfully sideways sneaking a teasing dimpled grin at Song Che's flushing ears while warm breeze flutters her butter-yellow ribbon."),

    shot("F04", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen warm golden sunset 3D CG donghua close-up of {D_SC_BLUE} walking down the dappled sunlit slope: his bright eyes dart shyly sideways for half a second before snapping quickly straight ahead, faint rosy blush blooming unmistakably across his ear tips!",
         "3D stylized donghua shy-blush close-up of 3D Song Che from <Picture 1>.\n[0s-1.7s] Dappled sunlight shifts across Song Che's clean youthful face and pale sky-blue shirt collar as he sneaks a quick bashful side glance.\n[1.7s-3.7s] Caught immediately, his eyes snap shyly forward while a warm rosy blush deepens along his ear tips."),

    shot("F05", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen warm golden sunset 3D CG donghua close-up of {D_LT_DRESS} hugging her sparkling orange soda bottle as breezy seaside sunlight catches her high ponytail and bright butter-yellow ribbon—giggling silently behind her bottle with unmistakable deep charming dimples on both cheeks!",
         "3D stylized donghua playful-dimples close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm sunset breeze lifts Li Tong's bouncy chestnut ponytail and butter-yellow ribbon while dappled tree light dances across her sunny face.\n[1.8s-3.7s] Seeing right through his shyness, she suppresses a bright teasing closed-lips smile showing deep adorable dimples on both cheeks."),

    shot("F06", 3.6, "cut", False, [],
         "16:9 widescreen radiant golden sunset tracking close-up between Song Che's pale sky-blue cuff and Li Tong's fluttering floral dress hem as they walk closely down the sunlit slope: their two freely swinging hands drift closer and closer until the back of his left hand accidentally brushes lightly against her warm right pinky—instantly BOTH hands jolt swiftly apart as if shocked by sweet static electricity!",
         "3D cinema electric-finger-brush shot from <Picture 1>.\n[0s-1.5s] Swinging gently through golden backlit summer air beside fluttering floral cotton, Song Che's and Li Tong's fingertips graze unexpectedly for one electrifying split second.\n[1.5s-3.7s] Instantly both hands snap shyly apart and tuck hurriedly back against their own sides in flustered teenage heartbeat panic!"),

    shot("F07", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen glowing golden sunset 3D CG donghua medium two-shot right after their hands brushed: cheeks both flushed rosy in golden light, {D_SC_BLUE} stares urgently straight out left at empty trees while {D_LT_DRESS} whips her face eagerly right pretending intensely to admire the sunset clouds—both hearts visibly racing!",
         "3D stylized donghua simultaneous-shy-aversion of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Flustered right after their hands bumped, Song Che looks hastily left while Li Tong glances briskly right in adorable mirrored teenage awkwardness.\n[1.7s-3.7s] Warm summer breeze ripples her cream floral skirt and his open pale sky-blue shirt as golden sunbeams gleam between them."),

    shot("F08", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen peach-violet 19:00 twilight 3D CG donghua medium close-up at the scenic overlook at the bottom of the slope. {D_LT_DRESS} pauses delightedly pointing down toward the valley below where a dreamy retro seaside amusement park suddenly twinkles alive with warm gold lights!",
         "3D stylized donghua carnival-reveal reaction of 3D Li Tong from <Picture 1>.\n[0s-1.6s] Pastel peach-and-lavender dusk breeze lifts Li Tong's butter-yellow ribbon as she points excitedly downhill.\n[1.6s-3.7s] Turning brightly back toward Song Che with sparkling starry eyes and deep dimples, she silently invites him onward."),

    shot("F09", 3.5, "cut", False, [],
         "16:9 widescreen dreamy twilight-to-dusk wide vista looking down from the seaside hill over a glowing retro seaside amusement park (strictly zero readable neon text signs): warm golden string lights, a dazzling ornate lit carousel, and a towering luminous Ferris wheel suddenly spark brilliantly alive against pastel pink-and-violet evening sky!",
         "3D cinema carnival-lights-ignition wide shot from <Picture 1>.\n[0s-1.6s] Against glowing lavender-pink summer twilight sky, waves of warm golden lights blink magically alive across the ornate vintage carousel and soaring seaside Ferris wheel.\n[1.6s-3.7s] Shimmering carnival reflections dance softly across the dark evening bay beyond."),

    shot("F10", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen dreamy pastel dusk 3D CG donghua rear-to-side medium wide shot on the hillside overlook. Turning from the glowing amusement park below, {D_SC_BLUE} meets {D_LT_DRESS}'s sparkling eager glance—his shy flickering eyes suddenly steadying with growing brave determination.",
         "3D stylized donghua locked-eyes-at-dusk shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm twilight wind flutters Song Che's pale sky-blue shirt and Li Tong's cream dress as both look steadily at each other above the sparkling park lights.\n[1.8s-3.7s] Both break into shy warm smiles and hurry happily downhill toward the glowing carnival gates."),

    shot("F11", 3.6, "dissolve", False, [],
         "16:9 widescreen magical 20:00 warm carnival-night establishing shot right in front of a glowing ornate vintage carousel spinning smoothly in dreamy warm golden and soft pastel lavender bokeh (zero readable carnival signs, dry warm summer night).",
         "3D cinema magical-carousel-night establishing shot from <Picture 1>.\n[0s-1.8s] The luminous vintage carousel revolves gracefully, filling the entire summer evening air with spinning warm gold and soft lavender circular light bokeh.\n[1.8s-3.7s] Festive summer breeze carries tiny glowing light sparkles across the cobblestone plaza."),

    shot("F12", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen luminous 20:00 carousel-bokeh 3D CG donghua close-up stopping two steps before Li Tong. Bathed in glowing warm gold and soft lavender carousel light, {D_SC_BLUE} draws a deep visibly nervous breath, ears blushing bright pink as his fingers tighten briefly on the hem of his sky-blue shirt gathering every bit of courage!",
         "3D stylized donghua gathering-courage close-up of 3D Song Che from <Picture 1>.\n[0s-1.6s] Dreamy warm gold carousel lights revolve continuously in glowing bokeh behind Song Che as his chest rises in a deep trembling breath.\n[1.6s-3.7s] Unclenching his sky-blue shirt hem, his shy dark eyes lock earnestly forward and he takes one brave decisive step closer."),

    shot("F13", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen dreamy 20:00 carousel-bokeh 3D CG donghua close-up facing him. Sensing his earnest nervous resolve beneath the spinning warm golden lights, {D_LT_DRESS} blinks softly in sweet fluttering anticipation, rosy color rising gently across her cheeks.",
         "3D stylized donghua fluttering-anticipation close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm golden carousel lights revolve smoothly across dreamy bokeh behind Li Tong as summer night breeze sways her high ponytail and butter-yellow ribbon.\n[1.8s-3.7s] Holding her sparkling eyes softly on Song Che, she waits with gentle shy expectation."),

    shot("F14", 3.6, "cut", False, [],
         "16:9 widescreen dreamy 20:00 warm-gold carousel-bokeh macro close-up (THE ONE & ONLY FIRST HAND-HOLDING!): against spinning warm golden lights, Song Che's slightly trembling right pinky reaches tentatively across and gently hooks Li Tong's warm hanging pinky finger—she pauses half a heartbeat without pulling back, opens her palm warmly to welcome his, and he firmly wraps his whole warm hand around hers lacing all ten fingers tightly together!",
         "3D cinema first-holding-hands macro miracle from <Picture 1>.\n[0s-1.3s] Song Che's trembling pinky finger cautiously hooks Li Tong's finger amidst spinning golden carousel bokeh.\n[1.3s-2.5s] Instead of retreating, Li Tong's warm palm unfolds smoothly to meet his.\n[2.5s-3.7s] Song Che's hand closes warmly and firmly around hers, lacing their fingers tightly together for the very first time!"),

    shot("F15", 3.6, "cut", True, [SC, LT],
         f"16:9 widescreen radiant 20:00 carousel-bokeh 3D CG donghua medium close-up tilting smoothly up from their newly tightly laced hands to both beaming faces! {D_SC_BLUE}'s ears glow bright pink with ecstatic disbelief while {D_LT_DRESS} breaks into an incandescent shy smile displaying her deep charming dimples on both cheeks!",
         "3D stylized donghua first-handhold-joy shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Warm golden carousel bokeh spins joyfully behind them as Song Che and Li Tong glance down at their tightly laced hands, then straight back up into each other's glowing eyes.\n[1.7s-3.7s] Bursting simultaneously into pure ecstatic closed-lips smiles, Song Che tugs her hand playfully into a run!"),

    # === ACT 2 (20:00 CARNIVAL NIGHT): HAND-IN-HAND SPRINT, ORANGE SODA TOAST & BOARDING FERRIS WHEEL (0:53 - 1:58, 19 shots) ===
    shot("F16", 3.6, "cut", True, [SC, LT],
         f"16:9 widescreen exhilarating 20:00 carnival string-light arcade 3D CG donghua front-tracking medium shot! Hands tightly interlaced swinging freely between them, {D_SC_BLUE} and {D_LT_DRESS} run joyfully laughing like carefree kids beneath glowing crisscross canopies of warm gold carnival fairy bulbs, her cream floral skirt and butter-yellow ponytail ribbon flying dynamically in the warm summer breeze!",
         "3D stylized donghua joyous carnival-run of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm golden string lights and pastel balloon bokeh streak swiftly overhead as Song Che pulls Li Tong happily forward hand-in-hand through the lively summer carnival walkway.\n[1.8s-3.7s] Li Tong's bouncy ponytail, butter-yellow ribbon, and floral midi dress flutter dynamically while both share pure breathless joy."),

    shot("F17", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen dynamic 20:00 carnival-bokeh 3D CG donghua close-up tracking backwards in front of running {D_LT_DRESS}: warm golden lights streaking past her flying ponytail and butter-yellow ribbon, eyes sparkling with wild young happiness and unmistakable deep dimples glowing on both rosy cheeks!",
         "3D stylized donghua carefree-joy close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm golden carnival bulbs streak joyfully past behind Li Tong as her ponytail bounces vividly and summer breeze lifts her hair.\n[1.8s-3.7s] Radiant deep dimples shine warmly across both flushed cheeks as she runs hand-in-hand without a care in the world."),

    shot("F18", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen dynamic 20:00 carnival-bokeh 3D CG donghua close-up of running {D_SC_BLUE} glancing back over his pale sky-blue shoulder at Li Tong: pure bright unguarded happiness lights his youthful eyes as golden lights dance across his neat black hair.",
         "3D stylized donghua carefree-joy close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Golden fairground lights flash joyfully past Song Che's breezy open sky-blue shirt as he runs ahead glancing tenderly back at Li Tong.\n[1.8s-3.7s] Every trace of shy nervousness has transformed into radiant beaming youthfulness."),

    shot("F19", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen glowing 20:00 carnival lakeside railing 3D CG donghua medium shot slowing to a happy breathless stop beneath warm lantern strings with the giant lit Ferris wheel revolving slowly across the dark sky behind them. Catching their breath happily, {D_SC_BLUE} and {D_LT_DRESS} raise their half-full unbranded glass bottles of sparkling orange soda and clink them cheerfully together!",
         "3D stylized donghua orange-soda-toast shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Beneath glowing summer carnival bulbs with the giant illuminated Ferris wheel turning smoothly in the starry sky behind, Song Che and Li Tong clink their glowing glass orange soda bottles crisply together.\n[1.7s-3.7s] Sparkling orange bubbles fizz brightly inside both clear bottles as both smile warmly."),

    shot("F20", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen glowing 20:00 carnival night 3D CG donghua medium close-up by the railing. Setting her soda bottle lightly down, {D_LT_DRESS} points excitedly upward toward the soaring glittering Ferris wheel revolving gently against deep starry indigo sky.",
         "3D stylized donghua pointing-at-Ferris-wheel shot of 3D Li Tong from <Picture 1>.\n[0s-1.7s] Li Tong lifts her finger excitedly skyward toward the glowing rotating Ferris wheel while warm evening breeze sways her yellow ribbon.\n[1.7s-3.7s] She tugs Song Che's hand eagerly toward the boarding platform with bright twinkling dimpled joy."),

    shot("F21", 3.6, "dissolve", False, [],
         "16:9 widescreen breathtaking 22:30 crystal-clear starry summer night wide shot looking up at the giant illuminated Ferris wheel lifting serene 360-degree transparent glass cabins high above a glittering deep-blue seaside city skyline sparkling like a Milky Way below (zero rain, zero text).",
         "3D cinema ascending-Ferris-wheel wide shot from <Picture 1>.\n[0s-1.8s] The luminous giant Ferris wheel rotates serenely upward into the clear starry summer sky while thousands of twinkling gold-and-blue coastal city lights stretch below.\n[1.8s-3.7s] Camera glides smoothly upward toward one glowing transparent glass cabin cradling two close silhouettes."),

    shot("F22", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen intimate 22:30 high-altitude transparent glass Ferris wheel cabin 3D CG donghua medium two-shot. Sitting snugly side-by-side on the cabin bench with their hands already comfortably interlaced on their knees, {D_SC_BLUE} and {D_LT_DRESS} float quietly high above a breathtaking 360-degree sea of glittering warm-gold and cool-blue city lights.",
         "3D stylized donghua Ferris-cabin serenity of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Vast sparkling city skyline lights glide steadily downward past the crystal-clear 360-degree cabin glass as the cabin ascends silently higher.\n[1.8s-3.7s] Seated intimately shoulder-to-shoulder with laced fingers, the quiet high-altitude air grows softly electric between them."),

    shot("F23", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen intimate 22:30 glass Ferris cabin 3D CG donghua close-up of {D_SC_BLUE} softly turning his face away from the city lights to gaze tenderly at Li Tong beside him, city bokeh glinting in his earnest adoring eyes.",
         "3D stylized donghua adoring-gaze close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Soft golden and deep-blue city bokeh drifts smoothly past the clear cabin glass behind Song Che as he turns gently toward Li Tong.\n[1.8s-3.7s] Caught looking, he doesn't look away this time—holding her gaze with tender quiet devotion."),

    shot("F24", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen intimate 22:30 glass Ferris cabin 3D CG donghua close-up of {D_LT_DRESS} catching Song Che's steady adoring gaze: glowing golden-blue skyline light frames her flushed cheek as she smiles bashfully back, deep charming dimples appearing unmistakably beside her curving lips.",
         "3D stylized donghua blushing-dimple close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Distant city skyline lights rotate serenely behind the transparent cabin glass while Li Tong meets Song Che's warm gaze without hiding.\n[1.8s-3.7s] A shy soft blush blooms across her cheeks framing her unmistakable deep dimples."),

    shot("F25", 3.5, "cut", False, [],
         "16:9 widescreen breathtaking 22:30 clear starry night exterior wide shot as the illuminated transparent glass Ferris wheel cabin arrives gracefully at the VERY APEX TOP of the giant wheel overlooking the entire glowing seaside metropolis and shimmering midnight bay.",
         "3D cinema Ferris-wheel-apex shot from <Picture 1>.\n[0s-1.8s] The luminous glass cabin glides smoothly into the crowning apex of the giant wheel under crisp glittering summer stars.\n[1.8s-3.7s] It pauses momentarily at the very top of the world above dazzling golden city lights."),

    shot("F26", 3.6, "cut", True, [LT, LTF],
         f"16:9 widescreen breathtaking 22:30 apex Ferris-cabin 3D CG donghua tight close-up of {D_LT_DRESS} bathed in starry city bokeh: as the cabin pauses gently at the summit, she tilts her face up toward Song Che with sparkling starry eyes and a warm shy smile clearly spotlighting the DEEP CHARMING DIMPLE on her glowing right cheek!",
         "3D stylized donghua dimple-spotlight close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Thousands of tiny golden and sapphire city lights twinkle softly behind the clear cabin glass as Li Tong looks warmly up at Song Che.\n[1.8s-3.7s] Her sweet bashful smile deepens softly, illuminating the charming deep dimple on her warm cheek just inches away."),

    shot("F27", 3.7, "cut", True, [SC, LT],
         f"16:9 widescreen magical Peak-1 22:30 high-altitude Ferris-cabin apex 3D CG donghua intimate close-up! Completely swept away by dizzying sweet love amidst sparkling 360-degree city starlight bokeh, {D_SC_BLUE} gently cups {D_LT_DRESS}'s rosy cheek in his warm right hand, leans tenderly in, and presses a feather-light, deeply affectionate kiss directly onto her smiling right-cheek DIMPLE as her long lashes flutter blissfully closed!",
         "3D stylized donghua Peak-1 kissing-dimple shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.4s] Glittering city starlight bokeh drifts gently behind the transparent cabin glass as Song Che tenderly cradles Li Tong's blushing cheek in his warm hand.\n[1.4s-2.7s] Leaning smoothly forward, he presses a soft, feather-light, deeply reverent kiss right onto her deep cheek dimple while her eyelashes flutter sweetly closed.\n[2.7s-3.7s] Holding that breathless dizzying beat, warm rosy glow washes tenderly over both faces."),

    shot("F28", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen adorable 22:30 Ferris-cabin 3D CG donghua medium close-up right after the gentle cheek kiss as the cabin begins gliding smoothly downward: pulling back two inches, both {D_SC_BLUE} and {D_LT_DRESS} freeze wide-eyed for one heartbeat before blushing wildly bright pink and bursting into shy happy silent giggles!",
         "3D stylized donghua post-kiss-blush reaction of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.6s] Pulling gently back an inch as city lights rise smoothly past the descending cabin glass, Song Che and Li Tong stare at each other in stunned rosy disbelief.\n[1.6s-3.7s] Simultaneously both cover their glowing warm cheeks and laugh shyly—pure sweet innocent joy!"),

    shot("F29", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen sweet 22:30 descending Ferris-cabin 3D CG donghua medium close-up: hiding her rosy dimpled smile playfully, {D_LT_DRESS} bumps her forehead softly into {D_SC_BLUE}'s pale sky-blue shoulder while blushing {D_SC_BLUE} wraps his arm warmly around her shoulders grinning happily out at the sparkling stars.",
         "3D stylized donghua shoulder-nuzzle shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Glowing midnight skyline lights rise slowly past the descending transparent cabin as Li Tong nestles her forehead happily against Song Che's pale sky-blue shoulder.\n[1.8s-3.7s] Song Che holds her close with bright glowing adoring eyes."),

    shot("F30", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen radiant 22:30 carnival exit 3D CG donghua medium wide shot stepping out of the quiet closing amusement park together hand-in-hand as golden carnival lamps begin dimming gently behind them into serene midnight.",
         "3D stylized donghua leaving-carnival shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Holding hands naturally without letting go, Song Che and Li Tong walk gently out from beneath the dimming warm carnival lights toward the peaceful dark coastal boulevard.\n[1.8s-3.7s] Neither mentions going home—happy simply to keep walking together."),

    shot("F31", 3.6, "dissolve", False, [],
         "16:9 widescreen tranquil 02:00 deep-blue midnight wide shot of an empty breezy seaside starlight promenade (dry clear midnight, zero rain): calm dark indigo sea glimmers gently on the right while a long symmetrical row of warm amber vintage globe streetlamps casts glowing pools along the clean empty coastal walkway.",
         "3D cinema 2AM seaside-promenade establishing shot from <Picture 1>.\n[0s-1.8s] Gentle midnight ocean ripples glint softly under starlight beside the silent tree-lined seaside promenade lit by glowing warm amber streetlamps.\n[1.8s-3.7s] Warm sea breeze drifts lazily across the peaceful empty boardwalk."),

    shot("F32", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen serene 02:00 midnight coastal promenade 3D CG donghua medium wide shot. Refusing to let the night end, {D_SC_BLUE} and {D_LT_DRESS} stroll leisurely hand-in-hand through warm amber streetlamp pools beside the glittering dark midnight sea, swinging their joined hands happily.",
         "3D stylized donghua midnight-stroll of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Gentle midnight sea wind sways Li Tong's cream floral dress and Song Che's pale sky-blue shirt as they walk effortlessly hand-in-hand along the calm glowing seaside promenade.\n[1.8s-3.7s] Long warm shadows stretch playfully out across the clean stone pavement ahead of them."),

    shot("F33", 3.5, "cut", False, [],
         "16:9 widescreen charming 02:00 warm-streetlamp low-angle ground shot on the clean seaside boardwalk pavement: two long sharp warm shadows stretch out side-by-side from their white canvas sneakers—Li Tong's white sneakers hop playfully forward stepping right onto the head of Song Che's stretched shadow!",
         "3D cinema stepping-on-shadow playful shot from <Picture 1>.\n[0s-1.8s] Under golden midnight streetlamp glow, Li Tong's white canvas sneakers hop briskly and playfully across the pavement stepping neatly onto Song Che's long dark shadow.\n[1.8s-3.7s] Song Che's sneakers pause amused and pivot smoothly back toward her."),

    shot("F34", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen joyful 02:00 midnight streetlamp 3D CG donghua medium shot right beneath a warm amber seaside streetlamp pool. Catching his shadow with a triumphant dimpled giggle, {D_LT_DRESS} spins playfully right as {D_SC_BLUE} gently tugs her hand reeling her smoothly straight back in front of him under the golden light!",
         "3D stylized donghua streetlamp-spin shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Li Tong spins lightly on her white sneakers with flying floral skirt and fluttering yellow ponytail ribbon under the glowing midnight lamp.\n[1.7s-3.7s] Song Che gently catches both her hands and brings her smoothly to rest face-to-face beneath the warm amber light."),

    # === ACT 3 (02:00 BRIDGE "DECIDING NEVER WRONG" -> 04:30 PRE-DAWN -> 05:30 GOLDEN SUNRISE PEAK 2!): (1:58 - 3:45, 31 shots) ===
    shot("F35", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen quiet glowing 02:00 midnight streetlamp 3D CG donghua medium close-up. Standing close beneath the solitary warm amber globe lamp beside the serene midnight ocean, {D_SC_BLUE} lifts one gentle hand to brush a windblown strand of dark-brown hair softly behind {D_LT_DRESS}'s ear.",
         "3D stylized donghua midnight-tenderness shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Gentle midnight ocean breeze lifts soft stray strands across Li Tong's rosy cheek as Song Che raises his hand smoothly to tuck them gently behind her ear.\n[1.7s-3.7s] Standing intimately close beneath warm amber glow, both gaze deeply into each other's eyes."),

    shot("F36", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen serene 02:00 warm-streetlamp 3D CG donghua close-up of {D_SC_BLUE}: gone is every hint of nervous hesitation from dusk—his earnest dark eyes shine with crystal-clear, unshakeable youthful certainty.",
         "3D stylized donghua unwavering-certainty close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Warm amber lamp light illuminates Song Che's steady clear eyes while midnight sea waves shimmer faintly behind.\n[1.8s-3.7s] He smiles softly with quiet unbreakable devotion—knowing his first choice will never be wrong."),

    shot("F37", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen serene 02:00 warm-streetlamp 3D CG donghua close-up of {D_LT_DRESS} gazing deeply back into Song Che's steady eyes: sparkling devotion shines brightly beside her gentle sweet cheek dimples.",
         "3D stylized donghua unwavering-trust close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Midnight sea breeze stirs Li Tong's butter-yellow ribbon lightly under the warm golden streetlamp.\n[1.8s-3.7s] She nods softly with heartfelt happy certainty and leans briefly closer to his hand."),

    shot("F38", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen romantic 02:30 starry midnight seaside boardwalk 3D CG donghua medium wide shot: holding hands warmly, {D_SC_BLUE} and {D_LT_DRESS} turn together toward the faint indigo ocean horizon and walk calmly toward the long coastal seawall to wait for sunrise.",
         "3D stylized donghua walking-toward-dawn shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Hand-in-hand along the peaceful seaside stone walkway, Song Che and Li Tong stroll smoothly out onto the open oceanfront seawall beneath clear twinkling stars.\n[1.8s-3.7s] Gentle dark waves wash rhythmically against the sea wall beside them."),

    shot("F39", 3.5, "cut", False, [],
         "16:9 widescreen serene 04:30 pre-dawn coastal horizon wide shot overlooking calm dark indigo ocean: along the very lowest far edge of the sea, the very first delicate translucent streak of pale lavender and soft rose-pink pre-dawn light begins slowly waking across the sky!",
         "3D cinema pre-dawn-glow wide shot from <Picture 1>.\n[0s-1.8s] Calm dark blue ocean swells roll softly toward shore while the faintest delicate ribbon of pale pink-lavender dawn light glows slowly wider across the far eastern horizon.\n[1.8s-3.7s] Bright morning stars begin softly fading overhead."),

    shot("F40", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen peaceful 04:45 pale-rose pre-dawn 3D CG donghua medium shot sitting side-by-side on the broad coastal stone seawall steps facing the waking ocean. After staying up together all night, {D_LT_DRESS} stifles a tiny cute sleepy yawn and shivers lightly in the cool pre-dawn sea breeze while {D_SC_BLUE} immediately notices with tender concern.",
         "3D stylized donghua pre-dawn-chill shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Cool pre-dawn breeze ripples Li Tong's cream dress and yellow ponytail ribbon as she gives a sweet tiny yawn and hugs her arms gently against the morning chill.\n[1.7s-3.7s] Instantly attentive, Song Che smiles fondly and reaches to slip off his unbuttoned pale sky-blue cotton shirt."),

    shot("F41", 3.6, "cut", True, [SC, LT],
         f"16:9 widescreen tender 05:00 rose-lavender dawn 3D CG donghua medium shot on the stone coastal seawall (WARDROBE HANDOFF LOCK!). Now wearing ONLY his crisp plain white crewneck T-shirt, {D_SC_WHITE} lovingly drapes his oversized pale sky-blue cotton button-up shirt warmly around {D_LT_SHIRT}'s shoulders, gently folding the collar snug around her!",
         "3D stylized donghua draping-shirt-handoff shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Song Che wraps his oversized pale sky-blue cotton button-up shirt tenderly around Li Tong's shoulders and tucks the crisp blue collar neatly against the cool morning breeze.\n[1.7s-3.7s] Glowing warmly inside his oversized sky-blue shirt, Li Tong looks up at him with sleepy sweet dimpled gratitude."),

    shot("F42", 3.6, "cut", True, [SC, LT],
         f"16:9 widescreen soft 05:15 pink-peach sunrise 3D CG donghua medium close-up on the seaside stone seawall steps. Wrapped snugly inside Song Che's oversized pale sky-blue shirt, {D_LT_SHIRT} leans peacefully close against {D_SC_WHITE} (in crisp plain white T-shirt), resting her rosy dimpled cheek lovingly right against his warm chest listening to his steady heartbeat as his arm wraps safely around her!",
         "3D stylized donghua resting-on-chest shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Soft pink-peach morning clouds glow wider across the sea horizon as Li Tong snuggles warmly inside Song Che's pale sky-blue shirt and lays her cheek peacefully against his white T-shirt chest.\n[1.7s-3.7s] Song Che wraps his protective arm gently around her shoulders as her lashes flutter serenely closed."),

    shot("F43", 3.5, "cut", False, [],
         "16:9 widescreen breathtaking 05:30 summer sunrise wide horizon shot: a dazzling blazing TANGERINE-GOLD SUN breaks triumphantly straight over the calm turquoise ocean horizon, flooding the entire vast sea and sky in shimmering liquid gold and glowing pink-orange morning clouds!",
         "3D cinema summer-sunrise-eruption wide shot from <Picture 1>.\n[0s-1.8s] The luminous bright tangerine summer sun crests cleanly above the vast calm sea horizon, painting endless sparkling golden light ribbons across rolling morning waves.\n[1.8s-3.7s] Radiant pink-and-gold sunrise clouds glow brilliantly across the clear sky."),

    shot("F44", 3.7, "cut", True, [SC, LT],
         f"16:9 widescreen iconic Peak-2 05:30 blazing tangerine sunrise backlit 3D CG donghua close-up on the coastal seawall! Radiant pink-gold morning sunlight halos their hair and shoulders as {D_LT_SHIRT} (wrapped warmly in his pale sky-blue shirt) sleeps peacefully against {D_SC_WHITE}'s white T-shirt chest with a faint sweet resting dimple; {D_SC_WHITE} gazes down at her with boundless quiet devotion, gently brushing a windblown chestnut strand off her rosy cheek!",
         "3D stylized donghua Peak-2 sunrise-chest-devotion of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Blazing tangerine sunrise light glitters across ocean waves behind them as morning breeze stirs Li Tong's yellow ribbon and Song Che's crisp white T-shirt collar.\n[1.7s-3.7s] Song Che gently brushes a stray glossy hair strand off her peacefully sleeping rosy cheek, gazing down at her with timeless quiet love."),

    shot("F45", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen radiant 05:30 golden sunrise 3D CG donghua close-up of {D_SC_WHITE} looking peacefully out over the glittering orange morning sea then softly back down at Li Tong resting on his chest—his eyes bright with pure serene happiness.",
         "3D stylized donghua sunrise-devotion close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Blazing warm golden sunrise light rims Song Che's neat black hair and bright serene eyes as sea breeze ripples his white T-shirt.\n[1.8s-3.7s] A calm tender closed-lips smile settles warmly across his face knowing this twenty-four-hour miracle changed his life."),

    shot("F46", 3.5, "cut", False, [],
         "16:9 widescreen warm 05:30 golden sunrise close-up on the sunlit seaside stone ledge right beside them (CALLBACK CLOSING ALL 3 MOTIFS!): resting side-by-side on the warm sunlit stone are their tightly interlaced fingers AND right next to them stand the TWO EMPTY CLEAR EMBOSSED GLASS ORANGE SODA BOTTLES catching blazing pink-orange sunrise prisms!",
         "3D cinema 24-hour-closure macro from <Picture 1>.\n[0s-1.8s] Blazing tangerine sunrise sunbeams stream cleanly through the two empty clear embossed glass orange soda bottles beside their warmly interlaced hands on the sunlit stone ledge.\n[1.8s-3.7s] Golden water reflections shimmer softly across glass and clasped fingers alike—a complete 24-hour summer love circle."),

    shot("F47", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen radiant 05:30 golden sunrise 3D CG donghua tight close-up of {D_LT_SHIRT} nestled inside Song Che's pale sky-blue shirt: warm tangerine sunbeams touch her delicate eyelids until her long lashes flutter lightly open, sparkling golden eyes blinking awake into pure drowsy joy!",
         "3D stylized donghua waking-to-sunrise close-up of 3D Li Tong from <Picture 1>.\n[0s-1.7s] Warm golden morning rays dance across Li Tong's rosy cheeks as her long eyelashes flutter gently open against his white T-shirt.\n[1.7s-3.7s] Looking straight up into Song Che's smiling eyes bathed in golden morning light, her deep charming cheek dimples bloom wide and dazzling!"),

    shot("F48", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen glowing 05:30 golden sunrise 3D CG donghua medium close-up on the seaside seawall: waking up smiling with deep dimples wrapped inside his pale sky-blue shirt, {D_LT_SHIRT} sits softly up beside {D_SC_WHITE} and rests her head happily back onto his warm shoulder facing the blazing golden ocean.",
         "3D stylized donghua sunrise-shoulder-rest shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Morning coastal breeze flutters Li Tong's yellow ribbon and Song Che's white T-shirt as she settles her smiling face lovingly onto his shoulder.\n[1.8s-3.7s] Both gaze side-by-side toward the glittering endless summer morning sea."),

    shot("F49", 3.5, "cut", False, [],
         "16:9 widescreen luminous 05:35 golden morning ocean close-up: gentle turquoise waves roll rhythmically against the stone seawall sparkling with thousands of dancing golden sun-diamonds under fresh coastal breeze.",
         "3D cinema sparkling-morning-sea shot from <Picture 1>.\n[0s-1.8s] Radiant turquoise morning swells shimmer with dancing liquid gold sunlight as clean white seafoam curls gently along the sunny stone seawall.\n[1.8s-3.7s] Two bright white seagulls wheel effortlessly upward across pastel sunrise clouds."),

    shot("F50", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen golden sunrise memory-echo 3D CG donghua medium shot standing up stretching comfortably along the gleaming sunny seawall rail: wearing Song Che's oversized pale sky-blue shirt billowing brightly in fresh sea wind, {D_LT_SHIRT} swings her joined hand happily with {D_SC_WHITE} staring out at the bright waking ocean.",
         "3D stylized donghua sunrise-rail-stretch of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Crisp morning ocean wind billows the oversized pale sky-blue shirt around Li Tong as she and Song Che stand happily together along the sunny seawall rail.\n[1.8s-3.7s] Sparkling golden ocean rays wrap both radiant smiling faces."),

    # Wait let's check our timing & count cleanly! We currently have F01..F50 (50 shots = ~175s). Target = 263.39s -> need 75 shots total!
    # Wait: let's make sure the ACT boundaries align EXACTLY with Song #9's real audio timestamps!
    # Let's check Song #9's real verified timestamps:
    #   0:00 - 0:53.2 (53.2s -> 15 shots F01..F15): Intro + Verse 1 "当你看着我...视线开始闪烁" -> Dusk slope, orange soda, electric brush!
    #   0:53.2 - 1:46.5 (53.3s -> 15 shots F16..F30): Chorus 1 "第一次说爱你 / 牵起你的双手 / 吻你深深的酒窝 / 躺在我的胸口" -> Carnival carousel first handhold + sprint + Ferris wheel ascent!
    #   1:46.5 - 2:24.4 (38s -> 11 shots F31..F41): Interlude + Verse 2 "是我自己想得太多...视线开始闪烁" -> High Ferris wheel intimate gaze + Peak 1 Dimple Kiss!
    #   2:24.4 - 2:53.0 (28.6s -> 8 shots F42..F49): Chorus 2 "第一次说爱你 / 牵起你的双手" -> Post-kiss giggle + Midnight promenade stepping on shadows!
    #   2:53.0 - 3:10.4 (17.4s -> 5 shots F50..F54): Bridge "感觉你属于我 / 感觉你的眼眸 / 第一次就决定绝不会错" -> 2AM warm streetlamp hair-tuck & unwavering gaze!
    #   3:10.4 - 4:06.5 (56.1s -> 16 shots F55..F70): Final Climactic Chorus Peak "第一次说爱你...吻你深深的酒窝...第一次你躺在我的胸口 / 二十四小时没有分开过 / 那是第一次知道天长地久" -> 5:30 AM Seawall Shirt-Draping + Sunrise Chest Rest + Empty Soda Bottles + Waking Dimple Smile!
    #   4:06.5 - 4:23.4 (16.9s -> 5 shots F71..F75): Tender Piano Outro -> Walking hand-in-hand along golden morning seawall & grand aerial pull-back!
    # OH!! THAT TIMING LOCKS EVERY SINGLE VOCAL PEAK TO ITS EXACT VISUAL CLIMAX (e.g., "第一次你躺在我的胸口 / 二十四小时没有分开过" at 3:47 hits right during the 05:30 Golden Sunrise Chest-Rest Peak!!)!
]

# Re-assemble SHOTS in exact 75-shot vocal-synchronized order!
SHOTS = [
    # --- ACT 1: 17:30 GOLDEN SUMMER SUNSET SLOPE (0:00 - 0:53.2, 15 shots, 53.0s) ---
    shot("F01", 3.6, "cut", False, [],
         "16:9 widescreen vivid sunny 17:30 golden-orange summer sunset macro shot beside a clean retro coastal street vending machine (zero text or logos, zero rain). Sunlight blazes warmly through two chilled unbranded embossed clear glass bottles of bright sparkling orange soda beaded with crisp cold droplets as lively golden bubbles fizz steadily upward inside!",
         "3D cinema sparkling-orange-soda establishing shot from <Picture 1>.\n[0s-1.8s] Hundreds of sparkling golden soda bubbles fizz briskly upward inside the two chilled embossed clear glass orange soda bottles while bright sunset rays glitter through cool water droplets.\n[1.8s-3.7s] Camera glides gently back as Song Che's hand lifts one chilled glowing bottle neatly into warm sunlit air."),

    shot("F02", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen radiant 17:30 golden summer sunset 3D CG donghua medium two-shot at the breezy tree-shaded coastal hillside corner. Ears flushed faintly pink with shyness, {D_SC_BLUE} awkwardly holds out a chilled sparkling glass bottle of orange soda; {D_LT_DRESS} beams joyfully showing her deep charming cheek dimples as she reaches out gladly to accept it.",
         "3D stylized donghua handing-soda shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.6s] Golden summer sunbeams dance through swaying green tree leaves as Song Che nervously extends the chilled glass orange soda bottle with faintly blushing ears.\n[1.6s-3.7s] Li Tong catches the bottle happily, her sparkling eyes curving into crescents with unmistakable deep dimples blooming on both cheeks."),

    shot("F03", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen sunny 17:30 dappled-shade 3D CG donghua side-tracking medium shot walking down a sunlit Japanese-style seaside downhill road overlooking glittering orange ocean (zero rain). Walking slightly stiffly holding his orange soda straight ahead, {D_SC_BLUE} tries hard not to stare while playful {D_LT_DRESS} leans her head mischievously sideways peeking straight at his pink ears with teasing cheek dimples.",
         "3D stylized donghua slope-stroll shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Dappled golden leaf shadows skip cheerfully across their summer clothes and white sneakers as they stroll down the sunlit seaside slope.\n[1.8s-3.7s] Li Tong tilts her ponytail playfully sideways sneaking a teasing dimpled grin at Song Che's flushing ears while warm breeze flutters her butter-yellow ribbon."),

    shot("F04", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen warm golden sunset 3D CG donghua close-up of {D_SC_BLUE} walking down the dappled sunlit slope: his bright eyes dart shyly sideways for half a second before snapping quickly straight ahead, faint rosy blush blooming unmistakably across his ear tips!",
         "3D stylized donghua shy-blush close-up of 3D Song Che from <Picture 1>.\n[0s-1.7s] Dappled sunlight shifts across Song Che's clean youthful face and pale sky-blue shirt collar as he sneaks a quick bashful side glance.\n[1.7s-3.7s] Caught immediately, his eyes snap shyly forward while a warm rosy blush deepens along his ear tips."),

    shot("F05", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen warm golden sunset 3D CG donghua close-up of {D_LT_DRESS} hugging her sparkling orange soda bottle as breezy seaside sunlight catches her high ponytail and bright butter-yellow ribbon—giggling silently behind her bottle with unmistakable deep charming dimples on both cheeks!",
         "3D stylized donghua playful-dimples close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm sunset breeze lifts Li Tong's bouncy chestnut ponytail and butter-yellow ribbon while dappled tree light dances across her sunny face.\n[1.8s-3.7s] Seeing right through his shyness, she suppresses a bright teasing closed-lips smile showing deep adorable dimples on both cheeks."),

    shot("F06", 3.5, "cut", False, [],
         "16:9 widescreen sunny 17:30 golden coastal hillside wide shot overlooking sparkling orange ocean waves below swaying emerald summer trees as warm evening sunbeams shimmer across the asphalt downhill road (zero humans).",
         "3D cinema summer-hillside-sea shot from <Picture 1>.\n[0s-1.8s] Golden coastal wind rustles bright green tree branches framing the glittering sunlit ocean far below the downhill slope.\n[1.8s-3.7s] Warm golden lens flares dance softly across the breezy afternoon road."),

    shot("F07", 3.6, "cut", False, [],
         "16:9 widescreen radiant golden sunset tracking close-up between Song Che's pale sky-blue cuff and Li Tong's fluttering floral dress hem as they walk closely down the sunlit slope: their two freely swinging hands drift closer and closer until the back of his left hand accidentally brushes lightly against her warm right pinky—instantly BOTH hands jolt swiftly apart as if shocked by sweet static electricity!",
         "3D cinema electric-finger-brush shot from <Picture 1>.\n[0s-1.5s] Swinging gently through golden backlit summer air beside fluttering floral cotton, Song Che's and Li Tong's fingertips graze unexpectedly for one electrifying split second.\n[1.5s-3.7s] Instantly both hands snap shyly apart and tuck hurriedly back against their own sides in flustered teenage heartbeat panic!"),

    shot("F08", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen glowing golden sunset 3D CG donghua medium two-shot right after their hands brushed: cheeks both flushed rosy in golden light, {D_SC_BLUE} stares urgently straight out left at empty trees while {D_LT_DRESS} whips her face eagerly right pretending intensely to admire the sunset clouds—both hearts visibly racing!",
         "3D stylized donghua simultaneous-shy-aversion of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Flustered right after their hands bumped, Song Che looks hastily left while Li Tong glances briskly right in adorable mirrored teenage awkwardness.\n[1.7s-3.7s] Warm summer breeze ripples her cream floral skirt and his open pale sky-blue shirt as golden sunbeams gleam between them."),

    shot("F09", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen glowing pastel peach dusk 3D CG donghua close-up of {D_SC_BLUE} glancing shyly down at his own tingling hand as the sky softens from gold to warm rose-lavender, silently wishing for the courage to hold hers properly.",
         "3D stylized donghua tingling-hand close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Warm peach dusk breeze stirs Song Che's neat black hair as he flexes his fingers softly thinking about that fleeting touch.\n[1.8s-3.7s] Quiet brave determination begins glowing in his shy dark eyes."),

    shot("F10", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen peach-violet 19:00 twilight 3D CG donghua medium close-up at the scenic overlook at the bottom of the slope. {D_LT_DRESS} pauses delightedly pointing down toward the valley below where a dreamy retro seaside amusement park suddenly twinkles alive with warm gold lights!",
         "3D stylized donghua carnival-reveal reaction of 3D Li Tong from <Picture 1>.\n[0s-1.6s] Pastel peach-and-lavender dusk breeze lifts Li Tong's butter-yellow ribbon as she points excitedly downhill.\n[1.6s-3.7s] Turning brightly back toward Song Che with sparkling starry eyes and deep dimples, she silently invites him onward."),

    shot("F11", 3.5, "cut", False, [],
         "16:9 widescreen dreamy twilight-to-dusk wide vista looking down from the seaside hill over a glowing retro seaside amusement park (strictly zero readable neon text signs): warm golden string lights, a dazzling ornate lit carousel, and a towering luminous Ferris wheel suddenly spark brilliantly alive against pastel pink-and-violet evening sky!",
         "3D cinema carnival-lights-ignition wide shot from <Picture 1>.\n[0s-1.6s] Against glowing lavender-pink summer twilight sky, waves of warm golden lights blink magically alive across the ornate vintage carousel and soaring seaside Ferris wheel.\n[1.6s-3.7s] Shimmering carnival reflections dance softly across the dark evening bay beyond."),

    shot("F12", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen dreamy pastel dusk 3D CG donghua medium wide shot on the hillside overlook. Turning from the glowing amusement park below, {D_SC_BLUE} meets {D_LT_DRESS}'s sparkling eager glance—their flickering gazes catching warmly as dusk deepens.",
         "3D stylized donghua locked-eyes-at-dusk shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm twilight wind flutters Song Che's pale sky-blue shirt and Li Tong's cream dress as both look steadily at each other above the sparkling park lights.\n[1.8s-3.7s] Both smile shyly and hurry happily downhill toward the glowing carnival entrance."),

    shot("F13", 3.5, "dissolve", False, [],
         "16:9 widescreen magical 20:00 warm carnival-night establishing shot right in front of a glowing ornate vintage carousel spinning smoothly in dreamy warm golden and soft pastel lavender bokeh (zero readable carnival signs, dry warm summer night).",
         "3D cinema magical-carousel-night establishing shot from <Picture 1>.\n[0s-1.8s] The luminous vintage carousel revolves gracefully, filling the entire summer evening air with spinning warm gold and soft lavender circular light bokeh.\n[1.8s-3.7s] Festive summer breeze carries tiny glowing light sparkles across the cobblestone plaza."),

    shot("F14", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen luminous 20:00 carousel-bokeh 3D CG donghua close-up stopping two steps before Li Tong. Bathed in glowing warm gold and soft lavender carousel light, {D_SC_BLUE} draws a deep visibly nervous breath, ears blushing bright pink as his fingers tighten briefly on the hem of his sky-blue shirt gathering every ounce of courage!",
         "3D stylized donghua gathering-courage close-up of 3D Song Che from <Picture 1>.\n[0s-1.6s] Dreamy warm gold carousel lights revolve continuously in glowing bokeh behind Song Che as his chest rises in a deep trembling breath.\n[1.6s-3.7s] Unclenching his sky-blue shirt hem, his shy dark eyes lock earnestly forward and he takes one brave decisive step closer."),

    shot("F15", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen dreamy 20:00 carousel-bokeh 3D CG donghua close-up facing him. Sensing his earnest nervous resolve beneath the spinning warm golden lights, {D_LT_DRESS} blinks softly in sweet fluttering anticipation, rosy color rising gently across her cheeks.",
         "3D stylized donghua fluttering-anticipation close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm golden carousel lights revolve smoothly across dreamy bokeh behind Li Tong as summer night breeze sways her high ponytail and butter-yellow ribbon.\n[1.8s-3.7s] Holding her sparkling eyes softly on Song Che, she waits with gentle shy expectation."),

    # --- ACT 2: CHORUS 1 (0:53.2 - 1:46.5, 15 shots, 53.0s): FIRST HAND-HOLD, CARNIVAL SPRINT & SODA TOAST ---
    shot("F16", 3.7, "cut", False, [],
         "16:9 widescreen dreamy 20:00 warm-gold carousel-bokeh macro close-up (THE ONE & ONLY FIRST HAND-HOLDING!): against spinning warm golden lights, Song Che's slightly trembling right pinky reaches tentatively across and gently hooks Li Tong's warm hanging pinky finger—she pauses half a heartbeat without pulling back, opens her palm warmly to welcome his, and he firmly wraps his whole warm hand around hers lacing all ten fingers tightly together!",
         "3D cinema first-holding-hands macro miracle from <Picture 1>.\n[0s-1.3s] Song Che's trembling pinky finger cautiously hooks Li Tong's finger amidst spinning golden carousel bokeh.\n[1.3s-2.5s] Instead of retreating, Li Tong's warm palm unfolds smoothly to meet his.\n[2.5s-3.7s] Song Che's hand closes warmly and firmly around hers, lacing their fingers tightly together for the very first time!"),

    shot("F17", 3.6, "cut", True, [SC, LT],
         f"16:9 widescreen radiant 20:00 carousel-bokeh 3D CG donghua medium close-up tilting smoothly up from their newly tightly laced hands to both beaming faces! {D_SC_BLUE}'s ears glow bright pink with ecstatic disbelief while {D_LT_DRESS} breaks into an incandescent shy smile displaying her deep charming dimples on both cheeks!",
         "3D stylized donghua first-handhold-joy shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Warm golden carousel bokeh spins joyfully behind them as Song Che and Li Tong glance down at their tightly laced hands, then straight back up into each other's glowing eyes.\n[1.7s-3.7s] Bursting simultaneously into pure ecstatic closed-lips smiles, Song Che tugs her hand playfully into a run!"),

    shot("F18", 3.6, "cut", True, [SC, LT],
         f"16:9 widescreen exhilarating 20:00 carnival string-light arcade 3D CG donghua front-tracking medium shot! Hands tightly interlaced swinging freely between them, {D_SC_BLUE} and {D_LT_DRESS} run joyfully laughing like carefree kids beneath glowing crisscross canopies of warm gold carnival fairy bulbs, her cream floral skirt and butter-yellow ponytail ribbon flying dynamically in the warm summer breeze!",
         "3D stylized donghua joyous carnival-run of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm golden string lights and pastel balloon bokeh streak swiftly overhead as Song Che pulls Li Tong happily forward hand-in-hand through the lively summer carnival walkway.\n[1.8s-3.7s] Li Tong's bouncy ponytail, butter-yellow ribbon, and floral midi dress flutter dynamically while both share pure breathless joy."),

    shot("F19", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen dynamic 20:00 carnival-bokeh 3D CG donghua close-up tracking backwards in front of running {D_LT_DRESS}: warm golden lights streaking past her flying ponytail and butter-yellow ribbon, eyes sparkling with wild young happiness and unmistakable deep dimples glowing on both rosy cheeks!",
         "3D stylized donghua carefree-joy close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm golden carnival bulbs streak joyfully past behind Li Tong as her ponytail bounces vividly and summer breeze lifts her hair.\n[1.8s-3.7s] Radiant deep dimples shine warmly across both flushed cheeks as she runs hand-in-hand without a care in the world."),

    shot("F20", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen dynamic 20:00 carnival-bokeh 3D CG donghua close-up of running {D_SC_BLUE} glancing back over his pale sky-blue shoulder at Li Tong: pure bright unguarded happiness lights his youthful eyes as golden lights dance across his neat black hair.",
         "3D stylized donghua carefree-joy close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Golden fairground lights flash joyfully past Song Che's breezy open sky-blue shirt as he runs ahead glancing tenderly back at Li Tong.\n[1.8s-3.7s] Every trace of shy nervousness has transformed into radiant beaming youthfulness."),

    shot("F21", 3.5, "cut", False, [],
         "16:9 widescreen magical 20:00 carnival string-light canopy upward POV shot moving swiftly beneath dazzling crisscrossed warm golden festival bulb garlands and pastel drifting helium balloons floating smoothly across the starry violet-blue night sky (zero text).",
         "3D cinema carnival-lights-canopy shot from <Picture 1>.\n[0s-1.8s] Hundreds of warm golden glowing light strands sweep joyfully overhead as camera glides swiftly forward beneath festive summer balloons.\n[1.8s-3.7s] Warm golden bokeh sparkles vibrantly like pure young happiness."),

    shot("F22", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen glowing 20:00 carnival lakeside railing 3D CG donghua medium shot slowing to a happy breathless stop beneath warm lantern strings with the giant lit Ferris wheel revolving slowly across the dark sky behind them. Catching their breath happily, {D_SC_BLUE} and {D_LT_DRESS} raise their half-full unbranded glass bottles of sparkling orange soda and clink them cheerfully together!",
         "3D stylized donghua orange-soda-toast shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Beneath glowing summer carnival bulbs with the giant illuminated Ferris wheel turning smoothly in the starry sky behind, Song Che and Li Tong clink their glowing glass orange soda bottles crisply together.\n[1.7s-3.7s] Sparkling orange bubbles fizz brightly inside both clear bottles as both smile warmly."),

    shot("F23", 3.5, "cut", False, [],
         "16:9 widescreen glowing 20:00 carnival night macro close-up of the two clear embossed glass orange soda bottles clinking lightly together in warm golden carnival bokeh—vibrant golden orange soda fizzing cheerfully upward inside both bottles (zero paper labels or text).",
         "3D cinema soda-bottles-clink macro from <Picture 1>.\n[0s-1.8s] Clear embossed glass bottles tap gently together in warm golden carnival bokeh, sending lively sparkling orange bubbles swirling upward.\n[1.8s-3.7s] Warm fairground reflections glint vividly across chilled glass."),

    shot("F24", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen glowing 20:00 carnival night 3D CG donghua medium close-up by the railing. Laughing softly with sparkling dimpled cheeks, {D_LT_DRESS} raises one slender hand pointing excitedly up at the towering lit Ferris wheel slowly turning against starry indigo skies.",
         "3D stylized donghua pointing-at-Ferris-wheel shot of 3D Li Tong from <Picture 1>.\n[0s-1.7s] Li Tong points cheerfully upward toward the giant illuminated Ferris wheel as warm breeze sways her yellow ribbon.\n[1.7s-3.7s] Tugging Song Che's hand eagerly, she leads him toward the luminous boarding gate."),

    shot("F25", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen glowing 20:30 carnival plaza 3D CG donghua rear-tracking medium shot walking closely hand-in-hand toward the glowing loading platform of the soaring Ferris wheel bathed in warm amber and pastel blue lighting.",
         "3D stylized donghua boarding-walk shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Hand-in-hand beneath glowing wheel spokes, Song Che and Li Tong walk eagerly toward the open crystal-clear glass cabin.\n[1.8s-3.7s] Warm carnival breeze ripples Li Tong's floral dress and Song Che's open sky-blue shirt."),

    shot("F26", 3.5, "dissolve", False, [],
         "16:9 widescreen breathtaking 22:00 crystal-clear starry summer night wide shot looking up at the giant illuminated Ferris wheel lifting serene 360-degree transparent glass cabins high above a glittering deep-blue seaside city skyline sparkling like a Milky Way below (zero rain, zero text).",
         "3D cinema ascending-Ferris-wheel wide shot from <Picture 1>.\n[0s-1.8s] The luminous giant Ferris wheel rotates serenely upward into the clear starry summer sky while thousands of twinkling gold-and-blue coastal city lights stretch below.\n[1.8s-3.7s] Camera glides smoothly upward toward one glowing transparent glass cabin cradling two close silhouettes."),

    shot("F27", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen intimate 22:15 high-altitude transparent glass Ferris wheel cabin 3D CG donghua medium two-shot. Sitting snugly side-by-side on the cabin bench with their hands comfortably interlaced on their knees, {D_SC_BLUE} and {D_LT_DRESS} float quietly high above a breathtaking 360-degree sea of glittering warm-gold and cool-blue city lights.",
         "3D stylized donghua Ferris-cabin serenity of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Vast sparkling city skyline lights glide steadily downward past the crystal-clear 360-degree cabin glass as the cabin ascends silently higher.\n[1.8s-3.7s] Seated intimately shoulder-to-shoulder with laced fingers, the quiet high-altitude air grows softly electric between them."),

    shot("F28", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen glowing 22:15 transparent glass Ferris cabin 3D CG donghua close-up of {D_LT_DRESS} leaning playfully toward the clear glass gazing out in starry-eyed delight at the glittering seaside skyline stretching far below.",
         "3D stylized donghua skyline-wonder close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Thousands of distant warm-gold and blue city lights shimmer vividly across Li Tong's sparkling happy eyes behind the clear cabin glass.\n[1.8s-3.7s] Soft golden skylight warms her rosy dimpled profile as she turns gently back toward Song Che."),

    shot("F29", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen intimate 22:20 glass Ferris cabin 3D CG donghua close-up of {D_SC_BLUE} not even looking at the city outside—instead gazing quietly with soft glowing tenderness right at Li Tong beside him.",
         "3D stylized donghua gazing-at-her close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Soft golden and deep-blue city bokeh drifts smoothly past the clear cabin glass behind Song Che as he watches Li Tong with gentle adoration.\n[1.8s-3.7s] When she turns back to catch him staring, he doesn't look away this time."),

    shot("F30", 3.5, "cut", False, [],
         "16:9 widescreen serene 22:25 crystal-clear starry night view looking through the transparent Ferris cabin floor-to-ceiling glass out over a sweeping glittering ocean bay and twinkling golden harbor lights rising steadily below.",
         "3D cinema high-altitude skyline view from <Picture 1>.\n[0s-1.8s] Glittering city avenues and calm starlit ocean reflections sink gracefully lower as the silent glass cabin climbs smoothly toward the starry peak.\n[1.8s-3.7s] Soft golden lens flare glints across the polished cabin glass."),

    # --- ACT 3: VERSE 2 & CHORUS 2 (1:46.5 - 2:53.0, 19 shots, 66.5s): FERRIS WHEEL APEX PEAK 1 DIMPLE KISS & MIDNIGHT PROMENADE ---
    shot("F31", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen intimate 22:28 transparent glass Ferris cabin 3D CG donghua close two-shot as the cabin climbs near the very top: their laced fingers tighten subtly on the bench as {D_SC_BLUE} and {D_LT_DRESS} lean gently two inches closer, caught in sparkling quiet breathless tension.",
         "3D stylized donghua leaning-closer tension of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Spinning golden skyline bokeh glows softly outside the transparent glass as Song Che and Li Tong hold each other's glowing gazes closely.\n[1.8s-3.7s] Both lean subtly inward as the cabin glides toward the crowning summit."),

    shot("F32", 3.5, "cut", False, [],
         "16:9 widescreen breathtaking 22:30 clear starry night exterior wide shot as the illuminated transparent glass Ferris wheel cabin arrives gracefully at the VERY APEX TOP of the giant wheel overlooking the entire glowing seaside metropolis and shimmering midnight bay.",
         "3D cinema Ferris-wheel-apex shot from <Picture 1>.\n[0s-1.8s] The luminous glass cabin glides smoothly into the crowning apex of the giant wheel under crisp glittering summer stars.\n[1.8s-3.7s] It pauses momentarily at the very top of the world above dazzling golden city lights."),

    shot("F33", 3.6, "cut", True, [LT, LTF],
         f"16:9 widescreen breathtaking 22:30 apex Ferris-cabin 3D CG donghua tight close-up of {D_LT_DRESS} bathed in starry city bokeh: as the cabin pauses gently at the summit, she tilts her face shyly up toward Song Che with sparkling starry eyes and a warm sweet smile spotlighting the unmistakable DEEP CHARMING DIMPLE on her glowing right cheek!",
         "3D stylized donghua dimple-spotlight close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Thousands of tiny golden and sapphire city lights twinkle softly behind the clear cabin glass as Li Tong looks warmly up at Song Che.\n[1.8s-3.7s] Her sweet bashful smile deepens softly, illuminating the charming deep dimple on her warm cheek."),

    shot("F34", 3.7, "cut", True, [SC, LT],
         f"16:9 widescreen magical Peak-1 22:30 high-altitude Ferris-cabin apex 3D CG donghua intimate close-up! Completely swept away by dizzying sweet love amidst sparkling 360-degree city starlight bokeh, {D_SC_BLUE} gently cups {D_LT_DRESS}'s rosy cheek in his warm right hand, leans tenderly in, and presses a feather-light, deeply affectionate kiss directly onto her smiling right-cheek DIMPLE as her long lashes flutter blissfully closed!",
         "3D stylized donghua Peak-1 kissing-dimple shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.4s] Glittering city starlight bokeh drifts gently behind the transparent cabin glass as Song Che tenderly cradles Li Tong's blushing cheek in his warm hand.\n[1.4s-2.7s] Leaning smoothly forward, he presses a soft, feather-light, deeply reverent kiss right onto her deep cheek dimple while her eyelashes flutter sweetly closed.\n[2.7s-3.7s] Holding that breathless dizzying beat, warm rosy glow washes tenderly over both faces."),

    shot("F35", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen adorable 22:31 Ferris-cabin 3D CG donghua medium close-up right after the gentle cheek kiss as the cabin begins gliding smoothly downward: pulling back two inches, both {D_SC_BLUE} and {D_LT_DRESS} freeze wide-eyed for one heartbeat before blushing bright pink and bursting into shy happy silent giggles!",
         "3D stylized donghua post-kiss-blush reaction of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.6s] Pulling gently back an inch as city lights rise smoothly past the descending cabin glass, Song Che and Li Tong stare at each other in stunned rosy disbelief.\n[1.6s-3.7s] Simultaneously both cover their glowing warm cheeks and laugh shyly—pure sweet innocent joy!"),

    shot("F36", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen sweet 22:35 descending Ferris-cabin 3D CG donghua medium close-up: hiding her rosy dimpled smile playfully, {D_LT_DRESS} bumps her forehead softly into {D_SC_BLUE}'s pale sky-blue shoulder while blushing {D_SC_BLUE} wraps his arm warmly around her shoulders grinning happily out at the sparkling stars.",
         "3D stylized donghua shoulder-nuzzle shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Glowing midnight skyline lights rise slowly past the descending transparent cabin as Li Tong nestles her forehead happily against Song Che's pale sky-blue shoulder.\n[1.8s-3.7s] Song Che holds her close with bright glowing adoring eyes."),

    shot("F37", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen warm 23:00 carnival exit 3D CG donghua medium wide shot stepping out of the quiet closing amusement park together hand-in-hand as golden carnival bulbs gently twinkle behind them into quiet midnight.",
         "3D stylized donghua leaving-carnival shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Holding hands effortlessly without letting go, Song Che and Li Tong stroll out from beneath the dimming warm fairground lights toward the tranquil coastal avenue.\n[1.8s-3.7s] Neither wants this magical evening to ever end."),

    shot("F38", 3.6, "dissolve", False, [],
         "16:9 widescreen tranquil 02:00 deep-blue midnight wide shot of an empty breezy seaside starlight promenade (dry clear midnight, zero rain): calm dark indigo sea glimmers gently on the right while a long symmetrical row of warm amber vintage globe streetlamps casts glowing pools along the clean empty coastal walkway.",
         "3D cinema 2AM seaside-promenade establishing shot from <Picture 1>.\n[0s-1.8s] Gentle midnight ocean ripples glint softly under starlight beside the silent seaside promenade lit by glowing warm amber streetlamps.\n[1.8s-3.7s] Warm sea breeze drifts lazily across the peaceful empty boardwalk."),

    shot("F39", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen serene 02:00 midnight coastal promenade 3D CG donghua medium wide shot. Refusing to say goodnight, {D_SC_BLUE} and {D_LT_DRESS} stroll leisurely hand-in-hand through warm amber streetlamp pools beside the glittering dark midnight sea, swinging their joined hands happily.",
         "3D stylized donghua midnight-stroll of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Gentle midnight sea wind sways Li Tong's cream floral dress and Song Che's pale sky-blue shirt as they walk effortlessly hand-in-hand along the calm glowing seaside promenade.\n[1.8s-3.7s] Long warm shadows stretch playfully out across the clean stone pavement ahead of them."),

    shot("F40", 3.5, "cut", False, [],
         "16:9 widescreen charming 02:00 warm-streetlamp low-angle ground shot on the clean seaside boardwalk pavement: two long sharp warm shadows stretch out side-by-side from their white canvas sneakers—Li Tong's white sneakers hop playfully forward stepping right onto the head of Song Che's stretched shadow!",
         "3D cinema stepping-on-shadow playful shot from <Picture 1>.\n[0s-1.8s] Under golden midnight streetlamp glow, Li Tong's white canvas sneakers hop briskly and playfully across the pavement stepping neatly onto Song Che's long dark shadow.\n[1.8s-3.7s] Song Che's sneakers pause amused and pivot smoothly back toward her."),

    shot("F41", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen joyful 02:00 midnight streetlamp 3D CG donghua medium shot right beneath a warm amber seaside streetlamp pool. Catching his shadow with a triumphant dimpled giggle, {D_LT_DRESS} spins playfully right as {D_SC_BLUE} gently tugs her hand reeling her smoothly straight back in front of him under the golden light!",
         "3D stylized donghua streetlamp-spin shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Li Tong spins lightly on her white sneakers with flying floral skirt and fluttering yellow ponytail ribbon under the glowing midnight lamp.\n[1.7s-3.7s] Song Che gently catches both her hands and brings her smoothly to rest face-to-face beneath the warm amber light."),

    shot("F42", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen glowing 02:15 midnight streetlamp 3D CG donghua close-up of {D_LT_DRESS} laughing softly after her playful spin under warm amber light, wind lifting her bright yellow ribbon and deep dimples beaming warmly.",
         "3D stylized donghua midnight-laughter close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm amber midnight lamp glow highlights Li Tong's glowing rosy cheeks and deep charming dimples while gentle sea breeze sways her high ponytail.\n[1.8s-3.7s] She catches her breath happily gazing right into Song Che's bright eyes."),

    shot("F43", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen glowing 02:15 midnight streetlamp 3D CG donghua close-up of {D_SC_BLUE} laughing softly back at her beneath the golden globe lamp, holding her hands loosely with effortless radiant fondness.",
         "3D stylized donghua midnight-fondness close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Soft amber midnight glow illuminates Song Che's warm smiling eyes and gently tousled black hair.\n[1.8s-3.7s] Pure lighthearted happiness shines effortlessly between them."),

    shot("F44", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen serene 02:20 midnight seaside railing 3D CG donghua medium two-shot leaning casually elbow-to-elbow against the coastal stone railing facing the vast calm starlit indigo ocean.",
         "3D stylized donghua starlit-ocean-railing shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Starlit midnight waves shimmer peacefully across the dark coastal bay while warm breeze lifts Li Tong's cream dress and yellow ribbon.\n[1.8s-3.7s] Song Che gently shifts closer until his shoulder rests softly against hers."),

    shot("F45", 3.5, "cut", False, [],
         "16:9 widescreen poetic 02:25 midnight ocean close-up: gentle shimmering silver moonlight and warm distant shore reflections dance calmly across dark rhythmic summer sea waves beneath clear twinkling stars.",
         "3D cinema midnight-sea-shimmer shot from <Picture 1>.\n[0s-1.8s] Calm summer ocean swells shimmer continuously under silver starlight and soft warm coastal reflections.\n[1.8s-3.7s] Peaceful late-night stillness wraps the seaside boardwalk."),

    shot("F46", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen romantic 02:30 warm-streetlamp 3D CG donghua medium wide shot continuing hand-in-hand down the empty starlit boardwalk—two glowing shadows gliding peacefully forward past warm amber streetlamps.",
         "3D stylized donghua midnight-walk-onward of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Holding hands warmly, Song Che and Li Tong glide effortlessly through alternating pools of golden streetlamp light and deep starlit shadow.\n[1.8s-3.7s] Neither lets go for even a second."),

    shot("F47", 3.5, "cut", False, [],
         "16:9 widescreen warm 02:35 midnight close-up of their swinging interlaced hands walking smoothly through golden amber streetlamp pools beside fluttering pale sky-blue and cream floral fabric.",
         "3D cinema swinging-hands-at-midnight shot from <Picture 1>.\n[0s-1.8s] Their tightly laced hands swing rhythmically in warm golden midnight streetlamp glow as calm ocean reflections twinkle softly behind.\n[1.8s-3.7s] Completely natural and unhurried—a world away from their shy afternoon start."),

    shot("F48", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen quiet glowing 02:40 midnight streetlamp 3D CG donghua medium shot stopping beneath a lone warm amber globe lamp overlooking the quiet dark sea just before the long stone seawall.",
         "3D stylized donghua bridge-pause shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Stopping quietly beneath the soft golden circle of light facing each other, warm night sea breeze brushes softly across their hair.\n[1.8s-3.7s] The playful energy hushes into deep sincere heartfelt stillness."),

    shot("F49", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen intimate 02:45 warm-streetlamp 3D CG donghua medium close-up. Standing close beneath the solitary warm amber globe lamp, {D_SC_BLUE} lifts one gentle hand to brush a windblown strand of chestnut hair tenderly behind {D_LT_DRESS}'s ear.",
         "3D stylized donghua midnight-hair-tuck shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Gentle midnight ocean breeze blows stray locks across Li Tong's cheek as Song Che raises his warm hand to tuck them tenderly behind her ear.\n[1.7s-3.7s] Holding closely beneath the warm amber light, both lock eyes in silent heartfelt promise."),

    # --- ACT 4: BRIDGE "DECIDING NEVER WRONG" (2:53.0 - 3:10.4, 5 shots, 17.5s) ---
    shot("F50", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen serene 02:50 warm-streetlamp 3D CG donghua close-up of {D_SC_BLUE}: gone is every trace of dusk hesitation—his bright earnest eyes shine with crystal-clear unshakeable certainty gazing right into hers.",
         "3D stylized donghua unwavering-certainty close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Warm amber lamp light illuminates Song Che's clear steady eyes while midnight sea waves shimmer faintly behind.\n[1.8s-3.7s] He smiles softly with quiet unbreakable devotion—knowing his very first choice will never be wrong."),

    shot("F51", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen serene 02:50 warm-streetlamp 3D CG donghua close-up of {D_LT_DRESS} gazing deeply back into Song Che's steady eyes: luminous devotion shines brightly beside her soft sweet cheek dimples.",
         "3D stylized donghua unwavering-trust close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Midnight sea breeze stirs Li Tong's butter-yellow ribbon lightly under the warm golden streetlamp.\n[1.8s-3.7s] She nods softly with heartfelt happy certainty and squeezes his hand gently."),

    shot("F52", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen romantic 03:30 deep-indigo pre-dawn 3D CG donghua medium wide shot walking hand-in-hand out along the long peaceful coastal stone seawall facing east as the darkest midnight sky hints at coming dawn.",
         "3D stylized donghua walking-onto-seawall shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Hand-in-hand along the broad coastal stone seawall, Song Che and Li Tong stroll smoothly out toward the calm open sea beneath fading stars.\n[1.8s-3.7s] Gentle waves wash rhythmically against the stone steps beside them."),

    shot("F53", 3.5, "dissolve", False, [],
         "16:9 widescreen serene 04:45 pre-dawn coastal horizon wide shot overlooking calm dark indigo ocean: along the very lowest far edge of the sea, the first luminous delicate ribbon of pale lavender and soft rose-pink pre-dawn light begins waking brightly across the sky!",
         "3D cinema pre-dawn-awakening wide shot from <Picture 1>.\n[0s-1.8s] Calm deep-blue ocean swells roll softly toward shore while a glowing streak of pale rose-pink and lavender dawn widens steadily across the far eastern horizon.\n[1.8s-3.7s] Early morning stars soften gently into waking peach sky."),

    shot("F54", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen peaceful 05:00 rose-lavender dawn 3D CG donghua medium shot sitting side-by-side on the broad coastal stone seawall steps facing the waking ocean. After staying up together all night, {D_LT_DRESS} gives a tiny cute sleepy yawn and shivers lightly in the cool pre-dawn sea breeze while {D_SC_BLUE} immediately notices with tender care.",
         "3D stylized donghua pre-dawn-chill shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Cool pre-dawn breeze ripples Li Tong's cream dress and yellow ponytail ribbon as she gives a sweet tiny yawn and hugs her shoulders gently.\n[1.7s-3.7s] Instantly attentive, Song Che smiles fondly and begins slipping off his unbuttoned pale sky-blue cotton shirt."),

    # --- ACT 5: FINAL CLIMACTIC CHORUS PEAK 2 (3:10.4 - 4:06.5, 16 shots, 56.2s): SHIRT DRAPING, 05:30 GOLDEN SUNRISE CHEST REST & 24-HOUR SODA CLOSURE ---
    shot("F55", 3.6, "cut", True, [SC, LT],
         f"16:9 widescreen tender 05:10 pink-peach dawn 3D CG donghua medium shot on the stone coastal seawall (WARDROBE HANDOFF LOCK!). Now wearing ONLY his crisp plain white crewneck T-shirt, {D_SC_WHITE} lovingly drapes his oversized pale sky-blue cotton button-up shirt warmly around {D_LT_SHIRT}'s shoulders, gently folding the collar snug around her!",
         "3D stylized donghua draping-shirt-handoff shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Song Che wraps his oversized pale sky-blue cotton button-up shirt tenderly around Li Tong's shoulders and tucks the crisp blue collar neatly against the cool morning breeze.\n[1.7s-3.7s] Glowing warmly inside his oversized sky-blue shirt, Li Tong looks up at him with sleepy sweet dimpled gratitude."),

    shot("F56", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen soft 05:15 peach-rose dawn 3D CG donghua close-up of {D_LT_SHIRT} pulling Song Che's oversized pale sky-blue shirt sleeves snugly around her hands with a dreamy blissful closed-lips smile showing her sweet cheek dimples.",
         "3D stylized donghua cozy-blue-shirt close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm rosy dawn light brightens across Li Tong's sleepy smiling face as she snuggles comfortably inside Song Che's oversized pale sky-blue shirt.\n[1.8s-3.7s] Leaning fondly sideways, she rests her weight warmly toward him."),

    shot("F57", 3.5, "cut", False, [],
         "16:9 widescreen breathtaking 05:25 pink-orange pre-sunrise coastal sky wide shot: vast cottony sunrise clouds ignite in vivid flamingo pink, soft coral, and radiant apricot gold stretching endlessly over shimmering ocean swells.",
         "3D cinema flaming-coral-dawn sky from <Picture 1>.\n[0s-1.8s] Radiant coral-pink and apricot sunrise clouds drift smoothly over calm shimmering ocean swells as golden fire builds right below the sea rim.\n[1.8s-3.7s] Warm early sunbeams begin piercing out across the sparkling waves."),

    shot("F58", 3.6, "cut", True, [SC, LT],
         f"16:9 widescreen soft 05:28 pink-gold sunrise 3D CG donghua medium close-up on the seaside stone seawall steps. Wrapped snugly inside Song Che's oversized pale sky-blue shirt, {D_LT_SHIRT} leans peacefully close against {D_SC_WHITE} (in crisp plain white T-shirt), tucking her rosy dimpled cheek lovingly straight onto his warm chest listening to his steady heartbeat as his arm wraps safely around her!",
         "3D stylized donghua resting-on-chest shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Soft pink-gold morning clouds glow brightly across the sea horizon as Li Tong snuggles warmly inside Song Che's pale sky-blue shirt and lays her cheek peacefully against his white T-shirt chest.\n[1.7s-3.7s] Song Che wraps his protective arm gently around her shoulders as her lashes flutter serenely closed."),

    shot("F59", 3.6, "cut", False, [],
         "16:9 widescreen breathtaking 05:30 summer sunrise wide horizon shot: a dazzling blazing TANGERINE-GOLD SUN breaks triumphantly straight over the calm turquoise ocean horizon, flooding the entire vast sea and sky in shimmering liquid gold and glowing pink-orange morning clouds!",
         "3D cinema summer-sunrise-eruption wide shot from <Picture 1>.\n[0s-1.8s] The luminous bright tangerine summer sun crests cleanly above the vast calm sea horizon, painting endless sparkling golden light ribbons across rolling morning waves.\n[1.8s-3.7s] Radiant pink-and-gold sunrise clouds glow brilliantly across the clear sky."),

    shot("F60", 3.7, "cut", True, [SC, LT],
         f"16:9 widescreen iconic Peak-2 05:30 blazing tangerine sunrise backlit 3D CG donghua close-up on the coastal seawall! Radiant pink-gold morning sunlight halos their hair and shoulders as {D_LT_SHIRT} (wrapped warmly in his pale sky-blue shirt) rests peacefully against {D_SC_WHITE}'s white T-shirt chest with a faint sweet resting dimple; {D_SC_WHITE} gazes down at her with boundless quiet devotion, gently brushing a windblown chestnut strand off her rosy cheek!",
         "3D stylized donghua Peak-2 sunrise-chest-devotion of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.7s] Blazing tangerine sunrise light glitters across ocean waves behind them as morning breeze stirs Li Tong's yellow ribbon and Song Che's crisp white T-shirt collar.\n[1.7s-3.7s] Song Che gently brushes a stray glossy hair strand off her peacefully sleeping rosy cheek, gazing down at her with timeless quiet love."),

    shot("F61", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen radiant 05:30 golden sunrise 3D CG donghua close-up of {D_SC_WHITE} looking peacefully out over the glittering orange morning sea then softly back down at Li Tong resting on his chest—his bright youthful eyes glowing with serene eternal happiness.",
         "3D stylized donghua sunrise-devotion close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Blazing warm golden sunrise light rims Song Che's neat black hair and bright serene eyes as sea breeze ripples his white T-shirt.\n[1.8s-3.7s] A calm tender closed-lips smile settles warmly across his face knowing what forever feels like."),

    shot("F62", 3.5, "cut", False, [],
         "16:9 widescreen warm 05:31 golden sunrise close-up on the sunlit seaside stone ledge right beside them (24-HOUR CLOSURE CALLBACK!): resting side-by-side on the warm sunlit stone are their tightly interlaced fingers AND right next to them stand the TWO EMPTY CLEAR EMBOSSED GLASS ORANGE SODA BOTTLES catching blazing pink-orange sunrise prisms (zero paper labels or text)!",
         "3D cinema 24-hour-closure macro from <Picture 1>.\n[0s-1.8s] Blazing tangerine sunrise sunbeams stream cleanly through the two empty clear embossed glass orange soda bottles beside their warmly interlaced hands on the sunlit stone ledge.\n[1.8s-3.7s] Golden water reflections shimmer softly across glass and clasped fingers alike—a complete 24-hour summer love circle."),

    shot("F63", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen radiant 05:32 golden sunrise 3D CG donghua tight close-up of {D_LT_SHIRT} nestled inside Song Che's pale sky-blue shirt: warm tangerine sunbeams touch her delicate eyelids until her long lashes flutter lightly open, sparkling golden eyes blinking awake into pure drowsy joy!",
         "3D stylized donghua waking-to-sunrise close-up of 3D Li Tong from <Picture 1>.\n[0s-1.7s] Warm golden morning rays dance across Li Tong's rosy cheeks as her long eyelashes flutter gently open against his white T-shirt.\n[1.7s-3.7s] Looking straight up into Song Che's smiling eyes bathed in golden morning light, her deep charming cheek dimples bloom wide and dazzling!"),

    shot("F64", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen glowing 05:33 golden sunrise 3D CG donghua medium close-up on the seaside seawall: waking up smiling with deep dimples wrapped inside his pale sky-blue shirt, {D_LT_SHIRT} lifts her cheek lightly to meet {D_SC_WHITE}'s warm smile before resting her head happily onto his shoulder facing the blazing golden ocean.",
         "3D stylized donghua sunrise-reunion close-up of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Morning coastal breeze flutters Li Tong's yellow ribbon and Song Che's white T-shirt as she shares a radiant sleepy dimpled smile then settles lovingly onto his shoulder.\n[1.8s-3.7s] Both gaze side-by-side toward the glittering endless summer morning sea."),

    shot("F65", 3.5, "cut", False, [],
         "16:9 widescreen luminous 05:35 golden morning ocean close-up: gentle turquoise waves roll rhythmically against the sunlit stone seawall sparkling with thousands of dancing golden sun-diamonds as white seagulls glide smoothly past pastel orange clouds.",
         "3D cinema sparkling-morning-sea shot from <Picture 1>.\n[0s-1.8s] Radiant turquoise morning swells shimmer with dancing liquid gold sunlight as clean white seafoam curls gently along the sunny stone seawall.\n[1.8s-3.7s] Bright white seagulls wheel gracefully across glowing apricot sunrise clouds."),

    shot("F66", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen radiant 05:36 golden sunrise 3D CG donghua rear medium two-shot sitting closely shoulder-to-shoulder on the sunlit coastal stone seawall facing the blazing tangerine sunrise over sparkling endless ocean—{D_SC_WHITE} in crisp white T-shirt and {D_LT_SHIRT} wrapped lovingly in his pale sky-blue shirt gently swinging their interlaced hands between them.",
         "3D stylized donghua sunrise-backs shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Golden morning ocean breeze flutters Song Che's white T-shirt and Li Tong's butter-yellow ribbon as they sit closely leaned together admiring the shimmering tangerine sunrise sea.\n[1.8s-3.7s] Their clasped hands sway playfully in the warm sunlit breeze."),

    shot("F67", 3.5, "cut", True, [LT, LTF],
         f"16:9 widescreen glowing 05:38 sunlit morning 3D CG donghua close-up of {D_LT_SHIRT} resting her head happily on Song Che's shoulder, wind lifting her glossy chestnut hair and butter-yellow ribbon as golden ocean shimmer dances across her joyful dimpled smile.",
         "3D stylized donghua sunlit-bliss close-up of 3D Li Tong from <Picture 1>.\n[0s-1.8s] Warm morning sunlight glows like liquid honey across Li Tong's happy face, highlighting her bright joyful eyes and unmistakable deep cheek dimples.\n[1.8s-3.7s] Pure sunlit serenity radiates from every frame."),

    shot("F68", 3.5, "cut", True, [SC, SCF],
         f"16:9 widescreen glowing 05:38 sunlit morning 3D CG donghua close-up of {D_SC_WHITE} tilting his head fondly to rest lightly against Li Tong's hair, sparkling golden sea light shining brightly across his joyful peaceful eyes.",
         "3D stylized donghua sunlit-bliss close-up of 3D Song Che from <Picture 1>.\n[0s-1.8s] Radiant golden morning sea breeze sweeps softly through Song Che's neat black hair as he leans his cheek affectionately against her head.\n[1.8s-3.7s] Calm timeless devotion glows warmly across his smiling face."),

    shot("F69", 3.5, "cut", False, [],
         "16:9 widescreen golden sunlit 05:40 close-up on the seawall stone ledge: the two empty embossed clear glass orange soda bottles stand neatly touching side-by-side gleaming like radiant amber crystal prisms against the sparkling golden summer ocean.",
         "3D cinema sparkling-empty-bottles close-up from <Picture 1>.\n[0s-1.8s] Warm golden morning rays dance brightly through the two empty embossed glass soda bottles casting shimmering sunlit prisms across warm coastal stone.\n[1.8s-3.7s] Glittering morning ocean waves roll rhythmically behind them."),

    shot("F70", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen golden 05:42 sunlit 3D CG donghua medium shot rising gently to their feet along the broad sunny seawall: wearing Song Che's oversized pale sky-blue shirt billowing playfully in fresh morning wind, {D_LT_SHIRT} takes {D_SC_WHITE}'s hand warmly as both prepare to walk into their brand-new day.",
         "3D stylized donghua sunrise-rise shot of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Rising gracefully together in blazing golden morning wind that billows Li Tong's sky-blue draped shirt and floral hem, Song Che and Li Tong lace fingers effortlessly.\n[1.8s-3.7s] Both exchange one dazzling fond smile looking forward along the endless sunlit seawall."),

    # --- ACT 6: TENDER PIANO OUTRO (4:06.5 - 4:23.4, 5 shots, 17.5s): GOLDEN SEAWALL WALK & GRAND MORNING AERIAL ---
    shot("F71", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen radiant 05:45 golden morning 3D CG donghua side-tracking medium shot strolling cheerfully hand-in-hand along the long gleaming seaside stone seawall bathed in warm liquid gold sunlight, gentle ocean waves sparkling endlessly beside them.",
         "3D stylized donghua golden-morning-walk of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Walking briskly and happily hand-in-hand along the long sunny stone seawall, crisp morning wind billows Song Che's crisp white T-shirt and Li Tong's oversized sky-blue shirt.\n[1.8s-3.7s] Endless golden sunlight sparkles across the turquoise summer sea beside them."),

    shot("F72", 3.5, "cut", True, [SC, LT],
         f"16:9 widescreen glowing 05:46 golden sunrise 3D CG donghua rear medium wide shot watching {D_SC_WHITE} and {D_LT_SHIRT} walk playfully hand-in-hand down the long sun-drenched coastal seawall while Li Tong skips lightly ahead glancing back with radiant dimples.",
         "3D stylized donghua playful-morning-skip of 3D Song Che and 3D Li Tong from <Picture 1>.\n[0s-1.8s] Li Tong skips playfully two light steps forward along the sunlit seawall turning back with a bright dimpled smile while holding Song Che's hand.\n[1.8s-3.7s] Golden sunrise rays shimmer magically across their white canvas sneakers and bright summer shadows."),

    shot("F73", 3.5, "dissolve", False, [],
         "16:9 widescreen sweeping golden 05:48 summer morning wide aerial shot rising slowly above the endless sunlit coastal seawall stretching between shimmering turquoise ocean and bright green seaside hills, two tiny happy figures strolling closely hand-in-hand down the glowing golden stone path.",
         "3D cinema ascending-seawall-aerial shot from <Picture 1>.\n[0s-1.8s] Camera rises smoothly above the gleaming sun-drenched coastal seawall as golden turquoise waves roll continuously along the shore.\n[1.8s-3.7s] Far below, the two tiny joyful figures continue strolling hand-in-hand into the bright morning."),

    shot("F74", 3.5, "cut", False, [],
         "16:9 widescreen breathtaking 05:50 golden summer sunrise sky panorama over boundless sparkling turquoise ocean: radiant pink-gold morning clouds drift lazily above endless dancing sunlit waves as white coastal seabirds soar gracefully into clear morning skies.",
         "3D cinema boundless-summer-morning sky from <Picture 1>.\n[0s-1.8s] White seabirds glide smoothly across luminous apricot and soft azure sunrise skies while endless sunlit ocean waves twinkle like scattered gold.\n[1.8s-3.7s] Pure radiant summer warmth fills the entire horizon."),

    shot("F75", 3.6, "cut", False, [],
         "16:9 widescreen breathtaking final grand summer sunrise panorama: the long sun-drenched coastal seawall glowing in honey-gold dawn beside an infinite sparkling turquoise ocean, two tiny hand-in-hand silhouettes bathed in timeless bright morning light.",
         "3D cinema final first-love sunrise fade from <Picture 1>.\n[0s-1.8s] Camera floats peacefully back over the endless shimmering golden-turquoise summer sea and sunlit coastal seawall as warm morning waves glint softly.\n[1.8s-3.7s] Timeless first-love radiance lingers cleanly as the final gentle piano chord resolves."),
]

SCENE_TAGS = [
    [0.0, 5.0, "17:30 · 橘子汽水黄昏坂道"],
    [53.0, 58.0, "20:00 · 旋转木马与第一次牵手"],
    [115.0, 120.0, "22:30 · 摩天轮最高点"],
    [156.0, 161.0, "02:00 · 午夜滨海星光大道"],
    [195.0, 200.0, "05:30 · 海边长堤日出"],
]

dissolves = sum(1 for s in SHOTS[:-1] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song #9 第一次: shots={len(SHOTS)} | dissolves={dissolves} | raw={raw_sum:.2f}s | net={net_dur:.2f}s (audio=263.39s) | lyrics={len(VERIFIED_LYRICS)}")

manifest = {
    "song": "第一次",
    "prefix": "s9_first_time_manju",
    "title": "第一次",
    "artist": "光良",
    "target_dur": 263.39,
    "audio_path": str(SONG / "audio" / "song_master.mp3"),
    "output_mp4": str(WORK / "out" / "第一次_3D动态AI漫剧完整版_1080p.mp4"),
    "lyrics_json": str(WORK / "verified_full_lyrics.json"),
    "scene_tags": SCENE_TAGS,
    "characters": CHARACTERS,
    "shots": SHOTS,
}
(WORK / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", WORK / "manifest.json")
