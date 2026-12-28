# Stories That Got Weird: бележки

_От 23.12.2026 главното репо е това. Бележките идват от `Video-Scripts`; пътищата в тях (`WW3-Any-Minute/`, `Skript/`…) тук са под `videos/`._

## Проектите

Състоянието и дневникът на всяко видео са в неговата папка. Тук остават само общите неща.

| Казваш | Папка | Бележки |
| --- | --- | --- |
| **WW3** | [`videos/WW3-Any-Minute/`](../videos/WW3-Any-Minute/) | [`NOTES.md`](../videos/WW3-Any-Minute/NOTES.md) |
| **Jason** | [`videos/Jason-Weekend/`](../videos/Jason-Weekend/) | [`NOTES.md`](../videos/Jason-Weekend/NOTES.md) |
| **Restaurant** | [`videos/Restaurant-Bill/`](../videos/Restaurant-Bill/) | [`NOTES.md`](../videos/Restaurant-Bill/NOTES.md) |
| **Route 17** | [`videos/Route-17/`](../videos/Route-17/) | [`NOTES.md`](../videos/Route-17/NOTES.md) |
| **Taxi** | [`videos/Taxi-4-Stars/`](../videos/Taxi-4-Stars/) | [`NOTES.md`](../videos/Taxi-4-Stars/NOTES.md) |
| **Teddy** | [`videos/Teddy-Bear/`](../videos/Teddy-Bear/) | [`NOTES.md`](../videos/Teddy-Bear/NOTES.md) |
| **Wallet** | [`videos/Wallet/`](../videos/Wallet/) | [`NOTES.md`](../videos/Wallet/NOTES.md) |
| **Recline** | [`videos/Recline-War/`](../videos/Recline-War/) | [`NOTES.md`](../videos/Recline-War/NOTES.md) |
| **Mom** | [`videos/Mom-Dinner/`](../videos/Mom-Dinner/) | [`NOTES.md`](../videos/Mom-Dinner/NOTES.md) |
| **Meteorite** | [`videos/Meteorite-Landlord/`](../videos/Meteorite-Landlord/) | [`NOTES.md`](../videos/Meteorite-Landlord/NOTES.md) |
| **Fox** | [`videos/Fox-Every-Day/`](../videos/Fox-Every-Day/) | [`NOTES.md`](../videos/Fox-Every-Day/NOTES.md) |
| **Puppies** | [`videos/Two-Puppies/`](../videos/Two-Puppies/) | [`NOTES.md`](../videos/Two-Puppies/NOTES.md) |

## Отворено

- **Планът за 10 видеа на месец** (`Plan/Production-Plan-v2.md`, 22.12.2026; v1 е `Production-Plan.md`) чака решенията от раздел 11, включително дали правим тест 7 (Seedance срещу Omni): кой план Google AI е сега, концепцията за двойката, как генерираме (Flow ръчно, Claude в Chrome или Runway Dev от чата), къде пазим видеата. Преди големия план: тестовата седмица от раздел 4.
- **Дължината на промптовете.** Taxi: 800–1 300 думи на видео промпт; Wallet: около 2 000 думи (до около 16 000 знака). Ако Omni реже дълги промптове, да се направят съкратени версии.
- **Не е проверено в Omni** дали v3 на Taxi вече държи героите на местата им; Claude не генерира видео.
- **Четирите нови Word файла** (Recline War, Mom Dinner, Meteorite Landlord, Jason Weekend) са правени в чатове на Mac-а, които не са записани в `chats/chat-log.md`. Проверено е само броят на промптовете: във всеки има по един видео промпт и един промпт за начален кадър на клип (56 и 56; Meteorite Landlord е 62 и 62). Останалото от проверката (нов ъгъл, master prompt, гласове, места) не е правено.
- **Промптовете на Route 17 не са в репото.** В репото е само готовото видео с оправени гласове.
- **На другия Mac (не на Ralitsa) няма запазен вход за GitHub по HTTPS.** Качването от него минава през SSH ключа (`git@github.com:LittleBanker1/Video-Scripts.git`) или през GitHub Desktop.
- В този чат няма свързан модел за видео. На 25.11.2026 бяха предложени плъгините ManyMotions и Abracadabrax; не са инсталирани.

## Общ дневник

Най-новото е отгоре.

| Дата | Компютър | Какво | Статус |
| --- | --- | --- | --- |
| 28.12.2026 | Mac (Ralitsa) | **WW3:** филмът е 5:40 (клипове 1–34); 31–33 са поправени или направени тук без Flow. Три нови урока в `05-lessons-learned.md` (отказ без вина, две вани, духане без свещ) и два образеца в `06-fix-scenes.md` | Качено на 28.12.2026 |
| 28.12.2026 | Mac (Ralitsa) | **Puppies:** филмът е 1:40 (клипове 1–10): новото начало е най-отпред, а клипове 8–10 са направени, проверени и поправени без кредити. Пет нови урока в `05-lessons-learned.md`. Утре първо Ralitsa преглежда филма | 30 кредита, остават 0; качено |
| 28.12.2026 | Mac (Ralitsa) | **Puppies:** новите клипове 1 и 2 са направени и проверени; без кредити са поправени хлебчето, опашката и тихият дъжд. Три нови урока в `05-lessons-learned.md` | 20 кредита; чака „сложи ги“; не е качено |
| 28.12.2026 | Mac (Ralitsa) | **Puppies:** началото вече е два клипа: студът и „Pick one.“ (1) и прегръдката (2); филмът е 62 клипа (10:20). Ново в правилото за силно начало: силният кадър не се сгъстява, получава поне 4–5 секунди | 0 кредита; клиповете се пускат след 15:54; качено |
| 28.12.2026 | Mac (Ralitsa) | **Ново правило за всички видеа: всеки клип да се усеща, не просто да показва действие** (`how-we-work/08-strong-start.md`, `01-rules.md`, `03-how-claude-thinks.md`, умението `check-prompts`) | Важи веднага; качено |
| 28.12.2026 | Mac (Ralitsa) | **Puppies:** готови са картинките за новия клип 1 (шофьорът, мястото под дъжда, началният кадър) | 0 кредита; качено |
| 28.12.2026 | Mac (Ralitsa) | **Puppies:** ново начало „Избери едното“ като клип 1, филмът е 61 клипа (10:10), старите номера са с един напред. Отчет за чужди малки канали: [`channel/2026-12-28-similar-channels.md`](../channel/2026-12-28-similar-channels.md) | Качено; клип 1 още не е правен |
| 28.12.2026 | Mac (Ralitsa) | **Ново правило: силно начало** ([`how-we-work/08-strong-start.md`](../how-we-work/08-strong-start.md)). Гледани са началата на 20 видеа в YouTube. Puppies започва наново с двете кученца, изоставени и намерени някъде, където им е тежко | 0 кредита; качено в GitHub |
| 28.12.2026 | Mac (Ralitsa) | **Втори анализ на канала**: [`channel/2026-12-28.md`](../channel/2026-12-28.md). 151 гледания; лентата с Shorts почти е спряла след 23.12, началната страница е показала само 11 миниатюри. Два нови урока в `how-we-work/07-channel-lessons.md`: по един Short на ден; заглавие и миниатюра не се сменят, преди да има показвания. В канала нищо не е променяно | В GitHub |
| 28.12.2026 | Mac (Ralitsa) | **Puppies:** клипове 1–5 са направени и проверени (50 кредита), 2 и 5 са поправени без кредити; нови образци в `tools/fix-scene/examples-puppies/` и урок за дрехата, която минава на друг герой | видеото е 0:50, качено на 28.12.2026 |
| 28.12.2026 | Mac (Ralitsa) | Нов проект **Puppies** („Two Puppies. One Got Adopted.“): концепцията и планът на 60-те клипа са одобрени, промптове 1–5 са написани. Ново в правилата за заглавия: в заглавието личи за кого е историята (`how-we-work/01-rules.md`) | В работа, качено на 28.12.2026 |
| 25.12.2026 | Mac (Ralitsa) | Нови поуки в `how-we-work/05-lessons-learned.md` (картинката на празното място носи и камерата, и светлината си; надпис на екран). `tools/check_clips.py` разбира суми като „$8 million“. Нов образец за поправка „надпис на екран“ и „ден → нощ“: `tools/fix-scene/examples-ww3-night/` | Готово |
| 25.12.2026 | Mac (Ralitsa) | **Ново правило: клиповете се правят по реда на историята.** Проблемният клип се решава пръв; прескача се само ако Ralitsa изрично каже (`how-we-work/01-rules.md`, `02-daily-flow-routine.md`, умението `flow-day`) | Важи за всички видеа |
| 25.12.2026 | Mac (Ralitsa) | Нови поуки в `how-we-work/05-lessons-learned.md`: сцена, която Flow отказва, се прави от готовия кадър на компютъра; гласовете се взимат само от Flow, не от Google AI Studio; обстановката се пази с картинка на празното място | Готово |
| 24.12.2026 | Mac (Ralitsa) | **Нова команда „анализ“:** преглед на YouTube канала в YouTube Studio; уроците отиват в `how-we-work/07-channel-lessons.md` и се четат при всяка нова идея (умението `analyze-channel`) | Пробвана: първият отчет е `channel/2026-12-24.md`. Петте Shorts са „not made for kids“, част 3 и двата филма са с нови кратки заглавия; „Related video“ чака каналът да натрупа история |
| 24.12.2026 | Mac (Ralitsa) | **Ново правило „Без нос и без уши“:** листовете и началните кадри се гледат увеличени преди кредити, клиповете се пускат един по един, а сгрешена част се прави като кратко ново видео (`how-we-work/02-daily-flow-routine.md`, `05-lessons-learned.md`, уменията `flow-day` и `check-prompts`). Причината е в дневника на Fox | Готово; още не е доказано с видео |
| 24.12.2026 | Mac (Ralitsa) | **Ново правило за заглавията:** до 30 знака, с проучване кои заглавия работят (`how-we-work/01-rules.md`, умението `new-video`) | Готово |
| 24.12.2026 | Mac (Ralitsa) | Нов проект **Fox** („Grandpa's Last Guest“): концепцията и планът са одобрени, решенията са в неговия `NOTES.md`. „The City Says I'm Dead“ остава за когато няма друга идея (`ideas/ideas.md`) | В работа |
| 24.12.2026 | Mac (Ralitsa) | **Главно изискване:** всеки клип във всеки проект минава през ffmpeg и Whisper. Инсталирани са на Mac-а на Ralitsa в `~/.stories-tools/venv`; нов общ скрипт `tools/check_clips.py`, пробван върху WW3 (1–15) и Jason (13–17). Записано в `CLAUDE.md`, `01-rules.md`, `02`, `04`, уменията и `START-HERE.md` | Готово |
| 24.12.2026 | Claude в облака (Ralitsa) | Общо за всички видеа: готовите клипове се записват в Downloads и се избират във Finder; в облака вече има Whisper (моделът е от GitHub); нови поуки за светлина, облекло, врати и бели петна (`05-lessons-learned.md`, `06-fix-scenes.md`) | Готово |
| 24.12.2026 | Claude в облака (Ralitsa) | Решено: готовите видеа (цели, 9–10 минути) отиват в GitHub Releases, а не на компютъра. Засега нищо не се мести | Готово |
| 24.12.2026 | Claude в облака (Ralitsa) | Проектът е свален на Mac-а на Ralitsa в `~/Documents/Stories-That-Got-Weird` и се отваря в Code → Local, с отделен разговор за всяко видео. Уговорка: всичко нужно се пази само в тази папка и в GitHub; Downloads е временно и може да се трие | Готово |
| 23.12.2026 | Claude в облака (Ralitsa) | Записано е всичко, което се разбрахме в чата, за да може нов чат да започне без него: какво да се напише (`START-HERE.md`), „нова идея“ (`CLAUDE.md`), кой какво прави (`01-rules.md`), компютър или облак (`04-tools-and-programs.md`), поправка на сцени без кредити (`06-fix-scenes.md`) | Готово |
| 23.12.2026 | Claude в облака (Ralitsa) | Репото е подредено по проекти: всяко видео има своя `NOTES.md` със състоянието и дневника си. Кратки команди („WW3“ отваря само папката на WW3). При „актуализирай и качи“ отделните клипове се заместват с един пълен клип. Снимката на героя е и в `master-prompts/` | Готово |
| 23.12.2026 | Mac | Добавени `START-HERE.md` (как започва нов човек с неговия Claude: приложението, клониране, логини, схемата на работа за двама) и умения в `.claude/skills/`: new-video, flow-day, check-prompts, assemble-progress | Готово |
| 22.12.2026 | Mac | План v2 (`Plan/Production-Plan-v2.md`, важи тя): проверени 10 платформи извън Google (Higgsfield, Dreamina/Seedance, Adobe Firefly, Vidu, LTX-2, Kling, Runway, Hailuo, Midjourney). Никоя не е по-евтина от Flow за 8 400 сек със звук на месец; единствената сериозна алтернатива е Seedance 2.0 в Dreamina (1 300 $ за година). Добавен тест 7: Seedance срещу Omni в Higgsfield (47 $) | В работа |
| 22.12.2026 | Mac | Проучване и план за 10 видеа на месец (сериал за двойка в стила на Бони и Клайд): програми, цени, бюджет, работен план, YouTube правила → `Plan/Production-Plan.md`. Препоръка: Omni 1.2 Flash във Flow с Google AI Ultra (219,85 €, или 106,86 €, ако 360p с вдигане до 1080p мине теста) | В работа (чака решенията в раздел 11) |
| 02.12.2026 | Windows | „Актуализирай и качи“: онлайн документите на Taxi и Teddy Bear не са пипани след Word файловете (rev 414 и 38); качено в `main` | Готово |
| 02.12.2026 | Windows | Добавени `CLAUDE.md` с командите „обнови чат“ и „актуализирай и качи“ (по модела на Zerks-X6), тези бележки и `chats/chat-log.md` | Готово |
| 02.12.2026 | Windows | Репото е преместено от `C:\Users\plamb\Documents\GitHub\Video-Scripts` в `D:\Projects\Video-Scripts`; копието на C: е в кошчето | Готово |
| 02.12.2026 | — | Репото е създадено от двата чата без папка, „Скрипт“ и „Тест“ (commit 9ca298a) | Готово |
