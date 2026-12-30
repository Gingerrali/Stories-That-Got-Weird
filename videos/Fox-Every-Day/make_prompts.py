"""Прави документа на "Grandpa's Last Guest" (54 клипа, 9:05): Fox-Production-v2.md и .html (.html -> .docx с textutil).

По образеца на videos/WW3-Any-Minute/make_prompts.py и по master prompt-а (Stage 3). Общите части са написани веднъж и
влизат с едни и същи думи във всеки клип. Планът се чете от Fox-Every-Day-Outline-v2.md. Всеки ден в CLIPS се добавят следващите 5
клипа, а одобрените не се променят.

Версия 2 (29.12.2026): старият клип 27 (тъмната стая и леглото) е махнат, всички след него са с един номер по-малко.

Пускане: python3 make_prompts.py && textutil -convert docx Fox-Production-v2.html
"""
import html
import re
from pathlib import Path

TITLE = "Grandpa's Last Guest"
N = 54
HERE = Path(__file__).parent
STEM = "Fox-Production-v2"


def ts(sec):
    return f"{sec // 60:02d}:{sec % 60:02d}"


# ---------------------------------------------------------------- общи части
OPENING = ("Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. "
           "Match its camera angle, composition, character positions, props, facial expressions, colors and lighting "
           "BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.")
# в режим Ingredients кадърът е само образец: на прага (клип 7) Flow смени стените от охра на сиво. Затова стаята има и втора картинка, без хора.
SET_LOCK = ("SET LOCK, as important as the characters: two of the attached pictures show this room. The picture with the characters at the table or in the room is the "
            "starting frame. The picture of the EMPTY room shows the SAME room and is used only for the set: copy its warm ochre plaster walls #B98F5E, dark timber "
            "beams, plank door, black wall telephone, small window, wooden rocking chair with the blanket, black stove with the gray tiles and the green cabinet. "
            "The walls stay warm ochre plaster in every frame, never gray, never bare stone, never white. Nothing in the room is redesigned, replaced, moved or added: no "
            "new door, window, clock, lamp or picture. The cold daylight of the empty-room picture is NOT used; the light is the evening light of the starting frame. "
            "HEAD ANGLE: the head of GRANDPA_G1 is always seen from the front or in three-quarter view with both eyes visible; he never turns into a side "
            "profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump.")
TWO_FRAMES = ("SET LOCK, as important as the characters: two of the attached pictures show this room on this same evening. PICTURE A ({a}) is the starting frame and "
              "the exact look of SHOT 1. PICTURE B ({b}) is the exact look of the opening of SHOT 2: at the cut the clip jumps straight to PICTURE B, with the same "
              "camera position, the same room, the same places of the characters and the same light. Both pictures show ONE and the same room: the same warm ochre plaster walls #B98F5E, "
              "dark timber beams, plank door and evening light. The walls are never gray, never bare stone, never white. Nothing in the room is redesigned, replaced, moved or "
              "added: no new door, window, clock, lamp or picture. HEAD ANGLE: {head} He never turns into a side profile. His mustache is one "
              "wide, flat, combed brush of hair in every frame, never a round lump.")
THREE_FRAMES = ("PICTURE LOCK, as important as the characters: three of the attached pictures are the exact openings of the three shots; they show three DIFFERENT evenings of the same winter. PICTURE A "
                "({a}) is the starting frame and the exact look of SHOT 1. PICTURE B ({b}) is the exact look of the opening of SHOT 2. PICTURE C ({c}) is the exact look of the opening of SHOT 3. At every cut the clip "
                "jumps straight to the next picture, with the same camera position, the same place, the same places of the characters and the same light. The walls inside and outside are the same warm ochre "
                "plaster #B98F5E with dark timber beams, never gray, never bare stone, never white. Nothing is redesigned, replaced, moved or added: no new door, window, clock, lamp or picture. HEAD ANGLE: "
                "{head} He never turns into a side profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump.")
STREET_FRAMES = ("PICTURE LOCK, as important as the characters: three of the attached pictures are the exact openings of the three shots; all three are seen from OUTSIDE, from the same snowy street in front of the SAME small village shop, at the same moment of the same day. PICTURE A ({a}) is the "
                 "starting frame and the exact look of SHOT 1. PICTURE B ({b}) is the exact look of the opening of SHOT 2. PICTURE C ({c}) is the exact look of the opening of SHOT 3. At every cut the clip jumps straight to the next picture, with the same camera position, the same shop front, the same "
                 "places of the characters and the same cold daylight. The shop front is always the same sage-green painted wood, never another color. Nothing is redesigned, replaced, moved or added: no new door, window, sign or lamp. HEAD ANGLE: {head} He never turns into a side profile. His mustache "
                 "is one wide, flat, combed brush of hair in every frame, never a round lump.")
PAIR_FRAMES = ("PICTURE LOCK, as important as the characters: two of the attached pictures are the exact openings of the two shots; both show {place}. PICTURE A ({a}) is the starting frame and the exact look of SHOT 1. PICTURE B ({b}) is the exact look of the opening of SHOT 2: at the "
               "cut the clip jumps straight to PICTURE B, with the same camera position, the same place, the same places of everybody and the same light. Nothing is redesigned, replaced, moved or added: no new door, window, lamp, sign or picture. No text, no letters, no numbers and no character "
               "name is ever written anywhere in the picture. {head}")
HERO_LOCK = ("MOST IMPORTANT RULE OF THIS CLIP: whenever HERO_V1 is visible, he is exactly the smooth pure-white #FFFFFF toy-like figure from the saved character picture and the starting frame: enormous round white head, two small solid-black oval eyes, one small flat mouth, bare smooth white body, simple rounded white hands. "
             "The face stays flat and empty like an egg: no nose, no ears, no eyebrows, no hair, no wrinkles, no skin color, no fingers, no clothes. A close shot shows the same simple face, only bigger. NEVER turn him into a real person.")
SHOP_FRAMES = ("SET LOCK, as important as the characters: two of the attached pictures show this small village shop at the same moment. PICTURE A ({a}) is the starting frame and "
               "the exact look of SHOT 1. PICTURE B ({b}) is the exact look of the opening of SHOT 2: at the cut the clip jumps straight to PICTURE B, with the same "
               "camera position, the same shop, the same places of the characters and the same light. Both pictures show ONE and the same shop with the same wooden counter and the same cold daylight. "
               "Nothing in the shop is redesigned, replaced, moved or added: no new door, window, clock, lamp, sign or picture. HEAD ANGLE: {head} He never turns into a side profile. His mustache is one "
               "wide, flat, combed brush of hair in every frame, never a round lump.")
FORMAT = ("Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with {shots} connected timed shots, "
          "natural spoken English and accurate mouth sync. TIME OF DAY AND LIGHT: {time} Do not display instructions, prompt "
          "syntax, captions or title words. No narrator, background music, sound effects, subtitles, speech bubbles, logos, "
          "watermarks or unnecessary written labels.")
ASK = "ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!"
CHAR_LOCK = ("MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual "
             "reference. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, "
             "two naturally attached slim white arms ending in simple white mitten hands, and two short white legs with rounded feet. "
             "The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny "
             "dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, hair, ears, costume or "
             "accessory. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make him "
             "colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the "
             "SAME uniformly pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white "
             "distinctive feature. APPROVED EXCEPTION FOR THIS STORY: the two grandparents GRANDPA_G1 and GRANDMA_G4 are visibly OLD, with the "
             "aged, kind faces described below, sculpted in the same pure-white #FFFFFF material; HERO_V1 and PEANUT_CHILD stay completely "
             "smooth. Render environments as richly textured dimensional cinematic 3D.")
SPECIES = ("the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small "
           "narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 "
           "and one short flat mouth #222222, mouth interior #252525 only while speaking)")


def guest(gid, role, size, marker, persona):
    return (f"{gid} — {role}: {SPECIES}, {size}; exactly ONE white #FFFFFF marker and nothing else worn or attached: {marker}. "
            f"{persona}")


def elder(gid, role, size, face, persona):
    """От клип 2 нататък: без думи, които теглят към истински човек (клип 2 излезе с кожа, нос, уши и дрехи)."""
    return (f"{gid} — {role}: NOT a human but a pure-white sculpted toy-like figure, exactly the one on the saved {gid} character picture: the SAME "
            f"#FFFFFF species and body as HERO_V1 (enormous round head about half of figure height, small bare torso, two slim attached arms with "
            f"mitten hands, two short legs with rounded bare feet, two small solid-black oval eyes #222222, no nose, no ears), {size}. OLD AND "
            f"VERY KIND FACE, identical in every shot, all in the same pure-white material as gentle shallow relief on one round smooth head: {face} Rounded back, lowered "
            f"shoulders. Nothing else is worn. {persona}")


ELDER_LOCK = ("MOST IMPORTANT RULE OF THIS CLIP: {who} the same smooth pure-white #FFFFFF sculpted toy-like {fig} as on the saved character "
              "{pic} and in the starting frame, in EVERY shot, from every side and after every camera cut: giant round white head, solid-black oval "
              "eyes, bare smooth white body, white mitten hands, white rounded bare feet. The face is OLD in every shot, close-ups included, "
              "with the same wrinkles, hair and eyebrows as on the saved character {pic}, and the middle of the face stays flat: a face made only of "
              "two black oval eyes without eye whites, eyebrows, wrinkles and one small mouth. "
              "Between the eyes and the mouth or mustache the surface is smooth and empty like an egg, and the outline of the face from the forehead to the "
              "mouth is one single round curve. At the sides of the head there is only combed hair with thin grooves; everything below it is smooth and empty. "
              "CLOSE-UPS: a close-up shows exactly the same simple face from the saved {pic}, only bigger; it adds no new detail, no new bump and no new part. "
              "NEVER turn {them} into a real person: no skin color, no pink, no nose, no ears, no fingers, no gray hair, and no clothes or shoes at "
              "all. All characters in this clip are made of the same white material.")


FOX_RULE = ("The FOX is the only exception in this clip: a real four-legged wild fox with real orange fur, never white, never a toy, never standing on two "
            "legs; and nothing of the fox (fur, orange color, ears, muzzle, tail) ever passes to {them}.")


def elder_lock(cast):
    e = [k for k in cast if k in ("GRANDPA_G1", "GRANDMA_G4")]
    if len(e) == 2:
        return ELDER_LOCK.format(who="GRANDPA_G1 and GRANDMA_G4 are", fig="figures", pic="pictures", them="them")
    lock = ELDER_LOCK if "FOX" not in cast else ELDER_LOCK.replace("All characters in this clip are made of the same white material.", FOX_RULE)
    return lock.format(who=f"{e[0]} is", fig="figure", pic="picture", them={"GRANDPA_G1": "him", "GRANDMA_G4": "her"}[e[0]])


CHARS = {
    "HERO_V1": (
        "HERO_V1 — THE WHITE HERO, the channel's only recurring character; in this story he is the GROWN-UP GRANDSON whom his grandfather "
        "calls Peanut. No marker and no accessory: smooth opaque #FFFFFF body; large almost circular separate head (about half of total "
        "figure height); small tapered torso; exactly two narrow arms with soft rounded mitten hands attached at the upper torso; two "
        "short sturdy rounded legs with small flat feet; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth "
        "#222222 on the head only (optional mouth interior #252525 during speech); kind but always busy, looks away when he feels "
        "guilty. Signature acting: slightly tilts the giant head, pauses before speaking, lifts one small hand. Hands hold objects with "
        "the rounded mitten tip or by closing around the object; never floating or extra hands."),
    "PEANUT_CHILD": (
        "PEANUT_CHILD — THE SAME HERO_V1 AS A SMALL CHILD, twenty years earlier: exactly the design, proportions and material of HERO_V1 "
        "(enormous round #FFFFFF head about half of figure height, small narrow torso, two slim attached arms with mitten hands, two "
        "short legs with rounded feet, two tiny oval eyes #222222 and one short mouth #222222 that rests in a tiny gentle smile, mouth interior #252525 only while "
        "speaking), only scaled down to about half of GRANDPA_G1's height; no marker, no hair, no clothes. Joyful, trusting, cannot keep "
        "still. Signature acting: shoulders shake when he giggles, looks up at his grandfather with the whole head."),
    "GRANDPA_G1": elder(
        "GRANDPA_G1", "THE GRANDFATHER, THE MAIN CHARACTER OF THIS STORY", "about 5% shorter than the grown-up hero",
        "a white flat cap always on the head; at each temple, directly under the edge of the cap, one short flat patch of straight white hair strands combed backwards, with thin parallel grooves and a few pointed tips, lying tight against the head, so that it reads as combed hair at first glance; big bushy white eyebrows "
        "sloping down gently at the outer ends; a full white mustache; clearly visible curved forehead wrinkles, laugh lines at the outer "
        "corners of the eyes, bags under the eyes and smile folds in the cheeks; the space between the eyes and the mustache is completely flat "
        "and empty, the mustache sits directly on the smooth face; below and behind that hair the side of the head is one smooth, empty, round surface; a small "
        "mouth #222222 visible under the mustache (interior #252525 only while speaking).",
        "Warm, proud, gently funny, never complains and hides his loneliness behind small jokes. Signature acting: slow careful steps, "
        "a tiny nod before he speaks, one mitten hand laid softly on whatever he loves."),
    "GRANDMA_G4": elder(
        "GRANDMA_G4", "THE GRANDMOTHER (only in clips 1–3, twenty years earlier)", "about 10% shorter than GRANDPA_G1",
        "smooth wavy white sculpted hair combed back into one round bun on top; thin kindly raised white eyebrows; small round thin white-rimmed "
        "glasses with clear lenses that never hide the eyes; clearly visible forehead wrinkles, laugh lines, bags under the eyes and smile folds in "
        "the round white cheeks; the space between the glasses and the mouth is completely flat and empty, the glasses rest directly on the smooth "
        "face; the wavy hair covers both sides of the head, the arms of the glasses simply disappear under it, and below the hair the cheek is one smooth round surface; a small mouth #222222 (interior #252525 only while speaking).",
        "Tender, practical, scolds only out of love. Signature acting: both mitten hands on her hips, then a soft tilt of the head."),
    "MARTA_G2": guest(
        "MARTA_G2", "THE NEIGHBOR WHO RUNS THE VILLAGE SHOP", "about 5% shorter than GRANDPA_G1 and slightly wider",
        "one plain white village headscarf of thin soft cloth covering the top, the sides and the back of the head, tied with one small knot under the chin; the whole smooth round face is visible, with a small kind smile, no hair, no nose, no ears",
        "Kind, talkative, always sure she has understood everything. Signature acting: leans forward on both mitten hands, nods "
        "quickly while others speak."),
    "DAUGHTER_G3": guest(
        "DAUGHTER_G3", "THE GRANDFATHER'S DAUGHTER, THE HERO'S MOTHER", "same height as the grown-up hero",
        "one short white pearl necklace around the neck",
        "Loving, tired, always between two tasks. Signature acting: holds the phone between other chores, looks at her watchless wrist."),
    "FOX": (
        "FOX — A REAL WILD FOX, an animal and not a person: natural four-legged fox anatomy in the same soft high-quality 3D style, slim "
        "body the size of a real fox next to GRANDPA_G1, thick fur in warm orange #D9712B, cream chest and cheeks #F3E3CB, dark-brown "
        "lower legs #3A2A24, a full bushy tail with a cream tip, amber eyes #C98A1B, black nose #1F1A18, and ONE small notch in the "
        "outer edge of its left ear. It never speaks, never makes human facial expressions, never stands on two legs and wears nothing. "
        "Calm, curious, dignified. Signature acting: sits very still with the tail around its paws, tilts the head, ears turn toward a "
        "voice."),
}
SLIPPERS_ON = ("PEANUT_CHILD wears the small red hand-knitted wool slippers #C0392B with a short ribbed cuff on his two feet (story-prop exception approved by the "
               "user, clips 1–2 only); they never change his foot or leg shape and nothing else is worn.")
VOICES = {
    "HERO_V1": ("HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural "
                "General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under "
                "stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. "
                "Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip."),
    "PEANUT_CHILD": ("PEANUT_CHILD (voice PEANUT_CHILD_V1) — a small child of about six, bright high clear voice, General American "
                     "English, light breathy timbre, happy quick rhythm, sincere and never squeaky or cartoonish. One-off episode role "
                     "voice; identical in every clip."),
    "GRANDPA_G1": ("GRANDPA_G1 (voice GRANDPA_V1) — elderly masculine soft low register, warm breathy timbre with a light rasp, "
                   "General American English, slow gentle pace with small thoughtful pauses, a smile in the voice even when he is sad. "
                   "One-off episode role voice; identical in every clip."),
    "GRANDMA_G4": ("GRANDMA_G4 (voice GRANDMA_V1) — elderly feminine gentle mid register, soft velvety timbre, General American "
                   "English, calm rhythm, mock-strict emphasis that melts into tenderness. One-off episode role voice; identical in "
                   "every clip."),
    "MARTA_G2": ("MARTA_G2 (voice MARTA_V1) — elderly feminine full low-mid register, warm slightly husky timbre, General American "
                 "English, lively neighborly rhythm, bright emphasis on good news. One-off episode role voice; identical in every clip."),
    "DAUGHTER_G3": ("DAUGHTER_G3 (voice DAUGHTER_V1) — middle-aged feminine warm mid register, clear timbre, General American English, "
                    "slightly hurried rhythm with an apologetic softening at the end of phrases. One-off episode role voice; identical "
                    "in every clip."),
}
KEEP_LIGHT = ("Keep white balance, exposure, contrast, shadow density, highlight warmth and saturation identical from the first to the "
              "last frame of this clip and consistent with adjoining clips in the same location.")
COLOR_LOCK = ("MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; "
              "every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). "
              "Scene palette, locked exactly: {palette}. Lighting: {light} {keep} Neutral gray shading and mild reflected scene color "
              "on the white bodies is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no "
              "glossy plastic or glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft "
              "shadow, never gray or tinted. White figures always stand out clearly against a darker or colored background, never "
              "lost in white snow.")
NO_MORPH = ("NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs "
            "and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, "
            "disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen "
            "characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership "
            "are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. "
            "Nobody is ever hurt.")
BACK_RULE = (" BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth "
             "simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back "
             "of the head; only the character's one approved marker or story prop may be visible from behind (GRANDMA_G4's sculpted white hair and bun also cover the "
             "back of her head; the fox, a real animal, keeps its natural tail). Follow the turnaround sheet saved with each character.")
DIALOGUE_HEAD = ("EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes "
                 "when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth "
                 "shapes on anyone):")
CLOSING = ("Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. " + ASK)
END_HOLD = (" End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.")
FRAME_END = ("make the main character absolutely identical in appearance to the one on the reference picture attached "
             "(you can change position of the body and emotions only)")
LOOK = "a pure-white #FFFFFF soft-3D figure (giant round head, small torso, two mitten hands, short legs, tiny #222222 oval eyes, flat #222222 mouth)"
OLD_LOOK = ("the white toy {who} exactly as on the attached character picture: a pure-white #FFFFFF sculpted soft-3D figure (giant round smooth head, small "
            "body, two mitten hands, short legs, two small solid-black #222222 oval eyes, rounded back; between the eyes and the mouth the face is flat, "
            "smooth and empty like an egg)")
GRANDPA_S = ("GRANDPA_G1, " + OLD_LOOK.format(who="grandfather") + " with a white flat cap, bushy white eyebrows, a full white mustache with combed "
             "grooves, visible wrinkles and laugh lines, at the temples directly under the cap a short flat patch of straight white hair strands combed "
             "backwards with thin parallel grooves and pointed tips, below and behind it the side of the head smooth and empty, small #222222 mouth")
GRANDMA_S = ("GRANDMA_G4, " + OLD_LOOK.format(who="grandmother") + " with wavy white hair combed into a round bun, small round white-rimmed "
             "glasses, visible wrinkles and laugh lines, small #222222 mouth")
MARTA_S = ("MARTA_G2, the white toy neighbor exactly as on the attached character picture: " + LOOK + ", one plain white village headscarf of thin soft cloth covering the top, the sides and the back of the "
           "head and tied with one small knot under the chin, the whole smooth round face visible, a small kind smile, no hair, no wrinkles, no nose, no ears")
CHILD_S = "PEANUT_CHILD, the same pure-white species as a small child half his height, tiny gentle smile, no cap, no hair"

# ---------------------------------------------------------------- места
YARD = dict(
    desc=("realistic dimensional 3D small farmyard in a mountain village on a snowy night. A low old stone-and-timber cottage with "
          "ochre walls #B98F5E and a dark roof #4A3B32; in the middle of its front wall a wooden front door #6E4428 with one stone "
          "step, and one glowing window #FFC46B beside the door. A long chest-high woodpile #7A5236 is stacked along the front wall on "
          "the other side of the door. In front of the cottage lies the open snowy yard, then a low wooden fence #5C4634 with a gate, "
          "then the dark pine forest #14202E; a small old wooden barn #4F4A45 stands at the far side of the yard. No other people, no animals, no vehicles."),
    palette=("night sky #16233F, snow in blue shadow #6F8DB3, forest #14202E, cottage walls #B98F5E, roof #4A3B32, door #6E4428, "
             "window and lantern light #FFC46B, woodpile #7A5236, fence #5C4634, slippers red #C0392B, zinc bucket #8D979E"),
)
ROOM = ("realistic dimensional 3D single main room of the same old cottage: warm ochre plaster walls #B98F5E with dark timber beams #5A3D28, wide "
        "plank floor #7B5636. The layout never changes: the wooden front door #6E4428 is in the front wall; seen from inside the room, a small window is to the right of the door with a round woven straw mat #B89B6A on the floor under it, and to the left of the door hang an old black rotary wall telephone #1E1E24 and a paper wall calendar with a plain empty grid and no letters or "
        "numbers; a black iron stove #2A2A2C stands against the opposite wall; beside the stove stands Grandma's wooden "
        "armchair #6B4A2E; a long wooden table #8A5A35 with five wooden chairs stands in the middle of the room; "
        "a small dark kitchen corner and a second small window are at the far end.")
ROOM_PAL = ("walls #B98F5E, beams #5A3D28, floor #7B5636, door #6E4428, straw mat #B89B6A, stove #2A2A2C, armchair #6B4A2E, table "
            "#8A5A35, telephone #1E1E24, calendar paper #EDE3CF, knitted blanket gray-blue #5D7A99, slippers red #C0392B")
ROOM_THEN = dict(desc=ROOM + " Twenty years earlier: the room is lived-in, warm and glowing.",
                 palette=ROOM_PAL + ", fire glow #FF9A4A")
ROOM_NOW = dict(desc=ROOM + " Present day: everything is clean but still and quiet; a folded gray-blue knitted blanket #5D7A99 lies on the "
                "seat of Grandma's empty armchair.",
                palette=ROOM_PAL + ", cold morning light #A9C3DD, weak stove glow #C9713A")
ROOM_REAL = (ROOM.replace("stands against the opposite wall; beside the stove stands Grandma's wooden armchair",
                          "stands at the right, in front of a few gray wall tiles, next to a green kitchen cabinet; beside the stove stands Grandma's wooden rocking chair")
             .replace("a paper wall calendar with a plain empty grid and no letters or numbers", "a completely blank white paper calendar"))
ROOM_EVE = dict(desc=ROOM_REAL + " Present day, a winter EVENING: one small warm lamp hangs above the table, dark blue night behind the frosted windows; a folded "
                "gray-blue knitted blanket #5D7A99 lies on the seat of Grandma's empty rocking chair.",
                palette=ROOM_PAL.replace("armchair #6B4A2E", "rocking chair #6B4A2E") + ", plates cream #E9DFCF, linen tablecloth faded blue #5F7896, lamp light #FFC98A, night window blue #1E2E4C, weak stove glow #C9713A")
ROOM_SEEN = dict(desc=ROOM_EVE["desc"].replace("a completely blank white paper calendar", "a paper wall calendar with a small landscape picture on top and an empty grid below, no letters or numbers")
                 .replace("hang an old black rotary wall telephone #1E1E24 and", "an old black rotary telephone #1E1E24 stands on a small wooden wall shelf and above it hangs"),
                 palette=ROOM_EVE["palette"])  # както е в приетите клипове 8 и 10
ROOM_SHELF = dict(desc=ROOM_SEEN["desc"].replace("an old black rotary telephone #1E1E24 stands on a small wooden wall shelf and above it hangs", "there is a small EMPTY wooden wall shelf #6B4A34 and above it hangs"),
                  palette=ROOM_SEEN["palette"].replace("telephone #1E1E24, ", ""))  # клип 17: Flow отказва „дядо с телефон“, телефонът се връща после тук
YARD_NOW = dict(
    desc=("the SAME small farmyard in the mountain village, present day, on a snowy winter night: the low old stone-and-timber cottage with ochre walls "
          "#B98F5E and a dark roof #4A3B32; single stones set in the plaster and dark timber beams; in its front wall the dark-brown front door #6E4428 of rough vertical planks with two iron strap hinges and an iron handle, one low flat stone step in front of it, one glowing window #FFC46B to the left of the door, a snowy woodpile #7A5236 at the far left; the open snowy yard in front, a low "
          "wooden fence #5C4634, the dark pine forest #14202E beyond it. No other people, no other animals, no vehicles."),
    palette=("night sky #16233F, snow in blue shadow #6F8DB3, forest #14202E, cottage walls #B98F5E, roof #4A3B32, door #6E4428, doorway and window light "
             "#FFC46B, woodpile #7A5236, linen tablecloth faded blue #5F7896, fox orange #D9712B, fox cream #F3E3CB"),
)
YARD_DAY = dict(
    desc=(YARD_NOW["desc"].replace("on a snowy winter night", "on a cold gray winter MORNING").replace("one glowing window #FFC46B", "one small dark window")),
    palette=("overcast sky #C4CED8, snow #E8EEF3 with soft blue shadows #A9BCCB, forest #33413F, cottage walls #B98F5E, roof #4A3B32, door #6E4428, woodpile and split logs #8A6242, ice #BFD0DC, fox orange #D9712B, fox cream #F3E3CB"),
)
APARTMENT = dict(
    desc=("a small modern city apartment high above a big city, on a winter evening: a plain dark wooden desk #4A3A30 in front of a large window with countless soft blurred city lights in the night, plain gray-blue walls #55636F, one switched-on desk lamp with a small neutral light, one open silver laptop, "
          "one dark mug; everything is tidy, cool and impersonal, no decoration, no pictures on the walls. No other people, no animals."),
    palette=("walls #55636F, desk #4A3A30, laptop #A8ADB3, night window #18222F with small soft bokeh lights #D9B98A and #8FB2D9, lamp light #E8DCC8, mug #2F3A44, phone #15171B, warm glow of the phone screen #FFC98A"),
)
EVENINGS = dict(
    desc=("the same old cottage on three different winter evenings. PLACE A, inside (SHOT 1 and SHOT 2): " + ROOM_SEEN["desc"] + " PLACE B, outside at the front door (SHOT 3): " + YARD_NOW["desc"]),
    palette=("PLACE A: " + ROOM_SEEN["palette"] + ", newspaper paper #D8D2C4, playing-card backs faded blue #5F7896; PLACE B: " + YARD_NOW["palette"].replace("linen tablecloth faded blue #5F7896, ", "")
             + ", pinecone brown #6B4A2F"),
)
SHOP = dict(  # както е в одобрената картинка „Two figures in village s…“ (frames/clip14-start.jpg)
    desc=("realistic dimensional 3D interior of a tiny old village shop on a cold winter day, present day: muted sage-green vertical plank walls #6E8070; at the left, behind the counter, dark wooden shelves #4E3B2E full of plain glass jars, "
          "round loaves of bread, small cloth sacks and simple boxes without any labels; one long worn wooden counter #6B4A34 runs from the near left into the depth of the shop, with an old brass scale #A88850 at its far end; on the far wall, "
          "left of the window, hangs an old black telephone #1E1E24; in the far wall at the right one large green-framed shop window and, right beside it, the green entrance door #6E8070 with a big glass pane and a small handle; "
          "outside the glass a snowy village street in cold daylight. No signs, no price tags, no letters, no numbers anywhere. No other people."),
    palette=("walls, window frame and door #6E8070, shelves #4E3B2E, counter #6B4A34, brass scale #A88850, telephone #1E1E24, bread #B98A52, jars #A9B4AE, cloth sacks #B4A58C, wrapping paper #B79A72, sausages brown #8A5040, "
             "coins #C9C5BC, window daylight #C9D8E4, snow outside #DCE4EA"),
)
STREET = dict(  # същият магазин отвън: вратата е отляво, прозорецът вдясно от нея (отвътре е обратно)
    desc=("realistic dimensional 3D snowy village street in front of the SAME tiny old village shop on the same cold winter day, seen from OUTSIDE: a low old shop front of painted sage-green wooden planks #6E8070 under a snowy eave; at the left the green entrance door #6E8070 with one big glass pane and a "
          "small dark iron handle, one flat snowy stone step in front of it; right beside the door, to its right, one large green-framed shop window with thin green bars; through the glass the shop inside is visible: dark wooden shelves #4E3B2E with plain jars and round loaves, the end of the worn wooden "
          "counter #6B4A34. The old black telephone #1E1E24 hangs INSIDE on the front wall just right of the window, so that whoever is on the telephone stands close behind the window and faces the street. Snow on the ground, on the step and on the window ledge. No signs, no letters, no numbers, no "
          "lamps, no cars, no other people, no animals."),
    palette=("shop front, door and window frames #6E8070, snow #DCE4EA, stone step #8C8F92, iron handle #3A3A3E, shelves inside #4E3B2E, counter inside #6B4A34, bread #B98A52, telephone receiver #1E1E24, wrapping paper of the parcel #B79A72, "
             "string #8A7452, cold daylight #C9D8E4"),
)
ROOM_QUIET = dict(desc=ROOM_SHELF["desc"].replace("there is a small EMPTY wooden wall shelf #6B4A34 and above it hangs", "hangs"),
                  palette=ROOM_SHELF["palette"])  # клипове 21, 22, 25: без телефон и без рафт в думите, за да не откаже Flow
ROOM_EMPTY_CHAIR = dict(desc=re.sub(r"a folded gray-blue knitted blanket #5D7A99 lies on the seat of Grandma's empty [a-z ]*chair", "Grandma's wooden rocking chair is empty, its seat is bare", ROOM_QUIET["desc"]),
                        palette=ROOM_QUIET["palette"])  # клип 22: одеялото е в ръцете на дядо
assert "seat is bare" in ROOM_EMPTY_CHAIR["desc"], "одеялото още е на стола"
TWO_HOMES = dict(
    desc=("two separate places on the same dark winter evening, joined by a call. PLACE A (SHOT 1 and SHOT 3), the kitchen of a modern family apartment in the big city: plain pale gray kitchen cabinets #B9BDBE without handles, one light stone worktop #D8D5CF, a cutting board with one half-sliced loaf of bread, three open "
          "empty lunch boxes #7F9BB0 in a row, one round white ceiling light, one dark window with a few soft blurred city lights; tidy, bright, hurried. PLACE B (SHOT 2), the old cottage in the mountains: warm ochre plaster wall #B98F5E with one dark timber beam #5A3D28, one small deep window with a wide old wooden windowsill #6B4A34 "
          "and short green plaid curtains #5E6F55 drawn aside; behind the frosted glass dark blue night and slowly falling snow; on the windowsill lies one single brown pinecone #6B4A2F. No other people, no animals."),
    palette=("PLACE A: cabinets #B9BDBE, worktop #D8D5CF, bread #B98A52, lunch boxes #7F9BB0, smartphone #1E1E24, neutral kitchen light #EFEDE6, night window #18222F; PLACE B: wall #B98F5E, beam #5A3D28, windowsill #6B4A34, curtains #5E6F55, pinecone #6B4A2F, night glass #1E2E4C, lamp light #FFC98A"),
)
GATE = dict(
    desc=("the SAME small snowy farmyard of the SAME old cottage on a dark blue winter EVENING, seen at the front fence by the village path: a low old wooden fence #5C4634 with snow on its rails and one low wooden gate, which stands wide open at the left; at the other side of the opening one thick square wooden gate post with a broad flat top, as wide as a small table, covered by a thin layer of "
          "snow; behind the fence the open snowy yard and, some twenty steps away, the low stone-and-timber cottage with ochre walls #B98F5E, a dark roof #4A3B32, the closed plank front door #6E4428 with one flat stone step and, to the left of the door, one glowing window #FFC46B with a thin cream curtain drawn completely across it; on the bright "
          "curtain only two soft dark shadows are visible, sitting opposite each other at a table: a big round head with a flat cap, and a smaller shape with a pointed top. Dark pine forest #14202E on both sides. No other people, no animals outside, no vehicles, no street lamps."),
    palette=("night sky #16233F, snow in blue shadow #6F8DB3, forest #14202E, fence and gate post #5C4634, cottage walls #B98F5E, roof #4A3B32, door #6E4428, window light and curtain #FFC46B, soup pot dull blue enamel #5F7896, folded cloth cream #E4DAC6"),
)
CALL = dict(
    desc=("two separate places joined by a phone call. PLACE A: " + ROOM_NOW["desc"] + " PLACE B: realistic dimensional 3D quiet office "
          "coffee corner in the city, far away: slate-blue wall #4C6378, gray carpet #6E7378, a dark coffee machine #2E3338 on a light-oak "
          "counter #C9A675, one tall window with gray city daylight. The coffee corner is completely empty except for HERO_V1."),
    palette=("PLACE A: " + ROOM_NOW["palette"] + "; PLACE B: wall #4C6378, carpet #6E7378, coffee machine #2E3338, counter #C9A675, "
             "paper cup #E9DFCF, smartphone #1E1E24, city daylight #DCE4EA"),
)
ROOM_DAY = dict(  # клип 26: същата стая сутрин, без телефон в думите
    desc=(ROOM_QUIET["desc"].replace("a winter EVENING: one small warm lamp hangs above the table, dark blue night behind the frosted windows", "a clear winter MORNING: bright soft snow light falls through the frosted windows, the lamp above the table is switched off")),
    palette=(ROOM_QUIET["palette"].replace("lamp light #FFC98A, night window blue #1E2E4C", "morning window light #DCE8F2")),
)
assert "winter MORNING" in ROOM_DAY["desc"] and "#DCE8F2" in ROOM_DAY["palette"], "стаята още е вечерна"
VILLAGE = dict(
    desc=("the main street of the small mountain village on a gray-blue winter AFTERNOON after snowfall: a narrow snowy street that runs from the depth of the picture toward the camera, low old dark timber houses #4A3B32 with ochre plaster #A98458 and snowy roofs close on both sides, at the left in the middle distance the SAME small shop front of painted sage-green planks #6E8070 with one green-framed window, "
          "low stone walls with snow caps, a few footprints. No signs, no letters, no numbers, no cars, no street lamps, no other people, no animals."),
    palette=("overcast sky #A9B7C4, snow #C9D6E2 with blue shadows #8FA8BF, houses #4A3B32 and #A98458, shop front #6E8070, stone walls #7C8084, both wooden chairs warm brown #7A5236"),
)
FIFTH_CHAIR = dict(  # клип 27: стаята през деня, улицата, стаята вечерта, както е в картинките
    desc=("two places on the same winter day. PLACE A (SHOT 1 and SHOT 3), the single main room of the SAME old cottage, always from the SAME camera position: warm ochre plaster walls #B98F5E with dark timber beams #5A3D28, wide plank floor #7B5636, one dark plank door at the left, one small deep window with frosted glass in the middle of the back wall, Grandma's old empty rocking chair under it, "
          "a black iron stove #2A2A2C with a small orange fire in front of a few gray wall tiles, a green kitchen cabinet #6E7F5C at the right edge, a long wooden table #8A5A35 with EXACTLY FOUR light brown wooden chairs in the right half, two in front of it and two behind it. In SHOT 1 it is a gray winter afternoon and at the left short end of the table there is an empty place on the floor; in SHOT 3 it is evening and in this place stands the fifth, dark brown chair. PLACE B (SHOT 2), "
          + VILLAGE["desc"] + " No other people, no other animals."),
    palette=("PLACE A: walls #B98F5E, beams #5A3D28, floor #7B5636, table #8A5A35, stove #2A2A2C, stove glow #FF9A4A, green cabinet #6E7F5C, day window #C9D6E2, night window #1E2E4C, lamp light #FFC98A; PLACE B: overcast sky #A9B7C4, snow #C9D6E2 with blue shadows #8FA8BF, houses #4A3B32 and #A98458, shop front #6E8070; the fifth chair dark brown #4E3A2C, fox orange #D9712B, fox cream #F3E3CB"),
)
OVEN = dict(
    desc=("the small dark kitchen corner of the SAME old cottage room on a winter EVENING: warm ochre plaster wall #B98F5E, a few gray wall tiles, the green kitchen cabinet #6E7F5C, wide plank floor #7B5636, and one old black cast-iron kitchen oven #2A2A2C, low on the floor, with one wide rectangular glass window with rounded corners in its oven door, through which an orange glow falls into the dark room; "
          "a wooden spoon and a flour-dusted mixing bowl on the cabinet. No lamp is switched on, no other people, no other animals."),
    palette=("wall #B98F5E, tiles #8A8780, cabinet #6E7F5C, floor #7B5636, oven #2A2A2C, oven glow #FF9A4A, cake golden #D9A95C, cake tin #3A3A3E, mixing bowl cream #E9DFCF, fox orange #D9712B, fox cream #F3E3CB, dark brown shadows #2B1D15"),
)

# ---------------------------------------------------------------- клипове
GATE_DAY = dict(  # клип 30: портата сутринта на рождения ден
    desc=("the SAME small snowy farmyard of the SAME old cottage on a cold gray winter MORNING, at the front fence by the village path: a low old wooden fence #5C4634 with snow on its rails and ONE low wooden gate of rough brown boards between two thick square wooden posts with snow on top; on one side the snowy yard and, some twenty steps away, the low stone-and-timber cottage with ochre walls #B98F5E, dark timber beams, a snowy roof #4A3B32 and the closed plank front door #6E4428 under a small gabled wooden porch roof; "
          "on the other side the narrow snowy path and the dark pine forest #33413F close behind it. No other people, no other animals, no vehicles, no street lamps, no signs."),
    palette=("overcast sky #C4CED8, snow #DCE4EA with soft blue shadows #A9BCCB, forest #33413F, fence, gate and posts #5C4634, cottage walls #B98F5E, roof #4A3B32, door #6E4428, fox orange #D9712B, fox cream #F3E3CB"),
)
HILL_VIEW = dict(  # клип 31: прозорецът отвън и гледката от него
    desc=("the small front window of the SAME old cottage late on a winter afternoon, seen from both sides. OUTSIDE (SHOT 1): ochre plaster wall #B98F5E in blue shadow, one small old window with a dark wooden frame #3E2D22, snow on its ledge, frost in the corners of the glass, one thin cream curtain inside, behind it the dim warm room. THROUGH THE WINDOW FROM INSIDE (SHOT 2): the low snowy garden fence #5C4634, behind it a wide, gently rising white slope without any house or road, above it the dark edge of the pine forest #14202E under a gray-blue sky. "
          "No other people, no other animals, no vehicles, no lights outside."),
    palette=("dusk sky #7F93AB, snow in blue dusk #8FA8BF, forest #14202E, fence #5C4634, window frame #3E2D22, wall #B98F5E, curtain #E4DAC6, lamp light #FFC98A, fox orange #D9712B, fox cream #F3E3CB"),
)
BIRTHDAY = dict(  # клип 32: празничната маса и отворената врата
    desc=("two places of the SAME old cottage on the evening of the birthday. PLACE A, inside (SHOT 1): the single main room with warm ochre plaster walls #B98F5E, dark timber beams #5A3D28, wide plank floor #7B5636, one small deep window with dark blue night, one small warm lamp above the long wooden table #8A5A35 with light brown wooden chairs and ONE dark brown chair #4E3A2C at its left short end. PLACE B, outside (SHOT 2): the front of the same house with ochre plaster, dark timber beams, the plank front door #6E4428 wide open, one flat stone step, the dark snowy yard with falling snow. "
          "No other people, no animals, the car itself is never visible."),
    palette=("walls #B98F5E, beams #5A3D28, floor #7B5636, table #8A5A35, light chairs #A9794A, dark fifth chair #4E3A2C, plates cream #E9DFCF, cake golden #D9A95C, candle white with flame #FFB866, lamp light #FFC98A, headlights cold white #E6EEF5, night #16233F, snow in blue shadow #6F8DB3, door #6E4428"),
)
BAD_ROAD = dict(  # клип 33: стаята на дядо и сухата улица зад дъщерята; в думите за дядо няма телефон
    desc=("two separate places on the same winter evening, far away from each other. PLACE A (SHOT 1 and SHOT 3), the main room of the SAME old cottage in the mountains: warm ochre plaster walls #B98F5E, dark timber beams #5A3D28, the laid long wooden table #8A5A35 with empty wooden chairs. PLACE B (SHOT 2), a modern tidy family apartment in the big city: plain pale gray wall #B9BDBE, one very big clear window with a wide pale windowsill #D8D5CF; "
          "behind the glass an empty city street at night, completely DRY dark asphalt #3A3F45 under pale street lamps, bare trees, dark house fronts; no snow anywhere, no snowflakes, no puddles, no cars, no people. No other people, no animals."),
    palette=("PLACE A: walls #B98F5E, beams #5A3D28, table #8A5A35, plates cream #E9DFCF, cake golden #D9A95C, candle flame #FFB866, lamp light #FFC98A; PLACE B: wall #B9BDBE, windowsill #D8D5CF, asphalt #3A3F45, street lamps #E8D9B5, night sky #18222F, smartphone #1E1E24, present gray-blue #7F9BB0 with cream ribbon #E4DAC6"),
)
MACHINE = dict(  # клип 34: пред вратата и през масата; без телефон в думите
    desc=("the single main room of the SAME old cottage late on the same winter evening, two camera positions in one room. In SHOT 1 the dark-brown plank door #6E4428 with iron hinges and a strip of warm ochre plaster wall #B98F5E; in SHOT 2 the laid long wooden table #8A5A35 with empty wooden chairs in the foreground, wide plank floor #7B5636, and far behind it a plain dark ochre wall with one timber beam #5A3D28. No other people, no animals."),
    palette=("walls #B98F5E, beams #5A3D28, floor #7B5636, door #6E4428, table #8A5A35, plates cream #E9DFCF, cake golden #D9A95C, candle flame #FFB866, weak lamp light #FFC98A, dark brown shadows #2B1D15"),
)

CLIPS = [
    dict(  # -------------------------------------------------------- 1
        cast=["GRANDPA_G1", "PEANUT_CHILD"], voices=["GRANDPA_G1", "PEANUT_CHILD"], loc=YARD,
        time="deep blue snowy NIGHT, heavy falling snow, the only warm light is the lantern and one window; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — GRANDPA_G1 only. PEANUT_CHILD is hidden behind the end of the woodpile nearest the front door "
                  "from the first second and becomes visible only in SHOT 2, first as two red slippers. Nobody else enters or leaves; no "
                  "unannounced extra and no duplicate character."),
        state=("THE HOOK. It looks like an old man searching for a lost child in a snowstorm, and a moment later turns out to be a game of "
               "hide-and-seek twenty years ago. The very same call returns near the end of the film when it is no longer a game. State "
               "carried in: this is the opening clip; nothing happened before."),
        props=("GRANDPA_G1 holds a lit old brass lantern #B08D57 by its handle in his right mitten hand; his left mitten hand is free. " +
               SLIPPERS_ON + " An upside-down zinc bucket #8D979E stands in the snow in front of the woodpile."),
        light=("the lantern #FFC46B in GRANDPA_G1's right hand is the warm key light on his face and cap, cool moonless blue ambient fill, "
               "faint warm window glow from the cottage side, low exposure, high contrast, cool white balance."),
        staging=("Wide shot at standing eye level from the cottage side, looking across the snowy yard toward the dark forest. GRANDPA_G1 stands full-figure in the middle of the yard, seen from cap to feet, walking pose toward the camera, lantern raised beside his head in his right "
                 "mitten hand, his white body clearly outlined against the dark forest; heavy snow between him and the camera. ON SCREEN: "
                 "GRANDPA_G1 full-figure at screen-center, the end of the long stacked woodpile with snow on top, touched by the lantern light, at the lower-left edge of the screen."),
        shots=[
            "SHOT 1 (0.0-4.4s) — WIDE, slow push-in: GRANDPA_G1 takes slow heavy steps through the snow straight toward the camera, "
            "swings the lantern from side to side and calls out into the dark; it looks frightening. Visible: GRANDPA_G1.",
            "SHOT 2 (4.4-7.0s) — LOW CLOSE-UP at snow level on the end of the woodpile nearest the front door: two small red slippers "
            "stick out from behind the logs; the slippers wiggle and a short muffled child's giggle without words is heard at 5.4-6.2s. "
            "Visible: the red slippers and the lower legs of PEANUT_CHILD; his face stays hidden.",
            "SHOT 3 (7.0-10.0s) — MEDIUM on GRANDPA_G1 standing in front of the woodpile, lantern light on his face: he has clearly "
            "noticed the slippers, slowly turns his giant head the wrong way on purpose and hides a smile. Visible: GRANDPA_G1.",
        ],
        lines=[("1.2-3.4", "GRANDPA_G1", "calling loudly into the storm, sounds worried", "Peanut! Where are you?"),
               ("7.8-9.3", "GRANDPA_G1", "playful, pretending to be puzzled", "Hmm. Not here.")],
        final=("Medium: GRANDPA_G1 in front of the woodpile, lantern in his right mitten hand, head turned away from the hiding place, a "
               "tiny smile." + END_HOLD),
        next_open=("a low view from the hiding place behind the woodpile: PEANUT_CHILD crouching in the foreground with his back to the "
                   "camera, GRANDPA_G1 in the yard beyond the logs bending over the upside-down bucket."),
        frame=("16:9 cinematic still, a frozen instant before any motion: a wide mountain farmyard on a deep blue snowy night, a real snowstorm, "
               "thick falling snow with big soft flakes in front of the camera, dark pine forest #14202E behind. At the center, some distance away, "
               "full figure from cap to feet, alone in the big dark yard: " + GRANDPA_S + ", walking toward the camera "
               "through deep snow, raising a glowing brass lantern #FFC46B beside his head in his right hand; the lantern lights his old face, his "
               "eyebrows are lifted, he looks worried and searching. His white body stands out against the dark forest. The end of a long, waist-high, neatly stacked woodpile of many split logs #7A5236 with snow on top at the lower-left edge. Nobody else. Night only, no sunset, no text, no watermarks. "
               + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 2
        cast=["GRANDPA_G1", "PEANUT_CHILD", "GRANDMA_G4"], voices=["GRANDPA_G1", "GRANDMA_G4"], loc=YARD,
        time="the same deep blue snowy NIGHT, the snowfall has almost stopped, only a few light flakes, warm lantern and doorway light; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — PEANUT_CHILD and GRANDPA_G1. GRANDMA_G4 is inside the cottage and becomes visible only in SHOT 3, "
                  "when she already stands in the open front doorway. Nobody else enters or leaves; no unannounced extra and no duplicate "
                  "character."),
        state=("Seconds later in the same game. State carried in: GRANDPA_G1 called for Peanut in the storm, saw the red slippers behind "
               "the woodpile and pretended not to see them."),
        props=("The lit brass lantern #B08D57 now stands on top of the woodpile. The upside-down zinc bucket #8D979E stands in the snow in "
               "front of the woodpile; GRANDPA_G1 rests his left mitten hand on it. " + SLIPPERS_ON),
        light=("the lantern #FFC46B on top of the woodpile is the warm key light on both faces, cool blue ambient fill, in SHOT 3 a broad "
               "warm glow from the open doorway, low exposure, medium-high contrast, cool white balance."),
        staging=("Low shot from behind the end of the woodpile, camera at the child's shoulder height, looking out into the yard. "
                 "PEANUT_CHILD hides in the foreground behind the end of the logs, seen from behind in a slight three-quarter view, both mitten hands on the logs, peeking past them. Beyond the woodpile GRANDPA_G1 bends over the zinc bucket in the snow, facing the camera. ON SCREEN: "
                 "PEANUT_CHILD large at screen-left from behind, GRANDPA_G1 at screen-right in the yard, the lantern on the logs between them "
                 "at the top. CAMERA AXIS LOCK: in SHOTS 1 and 2 PEANUT_CHILD stays on the left of the screen and GRANDPA_G1 on the right; "
                 "the woodpile stays between them."),
        shots=[
            "SHOT 1 (0.0-3.4s) — LOW OVER-THE-SHOULDER, static: GRANDPA_G1 lifts the bucket a little with his left mitten hand, peeks under "
            "it very seriously and puts it back down; PEANUT_CHILD's shoulders shake with silent laughter. Visible: PEANUT_CHILD from "
            "behind, GRANDPA_G1.",
            "SHOT 2 (3.4-6.4s) — MEDIUM TWO-SHOT from the side, at the height of the logs: PEANUT_CHILD jumps up to standing behind the "
            "woodpile with both arms raised; GRANDPA_G1 leans over the logs and lays his right mitten hand softly on the top of the child's "
            "head and keeps it there. Visible: PEANUT_CHILD, GRANDPA_G1.",
            "SHOT 3 (6.4-10.0s) — MEDIUM from the yard toward the cottage: the front door stands wide open, GRANDMA_G4, the smooth pure-white figure from her saved picture with a bare white body, stands on the doorstep in "
            "warm light with both mitten hands on her hips, looks at the red slippers in the snow and slowly tilts her head. GRANDPA_G1 and "
            "PEANUT_CHILD, who has just hopped out from behind the end of the woodpile, stand side by side in front of it, seen from behind, caught. ON SCREEN: GRANDMA_G4 at screen-right in the "
            "doorway, GRANDPA_G1 and PEANUT_CHILD at screen-left. Visible: GRANDMA_G4, GRANDPA_G1, PEANUT_CHILD.",
        ],
        lines=[("0.8-2.4", "GRANDPA_G1", "very serious, playing along", "Is he under the bucket?"),
               ("4.3-5.8", "GRANDPA_G1", "delighted, tender", "Found you, Peanut!"),
               ("6.9-9.2", "GRANDMA_G4", "mock-strict, loving", "In slippers? In the snow?")],
        final=("Medium from the yard: GRANDMA_G4 in the glowing doorway on the right of the screen, hands on hips, head tilted; GRANDPA_G1 and "
               "PEANUT_CHILD on the left with their backs to the camera, looking at her." + END_HOLD),
        next_open=("inside by the fire: a frontal medium shot of GRANDPA_G1 and PEANUT_CHILD sitting side by side on a low bench, the stove fire glowing behind them, the child's feet bare and dangling."),
        frame=("16:9 cinematic still, a frozen instant before any motion, low angle from behind a stacked woodpile #7A5236 in a snowy "
               "farmyard on a deep blue night. Left foreground, seen from behind, crouching and peeking over the logs: " + CHILD_S +
               ", wearing small red knitted slippers #C0392B, completely smooth back. Right, beyond the logs: " + GRANDPA_S + ", bending "
               "over an upside-down zinc bucket, one hand on its rim, facing the camera. A glowing brass lantern stands on the logs. Night "
               "only, no text, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 3
        cast=["GRANDPA_G1", "PEANUT_CHILD", "GRANDMA_G4"], voices=["PEANUT_CHILD", "GRANDPA_G1", "GRANDMA_G4"], loc=ROOM_THEN,
        time="the same NIGHT, indoors, warm orange firelight from the stove, dark blue snowy night outside the window.",
        presence=("in the starting still — GRANDPA_G1 and PEANUT_CHILD. GRANDMA_G4 stands at the kitchen side of the same room, just outside the left edge of the frame, and becomes visible in SHOT 2. Nobody else enters or leaves; no unannounced extra and no duplicate character."),
        state=("Ten minutes later, inside by the fire. The child makes the promise the whole film is about: he will come every day. State "
               "carried in: GRANDMA_G4 caught them outside, PEANUT_CHILD in his slippers in the snow."),
        props=("PEANUT_CHILD is barefoot now and wears nothing at all. GRANDMA_G4 holds the two wet red knitted slippers #C0392B, one in each mitten hand. The slippers have a short ribbed cuff. A low wooden bench #6B4A2E stands in the room in front of the stove. The straw mat under the window next "
               "to the front door is empty until SHOT 3."),
        light=("warm flickering fire glow #FF9A4A from the stove behind them, a soft warm amber key light on their faces from the front, warm bounce from the ochre walls, a touch of cold blue from the window, medium exposure, soft contrast, warm white balance."),
        staging=("Frontal medium two-shot at seated eye level. GRANDPA_G1 and PEANUT_CHILD sit side by side on the low bench facing the camera, their bodies close but clearly separate, a small gap of light between them; GRANDPA_G1's hands "
                 "rest on his knees, PEANUT_CHILD's bare feet dangle above the floor and his head is turned up toward his grandfather. The iron stove with its fire glows behind them, visible in the gap between the two; the table with the chairs and a dark window are soft-focus behind them on the right. ON SCREEN and CAMERA AXIS LOCK: GRANDPA_G1 always on the left of the "
                 "screen, PEANUT_CHILD always on the right; nobody changes seats."),
        shots=[
            "SHOT 1 (0.0-5.2s) — MEDIUM TWO-SHOT, very slow push-in: PEANUT_CHILD looks up and promises; GRANDPA_G1 slowly turns his giant head "
            "to him and asks; PEANUT_CHILD nods with his whole head. Visible: GRANDPA_G1, PEANUT_CHILD.",
            "SHOT 2 (5.2-7.2s) — MEDIUM CLOSE on GRANDMA_G4, the smooth pure-white figure from her saved picture with a bare white body, standing at the kitchen side of the room, a red slipper in each mitten hand: she has heard "
            "everything, looks down at the little slippers, is quietly moved, then turns and walks with them toward the front door. Visible: GRANDMA_G4.",
            "SHOT 3 (7.2-10.0s) — LOW MEDIUM at floor level by the front door: GRANDMA_G4, who has just crossed the room, kneels at the straw mat under the window and sets the "
            "two red slippers down side by side with both mitten hands, then rests one hand on them; her whole face is visible. Visible: "
            "GRANDMA_G4, the slippers.",
        ],
        lines=[("0.6-2.4", "PEANUT_CHILD", "sincere, happy", "I'll come every day, Grandpa."),
               ("2.8-3.6", "GRANDPA_G1", "soft, touched", "Every day?"),
               ("4.0-4.9", "PEANUT_CHILD", "completely certain", "Every day."),
               ("7.7-9.4", "GRANDMA_G4", "tender, quiet", "Then these stay right here.")],
        final=("Low medium by the door: GRANDMA_G4 kneeling at the straw mat, one mitten hand resting on the two red slippers standing neatly "
               "side by side." + END_HOLD),
        next_open=("an extreme close-up of the same two red slippers on the same straw mat by the door, filling the frame, still in warm "
                   "golden light, nobody in view."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside an old cottage at night, an iron stove with a warm fire #FF9A4A glowing behind them, ochre plaster walls #B98F5E with dark timber beams, a table with chairs and a dark window soft-focus behind. Side by side on a low wooden bench, close but "
               "clearly separate. Left: " + GRANDPA_S + ", hands on his knees. Right: " + CHILD_S + ", barefoot, wearing nothing, feet "
               "dangling, looking up at him happily. Nobody else. No text, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 4
        cast=["GRANDPA_G1"], voices=["GRANDPA_G1"], loc=ROOM_NOW,
        time=("indoors; the first two seconds glow in the old warm golden light, then the light turns into a cold blue winter MORNING and stays "
              "that way until the end."),
        keep=("The light changes exactly ONCE because twenty years pass: from warm gold #FFB765 to cold blue morning #A9C3DD between 2.0s and "
              "3.6s; after 3.6s it stays completely constant. Objects never move during the change."),
        presence=("in the starting still — nobody, only the slippers. GRANDPA_G1 enters the frame in SHOT 2. Nobody else enters or leaves; "
                  "GRANDMA_G4 and PEANUT_CHILD are not in this clip; no unannounced extra and no duplicate character."),
        state=("Twenty years pass in one shot; the present-day story begins on a winter morning. GRANDMA_G4 is gone, the child has grown up and "
               "moved to the city, but the slippers still wait by the door. State carried in: twenty years ago GRANDMA_G4 put them there "
               "because the child promised to come every day."),
        props=("The two small red knitted slippers #C0392B stand side by side on the straw mat; after the light change the wool looks a "
               "little faded and carries a thin layer of dust. Grandma's armchair beside the stove is empty except for the folded gray-blue "
               "blanket #5D7A99. GRANDPA_G1's hands are empty."),
        light=("warm golden light for the first two seconds, then cold soft window light #A9C3DD from above the mat as key light, a weak "
               "distant stove glow, low-medium exposure, soft contrast."),
        staging=("Extreme close-up at floor level, camera directly in front of the straw mat: the two red slippers stand side by side, toes "
                 "toward the camera, the lower edge of the front door beside them. Nobody is visible. ON SCREEN: the slippers at "
                 "screen-center, the edge of the front door at screen-left. When GRANDPA_G1 arrives he is on the right of the screen, the "
                 "slippers on the left."),
        shots=[
            "SHOT 1 (0.0-4.0s) — EXTREME CLOSE-UP, locked camera: the slippers do not move at all while the golden light slowly turns into "
            "cold blue morning light and fine dust settles on the wool. Visible: only the slippers.",
            "SHOT 2 (4.0-7.4s) — LOW MEDIUM CLOSE from the side of the mat: GRANDPA_G1, more stooped and slower than before, lowers himself "
            "carefully onto one knee beside the mat, brushes the dust off one slipper with the tip of his right mitten hand and greets "
            "them. Visible: GRANDPA_G1, the slippers.",
            "SHOT 3 (7.4-10.0s) — SLOW PULL-BACK to a WIDE of the silent room: GRANDPA_G1 kneels small by the door; Grandma's empty armchair "
            "with the folded blanket stands large in the foreground. ON SCREEN: the armchair in the right foreground, GRANDPA_G1 in the "
            "left background. Visible: GRANDPA_G1.",
        ],
        lines=[("5.6-7.0", "GRANDPA_G1", "gentle, as if to two old friends", "Good morning, you two.")],
        final=("Wide: Grandma's empty armchair with the folded blanket large on the right of the screen, GRANDPA_G1 kneeling small by the door "
               "on the left beside the red slippers, cold blue light." + END_HOLD),
        next_open=("GRANDPA_G1 in profile, standing perfectly straight at the black wall telephone like a pupil in an exam, the receiver already "
                   "at his ear."),
        frame=("16:9 cinematic still, a frozen instant before any motion, extreme close-up at floor level inside an old cottage: two small red "
               "hand-knitted wool slippers #C0392B standing neatly side by side, toes toward the camera, on a round woven straw mat #B89B6A "
               "on a wide plank floor #7B5636, the lower edge of a wooden door #6E4428 at the left. Warm golden light #FFB765, soft "
               "shadows, shallow depth of field, tender mood. Nobody in the frame, no feet, no people. No text, no watermarks. The "
               "character on the attached reference picture does not appear in this frame; in the rest of the scene " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 5
        cast=["GRANDPA_G1", "HERO_V1"], voices=["GRANDPA_G1", "HERO_V1"], loc=CALL,
        time=("PLACE A is a cold blue winter MORNING indoors; PLACE B is a gray office DAY indoors; no sunset, no golden hour."),
        presence=("in the starting still — GRANDPA_G1 only. HERO_V1 is in another city and is visible only in SHOT 2 in PLACE B; the two are "
                  "never in the same room or frame. Nobody else enters or leaves; no unannounced extra and no duplicate character."),
        state=("The same morning. The viewer learns that the grown-up HERO_V1 is Peanut and that he is not in a meeting at all: he stands alone "
               "at a coffee machine. State carried in: twenty years have passed, GRANDPA_G1 lives alone and still dusts the child's "
               "slippers."),
        props=("PLACE A: there is exactly ONE black receiver, the one GRANDPA_G1 holds at the side of his head with his right mitten hand; the cradle on "
               "top of the rotary wall telephone is EMPTY for the whole clip; the coiled cord runs from the receiver to the telephone on the wall; his left arm hangs straight at his side. PLACE B: HERO_V1 holds a dark smartphone #1E1E24 at "
               "his ear with his right mitten hand and a beige paper cup #E9DFCF in his left mitten hand under the coffee machine."),
        light=("PLACE A: cold soft window light #A9C3DD from the right, no fire glow, low-medium exposure. PLACE B: even gray daylight #DCE4EA from "
               "the tall window, neutral white balance, medium exposure."),
        staging=("PLACE A, medium profile shot at eye level: GRANDPA_G1 stands very straight in front of the black wall telephone beside the "
                 "front door, facing the telephone, the receiver at his ear. ON SCREEN: the blank calendar and the telephone on the wall at screen-left, GRANDPA_G1 at screen-center facing left, the closed front door behind him, and at the far right in the background the frosted window with the straw mat and the two small red slippers under it; the slippers never move. CAMERA AXIS LOCK: in PLACE A GRANDPA_G1 always "
                 "faces the left of the screen; in PLACE B HERO_V1 always faces the right of the screen, so the two seem to look at each "
                 "other."),
        shots=[
            "SHOT 1 (0.0-3.2s) — PLACE A, MEDIUM PROFILE, slow push-in: GRANDPA_G1 listens, his eyes light up, he stands even straighter and "
            "speaks. Visible: GRANDPA_G1.",
            "SHOT 2 (3.2-6.2s) — PLACE B, MEDIUM: HERO_V1 stands completely alone at the coffee machine, watches the coffee run into his cup, "
            "and answers without looking up. Visible: HERO_V1.",
            "SHOT 3 (6.2-10.0s) — PLACE A, CLOSE-UP on GRANDPA_G1 from the same side: he nods quickly and understandingly, says his line, then "
            "keeps the receiver at his ear for one silent second although the call has ended, and slowly lowers it. Visible: GRANDPA_G1.",
        ],
        lines=[("1.0-2.6", "GRANDPA_G1", "hopeful, bright", "Is that you, Peanut?"),
               ("3.6-5.4", "HERO_V1", "hushed, distracted, a little guilty", "Grandpa, I'm in a meeting."),
               ("6.5-8.6", "GRANDPA_G1", "understanding at once, hiding disappointment", "Of course, Peanut. Eat something.")],
        final=("Close-up in PLACE A: GRANDPA_G1 facing the left of the screen, the black receiver lowered to his chest in his right mitten "
               "hand, looking at it." + END_HOLD),
        next_open=("a straight top-down view of the long wooden table set with five plates, GRANDPA_G1's mitten hands placing the last spoon "
                   "beside the fifth plate."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (same "
               "ochre plaster walls #B98F5E with dark timber beams #5A3D28, same plank floor #7B5636), now on a quiet cold blue winter morning "
               "#A9C3DD, no fire glow. Medium side view of the front wall, from left to right: a blank paper calendar and an old black rotary wall "
               "telephone #1E1E24 with an EMPTY cradle hanging on the wall; GRANDPA_G1 in the center; behind him the closed wooden front door #6E4428; at the far right "
               "a frosted window and under it, on the floor, the round woven straw mat with the same two small red knitted slippers as on the "
               "attached picture, small in the background. " + GRANDPA_S + ", stands very straight like a pupil in an exam, in profile facing left "
               "toward the telephone, holding the ONE black receiver against the side of his head just below the temple hair, his mouth fully "
               "visible, the coiled cord running to the telephone, the other arm straight at his side, hopeful. He is alone, no child, nobody else. "
               "No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 6
        cast=["GRANDPA_G1"], voices=["DAUGHTER_G3", "GRANDPA_G1"], loc=ROOM_EVE,
        time="indoors on a dark blue winter EVENING, one small warm lamp above the table; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — GRANDPA_G1 only, and he stays the only visible character for the whole clip. DAUGHTER_G3 is far away in the city: "
                  "she is ONLY A SMALL VOICE from the telephone receiver and is NEVER visible, not even partly, not as a reflection or a picture. "
                  "Nobody sits on the other chairs; no unannounced extra and no duplicate character."),
        state=("The evening of the same day. GRANDPA_G1 has set the table for five because his daughter's family was coming to dinner. State "
               "carried in: in the morning his grandson had no time for him."),
        props=("a faded blue linen tablecloth #5F7896 covers the table; on it exactly FIVE identical plain cream plates #E9DFCF, each with one spoon: "
               "GRANDPA_G1's own plate directly in front of him, two plates on the left side, two plates on the right side. There are exactly five plates "
               "in every moment of the clip, never more and never fewer. The black receiver #1E1E24 of the wall telephone LIES ON THE TABLECLOTH beside his own plate, "
               "its long coiled cord runs over the far edge of the table; the body of the wall telephone hangs on the wall left of the door with an empty hook; nobody holds the receiver."),
        light=("the small warm lamp #FFC98A above the table is the key light on the plates and on GRANDPA_G1, the rest of the room falls into soft dark "
               "brown shadow with a little blue from the window, low exposure, gentle contrast."),
        staging=("Shot from a little above the front edge of the long table, looking along the blue tablecloth at GRANDPA_G1 behind it, two empty wooden chairs on each side. He stands behind the far side of "
                 "the table, seen from cap to waist, facing the camera, his whole old face visible under the cap. ON SCREEN: GRANDPA_G1 at the "
                 "top center, his own plate below him in the center, two plates at screen-left, two plates at screen-right, the black receiver on the cloth "
                 "just right of his own plate. The camera always stays on the same side of the table."),
        shots=[
            "SHOT 1 (0.0-5.6s) — SLIGHTLY HIGH ANGLE, very slow push-in: GRANDPA_G1 proudly lays the last spoon beside a plate; the small voice speaks from the "
            "receiver on the table; his hand stops on the spoon; he bends a little toward the receiver, nods bravely and answers with a small smile. "
            "Visible: GRANDPA_G1, the five plates.",
            "SHOT 2 (5.6-10.0s) — STRAIGHT TOP-DOWN CLOSE on the tablecloth, locked camera: three plates already stand stacked at screen-left; two white mitten "
            "hands slowly lift the fourth plate and set it on top of the stack; one single plate is left alone in the middle of the big empty blue cloth; the hands "
            "smooth the cloth beside it and lie still. Visible: the two white mitten hands and forearms of GRANDPA_G1, the stack of plates, the one single plate.",
        ],
        lines=[("1.0-2.8", "DAUGHTER_G3", "small voice from the receiver on the table, hurried, apologetic", "Next week, Dad. Promise."),
               ("3.4-5.2", "GRANDPA_G1", "cheerful at once, hiding the disappointment", "Next week is even better.")],
        final=("Top-down: the stack of four plates at screen-left, one single plate alone in the center of the empty blue tablecloth, two white mitten hands resting "
               "still beside it." + END_HOLD),
        next_open=("the snowy yard at night, looking at the open, brightly lit front door: GRANDPA_G1 in the doorway with the gathered blue tablecloth in his "
                   "hands, and a wild fox sitting in the snow in front of the stone step."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (ochre plaster walls "
               "#B98F5E, dark timber beams #5A3D28), on a dark blue winter evening, lit by one small warm lamp #FFC98A above the table. View from a little above the front edge of a long wooden table covered with a faded blue linen tablecloth #5F7896. On the cloth exactly FIVE identical empty plain cream "
               "plates #E9DFCF, each with one spoon: two at the left, two at the right, one at the far side in the center; two empty wooden chairs on each side. On the cloth beside the center plate lies only a single black old telephone receiver #1E1E24 (just the handset, no base, no dial) with a coiled cord running over the far edge of the table; on the wall left of the wooden door hang the same small black rotary wall telephone as on the room picture, with an empty hook, and a completely blank white paper. Behind the far side of the table, at the top "
               "center, stands " + GRANDPA_S + ", seen from cap to waist, facing the camera, his whole face visible under the cap, laying the last spoon in place with one white "
               "mitten hand, hopeful and proud. He is alone, nobody else, no pictures of people. No food, no text, no letters, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 7
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=YARD_NOW,
        time="deep blue snowy NIGHT outdoors, light snowfall, the only warm light comes from the open door and one window; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — GRANDPA_G1 in the open doorway and exactly ONE FOX sitting in the snow in front of the stone step. Nobody else enters or leaves; "
                  "no second fox, no other animal, no unannounced extra and no duplicate character."),
        state=("The turning point: the guest who really comes. A few minutes after the call GRANDPA_G1 opens the door to shake out the tablecloth, and somebody is sitting "
               "there. State carried in: his family has cancelled dinner again and four plates are stacked away."),
        props=("GRANDPA_G1 holds the faded blue linen tablecloth #5F7896, loosely gathered, in both mitten hands in front of his belly; he keeps it for the whole clip. The dark plank front door stands wide open to the right and stays open. The FOX carries nothing."),
        light=("strong warm light #FFC46B from the room behind GRANDPA_G1 falls through the doorway onto the stone step and the snow around the fox, a soft warm bounce from the snow lights "
               "his face so that it is clearly readable, cool blue night ambient around, low exposure, high contrast."),
        staging=("Wide shot from the yard at the fox's height, looking straight at the open front door. ON SCREEN: GRANDPA_G1 full-figure in the doorway right of the center, turned three-quarters to the camera, his white body outlined against the warm light behind him, the open plank door at screen-right; the FOX sits in the snow in front of the step at screen-left of him in side view, its muzzle raised toward him, the bushy tail on the snow behind it; the glowing window behind the fox at screen-left, the woodpile at the far left edge. The camera always stays on the yard side."),
        shots=[
            "SHOT 1 (0.0-3.8s) — WIDE, locked camera: GRANDPA_G1 has just come out to shake the tablecloth and stops in the middle of the movement; the fox sits "
            "completely still and looks up at him; the two look at each other in silence while light snow falls. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (3.8-7.0s) — the SAME VIEW, slow push-in to a medium shot: GRANDPA_G1 looks over the fox at the empty yard, left and right, as if somebody else might "
            "still come, looks down at the fox again, gives a tiny nod and speaks to it like to a guest. Visible: GRANDPA_G1, FOX.",
            "SHOT 3 (7.0-10.0s) — the SAME VIEW, camera stops: GRANDPA_G1 takes one careful step to the side and leaves the doorway free; the fox stands up on its four legs, steps onto the stone step and calmly walks past him into the warm light. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("4.8-6.8", "GRANDPA_G1", "dry, gently strict, as if to a guest he has been waiting for", "You're late. Sit down.")],
        final=("From the yard: GRANDPA_G1 stands beside the free doorway with the gathered tablecloth, looking after the fox; the fox is just inside the door in the warm "
               "light, its bushy tail toward the camera." + END_HOLD),
        next_open=("table height inside the warm room: the fox already sitting on a wooden chair at screen-right with one paw on the table, GRANDPA_G1 sitting across from it at screen-left."),
        frame=("16:9 cinematic still, a frozen instant before any motion: a deep blue snowy winter night in front of the SAME old cottage as on the attached house picture: ochre plaster "
               "wall #B98F5E with single stones set in it and dark timber beams, the same dark-brown front door of rough vertical planks with two iron strap hinges and an iron handle standing "
               "wide open to the right, the same low flat stone step, the glowing window at the left, a snowy woodpile at the far left, light snowfall. View from the yard at the height of a fox, "
               "straight at the open doorway; strong warm light #FFC46B falls out of it onto the stone step and the snow. In the doorway stands, full figure from cap to feet, facing the camera, " + GRANDPA_S +
               ", holding a loosely gathered faded blue linen tablecloth #5F7896 in both mitten hands, stopped in the middle of a movement, surprised, looking down at the fox; his face is softly lit "
               "and clearly readable. In the snow right in front of the stone step, lower left, sits ONE real wild fox exactly as on the attached fox picture: orange fur #D9712B, cream chest, dark "
               "lower legs, bushy tail with a cream tip around its paws, small notch in the left ear, seen in side view from its right side, its natural pointed muzzle raised toward him. The fox "
               "reaches about to his waist. Only one grandfather, only one fox, no grandmother, no child, no lantern, nobody else. No text, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 8
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_EVE, set_lock=True,
        time="indoors on a dark blue winter EVENING, one small warm lamp above the table and the stove glow; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — GRANDPA_G1 on his chair and exactly ONE FOX already sitting on the chair across from him. Nobody else enters or leaves; no second fox, no unannounced "
                  "extra and no duplicate character. Grandma's rocking chair in the background stays empty."),
        state=("A minute later. The table that was set for five has a guest after all, and the guest has chosen the son-in-law's chair. State carried in: GRANDPA_G1 let "
               "the fox in with the words that will return at the end of the film."),
        props=("the tablecloth is gone, the long table is bare wood #8A5A35; in front of GRANDPA_G1 stands one cream plate #E9DFCF with one brown sausage #7A3E22 and "
               "mashed potatoes, in front of the chair at screen-right one identical plate with the same food; three empty plates stand stacked in the out-of-focus foreground at the lower-left edge. "
               "GRANDPA_G1 holds a fork in his right mitten hand. No knives."),
        light=("the small warm lamp #FFC98A above the table is the key light on both of them, a weak orange stove glow in the background, dark brown soft shadows, low-medium "
               "exposure, cozy and calm."),
        staging=("Medium shot at table height, looking across the corner of the table toward the stove wall. ON SCREEN: GRANDPA_G1 sits at screen-left behind the table, turned three-quarters to the camera, seen "
                 "from cap to belly; at screen-right the FOX sits on the wooden chair like a dog on a bench, one dark front paw resting on the edge of the table; Grandma's empty rocking chair with the blue-gray blanket and the frosted window stand between them in the background, the black stove behind the fox, the wall telephone at the far left. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left, the "
                 "FOX always at screen-right; no reverse angle."),
        shots=[
            "SHOT 1 (0.0-4.2s) — MEDIUM, locked camera: the fox has taken a seat on the chair all by itself, shifts a little until it sits comfortably, and sniffs toward the plate; GRANDPA_G1 watches it with raised eyebrows, points at the chair with his fork and speaks. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (4.2-10.0s) — the SAME VIEW, very slow push-in: the fox looks straight at him and does not move; GRANDPA_G1 gives up with a small shrug, softly pushes the "
            "plate a little closer to it with his left mitten hand and speaks; the fox lowers its head and eats calmly from the plate; he smiles under the mustache. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("1.8-4.0", "GRANDPA_G1", "correcting a guest, politely", "That's my son-in-law's chair."),
               ("5.0-7.4", "GRANDPA_G1", "a short pause after the first word, then secretly pleased", "Fine. He never liked it.")],
        final=("Medium at table height: GRANDPA_G1 smiling at screen-left, the fox sitting on the chair at screen-right and eating from the plate, Grandma's empty rocking chair between them in the background." + END_HOLD),
        next_open=("the snowy yard outside, close to the glowing frosted window: behind the glass GRANDPA_G1 at screen-left tells a story with both hands, the fox at "
                   "screen-right listens."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (ochre plaster walls #B98F5E, dark timber beams "
               "#5A3D28, plank floor #7B5636), on a dark winter evening, lit by one small warm lamp #FFC98A above the table. View at table height across a long bare wooden table #8A5A35 toward a black iron stove "
               "with a weak orange glow and the wooden rocking chair with the gray-blue blanket from the room picture, both in the background in the middle, the rocking chair is empty. At the left, behind the "
               "table, sits " + GRANDPA_S + ", seen from cap to belly, turned three-quarters to the camera, a fork in one white mitten hand, eyebrows raised in friendly surprise, looking at the fox. At the right "
               "ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, small notch in the left ear) stands with its front paws on the seat of a wooden chair, its head just "
               "above the table edge, looking at a plate. Two cream plates with one brown sausage and mashed potatoes, one in front of him and one in front of the fox's chair; three stacked empty plates out of focus in the lower-left foreground. Only one grandfather, only one fox, nobody else. No text, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 9
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=dict(
            desc=("seen from OUTSIDE through one window. " + YARD_NOW["desc"] + " Behind the window lies the warm main room of the cottage: the long wooden table with the small lamp above it, the black "
                  "iron stove and Grandma's empty rocking chair in the background."),
            palette=YARD_NOW["palette"] + ", room walls #B98F5E, table #8A5A35, lamp light #FFC98A, plates cream #E9DFCF, window frame #5A3D28, frost #B9CCE0"),
        time="deep blue snowy NIGHT outdoors, warm lamp light only behind the window; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — GRANDPA_G1 and exactly ONE FOX, both inside the room behind the window. Nobody is outside in the snow. Nobody else enters or leaves; no second fox, no "
                  "unannounced extra, no duplicate character and no reflection of a person in the glass."),
        state=("Later the same evening, in the middle of dinner. GRANDPA_G1 tells the fox about the time when his grandson was little, happy to have someone to tell it to, and only when he stops does he notice how "
               "long the house has been silent. State carried in from the previous clip: both plates are still full, the fox sits on the son-in-law's chair."),
        props=("two cream plates #E9DFCF on the bare wooden table, one in front of each of them; on EACH plate lie browned sausages #7A3420 and a mound of pale yellow mashed potato #EBD9A0, exactly as in the "
               "starting frame, and the food stays there, uneaten and unchanged, for the whole clip. GRANDPA_G1's hands are empty. The window is closed; the glass is frosted at the edges and clear in the middle."),
        light=("the warm lamp #FFC98A inside is the key light on GRANDPA_G1 and the fox and glows through the glass onto the falling snow; cold blue night outside, low exposure, high contrast; both "
               "faces stay clearly readable."),
        staging=("Medium shot from the yard at the height of the window, looking straight through the glass into the room. The dark timber window frame fills the edges of the picture, one vertical window bar stands exactly between the two of them, snow lies on the sill. ON SCREEN: behind the glass GRANDPA_G1 sits at the table at screen-left, seen from cap to belly, turned three-quarters to the camera, both bare white hands raised in the middle of a story; the FOX sits on the chair at screen-right, seen from head to chest, one front paw on the edge of the table, looking at him. The camera stays outside for the whole clip."),
        shots=[
            "SHOT 1 (0.0-5.4s) — MEDIUM through the window, slow push-in toward the glass: from the very first second GRANDPA_G1 is telling the fox a happy memory and EVERY word he says is clearly heard, "
            "warm and close, as if the microphone stood on the table; his mouth moves only while he speaks. On the first sentence he shows with one flat hand above the table how small the child was; on the second he opens both arms "
            "wide, delighted, and gives a tiny silent chuckle. The fox listens with its head tilted. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (5.4-10.0s) — the SAME continuous view, now close to the glass: the chuckle fades, his mouth is closed, both arms stay open for a moment; it is suddenly very quiet in the room. He slowly "
            "lowers both hands onto the table, looks at them and says one quiet sentence to the fox; then he looks up at the fox with a small shy smile, mouth closed. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("0.5-2.1", "GRANDPA_G1", "lively storyteller, warm, full normal voice, close and clear", "Peanut was this small."),
               ("2.5-4.6", "GRANDPA_G1", "delighted, proud, almost laughing, full normal voice, close and clear", "And he ate nine sausages!"),
               ("6.6-9.0", "GRANDPA_G1", "quiet, surprised by his own voice, a little shy, still close and clear", "I haven't talked this much since October.")],
        final=("Close to the frosted glass: GRANDPA_G1 at screen-left with both hands on the table beside his full plate, looking at the fox with a small shy smile, the fox at screen-right looking back at him, snow falling "
               "in front of the window." + END_HOLD),
        next_open=("floor level inside, beside the front door: the two red slippers large in the foreground on the straw mat, the fox lowering its nose to them, GRANDPA_G1 holding the "
                   "door open behind it."),
        frame=("16:9 cinematic still, a frozen instant before any motion: a deep blue snowy winter night, view from OUTSIDE through one closed old cottage window with a dark timber frame #5A3D28, frost at the "
               "edges of the glass, clear glass in the middle, snow on the sill, light snow falling in front of it. Behind the glass the SAME warm room as on the attached room picture, lit by a small lamp #FFC98A: at the left, at the same wooden table with two cream plates of sausages and mashed potato, sits " + GRANDPA_S + ", seen from cap to belly, turned three-quarters to the camera, both bare white hands raised in the middle of telling a story, happy and lively. At the right, on a "
               "wooden chair across from him, sits ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small notch in the left ear), listening with a tilted head. In the background a black stove and an empty wooden rocking chair. Both faces clearly readable, no window bar crosses a face. Nobody outside, only one grandfather, only one fox, nobody else, no reflections of people. No text, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 10
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], set_lock=True, loc=ROOM_EVE,
        time="indoors late on a dark blue winter EVENING, warm lamp light in the room, blue snowy night behind the open door; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — GRANDPA_G1 at the open front door and exactly ONE FOX beside the straw mat. The FOX leaves through the open door in SHOT 2 and does not come back in this clip. "
                  "Nobody else enters or leaves; no second fox, no unannounced extra and no duplicate character."),
        state=("The end of the first evening: the guest takes something with it. The slipper it steals is the last thing GRANDMA_G4 made for the child, and it comes back only at the end of the film. State "
               "carried in: GRANDPA_G1 has talked to the fox all evening and now politely sees it to the door."),
        props=("the two small red knitted slippers #C0392B stand side by side on the round straw mat; there are exactly TWO slippers in the whole clip. The FOX takes ONE of them carefully in its mouth and "
               "carries it out; the other ONE stays, and GRANDPA_G1 picks it up in SHOT 3. The front door is open inward. GRANDPA_G1's right mitten hand lies on the handle of the open door, his left hand is empty."),
        light=("warm lamp light #FFC98A from the room behind the camera on the slippers, the fox and GRANDPA_G1, cold blue night light from the open door behind them, low-medium exposure, high contrast."),
        staging=("Low shot at floor level inside the room, looking toward the front wall. ON SCREEN: the two red slippers on the straw mat large in the foreground at screen-right; right behind them the FOX stands on four "
                 "legs in side view, its nose lowered to the slippers; in the background at screen-left GRANDPA_G1 stands full-figure beside the open front door, facing the camera, dark blue night and snow visible through the doorway at his side; the blank calendar and the wall telephone hang on the wall left of the door; the stove with its small fire and the arm of Grandma's empty rocking chair with the blanket at the right edge. The camera always stays inside the room."),
        shots=[
            "SHOT 1 (0.0-3.4s) — LOW, locked camera at floor level: GRANDPA_G1 holds the door open for his guest; the fox sniffs the slippers, gently takes ONE slipper in its mouth and lifts its head; his "
            "smile disappears. Visible: GRANDPA_G1, FOX, the two slippers.",
            "SHOT 2 (3.4-6.8s) — the SAME LOW VIEW: the fox trots past him with the red slipper in its mouth and disappears through the open door into the dark; GRANDPA_G1 stretches one mitten hand after it, too slow, and "
            "calls. Visible: GRANDPA_G1, FOX leaving, the one remaining slipper on the mat.",
            "SHOT 3 (6.8-10.0s) — the SAME VIEW, slow push-in to a medium shot: GRANDPA_G1 stands alone on the threshold with the ONE remaining red slipper held against his chest in both "
            "mitten hands, turned three-quarters to the camera, and looks out into the falling snow. Visible: GRANDPA_G1.",
        ],
        lines=[("3.8-6.6", "GRANDPA_G1", "alarmed, then the second sentence almost breaks", "Not that one! She made those!")],
        final=("Medium from inside: GRANDPA_G1 alone on the threshold at screen-left, one red slipper held against his chest, dark blue snowy night behind him, the straw mat at screen-right "
               "empty." + END_HOLD),
        next_open=("the next evening, from behind GRANDPA_G1's back: he sits at the table with two plates and pretends not to watch the closed front door."),
        frame=("16:9 cinematic still, a frozen instant before any motion, low camera at floor level inside the SAME old cottage room as on the attached room picture (ochre plaster walls #B98F5E, dark timber beams "
               "#5A3D28, plank floor #7B5636), late on a winter evening, warm lamp light in the room. Large in the right foreground two small red hand-knitted slippers #C0392B side by side on a round woven straw mat "
               "#B89B6A. Right behind them ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, bushy tail with a cream tip, small notch in the left ear) "
               "stands on four legs in side view and lowers its nose to the slippers. In the background at the left the wooden front door #6E4428 from the room picture stands open to a dark blue snowy night, and beside it stands, full figure from cap to "
               "feet, facing the camera, " + GRANDPA_S + ", one white mitten hand on the edge of the door, politely seeing his guest out, smiling. The blank paper calendar and the old black wall telephone from the room picture hang on the wall at the far left. Exactly two slippers, only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 11
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_SEEN,
        two_frames=dict(a="GRANDPA_G1 at the table, seen from behind, the front door closed", b="GRANDPA_G1 at the open front door, the fox sitting on the floor in front of him, ONE red slipper on the straw mat",
                        head="in SHOT 1 his head is seen only from behind; in SHOT 2 it is seen only from the front or in three-quarter view with both eyes visible."),
        time="indoors on a dark blue winter EVENING, warm lamp light in the room, blue snowy night behind the open door; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — GRANDPA_G1 alone at the table. Exactly ONE FOX appears in SHOT 2, already sitting on the floor in front of him; he has just let it in through the open door. Nobody else enters or leaves; no "
                  "second fox, no unannounced extra and no duplicate character."),
        state=("The next evening. The guest has stolen one of the two red slippers and nobody knows if it will ever come back. GRANDPA_G1 pretends that he is not waiting, but he has set two plates. "
               "Tonight the guest gets a name."),
        props=("SHOT 1: two identical cream plates #E9DFCF, each with one brown sausage #7A3E22 and mashed potatoes, one in front of GRANDPA_G1 and one at the empty place at the left end of the same table, with an empty wooden chair; no forks, no knives; "
               "the front door is closed. SHOT 2: the front door stands open inward; exactly ONE small red knitted slipper #C0392B stands alone on the straw mat at the lower right and nobody touches it; "
               "the hands of GRANDPA_G1 are empty; the FOX carries nothing in its mouth and never touches the slipper. The second slipper is NOT in this clip."),
        light=("warm lamp light #FFC98A in the room, a soft orange glow from the small fire in the stove, cold blue night light from the open door in SHOT 2, low-medium exposure, high contrast; the face of "
               "GRANDPA_G1 in SHOT 2 is clearly readable."),
        staging=("SHOT 1 is a medium shot from behind GRANDPA_G1. ON SCREEN: he sits on a wooden chair at the long bare wooden table, right of the center, seen from behind, facing away from the camera; one plate in front "
                 "of him, the second plate at the empty place at screen-left; behind the table in the center of the background the closed plank front door, the calendar and the telephone on the wall at the left of the door, the stove with the small fire at the right edge. SHOT 2 is a low medium-wide shot "
                 "inside the room, looking at the front door. ON SCREEN: GRANDPA_G1 stands full-figure at screen-left in front of the open doorway with the dark blue snowy night, turned three-quarters to the camera, one open mitten hand pointing at the slipper; "
                 "the FOX sits on the plank floor at screen-center in front of him, in side view facing left, its muzzle raised toward him, its bushy tail behind it; the ONE red slipper on the edge of the straw mat right beside the fox at the lower center; the stove "
                 "with its small fire in the background at the right. The camera always stays inside the room."),
        shots=[
            "SHOT 1 (0.0-3.6s) — MEDIUM FROM BEHIND, locked camera, PICTURE A: GRANDPA_G1 waits at the table and pretends that he is not waiting: he turns his own plate a tiny bit straighter with one mitten hand; at 2.0s there is a soft "
            "scratching of claws low on the closed door; his hand stops on the plate and his back straightens. His head stays turned to the door, he does not look around, does not stand up and does not speak; the door stays closed. Visible: GRANDPA_G1 from behind.",
            "SHOT 2 (3.6-10.0s) — HARD CUT to PICTURE B, LOW MEDIUM-WIDE, very slow push-in: the door is already open, the fox sits in front of him and looks up at him; GRANDPA_G1 looks down at it, points at the lonely slipper with his open hand, tries to be strict and says the first "
            "sentence; he stops for a moment, slowly lowers his hand, and his face becomes soft as he says the second one; the fox tilts its head and stays sitting for the whole shot; he smiles under the mustache. Visible: GRANDPA_G1, FOX, the ONE slipper on the mat.",
        ],
        lines=[("4.2-6.2", "GRANDPA_G1", "strict, a mild reproach", "You took Peanut's slipper."),
               ("6.9-9.0", "GRANDPA_G1", "after a short pause, soft, giving a name to a friend", "So you must be Peanut.")],
        final=("From inside: GRANDPA_G1 at screen-left smiling down at the fox, the fox sitting in front of him and looking up at him with a tilted head, light snow falling in the night behind the door, the ONE red slipper alone on the mat." + END_HOLD),
        next_open=("close to the wall: the paper calendar large at screen-right, GRANDPA_G1 at screen-left with a short pencil in his mitten hand, drawing the first small mark into an empty square."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same ochre plaster walls #B98F5E, dark timber beams #5A3D28, plank floor #7B5636, the same plank front door, the same "
               "paper calendar and the same old black telephone on its small shelf at the left of the door), on a dark winter evening, warm lamp light. The front door is CLOSED now. Medium shot from behind: in the center, on a wooden chair at a long bare wooden table "
               "#8A5A35, sits " + GRANDPA_S + ". He is seen ONLY FROM BEHIND, from cap to waist, his back to the camera, facing the closed front door in the background; the back of his round white head is completely smooth and empty under the white flat cap, "
               "only at the far left and far right edge a few short combed white hair strands, no face visible. On the table two identical cream plates #E9DFCF, each with one brown sausage and mashed potatoes: one in front of him, seen beside his arm, one at the empty place across from him with "
               "an empty chair. One mitten hand rests on the edge of the second plate. He is alone, no fox, nobody else, no slippers. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("Edit the attached room picture, the evening scene with the grandfather at the open door. Keep the whole picture exactly as it is: the same camera, the same room, the same open plank door, calendar, black telephone, stove with the fire, rocking chair, warm evening light and "
                 "dark blue snowy night, the same grandfather in the same place with the same face, white flat cap, eyebrows and mustache, and the same ONE red knitted slipper on the left edge of the straw mat. Change only two things. First: remove the small white blob at the "
                 "left edge of the open doorway, there is only snow. Second: add ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, bushy tail with a cream tip, small notch in the left ear). The fox sits quietly like a dog on the plank floor between the grandfather and the "
                 "slipper, in the middle of the picture, in side view facing left, its natural pointed muzzle raised toward his face, nothing in its mouth, not touching the slipper. Sitting, it reaches about to his chest. He looks down at the fox and his open mitten hand points past the fox at the lonely slipper. Only one grandfather, only one fox, exactly "
                 "one slipper, nobody else. No text, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 12
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_SEEN,
        two_frames=dict(a="GRANDPA_G1 at the wall calendar with a pencil", b="GRANDPA_G1 and the fox at the table",
                        head="in both shots his head is seen only from the front or in three-quarter view with both eyes visible."),
        time="indoors on a dark blue winter EVENING, warm lamp light in the room; no sunset, no golden hour, no daylight.",
        presence=("in the starting still — GRANDPA_G1 alone at the calendar. In SHOT 2 GRANDPA_G1 and exactly ONE FOX, both already sitting at the table. Nobody else enters or leaves; no second fox, no unannounced "
                  "extra and no duplicate character."),
        state=("A few minutes later, the same evening. The fox has a name now, Peanut, and for the first time in months GRANDPA_G1 has something to write down. This small mark will come back at the end of the film."),
        props=("SHOT 1: one short wooden pencil #C9A675 in the mitten hand of GRANDPA_G1; the calendar has a small landscape picture on top and an empty grid of plain squares below, no letters, no numbers; the only thing that is drawn "
               "is ONE short dark pencil stroke in one square. SHOT 2: on the bare wooden table two cream plates #E9DFCF: the plate of GRANDPA_G1 with mashed potatoes and exactly ONE brown sausage #7A3E22, the plate of the FOX already "
               "licked clean and empty. The FOX takes this ONE sausage and eats it; after that there is no sausage on the table. No pencil in SHOT 2, no knives."),
        light=("warm lamp light #FFC98A as the key light on both of them, a weak orange stove glow in the background, soft dark brown shadows, low-medium exposure, cozy and calm."),
        staging=("SHOT 1 is a close shot at the wall. ON SCREEN: the paper calendar hangs large at screen-right; GRANDPA_G1 stands at screen-left, seen from cap to chest, turned three-quarters to the camera, his pencil at an empty square. "
                 "SHOT 2 is a medium shot at table height. ON SCREEN: GRANDPA_G1 sits at screen-left behind the table, seen from cap to belly, facing the camera three-quarters; the FOX sits on the wooden chair at screen-right, seen from head to "
                 "chest, its muzzle near the table edge; the plate with the ONE sausage stands right in front of him, the empty plate stands beside it, closer to the fox; one lamp hangs above the table. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left, the FOX always at screen-right."),
        shots=[
            "SHOT 1 (0.0-3.4s) — CLOSE at the calendar, locked camera, PICTURE A: GRANDPA_G1 slowly draws ONE short pencil stroke into the empty square, lowers the pencil a little, looks at the stroke and says two words, quietly proud. Visible: GRANDPA_G1, the calendar.",
            "SHOT 2 (3.4-10.0s) — HARD CUT to PICTURE B, MEDIUM at table height, locked camera: GRANDPA_G1 has both mitten hands folded and his eyes closed, he says grace; while his eyes stay closed the fox leans forward over its own empty plate, stretches its neck, quietly takes the ONE sausage "
            "from his plate with its mouth, sits back on its chair and swallows it; only then he opens his eyes, looks at his plate with only mashed potatoes, then at the fox, and asks; the fox looks away innocently. Nobody touches the plates with hands or paws, the plates do not move. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("1.6-2.7", "GRANDPA_G1", "quiet, proud, like an entry in a diary", "Peanut came."),
               ("4.0-5.6", "GRANDPA_G1", "solemn, eyes closed, saying grace", "And bless this sausage."),
               ("7.7-9.1", "GRANDPA_G1", "puzzled, eyes open", "Where's the sausage?")],
        final=("Medium at table height: GRANDPA_G1 at screen-left with folded hands, looking at the fox with raised eyebrows; his plate has only mashed potatoes; the fox at screen-right sits straight and looks away." + END_HOLD),
        next_open=("another evening: GRANDPA_G1 in an ordinary chair beside the warm stove with an open newspaper, the fox lying on the floor at his feet and listening."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same ochre plaster wall #B98F5E and the same paper wall calendar), on a dark winter evening, warm lamp light. Close shot at the wall: "
               "at the right hangs the paper calendar, large and sharp, with a small landscape picture on top and an empty grid of plain squares below; the squares are completely empty, no letters, no numbers. At the left stands " + GRANDPA_S + ", seen from cap to chest, turned "
               "three-quarters to the camera, both eyes visible, holding ONE short wooden pencil in his white mitten hand, its tip just touching one empty square, a small proud smile. He is alone, no fox, nobody else. No text, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached dinner picture (the same ochre plaster walls #B98F5E, the same plank door and window at the left, the same black stove in the background, the same bare wooden table "
                 "#8A5A35 and the same wooden chairs), on a dark winter evening, warm lamp light #FFC98A. Medium shot at table height, a little closer than on the dinner picture. At the left behind the table sits " + GRANDPA_S + ", seen from cap to belly, turned three-quarters to the camera, both white "
                 "mitten hands folded in front of his chest, both eyes closed, saying grace, solemn and happy. At the right ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small notch in the left ear) sits on a wooden chair, its muzzle near the table edge, looking at "
                 "the sausage. On the table exactly two cream plates #E9DFCF: in front of him one plate with mashed potatoes and exactly ONE brown sausage, in front of the fox one plate licked clean and empty. No other plates, no other food, no forks, no knives. Only one grandfather, only one fox, nobody "
                 "else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 13
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=EVENINGS,
        three_frames=dict(a="GRANDPA_G1 reads a newspaper by the stove, the fox lies at his feet", b="GRANDPA_G1 and the fox play cards at the table", c="the fox at the front door with a pinecone on the stone step",
                          head="in all three shots his head is seen only from the front or in three-quarter view with both eyes visible."),
        time="three dark blue winter EVENINGS: warm lamp light and stove glow inside, cold blue snowy night with warm door light outside; no sunset, no golden hour, no daylight.",
        presence=("in every shot exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame of the shot. Nobody else enters or leaves; no second fox, no unannounced extra and no duplicate character."),
        state=("Winter goes on and the fox comes back every evening. Three small moments from three different evenings: he reads the newspaper to it, he plays cards with it, and one night it brings HIM something. "
               "He is not lonely in these moments, and that is why they are so tender. The pinecones will come back near the end of the film."),
        props=("SHOT 1: ONE open newspaper #D8D2C4 in the hands of GRANDPA_G1, its pages show only soft gray unreadable stripes and gray boxes, no letters, no numbers; Grandma's rocking chair with the folded blanket stands beside him and stays EMPTY. "
               "SHOT 2: a small fan of playing cards in one hand of GRANDPA_G1, seen only from the plain faded-blue backs; ONE small pile of face-down cards in the middle of the bare table; three face-down cards in front of the FOX; "
               "no card face, no number, no letter and no symbol is ever visible; no plates, no food. SHOT 3: exactly ONE brown pinecone #6B4A2F lying on the flat stone step; the hands of GRANDPA_G1 are empty; nothing in the mouth of the FOX."),
        light=("SHOT 1 and 2: warm lamp light #FFC98A as the key light, soft orange stove glow, soft dark brown shadows, low-medium exposure, cozy and calm. SHOT 3: cold blue night on the snow, warm light #FFC46B falling out of the open door "
               "behind GRANDPA_G1, his face clearly readable, a few light snowflakes."),
        staging=("SHOT 1 is a medium shot by the stove. ON SCREEN: GRANDPA_G1 sits on an ordinary straight wooden chair at screen-left, turned three-quarters to the camera, the open newspaper low in front of his chest, his whole face visible above it; the FOX lies "
                 "on the plank floor at screen-right close to his bare feet, head up, looking at him; behind them the black stove with a small fire and the EMPTY rocking chair at the right edge. SHOT 2 is a medium shot at table height. ON SCREEN: GRANDPA_G1 sits at "
                 "screen-left behind the bare wooden table, the FOX sits on a wooden chair at screen-right, both front paws on the table edge, the pile of cards between them. SHOT 3 is a low medium-wide shot in the snowy yard. ON SCREEN: GRANDPA_G1 stands full-figure in "
                 "the open lit doorway at screen-right on the flat stone step, facing the camera three-quarters; the FOX stands in the snow at screen-left in front of the step, in side view facing right, its muzzle just above the ONE pinecone on the edge of the step. "
                 "CAMERA AXIS LOCK: GRANDPA_G1 and the FOX never change sides inside a shot."),
        shots=[
            "SHOT 1 (0.0-3.2s) — MEDIUM by the stove, PICTURE A, very slow push-in: GRANDPA_G1 looks into the newspaper, then over its upper edge at the fox, and announces two words as solemnly as if they were the headline of the day; the fox listens and one ear "
            "turns to him. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (3.2-6.2s) — HARD CUT to PICTURE B, MEDIUM at table height, locked camera: GRANDPA_G1 studies his own cards; meanwhile the fox puts ONE front paw on the top card of the pile and quietly drags this one card across the table to itself; "
            "he looks up, sees it, narrows his eyes over his cards and says two words; the fox stares back completely innocent. The cards stay flat on the table, his fan stays in his hand. Visible: GRANDPA_G1, FOX.",
            "SHOT 3 (6.2-10.0s) — HARD CUT to PICTURE C, LOW MEDIUM-WIDE in the yard, very slow push-in: the fox lifts its muzzle from the pinecone, takes one small step back in the snow and sits down; GRANDPA_G1 looks down at the pinecone, puzzled, and asks; he stops, looks at "
            "the fox, slowly lays one open hand on his chest and asks again, very quietly, his eyes shining. He does not pick anything up; the pinecone stays on the step. Visible: GRANDPA_G1, FOX, the ONE pinecone.",
        ],
        lines=[("1.4-2.6", "GRANDPA_G1", "solemn, like a headline in the news", "Peanut came."),
               ("4.7-5.8", "GRANDPA_G1", "suspicious, dry, secretly amused", "Peanut cheated."),
               ("6.9-7.8", "GRANDPA_G1", "puzzled, looking down", "A pinecone?"),
               ("8.5-9.3", "GRANDPA_G1", "very quiet, deeply touched", "For me?")],
        final=("In the snowy yard: GRANDPA_G1 in the warm lit doorway with one hand on his chest, looking at the fox with shining eyes and a small smile; the fox sits in the snow and looks up at him; the ONE pinecone between them on the stone step." + END_HOLD),
        next_open=("daylight for the first time in days, the small village shop seen across the wooden counter: MARTA_G2 behind the counter, GRANDPA_G1 in front of it counting coins next to two sausages in brown paper."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same ochre plaster walls #B98F5E, dark timber beams #5A3D28, plank floor #7B5636, the same black iron stove with a small fire in front of "
               "a few gray wall tiles, the same wooden rocking chair with the gray-blue blanket), on a dark winter evening, warm lamp light #FFC98A. The front door is not in the picture. Medium shot by the stove. At the left, on an ordinary straight wooden chair, sits " + GRANDPA_S +
               ", full body visible, turned three-quarters to the camera, holding ONE open newspaper low in front of his chest with both white hands, his whole face visible above it, both eyes looking down at the page, solemn and content. The newspaper pages show only soft gray unreadable stripes and "
               "gray boxes. At the right, on the plank floor close to his bare white feet, lies ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, bushy tail with a cream tip, small notch in the left ear), head up, "
               "looking at him and listening. Behind the fox the wooden rocking chair stands empty. Only one grandfather, only one fox, nobody else, no slippers, no food. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached dinner picture (the same ochre plaster walls #B98F5E, the same plank door and window at the left, the same small calendar with a landscape picture, the same black "
                 "stove in the background, the same bare wooden table #8A5A35 and wooden chairs), on a dark winter evening, warm lamp light #FFC98A. Medium shot at table height. At the left behind the table sits " + GRANDPA_S + ", seen from cap to belly, turned three-quarters to the camera, both "
                 "eyes visible, holding a small fan of playing cards in one white hand; only the plain faded-blue backs #5F7896 of the cards are visible. At the right ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small notch in the left ear) sits "
                 "on a wooden chair like a player, both dark front paws on the table edge, looking at the pile with great interest. On the bare table: ONE small pile of face-down cards with the same faded-blue backs in the middle, and three face-down cards in front of the fox. "
                 "No card faces, no symbols, no numbers, no plates, no food, no cups. Only one grandfather, only one fox, nobody else. No text, no letters, no watermarks. " + FRAME_END),
        frame_c=("16:9 cinematic still, a frozen instant before any motion, outside at the front door of the SAME old cottage as on the attached picture of the doorstep (the same ochre plaster walls #B98F5E with dark timber beams, the same open plank door with warm light #FFC46B "
                 "inside, the same flat stone step, the same glowing window at the left), on a snowy winter night, cold blue light on the snow, a few light snowflakes. Low medium-wide shot. At the right, on the stone step in the open lit doorway, stands " + GRANDPA_S +
                 ", full body with two bare white feet, turned three-quarters to the camera, both arms hanging down with empty hands, looking down in surprise. At the left, in the snow in front of the step, stands ONE real wild fox exactly as on the attached fox picture (orange fur "
                 "#D9712B, cream chest, dark lower legs, bushy tail with a cream tip, small notch in the left ear), in side view facing right, its natural pointed muzzle lowered just above exactly ONE brown pinecone #6B4A2F that lies on the near edge of the stone step, clearly visible "
                 "in the warm light. No blue cloth, no tablecloth. Only one grandfather, only one fox, only one pinecone, nobody else. No text, no letters, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 14
        cast=["GRANDPA_G1", "MARTA_G2"], voices=["MARTA_G2", "GRANDPA_G1"], loc=SHOP,
        shop_frames=dict(a="MARTA_G2 behind the counter and GRANDPA_G1 in front of it, two sausages between them", b="GRANDPA_G1 much closer, looking down at his coins",
                         head="in both shots the head of GRANDPA_G1 is seen only in three-quarter view with both eyes visible."),
        time="a cold bright winter DAY, soft daylight through the shop window; no lamps, no sunset, no golden hour, no night.",
        presence=("exactly ONE MARTA_G2 and exactly ONE GRANDPA_G1, both already in the shop from the first frame. MARTA_G2 always stays BEHIND the counter, GRANDPA_G1 always stays IN FRONT of it. In SHOT 2 only GRANDPA_G1 is visible; "
                  "MARTA_G2 stays at her place behind the counter, outside the picture. No customers, no fox, no unannounced extra and no duplicate character."),
        state=("Every evening the wild fox comes to dinner, and lonely GRANDPA_G1 calls it by the name of his grandson, Peanut. He has told nobody. Today, for the first time in years, he buys food for two. His neighbor MARTA_G2 knows only one Peanut, the grandson, and "
               "understands everything wrong. One word would correct her, but it sounds so beautiful that he cannot say it. His last two words are the promise his little grandson once gave him: every day."),
        props=("On the counter between them one open sheet of plain brown wrapping paper #B79A72 with exactly TWO brown sausages #7A4630 lying side by side; they never move. In front of GRANDPA_G1 three small plain blank coins #C9C5BC lie on the counter; he pushes them forward one by one with the "
               "tip of his mitten hand, the coins stay flat on the wood. The brass scale stands at the far end of the counter, the black telephone hangs on the far wall between them and is not used. Nobody holds a bag, a purse or money in the air."),
        light=("soft cold daylight #C9D8E4 from the shop window as the key light, gentle neutral shadows, medium exposure, quiet and clear; both white figures stand out clearly in front of the darker green walls and dark shelves."),
        staging=("SHOT 1 is a medium two-shot from the near end of the counter, looking along it. ON SCREEN: MARTA_G2 stands at screen-left BEHIND the counter, turned three-quarters to the camera and toward GRANDPA_G1, both mitten hands resting on the counter; GRANDPA_G1 stands at screen-right IN FRONT of the counter, "
                 "turned three-quarters to the camera and toward MARTA_G2, one mitten hand at his coins; the TWO sausages on the brown paper lie between them; dark shelves with jars behind MARTA_G2, the bright shop window and the glass door behind GRANDPA_G1. SHOT 2 is a medium close shot from the same side, the camera only moves much closer to him. ON SCREEN: GRANDPA_G1 at the "
                 "center, a little to the right, from cap to chest, in front three-quarter view, turned a little to screen-left where MARTA_G2 stands outside the picture; the coins on the edge of the counter, beside them at the lower left the open brown paper with the TWO sausages; behind him the shop window and the glass door with the snowy street. CAMERA AXIS LOCK: MARTA_G2 is always on the left, GRANDPA_G1 always on the right."),
        shots=[
            "SHOT 1 (0.0-6.7s) — MEDIUM TWO-SHOT along the counter, PICTURE A, almost locked camera, very slow push-in: GRANDPA_G1 pushes one coin forward with the tip of his mitten hand; MARTA_G2 leans forward on both hands, looks at the two sausages, then at him, and asks, curious and cheerful. He stops counting, "
            "raises his head and answers with a small shy smile, proud and happy. MARTA_G2 straightens up, delighted and touched, and asks again; only her small mouth moves while she speaks. GRANDPA_G1 listens with his mouth closed. Visible: MARTA_G2, GRANDPA_G1, the TWO sausages, the coins.",
            "SHOT 2 (6.7-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE, very slow push-in: GRANDPA_G1 lifts his eyebrows as if he wanted to correct her, but says nothing and his mouth stays completely closed until 8.4s; he looks down at his coins for one long silent second, then slowly raises his eyes toward MARTA_G2 at screen-left and says two words, very "
            "softly, with a tender smile that is almost sad. His hand rests still on the coins. Visible: only GRANDPA_G1, the coins, the TWO sausages on the paper.",
        ],
        lines=[("0.6-2.3", "MARTA_G2", "curious, cheerful, neighborly", "Two sausages? Who's eating?"),
               ("2.8-4.9", "GRANDPA_G1", "shy, proud, happy", "Peanut. He comes every evening."),
               ("5.2-6.6", "MARTA_G2", "delighted, deeply touched", "Your grandson? Every day?"),
               ("8.4-9.3", "GRANDPA_G1", "very soft, after a long pause, a small lie that hurts", "Every day.")],
        final=("Medium close: GRANDPA_G1 looks toward screen-left with a tender, almost sad smile, his mouth closed, one mitten hand resting on the coins; the bright shop window behind him." + END_HOLD),
        next_open=("outside on the snowy street in the same daylight: GRANDPA_G1 stands at the glass door of the shop with the small brown paper parcel under one arm and his hand on the iron handle; behind the glass MARTA_G2 is already talking on the black telephone."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME tiny old village shop as on the attached shop picture, seen from the same place, on a cold bright winter day: muted sage-green plank walls #6E8070, dark wooden shelves #4E3B2E with plain glass jars, round loaves of bread, cloth sacks and simple boxes without labels, one long worn wooden "
               "counter #7A5236 with an old brass scale at its far end, an old black telephone on the wall behind the counter. Medium two-shot from the near end of the counter, looking along it, eye level. At the left, BEHIND the counter, stands " + MARTA_S + ", seen from the scarf to the belly, both white "
               "mitten hands resting on the counter. At the right, IN FRONT of the counter, stands " + GRANDPA_S + ", seen from the cap to the belly, touching one of a few small plain blank coins on the counter "
               "with the tip of one mitten hand, looking down at the coins. IMPORTANT, DIFFERENT FROM THE ATTACHED SHOP PICTURE: like two actors on a stage they stand open to the audience. Both big round heads are turned to the CAMERA in a front three-quarter view: on each face BOTH black oval eyes, the whole mouth and both cheeks lie well inside the outline of the face, with free white space beside each eye. No side profile. Both figures are clean bright white. On the counter between them one open sheet of plain brown wrapping paper with exactly TWO brown sausages lying side by side. Behind her the dark shelves, behind him a large shop window and a glass door with a snowy village street outside, soft cold daylight. Exactly two "
               "characters, nobody else, no fox. No signs, no price tags, no text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, inside the SAME tiny village shop as on the attached shop picture, from the same side and in the same cold daylight, but the camera has moved MUCH CLOSER to the grandfather. Medium close shot at eye level. In the center, a little to the right, "
                 "stands " + GRANDPA_S + ", seen from the cap to the chest, big in the picture. His big round head is turned to the CAMERA in a front three-quarter view, a little to the left: BOTH black oval eyes, the whole mustache, the small closed mouth and both cheeks lie well inside the outline of the face. No side profile. He looks down, "
                 "thoughtful, tender and a little sad, at three small plain blank coins on the worn wooden counter, one white mitten hand resting beside them; to the left of the coins, partly cut by the lower left edge of the picture, lies the same open sheet of brown paper with exactly TWO brown sausages. Behind him, softly out of focus, the same large green-framed shop window and the same green door with the big glass pane, outside a snowy village "
                 "street. The neighbor is not in the picture. Clean bright white figure, soft daylight on the face. Only one grandfather, nobody else. No signs, no price tags, no text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),

    dict(  # -------------------------------------------------------- 15
        cast=["GRANDPA_G1", "MARTA_G2"], voices=["MARTA_G2"], loc=STREET,
        street_frames=dict(a="GRANDPA_G1 at the shop door with one hand on the handle, MARTA_G2 far behind the window with the receiver", b="MARTA_G2 alone behind the window glass, on the telephone", c="GRANDPA_G1 much closer, his hand on the door handle, MARTA_G2 small and softly out of focus behind the window at the right",
                           head="in SHOT 1 and SHOT 3 the head of GRANDPA_G1 is seen only in three-quarter view with both eyes visible."),
        time="the same cold bright winter DAY outside on the snowy street, soft gray daylight; no lamps, no sunset, no golden hour, no night.",
        presence=("exactly ONE GRANDPA_G1 and exactly ONE MARTA_G2. GRANDPA_G1 is always OUTSIDE on the street in front of the door; MARTA_G2 is always INSIDE the shop behind the window glass. SHOT 1 shows both, SHOT 2 only MARTA_G2, SHOT 3 shows GRANDPA_G1 big in front and MARTA_G2 small and softly out of focus behind the glass at the right. They never touch, never "
                  "meet and he never enters. No customers, no fox, no unannounced extra and no duplicate character."),
        state=("In the shop MARTA_G2 has just asked GRANDPA_G1 whether his grandson really visits him every day, and he answered: every day. It was not true; the guest is a wild fox that he calls Peanut. Outside he already regrets the lie and wants to go back and tell her the truth. But behind the "
               "glass she is already on the telephone, telling the whole village how good his grandson is. If he told the truth now, he would take that away from the boy. He lets the handle go."),
        props=("GRANDPA_G1 carries ONE small parcel of plain brown wrapping paper #B79A72 tied with thin string under one arm in all his shots; his other mitten hand lies on the small iron door handle. The door stays CLOSED the whole time. MARTA_G2 holds ONE black telephone receiver #1E1E24 at the side of her "
               "headscarf; its coiled cord runs to screen-right behind the window frame to the telephone on the wall. GRANDPA_G1 never touches a telephone."),
        light=("soft cold gray daylight #C9D8E4 from the open sky, bright snow, gentle neutral shadows; the shop inside is a little darker, but MARTA_G2 stands close to the glass and her white figure is clearly lit by the daylight from the street. Only faint soft reflections of snow in the glass, never over a face."),
        staging=("SHOT 1 is a medium-wide shot from the street. ON SCREEN: GRANDPA_G1 stands at screen-left in front of the closed green door, almost full-figure, his body toward the door, his head turned three-quarters to the camera and toward the window at screen-right; one mitten hand on the handle, the parcel under the other "
                 "arm; at screen-right, smaller, MARTA_G2 behind the window glass with the black receiver at her head. SHOT 2 is a medium close shot through the shop window. ON SCREEN: MARTA_G2 at the center behind the glass, from scarf to chest, turned three-quarters to the camera, a little to screen-right, the receiver at "
                 "the side of her headscarf at screen-right; the thin green window bars frame her and never cross her face; the shelves of the shop behind her. SHOT 3 is a medium close shot in front of the door. ON SCREEN: GRANDPA_G1 at the center, from cap to belly, head in front three-quarter view toward screen-right, one hand "
                 "on the iron handle at the left, the parcel under the other arm, the green door behind him; at screen-right, smaller and softly out of focus, MARTA_G2 behind the window glass with the receiver at her head, silent. CAMERA AXIS LOCK: the door is always on the left, the window always on the right."),
        shots=[
            "SHOT 1 (0.0-3.2s) — MEDIUM-WIDE from the snowy street, PICTURE A, almost locked camera: GRANDPA_G1 stands with his hand on the door handle, breathes in, gives himself one small determined nod and is about to press the handle; then he looks to screen-right through the window, sees MARTA_G2 on the telephone "
            "and stops. His mouth stays completely closed. MARTA_G2 is small behind the glass, only listens to the receiver and does not speak yet; her mouth stays closed. Visible: GRANDPA_G1, the parcel, MARTA_G2 behind the glass.",
            "SHOT 2 (3.2-7.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE through the window glass, very slow push-in: MARTA_G2 leans a little toward the receiver and tells her friend the great news, proud and delighted, nodding at every word; only her small mouth moves. From 6.3s her mouth is closed, she listens and smiles "
            "happily. She does not notice anyone outside. Visible: only MARTA_G2 with the receiver.",
            "SHOT 3 (7.0-10.0s) — HARD CUT to PICTURE C, MEDIUM CLOSE in front of the closed door, very slow push-in: GRANDPA_G1 has heard every word. He looks toward the window at screen-right, his eyebrows lift softly; then he looks down at his hand on the handle, and the hand slowly slides off the handle and sinks to "
            "his side. He holds the little parcel closer to his chest. His mouth stays completely closed the whole time, with a small tender, sad smile. Far behind him, softly out of focus behind the glass, MARTA_G2 only listens to the receiver, her small smiling mouth closed and still. Nobody speaks in this shot. Visible: GRANDPA_G1, the handle, the parcel, MARTA_G2 small behind the glass.",
        ],
        lines=[("3.6-6.2", "MARTA_G2", "loud, proud, happy gossip into the telephone", "Every single day! Such a good boy!")],
        final=("Medium close: GRANDPA_G1 stands before the closed green door, his empty hand hanging at his side, the small brown parcel held to his chest, eyes lowered, mouth closed in a small sad smile; behind the glass at the right, softly out of focus, MARTA_G2 listens to the receiver with closed mouth." + END_HOLD),
        next_open=("inside the warm cottage in the evening: GRANDPA_G1 sits by the black stove, the fox lies at his feet and looks up at him; the empty brown paper of the parcel lies on the table."),
        frame=("16:9 cinematic still, a frozen instant before any motion, on a cold bright winter day on a snowy village street, seen from OUTSIDE in front of the SAME tiny village shop that is shown from inside on the attached shop picture: a low old shop front of painted sage-green wooden planks #6E8070 under a snowy eave, at the left a green door with one big "
               "glass pane and a small dark iron handle, right beside it, to its right, one large green-framed shop window with thin green bars; through the glass the same dark wooden shelves with plain jars and round loaves of bread. Medium-wide shot from the street at eye level. At the left, close to the camera, in front of the CLOSED door stands " + GRANDPA_S +
               ", seen from the cap to the knees. One white mitten hand rests on the iron door handle, under the other arm he holds one small parcel of plain brown wrapping paper tied with thin string. IMPORTANT: like an actor on a stage he stands open to the audience. His big round head is turned to the CAMERA in a front three-quarter view, a little to the right, toward the "
               "window: BOTH black oval eyes, the whole mustache, the small closed mouth and both cheeks lie well inside the outline of the face. No side profile, not seen from behind. At the right, smaller, INSIDE the shop close behind the window glass, stands " + MARTA_S + ", seen from the scarf to the belly, facing the street in a front three-quarter view, mouth closed, holding one old "
               "black telephone receiver to the side of her headscarf, its cord runs to the right behind the window frame. Snow on the ground, on the stone step and on the window ledge, soft gray daylight. Both figures are clean bright white. Exactly two characters, nobody else, no fox. No signs, no text, no letters, no numbers, no lamps, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, the SAME shop front and the same cold winter day as on the attached street picture, but the camera has moved MUCH CLOSER to the large shop window and looks through the glass into the shop. Medium close shot at eye level. In the center, INSIDE the shop close behind the glass, stands " + MARTA_S +
                 ", seen from the scarf to the chest, big in the picture. Her big round head is turned to the CAMERA in a front three-quarter view, a little to the right: BOTH black oval eyes, the whole small mouth and both cheeks lie well inside the outline of the face, with free white space beside each eye. No side profile. One white mitten hand holds one old black telephone receiver to "
                 "the side of her headscarf at the right; the receiver does not cover her face; its coiled cord runs to the right and disappears behind the green window frame. She smiles proudly with closed mouth, as if she had just heard wonderful news. The thin green window bars and the snowy window ledge frame her, but NO bar crosses her face. Only very faint "
                 "soft reflections in the glass, none over her face. Behind her, softly out of focus, the same dark wooden shelves with plain jars and round loaves of bread and the sage-green walls of the shop. Clean bright white figure in cold daylight from the street. Exactly ONE character, nobody else, no grandfather, no fox. No signs, no text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_c=("16:9 cinematic still, a frozen instant before any motion, on the SAME snowy street in front of the SAME closed sage-green shop door as on the attached street picture, in the same cold winter daylight, but the camera has moved MUCH CLOSER to the grandfather. Medium close shot at eye level. In the center stands " + GRANDPA_S +
                 ", seen from the cap to the belly, big in the picture. His big round head is turned to the CAMERA in a front three-quarter view, a little to the right: BOTH black oval eyes, the whole mustache, the small closed mouth and both cheeks lie well inside the outline of the face. No side profile. One white mitten hand still rests on the small dark iron door handle at the left; under "
                 "the other arm he holds the same small parcel of plain brown wrapping paper tied with thin string. He looks to the right with raised bushy eyebrows, touched and a little sad, mouth closed. Behind him the green planks and the glass pane of the closed door; at the right the same shop window with snow on its ledge, and INSIDE, close behind the glass, smaller and softly out of focus, " + MARTA_S + ", facing the street, smiling with closed mouth, one old black telephone receiver at the side of her headscarf. Clean bright white figures. Exactly two "
                 "characters, nobody else. No signs, no text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 16
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_SEEN,
        two_frames=dict(a="GRANDPA_G1 on his straight chair by the stove, leaning forward, the fox lying on the floor at his feet", b="GRANDPA_G1 bending down to the fox, which sits right beside his knee, its muzzle just above his hand",
                        head="in both shots his head is seen only from the front or in three-quarter view with both eyes visible."),
        time="indoors on a dark blue winter EVENING of the same day, warm stove glow and lamp light in the room; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame of each shot. Nobody else enters or leaves; no second fox, no unannounced extra and no duplicate character."),
        state=("Today in the village shop GRANDPA_G1 let MARTA_G2 believe that his grandson visits him every day. It is not true: the guest who comes every evening is this wild fox, which he calls Peanut. He could not take the good news back. "
               "Now he confesses it to the only one who listens to him. He is a little ashamed, very gentle, and he makes the lie smaller than it is; that is what hurts."),
        props=("ONE flat empty sheet of plain brown wrapping paper #B79A72, folded once, with a loose thin string, lying on top of the firewood basket beside the stove (seen in SHOT 1): the empty paper from the shop. Grandma's rocking chair with the folded gray-blue blanket #5D7A99 stands beside the stove and stays EMPTY and still. The hands of GRANDPA_G1 "
               "are empty the whole time. No newspaper, no cards, no plates, no food, no slippers."),
        light=("soft orange stove glow #C9713A from the right side as the warm accent, weak warm lamp light #FFC98A as the key light on both of them, soft dark brown shadows, low-medium exposure, quiet and intimate; the white body of GRANDPA_G1 stays clean white."),
        staging=("SHOT 1 is a LOW medium shot, the camera just above the floor at the eye level of the fox. ON SCREEN: GRANDPA_G1 sits on an ordinary straight wooden chair at screen-left, seen from cap to bare feet, turned three-quarters to the camera, leaning forward, both forearms resting on his thighs; the FOX lies on the plank floor "
                 "at screen-right close to his feet, in side view facing left, head up, looking at him; behind the fox the black stove with a small fire, the firewood basket and the EMPTY rocking chair. SHOT 2 is a medium close shot at the height of his knee. ON SCREEN: GRANDPA_G1 at screen-left from cap to knees, "
                 "bending down toward the fox, his face three-quarters to the camera; the FOX sits on the floor at screen-right directly beside his knee, in side view facing left, its muzzle just above his near hand, which rests on that knee; the round head of GRANDPA_G1 is open to the camera, both eyes well inside the outline of the face; the stove glow softly out of focus behind them. CAMERA AXIS LOCK: GRANDPA_G1 always at "
                 "screen-left, the FOX always at screen-right."),
        shots=[
            "SHOT 1 (0.0-5.3s) — LOW MEDIUM at the eye level of the fox, PICTURE A, very slow push-in: GRANDPA_G1 looks into the stove fire for a moment, then down at the fox and says his first sentence quietly; he stops, ashamed, lowers his eyes to his hands, and makes it smaller with three more words. From 4.6s his mouth is "
            "closed. The fox lies still, watches him the whole time, one ear turns to him; its mouth stays closed. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (5.3-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE at the height of his knee, locked camera: GRANDPA_G1 bends down a little to the fox and asks it almost in a whisper, like a child who asks a friend to keep a secret; from 7.6s his mouth is closed. The fox looks into his face for a moment, then slowly lowers its head and "
            "lays its chin on the back of his near white hand, which rests on his knee, and closes its eyes; the head rests ON the hand, it never sinks into the hand or the knee. He stays quite still, so that he does not disturb it, and his eyes shine; a small tender smile under the mustache, mouth closed. Both his hands stay where they are, simple smooth rounded shapes without separate fingers. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("0.9-2.6", "GRANDPA_G1", "quiet, ashamed, a confession", "I told a lie today."),
               ("3.4-4.5", "GRANDPA_G1", "softer, making it smaller than it is", "A small one."),
               ("5.8-7.5", "GRANDPA_G1", "almost a whisper, a little worried, hopeful, both parts of one question", "You won't tell, will you?")],
        final=("Medium close by the stove: GRANDPA_G1 at screen-left bends over the fox with shining eyes and a small smile, mouth closed; the fox at screen-right has laid its chin on his hand on his knee, eyes closed; the stove glows behind them." + END_HOLD),
        next_open=("another evening: GRANDPA_G1 stands in front of the black telephone with a small piece of paper in his hand, the fox sits on an ordinary chair opposite him like an audience."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached stove picture (the same ochre plaster walls #B98F5E, dark timber beams #5A3D28, plank floor #7B5636, the same black iron stove with a small fire in front of a few gray wall tiles, the same firewood "
               "basket, the same wooden rocking chair with the gray-blue blanket at the right), on a dark winter evening, warm lamp light and soft orange stove glow. NEW CAMERA: the camera is very low, just above the plank floor, at the eye level of the fox, and looks slightly up. At the left, on an ordinary straight wooden chair, sits " + GRANDPA_S +
               ", full body visible with two bare white feet on the floor, turned three-quarters to the camera, leaning forward, both white forearms resting on his thighs, his empty hands, simple smooth rounded shapes without separate fingers, hanging loosely in front of his knees, looking down at the fox with raised bushy eyebrows, a little ashamed, mouth closed; both black oval eyes and the "
               "whole mustache clearly visible. At the right, close to his feet, big in the foreground, lies ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, bushy tail with a cream tip, small notch in the left ear), in side view facing left, head up, looking at his "
               "face and listening. On top of the firewood basket lies one flat empty sheet of plain brown wrapping paper, folded once, with a loose thin string; no wrapped parcel. The rocking chair stands empty. No newspaper, no cards, no food, no plates, no slippers. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, the SAME place by the same black stove and the same dark winter evening as on the attached stove picture, but the camera has moved CLOSER, to the height of his knee. Medium close shot. At the left sits " + GRANDPA_S + ", seen from the cap to the knees, big in the picture, on "
                 "the same straight wooden chair, bending forward and down to the fox, his face turned three-quarters to the camera, BOTH black oval eyes, the whole mustache and the small closed mouth clearly visible, looking at the fox tenderly and a little worried. His near knee is clearly visible in the middle of the picture; his white hands, simple smooth rounded shapes without separate fingers, rest on his knees, empty; the hair at the temple is the same short flat combed patch under the cap, never an ear shape. "
                 "At the right, directly in front of his knee, sits ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small notch in the left ear), in side view facing left, its natural pointed muzzle just above his near white hand, which rests on that knee, with a small clear gap, "
                 "looking up into his face, mouth closed. Behind them, softly out of focus, the warm glow of the black stove and the ochre wall. Clean bright white grandfather in warm light. No newspaper, no cards, no food. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 17
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_SHELF,
        two_frames=dict(a="GRANDPA_G1 beside the small empty wall shelf, reading from a small slip of paper", b="GRANDPA_G1 with the slip at the left, the fox on an ordinary chair opposite him at the right",
                        head="in both shots his head is seen only from the front or in three-quarter view with both eyes visible."),
        time="indoors on a dark blue winter EVENING, warm lamp light in the room; no sunset, no golden hour, no daylight.",
        presence=("in the starting still GRANDPA_G1 alone beside the empty wall shelf. In SHOT 2 GRANDPA_G1 and exactly ONE FOX, which already sits on its chair. Nobody else enters or leaves; no second fox, no unannounced extra and no duplicate character."),
        state=("Another evening. GRANDPA_G1 has written a very short greeting for his grandson, who is always busy, on a small slip of paper, so that it does not disturb him, and now he rehearses it aloud. The fox is his audience. It is funny for a second and then it hurts: he leaves out everything that is true. "
               "Many such slips will be found near the end of the film."),
        props=("ONE small torn slip of cream paper #EDE3CF, not bigger than his hand, in one white hand of GRANDPA_G1; only its plain empty back is visible to the camera, no writing is ever visible. The small wooden wall shelf at the left is EMPTY the whole time, nothing stands on it and nothing hangs from it. "
               "In SHOT 2 one ordinary straight wooden chair for the FOX. No plates, no food, no cards, no newspaper."),
        light=("warm lamp light #FFC98A as the key light from the side, soft dark brown shadows, a weak orange stove glow in the background, low-medium exposure, cozy and calm; the white body of GRANDPA_G1 stays clean white."),
        staging=("SHOT 1 is a medium close shot at eye level. ON SCREEN: the small EMPTY wooden wall shelf at screen-left with the small paper calendar above it; GRANDPA_G1 stands right beside it, a little right of the center, seen from cap to belly, his body and face three-quarters to the camera, toward screen-right, the slip of paper held up in front "
                 "of his chest in one hand, his whole face visible above it. SHOT 2 is a medium shot at the height of the fox's head. ON SCREEN: GRANDPA_G1 stands at screen-left, almost full-figure, the slip lowered, his face three-quarters to the camera toward the fox; the FOX sits upright on an ordinary wooden chair at screen-right, "
                 "in side view facing left, looking at him like a judge at an exam. A clear strip of floor lies between them. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left of the FOX."),
        shots=[
            "SHOT 1 (0.0-6.5s) — MEDIUM CLOSE beside the empty wall shelf, PICTURE A, completely LOCKED camera on a tripod, no push-in, no zoom, no pan; the wall, the shelf and the calendar never move: GRANDPA_G1 stands straight like a boy at an exam, reads from the slip in small careful pieces and after every piece looks up, bravely cheerful, as if somebody were already listening; the last word he says too quickly. From 6.0s his mouth is closed. "
            "He stays on his spot and never reaches toward the shelf; the slip and his hand stay in front of his chest. Visible: only GRANDPA_G1.",
            "SHOT 2 (6.5-10.0s) — HARD CUT to PICTURE B, MEDIUM, completely LOCKED camera on a tripod: GRANDPA_G1 stays on his spot, lowers the slip, looks over at the fox and asks it two words, unsure; from 8.2s his mouth is closed and he waits for the verdict. The fox looks at him and slowly tilts its head to one side; its mouth stays closed. He looks down at the slip again. "
            "Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("0.7-1.8", "GRANDPA_G1", "rehearsed, bravely cheerful, reading", "Hello, Peanut."),
               ("2.3-3.1", "GRANDPA_G1", "light, reading", "I'm fine."),
               ("3.4-4.7", "GRANDPA_G1", "too cheerful, reading", "Everything is fine."),
               ("5.2-5.9", "GRANDPA_G1", "a little too quick", "Goodbye."),
               ("7.3-8.1", "GRANDPA_G1", "unsure, a real question to the fox", "Too long?")],
        final=("Medium: GRANDPA_G1 at screen-left with the small slip lowered in his hand, looking at it, mouth closed; the fox at screen-right sits upright on its chair, its head tilted to one side." + END_HOLD),
        next_open=("the same room on another evening: Grandma's empty rocking chair with the folded blanket big in the picture, the fox with its front paws already on the edge of the seat, GRANDPA_G1 behind it raising one hand."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same ochre plaster wall #B98F5E, dark timber beams, the same black rotary telephone on its small wooden wall shelf and the same small paper calendar above it), on a dark winter evening, warm lamp light #FFC98A. Medium close shot at eye level. "
               "At the left the black telephone on the shelf, its receiver lying on it. Right beside it, a little right of the center, stands " + GRANDPA_S + ", seen from cap to belly, big in the picture. His big round head is in a FRONT three-quarter view, turned only a little to the right: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well "
               "inside the outline of the face with free white space beside each eye. In one simple smooth rounded white hand without separate fingers he holds up ONE small torn slip of cream paper in front of his chest and looks at it, very serious, like a boy at an exam; only the plain empty back of the slip is visible. The front door is not in the picture. He is alone, no fox, nobody else. "
               "No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, the SAME place in the SAME old cottage room on the same dark winter evening as on the attached picture with the telephone (the same ochre plaster wall, the same black telephone on its shelf at the left edge, the same calendar), warm lamp light. The camera has moved back: medium shot at the height of the fox's head. At the left stands " + GRANDPA_S +
                 ", almost full-figure, two smooth rounded white feet on the plank floor, his big round head in a FRONT three-quarter view, turned a little to the right: BOTH black oval eyes, the whole mustache and the small closed mouth well inside the outline of the face. One smooth white hand without separate fingers holds the same small slip of cream paper low in front of his belly, only its plain "
                 "back visible. He looks at the fox, unsure, eyebrows raised. At the right, with a clear strip of floor between them, ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, bushy tail with a cream tip, small notch in the left ear) sits upright on an ordinary straight wooden chair, in side view facing left, looking at him attentively, mouth "
                 "closed. No food, no plates. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 18
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_SEEN,
        two_frames=dict(a="Grandma's rocking chair big in the picture, the fox with its front paws on the seat, GRANDPA_G1 behind at the left with one raised hand", b="closer, the fox lying curled up on the blanket in the rocking chair at the right, GRANDPA_G1 beside the chair at the left, his hand still raised",
                        head="in both shots his head is seen only from the front or in three-quarter view with both eyes visible."),
        time="indoors on a dark blue winter EVENING, warm lamp light and stove glow; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame of each shot. Nobody else enters or leaves; no grandmother, no second fox, no unannounced extra and no duplicate character."),
        state=("The rocking chair beside the stove was Grandma's. She died six years ago, and nobody has sat in it since; the folded blanket on it is hers. Six years ago, at her funeral, was also the last time the grandson was here. Now the fox simply climbs into the chair. His first thought is to chase it away. His second thought is stronger."),
        props=("Grandma's wooden rocking chair #6B4A2E with the folded gray-blue knitted blanket #5D7A99 on its seat; the blanket stays on the seat, the fox lies on top of it. The hands of GRANDPA_G1 are empty. No slip of paper, no plates, no food, no newspaper, no slippers."),
        light=("soft orange stove glow #C9713A from the side as the warm accent on the chair and the fox, weak warm lamp light #FFC98A as the key light on GRANDPA_G1, soft dark brown shadows, low-medium exposure, quiet and tender."),
        staging=("SHOT 1 is a medium-wide shot, the whole chair in the picture. ON SCREEN: Grandma's rocking chair stands big at screen-right, turned three-quarters to screen-left; the FOX stands in front of it, both hind paws on the floor and both front paws already on the edge of the seat, in side view facing right; GRANDPA_G1 stands at screen-left, two steps away, full-figure, "
                 "facing the camera three-quarters toward the chair. SHOT 2 is a medium close shot. ON SCREEN: GRANDPA_G1 at screen-left from cap to belly, close beside the chair, his face three-quarters to the camera, one white hand raised to the height of his chest; the FOX lies curled up on the blanket in the seat of the rocking chair at screen-right, "
                 "head up, looking at him. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left, the chair with the FOX always at screen-right."),
        shots=[
            "SHOT 1 (0.0-4.2s) — MEDIUM-WIDE, the whole rocking chair, PICTURE A, locked camera: the fox climbs with one calm natural jump all the way onto the seat, turns around once on the blanket and lies down, curled up; the chair rocks a little under its weight. GRANDPA_G1 sees it, takes one quick small step toward the chair and raises one open hand to chase it "
            "away. His mouth stays completely closed, nobody speaks. The fox never touches him. Visible: GRANDPA_G1, FOX, the chair.",
            "SHOT 2 (4.2-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE beside the chair, very slow push-in: his hand is still raised; the fox looks up at him from the blanket and does not move. His strict eyebrows soften; the hand stops in the air and then sinks very slowly to his side. Only then he says two gentle words, stops, looks at the chair, and says the rest very quietly. From 9.0s his mouth is closed. The "
            "fox lays its head down on its paws; its mouth stays closed. He does not touch the fox or the chair. Visible: GRANDPA_G1, FOX, the chair.",
        ],
        lines=[("5.4-6.4", "GRANDPA_G1", "very gentle, giving in", "No, stay."),
               ("7.0-8.9", "GRANDPA_G1", "very quiet, tender, he misses her", "It's been cold for six years.")],
        final=("Medium close: GRANDPA_G1 at screen-left, his hands hanging down, looks at the chair with a small sad tender smile, mouth closed; the fox at screen-right lies curled up on the blue blanket in Grandma's rocking chair, its head on its paws." + END_HOLD),
        next_open=("outside in the cold gray morning, seen from high above: the icy snowy yard, GRANDPA_G1 small in the picture with an armful of firewood on the frozen path."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached stove picture (the same ochre plaster walls #B98F5E, plank floor #7B5636, the same black iron stove with a small fire in front of a few gray wall tiles, the same green cabinet, the same wooden rocking chair with the gray-blue knitted blanket), on a dark winter evening, warm lamp light and soft orange stove glow. "
               "Medium-wide shot at eye level. At the right, big in the picture and completely visible, stands the wooden rocking chair, turned a little to the left, the folded gray-blue blanket lying flat on its seat. ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, bushy tail with a cream tip, small notch in the left ear) stands in front of the chair with both hind paws on the floor and "
               "both front paws on the edge of the seat, in side view facing right, about to climb onto it. At the left, two steps behind, stands " + GRANDPA_S + ", full body with two smooth rounded white feet, his big round head in a FRONT three-quarter view, turned a little to the right: BOTH black oval eyes, the whole mustache and the small closed mouth well inside the outline of the face; surprised, "
               "eyebrows raised, both arms still hanging down, simple smooth rounded white hands without separate fingers, empty. A clear strip of floor lies between him and the fox. The straight wooden chair is not in the picture. Only one grandfather, only one fox, nobody else, no food. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, the SAME place by the same rocking chair on the same dark winter evening as on the attached chair picture (the same ochre plaster wall, the same black stove and gray tiles softly out of focus), but the camera has moved CLOSER. Medium close shot. At the right ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small notch in the left ear) lies "
                 "curled up on the gray-blue knitted blanket in the seat of the wooden rocking chair, head up, looking calmly up to the left, mouth closed. At the left, close beside the chair, stands " + GRANDPA_S + ", seen from cap to belly, big in the picture, his big round head in a FRONT three-quarter view, turned a little to the right and tilted down to the fox: BOTH black oval eyes, both bushy "
                 "eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye. One simple smooth rounded white hand without separate fingers is raised in front of his chest, palm toward the fox, as if to chase it away, but he hesitates. He touches neither the fox nor the chair. Only one grandfather, only one fox, nobody else. No text, no letters, no "
                 "numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 19
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=YARD_DAY,
        pair_frames=dict(place="the same small snowy farmyard in front of the same old cottage on the same cold gray morning", a="seen from high above, GRANDPA_G1 with an armful of firewood on the icy path", b="low and close, GRANDPA_G1 sitting in the snow, the fox sitting right beside him",
                         head="HEAD ANGLE: in SHOT 2 the head of GRANDPA_G1 is seen only from the front or in three-quarter view with both eyes visible. His mustache is one wide, flat, combed brush of hair, never a round lump."),
        time="outdoors on a cold gray winter MORNING, soft overcast daylight; no night, no lamps, no sunset, no golden hour.",
        presence=("SHOT 1: GRANDPA_G1 alone in the yard. SHOT 2: GRANDPA_G1 and exactly ONE FOX, which already sits beside him. Nobody else enters or leaves; no second fox, no unannounced extra and no duplicate character."),
        state=("The path to the woodpile is frozen. GRANDPA_G1 slips and sits down in the snow; he is not hurt, but for a moment he cannot get up alone, and nobody is there except the fox. Even now he only thinks of not worrying his family. From this silence the end of the film grows."),
        props=("ONE small armful of the same few short split logs #8A6242: in SHOT 1 in the arms of GRANDPA_G1, then lying in the snow; in SHOT 2 lying in the snow beside him. A narrow path of bare gray ice #BFD0DC between low snow, only one line of footprints. No lantern, no bucket, no tablecloth, no blood, no injury."),
        light=("soft shadowless daylight from the overcast sky, cool and clear, medium exposure; the white figure of GRANDPA_G1 is separated from the snow by a soft blue shadow around him; the fox is the only warm color."),
        staging=("SHOT 1 is a wide shot from HIGH ABOVE, the camera looks steeply down into the yard. ON SCREEN: GRANDPA_G1 small near the center on the icy path, seen from above, his flat cap and his armful of logs clearly visible, the closed front door and the flat stone step of the cottage behind him at the top edge, the woodpile at screen-left. SHOT 2 is a low medium close shot near the snow. ON SCREEN: GRANDPA_G1 sits in the snow at "
                 "screen-left, seen from cap to knees, facing the camera three-quarters; the FOX sits in the snow at screen-right directly beside him, in three-quarter view, its shoulder almost at his arm; the few logs lie in the snow in front of them; behind them the cottage wall softly out of focus. CAMERA AXIS LOCK: GRANDPA_G1 at screen-left, the FOX at screen-right."),
        shots=[
            "SHOT 1 (0.0-3.4s) — WIDE from HIGH ABOVE, PICTURE A, locked camera: GRANDPA_G1 walks three small careful steps with his armful of logs; his feet slide forward on the ice and he sits down softly on the snowy path, a little cloud of snow around him; the logs fall beside him. He stays sitting upright, he is not hurt. His mouth stays closed, nobody speaks. Visible: only GRANDPA_G1 and "
            "the logs.",
            "SHOT 2 (3.4-10.0s) — HARD CUT to PICTURE B, LOW MEDIUM CLOSE, very slow push-in: GRANDPA_G1 sits in the snow and catches his breath; the fox sits right beside him and looks at him calmly, it waits. He looks at the fox, a little embarrassed, and asks it to keep quiet; a short pause; then he adds the reason, tenderly, and gives a small brave smile. From 8.0s his mouth is closed. The fox does not leave, it moves a "
            "little closer until its shoulder gently leans against his arm; its mouth stays closed. He remains sitting. Visible: GRANDPA_G1, FOX, the logs in the snow.",
        ],
        lines=[("4.6-5.8", "GRANDPA_G1", "a little out of breath, embarrassed, confidential", "Don't tell them."),
               ("6.4-7.9", "GRANDPA_G1", "tender, brave, protecting them", "They'd only worry.")],
        final=("Low medium close in the snow: GRANDPA_G1 at screen-left sits in the snow with a small brave smile, mouth closed, eyes shining; the fox at screen-right leans its shoulder against his arm and looks at him; the few logs lie in the snow in front of them." + END_HOLD),
        next_open=("a modern city apartment in the evening: a smartphone lies face up on a dark desk and glows warm, somebody is calling."),
        frame=("16:9 cinematic still, a frozen instant before any motion, outdoors in the SAME small snowy farmyard in front of the SAME old stone-and-timber cottage as on the attached picture of the front door (the same ochre plaster walls #B98F5E with dark timber beams, the same plank door, the same flat stone step, the same firewood pile), but now on a cold gray winter MORNING in soft overcast daylight, no lamps, no warm window light. HIGH-ANGLE wide shot: the camera is high "
               "above the yard and looks steeply down. A narrow path of bare gray ice leads through deep clean snow from the stone step at the top of the picture to the snowy woodpile at the left. Near the center on this path walks " + GRANDPA_S + ", small in the picture, whole body with two smooth rounded white feet, seen from above and from the front, his flat cap and his face with both black eyes and the mustache still readable, carrying ONE small armful of a few short "
               "split logs in both arms, careful, looking at the ice in front of him. A soft blue shadow separates him clearly from the snow. He is alone, no fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, outdoors in the SAME snowy farmyard on the SAME cold gray winter morning as on the attached yard picture, soft overcast daylight. LOW medium close shot, the camera just above the snow. At the left, in the deep snow, SITS " + GRANDPA_S + ", seen from cap to knees, big in the picture, his smooth rounded white legs stretched out a little in front of him, his big round head in a FRONT three-quarter view, turned a little to the "
                 "right: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; a little embarrassed, not hurt. His simple smooth rounded white hands without separate fingers rest in his lap. At the right, directly beside him, sits ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, bushy tail with a cream "
                 "tip, small notch in the left ear), in the snow, looking at his face, mouth closed. The same few short split logs lie in the snow in front of them. Behind them, softly out of focus, the ochre wall, the plank door and the woodpile of the same cottage. Soft blue shadows separate his clean white body from the snow. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no "
                 "watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 20
        cast=["HERO_V1"], voices=["HERO_V1"], loc=APARTMENT, hero_lock=True,
        pair_frames=dict(place="the same dark desk in the same city apartment on the same evening", a="looking down at the glowing smartphone on the desk, seen through the eyes of HERO_V1, the open laptop at the left", b="HERO_V1 sitting at the desk, seen from the other side of the desk, the glowing phone at the left in front of him",
                         head="HERO_V1 is seen only from the front or in three-quarter view with both eyes visible."),
        time="indoors in the big city on a dark winter EVENING, small neutral desk lamp, blurred city lights behind the window; no sunset, no golden hour, no daylight.",
        presence=("SHOT 1: no person, only the desk with the phone, the laptop and the mug. SHOT 2: exactly ONE HERO_V1, alone. The old face on the phone screen is only a still photo and never moves or speaks. Nobody else enters or leaves; no animal, no unannounced extra and no duplicate character."),
        state=("Far away in the city HERO_V1, the grown-up grandson whom GRANDPA_G1 calls Peanut, works late. GRANDPA_G1 has rehearsed his short call and now really calls. HERO_V1 sees who it is. He is not a bad person: he is tired and a little ashamed, and he believes that there will be a tomorrow. Nobody knows yet how few tomorrows are left."),
        props=("ONE black smartphone #15171B lying face up on the desk; its glowing screen shows only ONE small still photo of an old white toy face with a white flat cap and a white mustache on a plain warm orange background, no name, no text, no letters, no numbers, no buttons. The phone vibrates with a low buzzing sound on the wood until HERO_V1 turns it face down. ONE open plain silver laptop without any logo, seen from behind or from the "
               "side, its screen never readable; ONE dark mug. No papers with writing."),
        light=("small neutral desk lamp #E8DCC8 as the key light, the cool glow of the laptop on the white face of HERO_V1, the phone as the only warm light #FFC98A in the picture; when the phone is turned over, this warm light goes out. Dark blue city night behind the window, low-medium exposure."),
        staging=("SHOT 1 is a high-angle close shot straight through the eyes of HERO_V1, looking down at the desk top. ON SCREEN: the glowing phone lies big and upright in the center, its photo readable; at screen-left the keyboard of the open laptop; the dark mug at screen-right; no person, no hand and no arm in SHOT 1. SHOT 2 is a medium close shot from the opposite side of the desk. ON SCREEN: HERO_V1 sits "
                 "behind the desk in the center, seen from the head to the belly, facing the camera; the glowing phone lies on the desk in front of him at screen-left, the open laptop stands at screen-right; behind him is only the dim gray-blue wall of the apartment with one small switched-on lamp, softly out of focus. The camera stands on the side of the window, so the window is not in this picture. CAMERA AXIS LOCK for SHOT 2: the phone stays at screen-left, the laptop at screen-right."),
        shots=[
            "SHOT 1 (0.0-3.6s) — HIGH-ANGLE CLOSE on the desk, PICTURE A, very slow push-in: the phone buzzes in short pulses and creeps a few millimeters on the wood, its warm light trembles; the photo on the screen stays a still photo that never moves. Nobody speaks, no voice is heard from the phone. Visible: only the phone, the laptop, the mug; no hands.",
            "SHOT 2 (3.6-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE across the desk, locked camera: HERO_V1 looks down at the buzzing phone, the warm light lies on his face; he hesitates and says one word, like an excuse to himself; a short pause, then he says the rest, quietly. From 7.4s his mouth is closed. Then he puts one white hand on the phone and slowly turns it face down on the desk; the warm light on his face goes out and the "
            "buzzing stops. He keeps his hand on the phone for a moment and does not look back at the laptop. Visible: HERO_V1, the phone, the laptop.",
        ],
        lines=[("4.7-5.4", "HERO_V1", "tired, quiet, an excuse to himself", "Tomorrow."),
               ("6.0-7.3", "HERO_V1", "softly, a little guilty, he believes it", "I'll call him tomorrow.")],
        final=("Medium close across the desk: HERO_V1 sits in the cool light of the laptop with one white hand on the phone, which lies face down and dark; mouth closed, eyes lowered; the dim empty room behind him." + END_HOLD),
        next_open=("the old cottage at the same moment: extremely close on the black receiver at the side of the white head of GRANDPA_G1, who listens to the long ringing tone; the fox sits beside him."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in a small modern city apartment on a dark winter evening. HIGH-ANGLE close shot through the eyes of somebody who sits at a plain dark wooden desk #4A3A30 and looks down at the desk top. In the center, very big, sharp and UPRIGHT (its top edge points away from the camera), ONE black smartphone lies face up on the wood and glows warmly. Its screen shows only ONE big round photo, upright and "
               "clearly readable, of the old white toy grandfather from the attached character picture (white flat cap, white bushy eyebrows, two black oval eyes, white mustache, small friendly smile) on a plain warm orange background: no name, no text, no letters, no numbers, no buttons, no icons. The warm light of the screen lies on the dark wood around it. At the left, softly out of focus, the keyboard of one open silver laptop. "
               "At the right one dark mug. At the top edge soft blurred city lights in a dark window. Only one phone, no hands, no arms, no person, no papers. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, at the SAME dark desk in the SAME small city apartment on the same evening as on the attached desk picture (the same dark wood, the same silver laptop, the same dark mug, the same glowing black smartphone), but seen from the opposite side of the desk, from the window. Medium close shot across the desk at eye level. In the background only a plain dim gray-blue wall #55636F and one small switched-on lamp, softly out of focus; no window in the picture. Behind the desk, in the center, sits HERO_V1, exactly the plain white toy figure from the attached character picture: enormous perfectly smooth round "
                 "white #FFFFFF head, exactly two small black oval eyes, one small flat closed mouth, small bare white torso, simple smooth rounded white hands without separate fingers; no nose, no ears, no eyebrows, no hair, no hat, no clothes. He is seen from the head to the belly, facing the camera, his head tilted a little down, looking at the phone, tired and a little guilty. At the right the open plain silver laptop without any logo, seen from behind, its cool light on his face. "
                 "At the left in front of him the black smartphone lies face up on the desk and glows warm orange, its light on his cheek. Exactly ONE figure, nobody else, no old man, no animal. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 21
        # 0:00-0:03.6 от Flow не се ползва: там идва дядо със слушалката, раздвижен тук от frames/clip21-local-call.jpg, със сигнал „свободно“
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_QUIET,
        one_frame=("PICTURE LOCK, as important as the characters: the attached picture with GRANDPA_G1 and the fox is the exact opening of this one continuous shot, and the place, the camera side, the chairs and the light stay exactly like that from the first to the last frame. Nothing is redesigned, replaced, moved or added: no new door, window, "
                   "lamp, sign or picture. No text, no letters, no numbers and no character name is ever written anywhere in the picture. HEAD ANGLE: the head of GRANDPA_G1 is always seen from the front or in three-quarter view with both eyes visible; he never turns into a side profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump."),
        time="indoors on a dark blue winter EVENING, warm lamp light and weak stove glow; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame. Nobody else enters or leaves; no second fox, no unannounced extra and no duplicate character."),
        state=("GRANDPA_G1 has rehearsed a very short greeting for his grandson from a small slip of paper. Tonight he waited a long time for an answer, but the grandson, far away in the city, did not answer. Now he sits down opposite the fox. He is hurt, but he would never say so: he defends his grandson, as if the fox had accused him."),
        props=("ONE small torn slip of cream paper #EDE3CF in the hands of GRANDPA_G1; only its plain empty back is visible, no writing is ever visible; he folds it once and keeps it in his closed hand. One ordinary straight wooden chair for him, one for the FOX. No table, no plates, no food, no newspaper, no other object."),
        light=("warm lamp light #FFC98A from the side as the key light on the face of GRANDPA_G1, a weak orange stove glow from the right on the fur of the fox, soft dark brown shadows, low-medium exposure, quiet; the white body of GRANDPA_G1 stays clean white."),
        staging=("One continuous medium shot, the camera stands behind the shoulder of the fox at the height of its head. ON SCREEN: in the foreground at screen-right the back of the head, the two ears and one shoulder of the FOX, which sits upright on its chair with its back to the camera, a little out of focus; opposite it, at screen-left and a little toward the center, "
                 "GRANDPA_G1 sits on an ordinary straight wooden chair, seen from the cap to the knees, facing the camera and the fox, sharp and big in the picture; behind him only the plain ochre plaster wall and the edge of the dark plank door. A clear gap of floor lies between them. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left, the FOX always at screen-right."),
        shots=[
            "SHOT 1, THE ONLY SHOT (0.0-10.0s) — MEDIUM over the shoulder of the fox, one continuous take without any cut, very slow push-in toward his face. 0.0-3.8s: GRANDPA_G1 sits still with lowered eyes, looks at the slip of paper in his hands and slowly folds it once in the middle; his mouth stays completely closed, nobody speaks. 3.8-4.4s: he lifts his face to the fox and puts on a "
            "small brave smile. 4.4-8.6s: he explains it to the fox, first shortly, then with a tiny proud nod, as if it were something good. From 8.6s his mouth is closed; the smile stays a moment too long, then his eyes sink to the folded slip in his closed hand. The fox tilts its head once, slowly, and does not look away; its mouth is never visible. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("4.6-5.4", "GRANDPA_G1", "quick, defending him, a little too light", "He's busy."),
               ("6.1-8.4", "GRANDPA_G1", "proud on the outside, sad underneath, slower", "Important people are always busy.")],
        final=("Medium over the shoulder of the fox: GRANDPA_G1 at screen-left with the folded slip in his closed hand, eyes lowered, a small tired smile, mouth closed; the ears of the fox at screen-right." + END_HOLD),
        next_open=("the front door of the cottage seen from inside, standing wide open into a snowstorm: the fox on the straw mat, completely covered with snow, GRANDPA_G1 holding the door."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same warm ochre plaster wall #B98F5E, dark timber beams, the same dark plank door, plank floor), on a dark winter evening, warm lamp light #FFC98A from the side. NEW CAMERA: over the shoulder of the fox, at the height of its head. In the foreground at the right edge, a little out of focus, "
               "the BACK of the head, two ears and one shoulder of ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, small notch in the left ear), sitting upright on a chair with its back to the camera. Opposite it, at the left and a little toward the center, sharp and big in the picture, sits " + GRANDPA_S + ", on an ordinary straight wooden chair, seen from the cap to the knees, facing the camera. "
               "His big round head is in a FRONT three-quarter view, tilted a little down: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye. With both simple smooth rounded white hands without separate fingers he holds ONE small torn slip of plain empty cream paper in his lap and looks at it, quiet and sad. Behind him ONLY the plain "
               "ochre plaster wall and at the left edge a strip of the dark plank door: nothing hangs on the wall, no shelf, no telephone, no calendar. No table, no plates, no food. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_local=("16:9 cinematic still, a frozen instant before any motion, at the SAME wall in the SAME old cottage room as on the attached picture with the shelf (the same ochre plaster wall, the same black rotary telephone on its small wooden wall shelf, the same small paper calendar above it), on a dark winter evening, warm lamp light from the side. CLOSE shot at eye level: "
                     "at the left, near the edge, the black telephone on its shelf, its coiled cord running to the right. Big at the right of the center stands " + GRANDPA_S + ", seen from the cap to the chest. His big round head is in a FRONT three-quarter view, turned a little to the left: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face. One simple "
                     "smooth rounded white hand holds the ONE black receiver against the far left side of his head, not covering the mouth and not covering the eyes; the other hand holds ONE small torn slip of plain empty cream paper in front of his chest. He listens and waits, hopeful, mouth closed. He is alone, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 22
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_EMPTY_CHAIR,
        two_frames=dict(a="the open front door with the snowstorm outside, the snow-covered fox on the straw mat, GRANDPA_G1 holding the door", b="close and low, GRANDPA_G1 kneeling beside the fox, which is already wrapped in the gray-blue blanket",
                        head="in both shots his head is seen only from the front or in three-quarter view with both eyes visible."),
        time="indoors on a dark blue winter NIGHT, warm lamp light in the room, a snowstorm outside behind the open door; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame of each shot. Nobody else enters or leaves; no grandmother, no second fox, no unannounced extra and no duplicate character."),
        state=("A snowstorm. The fox has come anyway, like every evening. Many years ago his wife scolded the family at this same door with the words \"In the snow?\". Now GRANDPA_G1 scolds the fox with her words and wraps it in her blanket. He does not notice it himself; he is simply happy to have somebody to worry about again."),
        props=("Grandma's gray-blue knitted blanket #5D7A99: in SHOT 1 it hangs ready over the free forearm of GRANDPA_G1 and the rocking chair is empty; in SHOT 2 it lies around the back and the chest of the FOX from the first frame, only its head and front paws look out. The round straw mat #B89B6A on the floor inside the door. A little loose snow on the floor around the mat. No plates, no food, no slip of paper, no slippers, no hat."),
        light=("warm lamp light #FFC98A from inside the room as the key light, the open doorway cold blue #6F8DB3 behind them with fast snowflakes; in SHOT 2 only warm light and a soft orange stove glow on the blanket, low-medium exposure, tender."),
        staging=("SHOT 1 is a medium-wide shot from inside the room toward the front door. ON SCREEN: at screen-left the dark blue open doorway with the driving snow, the plank door swung into the room; GRANDPA_G1 stands in front of the doorway at screen-left, full-figure, one hand on the edge of the door, the blanket over his other forearm, turned three-quarters to the camera and toward the fox; the FOX stands at screen-right "
                 "on the round straw mat inside the room, in side view facing left, all four legs on the mat, white snow on its back, head and tail, looking up at him; behind it the small window and the black stove. A clear strip of floor lies between them. SHOT 2 is a medium close shot near the floor. ON SCREEN: GRANDPA_G1 kneels at screen-left, seen from cap to knees, his face three-quarters to the camera, both hands on the blanket; the FOX sits at screen-right, wrapped in the blanket, "
                 "its head free, looking at him; behind them the closed plank door. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left of the FOX."),
        shots=[
            "SHOT 1 (0.0-4.4s) — MEDIUM-WIDE toward the open front door, PICTURE A, locked camera: the wind drives snowflakes into the room; the fox stands on the mat and shakes itself once from head to tail, a small cloud of snow flies off its fur; GRANDPA_G1 pulls his head back, looks it over from the ears to the paws, raises his bushy eyebrows and scolds it with two short questions, strict and "
            "full of love. The door stays open, he does not move his feet. From 3.9s his mouth is closed. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (4.4-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE near the floor, very slow push-in: the door is closed now, it is quiet; GRANDPA_G1 kneels before the fox and gently tucks the blanket closer around its chest with both hands, like for a small child, and says the rest softly; on the name he stops for a tiny moment, then he smiles. From 8.0s his mouth is closed; one hand stays "
            "on the blanket. The fox sits completely still, looks at him and slowly closes its eyes; its mouth stays closed. Visible: GRANDPA_G1, FOX, the blanket.",
        ],
        lines=[("1.4-2.0", "GRANDPA_G1", "strict, shocked, like a worried grandmother", "No hat?"),
               ("2.7-3.7", "GRANDPA_G1", "strict, rising question, the words of his late wife", "In the snow?"),
               ("5.8-7.8", "GRANDPA_G1", "soft now, tender, fussing", "You'll catch cold, Peanut.")],
        final=("Medium close near the floor: GRANDPA_G1 at screen-left kneels with one hand on the gray-blue blanket, a small happy smile, mouth closed; the fox at screen-right, wrapped up to its chin, its eyes closed." + END_HOLD),
        next_open=("a bright modern kitchen in the city in the evening: DAUGHTER_G3 stands behind the worktop and packs lunch boxes in a hurry."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached door picture (the same warm ochre plaster walls #B98F5E, dark timber beams, the same dark plank front door with iron strap hinges, plank floor, the same round woven straw mat), at night during a snowstorm, warm lamp light #FFC98A in the room. Medium-wide shot from inside toward the front door. "
               "The front door stands wide open into the room at the left; the doorway is dark blue with many fast slanting snowflakes, a little snow has blown onto the floor. Beside the edge of the open door, at the left, stands " + GRANDPA_S + ", full body with two smooth rounded white feet, his big round head in a FRONT three-quarter view, turned a little to the right and tilted down: BOTH black oval eyes, both bushy eyebrows raised, the whole "
               "mustache and the small closed mouth well inside the outline of the face. One simple smooth rounded white hand without separate fingers rests on the edge of the door; over his other forearm hangs one gray-blue knitted blanket #5D7A99. In the middle right, just inside the doorway, on the straw mat, stands ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, dark lower legs, bushy tail with a cream tip, small notch in the "
               "left ear) on all four legs, its head, back and tail thickly covered with fresh white snow, looking up at him, mouth closed. A clear strip of floor between them. The wall beside the door is plain and empty: no shelf, no telephone, no calendar. No plates, no food, no slippers. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, the SAME place at the same front door on the same night as on the attached picture with the open door, but the door is CLOSED now and the camera is CLOSER and very low, near the floor. Medium close shot. At the left kneels " + GRANDPA_S + ", seen from cap to knees, big in the picture, his big round head in a FRONT three-quarter view, turned a little to the right and tilted down to the fox: "
                 "BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye, tender. With both simple smooth rounded white hands without separate fingers he holds the two edges of one gray-blue knitted blanket #5D7A99 together. At the right, inside this blanket, sits ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small "
                 "notch in the left ear), wrapped like a small child: only its head with both ears, a little wet snow on the fur, and the tips of its two dark front paws look out; it looks at his face, mouth closed. Behind them, softly out of focus, the closed dark plank door and the plain ochre wall. Warm light. Only one grandfather, only one fox, nobody else. No shelf, no telephone, no calendar. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 23
        # слушалката на перваза до шишарката се слага тук след Flow (frames/clip23-b-receiver.jpg); в промпта и в кадъра за Flow я няма
        cast=["DAUGHTER_G3", "GRANDPA_G1"], voices=["DAUGHTER_G3", "GRANDPA_G1"], loc=TWO_HOMES,
        pair_frames=dict(place="the same dark winter evening in two different homes: PICTURE A in the city, PICTURE B in the old cottage in the mountains", a="DAUGHTER_G3 in her bright kitchen; SHOT 3 returns to exactly this picture", b="GRANDPA_G1 at the small cottage window with the pinecone on the windowsill",
                         head="DAUGHTER_G3 and GRANDPA_G1 are never in the same picture. HEAD ANGLE: both are seen only from the front or in three-quarter view with both eyes visible. The mustache of GRANDPA_G1 is one wide, flat, combed brush of hair, never a round lump. DAUGHTER_G3 has a smooth empty face like an egg: no nose, no ears, no hair, no eyebrows, no wrinkles."),
        time="indoors on a dark winter EVENING; neutral white kitchen light in the city, one warm lamp in the cottage; no sunset, no golden hour, no daylight.",
        presence=("SHOT 1 and SHOT 3: exactly ONE DAUGHTER_G3, alone in her kitchen. SHOT 2: exactly ONE GRANDPA_G1, alone at his window. They are never together in one picture. No children, no fox, no unannounced extra and no duplicate character."),
        state=("DAUGHTER_G3, the busy daughter of GRANDPA_G1, calls quickly between two tasks. For one second she asks the right question. He answers with the half-truth that everybody likes to hear; the somebody who comes every day is a wild fox. She is relieved and asks nothing more. On his windowsill lies the pinecone that the fox once brought him."),
        props=("PLACE A: ONE slim dark smartphone #1E1E24, held by DAUGHTER_G3 against the side of her head in all her shots, its screen never visible; three open empty lunch boxes, a cutting board with a half-sliced loaf of bread, no knife in her hand. PLACE B: ONE brown pinecone lying still on the windowsill; the hands of GRANDPA_G1 are empty."),
        light=("PLACE A: even neutral kitchen light #EFEDE6, clean and a little cold, medium exposure. PLACE B: one warm lamp #FFC98A from the side as the key light on the face of GRANDPA_G1, cold blue light #6F8DB3 from the window on his cap and shoulder, low exposure. The contrast between the two homes is clear; both white bodies stay clean white."),
        staging=("SHOT 1 and SHOT 3 are the same medium shot across the kitchen worktop. ON SCREEN: DAUGHTER_G3 stands behind the worktop in the center, seen from the head to the belly, facing the camera, the smartphone in her hand at the side of her head at screen-left, her other hand at the lunch boxes; the dark window with city lights at screen-right behind her. SHOT 2 is a medium close shot inside the cottage. ON SCREEN: "
                 "GRANDPA_G1 stands at the center, a little to the right, from cap to belly, facing the camera three-quarters toward screen-left; the small deep window with the wide windowsill is at screen-left beside him, the pinecone lies at the right end of the windowsill, close to his hand; the left half of the windowsill is empty."),
        shots=[
            "SHOT 1 (0.0-3.3s) — MEDIUM across the worktop, PICTURE A, locked camera: DAUGHTER_G3 presses the smartphone to the side of her head and closes one lunch box with the other hand; in the middle of the movement she stops for a moment and asks, really worried for one second. From 2.9s her mouth is closed. Visible: only DAUGHTER_G3.",
            "SHOT 2 (3.3-7.4s) — HARD CUT to PICTURE B, MEDIUM CLOSE at the cottage window, completely LOCKED camera on a tripod; the window, the windowsill and the pinecone never move: GRANDPA_G1 looks at the pinecone, raises his eyebrows, too surprised, and says one short word; then he looks through the glass into the snow and says the rest with a warm small smile, because it is almost true. From 6.9s his mouth is closed. "
            "One hand rests on the windowsill beside the pinecone the whole time. Visible: only GRANDPA_G1.",
            "SHOT 3 (7.4-10.0s) — HARD CUT back to the view of PICTURE A, locked camera: DAUGHTER_G3 lets her shoulders sink, breathes out, relieved, and says it with a quick smile; from 9.3s her mouth is closed and she already looks down at the next lunch box. Visible: only DAUGHTER_G3.",
        ],
        lines=[("0.7-2.8", "DAUGHTER_G3", "quick, then suddenly really worried", "Are you lonely up there, Dad?"),
               ("3.9-4.3", "GRANDPA_G1", "too surprised, almost laughing", "Me?"),
               ("4.9-6.8", "GRANDPA_G1", "warm, proud, looking out into the snow", "Someone comes every day."),
               ("7.7-9.2", "DAUGHTER_G3", "relieved, breathing out, quick", "Oh, good. What a relief.")],
        final=("Medium across the kitchen worktop: DAUGHTER_G3 with the smartphone at the side of her head, a small relieved smile, mouth closed, already looking down at the lunch boxes." + END_HOLD),
        next_open=("outside at the snowy fence of the cottage in the evening: MARTA_G2 seen from behind with a steaming pot in her hands, looking over the yard at the glowing window with two shadows on the curtain."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in the bright kitchen of a modern family apartment in a big city on a dark winter evening, even neutral light. Plain pale gray kitchen cabinets #B9BDBE without handles, a light stone worktop #D8D5CF in the foreground; on it a cutting board with one half-sliced loaf of bread and three open empty blue-gray lunch boxes in a row; at the right behind her one dark window with a few soft blurred city lights. "
               "Medium shot across the worktop at eye level. Behind the worktop, in the center, stands exactly the white toy figure from the attached character picture DAUGHTER_G3: a pure-white #FFFFFF soft-3D figure, giant smooth round head, two small #222222 oval eyes, one small flat closed mouth, small bare white torso, one short white pearl necklace around the neck and nothing else; no nose, no ears, no hair, no eyebrows, no wrinkles, no clothes. She is seen from the "
               "head to the belly, facing the camera, BOTH eyes visible, a little worried. One simple smooth rounded white hand without separate fingers holds ONE slim dark smartphone against the left side of her head, not covering the face; the other hand rests on the lid of a lunch box. She is alone, no children, no knife, nobody else. No text, no letters, no numbers, no logos, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same warm ochre plaster walls #B98F5E, dark timber beams, the same green plaid curtains), on a dark winter evening. Medium close shot at eye level at a small deep window. At the left the window with short green plaid curtains drawn aside, frosted glass, behind it dark blue night with slowly falling snow; below it one wide old "
                 "wooden windowsill. On the right end of the windowsill lies ONE single brown pinecone; the left half of the windowsill is empty. Right beside the window, in the center and a little to the right, stands " + GRANDPA_S + ", seen from cap to belly, big in the picture, his big round head in a FRONT three-quarter view, turned a little to the left: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the "
                 "outline of the face with free white space beside each eye. One simple smooth rounded white hand without separate fingers rests on the windowsill beside the pinecone, his other arm hangs down, empty. He looks at the pinecone with a small smile. Warm lamp light on his face, cold blue light from the window on his cap. The wall behind him is plain and empty: no shelf, no telephone, no calendar. He is alone, no fox, nobody else. No text, no letters, no numbers, no "
                 "watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 24
        cast=["MARTA_G2"], voices=["MARTA_G2"], loc=GATE,
        pair_frames=dict(place="the same open wooden gate in front of the same old cottage on the same dark blue snowy evening", a="from the village path, MARTA_G2 seen from behind with a steaming pot, beyond the gate the yard and the glowing window with two shadows on the curtain", b="from the yard side, the face of MARTA_G2 in the opening of the gate, the broad flat gate post beside her",
                         head="MARTA_G2 has a smooth empty face like an egg inside her white headscarf: two oval eyes and one small kind mouth, no nose, no ears, no hair, no eyebrows, no wrinkles; in SHOT 1 she is seen only from behind; in SHOT 2 her face is seen only from the front or in three-quarter view with both eyes visible, and when she walks away at the end only the smooth white headscarf from behind."),
        time="outdoors on a dark blue snowy winter EVENING, calm light snowfall, the only warm light comes from the one window of the cottage; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE MARTA_G2, already at the gate from the first frame of each shot. Inside the cottage only two soft shadows on the drawn curtain, far away, almost still; nobody ever comes out and nobody opens the door. No other person outside, no fox outside, no unannounced extra and no duplicate character."),
        state=("MARTA_G2 has told the whole village that the grandson comes every day. Tonight she brings GRANDPA_G1 a pot of hot soup, as she did for years, because he was always alone. She sees two shadows on the curtain, thinks that one of them is the grandson, and does not want to be in the way. She means it well. So the lie costs him the only neighbor who used to come in."),
        props=("ONE dull blue enamel soup pot #5F7896 with a closed lid, two small handles and a folded cream cloth under it, a thin wisp of steam at the edge of the lid; in SHOT 1 MARTA_G2 holds it in both hands; in SHOT 2 she holds it first and then sets it down on the broad flat top of the gate post, where it stays. The gate stands open the whole time and never moves; MARTA_G2 never walks through it into the yard. No basket, no lantern, no letter."),
        light=("cool blue evening light #6F8DB3 on the snow, the distant window #FFC46B as the only warm accent; in SHOT 2 its soft warm light lies on the face of MARTA_G2 and on the pot; low exposure, her white body is clearly separated from the snow by a dark blue background."),
        staging=("SHOT 1 is a medium-wide shot from the village path, the camera stands behind MARTA_G2. ON SCREEN: MARTA_G2 stands at screen-left just before the open gate, seen from behind, full-figure, the steaming pot at the height of her belly, its edge and the steam visible beside her; beyond the fence the empty snowy yard and at screen-right in the depth the cottage with the glowing window and the two "
                 "shadows on the curtain. SHOT 2 is a medium close shot from the yard side, looking back at the gate. ON SCREEN: MARTA_G2 stands in the opening of the gate at the center, a little to the right, from the headscarf to the belly, facing the camera; the thick square gate post with its flat snowy top stands at screen-left, one small step away from her, as high as her belly; the open wooden gate leaf is at screen-right behind her; between the post and the gate leaf the dark blue path leads away into the background to the dark forest."),
        shots=[
            "SHOT 1 (0.0-3.8s) — MEDIUM-WIDE from the village path behind her, PICTURE A, very slow push-in toward the window: MARTA_G2 has just arrived; she lifts one foot to walk through the open gate, sees the two shadows on the bright curtain and puts the foot down again. She stands still for a moment and tilts her head a little. Nobody speaks. The two shadows barely move. Visible: MARTA_G2 from behind, the distant window.",
            "SHOT 2 (3.8-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE from the yard side, locked camera: MARTA_G2 looks across the yard toward the window, her face warm and touched; she takes one small step to the gate post at screen-left and sets the pot carefully down on its flat snowy top, lets go of it with both hands, looks to the window again and calls toward the house in a loud whisper. From 6.9s her mouth is closed; she nods once, happy for him, turns around and "
            "walks away from the camera with small steps along the dark path into the background, seen only from behind, smaller and smaller. The pot stays alone in front on the gate post and does not move, thin steam rises, snowflakes fall on its lid. Visible: MARTA_G2, the pot.",
        ],
        lines=[("5.2-6.8", "MARTA_G2", "a loud cheerful whisper, warm, sure she is doing the right thing", "I won't disturb you two!")],
        final=("Medium close at the gate: the blue soup pot stands alone on the snowy gate post at screen-left, a last thin wisp of steam, snowflakes on its lid; far behind it on the dark blue path MARTA_G2, small, seen from behind, walking away." + END_HOLD),
        next_open=("inside the cottage, very close on the paper wall calendar: many small pencil strokes in its empty squares, the white hand of GRANDPA_G1 with a short pencil in front of it."),
        frame=("16:9 cinematic still, a frozen instant before any motion, outdoors on a dark blue snowy winter evening in front of the SAME old stone-and-timber cottage as on the attached picture of the house (the same ochre plaster walls #B98F5E with dark timber beams, the same dark roof with snow, the same plank door), but seen from farther away, from the village path outside the garden fence. Medium-wide shot. In the foreground a low old wooden fence with snow on it, one low wooden gate standing wide open "
               "and beside the opening one thick square gate post with a broad flat snowy top. At the left, at the gate, stands exactly the white toy neighbor from the attached character picture MARTA_G2, seen from BEHIND from the headscarf to the knees: a completely smooth plain white headscarf over her big round head, small bare white body, no hair, no clothes; in front of her belly she carries one dull blue enamel soup pot with a lid, its edge, one handle and a thin wisp of steam visible beside her body. "
               "Beyond the fence the empty snowy yard; at the right in the depth the low cottage: its door is CLOSED, and to the left of the door one window glows warmly, a thin cream curtain is drawn completely across it, and on this bright curtain two soft dark shadows are clearly readable, sitting opposite each other: a big round head with a flat cap, and a smaller head with two pointed tips. Calm light snowfall, dark pine forest. Nobody else outside, no fox outside. No text, no letters, no "
               "numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, at the SAME open wooden gate on the same dark blue snowy evening as on the attached picture of the gate, but seen from the opposite side, from the yard, looking back at the path. Medium close shot at eye level. In the opening between the fence posts, in the center and a little to the right, stands " + MARTA_S + ", seen from the headscarf to the belly, facing the camera, BOTH eyes visible, holding with "
                 "both simple smooth rounded white hands one dull blue enamel soup pot with a closed lid and a folded cream cloth under it, thin steam rising, looking a little past the camera at a bright window that is outside the picture, touched and happy; soft warm window light on her face and on the pot. At the left, close beside her, one thick square wooden gate post with a broad flat top covered by a thin layer of snow, EMPTY, nothing stands on it. Behind her only a dark blue snowy path and the "
                 "dark pine forest; no house, no lights. Calm light snowfall. Only one figure, nobody else, no animal. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 25
        # кръгчето и чертичките се проверяват: ако моливът не оставя следа, рисуват се тук като в клип 12
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=ROOM_QUIET,
        pair_frames=dict(place="the same place at the same wall calendar in the same old cottage room on the same dark winter evening", a="very close over the shoulder of GRANDPA_G1 on the paper calendar with many pencil strokes, his hand with the pencil in front of one empty square", b="his face beside the edge of the calendar, the fox sitting on an ordinary chair behind him at the right",
                         head="HEAD ANGLE: in SHOT 1 GRANDPA_G1 is seen only from behind over his shoulder, a blurred edge of his white cap and his white arm; in SHOT 2 his head is seen only from the front or in three-quarter view with both eyes visible, never in side profile. His mustache is one wide, flat, combed brush of hair, never a round lump."),
        time="indoors on a dark blue winter EVENING, warm lamp light in the room; no sunset, no golden hour, no daylight.",
        presence=("SHOT 1: only GRANDPA_G1, partly, from behind. SHOT 2: exactly ONE GRANDPA_G1 and exactly ONE FOX, which already sits on its chair. Nobody else enters or leaves; no second fox, no unannounced extra and no duplicate character."),
        state=("For weeks GRANDPA_G1 has made one small pencil stroke in the calendar for every evening on which the fox came. Tonight he marks another day: his eightieth birthday. He cannot believe the number himself. For a moment he is a boy again."),
        props=("The paper wall calendar with a small landscape picture on top and a grid of EMPTY squares below, no letters and no numbers anywhere; the first fourteen squares already have one short slanted pencil stroke each, the rest are empty. ONE short wooden pencil in the hand of GRANDPA_G1. In SHOT 2 one ordinary straight wooden chair for the FOX. No plates, no food, no slip of paper."),
        light=("warm lamp light #FFC98A from the side as the key light on the paper and on the face of GRANDPA_G1, soft dark brown shadows, a weak orange stove glow in the background on the fur of the fox, low-medium exposure, cozy."),
        staging=("SHOT 1 is a close shot over his shoulder. ON SCREEN: the calendar fills the center and the right half of the picture, flat to the camera; at screen-left, blurred, the edge of the white cap and the shoulder of GRANDPA_G1; his white hand with the pencil comes from the lower left, its tip at one empty square in the middle of the grid. SHOT 2 is a medium close shot. ON SCREEN: GRANDPA_G1 at the center, a little to the left, "
                 "from cap to chest, the calendar on the wall beside him, whose edge is visible at the left border of the picture; his face three-quarters to the camera, toward screen-right; the FOX sits upright on an ordinary wooden chair at screen-right, a little behind him and softer, looking at him. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left of the FOX."),
        shots=[
            "SHOT 1 (0.0-3.4s) — CLOSE over his shoulder on the calendar, PICTURE A, completely LOCKED camera on a tripod; the calendar and the wall never move: the white hand slowly leads the tip of the pencil once around ONE empty square in the middle of the grid; exactly where the tip moves, a thin gray pencil circle appears and stays; then the hand sinks a little and holds still. Nobody speaks. The old strokes in the other squares "
            "never change. Visible: the calendar, the hand with the pencil, the blurred edge of GRANDPA_G1.",
            "SHOT 2 (3.4-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE beside the calendar, very slow push-in: GRANDPA_G1 still looks at the calendar out of the corner of his eye, shakes his head a little and says the number like a word from a foreign language; then he turns to the fox and asks it; a short pause; his eyes light up, and the last sentence he says quietly, like a boy. From 9.0s his mouth is closed. The fox listens and "
            "tilts its head once; its mouth stays closed. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("3.9-4.6", "GRANDPA_G1", "slowly, tasting the word, amazed", "Eighty."),
               ("5.1-6.3", "GRANDPA_G1", "to the fox, amused, a real question", "Can you believe it?"),
               ("7.0-8.8", "GRANDPA_G1", "quiet, tender, wondering", "I was seven yesterday.")],
        final=("Medium close beside the calendar: GRANDPA_G1 at the center with a small wondering smile, eyes shining, mouth closed; the fox at screen-right on its chair, its head tilted." + END_HOLD),
        next_open=("the same room in bright morning light: GRANDPA_G1 full-figure beside a chair, standing very straight and listening, one hand slowly feeling for the back of the chair."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached calendar picture (the same warm ochre plaster wall #B98F5E, the same paper wall calendar with a small landscape picture on top, a spiral binding and a grid of plain empty squares), on a dark winter evening, warm lamp light #FFC98A from the side. CLOSE shot over the shoulder of the grandfather. The calendar is big and sharp, flat to the camera, in the center and the right "
               "half of the picture. The first fourteen squares of the grid each have one short slanted gray pencil stroke; all the following squares are empty. No numbers and no letters anywhere on the calendar. At the left edge, very close to the camera and blurred, only the edge of a white flat cap, a smooth white cheek and a white shoulder of the white toy grandfather from the attached character picture, seen from behind. From the lower left his simple smooth rounded white hand without separate fingers "
               "holds one short wooden pencil, its tip just in front of one empty square in the middle of the grid, without touching it yet. No shelf, no telephone, nothing else on the wall. No fox, nobody else. No text, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, the SAME place at the same wall calendar in the SAME old cottage room on the same dark winter evening as on the attached calendar picture, but the camera now looks at his face. Medium close shot at eye level. In the center and a little to the left stands " + GRANDPA_S + ", seen from cap to chest, big in the picture, his big round head in a FRONT three-quarter view, turned a little to the right: BOTH black oval eyes, both bushy "
                 "eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; amazed, a small smile. In one simple smooth rounded white hand without separate fingers he holds one short wooden pencil in front of his chest. At the left border of the picture hangs the edge of the same paper calendar on the ochre wall. At the right, one step behind him and a little softer, ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, "
                 "cream chest, small notch in the left ear) sits upright on an ordinary straight wooden chair, turned to the left, looking at him attentively, mouth closed; behind it, softly out of focus, the warm glow of the black stove. No shelf, no telephone, no plates, no food. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 26
        # Flow отказва „дядо с телефон“: SHOT 1 е за гласовете и се сменя тук с раздвижената картинка frames/clip26-local-call.jpg; гласът на дъщерята минава през филтъра от клип 6
        cast=["GRANDPA_G1"], voices=["GRANDPA_G1", "DAUGHTER_G3"], loc=ROOM_DAY,
        pair_frames=dict(place="the same old cottage room on the same bright winter morning", a="GRANDPA_G1 standing very straight beside an ordinary wooden chair, one hand on its seat, listening", b="GRANDPA_G1 full-figure in front of the same chair beside the bright window, about to sit down",
                         head="HEAD ANGLE: his head is seen only from the front or in three-quarter view with both eyes visible, never in side profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump. DAUGHTER_G3 is only a VOICE in this clip: she is never visible."),
        time="indoors on a clear cold winter MORNING, bright soft snow light from the window; no sunset, no golden hour, no night.",
        presence=("exactly ONE GRANDPA_G1, alone in the room from the first to the last frame. DAUGHTER_G3 is heard only, from outside the picture; she never appears. No fox, no unannounced extra and no duplicate character."),
        state=("In a few days GRANDPA_G1 will be eighty. For six years nobody has come. This morning his daughter tells him the news he has stopped hoping for: they are all coming for his birthday, even his grandson, whom he calls Peanut. It is the first real joy in this story, so big that his knees go weak."),
        props=("ONE ordinary old straight wooden chair #6B4A2E, the same one in both shots, always standing on the floor. The hands of GRANDPA_G1 are empty. No table in front of him, no plates, no paper, no pencil."),
        light=("bright soft window light #DCE8F2 as the key light on his face, warm ochre bounce from the walls, soft light-brown shadows, medium exposure: the brightest and happiest light of the story so far; his white body stays clean white."),
        staging=("SHOT 1 is a medium shot at eye level. ON SCREEN: GRANDPA_G1 stands at the center, a little to the right, from cap to knees, his face three-quarters to the camera, toward screen-left; the wooden chair stands at screen-right close beside him, one of his hands rests on its seat, his other hand lies flat on his chest; behind him the plain ochre wall and the dark plank door. SHOT 2 is a medium-wide "
                 "shot from the front, low, at the height of the chair. ON SCREEN: GRANDPA_G1 full-figure at the center directly in front of the chair, facing the camera, one hand behind him on the edge of the seat; the bright frosted window at screen-left behind him, the plain ochre wall at screen-right."),
        shots=[
            "SHOT 1 (0.0-6.8s) — MEDIUM, PICTURE A, very slow push-in toward his face: GRANDPA_G1 listens to the voice of his daughter, very straight, like a schoolboy at an exam, his mouth closed while she speaks; his eyebrows rise slowly; he asks, almost without voice; a tiny pause; then he asks the one question that matters. When he hears the answer, he forgets to breathe and stands completely still. From 5.1s his "
            "mouth is closed. Visible: only GRANDPA_G1.",
            "SHOT 2 (6.8-10.0s) — HARD CUT to PICTURE B, MEDIUM-WIDE from the front, locked camera: his knees go weak; GRANDPA_G1 feels for the seat with one hand and slowly sits down on the chair, lays both hands on his knees, looks straight ahead into the light, and a slow, wide, unbelieving smile grows under his mustache. His mouth stays closed, nobody speaks. The chair never moves. Visible: only GRANDPA_G1.",
        ],
        lines=[("0.5-2.0", "DAUGHTER_G3", "only a voice, bright, excited, hurried", "We're all coming, Dad."),
               ("2.9-3.7", "GRANDPA_G1", "almost without voice, does not dare to believe it", "All of you?"),
               ("4.2-5.0", "GRANDPA_G1", "very quiet, hopeful, like a child", "Peanut too?"),
               ("5.6-6.5", "DAUGHTER_G3", "only a voice, warm, smiling", "Peanut too.")],
        final=("Medium-wide from the front: GRANDPA_G1 sits on the wooden chair in the bright window light, both hands on his knees, a wide unbelieving smile, mouth closed." + END_HOLD),
        next_open=("the same cottage room the same afternoon, a wide shot in soft daylight: GRANDPA_G1 stands alone beside his long wooden table with exactly four chairs."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same warm ochre plaster walls #B98F5E, dark timber beams, the same dark plank door), but on a clear winter MORNING: bright soft cool snow light from a window outside the picture at the left, no lamp, no fire glow. Medium shot at eye level. In the center and a little to the right stands " + GRANDPA_S + ", seen from cap to knees, very straight, like a "
               "schoolboy at an exam, his big round head in a FRONT three-quarter view, turned a little to the left: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; hopeful, listening. One simple smooth rounded white hand without separate fingers rests on the backrest of ONE ordinary straight wooden chair, which stands close beside him at the right; his other hand lies flat on his chest. Behind him only the plain ochre wall and a part of the dark plank door: no shelf, no telephone, no calendar. "
               "He is alone, no fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same warm ochre plaster walls #B98F5E, dark timber beams, plank floor, the same small deep window with green plaid curtains), on the same clear winter MORNING, bright soft cool snow light from the window. Medium-wide shot from the front, low, at the height of a chair seat. In the center ONE ordinary straight wooden chair, its front toward the camera. "
                 "Directly in front of the chair stands " + GRANDPA_S + ", full body with two smooth rounded white feet on the floor, facing the camera, his knees a little bent, about to sit down, one simple smooth rounded white hand without separate fingers feels for the edge of the seat behind him, the other lies on his chest. His big round head is seen from the FRONT: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; overwhelmed, moved. At the left behind him the small bright frosted window, at the right the plain ochre wall. "
                 "No shelf, no telephone, no calendar, no table, no lamp. He is alone, no fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_local=("16:9 cinematic still, a frozen instant before any motion, at the SAME wall in the SAME old cottage room as on the attached picture with the shelf (the same ochre plaster wall, the same black rotary telephone on its small wooden wall shelf, the same paper calendar above it, the same dark plank door), but on a clear winter MORNING: bright soft cool snow light from the right side, no lamp, no fire glow. Medium shot at eye level, a little farther away than on the attached picture: "
                     "at the left the black telephone on its shelf, its coiled cord running to the right. In the center and a little to the right stands " + GRANDPA_S + ", seen from cap to knees, very straight, like a schoolboy at an exam. He looks almost straight into the camera, his face seen from the front: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye. One simple smooth rounded white hand holds the ONE black receiver against the far left side of his head, not covering the mouth and not covering the "
                     "eyes; his other hand rests on the backrest of ONE ordinary straight wooden chair, which stands close beside him at the right, the same chair and the same soft morning light as on the attached morning picture. He listens, eyebrows raised, hopeful, mouth closed. The squares of the calendar are plain and empty, no letters, no numbers. He is alone, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 27
        # без Марта (Ralitsa, 29.12.2026: „не я искам Марта изобщо, тя си стои в магазина“); до масата има четири стола за семейството, петият, който той носи, е за лисицата (Ralitsa: „нека са 4 стола и дядото да носи 5я“, „трябва ти нов начален кадър с 4 стола първо“)
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=FIFTH_CHAIR,
        one_frame=("PICTURE LOCK, as important as the characters: three of the attached pictures are the exact openings of the three shots; all three show the same winter day. PICTURE A (GRANDPA_G1 alone in his room by daylight, the table with EXACTLY FOUR light brown chairs, beside the table an empty place on the floor) is the starting frame and the exact look of SHOT 1. "
                   "PICTURE B (GRANDPA_G1 alone on the snowy village street, a dark chair upside down on his head) is the exact look of the opening of SHOT 2. PICTURE C (the same room from the same camera position in the evening, the dark chair now stands in the empty place and the FOX sits on it) is the exact look of the opening of SHOT 3. "
                   "At every cut the clip jumps straight to the next picture, with the same camera position, the same place, the same places of everybody and the same light. The dark chair and the FOX are NOT in SHOT 1. Nothing is redesigned, replaced, moved or added: no new door, window, lamp, sign or picture. No text, no letters, no numbers and no character name is ever written anywhere in the picture. "
                   "HEAD ANGLE: his head is seen only from the front or in three-quarter view with both eyes visible, never in side profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump."),
        time="SHOT 1 indoors on a gray-blue winter AFTERNOON, soft cool window light; SHOT 2 outdoors on the same AFTERNOON, soft overcast light, a few slow snowflakes; SHOT 3 indoors on the same dark winter EVENING, warm lamp light and stove glow; no sunset, no golden hour.",
        presence=("SHOT 1: exactly ONE GRANDPA_G1, completely alone; no fox. SHOT 2: exactly ONE GRANDPA_G1, completely alone in the street; no fox, no other person. SHOT 3: exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame of the shot. No woman, no unannounced extra and no duplicate character."),
        state=("This very morning GRANDPA_G1 had to sit down when his daughter told him the great news: the whole family is coming for his eightieth birthday, even his grandson. The same afternoon he counts the chairs at his table: four, exactly enough for the family. But somebody is still missing a place. So he carries a fifth chair home through the snow, on his head. "
               "Only in the evening we see who it is for: the only one who came to him every evening, the fox, whom he calls Peanut."),
        props=("EXACTLY FOUR light brown wooden chairs at the table, two in front and two behind, in SHOT 1 and SHOT 3; their number never changes, they never move and nobody sits on them. Exactly ONE old straight dark brown wooden chair #4E3A2C, the fifth: it is NOT in SHOT 1. SHOT 2: it lies upside down on the head of GRANDPA_G1 the whole time: its flat seat rests on the top of his white flat cap, its four legs point straight up to the sky; he holds it with both raised hands. "
               "SHOT 3: the same dark chair stands upright on the floor at the left end of the table and does not move; the fox sits on its seat the whole shot. No plates, no food, no paper, no bag."),
        light=("SHOT 1: soft cool daylight #C9D6E2 from the window and from the front side, a weak orange stove glow, the lamp is off; he is clean bright white and clearly separated from the dark door behind him. SHOT 2: soft overcast daylight #C9D6E2 from above, blue snow shadows, the dark timber houses behind his head. "
               "SHOT 3: warm lamp light #FFC98A from the front side, a weak orange stove glow on the fur of the fox, dark blue night in the window; he stays clean bright white."),
        staging=("SHOT 1 is a wide shot in the room at eye level. ON SCREEN: GRANDPA_G1 at screen-left, full-figure, his face to the camera, arms relaxed; beside him, a little left of the center, the empty place on the floor; the table with exactly four light brown chairs in the right half. SHOT 2 is a medium-wide shot from the front at eye level, down the middle of the street. ON SCREEN: GRANDPA_G1 a little to screen-left of the center, full-figure, facing the camera, the chair upside down on his head; "
                 "the green shop front behind him at screen-left, the empty snowy street at screen-right. SHOT 3 is the same wide shot as SHOT 1. ON SCREEN: GRANDPA_G1 at screen-left, full-figure, his face to the camera, his hand on the backrest of the dark chair; the FOX close beside him, a little left of the center, on the seat of this chair, upright, its head turned toward him; the table with exactly four lighter chairs in the right half."),
        shots=[
            "SHOT 1 (0.0-3.3s) — WIDE, PICTURE A, locked camera: GRANDPA_G1 looks over his table, lifts one hand toward the four chairs and nods, proud, everybody has a seat. His mouth is closed from 2.2s. Then his eyes go down to the empty place on the floor beside him, his eyebrows lift: he has an idea. Visible: GRANDPA_G1, the table with four chairs.",
            "SHOT 2 (3.3-6.2s) — HARD CUT to PICTURE B, MEDIUM-WIDE from the front, the camera moves slowly backward in front of him at walking speed: GRANDPA_G1 walks toward us through the snow with small careful steps, alone; the chair on his cap sways a tiny bit and stays there; he beams and calls his great news into the completely empty street. His mouth is closed from 5.3s. Visible: GRANDPA_G1, one chair.",
            "SHOT 3 (6.2-10.0s) — HARD CUT to PICTURE C, WIDE, the same camera position as SHOT 1, locked: the empty place is taken. GRANDPA_G1 turns his face a little to the fox, soft, and pats the backrest of the dark chair twice with his hand. The FOX sits still on the seat, looks up at him, its ears go up, the tip of its tail moves once. His face keeps both eyes visible the whole time; his mouth closes at 8.8s. "
            "In the last second he only smiles at the fox. The fox never speaks. Visible: GRANDPA_G1, FOX, the dark chair, the table with four lighter chairs.",
        ],
        lines=[("0.9-2.1", "GRANDPA_G1", "proud, counting", "Four for the family."),
               ("4.0-5.2", "GRANDPA_G1", "calling, bursting with joy", "They're all coming!"),
               ("7.1-8.7", "GRANDPA_G1", "soft, tender, like giving a present", "And this one is yours, Peanut.")],
        final=("Wide in the warm evening room: GRANDPA_G1 at screen-left, his hand on the backrest of the dark chair, mouth closed, a tender smile; the FOX sits upright on this chair and looks up at him." + END_HOLD),
        next_open=("inside a warm dark oven, looking out through the wide glass window of its door: a cake rises in the foreground, behind the glass the faces of GRANDPA_G1 and the fox, side by side, lit orange."),
        frame=("16:9 cinematic still, a frozen instant before any motion. The SAME old cottage room as on the attached picture, with exactly the same walls, beams, door, window, black stove, gray tiles, green cabinet, plank floor and the same long wooden table, but EARLIER THE SAME DAY: a gray-blue winter afternoon, soft cool daylight from the window, snow behind the glass, the lamp is off, a small fire in the stove. "
               "At the table stand EXACTLY FOUR light brown wooden chairs, the same four chairs in the same places as on the attached picture, each completely visible from the backrest to the legs: two in front of the table, two behind it. The dark brown chair and the fox are NOT there: at the left short end of the table there is only empty wooden floor, a clearly visible empty place where one more chair would fit. At the left behind this empty place stands "
               + GRANDPA_S + ", full body with two smooth rounded white feet, both arms relaxed at his sides. His face is seen from the front: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; proud, happy, a small closed smile. Exactly one figure and exactly four chairs, nobody else, no animal. No plates, no food, no phone, no text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, outdoors in the snowy main street of a small old mountain village on a gray-blue overcast winter afternoon, dark timber houses with ochre plaster and snowy roofs close on both sides, at the left in the middle distance the SAME small sage-green wooden shop front as on the attached shop picture. No signs. Medium-wide shot from the front at eye level. One white toy figure walks ALONE toward the camera through the snow, a little to the left of the center: "
               + GRANDPA_S + ", full body with two smooth rounded white feet, facing the camera, his head seen from the FRONT: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye, proud and happy. On top of his flat cap lies ONE old straight dark brown wooden chair UPSIDE DOWN: its flat seat rests on the cap, its four legs point straight up; he holds it with both raised simple smooth rounded white hands without separate fingers. "
               "Behind him only the empty snowy street with a few footprints. Exactly one figure and exactly one chair, nobody else, no animal. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_c=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached dinner picture (the same warm ochre plaster walls, the same wooden table, the same black stove with gray tiles, the same green cabinet, the same warm lamp above the table), on a dark blue winter evening. Wide shot at eye level. In the left half of the picture stands ONE old dark brown wooden chair, exactly the chair that the grandfather carries on his head on the attached street picture, now standing upright on the floor beside the table. "
                 "On its seat sits ONE real wild fox exactly as on the attached fox picture (orange fur, cream chest, small notch in the left ear), upright, very well-behaved, its head turned to the left, looking up at the grandfather. Close beside the chair at the left stands " + GRANDPA_S + ", full body with two smooth rounded white feet, one simple smooth rounded white hand rests on the top of the backrest of the dark chair, the other arm hangs down. He looks almost straight into the camera, his face seen from the front: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; proud and tender, a small closed smile. "
                 "In the right half stands the whole long wooden table, and at it EXACTLY FOUR lighter brown wooden chairs, each completely visible: two in front of the table, two behind it; the table is empty. A clear gap between his head and the head of the fox. Exactly one figure and one fox, nobody else, no woman. No phone, no plates, no text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 28
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=OVEN,
        pair_frames=dict(place="the same dark kitchen corner of the old cottage on the same winter evening", a="from INSIDE the glowing oven, past the rising cake, through the wide glass window in the oven door at the faces of GRANDPA_G1 and the fox", b="GRANDPA_G1 and the fox side by side on the floor in front of the glowing oven",
                         head="HEAD ANGLE: his head is seen only from the front or in three-quarter view with both eyes visible, never in side profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump."),
        time="indoors on a dark winter EVENING, the only light is the orange glow of the oven; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame of each shot, always side by side. Nobody else enters or leaves; no second fox, no reflection that looks like another character, no unannounced extra and no duplicate character."),
        state=("The evening before the birthday. GRANDPA_G1 bakes his own birthday cake and watches it through the glass together with the fox. He once told the neighbor a small lie: that his grandson comes every day. Now he explains to the fox why he is so happy: tomorrow the lie will become true."),
        props=("ONE round golden cake in ONE round dark baking tin, inside the oven the whole time; the oven door with its wide glass window stays closed the whole time and nobody touches it. The hands of GRANDPA_G1 are empty. No plates, no candle, no knife, no spoon in his hand, no slip of paper."),
        light=("only the orange oven glow #FF9A4A as the key light on both faces, very dark warm brown shadows #2B1D15 around them, low exposure, very cozy; the white face of GRANDPA_G1 is lit orange from the front but stays readable as white."),
        staging=("SHOT 1 is a close shot from INSIDE the oven. ON SCREEN: the round cake in its tin fills the lower third of the picture, dark oven walls are a soft black frame; behind the glass, close together, the big round face of GRANDPA_G1 at screen-left and the face of the FOX at screen-right, both looking in at the cake. SHOT 2 is a medium close shot at floor level beside the oven. ON SCREEN: at the left border the glowing oven window; "
                 "GRANDPA_G1 sits on the floor at the center, full-figure, his hands on his knees, his face three-quarters to the camera; the FOX sits upright right beside him at screen-right, its tail around its paws, looking at him. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left of the FOX."),
        shots=[
            "SHOT 1 (0.0-3.6s) — CLOSE from inside the oven, PICTURE A, locked camera: the cake slowly rises a little and its top turns golden; behind the glass GRANDPA_G1 and the fox watch it, completely fascinated, like two children in front of a shop window; the fox tilts its head once, GRANDPA_G1 raises his eyebrows. Both mouths stay closed, nobody speaks. Visible: the cake, the faces of GRANDPA_G1 and FOX behind the glass.",
            "SHOT 2 (3.6-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE at floor level, very slow push-in: GRANDPA_G1 still looks at the glow, then tilts his head a little toward the fox and tells it his secret joy in a half-whisper, his face stays three-quarters to the camera with both eyes visible the whole time; a short pause, the smile becomes smaller and very honest; then he says the second sentence, relieved. From 8.7s his mouth is closed and he looks back into the glow. The fox watches him calmly, its mouth stays closed. "
            "Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("4.6-6.1", "GRANDPA_G1", "half-whisper, happy like a child before a holiday", "Tomorrow he'll really come."),
               ("7.0-8.5", "GRANDPA_G1", "quiet, honest, relieved", "Then it won't be a lie.")],
        final=("Medium close at floor level: GRANDPA_G1 and the fox sit side by side in the orange glow of the oven, he smiles quietly, mouth closed; the fox at screen-right looks at him." + END_HOLD),
        next_open=("the main room later that evening: GRANDPA_G1 in the foreground at screen-left, listening; behind him at screen-right the fox sleeps curled up on Grandma's rocking chair."),
        frame=("16:9 cinematic still, a frozen instant before any motion. UNUSUAL CAMERA: the camera is INSIDE a warm old oven and looks out through the small rectangular glass window of its closed door into a dark cottage kitchen in the evening. In the foreground, in the lower third, ONE round golden cake in ONE round dark baking tin, softly lit orange. The dark inner walls of the oven and the frame of the door form a soft black border. Behind the clear glass, close together, two faces look in at the cake: "
               "at the left " + GRANDPA_S + ", only his head and shoulders visible, his big round head seen from the FRONT: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; fascinated like a child. At the right, cheek to cheek with a small gap, the head of ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream cheeks, small notch in the left ear), looking at the cake, mouth closed. Both are lit by the warm orange glow #FF9A4A, behind them the dark room. No hands on the glass. Only one grandfather, only one fox, nobody else. No text, no "
               "letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, in the dark kitchen corner of the SAME old cottage room as on the attached room picture (the same warm ochre plaster walls #B98F5E, gray wall tiles, the same green kitchen cabinet, plank floor), on a dark winter evening; the only light is the orange glow of an oven. Medium close shot at floor level. At the left border ONE old black cast-iron kitchen oven, low on the floor, with one wide rectangular glass window with rounded corners in its closed door, glowing orange, a golden cake "
                 "behind the glass. In front of it on the plank floor, in the center and a little to the left, sits " + GRANDPA_S + ", seen from cap to feet, big in the picture, his simple smooth rounded white hands without separate fingers around his knees, his big round head in a FRONT three-quarter view, turned a little to the right: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; quietly happy. Right beside him at the right, with a small gap, sits ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small notch in "
                 "the left ear), upright, its bushy tail with the cream tip around its paws, looking at him, mouth closed. No lamp, no shelf, no telephone, no calendar, no plates. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 29
        # както в 26: SHOT 1 е за гласовете и се сменя тук с раздвижената картинка frames/clip29-local-call.jpg (същата сцена със слушалка)
        cast=["GRANDPA_G1", "FOX"], voices=["DAUGHTER_G3", "GRANDPA_G1"], loc=ROOM_QUIET,
        pair_frames=dict(place="the same old cottage room on the same dark winter evening", a="GRANDPA_G1 big in the foreground, listening; behind him the fox sleeps curled up on Grandma's rocking chair", b="past the fox on the rocking chair in the foreground at GRANDPA_G1, who stands in the room with hanging arms",
                         head="HEAD ANGLE: his head is seen only from the front or in three-quarter view with both eyes visible, never in side profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump. DAUGHTER_G3 is only a VOICE in this clip: she is never visible."),
        time="indoors on a dark blue winter EVENING, warm lamp light and a soft stove glow; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame of each shot. DAUGHTER_G3 is heard only, from outside the picture; she never appears. Nobody else enters or leaves; no second fox, no child, no unannounced extra and no duplicate character."),
        state=("The evening before the birthday, the cake is ready. His daughter asks for one small thing: no animals in the house, because her little girl Lily is afraid of them. She means it well and knows nothing about the fox. GRANDPA_G1 says yes at once, as always. Then he understands whom he will have to send away: the only one who came to him every evening."),
        props=("Grandma's wooden rocking chair with the folded gray-blue knitted blanket #5D7A99 on its seat; the FOX lies on this blanket the whole time. The rocking chair stands still. The hands of GRANDPA_G1 are empty. No plates, no food, no slip of paper, no pencil."),
        light=("warm lamp light #FFC98A from the side as the key light on his face, a weak orange stove glow on the fur of the fox and the blanket, dark blue night in the window, soft dark brown shadows; in SHOT 2 a little darker and quieter, low exposure."),
        staging=("SHOT 1 is a medium close shot at eye level. ON SCREEN: GRANDPA_G1 stands big in the foreground at screen-left, from cap to belly, his face straight to the camera, both arms hanging down; behind him in the depth at screen-right, smaller and a little softer, Grandma's rocking chair beside the black stove with the FOX curled up asleep on the blanket. SHOT 2 is a medium shot from beside the rocking chair, at the height of its seat. "
                 "ON SCREEN: the FOX lies on the blanket in the foreground at screen-right, its head on its front paws; GRANDPA_G1 stands three steps away at screen-left, full-figure from cap to feet, his body and face to the camera, both arms hanging down; behind him the dark plank door and the plain ochre wall. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left of the FOX."),
        shots=[
            "SHOT 1 (0.0-7.0s) — MEDIUM CLOSE, PICTURE A, very slow push-in toward his face: GRANDPA_G1 listens to the voice of his daughter with a happy smile, his mouth closed while she speaks; at the first sentence his smile freezes, at the second his eyebrows sink; he answers too quickly and too lightly, like a child caught at something, one word, one more word, then three. The fox behind him sleeps and does not move. From 6.8s "
            "his mouth is closed. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (7.0-10.0s) — HARD CUT to PICTURE B, MEDIUM past the fox, completely LOCKED camera: silence; the fox opens its eyes, raises its head from its paws and looks at him, calm and trusting; GRANDPA_G1 slowly tilts his head a little down toward it, his face stays to the camera with both eyes visible, and his shoulders sink; he does not smile any more. His mouth stays closed, nobody speaks. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("0.4-2.1", "DAUGHTER_G3", "only a voice, hurried, casual, between two tasks", "No animals in the house, Dad."),
               ("2.5-3.5", "DAUGHTER_G3", "only a voice, half apologetic", "Lily's terrified."),
               ("4.3-4.9", "GRANDPA_G1", "caught, much too light", "Animals?"),
               ("5.3-5.6", "GRANDPA_G1", "quick", "No."),
               ("5.9-6.7", "GRANDPA_G1", "quieter, the smile already gone from the voice", "Of course not.")],
        final=("Medium past the fox at screen-right, its head raised, looking at him; GRANDPA_G1 at screen-left with hanging arms and sunken shoulders looks at the fox, sad, mouth closed." + END_HOLD),
        next_open=("outdoors on the gray morning of the birthday, a strict side view of the low wooden garden gate: GRANDPA_G1 at the left inside the yard, the fox at the right outside in the snow."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same warm ochre plaster walls #B98F5E, dark timber beams, the same black stove with gray tiles, the same wooden rocking chair), on a dark winter evening, warm lamp light #FFC98A from the side. Medium close shot at eye level. Big in the foreground at the left stands " + GRANDPA_S + ", seen from cap to chest, his big round head in a FRONT three-quarter view, turned a little to "
               "the left: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; listening, his smile just frozen. Both arms hang down, no hands in the picture. Behind him in the depth at the right, clearly visible and only a little softer, the wooden rocking chair beside the black stove with a small orange fire; on its seat, on a gray-blue knitted blanket #5D7A99, ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream tail tip, small notch in the left ear) lies curled up asleep, its eyes closed. A wide clear gap between his head and "
               "the fox. The wall behind him is plain and empty: no shelf, no telephone, no calendar. Only one grandfather, only one fox, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, a REVERSE camera angle in the SAME old cottage room on the same dark winter evening as on the attached picture. The camera is low, close beside the armrest of the wooden rocking chair, and looks across the sleeping place into the room. In the foreground the lower right half of the picture is filled by ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small notch in the left ear), very big, close and sharp, lying on the gray-blue knitted blanket #5D7A99 on the seat of the rocking chair, its head on its front paws, eyes half open, its face to the camera. "
                 "Three steps behind the chair, in the depth at the left, smaller than the fox, stands " + GRANDPA_S + ", with his white flat cap on his head, his whole figure from cap to feet, both arms with simple smooth rounded white hands without separate fingers hanging down, empty. He looks almost straight into the camera, his face seen from the front: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye; sad, shoulders sunken. Behind him only the plain ochre plaster wall with one dark timber beam and a part of the dark plank door: no stove, no shelf, no telephone, no calendar, no window. Warm low light from the side. "
                 "Only one grandfather, only one fox, only one rocking chair, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_local=("16:9 cinematic still, a frozen instant before any motion, the SAME camera, the SAME old cottage room, the SAME warm evening light and the SAME fox asleep on the wooden rocking chair at the right as on the attached picture with the fox. Big in the foreground at the left stands " + GRANDPA_S + ", with his white flat cap on his head, his face seen from the front, he looks straight into the camera: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face with free white space beside each eye. "
                     "With one simple smooth rounded white hand without separate fingers he holds the ONE black receiver against the far left side of his head in the same way as on the attached picture with the shelf, not covering the mouth and not covering the eyes, its black coiled cord runs down and out of the picture at the left; his other arm hangs down. He listens, calm, mouth closed. No shelf, no calendar. Only one grandfather, only one fox. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 30
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=GATE_DAY,
        pair_frames=dict(place="the same low garden gate of the old cottage on the same gray winter morning", a="from the side, along the fence: GRANDPA_G1 at screen-left inside the yard with one hand on the gate, the fox at screen-right outside on the path", b="from outside, low behind the head of the fox, over the closed gate at the face of GRANDPA_G1",
                         head="HEAD ANGLE: his head is seen only from the front or in three-quarter view with both eyes visible, never in side profile: he cannot look at the fox, so his face is turned away from it, toward the camera. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump."),
        time="outdoors on a cold gray overcast winter MORNING, flat soft daylight, a few slow snowflakes; no sun, no sunset, no golden hour, no lamp light.",
        presence=("exactly ONE GRANDPA_G1 and exactly ONE FOX, both already in the picture from the first frame of each shot. The gate is always between them: GRANDPA_G1 stays inside the yard, the FOX stays outside on the path. Nobody else enters or leaves; no second fox, no unannounced extra and no duplicate character."),
        state=("The morning of his eightieth birthday. The whole family is coming today and his daughter has asked for one thing: no animals in the house. So GRANDPA_G1 has to send away the only one who came to him every evening of this winter, the fox he calls Peanut. The fox does not understand. It is the hardest thing he has done in years, and he is ashamed."),
        props=("ONE low wooden garden gate in the low wooden fence, chest-high for GRANDPA_G1, half open at the start; he slowly pushes it shut in SHOT 1 and it stays shut until the end. One hand of GRANDPA_G1 lies on the top board of the gate the whole time, the other hand hangs down. No food, no parcel, no stick, no lantern. He never touches the fox, never throws anything and never steps toward it."),
        light=("flat gray winter daylight from above #C4CED8, soft blue shadows on the snow #A9BCCB, low contrast, quiet and cold; the white figure stands out clearly against the ochre cottage, the dark forest and the brown gate, the orange fur of the fox is the only warm color in the picture."),
        staging=("SHOT 1 is a medium-wide shot at the height of the gate, the camera stands beside the fence and looks along it. ON SCREEN: the wooden gate in the middle of the picture like a border between two worlds; GRANDPA_G1 stands at screen-left inside the yard, seen from cap to feet, one hand on the top board of the gate, behind him at the left border the cottage with its porch; the FOX sits at screen-right outside in the snow, one step from the gate, looking up at him. SHOT 2 is a medium close shot from outside, low behind the fox. "
                 "ON SCREEN: the back of the head and the two ears of the FOX, soft and dark, in the lower right corner; behind the closed gate, in the center and a little to the left, very big, GRANDPA_G1 from cap to chest, his face to the camera, one hand on the top of the gate; behind him the front of the cottage, its plank door under the small gabled porch to the right of his head. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-left of the FOX, the gate always between them."),
        shots=[
            "SHOT 1 (0.0-4.6s) — MEDIUM-WIDE from the side, PICTURE A, completely LOCKED camera: GRANDPA_G1 slowly pushes the gate shut between himself and the fox, his face turned away from it toward the camera; he speaks as if it were nothing, two words, then two more. The gate touches the post with a small wooden sound and stays shut. The fox does not move away; it only tilts its head and keeps looking at him. From 3.6s his mouth is closed. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (4.6-10.0s) — HARD CUT to PICTURE B, MEDIUM CLOSE past the ears of the fox, extremely slow push-in on his face: he says one loud short word and is frightened by it himself; silence; the ears of the fox slowly sink, it stays where it is; his shoulders sink too, his face stays to the camera with both eyes visible and he looks down past the fox; then he begs in a whisper. From 8.7s his mouth is closed and nothing moves except the snowflakes. Visible: GRANDPA_G1, the back of the head of the FOX.",
        ],
        lines=[("0.8-1.6", "GRANDPA_G1", "much too light, as if it were nothing", "Not today."),
               ("2.6-3.3", "GRANDPA_G1", "softer, a little uncertain", "Go on."),
               ("5.4-5.8", "GRANDPA_G1", "one loud short word, frightened by it himself, not angry", "Go!"),
               ("7.5-8.6", "GRANDPA_G1", "a whisper, begging, almost breaking", "Please, Peanut.")],
        final=("Medium close over the closed gate: GRANDPA_G1 with sunken shoulders, one hand on the gate, looks down past the fox, mouth closed; the two lowered ears of the fox in the lower right corner." + END_HOLD),
        next_open=("late in the same afternoon, from outside through the small cottage window: GRANDPA_G1 behind the glass, one hand holding the thin curtain aside, looking out."),
        frame=("16:9 cinematic still, a frozen instant before any motion, outdoors at the garden fence of a small old mountain farmyard on a cold gray overcast winter morning after snowfall. THE FENCE DIVIDES THE PICTURE INTO TWO HALVES: it starts at the bottom center, close to the camera, and runs straight away into the depth; everything on its left side is the yard, everything on its right side is the world outside. In the middle of the picture ONE low wooden garden gate of rough brown boards #5C4634 between two thick square wooden posts with snow on top, half open. At the far left, behind the grandfather, the front of the old cottage: ochre plaster, dark timber beams, stone base, the closed brown plank door under a small gabled wooden porch roof with snow, a dark unlit window. "
               "At the LEFT of the gate, inside the yard, stands " + GRANDPA_S + ", seen from cap to feet, big in the picture, one simple smooth rounded white hand without separate fingers on the top board of the gate, the other arm hanging down. He LOOKS STRAIGHT INTO THE CAMERA, away from the fox, his face is seen from the front, one eye left and one eye right of the middle of the face: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face; ashamed, his smile is gone. "
               "At the RIGHT of the gate, outside on the snowy path, one step from the gate, sits ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest, small notch in the left ear), upright, its bushy tail around its paws, looking up at him, calm and trusting, mouth closed. A wide clear gap between them. Behind the fox and in the depth the close dark pine forest #33413F. A few slow snowflakes. No house number, no sign, no lantern, no vehicle. "
               "Only one grandfather, only one fox, only one gate, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, the SAME low wooden garden gate on the same cold gray winter morning as on the attached picture, but now the camera stands OUTSIDE on the path, low, close behind the head of the fox, and looks over the gate toward the cottage; medium close shot. In the lower right corner, big and softly out of focus, only the back of the head and the two pointed ears of ONE real wild fox (orange fur #D9712B), seen from behind. Across the lower part of the picture the closed wooden gate of rough brown boards with a little snow on its top board. "
                 "Behind the gate, in the center and a little to the left, stands " + GRANDPA_S + ", seen from cap to chest, very big and sharp, his head more than half as high as the picture, one simple smooth rounded white hand without separate fingers on the top board of the gate. His face is seen from the front, one eye left and one eye right of the middle of the face: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face; his head is bent a little, his eyelids are half lowered, he looks down past the fox, he is very sorry. "
                 "Behind him, softly out of focus and rather dark, the old stone-and-timber cottage with warm ochre walls #B98F5E, dark timber beams and the closed dark-brown plank door under a small gabled wooden porch roof with snow. Flat gray daylight, a few snowflakes. Only one grandfather, only one fox, only one gate, nobody else. No sign, no lantern, no text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 31
        cast=["GRANDPA_G1", "FOX"], voices=["GRANDPA_G1"], loc=HILL_VIEW,
        pair_frames=dict(place="the same small cottage window late on the same winter afternoon", a="from OUTSIDE through the glass at GRANDPA_G1, who stands inside and holds the thin curtain aside", b="from INSIDE through the same window at the white slope outside, where the fox sits small and orange in the snow before the dark forest",
                         head="HEAD ANGLE: his head is seen only from the front or in three-quarter view with both eyes visible, never in side profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump."),
        time="late winter AFTERNOON at blue dusk: cold blue light outside, a small warm lamp light inside; no sun, no sunset, no golden hour.",
        presence=("SHOT 1: exactly ONE GRANDPA_G1 behind the glass, nobody else. SHOT 2: exactly ONE FOX outside in the snow, nobody else; GRANDPA_G1 is not visible in SHOT 2. No second fox, no reflection that looks like another character, no unannounced extra and no duplicate character."),
        state=("The afternoon of the birthday. The gate is shut and GRANDPA_G1 waits for his guests. But the fox has not gone: all day long it has been sitting on the white slope in front of the house, looking at his window. He has looked through the curtain again and again. He cannot bear it, and he does not call it back."),
        props=("the small window with its old dark wooden frame, frost in the corners of the glass and ONE thin cream curtain #E4DAC6; in SHOT 1 one hand of GRANDPA_G1 holds the curtain a little aside, the other hand is not visible. Outside untouched snow with ONE short line of small fox tracks from the fence to the fox; new tracks appear only under its paws. No lantern, no car, no other animal."),
        light=("SHOT 1: cold blue dusk #6F8DB3 on the outside wall and the snowy window ledge, soft warm lamp light #FFC98A inside behind him, his white face clearly readable against the darker room; SHOT 2: blue dusk over the snow #8FA8BF, the forest almost black #14202E, the fox a small warm orange point #D9712B, the only warm color."),
        staging=("SHOT 1 is a medium close shot from outside at eye level, straight at the window. ON SCREEN: the dark wooden window frame fills the picture, its one thin vertical bar is at the right third; behind the glass, in the center and a little to the left, GRANDPA_G1 from cap to belly, his face to the camera, one hand holding the curtain at screen-right; far behind him at screen-left the small glow of the stove. SHOT 2 is a wide view from inside through the same window. ON SCREEN: the cream curtain at the left border, the dark window frame around the glass; behind the glass a low snowy fence, the wide white slope and the dark forest edge above it; "
                 "the FOX sits small in the snow a little right of the center, facing the house."),
        shots=[
            "SHOT 1 (0.0-4.6s) — MEDIUM CLOSE from outside through the glass, PICTURE A, very slow push-in: GRANDPA_G1 looks out past the camera at something far away; he holds it for two seconds without moving, only his breath makes a small mist on the glass; then he says one quiet sentence, his voice is clearly heard. His head sinks a little; the curtain slips a hand's width out of his hand. From 3.9s his mouth is closed. Visible: GRANDPA_G1.",
            "SHOT 2 (4.6-10.0s) — HARD CUT to PICTURE B, WIDE through the window, completely LOCKED camera: the fox sits motionless in the snow and looks straight at the house for almost two seconds; then it stands up, turns around and walks slowly, step by step on its four legs, up the slope toward the dark forest; it stops once and looks back over its shoulder; then it walks on between the first trees and is hardly to be seen any more. Only slow snowflakes keep moving. Nobody speaks. Visible: FOX.",
        ],
        lines=[("2.0-3.8", "GRANDPA_G1", "very quiet, pleading, guilty", "Don't look at me like that.")],
        final=("Wide through the window: the empty white slope in the blue dusk with one single line of small tracks up to the dark forest; at its edge the last small orange point of the fox between the trees." + END_HOLD),
        next_open=("evening in the main room, straight from the front across the laid birthday table: five empty plates, one cake with one burning candle, behind it GRANDPA_G1 alone."),
        frame=("16:9 cinematic still, a frozen instant before any motion, OUTDOORS close in front of the small window of the SAME old mountain cottage as on the attached window picture, late on a winter afternoon in cold blue dusk. The camera looks straight from outside through the window. The old dark wooden window frame with snow on the ledge fills the picture, ONE thin vertical bar only at its right third, frost only in the corners of the glass, around it a little of the warm ochre plaster wall #B98F5E in blue shadow. Behind the clear glass, inside the dim room with a small warm lamp light, in the center and a little to the left stands " + GRANDPA_S + ", seen from cap to chest, big in the picture. "
               "With one simple smooth rounded white hand without separate fingers he holds ONE thin cream curtain a little aside at the right. He looks out, almost straight into the camera, his face is seen from the front, one eye left and one eye right of the middle of the face: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face; no window bar crosses his face; guilty and sad. Behind him only the dim room, softly out of focus, with the small orange glow of the iron stove far at the left: no table, no fox, no telephone, no calendar. "
               "Only one grandfather, nobody else, no animal. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, a wide quiet winter landscape seen from INSIDE a small old cottage through its window, late on a winter afternoon in cold blue dusk. At the left border and along the lower border the dark, softly out of focus old wooden window frame and the edge of ONE thin cream curtain. Behind the clear glass a wide, gently rising, completely white snowy slope, a low wooden fence #5C4634 near the bottom, and above the slope the dark edge of a pine forest #14202E under a gray-blue sky. "
                 "In the snow, a little right of the center, small in the wide landscape but clearly recognizable, sits ONE real wild fox exactly as on the attached fox picture (orange fur #D9712B, cream chest), upright, its bushy tail around its paws, looking straight at the window. One single short line of small paw prints leads from the fence to it; toward the forest the snow is untouched. A few slow snowflakes. The fox is the only warm color in the picture. No people, no white figure, no house, no light, no car, no other animal. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 32
        cast=["GRANDPA_G1"], voices=["GRANDPA_G1"], loc=BIRTHDAY,
        pair_frames=dict(place="the same old cottage on the same winter evening", a="straight from the front across the laid birthday table with five empty plates, one cake and one candle at GRANDPA_G1, who sits alone behind it", b="from outside at the open front door: GRANDPA_G1 stands in the doorway, the warm room behind him",
                         head="HEAD ANGLE: his head is seen only from the front or in three-quarter view with both eyes visible, never in side profile. His mustache is one wide, flat, combed brush of hair in every frame, never a round lump. The CAR is never visible: only its moving white light and the sound of its engine."),
        time="a dark blue winter EVENING; indoors one warm lamp and one candle, outdoors night and falling snow; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE GRANDPA_G1, alone, already in the picture from the first frame of each shot. Nobody else enters or leaves: no guests, no driver, no fox, no unannounced extra and no duplicate character. All other chairs stay empty."),
        state=("The evening of his eightieth birthday. Everything is ready: five plates, the cake he baked himself, one candle. He has been sitting very straight at the table since the afternoon. The fox is gone, he sent it away for his guests. Then a car comes up the village road."),
        props=("the long wooden table with FIVE empty cream plates #E9DFCF, ONE round golden cake on a plain plate in the middle and exactly ONE thin white burning candle in the cake; simple wooden chairs, all empty except the one GRANDPA_G1 sits on in SHOT 1; at the left end of the table the empty dark brown fifth chair; behind him the closed plank door, at screen-right the small window, the rocking chair and the iron stove with a weak glow. The front door is closed in SHOT 1 and already wide open from the first frame of SHOT 2. The hands of GRANDPA_G1 are empty."),
        light=("SHOT 1: one small warm lamp #FFC98A above the table and the candle flame, dark corners; at 1.6s a cold white beam of car headlights #E6EEF5 comes through the window and glides once across the wall and over his face from screen-right to screen-left. SHOT 2: he stands in the doorway with the warm room behind him; the same cold white light brightens his face from the front, glides on and is gone at 7.0s, then only the blue night light is left on his face."),
        staging=("SHOT 1 is a medium-wide shot at table height, straight from the front. ON SCREEN: the laid table fills the lower third, the cake with the candle in the middle, the five empty plates around it; behind the table in the center sits GRANDPA_G1, his face to the camera, both hands on the table edge; empty chairs at both sides of him, the dark fifth chair at the left border; behind him the plank door in the ochre wall, at the right the small dark window and the stove. SHOT 2 is a medium shot from outside in front of the house, at eye level. "
                 "ON SCREEN: the open doorway in the middle; GRANDPA_G1 stands on the stone threshold in the center, from cap to feet, his face to the camera, both arms hanging down; at both sides the dark door frame and the ochre-and-stone front of the house; behind him, small and warm, at screen-left of him the table with the burning candle; snow falls between him and the camera."),
        shots=[
            "SHOT 1 (0.0-4.2s) — MEDIUM-WIDE across the table, PICTURE A, locked camera: GRANDPA_G1 sits completely still and very straight, like a child who has been told to be good; the candle flickers. The hum of a car comes nearer, the cold white beam of its headlights glides once over the wall and over his face. He lifts his head, a wide unbelieving smile, and he cries out two words while he pushes himself up from the chair with both hands. From 3.7s his mouth is closed. Visible: GRANDPA_G1.",
            "SHOT 2 (4.2-10.0s) — HARD CUT to PICTURE B, MEDIUM from outside, extremely slow push-in on his face: he already stands in the open doorway in the falling snow, his whole face bright in the white light, beaming, and begins the same sentence again; the light slides off his face, the hum of the car becomes quieter and is gone; the sentence stays unfinished in his open mouth, then the mouth closes. The smile does not fall at once: it stays there a moment longer, forgotten, and only then goes out. He keeps looking down the empty road. Visible: GRANDPA_G1.",
        ],
        lines=[("2.6-3.5", "GRANDPA_G1", "bursting with joy, like a child", "They're here!"),
               ("5.2-5.9", "GRANDPA_G1", "overjoyed, breaks off in the middle of the sentence", "They're...")],
        final=("Medium from outside: GRANDPA_G1 alone in the open doorway in blue night light, mouth closed, the smile gone, looking down the road; far behind him the small candle flame above five empty plates; snow falls." + END_HOLD),
        next_open=("a little later the same evening: GRANDPA_G1 stands at screen-right in the main room, listening; behind him at screen-left the laid table with the candle, already burned halfway down."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture (the same warm ochre plaster walls #B98F5E, dark timber beams, the same light brown wooden chairs, the same long wooden table), on a dark winter evening, one small warm lamp above the table. Medium-wide shot at table height, straight from the front across the long side of the table. The table fills the lower third of the picture: in the middle ONE round golden cake on a plain plate with exactly ONE thin white burning candle, around it exactly FIVE empty cream plates #E9DFCF: two at the left, two at the right, one in front of him behind the cake; nothing else on the table. "
               "Behind the table, exactly in the center, sits " + GRANDPA_S + ", seen from cap to belly, very straight, both simple smooth rounded white hands without separate fingers side by side on the edge of the table. He LOOKS STRAIGHT INTO THE CAMERA over the candle, his face is seen from the front, one eye left and one eye right of the middle of the face: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face; the candle does not cover his face; hopeful, a tiny polite smile. "
               "At his left TWO and at his right TWO empty light brown wooden chairs at the table; at the left border of the picture, at the short end of the table, ONE empty dark brown chair #4E3A2C. Behind him the ochre wall with dark beams and, at the right, one small deep window with dark blue night. No telephone, no calendar, no fox, no presents, no balloons, no food except the cake. Only one grandfather, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, OUTDOORS in the dark snowy yard in front of the SAME old cottage as on the attached house picture (the same stone-and-timber front with warm ochre plaster #B98F5E, dark timber beams, the same plank door with iron hinges, one flat stone step), on a dark blue winter night with falling snow. Medium shot at eye level, straight at the front door, which stands wide open. In the doorway, exactly in the center, stands " + GRANDPA_S + ", seen from cap to feet, big in the picture, both arms with simple smooth rounded white hands without separate fingers hanging down. "
                 "He LOOKS STRAIGHT INTO THE CAMERA, his face is seen from the front, one eye left and one eye right of the middle of the face: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small smiling closed mouth lie well inside the outline of the face; beaming with joy. A cold white light from the front, like the headlights of a car that is not in the picture, shines on his face and on the falling snow. Behind him, through the open door, small, warm and softly out of focus, the room with the long wooden table, a round cake with ONE burning candle and empty chairs. "
                 "No car, no guests, no fox, no lantern. Only one grandfather, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 33
        # слушалката до ухото на дядо се добавя тук след Flow (както в 26 и 29); в думите за него няма телефон
        cast=["GRANDPA_G1", "DAUGHTER_G3"], voices=["DAUGHTER_G3", "GRANDPA_G1"], loc=BAD_ROAD,
        one_frame=("PICTURE LOCK, as important as the characters: two of the attached pictures show the two places of this clip, far away from each other, on the same evening. PICTURE A (GRANDPA_G1 at screen-right in the old cottage room, behind him the laid table with the candle) is the starting frame and the exact look of SHOT 1 and of SHOT 3. PICTURE B (DAUGHTER_G3 at screen-left at the big window of her city apartment, behind the glass a dry, lamp-lit street) is the exact look of SHOT 2. At every cut the clip jumps straight to the picture, with the same camera position, the same place and the same light. "
                   "Nothing is redesigned, replaced, moved or added: no new door, window, lamp, sign or picture. No text, no letters, no numbers and no character name is ever written anywhere in the picture. The two never stand in the same room. HEAD ANGLE: the head of GRANDPA_G1 is seen only from the front or in three-quarter view with both eyes visible, never in side profile; his mustache is one wide, flat, combed brush of hair in every frame. DAUGHTER_G3 has a smooth empty white face with only two plain solid dark oval eyes and one small flat mouth: no eyebrows, no lashes, no hair, no nose, no ears."),
        time="a dark winter EVENING in both places: warm lamp and candle light in the cottage, cool neutral light in the city apartment, night outside; no sunset, no golden hour, no daylight.",
        presence=("SHOT 1 and SHOT 3: exactly ONE GRANDPA_G1, alone in the cottage. SHOT 2: exactly ONE DAUGHTER_G3, alone in her apartment. They are never in the same picture. Nobody else enters or leaves: no husband, no child, no fox, no people in the street, no reflection of her in the window glass, no unannounced extra and no duplicate character."),
        state=("The evening of the birthday. The car drove past. Now his daughter tells him that they are not coming. She says the road is bad. It is not true: the street behind her is dry, without one single snowflake. She is ashamed. GRANDPA_G1 believes her, and he only worries that she might be driving in such weather."),
        props=("PLACE A: the laid table in the background with five empty plates, the cake and exactly ONE burning candle, burned halfway down; the hands of GRANDPA_G1 are empty, both arms hang down. PLACE B: DAUGHTER_G3 holds ONE plain dark smartphone at the screen-left side of her head the whole time; her other hand lies on ONE small present in plain gray-blue paper with a plain cream ribbon, which stands on the windowsill beside her and stays there. No car keys, no coat, no suitcase."),
        light=("PLACE A: warm low lamp light #FFC98A from the side and the small candle flame behind him, dark brown shadows, quiet. PLACE B: cool neutral room light #E8E6E0 on her, behind the glass the dry dark asphalt #3A3F45 under pale street lamps #E8D9B5; the white figures always stand out clearly against darker colors."),
        staging=("SHOT 1 and SHOT 3 are the same medium close shot at eye level. ON SCREEN: GRANDPA_G1 stands big in the foreground at screen-right, from cap to belly, his face to the camera, both arms hanging down; behind him in the depth at screen-left, smaller and softer, the laid table with the burning candle and the empty chairs. SHOT 2 is a medium shot at eye level. ON SCREEN: DAUGHTER_G3 stands at screen-left, from head to hips, her face to the camera, the smartphone at the screen-left side of her head, her other hand on the present on the windowsill; "
                 "at screen-right the big window with the dry, empty, lamp-lit street. CAMERA AXIS LOCK: GRANDPA_G1 always at screen-right, DAUGHTER_G3 always at screen-left."),
        shots=[
            "SHOT 1 (0.0-3.0s) — MEDIUM CLOSE, PICTURE A, locked camera: GRANDPA_G1 listens with raised eyebrows and a tiny hopeful smile, his mouth closed; the voice of his daughter is heard from far away, one sentence; the hope leaves his face very slowly. Visible: GRANDPA_G1.",
            "SHOT 2 (3.0-6.2s) — HARD CUT to PICTURE B, MEDIUM, locked camera: DAUGHTER_G3 speaks into the smartphone, quickly, two words, then one more; she does not look out of the window; behind her the street is completely dry, no snow on the ground, no snowflake in the air. Her hand slides slowly down from the present. From 5.5s her mouth is closed. Visible: DAUGHTER_G3.",
            "SHOT 3 (6.2-10.0s) — HARD CUT back to PICTURE A, MEDIUM CLOSE, extremely slow push-in: a short silence; GRANDPA_G1 nods, puts on a small brave smile for her and answers warmly, two words, then two more, worried only about her. From 9.0s his mouth is closed; the smile stays one moment longer and then goes out; behind him the candle burns. Visible: GRANDPA_G1.",
        ],
        lines=[("0.6-2.1", "DAUGHTER_G3", "only a voice in this shot, a little too quick, ashamed", "The road is bad, Dad."),
               ("3.5-4.3", "DAUGHTER_G3", "hurried, avoiding", "Next week."),
               ("4.7-5.3", "DAUGHTER_G3", "softer, apologetic", "Promise."),
               ("7.0-7.7", "GRANDPA_G1", "warm at once, to make it easy for her", "Of course."),
               ("8.1-9.0", "GRANDPA_G1", "sincerely worried about her", "Drive safely.")],
        final=("Medium close: GRANDPA_G1 at screen-right, mouth closed, the brave smile just gone, looking at nothing; behind him at screen-left the laid table with five empty plates and the candle, burned halfway down." + END_HOLD),
        next_open=("a little later the same evening, close from the front: GRANDPA_G1 in the middle of the picture before the dark plank door, listening with new hope."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached picture with the laid birthday table (the same warm ochre plaster walls #B98F5E, dark timber beams, the same table, the same cake), on the same dark winter evening, but the camera stands at another place. Medium close shot at eye level. Big in the foreground at the RIGHT stands " + GRANDPA_S + ", seen from cap to belly, both arms with simple smooth rounded white hands without separate fingers hanging down, empty. "
               "He LOOKS STRAIGHT INTO THE CAMERA, his face is seen from the front, one eye left and one eye right of the middle of the face: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face; listening, a tiny hopeful smile with closed mouth. Behind him in the depth at the LEFT, smaller and only a little softer, the long wooden table with exactly FIVE empty cream plates, ONE round golden cake with exactly ONE white burning candle, burned halfway down, and empty light brown wooden chairs; behind it the plain ochre wall with dark timber beams. A wide clear gap between his head and the candle. "
               "No telephone, no shelf, no calendar, no fox, no window. Only one grandfather, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, in a modern tidy family apartment in a big city on a winter evening. Medium shot at eye level. At the LEFT, from head to hips, stands DAUGHTER_G3, the white toy woman exactly as on the attached character picture: " + LOOK + ", one short white pearl necklace around the neck, no eyebrows, no lashes, no hair, no nose, no ears. Her face is seen from the front, one eye left and one eye right of the middle of the face, small closed mouth, uneasy and ashamed. With one simple smooth rounded white hand without separate fingers she holds ONE plain dark smartphone flat against the left side of her head; "
                 "her other hand lies on ONE small present in plain gray-blue paper #7F9BB0 with a plain cream ribbon, which stands on a wide pale windowsill beside her. At the RIGHT one very big clear window. Behind the glass, clearly visible, an empty city street at night from the first floor: completely DRY dark asphalt #3A3F45, dry sidewalks, pale street lamps, bare trees, dark house fronts with a few lit windows. No snow anywhere, no snowflake, no wet road, no puddles, no cars, no people; no reflection of anybody in the glass. Plain pale gray wall #B9BDBE behind her, cool neutral light. "
                 "Only one woman, nobody else. No text, no letters, no numbers, no signs, no watermarks. " + FRAME_END),
    ),
    dict(  # -------------------------------------------------------- 34
        # слушалката, сигналът и щракването на машината се добавят тук след Flow; във втората сцена не се чува какво говори (чува се чак в 48)
        cast=["GRANDPA_G1"], voices=["GRANDPA_G1"], loc=MACHINE,
        pair_frames=dict(place="the same old cottage room on the same dark winter evening", a="close from the front: GRANDPA_G1 in the middle of the picture before the dark plank door, listening", b="low beside the uncut cake with the short candle on the corner of the laid table, looking at the back of GRANDPA_G1, who stands alone at the dark wall and has turned away from us",
                         head="HEAD ANGLE: in SHOT 1 his head is seen only from the front with both eyes visible, never in side profile; his mustache is one wide, flat, combed brush of hair in every frame, never a round lump. In SHOT 2 he is seen only from behind: the white flat cap, the smooth white back of the head and the smooth back; he does not turn around."),
        time="indoors on a dark winter EVENING, one weak warm lamp and one short candle; no sunset, no golden hour, no daylight.",
        presence=("exactly ONE GRANDPA_G1, alone, already in the picture from the first frame of each shot. Nobody else enters or leaves: no grandson, no fox, no unannounced extra and no duplicate character. The grandson does not answer and is never visible."),
        state=("The evening of the birthday, later. His daughter is not coming. There is still one left: Peanut, his grandson. GRANDPA_G1 tries to reach him and for one second he thinks that the boy has answered. But it is only a machine that records messages. He turns away, so that nobody sees his face, and says something very quietly. We do not hear what. We will hear it much later."),
        props=("the laid table with the uncut cake and exactly ONE candle, burned down short, with a small flame; only one corner of the table is in SHOT 2, with exactly THREE of the five empty plates and ONE empty chair, no more appear. The hands of GRANDPA_G1 are empty; in SHOT 2 both arms are in front of his body and completely hidden by it. No slip of paper, no pencil, no presents."),
        light=("SHOT 1: weak warm lamp light #FFC98A from the side on his face, the dark door behind him. SHOT 2: almost dark; the small candle flame #FFB866 in the foreground is the brightest point, he stands at the edge of its light, still clearly readable as white against the dark wall; low exposure, very quiet."),
        staging=("SHOT 1 is a close shot at eye level. ON SCREEN: GRANDPA_G1 in the center, from cap to belly, his face straight to the camera, both arms hanging down, behind him only the closed dark plank door and a strip of ochre wall at both sides. SHOT 2 is a wide shot, low, just above the table top. ON SCREEN: at screen-left the corner of the table with the uncut cake, its short burning candle, three empty plates and one empty chair behind it; at screen-right, a few steps behind the table, full-figure from cap to feet, GRANDPA_G1 stands close to the dark wall with his back to the camera."),
        shots=[
            "SHOT 1 (0.0-5.2s) — CLOSE from the front, PICTURE A, locked camera: GRANDPA_G1 listens and waits, he hardly breathes; then his whole face lights up and he asks his question, full of joy; he waits for the answer with a slightly open smile; the smile slowly goes out; he understands; a small word, then three more, politely, as if he had disturbed someone. From 4.7s his mouth is closed. Visible: GRANDPA_G1.",
            "SHOT 2 (5.2-10.0s) — HARD CUT to PICTURE B, WIDE, low beside the cake, completely LOCKED camera: GRANDPA_G1 stands alone at the wall with his back to us; slowly his head bends forward and his shoulders sink; they move only a little, as if he were speaking very quietly to someone; no word and no voice is heard. The candle flame flickers and becomes smaller. He does not turn around. Visible: GRANDPA_G1 from behind.",
        ],
        lines=[("0.9-2.1", "GRANDPA_G1", "suddenly full of joy", "Is that you, Peanut?"),
               ("3.0-3.3", "GRANDPA_G1", "small, the joy already gone", "Oh."),
               ("3.6-4.6", "GRANDPA_G1", "polite, to himself", "It's the machine.")],
        final=("Wide and low beside the laid table: the short candle in the uncut cake and three empty plates at screen-left, GRANDPA_G1 at screen-right with his back to us, his head bent; silence." + END_HOLD),
        next_open=("very close at the candle on the uncut cake, the five empty plates softly behind it, behind them the face of GRANDPA_G1."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached room picture, on a dark winter evening, weak warm lamp light from the side. Close shot at eye level. Exactly in the center stands " + GRANDPA_S + ", seen from cap to belly, very big in the picture, both arms hanging down. He LOOKS STRAIGHT INTO THE CAMERA, his face is seen from the front, one eye left and one eye right of the middle of the face: BOTH black oval eyes, both bushy eyebrows, the whole mustache and the small closed mouth lie well inside the outline of the face; "
               "he listens and holds his breath, full of hope. Behind him, softly out of focus, only the old dark-brown plank door with iron hinges and a strip of the warm ochre plaster wall #B98F5E at both sides. No telephone, no shelf, no calendar, no window, no lamp, no table, no fox. Only one grandfather, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
        frame_b=("16:9 cinematic still, a frozen instant before any motion, inside the SAME old cottage room as on the attached picture with the laid birthday table (the same table, the same cake, the same warm ochre plaster walls #B98F5E, dark timber beams), much later on the same evening, almost dark. The camera is very low and close beside the cake at one corner of the table, so that only this corner is in the picture. At the LEFT, big and sharp, the wooden table corner with ONE round golden uncut cake and in it exactly ONE white candle that has burned down short, with a small flame, the brightest light in the picture; around the cake exactly THREE empty cream plates; behind the table exactly ONE empty light brown wooden chair. At the RIGHT, a few steps behind the table, full-figure from cap to feet, stands " + GRANDPA_S.replace(", small #222222 mouth", "") + ", seen EXACTLY FROM BEHIND: only the back of the white flat cap, the smooth empty white back of the round head with a short patch of combed white hair strands under the cap at both sides, and the back of his body, one completely smooth white rounded surface; two short legs, no face visible; his shoulders hang, both arms are in front of his body and completely hidden by it. He stands alone, close in front of a plain dark ochre wall. No telephone, no shelf, no calendar, no window, no lamp, no fox. Only one grandfather, nobody else. No text, no letters, no numbers, no watermarks. " + FRAME_END),
    ),
]

# ---------------------------------------------------------------- персонажите във Flow (0 кредита)
BODY = ("Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the "
        "same height and scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body "
        "and same proportions in every view, with only this one white marker: {m}. Relaxed neutral pose, arms at the sides, plain light-grey "
        "background, soft even light. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back "
        "of the head. No clothes other than the marker, no props, no text, no labels, no watermark.")
PORTRAIT = ("Exactly the same pure-white soft-3D character as on the attached reference picture, same giant round head, small torso, two mitten "
            "hands, short legs, tiny #222222 oval eyes and flat #222222 mouth. {m} Full body, front view, relaxed neutral pose, plain "
            "light-grey background, soft even light. Nothing else worn or added, no text, no watermark.")
BODY_ELDER = ("Character turnaround sheet of exactly the same very old, kind character as the reference portrait. One row of four full-body standing "
              "views at the same height and scale, left to right: front, three-quarter, side profile, back. In every view the same giant round head, "
              "the same smooth matte #FFFFFF body and proportions, the same aged face and the same features: {m}. Slightly rounded old back, relaxed "
              "neutral pose, arms at the sides, plain light-grey background, soft side light. The body from behind is completely smooth: no tail, no "
              "bump, no seam, no folds, no extra limb, no face on the back of the head. No clothes, no props, no text, no labels, no watermark.")
BODY_PLAIN = (BODY.replace(", with only this one white marker: {m}.", ". He has no marker, no hat, no hair and no accessory.")
              .replace("No clothes other than the marker", "No clothes"))
SHEETS = [  # id, глас във Flow, първи ден, portrait, body
    ("GRANDPA_G1", "Enceladus", 1,
     'Redesign this character so that anyone sees at first glance that he is a very old, very kind grandfather of about eighty. Keep the same species: pure-white #FFFFFF matte soft-3D figure, giant round head, small body, two mitten hands, short legs, two small #222222 oval eyes, no nose, no ears, and keep his white flat cap. Add a clearly aged face, everything sculpted in the same pure-white material and readable through soft shadows: big bushy white eyebrows that slope down gently at the outer ends and give him a tender look; a full, soft, rounded white mustache; clearly visible wrinkles: three curved lines on the forehead under the cap, fans of laugh lines at the outer corners of the eyes, soft bags under the eyes, deep smile folds in the cheeks; slightly drooping upper eyelids, warm loving eyes; a small warm #222222 smile fully visible under the mustache; short tufts of white hair at the temples under the cap. Old posture: rounded back, shoulders lowered, head slightly forward, a little round belly. He looks old, gentle and lovable, never sad, angry, scary or grotesque. Full body, front view, large in the frame, plain light-grey background, soft side light that shows the wrinkles. No clothes, no glasses, no props, no text, no watermark.',
     BODY_ELDER.format(m="white flat cap, white hair at the temples, bushy white eyebrows, full white mustache, the same wrinkles")),
    ("GRANDMA_G4", "Vindemiatrix", 1,
     'Redesign this character so that anyone sees at first glance that she is a very old, very kind grandmother of about eighty. Keep the same species: pure-white #FFFFFF matte soft-3D figure, giant round head, small body, two mitten hands, short legs, two small #222222 oval eyes, no nose, no ears. Add a clearly aged face and hair, everything sculpted in the same pure-white material and readable through soft shadows: soft wavy white hair combed back from the forehead over the whole top and back of the head into ONE round bun on the top; thin soft white eyebrows raised kindly; clearly visible wrinkles: two gentle lines on the forehead, fans of laugh lines at the outer corners of the eyes, soft bags under the eyes, deep smile folds in soft round cheeks, tiny lines around the mouth; slightly drooping upper eyelids, warm loving eyes behind ONE pair of small round thin white-rimmed glasses with clear empty lenses that never hide the eyes; a small warm #222222 smile. Old posture: rounded back, shoulders lowered, head slightly forward, a soft plump body. She looks old, tender and lovable, never sad, angry, scary or grotesque. Full body, front view, large in the frame, plain light-grey background, soft side light that shows the wrinkles. No clothes, no jewelry, no props, no text, no watermark.',
     BODY_ELDER.format(m="wavy white hair combed back into one round bun, small round white-rimmed glasses, the same wrinkles")),
    ("PEANUT_CHILD", "Leda", 1, PORTRAIT.format(m="He is a small child: the same design at a smaller scale, a little rounder and shorter, joyful. No marker."),
     BODY_PLAIN),
    ("HERO_V1", "Achird", 1, "Снимката `references/IMG_1611-hero.jpg`, без нова картинка.", BODY_PLAIN),
    ("DAUGHTER_G3", "Sulafat", 2, PORTRAIT.format(m="The only addition: ONE short white #FFFFFF pearl necklace around the neck."),
     BODY.format(m="a short white pearl necklace around the neck")),
    ("FOX", "без глас", 2,
     "A real wild fox in soft high-quality 3D animation style, sitting, front view: thick warm orange fur #D9712B, cream chest and cheeks "
     "#F3E3CB, dark-brown lower legs #3A2A24, full bushy tail with a cream tip, amber eyes #C98A1B, black nose #1F1A18, one small notch in "
     "the outer edge of its left ear. Natural animal, calm, no human expression, no clothes. Plain light-grey background, no text.",
     "Turnaround sheet of exactly the same fox as the reference: one row of four standing views at the same scale: front, three-quarter, side "
     "profile, back. Same orange fur, cream chest, dark lower legs, bushy tail with a cream tip, the same notch in the left ear in every view. "
     "Four legs, one tail. Plain light-grey background, no props, no text."),
    ("MARTA_G2", "Gacrux", 3, PORTRAIT.format(m="The only addition: ONE plain white #FFFFFF village headscarf of thin soft cloth that covers the top, the sides and the back of the head and is tied with one small knot under the chin; its edge makes a clear soft shadow around the face and the whole smooth round face is visible. The mouth is a small, kind, curious smile. No hair, no nose, no ears."),
     BODY.format(m="a plain white village headscarf of thin soft cloth that covers the top, the sides and the back of the head, tied with one small knot under the chin")),
]
CAST_ROWS = [
    ("GRANDPA_G1", "дядото, главният герой", "видимо стар и мил: каскет, рунтави вежди, мустаци, бръчици"),
    ("HERO_V1", "порасналият внук, Peanut", "без белег"),
    ("PEANUT_CHILD", "внукът като дете, клипове 1–3", "без белег; червени пантофки в 1 и 2"),
    ("GRANDMA_G4", "бабата, клипове 2–3", "видимо стара и мила: коса на кок, кръгли очила, бръчици"),
    ("MARTA_G2", "съседката с магазина", "бяла забрадка"),
    ("DAUGHTER_G3", "дъщерята", "бяла огърлица"),
]
RULES = [
    "Трогателно през цялото време, на места болезнено. Главният герой е дядото, а HERO_V1 е второстепенен (решение само за това видео).",
    "Баба и дядо са видимо възрастни и мили: бръчици, бели вежди, мустаци / кок и очила, прегърбена стойка. Това е изключение от правилото "
    "за един бял белег (решение на Ralitsa, 24.12.2026). HERO_V1 и малкият остават гладки.",
    "Животните не говорят, само издават звуци. Лисицата е приятел, а не животно в беда.",
    "Заглавие: Grandpa's Last Guest. Миниатюрата трябва да е ясна и сама, без заглавието.",
    "Всеки клип започва с нов кадър под нов ъгъл. Репликите са най-много 18 думи.",
    "Червеното и оранжевото са само за пантофките, лисицата и огъня. Белите герои никога не са пред бял сняг без тъмен фон зад тях.",
    "Червените пантофки ги носи само малкият, в клипове 1 и 2. След това са реквизит до вратата.",
    "Всеки герой, и лисицата, има Portrait и Body във Flow преди първия си клип. Отделен акаунт и проект във Flow само за това видео.",
    "Flow: Ingredients, Omni 1.2 Flash, 16:9, 360p, 10 сек, x1 = 10 кредита. Началните кадри: Nano Banana 3, x1, 0 кредита. Преди кредити Claude пита.",
    "Без нос и без уши (Ralitsa, 24.12.2026): преди да се похарчат кредити, всеки лист и всеки кадър се увеличава силно, с контраст. Между очите и "
    "устата е гладко, косата отстрани е с ясни косъмчета (гладка овална черупка = Flow я прави на ухо).",
    "Всеки герой се вижда в началния кадър или има проверен чист лист. Близък план на баба или дядо след смяна на кадъра има само ако близкият кадър е "
    "даден като съставка; иначе близкият план е начало на клипа.",
    "Клиповете се пускат един по един. Всеки се гледа отблизо, преди да тръгне следващият. Клип с нос, уши, кожа или дрехи не се приема.",
    "Всеки готов клип минава през tools/check_clips.py (ffmpeg и Whisper), преди да влезе в Fox-FULL.mp4.",
]
PROGRESS = [(d + 1, f"{d * 5 + 1}–{d * 5 + 5}" if d < 5 else f"{d * 5}–{d * 5 + 4}", "предстои", "") for d in range(11)]
PROGRESS[0] = (1, "1–5", "готови и приети от Ralitsa (24.12.2026)", "сглобени в Fox-FULL.mp4, 0:00–0:50; репликите са дословни")
PROGRESS[1] = (2, "6–10", "6, 7 и новият 9 са приети; 8 е поправен (25.12.2026); 10 е поправен втори път и е приет (27.12.2026)", "сглобени в Fox-FULL.mp4, 0:50–1:40; 6 е раздвижен на компютъра, а гласовете му са от Flow; без кредити: в 8 и 9 няма ръкавици, в 10 лисицата минава зад дядо, под ръката му")
PROGRESS[3] = (4, "16–20", "16–20 са приети от Ralitsa (27.12.2026)", "16–20 са в Fox-FULL.mp4, 2:30–3:20; без кредити: в 17 телефонът е върнат на рафта, в 18 стаята е сменена с нашата, в 20 на екрана е дядо; в 17 липсва „Goodbye.“ и е приет така")
PROGRESS[4] = (5, "21–25", "21–25 са приети от Ralitsa (28.12.2026)", "21–25 са в Fox-FULL.mp4, 3:20–4:10; без кредити: дядо с телефона в началото на 21, стаята, вратата и китките в 22, стената и слушалката в 23, поставката в 24, китката в 25")
PROGRESS[5] = (6, "26–29", "26–29 са приети от Ralitsa (29.12.2026)", "26–29 са във Fox-FULL.mp4, 4:10–4:50; в 26 и 29 телефонът е добавен тук без кредити; старият 27 е махнат")
PROGRESS[6] = (7, "30–34", "промптовете и началните кадри са готови (0 кредита); пускането е разрешено за 30.12.2026 след 16:27", "в 33 и 34 телефонът се добавя тук след Flow, както в 26 и 29")
PROGRESS[2] = (3, "11–15", "11 и 12 са приети от Ralitsa (25.12.2026); 13 е приет (27.12.2026); 14 е приет (27.12.2026); 15 е приет (27.12.2026)", "11–15 са в Fox-FULL.mp4, 1:40–2:30; в 15 гласът е от Flow, а картината е раздвижена тук от трите начални кадъра; в 14 въпросът на Марта е отделен кадър отблизо (4 кредита); в 13 лисицата дърпа картата от купчината (поправено без кредити); без кредити са поправени вратата в 11 и чертичката в календара в 12")

OUTLINE = [m for m in re.findall(r"^\| (\d+) \| [\d:]+ \| .*? \| (.*?) \| (.*?) \| .*? \|$",
                                 (HERE / "Fox-Every-Day-Outline-v2.md").read_text(encoding="utf-8"), re.M)]
assert [int(n) for n, _, _ in OUTLINE] == list(range(1, N + 1)), f"планът не е {N} клипа"


# Ralitsa, 25.12.2026: в клипове 8 и 9 Flow сложи ръб на китките и ръцете изглеждаха с ръкавици. Важи за новия клип 9 и от клип 13 нататък.
NO_GLOVES = ("HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, step or rim at the "
             "wrist and no change of thickness there. NOT gloves, NOT mittens, no cuffs, no sleeves, no bracelets; 'mitten hand' describes only the simple rounded outline.")
NO_GLOVES_FRAME = (" Every white hand is bare: the arm flows into the simple rounded hand as one smooth white shape, with no line, ring, fold or rim at the wrist; no gloves, no mittens, no cuffs, no sleeves.")
NO_GHOST = ("SOLID BODIES: nobody and nothing passes through anybody. When the fox walks past a character it goes around him with a clear strip of floor between them, or squeezes past in front of him "
            "with its whole body, all four legs and the whole tail in front of his legs from the first step to the last.")
# реплики, които са добавени в готовия клип на компютъра; проверката ги чете оттук (в промпта на клипа ги няма)
ADDED_LINES = {17: ["Hello, Peanut.", "I'm fine.", "Everything is fine.", "Too long?"]}  # {номер на клип: [всички реплики във филма, по ред]}, само ако се различават от VIDEO PROMPT-а


def video_prompt(i, c):
    n = i + 1
    used = HERE / "prompts-used" / f"clip{n}.txt"
    if used.exists():  # вече генериран клип: в документа стои точният текст, с който е пуснат
        return used.read_text(encoding="utf-8").split("\n\n")
    return [
        OPENING,
        *([SET_LOCK] if c.get("set_lock") else []),
        *([TWO_FRAMES.format(**c["two_frames"])] if c.get("two_frames") else []),
         *([THREE_FRAMES.format(**c["three_frames"])] if c.get("three_frames") else []),
        *([SHOP_FRAMES.format(**c["shop_frames"])] if c.get("shop_frames") else []),
        *([STREET_FRAMES.format(**c["street_frames"])] if c.get("street_frames") else []),
        *([c["one_frame"]] if c.get("one_frame") else []),
        *([PAIR_FRAMES.format(**c["pair_frames"])] if c.get("pair_frames") else []),
        *([HERO_LOCK] if c.get("hero_lock") else []),
        FORMAT.format(shots=len(c["shots"]), time=c["time"]).replace("1 connected timed shots", "ONE continuous shot without any cut"),
        *([elder_lock(c["cast"])] if {"GRANDPA_G1", "GRANDMA_G4"} & set(c["cast"]) else []),
        ASK,
        f"STORY POSITION: Clip {n} of {N}, timeline {ts(i * 10)}-{ts(n * 10)} of the {N * 10}-second story \"{TITLE}\". "
        f"Story so far: {c['state']}",
        CHAR_LOCK,
        *[CHARS[k] for k in c["cast"]],
        NO_GLOVES,
        *([NO_GHOST] if "FOX" in c["cast"] else []),
        "PRESENCE: " + c["presence"],
        "VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): " + " ".join(VOICES[k] for k in c["voices"]),
        "SETTING / PROPS / CURRENT STATES: " + c["loc"]["desc"] + " Props and states now: " + c["props"],
        COLOR_LOCK.format(palette=c["loc"]["palette"], light=c["light"], keep=c.get("keep", KEEP_LIGHT)),
        "SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: " + c["staging"],
        NO_MORPH + BACK_RULE,
        "TIMED SHOTS (exactly 10.0 seconds in total): " + " ".join(c["shots"]),
        DIALOGUE_HEAD + " " + " ".join(f'{t}s | {w} (voice {w}) | {tone} | "{line}"' for t, w, tone, line in c["lines"]),
        "FINAL FRAME OF THIS CLIP: " + c["final"],
        f"NEXT CLIP (Clip {n + 1}) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last "
        f"image): {c['next_open']}",
        CLOSING,
    ]


# ---------------------------------------------------------------- поправки на части от готови клипове (кратко ново видео + ffmpeg)
MORNING = "a cold blue winter MORNING indoors, soft window light, no fire glow, no sunset, no golden hour."
MARTA_CLOSE = ("16:9 cinematic still, a frozen instant before any motion, inside the SAME tiny village shop as on the attached shop picture, from the same side and in the same cold daylight, but the camera has moved MUCH CLOSER to the woman behind the counter. "
               "Medium close shot at eye level. In the center, a little to the left, stands " + MARTA_S + ", seen from the scarf to the chest, big in the picture, both white mitten hands resting on the worn wooden counter in front of her. Her big round head is turned to the CAMERA in a front "
               "three-quarter view, a little toward screen-right, where her customer stands outside the picture: BOTH black oval eyes, the whole small mouth and both cheeks lie well inside the outline of the face, with free white space beside each eye. No side profile. She looks at him, "
               "delighted and deeply touched, with a small closed smile. Clean bright white figure. On the counter at the lower right one open sheet of plain brown wrapping paper with exactly TWO brown sausages lying side by side. Behind her the dark wooden shelves with plain glass jars, "
               "round loaves of bread, cloth sacks and simple boxes without labels, softly out of focus; at the right edge a piece of the sage-green plank wall. Exactly ONE character, nobody else, no grandfather, no fox. No signs, no price tags, no text, no letters, no numbers, no watermarks. " + FRAME_END + NO_GLOVES_FRAME)
FIXES = [
    dict(
        name="CLIP 3 (пейката и бабата), краят: 5 секунди (5 кредита)", sec=5, cast="GRANDMA_G4", loc=ROOM_THEN,
        how="Съставки: кадърът „Toy figure holding red slippers“ (`frames/clip3-grandma-slippers.jpg`) и GRANDMA_G4. Влиза на мястото на всичко след "
            "5.2 сек (там започва бабата); отрязва се до 4.8 сек. Дядо и малкият на пейката остават.",
        time="the same NIGHT, indoors, warm orange firelight from the stove behind her; no daylight.",
        staging="LOW MEDIUM at floor level, exactly the composition of the starting frame, locked camera, one single shot without any cut. GRANDMA_G4 kneels at "
                "screen-left beside the empty round straw mat by the closed front door, turned to the right, and holds the two small red knitted slippers "
                "#C0392B in her white mitten hands just above the mat. She is alone in the picture. The slippers are empty, nobody wears them.",
        shots="(0.0-1.6s) she looks at the little slippers tenderly and slowly sets them down on the mat, side by side. (1.6-3.6s) she says her line quietly to the "
              "slippers, only her small mouth moves. (3.6-5.0s) she rests one mitten hand on the slippers and stays still. Her head keeps the same three-quarter "
              "angle all the time; the wavy combed hair covers the whole side of her head and the end of the glasses arm.",
        lines=[("1.8-3.5", "GRANDMA_G4", "tender, quiet", "Then these stay right here.")]),
    dict(
        name="CLIP 5 (телефонът), началото: 3 секунди (3 кредита)", sec=3, cast="GRANDPA_G1", loc=ROOM_NOW,
        how="Съставки: кадърът „Figure holding telephone in cottage“ (`frames/clip5-start-v2.jpg`) и GRANDPA_G1. Влиза на мястото на стария клип 5 от 0 до "
            "около 3.2 сек. Внукът до кафе машината (около 3.2–6.2 сек) остава от стария клип.",
        time=MORNING,
        staging="MEDIUM at eye level, exactly the composition of the starting frame, one single shot without any cut, very slow small push-in. GRANDPA_G1 stands very "
                "straight at screen-center and faces the left of the screen, toward the black wall telephone beside the blank calendar. His far mitten hand "
                "holds the ONE black receiver at the far side of his head; the telephone's cradle is EMPTY; his near arm hangs down. The two small red slippers "
                "stand on the round straw mat under the window at the far right and never move. He is alone.",
        shots="(0.0-0.7s) he listens and his eyes light up. (0.7-2.3s) he stands even straighter and says his line, only the small mouth under the mustache moves. "
              "(2.3-3.0s) he waits for the answer, hopeful and still. His head keeps the same three-quarter angle all the time.",
        lines=[("0.7-2.2", "GRANDPA_G1", "hopeful, bright", "Is that you, Peanut?")]),
    dict(
        name="CLIP 5 (телефонът), краят: 4 секунди (4 кредита)", sec=4, cast="GRANDPA_G1", loc=ROOM_NOW,
        how="Съставки: кадърът „White toy grandfather holding te…“ (`frames/clip5-closeup.jpg`, първата версия) и GRANDPA_G1. Влиза на мястото на стария клип 5 "
            "от около 6.2 сек до края. 3 + 3 + 4 = 10 сек.",
        time=MORNING,
        staging="CLOSE-UP at eye level, exactly the composition of the starting frame, locked camera, one single shot without any cut. GRANDPA_G1 faces the left "
                "of the screen, toward the black wall telephone beside the blank calendar. His far mitten hand holds the ONE black receiver at the far side of his "
                "head; the telephone's cradle is EMPTY; the coiled cord runs from the receiver to the telephone. He is alone.",
        shots="(0.0-2.4s) he nods once, small and understanding, and says his line, only the small mouth under the mustache moves. (2.4-3.2s) the call is over; he "
              "stays completely still with the receiver at his head, eyes a little lower. (3.2-4.0s) he slowly lowers the receiver a little. His head keeps the same "
              "three-quarter angle all the time; the near side of the head is one smooth, empty, round white surface with only the combed striped hair under the cap.",
        lines=[("0.3-2.3", "GRANDPA_G1", "understanding at once, hiding disappointment", "Of course, Peanut. Eat something.")]),
    dict(
        name="CLIP 4 (червените пантофки), втората част: 6 секунди (6 кредита)", sec=6, cast="GRANDPA_G1", loc=ROOM_NOW,
        how="Съставки: кадърът „White toy touching red slippers“ (`frames/clip4-grandpa-slippers.jpg`) и GRANDPA_G1. Влиза на мястото на стария клип 4 от "
            "4.0 до 10.0 сек. Първите 4 секунди с пантофките остават. Старият край се пази, докато новият не излезе по-добър.",
        time=MORNING,
        staging="LOW MEDIUM CLOSE, exactly the composition of the starting frame: GRANDPA_G1 kneels on one knee at screen-left beside the round straw mat, the two "
                "small red knitted slippers #C0392B stand side by side on the mat and never move. He is alone; the slippers are empty, nobody wears them.",
        shots="(0.0-3.2s) static camera: he brushes the dust off one slipper with the tip of his mitten hand, looks at the pair and greets them. (3.2-6.0s) the camera "
              "glides slowly and smoothly back to a wide of the silent room: he keeps kneeling, small by the door, and Grandma's empty wooden armchair with the "
              "folded gray-blue blanket #5D7A99 comes into view large in the right foreground. He does not turn toward the camera.",
        lines=[("1.4-2.9", "GRANDPA_G1", "gentle, as if to two old friends", "Good morning, you two.")]),
    dict(
        name="CLIP 2 (криеницата), играта: 7 секунди (7 кредита)", sec=7, cast="GRANDPA_G1", also=["PEANUT_CHILD"],
        loc=dict(palette=YARD["palette"], desc="realistic dimensional 3D snowy farmyard of an old mountain cottage at night, exactly as in the starting frame. In the "
                 "middle stands one tall stacked woodpile #7A5236 seen from its narrow end, like a wall, clearly taller than the crouching child, snow and the lit brass "
                 "lantern #B08D57 on its top. The corner of the old stone-and-timber cottage with one glowing window #FFC46B is at the far right; a low wooden fence "
                 "#5C4634 and the dark pine forest #14202E are behind. No other people, no animals, no vehicles."),
        how="Заради бележката на Ralitsa, че не личи криеница: малкият вече е клекнал зад дървата. Съставки: кадърът „Grandfather and child playing hi…“ "
            "(`frames/clip2-hide-v3.jpg`), GRANDPA_G1 и PEANUT_CHILD. Влиза на мястото на новата криеница от 0 до около 6.4 сек; сцената с бабата на прага "
            "(от 6.4 сек до края) остава.",
        time="the same deep blue snowy NIGHT, only a few light snowflakes, warm lantern light; no sunset, no golden hour, no daylight.",
        staging="this is a game of HIDE-AND-SEEK and it must be understood at first glance: the child HIDES, the grandfather SEARCHES. Exactly the composition of the "
                "starting frame, low side view. PEANUT_CHILD squats very low in the snow at screen-left, back pressed against the logs, fully hidden from his "
                "grandfather by the woodpile, both mitten hands over his mouth. GRANDPA_G1 is at screen-right on the other side of the woodpile, bent over the "
                "upside-down zinc bucket #8D979E. The woodpile stays between them until SHOT 2. " + SLIPPERS_ON,
        shots="SHOT 1 (0.0-3.4s) — WIDE SIDE VIEW, static camera: GRANDPA_G1 lifts the edge of the bucket with one mitten hand, peeks under it very seriously, says his "
              "line to the bucket and sets it down again. All this time PEANUT_CHILD stays squatting low behind the woodpile, never stands up, never looks over it, "
              "and his shoulders shake with a silent giggle behind his mitten hands. SHOT 2 (3.4-7.0s) — MEDIUM from the same side, closer to the child and at his "
              "height: PEANUT_CHILD still squats at screen-left with his hands over his mouth; GRANDPA_G1 slowly leans in around the near end of the woodpile from "
              "screen-right, sees him, and his whole old face lights up as he says his line. PEANUT_CHILD throws both arms up in happy surprise, still squatting; "
              "GRANDPA_G1 lays one mitten hand softly on the top of the child's round head and keeps it there. PEANUT_CHILD does not speak.",
        lines=[("0.8-2.4", "GRANDPA_G1", "very serious, playing along", "Is he under the bucket?"),
               ("4.6-6.0", "GRANDPA_G1", "delighted, tender", "Found you, Peanut!")]),
    dict(
        name="CLIP 14 (магазинът на Марта), въпросът: 4 секунди (4 кредита)", sec=4, cast="MARTA_G2", loc=SHOP,
        how="Заради бележката на Ralitsa: „Every day?“ го пита Марта, а дядо потвърждава. Съставки: кадърът „Figure standing behind shop counter“ (`frames/clip14-c-marta.jpg`) и MARTA_G2. "
            "Влиза в клип 14 от около 5.2 до 7.5 сек; дядо, който мълчи, гледа монетките и казва „Every day.“, остава от готовия клип.",
        time="a cold bright winter DAY, soft daylight through the shop window; no lamps, no sunset, no golden hour, no night.",
        staging="MEDIUM CLOSE at eye level, exactly the composition of the starting frame, locked camera, one single shot without any cut. MARTA_G2 stands behind the counter, a little to the left of the center, turned three-quarters to the camera and toward screen-right, where her customer "
                "stands outside the picture. Both her white mitten hands rest on the counter. On the counter lies one open sheet of brown paper with exactly TWO brown sausages, a few plain coins at the right; they never move. The black telephone on the wall is not used. She is alone in the picture.",
        shots="(0.0-0.4s) she looks at her customer at screen-right, her mouth closed. (0.4-1.3s) she leans forward a little and asks her first two words, delighted. (1.3-2.4s) without a pause she lifts her head a little and asks the next two words, touched and amazed, her voice going UP at the end like a real "
              "question. Only her small mouth moves. (2.4-4.0s) her mouth closes, she waits for the answer with a small tender smile and stays still. Nobody answers and no other voice is heard. Her head keeps the same three-quarter angle all the time.",
        lines=[("0.4-2.4", "MARTA_G2", "delighted, deeply touched, both are questions with a rising tone", "Your grandson? Every day?")]),
]


SMOOTH_LOCK = ("MOST IMPORTANT RULE OF THIS CLIP: {who} is the same smooth pure-white #FFFFFF sculpted toy-like figure as on the saved character picture and in the starting frame, from the first to the last frame: giant round white head, two solid-black oval eyes, one small mouth, bare smooth white "
               "body, white rounded hands that flow out of the arms without any line at the wrist. The face stays flat and simple: between the eyes and the mouth the surface is smooth and empty like an egg. It is a close shot, and the close shot shows exactly the same simple face, only bigger; it adds no "
               "new detail. NEVER turn {who} into a real person: no skin color, no nose, no ears, no fingers, no hair, no gloves, no other clothes than the white headscarf.")


def fix_prompt(f):
    who = f["cast"]
    return [
        OPENING,
        f"Create an EXACTLY {f['sec']}-second smooth horizontal 16:9 cinematic 3D animated clip, natural spoken English and accurate mouth sync. TIME OF DAY AND "
        f"LIGHT: {f['time']} No narrator, background music, subtitles, captions, title words, logos or watermarks.",
        elder_lock([who]) if who in ("GRANDPA_G1", "GRANDMA_G4") else SMOOTH_LOCK.format(who=who), ASK, CHARS[who], *[CHARS[x] for x in f.get("also", [])], "VOICE LOCK: " + VOICES[who], "SETTING: " + f["loc"]["desc"],
        "Scene palette, locked exactly: " + f["loc"]["palette"] + ". " + KEEP_LIGHT,
        "STAGING: " + f["staging"], NO_MORPH,
        f"ACTION (exactly {f['sec']}.0 seconds): " + f["shots"],
        DIALOGUE_HEAD + " " + " ".join(f'{t}s | {w} (voice {w}) | {tone} | "{line}"' for t, w, tone, line in f["lines"]) + END_HOLD,
        f"Use Omni 1.2 Flash, {f['sec']}-second 16:9 animated clip referencing my generated scene visual, 360p using {f['sec']} credits only. " + ASK,
    ]


INTRO = ("54 клипа по 10 сек (9:00) и 5 сек по-дълъг последен кадър (9:05), 16:9, 3D, реплики на английски, без разказвач, по master prompt-а `White man prompt.docx`. Генерира се "
         "във Google Flow по 5 клипа на ден. Планът е версия 2 от 29.12.2026 (без сцената с леглото); в промптовете на клипове 1–26 пише „of 55“, защото това е точният текст, с който са пуснати; промптовете се пишат по 5 за всеки ден. "
         "Одобрените промптове не се променят.")
blocks = [("h1", TITLE), ("p", INTRO), ("h2", "Правилата за това видео"), ("ul", RULES),
          ("h2", "Напредък"), ("table", (["Ден", "Клипове", "Статус", "Бележки"], PROGRESS)),
          ("h2", "Героите"), ("table", (["ID", "Кой е", "Как се познава", "Глас"],
                                       [(a, b, m, VOICES[a].split(" — ", 1)[1]) for a, b, m in CAST_ROWS]
                                       + [("FOX", "лисицата", "истинска козина, нащърбено ляво ухо", "без глас")])),
          ("h2", "Персонажите във Flow (Create character, 0 кредита)")]
for cid, voice, day, por, body in SHEETS:
    blocks += [("h3", f"{cid} · глас: {voice} · преди ден {day}"), ("p", "Portrait:"), ("code", [por]), ("p", "Body:"), ("code", [body])]
blocks += [("h2", f"Планът на {N}-те клипа"), ("table", (["Клип", "Време", "Какво става", "Реплики"],
            [(n, f"{ts(int(n) * 10 - 10)}–{ts(int(n) * 10)}", a, b) for n, a, b in OUTLINE])),
           ("h2", f"Промптовете (написани: клипове 1–{len(CLIPS)})")]
for i, c in enumerate(CLIPS):
    blocks += [("h3", f"CLIP {i + 1} OF {N} — VIDEO PROMPT ({ts(i * 10)}–{ts(i * 10 + 10)})"), ("code", video_prompt(i, c)),
               ("h3", f"CLIP {i + 1} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)"), ("code", [c["frame"] + (NO_GLOVES_FRAME if i >= 12 or i == 8 else "")]),
               *([("h3", f"CLIP {i + 1} — PICTURE B, THE OPENING OF SHOT 2 (EXTERNAL IMAGE TOOL)"), ("code", [c["frame_b"] + (NO_GLOVES_FRAME if i >= 12 or i == 8 else "")])] if c.get("frame_b") else []),
               *([("h3", f"CLIP {i + 1} — PICTURE C, THE OPENING OF SHOT 3 (EXTERNAL IMAGE TOOL)"), ("code", [c["frame_c"] + NO_GLOVES_FRAME])] if c.get("frame_c") else []),
               *([("h3", f"CLIP {i + 1} — PICTURE ONLY FOR THE EDIT HERE, NOT FOR FLOW VIDEO (EXTERNAL IMAGE TOOL)"), ("code", [c["frame_local"] + NO_GLOVES_FRAME])] if c.get("frame_local") else []),
               *([("h3", f"CLIP {i + 1} — РЕПЛИКИТЕ ВЪВ ФИЛМА (различни са от VIDEO PROMPT-а, оправени са на компютъра)"),
                  ("p", "EXACT SPOKEN DIALOGUE във филма: " + " ".join(f'"{x}"' for x in ADDED_LINES[i + 1]) + " Край на репликите.")] if i + 1 in ADDED_LINES else [])]

blocks += [("h2", "Поправки с кратко ново видео"), ("p", "Вместо целия клип се прави наново само сгрешената част като кратко ново видео от чист кадър (1 кредит на секунда), "
            "а ffmpeg я залепва за добрата. Клип 2 е пуснат наново целият с промпта по-горе (кадър `frames/clip2-start-v2.jpg`); от него остава краят с бабата, а играта се прави още веднъж, защото не личеше криеница.")]
for f in FIXES:
    blocks += [("h3", f["name"]), ("p", f["how"]), ("code", fix_prompt(f))]

E = html.escape
md, h = [], [f"<html><head><meta charset='utf-8'><title>{E(TITLE)}</title></head><body style='font-family:Calibri'>"]
for kind, v in blocks:
    if kind in ("h1", "h2", "h3"):
        md += ["#" * int(kind[1]) + " " + v, ""]
        h.append(f"<{kind}>{E(v)}</{kind}>")
    elif kind == "p":
        md += [v, ""]
        h.append(f"<p>{E(v)}</p>")
    elif kind == "ul":
        md += [f"- {x}" for x in v] + [""]
        h.append("<ul>" + "".join(f"<li>{E(x)}</li>" for x in v) + "</ul>")
    elif kind == "code":
        md += ["```", "\n\n".join(v), "```", ""]
        h += [f"<p>{E(x)}</p>" for x in v]
    elif kind == "table":
        head, rows = v
        md += ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows] + [""]
        h.append("<table border='1' cellpadding='4'><tr>" + "".join(f"<th>{E(x)}</th>" for x in head) + "</tr>" + "".join(
            "<tr>" + "".join(f"<td>{E(str(x)).replace('&lt;br&gt;', '<br>')}</td>" for x in r) + "</tr>" for r in rows) + "</table>")
h.append("</body></html>")
(HERE / f"{STEM}.md").write_text("\n".join(md), encoding="utf-8")
(HERE / f"{STEM}.html").write_text("\n".join(h), encoding="utf-8")
print("записано", STEM, "клипове:", len(CLIPS))
