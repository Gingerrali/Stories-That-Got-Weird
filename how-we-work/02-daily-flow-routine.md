# Един ден във Google Flow

Безплатният акаунт във Flow дава **50 кредита на ден**, които се подновяват в 18:58 и не се трупат. Клип от 10 секунди на 360p струва 10 кредита, затова на ден стават **5 клипа (50 секунди)**.

## Подготовка (веднъж на видео)
1. Нов проект във Flow с името на видеото.
2. Героят и всеки гост се правят като **персонаж** (Add media → Create character):
   - образ: снимката на героя или картинка от Nano Banana 3 със снимката като образец;
   - име: ID-то от документа (HERO_V1, DETECTIVE_G7…);
   - **Body (тяло), задължително за всеки герой**, виж по-долу;
   - **глас от Flow**;
   - кратко описание на характера.
3. Гласовете в WW3: HERO_V1 = Achird, DETECTIVE_G7 = Algenib, ANCHOR_G1 = Charon, BOSS_G2 = Puck, CASHIER_G3 = Callirrhoe, SELLER_G4 = Algieba. Предвидени: TRAINER_G5 = Fenrir, GRANDPA_G6 = Enceladus, BUNKERBRO_G8 = Umbriel, PRODUCER_G9 = Zephyr, OFFICER_G10 = Kore. В Jason героят също е Achird.

## Всеки герой се прави с тяло (задължително от 23.12.2026)
Само със снимка отпред Flow си измисля гърба: така инфлуенсърът в WW3 получи опашка. Затова всеки нов герой, главен или гост, се прави с **двете** неща, преди да влезе в клип:

1. **Portrait:** образът отпред.
2. **Body:** отвори персонажа → **Create body** → Nano Banana 3 (0 кредита), с Portrait-а като образец. Един лист с четири изгледа: отпред, полупрофил, профил и гръб.

Образец за текста (сменя се само белегът):

> Character turnaround sheet of exactly the same character as the reference portrait. One row of four full-body standing views at the same height and scale, left to right: front, three-quarter, side profile, back. Same huge round head, same smooth matte #FFFFFF body and same proportions in every view, with only this one white marker: [MARKER, or "no marker"]. Relaxed neutral pose, arms at the sides, plain light-grey background, soft even light. The back is completely smooth: no tail, no bump, no seam, no folds, no extra limb, no face on the back of the head. No clothes other than the marker, no props, no text, no labels, no watermark.

3. **Проверка на листа:** четири изгледа, еднаква глава и тяло, белегът е на място, гърбът е гладък. Ако нещо не е наред, листът се прави пак (0 кредита).
4. Във всеки видео промпт има **BACK VIEW RULE** (текстът е `BACK_RULE` в `videos/WW3-Any-Minute/make_prompts.py`). В ново видео важи от клип 1.
5. Ако герой няма Body, клип с него не се пуска.

## Всеки ден
1. **Потребителят влиза сам** във Flow в браузъра на приложението.
2. Claude проверява акаунта и кредитите (кръгчето горе вдясно → кредити и кога се подновяват).
3. Claude пише промптовете за 5-те клипа на деня, пуска проверката и обновява документа.
4. **Начални кадри:** режим Image, **Nano Banana 3, x1** (0 кредита). Като съставки се добавят персонажите, които са в кадъра. От двата варианта се избира по-добрият.
   - Ако Flow върне „You've reached your usage limit“ (безплатните снимки свършват след около 16 на ден), кадрите се правят в **Gemini** (gemini.google.com → Create images, същият Nano Banana 3, снимката на героя като образец, 16:9). Потребителят ги прехвърля с десен бутон → Copy image.
5. **Клиповете:** режим Video → **Ingredients**, Omni 1.2 Flash, 16:9, **360p, 10 sec, x1**. Преди пускане да пише **„10 credits“**.
   - Съставки: началният кадър + персонажите в клипа (най-много 4 общо).
   - В полето се въвежда целият промпт от документа.
6. Потребителят сваля 5-те клипа: десен бутон → Download → Downloads.
7. Claude:
   - копира клиповете в `videos/<видео>/clips/clipN.mp4`, проверява копията и казва кога могат да се изтрият от Downloads;
   - пуска `tools/check_clips.py` за **всеки** клип (главно изискване от 24.12.2026): Whisper проверява дали репликите са дословни, ffmpeg прави контактните листове;
   - разглежда листовете: герои, белези, места, реквизит, текст в кадъра;
   - сглобява видеото до момента; при „актуализирай и качи“ то става `<видео>-FULL.mp4` и замества отделните клипове;
   - обновява таблицата на напредъка и дневника;
   - праща видеото и документа.
8. Потребителят изслушва гласовете. Ако някой се е сменил, накрая гласовете се уеднаквяват с `tools/voice-fix/`.

## Защо Ingredients, а не Frames
- **Frames** взима началния кадър като точен първи кадър, но не приема персонажите. Тогава гласовете се разминават от клип на клип.
- **Ingredients** взима персонажите с гласовете им, а кадърът служи само за образец. В WW3 гласовете останаха еднакви в 10 от 10 клипа (потребителят ги изслуша).
