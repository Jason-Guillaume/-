#!/usr/bin/env python3
"""Generate Song #2 《可以不是你》 complete 84-shot (4:55.7 / 295.71s) 3D Dynamic AI-Manju manifest + verified LRC."""
import json, re
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "可以不是你"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Convert verified LRC (listening-verified 0.0s offset!) to verified_full_lyrics.json
lrc_path = SONG / "张远 - 可以不是你.lrc"
raw_lines = []
for line in lrc_path.read_text(encoding="utf-8", errors="ignore").splitlines():
    m = re.match(r"\[(\d+):(\d+(?:\.\d+)?)\](.*)", line.strip())
    if not m:
        continue
    ts = int(m.group(1)) * 60 + float(m.group(2))
    txt = m.group(3).strip()
    if ts < 18.0 or not txt:
        continue
    raw_lines.append((ts, txt))
lyrics = []
for i, (t0, txt) in enumerate(raw_lines):
    nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 5.8
    t1 = min(nxt - 0.12, t0 + 6.3)
    lyrics.append([round(t0, 2), round(max(t0 + 1.5, t1), 2), txt])
(WORK / "verified_full_lyrics.json").write_text(json.dumps(lyrics, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Youthful 3D CG Donghua Character Specs (ZERO resemblance to Song 1 Ye Lan / Chen Yu!)
CHARACTERS = [
    {
        "id": "CHAR_QIAONIAN_23_GRAY_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_QIAONIAN_23_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua character model sheet (STRICTLY ZERO text labels, ZERO letters) on a muted pale cool-gray seamless backdrop "
            "showing ONE distinct 23-year-old East Asian 3D stylized donghua female painter (Qiao Nian at 23, desaturated sad period). "
            "Layout: Left half large 3/4 chest-up portrait; Right half three clean close-up expression renders (top-right downcast weary gaze, middle-right silent glistening red eyes biting back grief, bottom-right hollow pale restraint). "
            "Distinctive youthful face (DIFFERENT from sharp cold faces): softer gently rounded oval anime-CG face, warm dark-hazel expressive eyes, delicate small nose, heavy straight long jet-black hair falling past her chest with thin soft side fringe, pale natural porcelain skin. "
            "Wearing a desaturated muted cold-gray structured wool long coat over a plain matte-black knit turtleneck, clean bare hands with zero paint."
        ),
    },
    {
        "id": "CHAR_QIAONIAN_28_COLOR_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_QIAONIAN_28_PORTRAIT.png",
        "refs": ["CHAR_QIAONIAN_23_PORTRAIT.png"],
        "prompt": (
            "Clean theatrical 3D CG donghua character model sheet (STRICTLY ZERO text labels, ZERO letters) on a luminous warm sunlit pearl-cream studio backdrop "
            "showing the EXACT SAME East Asian 3D donghua female face from reference 1 now radiant, healthy, and luminous at age 28 (Qiao Nian, vibrant awakened oil painter). "
            "Layout: Left half large 3/4 chest-up portrait smiling freely; Right half three clean expression renders (top-right passionate focused painter gaze, middle-right fearless cathartic joyful laugh with tiny paint fleck on cheek, bottom-right serene confident sunlit smile). "
            "Hair transformed into breezy, airy, layered shoulder-length warm dark-chestnut-brown short hair catching light; warm luminous hazel eyes, healthy rosy porcelain 3D skin. "
            "Wearing a relaxed crisp white rolled-sleeve linen shirt under a natural beige canvas painter's apron organically splattered with cobalt blue, ochre yellow, and vermilion oil paint streaks."
        ),
    },
    {
        "id": "CHAR_QIAONIAN_28_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_QIAONIAN_28_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact radiant 28-year-old female painter from reference 1 (breezy layered shoulder-length warm chestnut-brown short hair, warm hazel eyes, luminous confident smile) "
            "against a clean soft warm-cream studio backdrop. Wearing her relaxed white rolled-sleeve linen shirt under a natural beige canvas painter's apron splashed with cobalt blue, cadmium yellow, and vermilion oil paint streaks, "
            "loose light-wash straight blue jeans, worn off-white canvas sneakers, holding a wooden oil-paint palette brush cleanly. Refined 7.5-head 3D donghua proportions, ZERO 2D ink outlines."
        ),
    },
    {
        "id": "CHAR_FUMINGLANG_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_FUMINGLANG_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a warm luminous cream-gray backdrop "
            "showing ONE distinct approachable 29-year-old East Asian 3D stylized donghua male craft restorer (Fu Minglang). "
            "Layout: Left half large 3/4 chest-up portrait with warm gentle reassuring smile; Right half three expression renders (top-right focused artisan craft look, middle-right playful amused laugh, bottom-right deeply warm tender gaze). "
            "Distinctive sunlit handsome face (DIFFERENT from sharp severe jet-black hair): softer approachable jawline, warm golden-chestnut expressive eyes with soft curved brow, tousled slightly wavy dark-chestnut-brown short hair catching warm sunlight. "
            "Wearing an oversized warm cream chunky-knit cable crewneck sweater with casually pushed-up sleeves, thin braided brown leather bracelet on right wrist."
        ),
    },
    {
        "id": "CHAR_FUMINGLANG_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_FUMINGLANG_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact warm approachable 29-year-old male restorer from reference 1 (tousled slightly wavy dark-chestnut hair, warm golden-brown eyes, relaxed gentle smile) "
            "standing comfortably against a clean luminous warm-gray studio backdrop. Wearing an oversized warm cream chunky-knit cable crewneck sweater with pushed-up sleeves, loose light-khaki straight utility trousers, light-brown suede boots, braided leather wrist cord. "
            "Tall refined 7.7-head 3D donghua proportions, tactile 3D chunky wool knit texture, ZERO 2D black outlines."
        ),
    },
]

QN23 = "CHAR_QIAONIAN_23_PORTRAIT.png"
QN28 = "CHAR_QIAONIAN_28_PORTRAIT.png"
QN28F = "CHAR_QIAONIAN_28_FULLBODY.png"
FML = "CHAR_FUMINGLANG_PORTRAIT.png"
FMLF = "CHAR_FUMINGLANG_FULLBODY.png"

D_QN23 = "exact 23-year-old 3D CG donghua painter Qiao Nian from reference (soft oval pale face, downcast hazel eyes, heavy straight long black hair past her chest, muted desaturated cold-gray wool coat over black turtleneck, clean bare hands, ZERO 2D outlines)"
D_QN28_CAFE = "exact 28-year-old luminous 3D CG donghua painter Qiao Nian from references (breezy shoulder-length layered warm chestnut-brown short hair, bright warm hazel eyes, wearing a soft warm oatmeal chunky knit cardigan over crisp white linen shirt and loose light-wash jeans, ZERO 2D outlines)"
D_QN28_ART = "exact 28-year-old luminous 3D CG donghua painter Qiao Nian from references (breezy shoulder-length layered warm chestnut-brown short hair, bright warm hazel eyes, wearing a relaxed crisp white rolled-sleeve linen shirt under a beige canvas painter's apron splashed with cobalt blue, ochre yellow, and vermilion oil paint streaks, loose light-wash blue jeans, ZERO 2D outlines)"
D_FML = "exact 29-year-old warm handsome 3D CG donghua restorer Fu Minglang from references (tousled slightly wavy dark-chestnut hair, warm golden-brown eyes, oversized warm cream chunky-knit cable sweater with pushed-up sleeves, loose light-khaki straight utility trousers, thin leather wrist cord, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp):
    return {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}

# 84 high-density continuous-story shots (raw sum ~298.4s - 6 dissolves*0.45 = 295.7s exact match to 295.71s!)
SHOTS = [
    # --- ACT 1: 2026 BOOK CAFE OLD SONG -> 2021 DESATURATED WASHING AWAY COLOR (00:00 - 00:44.3, 13 shots) ---
    shot("K01", 3.8, "cut", False, [],
         "16:9 widescreen luminous warm-amber afternoon macro shot inside a cozy vintage wooden book-cafe (ZERO rain). Golden sunbeams illuminate floating dust motes over a spinning glossy black vinyl record with a plain matte terracotta-red circular center label (STRICTLY ZERO text or logos); a sleek brushed-chrome tonearm lowers gently toward the spinning grooves.",
         "3D cinema macro shot of the spinning vintage vinyl turntable from <Picture 1>.\n[0s-1.5s] The brushed metal tonearm glides smoothly downward and lands softly onto the spinning glossy black vinyl record as sunlit dust motes float steadily through warm golden sunbeams.\n[1.5s-3.7s] Camera pulls slowly back along the warm walnut counter while the terracotta-labeled vinyl spins steadily reflecting soft afternoon window light."),

    shot("K02", 3.6, "cut", True, [QN28, QN28F],
         f"16:9 widescreen warm sunlit 3D CG donghua medium close-up by the tall window of the cozy book-cafe (golden afternoon sunbeams & dappled autumn leaf shadows). {D_QN28_CAFE} sits calmly lifting a warm ceramic latte cup halfway to her lips—hearing the familiar old melody, her hand pauses gently midair and a distant, wistful yet peaceful closed-lips smile softens her bright hazel eyes.",
         "3D stylized donghua book-cafe shot of 28-year-old 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Lifting her warm coffee cup gracefully toward her lips, Qiao Nian pauses subtly upon recognizing the melody as delicate coffee steam curls gently upward in golden sunbeams.\n[1.4s-2.7s] She lowers the cup slowly onto the wooden table, gazing out the sunlit window with a peaceful nostalgic closed-lips smile.\n[2.7s-3.7s] Warm autumn leaf shadows sway gently across her oatmeal cardigan and layered short chestnut hair."),

    shot("K03", 3.5, "cut", False, [],
         "16:9 widescreen poetic 3D cinema close-up of the warm ceramic coffee cup on the sunlit wooden cafe table as rising translucent white steam swirls gently in golden afternoon sunlight, background window bokeh shimmering softly before cooling toward pale silver-gray memory tone.",
         "3D cinema poetic transition macro shot from <Picture 1>.\n[0s-1.8s] Translucent ribbons of warm coffee steam rise and swirl continuously upward through sunlit afternoon bokeh.\n[1.8s-3.7s] Camera pushes gently forward into the curling white vapor as golden warmth gradually fades toward cool muted silver-gray memory stillness."),

    shot("K04", 3.5, "dissolve", True, [QN23],
         f"16:9 widescreen severely desaturated cold monochrome-gray 3D CG donghua macro close-up inside a sterile cold-white tiled bathroom (2021, flat dull overcast light, ZERO warm colors, ZERO rain). Looking down at 23-year-old Qiao Nian's pale slender 3D hands under a streaming cold chrome faucet: one vivid bright streak of cobalt-blue oil paint across her left index finger and knuckle is being scrubbed hard with a plain white bar of soap, tinted blue water swirling into the drain.",
         "3D stylized donghua cold bathroom macro shot of scrubbing paint off hands from <Picture 1>.\n[0s-1.5s] Cold running tap water streams continuously from the chrome faucet over Qiao Nian's pale reddened fingers as she scrubs the bright cobalt paint streak aggressively with the white soap bar.\n[1.5s-2.8s] Swirling pale-blue soapy water rushes steadily down the stainless sink drain while the vibrant blue stain thins and disappears.\n[2.8s-3.7s] Her pale chilled hands rinse completely bare of color, shutting the cold metal tap abruptly off."),

    shot("K05", 3.4, "cut", True, [QN23],
         f"16:9 widescreen severely desaturated cold-gray 3D CG donghua close-up inside the sterile cold-white bathroom (2021, dull flat overcast daylight). {D_QN23} stands over the white porcelain sink drying her completely bare pale hands mechanically with a plain gray towel, head bowed under heavy straight long black hair, downcast eyes empty and exhausted, zero smile.",
         "3D stylized donghua cold desaturated close-up of 23-year-old 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Qiao Nian slowly rubs her cold bare hands dry with the gray towel, staring down silently at her stripped spotless palms.\n[1.4s-2.7s] Lifting her head slightly toward the cold bathroom mirror off-frame, her dark downcast eyes look hollowed and quietly resigned, lips flat with zero smile.\n[2.7s-3.7s] Dropping the towel limply beside the sink, she turns heavily toward the cold gray hallway."),

    shot("K06", 3.6, "cut", True, [QN23],
         f"16:9 widescreen severely desaturated cold-gray 3D CG donghua medium shot inside a stark minimalist gray-and-white apartment living room (2021, overcast dull dry window clouds, ZERO rain). In the corner stands a large wooden artist easel holding a half-finished vivid blue-and-gold oil painting—the only color in the room. {D_QN23} steps quietly up gripping a huge matte white linen dust sheet ready to drape over it.",
         "3D stylized donghua cold apartment shot of 23-year-old 3D Qiao Nian approaching her easel from <Picture 1>.\n[0s-1.4s] Walking silently across the pale cold wooden floor, Qiao Nian pauses half a second looking sadly at the vivid unfinished oil painting on her easel.\n[1.4s-2.7s] Lifting both arms slowly, she billows the huge heavy white dust sheet smoothly upward over the top edge of the colorful canvas.\n[2.7s-3.7s] The white fabric descends heavily, swallowing the last remaining spark of vibrant color in the sterile room."),

    shot("K07", 3.5, "cut", False, [],
         "16:9 widescreen stark desaturated cold-gray 3D cinema medium close-up as the massive matte-white dust sheet settles completely down over the tall wooden easel in the cold apartment corner, extinguishing all vibrant paint into cold sterile monochrome gray while tiny dust specks drift slowly in dull overcast window light.",
         "3D cinema poignant shot of the white dust sheet covering the easel from <Picture 1>.\n[0s-1.6s] The heavy white cloth drifts smoothly down and settles cleanly over the entire easel frame, concealing every trace of vibrant paint beneath cold matte folds.\n[1.6s-3.7s] Tiny pale dust motes float quietly downward in the dull overcast window light as camera pulls slightly back into stark gray emptiness."),

    shot("K08", 3.5, "cut", True, [QN23],
         f"16:9 widescreen severely desaturated cold-gray 3D CG donghua wide shot across the sterile minimalist dining table (2021, flat gray overcast evening, ZERO rain). Two neat place settings sit untouched beside a plain small white birthday cake with one lone short wax candle already burned halfway down; {D_QN23} stands motionless by her chair looking anxiously toward the dark apartment entryway.",
         "3D stylized donghua cold dining-room shot of 23-year-old 3D Qiao Nian waiting from <Picture 1>.\n[0s-1.5s] The lone short birthday candle flickers weakly across the cold gray tabletop while Qiao Nian stands tense beside the untouched table gazing toward the front doorway.\n[1.5s-2.7s] Hearing footsteps in the hallway, she takes one hesitant half-step forward, fingers gripping her cold gray coat sleeve.\n[2.7s-3.7s] A tall blurred dark silhouette of a man carrying a briefcase strides past the background hallway without stopping."),

    shot("K09", 3.4, "cut", True, [QN23],
         f"16:9 widescreen dramatic cold-gray 3D CG donghua medium shot looking past the heavily out-of-focus dark charcoal shoulder of an indifferent departing man pulling open the cold apartment door (strictly rear-blurred silhouette, NO male face) while in the mid-ground {D_QN23} lifts her pale hand halfway in silent fragile hesitation, eyes glistening red in stark gray light.",
         "3D stylized donghua heartbreaking departure shot from <Picture 1>.\n[0s-1.3s] The blurred dark silhouette strides coldly out the doorway without turning back once, pulling the heavy matte apartment door sharply shut.\n[1.3s-2.6s] The door shuts with a crisp physical jolt that ripples the lone distant candle flame; Qiao Nian's half-raised hand freezes helplessly in midair.\n[2.6s-3.7s] Her pale fingers slowly curl inward and drop heavily down against her cold gray coat, zero smile."),

    shot("K10", 3.5, "cut", True, [QN23],
         f"16:9 widescreen poignant cold-gray 3D CG donghua close-up at the empty dining table (2021). {D_QN23} sits completely alone before the untouched small white birthday cake and its tiny flickering candle; her dark hazel eyes rim bright red with unspoken heartbreak under heavy straight long black hair, leaning slowly forward toward the dying little flame.",
         "3D stylized donghua solitary birthday close-up of 23-year-old 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Seated alone in cold blue-gray stillness, Qiao Nian stares quietly at the tiny trembling yellow candle flame reflecting softly in her red-rimmed eyes.\n[1.5s-2.8s] Leaning gently forward, she exhales a soft quiet breath directly across the small flame.\n[2.8s-3.7s] The lone candle flame snaps instantly out, plunging her pale face into stark flat cold gray."),

    shot("K11", 3.4, "cut", False, [],
         "16:9 widescreen poetic severely desaturated cold-gray 3D cinema macro close-up of the just-extinguished lone birthday candle on the small plain white cake; a slender sinuous ribbon of pale cold gray smoke curls continuously straight upward into the dim empty room.",
         "3D cinema macro shot of the extinguished birthday candle from <Picture 1>.\n[0s-1.7s] A thin delicate ribbon of pale gray smoke rises and coils smoothly upward from the glowing-dim blackened wick into cold air.\n[1.7s-3.7s] Camera tracks slowly upward following the dispersing pale smoke trail as stillness swallows the cold gray room."),

    shot("K12", 3.5, "cut", True, [QN23],
         f"16:9 widescreen desolate desaturated cold-gray 3D CG donghua medium close-up of {D_QN23} curled quietly at the empty dining table lowering her chin deeply into her dark turtleneck collar, heavy long black hair veiling half her pale cheek as pale gray overcast dusk dims the sterile apartment around her, zero smile.",
         "3D stylized donghua desolate close-up of 23-year-old 3D Qiao Nian from <Picture 1>.\n[0s-1.6s] Qiao Nian bows her head slowly burying her chin softly into her black collar as long dark hair falls forward across her pale cheek.\n[1.6s-2.8s] One silent shimmering tear slips smoothly down her cheek in the dim flat room.\n[2.8s-3.7s] Her eyelids close quietly for one beat before pale morning light begins softly brightening the edge of frame."),

    shot("K13", 3.6, "cut", True, [QN23],
         f"16:9 widescreen crisp awakening 3D CG donghua medium close-up inside the bright morning bathroom facing a clean rectangular mirror (clear cool white morning light replacing gloom). Looking straight into her own reflection, {D_QN23} grips a sleek gleaming pair of silver tailor scissors in her right hand and gathers a thick lock of her heavy straight long black hair firmly in her left hand, eyes suddenly clear, calm, and resolute.",
         "3D stylized donghua bathroom mirror resolution shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Morning sunlight brightens cleanly across the bathroom mirror as Qiao Nian gazes steadily straight into her own reflection, eyes clear and resolved.\n[1.5s-2.7s] Lifting the gleaming silver tailor scissors smoothly up to shoulder level beside her gripped heavy black hair lock, she pauses half a heartbeat.\n[2.7s-3.7s] Without a flicker of hesitation, her fingers squeeze the silver scissor blades sharply shut."),

    # --- ACT 2: AWAKENING — HAIRCUT, OPEN WINDOW, WHITE CLOTH & OIL PAINT STORM (00:44.3 - 01:34.9, 15 shots) ---
    shot("K14", 3.3, "cut", True, [QN23],
         "16:9 widescreen crisp tactile 3D CG donghua close-up focusing on the gleaming silver scissors cleanly slicing through the thick lock of long jet-black hair at shoulder length above the pristine white porcelain bathroom sink (NO face cut needed, crisp hands, silver blades, and falling dark hair locks catching bright morning sunlight).",
         "3D cinema crisp haircut macro shot from <Picture 1>.\n[0s-1.3s] The sharp silver scissor blades slice cleanly and decisively straight through the heavy bundle of jet-black hair.\n[1.3s-2.6s] Severed silky black hair strands drift freely downward in bright crisp morning light, scattering softly across the clean white porcelain sink.\n[2.6s-3.7s] Camera tilts gently upward along the now-free airy ends of her shoulder-length cut hair."),

    shot("K15", 3.5, "cut", True, [QN28],
         f"16:9 widescreen uplifting 3D CG donghua mirror close-up inside the sunlit morning bathroom. Now transformed with breezy airy layered shoulder-length chestnut-brown-black short hair, {D_QN28_ART} (wearing crisp rolled-sleeve white linen shirt, apron not yet on) sets the silver scissors smoothly onto the bright marble counter, runs her slender fingers through her light bouncy short hair, and exhales a liberating smile into the sunlit mirror.",
         "3D stylized donghua liberation mirror shot of newly short-haired 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Qiao Nian sets the silver scissors down gently on the sunlit counter and lifts both hands ruffling her fresh light shoulder-length short hair freely.\n[1.4s-2.6s] A crisp beam of warm golden morning sun sweeps across her bright hazel eyes in the mirror.\n[2.6s-3.7s] Lifting her chin effortlessly, she breaks into a clear, fearless, liberated closed-lips smile."),

    shot("K16", 3.5, "cut", True, [QN28, QN28F],
         f"16:9 widescreen kinetic sunlit 3D CG donghua medium shot inside the apartment living room facing the tall closed floor-to-ceiling glass balcony windows. {D_QN28_ART} strides briskly forward grabbing both chrome window latches and flinging the tall glass doors wide open—a rushing golden-autumn morning breeze bursts straight into the room, blowing dusty papers off the table and streaming her airy short hair brightly back!",
         "3D stylized donghua exhilarating window-opening shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Qiao Nian grips the tall window handles and throws both glass doors decisively wide open as blazing warm golden autumn sunlight floods the entire room.\n[1.4s-2.7s] Strong lively autumn breeze rushes indoors, blowing loose pale papers spinning across the coffee table while lifting her airy short chestnut hair and linen shirt.\n[2.7s-3.7s] She tilts her face gently upward closing her eyes briefly to drink in the fresh golden breeze."),

    shot("K17", 3.5, "cut", True, [QN28, QN28F],
         f"16:9 widescreen heroic low-angle 3D CG donghua medium shot inside the sun-drenched studio room. A thick blazing shaft of afternoon golden sunlight beams down onto the tall dust-sheeted easel in the corner; {D_QN28_ART} marches confidently up, grips a corner of the matte white dust cloth firmly in her right hand, eyes glowing with reclaimed passion.",
         "3D stylized donghua heroic studio shot of 3D Qiao Nian seizing the white dust sheet from <Picture 1>.\n[0s-1.2s] Stepping boldly into the blazing golden sunbeam, Qiao Nian grips the white linen dust cloth tightly in her hand and braces back.\n[1.2s-2.5s] With one powerful sweeping backward pull, she yanks the entire huge white cloth soaring dramatically upward and away off the easel!\n[2.5s-3.7s] Millions of sparkling golden dust motes explode upward swirling radiantly through the sunbeam as the bright canvas bursts back into view."),

    shot("K18", 3.3, "cut", False, [],
         "16:9 widescreen dazzling slow-motion-feel 3D cinema shot inside the blazing golden sunbeam of the studio: the billowing huge white dust cloth flies gracefully up and out of frame right while dense golden sunlit dust clouds swirl vibrantly across the revealed rich cobalt-blue and cadmium-yellow oil canvas.",
         "3D cinema dramatic reveal shot of the flying dust sheet from <Picture 1>.\n[0s-1.5s] The huge billowing white linen sheet whips cleanly across the blazing golden light shaft and sails completely out of frame.\n[1.5s-3.7s] Swirling constellations of bright golden dust particles glitter vibrantly in the sunlit air revealing the glowing saturated oil painting waiting on the wooden easel."),

    shot("K19", 3.4, "cut", True, [QN28],
         "16:9 widescreen rich tactile 3D cinema macro close-up of a weathered wooden artist palette bathed in warm golden studio sunlight: Qiao Nian's slender 3D hands (rolled white linen cuffs) squeeze lush thick glossy ribbons of vibrant cobalt blue, radiant cadmium yellow, and blazing vermilion oil paint straight onto the wood, then plunge a wide bristle brush eagerly into the glowing pigments.",
         "3D cinema tactile oil-paint macro shot from <Picture 1>.\n[0s-1.5s] Lush thick ribbons of glossy cobalt blue, bright cadmium yellow, and rich vermilion oil paint squeeze crisply onto the sunlit wooden palette.\n[1.5s-2.7s] A wide wooden-handled hog-bristle brush plunges boldly into the vibrant pigments swirling rich glowing colors together.\n[2.7s-3.7s] Lifting the paint-loaded brush smoothly upward into golden sunbeams, bright glistening droplets cling vividly to the bristles."),

    shot("K20", 3.6, "cut", True, [QN28, QN28F],
         f"16:9 widescreen explosive Peak-1 3D CG donghua dynamic medium shot inside the blazing sunlit studio! {D_QN28_ART} is caught mid-swing slashing her wide paint-loaded brush across the giant upright canvas—thick glossy arcs of cobalt blue, ochre yellow, and vermilion oil paint spray vividly through golden sunbeams, bright colorful specks splashing across her canvas apron and rolled white linen sleeve!",
         "High-energy 3D stylized donghua Peak-1 painting shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Qiao Nian whips her paint-loaded wide brush in a bold sweeping diagonal arc across the huge sunlit canvas, flinging vibrant glistening droplets of cobalt blue and golden yellow through sunlit dust motes.\n[1.4s-2.6s] Pivoting energetically on her heels with airy short chestnut hair flying dynamically, she sweeps a blazing vermilion stroke boldly across the upper canvas.\n[2.6s-3.7s] Camera arcs swiftly around her as rich oil paint splashes catch dazzling warm golden backlight."),

    shot("K21", 3.5, "cut", True, [QN28],
         f"16:9 widescreen deeply cathartic Peak-1 3D CG donghua tight close-up inside the golden sunlit paint studio. {D_QN28_ART}, with two organic tiny vibrant flecks of cobalt blue and golden yellow paint splashed across her rosy cheekbone and crisp white linen collar—her luminous hazel eyes glisten with two hot tears of pure release even as a fearless, radiant, completely unchained smile blooms across her face in dazzling sunlight!",
         "3D stylized donghua cathartic emotional close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Glowing golden sunbeams flood across Qiao Nian's paint-flecked cheek as two shining tears of emotional release brim at her eyelashes while she paints passionately.\n[1.4s-2.6s] Tilting her head joyfully upward into the warm sunlight with breezy short chestnut hair swaying freely, she breaks into a radiant fearless triumphant laugh-smile.\n[2.6s-3.7s] Floating sparkling gold dust motes drift around her luminous face as total freedom replaces every trace of past sadness."),

    shot("K22", 3.5, "cut", True, [QN28, QN28F],
         f"16:9 widescreen joyful sunlit 3D CG donghua medium-wide shot inside the vibrant studio: {D_QN28_ART} steps back two paces from her giant glowing impasto canvas holding her palette and brush, admiring the luminous swirling cobalt-and-gold ocean wave painting with shining eyes and proud radiant posture as golden sunlight pours through the open windows.",
         "3D stylized donghua studio triumph shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Qiao Nian steps lightly backward from the towering vivid oil canvas, lowering her paint-splattered brush while catching her breath.\n[1.4s-2.7s] Gazing proudly up at the glowing sunlit ocean painting she brought back to life, her shoulders relax completely and a bright triumphant closed-lips smile illuminates her face.\n[2.7s-3.7s] Warm autumn breeze from the open window lifts her short hair and white linen sleeves gracefully."),

    shot("K23", 3.4, "cut", False, [],
         "16:9 widescreen lush tactile 3D cinema macro close-up filling the entire frame with thick glossy impasto oil-painting brushstrokes on canvas: dazzling sunlit cobalt-blue waves crested with molten cadmium-gold highlights and gleaming white foam strokes glowing under real warm afternoon sunlight.",
         "3D cinema macro painting transition shot from <Picture 1>.\n[0s-1.7s] Camera glides smoothly forward across the lush textured impasto peaks of cobalt-blue and shimmering golden-amber ocean brushstrokes catching radiant afternoon sunlight.\n[1.7s-3.7s] Soft optical lens bokeh blooms warmly over the glistening gold-and-blue strokes, preparing to dissolve seamlessly into the real sunlit autumn sea."),

    shot("K24", 3.6, "dissolve", False, [],
         "16:9 widescreen breathtaking Makoto Shinkai sunny autumn coastal cliff panorama (crystal clear azure sky, ZERO rain). Deep cobalt ocean waves roll vigorously in sparkling sunlit whitecaps below a golden-green autumn meadow cliffside; billowing bright white clouds drift across crisp blue sky while warm breeze sweeps undulating golden grass.",
         "Sweeping Makoto Shinkai 3D cinema coastal cliff aerial glide from <Picture 1>.\n[0s-1.8s] Crisp golden sunlight sparkles continuously across rolling cobalt-blue ocean waves and crashing white surf far below the breezy autumn cliff.\n[1.8s-3.7s] Wind waves ripple fluidly across the lush golden-green cliff meadow grass as towering white clouds drift gracefully across the clear azure sky."),

    shot("K25", 3.5, "cut", True, [QN28, QN28F],
         f"16:9 widescreen liberating sunlit 3D CG donghua medium-wide shot on the breezy autumn coastal cliff path overlooking the sparkling blue sea (clear sunny day, ZERO rain). {D_QN28_ART} walks cheerfully along the sunlit cliff trail carrying a compact wooden plein-air field easel box strapped across her shoulder, ocean wind blowing her airy chestnut short hair and paint-splattered apron freely.",
         "3D stylized donghua coastal walk shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Qiao Nian walks lightly and happily forward along the golden-green autumn cliffside trail carrying her wooden field easel box, wind blowing her short hair and apron vibrantly.\n[1.5s-2.7s] Pausing by the sunlit scenic overlook above the sparkling blue ocean, she spreads both arms briefly to embrace the brisk salty sea wind.\n[2.7s-3.7s] Sparkling sunlit waves roll steadily behind her as she smiles freely looking out across the endless horizon."),

    shot("K26", 3.4, "cut", True, [QN28, QN28F],
         f"16:9 widescreen crisp sunny 3D CG donghua medium shot on the breezy cliff meadow: {D_QN28_ART} sets up her three-legged wooden plein-air sketching easel facing the glittering azure sea, clipping a thick textured painting sheet cleanly onto the wooden board as warm sunlight illuminates her paint-stained canvas apron and bright white clouds float behind.",
         "3D stylized donghua easel-setup shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Qiao Nian extends the wooden easel legs firmly into the sunlit autumn meadow grass and fastens her bright painting board cleanly onto the rail.\n[1.4s-2.6s] Pulling out her wooden palette and bristle brush, she looks out at the rolling blue sea waves to frame her composition.\n[2.6s-3.7s] Fresh autumn ocean breeze ripples the tall cliff grass and lifts strands of her glossy short chestnut hair."),

    shot("K27", 3.5, "cut", True, [QN28],
         f"16:9 widescreen luminous sunlit 3D CG donghua close-up beside the outdoor cliffside easel: {D_QN28_ART} paints joyfully with focused bright hazel eyes, sweeping crisp strokes of azure blue and sunlight gold onto her canvas while ocean waves shimmer in dreamy turquoise bokeh behind her and sea breeze plays through her layered short hair.",
         "3D stylized donghua outdoor painting close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Qiao Nian leans gently toward her outdoor canvas laying fluid confident strokes of brilliant cobalt blue and gold while ocean breeze continuously flutters her layered short hair.\n[1.5s-2.7s] Glancing up briefly at the sunlit rolling sea and back to her board, her eyes sparkle with pure creative joy.\n[2.7s-3.7s] Suddenly a much stronger gust of autumn sea wind sweeps rapidly across the cliff grass behind her."),

    shot("K28", 3.5, "cut", True, [QN28, QN28F],
         f"16:9 widescreen kinetic sunny 3D CG donghua medium shot on the breezy autumn cliffside: a sudden strong sea gust bends the tall golden grass sharply sideways, rattling Qiao Nian's wooden outdoor easel so the tripod tilts dangerously forward and her painting paper flaps wildly! {D_QN28_ART} lunges urgently forward grabbing the wooden easel frame with both hands to keep it from tumbling.",
         "3D stylized donghua dynamic gust-of-wind shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.3s] A sudden brisk gust of coastal wind bends the golden cliff grass sharply and tilts the wooden outdoor easel sideways as loose sketching paper flaps wildly.\n[1.3s-2.5s] Qiao Nian drops her brush and lunges swiftly forward wrapping both hands around the tipping wooden frame to steady it.\n[2.5s-3.7s] Right from frame right, a steady warm male hand in a cream chunky-knit sweater sleeve reaches smoothly in catching the upper easel rail securely."),

    # --- ACT 3: MEETING FU MINGLANG & HEALING THE PAINT TRAUMA (01:34.9 - 02:39.0, 18 shots) ---
    shot("K29", 3.5, "cut", True, [FML, FMLF],
         f"16:9 widescreen warm sunlit 3D CG donghua medium close-up beside the outdoor coastal easel (clear bright autumn sky, ZERO rain). Steadying the wooden easel corner with his strong warm right hand (faint white artisan plaster/wood dust on wrist near his braided leather cord), {D_FML} smiles reassuringly across at Qiao Nian, golden autumn sunlight illuminating his tousled wavy dark-chestnut hair and kind golden-brown eyes.",
         "3D stylized donghua warm introduction shot of 3D Fu Minglang from <Picture 1>.\n[0s-1.4s] Fu Minglang steadies the tipping wooden easel top firmly with his right hand while the bright ocean breeze ruffles his tousled wavy chestnut hair and cream chunky knit sweater.\n[1.4s-2.6s] Glancing across toward Qiao Nian with calm easygoing warmth, his golden-brown eyes crinkle gently into a reassuring closed-lips smile.\n[2.6s-3.7s] Shifting one hand smoothly downward, he bends slightly toward the sunlit meadow edge."),

    shot("K30", 3.5, "cut", True, [QN28, FML],
         f"16:9 widescreen sunny breezy 3D CG donghua medium two-shot beside the coastal cliffside easel overlooking the shimmering cobalt ocean. {D_FML} straightens up holding a smooth pale sunlit seaside pebble and places it neatly onto the corner of Qiao Nian's flapping sketchpad to weigh it down; {D_QN28_ART} watches in grateful warm surprise, her eyes brightening as both share an effortless sunlit smile in the ocean wind.",
         "3D stylized donghua charming coastal meeting two-shot of 3D Qiao Nian and 3D Fu Minglang from <Picture 1>.\n[0s-1.4s] Fu Minglang sets the smooth seaside pebble cleanly onto the bottom corner of her wooden easel ledge, immediately taming the flapping sketchbook pages.\n[1.4s-2.6s] Qiao Nian exhales gratefully and looks up meeting his warm friendly gaze as sea wind sweeps their hair and sparkling whitecaps roll behind them.\n[2.6s-3.7s] Both share an easy unguarded closed-lips smile in the bright autumn sunshine."),

    shot("K31", 3.4, "cut", True, [FML],
         f"16:9 widescreen warm sunny 3D CG donghua close-up of {D_FML} seated nearby on a weathered wooden fence/stone on the sunlit cliffside meadow holding a small wooden restoration block & carving file, light curls of pale wood shavings catching golden autumn sunlight while he glances gently over toward Qiao Nian painting nearby.",
         "3D stylized donghua close-up of 3D Fu Minglang working quietly nearby from <Picture 1>.\n[0s-1.5s] Fu Minglang works patiently smoothing a small vintage wooden architectural ornament with fine sandpaper, delicate specks of pale wood dust drifting off in the sunlit sea breeze.\n[1.5s-2.7s] Pausing briefly, he looks gently across toward Qiao Nian painting beside her easel with quiet warm admiration.\n[2.7s-3.7s] Warm autumn sunlight glows across his cream knit sweater and tousled chestnut hair."),

    shot("K32", 3.5, "cut", True, [QN28, FML],
         f"16:9 widescreen luminous sunlit 3D CG donghua medium-wide two-shot on the golden autumn coastal cliff meadow overlooking the sparkling blue ocean. {D_QN28_ART} paints joyfully at her wooden easel while {D_FML} stands a respectful comfortable pace beside her holding two paper cups of warm tea, both gazing happily out over the bright sunlit canvas and endless sparkling sea.",
         "3D stylized donghua companionable coastal painting scene from <Picture 1>.\n[0s-1.5s] Fu Minglang steps lightly over offering Qiao Nian a warm cup of tea while keeping a comfortable relaxed distance.\n[1.5s-2.7s] Qiao Nian accepts the cup warmly with her free hand and gestures lightly with her brush toward the shimmering sunlit horizon waves.\n[2.7s-3.7s] Tall golden autumn meadow grass ripples continuously in the brisk sea breeze beneath drifting white clouds."),

    shot("K33", 3.5, "cut", True, [QN28],
         "16:9 widescreen intimate sunlit 3D CG donghua macro close-up focusing strictly on Qiao Nian's slender 3D hands beside the wooden outdoor palette (NO face cut): setting down her brush, she spots a vivid streak of cobalt-blue oil paint across the back of her left hand—suddenly tensing from her 2021 reflex, her right hand pulls a crumpled white tissue from her apron pocket and starts urgently scrubbing the blue smudge away.",
         "3D stylized donghua emotional reflex macro hand shot from <Picture 1>.\n[0s-1.3s] Noticing the bright cobalt paint streak smeared across the back of her left hand, Qiao Nian's fingers stiffen nervously.\n[1.3s-2.6s] Pulling a white tissue quickly into frame, she begins rubbing frantically back and forth over the blue paint trying anxiously to erase it.\n[2.6s-3.7s] Suddenly a warm steady male hand in a cream chunky-knit sleeve enters from right, gently wrapping around her wrist to halt her scrubbing."),

    shot("K34", 3.5, "cut", True, [QN28, FML],
         f"16:9 widescreen deeply healing 3D CG donghua medium close-up two-shot beside the sunlit cliffside easel. {D_FML} gently holds {D_QN28_ART}'s wrist stopping her from wiping off the blue paint, shaking his head softly with warm teasing tenderness while looking down at her paint-stained hands with genuine admiration; Qiao Nian blinks up at him in startled vulnerable realization.",
         "3D stylized donghua healing moment two-shot of 3D Fu Minglang and 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Fu Minglang gently lowers her tissue-holding wrist and shakes his head softly with warm affectionate eyes, quietly telling her she never needs to hide her paint.\n[1.4s-2.6s] Qiao Nian's anxious brows melt in startled emotional recognition as warm autumn sunlight sparkles across the ocean behind them.\n[2.6s-3.7s] With a playful glint in his golden-brown eyes, Fu Minglang dips his right index fingertip lightly onto the warm ochre-gold paint on her wooden palette."),

    shot("K35", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen sparkling joyful 3D CG donghua tight two-shot beside the sunlit ocean cliff easel! {D_FML} leans playfully forward gently dotting a tiny bright dab of warm golden-yellow oil paint right onto the tip of {D_QN28_ART}'s nose while showing a matching swipe of warm gold on the back of his own hand! Qiao Nian's hazel eyes pop wide in startled delight before melting into a radiant unguarded laugh.",
         "3D stylized donghua playful paint-dot close-up two-shot from <Picture 1>.\n[0s-1.3s] Smiling warmly, Fu Minglang reaches lightly forward and taps a playful tiny dab of golden-yellow oil paint right onto the tip of Qiao Nian's nose.\n[1.3s-2.5s] Qiao Nian freezes half a second in adorable surprised shock as sea wind flutters her short chestnut hair, then drops the crumpled tissue cleanly.\n[2.5s-3.7s] Sparkling with pure delight, she dips her fingertip swiftly into the bright cobalt blue paint on her palette."),

    shot("K36", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen radiant sunlit 3D CG donghua medium close-up two-shot overflowing with carefree joy in the ocean breeze! {D_QN28_ART} reaches playfully up swiping a bright cheerful streak of cobalt blue paint right across {D_FML}'s cheekbone—both burst into carefree sun-drenched laughter beside the easel as sparkling blue ocean waves and bright white clouds shine behind them.",
         "3D stylized donghua sunlit laughter two-shot of 3D Qiao Nian and 3D Fu Minglang from <Picture 1>.\n[0s-1.4s] Qiao Nian leans in boldly and swipes a playful streak of bright cobalt paint across Fu Minglang's cheek while he tries jokingly to dodge backward.\n[1.4s-2.7s] Both burst into effortless sun-drenched joyful smiles, golden autumn sunlight catching their fluttering 3D hair and colorful paint smudges.\n[2.7s-3.7s] Camera arcs gently around them bathed in bright ocean wind and glittering turquoise sea bokeh."),

    shot("K37", 3.5, "cut", True, [QN28, FML],
         f"16:9 widescreen warm breezy 3D CG donghua medium-wide shot walking together along the sunlit golden-green coastal cliff path as afternoon sunlight shifts toward rich amber gold. Carrying her folded wooden easel box together, {D_QN28_ART} (tiny gold paint dot still faintly glowing on her nose) and {D_FML} (cobalt smudge on cheek) stroll effortlessly side by side overlooking crashing white surf below.",
         "3D stylized donghua cliffside stroll two-shot from <Picture 1>.\n[0s-1.6s] Walking relaxed side-by-side along the sunlit grassy cliff trail, Fu Minglang carries her wooden easel box while Qiao Nian swings her paint-stained hands freely in the warm afternoon breeze.\n[1.6s-2.8s] Golden autumn sunlight lengthens warmly across the undulating meadow grass as ocean waves roll far below.\n[2.8s-3.7s] They glance across at each other sharing an effortless quiet smile."),

    shot("K38", 3.6, "cut", False, [],
         "16:9 widescreen sweeping Makoto Shinkai golden-hour sunset panorama over the autumn coastal cliff meadow and ocean (clear radiant sunset, ZERO rain). Blazing molten-amber and rose-peach evening clouds sweep across the vast horizon above glowing golden ocean waves; on the breezy grassy cliff overlooks sits a rustic weathered wooden picnic table bathed in sunset fire.",
         "Sweeping Makoto Shinkai 3D cinema coastal sunset panorama from <Picture 1>.\n[0s-1.8s] Blazing amber-and-rose sunset clouds drift slowly over the glittering golden sea horizon as tall autumn cliff grass sways rhythmically in warm evening breeze.\n[1.8s-3.7s] Camera glides smoothly forward toward the rustic weathered wooden cliffside table bathed in molten sunset light."),

    shot("K39", 3.5, "cut", True, [FML, QN28],
         f"16:9 widescreen warm sunset 3D CG donghua medium shot beside the rustic cliffside wooden table overlooking the glowing orange sea. {D_FML} sets a small elegant plain white frosted birthday cake cleanly at the center of the wooden table and plants a slender candle plus two slim golden sparklers upright into it, while {D_QN28_ART} watches beside him in glowing sunset light, touched and radiant.",
         "3D stylized donghua sunset birthday setup two-shot from <Picture 1>.\n[0s-1.5s] Fu Minglang places the small plain white birthday cake gently onto the sunlit wooden cliff table and carefully inserts the slim birthday candle and two sparklers.\n[1.5s-2.7s] Qiao Nian steps happily closer watching with warm shimmering hazel eyes as molten-orange sunset light backlights her breezy short hair.\n[2.7s-3.7s] Strong evening coastal wind whips the tall grass around the table as Fu Minglang draws a small metallic lighter from his pocket."),

    shot("K40", 3.6, "cut", True, [FML],
         f"16:9 widescreen deeply tender sunset 3D CG donghua medium close-up at the breezy cliffside wooden table. As brisk evening sea wind sweeps across the glowing orange ocean behind them, {D_FML} leans gently forward cupping both broad warm hands in a protective dome around the cake candle to shield it completely from the wind, flickering golden flame lighting up his gentle smiling eyes.",
         "3D stylized donghua wind-shielding candle shot of 3D Fu Minglang from <Picture 1>.\n[0s-1.4s] Evening sea breeze ruffles Fu Minglang's cream knit sleeves and wavy chestnut hair as he leans protectively over the birthday cake forming a tight shield with both warm hands.\n[1.4s-2.6s] Striking the small lighter cleanly inside his cupped palms, a bright steady warm golden flame blooms upright onto the candle wick untouched by the wind.\n[2.6s-3.7s] Smiling warmly at the bright steady flame, he touches the flame smoothly toward the tip of the first golden sparkler."),

    shot("K41", 3.5, "cut", False, [],
         "16:9 widescreen dazzling tactile 3D cinema macro close-up at the sunset cliffside wooden table: right beside the glowing white birthday cake, two slender golden sparklers erupt abruptly into a brilliant shower of crisp crackling molten-gold star sparks glowing vividly against the dreamy rose-orange sunset ocean bokeh behind.",
         "3D cinema dazzling sparkler ignition macro shot from <Picture 1>.\n[0s-1.4s] The warm lighter flame touches the sparkler tips—instantly erupting a vibrant crackling starburst of dazzling golden sparks shooting outward in crisp glowing arcs.\n[1.4s-2.7s] Hundreds of bright golden ember sparks dance and shimmer continuously across the frame against the blurred molten-amber ocean sunset.\n[2.7s-3.7s] Warm crackling gold light reflects vividly off the clean frosted white cake and nearby paint-flecked fingertips."),

    shot("K42", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen magical sunset 3D CG donghua medium two-shot at the cliffside wooden table! {D_QN28_ART} and {D_FML} each hold a crackling blazing golden sparkler up between them against the glowing rose-amber ocean twilight sky; showers of bright gold sparks illuminate their joyful glowing faces, paint-flecked fingers, and fluttering hair in the evening sea breeze.",
         "3D stylized donghua golden sparkler two-shot of 3D Qiao Nian and 3D Fu Minglang from <Picture 1>.\n[0s-1.5s] Holding their crackling blazing sparklers cheerfully aloft, golden sparks fountain continuously outward illuminating both their radiant smiling 3D faces.\n[1.5s-2.7s] Qiao Nian traces a joyful glowing arc through the warm twilight air while Fu Minglang watches her with deep quiet affection.\n[2.7s-3.7s] Warm evening sea breeze sweeps past carrying twinkling golden sparks toward the rose-orange ocean horizon."),

    shot("K43", 3.6, "cut", True, [QN28],
         f"16:9 widescreen deeply moving Peak-2 3D CG donghua intimate close-up of {D_QN28_ART} bathed in dancing golden sparkler light and warm rose-orange sunset ocean glow! Holding her glowing sparkler slightly below frame, she laces her paint-flecked hands gently before her, closes her luminous hazel eyes peacefully, and makes a radiant heartfelt birthday wish purely for herself—warm glowing joy contrasting 180 degrees with 2021's cold gray candle.",
         "3D stylized donghua emotional birthday wish close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Dancing golden sparkler light flickers warmly across Qiao Nian's luminous face and fluttering short chestnut hair as she gently closes her eyes making a serene peaceful wish.\n[1.5s-2.7s] Leaning subtly forward toward the bright birthday candle flame below, she puffs out a light happy breath.\n[2.7s-3.7s] Golden sparkler radiance stays brightly blazing around her as her eyelids begin opening in pure serene clarity."),

    shot("K44", 3.6, "cut", True, [QN28],
         f"16:9 widescreen unforgettable Peak-2 3D CG donghua close-up of {D_QN28_ART} opening her luminous bright hazel eyes right after blowing out her 2026 birthday candle in blazing golden sparkler glow and rich rose-orange sunset light! Her gaze is completely clear, fearless, independent, and deeply warm—gazing first toward the endless glowing sea then turning softly toward Fu Minglang with a radiant unhurried smile.",
         "3D stylized donghua fearless sunlit close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Qiao Nian opens her clear sparkling hazel eyes bathed in warm golden twilight and drifting glowing sparks, completely free of past grief.\n[1.4s-2.6s] Glancing first peacefully out over the wide glowing sea horizon, she then pivots her head gracefully right toward Fu Minglang.\n[2.6s-3.7s] A deeply confident, radiant, completely independent closed-lips smile blooms softly across her luminous 3D face."),

    shot("K45", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen warm romantic sunset 3D CG donghua medium two-shot overlooking the rose-violet twilight sea: {D_FML} reaches warmly across the wooden table gently taking {D_QN28_ART}'s paint-stained hand in his; both look out over the glowing molten-gold horizon waves as the final sparkler embers drift softly into the evening breeze.",
         "3D stylized donghua twilight hand-holding two-shot from <Picture 1>.\n[0s-1.5s] Fu Minglang gently covers Qiao Nian's warm paint-flecked hand resting on the wooden table, his thumb brushing lightly across her knuckles.\n[1.5s-2.7s] Qiao Nian turns her palm softly upward lacing her fingers securely with his, leaning slightly closer shoulder-to-shoulder.\n[2.7s-3.7s] Molten orange-and-violet sunset reflections shimmer across the endless coastal sea behind their serene silhouettes."),

    shot("K46", 3.5, "cut", False, [],
         "16:9 widescreen serene Makoto Shinkai twilight-blue coastal wide shot after sunset: soft rose-amber horizon light lingers above the calm glowing deep-blue sea while a warm trail of subtle coastal stars appears in the crisp clear evening sky, tall cliff grass swaying gently.",
         "3D cinema tranquil post-sunset coastal horizon wide shot from <Picture 1>.\n[0s-1.8s] Calm dark-blue ocean waves roll gently onto the shore reflecting the fading rose-amber sunset glow along the vast horizon.\n[1.8s-3.7s] Early crisp evening stars twinkle softly above the dark violet clouds as gentle breeze ripples the foreground cliffside grass."),

    # --- ACT 4: SECOND CHORUS & FULL SELF-HEALING MONTAGE (02:39.0 - 03:43.3, 18 shots) ---
    shot("K47", 3.5, "dissolve", True, [QN28, QN28F],
         f"16:9 widescreen vibrant bright morning 3D CG donghua medium shot inside a sunlit airy art gallery-studio hallway filled with warm sunlight streaming across crisp white walls hung with glowing colorful impasto ocean & sky oil paintings (ZERO text on wall plaques). {D_QN28_CAFE} walks calmly alongside her own vibrant completed canvases, radiant pride and peace in her warm eyes.",
         "3D stylized donghua bright sunlit studio-gallery walk of 3D Qiao Nian from <Picture 1>.\n[0s-1.6s] Qiao Nian strolls lightly past her luminous colorful coastal oil paintings glowing along the sun-drenched white wall, golden morning light streaming across her cardigan.\n[1.6s-2.8s] Pausing by a vibrant golden sunrise sea canvas, she touches the clean wooden frame gently with quiet serene pride.\n[2.8s-3.7s] Turning smoothly toward the sunlit window ahead, her eyes shine brightly."),

    shot("K48", 3.5, "cut", True, [FML, FMLF],
         f"16:9 widescreen warm golden sunlit 3D CG donghua medium shot inside a cozy sunlit wooden craft-restoration workshop filled with carved timber textures and dancing wood-dust light beams. {D_FML} carefully finishes polishing a smooth custom solid-walnut picture frame on his workbench, smiling warmly as afternoon sunbeams glow across his cream cable-knit sweater.",
         "3D stylized donghua cozy workshop scene of 3D Fu Minglang crafting a frame from <Picture 1>.\n[0s-1.6s] Fu Minglang draws a soft cloth smoothly along the warm handcrafted walnut picture frame, sunlit wood dust dancing gently through golden window beams.\n[1.6s-2.8s] Lifting the polished wooden frame slightly to inspect its warm grain in the sunlight, a satisfied affectionate smile curves his lips.\n[2.8s-3.7s] Setting the cloth aside, he carries the custom frame toward the bright sunlit studio door."),

    shot("K49", 3.5, "cut", True, [QN28, FML],
         f"16:9 widescreen heartwarming sunlit 3D CG donghua medium two-shot inside Qiao Nian's bright sunlit painting studio: {D_FML} and {D_QN28_ART} together lift her freshly finished vivid golden-sea oil canvas cleanly into Fu Minglang's handcrafted walnut wood frame, warm afternoon sunlight pouring through open windows illuminating their smiling faces.",
         "3D stylized donghua collaborative framing two-shot from <Picture 1>.\n[0s-1.5s] Holding opposite edges together, Qiao Nian and Fu Minglang slide the radiant impasto ocean painting snugly into the polished walnut wood frame.\n[1.5s-2.7s] Stepping half a pace back together to inspect it in the warm sunlight, both break into matching delighted closed-lips smiles.\n[2.7s-3.7s] Golden floating dust motes drift gently across the bright airy studio room."),

    shot("K50", 3.5, "cut", True, [QN28, FML],
         f"16:9 widescreen joyful golden-afternoon 3D CG donghua medium tracking shot along a sunny autumn tree-lined coastal avenue showered with drifting golden ginkgo leaves (clear sunny day, ZERO rain). {D_QN28_CAFE} and {D_FML} walk happily side by side laughing naturally, golden sunlight dappling their sweaters as warm wind swirls golden autumn leaves around their feet.",
         "3D stylized donghua sunlit autumn avenue stroll two-shot from <Picture 1>.\n[0s-1.6s] Crisp golden ginkgo leaves flutter continuously downward through warm afternoon sunbeams as Qiao Nian and Fu Minglang walk briskly side-by-side laughing comfortably.\n[1.6s-2.8s] Qiao Nian reaches playfully up catching a drifting golden autumn leaf midair, turning brightly toward Fu Minglang.\n[2.8s-3.7s] Fu Minglang grins warmly adjusting her collar against the crisp autumn breeze as golden leaves swirl past."),

    shot("K51", 3.6, "cut", True, [QN28],
         f"16:9 widescreen radiant sunlit 3D CG donghua close-up of {D_QN28_CAFE} standing beneath blazing golden autumn ginkgo trees holding a glowing fan-shaped golden leaf up against the sun; brilliant amber sunlight filters translucently through the leaf illuminating her bright clear hazel eyes and effortless sunlit smile.",
         "3D stylized donghua golden ginkgo close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Holding the translucent golden ginkgo leaf up toward warm afternoon sunlight, Qiao Nian gazes brightly through the glowing amber light while autumn leaves drift past behind her.\n[1.5s-2.7s] Lowering the leaf gently, her layered chestnut hair lifts smoothly in the golden breeze.\n[2.7s-3.7s] Her bright hazel eyes shimmer with pure joyful serenity and closed-lips warmth."),

    shot("K52", 3.6, "cut", True, [FML],
         f"16:9 widescreen tender sunlit 3D CG donghua close-up of {D_FML} standing beneath the golden autumn ginkgo canopy looking lovingly off-frame toward Qiao Nian, golden autumn leaves drifting slowly past his shoulder as warm sunbeams catch his tousled wavy chestnut hair and gentle devoted golden-brown eyes.",
         "3D stylized donghua tender close-up of 3D Fu Minglang in autumn sunlight from <Picture 1>.\n[0s-1.5s] Golden ginkgo leaves drift smoothly across sunlit bokeh behind Fu Minglang as he gazes warmly toward Qiao Nian off-frame.\n[1.5s-2.8s] Warm sunlight glows brightly over his cream cable-knit sweater and chestnut hair as his affectionate closed-lips smile deepens naturally.\n[2.8s-3.7s] He steps gently forward toward her out of the golden leaf canopy."),

    shot("K53", 3.5, "cut", True, [QN28, FML],
         f"16:9 widescreen cozy golden-hour 3D CG donghua medium two-shot at the breezy wooden harbor promenade overlooking glittering autumn sea waves. {D_QN28_CAFE} leans comfortably against the sunlit wooden rail resting her elbow beside {D_FML}; he hands her a warm roasted sweet-tea drink and wraps his arm warmly across her shoulders as golden sea reflections dance behind them.",
         "3D stylized donghua golden harbor promenade two-shot from <Picture 1>.\n[0s-1.5s] Sparkling golden afternoon sea waves glitter behind the wooden harbor rail as Fu Minglang passes Qiao Nian a warm drink and draws gently beside her.\n[1.5s-2.7s] Qiao Nian leans comfortably against his warm cream sweater shoulder gazing peacefully over the shimmering bay.\n[2.7s-3.7s] Sea gulls glide gracefully across the bright sunlit autumn sky overhead."),

    shot("K54", 3.5, "cut", True, [QN28],
         f"16:9 widescreen luminous coastal 3D CG donghua medium close-up back on the sunny autumn cliff meadow at bright clear morning: {D_QN28_ART} mixes glowing radiant cadmium-yellow and cerulean pigments with swift joyful brush strokes on her wooden palette, sunlit ocean wind billowing her crisp rolled white linen sleeves.",
         "3D stylized donghua sunlit cliff painting close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Qiao Nian swirls radiant golden-yellow and bright azure pigments smoothly across her wooden palette as crisp morning breeze ripples her linen sleeves.\n[1.5s-2.7s] Raising her brush cleanly toward the sunlit canvas, her eyes glow with calm seasoned creative mastery.\n[2.7s-3.7s] Sparkling coastal clouds drift across the vivid blue morning sky behind her."),

    shot("K55", 3.6, "cut", True, [QN28, QN28F],
         f"16:9 widescreen sweeping sunlit 3D CG donghua medium-wide shot on the bright coastal cliff: {D_QN28_ART} completes the final shimmering golden sunbeam stroke across her big radiant ocean-sunrise oil painting standing on the wooden easel, stepping back slightly with a glowing proud smile while cobalt ocean surf crashes far below.",
         "3D stylized donghua painting-completion shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Qiao Nian lays one final glowing golden-white highlight stroke cleanly across the crest of the painted sunrise sea wave.\n[1.5s-2.7s] Lowering her brush and stepping smoothly back one pace, she gazes at her finished masterpiece with deep luminous pride.\n[2.7s-3.7s] Ocean breeze lifts her short chestnut hair and paint-splattered apron vibrantly against the bright coastal sky."),

    shot("K56", 3.5, "cut", True, [QN28],
         f"16:9 widescreen fleeting poetic memory-contrast 3D CG donghua close-up (soft pale cool-silver glow fading into bright golden warmth): brief 3-second quiet look back at 23-year-old pale long-haired Qiao Nian turning gently away in muted gray light, then bright warm golden light sweeping cleanly across her face turning her gaze peaceful and unburdened.",
         "3D stylized donghua poetic memory-release close-up from <Picture 1>.\n[0s-1.5s] Soft cool silver light gently traces her quiet nostalgic profile as memories of young heartbreak drift softly past.\n[1.5s-2.8s] Warm radiant golden afternoon sunlight sweeps smoothly across frame washing away all cool shadows completely.\n[2.8s-3.7s] Her calm eyes brighten into crystal clarity with a gentle knowing closed-lips smile."),

    shot("K57", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen radiant golden-hour 3D CG donghua medium close-up two-shot on the sunlit coastal cliff meadow: {D_QN28_ART} leans happily back against {D_FML}'s side as both look warmly at the finished sunlit ocean painting on the easel; sea breeze ruffles their hair while glowing orange-gold sunset clouds begin blooming across the sky.",
         "3D stylized donghua golden cliffside two-shot admiring the painting from <Picture 1>.\n[0s-1.5s] Standing shoulder to shoulder before the finished vibrant oil painting, Fu Minglang gently tilts his head resting briefly beside Qiao Nian's hair.\n[1.5s-2.7s] Qiao Nian smiles brightly pointing lightly toward the painted golden horizon mirroring the real blazing sunset sea behind them.\n[2.7s-3.7s] Warm coastal breeze sweeps tall meadow grass across golden sunlit bokeh."),

    shot("K58", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen jubilant golden-sunset 3D CG donghua medium-wide shot on the open grassy coastal cliff! Hand in hand, {D_QN28_ART} and {D_FML} jog lightly and freely along the sunlit meadow crest silhouetted by blazing golden-pink sunset rays, laughing freely as ocean wind whips her canvas apron and hair against the vast shimmering sea.",
         "3D stylized donghua joyous cliffside run two-shot from <Picture 1>.\n[0s-1.6s] Holding hands tightly, Qiao Nian and Fu Minglang run lightly across the sunlit golden-green cliff meadow crest as ocean breeze whips her apron and hair vividly.\n[1.6s-2.8s] Slowing to a joyful breathless stop overlooking the blazing sunset ocean, Qiao Nian spins lightly half a turn smiling brightly at him.\n[2.8s-3.7s] Dazzling golden sunset flares across the rolling waves behind their luminous silhouettes."),

    shot("K59", 3.5, "cut", True, [QN28],
         f"16:9 widescreen breathtaking golden-sunset 3D CG donghua tight close-up of {D_QN28_ART} standing facing the glowing orange ocean breeze, warm sunset gold rim-lighting her flying chestnut short hair and sparkling eyes; she presses her right hand lightly over her own heart taking a deep proud breath of pure self-love and peace.",
         "3D stylized donghua self-empowered close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.4s] Blazing sunset wind sweeps gracefully through Qiao Nian's short chestnut hair as she presses her paint-flecked right hand gently over her own heart.\n[1.4s-2.7s] Inhaling deeply with calm sparkling hazel eyes, she feels complete, whole, and utterly protected by her own strength.\n[2.7s-3.7s] A luminous serene closed-lips smile warms her face against the glowing orange ocean sky."),

    shot("K60", 3.5, "cut", True, [QN28, FML],
         f"16:9 widescreen glowing twilight 3D CG donghua close-up two-shot beside the sunlit ocean cliff: {D_FML} gently tucks a wind-blown chestnut hair lock behind {D_QN28_ART}'s ear with warm tender fingers, both gazing into each other's smiling eyes with calm unhurried trust as warm golden sunset bokeh dances behind them.",
         "3D stylized donghua tender sunset two-shot from <Picture 1>.\n[0s-1.5s] Fu Minglang gently lifts his hand tucking a wind-lifted chestnut strand neatly behind Qiao Nian's ear.\n[1.5s-2.7s] Qiao Nian leans softly toward his warmth gazing calmly and deeply into his kind golden-brown eyes.\n[2.7s-3.7s] Both smile tenderly with closed lips as warm sunset ocean reflections glow vividly behind them."),

    shot("K61", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen romantic silhouetted golden-sunset 3D CG donghua medium two-shot on the breezy cliffside meadow: {D_FML} wraps his arms gently around {D_QN28_ART} in a warm steady embrace against the blazing rose-amber ocean sunset, her cheek resting serenely against his cream knit sweater as tall golden cliff grass sways around them.",
         "3D stylized donghua warm sunset embrace two-shot from <Picture 1>.\n[0s-1.6s] Fu Minglang draws Qiao Nian softly into a steady reassuring embrace silhouetted by molten-amber sunset sunlight.\n[1.6s-2.8s] Qiao Nian closes her eyes peacefully smiling softly against his warm cream cable-knit shoulder while sea breeze stirs her short hair.\n[2.8s-3.7s] Camera orbits smoothly around them framed by glittering golden ocean waves and glowing evening clouds."),

    shot("K62", 3.6, "cut", False, [],
         "16:9 widescreen luminous Makoto Shinkai golden twilight wide shot of rolling autumn ocean waves catching molten amber and deep indigo twilight colors beneath a serene glowing sky, gentle white seafoam glistening continuously.",
         "3D cinema golden twilight ocean waves shot from <Picture 1>.\n[0s-1.8s] Rolling deep-blue twilight waves shimmer continuously with molten amber-gold reflections across the wide ocean surface.\n[1.8s-3.7s] Soft white surf washes peacefully along the coastal rocks beneath glowing peach-violet evening clouds."),

    shot("K63", 3.6, "cut", True, [QN28],
         f"16:9 widescreen serene golden-afternoon 3D CG donghua close-up returning smoothly to the warm wooden book-cafe (matching K01-K02!). {D_QN28_CAFE} sits calmly at the sunlit window table gazing gently down at her cup as the final chorus swells, eyes completely clear, tranquil, and radiant with zero lingering regret.",
         "3D stylized donghua serene return to the sunlit book-cafe from <Picture 1>.\n[0s-1.5s] Warm afternoon sunbeams stream across Qiao Nian's calm luminous face inside the cozy wooden book-cafe as floating dust motes drift softly.\n[1.5s-2.7s] Hearing the final phrase of the old vinyl melody, she smiles lightly with total effortless peace.\n[2.7s-3.7s] Setting her empty coffee cup cleanly onto its saucer, she rises gracefully from the window table."),

    shot("K64", 3.5, "cut", True, [QN28, QN28F],
         f"16:9 widescreen poised sunlit 3D CG donghua medium shot inside the warm walnut book-cafe: {D_QN28_CAFE} walks gracefully over to the sunlit wooden turntable counter where the vintage black vinyl record (plain matte terracotta-red center label, ZERO text) is spinning near its very final inner groove.",
         "3D stylized donghua shot of 3D Qiao Nian approaching the turntable from <Picture 1>.\n[0s-1.5s] Qiao Nian steps lightly across the sunlit wooden cafe floor toward the spinning vintage turntable bathed in golden afternoon light.\n[1.5s-2.7s] Pausing calmly before the spinning black vinyl record, she reaches her slender right hand gracefully toward the chrome tonearm.\n[2.7s-3.7s] Sunlit dust motes float steadily across the warm walnut bar around her calm smile."),

    # --- ACT 5: LIFTING THE NEEDLE, WALKING OUT INTO SUNLIGHT & COASTAL FINALE (03:43.3 - 04:55.7, 20 shots) ---
    shot("K65", 3.6, "dissolve", True, [QN28],
         "16:9 widescreen crisp poetic 3D cinema macro close-up at the sunlit book-cafe turntable (ZERO text on plain terracotta center circle): Qiao Nian's slender 3D right fingertips (warm oatmeal knit cardigan cuff) gently lift the brushed chrome tonearm cleanly off the spinning black vinyl record and guide it smoothly back onto its resting clip as the vinyl coasts to a complete quiet stop.",
         "3D cinema macro close-up of lifting the vinyl tonearm from <Picture 1>.\n[0s-1.4s] Qiao Nian's slender fingertips pinch the brushed chrome tonearm gently and lift it cleanly upward off the spinning black vinyl grooves.\n[1.4s-2.7s] Guiding the tonearm smoothly back onto its metal rest, the spinning terracotta-center vinyl slows steadily down to a peaceful complete stop.\n[2.7s-3.7s] Warm golden sunbeams glint across the motionless glossy vinyl symbolizing total graceful closure."),

    shot("K66", 3.5, "cut", True, [QN28],
         f"16:9 widescreen luminous sunlit 3D CG donghua close-up inside the cozy book-cafe: having cleanly stopped the old song, {D_QN28_CAFE} exhales softly with a bright relaxed smile, slings her natural beige canvas tote bag smoothly over her shoulder, and turns toward the sunlit glass cafe exit door.",
         "3D stylized donghua close-up of 3D Qiao Nian leaving the turntable from <Picture 1>.\n[0s-1.4s] Stepping calmly away from the stopped turntable, Qiao Nian slings her beige canvas tote bag effortlessly over her oatmeal knit shoulder.\n[1.4s-2.7s] Golden afternoon sunlight catches her warm sparkling hazel eyes and breezy chestnut short hair as she smiles with pure freedom.\n[2.7s-3.7s] She walks briskly and lightly toward the sunlit glass front door of the book-cafe."),

    shot("K67", 3.6, "cut", True, [QN28, QN28F],
         f"16:9 widescreen poetic 3D CG donghua medium close-up at the tall glass exit door of the sunlit book-cafe: {D_QN28_CAFE} pauses half a step before the glass, gazing softly at her own glowing radiant reflection overlaid against the bright golden autumn sidewalk outside—smiling gently at the healed woman she became.",
         "3D stylized donghua glass-reflection reconciliation shot of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Pausing briefly before the sunlit glass cafe door, Qiao Nian meets her own clear glowing reflection shimmering softly in the afternoon pane.\n[1.5s-2.7s] Giving a faint tender closed-lips smile of peace to her past self reflected in the glass, she raises her right hand onto the brass door handle.\n[2.7s-3.7s] Outside beyond the bright glass, golden autumn street leaves flutter softly in crisp sunshine."),

    shot("K68", 3.5, "cut", True, [FML, FMLF],
         f"16:9 widescreen radiant sunlit 3D CG donghua medium shot looking right through the clear cafe glass toward the golden-leaf autumn sidewalk outside: bathed in dazzling afternoon sunlight, {D_FML} stands waiting warmly outside holding two warm takeaway paper coffee cups (plain cream cups, ZERO logos/text), spotting Qiao Nian inside and raising one hand in a cheerful sunlit wave.",
         "3D stylized donghua sunlit sidewalk shot of 3D Fu Minglang waiting outside from <Picture 1>.\n[0s-1.5s] Standing outside on the sunlit autumn-leaf sidewalk holding two plain warm coffee cups, Fu Minglang spots Qiao Nian approaching the glass door.\n[1.5s-2.7s] His warm golden-brown eyes light up brightly as he lifts one hand giving her an easy welcoming wave while golden leaves drift softly past.\n[2.7s-3.7s] Crisp afternoon sunbeams flare warmly across his cream cable-knit sweater and tousled wavy chestnut hair."),

    shot("K69", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen exhilarating sunlit 3D CG donghua medium tracking shot as {D_QN28_CAFE} pushes the glass book-cafe door wide open—brass door chime swaying lightly overhead—and strides cleanly out into blazing warm golden autumn afternoon sunlight straight toward smiling {D_FML} holding warm drinks on the leaf-dappled street!",
         "3D stylized donghua joyous doorway exit shot from <Picture 1>.\n[0s-1.4s] Qiao Nian pushes the bright glass cafe door decisively wide open, warm sunlight rushing across her smiling face as the little overhead brass bell sways gently.\n[1.4s-2.7s] Stepping lightly out onto the golden autumn-leaf sidewalk, she walks happily right up to Fu Minglang who hands her a warm cup with a wide affectionate smile.\n[2.7s-3.7s] Golden sunlit street foliage shimmers radiantly behind them as they turn together toward the bright avenue."),

    shot("K70", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen sunny joyful 3D CG donghua medium two-shot walking down the glowing autumn-leaf street away from the book-cafe: {D_QN28_CAFE} takes a happy sip of her warm coffee while {D_FML} walks close beside her, golden autumn leaves swirling gently across the sun-dappled pavement.",
         "3D stylized donghua sunlit street walk two-shot from <Picture 1>.\n[0s-1.6s] Walking side-by-side down the sun-drenched autumn street, Qiao Nian sips happily from her warm cup while golden ginkgo leaves drift continuously down around them.\n[1.6s-2.8s] Fu Minglang glances over smiling warmly and gently brushes a tiny fallen yellow leaf off her oatmeal cardigan shoulder.\n[2.8s-3.7s] Both laugh softly stepping smoothly onward into warm bright afternoon lens flare."),

    shot("K71", 3.6, "dissolve", True, [QN28],
         "16:9 widescreen iconic poetic Makoto Shinkai 3D cinema macro close-up back on the radiant sunrise coastal cliff meadow (180-degree reversal of K04 scrubbing!): Qiao Nian's graceful 3D right hand—still bearing proud natural flecks of cobalt blue and warm gold oil paint on her slender fingers—rises boldly against blazing molten-gold sunrise sunbeams, spreading all five fingers wide to embrace the free golden sunlight!",
         "3D cinema iconic backlit paint-stained hand close-up from <Picture 1>.\n[0s-1.5s] Qiao Nian raises her right hand proudly up against the blazing golden morning sun, vivid specks of cobalt blue and ochre paint catching brilliant sunlight.\n[1.5s-2.7s] She slowly spreads all five slender fingers wide open, letting radiant beams of molten-gold sunrise flare magically through her fingers.\n[2.7s-3.7s] Sparkling golden morning ocean bokeh shimmers vividly beyond her free open palm."),

    shot("K72", 3.6, "cut", True, [QN28],
         f"16:9 widescreen luminous radiant 3D CG donghua close-up of {D_QN28_ART} standing on the breezy golden sunrise coastal cliff lowering her sunlit paint-flecked hand, warm morning wind sweeping fluidly through her layered chestnut short hair as her sparkling hazel eyes gaze serenely across the boundless golden sea, pure fearless peace in her radiant smile.",
         "3D stylized donghua sunrise portrait close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Lowering her sunlit hand gracefully, Qiao Nian turns her luminous face squarely into the crisp golden morning ocean wind.\n[1.5s-2.8s] Breezy layered chestnut hair streams vibrantly around her rosy porcelain cheeks as golden morning sunbeams light up her sparkling hazel eyes.\n[2.8s-3.7s] A pure, unhurried, deeply joyful closed-lips smile shines effortlessly across her face."),

    shot("K73", 3.6, "cut", True, [QN28, FML],
         "16:9 widescreen tender golden-sunrise 3D CG donghua tight close-up of their hands beside the breezy cliff edge: Fu Minglang's warm steady right hand (cream chunky-knit sleeve, leather wrist cord) gently reaches in and laces cleanly through Qiao Nian's paint-stained fingers (white rolled linen sleeve), resting together bathed in dazzling morning gold ocean light.",
         "3D stylized donghua sunrise hands-lacing close-up from <Picture 1>.\n[0s-1.5s] Fu Minglang's warm hand reaches smoothly into frame gently catching Qiao Nian's paint-flecked hand in blazing golden morning backlight.\n[1.5s-2.8s] Their fingers lace comfortably and securely together as warm sunrise ocean reflections shimmer in dreamy bokeh behind.\n[2.8s-3.7s] Camera pulls gently slightly wider revealing their steady joined stride along the grassy cliff."),

    shot("K74", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen serene sunlit 3D CG donghua medium rear-three-quarter two-shot standing side by side on the lush golden-green coastal cliff edge facing the dazzling sunrise sea! Holding hands comfortably, {D_QN28_ART} and {D_FML} stand equal and relaxed gazing out at the blindingly beautiful molten-gold light ribbon stretching across the deep cobalt ocean as crisp wind ruffles their hair and clothes.",
         "3D stylized donghua serene cliffside rear two-shot from <Picture 1>.\n[0s-1.7s] Standing shoulder to shoulder holding hands at the cliff meadow edge, Qiao Nian's paint-splattered apron and short chestnut hair flutter vibrantly in the fresh morning sea breeze.\n[1.7s-2.9s] Below, sparkling deep-blue waves roll steadily across a broad gleaming ribbon of golden sunrise reflections.\n[2.9s-3.7s] Fu Minglang squeezes her hand lightly as both gaze peacefully toward the endless radiant horizon."),

    shot("K75", 3.5, "cut", False, [],
         "16:9 widescreen radiant sunlit 3D cinema medium close-up on the breezy coastal cliff meadow: standing firmly on its wooden outdoor easel bathed in blazing golden morning sun sits Qiao Nian's fully completed vivid oil painting—a passionate swirling impasto masterpiece of molten-gold sunrise waves, cobalt surf, and soaring white seabirds, the easel's loose canvas ribbon fluttering gently in the sea breeze.",
         "3D cinema sunlit completed painting easel shot from <Picture 1>.\n[0s-1.7s] Crisp morning sunlight glows richly across every lush impasto cobalt-and-gold stroke of the completed sunrise ocean canvas while cloth ties on the wooden easel flutter briskly in the sea wind.\n[1.7s-3.7s] Tall golden meadow grass sways rhythmically around the easel legs against the sparkling blue real ocean directly behind."),

    shot("K76", 3.6, "cut", True, [QN28],
         f"16:9 widescreen heartwarming sunlit 3D CG donghua close-up of {D_QN28_ART} glancing softly back over her shoulder toward the camera's off-axis golden horizon with bright clear eyes, wind lifting her chestnut bangs—whispering silently in expression 'it has all passed' with total luminous grace and peace.",
         "3D stylized donghua radiant closure close-up of 3D Qiao Nian from <Picture 1>.\n[0s-1.5s] Turning gracefully half-way with golden morning sunlight rim-lighting her breezy chestnut hair, Qiao Nian gazes softly out across the bright sunlit meadow.\n[1.5s-2.8s] Her clear sparkling hazel eyes crinkle softly into a deeply serene, completely healed closed-lips smile.\n[2.8s-3.7s] Warm sunlit wind particles drift gently across frame as she turns peacefully back toward the golden sea."),

    shot("K77", 3.6, "cut", True, [FML],
         f"16:9 widescreen warm sunlit 3D CG donghua close-up of {D_FML} standing beside her on the breezy golden morning cliff looking softly at her with effortless unhurried tenderness, bright golden sunrise rays lighting up his tousled wavy chestnut hair and kind smiling golden-brown eyes.",
         "3D stylized donghua warm morning close-up of 3D Fu Minglang from <Picture 1>.\n[0s-1.6s] Crisp golden morning sea breeze stirs Fu Minglang's tousled wavy chestnut hair as warm sunlight illuminates his kind relaxed face.\n[1.6s-2.8s] Watching Qiao Nian beside him with quiet joyful warmth, his gentle closed-lips smile deepens naturally.\n[2.8s-3.7s] Sparkling coastal ocean light shimmers vividly behind him across clear blue sky."),

    shot("K78", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen luminous golden-morning 3D CG donghua medium two-shot on the sunlit cliffside meadow: {D_QN28_ART} and {D_FML} lean together comfortably smiling beside the radiant completed ocean oil painting on the wooden easel, bright white clouds and sparkling turquoise surf stretching endlessly behind them.",
         "3D stylized donghua sunny cliffside portrait two-shot from <Picture 1>.\n[0s-1.6s] Standing relaxed beside the vibrant completed sunrise ocean easel, Qiao Nian rests her head briefly against Fu Minglang's cream knit shoulder.\n[1.6s-2.8s] Both smile warmly out across the glittering sunlit ocean as lively morning breeze ripples the meadow grass and her apron.\n[2.8s-3.7s] A pair of crisp white seabirds glides gracefully across the clear sunlit sky above them."),

    shot("K79", 3.5, "cut", False, [],
         "16:9 widescreen exhilarating Makoto Shinkai sunny coastal sky shot: three graceful pure-white seabirds soar freely across a breathtaking crystal-clear azure morning sky streaked with luminous golden-white clouds above the sparkling ocean.",
         "3D cinema soaring seabirds sky shot from <Picture 1>.\n[0s-1.8s] Three pure-white seabirds glide smoothly and effortlessly across blazing golden morning sunbeams against crisp azure sky and bright drifting clouds.\n[1.8s-3.7s] Camera sweeps gracefully with their free upward flight over the shimmering sunlit horizon."),

    shot("K80", 3.6, "cut", False, [],
         "16:9 widescreen warm sunlit 3D cinema close-up looking across the swaying golden-green autumn meadow grass and wildflowers along the cliff crest toward the blazing sparkling golden ocean horizon as morning wind sends graceful rippling waves through the tall grass.",
         "3D cinema sunlit swaying cliff meadow shot from <Picture 1>.\n[0s-1.8s] Lively golden morning breeze sends fluid rippling waves across the tall sunlit autumn cliff grass and delicate wild blooms.\n[1.8s-3.7s] Behind the swaying golden grass, brilliant turquoise ocean surf sparkles continuously under crisp morning sunlight."),

    shot("K81", 3.6, "cut", True, [QN28, FML],
         f"16:9 widescreen wide sunlit 3D CG donghua scenic shot along the breezy coastal cliff edge: foreground left features the glowing completed sunrise-ocean oil painting standing proudly on its wooden easel; mid-ground right bathed in golden sunlight, {D_QN28_ART} and {D_FML} stand hand-in-hand overlooking the boundless sparkling sea.",
         "3D stylized donghua scenic easel-and-couple wide shot from <Picture 1>.\n[0s-1.8s] Morning wind flutters the foreground wooden easel's canvas ribbons while vibrant paint colors glow warmly in direct sunrise light.\n[1.8s-3.7s] Along the sunlit cliff edge ahead, Qiao Nian and Fu Minglang stand peacefully hand-in-hand gazing across the endless glittering golden ocean."),

    shot("K82", 3.6, "cut", False, [],
         "16:9 widescreen majestic Makoto Shinkai aerial pullback rising steadily above the sunlit golden-green autumn coastal cliff, wooden painting easel, and two peaceful hand-in-hand silhouettes overlooking the boundless dazzling cobalt sea and radiant morning sunrise clouds.",
         "3D cinema sweeping aerial pullback above the coastal cliff from <Picture 1>.\n[0s-1.8s] Camera rises smoothly upward and backward above the sunlit cliffside easel and the two peaceful silhouettes standing hand-in-hand.\n[1.8s-3.7s] Vast rolling deep-blue waves glittering with sunlit gold stretch infinitely outward beneath towering luminous morning clouds."),

    shot("K83", 3.7, "cut", False, [],
         "16:9 widescreen breathtaking high-altitude Makoto Shinkai coastline panorama stretching for miles in dazzling golden autumn morning light: winding emerald-gold cliffs, bright white surf lines curling continuously against deep sapphire ocean waters, and vast glowing clouds.",
         "3D cinema sweeping coastline panorama from <Picture 1>.\n[0s-1.9s] White ocean surf curls steadily along the sweeping sunlit autumn cliffs far below as bright golden sunbeams illuminate the endless sapphire sea.\n[1.9s-3.7s] Camera glides serenely backward immersing the frame in boundless sunlit freedom and coastal clarity."),

    shot("K84", 4.4, "dissolve", False, [],
         "16:9 widescreen tranquil radiant Makoto Shinkai finale sky-and-ocean horizon bathed in glowing molten-gold morning sunshine: calm shimmering sapphire waves reflecting a vast warm amber-gold sun rising through crystal-clear pastel dawn clouds, fading peacefully toward final silence.",
         "3D cinema serene sunrise ocean finale from <Picture 1>.\n[0s-2.2s] Gentle sparkling sapphire waves ripple continuously beneath the blazing warm morning sun rising calmly over the endless ocean horizon.\n[2.2s-4.4s] Radiant golden sunlight glows serenely across drifting pastel morning clouds as the horizon settles into boundless luminous peace."),
]

dissolves = sum(1 for s in SHOTS[1:] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song 2 Manifest: {len(SHOTS)} shots | raw_sum={raw_sum:.2f}s | dissolves={dissolves} | net_dur={net_dur:.2f}s (target 295.71s)")

manifest = {
    "song": "可以不是你",
    "slug": "s2_notyou_manju",
    "title": "可以不是你",
    "artist": "张远",
    "style_extra": "",
    "negative_extra": "rain, pouring rain, storm, vinyl text, record label letters, cafe signage text",
    "lyrics_file": "verified_full_lyrics.json",
    "characters": CHARACTERS,
    "scene_tags": [
        [2.5, 6.5, "2026 · 街角旧书咖"],
        [15.0, 19.5, "2021 · 失色的房间"],
        [44.5, 49.0, "清晨 · 剪断过往"],
        [95.0, 99.5, "盛秋 · 悬崖海岸"],
        [160.0, 165.0, "2026 · 海边日落"],
        [223.5, 228.0, "2026 · 回到晴朗现实"],
    ],
    "shots": SHOTS,
}

out_json = WORK / "manifest.json"
out_json.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {out_json} (lyrics={len(lyrics)} lines)")
