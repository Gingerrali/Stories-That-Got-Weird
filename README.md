# Stories That Got Weird

Канал с кратки саркастични 3D истории. Има един постоянен герой: белия човечец с голямата кръгла глава (HERO_V1). Всяко видео трае над 9 минути, нарязано на клипове по 10 секунди. Във видеата няма разказвач, а репликите са на английски. Започва се с нещо обикновено, всяко решение тегли следващото, а краят е без хепиенд.

Тук е събрано всичко, направено досега: правилата, начинът на работа, master prompt-ите, промптовете, клиповете, готовите видеа, инструментите и дневникът.

## Папките

| Папка | Какво има |
| --- | --- |
| [`START-HERE.md`](START-HERE.md) | **Нов човек или компютър? Започни тук:** настройка, логини, схемата на работа, уменията |
| [`CLAUDE.md`](CLAUDE.md) | Инструкциите за Claude: „обнови чат“, „актуализирай и качи“ и правилата на репото |
| [`how-we-work/`](how-we-work/) | **Как работим.** Правилата, дневната рутина във Flow, как мисли Claude, програмите и наученото от грешките. Започни оттук |
| [`master-prompts/`](master-prompts/) | Master prompt-ите (`White man prompt.docx` важи за всички нови видеа) и текстът им |
| [`videos/`](videos/) | **По една папка за всеки проект, в която е всичко за него:** идеята, планът, промптовете, кадрите, пълният клип до момента и `NOTES.md` (докъде сме и дневникът). Кажи например „WW3“ и се отваря само тя |
| [`ideas/`](ideas/) | Идеи, които чакат ред, и идеи, които вече са предлагани |
| [`channel/`](channel/) | Отчетите от „анализ“: как се представят видеата в YouTube, по един файл на дата |
| [`plans/`](plans/) | Планът за 10 видеа на месец: програми, цени, бюджет |
| [`tools/`](tools/) | `check_clips.py`: задължителната проверка на всеки клип (ffmpeg и Whisper); `voice-fix/`: еднакъв глас на всеки герой в цялото видео (Whisper, Demucs, Seed-VC) |
| [`journal/`](journal/) | Общият дневник (`notes.md`; дневникът на всяко видео е в папката му), хронологията на чатовете (`chat-log.md`) и пълният текст на първите два чата |

## Видеата докъде са

| Видео | Клипове | Състояние |
| --- | --- | --- |
| [**World War 3 Could Start Any Minute**](videos/WW3-Any-Minute/) | 55 (9:10) | Готови 1–15 (2:30) в `WW3-FULL.mp4`. По 5 клипа на ден във Flow. Следват 16–20 |
| [**He Tried to Live Like Jason for One Weekend**](videos/Jason-Weekend/) | 56 (9:20) | Готови 1–12 (2:00) с GTA HUD. Вторият акаунт има месечни кредити, подновяват се на 11.01 |
| [They Robbed a Restaurant. The Waiter Brought the Bill.](videos/Restaurant-Bill/) | 5 (0:50) | Готово: видео, Short, кукичка, миниатюра. Клип 4 чака да се генерира наново |
| [He Missed the Last Bus Home (Route 17)](videos/Route-17/) | 56 | Готово, с оправени гласове (видеото е през Git LFS, 591 MB) |
| [He Rated His Taxi Driver 4 Stars](videos/Taxi-4-Stars/) | 56 | Промптове (важи v3) |
| [He Sold His Old Teddy Bear for $12](videos/Teddy-Bear/) | 56 | Промптове |
| [He Returned a Lost Wallet](videos/Wallet/) | 56 | Продукционен пакет |
| [He Reclined His Seat on the Plane](videos/Recline-War/) | 56 | Промптове |
| [He Told His Mom He Has a Girlfriend](videos/Mom-Dinner/) | 56 | Промптове |
| [A Meteorite Crashed Through His Roof](videos/Meteorite-Landlord/) | 62 | Промптове |
| [Grandpa's Last Guest](videos/Fox-Every-Day/) | 55 | Първите 80 сек от 9:10 са сглобени; масата за петима (0:50) чака нови гласове |

Обновено на 24.12.2026.
