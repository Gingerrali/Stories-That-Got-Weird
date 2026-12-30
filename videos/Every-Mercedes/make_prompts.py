# -*- coding: utf-8 -*-
"""Builds the production document of "What If You Had Every Mercedes" (57 clips, 9:30).

The plan and every spoken line come from story_v3.py, the shared blocks from prompt_blocks.py (copied word for word from
the WW3 template). Every day the next 5 clips are added to CLIPS; approved clips are never changed.

Run: python3 make_prompts.py  ->  Every-Mercedes-Production.md, .html and .docx (textutil), after all checks pass.
"""
import html
import re
import subprocess
from pathlib import Path

import prompt_blocks as B
import story_v3 as S

TITLE = "What If You Had Every Mercedes"
HERE = Path(__file__).resolve().parent
STEM = "Every-Mercedes-Production-v3"
PLAN = [(car, what, lines, feel) for car, _, clips in S.PARTS for what, lines, feel in clips]
N = len(PLAN)
ID = {S.H: "HERO_V1", S.G: "GIVER_G1", S.N: "NEIGHBOR_G2", S.K: "KID_G3"}


def ts(sec):
    return f"{sec // 60:02d}:{sec % 60:02d}"


# ---------------------------------------------------------------- shared text, adapted to this film
def swap(text, *pairs):
    for a, b in pairs:
        assert text.count(a) == 1, a
        text = text.replace(a, b)
    return text


FORMAT = swap(B.FORMAT, ("background music, sound effects,", "background music, invented sound effects,"),
              ("logos, watermarks or unnecessary written labels.",
               "watermarks or written labels. The only emblem in the picture is the simple three-pointed star on the car and on the hero's things."))
HANDS = swap(B.NO_GLOVES, ("No cuffs, no sleeves, no bracelets,", "No cuffs, no long sleeves, no bracelets,"))
BACK_RULE = swap(B.BACK_RULE, ("only the character's one approved marker or story prop may be visible from behind.",
                               "only the approved marker, or the outfit written in this prompt, may be visible from behind."))
NO_MORPH = swap(B.NO_MORPH, ("Nobody is ever hurt and no weapon is ever aimed at anyone; any weapon appears only as a boxed product, a photo or a "
                           "target-practice object.", "Nobody is ever hurt."))
FACE_RULE = ("FACE AND BODY RULE, the most important rule of this clip: every character is a smooth white toy-like figure, exactly as on the saved "
             "character pictures, never a real person. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the "
             "head are one smooth empty curve. One single material, pure white #FFFFFF: no skin color, no wrinkles, no hair, no separate fingers. "
             "Guests wear only their one approved marker; HERO_V1 wears only what this prompt says. A closer view shows exactly the same simple face, "
             "only bigger, with no new detail.")
EYES = B.EYES_LOCK + (" The eyes stay open and oval in every shot; a blink is one very quick moment and always opens back to the same oval.")
NO_NAMES = ("NAMES LOCK: names such as HERO_V1, GIVER_G1 or KID_G3 are only labels in this text; they are never written, printed or shown anywhere "
            "in the picture. No readable words, no model lettering and a blank license plate.")
CAR_RULE = ("CAR REALISM LOCK: the car is a photorealistic, physically accurate 3D car with real paint, glass, rubber and chrome, exactly the model on the "
            "attached picture, with the same body shape, lights, grille, wheels and color in every shot. Only the people are toy-like. The car never "
            "changes its shape, color or number of doors and never turns into another model. The steering wheel always faces the driver: from the front, "
            "through the windshield, only its plain back is visible, never its center pad or star.")
CHAR_LOCK = ("MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Create the "
             "SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, two naturally attached slim white arms "
             "ending in simple white mitten hands, and two short white legs with rounded feet. The perfectly smooth opaque matte/satin body material is "
             "#FFFFFF on every surface. The face has exactly two spaced tiny dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth "
             "#222222; no nose, no hair and no ears. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make "
             "him colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the SAME uniformly "
             "pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white distinctive feature. Render "
             "environments as richly textured dimensional cinematic 3D.")
SPECIES = ("the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small narrow torso, two slim "
           "attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 and one short flat mouth #222222, mouth interior "
           "#252525 only while speaking)")
HERO = ("HERO_V1 — THE WHITE HERO, the only main protagonist: smooth opaque #FFFFFF body; large almost circular separate head (about half of total figure "
        "height); small tapered torso; exactly two narrow arms with soft rounded mitten hands attached at the upper torso; two short sturdy rounded legs "
        "with small flat feet, always bare and white; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth #222222 on the head "
        "only (optional mouth interior #252525 during speech). In this film he is hugely self-confident, a proud fan of the star on the car, completely "
        "sure that everybody admires him, and he never notices that he is wrong. Signature acting: lifts the chin, puts the chest out so the star can be "
        "seen, pauses before speaking, answers with total deadpan confidence. When he is amused, only the corners of his closed mouth rise a little; he never "
        "opens his mouth wide to laugh. ")
OUTFITS = {
    "open": "OUTFIT NOW: nothing at all, exactly the plain white figure from the reference photo; no hat, no clothes, no seat belt.",
    0: "OUTFIT NOW: nothing at all, exactly the plain white figure from the reference photo; he has not received a car yet.",
    1: ("OUTFIT NOW, approved by the user for this car only: one faded navy-blue polo shirt #34466B with a small turned-down collar and two buttons, one "
        "white three-pointed star in a ring on the left side of the chest; the short sleeves end above the elbows, so the forearms and hands are bare and "
        "white; one flat gray wool cap #6E6A63 on top of the head, above the eyes; {pins} small round silver pins #C9CDD2 in one neat row on the right "
        "side of the chest, each one a plain flat metal disc with nothing on it. The shirt has no letters, no numbers, no name and no embroidery anywhere. No trousers, no shoes, no gloves. The clothes never change his head or body shape."),
    2: ("OUTFIT NOW, approved by the user for this car only: one brand-new burgundy polo shirt #7A1F2E with a small crisp turned-down collar and two buttons, one "
        "white three-pointed star in a ring on the left side of the chest; the short sleeves end above the elbows, so the forearms and hands are bare and white; one "
        "small blank white cardboard price tag on a short white string hanging from the end of his left sleeve; one black car key #1B1C1F with a tiny silver star on a thin "
        "silver chain #C9CDD2 around the neck, hanging in the middle of the chest. The top of the head is bare and smooth, no cap. The shirt and the tag have no letters, no "
        "numbers and no embroidery anywhere. No trousers, no shoes, no gloves. The clothes never change his head or body shape."),
}
GUESTS = {
    "GIVER_G1": ("GIVER_G1 — THE MAN WHO GIVES THE CARS: " + SPECIES + ", about 10% taller than the hero; exactly ONE white #FFFFFF marker and nothing else "
                 "worn or attached: one plain white bow tie at the neck. Calm, polite, dry, like a very patient quiz-show host with a small budget. Signature "
                 "acting: stands perfectly straight, one small open-palm gesture, no hurry."),
    "NEIGHBOR_G2": ("NEIGHBOR_G2 — THE NEIGHBOR WHO SEES EVERYTHING: " + SPECIES + ", about 5% shorter than the hero; exactly ONE white #FFFFFF marker and "
                    "nothing else worn or attached: one big white cylindrical hair roller sitting on the very top of the smooth bald head. Dry, curious, never "
                    "impressed. Signature acting: stops walking, tilts the head, looks him up and down."),
    "KID_G3": ("KID_G3 — THE NEIGHBOR'S SIX-YEAR-OLD GRANDCHILD: " + SPECIES + ", a child, about 60% of the hero's height; exactly ONE white #FFFFFF marker "
               "and nothing else worn or attached: one white cap with a small white propeller on top. Honest, calm, says exactly what is true. Signature acting: "
               "big still eyes, short questions, legs that do not reach the floor."),
}
VOICES = {
    "HERO_V1": B.HERO_VOICE,
    "GIVER_G1": ("GIVER_G1 (voice GIVER_V1) — mature masculine low-mid register, smooth dry timbre, General American English, unhurried polite host cadence with "
                 "flat, slightly amused endings. One-off episode role voice; identical in every clip."),
    "NEIGHBOR_G2": ("NEIGHBOR_G2 (voice NEIGHBOR_V1) — mature feminine mid-low register, warm but dry timbre, General American English, relaxed pace, short "
                    "phrases that fall at the end. One-off episode role voice; identical in every clip."),
    "KID_G3": ("KID_G3 (voice KID_V1) — a six-year-old child, light bright high register, clear small timbre, General American English, simple even pace, "
               "sincere and serious. One-off episode role voice; identical in every clip."),
}
FLOW_VOICE = {"HERO_V1": "Achird", "GIVER_G1": "Charon", "NEIGHBOR_G2": "Callirrhoe", "KID_G3": "Zephyr"}
END_HOLD = " End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame."

# ---------------------------------------------------------------- cars and places
CAR1 = ("a 1989 Mercedes-Benz E-Class W124 four-door sedan: upright boxy body, faded dark-green paint #2F4A3A with a few honest scratches and small rust spots "
        "on the wheel arches, wide rectangular headlights with orange corner indicators #E08A2E, upright chrome grille with a small standing star on the front "
        "edge of the hood, gray plastic lower side panels #5C5F60, silver hubcaps, square ribbed tail lights")
HERO_SHORT = ("HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two mitten hands, short legs, tiny "
              "#222222 oval eyes and flat #222222 mouth{extra})")
LOOK1 = ", in a faded navy polo shirt #34466B with a white star on the chest, a gray flat cap and {pins} small silver pins"
CAR2 = ("a 2020 Mercedes-Benz A-Class W177 five-door hatchback: short compact body, glossy sun-yellow paint #F0B41E, low sloping hood, wide low grille with one big "
        "three-pointed star in its center and one thin silver bar on each side of it, slim sharp headlights, silver five-spoke wheels, small rounded rear with slim red tail "
        "lights, no standing star on the hood")
LOOK2 = (", in a brand-new burgundy polo shirt #7A1F2E with a white star on the chest, a small blank white price tag hanging from his left sleeve and a black car key on a "
         "silver chain around his neck, no cap")
YARD = dict(
    desc=("THE GIFT YARD, always exactly the same place in the whole film: realistic dimensional 3D front yard of a small house; a clean gray paved driveway "
          "#8E9296 in the middle, a warm red-brick wall #A65A3C with one closed slate-blue garage door #5B6B73 behind it, a trimmed green hedge #4F7A45 on "
          "the left, a small apple tree on the right. The car stands in the middle of the driveway, its front three-quarters toward the camera. One huge "
          "glossy red ribbon #C8202F with a big bow is tied around the whole car."),
    palette=("driveway #8E9296, brick #A65A3C, garage door #5B6B73, hedge #4F7A45, ribbon red #C8202F, car green #2F4A3A, chrome #C9CDD2, sky #CFE0EA"),
    light="clear soft late-morning daylight #F6F1E4 from the upper left, medium contrast, soft contact shadow under the car, neutral white balance.")
CABIN = dict(
    desc=("inside the newest 2026 Mercedes-Benz S-Class limousine, realistic dimensional 3D, seen from the front passenger seat: cream Nappa leather seats #D9C8AA with "
          "diamond quilting and a soft pillow on the headrest, one slim driver display and one wide flat black glass panel #0C1016 on the dashboard, a low dark-walnut "
          "center console #3B2A22, a cream leather steering wheel with the three-pointed star in the center, thin blue ambient light lines #3D63FF. The car is parked; "
          "evening city lights are softly blurred outside the windows and do not move."),
    palette=("cream leather #D9C8AA, walnut #3B2A22, black glass #0C1016, ambient blue #3D63FF, evening sky #6E6A86, city lights #F2B46A"),
    light="soft warm evening interior light #F3E3CC from the front, gentle cool-blue accents along the doors, medium contrast, neutral white balance.")
SNOW = dict(
    desc=("realistic dimensional 3D quiet residential street in winter: brick houses #8C5A44, bare trees, fresh snow #F2F6FA on the sidewalk, on the hedges and "
          "on the roof of the car, steady big slow snowflakes. The old green car is parked at the curb with its rear toward the camera, the trunk lid open."),
    palette=("snow #F2F6FA, brick #8C5A44, asphalt #4B4F55, car green #2F4A3A, jacket dark brown #4A3529, polo navy #34466B, winter sky #C6D2DC"),
    light="soft overcast winter daylight #DCE6EE from above, low contrast, cool-neutral white balance, bright snow bounce.")
STREET = dict(
    desc=("realistic dimensional 3D quiet residential street on a sunny spring day: brick houses #A65A3C, green hedges #4F7A45, a clean sidewalk #B9B4AA. The old "
          "green car is parked at the curb, polished, its left side along the sidewalk."),
    palette=("brick #A65A3C, hedge #4F7A45, sidewalk #B9B4AA, asphalt #55595F, car green #2F4A3A, polo navy #34466B, bicycle red #D8322B, sky #BBD9EC"),
    light="warm spring sunlight #FFF0CF from the upper right, medium contrast, crisp small highlights on the chrome, neutral-warm white balance.")
INSIDE = dict(
    desc=("inside the same old green car, realistic dimensional 3D: beige fabric seats #B8A888, a wide simple dashboard with a strip of real wood #7A4E2D, round "
          "gauges, an old cassette radio with two knobs, a big black steering wheel with a star in the middle, a window crank handle on the driver's door. In front "
          "of the driver's seat the floor is missing: one large rounded hole shows the gray asphalt of the road right below. The quiet sunny street moves slowly "
          "past the windows, at walking speed."),
    palette=("seats #B8A888, wood #7A4E2D, dashboard #2C2D2F, asphalt #6A6E73, street green #6E9A5E, polo navy #34466B, daylight #FFF0CF"),
    light="warm daylight #FFF0CF through the windows from the left, soft interior shadow, medium contrast, neutral-warm white balance.")
KITCHEN = dict(
    desc=("realistic dimensional 3D small kitchen where everything is from 1989: brown and orange wall tiles #B8683A and #6B4A33, a wood-look counter #8A5E3B, a "
          "cream wall telephone #E6DCC3 with a long curly cord, a heavy boxy television #2B2622 with a round dial, an old chrome two-slot toaster #C9CDD2 on the "
          "counter with a small star on its side, a wooden table with two chairs."),
    palette=("tiles #B8683A and #6B4A33, counter #8A5E3B, telephone #E6DCC3, television #2B2622, chrome #C9CDD2, toast black #1D1A18, plate #F4EFE4, polo navy #34466B"),
    light="warm morning sun #FFE3B0 from a window on the left, soft shadows, medium contrast, warm-neutral white balance.")
DUSK = dict(
    desc=("the same old green car in the evening, realistic dimensional 3D, seen from outside through the open driver's window: beige fabric seats #B8A888, a wide simple "
          "dashboard with a strip of real wood #7A4E2D, round gauges glowing softly amber, a big black steering wheel. Outside the other windows a quiet street with one warm lit "
          "house window."),
    palette=("dark-green door #2F4A3A, wood #7A4E2D, seats #B8A888, gauge light #FFC27A, dusk sky #4E5F86, house window #FFD08A, polo navy #34466B, ribbon red #C8202F"),
    light="soft blue dusk #8FA3C8 from the open window, warm amber gauge light #FFC27A from below on the faces, low contrast, gentle mood.")
YARD2 = dict(
    desc=YARD["desc"],
    palette=("driveway #8E9296, brick #A65A3C, garage door #5B6B73, hedge #4F7A45, ribbon red #C8202F, car yellow #F0B41E, chrome #C9CDD2, sky #CFE0EA"),
    light=YARD["light"])
AUTUMN = dict(
    desc=("realistic dimensional 3D quiet residential street on a windy autumn morning: brick houses #A65A3C, trees with orange leaves #D9822B, a few leaves drifting over the "
          "clean sidewalk #B9B4AA. The small yellow car is parked at the curb with its rear hatch open."),
    palette=("car yellow #F0B41E, leaves #D9822B, brick #A65A3C, sidewalk #B9B4AA, jacket dark brown #4A3529, polo burgundy #7A1F2E, sky #C9D6DE"),
    light="clear cool autumn daylight #F3EBDD from the left, medium contrast, neutral white balance.")
THREE = dict(
    desc=("three ordinary places, one per shot, all realistic dimensional 3D and all framed in exactly the same way: first a small elevator with brushed steel walls #A9AFB3 and one "
          "ceiling lamp; then a dentist's waiting room with pale mint walls #CFE3DA and a row of light wooden chairs; then the queue in a small bakery with warm wooden shelves "
          "#A8743F full of bread and one big shop window onto the sunny street."),
    palette=("steel #A9AFB3, mint wall #CFE3DA, light wood #C9A271, bakery wood #A8743F, bread #D9A45B, polo burgundy #7A1F2E, car yellow #F0B41E"),
    light="soft even daylight-white light #F4F1EA from above in the elevator and the waiting room, warm morning light #FFE7C2 from the window in the bakery, medium contrast.")

# ---------------------------------------------------------------- the clips of day 1
CLIPS = [
    dict(  # 1
        cast=["HERO_V1"], outfit="open", loc=CABIN, car=True,
        state=("THE HOOK, a cold open: HERO_V1 speaks straight to the viewer from the driver's seat and asks the question of the whole film. Nothing happened before. "
               "In the finished film only the car around him changes while he talks, so he must stay in exactly the same place in this clip."),
        props=("HERO_V1 sits in the driver's seat. His left mitten hand rests on the steering wheel, his right mitten hand is slightly raised in front of his chest. Both "
               "hands stay exactly there for all ten seconds. The car stands still, the screens do not change."),
        sound="a very quiet closed cabin; exactly one short deep V8 engine rev, heard only, at 6.0-6.7s; nothing in the picture reacts to it.",
        staging=("Medium shot from the front passenger seat, exactly the starting frame. HERO_V1 sits in the driver's seat, body toward the steering wheel, head turned to the "
                 "camera, looking straight into the lens. ON SCREEN: HERO_V1 on the left half of the screen, the steering wheel and the dashboard on the right half. CAMERA AXIS "
                 "LOCK: the camera is fixed on a tripod: no push-in, no pan, no zoom, no shake, no reframing."),
        shots=[
            "SHOT 1 (0.0-10.0s) — ONE SINGLE LOCKED MEDIUM SHOT without any cut: HERO_V1 talks straight into the lens like a very confident TV host. His head stays at the "
            "same place, the same size and the same angle from the first to the last frame; only his mouth moves, clearly and precisely with every word, and it closes to "
            "the same short flat line in every pause. Body, both hands, the eyes, the car and the light do not move. Visible: HERO_V1.",
        ],
        times=[("0.3-3.3", "direct, calm, hugely self-confident, a question that sounds like a promise"), ("3.7-4.7", "warm, almost in love"),
               ("5.0-6.0", "lower, with secret joy"), ("6.9-9.3", "slowly, one word at a time, a clear short pause after each word")],
        final=("The same locked medium shot: HERO_V1 on the left half of the screen, looking into the lens, mouth closed, hand on the steering wheel."),
        next_open=("a small front yard in soft daylight: an old green car wrapped in a huge red ribbon, HERO_V1 beside it with both mitten hands over his eyes, GIVER_G1 "
                   "holding the end of the ribbon."),
        frame=("16:9 photorealistic cinematic still, a frozen instant before any motion, inside the newest 2026 Mercedes-Benz S-Class limousine, camera at the front passenger "
               "seat: cream quilted Nappa leather #D9C8AA, a pillow on the headrest, one slim driver display and one wide flat black glass panel on the dashboard, a low "
               "walnut console, blue ambient light lines, a cream steering wheel with the three-pointed star. In the driver's seat, on the left half of the picture: "
               + HERO_SHORT.format(extra=", nothing worn") + ", head turned to the camera, looking straight into the lens, one mitten hand on the wheel, the other slightly "
               "raised. Blurred evening city lights outside. Exactly one figure. No text or watermarks. " + B.FRAME_END),
        cuts=[("OPEN_S2026", 0, 1.12), ("OPEN_GLE", 1.12, 1.9), ("OPEN_ACLASS", 1.9, 3.7), ("OPEN_300SL", 3.7, 4.92), ("OPEN_C63", 4.92, 6.92), ("OPEN_GCLASS", 6.92, 7.85),
              ("OPEN_E212", 7.85, 8.7), ("OPEN_S2026", 8.7, 10)],
    ),
    dict(  # 2
        cast=["HERO_V1", "GIVER_G1"], outfit=0, loc=YARD, car=True,
        state=("The rule of the whole film begins: GIVER_G1 gives HERO_V1 one car after another in this same yard, and every car turns him into a different person. State "
               "carried in: he has just asked what it would be like to have every model; this is the first present."),
        props=(f"The present is {CAR1}. The red ribbon and bow cover the hood and the doors. The side mirror of the front door nearest GIVER_G1 is broken off and already hangs "
               "upside down on one thin wire; there is no other mirror on that door. After it falls, that door has no mirror at all, only a short bare wire, and the one broken "
               "mirror lies on the pavement. HERO_V1 covers his eyes with both mitten hands. GIVER_G1 holds the loose end of the ribbon in his left mitten hand; his right hand is empty."),
        sound="a quiet bird, the ribbon sliding off, one clear metal clank of the mirror on the pavement.",
        staging=("Medium-wide shot at eye level from the front of the driveway. The old car with the giant red bow fills the middle; HERO_V1 stands in front of its headlight on "
                 "the right with both mitten hands over his eyes, chest out, already proud; GIVER_G1 stands beside the hood with the ribbon end in his hand. ON SCREEN: GIVER_G1 "
                 "on the left of the screen, HERO_V1 on the right of the screen, the car between and behind them, its hanging mirror clearly visible. CAMERA AXIS LOCK: every "
                 "shot is filmed from this same front side of the car."),
        shots=[
            "SHOT 1 (0.0-3.9s) — MEDIUM-WIDE, exactly the starting view: HERO_V1 bounces once on his short legs and asks with both hands still over his eyes; GIVER_G1 answers "
            "politely; the broken mirror swings a little on its wire. Visible: GIVER_G1, HERO_V1, the car.",
            "SHOT 2 (3.9-7.7s) — MEDIUM-WIDE from the same side, a little lower: GIVER_G1 pulls the ribbon and it slides off the car; the hanging mirror drops to the pavement "
            "with one clank at 4.9s and stays there. HERO_V1 takes both hands down, looks at the mirror on the ground, then at the car, lays one mitten hand on his chest and speaks, "
            "deeply moved. The door next to GIVER_G1 now has no mirror, only the bare wire. Visible: HERO_V1, GIVER_G1, the car, the mirror on the ground.",
            "SHOT 3 (7.7-10.0s) — MEDIUM CLOSE-UP on GIVER_G1 from the front, only the green hedge behind him and no part of the car in the picture: he looks calmly toward HERO_V1 "
            "and answers without any smile, then slowly looks down at the ground. Visible: GIVER_G1.",
        ],
        times=[("0.5-1.6", "thrilled, breathless"), ("1.9-3.7", "polite, a tiny pause after the first sentence"), ("5.4-7.5", "deeply moved, proud"), ("8.0-9.3", "completely dry, matter-of-fact")],
        final=("Medium close-up of GIVER_G1 in front of the green hedge, bow tie straight, mouth closed, eyes turned down to the ground."),
        next_open=("a snowy street seen from behind the same old car: the trunk is open and HERO_V1, now in a faded navy polo shirt with a white star, a gray cap and "
                   "a row of small pins, folds a thick brown jacket into it while NEIGHBOR_G2 stops on the sidewalk."),
        frame=("16:9 cinematic still, a frozen instant before any motion, in a small front yard: gray driveway #8E9296, red-brick wall, slate-blue garage door, green "
               f"hedge. In the middle stands a photorealistic {CAR1.split(':')[0][2:]}, faded dark green #2F4A3A, wrapped in one huge glossy red ribbon #C8202F with a big "
               "bow; the broken side mirror of the door nearest the left figure hangs upside down on one thin wire, with no other mirror on that door. Left: GIVER_G1, a pure-white #FFFFFF soft-3D figure with ONE white bow tie, holding the ribbon end. Right: "
               + HERO_SHORT.format(extra=", nothing worn") + ", both hands over his eyes, chest out. Soft daylight. No text or watermarks. " + B.FRAME_END),
    ),
    dict(  # 3
        cast=["HERO_V1", "NEIGHBOR_G2"], outfit=1, pins="a few", loc=SNOW, car=True,
        state=("The first car has already changed him: he is now the proud owner of an old car who thinks everything old is better. State carried in: GIVER_G1 "
               "gave him the old green car in the yard. This clip introduces the running habit of the film: his jacket always goes into the trunk, so that everybody "
               "can see the star on his shirt."),
        props=(f"The car is {CAR1}, with snow on the roof. On the front door nearest NEIGHBOR_G2 the lost mirror is replaced by one ordinary car side mirror of the same kind as the whole one, a rectangular dark green housing, held with gray tape; it does not move and nobody looks at it. HERO_V1 holds one thick dark-brown winter jacket #4A3529, folded, in both mitten hands above the open "
               "trunk; the trunk is empty and clean. NEIGHBOR_G2 has empty hands."),
        sound="soft snow quiet, one solid trunk thud, tiny teeth chattering at the end.",
        staging=("Medium-wide shot at eye level from behind the car. HERO_V1 stands at the open trunk with the folded jacket in both hands, in short sleeves in the "
                 "falling snow; NEIGHBOR_G2 stands on the sidewalk and looks at him. ON SCREEN: the open trunk and HERO_V1 on the left of the screen, NEIGHBOR_G2 on "
                 "the right of the screen. CAMERA AXIS LOCK: every shot is filmed from this same side, behind the car."),
        shots=[
            "SHOT 1 (0.0-4.0s) — MEDIUM-WIDE: HERO_V1 lays the jacket into the trunk as gently as a sleeping baby and pats it twice; snowflakes land on his bare "
            "forearms; NEIGHBOR_G2 tilts her head and asks. Visible: HERO_V1, NEIGHBOR_G2, the trunk.",
            "SHOT 2 (4.0-7.0s) — MEDIUM on HERO_V1 from the same side: he closes the trunk with one solid thud, turns to her, puts his chest out and points at the white "
            "star with his right mitten hand. Visible: HERO_V1.",
            "SHOT 3 (7.0-10.0s) — MEDIUM-WIDE from the same side: he stays in his proud pose, trembling a little, while a small round heap of snow grows on his cap; "
            "NEIGHBOR_G2 looks at the heap, then at him. Visible: HERO_V1, NEIGHBOR_G2, the car.",
        ],
        times=[("2.5-3.7", "honestly worried"), ("5.0-6.9", "proud, shivering, completely serious")],
        final=("Medium-wide: HERO_V1 on the left of the screen beside the closed trunk, chest out, one mitten hand on the star, a little heap of snow on his cap; "
               "NEIGHBOR_G2 on the right of the screen looking at him in silence."),
        next_open=("a sunny spring street: a close view of HERO_V1's chest as his mitten hand presses a sixth small silver pin into the row beside the white star, the "
                   "polished green car behind him."),
        frame=("16:9 cinematic still, a frozen instant before any motion, a residential street in falling snow, seen from behind a parked photorealistic 1989 "
               "Mercedes-Benz W124 sedan, faded dark green #2F4A3A, trunk open, the side mirror of its right front door, a rectangular dark green housing, held on with gray tape. Left, at the trunk: " + HERO_SHORT.format(extra=LOOK1.format(pins="a few"))
               + ", bare forearms, gently lowering a folded brown jacket #4A3529 into the trunk. Right, on the snowy sidewalk: NEIGHBOR_G2, a pure-white #FFFFFF "
               "soft-3D figure with ONE white hair roller on top of the bald head, watching him. Overcast winter light #DCE6EE. No text or watermarks. " + B.FRAME_END),
    ),
    dict(  # 4
        cast=["HERO_V1", "NEIGHBOR_G2", "KID_G3"], outfit=1, pins="six", loc=STREET, car=True,
        state=("Spring. He is so sure that everybody admires his car that he takes a compliment meant for something else. State carried in: his jacket stays in the "
               "trunk, and today he adds a sixth pin to his row. KID_G3 is the grandchild of NEIGHBOR_G2."),
        props=(f"The car is {CAR1}, freshly polished; the lost mirror on the far side, seen on the left of the screen next to HERO_V1's head, is replaced by one ordinary car side mirror of the same kind as the whole one, a rectangular dark green housing, held with gray tape; the near black mirror is whole. HERO_V1 presses the "
               "sixth pin to his chest with his right mitten hand; his left hand is empty. KID_G3 sits on a small shiny red bicycle #D8322B, both hands on the "
               "handlebar. NEIGHBOR_G2 has empty hands."),
        sound="one tiny click of the pin, a bicycle bell once, light street birds.",
        staging=("Close view of HERO_V1's chest and lower face at the side of the car, his right mitten hand at the sixth pin. He stands on the sidewalk with his back to "
                 "the car; NEIGHBOR_G2 is a few steps away on the sidewalk facing him; KID_G3 with the bicycle is on the sidewalk behind HERO_V1's side of the car, "
                 "outside this first view. ON SCREEN: HERO_V1 at screen-center; in the wider shots HERO_V1 is on the left of the screen, KID_G3 with the bicycle is "
                 "farther back on the far left edge, and NEIGHBOR_G2 is on the right of the screen. CAMERA AXIS LOCK: every shot is filmed "
                 "from this same sidewalk side."),
        shots=[
            "SHOT 1 (0.0-3.0s) — CLOSE-UP, slow tilt up from the six pins to his satisfied face: he presses the last pin in with one click and nods to himself. Visible: HERO_V1.",
            "SHOT 2 (3.0-7.2s) — MEDIUM TWO-SHOT from the sidewalk side: NEIGHBOR_G2 stops, delighted, looking just past him; HERO_V1 leans one elbow on the hood, "
            "crosses his short legs and thanks her like a film star. Visible: HERO_V1, NEIGHBOR_G2, the car.",
            "SHOT 3 (7.2-10.0s) — WIDER from the same side: NEIGHBOR_G2 points past him; now we see KID_G3 behind him on the small red bicycle, ringing the bell once. "
            "HERO_V1 turns his giant head slowly to the bicycle and his elbow slips off the hood. Visible: HERO_V1, NEIGHBOR_G2, KID_G3, the bicycle.",
        ],
        times=[("3.4-4.9", "delighted, warm"), ("5.5-7.0", "smooth, modest like a star"), ("7.6-8.9", "kind, dry")],
        final=("Wider shot: NEIGHBOR_G2 on the right of the screen still pointing, KID_G3 on the shiny red bicycle at the left edge, HERO_V1 between them, his elbow "
               "off the hood, staring at the bicycle."),
        next_open=("inside the moving old car: KID_G3 buckled in the back seat looking forward between the front seats, HERO_V1 at the wheel in his cap, both seen from "
                   "the passenger end of the dashboard."),
        frame=("16:9 cinematic still, a frozen instant before any motion, close view on a sunny residential street #FFF0CF: the chest and face of "
               + HERO_SHORT.format(extra=LOOK1.format(pins="six")) + ", pressing the sixth pin into the row with his right mitten hand, chin lifted, very satisfied. "
               "Right behind him, slightly soft, the polished photorealistic 1989 Mercedes-Benz W124 sedan, dark green #2F4A3A, chrome grille with the small standing "
               "star, its far side mirror, a rectangular dark green housing, held on with gray tape. Brick houses and green hedges far behind. No other people. No text or watermarks. " + B.FRAME_END),
    ),
    dict(  # 5
        cast=["HERO_V1", "KID_G3"], outfit=1, pins="six", loc=INSIDE, car=True,
        state=("He drives KID_G3 around the block at walking speed, on an empty quiet street. The child asks two honest questions about the car. State carried in: he "
               "believes that everything old is better."),
        props=("This is the inside of the same 1989 dark-green Mercedes-Benz W124 sedan. HERO_V1 sits in the driver's seat, right mitten hand on the steering wheel, "
               "left hand resting on the window crank of his door; his two short white legs go down through the hole in the floor. KID_G3 sits in the middle of the back seat in a child "
               "seat, wearing a fastened gray seat belt, both hands on the belt, both feet pulled up. The car rolls slowly and safely; no other traffic."),
        sound="a calm old engine, the squeak of the window crank, small quick footsteps on asphalt.",
        staging=("Medium two-shot from the passenger end of the dashboard, camera looking back into the car. HERO_V1 is at the wheel in the foreground, facing forward, toward "
                 "the camera side, with a proud calm face; KID_G3 is in the middle of the back seat, seen between the two front seats, looking forward at the dashboard. "
                 "ON SCREEN: HERO_V1 on the right of the screen, KID_G3 on the left of the screen, farther back. CAMERA AXIS LOCK: every shot is filmed from this same "
                 "passenger end of the dashboard."),
        shots=[
            "SHOT 1 (0.0-2.7s) — MEDIUM TWO-SHOT: KID_G3 looks over the whole dashboard and asks; HERO_V1 keeps his eyes on the road. Visible: HERO_V1, KID_G3.",
            "SHOT 2 (2.7-5.0s) — CLOSE-UP from the same side on HERO_V1's left mitten hand turning the window crank and on his pleased face as the window goes down in "
            "three little jerks. Visible: HERO_V1.",
            "SHOT 3 (5.0-7.4s) — LOW CLOSE-UP inside the footwell: through the rounded hole in the floor the gray asphalt slides past, and HERO_V1's two short white legs "
            "trot along on the road. KID_G3's voice comes from the back seat. Visible: HERO_V1's legs, the hole.",
            "SHOT 4 (7.4-10.0s) — MEDIUM TWO-SHOT as in the first shot: HERO_V1 answers with a perfectly calm face while his whole body bobs with his steps; KID_G3 "
            "slowly pulls the seat belt tighter. Visible: HERO_V1, KID_G3.",
        ],
        times=[("0.5-2.0", "curious, serious"), ("3.0-4.2", "very proud"), ("5.3-6.7", "careful, off screen"), ("7.8-9.0", "calm, final")],
        final=("Medium two-shot: HERO_V1 on the right of the screen at the wheel, proud and bobbing slightly, KID_G3 on the left in the back seat holding the seat belt "
               "with both hands, eyes on the floor."),
        next_open=("a small brown and orange kitchen from 1989 in the morning sun: HERO_V1 stands at the counter holding a plate in front of an old chrome toaster with a "
                   "small star, KID_G3 waiting at the table."),
        frame=("16:9 cinematic still, a frozen instant before any motion, inside a photorealistic 1989 Mercedes-Benz W124 sedan, camera at the passenger end of the dashboard looking "
               "back: beige fabric seats #B8A888, big black steering wheel with a star, a window crank on the driver's door. Right, driving: "
               + HERO_SHORT.format(extra=LOOK1.format(pins="six")) + ", looking forward, proud. Left, farther back in the rear seat: KID_G3, a small pure-white #FFFFFF "
               "soft-3D child with ONE white propeller cap, belted in a child seat, looking at the dashboard. A sunny green street outside. No text or watermarks. "
               + B.FRAME_END),
    ),
    dict(  # 6
        cast=["HERO_V1", "KID_G3"], outfit=1, pins="six", loc=KITCHEN, car=False,
        state=("At his home everything is as old as the car, and he is just as proud of it. State carried in: after the drive KID_G3 is his guest for breakfast and is "
               "already careful with everything he owns."),
        props=("HERO_V1 stands on one low wooden step stool at the counter, because he is short, and holds one empty cream plate #F4EFE4 in both mitten hands in front of the toaster. One slice of bread is inside the toaster; a thin line of gray "
               "smoke rises from it. KID_G3 sits on a chair at the wooden table, both hands on the table, an empty plate in front. There is exactly one slice of toast in "
               "the whole clip."),
        sound="a loud slow ticking of the toaster, one strong metal spring, the toast landing on the plate.",
        staging=("Medium-wide shot at counter height. HERO_V1 stands on the low step stool at the counter facing the old toaster, plate ready, in the pose of a goalkeeper; KID_G3 sits at the "
                 "table and watches the smoke. ON SCREEN: KID_G3 at the table on the left of the screen, HERO_V1 and the toaster on the right of the screen, the "
                 "telephone with the curly cord on the wall between them. CAMERA AXIS LOCK: every shot is filmed from this same side of the room."),
        shots=[
            "SHOT 1 (0.0-2.6s) — MEDIUM-WIDE: the toaster ticks loudly; HERO_V1 bends his short knees and holds the plate ready; KID_G3 leans back a little. Visible: "
            "HERO_V1, KID_G3, the toaster.",
            "SHOT 2 (2.6-4.8s) — CLOSE-UP from the same side: the spring fires, one black slice of toast flies up, turns once in the air and shows a clear pale star in the "
            "middle; it lands on the plate. Visible: the toaster, the toast, HERO_V1's hands with the plate.",
            "SHOT 3 (4.8-10.0s) — MEDIUM TWO-SHOT from the same side: HERO_V1 has already stepped down from the stool, stands on the floor beside the table and shows the smoking black toast to KID_G3 like a work of art; "
            "KID_G3 looks at the toast, then straight at him, and answers. Visible: HERO_V1, KID_G3, the toast.",
        ],
        times=[("5.2-7.4", "moved, full of love"), ("8.2-9.1", "quiet, relieved")],
        final=("Medium two-shot: HERO_V1 on the right of the screen holding the plate with the black toast and its pale star, proud; KID_G3 on the left at the table, hands "
               "flat, looking at him without blinking."),
        next_open=("a quiet evening inside the same old green car: HERO_V1's bare mitten hand strokes the wooden dashboard beside the round odometer, KID_G3 leaning in "
                   "beside him."),
        frame=("16:9 cinematic still, a frozen instant before any motion, a small 1989 kitchen in warm morning sun #FFE3B0: brown and orange tiles #B8683A, a cream wall "
               "telephone with a curly cord, a boxy old television. Right, at the counter: " + HERO_SHORT.format(extra=LOOK1.format(pins="six"))
               + ", standing on one low wooden step stool, knees bent, holding an empty plate ready in front of an old chrome toaster with a small star and a thin line of smoke. Left, at a wooden table: KID_G3, a "
               "small pure-white #FFFFFF soft-3D child with ONE white propeller cap, leaning back. No text or watermarks. " + B.FRAME_END),
    ),
    dict(  # 7
        cast=["HERO_V1", "KID_G3"], outfit=1, pins="six", loc=DUSK, car=True,
        state=("The last quiet moment with the first car. All day he was funny; now we see that he truly loves it. State carried in: after breakfast and a whole day of driving "
               "around the block he brings KID_G3 home, and the old car is about to reach a round number."),
        props=("This is the same 1989 dark-green Mercedes-Benz W124 sedan. The driver's window is all the way down. HERO_V1 sits in the driver's seat, left mitten hand resting on the "
               "open window frame, right mitten hand lying flat on the long strip of real wood beside him, next to the steering wheel. KID_G3 sits beside him in the front passenger seat on a booster cushion with a "
               "fastened gray seat belt, both hands in the lap. The car is almost home: it rolls its last meter slower than walking, stops in the second shot and then stands still. The odometer is one short row of small "
               "white digits on black number wheels."),
        sound="a calm old engine that goes quiet, one soft mechanical click of the number wheels, a cricket outside, soft fabric sliding.",
        staging=("Medium two-shot from outside the car, camera at the open driver's window, level with the faces, looking in. HERO_V1 is close to the camera in side view, facing the "
                 "steering wheel; KID_G3 is on the far seat and looks at the dashboard. The face of the steering wheel points at HERO_V1. ON SCREEN: the steering wheel at the left "
                 "edge, HERO_V1 on the right of the screen facing left, KID_G3 farther back, between the steering wheel and HERO_V1's face. CAMERA AXIS LOCK: every shot is filmed "
                 "from this same driver's window."),
        shots=[
            "SHOT 1 (0.0-3.7s) — MEDIUM TWO-SHOT, exactly the starting view: the car rolls its last meter along the quiet curb, slower than walking; HERO_V1 slowly strokes the strip of wood with his right mitten hand and "
            "speaks quietly, almost a whisper; KID_G3 listens. Visible: HERO_V1, KID_G3.",
            "SHOT 2 (3.7-5.3s) — CLOSE-UP of the dashboard: the small number wheels turn over together from all nines to all zeros with one soft click, and the car comes to a "
            "gentle stop; beside them HERO_V1's white mitten hand stops moving. Visible: the odometer, HERO_V1's hand.",
            "SHOT 3 (5.3-10.0s) — MEDIUM TWO-SHOT as in the first shot: KID_G3 turns to him and asks; he looks at the dashboard for one long second and answers very softly. KID_G3 "
            "puts one small mitten hand on the wood next to his. Then a wide glossy red ribbon #C8202F slides down from above like a curtain, right in front of HERO_V1's eyes; he "
            "does not move at all. Visible: HERO_V1, KID_G3, the ribbon.",
        ],
        times=[("0.6-3.2", "tender, low, full of respect"), ("5.5-6.8", "curious, quiet"), ("7.2-8.7", "very soft, a small pause after the first word")],
        final=("Medium two-shot through the open window: the wide red ribbon hangs in front of HERO_V1's eyes, his mouth closed, his hand still on the wood; KID_G3 looks at the ribbon."),
        next_open=("the same front yard as at the beginning, in bright daylight: a small sun-yellow car with a huge red bow, GIVER_G1 beside it, HERO_V1 knocking on its fender with "
                   "one hand."),
        frame=("16:9 cinematic still, a frozen instant before any motion, blue dusk. Camera outside the open driver's window of a photorealistic 1989 Mercedes-Benz W124 sedan, dark "
               "green #2F4A3A, looking in at face level: beige seats, wooden dashboard strip #7A4E2D, amber gauge light. Right, close, in side view facing left: "
               + HERO_SHORT.format(extra=LOOK1.format(pins="six")) + ", one hand on the wooden strip. The black steering wheel at the left edge faces him, seen from the "
               "side. Farther back, between wheel and face: KID_G3, a small pure-white soft-3D child with ONE white propeller cap, belted in the passenger seat, looking at the "
               "dashboard. No text or watermarks. " + B.FRAME_END),
    ),
    dict(  # 8
        cast=["HERO_V1", "GIVER_G1"], outfit=1, pins="six", loc=YARD2, car=True,
        state=("The rule of the film repeats: the same yard, the same bow, a new car. One second ago he was still in love with his old car, so he inspects the new one like a strict "
               "customs officer. State carried in: he still wears the clothes of the first car, and the red ribbon has just been taken from his eyes."),
        props=(f"The present is {CAR2}. One huge red bow sits on the hood, and its wide ribbon hangs down over the front and hides the star in the grille until "
               "GIVER_G1 moves it aside. HERO_V1 has empty hands. GIVER_G1 has empty hands."),
        sound="two hollow plastic knocks, a quiet bird, soft satin ribbon moving, one tiny bright chime of the star.",
        staging=("Medium-wide shot at eye level from the front of the driveway, the same view as every present in this film. The small yellow car with the giant red bow fills the "
                 "middle; HERO_V1 stands at its front fender and holds one closed mitten hand against it, his head tilted, suspicious; GIVER_G1 stands perfectly straight beside the "
                 "other fender. ON SCREEN: GIVER_G1 on the left of the screen, HERO_V1 on the right of the screen, the car between them. CAMERA AXIS LOCK: every shot is filmed from "
                 "this same front side of the car."),
        shots=[
            "SHOT 1 (0.0-3.9s) — MEDIUM-WIDE, exactly the starting view: HERO_V1 knocks twice on the fender, tok tok, listens with his giant head close to it, and gives his "
            "verdict; GIVER_G1 answers without moving. Visible: GIVER_G1, HERO_V1, the car.",
            "SHOT 2 (3.9-6.4s) — MEDIUM on HERO_V1 from the same side: he takes one step back, folds his short arms over the star on his chest and asks, very severe. Visible: HERO_V1, "
            "the yellow hood.",
            "SHOT 3 (6.4-10.0s) — MEDIUM from the front, close to the grille: GIVER_G1 lifts the hanging ribbon aside with two fingers of his mitten hand; the big star in the grille "
            "shines, and he answers. HERO_V1 stares for one silent second, then drops to his knees, puts both arms around the front of the car and lays his cheek on the star. "
            "Visible: GIVER_G1, HERO_V1, the star.",
        ],
        times=[("1.5-2.4", "disappointed, a strict expert"), ("2.7-3.8", "polite, correct"), ("4.5-5.8", "very suspicious"), ("6.8-8.0", "calm, he already knows the result")],
        final=("Medium view from the front: HERO_V1 on his knees on the right of the screen, both arms around the grille, cheek on the big star, completely in love; GIVER_G1 on the left "
               "of the screen, upright, holding the ribbon."),
        next_open=("a view from inside the small open trunk of the yellow car looking out to an autumn street: HERO_V1, now in a new burgundy polo with a price tag and a key on a chain, "
                   "pushes a thick brown jacket in; NEIGHBOR_G2 stands behind him."),
        frame=("16:9 cinematic still, a frozen instant before any motion, exactly the same small front yard as in the attached picture: gray driveway #8E9296, red-brick wall, slate-blue "
               f"garage door, green hedge, apple tree. In the middle stands a photorealistic {CAR2.split(':')[0][2:]}, glossy sun yellow #F0B41E, with one huge glossy red bow #C8202F on "
               "the hood; its wide ribbon hangs over the middle of the grille. Left: GIVER_G1, a pure-white #FFFFFF soft-3D figure with ONE white bow tie, standing straight, empty hands. "
               "Right: " + HERO_SHORT.format(extra=LOOK1.format(pins="six")) + ", one closed hand against the front fender, head tilted. No text or "
               "watermarks. " + B.FRAME_END),
    ),
    dict(  # 9
        cast=["HERO_V1", "NEIGHBOR_G2"], outfit=2, loc=AUTUMN, car=True,
        state=("The second car has changed him: now he is proud of having something new. The running habit of the film returns: his jacket always goes into the trunk, so that everybody "
               "can see the star. This trunk is small and already full of things for polishing the car. State carried in: NEIGHBOR_G2 knows this habit from the winter."),
        props=(f"The car is {CAR2}; no bow and no ribbon now. In its small trunk: one gray plastic bucket with two yellow sponges and four blank white spray bottles. HERO_V1 pushes his one "
               "thick dark-brown winter jacket #4A3529 on top of them with both mitten hands. The blank price tag swings on its string from his left sleeve. NEIGHBOR_G2 has empty "
               "hands."),
        sound="wind in dry leaves, thick fabric being squeezed, plastic bottles bumping, one click of the trunk lid.",
        staging=("The camera is inside the small trunk and looks out: the open trunk frames the picture, the bucket and the bottles are dark at the bottom edge. HERO_V1 stands right "
                 "outside, facing the camera, bent over the jacket; NEIGHBOR_G2 stands on the sidewalk a few steps behind him, also facing the camera. ON SCREEN: HERO_V1 on the left half of the "
                 "screen, NEIGHBOR_G2 on the right, farther back. CAMERA AXIS LOCK: after this first view every shot is filmed from the sidewalk side behind the car, HERO_V1 still on "
                 "the left of the screen, NEIGHBOR_G2 on the right."),
        shots=[
            "SHOT 1 (0.0-3.3s) — FROM INSIDE THE TRUNK, exactly the starting view: he presses the jacket down with both hands, it slowly rises again like dough; he puts one short white foot on it and "
            "pushes with all his weight, wobbling on the other leg. Visible: HERO_V1, NEIGHBOR_G2, the jacket.",
            "SHOT 2 (3.3-6.3s) — MEDIUM TWO-SHOT from the sidewalk: he shuts the trunk lid, one brown jacket sleeve still hangs out; NEIGHBOR_G2 follows the swinging price tag with her "
            "eyes, points at it and tells him kindly. Visible: HERO_V1, NEIGHBOR_G2, the car.",
            "SHOT 3 (6.3-10.0s) — MEDIUM CLOSE-UP on HERO_V1 from the same side: he looks at the tag, turns the arm so that everybody can see it, lifts his chin and answers with a "
            "perfectly serious face. Behind him the trunk lid quietly pops open again and the jacket swells out. He does not notice. Visible: HERO_V1, the trunk.",
        ],
        times=[("3.8-6.0", "kind, helpful, a little embarrassed for him"), ("6.8-9.0", "calm and proud, a short pause after the first sentence")],
        final=("Medium close-up: HERO_V1 on the left of the screen, chin up, his left arm held so that the blank price tag hangs in clear view; behind him the open trunk with the swollen "
               "brown jacket."),
        next_open=("a small steel elevator: HERO_V1 and NEIGHBOR_G2 stand side by side facing the camera, and he holds up the car key on its chain between them."),
        frame=("16:9 cinematic still, a frozen instant before any motion, camera inside the small open trunk of a photorealistic sun-yellow #F0B41E Mercedes-Benz A-Class W177 "
               "hatchback, looking out: a gray bucket and blank white bottles at the bottom edge. Outside on the left, bent toward us, "
               "pushing one thick dark-brown jacket in with both hands: " + HERO_SHORT.format(extra=LOOK2) + ". Farther back on the right, on the sidewalk: NEIGHBOR_G2, a "
               "pure-white soft-3D figure with ONE white hair roller on top. Autumn street. No text or watermarks. "
               + B.FRAME_END),
    ),
    dict(  # 10
        cast=["HERO_V1", "NEIGHBOR_G2"], outfit=2, loc=THREE, car=False,
        state=("He shows his car key to everybody, everywhere, and always gives the same answer, because he does not want to say which model it is. State carried in: the price tag still "
               "hangs on his sleeve; NEIGHBOR_G2 meets him in three places on the same day."),
        props=("HERO_V1 holds up the one black car key by its silver chain with his left mitten hand, the one next to NEIGHBOR_G2, at chest height, between himself and NEIGHBOR_G2, in exactly the same way in all "
               "three places. NEIGHBOR_G2 has empty hands."),
        sound="a quiet elevator hum, one soft ding, a faint dentist's drill behind a door, a small bakery bell.",
        staging=("Medium two-shot at eye level. HERO_V1 and NEIGHBOR_G2 stand side by side in a small steel elevator, both facing the camera; the key hangs in the air between them. "
                 "ON SCREEN: HERO_V1 on the left of the screen, NEIGHBOR_G2 on the right of the screen, the key between them. CAMERA AXIS LOCK: the camera is in front of them in all three places, at "
                 "the same height and distance, so only the place behind them changes."),
        shots=[
            "SHOT 1 (0.0-3.6s) — THE ELEVATOR, exactly the starting view: the key turns slowly on its chain; NEIGHBOR_G2 looks at it, then at him, and asks out of politeness; he answers "
            "to the ceiling, very satisfied. Visible: HERO_V1, NEIGHBOR_G2.",
            "SHOT 2 (3.6-6.5s) — THE DENTIST'S WAITING ROOM, the same framing: both sit on wooden chairs, HERO_V1 with a pale-blue paper bib over his polo, the key in the same place in "
            "the air. NEIGHBOR_G2 asks the next question. He opens nothing but his eyes stay on her, then he slowly looks away; the key trembles. Visible: HERO_V1, NEIGHBOR_G2.",
            "SHOT 3 (6.5-10.0s) — THE BAKERY QUEUE, the same framing: he finally answers, faster and quieter. NEIGHBOR_G2 leans back and looks past him through the shop window, where a small "
            "sun-yellow hatchback is parked, softly blurred. He takes one step sideways and blocks the view with his giant head. Visible: HERO_V1, NEIGHBOR_G2, the shop window.",
        ],
        times=[("0.8-2.0", "polite small talk"), ("2.3-3.3", "grand, slow"), ("4.2-5.1", "simply curious"), ("7.0-7.9", "quick, quiet, caught")],
        final=("The bakery, medium two-shot: HERO_V1 one step to the right of his old place, his giant head in front of the shop window, looking straight ahead, mouth closed; NEIGHBOR_G2 "
               "on the right of the screen looks at him, not impressed."),
        next_open=("a small dark dining table with one candle: HERO_V1 with a bowl of dry noodles, KID_G3 opposite him, and the car key lying on a fine plate at the head of the table."),
        frame=("16:9 cinematic still, a frozen instant before any motion, eye-level medium two-shot in a small elevator with brushed steel walls #A9AFB3 and soft white light. Both figures "
               "stand side by side and face the camera. Left: " + HERO_SHORT.format(extra=LOOK2.replace("a black car key on a silver chain around his neck, no cap", "no cap"))
               + ", chin lifted, holding up one black car key with a tiny star by its silver chain, between the two of them. Right: NEIGHBOR_G2, a pure-white #FFFFFF soft-3D figure with ONE "
               "white hair roller on top of the head, looking at the key. Only soft blurred reflections in the steel. No other people, no "
               "text, no watermark. " + B.FRAME_END),
    ),
]

# ---------------------------------------------------------------- pictures without credits
SHEET = ("Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the same height and scale, "
         "left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body and same proportions in every view, with only this: "
         "{marker}. Relaxed neutral pose, arms at the sides, plain light-grey background, soft even light. The back is completely smooth: no tail, no bump, no seam, no "
         "folds, no extra limb, no face on the back of the head. The sides of the head are one smooth empty curve. Bare hands, no line at the wrists. No other props, no text, "
         "no labels, no watermark.")
PORTRAIT = ("Exactly the same character as in the attached picture: same huge round smooth white #FFFFFF head, same two small dark oval eyes #222222, same short flat mouth "
            "#222222, same small white body, mitten hands and short legs, no nose, no ears, no hair. {change} Full body, front view, standing, plain light-grey background, soft "
            "even light, high-quality soft 3D render. No text, no watermark.")
OUT1 = ("he wears one faded navy-blue polo shirt #34466B with a small collar, a white three-pointed star in a ring on the left side of the chest, short sleeves above the "
        "elbows, a flat gray wool cap #6E6A63 and six small round silver pins in one row on the right side of the chest; legs and feet bare and white")
OUT2 = ("he wears one brand-new burgundy polo shirt #7A1F2E with a small crisp collar, a white three-pointed star in a ring on the left side of the chest, short sleeves above the "
        "elbows, one small blank white cardboard price tag on a short white string hanging from the end of his left sleeve, and one black car key with a tiny silver star on a thin silver "
        "chain around the neck; the top of the head is bare and smooth; legs and feet bare and white; no letters or numbers anywhere")
MARK = {"GIVER_G1": "one plain white bow tie at the neck", "NEIGHBOR_G2": "one big white cylindrical hair roller on the very top of the smooth bald head",
        "KID_G3": "one white cap with a small white propeller on top"}
EMPTY = ("Photorealistic 16:9 cinematic still, EMPTY place without people: {first} In the middle of the driveway, front three-quarters toward the camera, stands {car}. "
         "Physically accurate real car: correct proportions, lights, grille, wheels, glass and reflections; blank license plate. {ribbon} Clear soft late-morning daylight "
         "#F6F1E4 from the upper left. No text, no watermark.")
SAME = "exactly the same yard, camera position, lens and light as in the attached picture; only the car is different."
TESTS = [
    ("Проба 1: дворът и старата E-Class (образец за двора в целия филм)",
     EMPTY.format(first="the front yard of a small house, a clean gray paved driveway #8E9296, a warm red-brick wall #A65A3C with one closed slate-blue garage door #5B6B73, a "
                        "trimmed green hedge #4F7A45 on the left, a small apple tree on the right.", car=CAR1, ribbon="No ribbon.")),
    ("Проба 2: най-новата S-Class (съставка: проба 1)",
     EMPTY.format(first=SAME, car=("the newest 2026 facelift Mercedes-Benz S-Class W223 long sedan in deep obsidian black #0F1114: a large chrome grille with four horizontal bars "
                                   "and a softly glowing outline, slim headlights with small star-shaped light graphics, a standing star on the hood, flush door handles, long smooth body"),
                  ribbon="No ribbon.")),
    ("Проба 2б: S-Class с новата предница (съставка: проба 2)",
     "Exactly the same photorealistic picture as the attached one: same yard, camera position, lens, daylight and the same long black Mercedes-Benz S-Class sedan. Change only "
     "the front of the car to the 2026 facelift: 1) the chrome grille is about 20 percent larger, wider and taller, with four horizontal chrome bars and a thin softly glowing "
     "white light line all around its frame; 2) inside each slim headlight there are two clearly visible glowing white three-pointed star-shaped daytime lights side by side, in "
     "place of the old light strip; 3) the standing star on the hood glows softly white. Everything else stays the same. Blank license plate. No people, no text, no watermark."),
    ("Проба 3: G-Class (съставка: проба 1)",
     EMPTY.format(first=SAME, car=("a current Mercedes-Benz G-Class in glossy black #101214: tall square body, flat windshield, round headlights, turn signals on top of the front "
                                   "fenders, exposed door hinges, a spare wheel on the rear door, side steps"), ribbon="No ribbon.")),
    ("Проба 4: 300 SL Gullwing (съставка: проба 1)",
     EMPTY.format(first=SAME, car=("a 1955 Mercedes-Benz 300 SL Gullwing coupe in silver #C4C8CC: low rounded body, wide oval grille with one large star, round headlights, small "
                                   "eyebrow ridges above the wheels, both doors raised upward like wings, red leather inside"), ribbon="No ribbon.")),
    ("Проба 5: A-Class (съставка: проба 1)", EMPTY.format(first=SAME, car=CAR2, ribbon="No ribbon.")),
]
PREP = [("HERO_V1, Body (съставка: IMG_1611-hero.jpg; Portrait е самата снимка)", SHEET.format(marker="no marker and no clothes at all")),
        ("HERO_CAR1, Portrait (съставка: IMG_1611-hero.jpg)", PORTRAIT.format(change="The only change: " + OUT1 + ".")),
        ("HERO_CAR1, Body (съставка: неговият Portrait)", SHEET.format(marker=OUT1)),
        ("HERO_CAR2, Portrait (съставка: IMG_1611-hero.jpg)", PORTRAIT.format(change="The only change: " + OUT2 + ".")),
        ("HERO_CAR2, Body (съставка: неговият Portrait)", SHEET.format(marker=OUT2))]
for k, m in MARK.items():
    kid = " He is a child: about 60% of the height, the same simple proportions." if k == "KID_G3" else ""
    PREP += [(f"{k}, Portrait (съставка: IMG_1611-hero.jpg)", PORTRAIT.format(change=f"The only change: {m}.{kid}")),
             (f"{k}, Body (съставка: неговият Portrait)", SHEET.format(marker=m))]

MATCH = ("Match cut of the attached picture. The white figure stays exactly the same: same size, same place in the picture, same head, same eyes and mouth, same pose, same raised "
         "hand and same hand on the steering wheel, same camera position and same lens. Change ONLY the car around him: now he sits inside {car} Photorealistic, exactly the real "
         "interior. Exactly one figure. No text, no letters, no watermark.")
CABINS = [
    ("OPEN_GLE", "a real 2022 Mercedes-Benz GLE SUV (W167). Saddle brown leather seats with dark piping, a wide dashboard with two flat screens joined side by side in one frame, four "
     "rectangular metal air vents in a row under them, light open-pore wood trim, two big padded grab handles rising on both sides of the center console, black steering wheel with the "
     "small three-pointed star in the center, a large panoramic glass roof. Bright morning, a quiet suburban school street with green trees outside."),
    ("OPEN_ACLASS", "a real 2020 Mercedes-Benz A-Class hatchback (W177). Compact sporty cabin, two-tone black and light grey leather sport seats with integrated headrests, one long thin "
     "freestanding double screen on a low dashboard with no hood above it, three round turbine-shaped metal air vents in the middle glowing purple inside, pink and purple ambient light "
     "lines, black flat-bottomed steering wheel with the small three-pointed star in the center. Evening, a busy shopping street outside."),
    ("OPEN_300SL", "a real 1955 Mercedes-Benz 300 SL Gullwing. Bright red leather bucket seats and red leather trim, a silver painted metal dashboard with two large round chrome dials, a "
     "big thin ivory steering wheel with a chrome horn ring and the small three-pointed star in the center, no screens at all, a curved low windshield, the gullwing door above him open "
     "upward like a wing, sunny coast road outside."),
    ("OPEN_C63", "a real 2019 Mercedes-AMG C63 S sedan (W205). Black Nappa leather AMG performance bucket seats with red stitching and integrated headrests, bright red seat belt, glossy "
     "carbon fiber center console with a small round analog clock, three round metal air vents in the middle of the dashboard, one small freestanding tablet screen above them, two round "
     "analog dials behind a thick flat-bottomed black steering wheel with a red mark at the top and the small three-pointed star in the center. Night, neon city street outside."),
    ("OPEN_GCLASS", "a real 2024 Mercedes-Benz G-Class (G-Wagen). Rich dark brown Nappa leather seats with diamond quilting, a tall flat upright windshield, a boxy upright dashboard with "
     "two wide flat screens joined side by side, round metal air vents shaped like the round headlights, a big solid grab handle on the dashboard in front of the passenger seat, three "
     "switches in the middle of the dashboard, black steering wheel with the small three-pointed star in the center, square upright side windows. High view over a mountain road in golden "
     "sunlight outside."),
    ("OPEN_E212", "a real 2012 Mercedes-Benz E-Class wagon (S212). Light almond beige leather seats, a classic straight dashboard with glossy brown walnut wood trim, one small screen built "
     "into the dashboard under a hood, four rectangular air vents in a row with a small round analog clock between the middle ones, three round analog dials behind a black leather "
     "four-spoke steering wheel with the small three-pointed star in the center, many small buttons, no tablet and no ambient light. Behind the seats the long wagon cargo area is packed "
     "to the roof with suitcases and a rolled carpet. Grey rainy day on a highway outside."),
]

RULES = [
    "Клипове 1–5 са готови и одобрени (30.12.2026). Точните промптове, с които са направени, са в `prompts-used/clip1.txt` до `clip5.txt`; общите правила в този документ са допълнени след тях.",
    "Очите са винаги отворени овали, героят само леко се подсмихва и никога не се смее с широко отворена уста. Кормилото гледа към шофьора. Няма букви по дрехите и етикета (30.12.2026).",
    "Първата сцена и нейните реплики са одобрени от Ralitsa на 29.12.2026. Планът с девет коли е `Every-Mercedes-Outline-v3.md`. Репликите се вземат направо от `story_v3.py`.",
    "Клип 1: във Flow се прави само говоренето, без нито една смяна (кадър OPEN_S2026, 10 кредита). После устните се слагат върху чистите кадри на седемте салона и смяната се сглобява тук. Времената са под промпта; точните се вземат от Whisper.",
    "Истинска марка и модели, реалистични 3D коли: решение на Ralitsa, само за този филм. Надписите и номерата са празни, единственият знак е звездата.",
    "Тялото и лицето на HERO_V1 не се променят. Дрехите са само по колата (решение на Ralitsa, изключение от „без аксесоари“ в master prompt-а). Затова за всяка кола във Flow има отделен запис на героя с дрехите: HERO_CAR1, HERO_CAR2 и така нататък, винаги с гласа Achird.",
    "Подаръчният двор е винаги същият, под същия ъгъл: проба 1 е образецът.",
    "Първо пробните кадри на колите (0 кредита). Ако Flow откаже марката или нарисува друга кола, спираме и решаваме заедно, преди да се харчат кредити.",
    "Всеки клип започва с нов кадър под нов ъгъл. Клиповете се пускат един по един, по реда на филма: Omni 1.2 Flash, 360p, 10 сек, x1 = 10 кредита.",
    "Преди да се харчат кредити, Claude пита. В акаунта влиза само Ralitsa.",
]
INGREDIENTS = ["OPEN_S2026 + HERO_V1", "START_01 + HERO_V1 + GIVER_G1", "START_02 + HERO_CAR1 + NEIGHBOR_G2", "START_03 + HERO_CAR1 + NEIGHBOR_G2 + KID_G3",
               "START_04 + HERO_CAR1 + KID_G3", "START_05 + HERO_CAR1 + KID_G3", "START_C7 + HERO_CAR1 + KID_G3",
               "START_C8 + HERO_CAR1 + GIVER_G1", "START_C9 + HERO_CAR2 + NEIGHBOR_G2", "START_C10 + HERO_CAR2 + NEIGHBOR_G2"]
PROGRESS = [(1, "1–5", "готови и одобрени от Ralitsa (30.12.2026), `Mercedes-FULL.mp4`, 50 сек", "Съставки във Flow: " + "; ".join(f"{i + 1} = {x}" for i, x in enumerate(INGREDIENTS)) + ".")]
PROGRESS += [(d, f"{d * 5 - 4}–{min(d * 5, N)}", "промптовете и началните кадри са готови; клиповете чакат кредити" if d == 2 else "предстои", "") for d in range(2, (N + 4) // 5 + 1)]


# ---------------------------------------------------------------- assembling and checking
def lines_of(i, c):
    said = PLAN[i][2]
    assert len(said) == len(c["times"]), f"clip {i + 1}: {len(said)} lines, {len(c['times'])} times"
    return [(t, ID[w], tone, line) for (w, line), (t, tone) in zip(said, c["times"])]


def video_prompt(i, c):
    n, L = i + 1, lines_of(i, c)
    outfit = OUTFITS[c["outfit"]].format(pins=c.get("pins", ""))
    speakers = list(dict.fromkeys(w for _, w, _, _ in L))
    return [
        B.OPENING, FACE_RULE, HANDS, NO_NAMES, EYES, *([CAR_RULE] if c["car"] else []),
        (FORMAT.format(shots=len(c["shots"])) if len(c["shots"]) > 1 else swap(FORMAT, ("with {shots} connected timed shots", "as ONE single continuous locked shot without any cut"))) + f" SOUND, only quiet natural sounds of the scene: {c['sound']} LIGHT, must match the starting frame in every shot: {c['loc']['light']}",
        B.ASK,
        f"STORY POSITION: Clip {n} of {N}, timeline {ts(i * 10)}-{ts(n * 10)} of the {N * 10}-second story \"{TITLE}\". Story so far: {c['state']}",
        CHAR_LOCK,
        HERO + outfit,
        *[GUESTS[k] for k in c["cast"] if k != "HERO_V1"],
        f"PRESENCE: in this clip — {', '.join(c['cast'])}. Nobody else enters or leaves. No other character is visible; no unannounced extra and no second main hero.",
        "VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): " + " ".join(VOICES[k] for k in speakers),
        "SETTING / PROPS / CURRENT STATES: " + c["loc"]["desc"] + " Props and states now: " + c["props"],
        B.COLOR_LOCK.format(palette=c["loc"]["palette"], light=c["loc"]["light"]),
        "SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: " + c["staging"],
        NO_MORPH + BACK_RULE,
        "TIMED SHOTS (exactly 10.0 seconds in total): " + " ".join(c["shots"]),
        B.DIALOGUE_HEAD + " " + " ".join(f'{t}s | {w} (voice {w}) | {tone} | "{line}"' for t, w, tone, line in L) + B.SPEECH_RULE,
        "FINAL FRAME OF THIS CLIP: " + c["final"] + END_HOLD,
        f"NEXT CLIP (Clip {n + 1}) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last image): {c['next_open']}",
        B.CLOSING,
    ]


MUST = ["Use the user-supplied starting frame", "ALWAYS ASK FOR PERMISSION", "STORY POSITION", "MANDATORY CHARACTER / REFERENCE LOCK", "PRESENCE", "VOICE LOCK",
        "SETTING / PROPS", "MANDATORY COLOR / LIGHTING LOCK", "SPATIAL STAGING", "ON SCREEN", "CAMERA AXIS LOCK", "NO-MORPHING RULES", "BACK VIEW RULE", "TIMED SHOTS",
        "EXACT SPOKEN DIALOGUE", "FINAL FRAME", "NEXT CLIP (Clip", "Use Omni 1.2 Flash"]


def check():
    bad, frames = [], set()
    for i, c in enumerate(CLIPS):
        n, text = i + 1, "\n".join(video_prompt(i, c))
        bad += [f"{n}: липсва {m}" for m in MUST if m not in text]
        L = lines_of(i, c)
        w = sum(len(re.findall(r"[A-Za-z0-9'\-]+", x[3])) for x in L)
        if not (14 if n == 1 else 8) <= w <= 18:
            bad.append(f"{n}: {w} думи")
        for t, who, _, line in L:
            a, b = map(float, t.split("-"))
            rate = len(re.findall(r"[A-Za-z0-9'\-]+", line)) / (b - a)
            if rate > 3.6:
                bad.append(f"{n}: „{line}“ е твърде бърза ({rate:.1f} думи/сек)")
            if who not in c["cast"] or VOICES[who] not in text:
                bad.append(f"{n}: {who} няма роля или глас")
        t = [tuple(map(float, x[0].split("-"))) for x in L]
        if any(t[k][1] > t[k + 1][0] for k in range(len(t) - 1)) or t[-1][1] > 9.5:
            bad.append(f"{n}: репликите се застъпват или няма тишина накрая")
        cuts = [tuple(map(float, re.search(r"\(([\d.]+)-([\d.]+)s\)", s).groups())) for s in c["shots"]]
        if cuts[0][0] != 0 or cuts[-1][1] != 10 or any(cuts[k][1] != cuts[k + 1][0] for k in range(len(cuts) - 1)):
            bad.append(f"{n}: кадрите не са точно 10 секунди")
        if B.FRAME_END not in c["frame"] or c["frame"] in frames:
            bad.append(f"{n}: началният кадър")
        fw = len(c["frame"].split())
        if fw > 175:
            bad.append(f"{n}: началният кадър е {fw} думи")
        frames.add(c["frame"])
        if len(c["cast"]) > 3:
            bad.append(f"{n}: повече от 4 съставки")
        if re.search(r"about eighty|where an ear|same voice as before", text):
            bad.append(f"{n}: забранени думи")
    cuts = CLIPS[0]["cuts"]
    if cuts[0][2] > 3 or len({x[0] for x in cuts}) < 3 or cuts[0][1] != 0 or cuts[-1][2] != 10 or any(x[2] != y[1] for x, y in zip(cuts, cuts[1:])):
        bad.append("1: смените на салоните")
    return bad


INTRO = (f"{N} клипа по 10 сек (9:30), 16:9, реалистични 3D коли и нашият бял герой, реплики на английски, без разказвач, по master prompt-а. Прави се във Google Flow по 5 "
         "клипа на ден. Промптовете се пишат по пет, за да се съобразят с истинските клипове от предния ден.")


def sections():
    """(вид, текст) за Markdown и HTML от едно място."""
    yield "h1", TITLE
    yield "p", INTRO
    yield "h2", "Правилата за това видео"
    yield "ul", RULES
    yield "h2", "Напредък"
    yield "table", (["Ден", "Клипове", "Статус", "Бележки"], PROGRESS)
    yield "h2", "Героите"
    yield "table", (["ID", "Кой е", "Белег", "Глас във Flow"],
                    [(ID[a], b, m, FLOW_VOICE[ID[a]]) for a, b, m, _ in S.CAST])
    yield "h2", "Първо: пробни кадри на колите (0 кредита)"
    for t, p in TESTS:
        yield "h3", t
        yield "code", p
    yield "h2", "Героите във Flow (0 кредита)"
    for t, p in PREP:
        yield "h3", t
        yield "code", p
    yield "h2", f"Промптовете (написани: клипове 1–{len(CLIPS)})"
    for i, c in enumerate(CLIPS):
        yield "h3", f"CLIP {i + 1} OF {N} — VIDEO PROMPT ({ts(i * 10)}–{ts(i * 10 + 10)})"
        yield "p", f"{PLAN[i][0]}. {PLAN[i][1]} Чувство: {PLAN[i][3]}."
        yield "code", "\n\n".join(video_prompt(i, c))
        yield "h3", f"CLIP {i + 1} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)"
        yield "code", c["frame"]
        if c.get("cuts"):
            yield "p", "Сглобяване тук, без кредити: салонът се сменя в тези секунди (приблизително, по думите)."
            yield "table", (["Кадър във Flow", "От", "До"], c["cuts"])
            yield "h3", "Салоните за клип 1 (0 кредита, съставка: OPEN_S2026)"
            for name, car in CABINS:
                yield "p", name
                yield "code", MATCH.format(car=car)
    yield "h2", f"Планът на {N}-те клипа"
    yield "table", (["Клип", "Време", "Кола", "Какво става"], [(i + 1, ts(i * 10), p[0], p[1]) for i, p in enumerate(PLAN)])


def write():
    E, md, h = html.escape, [], [f"<html><head><meta charset='utf-8'><title>{TITLE}</title></head><body style='font-family:Calibri'>"]
    for kind, x in sections():
        if kind in ("h1", "h2", "h3"):
            md += ["#" * int(kind[1]) + " " + x, ""]
            h.append(f"<{kind}>{E(x)}</{kind}>")
        elif kind == "p":
            md += [x, ""]
            h.append(f"<p>{E(x)}</p>")
        elif kind == "ul":
            md += [f"- {r}" for r in x] + [""]
            h.append("<ul>" + "".join(f"<li>{E(r)}</li>" for r in x) + "</ul>")
        elif kind == "code":
            md += ["```", x, "```", ""]
            h += [f"<p>{E(q)}</p>" for q in x.split("\n\n")]
        else:
            head, rows = x
            md += ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows] + [""]
            h.append("<table border='1' cellpadding='4'><tr>" + "".join(f"<th>{E(c)}</th>" for c in head) + "</tr>"
                     + "".join("<tr>" + "".join(f"<td>{E(str(c))}</td>" for c in r) + "</tr>" for r in rows) + "</table>")
    (HERE / f"{STEM}.md").write_text("\n".join(md), encoding="utf-8")
    (HERE / f"{STEM}.html").write_text("\n".join(h + ["</body></html>"]), encoding="utf-8")
    subprocess.run(["textutil", "-convert", "docx", f"{STEM}.html", "-output", f"{STEM}.docx"], cwd=HERE, check=True)


if __name__ == "__main__":
    problems = check()
    print("проверка:", problems or "няма проблеми")
    if not problems:
        write()
        print("записан", STEM, "| клипове:", len(CLIPS), "| проби:", len(TESTS), "| картинки за героите:", len(PREP))
