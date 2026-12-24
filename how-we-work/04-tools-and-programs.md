# Програми и инструменти

| Какво | За какво | Цена / бележки |
| --- | --- | --- |
| **Claude (Claude Code в приложението Claude)** | Идеи, сценарий, промптове, проверка, управлява Flow и Gemini през браузъра в приложението, монтаж със скриптове | Работи на Mac и Windows; чатовете се синхронизират само през репото |
| **Google Flow** (flow.google.com) | Видео: **Omni 1.2 Flash**, 16:9, 360p, 10 сек. Снимки: **Nano Banana 3**. Персонажи с глас (Create character) | Безплатно: 50 кредита на ден (подновяват се в 18:58). Клип 10 сек на 360p = 10 кредита, снимка = 0 кредита. Платен Google AI Plus: месечни кредити. 720p е само за абонати |
| **Gemini** (gemini.google.com) | Начални кадри с Nano Banana 3, когато Flow спре безплатните снимки | Безплатно, отделен лимит от Flow |
| **Whisper** (mlx-whisper, модел small.en) | **Задължително за всеки клип:** проверява дали репликите са дословни | Безплатно, на компютъра. Инсталиране: по-долу |
| **ffmpeg** (през imageio-ffmpeg) | **Задължително за всеки клип:** контактен лист; също сглобяване и рязане | Безплатно, на компютъра. Инсталиране: по-долу |
| **`tools/voice-fix/`** (Demucs + Seed-VC) | Един и същ глас за всеки герой в цялото видео, ако Flow смени гласа | Безплатно, на Mac-а. Пробвано: Route 17 (152 реплики) и Restaurant Bill |
| **`make_prompts.py` / `make_production.py`** | Пишат документа на видеото (`.md` → `.html` → `.docx` с `textutil`) | Във всяка папка на видео |
| **Поправка на сцена** (Python + OpenCV) | Маха излишна дреха, опашка или предмет от готов клип, виж [`06-fix-scenes.md`](06-fix-scenes.md) | Безплатно, без Flow |
| **Jason HUD** (`videos/Jason-Weekend/hud/hud_render.py`) | Рисува GTA HUD (карта, здраве, пари, звезди, WANTED/BUSTED) върху клиповете | Flow не рисува HUD сам |

## ffmpeg и Whisper: инсталиране и проверка (24.12.2026)

Главно изискване за всеки клип във всеки проект. Инсталират се веднъж на компютър, извън репото, в `~/.stories-tools/venv` (около 800 MB, плюс около 470 MB за модела на Whisper при първото пускане). Не искат акаунт, администраторска парола или Homebrew.

```bash
python3 -m venv ~/.stories-tools/venv
~/.stories-tools/venv/bin/pip install --upgrade pip imageio-ffmpeg mlx-whisper
ln -sf "$(~/.stories-tools/venv/bin/python -c 'import imageio_ffmpeg as i; print(i.get_ffmpeg_exe())')" ~/.stories-tools/venv/bin/ffmpeg
```

Това е за Mac с процесор Apple (пробвано на M1). На Windows вместо `mlx-whisper` е `openai-whisper`; скриптът го познава, но там още не е пробван. В облака Whisper е през `sherpa-onnx` (виж таблицата по-долу): скриптът прави само листовете, а репликите се сравняват отделно.

Проверка на нови клипове и на пълния клип:

```bash
~/.stories-tools/venv/bin/python tools/check_clips.py videos/X/clips/clip*.mp4 --doc videos/X/X-Production.md
~/.stories-tools/venv/bin/python tools/check_clips.py videos/X/X-FULL.mp4 --full --clips 11-15 --doc videos/X/X-Production.md
```

- За всеки клип пише какво се чува и дали е „дословно“ или „РАЗЛИКА“, и казва къде са листовете. Във видеата нищо не се променя.
- „РАЗЛИКА“ значи „чуй го“, не непременно грешка: Whisper бърка думи, които звучат еднакво (read и red).
- Дали гласът е същият, чува Ralitsa.

## Къде работи Claude: на компютъра или в облака (23.12.2026)

Чатът може да работи направо на Mac-а или Windows, или в облака (чат от приложението, сайта или телефона). Правилата са същите, но не всичко работи и на двете места:

| Какво | На компютъра | В облака |
| --- | --- | --- |
| **GitHub** | SSH ключ или GitHub Desktop | През приложението Claude в GitHub, което има достъп само до това репо. Ако репото не е отворено, Claude го добавя сам по името |
| **Flow и Gemini** | Вграденият браузър | Пак вграденият браузър на компютъра. Приложението Claude трябва да е отворено и онлайн |
| **Клиповете от Downloads** | Claude ги взима сам | Ralitsa дава достъп до Downloads веднъж на чат, от приложението на компютъра. Ако Claude поиска достъп и за запис, може и да слага готовите видеа там (24.12.2026). Не може да избира файл във Finder |
| **Готовите видеа** | В папката на видеото; Claude избира файла във Finder (`open -R`) | Пращат се в чата и се качват в GitHub; ако има достъп, се слагат и в папката на Mac-а |
| **Проверка на репликите** | Whisper | Whisper small.en през `sherpa-onnx` (24.12.2026): `pip install sherpa-onnx`, моделът се сваля от GitHub (`k2-fsa/sherpa-onnx`, `asr-models/sherpa-onnx-whisper-small.en.tar.bz2`), защото huggingface.co е спрян. Казва дали думите са точни; дали гласът е същият, чува Ralitsa |
| **Монтаж и поправки** | ffmpeg, Python | ffmpeg, Python, OpenCV |
| **Файловете на чата** | Остават на компютъра | Друг чат не ги вижда. Всичко важно отива в репото |

Подробно сравнение на платформите и цените (Higgsfield, Dreamina/Seedance, Kling, Runway и др.) има в [`plans/Production-Plan-v2.md`](../plans/Production-Plan-v2.md).
