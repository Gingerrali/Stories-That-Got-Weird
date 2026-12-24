---
name: assemble-progress
description: After a Flow day, identify the downloaded clips, move them into videos/<name>/clips, check the dialogue with Whisper, look at contact sheets, and join all clips so far into <name>-FULL.mp4. Use when the user says they saved the clips.
---

# Проверка и сглобяване

1. `ls -lt ~/Downloads`: намери новите `.mp4`. Направи контактен лист (ffmpeg: `fps=1,scale=240:-1,tile=10x1`) и разпознай по кадрите кой клип е кой. Премести ги в `videos/<име>/clips/clipN.mp4`.
2. ffmpeg: ако го няма, `python3 -m venv` в scratchpad, после `pip install imageio-ffmpeg` (на Mac и `mlx-whisper`, на Windows `openai-whisper`).
3. **Реплики:** транскрибирай всеки клип с Whisper (`small.en`) и сравни с репликите в промпта. Трябва да са дословни. В облака: Whisper small.en през `sherpa-onnx`, моделът е в GitHub (виж `how-we-work/04-tools-and-programs.md`). Дали гласът е същият, чува Ralitsa.
4. **Кадри:** провери героите (белег, места, реквизит като каската), текст в кадъра, предмети, които „полепват“ по героя. Дребна грешка първо се оправя без кредити (`how-we-work/06-fix-scenes.md`).
5. **Сглобяване:** concat на всички клипове от 1 досега (пълният клип досега + новите) → `videos/<име>/<име>-FULL.mp4`. Клиповете от Flow са с еднакъв формат, затова `-f concat -c copy`, без повторно кодиране; ако не са еднакви, libx264 crf 18, aac 192k. Провери, че дължината е брой клипове × 10 сек. Отделните клипове се трият чак при „актуализирай и качи“ и само след тази проверка (виж `CLAUDE.md`).
6. Обнови таблицата на напредъка в `make_prompts.py`, генерирай документа наново и запиши в `NOTES.md` на проекта. Видеото стои в папката на проекта; избери го във Finder (`open -R`; в облака не може, кажи го). Прати видеото и документа и попитай дали гласовете звучат еднакво. Ако не, накрая ползвай `tools/voice-fix/`.
