#!/usr/bin/env python3
"""Generate Song #3 《解药》 complete 102-shot (6:03.65 / 363.65s) 3D Dynamic AI-Manju manifest + listening-verified lyrics."""
import json
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "解药"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Exact listening-verified lyrics transcribed from song_master.mp3 (363.65s extended band track)
VERIFIED_LYRICS = [
    [15.4, 18.8, "在你决定离开的那天"],
    [18.8, 22.8, "我们彼此约好十年期限"],
    [22.8, 26.2, "等那一天 等与你见面"],
    [26.2, 33.8, "然后再约下一个十年"],
    [36.5, 40.4, "你简简单单的一句抱歉"],
    [40.4, 44.2, "换我辗转反侧整夜不眠"],
    [44.2, 49.0, "别说时间能断了思念"],
    [49.0, 56.8, "深情的人才不懂改变"],
    [60.0, 63.5, "我一天一天思念 一点一点执念"],
    [63.5, 67.2, "一点一点在蔓延"],
    [67.2, 70.4, "我不想听抱歉 我不想说再见"],
    [70.4, 77.5, "别让过去只能用来纪念"],
    [78.5, 85.0, "你曾说时间是最好的解药"],
    [86.5, 92.5, "而我尝尽苦涩却不见好"],
    [93.2, 99.6, "是过去太美 还是回忆煎熬"],
    [99.8, 106.5, "才让故事剩我还没划上句号"],
    [107.0, 114.2, "我服下你留给我所谓的解药"],
    [115.2, 121.6, "从此决心收藏你留的记号"],
    [122.2, 128.4, "我有多想你 你不会知道"],
    [128.6, 138.0, "没关系 只要你幸福就好"],
    [151.4, 155.2, "你简简单单的一句抱歉"],
    [155.2, 159.2, "换我辗转反侧整夜不眠"],
    [159.2, 164.0, "别说时间能断了思念"],
    [164.0, 171.8, "深情的人才不懂改变"],
    [172.8, 176.5, "我一天一天思念 一点一点执念"],
    [176.5, 180.0, "一点一点在蔓延"],
    [180.0, 183.4, "我不想听抱歉 我不想说再见"],
    [183.4, 190.8, "别让过去只能用来纪念"],
    [193.0, 199.6, "你曾说时间是最好的解药"],
    [201.0, 207.2, "而我尝尽苦涩却不见好"],
    [208.0, 214.4, "是过去太美 还是回忆煎熬"],
    [214.6, 221.4, "才让故事剩我还没划上句号"],
    [221.8, 229.0, "我服下你留给我所谓的解药"],
    [230.0, 236.4, "从此决心收藏你留的记号"],
    [237.0, 243.4, "我有多想你 你不会知道"],
    [243.6, 251.8, "没关系 只要你幸福就好"],
    [282.4, 289.2, "你曾说时间是最好的解药"],
    [290.6, 296.8, "而我尝尽苦涩却不见好"],
    [297.6, 304.2, "是过去太美 还是回忆煎熬"],
    [304.4, 311.0, "才让故事剩我还没划上句号"],
    [311.5, 318.8, "我服下你留给我所谓的解药"],
    [319.8, 326.2, "从此决心收藏你留的记号"],
    [326.8, 332.8, "我有多想你 你不会知道"],
    [333.2, 342.5, "没关系 只要你幸福就好"],
]
(WORK / "verified_full_lyrics.json").write_text(json.dumps(VERIFIED_LYRICS, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Retro-Hong-Kong-Film 3D CG Donghua Lead Character Specs (ZERO resemblance to other songs!)
CHARACTERS = [
    {
        "id": "CHAR_ZHOUYE_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_ZHOUYE_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a warm vintage sepia-amber charcoal studio backdrop "
            "showing ONE distinct poetic East Asian 3D stylized donghua male vintage mechanical watchmaker (Zhou Ye, refined 28-30yo retro elegance). "
            "Layout: Left half large 3/4 chest-up portrait with quiet deep-set soulful gaze; Right half three expression renders (top-right intensely focused artisan gaze wearing single-eye brass watchmaker loupe, middle-right silent red-eyed restraint holding back grief, bottom-right tearful deeply relieved serene smile in warm firelight). "
            "Distinctive retro cinema appearance (DIFFERENT from military pilots or bright college boys): lean sculpted slender poet face, quiet deep-set espresso eyes, slightly longer textured retro 1990s Hong Kong styled natural jet-black hair brushing softly above his collar. "
            "Wearing a structured dark charcoal vintage double-breasted wool overcoat over a charcoal ribbed turtleneck sweater."
        ),
    },
    {
        "id": "CHAR_ZHOUYE_COAT_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_ZHOUYE_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact retro male watchmaker from reference 1 (slightly longer textured retro Hong Kong jet-black hair, lean sculpted face, quiet soulful deep-set eyes) "
            "against a warm neutral studio backdrop. Wearing his structured dark charcoal mid-length vintage double-breasted wool overcoat over a charcoal ribbed turtleneck sweater, loose dark wool straight trousers, vintage dark-brown lace-up leather boots, "
            "holding a closed antique gold pocket watch cleanly in his right palm. Tall poetic 7.7-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
    {
        "id": "CHAR_ZHOUYE_WORKSHOP_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_ZHOUYE_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact retro male watchmaker from reference 1 (same lean sculpted face, textured retro jet-black hair, quiet deep-set eyes) "
            "against a warm vintage studio backdrop in his watchmaker workshop outfit: washed dark-brown vintage corduroy long-sleeve shirt with sleeves neatly rolled to forearms, worn dark-espresso heavy canvas-and-leather watchmaker tool apron, "
            "loose charcoal wool trousers, brown lace-up leather boots, holding fine pointed brass watchmaker tweezers cleanly. Refined 7.7-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
    {
        "id": "CHAR_TANGWEI_22_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_TANGWEI_22_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua female lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a muted misty autumn pearl-ivory backdrop "
            "showing ONE distinct 22-year-old East Asian 3D stylized donghua young woman (Tang Wei at 22, autumn farewell stage). "
            "Layout: Left half large 3/4 chest-up portrait with gentle bittersweet farewell eyes; Right half three expression renders (top-right soft tearful nod of promise, middle-right wistful backward glance in mist, bottom-right delicate bittersweet smile). "
            "Distinctive poetic vintage appearance: gentle classic oval porcelain face, clear warm dark-hazel soulful eyes, center-parted flowing long silky jet-black hair falling gracefully past her shoulders. "
            "Wearing a classic muted pale-beige wool trench coat wrapped warmly with a rich deep burgundy chunky knitted scarf."
        ),
    },
    {
        "id": "CHAR_TANGWEI_32_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_TANGWEI_32_PORTRAIT.png",
        "refs": ["CHAR_TANGWEI_22_PORTRAIT.png"],
        "prompt": (
            "Clean theatrical 3D CG donghua female lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a warm festive lantern-cream backdrop "
            "showing the EXACT SAME East Asian female face from reference 1 (Tang Wei) ten years later at age 32, now serene, radiant, and deeply at peace. "
            "Layout: Left half large 3/4 chest-up portrait smiling serenely with warm peaceful eyes; Right half three expression renders (top-right tender motherly smile looking slightly down, middle-right affectionate loving glance sideways, bottom-right radiant smiling face lit by golden fireworks). "
            "Same classic oval face and warm hazel eyes, now with her long dark hair gathered elegantly into a soft loose low bun with gentle framing wisps. "
            "Wearing a refined warm creamy-camel cashmere overcoat wrapped with a soft ivory cashmere scarf."
        ),
    },
]

ZY = "CHAR_ZHOUYE_PORTRAIT.png"
ZYC = "CHAR_ZHOUYE_COAT_FULLBODY.png"
ZYW = "CHAR_ZHOUYE_WORKSHOP_FULLBODY.png"
TW22 = "CHAR_TANGWEI_22_PORTRAIT.png"
TW32 = "CHAR_TANGWEI_32_PORTRAIT.png"

D_ZY_COAT = "exact 3D CG donghua vintage watchmaker Zhou Ye from references (lean sculpted poet face, quiet deep-set dark eyes, slightly longer retro layered jet-black hair, structured dark charcoal vintage double-breasted wool overcoat over charcoal ribbed turtleneck sweater, loose dark wool trousers, ZERO 2D outlines)"
D_ZY_WORK = "exact 3D CG donghua vintage watchmaker Zhou Ye from references (lean sculpted face, quiet deep-set dark eyes, slightly longer retro layered jet-black hair, dark-brown vintage corduroy shirt with rolled sleeves under worn dark-espresso canvas-and-leather watchmaker apron, ZERO 2D outlines)"
D_TW22 = "exact 22-year-old 3D CG donghua Tang Wei from reference (gentle classic oval face, soft wistful warm-brown eyes, flowing center-parted long jet-black hair, muted pale-beige wool trench coat wrapped with a deep burgundy knitted scarf, ZERO 2D outlines)"
D_TW32 = "exact 32-year-old radiant peaceful 3D CG donghua Tang Wei from reference (same gentle face now serene and happy, long dark hair gathered neatly into a soft low bun, warm creamy-camel cashmere overcoat with soft ivory scarf, ZERO 2D outlines)"

WATCH_DESC = "an open antique brushed-gold mechanical pocket watch with a minimalist antique dial showing ONLY twelve raised pure gold geometric dot ticks, exposed intricate interlocking golden brass gears, and two slender brass hands (STRICTLY ZERO Roman numerals, ZERO Arabic digits, ZERO text or logos anywhere)"

def shot(sid, dur, trans, is_char, refs, kp, vp):
    return {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}

# 102 rich continuous shots | 8 dissolves (8*0.45 = 3.60s) | raw sum = 367.25s -> net = 363.65s EXACT match to 363.65s master track!!
SHOTS = [
    # === ACT 1: INTRO & VERSE 1 (0:00 - 1:00, 17 shots, 60.0s): JAMMED GOLD WATCH & 2016 AUTUMN MISTY FERRY PIER FAREWELL ===
    shot("E01", 3.8, "cut", False, [],
         f"16:9 widescreen dark moody vintage watchmaker desk extreme macro shot (dry indoor darkroom, ZERO rain). One focused beam of warm amber light from a classic green-shaded banker's lamp illuminates {WATCH_DESC} lying completely jammed and motionless on worn dark walnut leather as a tiny speck of sunlit dust drifts lazily into the frozen brass gear teeth.",
         "3D cinema vintage-watchmaker macro shot from <Picture 1>.\n[0s-1.8s] Warm golden amber lamp rays slice through dark quiet workshop air as fine floating dust specks drift slowly down onto the completely dead, frozen interlocking brass gears of the open antique gold pocket watch.\n[1.8s-3.7s] Camera pushes smoothly closer toward the jammed hairspring, locking onto motionless frozen time."),

    shot("E02", 3.6, "cut", False, [],
         "16:9 widescreen dark atmospheric vintage watchmaker workshop wide shot (dry interior, zero text): dozens of antique wooden pendulum wall clocks line the deep walnut walls with brass pendulums swinging smoothly in rhythmic unison under warm green-shaded banker's lamp glow.",
         "3D cinema ticking-clocks-wall establishing shot from <Picture 1>.\n[0s-1.8s] Rows of vintage wooden wall clocks swing their gleaming brass pendulums steadily left and right across warm dark amber shadows.\n[1.8s-3.7s] Every single clock in the room marches smoothly onward while the desk lamp gleams quietly in the foreground."),

    shot("E03", 3.6, "dissolve", False, [],
         "16:9 widescreen retro 35mm Hong Kong cinema wide shot of an old weathered timber river ferry pier in 2016 at dry cool autumn dusk (STRICTLY DRY COOL AUTUMN MIST OVER RIVER, ZERO rain). Thick pale-cyan autumn river mist drifts steadily across dark slate water beneath vintage iron pier lamps glowing soft amber-gold beside a rustic moored iron river ferry.",
         "3D cinema misty-autumn-ferry-pier establishing shot from <Picture 1>.\n[0s-1.8s] Cool dry autumn river mist rolls and swirls steadily across the dark tranquil river surface beneath glowing vintage iron pier streetlamps.\n[1.8s-3.7s] The old rustic iron ferry rocks gently beside the wooden pier pilings emitting soft pale exhaust steam."),

    shot("E04", 3.6, "cut", True, [ZY, TW22],
         f"16:9 widescreen dry cool autumn misty dusk 3D CG donghua medium two-shot on the weathered timber river ferry pier under warm vintage pier lamp glow (swirling autumn river mist, ZERO rain). Facing each other quietly before boarding, {D_TW22} gazes tenderly at young {D_ZY_COAT} holding out the antique gold pocket watch between them.",
         "3D stylized donghua ten-year-promise two-shot of 3D Tang Wei and 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Cool dry autumn river mist drifts steadily past the glowing amber pier lamps while breeze lightly lifts Tang Wei's long jet-black hair and deep burgundy scarf.\n[1.8s-3.7s] Holding the stopped antique gold pocket watch carefully in both hands, she extends it solemnly toward Zhou Ye."),

    shot("E05", 3.6, "cut", False, [],
         f"16:9 widescreen misty autumn dusk macro close-up at the vintage river ferry pier (dry mist, zero rain): Tang Wei's slender pale hands place {WATCH_DESC} solemnly into Zhou Ye's chilled open palm, then gently fold all five of his fingers snugly closed around the cool gold casing.",
         "3D cinema handing-pocket-watch macro from <Picture 1>.\n[0s-1.6s] Swirling pale autumn mist drifts softly behind their hands as Tang Wei sets the stopped gold pocket watch gently into Zhou Ye's palm.\n[1.6s-3.7s] Her delicate warm hands wrap carefully around his fingers, closing his hand securely over their ten-year promise."),

    shot("E06", 3.5, "cut", True, [TW22],
         f"16:9 widescreen misty autumn dusk 3D CG donghua close-up on the timber river pier under soft amber pier light (zero rain). Looking up into Zhou Ye's quiet eyes after closing his hand around the watch, {D_TW22}'s warm eyes glisten with unshed tears as she gives one gentle, solemn, bittersweet nod of promise.",
         "3D stylized donghua tearful-promise close-up of 3D Tang Wei from <Picture 1>.\n[0s-1.7s] Cool autumn river mist curls steadily behind Tang Wei as gentle breeze sways her silky black hair and deep burgundy knitted scarf.\n[1.7s-3.7s] Eyes shimmering softly with restrained tears, she offers one tender bittersweet nod—strictly closed lips."),

    shot("E07", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen misty autumn dusk 3D CG donghua close-up on the timber river pier (dry river mist, zero rain). Clasping the cold gold pocket watch tightly against his charcoal overcoat, young {D_ZY_COAT} watches her silently with deep restrained devotion and quiet ache.",
         "3D stylized donghua quiet-vow close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Pale autumn river mist flows past the warm vintage pier lamp behind Zhou Ye as crisp breeze stirs his retro black hair.\n[1.8s-3.7s] He lowers his steady soulful eyes briefly to his clenched hand, then back up in silent unwavering resolve."),

    shot("E08", 3.5, "cut", True, [TW22],
         f"16:9 widescreen misty autumn dusk 3D CG donghua medium shot along the weathered timber gangplank onto the old iron river ferry (swirling dry autumn mist, zero rain). Stepping calmly onto the boarding ramp, {D_TW22} pauses halfway up and casts one tender wistful look back over her deep burgundy scarf.",
         "3D stylized donghua boarding-ferry shot of 3D Tang Wei from <Picture 1>.\n[0s-1.8s] Thick cool autumn river mist swirls across the weathered gangplank as Tang Wei walks onto the old iron ferry deck.\n[1.8s-3.7s] Pausing by the rust-flecked iron rail, she turns back softly with her burgundy scarf fluttering in river wind."),

    shot("E09", 3.5, "cut", False, [],
         "16:9 widescreen retro Hong Kong film misty autumn dusk close-up along the old timber ferry pier: heavy weathered hemp mooring ropes lift off the iron bollard as the rustic river ferry churns foamy dark river water and glides slowly away into thick drifting white autumn mist.",
         "3D cinema ferry-departing-into-mist shot from <Picture 1>.\n[0s-1.8s] Churning dark river water bubbles whitely behind the departing old iron ferry as thick dry autumn river mist sweeps steadily across the hull.\n[1.8s-3.7s] Warm dim cabin lights glow softly as the vessel pulls gradually away from the timber dock."),

    shot("E10", 3.6, "cut", True, [ZY, TW22],
         f"16:9 widescreen iconic misty autumn dusk 3D CG donghua fixed medium-wide shot on the empty timber river pier (dry swirling mist, zero rain). Far out on the departing ferry stern railing, {D_TW22}'s pale-beige coat and vivid deep burgundy scarf slowly dissolve deeper into thick swirling white river mist; standing completely straight and still on the wooden pier edge without chasing, {D_ZY_COAT} lowers his eyes and clenches the hidden gold watch tightly in his right fist.",
         "3D stylized donghua pier-farewell wide shot of 3D Zhou Ye and 3D Tang Wei from <Picture 1>.\n[0s-1.8s] Thick swirling pale autumn river mist steadily swallows the departing iron ferry and Tang Wei's vivid burgundy scarf as the boat drifts farther into the river.\n[1.8s-3.7s] On the pier foreground, Zhou Ye stands rigid and dignified without chasing, his lowered right fist tightening whitely around the cold pocket watch."),

    shot("E11", 3.5, "cut", False, [],
         "16:9 widescreen misty autumn dusk macro close-up beside Zhou Ye's dark charcoal wool overcoat hem on the silent pier: his right hand clenches so hard around the closed antique gold pocket watch that his slender knuckles turn pale white as cool swirling river mist drifts behind.",
         "3D cinema clenched-watch-fist close-up from <Picture 1>.\n[0s-1.8s] Swirling pale autumn river mist glides past behind Zhou Ye's dark charcoal wool sleeve as his fingers tighten fiercely around the solid gold pocket watch.\n[1.8s-3.7s] Not a single millimeter does his grip loosen—sealing a ten-year obsession."),

    shot("E12", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen desolate misty autumn dusk 3D CG donghua rear medium wide shot on the deserted timber river pier. The old ferry now vanished completely inside thick silent white river mist, {D_ZY_COAT} stands utterly alone beneath the lone amber pier streetlamp watching empty gray water.",
         "3D stylized donghua lone-pier-aftermath shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Thick dry autumn river mist drapes smoothly across the empty slate river where the ferry vanished completely.\n[1.8s-3.7s] Zhou Ye draws a quiet deep breath, turns steadily away from the water, and walks back into night."),

    shot("E13", 3.5, "dissolve", True, [ZY, ZYW],
         f"16:9 widescreen dark amber vintage watchmaker workshop 3D CG donghua medium shot late at night (dry interior, zero rain). Wearing his dark-brown corduroy shirt with rolled sleeves, dark-espresso canvas-and-leather watchmaker apron, and single-eye brass jeweler's loupe, {D_ZY_WORK} hunches intensely under the focused warm green-shaded banker's lamp while dozens of wall-clock pendulums swing steadily in shadow behind him.",
         "3D stylized donghua midnight-workshop-repair of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Behind Zhou Ye in dark amber shadow, rows of antique wall clock pendulums swing steadily left and right in relentless rhythm.\n[1.8s-3.7s] Leaning motionless under the warm green-shaded lamp, he guides fine pointed brass tweezers delicately down into the open gold watch."),

    shot("E14", 3.5, "cut", False, [],
         f"16:9 widescreen warm amber banker's-lamp extreme macro close-up inside {WATCH_DESC}: fine pointed brass tweezers gently nudge the tiny coiled golden hairspring—the intricate golden gears shiver half a microscopic tooth, hesitate, and snap dead rigid stuck once more!",
         "3D cinema failed-gear-nudge macro from <Picture 1>.\n[0s-1.6s] Slender brass tweezers reach cleanly into the amber-lit gold watch movement and gently nudge the delicate coiled hairspring.\n[1.6s-3.7s] The tiny brass gears tremble eagerly half a beat, then jam cold and motionless once again as the tweezers freeze midair."),

    shot("E15", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen dark warm-amber watchmaker desk 3D CG donghua side close-up. Lifting the brass jeweler's loupe gently off his eye and setting it quietly onto the dark walnut bench, {D_ZY_WORK} rubs the reddened corner of his weary eyes softly with his thumb.",
         "3D stylized donghua midnight-exhaustion close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.7s] Zhou Ye removes the antique brass loupe smoothly and sets it quietly beside the fine tweezers in warm amber lamp glow.\n[1.7s-3.7s] Lifting tired slender fingers to rub his weary eyes, he pauses gazing sorrowfully down at the stubborn silent gold watch."),

    shot("E16", 3.6, "cut", True, [ZY, ZYW],
         f"16:9 widescreen quiet dark-amber watchmaker desk 3D CG donghua tight close-up (strictly ZERO smile). Raising the open antique gold pocket watch gently right against his right ear, {D_ZY_WORK} closes his weary eyes listening intensely for a single tick—hearing ONLY dead hollow silence.",
         "3D stylized donghua listening-to-dead-watch close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Warm amber lamp glow sculpts Zhou Ye's pale lean profile as he presses the antique gold pocket watch tenderly against his ear with eyes closed tight.\n[1.8s-3.7s] Only dead silence answers him—his brow furrows subtly with bitter aching disappointment."),

    shot("E17", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen dark amber watchmaker desk 3D CG donghua side medium close-up. Slowly lowering the silent gold watch back onto the worn leather workpad, {D_ZY_WORK} leans gently forward until his tired forehead rests silently against the cool gold metal case, his thin shoulders trembling subtly once in quiet midnight solitude.",
         "3D stylized donghua forehead-on-watch grief of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Zhou Ye lowers the motionless gold watch softly onto the dark workbench and bows his head until his brow rests silently against cold brass.\n[1.8s-3.7s] Beneath the lone warm green-shaded lamp while wall clocks tick steadily behind him, his quiet exhaustion speaks volumes."),

    # === ACT 2: PRE-CHORUS 1 & CHORUS 1 (1:00 - 2:18, 22 shots, 78.0s): LONG YEARS PASSING — ISOLATED AUTUMN, ISOLATED WINTER, REPAIRING EVERYONE'S CLOCKS EXCEPT HERS ===
    shot("E18", 3.5, "cut", False, [],
         "16:9 widescreen dark vintage watchmaker workshop wide shot pan across the walnut clock wall (dry interior): dozens of antique ornate wooden wall clocks tick smoothly forward in warm amber light, their gleaming brass pendulums swinging steadily across moving dust motes.",
         "3D cinema wall-of-time pan from <Picture 1>.\n[0s-1.8s] Camera glides smoothly past rows of ticking vintage walnut clocks whose slender dark hands sweep briskly forward while brass pendulums sway relentlessly.\n[1.8s-3.7s] Time marches mercilessly forward across the entire room."),

    shot("E19", 3.6, "dissolve", False, [],
         "16:9 widescreen STRICTLY SINGLE-SEASON AUTUMN AFTERNOON shot inside the watchmaker workshop looking toward the vintage mullioned wooden window (dry crisp sunny autumn afternoon, ZERO winter snow, ZERO rain): slanted warm golden autumn sunbeams pour inside while vibrant golden-amber dry sycamore leaves swirl and flutter briskly past the outside windowpane!",
         "3D cinema autumn-passing-window shot from <Picture 1>.\n[0s-1.8s] Slanted golden autumn afternoon rays illuminate floating dust while crisp golden-amber dry sycamore leaves blow and spin actively across the wooden windowpane outside.\n[1.8s-3.7s] Inside on the wall beside the window, an antique clock sweeps steadily forward marking passing years."),

    shot("E20", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen warm golden autumn afternoon 3D CG donghua medium shot at the workshop bench (dry crisp autumn sunbeams, zero rain). Surrounded by customer vintage wristwatches and mantel clocks awaiting repair, {D_ZY_WORK} works steadily with quiet patience while that lone open antique gold pocket watch rests untouched right beside his lamp.",
         "3D stylized donghua autumn-repair-routine of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Warm autumn afternoon sunlight shifts gently across Zhou Ye's corduroy rolled sleeves and leather apron as he carefully repairs a customer's silver wristwatch.\n[1.8s-3.7s] His eyes drift briefly with longing toward the quiet gold pocket watch resting nearby."),

    shot("E21", 3.5, "cut", False, [],
         "16:9 widescreen warm autumn workbench close-up: fine brass screwdriver tightens a tiny gleaming gear inside an ordinary vintage silver wristwatch—instantly its thin metal second hand sweeps smoothly to life, repaired perfectly while the antique gold watch sits silent just inches left (zero readable numbers).",
         "3D cinema repairing-others-watches macro from <Picture 1>.\n[0s-1.7s] Zhou Ye's steady hand lifts the tiny brass screwdriver out of a silver customer watch whose gears instantly spring smoothly into fluid motion.\n[1.7s-3.7s] Focus shifts softly left onto Tang Wei's silent, still-motionless gold pocket watch beside it."),

    shot("E22", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen crisp dry autumn evening 3D CG donghua medium shot standing briefly outside his dimly lit vintage watch shop doorway gazing quietly across a quiet retro Hong Kong style street (dry autumn breeze blowing fallen leaves, zero rain, zero readable text signs).",
         "3D stylized donghua waiting-outside-shop shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Dry autumn evening breeze sweeps golden fallen leaves along the quiet pavement as Zhou Ye stands silently by his warm shop doorway looking down the empty lane.\n[1.8s-3.7s] Nobody familiar walks past—he turns quietly back inside his workshop."),

    shot("E23", 3.6, "dissolve", False, [],
         "16:9 widescreen STRICTLY SINGLE-SEASON CRISP DRY WINTER MORNING shot inside the watchmaker workshop (ZERO autumn leaves, ZERO rain, ZERO heavy outdoor storm): crisp cool pale winter morning daylight filters cleanly through delicate lacy white frost crystals rimming the old wooden windowpane onto the scarred walnut workbench!",
         "3D cinema crisp-winter-frost-morning shot from <Picture 1>.\n[0s-1.8s] Pale crisp dry winter morning sunlight shimmers gently across delicate frosty ice patterns framing the old wooden workshop windowpane.\n[1.8s-3.7s] Camera glides smoothly downward onto the heavily worn dark leather watchmaking pad."),

    shot("E24", 3.5, "cut", False, [],
         "16:9 widescreen crisp cool winter morning tabletop panning shot across Zhou Ye's walnut workbench: DOZENS of completely repaired vintage watches and pocket watches tick smoothly in crisp neat rows all around the desk—while right in the exact center sits ONLY Tang Wei's open antique gold pocket watch still silent and waiting (STRICTLY ZERO numbers or text on any dial).",
         "3D cinema repaired-city-watches-except-one shot from <Picture 1>.\n[0s-1.8s] Camera pushes gently across neat shining rows of smoothly ticking repaired customer watches gleaming in cool winter morning daylight.\n[1.8s-3.7s] Right at the dead center lies Tang Wei's open antique gold pocket watch—still stubbornly silent."),

    shot("E25", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen crisp winter morning 3D CG donghua medium close-up inside the frosty-windowed workshop. Subtle maturity and faint sleepless shadow resting beneath his deep steady eyes now years older, {D_ZY_WORK} warms his chilled fingers briefly around a ceramic mug of dark tea while staring pensively at the open gold watch.",
         "3D stylized donghua winter-devotion shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Delicate pale tea steam rises gently into cool winter morning window light across Zhou Ye's refined weathered profile.\n[1.8s-3.7s] Years have passed, yet his quiet faithful gaze toward her gold pocket watch has never wavered."),

    shot("E26", 3.5, "cut", False, [],
         "16:9 widescreen warm amber night workbench macro close-up: opening a vintage wooden compartment box lined with velvet, Zhou Ye's tweezers lift tiny gleaming precision micro-springs and tiny brass cogs searching endlessly for the one exact replacement hairspring.",
         "3D cinema searching-tiny-springs macro from <Picture 1>.\n[0s-1.8s] Under warm green-shaded banker's lamp glow, slender brass tweezers sift delicately through dozens of shimmering microscopic brass gears and hairsprings inside a dark wooden parts tray.\n[1.8s-3.7s] Fine dust sparkles quietly in the warm focused spotlight."),

    shot("E27", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen warm amber midnight workshop 3D CG donghua close-up wearing his antique single-eye brass watchmaker loupe. Breath held completely steady under the focused warm lamp cone, {D_ZY_WORK} lowers his finely tuned hands intently over the gold movement once again.",
         "3D stylized donghua midnight-precision close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Focused warm golden light reflects off the single-eye brass watchmaker loupe while Zhou Ye's steady fingers work with surgical patience.\n[1.8s-3.7s] Deep silent obsession radiates from his unwavering concentration."),

    shot("E28", 3.5, "cut", False, [],
         "16:9 widescreen nostalgic hazy 2016 misty-autumn memory flash close-up (dry soft river mist, zero rain): Tang Wei's gentle hand closing Zhou Ye's fingers softly around the antique gold watch under glowing vintage pier light.",
         "3D cinema brief-memory-flash shot from <Picture 1>.\n[0s-1.8s] Soft glowing dry autumn mist swirls dreamily around their clasped hands holding the antique gold pocket watch on the timber pier.\n[1.8s-3.7s] Warm amber pier light shimmers fleetingly before dissolving cleanly back to the midnight desk."),

    shot("E29", 3.5, "cut", True, [TW22],
         f"16:9 widescreen brief glowing autumn-mist memory 3D CG donghua close-up of 22-year-old {D_TW22} smiling softly over her deep burgundy knitted scarf from the departing ferry stern as pale mist drifts gently across her flowing black hair.",
         "3D stylized donghua memory-smile close-up of 3D Tang Wei from <Picture 1>.\n[0s-1.8s] Swirling dry autumn river mist softens around Tang Wei's tender wistful closed-lips smile as breeze stirs her silky dark hair.\n[1.8s-3.7s] The cherished memory lingers warmly like bittersweet amber film."),

    shot("E30", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen dark warm-amber midnight watchmaker workshop 3D CG donghua medium close-up snapping back from memory to quiet solitude. Still wearing his dark-espresso leather apron, {D_ZY_WORK} sets his tweezers gently down and gazes silently out his dark window into the quiet midnight city.",
         "3D stylized donghua sleepless-night shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Warm banker's lamp light bathes Zhou Ye's solitary silhouette while distant wall pendulums swing steadily in deep shadow.\n[1.8s-3.7s] His quiet soulful eyes carry the weight of three thousand sleepless nights."),

    shot("E31", 3.5, "cut", False, [],
         "16:9 widescreen dark midnight workshop close-up of a worn vintage leather notebook resting open beside the banker's lamp covered ONLY in neat hand-drawn mechanical gear diagrams and tiny sketched watch spirals (STRICTLY ZERO readable words or numbers).",
         "3D cinema watch-diagrams notebook shot from <Picture 1>.\n[0s-1.8s] Warm amber lamp glow sweeps softly across dozens of meticulous hand-drawn gold-ink gear sketches and movement diagrams showing years of relentless trial.\n[1.8s-3.7s] Fine shadows sway faintly as a wall pendulum passes nearby."),

    shot("E32", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen quiet twilight dry-winter river pier 3D CG donghua medium wide shot years into his wait (dry cold clear twilight sky, ZERO rain). Visiting the empty old timber river pier alone in his charcoal wool overcoat, {D_ZY_COAT} stands looking quietly out over rippling dark twilight river water remembering her.",
         "3D stylized donghua lone-pier-pilgrimage shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Crisp cold twilight wind ruffles Zhou Ye's retro black hair and dark charcoal wool coat hem as dark river ripples glint beneath pale evening sky.\n[1.8s-3.7s] Standing alone on the quiet dock, he slips his chilled hand into his coat pocket feeling the silent gold watch."),

    shot("E33", 3.5, "cut", False, [],
         "16:9 widescreen quiet cold twilight wide river shot viewed from the empty timber pier (dry clear cold sky, zero rain): a solitary small river ferry glides smoothly past across shimmering dark indigo water leaving a straight delicate silver wake.",
         "3D cinema passing-twilight-ferry shot from <Picture 1>.\n[0s-1.8s] Gentle winter river waves shimmer softly as the lit vintage ferry cruises silently past the quiet wooden pier leaving white wake trails.\n[1.8s-3.7s] Nobody steps ashore for him—only quiet dusk water flows onward."),

    shot("E34", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen cold twilight river pier 3D CG donghua close-up of {D_ZY_COAT} turning slowly away from the empty pier as vintage amber dock lamps flicker on softly behind him in crisp winter dusk.",
         "3D stylized donghua turning-back-to-work close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Crisp winter evening wind shifts Zhou Ye's dark hair as warm pier lights glow softly behind his calm melancholic profile.\n[1.8s-3.7s] Quietly enduring the years, he heads steadily back toward his glowing watchmaker bench."),

    shot("E35", 3.5, "cut", False, [],
         "16:9 widescreen dark vintage watchmaker workshop wide shot showing the passage of ten full years: a neat stack of worn velvet watch trays, countless smooth-ticking antique clocks lining the dark walnut wall, and the steady eternal warm glow of the lone green-shaded banker's lamp.",
         "3D cinema ten-years-of-clocks wide shot from <Picture 1>.\n[0s-1.8s] Dozens of gleaming brass wall pendulums swing smoothly in flawless hypnotic choreography across warm dark workshop shadows.\n[1.8s-3.7s] Camera glides steadily toward the worn walnut desk where the tenth year finally arrives."),

    shot("E36", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen dark warm-amber workshop 3D CG donghua close-up of 32-year-old {D_ZY_WORK} looking more seasoned, serene, and deeply focused than ever as he holds a brand-new microscopic gleaming golden hairspring delicately between pointed brass tweezers.",
         "3D stylized donghua final-hairspring close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Warm amber lamp glow gleams sharply off the gossamer-thin brand-new golden hairspring gripped steadily in Zhou Ye's pointed brass tweezers.\n[1.8s-3.7s] Ten years of craft converge in one calm, completely steady breath."),

    shot("E37", 3.5, "cut", False, [],
         "16:9 widescreen dark vintage workshop macro close-up: fine brass tweezers lift a gleaming hair-thin golden balance hairspring cleanly into the warm cone of amber banker's lamp light above the open antique gold watch.",
         "3D cinema gossamer-hairspring macro from <Picture 1>.\n[0s-1.8s] The luminous hair-thin coiled golden spring glints like liquid gold inside the amber spotlight as steady brass tweezers lower it smoothly toward the center jewel pivot.\n[1.8s-3.7s] Utter breath-holding precision hangs in the silent warm air."),

    shot("E38", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen dark warm-amber workshop 3D CG donghua close-up of 32-year-old {D_ZY_WORK} wearing his brass single-eye jeweler's loupe, jaw calm and steady, holding his breath completely as his steady right hand lowers the final component into place.",
         "3D stylized donghua breathless-placement shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Warm amber desk light illuminates Zhou Ye's intensely focused expression behind his brass loupe while background dust motes drift gently.\n[1.8s-3.7s] With millimeter precision, his wrist settles cleanly onto the watch movement."),

    shot("E39", 3.6, "dissolve", False, [],
         f"16:9 widescreen warm amber darkroom macro shot directly over {WATCH_DESC}: the gleaming fresh hair-thin golden hairspring rests seated perfectly inside the central jewel pivot just as the pointed brass tweezers begin lifting cleanly away!",
         "3D cinema hairspring-seated suspense macro from <Picture 1>.\n[0s-1.8s] The pointed brass tweezers release the newly seated golden hairspring delicately and pull slowly upward out of the amber-lit brass watch movement.\n[1.8s-3.7s] For one breathless eternal beat, every intricate brass gear sits poised right at the edge of resurrection."),

    # === ACT 3: INTERLUDE, VERSE 2 & PRE-CHORUS 2 (2:18 - 3:13, 16 shots, 56.0s): GEARS ROAR ALIVE! RACING TO THE 2026 NEW YEAR'S EVE PIER! ===
    shot("E40", 3.7, "cut", False, [],
         f"16:9 widescreen breathtaking extreme macro close-up inside {WATCH_DESC} bathed in glowing warm amber banker's lamp light: one millisecond after the tweezers clear frame, the golden coiled hairspring SPRINGS VIBRANTLY ALIVE—snapping EVERY interlocking golden brass gear into crisp, dazzling, ceaseless rhythmic rotation!",
         "3D cinema watch-resurrection miracle macro from <Picture 1>.\n[0s-1.0s] The fine brass tweezers lift smoothly clear of the open antique gold pocket watch.\n[1.0s-2.4s] Suddenly the coiled golden balance hairspring snaps vividly into rhythmic pulsing oscillation, engaging every tiny interlocking brass gear cleanly!\n[2.4s-3.7s] All gleaming golden cogs spin briskly and joyfully in radiant warm amber highlights—bringing ten frozen years back to life!"),

    shot("E41", 3.6, "cut", False, [],
         f"16:9 widescreen glowing warm amber macro close-up flipped to the clean front face of {WATCH_DESC}: the slender gleaming brass second hand leaps smoothly alive, sweeping steadily tick by crisp tick across the twelve pure geometric gold dot markers (STRICTLY ZERO numerals or text)!",
         "3D cinema sweeping-watch-hand macro from <Picture 1>.\n[0s-1.8s] Warm amber banker's lamp glow shimmers across the antique cream-gold face as the slender brass hand sweeps smoothly past the raised pure gold dot ticks.\n[1.8s-3.7s] Time is finally moving again after three thousand silent nights."),

    shot("E42", 3.6, "cut", True, [ZY, ZYW],
         f"16:9 widescreen glowing warm-amber workshop 3D CG donghua close-up of 32-year-old {D_ZY_WORK} ripping off his brass jeweler's loupe and pressing the newly alive antique gold pocket watch urgently straight against his ear—as crisp rhythmic ticking hits his ear, ten years of somber darkness shatter instantly into raw luminous disbelief and a blazing warm closed-lips smile!",
         "3D stylized donghua listening-alive euphoria of 3D Zhou Ye from <Picture 1>.\n[0s-1.6s] Whipping his brass loupe off, Zhou Ye presses the gold pocket watch swiftly against his ear, eyes widening in stunned radiant joy as clear lively ticking returns.\n[1.6s-3.7s] A blazing, deeply moved closed-lips smile breaks across his weathered face for the very first time in ten years!"),

    shot("E43", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen warm amber workshop 3D CG donghua medium shot springing energetically upright from the walnut workbench: {D_ZY_WORK} snaps the gleaming gold pocket watch lid crisply shut and unfastens the neck strap of the dark-espresso leather work apron he has worn for ten long years!",
         "3D stylized donghua throwing-off-apron shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.6s] Zhou Ye snaps the antique gold watch cover firmly shut and rises swiftly from his chair, tossing his worn dark-espresso canvas-and-leather watchmaker apron cleanly onto the workbench.\n[1.6s-3.7s] Striding briskly toward the vintage wooden doorway, he reaches straight for his dark charcoal wool overcoat."),

    shot("E44", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen dramatic backlit doorway 3D CG donghua medium shot inside the vintage watchmaker shop: swinging on his structured dark charcoal double-breasted wool overcoat and sliding the running gold watch securely into his right coat pocket, {D_ZY_COAT} shoves the heavy old wooden shop door wide open into clear cold New Year's Eve city lights!",
         "3D stylized donghua leaving-workshop shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.6s] Pulling his dark charcoal wool overcoat briskly over his shoulders and slipping the ticking gold watch inside his pocket, Zhou Ye strides decisively to the door.\n[1.6s-3.7s] He swings the heavy old wooden shop door wide open, letting crisp sparkling winter evening lights flood into the shadowy workshop as he steps boldly out!"),

    shot("E45", 3.6, "dissolve", False, [],
         "16:9 widescreen breathtaking CLEAR COLD DRY NEW YEAR'S EVE NIGHT wide shot of the renovated festive waterfront ferry pier plaza in 2026 (STRICTLY CLEAR COLD WINTER NIGHT, ZERO rain, ZERO snow!): warm glowing amber-orange festive string lanterns drape high overhead above joyful blurred crowds gathered beside the dark twinkling river awaiting midnight fireworks!",
         "3D cinema 2026-New-Years-Eve-pier establishing shot from <Picture 1>.\n[0s-1.8s] Warm golden festive lantern strings sway gently in crisp dry winter breeze high above the lively waterfront pier plaza reflecting warmly across dark shimmering river water.\n[1.8s-3.7s] Joyful blurred holiday revelers gather eagerly along the gleaming river balustrade waiting for midnight."),

    shot("E46", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen festive clear cold New Year's Eve waterfront plaza 3D CG donghua handheld-style tracking shot (ZERO rain): pulling his dark charcoal wool overcoat collar tight with visible faint cold breath, {D_ZY_COAT} pushes urgently against the joyful holiday crowd flowing toward the river, scanning anxiously left and right under warm overhead lantern strings!",
         "3D stylized donghua searching-crowd walk of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Warm festive overhead string lights bob softly above blurred passing revelers as Zhou Ye weaves swiftly against the festive current with eager searching eyes.\n[1.8s-3.7s] His right hand stays protectively inside his overcoat pocket clasping the freshly alive gold pocket watch."),

    shot("E47", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen festive warm-lantern-lit New Year's Eve plaza 3D CG donghua close-up weaving through blurred holiday silhouettes (clear cold dry night, zero rain). {D_ZY_COAT}'s eyes scan eagerly past warm lantern bokeh, heart racing with hope—until suddenly his eyes lock dead ahead and his stride halts instantly!",
         "3D stylized donghua freezing-in-crowd close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.7s] Warm orange festive lantern bokeh glides rapidly behind Zhou Ye as he hurries along the riverside scanning faces eagerly.\n[1.7s-3.7s] Suddenly his gaze snaps rigid forward, every step halting dead in complete stunned stillness!"),

    shot("E48", 3.6, "cut", True, [ZY, TW32],
         f"16:9 widescreen iconic telephoto 85mm over-the-shoulder New Year's Eve waterfront shot (clear dry winter night, warm amber overhead string lanterns, ZERO rain): frozen in foreground left stands {D_ZY_COAT}'s dark charcoal wool shoulder; fifteen meters ahead under glowing warm golden lanterns beside the river railing stands 32-year-old {D_TW32} (creamy-camel cashmere coat, soft low bun, ivory scarf) bending gracefully to hold a tiny blurred child's warm-red-coated hand!",
         "3D stylized donghua painful-discovery telephoto shot of 3D Zhou Ye and 3D Tang Wei from <Picture 1>.\n[0s-1.8s] Blurred holiday passersby drift softly across foreground shadow past Zhou Ye's completely frozen dark charcoal shoulder.\n[1.8s-3.7s] Fifteen meters ahead under radiant warm festive lanterns, serene 32-year-old Tang Wei bends lovingly smiling down at a small red-coated child beside the river railing."),

    shot("E49", 3.6, "cut", True, [TW32],
         f"16:9 widescreen warm festive-lantern telephoto 3D CG donghua medium shot by the river railing (clear dry winter night, zero rain). Beside smiling 32-year-old {D_TW32}, a softly out-of-focus tall man seen ONLY from rear-side silhouette tenderly adjusts her soft ivory wool scarf snugly around her neck—and {D_TW32} turns smoothly toward him beaming with the purest, most unclouded serene joyful smile imaginable!",
         "3D stylized donghua her-new-happiness shot of 3D Tang Wei from <Picture 1>.\n[0s-1.7s] Under glowing warm orange holiday lanterns beside the dark river, the softly blurred rear-silhouette husband figure gently tucks Tang Wei's ivory scarf neatly around her collar.\n[1.7s-3.7s] Tang Wei turns her radiant peaceful face up toward him with a luminous completely unburdened smile—time truly healed her completely."),

    shot("E50", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen festive-lantern-lit clear cold winter night 3D CG donghua close-up of 32-year-old {D_ZY_COAT} frozen fifteen meters away amidst blurred laughing holiday revelers: watching her radiant serene happiness across the warm lights, every drop of eager hope quietly drains from his pale face as his dark eyes glisten sharp red (strictly zero smile).",
         "3D stylized donghua silent-shattering close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.7s] Blurred warm orange lanterns and festive passersby drift indifferently past Zhou Ye's completely motionless figure.\n[1.7s-3.7s] Watching her fulfilled happy life from afar, his chest tightens silently and deep red rims his stunned dark eyes."),

    shot("E51", 3.5, "cut", True, [TW32],
         f"16:9 widescreen warm festive-lantern telephoto 3D CG donghua medium close-up by the river railing: completely unaware anyone from ten years ago stands nearby, radiant 32-year-old {D_TW32} laughs softly holding her little child's hand while pointing out excitedly over the dark starry river where fireworks are about to rise.",
         "3D stylized donghua serene-unaware-family shot of 3D Tang Wei from <Picture 1>.\n[0s-1.8s] Warm lantern light glows gently across Tang Wei's elegant low bun and creamy-camel cashmere coat as she points happily out over the shimmering dark river.\n[1.8s-3.7s] Warm peaceful joy surrounds her little family completely."),

    shot("E52", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen cold festive waterfront 3D CG donghua medium close-up of {D_ZY_COAT} standing completely motionless in the glowing night plaza: slowly, gently, his chilled right hand withdraws the freshly repaired open antique gold pocket watch from his dark charcoal coat pocket.",
         "3D stylized donghua withdrawing-watch shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.7s] Crisp cold river wind ruffles Zhou Ye's retro black hair as distant holiday crowds blur warmly around him.\n[1.7s-3.7s] Slowly he raises his open right palm looking down at the gleaming gold pocket watch ticking steadily in his hand."),

    shot("E53", 3.5, "cut", False, [],
         f"16:9 widescreen warm festive-bokeh extreme macro close-up looking down into Zhou Ye's open right palm at the waterfront plaza (clear dry night, zero rain): {WATCH_DESC} ticks smoothly and crisply—its slender gleaming brass hand advancing tick by inexorable tick just three ticks shy of the top midnight dot!",
         "3D cinema three-seconds-to-midnight macro from <Picture 1>.\n[0s-1.8s] Blurred warm orange festive plaza lanterns shimmer behind Zhou Ye's open palm as the slender brass hand of the resurrected gold pocket watch clicks steadily closer to the top midnight marker.\n[1.8s-3.7s] Ten long years narrow cleanly down to three final quiet ticks."),

    shot("E54", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen hushed cold waterfront plaza 3D CG donghua close-up of {D_ZY_COAT} lifting his red-rimmed eyes slowly back up from the ticking gold watch toward distant smiling Tang Wei: his throat swallows once heavily, tightly pressed lips trembling subtly—refusing to call her name or take even half a step to disturb her peace!",
         "3D stylized donghua silent-noble-choice close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.7s] Cold river wind brushes Zhou Ye's dark hair across his pale brow as warm orange festival light glints in his deeply reddened eyes.\n[1.7s-3.7s] Swallowing down ten years of unspoken longing with dignified quiet love, he makes his silent noble choice—zero intrusion."),

    shot("E55", 3.5, "cut", False, [],
         "16:9 widescreen dramatic clear cold winter river night sky wide shot above the festive dark waterfront: ONE lone brilliant blazing golden-white comet tail rockets whistling straight upward out of the dark river horizon into pitch-black starry midnight sky—counting down to zero!",
         "3D cinema first-firework-launch shot from <Picture 1>.\n[0s-1.8s] A dazzling single trail of bright golden sparks rockets rapidly straight upward from the dark river surface high into the clear starry winter night sky.\n[1.8s-3.7s] Right at the sky apex it reaches full height poised to detonate into New Year's glory!"),

    # === ACT 4: CHORUS 2 & EPIC GUITAR SOLO BRIDGE (3:13 - 4:42.5, 25 shots, 89.5s): MIDNIGHT FIREWORKS IGNITE, BITTERSWEET REVERIE & WATCH TICKING PAST MIDNIGHT ===
    shot("E56", 3.6, "cut", False, [],
         "16:9 widescreen breathtaking CLEAR COLD NEW YEAR'S EVE NIGHT wide shot over the dark wide river (ZERO rain): gigantic brilliant GOLDEN AND CRIMSON FIREWORKS EXPLODE massively across the black starry sky, illuminating the entire river surface and cheering waterfront silhouette crowd in blinding dazzling amber-red firelight!",
         "3D cinema midnight-fireworks-eruption wide shot from <Picture 1>.\n[0s-1.6s] Colossal golden chrysanthemum and crimson willow fireworks detonate simultaneously high over the wide black river, showering sparkling luminous light trails downward through clear cold night air.\n[1.6s-3.7s] Blazing reflections ignite across every gentle ripple of the vast river below."),

    shot("E57", 3.5, "cut", True, [TW32],
         f"16:9 widescreen radiant firework-lit New Year's Eve waterfront 3D CG donghua medium close-up by the river balustrade. Bathed in dazzling flickering golden and crimson sky reflections, serene 32-year-old {D_TW32} tilts her glowing face happily skyward beside her little family, beaming with unshadowed peaceful joy!",
         "3D stylized donghua Tang-Wei-in-fireworks shot of 3D Tang Wei from <Picture 1>.\n[0s-1.8s] Dazzling golden and crimson firework light shimmers vibrantly across Tang Wei's serene smiling eyes, ivory scarf, and camel cashmere coat.\n[1.8s-3.7s] Looking upward in total fulfilled happiness, she radiates peaceful sunlit warmth right in the middle of winter night."),

    shot("E58", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen blazing golden-and-crimson firework-lit 3D CG donghua medium shot on the waterfront plaza amidst blurred cheering silhouettes raising arms toward the sky (clear cold winter night, zero rain). Standing totally still like an island in the roaring celebration, {D_ZY_COAT} watches distant glowing Tang Wei with flickering fiery reflections dancing across his pale face and charcoal wool coat.",
         "3D stylized donghua still-island-in-fireworks shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Huge golden and red fireworks blossom continuously behind blurred cheering holiday silhouettes while flickering orange firelight dances across motionless Zhou Ye.\n[1.8s-3.7s] Surrounded by joyous celebration, he gazes across at her peaceful happiness with tender quiet reverence."),

    shot("E59", 3.5, "cut", False, [],
         f"16:9 widescreen blazing golden-firework-lit macro close-up down onto Zhou Ye's open palm: under flickering warm gold and crimson sky flashes, the slender brass hand of {WATCH_DESC} clicks cleanly, decisively STRAIGHT PAST THE TOP MIDNIGHT MARKER—completing the full ten-year term!",
         "3D cinema midnight-crossed macro from <Picture 1>.\n[0s-1.8s] Flickering golden firework light dances vividly across the pure geometric gold dial as the slender brass hand crosses cleanly over the crowning midnight dot.\n[1.8s-3.7s] Ten years have officially reached midnight—the promise is fulfilled."),

    shot("E60", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen blazing firework-lit New Year's Eve 3D CG donghua close-up of {D_ZY_COAT} looking down at the gold watch ticking smoothly past midnight in his hand—his thumb moves tenderly onto the hinged gold watch lid.",
         "3D stylized donghua thumb-on-lid close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Blazing golden-red sky blooms illuminate Zhou Ye's quiet glistening eyes as he looks gently down at the ticking watch he spent ten years fixing.\n[1.8s-3.7s] Soft peaceful acceptance begins warming the grief in his gaze."),

    shot("E61", 3.5, "cut", False, [],
         "16:9 widescreen dazzling clear-winter-sky wide shot of continuous soaring golden willow and sparkling silver-crimson fireworks bursting gracefully one after another above the glittering dark river while bright falling embers drift slowly down toward the water.",
         "3D cinema cascading-firework-sparks shot from <Picture 1>.\n[0s-1.8s] Vast sparkling golden willow firework plumes bloom gracefully across the clear black starry sky, cascading thousands of slow drifting embers downward.\n[1.8s-3.7s] Shimmering mirror ribbons of gold and red dance continuously across the dark river."),

    shot("E62", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen quiet poignant firework-lit 3D CG donghua medium shot. Lowering his gaze from the blazing sky for a moment, {D_ZY_COAT} sees the exact same weathered river pier planks beneath his vintage leather boots where 22-year-old Tang Wei stood ten autumns ago.",
         "3D stylized donghua pier-echo shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Golden firework light flickers across Zhou Ye's dark wool coat and the weathered wooden pier planks as memories of 2016 rush gently back.\n[1.8s-3.7s] Ten years dissolve for one brief heartbeat between past mist and present firelight."),

    shot("E63", 3.5, "dissolve", True, [ZY, TW22],
         f"16:9 widescreen poetic 2016 autumn-mist memory flash 3D CG donghua medium shot on the quiet foggy wooden pier (dry mist, zero rain): young {D_TW22} in her pale-beige coat and deep burgundy scarf smiling softly as she closes young {D_ZY_COAT}'s hand around the watch.",
         "3D stylized donghua 2016-memory-echo of 3D Tang Wei and 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Soft glowing dry autumn mist swirls tenderly around their younger selves on the quiet lamp-lit timber pier.\n[1.8s-3.7s] That tender ten-year promise now shines without bitterness."),

    shot("E64", 3.5, "cut", True, [ZY, ZYW],
         f"16:9 widescreen brief poetic dark-workshop memory flash 3D CG donghua medium close-up: {D_ZY_WORK} bent faithfully under the warm green-shaded banker's lamp surrounded by gently swaying brass wall pendulums—remembering every lonely midnight that shaped him.",
         "3D stylized donghua workshop-years-echo of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Warm amber banker's lamp glow illuminates Zhou Ye's dedicated artisan hands amidst swinging background clock pendulums.\n[1.8s-3.7s] Every sleepless hour finally makes gentle sense."),

    shot("E65", 3.5, "cut", False, [],
         "16:9 widescreen golden amber memory-flash extreme macro shot inside the antique gold pocket watch: intricate gleaming interlocking brass gears spinning joyfully in crisp synchronized beauty!",
         "3D cinema golden-gears-turning echo from <Picture 1>.\n[0s-1.8s] Interlocking golden brass watch gears spin fluently and tirelessly beneath warm amber highlights.\n[1.8s-3.7s] He did not fail—he fixed time itself."),

    shot("E66", 3.6, "dissolve", False, [],
         "16:9 widescreen dramatic clear-night wide shot snapping cleanly back to the blazing 2026 New Year's Eve waterfront plaza as huge twin crimson-and-gold peony fireworks erupt skyward above the cheering shoreline and dark sparkling river (ZERO rain).",
         "3D cinema return-to-fireworks wide shot from <Picture 1>.\n[0s-1.8s] Huge blazing crimson and golden peony fireworks burst magnificently over the dark wide river, illuminating blurred celebrating crowds along the pier.\n[1.8s-3.7s] Sparkling golden light rain drifts steadily through the crisp winter air."),

    shot("E67", 3.5, "cut", True, [TW32],
         f"16:9 widescreen luminous firework-lit 3D CG donghua close-up across the plaza of radiant 32-year-old {D_TW32} smiling warmly with glowing amber-lit eyes as golden fireworks reflect softly on her peaceful face and ivory cashmere scarf.",
         "3D stylized donghua Tang-Wei-radiance close-up of 3D Tang Wei from <Picture 1>.\n[0s-1.8s] Shimmering golden firework sparks reflect softly across Tang Wei's serene smiling eyes and elegant low bun.\n[1.8s-3.7s] Complete unshadowed peace radiates from her happy face."),

    shot("E68", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen dramatic guitar-solo 3D CG donghua orbiting medium close-up around 32-year-old {D_ZY_COAT} standing tall in blazing gold and red firework reflections on the pier (ZERO rain): his chest rises deeply as ten years of ache begin transforming into towering mature grace!",
         "3D stylized donghua guitar-solo-catharsis orbit of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Camera sweeps gracefully around Zhou Ye's tall charcoal-overcoat silhouette while colossal golden and red fireworks roar behind blurred celebrating crowds.\n[1.8s-3.7s] Crisp river wind lifts his retro black hair as quiet towering strength fills his deep dark eyes."),

    shot("E69", 3.5, "cut", False, [],
         "16:9 widescreen grand soaring clear-winter-night sky shot during the roaring guitar solo: waves of dazzling golden, silver, and crimson chrysanthemum fireworks bloom across the entire river sky sending cascading trails of sparkling embers drifting endlessly down toward shimmering black water!",
         "3D cinema guitar-solo firework symphony from <Picture 1>.\n[0s-1.8s] Layer upon layer of gigantic golden and crimson fireworks detonate harmoniously across the crisp starry sky above the gleaming dark river.\n[1.8s-3.7s] Sparkling curtains of glowing embers drift softly down across the night horizon."),

    shot("E70", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen intense golden-firelit 3D CG donghua close-up of {D_ZY_COAT} gazing across the roaring plaza toward distant Tang Wei one steady, deep, unhurried time—memorizing her safe happy smile forever in his heart.",
         "3D stylized donghua memorizing-her-smile close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Flickering golden-amber firework light dances across Zhou Ye's sculpted cheek and deep glistening eyes.\n[1.8s-3.7s] The tense furrow held between his brows for ten full years begins softening completely away."),

    shot("E71", 3.5, "cut", False, [],
         "16:9 widescreen vibrant clear-night close-up over the dark river balustrade: blazing orange and crimson firework reflections shimmer wildly across rippling dark winter river water beside softly swaying warm holiday lantern strings.",
         "3D cinema river-fire-reflections shot from <Picture 1>.\n[0s-1.8s] Rippling black winter river water reflects dazzling cascading trails of liquid gold and crimson fireworks while warm pier lanterns bob gently in crisp breeze.\n[1.8s-3.7s] The crescendo nears its ultimate emotional peak."),

    shot("E72", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen poised firework-lit 3D CG donghua medium close-up of {D_ZY_COAT} raising his open right palm bearing the smoothly ticking antique gold pocket watch cleanly into blazing warm golden sky glow, his right thumb resting lovingly on the hinged brass lid.",
         "3D stylized donghua poised-for-closure shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Blazing golden fireworks bloom behind Zhou Ye as he glances softly down at the running antique gold watch resting in his warm palm.\n[1.8s-3.7s] With tender deliberate finality, his thumb prepares to close the lid."),

    shot("E73", 3.5, "cut", False, [],
         "16:9 widescreen electric guitar-solo crescendo wide shot looking straight up through clear starry winter night sky as a breathtaking mega-burst of shimmering pure-gold willow fireworks spans the entire 16:9 frame showering blazing gold starlight!",
         "3D cinema mega-gold-firework crescendo from <Picture 1>.\n[0s-1.8s] An immense pure-gold willow firework blooms across the entire starry sky, raining shimmering trails of blazing liquid gold downward.\n[1.8s-3.7s] Dazzling radiance heralds the ultimate final chorus!"),

    shot("E74", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen blazing golden-lit 3D CG donghua close-up of {D_ZY_COAT} shutting his glistening eyes briefly in deep peaceful exhale as glowing gold embers reflect off his dark wool coat collar—completely ready to let go.",
         "3D stylized donghua peaceful-exhale close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Golden firework light bathes Zhou Ye's serene face as he draws one deep cleansing breath and opens his dark eyes completely clear.\n[1.8s-3.7s] Everything heavy falls softly away."),

    shot("E75", 3.5, "cut", True, [TW32],
         f"16:9 widescreen distant warm-firelit telephoto 3D CG donghua medium shot of radiant 32-year-old {D_TW32} smiling happily beside her blurred family under falling golden sky light—safe, warm, and whole.",
         "3D stylized donghua final-glimpse-of-her-peace shot of 3D Tang Wei from <Picture 1>.\n[0s-1.8s] Dazzling golden firework rain lights Tang Wei's gentle serene smile as she holds her little child's hand beside the river railing.\n[1.8s-3.7s] That warm unclouded happiness is the only cure he ever truly needed."),

    shot("E76", 3.5, "cut", False, [],
         f"16:9 widescreen blazing golden-firework macro close-up of Zhou Ye's hands holding {WATCH_DESC}: with extraordinary gentle reverence, his right thumb presses the hinged antique gold lid smoothly downward until it snaps cleanly, lovingly SHUT!",
         "3D cinema Peak-1 closing-watch-lid macro from <Picture 1>.\n[0s-1.5s] Under glowing golden firework light, Zhou Ye's right thumb lowers the gleaming antique gold pocket watch lid gently downward over the smoothly ticking geometric dial.\n[1.5s-3.7s] With one crisp tender snap, the gold cover clicks lovingly shut—treasuring the memory forever without clinging."),

    shot("E77", 3.6, "cut", True, [ZY, ZYC],
         f"16:9 widescreen iconic Peak-1 firework-lit 3D CG donghua medium close-up on the bustling clear-night waterfront plaza (ZERO rain): as colossal golden and crimson fireworks erupt magnificently across the starry sky behind him, {D_ZY_COAT} gently tucks the freshly closed, smoothly ticking antique gold pocket watch carefully inside the left inner chest pocket of his dark charcoal wool overcoat right over his heart!",
         "3D stylized donghua Peak-1 tucking-watch-over-heart shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.7s] Colossal golden and crimson fireworks blossom across the starry river sky behind Zhou Ye as he opens his dark charcoal overcoat lapel smoothly.\n[1.7s-3.7s] With sacred quiet care, he slides the closed ticking gold pocket watch snugly inside his left chest pocket right against his heart and rests his palm softly over it."),

    shot("E78", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen blazing golden-lit 3D CG donghua close-up of {D_ZY_COAT} resting his right hand briefly flat over his left wool overcoat chest pocket where the watch beats quietly in rhythm with his own heart, eyes deeply serene.",
         "3D stylized donghua hand-over-heart close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Blazing warm firework reflections dance smoothly across Zhou Ye's dark wool coat as his hand presses gently once over his left heart pocket.\n[1.8s-3.7s] Lifting his eyes one last time toward distant smiling Tang Wei, a profound gentle peace fills his whole face."),

    shot("E79", 3.5, "cut", False, [],
         "16:9 widescreen roaring celebratory clear-night waterfront wide shot: dozens of blurred jubilant holiday couples and friends cheer and hug joyfully beneath showering curtains of golden and crimson firework sparks over the shimmering dark river.",
         "3D cinema jubilant-crowd-contrast shot from <Picture 1>.\n[0s-1.8s] Showering golden firework light rains down across joyous blurred silhouettes cheering and embracing along the festive waterfront.\n[1.8s-3.7s] Amidst the roaring festive joy, camera glides back to one quiet dignified figure."),

    shot("E80", 3.7, "cut", True, [ZY, ZYC],
         f"16:9 widescreen devastatingly beautiful Peak-2 firework-lit 3D CG donghua front close-up on the waterfront plaza (ZERO rain): watching distant smiling Tang Wei one very last time as brilliant golden fireworks blaze across the starry sky behind him, ten years of tight restraint melt completely off {D_ZY_COAT}'s brow—a single blazing hot tear glides smoothly down his cheek right as a genuinely radiant, completely liberated, deeply peaceful CLOSED-LIPS SMILE blooms across his face!",
         "3D stylized donghua Peak-2 smiling-through-one-tear climax of 3D Zhou Ye from <Picture 1>.\n[0s-1.6s] Brilliant golden and crimson fireworks ignite across the starry sky behind Zhou Ye as his ten-year rigid brow finally softens completely.\n[1.6s-3.7s] One solitary bright glistening tear rolls down his firelit cheek while a deeply genuine, completely liberated closed-lips smile warms his soulful eyes—truly wishing her happiness!"),

    # === ACT 5: FINAL CHORUS EXIT & DAWN FERRY OUTRO (4:42.5 - 6:03.65, 22 shots, 80.5s): WALKING AGAINST CHEERING CROWD, BOARDING LAST FERRY & BREAKING DAWN OVER WIDE RIVER ===
    shot("E81", 3.6, "cut", True, [ZY, ZYC],
         f"16:9 widescreen iconic slow-motion firework-lit 3D CG donghua medium-to-wide pull-back on the waterfront plaza: smiling softly with tear-shined eyes, {D_ZY_COAT} pivots cleanly and decisively 180 degrees away from the roaring firework skyline, walking calmly and steadily AGAINST the surging tide of jubilant cheering revelers toward the quiet shadowed river pier!",
         "3D stylized donghua graceful-exit-against-crowd of 3D Zhou Ye from <Picture 1>.\n[0s-1.7s] Beneath cascading showers of golden firework light, Zhou Ye turns cleanly away from the blazing waterfront with quiet dignified grace.\n[1.7s-3.7s] Striding steadily straight against the flowing joyful crowd with hands tucked calmly in his charcoal overcoat, he leaves the noisy past behind."),

    shot("E82", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen firework-lit clear-night 3D CG donghua rear tracking medium shot following {D_ZY_COAT}'s tall upright dark charcoal overcoat back moving calmly out of the warm orange lantern glare into the peaceful cool deep-blue shadow of the late-night ferry dock.",
         "3D stylized donghua stepping-into-peaceful-night shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Walking smoothly away from warm cheering holiday lantern glow into cool tranquil starlit river quiet, Zhou Ye's stride is lighter and steadier than it has been in ten years.\n[1.8s-3.7s] Distant fading fireworks twinkle gently behind his composed shoulders."),

    shot("E83", 3.5, "cut", False, [],
         "16:9 widescreen poetic clear-winter-night wide river shot right after midnight: the very last colossal golden firework dissolves smoothly into hundreds of tiny delicate glowing embers drifting slowly downward toward the calm glassy deep-blue river surface.",
         "3D cinema last-embers-falling wide shot from <Picture 1>.\n[0s-1.8s] The final fading golden firework trails melt gracefully into fine drifting glowing sparks floating gently down toward the tranquil deep-blue river.\n[1.8s-3.7s] Loud festival excitement hushes cleanly back into vast serene river silence."),

    shot("E84", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen serene deep-blue after-midnight 3D CG donghua medium shot at the quiet wooden late-night ferry dock lit by warm white deck lamps (zero rain): {D_ZY_COAT} steps calmly across the timber boarding gangplank onto the nearly empty last night river ferry.",
         "3D stylized donghua boarding-last-ferry shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Warm white ferry deck lamps glow softly over dark tranquil river ripples as Zhou Ye walks calmly aboard the quiet late-night vessel.\n[1.8s-3.7s] Ten years ago the ferry carried her away; tonight the ferry carries him into freedom."),

    shot("E85", 3.5, "cut", False, [],
         "16:9 widescreen tranquil deep-blue after-midnight wide shot of the vintage river ferry glowing softly with warm white deck lights pulling smoothly away from the twinkling festive waterfront pier out into the vast calm deep-blue open river.",
         "3D cinema last-ferry-departure wide shot from <Picture 1>.\n[0s-1.8s] The warm-lit vintage river ferry glides smoothly off the wooden dock out across glassy deep-indigo open water, churning a soft delicate silver wake behind.\n[1.8s-3.7s] The distant glowing orange holiday shoreline recedes gently smaller across the dark river."),

    shot("E86", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen tranquil deep-blue midnight ferry deck 3D CG donghua side close-up leaning relaxed against the cool iron deck railing (clear crisp night breeze, ZERO rain): clean river wind lifts {D_ZY_COAT}'s retro jet-black hair gently while distant shore lights shatter into soft golden sparkles across the gliding dark water.",
         "3D stylized donghua ferry-railing-breeze close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Crisp refreshing river breeze sweeps steadily through Zhou Ye's retro black hair and charcoal coat collar while distant shoreline lights shimmer gently across dark passing water.\n[1.8s-3.7s] Completely unburdened, he closes his eyes calmly for a moment drinking in the cool clean air."),

    shot("E87", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen tranquil deep-blue ferry deck 3D CG donghua close-up of {D_ZY_COAT} slowly opening his dark eyes clear, rested, and peaceful under cool starlight as distant receding city lights glitter softly behind him.",
         "3D stylized donghua clear-eyes close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Soft white ferry deck glow warms Zhou Ye's calm poised profile while dark river wind stirs his hair lightly.\n[1.8s-3.7s] Not a shred of bitter regret remains—only quiet deep serenity."),

    shot("E88", 3.5, "cut", False, [],
         "16:9 widescreen poetic warm-white deck-light close-up on Zhou Ye's left dark charcoal wool overcoat chest lapel: his calm right hand lifts gently and lays flat over his left inner chest pocket where the freshly repaired gold pocket watch rests ticking smoothly against his heart—patting it gently twice with quiet fond affection before dropping peacefully away!",
         "3D cinema patting-heart-pocket callback from <Picture 1>.\n[0s-1.7s] Under soft warm white ferry deck light, Zhou Ye's relaxed hand rests gently over his left charcoal wool coat chest pocket feeling the quiet steady heartbeat of the repaired watch.\n[1.7s-3.7s] Giving two tender grateful light pats to the treasured memory inside, his hand lowers peacefully into his coat pocket."),

    shot("E89", 3.5, "cut", False, [],
         "16:9 widescreen serene late-night wide shot looking back from the moving ferry stern across vast shimmering deep-blue water: the bright festive shoreline and distant glowing city shrink gently into tiny warm twinkling dots along the dark horizon.",
         "3D cinema receding-shoreline-wake shot from <Picture 1>.\n[0s-1.8s] The ferry's white frothy wake stretches straight and smooth across vast glassy deep-blue river water leading back toward the shrinking distant festive lights.\n[1.8s-3.7s] The past grows small, gentle, and completely at peace."),

    shot("E90", 3.5, "dissolve", False, [],
         "16:9 widescreen serene pre-dawn wide river horizon shot looking forward past the ferry bow (dry crisp dawn mist thinning away): along the wide eastern river horizon, the very first delicate translucent streak of clear cyan-gold dawn light breaks cleanly across the dark indigo sky!",
         "3D cinema river-dawn-break wide shot from <Picture 1>.\n[0s-1.8s] Thin pale river mist drifts softly aside revealing a luminous expanding ribbon of pale cyan-gold early dawn breaking across the far wide river horizon.\n[1.8s-3.7s] Gentle shimmering ripples catch the very first delicate morning light."),

    shot("E91", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen luminous pale cyan-gold breaking-dawn 3D CG donghua medium shot walking smoothly forward to the open front bow of the vintage river ferry: hands resting comfortably in his charcoal wool overcoat pockets, {D_ZY_COAT} steps straight into the crisp brightening morning breeze looking out toward the far opposite shore!",
         "3D stylized donghua stepping-to-ferry-bow shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Fresh crisp dawn river wind sweeps Zhou Ye's retro black hair and charcoal coat cleanly back as he strides comfortably to the open front ferry bow.\n[1.8s-3.7s] Luminous pale cyan-and-gold dawn sky brightens across his calm uplifted face."),

    shot("E92", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen radiant pale cyan-gold dawn 3D CG donghua close-up at the open ferry bow: taking in a deep clean lungful of fresh morning river air as thinning dawn mist glows golden-blue behind him, {D_ZY_COAT} wears an effortless, genuinely peaceful, forward-looking closed-lips smile!",
         "3D stylized donghua dawn-freedom close-up of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Crisp morning breeze lifts Zhou Ye's dark hair as luminous pale gold dawn rays illuminate his serene rested face.\n[1.8s-3.7s] His eyes shine clear and gentle with an unclouded peaceful smile welcoming his next ten years."),

    shot("E93", 3.5, "cut", False, [],
         "16:9 widescreen luminous pale cyan-gold dawn wide shot looking forward past the gently cutting ferry bow across boundless calm shimmering river water: gentle thinning morning mist reveals the crisp welcoming skyline of the far sunlit shore.",
         "3D cinema approaching-far-shore POV from <Picture 1>.\n[0s-1.8s] The vintage iron ferry bow slices cleanly through calm shimmering pale cyan-gold morning water sending gentle glistening silver waves outward.\n[1.8s-3.7s] Ahead across the clearing mist, bright dawn sunbeams gently gild the distant shore."),

    shot("E94", 3.5, "cut", True, [ZY, ZYC],
         f"16:9 widescreen luminous breaking-dawn 3D CG donghua medium wide shot orbiting slowly around {D_ZY_COAT} standing tall and serene at the ferry bow against vast glowing pale-gold and cool-cyan morning clouds.",
         "3D stylized donghua heroic-dawn-calm orbit of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Camera sweeps gracefully around Zhou Ye's calm tall silhouette standing freely at the front ferry railing while golden morning light spreads across the river.\n[1.8s-3.7s] He stands completely whole—no longer trapped inside a frozen room."),

    shot("E95", 3.5, "cut", False, [],
         "16:9 widescreen serene breaking-dawn river close-up of pale cyan-gold sunlight shimmering warmly across endless gentle river ripples while a pair of sleek white river gulls glides effortlessly across the brightening dawn mist.",
         "3D cinema dawn-gulls-over-river shot from <Picture 1>.\n[0s-1.8s] Two graceful white river gulls glide effortlessly through glowing pale cyan-gold morning mist above shimmering gentle river swells.\n[1.8s-3.7s] Fresh morning clarity fills every corner of the open water."),

    shot("E96", 3.5, "cut", False, [],
         "16:9 widescreen warm quiet morning interior echo cutaway inside Zhou Ye's vintage watchmaker workshop: crisp pale golden morning sunlight beams through the clean window onto his tidy walnut workbench—dozens of repaired antique wall clocks ticking peacefully in gentle sunlit harmony while his old leather apron rests folded calmly on the chair.",
         "3D cinema sunlit-workshop-peace cutaway from <Picture 1>.\n[0s-1.8s] Crisp golden dawn sunbeams stream across the peaceful sunlit watchmaker workbench while rows of antique wall clock pendulums swing serenely in unison.\n[1.8s-3.7s] Even the quiet old room now breathes clean morning light."),

    shot("E97", 3.5, "dissolve", True, [ZY, ZYC],
         f"16:9 widescreen luminous pale-gold dawn 3D CG donghua rear medium wide shot on the ferry bow: framed softly by morning river mist parting ahead, {D_ZY_COAT} gazes peacefully out across the limitless sunlit water.",
         "3D stylized donghua tranquil-bow-rear shot of 3D Zhou Ye from <Picture 1>.\n[0s-1.8s] Crisp morning wind flutters Zhou Ye's dark charcoal wool overcoat gently as pale golden dawn spreads across the wide tranquil river.\n[1.8s-3.7s] Camera begins gliding smoothly upward and back off the ferry stern."),

    shot("E98", 3.5, "cut", False, [],
         "16:9 widescreen sweeping pale cyan-gold breaking-dawn wide shot pulling smoothly back from the vintage river ferry cruising steadily across vast gleaming morning river water, tracing a crisp straight foamy white wake trail behind it.",
         "3D cinema ferry-wake-pullback wide shot from <Picture 1>.\n[0s-1.8s] Camera pulls gracefully back and upward as the vintage ferry glides steadily across broad glowing cyan-gold river water leaving a crisp straight white water trail.\n[1.8s-3.7s] Thin glowing dawn mist lifts smoothly off the glassy river surface."),

    shot("E99", 3.5, "cut", False, [],
         "16:9 widescreen soaring pale-gold breaking-dawn aerial wide shot high above the vast open river: the steady little ferry sails unwaveringly toward the bright golden horizon while distant morning clouds blush luminous peach and pale gold.",
         "3D cinema soaring-river-aerial shot from <Picture 1>.\n[0s-1.8s] Rising steadily higher over the majestic shimmering pale-gold river, the solitary ferry charts a clean unwavering white line toward the brightening far horizon.\n[1.8s-3.7s] Vast serene openness replaces every narrow wall of the past."),

    shot("E100", 3.6, "cut", False, [],
         "16:9 widescreen poetic pale cyan-gold dawn sky panorama over the vast shimmering morning river: luminous sunlit clouds unfold smoothly across clear golden-blue sky while glistening light dances endlessly over calm water ripples.",
         "3D cinema luminous-dawn-sky shot from <Picture 1>.\n[0s-1.8s] Soft morning light spreads smoothly across boundless glowing cyan-gold sky and calm shimmering river swells.\n[1.8s-3.7s] Time flows freely, effortlessly, and warmly onward."),

    shot("E101", 3.6, "cut", False, [],
         "16:9 widescreen breathtaking grand aerial panorama of the vast shimmering cyan-gold breaking-dawn river: far below, the tiny steady river ferry leaves a straight delicate silver-white ribbon stretching peacefully all the way toward bright sunrise light!",
         "3D cinema silver-ribbon-wake panorama from <Picture 1>.\n[0s-1.8s] Camera drifts calmly over the endless glittering cyan-gold morning river watching the tiny ferry glide steadily forward leaving a razor-straight silver wake.\n[1.8s-3.7s] Poignant, mature, hard-won serenity fills the entire wide canvas."),

    shot("E102", 3.8, "cut", False, [],
         "16:9 widescreen breathtaking final wide breaking-dawn river horizon panorama bathed in gentle luminous pale-gold and cool-cyan sky: the tiny ferry nears the sunlit far horizon as soft dawn light glows timelessly across peaceful endless water.",
         "3D cinema final dawn-healing fade from <Picture 1>.\n[0s-1.8s] Gentle golden dawn ripples shimmer smoothly across the immense serene river as the tiny ferry sails peacefully toward bright morning light.\n[1.8s-3.7s] Camera holds timeless and calm as the final tender electric guitar note fades softly away."),
]

SCENE_TAGS = [
    [0.0, 5.0, "2016 · 秋江薄雾旧渡轮码头"],
    [60.0, 65.0, "钟表工坊 · 停摆的十年"],
    [140.0, 145.0, "2026 跨年夜 · 齿轮复活"],
    [164.0, 169.0, "跨年江畔 · 漫天灯火"],
    [282.0, 287.0, "零点烟花 · 合盖退场"],
    [325.0, 330.0, "破晓尾班渡轮 · 下一个十年"],
]

dissolves = sum(1 for s in SHOTS[:-1] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song #3 解药: shots={len(SHOTS)} | dissolves={dissolves} | raw={raw_sum:.2f}s | net={net_dur:.2f}s (audio=363.65s) | lyrics={len(VERIFIED_LYRICS)}")

manifest = {
    "song": "解药",
    "prefix": "s3_antidote_manju",
    "title": "解药",
    "artist": "H.M.G 乐队",
    "target_dur": 363.65,
    "audio_path": str(SONG / "audio" / "song_master.mp3"),
    "output_mp4": str(WORK / "out" / "解药_3D动态AI漫剧完整版_1080p.mp4"),
    "lyrics_json": str(WORK / "verified_full_lyrics.json"),
    "scene_tags": SCENE_TAGS,
    "characters": CHARACTERS,
    "shots": SHOTS,
}
(WORK / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", WORK / "manifest.json")
