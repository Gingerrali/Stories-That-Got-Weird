"""Builds the production document of "Two Puppies. One Got Adopted." (61 clips, 10:10).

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
             "with no new detail. ONLY the puppies are real-looking animals with fur, ears, a nose and color.")
HANDS = ("HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, "
         "ring, seam, fold, step or rim at the wrist and no change of thickness there. No gloves, no cuffs, no sleeves, no bracelets.")
NO_NAMES = ("NAMES LOCK: names such as HERO_V1, WORKER_G2 or PEANUT are only labels in this text; they are never written, printed or shown "
            "anywhere in the picture.")
FORMAT = ("Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with {shots} connected timed shots, "
          "natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. "
          "No narrator, background music, cartoon sound effects, subtitles, speech bubbles, logos, watermarks or unnecessary written labels. "
          "Besides the speech only these quiet natural sounds are heard: {sound}. LIGHT, must match the starting frame in every shot: {light}")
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
ALLEY = dict(
    desc=("realistic dimensional 3D back entrance of a small closed shop at night in the rain, exactly as in the starting frame: a closed gray metal roller "
          "shutter #6E767D in a dark brick wall #5A4640, a narrow torn awning above it from which water drips, wet dark asphalt #2F343A with puddles. On the "
          "ground against the shutter lies one flat soaked piece of cardboard #A07C55. No legible signs, letters, numbers or logos anywhere."),
    palette=("shutter #6E767D, brick #5A4640, asphalt #2F343A, cardboard #A07C55, bread #C98F4E, carrier light-gray plastic #B8BEC4 with a steel wire door #A9AEB3, "
             "flashlight #1E1E24"),
)

# ---------------------------------------------------------------- clips
CLIPS = [
    dict(  # ------------------------------------------------------------ 1
        cast=["DRIVER_G7", "WORKER_G2", "PUPS"], loc=ALLEY, light=NIGHT, half=True, gesture=HALF_BREAD, pups=PUPS_COLD,
        sound="steady rain on metal, water dripping, a wire door creaking once, one small shivering whine from a puppy, bread sliding on wet cardboard",
        state="this is the opening clip; there are no earlier events. Late at night two people from the dog shelter find two abandoned puppies behind a closed shop.",
        props=("DRIVER_G7 holds ONE small light-gray plastic pet carrier by its top handle in the hand that is nearer to us, its wire door toward us; it is EMPTY and clearly "
               "big enough for only one puppy. WORKER_G2 holds one small black flashlight in one hand; its beam lies on the puppies. On the cardboard, in front of "
               "PEANUT's front paws, lies one HALF of a small round bread roll. There is no bowl."),
        staging=("Low view at the height of the puppies, straight toward the shutter. ON SCREEN: in the middle on the cardboard the two wet puppies sit pressed together against the "
                 "shutter, PEANUT left, BUTTER right, both facing us, their fur wet and flat; DRIVER_G7 stands at the left edge, turned to the right, the carrier hangs beside the "
                 "puppies at the height of their heads; WORKER_G2 kneels at the right edge, turned to the left, both eyes visible, the flashlight in her hand. CAMERA AXIS LOCK: every "
                 "shot is filmed from this same side; DRIVER_G7 always left, PEANUT left of BUTTER in the middle, WORKER_G2 always right."),
        shots=[
            (0.0, 2.8, "LOW WIDE, static: DRIVER_G7 lifts the one small carrier a little and speaks immediately. The two puppies shiver in the flashlight beam and look up at him. "
                       "Visible: DRIVER_G7, the carrier, PEANUT, BUTTER, WORKER_G2."),
            (2.8, 6.8, "MEDIUM TWO-SHOT above the puppies from the same side: WORKER_G2 at the right looks from the puppies to DRIVER_G7 at the left and says it as if he had "
                       "miscounted; he blinks slowly and answers without moving; the wire door of the empty carrier creaks. Visible: DRIVER_G7, the carrier, WORKER_G2."),
            (6.8, 10.0, "LOW CLOSE on the puppies from the same side: at once PEANUT lowers his head and pushes the half bread roll with his nose over the wet cardboard to BUTTER; "
                        "BUTTER, shivering, looks at it, then leans against him. The hand of WORKER_G2 with the flashlight sinks a little at the right; her face, close beside them, "
                        "says her line almost to herself. Visible: PEANUT, BUTTER, the bread, WORKER_G2."),
        ],
        lines=[(0.2, 2.2, "DRIVER_G7", "flat, practical, already in a hurry", "We have one cage. Pick one."),
               (3.1, 4.0, "WORKER_G2", "quiet, sure that he made a mistake", "There are two."),
               (4.6, 6.2, "DRIVER_G7", "dry, no emotion, as if it were obvious", "That's why I said pick."),
               (8.3, 9.4, "WORKER_G2", "almost a whisper, touched", "They saved half.")],
        final=("Low close: PEANUT at the left, BUTTER at the right, pressed together, the half bread roll now in front of BUTTER; WORKER_G2 at the right edge looks at them, the warm beam "
               "between them, rain behind."),
        next_open=("the next day in the bright shelter, a close view from the corridor floor: one round steel bowl in the foreground, half empty and half full, PEANUT behind it at the "
                   "left, BUTTER at the right, both dry, WORKER_G2 in the middle behind them with an empty paper bag, VISITOR_G4 at the right edge."),
    ),
    dict(  # ------------------------------------------------------------ 2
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
    dict(  # ------------------------------------------------------------ 3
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
    dict(  # ------------------------------------------------------------ 4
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
    dict(  # ------------------------------------------------------------ 5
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
    dict(  # ------------------------------------------------------------ 6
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
]
# the pictures exactly as they went into Flow: free preparation pictures and starting frames with their later corrections.
# Keys are clip numbers; in Flow the frames of clips 2-6 are still named FRAME_1-FRAME_5. The frame of clip 1 is not made yet.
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
PREP = [
    *FLOW["prep"],
    *prep_person(2, "DRIVER_G7", "He stands very still, practical and unimpressed."),
    ("ДЕН 2: ROOM_ALLEY, празното място под дъжда (образец за кадър 1)", ROOM_ALLEY),
    *prep_person(2, "HERO_V1", "He is calm, friendly and slightly awkward."),
    *prep_person(2, "WIFE_G1", "She is warm and lively, her head slightly tilted."),
]

# ---------------------------------------------------------------- the document
# day 1 made clips 2-6, day 2 makes the new clip 1 and 7-10, then five a day
PROGRESS = [(1, "", "", ""), (2, "", "", "")] + [(d + 1, f"{d * 5 + 1}–{d * 5 + 5}" if d * 5 + 5 <= N else f"{d * 5 + 1}", "предстои", "") for d in range(2, (N + 4) // 5)]
PROGRESS[0] = (1, "2–6", "клипове 2–6 са готови и проверени (50 кредита), 3 и 6 са поправени, видеото е 0:50 (28.12.2026)",
               "PUPS, WORKER_G2, VISITOR_G4, GURU_G6 и петте начални кадъра са във Flow (там са FRAME_1–FRAME_5). "
               "Съставки: 2–4 = FRAME_1–FRAME_3 + WORKER_G2 + VISITOR_G4 + PUPS; 5 = FRAME_4 + GURU_G6 + PUPS; 6 = FRAME_5 + WORKER_G2 + PUPS + ROOM_INSIDE.")
PROGRESS[1] = (2, "1 и 7–10", "предстои; промптът за клип 1 е готов", "Нови персонажи: DRIVER_G7 с фуражка, HERO_V1 с якичка и WIFE_G1 с дълга коса (текстовете са готови). "
               "Клип 1 = началният кадър + DRIVER_G7 + WORKER_G2 + PUPS.")
RULES = [
    "Claude прави видеото сам във Google Flow: по 5 клипа на ден (50 безплатни кредита, 360p, 10 кредита на клип), докато станат 61 (10:10). Отделен акаунт и проект само за това видео.",
    "Ralitsa влиза в акаунта си сама. Преди да се харчат кредити, Claude пита.",
    "Щастлив край (решение на Ralitsa за това видео, 28.12.2026).",
    "Мъжът носи бяла якичка, само якичката. Жената е с дълга права бяла коса. Всички хора са бели; цветни са само двете кученца.",
    "Движението на филма: кученцето изяжда половината, спира и побутва купичката с нос към приятеля си. Едно и също във всеки клип с храна (HALF-BOWL LOCK).",
    "Откъм коридора Peanut е винаги вляво, Butter вдясно. Когато гледаме отвътре в клетката, е обратното и промптът го казва.",
    "Най-много кадър + 3 персонажа в клип. Двете кученца влизат като един персонаж, PUPS.",
    "Споменът (клипове 44–46): размиването, цветовете и ехото се слагат на компютъра след Flow, еднакво в трите клипа.",
    "Всеки клип започва с нов кадър под нов ъгъл. Клиповете се пускат един по един, по реда на историята, и всеки се гледа преди следващия.",
    "Без нос, уши, ръкавици и ръб на китката при хората. Преди кредити листовете и кадрите се гледат увеличени.",
    "Готовите клипове минават през ffmpeg и Whisper (`tools/check_clips.py`), преди да влязат в `Two-Puppies-FULL.mp4`.",
]
INTRO = ("61 клипа по 10 сек (10:10), 16:9, 3D, реплики на английски, без разказвач, по master prompt-а `White man prompt.docx`. Идеята е на Ralitsa. Планът е одобрен на "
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


def video_prompt(i, c):
    n = i + 1
    speakers = list(dict.fromkeys(w for _, _, w, _, _ in c["lines"]))
    set_ref = c.get("set_ref")
    assert not (set_ref and len(c["cast"]) > 2)
    who = ", ".join(c["cast"]).replace("PUPS", "PEANUT and BUTTER (the two puppies, saved together as PUPS)")
    return [
        OPENING, FACE_RULE, HANDS, NO_NAMES, *([SET_TEXT] if set_ref else []),
        FORMAT.format(shots=len(c["shots"]), sound=c["sound"], light=c["light"]), ASK,
        f"STORY POSITION: Clip {n} of {N}, timeline {ts(i * 10)}-{ts(n * 10)} of the {N * 10}-second story \"{TITLE}\". Story so far: {c['state']}",
        CHAR_LOCK, *[CHARS[k] for k in c["cast"]],
        f"PRESENCE: in the starting still — {who}. Nobody else enters or leaves. No other person and no other animal is visible"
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
