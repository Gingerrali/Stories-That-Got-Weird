"""Прави документа на "Grandpa's Last Guest" (55 клипа, 9:10): Fox-Production.md и .html (.html -> .docx с textutil).

По образеца на videos/WW3-Any-Minute/make_prompts.py и по master prompt-а (Stage 3). Общите части са написани веднъж и
влизат с едни и същи думи във всеки клип. Планът се чете от Fox-Every-Day-Outline.md. Всеки ден в CLIPS се добавят следващите 5
клипа, а одобрените не се променят.

Пускане: python3 make_prompts.py && textutil -convert docx Fox-Production.html
"""
import html
import re
from pathlib import Path

TITLE = "Grandpa's Last Guest"
N = 55
HERE = Path(__file__).parent
STEM = "Fox-Production"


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
        "one plain white headscarf tied under the chin, the whole face visible",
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
YARD_NOW = dict(
    desc=("the SAME small farmyard in the mountain village, present day, on a snowy winter night: the low old stone-and-timber cottage with ochre walls "
          "#B98F5E and a dark roof #4A3B32; single stones set in the plaster and dark timber beams; in its front wall the dark-brown front door #6E4428 of rough vertical planks with two iron strap hinges and an iron handle, one low flat stone step in front of it, one glowing window #FFC46B to the left of the door, a snowy woodpile #7A5236 at the far left; the open snowy yard in front, a low "
          "wooden fence #5C4634, the dark pine forest #14202E beyond it. No other people, no other animals, no vehicles."),
    palette=("night sky #16233F, snow in blue shadow #6F8DB3, forest #14202E, cottage walls #B98F5E, roof #4A3B32, door #6E4428, doorway and window light "
             "#FFC46B, woodpile #7A5236, linen tablecloth faded blue #5F7896, fox orange #D9712B, fox cream #F3E3CB"),
)
CALL = dict(
    desc=("two separate places joined by a phone call. PLACE A: " + ROOM_NOW["desc"] + " PLACE B: realistic dimensional 3D quiet office "
          "coffee corner in the city, far away: slate-blue wall #4C6378, gray carpet #6E7378, a dark coffee machine #2E3338 on a light-oak "
          "counter #C9A675, one tall window with gray city daylight. The coffee corner is completely empty except for HERO_V1."),
    palette=("PLACE A: " + ROOM_NOW["palette"] + "; PLACE B: wall #4C6378, carpet #6E7378, coffee machine #2E3338, counter #C9A675, "
             "paper cup #E9DFCF, smartphone #1E1E24, city daylight #DCE4EA"),
)

# ---------------------------------------------------------------- клипове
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
        state=("Later the same evening. The house has not heard so many words for months, and GRANDPA_G1 notices it only when he stops. State carried in: the fox ate dinner on the son-in-law's chair."),
        props=("two empty cream plates #E9DFCF on the bare wooden table between them; GRANDPA_G1's hands are empty. The window is closed; the glass is frosted at the edges and clear in the middle."),
        light=("the warm lamp #FFC98A inside is the key light on GRANDPA_G1 and the fox and glows through the glass onto the falling snow; cold blue night outside, low exposure, high contrast; both "
               "faces stay clearly readable."),
        staging=("Medium shot from the yard at the height of the window, looking straight through the glass into the room. The dark timber window frame fills the edges of the picture, one vertical window bar stands exactly between the two of them, snow lies on the sill. ON SCREEN: behind the glass GRANDPA_G1 sits at the table at screen-left, seen from cap to belly, turned three-quarters to the camera, both mitten hands raised in the middle of a story; the FOX sits on the chair at screen-right, seen from head to chest, one front paw on the edge of the table, looking at him. The camera stays outside for the whole clip."),
        shots=[
            "SHOT 1 (0.0-4.8s) — MEDIUM through the window, slow push-in toward the glass: GRANDPA_G1 tells the fox a long funny story with big slow gestures, showing how "
            "small something was and then how big; through the closed window not a single word of the story can be heard, only the quiet of the snow; the fox listens with its "
            "head tilted. Visible: GRANDPA_G1, FOX.",
            "SHOT 2 (4.8-10.0s) — the SAME continuous view, now close to the glass: in the middle of a gesture he suddenly stops, his mouth closes, both hands stay in the air; he slowly "
            "lowers them onto the table, surprised by the silence, and says one quiet sentence to the fox, now clearly heard; then he looks down with a small shy smile. Visible: GRANDPA_G1, FOX.",
        ],
        lines=[("6.4-8.8", "GRANDPA_G1", "quiet, surprised by his own voice, a little shy", "I haven't talked this much since October.")],
        final=("Close to the frosted glass: GRANDPA_G1 at screen-left with both hands on the table, looking down with a small smile, the fox at screen-right still looking at him, snow falling "
               "in front of the window." + END_HOLD),
        next_open=("floor level inside, beside the front door: the two red slippers large in the foreground on the straw mat, the fox lowering its nose to them, GRANDPA_G1 holding the "
                   "door open behind it."),
        frame=("16:9 cinematic still, a frozen instant before any motion: a deep blue snowy winter night, view from OUTSIDE through one closed old cottage window with a dark timber frame #5A3D28, frost at the "
               "edges of the glass, clear glass in the middle, snow on the sill, light snow falling in front of it. Behind the glass the SAME warm room as on the attached room picture, lit by a small lamp #FFC98A: at the left, at the same wooden table with two empty cream plates, sits " + GRANDPA_S + ", seen from cap to belly, turned three-quarters to the camera, both white mitten hands raised in the middle of telling a story, happy and lively. At the right, on a "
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
    ("MARTA_G2", "Gacrux", 3, PORTRAIT.format(m="The only addition: ONE plain white #FFFFFF headscarf tied under the chin, the whole face visible."),
     BODY.format(m="a plain white headscarf tied under the chin")),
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
PROGRESS = [(d + 1, f"{d * 5 + 1}–{d * 5 + 5}", "предстои", "") for d in range(11)]
PROGRESS[0] = (1, "1–5", "готови и приети от Ralitsa (24.12.2026)", "сглобени в Fox-FULL.mp4, 0:00–0:50; репликите са дословни")
PROGRESS[1] = (2, "6–10", "клипове 7 и 8 са приети; 6 чака нови гласове (25.12.2026)", "сглобени в Fox-FULL.mp4, 0:50–1:20, репликите са дословни; 6 е направен без Flow, гласовете му се сменят с такива от Flow; 9 и 10 чакат кредити")

OUTLINE = [m for m in re.findall(r"^\| (\d+) \| [\d:]+ \| .*? \| (.*?) \| (.*?) \| .*? \|$",
                                 (HERE / "Fox-Every-Day-Outline.md").read_text(encoding="utf-8"), re.M)]
assert [int(n) for n, _, _ in OUTLINE] == list(range(1, N + 1)), "планът не е 55 клипа"


def video_prompt(i, c):
    n = i + 1
    used = HERE / "prompts-used" / f"clip{n}.txt"
    if used.exists():  # вече генериран клип: в документа стои точният текст, с който е пуснат
        return used.read_text(encoding="utf-8").split("\n\n")
    return [
        OPENING,
        *([SET_LOCK] if c.get("set_lock") else []),
        FORMAT.format(shots=len(c["shots"]), time=c["time"]),
        *([elder_lock(c["cast"])] if {"GRANDPA_G1", "GRANDMA_G4"} & set(c["cast"]) else []),
        ASK,
        f"STORY POSITION: Clip {n} of {N}, timeline {ts(i * 10)}-{ts(n * 10)} of the {N * 10}-second story \"{TITLE}\". "
        f"Story so far: {c['state']}",
        CHAR_LOCK,
        *[CHARS[k] for k in c["cast"]],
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
]


def fix_prompt(f):
    who = f["cast"]
    return [
        OPENING,
        f"Create an EXACTLY {f['sec']}-second smooth horizontal 16:9 cinematic 3D animated clip, natural spoken English and accurate mouth sync. TIME OF DAY AND "
        f"LIGHT: {f['time']} No narrator, background music, subtitles, captions, title words, logos or watermarks.",
        elder_lock([who]), ASK, CHARS[who], *[CHARS[x] for x in f.get("also", [])], "VOICE LOCK: " + VOICES[who], "SETTING: " + f["loc"]["desc"],
        "Scene palette, locked exactly: " + f["loc"]["palette"] + ". " + KEEP_LIGHT,
        "STAGING: " + f["staging"], NO_MORPH,
        f"ACTION (exactly {f['sec']}.0 seconds): " + f["shots"],
        DIALOGUE_HEAD + " " + " ".join(f'{t}s | {w} (voice {w}) | {tone} | "{line}"' for t, w, tone, line in f["lines"]) + END_HOLD,
        f"Use Omni 1.2 Flash, {f['sec']}-second 16:9 animated clip referencing my generated scene visual, 360p using {f['sec']} credits only. " + ASK,
    ]


INTRO = ("55 клипа по 10 сек (9:10), 16:9, 3D, реплики на английски, без разказвач, по master prompt-а `White man prompt.docx`. Генерира се "
         "във Google Flow по 5 клипа на ден. Планът на клиповете е одобрен на 24.12.2026; промптовете се пишат по 5 за всеки ден. "
         "Одобрените промптове не се променят.")
blocks = [("h1", TITLE), ("p", INTRO), ("h2", "Правилата за това видео"), ("ul", RULES),
          ("h2", "Напредък"), ("table", (["Ден", "Клипове", "Статус", "Бележки"], PROGRESS)),
          ("h2", "Героите"), ("table", (["ID", "Кой е", "Как се познава", "Глас"],
                                       [(a, b, m, VOICES[a].split(" — ", 1)[1]) for a, b, m in CAST_ROWS]
                                       + [("FOX", "лисицата", "истинска козина, нащърбено ляво ухо", "без глас")])),
          ("h2", "Персонажите във Flow (Create character, 0 кредита)")]
for cid, voice, day, por, body in SHEETS:
    blocks += [("h3", f"{cid} · глас: {voice} · преди ден {day}"), ("p", "Portrait:"), ("code", [por]), ("p", "Body:"), ("code", [body])]
blocks += [("h2", "Планът на 55-те клипа"), ("table", (["Клип", "Време", "Какво става", "Реплики"],
            [(n, f"{ts(int(n) * 10 - 10)}–{ts(int(n) * 10)}", a, b) for n, a, b in OUTLINE])),
           ("h2", f"Промптовете (написани: клипове 1–{len(CLIPS)})")]
for i, c in enumerate(CLIPS):
    blocks += [("h3", f"CLIP {i + 1} OF {N} — VIDEO PROMPT ({ts(i * 10)}–{ts(i * 10 + 10)})"), ("code", video_prompt(i, c)),
               ("h3", f"CLIP {i + 1} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)"), ("code", [c["frame"]])]

blocks += [("h2", "Поправки на ден 1"), ("p", "Вместо целия клип се прави наново само сгрешената част като кратко ново видео от чист кадър (1 кредит на секунда), "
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
