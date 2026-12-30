"""Clips 36-40 (29.12.2026), written after 33-35 with the rule "every clip has to be felt" (how-we-work/08-strong-start.md). Used by make_production.py.
One feeling and one small gesture per clip: 36 a hand on a shoulder, 37 the blanket pulled up again, 38 the laptop closed at the word rent
(the bail was Marco's rent, clip 35), 39 a hand over FUN CRIMES ONLY (the board of clip 6), 40 a hand over the green light of the router."""


def build(g):
    ONE, HERO, MARCO, CLEAN, SAME = (g[k] for k in ("_ONE", "_HERO", "_MARCO", "_CLEAN", "_SAME"))
    DOTS = "are two full round flat dark dots, wide open, no eyelids, never half-closed. "
    MARCO += "His eyes " + DOTS
    DET = ("DETECTIVE_G2: the same white species, a woman, a bit taller than the hero, completely bare round head, ONE thin white lanyard with ONE flat white badge on her chest, nothing else, no "
           "clothes. Her eyes " + DOTS)
    END = " End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame."
    ONLY = "only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: "
    NOMUS = " No music, narration, other sound effects, subtitles or speech bubbles."
    COLOR = ("IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while "
             "speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting "
             "only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: ")
    ROOM = COLOR + ("walls #CBBFA6, floor #7A5C45, sofa #46566E, fridge #D9D3C4, entrance door #5A3B2A, whiteboard #EFE6CF, table #A9835A, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window, exactly as "
                    "in the frames, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows; it is daytime in every shot.")
    DAY = "Soft warm late-morning daylight #FFE2B8 from a window, bright and calm, medium contrast, soft 3D; it is day, no lamp is on, no colored light. All people pure white #FFFFFF."
    HOME = "the hero's small one-room apartment from the attached apartment picture (same warm beige walls #CBBFA6, same wooden floor #7A5C45, same gray-blue sofa #46566E), now by day"
    SUN = ("Sunrise: the first low warm sunlight #FFB07A of the morning, cool blue shadows #2A3B6B, medium contrast, soft 3D. All people pure white #FFFFFF.")
    MIX = ("NEVER MIX THE TWO: HERO_V1 is always the smaller one with a completely bare round head, no tuft in any shot; the one short white hair tuft belongs only to MARCO_G1, who "
           "is a bit taller")
    BADGE = ("NEVER MIX THE TWO: HERO_V1 is always the smaller one with nothing on his chest; the ONE white lanyard with the flat white badge belongs only to DETECTIVE_G2, who is a bit taller")
    LINES = "JASON RULES / 1 PARTNER / 2 WHEELS / 3 EASY CASH / 4 LOSE THE STARS / 5 SUNSET / NO VIOLENCE / FUN CRIMES ONLY."
    day = {
        36: {
            "COLOR & LIGHTING CONTINUITY LOCK: ": COLOR + "steps #B7B9BE, rail #6E7781, palms #2E8B57, sky #2A3B6B to #FF9ECD to #FFB07A, sun #FFC83D. Lighting: sunrise: the first low warm sunlight "
                "#FFB07A reaches the faces, cool blue shadows #2A3B6B, medium contrast, soft long shadows.",
            "STORY SO FAR: ": "EMOTIONAL MOMENT 1, part two, straight after Marco's confession about his job and his rent. He says what the weekend was for him, and the hero says what he really wanted. "
                "FEELING OF THE CLIP: warmth; two lonely people find out that they wanted the same thing. No jokes in the acting. Almost nothing moves: two faces, then the sun.",
            "SETTING & PROPS: ": "The wide concrete steps #B7B9BE in front of the plain police station, metal handrails #6E7781, palms #2E8B57 along the empty street, no signs, no flags, no readable text; the "
                "sky from blue #2A3B6B to pink #FF9ECD and orange #FFB07A; in the last picture a small gold sun disc #FFC83D low between the palms. Nobody holds anything. No other people, no cars.",
            "SPATIAL STAGING AT 0.0s: ": "A close two-shot from the end of the step, one still camera at the height of their heads: MARCO_G1 is large and near at ON SCREEN right, HERO_V1 is smaller beside "
                f"him at ON SCREEN left; both sit on the same step and both faces are seen in three-quarter front view. {MIX}.",
            "0.0–5.0s — A STUPID YES: ": "Static, the view of the first frame: MARCO_G1 looks far ahead and speaks, his shoulders sink a little; HERO_V1 listens and looks up at him, his mouth stays "
                "closed. The first warm light slowly reaches both faces. Visible: MARCO_G1, HERO_V1. DIALOGUE: at 0.8–4.6s MARCO (voice MARCO_G1), quiet, honest: “For once I wanted to say yes to "
                "something stupid that wasn't a subscription.”.",
            "5.0–8.5s — SOMEONE TO RIDE WITH: ": "The same static camera, no cut: MARCO_G1's mouth is closed; HERO_V1 answers softly; MARCO_G1 slowly turns his head to him. One full second of silence "
                "follows. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 5.6–8.4s HERO (voice HERO_V1), soft, sincere: “I just wanted someone to ride with.”.",
            "8.5–10.0s — THE SUNRISE: ": "Hard cut to the view of the second frame, one still camera behind them: the two small figures side by side, seen from behind, MARCO_G1's hand resting on "
                "HERO_V1's shoulder. The sun rises a little, HERO_V1 leans his round head a tiny bit toward his friend. Visible: HERO_V1, MARCO_G1 (both from behind). No dialogue in this shot; "
                "all mouths stay closed.",
            "AUDIO: ": ONLY + "a few birds at dawn, a soft wind, far away one bus." + NOMUS,
            "FINAL FRAME: ": "From behind: MARCO_G1 with his one tuft at ON SCREEN left, HERO_V1 with his bare round head at ON SCREEN right, the friend's hand on his shoulder, the sun low between the "
                "palms." + END,
            "NEXT CLIP OPENING: ": "Clip 37 opens on its own NEW starting frame, not this final frame: by day, a round shape under a gray blanket on the sofa, one white hand hanging out, a phone vibrating on "
                "the coffee table.",
            "START": ONE + "a close two-shot on the same concrete station steps as in the attached steps picture, a few minutes later, from a new angle: the camera stands at the end of the step, at "
                "the height of their heads, and looks along the step. The tall friend is large and near at screen-right, the small hero sits right beside him, smaller, at screen-left. Both are cut "
                "at the chest, no hands in the picture. Both faces in three-quarter front view with two dot eyes and one flat closed mouth fully visible: the friend looks far ahead past the camera, the hero "
                "looks up at the friend. The first warm sunlight touches the front of both faces. Behind them, softly out of focus: concrete steps, a metal handrail, a concrete wall in cool blue "
                "shade. " + HERO + MARCO + SUN + CLEAN + SAME,
            "SECOND": ONE + "a wide shot from the top of the same concrete station steps as in the attached steps picture, straight from behind: two small white figures sit close together on one step in "
                "the center of the picture and look at the sunrise. At screen-left the friend, a bit taller, seen from behind, ONE short white tuft on top of his plain round head, his arm "
                "nearer to the hero is raised and his hand lies on the hero's shoulder as one smooth rounded white shape with no separate fingers. At screen-right the small hero, seen from "
                "behind, his head completely bare, round and plain. The lower back of both is completely plain, round and smooth like an egg, no crease. In front of them the steps go down to "
                "an empty street with palms #2E8B57; a small gold sun disc #FFC83D stands low between two palms, left of the center, in a pink #FF9ECD and orange #FFB07A sky. Long soft shadows"
                " on the steps, metal handrails at both sides. No faces are visible. No other people, no cars, no signs, no flags. " + HERO + MARCO + SUN + CLEAN + SAME,
        },
        37: {
            "COLOR & LIGHTING CONTINUITY LOCK: ": ROOM,
            "STORY SO FAR: ": "Sunday, late morning. The tender moment is over and real life calls, eighty-seven times. The rental company sends a bill of 4,317 with a line called emotional cleaning. "
                "FEELING OF THE CLIP: dread; he already knows that nothing good is on that phone and he would like to stay under the blanket.",
            "SETTING & PROPS: ": f"The hero's one-room apartment by day: the cream fridge #D9D3C4 with a microwave on top at the left, on it ONE whiteboard handwritten in blue, exactly these lines: {LINES} The "
                "gray-blue sofa #46566E, ONE gray blanket #8A8F98, a low wooden coffee table #A9835A with only his black phone #1E1E24 on it, beige walls #CBBFA6, an orange calendar, the "
                "window with white blinds at the right. In the second picture the phone is held sideways and ONE white card fills its whole screen with exactly three lines: 87 MISSED CALLS, "
                "EMOTIONAL CLEANING and 4,317; no other readable text on the phone. No other people.",
            "SPATIAL STAGING AT 0.0s: ": "Straight from the front, one still camera: the cream fridge with the whiteboard at the left edge, the sofa in the middle, the window at the right. HERO_V1 lies on the sofa "
                "under the gray blanket, a round lump; at ON SCREEN left only the smooth bare back of his round head and one arm hanging down in front of the sofa; the phone lies on the coffee"
                " table in the foreground, right of the center. His face is not visible.",
            "0.0–3.0s — THE BUZZ: ": "Static, the view of the first frame: the phone vibrates on the wood and moves a little; the hanging hand feels for it on the table, finds it at 2.0s and slowly "
                "pulls it toward the blanket. Visible: HERO_V1 (under the blanket). No dialogue in this shot; all mouths stay closed.",
            "3.0–6.5s — EIGHTY-SEVEN: ": "Hard cut to the view of the second frame, one still camera: only the phone, held sideways in his white hand, the white card fills the screen and stays still and sharp. His "
                "face is not in the picture, only his voice is heard. Visible: HERO_V1 (hand). DIALOGUE: at 3.2–5.0s HERO (voice HERO_V1), hoarse, disbelieving: “Eighty-seven missed calls.”.",
            "6.5–10.0s — EMOTIONAL CLEANING: ": "Hard cut to the view of the third frame, one still camera: HERO_V1 sits at the left end of the sofa, the blanket over his legs, and looks down at the phone, which he holds "
                "sideways in the hand at ON SCREEN left and which is seen from the back. One second of silence, he reads the line aloud. The phone vibrates again in his hand at 8.7s; he does "
                "not look at it and with his other hand slowly pulls the blanket up to his mouth. Visible: HERO_V1. DIALOGUE: at 7.6–9.0s HERO (voice HERO_V1), flat: “Emotional cleaning?”.",
            "AUDIO: ": ONLY + "a phone vibrating on wood at 0.0–2.0s, the blanket rustling, quiet daytime street sounds through the window, the phone vibrating again at 8.7s." + NOMUS,
            "FINAL FRAME: ": "HERO_V1 at the left end of the sofa from the front, the gray blanket pulled up to his mouth, his two dot eyes looking straight ahead, the phone still vibrating in his hand; "
                "the fridge with the whiteboard at the left, the window at the right." + END,
            "NEXT CLIP OPENING: ": "Clip 38 opens on its own NEW starting frame, not this final frame: over the hero's shoulder at the round table: a laptop with the paused chase video and 6.0M.",
            "START": ONE + f"a medium shot inside {HOME}, the camera at the same place as in the attached apartment picture. At the left edge the cream fridge #D9D3C4 with the microwave on top and the "
                "whiteboard with its handwriting unchanged, at the right the window with white blinds, on the wall the orange calendar. The gray-blue sofa stands in the middle, seen straight "
                "from the front. Somebody small lies on it under ONE soft gray blanket #8A8F98: a round lump; at screen-left only the smooth, bare, plain white back of a big round head sticks "
                "out of the blanket, turned away from the camera, no face visible; one white arm hangs down over the front of the sofa. In the foreground, right of the center, a low wooden "
                "coffee table #A9835A with one black phone #1E1E24, screen up, nothing else. " + HERO + DAY + CLEAN + SAME,
            "SECOND": ONE + "a close-up of one black phone #1E1E24 held SIDEWAYS, in landscape position, by one simple rounded white hand at screen-left, seen from the owner's view; the phone fills most "
                "of the picture. ONE white card fills the whole phone screen, on it exactly three centered lines of very big bold sans-serif text: “87 MISSED CALLS” in red #D8342B, under it "
                "“EMOTIONAL CLEANING” in dark gray #333333, under it “4,317” in black, the biggest line. No other text, no icons, no status bar. Behind the phone, out of focus: the gray "
                "blanket #8A8F98 and the gray-blue sofa #46566E by day. No head and no face in the picture. The hand is pure white #FFFFFF, one smooth rounded shape with one small round thumb,"
                " no separate fingers, no nails, never skin. " + DAY + CLEAN + SAME,
            "THIRD": ONE + f"a medium shot inside {HOME}, the camera at the same place as in the attached apartment picture: the small hero sits upright at the left end of the gray-blue sofa, in the "
                "center of the picture, seen straight from the front, both dot eyes and the flat closed mouth fully visible. ONE gray blanket #8A8F98 lies over his legs, his shoulders and his "
                "head are free and bare. In the simple rounded hand at screen-left he holds a black phone SIDEWAYS, low, at the height of his belly, only the plain back of the phone is seen; "
                "his other hand lies on the edge of the blanket. At the left edge the cream fridge #D9D3C4 with the microwave and the whiteboard with its handwriting unchanged, at the right "
                "the window with white blinds. " + HERO + DAY + CLEAN + SAME,
        },
        38: {
            "COLOR & LIGHTING CONTINUITY LOCK: ": ROOM,
            "STORY SO FAR: ": "The chase went viral overnight: 6.0 million views. For one moment the hero is proud. Then he reads a comment about rent, and the audience knows that the bail was Marco's rent. "
                "FEELING OF THE CLIP: a small pride that turns into shame within one sentence.",
            "SETTING & PROPS: ": "The hero's apartment by day: the small round wooden table #A9835A, one wooden chair, ONE silver laptop #B8BCC4, nothing else on the table; behind it beige walls #CBBFA6, an "
                "orange calendar, the window with white blinds at the right, the cream fridge #D9D3C4 with a microwave at the left, on it the same whiteboard with blue handwriting, exactly "
                f"these lines: {LINES} His head covers a part of the board. The laptop screen is seen only in the first picture: the paused video of a turquoise convertible at night, a big "
                "white counter 6.0M (the only readable text on the screen) and a narrow white column of small gray comment lines that cannot be read. No other people.",
            "SPATIAL STAGING AT 0.0s: ": "Over the shoulder, one still camera behind HERO_V1: he sits on the chair at ON SCREEN left, only his smooth bare round head and shoulder from behind; the open laptop stands on"
                " the table right of the center, its screen turned to the camera. Behind his head at the left the fridge with only one corner of the whiteboard. His face is not visible.",
            "0.0–3.5s — SIX MILLION: ": "Static, the view of the first frame: the picture on the laptop stands still; HERO_V1 sits up a little straighter at 1.5s. Visible: HERO_V1 (from behind). No "
                "dialogue in this shot; all mouths stay closed.",
            "3.5–7.0s — THE COMMENTS: ": "Hard cut to the view of the second frame, one still camera: HERO_V1 behind the table, left of the center, his face in three-quarter front view, one hand on the keyboard, the "
                "other one on the top edge of the lid; the open laptop at ON SCREEN right is seen from the back, its lid is one plain empty surface without any logo, symbol or mark. He reads the first comment aloud and lifts his head, proud. "
                "Visible: HERO_V1. DIALOGUE: at 3.8–6.4s HERO (voice HERO_V1), reading aloud, a little proud: “'A studio should hire him.'”.",
            "7.0–10.0s — PAY YOUR RENT: ": "The same static camera, no cut: he reads the next comment, slower; his head sinks. One second of silence, then the hand on the lid slowly closes the laptop until it clicks at "
                "9.3s. At 9.6s three knocks on the door; he does not move. Visible: HERO_V1. DIALOGUE: at 7.2–9.2s HERO (voice HERO_V1), quieter, dry: “'Pay your rent, bro.'”.",
            "AUDIO: ": ONLY + "a soft trackpad tap at 1.0s, the hum of the fridge, the laptop clicking shut at 9.3s, three knocks on a wooden door at 9.6s." + NOMUS,
            "FINAL FRAME: ": "HERO_V1 behind the table, left of the center, in three-quarter front view, his hand on the lid of the closed laptop, his head lowered, mouth closed; the fridge with the "
                "whiteboard behind him at the left." + END,
            "NEXT CLIP OPENING: ": "Clip 39 opens on its own NEW starting frame, not this final frame: the open dark brown apartment door, the hero at ON SCREEN left with his hand on the handle, the detective in"
                " the doorway in the middle, the fridge with the whiteboard at the right edge.",
            "START": ONE + f"an over-the-shoulder shot inside {HOME}: the camera stands behind the small hero, who sits on a wooden chair at the small round wooden table #A9835A. At screen-left, near and "
                "large, only the smooth, bare, plain white back of his round head and one shoulder, no face visible. Right of the center on the table ONE open silver laptop #B8BCC4, large, its"
                " bright screen turned fully to the camera: the paused video of a turquoise convertible on a wet night street in the white light of a helicopter, above it a very big bold white"
                " counter that reads exactly “6.0M”; at the right side of the screen a narrow white column with small round gray dots and short gray lines like comments, too small to read. "
                "Nothing else on the table. Behind the head at the left the cream fridge #D9D3C4 with only the upper left corner of the whiteboard, the letters “JA” in blue. On the wall the "
                "orange calendar, at the right the window with white blinds and daylight. " + HERO + DAY + CLEAN + SAME,
            "SECOND": ONE + "a medium close shot at the same round table as in the attached laptop picture, from the opposite side: the small hero sits behind the table, left of the center, his face in "
                "three-quarter front view, both dot eyes and the flat closed mouth fully visible, looking down at the screen. On the table at screen-right ONE open silver laptop #B8BCC4, seen "
                "from the back; its lid is plain, no logo. One simple rounded hand lies on the keyboard, the other one on the top edge of the lid. A soft cool light from the screen on his "
                "chin. Behind him, a little out of focus, the cream fridge #D9D3C4 with the whiteboard at the left, its handwriting unchanged, the beige wall and the window with white blinds "
                "at the right. " + HERO + DAY + CLEAN + SAME,
        },
        39: {
            "COLOR & LIGHTING CONTINUITY LOCK: ": ROOM,
            "STORY SO FAR: ": "The three knocks were the detective from the beach bar. He tries a pickup line out of habit, she stops it with one word. Then she sees his own list on the fridge. FEELING OF THE "
                "CLIP: embarrassment; everything he was proud of on Friday is evidence on Sunday.",
            "SETTING & PROPS: ": "The hero's apartment by day: the open dark brown wooden entrance door #5A3B2A at the left, a pale empty hallway behind the doorway; to the right of the doorway the cream "
                f"fridge #D9D3C4 with ONE whiteboard from clip 6, handwritten in blue, exactly these lines: {LINES} DETECTIVE_G2 carries ONE closed gray folder #9AA3AD under her left arm; in "
                "the second picture she also holds ONE black phone #1E1E24 in her right hand. HERO_V1's hands are empty. No other people.",
            "SPATIAL STAGING AT 0.0s: ": "From inside the room, one still camera opposite the entrance: HERO_V1 stands inside at ON SCREEN left with one hand on the handle of the open door, DETECTIVE_G2 stands in the "
                f"doorway, right of the center; the fridge with the whiteboard is at the right edge; both faces in three-quarter front view. {BADGE}.",
            "0.0–3.5s — KNOCK KNOCK: ": "Static, the view of the first frame: the door is already open and does not move. DETECTIVE_G2 looks down at him and speaks, HERO_V1 looks up at her with closed mouth. "
                "Visible: HERO_V1, DETECTIVE_G2. DIALOGUE: at 1.8–3.6s DETECTIVE (voice DETECTIVE_G2), level: “Good morning. We should talk.”.",
            "3.5–7.0s — DON'T: ": "The same static camera, no cut: HERO_V1 straightens and starts his line; she cuts him off with one word without moving. His mouth stays open for a moment, then "
                "closes, and he looks down. Only the one who speaks moves the mouth. Visible: HERO_V1, DETECTIVE_G2. DIALOGUE: at 4.8–5.6s HERO (voice HERO_V1), reflex, hopeful: “Are you a—”; at "
                "5.7–6.2s DETECTIVE (voice DETECTIVE_G2), cutting: “Don't.”.",
            "7.0–10.0s — EVIDENCE: ": "Hard cut to the view of the second frame, one still camera: the fridge with the whiteboard in the middle, HERO_V1 at ON SCREEN left, DETECTIVE_G2 at ON SCREEN right. She "
                "stands still with her phone raised toward the board. HERO_V1 very slowly lays his hand over the last line of the board; she waits, says her line, and the phone clicks at 9.1s."
                " The writing on the board never changes. Visible: DETECTIVE_G2, HERO_V1. DIALOGUE: at 8.0–9.2s DETECTIVE (voice DETECTIVE_G2), flat: “This is evidence.”.",
            "AUDIO: ": ONLY + "the door handle at 0.2s, quiet hallway air, the hum of the fridge from 6.0s, one phone camera click at 9.1s." + NOMUS,
            "FINAL FRAME: ": "The whiteboard in the middle, HERO_V1 at ON SCREEN left with his hand over its last line and his head lowered, DETECTIVE_G2 at ON SCREEN right with the raised phone; both mouths "
                "closed." + END,
            "NEXT CLIP OPENING: ": "Clip 40 opens on its own NEW starting frame, not this final frame: from high above the round table: printed evidence pictures, the hero seated at ON SCREEN left, the "
                "detective standing at ON SCREEN right.",
            "START": ONE + f"a medium two-shot at the entrance of {HOME}, from a NEW angle: the camera looks at another wall of the room, the wall with the entrance. LAYOUT FROM LEFT TO RIGHT: at the left"
                " the wide open dark brown wooden entrance door #5A3B2A, then the small hero, then the open doorway with the detective in it, then at the right edge of the picture, to the "
                "RIGHT of the doorway, the cream fridge #D9D3C4 with the whiteboard, its handwriting unchanged. No fridge at the left, no window, no kitchen cupboards, no sofa in this view. "
                "The small hero stands inside at screen-left, one simple rounded hand on the door handle, his face turned up to the visitor in three-quarter front view. In the doorway stands "
                "the woman detective, a bit taller, right of the center, looking down at him, her face in three-quarter front view, ONE closed gray folder #9AA3AD under her left arm, her right"
                " hand empty at her side. Both figures are cut at the knees, both faces with two dot eyes and one flat closed mouth fully visible, clear space between the two bodies. Behind "
                "her a pale empty hallway. " + HERO + DET + DAY + CLEAN + SAME,
            "SECOND": ONE + "a medium shot in front of the same cream fridge as in the attached entrance picture, by day: in the middle of the picture the door of the cream fridge #D9D3C4 with ONE large "
                "whiteboard with a thin gray frame, fully visible, handwritten in blue capital letters, big and easy to read, exactly eight lines and nothing else: “JASON RULES”, “1 PARTNER”, "
                "“2 WHEELS”, “3 EASY CASH”, “4 LOSE THE STARS”, “5 SUNSET”, “NO VIOLENCE” (underlined), “FUN CRIMES ONLY.”. The board hangs low, its last line is at the height of the hero's "
                "chest. At screen-left beside the board stands the small hero, his face in three-quarter front view, looking up at the visitor, one hand half raised toward the bottom of the "
                "board, not touching it. At screen-right beside the board stands the woman detective, a bit taller, her face in three-quarter front view, looking at the board, her right hand "
                "holds a black phone #1E1E24 up toward it, ONE closed gray folder #9AA3AD under her left arm. Nobody covers any writing. Both faces with two dot eyes and one flat closed mouth "
                "fully visible. Behind them the plain beige wall #CBBFA6, no door, no window. " + HERO + DET + DAY + CLEAN + SAME,
        },
        40: {
            "COLOR & LIGHTING CONTINUITY LOCK: ": ROOM + " Photos on the table: turquoise car #18B7B0, pink route #FF4FA3.",
            "STORY SO FAR: ": "The file. The detective puts his whole weekend on the kitchen table, picture by picture. In the game the police forget after twenty seconds; in life they have everything, even the "
                "name of his Wi-Fi. FEELING OF THE CLIP: being caught; he sits small in front of her and has nothing left to hide. She does not joke and does not threaten.",
            "SETTING & PROPS: ": "The hero's apartment by day: the small round wooden table #A9835A and exactly FOUR printed photographs with white borders in the whole clip: a small white figure with a navy "
                "cap on its head, a paper receipt with gray lines, a turquoise convertible at night, a map with ONE pink route #FF4FA3; no readable text on them. In the first picture three of "
                "them lie on the table and DETECTIVE_G2 holds the map; in the second picture all four lie on the table and both her hands are empty. Next to HERO_V1 on the table ONE small dark"
                " router #2B2B33 with one short black antenna and one green light #37C871. Behind them kitchen cupboards, an orange calendar, the window with white blinds and the gray-blue "
                "sofa #46566E. No folder, no phone, no whiteboard, no other people.",
            "SPATIAL STAGING AT 0.0s: ": "From high above the table, one still camera: HERO_V1 sits at ON SCREEN left, his face in three-quarter view from above, the router on the table next to him; DETECTIVE_G2 "
                f"stands at ON SCREEN right, leaning over the table with the map in her hand; three pictures lie between them. {BADGE}.",
            "0.0–3.5s — THE EVIDENCE: ": "Static, the view of the first frame: DETECTIVE_G2 lays the map down in the free place next to the other three pictures, calm and exact, and takes her hand away. HERO_V1 does "
                "not move. Visible: DETECTIVE_G2, HERO_V1. No dialogue in this shot; all mouths stay closed.",
            "3.5–7.0s — THE DIFFERENCE: ": "Hard cut to the view of the second frame, one still camera at the height of his eyes: both behind the table, HERO_V1 seated at ON SCREEN left, DETECTIVE_G2 standing at ON "
                "SCREEN right and looking down at him. She speaks without expression, with a short pause after the first sentence. HERO_V1 listens with closed mouth and looks at the pictures. "
                "Only she moves her mouth. Visible: DETECTIVE_G2, HERO_V1. DIALOGUE: at 3.6–9.4s DETECTIVE (voice DETECTIVE_G2), flat, precise: “In the game, twenty seconds. In real life, we "
                "have your face, your plate and your Wi-Fi name.”.",
            "7.0–10.0s — WI-FI NAME: ": "The same static camera, no cut, silence: HERO_V1 looks at the router next to him and very slowly lays his hand over its green light. DETECTIVE_G2 only watches. Visible: "
                "HERO_V1, DETECTIVE_G2. No dialogue in this shot; all mouths stay closed.",
            "AUDIO: ": ONLY + "paper sliding on wood at 0.5–1.5s, the hum of the fridge, a small plastic tap at 9.4s." + NOMUS,
            "FINAL FRAME: ": "HERO_V1 at ON SCREEN left with his hand on the router and his head lowered, DETECTIVE_G2 at ON SCREEN right looking down at him; both mouths closed." + END,
            "START": ONE + f"a high-angle shot from above onto the small round wooden table #A9835A inside {HOME}. The camera looks down steeply. On the table exactly THREE printed photographs with white "
                "borders lie flat, side by side: a small white round-headed figure with a navy cap on its head, a paper receipt with gray lines, a turquoise convertible at night; a free place "
                "in the middle. Beside the hero on the table ONE small dark router #2B2B33 with one short black antenna and one green light. At screen-left the small hero sits at the table, "
                "his face in three-quarter view from above, both dot eyes and the flat closed mouth visible, looking down at the pictures, his hands in his lap. At screen-right the woman "
                "detective stands and leans a little over the table, her face in three-quarter view from above, both dot eyes and the flat closed mouth visible, in one simple rounded hand a "
                "fourth picture: a map with ONE pink route #FF4FA3. No readable text on any paper. " + HERO + DET + DAY + CLEAN + SAME,
            "SECOND": ONE + f"a medium two-shot at EYE LEVEL inside {HOME}. The camera stands low in front of the small round wooden table #A9835A, at the height of the hero's eyes, and looks straight "
                "ahead: the table top is a thin flat oval along the bottom of the picture, no floor is visible. Behind the table at screen-left sits the small hero, his face in three-quarter "
                "front view, his head a little lowered, one simple rounded hand resting on the table. Beside the table at screen-right stands the woman detective, taller, seen from the waist "
                "up, her face in three-quarter front view, looking down at him, both arms hanging at her sides, both hands empty. Both faces with two dot eyes and one flat closed mouth fully "
                "visible, clear space between the two heads. On the table lie FOUR printed photographs with white borders, from left to right: the small white round-headed figure with the navy"
                " cap, the paper receipt, the turquoise convertible at night, the map with the pink route; no human people on them. Next to the hero's hand at screen-left ONE small dark router"
                " #2B2B33 with one short black antenna and ONE bright green light #37C871 on its front side. Behind them, a little out of focus, the kitchen cupboards at the left, the beige "
                "wall #CBBFA6 with the orange calendar, the window with white blinds and the gray-blue sofa at the right; no fridge, no whiteboard. No readable text. " + HERO + DET + DAY + CLEAN + SAME,
        },
    }
    cuts = {36: "7.5", 37: "3.0", 38: "3.5", 39: "6.0", 40: "2.6"}
    third = {37: "5.6"}
    must = {36: "the light of the two frames: sunrise, first warm sunlight #FFB07A on the faces, cool blue shadows; the sun disc is seen only in the second frame",
            37: "soft warm daylight in the same beige room in every shot; the text on the phone never changes",
            38: "soft warm daylight in the same beige room in every shot; the text 6.0M never changes",
            39: "soft warm daylight in the same beige room in every shot; the handwriting on the whiteboard never changes",
            40: "soft warm daylight in the same beige room in every shot; the printed pictures never change"}
    presence = {39: ("PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: DETECTIVE_G2.", "PRESENCE: in the starting frame: HERO_V1, DETECTIVE_G2.")}
    return day, cuts, third, must, presence
