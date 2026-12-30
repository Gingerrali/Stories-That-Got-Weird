"""Clips 28-32, written against the finished clips 23-26 and the general rules of 28.12.2026. Used by make_production.py.
29.12.2026 (v5): 31 and 32 match the finished clip 30 (hands cuffed behind the back, white doors of the police car, hands without fingers)."""


def build(g):
    ONE, HERO, MARCO, PATROL, LOOK, CLEAN, SAME, STRIP = (g[k] for k in ("_ONE", "_HERO", "_MARCO", "_PATROL", "_LOOK", "_CLEAN", "_SAME", "STRIP"))
    END = " End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame."
    CRUISERS = ("the SAME police cars as in clip 25: dark navy #1B2A49 four-door sedans with white doors, a black push bar at the front and a red-and-blue "
                "light bar on the roof, windows dark")
    HATCH = ("Marco's car, the SAME as in clip 26: a tall rounded silver-gray five-door hatchback with big teardrop headlights and one empty round badge, all "
             "doors shut")
    TERRACE = ("a hotel pool terrace on the beachfront at night: ONE long glowing turquoise pool #2EC4E0, pink loungers #F78FB3, palms in planters #2FBF71, warm "
               "string lights #FFD27A high above, and at the ON SCREEN right end ONE small bar with a plain dark wooden counter and magenta #E6338A stools; the "
               "neon strip far behind")
    BLOCK = (f"the neon beachfront street at night, wet asphalt #23252E, cream-pink hotels with cyan and magenta neon, royal palms. Exactly two police cars, {CRUISERS}, "
             "stand on the road in front of the entrance of the cream hotel PALM GRAND as a roadblock, with a gap between them; five orange cones #FF7A1A")
    STEEL = ("HERO_V1's two wrists are held by ONE pair of thin steel handcuffs #A7ADB3 with a short chain; they are the only thing on his arms")
    BEHIND = ("HERO_V1's two hands stay cuffed BEHIND his back in the whole clip, exactly as at the end of clip 30: seen from the front both arms go behind his back, so no hand "
              "and no handcuff is visible")
    CAR_31 = ("the SAME police car as in clips 25-30: dark navy #1B2A49 hood, trunk and rear fender, plain WHITE #FFFFFF front and rear doors, white window frames and a white "
              "roof, no letters and no badge")
    ONE_THUMB = ("Each hand is ONE soft rounded shape with only one small round thumb, exactly like the hands in clip 30: no separate fingers")
    NIGHT = "Night, red #FF2A2A and blue #2A6BFF police light on the white bodies, high contrast. All people pure white #FFFFFF, soft 3D."
    day = {
        28: {
            "STORY SO FAR: ": "On foot. The hero has left the car in the alley and runs along the hotel pool on his short legs; the patrol officer jogs behind him, never hurrying, never "
                "losing ground. FEELING OF THE CLIP: he is out of breath and still believes the rules of the game will save him; the calm officer makes it hopeless and funny.",
            "SETTING & PROPS: ": f"{TERRACE}. A white helicopter spotlight #FFF3C4 crosses the terrace, the helicopter itself is out of frame. No other people. Nobody holds anything.",
            "SPATIAL STAGING AT 0.0s: ": "Tracking side view, everything moves toward ON SCREEN right: HERO_V1 runs along the near edge of the pool at screen-center, his face in three-quarter "
                "view toward the camera; the pool glows behind him; PATROL_G3 is not in the frame yet and enters from ON SCREEN left; the bar is ahead at ON SCREEN right.",
            "0.0–3.0s — THE TERRACE: ": "Tracking, the view of the first frame: HERO_V1 runs toward ON SCREEN right with short fast steps on dry tiles, breathing hard; at 1.5s PATROL_G3 enters from "
                "ON SCREEN left, jogging slowly and evenly, a clear gap between them. Visible: HERO_V1, PATROL_G3. No dialogue in this shot; all mouths stay closed.",
            "3.0–6.5s — FOUR STARS: ": "The same tracking camera, no cut: HERO_V1 looks back over his shoulder once, sees the officer still there at the same distance, and runs faster; PATROL_G3 does not "
                "change his pace. HERO_V1 runs around the far corner of the bar and out of sight. They never touch. Visible: HERO_V1, PATROL_G3. No dialogue in this shot; all mouths stay closed.",
            "6.5–10.0s — THE BAR: ": "Hard cut to the view of the second frame, camera behind the bar: HERO_V1 crouches behind the counter, his back to it, facing the camera, and speaks to himself with "
                "relief. At 9.0s PATROL_G3 walks calmly up to the other side of the counter behind him, stops and looks down at him, mouth closed. HERO_V1 slowly tilts his head up and freezes. "
                "Visible: HERO_V1, then PATROL_G3. DIALOGUE: at 7.0–9.0s HERO (voice HERO_V1), breathless: “They lose you around corners...”.",
            "FINAL FRAME: ": "HERO_V1 frozen behind the counter with his mouth closed, PATROL_G3 standing calmly on the other side of it, looking down at him." + END,
            "START": ONE + f"a tracking side view of {TERRACE}. The small hero runs toward screen-right along the near edge of the pool, at screen-center, one foot off the ground, his face in three-quarter "
                "front view, both dot eyes and the closed mouth visible. A white spotlight circle lies on the tiles behind him. He is alone. " + HERO + LOOK + CLEAN + SAME,
            "SECOND": ONE + "a night shot from behind a small terrace bar, camera low at the bartender's side: the small hero crouches at screen-center on the floor behind the plain dark wooden counter, his back "
                "against it, facing the camera, face seen from the front, both dot eyes and the flat closed mouth visible, both hands on his knees. The space above the counter behind him is EMPTY: only the "
                "glowing turquoise pool, pink loungers and warm string lights, softly blurred. " + HERO + LOOK + CLEAN + SAME,
        },
        29: {
            "STORY SO FAR: ": "The end of the road. The hero runs out of the hotel, through the gap in a roadblock, and a white spotlight stops him. Marco's car arrives beside him with its window open, and the officer has caught up. The hero "
                "could still jump in. He looks at the window, then raises both hands. FEELING OF THE CLIP: the game is over and he is the one who ends it; the last four seconds are almost still.",
            "SETTING & PROPS: ": f"{BLOCK}. {HATCH}; it stops at ON SCREEN left behind the cones, in front of the left police car, its nose toward ON SCREEN right, so its open front-passenger window (car's RIGHT side, glass stuck low in the door) "
                "faces HERO_V1 and the camera; every other window is closed. A white helicopter spotlight #FFF3C4 comes from above, the helicopter is out of frame. No other people.",
            "SPATIAL STAGING AT 0.0s: ": "Wide shot from the near sidewalk across the street: the two police cars stand at ON SCREEN left and right with a gap between them, the lit hotel entrance behind; HERO_V1 runs toward the camera at screen-center "
                "behind the gap. PATROL_G3 and Marco's car are not in the frame yet. When they arrive: Marco's car at ON SCREEN left, PATROL_G3 at ON SCREEN right behind HERO_V1.",
            "0.0–3.0s — THE ROADBLOCK: ": "Static wide, the view of the first frame: HERO_V1 runs toward the camera through the gap between the two police cars; on the near side of them the white spotlight drops on him and he stops hard at screen-center. Visible: HERO_V1. "
                "No dialogue in this shot; all mouths stay closed.",
            "3.0–6.0s — STOP: ": "The same static camera, no cut: PATROL_G3 walks through the same gap and stops three steps behind HERO_V1 at ON SCREEN right, raises his right hand flat and speaks; at 4.3s Marco's car rolls in from the left edge and stops at ON SCREEN "
                "left, MARCO_G1 at the wheel leans toward the open passenger window and calls. HERO_V1 stands between them and does not move. Visible: HERO_V1, PATROL_G3, MARCO_G1. "
                "DIALOGUE: at 3.4–5.4s PATROL (voice PATROL_G3), firm, formal: “Stop. Hands where I can see them.”; at 5.6–6.4s MARCO (voice MARCO_G1), urgent: “Get in!”.",
            "6.0–10.0s — I THINK I'M DONE: ": "Hard cut to the view of the second frame, one still camera until the end: HERO_V1 looks to ON SCREEN left, where the open car window is out of frame, for one long second, everything is quiet, only "
                "the red and blue light moves over him. His shoulders sink, he looks straight ahead and speaks. While he speaks he slowly raises both bare hands above his head and keeps them there. Visible: HERO_V1. "
                "DIALOGUE: at 7.8–9.4s HERO (voice HERO_V1), quiet, defeated, honest: “I think I'm done.”.",
            "FINAL FRAME: ": "HERO_V1 alone in the red and blue light, both hands raised above his head, mouth closed." + END,
            "AUDIO: ": "only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: running steps that stop, tires screeching at 4.2s, sirens and rotor thump; at 6.0s "
                "the sirens stop and only a soft rotor and his breathing stay. No music, narration, other sound effects, subtitles or speech bubbles.",
            "START": ONE + f"a wide night shot from the near sidewalk across the street, {BLOCK}. The two police cars stand at the left and the right, whole cars visible, with a gap between them. Behind the gap the small hero runs from the hotel entrance toward the camera at "
                "screen-center, whole body visible, face from the front, both dot eyes visible. No other cars. " + HERO + NIGHT + CLEAN + SAME,
            "SECOND": ONE + "a medium close night shot of the small hero standing in the middle of a wet neon street, seen from the front, head and body down to the waist, both arms hanging at his sides, "
                "his head turned very slightly toward screen-left, both dot eyes and the flat closed mouth visible, red light on one side of his white head and blue light on the other, a soft white spotlight from "
                "above. Behind him only the softly blurred hotel entrance and the empty wet street. " + HERO + NIGHT + CLEAN + SAME,
        },
        30: {
            "STORY SO FAR: ": "BUSTED. The officer handcuffs the hero gently and reads him his rights. The hero still hopes that this is where the game lets you go. Marco gets out by himself and takes his part of the "
                "blame. FEELING OF THE CLIP: small and ashamed; nobody is angry with him, and that is worse.",
            "SETTING & PROPS: ": f"{BLOCK}, now BEHIND the characters. {STEEL}. {HATCH}; it stands at the far ON SCREEN left, only the glass of its front-passenger window (car's RIGHT side) is down. No helicopter in frame. No "
                "other people.",
            "SPATIAL STAGING AT 0.0s: ": "Close-up from behind at 0.0s: HERO_V1's plain smooth back at screen-center, his two hands behind his back; PATROL_G3's two bare hands come from ON SCREEN right; one steel cuff is already closed around his "
                "ON SCREEN right wrist, the other is open in PATROL_G3's hand; no faces in this shot. MARCO_G1 is not visible until the last shot.",
            "0.0–3.0s — THE CUFFS: ": "Close-up, the view of the first frame: PATROL_G3's hands bring the hero's two hands together behind his back and close the open cuff gently around the other wrist with one click. No force. "
                "Visible: HERO_V1 (back, hands), PATROL_G3 (hands). No dialogue in this shot; all mouths stay closed.",
            "3.0–7.5s — THE RIGHTS: ": "Hard cut to the view of the second frame: HERO_V1 at ON SCREEN left with his hands behind his back, PATROL_G3 beside him at ON SCREEN right. PATROL_G3 speaks calmly; HERO_V1 tilts his "
                "head up toward him and asks; PATROL_G3 looks down at him and answers with one word. Visible: HERO_V1, PATROL_G3. DIALOGUE: at 3.0–5.0s PATROL (voice PATROL_G3), calm, formal: “You have the right to "
                "remain silent.”; at 5.3–7.0s HERO (voice HERO_V1), small, hopeful: “Is this where the screen goes gray?”; at 7.1–7.5s PATROL (voice PATROL_G3), flat: “No.”.",
            "7.5–10.0s — THE DRIVER: ": "Hard cut to the view of the third frame: MARCO_G1 stands at ON SCREEN left with both hands raised, takes one step toward them and speaks; HERO_V1 lowers his head. Visible: MARCO_G1, "
                "HERO_V1, PATROL_G3. DIALOGUE: at 7.6–9.9s MARCO (voice MARCO_G1), tired, factual: “I'm the driver. I said please stop eleven times.”.",
            "FINAL FRAME: ": "MARCO_G1 at ON SCREEN left with both hands raised, HERO_V1 at screen-center with his hands behind his back and his head lowered, PATROL_G3 at ON SCREEN right; all mouths closed." + END,
            "START": ONE + "a night close-up from behind on the small hero's plain smooth white back: his two simple rounded bare hands are behind his back at screen-center; two bigger bare white hands of another person come "
                "from screen-right and hold ONE open pair of thin steel handcuffs with a short chain next to his wrists. No heads and no faces in frame. Behind them a blurred wet neon street with red and blue police light. "
                + HERO + NIGHT + CLEAN + SAME,
            "SECOND": ONE + "a medium night two-shot in front of a blurred police roadblock with red and blue light: the small hero at screen-left, seen from the front to the waist, both arms behind his back, his head "
                "tilted up a little; the taller patrol officer stands close beside him at screen-right, seen from the front, calm, looking at him, one bare hand on the hero's shoulder. Both faces "
                "with two dot eyes and one flat closed mouth fully visible. " + HERO + PATROL + NIGHT + CLEAN + SAME,
            "THIRD": ONE + "a wide night shot on a wet neon street: at screen-left the tall friend stands with both bare hands raised beside his head, at screen-center the small hero with both arms behind his back, at screen-right "
                f"the patrol officer beside the hero. All three seen from the front, whole bodies, clear space between them. Behind the friend at the far left stands {HATCH}. Behind the hero and the officer the two police "
                "cars of the roadblock with red and blue lights. Nobody else. " + HERO + MARCO + PATROL + NIGHT + CLEAN + SAME,
        },
        31: {
            "STORY SO FAR: ": "The ride. In the back seat of the police car red and blue light moves over the hero's face exactly like the light of the TV in clip 1. FEELING OF THE CLIP: the first quiet moment; he "
                "understands that nothing starts again from the beginning. Very little moves.",
            "SETTING & PROPS: ": f"Inside a police car at night: a black vinyl back seat #24272B, a clear divider #AFC4D1 with a dark steel frame #3A3F47 behind the front seats and a steel mesh behind the driver; the neon street slides past the windows. From outside it is {CAR_31}. "
                f"{BEHIND}. PATROL_G3 drives and has ONE small black radio microphone with a coiled cord. No other people.",
            "SPATIAL STAGING AT 0.0s: ": "Camera at the front-passenger seat looking back through the clear divider: HERO_V1 sits small in the middle of the back seat, slightly at ON SCREEN left of the center, face from the front, "
                "both arms going behind his back, no hands visible; the driver PATROL_G3 is in the foreground at ON SCREEN right, in three-quarter view, in dim light, looking past the camera at the road; the side window is at ON SCREEN left.",
            "0.0–3.5s — THE GLOW: ": "Static, the view of the first frame: red and blue light moves slowly over HERO_V1's white face; he moves his shoulders once, as if he "
                "forgot that his hands are cuffed behind him, then looks down and stays still. His hands never come to the front. Visible: HERO_V1, PATROL_G3. "
                "No dialogue in this shot; all mouths stay closed.",
            "3.5–7.0s — THE RADIO: ": "The same static camera, no cut: PATROL_G3 lifts the radio microphone to his mouth with his right hand and speaks without turning; HERO_V1 hears it, lifts his head and looks at the side window. "
                "HERO_V1's mouth stays closed. Visible: PATROL_G3, HERO_V1. DIALOGUE: at 4.0–5.4s PATROL (voice PATROL_G3), official, into the radio: “Suspect in custody.”.",
            "7.0–10.0s — NO RESPAWN: ": "Hard cut to the view of the second frame, from outside through the closed rear side window of the white rear door, one still camera: HERO_V1's face behind the glass, neon reflections slide over the glass. One second "
                "of silence, then he whispers and rests his head against the window. Exactly one face, no second reflected face. Visible: HERO_V1. DIALOGUE: at 7.4–8.8s HERO (voice HERO_V1), a whisper: “No respawn.”.",
            "FINAL FRAME: ": "HERO_V1's face behind the car window, mouth closed, his head resting against the glass, neon reflections and red-blue light over it." + END,
            "START": ONE + "a night shot inside a police car, camera at the front-passenger seat looking back through a clear divider with a dark steel frame: the small hero sits in the middle of the gray vinyl back seat, "
                "slightly left of the center, seen from the front, both arms going behind his back, no hands and no handcuffs visible, empty lap, head lowered a little, both dot eyes and the flat closed mouth visible, red "
                "light on one side of his face and blue on the other. In the foreground at screen-right, large and dark, the driver in profile facing toward the right edge, one white peaked police cap. A side window with "
                "blurred neon at screen-left. " + HERO + PATROL + NIGHT + CLEAN + SAME,
            "SECOND": ONE + "a night close-up from outside through the closed rear side window of a police car. The rear door around the window, the window frames and the roof are plain WHITE, "
                "only the rear fender at the edge of the picture is dark navy; no letters, no badge. Behind the glass the small hero's face, seen from the front, two dot eyes and one flat closed mouth, "
                "looking out; soft pink and cyan neon reflections on the glass, red and blue light on his white head. Exactly one face, no reflected second face. " + HERO + NIGHT + CLEAN + SAME,
        },
        32: {
            "STORY SO FAR: ": "Booking, Sunday around 2 a.m. Fingerprints, a police photo and a bag for his things. The handcuffs are off. FEELING OF THE CLIP: embarrassment; everything here looks like the start of a game "
                "level, and everything is real.",
            "SETTING & PROPS: ": "A police booking room: ONE counter #A9B0B8, a wall #D7DCE2 with plain black horizontal height lines and no numbers, side walls #9FB3C8. On the counter: a black ink pad #1B1B1B, a "
                "fingerprint card #F0E9D6 without readable text, a clear evidence bag #CFE0F0 with the hero's phone #1E1E24 and the navy #1F3A5F baseball cap, a folded gray blanket #8A8F98. One small placard #F0E9D6 "
                "reads exactly 0412 (the only readable text). HERO_V1's wrists are free, no handcuffs. No other people.",
            "SPATIAL STAGING AT 0.0s: ": "Shot 1 close-up on the counter from above, only hands; shot 2 front view of HERO_V1 against the height-line wall at screen-center, the placard in both hands at chest level; shot 3 "
                "medium two-shot: HERO_V1 at ON SCREEN left in front of the counter, PATROL_G3 at ON SCREEN right behind it.",
            "0.0–3.0s — THE INK: ": "Close-up, the view of the first frame: PATROL_G3's bigger hand from ON SCREEN right gently presses HERO_V1's smaller hand from ON SCREEN left onto the ink pad and then onto the card; one plain round black print stays on the card. "
                f"{ONE_THUMB}. "
                "Visible: PATROL_G3 (hand), HERO_V1 (hand). No dialogue in this shot; all mouths stay closed.",
            "3.0–6.5s — THE MUG SHOT: ": "Hard cut to the view of the second frame, one still camera: HERO_V1 stands against the wall with the placard, very stiff. He tries a small polite smile; at 5.0s the camera "
                "flash fires, and the smile is gone. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.",
            "6.5–10.0s — THE LOADOUT: ": "Hard cut to the view of the third frame: PATROL_G3 rests one hand on the closed evidence bag; HERO_V1 looks at it, then up at him, and asks. PATROL_G3 answers and slides the folded "
                "blanket across the counter; HERO_V1 pulls it close with both hands. Visible: PATROL_G3, HERO_V1. DIALOGUE: at 7.0–8.4s HERO (voice HERO_V1), hopeful: “Do I get a loadout?”; at 8.7–9.4s PATROL (voice "
                "PATROL_G3), flat: “A blanket.”.",
            "FINAL FRAME: ": "HERO_V1 at ON SCREEN left holding the folded gray blanket against his chest, PATROL_G3 behind the counter at ON SCREEN right, mouths closed." + END,
            "START": ONE + "a close-up from above on a gray police booking counter: a bigger bare white hand gently holds a smaller simple rounded bare white hand over a black ink pad; beside it lies one empty fingerprint card "
                f"without text. {ONE_THUMB}. " "Only the two hands and forearms, no heads, no bodies. Cold fluorescent light. All people pure white #FFFFFF, soft 3D." + CLEAN + SAME,
            "SECOND": ONE + "a police photo seen from the front: the small hero stands against a pale gray wall with plain black horizontal lines and no numbers, at screen-center, from the waist up, very stiff, both bare hands "
                "hold one small cream placard at chest level that reads exactly 0412, both dot eyes and the flat closed mouth visible. " + HERO + "Cold fluorescent light, soft 3D." + CLEAN + SAME,
            "THIRD": ONE + "a medium two-shot in a police booking room: the small hero stands at screen-left in front of a gray counter, the taller patrol officer stands at screen-right behind it, both faces in three-quarter "
                "front view with both dot eyes and the flat closed mouth visible. On the counter between them: one clear plastic bag with a dark phone and a navy baseball cap, and one folded gray blanket near the officer. "
                "Pale gray wall with plain black horizontal lines behind. " + HERO + PATROL + "Cold fluorescent light, soft 3D." + CLEAN + SAME,
        },
    }
    nxt = {
        27: "Clip 28 opens on its own NEW starting frame, not this final frame: a tracking side view on a glowing pool terrace at night: the hero running toward ON SCREEN right along the pool.",
        28: "Clip 29 opens on its own NEW starting frame, not this final frame: a wide night shot across the street: the hero running out of the hotel toward the camera, behind the gap between two police cars.",
        30: "Clip 31 opens on its own NEW starting frame, not this final frame: inside a police car, the cuffed hero in the back seat behind a clear divider, red-blue light on his face.",
    }
    for n, t in nxt.items():
        (day if n in day else g["DAY4"])[n]["NEXT CLIP OPENING: "] = t
    cuts = {28: "6.5", 29: "6.0", 30: "2.4", 31: "6.0", 32: "3.0"}
    third = {30: "7.0", 32: "6.0"}
    return day, cuts, third
