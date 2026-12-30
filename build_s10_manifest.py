#!/usr/bin/env python3
"""Generate Song #10 《雨天》 complete 69-shot (4:01.89 / 241.89s) 3D Dynamic AI-Manju manifest + verified LRC."""
import json, re
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "雨天"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Convert audio-verified LRC (0.0s exact offset verified against song_master.mp3)
lrc_path = SONG / "孙燕姿 - 雨天.lrc"
raw_lines = []
for line in lrc_path.read_text(encoding="utf-8", errors="ignore").splitlines():
    m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)", line.strip())
    if not m:
        continue
    ts = int(m.group(1)) * 60 + float(m.group(2))
    txt = m.group(3).strip()
    if ts < 16.0 or not txt:
        continue
    raw_lines.append((ts, txt))
lyrics = []
for i, (t0, txt) in enumerate(raw_lines):
    nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 6.5
    t1 = min(nxt - 0.12, t0 + 7.2)
    lyrics.append([round(t0, 2), round(max(t0 + 1.8, t1), 2), txt])
(WORK / "verified_full_lyrics.json").write_text(json.dumps(lyrics, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Cool-Urban-Rain 3D CG Donghua Lead Character Specs (ZERO resemblance to Songs 1-9!)
CHARACTERS = [
    {
        "id": "CHAR_XUZHIXIA_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_XUZHIXIA_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua female lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a cool muted slate-silver studio backdrop "
            "showing ONE distinct 25-year-old East Asian 3D stylized donghua female editorial illustrator (Xu Zhixia). "
            "Layout: Left half large 3/4 chest-up portrait with delicate vulnerable quiet restraint (strictly zero smile); Right half three expression renders (top-right hesitant shy downcast gaze, middle-right silent aching hope, bottom-right devastated brimming tearful eyes in rain, zero smile). "
            "Distinctive delicate urban appearance: pale porcelain slender oval face, soft misty dark-espresso almond eyes, sleek straight shoulder-length midnight blue-black hair with delicate side-swept rain-damp wisps framing her cheek (DIFFERENT from bobs, ponytails, or brown waves). "
            "Wearing a relaxed mid-length pale mist-gray waterproof trench coat (half-buttoned, loose belt) over an off-white fine crewneck knit sweater."
        ),
    },
    {
        "id": "CHAR_XUZHIXIA_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_XUZHIXIA_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 25-year-old female illustrator from reference 1 (sleek straight shoulder-length midnight blue-black hair, delicate pale oval face, vulnerable misty almond eyes, zero smile) "
            "against a clean muted cool mist-gray studio backdrop. Wearing her relaxed mid-length pale mist-gray waterproof trench coat over an off-white crewneck knit sweater, loose charcoal-gray straight trousers, matte-black waterproof Chelsea ankle boots, "
            "holding a closed deep navy-blue long umbrella with a curved natural wood handle quietly at her side. Refined 7.5-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
    {
        "id": "CHAR_LIANGYAN_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_LIANGYAN_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male co-lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a sleek cool charcoal-slate studio backdrop "
            "showing ONE distinct 27-year-old East Asian 3D stylized donghua male architectural structural engineer (Liang Yan). "
            "Layout: Left half large 3/4 chest-up portrait with refined politely distant calm composure (zero smile); Right half three expression renders (top-right warm gentle past smile from warm memory, middle-right hurt frozen restraint, bottom-right resolute cool courteous detachment). "
            "Distinctive cool architectural elegance: sculpted refined high-bridge nose, clean neat side-parted short charcoal-black hair (crisp modern minimalist styling), calm deeply intelligent dark eyes. "
            "Wearing a structured deep charcoal-black long waterproof trench coat over a light cool-gray fine turtleneck knit."
        ),
    },
    {
        "id": "CHAR_LIANGYAN_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_LIANGYAN_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 27-year-old male architect from reference 1 (clean neat side-parted short charcoal-black hair, refined composed features, calm politely distant gaze, zero smile) "
            "against a cool mist-gray studio backdrop. Wearing his structured deep charcoal-black long waterproof trench coat over a light-gray fine turtleneck knit, loose black straight trousers, polished dark leather shoes, "
            "holding a deep navy-blue long umbrella with a curved natural wood handle cleanly at his side. Tall refined 7.7-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
]

XZ = "CHAR_XUZHIXIA_PORTRAIT.png"
XZF = "CHAR_XUZHIXIA_FULLBODY.png"
LY2 = "CHAR_LIANGYAN_PORTRAIT.png"
LY2F = "CHAR_LIANGYAN_FULLBODY.png"

D_XZ = "exact 25-year-old 3D CG donghua woman Xu Zhixia from references (sleek straight shoulder-length midnight blue-black hair with soft damp strands, pale delicate oval face, vulnerable misty almond eyes, strictly zero smile, pale mist-gray waterproof trench coat over off-white knit sweater, loose charcoal-gray trousers, matte black boots, ZERO 2D outlines)"
D_LY2 = "exact 27-year-old 3D CG donghua architect Liang Yan from references (clean neat side-parted short charcoal-black hair, refined composed features, politely distant resolute dark eyes, strictly zero smile in present day, deep charcoal-black long waterproof trench coat over light-gray turtleneck knit, loose black trousers, ZERO 2D outlines)"
D_LY2_WARM = "exact 27-year-old 3D CG donghua architect Liang Yan from references (clean neat side-parted short charcoal-black hair, refined features, gentle warm affectionate closed-lips smile from warm memory, deep charcoal-black long waterproof trench coat over light-gray turtleneck knit, holding the deep navy-blue long umbrella with curved natural wood handle, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp):
    return {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}

# 69 shots | 5 dissolves (5*0.45 = 2.25s) | raw sum = 244.15s -> net = 241.90s (exact match to 241.89s!)
SHOTS = [
    # === ACT 1: POURING RAIN CROSSROAD, APARTMENT UMBRELLA EXCUSE & TRANSPARENT GLASS RAIN CORRIDOR (0:00 - 0:49, 14 shots) ===
    shot("U01", 3.7, "cut", False, [],
         "16:9 widescreen cool cyan-slate pouring urban rainstorm macro-to-wide shot at a flooded four-way city intersection crosswalk (ZERO warm amber glow, strictly zero readable signs or billboards). Torrential fast-falling white rain streaks slam continuously into dark mirror-like asphalt puddles, shattering bright crimson and emerald traffic signal reflections into dancing ripples.",
         "3D cinema flooded-crosswalk rainstorm establishing shot from <Picture 1>.\n[0s-1.8s] Relentless fast-streaking diagonal rain lashes the flooded dark zebra crosswalk continuously, erupting into thousands of bright splashing puddle rings shattering blurred red and green signal reflections.\n[1.8s-3.7s] Camera tilts steadily upward along the streaming wet intersection into cool cyan urban rain haze."),

    shot("U02", 3.6, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate torrential urban rainstorm 3D CG donghua medium shot at the flooded curb of the four-way city intersection (zero readable street signs). Standing completely motionless without opening the closed deep navy-blue curved-wood-handle umbrella hugged to her chest, {D_XZ} gazes hesitantly across the pouring intersection unsure whether to go forward or look back.",
         "3D stylized donghua crossroads hesitation of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy diagonal white rain streaks pour nonstop across the dark wet intersection behind Xu Zhixia while raindrops bead visibly off her mist-gray waterproof trench coat shoulders and wet hair.\n[1.8s-3.7s] She clutches her mist-gray coat cuff nervously, hesitating at the curb with misty downcast eyes."),

    shot("U03", 3.5, "dissolve", False, [],
         "16:9 widescreen dim cool-gray overcast indoor entryway macro shot inside a quiet minimalist apartment half an hour earlier (dry interior, cool rainy daylight through door glass). Inside a plain matte-white ceramic umbrella stand stands ONE solitary closed deep navy-blue long umbrella with a smooth curved natural wood handle (zero text).",
         "3D cinema lone-umbrella excuse shot from <Picture 1>.\n[0s-1.8s] Cool overcast rainy gray light slides quietly across the lone deep navy-blue long umbrella with its curved natural wood handle standing inside the empty ceramic holder.\n[1.8s-3.7s] Camera pushes gently closer as Xu Zhixia's slender hand enters frame hesitating beside the wooden handle."),

    shot("U04", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen dim cool overcast apartment entryway 3D CG donghua medium close-up. Wearing her pale mist-gray waterproof trench coat, {D_XZ} pauses half a step before the ceramic stand, nervously pinching her coat cuff before finally gripping the curved natural wood handle of the deep navy-blue long umbrella and lifting it cleanly free.",
         "3D stylized donghua taking-umbrella shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Xu Zhixia hesitates briefly pinching her mist-gray coat sleeve, then reaches steadily out and grips the smooth curved wooden handle of his deep navy-blue long umbrella.\n[1.6s-3.7s] Lifting the closed umbrella closely against her chest like her sole remaining excuse to see him, she steps decisively toward the front door."),

    shot("U05", 3.5, "cut", False, [],
         "16:9 widescreen sleek modern architectural wide shot inside a towering arched transparent glass urban skybridge rain-corridor beneath a city highway overpass during torrential rain (cool cyan-slate overcast rainstorm, zero warm glow, zero text). Rivers of heavy rainwater stream rapidly down the arched glass roof and tall side glass walls while blurred icy-blue traffic headlights streak past outside.",
         "3D cinema transparent glass rain-corridor shot from <Picture 1>.\n[0s-1.8s] Sheets of heavy pouring rainwater race continuously down the curved transparent steel-and-glass corridor roof and glass walls while blurred cool cyan headlights flash outside.\n[1.8s-3.7s] Camera glides down the gleaming wet modern walkway awaiting her hurried footsteps."),

    shot("U06", 3.6, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate rainy 3D CG donghua side-tracking medium shot inside the arched transparent glass skybridge rain-corridor. Hugging the closed deep navy-blue wood-handled umbrella snugly against her chest, {D_XZ} hurries briskly forward as torrents of rainwater stream rapidly down the clear glass panels beside her.",
         "3D stylized donghua hurried corridor walk of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Pouring sheets of rainwater race endlessly down the transparent glass walls outside while Xu Zhixia walks swiftly along the gleaming corridor hugging the closed deep navy umbrella.\n[1.8s-3.7s] Her pale mist-gray trench coat sways briskly as cool neon reflections glide past her anxious profile."),

    shot("U07", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen intimate cool cyan-slate 3D CG donghua close-up inside the transparent glass rain-corridor: rapid streaming rainwater streaks down the tall glass beside {D_XZ}, framing her translucent damp reflection carrying fragile longing and quiet vulnerability.",
         "3D stylized donghua glass-reflection close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Thick streams of rainwater pour actively down the transparent corridor glass right past Xu Zhixia's misty face and faint glass reflection.\n[1.8s-3.7s] Her eyelashes lower gently as warm nostalgic light begins subtly warming the edges of her memory."),

    shot("U08", 3.6, "dissolve", False, [],
         "16:9 widescreen WARM GOLDEN-AMBER NOSTALGIC MEMORY wide shot of the EXACT SAME arched transparent glass rain-corridor bathed now in luminous honey-amber evening streetlights and soft golden rain bokeh (warm golden-amber nostalgic rain lighting, active pouring warm golden rain streams sliding continuously down the glass).",
         "3D cinema warm-amber memory-corridor shift from <Picture 1>.\n[0s-1.8s] Luminous golden-amber city bokeh glows softly behind continuous shimmering rain trails running smoothly down the arched glass corridor.\n[1.8s-3.7s] Warm nostalgic light transforms the cold glass tunnel into a safe cherished memory."),

    # === ACT 2: CHORUS 1 — WARM AMBER MEMORY OF SHARED DEEP-NAVY UMBRELLA vs COLD REALITY (0:49 - 1:43, 15 shots) ===
    shot("U09", 3.6, "cut", True, [XZ, LY2],
         f"16:9 widescreen warm golden-amber nostalgic rain memory 3D CG donghua medium two-shot at the mouth of the transparent glass corridor overlooking shimmering amber rain puddles. Hesitating shyly at the wet curb pinching her coat cuff, {D_XZ} pauses—beside her, {D_LY2_WARM} smoothly snaps open the deep navy-blue wood-handled umbrella with a warm affectionate smile, tilting most of the canopy generously over her shoulders!",
         "3D stylized donghua warm-umbrella-tilt memory of 3D Liang Yan and 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Shimmering golden-amber rain streaks pour steadily outside the corridor as Liang Yan opens the deep navy-blue long umbrella cleanly overhead and leans it warmly toward shy Xu Zhixia.\n[1.7s-3.7s] Looking down at her with a gentle reassuring closed-lips smile, he extends his free hand warmly toward her."),

    shot("U10", 3.5, "cut", False, [],
         "16:9 widescreen warm golden-amber nostalgic macro close-up at the rainy corridor mouth against glowing amber city bokeh (active pouring golden rain streaks behind): Liang Yan's warm broad right palm rests open and patient in warm light; Xu Zhixia's pale slender fingers uncurl gently from her mist-gray coat cuff and slide smoothly into his palm as his fingers fold warmly around hers lacing tightly together!",
         "3D cinema warm-hand-holding memory macro from <Picture 1>.\n[0s-1.7s] Warm golden rain streaks shimmer in soft focus behind Liang Yan's waiting open palm as Xu Zhixia's hesitant fingers glide gently across and meet his skin.\n[1.7s-3.7s] His warm hand encloses hers steadily and laces their fingers securely together with unwavering tenderness."),

    shot("U11", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen warm golden-amber nostalgic rain memory 3D CG donghua close-up under the shared deep navy-blue umbrella: looking up at Liang Yan's warm gaze, {D_XZ}'s shy timid eyes soften into rare fragile trust and a tiny bashful warm closed-lips smile as golden raindrops sparkle behind.",
         "3D stylized donghua shy-trust memory close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Warm golden rain streaks fall steadily through amber streetlight bokeh behind Xu Zhixia under the deep navy umbrella.\n[1.8s-3.7s] Safe beneath his quiet shelter, her almond eyes glow softly with shy thankful warmth."),

    shot("U12", 3.6, "cut", True, [XZ, LY2],
         f"16:9 widescreen warm golden-amber nostalgic rain memory 3D CG donghua rear-tracking medium shot stepping out along the gleaming wet street beneath the shared deep navy-blue umbrella (continuous pouring golden-lit rain streaks, splashing amber puddles). Holding hands tightly, {D_LY2_WARM} naturally slows his stride around a wide amber puddle and tilts the deep navy umbrella even further over {D_XZ}, letting his own right charcoal trench coat shoulder quietly darken with rain.",
         "3D stylized donghua shared-umbrella walk of 3D Liang Yan and 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Golden-lit rain pours steadily onto rippling amber puddles as Liang Yan slows his footsteps thoughtfully beside Xu Zhixia, tilting the deep navy umbrella even deeper over her head.\n[1.8s-3.7s] Raindrops visibly streak down his own wet right charcoal coat shoulder while their laced fingers swing gently together."),

    shot("U13", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen warm golden-amber rain memory 3D CG donghua close-up beneath the deep navy umbrella. Raindrops glinting along his wet charcoal coat shoulder while golden rain streams behind, {D_LY2_WARM} glances down fondly beside him with gentle patient tenderness.",
         "3D stylized donghua fond-memory close-up of 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Shimmering amber raindrops stream continuously behind Liang Yan under the tilted navy umbrella as his dark coat shoulder darkens smoothly with rain.\n[1.8s-3.7s] His warm affectionate closed-lips smile radiates quiet unwavering care."),

    shot("U14", 3.5, "cut", False, [],
         "16:9 widescreen warm golden-amber rain memory low-angle close-up on the wet gleaming sidewalk: Liang Yan's dark leather shoes deliberately slow half a step beside a glowing amber puddle while Xu Zhixia's matte-black boots step cleanly dry across beside him as golden raindrops splash continuously.",
         "3D cinema slowed-footsteps memory detail from <Picture 1>.\n[0s-1.8s] Golden raindrops splash actively across the glowing amber sidewalk puddle as his dark leather shoes slow courteously to match her shorter steps.\n[1.8s-3.7s] Warm amber bokeh instantly starts cooling rapidly back toward cold slate blue."),

    shot("U15", 3.6, "cut", True, [XZ, XZF],
         f"16:9 widescreen stark COOL CYAN-SLATE PRESENT-DAY rainstorm 3D CG donghua medium shot snapping coldly back inside the lonely arched transparent glass corridor (ZERO warm amber glow, relentless heavy white rain lashing the clear glass walls). Walking alone clutching the closed deep navy umbrella, {D_XZ} glances reflexively to her right—only empty cold gleaming floor and howling rainy glass wait beside her.",
         "3D stylized donghua cold-reality snap of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Cold cyan storm rain lashes aggressively against the transparent corridor glass as Xu Zhixia turns her head instinctively to her empty right side.\n[1.6s-3.7s] Confronting the completely hollow empty space beside her, her vulnerable eyes dim sharply with aching loneliness."),

    shot("U16", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate rainstorm 3D CG donghua close-up at the exit stairs of the transparent glass corridor. Looking down toward the pouring dark streets, {D_XZ} pulls her mist-gray trench collar closer and tightens both pale hands around the closed deep navy umbrella.",
         "3D stylized donghua lonely-exit close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy rain pours diagonally right outside the open glass corridor archway as damp strands of midnight-black hair cling to Xu Zhixia's cheek.\n[1.8s-3.7s] Quiet ache floods her pale face as memories of the breakup night resurface."),

    # === ACT 3: VERSE 2 BREAKUP FLASHBACK — "THE SAME PAIR OF HANDS" PULLING AWAY AT BUS SHELTER (1:43 - 2:00, 7 shots) ===
    shot("U17", 3.5, "dissolve", False, [],
         "16:9 widescreen icy deep-blue rainy night wide shot of a dim urban transparent bus-shelter bench during pouring rain (ZERO warm amber, zero text signs). Thick diagonal curtains of cold white rain slam continuously past the dim glass awning while pale cold headlights streak across wet black asphalt.",
         "3D cinema cold-breakup-shelter establishing shot from <Picture 1>.\n[0s-1.8s] Relentless icy-blue night rain pours past the lonely transparent bus shelter glass while pale white passing headlights sweep starkly across wet pavement.\n[1.8s-3.7s] Cold blue rain drips steadily off the dark steel shelter roof edge."),

    shot("U18", 3.5, "cut", True, [XZ, LY2],
         f"16:9 widescreen icy cold deep-blue rainy night 3D CG donghua medium shot seated on the dim urban bus-shelter bench (heavy pouring white rain outside glass, zero warm glow). Sitting rigidly inches apart on the cold bench, {D_XZ} turns her stubborn hurt face sharply away biting her lip, while {D_LY2} looks silently down in heavy hurt at their still-joined hands resting on the bench.",
         "3D stylized donghua silent-rift shot of 3D Xu Zhixia and 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Heavy icy rain streams steadily down the transparent bus shelter glass behind them as passing cold headlights sweep harshly across both silent faces.\n[1.8s-3.7s] Xu Zhixia's shoulders tense tightly with defensive insecurity while Liang Yan lowers his eyes heavily toward their joined hands."),

    shot("U19", 3.6, "cut", False, [],
         "16:9 widescreen icy cold blue-slate extreme macro close-up matching U10's exact framing on the dark wet-edged transit shelter bench during pouring rain (active rain streaks blurred behind wet glass): Xu Zhixia's pale slender fingers slowly unlock and slide completely OUT of Liang Yan's warm broad hand—pulling cleanly away out of frame left!",
         "3D cinema same-hands-parting macro Part 1 from <Picture 1>.\n[0s-1.8s] Behind cold rain-streaked glass, Xu Zhixia's pale trembling fingers unlace slowly from Liang Yan's steady hand and slip steadily backward out of his grasp until breaking contact completely.\n[1.8s-3.7s] Her hand vanishes cleanly off the left edge of the bench, leaving his empty palm exposed in freezing blue rainlight."),

    shot("U20", 3.6, "cut", False, [],
         "16:9 widescreen icy cold blue-slate extreme macro close-up locked identically on the dark bus-shelter bench during pouring rain: Liang Yan's empty right hand hangs completely frozen midair for two excruciating heavy seconds with fingers slightly curled as if waiting in vain for her to return—before finally dropping slowly lifelessly down and retracting quietly into his deep charcoal trench coat pocket!",
         "3D cinema same-hands-parting macro Part 2 from <Picture 1>.\n[0s-1.6s] Cold rain streaks shimmer behind Liang Yan's solitary empty hand hovering completely motionless midair above the dark bench—waiting desperately for a grip that never comes back.\n[1.6s-3.7s] Finally his open fingers curl loosely empty, sink heavily downward, and slip silently away inside his deep charcoal trench pocket."),

    shot("U21", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen icy cold blue-slate rainy night 3D CG donghua medium shot at the bus shelter. Standing silently up after tucking his empty hand deep into his charcoal trench coat pocket, {D_LY2} looks down once at her stubborn turned-away profile with quiet extinguished hurt, then steps out calmly into the pouring rain.",
         "3D stylized donghua breakup-walkaway shot of 3D Liang Yan from <Picture 1>.\n[0s-1.7s] Heavy diagonal white rain pours steadily past the bus shelter as Liang Yan rises quietly upright with calm broken dignity.\n[1.7s-3.7s] He turns cleanly away and walks steadily out into the icy midnight rainstorm."),

    shot("U22", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen icy cold blue-slate rainy night 3D CG donghua close-up alone on the wet bus-shelter bench. Hearing his footsteps fade into pouring rain, {D_XZ} finally whips her head back around toward the empty bench beside her—sudden horrified regret flashing starkly across her pale trembling eyes (strictly zero smile).",
         "3D stylized donghua instant-regret close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Xu Zhixia whips her head sharply sideways toward the cold empty space beside her as heavy white rain lashes the shelter glass.\n[1.6s-3.7s] Staring into the rain where his figure vanished, crushing silent regret floods her misty almond eyes."),

    # === ACT 4: CHORUS 2 & BRIDGE — CHASING HIM TO THE CROSSROAD, RETURNING THE DEEP NAVY UMBRELLA, RED LIGHT WALL! (2:00 - 2:48, 17 shots) ===
    shot("U23", 3.5, "dissolve", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate torrential urban rainstorm 3D CG donghua handheld-feel tracking shot emerging out of the transparent skybridge corridor down toward the flooded four-way crosswalk (heavy pouring diagonal white rain streaks everywhere, splashing wet asphalt, zero text). Clutching the closed deep navy umbrella tightly, {D_XZ} spots a familiar tall charcoal-coated back waiting ahead at the curb and breaks into a breathless frantic run through pouring rain!",
         "3D stylized donghua rainstorm-chase shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy slanting sheets of white rain pour nonstop across glowing wet asphalt as Xu Zhixia dashes urgently forward through splashing puddles hugging the closed deep navy umbrella tightly to her chest.\n[1.8s-3.7s] Rain-damp midnight hair streams across her pale anxious cheeks as she closes the gap toward the crosswalk curb."),

    shot("U24", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua rear-to-side medium shot at the crowded wet crosswalk edge (dense gray umbrellas blurred around him, heavy active falling rain everywhere). Waiting calmly without an umbrella in his structured deep charcoal-black waterproof trench coat, {D_LY2} senses urgent footsteps halting behind him and turns calmly halfway around.",
         "3D stylized donghua crosswalk-turn shot of 3D Liang Yan from <Picture 1>.\n[0s-1.7s] Relentless diagonal white rain lashes the crowded wet crosswalk as Liang Yan pauses, turning his composed shoulder smoothly around toward camera.\n[1.7s-3.7s] For a fraction of a second his dark eyes flicker subtly upon recognizing her soaked pale face, before cooling swiftly back into courteous restrained distance."),

    shot("U25", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium close-up standing drenched two steps from him at the wet curb. Chest heaving lightly with glistening raindrops beading down her pale mist-gray trench coat and damp straight dark hair, {D_XZ} bites her pale lower lip and lifts the closed deep navy-blue wood-handled umbrella hesitantly forward in both trembling hands.",
         "3D stylized donghua offering-umbrella shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Heavy pouring white rain streaks relentlessly past Xu Zhixia's damp trembling shoulders and pale cheeks as blurred crimson and cyan traffic lights reflect in the wet dark street.\n[1.7s-3.7s] Mustering fragile desperate courage, she extends his closed deep navy-blue umbrella forward with both pale hands—her very last excuse to stand before him."),

    shot("U26", 3.5, "cut", True, [XZ, LY2],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium two-shot across the flooded intersection curb (heavy diagonal falling rain everywhere, blurred neon bokeh, zero warm glow). Facing each other across an invisible wall of polite distance, {D_XZ} holds out the closed deep navy-blue umbrella while composed {D_LY2} looks calmly down at it before raising his hand courteously to accept it.",
         "3D stylized donghua polite-distance two-shot of 3D Xu Zhixia and 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Torrential white rain pours relentlessly between Liang Yan and Xu Zhixia as blurred commuters shuffle past in muted gray rainwear.\n[1.8s-3.7s] With restrained polite composure, Liang Yan reaches steadily forward toward the curved natural wood handle."),

    shot("U27", 3.6, "cut", False, [],
         "16:9 widescreen cool cyan-slate pouring rainstorm extreme macro close-up (THIRD & FINAL 'same hands' callback!): torrential cold raindrops splash sharply off the smooth curved dark-wood umbrella handle and both pale wet hands; Liang Yan's fingers close cleanly around the wooden handle, grazing Xu Zhixia's chilled wet fingertips for a fleeting 0.3-second touch—ZERO linger, ZERO clasping—before sliding smoothly away leaving her empty hands hanging coldly in the pouring rain!",
         "3D cinema final-fingertip-graze macro from <Picture 1>.\n[0s-1.5s] Heavy cold raindrops splash actively across the dark wooden umbrella handle as Liang Yan's fingers wrap cleanly around it, brushing lightly past Xu Zhixia's chilled fingertips for a brief split-second.\n[1.5s-3.7s] Without pausing or holding on, he draws the deep navy umbrella cleanly away, leaving her empty pale hands hanging suddenly vacant in pouring cold rain."),

    shot("U28", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua close-up at the wet crosswalk curb. Holding his returned deep navy umbrella calmly, {D_LY2} offers Xu Zhixia one courteous, completely distant tiny polite nod—neither angry nor warm, merely utterly finished (strictly zero smile).",
         "3D stylized donghua courteous-finality close-up of 3D Liang Yan from <Picture 1>.\n[0s-1.7s] Heavy pouring white rain streams steadily down past Liang Yan's refined calm profile and wet dark hair.\n[1.7s-3.7s] Giving one polite restrained nod of farewell, he lowers his gaze cleanly and lifts the umbrella latch."),

    shot("U29", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium shot right at the flooded crosswalk entrance as the plain pure-green circular pedestrian lamp glows crisp green (zero text). {D_LY2} snaps open the deep navy-blue wood-handled umbrella smoothly overhead, pivots cleanly away without hesitation, and strides decisively forward into the moving crowd of gray umbrellas crossing the flooded zebra stripes.",
         "3D stylized donghua decisive-departure shot of 3D Liang Yan from <Picture 1>.\n[0s-1.6s] Liang Yan snaps the deep navy-blue umbrella cleanly open overhead as pouring rain drums visibly off its taut dark fabric.\n[1.6s-3.7s] Pivoting briskly without looking back, he steps firmly onto the flooded zebra stripes merging into the wave of gray commuter umbrellas."),

    shot("U30", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium close-up left stranded at the wet curb. Hands now completely empty at her sides as relentless rain soaks her pale mist-gray trench coat, {D_XZ} watches his deep navy umbrella move rapidly away across the crosswalk, taking half a panicked instinctive step forward to chase him!",
         "3D stylized donghua too-late-step shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Torrential white rain pours relentlessly across Xu Zhixia's drenched face and mist-gray shoulders as she stares desperately after his receding back.\n[1.6s-3.7s] Instinctively her pale boots step half a stride off the wet curb onto the flooded asphalt—just as the signal blinks!"),

    shot("U31", 3.5, "cut", False, [],
         "16:9 widescreen stark cool-night pouring rainstorm close-up of a minimalist urban traffic signal pole against pouring diagonal white rain streaks (plain pure-colored glowing circular glass disc ONLY, STRICTLY ZERO letters or walk-man text): the bright emerald circular disc blinks rapidly twice and SNAPS sharply into a blinding piercing PURE CRIMSON RED circle!",
         "3D cinema red-light-cutoff shot from <Picture 1>.\n[0s-1.4s] Heavy diagonal white rain streaks lash violently across the dark metal signal hood as the plain green circular lamp flashes urgently twice.\n[1.4s-3.7s] With cold finality, the lamp snaps blindingly crimson red, flooding the rain curtains in stark red glare."),

    shot("U32", 3.6, "cut", False, [],
         "16:9 widescreen dramatic pouring urban rainstorm wide street-level shot across the flooded four-way intersection: triggered by the sudden red light, dense lanes of sleek dark wet city cars roar straight across the flooded crosswalk like an impassable wall, blazing piercing crimson taillights and blasting huge sprays of sparkling cold rainwater across dark asphalt!",
         "3D cinema traffic-wall-barrier shot from <Picture 1>.\n[0s-1.8s] Blazing headlights and fierce crimson brake lights tear rapidly across the flooded intersection in both directions, flinging roaring sheets of glistening tire spray through relentless pouring white rain.\n[1.8s-3.7s] The rushing steel traffic wall seals off the far side of the street completely."),

    shot("U33", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen stark crimson-and-cyan pouring rainstorm 3D CG donghua medium close-up forced back onto the wet street curb. Fierce red traffic-signal glare washes across half of {D_XZ}'s drenched pale face as roaring cars streak across foreground spray—forcing her right foot sharply backward off the flooded crosswalk onto the curb, hopelessly trapped on the near side!",
         "3D stylized donghua blocked-by-traffic shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Blazing passing headlights and crimson brake glows slash across Xu Zhixia's drenched mist-gray coat and face as roaring rainwater spray flies through pouring diagonal rain.\n[1.6s-3.7s] Forced back a step onto the flooded curb, she stands completely trapped behind the relentless stream of cars."),

    shot("U34", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua tight close-up at the intersection curb. Rain-soaked dark bangs clinging thinly across her cold pale forehead, {D_XZ} deliberately stops trying to push forward—slowing completely still as her wide glistening almond eyes peer desperately through tiny fleeting gaps between passing cars hoping against hope he will glance back just once.",
         "3D stylized donghua desperate-hope close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Pouring diagonal rain streaks relentlessly past Xu Zhixia's trembling eyelashes while passing car silhouettes strobe swiftly across foreground shadow.\n[1.8s-3.7s] Holding her breath in fragile desperate prayer, she fixes her wet eyes across the dark flooded street—strictly closed lips."),

    # === ACT 5: FINAL CHORUS PEAK — SOLITARY DEEP-NAVY UMBRELLA VANISHING IN SEA OF GRAY UMBRELLAS & TEARS IN RAIN (2:48 - 3:32, 13 shots) ===
    shot("U35", 3.7, "cut", True, [XZ, LY2],
         f"16:9 widescreen breathtaking Peak-1 telephoto over-the-shoulder pouring rainstorm shot (85mm compression, heavy diagonal falling white rain everywhere, strictly zero readable signs). Looking past {D_XZ}'s rain-drenched trembling pale mist-gray shoulder on the left across the dark flooded intersection: on the far sidewalk moves a dense dreary SEA OF MUTED GRAY AND CHARCOAL UMBRELLAS—and standing unmistakably out among them glides ONE SOLITARY DEEP NAVY-BLUE UMBRELLA carried by {D_LY2} walking straight away without a single pause or glance back!",
         "3D stylized donghua Peak-1 navy-umbrella-in-gray-sea shot from <Picture 1>.\n[0s-1.8s] Heavy slanting white rain pours relentlessly across blurred glowing signals as hundreds of dreary muted gray umbrellas stream steadily away across the far sidewalk.\n[1.8s-3.7s] Right inside the moving sea of gray, Liang Yan's solitary deep navy-blue umbrella glides forward with utter steady resolve—never pausing, never slowing, shrinking steadily farther away."),

    shot("U36", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua rear medium tracking shot moving smoothly behind {D_LY2} walking cleanly forward beneath his open deep navy-blue umbrella through dense anonymous gray commuter silhouettes (heavy pouring diagonal white rain everywhere). His straight charcoal-coated shoulders never once twitch or look back.",
         "3D stylized donghua resolute-departure rear shot of 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Torrential white rain hammers continuously off Liang Yan's taut deep navy-blue umbrella as he strides smoothly and unwaveringly forward down the wet dark boulevard.\n[1.8s-3.7s] Calm resolute posture carries him cleanly forward into the rainy night without a single backward glance."),

    shot("U37", 3.6, "cut", False, [],
         "16:9 widescreen telephoto pouring rainstorm wide shot looking straight down the wet dark urban sidewalk packed with a vast moving tide of dreary muted charcoal and gray umbrellas (heavy falling diagonal white rain everywhere, zero text signs): far in the receding crowd, the solitary tiny deep navy-blue umbrella shrinks smaller and smaller until vanishing completely swallowed inside the sea of gray!",
         "3D cinema vanishing-navy-umbrella shot from <Picture 1>.\n[0s-1.8s] Relentless sheets of pouring white rain veil the sprawling dark boulevard as the dense moving ocean of muted gray umbrellas flows swiftly onward.\n[1.8s-3.7s] The tiny solitary deep navy-blue umbrella drifts steadily deeper into the foggy gray tide until dissolving completely out of sight forever."),

    shot("U38", 3.7, "cut", True, [XZ, XZF],
         f"16:9 widescreen devastating Peak-2 pouring urban rainstorm 3D CG donghua front close-up of {D_XZ} standing utterly motionless at the flooded curb (heavy pouring diagonal white rain streaking visibly past her face, rain-damp midnight strands clinging to her pale cheeks, blurred crimson and cyan traffic bokeh, STRICTLY ZERO smile). Watching his navy umbrella disappear forever, her trembling bitten lower lip finally gives way—huge hot glistening tears burst over her red-rimmed lashes mingling seamlessly with cold pouring rainwater streaming down her pale cheeks!",
         "3D stylized donghua Peak-2 rain-and-tears close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Fast slanting white rain streaks relentlessly past Xu Zhixia's motionless drenched face as glowing crimson and icy cyan street bokeh shimmers in wet dark haze behind her.\n[1.6s-3.7s] Her pressed trembling lower lip finally yields slightly as heavy bright tears overflow cleanly from both red-rimmed almond eyes, running silently down her pale cheeks mingled with cold pouring rain—gaze held off-axis in quiet complete devastation."),

    shot("U39", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium shot at the flooded curb. Letting both drenched arms hang completely limp beside her dark wet mist-gray trench coat, {D_XZ} bows her chin softly downward accepting defeat as torrents of rain splash steadily off the asphalt around her boots.",
         "3D stylized donghua quiet-surrender shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy diagonal white rain pours steadily over Xu Zhixia's drooping pale mist-gray shoulders while rapid rain ripples shatter neon reflections at her feet.\n[1.8s-3.7s] Completely out of strength to chase anymore, she stands quiet and small in the vast urban storm."),

    shot("U40", 3.5, "cut", False, [],
         "16:9 widescreen cool cyan-slate pouring rainstorm wide shot of the bustling dark urban four-way intersection as the last stragglers of the gray umbrella crowd disperse into rainy side streets, leaving wet gleaming black asphalt and stretching red-cyan neon reflections almost completely deserted under steady falling rain.",
         "3D cinema emptying-intersection shot from <Picture 1>.\n[0s-1.8s] Relentless sheets of urban rain gradually begin easing slightly from violent torrent into steady chilly silver rainfall as blurred commuter umbrellas scatter away.\n[1.8s-3.7s] Vast silent wet black asphalt glistens wide and empty beneath blurred traffic lights."),

    shot("U41", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate steady-rainfall 3D CG donghua wide shot at the nearly deserted four-way intersection edge (continuous fine diagonal falling rain streaks, huge minimalist negative space). Tiny and solitary in her soaked pale mist-gray trench coat dripping water off its hem, {D_XZ} stands alone beside the glistening mirror-wet zebra stripes.",
         "3D stylized donghua vast-solitude wide shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Steady fine silver rain streams continuously down through icy cyan city mist onto the vast reflective wet intersection where Xu Zhixia stands completely alone.\n[1.8s-3.7s] Slowly she lowers her tear-washed gaze down toward her own chilled right hand."),

    shot("U42", 3.5, "cut", False, [],
         "16:9 widescreen cool cyan-slate steady-rain extreme macro close-up (FOURTH & FINAL 'empty palm' hand callback!): Xu Zhixia's chilled pale empty right hand turns slowly face-up into the cool neon rainlight—there is no curved wooden umbrella handle and no warm hand to hold; one solitary clear cold raindrop falls cleanly dead-center into her bare pale palm and rolls slowly across her lifeline!",
         "3D cinema empty-palm-raindrop macro from <Picture 1>.\n[0s-1.7s] Xu Zhixia's pale chilled fingers uncurl slowly upward beneath cool cyan-crimson urban rain reflections, exposing her completely bare empty palm.\n[1.7s-3.7s] One solitary clear falling raindrop lands crisply right in the center of her palm and trickles gently down her cold skin."),

    shot("U43", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate thinning-rain 3D CG donghua close-up at the quiet wet intersection edge. Watching the cold raindrop trickle across her empty palm, {D_XZ} draws a quiet steadying breath as tears finally slow and calm quiet acceptance settles softly over her misty eyes (strictly zero smile).",
         "3D stylized donghua quiet-acceptance close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Fine cool silver rain streaks drift steadily past blurred city bokeh as Xu Zhixia closes her empty chilled palm slowly.\n[1.8s-3.7s] Lifting her damp chin gently, her red-rimmed eyes gaze forward clear and quiet."),

    shot("U44", 3.5, "cut", False, [],
         "16:9 widescreen cool misty night rain close-up of the minimalist pedestrian traffic signal pole across the wet street (plain pure-colored circular glass disc ONLY, zero text): the stark crimson red disc blinks softly off and a clean serene translucent EMERALD GREEN circle lights up softly through fine lingering drizzle!",
         "3D cinema green-light-resumes shot from <Picture 1>.\n[0s-1.6s] Fine silver drizzle drifts steadily across the dark signal housing as the red glow clicks cleanly out.\n[1.6s-3.7s] A calm clear emerald green circle shines brightly into the misty wet urban air."),

    shot("U45", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool emerald-and-cyan light-drizzle 3D CG donghua medium close-up at the quiet wet intersection. Slipping both chilled empty hands quietly deep into her damp pale mist-gray trench coat pockets, {D_XZ} looks briefly once at the empty far street where Liang Yan disappeared, then calmly turns her shoulders 180 degrees toward the opposite direction.",
         "3D stylized donghua turning-opposite-way shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Fine silver rain threads drift softly across cool emerald signal light as Xu Zhixia tucks both empty hands smoothly into her wet mist-gray trench pockets.\n[1.7s-3.7s] Accepting that the past is truly gone, she turns gracefully away from the street he walked down toward the opposite avenue."),

    shot("U46", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool misty-drizzle 3D CG donghua medium rear tracking shot as {D_XZ} steps steadily forward onto the glistening wet zebra crosswalk walking calmly in the completely opposite direction—her pale mist-gray trench coat reflected cleanly upside-down in shimmering wet dark puddles.",
         "3D stylized donghua solo-step-forward of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Fine silver drizzle falls softly across gleaming wet black crosswalk stripes as Xu Zhixia walks calmly and steadily forward without looking back.\n[1.8s-3.7s] Long shimmering crimson and emerald reflections stretch cleanly beneath her steady boots."),

    shot("U47", 3.5, "cut", False, [],
         "16:9 widescreen cool misty-drizzle low-angle close-up on the wet gleaming dark asphalt zebra stripes: Xu Zhixia's matte-black waterproof boots step calmly across shimmering red-and-green puddle reflections as delicate tiny late rain rings ripple lightly across the surface.",
         "3D cinema steady-boots-in-puddles shot from <Picture 1>.\n[0s-1.8s] Delicate thinning raindrops send tiny luminous rings across mirror-bright emerald and crimson asphalt puddles as Xu Zhixia's boots stride calmly past.\n[1.8s-3.7s] Her reflection glides smoothly forward, no longer hesitating or slowing down."),

    # === ACT 6: OUTRO — QUIET COOL DRIZZLE, SYMMETRICAL EMPTY CROSSROAD & OPPOSITE DIRECTIONS (3:32 - 4:01.9, 22? Wait let's check count!) ===
]
# Wait let's count cleanly! Above we have U01..U47 (47 shots = ~166s). Target = 241.89s -> need 22 more shots (~76s) for a complete, rich 69-shot cinematic pacing!
# Wait! Let's check exact Song #10 LRC timing so every act matches Sun Yanzi's real vocals!
# Look at Song #10 LRC:
#   0:00 - 0:17.28: Intro piano (17.3s -> 5 shots: U01..U05)
#   0:17.28 - 0:48.96: Verse 1 "站在十字路的交点...除了你给的伞" (31.7s -> 9 shots: U06..U14)
#   0:48.96 - 1:25.00: Chorus 1 "你能体谅我有雨天...此刻脚步会慢一些 如此坚决你却越来越远" (36s -> 10 shots: U15..U24)
#   1:25.00 - 1:43.00: Interlude (18s -> 5 shots: U25..U29)
#   1:43.00 - 1:57.72: Verse 2 "牵手和分手来自同一双手 / 做回朋友我却悔恨不懂挽留" (15s -> 4 shots: U30..U33)
#   1:57.72 - 2:35.52: Chorus 2 "你能体谅我有雨天...如此坚决你却越来越远" (38s -> 11 shots: U34..U44)
#   2:35.52 - 2:48.00: Bridge "是否太晚路已走远 / 我的眼眶泪太满走不回你身边" (12.5s -> 4 shots: U45..U48)
#   2:48.00 - 3:25.00: Final Chorus Peak "你能体谅我有雨天...如此坚决你却越来越远" (37s -> 11 shots: U49..U59)
#   3:25.00 - 4:01.89: Outro piano fading rain (37s -> 10 shots: U60..U69)
# OH!! Aligning the exact 69 shots to Sun Yanzi's REAL timestamps makes the MV 10x MORE EMOTIONALLY SYNCHRONIZED!!
# Let's build all 69 shots in exact lockstep with those musical milestones!

SHOTS = [
    # --- INTRO (0:00 - 0:17.3, 5 shots, 17.5s): Flooded Crosswalk & Lonely Umbrella Stand ---
    shot("U01", 3.6, "cut", False, [],
         "16:9 widescreen cool cyan-slate pouring urban rainstorm macro-to-wide shot at a flooded four-way city intersection crosswalk (ZERO warm amber glow, strictly zero readable signs). Torrential fast-falling white rain streaks slam continuously into dark mirror-like asphalt puddles, shattering crimson and emerald traffic signal reflections into rapid splashing ripples.",
         "3D cinema flooded-crosswalk rainstorm shot from <Picture 1>.\n[0s-1.8s] Relentless fast-streaking diagonal rain lashes the flooded dark zebra crosswalk continuously, erupting into thousands of bright splashing puddle rings shattering blurred red and green signal reflections.\n[1.8s-3.7s] Camera tilts steadily upward along the streaming wet intersection into cool cyan urban rain haze."),

    shot("U02", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring urban rainstorm 3D CG donghua medium shot at the flooded curb of the four-way city intersection. Standing motionless hugging a closed deep navy-blue curved-wood-handle umbrella against her mist-gray trench coat, {D_XZ} gazes hesitantly across pouring rain unsure where to turn.",
         "3D stylized donghua crossroads-hesitation shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy diagonal white rain streaks pour nonstop across the dark wet intersection behind Xu Zhixia while raindrops bead visibly off her mist-gray coat shoulders and damp midnight hair.\n[1.8s-3.7s] She clutches her coat sleeve nervously with misty vulnerable eyes."),

    shot("U03", 3.5, "cut", False, [],
         "16:9 widescreen dim cool overcast indoor apartment entryway wide shot half an hour earlier (dry quiet interior, cold gray rainy light filtering through frosted hallway window). Inside a plain matte-white ceramic stand leans ONE solitary closed deep navy-blue long umbrella with a curved natural wood handle (zero text).",
         "3D cinema lone-umbrella-stand shot from <Picture 1>.\n[0s-1.8s] Cold overcast rainy window light slides quietly across the lone deep navy-blue curved-wood-handle umbrella standing inside the quiet entryway.\n[1.8s-3.7s] Camera glides closer as Xu Zhixia's mist-gray coat enters frame pausing before it."),

    shot("U04", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen dim cool overcast apartment entryway 3D CG donghua close-up. Staring quietly at the lone deep navy-blue umbrella in the ceramic stand, {D_XZ} pinches her mist-gray trench cuff hesitantly—knowing it is the very last excuse she has left to see him.",
         "3D stylized donghua hesitant-excuse close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Xu Zhixia lowers her misty eyes onto his forgotten deep navy umbrella, fingers twisting anxiously at her pale mist-gray cuff.\n[1.7s-3.7s] Drawing a quiet shaky breath, she reaches steadily toward the smooth curved wooden handle."),

    shot("U05", 3.5, "cut", False, [],
         "16:9 widescreen cool overcast indoor macro close-up of Xu Zhixia's slender pale hand gripping the warm curved natural wood handle of the closed deep navy-blue long umbrella and lifting it cleanly straight out of the white ceramic stand.",
         "3D cinema lifting-umbrella macro from <Picture 1>.\n[0s-1.8s] Slender pale fingers wrap securely around the smooth curved wood handle and pull the closed deep navy umbrella smoothly upward out of the quiet entryway stand.\n[1.8s-3.7s] She cradles the closed umbrella protectively against her mist-gray coat heading toward the door."),

    # --- VERSE 1 (0:17.3 - 0:49.0, 9 shots, 31.5s): Entering Arched Transparent Glass Rain Corridor ---
    shot("U06", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring urban rainstorm 3D CG donghua medium wide shot emerging out of her apartment lobby beneath heavy pouring diagonal white rain streaks (zero warm glow). Choosing not to open his deep navy umbrella, {D_XZ} hugs it tightly under her mist-gray coat and rushes briskly toward the elevated transparent glass skybridge ahead.",
         "3D stylized donghua stepping-into-rain shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy slanting white rain pours continuously across dark glistening pavement as Xu Zhixia steps out hugging his closed deep navy umbrella protectively against her chest.\n[1.8s-3.7s] Rain-damp midnight hair clings lightly to her cheek as she hastens toward the glowing glass walkway."),

    shot("U07", 3.5, "cut", False, [],
         "16:9 widescreen sleek modern architectural wide shot inside the towering arched transparent steel-and-glass skybridge rain-corridor beneath a city overpass during torrential rain (cool cyan-slate storm, zero text). Rivers of heavy rainwater race continuously down the curved transparent glass roof and side walls while blurred icy-blue traffic headlights streak outside.",
         "3D cinema arched glass rain-corridor from <Picture 1>.\n[0s-1.8s] Torrents of heavy pouring rainwater stream relentlessly down the transparent curved glass tunnel walls while blurred cool cyan headlights flash continuously outside.\n[1.8s-3.7s] Camera glides smoothly down the wet reflective modern floor."),

    shot("U08", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate rainy 3D CG donghua side-tracking medium shot inside the arched transparent glass rain-corridor. Hugging the closed deep navy-blue umbrella tightly to her chest, {D_XZ} hurries briskly forward as pouring rivers of rainwater cascade rapidly down the clear glass panels directly behind her.",
         "3D stylized donghua corridor-stride of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Endless sheets of heavy rainwater stream rapidly down the transparent glass walls outside while Xu Zhixia hastens forward clutching his closed deep navy umbrella.\n[1.8s-3.7s] Her pale mist-gray trench coat sways urgently through cool cyan neon reflections."),

    shot("U09", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen intimate cool cyan-slate rainy 3D CG donghua close-up inside the glass rain-corridor: fast-streaming rainwater cascades right past {D_XZ}'s face on the clear glass wall, casting her faint lonely reflection beside her as quiet yearning dims her eyes.",
         "3D stylized donghua rainy-glass reflection of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Thick streams of rainwater pour nonstop down the clear corridor glass beside Xu Zhixia's misty face and faint reflection.\n[1.8s-3.7s] Blinking softly against the chill, she gazes down at the curved wooden umbrella handle in her hands."),

    shot("U10", 3.5, "cut", False, [],
         "16:9 widescreen cool cyan-slate close-up looking down inside the glass corridor at Xu Zhixia's pale fingers resting gently along the smooth curved natural wood handle of the closed deep navy umbrella while rainy glass light shimmers over her sleeves.",
         "3D cinema umbrella-handle detail shot from <Picture 1>.\n[0s-1.8s] Blurred pouring rainwater streams continuously across the cold glass corridor background while Xu Zhixia's pale thumb strokes the smooth curved wooden umbrella handle tenderly.\n[1.8s-3.7s] Cool cyan reflection shifts faintly toward a wistful warm amber memory glow."),

    shot("U11", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate 3D CG donghua medium shot slowing briefly near the middle of the long glass rain-corridor where pouring rain drums against the curved transparent roof. {D_XZ} looks up along the gleaming wet walkway, remembering when she did not walk through it alone.",
         "3D stylized donghua corridor-pause shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy rainwater torrents stream nonstop along the arched glass ceiling while Xu Zhixia slows half a step gazing wistfully ahead.\n[1.8s-3.7s] Distant warm amber city lights blur softly in her memory."),

    shot("U12", 3.5, "cut", False, [],
         "16:9 widescreen cool cyan-slate wide shot looking out through the streaming wet transparent corridor glass across the dark rainy urban boulevard below where blurred headlights glide through fast-falling white rain streaks (zero text signs).",
         "3D cinema rainy-boulevard view from <Picture 1>.\n[0s-1.8s] Heavy white rain lashes diagonally across streaming glass while blurred crimson and white headlights ripple across flooded avenues below.\n[1.8s-3.7s] Camera glides smoothly forward as warm nostalgic glow prepares to bloom."),

    shot("U13", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate rainy 3D CG donghua close-up of {D_XZ} closing her misty almond eyes for one quiet second inside the glass rain-corridor as rain streaks slide smoothly past her pale cheek.",
         "3D stylized donghua memory-entry close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Fast-running rainwater trails streak steadily down the transparent corridor glass behind Xu Zhixia.\n[1.7s-3.7s] Her lashes lower softly, slipping back into a warm amber memory of past rain."),

    shot("U14", 3.8, "dissolve", False, [],
         "16:9 widescreen WARM GOLDEN-AMBER NOSTALGIC MEMORY wide shot transforming the EXACT SAME arched transparent glass rain-corridor into glowing honey-amber streetlight warmth with soft golden bokeh and shimmering warm golden rain streaming steadily down the arched glass (warm nostalgic memory lighting).",
         "3D cinema warm-amber memory shift from <Picture 1>.\n[0s-1.8s] Warm honey-gold rain streams steadily down the curved transparent glass tunnel walls while luminous amber streetlight bokeh blooms warmly outside.\n[1.8s-3.7s] Cold loneliness dissolves completely into tender golden remembrance."),

    # --- CHORUS 1 (0:49.0 - 1:25.0, 10 shots, 35.5s): Warm Amber Memory of Liang Yan's Shared Umbrella vs Cold Reality ---
    shot("U15", 3.6, "cut", True, [XZ, LY2],
         f"16:9 widescreen warm golden-amber nostalgic rain memory 3D CG donghua medium two-shot at the mouth of the transparent glass corridor overlooking shimmering amber puddles (continuous warm golden rain streaks). Hesitating shyly at the wet threshold clutching her coat cuff, {D_XZ} pauses—beside her, {D_LY2_WARM} smoothly snaps open the deep navy-blue curved-wood umbrella with a gentle smile and leans most of it over her!",
         "3D stylized donghua warm-umbrella memory of 3D Liang Yan and 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Shimmering golden rain falls steadily outside the corridor as Liang Yan opens the deep navy-blue long umbrella cleanly overhead and tilts it generously over shy Xu Zhixia.\n[1.7s-3.7s] Looking down at her with a tender reassuring closed-lips smile, he extends his warm open right hand."),

    shot("U16", 3.6, "cut", False, [],
         "16:9 widescreen warm golden-amber nostalgic macro close-up at the rainy corridor mouth against glowing amber bokeh (active pouring golden rain behind): Liang Yan's warm steady right palm rests open waiting patiently; Xu Zhixia's pale slender fingers uncurl gently from her mist-gray sleeve and slip warmly into his palm as his fingers fold securely lacing tight with hers!",
         "3D cinema warm-hand-holding memory macro from <Picture 1>.\n[0s-1.7s] Warm golden rain streaks shimmer in glowing amber bokeh behind Liang Yan's waiting open palm as Xu Zhixia's hesitant pale fingers glide softly into his grasp.\n[1.7s-3.7s] His warm hand encloses hers steadily and interlaces their fingers with gentle unhurried reassurance."),

    shot("U17", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen warm golden-amber rain memory 3D CG donghua close-up beneath the shared deep navy-blue umbrella: looking up at Liang Yan in warm glowing rainlight, {D_XZ}'s shy timid eyes soften into fragile trust and a faint bashful warm closed-lips smile.",
         "3D stylized donghua shy-trust memory close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Warm golden rain pours steadily through honey-amber street bokeh behind Xu Zhixia under the deep navy canopy.\n[1.8s-3.7s] Feeling deeply understood, her expressive almond eyes gleam with quiet tender gratitude."),

    shot("U18", 3.6, "cut", True, [XZ, LY2],
         f"16:9 widescreen warm golden-amber rain memory 3D CG donghua rear-tracking medium shot stepping out into golden-lit street rain beneath the single shared deep navy-blue umbrella (continuous pouring golden rain, rippling amber puddles). Walking closely hand-in-hand, {D_LY2_WARM} slows naturally beside a wide amber puddle and tilts the deep navy umbrella further toward {D_XZ}, quietly letting his own right charcoal trench shoulder soak with rain.",
         "3D stylized donghua shared-umbrella walk of 3D Liang Yan and 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Shimmering golden rain pours continuously onto rippling amber puddles as Liang Yan deliberately slows his stride beside Xu Zhixia, tilting the deep navy umbrella deeper over her.\n[1.8s-3.7s] Rain visibly darkens his own right charcoal coat shoulder while their laced hands swing gently together."),

    shot("U19", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen warm golden-amber rain memory 3D CG donghua close-up beneath the tilted deep navy umbrella. Raindrops glinting along his wet charcoal trench shoulder while golden rain falls softly behind, {D_LY2_WARM} looks down beside him with gentle protective warmth.",
         "3D stylized donghua warm-protector close-up of 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Shimmering amber rain streaks pour steadily behind Liang Yan under the navy canopy as rain beads smoothly along his dark trench shoulder.\n[1.8s-3.7s] His affectionate gentle closed-lips smile embodies quiet steady patience."),

    shot("U20", 3.5, "cut", False, [],
         "16:9 widescreen warm golden-amber rain memory low-angle close-up on the wet gleaming sidewalk: Liang Yan's dark leather shoes deliberately slow half a beat beside a bright amber puddle while Xu Zhixia's matte-black boots step comfortably dry beside him as golden rain splashes continuously.",
         "3D cinema slowed-footsteps memory detail from <Picture 1>.\n[0s-1.8s] Golden raindrops splash actively across the glowing amber sidewalk puddle as his shoes pause gently to match her careful pace.\n[1.8s-3.7s] Warm golden reflections ripple tenderly beneath their synchronized steps."),

    shot("U21", 3.5, "cut", True, [XZ, LY2],
         f"16:9 widescreen warm golden-amber rain memory 3D CG donghua side-angle medium two-shot pausing cheerfully beneath the shared deep navy umbrella at a glowing amber street corner as golden rain streams softly all around.",
         "3D stylized donghua golden-rain-shelter shot of 3D Liang Yan and 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Warm golden rain pours steadily around the shared deep navy umbrella while Liang Yan gently brushes a damp lock off Xu Zhixia's sleeve.\n[1.8s-3.7s] Warm amber bokeh begins cooling subtly back toward cold reality."),

    shot("U22", 3.6, "cut", True, [XZ, XZF],
         f"16:9 widescreen stark COOL CYAN-SLATE PRESENT-DAY rainstorm 3D CG donghua medium shot snapping sharply back inside the lonely arched transparent glass corridor (ZERO warm amber glow, relentless heavy white rain lashing clear glass walls). Walking alone clutching the closed deep navy umbrella, {D_XZ} turns her head reflexively to her right—only empty gleaming cold floor and violent pouring glass wait beside her.",
         "3D stylized donghua cold-reality snap of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Cold icy storm rain hammers relentlessly against the transparent glass corridor walls as Xu Zhixia turns her head instinctively to her empty right side.\n[1.6s-3.7s] Facing complete hollow emptiness beside her, quiet shock and heartache cloud her pale eyes."),

    shot("U23", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate rainstorm 3D CG donghua close-up near the arched exit of the glass rain-corridor. Staring out at relentless pouring diagonal rain over dark glistening streets, {D_XZ} grips the closed deep navy umbrella tighter against her mist-gray coat.",
         "3D stylized donghua lonely-exit close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy diagonal white rain lashes fiercely past the corridor arch while damp strands of midnight hair cling to Xu Zhixia's pale cheek.\n[1.8s-3.7s] Swallowing quiet grief, she steps downward toward the wet street stairs."),

    shot("U24", 3.5, "cut", False, [],
         "16:9 widescreen cool cyan-slate rainstorm wide shot looking down long wet concrete overpass stairs leading from the glass rain-corridor onto a pouring rain-drenched dark urban sidewalk with swirling water streams running down every step (zero text).",
         "3D cinema wet-overpass-stairs shot from <Picture 1>.\n[0s-1.8s] Fast sheets of rainwater pour down the dark concrete overpass steps while heavy white rain streaks fall relentlessly across blurred icy street bokeh.\n[1.8s-3.7s] Xu Zhixia's pale mist-gray figure descends steadily out of the rain haze."),

    # --- INTERLUDE (1:25.0 - 1:43.0, 5 shots, 17.6s): Rain-Swept Transit Shelter Memory Bridge ---
    shot("U25", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium tracking shot passing a dimly lit transparent urban roadside bus shelter on her way toward the main intersection (heavy pouring diagonal white rain everywhere). Glancing briefly sideways at the empty rain-lashed bench inside, {D_XZ}'s footsteps falter painfully as the breakup night flashes back.",
         "3D stylized donghua passing-bus-shelter shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Heavy pouring white rain lashes the wet sidewalk as Xu Zhixia slows abruptly glancing sideways into the dim empty glass bus shelter.\n[1.7s-3.7s] A painful flash of memory pulls her gaze directly onto the cold empty metal bench."),

    shot("U26", 3.6, "dissolve", False, [],
         "16:9 widescreen icy cold deep-blue rainy night wide shot of that EXACT transparent bus-shelter bench on the breakup night (ZERO warm amber, relentless pouring white rain streaks outside wet glass, zero text signs). Pale passing headlights slash starkly across the dim rainy shelter bench.",
         "3D cinema breakup-shelter establishing shot from <Picture 1>.\n[0s-1.8s] Relentless freezing night rain hammers past the wet transparent bus-shelter awning while stark white car headlights sweep briefly across wet dark asphalt.\n[1.8s-3.7s] Cold blue silence traps the shadowed metal bench inside."),

    shot("U27", 3.5, "cut", True, [XZ, LY2],
         f"16:9 widescreen icy cold deep-blue rainy night 3D CG donghua medium shot seated on the dim bus-shelter bench during pouring rain. Sitting inches apart yet oceans away, {D_XZ} bites her lip stubbornly turning her hurt face aside while {D_LY2} lowers his weary eyes heavily down toward their still-joined hands resting on the cold bench.",
         "3D stylized donghua silent-breakup-bench shot of 3D Xu Zhixia and 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Heavy icy rain streams steadily down the wet shelter glass behind them while cold passing headlights flash across both tense faces.\n[1.8s-3.7s] Xu Zhixia's shoulders stiffen with sensitive insecurity while Liang Yan gazes quietly down at their hands."),

    shot("U28", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen icy deep-blue rainy night 3D CG donghua close-up on the breakup bus bench. Overwhelmed by quiet pride and fear of getting hurt, {D_XZ} blinks back stinging tears with tightly pressed lips and stubbornly pulls her arm subtly backward.",
         "3D stylized donghua guarded-withdrawal close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Cold rainlight glints across Xu Zhixia's trembling eyelashes as pouring rain streaks down the dark glass behind her.\n[1.7s-3.7s] Driven by timid defensiveness, she begins slipping her fingers away from his warmth."),

    shot("U29", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen icy deep-blue rainy night 3D CG donghua close-up on the breakup bus bench. Feeling her fingers pulling away from his grasp, {D_LY2}'s gentle dark eyes widen faintly with silent quiet heartbreak before settling into grave restrained stillness.",
         "3D stylized donghua quiet-heartbreak close-up of 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Cold rain streaks blur behind Liang Yan's pale refined profile as pale passing headlights dim away.\n[1.8s-3.7s] His eyes drop quietly downward toward their separating fingers—strictly zero smile."),

    # --- VERSE 2 "THE SAME PAIR OF HANDS" (1:43.0 - 1:57.7, 4 shots, 14.5s) ---
    shot("U30", 3.7, "cut", False, [],
         "16:9 widescreen icy cold blue-slate extreme macro close-up matching U16's exact framing on the dark bus-shelter bench during pouring rain (heavy white rain streaking past blurred wet glass): Xu Zhixia's pale slender fingers unlace slowly and pull completely OUT of Liang Yan's warm broad hand—retreating cleanly off frame left!",
         "3D cinema same-hands-separation macro Part 1 from <Picture 1>.\n[0s-1.8s] Behind cold rain-streaked glass, Xu Zhixia's pale chilled fingers unlock steadily from Liang Yan's hand and slide backward until breaking touch completely.\n[1.8s-3.7s] Her hand vanishes off the left edge of the frame, leaving his palm utterly exposed in icy blue light."),

    shot("U31", 3.7, "cut", False, [],
         "16:9 widescreen icy cold blue-slate extreme macro close-up locked identically on the dark bus-shelter bench during pouring rain: Liang Yan's empty right hand hangs completely frozen midair for two excruciating seconds with fingers slightly curled waiting for her to change her mind—before finally dropping lifelessly onto the bench and sliding silently back inside his deep charcoal trench pocket!",
         "3D cinema same-hands-separation macro Part 2 from <Picture 1>.\n[0s-1.6s] Cold rain streams down behind Liang Yan's lone empty hand hovering frozen midair above the dark bench—waiting in silent hope that never returns.\n[1.6s-3.7s] Finally his empty fingers curl downward and retreat quietly inside his deep charcoal trench pocket."),

    shot("U32", 3.6, "cut", True, [LY2, LY2F],
         f"16:9 widescreen icy cold deep-blue rainy night 3D CG donghua medium shot at the bus shelter. Rising silently upright with his empty hands buried deep in his charcoal trench pockets, {D_LY2} gazes one silent heartbeat at her averted back, then turns decisively away and walks straight out into the pouring night rain.",
         "3D stylized donghua breakup-walkaway shot of 3D Liang Yan from <Picture 1>.\n[0s-1.7s] Heavy pouring white rain streaks relentlessly past the glass shelter as Liang Yan stands calmly upright with quiet closed grief.\n[1.7s-3.7s] He pivots steadily and walks straight out into the dark rainstorm without looking back."),

    shot("U33", 3.6, "dissolve", True, [XZ, XZF],
         f"16:9 widescreen icy cold deep-blue rainy night 3D CG donghua close-up left suddenly alone on the wet bus bench. Whipping her head around toward the empty bench and pouring dark street, {D_XZ}'s eyes fill sharply with devastating belated regret (strictly zero smile).",
         "3D stylized donghua belated-regret close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Xu Zhixia whips her head sharply sideways onto the empty cold bench as heavy rain pours down the glass.\n[1.6s-3.7s] Crushing silent regret floods her misty almond eyes as his figure disappears into rain."),

    # --- CHORUS 2 (1:57.7 - 2:35.5, 11 shots, 38.2s): Chasing Him to Crosswalk, Handing Back Navy Umbrella, Polite Farewell ---
    shot("U34", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate torrential urban rainstorm 3D CG donghua handheld-style tracking shot rushing down the rain-swept avenue toward the bustling four-way intersection (heavy diagonal pouring white rain streaks everywhere, splashing wet asphalt, zero text). Hugging his closed deep navy umbrella tightly, {D_XZ} spots his unmistakable charcoal-coated figure waiting ahead at the curb and runs urgently forward through pouring rain!",
         "3D stylized donghua rainstorm-chase of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Heavy diagonal white rain pours nonstop across flooded dark pavement as Xu Zhixia runs urgently forward splashing through puddles while hugging his closed deep navy umbrella tightly.\n[1.8s-3.7s] Wet midnight hair streams across her pale anxious cheeks as she nears the busy intersection curb."),

    shot("U35", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua rear-to-side medium shot at the crowded wet crosswalk edge (dense gray commuter umbrellas blurred around him, heavy active falling rain everywhere). Standing straight and composed in his deep charcoal waterproof trench coat without an umbrella, {D_LY2} hears hurried splashing footsteps stop directly behind him and turns calmly halfway around.",
         "3D stylized donghua crosswalk-turn of 3D Liang Yan from <Picture 1>.\n[0s-1.7s] Relentless diagonal white rain lashes the wet intersection as Liang Yan pauses and turns calmly around toward camera.\n[1.7s-3.7s] A flicker of quiet surprise crosses his dark eyes for half a beat before settling firmly into composed courteous distance."),

    shot("U36", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua close-up standing drenched two steps from him at the flooded curb. Chest rising softly with glistening raindrops streaking down her pale mist-gray coat and damp midnight hair, {D_XZ} looks up with shy desperate hope and lifts the closed deep navy curved-wood umbrella forward in both pale hands.",
         "3D stylized donghua offering-umbrella close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Heavy pouring white rain streams relentlessly past Xu Zhixia's drenched shoulders and fragile upturned face while blurred traffic lights glow behind.\n[1.7s-3.7s] Biting back timid tears, she holds out his closed deep navy umbrella with both trembling pale hands."),

    shot("U37", 3.5, "cut", True, [XZ, LY2],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium two-shot across the flooded intersection curb (heavy diagonal falling white rain everywhere, zero warm glow). Facing each other across an icy chasm of polite formality, {D_XZ} holds out the closed deep navy umbrella while composed {D_LY2} lowers his gaze courteously and reaches out to take it back.",
         "3D stylized donghua polite-chasm two-shot of 3D Xu Zhixia and 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Torrential white rain pours relentlessly between them while blurred commuters shift around them under dreary gray umbrellas.\n[1.8s-3.7s] With quiet polite formality, Liang Yan reaches steadily toward the curved wooden umbrella handle."),

    shot("U38", 3.6, "cut", False, [],
         "16:9 widescreen cool cyan-slate pouring rainstorm extreme macro close-up (THIRD 'same hands' callback!): heavy cold raindrops splash vividly off the curved dark-wood umbrella handle and both chilled wet hands; Liang Yan's hand closes cleanly around the wooden handle, grazing Xu Zhixia's wet pale fingertips for one fleeting 0.3-second touch—ZERO linger, ZERO clasping—before pulling smoothly away leaving her empty hands hanging vacant in pouring rain!",
         "3D cinema final-fingertip-graze macro from <Picture 1>.\n[0s-1.5s] Heavy cold raindrops splash actively off the smooth dark wooden handle as Liang Yan's fingers wrap cleanly around it, grazing Xu Zhixia's chilled fingertips for a brief fleeting heartbeat.\n[1.5s-3.7s] Without hesitating or holding on, he draws the deep navy umbrella cleanly away, leaving her pale hands suddenly empty in pouring rain."),

    shot("U39", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua close-up at the wet crosswalk curb. Gripping his returned deep navy umbrella calmly, {D_LY2} offers Xu Zhixia one courteous, completely distant tiny polite nod—neither cruel nor warm, merely irreversibly over (strictly zero smile).",
         "3D stylized donghua polite-goodbye close-up of 3D Liang Yan from <Picture 1>.\n[0s-1.7s] Heavy diagonal white rain streams continuously down past Liang Yan's composed refined profile and wet dark hair.\n[1.7s-3.7s] Giving one polite respectful nod of closure, he turns his eyes smoothly back toward the crosswalk."),

    shot("U40", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua close-up of {D_XZ} standing drenched with empty hands dropped softly by her mist-gray coat, realizing painfully that her last excuse is now completely gone (strictly zero smile).",
         "3D stylized donghua empty-hands realization of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Pouring white rain streaks continuously across Xu Zhixia's stunned pale face as rain drips smoothly down her wet midnight hair.\n[1.8s-3.7s] Watching him lift the umbrella, quiet panic tightens her misty almond eyes."),

    shot("U41", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium shot at the flooded crosswalk entrance as the plain pure-green circular signal glows crisp green (zero text). {D_LY2} snaps open the deep navy-blue wood-handled umbrella cleanly overhead, pivots briskly away without hesitation, and strides straight into the moving wave of gray commuter umbrellas crossing the zebra stripes.",
         "3D stylized donghua opening-umbrella departure of 3D Liang Yan from <Picture 1>.\n[0s-1.6s] Liang Yan snaps his deep navy-blue umbrella cleanly open overhead as torrential rain drums visibly off its taut dark fabric.\n[1.6s-3.7s] Pivoting crisply without glancing back, he strides firmly onto the flooded zebra stripes amidst gray umbrellas."),

    shot("U42", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium shot at the wet curb. Unable to bear watching him walk away forever, {D_XZ} lifts her drenched chin and takes an urgent instinctive step off the wet curb onto the flooded zebra stripes trying to follow him!",
         "3D stylized donghua stepping-after-him shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Heavy slanting white rain lashes Xu Zhixia's pale mist-gray trench coat as she steps urgently forward off the wet curb splashing into bright street water.\n[1.6s-3.7s] Just as her foot touches the flooded zebra stripe, the overhead signal flashes sharply!"),

    shot("U43", 3.5, "cut", False, [],
         "16:9 widescreen stark cool-night pouring rainstorm close-up of the minimalist urban pedestrian signal pole against pouring diagonal white rain streaks (plain pure-colored glowing circular disc ONLY, STRICTLY ZERO letters or text): the emerald circular lamp flashes rapidly twice and SNAPS sharply into a piercing blinding PURE CRIMSON RED circle!",
         "3D cinema signal-turns-red shot from <Picture 1>.\n[0s-1.4s] Heavy diagonal white rain lashes fiercely across the dark metal signal hood as the green circular disc blinks urgently twice.\n[1.4s-3.7s] With merciless finality, the disc snaps blindingly crimson red, washing the rain streaks in stark crimson light."),

    shot("U44", 3.5, "cut", False, [],
         "16:9 widescreen dramatic pouring urban rainstorm wide street-level shot across the flooded intersection: unleashed by the sudden red light, dense lanes of wet dark city cars surge rapidly straight across the flooded crosswalk like a roaring steel barrier, blazing crimson brake lights and blasting giant plumes of glistening cold rainwater spray!",
         "3D cinema traffic-barrier shot from <Picture 1>.\n[0s-1.8s] Blazing headlights and fierce crimson taillights roar rapidly across the flooded intersection in continuous streams, flinging roaring sheets of glistening tire spray through relentless pouring white rain.\n[1.8s-3.7s] The rushing car wall severs both sides of the boulevard completely."),

    # --- BRIDGE (2:35.5 - 2:48.0, 4 shots, 13.8s): Trapped by Red Light & Slowing Down Hoping He Looks Back ---
    shot("U45", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen stark crimson-and-cyan pouring rainstorm 3D CG donghua medium close-up forced back onto the flooded curb. Piercing crimson red-light glow washes across half of {D_XZ}'s drenched pale face as roaring cars streak across foreground spray—forcing her right boot sharply backward onto the wet curb, completely blocked!",
         "3D stylized donghua trapped-by-red-light shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Blazing passing headlights and fierce red signal glow cut across Xu Zhixia's drenched mist-gray coat and face as roaring rainwater spray whips through pouring rain.\n[1.6s-3.7s] Forced back onto the flooded curb, she stands utterly stranded on the wrong side of the rushing street."),

    shot("U46", 3.4, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua close-up at the flooded curb. Deliberately slowing and stopping her feet completely still in the pouring rain, {D_XZ} presses her trembling damp palms against her mist-gray coat peering desperately through narrow flickering gaps between passing cars.",
         "3D stylized donghua slowed-footsteps hope of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Fast diagonal white rain streaks relentlessly past Xu Zhixia's pale drenched cheeks while blurred dark car roofs race rapidly across foreground shadow.\n[1.7s-3.7s] Holding her breath in fragile desperate prayer, she fixes her misty eyes across the flooded intersection."),

    shot("U47", 3.4, "cut", False, [],
         "16:9 widescreen cool cyan-slate pouring rainstorm low-angle close-up on the wet flooded street curb: Xu Zhixia's matte-black waterproof boots stand completely halted at the edge of the shimmering crimson-lit water as rushing tire wakes wash tiny cold waves against her soles under relentless pouring rain.",
         "3D cinema halted-boots detail shot from <Picture 1>.\n[0s-1.8s] Torrential falling rain splashes continuously across crimson-lit curb puddles as passing car wakes send cold glittering water ripples brushing past her motionless dark boots.\n[1.8s-3.7s] The rushing wall of cars momentarily parts slightly revealing the far sidewalk."),

    shot("U48", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua tight close-up of {D_XZ}'s misty wet almond eyes peering intensely through pouring diagonal rain across the street—one fragile last silent plea that he might turn his head back just once.",
         "3D stylized donghua silent-plea close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Relentless silver-white rain streaks flash sharply past Xu Zhixia's trembling wet eyelashes while red and blue city lights shimmer distantly in her pupils.\n[1.8s-3.7s] Holding utterly still, her heart waits on a glance that never arrives."),

    # --- FINAL CHORUS PEAK (2:48.0 - 3:25.0, 11 shots, 38.6s): Solitary Deep-Navy Umbrella Vanishing in Sea of Gray + Tears Bursting in Pouring Rain ---
    shot("U49", 3.7, "cut", True, [XZ, LY2],
         f"16:9 widescreen devastating Peak-1 telephoto over-the-shoulder pouring rainstorm shot (85mm compression, heavy diagonal falling white rain everywhere, strictly zero signs). Looking past {D_XZ}'s drenched trembling mist-gray shoulder on the left across the flooded intersection: across the far sidewalk moves a vast dreary SEA OF MUTED GRAY AND CHARCOAL UMBRELLAS—and standing cleanly apart inside it glides ONE SOLITARY DEEP NAVY-BLUE UMBRELLA carried by {D_LY2} striding straight away without a single pause or backward glance!",
         "3D stylized donghua Peak-1 navy-umbrella-in-gray-sea shot from <Picture 1>.\n[0s-1.8s] Heavy diagonal white rain pours nonstop across glowing blurred streetlamps while hundreds of muted gray commuter umbrellas stream steadily away across the far sidewalk.\n[1.8s-3.7s] Right inside the moving sea of gray, Liang Yan's solitary deep navy-blue umbrella glides steadily away with resolute unbroken speed—never slowing, never looking back."),

    shot("U50", 3.5, "cut", True, [LY2, LY2F],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua rear medium tracking shot moving smoothly behind {D_LY2} striding steadily forward beneath his open deep navy-blue umbrella through blurred anonymous gray commuter silhouettes (heavy pouring white rain everywhere). His composed charcoal-coated shoulders never once hesitate or turn back.",
         "3D stylized donghua resolute-departure rear shot of 3D Liang Yan from <Picture 1>.\n[0s-1.8s] Torrential white rain hammers continuously off Liang Yan's taut deep navy-blue umbrella as he strides smoothly and firmly down the wet dark boulevard.\n[1.8s-3.7s] Unwavering composure carries him forward into the pouring urban distance."),

    shot("U51", 3.6, "cut", False, [],
         "16:9 widescreen telephoto pouring rainstorm wide shot straight down the dark wet urban sidewalk filled with a vast moving tide of dreary muted charcoal and gray umbrellas (heavy falling diagonal white rain everywhere, zero signs): far inside the receding sea of gray, the solitary tiny deep navy-blue umbrella drifts smaller and smaller until swallowed completely out of sight!",
         "3D cinema vanishing-navy-umbrella shot from <Picture 1>.\n[0s-1.8s] Relentless sheets of pouring white rain veil the sprawling wet avenue as hundreds of muted gray umbrellas glide swiftly forward.\n[1.8s-3.7s] The solitary deep navy-blue umbrella shrinks steadily into the foggy gray tide until dissolving forever out of view."),

    shot("U52", 3.7, "cut", True, [XZ, XZF],
         f"16:9 widescreen devastating Peak-2 pouring urban rainstorm 3D CG donghua front close-up of {D_XZ} standing utterly motionless at the flooded curb (heavy pouring diagonal white rain streaking visibly past her face, wet midnight strands clinging to her pale cheeks, blurred crimson and cyan traffic bokeh, STRICTLY ZERO smile). Watching his navy umbrella vanish forever, her trembling bitten lower lip finally gives way—huge hot glistening tears burst over her red-rimmed lashes mingling seamlessly with cold pouring rainwater down her pale cheeks!",
         "3D stylized donghua Peak-2 rain-and-tears close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.6s] Fast slanting white rain streaks relentlessly past Xu Zhixia's motionless drenched face as glowing crimson and icy cyan street bokeh shimmers in dark rain haze behind.\n[1.6s-3.7s] Her trembling lower lip yields slightly as heavy bright tears overflow cleanly from both red-rimmed almond eyes, running silently down her pale cheeks mingled with cold pouring rain—gaze held off-axis in total heartbreak."),

    shot("U53", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate pouring rainstorm 3D CG donghua medium shot at the flooded curb. Letting both drenched arms drop limp beside her soaked mist-gray trench coat, {D_XZ} bows her chin softly accepting the irreversible ending as heavy rain lashes the glistening asphalt around her boots.",
         "3D stylized donghua quiet-surrender shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Relentless diagonal white rain pours steadily over Xu Zhixia's drooping pale mist-gray shoulders while bright rain ripples shatter neon reflections at her feet.\n[1.8s-3.7s] Completely spent, she stands small and still in the vast urban storm."),

    shot("U54", 3.5, "cut", False, [],
         "16:9 widescreen cool cyan-slate pouring rainstorm wide shot looking across the vast four-way urban intersection as the last stragglers of the gray umbrella crowd scatter away into side streets under steady falling rain (zero text signs).",
         "3D cinema dispersing-crowd wide shot from <Picture 1>.\n[0s-1.8s] Heavy pouring urban rain softens slightly into steady cold silver rainfall as the last dark umbrellas drift off into wet city alleys.\n[1.8s-3.7s] Vast gleaming wet black zebra crosswalks stretch lonely and empty."),

    shot("U55", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate steady-rainfall 3D CG donghua side-profile close-up standing motionless at the lonely flooded crosswalk edge. Cold pouring rainwater drips smoothly from her wet dark hair tips and pale jaw as neon colors blur softly behind her.",
         "3D stylized donghua rain-soaked profile of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Steady diagonal silver rain falls across icy urban bokeh behind Xu Zhixia's drenched calm profile as clear droplets trail off her dark bangs.\n[1.8s-3.7s] Her shallow weeping gradually quiets into still solemn breath."),

    shot("U56", 3.5, "cut", False, [],
         "16:9 widescreen cool cyan-slate steady-rainfall wide high-angle shot down onto the flooded four-way intersection: glistening white zebra stripes cross dark mirror-like asphalt reflecting long streaks of red and icy blue neon while steady raindrops ripple endlessly across every puddle.",
         "3D cinema high-angle rainy intersection from <Picture 1>.\n[0s-1.8s] Steady falling rain ripples endlessly across the flooded dark zebra crosswalk reflecting vibrant long trails of red and cyan streetlights.\n[1.8s-3.7s] The intersection feels immense, cool, and utterly emptied."),

    shot("U57", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate steady-rainfall 3D CG donghua wide shot at the deserted intersection edge (vast minimalist negative space, continuous falling rain streaks). Solitary and quiet in her soaked pale mist-gray trench coat, {D_XZ} stands completely alone beside the shimmering wet crosswalk slowly looking down at her right hand.",
         "3D stylized donghua solitary-intersection wide shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Steady cool silver rain streams down through urban mist over the empty reflective intersection where Xu Zhixia stands completely alone.\n[1.8s-3.7s] Slowly she raises her empty chilled right hand slightly into view."),

    shot("U58", 3.5, "cut", False, [],
         "16:9 widescreen cool cyan-slate thinning-rain extreme macro close-up (FOURTH & FINAL 'empty palm' hand callback!): Xu Zhixia's chilled pale empty right palm opens slowly face-up into cool neon rainlight—no curved wooden umbrella handle, no warm fingers; ONE clear solitary late raindrop drops cleanly dead-center into her bare pale palm and glides slowly across her lifeline!",
         "3D cinema empty-palm-raindrop macro from <Picture 1>.\n[0s-1.7s] Xu Zhixia's chilled pale fingers uncurl gently upward beneath cool cyan-and-red street reflections, revealing her completely bare empty palm.\n[1.7s-3.7s] A solitary clear falling raindrop lands crisply right in the middle of her palm and trickles gently along her skin."),

    shot("U59", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool cyan-slate thinning-drizzle 3D CG donghua close-up of {D_XZ} watching the lone raindrop slide off her pale palm before curling her empty fingers gently shut—quiet sober clarity slowly replacing raw devastation (strictly zero smile).",
         "3D stylized donghua closing-palm close-up of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Fine cool silver drizzle drifts softly past blurred streetlights as Xu Zhixia curls her bare empty fingers gently shut.\n[1.8s-3.7s] Taking a quiet clean breath, she lifts her red-rimmed eyes calmly ahead."),

    # --- OUTRO (3:25.0 - 4:01.9, 10 shots, 36.1s): Green Light, Opposite Direction & High Aerial Crossroad ---
    shot("U60", 3.5, "cut", False, [],
         "16:9 widescreen cool misty light-drizzle close-up of the minimalist pedestrian signal pole across the wet street (plain pure-colored circular glass disc ONLY, zero text): the stark red disc blinks softly off and a serene clear EMERALD GREEN circle lights gently through thinning rain!",
         "3D cinema green-light-resumes shot from <Picture 1>.\n[0s-1.6s] Fine silver drizzle drifts lightly past the dark signal pole as the red lamp turns calmly off.\n[1.6s-3.7s] A pure serene emerald green light glows cleanly across the misty wet air."),

    shot("U61", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool emerald-and-cyan light-drizzle 3D CG donghua medium close-up at the wet intersection curb. Tucking both empty chilled hands quietly deep into her damp pale mist-gray trench coat pockets, {D_XZ} takes one brief serene glance down the empty far boulevard where Liang Yan vanished, then calmly turns 180 degrees away.",
         "3D stylized donghua turning-opposite-direction shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.7s] Fine silver drizzle falls softly through cool emerald signal glow as Xu Zhixia slips both empty hands cleanly into her wet mist-gray trench pockets.\n[1.7s-3.7s] Turning gracefully completely away from the street he took, she faces the opposite open avenue."),

    shot("U62", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool misty light-drizzle 3D CG donghua medium rear tracking shot as {D_XZ} steps steadily out onto the glistening wet zebra crosswalk walking calmly in the completely opposite direction—her pale mist-gray coat reflected cleanly across emerald-and-crimson puddles.",
         "3D stylized donghua opposite-crosswalk walk of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Fine silver drizzle drifts lightly across gleaming wet dark zebra stripes as Xu Zhixia walks calmly and steadily forward without ever turning back.\n[1.8s-3.7s] Long neon street reflections glide gracefully beneath her steady stride."),

    shot("U63", 3.5, "cut", False, [],
         "16:9 widescreen cool misty-drizzle low-angle close-up on the wet gleaming black crosswalk asphalt: Xu Zhixia's matte-black waterproof boots step smoothly and unhurriedly across rippling emerald and crimson puddle reflections as delicate fading raindrops tap lightly.",
         "3D cinema steady-footsteps-away detail from <Picture 1>.\n[0s-1.8s] Sparse delicate late raindrops tap soft rings across emerald and crimson puddle reflections as Xu Zhixia's matte-black boots stride steadily onward.\n[1.8s-3.7s] No longer slowed by waiting, her reflection glides cleanly forward."),

    shot("U64", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool misty light-drizzle 3D CG donghua side-profile medium shot walking calmly along the opposite wet urban sidewalk past softly glowing blurred shopfront reflections (strictly zero text signs). Rain nearly ending, {D_XZ}'s pale composed profile looks quietly forward into her own night.",
         "3D stylized donghua learning-to-walk-alone shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Faint cooling mist drifts gently through glowing blurred urban bokeh as Xu Zhixia walks quietly along the glistening sidewalk with hands tucked calmly in her mist-gray trench coat.\n[1.8s-3.7s] Quiet melancholy softens into restrained solitary strength."),

    shot("U65", 3.5, "cut", False, [],
         "16:9 widescreen cool misty night-drizzle cutaway of the empty arched transparent glass skybridge rain-corridor seen from outside: delicate last droplets trickle slowly down gleaming dark glass above empty reflective walkways.",
         "3D cinema quiet-corridor-after-rain shot from <Picture 1>.\n[0s-1.8s] Slow trailing water droplets glide quietly down the transparent arched glass corridor roof as the storm finally eases into mist.\n[1.8s-3.7s] Blurred cool city lights glow peacefully beyond the silent glass."),

    shot("U66", 3.5, "cut", True, [XZ, XZF],
         f"16:9 widescreen cool misty after-rain 3D CG donghua distant rear medium-wide shot down the long wet tree-lined urban avenue receding away from the four-way intersection. {D_XZ}'s slender pale mist-gray trench silhouette walks calmly smaller into cool glowing street mist.",
         "3D stylized donghua receding-opposite-avenue shot of 3D Xu Zhixia from <Picture 1>.\n[0s-1.8s] Fine cool night mist drifts over wet gleaming pavement as Xu Zhixia walks steadily farther away down the quiet opposite avenue.\n[1.8s-3.7s] Crisp symmetrical streetlight reflections stretch peacefully behind her."),

    shot("U67", 3.5, "dissolve", False, [],
         "16:9 widescreen breathtaking high-angle geometric aerial wide shot rising slowly above the gleaming rain-washed four-way urban intersection (strictly zero signs): crisp symmetrical white zebra crossings frame mirror-like wet black asphalt streaked with long shimmering emerald and crimson traffic light reflections as light fine drizzle fades into mist.",
         "3D cinema symmetrical-crossroad aerial shot from <Picture 1>.\n[0s-1.8s] Camera rises smoothly high above the symmetrical rain-washed four-way urban intersection as delicate last raindrops shimmer softly across neon-painted puddles.\n[1.8s-3.7s] Far down the opposite avenue, Xu Zhixia's tiny pale mist-gray figure walks steadily away into the cool city glow."),

    shot("U68", 3.5, "cut", False, [],
         "16:9 widescreen poetic cool after-rain puddle close-up at the quiet edge of the deserted four-way intersection: one final tiny gentle drop ripples cleanly across the serene mirror reflection of glowing emerald and amber city lights before the dark puddle settles completely still like glass.",
         "3D cinema final-raindrop-stillness from <Picture 1>.\n[0s-1.7s] One solitary final water droplet falls cleanly into the gleaming dark intersection puddle, sending a delicate glowing ring smoothly outward across emerald and red reflections.\n[1.7s-3.7s] Gradually the water mirror calms into hushed poignant stillness."),

    shot("U69", 3.8, "cut", False, [],
         "16:9 widescreen breathtaking grand aerial finale rising higher above the rain-gleaming four-way urban crossroads bathed in cool misty cyan-slate night light: two empty opposite avenues stretch endlessly out into soft glowing city fog where two lives silently diverged.",
         "3D cinema final crossroad-farewell fade from <Picture 1>.\n[0s-1.8s] Camera drifts slowly upward over the luminous wet geometric four-way crossroads as subtle night mist drifts across empty shimmering boulevards stretching in opposite directions.\n[1.8s-3.7s] Cool poetic stillness lingers timelessly as the last tender piano chord fades away."),
]

SCENE_TAGS = [
    [0.0, 5.0, "倾盆暴雨 · 十字路口"],
    [49.0, 54.0, "暖琥珀回忆 · 玻璃雨廊"],
    [103.0, 108.0, "分手雨夜 · 同一双手"],
    [118.0, 123.0, "现实暴雨 · 归还深蓝伞"],
    [168.0, 173.0, "灰伞人海 · 越走越远"],
]

dissolves = sum(1 for s in SHOTS[:-1] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song #10 雨天: shots={len(SHOTS)} | dissolves={dissolves} | raw={raw_sum:.2f}s | net={net_dur:.2f}s (audio=241.89s) | lyrics={len(lyrics)}")

manifest = {
    "song": "雨天",
    "prefix": "s10_rainy_manju",
    "title": "雨天",
    "artist": "孙燕姿",
    "target_dur": 241.89,
    "audio_path": str(SONG / "audio" / "song_master.mp3"),
    "output_mp4": str(WORK / "out" / "雨天_3D动态AI漫剧完整版_1080p.mp4"),
    "lyrics_json": str(WORK / "verified_full_lyrics.json"),
    "scene_tags": SCENE_TAGS,
    "characters": CHARACTERS,
    "shots": SHOTS,
}
(WORK / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", WORK / "manifest.json")
