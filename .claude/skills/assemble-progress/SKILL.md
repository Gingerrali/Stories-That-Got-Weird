---
name: assemble-progress
description: After a Flow day, identify the downloaded clips, move them into videos/<name>/clips, check the dialogue with Whisper, look at contact sheets, and join all clips so far into <name>-progress-dayN.mp4. Use when the user says they saved the clips.
---

# Проверка и сглобяване

1. `ls -lt ~/Downloads`: намери новите `.mp4`. Направи контактен лист (ffmpeg: `fps=1,scale=240:-1,tile=10x1`) и разпознай по кадрите кой клип е кой. Премести ги в `videos/<име>/clips/clipN.mp4`.
2. ffmpeg: ако го няма, `python3 -m venv` в scratchpad, после `pip install imageio-ffmpeg` (на Mac и `mlx-whisper`, на Windows `openai-whisper`).
3. **Реплики:** транскрибирай всеки клип с Whisper (`small.en`) и сравни с репликите в промпта. Трябва да са дословни.
4. **Кадри:** провери героите (белег, места, реквизит като каската), текст в кадъра, предмети, които „полепват“ по героя.
5. **Сглобяване:** concat на всички клипове от 1 досега → `videos/<име>/<име>-progress-dayN.mp4` (libx264 crf 18, aac 192k).
6. Обнови таблицата на напредъка в `make_prompts.py`, генерирай документа наново и запиши в `journal/notes.md`. Прати видеото и документа и попитай дали гласовете звучат еднакво. Ако не, накрая ползвай `tools/voice-fix/`.
