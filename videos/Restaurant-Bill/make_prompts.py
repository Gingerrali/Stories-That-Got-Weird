"""Builds the 5-clip free test episode "They Robbed a Restaurant. The Waiter Brought the Bill."

Format follows the master prompt `White man prompt.docx` (Stage 3: every clip has a video prompt and,
right below it, a short starting-frame prompt). Shared blocks are written once and pasted into every
clip, so the characters, voices and colors are described with exactly the same words in every clip.

Run: python3 make_prompts.py  ->  Restaurant-Bill-5-Clip-Prompts.md and .html (.html -> .docx with textutil)
"""
import html
from pathlib import Path

TITLE = "They Robbed a Restaurant. The Waiter Brought the Bill."
N = 5
HERE = Path(__file__).parent
STEM = "Restaurant-Bill-5-Clip-Prompts-v2"  # v2 (22.12.2026): clip 4 rewritten, Mila no longer jumps to the other chair

OPENING = ("Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. "
           "Match its camera angle, composition, character positions, props, facial expressions, colors and lighting "
           "BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.")
FORMAT = ("Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with {shots} connected timed shots, "
          "natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. "
          "No narrator, background music, sound effects, subtitles, speech bubbles, logos, watermarks or unnecessary written labels.")
ASK = "ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!"
CHAR_LOCK = ("MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual "
             "reference. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, "
             "two naturally attached slim white arms ending in simple white mitten hands, and two short white legs with rounded feet. "
             "The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny "
             "dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, hair, ears, costume or "
             "accessory. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make him "
             "colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the "
             "SAME uniformly pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white "
             "distinctive feature. Render environments as richly textured dimensional cinematic 3D.")
HERO = ("HERO_V1 — THE WHITE HERO, the only main protagonist, no marker and no accessory: smooth opaque #FFFFFF body; large almost "
        "circular separate head (about half of total figure height); small tapered torso; exactly two narrow arms with soft rounded "
        "mitten hands attached at the upper torso; two short sturdy rounded legs with small flat feet; two small spaced oval eyes "
        "#222222 and one tiny centered flat horizontal mouth #222222 on the head only (optional mouth interior #252525 during "
        "speech); kind, observant, slightly awkward, the polite and reluctant half of the pair, brave when consequences demand it. "
        "Signature acting: slightly tilts the giant head, pauses before speaking, lifts one small hand, takes short anxious steps. "
        "Hands hold objects with the rounded mitten tip or by closing around the object; never floating or extra hands.")
MILA = ("MILA_G1 — MILA, the hero's partner in every scheme: the SAME pure-white species and proportions as HERO_V1 (enormous round "
        "#FFFFFF head about half of figure height, small narrow torso, two slim attached arms with mitten hands, two short legs with "
        "rounded feet, two tiny oval eyes #222222 and one short flat mouth #222222, mouth interior #252525 only while speaking), "
        "about 5% shorter than the hero; exactly ONE white #FFFFFF marker and nothing else worn or attached: one white bandana "
        "knotted loosely around her neck like an old-west outlaw's scarf (her mouth always stays fully visible). Bold, quick, "
        "theatrical, always sure the plan will work. Signature acting: plants her feet wide, points with one mitten hand, a sly "
        "half-closed-eye look.")
WAITER = ("WAITER_G2 — THE WAITER: the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head, small "
          "narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 and "
          "one short flat mouth #222222, mouth interior #252525 only while speaking), about 10% taller than the hero; exactly ONE "
          "white #FFFFFF marker and nothing else worn or attached: one long white waiter's apron tied at the waist. Unflappable, "
          "impeccably polite, moves smoothly and never hurries. Signature acting: small bows, mitten hands folded in front of the "
          "apron, gestures with an open palm.")

V_HERO = ("HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural General "
          "American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and "
          "grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. Same exact voice, "
          "accent, pitch impression, resonance, articulation and speaking manner in every clip.")
V_MILA = ("MILA_G1 (MILA) — young-adult feminine bright mid-range alto with a light raspy edge, natural General American English, "
          "quick playful rhythm, crisp consonants, confident theatrical delivery that drops lower when she is serious; never shrill, "
          "never cartoonish. Same exact voice, accent, pitch impression and speaking manner in every clip.")
V_WAITER = ("WAITER_G2 (THE WAITER) — mature masculine smooth low baritone, velvety and unhurried, light Italian-American accent, "
            "warm customer-service politeness, even volume, never raises his voice or sounds surprised. Same exact voice, accent, "
            "pitch impression and speaking manner in every clip.")
VOICES = {"HERO_V1": V_HERO, "MILA_G1": V_MILA, "WAITER_G2": V_WAITER}
CHARS = {"HERO_V1": HERO, "MILA_G1": MILA, "WAITER_G2": WAITER}

PALETTE = ("brick walls #8A4B3A, warm pendant-lamp glow #FFB25C, checkered tablecloths red #C62828 and white #F5F5F5, wooden "
           "counter and chairs #6B4226, old brass cash register #B8963E, burgundy menus #7A1F2B, black leather bill folder #1E1E24, "
           "breadsticks #E0B36A, empty brown canvas sack #8B6B4A, pink street neon #FF4FA3, night window #1B2A4A, wet pavement #2A2A30")
COLOR_LOCK = ("MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; "
              "every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). "
              "Scene palette, locked exactly: " + PALETTE + ". Lighting: {light} Keep white balance, exposure, contrast, shadow "
              "density, highlight warmth and saturation identical from the first to the last frame of this clip and consistent with "
              "adjoining clips in the same location. Neutral gray shading and mild reflected warm or neon color on the white bodies "
              "is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or "
              "glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft shadow, never gray "
              "or tinted.")
NO_MORPH = ("NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs "
            "and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, "
            "disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen "
            "characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership "
            "are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. "
            "There are NO weapons of any kind and nothing that looks like one; the robbery is only words, a loud voice and an empty sack.")
SEATS = (" Seats at the window table never change: MILA_G1 sits on the chair with its back to the front window, HERO_V1 sits on "
         "the chair facing the front window, WAITER_G2 stands at the end of the table beside the candle.")
DIALOGUE_HEAD = ("EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes "
                 "when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth "
                 "shapes on anyone):")
CLOSING = ("Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. " + ASK)
FRAME_END = ("make the main character absolutely identical in appearance to the one on the reference picture attached "
             "(you can change position of the body and emotions only)")

RESTAURANT = ("realistic dimensional 3D small cozy Italian restaurant at night: exposed brick walls #8A4B3A, warm pendant lamps "
              "#FFB25C, six small tables with red #C62828 and white #F5F5F5 checkered tablecloths and candles in old wine bottles, "
              "every table empty, a wooden counter #6B4226 at the back with an old brass cash register #B8963E on it, a swinging "
              "kitchen door with a round window behind the counter, a glass front door with a small brass bell above it, a front "
              "window #1B2A4A glowing with pink neon #FF4FA3 from the street sign outside (no legible text).")

CLIPS = [
    dict(
        beat="Петък вечер. Мила и героят нахлуват в празен италиански ресторант с празен чувал: „Това е обир!“ Героят се извинява.",
        cast=["HERO_V1", "MILA_G1"],
        state="THE HOOK. Friday night. HERO_V1 and MILA_G1 are broke, and tonight is their first robbery ever. They burst into a "
              "small, empty Italian restaurant with nothing but an empty canvas sack. State carried in: this is the opening clip; "
              "nothing happened before.",
        setting=RESTAURANT + " Props and states now: the glass front door has just swung open and the brass bell above it is "
                "swinging; MILA_G1 holds the empty brown canvas sack #8B6B4A open with both mitten hands; HERO_V1's hands are empty, "
                "his right mitten hand still on the door handle; the kitchen door at the back is closed; nobody else is in the room.",
        light="warm pendant lamps #FFB25C as key light from above the tables, pink neon #FF4FA3 rim light from the front window, "
              "medium-low exposure, medium contrast, warm-neutral white balance.",
        staging="Medium-wide shot from inside the restaurant at table height, facing the front door. MILA_G1 stands one step inside "
                "the open glass door, feet planted wide, the open sack held up with both mitten hands; HERO_V1 stands half a step "
                "behind her in the door frame, shoulders up, right mitten hand on the door handle. ON SCREEN: MILA_G1 is at "
                "screen-center-left, HERO_V1 at screen-center-right, the swinging brass bell top-center, an empty table with a "
                "candle in the soft-focus foreground at screen-right.",
        shots=[
            "SHOT 1 (0.0-3.5s) — MEDIUM-WIDE, static: MILA_G1 lifts the empty sack high and stamps one short foot; the bell above "
            "the door keeps swinging. HERO_V1 stays in the door frame. Visible: HERO_V1, MILA_G1.",
            "SHOT 2 (3.5-6.5s) — CLOSE-UP on HERO_V1: he lets go of the door handle and lifts one small hand in a tiny apologetic "
            "wave, giant head tilted. Visible: HERO_V1, MILA_G1 (shoulder at the screen-left edge).",
            "SHOT 3 (6.5-10.0s) — REVERSE WIDE from just behind the two of them: the whole empty restaurant, candles flickering, the "
            "brass cash register on the counter at the back. MILA_G1 turns her head sideways toward HERO_V1. The kitchen door at the "
            "back swings slightly open, warm light behind its round window; nobody appears yet. Visible: HERO_V1, MILA_G1 (backs).",
        ],
        lines=[("0.8-3.2", "MILA_G1", "fierce, theatrical", "Nobody move! This is a robbery!"),
               ("4.0-6.0", "HERO_V1", "polite, apologetic", "Sorry. Yes. A robbery."),
               ("7.4-9.2", "MILA_G1", "sideways hiss, annoyed", "Stop saying sorry.")],
        final="Reverse wide: HERO_V1 (left) and MILA_G1 (right) seen from behind just inside the door, the empty candle-lit tables "
              "ahead, the brass cash register on the counter, the kitchen door at the back slightly open with warm light. End on a "
              "readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.",
        next_open="a low medium shot between two candle-lit tables: WAITER_G2 seen from behind, walking calmly away from the "
                  "camera toward the couple with two burgundy menus under his arm, HERO_V1 and MILA_G1 small and frozen by the "
                  "front door in the background.",
        frame=("16:9 cinematic still, a frozen instant before any motion, inside a small cozy Italian restaurant at night: brick "
               "walls #8A4B3A, warm pendant lamps #FFB25C, empty tables with red and white checkered tablecloths and candles, a "
               "brass cash register on a wooden counter at the back. At the open glass front door, a brass bell swinging above: "
               "center-left MILA_G1, a pure-white #FFFFFF soft-3D figure with ONE white outlaw bandana knotted around her neck, feet "
               "wide, holding up an empty brown canvas sack #8B6B4A; center-right HERO_V1, giant round white #FFFFFF head, tiny "
               "#222222 eyes and flat mouth, no accessory, nervous, hand on the door handle. Pink neon #FF4FA3 glow behind them. "
               "No weapons, no text, logos or watermarks. " + FRAME_END),
    ),
    dict(
        beat="От кухнята излиза сервитьорът, напълно спокоен, с две менюта: „Маса за двама?“ Обирът не го впечатлява.",
        cast=["HERO_V1", "MILA_G1", "WAITER_G2"],
        state="From the kitchen comes WAITER_G2, completely calm, as if two ordinary customers had walked in. State carried in: "
              "MILA_G1 shouted that this is a robbery; HERO_V1 apologized; the restaurant is empty; they still stand just inside "
              "the front door with the empty sack.",
        setting=RESTAURANT + " Props and states now: WAITER_G2 carries two closed burgundy menus #7A1F2B under his left arm; MILA_G1 "
                "holds the empty sack in her right mitten hand; HERO_V1's hands are empty; the front door is closed behind them.",
        light="warm pendant lamps #FFB25C, candlelight flicker on the tables, pink neon #FF4FA3 rim light from the front window "
              "behind the couple, medium-low exposure, medium contrast, warm-neutral white balance.",
        staging="Low medium shot at table height between two candle-lit tables, looking from the back of the restaurant toward the "
                "front door. WAITER_G2 walks away from the camera down the aisle between the tables toward the couple, menus "
                "under his left arm; in the background HERO_V1 and MILA_G1 stand frozen just inside the closed front door. "
                "ON SCREEN: WAITER_G2 is in the foreground at screen-center-left, his back to the camera, moving toward the "
                "couple; MILA_G1 is in the background at screen-left of the door, HERO_V1 at screen-right of the door.",
        shots=[
            "SHOT 1 (0.0-3.5s) — LOW MEDIUM tracking behind WAITER_G2: he walks smoothly down the aisle to the couple, stops one "
            "step in front of them and gives a small bow. The couple stays planted at the door. Visible: WAITER_G2, HERO_V1, MILA_G1.",
            "SHOT 2 (3.5-7.0s) — OVER-THE-SHOULDER from behind WAITER_G2 onto MILA_G1: she shakes the empty sack at him; HERO_V1 "
            "beside her lifts one small hand halfway. Visible: MILA_G1, HERO_V1, WAITER_G2 (shoulder and apron edge).",
            "SHOT 3 (7.0-10.0s) — CLOSE-UP on WAITER_G2: perfectly calm, he opens his right mitten palm toward a small table by "
            "the front window. Visible: WAITER_G2, HERO_V1 and MILA_G1 soft-focus at the screen-left edge.",
        ],
        lines=[("0.8-3.0", "WAITER_G2", "warm, unhurried", "Good evening. Table for two?"),
               ("3.9-6.3", "MILA_G1", "outraged", "Did you hear the word robbery?"),
               ("7.2-9.6", "WAITER_G2", "polite, unbothered", "Every Friday, miss. This way.")],
        final="Close-up: WAITER_G2 at screen-center-right with his open palm pointing toward the window table, menus under his arm; "
              "HERO_V1 and MILA_G1 soft-focus at the screen-left edge, looking at each other. End on a readable composition held "
              "for about half a second; no dissolve, obscuring flash or motion-blurred last frame.",
        next_open="a medium three-shot from the side of the small window table: MILA_G1 and HERO_V1 seated with open menus, "
                  "HERO_V1 holding a breadstick, WAITER_G2 standing at the end of the table holding a glass water carafe.",
        frame=("16:9 cinematic still, a frozen instant before any motion, inside a small candle-lit Italian restaurant at night "
               "(brick walls #8A4B3A, red and white checkered tablecloths, warm lamps #FFB25C). Low shot between two tables: in the "
               "foreground WAITER_G2, a pure-white #FFFFFF soft-3D figure with ONE long white waiter's apron, walks away from the "
               "camera with two burgundy #7A1F2B menus under his arm. In the background by the glass front door stand MILA_G1 (ONE "
               "white bandana around her neck, holding an empty brown sack) and HERO_V1 (giant round white head, tiny #222222 eyes, "
               "no accessory), both frozen. Pink neon #FF4FA3 behind them. No weapons, no text or watermarks. " + FRAME_END),
    ),
    dict(
        beat="Някак вече седят на маса до прозореца с менюта; героят яде гриси. „Само касата!“ – „Касата не е в менюто.“",
        cast=["HERO_V1", "MILA_G1", "WAITER_G2"],
        state="Somehow they are now seated at the small table by the front window, menus open; WAITER_G2 is pouring water and "
              "HERO_V1 is already eating a breadstick from the basket. State carried in: WAITER_G2 greeted them like customers and "
              "led them to the window table; MILA_G1 still has the empty sack.",
        setting=RESTAURANT + " At the small table by the front window: a candle in a wine bottle, a basket of breadsticks #E0B36A, "
                "two water glasses, two open burgundy menus #7A1F2B. Props and states now: WAITER_G2 holds a glass water carafe in "
                "his right mitten hand; HERO_V1 holds a breadstick in his right mitten hand; the empty sack lies folded on MILA_G1's "
                "lap; the brass cash register sits on the counter at the back of the room.",
        light="warm pendant lamp #FFB25C above the table, candle glow on the faces from below, pink neon #FF4FA3 from the front "
              "window behind MILA_G1, medium-low exposure, medium contrast, warm-neutral white balance.",
        staging="Medium three-shot from the side of the window table, camera at seated eye level. MILA_G1 sits on the chair with its "
                "back to the front window; HERO_V1 sits opposite her on the chair facing the front window; WAITER_G2 stands at the "
                "end of the table beside the candle, pouring water into MILA_G1's glass. ON SCREEN: MILA_G1 is on the left of the "
                "screen with the pink-lit window behind her, HERO_V1 on the right of the screen, WAITER_G2 standing at "
                "screen-center in the background; the cash register is visible far behind HERO_V1." + SEATS,
        shots=[
            "SHOT 1 (0.0-3.5s) — MEDIUM THREE-SHOT, static: WAITER_G2 finishes pouring MILA_G1's water and moves the carafe to "
            "HERO_V1's glass; HERO_V1 nibbles the breadstick and leans a little across the table toward MILA_G1. Visible: HERO_V1, "
            "MILA_G1, WAITER_G2.",
            "SHOT 2 (3.5-6.5s) — CLOSE-UP on MILA_G1: she leans toward WAITER_G2 and points with one mitten hand across the room at "
            "the brass cash register on the counter. Visible: MILA_G1, WAITER_G2 (apron edge).",
            "SHOT 3 (6.5-10.0s) — MEDIUM on WAITER_G2 beside the candle: he sets the carafe down on the table, folds both mitten "
            "hands in front of his apron and gives a small polite nod. HERO_V1 stays seated, frozen mid-bite. Visible: WAITER_G2, "
            "HERO_V1.",
        ],
        lines=[("0.8-3.0", "HERO_V1", "whispering across the table, unsure", "Why are we sitting down?"),
               ("3.8-6.0", "MILA_G1", "low hiss, insistent", "Just the cash register."),
               ("7.0-9.6", "WAITER_G2", "polite, smooth", "The register isn't on the menu. Breadsticks are.")],
        final="Medium: WAITER_G2 standing at the end of the table beside the candle, hands folded on his apron; HERO_V1 seated on the "
              "chair facing the window, frozen with the breadstick at his mouth; the carafe on the table. End on a readable "
              "composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.",
        next_open="an extreme top-down close-up of the checkered tablecloth: a mitten hand placing a black leather bill folder "
                  "between two water glasses and the breadstick basket.",
        frame=("16:9 cinematic still, a frozen instant before any motion, at a small candle-lit window table in a cozy Italian "
               "restaurant at night, red and white checkered tablecloth, breadstick basket, two water glasses, open burgundy menus. "
               "Left: MILA_G1, pure-white #FFFFFF soft-3D figure with ONE white bandana around her neck, seated with her back to a "
               "pink-neon #FF4FA3 window. Right: HERO_V1, giant round white #FFFFFF head, tiny #222222 eyes and flat mouth, no "
               "accessory, seated facing her, holding a breadstick. Center background: WAITER_G2 with ONE long white apron, pouring "
               "water from a glass carafe. Brass cash register far behind. No weapons, no text or watermarks. " + FRAME_END),
    ),
    dict(
        beat="Сервитьорът носи сметката, преди да са откраднали каквото и да е: 48,50 $. „Обирът е обслужване на маса.“",
        cast=["HERO_V1", "MILA_G1", "WAITER_G2"],
        state="WAITER_G2 brings the bill before they have stolen anything at all. State carried in: they are seated at the window "
              "table; HERO_V1 ate breadsticks; MILA_G1 demanded the cash register; WAITER_G2 politely refused.",
        setting=RESTAURANT + " At the window table: checkered tablecloth, candle, breadstick basket (half empty), two water glasses, "
                "two closed burgundy menus. Props and states now: WAITER_G2 holds a closed black leather bill folder #1E1E24 in his "
                "right mitten hand; inside it is a small white paper slip showing only the large handwritten number $48.50 and no "
                "other legible text; HERO_V1's and MILA_G1's mitten hands rest on the table edge.",
        light="warm pendant lamp #FFB25C directly above the table, candle glow, pink neon #FF4FA3 from the window, medium-low "
              "exposure, medium contrast, warm-neutral white balance.",
        staging="Medium-close three-shot from the SAME side of the window table as clip 3, a little lower and closer than clip 3. "
                "MILA_G1 sits on the chair with its back to the front window, her body turned toward HERO_V1; HERO_V1 sits "
                "opposite her on the chair facing the front window; WAITER_G2 stands at the far end of the table between them, "
                "beside the candle, holding the closed black bill folder over the table. ON SCREEN: MILA_G1 is on the left of the "
                "screen with the pink-neon window behind her, HERO_V1 on the right of the screen, WAITER_G2 at screen-center in the "
                "background. CAMERA AXIS LOCK: every shot of this clip is filmed from this same side of the table; no top-down "
                "shot, no reverse angle, no over-the-shoulder shot from behind any character; MILA_G1 stays on the left of the "
                "screen with the window behind her and HERO_V1 stays on the right of the screen in every shot; nobody changes "
                "chairs." + SEATS,
        shots=[
            "SHOT 1 (0.0-3.0s) — MEDIUM-CLOSE THREE-SHOT, static: WAITER_G2 lowers the closed black bill folder and places it on "
            "the tablecloth right in front of MILA_G1, then straightens up. Visible: HERO_V1, MILA_G1, WAITER_G2.",
            "SHOT 2 (3.0-6.5s) — slow push-in to a CLOSE TWO-SHOT from the same side: MILA_G1 (left of screen) opens the folder "
            "with both mitten hands, stares at the slip showing $48.50, then looks up toward the waiter; HERO_V1 (right of screen) "
            "leans in across the table to see. Visible: MILA_G1, HERO_V1.",
            "SHOT 3 (6.5-10.0s) — MEDIUM on WAITER_G2 from the same side: he stands at the far end of the table between them, "
            "mitten hands folded in front of his apron, perfectly calm, a tiny bow; MILA_G1's shoulder and the open folder at the "
            "left edge of the screen, HERO_V1's shoulder at the right edge. Visible: WAITER_G2, MILA_G1, HERO_V1.",
        ],
        lines=[("1.0-2.6", "WAITER_G2", "courteous, warm", "Your bill."),
               ("3.6-6.2", "MILA_G1", "shocked, louder", "Forty-eight fifty? We didn't take anything!"),
               ("7.0-9.4", "WAITER_G2", "calm, matter-of-fact", "Robbery is table service, miss.")],
        final="Medium: WAITER_G2 at the far end of the table between them, hands folded on his apron, calm; MILA_G1's shoulder and "
              "the open black bill folder at the left edge of the screen, HERO_V1's shoulder at the right edge. End on a readable "
              "composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.",
        next_open="a medium two-shot from the street at night: HERO_V1 and MILA_G1 standing on the wet sidewalk in front of the "
                  "restaurant under its pink neon sign, HERO_V1 looking at three coins in his open mitten hand.",
        frame=("16:9 cinematic still, a frozen instant before any motion, at the same small candle-lit window table as in the "
               "reference picture, seen from the same side of the table, a little lower and closer: red #C62828 and white "
               "checkered tablecloth, half-empty breadstick basket #E0B36A, two water glasses, a candle. Left: MILA_G1, pure-white "
               "#FFFFFF soft-3D figure with ONE white bandana around her neck, seated with her back to the pink-neon #FF4FA3 window. "
               "Right: HERO_V1, giant round white #FFFFFF head, tiny #222222 eyes and flat mouth, no accessory, seated facing her. "
               "Center background: WAITER_G2 with ONE long white apron, standing at the far end of the table, holding a closed "
               "black leather bill folder #1E1E24 over the table toward MILA_G1. Same room, lamps and colors as the reference "
               "picture. No weapons, no text or watermarks. " + FRAME_END),
    ),
    dict(
        beat="Отвън, на тротоара: ограбили са ресторант и са загубили 50 долара. Мила е оставила и 20 бакшиш. „Обслужването беше страхотно.“",
        cast=["HERO_V1", "MILA_G1"],
        state="They paid. Now they stand outside on the sidewalk, poorer than when they walked in. State carried in: the bill was "
              "$48.50 for two waters, breadsticks and \"table service\"; MILA_G1 paid with their last cash; the sack is still empty.",
        setting="realistic dimensional 3D sidewalk in front of the small Italian restaurant at night: the restaurant's warm-lit front "
                "window #FFB25C with empty candle-lit tables inside and no figures visible, a pink neon sign #FF4FA3 above the "
                "glass door with no legible text, wet pavement #2A2A30 reflecting the neon, a street lamp, blurred parked cars. "
                "Props and states now: HERO_V1 holds three small coins in his open right mitten palm; MILA_G1 holds the folded empty "
                "brown canvas sack #8B6B4A under her left arm.",
        light="pink neon #FF4FA3 from the sign above, warm window glow #FFB25C from behind them, cool night ambience, wet reflections, "
              "low exposure, medium-high contrast, neutral white balance.",
        staging="Medium two-shot from the street at eye level facing the restaurant front: HERO_V1 and MILA_G1 stand side by side on "
                "the sidewalk in front of the restaurant window, both feet planted. HERO_V1 looks down at the three coins in his "
                "open palm; MILA_G1 looks back over her shoulder at the window. ON SCREEN: HERO_V1 is on the left of the screen, "
                "MILA_G1 on the right of the screen, the glass door and the pink neon sign top-center between them.",
        shots=[
            "SHOT 1 (0.0-3.5s) — MEDIUM TWO-SHOT, static: HERO_V1 stares at the three coins in his palm, his giant head slowly "
            "tilting. MILA_G1 stays still. Visible: HERO_V1, MILA_G1.",
            "SHOT 2 (3.5-7.0s) — CLOSE-UP on MILA_G1: she glances back at the restaurant window, gives a small shrug and tucks the "
            "sack tighter under her arm. Visible: MILA_G1, HERO_V1 (shoulder at the screen-left edge).",
            "SHOT 3 (7.0-10.0s) — MEDIUM TWO-SHOT: MILA_G1 starts walking away along the sidewalk toward screen-right; HERO_V1 "
            "follows a step behind with short anxious steps, coins still in his palm. Visible: HERO_V1, MILA_G1.",
        ],
        lines=[("0.6-3.2", "HERO_V1", "flat, stunned", "We robbed a restaurant and lost fifty dollars."),
               ("3.8-5.6", "MILA_G1", "casual", "I tipped him twenty, too."),
               ("6.0-6.9", "HERO_V1", "high, disbelieving", "Why?!"),
               ("7.6-9.4", "MILA_G1", "sincere, walking away", "The service was amazing.")],
        final="Medium two-shot: MILA_G1 walking away toward screen-right along the wet sidewalk, HERO_V1 one step behind her with "
              "the coins in his palm, the pink neon sign above the restaurant door behind them. End on a readable composition held "
              "for about half a second; no dissolve, obscuring flash or motion-blurred last frame.",
        next_open="(end of the free test episode; in a full episode the next clip would open on the two of them waiting at a bus "
                  "stop in the rain, planning the next scheme.)",
        frame=("16:9 cinematic still, a frozen instant before any motion, on a wet city sidewalk at night in front of a small "
               "Italian restaurant: warm-lit window #FFB25C with empty candle-lit tables, a pink neon sign #FF4FA3 above the glass "
               "door, wet pavement #2A2A30 reflecting the neon. Left: HERO_V1, pure-white #FFFFFF soft-3D figure, giant round head, "
               "tiny #222222 eyes and flat mouth, no accessory, looking down at three coins in his open mitten palm. Right: MILA_G1, "
               "same white species with ONE white bandana around her neck, an empty brown sack #8B6B4A under her arm, glancing back "
               "at the restaurant. No weapons, no text or watermarks. " + FRAME_END),
    ),
]


def video_prompt(i, c):
    n = i + 1
    speakers = list(dict.fromkeys(w for _, w, _, _ in c["lines"]))
    nxt = (f"NEXT CLIP (Clip {n + 1}) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of "
           f"this clip's last image): {c['next_open']}" if n < N else "NEXT CLIP: " + c["next_open"])
    return [
        OPENING,
        FORMAT.format(shots=len(c["shots"])),
        ASK,
        f"STORY POSITION: Clip {n} of {N}, timeline 00:{i * 10:02d}-00:{n * 10:02d} of the {N * 10}-second story \"{TITLE}\". "
        f"Story so far: {c['state']}",
        CHAR_LOCK,
        *[CHARS[k] for k in c["cast"]],
        f"PRESENCE: in the starting still — {', '.join(c['cast'])}. Nobody else enters or leaves. No other character is "
        "visible; no unannounced extra and no second main hero.",
        "VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): "
        + " ".join(VOICES[k] for k in speakers),
        "SETTING / PROPS / CURRENT STATES: " + c["setting"],
        COLOR_LOCK.format(light=c["light"]),
        "SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: " + c["staging"],
        NO_MORPH,
        "TIMED SHOTS (exactly 10.0 seconds in total): " + " ".join(c["shots"]),
        DIALOGUE_HEAD + " " + " ".join(f'{t}s | {w} (voice {w}) | {tone} | "{line}"' for t, w, tone, line in c["lines"]),
        "FINAL FRAME OF THIS CLIP: " + c["final"],
        nxt,
        CLOSING,
    ]


CAST_ROWS = [("HERO_V1", "героят (IMG_1611), учтивата и неохотна половина на двойката", "без белег", "1–5"),
             ("MILA_G1", "Мила, партньорката му във всяка схема", "бяла бандана, вързана на врата", "1–5"),
             ("WAITER_G2", "сервитьорът, когото нищо не впечатлява", "дълга бяла престилка", "2–4")]
INTRO = ("Безплатен тест: 5 клипа по 10 сек (50 сек), 16:9, по master prompt-а `White man prompt.docx`. На 360p всеки клип "
         "струва 10 кредита, а петте заедно 50, точно колкото безплатните кредити на ден във Flow. Без оръжия: обирът е само "
         "думи, висок глас и празен чувал. v2: клип 4 е пренаписан. В първата версия кадърът отгоре и кадърът през "
         "рамото на Мила я „местеха“ на другия стол; сега камерата остава от същата страна на масата като в клип 3.")

md = [f"# {TITLE}", "", INTRO, "", "## Героите", "",
      "| ID | Кой е | Единствен бял белег | Клипове |", "| --- | --- | --- | --- |"]
md += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in CAST_ROWS]
md += ["", "## Сюжетът по клипове", "", "| Клип | Време | Какво става |", "| --- | --- | --- |"]
md += [f"| {i + 1} | 00:{i * 10:02d}–00:{(i + 1) * 10:02d} | {c['beat']} |" for i, c in enumerate(CLIPS)]
md += ["", "## Промптовете", ""]
for i, c in enumerate(CLIPS):
    md += [f"### CLIP {i + 1} — VIDEO PROMPT", "", "```", "\n\n".join(video_prompt(i, c)), "```", "",
           f"### CLIP {i + 1} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)", "", "```", c["frame"], "```", ""]
(HERE / f"{STEM}.md").write_text("\n".join(md), encoding="utf-8")

h = [f"<html><head><meta charset='utf-8'><title>{html.escape(TITLE)}</title></head><body style='font-family:Calibri'>",
     f"<h1>{html.escape(TITLE)}</h1>", f"<p>{html.escape(INTRO)}</p>",
     "<h2>Героите</h2><table border='1' cellpadding='4'><tr><th>ID</th><th>Кой е</th><th>Единствен бял белег</th><th>Клипове</th></tr>"]
h += [f"<tr><td>{a}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td><td>{d}</td></tr>" for a, b, c, d in CAST_ROWS]
h.append("</table><h2>Сюжетът по клипове</h2><table border='1' cellpadding='4'><tr><th>Клип</th><th>Време</th><th>Какво става</th></tr>")
h += [f"<tr><td>{i + 1}</td><td>00:{i * 10:02d}–00:{(i + 1) * 10:02d}</td><td>{html.escape(c['beat'])}</td></tr>"
      for i, c in enumerate(CLIPS)]
h.append("</table>")
for i, c in enumerate(CLIPS):
    h.append(f"<h2>CLIP {i + 1} — VIDEO PROMPT</h2>")
    h += [f"<p>{html.escape(p)}</p>" for p in video_prompt(i, c)]
    h.append(f"<h3>CLIP {i + 1} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)</h3><p>{html.escape(c['frame'])}</p>")
h.append("</body></html>")
(HERE / f"{STEM}.html").write_text("\n".join(h), encoding="utf-8")
print("written", STEM)
