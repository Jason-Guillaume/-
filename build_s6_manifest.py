#!/usr/bin/env python3
"""Generate Song #6 《我信有天》 complete 57-shot (3:10.51 / 190.51s) 3D Dynamic AI-Manju manifest + verified LRC."""
import json, re
from pathlib import Path

ROOT = Path("/root/.gemini/antigravity/scratch/ai-mv-studio")
SONG = ROOT / "我信有天"
WORK = SONG / "manju_3d"
CHAR_DIR = WORK / "chars"
WORK.mkdir(parents=True, exist_ok=True)
CHAR_DIR.mkdir(parents=True, exist_ok=True)

# 1. Convert audio-verified LRC (0.0s exact offset verified against song_master.mp3)
lrc_path = SONG / "善宇、怪兽 - 我信有天.lrc"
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
    nxt = raw_lines[i + 1][0] if i + 1 < len(raw_lines) else t0 + 4.5
    t1 = min(nxt - 0.10, t0 + 6.0)
    lyrics.append([round(t0, 2), round(max(t0 + 1.2, t1), 2), txt])
(WORK / "verified_full_lyrics.json").write_text(json.dumps(lyrics, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. Distinct Dual-Male Youth 3D CG Donghua Lead Character Specs (ZERO resemblance to Songs 1-5!)
CHARACTERS = [
    {
        "id": "CHAR_HEZHE_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_HEZHE_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a crisp warm-gray studio backdrop "
            "showing ONE distinct 23-year-old East Asian 3D stylized donghua indie rock guitarist (He Zhe). "
            "Layout: Left half large 3/4 chest-up portrait with fierce determined passionate eyes; Right half three expression renders (top-right stubborn gritted-jaw grit, middle-right exhausted downcast vulnerability, bottom-right radiant ecstatic open-eyed victory grin). "
            "Distinctive rebellious youth appearance: lean sharp angular cheekbones, fiery dark-amber-brown eyes, slightly messy Hong Kong style short wolf-cut charcoal-black hair with edgy wispy nape strands, white athletic medical tape neatly wrapped around his right index and middle fingers. "
            "Wearing a relaxed washed charcoal-black canvas workwear jacket over a plain heavy white drop-shoulder T-shirt, worn natural-wood acoustic-electric guitar strap across shoulder (zero letters or logos)."
        ),
    },
    {
        "id": "CHAR_HEZHE_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_HEZHE_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 23-year-old male indie guitarist from reference 1 (messy HK-style short wolf-cut black hair, fierce amber-dark eyes, white athletic tape on right index and middle fingers) "
            "against a clean neutral studio backdrop. Wearing his relaxed washed charcoal-black workwear jacket over a plain heavy white drop-shoulder T-shirt, loose dark olive-green multi-pocket cargo trousers, worn black high-top canvas sneakers, "
            "holding a worn natural-wood acoustic-electric guitar patched with bold red and yellow geometric gaffer tape stripes (strictly zero brand letters or words). Refined 7.6-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
    {
        "id": "CHAR_LUOXIAO_3D_SHEET",
        "size": "1536x1024",
        "crop_portrait": "CHAR_LUOXIAO_PORTRAIT.png",
        "refs": [],
        "prompt": (
            "Clean theatrical 3D CG donghua male co-lead model sheet (STRICTLY ZERO text labels, ZERO letters) on a crisp neutral studio backdrop "
            "showing ONE distinct 24-year-old East Asian 3D stylized donghua rock drummer (Luo Xiao). "
            "Layout: Left half large 3/4 chest-up portrait with bright resilient confident grin; Right half three expression renders (top-right loyal encouraging wink-grin, middle-right fierce focused drumming glare, bottom-right triumphant ecstatic sunlit smile). "
            "Distinctive unmistakable athletic appearance (100% DIFFERENT from all long/medium-haired leads): crisp ultra-short buzz-cut jet-black hair, strong warm sunny jawline, thick expressive brows, bright energetic dark eyes. "
            "Wearing an oversized retro deep burgundy-and-navy varsity jacket (strictly zero letters, zero chest patches) over a matte-black hoodie, holding a pair of scuffed wooden drumsticks."
        ),
    },
    {
        "id": "CHAR_LUOXIAO_FULLBODY",
        "size": "1024x1536",
        "refs": ["CHAR_LUOXIAO_PORTRAIT.png"],
        "prompt": (
            "Full-body head-to-toe standing 3D CG stylized donghua render of the exact 24-year-old male drummer from reference 1 (crisp ultra-short buzz-cut jet-black hair, strong friendly jawline, energetic resilient gaze) "
            "against a clean neutral studio backdrop. Wearing his oversized retro deep burgundy-and-navy varsity jacket (zero letters or patches) over a black hoodie, loose washed light-gray wide-leg denim jeans, scuffed retro skate sneakers, "
            "casually spinning a pair of scuffed natural wooden drumsticks. Athletic 7.7-head 3D donghua proportions, ZERO 2D black outlines."
        ),
    },
]

HZ = "CHAR_HEZHE_PORTRAIT.png"
HZF = "CHAR_HEZHE_FULLBODY.png"
LX = "CHAR_LUOXIAO_PORTRAIT.png"
LXF = "CHAR_LUOXIAO_FULLBODY.png"

D_HZ_WIN = "exact 23-year-old 3D CG donghua male guitarist He Zhe from references (messy HK short wolf-cut black hair, fierce amber-dark eyes, white athletic tape on right index and middle fingers, washed charcoal-black workwear jacket over plain heavy white T-shirt, loose dark olive cargo trousers, carrying the worn natural-wood acoustic-electric guitar patched with bold red and yellow geometric gaffer tape stripes, ZERO 2D outlines)"
D_HZ_SUM = "exact 23-year-old 3D CG donghua male guitarist He Zhe from references (sweaty messy HK short wolf-cut black hair, ecstatic glowing eyes, white athletic tape on right fingers, jacket removed wearing ONLY plain heavy white drop-shoulder T-shirt and loose dark olive cargo trousers, carrying the worn natural-wood acoustic-electric guitar with red and yellow geometric tape stripes, ZERO 2D outlines)"
D_LX_WIN = "exact 24-year-old 3D CG donghua male drummer Luo Xiao from references (crisp ultra-short buzz-cut jet-black hair, strong friendly jawline, oversized deep burgundy-and-navy varsity jacket with ZERO letters over black hoodie, loose washed gray wide-leg denim jeans, holding scuffed wooden drumsticks, ZERO 2D outlines)"
D_LX_SUM = "exact 24-year-old 3D CG donghua male drummer Luo Xiao from references (crisp ultra-short buzz-cut jet-black hair, gleaming joyful sweat, jacket and hoodie removed wearing ONLY oversized washed charcoal-black short-sleeve T-shirt and loose gray wide-leg jeans, gripping scuffed wooden drumsticks, ZERO 2D outlines)"

def shot(sid, dur, trans, is_char, refs, kp, vp):
    return {"id": sid, "out_dur": dur, "trans": trans, "is_char": is_char, "refs": refs, "key_prompt": kp, "vid_prompt": vp}

# 57 tight high-energy shots | 4 dissolves (4*0.45 = 1.80s) | raw sum = 192.30s -> net = 190.50s (exact match to 190.51s!)
SHOTS = [
    # === ACT 1: HK TENEMENT TIN-ROOF REHEARSAL ROOM & BROKEN STRING (0:00 - 0:38, 11 shots) ===
    shot("W01", 3.6, "cut", False, [],
         "16:9 widescreen atmospheric Hong Kong tenement rooftop night macro shot (dry clear night, ZERO rain, ZERO readable signs). Sprouting stubbornly from a weathered concrete ledge crack, a single vivid bright-yellow wildflower sways boldly in cool night wind while blurred cyan and crimson Hong Kong neon glows shimmer softly across the distant skyline.",
         "3D cinema HK rooftop establishing shot from <Picture 1>.\n[0s-1.8s] Brisk night rooftop wind continuously sways the vivid yellow wildflower rooted stubbornly inside the concrete crack while distant blurred cyan-and-red city bokeh glows richly.\n[1.8s-3.7s] Camera glides swiftly forward past the resilient flower toward the glowing cyan window of a small corrugated tin-roof rehearsal shack."),

    shot("W02", 3.5, "cut", False, [],
         "16:9 widescreen moody cramped Hong Kong tin-roof rehearsal room interior wide shot (dry night, zero text). Corrugated metal ceiling, flickering cool cyan fluorescent tube lamp, stacked vintage black amps, pure abstract geometric color-block graffiti murals (zero English or Chinese words), electric fan spinning steadily.",
         "3D cinema rehearsal shack interior from <Picture 1>.\n[0s-1.8s] The caged vintage metal floor fan oscillates steadily while cool cyan fluorescent light hums warmly over stacked black amps and abstract geometric color-block walls.\n[1.8s-3.7s] Dust motes swirl dynamically through the cramped raw creative den."),

    shot("W03", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen intense close-up inside the cyan-lit tin-roof rehearsal room. {D_HZ_WIN} strums his worn red-and-yellow geometric taped wooden acoustic-electric guitar furiously with his white-taped right fingers—suddenly a bright steel treble string snaps sharply upward mid-strum!",
         "3D stylized donghua guitar-snap action shot of 3D He Zhe from <Picture 1>.\n[0s-1.3s] He Zhe slashes his white-taped fingers powerfully across the guitar strings as a gleaming treble string snaps abruptly and coils upward in dynamic motion.\n[1.3s-3.7s] Without flinching for even a second, his fierce eyes lock down onto the tuning pegs as his hands move instantly to restring."),

    shot("W04", 3.3, "cut", False, [],
         "16:9 widescreen tactile macro close-up of He Zhe's white-taped fingers rapidly twisting a gleaming steel tuning peg on the scuffed wooden guitar headstock under cool cyan-amber rehearsal light (strictly zero brand logo on headstock).",
         "3D cinema restringing macro shot from <Picture 1>.\n[0s-1.8s] White-taped nimble fingers wind a fresh shining guitar string briskly around the brushed metal tuning post and pull it taut cleanly.\n[1.8s-3.7s] A quick thumb pluck vibrates the newly tightened string in shimmering crisp motion."),

    shot("W05", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen energetic cyan-lit 3D CG donghua medium shot inside the tin-roof rehearsal shack. Sweating and grinning wildly behind a scuffed drum kit, {D_LX_WIN} whips his wooden drumsticks into a blistering snare fill, sending tiny glowing dust puffs leaping off the drum skin!",
         "3D stylized donghua drumming action shot of 3D Luo Xiao from <Picture 1>.\n[0s-1.7s] Luo Xiao unleashes a fierce rhythmic flurry across the snare and cymbal with blurred wooden drumsticks while tiny visible dust motes erupt from the vibrating drumhead.\n[1.7s-3.7s] He finishes with a bold triumphant stick twirl and grins excitedly across the cramped shack."),

    shot("W06", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen dynamic 3D CG donghua medium two-shot inside the cyan-amber rehearsal shack. {D_LX_WIN} tosses a clear unbranded plastic water bottle across the room; {D_HZ_WIN} catches it cleanly one-handed, both youths bursting into fierce unstoppable grins.",
         "3D stylized donghua brotherhood shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.6s] The clear water bottle arcs briskly through the warm-cyan air and snaps securely into He Zhe's waiting left hand.\n[1.6s-3.7s] Both brothers exchange a fearless, energetic closed-lips grin and grab their gear ready to hit the stage."),

    shot("W07", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen dynamic HK alley evening 3D CG donghua medium shot (dry street, zero rain, zero text signs). Carrying the red-and-yellow taped wooden guitar in a worn gig bag and hauling a heavy snare case, {D_HZ_WIN} and {D_LX_WIN} stride energetically side-by-side through vivid out-of-focus cyan-and-red Hong Kong neon alley bokeh.",
         "3D stylized donghua city-stride shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Moving briskly down the glowing neon Hong Kong side street, He Zhe and Luo Xiao walk shoulder-to-shoulder carrying guitar and drum gear while blurred crimson and teal neon reflections sweep past.\n[1.8s-3.7s] Their loose jackets sway vibrantly with bold fearless youthful energy."),

    shot("W08", 3.3, "cut", True, [HZ, HZF],
         f"16:9 widescreen stark dimly-lit underground live-bar stage 3D CG donghua medium shot. Under a single harsh pale spotlight, {D_HZ_WIN} leans intensely forward pouring his soul into strumming his red-and-yellow taped wooden guitar on the cramped wooden stage.",
         "3D stylized donghua underground-gig shot of 3D He Zhe from <Picture 1>.\n[0s-1.8s] Under the solitary harsh white overhead spot, He Zhe drives his white-taped right hand fiercely across the guitar strings, messy black wolf-cut hair whipping dynamically across his brow.\n[1.8s-3.7s] Sweat glints sharply along his jaw as he plays with unrelenting passion."),

    shot("W09", 3.3, "cut", True, [LX, LXF],
         f"16:9 widescreen harsh-spotlight underground bar 3D CG donghua medium shot behind the modest drum kit. {D_LX_WIN} pounds out a driving tight rock beat with raw energy, leaning forward in total sync with his bandmate.",
         "3D stylized donghua bar-drumming shot of 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Luo Xiao drives heavy crisp strokes onto the snare and hi-hat cymbals, shoulders thrusting dynamically under stark cold overhead stage light.\n[1.8s-3.7s] His focused fierce gaze locks across the stage toward He Zhe."),

    shot("W10", 3.4, "cut", False, [],
         "16:9 widescreen stark reverse wide shot from behind the tiny illuminated wooden bar stage looking out across the dim underground club: rows of empty round tables sit coldly vacant, and the only three blurred spectators in the back stare down blankly at cold blue smartphone screens without clapping.",
         "3D cinema cold-audience reverse shot from <Picture 1>.\n[0s-1.8s] Cold blue smartphone glows flicker indifferently from three slumped blurred silhouettes across the mostly empty dark underground bar.\n[1.8s-3.7s] Camera pushes slowly past empty tables emphasizing the cruel freezing indifference."),

    shot("W11", 3.5, "cut", False, [],
         "16:9 widescreen tense low-angle close-up at the dark corner of the underground bar stage beside a scuffed black guitar amplifier with a tiny glowing red power LED: an impatient shadowed silhouette hand reaches abruptly down and yanks the thick black audio cable straight out of the amp jack!",
         "3D cinema pulled-plug sabotage shot from <Picture 1>.\n[0s-1.4s] A brusque shadowed hand yanks the heavy black audio plug violently out of the amp socket, trailing sparks of shadow as the tiny red LED instantly dies dark.\n[1.4s-3.7s] Simultaneously the harsh overhead stage spotlight snaps pitch-black, plunging the stage into brutal cold darkness."),

    # === ACT 2: HUMILIATION, BROTHERHOOD SHOULDER-CLASP & WINTER ROOFTOP BLACKOUT (0:38 - 1:38, 18 shots) ===
    shot("W12", 3.5, "cut", True, [HZ, HZF],
         f"16:9 widescreen dim cold cyan exit-lit 3D CG donghua close-up on the blackened underground bar stage. Standing frozen after his sound was cut, {D_HZ_WIN} grips the strap of his silent taped wooden guitar so tightly his white-taped knuckles turn pale, jaw locked hard and eyes burning red with fierce refused tears.",
         "3D stylized donghua quiet fury shot of 3D He Zhe from <Picture 1>.\n[0s-1.6s] Dim cyan emergency light grazes He Zhe's rigid face as his jaw clenches tightly and his white-taped hand trembles slightly gripping the silent guitar neck.\n[1.6s-3.7s] Refusing utterly to lower his head, his fiery dark eyes glare straight ahead in defiant resilience—strictly closed mouth."),

    shot("W13", 3.5, "cut", True, [HZ, LX],
         f"16:9 widescreen dark cyan-lit 3D CG donghua medium two-shot on the silenced bar stage. Stepping boldly straight into frame beside frozen {D_HZ_WIN}, {D_LX_WIN} slings a strong reassuring arm hard around He Zhe's tense shoulders and taps He Zhe's chest twice playfully with his worn wooden drumstick, grinning with fiery unshakeable loyalty.",
         "3D stylized donghua brotherhood-support shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.6s] Luo Xiao steps firmly beside He Zhe, wrapping a sturdy arm confidently around his shoulder and tapping He Zhe's chest briskly twice with his wooden drumstick.\n[1.6s-3.7s] He Zhe exhales sharply, tension lifting from his chin as he raises his eyes firmly with renewed fighting spirit."),

    shot("W14", 3.5, "cut", True, [HZ, LX],
         f"16:9 widescreen 3:00 AM dry Hong Kong neon back-alley rear wide tracking shot (ZERO rain, clean dry stone pavement, strictly zero readable text signs). Pure blurred cyan and crimson neon washes paint long dramatic shadows down the empty lane as {D_HZ_WIN} and {D_LX_WIN} wheel their heavy amp trolley and carry guitar & drum cases home side-by-side without drooping their heads.",
         "3D stylized donghua HK neon-alley walk of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] He Zhe and Luo Xiao stride steadily forward down the silent neon-washed back alley hauling their heavy band gear as crisp cyan and crimson light reflections trail across their jackets.\n[1.8s-3.7s] Neither slows nor looks defeated—their steady silhouettes press fiercely onward into the night."),

    shot("W15", 3.4, "dissolve", False, [],
         "16:9 widescreen freezing dry winter night close-up inside the cramped tin-roof tenement rehearsal shack (ZERO rain). Biting winter wind rattles the metal window frame, fluttering torn blank calendar pages along the wall as cold white night vapor drifts gently near the window gap.",
         "3D cinema harsh winter-arrival shot from <Picture 1>.\n[0s-1.8s] Fierce cold winter wind rattles the corrugated shack window loudly while thin blank paper sheets flutter rapidly across the drafty wall.\n[1.8s-3.7s] Cold blue winter air chills the cramped tin room under the lonely humming fluorescent bulb."),

    shot("W16", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen freezing dry winter night 3D CG donghua medium shot inside the cramped tin-roof rehearsal room. Bundled tight in their winter workwear and varsity jacket with visible pale white breath mist puffing lightly into the freezing air, {D_HZ_WIN} and {D_LX_WIN} huddle stubbornly over their instruments still grinding out new chords.",
         "3D stylized donghua winter-grind shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.7s] Visible faint white breath vapor rises in the frigid air as He Zhe strums a tense chord and Luo Xiao taps crisp practice rhythms on his knee with wooden drumsticks.\n[1.7s-3.7s] Overhead, the lone cyan fluorescent light tube begins flickering ominously."),

    shot("W17", 3.4, "cut", False, [],
         "16:9 widescreen dramatic interior close-up looking up at the lone cool cyan fluorescent tube bolted to the corrugated tin ceiling of the rehearsal room: freezing winter wind shakes the roof, sparks twitch inside the ballast, and the fluorescent tube flickers violently twice before snapping completely pitch-black!",
         "3D cinema power-outage shot from <Picture 1>.\n[0s-1.6s] The harsh cyan fluorescent light tube buzzes and strobes violently twice against the rattling tin ceiling.\n[1.6s-3.7s] With one abrupt sharp flash, power dies completely—plunging the entire cramped room into absolute pitch-black winter silence."),

    shot("W18", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen pitch-dark dim-moonlight 3D CG donghua medium shot inside the blacked-out winter rehearsal shack. Exhausted by one blow too many, {D_HZ_WIN} slides slowly down along the dead black amp stack onto the cold floor, burying his forehead silently into his white-taped hands as faint white breath rises.",
         "3D stylized donghua lowest-ebb shot of 3D He Zhe from <Picture 1>.\n[0s-1.7s] In freezing dim moonlight, He Zhe sinks quietly down against the dead amplifier and presses his white-taped fingers tightly into his messy dark hair.\n[1.7s-3.7s] Pale white breath mist curls slowly upward in the silent freezing darkness."),

    shot("W19", 3.4, "cut", False, [],
         "16:9 widescreen dramatic low-angle close-up on the cold concrete floor of the pitch-black rehearsal room: a scuffed sneaker kicks firmly against a rugged portable industrial white LED worklight—instantly a blindingly crisp beam of stark pure-white light blasts upward splitting the darkness!",
         "3D cinema worklight-ignition shot from <Picture 1>.\n[0s-1.3s] Luo Xiao's sneaker nudges the portable worklight switch decisively on the dark concrete floor.\n[1.3s-3.7s] Instantly a dazzling cone of stark pure-white light explodes upward through floating dust and freezing breath mist, shattering the gloom."),

    shot("W20", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen explosive low-angle backlit 3D CG donghua medium shot inside the rehearsal room lit fiercely upward by the stark white portable floor worklight. {D_LX_WIN} scoops up the red-and-yellow taped wooden guitar and thrusts it decisively straight into {D_HZ_WIN}'s arms, gripping his own snare drum and jerking his chin fiercely toward the iron rooftop door!",
         "3D stylized donghua ignition shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.6s] Bathed in blazing stark white uplight with white breath streaming in freezing air, Luo Xiao shoves the taped acoustic-electric guitar boldly back into He Zhe's chest.\n[1.6s-3.7s] He Zhe's fierce eyes catch fire instantly—he grabs the guitar neck tight and springs upward beside his grinning brother."),

    shot("W21", 3.3, "cut", True, [HZ, LX],
         f"16:9 widescreen dynamic backlit 3D CG donghua wide shot at the heavy rusted iron rooftop door on a freezing clear starry winter night (STRICTLY ZERO rain). {D_LX_WIN} kicks the rusted iron door wide open in one explosive stride as bitter dry winter wind swirls past; both {D_HZ_WIN} (with taped guitar) and {D_LX_WIN} (with snare & worklight) charge out onto the open concrete rooftop beneath blazing crisp winter stars!",
         "3D stylized donghua rooftop-breakout shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.5s] Luo Xiao boots the heavy iron rooftop door flying open against the starry freezing night sky as crisp wind blows jackets wildly.\n[1.5s-3.7s] Both brothers charge decisively onto the open rooftop carrying portable worklight, snare drum, and taped acoustic guitar."),

    shot("W22", 3.4, "cut", False, [],
         "16:9 widescreen dramatic wide low-angle rooftop shot on a freezing crystal-clear starry winter night (ZERO rain). Sitting on dry bare concrete, the solitary stark white portable LED worklight shoots a sculptural silver beam across empty concrete toward deep indigo starry skies and twinkling Hong Kong tower lights far below.",
         "3D cinema winter rooftop stage-setup shot from <Picture 1>.\n[0s-1.8s] Freezing night wind sweeps visible crisp breath-like air dust through the blinding white worklight beam against the crystal-clear starry sky.\n[1.8s-3.7s] Camera tilts dramatically upward framing the vast open rooftop as their fearless stage."),

    shot("W23", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen dramatic side-backlit 3D CG donghua medium shot on the freezing clear starry winter rooftop (ZERO rain, NO front close-up mouth lip-sync). Lit fiercely by the crisp white floor worklight with plumes of white winter breath mist streaming from him into brisk night wind, {D_HZ_WIN} throws his body forward strumming the red-and-yellow taped acoustic guitar with raw acoustic fury!",
         "3D stylized donghua rooftop guitar-fury shot of 3D He Zhe from <Picture 1>.\n[0s-1.8s] Freezing dry winter wind whips He Zhe's wolf-cut black hair and charcoal workwear jacket wildly as white breath plumes stream past stark white backlight.\n[1.8s-3.7s] His white-taped right hand slashes aggressively across the acoustic-electric guitar strings with full-body rebellious rock energy."),

    shot("W24", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen dynamic low-angle backlit 3D CG donghua medium shot on the freezing clear starry winter rooftop (ZERO rain). Breath billowing in white plumes under stark white worklight, {D_LX_WIN} hammers the portable snare drum mounted on the concrete ledge—every powerful strike launches crisp sparkling puffs of dry chalky dust upward into the freezing night beam!",
         "3D stylized donghua winter rooftop drumming of 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Luo Xiao slams his scuffed wooden drumsticks powerfully onto the snare head in freezing dry night air, sending luminous bursts of fine dust jumping upward into the stark white backlight.\n[1.8s-3.7s] Visible white winter breath streams dynamically as he drives the relentless beat."),

    shot("W25", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen sweeping 3D CG donghua orbiting wide shot on the freezing starry winter tenement rooftop (STRICTLY ZERO rain). Backlit dramatically like heroic rebels by the blazing white floor worklight with dense plumes of white breath mist pouring into the howling dry wind, {D_HZ_WIN} and {D_LX_WIN} play back-to-back with explosive full-body momentum against the glittering city skyline and deep starry sky.",
         "3D stylized donghua heroic rooftop performance of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Camera sweeps rapidly in a bold low orbit around He Zhe slamming his taped guitar and Luo Xiao hammering the snare drum while howling winter wind whips jackets and white breath vapor erupts through the stark white beam.\n[1.8s-3.7s] Crisp distant stars glitter sharply above the towering neon-lit city."),

    shot("W26", 3.3, "cut", False, [],
         "16:9 widescreen stark freezing winter night macro close-up at the concrete rooftop ledge (ZERO rain): fierce biting dry winter wind bends the lone vivid yellow wildflower almost flat against the rough gray concrete, yet its tough green stem clings fiercely and refuses to snap!",
         "3D cinema unyielding-wildflower shot from <Picture 1>.\n[0s-1.8s] Howling cold winter wind whips the bright yellow wildflower sharply sideways almost touching bare concrete, yet the resilient stem springs fiercely upright refusing to break.\n[1.8s-3.7s] Camera begins whipping swiftly upward from the concrete ledge toward the starry pitch-black sky."),

    shot("W27", 3.3, "cut", False, [],
         "16:9 widescreen breathtaking crystal-clear deep-indigo starry winter night sky shot above the rooftop (ZERO rain): a brilliant blazing silver-white SHOOTING STAR (meteor) slashes triumphantly right across the crisp starry firmament trailing a sparkling luminous silver tail!",
         "3D cinema shooting-star miracle shot from <Picture 1>.\n[0s-1.6s] A dazzling blazing silver-white shooting star slices rapidly across the crystal-clear starry winter night sky, trailing sparkling luminescent dust across deep indigo stars.\n[1.6s-3.7s] Its brilliant tail shimmers briefly before lighting up the starry expanse."),

    shot("W28", 3.3, "cut", True, [HZ, LX],
         f"16:9 widescreen dramatic low-angle backlit 3D CG donghua close-up on the freezing starry winter rooftop (ZERO rain). Looking up as the blazing shooting star reflects brightly across both pairs of fiery young eyes, {D_HZ_WIN} and {D_LX_WIN} lock eyes in fierce ecstatic certainty, white breath rising rapidly in the freezing light.",
         "3D stylized donghua starry-resolve shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.6s] Silver meteor glow reflects sharply in He Zhe's and Luo Xiao's fierce unyielding eyes while freezing winter wind whips He Zhe's dark hair.\n[1.6s-3.7s] Both brothers nod sharply in perfect telepathic sync, coiling their bodies for the ultimate downbeat."),

    shot("W29", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen explosive low-angle dramatic silhouette shot on the freezing dry starry winter rooftop (STRICTLY PURE WINTER NIGHT, ZERO summer light, ZERO rain). Backlit fiercely by the stark white floor worklight with swirling white breath mist against the starry black sky, {D_LX_WIN} throws both arms straight overhead lifting his scuffed wooden drumsticks into a bold commanding V-apex right before striking, while {D_HZ_WIN} leaps beside him raising his red-and-yellow taped guitar neck!",
         "3D stylized donghua climax-anticipation shot of 3D Luo Xiao and 3D He Zhe from <Picture 1>.\n[0s-1.6s] Against the pitch-black starry winter sky with stark white worklight blasting behind them and billowing breath mist swirling, Luo Xiao rockets both wooden drumsticks high overhead into a razor-sharp V silhouette.\n[1.6s-3.7s] He Zhe surges upward lifting his taped guitar neck as time seems to hang taut right at the peak right before the crushing downbeat."),

    # === ACT 3: VERSE 2 & PRE-CHORUS 2 — GRITTY REHEARSAL MONTAGE, RISING FIRE & SECOND ROOFTOP LAUNCH (1:38 - 2:28, 15 shots) ===
    # WAIT: Let's align EXACTLY with Song #6 LRC timestamps!
    # Look at LRC:
    # 0:13.20 - 1:02.19: Verse 1 + Pre-Chorus 1 ("细细个已知...哪怕满天风雨...决心同你等到结果")
    # 1:02.19 - 1:30.00: CHORUS 1 ("我信有天会沉溺荒岛终于等到这明媚长夏...挽手跟我奔向它不要怕")
    # 1:38.85 - 2:28.32: Verse 2 + Pre-Chorus 2 ("老人话距离理想最难的一步其实就是等...憧憬风光应该不远吗...决心同你等到结果")
    # 2:28.32 - 3:06.00: FINAL CHORUS PEAK ("我信有天会沉溺荒岛终于等到这明媚长夏...挽手跟我奔向它不要怕") -> THIS IS WHERE WINTER->SUMMER HARD MATCH-CUT MUST HIT AT ~2:28.5 (148.5s)!!
]
# Let's rebuild SHOTS cleanly with EXACT musical-section timing alignment to the real 190.51s LRC!
SHOTS = [
    # --- INTRO & VERSE 1 (0:00 - 0:38.2, 11 shots, ~37.8s): HK Tenement Wildflower, Shack Rehearsal, Broken String & Brotherhood ---
    shot("W01", 3.6, "cut", False, [],
         "16:9 widescreen atmospheric Hong Kong tenement rooftop night macro shot (dry night, ZERO rain, ZERO readable signs). Sprouting stubbornly from a cracked concrete ledge, a single vivid bright-yellow wildflower sways boldly in cool night wind while blurred cyan and crimson Hong Kong neon glows shimmer softly across the distant skyline.",
         "3D cinema HK rooftop establishing shot from <Picture 1>.\n[0s-1.8s] Brisk night wind continuously sways the vivid yellow wildflower rooted stubbornly in the concrete crack while distant blurred cyan-and-red city bokeh glows vividly.\n[1.8s-3.7s] Camera glides smoothly forward past the resilient flower toward the cyan-lit corrugated tin rehearsal shack."),

    shot("W02", 3.5, "cut", False, [],
         "16:9 widescreen moody cramped Hong Kong tin-roof rehearsal room interior wide shot (dry night, zero text). Corrugated metal roof, humming cool cyan fluorescent light tube, stacked vintage black amps, pure abstract geometric color-block graffiti murals (zero letters), vintage metal floor fan spinning.",
         "3D cinema rehearsal room shot from <Picture 1>.\n[0s-1.8s] The caged vintage metal floor fan oscillates steadily while cool cyan fluorescent light washes over stacked black amps and abstract geometric color-block murals.\n[1.8s-3.7s] Fine dust motes swirl dynamically through the raw creative den."),

    shot("W03", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen intense close-up inside the cyan-lit tin-roof rehearsal shack. {D_HZ_WIN} strums his worn red-and-yellow geometric taped wooden acoustic-electric guitar furiously with his white-taped fingers—suddenly a bright steel treble string snaps sharply upward mid-strum!",
         "3D stylized donghua guitar-snap action shot of 3D He Zhe from <Picture 1>.\n[0s-1.3s] He Zhe slashes his white-taped fingers powerfully across the strings as a gleaming steel string snaps abruptly and coils upward.\n[1.3s-3.7s] Without blinking or hesitating, his fierce eyes drop instantly to the tuning pegs as his hands move swiftly to fix it."),

    shot("W04", 3.3, "cut", False, [],
         "16:9 widescreen tactile macro close-up of He Zhe's white-taped fingers rapidly winding a fresh shining steel guitar string around a brushed metal tuning peg on the scuffed wooden headstock (strictly zero brand letters).",
         "3D cinema restringing macro from <Picture 1>.\n[0s-1.8s] Nimble white-taped fingers twist the gleaming tuning peg swiftly, pulling the fresh bright steel string taut.\n[1.8s-3.7s] A crisp thumb pluck sets the new string shimmering cleanly."),

    shot("W05", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen energetic cyan-lit 3D CG donghua medium shot inside the tin-roof rehearsal shack. Sweating and grinning behind a scuffed drum kit, {D_LX_WIN} unleashes a crisp snare-and-cymbal fill that launches tiny glowing dust clouds off the drumhead!",
         "3D stylized donghua drumming shot of 3D Luo Xiao from <Picture 1>.\n[0s-1.7s] Luo Xiao hammers a fierce rhythmic groove across snare and cymbal with blurred wooden drumsticks as fine dust jumps off the vibrating drum skin.\n[1.7s-3.7s] He spins one drumstick briskly and beams across the room."),

    shot("W06", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen lively 3D CG donghua medium two-shot inside the cramped rehearsal shack. {D_LX_WIN} tosses a clear unbranded plastic water bottle across the room; {D_HZ_WIN} catches it cleanly one-handed, both youths breaking into fearless loyal grins.",
         "3D stylized donghua brotherhood shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.6s] The clear water bottle arcs cleanly across the cyan-lit room and snaps effortlessly into He Zhe's waiting left hand.\n[1.6s-3.7s] Both brothers flash fierce energetic closed-lips grins and sling their gear over their shoulders."),

    shot("W07", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen vibrant evening Hong Kong back-alley 3D CG donghua tracking shot (dry clean street, ZERO rain, ZERO readable signs). Hauling their red-and-yellow taped wooden guitar and heavy snare case, {D_HZ_WIN} and {D_LX_WIN} stride briskly side-by-side through blurred cyan-and-red neon bokeh.",
         "3D stylized donghua city-stride shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Striding briskly down the glowing neon Hong Kong lane carrying guitar and drum cases, their loose jackets swing dynamically as colorful abstract neon reflections sweep across the pavement.\n[1.8s-3.7s] Both look fiercely eager heading toward the underground gig."),

    shot("W08", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen stark dimly-lit underground live-bar stage 3D CG donghua medium shot. Under a solitary cold white spotlight, {D_HZ_WIN} leans intensely forward pouring every ounce of fire into strumming his red-and-yellow taped wooden guitar on the cramped wooden stage.",
         "3D stylized donghua underground-gig shot of 3D He Zhe from <Picture 1>.\n[0s-1.8s] Under harsh pale stage light, He Zhe drives his white-taped right hand fiercely across the guitar strings while messy black wolf-cut hair whips dynamically across his forehead.\n[1.8s-3.7s] Sweat shines along his angular jaw in raw passion."),

    shot("W09", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen harsh-spotlight underground club 3D CG donghua medium shot behind the tight drum kit. {D_LX_WIN} pounds out a driving tight beat with electric intensity, eyes locked brightly on his partner.",
         "3D stylized donghua bar-drumming shot of 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Luo Xiao drives heavy crisp strokes across snare and cymbals under cold stark lighting.\n[1.8s-3.7s] His focused fierce gaze stays locked onto He Zhe with total trust."),

    shot("W10", 3.5, "cut", False, [],
         "16:9 widescreen stark reverse wide shot from behind the tiny lit bar stage looking across the cold underground club: rows of vacant round tables sit empty while the only three blurred spectators slump far in the back staring blankly at cold blue phone screens.",
         "3D cinema cold-audience reverse shot from <Picture 1>.\n[0s-1.8s] Cold blue phone screens flicker indifferently from three blurred slumped silhouettes across the mostly empty dark underground bar.\n[1.8s-3.7s] Camera pushes steadily past empty chairs highlighting the freezing apathy."),

    shot("W11", 3.5, "cut", False, [],
         "16:9 widescreen sharp low-angle close-up beside a scuffed black stage guitar amplifier with a tiny red LED: an impatient shadowed hand enters frame and brusquely yanks the heavy black audio cable straight out of the amp jack!",
         "3D cinema pulled-plug sabotage shot from <Picture 1>.\n[0s-1.4s] The shadowed hand yanks the black audio cable roughly out of the amplifier socket and the tiny red power light instantly winks out.\n[1.4s-3.7s] Simultaneously the overhead white stage spotlight snaps completely off into cold gloom."),

    # --- PRE-CHORUS 1 & CHORUS 1 (0:38.2 - 1:34.0, 16 shots, ~55.5s): Humiliation, Brotherhood, 3AM Neon Alley & First Hope ---
    shot("W12", 3.5, "cut", True, [HZ, HZF],
         f"16:9 widescreen dim cold cyan exit-lit 3D CG donghua close-up on the blackened bar stage. Frozen holding his silenced red-and-yellow taped wooden guitar, {D_HZ_WIN} clenches his white-taped knuckles white on the guitar strap, eyes burning fiercely red refusing to bow.",
         "3D stylized donghua quiet fury shot of 3D He Zhe from <Picture 1>.\n[0s-1.6s] Dim cyan exit glow outlines He Zhe's tight angular jaw as his white-taped fingers clench firmly around the silenced guitar neck.\n[1.6s-3.7s] Refusing utterly to bow his head, his eyes blaze with stubborn unbreakable pride—strictly closed mouth."),

    shot("W13", 3.5, "cut", True, [HZ, LX],
         f"16:9 widescreen dark cyan-lit 3D CG donghua medium two-shot on the silenced bar stage. Stepping boldly forward beside rigid {D_HZ_WIN}, {D_LX_WIN} throws a strong loyal arm firmly around He Zhe's shoulders and knocks He Zhe's chest twice playfully with his worn wooden drumstick, grinning with fierce unshakeable brotherhood.",
         "3D stylized donghua brotherhood-support shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.6s] Luo Xiao steps firmly beside He Zhe, wrapping a sturdy arm confidently around his shoulder and tapping He Zhe's chest twice with his wooden drumstick.\n[1.6s-3.7s] He Zhe exhales sharply, lifting his chin back high with reignited grit."),

    shot("W14", 3.5, "cut", True, [HZ, LX],
         f"16:9 widescreen 3:00 AM dry Hong Kong neon back-alley rear wide tracking shot (ZERO rain, ZERO text signs). Abstract cyan and crimson neon washes paint long rich reflections down the empty lane as {D_HZ_WIN} and {D_LX_WIN} haul their heavy amp trolley and guitar case home side-by-side.",
         "3D stylized donghua HK neon-alley walk of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] He Zhe and Luo Xiao stride steadily forward down the silent neon-washed back alley hauling their heavy band gear while blurred teal and red light sweeps past.\n[1.8s-3.7s] Their resolute silhouettes move cleanly onward without drooping."),

    shot("W15", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen moody 3:00 AM Hong Kong neon street close-up (dry air, zero rain). Walking beside the rolling amp trolley with neon cyan and amber bokeh shimmering behind, {D_HZ_WIN} glances silently up at the distant night sky, fiery stubborn conviction gleaming in his dark eyes.",
         "3D stylized donghua midnight-resolve close-up of 3D He Zhe from <Picture 1>.\n[0s-1.7s] Passing colorful neon bokeh sweeps smoothly across He Zhe's angular profile and messy black wolf-cut hair.\n[1.7s-3.7s] He tightens his hand around the guitar case handle, eyes gleaming with unyielding resolve."),

    shot("W16", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen moody 3:00 AM Hong Kong neon alley close-up (dry air, zero rain). Pulling the amp trolley behind his partner, {D_LX_WIN} spins a wooden drumstick effortlessly between his fingers with a fearless bright closed-lips grin.",
         "3D stylized donghua midnight-optimism close-up of 3D Luo Xiao from <Picture 1>.\n[0s-1.7s] Colorful abstract neon light slides smoothly across Luo Xiao's crisp buzz-cut and varsity jacket as he twirls a wooden drumstick smoothly.\n[1.7s-3.7s] His resilient bright eyes stay steadily fixed forward in total belief."),

    shot("W17", 3.5, "cut", True, [HZ, LX],
         f"16:9 widescreen dramatic dawn-break Hong Kong tenement rooftop wide shot (dry crisp early morning golden-blue light, ZERO rain). Back on their high concrete rooftop overlooking sprawling glowing Hong Kong skyscrapers bathed in golden sunrise mist, {D_HZ_WIN} (strapping on his taped wooden guitar) and {D_LX_WIN} lean against the concrete parapet gazing out toward the rising sun.",
         "3D stylized donghua sunrise-dream wide shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Crisp morning wind whips their jackets across the high tenement rooftop while golden sunrise rays slowly ignite distant city skyscrapers and drifting clouds.\n[1.8s-3.7s] Both brothers gaze far out over the waking horizon believing fiercely in their day to come."),

    shot("W18", 3.5, "cut", True, [HZ, HZF],
         f"16:9 widescreen golden sunrise backlit 3D CG donghua medium shot on the open tenement rooftop (dry sunlit breeze). Wind sweeping his dark hair, {D_HZ_WIN} strikes a soaring passionate chord on his red-and-yellow taped acoustic-electric guitar facing the blazing morning sun.",
         "3D stylized donghua sunrise-chord shot of 3D He Zhe from <Picture 1>.\n[0s-1.8s] Radiant golden sunrise wind blows He Zhe's wolf-cut hair and charcoal jacket while his white-taped right hand sweeps powerfully across the wooden guitar strings.\n[1.8s-3.7s] Warm golden sunbeams halo his guitar and determined uplifted eyes."),

    shot("W19", 3.5, "cut", True, [LX, LXF],
         f"16:9 widescreen golden sunrise backlit 3D CG donghua medium shot on the open tenement rooftop. Seated atop a weathered wooden crate drumming rhythmically on his portable snare against dazzling golden clouds, {D_LX_WIN} grins fiercely in warm sunrise wind.",
         "3D stylized donghua sunrise-beat shot of 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Golden morning sunbeams backlight Luo Xiao as he drives crisp energetic drumbeats across the rooftop snare in soaring wind.\n[1.8s-3.7s] His confident joyful grin glows bright against the sunlit skyline."),

    shot("W20", 3.5, "cut", False, [],
         "16:9 widescreen luminous golden sunrise macro shot at the tenement rooftop ledge: the lone bright-yellow wildflower rooted in the concrete crack glows radiant gold in morning sunlight, petals swaying vigorously in clean morning wind.",
         "3D cinema golden-wildflower shot from <Picture 1>.\n[0s-1.8s] Brilliant golden sunrise rays illuminate the stubborn yellow wildflower swaying vigorously in crisp rooftop breeze.\n[1.8s-3.7s] Tiny backlit pollen and morning dust shimmer gracefully around the unbowed bloom."),

    shot("W21", 3.5, "cut", True, [HZ, LX],
         f"16:9 widescreen soaring sunrise rooftop 3D CG donghua medium two-shot. {D_HZ_WIN} and {D_LX_WIN} stand side-by-side leaning into the warm morning breeze, bumping shoulders playfully while holding guitar and drumsticks against blazing amber sunrise clouds.",
         "3D stylized donghua brothers-at-dawn shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Morning wind billows their jackets vividly as He Zhe and Luo Xiao bump shoulders with effortless fearless camaraderie under brilliant golden clouds.\n[1.8s-3.7s] Camera sweeps gently upward framing them heroically against the boundless sky."),

    shot("W22", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen raw energetic 3D CG donghua montage medium shot back inside the tin-roof rehearsal room at night: sweat dripping past his brow, {D_HZ_WIN} practices rapid intricate chord changes over and over on his taped wooden guitar beside scribbled blank chord sheets (zero readable text).",
         "3D stylized donghua practice-grind shot of 3D He Zhe from <Picture 1>.\n[0s-1.8s] He Zhe's white-taped fingers fly rapidly along the wooden guitar fretboard under intense cyan-amber lamp glow.\n[1.8s-3.7s] Pure relentless focus burns steadily in his eyes."),

    shot("W23", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen raw energetic 3D CG donghua close-up inside the tin-roof rehearsal room: {D_LX_WIN} grips his scuffed drumsticks tighter, hammering blistering rapid double-stroke practice rolls on a rubber pad beside stacks of empty water bottles.",
         "3D stylized donghua drum-grind shot of 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Luo Xiao's wooden drumsticks blur rapidly in crisp rhythmic precision as sweat streaks down his temple.\n[1.8s-3.7s] Unstoppable grit glows across his determined brow."),

    shot("W24", 3.4, "cut", False, [],
         "16:9 widescreen raw tactile macro close-up inside the rehearsal shack: scuffed wooden drumsticks resting crossed atop a worn drum skin speckled with fine splinter marks beside freshly torn white athletic finger-tape rolls.",
         "3D cinema grit-detail macro shot from <Picture 1>.\n[0s-1.8s] Warm tungsten lamp light glides across the battered drumhead, splintered drumsticks, and white medical finger-tape rolls telling the story of hundreds of grinding hours.\n[1.8s-3.7s] Fine studio dust drifts gently through the warm lamp beam."),

    shot("W25", 3.5, "cut", True, [HZ, LX],
         f"16:9 widescreen dynamic 3D CG donghua wide shot inside the cramped rehearsal shack as golden daylight fades into harsh cold blue winter twilight outside the dusty window: {D_HZ_WIN} and {D_LX_WIN} never stop working, tightening every beat together.",
         "3D stylized donghua passing-months shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Outside the small tin-shack window, crisp clouds race across cooling winter twilight sky while He Zhe and Luo Xiao play relentlessly inside.\n[1.8s-3.7s] Cold blue winter twilight deepens around the humming fluorescent shack."),

    shot("W26", 3.5, "dissolve", False, [],
         "16:9 widescreen freezing dry winter night close-up at the tin-roof rehearsal room window (STRICTLY ZERO rain). Biting winter gale rattles the steel window frame and whips blank paper sheets across the drafty desk as freezing vapor creeps indoors.",
         "3D cinema harsh winter-onset shot from <Picture 1>.\n[0s-1.8s] Howling cold winter wind rattles the corrugated metal frame and sends loose blank sheets fluttering violently inside.\n[1.8s-3.7s] Freezing blue night air tightens its grip over the tiny rooftop shack."),

    # --- VERSE 2 & PRE-CHORUS 2 (1:34.0 - 2:28.3, 16 shots, ~54.4s): Harsh Winter Blackout -> Emergency Light -> Starry Rooftop & Shooting Star -> Raised Drumsticks Match-Cut! ---
    shot("W27", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen freezing dry winter night 3D CG donghua medium shot inside the tin-roof rehearsal shack. Visible plumes of white winter breath rising in freezing air, {D_HZ_WIN} and {D_LX_WIN} stay bundled in heavy jackets stubbornly rehearsing under the straining fluorescent light.",
         "3D stylized donghua winter-rehearsal shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.7s] Pale white breath mist curls constantly into the frigid air as He Zhe strums tensely and Luo Xiao keeps strict rhythm.\n[1.7s-3.7s] Suddenly the overhead cyan light flickers harshly twice."),

    shot("W28", 3.4, "cut", False, [],
         "16:9 widescreen sharp upward close-up of the humming cyan fluorescent tube bolted to the corrugated tin ceiling: fierce winter wind rattles the roof, the fluorescent tube strobes violently twice, and snaps completely dead into pitch blackness!",
         "3D cinema power-outage shot from <Picture 1>.\n[0s-1.5s] The lone cyan light tube flickers violently twice against the shivering corrugated metal ceiling.\n[1.5s-3.7s] With one harsh final spark, power cuts dead completely—swallowing the entire shack in freezing blackness."),

    shot("W29", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen pitch-dark dim-moonlight 3D CG donghua medium shot inside the blacked-out winter shack. Exhausted by months of waiting and rejection, {D_HZ_WIN} slides slowly down against the dead black amplifier stack onto the freezing concrete floor, burying his face in his white-taped hands.",
         "3D stylized donghua dark-ebb shot of 3D He Zhe from <Picture 1>.\n[0s-1.7s] In freezing dim moonlight, He Zhe sinks quietly down beside the dead amp and buries his face briefly in his white-taped fingers.\n[1.7s-3.7s] Visible white winter breath rises slowly in the desolate dark silence."),

    shot("W30", 3.4, "cut", False, [],
         "16:9 widescreen dramatic low-angle close-up on the dark concrete floor: Luo Xiao's sneaker kicks firmly against the switch of a rugged portable white LED floor worklight—instantly a blindingly crisp stark pure-white beam blasts straight upward splitting the black room!",
         "3D cinema worklight-ignition shot from <Picture 1>.\n[0s-1.3s] Luo Xiao's shoe snaps the portable worklight switch decisively on the concrete floor.\n[1.3s-3.7s] Instantly a fierce cone of pure blinding white light blasts skyward through swirling winter breath mist and dust."),

    shot("W31", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen explosive low-angle backlit 3D CG donghua medium shot inside the shack lit dramatically upward by the stark white portable floor worklight. {D_LX_WIN} scoops up the red-and-yellow taped wooden guitar and thrusts it decisively straight into {D_HZ_WIN}'s arms, gripping his snare drum and jerking his chin fiercely toward the rusted rooftop door!",
         "3D stylized donghua reignition shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.6s] Lit dramatically from below in blazing white light with billowing breath vapor, Luo Xiao shoves the taped acoustic-electric guitar boldly back into He Zhe's hands.\n[1.6s-3.7s] Fire erupts back into He Zhe's dark eyes—he seizes the guitar neck and springs upright ready to conquer the night."),

    shot("W32", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen dynamic backlit 3D CG donghua wide shot at the heavy rusted iron rooftop door on a freezing clear starry winter night (STRICTLY ZERO rain). {D_LX_WIN} kicks the iron door wide open into howling freezing wind as {D_HZ_WIN} (with taped guitar) and {D_LX_WIN} (with snare & worklight) storm out onto the open concrete rooftop beneath blazing crisp winter stars!",
         "3D stylized donghua rooftop-breakout of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.5s] Luo Xiao boots the heavy iron rooftop door flying open against the starry winter night sky as crisp wind blows jackets back.\n[1.5s-3.7s] Both brothers charge decisively onto the open concrete rooftop carrying worklight, snare, and taped guitar."),

    shot("W33", 3.4, "cut", False, [],
         "16:9 widescreen dramatic low-angle rooftop shot on a freezing crystal-clear starry winter night (ZERO rain): the solitary stark white portable LED floor worklight shoots a sculptural silver beam across empty dry concrete toward deep starry skies and glittering distant Hong Kong skyscrapers.",
         "3D cinema winter-rooftop stage shot from <Picture 1>.\n[0s-1.8s] Freezing night wind sweeps visible air dust through the blinding white worklight beam beneath crystal-clear stars.\n[1.8s-3.7s] Camera sweeps upward turning the barren winter roof into a grand rebellious arena."),

    shot("W34", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen dramatic side-backlit 3D CG donghua medium shot on the freezing clear starry winter rooftop (ZERO rain, NO front close-up mouth lip-sync). Lit fiercely by the crisp white floor worklight with plumes of white winter breath mist streaming into howling wind, {D_HZ_WIN} lunges forward strumming his red-and-yellow taped acoustic guitar with unstoppable acoustic fury!",
         "3D stylized donghua rooftop guitar-fury shot of 3D He Zhe from <Picture 1>.\n[0s-1.8s] Freezing dry winter gale whips He Zhe's dark wolf-cut hair and charcoal workwear jacket wildly as white breath plumes stream past stark white backlight.\n[1.8s-3.7s] His white-taped right hand slashes powerfully across the wooden guitar strings with explosive full-body conviction."),

    shot("W35", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen dynamic low-angle backlit 3D CG donghua medium shot on the freezing clear starry winter rooftop (ZERO rain). White breath plumes billowing sharply in crisp worklight, {D_LX_WIN} slams his wooden drumsticks down onto the portable snare drum—each pounding blow launches luminous puffs of fine chalky dust upward into the stark white beam!",
         "3D stylized donghua winter rooftop drumming of 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Luo Xiao hammers fierce driving hits onto the snare head in freezing dry night air, launching shimmering puffs of fine dust upward into the blinding backlight.\n[1.8s-3.7s] Visible white winter breath streams powerfully with every thunderous stroke."),

    shot("W36", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen sweeping 3D CG donghua orbiting wide shot on the freezing starry winter tenement rooftop (STRICTLY ZERO rain). Backlit like defiant heroes by the stark white worklight with dense plumes of white breath mist pouring into howling winter wind, {D_HZ_WIN} and {D_LX_WIN} play back-to-back with explosive full-body momentum against glittering skyscrapers and deep stars.",
         "3D stylized donghua heroic rooftop performance of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Camera orbits rapidly around He Zhe driving his taped guitar and Luo Xiao hammering the snare drum while howling dry winter wind whips coats and white breath plumes swirl.\n[1.8s-3.7s] Crisp winter stars blaze intensely over the entire neon city below."),

    shot("W37", 3.4, "cut", False, [],
         "16:9 widescreen dramatic freezing winter night macro close-up at the rough concrete rooftop edge (ZERO rain): ferocious biting dry winter wind bends the lone vivid yellow wildflower almost flat against bare concrete, yet its stubborn green stem refuses utterly to snap!",
         "3D cinema unyielding-wildflower shot from <Picture 1>.\n[0s-1.8s] Howling winter wind bends the bright yellow wildflower sharply sideways almost touching cold concrete, yet its tough stem snaps resiliently upright refusing to break.\n[1.8s-3.7s] Camera tilts sharply upward from the concrete edge toward the deep black starry sky."),

    shot("W38", 3.4, "cut", False, [],
         "16:9 widescreen breathtaking crystal-clear deep-indigo starry winter night sky shot above the rooftop (ZERO rain): a dazzling silver-white SHOOTING STAR (meteor) slices triumphantly right across the pitch-black starry sky leaving a shimmering bright luminous trail!",
         "3D cinema shooting-star miracle shot from <Picture 1>.\n[0s-1.6s] A blazing bright silver-white shooting star tears cleanly across the crystal-clear starry winter firmament, trailing glittering luminescent dust across the dark sky.\n[1.6s-3.7s] Its shining silver wake lights up the entire starry horizon."),

    shot("W39", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen stark-backlit freezing winter rooftop 3D CG donghua close-up (ZERO rain). Watching the shooting star streak across the night sky reflected brightly inside his fierce amber-dark eyes, {D_HZ_WIN} tightens his white-taped grip on the guitar neck with wild soaring adrenaline, breath steaming in crisp cold air.",
         "3D stylized donghua meteor-reflection close-up of 3D He Zhe from <Picture 1>.\n[0s-1.6s] Silver shooting-star light flashes vividly across He Zhe's fierce uplifted eyes as freezing winter wind whips his dark hair.\n[1.6s-3.7s] He coils forward ready to explode into the final chord."),

    shot("W40", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen stark-backlit freezing winter rooftop 3D CG donghua close-up (ZERO rain). Catching the silver meteor light across his grinning determined face, {D_LX_WIN} grips both scuffed wooden drumsticks tight and draws his shoulders back with thunderous anticipation.",
         "3D stylized donghua anticipation close-up of 3D Luo Xiao from <Picture 1>.\n[0s-1.6s] Crisp winter breath streams past Luo Xiao's energized smiling face as stark white worklight gleams off his raised wooden drumsticks.\n[1.6s-3.7s] He throws his head slightly back coiling all his power for the massive downbeat."),

    shot("W41", 3.3, "cut", True, [HZ, LX],
         f"16:9 widescreen iconic low-angle dramatic silhouette shot on the freezing dry starry winter rooftop (STRICTLY PURE WINTER NIGHT, ZERO summer light, ZERO rain). Backlit furiously by the stark white floor worklight with swirling white breath mist against the starry pitch-black sky, {D_LX_WIN} throws both arms straight overhead lifting his scuffed wooden drumsticks into a commanding V-apex right before striking while {D_HZ_WIN} leaps beside him lifting his taped guitar neck!",
         "3D stylized donghua Match-Cut launch shot of 3D Luo Xiao and 3D He Zhe from <Picture 1>.\n[0s-1.6s] Against the pitch-black starry winter sky with stark white worklight blasting behind them and white breath plumes swirling, Luo Xiao whips both wooden drumsticks high overhead into an iconic V-silhouette.\n[1.6s-3.7s] He Zhe vaults lightly upward lifting his taped guitar neck as motion slows tautly right at the peak millisecond before the shattering downbeat."),

    # === ACT 4: HARD MATCH-CUT AT 2:28.5 (148.5s) -> BLAZING MIDSUMMER OUTDOOR MUSIC FESTIVAL & CONFETTI WAVE! (2:28.5 - 3:10.5, 16 shots, ~42.5s) ===
    shot("W42", 3.5, "cut", True, [LX, LXF],
         f"16:9 widescreen explosive matching low-angle wide shot transforming COMPLETELY into a BLAZING SUNNY MIDSUMMER OUTDOOR MUSIC FESTIVAL MAIN STAGE under dazzling blue sky and warm golden sunbeams (STRICTLY PURE MIDSUMMER DAYLIGHT, ZERO winter gloom, ZERO rain, ZERO text signs). Matching the exact drumstick arc, {D_LX_SUM} slams both wooden drumsticks down hard onto a gleaming chrome festival drum kit—instantly launching massive shimmering clouds of bright GOLDEN METALLIC CONFETTI RIBBONS erupting skyward!",
         "3D stylized donghua explosive Match-Cut impact of 3D Luo Xiao from <Picture 1>.\n[0s-1.3s] In blazing midsummer sunshine under crystal blue sky, Luo Xiao's wooden drumsticks smash down thunderously onto the gleaming crash cymbals—detonating dense shimmering ribbons of bright golden confetti erupting skyward through blazing sunbeams.\n[1.3s-3.7s] Camera rockets swiftly backward and upward revealing the massive sunlit outdoor main stage and tens of thousands of waving sunlit hands below."),

    shot("W43", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen electrifying sun-drenched midsummer outdoor festival 3D CG donghua medium tracking shot (zero text signs). Jacket gone, wearing ONLY his sweat-bright plain heavy white T-shirt and olive cargo trousers, {D_HZ_SUM} sprints boldly down the sunlit catwalk strumming the EXACT SAME red-and-yellow taped acoustic-electric guitar as thousands of shimmering golden confetti ribbons rain down through blazing summer sunbeams!",
         "3D stylized donghua summer-stage sprint of 3D He Zhe from <Picture 1>.\n[0s-1.8s] Dense ribbons of bright golden metallic confetti swirl continuously through dazzling summer sunbeams as He Zhe sprints energetically down the sunlit festival runway strumming his red-and-yellow taped wooden guitar.\n[1.8s-3.7s] Pure radiant triumph lights his face as golden light flares brightly across the soaring stage trusses."),

    shot("W44", 3.4, "cut", False, [],
         "16:9 widescreen breathtaking grand festival arena wide shot looking from stage edge over tens of thousands of cheering sunlit spectators filling a vast green summer hillside park beneath vivid blue sky, waving hands like a boundless golden sunlit ocean beneath raining clouds of bright golden confetti ribbons (strictly zero text on clean geometric light trusses).",
         "3D cinema ten-thousand-crowd wave from <Picture 1>.\n[0s-1.8s] Tens of thousands of sunlit arms surge joyfully up and down in unison across the massive outdoor festival lawn while glittering golden confetti ribbons rain endlessly through radiant summer sunbeams.\n[1.8s-3.7s] Camera sweeps grandly across the vibrant ocean of waving humanity."),

    shot("W45", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen blazing sunlit midsummer outdoor festival 3D CG donghua medium shot at the gleaming drum riser. Wearing his washed charcoal short-sleeve T-shirt with gleaming sweat and pure wild joy, {D_LX_SUM} pounds the festival drums amidst swirling clouds of sparkling golden confetti ribbons!",
         "3D stylized donghua summer-drumming joy of 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Shimmering golden confetti strips flutter continuously through bright summer sunbeams as Luo Xiao hammers the gleaming cymbals and snare with explosive ecstatic energy.\n[1.8s-3.7s] He looks straight down the sunny runway toward He Zhe beaming with massive unrestrained joy."),

    shot("W46", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen triumphant sunlit midsummer festival 3D CG donghua medium wide two-shot on the huge outdoor stage surrounded by dancing golden confetti ribbons and glowing geometric stage lights (zero text). {D_HZ_SUM} with his taped wooden guitar pivots back toward {D_LX_SUM} on the drum riser—across sparkling golden sunlight both brothers lock eyes in ecstatic victorious grins!",
         "3D stylized donghua stage-triumph shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Sparkling golden confetti rains continuously through blazing summer sunbeams as He Zhe leaps lightly back toward the drum riser strumming boldly while Luo Xiao raises a drumstick high.\n[1.8s-3.7s] Across the blazing sunlit stage, both brothers share an unforgettable triumphant closed-lips grin."),

    shot("W47", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen radiant sunlit midsummer festival 3D CG donghua low-angle hero close-up of {D_HZ_SUM} at the front edge of the main stage holding his worn red-and-yellow taped acoustic guitar high as golden confetti streams past bright blue sky behind him.",
         "3D stylized donghua hero-sunlight shot of 3D He Zhe from <Picture 1>.\n[0s-1.8s] Glittering golden confetti ribbons dance continuously through dazzling summer wind around He Zhe's tousled black hair and crisp white T-shirt.\n[1.8s-3.7s] He breathes deeply with radiant glowing eyes, soaking in the blazing sunlit miracle they fought so hard to reach."),

    shot("W48", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen glorious golden-orange midsummer sunset 3D CG donghua rear wide shot from behind {D_HZ_SUM} and {D_LX_SUM} standing shoulder-to-shoulder at the edge of the vast outdoor festival stage looking out over tens of thousands of swaying hands and flying golden confetti under blazing tangerine sunset clouds.",
         "3D stylized donghua victory-reverse shot of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Standing tall shoulder-to-shoulder at the stage edge, He Zhe and Luo Xiao gaze over the roaring sunset crowd as golden confetti drifts skyward in warm summer wind.\n[1.8s-3.7s] Warm tangerine sunset rays wrap both silhouettes in heroic luminous glow."),

    shot("W49", 3.4, "dissolve", False, [],
         "16:9 widescreen serene glowing midsummer orange-pink sunset wide shot across the emptied massive outdoor music festival stage: thousands of gleaming golden confetti scraps swirl playfully across the warm stage floor in gentle summer evening breeze beneath glowing peach-gold sky (zero text).",
         "3D cinema post-show sunset-stage shot from <Picture 1>.\n[0s-1.8s] Shimmering golden metallic confetti ribbons and paper scraps dance gently across the wide empty festival stage in warm pink-orange midsummer evening breeze.\n[1.8s-3.7s] Camera glides smoothly down toward the sunlit front stage edge."),

    shot("W50", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen warm radiant midsummer sunset 3D CG donghua medium shot at the front edge of the high outdoor festival stage. Exhausted yet glowing with pure joy, {D_HZ_SUM} and {D_LX_SUM} sit side-by-side dangling their legs off the sunlit stage edge under flaming pink-orange sunset clouds; their worn red-and-yellow taped wooden guitar and scuffed drumsticks lean peacefully beside them.",
         "3D stylized donghua sunset-edge brotherhood of 3D He Zhe and 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Warm midsummer evening breeze ripples He Zhe's white T-shirt and Luo Xiao's charcoal T-shirt as they swing their sneakers comfortably off the stage edge admiring the vibrant sunset sky.\n[1.8s-3.7s] Both turn smoothly toward each other and share a relaxed, deeply grateful closed-lips grin."),

    shot("W51", 3.4, "cut", False, [],
         "16:9 widescreen warm sunset close-up on the wooden festival stage floor beside dangling legs: the iconic worn natural-wood acoustic-electric guitar patched with red and yellow geometric tape rests peacefully beside two scuffed wooden drumsticks dusted with shimmering golden confetti scraps (zero letters).",
         "3D cinema iconic-instruments callback shot from <Picture 1>.\n[0s-1.8s] Warm pink-gold midsummer sunset light gleams softly across the battle-scarred red-and-yellow taped guitar and scuffed drumsticks while stray golden confetti flutters past in gentle wind.\n[1.8s-3.7s] The humble tenement gear now shines victorious under wide summer skies."),

    shot("W52", 3.4, "cut", False, [],
         "16:9 widescreen breathtaking warm midsummer sunset low-angle wide shot across the sprawling green grassy hillside bordering the outdoor festival stage: HUNDREDS of vibrant bright-YELLOW WILDFLOWERS—exact twins of the lone concrete-crack flower—bloom in an endless radiant golden sea swaying vividly in warm summer wind as stray golden confetti flutters softly into the blossoms!",
         "3D cinema wildflowers-blooming-everywhere callback from <Picture 1>.\n[0s-1.8s] Hundreds of vibrant bright-yellow wildflowers ripple continuously across the sunlit green hillside in lush warm midsummer wind while shimmering golden confetti strips drift down among the glowing petals.\n[1.8s-3.7s] Camera glides smoothly across the boundless blooming field, bringing the lone winter wildflower full circle."),

    shot("W53", 3.4, "cut", True, [HZ, HZF],
         f"16:9 widescreen luminous warm midsummer sunset 3D CG donghua close-up on the high stage edge. Looking out over the blooming yellow wildflower hillside and blazing pink-orange sky, {D_HZ_SUM} smiles openly with shining joyful eyes as warm evening wind lifts his dark wolf-cut hair.",
         "3D stylized donghua sunset smile of 3D He Zhe from <Picture 1>.\n[0s-1.8s] Warm orange sunset breeze continuously sweeps He Zhe's black hair while glowing peach-gold sky illuminates his bright joyful eyes.\n[1.8s-3.7s] He lifts his white-taped right hand smoothly toward his brother beside him."),

    shot("W54", 3.4, "cut", True, [LX, LXF],
         f"16:9 widescreen luminous warm midsummer sunset 3D CG donghua close-up on the high stage edge. Matching his brother's smile with gleaming warm eyes, {D_LX_SUM} lifts his strong drum-calloused fist forward into the golden sunset light.",
         "3D stylized donghua sunset smile of 3D Luo Xiao from <Picture 1>.\n[0s-1.8s] Vibrant peach-gold midsummer sunset light glows richly across Luo Xiao's bright grinning face and buzz-cut silhouette.\n[1.8s-3.7s] He thrusts his fist playfully forward to meet He Zhe's hand."),

    shot("W55", 3.4, "cut", False, [],
         "16:9 widescreen iconic backlit midsummer sunset macro close-up against blazing fiery orange-pink sky: He Zhe's fist wrapped with worn white athletic finger tape and Luo Xiao's sturdy drummer's fist meet dead-center in a crisp solid victorious fist-bump framed by gleaming golden lens flare and drifting confetti!",
         "3D cinema sunset fist-bump climax from <Picture 1>.\n[0s-1.5s] The white-taped guitarist's fist and strong drummer's fist surge cleanly together against blazing golden sunset rim light and collide in a crisp victorious fist-bump.\n[1.5s-3.7s] Shimmering golden confetti strips drift gracefully past their joined fists in warm summer breeze."),

    shot("W56", 3.4, "cut", True, [HZ, LX],
         f"16:9 widescreen sweeping midsummer sunset 3D CG donghua medium wide shot on the soaring outdoor festival stage edge. {D_HZ_SUM} and {D_LX_SUM} lean back joyfully side-by-side gazing up into the endless fiery pink-orange summer sky as lingering golden confetti ribbons sail high overhead.",
         "3D stylized donghua joyful brotherhood finale from <Picture 1>.\n[0s-1.8s] Warm summer breeze lifts their T-shirts and lingering golden confetti ribbons across the glowing pink-orange sky as both youths beam freely together.\n[1.8s-3.7s] Camera begins pulling smoothly back across the grand sunlit arena."),

    shot("W57", 3.6, "cut", False, [],
         "16:9 widescreen breathtaking grand midsummer sunset aerial pull-back wide shot: towering outdoor stage silhouette, boundless blooming yellow wildflower hillside, two joyful youthful silhouettes sitting side-by-side at the golden stage edge, and gleaming golden confetti ribbons sailing high into an endless glowing orange-pink summer sky.",
         "3D cinema grand midsummer finale from <Picture 1>.\n[0s-1.8s] Camera floats majestically back and upward as stray golden confetti ribbons ride the warm evening breeze across a vast glowing tangerine-and-rose midsummer sky.\n[1.8s-3.7s] The tiny triumphant silhouettes on the sunlit stage shine peacefully into boundless radiant summer light."),
]

SCENE_TAGS = [
    [0.0, 4.5, "港风旧唐楼 · 铁皮排练房"],
    [25.0, 29.5, "地下酒吧 · 冷眼与拔线"],
    [94.0, 98.5, "寒冬停电夜 · 星空狂风天台"],
    [148.5, 153.5, "盛夏 · 万人户外音乐节"],
    [168.0, 173.0, "尾声 · 遍野盛开的野花"],
]

dissolves = sum(1 for s in SHOTS[:-1] if s["trans"] == "dissolve")
raw_sum = sum(s["out_dur"] for s in SHOTS)
net_dur = raw_sum - dissolves * 0.45
print(f"Song #6 我信有天: shots={len(SHOTS)} | dissolves={dissolves} | raw={raw_sum:.2f}s | net={net_dur:.2f}s (audio=190.51s) | lyrics={len(lyrics)}")

manifest = {
    "song": "我信有天",
    "prefix": "s6_believe_day_manju",
    "title": "我信有天",
    "artist": "善宇、怪兽",
    "target_dur": 190.51,
    "audio_path": str(SONG / "audio" / "song_master.mp3"),
    "output_mp4": str(WORK / "out" / "我信有天_3D动态AI漫剧完整版_1080p.mp4"),
    "lyrics_json": str(WORK / "verified_full_lyrics.json"),
    "scene_tags": SCENE_TAGS,
    "characters": CHARACTERS,
    "shots": SHOTS,
}
(WORK / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", WORK / "manifest.json")
