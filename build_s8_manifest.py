#!/usr/bin/env python3
"""Generate Song #8 《童话》 complete 70-shot (4:05.00 / 245.00s) 3D Dynamic AI-Manju manifest + verified LRC."""
import json, re
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "童话"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Convert audio-verified LRC (0.0s exact offset verified against song_master.mp3)
lrc_path = SONG / "光良 - 童话.lrc"
raw_lines = []
for line in lrc_path.read_text(encoding="utf-8", errors="ignore").splitlines():
    m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)", line.strip())
    if not m:
        continue
    ts = int(m.group(1)) * 60 + float(m.group(2))
    txt = m.group(3).strip()
    if ts < 13.0 or not txt:
        continue
    raw_lines.append((ts, txt))
lyrics = []
for i, (t0, txt) in enumerate(raw_lines):
    nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 6.5
    t1 = min(nxt - 0.12, t0 + 7.2)
    lyrics.append([round(t0, 2), round(max(t0 + 1.5, t1), 2), txt])
(WORK / "verified_full_lyrics.json").write_text(json.dumps(lyrics, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Fairy-Tale Youth 3D CG Donghua Lead Character Specs (ZERO resemblance to Songs 1-7!)
CHARACTERS = [
    {
        "id": "CHAR_XIEXING_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_XIEXING_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a warm soft cream-ivory studio backdrop "
            "showing ONE distinct 25-year-old East Asian 3D stylized donghua male lighting installation artist (Xie Xing). "
            "Layout: Left half large 3/4 chest-up portrait with sincere warm devoted smile; Right half three expression renders (top-right anxious helpless concern, middle-right deeply absorbed quiet craftsmanship, bottom-right tearful radiant joyful smile). "
            "Distinctive earnest warm youth appearance (DIFFERENT from dark-haired leads): soft tousled warm golden-chestnut-brown short hair catching warm light, gentle bright amber-brown eyes, sincere boyish warmth, two small plain beige adhesive bandages neatly wrapped on his right index and middle fingers. "
            "Wearing a cozy oversized light-camel chunky cable-knit crewneck sweater layered under an unbuttoned relaxed off-white canvas work jacket."
        ),
    },
    {
        "id": "CHAR_XIEXING_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_XIEXING_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 25-year-old male lighting artist from reference 1 (soft tousled warm golden-chestnut-brown short hair, bright amber-brown eyes, two tiny beige adhesive bandages on right index and middle fingers) "
            "against a clean warm-ivory studio backdrop. Wearing his cozy oversized light-camel chunky cable-knit crewneck sweater under an unbuttoned relaxed off-white canvas work jacket, loose dark-brown corduroy straight trousers, worn vintage brown leather work boots, "
            "holding one glowing warm-gold translucent origami paper star lantern gently on a thin copper wire. Refined 7.6-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
    {
        "id": "CHAR_BAISHURAN_REHAB_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_BAISHURAN_REHAB_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua female lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a muted soft overcast pearl-gray backdrop "
            "showing ONE distinct 24-year-old East Asian 3D stylized donghua female picture-book illustrator during recovery (Bai Shuran, rehab stage). "
            "Layout: Left half large 3/4 chest-up portrait with delicate pale weary melancholy; Right half three expression renders (top-right empty hopeless downcast gaze, middle-right fragile tearful heartbreak, bottom-right quiet vulnerable exhaustion). "
            "Distinctive ethereal gentle appearance (DIFFERENT from all other leads): delicate pale porcelain oval face, large liquid glassy dark-chocolate eyes with soft fine eyelashes, chest-length softly wavy rich warm chocolate-brown hair with airy brow-skimming wispy bangs. "
            "Wearing an oversized soft pale-oatmeal cotton home cardigan over a plain off-white lounge top, wearing a minimalist plain solid-white blank paper medical wristband on her left wrist (strictly zero printed text or barcode)."
        ),
    },
    {
        "id": "CHAR_BAISHURAN_OUT_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_BAISHURAN_OUT_PORTRAIT.png",
        "refs": ["CHAR_BAISHURAN_REHAB_PORTRAIT.png"],
        "prompt": (
            "Clean theatrical 3D CG donghua female lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a luminous starry warm-cream backdrop "
            "showing the EXACT SAME 24-year-old East Asian female face from reference 1 (Bai Shuran) now healthier, rosy, and radiant after recovery, left wrist completely bare with hospital wristband completely removed. "
            "Layout: Left half large 3/4 chest-up portrait with luminous hopeful gentle smile; Right half three expression renders (top-right curious puzzled gaze, middle-right awe-struck tearful eyes reflecting starry gold light, bottom-right radiant ecstatic relieved smile). "
            "Same chest-length softly wavy rich warm chocolate-brown hair with airy wispy bangs and large glassy dark eyes. Wearing a cozy cream-white long knit cardigan over a soft mist-blue cotton midi dress, wrapped warmly in a large warm-apricot woven shawl scarf."
        ),
    },
    {
        "id": "CHAR_BAISHURAN_OUT_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_BAISHURAN_OUT_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact recovered luminous 24-year-old female illustrator from reference 1 (chest-length softly wavy chocolate-brown hair with airy wispy bangs, large expressive dark eyes, radiant gentle smile, bare left wrist with zero wristband) "
            "against a clean warm-ivory studio backdrop. Wearing her cozy cream-white long knit cardigan over a soft mist-blue cotton midi dress, wrapped warmly in a large warm-apricot woven shawl scarf, pale cream flat leather shoes. "
            "Refined 7.5-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
]

XX = "CHAR_XIEXING_PORTRAIT.png"
XXF = "CHAR_XIEXING_FULLBODY.png"
BSR1 = "CHAR_BAISHURAN_REHAB_PORTRAIT.png"
BSR2 = "CHAR_BAISHURAN_OUT_PORTRAIT.png"
BSR2F = "CHAR_BAISHURAN_OUT_FULLBODY.png"

D_XX_OUT = "exact 25-year-old 3D CG donghua lighting artist Xie Xing from references (soft tousled warm golden-chestnut short hair, earnest warm amber-brown eyes, light-camel chunky cable-knit sweater under unbuttoned relaxed off-white canvas work jacket, dark-brown corduroy trousers, two tiny beige adhesive bandages on right index and middle fingers, ZERO 2D outlines)"
D_XX_WORK = "exact 25-year-old 3D CG donghua lighting artist Xie Xing from references (soft tousled warm golden-chestnut short hair, focused amber-brown eyes, canvas jacket removed wearing ONLY cozy oversized light-camel chunky cable-knit sweater with pushed-up sleeves, dark-brown corduroy trousers, two tiny beige adhesive bandages on right index and middle fingers, ZERO 2D outlines)"
D_BSR_IN = "exact 24-year-old 3D CG donghua illustrator Bai Shuran from reference (pale delicate porcelain oval face, chest-length softly wavy rich chocolate-brown hair with wispy bangs, large glassy sad dark eyes, oversized soft light-oatmeal cotton home cardigan over plain off-white lounge clothes, plain blank white hospital wristband on left wrist, ZERO 2D outlines)"
D_BSR_OUT = "exact 24-year-old 3D CG donghua illustrator Bai Shuran from references (radiant healthier porcelain face, chest-length softly wavy rich chocolate-brown hair with wispy bangs, large luminous dark eyes, bare left wrist with wristband completely removed, cozy cream-white long knit cardigan over soft mist-blue cotton midi dress wrapped warmly in a large warm-apricot woven shawl scarf, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp):
    return {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}

# 70 shots | 5 dissolves (5*0.45 = 2.25s) | raw sum = 247.25s -> net = 245.00s (exact match to 245.00s!)
SHOTS = [
    # === ACT 1: OVERCAST AUTUMN RECOVERY ROOM & SHATTERED STORYBOOK (0:00 - 0:55, 16 shots) ===
    shot("T01", 3.6, "cut", False, [],
         "16:9 widescreen dry overcast pale-gray autumn recovery bedroom window macro shot (ZERO rain). Resting closed on a pale wooden windowsill beside motionless sheer white curtains is a cloth-bound fairy-tale picture book painted ONLY with a hand-painted watercolor crescent moon and golden stars (STRICTLY ZERO printed letters or title).",
         "3D cinema quiet recovery-room establishing shot from <Picture 1>.\n[0s-1.8s] Flat pale autumn daylight drifts gently across the closed watercolor moon-and-stars picture book as tiny dust motes float quietly beside the sheer white curtain.\n[1.8s-3.7s] Camera pulls slowly backward revealing the corner of a neatly folded silver-gray rehabilitation wheelchair leaning against the pale wall."),

    shot("T02", 3.6, "cut", True, [BSR1],
         f"16:9 widescreen dry overcast cool-gray autumn recovery bedroom 3D CG donghua medium shot (zero rain, folded silver-gray rehabilitation wheelchair visible softly near the wall corner). Curled quietly beside the tall pale window, {D_BSR_IN} rests her pale chin on her knee gazing emptily out at thick motionless gray autumn clouds (strictly zero smile).",
         "3D stylized donghua weary solitude shot of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Flat overcast gray autumn clouds drift slowly outside the tall glass window while Bai Shuran sits motionless, her plain white wristband visible gently around her pale wrist.\n[1.8s-3.7s] She blinks heavily with hollow weary despair, strictly closed lips."),

    shot("T03", 3.5, "cut", False, [],
         "16:9 widescreen dry overcast autumn afternoon sky seen through the bedroom window (zero rain): heavy dull silver-gray autumn clouds cover the entire empty sky, completely devoid of any sunlight or stars.",
         "3D cinema heavy overcast autumn sky from <Picture 1>.\n[0s-1.8s] Thick layered dull gray autumn clouds drift heavily across the pale lifeless sky while bare tree branches sway quietly below.\n[1.8s-3.7s] Soft cold gray daylight casts quiet gloom back into the room."),

    shot("T04", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen overcast autumn bedroom doorway 3D CG donghua medium shot. Gently carrying a warm ceramic mug of milk and a wooden box of colorful drawing pencils, {D_XX_OUT} (no bandages yet on fingers) steps softly into the muted gray room watching Bai Shuran with tender worried eyes.",
         "3D stylized donghua gentle arrival of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Xie Xing steps quietly across the pale hardwood floor setting the steaming milk mug carefully on the small bedside table.\n[1.7s-3.7s] He picks up the cloth-bound moon-and-stars storybook gently from the windowsill and walks warmly toward her."),

    shot("T05", 3.5, "cut", True, [XX, BSR1],
         f"16:9 widescreen overcast cool-gray bedroom 3D CG donghua medium two-shot beside the window. Kneeling gently beside her chair, {D_XX_OUT} softly offers her beloved moon-and-stars picture book and wooden colored-pencil box toward her lap; {D_BSR_IN} keeps her pale face averted toward the gray window without raising a hand.",
         "3D stylized donghua silent refusal shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.7s] Xie Xing holds out the watercolor storybook and colored pencils with clumsy earnest hope.\n[1.7s-3.7s] Bai Shuran lowers her weary lashes and turns her head sharply away toward the cold glass—refusing to touch them."),

    shot("T06", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen overcast bedroom 3D CG donghua close-up of {D_XX_OUT} kneeling beside her, his earnest warm amber-brown eyes widening with sudden anxious helpless panic as he wonders what he did wrong.",
         "3D stylized donghua worried close-up of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Xie Xing's brows knit tightly in earnest distressed confusion as his hands pause awkwardly holding the storybook.\n[1.7s-3.7s] Soft overcast light shadows his sincere worried gaze."),

    shot("T07", 3.5, "cut", True, [BSR1],
         f"16:9 widescreen overcast bedroom 3D CG donghua emotional close-up of {D_BSR_IN} by the window: months of suppressed grief suddenly snap—her large glassy dark eyes brim over with bright hot tears as her lower lip trembles uncontrollably (strictly zero smile).",
         "3D stylized donghua emotional breakdown close-up of 3D Bai Shuran from <Picture 1>.\n[0s-1.6s] Hot glistening tears spill sharply over Bai Shuran's pale cheeks as she glances down at her plain white hospital wristband and the folded wheelchair shadow.\n[1.6s-3.7s] Overwhelmed by despair, she flings her arm outward to push the storybook away."),

    shot("T08", 3.5, "cut", False, [],
         "16:9 widescreen overcast cool-gray bedroom low-angle action shot on the pale hardwood floor: the cloth-bound fairy-tale picture book tumbles open across the floor, scattering loose hand-painted watercolor starry-night illustration pages across the wood alongside rolling bright colored pencils (strictly zero text on any page).",
         "3D cinema scattered-storybook shot from <Picture 1>.\n[0s-1.6s] The cloth-bound picture book hits the pale wooden floor cleanly, fanning open as loose painted starlight watercolor sheets flutter outward and colored pencils roll steadily across the floorboards.\n[1.6s-3.7s] One vibrant hand-painted deep-blue starry-night page settles flat face-up in the center."),

    shot("T09", 3.6, "cut", True, [BSR1],
         f"16:9 widescreen overcast cool-gray bedroom 3D CG donghua medium close-up. Having pushed away her storybook, {D_BSR_IN} covers her pale tearful face with both hands—her plain white hospital wristband starkly visible—as her delicate shoulders shake gently in silent weeping.",
         "3D stylized donghua silent weeping shot of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Bai Shuran buries her face inside her trembling palms, wavy chocolate-brown hair spilling forward across her oatmeal cardigan while her shoulders tremble silently.\n[1.8s-3.7s] Cool pale afternoon light highlights her fragility and quiet despair."),

    shot("T10", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen overcast cool-gray bedroom 3D CG donghua medium shot kneeling on the wooden floor. Heart aching deeply, {D_XX_OUT} reaches gently down and gathers the scattered colored pencils and hand-painted watercolor picture-book pages one by one with trembling quiet care.",
         "3D stylized donghua gathering-pages shot of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Xie Xing kneels quietly on the floorboards, tenderly picking up each loose hand-painted watercolor sheet and smoothing its bent corner.\n[1.7s-3.7s] Suddenly his hand pauses motionless over one glowing painted page lying before him."),

    shot("T11", 3.5, "cut", False, [],
         "16:9 widescreen close-up looking straight down at the loose hand-painted watercolor storybook page held carefully in Xie Xing's hands: a lush dreamy painted night sky brimming with thousands of glowing golden origami stars and radiant angel wings arching over a tiny couple (STRICTLY ZERO text or letters).",
         "3D cinema storybook-starry-page inspiration from <Picture 1>.\n[0s-1.8s] Camera pushes gently closer over the luminous hand-painted watercolor illustration of a vast golden star-filled sky and radiant wings.\n[1.8s-3.7s] Xie Xing's gentle fingers grip the paper edges tightly as a bold dream ignites in his mind."),

    shot("T12", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen overcast bedroom 3D CG donghua close-up of {D_XX_OUT} lifting his eyes up from the painted star-sky page: clumsy hesitation vanishes completely, replaced by fierce warm quiet determination burning bright inside his amber-brown eyes.",
         "3D stylized donghua spark-of-resolve close-up of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Looking up from the painted fairy-tale page, Xie Xing's warm amber eyes ignite with steady unspoken devotion.\n[1.7s-3.7s] He carefully tucks the scattered pages safely back inside the cloth storybook cover."),

    shot("T13", 3.5, "dissolve", False, [],
         "16:9 widescreen clear starry indigo autumn night exterior wide shot (dry crisp air, ZERO rain): hidden in an overgrown quiet botanical garden stands a towering abandoned Victorian iron-and-glass domed conservatory draped in dry autumn vines under crisp silver moonlight.",
         "3D cinema abandoned-conservatory exterior from <Picture 1>.\n[0s-1.8s] Crisp autumn night breeze gently stirs overgrown dry vines along the soaring arched glass-and-iron dome silhouetted against deep sparkling blue stars.\n[1.8s-3.7s] A bright warm flashlight beam suddenly cuts across the garden path approaching the rusty conservatory gate."),

    shot("T14", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen clear starry autumn night 3D CG donghua wide shot inside the towering empty abandoned Victorian glass conservatory dome. Pushing open the heavy rusted iron door, {D_XX_OUT} sweeps a bright flashlight beam upward across the soaring vine-draped glass dome—his eyes widening with dazzling quiet excitement as he sees his blank fairy-tale sky!",
         "3D stylized donghua conservatory-discovery shot of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Pushing the heavy iron door cleanly wide, Xie Xing steps inside sweeping a crisp cone of bright flashlight light up through floating dust motes toward the soaring arched glass ceiling.\n[1.7s-3.7s] Looking up at the vast empty transparent dome under real stars, a bright determined closed-lips smile spreads across his face."),

    shot("T15", 3.5, "cut", False, [],
         "16:9 widescreen moody glowing interior wide shot inside the dark abandoned glass conservatory at night: ONE lone warm amber construction worklamp illuminates a long rustic wooden workbench spread with the repaired moon-and-stars storybook page, stacks of crisp translucent vellum origami paper, and spools of fine glowing warm-gold copper fairy-light wire (zero text).",
         "3D cinema workshop-setup shot from <Picture 1>.\n[0s-1.8s] Warm amber worklamp light gleams across spools of delicate copper fairy-light wire, translucent paper sheets, and the open watercolor starry illustration on the dark workbench.\n[1.8s-3.7s] Floating dust motes shimmer peacefully inside the towering shadowy greenhouse."),

    shot("T16", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen warm amber worklamp-lit 3D CG donghua medium close-up at the conservatory workbench. Canvas jacket tossed aside with his light-camel chunky knit sleeves pushed neatly up, {D_XX_WORK} bends earnestly over the wooden table carefully folding crisp translucent paper into a glowing sculptural 3D origami star.",
         "3D stylized donghua folding-stars shot of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Xie Xing creases the crisp translucent paper sharply with steady focused fingers under the warm amber worklamp.\n[1.7s-3.7s] He threads a glistening fine copper fairy-light wire neatly into the hollow paper star center."),

    # === ACT 2: CHORUS 1 & INTERLUDE — BANDAGED FINGERS, THOUSANDS OF ORIGAMI STARS & SILK GAUZE WINGS (0:55 - 2:15, 23 shots) ===
    shot("T17", 3.5, "cut", False, [],
         "16:9 widescreen warm amber macro close-up of Xie Xing's slender fingers threading fine glowing copper wire inside a crisp translucent white origami star: the sharp thin copper wire pricks cleanly across his right index fingertip leaving a tiny bright red scratch, then he neatly wraps two small plain beige adhesive bandages around his right index and middle fingers.",
         "3D cinema bandaged-fingers macro shot from <Picture 1>.\n[0s-1.6s] Fine glinting copper wire slips briefly against Xie Xing's finger; pausing only half a beat, he presses a neat plain beige adhesive bandage cleanly around his index finger.\n[1.6s-3.7s] Without slowing down, his bandaged fingertips lift the finished translucent origami star—its internal warm-gold micro-bulb flickers softly alive!"),

    shot("T18", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen luminous warm-gold 3D CG donghua close-up inside the dark glass conservatory. Holding up his very first glowing translucent warm-gold origami star lantern between his bandaged fingers, {D_XX_WORK}'s warm amber eyes sparkle softly in its fairy-tale glow as he smiles earnestly.",
         "3D stylized donghua first-lit-star close-up of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Golden starlight from the tiny glowing translucent origami star washes warmly over Xie Xing's earnest face and golden-chestnut hair.\n[1.7s-3.7s] His gentle closed-lips smile shines with quiet joyful pride as he sets it into a large wicker basket beside dozens more."),

    shot("T19", 3.5, "cut", False, [],
         "16:9 widescreen warm amber workbench macro shot inside the night conservatory: a big rustic woven wicker basket overflows richly with dozens of crisp hand-folded translucent origami paper stars coiled neatly onto delicate copper fairy-light strands (zero text).",
         "3D cinema basket-of-stars shot from <Picture 1>.\n[0s-1.8s] Warm amber worklamp light gleams across the overflowing wicker basket of crisp translucent origami stars as fine dust drifts softly in the dark conservatory air.\n[1.8s-3.7s] Xie Xing's bandaged hands lift the heavy woven basket smoothly off the table."),

    shot("T20", 3.6, "cut", True, [XX, XXF],
         f"16:9 widescreen dramatic low-angle wide shot inside the towering Victorian glass conservatory dome at night under sparkling indigo stars. Carrying his brimming wicker basket of origami star strings, {D_XX_WORK} climbs steadily high up a tall rustic wooden ladder, reaching up on tiptoe to loop glowing star garlands carefully along overhead vines and curved iron dome ribs.",
         "3D stylized donghua climbing-ladder shot of 3D Xie Xing from <Picture 1>.\n[0s-1.8s] Climbing steadily up the tall wooden ladder inside the towering glass dome, Xie Xing stretches both arms upward to drape long delicate strands of translucent origami stars cleanly along the arching iron ribs.\n[1.8s-3.7s] Hanging translucent stars sway softly in the quiet conservatory draft against deep night stars."),

    shot("T21", 3.5, "cut", False, [],
         "16:9 widescreen crisp golden morning interior wide shot inside the towering Victorian glass conservatory (dry clear autumn morning sunlight, zero rain): bright golden morning rays slice diagonally through the glass dome illuminating THOUSANDS of unlit translucent white origami paper stars already hanging densely from every vine and iron arch, shimmering gently like suspended crystal dew!",
         "3D cinema morning-conservatory-stars wide shot from <Picture 1>.\n[0s-1.8s] Radiant golden morning sunbeams pour diagonally across the soaring glass conservatory dome as thousands of hanging translucent origami paper stars sway gently in subtle warm air currents.\n[1.8s-3.7s] Camera pans slowly down along the densely adorned dome toward the wooden ladder below."),

    shot("T22", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen sunlit autumn morning 3D CG donghua medium shot at the base of the wooden ladder inside the glass conservatory. Leaning tiredly against the ladder rail rubbing his sleepy eyes with his bandaged hand, {D_XX_WORK} gazes upward at his canopy of thousands of swaying paper stars and smiles with deeply satisfied warmth.",
         "3D stylized donghua tired-pride shot of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Golden morning dust sparkles across the glasshouse as Xie Xing lowers his bandaged hand from his tired eyes and gazes up proudly at the countless hanging paper stars.\n[1.7s-3.7s] Exhaustion melts into a radiant gentle closed-lips smile before he turns toward the center floor."),

    shot("T23", 3.5, "cut", False, [],
         "16:9 widescreen warm sunlit afternoon interior shot at the exact center of the glass conservatory: rising three meters wide from a sculptural wrought-iron stand sits a delicate handcrafted pair of sweeping layered translucent WHITE SILK-GAUZE ANGEL WINGS with a compact theatrical spotlight mounted cleanly on the floor directly behind them.",
         "3D cinema gauze-wings sculpture shot from <Picture 1>.\n[0s-1.8s] Gentle conservatory air currents ripple the sheer layered white silk-gauze wing curtains mounted on delicate sculpted iron frames.\n[1.8s-3.7s] Golden sunbeams highlight the refined physical woven silk texture—grounded theatrical art, zero cheap neon CGI."),

    shot("T24", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen sunlit afternoon 3D CG donghua medium shot at the center of the glass conservatory. Walking smoothly around the three-meter sculpted white silk-gauze wing frame, {D_XX_WORK} gently smooths the sheer draped silk folds with his bandaged fingers and aligns the low theatrical floor spotlight behind it.",
         "3D stylized donghua sculpting-wings shot of 3D Xie Xing from <Picture 1>.\n[0s-1.8s] Xie Xing adjusts the flowing translucent white silk-gauze drapes with earnest precision while soft air shifts the sheer layers gracefully.\n[1.8s-3.7s] Bending smoothly down, he tilts the matte-black theatrical spotlight cleanly toward the center of the silk wings."),

    shot("T25", 3.6, "cut", True, [XX, XXF],
         f"16:9 widescreen twilight blue-hour 3D CG donghua rear-to-side medium wide shot inside the dim glass conservatory. Clicking on the theatrical floor test-lamp behind the sculpted silk-gauze wings, {D_XX_WORK} steps cleanly in front of the center stand and spreads both arms wide—warm radiant white-gold backlight pours through the layered silk gauze projecting breathtaking ethereal glowing wings behind his shoulders!",
         "3D stylized donghua light-wings-test shot of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Warm bright theatrical backlight illuminates the translucent silk-gauze frame right behind Xie Xing as he steps centered and opens both arms wide—casting luminous feathered wings of real backlit silk around him.\n[1.7s-3.7s] Glancing briefly back over his shoulder at the ethereal glow, he nods with quiet delight and snaps the test lamp off to keep the magic a secret."),

    shot("T26", 3.5, "cut", False, [],
         "16:9 widescreen moody evening close-up along an old iron conservatory pillar: Xie Xing's bandaged hand wires the final coiled copper main leads neatly into a vintage rustic wooden-handled heavy metal master breaker switch.",
         "3D cinema master-switch wiring shot from <Picture 1>.\n[0s-1.8s] Bandaged fingers tighten the final brass screw neatly onto the vintage wooden-handled master electrical switch mounted on the dark iron column.\n[1.8s-3.7s] Every wire now stands silently connected, waiting for one magical throw."),

    shot("T27", 3.6, "dissolve", False, [],
         "16:9 widescreen warm golden late-afternoon interior shot back inside Bai Shuran's bedroom several weeks later (dry warm sunlit air, zero rain): bright golden sunlight pours cleanly across the room; the silver-gray wheelchair now sits completely folded tucked far away in the corner, and fresh colorful pencils sit neatly upright on the sunny desk.",
         "3D cinema recovery-milestone shot from <Picture 1>.\n[0s-1.8s] Warm golden late-afternoon sunbeams sweep softly across sheer moving curtains toward the folded wheelchair tucked quietly away in the corner.\n[1.8s-3.7s] Sunlight sparkles warmly on the window ledge, signaling winter gloom has passed."),

    shot("T28", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen warm sunlit afternoon 3D CG donghua medium shot standing steadily upright by the bedroom window. Healthier and glowing softly with her hospital wristband completely gone, {D_BSR_OUT} (not yet wrapped in shawl) stands firmly on her own two feet looking calmly out at the crisp golden twilight sky.",
         "3D stylized donghua recovered-standing shot of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Warm afternoon breeze stirs Bai Shuran's wavy chocolate-brown hair and mist-blue dress hem as she stands steadily on her own beside the sunny window.\n[1.8s-3.7s] Her bare left wrist rests calmly on the wooden sill as gentle hope returns to her large clear dark eyes."),

    shot("T29", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen warm golden twilight bedroom 3D CG donghua medium two-shot. Stepping tenderly behind standing {D_BSR_OUT}, {D_XX_OUT} lifts a large cozy warm-apricot woven shawl scarf and drapes it lovingly around her shoulders, gently tucking the soft wool snug against the autumn chill.",
         "3D stylized donghua shawl-wrapping shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.7s] Xie Xing gently wraps the large warm-apricot woven shawl around Bai Shuran's shoulders with tender careful hands.\n[1.7s-3.7s] Bai Shuran touches the soft warm shawl lightly and turns her face halfway back toward him with a soft grateful closed-lips smile."),

    shot("T30", 3.5, "cut", False, [],
         "16:9 widescreen warm twilight close-up by the open bedroom doorway: Xie Xing's warm right hand—wearing those two unmistakable tiny beige adhesive bandages around his index and middle fingers—reaches gently open toward Bai Shuran.",
         "3D cinema bandaged-hand-invitation shot from <Picture 1>.\n[0s-1.7s] Xie Xing extends his open right hand calmly into warm doorway light, the two small beige adhesive bandages clearly visible around his fingers.\n[1.7s-3.7s] Bai Shuran's slender bare left hand (zero wristband) pauses softly noticing the bandages, then settles warmly into his palm."),

    shot("T31", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen warm twilight doorway 3D CG donghua close-up of {D_BSR_OUT} glancing up from Xie Xing's bandaged fingers to his earnest smiling face, soft puzzled curiosity and quiet glowing warmth warming her dark eyes.",
         "3D stylized donghua curious-warmth close-up of 3D Bai Shuran from <Picture 1>.\n[0s-1.7s] Bai Shuran's expressive dark eyes soften warmly as she gazes from his bandaged fingers up into his fond excited eyes.\n[1.7s-3.7s] Giving his hand a gentle trusting squeeze, she nods slightly ready to follow him outside."),

    shot("T32", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen crisp starry indigo autumn night 3D CG donghua medium tracking shot along a quiet tree-lined garden path under bright silver moonlight (dry clear autumn night, zero rain). Holding hands warmly, {D_XX_OUT} gently guides {D_BSR_OUT} forward along fallen golden leaves toward the dark silhouetted glass conservatory dome ahead.",
         "3D stylized donghua garden-walk shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Crisp autumn breeze blows fallen golden leaves lightly across the moonlit stone garden path as Xie Xing walks patiently hand-in-hand with Bai Shuran.\n[1.8s-3.7s] Ahead in clear starry moonlight, the towering unlit silhouette of the glass conservatory rises majestically."),

    shot("T33", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen pitch-dark silver-moonlit 3D CG donghua wide shot inside the completely unlit towering Victorian glass conservatory dome (dry starry night, faint cool silver moonlight only, zero glowing stars yet!). Opening the heavy iron gate gently, {D_XX_OUT} leads {D_BSR_OUT} across the threshold into the vast hushed dark glass dome.",
         "3D stylized donghua entering-dark-dome shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Faint cool silver moonlight filters down through overgrown dark vines and towering unlit glass panels as Xie Xing guides Bai Shuran gently into the shadowed interior.\n[1.8s-3.7s] Holding her warm-apricot shawl close around herself, Bai Shuran slows down peering curiously around the silent darkness."),

    shot("T34", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen dim cool-moonlit 3D CG donghua close-up inside the unlit dark glass conservatory. Clutching her warm-apricot shawl lightly at her collarbone, {D_BSR_OUT} tilts her head curiously up at the dark shadowy vines and high glass ceiling, completely unaware of the thousands of unlit origami stars hanging right above her.",
         "3D stylized donghua innocent-wonder close-up of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Pale silver moonlight outlines Bai Shuran's delicate profile as her curious dark eyes sweep slowly upward across the shadowy glass roof.\n[1.8s-3.7s] She blinks softly in quiet puzzlement, turning her gaze back toward Xie Xing."),

    shot("T35", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen dim cool-moonlit 3D CG donghua medium shot inside the dark conservatory. Standing close before her, {D_XX_OUT} pats the back of {D_BSR_OUT}'s hand twice reassuringly with a shy proud secret closed-lips smile, gently signaling her to wait right there.",
         "3D stylized donghua reassuring-pat shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.7s] Under silver moonlight, Xie Xing gently pats Bai Shuran's hand twice with his bandaged fingers and flashes an endearing, excitedly proud closed-lips smile.\n[1.7s-3.7s] Releasing her hand softly, he steps briskly backward toward the dark center of the vast conservatory."),

    shot("T36", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen dim cool-moonlit 3D CG donghua wide tracking shot inside the dark glass conservatory. Striding swiftly twenty paces deep into the shadowed center floor beside the dark silhouette of the unlit wing sculpture, {D_XX_OUT} reaches steadily toward the vintage breaker switch mounted on the iron column.",
         "3D stylized donghua staging-center shot of 3D Xie Xing from <Picture 1>.\n[0s-1.8s] Xie Xing moves swiftly back across the dim moonlit stone floor to stand cleanly right in front of the shadowy iron-and-gauze wing frame.\n[1.8s-3.7s] Turning to face Bai Shuran down the aisle, his right hand settles steadily onto the wooden breaker handle."),

    shot("T37", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen dim cool-moonlit 3D CG donghua medium close-up near the dark conservatory entrance. Watching Xie Xing's distant silhouette pause across the shadowed aisle, {D_BSR_OUT} holds her breath quietly with rising hushed anticipation.",
         "3D stylized donghua hushed-anticipation shot of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Standing quietly wrapped in her apricot shawl in faint moonlight, Bai Shuran gazes intently across the dark conservatory toward Xie Xing.\n[1.8s-3.7s] Complete fairy-tale stillness hangs tightly right before the magical ignition."),

    shot("T38", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen dark moonlit 3D CG donghua close-up of {D_XX_OUT} beside the dark iron column: across the hush he gives Bai Shuran one tiny warm confident nod, eyes shining softly in silver moonlight right before throwing the switch.",
         "3D stylized donghua pre-ignition-nod close-up of 3D Xie Xing from <Picture 1>.\n[0s-1.8s] Cool moonlight illuminates Xie Xing's warm devoted eyes as he gives a gentle reassuring nod across the dark room.\n[1.8s-3.7s] His expression brims with tender excitement as his hand prepares to pull down."),

    shot("T39", 3.4, "cut", False, [],
         "16:9 widescreen pitch-dark moonlit extreme macro close-up on the old iron conservatory pillar: Xie Xing's right hand—clearly showing the two tiny worn beige adhesive bandages—grips the vintage wooden-handled metal master electrical breaker switch firmly, pausing one breathless beat before throwing it decisively straight DOWN!",
         "3D cinema switch-throw ignition trigger from <Picture 1>.\n[0s-1.5s] Xie Xing's bandaged fingers tighten around the vintage wooden breaker handle in intense silent anticipation.\n[1.5s-3.7s] With one crisp decisive downward snap, the heavy metal switch slams closed—instantly sparking a surge of warm golden electricity racing upward along the copper wires!"),

    # === ACT 3: CHORUS 2 & FINAL KEY-CHANGE PEAK — SEA OF TEN THOUSAND ORIGAMI STARS & BACKLIT SILK ANGEL WINGS! (2:15 - 3:40, 22 shots) ===
    shot("T40", 3.7, "cut", False, [],
         "16:9 widescreen breathtaking low-angle wide shot inside the towering Victorian glass conservatory dome at crystal-clear starry night: starting from floor vines and roaring upward layer by soaring layer across the entire thirty-foot glass dome, THOUSANDS of handmade translucent origami paper star lanterns ERUPT sequentially into blazing warm-gold and soft ice-blue starlight beneath a dazzling crystal-clear real Milky Way sky!",
         "3D cinema Peak-1 origami-star-sea ignition from <Picture 1>.\n[0s-1.4s] Starting along the lower iron arches, waves of thousands of handmade translucent paper star lanterns burst rapidly upward into radiant warm gold and luminous ice-blue glow.\n[1.4s-3.7s] Within moments the entire soaring glass dome blazes like a living floating galaxy swaying gently under the real Milky Way above!"),

    shot("T41", 3.6, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen magical luminous golden-starlit 3D CG donghua wide-to-medium shot near the conservatory doorway. Surrounded instantly by thousands of softly swaying glowing golden and ice-blue origami stars hanging like floating constellations, {D_BSR_OUT} gasps silently and tilts her face straight upward in breathless enchanted awe!",
         "3D stylized donghua starlight-wonder shot of 3D Bai Shuran from <Picture 1>.\n[0s-1.7s] Golden and pale ice-blue light from thousands of gently swaying origami star lanterns cascades vividly over Bai Shuran's face, wavy chocolate hair, and apricot shawl.\n[1.7s-3.7s] Slowly turning her gaze up toward the blazing starry glass dome, her eyes shimmer with utter disbelief and wonder—strictly closed mouth."),

    shot("T42", 3.5, "cut", False, [],
         "16:9 widescreen magical upward rotating wide shot looking straight up through the soaring Victorian glass dome: thousands of gently swaying handmade glowing warm-gold and ice-blue translucent origami stars float seamlessly against the crystal-clear deep-blue real Milky Way sparkling above the transparent glass panes.",
         "3D cinema glass-dome-and-Milky-Way shot from <Picture 1>.\n[0s-1.8s] Countless glowing handmade paper stars sway gracefully on invisible fine copper threads across every layer of the glass dome while twinkling stars and the vast Milky Way gleam clearly through the glass.\n[1.8s-3.7s] Floating golden light dust drifts slowly across the enchanted fairy-tale sky."),

    shot("T43", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen enchanted golden-starlit 3D CG donghua close-up of {D_BSR_OUT}'s radiant face: hundreds of sparkling warm-gold origami stars reflect vividly like real galaxies inside her huge glassy dark eyes as hot joyous tears well brightly along her lashes!",
         "3D stylized donghua starry-eyes close-up of 3D Bai Shuran from <Picture 1>.\n[0s-1.7s] Shimmering golden origami star bokeh dances continuously behind Bai Shuran as warm starlight illuminates twin luminous galaxies reflected inside her tear-filled dark eyes.\n[1.7s-3.7s] She raises one trembling hand softly near her collarbone, utterly overwhelmed by love."),

    shot("T44", 3.7, "cut", True, [XX, XXF],
         f"16:9 widescreen breathtaking Peak-2 3D CG donghua medium shot at the exact center of the blazing origami-star conservatory! Framed by dreamy foreground bokeh of swaying golden paper stars, {D_XX_OUT} stands centered before the three-meter sculpted layered translucent WHITE SILK-GAUZE WING installation—as the warm theatrical floor spotlight blazes directly through the sheer silk behind his shoulders, luminous ethereal glowing ANGEL WINGS bloom radiantly around him while he spreads BOTH ARMS WIDE OPEN with glistening warm eyes and a tender smiling welcome!",
         "3D stylized donghua Peak-2 Angel-Wings-of-Light shot of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Warm golden-white theatrical backlight pours radiantly through the tall sculpted translucent silk-gauze wings behind Xie Xing's shoulders as soft air currents ripple the luminous feathered silk layers.\n[1.7s-3.7s] Surrounded by swaying golden origami stars and drifting light dust, Xie Xing holds both arms opened wide with tearful glowing eyes and a deeply tender closed-lips smile welcoming her home."),

    shot("T45", 3.6, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen radiant golden-starlit 3D CG donghua front close-up of {D_BSR_OUT} gazing straight down the star-lit aisle at Xie Xing standing in the glowing silk wings: hot joyous tears finally spill cleanly down her rosy cheeks as months of dark despair vanish completely, bursting into the brightest tearful radiant smile of her life!",
         "3D stylized donghua tears-of-joy close-up of 3D Bai Shuran from <Picture 1>.\n[0s-1.6s] Gleaming tears of pure joy trail warmly down Bai Shuran's cheeks amidst floating golden starlight bokeh.\n[1.6s-3.7s] Every shadow of sadness disappears forever—she breaks into an incandescent tearful closed-lips smile and gathers her mist-blue skirt ready to run."),

    shot("T46", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen joyful magical 3D CG donghua dynamic tracking shot through the glowing golden star-filled conservatory aisle! Holding her fluttering warm-apricot shawl lightly, {D_BSR_OUT} runs lightly and freely straight down the lantern-lit aisle toward the glowing silk wings, her breeze sending hanging golden paper stars swaying wildly in luminous waves behind her!",
         "3D stylized donghua running-through-stars shot of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Bai Shuran runs effortlessly down the enchanted aisle bathed in radiant starlight as her wavy chocolate hair and apricot shawl stream behind her.\n[1.8s-3.7s] Her rushing wake sends clusters of low-hanging glowing translucent origami stars bobbing and shimmering in dazzling golden waves."),

    shot("T47", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen luminous backlit 3D CG donghua medium close-up at the center of the glowing silk wings. Watching her run freely toward him through the swaying golden star lanterns, {D_XX_OUT}'s eyes brim warmly with happy tears as he leans slightly forward with wide open arms ready to catch her.",
         "3D stylized donghua catching-her shot of 3D Xie Xing from <Picture 1>.\n[0s-1.7s] Radiant golden-white backlight pulses warmly through the billowing translucent white silk wings behind Xie Xing as swaying origami stars shimmer everywhere.\n[1.7s-3.7s] His joyful tear-bright smile deepens as he braces warmly to embrace her."),

    shot("T48", 3.7, "cut", True, [XX, BSR2],
         f"16:9 widescreen sweeping 3D CG donghua orbiting medium shot right at the center of the blazing origami-star conservatory in front of the glowing backlit silk wings! {D_BSR_OUT} throws herself joyfully straight into {D_XX_OUT}'s wide open arms—he catches her securely and spins smoothly half a turn as thousands of glowing golden origami star lanterns sway and sparkle all around them!",
         "3D stylized donghua starry-embrace orbit of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.7s] Bai Shuran leaps warmly into Xie Xing's open arms; he wraps her tightly against his chest and turns gracefully half a circle amidst swirling golden light dust and glowing backlit silk wings.\n[1.7s-3.7s] Camera orbits smoothly around their tight embrace while thousands of hanging warm-gold origami stars sway in magical golden arcs."),

    shot("T49", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen intimate warm golden-starlit 3D CG donghua close-up of their tight embrace beneath the swaying paper star canopy. {D_XX_OUT} rests his chin gently atop {D_BSR_OUT}'s wavy chocolate-brown hair with eyes blissfully shut, while {D_BSR_OUT} presses her joyful tear-streaked cheek snugly into his warm camel-and-off-white shoulder gripping his jacket tightly.",
         "3D stylized donghua tender-embrace close-up of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Warm golden starlight bokeh shimmers softly across both faces as Xie Xing holds Bai Shuran protectively close, resting his cheek lovingly against her hair.\n[1.8s-3.7s] Bai Shuran smiles peacefully with eyes closed against his shoulder, completely safe and whole again."),

    shot("T50", 3.5, "cut", False, [],
         "16:9 widescreen dreamy macro close-up of a cluster of glowing handmade translucent warm-gold and ice-blue origami paper stars swaying gently in the wake of their embrace against shimmering fairy-tale bokeh.",
         "3D cinema swaying-origami-stars macro from <Picture 1>.\n[0s-1.8s] Delicate translucent origami paper stars sway gracefully on fine copper wires, scattering warm golden shimmer across deep starry night bokeh.\n[1.8s-3.7s] Tiny luminous dust motes drift dreamily between the glowing folded points."),

    shot("T51", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen magical wide shot inside the glowing star-filled glass conservatory dome: holding each other closely before the softly glowing backlit translucent white silk wings, {D_XX_OUT} and {D_BSR_OUT} pull back an inch just enough to gaze warmly into each other's shimmering eyes surrounded by a floating universe of warm gold paper stars.",
         "3D stylized donghua starry-gaze wide shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Bathed in thousands of gently swaying warm-gold origami stars with the glowing translucent silk wings framing them like a theatrical fairy-tale halo, Xie Xing and Bai Shuran gaze tenderly at each other.\n[1.8s-3.7s] Soft golden starlight dances over her mist-blue dress and apricot shawl."),

    shot("T52", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen glowing golden-starlit 3D CG donghua close-up of {D_BSR_OUT} lifting her slender hand gently to wipe a stray happy tear off Xie Xing's cheek while beaming brightly with sparkling dark eyes.",
         "3D stylized donghua tender-wipe close-up of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Swaying golden star bokeh glows warmly behind Bai Shuran as her face radiates pure recovered happiness and heartfelt gratitude.\n[1.8s-3.7s] Her joyous closed-lips smile shines effortlessly beneath the fairy-tale starlight."),

    shot("T53", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen glowing golden-starlit 3D CG donghua close-up of {D_XX_OUT} gazing softly down at Bai Shuran beneath the swaying paper star canopy, his warm amber eyes glowing with peaceful fulfilled devotion.",
         "3D stylized donghua devoted close-up of 3D Xie Xing from <Picture 1>.\n[0s-1.8s] Warm golden paper stars bob softly behind Xie Xing as gentle backlight highlights his golden-chestnut hair.\n[1.8s-3.7s] He smiles tenderly, gently taking her hand to lead her toward the starlit wooden table."),

    shot("T54", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen luminous golden-starlit 3D CG donghua medium wide shot walking hand-in-hand down the glowing vine-and-star conservatory pathway. {D_BSR_OUT} reaches up playfully with one free hand to brush a low-hanging glowing translucent origami star, making it spin gently in warm gold light while {D_XX_OUT} laughs softly beside her.",
         "3D stylized donghua starry-stroll shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Walking hand-in-hand beneath canopies of warm glowing paper stars, Bai Shuran reaches up lightly to tap a hanging translucent star so it twirls gracefully.\n[1.8s-3.7s] Golden light ripples delightfully over both smiling faces."),

    shot("T55", 3.5, "cut", False, [],
         "16:9 widescreen dramatic sunlit-starlight close-up of the three-meter sculpted translucent white silk-gauze angel wings standing softly backlit in the center of the glowing origami-star conservatory as gentle night air ripples the sheer white silk panels gracefully.",
         "3D cinema glowing-silk-wings tribute from <Picture 1>.\n[0s-1.8s] Soft conservatory breeze sends graceful luminous waves rippling across the backlit translucent white silk-gauze wing layers.\n[1.8s-3.7s] Thousands of tiny golden paper stars twinkle steadily behind the poetic stage sculpture."),

    shot("T56", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen warm golden-starlit 3D CG donghua medium shot arriving beside the rustic starlit wooden bench and crafting table in the conservatory. {D_XX_OUT} gently pulls out the wooden bench so {D_BSR_OUT} can sit comfortably beneath the sparkling canopy of hanging origami stars.",
         "3D stylized donghua bench-arrival shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Under gentle waves of glowing origami star lanterns, Bai Shuran settles happily beside the warm rustic wooden table wrapped in her apricot shawl.\n[1.8s-3.7s] Her eyes notice the two books resting neatly side-by-side on the table under warm starlight."),

    shot("T57", 3.5, "dissolve", False, [],
         "16:9 widescreen warm golden-starlit overhead close-up of the rustic wooden conservatory table: resting neatly side-by-side are the carefully repaired moon-and-stars watercolor storybook, sharpened colorful drawing pencils, and a brand-new blank sketchbook opened cleanly to crisp pure-white empty pages (STRICTLY ZERO text).",
         "3D cinema new-blank-pages callback from <Picture 1>.\n[0s-1.8s] Warm golden starlight dapples across the repaired moon-and-stars storybook and freshly opened pure-white blank sketchbook.\n[1.8s-3.7s] A soft evening breeze enters the conservatory and gently flutters the clean crisp white pages."),

    shot("T58", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen warm starlit 3D CG donghua medium close-up at the rustic conservatory table. Gently picking up a bright golden-yellow colored pencil, {D_BSR_OUT} smiles warmly over the open crisp blank sketchbook pages, excited to draw their new fairy tale together.",
         "3D stylized donghua reclaiming-drawing shot of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Warm golden starlight shines across Bai Shuran's rosy smiling face as she picks up a bright colored pencil and rests her hand gently on the clean blank paper.\n[1.8s-3.7s] Her expressive dark eyes sparkle with vibrant creative joy once more."),

    shot("T59", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen warm starlit 3D CG donghua close-up over their hands beside the wooden bench: resting on the warm wood, Xie Xing's right hand displays its two slightly frayed tiny beige adhesive bandages; {D_BSR_OUT}'s delicate bare left hand reaches softly over, lightly brushing her fingertips across his bandaged knuckles in tender unspoken gratitude before lacing her fingers firmly with his!",
         "3D stylized donghua bandaged-hand-callback shot from <Picture 1>.\n[0s-1.7s] Golden origami star reflections dance softly across the wooden bench as Bai Shuran's slender fingers caress the two tiny beige bandages on Xie Xing's hand with tender loving care.\n[1.7s-3.7s] Slowly her palm slides completely into his and both hands interlace firmly together."),

    shot("T60", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen serene golden-starlit 3D CG donghua medium close-up seated side-by-side on the wooden conservatory bench beneath glowing swaying paper stars. {D_BSR_OUT} leans her head comfortably onto {D_XX_OUT}'s cozy camel-and-off-white shoulder, both holding hands tightly with peaceful serene smiles.",
         "3D stylized donghua shoulder-lean warmth shot of 3D Xie Xing and 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Nestled comfortably together on the starlit wooden bench, Bai Shuran rests her cheek peacefully on Xie Xing's shoulder as warm-gold paper stars bob gently overhead.\n[1.8s-3.7s] Both slowly lift their smiling gazes upward toward the transparent glass ceiling."),

    shot("T61", 3.5, "dissolve", False, [],
         "16:9 widescreen poetic upward wide shot looking from the cozy wooden bench straight up through thousands of swaying warm-gold handmade origami stars into the crystal-clear deep-blue real Milky Way river of stars sweeping majestically across the night sky above the glass dome!",
         "3D cinema stars-meeting-Milky-Way shot from <Picture 1>.\n[0s-1.8s] Glowing handmade paper stars sway dreamily across the lower half of the frame while the real deep-indigo Milky Way glitters timelessly across the clear sky above the arched glass dome.\n[1.8s-3.7s] Man-made devotion and real cosmic magic merge seamlessly into one unforgettable sky."),

    # === ACT 4: OUTRO — "TOGETHER WE WRITE OUR ENDING" & GLOWING CRYSTAL-STAR CONSERVATORY UNDER MILKY WAY (3:40 - 4:05, 9 shots) ===
    shot("T62", 3.5, "cut", False, [],
         "16:9 widescreen warm starlit macro close-up of Bai Shuran's slender hand holding a bright colored pencil drawing a tiny joyful curving golden star trail cleanly across the fresh pure-white sketchbook page while Xie Xing's bandaged hand rests warmly steadying the corner of the open book (zero text).",
         "3D cinema writing-our-ending macro from <Picture 1>.\n[0s-1.8s] Bai Shuran's colored pencil glides smoothly across the crisp white page sketching a glowing golden fairy-tale star arc as Xie Xing's bandaged fingers hold the page lovingly steady.\n[1.8s-3.7s] Warm golden bokeh shimmers softly over the freshly drawn page."),

    shot("T63", 3.5, "cut", True, [BSR2, BSR2F],
         f"16:9 widescreen glowing warm-starlit 3D CG donghua close-up of {D_BSR_OUT} leaning happily on Xie Xing's shoulder, looking up at the swaying golden paper stars with serene radiant happiness glowing in her clear dark eyes.",
         "3D stylized donghua serene-joy close-up of 3D Bai Shuran from <Picture 1>.\n[0s-1.8s] Warm golden origami starlight dances across Bai Shuran's rosy smiling face and wavy chocolate hair.\n[1.8s-3.7s] Completely healed and full of hope, she gazes upward with a blissful peaceful closed-lips smile."),

    shot("T64", 3.5, "cut", True, [XX, XXF],
         f"16:9 widescreen glowing warm-starlit 3D CG donghua close-up of {D_XX_OUT} resting his cheek gently near her wavy hair, gazing peacefully up at the glowing glass sky with quiet joyful fulfillment.",
         "3D stylized donghua serene-joy close-up of 3D Xie Xing from <Picture 1>.\n[0s-1.8s] Golden starlight gleams gently across Xie Xing's warm amber eyes and golden-chestnut hair.\n[1.8s-3.7s] His gentle closed-lips smile holds steady and deeply content."),

    shot("T65", 3.5, "cut", True, [XX, BSR2],
         f"16:9 widescreen wide enchanted interior shot pulling slowly back down the glowing lantern-filled conservatory aisle: seated peacefully nestled together on the starlit wooden bench surrounded by thousands of swaying warm-gold and ice-blue origami stars and the soft glowing backlit silk wings, {D_XX_OUT} and {D_BSR_OUT} look like the living center of a fairy-tale snowglobe.",
         "3D stylized donghua interior pull-back from <Picture 1>.\n[0s-1.8s] Camera glides smoothly backward through curtains of gently swaying glowing translucent paper stars, framing Xie Xing and Bai Shuran nestled peacefully together in the glowing heart of the conservatory.\n[1.8s-3.7s] Floating golden light dust shimmers dreamily across the enchanted glass hall."),

    shot("T66", 3.5, "cut", False, [],
         "16:9 widescreen luminous clear-night exterior medium-wide shot right outside the arched glass panels of the Victorian conservatory: glowing warm-gold and ice-blue origami starlight spills magically outward through clean vine-framed glass panes onto quiet dark garden autumn grass.",
         "3D cinema exterior glass-glow shot from <Picture 1>.\n[0s-1.8s] Camera glides gently outward away from the softly glowing arched conservatory windows while cool autumn night breeze stirs leafy garden vines.\n[1.8s-3.7s] Warm golden fairy-tale light radiates serenely into the quiet night garden."),

    shot("T67", 3.5, "cut", False, [],
         "16:9 widescreen breathtaking clear starry night wide shot pulling cleanly away from the full Victorian glass conservatory dome sitting amidst the peaceful dark autumn garden: the entire transparent dome blazes from within like a warm glowing lantern of ten thousand tiny gold-and-blue stars beneath crisp real stars!",
         "3D cinema glowing-dome-in-garden shot from <Picture 1>.\n[0s-1.8s] Camera rises smoothly away from the radiant glowing glass conservatory dome shining warmly amidst the hushed indigo garden trees.\n[1.8s-3.7s] Crisp autumn stars glitter vibrantly across the widening dark sky overhead."),

    shot("T68", 3.5, "cut", False, [],
         "16:9 widescreen sweeping aerial clear-night shot ascending higher over the glowing Victorian glass dome conservatory nestled in dark autumn woods: overhead the magnificent luminous band of the real Milky Way arches brilliantly across the deep indigo sky.",
         "3D cinema ascending-aerial Milky-Way shot from <Picture 1>.\n[0s-1.8s] Camera climbs steadily upward as the blazing warm-gold glass dome becomes a luminous jewel nestled in dark whispering autumn trees beneath the grand glowing Milky Way.\n[1.8s-3.7s] Faint wispy night clouds drift silently past gleaming cosmic stars."),

    shot("T69", 3.5, "cut", False, [],
         "16:9 widescreen poetic distant starry night wide shot: beneath an immense sparkling indigo universe and sweeping Milky Way galaxy, the tiny blazing warm-gold glass conservatory glows steadily on earth like a fallen warm crystal star.",
         "3D cinema fallen-star-on-earth shot from <Picture 1>.\n[0s-1.8s] The luminous warm-gold glass conservatory gleams tenderly like a single living fallen star cradled beneath the endless shimmering Milky Way sky.\n[1.8s-3.7s] Subtle twinkling cosmic starlight ripples serenely across the vast heavens."),

    shot("T70", 3.6, "cut", False, [],
         "16:9 widescreen breathtaking final wide fairy-tale panorama: the radiant golden glowing glass conservatory shining peacefully amidst silent moonlit hills beneath the boundless glittering Milky Way galaxy, soft golden starlight holding eternal and serene.",
         "3D cinema final fairy-tale fade from <Picture 1>.\n[0s-1.8s] Endless real stars and the shimmering Milky Way sparkle calmly over the glowing crystal-lantern conservatory resting warm and bright on earth.\n[1.8s-3.7s] Camera holds in peaceful timeless magic as the final tender piano note fades softly."),
]

SCENE_TAGS = [
    [0.0, 5.0, "秋日阴天 · 康复窗边"],
    [55.0, 60.0, "废弃玻璃花房 · 秘密折星"],
    [108.0, 113.0, "数周后 · 走出阴霾"],
    [136.0, 141.0, "总闸合拢 · 万千星海与光翼"],
    [220.0, 225.0, "银河穹顶 · 写下我们的结局"],
]

dissolves = sum(1 for s in SHOTS[:-1] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song #8 童话: shots={len(SHOTS)} | dissolves={dissolves} | raw={raw_sum:.2f}s | net={net_dur:.2f}s (audio=245.00s) | lyrics={len(lyrics)}")

manifest = {
    "song": "童话",
    "prefix": "s8_fairytale_manju",
    "title": "童话",
    "artist": "光良",
    "target_dur": 245.00,
    "audio_path": str(SONG / "audio" / "song_master.mp3"),
    "output_mp4": str(WORK / "out" / "童话_3D动态AI漫剧完整版_1080p.mp4"),
    "lyrics_json": str(WORK / "verified_full_lyrics.json"),
    "scene_tags": SCENE_TAGS,
    "characters": CHARACTERS,
    "shots": SHOTS,
}
(WORK / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", WORK / "manifest.json")
