---
name: flow-day
description: Run one production day in Google Flow for a Stories That Got Weird video — user logs in, write the day's 5 prompts, characters with voices, starting frames, 5 clips at 10 credits each, user saves them, check and assemble. Use when the user says to continue a video, that credits are available, or "продължи".
---

# Един ден във Flow

Пълното описание е в `how-we-work/02-daily-flow-routine.md`, а капаните в `05-lessons-learned.md`. Накратко:

1. **Вход:** помоли потребителя да влезе сам във Flow в браузъра на приложението. Никога не продължавай с акаунт, който браузърът помни. Провери, че акаунтът и проектът са на това видео, и колко кредита има.
2. **Промптове:** допиши 5-те клипа за деня в `make_prompts.py` (одобрените не се пипат), съобрази ги с истинските клипове от вчера, пусни `check-prompts`.
3. **Персонажи:** всеки нов герой → Add media → Create character (образ с Nano Banana 3 и снимката на героя като съставка, име = ID, глас от Flow, описание) **и тяло: Create body**, лист отпред, полупрофил, профил и гръб. Текстът и проверката са в `02-daily-flow-routine.md`. Провери, че всеки герой в днешните клипове има Body; ако няма, първо го направи (0 кредита).
4. **Начални кадри:** Image, Nano Banana 3, **x1**, 0 кредита, с персонажите като съставки. При „usage limit“ ги прави в Gemini (Create images, 16:9, снимката на героя като образец). Потребителят ги прехвърля с десен бутон → Copy image.
5. **Клипове, по реда на историята:** следващият се пуска чак когато предишният е решен; прескача се само ако Ralitsa изрично каже. Video → **Ingredients**, Omni 1.2 Flash, 16:9, **360p, 10s, x1**. Първо направи проверката „Без нос и без уши“ (`02-daily-flow-routine.md`) и оправи всичко, докато е безплатно. Пускай клиповете **един по един** и гледай всеки, преди да пуснеш следващия. Преди всяко пускане трябва да пише **„10 credits“**. Съставки: кадър + персонажите (общо до 4). Въведи целия промпт.
6. Помоли потребителя да **запише клиповете в Downloads** (десен бутон → Download). Копирай ги в `videos/<име>/clips/clipN.mp4`; от Downloads Claude не трие нищо.
7. Пусни `assemble-progress`: всеки клип минава през ffmpeg и Whisper (главно изискване). Обнови таблицата на напредъка и `NOTES.md` на проекта, прати видеото и документа. Попитай дали гласовете звучат еднакво.
