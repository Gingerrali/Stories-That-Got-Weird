---
name: check-prompts
description: Check a Stories That Got Weird prompt document against the master prompt — counts, new angle per clip, all mandatory blocks, full voice profiles, verbatim dialogue, consistent characters and ON SCREEN seats. Use after writing or changing any prompts and before generating.
---

# Проверката

За всеки видео промпт в `.md` на документа провери с кратък Python скрипт (образец: проверката в историята на `videos/WW3-Any-Minute/`):

1. Броят на видео промптовете и промптовете за начален кадър съвпада, номерата са подред.
2. Задължителните части са налице: `Use the user-supplied starting frame`, `ALWAYS ASK FOR PERMISSION`, `STORY POSITION`, `MANDATORY CHARACTER / REFERENCE LOCK`, `PRESENCE`, `VOICE LOCK`, `SETTING / PROPS`, `MANDATORY COLOR / LIGHTING LOCK`, `SPATIAL STAGING`, `ON SCREEN`, `NO-MORPHING RULES`, `BACK VIEW RULE` (в WW3 от клип 16, в нови видеа от клип 1), `TIMED SHOTS`, `EXACT SPOKEN DIALOGUE`, `FINAL FRAME`, `NEXT CLIP (Clip`, `Use Omni 1.2 Flash`. В промпта за кадър трябва да има `make the main character absolutely identical`.
3. Всеки говорещ има **пълен** профил на гласа във VOICE LOCK.
4. Репликите са 8–18 думи на клип.
5. Всеки клип започва от нов ъгъл. Местата се казват спрямо предмета, ляво и дясно само с ON SCREEN. При двама на маса или тезгях има CAMERA AXIS LOCK.
6. Преди генериране: всеки герой в клипа има Body във Flow (лист от всички страни).
7. **Без нос и без уши:** листовете и началните кадри са увеличени и чисти, героят е в кадъра или има чист лист, близък план след смяна на кадъра има само с близък образец, няма думи като „about eighty“ и „where an ear would be“ (`how-we-work/02-daily-flow-routine.md`). Китките са гладки: в промпта и в кадъра пише без ръкавици, ръб и маншет.
8. **Клип 1** минава проверката в `how-we-work/08-strong-start.md`: бедата е в първия кадър, първата дума е до 0:01, фактът е до 0:03, поне 3 картини за 10 секунди.
9. **Всеки клип да се усеща** (`how-we-work/08-strong-start.md`): за всеки клип с една дума какво чувства зрителят, кой какво губи, кой е жестът и защо ще гледа нататък. Ако е само действие, сцената се пише наново, преди да се харчат кредити.
10. Кажи честно какво не е проверено (Claude не вижда клипа, преди да е генериран).
