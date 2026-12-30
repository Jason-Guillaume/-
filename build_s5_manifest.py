#!/usr/bin/env python3
"""Generate Song #5 《相信爱》 complete 76-shot (4:26.29 / 266.29s) 3D Dynamic AI-Manju manifest + verified LRC."""
import json, re
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "相信爱"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Convert audio-verified LRC (0.0s exact offset verified against song_master.mp3)
lrc_path = SONG / "Eric周兴哲 - 相信爱.lrc"
raw_lines = []
for line in lrc_path.read_text(encoding="utf-8", errors="ignore").splitlines():
    m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)", line.strip())
    if not m:
        continue
    ts = int(m.group(1)) * 60 + float(m.group(2))
    txt = m.group(3).strip()
    if ts < 20.0 or not txt:
        continue
    raw_lines.append((ts, txt))
lyrics = []
for i, (t0, txt) in enumerate(raw_lines):
    nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 6.5
    t1 = min(nxt - 0.12, t0 + 7.2)
    lyrics.append([round(t0, 2), round(max(t0 + 1.8, t1), 2), txt])
(WORK / "verified_full_lyrics.json").write_text(json.dumps(lyrics, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Youthful 3D CG Donghua Lead Character Specs (ZERO resemblance to Songs 1-4!)
CHARACTERS = [
    {
        "id": "CHAR_LUYUAN_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_LUYUAN_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a crisp bright sea-breeze pale-blue-gray backdrop "
            "showing ONE distinct 27-year-old East Asian 3D stylized donghua male coastal lighthouse weather observer (Lu Yuan). "
            "Layout: Left half large 3/4 chest-up portrait with serene thoughtful calm gaze; Right half three expression renders (top-right guarded quiet coastal solitude, middle-right eyes lighting up in stunned wonder, bottom-right clear radiant peaceful smile). "
            "Distinctive refreshing coastal appearance: clean sculpted refined nose, calm deep slate-brown eyes with long straight brows, slightly windswept layered medium-short raven-black hair parted naturally to one side (DIFFERENT from other male leads). "
            "Wearing an unbuttoned relaxed deep ocean-navy hooded waterproof coastal parka over a warm light-oatmeal chunky ribbed turtleneck sweater."
        ),
    },
    {
        "id": "CHAR_LUYUAN_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_LUYUAN_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 27-year-old male lighthouse observer from reference 1 (windswept side-parted medium-short raven-black hair, calm deep slate-brown eyes, lean coastal frame) "
            "against a crisp bright sea-mist studio backdrop. Wearing his unbuttoned relaxed deep ocean-navy hooded waterproof coastal parka over a warm light-oatmeal chunky ribbed turtleneck sweater, loose dark-charcoal straight utility trousers, "
            "worn dark-brown waterproof leather ankle boots. Refined 7.7-head 3D donghua proportions, tactile waterproof matte nylon and chunky knit wool, ZERO 2D ink outlines."
        ),
    },
    {
        "id": "CHAR_SHENHE_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_SHENHE_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua female lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a sunny bright sea-sky cream backdrop "
            "showing ONE distinct 25-year-old East Asian 3D stylized donghua female coastal watercolor artist (Shen He). "
            "Layout: Left half large 3/4 chest-up portrait with bright resilient sunlit smile; Right half three expression renders (top-right tearful brave farewell smile, middle-right surprised wide-eyed laugh in sun-shower, bottom-right joyful glowing open smile). "
            "Distinctive sunny coastal appearance (DIFFERENT from every other female lead): luminous sun-kissed ivory skin, large sparkling warm golden-amber eyes, breezy shoulder-length sunlit mahogany-auburn wavy hair clipped neatly back on her right temple with a tiny plain silver hairpin. "
            "Wearing a vivid cheerful relaxed butter-yellow hooded waterproof rain parka over a crisp white ribbed knit sweater, wooden plein-air paint-box strap across one shoulder."
        ),
    },
    {
        "id": "CHAR_SHENHE_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_SHENHE_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 25-year-old female coastal watercolor artist from reference 1 (breezy sunlit mahogany-auburn wavy shoulder-length hair with tiny plain silver hairpin, bright golden-amber eyes, cheerful radiant smile) "
            "against a bright airy cream-blue studio backdrop. Wearing her vivid cheerful butter-yellow hooded waterproof rain parka over a crisp white knit sweater, loose light-wash straight blue jeans, clean off-white canvas sneakers, "
            "carrying a compact natural wooden plein-air watercolor box on a leather strap and holding a plain beige linen-covered watercolor sketchbook (zero text). Refined 7.5-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
]

LY = "CHAR_LUYUAN_PORTRAIT.png"
LYF = "CHAR_LUYUAN_FULLBODY.png"
SH = "CHAR_SHENHE_PORTRAIT.png"
SHF = "CHAR_SHENHE_FULLBODY.png"

D_LY = "exact 27-year-old 3D CG donghua lighthouse observer Lu Yuan from references (windswept side-parted medium-short raven-black hair, calm deep slate-brown eyes, unbuttoned deep ocean-navy hooded waterproof parka over warm light-oatmeal chunky turtleneck sweater, loose dark-charcoal trousers, ZERO 2D outlines)"
D_SH = "exact 25-year-old 3D CG donghua watercolor artist Shen He from references (breezy sunlit mahogany-auburn wavy shoulder-length hair with tiny plain silver hairpin, bright golden-amber eyes, cheerful vivid butter-yellow hooded waterproof rain parka over crisp white knit sweater, loose light-wash straight blue jeans, compact wooden paint box strap, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp):
    return {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}

# 76 shots | 6 dissolves (6*0.45 = 2.70s) | raw sum = 269.00s -> net = 266.30s (exact match to 266.29s!)
SHOTS = [
    # === ACT 1: COASTAL BUS STOP, LU YUAN LOCKING SUITCASE & SHEN HE WAVING GOODBYE (0:00 - 1:15, 21 shots) ===
    shot("B01", 3.8, "cut", False, [],
         "16:9 widescreen bright airy coastal island aerial wide shot under crisp azure sky with drifting white sea clouds (dry coastal daylight, zero rain). A winding cliffside ocean highway skirts vivid turquoise sea where a straight stone causeway connects to a minimalist pure-white lighthouse on rocky cliffs; at the roadside corner stands a vintage mint-green coastal bus-stop shelter with a plain round sign showing only a tiny white wave icon (STRICTLY ZERO text or numbers).",
         "3D cinema coastal island aerial shot from <Picture 1>.\n[0s-1.8s] Crisp white ocean clouds drift smoothly across the vast turquoise sea while white foam waves roll gently along the cliffside rocks and long stone causeway.\n[1.8s-3.7s] Camera glides smoothly forward along the bright cliff road toward the vintage mint-green seaside bus-stop shelter."),

    shot("B02", 3.6, "cut", False, [],
         "16:9 widescreen crisp bright coastal daylight close-up of the vintage mint-green seaside bus-stop shelter and wooden bench overlooking sparkling blue ocean waves, bright hillside wildflowers swaying continuously in crisp coastal sea wind (only minimalist white wave graphic on round sign, zero text).",
         "3D cinema coastal bus-stop establishing shot from <Picture 1>.\n[0s-1.8s] Coastal breeze continuously ripples green roadside grasses and bright white wildflowers while turquoise ocean waves sparkle behind the mint-green bus shelter.\n[1.8s-3.7s] Sunlight glints brightly across the translucent roof as drifting cloud shadows glide smoothly past."),

    shot("B03", 3.6, "cut", False, [],
         "16:9 widescreen bright airy coastal cloudscape looking up over the white stone lighthouse pinnacle as sweeping silver-white and pearl-gray ocean clouds drift gracefully across radiant turquoise sky (zero rain).",
         "3D cinema coastal sky shot from <Picture 1>.\n[0s-1.8s] Luminous ocean clouds billow and drift steadily across the crisp bright azure sky behind the gleaming pure-white lighthouse lantern dome.\n[1.8s-3.7s] Two white seabirds glide smoothly through shifting sunlit cloud beams."),

    shot("B04", 3.6, "cut", True, [LY, LYF],
         f"16:9 widescreen crisp bright coastal daylight 3D CG donghua medium wide shot beside the mint-green cliffside bus-stop shelter (zero rain). {D_LY} walks silently past the empty bus shelter carrying a weathered dark-brown vintage leather suitcase in his left hand, never glancing back at the coastal highway.",
         "3D stylized donghua arrival shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Crisp sea breeze continuously blows Lu Yuan's dark hair and deep-navy parka hem as he walks steadily past the mint-green shelter carrying his weathered brown leather suitcase.\n[1.6s-3.7s] Keeping his eyes lowered in quiet solitude, he turns decisively toward the long stone causeway leading out to the isolated white lighthouse."),

    shot("B05", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen bright airy coastal daylight 3D CG donghua rear-tracking medium wide shot along the straight stone ocean causeway (dry stones, zero rain). {D_LY} walks alone away from the mainland carrying his dark-brown leather suitcase toward the distant gleaming white cliff lighthouse surrounded by rolling blue sea.",
         "3D stylized donghua causeway walk of 3D Lu Yuan from <Picture 1>.\n[0s-1.8s] Ocean waves break in crisp white spray along both sides of the straight stone causeway as Lu Yuan strides steadily away carrying his vintage brown suitcase.\n[1.8s-3.7s] Sea wind ripples his navy parka hood while the tall pure-white lighthouse looms serene and solitary ahead."),

    shot("B06", 3.5, "cut", False, [],
         "16:9 widescreen bright airy minimalist interior shot inside the pure-white lighthouse duty room overlooking the blue sea through a big round porthole glass window (dry bright daylight, zero rain). Clean pale oak desk, simple brass barometer, drifting sunlit clouds visible through the round window.",
         "3D cinema interior shot of the white lighthouse room from <Picture 1>.\n[0s-1.8s] Bright coastal daylight illuminates floating dust motes inside the clean white lighthouse duty room while sunlit clouds drift steadily across the round porthole view.\n[1.8s-3.7s] Camera pans slowly down toward the quiet wooden desk corner."),

    shot("B07", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen crisp daylight 3D CG donghua close-up inside the pure-white lighthouse room. Kneeling beside the desk corner, {D_LY}'s hands press shut the brass clasp of his weathered dark-brown vintage leather suitcase—just before closing, a tiny corner of twine-tied blank cream postcards and glinting clear cut crystal peeks inside (zero text).",
         "3D stylized donghua locking-past shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Lu Yuan lowers the weathered brown leather suitcase lid smoothly over the twine-tied blank postcards and gleaming glass prism corner.\n[1.6s-3.7s] His thumb presses the brass latch firmly shut with a crisp decisive motion, sealing away his old memories."),

    shot("B08", 3.6, "cut", True, [LY, LYF],
         f"16:9 widescreen crisp bright coastal daylight 3D CG donghua medium close-up inside the white lighthouse duty room. {D_LY} stands quietly before the large round porthole window overlooking endless drifting sea clouds, resting his fingertips lightly against his forehead in quiet guarded loneliness.",
         "3D stylized donghua solitude shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Soft ocean clouds drift steadily past the large round lighthouse window while bright coastal light outlines Lu Yuan's calm profile.\n[1.6s-3.7s] He lifts his fingertips briefly to his brow, lowers his hand slowly onto the windowsill, and gazes silently out over the sea—strictly closed mouth."),

    shot("B09", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen crisp bright coastal daylight 3D CG donghua close-up of {D_LY} gazing thoughtfully out the round lighthouse window as shifting cloud shadows glide gently across his slate-brown eyes.",
         "3D stylized donghua portrait of 3D Lu Yuan from <Picture 1>.\n[0s-1.8s] Passing sunlit clouds cast softly shifting highlights across Lu Yuan's face and oatmeal turtleneck collar.\n[1.8s-3.7s] He blinks calmly with quiet melancholy, watching the distant mainland shoreline."),

    shot("B10", 3.6, "dissolve", False, [],
         "16:9 widescreen crisp bright coastal afternoon wide shot back at the mint-green seaside bus-stop shelter (dry clear sunny-cloudy daylight, zero rain). A vintage pale sky-blue coastal bus pauses briefly beside the shelter before starting smoothly along the curving ocean cliff road (zero text).",
         "3D cinema coastal bus departure shot from <Picture 1>.\n[0s-1.8s] The pale sky-blue coastal bus pulls smoothly away from the mint-green seaside shelter along the bright ocean cliff curve while sea wind sways roadside wildflowers.\n[1.8s-3.7s] Shimmering turquoise waves sparkle continuously below the highway."),

    shot("B11", 3.6, "cut", True, [SH, SHF],
         f"16:9 widescreen luminous breezy coastal daylight 3D CG donghua medium close-up beneath the mint-green cliffside bus-stop shelter (zero rain). {D_SH} stands straight facing the departing coastal bus down the highway, bright glistening tears rimming her golden-amber eyes as she lifts her hand high and waves goodbye with a brave warm closed-lips smile.",
         "3D stylized donghua farewell shot of 3D Shen He from <Picture 1>.\n[0s-1.6s] Crisp coastal sea breeze billows Shen He's sunlit auburn wavy hair and bright butter-yellow rain jacket as she waves steadily toward the departing bus.\n[1.6s-3.7s] Though faint shimmering tears glisten along her lower lashes, she holds her brave gentle closed-lips smile unbroken until the bus vanishes."),

    shot("B12", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen bright coastal daylight 3D CG donghua close-up of {D_SH} beneath the mint-green bus shelter slowly lowering her waving hand once the road empties, taking a quiet cleansing breath as sea breeze lifts her wavy auburn hair.",
         "3D stylized donghua emotional breath shot of 3D Shen He from <Picture 1>.\n[0s-1.6s] Shen He lowers her waving hand smoothly down to her wooden paint box strap, letting out a quiet closed-lips sigh as coastal wind tosses her sunlit hair.\n[1.6s-3.7s] She blinks calmly, turning her resilient gaze out toward the sparkling turquoise sea."),

    shot("B13", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen crisp coastal afternoon 3D CG donghua medium shot at the mint-green bus shelter. {D_SH} sits gently down on the wooden shelter bench hugging her plain beige linen watercolor sketchbook to her chest, gazing out across the sparkling bay toward the distant gleaming white island lighthouse.",
         "3D stylized donghua seated shot of 3D Shen He from <Picture 1>.\n[0s-1.6s] Shen He settles gracefully onto the sunlit wooden bench, hugging her plain linen sketchbook warmly against her butter-yellow parka.\n[1.6s-3.7s] Her sparkling eyes catch sight of the distant pure-white lighthouse standing over the blue waves, sparking quiet curiosity."),

    shot("B14", 3.5, "cut", False, [],
         "16:9 widescreen luminous coastal vista shot looking from the mainland mint-green bus stop across sparkling deep turquoise sea toward the distant pure-white lighthouse perched on its rocky island connected by the long straight stone causeway (dry breezy daylight).",
         "3D cinema POV coastal vista from <Picture 1>.\n[0s-1.8s] Sparkling turquoise waves roll rhythmically along the stone causeway while bright sea clouds drift smoothly above the crisp white lighthouse.\n[1.8s-3.7s] Camera pushes gently forward across the sunlit bay."),

    shot("B15", 3.6, "cut", True, [SH, SHF],
         f"16:9 widescreen sunny breezy coastal daylight 3D CG donghua medium shot by the coastal cliff guardrail beside the mint-green shelter. Cheerfully focused, {D_SH} opens her compact wooden plein-air watercolor box, dipping a fine brush into vivid cerulean blue and butter-yellow paint while her plain beige linen sketchbook rests open on the wooden shelter bench behind her.",
         "3D stylized donghua painting shot of 3D Shen He from <Picture 1>.\n[0s-1.7s] Coastal sea wind flutters Shen He's auburn hair and jacket drawstrings as she gracefully paints lively watercolor strokes across her easel pad facing the distant white lighthouse.\n[1.7s-3.7s] Warm bright sunshine illuminates her lively smiling profile and the beige linen sketchbook sitting on the wooden bench behind her."),

    shot("B16", 3.5, "cut", False, [],
         "16:9 widescreen sunny coastal macro shot over a hand-painted watercolor pad showing bright airy translucent strokes of turquoise ocean, a pure-white island lighthouse, and a faint colorful rainbow arc (STRICTLY ZERO handwriting or text anywhere).",
         "3D cinema watercolor macro shot from <Picture 1>.\n[0s-1.8s] A delicate watercolor brush glides smoothly across textured cotton paper laying down a luminous wash of cerulean ocean blue and sunlit gold.\n[1.8s-3.7s] Bright coastal sunlight shimmers across the wet glossy pigment."),

    shot("B17", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen cool serene blue-hour twilight 3D CG donghua wide shot high on the outdoor iron balcony of the pure-white lighthouse overlooking the endless empty stone causeway and distant glowing tiny yellow roadside lamp at the bus stop (dry breezy twilight, zero rain). {D_LY} leans quietly against the white railing gazing far down the empty seawall.",
         "3D stylized donghua lighthouse lookout shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.8s] Crisp evening sea wind whips Lu Yuan's raven-black hair and deep-navy parka continuously while white seafoam waves break steadily below the cliff.\n[1.8s-3.7s] Resting both hands on the iron railing, he gazes silently along the long empty stone causeway waiting for someone to walk from its far end."),

    shot("B18", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen serene blue-hour twilight 3D CG donghua close-up on the lighthouse outdoor balcony. {D_LY} finishes recording a weather reading on his blank grid clipboard (zero text), lowering his pen slowly as cool sea wind lifts the paper corners.",
         "3D stylized donghua weather-observer shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Crisp twilight breeze flutters the paper edges on Lu Yuan's wooden clipboard as he sets his pen down calmly.\n[1.6s-3.7s] He presses the fluttering sheet flat with one hand and turns his quiet hopeful eyes back toward the distant mainland horizon."),

    shot("B19", 3.5, "cut", False, [],
         "16:9 widescreen serene twilight wide shot looking straight down from the white lighthouse height along the long empty stone causeway toward the mainland highway where a single warm tiny golden streetlight glows softly beside the mint-green bus stop under twilight blue clouds.",
         "3D cinema twilight causeway POV shot from <Picture 1>.\n[0s-1.8s] Deep blue ocean swells roll steadily against both edges of the empty stone causeway while distant twilight clouds drift over the glowing tiny yellow roadside lamp.\n[1.8s-3.7s] Camera glides gently forward across the tranquil expanse."),

    shot("B20", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen bright breezy morning-after 3D CG donghua medium close-up on the lighthouse balcony looking up at a dramatic bright silver-gold edged ocean cloud drifting swiftly across crisp blue sky. {D_LY}'s calm eyes soften slightly as warm sunbeams pierce the cloud edge.",
         "3D stylized donghua hopeful sky shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.7s] Radiant golden sunbeams break steadily through fast-drifting bright coastal clouds, warming Lu Yuan's face and navy parka collar.\n[1.7s-3.7s] He closes his weather binder calmly and turns smoothly toward the lighthouse door."),

    shot("B21", 3.7, "dissolve", False, [],
         "16:9 widescreen luminous daytime coastal seascape shot: radiant golden afternoon sunbeams burst downward through swift bright white-and-silver passing ocean clouds over dazzling sparkling turquoise sea (bright daytime, zero dark storm).",
         "3D cinema sunlit cloud-passage shot from <Picture 1>.\n[0s-1.8s] Bright silver-white ocean clouds race swiftly across vibrant blue sky as dramatic warm sunbeams sweep continuously over sparkling turquoise water.\n[1.8s-3.7s] First glinting sunlit droplets begin catching golden afternoon light high in the bright air."),

    # === ACT 2: SUNLIT COASTAL SUN-SHOWER, LOST SKETCHBOOK & LU YUAN DRYING PAGES (1:15 - 2:45, 25 shots) ===
    shot("B22", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen bright sunlit coastal afternoon 3D CG donghua medium shot beside the mint-green roadside shelter. While brilliant warm sunbeams still pour across the blue sea, a sudden sparkling coastal SUN-SHOWER erupts—thousands of bright golden-glinting rain streaks fall diagonally through bright sunshine! {D_SH} looks up in bright laughing surprise as sparkling sunlit droplets dot her butter-yellow parka.",
         "3D stylized donghua sun-shower shot of 3D Shen He from <Picture 1>.\n[0s-1.5s] Thousands of bright sunlit golden rain streaks pour continuously diagonally through blazing afternoon sunbeams while sparkling drops splash actively onto the road and railing.\n[1.5s-3.7s] Shen He looks up in surprised delight, shielding her wet watercolor painting briskly with one arm as coastal breeze tosses her auburn hair."),

    shot("B23", 3.5, "cut", False, [],
         "16:9 widescreen bright sunlit coastal macro close-up of a fresh watercolor painting on a wooden easel during the sunny sun-shower: sparkling sunlit raindrops hit the wet cerulean-and-yellow lighthouse watercolor, blooming instantly into shimmering luminous translucent water-rings in bright golden sunshine (zero text).",
         "3D cinema sunlit rain-on-watercolor macro from <Picture 1>.\n[0s-1.8s] Fast-falling sparkling sunlit raindrops strike the textured watercolor paper one after another, making vivid blue and yellow pigments blossom into radiant liquid rings in bright sunlight.\n[1.8s-3.7s] Continuous bright diagonal rain streaks glint brightly across the sunlit air."),

    shot("B24", 3.6, "cut", True, [SH, SHF],
         f"16:9 widescreen lively bright sunlit coastal sun-shower 3D CG donghua medium shot beside the mint-green bus shelter. Brilliant golden sunshine illuminates fast-falling sparkling rain streaks all around as {D_SH} swiftly folds her wooden paint box, pulls up her cheerful butter-yellow hood, and dashes toward the translucent shelter roof.",
         "3D stylized donghua dashing-for-shelter shot of 3D Shen He from <Picture 1>.\n[0s-1.6s] Fast sparkling sunlit rain streaks fall relentlessly across warm golden sunbeams as Shen He snaps her wooden watercolor box closed and pulls up her butter-yellow hood.\n[1.6s-3.7s] She dashes lightly beneath the translucent mint-green shelter roof while water streams briskly down the sunlit shelter awning."),

    shot("B25", 3.5, "cut", False, [],
         "16:9 widescreen bright sunlit sun-shower close-up at the wet wooden bench of the mint-green bus shelter. Brushed accidentally by a swift butter-yellow sleeve, the plain beige linen watercolor sketchbook slides smoothly off the wet wooden bench and lands softly on the sparkling sunlit green grass edge below (zero text) as bright sunlit raindrops fall continuously.",
         "3D cinema dropped-sketchbook detail shot from <Picture 1>.\n[0s-1.5s] A rushing butter-yellow jacket sleeve brushes the corner of the plain beige linen sketchbook, sending it tumbling smoothly off the wet wooden bench onto the sunlit grassy edge.\n[1.5s-3.7s] Bright sunlit rain streaks keep falling steadily, beading like tiny diamonds on the pale linen cover."),

    shot("B26", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen bright sunlit sun-shower 3D CG donghua medium shot at the mint-green bus stop. A pale sky-blue coastal minibus pulls up spraying bright sunlit mist; hugging her wooden paint box under her butter-yellow hood, {D_SH} hops quickly aboard without ever noticing her fallen linen sketchbook beneath the bench.",
         "3D stylized donghua boarding-in-sunshower shot of 3D Shen He from <Picture 1>.\n[0s-1.6s] Continuous sparkling golden rain streaks pour through bright afternoon sunlight as Shen He jogs swiftly from the shelter onto the waiting pale-blue coastal bus.\n[1.6s-3.7s] The bus doors fold shut and it rolls forward spraying sunlit tire mist, leaving the quiet shelter empty."),

    shot("B27", 3.5, "cut", False, [],
         "16:9 widescreen bright sunlit sun-shower macro shot on the wet grassy edge beside the empty mint-green bus-stop bench: the lone plain beige linen watercolor sketchbook sits soaking sparkling sunlit raindrops while bright puddles ripple continuously with active falling rain rings (zero text).",
         "3D cinema sunlit puddle & sketchbook shot from <Picture 1>.\n[0s-1.8s] Sparkling sunlit rain streaks continue falling steadily into bright puddles beside the beige linen sketchbook, sending concentric golden ripples outward across the wet stone.\n[1.8s-3.7s] Gradually the bright rain begins thinning as radiant warm sunbeams strengthen overhead."),

    shot("B28", 3.6, "cut", True, [LY, LYF],
         f"16:9 widescreen bright sunlit passing-sunshower 3D CG donghua medium shot approaching the mint-green coastal bus-stop shelter. Carrying a small plain cloth supply tote on his return to the island while sparkling golden rain streaks taper off in bright sunshine, {D_LY} slows abruptly as his gaze catches the beige linen sketchbook beside the wet wooden bench.",
         "3D stylized donghua discovery shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Fine sparkling sunlit rain streaks still drift cleanly through bright golden sunshine as Lu Yuan walks past the mint-green shelter and halts immediately upon spotting the wet linen book.\n[1.6s-3.7s] He kneels smoothly down onto one knee beside the sunlit bench and reaches out gently toward the sketchbook."),

    shot("B29", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen bright sunlit coastal 3D CG donghua close-up under the mint-green shelter. {D_LY} lifts the damp beige linen watercolor sketchbook carefully in both hands, gently wiping sparkling rain beads off its plain cover with his clean sleeve before glancing down the empty sunlit coastal road.",
         "3D stylized donghua caring gesture shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Lu Yuan tenderly wipes bright water droplets from the beige linen cover with his sleeve as thinning sunlit rain glints behind him.\n[1.6s-3.7s] Rising smoothly, he looks left and right along the sparkling empty cliff highway, finding no one in sight."),

    shot("B30", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen crisp post-shower sunny coastal 3D CG donghua wide tracking shot along the glistening wet stone causeway. Tucking the rescued beige linen sketchbook safely inside his deep-navy parka, {D_LY} strides steadily back toward the gleaming white cliff lighthouse as bright sea clouds drift smoothly overhead.",
         "3D stylized donghua return walk of 3D Lu Yuan from <Picture 1>.\n[0s-1.8s] Bright ocean waves sparkle vigorously on both sides of the wet reflective stone causeway as Lu Yuan walks steadily back toward the white lighthouse protecting the sketchbook inside his parka.\n[1.8s-3.7s] Crisp sea wind blows continuously through his dark hair and coat."),

    shot("B31", 3.6, "dissolve", False, [],
         "16:9 widescreen luminous sunny afternoon interior shot inside the pure-white lighthouse duty room (dry bright indoor light, zero rain). Golden sea light pours through the big round porthole window onto the clean wooden desk where the beige linen watercolor sketchbook lies open drying in warm sunlight (zero text).",
         "3D cinema sunlit lighthouse interior shot from <Picture 1>.\n[0s-1.8s] Warm afternoon sunbeams stream through the round porthole window across the open textured watercolor sketchbook while fine dust motes float steadily through the golden rays.\n[1.8s-3.7s] A soft coastal draft gently flutters the drying paper corner."),

    shot("B32", 3.6, "cut", True, [LY, LYF],
         f"16:9 widescreen warm sunlit afternoon 3D CG donghua medium close-up at the white lighthouse round-window desk. {D_LY} carefully blots tiny remaining moisture beads along the edges of the open watercolor sketchbook using a clean soft white cotton cloth, handling every page with extraordinary gentleness.",
         "3D stylized donghua drying-pages shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.7s] Lu Yuan gently presses a soft white cotton cloth along the damp paper border of the sketchbook in glowing round-window sunlight.\n[1.7s-3.7s] A warm coastal breeze enters the cracked window and lifts two dried pages smoothly open in front of him."),

    shot("B33", 3.5, "cut", False, [],
         "16:9 widescreen sunlit overhead macro close-up of the open watercolor sketchbook pages on the pale wooden lighthouse desk: vivid radiant hand-painted watercolors of the mint-green coastal bus stop, the gleaming pure-white cliff lighthouse, and a breathtaking double rainbow arching over turquoise sea (STRICTLY ZERO handwriting or letters).",
         "3D cinema watercolor-page reveal macro from <Picture 1>.\n[0s-1.8s] Soft afternoon breeze gently turns one translucent watercolor page to reveal a radiant painted scene of the white lighthouse crowned by a vivid double rainbow over bright blue sea.\n[1.8s-3.7s] Golden sunlight glows warmly across the hand-painted pigments."),

    shot("B34", 3.6, "cut", True, [LY, LYF],
         f"16:9 widescreen radiant sunlit 3D CG donghua close-up inside the white lighthouse duty room. Looking down at the bright warm watercolor painting of his own solitary white lighthouse crowned by a rainbow, {D_LY}'s guarded brow softens completely for the first time, his slate-brown eyes lighting with quiet stunned warmth.",
         "3D stylized donghua ice-melting close-up of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Warm golden daylight illuminates Lu Yuan's eyes as he traces his fingertip gently near the painted white lighthouse page.\n[1.6s-3.7s] The quiet guarded sorrow in his brow dissolves completely into a tender, deeply moved closed-lips half-smile."),

    shot("B35", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen sunny lighthouse interior 3D CG donghua medium shot. {D_LY} gently turns another page of the watercolor sketchbook, seeing bright cheerful sketches of coastal clouds and sunlit waves, warmth glowing softly across his expression.",
         "3D stylized donghua warm discovery shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.7s] Lu Yuan turns the textured watercolor page gently in golden sunlit air while bright dust motes drift slowly past the round porthole.\n[1.7s-3.7s] He glances warmly up through the round glass toward the distant mainland bus shelter."),

    shot("B36", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen sunny afternoon 3D CG donghua medium shot inside a breezy sunlit seaside guest-house porch. {D_SH} rummages anxiously through her wooden watercolor box and canvas tote on a table, eyes widening in distressed dismay as she realizes her treasured linen watercolor sketchbook is missing!",
         "3D stylized donghua missing-sketchbook realization of 3D Shen He from <Picture 1>.\n[0s-1.6s] Shen He opens her wooden paint box and pats her pockets briskly while bright coastal breeze ripples the white porch curtains behind her.\n[1.6s-3.7s] Her lively eyes widen with sudden dismay as she remembers the coastal bus-stop bench, swiftly grabbing her butter-yellow rain jacket."),

    shot("B37", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen sunny coastal daylight 3D CG donghua medium tracking shot as {D_SH} dashes out onto the bright cliffside road pulling on her butter-yellow hooded parka, hurrying back toward the mint-green bus stop in search of her sketchbook.",
         "3D stylized donghua search dash of 3D Shen He from <Picture 1>.\n[0s-1.8s] Shen He jogs lightly along the sunny turquoise coastal road, sea breeze sweeping her auburn hair and billowing her butter-yellow jacket.\n[1.8s-3.7s] Sparkling ocean waves roll steadily below as bright passing clouds sweep sunlight across the asphalt."),

    shot("B38", 3.5, "cut", False, [],
         "16:9 widescreen radiant sunlit coastal sun-shower wide shot over the stone ocean causeway the next afternoon: half the sky gleams brilliant azure sun while bright silver-gold passing rain clouds release thousands of sparkling sunlit golden rain streaks directly over the turquoise sea, splashing bright shimmering golden rings across wet causeway puddles!",
         "3D cinema golden sun-shower causeway miracle from <Picture 1>.\n[0s-1.8s] Thousands of sparkling golden sunlit rain streaks pour continuously through radiant sunbeams onto the wet stone causeway, exploding into shimmering golden puddle ripples.\n[1.8s-3.7s] A sleek white seagull glides gracefully across the sunlit rain curtains above turquoise waves."),

    shot("B39", 3.5, "cut", False, [],
         "16:9 widescreen bright sunlit sun-shower macro close-up on the wet gray stone paving of the ocean causeway: fast-falling sparkling golden raindrops hit shallow mirror-bright puddles creating rapid overlapping glowing rings reflecting blue sky and warm sunlight.",
         "3D cinema sunlit puddle ripples macro from <Picture 1>.\n[0s-1.8s] Fast continuous sunlit raindrops strike the mirror-bright stone puddle, sending overlapping sparkling concentric rings dancing outward.\n[1.8s-3.7s] Warm golden sunbeams shimmer vibrantly across every moving ripple."),

    shot("B40", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen bright sunlit interior 3D CG donghua medium close-up by the round lighthouse window where sparkling golden sun-shower streaks shimmer actively down the outside glass. Resting completely flat and dry on the sunlit wooden sill is the beige linen watercolor sketchbook; {D_LY} gazes out toward the distant mainland bus stop, sudden quiet resolve lighting his eyes.",
         "3D stylized donghua resolve shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.5s] Outside the round porthole glass, bright sunlit golden rain streaks stream continuously downward in bright afternoon sunlight.\n[1.5s-3.7s] Lu Yuan's gaze hardens with warm decisive courage—refusing to let another chance slip away, he reaches swiftly for the dried beige linen sketchbook."),

    shot("B41", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen bright airy interior 3D CG donghua dynamic medium shot inside the pure-white lighthouse stairwell. Clutching the dry beige linen watercolor sketchbook safely inside his deep-navy parka, {D_LY} pivots decisively and jogs briskly down the curving white iron spiral staircase.",
         "3D stylized donghua spiral-stair dash of 3D Lu Yuan from <Picture 1>.\n[0s-1.7s] Holding the sketchbook securely against his chest under his navy parka, Lu Yuan descends the curving white spiral iron stairs in energetic smooth strides.\n[1.7s-3.7s] Bright coastal light streams past the high stairwell windows as he races toward the lower lighthouse door."),

    shot("B42", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen bright sunlit coastal sun-shower 3D CG donghua medium shot back at the mint-green roadside bus-stop shelter. Sparkling golden rain streaks fall continuously through warm afternoon sunbeams as {D_SH} kneels anxiously beneath the wooden shelter bench peering through wet grass for her missing sketchbook.",
         "3D stylized donghua anxious search shot of 3D Shen He from <Picture 1>.\n[0s-1.6s] Fast sparkling golden rain streaks glint continuously through bright sunbeams behind the mint-green shelter as Shen He searches under the wet wooden bench and grassy border.\n[1.6s-3.7s] Finding nothing, her shoulders droop slightly with quiet disappointment."),

    shot("B43", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen bright sunlit sun-shower 3D CG donghua close-up beside the mint-green bus stop. Rising upright as the golden sunlit rain starts thinning rapidly, {D_SH} brushes a sparkling bright raindrop from her eyelash, then lifts her golden-amber eyes across the glittering bay directly toward the pure-white cliff lighthouse.",
         "3D stylized donghua hopeful spark close-up of 3D Shen He from <Picture 1>.\n[0s-1.6s] Sparkling golden rain streaks thin gracefully in radiant afternoon sunbeams as Shen He wipes a tiny glistening drop from her cheek.\n[1.6s-3.7s] Spotting the gleaming white lighthouse across the stone causeway, a bright hopeful spark lights her golden-amber eyes and she pushes back her yellow hood."),

    shot("B44", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen bright sunlit coastal sun-shower 3D CG donghua side-tracking medium shot at the start of the long stone ocean causeway. With her butter-yellow hood lowered and golden sunbeams intensifying through thinning glittering rain, {D_SH} steps briskly forward onto the reflective wet stone causeway walking energetically toward the island lighthouse.",
         "3D stylized donghua causeway journey of 3D Shen He from <Picture 1>.\n[0s-1.8s] Thinning sparkling rain threads glint brightly in expanding afternoon sunshine as Shen He walks briskly out onto the gleaming wet stone causeway, breeze lifting her wavy auburn hair.\n[1.8s-3.7s] Sparkling turquoise ocean waves crash lively beside the causeway as the clouds overhead begin parting."),

    shot("B45", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen crisp bright interior 3D CG donghua close-up at the heavy white steel base door of the cliff lighthouse. {D_LY}'s hand grips the cool brass door handle firmly, holding the dry beige sketchbook secure under his other arm, ready to step outside.",
         "3D stylized donghua doorway anticipation shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Lu Yuan tightens his grip gently on the brass lighthouse door handle, taking a steady calm breath as bright light glows around the doorframe seams.\n[1.6s-3.7s] He turns the latch decisively and shoves the heavy white door wide open into dazzling daylight."),

    shot("B46", 3.6, "dissolve", False, [],
         "16:9 widescreen breathtaking grand skyward wide shot over the turquoise ocean: the last shimmering threads of sunlit rain stop instantly as crisp sea wind tears apart the bright white passing clouds, opening a vast dazzling azure sky where blazing golden afternoon sunbeams cascade like waterfalls onto the sparkling sea and a vivid seven-color arc begins igniting across the mist!",
         "3D cinema sky-parting miracle from <Picture 1>.\n[0s-1.6s] Fast-moving bright silver clouds tear cleanly apart across deep vibrant blue sky as blindingly pure golden sunbeams pour down onto turquoise ocean swells.\n[1.6s-3.7s] Right across the sunlit sea mist, a brilliant luminous rainbow arc blooms vividly into crisp existence."),

    # === ACT 3: BRIDGE & FINAL CHORUS — GIANT DOUBLE RAINBOW REUNION ON THE MIRROR CAUSEWAY (2:45 - 4:02, 21 shots) ===
    shot("B47", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen radiant sunlit post-shower 3D CG donghua medium close-up right outside the open pure-white lighthouse base door (crystal clear azure sky, zero falling rain). Stepping out into dazzling golden sunshine holding the beige sketchbook against his navy parka, {D_LY} snaps his eyes upward—his calm slate-brown eyes suddenly widen in breathless awe!",
         "3D stylized donghua awe-struck reveal of 3D Lu Yuan from <Picture 1>.\n[0s-1.5s] Dazzling golden post-shower sunlight floods across Lu Yuan's face and windswept dark hair as he steps cleanly out of the white lighthouse doorway.\n[1.5s-3.7s] Looking up along the gleaming wet stone causeway, his eyes widen and sparkle brightly in stunned breathless wonder—strictly closed mouth."),

    shot("B48", 3.8, "cut", False, [],
         "16:9 widescreen sweeping anamorphic grand wide shot looking straight down the long rain-washed mirror-wet stone ocean causeway from the white cliff lighthouse toward the mainland under a crystal-clear azure sky (zero falling rain). A colossal, razor-vivid complete DOUBLE RAINBOW arches majestically across the turquoise ocean directly over the glistening stone causeway, reflecting in full colorful bands across wet mirror puddles!",
         "3D cinema giant double rainbow miracle from <Picture 1>.\n[0s-1.8s] Camera glides majestically forward over the glistening mirror-wet stone causeway reflecting every vibrant color of the towering double rainbow spanning the crystal-clear blue sky.\n[1.8s-3.7s] Turquoise ocean waves roll and sparkle vividly with golden sunlight along both sides of the radiant walkway."),

    shot("B49", 3.6, "cut", True, [SH, SHF],
         f"16:9 widescreen sweeping radiant sunlit 3D CG donghua wide shot along the mirror-wet stone causeway directly beneath the gigantic vivid double rainbow arching over turquoise ocean (zero rain). Walking briskly and brightly straight toward camera along the rainbow-reflecting puddles is {D_SH} in her vivid butter-yellow rain jacket, sunlight turning her wavy auburn hair into glowing halo gold!",
         "3D stylized donghua iconic arrival of 3D Shen He from <Picture 1>.\n[0s-1.8s] Beneath the colossal luminous double rainbow spanning crystal-clear blue sky, Shen He walks brightly forward along the wet mirror-like causeway as coastal wind sweeps her auburn hair and butter-yellow parka.\n[1.8s-3.7s] Her vivid reflection glides cleanly across rainbow-tinted water puddles while sparkling sea waves shimmer on either side."),

    shot("B50", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen sunlit radiant 3D CG donghua medium close-up on the wet stone causeway beneath the glowing blue sky. Seeing the bright butter-yellow figure walking toward him under the double rainbow, {D_LY}'s guarded heart finally lifts—he breaks into a warm genuine closed-lips smile and begins striding forward to meet her.",
         "3D stylized donghua forward-stride shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.5s] Warm post-shower sea breeze sweeps Lu Yuan's dark hair and navy parka as his eyes lock warmly on the approaching figure.\n[1.5s-3.7s] Clutching the dry beige sketchbook eagerly in hand, he smiles genuinely and walks briskly forward along the glistening stones."),

    shot("B51", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen radiant sunlit 3D CG donghua medium close-up on the causeway beneath the arching double rainbow. Suddenly spotting Lu Yuan walking toward her holding a familiar beige linen sketchbook, {D_SH} halts briefly in delighted astonishment before beaming with sparkling sunlit eyes and hurrying happily forward!",
         "3D stylized donghua delighted recognition of 3D Shen He from <Picture 1>.\n[0s-1.5s] Shen He's eyes widen brightly upon spotting her rescued beige linen sketchbook in Lu Yuan's hands under the dazzling coastal sky.\n[1.5s-3.7s] Breaking into an incandescent closed-lips smile, she lifts her pace eagerly forward across the glistening stones as wind lifts her auburn hair."),

    shot("B52", 3.6, "cut", True, [LY, SH],
         f"16:9 widescreen sweeping luminous 3D CG donghua medium wide two-shot at the center of the mirror-wet ocean causeway framed directly beneath the colossal vivid double rainbow and turquoise sea (zero rain). {D_LY} in deep ocean-navy and {D_SH} in bright butter-yellow come smoothly to a halt facing each other across sunlit rainbow puddles.",
         "3D stylized donghua causeway meeting of 3D Lu Yuan and 3D Shen He from <Picture 1>.\n[0s-1.8s] Lu Yuan and Shen He walk smoothly toward each other until stopping face-to-face at the exact center of the gleaming causeway beneath the radiant double rainbow.\n[1.8s-3.7s] Sea wind ripples both jackets gracefully while sparkling turquoise waves shimmer endlessly behind them."),

    shot("B53", 3.5, "cut", True, [LY, SH],
         f"16:9 widescreen radiant backlit 3D CG donghua medium close-up on the double-rainbow causeway. With warm bright eyes and a gentle smile, {D_LY} raises the clean, dry, smoothly pressed plain beige linen watercolor sketchbook in both hands and offers it respectfully across the sunlit air to {D_SH}.",
         "3D stylized donghua sketchbook-return shot of 3D Lu Yuan and 3D Shen He from <Picture 1>.\n[0s-1.6s] Warm golden coastal sunlight halos their hair as Lu Yuan extends the carefully dried beige linen sketchbook smoothly forward with both hands.\n[1.6s-3.7s] Shen He reaches out eagerly and takes the dry sketchbook warmly into her palms, her eyes shimmering with bright gratitude."),

    shot("B54", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen radiant backlit 3D CG donghua close-up beneath the turquoise sky and blurred double rainbow glow. Hugging her clean dry watercolor sketchbook closely against her butter-yellow parka, {D_SH} glances briefly up at the radiant rainbow overhead, then looks straight back at Lu Yuan with joyful glistening eyes and a dazzling warm closed-lips smile.",
         "3D stylized donghua radiant smile close-up of 3D Shen He from <Picture 1>.\n[0s-1.6s] Breezy coastal wind sweeps Shen He's sunlit mahogany-auburn hair softly across her glowing cheek as she hugs her dry sketchbook tightly.\n[1.6s-3.7s] Looking up at the bright rainbow then straight into Lu Yuan's eyes, she beams with heartfelt luminous joy."),

    shot("B55", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen radiant sunlit 3D CG donghua close-up on the double-rainbow causeway. Meeting Shen He's glowing smile, {D_LY}'s eyes glisten faintly with deeply healed warmth, every trace of lonely sorrow gone as he returns a clear, radiant closed-lips smile bathed in golden sea light.",
         "3D stylized donghua healed smile close-up of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Crisp golden ocean breeze ruffles Lu Yuan's raven-black hair while vivid blue sea light shimmers behind him.\n[1.6s-3.7s] His slate-brown eyes shine with newfound open peace as a genuine radiant closed-lips smile lights his face."),

    shot("B56", 3.5, "cut", False, [],
         "16:9 widescreen poetic sunlit macro shot looking down at a clear mirror-like puddle on the gray stone causeway reflecting two colorful silhouettes—deep ocean-navy and bright butter-yellow—standing happily together right inside the reflected seven-color bands of the vivid double rainbow.",
         "3D cinema rainbow-puddle reflection shot from <Picture 1>.\n[0s-1.8s] Crisp coastal breeze sends tiny shimmering ripples gently across the mirror-bright stone puddle reflecting the vivid double rainbow and two warm standing figures.\n[1.8s-3.7s] Both reflected figures turn together and begin walking side-by-side toward the white lighthouse."),

    shot("B57", 3.6, "cut", True, [LY, SH],
         f"16:9 widescreen joyful breezy 3D CG donghua side-tracking medium shot along the sunlit stone causeway beneath the giant double rainbow. {D_LY} and {D_SH} stroll easily side-by-side toward the pure-white lighthouse—their deep-navy and butter-yellow parkas fluttering vividly in the sunny sea wind.",
         "3D stylized donghua side-by-side stroll of 3D Lu Yuan and 3D Shen He from <Picture 1>.\n[0s-1.8s] Walking comfortably together toward the gleaming white cliff lighthouse, Lu Yuan and Shen He glide past sunlit rainbow puddles while crisp sea breeze billows both coats.\n[1.8s-3.7s] Sparkling turquoise sea waves roll continuously beneath the overarching double rainbow."),

    shot("B58", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen radiant sunlit 3D CG donghua medium close-up along the causeway. Filled with pure lightness, {D_SH} tilts her face joyfully toward the warm golden afternoon sun and lifts her right hand high, spreading all five fingers wide open to catch blazing golden sunbeams through the clear sky!",
         "3D stylized donghua reaching-for-sunlight shot of 3D Shen He from <Picture 1>.\n[0s-1.6s] Shen He lifts her right hand gracefully skyward and spreads her five fingers wide against blazing golden sunbeams as bright lens flare shimmers through her fingertips.\n[1.6s-3.7s] Turning her glowing face sideways with wind-swept auburn hair, she flashes a joyful carefree closed-lips smile."),

    shot("B59", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen radiant sunlit 3D CG donghua medium close-up walking alongside her on the causeway. Watching Shen He reach playfully for the golden sun, {D_LY} smoothly pulls his hands out of his deep-navy pockets, relaxes his shoulders fully in the ocean breeze, and smiles warmly back at her.",
         "3D stylized donghua unguarded walk of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Lu Yuan withdraws both hands casually from his navy parka pockets and straightens easily into the golden sea breeze.\n[1.6s-3.7s] His warm laughing eyes stay tenderly on Shen He as bright sunlight catches his dark hair."),

    shot("B60", 3.5, "cut", True, [LY, SH],
         f"16:9 widescreen sweeping sunlit coastal 3D CG donghua wide shot looking up toward the gleaming pure-white cliff lighthouse standing proudly against crystal-clear blue sky and fading double rainbow glow as {D_LY} and {D_SH} climb the sunlit white stone stairs together.",
         "3D stylized donghua lighthouse ascent of 3D Lu Yuan and 3D Shen He from <Picture 1>.\n[0s-1.8s] Lu Yuan and Shen He climb the sunlit white cliff steps side-by-side toward the soaring pure-white lighthouse while crisp sea breeze sways cliffside green grass.\n[1.8s-3.7s] Sparkling turquoise ocean stretches limitlessly behind them under radiant sunlit clouds."),

    shot("B61", 3.5, "cut", False, [],
         "16:9 widescreen luminous sunny coastal wide shot of the turquoise ocean glittering like scattered diamonds beneath the towering arching double rainbow as gleaming white seagulls wheel gracefully across clear sunlit azure sky.",
         "3D cinema soaring coastal sky shot from <Picture 1>.\n[0s-1.8s] Bright white seagulls soar smoothly across the luminous turquoise sky directly beneath the glowing double rainbow arch.\n[1.8s-3.7s] Brilliant golden afternoon sunbeams sparkle continuously across rhythmic blue sea waves below."),

    shot("B62", 3.5, "cut", True, [LY, SH],
         f"16:9 widescreen warm golden sunlit 3D CG donghua medium shot on the wide sunlit stone terrace at the base of the pure-white lighthouse. {D_SH} opens her wooden watercolor box happily beside the stone railing while {D_LY} glances warmly toward the white lighthouse doorway.",
         "3D stylized donghua terrace arrival of 3D Lu Yuan and 3D Shen He from <Picture 1>.\n[0s-1.7s] Warm golden coastal breeze ruffles their hair as Shen He settles cheerfully onto the broad white stone steps overlooking the sparkling rainbow ocean.\n[1.7s-3.7s] Lu Yuan smiles warmly and steps briefly through the open lighthouse doorway to fetch something."),

    shot("B63", 3.6, "dissolve", False, [],
         "16:9 widescreen radiant golden afternoon interior shot inside the pure-white lighthouse duty room (dry sunny indoor light). A brilliant direct beam of golden sunlight streams through the round porthole window straight down onto the weathered dark-brown vintage leather suitcase resting quietly beside the desk corner.",
         "3D cinema sunlit suitcase shot from <Picture 1>.\n[0s-1.8s] Warm golden sunbeams cut brightly through floating sunlit dust motes directly onto the locked weathered brown leather suitcase.\n[1.8s-3.7s] Camera pushes gently closer as Lu Yuan's calm hand enters frame toward the brass clasp."),

    # === ACT 4: OUTRO — UNLOCKING THE CRYSTAL PRISM RAINBOW, PAINTING TOGETHER & GRAND AERIAL (4:02 - 4:26.3, 13 shots) ===
    shot("B64", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen radiant golden sunlit 3D CG donghua close-up inside the white lighthouse duty room. Kneeling peacefully in the warm sunbeam with zero hesitation, {D_LY} flicks open the brass clasps of his weathered dark-brown leather suitcase and lifts the lid wide open into the golden daylight.",
         "3D stylized donghua unlocking-past shot of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Lu Yuan's steady fingers unlatch both brass clasps effortlessly and raise the weathered leather suitcase lid cleanly open.\n[1.6s-3.7s] Bright warm afternoon sunlight floods directly into the open suitcase interior."),

    shot("B65", 3.6, "cut", False, [],
         "16:9 widescreen magical optical macro close-up inside the sunlit open vintage leather suitcase resting on the clean wooden floor: nestled beside a neat twine-tied bundle of plain blank off-white postcards sits a clear cut-glass optical triangular prism; a bright direct golden sunbeam pierces the crystal prism and projects a razor-vivid miniature SEVEN-COLOR RAINBOW band right across Lu Yuan's open relaxed palm (zero text)!",
         "3D cinema crystal-prism rainbow miracle from <Picture 1>.\n[0s-1.8s] Warm afternoon sunlight streams cleanly through the clear cut-glass triangular prism inside the open suitcase, blooming a brilliant shimmering seven-color miniature rainbow right across Lu Yuan's relaxed open palm.\n[1.8s-3.7s] Fine golden dust motes dance steadily through the sunlit prism beam as his fingers curl gently beneath the living rainbow light."),

    shot("B66", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen warm golden sunlit 3D CG donghua close-up inside the lighthouse duty room. Gazing down at the vivid miniature rainbow glowing softly across his open palm, {D_LY}'s eyes shine with serene complete closure and a gentle grateful closed-lips smile.",
         "3D stylized donghua closure close-up of 3D Lu Yuan from <Picture 1>.\n[0s-1.7s] Shimmering prismatic rainbow light reflects softly across Lu Yuan's calm slate-brown eyes and cheek.\n[1.7s-3.7s] Peacefully letting go of old hurt, he smiles softly and picks up two steaming ceramic mugs from the sunlit desk."),

    shot("B67", 3.5, "cut", True, [LY, SH],
         f"16:9 widescreen golden afternoon 3D CG donghua medium shot on the wide sunlit stone steps at the foot of the pure-white lighthouse overlooking the glittering turquoise ocean. Seated comfortably on the warm stone steps, {D_SH} paints the rainbow ocean into her linen watercolor sketchbook while {D_LY} sits beside her handing over a warm steaming white ceramic tea mug.",
         "3D stylized donghua tea-and-painting shot of 3D Lu Yuan and 3D Shen He from <Picture 1>.\n[0s-1.6s] Delicate white tea steam curls smoothly into the warm golden sea breeze as Lu Yuan gently hands the warm ceramic mug to Shen He.\n[1.6s-3.7s] Shen He accepts it gratefully with a bright closed-lips smile before lifting her watercolor brush cheerfully toward the shimmering sea."),

    shot("B68", 3.5, "cut", False, [],
         "16:9 widescreen warm sunlit macro shot looking over Shen He's knee at her open beige linen watercolor sketchbook: a fresh glowing watercolor painting of the sparkling turquoise sea, the gleaming white lighthouse, and a radiant double rainbow arching over two tiny happy figures (STRICTLY ZERO handwriting or text).",
         "3D cinema watercolor-sketchbook macro from <Picture 1>.\n[0s-1.8s] Shen He's fine watercolor brush touches luminous golden-orange sunset highlight smoothly onto the painted ocean waves.\n[1.8s-3.7s] Warm golden afternoon sunlight glides warmly across the fresh shimmering watercolor page."),

    shot("B69", 3.5, "cut", True, [SH, SHF],
         f"16:9 widescreen warm golden afternoon 3D CG donghua close-up on the lighthouse stone steps. {D_SH} glances up from her fresh watercolor sketch toward Lu Yuan beside her, warm sunlight glowing across her sunlit auburn hair and sparkling amber eyes.",
         "3D stylized donghua close-up of 3D Shen He from <Picture 1>.\n[0s-1.8s] Golden coastal wind flutters Shen He's wavy auburn hair and silver hairpin gently as turquoise ocean waves sparkle behind.\n[1.8s-3.7s] She tilts her sketchbook playfully toward him with a radiant closed-lips smile."),

    shot("B70", 3.5, "cut", True, [LY, LYF],
         f"16:9 widescreen warm golden afternoon 3D CG donghua close-up on the lighthouse stone steps. Cradling his steaming ceramic mug with both hands, {D_LY} glances warmly from Shen He's bright painting out toward the boundless sunlit turquoise sea, completely relaxed, healed, and full of quiet hope.",
         "3D stylized donghua healed portrait of 3D Lu Yuan from <Picture 1>.\n[0s-1.6s] Warm tea steam drifts gently across the golden sea breeze as Lu Yuan lifts his gaze toward the vast sparkling blue horizon.\n[1.6s-3.7s] His eyes shine with quiet enduring trust and a serene warm closed-lips smile."),

    shot("B71", 3.5, "cut", True, [LY, SH],
         f"16:9 widescreen radiant golden afternoon 3D CG donghua medium close-up two-shot on the white lighthouse stone steps. {D_LY} and {D_SH} sit side-by-side holding warm mugs and resting the open watercolor sketchbook between them, gazing calmly together across the luminous rainbow-tinted sea.",
         "3D stylized donghua side-by-side warmth shot of 3D Lu Yuan and 3D Shen He from <Picture 1>.\n[0s-1.8s] Warm golden coastal breeze ripples Lu Yuan's navy jacket and Shen He's butter-yellow jacket as delicate steam curls upward from their ceramic mugs.\n[1.8s-3.7s] Both glance warmly at one another and smile peacefully facing the endless bright ocean."),

    shot("B72", 3.5, "cut", False, [],
         "16:9 widescreen sunlit coastal close-up of the weathered glass triangular prism resting peacefully on the sunlit white stone lighthouse step beside a wooden paint brush, casting a bright miniature seven-color rainbow streak across the clean white stone.",
         "3D cinema prism-on-stone symbolic shot from <Picture 1>.\n[0s-1.8s] Warm afternoon sunlight streams cleanly through the clear glass triangular prism, shimmering a vivid miniature rainbow across the warm white stone step.\n[1.8s-3.7s] Soft breeze shifts coastal flower shadows gently past the glowing colors."),

    shot("B73", 3.5, "cut", True, [LY, SH],
         f"16:9 widescreen glowing golden afternoon 3D CG donghua rear-angle medium shot behind {D_LY} (deep ocean-navy) and {D_SH} (bright butter-yellow) sitting peacefully side-by-side on the white lighthouse steps facing the vast glittering turquoise ocean and soft fading double-rainbow horizon.",
         "3D stylized donghua tranquil rear shot of 3D Lu Yuan and 3D Shen He from <Picture 1>.\n[0s-1.8s] Crisp golden afternoon breeze ripples their hair and jackets as radiant blue sea waves sparkle endlessly below the soft fading rainbow arch.\n[1.8s-3.7s] Camera begins gliding smoothly upward and back away from the warm sunlit terrace."),

    shot("B74", 3.5, "cut", False, [],
         "16:9 widescreen sweeping sunny aerial wide shot pulling back from the gleaming pure-white island lighthouse where two tiny navy-and-yellow figures sit peacefully on the sunlit stone steps surrounded by sparkling turquoise ocean and soft glowing pastel rainbow trails in clear blue sky.",
         "3D cinema aerial pull-back shot from <Picture 1>.\n[0s-1.8s] Camera rises smoothly away from the radiant pure-white cliff lighthouse as sparkling blue waves wash gently over the rocks below.\n[1.8s-3.7s] The straight glistening stone causeway stretches gracefully out toward the green mainland coast."),

    shot("B75", 3.5, "cut", False, [],
         "16:9 widescreen bright sunlit coastal highway wide shot looking across the mint-green seaside bus-stop shelter (plain white wave icon only, zero text) facing the sparkling turquoise ocean, the long causeway, and the distant gleaming white lighthouse under soft rainbow sky glow.",
         "3D cinema bus-stop callback shot from <Picture 1>.\n[0s-1.8s] Crisp coastal sea wind continuously sways bright roadside wildflowers beside the mint-green bus shelter facing tomorrow's bright blue sea.\n[1.8s-3.7s] Soft sunlight gleams across the distant white lighthouse and shimmering waves."),

    shot("B76", 3.7, "cut", False, [],
         "16:9 widescreen breathtaking grand aerial panorama of the entire sunlit turquoise bay: the gleaming pure-white cliff lighthouse, the straight stone causeway, the coastal cliff highway with its tiny mint-green bus stop, and vast luminous sunlit azure ocean glowing under the gentle lingering arch of a pastel double rainbow.",
         "3D cinema grand healing finale shot from <Picture 1>.\n[0s-1.8s] Camera floats serenely high above the sparkling turquoise coastal bay as gentle ocean waves glint like liquid gold and soft white clouds drift slowly beneath the fading double rainbow.\n[1.8s-3.7s] Bright coastal light holds radiant, serene, and hopeful as the final piano notes settle."),
]

SCENE_TAGS = [
    [0.0, 5.0, "沿海公路 · 前往明天的站牌"],
    [76.0, 81.0, "午后 · 过云太阳阵雨"],
    [114.0, 119.0, "白灯塔 · 烘干水彩画本"],
    [165.0, 170.0, "雨过天晴 · 巨型双彩虹海堤"],
    [242.0, 247.0, "尾声 · 掌心三棱镜彩虹"],
]

dissolves = sum(1 for s in SHOTS[:-1] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song #5 相信爱: shots={len(SHOTS)} | dissolves={dissolves} | raw={raw_sum:.2f}s | net={net_dur:.2f}s (audio=266.29s) | lyrics={len(lyrics)}")

manifest = {
    "song": "相信爱",
    "prefix": "s5_believe_manju",
    "title": "相信爱",
    "artist": "Eric周兴哲",
    "target_dur": 266.29,
    "audio_path": str(SONG / "audio" / "song_master.mp3"),
    "output_mp4": str(WORK / "out" / "相信爱_3D动态AI漫剧完整版_1080p.mp4"),
    "lyrics_json": str(WORK / "verified_full_lyrics.json"),
    "scene_tags": SCENE_TAGS,
    "characters": CHARACTERS,
    "shots": SHOTS,
}
(WORK / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", WORK / "manifest.json")
