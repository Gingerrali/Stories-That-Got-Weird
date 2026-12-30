"""Builds the production document of "World War 3 Could Start Any Minute" (55 clips, 9:10).

Format follows the master prompt `White man prompt.docx` (Stage 3: every clip has a video prompt and, right
below it, a short starting-frame prompt). Shared blocks are written once and pasted into every clip, so the
characters, voices and colors are described with exactly the same words in every clip.

The video is made in Google Flow, 5 clips (50 free credits) a day. Every day the next 5 clips are added to CLIPS
and the PROGRESS table is updated; earlier approved clips are never changed (master prompt, rule H).

Run: python3 make_prompts.py  ->  WW3-Any-Minute-Production.md and .html (.html -> .docx with textutil)
"""
import html
from pathlib import Path

TITLE = "World War 3 Could Start Any Minute"
N = 55
HERE = Path(__file__).parent
STEM = "WW3-Any-Minute-Production"


def ts(sec):
    return f"{sec // 60:02d}:{sec % 60:02d}"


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

SPECIES = ("the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small "
           "narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 "
           "and one short flat mouth #222222, mouth interior #252525 only while speaking)")


def guest(gid, role, size, marker, persona):
    return (f"{gid} — {role}: {SPECIES}, {size}; exactly ONE white #FFFFFF marker and nothing else worn or attached: {marker}. "
            f"{persona}")


HERO = ("HERO_V1 — THE WHITE HERO, the only main protagonist, no marker and no accessory: smooth opaque #FFFFFF body; large almost "
        "circular separate head (about half of total figure height); small tapered torso; exactly two narrow arms with soft rounded "
        "mitten hands attached at the upper torso; two short sturdy rounded legs with small flat feet; two small spaced oval eyes "
        "#222222 and one tiny centered flat horizontal mouth #222222 on the head only (optional mouth interior #252525 during "
        "speech); kind, observant, slightly awkward, takes the daily news completely literally and answers everything with dry, "
        "deadpan sarcasm, brave when consequences demand it. Signature acting: slightly tilts the giant head, pauses before "
        "speaking, lifts one small hand, takes short anxious steps. Hands hold objects with the rounded mitten tip or by closing "
        "around the object; never floating or extra hands. He has no permanent accessory. STORY-PROP EXCEPTION approved by "
        "the user: later in the story he puts on things he bought or was given (an olive-green military helmet, a gas mask, a "
        "black police ankle monitor); each is a removable story prop, worn ONLY in the clips whose prompt says so, sits on top of "
        "his unchanged white body, never changes his head or body shape, and is never added in any other clip.")
CHARS = {
    "HERO_V1": HERO,
    "ANCHOR_G1": guest("ANCHOR_G1", "THE TV NEWS ANCHOR (seen only on TV screens and in the studio)", "same height as the hero",
                       "one small white clip-on lapel microphone on the upper left of the torso",
                       "Grave, dramatic, loves the word 'breaking'. Signature acting: sits perfectly upright behind a news desk, "
                       "leans toward the camera on important words, both mitten hands flat on the desk."),
    "BOSS_G2": guest("BOSS_G2", "THE BOSS", "about 5% taller than the hero", "one plain white necktie hanging from the neck",
                     "Relentlessly upbeat corporate optimist who hears nothing but numbers. Signature acting: big open-palm "
                     "presentation gestures, a frozen smile, blinks twice when confused."),
    "CASHIER_G3": guest("CASHIER_G3", "THE SUPERMARKET CASHIER", "about 5% shorter than the hero",
                        "one plain white apron tied at the waist",
                        "Bored, deadpan, has seen everything. Signature acting: half-closed eyes, slow scanning movements, "
                        "never surprised."),
    "SELLER_G4": guest("SELLER_G4", "THE WEAPONS-SHOP SELLER", "about 10% taller and slightly wider than the hero",
                       "one white sculpted handlebar mustache above the mouth (the mouth always stays fully visible)",
                       "Friendly, slow, proud salesman who treats the apocalypse like a sports season. Signature acting: leans on "
                       "the counter with both mitten hands, nods slowly."),
    "TRAINER_G5": guest("TRAINER_G5", "THE FITNESS INFLUENCER", "about 5% taller than the hero",
                        "one white sweatband around the head above the eyes",
                        "Loud, cheerful, films everything for content. Signature acting: holds his phone up in his right mitten "
                        "hand, bounces on his short legs, double thumbs-up gestures with mitten hands."),
    "GRANDPA_G6": guest("GRANDPA_G6", "THE NEIGHBOR FROM ACROSS THE HALL, WHO ONCE LIVED THROUGH A REAL WAR", "about 10% shorter than "
                        "the hero, slightly stooped, with exactly the same smooth simple toy-like face as every other character, shown as "
                        "a senior only by posture, slow movement and voice",
                        "one large round white medal on a short wide white ribbon on the upper left of the torso",
                        "Quiet, kind, dry humor, has seen what the news only talks about. Signature acting: slow careful steps, "
                        "one mitten hand often resting on the door frame or a surface."),
    "DETECTIVE_G7": guest("DETECTIVE_G7", "THE DETECTIVE", "about 10% taller than the hero",
                          "one white fedora hat on the head",
                          "Completely serious, tired, never jokes and never laughs; the comedy comes only from the hero. "
                          "Signature acting: very still, slow deliberate hand movements, leans forward when pressing."),
    "BUNKERBRO_G8": guest("BUNKERBRO_G8", "THE SURVIVAL-COURSE INFLUENCER", "same height as the hero",
                          "one big white tactical backpack on the back with side pouches and one rolled white mat on top, its two white "
                          "shoulder straps and one chest strap with a buckle visible from the front",
                          "Smooth, intense salesman of fear. Signature acting: points straight at the camera, slow confident "
                          "nods."),
    "PRODUCER_G9": guest("PRODUCER_G9", "THE TV PRODUCER", "about 5% shorter than the hero",
                         "one white sculpted headset (a thin band over the head, one ear cup and a short mic boom)",
                         "Fast, cheerful, ruthless; thinks only in ratings. Signature acting: walks fast, talks while moving, "
                         "snaps the mitten fingers-tip toward people."),
    "OFFICER_G10": guest("OFFICER_G10", "THE POLICE OFFICER WITH THE CAP", "about 5% taller than the hero",
                         "one plain white police peaked cap on the head (wide flat round top, straight band, short stiff visor), with no badge, no emblem and no letters",
                         "The body is bare and smooth like every other character: no uniform, no shirt, no belt. Calm, firm, by the book, completely serious. Signature acting: stands straight, short precise movements."),
}

VOICES = {
    "HERO_V1": ("HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural "
                "General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under "
                "stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. "
                "Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip."),
    "ANCHOR_G1": ("ANCHOR_G1 (voice ANCHOR_V1) — mature masculine polished broadcast tenor-baritone, bright resonant studio timbre, "
                  "crisp General American English, urgent dramatic emphasis that rises on key words, steady news-reading pace. "
                  "One-off episode role voice; identical in every clip."),
    "BOSS_G2": ("BOSS_G2 (voice BOSS_V1) — middle-aged masculine mid-range, slightly nasal, upbeat corporate cadence, General "
                "American English, quick buzzword rhythm with a forced cheerful lift at the end of every phrase. One-off episode "
                "role voice; identical in every clip."),
    "CASHIER_G3": ("CASHIER_G3 (voice CASHIER_V1) — young-adult feminine mid-range, flat bored deadpan with light vocal fry, General "
                   "American English, slow even pace, no emotion at all. One-off episode role voice; identical in every clip."),
    "SELLER_G4": ("SELLER_G4 (voice SELLER_V1) — older masculine deep warm bass-baritone, gentle Southern US drawl, slow friendly "
                  "salesman pace, chuckling warmth. One-off episode role voice; identical in every clip."),
    "TRAINER_G5": ("TRAINER_G5 (voice TRAINER_V1) — young-adult masculine bright high-energy tenor, slightly raspy, General American "
                   "English, fast loud hype cadence. One-off episode role voice; identical in every clip."),
    "GRANDPA_G6": ("GRANDPA_G6 (voice GRANDPA_V1) — mature masculine soft low register, gentle rasp, General American English, slow "
                   "warm pace with long thoughtful pauses. One-off episode role voice; identical in every clip."),
    "DETECTIVE_G7": ("DETECTIVE_G7 (voice DETECTIVE_V1) — mature masculine low gravelly baritone, dry and tired, General American "
                     "English, slow flat deliberate delivery, never jokes. One-off episode role voice; identical in every clip."),
    "BUNKERBRO_G8": ("BUNKERBRO_G8 (voice BUNKERBRO_V1) — adult masculine smooth mid-range podcast voice, intense half-whisper, "
                     "General American English, confident slow sales rhythm. One-off episode role voice; identical in every clip."),
    "PRODUCER_G9": ("PRODUCER_G9 (voice PRODUCER_V1) — adult feminine bright mid-high register, fast clipped delivery, General "
                    "American English, cheerful and ruthless. One-off episode role voice; identical in every clip."),
    "OFFICER_G10": ("OFFICER_G10 (voice OFFICER_V1) — adult feminine firm low-mid register, General American English, short calm "
                    "commands. One-off episode role voice; identical in every clip."),
}

COLOR_LOCK = ("MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; "
              "every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). "
              "Scene palette, locked exactly: {palette}. Lighting: {light} Keep white balance, exposure, contrast, shadow "
              "density, highlight warmth and saturation identical from the first to the last frame of this clip and consistent with "
              "adjoining clips in the same location. Neutral gray shading and mild reflected scene color on the white bodies "
              "is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or "
              "glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft shadow, never gray "
              "or tinted.")
NO_MORPH = ("NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs "
            "and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, "
            "disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen "
            "characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership "
            "are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. "
            "Nobody is ever hurt and no weapon is ever aimed at anyone; any weapon appears only as a boxed product, a photo or a "
            "target-practice object.")
DIALOGUE_HEAD = ("EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes "
                 "when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth "
                 "shapes on anyone):")
CLOSING = ("Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. " + ASK)
HERO_SHORT_HELMET = ("HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two "
                     "mitten hands, short legs, tiny #222222 oval eyes and flat #222222 mouth), his only accessory an olive-green "
                     "military helmet #556B2F sitting slightly too small and tilted on top of his head")
FRAME_END = ("make the main character absolutely identical in appearance to the one on the reference picture attached "
             "(you can change position of the body and emotions only)")
HERO_SHORT = ("HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two mitten "
              "hands, short legs, tiny #222222 oval eyes and flat #222222 mouth, no accessory)")

# ---------------------------------------------------------------- locations
INTERROGATION = dict(
    desc=("realistic dimensional 3D police interrogation room at night: gray-green concrete walls #5E6B63, a brushed-steel table "
          "#8C9196 in the middle of the room, one cold-white hanging lamp #DDE6EA directly above the table, a large dark one-way "
          "mirror #1C2226 on one wall, a closed gray steel door #4A4F55, two plain metal chairs. Seats never change: HERO_V1 sits "
          "on the chair facing the one-way mirror; DETECTIVE_G7 sits on the chair with his back to the one-way mirror."),
    palette=("concrete walls #5E6B63, steel table #8C9196, lamp light #DDE6EA, one-way mirror #1C2226, steel door #4A4F55, "
             "bean-can labels orange #E07A2F, crossbow box black #2B2B2B, drone gray #9AA0A6, water-supply map blue #2F6DB5, "
             "paper cup #F1EFEA"),
)
KITCHEN = dict(
    desc=("realistic dimensional 3D small, cozy city-apartment kitchen on a sunny morning: pale butter-yellow walls #F2E3B3, mint "
          "cabinets #9CCFB8, a small wooden table #A0703F with two chairs, a window with soft morning sun #FFE7A8 and a potted "
          "basil plant, a round white wall clock with black hands above the window, a small black TV #1A1A1A standing on the "
          "counter by the left wall. HERO_V1's place never changes: he sits on the chair at the table facing the TV."),
    palette=("walls #F2E3B3, cabinets #9CCFB8, table #A0703F, morning sun #FFE7A8, TV frame #1A1A1A, news graphics red #C8102E and "
             "navy #14213D, cereal bowl blue #3D6FB6, milk #F7F7F2, phone #1E1E24, notification red #E53935, paper napkin "
             "#FAF8F2, blue pen #2457A6"),
)
MEETING = dict(
    desc=("realistic dimensional 3D modern glass-walled office meeting room in daylight: glass walls #BFD4E0, gray carpet #6E7378, "
          "a long white meeting table #EDEDED with eight black office chairs #2B2B2B, all empty except HERO_V1's, a projector "
          "screen at the far end of the table showing a rising blue bar chart #2F80ED with an orange arrow #F2994A and no legible "
          "text, a city skyline through the window."),
    palette=("glass #BFD4E0, carpet #6E7378, table #EDEDED, chairs #2B2B2B, chart blue #2F80ED, arrow orange #F2994A, daylight "
             "#F5F8FA, skyline gray-blue #8FA3B5"),
)
BOSS_OFFICE = dict(
    desc=("realistic dimensional 3D small corner manager's office in daylight: white walls #F4F4F2, a walnut desk #6B4F3A, a black "
          "office chair behind it, a tall potted fiddle-leaf plant #4A7C3A in the corner, a window with a city skyline. BOSS_G2 "
          "sits in his chair behind the desk; HERO_V1 stands at the front edge of the desk."),
    palette=("walls #F4F4F2, desk #6B4F3A, plant #4A7C3A, chair #2B2B2B, lanyard blue #2F80ED, badge card white #FAFAFA with blue "
             "stripe #2F80ED, tablet #1E1E24, survey stars yellow #F2C94C, daylight #F5F8FA"),
)

CLIPS = [
    dict(  # ------------------------------------------------------------ 1
        beat="Разпит, нощ. Детективът нарежда снимки: боб, арбалет, дрон, картата на водопровода. „I was preparing.“ — „For what?“ — „The news.“",
        cast=["HERO_V1", "DETECTIVE_G7"],
        loc=INTERROGATION,
        state=("THE HOOK. Present day, night: HERO_V1 has been arrested and sits in a police interrogation room. DETECTIVE_G7 "
               "lays out photos of everything the hero bought. This is the end of the story's first act shown first; the next clip "
               "jumps back three weeks. State carried in: this is the opening clip; nothing happened before."),
        props=("DETECTIVE_G7 holds a small stack of four glossy photos in his left mitten hand; his right mitten hand rests flat on "
               "the table. The photos show, in order: a shopping cart heaped with orange-labeled bean cans #E07A2F; a black boxed "
               "crossbow #2B2B2B lying in its packaging; a small gray drone #9AA0A6; a blue city water-supply map #2F6DB5 (lines and "
               "pipes only, no legible text). A paper cup of water #F1EFEA stands in front of HERO_V1, both his mitten hands around it."),
        light=("one cold-white hanging lamp #DDE6EA directly above the table as hard top key light, dark falloff toward the walls, "
               "faint reflections in the one-way mirror, low exposure, high contrast, cool-neutral white balance."),
        staging=("Medium two-shot from the side of the table, camera at seated eye level, perpendicular to the table. DETECTIVE_G7 "
                 "sits on the chair with his back to the one-way mirror, the photo stack in his left mitten hand, his right mitten "
                 "hand flat on the steel table, leaning slightly forward; HERO_V1 sits opposite him on the chair facing the one-way "
                 "mirror, both mitten hands around the paper cup, back straight, calm. ON SCREEN: DETECTIVE_G7 on the left of the "
                 "screen with the dark mirror behind him, HERO_V1 on the right of the screen, the lamp at top-center. CAMERA AXIS "
                 "LOCK: every shot is filmed from this same side of the table; DETECTIVE_G7 always stays on the left of the screen "
                 "and HERO_V1 on the right; nobody changes chairs."),
        shots=[
            "SHOT 1 (0.0-4.5s) — HIGH-ANGLE CLOSE-UP on the table from the same side: DETECTIVE_G7's right mitten hand takes the "
            "photos one by one from his left hand and lays three of them in a row in front of HERO_V1 (beans, crossbow, drone), "
            "one slap per photo. Visible: DETECTIVE_G7's hands, HERO_V1's hands around the cup.",
            "SHOT 2 (4.5-6.5s) — MEDIUM on HERO_V1 from the same side: he looks at the photos, then up at the detective, gives a "
            "tiny shrug and lifts his right mitten hand off the cup. Visible: HERO_V1, DETECTIVE_G7's shoulder at the left edge.",
            "SHOT 3 (6.5-10.0s) — MEDIUM TWO-SHOT from the same side: DETECTIVE_G7 slowly lays the fourth photo (the blue water "
            "map) next to the others with his right hand and leans forward; HERO_V1 tilts his giant head and answers calmly. "
            "Visible: DETECTIVE_G7, HERO_V1.",
        ],
        lines=[("0.5-4.2", "DETECTIVE_G7", "flat, slow, heavy", "Four hundred cans of beans. A crossbow. A drone."),
               ("4.7-5.9", "HERO_V1", "calm, matter-of-fact", "I was preparing."),
               ("6.7-7.4", "DETECTIVE_G7", "dry, leaning in", "For what?"),
               ("8.1-9.1", "HERO_V1", "sincere, deadpan", "The news.")],
        final=("Medium two-shot: DETECTIVE_G7 on the left of the screen leaning over the four photos laid in a row, HERO_V1 on the "
               "right of the screen looking straight at him, head slightly tilted, one mitten hand open above the cup. End on a "
               "readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame."),
        next_open=("three weeks earlier, a bright morning: a close-up of the small black TV on the kitchen counter showing "
                   "ANCHOR_G1 behind a news desk with red and navy news graphics; HERO_V1 soft-focus at the table in the background, "
                   "a spoon raised halfway to his mouth."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in a police interrogation room at night: concrete walls "
               "#5E6B63, a steel table #8C9196 under one cold-white lamp #DDE6EA, a dark one-way mirror #1C2226; side view. Left: DETECTIVE_G7, a pure-white #FFFFFF soft-3D figure with ONE white "
               "fedora, back to the mirror, holding four photos, leaning forward. Right: " + HERO_SHORT + ", seated "
               "facing him, hands around a paper cup, calm. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 2
        beat="Три седмици по-рано, слънчева сутрин. По телевизора: „World War 3 could start any minute.“ Лъжицата спира. „Which minute?“",
        cast=["HERO_V1", "ANCHOR_G1"],
        loc=KITCHEN,
        state=("Three weeks earlier, an ordinary sunny morning, before any of it happened: HERO_V1 eats cereal while the morning news "
               "plays. The bright warm kitchen (after the cold night interrogation room) tells the viewer this is earlier; no "
               "on-screen text. State carried in: in the present, HERO_V1 is being interrogated about the beans, the crossbow, the "
               "drone and a water-supply map he bought because of 'the news'. ANCHOR_G1 appears only inside the TV screen."),
        props=("HERO_V1 holds a spoon in his right mitten hand over a blue cereal bowl #3D6FB6 with milk #F7F7F2 on the table; his "
               "phone #1E1E24 lies face-down beside the bowl. The small black TV #1A1A1A on the counter shows ANCHOR_G1 from the "
               "chest up behind a news desk, a navy studio #14213D, red #C8102E news banners and a world map with red arrows, all "
               "without legible text. The round wall clock above the window shows 7:59."),
        light=("soft warm morning sun #FFE7A8 from the window as key light, gentle bounce from the yellow walls, cool blue glow from "
               "the TV screen on the hero's face, bright exposure, low contrast, warm white balance."),
        staging=("Close-up of the TV screen in the left foreground (sharp focus): ANCHOR_G1 behind his desk inside the screen, facing "
                 "the viewer; in the soft-focus background HERO_V1 sits at the table on his chair facing the TV, the spoon raised "
                 "halfway to his mouth, the window and wall clock behind him. ON SCREEN: the TV at screen-left foreground, HERO_V1 "
                 "at screen-right background."),
        shots=[
            "SHOT 1 (0.0-4.0s) — CLOSE-UP on the TV, slow push-in, focus on the screen: ANCHOR_G1 leans toward the camera as the "
            "red banners slide across the screen. Visible: ANCHOR_G1 (on the TV), HERO_V1 soft-focus behind.",
            "SHOT 2 (4.0-6.5s) — MEDIUM on HERO_V1 at the table, from the TV's direction: the spoon stops in mid-air, a drop of milk "
            "falls back into the bowl; his eyes widen and his giant head slowly turns up toward the wall clock. Visible: HERO_V1.",
            "SHOT 3 (6.5-10.0s) — LOW MEDIUM CLOSE on HERO_V1 from below the table edge, the wall clock above him over his shoulder: "
            "the minute hand clicks from 7:59 to 8:00; he looks from the clock back to the TV and asks. Visible: HERO_V1.",
        ],
        lines=[("0.6-3.7", "ANCHOR_G1", "grave, urgent, rising emphasis", "Experts say World War Three could start any minute."),
               ("7.2-8.4", "HERO_V1", "quiet, completely serious", "Which minute?")],
        final=("Low medium close: HERO_V1 at the table, spoon frozen in his right mitten hand, eyes wide, looking toward the TV off "
               "screen-left; the wall clock above his shoulder reads 8:00. End on a readable composition held for about half a "
               "second; no dissolve, obscuring flash or motion-blurred last frame."),
        next_open=("an extreme close-up of HERO_V1's phone lying face-up on the wooden kitchen table beside the cereal bowl as it "
                   "lights up with a stack of red notification cards; HERO_V1's right mitten hand entering the frame from the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in a sunny apartment kitchen in the morning: yellow "
               "walls #F2E3B3, mint cabinets #9CCFB8, window sun #FFE7A8, a wall clock reading 7:59. Left foreground, sharp: a small black TV #1A1A1A on the counter showing ANCHOR_G1, a pure-white #FFFFFF soft-3D news "
               "anchor with ONE white lapel microphone, red #C8102E and navy #14213D news graphics. Right "
               "background, soft focus: " + HERO_SHORT + ", at a wooden table with a blue cereal bowl, spoon raised. "
               "No legible text, logos or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 3
        beat="Телефонът избухва: бункери с намаление, йодни таблетки „само 3 останали“, паника в чата на блока. Героят рисува на салфетка: „Okay. Plan.“",
        cast=["HERO_V1"],
        loc=KITCHEN,
        state=("Seconds later. The news panic reaches his phone: every app now sells fear. State carried in: the TV anchor just said "
               "World War Three could start any minute; HERO_V1 asked 'Which minute?'; the clock reads 8:00; he sits at the kitchen "
               "table with his cereal."),
        props=("HERO_V1's phone #1E1E24 lies face-up on the table beside the blue cereal bowl #3D6FB6; its screen keeps stacking "
               "notification cards with simple icons only and no legible words: a little bunker icon with a red price tag, a pill "
               "bottle icon with a red counter badge, a chat bubble icon with dozens of red badges #E53935. A white paper napkin "
               "#FAF8F2 and a blue pen #2457A6 lie on the table. The spoon now rests in the bowl. The TV is still on in the "
               "background."),
        light=("soft warm morning sun #FFE7A8 from the window, the phone's cool glow on the hero's face, bright exposure, low "
               "contrast, warm white balance."),
        staging=("Extreme close-up of the phone lying face-up on the wooden table in the center of the frame, its screen glowing; "
                 "the edge of the blue cereal bowl at screen-left; HERO_V1's right mitten hand entering the frame from screen-right "
                 "toward the phone. HERO_V1 sits on his chair facing the TV, just outside the frame on the right. ON SCREEN: the phone at screen-center, "
                 "the bowl edge at screen-left, HERO_V1's hand entering from screen-right; in SHOT 2 HERO_V1 sits at "
                 "screen-center with the window behind him."),
        shots=[
            "SHOT 1 (0.0-3.5s) — EXTREME CLOSE-UP on the phone, static: notification cards stack faster and faster and the phone "
            "buzzes, sliding a little on the table; HERO_V1's right mitten hand picks it up. Visible: the phone, HERO_V1's hand.",
            "SHOT 2 (3.5-7.0s) — MEDIUM on HERO_V1 at the table, phone held in his right mitten hand, the screen's glow on his face: "
            "he scrolls with the tip of his left mitten hand, his eyes darting, his head tilting further with every card. "
            "Visible: HERO_V1.",
            "SHOT 3 (7.0-10.0s) — HIGH-ANGLE CLOSE-UP on the table: he puts the phone down face-up with his right hand, picks up the "
            "blue pen and draws three simple doodles on the napkin: a can, a crossbow and a helmet. Visible: HERO_V1's hands, "
            "the napkin, the phone.",
        ],
        lines=[("4.0-5.9", "HERO_V1", "reading, alarmed whisper", "Iodine pills? Only three left?"),
               ("8.3-9.4", "HERO_V1", "decided, deadpan", "Okay. Plan.")],
        final=("High-angle close-up: the napkin with three blue doodles (a can, a crossbow, a helmet), the blue pen in HERO_V1's right "
               "mitten hand resting on it, the phone face-up beside it still glowing red badges. End on a readable composition held "
               "for about half a second; no dissolve, obscuring flash or motion-blurred last frame."),
        next_open=("a wide shot of a glass-walled office meeting room in daylight: BOSS_G2 standing at a projector screen with a "
                   "rising blue bar chart at the far end of a long white table, HERO_V1 seated alone at the side of the table, his "
                   "right mitten hand just starting to rise."),
        frame=("16:9 cinematic still, a frozen instant before any motion, extreme close-up on a wooden kitchen table #A0703F in "
               "soft morning sun #FFE7A8: a black phone #1E1E24 lying face-up in the center, its screen stacked with icon-only "
               "notification cards (a bunker, a pill bottle, chat bubbles) and red #E53935 badges; a blue cereal bowl #3D6FB6 at "
               "the left, a napkin and a blue pen beside it; the mitten hand of " + HERO_SHORT + " entering from the right, reaching for the phone. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 4
        beat="Офисът, заседание. Шефът: ръст 40% през третото тримесечие. Героят вдига ръка: „Will there be a Q3?“ Тишина.",
        cast=["HERO_V1", "BOSS_G2"],
        loc=MEETING,
        state=("Later that morning at work. HERO_V1 has spent the morning reading war news; now he sits in a planning meeting where "
               "BOSS_G2 presents next quarter's growth. State carried in: the morning news said World War Three could start any "
               "minute; HERO_V1 drew a survival plan on a napkin (a can, a crossbow, a helmet)."),
        props=("BOSS_G2 holds a small black presentation clicker in his right mitten hand; the projector screen shows a rising blue "
               "bar chart #2F80ED with an orange arrow #F2994A and no legible text. HERO_V1 sits with both mitten hands on the white "
               "table; the folded napkin with his doodles lies in front of him."),
        light=("bright soft daylight #F5F8FA from the window wall, cool projector glow on the screen, bright exposure, low contrast, "
               "neutral white balance."),
        staging=("Wide shot from the room's corner at standing height: BOSS_G2 stands beside the projector screen at the far end of "
                 "the long white table, clicker in his right mitten hand, left mitten hand pointing at the chart; HERO_V1 sits alone "
                 "on the third chair from the screen on the long side of the table, side profile, facing the boss; every other "
                 "chair is empty. ON SCREEN: BOSS_G2 and the chart at screen-left, HERO_V1 seated at screen-right, facing left. "
                 "CAMERA AXIS LOCK: BOSS_G2 always stays on the left of the screen and HERO_V1 on the right in every shot."),
        shots=[
            "SHOT 1 (0.0-4.0s) — WIDE, static: BOSS_G2 clicks; the last bar of the chart grows taller and the orange arrow shoots "
            "up; he spreads both mitten arms in a big triumphant gesture. HERO_V1 stays seated, still. Visible: BOSS_G2, HERO_V1.",
            "SHOT 2 (4.0-7.0s) — MEDIUM on HERO_V1 from the same side: he slowly raises his right mitten hand, his giant head "
            "slightly tilted, completely serious. Visible: HERO_V1, the empty chairs.",
            "SHOT 3 (7.0-10.0s) — CLOSE-UP on BOSS_G2 from the same side: his frozen smile, the clicker stopped in mid-air; he "
            "blinks twice; total silence. Visible: BOSS_G2, the chart behind him.",
        ],
        lines=[("0.5-3.6", "BOSS_G2", "triumphant, upbeat", "And in Q3, we grow forty percent!"),
               ("4.8-6.4", "HERO_V1", "polite, completely serious", "Will there be a Q3?")],
        final=("Close-up: BOSS_G2 frozen with a fixed smile and the clicker raised, mid-blink, the rising blue chart behind him; "
               "silence. End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred "
               "last frame."),
        next_open=("a low angle across a walnut desk in the boss's small office: in the foreground HERO_V1's right mitten hand "
                   "placing a blue-lanyard ID badge on the desk, BOSS_G2 seated behind the desk, hands folded."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in a bright glass-walled office meeting room #BFD4E0: a "
               "long white table #EDEDED, empty black chairs, a projector screen with a rising blue bar chart #2F80ED. Left: BOSS_G2, a pure-white #FFFFFF soft-3D figure with ONE white necktie, "
               "standing by the screen with a clicker, pointing proudly. Right: " + HERO_SHORT + ", seated alone at the table, "
               "side profile, right hand starting to rise. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 5
        beat="Героят оставя служебната карта: „I quit. I need to prepare.“ Шефът: „Exit survey first.“ Героят чете: „…recommend us after the apocalypse?“",
        cast=["HERO_V1", "BOSS_G2"],
        loc=BOSS_OFFICE,
        state=("Right after the meeting, in the boss's office. HERO_V1 quits on the spot. State carried in: in the meeting he asked "
               "'Will there be a Q3?' and BOSS_G2 froze; the morning news says war could start any minute."),
        props=("HERO_V1 holds his ID badge on a blue lanyard #2F80ED (white card with a blue stripe, no legible text) in his right "
               "mitten hand. On the desk in front of BOSS_G2 lies a tablet #1E1E24 showing a row of five yellow stars #F2C94C above "
               "a short gray text block that is not legible."),
        light=("bright soft daylight #F5F8FA from the window behind the boss, neutral fill, bright exposure, low contrast, neutral "
               "white balance."),
        staging=("Low angle across the walnut desk at desk height: in the right foreground HERO_V1 stands at the front edge of the "
                 "desk, seen from his side, his right mitten hand lowering the badge onto the desk; BOSS_G2 sits in his chair behind "
                 "the desk at screen-left, mitten hands folded on the desk, the tablet in front of him, the window behind him. "
                 "ON SCREEN: BOSS_G2 on the left of the screen behind the desk, HERO_V1 on the right of the screen in front of it. "
                 "CAMERA AXIS LOCK: BOSS_G2 always stays on the left of the screen and HERO_V1 on the right."),
        shots=[
            "SHOT 1 (0.0-3.5s) — LOW ANGLE across the desk, static: HERO_V1 sets the badge down on the desk with his right hand, "
            "lets go of the lanyard and stands straight. Visible: HERO_V1, BOSS_G2.",
            "SHOT 2 (3.5-6.5s) — MEDIUM on BOSS_G2 from the same side: unbothered, still smiling, he slides the tablet across the "
            "desk toward HERO_V1 with his right mitten hand. Visible: BOSS_G2, HERO_V1's arm at the right edge.",
            "SHOT 3 (6.5-10.0s) — CLOSE-UP on HERO_V1 from the same side: he picks up the tablet with both mitten hands, reads the "
            "screen aloud, then slowly looks up from it at the boss. Visible: HERO_V1.",
        ],
        lines=[("0.5-3.0", "HERO_V1", "calm, decided", "I quit. I need to prepare."),
               ("4.0-5.6", "BOSS_G2", "cheerful, unbothered", "Sure! Exit survey first."),
               ("6.8-9.6", "HERO_V1", "reading aloud, flat disbelief", "Would you recommend us after the apocalypse?")],
        final=("Close-up: HERO_V1 holding the tablet in both mitten hands at chest height, its five yellow stars visible, his eyes "
               "lifted from the screen toward the boss off screen-left, deadpan. End on a readable composition held for about half "
               "a second; no dissolve, obscuring flash or motion-blurred last frame."),
        next_open=("a low wide shot down a supermarket's canned-goods aisle: HERO_V1 pushing a shopping cart heaped high with "
                   "orange-labeled bean cans toward the camera, the checkout with CASHIER_G3 at the end of the aisle in the background."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in a small bright corner office: white walls #F4F4F2, a "
               "walnut desk #6B4F3A, a plant #4A7C3A, a skyline window; low angle across the desk. Left: "
               "BOSS_G2, a pure-white #FFFFFF soft-3D figure with ONE white necktie, seated behind the desk, hands folded, a tablet "
               "in front of him. Right foreground: " + HERO_SHORT + ", standing at the desk, placing an ID badge on a blue lanyard "
               "#2F80ED on it. No legible text or watermarks. " + FRAME_END),
    ),
]

# ---------------------------------------------------------------- day 2 (clips 6–10), written 23.12.2026
HELMET_ON = ("HERO_V1 now WEARS the olive-green military helmet #556B2F he just bought (story prop approved by the user): it sits on "
             "top of his enormous round white head, slightly too small and a little tilted, chin strap hanging loose; his face, "
             "eyes and mouth stay fully visible and his head shape does not change.")
SUPERMARKET = dict(
    desc=("realistic dimensional 3D bright neighborhood supermarket in the afternoon: white floor tiles #E9E6DF, pale gray metal "
          "shelves #D7DCE0, a canned-goods aisle full of orange-labeled bean cans #E07A2F, cold fluorescent ceiling light "
          "#F4F7F9, one checkout counter with a black conveyor belt #2B2B2B, a till screen and a card reader; red shelf price "
          "tags #D32F2F; no legible signs or words anywhere. Places never change: CASHIER_G3 stands behind the checkout "
          "counter; HERO_V1 stands at the customer side of the counter with his cart."),
    palette=("floor #E9E6DF, shelves #D7DCE0, bean-can labels orange #E07A2F, fluorescent light #F4F7F9, conveyor belt #2B2B2B, "
             "price tags red #D32F2F, cart metal #A9B0B7, LED price digits red #FF3B30, card-reader screen green #34C759, "
             "phone #1E1E24"),
)
WEAPON_SHOP = dict(
    desc=("realistic dimensional 3D small hunting-and-survival shop in the afternoon: warm wood-paneled walls #7A5533, a long "
          "wooden counter #5C3D22, wall racks behind the counter with boxed crossbows and archery bows (black #2B2B2B), olive "
          "camouflage nets #5B6B3A, camping lanterns, warm tungsten light #FFC98A; no firearms, no legible signs or words. Places "
          "never change: SELLER_G4 stands behind the counter; HERO_V1 stands on the customer side in front of it."),
    palette=("wood walls #7A5533, counter #5C3D22, boxed crossbows and bows #2B2B2B, camo nets #5B6B3A, tungsten light #FFC98A, "
             "cardboard bundle box #B88A5A, military helmet olive #556B2F, gas mask black #1E1E1E, paper form cream #F5F1E6"),
)
SHOP_STREET = dict(
    desc=("realistic dimensional 3D quiet city street in the late afternoon: the hunting-and-survival shop front with red-brown "
          "brick #9C5A3C and a wooden door, a sidewalk #BDB6AA, dark asphalt #3A3A3C, a few parked cars, warm low sun #FFD9A0; "
          "a police patrol car, white #F2F2F2 with dark blue stripes #1F3A93 and an unlit light bar, no legible words on it, "
          "left-hand drive with the driver's window open."),
    palette=("brick #9C5A3C, sidewalk #BDB6AA, asphalt #3A3A3C, low sun #FFD9A0, patrol car white #F2F2F2 and blue #1F3A93, "
             "helmet olive #556B2F, gas mask black #1E1E1E, notebook dark gray #3B3B3B"),
)

CLIPS += [
    dict(  # ------------------------------------------------------------ 6
        beat="Супермаркет: количка, пълна с боб. „Party?“ — „Apocalypse.“ — „Loyalty card?“",
        cast=["HERO_V1", "CASHIER_G3"],
        loc=SUPERMARKET,
        state=("The same afternoon. Jobless since this morning, HERO_V1 goes shopping for the apocalypse. State carried in: he quit "
               "his job and his boss handed him an exit survey; the news says war could start any minute; his napkin plan shows a "
               "can, a crossbow and a helmet."),
        props=("HERO_V1 pushes a metal shopping cart #A9B0B7 heaped high with about four hundred orange-labeled bean cans #E07A2F, "
               "both mitten hands on the handle. CASHIER_G3 stands idle behind the checkout counter at the far end of the aisle, "
               "a handheld barcode scanner resting on the counter."),
        light=("cold even fluorescent ceiling light #F4F7F9 from above, slight green tint in the shadows, bright exposure, low "
               "contrast, cool-neutral white balance."),
        staging=("Low wide shot from floor height straight down the canned-goods aisle: HERO_V1 in the center midground pushing the "
                 "heaped cart toward the camera; at the far end of the aisle, small in the background, the checkout counter with "
                 "CASHIER_G3 standing behind it. ON SCREEN: HERO_V1 and the cart at screen-center, CASHIER_G3 in the background "
                 "slightly right of center. In SHOTS 2 and 3, at the checkout seen from the side: CASHIER_G3 behind the counter on "
                 "the left of the screen, HERO_V1 with his cart on the right of the screen. CAMERA AXIS LOCK at the checkout: "
                 "CASHIER_G3 always on the left of the screen, HERO_V1 always on the right."),
        shots=[
            "SHOT 1 (0.0-3.0s) — LOW WIDE, slow push-in: HERO_V1 pushes the heavy cart forward with short determined steps; one "
            "can on top wobbles. Visible: HERO_V1, CASHIER_G3 far in the background.",
            "SHOT 2 (3.0-6.5s) — MEDIUM TWO-SHOT at the checkout from the side: HERO_V1 stops the cart at the counter; CASHIER_G3 "
            "looks slowly from the mountain of cans to him with half-closed eyes; he answers calmly. Visible: CASHIER_G3, HERO_V1.",
            "SHOT 3 (6.5-10.0s) — CLOSE-UP on CASHIER_G3 from the same side: deadpan, she picks up the scanner with her right "
            "mitten hand and asks; HERO_V1's helmet-less head and shoulder at the right edge. Visible: CASHIER_G3, HERO_V1 (edge).",
        ],
        lines=[("3.6-4.3", "CASHIER_G3", "flat, bored", "Party?"),
               ("4.9-5.9", "HERO_V1", "calm, matter-of-fact", "Apocalypse."),
               ("7.2-8.5", "CASHIER_G3", "unimpressed, routine", "Loyalty card?")],
        final=("Close-up: CASHIER_G3 behind the counter on the left of the screen, scanner raised in her right mitten hand, "
               "half-closed eyes; the edge of HERO_V1 and the heaped cart on the right. End on a readable composition held for "
               "about half a second; no dissolve, obscuring flash or motion-blurred last frame."),
        next_open=("an extreme close-up of a small rack of bean cans beside the till with a red LED price tag reading $1; HERO_V1's "
                   "right mitten hand entering from screen-right; CASHIER_G3 soft-focus behind the counter at screen-left."),
        frame=("16:9 cinematic still, a frozen instant before any motion, low wide shot from floor height down a bright supermarket "
               "aisle full of orange-labeled bean cans #E07A2F, fluorescent light #F4F7F9, white floor #E9E6DF. Center: " +
               HERO_SHORT + ", pushing a metal cart heaped high with bean cans toward the camera. Far background: a checkout "
               "counter with CASHIER_G3, a pure-white #FFFFFF soft-3D figure with ONE white apron. No legible text or watermarks. "
               + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 7
        beat="Цената скача от $1 на $3, докато героят посяга. „War pricing.“ — „That was my savings.“",
        cast=["HERO_V1", "CASHIER_G3"],
        loc=SUPERMARKET,
        state=("Seconds later at the checkout. HERO_V1 reaches for a few more cans from the small rack beside the till. State "
               "carried in: CASHIER_G3 asked 'Party?', he said 'Apocalypse', she asked for his loyalty card; his cart holds about "
               "four hundred bean cans."),
        props=("A small rack of bean cans #E07A2F beside the till with a digital red LED price tag #FF3B30 showing $1. CASHIER_G3 "
               "holds the barcode scanner in her right mitten hand. A card reader with a small screen stands on the counter. "
               "HERO_V1's phone #1E1E24 is in his left mitten hand; the heaped cart stands behind him."),
        light=("cold even fluorescent ceiling light #F4F7F9, the red glow of the LED tag on the cans, bright exposure, low contrast, "
               "cool-neutral white balance."),
        staging=("Extreme close-up of the can rack: the LED price tag reading $1 at screen-center; HERO_V1's right mitten hand "
                 "entering from screen-right toward a can; CASHIER_G3 soft-focus behind the counter at screen-left. ON SCREEN and "
                 "CAMERA AXIS LOCK: CASHIER_G3 always on the left of the screen behind the counter, HERO_V1 always on the right."),
        shots=[
            "SHOT 1 (0.0-3.5s) — EXTREME CLOSE-UP, static: as HERO_V1's mitten hand reaches the can, the LED tag flips $1, $2, "
            "$3; the hand freezes in mid-air. Visible: the rack, HERO_V1's hand, CASHIER_G3 blurred.",
            "SHOT 2 (3.5-6.5s) — MEDIUM TWO-SHOT from the side: CASHIER_G3 (left) gives a tiny shrug without any expression; "
            "HERO_V1 (right) holds one can and stares at the tag. Visible: CASHIER_G3, HERO_V1.",
            "SHOT 3 (6.5-10.0s) — CLOSE-UP on HERO_V1 from the same side: he taps his phone on the card reader; the reader screen "
            "turns green #34C759 with a check mark; his giant head lowers, eyes on the reader. Visible: HERO_V1, the card reader.",
        ],
        lines=[("4.0-5.2", "CASHIER_G3", "deadpan, matter-of-fact", "War pricing."),
               ("7.4-9.0", "HERO_V1", "quiet, flat", "That was my savings.")],
        final=("Close-up: HERO_V1 on the right of the screen, phone in his left mitten hand above the card reader showing a green "
               "check, his head lowered. End on a readable composition held for about half a second; no dissolve, obscuring flash "
               "or motion-blurred last frame."),
        next_open=("a medium-wide side view of a small hunting-and-survival shop: SELLER_G4 behind a wooden counter on screen-left "
                   "presenting an open bundle box with a boxed crossbow, an olive-green helmet and a gas mask; HERO_V1 on "
                   "screen-right in front of the counter, empty-handed."),
        frame=("16:9 cinematic still, a frozen instant before any motion, extreme close-up at a supermarket checkout: a small rack "
               "of orange-labeled bean cans #E07A2F with a red LED price tag #FF3B30 reading $1 in the center; the white mitten "
               "hand of " + HERO_SHORT + " entering from the right, reaching for a can. Soft-focus at the left behind the counter: "
               "CASHIER_G3, a pure-white #FFFFFF soft-3D figure with ONE white apron, holding a scanner. Fluorescent light. No "
               "other text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 8
        beat="Оръжейният магазин: „стартов пакет за апокалипсиса“. Героят слага каската: „Perfect fit.“",
        cast=["HERO_V1", "SELLER_G4"],
        loc=WEAPON_SHOP,
        state=("Later that afternoon. With the beans bought, HERO_V1 moves to the next item on his napkin plan. State carried in: "
               "he spent his savings on about four hundred cans of beans at 'war pricing'; the napkin plan shows a can, a crossbow "
               "and a helmet."),
        props=("On the counter stands an open cardboard bundle box #B88A5A holding a boxed black crossbow #2B2B2B, an olive-green "
               "military helmet #556B2F and a black gas mask #1E1E1E. SELLER_G4's mitten hands rest on the counter on both sides of "
               "the box. HERO_V1's hands are empty. Nothing is worn by HERO_V1 at the start; he puts the helmet on in SHOT 2."),
        light=("warm tungsten light #FFC98A from hanging lamps above the counter, soft wood bounce, medium exposure, medium "
               "contrast, warm white balance."),
        staging=("Medium-wide side view along the counter at standing height: SELLER_G4 behind the counter on the left of the screen, "
                 "leaning on it with both mitten hands, the open bundle box in front of him; HERO_V1 on the customer side on the "
                 "right of the screen, facing him. ON SCREEN and CAMERA AXIS LOCK: SELLER_G4 always on the left of the screen, "
                 "HERO_V1 always on the right; nobody changes sides of the counter."),
        shots=[
            "SHOT 1 (0.0-3.5s) — MEDIUM-WIDE, static: SELLER_G4 spreads both mitten hands proudly over the bundle box and presents "
            "it. HERO_V1 leans in to look. Visible: SELLER_G4, HERO_V1.",
            "SHOT 2 (3.5-7.0s) — MEDIUM on HERO_V1 from the same side: he lifts the olive-green helmet out of the box with both "
            "mitten hands and puts it on top of his enormous round head; it is slightly too small and sits a little tilted, chin "
            "strap dangling. Visible: HERO_V1, SELLER_G4's hand at the left edge.",
            "SHOT 3 (7.0-10.0s) — MEDIUM TWO-SHOT from the same side: HERO_V1, helmet on, faces the seller with total seriousness; "
            "SELLER_G4 nods slowly, his white mustache lifting in a smile. Visible: SELLER_G4, HERO_V1.",
        ],
        lines=[("0.5-3.2", "SELLER_G4", "proud, slow, warm", "Starter apocalypse bundle. Most popular this week."),
               ("7.6-8.8", "HERO_V1", "deadpan, completely serious", "Perfect fit.")],
        final=("Medium two-shot: SELLER_G4 behind the counter on the left of the screen, nodding; HERO_V1 on the right wearing the "
               "slightly tilted olive-green helmet, deadpan; the boxed crossbow and gas mask still in the open box. End on a "
               "readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame."),
        next_open=("a close-up across the counter: SELLER_G4's mitten hand sliding a cream paper form toward the camera, the boxed "
                   "crossbow behind it; HERO_V1, wearing the helmet, soft-focus on the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside a small hunting-and-survival shop with wood-paneled "
               "walls #7A5533, racks of boxed crossbows and bows, warm tungsten light #FFC98A, no firearms. Side view of a wooden "
               "counter #5C3D22. Left: SELLER_G4, a pure-white #FFFFFF soft-3D figure with ONE white handlebar mustache, leaning on "
               "the counter beside an open cardboard box holding a boxed crossbow, an olive-green helmet #556B2F and a black gas "
               "mask. Right: " + HERO_SHORT + ", empty-handed, curious. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 9
        beat="„Check takes three days.“ — „War might start in two.“ — „Then you'll get it faster after the war.“",
        cast=["HERO_V1", "SELLER_G4"],
        loc=WEAPON_SHOP,
        state=("Seconds later at the counter. HERO_V1 wants the crossbow too. State carried in: SELLER_G4 presented the 'starter "
               "apocalypse bundle'; HERO_V1 put on the olive-green helmet and said 'Perfect fit.'"),
        props=(HELMET_ON + " SELLER_G4 slides a cream paper form #F5F1E6 (printed lines only, no legible text) across the counter "
               "with his right mitten hand. The boxed crossbow #2B2B2B and the black gas mask #1E1E1E lie on the counter."),
        light=("warm tungsten light #FFC98A from above the counter, medium exposure, medium contrast, warm white balance."),
        staging=("Close-up across the counter from the same side as clip 8: SELLER_G4's right mitten hand sliding the paper form "
                 "toward HERO_V1 in the foreground, the boxed crossbow behind the form; SELLER_G4 behind the counter on the left of "
                 "the screen; HERO_V1 wearing the helmet soft-focus on the right of the screen. ON SCREEN and CAMERA AXIS LOCK: "
                 "SELLER_G4 always on the left of the screen, HERO_V1 always on the right."),
        shots=[
            "SHOT 1 (0.0-3.5s) — CLOSE-UP on the counter, static: the form slides across and stops in front of HERO_V1; SELLER_G4 "
            "taps it once. Visible: SELLER_G4's hand and face at the left, HERO_V1 soft-focus at the right.",
            "SHOT 2 (3.5-6.0s) — MEDIUM on HERO_V1 from the same side, helmet on: he looks at the form, then up, completely "
            "serious. Visible: HERO_V1.",
            "SHOT 3 (6.0-10.0s) — MEDIUM TWO-SHOT from the same side: SELLER_G4 chuckles warmly and pulls the crossbow box back "
            "behind the counter with both hands; HERO_V1 picks up the black gas mask from the counter with his left mitten hand "
            "and holds it. Visible: SELLER_G4, HERO_V1.",
        ],
        lines=[("0.5-2.6", "SELLER_G4", "friendly, slow", "Check takes three days."),
               ("3.9-5.8", "HERO_V1", "dead serious", "War might start in two."),
               ("6.5-9.4", "SELLER_G4", "chuckling, warm", "Then you'll get it faster after the war.")],
        final=("Medium two-shot: SELLER_G4 behind the counter on the left holding the crossbow box against his chest; HERO_V1 on "
               "the right, helmet on, the gas mask in his left mitten hand. End on a readable composition held for about half a "
               "second; no dissolve, obscuring flash or motion-blurred last frame."),
        next_open=("a wide shot from across a city street in late-afternoon sun: HERO_V1 stepping out of the shop door onto the "
                   "sidewalk wearing the helmet, gas mask in hand; a white-and-blue police patrol car rolling slowly into the left "
                   "foreground."),
        frame=("16:9 cinematic still, a frozen instant before any motion, close-up across a wooden shop counter #5C3D22 in warm "
               "tungsten light #FFC98A: the white mitten hand of SELLER_G4 (a pure-white #FFFFFF soft-3D figure with ONE white "
               "handlebar mustache, on the left behind the counter) sliding a cream paper form forward, a boxed crossbow and a "
               "black gas mask on the counter. Soft-focus on the right: " + HERO_SHORT_HELMET + ". No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 10
        beat="Улицата: героят излиза с каската; патрулна кола минава бавно, детективът си записва. „Morning, officer! Stay prepared!“",
        cast=["HERO_V1", "DETECTIVE_G7"],
        loc=SHOP_STREET,
        state=("Minutes later, outside the shop. The first time the police notice him. State carried in: HERO_V1 bought the bundle "
               "except the crossbow, which needs a three-day background check; he wears the olive-green helmet and carries the gas "
               "mask; it is late afternoon."),
        props=(HELMET_ON + " He holds the black gas mask #1E1E1E in his left mitten hand. DETECTIVE_G7 sits in the driver's seat "
               "of the patrol car behind the steering wheel, his white fedora on, a small dark notebook #3B3B3B and a pen in his "
               "mitten hands; the driver's window is open."),
        light=("warm low late-afternoon sun #FFD9A0 from screen-right, long soft shadows on the sidewalk, medium-bright exposure, "
               "medium contrast, warm white balance."),
        staging=("Wide shot from across the street at standing height: the shop door at the background center; HERO_V1 has just "
                 "stepped onto the sidewalk in front of it, center of the frame; the patrol car rolls slowly into the left "
                 "foreground from screen-left toward screen-right, driver's side facing the hero. ON SCREEN: the patrol car in the "
                 "lower-left foreground, HERO_V1 at center background. DETECTIVE_G7 stays in the driver's seat the whole clip."),
        shots=[
            "SHOT 1 (0.0-3.5s) — WIDE, static: the patrol car rolls slowly into frame and stops in front of the shop; HERO_V1 "
            "stands on the sidewalk, helmet on, gas mask in hand. Visible: HERO_V1, the patrol car with DETECTIVE_G7 inside.",
            "SHOT 2 (3.5-6.5s) — MEDIUM CLOSE through the open driver's window from the passenger side: DETECTIVE_G7 at the wheel "
            "looks at the hero without any expression and writes slowly in his notebook. Visible: DETECTIVE_G7, HERO_V1 small "
            "through the window.",
            "SHOT 3 (6.5-10.0s) — MEDIUM on HERO_V1 from the street: he smiles slightly and waves friendly at the car with his "
            "right mitten hand, the gas mask still in his left. Visible: HERO_V1, the edge of the patrol car in the foreground.",
        ],
        lines=[("7.0-9.0", "HERO_V1", "friendly, sincere", "Morning, officer! Stay prepared!")],
        final=("Medium: HERO_V1 on the sidewalk waving with his right mitten hand, helmet on, gas mask in his left hand; the white "
               "patrol car's roof edge in the lower foreground. End on a readable composition held for about half a second; no "
               "dissolve, obscuring flash or motion-blurred last frame."),
        next_open=("5 a.m. in a foggy city park: HERO_V1 in his helmet hanging from a metal pull-up bar, feet dangling, a gray dawn "
                   "sky behind him."),
        frame=("16:9 cinematic still, a frozen instant before any motion, wide shot from across a quiet city street in warm "
               "late-afternoon sun #FFD9A0: a brick #9C5A3C hunting shop front with a wooden door; on the sidewalk in front of it "
               + HERO_SHORT_HELMET + ", holding a black gas mask. Lower-left foreground: "
               "a white #F2F2F2 police patrol car with dark blue stripes #1F3A93, no words on it, rolling past; inside at the wheel "
               "DETECTIVE_G7, a pure-white #FFFFFF soft-3D figure with ONE white fedora. No text or watermarks. " + FRAME_END),
    ),
]

# ---------------------------------------------------------------- day 3 (clips 11–15), written 23.12.2026
HELMET_STILL_ON = ("HERO_V1 WEARS the olive-green military helmet #556B2F (story prop approved by the user): it sits on top of his "
                   "enormous round white head, slightly too small and a little tilted, chin strap hanging loose; his face, eyes "
                   "and mouth stay fully visible and his head shape does not change. He wears nothing else.")
END_HOLD = (" End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.")
FOG_PARK = dict(
    desc=("realistic dimensional 3D small outdoor training corner in a foggy city park just before sunrise: one tall dark steel "
          "pull-up bar #4B5055 on two posts standing over a square pit of pale sand #D8C7A0, wet grass #6F8262 around it, bare leafless trees fading into gray-blue fog #B9C3CC, one park lamp with a warm glow #FFD08A in the distance; no legible signs or "
          "words anywhere. Places never change: the pull-up bar stands over the middle of the sand pit."),
    palette=("fog #B9C3CC, steel bar #4B5055, sand #D8C7A0, wet grass #6F8262, tree trunks #5A5048, lamp glow #FFD08A, helmet olive "
             "#556B2F, phone #1E1E24"),
)
ARCHERY_RANGE = dict(
    desc=("realistic dimensional 3D outdoor target-archery range on a clear afternoon: a mown green lawn #7FA35A, a white chalk "
          "shooting line #F2F2EE, and at the far end of the lawn a single row of four round straw target bales #D9B25F on wooden "
          "stands, each with a plain paper target face of red #D64545 and cream #F5EBD0 rings, a tall earth bank #8A6B47 and pine "
          "trees #4F6B45 behind them, one wooden bench #9A6B42 behind the shooting line; no people near the targets, no legible "
          "signs or words anywhere. Places never change: HERO_V1's own target is the last bale on the right of the row, straight ahead of him."),
    palette=("lawn #7FA35A, chalk line #F2F2EE, straw bales #D9B25F, target rings red #D64545 and cream #F5EBD0, earth bank #8A6B47, "
             "pines #4F6B45, bench wood #9A6B42, sky #A9CBE3, helmet olive #556B2F, sport crossbow #2B2B2B, phone #1E1E24"),
)
STATION = dict(
    desc=("realistic dimensional 3D police detective's office corner at night: blue-gray walls #56626E, a worn wooden desk #6E5138 "
          "with a computer monitor #1C1C1E, a black metal desk lamp #2B2B2B with warm light #FFCF8F at the right of the desk, a paper coffee cup #F1EFEA, "
          "and on the wall behind the desk a large cork board #B98A56 with a few blank paper notes and red pins #D32F2F; dark window "
          "blinds #3A424A; no legible signs or words anywhere. Places never change: the monitor stands on the desk at the left of "
          "the screen, the cork board hangs on the wall at the right of the screen."),
    palette=("walls #56626E, desk #6E5138, monitor #1C1C1E, lamp metal #2B2B2B, lamp light #FFCF8F, cork #B98A56, pins and string red "
             "#D32F2F, blinds #3A424A, coffee cup #F1EFEA, helmet olive in the photos #556B2F"),
)

CLIPS += [
    dict(  # ------------------------------------------------------------ 11
        beat="5 сутринта, парк в мъгла: виси на лоста и не може да се набере нито веднъж. „One…“ — „Let's call it half.“",
        cast=["HERO_V1"],
        loc=FOG_PARK,
        state=("The next morning at 5 a.m. HERO_V1 begins his military training alone. State carried in: he bought the beans, the "
               "olive-green helmet and the gas mask; the crossbow is still waiting for its three-day background check; a detective "
               "in a patrol car wrote something down about him."),
        props=(HELMET_STILL_ON + " Both his mitten hands are closed around the steel pull-up bar; his feet dangle about half a "
               "meter above the sand. The gas mask is not in this scene."),
        light=("soft diffuse pre-sunrise light through gray-blue fog #B9C3CC, one faint warm lamp glow #FFD08A far behind, low "
               "exposure, low contrast, cool white balance."),
        staging=("Low wide shot from sand level looking up: the steel bar crosses the upper third of the frame; HERO_V1 hangs from it "
                 "with straight arms, both mitten hands on the bar shoulder-width apart, body still, short legs dangling, facing the "
                 "camera. ON SCREEN: HERO_V1 at screen-center, one bar post at each side of the screen, the glowing lamp small in "
                 "the fog at screen-right background."),
        shots=[
            "SHOT 1 (0.0-3.5s) — LOW WIDE, static: HERO_V1 hangs motionless, then pulls with all his strength; his whole body trembles, "
            "his legs kick a little, but he does not rise at all. Visible: HERO_V1.",
            "SHOT 2 (3.5-6.5s) — CLOSE-UP on HERO_V1's face from the front, the bar just above his helmet: his eyes squeeze "
            "narrow with effort, the helmet slides slightly forward; his chin stays far below the bar. Visible: HERO_V1.",
            "SHOT 3 (6.5-10.0s) — MEDIUM from the front: he stops trying and simply hangs there like laundry, swaying gently, calm and "
            "dignified, both hands still on the bar. Visible: HERO_V1.",
        ],
        lines=[("1.0-2.2", "HERO_V1", "strained, determined", "One..."),
               ("7.2-8.9", "HERO_V1", "calm, dignified, deadpan", "Let's call it half.")],
        final=("Medium front view: HERO_V1 hanging still from the bar with straight arms, helmet slightly forward, calm face, fog "
               "behind him." + END_HOLD),
        next_open=("a close over-the-shoulder view: TRAINER_G5's phone held up in the left foreground, filming; beyond it HERO_V1 "
                   "still hanging from the pull-up bar over the sand on screen-right in brighter morning fog."),
        frame=("16:9 cinematic still, a frozen instant before any motion, low wide shot from sand level in a foggy city park before "
               "sunrise: gray-blue fog #B9C3CC, bare trees, one distant warm lamp #FFD08A. Center: " + HERO_SHORT_HELMET + ", "
               "hanging with straight arms from a tall dark steel pull-up bar #4B5055, both mitten hands on the bar, short legs "
               "dangling above a pit of pale sand #D8C7A0, facing the camera. Nobody else. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 12
        beat="Фитнес инфлуенсърът го снима: „Day one of turning a civilian into a soldier!“ Героят пада в пясъка: „I meant to do that.“",
        cast=["HERO_V1", "TRAINER_G5"],
        loc=FOG_PARK,
        state=("A few minutes later at the same bar, the fog slightly brighter. A fitness influencer has found him and films him for "
               "content. State carried in: HERO_V1 has not managed a single pull-up and is still hanging from the bar over the sand."),
        props=(HELMET_STILL_ON + " Both his mitten hands are on the steel bar at the start. TRAINER_G5 holds his phone #1E1E24 upright "
               "in his right mitten hand, filming; his left hand is free. The phone screen shows a small live picture of HERO_V1 on "
               "the bar, no text, no interface words."),
        light=("soft brighter morning light through gray-blue fog #B9C3CC, gentle warm rim #FFD08A from behind, medium-low exposure, low "
               "contrast, cool-neutral white balance."),
        staging=("Close over-the-shoulder view from behind TRAINER_G5: his raised right mitten hand with the phone is sharp in the left "
                 "foreground, the edge of his head with the white sweatband at the far left; beyond the phone HERO_V1 hangs from the bar "
                 "over the sand pit, facing them. ON SCREEN and CAMERA AXIS LOCK: TRAINER_G5 always on the left of the screen, "
                 "HERO_V1 always on the right of the screen."),
        shots=[
            "SHOT 1 (0.0-2.0s) — OVER-THE-SHOULDER CLOSE-UP on the phone, static: the live picture shows HERO_V1 dangling. "
            "Visible: TRAINER_G5's hand, phone and head edge; HERO_V1 beyond.",
            "SHOT 2 (2.0-6.3s) — MEDIUM TWO-SHOT from the side of the pit: TRAINER_G5 (left, standing on the grass) bounces on his short "
            "legs and shouts to his phone, turned so his face is visible; HERO_V1 (right) hangs behind him, one mitten hand "
            "slowly slipping. Visible: TRAINER_G5, HERO_V1.",
            "SHOT 3 (6.3-10.0s) — LOW MEDIUM at sand level from the same side: HERO_V1 lets go and drops softly, landing seated in "
            "the sand with a small puff of dust, unhurt, helmet over his forehead but eyes visible; he looks up calmly; TRAINER_G5's "
            "legs and phone at the left edge. Visible: HERO_V1, TRAINER_G5 (edge).",
        ],
        lines=[("2.3-5.9", "TRAINER_G5", "loud, hyped", "Day one of turning a civilian into a soldier!"),
               ("7.9-9.3", "HERO_V1", "calm, deadpan", "I meant to do that.")],
        final=("Low medium: HERO_V1 sitting upright in the sand on the right of the screen, helmet low on his forehead, calm and "
               "unhurt; TRAINER_G5's phone still filming at the left edge." + END_HOLD),
        next_open=("three days later, a clear afternoon at an outdoor archery range: a wide view from behind the shooting line, HERO_V1 "
                   "in his helmet seen from behind at the line, his crossbow pointing at the first straw target of a row of four; "
                   "TRAINER_G5 filming at screen-left."),
        frame=("16:9 cinematic still, a frozen instant before any motion, over-the-shoulder close-up in a foggy morning park #B9C3CC. "
               "Left foreground: TRAINER_G5, a pure-white #FFFFFF soft-3D figure with ONE white sweatband around the head, seen from "
               "behind, holding up a dark phone in his right mitten hand, filming. Right, beyond the phone: " + HERO_SHORT_HELMET +
               ", hanging from a steel pull-up bar #4B5055 over pale sand #D8C7A0, facing the camera. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 13
        beat="Стрелбището: арбалетът е пристигнал; улучва сламената бала три мишени вляво. „That's someone else's target!“ — „Element of surprise.“",
        cast=["HERO_V1", "TRAINER_G5"],
        loc=ARCHERY_RANGE,
        state=("Three days later. The background check is finished and the crossbow has arrived; HERO_V1 tries it at a proper sport "
               "range while the influencer films day four. State carried in: TRAINER_G5 filmed him falling off the pull-up bar into "
               "the sand."),
        props=(HELMET_STILL_ON + " HERO_V1 holds a black sport target crossbow #2B2B2B in both mitten hands, pointed only down the empty "
               "lawn at the straw bales. TRAINER_G5 stands behind the shooting line with his phone #1E1E24 in his right mitten hand, "
               "filming. Nobody stands on the lawn or near the targets."),
        light=("clear natural afternoon sun from high screen-right, soft shadows on the lawn, bright exposure, medium contrast, neutral "
               "white balance."),
        staging=("Wide shot from behind the shooting line at standing height: HERO_V1 stands at the white chalk line with his back to "
                 "the camera, crossbow level, facing the last bale on the right of the row, straight ahead of him; TRAINER_G5 stands two steps behind the line "
                 "in profile, phone up. The four bales are in a row at the far end of the lawn. ON SCREEN and CAMERA AXIS LOCK: "
                 "TRAINER_G5 always on the left of the screen, HERO_V1 always on the right of him; the four targets stand in a row in the background between them, HERO_V1's own target being the last one on the right, partly hidden behind him. The camera always stays behind the shooting line; no reverse angle."),
        shots=[
            "SHOT 1 (0.0-3.0s) — WIDE from behind, static: HERO_V1 steadies himself and releases; a small bolt flies away "
            "down the lawn. Visible: HERO_V1 from behind, TRAINER_G5 in profile, the four targets.",
            "SHOT 2 (3.0-4.8s) — TELEPHOTO MEDIUM on the row of four straw bales: the last bale on the right stays untouched; the bolt sticks with a thump exactly in the center of the first bale on the left, three targets away. Visible: only the targets.",
            "SHOT 3 (4.8-10.0s) — MEDIUM TWO-SHOT from the same side behind the line: both have turned around to face the camera, the targets far behind them; TRAINER_G5 (left) lowers his phone a little, amazed; HERO_V1 (right) holds the crossbow pointing down at the grass and nods with complete confidence. Visible: "
            "TRAINER_G5, HERO_V1.",
        ],
        lines=[("5.0-7.0", "TRAINER_G5", "loud, amazed", "Bro! That's someone else's target!"),
               ("7.8-9.2", "HERO_V1", "calm, professional, deadpan", "Element of surprise.")],
        final=("Medium two-shot: TRAINER_G5 on the left of the screen with the phone at chest height; HERO_V1 on the right, helmet on, "
               "the crossbow lowered toward the grass, nodding." + END_HOLD),
        next_open=("that evening on the wooden bench at the range: an extreme close-up of TRAINER_G5's phone playing a video of HERO_V1 "
                   "dropping into the sand, a big white view counter reading 1M, two white faces soft-focus behind it."),
        frame=("16:9 cinematic still, a frozen instant before any motion, wide shot from behind the white chalk line of an outdoor "
               "archery range on a sunny afternoon: green lawn #7FA35A, a far row of four round straw targets #D9B25F with red and cream "
               "rings, an earth bank behind, nobody near them. Left: TRAINER_G5, a pure-white #FFFFFF soft-3D figure with ONE white "
               "sweatband, in profile, filming with a phone. Right of him at the line, seen from behind: " + HERO_SHORT_HELMET +
               ", holding a black sport crossbow in front of his chest, pointing straight ahead down the empty lawn, away from everyone. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 14
        beat="Мемът: 2 милиона гледания. „Two million views, bro! You're content!“ — „I'm a soldier.“",
        cast=["HERO_V1", "TRAINER_G5"],
        loc=dict(ARCHERY_RANGE, desc=ARCHERY_RANGE["desc"].replace("on a clear afternoon", "at golden hour in the evening")),
        state=("The same evening on the bench behind the shooting line. The video of HERO_V1 has gone viral. State carried in: "
               "TRAINER_G5 filmed him falling off the bar and hitting the wrong target; HERO_V1 believes his training is going well."),
        props=(HELMET_STILL_ON + " HERO_V1 sits on the bench with both mitten hands on his knees; the crossbow is not in this scene. TRAINER_G5 sits next to him, holding his large phone #1E1E24 upright between them with his left mitten hand. The phone plays a silent loop of HERO_V1 in his helmet dropping into the sand; a large white counter on it "
               "reads 1M and changes to 2M; no other text or interface words."),
        light=("warm low golden-hour sun #FFC27A from screen-right, long soft shadows, medium exposure, medium contrast, warm white "
               "balance, cool glow of the phone on both faces."),
        staging=("Frontal medium two-shot: both sit side by side on the wooden bench facing the camera, only green lawn behind them; the large phone stands upright at screen-center between them, its screen toward the camera, held at its edge by TRAINER_G5's left mitten hand, the counter reading 1M. ON "
                 "SCREEN and CAMERA AXIS LOCK: TRAINER_G5 always on the left of the screen, HERO_V1 always on the right; nobody changes "
                 "seats."),
        shots=[
            "SHOT 1 (0.0-2.5s) — PUSH-IN from the two-shot to a CLOSE-UP on the phone screen: on it a tiny HERO_V1 drops into the sand again and again in the loop; the "
            "counter flips from 1M to 2M. Visible: the phone, TRAINER_G5's mitten hand, both characters at the sides.",
            "SHOT 2 (2.5-6.8s) — MEDIUM TWO-SHOT from the front: TRAINER_G5 (left) bounces on the bench with joy and shows the phone to "
            "HERO_V1 (right), who looks at it without moving. Visible: TRAINER_G5, HERO_V1.",
            "SHOT 3 (6.8-10.0s) — SLOW PUSH-IN CLOSE-UP on HERO_V1 from the front: he turns his giant head from the phone to the "
            "horizon, proud and completely serious, and the helmet slides down a little over one eye. Visible: HERO_V1.",
        ],
        lines=[("2.8-6.3", "TRAINER_G5", "ecstatic, fast", "Two million views, bro! You're content!"),
               ("7.6-8.9", "HERO_V1", "quiet, proud, deadpan", "I'm a soldier.")],
        final=("Close-up: HERO_V1 on the right half of the screen looking at the horizon in golden light, helmet crooked, "
               "serious." + END_HOLD),
        next_open=("night in the police station: a view over DETECTIVE_G7's shoulder and white fedora at a desk monitor that shows the same "
                   "paused video of HERO_V1 in his helmet; a cork board on the wall at screen-right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, frontal medium two-shot with a large dark phone #1E1E24 standing upright in the center, held at its edge by the simple mitten hand of the left character, its screen showing a small white figure in a green helmet dropping into sand and a "
               "large white counter reading 1M. On both sides of it, side by side on a wooden bench at golden hour #FFC27A: left "
               "TRAINER_G5, a pure-white #FFFFFF soft-3D figure with ONE white sweatband; right " + HERO_SHORT_HELMET + ". Green "
               "lawn behind. No other text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 15
        beat="Участъкът: детективът гледа видеото и закача снимката на героя на дъската. „The helmet guy.“ — „Him again.“",
        cast=["HERO_V1", "DETECTIVE_G7"],
        presence=("in the starting still — DETECTIVE_G7 is the only person physically in the room. HERO_V1 appears ONLY as a picture: in "
                  "the paused video on the monitor and in two printed photos; he never enters the room and never speaks. Nobody else "
                  "enters or leaves. No unannounced extra and no second main hero."),
        loc=STATION,
        state=("Later the same night at the police station. The detective meets HERO_V1's face for the second time. State carried in: he "
               "saw HERO_V1 outside the weapons shop and took notes; now HERO_V1's training video has two million views."),
        props=("The monitor shows a paused video frame of HERO_V1 in his olive-green helmet #556B2F sitting in the sand, no text or "
               "interface words. One photo of HERO_V1 waving in front of the brick shop in his helmet is already pinned on the cork "
               "board. A second glossy photo, HERO_V1 in his helmet at the archery range, lies on the desk among the papers under DETECTIVE_G7's right mitten hand; a red pin #D32F2F lies beside it."),
        light=("one warm desk lamp #FFCF8F from the right of the desk, cool blue-gray glow of the monitor on the detective, dark corners, low "
               "exposure, high contrast, cool-neutral white balance."),
        staging=("Over-the-shoulder medium shot from behind DETECTIVE_G7, who sits at the desk with his back to the camera, white fedora on, at screen-center; the monitor with the paused video in front of him at screen-left, the cork board with one "
                 "pinned photo on the wall at screen-right. ON SCREEN and CAMERA AXIS LOCK: the monitor always at the left of "
                 "the screen, the cork board always at the right of the screen."),
        shots=[
            "SHOT 1 (0.0-3.5s) — OVER-THE-SHOULDER MEDIUM, static: DETECTIVE_G7 sits completely still in front of the paused video, then "
            "leans slowly toward the monitor. Visible: DETECTIVE_G7 from behind, HERO_V1 on the monitor.",
            "SHOT 2 (3.5-6.0s) — CLOSE-UP on DETECTIVE_G7's face from beside the monitor, lit by its glow: no expression, eyes narrow a "
            "little. Visible: DETECTIVE_G7.",
            "SHOT 3 (6.0-10.0s) — MEDIUM at the cork board from the side: DETECTIVE_G7, now standing in front of it in profile, holds the second photo in his right mitten hand and presses it onto the cork next to the first one, and pins it with the red pin, then keeps "
            "his hand on it. Visible: DETECTIVE_G7, HERO_V1 in the two photos.",
        ],
        lines=[("3.9-5.1", "DETECTIVE_G7", "low, flat, tired", "The helmet guy."),
               ("7.9-8.9", "DETECTIVE_G7", "dry, heavy", "Him again.")],
        final=("Medium: DETECTIVE_G7 in profile at the cork board, right mitten hand on the freshly pinned photo; two photos of HERO_V1 "
               "in his helmet side by side." + END_HOLD),
        next_open=("a high-angle view straight down into a white bathtub filled to the edge with orange-labeled bean cans in a small "
                   "tiled bathroom, HERO_V1's two mitten hands placing one last can on top."),
        frame=("16:9 cinematic still, a frozen instant before any motion, over-the-shoulder shot in a dark police office at night, "
               "blue-gray walls #56626E, warm desk lamp #FFCF8F. Center, from behind, seated at a wooden desk: DETECTIVE_G7, a "
               "pure-white #FFFFFF soft-3D figure with ONE white fedora. On the monitor in front of him at the left, only as a paused "
               "picture: " + HERO_SHORT_HELMET + ", sitting in sand. Right: a cork board #B98A56 with one pinned photo of the same hero waving in the same green helmet in front of a brick shop. No text or watermarks. " + FRAME_END),
    ),
]

# ---------------------------------------------------------------- day 4 (25.12.2026): five clips in one room, the bathroom bunker
BUNKER = dict(
    desc=("realistic dimensional 3D small old apartment bathroom that HERO_V1 has turned into his private war bunker: sea-green wall "
          "tiles #7FA9A0 up to shoulder height with warm-gray plaster #CFC8BA above, small gray floor tiles #9BA3A1, one long white "
          "enamel bathtub #EEF0EC on four short white feet by the back wall, filled to the rim with hundreds of bean cans with orange "
          "labels #E07A2F, a small window with a wooden sill in the back wall above the tub completely covered with crinkled silver foil "
          "#C4C9CE, a white washing machine #E4E7E8 by the left wall at the foot end of the tub with the small old black "
          "tube TV #1A1A1A from his kitchen on top of it, a light wooden door #B98446 at the right, at the head end of the tub, his "
          "olive-green helmet #556B2F hanging on a brass hook beside that door, one bare warm bulb #FFD9A0 hanging from the ceiling. Nothing else "
          "is in the room; no legible signs. Places never change: washing machine and TV at the left of the screen, bathtub along the "
          "back, door at the right of the screen. Each shot shows only the part of the room its camera would really see."),
    palette=("wall tiles #7FA9A0, plaster #CFC8BA, floor #9BA3A1, bathtub #EEF0EC, bean-can labels orange #E07A2F, foil #C4C9CE, washing "
             "machine #E4E7E8, TV #1A1A1A, door #B98446, helmet olive #556B2F, bulb light #FFD9A0, wooden board #A0703F, laptop #2A2D33"),
)
SET_LOCK = ("SET LOCK, as important as the characters: two of the attached pictures show this bathroom. One is the starting frame with the "
            "character or characters. The other shows the SAME bathroom EMPTY and is used only for the set: copy its sea-green tiles, "
            "white bathtub full of orange-labeled bean cans, foil-covered window, white washing machine with the small black TV, wooden door "
            "and hanging helmet. Nothing in the room is redesigned, replaced, moved or added in any shot: no new window, door, lamp, mirror "
            "or furniture. The light is the light of the starting frame, not of the empty picture.")
SET_NIGHT = (" At night the room is only darker, never different: the window keeps its light brown wooden frame and sill, the tiles stay clean "
             "and sea-green, and there is no shower head, no pipe and no TV antenna.")  # added after clip 18 (25.12.2026)
SET_NIGHT_20 = (" At night the room is only darker, never different: the window keeps its light brown wooden frame and sill, and the walls around "
                "the tub are only clean sea-green tiles below and bare plaster above, completely empty.")  # after clip 19 grew taps on the wall
HERO_IN_TUB = ("HERO_V1 wears nothing: no helmet, no gas mask. He sits inside the bathtub at its head end, on top of the bean cans, sunk to "
               "his waist among them, his body toward the foot end of the tub. ")

CLIPS += [
    dict(  # ------------------------------------------------------------ 16
        beat="Банята става бункер: последната консерва влиза във ваната. „Four hundred cans. One bathtub.“ — „Bunker. Version one.“ Фолиото се отлепя само.",
        cast=["HERO_V1"], loc=BUNKER, set_lock=True,
        state=("A few days later at home. HERO_V1 has decided that training is not enough and builds a bunker in the only room he can "
               "spare. State carried in: he has quit his job, spent his savings on four hundred cans of beans, owns a helmet, a gas mask "
               "and a crossbow, his fall is a video with two million views, and a detective has pinned his photo on a cork board."),
        props=("HERO_V1 wears nothing: no helmet, no gas mask; the helmet hangs on its hook by the door. He holds the last bean can in both "
               "mitten hands. The bathtub is full to the rim, the cans stacked in a low neat mound. The TV is off. The foil covers the whole "
               "window at the start."),
        light=("one bare warm ceiling bulb #FFD9A0 as key light from above, soft silver glints from the foil, soft shadows, medium-low "
               "exposure, medium contrast, warm-neutral white balance; only in the last shot one thin strip of pale daylight #EAF2F8 "
               "enters beside the foil."),
        staging=("High-angle three-quarter view from near the ceiling at the front left corner of the room, looking down: the bathtub full of "
                 "orange-labeled cans runs diagonally across the middle; HERO_V1 stands on the floor at the right end of the tub, turned toward "
                 "the camera in three-quarter view, both eyes visible, looking down at the cans and bending a little over the rim, his mitten "
                 "hands holding the last can on the edge of the pile. ON SCREEN: the TV on the washing machine cut by the lower left corner, "
                 "bathtub in the center, HERO_V1 at the right, the closed door at the right edge beside him."),
        shots=[
            "SHOT 1 (0.0-3.4s) — HIGH ANGLE, very slow push-in: HERO_V1 sets the last can on top of the pile with great care; it wobbles, he "
            "holds one mitten hand over it until it stands still. Visible: HERO_V1.",
            "SHOT 2 (3.4-10.0s) — EYE-LEVEL MEDIUM-WIDE from the front, static, the foil window above the tub between the pile and HERO_V1: he "
            "takes one small step back, lets his arms hang and looks over his work like a proud general. After his line, at about 7.0s, the "
            "upper corner of the foil slowly peels off the window by itself and folds down; a thin strip of daylight falls across his face. He "
            "does not move; only his eyes go to the foil. Visible: HERO_V1.",
        ],
        lines=[("0.8-3.1", "HERO_V1", "calm, counting his treasure", "Four hundred cans. One bathtub."),
               ("4.3-6.2", "HERO_V1", "proud, solemn, deadpan", "Bunker. Version one.")],
        final=("Eye-level medium-wide: HERO_V1 standing still at the right of the full bathtub, a strip of daylight across his calm face, the "
               "foil corner hanging down." + END_HOLD),
        next_open=("that evening, an eye-level view from the front left of the same bathroom: HERO_V1 now sits inside the bathtub on top of the "
                   "bean cans, and GRANDPA_G6 stands in the open doorway at the right of the screen, one mitten hand on the door."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME bathroom as the attached empty-room picture, high-angle "
               "three-quarter view from near the ceiling at the front left, warm bulb light #FFD9A0. A white bathtub filled to the rim with "
               "orange-labeled bean cans #E07A2F runs diagonally across the middle, foil-covered window above it, the black TV on the washing "
               "machine cut by the lower left corner. Right, standing at the end of the tub beside the closed door: " +
               HERO_SHORT + ", three-quarter view with both eyes visible, bending over the rim, his mitten hands holding one last can on the "
               "pile. Nobody else. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 17
        beat="Ветеранът на прага: „Son, what are you doing?“ — „Surviving.“ — „In the bathroom?“",
        cast=["HERO_V1", "GRANDPA_G6"], loc=BUNKER, set_lock=True,
        state=("The same evening. The neighbor from across the hall has heard cans rolling for hours and looks in; it is the first time we "
               "meet him, and the first person who asks HERO_V1 a real question. State carried in: the bathtub is full of four hundred cans "
               "and the foil is back in place over the whole window."),
        props=("HERO_V1 wears nothing: no helmet, no gas mask. He sits inside the bathtub at the left of the screen on top of the bean cans, sunk to "
               "his waist among them, and holds one bean can in both mitten hands. The wooden door now stands wide open. GRANDPA_G6 stands in the "
               "doorway with one mitten hand on the edge of the open door; the hallway behind him is plain and warm. The washing machine, the TV "
               "and the hanging helmet are outside the picture in every shot of this clip."),
        light=("one bare warm ceiling bulb #FFD9A0 from above, a soft warm hallway glow #F3C98B behind GRANDPA_G6, soft shadows, medium-low "
               "exposure, medium contrast, warm white balance."),
        staging=("Eye-level medium-wide view from the front of the room: HERO_V1 is large in the bathtub at the left of the frame, his body and face "
                 "turned toward the right of the screen in three-quarter view; GRANDPA_G6 stands farther back in the open doorway, turned "
                 "three-quarter toward HERO_V1 and looking at him. The foil window is between them on the back wall. Both faces are fully "
                 "visible, with clear space between the two bodies. ON SCREEN "
                 "and CAMERA AXIS LOCK: HERO_V1 always on the left of the screen in the tub, GRANDPA_G6 always on the right in the doorway; "
                 "nobody changes place."),
        shots=[
            "SHOT 1 (0.0-3.8s) — MEDIUM-WIDE TWO-SHOT, static: HERO_V1 carefully puts his can on the pile; GRANDPA_G6 watches from the doorway "
            "and asks. HERO_V1 freezes with his mouth closed. Visible: HERO_V1, GRANDPA_G6.",
            "SHOT 2 (3.8-6.6s) — MEDIUM on HERO_V1 from the same side, slow push-in: he raises his eyes from the cans to the doorway and answers "
            "as if it were obvious. GRANDPA_G6 stays soft-focus in the doorway, mouth closed. Visible: HERO_V1, GRANDPA_G6 in the background.",
            "SHOT 3 (6.6-10.0s) — MEDIUM-WIDE TWO-SHOT from the same side: GRANDPA_G6 looks slowly along the whole bathtub, up to the foil and "
            "back, then asks softly; HERO_V1 lowers his eyes to the beans around him and says nothing. Visible: HERO_V1, GRANDPA_G6.",
        ],
        lines=[("0.9-3.0", "GRANDPA_G6", "gentle, puzzled, slow", "Son, what are you doing?"),
               ("4.6-5.7", "HERO_V1", "completely serious, deadpan", "Surviving."),
               ("7.4-8.8", "GRANDPA_G6", "soft, dry, kind", "In the bathroom?")],
        final=("Medium-wide two-shot: HERO_V1 at the left, sitting among the bean cans with lowered eyes; GRANDPA_G6 at the right in the doorway, "
               "one hand on the door, looking at him kindly." + END_HOLD),
        next_open=("late at night, a low view at the height of the bathtub rim: the small black TV in the left foreground shows a glowing luxury "
                   "underground bunker with a swimming pool; HERO_V1 sits in the bathtub full of cans at the right, lit by the screen."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME bathroom as the attached empty-room picture, eye-level "
               "medium-wide from the front, warm bulb light #FFD9A0. Left, large: " + HERO_SHORT + ", sitting up to his waist among orange-labeled "
               "bean cans #E07A2F inside the white bathtub, turned to the right in three-quarter view, both eyes visible, one can in both hands. Right, "
               "farther back in the open doorway with one hand on the door: GRANDPA_G6 exactly as on his saved picture, the same smooth white #FFFFFF "
               "toy-like figure, slightly shorter, ONE large round white medal on a wide ribbon on the chest. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 18
        beat="Реклама по телевизора: бункер с басейн за $8 милиона. „Eight million dollars. With a pool.“ — „They get a pool. I get a bathtub with beans.“",
        cast=["HERO_V1"], loc=BUNKER, set_lock=True,
        state=("Late the same night. The TV that started everything now sells the solution, but only to other people. State carried in: the "
               "old neighbor has just asked him why he is surviving in a bathroom; HERO_V1 had no answer."),
        props=(HERO_IN_TUB + "One mitten hand rests on the cans, the other on the rim of the tub. The TV on the washing machine is on and plays a silent luxury "
               "commercial: a huge elegant underground bunker with a glowing turquoise swimming pool #2FA7B8, palm trees, golden lamps "
               "#F2C063 and no people at all; over the pool one large white price that reads exactly $8M and no other text."),
        light=("dark night room; the turquoise and gold glow of the TV #2FA7B8 is the key light from the left on HERO_V1's face, the ceiling bulb "
               "is off, faint silver glints from the foil, low exposure, medium-high contrast, cool white balance."),
        staging=("Low view from the front at the height of the bathtub rim: the small black TV on the washing machine is large in the left "
                 "foreground, turned three-quarter to the camera so that its picture is clearly readable; HERO_V1 sits in the bathtub at the right, "
                 "facing the TV, his face in three-quarter view with both eyes visible, the foil window behind him. The door and the helmet are "
                 "outside the picture. ON SCREEN and CAMERA AXIS LOCK: TV always at the left of the screen, HERO_V1 "
                 "always at the right."),
        shots=[
            "SHOT 1 (0.0-3.4s) — LOW MEDIUM-WIDE, static: the commercial glides slowly over the turquoise pool; HERO_V1 stares at it without "
            "blinking and reads the price aloud. Visible: the TV, HERO_V1.",
            "SHOT 2 (3.4-7.5s) — MEDIUM on HERO_V1 from the same side, slow push-in, TV glow moving on his face: he looks at the TV, then slowly "
            "down at the cans around him. Visible: HERO_V1.",
            "SHOT 3 (7.5-10.0s) — LOW MEDIUM-WIDE as in shot 1: he leans back against the end of the tub and lays both arms along the rims, "
            "exactly like a rich guest in a pool; one can rolls slowly down the pile and stops against his chest. He keeps his dignity. "
            "Visible: the TV, HERO_V1.",
        ],
        lines=[("0.7-3.0", "HERO_V1", "quiet, impressed", "Eight million dollars. With a pool."),
               ("3.8-7.3", "HERO_V1", "flat, dry, a little hurt", "They get a pool. I get a bathtub with beans.")],
        final=("Low medium-wide: the pool glowing on the TV at the left; HERO_V1 at the right leaning back among the bean cans, arms on the "
               "rims, like in a pool." + END_HOLD),
        next_open=("later that night, a close view over HERO_V1's shoulder: a laptop on a wooden board across the bathtub shows BUNKERBRO_G8 "
                   "talking straight to the viewer beside a price that reads $499."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME bathroom as the attached empty-room picture but dark at "
               "night, low front view at bathtub-rim height. Left foreground, sharp: a small old black tube TV #1A1A1A on a white washing "
               "machine, its screen glowing with a luxury underground bunker with a turquoise swimming pool #2FA7B8, palms and golden lamps, "
               "one large white price $8M. Right: " + HERO_SHORT + ", sitting up to his waist among orange-labeled bean cans #E07A2F in the "
               "bathtub, facing the TV, three-quarter view, both eyes visible, lit turquoise by the screen. No other text. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 19
        beat="Курс за оцеляване за $499 с NFT на бункер. „I have five hundred left. It's a sign.“ Плаща.",
        cast=["HERO_V1", "BUNKERBRO_G8"], loc=BUNKER, set_lock=True, set_extra=SET_NIGHT,
        presence=("in the starting still — HERO_V1 is the only person physically in the room. BUNKERBRO_G8 appears ONLY as a video inside the "
                  "laptop screen; he never leaves the screen. Nobody else enters or leaves. No unannounced extra and no second main hero."),
        state=("Later the same night. HERO_V1 cannot afford the bunker with the pool, so the internet offers him something for people like him. "
               "State carried in: he has no job, no savings and exactly five hundred dollars left."),
        props=(HERO_IN_TUB + "A wooden board #A0703F lies across both rims of the tub in front of him with an open dark laptop #2A2D33 on it. The "
               "laptop shows one plain white web page: a video of BUNKERBRO_G8 from the chest up in front of a raw concrete wall #6B7076 with one "
               "amber lamp #E8A33D, under it one large black price that reads exactly $499 and one blank orange button #E07A2F; no other text. "
               "The washing machine and the TV are outside the picture."),
        light=("dark night room; the soft white glow of the laptop #EAF0F2 is the key light on HERO_V1 from the front, the ceiling bulb is off, "
               "low exposure, medium-high contrast, cool-neutral white balance."),
        staging=("Over-the-shoulder view from behind HERO_V1: his whole round head and his back are at the right of the frame, seen only from behind; "
                 "the back of his head is one perfectly smooth, empty white ball. The laptop on the wooden board is sharp at the left of center, "
                 "BUNKERBRO_G8 on it facing the viewer; orange cans around the board, the foil window and the door dark in the background. ON "
                 "SCREEN: HERO_V1 at the right, the laptop at the left."),
        shots=[
            "SHOT 1 (0.0-5.3s) — OVER-THE-SHOULDER CLOSE on the laptop, very slow push-in: BUNKERBRO_G8 points one mitten hand straight at the "
            "viewer and talks; HERO_V1 listens with a closed mouth, not moving. Visible: BUNKERBRO_G8 on the laptop, HERO_V1 from behind.",
            "SHOT 2 (5.3-8.5s) — MEDIUM on HERO_V1 from the front over the back of the laptop lid: his face is lit by the screen; he thinks, tilts "
            "his giant head slightly and speaks. Visible: HERO_V1, the back of the laptop.",
            "SHOT 3 (8.5-10.0s) — CLOSE on the laptop from above: HERO_V1's right mitten hand presses the trackpad once; the orange button turns "
            "into one big green check mark #34C759. Visible: the laptop, HERO_V1's right hand and arm.",
        ],
        lines=[("0.4-5.0", "BUNKERBRO_G8", "intense half-whisper, slow, selling",
                "Survival course. Four hundred ninety-nine dollars. Free bunker NFT included."),
               ("5.7-8.4", "HERO_V1", "thoughtful, then certain, deadpan", "I have five hundred left. It's a sign.")],
        final=("Close from above: the laptop on the board with the big green check mark, HERO_V1's right mitten hand resting on the trackpad, "
               "orange cans around." + END_HOLD),
        next_open=("a moment later, a frontal close-up that is filled by the laptop screen: BUNKERBRO_G8 leans toward the viewer to begin lesson "
                   "one; HERO_V1's two mitten hands rest at the lower left and lower right edges of the frame."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME bathroom as the attached empty-room picture, dark at night, "
               "over-the-shoulder view. Right, only from behind: " + HERO_SHORT + ", sitting in the bathtub among "
               "orange-labeled bean cans #E07A2F, the back of his head one smooth empty white ball. Center-left, sharp: an open dark laptop on a "
               "wooden board across the tub, on its white page a video of BUNKERBRO_G8 exactly as on his saved picture, a smooth white #FFFFFF "
               "toy-like figure with ONE big white tactical backpack, pointing at the viewer before a concrete wall, under it one black price "
               "$499 and one blank orange button. No other text. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 20
        beat="Урок 1: „Welcome, survivor. Lesson one: buy my second course.“ Героят бавно затваря лаптопа.",
        cast=["HERO_V1", "BUNKERBRO_G8"], loc=BUNKER, set_lock=True, set_extra=SET_NIGHT_20,
        presence=("in the starting still — HERO_V1 is the only person physically in the room, seen first only by his two mitten hands. "
                  "BUNKERBRO_G8 appears ONLY as a video inside the laptop screen; he never leaves the screen. Nobody else enters or leaves. No "
                  "unannounced extra and no second main hero."),
        state=("One minute later. HERO_V1 has paid $499 and starts the course that will save his life. State carried in: he owns one dollar, four "
               "hundred cans of beans and a picture of a bunker."),
        props=(HERO_IN_TUB + "The open laptop #2A2D33 stands on the wooden board #A0703F across the tub; both his mitten hands rest on the front "
               "corners of the laptop. The laptop shows a full-screen video of BUNKERBRO_G8 from the chest up in front of the concrete wall "
               "#6B7076 with one amber lamp #E8A33D; no text, no name, no caption, no price, no button. The TV is off."),
        light=("dark night room; the soft amber-gray glow of the laptop #D9CDB8 is the only key light, the ceiling bulb is off, low exposure, "
               "medium-high contrast, warm-neutral white balance; when the lid closes the glow disappears and only a weak cool night glint "
               "from the foil #C4C9CE remains, all shapes still readable."),
        staging=("Frontal close-up from HERO_V1's point of view: the open laptop fills the middle of the frame, BUNKERBRO_G8 large in its screen facing "
                 "the viewer, the foil window dark above it; HERO_V1's two simple white mitten hands, one smooth round shape with one thumb each, "
                 "rest on the front corners of the laptop at the lower left and lower right. ON "
                 "SCREEN: BUNKERBRO_G8 at the center inside the laptop. In shots 2 and 3 the camera is at the front of the room: laptop at the "
                 "left, HERO_V1 at the right."),
        shots=[
            "SHOT 1 (0.0-4.8s) — FRONTAL CLOSE-UP on the laptop screen, static: BUNKERBRO_G8 leans toward the viewer, nods slowly and says his "
            "line, then keeps looking at the viewer with a closed flat mouth. Visible: BUNKERBRO_G8 on the laptop, HERO_V1's two mitten hands.",
            "SHOT 2 (4.8-7.4s) — MEDIUM on HERO_V1 from the front of the room, static: he sits among the cans, lit by the laptop, and stares at it. "
            "Nothing moves except one slow blink. Mouth closed. Visible: HERO_V1, the laptop from the side.",
            "SHOT 3 (7.4-10.0s) — same camera, no cut in position: his left mitten hand reaches to the top of the lid and closes the laptop very "
            "slowly; the glow leaves his face; he stays sitting in the half-dark, looking straight ahead. Mouth closed. Visible: HERO_V1, the "
            "closed laptop.",
        ],
        lines=[("0.6-4.5", "BUNKERBRO_G8", "intense half-whisper, warm and confident", "Welcome, survivor. Lesson one: buy my second course.")],
        final=("Medium: HERO_V1 at the right in the half-dark bathtub full of cans, his left mitten hand on the closed laptop, eyes straight "
               "ahead." + END_HOLD),
        next_open=("the next windy morning on HERO_V1's small balcony high above the city: a large blue water-supply map lies unfolded over the "
                   "railing, held by two bean cans; HERO_V1 stands beside it holding a small gray drone up in both mitten hands."),
        frame=("16:9 cinematic still, a frozen instant before any motion, frontal close-up from the viewer's own seat in a dark bathtub full of "
               "orange-labeled bean cans #E07A2F: an open dark laptop #2A2D33 on a wooden board fills the middle of the picture. On its screen, chest up, "
               "facing the viewer: BUNKERBRO_G8 exactly as on his saved picture, a smooth white #FFFFFF toy-like figure with ONE big white tactical "
               "backpack, before a raw concrete wall with one amber lamp. At the lower left and right two simple smooth white mitten hands of "
               "the main character, one round shape with one thumb each, rest on the front corners of the laptop. No text, price or watermarks. " + FRAME_END),
    ),
]

# ---------------------------------------------------------------- day 5 (25.12.2026): clips 21-25, no new characters
GASMASK_ON = ("HERO_V1 WEARS the black rubber gas mask #1E1E1E from the weapons shop (story prop approved by the user) and nothing else, no helmet: "
              "it covers the front of his enormous round white head from just above the eyes to the chin, with two large round clear lenses through "
              "which both his oval eyes are plainly visible, one short round dark-olive filter #4F5630 at the lower front, and two thin black straps around the smooth white head; his "
              "head stays exactly as big, round and white as always. His mouth is hidden behind the mask, so his words are shown only by tiny nods "
              "of the head, and his voice sounds clear and close.")
HELMET_FACE = " In this clip HERO_V1 also wears his olive-green helmet; it is the only extra thing on any character."
MASK_FACE = " In this clip HERO_V1 also wears his black gas mask; it is the only extra thing on any character."
BALCONY = dict(
    desc=("realistic dimensional 3D small city-apartment balcony on a high floor on a bright windy morning: a solid chest-high parapet of pale "
          "gray concrete #B7B2A8 with a flat top as wide as a shelf, a floor of small terracotta tiles #A8644A, one clay pot with a dry little "
          "plant in the right corner beside a smooth pale wall, and behind the parapet the open sky #BFD3DF with fast small clouds and a wide view over the rooftops #8C8F94 "
          "of the city far below; no legible signs or words anywhere. A large unfolded paper map of the city's water supply lies over the flat top of the "
          "parapet and hangs down on the inner side: light-blue paper #8FCBE8 with darker blue lines and round basins #2F6DB5, no words on it, "
          "held in place by two bean cans with orange labels #E07A2F. Places never change: the parapet runs across the back of the picture, the "
          "map lies on it at the left of the screen, HERO_V1 stands at the right of the screen."),
    palette=("concrete #B7B2A8, floor tiles #A8644A, sky #BFD3DF, rooftops #8C8F94, map paper light blue #8FCBE8 and map lines #2F6DB5, bean-can "
             "labels orange #E07A2F, drone dark gray #5A5F65, controller black #1E1E24, helmet olive #556B2F, basin water turquoise #3BA7B5"),
)
GARDEN_STORE = dict(
    desc=("realistic dimensional 3D large bright garden store in the late morning: smooth gray concrete floor #A9A59B, tall green metal racks "
          "#4C7A4A with terracotta pots #C0673E, and rows of green seedlings, daylight #F1F4EE through a glass roof with gray steel beams, one white-gray self-checkout post "
          "#D9DDDE with a blank touch screen that shows only one big green button #34C759 and one big gray button, a small card reader "
          "beside it, and one round black security camera #1C1C1E with a tiny red light on a steel beam under the roof; no legible signs, prices or words anywhere. Places "
          "never change: the self-checkout post stands at the left of the screen, HERO_V1 and his flat metal cart at the right."),
    palette=("floor #A9A59B, racks green #4C7A4A, terracotta #C0673E, leaves #5E8C4A, daylight #F1F4EE, checkout post #D9DDDE, button green "
             "#34C759, flat cart metal #8C9196, fuel cans red #D32F2F, sacks cream #E9DFC7 with green leaf #4A8C3F, camera #1C1C1E, phone #1E1E24"),
)
STATION_SIDE = dict(
    desc=("realistic dimensional 3D police detective's office corner at night, the same office as before: blue-gray walls #56626E, a worn wooden "
          "desk #6E5138 with one bulky black computer monitor #1C1C1E, a black metal desk lamp #2B2B2B with warm light #FFCF8F, a plain mug, stacks of "
          "folders and blank papers, gray metal filing cabinets #5A6066, a night window with dark blinds #2E3640 behind the monitor and a brown cork board #8A6440 with the edge of one pinned photo behind DETECTIVE_G7; no legible signs or words "
          "anywhere. This time the room is seen from the other side of the desk, so the detective's face is visible. "
          "Places never change: the monitor stands at the left of the screen, the lamp in the middle, DETECTIVE_G7 is behind the desk at the right."),
    palette=("walls #56626E, desk #6E5138, monitor #1C1C1E, lamp metal #2B2B2B, lamp light #FFCF8F, cabinets #5A6066, icon gray #8A8F94, alarm red "
             "#D32F2F, blinds #2E3640, cork board #8A6440, folders #B79A63"),
)
HALLWAY = dict(
    desc=("realistic dimensional 3D narrow hallway of an old apartment building at night: plain warm beige walls #D9C3A0, dark wooden baseboards "
          "#5B4030, a brown wooden floor #8A6B52 with one long plain beige carpet runner #B8A483, one round ceiling lamp with warm light #FFD9A0, wooden apartment doors "
          "#8A5A34 in both side walls and one pale closed door at the far end; everything clean and tidy; no numbers, no legible "
          "signs or words anywhere. Places never change: HERO_V1's door is in the left wall near the camera, GRANDPA_G6's door is in the right "
          "wall farther back."),
    palette=("walls #D9C3A0, baseboards #5B4030, floor #8A6B52, carpet runner #B8A483, doors #8A5A34, lamp light #FFD9A0, gas mask black #1E1E1E and filter olive #4F5630"),
)

CLIPS += [
    dict(  # ------------------------------------------------------------ 21
        beat="Балконът: картата на водопровода е разгърната на парапета, героят праща дрона на разузнаване. „Scout one. Go find the enemy.“ Вятърът го отнася. „Wrong way. Unless it knows something.“",
        cast=["HERO_V1"], loc=BALCONY, face_extra=HELMET_FACE,
        set_text=("SET LOCK: one attached picture is the starting frame with HERO_V1. Another shows the SAME balcony EMPTY and is used only for the "
                  "set: copy its concrete parapet, floor, map with the two bean cans and view over the city. There is only one balcony, one parapet and one "
                  "map; nothing is redesigned, doubled, moved or added in any shot."),
        state=("The next windy morning. The survival course taught HERO_V1 nothing, so he starts his own military reconnaissance. State carried in: "
               "the bathroom is a bunker full of beans, he has one dollar left, and weeks ago, before the money ran out, he also bought a small drone "
               "and got a free paper map of the city's water supply so that he would know where the water is."),
        props=(HELMET_STILL_ON + " A small flat black controller #1E1E24 with two small sticks is in his left rounded hand at the start and never leaves his "
               "hands. One small dark-gray drone #5A5F65 with four rotors stands on the flat top of the parapet between the map and HERO_V1. "
               "There is exactly one drone, one controller and one map."),
        light=("bright cool morning daylight #EEF3F6 from the upper left, thin fast clouds, soft shadows, medium-bright exposure, medium contrast, "
               "neutral-cool white balance."),
        staging=("Eye-level medium-wide view from the inner corner of the balcony: the parapet runs across the back of the picture; the blue map with the "
                 "two bean cans is on it at the left, the drone stands on it in the middle, HERO_V1 stands at the right, turned three-quarter toward "
                 "the drone and the camera, both eyes visible, the controller in his left rounded hand, his right rounded hand raised to the edge of his helmet "
                 "in a small salute. ON SCREEN and CAMERA AXIS LOCK: map at the left, drone in the middle, HERO_V1 at the right; the camera "
                 "always stays inside the balcony on this same side."),
        shots=[
            "SHOT 1 (0.0-3.5s) — MEDIUM-WIDE, static: HERO_V1 salutes the drone and gives the order; the four rotors start to spin and the drone "
            "rises slowly until it hovers above the parapet. Visible: HERO_V1, the drone.",
            "SHOT 2 (3.5-6.6s) — WIDER view from the same corner: a strong gust comes from the left; the map flaps under its two cans; the drone is "
            "carried sideways past HERO_V1's side of the picture and away over the rooftops to the right, smaller and smaller. HERO_V1, both hands on the controller, "
            "leans with his whole body to the left, as if that could help. Mouth closed. Visible: HERO_V1, the drone.",
            "SHOT 3 (6.6-10.0s) — MEDIUM on HERO_V1 from the same side, static: he slowly stands straight again, looks after the drone toward the right "
            "of the screen and speaks; then he keeps looking, one corner of the map still flapping. Visible: HERO_V1.",
        ],
        lines=[("0.7-2.9", "HERO_V1", "quiet commander, completely serious", "Scout one. Go find the enemy."),
               ("7.0-9.2", "HERO_V1", "flat, then thoughtful, deadpan", "Wrong way. Unless it knows something.")],
        final=("Medium: HERO_V1 in his helmet at the right of the screen, the controller in his rounded hands, looking into the empty sky after "
               "the drone." + END_HOLD),
        next_open=("a minute later on the same balcony, a high three-quarter close view: HERO_V1 holds the controller flat in both rounded hands, its screen now "
                   "shows the drone's picture of two round turquoise water basins seen from the air."),
        frame=("16:9 cinematic still, a frozen instant before any motion, on the SAME balcony as the attached empty-balcony picture, eye-level medium-wide "
               "from its inner corner, bright windy morning. A solid pale concrete parapet runs across the back, wide city view behind it. Left: a light-blue "
               "paper map #8FCBE8 with blue lines spread over the parapet, held by two orange-labeled bean cans. Middle: one small dark-gray "
               "drone standing on the parapet. Right: " + HERO_SHORT_HELMET + ", three-quarter view with both eyes visible, a black controller in his left "
               "rounded hand, his right rounded hand saluting at the edge of the helmet. Nobody else. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 22
        beat="Екранът на дистанционното: „Finally. A pool.“ — „Wait. That's the city's water.“ — „Come back. Come back!“ Охранителната камера на пречиствателната станция се обръща към дрона.",
        cast=["HERO_V1"], loc=BALCONY, face_extra=HELMET_FACE,
        set_text=("SET LOCK: in shots 1 and 2 everything happens in the same corner of the same balcony as in the starting frame: the concrete parapet, the blue "
                  "map with its two bean cans, the terracotta floor and a little of the city rooftops, nothing else. Shot 3 is the full picture from the flying drone."),
        state=("One minute later. The wind has carried the drone across the whole city, straight to the one place it should never film. State carried in: "
               "HERO_V1 still stands on the balcony with the controller; the drone no longer obeys him."),
        props=(HELMET_STILL_ON + " He holds the black controller #1E1E24 flat in front of his chest in both rounded hands; it has one wide bright glowing screen and "
               "two small round sticks. The screen shows the live picture from the drone, very high above the city's water station: two big round turquoise water basins #3BA7B5 "
               "side by side on green lawn, a few tiny gray flat roofs, a thin gray road and tiny trees; no words, no numbers, no icons. On the blue map "
               "beside him the same two circles are drawn."),
        light=("bright cool morning daylight #EEF3F6 from the upper left, soft shadows, medium-bright exposure, medium contrast, neutral-cool white "
               "balance; the screen is bright and clearly readable."),
        staging=("High three-quarter close view, the camera a little above HERO_V1's head height at the front left, looking down: the controller with its "
                 "bright screen is large in the lower left foreground, tilted toward the camera; HERO_V1's face under the helmet is large at the right, looking down at the screen, "
                 "three-quarter view with both eyes visible; a piece of the blue map on the parapet is behind him. ON SCREEN and CAMERA AXIS "
                 "LOCK: controller screen at the lower left, HERO_V1's face at the right."),
        shots=[
            "SHOT 1 (0.0-3.3s) — HIGH THREE-QUARTER CLOSE, static: the picture of the two turquoise basins drifts slowly on the screen; HERO_V1 watches them and is "
            "happy for a moment. Visible: HERO_V1, the controller.",
            "SHOT 2 (3.3-8.2s) — MEDIUM on HERO_V1 from the same side: he looks from the screen to the two circles on the map beside him and back to "
            "the screen; he understands; he pushes both sticks again and again and calls into the controller. Visible: HERO_V1, the controller, the map.",
            "SHOT 3 (8.2-10.0s) — FULL PICTURE FROM THE DRONE, nobody in it: the two round basins below, and in front a white security camera on "
            "a pole that slowly turns and looks straight into the lens. Then nothing moves. Silent.",
        ],
        lines=[("0.8-2.2", "HERO_V1", "quiet, pleased, deadpan", "Finally. A pool."),
               ("3.9-5.7", "HERO_V1", "slowly understanding", "Wait. That's the city's water."),
               ("6.2-7.7", "HERO_V1", "worried, calling a little louder, never shouting", "Come back. Come back!")],
        final=("The drone's picture: the white security camera on its pole looks straight into the lens, the turquoise basins behind it." + END_HOLD),
        next_open=("later that morning in a big bright garden store, a low view beside a self-checkout post: HERO_V1, now without his helmet, stands at the "
                   "right with a flat metal cart that carries red fuel cans and cream sacks."),
        frame=("16:9 cinematic still, a frozen instant before any motion, on the SAME balcony and with the SAME character as in the attached picture, high "
               "three-quarter close view looking down from the front left. Large in the lower left foreground: a black controller with two small sticks and one "
               "wide softly glowing screen that shows a drone view from very high above: two round turquoise water basins #3BA7B5 on green grass with tiny gray roofs and trees. Right, holding it in both rounded "
               "hands and looking down at it: " + HERO_SHORT_HELMET + ", three-quarter view with both eyes visible. Behind him a piece of a light-blue "
               "paper map on a concrete parapet and a little of the city. Nobody else. No text or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 23
        beat="Магазинът за градината, каса на самообслужване: „Gas for the generator. Fertilizer for the victory garden.“ — „Pay later. If there is a later.“ Маха приятелски на охранителната камера.",
        cast=["HERO_V1"], loc=GARDEN_STORE,
        state=("Later the same morning. HERO_V1 prepares for the time after the war: light and vegetables. Every single thing he buys is innocent; "
               "together they look terrible. State carried in: he has one dollar left, his drone is lost over the city's water station and a camera "
               "there has seen it."),
        props=("HERO_V1 wears nothing: no helmet, no gas mask. In front of him stands a flat metal cart #8C9196 with a tight group of four plain red plastic fuel cans "
               "#D32F2F and a neat pile of cream sacks of plant food #E9DFC7 with one printed green leaf #4A8C3F and no words. He "
               "holds his dark phone #1E1E24 in the rounded hand nearer to the checkout post. His other rounded hand is free."),
        light=("bright soft daylight #F1F4EE through the glass roof, soft shadows, medium-bright exposure, low-medium contrast, neutral white balance; "
               "the same light in the last shot."),
        staging=("Low medium-wide view at cart height from the front: the self-checkout post with its blank screen stands at the left, turned three-quarter "
                 "to the camera; HERO_V1 stands behind the handle of his flat cart at the right, his body and face in three-quarter view toward the post, both eyes visible; the red "
                 "cans and the sacks are clearly readable between them. ON SCREEN and CAMERA AXIS LOCK: checkout post at the left, cart in "
                 "the middle, HERO_V1 at the right."),
        shots=[
            "SHOT 1 (0.0-4.7s) — LOW MEDIUM-WIDE, static: HERO_V1 politely explains his shopping to the machine; he pats the nearest red can, then the "
            "top sack. The screen does not react. Visible: HERO_V1, the cart, the checkout post.",
            "SHOT 2 (4.7-7.9s) — MEDIUM on HERO_V1 and the post from the same side: he reads the screen, thinks for a moment, speaks, and touches his "
            "phone to the card reader; the green button lights up. Visible: HERO_V1, the checkout post.",
            "SHOT 3 (7.9-10.0s) — HIGH ANGLE from the ceiling security camera, wide and completely still: HERO_V1 beside his cart notices the camera, looks straight up into it and "
            "waves his free rounded hand like a friendly neighbor. Mouth closed. Visible: HERO_V1, the cart.",
        ],
        lines=[("0.6-4.2", "HERO_V1", "polite, explaining, completely sincere", "Gas for the generator. Fertilizer for the victory garden."),
               ("5.1-7.5", "HERO_V1", "reading, a small pause, dry", "Pay later. If there is a later.")],
        final=("High angle from the security camera: HERO_V1 beside the cart with the red cans and the sacks, looking up into the lens, his free rounded "
               "hand raised in a friendly wave." + END_HOLD),
        next_open=("that night in the police station, a low view from the end of the desk: a bulky monitor at the left shows exactly this picture of the waving "
                   "HERO_V1 with six gray icons around it; DETECTIVE_G7 sits behind the desk at the right, lit by the screen."),
        frame=("16:9 cinematic still, a frozen instant before any motion, low medium-wide view at cart height in a large bright garden store with green racks, "
               "terracotta pots and seedlings, daylight through a glass roof. Left: a white-gray self-checkout post with a blank screen that shows only one green and "
               "one gray button. Middle: a flat metal cart with a group of plain red plastic fuel cans and a pile of cream sacks with one printed green "
               "leaf. Right, standing behind the cart: " + HERO_SHORT + ", three-quarter view toward the post with both eyes visible, a dark phone in the "
               "rounded hand nearer to the post. Nobody else. No text, prices or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 24
        beat="Участъкът, нощ: иконите на покупките светват в червено около снимката на героя, който маха. „Fuel. Fertilizer. A drone over the water plant.“ — „Get the car.“ Детективът смъква федората над очите.",
        cast=["HERO_V1", "DETECTIVE_G7"], loc=STATION_SIDE,
        presence=("in the starting still — DETECTIVE_G7 is the only person physically in the room. HERO_V1 appears ONLY as a small still photo on the monitor; "
                  "he never moves, never leaves the screen and never speaks. Nobody else enters or leaves. No unannounced extra and no second main hero."),
        state=("The same night. The computer has put HERO_V1's shopping together, and it does not know what a joke is. The danger becomes real. State carried in: "
               "DETECTIVE_G7 already has two photos of the helmet guy on his cork board; today a drone was filmed over the city's water station "
               "and this man bought fuel and fertilizer."),
        props=("The dark monitor shows one still photo in the middle: HERO_V1 without a helmet behind a flat cart with red fuel cans and cream sacks, seen from "
               "above, waving at the camera. Beside the photo are six simple flat picture icons, three on its left (a bean can, a crossbow, a drone) and three on its right "
               "(a fuel can, a sack with a leaf, a folded map); all six are gray at the start; no words, letters or numbers. DETECTIVE_G7's white fedora sits on his head, pushed a little "
               "back; both his rounded hands lie flat on the desk."),
        light=("dark office at night; the cool gray glow of the monitor on DETECTIVE_G7's face that turns red #D32F2F step by step with the icons, one warm desk "
               "lamp #FFCF8F between them, low exposure, high contrast, cool-neutral white balance; the red is only light, his body stays white."),
        staging=("Low view from the end of the desk at desk height: the bulky monitor is large in the left foreground, turned three-quarter to the camera so that its "
                 "picture is clearly readable; DETECTIVE_G7 sits behind the desk at the right, facing the monitor, his face in three-quarter view with both eyes "
                 "visible. ON SCREEN and CAMERA AXIS LOCK: monitor always at the left, DETECTIVE_G7 always at the right."),
        shots=[
            "SHOT 1 (0.0-3.2s) — LOW MEDIUM-WIDE, static: the six gray icons turn red one after the other around the photo of the waving hero; DETECTIVE_G7 does "
            "not move, mouth closed. Visible: DETECTIVE_G7, the monitor.",
            "SHOT 2 (3.2-7.3s) — MEDIUM on DETECTIVE_G7 from the same side, slow push-in, red light on his face: he reads the icons aloud, slowly, one by one. "
            "Visible: DETECTIVE_G7.",
            "SHOT 3 (7.3-10.0s) — LOW MEDIUM-WIDE as in shot 1: DETECTIVE_G7 stands up, pulls the brim of his fedora down over his eyes with his right rounded "
            "hand and gives the order without looking away from the monitor; then he stands still. On the monitor the hero still waves in his photo. Visible: "
            "DETECTIVE_G7, the monitor.",
        ],
        lines=[("3.4-6.8", "DETECTIVE_G7", "low, slow, heavy, one item at a time", "Fuel. Fertilizer. A drone over the water plant."),
               ("8.1-9.0", "DETECTIVE_G7", "quiet, final", "Get the car.")],
        final=("Low medium-wide: the friendly waving photo of HERO_V1 at the left with six red icons around it; DETECTIVE_G7 standing at the right, fedora "
               "low over his eyes." + END_HOLD),
        next_open=("an hour later in a narrow warm hallway of an old apartment building: HERO_V1 with the gas mask on his face stands in his open door at the "
                   "left; DETECTIVE_G7 stands in front of him; GRANDPA_G6 looks out of his own door farther back at the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME dark police office as in the attached picture but seen from the other end of the desk, "
               "low view at desk height. Left foreground, large and readable: a bulky black monitor that shows one still photo seen from above: "
               + HERO_SHORT + ", with a perfectly round ball-shaped head, waving behind a flat cart with red plastic fuel cans and cream sacks; six flat gray icons, on its left can, crossbow, "
               "drone, on its right fuel can, sack with a leaf, folded map. Right, sitting behind the wooden desk and facing the monitor: DETECTIVE_G7 exactly as on his "
               "saved picture, a smooth white #FFFFFF toy-like figure with ONE white fedora, three-quarter view, both eyes visible. No words, numbers or watermarks. " + FRAME_END),
    ),
    dict(  # ------------------------------------------------------------ 25
        beat="Вратата, нощ: „Password?“ — „Police.“ — „That's… correct.“ — „Can I bring beans?“ Ветеранът гледа от вратата си.",
        cast=["HERO_V1", "DETECTIVE_G7", "GRANDPA_G6"], loc=HALLWAY, face_extra=MASK_FACE,
        presence=("in the starting still — HERO_V1, DETECTIVE_G7 and, small in the background, GRANDPA_G6. All three stay visible in every wide shot. Nobody else "
                  "enters or leaves. No unannounced extra and no second main hero."),
        state=("One hour later, late at night. The arrest that leads back to the first scene of the film. State carried in: DETECTIVE_G7 thinks he has found a "
               "dangerous man; HERO_V1 thinks somebody has finally come to join his bunker."),
        props=(GASMASK_ON + " HERO_V1 holds nothing. DETECTIVE_G7 wears only his white fedora and holds nothing. GRANDPA_G6 wears only his round white medal and "
               "stands half behind the edge of his door, his arms hanging. HERO_V1's door stands open, GRANDPA_G6's door is half open."),
        light=("one warm round ceiling lamp #FFD9A0 from above, soft shadows, medium-low exposure, "
               "medium contrast, warm white balance."),
        staging=("Eye-level medium-wide view along the hallway: HERO_V1 stands in his open doorway at the left of the frame, near the camera, turned three-quarter toward "
                 "DETECTIVE_G7; DETECTIVE_G7 stands in the middle of the hallway, right of center, turned three-quarter toward HERO_V1, his face "
                 "visible under the brim; GRANDPA_G6 stands small in his half-open door at the far right, looking at them. Clear space "
                 "between all three bodies. ON SCREEN and CAMERA AXIS LOCK: HERO_V1 always at the left, DETECTIVE_G7 always right of center, GRANDPA_G6 "
                 "always at the far right in the back; nobody changes place."),
        shots=[
            "SHOT 1 (0.0-3.6s) — MEDIUM-WIDE, static: HERO_V1 looks up at DETECTIVE_G7 through the round lenses and asks for the password; DETECTIVE_G7 answers "
            "with one word and does not blink. Visible: HERO_V1, DETECTIVE_G7, GRANDPA_G6 in the back.",
            "SHOT 2 (3.6-6.5s) — MEDIUM on HERO_V1 from the same side: a long pause; his eyes move left and right behind the lenses while he thinks about it; "
            "then he answers honestly. Visible: HERO_V1, DETECTIVE_G7's shoulder at the right edge, mouth not visible.",
            "SHOT 3 (6.5-10.0s) — MEDIUM-WIDE as in shot 1: DETECTIVE_G7 calmly lays one rounded hand on HERO_V1's shoulder; HERO_V1 looks at the hand, then "
            "up at him, and asks his last question. Nobody answers. In the back GRANDPA_G6 slowly lowers his eyes. Visible: HERO_V1, DETECTIVE_G7, GRANDPA_G6.",
        ],
        lines=[("0.9-1.7", "HERO_V1", "quiet, strict, from behind the mask", "Password?"),
               ("2.4-3.1", "DETECTIVE_G7", "low, flat, tired", "Police."),
               ("4.6-6.0", "HERO_V1", "surprised, a pause in the middle, honest", "That's... correct."),
               ("7.6-8.8", "HERO_V1", "small, polite, hopeful", "Can I bring beans?")],
        final=("Medium-wide: DETECTIVE_G7's rounded hand on HERO_V1's shoulder, HERO_V1 looking up at him through the mask, GRANDPA_G6 small in his door at the far right "
               "with lowered eyes." + END_HOLD),
        next_open=("later the same night in the interrogation room from the first scene, a low close view along the steel table: the unfolded light-blue "
                   "water-supply map fills the foreground; DETECTIVE_G7 sits at the left of the screen, HERO_V1, without the mask, at the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, eye-level medium-wide view along a narrow clean warm beige hallway of an old apartment building at "
               "night, wooden doors, one long beige carpet runner. Left, near the camera, standing in his open wooden door: the main character, giant round white #FFFFFF head, small white torso, two rounded hands, "
               "wearing one thing only, a black rubber gas mask with two big round clear lenses, both his dark oval eyes plainly visible behind them, and one short round dark-olive filter at the front. "
               "Right of center, facing him: DETECTIVE_G7 exactly as on his saved picture, a smooth white toy-like figure with ONE white fedora. Far right, "
               "small in a half-open door farther back: GRANDPA_G6 exactly as on his saved picture, a smooth white toy-like figure with ONE large round white "
               "medal. Clear space between them. No text, numbers or watermarks. " + FRAME_END),
    ),
]

# ---------------------------------------------------------------- day 6 (27.12.2026): clips 26-30, new character OFFICER_G10
FRAME_HANDS = "Every arm runs into its simple rounded bare hand as one smooth white shape, with no line at the wrist. "
ANKLE_ON = ("HERO_V1 WEARS one black police ankle monitor (story prop approved by the user) and nothing else: a flat black strap #1B1D20 with one small black box and one tiny "
            "red light #E53935, closed around his own LEFT leg just above the rounded foot (the leg at the right of the screen when he faces the camera); his other leg is bare. It stays on that "
            "same leg in every shot and has no words on it.")
ANKLE_FACE = " In this clip HERO_V1 also wears one black ankle monitor on one leg; it is the only extra thing on any character."
HERO_BARE = HERO_SHORT.replace("two mitten hands", "simple rounded bare hands")
HERO_ANKLE = (HERO_BARE.replace(", no accessory)", ")") + ". He wears one thing only: a black ankle monitor, a flat black strap with a small black box, around his own left leg just above the "
              "foot, the leg at the right side of the picture; his other leg is bare")
assert HERO_BARE != HERO_SHORT and "no accessory" not in HERO_ANKLE
FRAME_CLEAN = ("Between the eyes and the mouth each face is smooth and empty like an egg; the heads are smooth at the sides. " + FRAME_HANDS +
               "No text, letters, numbers, names, logos or watermarks. " + FRAME_END)
INTERROGATION_NIGHT = dict(
    desc=("realistic dimensional 3D police interrogation room at night, exactly the same room as in the first scene of the film: gray-green concrete walls #5E6B63 with a "
          "darker green painted lower half #46554C, a brushed-steel table #8C9196 in the middle, one hanging lamp with a gray metal shade and cold-white light "
          "#DDE6EA directly above the table, a large dark one-way mirror #1C2226 in a dark frame on the back wall, two plain metal chairs #6B7278 with slatted backs; no "
          "legible signs or words anywhere. Places never change: DETECTIVE_G7's chair is at the left end of the table, HERO_V1's chair is at the right end of the table, the "
          "mirror hangs on the back wall between them."),
    palette=("concrete walls #5E6B63, lower wall #46554C, steel table #8C9196, chairs #6B7278, lamp light #DDE6EA, one-way mirror #1C2226, map paper light blue #8FCBE8, map "
             "lines #2F6DB5, paper cup white #F1EFEA, folder #B79A63, papers #EDE8DC, gnome cap red #C8322B, gnome coat blue #4F7396, grass green #5E8C4A, ankle monitor #1B1D20, tiny light #E53935"),
)
STATION_STEPS = dict(
    desc=("realistic dimensional 3D front of an old city police station early in the morning: a facade of pale gray stone #9C9A94, wide gray stone steps #85837D with one low broad stone side wall at each side, one closed "
          "double door of dark wood #4A3728 at the top, one round blue glass lamp #2F6DB5 on the wall at each side of the door; "
          "the stone above the door is bare; no legible signs or words anywhere. Places never change: the door is in the middle at the top of the steps, ANCHOR_G1 "
          "stands at the left of the screen, HERO_V1 at the right of the screen, both on the same broad lowest step."),
    palette=("stone #9C9A94, steps #85837D, door #4A3728, lamps blue #2F6DB5, morning light #DCE6EE, microphone black #2B2B2B with red foam #C8102E, "
             "ankle monitor #1B1D20, tiny light #E53935"),
)
BENCH = dict(
    desc=("realistic dimensional 3D quiet little city square in the evening: one long dark wooden park bench #5A4636 with black iron legs #26292C on gray cobblestones #6B6A68, one "
          "black street lamp with warm light #FFD08A behind the bench at the right, a few bare trees #4A4038 and far behind them soft blurred old town houses with warm lit "
          "windows #E9B872 against a dark blue evening sky #2C3E57; no legible signs or words anywhere. Places never change: HERO_V1 sits near the left end of "
          "the bench; the rest of the long bench at the right of the screen, under the lamp, is empty."),
    palette=("bench #5A4636, iron #26292C, cobblestones #6B6A68, lamp light #FFD08A, trees #4A4038, windows #E9B872, sky #2C3E57, phone #1E1E24, screen white #F4F6F8, heart and cross "
             "red #E53935, bank icon gray #7C828A, gas mask in the photo black #1E1E1E, ankle monitor #1B1D20"),
)
NEXT_31 = ("a few days later, early morning in the bathroom bunker: a close side view of HERO_V1 sitting in the bathtub full of bean cans, his phone glowing in his rounded hand "
           "with one single notification, the tiny red light of the ankle monitor on his leg.")
ANCHOR_OUTDOORS = (CHARS["ANCHOR_G1"]
                   .replace("(seen only on TV screens and in the studio)", "(today live outdoors, standing on the steps of the police station)")
                   .replace("sits perfectly upright behind a news desk, leans toward the camera on important words, both mitten hands flat on the desk.",
                            "stands perfectly upright, turns to the camera on important words, holds one hand microphone as a prop."))
assert "standing on the steps" in ANCHOR_OUTDOORS and "holds one hand microphone" in ANCHOR_OUTDOORS

INTERROGATION_FLOOR = dict(
    desc=INTERROGATION_NIGHT["desc"].split(" Places never change")[0] + (" Seen from close to the floor: bare gray concrete floor #6E716D. Places never change: the empty table stands "
          "behind the people, one chair stands in front of it in the middle of the picture, the mirror hangs on the back wall at the left behind the table."),
    palette=INTERROGATION_NIGHT["palette"].split(", map paper")[0] + ", concrete floor #6E716D, ankle monitor #1B1D20, tiny light #E53935",
)
assert "chair is at the left end" not in INTERROGATION_FLOOR["desc"] and "gnome" not in INTERROGATION_FLOOR["palette"]
CLIPS += [
    dict(  # ------------------------------------------------------------ 26
        beat="Разпитът (връзка с клип 1). Картата на водопровода е на масата. „Explain the water map.“ — „After the war, I want to know where the water is.“ Героят дръпва чашата си с вода по-близо.",
        cast=["HERO_V1", "DETECTIVE_G7"], loc=INTERROGATION_NIGHT,
        state=("Later in the same night; the film has caught up with its first scene. HERO_V1 was arrested at his own door and has just explained that he was preparing for the "
               "news. State carried in: the gas mask was taken away, he wears nothing; the photos from the first scene have been put away and DETECTIVE_G7 has unfolded the real "
               "map from HERO_V1's balcony on the table."),
        props=("One large unfolded paper map of the city's water supply lies flat on the table between them: light-blue paper #8FCBE8 with darker blue lines and two round basins "
               "#2F6DB5, no words on it. One small paper cup of water #F1EFEA stands in front of HERO_V1. Nothing else is on the table. DETECTIVE_G7 wears only his white "
               "fedora; one of his rounded hands rests on the map, the other lies on the table. HERO_V1 wears nothing and has both rounded hands on the table beside the cup."),
        light=("one cold-white hanging lamp #DDE6EA directly above the table as hard top light, dark falloff toward the walls, low exposure, high contrast, cool-neutral "
               "white balance."),
        staging=("Low close view along the steel table, camera just above the table top at the near long side: the light-blue map fills the foreground; behind it DETECTIVE_G7 "
                 "sits at the left and HERO_V1 at the right, both turned three-quarter to the camera, their faces fully visible with both eyes, the lamp at top center. ON SCREEN "
                 "and CAMERA AXIS LOCK: every shot is filmed from this same side of the table; DETECTIVE_G7 always at the left, HERO_V1 always at the right; nobody changes chairs."),
        shots=[
            "SHOT 1 (0.0-3.0s) — LOW CLOSE VIEW along the table, static: DETECTIVE_G7 taps one round basin on the map with his rounded hand and gives a short order; HERO_V1 "
            "looks at the map. Visible: DETECTIVE_G7, HERO_V1, the map.",
            "SHOT 2 (3.0-8.2s) — MEDIUM on HERO_V1 from the same side, slow push-in: he looks from the map up to the detective and explains it kindly, as if it were the most "
            "normal thing in the world. Visible: HERO_V1, the edge of the map.",
            "SHOT 3 (8.2-10.0s) — LOW CLOSE VIEW as in shot 1: nobody speaks; HERO_V1 slowly pulls his paper cup of water a little closer to himself; DETECTIVE_G7's eyes "
            "follow the cup. Visible: DETECTIVE_G7, HERO_V1, the map, the cup.",
        ],
        lines=[("0.7-2.3", "DETECTIVE_G7", "low, flat, tired", "Explain the water map."),
               ("3.6-7.5", "HERO_V1", "patient, sincere, completely reasonable", "After the war, I want to know where the water is.")],
        final=("Low close view: the light-blue map in the foreground, DETECTIVE_G7 at the left looking at the paper cup, HERO_V1 at the right with both rounded hands around "
               "it." + END_HOLD),
        next_open=("a few minutes later, a high view down onto the same table: a very thick open folder lies in the middle with a photo of a garden gnome on top; "
                   "DETECTIVE_G7 at the left, HERO_V1 at the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME police interrogation room as in the attached empty-room picture but seen from a NEW camera position: very low, just "
               "above the steel table top. The foreground is filled by one large unfolded light-blue paper map #8FCBE8 lying flat, with thin darker blue lines and two round blue basins, no words on "
               "it. Behind it, at the left: DETECTIVE_G7 exactly as on his saved picture, a smooth white #FFFFFF toy-like figure with ONE white fedora, sitting, one rounded hand on the "
               "map, three-quarter view, both eyes visible. At the right: " + HERO_BARE + ", sitting behind a small plain white paper cup, both eyes visible. One "
               "cold-white hanging lamp above, dark one-way mirror on the back wall. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 27
        beat="Папката: „Fourteen unsolved cases. You're a suspect in all of them.“ Най-отгоре е снимка на откраднато градинско джудже. „The gnome?!“ — „Is he okay?“",
        cast=["HERO_V1", "DETECTIVE_G7"], loc=INTERROGATION_NIGHT,
        state=("A few minutes later. The computer has found one strange man, so now every strange thing in the city belongs to him. State carried in: HERO_V1 has honestly "
               "explained everything and nobody believes him."),
        props=("The map has been taken away. On the table in front of DETECTIVE_G7 lies one very thick worn folder #B79A63, already open, with a tall stack of blank papers #EDE8DC; on "
               "top is one big glossy photo with a white border, upright for the viewer: a small garden gnome figurine standing on grass #5E8C4A, its tall pointed red cap #C8322B pulled "
               "down over its whole face, below it only a white beard and a blue coat #4F7396. The photo is a still picture, it never moves and never changes. No words or numbers on any paper. The "
               "small white paper cup #F1EFEA stands in front of HERO_V1. DETECTIVE_G7 wears only his white fedora; one rounded hand is at the edge of the photo, the other on the open "
               "folder. HERO_V1 wears nothing, his arms are down at his sides."),
        light=("one cold-white hanging lamp #DDE6EA directly above the table as hard top light, dark falloff toward the walls, low exposure, high contrast, cool-neutral "
               "white balance."),
        staging=("High medium-wide view from the near long side of the table, camera above head height looking down at about forty degrees: the gnome photo on the open folder is "
                 "in the middle of the picture and clearly readable; DETECTIVE_G7 sits at the left end, HERO_V1 at the right end, both faces visible in three-quarter "
                 "view with both eyes. ON SCREEN and CAMERA AXIS LOCK: every shot is filmed from this same side of the table; DETECTIVE_G7 always at the left, HERO_V1 always at the right; "
                 "nobody changes chairs."),
        shots=[
            "SHOT 1 (0.0-5.3s) — HIGH MEDIUM-WIDE, static: DETECTIVE_G7 keeps one rounded hand at the edge of the photo and speaks slowly, looking straight at HERO_V1; HERO_V1 "
            "looks up at him, then lowers his eyes to the photo. The folder and the photo stay where they are. Visible: DETECTIVE_G7, HERO_V1, the folder.",
            "SHOT 2 (5.3-7.2s) — MEDIUM on HERO_V1 from the same side: his eyes go wide, his giant head jerks back a little; he is offended. Visible: HERO_V1.",
            "SHOT 3 (7.2-10.0s) — HIGH MEDIUM-WIDE as in shot 1: HERO_V1 leans forward over the table toward the photo, suddenly worried, and asks quietly; DETECTIVE_G7 does not move and does not "
            "answer. Visible: DETECTIVE_G7, HERO_V1, the folder.",
        ],
        lines=[("0.6-2.1", "DETECTIVE_G7", "low, slow, heavy", "Fourteen unsolved cases."),
               ("2.7-4.7", "DETECTIVE_G7", "flat, certain", "You're a suspect in all of them."),
               ("5.7-6.6", "HERO_V1", "shocked, offended", "The gnome?!"),
               ("7.8-8.8", "HERO_V1", "quiet, truly worried", "Is he okay?")],
        final=("High medium-wide: HERO_V1 at the right leaning toward the gnome photo with a worried look, DETECTIVE_G7 at the left, motionless, one rounded hand at the edge of "
               "the photo." + END_HOLD),
        next_open=("near dawn in the same room, a low view close to the floor: HERO_V1 sits on a chair in the middle, in front of the table, with his short legs hanging; OFFICER_G10 kneels at "
                   "the right and holds the black ankle monitor on his leg; DETECTIVE_G7 stands at the left beside the table."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME police interrogation room as in the attached empty-room picture but seen from a NEW high camera position, looking down at "
               "about forty degrees onto the steel table from its long side. In the middle: one very thick worn tan folder #B79A63, open, with a tall stack of blank papers, and on top one big glossy photo with a "
               "white border, upright for the viewer: a small garden gnome figurine on green grass, its tall pointed red cap pulled down over its whole face, directly below the edge of the cap only the white "
               "beard, no skin visible. At the left end: DETECTIVE_G7 exactly as on his saved picture, a smooth white #FFFFFF toy-like figure with ONE white fedora, sitting, one rounded hand at the edge of the "
               "photo, his head turned enough to show both eyes and the whole mouth. At the right end: " + HERO_BARE + ", sitting, a small plain white paper cup in front of him, looking at the "
               "detective, both eyes visible. Nothing else on the table. Cold-white light from above, dark corners. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 28
        beat="Полицайката му слага гривна на глезена. „Am I dangerous?“ — „You're worse. You're unpredictable.“ — „Don't leave the city.“ — „Does it come in white?“",
        cast=["HERO_V1", "DETECTIVE_G7", "OFFICER_G10"], loc=INTERROGATION_FLOOR, face_extra=ANKLE_FACE,
        presence=("in the starting still — HERO_V1, DETECTIVE_G7 and OFFICER_G10, all three. Nobody else enters or leaves. No unannounced extra and no second main hero."),
        state=("Near dawn. They have found no crime, but nobody wants to let him simply go, so he goes home with an ankle monitor. State carried in: HERO_V1 is a "
               "suspect in fourteen cases, one of them a garden gnome."),
        props=(ANKLE_ON + " In this clip it is already around his leg from the first frame. OFFICER_G10 wears only her white peaked cap, no badge and no uniform; one of her "
               "rounded hands holds the small black box on his leg. DETECTIVE_G7 wears only his white fedora, holds nothing and rests one rounded hand on the corner of the table. The table is empty."),
        light=("one cold-white hanging lamp #DDE6EA above the table as hard top light, soft gray fill near the floor so that all three faces stay readable, dark falloff toward the "
               "walls, low exposure, high contrast, cool-neutral white balance."),
        staging=("Low medium-wide view close to the floor, camera on the same near side of the table as before: HERO_V1 sits on the chair in the middle, in front of the table, turned toward the camera, his "
                 "two short legs hanging down in front of the seat; OFFICER_G10 kneels on one knee at the right beside his leg, her face in three-quarter view; DETECTIVE_G7 stands "
                 "at the left beside the end of the table, seen from head to foot, looking at him, his face visible under the brim. Clear space between all three bodies. ON SCREEN and CAMERA AXIS LOCK: "
                 "DETECTIVE_G7 always at the left, HERO_V1 always in the middle, OFFICER_G10 always at the right; nobody changes place."),
        shots=[
            "SHOT 1 (0.0-5.0s) — LOW MEDIUM-WIDE, static: OFFICER_G10 presses the small black box on his leg once and its tiny red light goes on; HERO_V1 looks up at DETECTIVE_G7 "
            "and asks; DETECTIVE_G7 thinks for a moment and answers without any expression. Visible: DETECTIVE_G7, HERO_V1, OFFICER_G10.",
            "SHOT 2 (5.0-7.2s) — MEDIUM on OFFICER_G10 and HERO_V1 from the same side: OFFICER_G10, still kneeling, looks up at him and gives one calm order; HERO_V1 listens "
            "with a closed mouth. Visible: HERO_V1, OFFICER_G10.",
            "SHOT 3 (7.2-10.0s) — LOW MEDIUM-WIDE as in shot 1: HERO_V1 lifts that foot a little, turns it left and right like a new shoe and asks politely; OFFICER_G10 and "
            "DETECTIVE_G7 look at each other in silence. Visible: DETECTIVE_G7, HERO_V1, OFFICER_G10.",
        ],
        lines=[("0.9-1.9", "HERO_V1", "small, careful", "Am I dangerous?"),
               ("2.5-4.4", "DETECTIVE_G7", "low, slow, a pause in the middle", "You're worse. You're unpredictable."),
               ("5.4-6.6", "OFFICER_G10", "calm, firm", "Don't leave the city."),
               ("7.8-9.1", "HERO_V1", "polite, curious, looking at his foot", "Does it come in white?")],
        final=("Low medium-wide: HERO_V1 in the middle with one foot lifted and the black ankle monitor on it, DETECTIVE_G7 at the left and OFFICER_G10 at the right looking at "
               "each other." + END_HOLD),
        next_open=("early the next morning on the stone steps in front of the police station, seen straight on from the foot of the steps: ANCHOR_G1 at the left pushes a red foam "
                   "microphone toward HERO_V1 at the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME police interrogation room as in the attached picture, NEW camera position: very low, close to the floor, looking slightly "
               "up. In the middle, sitting on a metal chair and turned toward the viewer: " + HERO_ANKLE + ". His short legs hang down from the chair. At the right, kneeling on one knee beside that leg and "
               "holding the small black box with one hand: OFFICER_G10 exactly as on her saved picture, a smooth white #FFFFFF toy-like figure with ONE white police peaked cap and nothing else on, no uniform, "
               "no badge. At the left, standing beside the steel table: DETECTIVE_G7 exactly as on his saved picture, a smooth white toy-like figure with ONE white fedora, looking at the hero. All "
               "three faces fully visible with both eyes and the mouth, clear space between them. Only these three characters. One cold-white hanging lamp, dark one-way mirror on the back wall. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 29
        beat="Стълбите пред участъка, на живо. „The man who panicked our city!“ — „You panicked me!“ — водещият към камерата: „There it is. A confession.“",
        cast=["HERO_V1", "ANCHOR_G1"], loc=STATION_STEPS, face_extra=ANKLE_FACE, chars={"ANCHOR_G1": ANCHOR_OUTDOORS},
        presence=("in the starting still — HERO_V1 and ANCHOR_G1, both outdoors on the steps. The viewer sees them through the lens of the TV camera; the camera itself and its operator "
                  "are never visible. Nobody else enters or leaves. No unannounced extra and no second main hero."),
        state=("Early the next morning. The man whose news started everything finally meets the man who believed him. State carried in: HERO_V1 has not slept, he has been "
               "released with an ankle monitor, and the whole city has heard about his arrest."),
        props=(ANKLE_ON + " ANCHOR_G1 wears only his one small white lapel microphone and holds, as a prop, one black hand microphone #2B2B2B with a plain red foam head #C8102E "
               "and no logo in the rounded hand nearer to HERO_V1. HERO_V1 holds nothing."),
        light=("cool soft early-morning light #DCE6EE from an overcast sky, two round blue glass lamps #2F6DB5 beside the door, soft shadows, medium exposure, medium contrast, "
               "neutral-cool white balance, no golden light."),
        staging=("Frontal medium-wide view from the foot of the steps, exactly where the TV camera stands: ANCHOR_G1 stands at the left and HERO_V1 at the right on the same broad lowest step, both "
                 "seen from head to foot, turned three-quarter toward each other with both eyes visible; the red foam microphone is between them, close to HERO_V1's mouth without "
                 "touching or covering it; the dark door is behind them in the middle. ON SCREEN and CAMERA AXIS LOCK: ANCHOR_G1 always at the left, HERO_V1 always at the right; "
                 "nobody changes place."),
        shots=[
            "SHOT 1 (0.0-3.4s) — FRONTAL MEDIUM-WIDE, static: ANCHOR_G1 announces him loudly to the camera and then pushes the red microphone toward HERO_V1; HERO_V1 blinks in "
            "the light. Visible: ANCHOR_G1, HERO_V1.",
            "SHOT 2 (3.4-6.0s) — MEDIUM on both from the same place: HERO_V1 stares at him, points one rounded hand at him and answers, hurt and honest. Visible: ANCHOR_G1, "
            "HERO_V1.",
            "SHOT 3 (6.0-10.0s) — FRONTAL MEDIUM-WIDE as in shot 1: ANCHOR_G1 takes the microphone back to himself, turns slowly to the camera and speaks gravely straight into "
            "the lens; HERO_V1 at the right looks from him into the lens, speechless. Visible: ANCHOR_G1, HERO_V1.",
        ],
        lines=[("0.6-2.8", "ANCHOR_G1", "loud, dramatic, live on air", "The man who panicked our city!"),
               ("4.0-5.3", "HERO_V1", "hurt, honest, a little louder than usual but not shouting", "You panicked me!"),
               ("6.8-8.9", "ANCHOR_G1", "grave, satisfied, a pause in the middle", "There it is. A confession.")],
        final=("Frontal medium-wide: ANCHOR_G1 at the left with the red microphone at his own mouth, looking into the lens; HERO_V1 at the right, small and speechless, the black "
               "ankle monitor on his leg." + END_HOLD),
        next_open=("the same evening on a park bench: a phone is large at the left and shows a photo of HERO_V1 in his gas mask; HERO_V1 holds it out in front of him and sits at the right, lit by a "
                   "warm street lamp."),
        frame=("16:9 cinematic still, a frozen instant before any motion, straight frontal medium-wide view from the foot of wide gray stone steps in front of an old pale gray stone police station, early on an "
               "overcast morning, soft even daylight. At the top in the middle one closed dark wooden double door, with one round blue glass lamp at each side; the stone above the door is bare. Two characters "
               "stand on the same low step, close to the viewer, seen from head to foot. At the left: ANCHOR_G1 exactly as on his saved picture, a smooth white #FFFFFF toy-like figure with ONE small white "
               "lapel microphone and no ankle monitor, holding out in one hand a black hand microphone with a plain red foam head. At the right: " + HERO_ANKLE + ". Arms hanging, tired. Both turned "
               "three-quarter toward each other, both eyes and the whole mouth of each face visible. Only these two characters, nobody else, no camera, no cars. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 30
        beat="Пейка, вечер. Арестът е вайръл, банката е закрила сметката му. „Nine million views. No bank account.“ — „The news scared me. Now the news is scared of me.“",
        cast=["HERO_V1"], loc=BENCH, face_extra=ANKLE_FACE,
        presence=("in the starting still — HERO_V1 is the only person. On the phone he appears ONLY as a small still photo that never moves and never speaks. Nobody else enters or "
                  "leaves. No unannounced extra and no second main hero."),
        state=("The evening of the same day. The whole city has watched his arrest. He wanted to be safe from the news and has become the news. State carried in: he still wears the "
               "ankle monitor; he has no job and no savings, and now his bank does not want him either."),
        props=(ANKLE_ON + " HERO_V1 holds one dark phone #1E1E24 upright in one rounded hand, out in front of him at the left, turned three-quarter so that both he and the viewer can see its screen. The screen is white #F4F6F8 and first shows one still photo of "
               "HERO_V1 in his black gas mask in front of a wooden door with three plain red hearts #E53935 below it; later it shows a plain white screen #F4F6F8 with one simple gray bank "
               "building with columns #7C828A and one big red cross over it. No words, letters or numbers on the screen at any time."),
        light=("dark blue evening, one warm street lamp #FFD08A from behind at the right as the main light, a weak cool glow from the phone on his face, low exposure, medium-high contrast, "
               "warm lamp against cool sky, no daylight."),
        staging=("Close medium view from the side of the bench at bench height: the phone in his outstretched rounded hand is large at the left and its screen, turned three-quarter, is clearly readable; HERO_V1 sits at the "
                 "right, facing the phone, his face in three-quarter view toward it with both eyes visible, the street lamp behind him at the right edge. ON SCREEN and CAMERA AXIS LOCK: the "
                 "phone always at the left of HERO_V1, HERO_V1 always to the right of it, the empty part of the bench always at the right edge of the picture."),
        shots=[
            "SHOT 1 (0.0-4.3s) — CLOSE MEDIUM, static: the photo with the red hearts is on the screen; at about 2.0 seconds the screen changes once to the gray bank building with the "
            "red cross; HERO_V1 reads both results aloud, dry, without moving. Visible: HERO_V1, the phone.",
            "SHOT 2 (4.3-10.0s) — MEDIUM-WIDE from the front, very slow pull back: HERO_V1 sits alone near the left end of the long empty bench, his short legs not reaching the ground, "
            "the tiny red light on the ankle monitor glowing; he lowers the phone into his lap, looks straight ahead and speaks quietly to himself. Visible: HERO_V1.",
        ],
        lines=[("0.6-1.8", "HERO_V1", "reading, dry", "Nine million views."),
               ("2.5-3.7", "HERO_V1", "reading, a little quieter", "No bank account."),
               ("5.0-6.2", "HERO_V1", "quiet, thinking", "The news scared me."),
               ("6.9-8.8", "HERO_V1", "slow, dry, sad", "Now the news is scared of me.")],
        final=("Medium-wide: HERO_V1 small near the left end of the long empty bench, the warm lamp at the right, the dark phone in his lap, the tiny red light on his leg, looking "
               "straight ahead." + END_HOLD),
        next_open=NEXT_31,
        frame=("16:9 cinematic still, a frozen instant before any motion, close medium view from the side at bench height in a quiet little city square on a dark blue evening. NEW place, not the hallway of the "
               "attached picture. At the left, large and readable: a dark phone held upright in one simple rounded white hand, its screen turned three-quarter so that the viewer sees it fully. The screen shows "
               "only one still photo: the character in the black rubber gas mask with two round clear lenses from the attached hallway picture, alone, from the chest up, facing the viewer, in front of a wooden "
               "door; beside it three plain red hearts and nothing else, no icons, no buttons, no words. At the right, sitting on a long wooden park bench and holding the phone out in front of him: " + HERO_BARE +
               ", three-quarter view, both eyes and the whole mouth visible, looking at the phone; he himself wears no mask and nothing on his head. One warm street lamp behind him at the right, bare trees, soft "
               "blurred windows. Only this one character, nobody else. " + FRAME_CLEAN),
    ),
]

# 33 излезе с две вани, защото стаята беше описана с вана „by the back wall“, а героят седи във ваната отпред
ONE_TUB = [("one long white enamel bathtub #EEF0EC on four short white feet by the back wall, filled to the rim with hundreds of bean cans with orange labels #E07A2F",
            "ONE single white enamel bathtub #EEF0EC, the one HERO_V1 is sitting in, filled to the rim with hundreds of bean cans with orange labels #E07A2F; behind this bathtub there is only the tiled wall with the window, going straight down to the floor, and nothing stands in front of that wall")]

# ---------------------------------------------------------------- day 7 (28.12.2026): clips 31-35, his birthday in the bathroom bunker, no new characters
ROOM_BASE = BUNKER["desc"].split(" Places never change")[0]
BIRTHDAY_PALETTE = ("wall tiles #7FA9A0, plaster #CFC8BA, floor #9BA3A1, bathtub #EEF0EC, bean-can labels orange #E07A2F, beans #9C4A2A, foil #C4C9CE, washing machine #E4E7E8, "
                    "TV #1A1A1A, door #B98446, helmet olive #556B2F, wooden board #A0703F, bulb light #FFD9A0, ")
def birthday_room(places, extra):
    return dict(desc=ROOM_BASE + " " + places, palette=BIRTHDAY_PALETTE + extra)
ROOM_ONLY = ("SET LOCK: the starting frame is the only picture of this room. In every shot it stays the same small bathroom: the same clean sea-green tiles, the same single white bathtub full of "
             "orange-labeled bean cans, the same foil-covered window with its light brown wooden frame. There is exactly ONE bathtub; the walls around it are only tiles and bare plaster, with no "
             "shower head, no pipe, no mirror and no second window. Nothing is added, replaced or moved, and every shot keeps the darkness of the starting frame. ")
LEGS_HIDDEN = (" In this clip HERO_V1's short legs and the black ankle monitor on them are buried under the bean cans and are never seen; nothing at all is worn on the visible part of his body.")
SAME_FACE = (" GRANDPA_G6 has exactly the same round, smooth, ageless toy face as HERO_V1, with the same two small dark ovals and the same short flat mouth and nothing else on it, also in the "
             "closest view.")
HERO_IN_TUB_RIGHT = ("HERO_V1 wears nothing that can be seen: no helmet, no gas mask. He sits inside the bathtub at its foot end, at the left of the screen, sunk to his waist among the bean cans, "
                     "his body turned toward the door at the right. ")
CAKE = ("one small round cake with white cream #F4EDE0 on a plain white plate, with exactly one thin blue candle #6FA8DC and one small warm flame #FFC46B, no writing on it")
CAN_CANDLE = ("one open bean can with its orange label #E07A2F, beans #9C4A2A visible at the top and exactly one thin pale yellow birthday candle #F2D98B standing in them")
NIGHT_TALK = ("night; warm soft light #F3C98B from the hallway through the open door at the right, two small warm candle flames #FFC46B between the two faces as the key light, the ceiling bulb is off, "
              "low exposure, medium contrast, warm white balance, deep soft shadows at the edges, faint silver glints on the foil; all shots equally dark, never daylight.")
# clip 31 was refused once (28.12.2026); plain words for the other bathtub clips. Not proven to help: the old text of 31 also passed later, 32 was refused twice
TUB_WORDS = [("no skin color, no wrinkles, no hair, no separate fingers, no clothes and no shoes; only the one approved marker is worn.",
              "a simple plain toy surface, no wrinkles, no hair, no separate fingers; only the one approved marker is worn."),
             ("(every white character, every shot): bare hands. The arm", "(every white character, every shot): plain toy hands. The arm"),
             ("are never seen; nothing at all is worn on the visible part of his body.", "are never seen; nothing is added to the visible part of the toy figure.")]
CLIPS += [
    dict(  # ------------------------------------------------------------ 31
        beat="Рожденият му ден, рано сутринта. Единственото съобщение е от банката: „Happy birthday. Your account remains closed.“ — „Happy birthday to me.“ Духа към червената лампичка на гривната като към свещичка; тя продължава да мига.",
        cast=["HERO_V1"], face_extra=ANKLE_FACE, set_text=ROOM_ONLY,
        # Flow blocked the first attempt ("may include harmful content", 28.12.2026, 0 credits taken): the same scene in clearer words
        wording=[("no skin color, no wrinkles, no hair, no separate fingers, no clothes and no shoes; only the one approved marker is worn.",
                  "a simple plain toy surface, no wrinkles, no hair, no separate fingers; only the one approved marker is worn."),
                 ("(every white character, every shot): bare hands. The arm", "(every white character, every shot): plain toy hands. The arm"),
                 ("; his other leg is bare. It stays", "; the other leg has nothing on it. It stays"),
                 (" and nothing else: a flat black strap", ": a flat black plastic band"),
                 ("one small black box and one tiny red light #E53935, closed around", "one small black plastic case and one tiny red signal light #E53935, worn around")],
        loc=birthday_room("Places in this clip: HERO_V1 sits at the head end of the bathtub at the right of the screen, his feet point to the foot end at the left; the foil window is on the back wall "
                          "above the middle of the tub. The door, the helmet, the washing machine and the TV are outside the picture in every shot.",
                          "morning light #DCE6EE, phone #1E1E24, phone screen #F4F6F8, bank icon gray #7C828A, balloon and tiny light red #E53935, ankle monitor #1B1D20"),
        sound=("one short soft phone buzz at 0.2 seconds, the hush of an early morning, a small clink of cans when the phone is laid down, one soft puff of breath at the end."),
        state=("A few days later, early in the morning of his birthday. This is a dry, gentle comedy scene: HERO_V1 is safe, calm and a little grumpy, and his dry bathtub is only the place where he stores his "
               "food cans; there is no water in it. State carried in: the bank has closed his account, and he must stay in the city because of the ankle monitor."),
        props=(ANKLE_ON + " Here he faces the left of the screen, so this leg is the one nearer to the viewer. He sits on top of the bean cans, leaning back against the end of the tub, both short legs "
               "stretched out on the cans in front of him. He holds one dark phone #1E1E24 in one rounded hand, turned three-quarter so that the viewer can see its white screen #F4F6F8; it shows only "
               "one simple gray bank building with columns #7C828A and one small red balloon #E53935 above it, and never changes. No words, letters or numbers on the screen."),
        light=("early morning in a room without a lamp: thin pale cool daylight #DCE6EE leaks in around the edges of the foil, a weak white glow from the phone on his face, the ceiling bulb is off, "
               "low exposure, medium contrast, cool-neutral white balance; the blinking red light #E53935 on his leg is the only strong color."),
        staging=("Medium side view from the front of the room at the height of the bathtub rim, the whole bathtub visible: HERO_V1 is at the right, turned three-quarter to the left, both eyes visible; the phone in his rounded "
                 "hand is in the middle in front of the foil window and its bright screen is clearly readable; his other hand rests on the rim of the tub; his two feet lie on the orange cans at the left, the ankle monitor with its tiny blinking red light on the nearer leg. "
                 "ON SCREEN and CAMERA AXIS LOCK: HERO_V1 always at the right, his feet always at the left, the phone between them."),
        shots=[
            "SHOT 1 (0.0-5.9s) — MEDIUM SIDE VIEW, static: the phone buzzes once; HERO_V1 looks at it and reads the message aloud, dry, without moving; then he waits with a closed mouth for another "
            "message. Nothing comes. Visible: HERO_V1, the phone.",
            "SHOT 2 (5.9-10.0s) — LOW VIEW over his feet from the same side of the room, static: the ankle monitor with the blinking red light is large and sharp in the left foreground, HERO_V1 behind "
            "it at the right. He lays the phone face down on the cans and speaks quietly to himself. At 8.6 seconds he bends his head a little toward the red light, and puffs "
            "at it once, the way one blows out a birthday candle. The red light goes on blinking. He stays still and looks at it. Visible: HERO_V1, the ankle monitor.",
        ],
        lines=[("0.7-2.4", "HERO_V1", "dry, a little hopeful", "One message. From my bank."),
               ("3.0-5.3", "HERO_V1", "reading aloud, flat", "Happy birthday. Your account remains closed."),
               ("6.8-8.1", "HERO_V1", "very quiet, simple", "Happy birthday to me.")],
        final=("Low view: the blinking red light of the ankle monitor sharp at the left, HERO_V1 behind it at the right, his giant head bent toward it, mouth closed again." + END_HOLD),
        next_open=("late the same evening, a close view of HERO_V1 from the front in the dark bathtub: he holds an open bean can in both rounded hands, and one small birthday candle burns in the beans."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME small bathroom as in the attached picture, early morning, dim: thin pale cool daylight around the edges of the silver "
               "foil on the window, no lamp. Close side view at the height of the bathtub rim. At the right: " + HERO_BARE.replace(", no accessory)", ")") + ", sitting on top of orange-labeled bean cans "
               "#E07A2F in the white bathtub, leaning back against its end, turned three-quarter to the left, both eyes and the whole mouth visible, looking at a dark phone in one simple rounded white "
               "hand. The phone is large in the middle, its white screen turned three-quarter to the viewer with only one simple gray bank building with columns and one small red balloon above it. His "
               "two short legs lie stretched out on the cans toward the left; around the leg nearer to the viewer, just above the foot, one black ankle monitor: a flat black strap with a small black "
               "box and one tiny red light. The other leg is bare. No door, no TV, no taps. Only this one character. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 32
        beat="Емоционален момент 1, нощ: свещичка в консерва боб. „Okay. Make a wish.“ Тишина. „Somebody. Anybody. Not the police.“ Духа я, тъмно е. После някой чука три пъти.",
        cast=["HERO_V1"], face_extra=LEGS_HIDDEN, set_text=ROOM_ONLY, wording=TUB_WORDS,
        loc=birthday_room("Places in this clip: the camera stands near the head end of the bathtub and looks at HERO_V1, who sits at the foot end facing it; behind him at the left, soft and dark, the small black TV, "
                          "switched off, on the white washing machine. The door is outside the picture, beyond the right edge.",
                          "candle pale yellow #F2D98B, flame #FFC46B, night glint #8FA3B5, tiny light red #E53935"),
        sound=("near silence: the tiny crackle of the candle, one soft breath when he blows, then nothing at all, then exactly three soft knocks on a wooden door from outside the right edge of the picture, "
               "between 8.6 and 9.2 seconds."),
        state=("Late the same evening; a quiet, gentle comedy scene, HERO_V1 is safe and the bathtub is dry, it only stores his food cans. Nobody has called and nobody has written all day. HERO_V1 makes his own birthday cake from the only thing he owns. State carried in: he has four hundred cans of "
               "beans and one birthday candle, like the ones on a cake; what he does not know yet: a kind neighbor is already on his way with a real cake."),
        props=(HERO_IN_TUB_RIGHT.replace("at the left of the screen, ", "") .replace("his body turned toward the door at the right", "facing the camera") + "He holds " + CAN_CANDLE + ", burning with "
               "one small warm flame #FFC46B, in both rounded hands in front of his chest. There is only this one candle in the room. From between the cans in front of him, at the right, one very faint steady red reflection #E53935 "
               "lies on the cans."),
        light=("dark night room; until 7.2 seconds the single small candle flame #FFC46B is the only key light, warm on his face from below, everything else almost black; when the flame is out, only a "
               "weak cool night glint #8FA3B5 from the foil stays on his round head and shoulders and a faint red reflection between the cans, all shapes still readable; very low exposure, warm white "
               "balance, never daylight, no lamp is switched on."),
        staging=("Close medium view from the front, a little above the rim of the tub: HERO_V1 is a little to the right of the middle of the picture, facing the camera, his whole face visible with one eye at each side; the "
                 "can with the burning candle is in front of his chest, the flame just below his mouth without touching or covering it; orange cans around him, the dark TV on the washing machine behind him at the left. ON SCREEN: "
                 "HERO_V1 a little right of the middle; the door beyond the right edge."),
        shots=[
            "SHOT 1 (0.0-6.9s) — CLOSE MEDIUM from the front, almost still, a very slow push-in: HERO_V1 looks at the flame and speaks softly. Then more than two seconds pass in which nothing happens: "
            "only the flame moves and its light trembles on his face, his mouth closed. Then he says his wish aloud, slowly. Visible: HERO_V1, the can with the candle.",
            "SHOT 2 (6.9-10.0s) — the same camera, no cut and no change of place: he puffs once, the way one blows out a birthday candle; at 7.2 seconds the flame goes out, a thin thread of smoke rises, and it is "
            "dark. He sits still in the dark with a closed mouth. After the three knocks he slowly lifts his head and turns it toward the right edge of the picture. Visible: HERO_V1, the can with "
            "the smoking candle.",
        ],
        lines=[("0.8-2.2", "HERO_V1", "soft, to himself", "Okay. Make a wish."),
               ("4.4-6.5", "HERO_V1", "slow, honest, the last words dry", "Somebody. Anybody. Not the police.")],
        final=("Close medium in the dark: HERO_V1 with the can and the smoking candle in his hands, his giant head turned toward the door beyond the right edge, listening." + END_HOLD),
        next_open=("a moment later, a low view from the floor near the door: the door stands half open, GRANDPA_G6 stands in it, large at the right, with a small birthday cake in both rounded hands; "
                   "HERO_V1 sits farther back in the dark bathtub at the left, the can with the dead candle in his hands."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME small bathroom as in the attached picture but late at night and almost black; the only light is one small candle flame. "
               "Close medium view from the front, a little above the rim of the bathtub. In the middle: " + HERO_BARE + ", sitting up to his waist among orange-labeled bean cans #E07A2F in the white "
               "bathtub, looking straight toward the viewer, his face seen from the front with one eye at each side of the middle of the face, the whole mouth visible. In both simple rounded white hands "
               "he holds one open bean can in front of his chest; exactly one thin pale yellow birthday candle stands in the beans and burns with one small warm flame, lower than his mouth. Behind him, "
               "soft and dark, a small old black TV, switched off, on a white washing machine. No lamp, no door, no second candle. Only this one character. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 33
        beat="Ветеранът е на прага с малка торта. „Password?“ — „Cake.“ — „That's… correct.“ — „Nobody should be alone in a bunker on his birthday.“",
        cast=["HERO_V1", "GRANDPA_G6"], face_extra=LEGS_HIDDEN + SAME_FACE, wording=TUB_WORDS,
        set_text=("SET LOCK: one attached picture is the starting frame with both characters. Another shows the SAME bathroom at night EMPTY, from the same camera, and is used only for the set. Copy "
                  "its sea-green tiles, its single white bathtub full of orange-labeled bean cans, its foil-covered window, its half-open wooden door and its darkness. Nothing in the room is redesigned, "
                  "replaced or added in any shot: no second bathtub, no shower head, no pipe, no mirror, no lamp. "),
        loc=birthday_room("Places in this clip: the bathtub stands at the left and in the middle along the back wall, the half-open door with the warm hallway behind it is at the right. The washing "
                          "machine, the TV and the hanging helmet are outside the picture.",
                          "hallway light #F3C98B, cake cream #F4EDE0, candle blue #6FA8DC, flame #FFC46B, candle pale yellow #F2D98B"),
        sound=("the hush of the night, a short creak of the wooden door at 0.2 seconds, two slow soft steps after 5 seconds; no music."),
        state=("A moment later. The wish has been heard: somebody has knocked, and it is not the police. The last time HERO_V1 asked for a password at a door, he was arrested. State carried in: his only "
               "candle is blown out and the room is dark."),
        props=(HERO_IN_TUB_RIGHT + "He holds " + CAN_CANDLE + "; this candle is out, without a flame. GRANDPA_G6 wears only his one white medal and holds, in both rounded hands at the height of his "
               "waist, below the medal, " + CAKE + ". The wooden door stands half open from the first frame, GRANDPA_G6 stands in the opening and does not touch the door."),
        light=("night; warm soft light #F3C98B from the hallway behind GRANDPA_G6, the small warm candle flame #FFC46B on the cake lights his face from below and later the face of HERO_V1, the ceiling bulb "
               "is off, low exposure, medium-high contrast, warm white balance; both shots equally dark, never daylight."),
        staging=("Low three-quarter view from the floor at the front right of the room, near the door, looking up a little: GRANDPA_G6 with the glowing cake is large at the right in the half-open door, "
                 "turned three-quarter to the left; HERO_V1 is smaller, farther back at the left in the bathtub, turned three-quarter to the right. Both faces are fully visible with both eyes, with "
                 "wide clear space between the two bodies. ON SCREEN and CAMERA AXIS LOCK: HERO_V1 always at the left in the tub, GRANDPA_G6 always at the right; nobody changes sides."),
        shots=[
            "SHOT 1 (0.0-4.9s) — LOW THREE-QUARTER TWO-SHOT, static: HERO_V1 sits stiffly in the dark and asks strictly; GRANDPA_G6 looks down at his cake, then at him, and answers seriously. HERO_V1 "
            "needs a moment and gives in. Visible: HERO_V1, GRANDPA_G6.",
            "SHOT 2 (4.9-10.0s) — MEDIUM TWO-SHOT from the same side: GRANDPA_G6 stands two small steps closer, still well away from the tub, and slowly holds out the cake with both hands while he "
            "speaks; the warm light of the flame reaches HERO_V1's face. HERO_V1 lets his can sink onto the pile and does not answer, his mouth closed. Visible: HERO_V1, GRANDPA_G6.",
        ],
        lines=[("0.8-1.4", "HERO_V1", "strict, a little too loud, careful", "Password?"),
               ("2.0-2.6", "GRANDPA_G6", "calm, serious", "Cake."),
               ("3.3-4.3", "HERO_V1", "small voice, a pause in the middle", "That's... correct."),
               ("5.4-9.1", "GRANDPA_G6", "warm, slow, simple", "Nobody should be alone in a bunker on his birthday.")],
        final=("Medium two-shot: GRANDPA_G6 at the right holding out the small cake with the burning candle, HERO_V1 at the left in the tub, the warm light on his face, both still." + END_HOLD),
        next_open=("a little later, a medium view at the height of the tub: GRANDPA_G6 sits on the front rim of the bathtub at the right with HERO_V1's olive-green helmet in his lap; the cake and the bean can "
                   "stand side by side on a wooden board, now with two burning candles; HERO_V1 listens at the left."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME small bathroom as in the attached picture but at night, the lamp off. Low three-quarter view from the floor near the door. "
               "At the right, large, standing in the half-open wooden door with warm hallway light behind him: GRANDPA_G6 exactly as on his saved picture, the same smooth white #FFFFFF toy-like figure with "
               "the same simple round face as the main character, ONE large round white medal on a short wide ribbon on the chest; in both simple rounded white hands, below the medal, he holds one small "
               "round cake with white cream and exactly one thin blue burning candle. At the left, smaller and farther back: " + HERO_BARE + ", sitting up to his waist among orange-labeled bean cans "
               "#E07A2F in the white bathtub, turned three-quarter to the right toward the door, holding one open bean can with one thin pale yellow candle that is NOT burning. Both eyes and the whole "
               "mouth of each face visible, wide clear space between them. Silver foil on the window between them. Only these two characters. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 34
        beat="Емоционален момент 2, на ръба на ваната, с каската на героя в скута. „I was in a real war. Nobody was prepared. We were scared kids.“ Слага ръка върху каската като върху детска глава.",
        cast=["HERO_V1", "GRANDPA_G6"], face_extra=LEGS_HIDDEN + SAME_FACE + " The olive-green helmet is only held in his lap; nobody wears it.", set_text=ROOM_ONLY, wording=TUB_WORDS + ONE_TUB,
        loc=birthday_room("Places in this clip: seen from the front of the room, HERO_V1 sits in the bathtub at the left, GRANDPA_G6 sits on the front rim of the bathtub at the right, his "
                          "short legs hanging down in front of the tub, the wooden board lies across the tub between them; the foil window is behind them, and the half-open wooden door with the warm hallway is behind GRANDPA_G6 at the right. The washing machine and the TV are outside the picture.",
                          "hallway light #F3C98B, cake cream #F4EDE0, candle blue #6FA8DC, flame #FFC46B, candle pale yellow #F2D98B"),
        sound=("near silence: the tiny crackle of two candles, one quiet dull tap when his hand comes to rest on the helmet; no music."),
        state=("A little later the same night. The neighbor has lit HERO_V1's candle again with his own, has taken the helmet from its hook and has sat down. For weeks everybody has shouted about a war; he "
               "is the only one who has been in one, and he speaks quietly. State carried in: HERO_V1 has asked him nothing; he only listens."),
        props=(HERO_IN_TUB_RIGHT + "His rounded hands rest on the cans. A plain wooden board #A0703F lies across the tub between the two; on it stand side by side " + CAKE + ", and " + CAN_CANDLE +
               ", burning again with one small warm flame, its round metal lid standing open. GRANDPA_G6 wears only his one white medal; HERO_V1's olive-green helmet #556B2F lies in his lap, round side up, held with both rounded hands; the medal hangs on his chest right above it."),
        light=NIGHT_TALK,
        staging=("Medium two-shot from the front at the height of the tub rim: GRANDPA_G6 is large at the right, sitting on the rim, his face almost from the front, turned a little to the left; HERO_V1 is at the left in the tub, his "
                 "face almost from the front, turned a little to the right; the two burning candles on the board are between them, lower than both faces. Both faces are fully visible with both eyes, clear space between the "
                 "bodies. ON SCREEN and CAMERA AXIS LOCK: HERO_V1 always at the left, GRANDPA_G6 always at the right; nobody changes place."),
        shots=[
            "SHOT 1 (0.0-4.0s) — MEDIUM TWO-SHOT, static: GRANDPA_G6 looks down at the helmet in his lap, turns it a little in his hands and begins quietly. HERO_V1 looks at him, not moving. Visible: "
            "HERO_V1, GRANDPA_G6.",
            "SHOT 2 (4.0-10.0s) — CLOSER TWO-SHOT from the same side, very slow push-in: GRANDPA_G6 speaks without looking up, with a long pause between the sentences. With the last sentence he lays one "
            "rounded hand on top of the helmet, gently, as if on the head of a child, and leaves it there. HERO_V1 slowly lowers his giant head toward the helmet, mouth closed. Visible: HERO_V1, "
            "GRANDPA_G6.",
        ],
        lines=[("1.0-3.2", "GRANDPA_G6", "quiet, plain, no drama", "I was in a real war."),
               ("4.7-6.0", "GRANDPA_G6", "slow, plain", "Nobody was prepared."),
               ("7.0-8.6", "GRANDPA_G6", "very soft, warm", "We were scared kids.")],
        final=("Closer two-shot: GRANDPA_G6 at the right with one hand resting on the olive-green helmet in his lap, HERO_V1 at the left looking at that hand, the two small flames between them." + END_HOLD),
        next_open=("later the same night, a close view at the height of the two candles, now burned halfway down: the flames are in the middle of the foreground, HERO_V1 behind them at the left, GRANDPA_G6 behind "
                   "them at the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME small bathroom as in the attached picture but at night, the lamp off, lit only by two small candle flames and a little warm "
               "light from the right. Medium two-shot from the front at the height of the bathtub rim. At the right, large, sitting on the front rim of the white bathtub with his short legs hanging down: GRANDPA_G6 "
               "exactly as on his saved picture, the same smooth white #FFFFFF toy-like figure with the same simple round face as the main character, ONE large round white medal on a short wide ribbon on the "
               "chest; he holds an olive-green military helmet #556B2F in his lap with both simple rounded white hands and looks down at it, nothing on his head. At the left, in the tub: " + HERO_BARE +
               ", sitting up to his waist among orange-labeled bean cans #E07A2F, turned three-quarter to the right, looking at him, nothing on his head. Between them on a plain wooden board across the tub: one "
               "small round white cake with one thin blue burning candle, and one open bean can with one thin pale yellow burning candle. Both eyes and the whole mouth of each face visible, clear space "
               "between the bodies. Only these two characters. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 35
        beat="„What saved us were people who kept talking.“ — „So the beans won't save me.“ — „Beans helped. A little.“ Двамата вдигат по една консерва за наздраве.",
        cast=["HERO_V1", "GRANDPA_G6"], face_extra=LEGS_HIDDEN + SAME_FACE, set_text=ROOM_ONLY, wording=TUB_WORDS + ONE_TUB,
        loc=birthday_room("Places in this clip: seen from the front of the room, HERO_V1 sits in the bathtub at the left, GRANDPA_G6 sits on the front rim of the bathtub at the right, the wooden board with "
                          "the two candles is in the middle in front of them; the foil window is behind them between the two heads, and the edge of the wooden door is behind GRANDPA_G6 at the right. The washing machine, the TV and the helmet are outside the picture.",
                          "hallway light #F3C98B, cake cream #F4EDE0, candle blue #6FA8DC, flame #FFC46B, candle pale yellow #F2D98B"),
        sound=("near silence: the tiny crackle of two candles, the soft scrape of a can taken from the pile; the two raised cans do not touch; no music."),
        state=("Later the same night; the candles have burned halfway down. The neighbor gives him the only advice in the whole film that costs nothing. HERO_V1 looks at the four hundred cans for which he "
               "has given up his savings, his job and his name. State carried in: he is no longer alone tonight."),
        props=(HERO_IN_TUB_RIGHT + "His rounded hands rest on the cans. On the plain wooden board #A0703F stand side by side " + CAKE + ", and " + CAN_CANDLE + ", also burning; both candles are only half "
               "as long as before. GRANDPA_G6 wears only his one white medal; his hands rest in his empty lap. One closed bean can lies on the pile within reach of each of them."),
        light=NIGHT_TALK,
        staging=("Close view from the front at the height of the candle flames: the cake and the bean can with the two small flames are sharp in the middle of the foreground; right behind them, large, HERO_V1 at the "
                 "left, his face almost from the front, turned a little to the right, and GRANDPA_G6 at the right, his face almost from the front, turned a little to the left. No flame or candle covers a face; both faces are fully visible with both eyes, clear "
                 "space between the bodies. ON SCREEN and CAMERA AXIS LOCK: HERO_V1 always at the left, GRANDPA_G6 always at the right; nobody changes place."),
        shots=[
            "SHOT 1 (0.0-4.4s) — CLOSE TWO-SHOT at candle height, static: GRANDPA_G6 looks at the flames, then at HERO_V1, and speaks slowly. HERO_V1 listens, mouth closed. Visible: HERO_V1, "
            "GRANDPA_G6.",
            "SHOT 2 (4.4-10.0s) — MEDIUM TWO-SHOT from the same side, static, the bathtub full of orange cans visible again: HERO_V1 lowers his giant head, looks over all the cans around him and draws his conclusion. GRANDPA_G6 thinks about it "
            "honestly, takes one can from the pile with one rounded hand and raises it a little, like a glass, while he answers; HERO_V1 takes one can too and raises it the same way. The two cans stay "
            "apart and never touch. Visible: HERO_V1, GRANDPA_G6.",
        ],
        lines=[("0.7-3.8", "GRANDPA_G6", "warm, slow, certain", "What saved us were people who kept talking."),
               ("4.9-6.7", "HERO_V1", "quiet, matter-of-fact", "So the beans won't save me."),
               ("7.4-9.0", "GRANDPA_G6", "dry, kind, a pause in the middle", "Beans helped. A little.")],
        final=("Medium two-shot: HERO_V1 at the left and GRANDPA_G6 at the right, each with one raised bean can like a glass, the two half-burned candles between them, both calm." + END_HOLD),
        next_open=("the next morning, a low front view: the small black TV on the washing machine is large in the left foreground with ANCHOR_G1 behind his news desk on the screen; HERO_V1 in his olive-green helmet "
                   "sits in the bathtub at the right, a spoon of beans halfway to his mouth."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME small bathroom as in the attached picture but at night, the lamp off, lit only by two small candle flames and a little warm "
               "light from the right. Close view from the front at the height of the flames. In the middle of the foreground on a plain wooden board: one small round white cake with one short half-burned blue "
               "candle, and one open bean can with one short half-burned pale yellow candle, both burning. Behind them at the left: " + HERO_BARE + ", sitting among orange-labeled bean cans #E07A2F in the "
               "white bathtub, turned three-quarter to the right. Behind them at the right, sitting on the rim of the bathtub: GRANDPA_G6 exactly as on his saved picture, the same smooth white #FFFFFF "
               "toy-like figure with the same simple round face as the main character, ONE large round white medal on a short wide ribbon on the chest, turned three-quarter to the left, his hands empty. "
               "The candles are lower than the mouths and cover no face; both eyes and the whole mouth of each face visible, clear space between the bodies. Only these two characters. " + FRAME_CLEAN),
    ),
]

# ---------------------------------------------------------------- day 8 (29.12.2026): clips 36-40, peace breaks out; no new characters on screen (PRODUCER_G9 is only heard in 40)
PLACE_ONLY = ("SET LOCK: the starting frame is the only picture of this place. In every shot it stays the same place with the same walls, furniture, objects and light; nothing is added, replaced "
              "or moved unless a shot below says so. ")
NO_FEET = (" In this clip HERO_V1's legs are hidden behind the {what} or below the picture in every shot; nothing at all is worn on the visible part of his body.")
CLEAN_BUT = lambda allowed: FRAME_CLEAN.replace("No text, letters, numbers, names, logos or watermarks.", f"No text, letters or numbers except {allowed}; no names, no logos, no watermarks.")
assert "except X" in CLEAN_BUT("X")
PEACE_BOX = ("one small open cardboard box #B88A5A with one white toy dove #FFFFFF sitting in it, the dove holds one short green olive branch #7C9A4B in its beak, no words on the box")
# the two shops exactly as on clip37-frame and clip38-frame (the shared SUPERMARKET and WEAPON_SHOP stay as they were for clips 6-9)
CAN_LABEL = "orange label #E07A2F with a red band, the one white word BEANS and a picture of a bowl of beans"
CHECKOUT_NOW = dict(SUPERMARKET, desc=("realistic dimensional 3D bright neighborhood supermarket, the same one as before, at the checkout: one long black conveyor belt #2B2B2B with a steel edge, a till screen at the left, "
    "pale gray shelves with small colorful packages and a row of glass-door refrigerators in soft focus behind, cold fluorescent ceiling light #F4F7F9; the only printed word anywhere is BEANS on the can labels, the only digits are on "
    "the small LED display. Places never change: CASHIER_G3 stands behind the checkout counter at the left; HERO_V1 stands at the customer side at the right, behind his cart."))
SHOP_NOW = dict(WEAPON_SHOP, desc=("realistic dimensional 3D small, dark, cozy hunting-and-survival shop, the same one as before: dark reddish-brown wood-paneled walls #7A5533, a long wooden counter #5C3D22, a brown pegboard with "
    "archery bows and one old wooden crossbow at the left, plain cardboard boxes on a low shelf, two hanging lamps with round green metal shades, an olive camouflage net #5B6B3A in the upper right corner, one camouflage backpack and "
    "two black oil lanterns on the wall, one green camping lantern on the counter end at the right, low warm tungsten light #FFC98A; no firearms, no legible signs or words. Places never change: SELLER_G4 stands behind the counter "
    "at the left; HERO_V1 stands on the customer side in front of it at the right."))
BENCH_NOW = dict(
    desc=("realistic dimensional 3D quiet little city square in the evening, the same bench as before: one long dark wooden park bench #5A4636 with black iron armrests #26292C on gray cobblestones "
          "#6B6A68, one black street lamp with warm light #FFD08A behind the bench at the left, a few bare trees #4A4038 and far behind them soft blurred old town houses with warm lit windows #E9B872 "
          "against a dark blue evening sky #2C3E57; no legible signs or words anywhere. Places never change: HERO_V1 sits near the right end of the bench; the small cardboard box stands on "
          "the seat beside him at the left; the rest of the long bench at the left of the screen, under the lamp, is empty."),
    palette=("bench #5A4636, iron #26292C, cobblestones #6B6A68, lamp light #FFD08A, trees #4A4038, windows #E9B872, sky #2C3E57, phone #1E1E24, call buttons green #34C759 and red #E53935, "
             "cardboard #B88A5A, olive branch #7C9A4B, ankle monitor #1B1D20"),
)
MEETING_NOW = dict(
    desc=("realistic dimensional 3D modern glass-walled office meeting room in daylight, the same room as before: glass walls #BFD4E0, gray carpet #6E7378, a long white meeting table #EDEDED with "
          "black office chairs #2B2B2B, a projector screen in a black frame at the far end of the table at the left, neighboring glass office buildings behind the glass walls. Places never change: BOSS_G2 stands beside the projector "
          "screen at the left; TRAINER_G5 sits at the right on the chair that used to be HERO_V1's; HERO_V1 stands behind the table in the middle, between them; all other chairs are empty."),
    palette=("glass #BFD4E0, carpet #6E7378, table #EDEDED, chairs #2B2B2B, daylight #F5F8FA, skyline gray-blue #8FA3B5, sand in the photo #CDB98F, fog in the photo #C9CFCF, helmet in the photo "
             "#556B2F, lanyard blue #2F80ED, badge card white #FAFAFA with blue stripe #2F80ED"),
)
CLIPS += [
    dict(  # ------------------------------------------------------------ 36
        beat="Мирът, сутринта в банята. Водещият: „Breaking: peace agreement signed. We apologize for the inconvenience.“ Лъжицата спира на половината път (като в клип 2), гривната изпиуква. „Can I return beans?“",
        cast=["HERO_V1", "ANCHOR_G1"],
        face_extra=(" In this clip HERO_V1 also wears his olive-green helmet on top of his head and one black ankle monitor on one leg; these are the only extra things on any character."),
        set_text=ROOM_ONLY.replace("every shot keeps the darkness of the starting frame", "every shot keeps the light of the starting frame"),
        wording=ONE_TUB + [
            ("no skin color, no wrinkles, no hair, no separate fingers, no clothes and no shoes; only the one approved marker is worn.",
             "a simple plain toy surface, no wrinkles, no hair, no separate fingers; only the one approved marker is worn."),
            ("(every white character, every shot): bare hands. The arm", "(every white character, every shot): plain toy hands. The arm"),
            ("; his other leg is bare. It stays", "; the other leg has nothing on it. It stays"),
            (" and nothing else: a flat black strap", ": a flat black plastic band"),
            ("one small black box and one tiny red light #E53935, closed around", "one small black plastic case and one tiny red signal light #E53935, worn around")],
        loc=birthday_room("Places in this clip: the washing machine with the small black TV is at the left in the foreground; HERO_V1 sits in the bathtub at the right behind it, facing the TV, his feet "
                          "toward the TV; the foil window is on the back wall above the tub. The door and the helmet hook are outside the picture in every shot.",
                          "morning light #DCE6EE, news red #C8102E, news navy #14213D, spoon #B9BEC3, ankle monitor #1B1D20, tiny light #E53935"),
        presence=("in the starting still — HERO_V1 in the bathtub and ANCHOR_G1 only inside the TV screen. Nobody else enters or leaves. No unannounced extra and no second main hero."),
        sound=("the calm voice of the TV, a small clink of the spoon against the can at the start, then silence; one short soft electronic beep from the ankle monitor at 6.6 seconds; no music."),
        state=("The next morning. The neighbor has gone home, and HERO_V1 is having beans for breakfast in his bunker, almost happy. Then the TV that started everything tells him it is over, and says it "
               "like bad news. He has given up his savings, his job and his name for a war that is not coming. State carried in: he put his helmet on again this morning."),
        props=("HERO_V1 wears his olive-green military helmet #556B2F on top of his giant head, a little tilted, the strap hanging loose. " + ANKLE_ON + " Here he faces the left of the screen, so this leg "
               "is the one nearer to the viewer; both short legs lie stretched out on the bean cans in front of him. In one rounded hand he holds one open bean can with its orange label #E07A2F, in the "
               "other one plain metal spoon #B9BEC3 with a few beans #9C4A2A, raised halfway to his mouth. The small black TV #1A1A1A on the washing machine shows ANCHOR_G1 from the chest up "
               "behind his news desk, the same navy studio #14213D with red #C8102E banners as before, and a plain world map without arrows; no words, letters or numbers on the screen."),
        light=("early morning: thin pale cool daylight #DCE6EE around the edges of the foil, the blue glow of the TV on HERO_V1's face as the key light, the ceiling bulb is off, medium-low exposure, "
               "medium contrast, cool-neutral white balance."),
        staging=("Low view from the front of the room at the height of the bathtub rim: the TV is large and sharp in the left foreground, turned three-quarter to the camera, ANCHOR_G1 inside its screen facing the "
                 "viewer; behind it at the right HERO_V1 sits in the bathtub, his face in three-quarter view with both eyes and the whole mouth visible under the helmet, the spoon halfway to his mouth. ON "
                 "SCREEN and CAMERA AXIS LOCK: the TV always at the left, HERO_V1 always at the right."),
        shots=[
            "SHOT 1 (0.0-5.7s) — LOW MEDIUM-WIDE, static: ANCHOR_G1 lowers his head a little, as if somebody had died, and reads the news with deep regret. At the word 'signed' HERO_V1's spoon stops in "
            "mid-air, halfway to his open mouth, and stays there. Only ANCHOR_G1 speaks. Visible: ANCHOR_G1 (inside the TV), HERO_V1.",
            "SHOT 2 (5.7-10.0s) — MEDIUM on HERO_V1 from the same side, static, the blue TV glow on him, his nearer leg with the ankle monitor on the cans in the lower left of the picture: he does not move, the spoon is still in "
            "the air. The ankle monitor blinks once and beeps once. Then his giant head slowly turns down toward the hundreds of cans around him, and he asks the TV politely. Visible: HERO_V1, the ankle monitor.",
        ],
        lines=[("0.6-2.8", "ANCHOR_G1", "deep regret, like very sad news", "Breaking: peace agreement signed."),
               ("3.2-5.2", "ANCHOR_G1", "formal, sorry", "We apologize for the inconvenience."),
               ("8.0-9.2", "HERO_V1", "small, polite, honestly worried", "Can I return beans?")],
        final=("Medium: HERO_V1 at the right in his crooked helmet among the bean cans, the spoon still in mid-air, his mouth closed, looking toward the TV off screen-left." + END_HOLD),
        next_open=("later that day at the supermarket checkout, a low close view along the black conveyor belt: one single orange bean can stands on the belt in the foreground, CASHIER_G3 behind the "
                   "counter at the left, HERO_V1 with his heaped cart at the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME small bathroom as in the attached picture, early morning, dim: thin pale cool daylight around the edges of the silver foil on "
               "the window, no lamp. Low front view at the height of the bathtub rim. Left foreground, large and sharp: a small old black tube TV #1A1A1A on a white washing machine; on its screen ANCHOR_G1 exactly "
               "as on his saved picture, a smooth white #FFFFFF toy-like figure with ONE small white microphone on the chest, behind a news desk in a navy studio #14213D with red #C8102E banners and a plain world map, facing the "
               "viewer, no words on the screen. Right, behind the TV: " + HERO_BARE.replace(", no accessory)", ")") + ", sitting on top of orange-labeled bean cans #E07A2F in the one white bathtub, facing the TV, "
               "three-quarter view, both eyes and the whole mouth visible. He wears an olive-green military helmet #556B2F on top of his head, a little tilted. He holds one open bean can in one simple rounded white hand and a "
               "metal spoon with beans in the other, the spoon raised halfway to his mouth. His two short legs lie stretched out on the cans toward the TV; around the leg nearer to the viewer, just above the foot, one "
               "black ankle monitor: a flat black strap with a small black box and one tiny red light. Blue TV glow on his face. Only one bathtub. Only these two characters, one of them only on the TV. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 37
        beat="Супермаркетът. „I'd like to return an apocalypse.“ — „No returns on apocalypse items.“ Лентата му връща консервата. Таблото пада от $3 на $0.20: „Peace pricing.“",
        cast=["HERO_V1", "CASHIER_G3"], loc=CHECKOUT_NOW, set_text=PLACE_ONLY,
        face_extra=NO_FEET.format(what="counter and the cart"),
        wording=[("the same size from the first to the last frame; the forehead", "the same size from the first to the last frame (only CASHIER_G3 keeps her bored look: the same dark ovals with a flat straight "
                  "upper edge); the forehead")],
        presence="in the starting still — HERO_V1, CASHIER_G3. Nobody else enters or leaves. No other customers; no unannounced extra and no second main hero.",
        sound=("a quiet supermarket hum, one click of a button, the soft motor of the conveyor belt, a small tap when the can stops, one short electronic beep when the price changes; no music."),
        state=("Later the same day. HERO_V1 has brought back everything he bought when prices went up because of the war. State carried in: three weeks ago this same cashier watched the price jump from "
               "one to three dollars while he was reaching for a can, and he paid with his savings; this morning peace was signed."),
        props=("HERO_V1 wears nothing: no helmet. His shopping cart #A9B0B7, heaped high with closed bean cans, stands in front of him at the right, both his rounded hands rest on its handle. Every can has the same " + CAN_LABEL + ". On the black "
               "conveyor belt #2B2B2B in the middle of the foreground stands exactly ONE bean can. On a thin pole on the counter between them, a small black LED price display shows the red digits $3 #FF3B30. CASHIER_G3 stands behind the counter in her one white apron, one rounded hand beside a small gray button; the till stands next to her."),
        light=("cold even fluorescent ceiling light #F4F7F9, a small red glow of the LED display, bright exposure, low contrast, cool-neutral white balance."),
        staging=("Low close view along the conveyor belt at belt height: the single orange can is large and sharp in the middle of the foreground; behind the counter at the left CASHIER_G3, at the right on "
                 "the customer side HERO_V1, both turned three-quarter to the camera, both faces fully visible with both eyes; the red $3 on the small display between them, clearly readable, not covered by anything. ON SCREEN and "
                 "CAMERA AXIS LOCK: CASHIER_G3 always at the left behind the counter, HERO_V1 always at the right in front of it."),
        shots=[
            "SHOT 1 (0.0-6.4s) — LOW CLOSE VIEW along the belt, static: HERO_V1 states his wish as politely as at a bank. CASHIER_G3 does not even look at the can. She answers, then presses the small button once; the "
            "belt starts to run backward, and the single can rides slowly along the belt to the right, standing upright, and stops right in front of HERO_V1's cart. Visible: CASHIER_G3, HERO_V1, the can.",
            "SHOT 2 (6.4-10.0s) — CLOSER TWO-SHOT from the same side, static, the LED display large in the middle, CASHIER_G3's whole face at the left of it, HERO_V1's whole face at the right of it: at 7.1 seconds the red digits "
            "change once from $3 to $0.20 and stay there. HERO_V1 looks at the number, then at his heaped cart. CASHIER_G3 says her two words without any expression. Visible: CASHIER_G3, HERO_V1, the display.",
        ],
        lines=[("0.6-2.6", "HERO_V1", "polite, completely serious", "I'd like to return an apocalypse."),
               ("3.2-5.0", "CASHIER_G3", "flat, bored, by heart", "No returns on apocalypse items."),
               ("8.0-9.1", "CASHIER_G3", "deadpan, matter-of-fact", "Peace pricing.")],
        final=("Closer two-shot: the red $0.20 in the middle, CASHIER_G3 expressionless at the left, HERO_V1 at the right looking down at his cart full of cans." + END_HOLD),
        next_open=("an hour later in the hunting-and-survival shop, a close view at counter height: a black crossbow lies in its open cardboard box in the foreground, SELLER_G4 behind the counter at the left bends over it, "
                   "HERO_V1 waits at the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, at the SAME supermarket checkout as in the attached picture but seen from a NEW camera position: low, just above the black conveyor belt "
               "#2B2B2B, looking along it. In the middle of the foreground, large and sharp, exactly ONE bean can (" + CAN_LABEL + ") stands on the empty belt. Behind the counter at the left: CASHIER_G3 exactly as on her saved picture, "
               "a smooth white #FFFFFF toy-like figure with ONE plain white apron and bored half-closed dark eyes, one rounded hand on the counter beside a small gray button. At the right, on the customer side: " + HERO_BARE + ", next to a metal shopping cart heaped high "
               "with the same orange bean cans, looking hopefully at the cashier. Between them on a thin pole a small black LED display with the red digits $3 #FF3B30, clearly readable. Pale gray shelves behind, cold fluorescent light "
               "#F4F7F9. Both eyes and the whole mouth of each face visible. Only these two characters. " + CLEAN_BUT("the red $3 on the display and the word BEANS on the cans")),
    ),
    dict(  # ------------------------------------------------------------ 38
        beat="Оръжейният магазин. „Used once. Slightly embarrassed. Twenty bucks.“ На тезгяха вече има пакет за мир (гълъб играчка и маслинова клонка): „What's that?“ — „Starter peace bundle. Also twenty bucks.“ Банкнотата се връща при продавача.",
        cast=["HERO_V1", "SELLER_G4"], loc=SHOP_NOW, set_text=PLACE_ONLY,
        face_extra=(" Only SELLER_G4 has his one white handlebar mustache, directly above his mouth; the surface between his eyes and the mustache is flat and empty." + NO_FEET.format(what="counter")),
        presence="in the starting still — SELLER_G4, HERO_V1. Nobody else enters or leaves. No other customers; no unannounced extra and no second main hero.",
        sound=("a quiet old shop, one soft creak of the wooden counter, the whisper of a paper banknote sliding over wood, twice; no music."),
        state=("An hour later. HERO_V1 tries to sell the rest of his war. State carried in: on this same counter the 'starter apocalypse bundle' used to stand, most popular that week; the supermarket has just "
               "refused to take back his beans. The seller changed his window display as fast as the news changed its headline."),
        props=("In the foreground on the wooden counter lies one long open cardboard box with one black crossbow #2B2B2B lying flat inside it, as a used product, with no arrows; nobody takes it out or touches its "
               "string. Behind it on the counter, between the two characters, stands " + PEACE_BOX + ". SELLER_G4 rests one rounded hand on the edge of the crossbow box and holds one plain green paper banknote "
               "#8FB08A in the other, with no readable print on it. HERO_V1 wears nothing: no helmet; one empty rounded hand lies on the edge of the counter near the dove box, his other arm hangs down."),
        light=("warm tungsten light #FFC98A from hanging lamps above the counter, soft wood bounce, medium exposure, medium contrast, warm white balance."),
        staging=("Close view at counter height from the customer side: the open crossbow box fills the lower foreground; behind the counter at the left SELLER_G4, large, bending a little over the box; at the right HERO_V1 in "
                 "front of the counter; the small box with the white dove stands on the counter between them, clearly visible. Both faces turned three-quarter to the camera, both eyes and both mouths visible. ON SCREEN and CAMERA AXIS "
                 "LOCK: SELLER_G4 always at the left, HERO_V1 always at the right; nobody changes sides of the counter."),
        shots=[
            "SHOT 1 (0.0-4.9s) — CLOSE VIEW at counter height, static: SELLER_G4 inspects the crossbow like a used car, with three short verdicts, and at the last one he lays the banknote on the counter and slides it slowly toward "
            "HERO_V1. HERO_V1 watches the banknote come. Visible: SELLER_G4, HERO_V1, the crossbow box, the dove box.",
            "SHOT 2 (4.9-10.0s) — MEDIUM TWO-SHOT from the same side, static: HERO_V1 lays one rounded hand on the banknote, then notices the white dove in its box and points at it with his other hand. SELLER_G4 answers "
            "proudly and, while he speaks, gently pulls the same banknote back out from under HERO_V1's hand to his own side of the counter; then he pushes the box with the dove in front of HERO_V1. The banknote never leaves the "
            "counter. Visible: SELLER_G4, HERO_V1, the banknote, the dove box.",
        ],
        lines=[("0.6-4.1", "SELLER_G4", "warm, slow, honest, with two pauses", "Used once. Slightly embarrassed. Twenty bucks."),
               ("5.6-6.3", "HERO_V1", "quiet, curious", "What's that?"),
               ("6.9-9.2", "SELLER_G4", "proud, warm, the same sales voice as before", "Starter peace bundle. Also twenty bucks.")],
        final=("Medium two-shot: SELLER_G4 at the left with one hand flat on the banknote on his side of the counter; HERO_V1 at the right with the small box and the white dove in front of him, his hand still lying where the "
               "money was." + END_HOLD),
        next_open=("the next morning in the glass-walled office meeting room: BOSS_G2 beside the projector screen at the left, HERO_V1 standing behind the white table in the middle, TRAINER_G5 sitting on HERO_V1's old "
                   "chair at the right."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME small hunting-and-survival shop as in the attached picture but seen from a NEW camera position: close, at the height of the wooden counter "
               "#5C3D22. In the lower foreground one long open cardboard box with one black crossbow lying flat inside, a used product, no arrows. Behind the counter at the left, large: SELLER_G4 exactly as on his saved picture, a smooth white "
               "#FFFFFF toy-like figure with ONE white handlebar mustache, bending a little over the box, one simple rounded white hand on its edge, one plain green paper banknote in the other hand. At the right, in front of the counter: " + HERO_BARE +
               ", waiting, one rounded hand on the edge of the counter, nothing on his head. On the counter between them, clearly visible: " + PEACE_BOX + ". The room is small, dark and cozy: reddish-brown wood paneling #7A5533, a pegboard with old bows at the left, two hanging lamps with green metal shades, "
               "black oil lanterns, one camouflage backpack, an olive camouflage net in the upper right corner, low warm light #FFC98A. Both eyes and the whole mouth of each face visible, clear space between the bodies. Only these two characters. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 39
        beat="Офисът, заседателната зала от клип 4. На стола му седи фитнес инфлуенсърът, на екрана е падането му в пясъка. „Is my job still here?“ — „Meet our new Head of Resilience.“ — „Bro! Thanks for the content!“ Инфлуенсърът придърпва служебната му карта.",
        cast=["HERO_V1", "BOSS_G2", "TRAINER_G5"], loc=MEETING_NOW, set_text=PLACE_ONLY,
        face_extra=(" BOSS_G2 has only his white necktie, TRAINER_G5 has only his white sweatband around the head; HERO_V1 has neither." + NO_FEET.format(what="white table")),
        presence=("in the starting still — BOSS_G2, HERO_V1, TRAINER_G5. HERO_V1 also appears ONLY as a small still photo on the projector screen; the photo never moves and never speaks. Nobody else enters or leaves. No unannounced extra and "
                  "no second main hero in the room."),
        sound=("a quiet office hum, one soft creak of an office chair, the light scrape of a plastic card sliding over the table; no music."),
        state=("The next morning. The war is off, so HERO_V1 comes back to the job he quit. State carried in: in this room he once asked whether there would be a next quarter; there is one. His fall in the park, filmed by "
               "TRAINER_G5, has millions of views, and the company now teaches resilience with it."),
        props=("The projector screen shows one still photo: the small white figure of HERO_V1 sitting in the sand of a foggy park with a crooked olive-green helmet, no words, letters or numbers. TRAINER_G5 sits on HERO_V1's old "
               "chair at the table. On the white table in front of TRAINER_G5 lies HERO_V1's old ID badge: a white card with a blue stripe on a blue lanyard #2F80ED, no words on it; one blank gray sheet of paper lies beside it and stays there. HERO_V1 wears nothing and holds nothing. "
               "BOSS_G2 holds nothing."),
        light=("bright soft daylight #F5F8FA from the window wall, cool projector glow on the screen, bright exposure, low contrast, neutral white balance."),
        staging=("Medium-wide view across the white table at sitting eye height: the projector screen with the photo is at the left in the background and BOSS_G2 stands in front of its left edge without covering the photo; HERO_V1 stands behind the table in the middle; TRAINER_G5 "
                 "sits at the table at the right, leaning back, the blue badge on the table in front of him. All three faces turned three-quarter to the camera, both eyes visible, clear space between the bodies. ON SCREEN and CAMERA "
                 "AXIS LOCK: BOSS_G2 always at the left, HERO_V1 always in the middle, TRAINER_G5 always at the right; nobody changes place."),
        shots=[
            "SHOT 1 (0.0-5.5s) — MEDIUM-WIDE, static: HERO_V1 asks carefully, looking at BOSS_G2. BOSS_G2 answers with a big happy open-palm gesture toward the chair at the right, as if this were wonderful news for everybody. HERO_V1 "
            "slowly turns his giant head to the chair. Visible: BOSS_G2, HERO_V1, TRAINER_G5.",
            "SHOT 2 (5.5-10.0s) — MEDIUM TWO-SHOT from the same side, static, HERO_V1 at the left of the picture, TRAINER_G5 at the right, the blue badge on the table between them: TRAINER_G5 thanks him with both thumbs up. HERO_V1 "
            "silently reaches for his old badge; just before he touches it, TRAINER_G5 lays one rounded hand on it and slides it over to himself, still friendly. HERO_V1's hand stays alone on the empty table. Visible: "
            "HERO_V1, TRAINER_G5, the badge.",
        ],
        lines=[("0.6-2.1", "HERO_V1", "careful, hopeful, small", "Is my job still here?"),
               ("2.8-5.0", "BOSS_G2", "upbeat, proud, unbothered", "Meet our new Head of Resilience."),
               ("5.9-7.6", "TRAINER_G5", "loud, honestly grateful", "Bro! Thanks for the content!")],
        final=("Medium two-shot: HERO_V1 at the left with his hand on the empty white table, TRAINER_G5 at the right on the chair with the blue badge under his hand, smiling." + END_HOLD),
        next_open=("the evening of the same day, a low close view along the seat of the park bench: the small cardboard box with the white toy dove stands in the left foreground, HERO_V1 sits behind it at the right with a glowing "
                   "phone in his hand."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME bright glass-walled office meeting room as in the attached picture, medium-wide view across the long white table #EDEDED at sitting eye height. At the left "
               "in the background: a projector screen showing only one still photo of a small white round-headed figure sitting in the sand of a foggy park with a crooked olive-green helmet; beside the screen stands BOSS_G2 exactly as on his "
               "saved picture, a smooth white #FFFFFF toy-like figure with ONE plain white necktie, smiling. In the middle, standing behind the table: " + HERO_BARE + ", arms down, looking at the boss, nothing on his head. At the right, sitting on a "
               "black office chair at the table and leaning back comfortably: TRAINER_G5 exactly as on his saved picture, a smooth white #FFFFFF toy-like figure with ONE white sweatband around the head. On the table in front of him lies one white ID card with a "
               "blue stripe on a blue lanyard #2F80ED. All other black chairs are empty, office buildings behind the glass, soft daylight #F5F8FA. Both eyes and the whole mouth of each face visible, clear space between the bodies. Only these three "
               "characters in the room. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 40
        # PRODUCER_G9 is only heard on the phone: she is not attached and has no line in this prompt (lesson from Jason 27); her voice is made separately and laid into the two pauses here
        beat="Пейката, вечер. До него е само кутията с гълъба. Продуцентката (само глас по телефона): „Is this the war guy?“ — „Who's asking?“ — „Television. Do you still panic?“ Героят закрива гълъба с ръка: „Professionally?“",
        cast=["HERO_V1"], loc=BENCH_NOW, set_text=PLACE_ONLY, face_extra=ANKLE_FACE,
        presence="in the starting still — HERO_V1 is the only person. The caller is never seen and never heard in this clip. Nobody else enters or leaves. No unannounced extra and no second main hero.",
        sound=("a quiet evening square, one short phone buzz at 0.2 seconds, soft wind; while he listens to the phone there is silence and no other voice is heard; no music."),
        state=("The evening of the same day. No money, no job, no war. He came back to the bench where he once found out that the news was scared of him. State carried in: his last twenty dollars went into a box with a toy dove; he still wears "
               "the ankle monitor; an unknown number is calling him."),
        props=(ANKLE_ON + " On the wooden seat beside him at the left stands " + PEACE_BOX + ". HERO_V1 holds one dark phone #1E1E24 in the rounded hand at the right of the picture; its screen is dark with one round green button "
               "#34C759 and one round red button #E53935 and no words, letters or numbers. His other hand rests on the bench beside the box."),
        light=("dark blue evening, one warm street lamp #FFD08A from behind at the left as the main light, a weak cool glow from the phone on his face, low exposure, medium-high contrast, warm lamp against cool sky, no daylight."),
        staging=("Low close view from the front along the seat of the bench: the small open box with the white dove is large and sharp in the left foreground; HERO_V1 sits right behind it at the right, his face almost from the front, "
                 "turned a little to the left, both eyes and the whole mouth visible, the phone in his rounded hand at the right. ON SCREEN and CAMERA AXIS LOCK: the box always at the left, HERO_V1 always at the right, the lamp behind them at the left."),
        shots=[
            "SHOT 1 (0.0-4.6s) — LOW CLOSE VIEW, static: the phone buzzes once; HERO_V1 looks at it, presses the green button and holds the phone to the side of his smooth head. He listens with a closed mouth until 3.0 seconds, then he asks "
            "his short question. Visible: HERO_V1, the dove box, the phone.",
            "SHOT 2 (4.6-10.0s) — CLOSER from the same side, very slow push-in, the dove still in the left foreground: he listens again with a closed mouth until 6.8 seconds. Then he looks down at the dove, and gently covers the dove's head with one "
            "rounded hand, as if it should not hear this. He speaks quietly into the phone and waits. Visible: HERO_V1, the dove, the phone.",
        ],
        lines=[("3.1-4.0", "HERO_V1", "dry, careful", "Who's asking?"),
               ("8.1-9.2", "HERO_V1", "very quiet, honestly asking, almost a whisper", "Professionally?")],
        final=("Closer view: HERO_V1 at the right with the phone at his head, his other hand over the head of the white toy dove at the left, looking straight ahead, mouth closed." + END_HOLD),
        next_open=("the next day, a wide low view inside a dark TV news studio: PRODUCER_G9 walks fast toward the viewer left of the middle, HERO_V1 follows two steps behind her at the right with the small dove box in both hands; a big monitor stands at the left edge."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME little city square with the SAME long dark wooden bench as in the attached picture, dark blue evening, but seen from a NEW camera position: low and close, along the "
               "seat of the bench from the front. In the left foreground, large and sharp, on the seat: " + PEACE_BOX + ". Right behind it at the right, sitting on the bench: " + HERO_BARE + ", almost from the front, turned a little to the left, both eyes and "
               "the whole mouth visible, looking at a dark phone that he holds in the simple rounded white hand at the right side of the picture; on its screen only one round green and one round red button. His other hand rests on the bench beside the "
               "box. One warm street lamp behind at the left, bare trees, soft blurred windows. The picture ends at his lap. Only this one character. " + FRAME_CLEAN),
    ),
]

# ---------------------------------------------------------------- day 9 (29.12.2026): clips 41-45, television buys him; PRODUCER_G9 is on screen for the first time
STUDIO = dict(
    desc=("realistic dimensional 3D television news studio, the one HERO_V1 always saw on his small TV, now seen from inside: a dark high room with a black ceiling full of small spotlights, a shiny dark floor #23262B, one curved "
          "white news desk #E9ECEF with a red front stripe #C8102E, and behind the desk one big navy-blue wall #14213D with a plain lighter-blue world map #3E6FB0 and two thin glowing white lines; big black studio cameras #1B1D20 on wheels "
          "in front of the desk. No other people, no legible signs or words. Places never change: PRODUCER_G9 always at the left of the screen, HERO_V1 always at the right."),
    palette=("navy wall #14213D, map blue #3E6FB0, desk white #E9ECEF, red #C8102E, floor #23262B, cameras #1B1D20, spotlight #F4F7FA, cardboard #B88A5A, olive branch #7C9A4B, paper #FAFAF7, pen #1E1E24, ankle monitor #1B1D20"),
)
HEADSET_ONLY = (" PRODUCER_G9 has only her one white headset: a thin white band over the top of the head, one round white cup at one side and one short thin white microphone arm that ends beside the mouth and never covers it. "
                "HERO_V1 has no headset.")
STUDIO_LIGHT = ("cool white studio spotlights #F4F7FA from above on the desk and the characters, the rest of the room falls into soft darkness, medium exposure, medium-high contrast, neutral-cool white balance.")
MAKEUP = dict(
    desc=("realistic dimensional 3D small make-up room behind the TV studio, seen from the place where the mirror hangs: along the left and the right edge of the picture stands one row each of round warm light bulbs #FFE2B0 in a white "
          "frame, very near and out of focus; behind them a narrow white shelf with one powder box and one big soft powder puff #F1E3D6, one black make-up chair #2B2B2B, a plain dark-red wall #7A2E33 and one closed gray door #6B7075. The mirror itself is "
          "never seen and nothing is reflected anywhere. No legible signs or words. Places never change: ANCHOR_G1 at the left of the screen, HERO_V1 at the right on the chair."),
    palette=("bulbs #FFE2B0, frame white #F2F2EF, shelf #EDEDEA, chair #2B2B2B, wall dark red #7A2E33, door #6B7075, powder #F1E3D6, ankle monitor #1B1D20, tiny light #E53935"),
)
EVICTION = "one white sheet of paper with exactly ONE big red printed word, EVICTION #C8102E, across its upper half and only plain thin gray lines below it"
CONTRACT = "one white sheet of paper with exactly ONE big black printed number, $12,000, in its middle and only plain thin gray lines around it"
CLIPS += [
    dict(  # ------------------------------------------------------------ 41
        beat="Студиото. На големия монитор е снимката му от стълбите пред участъка, най-лошият му ден, а червената линия на рейтинга се качва над нея. „Ratings were never higher than when you panicked.“ — „I was scared.“ — „I know. It was beautiful.“ Тя гали екрана.",
        cast=["HERO_V1", "PRODUCER_G9"], loc=STUDIO, set_text=PLACE_ONLY,
        face_extra=HEADSET_ONLY + " In this clip HERO_V1 also wears one black ankle monitor on one leg; it is the only extra thing on him.",
        presence=("in the starting still — PRODUCER_G9, HERO_V1. HERO_V1 also appears ONLY as one still photo on the studio monitor; the photo never moves and never speaks. Nobody else enters or leaves, nobody stands behind the cameras. No unannounced extra "
                  "and no second main hero in the room."),
        sound=("quick soft steps on a hard floor, a low quiet hum of a big studio, one soft tap of a hand on glass; no music."),
        state=("The next day. HERO_V1 said yes to an unknown voice on the phone and came to the place all his fear came from. State carried in: he brought the toy dove, because he has nobody to leave it with; he still wears the ankle monitor."),
        props=("At the left, on a black stand, one big flat studio monitor shows one still photo of HERO_V1 on gray stone steps with his mouth wide open in front of a red microphone #C8102E, and over the photo ONE thin red line #E53935 that climbs steeply "
               "to the upper right corner; no words, letters or numbers. HERO_V1 carries in both rounded hands " + PEACE_BOX + ". " + ANKLE_ON + " PRODUCER_G9 holds nothing."),
        light=STUDIO_LIGHT,
        staging=("Wide low view from the studio floor: PRODUCER_G9 walks toward the viewer at the left of the middle, large; HERO_V1 follows two steps behind her at the right, smaller, the box in his hands; the big monitor with the photo stands at the left edge, turned to "
                 "the viewer; far behind them the bright empty news desk in front of the navy wall with the world map. Both faces from the front, both eyes and mouths visible, clear space between the bodies. ON SCREEN and CAMERA AXIS LOCK: the monitor at the "
                 "left edge, PRODUCER_G9 left of the middle, HERO_V1 at the right; nobody changes sides."),
        shots=[
            "SHOT 1 (0.0-4.6s) — WIDE LOW VIEW, static: PRODUCER_G9 walks fast toward the viewer and talks while walking. HERO_V1 follows with small quick steps and holds the box tight. Beside the monitor she stops; he stops too, sees his own open mouth on "
            "the screen, and stands still. Visible: PRODUCER_G9, HERO_V1, the monitor.",
            "SHOT 2 (4.6-10.0s) — MEDIUM TWO-SHOT from the same side, static, the monitor large at the left edge, PRODUCER_G9 beside it, HERO_V1 at the right with the box: he looks at the photo and says his line to it, not to her. She lays one rounded hand on the "
            "glass, on the red line above his open mouth, as tenderly as on a child's drawing. He pulls the box with the dove a little closer to his chest. Visible: PRODUCER_G9, HERO_V1, the monitor.",
        ],
        lines=[("0.6-3.4", "PRODUCER_G9", "fast, bright, full of admiration", "Ratings were never higher than when you panicked."),
               ("5.4-6.3", "HERO_V1", "quiet, honest", "I was scared."),
               ("6.9-8.8", "PRODUCER_G9", "warm, dreamy, in love with the number", "I know. It was beautiful.")],
        final=("Medium two-shot: PRODUCER_G9 at the left with her hand on the glowing monitor, HERO_V1 at the right holding the box with the white dove against his chest, looking at his own photo." + END_HOLD),
        next_open=("a minute later at the white news desk, a front view from the place of the studio camera: HERO_V1 sits behind the desk at the right on the expert's chair, the small box with the white dove on the desk in front of him; PRODUCER_G9 stands at the left and "
                   "leans on the desk."),
        frame=("16:9 cinematic still, a frozen instant before any motion. A dark high television news studio seen from inside, wide low view from the shiny dark floor #23262B: far behind, one curved white news desk with a red front stripe #C8102E under bright "
               "spotlights, empty, in front of a big navy-blue wall #14213D with a plain lighter-blue world map; one big black studio camera on wheels at the right edge; a black ceiling with small spotlights. Left of the middle, large, walking toward the viewer: PRODUCER_G9 "
               "exactly as on her saved picture, a smooth white #FFFFFF toy-like figure with ONE plain white headset, her microphone arm beside the mouth and not covering it, nothing in her hands. Right, two steps behind her, smaller: " +
               HERO_BARE.replace(", no accessory)", ")") + ", walking too, holding in both simple rounded white hands " + PEACE_BOX + "; around one leg, just above the foot, one black ankle monitor: a flat black strap with a small black box and one tiny red light. At the left "
               "edge, on a black stand, one big flat monitor turned to the viewer, showing one photo of the same white hero alone on gray stone steps, his mouth wide open in front of a red microphone, and over the photo one thin red line that climbs steeply to the upper "
               "right corner. Both eyes and the whole mouth of each face visible, clear space between the bodies. Only these two characters in the room. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 42
        beat="Водещото бюро, столът на експерта. „We want you as our war expert.“ — „But there's peace.“ — „Peace doesn't sell. Fear has a subscription.“ Докато го казва, тя избутва кутията с гълъба извън картината. Той се навежда да види къде отиде.",
        cast=["HERO_V1", "PRODUCER_G9"], loc=STUDIO, set_text=PLACE_ONLY,
        face_extra=HEADSET_ONLY + NO_FEET.format(what="white news desk"),
        presence="in the starting still — PRODUCER_G9, HERO_V1. Nobody else enters or leaves, nobody stands behind the camera. No unannounced extra and no second main hero.",
        sound=("a low quiet hum of a big studio, one short creak of a chair, the slow scrape of a cardboard box over a smooth desk; no music."),
        state=("A minute later. She has put him on the chair where experts sit. State carried in: he saw his worst day on her monitor and she called it beautiful; the toy dove he bought with his last twenty dollars stands in front of him."),
        props=("On the white desk #E9ECEF in front of HERO_V1 stands " + PEACE_BOX + "; nothing else lies on the desk. HERO_V1 wears nothing, both his rounded hands rest on the desk beside the box. PRODUCER_G9 holds nothing."),
        light=STUDIO_LIGHT,
        staging=("Front view at desk height from the place of the studio camera: behind the white desk HERO_V1 sits at the right, small on a big black chair; PRODUCER_G9 stands behind the desk at the left and leans toward him with one hand on the desk; the box with the dove "
                 "stands on the desk in front of HERO_V1, between them; behind them the navy wall with the plain world map. Both faces turned three-quarter to the camera, both eyes and mouths visible. ON SCREEN and CAMERA AXIS LOCK: PRODUCER_G9 always at the left, HERO_V1 "
                 "always at the right."),
        shots=[
            "SHOT 1 (0.0-5.0s) — MEDIUM-WIDE FRONT VIEW, static: PRODUCER_G9 makes her offer like a present. HERO_V1 looks at the dove, then at her, and answers carefully, as if she had not heard the news. Visible: PRODUCER_G9, HERO_V1, the dove box.",
            "SHOT 2 (5.0-10.0s) — CLOSER TWO-SHOT from the same side, static: with her first sentence PRODUCER_G9 lays one rounded hand on the box; with her second sentence she slides the box with the dove slowly over the desk to the left, all the way out of the picture, "
            "still smiling at him. HERO_V1 follows it with his whole head and then leans to the side to see where it went. Visible: PRODUCER_G9, HERO_V1, the dove box until it leaves the picture.",
        ],
        lines=[("0.6-2.7", "PRODUCER_G9", "bright, generous, like a present", "We want you as our war expert."),
               ("3.4-4.5", "HERO_V1", "careful, polite", "But there's peace."),
               ("5.5-6.8", "PRODUCER_G9", "friendly, matter-of-fact", "Peace doesn't sell."),
               ("7.1-9.0", "PRODUCER_G9", "slower, delighted with her own words", "Fear has a subscription.")],
        final=("Closer two-shot: the white desk is empty, PRODUCER_G9 smiles at the left, HERO_V1 at the right leans to the side with his giant head tilted, looking toward the left edge where the dove went." + END_HOLD),
        next_open=("a few minutes later at the same desk, a low close view along the desk top: one contract with the number $12,000 lies in the foreground, HERO_V1 bends over it at the right, PRODUCER_G9 stands at the left with a black pen in her hand."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME television news studio as in the attached picture but seen from a NEW camera position: a front view at desk height, from the place where the TV camera stands. Across the lower part of the "
               "picture the curved white news desk #E9ECEF with its red front stripe. Behind the desk at the right, small on a big black chair: " + HERO_BARE + ", both simple rounded white hands on the desk, looking at the producer. Behind the desk at the left, standing and leaning "
               "toward him with one hand on the desk: PRODUCER_G9 exactly as on her saved picture, a smooth white #FFFFFF toy-like figure with ONE plain white headset, smiling. On the desk in front of him: " + PEACE_BOX + ". Behind them the big navy-blue wall #14213D with a "
               "plain lighter-blue world map. The monitor with the photo and the studio camera are not in this view. Cool white spotlights from above, soft darkness around. Both eyes and the whole mouth of each face visible, clear space between the bodies. Only these two "
               "characters. " + FRAME_CLEAN),
    ),
    dict(  # ------------------------------------------------------------ 43
        beat="Договорът: $12,000 на месец. „Twelve thousand dollars a month?“ — „Plus makeup.“ — „Someone told me: keep people talking.“ — „Exactly. On air.“ Съветът на ветерана става реклама. Тя слага писалката в ръката му и я затваря с двете си ръце.",
        cast=["HERO_V1", "PRODUCER_G9"], loc=STUDIO, set_text=PLACE_ONLY,
        face_extra=HEADSET_ONLY + NO_FEET.format(what="white news desk"),
        presence="in the starting still — PRODUCER_G9, HERO_V1. Nobody else enters or leaves. No unannounced extra and no second main hero.",
        sound=("a low quiet hum of a big studio, a soft rustle of paper, one small click of a pen; no music."),
        state=("A few minutes later. HERO_V1 has no job, no savings and no bank account, and in front of him lies more money than he ever had. State carried in: the neighbor who lived through a real war told him what saves people is to keep talking; the producer has just "
               "put his dove away."),
        props=("On the white desk #E9ECEF in the foreground lies " + CONTRACT + ". PRODUCER_G9 holds one black pen #1E1E24 in one rounded hand. HERO_V1 wears nothing and holds nothing, both rounded hands lie on the desk at the two sides of the paper. The dove box is no longer "
               "there."),
        light=STUDIO_LIGHT,
        staging=("Macro close view, the camera stands on the desk top itself: the contract lies flat, large and sharp in the foreground, its number $12,000 upright and readable for the viewer; right behind it at the right HERO_V1, very large, bending his giant head over the paper; at the left PRODUCER_G9, leaning in, the pen in her hand. "
                 "Both faces turned three-quarter to the camera, both eyes and mouths visible. ON SCREEN and CAMERA AXIS LOCK: PRODUCER_G9 always at the left, HERO_V1 always at the right."),
        shots=[
            "SHOT 1 (0.0-4.6s) — LOW CLOSE VIEW along the desk, static: HERO_V1 reads the number, looks up at her and asks. PRODUCER_G9 answers at once, as if that were the small part. Visible: HERO_V1, PRODUCER_G9, the contract.",
            "SHOT 2 (4.6-10.0s) — CLOSE TWO-SHOT from the same side, static: HERO_V1 remembers something and says it slowly and seriously, almost proud. PRODUCER_G9 nods with delight, puts the black pen into his rounded hand and closes both her hands around it. She lets go; he "
            "looks at the pen in his hand and does not write. Visible: HERO_V1, PRODUCER_G9, the pen.",
        ],
        lines=[("0.8-2.8", "HERO_V1", "small, unbelieving", "Twelve thousand dollars a month?"),
               ("3.2-4.1", "PRODUCER_G9", "fast, light, by the way", "Plus makeup."),
               ("5.0-7.2", "HERO_V1", "slow, serious, remembering a friend", "Someone told me: keep people talking."),
               ("7.7-9.1", "PRODUCER_G9", "delighted, quick", "Exactly. On air.")],
        final=("Close two-shot: HERO_V1 at the right looks down at the black pen in his rounded hand, the paper with $12,000 unsigned below it, PRODUCER_G9 smiles at the left." + END_HOLD),
        next_open=("late the same evening in the bathroom bunker, a view from the floor: HERO_V1 sits on the tiles beside the white bathtub at the left, the contract on his knee, a pen in his hand; at the right, under the closed wooden door, a sheet of paper "
                   "with a red word pushes in."),
        frame=("16:9 cinematic still, a frozen instant before any motion, macro close view: the camera stands ON a smooth white desk top #E9ECEF, only a few centimeters above it, looking along the desk at two characters who are very near. The white desk top fills the whole lower "
               "third of the picture from edge to edge; the front of the desk is not visible. Flat on the desk top, very near the camera, lies " + CONTRACT + ", the number upright and clearly readable for the viewer. Right behind the paper, at the right half of the picture, very "
               "large and close: " + HERO_BARE + ", sitting behind the desk, bending forward so that his giant head hangs over the paper, his eyes looking down at the number, both simple rounded white hands lying flat on the desk at the two sides of the paper. At the left half, "
               "a little behind him, large, leaning in: PRODUCER_G9 exactly as on her saved picture, a smooth white #FFFFFF toy-like figure with ONE plain white headset (one round cup with the microphone arm at the right side of the picture, only a small flat pad at the other "
               "end of the band), smiling, holding up one black pen in one simple rounded white hand, looking at him. Behind them, strongly out of focus: a dark navy-blue wall #14213D with a plain lighter-blue world map and soft white studio spotlights. Both eyes and the whole "
               "mouth of each face visible, clear space between the two heads. Only these two characters, no box, no other objects. " + CLEAN_BUT("the black number $12,000 on the paper")),
    ),
    dict(  # ------------------------------------------------------------ 44
        beat="Банята, нощ. Под вратата се плъзга лист с червено EVICTION. „They're evicting me from a bathtub.“ Подлага заповедта под договора, на коляното си, и подписва: „Morals are expensive.“",
        cast=["HERO_V1"], set_text=ROOM_ONLY,
        face_extra=ANKLE_FACE,
        loc=birthday_room("Places in this clip: the bathtub stands along the wall at the left; the closed wooden door is at the right; HERO_V1 sits on the floor at the left end of the bathtub. The TV, the washing machine and the helmet hook are outside "
                          "the picture in every shot.",
                          "paper #FAFAF7, eviction red #C8102E, pen #1E1E24, hallway light #F3C98B, ankle monitor #1B1D20, tiny light #E53935"),
        presence="in the starting still — HERO_V1 is the only person. Whoever brings the paper stays outside and is never seen or heard. Nobody else enters or leaves. No unannounced extra and no second main hero.",
        sound=("a quiet room at night, the whisper of paper sliding over tiles, soft steps going away outside, later the short scratch of a pen; no music."),
        state=("Late the same evening. He took the contract home and has not signed it. State carried in: his neighbor's sentence is still in his head and the producer's pen is in his hand; the rent has not been paid since the bank closed his account."),
        props=(ANKLE_ON + " He sits on the small gray floor tiles #9BA3A1 with bent knees. On his knee he holds " + CONTRACT + ", not signed, turned to him, so that its number is not seen; in the other rounded hand he holds the black pen #1E1E24 from the studio. Under the closed door two thirds of " + EVICTION +
               " are already inside the room."),
        light=("night; one weak warm bulb #FFD9A0 on the ceiling as the key light, a thin line of warm hallway light #F3C98B under the closed door, low exposure, medium contrast, warm white balance, soft shadows; never daylight."),
        staging=("Low view from the floor: at the left HERO_V1, large, sits on the tiles beside the white bathtub, his whole body in the picture, his face turned three-quarter to the door, both eyes and the whole mouth visible; at the right the closed wooden door, and at its foot the "
                 "white paper with the red word EVICTION coming in through the bright gap; between them empty floor. ON SCREEN and CAMERA AXIS LOCK: HERO_V1 always at the left, the door always at the right."),
        shots=[
            "SHOT 1 (0.0-5.4s) — FLOOR VIEW, static: the paper slides the rest of the way in under the door, glides over the tiles and stops in front of his foot. HERO_V1 looks up at the door, then down at the one red word, and says his line to the closed door. The door stays "
            "closed. Visible: HERO_V1, the paper, the door.",
            "SHOT 2 (5.4-10.0s) — MEDIUM CLOSE VIEW on HERO_V1 from the front, static: the sheet with the red word EVICTION now lies on his bent knee as something hard to write on, and the contract with the number $12,000 lies on top of it, so that the red word still shows below "
            "it. For one second he stops with the pen over the paper. Then he signs with one short stroke and says his line without looking up. Visible: HERO_V1, both papers, the pen.",
        ],
        lines=[("2.8-5.0", "HERO_V1", "dry, tired, almost amused", "They're evicting me from a bathtub."),
               ("7.9-9.2", "HERO_V1", "very quiet, flat, not proud", "Morals are expensive.")],
        final=("Medium close view: HERO_V1 on the floor beside the bathtub, the signed contract on top of the red eviction notice on his knee, the pen still in his hand, looking down, mouth closed." + END_HOLD),
        next_open=("the next evening in the make-up room of the TV studio, seen from the place of the mirror between two rows of warm bulbs: HERO_V1 sits on the black make-up chair at the right, ANCHOR_G1 stands beside him at the left."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the SAME small bathroom as in the attached picture at night, but seen from a completely NEW camera position: the camera lies on the floor and looks along the small gray floor tiles #9BA3A1. At the right the closed light wooden "
               "door #B98446; from under it slides in " + EVICTION + ", its right third still hidden under the door, the rest already inside, flat on the tiles, the red word readable; a thin line of warm light under the door. At the left, large, sitting on the floor tiles beside the one white "
               "bathtub full of orange-labeled bean cans: " + HERO_BARE.replace(", no accessory)", ")") + ", knees bent, his whole body visible, his face three-quarter, looking down at the paper by the door. On his knee lies one other white sheet of paper with thin gray lines, in one simple rounded white "
               "hand a black pen. Around one leg, just above the foot, one black ankle monitor: a flat black strap with a small black box and one tiny red light. Sea-green wall tiles #7FA9A0, one weak warm bulb from above, dim. Both eyes and the whole mouth visible. Only this one "
               "character. " + CLEAN_BUT("the one red word EVICTION on the paper")),
    ),
    dict(  # ------------------------------------------------------------ 45
        beat="Гримьорната. „The war. Did you ever believe it?“ — „Believe what?“ Мълчание. Водещият, който го изплаши и после го обяви за виновен, му подава ръка: „Welcome to the industry.“",
        cast=["HERO_V1", "ANCHOR_G1"], loc=MAKEUP, set_text=PLACE_ONLY,
        face_extra=" In this clip ANCHOR_G1 has only his one small white microphone on the chest and nothing on the legs; HERO_V1 has only one black ankle monitor on the leg at the right side of the picture, nothing on the chest.",
        presence=("in the starting still — ANCHOR_G1, HERO_V1. Both are real figures in the room; there is no mirror picture and no reflection of anybody. Nobody else enters or leaves. No unannounced extra and no second main hero."),
        sound=("a quiet small room, the low electric hum of the light bulbs, one soft pat of a powder puff; no music."),
        state=("The next evening, ten minutes before his first broadcast. For the first time he sits next to the voice that started everything. State carried in: this anchor frightened him at breakfast and later called him the man who panicked the city; HERO_V1 signed the "
               "contract last night."),
        props=("On the narrow white shelf in the foreground stands one small open black powder box. ANCHOR_G1 holds one big soft powder puff #F1E3D6 in the rounded hand at the left of the picture. HERO_V1 sits on the black make-up chair, both hands in his lap. " + ANKLE_ON + " ANCHOR_G1 has no ankle monitor."),
        light=("warm frontal light #FFE2B0 of the two rows of bulbs on both faces, the room behind them darker, medium exposure, low-medium contrast, warm white balance."),
        staging=("View from the place of the mirror, at the height of the faces: one row of big round warm bulbs, out of focus, along the left edge and one along the right edge of the picture; between them ANCHOR_G1 stands at the left and HERO_V1 sits at the right, side by side, both "
                 "faces from the front, both eyes and mouths visible, both looking at the viewer as if into a mirror. ON SCREEN and CAMERA AXIS LOCK: ANCHOR_G1 always at the left, HERO_V1 always at the right."),
        shots=[
            "SHOT 1 (0.0-4.9s) — MEDIUM TWO-SHOT from the place of the mirror, static: ANCHOR_G1 pats his own cheek once with the powder puff. HERO_V1 turns his giant head to him and asks what he has wanted to know since that breakfast. ANCHOR_G1 answers without turning "
            "his head, honestly puzzled. Visible: ANCHOR_G1, HERO_V1.",
            "SHOT 2 (4.9-10.0s) — CLOSER from the same side, from the waist up, static, the legs are now below the picture: nobody speaks; HERO_V1 waits for a smile that does not come. Then ANCHOR_G1 puts the puff down, turns to him and holds out one rounded hand between them. HERO_V1 looks at the hand, and slowly shakes it once. "
            "Visible: ANCHOR_G1, HERO_V1, the handshake in the middle.",
        ],
        lines=[("1.2-3.2", "HERO_V1", "quiet, really wants to know", "The war. Did you ever believe it?"),
               ("3.8-4.6", "ANCHOR_G1", "calm, honestly puzzled", "Believe what?"),
               ("7.0-8.7", "ANCHOR_G1", "warm, low, private broadcast voice", "Welcome to the industry.")],
        final=("Closer two-shot: the two rounded white hands joined in the middle, ANCHOR_G1 calm at the left, HERO_V1 at the right looking at the handshake." + END_HOLD),
        next_open=("ten minutes later in the news studio, a low view from beside the big black studio camera with its small red light on: HERO_V1 sits alone behind the white news desk under the spotlights, one sheet of paper in his hands."),
        frame=("16:9 cinematic still, a frozen instant before any motion. A small make-up room behind a TV studio, seen exactly from the place where the mirror hangs, so that the two characters look at the viewer; no mirror and no reflection is visible. Along the left edge and along the "
               "right edge of the picture one row of big round warm glowing bulbs #FFE2B0 in a white frame, very near and out of focus. Across the bottom a narrow white shelf with one small open black powder box. At the left, standing: ANCHOR_G1 exactly as on his saved picture, a smooth white "
               "#FFFFFF toy-like figure with ONE small white microphone on the chest, one big soft powder puff in the simple rounded white hand at the left of the picture. At the right, sitting on a black make-up chair #2B2B2B: " + HERO_BARE.replace(", no accessory)", ")") + ", nothing on his chest, both hands in his lap; around the lower leg at the right side of the picture, just above the foot, one black ankle monitor: a flat black strap with one small black box and one tiny red light; his face the same height as "
               "the other face. Behind them a plain dark-red wall #7A2E33 and one closed gray door. Both faces from the front, both eyes and the whole mouth of each face visible, clear space between the bodies. Only these two characters. " + FRAME_CLEAN),
    ),
]

# Free preparation pictures (Nano Banana, 0 credits), made before the starting frames of the day
SHEET = ("Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the "
         "same height and scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body "
         "and same proportions in every view, with only this one white marker: {marker}. Relaxed neutral pose, arms at the sides, plain "
         "light-grey background, soft even light. Between the eyes and the mouth the face is smooth and empty like an egg; the sides of the "
         "head are smooth and empty. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back of "
         "the head. No clothes other than the marker, no props, no text, no labels, no watermark.")
PORTRAIT = ("Exactly the same character as in the attached picture: same huge round smooth white #FFFFFF head, same two small dark oval eyes "
            "#222222, same short flat dark mouth #222222, same small smooth white torso and mitten hands. Add only ONE thing, in the same white "
            "material: {marker}. {pose} Front view from the knees up, looking at the camera, plain light-grey background, soft even light. "
            "Between the eyes and the mouth the face is smooth and empty like an egg; the sides of the head are smooth and empty. No wrinkles, "
            "no hair, no eyebrows, no other clothes, no props, no text.")
MEDAL = "one large round white medal on a short wide white ribbon on the upper left of the chest"
PACK = ("one big white tactical backpack on the back with side pouches and one rolled white mat on top, its two white shoulder straps and one "
        "chest strap with a buckle visible from the front")
CAP = ("one plain white police officer's peaked service cap: a wide flat round top clearly wider than the band below it, a straight band around the head and a short stiff curved visor above "
       "the eyes, no badge, no emblem, no cord and no letters")
HEADSET = ("one plain white headset: a thin white band over the top of the head, one round white cup at one side of the head and one short thin white microphone arm that ends beside the mouth and never covers it")
BARE = lambda t: t.replace("mitten hands", "simple rounded bare hands")
PREP = [
    ("ДЕН 4: ПРАЗНАТА БАНЯ (room-bunker), образец за клипове 16–20",
     "16:9 cinematic still, " + BUNKER["desc"].split(" Places never change")[0].replace("that HERO_V1 has turned into his private war bunker",
     "turned into a homemade bunker").replace("his olive-green", "an olive-green").replace(" from his kitchen", "") +
     " The TV is off. Eye-level wide view from the front of the room showing the whole bathtub, the washing machine at the left and the closed door "
     "at the right. The room is EMPTY: no people, no characters. Soft warm light, rich cinematic 3D textures. No text or watermarks."),
    ("ДЕН 4: GRANDPA_G6, PORTRAIT", PORTRAIT.format(marker=MEDAL, pose="He is a little shorter and stands slightly stooped, calm and kind.")),
    ("ДЕН 4: GRANDPA_G6, BODY", SHEET.format(marker=MEDAL)),
    ("ДЕН 4: BUNKERBRO_G8, PORTRAIT", PORTRAIT.format(marker=PACK, pose="He stands very straight and confident.")),
    ("ДЕН 4: BUNKERBRO_G8, BODY", SHEET.format(marker=PACK)),
    ("ДЕН 5: ПРАЗНИЯТ БАЛКОН (room-balcony), само за клип 21 (образец: `frames/day5-refs/map-drone.jpg`)",
     "16:9 cinematic still, " + BALCONY["desc"].split(" Places never change")[0] + " The map has the same light-blue paper and thin blue lines as the map photo in "
     "the attached picture. Eye-level medium-wide view from the inner corner of the balcony, the parapet across the back of the picture, the map on it at the left. "
     "The balcony is EMPTY: no people, no characters, no drone. Bright cool windy morning, rich cinematic 3D textures. No text or watermarks."),
    ("ДЕН 6: OFFICER_G10, PORTRAIT", BARE(PORTRAIT.format(marker=CAP, pose="She stands very straight, calm and serious, arms at the sides, no uniform, no shirt, no belt."))),
    ("ДЕН 6: OFFICER_G10, BODY", SHEET.format(marker=CAP)),
    ("ДЕН 6: ПРАЗНАТА СТАЯ ЗА РАЗПИТ (room-interrogation), образец за кадри 26–28 и съставка в клип 27 (образец: кадрите от клип 1 в проекта във Flow)",
     "Edit this image. Remove both white figures, the paper cup and all photos from the table; show the empty steel table, both empty metal chairs, the hanging lamp, the dark one-way "
     "mirror and the gray-green walls behind them. Keep the camera, the room, the furniture, the colors and the light exactly as they are. The room is EMPTY: no people, no "
     "characters, no reflections of figures in the mirror. No text or watermarks."),
    ("ДЕН 7: ПРАЗНАТА БАНЯ НОЩЕМ (room-bunker-night), само за клип 33 (прави се от готовия кадър 33)",
     "Edit this image. Remove both white figures, the cake and the bean can with the candle; show the empty bathtub full of bean cans, the half-open door and the warm hallway behind it. Keep the camera, the "
     "room, the door, the foil window, the colors and the darkness exactly as they are. The room is EMPTY: no people, no characters. No text or watermarks."),
    ("ДЕН 8: PRODUCER_G9, PORTRAIT (преди гласа за клип 40)", BARE(PORTRAIT.format(marker=HEADSET, pose="She stands very straight, quick and cheerful, arms at the sides."))),
    ("ДЕН 8: PRODUCER_G9, BODY", SHEET.format(marker=HEADSET)),
    ("ДЕН 8: ГЛАСЪТ НА PRODUCER_G9 ЗА КЛИП 40 (кратко видео с героинята, взима се само звукът; пуска се чак след „да“ за кредитите)",
     "4-second 16:9 animated clip, 360p. PRODUCER_G9 exactly as on her saved picture, alone in front of a plain light-grey wall, medium close view from the front, static camera, soft even light. She speaks quickly and "
     "cheerfully straight to the viewer, first one question, then a pause of half a second, then two short sentences. EXACT SPOKEN DIALOGUE: 0.3-1.5s | PRODUCER_G9 | fast, bright | \"Is this the war guy?\" 2.0-3.7s | PRODUCER_G9 | fast, "
     "cheerful, ruthless | \"Television. Do you still panic?\" " + VOICES["PRODUCER_G9"] + " No other words, no music, no sound effects, no text."),
]

# ---------------------------------------------------------------- outline of all 55 clips (approved 22.12.2026)
OUTLINE = [
    "Разпит, нощ. Детективът нарежда снимки: боб, арбалет, дрон, картата на водопровода. „I was preparing.“ — „For what?“ — „The news.“",
    "Три седмици по-рано, кухнята. Водещият: „World War 3 could start any minute.“ Лъжицата спира. „Which minute?“",
    "Телефонът избухва: бункери с намаление, йодни таблетки „само 3“, паника в чата. Рисува план на салфетка: „Okay. Plan.“",
    "Заседание. Шефът: ръст през третото тримесечие. Героят вдига ръка: „Will there be a Q3?“ Тишина.",
    "Напуска: „I quit. I need to prepare.“ Анкетата при напускане: „…recommend us after the apocalypse?“",
    "Супермаркет: количка, пълна с боб. „Party?“ — „Apocalypse.“ — „Loyalty card?“",
    "Етикетът скача от $1 на $3, докато посяга. „War pricing.“ — „That was my savings.“",
    "Оръжейният магазин: „стартов пакет за апокалипсиса“ (арбалет, каска, противогаз). Героят пробва каската. „Most popular this week.“",
    "„Background check takes three days.“ — „The war might start in two.“ — „Then you'll get it faster after the war.“",
    "Улицата: героят излиза с каската на главата; патрулна кола минава бавно, детективът си записва. Героят му маха.",
    "5 сутринта, парк в мъгла: не може да се набере нито веднъж на лоста.",
    "Фитнес инфлуенсърът го снима: „Day one of turning a civilian into a soldier!“ Героят пада в пясъка.",
    "Стрелбището: арбалетът е пристигнал; улучва сламената бала три мишени вляво.",
    "Мемът: 2 милиона гледания. „You're content!“ — „I'm a soldier.“",
    "Участъкът: детективът гледа видеото и закача снимката на героя на дъската: „Him again.“",
    "Банята става бункер: боб във ваната, фолио на прозореца. „Bunker. Version one.“",
    "Ветеранът на прага: „Son, what are you doing?“ — „Surviving.“ — „In the bathroom?“",
    "Реклама: бункер с басейн за $8 милиона. „They get a pool. I get a bathtub with beans.“",
    "Курс за оцеляване за $499 с NFT на бункер; плаща с последните си пари.",
    "Урок 1: „Lesson one: buy my second course.“ Бавно затваря лаптопа.",
    "Балконът: разгърната карта на водопровода на парапета; пуска дрон да „разузнае врага“; вятърът го отнася.",
    "Дронът кръжи над пречиствателната станция. „Come back. Come back!“",
    "Магазинът за градината: туби бензин „за генератора“ и тор „за градинката на победата“.",
    "Участъкът, нощ: снимката му светва в червено до иконите на покупките; детективът си слага федората.",
    "Вратата, нощ: отваря с противогаз на лицето. „Password?“ — „Police.“ — „That's… correct.“ Ветеранът гледа.",
    "Разпитът: „Explain the water map.“ — „After the war, I want to know where the water is.“",
    "Папка с 14 неразкрити случая, най-отгоре откраднато градинско джудже. „The gnome?!“ — „Is he okay?“",
    "„Am I dangerous?“ — „You're worse. You're unpredictable.“ Полицайката му слага гривна на глезена. „Does it come in white?“",
    "Пред участъка водещият му бута микрофон: „The man who panicked our city!“ — „You panicked me!“ — „There it is. A confession.“",
    "Пейка, вечер: арестът е вайръл, банката е закрила сметката. „Nine million views. No bank account.“ — „Now the news is scared of me.“",
    "Рожденият му ден: единственото съобщение е от банката. „Happy birthday. Your account remains closed.“ — „Happy birthday to me.“ Духа към мигащата гривна.",
    "Емоционален момент 1: свещичка в консерва боб. „Okay. Make a wish.“ — „Somebody. Anybody. Not the police.“ Духа я. Тъмно. Три почуквания.",
    "Ветеранът с малка торта: „Password?“ — „Cake.“ — „That's… correct.“ — „Nobody should be alone in a bunker on his birthday.“",
    "Емоционален момент 2: „I was in a real war. Nobody was prepared. We were scared kids.“",
    "„What saved us were people who kept talking.“ — „So the beans won't save me.“ — „Beans helped. A little.“",
    "Водещият: „Breaking: peace agreement signed. We apologize for the inconvenience.“ Лъжицата спира, гривната изпиуква. „Can I return beans?“",
    "Супермаркетът: „I'd like to return an apocalypse.“ — „No returns on apocalypse items.“ Лентата връща консервата, цената пада от $3 на $0.20: „Peace pricing.“",
    "Оръжейният: „Used once. Slightly embarrassed. Twenty bucks.“ — „What's that?“ — „Starter peace bundle. Also twenty bucks.“",
    "Офисът: „Is my job still here?“ На стола му седи фитнес инфлуенсърът. „Meet our new Head of Resilience.“ — „Bro! Thanks for the content!“",
    "Пейката, до него кутията с гълъба. Телефонът: „Is this the war guy?“ — „Who's asking?“ — „Television. Do you still panic?“ — „Professionally?“",
    "Студиото: на монитора е най-лошият му ден. „Ratings were never higher than when you panicked.“ — „I was scared.“ — „I know. It was beautiful.“",
    "„We want you as our war expert.“ — „But there's peace.“ — „Peace doesn't sell. Fear has a subscription.“ Тя избутва гълъба извън картината.",
    "Договорът: „Twelve thousand dollars a month?“ — „Plus makeup.“ — „Someone told me: keep people talking.“ — „Exactly. On air.“ Слага писалката в ръката му.",
    "Заповед за изваждане под вратата: „They're evicting me from a bathtub.“ Подписва договора върху нея, на коляно: „Morals are expensive.“",
    "Гримьорната: „The war. Did you ever believe it?“ — „Believe what?“ Водещият му подава ръка: „Welcome to the industry.“",
    "В ефир чете: „World War 3 could start any minute.“",
    "Режисьорската: рейтингът скача, в паузата рекламата на курса. „Now sell the bundle.“",
    "В ефир продава собствените си консерви по $10: „Only three left.“",
    "Участъкът: детективът маха снимката му: „He's not dangerous anymore. He's on television.“",
    "Ветеранът го гледа по телевизията, мълчи и изключва телевизора.",
    "Шоурум за луксозни бункери: „Forty years of payments.“ — „The war will have to wait.“",
    "Нощ: яде боб пред собственото си предаване и се стряска от собствения си глас: „…any minute.“",
    "Кухнята на шефа: шефът гледа героя по телевизията; лъжицата спира.",
    "Супермаркетът: шефът с количка боб. „Party?“ — „Apocalypse.“",
    "Студиото: „Next week: the asteroid.“ — „I already have the beans.“",
]
assert len(OUTLINE) == N

PROGRESS = [  # day, clips, status, notes
    (d + 1, f"{d * 5 + 1}–{d * 5 + 5}", "предстои", "") for d in range(11)
]
PROGRESS[8] = (9, "41–45", "петте начални кадъра (`clip41-frame` … `clip45-frame`) са готови във Flow; предстоят клиповете", "Нов персонаж на екрана: PRODUCER_G9 (Zephyr), Portrait + Body са готови (29.12.2026). Съставки: 41, 42 и 43 = кадър + HERO_V1 + PRODUCER_G9; "
               "44 = кадър + HERO_V1; 45 = кадър + HERO_V1 + ANCHOR_G1. Образци от готовото видео: `frames/day9-refs/`.")
PROGRESS[7] = (8, "36–40", "36–39 са готови (29.12.2026): в `WW3-FULL.mp4`, 5:50–6:30, поправени без кредити; 40 предстои", "Съставки: 36 = кадър + HERO_V1 + ANCHOR_G1; 37 = кадър + HERO_V1 + CASHIER_G3; 38 = кадър + HERO_V1 + SELLER_G4; "
               "39 = кадър + HERO_V1 + BOSS_G2 + TRAINER_G5; 40 = кадър + HERO_V1. PRODUCER_G9 в 40 само се чува: гласът ѝ (Zephyr) се прави отделно и се слага при монтажа.")
PROGRESS[6] = (7, "31–35", "готово (29.12.2026): в `WW3-FULL.mp4`, 5:00–5:50; 31, 33 и 35 са поправени, 32 е направен тук, без кредити", "Няма нови персонажи. Съставки: 31 и 32 = кадър + HERO_V1; 33 = кадър + HERO_V1 + GRANDPA_G6 + празната баня "
               "нощем; 34 и 35 = кадър + HERO_V1 + GRANDPA_G6. Образци от готовото видео: `frames/day7-refs/`.")
PROGRESS[5] = (6, "26–30", "готово (28.12.2026): в `WW3-FULL.mp4`, 4:10–5:00; 5 от 5 дословно (Whisper), 26, 27 и 30 са поправени без кредити", "Нов персонаж: OFFICER_G10 (Kore): Portrait + Body преди клип 28. Съставки: 26 = кадър + HERO_V1 + "
               "DETECTIVE_G7; 27 = същите + празната стая; 28 = кадър + HERO_V1 + DETECTIVE_G7 + OFFICER_G10; 29 = кадър + HERO_V1 + ANCHOR_G1; 30 = кадър + HERO_V1. "
               "Образци от готовото видео: `frames/day6-refs/`.")
PROGRESS[4] = (5, "21–25", "готово (27.12.2026): в `WW3-FULL.mp4`, 3:20–4:10; 24 и 25 са поправени без кредити, в 24 липсва „Fuel.“ (прието)",
               "Няма нови персонажи. Съставки: 21 = кадър + HERO_V1 + празният балкон; 22 и 23 = кадър + HERO_V1; 24 = кадър + DETECTIVE_G7 (героят е "
               "само на монитора); 25 = кадър + HERO_V1 + DETECTIVE_G7 + GRANDPA_G6. Образци за кадрите от готовото видео: `frames/day5-refs/`.")
PROGRESS[3] = (4, "16–20", "готово (25.12.2026): в `WW3-FULL.mp4`, 2:30–3:20; 5 от 5 дословно (Whisper), 19 и 20 са поправени без кредити", "Нови персонажи: GRANDPA_G6 (Enceladus), BUNKERBRO_G8 (Umbriel). Петте клипа са в една стая, затова към кадрите се дава и картинка на празната баня. Клиповете се пускат един по един, по реда на историята.")
PROGRESS[2] = (3, "11–15", "готово (23.12.2026): в `WW3-FULL.mp4`, 1:40–2:30", "Нов персонаж: TRAINER_G5 (Fenrir). 5 × 10 кредита. Кадри 12–15 са поправени с редакция в Nano Banana 3 (0 кредита).")
PROGRESS[1] = (2, "6–10", "готово (23.12.2026): в `WW3-FULL.mp4`, 0:50–1:40",
               "Нови персонажи: CASHIER_G3 (Callirrhoe), SELLER_G4 (Algieba). Flow спря безплатните снимки („usage limit“), затова "
               "началните кадри за 9 и 10 са от Gemini (Nano Banana 3), пренесени с „Copy image“. 5 × 10 кредита. 10 от 10 реплики "
               "дословни (Whisper). Клип 9: продавачът вади арбалета от кутията и го подава, вместо да го прибере (не е насочен към "
               "никого). Ден 3 продължава от клип 11.")
PROGRESS[0] = (1, "1–5", "готово (22.12.2026): в `WW3-FULL.mp4`, 0:00–0:50",
               "Ingredients: началният кадър + персонажите с гласовете им; 5 × 10 кредита. 13 от 13 реплики дословни (Whisper). "
               "Гласът на героя звучи еднакво и в петте клипа (потребителят ги изслуша): гласовете на персонажите във Flow работят. "
               "Клип 2: на телевизора се чете „NEWS“. Клип 5: вратовръзката на шефа е скрита от ръцете му в първите секунди. "
               "Ден 2 продължава от клип 6.")

CAST_ROWS = [
    ("HERO_V1", "героят (IMG_1611)", "без белег"),
    ("ANCHOR_G1", "водещият на новините", "бял микрофон на ревера"),
    ("BOSS_G2", "шефът", "бяла вратовръзка"),
    ("CASHIER_G3", "касиерката", "бяла престилка"),
    ("SELLER_G4", "продавачът на оръжие", "бели мустаци"),
    ("TRAINER_G5", "фитнес инфлуенсърът", "бяла лента на челото"),
    ("GRANDPA_G6", "съседът ветеран", "един бял медал"),
    ("DETECTIVE_G7", "детективът", "бяла федора"),
    ("BUNKERBRO_G8", "продавачът на курсове за оцеляване", "голяма бяла тактическа раница с навита постелка"),
    ("PRODUCER_G9", "продуцентката", "бяла слушалка"),
    ("OFFICER_G10", "полицайката", "бяла фуражка"),
]
RULES = [
    "Claude прави видеото сам във Google Flow: по 5 клипа на ден (50 безплатни кредита, 360p, 10 кредита на клип), докато станат 55 (9:10).",
    "Всеки ден потребителят влиза в акаунта си сам; Claude не влиза вместо него. Преди да се харчат кредити, Claude пита.",
    "Един проект във Flow за цялото видео: образците на героите, началните кадри и клиповете остават там за следващия ден.",
    "Куките са най-важното: истински чувства, сарказъм, модерни теми, дилеми, неравенство, несправедливост.",
    "Сарказъм и неочаквани обрати; 1–2 емоционални момента; без хепиенд.",
    "Всеки клип започва с нов кадър под нов ъгъл; последният кадър никога не е начален за следващия клип.",
    "Героят може да слага каската и противогаза и да носи гривната на глезена (разрешено от потребителя на 22.12.2026, изключение от master prompt-а). Слага ги само в клиповете, в които промптът го казва; иначе е без нищо.",
    "Flow: проектът „WW3 Could Start Any Minute“ (акаунтът, с който потребителят влиза сам). Героите са запазени там като персонажи (Create character) с образ и глас от Flow: HERO_V1 = Achird, DETECTIVE_G7 = Algenib, ANCHOR_G1 = Charon, BOSS_G2 = Puck (22.12.2026). За следващите: CASHIER_G3 = Callirrhoe, SELLER_G4 = Algieba, TRAINER_G5 = Fenrir, GRANDPA_G6 = Enceladus, BUNKERBRO_G8 = Umbriel, PRODUCER_G9 = Zephyr, OFFICER_G10 = Kore.",
    "Видео във Flow: Omni 1.2 Flash, 360p, 10 сек, x1 = 10 кредита. Началните кадри: Nano Banana 3, x1, 0 кредита, с персонажите като съставки. Ако гласовете пак се разминават, след всеки ден се уеднаквяват с `voice-fix/` (Seed-VC).",
    "От клип 16 (правила от 24–25.12.2026): без нос и без уши (FACE AND BODY RULE и преглед на картинките отблизо преди кредити), светлината стои и най-горе в промпта, след последната дума има поне половин секунда тишина, клиповете се пускат един по един и по реда на историята.",
    "След всеки ден: новите клипове се добавят към пълния клип `WW3-FULL.mp4`, обновена таблица на напредъка и нов Word файл.",
]


# From clip 16 on (23.12.2026): the trainer grew a small tail for a moment in clip 12. Clips 1-15 keep their approved text.
BACK_RULE = (" BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth "
             "simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back "
             "of the head; only the character's one approved marker or story prop may be visible from behind. Follow the turnaround "
             "sheet saved with each character.")


# From clip 16 on (rules of 24-25.12.2026): no nose and no ears, light also at the top of the prompt, silence after the last word.
FACE_RULE = ("FACE AND BODY RULE, the most important rule of this clip: every character is a smooth white toy-like figure, exactly as on the saved "
             "character pictures, never a real person. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the "
             "head are one smooth empty curve. One single material, pure white #FFFFFF, from head to feet: no skin color, no wrinkles, no hair, no "
             "separate fingers, no clothes and no shoes; only the one approved marker is worn. A closer view shows exactly the same simple face, only "
             "bigger, with no new detail.")
SPEECH_RULE = (" SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. "
               "Nobody speaks before the first line, between the lines or after the last line; no other words are added.")


# shared rule from 25.12.2026 ("Без ръкавици", how-we-work/02-daily-flow-routine.md); clips 1-20 stay as approved
NO_GLOVES = ("HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, "
             "step or rim at the wrist and no change of thickness there. No cuffs, no sleeves, no bracelets, nothing worn on the hands; 'mitten hand' describes only the "
             "simple rounded outline.")

# clip 24 came out with "HERO_V1" written under a photo (27.12.2026); from clip 25 on
NO_NAMES = ("NAMES LOCK: names such as HERO_V1, DETECTIVE_G7 or GRANDPA_G6 are only labels in this text; they are never written, printed or shown anywhere in the picture.")

# clip 27 came out with white eyeballs and eyebrows in the shocked close-up (28.12.2026); from clip 28 on
EYES_LOCK = ("EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the smooth white head, "
             "the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every feeling is shown only with the tilt of the "
             "head, the shape of the mouth and the hands.")


def video_prompt(i, c):
    """The finished paragraphs; c["wording"] = [(old, new)] replaces words in this one clip only (after a refusal in Flow)."""
    paras = video_paragraphs(i, c)
    for a, b in c.get("wording", []):
        assert any(a in x for x in paras), f"clip {i + 1}: not found: {a[:60]}"
        paras = [x.replace(a, b) for x in paras]
    return paras


def video_paragraphs(i, c):
    n = i + 1
    new = n >= 16
    start, end = i * 10, n * 10
    speakers = list(dict.fromkeys(w for _, w, _, _ in c["lines"]))
    nxt = (f"NEXT CLIP (Clip {n + 1}) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of "
           f"this clip's last image): {c['next_open']}")
    return [
        OPENING,
        *([FACE_RULE + c.get("face_extra", "")] if new else []),
        *([NO_GLOVES] if n >= 21 else []),
        *([NO_NAMES] if n >= 25 else []),
        *([EYES_LOCK] if n >= 28 else []),
        *([c["set_text"]] if c.get("set_text") else []),
        *([SET_LOCK + c.get("set_extra", "")] if c.get("set_lock") else []),
        (FORMAT.replace("background music, sound effects,", "background music, invented sound effects,") if c.get("sound") else FORMAT).format(shots=len(c["shots"]))
        + (f" SOUND, only quiet natural sounds of the scene: {c['sound']}" if c.get("sound") else "") + (f" LIGHT, must match the starting frame in every shot: {c['light']}" if new else ""),
        ASK,
        f"STORY POSITION: Clip {n} of {N}, timeline {ts(start)}-{ts(end)} of the {N * 10}-second story \"{TITLE}\". "
        f"Story so far: {c['state']}",
        CHAR_LOCK,
        *[c.get("chars", {}).get(k, CHARS[k]) for k in c["cast"]],
        "PRESENCE: " + c["presence"] if "presence" in c else
        f"PRESENCE: in the starting still — {', '.join(c['cast'])}"
        + (" (ANCHOR_G1 only inside the TV screen)" if "ANCHOR_G1" in c["cast"] and n == 2 else "")
        + ". Nobody else enters or leaves. No other character is visible; no unannounced extra and no second main hero.",
        "VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): "
        + " ".join(VOICES[k] for k in speakers),
        "SETTING / PROPS / CURRENT STATES: " + c["loc"]["desc"] + " Props and states now: " + c["props"],
        COLOR_LOCK.format(palette=c["loc"]["palette"], light=c["light"]),
        "SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: " + c["staging"],
        NO_MORPH + (BACK_RULE if new else ""),
        "TIMED SHOTS (exactly 10.0 seconds in total): " + " ".join(c["shots"]),
        DIALOGUE_HEAD + " " + " ".join(f'{t}s | {w} (voice {w}) | {tone} | "{line}"' for t, w, tone, line in c["lines"])
        + (SPEECH_RULE if new else ""),
        "FINAL FRAME OF THIS CLIP: " + c["final"],
        nxt,
        CLOSING,
    ]


INTRO = ("55 клипа по 10 сек (9:10), 16:9, 3D, реплики на английски, без разказвач, по master prompt-а `White man prompt.docx`. "
         "Генерира се във Google Flow по 5 клипа на ден. Героят: `references/IMG_1611-hero.jpg`. Планът на клиповете е одобрен на "
         "22.12.2026; промптовете се пишат по 5 за всеки ден (master prompt-ът: порции по пет), за да се съобразят с истинските "
         "клипове от предния ден. Одобрените промптове не се променят.")

md = [f"# {TITLE}", "", INTRO, "", "## Правилата за това видео", ""] + [f"- {r}" for r in RULES]
md += ["", "## Напредък", "", "| Ден | Клипове | Статус | Бележки |", "| --- | --- | --- | --- |"]
md += [f"| {d} | {c} | {s} | {nt} |" for d, c, s, nt in PROGRESS]
md += ["", "## Героите", "", "| ID | Кой е | Единствен бял белег | Глас |", "| --- | --- | --- | --- |"]
md += [f"| {a} | {b} | {m} | {VOICES[a].split(' — ', 1)[1]} |" for a, b, m in CAST_ROWS]
md += ["", "## Планът на 55-те клипа", "", "| Клип | Време | Какво става |", "| --- | --- | --- |"]
md += [f"| {i + 1} | {ts(i * 10)}–{ts(i * 10 + 10)} | {b} |" for i, b in enumerate(OUTLINE)]
md += ["", f"## Промптовете (написани: клипове 1–{len(CLIPS)})", ""]
for i, c in enumerate(CLIPS):
    md += [f"### CLIP {i + 1} OF {N} — VIDEO PROMPT ({ts(i * 10)}–{ts(i * 10 + 10)})", "", "```", "\n\n".join(video_prompt(i, c)),
           "```", "", f"### CLIP {i + 1} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)", "", "```", c["frame"], "```", ""]
md += ["## Подготовка: картинки без кредити", ""]
for t, p in PREP:
    md += [f"### {t}", "", "```", p, "```", ""]
(HERE / f"{STEM}.md").write_text("\n".join(md), encoding="utf-8")

E = html.escape
h = [f"<html><head><meta charset='utf-8'><title>{E(TITLE)}</title></head><body style='font-family:Calibri'>",
     f"<h1>{E(TITLE)}</h1>", f"<p>{E(INTRO)}</p>", "<h2>Правилата за това видео</h2><ul>"]
h += [f"<li>{E(r)}</li>" for r in RULES]
h.append("</ul><h2>Напредък</h2><table border='1' cellpadding='4'><tr><th>Ден</th><th>Клипове</th><th>Статус</th><th>Бележки</th></tr>")
h += [f"<tr><td>{d}</td><td>{c}</td><td>{E(s)}</td><td>{E(nt)}</td></tr>" for d, c, s, nt in PROGRESS]
h.append("</table><h2>Героите</h2><table border='1' cellpadding='4'><tr><th>ID</th><th>Кой е</th><th>Единствен бял белег</th><th>Глас</th></tr>")
h += [f"<tr><td>{a}</td><td>{E(b)}</td><td>{E(m)}</td><td>{E(VOICES[a].split(' — ', 1)[1])}</td></tr>" for a, b, m in CAST_ROWS]
h.append("</table><h2>Планът на 55-те клипа</h2><table border='1' cellpadding='4'><tr><th>Клип</th><th>Време</th><th>Какво става</th></tr>")
h += [f"<tr><td>{i + 1}</td><td>{ts(i * 10)}–{ts(i * 10 + 10)}</td><td>{E(b)}</td></tr>" for i, b in enumerate(OUTLINE)]
h.append(f"</table><h2>Промптовете (написани: клипове 1–{len(CLIPS)})</h2>")
for i, c in enumerate(CLIPS):
    h.append(f"<h2>CLIP {i + 1} OF {N} — VIDEO PROMPT ({ts(i * 10)}–{ts(i * 10 + 10)})</h2>")
    h += [f"<p>{E(p)}</p>" for p in video_prompt(i, c)]
    h.append(f"<h3>CLIP {i + 1} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)</h3><p>{E(c['frame'])}</p>")
h.append("<h2>Подготовка: картинки без кредити</h2>")
for t, p in PREP:
    h.append(f"<h3>{E(t)}</h3><p>{E(p)}</p>")
h.append("</body></html>")
(HERE / f"{STEM}.html").write_text("\n".join(h), encoding="utf-8")
print("written", STEM, "clips:", len(CLIPS))
