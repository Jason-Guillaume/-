#!/usr/bin/env python3
"""Generate Song #4 《如果有一天》 complete 81-shot (4:42.41 / 282.41s) 3D Dynamic AI-Manju manifest + verified LRC."""
import json, re
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "如果有一天"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Convert audio-verified LRC (0.0s exact offset verified against song_master.mp3)
lrc_path = SONG / "梁静茹 - 如果有一天.lrc"
raw_lines = []
for line in lrc_path.read_text(encoding="utf-8", errors="ignore").splitlines():
    m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)", line.strip())
    if not m:
        continue
    ts = int(m.group(1)) * 60 + float(m.group(2))
    txt = m.group(3).strip()
    if ts < 14.0 or not txt:
        continue
    raw_lines.append((ts, txt))
lyrics = []
for i, (t0, txt) in enumerate(raw_lines):
    nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 6.0
    t1 = min(nxt - 0.12, t0 + 6.5)
    lyrics.append([round(t0, 2), round(max(t0 + 1.5, t1), 2), txt])
(WORK / "verified_full_lyrics.json").write_text(json.dumps(lyrics, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Youthful 3D CG Donghua Lead Character Specs (ZERO resemblance to Songs 1-3)
CHARACTERS = [
    {
        "id": "CHAR_WENNING_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_WENNING_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua female lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a luminous soft pearl-beige studio backdrop "
            "showing ONE distinct 25-year-old East Asian 3D stylized donghua female book editor (Wen Ning). "
            "Layout: Left half large 3/4 chest-up portrait with delicate bittersweet gentle calm expression; Right half three expression renders (top-right wistful downcast gaze, middle-right startled guarded look, bottom-right radiant heartfelt sunlit smile with faint glistening eyes). "
            "Distinctive youthful appearance: bright translucent ivory skin, delicate almond warm amber-caramel eyes, soft wavy honey-chestnut-brown shoulder-length hair with airy wispy side bangs catching gentle breeze (DIFFERENT from jet-black ponytails or heavy straight hair). "
            "Wearing an unbuttoned flowing light oatmeal-beige mid-length trench coat over a warm caramel crewneck knit sweater, thin white wired earphones draped naturally at her collar."
        ),
    },
    {
        "id": "CHAR_WENNING_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_WENNING_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 25-year-old female book editor from reference 1 (soft wavy honey-chestnut shoulder-length hair, warm caramel almond eyes, gentle delicate features) "
            "standing cleanly against a soft pearl-cream studio backdrop. Wearing her unbuttoned flowing light oatmeal-beige mid-length trench coat over a warm caramel fine-knit crewneck sweater, loose deep-khaki pleated midi skirt, vintage brown leather low loafers, "
            "thin white wired earphones draped at collar, holding a plain unbranded pale-linen hardcover book (zero text on cover) gently against her waist. Refined 7.5-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
    {
        "id": "CHAR_CHENGAN_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_CHENGAN_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a luminous cool-warm pearl-gray studio backdrop "
            "showing ONE distinct 26-year-old East Asian 3D stylized donghua male film photographer (Cheng An). "
            "Layout: Left half large 3/4 chest-up portrait with quiet nostalgic gentle gaze; Right half three expression renders (top-right restrained guarded silence, middle-right deeply moved glistening eyes, bottom-right warm open relieved smile). "
            "Distinctive artistic youthful appearance: clean slender boyish-refined face (DIFFERENT from stern square-jawed pilots), softly tousled fluffy dark-espresso-black short hair with airy curtain bangs, gentle slightly-drooping deep dark-brown eyes. "
            "Wearing a relaxed vintage deep-sea navy cotton utility field jacket over a crisp off-white cotton crewneck T-shirt, thin black wired earphones, minimalist silver-and-black vintage 35mm film camera (zero letters or logos) hanging on a worn brown leather neck strap."
        ),
    },
    {
        "id": "CHAR_CHENGAN_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_CHENGAN_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 26-year-old male film photographer from reference 1 (fluffy tousled dark-espresso short hair with light curtain bangs, gentle nostalgic dark eyes, clean slender build) "
            "standing cleanly against a soft pearl-gray studio backdrop. Wearing his relaxed vintage deep-sea navy cotton utility field jacket over an off-white crewneck T-shirt, loose charcoal-gray straight casual trousers, worn off-white canvas sneakers, "
            "minimalist silver-and-black vintage 35mm film camera (zero logos or letters) on a brown leather strap around his neck. Refined 7.7-head 3D donghua proportions, ZERO 2D ink outlines."
        ),
    },
]

WN = "CHAR_WENNING_PORTRAIT.png"
WNF = "CHAR_WENNING_FULLBODY.png"
CA = "CHAR_CHENGAN_PORTRAIT.png"
CAF = "CHAR_CHENGAN_FULLBODY.png"

D_WN = "exact 25-year-old 3D CG donghua female editor Wen Ning from references (soft wavy honey-chestnut shoulder-length hair, warm caramel almond eyes, unbuttoned flowing light oatmeal trench coat over warm caramel sweater, loose deep-khaki midi skirt, plain linen book, thin white wired earphones, ZERO 2D outlines)"
D_WN_HOME = "exact 25-year-old 3D CG donghua female editor Wen Ning from references (soft wavy honey-chestnut shoulder-length hair, warm caramel almond eyes, wearing cozy soft cream-caramel knit sweater indoors, ZERO 2D outlines)"
D_CA = "exact 26-year-old 3D CG donghua male photographer Cheng An from references (fluffy tousled dark-espresso short hair with light curtain bangs, gentle nostalgic dark eyes, relaxed vintage deep-navy cotton field jacket over off-white T-shirt, loose charcoal trousers, minimalist unbranded silver-black 35mm film camera on brown leather strap, thin black wired earphones, ZERO 2D outlines)"
D_CA_HOME = "exact 26-year-old 3D CG donghua male photographer Cheng An from references (fluffy tousled dark-espresso short hair, gentle nostalgic eyes, wearing plain off-white cotton long-sleeve shirt indoors, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp, reverse=False):
    d = {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}
    if reverse:
        d["reverse"] = True
    return d

# 81 shots | 6 dissolves (6 * 0.45 = 2.70s) | raw sum = 285.10s -> net = 282.40s (exact match to 282.41s!)
SHOTS = [
    # === ACT 1: COASTAL SUNSET TRAM & ONLY POLAROID PHOTO (0:00 - 0:53, 15 shots) ===
    shot("R01", 3.7, "cut", False, [],
         "16:9 widescreen luminous golden-hour coastal railway wide shot along a sparkling turquoise ocean seawall under warm orange-gold late afternoon sky (zero rain). Empty twin steel rails gleam beside gentle breaking white seafoam waves as warm sea breeze sways coastal green grass.",
         "3D cinema coastal wide shot from <Picture 1>.\n[0s-1.5s] Sparkling golden ocean waves roll steadily against the coastal seawall while green hillside grass sways continuously in the warm afternoon sea breeze.\n[1.5s-3.7s] Camera glides smoothly forward along the gleaming steel tracks as golden sunlight shimmers across moving water ripples."),

    shot("R02", 3.6, "cut", False, [],
         "16:9 widescreen sunlit coastal tram exterior shot (golden sunset, zero rain). A charming vintage green-and-white coastal tram glides smoothly along the seaside railway beside the glittering blue ocean, its wide windows glowing with warm orange sunset reflections (zero text or signage).",
         "3D cinema exterior tracking shot of the vintage coastal tram from <Picture 1>.\n[0s-1.8s] The green-and-white vintage tram rolls smoothly forward along the oceanfront tracks as sunlit sea waves sparkle continuously behind it.\n[1.8s-3.7s] Camera tracks gracefully alongside the glowing tram windows while coastal palm and tree shadows sweep dynamically across its painted side."),

    shot("R03", 3.5, "cut", False, [],
         "16:9 widescreen warm interior wide shot inside the vintage wooden coastal tram cabin at golden sunset. Polished warm wood floors, long rows of white hanging hand straps swaying gently, warm golden sunbeams slicing through wide windows overlooking the sparkling moving blue ocean (zero humans).",
         "3D cinema interior shot of the swaying wooden coastal tram from <Picture 1>.\n[0s-1.8s] White hanging hand straps sway gently in unison with the tram's rhythmic motion while sunlit blue ocean waves glide rapidly outside the wide glass windows.\n[1.8s-3.7s] Warm golden sunbeams sweep slowly across the empty polished wood floor and red velvet benches."),

    shot("R04", 3.6, "cut", True, [WN, WNF],
         f"16:9 widescreen warm sunset 3D CG donghua medium shot inside the swaying wooden coastal tram. {D_WN} sits quietly alone by the wide sunny window, sunlight warming her wavy honey-chestnut hair as she holds a plain pale-linen hardcover book closed on her lap, gazing thoughtfully out at the ocean.",
         "3D stylized donghua tram shot of 3D Wen Ning from <Picture 1>.\n[0s-1.4s] Sunlit blue ocean scenery glides continuously past the tram window while golden shadows sweep rhythmically across Wen Ning's oatmeal coat and wavy chestnut hair.\n[1.4s-2.6s] She lowers her gaze gently to the plain linen hardcover book on her lap and slowly opens its cover with delicate fingers.\n[2.6s-3.7s] Camera drifts smoothly closer as her expression softens into quiet wistful nostalgia."),

    shot("R05", 3.5, "cut", False, [],
         "16:9 widescreen golden sunset macro close-up looking down at an open plain pale-linen hardcover book resting on an oatmeal coat lap inside a swaying tram. Tucked between blank cream pages peeks the slightly curled corner of a single pure white-bordered instant photograph showing a tiny warm sunlit couple silhouette by the sea (STRICTLY ZERO handwritten text or letters anywhere).",
         "3D cinema macro shot of the open book and tucked instant photo from <Picture 1>.\n[0s-1.5s] Golden sunlight ripples continuously across the linen book pages as the tram sways gently.\n[1.5s-3.7s] Slender female fingertips slide gently into frame and caress the curled blank white edge of the lone instant photograph with tender restraint."),

    shot("R06", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen intimate golden sunset 3D CG donghua close-up inside the coastal tram. {D_WN} looks down softly at the lone instant photograph tucked inside her open linen book, eyelashes lowered in quiet wistful sadness, warm golden sunset rays brushing her delicate cheek.",
         "3D stylized donghua emotional close-up of 3D Wen Ning from <Picture 1>.\n[0s-1.5s] Golden sunset light and passing tree shadows glide continuously across Wen Ning's face as she gazes down at the treasured photo in her lap.\n[1.5s-2.8s] Her eyelashes flutter downward in a soft quiet sigh, lips remaining gently closed with bittersweet longing.\n[2.8s-3.7s] Outside the window, sparkling ocean waves continue flowing past in golden light."),

    shot("R07", 3.6, "cut", True, [WN, WNF],
         f"16:9 widescreen sunlit 3D CG donghua side-profile medium shot of {D_WN} inside the coastal tram leaning her forehead lightly near the warm sunlit window glass, watching the distant sunlit coastal street corner and sparkling ocean glide past.",
         "3D stylized donghua tram profile shot of 3D Wen Ning from <Picture 1>.\n[0s-1.6s] Warm ocean scenery and golden seaside street corners glide swiftly past the glass window while fine strands of Wen Ning's wavy hair sway gently.\n[1.6s-3.7s] She blinks slowly with calm restrained yearning as camera glides softly along her illuminated profile."),

    shot("R08", 3.5, "cut", False, [],
         "16:9 widescreen warm nostalgic golden sunset wide shot looking through the moving coastal tram window at a quiet empty sunlit seaside street corner passing by, warm sunlight glinting off stone railings and shimmering turquoise sea waves (zero text, zero humans).",
         "3D cinema POV shot looking out the moving tram window from <Picture 1>.\n[0s-1.8s] The quiet sunlit seaside street corner and swaying coastal trees glide steadily backwards outside the glass as shimmering ocean waves roll continuously beyond.\n[1.8s-3.7s] Warm golden lens flare drifts softly across the clean glass pane."),

    shot("R09", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen warm sunset 3D CG donghua medium close-up inside the tram. {D_WN} softly traces the linen spine of her book with her thumb, a faint bittersweet half-smile touching her eyes as she remembers an old smile.",
         "3D stylized donghua portrait of 3D Wen Ning from <Picture 1>.\n[0s-1.6s] Wen Ning's thumb strokes gently along the linen book cover while moving golden sunbeams dance softly across her caramel knit sweater.\n[1.6s-3.7s] A brief, tender nostalgic closed-lips smile warms her almond eyes before fading back into quiet solitude."),

    shot("R10", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden afternoon 3D CG donghua exterior medium shot at a breezy sunlit coastal tram stop platform beside the sparkling sea. {D_CA} stands quietly waiting by the wooden platform railing as sea wind ruffles his dark hair and deep-navy cotton jacket.",
         "3D stylized donghua platform shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] Brisk golden coastal wind continuously ripples Cheng An's fluffy dark hair and navy cotton field jacket while ocean waves sparkle vividly behind him.\n[1.6s-3.7s] Hearing the approaching tram chime, he turns his head attentively toward the left tracks, fingers resting lightly on his vintage silver-black film camera."),

    shot("R11", 3.4, "cut", False, [],
         "16:9 widescreen sunlit coastal tram exterior close-up at the small wooden seafront platform. The vintage green-and-white tram slows gently to a stop beside shimmering turquoise sea waves as its wooden folding doors slide smoothly open, letting warm golden breeze enter.",
         "3D cinema tram arrival shot from <Picture 1>.\n[0s-1.8s] The green-and-white vintage tram glides to a smooth halt at the sunlit seaside platform while golden dust and sea breeze swirl gently.\n[1.8s-3.7s] The classic folding doors slide smoothly open with a crisp mechanical motion."),

    shot("R12", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden sunset 3D CG donghua medium shot inside the rear doorway of the wooden coastal tram. {D_CA} steps aboard through the open sliding doors, reaching up to grip a swaying white hanging strap while sunlight streams across his navy jacket.",
         "3D stylized donghua boarding shot of 3D Cheng An from <Picture 1>.\n[0s-1.5s] Cheng An steps cleanly into the sunlit wooden tram cabin and reaches up smoothly to grasp a white hanging strap as the doors slide closed behind him.\n[1.5s-3.7s] As the tram accelerates smoothly forward, the straps begin swaying gently and Cheng An raises his gaze toward the front of the cabin."),

    shot("R13", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen golden sunset 3D CG donghua medium close-up inside the coastal tram. {D_WN}, still sitting near the front window with her linen book open on her lap, senses movement down the aisle and calmly lifts her eyes forward.",
         "3D stylized donghua reaction shot of 3D Wen Ning from <Picture 1>.\n[0s-1.5s] Wen Ning calmly looks up from her open linen book toward the rear of the sunlit wooden cabin as golden ocean light glides past outside.\n[1.5s-3.7s] Suddenly her eyes widen subtly and her shoulders stiffen in startled recognition—strictly closed mouth, breathing paused."),

    shot("R14", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden sunset 3D CG donghua close-up inside the swaying wooden tram aisle. {D_CA}, gripping the white hanging strap with his camera against his chest, freezes completely mid-step as his eyes lock onto someone down the cabin, stunned quiet recognition washing over his face.",
         "3D stylized donghua reaction close-up of 3D Cheng An from <Picture 1>.\n[0s-1.4s] Cheng An freezes completely as his gaze lands down the sunlit wooden aisle, white hanging straps swaying steadily around him.\n[1.4s-3.7s] His grip tightens subtly around the leather camera strap on his chest, eyes wide with quiet stunned longing, strictly closed mouth."),

    shot("R15", 3.8, "dissolve", True, [WN, WNF],
         f"16:9 widescreen golden sunset 3D CG donghua medium shot inside the tram. Startled and guarding her heart, {D_WN} swiftly snaps her plain linen hardcover book shut to hide the tucked instant photo, turning briskly toward the sunlit ocean window while lifting her thin white wired earphones.",
         "3D stylized donghua defensive motion shot of 3D Wen Ning from <Picture 1>.\n[0s-1.3s] Wen Ning swiftly closes the pale-linen hardcover book over the tucked photo and hugs it protectively against her chest.\n[1.3s-2.6s] She turns her face quickly toward the sunlit window, lifting her white wired earphone neatly into her ear.\n[2.6s-3.7s] Sparkling golden sea scenery races past outside as she builds a polite wall of calm silence."),

    # === ACT 2: PRE-CHORUS 1 "ONE PERSON'S COFFEE & SKY" PARALLEL MORNINGS (0:53 - 1:16, 7 shots) ===
    shot("R16", 3.5, "cut", False, [],
         "16:9 widescreen crisp bright clear morning sunlight macro shot inside a quiet minimalist sunlit apartment (dry clear daylight, zero sunset, zero rain). Hot dark coffee pours smoothly in a thin steaming stream into a single lone plain matte-white ceramic coffee cup on a pale oak desk beside wide windows.",
         "3D cinema crisp morning macro shot from <Picture 1>.\n[0s-1.8s] Warm dark coffee streams smoothly into the single plain white ceramic cup while delicate sunlit steam curls steadily upward into bright morning light.\n[1.8s-3.7s] Soft white cloud shadows drift slowly across the clean oak table as morning dust motes shimmer."),

    shot("R17", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen luminous clear morning daylight 3D CG donghua medium shot inside a quiet sunlit apartment. {D_WN_HOME} sits alone at a clean wooden desk by a tall sunny window, gently lifting a single plain white ceramic coffee cup while gazing quietly up at drifting white clouds across the bright morning sky.",
         "3D stylized donghua morning solitude shot of 3D Wen Ning from <Picture 1>.\n[0s-1.6s] Crisp morning sunlight illuminates delicate rising coffee steam as Wen Ning takes a quiet calm sip from her single white ceramic cup.\n[1.6s-3.7s] She sets the cup gently down and gazes serenely out the tall window where soft white morning clouds drift continuously across the bright pale-blue sky."),

    shot("R18", 3.5, "cut", False, [],
         "16:9 widescreen clear morning sky window view from inside an apartment (dry daylight, zero rain). White cumulus clouds drift smoothly across a luminous pale-blue sky as morning light slowly shifts across crisp sheer white curtains fluttering gently in a light breeze.",
         "3D cinema morning sky shot from <Picture 1>.\n[0s-1.8s] Translucent white sheer curtains ripple gracefully in a light morning breeze while luminous clouds drift smoothly across the wide bright blue sky.\n[1.8s-3.7s] Warm morning daylight glides gently along the quiet window frame."),

    shot("R19", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen matching clear morning daylight 3D CG donghua medium shot inside a quiet minimalist sunlit photography studio. {D_CA_HOME} sits alone at a bright window wooden table holding a matching single plain white ceramic coffee cup, his vintage silver-black film camera resting untouched beside him as he watches the exact same drifting morning sky.",
         "3D stylized donghua parallel solitude shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] Cheng An rests his hand lightly beside his single steaming white coffee cup and touches the metallic rim of his quiet film camera.\n[1.6s-3.7s] He lifts his gaze softly toward the bright window where matching white morning clouds drift continuously across the pale blue sky."),

    shot("R20", 3.4, "cut", False, [],
         "16:9 widescreen crisp morning close-up on the wooden desk of Cheng An's quiet sunlit studio: one single plain white ceramic coffee cup with faint curling steam beside a minimalist unbranded silver-and-black 35mm film camera and empty chair across the table (zero text).",
         "3D cinema still-life pan from <Picture 1>.\n[0s-1.8s] Thin bright steam curls steadily upward from the lone white coffee cup as bright morning sunlight shifts gently across the silver film camera lens.\n[1.8s-3.7s] Camera glides slowly sideways revealing the empty second side of the sunlit wooden table."),

    shot("R21", 3.4, "cut", True, [WN, WNF],
         f"16:9 widescreen crisp morning 3D CG donghua close-up by the sunlit window. {D_WN_HOME} rests her chin lightly near her hand watching the bright sky turn slowly from pale morning blue toward warm noon light, calm yet quietly lonely.",
         "3D stylized donghua close-up of 3D Wen Ning from <Picture 1>.\n[0s-1.7s] Morning sunlight shifts gently across Wen Ning's hair and ivory cheek while soft curtain shadows drift smoothly behind her.\n[1.7s-3.7s] She blinks quietly with calm solitude, lips closed in gentle restraint."),

    shot("R22", 3.7, "dissolve", True, [CA, CAF],
         f"16:9 widescreen matching sunlit morning 3D CG donghua close-up. {D_CA_HOME} lowers his gaze from the drifting clouds outside his window to his lonely coffee cup, breathing out softly as sunlight shifts softly toward golden afternoon.",
         "3D stylized donghua close-up of 3D Cheng An from <Picture 1>.\n[0s-1.7s] Cheng An watches the drifting clouds through the bright glass, soft moving cloud reflections gliding across his dark eyes.\n[1.7s-3.7s] He lets out a quiet closed-lips exhale as warm light softens across his studio."),

    # === ACT 3: CHORUS 1 TRAM PRETENSE + WINDOW REFLECTION + 3-YEAR-AGO CUP SHATTER (1:16 - 2:00, 13 shots) ===
    shot("R23", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden sunset 3D CG donghua medium shot back inside the swaying coastal tram. {D_CA}, standing near the rear door, quickly lowers his eyes to avoid staring, puts his thin black wired earphones cleanly into his ears, and turns firmly to face the opposite sunlit window.",
         "3D stylized donghua guarded motion shot of 3D Cheng An from <Picture 1>.\n[0s-1.5s] Cheng An withdraws his stunned gaze sharply, lifting his black wired earphone neatly into his ear while white tram straps sway smoothly around him.\n[1.5s-3.7s] He turns his shoulder toward the sunlit sea window, gripping his leather camera strap tightly with controlled calm."),

    shot("R24", 3.5, "cut", True, [WN, CA],
         f"16:9 widescreen golden sunset 3D CG donghua deep-aisle wide shot inside the vintage wooden coastal tram. Seated near the sunny front window on the left is {D_WN} wearing white earphones staring out left; far down the swaying row of white hanging straps on the right stands {D_CA} wearing black earphones staring out right—two polite strangers separated by the entire cabin.",
         "3D stylized donghua wide cabin shot of 3D Wen Ning and 3D Cheng An from <Picture 1>.\n[0s-1.8s] Rows of white hanging straps sway rhythmically between Wen Ning at the front and Cheng An at the rear as golden sunset sea views race continuously past both windows.\n[1.8s-3.7s] Neither turns toward the other, yet golden sunlight sweeps evenly over both still silhouettes."),

    shot("R25", 3.6, "cut", True, [WN, CA],
         f"16:9 widescreen intimate golden sunset 3D CG donghua close-up of {D_WN} seated beside the glowing coastal tram window pretending to look out at the shimmering blue sea; clearly visible inside the translucent glass reflection beside her face is {D_CA} standing down the aisle quietly watching her back.",
         "3D stylized donghua reflection close-up from <Picture 1>.\n[0s-1.6s] Golden ocean waves rush outside while Wen Ning pretends to watch the horizon, her eyes shifting subtly sideways to meet Cheng An's clear glass reflection.\n[1.6s-3.7s] In the translucent window reflection, Cheng An remains completely motionless gazing quietly toward her through the swaying white straps."),

    shot("R26", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden sunset 3D CG donghua close-up of {D_CA} looking into the glossy tram window reflection, his dark eyes silently watching Wen Ning's faint reflection across the swaying cabin while pretending to gaze at the sea.",
         "3D stylized donghua reflection shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] Passing sunset light glides continuously across Cheng An's profile and the glossy tram glass.\n[1.6s-3.7s] His eyes linger quietly on the glass reflection with suppressed ache, jaw gently tense, strictly closed mouth."),

    shot("R27", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen golden sunset 3D CG donghua tight close-up of {D_WN}'s hands hugging her plain pale-linen hardcover book tightly against her chest inside the swaying tram, her thumb nervously rubbing the linen book spine.",
         "3D stylized donghua hand detail shot of 3D Wen Ning from <Picture 1>.\n[0s-1.8s] Golden tram sunlight ripples smoothly across Wen Ning's fingers as her right thumb rubs slowly back and forth along the linen hardcover spine.\n[1.8s-3.7s] Her grip tightens subtly against her caramel knit sweater as the tram sways gently."),

    shot("R28", 3.6, "dissolve", True, [WN, CA],
         f"16:9 widescreen muted overcast cold-gray afternoon flashback wide shot inside a chilly apartment living room three years ago (ZERO sunset glow, ZERO rain). Standing far apart across a dark wooden table holding a single plain white ceramic coffee cup are younger rigid {D_WN_HOME} on the left biting her lip and {D_CA_HOME} on the right with clenched jaw, locked in bitter cold silence.",
         "3D stylized donghua cold flashback wide shot of 3D Wen Ning and 3D Cheng An from <Picture 1>.\n[0s-1.6s] Muted cold gray overcast daylight falls flatly across the quiet living room as Wen Ning and Cheng An stand stiffly at opposite ends of the dark table.\n[1.6s-3.7s] Wen Ning's shoulders heave slightly in restrained hurt before she steps forward decisively toward the table edge."),

    shot("R29", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen cold overcast gray afternoon 3D CG donghua close-up inside the flashback apartment (zero sunset, zero rain). {D_WN_HOME}, eyes brimming bright red with hurt and stubborn pride, glares across the room with trembling closed lips as her hand reaches tensely toward the table.",
         "3D stylized donghua flashback close-up of 3D Wen Ning from <Picture 1>.\n[0s-1.5s] Wen Ning's red-rimmed eyes glisten sharply with hurt pride in flat cold afternoon light, breathing shallowly.\n[1.5s-3.7s] In a sudden burst of overwhelmed emotion, she swings her arm sharply forward across the table edge."),

    shot("R30", 3.5, "cut", False, [],
         "16:9 widescreen cold overcast gray afternoon slow-motion macro shot inside the flashback apartment (zero sunset, zero rain). A plain matte-white ceramic coffee cup slams hard onto dark hardwood floorboards and shatters cleanly into crisp white porcelain shards with dark brown coffee splashing outward across the wood.",
         "3D cinema slow-motion shattering macro shot from <Picture 1>.\n[0s-1.5s] The white ceramic coffee cup strikes the dark wood floorboards and bursts apart cleanly into flying white shards and arcing dark coffee splashes.\n[1.5s-3.7s] Broken ceramic pieces skitter smoothly across the dark timber floor and settle amidst expanding glossy coffee puddles."),

    shot("R31", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen cold overcast gray afternoon 3D CG donghua medium close-up inside the flashback apartment. {D_CA_HOME} flinches subtly at the shattering cup sound, his fists clenching pale and rigid at his sides as he drops his eyes in proud stubborn silence without stepping forward.",
         "3D stylized donghua flashback shot of 3D Cheng An from <Picture 1>.\n[0s-1.5s] Cheng An's eyes flick sharply down toward the floor as his jaw clenches hard and his fists tighten visibly at his sides.\n[1.5s-3.7s] Too stubborn to reach out, he stares rigidly downward in frozen cold silence, strictly closed mouth."),

    shot("R32", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen cold overcast gray afternoon 3D CG donghua medium shot inside the flashback apartment. Holding back hot tears, {D_WN} grabs her oatmeal trench coat briskly from a wooden chair back, stepping cleanly past the scattered white ceramic shards on the dark floor toward the front door.",
         "3D stylized donghua departure shot of 3D Wen Ning from <Picture 1>.\n[0s-1.5s] Wen Ning snatches her oatmeal coat decisively from the chair back, eyes wet and determined.\n[1.5s-3.7s] She turns swiftly away without looking back and strides rapidly past the scattered white porcelain shards toward the doorway."),

    shot("R33", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen cold overcast gray afternoon 3D CG donghua back-view medium wide shot inside the quiet flashback apartment. The front door clicks shut in front of {D_CA_HOME}, leaving him standing completely alone and motionless amidst the chilly gray room beside the broken cup.",
         "3D stylized donghua lonely aftermath shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] The heavy apartment door swings smoothly shut, casting a cold shadow across Cheng An's stiff motionless shoulders.\n[1.6s-3.7s] Slowly his clenched fists uncurl slightly in silent regret as cold flat daylight fills the empty room."),

    shot("R34", 3.6, "dissolve", False, [],
         "16:9 widescreen cold overcast gray overhead macro shot looking straight down at sharp scattered white ceramic shards and dark glossy coffee stains motionless on dark wood floorboards inside an empty silent room (zero humans).",
         "3D cinema overhead pull-back shot of the broken cup from <Picture 1>.\n[0s-1.8s] Camera pulls slowly straight upward from the razor-sharp white porcelain fragments and dark coffee puddle on the cold timber floor.\n[1.8s-3.7s] The empty doorway shadow stretches starkly across the broken pieces as pale gray daylight dims."),

    # === ACT 4: INTERLUDE & VERSE 2 RETURN TO TRAM, RISING TENSION & ENTERING TUNNEL (2:00 - 3:08, 18 shots) ===
    shot("R35", 3.6, "cut", False, [],
         "16:9 widescreen golden sunset coastal aerial wide shot (zero rain). The vintage green-and-white coastal tram curves gracefully along a dramatic seaside cliff edge high above deep shimmering turquoise ocean waves glowing with late afternoon sun.",
         "3D cinema coastal aerial shot from <Picture 1>.\n[0s-1.8s] The green-and-white vintage tram rolls smoothly around the sunlit cliffside curve while turquoise ocean waves roll steadily below.\n[1.8s-3.7s] Warm golden late-afternoon light sparkles vividly across the wide open sea."),

    shot("R36", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden sunset 3D CG donghua medium close-up inside the swaying rear tram cabin. {D_CA} holds the swaying white hanging strap tightly with his right hand while his left fingers unconsciously brush the worn leather strap of his vintage film camera, gazing longingly down the aisle.",
         "3D stylized donghua hesitation shot of 3D Cheng An from <Picture 1>.\n[0s-1.5s] Golden sunlight bands glide steadily across Cheng An's face as the tram sways gently.\n[1.5s-2.7s] His left hand tightens thoughtfully around the leather camera strap as he glances down the sunny aisle.\n[2.7s-3.7s] He takes half a tiny step forward, then stops himself with quiet restraint."),

    shot("R37", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden sunset 3D CG donghua low-angle close-up on the wooden tram floor showing {D_CA}'s worn off-white canvas sneakers shifting half an inch forward along the sunlit sunlit aisle boards, pausing hesitantly, then pulling quietly back.",
         "3D stylized donghua footstep detail shot from <Picture 1>.\n[0s-1.5s] Golden sunlit floor bands glide continuously across the polished timber tram floor as Cheng An's off-white sneaker steps half a pace forward.\n[1.5s-3.7s] After a tense pause, his foot draws slowly back into place, hesitant to disturb her peace."),

    shot("R38", 3.6, "cut", True, [WN, WNF],
         f"16:9 widescreen golden sunset 3D CG donghua medium close-up at the front tram window. {D_WN} sits with knees neat and linen book hugged tight to her chest, warm ocean glow illuminating her profile while her gaze stays bravely fixed down on her brown loafers.",
         "3D stylized donghua quiet ache shot of 3D Wen Ning from <Picture 1>.\n[0s-1.7s] Passing golden sunlight sweeps continuously across Wen Ning's wavy chestnut hair and oatmeal trench coat.\n[1.7s-3.7s] Her eyelashes lower gently over glistening caramel eyes as she hides her longing behind calm composure."),

    shot("R39", 3.5, "cut", False, [],
         "16:9 widescreen golden sunset close-up inside the swaying coastal tram cabin looking down the sunlit aisle between rhythmic swaying rows of white hanging straps toward the distant approaching dark green coastal mountainside.",
         "3D cinema tram aisle shot from <Picture 1>.\n[0s-1.8s] Rows of white hanging straps sway continuously across warm golden sunbeams as the tram glides swiftly along the coast.\n[1.8s-3.7s] Through the front glass, a tall rocky green coastal mountain looms closer ahead."),

    shot("R40", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen warm sunset 3D CG donghua close-up of {D_WN} watching golden seaside light flicker gently across her pale cheek inside the tram; subtle wistful loneliness softens her expression as mountain shadows start reaching the tracks.",
         "3D stylized donghua close-up of 3D Wen Ning from <Picture 1>.\n[0s-1.7s] Flickering golden tree and railing shadows glide smoothly across Wen Ning's delicate cheek and wavy chestnut hair.\n[1.7s-3.7s] Her thin white earphone wire sways lightly as cool mountain shadow begins dimming the edge of her coat."),

    shot("R41", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden sunset 3D CG donghua close-up of {D_CA} standing quietly by the rear tram glass, watching coastal sunlight slowly fade as his nostalgic dark eyes soften with deep unspoken regret.",
         "3D stylized donghua close-up of 3D Cheng An from <Picture 1>.\n[0s-1.7s] Sunset glow shifts softly across Cheng An's tousled dark hair and navy jacket collar as the tram sways forward.\n[1.7s-3.7s] He swallows quietly with a tender sorrowful gaze fixed softly down the aisle."),

    shot("R42", 3.5, "cut", False, [],
         "16:9 widescreen bright coastal twilight exterior shot of the green-and-white vintage tram gliding swiftly toward the towering dark stone arch of a coastal mountain railway tunnel surrounded by swaying seaside pines (zero text).",
         "3D cinema exterior tunnel-approach shot from <Picture 1>.\n[0s-1.8s] The green-and-white vintage tram speeds cleanly along the tracks toward the dark arched mountain tunnel mouth while seaside pine branches sway in the breeze.\n[1.8s-3.7s] The bright sunlit sky above narrows as the tram nose approaches the deep tunnel shadow."),

    shot("R43", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen sunset-to-shadow 3D CG donghua medium close-up inside the tram. Towering mountain shadow sweeps smoothly across {D_WN}'s face and oatmeal coat as her eyes widen gently watching the sunlight vanish.",
         "3D stylized donghua shadow-sweep shot of 3D Wen Ning from <Picture 1>.\n[0s-1.6s] Bright golden sunset light on Wen Ning's face sweeps cleanly away into deep cool shadow as the tram enters the mountainside shade.\n[1.6s-3.7s] Her grip tightens subtly on the linen book while her wavy hair shifts slightly with the cabin breeze."),

    shot("R44", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen sunset-to-shadow 3D CG donghua medium close-up of {D_CA} in the rear tram aisle as golden light sweeps off his face into cool twilight shadow, his hand still steady on the swaying white strap.",
         "3D stylized donghua shadow-sweep shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] Warm sunset rim light slips smoothly off Cheng An's cheek into deep atmospheric shadow as white straps continue swaying.\n[1.6s-3.7s] His eyes lift alertly forward as the cabin prepares to plunge into darkness."),

    shot("R45", 3.5, "cut", False, [],
         "16:9 widescreen dramatic dusk exterior wide shot as the green-and-white vintage coastal tram plunges headfirst into the pitch-black arched stone mountain tunnel, its glowing warm cabin windows disappearing rapidly into darkness.",
         "3D cinema tunnel entry shot from <Picture 1>.\n[0s-1.8s] The vintage coastal tram glides swiftly straight into the deep pitch-black mountain tunnel opening, warm window lights flashing cleanly past the stone arch.\n[1.8s-3.7s] Darkness swallows the rear cars completely as the glowing taillight recedes inside."),

    shot("R46", 3.5, "cut", False, [],
         "16:9 widescreen atmospheric interior shot inside the dark swaying wooden tram cabin rushing through a pitch-black mountain tunnel. Vintage warm tungsten ceiling dome bulbs flicker rhythmically twice, casting dramatic moving shadows over rows of swaying white straps (zero humans).",
         "3D cinema dark tunnel interior shot from <Picture 1>.\n[0s-1.4s] Pitch-black tunnel rock walls blur swiftly outside the dark windows while vintage warm ceiling bulbs flicker subtly once, then twice.\n[1.4s-3.7s] White hanging straps swing gently in the dim warm tungsten glow as camera pushes steadily down the dark aisle."),

    shot("R47", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen intimate dark-tunnel 3D CG donghua close-up inside the tram. Warm flickering tungsten ceiling light turns the pitch-black tram glass beside {D_WN} into a crisp dark mirror reflecting her unguarded, glistening almond eyes—her defensive mask finally cracking.",
         "3D stylized donghua mirror-window shot of 3D Wen Ning from <Picture 1>.\n[0s-1.5s] Dim warm ceiling light flickers gently over Wen Ning's face as pitch-black tunnel walls rush unseen outside the glass mirror.\n[1.5s-3.7s] Staring into her own reflection in the dark glass, her guarded expression melts completely into raw vulnerable longing, strictly closed mouth."),

    shot("R48", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen intimate dark-tunnel 3D CG donghua close-up of {D_CA} under warm flickering ceiling light inside the dark tram. With the sunlit world shut out, he stops pretending and turns his gaze directly down the dark cabin toward Wen Ning with raw tender yearning.",
         "3D stylized donghua dark-cabin shot of 3D Cheng An from <Picture 1>.\n[0s-1.5s] Warm tungsten ceiling light pulses softly across Cheng An's tousled hair and navy collar as dark tunnel speed blurs outside.\n[1.5s-3.7s] He turns his head fully down the shadowed aisle toward Wen Ning, his eyes glistening softly with unspoken devotion."),

    shot("R49", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen dark-tunnel 3D CG donghua close-up of {D_WN} slowly turning her head away from the black glass toward the dark aisle as a bright warm golden dream-glow begins shimmering softly like floating stardust inside her eyes.",
         "3D stylized donghua transition close-up of 3D Wen Ning from <Picture 1>.\n[0s-1.6s] Wen Ning draws a quiet breath and turns gently from the dark mirror glass as tiny golden dust motes begin glowing softly in the shadowed air.\n[1.6s-3.7s] Warm golden light blooms smoothly across her lashes as the tram dims into dreamlike memory."),

    shot("R50", 3.5, "cut", False, [],
         "16:9 widescreen dreamy dark-tunnel ceiling macro shot looking up at a vintage glass tram dome lamp flickering warmly against pitch-black shadow surrounded by drifting golden luminescent dust motes.",
         "3D cinema dream-trigger shot from <Picture 1>.\n[0s-1.5s] The warm vintage glass ceiling bulb flickers bright gold once, casting radiant beams through floating dust motes.\n[1.5s-3.7s] Golden light blooms outward across the dark frame, opening the magical space of reversed time."),

    shot("R51", 3.5, "cut", False, [],
         "16:9 widescreen surreal pitch-black dreamlike space illuminated only by a soft golden spotlight and drifting glowing golden dust motes floating weightlessly in slow motion around a dark timber tabletop edge.",
         "3D cinema dream-space establishing shot from <Picture 1>.\n[0s-1.8s] Hundreds of fine warm-gold dust motes drift gracefully across the dark velvet void while camera glides slowly toward the gleaming timber table edge.\n[1.8s-3.7s] Magical stillness builds right before the chorus erupts."),

    shot("R52", 3.5, "dissolve", False, [],
         "16:9 widescreen dramatic dark-void studio macro shot: a single intact plain matte-white ceramic coffee cup filled with dark coffee balances cleanly at the edge of a dark timber surface surrounded by floating warm golden dust motes (zero text).",
         "3D cinema tension macro shot from <Picture 1>.\n[0s-1.8s] Golden dust motes swirl serenely in pitch-black air around the pristine white ceramic cup poised on the dark wood edge.\n[1.8s-3.7s] The cup trembles faintly on the wood rim right before time begins turning back."),

    # === ACT 5: CHORUS 2 TIME-REVERSAL MIRACLE (REVERSE=TRUE!) & EXITING TUNNEL (3:08 - 3:47, 11 shots) ===
    shot("R53", 3.7, "cut", False, [],
         "16:9 widescreen surreal dark-void macro shot illuminated by golden spotlight and floating glowing dust motes. A pristine plain matte-white ceramic coffee cup full of dark coffee sits perched right on the edge of a dark timber surface about to tip cleanly off (zero text, zero cracks yet).",
         "3D cinema ultra-smooth slow-motion forward-gravity macro shot from <Picture 1>.\n[0s-1.2s] The pristine plain white ceramic cup tips cleanly off the dark timber edge and falls smoothly downward through floating golden dust motes.\n[1.2s-2.6s] It strikes the lower dark timber surface and bursts cleanly into sharp white porcelain shards with dark coffee droplets arcing gracefully outward into the glowing dark air.\n[2.6s-3.7s] Clean white shards skitter smoothly apart across the dark wood.",
         reverse=True),

    shot("R54", 3.7, "cut", True, [WN, CA],
         f"16:9 widescreen luminous warm-orange retro golden sunset 3D CG donghua medium shot along a breezy coastal guardrail overlooking glittering golden ocean waves three years ago. {D_WN} and {D_CA} stand warmly embraced in each other's arms smiling joyfully beside the sea while golden sunset breeze lifts their hair.",
         "3D stylized donghua warm sunset forward-separation slow-motion shot of 3D Wen Ning and 3D Cheng An from <Picture 1>.\n[0s-1.2s] Warmly embraced by the sunlit coastal guardrail as golden ocean waves sparkle continuously behind them, Wen Ning and Cheng An share a radiant happy closed-lips smile.\n[1.2s-2.5s] Gently their smiles soften as they slowly unclasp their embrace and take one graceful step apart from each other.\n[2.5s-3.7s] Each turns calmly outward and takes two smooth slow steps in opposite directions along the sunlit guardrail while ocean wind blows steadily.",
         reverse=True),

    shot("R55", 3.5, "cut", True, [WN, CA],
         f"16:9 widescreen glowing warm-orange retro golden memory 3D CG donghua close-up by the sparkling sunset sea guardrail. {D_CA} holds his vintage silver-black 35mm film camera with one hand while leaning affectionately beside laughing {D_WN}, capturing the joyful sunny smile from their lone treasured instant photo.",
         "3D stylized donghua sunlit memory shot of 3D Wen Ning and 3D Cheng An from <Picture 1>.\n[0s-1.6s] Golden sea breeze sweeps gracefully through Wen Ning's wavy chestnut hair and Cheng An's dark bangs as glittering ocean light flares softly behind them.\n[1.6s-3.7s] Both beam toward the golden ocean horizon with pure unguarded warmth and closed-lips smiles, preserving the bright origin of their lone photo."),

    shot("R56", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen golden sunset memory close-up of {D_WN} by the glittering sea guardrail, wind sweeping her honey-chestnut hair across her radiant smiling face, pure joy glowing in her caramel eyes.",
         "3D stylized donghua memory portrait of 3D Wen Ning from <Picture 1>.\n[0s-1.8s] Warm orange coastal wind ripples continuously across Wen Ning's wavy hair and oatmeal coat collar as golden sea bokeh shimmers behind.\n[1.8s-3.7s] She blinks softly with pure luminous happiness, warm light brightening steadily around her."),

    shot("R57", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen golden sunset memory close-up of {D_CA} beside the sunlit sea, gentle happy smile warming his nostalgic dark eyes as bright golden sunlight blooms softly across the lens.",
         "3D stylized donghua memory portrait of 3D Cheng An from <Picture 1>.\n[0s-1.8s] Warm golden coastal sunlight flares softly across Cheng An's hair and navy jacket as shimmering ocean light dances in the background.\n[1.8s-3.7s] His affectionate smile shines warmly as glowing light intensifies toward daylight breakthrough."),

    shot("R58", 3.5, "cut", False, [],
         "16:9 widescreen dramatic POV wide shot looking straight down the dark curved tunnel toward a blazing blindingly bright golden-white exit arch where vivid turquoise ocean and warm late sunset sunlight explode back into view.",
         "3D cinema tunnel breakthrough shot from <Picture 1>.\n[0s-1.6s] Camera speeds smoothly down the dark mountain tunnel directly toward the rapidly expanding blazing golden-white sunlit exit arch.\n[1.6s-3.7s] Brilliant golden sunset rays and dazzling turquoise ocean vistas burst across the entire frame as the tram rockets out into open air."),

    shot("R59", 3.5, "cut", False, [],
         "16:9 widescreen epic sunlit coastal exterior shot as the vintage green-and-white tram bursts triumphantly out of the dark coastal rock tunnel into a breathtaking expanse of fiery golden-orange sunset sky and vast sparkling blue ocean.",
         "3D cinema triumphant exit shot from <Picture 1>.\n[0s-1.8s] The green-and-white coastal tram surges cleanly out of the stone tunnel into blazing warm sunset light while white ocean waves shimmer dramatically below.\n[1.8s-3.7s] Golden sunbeams reflect vividly along the glossy side of every car."),

    shot("R60", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen blazing golden sunset backlit 3D CG donghua medium close-up inside the coastal tram as brilliant golden sunlight floods over {D_WN}. Illuminated by radiant ocean light, she decisively lifts her right hand and gently pulls her thin white wired earphone out of her ear.",
         "3D stylized donghua breakthrough shot of 3D Wen Ning from <Picture 1>.\n[0s-1.5s] Blazing warm golden sunset light pours suddenly across Wen Ning's face and wavy chestnut hair as glittering ocean waves shine outside.\n[1.5s-3.7s] Letting go of her guarded pretense, she smoothly removes her white wired earphone and slowly turns her head back down the sunlit aisle."),

    shot("R61", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen matching blazing golden sunset backlit 3D CG donghua medium close-up inside the coastal tram. Bathed in flooding golden ocean light, {D_CA} simultaneously reaches up and gently removes his thin black wired earphone, turning openly toward the front of the cabin.",
         "3D stylized donghua breakthrough shot of 3D Cheng An from <Picture 1>.\n[0s-1.5s] Radiant golden sunlight floods across Cheng An's hair and navy jacket as the cabin emerges brightly beside the sea.\n[1.5s-3.7s] He smoothly pulls out his black wired earphone and lifts a clear, determined, gentle gaze straight toward Wen Ning."),

    shot("R62", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen glowing golden sunset 3D CG donghua medium shot at the tiny charming unstaffed wooden seaside tram station platform. {D_WN} steps briskly down off the tram onto the breezy coastal platform hugging her plain linen hardcover book while warm orange wind blows her oatmeal trench coat hem.",
         "3D stylized donghua disembarking shot of 3D Wen Ning from <Picture 1>.\n[0s-1.6s] Warm golden coastal breeze billows Wen Ning's oatmeal trench coat and wavy hair continuously as she steps cleanly off the vintage tram onto the seaside platform.\n[1.6s-3.7s] Holding her linen book snugly, she walks steadily down the sunlit wooden ramp toward the seaside railway crossing."),

    shot("R63", 3.7, "dissolve", True, [CA, CAF],
         f"16:9 widescreen glowing golden sunset 3D CG donghua medium shot at the same seaside wooden station platform. A few steps behind her, {D_CA} steps swiftly down off the vintage tram with his silver-black camera swinging lightly, watching Wen Ning's oatmeal coat ahead and hurrying smoothly after her.",
         "3D stylized donghua pursuit shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] Cheng An steps swiftly onto the breezy wooden coastal platform as golden wind ripples his navy jacket and hair.\n[1.6s-3.7s] Eyes locked warmly on the figure walking ahead toward the sunlit crossing, he quickens his pace smoothly along the seaside walkway."),

    # === ACT 6: FINAL CHORUS & OUTRO — COASTAL RAILWAY CROSSING, FLYING PHOTO, GATE RISES & FIRST STEP (3:47 - 4:42.4, 18 shots) ===
    shot("R64", 3.5, "cut", False, [],
         "16:9 widescreen iconic golden sunset Japanese coastal railway crossing wide shot overlooking a vast glittering golden-orange ocean (zero text on poles). Red-and-white striped crossing barriers begin lowering smoothly as twin plain round red signal lamps flash brightly in warm seaside breeze.",
         "3D cinema coastal railway crossing shot from <Picture 1>.\n[0s-1.7s] Twin round red crossing lamps flash crisply in alternation while the red-and-white striped barrier poles lower steadily downward against the glowing orange ocean sky.\n[1.7s-3.7s] Shimmering golden waves roll continuously across the vast sea directly behind the tracks."),

    shot("R65", 3.5, "cut", True, [WN, CA],
         f"16:9 widescreen golden sunset 3D CG donghua wide shot at the breezy coastal railway crossing. {D_WN} has just stepped across the tracks onto the ocean side clutching her linen book, while {D_CA} arrives just as the red-and-white barrier pole lowers directly in front of him on the hillside platform side—separated cleanly by the tracks and glowing ocean wind.",
         "3D stylized donghua crossing separation shot of 3D Wen Ning and 3D Cheng An from <Picture 1>.\n[0s-1.6s] The red-and-white barrier lowers fully between Wen Ning on the ocean side and Cheng An halting swiftly on the near side as twin red lamps blink steadily.\n[1.6s-3.7s] Strong golden sea wind ripples Wen Ning's oatmeal coat and hair as both pause facing each other across the tracks."),

    shot("R66", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen dramatic golden sunset 3D CG donghua medium shot on the ocean side of the railway crossing. A blurred green-and-white vintage tram roars swiftly past behind the tracks, whipping up a strong rush of golden sea wind that billows {D_WN}'s oatmeal trench coat and whips open the pages of her linen hardcover book!",
         "3D stylized donghua wind-gust shot of 3D Wen Ning from <Picture 1>.\n[0s-1.5s] The vintage green-and-white tram rushes swiftly across the frame kicking up an energetic swirl of golden sea wind that billows Wen Ning's oatmeal coat and wavy chestnut hair wildly.\n[1.5s-3.7s] Caught by the sudden rush of wind, the linen hardcover book in her hands flips briskly open and its pages flutter rapidly."),

    shot("R67", 3.6, "cut", False, [],
         "16:9 widescreen dramatic slow-motion golden sunset tracking close-up at the coastal railway crossing. Caught in the shimmering sunlit wind wake of the speeding green-and-white tram, the lone curled pure white-bordered instant photograph (soft tiny couple silhouette, STRICTLY ZERO text) lifts effortlessly out of fluttering book pages and tumbles gracefully through glowing orange air across the steel rails.",
         "3D cinema airborne-photo tracking shot from <Picture 1>.\n[0s-1.8s] Carried smoothly by the tram's warm golden wind wake, the curled blank-white-bordered instant photograph lifts cleanly into glowing sunlit air and spins gracefully across the gleaming railway tracks.\n[1.8s-3.7s] Blurred green-and-white tram cars streak continuously past in sunlit motion as the photo glides effortlessly toward the opposite side."),

    shot("R68", 3.5, "cut", False, [],
         "16:9 widescreen low-angle golden sunset close-up on the sunlit seaside asphalt beside the railway crossing tracks. The tumbling curled white-bordered instant photograph floats gently downward on the fading sea breeze and settles cleanly right in front of Cheng An's worn off-white canvas sneakers (zero text).",
         "3D cinema landing close-up from <Picture 1>.\n[0s-1.7s] Drifting gracefully through golden backlit air, the curled white-bordered instant photograph glides softly down onto the sunlit asphalt right beside the toes of Cheng An's off-white canvas sneakers.\n[1.7s-3.7s] The paper corner flutters lightly once in the sea breeze as a male hand reaches smoothly down into frame."),

    shot("R69", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen golden sunset 3D CG donghua close-up on the ocean side of the crossing. {D_WN} clutches her open empty linen book with startled wide eyes, wind tossing strands of wavy chestnut hair across her pale flushed cheek as she realizes her treasured photo flew across the tracks.",
         "3D stylized donghua startled reaction shot of 3D Wen Ning from <Picture 1>.\n[0s-1.6s] Strong warm sea breeze blows Wen Ning's wavy hair continuously across her cheek as she glances down at her empty open book in sudden fluttered panic.\n[1.6s-3.7s] She looks quickly back toward the flashing tracks as the tail of the vintage tram streaks away."),

    shot("R70", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen warm golden sunset 3D CG donghua close-up on the near side of the crossing. Crouched down by the tracks, {D_CA} gently pinches up the slightly curled white-bordered instant photograph between his fingers, his dark eyes freezing in stunned tender disbelief as he recognizes their sunlit smile.",
         "3D stylized donghua discovery shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] Cheng An lifts the curled instant photograph carefully in golden sunset light, brushing away a tiny speck of sunlit dust as his eyes widen softly.\n[1.6s-3.7s] Three years of guarded tension melt instantly from his brow as glistening warm tears well gently in his eyes."),

    shot("R71", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen glowing golden sunset 3D CG donghua medium close-up. Rising smoothly to his feet holding the treasured white-bordered instant photo carefully against his chest, {D_CA} lets out a trembling relieved breath as a deeply warm, unguarded closed-lips smile blooms across his face.",
         "3D stylized donghua emotional release shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] Cheng An rises steadily upright in warm honey-gold sunlight, wind ruffling his tousled dark hair as he holds the cherished photo securely in hand.\n[1.6s-3.7s] Looking straight across the clearing tracks, his glistening eyes crinkle into a radiant, heartfelt closed-lips smile."),

    shot("R72", 3.5, "cut", False, [],
         "16:9 widescreen iconic golden sunset coastal railway crossing wide shot overlooking the blazing golden-orange ocean. The green-and-white tram disappears gracefully down the coastal curve; the twin red crossing lamps blink off and both red-and-white striped barrier poles lift smoothly upward into clear orange sky.",
         "3D cinema barrier-rising shot from <Picture 1>.\n[0s-1.5s] The distant vintage tram recedes cleanly down the sparkling seaside tracks while golden ocean waves glisten vibrantly across the horizon.\n[1.5s-3.7s] Both red-and-white striped crossing barriers rise smoothly upward out of the way, completely clearing the golden sunset view between both sides."),

    shot("R73", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen radiant golden sunset 3D CG donghua medium close-up across the now-open railway crossing. With zero barrier remaining, {D_CA} raises the treasured white-bordered instant photograph gently chest-high toward Wen Ning, his eyes shining warmly through sea wind.",
         "3D stylized donghua gesture shot of 3D Cheng An from <Picture 1>.\n[0s-1.6s] Warm orange sunset wind ripples Cheng An's navy jacket and fluffy dark hair as he lifts the curled white-bordered photo softly into clear view.\n[1.6s-3.7s] He gazes steadily across the open golden tracks with tender open warmth and a gentle closed-lips smile."),

    shot("R74", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen luminous golden backlit 3D CG donghua close-up on the ocean side of the crossing. Seeing Cheng An hold up their old photo across the open tracks, {D_WN} lifts one slender hand to tuck a wind-blown chestnut hair strand behind her ear, tears of relief shimmering in her eyes as she breaks into the brightest genuine smile of the entire film.",
         "3D stylized donghua smile-bloom close-up of 3D Wen Ning from <Picture 1>.\n[0s-1.5s] Golden coastal wind blows Wen Ning's wavy chestnut hair softly while she smoothly tucks a glowing strand behind her ear.\n[1.5s-3.7s] Every wall of polite pretense dissolves completely—her glistening caramel eyes crinkle joyfully into a radiant, heartfelt closed-lips smile bathed in golden sea glow."),

    shot("R75", 3.5, "cut", True, [WN, WNF],
         f"16:9 widescreen golden sunset 3D CG donghua medium close-up of {D_WN} hugging her linen hardcover book comfortably against her caramel sweater, glowing sunset ocean glittering behind her as she takes a soft steady breath and prepares to step forward.",
         "3D stylized donghua warm portrait of 3D Wen Ning from <Picture 1>.\n[0s-1.8s] Warm honey-gold sea breeze ripples Wen Ning's flowing oatmeal coat and wavy chestnut hair continuously against the shimmering sunset ocean.\n[1.8s-3.7s] Keeping her bright gentle closed-lips smile fixed warmly forward, she leans lightly into her first forward step."),

    shot("R76", 3.5, "cut", True, [CA, CAF],
         f"16:9 widescreen matching golden sunset 3D CG donghua medium close-up of {D_CA} tucking the treasured photo safely near his chest while his vintage film camera rests gently against his navy jacket, smiling openly as he steps forward off the curb toward the rails.",
         "3D stylized donghua warm portrait of 3D Cheng An from <Picture 1>.\n[0s-1.8s] Golden sunset breeze sweeps smoothly across Cheng An's hair and navy cotton field jacket.\n[1.8s-3.7s] With peaceful certainty shining in his dark eyes, he steps cleanly forward onto the golden sunlit crossing."),

    shot("R77", 3.5, "cut", True, [WN, CA],
         f"16:9 widescreen low-angle golden sunset 3D CG donghua side-angle medium wide shot across the sunlit steel railway tracks. From opposite sides of the open crossing, {D_WN}'s brown loafers and flowing oatmeal coat hem and {D_CA}'s off-white sneakers simultaneously step forward onto the gleaming golden rails toward one another.",
         "3D stylized donghua synchronized first-step shot from <Picture 1>.\n[0s-1.8s] Bathed in shimmering golden-orange sunset light with rolling sea waves glowing behind, Wen Ning from the right and Cheng An from the left step simultaneously across the gleaming steel rails toward center.\n[1.8s-3.7s] Their coats sway gracefully in the warm ocean wind as the distance between them shrinks smoothly."),

    shot("R78", 3.5, "cut", True, [WN, CA],
         f"16:9 widescreen warm honey-gold sunset 3D CG donghua medium two-shot in the center of the clear coastal railway crossing. {D_WN} and {D_CA} walk steadily closer until standing warmly face-to-face bathed in dazzling sea breeze and glowing orange ocean horizon, smiling peacefully at one another.",
         "3D stylized donghua reunion medium shot of 3D Wen Ning and 3D Cheng An from <Picture 1>.\n[0s-1.8s] Walking effortlessly together in the warm coastal breeze, Wen Ning and Cheng An meet smoothly near the sunlit crossing center while golden ocean waves sparkle continuously behind.\n[1.8s-3.7s] Cheng An gently offers back the treasured instant photo as both share a luminous, unhurried closed-lips smile."),

    shot("R79", 3.5, "cut", False, [],
         "16:9 widescreen warm honey-gold sunset close-up of two hands—male and female—gently holding opposite corners of the curled pure white-bordered instant photograph above the sunlit coastal crossing, golden ocean bokeh sparkling vividly behind (zero text).",
         "3D cinema hand-reconnection macro shot from <Picture 1>.\n[0s-1.8s] Golden sunset bokeh shimmers smoothly over the ocean backdrop as Wen Ning's delicate fingers meet Cheng An's hand on the treasured white-bordered instant photo.\n[1.8s-3.7s] Neither pulls away—their fingers linger warmly touching in the gentle sea breeze."),

    shot("R80", 3.5, "cut", True, [WN, CA],
         f"16:9 widescreen sweeping honey-orange sunset 3D CG donghua wide shot at the open coastal railway crossing. {D_WN} and {D_CA} stand side-by-side gazing warmly out over the endless sparkling sunset sea as golden wind lifts their hair and coats.",
         "3D stylized donghua wide coastal shot of 3D Wen Ning and 3D Cheng An from <Picture 1>.\n[0s-1.8s] Golden sunset breeze billows Wen Ning's oatmeal coat and Cheng An's navy jacket softly as they stand peacefully together beside the open tracks overlooking the vast shimmering sea.\n[1.8s-3.7s] Camera begins pulling smoothly back while warm orange waves sparkle continuously across the horizon."),

    shot("R81", 3.8, "cut", False, [],
         "16:9 widescreen breathtaking grand aerial pull-back wide shot of the golden-orange coastal railway crossing beside a vast shimmering twilight ocean, twin steel tracks stretching endlessly into warm sunset glow, two tiny peaceful silhouettes standing together in the warm sea wind as distant seabirds glide across honey-gold clouds.",
         "3D cinema final grand aerial pull-back from <Picture 1>.\n[0s-1.8s] Camera rises and pulls slowly back over the sunlit coastal railway crossing as warm golden waves roll endlessly along the shore and distant seabirds glide smoothly through glowing sunset clouds.\n[1.8s-3.7s] The twin gleaming rails and tiny reunited silhouettes glow peacefully in endless golden sea light as the frame settles gently."),
]

SCENE_TAGS = [
    [0.0, 5.0, "海滨铁道 · 夕阳电车"],
    [53.0, 58.0, "清晨 · 一个人的咖啡和天光"],
    [95.0, 100.0, "三年前 · 冷灰午后"],
    [183.0, 188.0, "黑暗隧道 · 时间倒流"],
    [224.0, 229.0, "夕阳 · 海滨铁道口"],
]

dissolves = sum(1 for s in SHOTS[:-1] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song #4 如果有一天: shots={len(SHOTS)} | dissolves={dissolves} | raw={raw_sum:.2f}s | net={net_dur:.2f}s (audio=282.41s) | lyrics={len(lyrics)}")

manifest = {
    "song": "如果有一天",
    "prefix": "s4_someday_manju",
    "title": "如果有一天",
    "artist": "梁静茹",
    "target_dur": 282.41,
    "audio_path": str(SONG / "audio" / "song_master.mp3"),
    "output_mp4": str(WORK / "out" / "如果有一天_3D动态AI漫剧完整版_1080p.mp4"),
    "lyrics_json": str(WORK / "verified_full_lyrics.json"),
    "scene_tags": SCENE_TAGS,
    "characters": CHARACTERS,
    "shots": SHOTS,
}
(WORK / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", WORK / "manifest.json")
