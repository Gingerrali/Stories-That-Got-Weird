# He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game.

56 клипа, 9:20. Героят изиграл 400 часа GTA и решава да живее един уикенд като Джейсън. Върху реалния живот излиза HUD на играта (карта, здраве, пари, звезди, WANTED, BUSTED). Без хепиенд.

- **`Jason-Weekend-Production-v6.docx` / `.md`**: всичките 56 промпта и таблицата на напредъка (пише ги `make_production.py`); важи тази версия
- `Jason-Weekend-Production-v5`, `-v4`, `-v3`, `-v2` и `Jason-Weekend-Production` (`.docx` / `.md`): предишните версии
- `Jason-Weekend-56-Clip-Prompts.docx`: първоначалният документ на потребителя
- **`Jason-FULL.mp4`**: видеото до момента с HUD, клипове 1–35 (5:50). Кой клип на коя секунда е, пише в `NOTES.md`
- `clips/`: чистите клипове 1–35 от Flow, без HUD (`clip3-flow-original.mp4` е преди поправката). Пазят се, защото HUD-ът се рисува върху тях
- `hud/`: скриптът, който рисува HUD-а (`hud_render.py`), и пробните кадри
- `tools/debun_clip3.py`: махна кока на Лусия от главата на героя в клип 3, кадър по кадър
- `tools/day2_fixes.py`: поправките в клипове 13, 14, 16 и 17 без Flow
- `tools/day3_fixes.py`, после `tools/clip18_ending.py` (клип 18), `tools/clip19_old_car.py` (клип 19), `tools/clip22_no_tail.py` (клип 22): поправките без Flow
- `tools/assemble_light.py`: сглобява целия файл по-леко, когато иначе ще мине 95 MB
- `tools/clip31_fix.py` … `clip35_fix.py`, `clip31_hand.py`, `clip31_voice.py`: поправките в 31–35 без кредити
- `tools/assemble_clean.py`: сглобява всичко от най-добрите картини, така че всеки клип се прекодира само веднъж
- `tools/assemble.py`: слепва готовото видео и новите клипове, без да прекодира готовото

Flow: проектът „Jason Weekend“ в акаунт с абонамент. Менюто пише, че се нулират на 11.01, но нови 50 идват и по-рано (виж „Кога идват кредитите“ в `NOTES.md`).

**Докъде сме и дневникът на проекта:** [`NOTES.md`](NOTES.md)
