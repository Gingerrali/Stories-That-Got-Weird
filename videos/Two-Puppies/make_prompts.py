"""Builds the production document of "Two Puppies. One Got Adopted." (62 clips, 10:20).

Format follows the master prompt `White man prompt.docx` (Stage 3) and the later decisions in how-we-work/.
The plan, the cast table and the lines come from story.py. The prompts are written 5 clips a day; approved
prompts are never changed. Lines are checked word for word against the approved plan.

Run: python3 make_prompts.py  ->  Two-Puppies-Production-v2.md and .html (.html -> .docx with textutil)
"""
import html
import json
import re
from pathlib import Path

import story

TITLE, N = story.TITLE, story.N
HERE = Path(__file__).parent
STEM = "Two-Puppies-Production-v2"  # v1 keeps the texts of the first five clips as they went into Flow


def ts(sec):
    return f"{sec // 60:02d}:{sec % 60:02d}"


# ---------------------------------------------------------------- shared blocks
OPENING = ("Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. "
           "Match its camera angle, composition, character positions, props, facial expressions, colors and lighting "
           "BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.")
FACE_RULE = ("FACE AND BODY RULE, the most important rule of this clip: every person is a smooth white toy-like figure, exactly as on the saved "
             "character pictures, never a real human. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the "
             "head are one smooth empty curve. One single material, pure white #FFFFFF, from head to feet: no skin color, no wrinkles, no separate "
             "fingers, no clothes and no shoes; only the one approved marker is worn. A closer view shows exactly the same simple face, only bigger, "
             "with no new detail. EYES: always two plain solid dark ovals; they may only blink or look aside; never eyebrows, eyelids, "
             "eyelashes or a slanted upper edge; a sad or happy feeling is shown by the tilt of the head, the shoulders and the hands. ONLY the puppies are real-looking animals with fur, ears, a nose and color.")
HANDS = ("HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, "
         "ring, seam, fold, step or rim at the wrist and no change of thickness there. No gloves, no cuffs, no sleeves, no bracelets.")
NO_NAMES = ("NAMES LOCK: names such as HERO_V1, WORKER_G2 or PEANUT are only labels in this text; they are never written, printed or shown "
            "anywhere in the picture.")
FORMAT = ("Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with {shots} connected timed shots, "
          "natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. "
          "No narrator, background music, cartoon sound effects, subtitles, speech bubbles, logos, watermarks or unnecessary written labels. "
          "Besides the speech only these {kind} sounds are heard: {sound}. LIGHT, must match the starting frame in every shot: {light}")
ASK = "ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!"
CHAR_LOCK = ("MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual "
             "reference for every person. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white "
             "torso, two naturally attached slim white arms ending in simple rounded bare white hands, and two short white legs with rounded feet. "
             "The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny dark charcoal "
             "oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, no ears, no costume. Match the photograph's proportions, "
             "calm face and high-quality soft cinematic rendering; do not make anyone colorful, pink, beige, gray, 2D, anime-like, armless, faceless, "
             "human-skinned or a glass figurine. All people are the SAME uniformly pure-white species, each with exactly ONE individually identified, "
             "permanently consistent white-on-white distinctive feature. Render environments as richly textured dimensional cinematic 3D.")
SPECIES = ("the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small narrow torso, "
           "two slim attached arms with simple rounded bare hands, two short legs with rounded feet, two tiny oval eyes #222222 and one short flat "
           "mouth #222222, mouth interior #252525 only while speaking)")

# the one white marker of every person; the same words go into the prompts and into the character sheets
MARKER = {
    "HERO_V1": ("one plain white polo-shirt collar around the base of the head: two flat soft pointed collar flaps folded down, with a small open V in "
                "front; ONLY the collar, with no shirt, no buttons and no sleeves under it"),
    "WIFE_G1": ("long straight white hair: fine clearly combed white strands with a middle part, combed back and falling behind the shoulders to the "
                "middle of the back, the separate strands visible everywhere, also beside the face"),
    "WORKER_G2": "one plain white bib apron tied at the waist",
    "VISITOR_G4": "one white wide-brimmed sun hat with a low round crown and a plain flat brim, no ribbon, the brim sits above the eyes and never covers them",
    "GURU_G6": "one plain white terry-cloth sweatband, a flat ring all the way around the head above the eyes",
    "DRIVER_G7": ("one plain white cap with a short stiff front visor, sitting on the top of the head above the eyes, no badge and no emblem; "
                  "his body is completely bare white, the cap is the only thing he wears"),
}


def person(gid, role, size, persona):
    return (f"{gid} — {role}: {SPECIES}, {size}; exactly ONE white #FFFFFF marker and nothing else worn or attached: {MARKER[gid]}. {persona}")


PEANUT_LOOK = ("a small stocky English bulldog puppy with a short smooth red and white coat: warm red #B5622E over the back, both ears and around both "
               "eyes, clean white #F8F4EC on the muzzle, the stripe between the eyes, the chest, the belly and all four legs; a short wrinkled muzzle, "
               "a wide black nose #1E1A18, two small folded ears, round dark brown eyes #3A2418, a very short tail")
BUTTER_LOOK = ("a small slim mixed-breed puppy, clearly NOT a bulldog, with a long shaggy golden coat #D9A441 and a lighter cream chest #F1D9A0; a "
               "narrow scruffy muzzle, a small black nose #1E1A18, round dark brown eyes #3A2418, a long feathery golden tail; his ears never match: "
               "his own RIGHT ear stands straight up, his own LEFT ear hangs down")
PUPPY_ACT = ("Behaves like a real puppy: he walks on four legs, never talks, never moves his mouth like a person and never stands like a person.")
CHARS = {
    "HERO_V1": ("HERO_V1 — THE WHITE HERO, the only main protagonist: smooth opaque #FFFFFF body; large almost circular separate head (about half of "
                "total figure height); small tapered torso; exactly two narrow arms with simple rounded bare hands; two short sturdy rounded legs with "
                "small flat feet; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth #222222 on the head only (mouth "
                "interior #252525 during speech). In this story he has exactly ONE white marker, approved by the user: " + MARKER["HERO_V1"] + ". Kind, "
                "observant, slightly awkward, dry deadpan sarcasm. Signature acting: slightly tilts the giant head, pauses before speaking, lifts one "
                "small hand, takes short anxious steps."),
    "WIFE_G1": person("WIFE_G1", "THE HERO'S WIFE", "about 5% shorter than the hero",
                      "Warm, impulsive, notices small things and gives them meaning later. Signature acting: crouches down to animals, tilts her head, "
                      "her hair swings softly when she turns."),
    "WORKER_G2": person("WORKER_G2", "THE SHELTER WORKER", "same height as the hero",
                        "Tired, warm, dry humor, loves every dog in the building. Signature acting: kneels down to the dogs' height, sighs with her "
                        "shoulders, pauses before the honest part of a sentence."),
    "VISITOR_G4": person("VISITOR_G4", "THE ELEGANT VISITOR", "about 5% taller than the hero",
                         "Polite, picky, chooses a dog the way other people choose a handbag. Signature acting: very straight back, small precise "
                         "pointing gestures, tilts her hat when something disappoints her."),
    "GURU_G6": person("GURU_G6", "THE INTERNET DOG EXPERT", "about 5% taller than the hero",
                      "Loud, cheerful, performs for his phone and never really looks at the dogs. Signature acting: big smile, wide open-arm gestures, "
                      "quick poses."),
    "DRIVER_G7": person("DRIVER_G7", "THE VAN DRIVER", "about 5% taller than the hero",
                        "Practical, deadpan, in a hurry; not cruel, he only follows the list. Signature acting: stands very still, lifts things a "
                        "little to show them, blinks slowly instead of arguing."),
    "PEANUT": f"PEANUT — THE BULLDOG PUPPY: {PEANUT_LOOK}. Calm, sleepy, loyal. {PUPPY_ACT}",
    "BUTTER": f"BUTTER — THE OTHER PUPPY: {BUTTER_LOOK}. Hopeful, polite, wags at everybody. {PUPPY_ACT}",
    "PUPS": (f"PUPS — THE TWO PUPPIES TOGETHER, exactly two different animals. PEANUT: {PEANUT_LOOK}; calm, sleepy, loyal. BUTTER: {BUTTER_LOOK}; "
             "hopeful, polite, wags at everybody. BUTTER is as tall as PEANUT but much slimmer. A standing puppy reaches only to the top of a white "
             "character's short legs. They behave like real puppies: they walk on four legs, never talk, never move their mouths like people and never "
             "stand like people."),
}
VOICES = {
    "HERO_V1": ("HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural General American "
                "English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and grounded sincere endings; "
                "friendly, subtly awkward and emotionally expressive without cartoon shouting. Same exact voice, accent, pitch impression, resonance, "
                "articulation and speaking manner in every clip."),
    "WIFE_G1": ("WIFE_G1 (voice WIFE_V1) — young-adult feminine bright mid-range, warm and lively, soft smiling edge, General American English, natural "
                "quick pace that slows down when something touches her. One-off episode role voice; identical in every clip."),
    "WORKER_G2": ("WORKER_G2 (voice WORKER_V1) — adult feminine firm low-mid register, slightly tired and warm, dry understated humor, General American "
                  "English, unhurried pace with small honest pauses. One-off episode role voice; identical in every clip."),
    "VISITOR_G4": ("VISITOR_G4 (voice VISITOR_V1) — mature feminine mid-range, smooth and elegant, cool polite tone, General American English, precise "
                   "measured consonants. One-off episode role voice; identical in every clip."),
    "GURU_G6": ("GURU_G6 (voice GURU_V1) — young-adult masculine bright high-energy tenor, slightly raspy, General American English, fast cheerful "
                "salesman cadence. One-off episode role voice; identical in every clip."),
    "DRIVER_G7": ("DRIVER_G7 (voice DRIVER_V1) — adult masculine low gravelly baritone, dry and flat, General American English, short clipped "
                  "sentences without emotion. One-off episode role voice; identical in every clip."),
}
COLOR_LOCK = ("MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the identity reference for the white species. HERO BODY #FFFFFF; every guest body #FFFFFF; every "
              "person's single marker #FFFFFF; eyes and mouths #222222 (mouth interior during speech #252525). Only the puppies have color: red #B5622E "
              "and white #F8F4EC for PEANUT, golden #D9A441 and cream #F1D9A0 for BUTTER. Scene palette, locked exactly: {palette}. Lighting: {light} Keep "
              "white balance, exposure, contrast, shadow density, highlight warmth and saturation identical from the first to the last frame of this clip "
              "and consistent with adjoining clips in the same location. Neutral gray shading and mild reflected scene color on the white bodies is "
              "lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or glass look, no 2D painted "
              "style. Keep white markers readable through relief, silhouette and soft shadow, never gray or tinted.")
NO_MORPH = ("NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs and a stable "
            "identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearing or teleporting characters, "
            "extra arms or floating hands. Camera cuts never relocate or erase offscreen characters; they stay where last established until explicitly "
            "moved. Every shot's ending positions and prop ownership are the next shot's opening state. A prop stays in the identified hand or a clear "
            "resting place until a visible transfer. ANIMALS: there are exactly two puppies in the whole clip, PEANUT and BUTTER, never a third dog; "
            "each always has four legs, one tail and his own coat. When a puppy passes a person or the other puppy he is completely in front or completely "
            "behind, with clear distance, never through a body. Nothing new appears from behind a puppy. The puppies are healthy, clean and safe; nobody is "
            "rough with them.")
BACK_RULE = (" BACK VIEW RULE: seen from behind, every person has a completely smooth plain white back of the head and one smooth simplified back "
             "flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back of the head; only the one approved "
             "marker may be visible from behind. Follow the turnaround sheet saved with each character.")
HALF_BOWL = ("HALF-BOWL LOCK, the key picture of the whole film: when a puppy has eaten his half, one half of the round bottom of the bowl is bare shiny "
             "metal and the other half is still covered with brown kibble #8A5A34, with one clear straight line between them, like a half-moon. Then he "
             "stops, puts his nose on the rim and gently pushes the bowl with his nose toward his friend.")
# clip 1: bread instead of a bowl, and the puppies are found in the rain
HALF_BREAD = ("HALF-BREAD LOCK, the first time we see the key gesture of the whole film: there is exactly ONE half of a small round bread roll, with one "
               "clear straight cut side. PEANUT does not eat it. He puts his nose on it and gently pushes it over the cardboard toward his friend, in one "
               "slow, careful movement. The bread never doubles, never disappears and never becomes whole.")
BREAD_STILL = ("BREAD LOCK: there is exactly ONE flat half of a small round bread roll, its flat white cut side up, in front of PEANUT's paws. Nobody eats it, touches it or moves it in this clip. "
               "The bread never doubles, never disappears and never becomes whole.")
PUPS_SAFE = "The puppies are healthy, clean and safe; nobody is rough with them."
PUPS_COLD = ("The puppies are wet, cold and hungry but NOT hurt: no wounds, no blood, no dirt on their faces; nobody is rough with them.")
DIALOGUE_HEAD = ("EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes when the line "
                 "ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth shapes on anyone):")
SPEECH_RULE = (" SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. "
               "Nobody speaks before the first line, between the lines or after the last line; no other words are added. Puppies never speak.")
END_HOLD = " End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame."
CLOSING = "Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. " + ASK
FRAME_END = ("make the main character absolutely identical in appearance to the one on the reference picture attached "
             "(you can change position of the body and emotions only)")

# ---------------------------------------------------------------- locations
SHELTER = dict(
    desc=("realistic dimensional 3D corridor of a small, clean, old, friendly city dog shelter, exactly as in the starting frame: pale yellow wall tiles #E9DDB8, a light "
          "gray concrete floor #9A9C98, brown wooden ceiling beams, one long row of floor-level dog kennels with thin rounded painted light-blue metal bars #7FA7B8, and "
          "opposite them a plain tiled wall with a row of high windows. In the kennel of PEANUT and BUTTER a gray-blue fleece blanket #6F8FA6 lies on the floor; its barred "
          "door opens outward into the corridor. The other kennels are quiet background; no animals are visible in them. No legible signs or words anywhere."),
    palette=("bars #7FA7B8, wall tiles #E9DDB8, floor #9A9C98, ceiling beams #7A5638, blanket #6F8FA6, bowl steel #A9AEB3, kibble #8A5A34, food bag brown paper #C49A6C, "
             "blackboard #2E3A36, chalk #F2F0E8, phone and tripod #1E1E24"),
)
DAY = ("soft cool daylight #E6EEF2 from a row of high windows at the left, medium exposure, medium-low contrast, neutral white balance, soft contact shadows; "
       "daytime in every shot, no golden hour, no sunset.")
EVENING = ("evening: the high windows are dark blue #2A3A52, the corridor is lit by one round warm ceiling lamp #FFD9A0, the inside of the kennel is much dimmer; "
           "low-medium exposure, medium contrast, warm white balance; the same evening light in every shot, no daylight.")

NIGHT = ("night in steady rain: one cool street lamp #C9D6E2 high at the left, one round warm flashlight beam #FFE2B0 on the two puppies, dark blue "
         "surroundings #1E2A38; low exposure on the background, medium exposure on the puppies and faces, neutral white balance; the same night light "
         "in every shot, no daylight, no lightning.")
NIGHT_COLD = ("night in a heavy downpour. Until 2.4s the two puppies are lit only by the cool blue street lamp #C9D6E2 high at the left, a bright cold rim on their wet fur and on the rain; at 2.4s one round "
              "warm flashlight beam #FFE2B0 finds them from the right and stays on them to the end of the clip; dark blue surroundings #1E2A38; the faces are always clear and well lit, neutral white "
              "balance; no daylight, no lightning. The arriving flashlight is the only change of light in the clip.")
NIGHT_HUG = ("night in heavy rain: the cool blue street lamp #C9D6E2 shines from high at the left behind them and makes a cold rim on heads, fur and rain; the warm beam #FFE2B0 of the flashlight lying on the "
             "cardboard at the right lights the two puppies and the face of WORKER_G2; dark blue surroundings #1E2A38; the faces are always clear and well lit, neutral white balance; the same light in every "
             "shot, no daylight, no lightning.")
NIGHT_KENNEL = ("late evening in the rain, inside the kennel: until 7.6s one round warm ceiling lamp #FFD9A0 burns in the corridor beyond the bars; cool blue rain light #8FA9C4 from the high dark windows #2A3A52 falls "
                "through the bars in one long patch on the floor next to the door, with soft moving shadows of raindrops; at 7.6s the warm lamp goes out and only the cool blue rain light stays; the puppies' faces and eyes are "
                "always clear and readable; medium-low exposure, medium contrast. The lamp going out is the only change of light in the clip.")
HOME_EVENING = ("late evening at home in the rain: one warm floor lamp #FFD9A0 beside the sofa and the soft cool white light of the laptop screen #DCE8F5 on both faces; behind them a dark blue window #2A3A52 with raindrops; medium "
                "exposure, soft contrast, faces clear and evenly lit; the same evening light in every shot, no daylight.")
OPEN_SET = ("PICTURE ROLES: two scene pictures are attached. FRAME_COLD, the close view of the two freezing puppies alone, is the starting frame at 0.0 seconds and also shows exactly how both puppies look in "
            "this rain. FRAME_OPEN, with the two white people, the carrier and the same puppies, is only the reference for SHOT 2: the places of the four characters, the carrier and the flashlight. "
            "The rain in every shot is as heavy as in FRAME_COLD.")
ALLEY = dict(
    desc=("realistic dimensional 3D back entrance of a small closed shop at night in the rain, exactly as in the starting frame: a closed gray metal roller "
          "shutter #6E767D in a dark brick wall #5A4640, a narrow torn awning high above it, outside the starting picture, from which water drips, wet dark asphalt #2F343A with puddles. On the "
          "ground against the shutter lies one flat soaked piece of cardboard #A07C55. No legible signs, letters, numbers or logos anywhere."),
    palette=("shutter #6E767D, brick #5A4640, asphalt #2F343A, cardboard #A07C55, bread #C98F4E, carrier light-gray plastic #B8BEC4 with a steel wire door #A9AEB3, "
             "flashlight #1E1E24"),
)

HOME = dict(
    desc=("realistic dimensional 3D living room of a small cozy city flat in the evening, exactly as in the starting frame: one wide soft moss-green sofa #7E9B84 with two cushions, warm cream walls #E6D8C3, one window with "
          "raindrops, a floor lamp with a plain round shade, a wooden floor #A9794F and a low wooden coffee table #8A5A34 close in front of the sofa. On the table stands ONE open dark-gray laptop #2B2E33; the back of its lid is one plain empty dark surface without any logo, symbol or mark. No dog lives "
          "here: there is no bowl, no dog bed and no toy. No legible signs or words anywhere."),
    palette=("sofa #7E9B84, walls #E6D8C3, wooden floor #A9794F, coffee table #8A5A34, laptop #2B2E33, window #2A3A52, lamp shade #F3E3C2; in the photograph: cream-white bulldog puppy #F3EEE2, dark blue necktie #24324F, "
             "dark red cushion #8E2F3A, gold frame #C9A24B"),
)
KITCHEN_EVENING = ("late evening at home, the rain has just stopped: one round warm pendant lamp #FFD9A0 above the table lights the table, the bowl and both faces from above and from the front; behind them a dark blue window #2A3A52 with a "
                   "few last drops; medium exposure, soft contrast, faces clear and evenly lit; the same evening light in every shot, no daylight.")
KITCHEN = dict(
    desc=("realistic dimensional 3D kitchen of the same small cozy city flat in the evening, exactly as in the starting frame: ONE round light wooden table #B98A58 with two simple wooden chairs, warm cream walls #E6D8C3, a row of low "
          "moss-green kitchen cabinets #7E9B84 with a wooden top at the back, one plain cream fridge at the left, one window above the cabinets, one plain round pendant lamp above the table. On the table stands ONE brand-new small shiny steel "
          "dog bowl and nothing else. No dog lives here yet: no dog bed, no toy, no food. No legible signs or words anywhere."),
    palette=("table #B98A58, walls #E6D8C3, cabinets #7E9B84, fridge #EFE6D2, window #2A3A52, pendant lamp #F3E3C2, bowl steel #C4CACF"),
)
LOBBY_DAY = ("soft cool daylight #E6EEF2 through the glass front door and one high window, medium exposure, medium-low contrast, neutral white balance, soft contact shadows; faces clear and evenly lit from the front; daytime in every shot, "
             "no golden hour, no sunset.")
LOBBY = dict(
    desc=("realistic dimensional 3D entrance hall of the same small, clean, old, friendly city dog shelter, exactly as in the starting frame: the same pale yellow wall tiles #E9DDB8, light gray concrete floor #9A9C98 and brown wooden ceiling "
          "beams; ONE closed glass front door in a light-blue frame #7FA7B8 with bright daylight behind it; ONE long wooden reception counter #A9794F; behind the counter on the wall ONE old cream telephone with exactly ONE receiver lying in its "
          "cradle; against the opposite wall ONE small side table with ONE old coffee machine #8E9498; beside the counter an open passage into the corridor with the light-blue kennel bars far in the background. No legible signs or words anywhere."),
    palette=("wall tiles #E9DDB8, floor #9A9C98, ceiling beams #7A5638, door frame and bars #7FA7B8, counter #A9794F, coffee machine #8E9498, telephone #E8DFC8, paper #F6F4EC, pen #2B2E33"),
)
KITCHEN_SET = ("PICTURE ROLES: FRAME_11 is the starting frame at 0.0 seconds. The other attached scene picture (ROOM_KITCHEN) shows this same kitchen EMPTY; use it only for the walls, the cabinets, the window, the lamp and the table. There is "
               "only ONE table and only ONE bowl in the room; the camera and the light come from the starting frame.")
ONE_BOWL = ("ONE-BOWL LOCK: there is exactly ONE bowl in the whole clip. It is new, empty and shiny inside. It stays on its place in the middle of the table; it never moves, never doubles and is never filled.")
PUSH_OUT = ("HALF-BOWL LOCK, the key picture of the whole film: one half of the round bottom of the bowl, the LEFT half on PEANUT's side, is bare shiny metal and the RIGHT half is still covered with brown kibble #8A5A34, with one clear "
            "straight line between them, like a half-moon. PEANUT does not eat any more. He puts his nose on the left rim and pushes the bowl with his nose to the right; the heavy bowl really slides over the floor, slowly, "
            "until its full right half is outside the picture. It stays there.")
EXIT = dict(SHELTER, desc=SHELTER["desc"].replace("No legible signs", "At the far end the corridor opens into the bright entrance hall with the glass front door in a light-blue frame. No legible signs"))
KENNEL_EVENING = ("evening: no window and no lamp is visible in the picture, behind everybody is only the plain tiled wall; one round warm ceiling lamp #FFD9A0 in the corridor, behind the camera, shines through the bars into the kennel and lights the bowl, the puppy and the face of WORKER_G2 softly from "
                  "the front; long soft shadows of the bars lie on the floor; the back wall is dimmer; medium-low exposure, medium contrast, warm white balance; every face and the inside of the bowl are clear and readable; the same evening light in "
                  "every shot, no daylight.")
FLAT_EVENING = ("evening at home: one warm floor lamp #FFD9A0 beside the sofa and one round warm pendant lamp #FFD9A0 in the kitchen; dark blue evening #2A3A52 in the window, no rain; medium exposure, soft contrast, faces clear and evenly lit from the "
                "front; the same evening light in every shot, no daylight.")
FLAT = dict(
    desc=("realistic dimensional 3D open living room and kitchen of the same small cozy city flat in the evening, exactly as in the starting frame: warm cream walls #E6D8C3, a wooden floor #A9794F, at the left the row of low moss-green kitchen "
          "cabinets #7E9B84 with a wooden top, one tall plain cream fridge #EFE6D2 at their far end, one evening window with plain gray-brown curtains in the back wall, at the right ONE wide soft moss-green sofa #7E9B84 with two cushions, its back against the right wall, and a floor lamp with a plain round shade behind its far end; on the floor in front of the sofa, at its left, ONE small round cream dog bed #EADBC0 and ONE red rubber ball "
          "#B23A32, both brand-new. No bowl is visible. No legible signs or words anywhere."),
    palette=("walls #E6D8C3, wooden floor #A9794F, cabinets and sofa #7E9B84, dog bed #EADBC0, ball #B23A32, window #2A3A52, lamp shades #F3E3C2, doormat #8C6F4E"),
)
KITCHEN_FLOOR = dict(
    desc=("realistic dimensional 3D kitchen of the same small cozy city flat in the evening, exactly as in the starting frame, seen from the floor: a wooden floor #A9794F, behind it the row of low moss-green kitchen cabinets #7E9B84, the plain cream fridge #EFE6D2 at the left, one round warm pendant lamp and one plain dark blue evening window high in the middle between the two heads, no rain, warm cream walls #E6D8C3. On the floor stands ONE brand-new small shiny steel dog bowl. There is no second bowl and no other dog. No legible signs or words anywhere."),
    palette=("wooden floor #A9794F, cabinets #7E9B84, fridge #EFE6D2, walls #E6D8C3, bowl steel #C4CACF, kibble #8A5A34"),
)
GIVE_BACK = ("HALF-BOWL LOCK, the key picture of the whole film: one half of the round bottom of the bowl, the LEFT half, is bare shiny metal and the RIGHT half is still covered with brown kibble #8A5A34, with one clear straight line between them, like a "
             "half-moon. This is the half that PEANUT has left for his friend. BUTTER does not eat it. He puts his nose on the right rim and pushes the bowl with his nose to the LEFT; the heavy bowl really slides over the floor, slowly, until it stands on "
             "the empty half of the blanket where PEANUT always sat. The amount of kibble never changes.")
PUSH_LEFT = ("HALF-BOWL LOCK, the key picture of the whole film: when BUTTER has eaten his half, the RIGHT half of the round bottom of the bowl, on his side, is bare shiny metal and the LEFT half is still covered with brown kibble #8A5A34, with one clear "
             "straight line between them, like a half-moon. Then he stops, puts his nose on the right rim and pushes the bowl with his nose to the LEFT; the heavy bowl really slides over the floor, slowly, until it stands in front of the empty half of "
             "the blanket. The left half stays full of kibble; nobody eats it.")
PUSH_RIGHT = ("HALF-BOWL LOCK, the key picture of the whole film: when PEANUT has eaten his half, the LEFT half of the round bottom of the bowl, on his side, is bare shiny metal and the RIGHT half is still covered with brown kibble #8A5A34, with one clear "
              "straight line between them, like a half-moon. Then he stops, puts his nose on the left rim and pushes the bowl with his nose to the RIGHT; the bowl really slides over the floor, slowly, until it stands in front of the empty place beside "
              "him. The right half stays full of kibble; nobody eats it.")
PHOTO = ("PHOTO LOCK: the laptop screen shows one still photograph and nothing else: a chubby cream-white bulldog puppy with a very serious, strict, unimpressed face and one small dark blue necktie sits upright on a dark red "
         "velvet cushion; beside him stands one framed certificate with a round gold seal and plain gray lines instead of writing. It is a photograph: it never moves, never blinks, never scrolls and never leaves the screen. No "
         "letters, no numbers, no price and no buttons are visible on the screen.")

# ---------------------------------------------------------------- clips
CLIPS = [
    dict(  # ------------------------------------------------------------ 1
        cast=["DRIVER_G7", "WORKER_G2", "PUPS"], loc=ALLEY, light=NIGHT_COLD, half=True, gesture=BREAD_STILL, pups=PUPS_COLD, set_text=OPEN_SET, sound_kind="natural",
        sound=("a heavy downpour drumming on the metal shutter and splashing on the ground, heavy and close from the very first moment, a little softer under the spoken lines so that every word is clear; BUTTER's thin shivering whine at about 0.8s; the fast cold breath "
               "of the two puppies; from 1.9s two pairs of steps in the puddles coming closer; after the last line the small wire door of the carrier opening with one long creak"),
        state="this is the opening clip; there are no earlier events. Late at night two abandoned puppies are freezing in the rain behind a closed shop. Two people from the dog shelter are just finding them.",
        presence=("in the starting still — only PEANUT and BUTTER, alone. DRIVER_G7 and WORKER_G2 are offscreen until 5.0s, then both are visible in SHOT 2. Nobody else enters."),
        props=("The white cap belongs ONLY to DRIVER_G7 and the white bib apron ONLY to WORKER_G2: DRIVER_G7 wears no apron, his torso is one plain smooth white surface with no straps; "
               "WORKER_G2 wears no cap, the top of her head is bare. DRIVER_G7 holds ONE small light-gray plastic pet carrier by its top handle in the hand that is nearer to the puppies; it is EMPTY "
               "and clearly big enough for only one puppy. WORKER_G2 holds one small black flashlight in one hand; its beam lies on the puppies. On the cardboard, in front of PEANUT's front paws, "
               "lies one HALF of a small round bread roll, its flat white cut side up. There is no bowl."),
        staging=("CLOSE view from the wet ground, straight toward the shutter; the two puppies fill two thirds of the picture height. ON SCREEN: PEANUT left, sitting, leaning his body over his friend like a "
                 "small roof against the rain; BUTTER right, curled small under PEANUT's chin; both look at us; drops hang from their chins and ears, their breath makes small white clouds; dense "
                 "bright rain in front of and behind them, big drops splash around the cardboard. No people in the picture. Offscreen: DRIVER_G7 at the left, WORKER_G2 at the right. CAMERA AXIS LOCK: "
                 "every shot is filmed from this same side; DRIVER_G7 always left, PEANUT left of BUTTER in the middle, WORKER_G2 always right."),
        shots=[
            (0.0, 5.0, "BIG CLOSE-UP of the two freezing puppies, the camera glides extremely slowly closer: this is the most important picture of the clip, give it time. The downpour beats down on them. "
                       "Both shiver hard from head to paws. BUTTER whines, squeezes his eyes shut when a big drop hits his head, and crawls deeper under PEANUT's chin. PEANUT leans over him to keep the "
                       "rain off him; water runs over his wrinkled forehead and drips from his chin, but he does not move away. At 2.4s a warm flashlight beam finds them from the right; both blink and "
                       "slowly lift their big dark eyes to the light, afraid and hoping. The voice of DRIVER_G7 comes from outside the picture. Visible: only PEANUT, BUTTER and the bread."),
            (5.0, 8.5, "MEDIUM WIDE as in FRAME_OPEN: DRIVER_G7 stands at the left with the one small carrier, WORKER_G2 kneels at the right with the flashlight, the two shivering puppies press together "
                       "between them. WORKER_G2 cannot take her eyes off the puppies, then she lifts them to DRIVER_G7 and says it quietly. He looks at the carrier, not at the puppies, blinks once and "
                       "answers. Both puppies look from her up to him, as if they understood. Visible: DRIVER_G7, the carrier, PEANUT, BUTTER, WORKER_G2."),
            (8.5, 10.0, "BIG CLOSE-UP of the two puppies again: nobody speaks; the wire door of the carrier creaks open outside the picture. BUTTER quickly hides his face in PEANUT's neck; PEANUT holds still "
                        "over him and looks straight up at us. Visible: only PEANUT, BUTTER and the bread."),
        ],
        lines=[(2.7, 4.4, "DRIVER_G7", "offscreen, flat, practical, already in a hurry", "We have one cage. Pick one."),
               (5.3, 6.2, "WORKER_G2", "quiet, sure that he made a mistake", "There are two."),
               (6.5, 8.0, "DRIVER_G7", "dry, no emotion, as if it were obvious", "That's why I said pick.")],
        final=("Big close-up: PEANUT at the left leans over BUTTER at the right, BUTTER's face is hidden in his neck, PEANUT's big dark eyes look straight at us in the warm flashlight beam, heavy rain around "
               "them, the half bread roll untouched in front of his paws."),
        next_open=("the same rainy place a moment later, a low close view from the side along the wet cardboard: the half bread roll is large in the foreground, PEANUT's nose just touches it, BUTTER is "
                   "behind it, WORKER_G2 kneels close beside them at the right, DRIVER_G7 is a soft figure at the left in the background with the open empty carrier."),
    ),
    dict(  # ------------------------------------------------------------ 2
        cast=["DRIVER_G7", "WORKER_G2", "PUPS"], loc=ALLEY, light=NIGHT_HUG, half=True, gesture=HALF_BREAD, pups=PUPS_COLD, sound_kind="natural",
        sound=("steady heavy rain on metal and on the wet ground, a little softer under the spoken lines so that every word is clear; the fast cold breath of the two puppies; the bread sliding slowly over wet "
               "cardboard from 1.2s to 3.0s; one small whine from BUTTER at about 3.6s; in the hug one long relieved puppy breath and a wet tail beating softly on the cardboard"),
        state=("Two people from the dog shelter found two abandoned, freezing puppies behind a closed shop. The van driver has only one small carrier and wants to take only one. State carried in: the carrier is open and "
               "empty; the woman has laid her flashlight on the cardboard and has not answered him."),
        props=("The white cap belongs ONLY to DRIVER_G7 and the white bib apron ONLY to WORKER_G2: DRIVER_G7 wears no apron, his torso is one plain smooth white surface with no straps; WORKER_G2 wears no cap, the top of "
               "her head is bare. DRIVER_G7 holds ONE small light-gray plastic pet carrier in front of him with both hands, its wire door stands open; it is EMPTY and stays empty in this clip. One small black flashlight "
               "lies on the cardboard at the right edge from the first to the last frame, its warm beam lies on the puppies and on WORKER_G2; nobody picks it up. Both hands of WORKER_G2 are empty. On the cardboard, in "
               "front of PEANUT's nose, lies one HALF of a small round bread roll, its flat white cut side up. There is no bowl."),
        staging=("LOW view from the wet cardboard at the height of the puppies' noses, looking diagonally along the shutter, which runs into the depth at the right. ON SCREEN: the half bread roll in the big foreground a "
                 "little left of the middle; PEANUT left, his head lowered, his nose just touching the bread; BUTTER in the middle, close against PEANUT's side; WORKER_G2 kneels at the right, leaning down to them, both "
                 "eyes visible; DRIVER_G7 small and soft in the background at the left with the open carrier, facing us. CAMERA AXIS LOCK: every shot is filmed from this same side; DRIVER_G7 always at the left, PEANUT "
                 "left of BUTTER, WORKER_G2 always at the right."),
        shots=[
            (0.0, 4.6, "LOW CLOSE on the puppies and the bread, the camera almost still; nobody speaks, there is only rain: this is the most important picture of the clip, give it time. PEANUT shivers. He is hungry: he smells the "
                       "bread and looks at it for a moment. Then he does not eat; he looks at BUTTER and with his nose slowly pushes the half bread roll over the wet cardboard to BUTTER's paws. BUTTER smells it, does not "
                       "eat either, and lays his head on PEANUT's neck with a small whine. WORKER_G2 at the right does not move, she only watches. Visible: PEANUT, BUTTER, the bread, WORKER_G2, DRIVER_G7 soft in the "
                       "background."),
            (4.6, 6.2, "MEDIUM CLOSE on WORKER_G2 from the same side, still kneeling at the right, the two puppies in the lower left of the picture in front of her: her eyes are wide, she has understood; she says it almost "
                       "without voice and does not look away from the puppies. Visible: WORKER_G2, PEANUT, BUTTER."),
            (6.2, 10.0, "MEDIUM WIDE from the same side as the starting frame: DRIVER_G7 in the background lifts the one empty carrier a little and speaks. WORKER_G2 does not look at him. She leans forward and lays both bare arms gently "
                        "around the backs of BOTH puppies and draws them together against her apron, her big round head bent over them like a roof against the rain. Her arms stay outside their bodies. She answers calmly over "
                        "their heads. PEANUT closes his eyes, BUTTER rests his chin on her arm and his golden tail wags for the first time; both stop shivering. DRIVER_G7 slowly lowers the carrier and says nothing more. "
                        "Visible: WORKER_G2, PEANUT, BUTTER, the bread, DRIVER_G7 with the carrier in the background."),
        ],
        lines=[(4.8, 5.7, "WORKER_G2", "almost a whisper, her voice nearly breaks", "They saved half."),
               (6.5, 7.2, "DRIVER_G7", "from the background, flat, but quieter than before", "One cage."),
               (7.6, 9.4, "WORKER_G2", "calm, warm and final, she has decided", "Then they'll share. They know how.")],
        final=("WORKER_G2 kneels at the right and holds BOTH puppies in her two arms, PEANUT at the left with closed eyes, BUTTER at the right with his chin on her arm, the untouched half bread roll in front of them, warm "
               "flashlight on the three of them, cold blue rain all around; DRIVER_G7 stands small in the background at the left, the empty open carrier lowered."),
        next_open=("the next day in the bright shelter, a close view from the corridor floor: one round steel bowl in the foreground, half empty and half full, PEANUT behind it at the left, BUTTER at the right, both dry, "
                   "WORKER_G2 in the middle behind them with an empty paper bag, VISITOR_G4 at the right edge."),
    ),
    dict(  # ------------------------------------------------------------ 3
        cast=["WORKER_G2", "VISITOR_G4", "PUPS"], loc=SHELTER, light=DAY, half=True,
        sound="kibble crunching, the bowl sliding a little on the floor",
        state=("State carried in: last night WORKER_G2 found the two abandoned puppies in the rain and brought both of them to the shelter, although there was a cage only for one. "
               "Now it is day, they are dry. The shelter has run out of food for today: the two puppies share one last bowl."),
        props=("One large round dented steel bowl #A9AEB3 stands on the corridor floor in the foreground, between the puppies: its LEFT half, on PEANUT's side, is already empty, "
               "bare shiny metal; its RIGHT half, on BUTTER's side, is still full of brown kibble. WORKER_G2 holds one EMPTY brown paper food bag #C49A6C in both hands. "
               "VISITOR_G4 holds nothing. The kennel door behind them stands open."),
        staging=("Low close view from the corridor floor, looking slightly down into the bowl. ON SCREEN: PEANUT behind the bowl at the left, his muzzle at the rim; BUTTER behind "
                 "the bowl at the right, sitting politely, not eating, looking toward PEANUT; WORKER_G2 in the middle behind the puppies, in front of the open kennel, facing the "
                 "camera, the paper bag in her hands; VISITOR_G4 stands at the right edge of the picture, half cut by the edge, turned to the left. CAMERA AXIS LOCK: every shot is "
                 "filmed from this same side; PEANUT always left, BUTTER always right, VISITOR_G4 always at the right edge."),
        shots=[
            (0.0, 3.6, "LOW CLOSE VIEW, static: PEANUT licks the last crumbs from his empty left half and chews. WORKER_G2 turns the paper bag upside down, nothing falls out, and "
                       "she speaks to the puppies. BUTTER waits and does not eat. Visible: PEANUT, BUTTER, WORKER_G2, VISITOR_G4 in the background."),
            (3.6, 6.6, "THE SAME LOW VIEW, slow push-in on the bowl: PEANUT stops exactly at the middle line, puts his nose on the left rim and pushes the bowl a hand's width to "
                       "the right, to BUTTER. BUTTER looks at him, then lowers his muzzle and starts to eat. Nobody speaks. Visible: PEANUT, BUTTER, the bowl."),
            (6.6, 10.0, "MEDIUM from the same side: VISITOR_G4 bends down a little from the right, the wide brim of her hat above the puppies, and asks her question. WORKER_G2 in "
                        "the middle slowly turns her eyes from the visitor to the two puppies and says nothing. Visible: VISITOR_G4, WORKER_G2, PEANUT, BUTTER."),
        ],
        lines=[(0.4, 3.0, "WORKER_G2", "warm, tired, a small honest apology", "One bowl. Two of you. Sorry."),
               (7.2, 9.0, "VISITOR_G4", "polite, cool, a completely serious question", "Which one is the real breed?")],
        final=("Medium: VISITOR_G4 bent down at the right, WORKER_G2 in the middle with the empty bag, looking at the puppies; PEANUT at the left, BUTTER at the right with his "
               "muzzle over the bowl."),
        next_open=("a moment later, a high angle over the visitor's shoulder, looking down: her white hat and shoulder large at the right, on the floor PEANUT and BUTTER look up, "
                   "WORKER_G2 kneels at the left behind them; the bowl in front of them is now empty."),
    ),
    dict(  # ------------------------------------------------------------ 4
        cast=["WORKER_G2", "VISITOR_G4", "PUPS"], loc=SHELTER, light=DAY,
        sound="a tail beating softly against the floor",
        state=("The two puppies have just shared the last bowl, half and half. State carried in: an elegant visitor has asked which of them is the real breed; "
               "nobody has answered her yet."),
        props=("The round steel bowl on the floor in front of the puppies is now completely EMPTY, bare metal. WORKER_G2 and VISITOR_G4 hold nothing; there is no bag. The blanket "
               "lies on the floor in the open kennel behind them."),
        staging=("High angle close over the shoulder of the standing VISITOR_G4, looking down at the floor. ON SCREEN: her white hat and back fill the right side, large, slightly out "
                 "of focus, seen from behind; WORKER_G2 kneels at the left, both hands on her knees, both eyes visible; in the middle PEANUT sits at the left and BUTTER at the "
                 "right of him, both looking up; the empty bowl stands in front of them at the bottom. CAMERA AXIS LOCK: WORKER_G2 always left, the puppies in the middle, "
                 "VISITOR_G4 always at the right."),
        shots=[
            (0.0, 3.0, "HIGH ANGLE OVER THE SHOULDER, static: VISITOR_G4, seen from behind, slowly lifts the arm that is nearer to the puppies and points down at PEANUT. PEANUT "
                       "blinks at the hand. BUTTER thinks somebody means him and wags his whole back half. Nobody speaks. Visible: VISITOR_G4 from behind, PEANUT, BUTTER, WORKER_G2."),
            (3.0, 7.0, "MEDIUM on VISITOR_G4 from slightly below, she stands at the right in three-quarter view, her whole face visible under the brim, looking down to the left, the "
                       "plain yellow tiled wall behind her: she still points, then her eyes move to the other puppy and her head tilts, as if he were a wrong delivery. Visible: "
                       "VISITOR_G4 only."),
            (7.0, 10.0, "MEDIUM at the height of the puppies: WORKER_G2 kneels at the left with her hands on her knees, looks up to the right and answers very dryly. BUTTER beams and "
                        "wags even faster; PEANUT looks at him. Visible: WORKER_G2, PEANUT, BUTTER."),
        ],
        lines=[(3.6, 6.4, "VISITOR_G4", "decided, then mildly puzzled, like a customer in a shop", "That one. What brand is the other?"),
               (7.7, 8.7, "WORKER_G2", "very dry, flat, patient", "He's a dog.")],
        final=("Medium: WORKER_G2 at the left, hands on her knees, looking up without a smile; PEANUT sitting beside her, BUTTER at the right, happy, his tail in the air."),
        next_open=("a few minutes later, a view along the whole corridor: VISITOR_G4 stands at the right and holds PEANUT in both arms like a handbag, he is already asleep; WORKER_G2 "
                   "stands at the left; BUTTER sits on the floor between them and looks up at PEANUT."),
    ),
    dict(  # ------------------------------------------------------------ 5
        cast=["WORKER_G2", "VISITOR_G4", "PUPS"], loc=SHELTER, light=DAY,
        sound="one deep, slow, very loud puppy snore again and again",
        state=("The visitor wanted only the bulldog and was allowed to hold him. State carried in: PEANUT fell asleep in her arms within a minute; BUTTER is left on the floor and "
               "nobody has asked to hold him."),
        props=("VISITOR_G4 holds the sleeping PEANUT in both arms against her torso. WORKER_G2 holds nothing. The apron belongs ONLY to WORKER_G2: "
               "VISITOR_G4 wears nothing but her hat, her torso is one plain smooth white surface with no straps and no apron. BUTTER sits on the corridor floor. The kennel door stands open at the "
               "right behind VISITOR_G4; the blanket lies inside. No bowl is visible."),
        staging=("Eye-level view along the corridor: the row of kennels runs into the distance at the right, the wall with the high windows at the left. ON SCREEN: WORKER_G2 stands at "
                 "the left, turned to the right; VISITOR_G4 stands at the right, turned to the left, with PEANUT asleep in her arms, his eyes closed, his head and one paw hanging over "
                 "her arm; BUTTER sits low in the middle between them, looking up at PEANUT. CAMERA AXIS LOCK: every shot is filmed from this same side; WORKER_G2 always left, "
                 "VISITOR_G4 always right."),
        shots=[
            (0.0, 5.3, "MEDIUM-WIDE, static: PEANUT sleeps and snores like a small lawn mower, his loose cheeks flutter, and the brim of VISITOR_G4's hat trembles with "
                       "every snore. She stands very stiff and complains; WORKER_G2 answers without moving. Visible: WORKER_G2, BUTTER, VISITOR_G4 holding PEANUT."),
            (5.3, 8.4, "MEDIUM from the same side: VISITOR_G4 asks her next question and, after the last word, stretches both arms and passes the sleeping PEANUT to "
                       "WORKER_G2, who takes him with both arms; for a moment both hold him, then only WORKER_G2. Visible: WORKER_G2, VISITOR_G4, PEANUT."),
            (8.4, 10.0, "LOW MEDIUM from the same side: WORKER_G2 at the left holds PEANUT, who has not woken up. BUTTER stretches up from the floor and touches "
                        "PEANUT's hanging paw with his nose. Nobody speaks. Visible: WORKER_G2, PEANUT, BUTTER."),
        ],
        lines=[(2.2, 3.1, "VISITOR_G4", "stiff, offended", "He snores."),
               (3.7, 4.7, "WORKER_G2", "calm, matter-of-fact", "He's a bulldog."),
               (5.6, 7.3, "VISITOR_G4", "hopeful, polite, as in a shoe shop", "Do you have a quiet one?")],
        final=("Low medium: WORKER_G2 at the left with the sleeping PEANUT in both arms, BUTTER below them with his nose at PEANUT's hanging paw."),
        next_open=("later the same day, at the window wall of the corridor, from behind a phone on a small tripod at the left: GURU_G6 kneels with one arm around PEANUT and smiles at "
                   "the phone; BUTTER sits close at the right, leaning into the picture."),
    ),
    dict(  # ------------------------------------------------------------ 6
        cast=["GURU_G6", "PUPS"], loc=SHELTER, light=DAY,
        sound="small paws on the floor",
        state=("The visitor has left without a dog. State carried in: PEANUT is awake and back with BUTTER. An internet dog expert has come to the shelter, not to adopt but to "
               "film himself; the puppies were let out into the corridor for his video."),
        props=("One phone #1E1E24 stands on a small black tripod at the left in the foreground, its dark back toward us, its screen toward GURU_G6 and never visible to us; it does "
               "not move. GURU_G6 has one arm around PEANUT's back, his other hand rests on his knee. The kennels are behind the camera and are not visible. No bowl is visible."),
        staging=("Low view at the height of the puppies toward the tiled window wall of the corridor. ON SCREEN: at the far left in the foreground the dark back of the phone, out of "
                 "focus; right of it GURU_G6 kneels on both knees, facing the phone and us, both eyes visible; PEANUT sits close beside him in the middle, bored and sleepy; BUTTER sits "
                 "close beside PEANUT at the right and leans into the picture; the right half of the floor is empty. CAMERA AXIS LOCK: every shot is filmed from this same side; "
                 "GURU_G6 left, PEANUT in the middle, BUTTER right."),
        shots=[
            (0.0, 4.9, "MEDIUM-WIDE from behind the phone, static: GURU_G6 smiles at the phone, pats PEANUT, then notices BUTTER in the picture and waves him away with the "
                       "rounded hand from his knee while he talks to somebody behind the phone. BUTTER looks at the hand and wags. Visible: GURU_G6, PEANUT, BUTTER, the phone."),
            (4.9, 7.0, "LOW MEDIUM on the puppies from the same side: BUTTER politely stands up, takes three small steps to the right onto the empty floor and sits down alone. PEANUT "
                       "turns his head after him. Nobody speaks. Visible: PEANUT, BUTTER, GURU_G6's arm around PEANUT."),
            (7.0, 10.0, "MEDIUM-WIDE from behind the phone as in shot 1: GURU_G6 opens both arms to the phone in a big finishing pose, so PEANUT is free; PEANUT walks "
                        "straight to BUTTER at the right and sits down against him. GURU_G6 does not notice. Visible: GURU_G6, PEANUT, BUTTER, the phone."),
        ],
        lines=[(0.6, 2.0, "GURU_G6", "thrilled, to the phone", "This one gets views."),
               (2.5, 4.3, "GURU_G6", "quick, lower, to somebody behind the phone", "Can you move the other one?"),
               (7.5, 9.3, "GURU_G6", "big shining showman smile", "Perfect. Adopt, don't shop!")],
        final=("Medium-wide from behind the phone: GURU_G6 at the left with both arms open, smiling at the phone; at the right PEANUT and BUTTER sit pressed together, shoulder "
               "to shoulder."),
        next_open=("evening, from inside the closed kennel: BUTTER and PEANUT sit side by side with their backs to us and look out through the bars; outside in the lamplight "
                   "WORKER_G2 stands beside a small blackboard with a piece of chalk."),
    ),
    dict(  # ------------------------------------------------------------ 7
        cast=["WORKER_G2", "PUPS"], loc=SHELTER, light=EVENING, set_ref=True,
        sound="one short tap of chalk, a tail beating softly on the blanket",
        state=("The day is over and everybody has gone home without a dog. State carried in: all visitors looked only at PEANUT; BUTTER greeted every one of them with his tail."),
        props=("The barred kennel door is CLOSED and stays closed. On the wall across the corridor hangs one small blackboard #2E3A36, divided by one chalk line: in its left half a "
               "simple chalk drawing of a bulldog face with many short chalk strokes under it; in its right half a simple chalk drawing of a shaggy dog face with NOTHING under it, "
               "bare board. BOARD LOCK: the drawings and strokes are finished; nobody draws on the board, nothing on it moves, changes or is added, and there are no letters and no "
               "numbers. WORKER_G2 holds one short piece of white chalk in one hand."),
        staging=("View from INSIDE the closed kennel, camera low behind the puppies, looking out through the bars into the corridor. ON SCREEN, because we now look from the inside: "
                 "BUTTER sits at the left on the blanket and PEANUT at the right, both on OUR side of the bars with their backs to us, looking out; beyond the bars, at the left, "
                 "WORKER_G2 stands turned toward the board, both eyes visible between the bars; the blackboard hangs right of her, in the middle of the picture. The bars stay one "
                 "straight, rigid, unbroken row; nobody passes through them. CAMERA AXIS LOCK: every shot is filmed from inside the kennel; BUTTER always left, PEANUT always right."),
        shots=[
            (0.0, 4.2, "WIDE from inside the kennel, static: WORKER_G2 lowers the hand with the chalk, turns her face from the board to the puppies and tells them the result. Both "
                       "puppies listen; BUTTER's standing ear turns to her. Visible: BUTTER and PEANUT from behind, WORKER_G2, the blackboard."),
            (4.2, 7.6, "MEDIUM on WORKER_G2 behind the bars, from the same inside position: she looks down at BUTTER, looks for something kind to say and finds only a small promise. "
                       "Visible: WORKER_G2, the edge of the blackboard."),
            (7.6, 10.0, "LOW WIDE from behind the puppies as in shot 1, a little closer: at the sound of his name BUTTER's feathery tail beats on the blanket; then he leans his "
                        "head on PEANUT's shoulder and PEANUT leans back against him. Nobody speaks. Visible: BUTTER, PEANUT, WORKER_G2 soft in the background."),
        ],
        lines=[(1.0, 3.6, "WORKER_G2", "friendly, tired, a little proud for him", "Twenty-three people asked about Peanut today."),
               (4.9, 7.0, "WORKER_G2", "a careful pause after the name, then softly", "Butter... tomorrow, maybe.")],
        final=("From behind the puppies: BUTTER at the left leaning his head on PEANUT's shoulder at the right, two small backs against the warm light of the corridor; WORKER_G2 out of "
               "focus beyond the bars."),
        next_open=("night, straight from above: the two puppies lie curled together on the gray-blue blanket, BUTTER on the cold side next to the barred door; blue rain light from "
                   "the window falls across the floor, one lamp is still on in the corridor."),
    ),
    dict(  # ------------------------------------------------------------ 8
        cast=["WORKER_G2", "PUPS"], loc=SHELTER, light=NIGHT_KENNEL, set_ref=True,
        sound=("soft steady rain on the high windows, one small cold draft, PEANUT's slow sleepy breathing, small paws on the blanket; at 7.6s one dry click of a light switch; after it only the rain and a tail that beats twice "
               "softly on the blanket"),
        state=("Twenty-three people asked about PEANUT today and nobody asked about BUTTER. State carried in: the shelter is closed for the night, the puppies are locked in their kennel, and it rains again as on the night when they "
               "were found, when PEANUT kept the rain off BUTTER with his own body."),
        props=("The barred kennel door is CLOSED and stays closed. The gray-blue blanket lies on the kennel floor; between the blanket and the door is one strip of bare floor in the cold blue rain light, the cold side. WORKER_G2 is "
               "outside, in the corridor; her hands are empty and never reach through the bars. TAIL LOCK: PEANUT has only a tiny stub tail that stays hidden under him; the long feathery golden tail belongs ONLY to BUTTER. There is "
               "no bowl, no chalk and no blackboard in the picture."),
        staging=("HIGH ANGLE from the ceiling inside the closed kennel, looking steeply down. ON SCREEN: the blanket in the lower left part of the picture; PEANUT lies curled up asleep on it in the lower middle, his eyes closed; BUTTER sits awake "
                 "close to him at the left and looks at him; behind them, between the blanket and the door, the cold bare floor in blue rain light; behind it the closed barred door across the whole width; beyond the bars, outside, WORKER_G2 "
                 "kneels in the middle, her face turned to the puppies, both eyes visible between the bars. Her head is one plain smooth evenly lit white ball from the top to the chin, no shadow edge on the forehead, no cap. The bars stay one straight, rigid, unbroken row; nobody and nothing passes through them. CAMERA AXIS LOCK: every shot is "
                 "filmed from inside the kennel."),
        shots=[
            (0.0, 4.6, "HIGH ANGLE, almost still, give it time: a cold draft comes from the door and moves the fur on PEANUT's back; he shivers in his sleep. BUTTER looks at him, stands up, takes a few small steps behind him to the cold "
                       "side, lies down there on the edge of the blanket, between PEANUT and the door, and presses his side against him, so that the draft reaches only BUTTER. PEANUT stops shivering. WORKER_G2 watches from outside and says goodnight. "
                       "Visible: PEANUT, BUTTER, WORKER_G2 beyond the bars."),
            (4.6, 7.2, "MEDIUM CLOSE on WORKER_G2 beyond the bars, from inside the kennel at the height of her face: the same smooth white head with two small oval eyes and one short mouth; she looks down at BUTTER for a moment, then promises it to him, warmly; when the last word is said her eyes sink, "
                       "because she does not know if it is true. Visible: WORKER_G2, the bars."),
            (7.2, 10.0, "LOW CLOSE-UP of the two puppies on the blanket, camera at the height of their heads: at 7.6s the warm lamp clicks off and only the cool blue rain light is left on their fur. PEANUT sleeps. BUTTER is wide awake; "
                        "he believed her: he looks toward the door, his tail beats twice, then he lays his chin over PEANUT's back like a blanket, and his eyes stay open. Nobody speaks. Visible: only PEANUT and BUTTER."),
        ],
        lines=[(1.4, 4.0, "WORKER_G2", "very soft, tired, tender, a small pause between the two names", "Goodnight, Peanut. Goodnight, Butter."),
               (5.0, 6.7, "WORKER_G2", "warm, almost a whisper, the last two words a little uncertain", "Somebody's coming for you. I promise.")],
        final=("Low close-up in blue rain light: PEANUT asleep, BUTTER's chin on his back, BUTTER's big dark eyes open and shining, turned to the door."),
        next_open=("the same rainy evening in another home: from behind an open laptop on a low table we look at the faces of WIFE_G1 at the left and HERO_V1 at the right, side by side on a moss-green sofa, lit by the cool light of "
                   "the screen; rain runs down the window behind them."),
    ),
    dict(  # ------------------------------------------------------------ 9
        cast=["HERO_V1", "WIFE_G1"], loc=HOME, light=HOME_EVENING, set_text=("PICTURE ROLES: one attached picture is the starting frame at 0.0 seconds. The other attached scene picture (SCREEN_DOG) is ONLY the photograph on the laptop "
                                                                               "screen in SHOT 2; it is never a real dog in the room."), gesture=PHOTO, half=True,
        sound="soft rain on the window, one quiet tap on a laptop key, the sofa creaking a little when the hero sits up",
        state=("A new home, two new people. On a rainy evening HERO_V1 and his wife WIFE_G1 sit at home and look for a dog on the internet. State carried in: she has just opened a "
               "photograph and has fallen in love."),
        presence="in the starting still — HERO_V1 and WIFE_G1. Nobody else enters or leaves. There is no living animal; the only dog is a photograph on the laptop screen.",
        props=("The one open laptop stands on the coffee table and stays there; in SHOT 1 and SHOT 3 we see only the dark back of its lid, never the screen. The hands of HERO_V1 lie on his knees; WIFE_G1 holds nothing. The white "
               "collar belongs ONLY to HERO_V1, the long hair ONLY to WIFE_G1: he has a bare smooth round head without hair, she wears no collar."),
        staging=("View from behind the open laptop over the low coffee table, camera at the height of the faces. ON SCREEN: the dark back of the laptop lid low in the foreground in the middle, covering no face; WIFE_G1 sits on the sofa "
                 "at the left and leans far forward to the screen; HERO_V1 sits close beside her at the right, upright, his big head a little toward hers; both face us and look down at the screen, both pairs of eyes visible; the window with rain behind "
                 "them, the floor lamp at the right edge. CAMERA AXIS LOCK: WIFE_G1 always left, HERO_V1 always right."),
        shots=[
            (0.0, 4.2, "MEDIUM CLOSE from behind the laptop, a very slow push-in: WIFE_G1 holds her breath for a moment, then she lifts both rounded hands to her cheeks and leans so close to the screen that its light covers her whole face; she speaks as if "
                       "she had found a baby. HERO_V1 looks from the screen to her and back. Visible: WIFE_G1, HERO_V1, the back of the laptop."),
            (4.2, 6.9, "CLOSE on the laptop screen, straight from the front, static: the photograph fills the screen, the strict bulldog puppy with his necktie looks at us like a man who has found a mistake in a report. Almost one second of "
                       "silence, then the voice of HERO_V1 from outside the picture. Visible: only the laptop with the photograph; no hands and no people."),
            (6.9, 10.0, "MEDIUM CLOSE from behind the laptop as in shot 1: HERO_V1 is still being looked at by the photograph; he slowly sits up very straight and lays both hands neatly on his knees, as if his boss could see him. WIFE_G1 "
                        "notices nothing; she strokes the upper edge of the laptop lid with one rounded hand, as gently as a puppy's head. Nobody speaks. Visible: WIFE_G1, HERO_V1, the back of the laptop."),
        ],
        lines=[(0.9, 3.5, "WIFE_G1", "in love at first sight, breathless, very happy", "Look at that face! I need a bulldog."),
               (4.9, 6.4, "HERO_V1", "offscreen, dry, quietly worried", "He looks like my boss.")],
        final=("Medium close from behind the laptop: WIFE_G1 at the left leaning to the screen, one hand on the edge of the lid, dreaming; HERO_V1 at the right sitting unnaturally straight, both hands on his knees, looking at the "
               "screen with respect."),
        next_open=("a moment later from BEHIND the sofa: over its back we see the two heads from behind, HERO_V1 now at the left and WIFE_G1 with her long hair at the right, and between them on the table the shining laptop screen "
                   "with the same photograph."),
    ),
    dict(  # ------------------------------------------------------------ 10
        cast=["HERO_V1", "WIFE_G1"], loc=HOME, light=HOME_EVENING, set_text=("PICTURE ROLES: two scene pictures are attached. FRAME_10, the view from behind the sofa, is the starting frame at 0.0 seconds. FRAME_9, the view from the "
                                                                                "front, is only the reference for SHOT 2 and SHOT 3: the faces, the places of the two people and the room from the front."), gesture=PHOTO, half=True,
        sound="soft rain on the window, one quiet tap on a laptop key, one tiny creak of the sofa",
        state=("WIFE_G1 has fallen in love with a photograph of a bulldog puppy from an expensive breeder; HERO_V1 thinks the puppy looks like his boss. State carried in: they have just found the price of the puppy."),
        presence="in the starting still — HERO_V1 and WIFE_G1. Nobody else enters or leaves. There is no living animal; the only dog is a photograph on the laptop screen.",
        props=("The one open laptop stands on the coffee table and stays there. All hands are empty. The white collar belongs ONLY to HERO_V1, the long hair ONLY to WIFE_G1: he has a bare smooth round head without hair, she wears "
               "no collar."),
        staging=("View from BEHIND the sofa, camera a little above its back, looking toward the coffee table. ON SCREEN, because we now look from behind: HERO_V1 sits at the left and WIFE_G1 at the right, both seen from behind, their "
                 "big round heads above the back of the sofa; between the two heads, on the table, the shining laptop screen with the photograph, sharp. In SHOT 2 and SHOT 3 the camera is in FRONT of them, behind the laptop, as in "
                 "FRAME_9: there WIFE_G1 is at the left and HERO_V1 at the right. Nobody changes places."),
        shots=[
            (0.0, 3.3, "OVER THE BACK OF THE SOFA, static: HERO_V1 bends slowly forward until his big round head is almost at the screen, stops, and reads the price again; no mouth is visible, both faces are turned away from us. WIFE_G1 "
                       "does not move at all. Visible: HERO_V1 and WIFE_G1 from behind, the laptop screen between them."),
            (3.3, 6.2, "MEDIUM from the front as in FRAME_9: WIFE_G1 at the left turns her face to HERO_V1 and defends the puppy, proud, as if that explained everything; HERO_V1 at the right stares at the screen and does not blink. Visible: WIFE_G1, HERO_V1, the back of the laptop."),
            (6.2, 10.0, "MEDIUM CLOSE from the front, the same places: a long silent second; HERO_V1 looks down at himself, at his own small white body and his collar, then up at his wife, and admits it quietly. WIFE_G1 tilts her head to him with real pity and lays one rounded hand on his shoulder. Visible: WIFE_G1, HERO_V1."),
        ],
        lines=[(1.3, 2.7, "HERO_V1", "seen from behind, very quiet, hoping he has read it wrong", "Four thousand dollars?"),
               (3.8, 5.5, "WIFE_G1", "proud, completely serious", "He comes with a certificate."),
               (7.3, 8.9, "HERO_V1", "small, honest, a little hurt", "I don't have a certificate.")],
        final=("Medium close from the front: WIFE_G1 at the left with one hand on HERO_V1's shoulder, sorry for him; HERO_V1 at the right looking down at his collar."),
        next_open=("later in the kitchen of the same flat: a round wooden table with ONE shiny new steel dog bowl exactly in the middle, HERO_V1 and WIFE_G1 sit opposite each other and both look at the bowl."),
    ),
    dict(  # ------------------------------------------------------------ 11
        cast=["HERO_V1", "WIFE_G1"], loc=KITCHEN, light=KITCHEN_EVENING, set_text=KITCHEN_SET, gesture=ONE_BOWL, half=True, animals="none",
        sound="one last raindrop on the window sill, the quiet hum of a fridge, a soft touch of two hands",
        state=("WIFE_G1 wanted an expensive bulldog puppy from the internet; HERO_V1 was shocked by the price. We already know that two abandoned puppies who share everything wait in the city shelter; these two people do not know it. State carried in: "
               "later the same evening the rain has stopped. WIFE_G1 has already bought a dog bowl. Only one."),
        presence="in the starting still — HERO_V1 and WIFE_G1. Nobody else enters or leaves. There is no animal in this clip.",
        props=("ONE new shiny steel dog bowl stands exactly in the middle of the round table, empty. There is no laptop, no cup, no paper and no other thing on the table. The white collar belongs ONLY to HERO_V1, the long hair ONLY to WIFE_G1: he "
               "has a bare smooth round head without hair, she wears no collar."),
        staging=("Low view over the table, camera at the height of the table top, close to the bowl. ON SCREEN: the shiny empty bowl in the foreground in the middle, large and sharp; WIFE_G1 sits behind the table at the left, HERO_V1 sits behind the "
                 "table at the right, both turned a little toward each other and toward us, their faces above the bowl, both pairs of eyes visible; the pendant lamp above them, the window behind them. CAMERA AXIS LOCK: every shot is filmed from this "
                 "same side of the table; WIFE_G1 always left, HERO_V1 always right."),
        shots=[
            (0.0, 3.6, "LOW VIEW over the table, almost still: WIFE_G1 holds both rounded hands around the empty bowl, as if it were already warm, and looks into it like into a cradle; then she looks up at HERO_V1 and speaks. HERO_V1 looks at the bowl, "
                       "then at her. Visible: WIFE_G1, HERO_V1, the bowl."),
            (3.6, 7.2, "MEDIUM from the same side, a little higher and closer: HERO_V1 straightens his back, holds one rounded hand out over the bowl, as solemn as if they were signing a contract, and names his only condition. His hand stays there and "
                       "waits. WIFE_G1 listens. Visible: WIFE_G1, HERO_V1, the bowl between them."),
            (7.2, 10.0, "LOW VIEW over the table as in shot 1: one silent second; WIFE_G1 looks at the one bowl, then lays her rounded hand on his hand above it and gives her word. Their two hands stay together above the empty bowl; both look down into it. "
                        "Visible: WIFE_G1, HERO_V1, the bowl."),
        ],
        lines=[(1.2, 3.0, "WIFE_G1", "warm, a little dreamy, already in love with a dog she has not met", "Let's check the shelters first."),
               (4.2, 6.4, "HERO_V1", "friendly but firm, a small pause before the last word", "One dog. We agree? One."),
               (8.4, 8.9, "WIFE_G1", "soft, honest, a promise", "One.")],
        final=("Low view over the table: the empty shiny bowl large in the foreground, above it the two joined white hands, behind them WIFE_G1 at the left and HERO_V1 at the right, both looking into the one bowl."),
        next_open=("the next day in the entrance hall of the shelter, seen from inside: the shelter worker stands at the left beside an old steaming coffee machine; in front of the closed glass door in the middle stand WIFE_G1 and HERO_V1, who have "
                   "just come in."),
    ),
    dict(  # ------------------------------------------------------------ 12
        cast=["HERO_V1", "WIFE_G1", "WORKER_G2"], loc=LOBBY, light=LOBBY_DAY, animals="none",
        sound="a coffee machine that coughs and hisses, one small bell of the front door at the very beginning; at 7.6s, far away in the corridor, one short hopeful bark",
        state=("HERO_V1 and WIFE_G1 have promised each other to take one dog, only one. State carried in: it is the next day, they have just walked into the city shelter where the two puppies live. Every visitor before them wanted only the bulldog."),
        presence="in the starting still — HERO_V1, WIFE_G1 and WORKER_G2. Nobody else enters or leaves. No animal is visible; one dog is only heard, far away.",
        props=("The front door is already CLOSED behind the couple and stays closed. The old coffee machine on the side table lets out a small gray cloud of steam; it makes no coffee. WORKER_G2 holds one empty plain cream paper cup in one hand. "
               "HERO_V1 and WIFE_G1 hold nothing. The apron belongs ONLY to WORKER_G2, the collar ONLY to HERO_V1, the long hair ONLY to WIFE_G1."),
        staging=("Eye-level view from inside the hall toward the front door. ON SCREEN: WORKER_G2 stands at the left beside the coffee machine, turned to the couple and half toward us, both eyes visible; WIFE_G1 stands in the middle and HERO_V1 close "
                 "beside her at the right, both in front of the closed glass door, facing us and WORKER_G2; the end of the wooden counter at the right edge. CAMERA AXIS LOCK: every shot is filmed from this same side; WORKER_G2 always left, WIFE_G1 "
                 "in the middle, HERO_V1 right."),
        shots=[
            (0.0, 4.6, "MEDIUM-WIDE, static: the coffee machine coughs and puffs one small cloud between them; WORKER_G2 looks at it, then into her empty cup, then at the couple, and welcomes them with a tired, honest kindness. WIFE_G1 looks around, "
                       "full of hope; HERO_V1 politely waves the steam away with one hand. Visible: WORKER_G2, WIFE_G1, HERO_V1, the coffee machine."),
            (4.6, 7.2, "MEDIUM on the couple from the same side: HERO_V1 bends a little forward and asks quietly, a bit ashamed, as if he were asking for a discount; WIFE_G1 holds his arm with both hands and nods. Visible: WIFE_G1, HERO_V1."),
            (7.2, 10.0, "MEDIUM CLOSE on WORKER_G2 from the same side, the same smooth white head with two small oval eyes and one short mouth: for a moment she does not answer. Far away one dog barks once, hopefully. She turns her head toward the corridor, "
                        "her shoulders sink, because everybody asks for the same one; then she looks back and answers politely. Visible: WORKER_G2, the edge of the coffee machine."),
        ],
        lines=[(1.0, 4.0, "WORKER_G2", "dry, tired, warm underneath", "Welcome. Forty dogs, one broken coffee machine."),
               (5.0, 6.6, "HERO_V1", "careful, a small ashamed pause in the middle", "Do you have... a bulldog?"),
               (8.6, 9.3, "WORKER_G2", "polite, flat, she has said it many times", "Of course.")],
        final=("Medium close: WORKER_G2 at the left with the empty cup in her hand, her head a little lowered, looking at the couple outside the picture; the last steam of the coffee machine beside her."),
        next_open=("a minute later in the kennel corridor, from the height of the puppies, very low above the floor: at the right the red and white bulldog puppy and behind him the golden one sit in front of their open kennel; at the left WIFE_G1 "
                   "crouches down to them, HERO_V1 stands behind her."),
    ),
    dict(  # ------------------------------------------------------------ 13
        cast=["HERO_V1", "WIFE_G1", "PUPS"], loc=SHELTER, light=DAY,
        sound="two tails beating fast on the floor, one of them slower and slower at the end, then silence; one tiny breath through a puppy's nose",
        state=("HERO_V1 and WIFE_G1 have agreed on one dog and have asked for a bulldog. State carried in: WORKER_G2 has opened the kennel for them and has gone back to her papers. For the first time somebody kneels down to the two puppies."),
        props=("The barred kennel door stands wide open behind the puppies; the blanket lies inside at the right. ONE wide heavy old steel bowl with a few small dents, full of brown kibble, stands on the floor in front of PEANUT; nobody touches it and nobody eats in this clip. Both puppies sit completely in FRONT of the bars; no part of a body and no tail ever goes through or behind the bars. "
               "HERO_V1 and WIFE_G1 hold nothing. The collar belongs ONLY to HERO_V1, the long hair ONLY to WIFE_G1. TAIL LOCK: PEANUT has only a tiny stub tail; the long feathery golden tail belongs ONLY to BUTTER."),
        staging=("VERY LOW SIDE VIEW from the corridor, camera 25 cm above the floor, at the height of the puppies' eyes. ON SCREEN: at the left WIFE_G1 kneels on one knee, turned to the right to the puppies and half toward us, both eyes visible, "
                 "her head low above them; behind her at the left edge HERO_V1 stands, bent a little forward, his whole face visible; at the right of the middle PEANUT sits closest to WIFE_G1; BUTTER sits right beside him, farther to the right, and "
                 "stretches his neck to see over him; behind them the open kennel. CAMERA AXIS LOCK: every shot is filmed from this same side; the people always left, PEANUT in the middle, BUTTER always right."),
        shots=[
            (0.0, 3.8, "VERY LOW MEDIUM-WIDE, static: both puppies wag, BUTTER so hard that his whole back half moves. WIFE_G1 bends down to PEANUT, holds both rounded hands under his heavy cheeks and is enchanted. HERO_V1 looks satisfied. Visible: "
                       "WIFE_G1, HERO_V1, PEANUT, BUTTER."),
            (3.8, 7.0, "LOW MEDIUM from the same side, closer to WIFE_G1 and BUTTER: she notices BUTTER and holds out one open rounded hand to him. BUTTER stops wagging for a moment, because nobody has ever done that, then he stretches forward and lays his "
                       "chin into her hand and stays completely still. She asks who he is, and her voice gets softer. Visible: WIFE_G1, BUTTER, PEANUT."),
            (7.0, 10.0, "VERY LOW MEDIUM-WIDE as in shot 1: HERO_V1, from above, kindly and practically, reminds her. Her hand slowly slides out from under BUTTER's chin and goes back to her knee. BUTTER keeps his chin in the air exactly where the hand "
                        "was; his tail beats once more, slower, and stops. Visible: WIFE_G1, HERO_V1, PEANUT, BUTTER."),
        ],
        lines=[(1.0, 2.6, "WIFE_G1", "a happy little gasp, then melting", "Oh! He's perfect."),
               (5.0, 6.4, "WIFE_G1", "surprised, suddenly quiet and tender", "And who is this?"),
               (7.4, 9.0, "HERO_V1", "gentle, practical, not unkind", "That one's not a bulldog.")],
        final=("Very low medium-wide: BUTTER at the right with his chin still a little lifted, looking up at WIFE_G1, his tail lying still on the floor; PEANUT beside him looks at BUTTER, not at the people; WIFE_G1's hand is back on her knee."),
        next_open=("a moment later, a tight low picture of PEANUT alone with the steel bowl in front of him, its left half already eaten empty; close behind him the faces of WIFE_G1 at the left and HERO_V1 at the right; the picture ends right beside the "
                   "bowl, so we do not see who sits there."),
    ),
    dict(  # ------------------------------------------------------------ 14
        cast=["HERO_V1", "WIFE_G1", "PEANUT"], loc=SHELTER, light=DAY, half=True, gesture=PUSH_OUT, animals="one",
        sound="a steel bowl sliding over concrete; from outside the picture at the right a tail beating softly on the floor, it stops at 6.0s; at 9.2s one tiny whimper from PEANUT",
        state=("WIFE_G1 and HERO_V1 have decided on the bulldog. We know what he does with every bowl and for whom; they do not. State carried in: PEANUT has just eaten exactly his half; the friend he always saves the other half for sits right beside "
               "him, but outside this narrow picture."),
        presence=("in the starting still — HERO_V1, WIFE_G1 and PEANUT. Nobody else enters or leaves. The place at the right, beyond the edge of the picture, is never shown in any shot: no ear, no paw, no tail and no golden fur ever comes into "
                  "the picture."),
        props=("The same ONE wide heavy old steel bowl stands on the corridor floor in front of PEANUT, exactly half eaten: the left half bare metal, the right half brown kibble. HERO_V1 and WIFE_G1 hold nothing at the start. The collar belongs ONLY to HERO_V1, the "
               "long hair ONLY to WIFE_G1. TAIL LOCK: PEANUT has only a tiny stub tail."),
        staging=("TIGHT LOW CLOSE VIEW from the corridor floor, slightly from the front. ON SCREEN: PEANUT sits in the middle, large, his muzzle above the bowl; the bowl stands in front of him, large, a little right of the middle, its right rim already close to the right edge of the picture; close behind him the faces of WIFE_G1 at "
                 "the left and HERO_V1 at the right, both crouching, both looking down at PEANUT, both pairs of eyes visible; the right edge of the picture is close beside the bowl. CAMERA AXIS LOCK: every shot is filmed from this same side; WIFE_G1 "
                 "always left, HERO_V1 always right, PEANUT between them."),
        shots=[
            (0.0, 5.2, "TIGHT LOW CLOSE VIEW, static, the camera never follows the bowl: PEANUT stops eating, puts his nose on the left rim and slowly pushes the bowl to the right, until half of it has left the picture. Then he sits still, looks after it, to "
                       "the right, out of the picture, and waits. From there we hear a happy tail. WIFE_G1 watches only PEANUT and is touched by his good manners. Visible: PEANUT, the bowl, WIFE_G1, HERO_V1."),
            (5.2, 10.0, "MEDIUM from the same side, the camera a little higher: HERO_V1 takes PEANUT around the chest with both arms and lifts him slowly up to his collar; the tail outside the picture stops beating. HERO_V1 is relieved about the price of "
                        "dog food; WIFE_G1 strokes PEANUT's back. PEANUT looks at neither of them: he turns his head and looks down over HERO_V1's arm to the right, to the place we cannot see. Visible: WIFE_G1, HERO_V1, PEANUT in his arms."),
        ],
        lines=[(2.4, 4.6, "WIFE_G1", "charmed, she understands it completely wrong", "He pushed his bowl away. So polite."),
               (6.7, 8.6, "HERO_V1", "dry, relieved, already counting the savings", "Good. He's cheap to feed.")],
        final=("Medium: HERO_V1 at the right holds PEANUT in both arms, WIFE_G1 at the left has one hand on PEANUT's back, both content; PEANUT's face is turned away from them, to the right and down, looking back at somebody outside the picture."),
        next_open=("a few minutes later in the entrance hall, from the short end of the wooden counter: the adoption papers lie in the foreground under the flat hand of the shelter worker, who stands behind the counter at the right; HERO_V1 and "
                   "WIFE_G1 stand in front of it at the left."),
    ),
    dict(  # ------------------------------------------------------------ 15
        cast=["HERO_V1", "WIFE_G1", "WORKER_G2"], loc=LOBBY, light=LOBBY_DAY, animals="none",
        sound="an old telephone that rings loudly at 3.5s and again at 6.8s, a sheet of paper sliding on wood, one pen laid down on paper",
        state=("The couple has chosen the bulldog puppy; he waits in the kennel until the papers are signed. They have seen how he pushed his bowl away and thought that he was only polite. State carried in: WORKER_G2 is the only one who knows the "
               "truth, and she wants to tell them before it is too late."),
        presence="in the starting still — HERO_V1, WIFE_G1 and WORKER_G2. Nobody else enters or leaves. There is no animal in this clip.",
        props=("On the counter lie the adoption papers: a few cream sheets with plain gray lines instead of writing; under one paper clip a small folded photograph, only its plain empty back is visible. WORKER_G2 holds one dark pen in one hand and does not write; her "
               "other flat hand lies on the papers and holds them back. The telephone on the wall behind her keeps its ONE receiver in the cradle; nobody answers it. The coffee machine is not visible. HERO_V1 and WIFE_G1 hold nothing. The apron "
               "belongs ONLY to WORKER_G2, the collar ONLY to HERO_V1, the long hair ONLY to WIFE_G1."),
        staging=("View from the short end of the counter, camera a little above the counter top, the wooden counter runs from the foreground away from us. ON SCREEN: the papers in the foreground in the middle under the flat hand of WORKER_G2; "
                 "WORKER_G2 stands BEHIND the counter at the right, turned to the couple and half toward us, the telephone on the wall behind her; HERO_V1 stands in FRONT of the counter at the left, close to us; WIFE_G1 stands beside him, a little "
                 "farther away, between him and WORKER_G2 in the picture; all three faces large, all eyes visible. CAMERA AXIS LOCK: every shot is filmed from this same end of the counter; the couple always left, WORKER_G2 always right."),
        shots=[
            (0.0, 6.6, "MEDIUM three-shot, static: WORKER_G2 keeps her hand flat on the papers and finally begins the important sentence. At 3.5s the telephone rings behind her and cuts her last word off. HERO_V1 smiles apologetically and answers a question "
                       "that nobody has asked. Only WIFE_G1 has heard the word before it was cut: she tilts her head and looks at WORKER_G2, but says nothing. Visible: HERO_V1, WIFE_G1, WORKER_G2, the papers."),
            (6.6, 10.0, "MEDIUM CLOSE on WORKER_G2 behind the counter, from the same side, the same smooth white head with two small oval eyes and one short mouth: the telephone rings again. She looks at the couple, her mouth stays closed, and she decides: "
                        "her shoulders sink, she slowly lifts her hand off the papers and lays the pen on them. Then she says only the two words that are needed. Visible: WORKER_G2, the papers on the counter, the telephone."),
        ],
        lines=[(0.9, 3.7, "WORKER_G2", "careful, important, the last word breaks off in the middle", "Before you sign... they've always shared ev..."),
               (4.1, 5.9, "HERO_V1", "friendly, quick, apologetic", "We only have room for one."),
               (8.4, 9.2, "WORKER_G2", "quiet, defeated, polite", "Sign here.")],
        final=("Medium close: WORKER_G2 behind the counter, both hands off the papers, her head lowered; in the foreground the pen lies on the papers; the telephone behind her is silent."),
        next_open=("a few minutes later in the long kennel corridor, looking toward the exit: HERO_V1 walks away with the bulldog puppy in his arms, WIFE_G1 beside him with her long hair; at the right in the foreground the closed barred door, and "
                   "behind it the golden puppy alone."),
    ),
    dict(  # ------------------------------------------------------------ 16
        cast=["HERO_V1", "WIFE_G1", "PUPS"], loc=EXIT, light=DAY, half=True, gesture=GIVE_BACK,
        sound="a metal latch that clicks at 0.2s, slow soft steps on concrete that stop at 4.8s, a steel bowl sliding over concrete from 7.8s to 9.0s, then silence",
        state=("HERO_V1 and WIFE_G1 have signed the papers for the bulldog puppy. Only WIFE_G1 noticed that the shelter worker wanted to say something more. State carried in: the kennel door has just been closed; for the first time in their lives the two "
               "puppies are on different sides of the bars."),
        props=("HERO_V1 carries PEANUT against his chest in both arms from the first to the last frame. The barred kennel door is CLOSED and stays closed. Inside the kennel the ONE wide heavy old steel bowl with a few small dents stands on the floor in front of "
               "BUTTER, with exactly the half that PEANUT has left; the left half of the blue blanket is empty. WIFE_G1 holds nothing. BARS LOCK: BUTTER is completely BEHIND the closed bars, inside the kennel; no paw, ear, nose or tail goes through or in "
               "front of the bars. The collar belongs ONLY to HERO_V1, the long hair ONLY to WIFE_G1. TAIL LOCK: PEANUT has only a tiny stub tail; the long feathery golden tail belongs ONLY to BUTTER."),
        staging=("LOW VIEW along the corridor toward the exit, camera 50 cm above the floor, close to the kennel. ON SCREEN: at the right in the foreground, large, the closed bars and behind them BUTTER, standing, his face turned to the left after the others, the half-full bowl on the floor at the right of him in the picture; in the middle, a few steps away, WIFE_G1 has stopped and has turned back toward BUTTER, her whole face visible; at the left HERO_V1 stands with PEANUT in his arms and has turned back toward WIFE_G1, his face and both eyes visible; PEANUT looks to the right at BUTTER, his face visible; at the far end the bright exit. CAMERA AXIS LOCK: every shot is filmed from this same side; the people always left, the kennel of BUTTER always right."),
        shots=[
            (0.0, 3.8, "LOW MEDIUM-WIDE, static: the latch clicks. WIFE_G1 bends a little toward the bars and says goodbye with one small wave of her rounded hand. BUTTER wags twice, politely, but he does not look at her: he looks past her at PEANUT. PEANUT "
                       "looks back at him over the arm of HERO_V1. Visible: BUTTER behind the bars, WIFE_G1, HERO_V1, PEANUT."),
            (3.8, 7.2, "MEDIUM at the end of the corridor, the bright exit behind them: HERO_V1 has stopped, PEANUT in his arms, and speaks to WIFE_G1 kindly over his shoulder. She takes one step to him, then stops on the threshold and turns around once more; "
                       "her long hair swings around her in one soft wave. PEANUT still looks back. Visible: HERO_V1, PEANUT, WIFE_G1."),
            (7.2, 10.0, "LOW MEDIUM CLOSE into the kennel, what WIFE_G1 sees from the exit, the camera looks between two bars: BUTTER is alone. He has walked around the bowl and now stands at its right side. He puts his nose on the right rim and slowly pushes the half-full bowl to the left, onto the empty half of the "
                        "blanket. Then he sits down beside it, looks at the empty place and waits. Visible: BUTTER, the bowl, the empty half of the blanket."),
        ],
        lines=[(1.1, 2.4, "WIFE_G1", "soft, a little guilty, almost a whisper", "Bye, little one."),
               (4.4, 6.2, "HERO_V1", "gentle, he wants to believe it himself", "Come on. He'll find someone.")],
        final=("Low medium close between the bars: the bowl with its right half full of kibble stands on the empty left half of the blanket; BUTTER sits beside it at the right, quiet, and looks at the place where nobody sits."),
        next_open=("the same evening, from the corridor close to the bars, low above the floor: inside the dim kennel WORKER_G2 kneels in the middle and has just put down one completely full steel bowl; the golden puppy sits alone at the right, the left half "
                   "of the blue blanket is empty."),
    ),
    dict(  # ------------------------------------------------------------ 17
        cast=["WORKER_G2", "BUTTER"], loc=SHELTER, light=KENNEL_EVENING, half=True, gesture=PUSH_LEFT, animals="butter",
        sound="a heavy steel bowl put down on concrete at the very beginning, a puppy crunching kibble that stops at 5.0s, the bowl sliding over concrete from 5.4s to 6.6s, one long breath through a puppy's nose at 9.3s",
        state=("For the first time in his life BUTTER is alone: his friend was adopted this morning. All their lives the two puppies had one bowl for two and shared it exactly in half. State carried in: it is evening. WORKER_G2 had to give them half portions for "
               "weeks; tonight she can give one puppy a whole bowl."),
        presence="in the starting still — WORKER_G2 and BUTTER. Nobody else enters or leaves. The left half of the blanket is empty in every shot.",
        props=("ONE wide heavy old steel bowl with a few small dents stands on the floor in the middle, in front of the blanket; at the start it is completely FULL of brown kibble. WORKER_G2 has just let go of it and holds nothing. The gray-blue blanket is wide "
               "enough for two; only its right half is used. The kennel door is closed behind the camera. BARS LOCK: the camera looks between two bars; one soft blurred bar stands at the left edge and one at the right edge of the picture; BUTTER, the bowl and "
               "WORKER_G2 are all inside the kennel, behind the bars, and nothing goes through them. TAIL LOCK: BUTTER has ONE long feathery golden tail."),
        staging=("LOW VIEW from the corridor through the gap between two bars, camera 40 cm above the floor. ON SCREEN: in the foreground in the middle the full bowl, we look slightly down into it; at the right behind it BUTTER sits on the right half of the "
                 "blanket, turned to the bowl, his face visible; at the left the blanket is empty; behind the bowl, in the middle, WORKER_G2 kneels on both knees, turned to BUTTER and half toward us, both eyes visible. CAMERA AXIS LOCK: every shot is filmed "
                 "from this same side; BUTTER always right, the empty place always left, WORKER_G2 in the middle behind them."),
        shots=[
            (0.0, 3.8, "LOW MEDIUM through the bars, static: WORKER_G2 takes her hands off the full bowl, puts them on her knees and offers it to him as if it were a birthday. BUTTER has never seen a whole bowl. He looks at it, then at the empty half of the "
                       "blanket, then at her. Visible: BUTTER, WORKER_G2, the full bowl, the empty blanket."),
            (3.8, 7.0, "LOW CLOSE on the bowl and BUTTER from the same side, a little later: the right half of the bowl is already eaten and bare. He takes the last piece on his side, stops exactly at the straight line, puts his nose on the right rim and "
                       "slowly pushes the bowl to the left, in front of the empty half of the blanket. Visible: BUTTER, the bowl, the empty blanket."),
            (7.0, 10.0, "LOW MEDIUM as in shot 1: WORKER_G2 looks at the bowl in front of nobody and her shoulders sink. She tells him the truth. BUTTER turns around once, lies down on his own half of the blanket with his face toward us, toward the door, puts "
                        "his chin on his paws and keeps his eyes open. Visible: BUTTER, WORKER_G2, the half-full bowl in front of the empty place."),
        ],
        lines=[(0.9, 2.7, "WORKER_G2", "warm, trying to sound festive", "All yours tonight, Butter."),
               (7.4, 9.0, "WORKER_G2", "very quiet, honest, it hurts her too", "He's not coming back, buddy.")],
        final=("Low medium through the bars: BUTTER lies at the right with his chin on his paws and looks straight at the door; at the left the bowl with its left half full of kibble stands in front of the empty half of the blanket; WORKER_G2 kneels behind "
               "them with lowered shoulders."),
        next_open=("the same evening in the small flat of the couple, from the doormat, at the height of the bulldog puppy: he sits on the doormat in the foreground and looks back over his shoulder toward the door; behind him HERO_V1 and WIFE_G1 stand in their "
                   "warm living room and show him his new home."),
    ),
    dict(  # ------------------------------------------------------------ 18
        cast=["HERO_V1", "WIFE_G1", "PEANUT"], loc=FLAT, light=FLAT_EVENING, animals="peanut",
        sound="a front door that closes softly at 0.3s, small claws on a wooden floor, the soft puff of a sofa cushion at 6.0s, one deep satisfied puppy sigh at 9.4s",
        state=("HERO_V1 and WIFE_G1 have adopted the bulldog puppy today. They are happy and proud and do not know that he had a friend. State carried in: the same evening; they have just brought him home and the front door closes behind him."),
        presence="in the starting still — HERO_V1, WIFE_G1 and PEANUT. Nobody else enters or leaves.",
        props=("ONE brown doormat lies in the foreground. ONE small round cream dog bed and ONE red ball lie on the floor in front of the sofa, at its left end. HERO_V1 and WIFE_G1 hold nothing. PEANUT wears nothing, no leash and no collar. The white collar belongs "
               "ONLY to HERO_V1, the long hair ONLY to WIFE_G1. TAIL LOCK: PEANUT has only a tiny stub tail."),
        staging=("VERY LOW VIEW from the front door into the flat, camera 30 cm above the floor, at the height of PEANUT. ON SCREEN: in the foreground at the right, large, PEANUT sits on the doormat with his back half to us and has turned his head back over his "
                 "shoulder toward us, toward the door, his whole face visible; behind him in the middle HERO_V1 stands and faces us, one arm stretched out toward the kitchen at the left; WIFE_G1 stands close beside him at the right, bent forward to PEANUT, both "
                 "faces fully visible; at the left the green kitchen cabinets, at the right the green sofa with the small dog bed. CAMERA AXIS LOCK: every shot is filmed from the side of the front door; the kitchen always left, the sofa always right."),
        shots=[
            (0.0, 3.6, "VERY LOW MEDIUM-WIDE, static: the front door closes. PEANUT looks back at it, as if somebody else still had to come in. HERO_V1 presents the kitchen like a hotel guide, with one small elegant movement of his arm; WIFE_G1 claps her rounded "
                       "hands together without a sound. Then PEANUT gets up and walks past both of them. Visible: PEANUT, HERO_V1, WIFE_G1."),
            (3.6, 6.8, "LOW MEDIUM at the sofa from the same side: HERO_V1 points generously at the sofa. PEANUT walks past the new dog bed and the ball without a look, climbs up on the sofa, first the front paws, then the heavy back half, turns around once and "
                       "drops down exactly in the middle. Visible: HERO_V1, PEANUT, the sofa, the dog bed."),
            (6.8, 10.0, "LOW MEDIUM from the same side: HERO_V1 now sits on the floor in the much too small dog bed, his knees pulled up, his hands on his knees, and looks straight ahead with great dignity. PEANUT lies stretched out on the whole sofa above him. "
                        "WIFE_G1 stands at the far end of the sofa beside the floor lamp and looks from one to the other. Visible: HERO_V1, PEANUT, WIFE_G1."),
        ],
        lines=[(1.0, 2.4, "HERO_V1", "proud, like a hotel guide", "This is your kitchen."),
               (4.0, 5.2, "HERO_V1", "generous, friendly", "That's your sofa."),
               (7.6, 9.0, "HERO_V1", "flat, deadpan, he has accepted his fate", "That was my sofa.")],
        final=("Low medium: HERO_V1 sits in the tiny dog bed on the floor at the left, PEANUT lies on the sofa behind him at the right, his chin on the armrest, and looks toward us, toward the front door; WIFE_G1 stands at the far end of the sofa beside the floor lamp."),
        next_open=("a little later on the kitchen floor of the same flat: the new shiny bowl large in the foreground in the middle, its left half already eaten; the bulldog puppy at the left behind it; behind him WIFE_G1 and HERO_V1 crouch side by side; the "
                   "place at the right of the bowl is empty."),
    ),
    dict(  # ------------------------------------------------------------ 19
        cast=["HERO_V1", "WIFE_G1", "PEANUT"], loc=KITCHEN_FLOOR, light=FLAT_EVENING, half=True, gesture=PUSH_RIGHT, animals="peanut",
        sound="a puppy crunching kibble that stops at 1.2s, the bowl sliding over a wooden floor from 7.0s to 8.4s, one tiny questioning puppy whine at 9.2s",
        state=("HERO_V1 and WIFE_G1 have a bulldog puppy since today and do not know that he had a friend. We know what the half bowl means; they do not. State carried in: his first dinner in the new home; for the first time nobody waits for the other half."),
        presence="in the starting still — HERO_V1, WIFE_G1 and PEANUT. Nobody else enters or leaves. The place at the right of the bowl stays empty in every shot.",
        props=("ONE new small shiny steel bowl stands on the wooden floor in the foreground, almost exactly half eaten: the left half bare metal, the right half brown kibble. HERO_V1 and WIFE_G1 hold nothing. PEANUT wears nothing. The white collar belongs ONLY to HERO_V1, "
               "the long hair ONLY to WIFE_G1. TAIL LOCK: PEANUT has only a tiny stub tail."),
        staging=("FLOOR VIEW, camera 25 cm above the wooden floor, straight in front of the bowl, looking slightly down into it. ON SCREEN: the bowl in the foreground in the middle, large and sharp; PEANUT sits at the left behind it, his muzzle above the left half; the "
                 "floor at the right of the bowl is clearly EMPTY, wide enough for a second puppy; behind them, side by side, WIFE_G1 at the left and HERO_V1 at the right crouch and watch him like parents, both faces and all four eyes visible; the green "
                 "cabinets behind them. CAMERA AXIS LOCK: every shot is filmed from this same side; PEANUT always left, the empty place always right."),
        shots=[
            (0.0, 4.2, "FLOOR VIEW, static: PEANUT eats the last piece of his half and stops exactly at the straight line, as if somebody had drawn it with a ruler. He licks his nose and sits still. WIFE_G1 leans forward and worries. Visible: PEANUT, the bowl, WIFE_G1, "
                       "HERO_V1."),
            (4.2, 10.0, "FLOOR VIEW from the same side, a little closer, static: HERO_V1 explains it with complete confidence. Right after his last word PEANUT puts his nose on the left rim and slowly pushes the bowl to the right, in front of the empty place. Then he "
                        "sits down, looks at the empty place and waits. HERO_V1 and WIFE_G1 lean to the right, look at the empty floor, then at each other; they do not understand. Visible: PEANUT, the bowl, the empty place, WIFE_G1, HERO_V1."),
        ],
        lines=[(1.8, 2.8, "WIFE_G1", "quiet, worried", "Is he full?"),
               (4.6, 5.6, "HERO_V1", "confident, an expert since this morning", "He's a bulldog."),
               (5.8, 6.8, "HERO_V1", "certain, final", "They're never full.")],
        final=("Floor view: the bowl with its right half full of kibble now stands at the right in front of the empty place; PEANUT sits at the left and looks at the empty place, to the right; behind him WIFE_G1 and HERO_V1 look at each other."),
        next_open=("at the same time in the kennel, the same floor view as a mirror: the old dented bowl large in the foreground, its right half eaten; the golden puppy at the right behind it; the place at the left is empty; WORKER_G2 sits on the floor behind "
                   "them."),
    ),
    dict(  # ------------------------------------------------------------ 20
        cast=["WORKER_G2", "BUTTER"], loc=SHELTER, light=KENNEL_EVENING, half=True, gesture=PUSH_LEFT, animals="butter",
        sound="a steel bowl sliding over concrete at 0.4s, again at 3.6s and again from 7.4s to 8.8s; far away one single drop of water",
        state=("BUTTER is alone since this morning. He has eaten exactly his half and has left the other half for his friend, as always. State carried in: it is later the same evening; at this very moment, in another part of the city, his friend does exactly the "
               "same thing. WORKER_G2 has come back because BUTTER has not touched the rest."),
        presence="in the starting still — WORKER_G2 and BUTTER. Nobody else enters or leaves. The left half of the blanket is empty in every shot.",
        props=("The same ONE wide heavy old steel bowl with a few small dents stands on the kennel floor in the foreground, exactly half eaten: the right half bare metal, the left half brown kibble. Nobody eats in this clip. WORKER_G2 holds nothing. No bars stand between "
               "the camera and the puppy: the camera is INSIDE the kennel. TAIL LOCK: BUTTER has ONE long feathery golden tail."),
        staging=("FLOOR VIEW inside the kennel, camera 25 cm above the concrete floor, straight in front of the bowl, looking slightly down into it, the mirror picture of the kitchen in the clip before. ON SCREEN: the bowl in the foreground in the middle, large and "
                 "sharp; BUTTER sits at the right behind it on the right half of the blanket, his nose close to the right rim; at the left the blanket is clearly EMPTY, wide enough for a second puppy; behind them in the middle WORKER_G2 sits on the floor, bent "
                 "forward to BUTTER, her whole face and both eyes visible; behind her the pale yellow tiles. CAMERA AXIS LOCK: every shot is filmed from this same side; BUTTER always right, the empty place always left."),
        shots=[
            (0.0, 5.2, "FLOOR VIEW, static: BUTTER pushes the bowl with his nose to the left, in front of the empty place, and looks at it. WORKER_G2 speaks to him gently, like to a child that does not want to sleep, and with both closed rounded hands slides the "
                       "bowl back to the right, in front of him. Visible: BUTTER, WORKER_G2, the bowl, the empty blanket."),
            (5.2, 10.0, "FLOOR VIEW from the same side, a little closer, static: she tries it with a joke. BUTTER listens politely, one ear up, one ear down. Then he puts his nose on the right rim and pushes the bowl to the left again, just as slowly, to exactly "
                        "the same spot. WORKER_G2 does not push it back any more. Both look at the empty place. Visible: BUTTER, WORKER_G2, the bowl, the empty blanket."),
        ],
        lines=[(1.8, 3.4, "WORKER_G2", "tender, patient", "Butter, you have to eat."),
               (5.6, 7.0, "WORKER_G2", "a small tired joke that does not work", "Half is not dinner.")],
        final=("Floor view: the bowl with its left half full of kibble stands at the left in front of the empty half of the blanket; BUTTER sits at the right and looks at the empty place, to the left; WORKER_G2 behind them looks at it too, her hands on her knees."),
        next_open=("the next day in a pet shop, low view up along high shelves full of plain food bags: the seller with a white necktie holds up one golden bag like a bottle of expensive wine; HERO_V1 stands in front of him with the bulldog puppy."),
    ),
]
# the pictures exactly as they went into Flow: free preparation pictures and starting frames with their later corrections.
# Keys are clip numbers; in Flow the frames of clips 3-7 are still named FRAME_1-FRAME_5. Clip 1 is FRAME_COLD (FRAME_OPEN is the reference for its second picture), clip 2 is FRAME_HUG.
# Clips 11-20 are written before Flow (29.12.2026); every free correction typed there is added to the same list.
FLOW = json.loads((HERE / "flow_texts.json").read_text(encoding="utf-8"))
# the free picture of the empty kennel may go in as the fourth ingredient only where two characters are attached
SET_TEXT = ("SET LOCK: one of the attached pictures (ROOM_INSIDE) shows this same kennel EMPTY, seen from inside. Use it only for the walls, the bars, the blanket and the floor; the camera and the light "
            "come from the starting frame.")

# ---------------------------------------------------------------- free preparation pictures (Nano Banana, 0 credits)
SHEET = ("Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the same height and "
         "scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body and same proportions in every view, "
         "with only this one white marker: {marker}. Relaxed neutral pose, arms at the sides, plain light-grey background, soft even light. Between the eyes and the "
         "mouth the face is smooth and empty like an egg; the sides of the head are smooth and empty. Every arm runs into its simple rounded bare hand as one smooth white "
         "shape, with no line at the wrist. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back of the head. No clothes "
         "other than the marker, no props, no text, no labels, no watermark.")
PORTRAIT = ("Exactly the same character as in the attached picture: same huge round smooth white #FFFFFF head, same two small dark oval eyes #222222, same short flat dark "
            "mouth #222222, same small smooth white torso and simple rounded bare hands. Add only ONE thing, in the same white material: {marker}. {pose} Front view from "
            "the knees up, looking at the camera, plain light-grey background, soft even light. Between the eyes and the mouth the face is smooth and empty like an egg; the "
            "sides of the head are smooth and empty. No wrinkles, no eyebrows, no other clothes, no props, no text.")


def prep_person(day, gid, pose):
    return [(f"ДЕН {day}: {gid}, PORTRAIT", PORTRAIT.format(marker=MARKER[gid], pose=pose)), (f"ДЕН {day}: {gid}, BODY", SHEET.format(marker=MARKER[gid]))]


ROOM_ALLEY = ("16:9 cinematic still in a soft high-quality 3D animated family film style, EMPTY place without people and animals: the back entrance of a small closed shop at night in "
              "steady rain. Low camera, 40 cm above the ground, straight toward a closed gray metal roller shutter #6E767D in a dark brick wall #5A4640. Above it a narrow torn awning, "
              "water drips from its edge. Wet dark asphalt #2F343A with puddles. On the ground against the shutter, in the middle, one flat soaked piece of cardboard #A07C55. One cool "
              "street lamp from high at the left, dark blue surroundings. Free empty ground at the left and at the right. No signs, text, letters, numbers, logos or watermarks.")
ROOM_ALLEY_NEAR = "16:9 cinematic still in the same soft high-quality 3D animated family film style: exactly the same empty rainy place at night as in the attached picture, the same gray metal roller shutter, the same dark brick wall, the same wet asphalt and the same soaked cardboard, but now the camera has moved VERY CLOSE and low, about 35 cm above the ground and only one and a half meters from the cardboard. The flat soaked piece of cardboard #A07C55 lies on the ground in the middle foreground and is wide, almost half of the picture width. Behind it only the lower half of the shutter fills the middle of the background, with a strip of brick wall at the left and at the right. The awning itself is out of the picture; only drops fall from above. Free wet ground at the left and at the right of the cardboard. Steady rain, small puddles, cool light from high at the left, soft and clear enough to see every detail. EMPTY place without people and animals. No signs, text, letters, numbers, logos or watermarks."
PREP = [
    *FLOW["prep"],
    *prep_person(2, "DRIVER_G7", "He stands very still, practical and unimpressed."),
    ("ДЕН 2: ALLEY_FAR, празното място под дъжда отдалече", ROOM_ALLEY),
    ("ДЕН 2: ROOM_ALLEY, същото място отблизо (съставка: ALLEY_FAR; образец за кадрите на клипове 1 и 2)", ROOM_ALLEY_NEAR),
    tuple(FLOW["prep_open"]),
    *prep_person(2, "HERO_V1", "He is calm, friendly and slightly awkward."),
    *prep_person(2, "WIFE_G1", "She is warm and lively, her head slightly tilted."),
    *map(tuple, FLOW["prep_home"]),
    *map(tuple, FLOW["prep_day3"]),
    *map(tuple, FLOW["prep_day4"]),
]

# ---------------------------------------------------------------- the document
# day 1 made clips 3-7, day 2 makes the new clips 1-2 and 8-10, then five a day
PROGRESS = [(1, "", "", ""), (2, "", "", "")] + [(d + 1, f"{d * 5 + 1}–{min(d * 5 + 5, N)}", "предстои", "") for d in range(2, (N + 4) // 5)]
PROGRESS[0] = (1, "3–7", "клипове 3–7 са готови и проверени (50 кредита), 4 и 7 са поправени, видеото е 0:50 (28.12.2026)",
               "PUPS, WORKER_G2, VISITOR_G4, GURU_G6 и петте начални кадъра са във Flow (там са FRAME_1–FRAME_5). "
               "Съставки: 3–5 = FRAME_1–FRAME_3 + WORKER_G2 + VISITOR_G4 + PUPS; 6 = FRAME_4 + GURU_G6 + PUPS; 7 = FRAME_5 + WORKER_G2 + PUPS + ROOM_INSIDE.")
PROGRESS[1] = (2, "1, 2 и 8–10", "петте клипа са направени (50 кредита, 28.12.2026), проверени и поправени без кредити, видеото е 1:40",
               "Във Flow са DRIVER_G7 (Algenib), HERO_V1 с якичка (Achird), WIFE_G1 с дълга коса (Zephyr), ROOM_ALLEY, ROOM_LIVING, SCREEN_DOG и кадрите FRAME_COLD, FRAME_OPEN, FRAME_HUG, FRAME_8, FRAME_9 и FRAME_10. "
               "Клип 1 = FRAME_COLD + FRAME_OPEN + DRIVER_G7 + WORKER_G2; клип 2 = FRAME_HUG + WORKER_G2 + DRIVER_G7 + PUPS; клип 8 = FRAME_8 + ROOM_INSIDE + WORKER_G2 + PUPS; "
               "клип 9 = FRAME_9 + SCREEN_DOG + WIFE_G1 + HERO_V1; клип 10 = FRAME_10 + FRAME_9 + HERO_V1 + WIFE_G1.")
PROGRESS[2] = (3, "11–15", "петте клипа са направени (50 кредита, 29.12.2026), проверени, поправени без кредити и приети; видеото е 2:30",
               "Във Flow са ROOM_KITCHEN, ROOM_LOBBY, ROOM_DESK и FRAME_11–FRAME_15; текстовете за поправките на 11 и 13 са в flow_texts.json → frames_waiting. Съставки: 11 = FRAME_11 + ROOM_KITCHEN + WIFE_G1 + HERO_V1; 12 = FRAME_12 + WORKER_G2 + WIFE_G1 + HERO_V1; "
               "13 = FRAME_13 + WIFE_G1 + HERO_V1 + PUPS; 14 = FRAME_14 + WIFE_G1 + HERO_V1 + PEANUT; 15 = FRAME_15 + WORKER_G2 + WIFE_G1 + HERO_V1.")
PROGRESS[3] = (4, "16–20", "промптовете и петте кадъра са готови и одобрени (0 кредита, 29.12.2026); клиповете са насрочени за 30.12, малко след 15:54",
               "Във Flow са ROOM_EXIT, ROOM_KENNEL, ROOM_FLAT, ROOM_FLOOR и FRAME_16–FRAME_20. Съставки: 16 = FRAME_16 + WIFE_G1 + HERO_V1 + PUPS; 17 = FRAME_17 + WORKER_G2 + BUTTER; 18 = FRAME_18 + HERO_V1 + WIFE_G1 + PEANUT; 19 = FRAME_19 + WIFE_G1 + HERO_V1 + PEANUT; 20 = FRAME_20 + WORKER_G2 + BUTTER.")
RULES = [
    "Claude прави видеото сам във Google Flow: по 5 клипа на ден (50 безплатни кредита, 360p, 10 кредита на клип), докато станат 62 (10:20). Отделен акаунт и проект само за това видео.",
    "Ralitsa влиза в акаунта си сама. Преди да се харчат кредити, Claude пита.",
    "Щастлив край (решение на Ralitsa за това видео, 28.12.2026).",
    "Мъжът носи бяла якичка, само якичката. Жената е с дълга права бяла коса. Всички хора са бели; цветни са само двете кученца.",
    "Движението на филма: кученцето изяжда половината, спира и побутва купичката с нос към приятеля си. Едно и също във всеки клип с храна (HALF-BOWL LOCK).",
    "Откъм коридора Peanut е винаги вляво, Butter вдясно. Когато гледаме отвътре в клетката, е обратното и промптът го казва.",
    "Най-много кадър + 3 персонажа в клип. Двете кученца влизат като един персонаж, PUPS.",
    "Споменът (клипове 45–47): размиването, цветовете и ехото се слагат на компютъра след Flow, еднакво в трите клипа.",
    "Всеки клип започва с нов кадър под нов ъгъл. Клиповете се пускат един по един, по реда на историята, и всеки се гледа преди следващия.",
    "Без нос, уши, ръкавици и ръб на китката при хората. Преди кредити листовете и кадрите се гледат увеличени.",
    "Готовите клипове минават през ffmpeg и Whisper (`tools/check_clips.py`), преди да влязат в `Two-Puppies-FULL.mp4`.",
]
INTRO = ("62 клипа по 10 сек (10:20), 16:9, 3D, реплики на английски, без разказвач, по master prompt-а `White man prompt.docx`. Идеята е на Ralitsa. Планът е одобрен на "
         "28.12.2026; промптовете се пишат по 5 за всеки ден, за да се съобразят с истинските клипове от предния ден. Одобрените промптове не се променят.")


def check(i, c):
    """Stops the build if a clip breaks the plan or a rule that costs credits."""
    _, _, plan_lines, plan_cast = story.CLIPS[i]
    n = i + 1
    assert FRAME_END in FLOW["frames"][str(n)][0], (n, "frame text without the identity line")
    assert len(c["cast"]) <= 3 and set(c["cast"]) == set(plan_cast), (n, "cast", c["cast"], plan_cast)
    said = [(w, t) for _, _, w, _, t in c["lines"]]
    assert " ".join(t for _, t in said) == " ".join(t for _, t in plan_lines), (n, "lines differ from the approved plan")
    assert list(dict.fromkeys(w for w, _ in said)) == list(dict.fromkeys(w for w, _ in plan_lines)), (n, "speakers")
    shots = c["shots"]
    assert shots[0][0] == 0.0 and shots[-1][1] == 10.0 and all(a[1] == b[0] for a, b in zip(shots, shots[1:])), (n, "shot times")
    for (a, b, *_), nxt in zip(c["lines"], c["lines"][1:] + [(10.0,)]):
        assert a < b <= nxt[0], (n, "line times")
        shot = next(s for s in shots if s[0] <= a < s[1])
        assert shot[1] - b >= 0.5, (n, "a line ends less than half a second before the cut", b, shot[1])
    for a, b, _, _, t in c["lines"]:
        assert len(t.split()) / (b - a) <= 3.6, (n, "too fast", t)


NO_DOGS = [  # clips without the puppies: the only dog is a photograph
    ("ONLY the puppies are real-looking animals with fur, ears, a nose and color.", "ONLY the dog in the photograph on the laptop screen has fur, ears, a nose and color."),
    ("Only the puppies have color: red #B5622E and white #F8F4EC for PEANUT, golden #D9A441 and cream #F1D9A0 for BUTTER.", "The people are pure white; only the room and the photograph have color."),
    ("ANIMALS: there are exactly two puppies in the whole clip, PEANUT and BUTTER, never a third dog; each always has four legs, one tail and his own coat. When a puppy passes a person or the other puppy he is completely in "
     "front or completely behind, with clear distance, never through a body. Nothing new appears from behind a puppy. The puppies are healthy, clean and safe; nobody is rough with them.",
     "ANIMALS: there is no living animal in this clip; the only dog is the photograph on the laptop screen."),
    ("Puppies never speak.", "The dog in the photograph never speaks."),
    ("names such as HERO_V1, WORKER_G2 or PEANUT", "names such as HERO_V1 or WIFE_G1"),
]


NO_ANIMALS = [  # clips without any animal, also not on a screen
    (NO_DOGS[0][0], "There is no animal in this clip."),
    (NO_DOGS[1][0], "The people are pure white; only the room and the things in it have color."),
    (NO_DOGS[2][0], "ANIMALS: no animal is visible in this clip, not even in the background."),
    ("Puppies never speak.", "No other voice is heard."),
    ("names such as HERO_V1, WORKER_G2 or PEANUT", "names such as HERO_V1 or WIFE_G1"),
]
ONE_PUPPY = [  # clip 14: only the bulldog is in the picture
    (NO_DOGS[0][0], "ONLY the puppy PEANUT is a real-looking animal with fur, ears, a nose and color."),
    (NO_DOGS[1][0], "Only the puppy has color: red #B5622E and white #F8F4EC."),
    (NO_DOGS[2][0], "ANIMALS: exactly ONE puppy is visible in the whole clip, PEANUT, never a second dog; he always has four legs, one tiny stub tail and his own red and white coat. When a person lifts him, the arms go around the OUTSIDE of his body, "
                    "with clear edges, never through it. Nothing new appears from behind him or from the edge of the picture. He is healthy, clean and safe; everybody is gentle with him."),
    ("Puppies never speak.", "The puppy never speaks."),
    ("In the kennel of PEANUT and BUTTER a gray-blue", "In his kennel a gray-blue"),
]
ONE_PEANUT = ONE_PUPPY[:-1]  # clips 18 and 19: the bulldog at home, no kennel in the text
ONE_BUTTER = [  # clips 17 and 20: only the golden puppy is left in the kennel
    (NO_DOGS[0][0], "ONLY the puppy BUTTER is a real-looking animal with fur, ears, a nose and color."),
    (NO_DOGS[1][0], "Only the puppy has color: golden #D9A441 and cream #F1D9A0."),
    (NO_DOGS[2][0], "ANIMALS: exactly ONE puppy is visible in the whole clip, BUTTER, never a second dog; he always has four legs, one long feathery golden tail, one ear standing up and one ear hanging down. The place beside him stays empty; nothing new appears "
                    "from behind him or from the edge of the picture. He is healthy, clean and safe; everybody is gentle with him."),
    ("Puppies never speak.", "The puppy never speaks."),
    ("In the kennel of PEANUT and BUTTER a gray-blue", "In his kennel a gray-blue"),
    ("names such as HERO_V1, WORKER_G2 or PEANUT", "names such as WORKER_G2 or BUTTER"),
]
# clip 8 came out with a bow on the front of the apron, because "tied at the waist" asks for one; the approved prompts 1-10 stay as they are
APRON_PLAIN = ("one plain white bib apron with a completely plain smooth front, exactly as in clip 7: no bow, no knot, no belt and no ribbon across the front; its narrow flat ties are visible only at the sides of the hips")

# clip 11 came out with the hem of a short sleeve on the lifted arm of the hero (29.12.2026)
BARE_ARMS = (" ARMS OF HERO_V1: both arms are bare from the shoulder to the hand, one smooth continuous white shape; when he lifts or stretches an arm, "
             "the shoulder and the upper arm stay just as smooth, without any edge, hem or line. The small collar at his neck is the only thing he wears.")


# clips 14 and 15 came out with separate fingers as soon as a hand lay on fur or paper, clip 15 also with happy arcs instead of eyes (29.12.2026)
MITTEN = (" MITTEN RULE: also when a hand waves, points or lies on a knee, on the floor, on a bowl or on fur, it stays ONE closed rounded mitten shape with at most one small thumb; never separate fingers, never lines between fingers. SMILE RULE: a smile is "
          "only one small curve of the short mouth; the eyes stay two plain solid dark ovals and never become happy arcs, slits or half-moons.")


def video_prompt(i, c):
    text = "\x00".join(video_parts(i, c))
    if i + 1 > 15:
        assert text.count(HANDS) == 1, (i + 1, "hands")
        text = text.replace(HANDS, HANDS + MITTEN)
    if i + 1 > 11 and "HERO_V1" in c["cast"]:
        assert text.count(HANDS) == 1, (i + 1, "hands")
        text = text.replace(HANDS, HANDS + BARE_ARMS)
    if i + 1 > 10 and "WORKER_G2" in c["cast"]:
        assert text.count(MARKER["WORKER_G2"]) == 1, (i + 1, "apron")
        text = text.replace(MARKER["WORKER_G2"], APRON_PLAIN)
    if "PUPS" in c["cast"]:
        return text.split("\x00")
    kind = c.get("animals", "photo")
    for a, b in {"photo": NO_DOGS, "none": NO_ANIMALS, "one": ONE_PUPPY, "peanut": ONE_PEANUT, "butter": ONE_BUTTER}[kind]:
        assert text.count(a) == 1, (i + 1, text.count(a), a[:60])
        text = text.replace(a, b)
    banned = r"BUTTER|PUPS|#D9A441" if kind in ("one", "peanut") else r"PEANUT|PUPS|#B5622E" if kind == "butter" else r"PEANUT|BUTTER|PUPS|pupp(y|ies) (is|are) healthy"
    assert not re.search(banned, text), (i + 1, "puppy text in a clip without puppies")
    return text.split("\x00")


def video_parts(i, c):
    n = i + 1
    speakers = list(dict.fromkeys(w for _, _, w, _, _ in c["lines"]))
    set_ref = c.get("set_ref")
    assert not (set_ref and len(c["cast"]) > 2)
    who = ", ".join(c["cast"]).replace("PUPS", "PEANUT and BUTTER (the two puppies, saved together as PUPS)")
    return [
        OPENING, FACE_RULE, HANDS, NO_NAMES, *([SET_TEXT] if set_ref else []), *([c["set_text"]] if c.get("set_text") else []),
        FORMAT.format(shots=len(c["shots"]), sound=c["sound"], kind=c.get("sound_kind", "quiet natural"), light=c["light"]), ASK,
        f"STORY POSITION: Clip {n} of {N}, timeline {ts(i * 10)}-{ts(n * 10)} of the {N * 10}-second story \"{TITLE}\". Story so far: {c['state']}",
        CHAR_LOCK, *[CHARS[k] for k in c["cast"]],
        "PRESENCE: " + c.get("presence", f"in the starting still — {who}. Nobody else enters or leaves.") + " No other person and no other animal is visible"
        + ("" if "HERO_V1" in c["cast"] else "; HERO_V1 is not in this clip") + ".",
        "VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): " + " ".join(VOICES[k] for k in speakers),
        "SETTING / PROPS / CURRENT STATES: " + c["loc"]["desc"] + " Props and states now: " + c["props"],
        *([c.get("gesture", HALF_BOWL)] if c.get("half") else []),
        COLOR_LOCK.format(palette=c["loc"]["palette"], light=c["light"]),
        "SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: " + c["staging"], NO_MORPH.replace(PUPS_SAFE, c.get("pups", PUPS_SAFE)) + BACK_RULE,
        "TIMED SHOTS (exactly 10.0 seconds in total): " + " ".join(f"SHOT {k} ({a}-{b}s) — {t}" for k, (a, b, t) in enumerate(c["shots"], 1)),
        DIALOGUE_HEAD + " " + " ".join(f'{a}-{b}s | {w} (voice {re.sub(r"_G[0-9]+$", "_V1", w)}) | {tone} | "{t}"' for a, b, w, tone, t in c["lines"]) + SPEECH_RULE,
        "FINAL FRAME OF THIS CLIP: " + c["final"] + END_HOLD,
        f"NEXT CLIP (Clip {n + 1}) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last image): {c['next_open']}",
        CLOSING,
    ]


def frame_prompt(i):
    """The first text makes the picture, the next ones are free corrections typed into Edit on the same picture."""
    first, *edits = FLOW["frames"][str(i + 1)]
    return [first, *[f"CORRECTION {k} (Edit on the same picture): {t}" for k, t in enumerate(edits, 1)]]


def rows():
    """(kind, value) pairs, rendered twice: as Markdown and as HTML."""
    yield "h1", TITLE
    yield "p", INTRO
    yield "h2", "Правилата за това видео"
    yield "ul", RULES
    yield "h2", "Напредък"
    yield "table", [("Ден", "Клипове", "Статус", "Бележки"), *PROGRESS]
    yield "h2", "Героите"
    yield "table", [("ID", "Кой е", "Как се познава", "Глас от Flow"), *[(k, a, b.replace("**", ""), g) for k, (a, b, g) in story.CAST.items()]]
    yield "h2", f"Планът на {N}-те клипа"
    yield "table", [("Клип", "Време", "Какво става", "Реплики"),
                    *[(i + 1, f"{ts(i * 10)}–{ts(i * 10 + 10)}", what, " · ".join(f"{story.SHORT[w]}: „{t}“" for w, t in lines))
                      for i, (_, what, lines, _) in enumerate(story.CLIPS)]]
    yield "h2", f"Промптовете (написани: клипове 1–{len(CLIPS)})"
    for i, c in enumerate(CLIPS):
        yield "h3", f"CLIP {i + 1} OF {N} — VIDEO PROMPT ({ts(i * 10)}–{ts(i * 10 + 10)})"
        yield "code", video_prompt(i, c)
        yield "h3", f"CLIP {i + 1} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)"
        yield "code", frame_prompt(i)
    yield "h2", "Подготовка: картинки без кредити"
    for t, p in PREP:
        yield "h3", t
        yield "code", [p]


def to_md():
    out = []
    for kind, v in rows():
        if kind == "table":
            head, *body = v
            out += ["| " + " | ".join(head) + " |", "| " + " | ".join("---" for _ in head) + " |", *["| " + " | ".join(map(str, r)) + " |" for r in body]]
        elif kind == "ul":
            out += [f"- {x}" for x in v]
        elif kind == "code":
            out += ["```", "\n\n".join(v), "```"]
        else:
            out.append({"h1": "# ", "h2": "## ", "h3": "### ", "p": ""}[kind] + v)
        out.append("")
    return "\n".join(out)


def to_html():
    e = lambda x: html.escape(str(x))
    out = [f"<html><head><meta charset='utf-8'><title>{e(TITLE)}</title></head><body style='font-family:Calibri'>"]
    for kind, v in rows():
        if kind == "table":
            head, *body = v
            out.append("<table border='1' cellpadding='4'><tr>" + "".join(f"<th>{e(x)}</th>" for x in head) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{e(x)}</td>" for x in r) + "</tr>" for r in body) + "</table>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in v) + "</ul>")
        elif kind == "code":
            out += [f"<p>{e(x)}</p>" for x in v]
        else:
            out.append(f"<{kind}>{e(v)}</{kind}>")
    return "\n".join(out + ["</body></html>"])


if __name__ == "__main__":
    errors, _ = story.check()
    assert not errors, errors
    for i, c in enumerate(CLIPS):
        check(i, c)
    (HERE / f"{STEM}.md").write_text(to_md(), encoding="utf-8")
    (HERE / f"{STEM}.html").write_text(to_html(), encoding="utf-8")
    print("written", STEM, "clips:", len(CLIPS), "| prompt length:", [len("\n\n".join(video_prompt(i, c))) for i, c in enumerate(CLIPS)],
          "| frame words:", [len(" ".join(frame_prompt(i)).split()) for i in range(len(CLIPS))])
