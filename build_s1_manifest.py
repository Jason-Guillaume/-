#!/usr/bin/env python3
"""Generate Song #1 《不流泪的机场》 complete 84-shot (4:48 / 288.08s) 3D Dynamic AI-Manju manifest."""
import json, shutil
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "不流泪的机场"
WORK = SONG / "manju_3d"
CHAR_SRC = SONG / "anime_3d_v1" / "chars"
CHAR_DST = WORK / "chars"
V2_KF = SONG / "pilot_v2_3dcg" / "keyframes"
V2_CLIPS = SONG / "pilot_v2_3dcg" / "clips"
M06_SRC = Path("/root/.gemini/antigravity/brain/b506c8eb-6e9f-4f4b-918b-666cf3198821/scratch/mengma_3dcg_style_test.png")
LYRICS_SRC = SONG / "anime_v1" / "verified_full_lyrics.json"

WORK.mkdir(parents=True, exist_ok=True)
CHAR_DST.mkdir(parents=True, exist_ok=True)
for fn in [
    "CHAR_YELAN_3D_DONGHUA_SHEET.png", "CHAR_YELAN_3D_PORTRAIT.png", "CHAR_YELAN_3D_DONGHUA_FULLBODY.png",
    "CHAR_CHENYU_3D_DONGHUA_SHEET.png", "CHAR_CHENYU_3D_PORTRAIT.png", "CHAR_CHENYU_3D_DONGHUA_FULLBODY.png",
]:
    if (CHAR_SRC / fn).exists() and not (CHAR_DST / fn).exists():
        shutil.copy2(CHAR_SRC / fn, CHAR_DST / fn)
shutil.copy2(LYRICS_SRC, WORK / "verified_full_lyrics.json")

YL_P = str(CHAR_DST / "CHAR_YELAN_3D_PORTRAIT.png")
YL_F = str(CHAR_DST / "CHAR_YELAN_3D_DONGHUA_FULLBODY.png")
YL_S = str(V2_KF / "S05.png")  # locked 3D CG shader style anchor
CY_P = str(CHAR_DST / "CHAR_CHENYU_3D_PORTRAIT.png")
CY_F = str(CHAR_DST / "CHAR_CHENYU_3D_DONGHUA_FULLBODY.png")
CY_S = str(V2_KF / "S01.png")  # locked 3D CG shader style anchor

YL_ATC = "exact 26-year-old 3D CG donghua heroine Ye Lan from references (midnight-navy gold-piped stand-collar ATC jacket, crisp white collared shirt with dark ribbon tie, high-waist charcoal trousers, glossy jet-black low ponytail with soft loose wisps, ZERO 2D outlines)"
YL_TRENCH = "exact 26-year-old 3D CG donghua heroine Ye Lan from references wearing an unbuttoned pale slate-blue tailored wool trench coat layered over her midnight-navy gold-piped ATC jacket and white shirt with dark ribbon tie, glossy jet-black low ponytail, NO headset, ZERO 2D outlines"
CY_COAT = "exact 28-year-old handsome 3D CG donghua captain Chen Yu from references (obsidian-charcoal double-breasted airline captain uniform overcoat with brushed pure-gold 4-stripe shoulder bars, crisp white dress shirt, dark navy tie, straight black trousers, windswept volumetric black short hair, ZERO 2D outlines)"
CY_SHIRT = "exact 28-year-old handsome 3D CG donghua captain Chen Yu from references (crisp white pilot dress shirt with brushed pure-gold 4-stripe shoulder epaulettes and dark navy tie, overcoat removed, windswept volumetric black short hair, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp, reuse_kf="", reuse_clip=""):
    d = {
        "id": sid, "out_dur": dur, "trans": trans, "is_char": is_char,
        "refs": refs, "key_prompt": kp, "vid_prompt": vp,
    }
    if reuse_kf:
        d["reuse_kf"] = str(reuse_kf)
    if reuse_clip:
        d["reuse_clip"] = str(reuse_clip)
    return d

SHOTS = [
    # ==================== ACT 1: DUSK AIRPORT & 5-MIN JETBRIDGE FAREWELL (00:00.0 - 01:07.6, 19 shots) ====================
    shot("M01", 3.8, "cut", False, [],
         "16:9 widescreen breathtaking Makoto Shinkai twilight aerial panorama over a modern international airport at deep amber-violet dusk (clear dry twilight, ZERO rain). Twin rows of golden-white runway lights stretch across the tarmac like a river of stars; a sleek silver commercial airliner taxis smoothly past glowing terminal gates.",
         "Sweeping 3D cinema wide aerial glide over the twilight airport from <Picture 1>.\n[0s-1.8s] Camera glides smoothly forward above the shimmering rows of golden-white runway guide lights as evening twilight clouds drift softly across the violet-amber sky.\n[1.8s-3.7s] Below, a silver commercial jetliner taxis steadily along the glowing tarmac with blinking wingtip lights toward the main departure runway."),

    shot("M02", 3.6, "cut", False, [],
         "16:9 widescreen luminous twilight low-angle wide shot looking up at the towering iconic 360-degree glass airport air-traffic control tower rising against a rich rose-indigo evening sky (clear dry twilight, ZERO rain). Warm cyan-amber interior radar lights glow gently inside the slanted circular glass windows while distant aircraft navigation lights cross the evening sky.",
         "Majestic 3D cinema smooth upward push-in toward the 360-degree glass control tower from <Picture 1>.\n[0s-1.8s] Evening twilight clouds drift softly behind the towering spire as a distant jetliner's blinking lights glide across the deep blue sky.\n[1.8s-3.7s] Camera pushes smoothly closer toward the luminous sloped glass control room glowing softly high above the golden runway river."),

    shot("M03", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen 3D CG donghua medium close-up inside the twilight 360-degree glass control tower (amber-violet evening sky outside spotless windows). {YL_ATC}, lifting off her black single-ear headset as she glances anxiously down at the slim wristwatch on her left wrist, sensing she only has five minutes to catch him before his flight departs.",
         "3D stylized donghua cinema shot of 3D Ye Lan from <Picture 1> finishing her handover in the twilight tower.\n[0s-1.4s] Ye Lan glances quickly down at her left wristwatch, brows furrowing slightly with urgent tender concern as evening clouds drift outside the tall windows.\n[1.4s-2.6s] She swiftly lifts her matte-black headset off her head and sets it neatly beside the glowing dark console.\n[2.6s-3.7s] Turning sharply toward the side rack, her glossy ponytail swings dynamically as she reaches eagerly forward."),

    shot("M04", 3.5, "cut", True, [YL_P, YL_F],
         f"16:9 widescreen 3D CG donghua medium shot inside the twilight airport staff lounge corridor. {YL_TRENCH}, button-open pale slate-blue trench coat fluttering as she snatches up a sleek matte-black insulated coffee tumbler from the counter—a delicate gleaming metallic silver airplane-wing charm hanging visibly from a thin cord on its rim, faint warm tea steam curling as she snaps the black lid tightly shut.",
         "3D stylized donghua shot of 3D Ye Lan from <Picture 1> grabbing the hot insulated tumbler.\n[0s-1.3s] Ye Lan snaps the black lid tightly onto the matte-black tumbler, the tiny metallic silver airplane-wing charm swinging briskly against the metal side.\n[1.3s-2.5s] Cradling the warm tumbler securely against her chest, she pulls her pale slate-blue trench coat smoothly onto her shoulders.\n[2.5s-3.7s] Spinning eagerly toward the glass corridor door, she breaks into a brisk purposeful stride."),

    shot("M05", 3.4, "cut", True, [YL_P, YL_F],
         f"16:9 widescreen dynamic 3D CG donghua medium shot of {YL_TRENCH} pushing open the wide glass-and-steel staff exit door leading into the sunlit amber-dusk airport jetbridge skybridge, cradling the matte-black tumbler with tiny silver wing charm in her hands, sunset glare streaming across the bright glass hallway.",
         "3D stylized donghua tracking shot of 3D Ye Lan from <Picture 1> bursting into the dusk glass jetbridge.\n[0s-1.2s] Ye Lan leans her shoulder forward pushing the tall glass staff door wide open as warm golden sunset light floods across her face and trench coat.\n[1.2s-2.5s] Stepping swiftly into the bright corridor, her glossy dark ponytail fans behind her while she scans urgently down the long glass walkway.\n[2.5s-3.7s] Spotting someone ahead, her eyes brighten eagerly and she accelerates straight into a quick run."),

    shot("M06", 3.5, "cut", True, [YL_P, YL_S], "",
         "3D stylized donghua forward-leading tracking shot of 3D Ye Lan from <Picture 1> sprinting down the golden-dusk glass jetbridge carrying the matte-black silver-wing tumbler.\n[0s-1.4s] Ye Lan runs swiftly forward down the warm dusk glass walkway cradling the black tumbler with its glinting silver airplane charm; her pale slate-blue trench coat and glossy dark ponytail stream dynamically behind her.\n[1.4s-2.6s] Bright golden sunset pillars and parked twilight jets glide rapidly past outside the floor-to-ceiling windows.\n[2.6s-3.7s] Her eyes lock eagerly onto someone just ahead as she begins leaning back slightly to slow her brisk run.",
         reuse_kf=M06_SRC),

    shot("M07", 3.5, "cut", True, [CY_P, CY_F],
         f"16:9 widescreen dynamic 3D CG donghua medium tracking shot in the opposite section of the dusk glass airport jetbridge. {CY_COAT}, striding swiftly forward pulling his sleek matte-black hard-shell flight roller suitcase (tiny gleaming metallic silver airplane-wing charm dangling on the zipper), glancing quickly down at his left wrist pilot watch with urgent focus; golden-amber dusk tarmac glows outside the glass wall.",
         "3D stylized donghua tracking shot of 3D Captain Chen Yu from <Picture 1> striding briskly down the dusk jetbridge.\n[0s-1.3s] Chen Yu strides purposefully forward pulling his black flight roller suitcase as his tailored dark wool coat flares crisply and dusk tarmac lights glide past outside the glass.\n[1.3s-2.5s] Lifting his left wrist briefly to check the time, his handsome brows knit with quiet departure urgency.\n[2.5s-3.7s] Hearing quick footsteps ahead, he snaps his head swiftly up and his steady eyes suddenly light up warmly."),

    shot("M08", 3.6, "cut", True, [YL_P, CY_P],
         f"16:9 widescreen cinematic 3D CG donghua medium two-shot at the wide sunlit glass corner of the airport jetbridge at golden dusk. Facing each other two feet apart: on the left {YL_TRENCH} breathing lightly after running, holding out the matte-black insulated tumbler (tiny silver wing charm dangling); on the right {CY_COAT} halting his flight roller case, gazing down at her with melting warmth and gentle apology as dusk tarmac lights streak softly outside the glass.",
         "3D stylized donghua two-shot of 3D Ye Lan and 3D Chen Yu from <Picture 1> meeting breathlessly in the dusk jetbridge.\n[0s-1.4s] Ye Lan steps smoothly to a halt directly before Chen Yu, catching her breath with a bright radiant smile as she extends the warm matte-black tumbler toward him.\n[1.4s-2.6s] Chen Yu releases his suitcase handle slightly and steps half a pace closer, his tired eyes softening completely with quiet tender warmth.\n[2.6s-3.7s] Golden dusk headlights from a distant taxiing jet glide across the glass wall behind them as he reaches out both hands toward the tumbler."),

    shot("M09", 3.4, "cut", True, [YL_P, CY_P],
         "16:9 widescreen intimate 3D CG donghua macro close-up strictly on their hands exchanging the matte-black insulated tumbler inside the warm dusk glass jetbridge (NO faces needed, focus on sleeves & hands). Ye Lan's slender 3D fingers emerging from her pale slate-blue trench coat cuff hold the black tumbler with its gleaming metallic silver airplane-wing charm; Chen Yu's warm broader 3D hands in dark obsidian captain coat cuffs wrap gently and completely over her cool fingers around the tumbler. Warm amber dusk bokeh glows behind the glass.",
         "3D stylized donghua intimate macro close-up of their hands around the silver-wing tumbler from <Picture 1>.\n[0s-1.3s] Chen Yu's broader hands close warmly and securely over Ye Lan's slender fingers gripping the matte-black tumbler; the tiny silver airplane-wing charm sways gently catching golden dusk light.\n[1.3s-2.6s] He holds her fingers pressed against the warm tumbler for one deeply tender lingering beat, his thumb brushing softly over the back of her hand.\n[2.6s-3.7s] Dusk tarmac bokeh drifts softly outside the glass as her fingers slowly begin sliding free."),

    shot("M10", 3.5, "cut", True, [YL_P, CY_P],
         f"16:9 widescreen warm tender 3D CG donghua medium close-up two-shot inside the dusk glass jetbridge. {YL_TRENCH} reaches both slender hands up to gently smooth and straighten the deep navy silk tie and collar of {CY_COAT} while holding back wistfulness with a bright brave closed-lips smile; Chen Yu gazes softly down at her face, holding the black silver-wing tumbler securely in his left hand.",
         "3D stylized donghua romantic close-up of 3D Ye Lan straightening 3D Chen Yu's tie from <Picture 1>.\n[0s-1.4s] Ye Lan lifts her slender hands gently smoothing Chen Yu's dark navy tie and double-breasted lapel with quiet affectionate care.\n[1.4s-2.6s] Looking up into his eyes, her eyelashes glisten faintly for a fraction of a second—she quickly tilts her chin up slightly blinking back the mist and blossoms into a bright brave smile.\n[2.6s-3.7s] Chen Yu gives a soft fond nod, warm dusk light illuminating their 3D hair strands as golden light glides outside the glass."),

    shot("M11", 3.3, "cut", True, [CY_P, YL_P],
         f"16:9 widescreen poignant 3D CG donghua medium two-shot in the dusk jetbridge corridor. Behind Chen Yu's right shoulder, a circular pure-amber boarding-gate indicator beacon pulses softly beside the dim glass boarding tunnel entrance (STRICTLY ZERO text or gate numbers). {CY_COAT} holding the matte-black tumbler and roller case handle looks back at {YL_TRENCH} with reluctant quiet apology as she gives his wool-coated forearm a light encouraging nudge toward the tunnel.",
         "3D stylized donghua shot of 3D Ye Lan urging 3D Chen Yu toward departure from <Picture 1>.\n[0s-1.2s] The round amber boarding indicator beacon pulses rhythmically behind them; both glance briefly toward the dim boarding tunnel.\n[1.2s-2.5s] Ye Lan keeps a bright brave closed-lips smile and gives Chen Yu's forearm a gentle encouraging nudge toward the tunnel while stepping half a pace back.\n[2.5s-3.7s] Chen Yu tightens his grip on the black tumbler and flight suitcase handle, inhaling deeply before turning reluctantly toward the dim passage."),

    shot("M12", 3.5, "cut", True, [CY_P, CY_F],
         f"16:9 widescreen atmospheric 3D CG donghua medium-wide shot inside the cool-lit metallic glass boarding tunnel leading toward the aircraft at blue dusk. Seen from three-quarter rear walking away, {CY_COAT} pulls his matte-black flight roller suitcase (tiny gleaming silver wing charm swinging subtly on zipper) and carries the black tumbler, striding purposefully down the shadowed corridor while golden runway twilight glints through narrow glass slits.",
         "3D stylized donghua tracking shot behind 3D Chen Yu walking down the boarding tunnel from <Picture 1>.\n[0s-1.6s] Chen Yu walks steadily away down the cool dim glass-ribbed boarding passage pulling his black rolling flight suitcase, tailored dark wool coat swinging smoothly with each stride.\n[1.6s-2.8s] Five paces in, his stride slows noticeably and he comes to a brief reluctant halt inside the shadowed corridor.\n[2.8s-3.7s] He begins pivoting his head and shoulders smoothly back over his left shoulder toward the sunlit glass corner behind him."),

    shot("M13", 3.5, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen emotionally piercing 3D CG donghua close-up over-the-shoulder look-back inside the dim boarding tunnel. {CY_COAT} turns his sculpted head back over his dark wool shoulder toward camera, cool blue tunnel light sculpting his sharp jawline while faint warm twilight catches his deep steady eyes filled with quiet unspoken longing and reassurance, lips gently closed.",
         "3D stylized donghua emotional look-back close-up of 3D Chen Yu from <Picture 1>.\n[0s-1.4s] Turning his head cleanly over his shoulder toward Ye Lan behind the glass, Chen Yu holds her gaze with deep restrained tenderness and quiet reassurance.\n[1.4s-2.6s] His dark brows soften briefly and the faintest warm closed-lips smile touches his mouth as dusk light glints softly in his eyes.\n[2.6s-3.7s] Giving one steady solemn nod of promise, he slowly turns his head forward again to continue boarding."),

    shot("M14", 3.6, "cut", True, [YL_P, YL_F],
         f"16:9 widescreen poignant 3D CG donghua medium shot looking through the clear glass boarding partition at {YL_TRENCH} standing straight inside the cool-white jetbridge corridor at deep twilight. Her right hand is raised high waving steadily with a bright, brave, unwavering smile while faint golden reflections of the distant tarmac drift across the glass pane between them.",
         "3D stylized donghua locked medium shot of 3D Ye Lan waving behind the glass from <Picture 1>.\n[0s-1.5s] Standing tall behind the clear corridor glass, Ye Lan waves her raised right hand gently side to side, maintaining a radiant courageous smile watching him go.\n[1.5s-2.8s] Faint reflections of dusk airport lights shimmer smoothly across the glass pane as her waving hand gradually slows.\n[2.8s-3.7s] The moment he passes completely out of view, the bright smile abruptly drains from her lips and her raised arm begins dropping heavily."),

    shot("M15", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen heartbreaking 3D CG donghua tight close-up inside the empty cool-blue twilight jetbridge right after he disappears. {YL_TRENCH} has spun her back away from the glass boarding door; her glossy dark ponytail swings against her cheek as she bows her head slightly and presses the knuckles of her right hand firmly against the corner of her reddening eyes, biting back every single tear so not one falls.",
         "3D stylized donghua heartbreaking close-up of 3D Ye Lan fighting back tears from <Picture 1>.\n[0s-1.3s] Spinning sharply away from the empty boarding corridor, Ye Lan drops her brave facade completely, bringing her right knuckles up to press firmly against her glistening reddened eye corners.\n[1.3s-2.6s] Her shoulders shudder softly once as she tilts her chin slightly upward and blinks rapidly, stubbornly forcing every tear back inside.\n[2.6s-3.7s] Drawing a deep steadying breath, she slowly lowers her hand with her eyes clear again and jaw composed, zero tears fallen."),

    shot("M16", 3.5, "cut", True, [YL_P, YL_F],
         f"16:9 widescreen resolute 3D CG donghua medium tracking shot on the sunlit-to-cobalt twilight glass stairwell ascending back up to the airport control tower. {YL_ATC}, having slipped off her pale slate-blue trench coat and folded it neatly over her left forearm, climbs the modern glass-and-steel stairs with brisk determined strides, deep indigo dusk sky and glowing golden runways spreading outside the tall stairwell windows.",
         "3D stylized donghua tracking shot of 3D Ye Lan climbing back to the control tower from <Picture 1>.\n[0s-1.6s] Ye Lan ascends the modern glass stairwell swiftly two steps at a time, folded pale trench coat draped neatly over her left arm and glossy ponytail bouncing dynamically.\n[1.6s-2.8s] Deep cobalt twilight clouds and blazing golden runways stretch wide outside the glass wall as camera tracks smoothly upward alongside her.\n[2.8s-3.7s] Reaching the top landing, her composed expression locks cleanly back into focused air-traffic controller determination."),

    shot("M17", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen atmospheric 3D CG donghua medium shot inside the dim cobalt-blue 360-degree glass airport control tower as night descends. {YL_ATC} steps briskly through the glass tower door up to her glowing cyan radar console, sliding her sleek matte-black single-ear aviation headset cleanly onto her head with both hands while sweeping twilight runway lights glitter across the curved panoramic windows.",
         "3D stylized donghua shot of 3D Ye Lan stepping onto duty in the control tower from <Picture 1>.\n[0s-1.4s] Ye Lan steps briskly up to her dark radar workstation, lifting her matte-black single-ear aviation headset smoothly onto her head and adjusting the thin boom mic.\n[1.4s-2.6s] Her fingers tap briskly across the illuminated cyan console panel as distant runway approach lights sparkle across the deep twilight glass behind.\n[2.6s-3.7s] Straightening her posture with calm professional poise, she fixes her dark almond eyes directly onto the active runway below."),

    shot("M18", 3.8, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen dramatic 3D CG donghua medium close-up inside the sleek commercial airliner cockpit lined up on the twilight departure runway (clear deep-indigo dusk sky, ZERO rain). {CY_SHIRT} seated firmly in the left captain's seat, glowing emerald-and-cyan geometric displays reflecting across his jawline (STRICTLY ZERO digits or text); his left hand grips the control yoke while his right hand pushes the twin chrome thrust levers steadily forward for takeoff.",
         "3D stylized donghua cockpit takeoff shot of 3D Captain Chen Yu from <Picture 1>.\n[0s-1.4s] Seated firmly in the left captain seat, Chen Yu pushes the twin metallic throttle levers smoothly and decisively forward with his right hand.\n[1.4s-2.6s] Outside the wide cockpit windshield, twin rows of golden runway lights begin accelerating rapidly backward as the jet builds takeoff thrust.\n[2.6s-3.7s] Chen Yu shifts his gaze straight down the speeding runway centerline, jaw steady, lips firmly closed in sharp pilot focus."),

    shot("M19", 4.1, "cut", False, [],
         "16:9 widescreen exhilarating Makoto Shinkai twilight low-angle wide shot along the glowing airport main runway at deep royal-blue dusk (clear dry twilight, ZERO rain). A sleek silver-white widebody passenger jetliner roars down the blazing golden-white runway lights and pitches its nose gracefully upward, lifting cleanly off the tarmac into the starry violet-indigo sky with glowing engine exhaust shimmer and blinking navigation lights.",
         "Sweeping 3D cinema takeoff tracking shot from <Picture 1>.\n[0s-1.5s] The sleek silver airliner accelerates down the endless river of blazing golden-white twilight runway lights, subtle heat shimmer rising from its engines.\n[1.5s-2.8s] Its nose pitches smoothly upward and the landing gear lifts cleanly off the dark asphalt into the glowing indigo twilight air.\n[2.8s-3.7s] Camera tilts gracefully upward following the jet climbing steeply into deep cobalt clouds studded with early evening stars."),

    # ==================== ACT 2: TOWER VIGIL & 10,000m CRUISE BOND (01:07.6 - 01:58.8, 15 shots) ====================
    shot("M20", 3.8, "dissolve", True, [YL_P, YL_S],
         f"16:9 widescreen deeply poetic 3D CG donghua medium over-the-shoulder shot inside the quiet dark 360-degree glass control tower at night (clear starry deep-indigo night, ZERO rain). {YL_ATC} wearing her black single-ear headset stands close to the tall sloped panoramic glass window watching Chen Yu's climbing jetliner shrink into a glowing trail of ruby-white tail lights ascending into the starry night sky; her faint translucent reflection glows softly on the glass.",
         "3D stylized donghua poetic tower shot of 3D Ye Lan watching his takeoff from <Picture 1>.\n[0s-1.5s] Outside the towering dark glass window, the tiny bright lights of the climbing airliner rise steadily higher into the starry cobalt night sky.\n[1.5s-2.7s] Ye Lan follows its ascent smoothly with her eyes, her faint graceful reflection illuminated on the dark window glass.\n[2.7s-3.7s] Camera pulls gently wider revealing the vast quiet control room surrounding her solitary upright silhouette."),

    shot("M21", 3.5, "cut", True, [YL_P, YL_S],
         "16:9 widescreen sleek 3D CG donghua tight macro shot on the dark slanted glass air-traffic radar display inside the quiet night tower (STRICTLY ZERO letters, ZERO numbers, ZERO text). Deep navy-teal concentric geometric radar rings glow cleanly with ONE single luminous warm-golden aircraft tracking dot gliding smoothly outward along a slender golden arc trajectory; Ye Lan's slender 3D fingers rest calmly beside the glowing console edge.",
         "3D stylized donghua macro radar shot from <Picture 1>.\n[0s-1.5s] A gentle rotating cyan radar sweep line glides smoothly across the concentric dark-teal geometric rings; the lone warm-golden aircraft dot advances steadily outward toward the outer perimeter.\n[1.5s-2.8s] Camera pushes subtly closer as the warm-golden dot leaves a faint glowing arc trail gliding silently toward the far edge of the screen.\n[2.8s-3.7s] Ye Lan's slender fingertips tighten softly against the cool console frame as the golden dot nears the outer boundary."),

    shot("M22", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen intimate 3D CG donghua close-up of {YL_ATC} seated at her glowing cyan night tower console, wearing her matte-black single-ear headset. Cool teal radar illumination washes softly across her delicate cheekbone and crystalline dark eyes fixed gently off-screen on the departing radar dot; her left thumb strokes unconsciously back and forth over the small matte-black headset cord switch.",
         "3D stylized donghua intimate close-up of 3D Ye Lan at her night radar console from <Picture 1>.\n[0s-1.4s] Cool cyan console glow shimmers softly across Ye Lan's calm composed face while her left thumb slowly strokes back and forth along her black headset cord switch.\n[1.4s-2.6s] Her almond eyes track gently from left to right following the departing flight dot, holding quiet aching restraint behind a serene professional gaze.\n[2.6s-3.7s] She blinks once slowly, maintaining her quiet poise with zero tears falling."),

    shot("M23", 3.4, "cut", True, [YL_P, YL_S],
         "16:9 widescreen atmospheric 3D CG donghua tight close-up on the outer ring of the glowing teal geometric radar screen (STRICTLY ZERO text/numbers) as the lone warm-golden aircraft tracking dot crosses the outermost circle and softly fades out into dark emptiness, leaving only quiet empty blue concentric rings pulsing gently.",
         "3D stylized donghua macro shot of the radar screen from <Picture 1>.\n[0s-1.5s] The lone warm-golden aircraft dot glides steadily across the outermost luminous teal ring.\n[1.5s-2.8s] Crossing the boundary of her tower sector, the golden glow pulses gently once and dissolves softly into dark blue emptiness.\n[2.8s-3.7s] A quiet cool radar sweep rotates smoothly over the now-empty rings in solemn silence."),

    shot("M24", 3.6, "cut", True, [YL_P, YL_F],
         f"16:9 widescreen solitary 3D CG donghua medium-wide shot inside the quiet 360-degree glass tower at night (clear starry deep-blue sky, ZERO rain). {YL_ATC} stands alone before the immense slanted panoramic glass gazing out where the final tiny white aircraft tail light disappears into night clouds; her straight shoulders drop gently by an inch as a whisper of pale mist blooms on the cool glass.",
         "3D stylized donghua solitary wide shot of 3D Ye Lan at the night window from <Picture 1>.\n[0s-1.4s] Outside the huge slanted glass window, the final pinpoint star of his departing jet vanishes completely into high dark clouds.\n[1.4s-2.6s] Ye Lan's poised straight shoulders visibly soften and sink slightly downward as she exhales a quiet breath against the cool night window.\n[2.6s-3.7s] Camera pulls slowly backward expanding the vast lonely dark-blue tower around her quiet slender silhouette."),

    shot("M25", 3.6, "cut", False, [],
         "16:9 widescreen awe-inspiring Makoto Shinkai stratospheric wide shot at 10,000 meters altitude on a crystal-clear starry night (ZERO rain). A sleek silver-white commercial jetliner cruises serenely above an endless glowing moonlit indigo-silver sea of clouds beneath a breathtaking deep-blue Milky Way sky studded with crisp stars; soft beacon lights pulse on its swept wings.",
         "Majestic 3D cinema stratospheric glide beside the cruising airliner from <Picture 1>.\n[0s-1.8s] Camera glides smoothly parallel to the sleek silver jetliner cruising high above the vast moonlit silver-blue sea of clouds.\n[1.8s-3.7s] Wingtip navigation beacons blink softly against the sparkling starry Milky Way horizon as glowing cloud billows drift slowly underneath."),

    shot("M26", 3.5, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen serene 3D CG donghua medium-wide shot inside the tranquil high-altitude commercial airliner cockpit cruising above starry moonlit clouds (clear calm night, ZERO rain). {CY_SHIRT} sits calmly in the left captain's seat with hands resting lightly on the steady yoke; subtle cool blue geometric instruments glow cleanly (STRICTLY ZERO digits or text), and resting visibly inside the console side cupholder sits Ye Lan's matte-black insulated tumbler with its glinting silver airplane-wing charm.",
         "3D stylized donghua peaceful cruise cockpit shot of 3D Captain Chen Yu from <Picture 1>.\n[0s-1.5s] High above the drifting moonlit cloud sea, Chen Yu sits calmly monitoring the serene starry horizon ahead, cool blue cockpit light sculpting his handsome profile.\n[1.5s-2.7s] Turning his eyes gently downward to his right, his gaze settles warmly on the matte-black tumbler resting in the side cupholder.\n[2.7s-3.7s] Lifting his right hand smoothly off the yoke, he reaches down to pick up the tumbler."),

    shot("M27", 3.5, "dissolve", True, [CY_P, CY_S],
         "16:9 widescreen warm poetic 3D CG donghua close-up inside the cool dark starry cockpit focusing on Chen Yu's handsome 3D hands (white pilot shirt cuff with gold-bordered sleeve detail) picking up the matte-black insulated tumbler from the cupholder and twisting off its dark lid; the tiny metallic silver airplane-wing charm sways gently as a delicate plume of warm luminous white tea steam curls smoothly upward into the dark cockpit air.",
         "3D stylized donghua close-up of opening the warm silver-wing tumbler in the cockpit from <Picture 1>.\n[0s-1.4s] Chen Yu's steady hands lift the matte-black tumbler smoothly out of the console holder and unscrew the dark lid cleanly.\n[1.4s-2.7s] A soft curling ribbon of warm white tea steam blooms gracefully upward into the cool blue starlit cockpit air while the tiny silver airplane-wing charm sways softly.\n[2.7s-3.7s] Warm drifting steam catches soft blue instrument reflections as he raises the tumbler smoothly toward his lips."),

    shot("M28", 3.6, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen deeply tender 3D CG donghua close-up of {CY_SHIRT} inside the quiet starlit high-altitude cockpit, raising the open matte-black insulated tumbler (tiny silver wing charm gleaming near the rim) gently to his lips for a quiet sip of warm tea; soft luminous white tea steam rises past his eyelashes softening his tired eyes as the tight line of his brows melts completely into quiet warmth.",
         "3D stylized donghua intimate close-up of 3D Chen Yu drinking her warm tea from <Picture 1>.\n[0s-1.4s] Chen Yu brings the matte-black tumbler smoothly to his lips and takes a slow quiet sip as delicate warm white steam curls upward past his eyes.\n[1.4s-2.6s] Lowering the tumbler slightly, his tired brows unknot completely and a faint, genuine, deeply tender closed-lips smile softens his handsome face.\n[2.6s-3.7s] Outside the angled cockpit glass, brilliant high-altitude stars drift gently across the vast peaceful night sky."),

    shot("M29", 3.4, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen calm 3D CG donghua side close-up of {CY_SHIRT} inside the peaceful starlit cockpit setting the capped matte-black silver-wing tumbler safely back into the console cupholder, then gazing thoughtfully out across the vast starry cloud horizon toward home with quiet loving steadiness.",
         "3D stylized donghua cockpit shot of 3D Chen Yu setting the tumbler down from <Picture 1>.\n[0s-1.3s] Chen Yu closes the tumbler lid gently and lowers it securely back into the cockpit side cupholder, the tiny silver airplane wing swaying softly.\n[1.3s-2.6s] Lifting his gaze out across the endless moonlit silver clouds and starry sky ahead, his eyes shine with quiet unwavering devotion.\n[2.6s-3.7s] Soft cabin blue light traces his profile as the aircraft glides effortlessly through tranquil stratospheric clouds."),

    shot("M30", 3.4, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen warm-meets-cool 3D CG donghua medium close-up back inside the late-night 360-degree glass control tower (quiet clear night outside, ZERO rain). {YL_ATC} sits briefly at the quiet corner side desk pouring hot tea from a simple glass kettle into a plain matte-white ceramic mug, delicate warm steam drifting upward in the cool cyan room as she smiles softly thinking of him.",
         "3D stylized donghua quiet tower scene of 3D Ye Lan pouring hot tea from <Picture 1>.\n[0s-1.4s] Ye Lan tilts the sleek glass kettle gently, streaming warm golden tea smoothly into her plain white mug as soft white steam curls upward.\n[1.4s-2.6s] Setting the kettle down, she cradles the warm mug in both hands and turns her gaze gently toward the starry night glass window.\n[2.6s-3.7s] A soft tender closed-lips smile touches her face as distant runway beacon lights twinkle quietly below."),

    shot("M31", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen poignant 3D CG donghua close-up of {YL_ATC} holding her steaming white ceramic mug near her chin beside the tall night control tower window, gazing serenely up at the vast starry sky with quiet loving poise, faint golden city horizon glow reflecting delicately across her crystalline 3D eyes.",
         "3D stylized donghua close-up of 3D Ye Lan gazing up at the night sky from <Picture 1>.\n[0s-1.4s] Warm delicate steam rises gently from her ceramic mug across her chin as Ye Lan gazes serenely up into the vast starry dark sky.\n[1.4s-2.7s] Her glossy dark hair wisps stir lightly in the quiet air-conditioning breeze; her almond eyes shine softly with patient devotion.\n[2.7s-3.7s] A gentle peaceful closed-lips smile lingers warmly on her lips as slow night clouds drift past outside."),

    shot("M32", 3.5, "cut", False, [],
         "16:9 widescreen poetic Makoto Shinkai aerial wide shot of the commercial jetliner descending over a distant glittering foreign coastal metropolis at night, thousands of warm amber and ruby city lights stretching beneath scattered indigo clouds (clear night, ZERO rain).",
         "3D cinema aerial wide shot of the airliner gliding over a glowing foreign night city from <Picture 1>.\n[0s-1.8s] Camera tracks smoothly alongside the silver airliner descending gracefully over a vast glittering tapestry of foreign golden-and-crimson city lights.\n[1.8s-3.7s] Wisps of high night clouds part softly beneath its glowing wings as distant highway light ribbons shimmer across the metropolis below."),

    shot("M33", 3.4, "cut", False, [],
         "16:9 widescreen sleek 3D cinema night shot looking through rain-spattered terminal glass at a distant foreign international airport tarmac right after a passing night shower, wet black asphalt reflecting blurred crimson and emerald taxi lights, ZERO text or signage.",
         "3D cinema atmospheric night shot at a wet foreign airport tarmac from <Picture 1>.\n[0s-1.6s] Fine night drizzle streaks gently down the exterior terminal glass as blurred amber and crimson ground vehicle lights glide across the wet mirror tarmac.\n[1.6s-3.7s] Camera pushes gently forward as raindrops roll down the glass catching colorful bokeh reflections of the distant parked jetliner."),

    shot("M34", 3.4, "cut", True, [CY_P, CY_F],
         f"16:9 widescreen moody 3D CG donghua medium tracking shot outside a wet foreign airport arrival curb at cold rainy night (actively drizzling fine night rain). {CY_COAT}, coat collar turned up slightly against the night chill, pulls his matte-black flight roller suitcase with the tiny silver wing charm across wet reflecting pavement toward a waiting dark town car, blurred red taillights glowing in the rainy background.",
         "3D stylized donghua rainy night arrival shot of 3D Chen Yu from <Picture 1>.\n[0s-1.5s] Fine glistening night rain streaks continuously across glowing red and white bokeh streetlamps as Chen Yu strides smoothly across the wet reflecting curb pulling his flight suitcase.\n[1.5s-2.7s] Reaching the open rear door of a waiting dark sedan, he lifts his suitcase briskly and steps smoothly inside.\n[2.7s-3.7s] Raindrops ripple dynamically across the dark puddles behind him as red taillights glow brightly in the night mist."),

    # ==================== ACT 3: FOREIGN JETLAG LONELINESS & PRE-STORM NIGHT (01:58.8 - 02:24.2, 8 shots) ====================
    shot("M35", 3.3, "dissolve", False, [],
         "16:9 widescreen iconic Wong Kar-wai × Makoto Shinkai 3D cinema macro shot looking out a rain-streaked car side window stopped at a foreign midnight urban intersection. Bright glowing pure-red traffic signal lights and neon street reflections bleed dramatically through thick wet droplets running down the dark glass onto flooded black asphalt outside. STRICTLY ZERO readable street signs or text.",
         "3D cinema rainy midnight car-window shot from <Picture 1>.\n[0s-1.6s] Thick gleaming raindrops actively streak and trickle rapidly down the dark car window glass as continuous night rain falls outside across the glowing crimson intersection.\n[1.6s-3.7s] Blurred ruby-red traffic light bokeh shimmers dynamically across wet moving glass rivulets while distant headlights glide past across the flooded street."),

    shot("M36", 3.4, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen deeply evocative 3D CG donghua side close-up inside the dim backseat of the moving sedan on a rainy foreign midnight street. {CY_COAT} leans his temple tiredly against the rain-streaked glass window; pulsing ruby-red traffic light reflections wash across his sculpted cheekbones and softly closed weary eyes as fast rain streaks blur past outside.",
         "3D stylized donghua close-up of 3D Chen Yu resting against the rainy car window from <Picture 1>.\n[0s-1.5s] Continuous streaming raindrops race backward across the car window glass as pulsing crimson traffic lights glide rhythmically over Chen Yu's tired sculpted profile.\n[1.5s-2.7s] He glances dimly down at his wrist watch then lets his eyelids close slowly in heavy jetlag fatigue, resting his forehead lightly against the cool glass.\n[2.7s-3.7s] Blurred amber and crimson foreign city lights stream continuously past outside the wet window."),

    shot("M37", 3.2, "cut", True, [CY_P, CY_F],
         f"16:9 widescreen quiet lonely 3D CG donghua medium-wide shot inside a minimalist unfamiliar foreign business hotel room. {CY_COAT} pushes open the room door and steps inside pulling his black flight roller suitcase (silver wing charm gleaming subtly) and carrying a sleek matte-black flight backpack; a single dim warm bedside lamp casts long shadows across an untouched crisp white single bed while pale chilly foreign morning daylight seeps past half-open curtains (day-night jetlag reversal).",
         "3D stylized donghua shot of 3D Chen Yu entering the quiet foreign hotel room from <Picture 1>.\n[0s-1.5s] Chen Yu steps quietly into the unfamiliar hotel room, letting the door close gently behind him as he rolls his black flight suitcase beside the bed.\n[1.5s-2.6s] Dropping his heavy black flight backpack smoothly down next to the roller case without unzipping it, he slowly shrugs off his dark captain overcoat.\n[2.6s-3.7s] Pale cool morning sky light outside the window contrasts sharply with the dim amber bedside lamp."),

    shot("M38", 3.3, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen poignant 3D CG donghua medium shot inside the quiet foreign hotel room (pale gray morning sky outside window vs warm amber bedside lamp inside). Wearing ONLY his crisp white pilot dress shirt with dark navy tie removed and top collar button unbuttoned (coat off), {CY_SHIRT} sits quietly on the edge of the pristine white bed staring down at his still-zipped black flight backpack and matte-black flight roller suitcase with the glinting silver airplane-wing charm.",
         "3D stylized donghua jetlag shot of 3D Chen Yu on the hotel bed edge from <Picture 1>.\n[0s-1.4s] Seated quietly on the edge of the crisp white bed, Chen Yu gazes silently down at his still-zipped black backpack and the tiny gleaming silver wing charm on his suitcase.\n[1.4s-2.6s] Lifting his right hand, he slowly rubs his tired brow and closes his eyes briefly in deep cross-timezone exhaustion.\n[2.6s-3.7s] Faint gray morning clouds drift quietly outside the foreign hotel window behind him."),

    shot("M39", 3.2, "cut", True, [CY_P, CY_S],
         "16:9 widescreen tactile 3D CG donghua tight close-up on the floor beside the hotel bed showing the sleek still-zipped matte-black flight backpack leaning beside the black hard-shell roller suitcase, where the delicate metallic silver airplane-wing charm hangs motionless catching soft amber lamp light and cool morning window light, symbolizing a life never unpacked.",
         "3D cinema intimate prop close-up of the unpacked flight gear from <Picture 1>.\n[0s-1.8s] Camera pushes very slowly closer toward the still-zipped black flight backpack and the gleaming silver airplane-wing charm resting against the matte-black roller suitcase.\n[1.8s-3.7s] Subtle shifting gray daylight from the window moves across the polished metal silver wing while dust motes drift gently through the warm lamp glow."),

    shot("M40", 3.2, "cut", True, [CY_P, CY_F],
         f"16:9 widescreen atmospheric 3D CG donghua medium shot inside the foreign hotel room. Wearing his unbuttoned-collar white pilot shirt and black dress trousers, 3D Chen Yu stands before the tall hotel window looking briefly out at the pale unfamiliar misty foreign skyline, then reaches up with both hands to pull the heavy slate-gray blackout curtains steadily shut to sleep away the day.",
         "3D stylized donghua shot of 3D Chen Yu closing the hotel blackout curtains from <Picture 1>.\n[0s-1.4s] Standing quietly by the foreign hotel window, Chen Yu gazes out once at the pale unfamiliar morning city.\n[1.4s-2.7s] Reaching up smoothly with both hands, he pulls the heavy slate-gray blackout curtains decisively inward across the glass, steadily dimming the room into quiet shadow.\n[2.7s-3.7s] The vertical strip of pale foreign morning daylight narrows smoothly until shadow washes across his tired calm face."),

    shot("M41", 3.2, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen ominous 3D CG donghua medium shot inside the quiet 3 AM local 360-degree glass airport control tower. {YL_ATC} wearing her black single-ear headset sits at her dark radar console lifting her long-cold plain white tea mug for a small sip—outside the panoramic curved glass behind her, colossal menacing indigo-black thunderstorm supercell clouds roll rapidly down over the distant airport runway lights.",
         "3D stylized donghua pre-storm tower shot of 3D Ye Lan from <Picture 1>.\n[0s-1.4s] Ye Lan lifts her cold ceramic mug for a small sip, frowning faintly at the cold tea as towering black storm clouds roll swiftly closer outside the curved glass behind her.\n[1.4s-2.6s] Suddenly a blinding cold-white silent sheet lightning flash explodes inside the heavy storm clouds outside, illuminating the entire dark tower room.\n[2.6s-3.7s] Startled sharp, Ye Lan sets the mug rapidly down and pushes upright out of her chair locking her eyes onto the approaching storm."),

    shot("M42", 3.3, "dissolve", False, [],
         "16:9 widescreen dramatic Makoto Shinkai ominous wide shot over the dark midnight airport runway right as the violent thunderstorm breaks loose. Towering pitch-black cumulonimbus clouds split open with a massive jagged blue-white lightning bolt while thick diagonal sheets of torrential rain slam suddenly downward across the glowing wet runway lights, splashing violent white spray off the dark asphalt.",
         "Dramatic 3D cinema storm-eruption wide shot from <Picture 1>.\n[0s-1.4s] A blinding jagged bolt of blue-white lightning tears dramatically across the pitch-black storm clouds above the airport.\n[1.4s-2.7s] Thick violent diagonal sheets of heavy torrential rain hammer continuously downward across the blazing runway guide lights, exploding shimmering splash spray across the flooded asphalt.\n[2.7s-3.7s] Fierce wind sweeps billowing sheets of falling rain rapidly left-to-right across the entire dark airfield."),

    # ==================== ACT 4: RETURN FLIGHT THUNDERSTORM ESCALATION & BRIDGE (02:24.2 - 03:37.8, 21 shots) ====================
    shot("M43", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen high-tension 3D CG donghua medium shot inside the dark 360-degree glass control tower as torrential rain suddenly hammers the sloped exterior glass. {YL_ATC} wearing her black headset springs forward bracing both hands on the edge of the dark console, staring intently at the glowing weather radar where an ominous swirling crimson-orange storm wall spreads across the blue approach corridor (ZERO text/numbers).",
         "3D stylized donghua storm-alert tower shot of 3D Ye Lan from <Picture 1>.\n[0s-1.4s] Heavy torrential raindrops slam continuously onto the sloped glass behind Ye Lan and race rapidly downward in thick streaming rivulets while she lunges forward bracing both hands firmly on the radar console.\n[1.4s-2.6s] Her eyes widen sharply as the glowing crimson weather-storm mass expands rapidly across the geometric teal radar rings.\n[2.6s-3.7s] Lightning flashes repeatedly through the streaming wet glass as she reaches briskly up adjusting her black headset boom mic."),

    shot("M44", 3.5, "cut", False, [],
         "16:9 widescreen breathtaking high-altitude 3D cinema wide shot of Chen Yu's silver commercial passenger airliner plunging headlong into a towering wall of pitch-black thunderstorm clouds at midnight. Blinding jagged bolts of blue-white lightning crack dramatically beside its swept wings while dense howling curtains of rain lash across the glowing silver fuselage and ruby-emerald wingtip lights.",
         "3D theatrical cinema storm-flight wide shot of the airliner from <Picture 1>.\n[0s-1.5s] The silver jetliner slices steeply into dense tumbling black storm clouds as heavy streaks of pouring rain whip fiercely past camera.\n[1.5s-2.7s] A colossal fork of cold blue-white lightning splits the storm wall right beside the starboard wing, illuminating surging rain clouds and vibrating wings.\n[2.7s-3.7s] The aircraft rocks sharply in heavy turbulence before powering steadily deeper into the dark storm descent."),

    shot("M45", 3.5, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen tense 3D CG donghua medium close-up inside the dark storm-lashed commercial airliner cockpit. {CY_SHIRT} leans tautly forward pulling his dark pilot shoulder harness snugly tight across his white shirt as torrential rain pours violently down the angled cockpit windshield and vivid blue lightning flashes across the geometric cyan-amber cockpit panels (STRICTLY ZERO digits or text).",
         "3D stylized donghua cockpit turbulence shot of 3D Captain Chen Yu from <Picture 1>.\n[0s-1.4s] Heavy sheets of pouring rain race rapidly and continuously down the dark cockpit windshield while Chen Yu tugs his shoulder harness tight and snaps both hands firmly onto the control yoke.\n[1.4s-2.6s] A sharp sudden turbulence jolt rocks the cabin and flashes of bright blue lightning sweep across his chiseled tense face.\n[2.6s-3.7s] Rapid sweeping windshield wipers slash furiously through fast-pouring rain as Chen Yu narrows his determined eyes straight ahead."),

    shot("M46", 3.4, "cut", False, [],
         "16:9 widescreen urgent 3D cinema macro close-up on the sleek dark cockpit center throttle quadrant and abstract glowing amber-red geometric weather alert light rings (STRICTLY ZERO letters, ZERO numbers, ZERO text). Chen Yu's steady 3D right hand in crisp white pilot cuff grips the twin metallic throttle levers firmly adjusting thrust through severe vibration as flashing storm lightning illuminates pouring rain through the windshield above.",
         "3D cinema macro cockpit control shot from <Picture 1>.\n[0s-1.4s] Severe cockpit vibration rattles the dark console as abstract glowing amber warning lights pulse rhythmically; Chen Yu's firm hand pulls the twin chrome throttle levers back sharply to control descent speed.\n[1.4s-2.7s] Outside the upper windshield, dense rain streaks race continuously downward under flickering blue lightning flashes.\n[2.7s-3.7s] His hand steadies the levers firmly, knuckles tight with focused precision."),

    shot("M47", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen intense 3D CG donghua close-up of {YL_ATC} inside the storm-pounded 360-degree tower, leaning forward adjusting the thin black boom mic of her headset with her left fingers while staring fiercely through the violently streaming wet panoramic glass toward the black storm clouds; flashing lightning illuminates fast-running water rivers pouring down the glass right behind her.",
         "3D stylized donghua tower close-up of 3D Ye Lan from <Picture 1>.\n[0s-1.4s] Thick streams of rainwater pour rapidly and continuously down the curved tower glass behind Ye Lan while diagonal storm rain hammers the exterior.\n[1.4s-2.6s] Ye Lan adjusts her headset mic boom swiftly with her left fingertips, brows furrowed tightly as cold cyan radar light and lightning flashes dance across her luminous 3D face.\n[2.6s-3.7s] She pivots her head sharply back down toward the radar console with urgent determination."),

    shot("M48", 3.5, "cut", False, [],
         "16:9 widescreen dramatic 3D cinema exterior low-angle shot looking up from the flooded midnight airport approach zone into heavy pouring sheets of driving storm rain. Twin glowing landing lights of the descending airliner flicker dimly high inside churning pitch-black rain clouds while blinding lightning forks across the stormy horizon.",
         "3D cinema stormy approach exterior shot from <Picture 1>.\n[0s-1.6s] Heavy torrential rain lashes diagonally downward across frame in dense continuous shimmering curtains while storm winds whip billowing dark clouds overhead.\n[1.6s-2.8s] High inside the boiling black cloud deck, two blurred piercing white landing lights fight to descend through the downpour as lightning cracks dramatically behind them.\n[2.8s-3.7s] Heavy rain splashes vigorously off foreground dark tarmac reflecting flickering amber approach strobes."),

    shot("M49", 3.5, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen dramatic 3D CG donghua tight close-up of {CY_SHIRT} inside the vibrating stormy cockpit; a faint bead of sweat shines near his temple under cold blue-white lightning flashes while fast windshield wipers slash back and forth across heavy pouring sheets of rain outside the angled glass, his sharp 3D eyes unwavering and jaw locked tight.",
         "3D stylized donghua tight close-up of 3D Captain Chen Yu fighting the storm from <Picture 1>.\n[0s-1.4s] Violent rain streams continuously across the cockpit glass while wipers slash rhythmically back and forth; a bright lightning flash sweeps across Chen Yu's sculpted cheek and glistening temple.\n[1.4s-2.6s] A sharp lateral wind gust rocks his shoulders slightly left; he instantly braces back upright keeping his fierce eyes locked dead ahead.\n[2.6s-3.7s] Rain streaks rush past relentlessly outside as he holds steady with clenched jaw and strictly closed mouth."),

    shot("M50", 3.4, "cut", True, [CY_P, CY_S],
         "16:9 widescreen tense 3D CG donghua tight macro close-up on Chen Yu's strong 3D hands (crisp white pilot shirt cuffs) gripping the matte-black commercial aircraft control yoke tightly as knuckles whiten fighting violent crosswind turbulence; glowing blue abstract geometric attitude lines tilt and recover on the blurred background panel (STRICTLY ZERO text/digits) while rain pours violently down the windshield above.",
         "3D cinema macro shot of 3D Chen Yu's hands wrestling the control yoke from <Picture 1>.\n[0s-1.3s] Heavy turbulence jerks the control yoke sharply right; Chen Yu's gripping hands tighten visibly with strong muscle tension, smoothly cranking the yoke decisively back left.\n[1.3s-2.6s] Continuous pouring rain streams down the dark upper windshield illuminated by sudden blue lightning.\n[2.6s-3.7s] His hands steady the yoke back to level center as the cabin vibration eases slightly."),

    shot("M51", 3.5, "cut", False, [],
         "16:9 widescreen stark Makoto Shinkai 3D cinema wide shot along the dark flooded midnight airport runway BEFORE the full high-intensity runway guide lights are switched on—only dim faint scattered blue taxi lights barely pierce pitch-black driving torrential rain curtains flooding across the unseen asphalt.",
         "3D cinema pitch-black flooded runway shot from <Picture 1>.\n[0s-1.7s] Violent sheets of heavy diagonal rain pour continuously across the nearly invisible dark airfield, splashing wildly into deep standing rainwater puddles.\n[1.7s-3.7s] Fierce gusts of midnight storm wind drive billowing curtains of rain sideways across the dim flickering edge beacons, highlighting zero visibility for any landing jet."),

    shot("M52", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen gripping 3D CG donghua medium close-up of {YL_ATC} standing close to the storm-battered sloped tower glass looking down at the pitch-black invisible runway. Thick active streams of rainwater cascade violently across the dark windowpane right beside her face; her hands grip the metal console railing tightly as lightning flashes illuminate her anxious glistening dark eyes.",
         "3D stylized donghua tower glass close-up of 3D Ye Lan from <Picture 1>.\n[0s-1.5s] Thick sheets of heavy rainwater stream rapidly and continuously down the curved tower glass right next to Ye Lan while furious diagonal rain pours outside in flashing lightning.\n[1.5s-2.7s] Ye Lan grips the dark metal window console edge tighter, leaning half an inch closer to peer down through the drowning rain toward the invisible dark runway.\n[2.7s-3.7s] Her brows knit sharply as a warning crimson reflection flickers across her cheek."),

    shot("M53", 3.5, "cut", False, [],
         "16:9 widescreen high-tension 3D cinema extreme macro close-up on the slanted glowing air-traffic radar glass (STRICTLY ZERO text, ZERO letters, ZERO numbers). Swirling turbulent crimson-red storm clouds pulse aggressively right across the geometric teal approach cone while the lone bright warm-golden aircraft dot shudders dangerously close to the crimson center, glowing reflection of pouring raindrops visible on dark glass corners.",
         "3D cinema macro radar crisis shot from <Picture 1>.\n[0s-1.5s] A fast cyan radar sweep passes across the geometric rings, illuminating the churning crimson storm vortex pulsing aggressively inward.\n[1.5s-2.7s] The single glowing warm-golden aircraft dot shudders noticeably sideways fighting crosswind right at the jagged crimson storm boundary.\n[2.7s-3.7s] Camera pushes rapidly tighter onto the trembling golden dot surrounded by fierce glowing red storm waves."),

    shot("M54", 3.5, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen dramatic 3D CG donghua side-angle medium shot inside the dark stormy cockpit looking past {CY_SHIRT} toward the rain-drenched side window where dense diagonal storm rain lashes horizontally under violent blue-white lightning; Chen Yu tilts his head slightly checking his wing alignment through the storm with rock-solid focus.",
         "3D stylized donghua side cockpit shot of 3D Captain Chen Yu from <Picture 1>.\n[0s-1.4s] Heavy rain whips continuously and violently across the side cockpit window as jagged blue lightning flickers outside illuminating storm clouds.\n[1.4s-2.6s] Chen Yu glances swiftly sideways toward the drenched window checking crosswind drift, then snaps his sharp gaze decisively straight ahead.\n[2.6s-3.7s] Adjusting the yoke smoothly against heavy buffeting, his handsome profile remains calm and fiercely focused."),

    shot("M55", 3.5, "cut", False, [],
         "16:9 widescreen dramatic 3D cinema wide tracking shot outside the storm-tossed silver commercial jetliner banking steeply against fierce midnight crosswinds right above the low dark cloud ceiling; dense pouring rain streaks blast across the glowing landing beams and wingtip strobes as lightning illuminates torrential rain curtains.",
         "3D cinema exterior jetliner crosswind fight shot from <Picture 1>.\n[0s-1.5s] Heavy continuous sheets of driving rain streak diagonally past the jetliner as violent crosswind rocks its left wing downward.\n[1.5s-2.7s] The pilots decisively level the wide silver wings back horizontal against the howling midnight downpour while blinding white landing beams slice into the black mist.\n[2.7s-3.7s] Lightning illuminates turbulent cloud wisps whipping past the fuselage as the jet breaks steeply lower."),

    shot("M56", 3.5, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen intense 3D CG donghua close-up inside the 360-degree glass control tower right as the tower's overhead crimson severe-weather alert beacon begins pulsing red across the room. {YL_ATC} turns her head sharply toward the pulsing red reflection; rapid streaming rainwater races down the dark curved glass behind her as her crystalline almond eyes burn with fierce protective determination.",
         "3D stylized donghua red-alert close-up of 3D Ye Lan from <Picture 1>.\n[0s-1.4s] Pulsing crimson emergency alert light washes dramatically across Ye Lan's sculpted 3D cheek and navy uniform while heavy rainwater cascades continuously down the dark tower glass behind her.\n[1.4s-2.6s] Ye Lan turns her head swiftly with glossy ponytail swaying, eyes locking sharply onto the glowing master runway lighting panel.\n[2.6s-3.7s] Setting her jaw firmly with lips closed, she inhales sharply ready to act."),

    shot("M57", 3.6, "cut", False, [],
         "16:9 widescreen emotional 3D cinema close-up inside the dim vibrating cockpit stowage corner right beside the captain's seat: Chen Yu's still-zipped matte-black flight backpack and roller case sit secured behind the seat strap, the tiny metallic silver airplane-wing charm swinging vigorously in cockpit turbulence under flashing blue lightning and rain streaming outside the rear glass.",
         "3D cinema close-up of the strapped black flight backpack & silver wing charm in turbulence from <Picture 1>.\n[0s-1.6s] Sharp cockpit turbulence jostles the strapped matte-black flight backpack; the gleaming silver airplane-wing charm swings lively back and forth catching blue lightning flashes.\n[1.6s-3.7s] Continuous pouring rain streams down the dark side window glass behind while camera pushes smoothly closer onto the glinting silver wing emblem."),

    shot("M58", 3.5, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen kinetic 3D CG donghua close-up over Chen Yu's white-shirted shoulder inside the stormy cockpit looking straight out the angled windshield: wipers sweep furiously through torrents of pouring rain and boiling dark gray cloud mist as the jet drops fiercely through the lowest storm ceiling—ZERO runway visible yet ahead, only blinding black rain and lightning.",
         "3D cinema over-the-shoulder cockpit descent POV past 3D Chen Yu from <Picture 1>.\n[0s-1.6s] Fast windshield wipers slash rhythmically across torrents of continuously pouring rain slamming the angled glass as thick boiling storm clouds whip violently past.\n[1.6s-2.8s] Ahead lies only impenetrable pitch-black rain and flickering distant lightning; Chen Yu's shoulders stay rock-steady gripping the yoke.\n[2.8s-3.7s] The jet plunges smoothly out of the lowest swirling gray cloud base into open stormy night air."),

    shot("M59", 3.4, "cut", True, [YL_P, CY_P],
         f"16:9 widescreen brief luminous warm-amber memory flashback (distinct warm sunset glow contrasting the freezing blue storm!): tight intimate 3D CG donghua close-up of {YL_TRENCH} smiling bravely at {CY_COAT} in the golden dusk jetbridge as his warm hand gently covers her fingers around the black silver-wing tumbler, golden sunset bokeh sparkling softly around them.",
         "Warm golden-dusk memory flashback 3D stylized donghua shot from <Picture 1>.\n[0s-1.6s] Bathed in soft glowing amber dusk sunlight and drifting gold light motes, Chen Yu gazes warmly down at Ye Lan while his hand gently squeezes hers around the black tumbler.\n[1.6s-3.7s] Ye Lan blinks softly with glistening tender eyes and lifts a radiant brave closed-lips smile directly to him before warm golden light swells subtly."),

    shot("M60", 3.4, "cut", True, [YL_P, YL_S],
         f"16:9 widescreen stark return to cold stormy midnight reality: tight 3D CG donghua close-up of {YL_ATC} standing in the rain-pounded dark 360-degree tower, harsh cold blue-white lightning flashing across her pale cheeks as heavy relentless streams of rainwater cascade continuously down the glass right behind her, her eyes fierce and crystal-clear.",
         "3D stylized donghua stark storm-return close-up of 3D Ye Lan from <Picture 1>.\n[0s-1.4s] Harsh cold blue-white lightning slashes across Ye Lan's sculpted face as thick rivers of rainwater pour rapidly downward across the curved tower glass behind her.\n[1.4s-2.6s] Snapping cleanly out of her brief memory, her crystalline eyes narrow with absolute professional calm and fierce protective resolve.\n[2.6s-3.7s] She leans sharply forward into the cyan console glow, hair wisps stirring slightly."),

    shot("M61", 3.5, "cut", True, [CY_P, CY_S],
         f"16:9 widescreen intense 3D CG donghua tight close-up of {CY_SHIRT}'s eyes and upper face inside the stormy midnight cockpit illuminated by sharp cyan instrument reflections and flashing blue-white lightning; heavy rain streams rapidly past the dark glass behind him as his piercing eyes scan urgently forward through the blinding downpour searching for runway lights.",
         "3D stylized donghua intense eye close-up of 3D Captain Chen Yu from <Picture 1>.\n[0s-1.5s] Blinding blue-white lightning flashes rhythmically across Chen Yu's piercing 3D eyes and brows while rapid sheets of rain stream continuously down the dark glass behind.\n[1.5s-2.8s] His sharp gaze darts once toward the lower descent indicator then snaps firmly forward squinting through the torrential darkness.\n[2.8s-3.7s] Windscreen wipers sweep rapidly across his reflection, jaw set rock-solid."),

    shot("M62", 3.6, "cut", True, [YL_P, YL_S],
         "16:9 widescreen dramatic 3D CG donghua tight close-up focusing on Ye Lan's slender 3D left hand (midnight-navy gold-piped ATC jacket cuff) seizing the matte-black coiled-cord aviation radio handset tightly from its console cradle until her pale knuckles whiten, while pulsing red emergency light reflects off the wet dark console and rain streams down the blurred tower glass behind.",
         "3D stylized donghua macro hand shot of 3D Ye Lan seizing the radio handset from <Picture 1>.\n[0s-1.4s] Ye Lan's slender fingers shoot into frame seizing the matte-black aviation radio handset firmly off its console cradle.\n[1.4s-2.6s] Lifting the coiled-cord handset smoothly upward, her fingers squeeze tightly around the push-to-talk grip as red alert reflections shimmer across the console.\n[2.6s-3.7s] Behind the blurred foreground, relentless diagonal rain cascades fast down the towering glass wall."),

    shot("M63", 3.7, "cut", False, [],
         "16:9 widescreen breathless Makoto Shinkai 3D cinema wide shot right at the stormy midnight cloud base: the massive silver commercial jetliner bursts abruptly out of the ragged swirling black thunderclouds into pouring sheets of driving rain, pitching slightly as it drops rapidly toward the still-dark flooded airport below while jagged blue lightning forks across the stormy sky.",
         "3D cinema dramatic cloud-break wide shot of the descending airliner from <Picture 1>.\n[0s-1.6s] Churning pitch-black storm clouds rip apart as the gleaming silver widebody airliner bursts downward into heavy continuous sheets of pouring midnight rain.\n[1.6s-2.8s] Twin bright white landing beams cut steeply through the fast-falling diagonal rain curtains while a sharp lightning bolt cracks overhead.\n[2.8s-3.7s] Camera tracks swiftly downward with the jet as it hurtles toward the dark storm-drowned airfield directly below."),

    # ==================== ACT 5: PEAK STORM LANDING & SUNRISE GLASS REUNION (03:37.8 - 04:27.0, 16 shots) ====================
    # Reuse 13 spotless V2 20-step clips + re-render S03, S04, S05 with EXPLICIT CONTINUOUS STREAMING RAIN ON GLASS!
    shot("S01", 3.6, "cut", True, [], "", "", reuse_kf=V2_KF / "S01.png", reuse_clip=V2_CLIPS / "S01.mp4"),
    shot("S02", 2.6, "cut", False, [], "", "", reuse_kf=V2_KF / "S02.png", reuse_clip=V2_CLIPS / "S02.mp4"),
    shot("S03", 3.2, "cut", True, [], "",
         "High-budget theatrical 3D stylized Chinese donghua cinema shot (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> inside the storm-pounded midnight airport control tower.\n\n"
         "Timeline:\n"
         "[0s-1.2s] Thick torrential rain streaks violently and continuously downward outside the slanted tower glass while heavy water rivulets race rapidly down the wet windowpane (NEVER static raindrops!). Ye Lan leans urgently over the slanted radar screen, her slender 3D right hand trembling right above the shuddering warm-golden aircraft dot trapped in the pulsing crimson storm vortex.\n"
         "[1.2s-2.4s] Blinding blue-white lightning flashes repeatedly behind the fast-streaming rainy glass illuminating her glossy 3D ponytail as the crimson storm swirls aggressively around the golden dot.\n"
         "[2.4s-3.7s] Ye Lan suddenly clenches her hovering right hand into a tight fist and snaps her head sharply upward toward the rain-lashed dark runway outside.\n\n"
         "Smooth 3D camera push-in past her shoulder with fast active pouring rain and running water on glass throughout every single frame, strictly closed mouth, no speaking, no text.",
         reuse_kf=V2_KF / "S03.png"),
    shot("S04", 3.2, "cut", True, [], "",
         "High-budget theatrical 3D stylized Chinese donghua cinema shot (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> moving urgently inside the stormy midnight control tower.\n\n"
         "Timeline:\n"
         "[0s-1.2s] Sheets of heavy pouring rain streak rapidly downward outside the curved glass behind her and thick water trails run actively down the wet window glass throughout every frame (NEVER frozen rain!). Ye Lan strides decisively forward along the dark console lifting the black radio handset firmly near her chest.\n"
         "[1.2s-2.4s] Leaning over the master panel under flashing crimson alert reflections and lightning, her left fingers swiftly flip open the transparent protective cover guarding the glowing red master switch.\n"
         "[2.4s-3.7s] She poises her hand decisively right above the glowing red switch gazing fiercely out into the torrential streaming downpour, lips pressed tightly closed.\n\n"
         "Dynamic 3D tracking camera with active fast-pouring rain across the entire background glass, single unbroken shot, strictly closed mouth, no speaking, no text.",
         reuse_kf=V2_KF / "S04.png"),
    shot("S05", 3.4, "cut", True, [], "",
         "High-budget theatrical 3D stylized Chinese donghua emotional peak close-up (FF7R / Love and Deepspace 3D CG). 3D Ye Lan from <Picture 1> in the stormy midnight control tower.\n\n"
         "Timeline:\n"
         "[0s-1.0s] With fierce resolve, Ye Lan slams her right hand decisively straight down onto the glowing crimson runway-lights master switch; bright cyan-white glow surges upward across her 3D face while heavy torrential rain pours continuously in fast diagonal sheets outside and thick streams of rainwater race rapidly down the wet glass right behind her (STRICTLY NEVER frozen or static rain!).\n"
         "[1.0s-2.4s] Camera pushes smoothly closer toward her exquisite 3D face; her left hand clutches the radio handset tighter as cascading water waterfalls race down the storm glass like tears crying for her.\n"
         "[2.4s-3.7s] Her large crystalline 3D eyes brim completely full of shining unshed tears yet NOT a single tear falls—she raises her chin subtly and presses her lips firmly together in unyielding courage.\n\n"
         "Fluid unbroken cinematic 3D push-in with continuous fast-falling rain and streaming glass water in every frame, zero angle cuts, strictly closed mouth, no speaking, no text.",
         reuse_kf=V2_KF / "S05.png"),
    shot("S06", 3.2, "cut", False, [], "", "", reuse_kf=V2_KF / "S06.png", reuse_clip=V2_CLIPS / "S06.mp4"),
    shot("S07", 3.0, "cut", True, [], "", "", reuse_kf=V2_KF / "S07.png", reuse_clip=V2_CLIPS / "S07.mp4"),
    shot("S08", 3.4, "cut", False, [], "", "", reuse_kf=V2_KF / "S08.png", reuse_clip=V2_CLIPS / "S08.mp4"),
    shot("S09", 3.0, "cut", True, [], "", "", reuse_kf=V2_KF / "S09.png", reuse_clip=V2_CLIPS / "S09.mp4"),
    shot("S10", 2.8, "cut", True, [], "", "", reuse_kf=V2_KF / "S10.png", reuse_clip=V2_CLIPS / "S10.mp4"),
    shot("S11", 3.2, "dissolve", True, [], "", "", reuse_kf=V2_KF / "S11.png", reuse_clip=V2_CLIPS / "S11.mp4"),
    shot("S12", 3.0, "cut", True, [], "", "", reuse_kf=V2_KF / "S12.png", reuse_clip=V2_CLIPS / "S12.mp4"),
    shot("S13", 3.0, "cut", True, [], "", "", reuse_kf=V2_KF / "S13.png", reuse_clip=V2_CLIPS / "S13.mp4"),
    shot("S14", 3.0, "cut", True, [], "", "", reuse_kf=V2_KF / "S14.png", reuse_clip=V2_CLIPS / "S14.mp4"),
    shot("S15", 3.0, "cut", True, [], "", "", reuse_kf=V2_KF / "S15.png", reuse_clip=V2_CLIPS / "S15.mp4"),
    shot("S16", 3.0, "cut", True, [], "", "", reuse_kf=V2_KF / "S16.png", reuse_clip=V2_CLIPS / "S16.mp4"),

    # ==================== ACT 6: GOLDEN DAWN EMBRACE & FINAL TAKEOFF (04:27.0 - 04:48.1, 5 shots) ====================
    shot("M64", 4.0, "cut", True, [YL_P, CY_P],
         f"16:9 widescreen luminous Makoto Shinkai golden-sunrise 3D CG donghua medium two-shot inside the bright sunlit glass airport skybridge (clear radiant dawn, ZERO rain). {YL_ATC} (NO headset) on the left and {CY_COAT} on the right are simultaneously sliding open the tall transparent glass airside partition door that stood between them, blazing pink-gold morning sunbeams flooding through the widening doorway around their smiling 3D faces and hair.",
         "3D stylized donghua romantic reunion shot of 3D Ye Lan and 3D Chen Yu opening the glass door from <Picture 1>.\n[0s-1.5s] Smiling warmly at each other, Chen Yu and Ye Lan slide the clear glass partition door smoothly wide open as dazzling golden morning sunlight floods between them.\n[1.5s-3.0s] With zero glass barrier left between them, both step eagerly forward into the radiant golden doorway.\n[3.0s-4.2s] Sparkling gold dust motes swirl softly through the morning sunbeams as Chen Yu opens his arms warmly toward her."),

    shot("M65", 4.2, "cut", True, [YL_P, CY_P],
         f"16:9 widescreen deeply moving theatrical 3D CG donghua medium close-up two-shot bathed in radiant pink-and-gold sunrise backlight inside the tall glass airport skybridge (clear bright dawn, ZERO rain). {CY_COAT} wraps his arms gently and securely around {YL_ATC} (NO headset) in a serene, deeply relieved embrace; Ye Lan rests her cheek peacefully against his wool captain coat shoulder with eyes softly closed and a pure content tear-free smile, golden morning sunflare kissing their 3D hair.",
         "3D stylized donghua golden-sunrise embrace of 3D Chen Yu and 3D Ye Lan from <Picture 1>.\n[0s-1.6s] Chen Yu draws Ye Lan gently into his warm embrace, resting his chin lightly against the top of her glossy dark hair as morning sunbeams glow like liquid gold around their silhouettes.\n[1.6s-3.1s] Ye Lan closes her eyes peacefully leaning softly into his shoulder, a serene radiant smile blooming naturally across her face.\n[3.1s-4.2s] Camera arcs slowly and gracefully around them bathed in drifting gold dust motes and radiant rose-gold dawn clouds outside the towering glass."),

    shot("M66", 4.0, "cut", False, [],
         "16:9 widescreen poetic 3D cinema macro close-up on the sunlit golden airport skybridge floor beside their standing shoes: Chen Yu's sleek matte-black hard-shell flight roller suitcase rests peacefully in warm morning sunbeams, the delicate gleaming metallic silver airplane-wing charm gently swaying from its handle zipper in the soft morning draft, golden dawn lens flare shimmering across the polished floor.",
         "3D cinema poetic prop close-up of the silver airplane-wing charm in morning gold light from <Picture 1>.\n[0s-1.8s] Warm molten-gold sunrise rays glide gently across the matte-black polycarbonate flight case as the tiny gleaming metallic silver airplane-wing charm sways slowly in the soft morning breeze.\n[1.8s-4.2s] Golden dust motes float peacefully through the sunlit bokeh background as camera pushes subtly closer to the shining silver wing."),

    shot("M67", 4.2, "cut", True, [YL_F, CY_F],
         f"16:9 widescreen sweeping Makoto Shinkai golden-dawn 3D CG donghua medium-wide rear two-shot inside the monumental floor-to-ceiling glass airport skybridge overlooking the vast mirror-wet sunrise apron (clear radiant morning, ZERO rain). Standing close side-by-side silhouetted with glowing golden rim light, {YL_ATC} (NO headset) and {CY_COAT} hold hands peacefully gazing out at the awakened golden airport, parked silver airliners, and distant gleaming 360-degree glass control tower.",
         "3D stylized donghua serene rear two-shot of 3D Ye Lan and 3D Chen Yu holding hands at sunrise from <Picture 1>.\n[0s-1.8s] Standing hand-in-hand before the immense golden sunrise glass window, Ye Lan rests her head lightly toward Chen Yu's shoulder as warm golden morning clouds drift across the sky outside.\n[1.8s-3.2s] Far across the mirror-like sunlit apron, a sleek silver airliner accelerates down the gleaming golden runway.\n[3.2s-4.2s] Camera pulls gently backward framing their peaceful joined silhouettes against the luminous golden airport panorama."),

    shot("M68", 4.7, "dissolve", False, [],
         "16:9 widescreen breathtaking Makoto Shinkai grand aerial farewell panorama soaring high above the sun-drenched international airport at clear radiant golden sunrise (ZERO rain). The towering 360-degree glass control tower and mirror-wet concrete apron glow with molten pink-and-amber dawn light while a gleaming silver passenger jetliner climbs gracefully into the vast sunlit morning clouds leaving a soft luminous contrail.",
         "Sweeping 3D cinema grand aerial farewell pullback over the sunrise airport from <Picture 1>.\n[0s-2.0s] Camera rises and pulls majestically backward above the radiant 360-degree glass control tower and golden mirror-wet runways bathed in blazing pink-amber morning light.\n[2.0s-4.5s] In the clear sunlit distance, a silver commercial airliner climbs gracefully higher into glowing golden dawn clouds, soaring peacefully toward a bright new horizon."),
]

# Verify exact duration arithmetic against song_master.mp3 (288.08s)
dissolves = sum(1 for s in SHOTS[1:] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song 1 Manifest: {len(SHOTS)} shots | raw_sum={raw_sum:.2f}s | dissolves={dissolves} | net_dur={net_dur:.2f}s (target 288.08s)")

manifest = {
    "song": "不流泪的机场",
    "slug": "s1_airport_manju",
    "title": "不流泪的机场",
    "artist": "林俊杰",
    "style_extra": "",
    "negative_extra": "radar text, instrument numbers, airport signage letters, gate numbers, airline logos",
    "lyrics_file": "verified_full_lyrics.json",
    "scene_tags": [
        [2.5, 6.5, "傍晚 · 国际机场廊桥"],
        [68.0, 72.0, "夜航 · 360° 空管塔台与万米高空"],
        [119.5, 123.5, "异国深夜 · 时差与暴雨前夜"],
        [144.8, 149.0, "凌晨 · 强雷暴返航进近"],
        [218.2, 222.0, "深夜 · 强雷暴终极迫降"],
        [249.5, 253.5, "破晓 · 廊桥重逢"],
    ],
    "shots": SHOTS,
}

out_json = WORK / "manifest.json"
out_json.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {out_json}")
