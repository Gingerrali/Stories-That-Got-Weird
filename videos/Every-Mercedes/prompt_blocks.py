"""Общите части на промптовете, взети дословно от videos/WW3-Any-Minute/make_prompts.py (образецът) на 29.12.2026.

Промените само за това видео са в make_prompts.py."""

OPENING = ("Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. "
           "Match its camera angle, composition, character positions, props, facial expressions, colors and lighting "
           "BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.")

FORMAT = ("Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with {shots} connected timed shots, "
          "natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. "
          "No narrator, background music, sound effects, subtitles, speech bubbles, logos, watermarks or unnecessary written labels.")

ASK = "ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!"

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

FRAME_END = ("make the main character absolutely identical in appearance to the one on the reference picture attached "
             "(you can change position of the body and emotions only)")

BACK_RULE = (" BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth "
             "simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back "
             "of the head; only the character's one approved marker or story prop may be visible from behind. Follow the turnaround "
             "sheet saved with each character.")

SPEECH_RULE = (" SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. "
               "Nobody speaks before the first line, between the lines or after the last line; no other words are added.")

NO_GLOVES = ("HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, "
             "step or rim at the wrist and no change of thickness there. No cuffs, no sleeves, no bracelets, nothing worn on the hands; 'mitten hand' describes only the "
             "simple rounded outline.")

EYES_LOCK = ("EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the smooth white head, "
             "the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every feeling is shown only with the tilt of the "
             "head, the shape of the mouth and the hands.")

HERO_VOICE = ("HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural "
                "General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under "
                "stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. "
                "Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip.")
