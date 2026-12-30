"""Clips 33-35 (29.12.2026), written after 31 and 32 and the rule "every clip has to be felt" (how-we-work/08-strong-start.md). Used by make_production.py.
One feeling and one small gesture per clip; the folded bail receipt links 34 and 35: he hides it, then it is his rent."""


def build(g):
    ONE, HERO, MARCO, CLEAN, SAME = (g[k] for k in ("_ONE", "_HERO", "_MARCO", "_CLEAN", "_SAME"))
    MARCO += "His eyes are two full round flat dark dots, wide open, no eyelids, never half-closed. "
    END = " End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame."
    MIX = ("NEVER MIX THE TWO: HERO_V1 is always the smaller one with a completely bare round head, no tuft in any shot; the one short white hair tuft belongs only to MARCO_G1, who "
           "is a bit taller")
    CELL = ("a small holding cell: plain concrete walls #8A8F98 and floor, ONE steel bench #5A5F66 along the back wall, a front wall of vertical steel bars #2B2E33 with wide gaps and ONE "
            "barred door in it, one small high barred window #1B2A4A in the left side wall, one fluorescent tube #CFE0F0 on the ceiling")
    BLANKET = "the gray blanket #8A8F98 from clip 32 lies folded flat on the bench right next to him"
    PAPER = "ONE small folded cream paper #F0E9D6 (the bail receipt, no readable text)"
    STEPS = ("the wide concrete steps #B7B9BE in front of a plain police station at dawn: a closed dark glass double door at the top behind them, metal handrails #6E7781, palms #2E8B57 along "
             "the street, no signs, no flags, no readable text; the sky goes from deep blue #2A3B6B to pink #FF9ECD and orange #FFB07A")
    COLD = "Cold fluorescent light #CFE0F0 from above, low exposure, high contrast, soft 3D. All people pure white #FFFFFF."
    DAWN = "Just before sunrise: cool blue shade #2A3B6B on everything, no direct sun, only a soft warm rim of light #FFB07A from screen-right, soft 3D. All people pure white #FFFFFF."
    day = {
        33: {
            "STORY SO FAR: ": "The cell, seven minutes past three at night. The game is over and nobody comes for him. FEELING OF THE CLIP: loneliness; he keeps a place free on the bench for somebody "
                "who does not come. Very little moves, the silence is long.",
            "SETTING & PROPS: ": f"{CELL}; ONE round wall clock #E4E4E4 with black hands that show seven minutes past three, high on the back wall at the upper center; {BLANKET}. HERO_V1's "
                "wrists are free, no handcuffs. No other people, no other objects.",
            "SPATIAL STAGING AT 0.0s: ": "Wide, the camera stands right at the barred front wall and looks between two bars, one still camera: only a few dark blurred bars at the left and the right edge of the picture, nothing "
                "crosses HERO_V1 or the clock. HERO_V1 sits small on the bench against the back wall, a little at ON SCREEN "
                "left of the center, seen from the front, his hands on his knees, his short legs do not reach the floor; the folded blanket and the free place are next to him at ON SCREEN right; "
                "the clock is above the free place.",
            "0.0–3.5s — ALONE: ": "Static, the view of the first frame: the tube flickers once; HERO_V1 sits very still, then slowly lifts his head to the clock. Visible: HERO_V1. No dialogue in "
                "this shot; all mouths stay closed.",
            "3.5–7.0s — THE WINDOW: ": "The same static camera, no cut: he looks up at the small dark window, waits, lowers his head and smooths the folded blanket next to him once with his hand, "
                "like a seat kept for somebody. The blanket stays where it is. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.",
            "7.0–10.0s — LUCIA: ": "Hard cut to the view of the second frame, one still camera: HERO_V1's face from the front in the cold light. One second of silence, then he says his line "
                "quietly; at 9.3s a door buzzer sounds far away and he lifts his head a little. Visible: HERO_V1. DIALOGUE: at 7.3–9.0s HERO (voice HERO_V1), soft, lonely: “Lucia would have "
                "come with a boat.”.",
            "AUDIO: ": "only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: the hum of the tube, the slow tick of the clock, a "
                "far-off steel door at 2.0s, a far-off door buzzer at 9.3s. No music, narration, other sound effects, subtitles or speech bubbles.",
            "FINAL FRAME: ": "HERO_V1's face from the front in the cold light, mouth closed, his head lifted a little toward the sound." + END,
            "NEXT CLIP OPENING: ": "Clip 34 opens on its own NEW starting frame, not this final frame: from inside the cell: the hero on the bench at ON SCREEN left, Marco standing behind the closed "
                "barred door at ON SCREEN right.",
            "START": ONE + "a wide shot into a small holding cell at night. The camera stands right at the barred front wall and looks between two bars: in the foreground only TWO dark steel bars "
                "#2B2E33, softly out of focus, one near the left edge and one near the right edge of the picture; everything between them is completely free of bars. Behind them: plain concrete walls "
                "#8A8F98 and floor, ONE long steel bench #5A5F66 along the back wall, one fluorescent tube #CFE0F0 on the ceiling. The small hero sits alone on the bench, a little left of the center, seen "
                "from the front, both dot eyes and the flat closed mouth fully visible, his hands on his knees, his short legs do not reach the floor. One gray blanket #8A8F98, folded flat, lies on the "
                "bench right next to him at screen-right, touching his side; the rest of the long bench is empty. High on the back wall above the empty place ONE round white wall clock with two black "
                "hands that show seven minutes past three; at the upper left ONE small high window with dark night sky #1B2A4A. " + HERO + COLD + CLEAN + SAME,
            "SECOND": ONE + "a close shot of the small hero inside the same holding cell as in the attached cell picture (same concrete wall, same cold light), seen straight from the front, head and shoulders, both dot eyes and the flat closed mouth fully visible, his head "
                "tilted up very slightly, looking just above the camera; behind him only the plain concrete wall, softly blurred, no bars, no clock, no window. " + HERO + COLD + CLEAN + SAME,
        },
        34: {
            "STORY SO FAR: ": "Just before dawn. Marco stands at the cell door with the bail receipt. He came, and he does not want to talk about it. FEELING OF THE CLIP: relief and shame at the same "
                "time; Marco hides what this night cost him, and the hero notices.",
            "SETTING & PROPS: ": f"{CELL}; the window and the clock are not in this view; the gray blanket #8A8F98 lies folded on the bench. Behind the bars a narrow empty hallway in "
                f"cold light #DCE9F5. MARCO_G1 holds {PAPER} in his right hand and nothing else. HERO_V1's hands are empty. No other people.",
            "SPATIAL STAGING AT 0.0s: ": "From inside the cell, one still camera at the side wall: the bench with HERO_V1 at ON SCREEN left, his face in three-quarter view; the wall of bars with the "
                f"closed barred door at ON SCREEN right; MARCO_G1 stands in the hallway behind the closed door, his whole face seen through the wide gap in the door, his eyes not on HERO_V1. {MIX}.",
            "0.0–2.0s — THE BUZZ: ": "Static, the view of the first frame: at 0.5s the door buzzer sounds; HERO_V1 lifts his head and sees MARCO_G1. MARCO_G1 stands still and does not look at him. The door stays "
                "closed until the cut. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.",
            "2.0–6.0s — DON'T MAKE IT WEIRD: ": "Hard cut to the view of the second frame, one still camera: the door is already open, HERO_V1 stands in front of MARCO_G1. MARCO_G1 speaks past him, not "
                "looking at him; HERO_V1 looks up at him and asks. Only the one who speaks moves his mouth. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 2.0–3.4s MARCO (voice MARCO_G1), gruff, avoiding "
                "eye contact: “Don't make it weird.”; at 4.4–5.4s HERO (voice HERO_V1), small: “Your car?”; at 5.8–7.8s MARCO (voice MARCO_G1), dry: “Impounded. I took the bus.”.",
            "6.0–10.0s — THE BUS: ": "The same static camera, no cut: HERO_V1 looks at the folded paper in MARCO_G1's hand; MARCO_G1 notices it and slowly puts that hand with the paper behind his "
                "back. Both stand still. HERO_V1 keeps looking at the place where the paper was. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.",
            "AUDIO: ": "only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a door buzzer at 0.5s, a heavy steel door at 1.7s, the hum of "
                "the tube, the paper crumpling at 8.6s. No music, narration, other sound effects, subtitles or speech bubbles.",
            "FINAL FRAME: ": "HERO_V1 at ON SCREEN left looking down toward MARCO_G1's hidden hand, MARCO_G1 at ON SCREEN right looking away, his right hand behind his back; both mouths closed." + END,
            "START": ONE + "a medium wide shot from inside the same holding cell as in the attached cell picture (same concrete walls and floor, same steel bench #5A5F66, same cold tube light), but from a new "
                "angle: the camera stands at the side wall. At screen-left the bench along the concrete wall: the small hero sits on it next to one folded gray blanket, his head a little lowered, his face "
                "in three-quarter front view with both dot eyes and the flat closed mouth visible. At screen-right the front wall of the cell: vertical steel bars #2B2E33 with ONE closed barred door. "
                "Behind the bars, in a narrow empty hallway with cold light #DCE9F5, stands the tall friend, turned toward the cell; his whole head is seen through ONE wide gap in the door, no bar crosses his face; one "
                "small folded cream paper #F0E9D6 without text in his hand. Clear empty floor between the two. No clock, no window. " + HERO + MARCO + COLD + CLEAN + SAME,
            "SECOND": ONE + "a medium two-shot in the open doorway of the same holding cell as in the attached cell picture: the small hero stands at screen-left, his empty hands at his sides, his face turned up toward the friend, seen in "
                "three-quarter front view; the friend, a bit taller, stands at screen-right in front of the empty cold hallway, seen from the front, his eyes look past the hero, one small folded cream "
                "paper without text in his right hand (the hand nearer to the hero) at the height of his hip, his other hand empty. Both faces with two dot eyes and one flat closed mouth fully visible, clear space between the two bodies. The barred door "
                "stands open, a few vertical bars at the edge of the picture. " + HERO + MARCO + COLD + CLEAN + SAME,
        },
        35: {
            'COLOR & LIGHTING CONTINUITY LOCK: ': "IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: steps #B7B9BE, rail #6E7781, palms #2E8B57, sky #2A3B6B to #FF9ECD to #FFB07A. Lighting: just before sunrise: cool blue shade #2A3B6B on everything, no direct sun and no sun disc yet, only a soft warm rim of light #FFB07A from screen-right, medium contrast.",
            "STORY SO FAR: ": "EMOTIONAL MOMENT 1, part one. Dawn on the station steps, the first honest moment of the story. The hero asks why Marco really said yes, and the paper Marco hid turns out to "
                "be his rent. FEELING OF THE CLIP: guilt and tenderness; the weekend was a game only for one of them. No jokes. Almost nothing moves: two faces, a pause and the birds.",
            "SETTING & PROPS: ": f"{STEPS}. MARCO_G1 holds {PAPER}, a little crumpled, in his right hand and nothing else. HERO_V1's hands are empty. No other people, no cars.",
            "SPATIAL STAGING AT 0.0s: ": "Wide from the bottom of the steps, one still camera: HERO_V1 sits on a step at ON SCREEN left, MARCO_G1 sits on the same step at ON SCREEN right, a body-width of "
                f"space between them, both seen from the front, looking at the horizon beyond the camera; the closed station door is behind them. {MIX}.",
            "0.0–3.5s — THE STEPS: ": "Static, the view of the first frame: the two sit and look at the horizon. HERO_V1 turns his head to MARCO_G1 and asks. MARCO_G1 does not answer and keeps looking "
                "ahead. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 1.5–3.4s HERO (voice HERO_V1), gentle: “Why did you really say yes?”.",
            "3.5–7.0s — LAID OFF: ": "Hard cut to the view of the second frame, one still camera, nobody moves: one full second of silence, then MARCO_G1 speaks to the horizon, first one sentence, a "
                "long pause, then the second, quieter. HERO_V1 listens and looks at him, his mouth stays closed. Visible: MARCO_G1, HERO_V1. DIALOGUE: at 4.6–8.4s MARCO (voice MARCO_G1), "
                "quiet, steady, not looking at him, with a pause of one second between the two sentences: “I got laid off three weeks ago. The bail was my rent.”.",
            "7.0–10.0s — THE BAIL: ": "The same static camera, no cut, silence: MARCO_G1's hand slowly closes around the folded paper; HERO_V1 lowers his head and looks at that hand. Nobody speaks. "
                "Visible: MARCO_G1, HERO_V1. No dialogue in this shot; all mouths stay closed.",
            "AUDIO: ": "only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a few birds at dawn, a soft breeze, the paper crumpling "
                "quietly at 8.9s, far away one bus. No music, narration, other sound effects, subtitles or speech bubbles.",
            "FINAL FRAME: ": "MARCO_G1 at ON SCREEN right looking at the horizon with the paper closed in his hand, HERO_V1 at ON SCREEN left with his head lowered toward it; both mouths closed, warm "
                "light from ON SCREEN right." + END,
            "START": ONE + f"a wide dawn shot from the bottom of {STEPS}. The small hero sits on a step at screen-left, his hands on his knees; the friend, a bit taller, sits on the same step at screen-right, "
                "a body-width of empty step between them. Both seen from the front with two dot eyes and one flat closed mouth, looking far ahead beyond the camera. The friend holds one small folded "
                "cream paper without text in his right hand (the hand nearer to the hero) on his knee, his other hand empty. At the right behind them palms and the pink and orange sky. No other people, no cars. " + HERO + MARCO + DAWN + CLEAN + SAME,
            "SECOND": ONE + "a close two-shot on the same station steps as in the attached picture (same steps, same cool light before sunrise), both seen from the front to the knees: the friend sits large at screen-right, looking far ahead past the camera, both hands "
                "on his knees, one small folded cream paper without text in his right hand, the hand nearer to the hero, his other hand empty; the small hero sits beside him at screen-left, a hand-width away, his head turned toward the friend, his face in "
                "three-quarter front view. Both faces with two dot eyes and one flat closed mouth fully visible. Behind them everything is strongly out of "
                "focus: soft steps, the dark door and pink and orange sky with one blurred palm at the right. " + HERO + MARCO + DAWN + CLEAN + SAME,
        },
    }
    cuts = {33: "6.0", 34: "2.0", 35: "3.5"}
    presence = {34: ("PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: MARCO_G1.", "PRESENCE: in the starting frame: HERO_V1, MARCO_G1 (behind the bars).")}
    return day, cuts, presence
