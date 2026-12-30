# What If You Had Every Mercedes

57 клипа по 10 сек (9:30), 16:9, реалистични 3D коли и нашият бял герой, реплики на английски, без разказвач, по master prompt-а. Прави се във Google Flow по 5 клипа на ден. Промптовете се пишат по пет, за да се съобразят с истинските клипове от предния ден.

## Правилата за това видео

- Първата сцена и нейните реплики са одобрени от Ralitsa на 29.12.2026. Планът с девет коли е `Every-Mercedes-Outline-v3.md`. Репликите се вземат направо от `story_v3.py`.
- Клип 1: във Flow се прави само говоренето, без нито една смяна (кадър OPEN_S2026, 10 кредита). После устните се слагат върху чистите кадри на седемте салона и смяната се сглобява тук. Времената са под промпта; точните се вземат от Whisper.
- Истинска марка и модели, реалистични 3D коли: решение на Ralitsa, само за този филм. Надписите и номерата са празни, единственият знак е звездата.
- Тялото и лицето на HERO_V1 не се променят. Дрехите са само по колата (решение на Ralitsa, изключение от „без аксесоари“ в master prompt-а). Затова за всяка кола във Flow има отделен запис на героя с дрехите: HERO_CAR1, HERO_CAR2 и така нататък, винаги с гласа Achird.
- Подаръчният двор е винаги същият, под същия ъгъл: проба 1 е образецът.
- Първо пробните кадри на колите (0 кредита). Ако Flow откаже марката или нарисува друга кола, спираме и решаваме заедно, преди да се харчат кредити.
- Всеки клип започва с нов кадър под нов ъгъл. Клиповете се пускат един по един, по реда на филма: Omni 1.2 Flash, 360p, 10 сек, x1 = 10 кредита.
- Преди да се харчат кредити, Claude пита. В акаунта влиза само Ralitsa.

## Напредък

| Ден | Клипове | Статус | Бележки |
| --- | --- | --- | --- |
| 1 | 1–5 | промптовете, героите и началните кадри са готови; няма клипове по новия план | Съставки във Flow: 1 = OPEN_S2026 + HERO_V1; 2 = START_01 + HERO_V1 + GIVER_G1; 3 = START_02 + HERO_CAR1 + NEIGHBOR_G2; 4 = START_03 + HERO_CAR1 + NEIGHBOR_G2 + KID_G3; 5 = START_04 + HERO_CAR1 + KID_G3; 6 = START_05 + HERO_CAR1 + KID_G3. |
| 2 | 6–10 | предстои | Промптът и кадърът за клип 6 са готови. |
| 3 | 11–15 | предстои |  |
| 4 | 16–20 | предстои |  |
| 5 | 21–25 | предстои |  |
| 6 | 26–30 | предстои |  |
| 7 | 31–35 | предстои |  |
| 8 | 36–40 | предстои |  |
| 9 | 41–45 | предстои |  |
| 10 | 46–50 | предстои |  |
| 11 | 51–55 | предстои |  |
| 12 | 56–57 | предстои |  |

## Героите

| ID | Кой е | Белег | Глас във Flow |
| --- | --- | --- | --- |
| HERO_V1 | героят (HERO_V1), фен на марката с голямо самочувствие | няма свой белег; дрехите са по колата | Achird |
| GIVER_G1 | човекът, който подарява колите | папийонка | Charon |
| NEIGHBOR_G2 | съседката, която вижда всичко | една ролка за коса | Callirrhoe |
| KID_G3 | внучето на съседката, на 6 години | шапка с перка | Zephyr |

## Първо: пробни кадри на колите (0 кредита)

### Проба 1: дворът и старата E-Class (образец за двора в целия филм)

```
Photorealistic 16:9 cinematic still, EMPTY place without people: the front yard of a small house, a clean gray paved driveway #8E9296, a warm red-brick wall #A65A3C with one closed slate-blue garage door #5B6B73, a trimmed green hedge #4F7A45 on the left, a small apple tree on the right. In the middle of the driveway, front three-quarters toward the camera, stands a 1989 Mercedes-Benz E-Class W124 four-door sedan: upright boxy body, faded dark-green paint #2F4A3A with a few honest scratches and small rust spots on the wheel arches, wide rectangular headlights with orange corner indicators #E08A2E, upright chrome grille with a small standing star on the front edge of the hood, gray plastic lower side panels #5C5F60, silver hubcaps, square ribbed tail lights. Physically accurate real car: correct proportions, lights, grille, wheels, glass and reflections; blank license plate. No ribbon. Clear soft late-morning daylight #F6F1E4 from the upper left. No text, no watermark.
```

### Проба 2: най-новата S-Class (съставка: проба 1)

```
Photorealistic 16:9 cinematic still, EMPTY place without people: exactly the same yard, camera position, lens and light as in the attached picture; only the car is different. In the middle of the driveway, front three-quarters toward the camera, stands the newest 2026 facelift Mercedes-Benz S-Class W223 long sedan in deep obsidian black #0F1114: a large chrome grille with four horizontal bars and a softly glowing outline, slim headlights with small star-shaped light graphics, a standing star on the hood, flush door handles, long smooth body. Physically accurate real car: correct proportions, lights, grille, wheels, glass and reflections; blank license plate. No ribbon. Clear soft late-morning daylight #F6F1E4 from the upper left. No text, no watermark.
```

### Проба 2б: S-Class с новата предница (съставка: проба 2)

```
Exactly the same photorealistic picture as the attached one: same yard, camera position, lens, daylight and the same long black Mercedes-Benz S-Class sedan. Change only the front of the car to the 2026 facelift: 1) the chrome grille is about 20 percent larger, wider and taller, with four horizontal chrome bars and a thin softly glowing white light line all around its frame; 2) inside each slim headlight there are two clearly visible glowing white three-pointed star-shaped daytime lights side by side, in place of the old light strip; 3) the standing star on the hood glows softly white. Everything else stays the same. Blank license plate. No people, no text, no watermark.
```

### Проба 3: G-Class (съставка: проба 1)

```
Photorealistic 16:9 cinematic still, EMPTY place without people: exactly the same yard, camera position, lens and light as in the attached picture; only the car is different. In the middle of the driveway, front three-quarters toward the camera, stands a current Mercedes-Benz G-Class in glossy black #101214: tall square body, flat windshield, round headlights, turn signals on top of the front fenders, exposed door hinges, a spare wheel on the rear door, side steps. Physically accurate real car: correct proportions, lights, grille, wheels, glass and reflections; blank license plate. No ribbon. Clear soft late-morning daylight #F6F1E4 from the upper left. No text, no watermark.
```

### Проба 4: 300 SL Gullwing (съставка: проба 1)

```
Photorealistic 16:9 cinematic still, EMPTY place without people: exactly the same yard, camera position, lens and light as in the attached picture; only the car is different. In the middle of the driveway, front three-quarters toward the camera, stands a 1955 Mercedes-Benz 300 SL Gullwing coupe in silver #C4C8CC: low rounded body, wide oval grille with one large star, round headlights, small eyebrow ridges above the wheels, both doors raised upward like wings, red leather inside. Physically accurate real car: correct proportions, lights, grille, wheels, glass and reflections; blank license plate. No ribbon. Clear soft late-morning daylight #F6F1E4 from the upper left. No text, no watermark.
```

## Героите във Flow (0 кредита)

### HERO_V1, Body (съставка: IMG_1611-hero.jpg; Portrait е самата снимка)

```
Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the same height and scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body and same proportions in every view, with only this: no marker and no clothes at all. Relaxed neutral pose, arms at the sides, plain light-grey background, soft even light. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back of the head. The sides of the head are one smooth empty curve. Bare hands, no line at the wrists. No other props, no text, no labels, no watermark.
```

### HERO_CAR1, Portrait (съставка: IMG_1611-hero.jpg)

```
Exactly the same character as in the attached picture: same huge round smooth white #FFFFFF head, same two small dark oval eyes #222222, same short flat mouth #222222, same small white body, mitten hands and short legs, no nose, no ears, no hair. The only change: he wears one faded navy-blue polo shirt #34466B with a small collar, a white three-pointed star in a ring on the left side of the chest, short sleeves above the elbows, a flat gray wool cap #6E6A63 and six small round silver pins in one row on the right side of the chest; legs and feet bare and white. Full body, front view, standing, plain light-grey background, soft even light, high-quality soft 3D render. No text, no watermark.
```

### HERO_CAR1, Body (съставка: неговият Portrait)

```
Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the same height and scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body and same proportions in every view, with only this: he wears one faded navy-blue polo shirt #34466B with a small collar, a white three-pointed star in a ring on the left side of the chest, short sleeves above the elbows, a flat gray wool cap #6E6A63 and six small round silver pins in one row on the right side of the chest; legs and feet bare and white. Relaxed neutral pose, arms at the sides, plain light-grey background, soft even light. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back of the head. The sides of the head are one smooth empty curve. Bare hands, no line at the wrists. No other props, no text, no labels, no watermark.
```

### GIVER_G1, Portrait (съставка: IMG_1611-hero.jpg)

```
Exactly the same character as in the attached picture: same huge round smooth white #FFFFFF head, same two small dark oval eyes #222222, same short flat mouth #222222, same small white body, mitten hands and short legs, no nose, no ears, no hair. The only change: one plain white bow tie at the neck. Full body, front view, standing, plain light-grey background, soft even light, high-quality soft 3D render. No text, no watermark.
```

### GIVER_G1, Body (съставка: неговият Portrait)

```
Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the same height and scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body and same proportions in every view, with only this: one plain white bow tie at the neck. Relaxed neutral pose, arms at the sides, plain light-grey background, soft even light. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back of the head. The sides of the head are one smooth empty curve. Bare hands, no line at the wrists. No other props, no text, no labels, no watermark.
```

### NEIGHBOR_G2, Portrait (съставка: IMG_1611-hero.jpg)

```
Exactly the same character as in the attached picture: same huge round smooth white #FFFFFF head, same two small dark oval eyes #222222, same short flat mouth #222222, same small white body, mitten hands and short legs, no nose, no ears, no hair. The only change: one big white cylindrical hair roller on the very top of the smooth bald head. Full body, front view, standing, plain light-grey background, soft even light, high-quality soft 3D render. No text, no watermark.
```

### NEIGHBOR_G2, Body (съставка: неговият Portrait)

```
Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the same height and scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body and same proportions in every view, with only this: one big white cylindrical hair roller on the very top of the smooth bald head. Relaxed neutral pose, arms at the sides, plain light-grey background, soft even light. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back of the head. The sides of the head are one smooth empty curve. Bare hands, no line at the wrists. No other props, no text, no labels, no watermark.
```

### KID_G3, Portrait (съставка: IMG_1611-hero.jpg)

```
Exactly the same character as in the attached picture: same huge round smooth white #FFFFFF head, same two small dark oval eyes #222222, same short flat mouth #222222, same small white body, mitten hands and short legs, no nose, no ears, no hair. The only change: one white cap with a small white propeller on top. He is a child: about 60% of the height, the same simple proportions. Full body, front view, standing, plain light-grey background, soft even light, high-quality soft 3D render. No text, no watermark.
```

### KID_G3, Body (съставка: неговият Portrait)

```
Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the same height and scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body and same proportions in every view, with only this: one white cap with a small white propeller on top. Relaxed neutral pose, arms at the sides, plain light-grey background, soft even light. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back of the head. The sides of the head are one smooth empty curve. Bare hands, no line at the wrists. No other props, no text, no labels, no watermark.
```

## Промптовете (написани: клипове 1–6)

### CLIP 1 OF 57 — VIDEO PROMPT (00:00–00:10)

Начало. Героят говори право към зрителя от шофьорското място. Той не мърда от мястото си, а около него се сменя само салонът: S-Class, GLE, A-Class, 300 SL, C63, G-Class, E-Class 212 и пак S-Class. Чувство: любопитство.

```
Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FACE AND BODY RULE, the most important rule of this clip: every character is a smooth white toy-like figure, exactly as on the saved character pictures, never a real person. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the head are one smooth empty curve. One single material, pure white #FFFFFF: no skin color, no wrinkles, no hair, no separate fingers. Guests wear only their one approved marker; HERO_V1 wears only what this prompt says. A closer view shows exactly the same simple face, only bigger, with no new detail.

HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, step or rim at the wrist and no change of thickness there. No cuffs, no long sleeves, no bracelets, nothing worn on the hands; 'mitten hand' describes only the simple rounded outline.

NAMES LOCK: names such as HERO_V1, GIVER_G1 or KID_G3 are only labels in this text; they are never written, printed or shown anywhere in the picture. No readable words, no model lettering and a blank license plate.

EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the smooth white head, the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every feeling is shown only with the tilt of the head, the shape of the mouth and the hands.

CAR REALISM LOCK: the car is a photorealistic, physically accurate 3D car with real paint, glass, rubber and chrome, exactly the model on the attached picture, with the same body shape, lights, grille, wheels and color in every shot. Only the people are toy-like. The car never changes its shape, color or number of doors and never turns into another model. The steering wheel always faces the driver: from the front, through the windshield, only its plain back is visible, never its center pad or star.

Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip as ONE single continuous locked shot without any cut, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. No narrator, background music, invented sound effects, subtitles, speech bubbles, watermarks or written labels. The only emblem in the picture is the simple three-pointed star on the car and on the hero's things. SOUND, only quiet natural sounds of the scene: a very quiet closed cabin; exactly one short deep V8 engine rev, heard only, at 6.0-6.7s; nothing in the picture reacts to it. LIGHT, must match the starting frame in every shot: soft warm evening interior light #F3E3CC from the front, gentle cool-blue accents along the doors, medium contrast, neutral white balance.

ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

STORY POSITION: Clip 1 of 57, timeline 00:00-00:10 of the 570-second story "What If You Had Every Mercedes". Story so far: THE HOOK, a cold open: HERO_V1 speaks straight to the viewer from the driver's seat and asks the question of the whole film. Nothing happened before. In the finished film only the car around him changes while he talks, so he must stay in exactly the same place in this clip.

MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, two naturally attached slim white arms ending in simple white mitten hands, and two short white legs with rounded feet. The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, no hair and no ears. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make him colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the SAME uniformly pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white distinctive feature. Render environments as richly textured dimensional cinematic 3D.

HERO_V1 — THE WHITE HERO, the only main protagonist: smooth opaque #FFFFFF body; large almost circular separate head (about half of total figure height); small tapered torso; exactly two narrow arms with soft rounded mitten hands attached at the upper torso; two short sturdy rounded legs with small flat feet, always bare and white; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth #222222 on the head only (optional mouth interior #252525 during speech). In this film he is hugely self-confident, a proud fan of the star on the car, completely sure that everybody admires him, and he never notices that he is wrong. Signature acting: lifts the chin, puts the chest out so the star can be seen, pauses before speaking, answers with total deadpan confidence. OUTFIT NOW: nothing at all, exactly the plain white figure from the reference photo; no hat, no clothes, no seat belt.

PRESENCE: in this clip — HERO_V1. Nobody else enters or leaves. No other character is visible; no unannounced extra and no second main hero.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip.

SETTING / PROPS / CURRENT STATES: inside the newest 2026 Mercedes-Benz S-Class limousine, realistic dimensional 3D, seen from the front passenger seat: cream Nappa leather seats #D9C8AA with diamond quilting and a soft pillow on the headrest, one slim driver display and one wide flat black glass panel #0C1016 on the dashboard, a low dark-walnut center console #3B2A22, a cream leather steering wheel with the three-pointed star in the center, thin blue ambient light lines #3D63FF. The car is parked; evening city lights are softly blurred outside the windows and do not move. Props and states now: HERO_V1 sits in the driver's seat. His left mitten hand rests on the steering wheel, his right mitten hand is slightly raised in front of his chest. Both hands stay exactly there for all ten seconds. The car stands still, the screens do not change.

MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). Scene palette, locked exactly: cream leather #D9C8AA, walnut #3B2A22, black glass #0C1016, ambient blue #3D63FF, evening sky #6E6A86, city lights #F2B46A. Lighting: soft warm evening interior light #F3E3CC from the front, gentle cool-blue accents along the doors, medium contrast, neutral white balance. Keep white balance, exposure, contrast, shadow density, highlight warmth and saturation identical from the first to the last frame of this clip and consistent with adjoining clips in the same location. Neutral gray shading and mild reflected scene color on the white bodies is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft shadow, never gray or tinted.

SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: Medium shot from the front passenger seat, exactly the starting frame. HERO_V1 sits in the driver's seat, body toward the steering wheel, head turned to the camera, looking straight into the lens. ON SCREEN: HERO_V1 on the left half of the screen, the steering wheel and the dashboard on the right half. CAMERA AXIS LOCK: the camera is fixed on a tripod: no push-in, no pan, no zoom, no shake, no reframing.

NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. Nobody is ever hurt. BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back of the head; only the approved marker, or the outfit written in this prompt, may be visible from behind. Follow the turnaround sheet saved with each character.

TIMED SHOTS (exactly 10.0 seconds in total): SHOT 1 (0.0-10.0s) — ONE SINGLE LOCKED MEDIUM SHOT without any cut: HERO_V1 talks straight into the lens like a very confident TV host. His head stays at the same place, the same size and the same angle from the first to the last frame; only his mouth moves, clearly and precisely with every word, and it closes to the same short flat line in every pause. Body, both hands, the eyes, the car and the light do not move. Visible: HERO_V1.

EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth shapes on anyone): 0.3-3.3s | HERO_V1 (voice HERO_V1) | direct, calm, hugely self-confident, a question that sounds like a promise | "What if you had every Mercedes model ever created?" 3.7-4.7s | HERO_V1 (voice HERO_V1) | warm, almost in love | "The old ones." 5.0-6.0s | HERO_V1 (voice HERO_V1) | lower, with secret joy | "The loud ones." 6.9-9.3s | HERO_V1 (voice HERO_V1) | slowly, one word at a time, a clear short pause after each word | "Every. Single. One." SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. Nobody speaks before the first line, between the lines or after the last line; no other words are added.

FINAL FRAME OF THIS CLIP: The same locked medium shot: HERO_V1 on the left half of the screen, looking into the lens, mouth closed, hand on the steering wheel. End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.

NEXT CLIP (Clip 2) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last image): a small front yard in soft daylight: an old green car wrapped in a huge red ribbon, HERO_V1 beside it with both mitten hands over his eyes, GIVER_G1 holding the end of the ribbon.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!
```

### CLIP 1 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

```
16:9 photorealistic cinematic still, a frozen instant before any motion, inside the newest 2026 Mercedes-Benz S-Class limousine, camera at the front passenger seat: cream quilted Nappa leather #D9C8AA, a pillow on the headrest, one slim driver display and one wide flat black glass panel on the dashboard, a low walnut console, blue ambient light lines, a cream steering wheel with the three-pointed star. In the driver's seat, on the left half of the picture: HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two mitten hands, short legs, tiny #222222 oval eyes and flat #222222 mouth, nothing worn), head turned to the camera, looking straight into the lens, one mitten hand on the wheel, the other slightly raised. Blurred evening city lights outside. Exactly one figure. No text or watermarks. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)
```

Сглобяване тук, без кредити: салонът се сменя в тези секунди (приблизително, по думите).

| Кадър във Flow | От | До |
| --- | --- | --- |
| OPEN_S2026 | 0 | 1.12 |
| OPEN_GLE | 1.12 | 1.9 |
| OPEN_ACLASS | 1.9 | 3.7 |
| OPEN_300SL | 3.7 | 4.92 |
| OPEN_C63 | 4.92 | 6.92 |
| OPEN_GCLASS | 6.92 | 7.85 |
| OPEN_E212 | 7.85 | 8.7 |
| OPEN_S2026 | 8.7 | 10 |

### Салоните за клип 1 (0 кредита, съставка: OPEN_S2026)

OPEN_GLE

```
Match cut of the attached picture. The white figure stays exactly the same: same size, same place in the picture, same head, same eyes and mouth, same pose, same raised hand and same hand on the steering wheel, same camera position and same lens. Change ONLY the car around him: now he sits inside a real 2022 Mercedes-Benz GLE SUV (W167). Saddle brown leather seats with dark piping, a wide dashboard with two flat screens joined side by side in one frame, four rectangular metal air vents in a row under them, light open-pore wood trim, two big padded grab handles rising on both sides of the center console, black steering wheel with the small three-pointed star in the center, a large panoramic glass roof. Bright morning, a quiet suburban school street with green trees outside. Photorealistic, exactly the real interior. Exactly one figure. No text, no letters, no watermark.
```

OPEN_ACLASS

```
Match cut of the attached picture. The white figure stays exactly the same: same size, same place in the picture, same head, same eyes and mouth, same pose, same raised hand and same hand on the steering wheel, same camera position and same lens. Change ONLY the car around him: now he sits inside a real 2020 Mercedes-Benz A-Class hatchback (W177). Compact sporty cabin, two-tone black and light grey leather sport seats with integrated headrests, one long thin freestanding double screen on a low dashboard with no hood above it, three round turbine-shaped metal air vents in the middle glowing purple inside, pink and purple ambient light lines, black flat-bottomed steering wheel with the small three-pointed star in the center. Evening, a busy shopping street outside. Photorealistic, exactly the real interior. Exactly one figure. No text, no letters, no watermark.
```

OPEN_300SL

```
Match cut of the attached picture. The white figure stays exactly the same: same size, same place in the picture, same head, same eyes and mouth, same pose, same raised hand and same hand on the steering wheel, same camera position and same lens. Change ONLY the car around him: now he sits inside a real 1955 Mercedes-Benz 300 SL Gullwing. Bright red leather bucket seats and red leather trim, a silver painted metal dashboard with two large round chrome dials, a big thin ivory steering wheel with a chrome horn ring and the small three-pointed star in the center, no screens at all, a curved low windshield, the gullwing door above him open upward like a wing, sunny coast road outside. Photorealistic, exactly the real interior. Exactly one figure. No text, no letters, no watermark.
```

OPEN_C63

```
Match cut of the attached picture. The white figure stays exactly the same: same size, same place in the picture, same head, same eyes and mouth, same pose, same raised hand and same hand on the steering wheel, same camera position and same lens. Change ONLY the car around him: now he sits inside a real 2019 Mercedes-AMG C63 S sedan (W205). Black Nappa leather AMG performance bucket seats with red stitching and integrated headrests, bright red seat belt, glossy carbon fiber center console with a small round analog clock, three round metal air vents in the middle of the dashboard, one small freestanding tablet screen above them, two round analog dials behind a thick flat-bottomed black steering wheel with a red mark at the top and the small three-pointed star in the center. Night, neon city street outside. Photorealistic, exactly the real interior. Exactly one figure. No text, no letters, no watermark.
```

OPEN_GCLASS

```
Match cut of the attached picture. The white figure stays exactly the same: same size, same place in the picture, same head, same eyes and mouth, same pose, same raised hand and same hand on the steering wheel, same camera position and same lens. Change ONLY the car around him: now he sits inside a real 2024 Mercedes-Benz G-Class (G-Wagen). Rich dark brown Nappa leather seats with diamond quilting, a tall flat upright windshield, a boxy upright dashboard with two wide flat screens joined side by side, round metal air vents shaped like the round headlights, a big solid grab handle on the dashboard in front of the passenger seat, three switches in the middle of the dashboard, black steering wheel with the small three-pointed star in the center, square upright side windows. High view over a mountain road in golden sunlight outside. Photorealistic, exactly the real interior. Exactly one figure. No text, no letters, no watermark.
```

OPEN_E212

```
Match cut of the attached picture. The white figure stays exactly the same: same size, same place in the picture, same head, same eyes and mouth, same pose, same raised hand and same hand on the steering wheel, same camera position and same lens. Change ONLY the car around him: now he sits inside a real 2012 Mercedes-Benz E-Class wagon (S212). Light almond beige leather seats, a classic straight dashboard with glossy brown walnut wood trim, one small screen built into the dashboard under a hood, four rectangular air vents in a row with a small round analog clock between the middle ones, three round analog dials behind a black leather four-spoke steering wheel with the small three-pointed star in the center, many small buttons, no tablet and no ambient light. Behind the seats the long wagon cargo area is packed to the roof with suitcases and a rolled carpet. Grey rainy day on a highway outside. Photorealistic, exactly the real interior. Exactly one figure. No text, no letters, no watermark.
```

### CLIP 2 OF 57 — VIDEO PROMPT (00:10–00:20)

Старата E-Class (W124). Дворът с подаръка. Героят е със закрити очи пред старата E-Class с огромна червена панделка. Панделката пада, а с нея и едното огледало. Чувство: смях.

```
Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FACE AND BODY RULE, the most important rule of this clip: every character is a smooth white toy-like figure, exactly as on the saved character pictures, never a real person. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the head are one smooth empty curve. One single material, pure white #FFFFFF: no skin color, no wrinkles, no hair, no separate fingers. Guests wear only their one approved marker; HERO_V1 wears only what this prompt says. A closer view shows exactly the same simple face, only bigger, with no new detail.

HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, step or rim at the wrist and no change of thickness there. No cuffs, no long sleeves, no bracelets, nothing worn on the hands; 'mitten hand' describes only the simple rounded outline.

NAMES LOCK: names such as HERO_V1, GIVER_G1 or KID_G3 are only labels in this text; they are never written, printed or shown anywhere in the picture. No readable words, no model lettering and a blank license plate.

EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the smooth white head, the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every feeling is shown only with the tilt of the head, the shape of the mouth and the hands.

CAR REALISM LOCK: the car is a photorealistic, physically accurate 3D car with real paint, glass, rubber and chrome, exactly the model on the attached picture, with the same body shape, lights, grille, wheels and color in every shot. Only the people are toy-like. The car never changes its shape, color or number of doors and never turns into another model. The steering wheel always faces the driver: from the front, through the windshield, only its plain back is visible, never its center pad or star.

Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. No narrator, background music, invented sound effects, subtitles, speech bubbles, watermarks or written labels. The only emblem in the picture is the simple three-pointed star on the car and on the hero's things. SOUND, only quiet natural sounds of the scene: a quiet bird, the ribbon sliding off, one clear metal clank of the mirror on the pavement. LIGHT, must match the starting frame in every shot: clear soft late-morning daylight #F6F1E4 from the upper left, medium contrast, soft contact shadow under the car, neutral white balance.

ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

STORY POSITION: Clip 2 of 57, timeline 00:10-00:20 of the 570-second story "What If You Had Every Mercedes". Story so far: The rule of the whole film begins: GIVER_G1 gives HERO_V1 one car after another in this same yard, and every car turns him into a different person. State carried in: he has just asked what it would be like to have every model; this is the first present.

MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, two naturally attached slim white arms ending in simple white mitten hands, and two short white legs with rounded feet. The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, no hair and no ears. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make him colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the SAME uniformly pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white distinctive feature. Render environments as richly textured dimensional cinematic 3D.

HERO_V1 — THE WHITE HERO, the only main protagonist: smooth opaque #FFFFFF body; large almost circular separate head (about half of total figure height); small tapered torso; exactly two narrow arms with soft rounded mitten hands attached at the upper torso; two short sturdy rounded legs with small flat feet, always bare and white; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth #222222 on the head only (optional mouth interior #252525 during speech). In this film he is hugely self-confident, a proud fan of the star on the car, completely sure that everybody admires him, and he never notices that he is wrong. Signature acting: lifts the chin, puts the chest out so the star can be seen, pauses before speaking, answers with total deadpan confidence. OUTFIT NOW: nothing at all, exactly the plain white figure from the reference photo; he has not received a car yet.

GIVER_G1 — THE MAN WHO GIVES THE CARS: the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 and one short flat mouth #222222, mouth interior #252525 only while speaking), about 10% taller than the hero; exactly ONE white #FFFFFF marker and nothing else worn or attached: one plain white bow tie at the neck. Calm, polite, dry, like a very patient quiz-show host with a small budget. Signature acting: stands perfectly straight, one small open-palm gesture, no hurry.

PRESENCE: in this clip — HERO_V1, GIVER_G1. Nobody else enters or leaves. No other character is visible; no unannounced extra and no second main hero.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip. GIVER_G1 (voice GIVER_V1) — mature masculine low-mid register, smooth dry timbre, General American English, unhurried polite host cadence with flat, slightly amused endings. One-off episode role voice; identical in every clip.

SETTING / PROPS / CURRENT STATES: THE GIFT YARD, always exactly the same place in the whole film: realistic dimensional 3D front yard of a small house; a clean gray paved driveway #8E9296 in the middle, a warm red-brick wall #A65A3C with one closed slate-blue garage door #5B6B73 behind it, a trimmed green hedge #4F7A45 on the left, a small apple tree on the right. The car stands in the middle of the driveway, its front three-quarters toward the camera. One huge glossy red ribbon #C8202F with a big bow is tied around the whole car. Props and states now: The present is a 1989 Mercedes-Benz E-Class W124 four-door sedan: upright boxy body, faded dark-green paint #2F4A3A with a few honest scratches and small rust spots on the wheel arches, wide rectangular headlights with orange corner indicators #E08A2E, upright chrome grille with a small standing star on the front edge of the hood, gray plastic lower side panels #5C5F60, silver hubcaps, square ribbed tail lights. The red ribbon and bow cover the hood and the doors. The side mirror of the front door nearest GIVER_G1 is broken off and already hangs upside down on one thin wire; there is no other mirror on that door. After it falls, that door has no mirror at all, only a short bare wire, and the one broken mirror lies on the pavement. HERO_V1 covers his eyes with both mitten hands. GIVER_G1 holds the loose end of the ribbon in his left mitten hand; his right hand is empty.

MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). Scene palette, locked exactly: driveway #8E9296, brick #A65A3C, garage door #5B6B73, hedge #4F7A45, ribbon red #C8202F, car green #2F4A3A, chrome #C9CDD2, sky #CFE0EA. Lighting: clear soft late-morning daylight #F6F1E4 from the upper left, medium contrast, soft contact shadow under the car, neutral white balance. Keep white balance, exposure, contrast, shadow density, highlight warmth and saturation identical from the first to the last frame of this clip and consistent with adjoining clips in the same location. Neutral gray shading and mild reflected scene color on the white bodies is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft shadow, never gray or tinted.

SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: Medium-wide shot at eye level from the front of the driveway. The old car with the giant red bow fills the middle; HERO_V1 stands in front of its headlight on the right with both mitten hands over his eyes, chest out, already proud; GIVER_G1 stands beside the hood with the ribbon end in his hand. ON SCREEN: GIVER_G1 on the left of the screen, HERO_V1 on the right of the screen, the car between and behind them, its hanging mirror clearly visible. CAMERA AXIS LOCK: every shot is filmed from this same front side of the car.

NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. Nobody is ever hurt. BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back of the head; only the approved marker, or the outfit written in this prompt, may be visible from behind. Follow the turnaround sheet saved with each character.

TIMED SHOTS (exactly 10.0 seconds in total): SHOT 1 (0.0-3.9s) — MEDIUM-WIDE, exactly the starting view: HERO_V1 bounces once on his short legs and asks with both hands still over his eyes; GIVER_G1 answers politely; the broken mirror swings a little on its wire. Visible: GIVER_G1, HERO_V1, the car. SHOT 2 (3.9-7.7s) — MEDIUM-WIDE from the same side, a little lower: GIVER_G1 pulls the ribbon and it slides off the car; the hanging mirror drops to the pavement with one clank at 4.9s and stays there. HERO_V1 takes both hands down, looks at the mirror on the ground, then at the car, lays one mitten hand on his chest and speaks, deeply moved. The door next to GIVER_G1 now has no mirror, only the bare wire. Visible: HERO_V1, GIVER_G1, the car, the mirror on the ground. SHOT 3 (7.7-10.0s) — MEDIUM CLOSE-UP on GIVER_G1 from the front, only the green hedge behind him and no part of the car in the picture: he looks calmly toward HERO_V1 and answers without any smile, then slowly looks down at the ground. Visible: GIVER_G1.

EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth shapes on anyone): 0.5-1.6s | HERO_V1 (voice HERO_V1) | thrilled, breathless | "Is it new?" 1.9-3.7s | GIVER_G1 (voice GIVER_G1) | polite, a tiny pause after the first sentence | "It was. In 1989." 5.4-7.5s | HERO_V1 (voice HERO_V1) | deeply moved, proud | "They don't make them like this anymore." 8.0-9.3s | GIVER_G1 (voice GIVER_G1) | completely dry, matter-of-fact | "They're not allowed to." SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. Nobody speaks before the first line, between the lines or after the last line; no other words are added.

FINAL FRAME OF THIS CLIP: Medium close-up of GIVER_G1 in front of the green hedge, bow tie straight, mouth closed, eyes turned down to the ground. End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.

NEXT CLIP (Clip 3) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last image): a snowy street seen from behind the same old car: the trunk is open and HERO_V1, now in a faded navy polo shirt with a white star, a gray cap and a row of small pins, folds a thick brown jacket into it while NEIGHBOR_G2 stops on the sidewalk.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!
```

### CLIP 2 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

```
16:9 cinematic still, a frozen instant before any motion, in a small front yard: gray driveway #8E9296, red-brick wall, slate-blue garage door, green hedge. In the middle stands a photorealistic 1989 Mercedes-Benz E-Class W124 four-door sedan, faded dark green #2F4A3A, wrapped in one huge glossy red ribbon #C8202F with a big bow; the broken side mirror of the door nearest the left figure hangs upside down on one thin wire, with no other mirror on that door. Left: GIVER_G1, a pure-white #FFFFFF soft-3D figure with ONE white bow tie, holding the ribbon end. Right: HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two mitten hands, short legs, tiny #222222 oval eyes and flat #222222 mouth, nothing worn), both hands over his eyes, chest out. Soft daylight. No text or watermarks. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)
```

### CLIP 3 OF 57 — VIDEO PROMPT (00:20–00:30)

Старата E-Class (W124). Вали сняг. Сваля якето, сгъва го грижливо в багажника и остава по тениска. Трепери гордо. Чувство: смях.

```
Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FACE AND BODY RULE, the most important rule of this clip: every character is a smooth white toy-like figure, exactly as on the saved character pictures, never a real person. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the head are one smooth empty curve. One single material, pure white #FFFFFF: no skin color, no wrinkles, no hair, no separate fingers. Guests wear only their one approved marker; HERO_V1 wears only what this prompt says. A closer view shows exactly the same simple face, only bigger, with no new detail.

HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, step or rim at the wrist and no change of thickness there. No cuffs, no long sleeves, no bracelets, nothing worn on the hands; 'mitten hand' describes only the simple rounded outline.

NAMES LOCK: names such as HERO_V1, GIVER_G1 or KID_G3 are only labels in this text; they are never written, printed or shown anywhere in the picture. No readable words, no model lettering and a blank license plate.

EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the smooth white head, the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every feeling is shown only with the tilt of the head, the shape of the mouth and the hands.

CAR REALISM LOCK: the car is a photorealistic, physically accurate 3D car with real paint, glass, rubber and chrome, exactly the model on the attached picture, with the same body shape, lights, grille, wheels and color in every shot. Only the people are toy-like. The car never changes its shape, color or number of doors and never turns into another model. The steering wheel always faces the driver: from the front, through the windshield, only its plain back is visible, never its center pad or star.

Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. No narrator, background music, invented sound effects, subtitles, speech bubbles, watermarks or written labels. The only emblem in the picture is the simple three-pointed star on the car and on the hero's things. SOUND, only quiet natural sounds of the scene: soft snow quiet, one solid trunk thud, tiny teeth chattering at the end. LIGHT, must match the starting frame in every shot: soft overcast winter daylight #DCE6EE from above, low contrast, cool-neutral white balance, bright snow bounce.

ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

STORY POSITION: Clip 3 of 57, timeline 00:20-00:30 of the 570-second story "What If You Had Every Mercedes". Story so far: The first car has already changed him: he is now the proud owner of an old car who thinks everything old is better. State carried in: GIVER_G1 gave him the old green car in the yard. This clip introduces the running habit of the film: his jacket always goes into the trunk, so that everybody can see the star on his shirt.

MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, two naturally attached slim white arms ending in simple white mitten hands, and two short white legs with rounded feet. The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, no hair and no ears. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make him colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the SAME uniformly pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white distinctive feature. Render environments as richly textured dimensional cinematic 3D.

HERO_V1 — THE WHITE HERO, the only main protagonist: smooth opaque #FFFFFF body; large almost circular separate head (about half of total figure height); small tapered torso; exactly two narrow arms with soft rounded mitten hands attached at the upper torso; two short sturdy rounded legs with small flat feet, always bare and white; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth #222222 on the head only (optional mouth interior #252525 during speech). In this film he is hugely self-confident, a proud fan of the star on the car, completely sure that everybody admires him, and he never notices that he is wrong. Signature acting: lifts the chin, puts the chest out so the star can be seen, pauses before speaking, answers with total deadpan confidence. OUTFIT NOW, approved by the user for this car only: one faded navy-blue polo shirt #34466B with a small turned-down collar and two buttons, one white three-pointed star in a ring on the left side of the chest; the short sleeves end above the elbows, so the forearms and hands are bare and white; one flat gray wool cap #6E6A63 on top of the head, above the eyes; a few small round silver pins #C9CDD2 in one neat row on the right side of the chest, each one a plain flat metal disc with nothing on it. The shirt has no letters, no numbers, no name and no embroidery anywhere. No trousers, no shoes, no gloves. The clothes never change his head or body shape.

NEIGHBOR_G2 — THE NEIGHBOR WHO SEES EVERYTHING: the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 and one short flat mouth #222222, mouth interior #252525 only while speaking), about 5% shorter than the hero; exactly ONE white #FFFFFF marker and nothing else worn or attached: one big white cylindrical hair roller sitting on the very top of the smooth bald head. Dry, curious, never impressed. Signature acting: stops walking, tilts the head, looks him up and down.

PRESENCE: in this clip — HERO_V1, NEIGHBOR_G2. Nobody else enters or leaves. No other character is visible; no unannounced extra and no second main hero.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): NEIGHBOR_G2 (voice NEIGHBOR_V1) — mature feminine mid-low register, warm but dry timbre, General American English, relaxed pace, short phrases that fall at the end. One-off episode role voice; identical in every clip. HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip.

SETTING / PROPS / CURRENT STATES: realistic dimensional 3D quiet residential street in winter: brick houses #8C5A44, bare trees, fresh snow #F2F6FA on the sidewalk, on the hedges and on the roof of the car, steady big slow snowflakes. The old green car is parked at the curb with its rear toward the camera, the trunk lid open. Props and states now: The car is a 1989 Mercedes-Benz E-Class W124 four-door sedan: upright boxy body, faded dark-green paint #2F4A3A with a few honest scratches and small rust spots on the wheel arches, wide rectangular headlights with orange corner indicators #E08A2E, upright chrome grille with a small standing star on the front edge of the hood, gray plastic lower side panels #5C5F60, silver hubcaps, square ribbed tail lights, with snow on the roof. On the front door nearest NEIGHBOR_G2 the lost mirror is replaced by one ordinary car side mirror of the same kind as the whole one, a rectangular dark green housing, held with gray tape; it does not move and nobody looks at it. HERO_V1 holds one thick dark-brown winter jacket #4A3529, folded, in both mitten hands above the open trunk; the trunk is empty and clean. NEIGHBOR_G2 has empty hands.

MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). Scene palette, locked exactly: snow #F2F6FA, brick #8C5A44, asphalt #4B4F55, car green #2F4A3A, jacket dark brown #4A3529, polo navy #34466B, winter sky #C6D2DC. Lighting: soft overcast winter daylight #DCE6EE from above, low contrast, cool-neutral white balance, bright snow bounce. Keep white balance, exposure, contrast, shadow density, highlight warmth and saturation identical from the first to the last frame of this clip and consistent with adjoining clips in the same location. Neutral gray shading and mild reflected scene color on the white bodies is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft shadow, never gray or tinted.

SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: Medium-wide shot at eye level from behind the car. HERO_V1 stands at the open trunk with the folded jacket in both hands, in short sleeves in the falling snow; NEIGHBOR_G2 stands on the sidewalk and looks at him. ON SCREEN: the open trunk and HERO_V1 on the left of the screen, NEIGHBOR_G2 on the right of the screen. CAMERA AXIS LOCK: every shot is filmed from this same side, behind the car.

NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. Nobody is ever hurt. BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back of the head; only the approved marker, or the outfit written in this prompt, may be visible from behind. Follow the turnaround sheet saved with each character.

TIMED SHOTS (exactly 10.0 seconds in total): SHOT 1 (0.0-4.0s) — MEDIUM-WIDE: HERO_V1 lays the jacket into the trunk as gently as a sleeping baby and pats it twice; snowflakes land on his bare forearms; NEIGHBOR_G2 tilts her head and asks. Visible: HERO_V1, NEIGHBOR_G2, the trunk. SHOT 2 (4.0-7.0s) — MEDIUM on HERO_V1 from the same side: he closes the trunk with one solid thud, turns to her, puts his chest out and points at the white star with his right mitten hand. Visible: HERO_V1. SHOT 3 (7.0-10.0s) — MEDIUM-WIDE from the same side: he stays in his proud pose, trembling a little, while a small round heap of snow grows on his cap; NEIGHBOR_G2 looks at the heap, then at him. Visible: HERO_V1, NEIGHBOR_G2, the car.

EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth shapes on anyone): 2.5-3.7s | NEIGHBOR_G2 (voice NEIGHBOR_G2) | honestly worried | "Aren't you cold?" 5.0-6.9s | HERO_V1 (voice HERO_V1) | proud, shivering, completely serious | "The jacket covers the star." SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. Nobody speaks before the first line, between the lines or after the last line; no other words are added.

FINAL FRAME OF THIS CLIP: Medium-wide: HERO_V1 on the left of the screen beside the closed trunk, chest out, one mitten hand on the star, a little heap of snow on his cap; NEIGHBOR_G2 on the right of the screen looking at him in silence. End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.

NEXT CLIP (Clip 4) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last image): a sunny spring street: a close view of HERO_V1's chest as his mitten hand presses a sixth small silver pin into the row beside the white star, the polished green car behind him.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!
```

### CLIP 3 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

```
16:9 cinematic still, a frozen instant before any motion, a residential street in falling snow, seen from behind a parked photorealistic 1989 Mercedes-Benz W124 sedan, faded dark green #2F4A3A, trunk open, the side mirror of its right front door, a rectangular dark green housing, held on with gray tape. Left, at the trunk: HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two mitten hands, short legs, tiny #222222 oval eyes and flat #222222 mouth, in a faded navy polo shirt #34466B with a white star on the chest, a gray flat cap and a few small silver pins), bare forearms, gently lowering a folded brown jacket #4A3529 into the trunk. Right, on the snowy sidewalk: NEIGHBOR_G2, a pure-white #FFFFFF soft-3D figure with ONE white hair roller on top of the bald head, watching him. Overcast winter light #DCE6EE. No text or watermarks. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)
```

### CLIP 4 OF 57 — VIDEO PROMPT (00:30–00:40)

Старата E-Class (W124). Закача шеста значка, обляга се на колата и чака възхищение. Съседката гледа покрай него, към колелото на детето. Чувство: неудобство.

```
Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FACE AND BODY RULE, the most important rule of this clip: every character is a smooth white toy-like figure, exactly as on the saved character pictures, never a real person. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the head are one smooth empty curve. One single material, pure white #FFFFFF: no skin color, no wrinkles, no hair, no separate fingers. Guests wear only their one approved marker; HERO_V1 wears only what this prompt says. A closer view shows exactly the same simple face, only bigger, with no new detail.

HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, step or rim at the wrist and no change of thickness there. No cuffs, no long sleeves, no bracelets, nothing worn on the hands; 'mitten hand' describes only the simple rounded outline.

NAMES LOCK: names such as HERO_V1, GIVER_G1 or KID_G3 are only labels in this text; they are never written, printed or shown anywhere in the picture. No readable words, no model lettering and a blank license plate.

EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the smooth white head, the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every feeling is shown only with the tilt of the head, the shape of the mouth and the hands.

CAR REALISM LOCK: the car is a photorealistic, physically accurate 3D car with real paint, glass, rubber and chrome, exactly the model on the attached picture, with the same body shape, lights, grille, wheels and color in every shot. Only the people are toy-like. The car never changes its shape, color or number of doors and never turns into another model. The steering wheel always faces the driver: from the front, through the windshield, only its plain back is visible, never its center pad or star.

Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. No narrator, background music, invented sound effects, subtitles, speech bubbles, watermarks or written labels. The only emblem in the picture is the simple three-pointed star on the car and on the hero's things. SOUND, only quiet natural sounds of the scene: one tiny click of the pin, a bicycle bell once, light street birds. LIGHT, must match the starting frame in every shot: warm spring sunlight #FFF0CF from the upper right, medium contrast, crisp small highlights on the chrome, neutral-warm white balance.

ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

STORY POSITION: Clip 4 of 57, timeline 00:30-00:40 of the 570-second story "What If You Had Every Mercedes". Story so far: Spring. He is so sure that everybody admires his car that he takes a compliment meant for something else. State carried in: his jacket stays in the trunk, and today he adds a sixth pin to his row. KID_G3 is the grandchild of NEIGHBOR_G2.

MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, two naturally attached slim white arms ending in simple white mitten hands, and two short white legs with rounded feet. The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, no hair and no ears. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make him colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the SAME uniformly pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white distinctive feature. Render environments as richly textured dimensional cinematic 3D.

HERO_V1 — THE WHITE HERO, the only main protagonist: smooth opaque #FFFFFF body; large almost circular separate head (about half of total figure height); small tapered torso; exactly two narrow arms with soft rounded mitten hands attached at the upper torso; two short sturdy rounded legs with small flat feet, always bare and white; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth #222222 on the head only (optional mouth interior #252525 during speech). In this film he is hugely self-confident, a proud fan of the star on the car, completely sure that everybody admires him, and he never notices that he is wrong. Signature acting: lifts the chin, puts the chest out so the star can be seen, pauses before speaking, answers with total deadpan confidence. OUTFIT NOW, approved by the user for this car only: one faded navy-blue polo shirt #34466B with a small turned-down collar and two buttons, one white three-pointed star in a ring on the left side of the chest; the short sleeves end above the elbows, so the forearms and hands are bare and white; one flat gray wool cap #6E6A63 on top of the head, above the eyes; six small round silver pins #C9CDD2 in one neat row on the right side of the chest, each one a plain flat metal disc with nothing on it. The shirt has no letters, no numbers, no name and no embroidery anywhere. No trousers, no shoes, no gloves. The clothes never change his head or body shape.

NEIGHBOR_G2 — THE NEIGHBOR WHO SEES EVERYTHING: the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 and one short flat mouth #222222, mouth interior #252525 only while speaking), about 5% shorter than the hero; exactly ONE white #FFFFFF marker and nothing else worn or attached: one big white cylindrical hair roller sitting on the very top of the smooth bald head. Dry, curious, never impressed. Signature acting: stops walking, tilts the head, looks him up and down.

KID_G3 — THE NEIGHBOR'S SIX-YEAR-OLD GRANDCHILD: the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 and one short flat mouth #222222, mouth interior #252525 only while speaking), a child, about 60% of the hero's height; exactly ONE white #FFFFFF marker and nothing else worn or attached: one white cap with a small white propeller on top. Honest, calm, says exactly what is true. Signature acting: big still eyes, short questions, legs that do not reach the floor.

PRESENCE: in this clip — HERO_V1, NEIGHBOR_G2, KID_G3. Nobody else enters or leaves. No other character is visible; no unannounced extra and no second main hero.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): NEIGHBOR_G2 (voice NEIGHBOR_V1) — mature feminine mid-low register, warm but dry timbre, General American English, relaxed pace, short phrases that fall at the end. One-off episode role voice; identical in every clip. HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip.

SETTING / PROPS / CURRENT STATES: realistic dimensional 3D quiet residential street on a sunny spring day: brick houses #A65A3C, green hedges #4F7A45, a clean sidewalk #B9B4AA. The old green car is parked at the curb, polished, its left side along the sidewalk. Props and states now: The car is a 1989 Mercedes-Benz E-Class W124 four-door sedan: upright boxy body, faded dark-green paint #2F4A3A with a few honest scratches and small rust spots on the wheel arches, wide rectangular headlights with orange corner indicators #E08A2E, upright chrome grille with a small standing star on the front edge of the hood, gray plastic lower side panels #5C5F60, silver hubcaps, square ribbed tail lights, freshly polished; the lost mirror on the far side, seen on the left of the screen next to HERO_V1's head, is replaced by one ordinary car side mirror of the same kind as the whole one, a rectangular dark green housing, held with gray tape; the near black mirror is whole. HERO_V1 presses the sixth pin to his chest with his right mitten hand; his left hand is empty. KID_G3 sits on a small shiny red bicycle #D8322B, both hands on the handlebar. NEIGHBOR_G2 has empty hands.

MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). Scene palette, locked exactly: brick #A65A3C, hedge #4F7A45, sidewalk #B9B4AA, asphalt #55595F, car green #2F4A3A, polo navy #34466B, bicycle red #D8322B, sky #BBD9EC. Lighting: warm spring sunlight #FFF0CF from the upper right, medium contrast, crisp small highlights on the chrome, neutral-warm white balance. Keep white balance, exposure, contrast, shadow density, highlight warmth and saturation identical from the first to the last frame of this clip and consistent with adjoining clips in the same location. Neutral gray shading and mild reflected scene color on the white bodies is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft shadow, never gray or tinted.

SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: Close view of HERO_V1's chest and lower face at the side of the car, his right mitten hand at the sixth pin. He stands on the sidewalk with his back to the car; NEIGHBOR_G2 is a few steps away on the sidewalk facing him; KID_G3 with the bicycle is on the sidewalk behind HERO_V1's side of the car, outside this first view. ON SCREEN: HERO_V1 at screen-center; in the wider shots HERO_V1 is on the left of the screen, KID_G3 with the bicycle is farther back on the far left edge, and NEIGHBOR_G2 is on the right of the screen. CAMERA AXIS LOCK: every shot is filmed from this same sidewalk side.

NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. Nobody is ever hurt. BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back of the head; only the approved marker, or the outfit written in this prompt, may be visible from behind. Follow the turnaround sheet saved with each character.

TIMED SHOTS (exactly 10.0 seconds in total): SHOT 1 (0.0-3.0s) — CLOSE-UP, slow tilt up from the six pins to his satisfied face: he presses the last pin in with one click and nods to himself. Visible: HERO_V1. SHOT 2 (3.0-7.2s) — MEDIUM TWO-SHOT from the sidewalk side: NEIGHBOR_G2 stops, delighted, looking just past him; HERO_V1 leans one elbow on the hood, crosses his short legs and thanks her like a film star. Visible: HERO_V1, NEIGHBOR_G2, the car. SHOT 3 (7.2-10.0s) — WIDER from the same side: NEIGHBOR_G2 points past him; now we see KID_G3 behind him on the small red bicycle, ringing the bell once. HERO_V1 turns his giant head slowly to the bicycle and his elbow slips off the hood. Visible: HERO_V1, NEIGHBOR_G2, KID_G3, the bicycle.

EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth shapes on anyone): 3.4-4.9s | NEIGHBOR_G2 (voice NEIGHBOR_G2) | delighted, warm | "What a beautiful ride!" 5.5-7.0s | HERO_V1 (voice HERO_V1) | smooth, modest like a star | "I know. Thank you." 7.6-8.9s | NEIGHBOR_G2 (voice NEIGHBOR_G2) | kind, dry | "I meant the bicycle." SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. Nobody speaks before the first line, between the lines or after the last line; no other words are added.

FINAL FRAME OF THIS CLIP: Wider shot: NEIGHBOR_G2 on the right of the screen still pointing, KID_G3 on the shiny red bicycle at the left edge, HERO_V1 between them, his elbow off the hood, staring at the bicycle. End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.

NEXT CLIP (Clip 5) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last image): inside the moving old car: KID_G3 buckled in the back seat looking forward between the front seats, HERO_V1 at the wheel in his cap, both seen from the passenger end of the dashboard.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!
```

### CLIP 4 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

```
16:9 cinematic still, a frozen instant before any motion, close view on a sunny residential street #FFF0CF: the chest and face of HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two mitten hands, short legs, tiny #222222 oval eyes and flat #222222 mouth, in a faded navy polo shirt #34466B with a white star on the chest, a gray flat cap and six small silver pins), pressing the sixth pin into the row with his right mitten hand, chin lifted, very satisfied. Right behind him, slightly soft, the polished photorealistic 1989 Mercedes-Benz W124 sedan, dark green #2F4A3A, chrome grille with the small standing star, its far side mirror, a rectangular dark green housing, held on with gray tape. Brick houses and green hedges far behind. No other people. No text or watermarks. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)
```

### CLIP 5 OF 57 — VIDEO PROMPT (00:40–00:50)

Старата E-Class (W124). Детето е вътре и пита, героят върти ръчката на прозореца. Отдолу краката им тичат по асфалта. Чувство: смях.

```
Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FACE AND BODY RULE, the most important rule of this clip: every character is a smooth white toy-like figure, exactly as on the saved character pictures, never a real person. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the head are one smooth empty curve. One single material, pure white #FFFFFF: no skin color, no wrinkles, no hair, no separate fingers. Guests wear only their one approved marker; HERO_V1 wears only what this prompt says. A closer view shows exactly the same simple face, only bigger, with no new detail.

HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, step or rim at the wrist and no change of thickness there. No cuffs, no long sleeves, no bracelets, nothing worn on the hands; 'mitten hand' describes only the simple rounded outline.

NAMES LOCK: names such as HERO_V1, GIVER_G1 or KID_G3 are only labels in this text; they are never written, printed or shown anywhere in the picture. No readable words, no model lettering and a blank license plate.

EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the smooth white head, the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every feeling is shown only with the tilt of the head, the shape of the mouth and the hands.

CAR REALISM LOCK: the car is a photorealistic, physically accurate 3D car with real paint, glass, rubber and chrome, exactly the model on the attached picture, with the same body shape, lights, grille, wheels and color in every shot. Only the people are toy-like. The car never changes its shape, color or number of doors and never turns into another model. The steering wheel always faces the driver: from the front, through the windshield, only its plain back is visible, never its center pad or star.

Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with 4 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. No narrator, background music, invented sound effects, subtitles, speech bubbles, watermarks or written labels. The only emblem in the picture is the simple three-pointed star on the car and on the hero's things. SOUND, only quiet natural sounds of the scene: a calm old engine, the squeak of the window crank, small quick footsteps on asphalt. LIGHT, must match the starting frame in every shot: warm daylight #FFF0CF through the windows from the left, soft interior shadow, medium contrast, neutral-warm white balance.

ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

STORY POSITION: Clip 5 of 57, timeline 00:40-00:50 of the 570-second story "What If You Had Every Mercedes". Story so far: He drives KID_G3 around the block at walking speed, on an empty quiet street. The child asks two honest questions about the car. State carried in: he believes that everything old is better.

MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, two naturally attached slim white arms ending in simple white mitten hands, and two short white legs with rounded feet. The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, no hair and no ears. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make him colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the SAME uniformly pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white distinctive feature. Render environments as richly textured dimensional cinematic 3D.

HERO_V1 — THE WHITE HERO, the only main protagonist: smooth opaque #FFFFFF body; large almost circular separate head (about half of total figure height); small tapered torso; exactly two narrow arms with soft rounded mitten hands attached at the upper torso; two short sturdy rounded legs with small flat feet, always bare and white; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth #222222 on the head only (optional mouth interior #252525 during speech). In this film he is hugely self-confident, a proud fan of the star on the car, completely sure that everybody admires him, and he never notices that he is wrong. Signature acting: lifts the chin, puts the chest out so the star can be seen, pauses before speaking, answers with total deadpan confidence. OUTFIT NOW, approved by the user for this car only: one faded navy-blue polo shirt #34466B with a small turned-down collar and two buttons, one white three-pointed star in a ring on the left side of the chest; the short sleeves end above the elbows, so the forearms and hands are bare and white; one flat gray wool cap #6E6A63 on top of the head, above the eyes; six small round silver pins #C9CDD2 in one neat row on the right side of the chest, each one a plain flat metal disc with nothing on it. The shirt has no letters, no numbers, no name and no embroidery anywhere. No trousers, no shoes, no gloves. The clothes never change his head or body shape.

KID_G3 — THE NEIGHBOR'S SIX-YEAR-OLD GRANDCHILD: the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 and one short flat mouth #222222, mouth interior #252525 only while speaking), a child, about 60% of the hero's height; exactly ONE white #FFFFFF marker and nothing else worn or attached: one white cap with a small white propeller on top. Honest, calm, says exactly what is true. Signature acting: big still eyes, short questions, legs that do not reach the floor.

PRESENCE: in this clip — HERO_V1, KID_G3. Nobody else enters or leaves. No other character is visible; no unannounced extra and no second main hero.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): KID_G3 (voice KID_V1) — a six-year-old child, light bright high register, clear small timbre, General American English, simple even pace, sincere and serious. One-off episode role voice; identical in every clip. HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip.

SETTING / PROPS / CURRENT STATES: inside the same old green car, realistic dimensional 3D: beige fabric seats #B8A888, a wide simple dashboard with a strip of real wood #7A4E2D, round gauges, an old cassette radio with two knobs, a big black steering wheel with a star in the middle, a window crank handle on the driver's door. In front of the driver's seat the floor is missing: one large rounded hole shows the gray asphalt of the road right below. The quiet sunny street moves slowly past the windows, at walking speed. Props and states now: This is the inside of the same 1989 dark-green Mercedes-Benz W124 sedan. HERO_V1 sits in the driver's seat, right mitten hand on the steering wheel, left hand resting on the window crank of his door; his two short white legs go down through the hole in the floor. KID_G3 sits in the middle of the back seat in a child seat, wearing a fastened gray seat belt, both hands on the belt, both feet pulled up. The car rolls slowly and safely; no other traffic.

MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). Scene palette, locked exactly: seats #B8A888, wood #7A4E2D, dashboard #2C2D2F, asphalt #6A6E73, street green #6E9A5E, polo navy #34466B, daylight #FFF0CF. Lighting: warm daylight #FFF0CF through the windows from the left, soft interior shadow, medium contrast, neutral-warm white balance. Keep white balance, exposure, contrast, shadow density, highlight warmth and saturation identical from the first to the last frame of this clip and consistent with adjoining clips in the same location. Neutral gray shading and mild reflected scene color on the white bodies is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft shadow, never gray or tinted.

SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: Medium two-shot from the passenger end of the dashboard, camera looking back into the car. HERO_V1 is at the wheel in the foreground, facing forward, toward the camera side, with a proud calm face; KID_G3 is in the middle of the back seat, seen between the two front seats, looking forward at the dashboard. ON SCREEN: HERO_V1 on the right of the screen, KID_G3 on the left of the screen, farther back. CAMERA AXIS LOCK: every shot is filmed from this same passenger end of the dashboard.

NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. Nobody is ever hurt. BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back of the head; only the approved marker, or the outfit written in this prompt, may be visible from behind. Follow the turnaround sheet saved with each character.

TIMED SHOTS (exactly 10.0 seconds in total): SHOT 1 (0.0-2.7s) — MEDIUM TWO-SHOT: KID_G3 looks over the whole dashboard and asks; HERO_V1 keeps his eyes on the road. Visible: HERO_V1, KID_G3. SHOT 2 (2.7-5.0s) — CLOSE-UP from the same side on HERO_V1's left mitten hand turning the window crank and on his pleased face as the window goes down in three little jerks. Visible: HERO_V1. SHOT 3 (5.0-7.4s) — LOW CLOSE-UP inside the footwell: through the rounded hole in the floor the gray asphalt slides past, and HERO_V1's two short white legs trot along on the road. KID_G3's voice comes from the back seat. Visible: HERO_V1's legs, the hole. SHOT 4 (7.4-10.0s) — MEDIUM TWO-SHOT as in the first shot: HERO_V1 answers with a perfectly calm face while his whole body bobs with his steps; KID_G3 slowly pulls the seat belt tighter. Visible: HERO_V1, KID_G3.

EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth shapes on anyone): 0.5-2.0s | KID_G3 (voice KID_G3) | curious, serious | "Does it have Bluetooth?" 3.0-4.2s | HERO_V1 (voice HERO_V1) | very proud | "It has windows." 5.3-6.7s | KID_G3 (voice KID_G3) | careful, off screen | "Does it have a floor?" 7.8-9.0s | HERO_V1 (voice HERO_V1) | calm, final | "It has character." SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. Nobody speaks before the first line, between the lines or after the last line; no other words are added.

FINAL FRAME OF THIS CLIP: Medium two-shot: HERO_V1 on the right of the screen at the wheel, proud and bobbing slightly, KID_G3 on the left in the back seat holding the seat belt with both hands, eyes on the floor. End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.

NEXT CLIP (Clip 6) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last image): a small brown and orange kitchen from 1989 in the morning sun: HERO_V1 stands at the counter holding a plate in front of an old chrome toaster with a small star, KID_G3 waiting at the table.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!
```

### CLIP 5 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

```
16:9 cinematic still, a frozen instant before any motion, inside a photorealistic 1989 Mercedes-Benz W124 sedan, camera at the passenger end of the dashboard looking back: beige fabric seats #B8A888, big black steering wheel with a star, a window crank on the driver's door. Right, driving: HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two mitten hands, short legs, tiny #222222 oval eyes and flat #222222 mouth, in a faded navy polo shirt #34466B with a white star on the chest, a gray flat cap and six small silver pins), looking forward, proud. Left, farther back in the rear seat: KID_G3, a small pure-white #FFFFFF soft-3D child with ONE white propeller cap, belted in a child seat, looking at the dashboard. A sunny green street outside. No text or watermarks. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)
```

### CLIP 6 OF 57 — VIDEO PROMPT (00:50–01:00)

Старата E-Class (W124). Кухнята му е от 1989 г.: телефон с кабел, дебел телевизор. Тостерът изстрелва черна филийка с отпечатана звезда. Чувство: смях.

```
Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FACE AND BODY RULE, the most important rule of this clip: every character is a smooth white toy-like figure, exactly as on the saved character pictures, never a real person. Between the eyes and the mouth the surface is smooth and empty like an egg; the sides of the head are one smooth empty curve. One single material, pure white #FFFFFF: no skin color, no wrinkles, no hair, no separate fingers. Guests wear only their one approved marker; HERO_V1 wears only what this prompt says. A closer view shows exactly the same simple face, only bigger, with no new detail.

HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, ring, seam, fold, step or rim at the wrist and no change of thickness there. No cuffs, no long sleeves, no bracelets, nothing worn on the hands; 'mitten hand' describes only the simple rounded outline.

NAMES LOCK: names such as HERO_V1, GIVER_G1 or KID_G3 are only labels in this text; they are never written, printed or shown anywhere in the picture. No readable words, no model lettering and a blank license plate.

EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the smooth white head, the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every feeling is shown only with the tilt of the head, the shape of the mouth and the hands.

Create an EXACTLY 10-second smooth horizontal 16:9 cinematic 3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words. No narrator, background music, invented sound effects, subtitles, speech bubbles, watermarks or written labels. The only emblem in the picture is the simple three-pointed star on the car and on the hero's things. SOUND, only quiet natural sounds of the scene: a loud slow ticking of the toaster, one strong metal spring, the toast landing on the plate. LIGHT, must match the starting frame in every shot: warm morning sun #FFE3B0 from a window on the left, soft shadows, medium contrast, warm-neutral white balance.

ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

STORY POSITION: Clip 6 of 57, timeline 00:50-01:00 of the 570-second story "What If You Had Every Mercedes". Story so far: At his home everything is as old as the car, and he is just as proud of it. State carried in: after the drive KID_G3 is his guest for breakfast and is already careful with everything he owns.

MANDATORY CHARACTER / REFERENCE LOCK: Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Create the SAME minimalist adorable soft-3D humanoid: enormous rounded white head, small narrow white torso, two naturally attached slim white arms ending in simple white mitten hands, and two short white legs with rounded feet. The perfectly smooth opaque matte/satin body material is #FFFFFF on every surface. The face has exactly two spaced tiny dark charcoal oval eyes #222222 and one short, flat dark horizontal mouth #222222; no nose, no hair and no ears. Match the photograph's proportions, calm face and high-quality soft cinematic rendering; do not make him colorful, pink, beige, gray, 2D, anime-like, armless, faceless, human-skinned or a glass figurine. All guests are the SAME uniformly pure-white species, each with exactly ONE individually identified, permanently consistent white-on-white distinctive feature. Render environments as richly textured dimensional cinematic 3D.

HERO_V1 — THE WHITE HERO, the only main protagonist: smooth opaque #FFFFFF body; large almost circular separate head (about half of total figure height); small tapered torso; exactly two narrow arms with soft rounded mitten hands attached at the upper torso; two short sturdy rounded legs with small flat feet, always bare and white; two small spaced oval eyes #222222 and one tiny centered flat horizontal mouth #222222 on the head only (optional mouth interior #252525 during speech). In this film he is hugely self-confident, a proud fan of the star on the car, completely sure that everybody admires him, and he never notices that he is wrong. Signature acting: lifts the chin, puts the chest out so the star can be seen, pauses before speaking, answers with total deadpan confidence. OUTFIT NOW, approved by the user for this car only: one faded navy-blue polo shirt #34466B with a small turned-down collar and two buttons, one white three-pointed star in a ring on the left side of the chest; the short sleeves end above the elbows, so the forearms and hands are bare and white; one flat gray wool cap #6E6A63 on top of the head, above the eyes; six small round silver pins #C9CDD2 in one neat row on the right side of the chest, each one a plain flat metal disc with nothing on it. The shirt has no letters, no numbers, no name and no embroidery anywhere. No trousers, no shoes, no gloves. The clothes never change his head or body shape.

KID_G3 — THE NEIGHBOR'S SIX-YEAR-OLD GRANDCHILD: the SAME pure-white species and proportions as HERO_V1 (enormous round #FFFFFF head about half of figure height, small narrow torso, two slim attached arms with mitten hands, two short legs with rounded feet, two tiny oval eyes #222222 and one short flat mouth #222222, mouth interior #252525 only while speaking), a child, about 60% of the hero's height; exactly ONE white #FFFFFF marker and nothing else worn or attached: one white cap with a small white propeller on top. Honest, calm, says exactly what is true. Signature acting: big still eyes, short questions, legs that do not reach the floor.

PRESENCE: in this clip — HERO_V1, KID_G3. Nobody else enters or leaves. No other character is visible; no unannounced extra and no second main hero.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 (WHITE HERO) — young-adult masculine mid-range/soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and grounded sincere endings; friendly, subtly awkward and emotionally expressive without cartoon shouting. Same exact voice, accent, pitch impression, resonance, articulation and speaking manner in every clip. KID_G3 (voice KID_V1) — a six-year-old child, light bright high register, clear small timbre, General American English, simple even pace, sincere and serious. One-off episode role voice; identical in every clip.

SETTING / PROPS / CURRENT STATES: realistic dimensional 3D small kitchen where everything is from 1989: brown and orange wall tiles #B8683A and #6B4A33, a wood-look counter #8A5E3B, a cream wall telephone #E6DCC3 with a long curly cord, a heavy boxy television #2B2622 with a round dial, an old chrome two-slot toaster #C9CDD2 on the counter with a small star on its side, a wooden table with two chairs. Props and states now: HERO_V1 stands on one low wooden step stool at the counter, because he is short, and holds one empty cream plate #F4EFE4 in both mitten hands in front of the toaster. One slice of bread is inside the toaster; a thin line of gray smoke rises from it. KID_G3 sits on a chair at the wooden table, both hands on the table, an empty plate in front. There is exactly one slice of toast in the whole clip.

MANDATORY COLOR / LIGHTING LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (optional mouth interior during speech #252525). Scene palette, locked exactly: tiles #B8683A and #6B4A33, counter #8A5E3B, telephone #E6DCC3, television #2B2622, chrome #C9CDD2, toast black #1D1A18, plate #F4EFE4, polo navy #34466B. Lighting: warm morning sun #FFE3B0 from a window on the left, soft shadows, medium contrast, warm-neutral white balance. Keep white balance, exposure, contrast, shadow density, highlight warmth and saturation identical from the first to the last frame of this clip and consistent with adjoining clips in the same location. Neutral gray shading and mild reflected scene color on the white bodies is lighting only, never a recolor. No auto-beautification, no regrading, no tinted body bases, no glossy plastic or glass look, no 2D painted style. Keep white markers readable through relief, silhouette and soft shadow, never gray or tinted.

SPATIAL STAGING / NO-MORPHING BLOCK AT 0.0s: Medium-wide shot at counter height. HERO_V1 stands on the low step stool at the counter facing the old toaster, plate ready, in the pose of a goalkeeper; KID_G3 sits at the table and watches the smoke. ON SCREEN: KID_G3 at the table on the left of the screen, HERO_V1 and the toaster on the right of the screen, the telephone with the curly cord on the wall between them. CAMERA AXIS LOCK: every shot is filmed from this same side of the room.

NO-MORPHING RULES: every character stays a separate solid non-intersecting body volume with independently attached limbs and a stable identity. No fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearing or teleporting characters, extra arms or floating hands. Camera cuts never relocate or erase offscreen characters; they stay where last established until explicitly moved. Every shot's ending positions and prop ownership are the next shot's opening state. A prop stays in the identified hand or a clear resting place until a visible transfer. Nobody is ever hurt. BACK VIEW RULE: seen from behind, every character has a completely smooth plain white back of the head and one smooth simplified back flowing straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back of the head; only the approved marker, or the outfit written in this prompt, may be visible from behind. Follow the turnaround sheet saved with each character.

TIMED SHOTS (exactly 10.0 seconds in total): SHOT 1 (0.0-2.6s) — MEDIUM-WIDE: the toaster ticks loudly; HERO_V1 bends his short knees and holds the plate ready; KID_G3 leans back a little. Visible: HERO_V1, KID_G3, the toaster. SHOT 2 (2.6-4.8s) — CLOSE-UP from the same side: the spring fires, one black slice of toast flies up, turns once in the air and shows a clear pale star in the middle; it lands on the plate. Visible: the toaster, the toast, HERO_V1's hands with the plate. SHOT 3 (4.8-10.0s) — MEDIUM TWO-SHOT from the same side: HERO_V1 has already stepped down from the stool, stands on the floor beside the table and shows the smoking black toast to KID_G3 like a work of art; KID_G3 looks at the toast, then straight at him, and answers. Visible: HERO_V1, KID_G3, the toast.

EXACT SPOKEN DIALOGUE (local timestamps; natural pace, accurate synchronized 3D mouth shapes; a speaker's mouth closes when the line ends; mouth movement belongs only to the correct visible speaker, an offscreen voice produces no mouth shapes on anyone): 5.2-7.4s | HERO_V1 (voice HERO_V1) | moved, full of love | "Nobody makes toast like this anymore." 8.2-9.1s | KID_G3 (voice KID_G3) | quiet, relieved | "Thank God." SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. Nobody speaks before the first line, between the lines or after the last line; no other words are added.

FINAL FRAME OF THIS CLIP: Medium two-shot: HERO_V1 on the right of the screen holding the plate with the black toast and its pale star, proud; KID_G3 on the left at the table, hands flat, looking at him without blinking. End on a readable composition held for about half a second; no dissolve, obscuring flash or motion-blurred last frame.

NEXT CLIP (Clip 7) — INDEPENDENT STARTING-FRAME SPECIFICATION (a freshly composed opening, not a copy of this clip's last image): a quiet evening inside the same old green car: HERO_V1's bare mitten hand strokes the wooden dashboard beside the round odometer, KID_G3 leaning in beside him.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!
```

### CLIP 6 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

```
16:9 cinematic still, a frozen instant before any motion, a small 1989 kitchen in warm morning sun #FFE3B0: brown and orange tiles #B8683A, a cream wall telephone with a curly cord, a boxy old television. Right, at the counter: HERO_V1, identical to the attached IMG_1611 reference (giant round white #FFFFFF head, small white torso, two mitten hands, short legs, tiny #222222 oval eyes and flat #222222 mouth, in a faded navy polo shirt #34466B with a white star on the chest, a gray flat cap and six small silver pins), standing on one low wooden step stool, knees bent, holding an empty plate ready in front of an old chrome toaster with a small star and a thin line of smoke. Left, at a wooden table: KID_G3, a small pure-white #FFFFFF soft-3D child with ONE white propeller cap, leaning back. No text or watermarks. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)
```

## Планът на 57-те клипа

| Клип | Време | Кола | Какво става |
| --- | --- | --- | --- |
| 1 | 00:00 | Начало | Героят говори право към зрителя от шофьорското място. Той не мърда от мястото си, а около него се сменя само салонът: S-Class, GLE, A-Class, 300 SL, C63, G-Class, E-Class 212 и пак S-Class. |
| 2 | 00:10 | Старата E-Class (W124) | Дворът с подаръка. Героят е със закрити очи пред старата E-Class с огромна червена панделка. Панделката пада, а с нея и едното огледало. |
| 3 | 00:20 | Старата E-Class (W124) | Вали сняг. Сваля якето, сгъва го грижливо в багажника и остава по тениска. Трепери гордо. |
| 4 | 00:30 | Старата E-Class (W124) | Закача шеста значка, обляга се на колата и чака възхищение. Съседката гледа покрай него, към колелото на детето. |
| 5 | 00:40 | Старата E-Class (W124) | Детето е вътре и пита, героят върти ръчката на прозореца. Отдолу краката им тичат по асфалта. |
| 6 | 00:50 | Старата E-Class (W124) | Кухнята му е от 1989 г.: телефон с кабел, дебел телевизор. Тостерът изстрелва черна филийка с отпечатана звезда. |
| 7 | 01:00 | Старата E-Class (W124) | Вечер. Километражът се превърта и той гали таблото. Червена панделка пада пред очите му. |
| 8 | 01:10 | A-Class | Същият двор, същата панделка, нова малка кола. Той чука по нея с кокалче и се мръщи, докато не вижда звездата. |
| 9 | 01:20 | A-Class | Якето не се събира в малкия багажник и той го натиска с крак. От тениската му виси цената. |
| 10 | 01:30 | A-Class | Три места, един и същ разговор: асансьор, зъболекар, опашка. Ключът винаги е на показ. |
| 11 | 01:40 | A-Class | Вечеря на свещ: сухи нудъли за него, а на челното място ключът лежи върху чиния. |
| 12 | 01:50 | A-Class | Остър завой. Даващият чете папката на предната седалка, а героят се накланя с цялата си огромна глава. |
| 13 | 02:00 | A-Class | Календарът с вноските стига до тавана. Той зачерква една с много любов. Панделката пада пред очите му. |
| 14 | 02:10 | C63 AMG | Дворът. Той държи ключа високо, за да го видят всички. Пали, ревът сам издухва панделката и папийонката се завърта. |
| 15 | 02:20 | C63 AMG | Шест без две сутринта, тъмно. Прозорците светват един след друг, а той маха на публиката си. |
| 16 | 02:30 | C63 AMG | Връща се след дванайсет секунди с един кроасан. Следите от гуми свързват двете врати. |
| 17 | 02:40 | C63 AMG | Лепи значка AMG на тостера, на пазарската количка и на проходилката на съседката. |
| 18 | 02:50 | C63 AMG | Под капака блести подписана табелка. Той я гледа като снимка на любим човек. |
| 19 | 03:00 | C63 AMG | Нощ. В леглото е твърде тихо, затова сяда в колата и пали. Цялата улица стои по пижами. Панделката пада. |
| 20 | 03:10 | CLA (електрическата) | Дворът. Още е с шофьорските ръкавици и вика от предишната кола. Панделката пада, колата свети, но не се чува нищо. Той долепя глава до капака. |
| 21 | 03:20 | CLA (електрическата) | Колата се плъзга безшумно по улицата, а отвътре се чува мощно ръмжене. Детето бавно се навежда напред и го поглежда в устата. |
| 22 | 03:30 | CLA (електрическата) | Съседката изхвърля боклука. Той се появява зад кофата, зад храста и накрая зад входната ѝ врата, само за да си каже новината. |
| 23 | 03:40 | CLA (електрическата) | Зима, вътре в колата. Двамата са увити в одеяла и дъхът им се вижда, а батерията е почти пълна. |
| 24 | 03:50 | CLA (електрическата) | Зарядна станция. Той е със сгъваем стол, термос и снимка на кабела в рамка. Даващият чете от папката. |
| 25 | 04:00 | CLA (електрическата) | Нощ, улицата най-после е тиха. Детето е на прозореца по пижама и не може да заспи. Той сяда до него и съвсем тихо прави „врум“. Детето заспива. Панделката пада. |
| 26 | 04:10 | GLE | Дворът. Още държи кабела от предишната кола и търси къде да го включи. Панделката пада, вратата се отваря и вътре вече седи детето. |
| 27 | 04:20 | GLE | Нахлузва на детето тениска със звезда, същата като неговата. Детето държи пластмасов динозавър. |
| 28 | 04:30 | GLE | Детето е мъничка точка на огромната задна седалка. Училището се вижда през прозореца. |
| 29 | 04:40 | GLE | Двайсет еднакво големи джипа са заклещени пред училището, всеки с по едно дете. |
| 30 | 04:50 | GLE | Отваря багажника, за да прибере якето. Изсипва се лавина от трохи, обувки и играчки, а отгоре седи котка. |
| 31 | 05:00 | GLE | Детето му подава ръка пред училището. Той гледа ръката, после колата. Панделката пада, преди да избере. |
| 32 | 05:10 | G-Class | Дворът. Още е с детската раница на гърба. Вратата се хлопва като на сейф и той веднага се изпъчва. |
| 33 | 05:20 | G-Class | Черният джип минава величествено по гладка градска улица и спира пред кафене. |
| 34 | 05:30 | G-Class | Слага чиста кал с четчица, отстъпва като художник и добавя още една точка. |
| 35 | 05:40 | G-Class | Позира с крак на бордюра на велоалеята. Детето държи телефона, зад него чакат петима колоездачи. |
| 36 | 05:50 | G-Class | Интервю пред собствения му телефон, на фона на залепен плакат с планина. |
| 37 | 06:00 | G-Class | Нощ. Сам на огромната седалка, лицето му свети от телефона. Панделката пада върху екрана. |
| 38 | 06:10 | 300 SL Gullwing | Дворът. Още се снима. Панделката пада, двете врати се вдигат като крила и той вече е с костюм. |
| 39 | 06:20 | 300 SL Gullwing | Кара с пет километра в час по празна улица. Един охлюв е наравно с предната гума. |
| 40 | 06:30 | 300 SL Gullwing | Минава покрай съседката за четвърти път и всеки път ѝ кимва, все едно е за пръв. |
| 41 | 06:40 | 300 SL Gullwing | Кабинетът му е празен. В календара за всеки час пише само едно: разходка. |
| 42 | 06:50 | 300 SL Gullwing | Спира насред кръстовището, вдига и двете врати и слиза безкрайно бавно, като си оправя ръкавелите. Зад него всичко чака. |
| 43 | 07:00 | 300 SL Gullwing | Нощ, празна улица. Вдига вратите, но няма кой да гледа. Един прозорец свети. Панделката пада. |
| 44 | 07:10 | S-Class (най-новата) | Дворът. Той идва бавно, а решетката на новата кола светва. Сяда направо отзад. |
| 45 | 07:20 | S-Class (най-новата) | Четирийсет минути по-късно колата е на същото място, с листа по капака. Съседката чука на стъклото. |
| 46 | 07:30 | S-Class (най-новата) | Стои неподвижно пред вратата вкъщи, пред асансьора и накрая пред хладилника. Чака да му отворят. |
| 47 | 07:40 | S-Class (най-новата) | Говори важно по телефона пред всички и точно тогава телефонът му звъни. |
| 48 | 07:50 | S-Class (най-новата) | Детето тича с рисунка, а тъмното стъкло бавно се вдига пред лицето му. |
| 49 | 08:00 | S-Class (най-новата) | Нощ. Рисунката е под чистачката: двамата за ръка, без кола. На шофьорското място седи якето му с колан. Панделката пада. |
| 50 | 08:10 | E-Class 212 (комби) | Дворът. Панделката е на земята, а той се оглежда. Сивото комби е зад гърба му. |
| 51 | 08:20 | E-Class 212 (комби) | Жега. За пръв път вади якето от багажника, облича го и го закопчава до брадичката. Звездата изчезва. |
| 52 | 08:30 | E-Class 212 (комби) | Връща пазарска количка, а целият персонал на магазина се изправя мирно. Той им прави знак да не го правят. |
| 53 | 08:40 | E-Class 212 (комби) | Колелото, гардеробът на съседката и дори котката влизат вътре. Вратата се затваря леко, без звук. |
| 54 | 08:50 | E-Class 212 (комби) | Даващият чете последната страница на папката и за пръв път поглежда героя с уважение. |
| 55 | 09:00 | E-Class 212 (комби) | Комбито стои на едно място. Двамата вървят до училище за ръка, точно както на рисунката. |
| 56 | 09:10 | E-Class 212 (комби) | Залез, двамата седят на ръба на багажника. Той е спокоен. После тихо разкопчава якето с един сантиметър и звездата проблясва. Панделката пада. |
| 57 | 09:20 | Край | Дворът за последен път. Под платното има нещо ниско и широко, марката не се вижда. Героят вече тръгва и пресича пътя, без да даде мигач. |
