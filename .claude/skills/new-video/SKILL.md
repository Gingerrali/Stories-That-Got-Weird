---
name: new-video
description: Start a new Stories That Got Weird video — idea or the user's own concept, hooks summary, approval, clip-by-clip outline, approval, then the production document. Use when the user brings a new idea, sends the master prompt, or asks for a new video.
---

# Ново видео

1. Прочети `how-we-work/01-rules.md`, `03-how-claude-thinks.md`, `05-lessons-learned.md`, `07-channel-lessons.md` (какво показаха зрителите), `08-strong-start.md` (как започва филмът), `ideas/ideas.md` и master prompt-а (`master-prompts/White man prompt.txt`).
2. Попитай дали потребителят има своя идея и дали праща master prompt за този проект (иначе важи този в репото). Ако няма идея: предложи нови (по master prompt-а: 10), без повторения от `ideas/ideas.md`. Напомни за идеята, която чака ред.
3. **Концепция за одобрение** (на български, заглавията на английски):
   - 3 кратки, напрегнати заглавия **до 30 знака** (най-добре 15–25), с броя знаци на всяко, по правилата в `how-we-work/01-rules.md`;
   - историята накратко с края (без хепиенд);
   - героите: ID, един бял белег, глас от Flow. Всеки се прави във Flow с Portrait **и Body** (лист от всички страни), преди първия си клип;
   - **таблица с куките и секундата на всяка**;
   - **три различни начала** по `how-we-work/08-strong-start.md`: първи кадър, първа реплика и какво се разбира до 0:05; Ralitsa избира едно;
   - 1–2 емоционални момента;
   - кои уроци от `07-channel-lessons.md` са приложени и къде (ако вече има уроци);
   - разбивка по дни (по 5 клипа).
   Спри и чакай „одобрявам“.
4. **План на всички клипове** (по изречение на клип) в `videos/<име>/<Име>-Outline.md`. Спри и чакай одобрение.
5. Направи `videos/<име>/make_prompts.py` по образеца на `videos/WW3-Any-Minute/make_prompts.py`. Той пише `.md` и `.html`, а `textutil -convert docx` прави Word файла. `BACK_RULE` се слага от клип 1. Съдържа: правилата, таблица на напредъка, героите и гласовете, плана, промптовете за първия ден.
6. Пусни умението `check-prompts`. Направи `videos/<име>/NOTES.md` и `README.md`, добави краткото име в `CLAUDE.md` и `journal/notes.md`, и запиши идеята в `ideas/ideas.md`.
