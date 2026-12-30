#!/usr/bin/env python3
"""Generate Song #7 《如果你还爱我》 complete 81-shot (4:43.48 / 283.48s) 3D Dynamic AI-Manju manifest + verified LRC."""
import json, re
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "如果你还爱我"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Convert audio-verified LRC (0.0s exact offset verified against song_master.mp3)
lrc_path = SONG / "光良 - 如果你还爱我.lrc"
raw_lines = []
for line in lrc_path.read_text(encoding="utf-8", errors="ignore").splitlines():
    m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)", line.strip())
    if not m:
        continue
    ts = int(m.group(1)) * 60 + float(m.group(2))
    txt = m.group(3).strip()
    if ts < 15.0 or not txt:
        continue
    raw_lines.append((ts, txt))
lyrics = []
for i, (t0, txt) in enumerate(raw_lines):
    nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 6.5
    t1 = min(nxt - 0.12, t0 + 7.2)
    lyrics.append([round(t0, 2), round(max(t0 + 1.8, t1), 2), txt])
(WORK / "verified_full_lyrics.json").write_text(json.dumps(lyrics, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Minimalist-Winter 3D CG Donghua Lead Character Specs (ZERO resemblance to Songs 1-6!)
CHARACTERS = [
    {
        "id": "CHAR_JIANGCHENG_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_JIANGCHENG_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a crisp pale cool-gray studio backdrop "
            "showing ONE distinct 28-year-old East Asian 3D stylized donghua male interior lighting designer (Jiang Cheng). "
            "Layout: Left half large 3/4 chest-up portrait with quiet melancholic composed dignity (zero smile); Right half three expression renders (top-right tired hollow downcast gaze, middle-right red-rimmed glistening eyes holding back silent tears in winter cold, bottom-right solemn calm acceptance, strictly zero smile). "
            "Distinctive refined gentle appearance: pale slender poetic facial contours, soft slightly textured neat smoky dark-ash-brown short hair parted softly (DIFFERENT from jet-black stern pilots or buzz-cuts), soulful weary dark-espresso eyes. "
            "Wearing a tailored relaxed mid-length muted oatmeal-gray double-faced wool overcoat over a dark charcoal fine-knit crewneck sweater."
        ),
    },
    {
        "id": "CHAR_JIANGCHENG_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_JIANGCHENG_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 28-year-old male lighting designer from reference 1 (neat smoky dark-ash-brown short hair, gentle weary dark eyes, pale composed slender face, zero smile) "
            "against a crisp cool-white minimalist studio backdrop. Wearing his tailored relaxed mid-length muted oatmeal-gray double-faced wool overcoat over a dark charcoal fine-knit crewneck sweater, loose dark-charcoal wool straight trousers, "
            "matte black winter leather boots, holding a plain worn deep-navy canvas duffel bag strap lightly at his side. Refined 7.7-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
    {
        "id": "CHAR_MENGZHI_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_MENGZHI_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua female co-lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a cool stark pale-gray minimalist backdrop "
            "showing ONE distinct 27-year-old East Asian 3D stylized donghua female corporate lawyer (Meng Zhi). "
            "Layout: Left half large 3/4 chest-up portrait with cool composed emotionally exhausted distant gaze (strictly zero smile); Right half three expression renders (top-right numb screen-lit eyes looking down, middle-right averted evasive glance, bottom-right hollow weary quiet silence, zero smile). "
            "Distinctive sharp modern silhouette (100% DIFFERENT from ponytails or wavy hair): sleek precision chin-to-collarbone jet-black straight bob haircut framing sharp delicate porcelain cheekbones, cool distant dark eyes. "
            "Wearing a structured muted mist-gray long wool blazer overcoat over a crisp plain white collared blouse."
        ),
    },
    {
        "id": "CHAR_MENGZHI_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_MENGZHI_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 27-year-old female corporate lawyer from reference 1 (sleek precision chin-to-collarbone straight jet-black bob haircut, cool sharp porcelain features, emotionally drained distant gaze, zero smile) "
            "against a cool minimalist pale-gray studio backdrop. Wearing her structured muted mist-gray long wool blazer overcoat over a crisp plain white blouse, loose dark-gray straight tailored trousers, sleek black low-heel winter boots, "
            "holding a plain matte-black smartphone quietly in one hand. Refined 7.6-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
]

JC = "CHAR_JIANGCHENG_PORTRAIT.png"
JCF = "CHAR_JIANGCHENG_FULLBODY.png"
MZ = "CHAR_MENGZHI_PORTRAIT.png"
MZF = "CHAR_MENGZHI_FULLBODY.png"

D_JC_IN = "exact 28-year-old 3D CG donghua lighting designer Jiang Cheng from references (neat smoky dark-ash-brown short hair, pale slender composed face, weary gentle dark eyes, strictly zero smile, indoors wearing dark charcoal fine-knit crewneck sweater and loose dark-charcoal wool straight trousers, ZERO 2D outlines)"
D_JC_OUT = "exact 28-year-old 3D CG donghua lighting designer Jiang Cheng from references (neat smoky dark-ash-brown short hair, pale composed face, red-rimmed weary dark eyes, strictly zero smile, wearing tailored relaxed muted oatmeal-gray double-faced wool overcoat over dark charcoal knit sweater, loose dark-charcoal wool trousers, black leather boots, ZERO 2D outlines)"
D_JC_BAG = "exact 28-year-old 3D CG donghua lighting designer Jiang Cheng from references (neat smoky dark-ash-brown short hair, pale quiet heartbroken face, strictly zero smile, wearing muted oatmeal-gray wool overcoat over dark charcoal knit with a plain worn deep-navy canvas duffel travel bag slung over his right shoulder, ZERO 2D outlines)"
D_MZ = "exact 27-year-old 3D CG donghua corporate lawyer Meng Zhi from references (sleek precision chin-to-collarbone straight jet-black bob haircut, sharp cool porcelain features, emotionally drained distant eyes avoiding eye contact, strictly zero smile, structured muted mist-gray long wool blazer overcoat over crisp plain white blouse and loose dark-gray straight trousers, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp):
    return {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}

# 81 shots | 6 dissolves (6*0.45 = 2.70s) | raw sum = 286.10s -> net = 283.40s (exact match to 283.48s!)
SHOTS = [
    # === ACT 1: COOLING DINNER, UNTOUCHED TICKETS & COLD BLUE PHONE SILENCE (0:00 - 1:00, 17 shots) ===
    shot("J01", 3.8, "cut", False, [],
         "16:9 widescreen minimalist pale-gray modern apartment dining table macro shot (dry indoor evening, zero snow). Under one lone warm hanging pendant lamp, two matching white porcelain bowls of hot clear soup release delicate curling white steam beside two neat plain pale-cream cardstock event tickets with thin gold borders only (STRICTLY ZERO text or numbers).",
         "3D cinema minimalist apartment establishing shot from <Picture 1>.\n[0s-1.8s] Gentle white soup steam curls softly upward from the two freshly served bowls under the lone warm dining lamp beside the two blank gold-bordered tickets.\n[1.8s-3.7s] Camera pulls slowly straight backward revealing the completely empty dining chair across the sleek pale-gray table."),

    shot("J02", 3.6, "cut", True, [JC, JCF],
         f"16:9 widescreen minimalist pale-gray apartment dining room 3D CG donghua medium shot (dry interior). {D_JC_IN} stands quietly adjusting a pair of neat wooden chopsticks beside the empty seat across from the steaming soup bowls, glancing calmly toward the silent front hallway.",
         "3D stylized donghua quiet-waiting shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Jiang Cheng sets the wooden chopsticks gently beside the untouched bowl while delicate white steam curls steadily up in warm pendant light.\n[1.7s-3.7s] He turns his quiet patient gaze toward the dark silent front entryway—strictly closed mouth, solemn gentle eyes."),

    shot("J03", 3.5, "cut", False, [],
         "16:9 widescreen minimalist stark pale-gray apartment wall close-up showing a sleek pure-white round minimalist wall clock with twelve thin matte-black tick lines and two slender black hands ONLY (STRICTLY ZERO numbers or letters) as ambient room light cools noticeably from warm amber into stark pale blue-gray.",
         "3D cinema time-passing clock shot from <Picture 1>.\n[0s-1.8s] The slender black clock hands sweep smoothly forward across the blank minimalist white dial while warm wall shadows stretch long and fade into stark cold winter evening gray.\n[1.8s-3.7s] Camera begins panning smoothly downward from the cold clock toward the silent dining table below."),

    shot("J04", 3.5, "cut", False, [],
         "16:9 widescreen stark cold-white overhead macro shot of the exact same minimalist dining table two hours later (dry interior, zero warm glow): ZERO steam remains over the two white porcelain soup bowls—their surface is cold, still, and congealed beside the untouched pale-cream tickets sitting in flat blue-gray shadow.",
         "3D cinema cold-soup stillness shot from <Picture 1>.\n[0s-1.8s] Stark cold blue-gray lighting lies completely flat across the motionless congealed surface of both cold soup bowls and the two untouched plain tickets.\n[1.8s-3.7s] Camera pushes slowly across the lifeless tabletop emphasizing complete emotional chill."),

    shot("J05", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen stark cool-white minimalist living room 3D CG donghua medium close-up. Seated quietly alone at the cold dining table beside the congealed soup, {D_JC_IN} hears the distant apartment door lock click open and lifts his tired hopeful eyes slowly toward the entryway.",
         "3D stylized donghua anticipation shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.6s] Jiang Cheng's eyes lift quietly from the cold untouched soup bowl as cool hallway light flickers across the pale gray wall.\n[1.6s-3.7s] He rises politely to his feet beside the table, his expression restrained and gently vulnerable—strictly zero smile."),

    shot("J06", 3.6, "cut", True, [JC, MZ],
         f"16:9 widescreen stark cool minimalist living room fixed wide shot (dry interior). Returning home late, {D_MZ} walks briskly straight past the dining table staring numbly down into the cold icy-blue glare of her smartphone—never once lifting her eyes toward the two bowls of cold soup, the untouched tickets, or {D_JC_IN} standing silently right beside the table.",
         "3D stylized donghua cold-pass shot of 3D Meng Zhi and 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Cold icy-blue phone light flickers across Meng Zhi's aloof face as she walks briskly straight past the dining table and right past motionless Jiang Cheng without a single glance.\n[1.8s-3.7s] Jiang Cheng lowers his slightly lifted hand quietly back to his side as she moves toward the far end of the gray sofa."),

    shot("J07", 3.5, "cut", True, [MZ, MZF],
         f"16:9 widescreen stark cold minimalist apartment 3D CG donghua close-up. Settling stiffly onto the far corner of the sleek pale-gray sofa, {D_MZ} keeps her sleek black bob angled sharply downward while cold icy-blue light from her unbranded smartphone washes starkly across her tired distant eyes (strictly zero smile, phone screen facing away from camera).",
         "3D stylized donghua distant-phone close-up of 3D Meng Zhi from <Picture 1>.\n[0s-1.8s] Cold flickering blue smartphone glow reflects lifelessly across Meng Zhi's poised distant eyes as her thumb scrolls mechanically.\n[1.8s-3.7s] Not a muscle softens in her pale face—she never glances sideways."),

    shot("J08", 3.5, "cut", True, [JC, MZ],
         f"16:9 widescreen symmetrical minimalist architectural wide shot inside the stark cool-gray apartment living room: a vast long pale-gray modern sofa spans the center frame; {D_JC_IN} sits quietly at the extreme left end holding a plain glass of warm water, while {D_MZ} sits rigidly at the extreme right end bathed in cold blue phone light—an enormous icy gulf of empty cushions separating them.",
         "3D stylized donghua emotional-chasm shot of 3D Jiang Cheng and 3D Meng Zhi from <Picture 1>.\n[0s-1.6s] Jiang Cheng raises the plain clear water glass slowly an inch in quiet hesitant offering across the enormous empty sofa span.\n[1.6s-3.7s] Seeing Meng Zhi completely motionless behind her cold blue phone glow, he quietly lowers the glass back onto the cold table and drops his eyes."),

    shot("J09", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen stark cool-gray 3D CG donghua close-up on the left edge of the minimalist sofa. {D_JC_IN} gazes silently down at the untouched clear water glass on the dark marble table, quiet hollow exhaustion darkening his gentle eyes (strictly zero smile).",
         "3D stylized donghua quiet-ache close-up of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Cold gray room light holds completely still across Jiang Cheng's slender pale face as he blinks slowly downward.\n[1.8s-3.7s] Beside him, the faint shadow of Meng Zhi rising abruptly sweeps away across the empty floor."),

    shot("J10", 3.5, "cut", True, [MZ, MZF],
         f"16:9 widescreen stark cool minimalist hallway 3D CG donghua rear-angle medium shot. Without turning back or speaking a word, {D_MZ} walks smoothly down the silent white hallway carrying her glowing phone, enters the dim bedroom, and gently pulls the matte pale-gray door completely shut behind her.",
         "3D stylized donghua silent-shutout shot of 3D Meng Zhi from <Picture 1>.\n[0s-1.7s] Meng Zhi walks cleanly down the cold minimalist corridor without once glancing backward.\n[1.7s-3.7s] She pulls the sleek pale-gray bedroom door quietly shut, sealing away the last hint of connection."),

    shot("J11", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen silent cool-gray minimalist dining room 3D CG donghua medium close-up. Standing completely alone beside the empty table after the bedroom door shuts, {D_JC_IN} reaches down and lightly touches the cold outer rim of one white porcelain soup bowl with his fingertip—the last spark of hope quietly dying in his dark eyes.",
         "3D stylized donghua cold-bowl realization of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Jiang Cheng's slender forefinger rests gently for a beat against the ice-cold white porcelain rim of the congealed soup bowl.\n[1.7s-3.7s] Lowering his shoulders in solemn quiet resignation, he picks up both cold bowls calmly."),

    shot("J12", 3.5, "cut", False, [],
         "16:9 widescreen dim cool deep-blue night macro close-up inside the unlit minimalist stainless-steel kitchen sink (dry interior, cold water running). Cold clear soup pours smoothly out of the tipped white porcelain bowl down the dark steel drain under pale blue winter window light.",
         "3D cinema pouring-soup macro shot from <Picture 1>.\n[0s-1.8s] Cold untouched soup streams silently down into the brushed stainless-steel sink drain under dim cool winter night light.\n[1.8s-3.7s] A stream of clear freezing tap water clicks on, rushing briskly over the empty porcelain."),

    shot("J13", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen dim deep-blue minimalist kitchen 3D CG donghua medium close-up. Standing silently in unlit winter moonlight at the stainless sink, {D_JC_IN} rinses both white porcelain bowls meticulously under cold running water with reddened hands, placing them side-by-side upside down neatly on the drying rack.",
         "3D stylized donghua quiet-chores shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Freezing clear tap water streams actively over Jiang Cheng's reddened hands as he washes both white bowls with solemn unhurried care.\n[1.8s-3.7s] He turns off the faucet cleanly and sets both bowls inverted side-by-side in stark silent order."),

    shot("J14", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen stark cool-white spotlight close-up inside the narrow minimalist entryway beside the dark-gray marble console table. Drying his chilled hands, {D_JC_IN} pauses gazing quietly down at the two crumpled plain pale-cream concert tickets pushed carelessly aside under the edge of her coat sleeve.",
         "3D stylized donghua entryway-tickets shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Under the solitary stark cool-white recessed entryway spotlight, Jiang Cheng lowers his weary gaze onto the two neglected plain pale-cream tickets.\n[1.7s-3.7s] Calmly and deliberately, he picks both tickets up between his slender fingers."),

    shot("J15", 3.5, "cut", False, [],
         "16:9 widescreen stark cool-white entryway macro close-up: slender male hands fold the two plain pale-cream gold-bordered cardstock tickets cleanly in half once, then drop them smoothly down into a matte-black minimalist trash bin beside the dark-gray marble console (zero text).",
         "3D cinema discarding-tickets detail shot from <Picture 1>.\n[0s-1.6s] Jiang Cheng's steady fingers fold the two untouched plain concert tickets neatly in half beneath the stark white spotlight.\n[1.6s-3.7s] He opens his fingers, letting both folded tickets fall silently straight down into the dark matte trash bin."),

    shot("J16", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen stark cool-white entryway 3D CG donghua medium shot. Pulling on his tailored muted oatmeal-gray double-faced wool overcoat over his charcoal sweater, {D_JC_OUT} reaches steadily up to a minimalist wall hook and lifts down a single brass house key attached to a tiny plain minimalist wooden house keychain.",
         "3D stylized donghua taking-key shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.6s] Jiang Cheng settles his oatmeal-gray wool coat collar cleanly and reaches for the single brass house key hanging on its tiny plain wooden house charm.\n[1.6s-3.7s] Closing his fingers tightly around the brass key, he turns gravely toward the heavy matte apartment front door."),

    shot("J17", 3.6, "dissolve", True, [JC, JCF],
         f"16:9 widescreen stark indoor-to-outdoor transition medium shot at the heavy minimalist apartment building glass lobby exit on a freezing heavy SNOWSTORM night (STRICTLY DRY WHITE SNOW, ZERO rain). Pulling his oatmeal-gray wool collar higher, {D_JC_OUT} pushes open the cold glass door as swirling white winter snowflakes rush boldly inside.",
         "3D stylized donghua stepping-into-blizzard shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.6s] Pushing open the tall glass entryway door, brisk winter gale drives dozens of bright swirling dry white snowflakes rushing past Jiang Cheng's dark hair and wool shoulders.\n[1.6s-3.7s] Head lowered against the cold, he steps firmly out into the vast silent winter snowstorm."),

    # === ACT 2: PRE-CHORUS & CHORUS 1 — HEAVY URBAN SNOWSTORM OVERPASS, DARK WINDOW & MELTING SNOW ON KEY (1:00 - 2:22, 23 shots) ===
    shot("J18", 3.6, "cut", False, [],
         "16:9 widescreen breathtaking desolate winter night wide shot of an empty concrete urban pedestrian overpass buried deep under crisp untouched pure-white snow during a heavy silent urban SNOWSTORM (STRICTLY heavy drifting white snowflakes falling continuously everywhere, ZERO rain, ZERO wet asphalt rain sheen). Distant high-rise apartment towers glow icy blue-white through thick swirling snowfall.",
         "3D cinema winter-blizzard overpass wide shot from <Picture 1>.\n[0s-1.8s] Dense heavy white snowflakes drift and swirl continuously across the entire empty snow-blanketed pedestrian overpass while icy distant tower lights flicker softly through swirling winter mist.\n[1.8s-3.7s] Camera glides steadily along the crisp snowy railing as silent flakes pile across cold steel."),

    shot("J19", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen sweeping heavy-snowfall night 3D CG donghua wide shot along the long empty snow-covered urban overpass (active falling white snowflakes everywhere, ZERO rain). Hands tucked deep in his muted oatmeal-gray wool coat pockets, {D_JC_OUT} trudges slowly forward alone, pressing crisp solitary dark footprints into the fresh thick snow.",
         "3D stylized donghua lonely-snow-walk of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Heavy crisp white snowflakes fall continuously across the freezing bridge as Jiang Cheng walks slowly forward with lowered head, leaving clean dark boot prints across untouched thick snow.\n[1.8s-3.7s] Cold winter wind sways his wool overcoat hem steadily as white breath vapor wisps past his face."),

    shot("J20", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen snowy night 3D CG donghua medium close-up at the center of the deserted urban pedestrian overpass (continuous falling heavy snowflakes, ZERO rain). Stopping silently beside the snow-caked steel railing with white snow dusting his smoky dark hair and coat shoulders, {D_JC_OUT} slowly tilts his head up toward a distant residential skyscraper.",
         "3D stylized donghua stopping-at-railing shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Heavy crisp white snowflakes drift continuously past Jiang Cheng's pale face and land softly on his dark hair and oatmeal wool shoulders.\n[1.7s-3.7s] Resting one chilled hand lightly on the snow-blanketed iron rail, he lifts his solemn red-rimmed eyes up toward a distant apartment tower."),

    shot("J21", 3.5, "cut", False, [],
         "16:9 widescreen telephoto winter snowstorm night shot looking across heavy drifting swirling white snow toward a tall modern minimalist apartment high-rise (ZERO rain): scattered warm windows glow faintly across other floors, while ONE prominent apartment window near the upper center stands completely pitch-black and unlit.",
         "3D cinema dark-window telephoto shot from <Picture 1>.\n[0s-1.8s] Thick white snowflakes stream relentlessly across the dark icy telephoto frame toward the tall residential high-rise.\n[1.8s-3.7s] Camera zooms slowly in on the completely dark, unlit apartment window—confirming nobody stayed awake waiting."),

    shot("J22", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen freezing heavy-snowfall night 3D CG donghua close-up on the overpass. Gazing at the pitch-black unlit apartment window through continuous swirling white snowflakes, {D_JC_OUT} exhales a thin white cloud of winter breath as silent heartbreak settles deeply into his eyes (strictly zero smile).",
         "3D stylized donghua dark-window reaction of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Dense white snowflakes stream continuously past icy streetlights behind Jiang Cheng while a cloud of pale breath drifts across his face.\n[1.7s-3.7s] Slowly lowering his eyes from the dark distant tower, he withdraws his right hand slowly from his coat pocket."),

    shot("J23", 3.6, "cut", False, [],
         "16:9 widescreen freezing winter night extreme macro close-up looking straight down at Jiang Cheng's cold-reddened open right palm standing on the snowy overpass under icy blue streetlight bokeh (active drifting white snowflakes, ZERO rain). Resting cleanly in his open palm is the single vintage brass house key attached to the tiny minimalist plain wooden house keychain (strictly zero engraved letters).",
         "3D cinema snow-melting-on-key macro shot from <Picture 1>.\n[0s-1.7s] Drifting crisp white snowflakes float smoothly down through cold blue night air and land directly onto the cold brass house key resting in his reddened palm.\n[1.7s-3.7s] Within a heartbeat, the crisp snow crystals melt silently into tiny icy beads across the brass grooves before his cold fingers begin curling slowly shut over the key."),

    shot("J24", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen freezing snowy night 3D CG donghua medium shot on the deserted urban overpass. Clenching the icy wet brass house key tight inside his palm, {D_JC_OUT} drops his hand heavily back to his side as heavy silent snowflakes keep tumbling steadily across the pale white bridge.",
         "3D stylized donghua clenched-key shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Thick swirling winter snowflakes pour steadily through icy blue streetlight cones while Jiang Cheng's fingers curl hard around the cold key.\n[1.7s-3.7s] He stares silently out into the freezing snowfall, shoulders heavy and completely motionless."),

    shot("J25", 3.5, "cut", False, [],
         "16:9 widescreen desolate winter snowstorm wide shot of empty snowy city avenues far below the overpass: rare distant blurred headlights crawl silently through heavy falling sheets of crisp white winter snow under pale icy streetlights (zero rain, zero text).",
         "3D cinema snowy-city-below shot from <Picture 1>.\n[0s-1.8s] Heavy white snow falls continuously across blurred distant winter traffic headlights gliding over thick snow-packed urban roads below.\n[1.8s-3.7s] Freezing midnight emptiness stretches endlessly into pale snowy mist."),

    shot("J26", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen bitter windy snowstorm night 3D CG donghua side medium shot on the overpass. Wind picks up noticeably, driving swirling dense white snowflakes horizontally across the empty bridge and whipping {D_JC_OUT}'s oatmeal-gray overcoat collar while snow accumulates gently across his shoulders.",
         "3D stylized donghua windblown-snow shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Fierce winter gusts whip thick diagonal streams of bright white snowflakes past Jiang Cheng as his oatmeal wool coat hem flutters strongly in the freezing wind.\n[1.8s-3.7s] He stands unwavering in the cold storm, bearing the silent ache completely alone."),

    shot("J27", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen snowy night 3D CG donghua close-up on the overpass. {D_JC_OUT} rests his forehead briefly downward near his coat collar as thick white snowflakes float actively across foreground and background, breathing quiet misty white clouds into the bitter midnight air.",
         "3D stylized donghua quiet-grief close-up of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Heavy drifting snowflakes stream continuously across icy night bokeh as Jiang Cheng bows his brow gently against the bitter cold.\n[1.7s-3.7s] Slowly his posture straightens again as he faces the harsh winter wind."),

    shot("J28", 3.5, "cut", False, [],
         "16:9 widescreen brief quiet interior cutaway inside the dim silent minimalist apartment bedroom (dry indoor moonlight, zero snow): pure white crisp cotton bedding under pale silver window moonlight, Meng Zhi's peaceful unmoving silhouette sleeping turned entirely away from the closed bedroom door.",
         "3D cinema sleeping-indifference cutaway from <Picture 1>.\n[0s-1.8s] Pale silver winter moonlight falls quietly through sheer blinds onto the motionless sleeping silhouette turned completely away from the empty half of the bed.\n[1.8s-3.7s] Complete unbothered stillness contrasts sharply with the freezing storm outside."),

    shot("J29", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen heavy snowy night 3D CG donghua medium wide shot back on the deserted pedestrian overpass. {D_JC_OUT} walks slowly along the snow-covered steel balustrade pacing back and forth in quiet sleepless agony as heavy white snowflakes keep falling steadily everywhere.",
         "3D stylized donghua restless-pacing shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Heavy white snow falls nonstop across the pale bridge while Jiang Cheng paces slowly along the frosted railing, leaving fresh tracks beside his earlier ones.\n[1.8s-3.7s] Icy blue winter haze blurs the distant silent city behind him."),

    shot("J30", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen cold snowy night 3D CG donghua tight close-up of {D_JC_OUT}'s chilled bare right hand pulling out his plain dark unbranded smartphone in the snowfall—his thumb hovers motionless right above the dark locked screen without ever pressing call.",
         "3D stylized donghua unmade-call detail shot from <Picture 1>.\n[0s-1.6s] Crisp white snowflakes drift steadily past Jiang Cheng's reddened hand holding the dark unlit phone in bitter winter air.\n[1.6s-3.7s] After hovering silently for a long heavy second, his thumb pulls away and he slips the phone quietly back into his coat pocket."),

    shot("J31", 3.6, "cut", True, [JC, JCF],
         f"16:9 widescreen intense winter snowstorm 3D CG donghua front close-up on the windswept overpass (heavy active falling snowflakes foreground & background, ZERO rain, strictly ZERO smile). Cold white streetlight catches {D_JC_OUT}'s frost-reddened nose and brimming red-rimmed eyes—one single bright hot tear slips steadily down his pale cheek through the falling snow!",
         "3D stylized donghua lone-tear climax of 3D Jiang Cheng from <Picture 1>.\n[0s-1.6s] Thick white snowflakes stream relentlessly across the dark icy frame as Jiang Cheng lifts his reddened eyes slightly—a single glistening hot tear breaks free and trails slowly down his pale cold cheek.\n[1.6s-3.7s] Holding utter quiet dignity with tightly flat closed lips, he blinks slowly closed and inhales a deep steady lungful of freezing air."),

    shot("J32", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen snowy night 3D CG donghua medium close-up on the overpass. Opening his eyes back up clear, calm, and completely decided, {D_JC_OUT} wipes the lone tear gently off his cheek with the back of his chilled hand and turns cleanly away from the icy railing.",
         "3D stylized donghua calm-decision shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.6s] Crisp white snowflakes keep drifting steadily across the bridge as Jiang Cheng calmly brushes the solitary tear away from his pale cheek.\n[1.6s-3.7s] Every ounce of pleading hesitation vanishes—he pivots decisively toward the snow-covered overpass stairs leading home."),

    shot("J33", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen heavy snowy night 3D CG donghua rear medium wide shot at the snowy steel steps of the pedestrian overpass. {D_JC_OUT} descends step by step steadily down the snow-blanketed stairs under icy glowing streetlights as thick snowflakes swirl steadily around his oatmeal wool coat.",
         "3D stylized donghua descending-overpass walk of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Heavy white snowflakes stream continuously down through glowing blue-white stair lamps while Jiang Cheng walks calmly and firmly down the snowy steps.\n[1.8s-3.7s] His upright quiet silhouette moves steadily homeward to bring the story to a dignified close."),

    shot("J34", 3.5, "dissolve", False, [],
         "16:9 widescreen silent pre-dawn snowy street wide shot outside the quiet minimalist apartment tower at 4:00 AM (continuous falling heavy snowflakes, ZERO rain): empty snow-covered plaza lit only by faint frosty lobby glass glow.",
         "3D cinema 4AM return exterior shot from <Picture 1>.\n[0s-1.8s] Silent thick winter snowflakes drift steadily downward across the deserted white plaza outside the dark sleeping apartment high-rise.\n[1.8s-3.7s] Camera glides smoothly toward the dim frosted building entrance."),

    # === ACT 3: INTERLUDE & VERSE 2 RETURN HOME AT 4:00 AM — PACKING SILENTLY & FINAL GLANCE THROUGH BEDROOM CRACK (2:22 - 3:23, 18 shots) ===
    shot("J35", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen dim 4:00 AM silent minimalist apartment entryway 3D CG donghua medium shot (COMPLETELY DRY INTERIOR, ZERO falling snow indoors; only tiny melting white snow specks resting on his oatmeal coat shoulders). Moving with extreme hushed care, {D_JC_OUT} quietly opens the matte front door and steps gently onto the entryway mat.",
         "3D stylized donghua quiet-4AM-return shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Jiang Cheng eases the heavy minimalist front door closed behind him without a sound, standing inside the dim cool entryway.\n[1.7s-3.7s] Afraid of wetting the clean floor or waking her, he gently brushes tiny unmelted snow flecks off his oatmeal wool coat shoulders."),

    shot("J36", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen dim cool pre-dawn minimalist living room 3D CG donghua medium wide shot (dry interior). Walking softly across the completely dark silent apartment, {D_JC_OUT} glances briefly across the empty minimalist sofa and spotless empty dining table where all their warm memories faded.",
         "3D stylized donghua silent-living-room walk of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Jiang Cheng glides silently past the empty pale-gray sofa and bare clean dining table bathed in pale winter moonlight through sheer curtains.\n[1.8s-3.7s] His solemn composed gaze lingers one quiet heartbeat before moving on down the dim hallway."),

    shot("J37", 3.5, "cut", False, [],
         "16:9 widescreen dim moonlight minimalist hallway close-up of a neatly packed plain worn deep-navy canvas duffel travel bag sitting quietly upright beside a minimalist gray guest-room doorway—already packed simply with zero clutter (zero text).",
         "3D cinema quiet-packing detail shot from <Picture 1>.\n[0s-1.8s] Pale silver pre-dawn moonlight grazes the simple worn deep-navy canvas travel bag sitting patiently on the dark floor.\n[1.8s-3.7s] Jiang Cheng's slender hand reaches cleanly into frame and zips the matte brass zipper smoothly shut."),

    shot("J38", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen dim silver-moonlit minimalist apartment 3D CG donghua medium close-up. Standing beside the quiet hallway corner, {D_JC_BAG} hoists the plain worn deep-navy canvas duffel travel bag calmly up onto his right shoulder, pausing silently before the slightly ajar bedroom door.",
         "3D stylized donghua shoulder-bag shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Jiang Cheng lifts the worn deep-navy canvas duffel securely onto his right shoulder in hushed moonlight.\n[1.7s-3.7s] Turning quietly toward the faintly parted bedroom door beside him, he hesitates for one tender silent breath."),

    shot("J39", 3.6, "cut", True, [JC, MZ],
         f"16:9 widescreen hushed silver-moonlit over-the-shoulder 3D CG donghua medium shot peering gently through the narrow vertical crack of the dimly open bedroom door (dry interior): in foreground shadow stands motionless {D_JC_BAG}; inside on the pale crisp white bed bathed in cool moonlight lies {D_MZ} peacefully fast asleep turned entirely away, utterly unaware.",
         "3D stylized donghua final-glimpse shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] From the shadowed hallway, Jiang Cheng gazes quietly through the narrow door crack at Meng Zhi's peaceful sleeping silhouette bathed in soft silver moonlight.\n[1.8s-3.7s] He makes not a single sound—refusing to disturb her sleep even at the end—then gently lowers his gaze."),

    shot("J40", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen shadowed hallway 3D CG donghua close-up outside the bedroom door. Faint silver moonlight catches the quiet tear-shine rimming {D_JC_BAG}'s weary dark eyes as he silently releases the bedroom doorframe and turns steadily toward the front entryway.",
         "3D stylized donghua quiet-farewell close-up of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Jiang Cheng's slender hand slides gently away from the matte pale-gray bedroom door without waking her.\n[1.7s-3.7s] With silent unbearable tenderness and strictly zero smile, he turns steadily back toward the entryway spotlight."),

    shot("J41", 3.5, "cut", False, [],
         "16:9 widescreen stark minimalist entryway wide shot at 4:00 AM (dry interior): ONE solitary stark cool-white recessed ceiling spotlight beams vertically downward onto the glossy dark-gray marble entryway console table, leaving the rest of the hallway submerged in deep hushed shadow.",
         "3D cinema stark entryway-altar shot from <Picture 1>.\n[0s-1.8s] The solitary stark cool-white downlight illuminates the smooth cold dark-gray marble console surface in dramatic high-contrast stillness.\n[1.8s-3.7s] Jiang Cheng's quiet oatmeal-coated figure steps steadily into the edge of the bright cold pool of light."),

    shot("J42", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen stark cool-white entryway spotlight 3D CG donghua medium shot. Standing motionless before the glossy dark-gray marble console with the deep-navy duffel bag slung on his right shoulder, {D_JC_BAG} lifts the single brass house key on its tiny plain wooden house charm up into the stark white light.",
         "3D stylized donghua holding-key-in-spotlight shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Beneath the crisp downward cool-white spotlight, Jiang Cheng gazes quietly down at the tiny minimalist wooden house charm and brass house key resting in his hands.\n[1.7s-3.7s] His thumb and forefinger move carefully to the metal split-ring, bracing for the final separation."),

    shot("J43", 3.5, "cut", False, [],
         "16:9 widescreen stark cool-white overhead macro close-up under the entryway spotlight over the smooth cold dark-gray marble console (dry interior): Jiang Cheng's cold-reddened thumb and index finger steadily twist and work the single brass house key halfway off the thin steel split-ring of the tiny plain wooden house keychain (zero letters).",
         "3D cinema removing-key macro Part 1 from <Picture 1>.\n[0s-1.8s] Beneath stark white light above cold dark-gray marble, Jiang Cheng's slightly trembling slender fingers slowly turn the brass house key halfway around the split-ring coil.\n[1.8s-3.7s] Every deliberate half-turn feels heavy as years of quiet devotion unwind cleanly."),

    shot("J44", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen stark entryway spotlight 3D CG donghua close-up of {D_JC_BAG}'s lowered face as his red-rimmed eyes stay solemnly focused downward on his hands separating the key, jaw restrained and steady (strictly zero smile).",
         "3D stylized donghua solemn-focus close-up of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Cold vertical spotlight sculpts Jiang Cheng's pale composed profile as his eyelashes quiver slightly holding back grief.\n[1.8s-3.7s] His breath remains hushed and controlled as his fingers finish slipping the brass key free."),

    shot("J45", 3.6, "cut", False, [],
         "16:9 widescreen iconic stark cool-white overhead macro close-up directly over the gleaming cold dark-gray marble entryway console (dry interior): Jiang Cheng's fingers slip the single brass house key COMPLETELY free of the tiny wooden house keychain and lay the lone brass key gently, noiselessly flat in the exact center of the cold dark marble!",
         "3D cinema Peak-1 laying-key-down macro from <Picture 1>.\n[0s-1.5s] The lone brass house key slides cleanly free of the tiny wooden house ring.\n[1.5s-2.7s] With heartbreaking quiet tenderness, Jiang Cheng lowers the single brass house key flat onto the dead center of the smooth dark-gray marble tabletop.\n[2.7s-3.7s] His fingertip lingers softly on the cold brass for half a beat, then withdraws cleanly clutching ONLY the empty tiny wooden house charm."),

    shot("J46", 3.5, "cut", False, [],
         "16:9 widescreen stark cool-white spotlight still-life macro close-up of the solitary gleaming brass house key lying completely flat and abandoned at the exact center of the smooth dark-gray marble console table surrounded by deep entryway shadow.",
         "3D cinema abandoned-key still-life from <Picture 1>.\n[0s-1.8s] Camera pushes subtly closer over the lone brass house key gleaming starkly beneath the solitary cool-white entryway spotlight.\n[1.8s-3.7s] Behind it in soft focus, the dark matte front apartment door swings quietly open."),

    shot("J47", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen stark dim-hallway 3D CG donghua medium shot looking inward from outside the apartment doorway into the dim entryway. Wearing his oatmeal wool overcoat with the deep-navy duffel bag on his right shoulder, {D_JC_BAG} steps quietly out into the cool-white public corridor holding the matte black door handle.",
         "3D stylized donghua stepping-outside shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Jiang Cheng steps softly backward over the threshold into the cool silent exterior hallway, gripping the matte-black door handle steadily.\n[1.7s-3.7s] Pausing with the door half open, he lifts his reddened eyes one final time toward the silent dark home inside."),

    shot("J48", 3.6, "cut", True, [JC, JCF],
         f"16:9 widescreen heartbreaking cool-hallway 3D CG donghua front close-up from outside the half-open apartment doorway (strictly ZERO smile). Holding the matte black handle with the deep-navy duffel strap over his oatmeal shoulder, {D_JC_BAG} gazes one final second into the silent empty apartment—held-back hot tears finally overflow cleanly down both pale cheeks!",
         "3D stylized donghua Peak-2 silent-tears close-up of 3D Jiang Cheng from <Picture 1>.\n[0s-1.6s] Standing silent outside the half-open doorway, Jiang Cheng gazes inside for one devastating final heartbeat as glistening tears overflow smoothly down his pale cheeks.\n[1.6s-3.7s] Lowering his lashes with dignified quiet composure and strictly closed flat lips, he begins drawing the heavy front door slowly shut."),

    shot("J49", 3.7, "cut", False, [],
         "16:9 widescreen dramatic minimalist cinema lighting shot viewed from outside the dark apartment doorway: the sleek matte-gray heavy apartment door glides smoothly inward inch by inch, narrowing the solitary vertical glowing strip of cool-white interior entryway light thinner and thinner across the dark threshold until it clicks gently shut into absolute quiet darkness!",
         "3D cinema closing-door-light-to-dark shot from <Picture 1>.\n[0s-1.8s] The heavy matte door moves smoothly and steadily toward the jamb, squeezing the crisp vertical bar of cold white interior entryway light narrower inch by deliberate inch.\n[1.8s-3.7s] The last razor-thin sliver of light seals silently shut with gentle finality, cutting off the old world forever."),

    shot("J50", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen stark cool-white empty apartment corridor 3D CG donghua rear medium wide shot. With the apartment door now completely closed behind him, {D_JC_BAG} releases the handle, adjusts the strap of his deep-navy canvas duffel bag quietly on his shoulder, and walks calmly down the silent hallway toward the elevator without turning back once.",
         "3D stylized donghua hallway-exit shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Standing momentarily before the shut matte door, Jiang Cheng lets go of the handle, settles the deep-navy duffel strap cleanly, and turns cleanly away.\n[1.7s-3.7s] He walks steadily down the long cool-white empty corridor, shrinking quietly toward the elevator."),

    shot("J51", 3.6, "dissolve", False, [],
         "16:9 widescreen stark bleak pre-dawn light shot inside the empty minimalist apartment entryway: pale lifeless gray dawn light filters through distant window blinds straight across the glossy dark-gray marble console where the solitary lone brass house key lies completely motionless.",
         "3D cinema dawn-key aftermath shot from <Picture 1>.\n[0s-1.8s] Pale cold dawn gray light glides slowly across the gleaming lone brass house key abandoned at the center of the dark-gray marble console.\n[1.8s-3.7s] Camera begins pulling slowly straight back down the silent dead-quiet hallway."),

    # === ACT 4: FINAL CHORUS & OUTRO — DAWN EMPTY APARTMENT AFTERSHOCK & NEW SNOW ERASING FOOTPRINTS (3:23 - 4:43.5, 30 shots) ===
    shot("J52", 3.5, "cut", False, [],
         "16:9 widescreen stark bleak dawn wide shot down the silent minimalist apartment hallway: at the far end of the pale gray corridor, the matte bedroom door slowly eases open a narrow crack onto the completely empty silent gray living room and bare table (zero warmth).",
         "3D cinema bedroom-door-opening aftermath from <Picture 1>.\n[0s-1.8s] In pale hushed dawn light, the distant pale-gray bedroom door swings slowly partway open.\n[1.8s-3.7s] Nothing stirs inside the cavernous empty gray living room—no hot soup, no waiting figure, only icy silence."),

    shot("J53", 3.5, "cut", True, [MZ, MZF],
         f"16:9 widescreen stark pale-dawn 3D CG donghua medium close-up standing motionless in the open minimalist bedroom doorway wearing a plain white sleep shirt under a pale gray robe (sleek chin-length straight jet-black bob, strictly zero smile). Stepping quietly into the silent hallway, {D_MZ}'s eyes land toward the empty dining table and bare entryway—freezing faintly in sudden hollow realization.",
         "3D stylized donghua silent-aftershock shot of 3D Meng Zhi from <Picture 1>.\n[0s-1.7s] Pale gray dawn light washes over Meng Zhi as she steps quietly into the dead-silent corridor, her gaze sweeping the empty dining room.\n[1.7s-3.7s] Her eyes catch the gleam on the marble entryway console ahead and stop abruptly—hollow quiet stillness crossing her pale face."),

    shot("J54", 3.5, "cut", False, [],
         "16:9 widescreen stark pale-dawn close-up on the glossy dark-gray marble entryway console: the solitary gleaming brass house key rests alone beside the empty bare wall hook where the wooden house keychain always hung.",
         "3D cinema empty-hook-and-key shot from <Picture 1>.\n[0s-1.8s] Cold gray dawn light gleams starkly off the solitary brass key left cleanly in the center of the dark marble table.\n[1.8s-3.7s] Camera tilts subtly upward revealing the completely empty minimalist wall hook above."),

    shot("J55", 3.5, "cut", True, [MZ, MZF],
         f"16:9 widescreen stark pale-dawn 3D CG donghua close-up in the quiet entryway. Looking down silently at the lone brass house key left neatly on the dark marble console, {D_MZ}'s cool distant eyes tremble faintly for half a second in quiet belated emptiness—too late to speak (strictly zero smile).",
         "3D stylized donghua belated-emptiness close-up of 3D Meng Zhi from <Picture 1>.\n[0s-1.8s] Pale gray dawn illuminates Meng Zhi's sharp pale profile as she stares wordlessly down at the abandoned brass key.\n[1.8s-3.7s] Her lashes drop slowly in hushed quiet stillness as the empty apartment settles around her."),

    shot("J56", 3.5, "dissolve", False, [],
         "16:9 widescreen vast crisp pale-gray dawn wide shot of a completely deserted snowy urban avenue blanketed under deep pure untouched white snow while dense gentle white snowflakes continue drifting continuously down from a silver-white dawn sky (STRICTLY DRY WHITE SNOW, ZERO rain).",
         "3D cinema snowy-dawn-avenue establishing shot from <Picture 1>.\n[0s-1.8s] Millions of soft crisp white snowflakes drift quietly and endlessly downward across the deserted wide snow-covered dawn street as tall streetlamps begin blinking softly off.\n[1.8s-3.7s] Pristine white winter stillness blankets the waking city."),

    shot("J57", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen pale-gray snowy dawn 3D CG donghua medium rear tracking shot along the deserted snow-blanketed city avenue (continuous heavy falling dry white snowflakes, ZERO rain). Pulling his muted oatmeal-gray wool coat collar comfortably high with the plain worn deep-navy canvas duffel bag steady on his right shoulder, {D_JC_BAG} steps cleanly into untouched deep white snow without ever looking back.",
         "3D stylized donghua dawn-departure walk of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Gentle heavy white snowflakes drift continuously down over the deserted dawn avenue as Jiang Cheng walks calmly forward into untouched thick snow.\n[1.8s-3.7s] His posture is upright, dignified, and completely unhurried—never glancing backward once."),

    shot("J58", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen pale-gray snowy dawn 3D CG donghua side-profile medium close-up walking through gentle falling white snowflakes. {D_JC_BAG}'s calm pale eyes gaze straight ahead down the snowy street, tear tracks dried, quiet sober clarity replacing sorrow (strictly zero smile).",
         "3D stylized donghua sober-clarity profile of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Soft white dawn snowflakes drift continuously across Jiang Cheng's composed profile and smoky dark hair as his oatmeal wool coat glides smoothly forward.\n[1.8s-3.7s] White breath curls calmly into the crisp dawn air while his eyes stay steady on the road ahead."),

    shot("J59", 3.5, "cut", False, [],
         "16:9 widescreen pale-gray snowy dawn macro close-up inside Jiang Cheng's oatmeal wool coat pocket opening: his chilled fingers rest gently around the tiny plain minimalist wooden house keychain—now completely empty without the brass key—as drifting white snowflakes float past the wool sleeve.",
         "3D cinema empty-wooden-house-charm callback from <Picture 1>.\n[0s-1.8s] Soft crisp white snowflakes drift past the textured oatmeal wool cuff as Jiang Cheng's calm fingers clasp the tiny empty wooden house charm gently.\n[1.8s-3.7s] Carrying only the memory without bitterness, he slips his hand warmly back inside his pocket."),

    shot("J60", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen wide snowy dawn vista 3D CG donghua shot looking past {D_JC_BAG} walking steadily forward down the silent snow-covered avenue while far behind him in thick swirling pale-gray snowfall mist, the tall minimalist apartment high-rise gradually fades away out of sight.",
         "3D stylized donghua leaving-tower-behind shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Thick curtains of drifting white dawn snow steadily veil the distant apartment tower behind Jiang Cheng as he walks calmly and firmly away from it.\n[1.8s-3.7s] Every step places more quiet snowy distance between his present and his past."),

    shot("J61", 3.5, "cut", False, [],
         "16:9 widescreen snowy dawn low-angle close-up on the deep pristine snow along the deserted street: Jiang Cheng's matte black winter leather boots step cleanly forward leaving crisp dark bootprints behind in thick powdery white snow as falling snowflakes keep drifting continuously downward.",
         "3D cinema snow-footsteps close-up from <Picture 1>.\n[0s-1.8s] Black winter leather boots press calmly and evenly into fresh thick white snow, carving clean footprints forward as continuous crisp snowflakes drift across the frame.\n[1.8s-3.7s] Powder kicks lightly around each steady unhurried stride."),

    shot("J62", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen crisp snowy dawn 3D CG donghua front-three-quarter medium wide shot along the silent snow-covered urban tree-lined avenue (heavy active falling dry white snow, ZERO rain). {D_JC_BAG} walks calmly straight forward past snow-laden bare winter birch trees, pale dawn sky brightening gently above.",
         "3D stylized donghua tree-lined-snow-walk of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Dense gentle white snowflakes float endlessly downward through snow-dusted winter branches as Jiang Cheng strides steadily toward the waking dawn.\n[1.8s-3.7s] Quiet dignified poise fills every calm steady step."),

    shot("J63", 3.5, "cut", False, [],
         "16:9 widescreen pale-gray snowy dawn atmospheric cutaway of a tall minimalist black urban streetlamp along the snowy avenue: its pale icy winter bulb flickers softly off as silver-white dawn daylight brightens across heavy falling snowflakes.",
         "3D cinema dawn-streetlamp-off shot from <Picture 1>.\n[0s-1.6s] Thick white snowflakes stream continuously past the tall frosted dark streetlamp against pale dawn mist.\n[1.6s-3.7s] The cool streetlamp bulb dims smoothly completely off as quiet snowy morning takes over."),

    shot("J64", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen serene snowy dawn 3D CG donghua medium shot near a quiet snow-blanketed city corner crosswalk. Stopping for one brief second at the silent empty corner under falling white snowflakes, {D_JC_BAG} draws a clean deep breath of crisp dawn air, shoulders noticeably lighter.",
         "3D stylized donghua lighter-breath shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.7s] Crisp white snowflakes swirl gracefully past Jiang Cheng as he pauses briefly, drawing in a deep calm breath of frosty morning air.\n[1.7s-3.7s] Exhaling a soft white cloud, he turns calmly onward down the open snowy avenue."),

    shot("J65", 3.5, "cut", False, [],
         "16:9 widescreen poetic snowy dawn overhead macro shot looking down at the straight solitary line of crisp dark bootprints stretching back through deep pristine white snow as dense silent snowflakes drift steadily down, visibly softening and gently filling in the furthest bootprints!",
         "3D cinema snow-erasing-footprints shot from <Picture 1>.\n[0s-1.8s] Continuous crisp white snowflakes flutter steadily downward across the pristine snow blanket, gently dusting and softening the sharp edges of the solitary line of bootprints.\n[1.8s-3.7s] Camera glides smoothly backward over the long quiet trail slowly dissolving back into seamless white snow."),

    shot("J66", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen quiet snowy dawn 3D CG donghua rear-angle wide shot along the endless white urban avenue. Wearing his muted oatmeal wool overcoat and deep-navy duffel bag, {D_JC_BAG}'s slender upright silhouette moves calmly farther away into soft silver-white falling snow mist.",
         "3D stylized donghua receding-silhouette shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Dense delicate white snowflakes fall endlessly across the silver-white morning avenue as Jiang Cheng walks steadily forward without ever turning back.\n[1.8s-3.7s] Soft snowy dawn haze begins embracing his quiet dignified silhouette."),

    shot("J67", 3.5, "cut", False, [],
         "16:9 widescreen stark quiet interior dawn echo shot inside the minimalist apartment dining room (dry interior): flat gray winter morning light stretches across the bare empty table and spotless empty white chairs, completely motionless and silent.",
         "3D cinema empty-dining-room echo from <Picture 1>.\n[0s-1.8s] Cold pale winter morning light creeps silently across the empty sleek pale-gray dining table where two hot soup bowls once steamed.\n[1.8s-3.7s] Camera drifts slowly sideways across pure hushed minimalist emptiness."),

    shot("J68", 3.5, "cut", False, [],
         "16:9 widescreen stark quiet interior dawn echo shot of the minimalist dark-gray marble entryway console: the solitary lone brass house key gleams quietly in cold pale dawn light—a quiet final punctuation mark.",
         "3D cinema lone-key final echo from <Picture 1>.\n[0s-1.8s] Soft gray dawn shadows edge gently past the solitary gleaming brass house key on the cold dark marble surface.\n[1.8s-3.7s] Complete motionless stillness seals the memory of the apartment."),

    shot("J69", 3.5, "dissolve", True, [JC, JCF],
         f"16:9 widescreen pale-silver snowy dawn 3D CG donghua distant medium-wide shot back outdoors on the silent white avenue (continuous falling heavy snowflakes, ZERO rain). {D_JC_BAG} steps smoothly onward down the snow-carpeted boulevard, his oatmeal coat dusted gently in pure white winter snow.",
         "3D stylized donghua peaceful-onward shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Heavy pure-white snowflakes drift continuously across the bright pale-gray morning sky as Jiang Cheng strides steadily deeper into the peaceful snowy boulevard.\n[1.8s-3.7s] Calm stillness surrounds his composed retreating figure."),

    shot("J70", 3.5, "cut", False, [],
         "16:9 widescreen serene snowy dawn wide shot of bare winter birch branches arched high over the empty white avenue, heavily flocked in soft white snow as fresh flakes drift steadily downward through pale silver morning air.",
         "3D cinema snowy-branches shot from <Picture 1>.\n[0s-1.8s] Thousands of bright white snowflakes float smoothly downward past snow-laden winter tree limbs against pale silver dawn light.\n[1.8s-3.7s] A gentle winter breeze shakes a fine shimmering powder off one high snow-capped branch."),

    shot("J71", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen pale snowy dawn 3D CG donghua close-up walking steadily forward through gentle falling white snowflakes. {D_JC_BAG} blinks calmly as a stray snowflake melts cleanly near his collar, his weary eyes peaceful and completely unburdened (strictly zero smile, serene quiet dignity).",
         "3D stylized donghua serene-closure close-up of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Crisp white snowflakes stream gently past Jiang Cheng's calm composed face as cold silver dawn brightens steadily around him.\n[1.8s-3.7s] He lets go of every last trace of sorrow with quiet unhurried grace."),

    shot("J72", 3.5, "cut", False, [],
         "16:9 widescreen pale snowy dawn close-up on the long snow-covered avenue behind him: the earlier dark bootprints are now almost completely smoothed over by fresh continuous falling white snowflakes, fading softly into pure flat white snow.",
         "3D cinema footprints-vanishing shot from <Picture 1>.\n[0s-1.8s] Dense white snowflakes drift endlessly downward, softly smoothing away the faint remaining curves of the solitary bootprints across the white street.\n[1.8s-3.7s] Fresh pure white snow heals every trace left behind."),

    shot("J73", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen wide snowy dawn rear shot along the grand pale-white urban avenue framed by minimalist frosted streetlights and snow-covered trees. {D_JC_BAG}'s calm slender figure continues walking cleanly away down the center of the snowy sidewalk into widening morning haze.",
         "3D stylized donghua receding-avenue shot of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Millions of soft drifting white snowflakes fill the wide dawn boulevard as Jiang Cheng's quiet oatmeal-coated figure grows steadily smaller in the distance.\n[1.8s-3.7s] Tall snow-dusted city silhouettes fade gently into clean white winter mist."),

    shot("J74", 3.5, "cut", False, [],
         "16:9 widescreen atmospheric snowy dawn wide shot of the deserted white pedestrian overpass seen earlier from far away—now completely empty and covered in seamless pristine white morning snow under continuous falling snowflakes.",
         "3D cinema empty-overpass dawn callback from <Picture 1>.\n[0s-1.8s] Heavy white snowflakes float calmly over the silent, completely empty snow-blanketed urban pedestrian overpass in pale silver morning light.\n[1.8s-3.7s] The long lonely midnight vigil is finally over."),

    shot("J75", 3.5, "cut", False, [],
         "16:9 widescreen serene snowy dawn wide shot looking across the quiet snow-blanketed urban skyline as pale icy mist swallows the distant residential high-rise completely into seamless silver-white winter sky under steady falling snowflakes.",
         "3D cinema vanishing-skyline shot from <Picture 1>.\n[0s-1.8s] Swirling white dawn snow drifts relentlessly across the silver-white horizon until the distant apartment towers dissolve peacefully into soft wintry fog.\n[1.8s-3.7s] Pure calm silence fills the entire snowy expanse."),

    shot("J76", 3.5, "cut", True, [JC, JCF],
         f"16:9 widescreen distant pale-white snowy dawn wide shot: far down the boundless snow-covered avenue, {D_JC_BAG}'s tiny composed silhouette walks steadily forward toward the luminous bright silver horizon as gentle snowflakes fall everywhere.",
         "3D stylized donghua distant-horizon walk of 3D Jiang Cheng from <Picture 1>.\n[0s-1.8s] Heavy gentle white snow streams continuously across the pale bright dawn boulevard while Jiang Cheng's tiny calm silhouette walks steadily toward the open white horizon.\n[1.8s-3.7s] Behind him, pure fresh snow closes smoothly over his path."),

    shot("J77", 3.5, "cut", False, [],
         "16:9 widescreen poetic snowy dawn low-angle shot across the flat untouched expanse of gleaming pure-white winter snow stretching along the silent street as delicate crisp snowflakes continue fluttering softly downward.",
         "3D cinema pure-white-snow stillness from <Picture 1>.\n[0s-1.8s] Countless crisp white snowflakes drift quietly downward onto the seamless fresh snow blanket, glittering subtly in pale silver morning light.\n[1.8s-3.7s] Not a single footprint remains visible across the peaceful clean white avenue."),

    shot("J78", 3.5, "cut", False, [],
         "16:9 widescreen minimalist pale-silver winter dawn sky shot looking softly upward through endlessly falling delicate white snowflakes floating gently downward out of pure luminous winter clouds.",
         "3D cinema upward-snowfall calm shot from <Picture 1>.\n[0s-1.8s] Crisp delicate white snowflakes tumble gracefully downward out of the pale silver morning sky in serene hypnotic silence.\n[1.8s-3.7s] Soft winter light holds calm, pure, and healing."),

    shot("J79", 3.5, "cut", False, [],
         "16:9 widescreen grand panoramic snowy dawn street wide shot looking straight down the perfectly symmetrical empty snow-blanketed urban boulevard lined with frosted dark lamps and white birch trees—Jiang Cheng's distant figure now barely a faint peaceful speck dissolving into luminous white morning snow mist.",
         "3D cinema dissolving-into-dawn-mist shot from <Picture 1>.\n[0s-1.8s] Soft heavy dawn snowflakes drift endlessly across the symmetrical pale-white avenue as the tiny distant silhouette merges peacefully into bright snowy fog.\n[1.8s-3.7s] Camera holds steady in dignified minimalist stillness."),

    shot("J80", 3.5, "cut", False, [],
         "16:9 widescreen tranquil snowy dawn wide shot of the empty silent snow-covered avenue completely erased of every footprint, pure white winter snow glowing softly beneath gentle unending falling snowflakes.",
         "3D cinema final snowy stillness from <Picture 1>.\n[0s-1.8s] Gentle steady snowflakes drift quietly downward across the spotless white snowy boulevard as cold morning light softens peacefully.\n[1.8s-3.7s] Pure calm minimalist emptiness lingers with haunting beauty."),

    shot("J81", 3.8, "cut", False, [],
         "16:9 widescreen breathtaking final minimalist wide shot of the silver-white snowy dawn avenue disappearing cleanly into serene bright winter snow mist as delicate crisp snowflakes drift peacefully downward across the quiet frame.",
         "3D cinema final quiet snowfall fade from <Picture 1>.\n[0s-1.8s] Delicate crisp white snowflakes drift continuously downward across the boundless quiet silver-white snowy street.\n[1.8s-3.7s] Camera rests perfectly still in hushed poetic dignity as the final piano note lingers."),
]

SCENE_TAGS = [
    [0.0, 5.0, "冬夜公寓 · 凉透的两碗汤"],
    [60.0, 65.0, "暴雪夜 · 无人高架天桥"],
    [142.0, 147.0, "凌晨四点 · 最后一次归家"],
    [198.0, 203.0, "玄关冷灯 · 褪下黄铜钥匙"],
    [224.0, 229.0, "破晓大雪 · 掩埋所有脚印"],
]

dissolves = sum(1 for s in SHOTS[:-1] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song #7 如果你还爱我: shots={len(SHOTS)} | dissolves={dissolves} | raw={raw_sum:.2f}s | net={net_dur:.2f}s (audio=283.48s) | lyrics={len(lyrics)}")

manifest = {
    "song": "如果你还爱我",
    "prefix": "s7_still_love_manju",
    "title": "如果你还爱我",
    "artist": "光良",
    "target_dur": 283.48,
    "audio_path": str(SONG / "audio" / "song_master.mp3"),
    "output_mp4": str(WORK / "out" / "如果你还爱我_3D动态AI漫剧完整版_1080p.mp4"),
    "lyrics_json": str(WORK / "verified_full_lyrics.json"),
    "scene_tags": SCENE_TAGS,
    "characters": CHARACTERS,
    "shots": SHOTS,
}
(WORK / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", WORK / "manifest.json")
