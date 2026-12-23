# He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game.

Продукционният документ за Google Flow: всички 56 видео промпта (по 10 сек, 16:9, общо 9:20), всеки с промпт за начален кадър точно под него, таблицата докъде сме стигнали и планът за HUD-а при монтажа.

22 декември 2026 · на база одобрения документ от 21.12.2026 · прави се всеки ден във Flow

## Докъде сме стигнали

Всеки ден след като свършат кредитите този документ се обновява и се праща. Готовите клипове не се променят.

| Ден | Дата | Клипове | Статус |
| --- | --- | --- | --- |
| 1 | 22.12.2026 | 1–12 (по изключение 120 кредита) | Готово с една поправка: clips/clip1–12.mp4, с HUD в hud-clips/, сглобени в Jason-FULL.mp4 (0:00–2:00). Репликите дословни в 11 от 12 клипа (Whisper). Клип 3: Flow сложи на героя кока на Лусия в последния кадър (6,45–10 с); махнат кадър по кадър без Flow (tools/debun_clip3.py), оригиналът е clips/clip3-flow-original.mp4. В репликата на клип 3 Flow изпусна „a boat“ („He has a partner and a tan. I have a lease.“); остава така. Клип 7: Flow написа „#CBBFO_G1“ долу вляво, замазано при монтажа |
| 2 | 23.12.2026 | 13–17 | Сглобени в Jason-FULL.mp4 (клипове 1–17, 2:50), одобрени от потребителя. Репликите са дословни в петте клипа (Whisper). Без Flow са поправени: 13 (небето е синьо вместо залез), 14 (емблемата на полицая е махната), 16 (отворената врата е извън кадъра), 17 (без очи на тила в телефона). Клип 13 остава за повторение след 11.01: шапката е полицейска, кичурът на Марко липсва, номерът е празен. Кредити: 0 до 11.01 |
| 3 |  | 18–22 | предстои |
| 4 |  | 23–27 | предстои |
| 5 |  | 28–32 | предстои |
| 6 |  | 33–37 | предстои |
| 7 |  | 38–42 | предстои |
| 8 |  | 43–47 | предстои |
| 9 |  | 48–52 | предстои |
| 10 |  | 53–56 | предстои |



## Как се прави всеки ден във Flow

•  Отделен акаунт във Flow само за това видео (не акаунтът на WW3) и един проект в него с всичко: героите, началните кадри и клиповете. Потребителят влиза в акаунта сам всеки път; Claude никога не влиза вместо него.

•  Всеки ден: по 5 клипа (50 безплатни кредита) на Omni 1.2 Flash, 10 сек, 360p, 10 кредита на клип. Ден 1 е изключение: 12 клипа със 120 кредита. Преди да се харчат кредити, Claude проверява модела и цената.

•  Героите се създават във Flow като персонажи (картинка + глас от Flow) и всеки клип се пуска в режим Ingredients: началният кадър + героите в него. Така гласът остава еднакъв (проверено при WW3).

•  Началните кадри се правят с Nano Banana (0 кредита); всеки клип има свой нов кадър под нов ъгъл.

•  Акаунтът на това видео е с абонамент: кредитите се подновяват веднъж месечно (следващото подновяване е на 11.01), а не по 50 на ден. На 23.12.2026 са изразходвани последните 50 (клипове 13–17), остават 0. Преди пускане: 360p, 10 сек, x1 (10 кредита); на 720p един клип е 30 кредита.

•  Във Flow се работи през агента вдясно: прикачват се началният кадър и героите, после пълният промпт; агентът пита „Одобряване“ за 10-те кредита. Режимът е „image + characters as references (not a literal start frame)“, за да останат гласовете. Най-много 4 препратки (кадър + 3 героя): с 5 генерирането пада с „invalid argument“ (клип 5).

•  Клиповете се свалят в Jason-Weekend/clips/. Записът на файла го прави потребителят (прозорецът за запис не се вижда от Claude). После Claude слага HUD-а и игровите екрани и сглобява видеото дотук.

## Правилата за този епизод

•  Един документ с всички промпти; в началото: обзор на героите и в кои клипове участват, и куките със секундата, в която се случват.

•  Саркастично, с неочаквани обрати и съвременни проблеми (наем, абонаменти, поддръжка по телефона, вирусни видеа, уволнения). Два емоционални момента (клипове 35–36 и 48). Краят не е щастлив: сарказъм и хумор.

•  Нов начален кадър за всеки клип; последният кадър на клипа никога не е началният на следващия.

•  Започва с реалната игра на екрана: Джейсън и Лусия във Вайс Сити, шест звезди, мини-карта, хеликоптери. Играе се само шофиране и гонитби, без стрелба, кръв и убийства.

•  Когато героят „живее“ играта (от клип 6 нататък), върху реалния кадър има HUD като в GTA: горе вдясно парите и шестте звезди (бели, мигат в червено и синьо при гонитба), долу вляво правоъгълна мини-карта със зелена лента за здраве и синя за броня, долу в средата задачата с цветна дума, и тънка лента HEAT. Слага се при монтажа, а не от видео инструмента. HUD-ът изчезва в емоционалните моменти.

•  Колите, декорът и полицията се доближават до GTA 6: неонова Флорида, Art Deco хотели, палми, кабриолет, патрулки с буркани, хеликоптер със спот, регистрационни номера LEONIDA.

•  Полицията е сериозна: нито един полицай не се шегува и няма комични гонитби. Хуморът идва от героя и от разликата между играта и реалността.

•  Големи игрови екрани като BUSTED (сива картина, тъмна лента, огромни букви): потребителят ги хареса (22.12.2026). Списъкът е в раздела HUD по-долу.

•  Клип 1 започва със самата игра на цял екран, а камерата излиза през стъклото на телевизора на 2,4 сек. Така от секунда 0 изглежда като GTA.

## Герои и в кои клипове се появяват

Броено автоматично от промптовете. Всички хора са един и същ бял вид (#FFFFFF, очи и уста #222222). Всеки гост има точно един бял белег; героят няма нито един. Белегът е описан във всеки промпт, където гостът е в кадър. Диспечерът, високоговорителят, операторът и автоматичният глас са само звук и нямат фигура.

| ID | Роля | Единствен бял белег | Глас | Брой | Клипове |
| --- | --- | --- | --- | --- | --- |
| HERO_V1 | героят | без белег | постоянният HERO_V1 | 53 | 1–13, 15–19, 21–23, 25–56 |
| MARCO_G1 | най-добрият приятел и шофьор на колата с един прозорец, който не се затваря | къс бял кичур на главата | MARCO_V1: топъл баритон, уморен, сух | 25 | 5–11, 13, 15–17, 19, 21–23, 26–27, 29–30, 34–36, 43, 50, 55 |
| DETECTIVE_G2 | детектив Рейес, цивилна, после водещ следовател; най-сериозният човек във филма | бял ремък със плосък бял бадж на гърдите | DETECTIVE_V1: нисък женски, равен, без усмивка | 7 | 11, 18, 20, 39–42 |
| PATROL_G3 | униформен патрулен полицай, винаги спокоен и официален | бяла полицейска козирка | PATROL_V1: нисък баритон, твърд, без сарказъм | 9 | 14, 24–26, 28–32 |
| VENDOR_G4 | собственик на сувенирния павилион | бяла лента-визьор на челото | VENDOR_V1: възрастен, дрезгав, бавен, сух | 8 | 12–14, 47–49, 51–52 |
| JASON_G5 | Джейсън от играта, само на телевизори, без реплики | бяла шапка, обърната назад | няма реплики | 6 | 1–3, 5, 52, 56 |
| LUCIA_G6 | Лусия от играта, само на телевизори, без реплики | бял висок кок | няма реплики | 3 | 3, 5, 56 |



## Куки и от коя секунда са

Секундата е началото на клипа, в който куката се случва. Студеният старт на 0:00 е в първите пет секунди на видеото.

| Секунда | Клип | Кука |
| --- | --- | --- |
| 0:00 | 1 | Студен старт: шест „wanted“ звезди в играта, а на 0:07 наемът скача с 38%. |
| 0:10 | 2 | „Twenty seconds out of sight, and the whole city forgets.“ |
| 0:30 | 4 | ★ „A family. Unpaid.“ (наемът скача, а той няма семейство, само наем) |
| 0:50 | 6 | ★ HUD-ът излиза за първи път върху реалния живот: „This weekend, I live like Jason.“ + голям екран NEW MISSION |
| 1:00 | 7 | ★ „Jason has Lucia. Who's Lucia here?“ „No.“ |
| 1:30 | 10 | „I'm stealing your car.“ „You're in my passenger seat.“ |
| 1:40 | 11 | Първа реплика за сваляне към жена, която се оказва детектив. |
| 1:50 | 12 | Първата кражба: шапка за $14,99; продавачът спокойно вика полицията. |
| 2:30 | 16 | Вакса за $14,99, колкото е и шапката. |
| 2:40 | 17 | ★ „I'm trending.“ (видеото с шапката) |
| 2:50 | 18 | ★ Пак детективът: „That's the cap video.“ |
| 3:40 | 23 | Откраднатият кабриолет иска платежен метод. |
| 4:10 | 26 | Хеликоптерът го призовава през високоговорител. |
| 4:20 | 27 | „The stars aren't clearing.“ |
| 4:50 | 30 | BUSTED: „Is this where the screen goes gray?“ „No.“ |
| 5:10 | 32 | „Do I get a loadout?“ „A blanket.“ |
| 5:40 | 35 | ЕМОЦИОНАЛЕН МОМЕНТ 1: Марко на стълбите на участъка. |
| 6:10 | 38 | Видеото на гонитбата има 6 млн. гледания. |
| 6:30 | 40 | Детективът слага досието на масата. |
| 6:40 | 41 | „Jason doesn't exist.“ |
| 7:00 | 43 | Дванайсет минути в кабриолета, четиринайсет месеца дълг. |
| 7:10 | 44 | ★ „Press seven to dispute emotional cleaning.“ |
| 7:30 | 46 | ★ „Ten percent for notoriety.“ |
| 7:50 | 48 | ЕМОЦИОНАЛЕН МОМЕНТ 2: продавачът на шапки. |
| 8:10 | 50 | Шофьорът за бягство получава работа заради лога на гонитбата. |
| 8:40 | 53 | ★ „Rules. One. Pay rent.“ |
| 9:00 | 55 | ★ „Mission passed?“ „Respect: zero. Rent: plus ten percent.“ |
| 9:10 | 56 | „Fourteen hours. Same as my shift.“ и дълъг сух поглед в камерата. |



## Местата (никога не се сменят)

Местата се описват само с ориентири. Кой е вляво и кой вдясно на екрана казва редът ON SCREEN или SPATIAL STAGING във всеки кадър, защото зависи от ъгъла на камерата.

•  Апартаментът на героя: сивосиният диван е в средата, с лице към големия телевизор на ниския шкаф. Входната врата е в стената ОТЗАД зад дивана. От дивана към телевизора кухненският кът с хладилника и бялата дъска е вляво, а прозорецът със щори е вдясно. Кръглата маса е в кухненския кът.

•  Колата на Марко: очукан сиво-син хечбек с волан отляво (шофьорът е вляво по посока на движение). Само един прозорец е заклещен през целия филм: на предната дясна врата, до героя. Стъклото е паднало ниско във вратата и не се вдига; всички други прозорци са затворени. Отпред той е вляво на екрана, отзад е вдясно.

•  Павилионът за сувенири: тезгях с рафт за сини шапки отдясно (гледано от алеята) и стойка с тениски отляво; героят стои на малка щайга зад тезгяха в клипове 51–52.

•  Кабриолетът: тюркоазен двуместен, шофьорът е вляво; следящото устройство е под таблото. Патрулките са тъмносини със сребърна ивица.

•  Полицейският участък: кабинетът на Рейес е горе вляво по коридора; регистрацията, килията и стълбите са един след друг по пътя навън.

## Играта и стилът на GTA 6

Описвам само публично показаното. Така зрителят разпознава играта веднага, без да е нужно име на екрана.

•  Играта на телевизора: гледка от трето лице зад тюркоазен спортен кабриолет по неонова плажна улица с пастелни Art Deco хотели; HUD в самата игра (мини-карта, шест звезди, пари); Джейсън е бял със обърната назад бяла шапка, Лусия е бяла с висок бял кок.

•  Реалният свят, за да прилича на играта: пастелни хотели (розово #F78FB3, ментово #8FE3C0, лимонено #FFE77A), кралски палми, неонови знаци (фламинго, коктейл, вълна) в магента #FF2E93 и циан #19E3E0, жълт знак „Gator crossing“, лоурайдър с хром, круизър мотор, джет-ски на плажа, розово-оранжев залез.

•  Полицията: тъмносини патрулки със сребърна ивица и буркан в червено и синьо; тъмносин хеликоптер със силен спот и високоговорител; регистрационни номера с дребни оранжеви букви LEONIDA.

•  Звездите (шест), мини-картата и HEAT лентата са точно както са описани в раздела HUD по-долу.

## HUD върху реалния кадър

HUD-ът се слага при монтажа от Claude (скриптът в Jason-Weekend/hud/), а не от Flow: при 360p видео инструментът изкривява цифрите и буквите, а звездите и картата скачат от клип на клип. Промптовете искат чиста картина и свободни ъгли горе вдясно и долу вляво. Таблицата по-долу казва какво показва HUD-ът във всеки клип.

Елементи (като в GTA): (1) горе вдясно парите в зелено с черен контур и под тях шест звезди: светнатите са бели, неосветените полупрозрачни; докато полицията го търси, светнатите мигат в червено и синьо; под звездите тънка оранжева лента HEAT, която не се нулира; (2) долу вляво правоъгълна мини-карта (море, плаж, улици, маршрут, червени и сини точки за полицията, бяла стрелка за героя), рамката мига в червено и синьо при гонитба, а под нея зелена лента за здраве и синя за броня; (3) долу в средата задачата с бял текст и една дума в цвят („Lose the cops.“). Пробни кадри: Jason-Weekend/hud/.

Големите игрови екрани (в стила на BUSTED, който потребителят хареса):

| Клип | Кога | Екран |
| --- | --- | --- |
| 1 | 0.0–2.4 с | Играта на цял екран с пълния HUD: шест звезди мигат в червено и синьо, картата мига |
| 6 | 7.5 с | HUD-ът се плъзга върху реалния кадър + голям екран NEW MISSION / LIVE LIKE JASON (злато) |
| 8 | 8.0 с | OBJECTIVE COMPLETE (зелено, малко) |
| 10 | 8.0 с | MISSION PASSED (злато) + RESPECT +1 |
| 12 | 5.0 с | Първата звезда светва, лентата WANTED мига в червено |
| 16 | 0.8 с | WANTED LEVEL CLEARED (бяло), а HEAT остава |
| 26 | 7.4 с | Три звезди, картата червено-синя |
| 30 | 1.0 с | BUSTED: картината става сива, тъмна лента, огромно червено BUSTED, парите падат на $0 |
| 31 | 7.4 с | NO RESPAWN (сиво, като BUSTED) |
| 35–36 | — | HUD-ът изчезва (емоционален момент 1) |
| 41 | 6.8 с | MISSION FAILED (сиво, червено) |
| 43 | 4.0 с | DEBT -$4,317 (червено) под парите |
| 48 | — | HUD-ът изчезва (емоционален момент 2) |
| 55 | 3.4 с | MISSION PASSED (злато) → RESPECT: 0 · RENT +10% (червено) |

Таблицата на HUD-а по клипове:

| № | HUD | Звезди | HEAT | Здраве | Пари / дълг | Обективна линия | Промени (в клипа) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | само в ТВ-то |  |  |  |  |  |  |
| 2 | само в ТВ-то |  |  |  |  |  |  |
| 3 | само в ТВ-то |  |  |  |  |  |  |
| 4 | само в ТВ-то |  |  |  |  |  |  |
| 5 | само в ТВ-то |  |  |  |  |  |  |
| 6 | влиза | 0 | 0% | 100% | $ 38 | NEW OBJECTIVE: LIVE LIKE JASON | the HUD slides in over the real picture at 7.5s, with a soft game-UI chime |
| 7 | вкл. | 0 | 0% | 100% | $ 38 | FIND YOUR LUCIA |  |
| 8 | вкл. | 0 | 0% | 100% | $ 38 | RECRUIT A DRIVER | at 8.0s the objective line turns green with a small check mark (OBJECTIVE COMPLETE) |
| 9 | вкл. | 0 | 0% | 100% | $ 38 | PRACTICE YOUR LINES |  |
| 10 | вкл. | 0 | 0% | 100% | $ 38 | MISSION 1: WHEELS | at 8.0s a gold MISSION PASSED strip slides across the lower third for 1.5s |
| 11 | вкл. | 0 | 0% | 100% | $ 38 | TALK TO THE STRANGER |  |
| 12 | вкл. | 0 | 0% | 100% | $ 38 | GET AWAY | at 5.0s the first star lights gold and starts flashing, the HEAT bar lights up at 10% |
| 13 | вкл. | 1 мигат | 12% | 100% | $ 38 | LOSE THE COPS |  |
| 14 | вкл. | 1 мигат | 20% | 100% | $ 38 | LOSE THE COPS | the minimap shows a pale-blue police search cone around the kiosk; the hero is not in this clip, so the minimap arrow sits in the corner of the map |
| 15 | вкл. | 1 мигат | 20% | 100% | $ 38 | HIDE | at 8.0s the star stops flashing and stays steady gold (the police have lost him) |
| 16 | вкл. | 1 | 20% | 100% | $ 38 | STAY UNDER THE RADAR | at 0.8s the star fades out (WANTED LEVEL CLEARED); at 6.0s the money counter drops from $ 38 to $ 23 with a small red -$ 14.99; the HEAT bar stays at 20% |
| 17 | вкл. | 0 | 20% | 100% | $ 23 | STAY UNDER THE RADAR |  |
| 18 | вкл. | 0 | 25% | 100% | $ 23 | CHARM THE DETECTIVE | at 7.0s the HEAT bar ticks up from 20% to 25% when she takes the photo |
| 19 | вкл. | 0 | 30% | 100% | $ 23 | MISSION 2: A REAL WHEEL |  |
| 20 | вкл. | 0 | 45% | 100% | $ 23 |  | the hero is not in this clip: the HEAT bar creeps from 35% to 45% while the detective works; no stars, no objective line |
| 21 | вкл. | 0 | 45% | 100% | $ 23 | STEAL THE CONVERTIBLE |  |
| 22 | вкл. | 0 | 45% | 100% | $ 23 | GET IN | at 7.0s the objective line changes to GET IN |
| 23 | вкл. | 0 | 50% | 100% | $ 23 | DRIVE | the HEAT bar rises to 50% at 7.0s |
| 24 | вкл. | 1 мигат | 65% | 100% | $ 23 |  | the hero is not in this clip: at 4.0s the first star lights and flashes, the HEAT bar jumps to 65% |
| 25 | вкл. | 1 мигат | 70% | 100% | $ 23 | LOSE THE COPS | at 6.0s the second star lights and flashes |
| 26 | вкл. | 2 мигат | 80% | 100% | $ 23 | LOSE THE COPS | at 1.5s the third star lights and flashes when the helicopter arrives |
| 27 | вкл. | 3 мигат | 80% | 100% | $ 23 | HIDE | the minimap shows his blip in a dark alley with a blue search cone sweeping over it; the stars keep flashing |
| 28 | вкл. | 3 мигат | 90% | 100% | $ 23 | ESCAPE ON FOOT | at 3.0s the fourth star lights and flashes |
| 29 | вкл. | 4 мигат | 95% | 100% | $ 23 | ESCAPE ON FOOT | the minimap shows a ring of blue blips closing in; at 7.5s the hero raises his hands and the objective line vanishes |
| 30 | излиза | 4 мигат | 100% | 100% | $ 23 |  | at 1.0s every HUD element freezes and drains to grayscale; at 1.5s a wide semi-transparent black strip with huge white capital letters BUSTED slams across the lower-center for 5 seconds; at 6.0s the money counter drops from $ 23 to $ 0; at 9.0s the HUD fades out |
| 31 | изкл. |  |  |  |  |  |  |
| 32 | сив | 0 | 100% | 100% | $ 0 |  | the HUD is dimmed to grayscale: empty stars, HEAT bar full and steady, money $ 0, no objective line |
| 33 | сив | 0 | 100% | 100% | $ 0 | WAIT | dimmed grayscale; the objective line says WAIT |
| 34 | сив | 0 | 100% | 100% | $ 0 | LEAVE THE STATION | the HUD brightens slightly at 6.0s when the cell door buzzes open |
| 35 | излиза | 0 | 100% | 100% | $ 0 |  | at 0.5s the HUD fades out completely and stays off: this is the first honest moment of the film |
| 36 | изкл. |  |  |  |  |  |  |
| 37 | премигва | 0 | 100% | 90% | $ 0 / -$ 4,317 | CHECK YOUR EMAIL | the HUD flickers back on at 0.5s; a red DEBT line -$ 4,317 appears under the money counter at 4.0s and health drops from 100% to 90%; the flame icon turns red |
| 38 | вкл. | 0 | 100% | 90% | $ 0 / -$ 4,317 | READ THE COMMENTS |  |
| 39 | вкл. | 0 | 100% | 85% | $ 0 / -$ 4,317 | ANSWER THE DOOR | health ticks from 90% to 85% at 2.0s when the doorbell rings |
| 40 | вкл. | 0 | 100% | 85% | $ 0 / -$ 4,317 | LISTEN |  |
| 41 | вкл. | 0 | 100% | 80% | $ 0 / -$ 4,317 |  | health ticks from 85% to 80% at 5.0s at the word charges |
| 42 | вкл. | 0 | 100% | 75% | $ 0 / -$ 4,317 |  | health ticks from 80% to 75% at 6.0s at the word March |
| 43 | вкл. | 0 | 100% | 75% | $ 0 / -$ 7,150 |  | the DEBT line changes from -$ 4,317 to -$ 7,150 at 3.0s as the spreadsheet fills in |
| 44 | вкл. | 0 | 100% | 70% | $ 0 / -$ 7,150 | DISPUTE EMOTIONAL CLEANING |  |
| 45 | вкл. | 0 | 100% | 55% | $ 0 / -$ 7,150 | READ YOUR EMAIL | health drops from 70% to 55% at 4.0s |
| 46 | вкл. | 0 | 100% | 45% | $ 0 / -$ 7,150 |  | health drops from 55% to 45% at 3.0s |
| 47 | сив | 0 | 100% | 45% | $ 14.99 / -$ 7,150 | RETURN THE MONEY | dimmed grayscale; money $ 14.99 until 6.0s, then $ 0 when he puts the bills on the counter |
| 48 | излиза | 0 | 100% | 45% | $ 0 / -$ 7,150 |  | at 0.5s the HUD fades out completely; nothing from the game appears for the rest of the clip |
| 49 | изкл. |  |  |  |  |  |  |
| 50 | изкл. |  |  |  |  |  |  |
| 51 | изкл. |  |  |  |  |  |  |
| 52 | изкл. |  |  |  |  |  |  |
| 53 | изкл. |  |  |  |  |  |  |
| 54 | премигва | 1 мигат | 100% | 45% | $ 0 / -$ 7,150 |  | the HUD flickers on for 2 seconds at 2.0s while the siren passes (one star flashing, HEAT bar full), then flickers off at 4.0s |
| 55 | изкл. |  |  |  |  |  | at 5.5s two small game-style tally pop-ups slide in at the top-right for 3 seconds: RESPECT +0 and RENT +10%; the rest of the HUD stays off |
| 56 | само в ТВ-то |  |  |  |  |  |  |



## Локации и цветове

| Локация | Клипове | Ключови цветове |
| --- | --- | --- |
| Апартаментът на героя (вечер/нощ) | 1–9, 53–56 | walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A |
| Апартаментът на героя (ден) | 37–46 | walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8 |
| Алеята на Sunset Bay (ден): павилион, кафене, пейка, кола | 10–14, 17, 19, 47–52 | sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C |
| Автомивката „Spray & Shine“ | 15–16 | tunnel #1FB5C9, brushes #E6338A / #19B8D6, foam #FFD1E8 / #B9E8FF, floor #4C5563, hatchback #8FA3B3 |
| Плажният бар на залез | 18 | bar #8C5A3A, stools #E6338A, thatch #C9A66B, string lights #FFD27A, sky #FF9E5E / #FF7AA8, neon cyan #19E3E0 |
| Кабинетът на детектива | 20 | walls #9FB3C8, desk #9AA3AD, corkboard #B38B5A, string #D93A3A, cabinet #6E7781 |
| Хотел „Palm Grand“, портиерският пост (нощ) | 21–22 | facade #F7A8C8, neon #FF2E93, palms #2FBF71, podium #3A2F2A, brass #D4AF37, convertible #19C6C0, seats #E9D8B4, asphalt #23252E, hatchback #8FA3B3 |
| Неоновата улица (нощ), гонитбата | 23–26 | asphalt #23252E, lane lines #F2C94C, hotels #F78FB3 / #8FE3C0, neon #FF2E93 / #19E3E0, palms #2FBF71, lowrider #E6338A, hatchback #8FA3B3 |
| Служебната алея зад хотелите (нощ) | 27 | dumpsters #3C6E47, loungers #F78FB3, palms #2FBF71, asphalt #23252E, neon #FF2E93, helicopter #2B2F36, spotlight #FFF3C4 |
| Терасата с басейна (нощ) | 28 | pool #2EC4E0, loungers #F78FB3, bar stools #E6338A, palms #2FBF71, string lights #FFD27A |
| Полицейската блокада (нощ) | 29–30 | cruisers #1B2A49, lights #FF2A2A / #2A6BFF, cones #FF7A1A, asphalt #23252E, helicopter #2B2F36, spotlight #FFF3C4 |
| Задната седалка на патрулката (нощ) | 31 | seat #5C6168, divider #AFC4D1, frame #3A3F47, lights #FF2A2A / #2A6BFF, neon #FF2E93 |
| Стаята за регистрация в участъка | 32 | counter #A9B0B8, ink #1B1B1B, card #F0E9D6, height wall #D7DCE2, walls #9FB3C8, bag #CFE0F0 |
| Килията (3 сутринта) | 33–34 | walls #8A8F98, bench #5A5F66, bars #2B2E33, window #1B2A4A, light #CFE0F0 |
| Стълбите на участъка (зазоряване) | 35–36 | steps #B7B9BE, rail #6E7781, palms #2E8B57, sky #2A3B6B to #FF9ECD to #FFB07A |



### Предмети

•  Шапката: тъмносиня #1F3A5F с малка оранжева #FF8A3D емблема слънце над вълни; $14,99.

•  Колата на Марко: сиво-син хечбек #8FA3B3; кабриолетът: тюркоазен #19C6C0 с кремави седалки #E9D8B4; патрулки: тъмносини #1B2A49 със сребърна ивица #C0C6CF и светлини #FF2A2A / #2A6BFF; хеликоптер #2B2F36 със спот #FFF3C4.

•  Белезници #A7ADB3, мастило #1B1B1B, плакат с номер 0412, торба за доказателства #CFE0F0.

•  Бялата дъска #EFE6CF със синя #2F6DB5 писалка: първо „JASON RULES“, накрая „RULES: 1. PAY RENT.“ Визитката на Рейес #F0E9D6 стои на малък червен #E4572E магнит на хладилника от клип 53.

•  Синята чаша #4A6FA5 с надпис „WORLD'S OKAYEST EMPLOYEE“; червената кутия юфка #D8342B.

•  Само героят и госте от списъка имат фигури. Никакви бели предмети до белите герои: пяната, шапките и хартията са оцветени.

## Как се използва

•  Във Flow: STARTING FRAME PROMPT → Nano Banana (0 кредита), с картинката на героя (IMG_1611) и на гостите в кадъра като референция; избира се един кадър.

•  Проверете кадъра: героят е изцяло бял #FFFFFF, с огромна кръгла глава, две ръце, два къси крака и без аксесоари; всеки гост има точно един бял белег; HUD-ът е такъв, какъвто казва таблицата.

•  VIDEO PROMPT → Omni 1.2 Flash, режим Ingredients: избраният начален кадър + героите в клипа (персонажите с гласовете им), 10 сек, 16:9, 360p, 10 кредита. Видео инструментът не рисува HUD: той се слага при монтажа.

•  За следващия клип генерирайте неговия собствен начален кадър. Никога не използвайте последния кадър на предишното видео.

•  Гласове: текстът сам не гарантира еднакви гласове между клиповете. Ако генераторът ги променя, запишете репликите с един стабилен глас за всеки герой и ги синхронизирайте при монтажа.

•  Звук: репликите плюс естествените звуци в кадъра (сирени, ротор на хеликоптер, вода, звънци), изброени в реда AUDIO. Без музика, разказвач и надписи. HUD звуците са кратки игрови сигнали.

•  Кредити: всеки видео промпт завършва с реда за Omni 1.2 Flash и изискването да се пита за разрешение, преди да се харчат кредити.

•  Имената „Jason“ и „Lucia“ са само в репликите и в имената на героите. Ако видео инструментът отхвърли промпт заради името, махнете го и оставете описанието („the in-game protagonist“).

## Карта на 56-те клипа

| № | Време | Главно действие | Герои в кадър |
| --- | --- | --- | --- |
| 1 | 00:00–00:10 | Играта на телевизора: Джейсън бяга от три хеликоптера под шест звезди; на 0:07 имейл — наемът +38%. | HERO_V1, JASON_G5 |
| 2 | 00:10–00:20 | Играта: Джейсън скача рампа и се скрива под моста; звездите изчезват за двайсет секунди. | HERO_V1, JASON_G5 |
| 3 | 00:20–00:30 | Превключване към Лусия на залез; „He has a partner, a boat and a tan. I have a lease.“ | HERO_V1, JASON_G5, LUCIA_G6 |
| 4 | 00:30–00:40 | Реалният живот: шефът, банката, чашата, календарът и „412 hours played“. | HERO_V1 |
| 5 | 00:40–00:50 | Звъни Марко с юфка; телевизорът е на пауза върху залеза; „Four hundred and twelve.“ | HERO_V1, MARCO_G1, JASON_G5, LUCIA_G6 |
| 6 | 00:50–01:00 | Дъската „JASON RULES“; на 7:50 HUD-ът за първи път се появява върху реалния кадър. | HERO_V1, MARCO_G1 |
| 7 | 01:00–01:10 | „Who's Lucia here?“ Марко отказва, после признава, че има кола с един прозорец. | HERO_V1, MARCO_G1 |
| 8 | 01:10–01:20 | Марко се съгласява („Free noodles.“); на телефона му 12 отказани поръчки. | HERO_V1, MARCO_G1 |
| 9 | 01:20–01:30 | Героят репетира реплики от „JASON RIZZ“ пред огледалото. | HERO_V1, MARCO_G1 |
| 10 | 01:30–01:40 | Събота, алеята: „I'm stealing your car.“ и MISSION PASSED. | HERO_V1, MARCO_G1 |
| 11 | 01:40–01:50 | Реплика №1 към детектив Рейес в кафене: „Are you a cop?“ | HERO_V1, MARCO_G1, DETECTIVE_G2 |
| 12 | 01:50–02:00 | Първата кражба: шапка за $14,99; първата звезда; продавачът се обажда в полицията. | HERO_V1, VENDOR_G4 |
| 13 | 02:00–02:10 | Героят скача през прозореца на колата; „One star! I'm Jason.“ | HERO_V1, MARCO_G1, VENDOR_G4 |
| 14 | 02:10–02:20 | Патрулният полицай взема показания и предава номера. Без шеги. | PATROL_G3, VENDOR_G4 |
| 15 | 02:20–02:30 | Автомивка: „Stars... clearing.“ и вода през прозореца. | HERO_V1, MARCO_G1 |
| 16 | 02:30–02:40 | Няма полиция; вакса $14,99 = цената на шапката; звездата изчезва, HEAT остава. | HERO_V1, MARCO_G1 |
| 17 | 02:40–02:50 | Видео „NPC speedrun“ с 4,1K гледания; Марко крие 12 отказани поръчки. | HERO_V1, MARCO_G1 |
| 18 | 02:50–03:00 | Реплика №2 на плажния бар; Рейес го снима и му оставя визитка. | HERO_V1, DETECTIVE_G2 |
| 19 | 03:00–03:10 | „She likes me.“ — „She gave you her card because you're a suspect.“ | HERO_V1, MARCO_G1 |
| 20 | 03:10–03:20 | Рейес закача снимките на корково табло: „Small crimes first. Always.“ | DETECTIVE_G2 |
| 21 | 03:20–03:30 | Нощ, хотел „Palm Grand“: кабриолет и празен пост; „Trackers are for NPCs.“ | HERO_V1, MARCO_G1 |
| 22 | 03:30–03:40 | Взема ключа от купичката и се качва в кабриолета. | HERO_V1, MARCO_G1 |
| 23 | 03:40–03:50 | Каране по неоновата улица; екранът иска платежен метод. | HERO_V1, MARCO_G1 |
| 24 | 03:50–04:00 | Тревогата стига до полицията; патрулката тръгва със сирена. | PATROL_G3 |
| 25 | 04:00–04:10 | Гонитбата: две патрулки; „Two stars!“ | HERO_V1, PATROL_G3 |
| 26 | 04:10–04:20 | Хеликоптер със спот и високоговорител: сериозно; три звезди. | HERO_V1, MARCO_G1, PATROL_G3 |
| 27 | 04:20–04:30 | Крие се зад палма в алея; спотът го намира за три секунди. | HERO_V1, MARCO_G1 |
| 28 | 04:30–04:40 | Бяга пеша през тераса с басейн; четвърта звезда; полицаят върви равно зад него. | HERO_V1, PATROL_G3 |
| 29 | 04:40–04:50 | Блокада; Марко вика „Get in!“; героят вдига ръце: „I think I'm done.“ | HERO_V1, MARCO_G1, PATROL_G3 |
| 30 | 04:50–05:00 | BUSTED: белезници без насилие; „Is this where the screen goes gray?“ „No.“ | HERO_V1, MARCO_G1, PATROL_G3 |
| 31 | 05:00–05:10 | На задната седалка на патрулката; светлината като на телевизора в клип 1; „No respawn.“ | HERO_V1, PATROL_G3 |
| 32 | 05:10–05:20 | Регистрация: отпечатъци, снимка, торба с вещите; „A blanket.“ | HERO_V1, PATROL_G3 |
| 33 | 05:20–05:30 | Килия в 3 сутринта; „Lucia would have come with a boat.“ | HERO_V1 |
| 34 | 05:30–05:40 | Марко пристига с гаранцията: „Don't make it weird.“ | HERO_V1, MARCO_G1 |
| 35 | 05:40–05:50 | ЕМОЦИОНАЛЕН МОМЕНТ 1 (1/2): „I got laid off three weeks ago. The bail was my rent.“ HUD-ът изгасва. | HERO_V1, MARCO_G1 |
| 36 | 05:50–06:00 | ЕМОЦИОНАЛЕН МОМЕНТ 1 (2/2): „…something stupid that wasn't a subscription.“ | HERO_V1, MARCO_G1 |
| 37 | 06:00–06:10 | Неделя: 87 пропуснати обаждания, фактура €4 317 със „emotional cleaning“; HUD-ът се връща с дълг. | HERO_V1 |
| 38 | 06:10–06:20 | Видеото на гонитбата има 6 млн. гледания; коментарите. | HERO_V1 |
| 39 | 06:20–06:30 | Рейес на вратата: „Don't.“ Снима дъската: „This is evidence.“ | HERO_V1, DETECTIVE_G2 |
| 40 | 06:30–06:40 | Досието: „…your face, your plate and your Wi-Fi name.“ | HERO_V1, DETECTIVE_G2 |
| 41 | 06:40–06:50 | Обвиненията; „Jason doesn't stop at the cap.“ „Jason doesn't exist.“ | HERO_V1, DETECTIVE_G2 |
| 42 | 06:50–07:00 | „The stars don't go away. They become a file.“ „Justice is slow. Rent isn't.“ | HERO_V1, DETECTIVE_G2 |
| 43 | 07:00–07:10 | Таблицата „Debt Sprint“; „A mortgage for twelve minutes.“ „Eleven.“ | HERO_V1, MARCO_G1 |
| 44 | 07:10–07:20 | Автоматичен глас: „Press seven to dispute emotional cleaning.“ | HERO_V1 |
| 45 | 07:20–07:30 | Понеделник: уволнение — „families have policies.“ | HERO_V1 |
| 46 | 07:30–07:40 | Хазяинът: +10% заради „notoriety“. | HERO_V1 |
| 47 | 07:40–07:50 | Връща $14,99 в павилиона; продавачът: „I called because you ran.“ | HERO_V1, VENDOR_G4 |
| 48 | 07:50–08:00 | ЕМОЦИОНАЛЕН МОМЕНТ 2: бонбонът, метенето на пода; HUD-ът изчезва. | HERO_V1, VENDOR_G4 |
| 49 | 08:00–08:10 | Работа в събота: „Is that a job?“ | HERO_V1, VENDOR_G4 |
| 50 | 08:10–08:20 | Марко е нает от рентъл компанията заради лога на гонитбата. | HERO_V1, MARCO_G1 |
| 51 | 08:20–08:30 | Първата смяна: сгъва тениски и продава шапка за $14,99. | HERO_V1, VENDOR_G4 |
| 52 | 08:30–08:40 | Малкият телевизор: Джейсън пак избягва; продавачът: „Don't.“ | HERO_V1, VENDOR_G4, JASON_G5 |
| 53 | 08:40–08:50 | Трие JASON RULES и пише „RULES: 1. PAY RENT.“ | HERO_V1 |
| 54 | 08:50–09:00 | Сирена; героят се хвърля зад дивана; „Habit.“ | HERO_V1 |
| 55 | 09:00–09:10 | Видеоразговор: „Respect: zero. Rent: plus ten percent.“ | HERO_V1, MARCO_G1 |
| 56 | 09:10–09:20 | Стартовият екран: „Update 98 GB, 14 hours“; „Same as my shift.“ и поглед в камерата. | HERO_V1, JASON_G5, LUCIA_G6 |



## Промптове: клипове 1–56

### CLIP 1 — VIDEO PROMPT

Clip 1 of 56 · Timeline 00:00–00:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; the only graphics allowed are the game picture and its small in-game HUD inside the TV screen.

STORY SO FAR: THE HOOK. The video opens INSIDE the game, full screen; then the camera pulls back through the TV. Friday night. The hero sits on his sofa playing the new open-world crime game on his big TV: in the game Jason is being chased by three police helicopters under SIX flashing stars. At 7.0s a real-life email about a 38% rent increase buzzes on the hero's phone: he is the one who is really being chased, by his landlord. State carried in: this is the opening clip; nothing happened before.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. JASON_G5 — JASON, the in-game protagonist, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white baseball cap worn backwards. Height: about 15% taller than the hero. Laid-back and confident in a game; never speaks aloud in this film. PRESENCE: in the starting frame: JASON_G5 (inside the game picture). Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. The hero holds a dark controller #2B2B33 with pink buttons in both mitten hands on his lap; his phone (body #1E1E24) lies face-down on the sofa arm at his right. The TV shows the chase: the turquoise convertible weaves between pastel hotels while three dark-blue helicopters with spotlight cones #FFF3C4 chase it, red-and-blue flashes on the in-game minimap edge, six stars flashing top-right. At 7.0s the phone lights up showing only an envelope icon and a big red #E4572E +38%. THE GAME ON THE TV (must read instantly as the new open-world crime game set in a neon Florida): third-person camera behind a sleek low turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 racing down a palm-lined beachfront boulevard of pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A) under a hot pink-orange sunset sky (#FF7A59, #FF9ECD, #6C4AB6); magenta #FF2E93 and cyan #19E3E0 neon signs; the in-game HUD inside the TV picture: rectangular minimap bottom-left with a green health bar and a blue armor bar under it, money counter and SIX star icons top-right, objective line bottom-center; the in-game driver JASON_G5 is a white #FFFFFF soft-3D figure (same species as the hero) with ONE white backwards baseball cap; passenger/partner LUCIA_G6, when shown, has ONE white high bun. Only driving, chases and scenery are shown: no shooting, no blood, no weapons.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD over the picture; from 0.0 to 2.4s, while the game fills the frame, the game HUD (stars, money, minimap) is composited in editing, so keep the top-right and bottom-left corners free of the car and the helicopters. After the pull-back the game inside the TV may show a small in-game rectangular minimap bottom-left and six white stars top-right.

SPATIAL STAGING AT 0.0s: SHOT 1 opens INSIDE the game: the whole 16:9 frame IS the game picture, no TV bezel and no room visible: a third-person chase camera low behind the turquoise convertible driven by JASON_G5 on the neon beachfront boulevard, three dark-blue helicopters with spotlight cones above. HERO_V1 is off-screen on his sofa in front of the TV until the pull-back reveals his silhouette at the bottom-center foreground.

0.0–3.0s — THE CHASE ON THE TV: Full-screen game: the convertible drifts around a corner under the helicopters' sweeping spotlight cones, neon signs streak past, red and blue light flashes over the car. At 2.4s the camera pulls back fast through the glass of the TV, revealing the TV bezel, the dark apartment and HERO_V1's round-head silhouette leaning forward at the bottom-center foreground. Visible: JASON_G5 in the game, then the HERO_V1 silhouette. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — HIS REACTION: Hard cut to a medium close-up from the TV's position looking back at the sofa: HERO_V1 sits at screen-center, small feet dangling above the floor, both mitten hands gripping the controller in his lap, his giant head tilted, his two dot eyes wide and fixed on the camera (the TV); the red and blue flashes pulse across his white face and body. He does not move his feet. Visible: HERO_V1. DIALOGUE: at 3.6–6.2s HERO (voice HERO_V1), dry admiration: “Six stars. And he still makes it to dinner.”.

6.5–10.0s — THE REAL CHASE: Cut to a close-up of the phone on the sofa arm: at 7.0s it lights up with an envelope icon and a red +38%, buzzing against the cushion; the TV's red-blue flash keeps washing over it. HERO_V1's round head droops in at the screen-right edge, his left mitten hand lowering the controller. Visible: HERO_V1 (edge), phone. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 3.6–6.2s HERO: “Six stars. And he still makes it to dinner.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: the game's engine roar, siren wails and rotor thump from the TV (muffled by the room), a phone buzz at 7.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: Close-up of the lit phone on the sofa arm (red +38%), the hero's drooping round head at the screen-right edge, TV flashes red and blue on the cushion. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 2 opens on its own NEW starting frame, not this final frame: a low-angle shot from the floor looking up at the TV showing the convertible mid-air over a canal.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 1 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: the whole frame IS the open-world crime game picture (no TV bezel, no room): a low third-person chase camera behind a sleek turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 drifting on a palm-lined neon beachfront boulevard of pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A) at a hot pink-orange sunset (#FF7A59, #FF9ECD, #6C4AB6), magenta #FF2E93 and cyan #19E3E0 neon signs, three dark-blue helicopters above with bright spotlight cones #FFF3C4, red and blue light flashing on the asphalt. The driver JASON_G5 seen from behind: a pure-white #FFFFFF soft-3D figure (giant round head, narrow torso, mitten hands) with ONE white baseball cap worn backwards, nothing else. Stylized video-game rendering, glossy cars, saturated colors. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of the car and helicopters.

### CLIP 2 — VIDEO PROMPT

Clip 2 of 56 · Timeline 00:10–00:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; the only graphics allowed are the game picture and its small in-game HUD inside the TV screen.

STORY SO FAR: The game, close up. Jason throws the convertible off a ramp over a canal and the helicopters overshoot. Under a bridge the stars stop flashing and fade, and the minimap calms to teal: in the game the whole city forgets in twenty seconds. The hero watches with open envy. State carried in: it is still Friday night; the rent email is unread on the sofa arm.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. JASON_G5 — JASON, the in-game protagonist, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white baseball cap worn backwards. Height: about 15% taller than the hero. Laid-back and confident in a game; never speaks aloud in this film. PRESENCE: in the starting frame: JASON_G5. Appear or become visible later in the clip: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. On the TV: the turquoise #19C6C0 convertible launches off a ramp, flies over a canal of mint-green water, lands under a concrete bridge in deep shadow; the three helicopters #2B2F36 sweep spotlights over the empty road; the in-game stars flash, then turn steady, then fade one by one; the minimap edge turns from red-blue to calm teal. The hero's controller #2B2B33 is in his mitten hands. THE GAME ON THE TV (must read instantly as the new open-world crime game set in a neon Florida): third-person camera behind a sleek low turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 racing down a palm-lined beachfront boulevard of pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A) under a hot pink-orange sunset sky (#FF7A59, #FF9ECD, #6C4AB6); magenta #FF2E93 and cyan #19E3E0 neon signs; the in-game HUD inside the TV picture: rectangular minimap bottom-left with a green health bar and a blue armor bar under it, money counter and SIX star icons top-right, objective line bottom-center; the in-game driver JASON_G5 is a white #FFFFFF soft-3D figure (same species as the hero) with ONE white backwards baseball cap; passenger/partner LUCIA_G6, when shown, has ONE white high bun. Only driving, chases and scenery are shown: no shooting, no blood, no weapons.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: HUD STATE THIS CLIP: no overlay over the real-life picture. The game HUD appears only INSIDE the TV picture, as described in SETTING & PROPS.

SPATIAL STAGING AT 0.0s: Low angle from the floor looking up at the TV (screen-center, dark cabinet #2B2B33 below it); the sofa and HERO_V1 are not in frame until shot 3. At 7.0s the camera is on the sofa side: HERO_V1 sits at screen-center-left, leaning forward, both mitten hands on the controller, head tilted.

0.0–3.5s — THE JUMP: Static low angle: the convertible hits the ramp at the bottom of the TV, arcs across the screen over the canal, lands hard and slides under the bridge. Helicopters overshoot to screen-right. Visible: JASON_G5 on the TV. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — LOST: Close push-in on the TV: in the bridge shadow the six stars stop flashing, glow steady, then go out one by one; the red-blue minimap edge calms to teal #19C6C0. Visible: JASON_G5 on the TV. No dialogue in this shot; all mouths stay closed.

7.0–10.0s — THE DREAM: Medium close-up from the TV's position: HERO_V1 on the sofa, teal glow now on his face, leaning forward, his controller still in both mitten hands; his eyes wide and a little wistful. Visible: HERO_V1. DIALOGUE: at 7.2–9.7s HERO (voice HERO_V1), wistful, a little bitter: “Twenty seconds out of sight, and the whole city forgets.”.

EXACT SPOKEN DIALOGUE (summary): 7.2–9.7s HERO: “Twenty seconds out of sight, and the whole city forgets.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: engine roar, a rotor thump fading away, a soft calming game chime at 4.5s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 leaning forward on the sofa in the calm teal TV glow, controller in both mitten hands, eyes fixed ahead. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 3 opens on its own NEW starting frame, not this final frame: an extreme close-up of the hero's mitten thumb on a pink controller button.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 2 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a low-angle shot from the floor looking up at the big TV on its dark cabinet: on the screen the turquoise convertible is mid-air above a canal after leaving a ramp, three helicopters behind it, six flashing white stars top-right. JASON_G5: white #FFFFFF same species seen only on the TV screen, taller than the hero, ONE white backwards baseball cap, nothing else. Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. The big TV shows the open-world crime game: third-person camera behind a turquoise #19C6C0 sports convertible on a palm-lined neon beachfront of pastel Art Deco hotels at a pink-orange sunset; in-game HUD with a rectangular minimap bottom-left, six stars top-right; the driver JASON_G5 is a white figure with ONE white backwards cap. All people pure white #FFFFFF, soft 3D. No captions, logos or watermarks; the only graphics are the HUD or TV picture described. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 3 — VIDEO PROMPT

Clip 3 of 56 · Timeline 00:20–00:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; the only graphics allowed are the game picture and its small in-game HUD inside the TV screen.

STORY SO FAR: The hero presses a button and the game switches to Lucia, relaxing on a terrace over the ocean at sunset while Jason's convertible pulls up below: the partner, the boat and the tan. The hero compares it with his lease. State carried in: Jason has just escaped; the stars are gone.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. JASON_G5 — JASON, the in-game protagonist, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white baseball cap worn backwards. Height: about 15% taller than the hero. Laid-back and confident in a game; never speaks aloud in this film. LUCIA_G6 — LUCIA, the in-game partner, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white high bun on top-back of her head. Height: about 5% taller than the hero. Warm, sharp and self-assured in a game; never speaks aloud in this film. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: JASON_G5, LUCIA_G6. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. On the TV: a terrace above the ocean, pink-orange sunset #FF7A59, a cocktail glass #FF9ECD on the railing, a small yacht #F2D98B at a dock far below; LUCIA_G6 (white, ONE white high bun) leans on the railing facing the sea; the turquoise convertible pulls up on the street below with JASON_G5 (ONE white backwards cap) at the wheel. Calm game HUD inside the TV: no stars lit, minimap teal, money counter high. The hero's controller #2B2B33 has pink buttons. THE GAME ON THE TV (must read instantly as the new open-world crime game set in a neon Florida): third-person camera behind a sleek low turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 racing down a palm-lined beachfront boulevard of pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A) under a hot pink-orange sunset sky (#FF7A59, #FF9ECD, #6C4AB6); magenta #FF2E93 and cyan #19E3E0 neon signs; the in-game HUD inside the TV picture: rectangular minimap bottom-left with a green health bar and a blue armor bar under it, money counter and SIX star icons top-right, objective line bottom-center; the in-game driver JASON_G5 is a white #FFFFFF soft-3D figure (same species as the hero) with ONE white backwards baseball cap; passenger/partner LUCIA_G6, when shown, has ONE white high bun. Only driving, chases and scenery are shown: no shooting, no blood, no weapons.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: HUD STATE THIS CLIP: no overlay over the real-life picture. The game HUD appears only INSIDE the TV picture, as described in SETTING & PROPS.

SPATIAL STAGING AT 0.0s: Extreme close-up on the controller in the hero's mitten hands: his right mitten thumb rests on a pink button; the left hand holds the left grip; the lap, the sofa cushion and the TV glow soft behind. HERO_V1 is seated at screen-center-bottom, only his two hands and the lower edge of his round head visible.

0.0–2.5s — THE BUTTON: Static close-up: his right mitten thumb presses the pink button; a soft click. The TV's glow flips from teal to warm orange on his hands. Visible: HERO_V1 (hands). No dialogue in this shot; all mouths stay closed.

2.5–6.5s — LUCIA: Cut to the TV, slow push-in: the in-game camera swings to LUCIA_G6 on the terrace at sunset, cocktail glass on the railing; below, the convertible rolls in and JASON_G5 leans out of it. Visible: LUCIA_G6, JASON_G5 on the TV. No dialogue in this shot; all mouths stay closed.

6.5–10.0s — THE LEASE: Medium shot from the side of the sofa: HERO_V1 sits at screen-center, the orange sunset glow on his face, the controller lowered into his lap with both hands; he sighs and tilts his head. Visible: HERO_V1. DIALOGUE: at 6.6–9.9s HERO (voice HERO_V1), flat, self-pitying: “He has a partner, a boat and a tan. I have a lease.”.

EXACT SPOKEN DIALOGUE (summary): 6.6–9.9s HERO: “He has a partner, a boat and a tan. I have a lease.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a soft ocean ambience and distant music-free evening sounds from the game, the click of the button at 0.5s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 on the sofa in warm orange TV glow, controller lowered in his lap, head tilted, eyes on the TV. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 4 opens on its own NEW starting frame, not this final frame: a top-down view of the hero's mitten hand holding a phone showing three notifications on a gray-blue sofa.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 3 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: an extreme close-up of the hero's two mitten hands holding a dark controller with pink buttons, the right mitten thumb resting on a pink button, the bottom of his round white head just visible, warm teal TV glow on his hands in a dim apartment. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No captions, logos or watermarks; the only graphics are the HUD or TV picture described. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 4 — VIDEO PROMPT

Clip 4 of 56 · Timeline 00:30–00:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; the only graphics allowed are the game picture and its small in-game HUD inside the TV screen.

STORY SO FAR: Real life, the contrast. Friday night, the TV paused. The hero's phone shows his world: an email from his boss about unpaid pizza night, a bank app with a tiny balance, his mug, his calendar full of meetings, and the game menu proudly showing 412 hours played. State carried in: the rent email (+38%) already arrived.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. The hero holds the phone (body #1E1E24) in his right mitten hand with its notifications: a boss email with a pizza icon, a bank app with a tiny number and a shrugging-face icon; a blue #4A6FA5 mug with the printed text WORLD'S OKAYEST EMPLOYEE stands on the coffee table #A9835A; the wall calendar behind him is crammed with orange #E4572E meeting blocks; the paused TV menu shows a big 412 and a clock icon.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: HUD STATE THIS CLIP: no overlay over the real-life picture. The game HUD appears only INSIDE the TV picture, as described in SETTING & PROPS.

SPATIAL STAGING AT 0.0s: Top-down on the hero's right mitten hand holding the phone over his lap (his left mitten hand rests on the sofa cushion beside him), screen-center; the gray-blue sofa #46566E fills the background of the frame; only the hero's hand, arm and the lower part of his round head are visible at the top edge.

0.0–3.5s — THE NOTIFICATIONS: Static top-down: three notifications slide onto the phone screen one after another: the boss email with a pizza icon, the bank app with the tiny number, a calendar reminder. His mitten thumb scrolls them away. Visible: HERO_V1 (hand). No dialogue in this shot; all mouths stay closed.

3.5–7.0s — THE MUG: Cut to a low close-up of the blue mug on the coffee table with the readable text WORLD'S OKAYEST EMPLOYEE, the TV glow behind it; the hero's right mitten hand enters from screen-right, lifts the mug and the camera follows it up to his face as he takes one small sip. Visible: HERO_V1. DIALOGUE: at 4.2–5.8s HERO (voice HERO_V1), flat sarcasm: “A family. Unpaid.”.

7.0–10.0s — 412: Wide shot from beside the TV: HERO_V1 sits small on the sofa at screen-center, the paused TV menu on screen-left showing 412 and a clock icon, the calendar full of orange blocks on the wall behind him; he lowers the mug and his shoulders sink. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 4.2–5.8s HERO: “A family. Unpaid.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: phone notification pings at 0.5s, 1.5s and 2.5s, a small sip at 5.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 small on the sofa, mug in his right mitten hand lowered to his lap, paused TV menu showing 412 beside him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 5 opens on its own NEW starting frame, not this final frame: a wide shot from the TV side looking back at the hero on the sofa with the closed entrance door behind him.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 4 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a top-down view of the hero's right mitten hand holding a dark phone over his lap on a gray-blue sofa, three small notification cards on the phone screen (a pizza icon, a bank icon, a calendar icon), the lower part of his round white head at the top edge. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No captions, logos or watermarks; the only graphics are the HUD or TV picture described. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 5 — VIDEO PROMPT

Clip 5 of 56 · Timeline 00:40–00:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; the only graphics allowed are the game picture and its small in-game HUD inside the TV screen.

STORY SO FAR: The doorbell rings. Marco arrives with noodles and sees the TV paused on Jason and Lucia on a boat at sunset. He teases the hero about the 400 hours. State carried in: Friday night, the hero is on his sofa with the phone; nothing has been decided yet.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. JASON_G5 — JASON, the in-game protagonist, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white baseball cap worn backwards. Height: about 15% taller than the hero. Laid-back and confident in a game; never speaks aloud in this film. LUCIA_G6 — LUCIA, the in-game partner, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white high bun on top-back of her head. Height: about 5% taller than the hero. Warm, sharp and self-assured in a game; never speaks aloud in this film. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: MARCO_G1, JASON_G5, LUCIA_G6. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. The entrance door #8A6A4F is in the wall BEHIND the sofa; Marco carries a red #D8342B noodle box with chopsticks in his left mitten hand. The TV is paused on LUCIA_G6 (ONE white high bun) and JASON_G5 (ONE white backwards cap) on a small yacht #F2D98B at sunset in the game. THE GAME ON THE TV (must read instantly as the new open-world crime game set in a neon Florida): third-person camera behind a sleek low turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 racing down a palm-lined beachfront boulevard of pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A) under a hot pink-orange sunset sky (#FF7A59, #FF9ECD, #6C4AB6); magenta #FF2E93 and cyan #19E3E0 neon signs; the in-game HUD inside the TV picture: rectangular minimap bottom-left with a green health bar and a blue armor bar under it, money counter and SIX star icons top-right, objective line bottom-center; the in-game driver JASON_G5 is a white #FFFFFF soft-3D figure (same species as the hero) with ONE white backwards baseball cap; passenger/partner LUCIA_G6, when shown, has ONE white high bun. Only driving, chases and scenery are shown: no shooting, no blood, no weapons.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: HUD STATE THIS CLIP: no overlay over the real-life picture. The game HUD appears only INSIDE the TV picture, as described in SETTING & PROPS.

SPATIAL STAGING AT 0.0s: Wide shot from the TV's position looking back toward the sofa and the entrance door: HERO_V1 sits at screen-center on the sofa, facing the camera, phone in his lap; behind him the door is at screen-center background; the kitchenette is at screen-right and the window at screen-left. MARCO_G1 is not yet visible; the door is closed.

0.0–3.0s — DOORBELL: Static: a doorbell chimes; HERO_V1 tilts his giant head, puts the phone on the sofa arm with his right mitten hand and slides down off the sofa to the floor. The door behind him opens and MARCO_G1 enters, noodle box in his left mitten hand, and stops just inside. MARCO path: outside the door → two short steps in → stops beside the door. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — THE PAUSED SCREEN: Cut to a medium shot from the window side: MARCO_G1 walks to the end of the sofa and looks at the paused TV (Jason and Lucia on the boat at sunset) with his giant head tilted. HERO_V1 stands by the sofa arm at screen-left of Marco. Visible: MARCO_G1, HERO_V1, JASON_G5, LUCIA_G6 on the TV. DIALOGUE: at 3.4–5.6s MARCO (voice MARCO_G1), dry amusement: “Four hundred hours in Vice City?”; at 6.4–8.0s HERO (voice HERO_V1), defensive pride: “Four hundred and twelve.”.

6.5–10.0s — FOUR HUNDRED TWELVE: Two-shot at eye level: MARCO_G1 holds up the noodle box, HERO_V1 looks up at him and lifts his right mitten hand a little. Both stay in place. Visible: MARCO_G1, HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 3.4–5.6s MARCO: “Four hundred hours in Vice City?” | 6.4–8.0s HERO: “Four hundred and twelve.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a doorbell chime at 0.4s, the door opening, a soft rustle of the noodle box. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: MARCO_G1 and HERO_V1 face to face beside the sofa, noodle box in Marco's left mitten hand, the paused sunset on the TV behind them. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 6 opens on its own NEW starting frame, not this final frame: a close-up on a blank cream whiteboard with the hero's mitten hand holding a blue marker.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 5 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a wide shot from the TV side looking back toward the sofa and the entrance door in a dim apartment: the hero sits at the center of the gray-blue sofa facing the camera holding a phone in his lap, the closed door right behind him, the kitchenette with the cream fridge at screen-right. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No captions, logos or watermarks; the only graphics are the HUD or TV picture described. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 6 — VIDEO PROMPT

Clip 6 of 56 · Timeline 00:50–01:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action.

STORY SO FAR: THE DECISION. The hero takes a blue marker and writes JASON RULES on the whiteboard on the fridge: Partner, Wheels, Easy cash, Lose the stars, Sunset, and under it: No violence. Fun crimes only. State carried in: Marco is in the room eating noodles.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. The cream magnetic whiteboard #EFE6CF hangs on the fridge door; the hero holds a blue marker #2F6DB5 in his right mitten hand and its cap in his left; Marco sits on the sofa arm in the background with the noodle box in his left hand.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up on the whiteboard, the hero's right mitten hand at screen-center holding the uncapped marker, the board's blank cream surface filling the frame; the hero's round head enters at the top-left edge. MARCO_G1 is out of frame in shot 1, seated on the sofa arm behind the camera's right side.

0.0–3.5s — JASON RULES: Static close-up: the marker writes JASON RULES in blue capitals across the top of the whiteboard. Visible: HERO_V1 (hand and part of his head). No dialogue in this shot; all mouths stay closed.

3.5–7.5s — THE LIST: The camera slides down the board while the marker writes: 1 PARTNER, 2 WHEELS, 3 EASY CASH, 4 LOSE THE STARS, 5 SUNSET, then underlines NO VIOLENCE. FUN CRIMES ONLY. Visible: HERO_V1 (hand). No dialogue in this shot; all mouths stay closed.

7.5–10.0s — THE ANNOUNCEMENT: Wide from the sofa side: HERO_V1 at screen-left steps back from the board and caps the marker with his left hand, turning toward the room; MARCO_G1 sits on the sofa arm at screen-right, chopsticks in his right mitten hand, watching. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 7.7–9.7s HERO (voice HERO_V1), determined, a bit dramatic: “This weekend, I live like Jason.”.

EXACT SPOKEN DIALOGUE (summary): 7.7–9.7s HERO: “This weekend, I live like Jason.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: the squeak of the marker on the whiteboard, a soft game-UI chime at 7.5s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 beside the full whiteboard, marker capped, turned toward Marco on the sofa arm. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 7 opens on its own NEW starting frame, not this final frame: a medium shot at the fridge: Marco reading the whiteboard at the left, the hero looking up at him at the right.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 6 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up on a cream whiteboard on a fridge door, the hero's right mitten hand holding an uncapped blue marker at its top-left, the board blank and clean, the edge of his round white head in the corner, dim apartment. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 7 — VIDEO PROMPT

Clip 7 of 56 · Timeline 01:00–01:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action.

STORY SO FAR: Marco reads the board and points out the problem: Jason has Lucia, who is Lucia here? The hero stares at him. Marco refuses, then admits he has a car. State carried in: the whiteboard is full; Marco is still holding noodles.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. The whiteboard JASON RULES (1 PARTNER, 2 WHEELS, 3 EASY CASH, 4 LOSE THE STARS, 5 SUNSET, NO VIOLENCE. FUN CRIMES ONLY.) is on the fridge door; Marco holds the red #D8342B noodle box in his left mitten hand and chopsticks in his right.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot at the fridge: MARCO_G1 stands at screen-left in front of the whiteboard, reading it with his giant head tilted; HERO_V1 stands at screen-right beside him, small, hands at his sides, looking up. The kitchenette table #A9835A is at the right edge.

0.0–3.0s — WHO IS LUCIA: Static medium: Marco taps the board with his chopsticks (right hand) at item 1, then turns his head to the hero. Visible: MARCO_G1, HERO_V1. DIALOGUE: at 0.8–3.0s MARCO (voice MARCO_G1), dry: “Jason has Lucia. Who's Lucia here?”.

3.0–6.5s — THE LOOK: Cut to a close-up of HERO_V1 staring up at Marco without blinking for two seconds, then Marco's long exhale from the side. Marco's no. The hero lifts his right mitten hand toward the street window. Visible: HERO_V1, MARCO_G1 (edge). DIALOGUE: at 3.2–3.6s MARCO (voice MARCO_G1), flat: “No.”; at 5.0–6.3s HERO (voice HERO_V1), hopeful: “You have a car.”.

6.5–10.0s — THE CAR: Close-up of MARCO_G1: his eyes close, he sighs, and he lifts the noodle box slightly like a verdict. Visible: MARCO_G1. DIALOGUE: at 7.0–9.2s MARCO (voice MARCO_G1), deadpan: “One window works. It doesn't close.”.

EXACT SPOKEN DIALOGUE (summary): 0.8–3.0s MARCO: “Jason has Lucia. Who's Lucia here?” | 3.2–3.6s MARCO: “No.” | 5.0–6.3s HERO: “You have a car.” | 7.0–9.2s MARCO: “One window works. It doesn't close.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a chopstick tap on the board at 0.5s, the fridge hum. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: MARCO_G1 in close-up, eyes closed, noodle box held up like a verdict. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 8 opens on its own NEW starting frame, not this final frame: a low close-up from below on Marco's face looking down at his phone with a red badge icon.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 7 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot at the fridge: the tall friend stands at the left reading a whiteboard full of numbered capital-letter rules, chopsticks tapping it, the small hero stands at the right looking up at him, dim apartment. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 8 — VIDEO PROMPT

Clip 8 of 56 · Timeline 01:10–01:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action.

STORY SO FAR: Marco lowers his eyes and says okay, one weekend; the hero asks why; Marco says free noodles. They shake mitten hands. The audience sees Marco's phone: twelve declined delivery orders, a seed for later. State carried in: Marco has just agreed to be the driver.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. Marco's phone (body #1E1E24) shows a delivery-app icon with a red badge reading 12; the red #D8342B noodle box is on the kitchenette table.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up from below on MARCO_G1's face at screen-center, eyes cast down at the phone in his right mitten hand held low at the bottom-right; HERO_V1 is a small out-of-focus shape at the screen-left edge.

0.0–3.5s — THE PHONE: Static close-up: Marco looks at the phone (delivery-app icon, red badge 12), turns it face-down against his chest with his left mitten hand, and says yes. Visible: MARCO_G1, HERO_V1 (edge). DIALOGUE: at 1.0–2.8s MARCO (voice MARCO_G1), quiet resignation: “Okay. One weekend.”.

3.5–7.0s — WHY: Two-shot at eye level: HERO_V1 tilts his head at Marco and asks; Marco answers too fast and looks away. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 4.0–4.6s HERO (voice HERO_V1), curious: “Why?”; at 5.0–6.2s MARCO (voice MARCO_G1), too quick, avoiding: “Free noodles.”.

7.0–10.0s — THE DEAL: Low side view of the two right mitten hands meeting in a handshake between them at screen-center; the two giant heads above. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 1.0–2.8s MARCO: “Okay. One weekend.” | 4.0–4.6s HERO: “Why?” | 5.0–6.2s MARCO: “Free noodles.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a soft phone tap at 1.5s, a faint handshake rustle at 8.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: Two right mitten hands clasped between HERO_V1 and MARCO_G1, both heads tilted slightly toward each other. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 9 opens on its own NEW starting frame, not this final frame: the hero seen from behind facing a tall mirror, a phone in his hand, the friend reflected small on the sofa arm.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 8 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a low close-up from below on the tall friend's face looking down at a dark phone held low in his right mitten hand, the phone screen showing a delivery-app icon with a red badge, the small hero as a blurred shape at the left edge. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 9 — VIDEO PROMPT

Clip 9 of 56 · Timeline 01:20–01:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action.

STORY SO FAR: The hero practices pickup lines in front of the mirror from a note titled JASON RIZZ. Marco, on the sofa, can't believe it. State carried in: the deal is made; it is still Friday night.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. A tall mirror #6B7A8F on the closet door beside the entrance door; the hero holds his phone (body #1E1E24) with a note titled JASON RIZZ in his left mitten hand; Marco sits on the sofa arm with the noodle box.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Over-the-hero's-head shot into the mirror: HERO_V1 stands at screen-center facing the mirror, his reflection looking back, phone held up at chest level in his left mitten hand; MARCO_G1 is reflected small on the sofa arm at the right of the mirror, noodle box in his left hand.

0.0–3.5s — THE LINE: Static: HERO_V1 clears his throat, straightens, looks at his note and says the line to the mirror with a tiny tilt of the head. Visible: HERO_V1, MARCO_G1 (reflection). DIALOGUE: at 0.8–4.0s HERO (voice HERO_V1), trying to sound smooth: “Are you a getaway car? Because I'd go twenty over for you.”.

3.5–7.0s — NOBODY TALKS LIKE THAT: Cut to MARCO_G1 on the sofa arm, noodles halfway to his mouth, giving a flat look at the hero's back at screen-left. Visible: MARCO_G1, HERO_V1 (back). DIALOGUE: at 4.6–6.0s MARCO (voice MARCO_G1), flat: “Nobody talks like that.”; at 6.6–7.4s HERO (voice HERO_V1), defiant: “He does.”.

7.0–10.0s — HE DOES: Close-up of HERO_V1 turning from the mirror toward Marco and raising his right mitten hand in a small pointing gesture at the phone. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 0.8–4.0s HERO: “Are you a getaway car? Because I'd go twenty over for you.” | 4.6–6.0s MARCO: “Nobody talks like that.” | 6.6–7.4s HERO: “He does.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a quiet throat-clear at 0.4s, a noodle slurp at 5.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 turned toward Marco, right mitten hand pointing at the phone, the mirror behind him showing both of them. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 10 opens on its own NEW starting frame, not this final frame: a wide sunny boardwalk shot of the gray-blue hatchback at the curb, Marco inside, the hero standing at the passenger door.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 9 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: the hero seen from behind and slightly above facing a tall mirror, his reflection looking back, holding a phone in his left mitten hand, the tall friend reflected small on a sofa arm in the mirror eating from a red noodle box, dim apartment. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 10 — VIDEO PROMPT

Clip 10 of 56 · Timeline 01:30–01:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action.

STORY SO FAR: Saturday, 11 a.m. Sunset Bay. Mission 1, Wheels: the hero 'steals' Marco's car by climbing into the passenger seat and announcing a crime. Marco plays along flatly. State carried in: it is the next morning; the plan is on.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand; a dented gray-blue #8FA3B3 2011 compact hatchback (Marco's car, license plate with tiny orange letters LEONIDA) whose rear-left window is stuck half open. Marco's dented gray-blue #8FA3B3 hatchback is parked at the boardwalk curb, the front-passenger window stuck half open, license plate with tiny orange letters LEONIDA; Marco sits behind the wheel at the car's left, the hero climbs in on the right side.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Wide shot from the boardwalk looking at the car's front-right: the hatchback at screen-center, nose toward screen-left; HERO_V1 stands outside the front-passenger door at screen-right with his right mitten hand on the handle; MARCO_G1 is visible through the windshield in the driver's seat at screen-left of the door, both mitten hands on the wheel; palms and a pastel hotel behind.

0.0–3.0s — WHEELS: Static wide: HERO_V1 opens the passenger door with his right mitten hand, hops up (short legs) onto the seat and pulls the door closed. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

3.0–7.0s — I'M STEALING YOUR CAR: Interior two-shot through the windshield: HERO_V1 in the passenger seat at screen-left, MARCO_G1 in the driver's seat at screen-right (the car faces the camera), both eyes forward. They exchange the lines. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 3.0–4.2s HERO (voice HERO_V1), mock-dangerous: “I'm stealing your car.”; at 4.6–6.0s MARCO (voice MARCO_G1), deadpan: “You're in my passenger seat.”; at 6.4–7.2s HERO (voice HERO_V1), coaching: “Act scared.”.

7.0–10.0s — OH NO: Close-up on MARCO_G1, completely flat, then a cut back to HERO_V1 nodding with satisfaction. Visible: MARCO_G1, HERO_V1. DIALOGUE: at 7.6–8.2s MARCO (voice MARCO_G1), flat: “Oh no.”.

EXACT SPOKEN DIALOGUE (summary): 3.0–4.2s HERO: “I'm stealing your car.” | 4.6–6.0s MARCO: “You're in my passenger seat.” | 6.4–7.2s HERO: “Act scared.” | 7.6–8.2s MARCO: “Oh no.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: car door thunks, seagulls, the idle of a small engine. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: Close-up of HERO_V1 nodding happily in the passenger seat, MARCO_G1's flat profile beside him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 11 opens on its own NEW starting frame, not this final frame: a medium-wide boardwalk café shot: the detective reading at a small table on the right, the hero standing to the left of the empty chair.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 10 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a wide shot of a sunny neon-Florida boardwalk: a dented gray-blue hatchback at the curb, the tall friend visible through the windshield in the driver's seat, the small hero standing outside the front-passenger door with his right mitten hand on the handle, pastel hotels and royal palms behind. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 11 — VIDEO PROMPT

Clip 11 of 56 · Timeline 01:40–01:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action.

STORY SO FAR: Pickup line number one. At a boardwalk café the hero walks up to a woman reading a paperback and uses the opening line from his notes. She is a detective, off duty and in plain clothes, and she is not charmed. State carried in: Saturday morning; the hero is on Rule 3: get a Lucia.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. DETECTIVE_G2 — DETECTIVE REYES, plainclothes police detective (she): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white lanyard with a flat rectangular white badge hanging on her chest. Height: about 10% taller than the hero. Serious, controlled, observant; never jokes, never smiles; exact and patient; the least funny person in the film on purpose. PRESENCE: in the starting frame: HERO_V1, MARCO_G1, DETECTIVE_G2. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. DETECTIVE_V1 — feminine low-mid, level controlled tone, crisp General American consonants, slow deliberate cadence, flat professional delivery with no vocal smile. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand; a dented gray-blue #8FA3B3 2011 compact hatchback (Marco's car, license plate with tiny orange letters LEONIDA) whose rear-left window is stuck half open. A small outdoor café table #A9835A with two chairs #E6338A on the boardwalk; DETECTIVE_G2 sits with a paperback #7A5C45 open in her left mitten hand and a paper cup #D8342B in her right; Marco's hatchback is parked at the curb behind the hero.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium-wide at the café: DETECTIVE_G2 sits at the table at screen-right, facing screen-left, the paperback held up; the empty chair at screen-center; HERO_V1 stands at screen-left four steps from the table; the gray-blue hatchback sits at the curb in the background at far screen-left with MARCO_G1 visible at its open window.

0.0–3.5s — THE APPROACH: HERO_V1 walks four short steps from the curb to the empty chair, stops, straightens and delivers his line with a pointing right mitten hand. Visible: HERO_V1, DETECTIVE_G2, MARCO_G1 (background). DIALOGUE: at 0.8–3.4s HERO (voice HERO_V1), trying to be smooth: “Are you a cop? You can arrest me any time.”.

3.5–7.5s — THE DETECTIVE: Close-up on DETECTIVE_G2: she lowers the paperback with her left mitten hand until her two flat dot eyes look at him over it; she says her line without any expression. Visible: DETECTIVE_G2. DIALOGUE: at 4.2–7.2s DETECTIVE (voice DETECTIVE_G2), flat, professional: “I'm a detective. Please don't say that to a detective.”.

7.5–10.0s — THE REACTION: Cut to HERO_V1 with his head drooping, eyes down; behind him at far screen-left MARCO_G1 in the car window covers his face with his left mitten hand. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 0.8–3.4s HERO: “Are you a cop? You can arrest me any time.” | 4.2–7.2s DETECTIVE: “I'm a detective. Please don't say that to a detective.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: seagulls, a page turn at 3.6s, a car idle. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 with a drooping head at the café table, DETECTIVE_G2 raising her paperback again at screen-right, MARCO_G1 hiding his face behind in the car window. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 12 opens on its own NEW starting frame, not this final frame: a medium shot of a souvenir kiosk with a coral and yellow awning: the vendor folding a shirt behind the counter, the hero in front of the rack of navy caps.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 11 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium-wide shot at an outdoor boardwalk café: a woman detective seated at a small table at screen-right reading a paperback (ONE white lanyard with a badge on her chest), an empty chair at center, the small hero standing at screen-left, a gray-blue hatchback at the curb far behind with Marco at its window. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. DETECTIVE_G2: white #FFFFFF same species, a bit taller than the hero, ONE white lanyard with a flat rectangular white badge on her chest, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 12 — VIDEO PROMPT

Clip 12 of 56 · Timeline 01:50–02:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action.

STORY SO FAR: The first crime. At the souvenir kiosk the hero snatches one navy souvenir cap and sprints off. The vendor does not chase him; he calmly names the price and takes out his phone to call the police. State carried in: the pickup failed; it is Saturday late morning.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. VENDOR_G4 — VENDOR, owner of the souvenir kiosk: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white sun-visor band with a short brim on his forehead. Height: about 5% taller than the hero, slightly stooped. Older, calm, dry and kind underneath; arranges caps in perfect rows; has seen everything on this boardwalk. PRESENCE: in the starting frame: HERO_V1, VENDOR_G4. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): VENDOR_V1 — older masculine mid-low, gravelly warm tone, General American, slow unhurried cadence, dry understatement. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand; a dented gray-blue #8FA3B3 2011 compact hatchback (Marco's car, license plate with tiny orange letters LEONIDA) whose rear-left window is stuck half open. A small souvenir kiosk with a coral #FF6B5E and yellow #FFD23F striped awning, a counter #B88A5A with a rack of navy #1F3A5F baseball caps (each with a small orange #FF8A3D sun-over-waves emblem, price tag $14.99), a rack of pastel T-shirts #F78FB3 on the left; VENDOR_G4 stands behind the counter at the left, folding a shirt with both mitten hands; a phone #1E1E24 lies on the counter.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from the boardwalk toward the kiosk: the counter at screen-center, VENDOR_G4 behind it at screen-left with his back half-turned, the cap rack at screen-right on the counter; HERO_V1 stands on the boardwalk in front of the counter at screen-right, hands at his sides, eyes on the caps.

0.0–3.0s — EYES ON THE CAP: Static medium: HERO_V1 looks at the vendor's turned back, then at the caps; he takes one slow step to the cap rack. Visible: HERO_V1, VENDOR_G4. No dialogue in this shot; all mouths stay closed.

3.0–5.5s — THE GRAB: Close-up on the hero's right mitten hand lifting one navy cap off the rack; he turns and runs off screen-right with short fast steps, cap held in his right hand. Visible: HERO_V1, VENDOR_G4 (blurred background). No dialogue in this shot; all mouths stay closed.

5.5–10.0s — FOURTEEN NINETY-NINE: Cut to VENDOR_G4 behind the counter turning calmly, folding the shirt, then picking up the phone with his right mitten hand and raising it to where his ear would be (the phone against the side of his head). His face stays calm and dry. Visible: VENDOR_G4. DIALOGUE: at 6.0–8.0s VENDOR (voice VENDOR_G4), dry, unbothered: “Sir. That's fourteen ninety-nine.”; at 8.2–9.6s VENDOR (voice VENDOR_G4), calm: “I'm calling the police.”.

EXACT SPOKEN DIALOGUE (summary): 6.0–8.0s VENDOR: “Sir. That's fourteen ninety-nine.” | 8.2–9.6s VENDOR: “I'm calling the police.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: the creak of the cap rack, quick footsteps, a phone key tone at 8.0s, a soft game-UI chime at 5.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: VENDOR_G4 behind the counter with the phone to his head, calm, a gap in the cap rack beside him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 13 opens on its own NEW starting frame, not this final frame: a wide shot from in front of the gray-blue hatchback: Marco looking back, the hero running toward the car with a navy cap.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 12 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot of a small boardwalk souvenir kiosk with a coral and yellow striped awning: the older vendor (ONE white sun-visor band on his forehead) folds a pastel shirt behind the counter at left with his back half-turned, a rack of navy baseball caps on the counter at right, the small hero standing in front of the rack looking at the caps. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). VENDOR_G4: white #FFFFFF same species, slightly taller and a little stooped, ONE white sun-visor band with a short brim on his forehead, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 13 — VIDEO PROMPT

Clip 13 of 56 · Timeline 02:00–02:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car. The stolen cap is a navy #1F3A5F BASEBALL cap with a soft round crown, a curved bill and a small orange sun, never a police or captain's cap.

STORY SO FAR: The getaway. The hero runs to Marco's car with the cap and dives head first through the jammed-open front-passenger window, legs sticking out. Marco drives off at exactly the speed limit. The hero celebrates his one star. State carried in: the vendor is already calling the police.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. VENDOR_G4 — VENDOR, owner of the souvenir kiosk: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white sun-visor band with a short brim on his forehead. Height: about 5% taller than the hero, slightly stooped. Older, calm, dry and kind underneath; arranges caps in perfect rows; has seen everything on this boardwalk. PRESENCE: in the starting frame: HERO_V1, MARCO_G1, VENDOR_G4. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand; a dented gray-blue #8FA3B3 2011 compact hatchback (Marco's car, license plate with tiny orange letters LEONIDA) whose front-passenger window (front door on the car's RIGHT side, away from the steering wheel) is jammed open: the glass is stuck low in the door with only a narrow crooked strip showing; every other window stays closed. Marco's gray-blue #8FA3B3 hatchback is at the curb, engine idling, front-passenger window jammed open; the navy #1F3A5F cap is in the hero's left mitten hand; the kiosk with the coral and yellow awning is visible far behind the car at screen-right with VENDOR_G4 tiny beside it.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Wide shot from in front of the car: the hatchback at screen-center facing the camera; MARCO_G1 in the driver's seat (screen-right through the windshield), both mitten hands on the wheel, his face turned toward screen-left to the running hero; HERO_V1 runs in from screen-left toward the passenger side at screen-left of the car. ON SCREEN: the car is seen in a slight front three-quarter view, its nose toward the camera and slightly to screen-right, so the front-passenger door with the jammed-open window is visible on the screen-left side of the car and the driver's side is on the screen-right side.

0.0–3.0s — THE RUN: HERO_V1 runs four short steps from screen-left to the passenger side, cap in his left hand; MARCO_G1 watches him come, both mitten hands staying on the wheel. At 2.8s HERO_V1 hops toward the front-passenger window. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — THE DIVE: Side view of the car's right side, its nose toward screen-right: HERO_V1 is already halfway through the jammed-open front-passenger window: his head, torso and arms are inside the car and only his two short legs stick out of the window and kick; he wriggles forward and both legs slide inside. The door stays closed and the car does not move. MARCO_G1 sits upright at the wheel beyond him. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

6.5–10.0s — ONE STAR: Front view through the windshield, the same seats as in shot 1: HERO_V1 now sits upright in the front passenger seat at screen-left, the navy cap held up in his left mitten hand; MARCO_G1 is at the wheel at screen-right; the car rolls calmly toward the camera along the boardwalk drive and the kiosk with the tiny vendor stays far behind the car. Visible: MARCO_G1, HERO_V1, VENDOR_G4 (tiny). DIALOGUE: at 7.0–8.4s HERO (voice HERO_V1), breathless triumph: “One star! I'm Jason.”; at 8.6–9.4s MARCO (voice MARCO_G1), flat: “That's a cap.”.

EXACT SPOKEN DIALOGUE (summary): 7.0–8.4s HERO: “One star! I'm Jason.” | 8.6–9.4s MARCO: “That's a cap.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: running footsteps, a soft scrape at the window frame, the engine pulling away. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: front view through the windshield: HERO_V1 upright in the front passenger seat at screen-left with the navy cap in his raised left mitten hand, MARCO_G1 flat-faced at the wheel at screen-right. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 14 opens on its own NEW starting frame, not this final frame: a medium-wide shot at the kiosk: the vendor behind his counter at the right, a navy police cruiser parked at the curb at the left with the patrol officer beside it.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 13 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a wide slight front three-quarter shot of a dented gray-blue hatchback at a boardwalk curb, license plate LEONIDA, its front-passenger window (on the screen-left side of the car) jammed open with the glass stuck low in the door and all other windows closed, the tall friend in the driver's seat at the right side of the windshield with both hands on the wheel, his face turned toward the running hero, the small hero running toward the passenger side from the left holding a navy cap in his right mitten hand, a souvenir kiosk far behind. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. VENDOR_G4: white #FFFFFF same species, slightly taller and a little stooped, ONE white sun-visor band with a short brim on his forehead, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 14 — VIDEO PROMPT

Clip 14 of 56 · Timeline 02:10–02:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze. The kiosk is mint-green with a coral and yellow awning and navy BASEBALL caps on the rack; PATROL_G3 wears one WHITE peaked police cap and nothing else, his body is bare; VENDOR_G4 wears one WHITE sun-visor band that is open on top, so the round top of his bare head is visible above it.

STORY SO FAR: The police take it seriously. A patrol officer pulls up at the kiosk, takes the vendor's statement in a notebook and radios the car description and plate. There is not a joke in this clip. State carried in: the hero and Marco have driven away; the hero is not in this clip.

CHARACTER LOCK: PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. VENDOR_G4 — VENDOR, owner of the souvenir kiosk: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white sun-visor band with a short brim on his forehead. Height: about 5% taller than the hero, slightly stooped. Older, calm, dry and kind underneath; arranges caps in perfect rows; has seen everything on this boardwalk. PRESENCE: in the starting frame: VENDOR_G4, PATROL_G3. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): VENDOR_V1 — older masculine mid-low, gravelly warm tone, General American, slow unhurried cadence, dry understatement. PATROL_V1 — masculine low baritone, firm clear resonance, General American, official measured cadence, steady volume, no sarcasm. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand. A navy #1B2A49 police cruiser with silver-white #C0C6CF front doors, roof light bar dark, no readable text, is parked at the kiosk curb; PATROL_G3 holds a small notebook #2B2B33 in his left mitten hand and a pen in his right; in shot 3 he uses a small black #1E1E24 handheld radio; the cap rack shows one gap.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium-wide: the kiosk counter at screen-right with VENDOR_G4 behind it facing screen-left, a phone just lowered in his right mitten hand; a navy cruiser is parked at the curb at screen-left with all doors closed; PATROL_G3 stands beside it at screen-left, facing the kiosk, a small dark notebook in his left mitten hand and a pen in his right.

0.0–3.5s — THE CRUISER: Static: the cruiser stays parked; PATROL_G3 walks calmly toward the kiosk (cruiser → three steps to screen-center), stops in front of the counter and gives the vendor a short nod; VENDOR_G4 puts his phone down on the counter. Visible: PATROL_G3, VENDOR_G4. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — THE STATEMENT: Over-the-shoulder on PATROL_G3 writing in the notebook; VENDOR_G4 points with his right mitten hand along the boardwalk toward where the car went. Visible: PATROL_G3, VENDOR_G4. DIALOGUE: at 3.8–5.6s VENDOR (voice VENDOR_G4), calm: “He ran. That's why I called.”.

7.0–10.0s — THE PLATE: Close-up of PATROL_G3 holding a small black handheld radio near his mouth in his right mitten hand and reading the description from the notebook in his left, then a slow turn to look along the boardwalk. Visible: PATROL_G3. DIALOGUE: at 7.2–9.4s PATROL (voice PATROL_G3), official, into the radio: “Gray hatchback. One window open. Plate read.”.

EXACT SPOKEN DIALOGUE (summary): 3.8–5.6s VENDOR: “He ran. That's why I called.” | 7.2–9.4s PATROL: “Gray hatchback. One window open. Plate read.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: calm footsteps on the planks, gulls, a radio click and static at 7.1s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: PATROL_G3 in profile at screen-center, radio in his right mitten hand, looking along the boardwalk where the car went. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 15 opens on its own NEW starting frame, not this final frame: an interior view from the dashboard of the hatchback looking back at both faces in a neon car-wash tunnel, the hero with eyes closed, Marco at the wheel.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 14 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium-wide shot at a boardwalk souvenir kiosk: the older vendor (ONE white sun-visor band) behind the counter at right holding a dark phone low in his right mitten hand, the cap rack with one gap, a navy police cruiser with a silver stripe parked at the curb at left, and beside it at left the tall patrol officer (ONE white peaked police cap) facing the kiosk with a small dark notebook in his left mitten hand. PATROL_G3: white #FFFFFF same species, clearly taller than the hero, ONE white peaked police cap, nothing else. VENDOR_G4: white #FFFFFF same species, slightly taller and a little stooped, ONE white sun-visor band with a short brim on his forehead, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7; cruiser #1B2A49, stripe #C0C6CF, awning #FF6B5E / #FFD23F. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 15 — VIDEO PROMPT

Clip 15 of 56 · Timeline 02:20–02:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: cool cyan car-wash light, the same black car interior, HERO_V1 at screen-left and MARCO_G1 at screen-right in every shot. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: Losing the stars, game style. The hero makes Marco drive into the 'Spray & Shine' car wash because in the game a car wash clears your wanted level. Inside the tunnel he shuts his eyes and waits for the stars to clear while water pours in through the window that does not close. State carried in: they have fled the kiosk; the hero is sure the police are after him.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Inside the 'Spray & Shine' car-wash tunnel: turquoise #1FB5C9 walls with neon cyan strips, giant spinning brushes (magenta #E6338A and cyan #19B8D6), pastel pink #FFD1E8 and pale blue #B9E8FF foam, water jets, a wet concrete floor #4C5563; outside the exit arch a sunny neon-Florida street with palms. Marco's gray-blue #8FA3B3 hatchback rolls slowly along the car-wash conveyor; the front-passenger window (car's RIGHT side) is jammed open, its glass stuck low in the door, every other window closed; pink #FFD1E8 and blue #B9E8FF foam slides down the closed rear windows.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: tunnel #1FB5C9, brushes #E6338A / #19B8D6, foam #FFD1E8 / #B9E8FF, floor #4C5563, hatchback #8FA3B3. Lighting: cool cyan tunnel light #7FEFFF from the neon strips, bright daylight at the exit, medium contrast, wet reflections only on the floor.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Interior view from the dashboard looking back at both faces: HERO_V1 sits in the front passenger seat at screen-left, hands on his knees, eyes closed; MARCO_G1 sits in the driver's seat at screen-right, both mitten hands on the steering wheel. ON SCREEN: the jammed-open front-passenger window is at the screen-left edge right beside HERO_V1, Marco's own closed window is at the screen-right edge, the empty back seat and the rear window are between them. The turquoise tunnel wall, foam and spinning brushes are visible outside the windows. Both have plain dark car seat belts across their bodies, as in the starting frame. The camera never leaves the car.

0.0–3.5s — PAY-N-SPRAY: Static, exactly the view of the starting frame: the car rolls slowly deeper into the tunnel, neon cyan light slides over both white faces, foam runs down the closed rear windows and the giant brushes spin closer outside; HERO_V1 keeps his eyes closed, MARCO_G1 looks straight ahead. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — STARS CLEARING: The same view with a slow gentle push-in: giant magenta #E6338A and cyan #19B8D6 brushes spin outside the windows; HERO_V1 keeps his eyes closed and whispers; MARCO_G1 turns his eyes to the jammed-open front-passenger window beside HERO_V1. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 4.0–5.6s HERO (voice HERO_V1), eyes closed, serene: “Stars... clearing.”; at 6.2–7.0s MARCO (voice MARCO_G1), flat: “The window.”.

7.0–10.0s — THE WINDOW: Close-up on HERO_V1 at screen-center from the same side, the jammed-open front-passenger window right behind him at screen-left: a jet of water and foam bursts in through it and soaks HERO_V1's head and shoulders; his eyes snap open. Visible: HERO_V1, MARCO_G1 (edge). No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 4.0–5.6s HERO: “Stars... clearing.” | 6.2–7.0s MARCO: “The window.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: water jets, whirring brushes, a soft game-UI tick at 8.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 soaked in the passenger seat, eyes wide open, foam on his round head; MARCO_G1 beside him staring ahead. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 16 opens on its own NEW starting frame, not this final frame: a wide shot from the street in front of the car-wash exit: the wet hatchback facing the camera in sunlight, the hero cheering with both arms up, Marco holding a receipt.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 15 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: an interior view from the dashboard of a small hatchback looking back at both faces inside a neon car-wash tunnel: the small hero in the front passenger seat at left, hands on his knees, eyes closed, the front-passenger window beside him at the left edge jammed open with its glass stuck low in the door; the tall friend at right with both mitten hands on the steering wheel, his own window closed; an empty back seat between them, pink and blue foam and magenta and cyan brushes outside the windows. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: neon car-wash tunnel, turquoise #1FB5C9 walls, magenta #E6338A and cyan #19B8D6 brushes, pink #FFD1E8 and blue #B9E8FF foam; tunnel #1FB5C9, foam #FFD1E8 / #B9E8FF. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 16 — VIDEO PROMPT

Clip 16 of 56 · Timeline 02:30–02:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car. The stolen cap is a navy #1F3A5F BASEBALL cap with a soft round crown, a curved bill and a small orange sun, never a police or captain's cap. The receipt reads 14.99 and the license plate reads LEONIDA.

STORY SO FAR: The payoff. They exit the car wash into sunlight, shining and dripping. No police at all. The hero is sure it worked. Marco points out that the police were never here and that the receipt for the wax is the same price as the cap. State carried in: the hero is soaked.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Outside, on a sunny empty neon-Florida street #4C5563 right in front of the exit arch of the 'Spray & Shine' car wash: behind the car the round turquoise #1FB5C9 arch with cyan neon strips and a glimpse of magenta #E6338A brushes, pastel hotels (pink #F78FB3, mint #8FE3C0) and royal palms #2E8B57 around, clear sky #7FD3F7. Marco's hatchback sits just past the car-wash exit arch, gleaming wet, its front-passenger window (car's RIGHT side) still jammed open and dripping, every other window closed; a receipt #F0E9D6 printed with the amount 14.99 hangs from Marco's right mitten hand; the navy #1F3A5F cap lies on the dashboard.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: tunnel #1FB5C9, brushes #E6338A / #19B8D6, foam #FFD1E8 / #B9E8FF, floor #4C5563, hatchback #8FA3B3. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, medium-high contrast, warm-neutral white balance; only the arch behind the car glows cyan; wet reflections only on the car and the ground.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Front three-quarter shot from the sunny street looking back at the car and the exit arch behind it: the hatchback at screen-center, its nose toward the camera and slightly to screen-right, MARCO_G1 in the driver's seat at screen-right holding the receipt up behind the windshield with his right mitten hand, HERO_V1 in the passenger seat at screen-left beside the jammed-open front-passenger window, a wet shine on his round head, both arms in the air.

0.0–3.0s — THE EXIT: The hatchback rolls slowly toward the camera out of the arch into daylight, dripping; the street is empty. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — NO COPS: Two-shot through the windshield, HERO_V1 at screen-left and MARCO_G1 at screen-right: HERO_V1 throws both arms up, MARCO_G1 stays flat and glances at the mirror; his own window stays closed. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 3.0–4.2s HERO (voice HERO_V1), triumphant: “It worked! Stars gone!”; at 4.4–6.0s MARCO (voice MARCO_G1), flat: “There were no cops here.”.

6.5–10.0s — THE RECEIPT: Close-up through the windshield on MARCO_G1's flat face at screen-center as he speaks, his right mitten hand holding the receipt that reads 14.99 beside his cheek, the navy cap on the dashboard in front of him. Visible: MARCO_G1. DIALOGUE: at 6.8–9.6s MARCO (voice MARCO_G1), dry, precise: “You stole a cap. The car wash cost the same.”.

EXACT SPOKEN DIALOGUE (summary): 3.0–4.2s HERO: “It worked! Stars gone!” | 4.4–6.0s MARCO: “There were no cops here.” | 6.8–9.6s MARCO: “You stole a cap. The car wash cost the same.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: dripping water, the engine idling, a sparrow, a soft game-UI chime at 0.8s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: Close-up on MARCO_G1's flat face with the receipt reading 14.99 in his right mitten hand beside his cheek, the navy cap on the dashboard in front of him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 17 opens on its own NEW starting frame, not this final frame: a close-up of the hero's phone in his two mitten hands with a video on its screen, the sunny beach blurred behind.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 16 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a front three-quarter shot from a sunny street of a wet gleaming gray-blue hatchback (license plate LEONIDA) that has just rolled out of a neon car-wash exit arch, the tall friend in the driver's seat at right holding up a printed receipt behind the windshield, the small hero in the passenger seat at left with both arms in the air beside the jammed-open front-passenger window (glass stuck low in the door, all other windows closed), palms and pastel hotels around. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: bright sunny street, turquoise #1FB5C9 car-wash arch with cyan neon behind the car, pastel hotels, palms, sky #7FD3F7; hatchback #8FA3B3, receipt #F0E9D6 printed 14.99, a navy #1F3A5F cap on the dashboard. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 17 — VIDEO PROMPT

Clip 17 of 56 · Timeline 02:40–02:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car. The stolen cap is a navy #1F3A5F BASEBALL cap with a soft round crown, a curved bill and a small orange sun, never a police or captain's cap. On the phone the running figure carries the cap in his hand, his head is bare. The phone text reads exactly NPC SPEEDRUN and 4.1K.

STORY SO FAR: The video. On a bench by the beach the hero finds a vertical clip of himself running with the cap: 4,100 views, captioned NPC speedrun. He thinks he is trending. Marco looks at his own phone and quietly hides it: twelve declined delivery orders.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1 (hands only). Become visible later in the clip: MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand; a dented gray-blue #8FA3B3 2011 compact hatchback (Marco's car, license plate with tiny orange letters LEONIDA) whose front-passenger window (front door on the car's RIGHT side, away from the steering wheel) is jammed open: the glass is stuck low in the door with only a narrow crooked strip showing; every other window stays closed. A pink #F78FB3 bench on the boardwalk by the sand with a gator-crossing sign #F2C94C behind it; the hero's phone (body #1E1E24) in both his mitten hands showing a shaky vertical video with a views counter; Marco's phone in his left mitten hand.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up from HERO_V1's own point of view: his two white mitten hands hold the dark phone upright at screen-center, its screen facing the camera; only his hands are visible; the sunny beach and palms are blurred behind the phone. HERO_V1 sits on the pink bench at screen-left and MARCO_G1 on the same bench at screen-right; both faces are first seen in shot 2.

0.0–3.5s — TRENDING: Static, the view of the starting frame: on the phone the shaky video of a small white figure running with a navy cap, a counter reading 4.1K, a caption NPC SPEEDRUN. Visible: HERO_V1 (hands). No dialogue in this shot; all mouths stay closed.

3.5–7.0s — PROUD: Cut to a medium two-shot from in front of the bench, HERO_V1 at screen-left with the phone now lowered in his lap, MARCO_G1 at screen-right: HERO_V1 beams and tilts his head; MARCO_G1 stares at the sand, unimpressed. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 4.0–5.2s HERO (voice HERO_V1), delighted: “I'm trending.”.

7.0–10.0s — TWELVE ORDERS: Close-up of MARCO_G1's phone screen showing a delivery-app icon with a red badge 12; he flips it face-down against his knee with his right mitten hand when HERO_V1 turns. Visible: MARCO_G1 (hands), HERO_V1 (edge). No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 4.0–5.2s HERO: “I'm trending.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: gulls, distant surf, the soft tap of a phone being flipped at 9.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: MARCO_G1's phone flipped face-down on his knee under his right mitten hand, HERO_V1 beaming at screen-left. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 18 opens on its own NEW starting frame, not this final frame: a medium two-shot across a beach bar at golden hour: the detective on a stool at right, the hero at left.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 17 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up from the hero's own point of view: his two white mitten hands hold a dark phone upright at the center, its screen facing the camera and showing a vertical video of a small white round-headed figure running on a boardwalk with a navy cap in his hand, a views counter reading 4.1K and the caption NPC SPEEDRUN; behind the phone a sunny beach and royal palms, softly blurred. Only the two hands of the hero are visible, no faces and no other people. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 18 — VIDEO PROMPT

Clip 18 of 56 · Timeline 02:50–03:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: low golden-hour sun #FFB066 from screen-left, long soft shadows, medium-high contrast, warm white balance.

STORY SO FAR: Pickup line number two. At a beach bar at golden hour the hero spots the detective again and tries a second line. She recognizes him: the cap video. She photographs him with her phone and gives him her card with a warning. State carried in: Saturday late afternoon.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. DETECTIVE_G2 — DETECTIVE REYES, plainclothes police detective (she): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white lanyard with a flat rectangular white badge hanging on her chest. Height: about 10% taller than the hero. Serious, controlled, observant; never jokes, never smiles; exact and patient; the least funny person in the film on purpose. PRESENCE: in the starting frame: HERO_V1, DETECTIVE_G2. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. DETECTIVE_V1 — feminine low-mid, level controlled tone, crisp General American consonants, slow deliberate cadence, flat professional delivery with no vocal smile. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A beach bar at golden hour on the Sunset Bay beachfront: a wooden bar #8C5A3A with magenta #E6338A stools, a thatched roof #C9A66B, string lights #FFD27A, neon palm-tree icon #19E3E0, pastel Art Deco hotel behind, palms, orange-pink sunset sky #FF9E5E to #FF7AA8, a small café table #A9835A with a paperback book. A beach bar with a wooden bar #8C5A3A and magenta #E6338A stools; DETECTIVE_G2 sits on a stool with a paper cup #D8342B in her left mitten hand and her phone #1E1E24 in her right; a small business card #F0E9D6 lies on the bar.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: bar #8C5A3A, stools #E6338A, thatch #C9A66B, string lights #FFD27A, sky #FF9E5E / #FF7AA8, neon cyan #19E3E0. Lighting: low golden-hour sun #FFB066 from screen-left, long soft shadows, medium-high contrast, warm white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium two-shot across the bar: DETECTIVE_G2 on a stool at screen-right facing screen-left; HERO_V1 stands at screen-left at the bar, small, both mitten hands on the bar edge; the sunset glows behind them; the bar counter runs along the bottom of the frame.

0.0–4.1s — LINE NUMBER TWO: Static: HERO_V1 leans on the bar, takes a breath and says his second line. Visible: HERO_V1, DETECTIVE_G2. DIALOGUE: at 0.6–4.0s HERO (voice HERO_V1), trying smooth: “Are you a heist? Because I've been planning you all weekend.”.

4.1–7.0s — THE PHOTO: Close-up on DETECTIVE_G2: she raises her phone in her right mitten hand and takes a photo of him; flat, no smile. Visible: DETECTIVE_G2. DIALOGUE: at 4.4–5.4s DETECTIVE (voice DETECTIVE_G2), flat: “That's the cap video.”.

7.0–10.0s — THE CARD: Over the bar: she slides the small card toward him with her left mitten hand; HERO_V1 takes it with his right mitten hand and holds it up. Visible: DETECTIVE_G2, HERO_V1. DIALOGUE: at 7.4–9.6s DETECTIVE (voice DETECTIVE_G2), even, serious: “If you're planning anything else, don't.”.

EXACT SPOKEN DIALOGUE (summary): 0.6–4.0s HERO: “Are you a heist? Because I've been planning you all weekend.” | 4.4–5.4s DETECTIVE: “That's the cap video.” | 7.4–9.6s DETECTIVE: “If you're planning anything else, don't.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: surf, a phone camera shutter click at 5.0s, a paper cup set down at 7.5s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 holding the small card up in his right mitten hand, DETECTIVE_G2 steady at screen-right. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 19 opens on its own NEW starting frame, not this final frame: a medium two-shot beside the hatchback at dusk: the hero holding a card up, Marco with arms crossed.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 18 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium two-shot across a wooden beach bar at golden hour: the woman detective (ONE white lanyard with a badge) on a magenta stool at right holding a paper cup, the small hero standing at left with both hands on the bar, a pink-orange sunset behind them. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). DETECTIVE_G2: white #FFFFFF same species, a bit taller than the hero, ONE white lanyard with a flat rectangular white badge on her chest, nothing else. Setting and light: beach bar at golden hour, wooden bar #8C5A3A, magenta stools #E6338A, sky #FF9E5E to #FF7AA8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 19 — VIDEO PROMPT

Clip 19 of 56 · Timeline 03:00–03:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: dusk, pink-orange sky #FF9E5E to #FF7AA8, low warm light from screen-left, first magenta and cyan neon glow, medium contrast, soft long shadows. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: The hero reads the card as a love sign. Marco corrects him: she gave it to him because he is a suspect. The hero declares tonight's mission: a real wheel. State carried in: dusk begins; the detective has left.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand; a dented gray-blue #8FA3B3 2011 compact hatchback (Marco's car, license plate with tiny orange letters LEONIDA) whose front-passenger window (front door on the car's RIGHT side, away from the steering wheel) is jammed open: the glass is stuck low in the door with only a narrow crooked strip showing; every other window stays closed. The detective's small card #F0E9D6 in the hero's right mitten hand; Marco's hatchback #8FA3B3 beside them at the curb with the cap on the dashboard; the sky turning pink-orange; neon signs starting to glow.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: dusk, pink-orange sky #FF9E5E to #FF7AA8, low warm light from screen-left, first magenta and cyan neon glow, medium contrast, soft long shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium two-shot at the car's hood: HERO_V1 stands at screen-left holding the card up toward the sky, MARCO_G1 stands at screen-right with his arms crossed, giant head tilted down at the hero; the hatchback fills the background; palms and neon behind.

0.0–3.5s — SHE LIKES ME: Static: HERO_V1 holds the card up with a dreamy tilt of his head. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 0.8–2.0s HERO (voice HERO_V1), dreamy: “She likes me.”.

3.5–7.0s — A SUSPECT CARD: Cut to MARCO_G1 in close-up, deadpan, then back to the hero's slowly drooping hand. Visible: MARCO_G1, HERO_V1. DIALOGUE: at 3.8–6.4s MARCO (voice MARCO_G1), deadpan: “She gave you her card because you're a suspect.”.

7.0–10.0s — A REAL WHEEL: Low angle: HERO_V1 turns toward the glowing neon strip at the end of the street and lifts his right mitten hand in a small decisive point; Marco closes his eyes at screen-right. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 7.4–9.0s HERO (voice HERO_V1), dramatic: “Tonight, a real wheel.”.

EXACT SPOKEN DIALOGUE (summary): 0.8–2.0s HERO: “She likes me.” | 3.8–6.4s MARCO: “She gave you her card because you're a suspect.” | 7.4–9.0s HERO: “Tonight, a real wheel.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: surf, a distant buzz of neon signs starting up. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 pointing toward the neon strip, MARCO_G1 with his eyes closed beside him, dusk behind. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 20 opens on its own NEW starting frame, not this final frame: a medium side shot of the detective at a corkboard full of photos and red string, a monitor on the desk at left.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 19 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium two-shot beside the hood of a gray-blue hatchback (front-passenger window jammed open, all other windows closed) at dusk: the small hero at left holding a small card up toward the pink-orange sky, the tall friend at right with arms crossed looking down at him, neon signs starting to glow behind them. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 20 — VIDEO PROMPT

Clip 20 of 56 · Timeline 03:10–03:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: cold fluorescent top light #DCE9F5, medium exposure, medium-high contrast, neutral-cool white balance, sharp shadows.

STORY SO FAR: The police are already working. At her desk the detective pins the vendor's statement, a printed still of the hero running with the cap, the viral video and the plate onto her corkboard, and circles 'large round head' in red. She says what she knows about people like him. The hero is not in this clip. State carried in: Saturday evening, right after the beach bar.

CHARACTER LOCK: DETECTIVE_G2 — DETECTIVE REYES, plainclothes police detective (she): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white lanyard with a flat rectangular white badge hanging on her chest. Height: about 10% taller than the hero. Serious, controlled, observant; never jokes, never smiles; exact and patient; the least funny person in the film on purpose. PRESENCE: in the starting frame: DETECTIVE_G2. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): DETECTIVE_V1 — feminine low-mid, level controlled tone, crisp General American consonants, slow deliberate cadence, flat professional delivery with no vocal smile. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A plain police-station detective office in the evening: a steel desk #9AA3AD with a monitor, a corkboard #B38B5A covered with pinned photos, a printed map and red string #D93A3A, walls #9FB3C8, a gray filing cabinet #6E7781, a wall clock, cold fluorescent light. A corkboard #B38B5A with pinned photos: a printed still of a small white figure running with a cap, a statement sheet #F0E9D6, a map, red string #D93A3A; a monitor on the steel desk #9AA3AD playing the shaky vertical video; a red marker #D93A3A in the detective's right mitten hand.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #9FB3C8, desk #9AA3AD, corkboard #B38B5A, string #D93A3A, cabinet #6E7781. Lighting: cold fluorescent top light #DCE9F5, medium exposure, medium-high contrast, neutral-cool white balance, sharp shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from the side: DETECTIVE_G2 stands at screen-right at the corkboard at screen-center, her back half to the camera, pinning a printed still to the board with her left mitten hand, the red marker in her right; the desk with the monitor is at screen-left.

0.0–3.5s — THE BOARD: Static: DETECTIVE_G2 pins the printed still to the board with her left mitten hand, then the camera slowly pushes in on the board. Visible: DETECTIVE_G2. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — LARGE ROUND HEAD: Close-up on the red marker circling the words LARGE ROUND HEAD on a note; the string connects the kiosk, the plate and the video. Visible: DETECTIVE_G2 (hand). No dialogue in this shot; all mouths stay closed.

7.0–10.0s — SMALL CRIMES FIRST: Close-up on DETECTIVE_G2's profile, flat and calm, looking at the board; she speaks without turning. Visible: DETECTIVE_G2. DIALOGUE: at 7.2–9.6s DETECTIVE (voice DETECTIVE_G2), flat, certain: “Small crimes first. Always. Then they get ambitious.”.

EXACT SPOKEN DIALOGUE (summary): 7.2–9.6s DETECTIVE: “Small crimes first. Always. Then they get ambitious.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a pin pressing into cork at 1.5s, the marker squeak, the fluorescent hum, the tiny sound of the viral video from the monitor. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: DETECTIVE_G2 in close-up profile in front of the corkboard, red string behind her. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 21 opens on its own NEW starting frame, not this final frame: a wide night shot of the neon hotel entrance: the turquoise convertible at the curb, the empty valet podium, the hero pointing at the car.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 20 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium side shot of a woman detective (ONE white lanyard with a badge) standing at a cluttered corkboard in a police office, pinning a printed still of a small white figure running with a cap, red string connecting photos, a monitor on a steel desk at left. DETECTIVE_G2: white #FFFFFF same species, a bit taller than the hero, ONE white lanyard with a flat rectangular white badge on her chest, nothing else. Setting and light: police detective office in the evening, dark window, walls #9FB3C8, steel desk #9AA3AD, corkboard #B38B5A, cold fluorescent light. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 21 — VIDEO PROMPT

Clip 21 of 56 · Timeline 03:20–03:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: warm streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: Saturday night, the 'Palm Grand' hotel. The hero sees a sleek turquoise rental convertible at the valet stand, the valet stand empty with a Back in 5 sign. He declares it his wheel. Marco warns him it has a tracker. State carried in: the detective's warning.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The porte-cochère of the 'Palm Grand' hotel at night on the neon strip: a pink #F7A8C8 Art Deco facade lit from below, a magenta #FF2E93 neon flamingo icon above the entrance, uplit royal palms #2FBF71, a small valet podium #3A2F2A with a brass bowl of car keys #D4AF37 and a cardboard sign with a clock icon (no legible words), a low sleek turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 parked at the curb (a hotel rental with a small black tracker box under the dash), plate with tiny orange letters LEONIDA; Marco's gray-blue #8FA3B3 hatchback (front-passenger window jammed open) parked across the street. The low sleek turquoise #19C6C0 convertible with cream seats #E9D8B4 at the curb; a brass bowl #D4AF37 of keys on the unattended podium #3A2F2A with a sign showing a clock icon; Marco's hatchback #8FA3B3 parked across the street.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: facade #F7A8C8, neon #FF2E93, palms #2FBF71, podium #3A2F2A, brass #D4AF37, convertible #19C6C0, seats #E9D8B4, asphalt #23252E, hatchback #8FA3B3. Lighting: night: warm streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Wide shot from across the street: the hotel entrance with magenta neon at screen-center-background, the convertible at the curb at screen-center, the empty valet podium at screen-right of the car; HERO_V1 stands on the sidewalk at screen-left foreground looking at the car; MARCO_G1 stands at screen-left beside him, arms crossed.

0.0–3.5s — THAT'S MY WHEEL: Static wide: the convertible gleams under the neon; HERO_V1 slowly lifts his right mitten hand and points at it. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 0.8–2.0s HERO (voice HERO_V1), reverent: “That's my wheel.”.

3.5–7.7s — IT HAS A TRACKER: Medium two-shot: MARCO_G1 shakes his head and talks; HERO_V1 does not look at him. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 3.8–5.4s MARCO (voice MARCO_G1), tense: “That's a rental with a tracker.”; at 5.8–7.6s HERO (voice HERO_V1), dismissive: “Trackers are for NPCs.”.

7.7–10.0s — THE EMPTY PODIUM: Close-up of the unattended valet podium: the brass bowl of keys, the sign with the clock icon; HERO_V1's round head slides into the frame's left edge, eyes on the keys. Visible: HERO_V1 (edge). No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 0.8–2.0s HERO: “That's my wheel.” | 3.8–5.4s MARCO: “That's a rental with a tracker.” | 5.8–7.6s HERO: “Trackers are for NPCs.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: distant music-free night ambience, neon buzz, faint traffic. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up of the brass bowl of keys on the empty podium, the hero's eyes entering at the left edge. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 22 opens on its own NEW starting frame, not this final frame: a medium night shot at the valet podium: the hero reaching into the bowl of keys, the convertible behind him, Marco covering his face.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 21 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a wide night shot across a street at a neon hotel entrance with a magenta neon flamingo icon: a sleek turquoise two-seat convertible at the curb, an empty valet podium with a brass bowl of keys beside it, the small hero at left foreground pointing at the car, the tall friend beside him with arms crossed. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: neon hotel entrance at night, pink #F7A8C8 facade, magenta #FF2E93 neon flamingo icon, uplit palms, turquoise #19C6C0 convertible. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 22 — VIDEO PROMPT

Clip 22 of 56 · Timeline 03:30–03:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: warm streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: The theft. The hero walks up to the empty podium, takes the key from the brass bowl and climbs into the convertible with difficulty. Marco covers his face. State carried in: no one is around.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The porte-cochère of the 'Palm Grand' hotel at night on the neon strip: a pink #F7A8C8 Art Deco facade lit from below, a magenta #FF2E93 neon flamingo icon above the entrance, uplit royal palms #2FBF71, a small valet podium #3A2F2A with a brass bowl of car keys #D4AF37 and a cardboard sign with a clock icon (no legible words), a low sleek turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 parked at the curb (a hotel rental with a small black tracker box under the dash), plate with tiny orange letters LEONIDA; Marco's gray-blue #8FA3B3 hatchback (front-passenger window jammed open) parked across the street. The brass bowl #D4AF37 on the podium holds three keys, one with a turquoise tag; the convertible's driver's seat is on the left; the small black tracker box #1E1E24 is under the dash.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: facade #F7A8C8, neon #FF2E93, palms #2FBF71, podium #3A2F2A, brass #D4AF37, convertible #19C6C0, seats #E9D8B4, asphalt #23252E, hatchback #8FA3B3. Lighting: night: warm streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot at the podium: HERO_V1 stands at the podium at screen-center, his right mitten hand reaching into the bowl; the convertible at screen-right behind him; MARCO_G1 stands at far screen-left at the curb with his left mitten hand over his face.

0.0–3.5s — THE KEY: Static: HERO_V1's right mitten hand lifts the key with the turquoise tag out of the bowl; he looks left and right; nobody. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — CLIMBING IN: Wide: HERO_V1 walks three short steps to the convertible, hooks his right mitten hand over the door edge and clambers up over the door with short legs into the driver's seat (left side). Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

7.0–10.0s — MISSION: WHEELS: Close-up in the driver's seat: HERO_V1 grips the wheel with both mitten hands and sits very upright; the dash lights up; behind him MARCO_G1 stares. Visible: HERO_V1, MARCO_G1 (background). DIALOGUE: at 7.2–8.4s HERO (voice HERO_V1), reverent: “Mission: wheels.”; at 8.6–9.6s MARCO (voice MARCO_G1), pleading: “Please don't.”.

EXACT SPOKEN DIALOGUE (summary): 7.2–8.4s HERO: “Mission: wheels.” | 8.6–9.6s MARCO: “Please don't.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: keys clinking at 1.0s, the soft thunk of a door edge, a hybrid engine waking with a quiet hum at 8.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 upright in the driver's seat with both mitten hands on the wheel, the dash lit, Marco small at the curb behind him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 23 opens on its own NEW starting frame, not this final frame: a wide night tracking shot of the turquoise convertible on the neon strip with the hero at the wheel.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 22 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium night shot at a hotel valet podium: the small hero at center reaching into a brass bowl of keys with his right mitten hand, a sleek turquoise convertible at right, the tall friend at far left covering his face with his left hand, magenta neon above. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: neon hotel entrance at night, pink #F7A8C8 facade, magenta #FF2E93 neon flamingo icon, uplit palms, turquoise #19C6C0 convertible. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 23 — VIDEO PROMPT

Clip 23 of 56 · Timeline 03:40–03:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: The joyride begins. The hero drives the convertible onto the neon strip, grinning. The car's screen asks for a payment method: even a stolen car wants his card. Marco follows in his hatchback, begging him to stop. State carried in: the car is stolen; no police yet.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The neon beachfront strip of Sunset Bay at night (the game's look): wet asphalt #23252E, yellow lane lines #F2C94C, rows of pastel hotels lit pink #F78FB3 and mint #8FE3C0, magenta #FF2E93 and cyan #19E3E0 neon icons (a flamingo, a cocktail glass, a wave), uplit royal palms #2FBF71, streetlights #FFB25C, a chrome-wheeled lowrider #E6338A parked at a curb; Marco's gray-blue #8FA3B3 hatchback (plate with tiny orange letters LEONIDA, front-passenger window jammed open). The turquoise convertible's dash screen #0F1B2D shows a card icon and the amount 312 per day (the only text); Marco's hatchback #8FA3B3 follows, its front-passenger window (car's RIGHT side) jammed open with the glass stuck low in the door, every other window closed; the strip: wet asphalt #23252E, pastel hotels glowing pink and mint, neon palm signs.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: asphalt #23252E, lane lines #F2C94C, hotels #F78FB3 / #8FE3C0, neon #FF2E93 / #19E3E0, palms #2FBF71, lowrider #E6338A, hatchback #8FA3B3. Lighting: night: streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Tracking shot beside the convertible: HERO_V1 at the wheel at screen-left of frame (driver's side), both mitten hands on the wheel, grinning; the dash screen at his right; MARCO_G1's hatchback behind at screen-right-rear with MARCO_G1 visible behind its windshield, his own driver's window closed.

0.0–3.5s — THE STRIP: Wide tracking: the convertible pulls out and cruises down the neon strip at a lively speed; palms and neon streak past; HERO_V1 grins at the road. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — PAYMENT METHOD: Close-up on the dash screen: a card icon and 312 PER DAY; HERO_V1 glances at it, his grin flattens. Visible: HERO_V1. DIALOGUE: at 4.4–6.4s HERO (voice HERO_V1), flat, offended: “Even stolen cars want my card.”.

7.0–10.0s — PLEASE STOP: View from the convertible's passenger seat across HERO_V1: Marco's hatchback has pulled level on the convertible's left, so its jammed-open front-passenger window faces the hero; through that window MARCO_G1, left mitten hand on the wheel, leans across and waves his right mitten hand. Visible: MARCO_G1, HERO_V1 (back of head). DIALOGUE: at 7.6–8.8s MARCO (voice MARCO_G1), desperate: “Please stop.”.

EXACT SPOKEN DIALOGUE (summary): 4.4–6.4s HERO: “Even stolen cars want my card.” | 7.6–8.8s MARCO: “Please stop.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a smooth electric hum, tires on wet asphalt, a small chime from the dash at 4.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: MARCO_G1 seen through the jammed-open front-passenger window of the hatchback level with the convertible, waving his right mitten hand, HERO_V1's head in the foreground, neon strip behind. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 24 opens on its own NEW starting frame, not this final frame: a close-up of a police cruiser's dash at night: a radio, a tablet with a pulsing red dot, the officer's two mitten hands on the wheel.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 23 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a wide night tracking shot of a turquoise convertible cruising down a neon beachfront strip of pastel hotels and palms, the small hero at the wheel grinning with both mitten hands on it, a gray-blue hatchback right behind it with the tall friend visible behind the windshield, its front-passenger window jammed open and the driver's window closed. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: neon beachfront strip at night, wet asphalt #23252E, pastel hotels pink #F78FB3 and mint #8FE3C0, magenta #FF2E93 and cyan #19E3E0 neon, uplit palms #2FBF71. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 24 — VIDEO PROMPT

Clip 24 of 56 · Timeline 03:50–04:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance.

STORY SO FAR: The alert reaches the police. A control-room voice reports a hotel rental moving without an authorized driver; the patrol officer starts his cruiser, lights on, and takes the call over the radio. The hero is not in this clip. State carried in: the stolen convertible is on the strip.

CHARACTER LOCK: PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. PRESENCE: in the starting frame: PATROL_G3. Voice-only sources (no visible speaker, no mouth movement on anyone): DISPATCH_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): DISPATCH_V1 (radio only, no visible speaker) — feminine mid, clipped, tired, heavy radio filter, General American, flat procedural cadence. PATROL_V1 — masculine low baritone, firm clear resonance, General American, official measured cadence, steady volume, no sarcasm. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The neon beachfront strip of Sunset Bay at night (the game's look): wet asphalt #23252E, yellow lane lines #F2C94C, rows of pastel hotels lit pink #F78FB3 and mint #8FE3C0, magenta #FF2E93 and cyan #19E3E0 neon icons (a flamingo, a cocktail glass, a wave), uplit royal palms #2FBF71, streetlights #FFB25C, a chrome-wheeled lowrider #E6338A parked at a curb; Marco's gray-blue #8FA3B3 hatchback (plate with tiny orange letters LEONIDA, front-passenger window jammed open). The inside of a navy #1B2A49 police cruiser at the curb: dash radio #1E1E24, a tablet #2B2B33 with a map and a pulsing red dot (no legible text); at 4.0s the roof light bar flashes red #FF2A2A and blue #2A6BFF.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: asphalt #23252E, lane lines #F2C94C, hotels #F78FB3 / #8FE3C0, neon #FF2E93 / #19E3E0, palms #2FBF71, lowrider #E6338A, hatchback #8FA3B3; cruisers #1B2A49 with stripe #C0C6CF, light bars #FF2A2A / #2A6BFF, helicopter #2B2F36, spotlight #FFF3C4. Lighting: night: streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up on the dash from the passenger seat: the small radio with its speaker at screen-center, the tablet with the pulsing red dot at screen-right, PATROL_G3's two white mitten hands on the steering wheel at screen-left; his head is out of frame until shot 2; the neon strip glows through the windshield.

0.0–3.0s — THE CALL: Static, the view of the starting frame: the voice comes only from the dash radio speaker, its small light flickers; the officer's right mitten hand moves to the ignition. No face is in frame. Visible: PATROL_G3 (hands only). DIALOGUE: at 0.3–2.9s DISPATCH (voice DISPATCH_V1), flat, procedural: “Vehicle moving without an authorized driver.”.

3.0–6.5s — LIGHTS ON: Cut to PATROL_G3's face at the wheel, mouth closed. At 4.0s he presses the light-bar switch with his right mitten hand and red-blue flashes wash over his white face and body; the engine starts. Visible: PATROL_G3. No dialogue in this shot; all mouths stay closed.

6.5–10.0s — ALL UNITS: Exterior wide: the cruiser pulls out from the curb and accelerates down the neon strip with its lights flashing; his voice comes over the radio. Visible: PATROL_G3 (through the window). DIALOGUE: at 7.0–9.4s PATROL (voice PATROL_G3), official, into the radio: “All units, stolen convertible, northbound.”.

EXACT SPOKEN DIALOGUE (summary): 0.3–2.9s DISPATCH: “Vehicle moving without an authorized driver.” | 7.0–9.4s PATROL: “All units, stolen convertible, northbound.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: radio static, the cruiser engine starting at 4.0s, a short siren whoop at 6.8s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: the navy cruiser racing down the neon strip with red and blue lights flashing, taillights streaking. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 25 opens on its own NEW starting frame, not this final frame: a rear-three-quarter night shot of the convertible with red and blue police flashes appearing far behind it.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 24 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up on the dash of a navy police cruiser at night seen from the passenger seat: a small dark radio with a speaker at the center, a tablet with a map and a pulsing red dot at right, two white mitten hands of the officer on the steering wheel at left, no head in frame, the neon strip glowing through the windshield. PATROL_G3: white #FFFFFF same species, clearly taller than the hero, ONE white peaked police cap, nothing else. Setting and light: neon beachfront strip at night, wet asphalt #23252E, pastel hotels pink #F78FB3 and mint #8FE3C0, magenta #FF2E93 and cyan #19E3E0 neon, uplit palms #2FBF71; navy cruisers #1B2A49 with silver stripe #C0C6CF, lights #FF2A2A / #2A6BFF. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 25 — VIDEO PROMPT

Clip 25 of 56 · Timeline 04:00–04:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance.

STORY SO FAR: The chase begins. Two cruisers with sirens come up behind the convertible. The hero checks the mirror and smiles: two stars, he is finally Jason. State carried in: patrol is in pursuit.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: PATROL_G3. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The neon beachfront strip of Sunset Bay at night (the game's look): wet asphalt #23252E, yellow lane lines #F2C94C, rows of pastel hotels lit pink #F78FB3 and mint #8FE3C0, magenta #FF2E93 and cyan #19E3E0 neon icons (a flamingo, a cocktail glass, a wave), uplit royal palms #2FBF71, streetlights #FFB25C, a chrome-wheeled lowrider #E6338A parked at a curb; Marco's gray-blue #8FA3B3 hatchback (plate with tiny orange letters LEONIDA, front-passenger window jammed open). The turquoise convertible #19C6C0 at speed on the neon strip, the navy #1B2A49 cruiser #1 right behind it with red-blue flashes; a second cruiser joins from a side street at 4.0s.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: asphalt #23252E, lane lines #F2C94C, hotels #F78FB3 / #8FE3C0, neon #FF2E93 / #19E3E0, palms #2FBF71, lowrider #E6338A, hatchback #8FA3B3; cruisers #1B2A49 with stripe #C0C6CF, light bars #FF2A2A / #2A6BFF, helicopter #2B2F36, spotlight #FFF3C4. Lighting: night: streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Rear-three-quarter tracking shot behind the convertible: HERO_V1 at the wheel (screen-center, seen from behind); far behind it at screen-center-rear only red-blue flashes of a navy cruiser are visible at 0.0s; in shot 2 the camera reveals PATROL_G3 at the cruiser's wheel and a second cruiser entering from the left side street at screen-left.

0.0–3.0s — SIRENS: Static rear view: the red-blue flashes appear in the convertible's mirror; HERO_V1's round head turns slightly toward the mirror. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — TWO CRUISERS: Wide tracking: the second cruiser swings in beside the first; both sirens; the convertible accelerates; PATROL_G3 stays calm at the wheel of the first cruiser. Visible: PATROL_G3, HERO_V1. No dialogue in this shot; all mouths stay closed.

6.5–10.0s — TWO STARS: Close-up in the mirror: HERO_V1's two dot eyes in the mirror, his mouth slit tilting into a small smile. Visible: HERO_V1. DIALOGUE: at 7.0–8.0s HERO (voice HERO_V1), thrilled whisper: “Two stars!”.

EXACT SPOKEN DIALOGUE (summary): 7.0–8.0s HERO: “Two stars!”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: two overlapping sirens, tires on wet asphalt, the convertible's hum rising. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1's eyes and slight smile in the convertible's mirror, red-blue flashes across the glass. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 26 opens on its own NEW starting frame, not this final frame: an aerial night shot of the convertible in a helicopter spotlight circle with two cruisers behind it.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 25 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a rear-three-quarter night shot of a turquoise convertible at speed on a neon strip, the small hero at the wheel seen from behind, red and blue police flashes appearing far behind it down the street. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: neon beachfront strip at night, wet asphalt #23252E, pastel hotels pink #F78FB3 and mint #8FE3C0, magenta #FF2E93 and cyan #19E3E0 neon, uplit palms #2FBF71; navy cruisers #1B2A49 with silver stripe #C0C6CF, lights #FF2A2A / #2A6BFF. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 26 — VIDEO PROMPT

Clip 26 of 56 · Timeline 04:10–04:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: The helicopter arrives with its spotlight and loudspeaker: serious, calm, no jokes. The hero shouts that this is three stars. Marco is stuck behind the cruisers.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. PRESENCE: in the starting frame: HERO_V1, MARCO_G1, PATROL_G3. Voice-only sources (no visible speaker, no mouth movement on anyone): LOUDSPEAKER_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): LOUDSPEAKER_V1 (helicopter loudspeaker, no visible speaker) — masculine mid-low, calm authority, strong loudspeaker filter, General American, slow and clear. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The neon beachfront strip of Sunset Bay at night (the game's look): wet asphalt #23252E, yellow lane lines #F2C94C, rows of pastel hotels lit pink #F78FB3 and mint #8FE3C0, magenta #FF2E93 and cyan #19E3E0 neon icons (a flamingo, a cocktail glass, a wave), uplit royal palms #2FBF71, streetlights #FFB25C, a chrome-wheeled lowrider #E6338A parked at a curb; Marco's gray-blue #8FA3B3 hatchback (plate with tiny orange letters LEONIDA, front-passenger window jammed open). A dark-blue #2B2F36 helicopter hovers over the strip with a bright spotlight cone #FFF3C4 sweeping onto the turquoise convertible; two navy cruisers behind it; Marco's hatchback #8FA3B3 is boxed in behind the second cruiser, its front-passenger window still jammed open and Marco's own window closed.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: asphalt #23252E, lane lines #F2C94C, hotels #F78FB3 / #8FE3C0, neon #FF2E93 / #19E3E0, palms #2FBF71, lowrider #E6338A, hatchback #8FA3B3; cruisers #1B2A49 with stripe #C0C6CF, light bars #FF2A2A / #2A6BFF, helicopter #2B2F36, spotlight #FFF3C4. Lighting: night: streetlights #FFB25C, magenta and cyan neon spill, deep navy sky #1B2A4A, medium-low exposure, high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Wide aerial-from-behind shot: the convertible at screen-center, the spotlight circle on it, the two cruisers behind it at screen-bottom, Marco's hatchback far behind at screen-bottom-right; HERO_V1 at the wheel seen from above; PATROL_G3 at the wheel of the nearer cruiser.

0.0–3.0s — THE SPOTLIGHT: Aerial from the helicopter: the spotlight circle drops onto the convertible. HERO_V1 looks up. Visible: HERO_V1, PATROL_G3. No dialogue in this shot; all mouths stay closed.

3.0–7.0s — THE LOUDSPEAKER: Low angle from behind the convertible up at the helicopter and its spotlight: the calm voice comes only from the helicopter's loudspeaker; HERO_V1 is seen from behind, the plain smooth back of his round head at the bottom of the frame, no face visible. Visible: HERO_V1 (back of head). DIALOGUE: at 3.2–6.8s LOUDSPEAKER (voice LOUDSPEAKER_V1), calm authority: “Driver of the convertible, pull over and turn off the engine.”.

7.0–10.0s — BOXED IN: Close-up on HERO_V1's face in the spotlight as he shouts; only at 8.9s cut to MARCO_G1 in his hatchback stuck behind the second cruiser, mouth closed, both mitten hands on the wheel, looking up at the helicopter. Visible: HERO_V1, then MARCO_G1. DIALOGUE: at 7.2–8.7s HERO (voice HERO_V1), panicked thrill: “Helicopter! That's three stars!”.

EXACT SPOKEN DIALOGUE (summary): 3.2–6.8s LOUDSPEAKER: “Driver of the convertible, pull over and turn off the engine.” | 7.2–8.7s HERO: “Helicopter! That's three stars!”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: rotor thump, a loudspeaker voice with a slight echo, sirens, the engine hum. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: MARCO_G1 stuck behind the cruiser in his hatchback, looking up at the helicopter spotlight. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 27 opens on its own NEW starting frame, not this final frame: a medium-wide night shot in a dark alley: the hero crouching behind a palm planter, a helicopter spotlight sweeping the wall.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 26 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: an aerial night shot from behind a turquoise convertible on a neon strip with a bright helicopter spotlight circle on it, two navy police cruisers behind it with red and blue lights, a gray-blue hatchback stuck behind them, the small hero at the wheel. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. PATROL_G3: white #FFFFFF same species, clearly taller than the hero, ONE white peaked police cap, nothing else. Setting and light: neon beachfront strip at night, wet asphalt #23252E, pastel hotels pink #F78FB3 and mint #8FE3C0, magenta #FF2E93 and cyan #19E3E0 neon, uplit palms #2FBF71; navy cruisers #1B2A49 with silver stripe #C0C6CF, lights #FF2A2A / #2A6BFF. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 27 — VIDEO PROMPT

Clip 27 of 56 · Timeline 04:20–04:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: almost dark, magenta neon glow from the street end, a sweeping bright spotlight cone #FFF3C4 from above, high contrast. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: The hero turns into a service alley, kills the lights and hides behind a palm planter like in the game, waiting for the stars to clear. The helicopter's spotlight finds him within three seconds. Marco calls him from his phone. State carried in: the chase is on.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A narrow service alley behind the beachfront hotels at night: dumpsters #3C6E47, a stack of pastel pool loungers #F78FB3, a few royal palms #2FBF71 in planters, a faint magenta #FF2E93 neon glow from the street end, wet asphalt #23252E; above, a police helicopter #2B2F36 with a roaming spotlight #FFF3C4. A dark service alley with dumpsters #3C6E47, a pink lounger stack #F78FB3, a royal palm in a planter #2FBF71; the turquoise convertible parked crooked at the alley mouth with its lights off; the helicopter spotlight cone #FFF3C4 sweeping from above; the hero's phone (body #1E1E24) buzzing in his right mitten hand.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: dumpsters #3C6E47, loungers #F78FB3, palms #2FBF71, asphalt #23252E, neon #FF2E93, helicopter #2B2F36, spotlight #FFF3C4. Lighting: night: almost dark, magenta neon glow from the street end, a sweeping bright spotlight cone #FFF3C4 from above, high contrast.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium-wide from the alley's end: the convertible at screen-center-back with its lights off; HERO_V1 crouches behind the palm planter at screen-right foreground, only his round head and eyes visible above the leaves; the dumpsters at screen-left; the spotlight sweeps from screen-left to screen-right.

0.0–3.0s — HIDING: Static: HERO_V1 peeks above the planter, eyes wide, holding still; the spotlight sweeps past the dumpsters. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — THREE SECONDS: The spotlight swings back and locks onto HERO_V1; the leaves and his white round head glow; he freezes. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

6.5–10.0s — THE CALL: Close-up on the buzzing phone in HERO_V1's right mitten hand (MARCO calling), the spotlight staying on him; then a cut to MARCO_G1 in his hatchback (front-passenger window jammed open, his own window closed) stopped two streets away at a red light, phone held to the side of his head in his left mitten hand, right mitten hand on the wheel. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 6.8–8.4s HERO (voice HERO_V1), defeated: “The stars aren't clearing.”; at 8.6–9.8s MARCO (voice MARCO_G1), tinny, from the phone speaker: “Where are you?”.

EXACT SPOKEN DIALOGUE (summary): 6.8–8.4s HERO: “The stars aren't clearing.” | 8.6–9.8s MARCO: “Where are you?”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: rotor thump, a phone buzz at 6.5s, distant sirens, a dumpster lid rattle. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 frozen in the spotlight beside the palm planter holding his buzzing phone. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 28 opens on its own NEW starting frame, not this final frame: a tracking side view on a glowing pool terrace at night: the hero running along the pool edge, a helicopter spotlight crossing the terrace.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 27 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium-wide night shot in a dark hotel service alley: the small hero crouching behind a palm planter at right foreground with only his round head showing, dumpsters at left, a turquoise convertible parked crooked at the alley mouth, a bright helicopter spotlight cone sweeping across the wall. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: dark hotel service alley at night, dumpsters #3C6E47, palms #2FBF71 in planters, magenta #FF2E93 neon glow, helicopter spotlight #FFF3C4. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 28 — VIDEO PROMPT

Clip 28 of 56 · Timeline 04:30–04:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: pool glow #2EC4E0 from below, warm string lights #FFD27A, sweeping helicopter spotlight #FFF3C4, medium contrast.

STORY SO FAR: On foot. The hero abandons the car and runs through the hotel pool terrace between loungers and a glowing pool with his short legs, with the patrol officer jogging steadily behind him, never hurrying, never losing ground. State carried in: the convertible is left behind in the alley.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: PATROL_G3. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A hotel pool terrace and bar on the beachfront at night: a glowing turquoise pool #2EC4E0, loungers #F78FB3, a bar with magenta #E6338A stools, palm planters #2FBF71, string lights #FFD27A, a low glass railing, the neon strip beyond. A hotel pool terrace at night: glowing turquoise pool #2EC4E0, pink loungers #F78FB3, a bar with magenta #E6338A stools, string lights #FFD27A, palm planters #2FBF71; PATROL_G3 jogs with a measured stride and a small black handheld radio in his right mitten hand; the helicopter spotlight crosses the terrace.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: pool #2EC4E0, loungers #F78FB3, bar stools #E6338A, palms #2FBF71, string lights #FFD27A. Lighting: night: pool glow #2EC4E0 from below, warm string lights #FFD27A, sweeping helicopter spotlight #FFF3C4, medium contrast.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Tracking side view: HERO_V1 runs from screen-right to screen-left along the pool edge in the foreground, short fast steps, arms pumping; PATROL_G3 is not yet visible at 0.0s and enters behind him (from the terrace entrance at screen-right-rear) during shot 1; the pool glows at the bottom of the frame.

0.0–3.0s — THE TERRACE: Tracking: HERO_V1 bursts onto the terrace and runs along the pool edge, weaving around loungers; PATROL_G3 enters behind him and jogs. Visible: HERO_V1, PATROL_G3. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — FOUR STARS: Close-up on HERO_V1 glancing over his shoulder, then a hurdle over a lounger. PATROL_G3 does not speed up and does not slow down. Visible: HERO_V1, PATROL_G3. No dialogue in this shot; all mouths stay closed.

6.5–10.0s — THE BAR: Wide: HERO_V1 rounds the bar, ducks under a string-light line; the officer steps over a lounger calmly and keeps the same distance. Visible: HERO_V1, PATROL_G3. DIALOGUE: at 7.0–9.0s HERO (voice HERO_V1), breathless: “They lose you around corners...”.

EXACT SPOKEN DIALOGUE (summary): 7.0–9.0s HERO: “They lose you around corners...”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: footsteps slapping on wet tile, heavy breathing, the rotor thump, a lounger scraping. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 rounding the bar at the pool edge with PATROL_G3 stepping over a lounger three steps behind him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 29 opens on its own NEW starting frame, not this final frame: a wide night shot from behind the roadblock: the hero running toward the camera down the neon street.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 28 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a tracking side view at night on a hotel pool terrace: the small hero running at right foreground along a glowing turquoise pool with pink loungers, string lights and palm planters, a helicopter spotlight crossing the terrace behind him. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: hotel pool terrace at night, glowing turquoise pool #2EC4E0, pink loungers #F78FB3, palms #2FBF71, string lights #FFD27A. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 29 — VIDEO PROMPT

Clip 29 of 56 · Timeline 04:40–04:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: strong red-blue flashing light on everything, white spotlight from above, streetlights #FFB25C, high contrast. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: The end of the road. The hero runs out of the hotel passage into the street and skids to a stop in front of a roadblock: two cruisers across the road with flashing lights and the helicopter overhead. Marco's hatchback screeches up beside him with its front-passenger window jammed open. The hero looks at that open window, then at the officer behind him. He raises both hands: he is done.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: MARCO_G1, PATROL_G3. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): PATROL_V1 — masculine low baritone, firm clear resonance, General American, official measured cadence, steady volume, no sarcasm. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A police roadblock on the neon strip at night: two navy #1B2A49 cruisers parked nose to tail across the street with red #FF2A2A and blue #2A6BFF roof lights flashing, orange cones #FF7A1A, pastel hotels and palms behind, a police helicopter #2B2F36 hovering above with a spotlight cone #FFF3C4, wet asphalt #23252E. Two navy #1B2A49 cruisers parked nose to tail across the street (their occupants are not shown) with red #FF2A2A and blue #2A6BFF roof lights; orange cones #FF7A1A; the helicopter spotlight cone #FFF3C4; Marco's gray-blue #8FA3B3 hatchback pulls up at the curb at screen-right, nose toward the camera, its jammed-open front-passenger window (car's RIGHT side, glass stuck low in the door) facing the hero, every other window closed.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: cruisers #1B2A49, lights #FF2A2A / #2A6BFF, cones #FF7A1A, asphalt #23252E, helicopter #2B2F36, spotlight #FFF3C4. Lighting: night: strong red-blue flashing light on everything, white spotlight from above, streetlights #FFB25C, high contrast.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Wide shot from behind the roadblock looking back down the street: the two cruisers across the road in the foreground with flashing lights; HERO_V1 is small and far at the back of the street at screen-center, running toward the camera with arms pumping; PATROL_G3 and Marco's hatchback are not yet visible. ON SCREEN when they arrive: the hatchback at screen-right, PATROL_G3 at screen-left-rear.

0.0–3.0s — THE ROADBLOCK: Static wide: HERO_V1 runs into the frame toward the camera from the passage at the back, skids to a stop before the cruisers, red-blue light flashing on his white body; the helicopter spotlight drops on him. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

3.0–6.0s — STOP: PATROL_G3 enters at screen-left-rear, raising his right mitten hand flat, and speaks. At the same time the hatchback screeches up at screen-right facing the camera, MARCO_G1 leaning across from the wheel to the jammed-open front-passenger window. Visible: HERO_V1, PATROL_G3, MARCO_G1. DIALOGUE: at 3.4–5.4s PATROL (voice PATROL_G3), firm, formal: “Stop. Hands where I can see them.”; at 5.6–6.4s MARCO (voice MARCO_G1), urgent: “Get in!”.

6.0–10.0s — I THINK I'M DONE: Close-up on HERO_V1 looking at the jammed-open car window at screen-right, then at the officer; his shoulders sink, he turns to face the officer and slowly raises both mitten hands above his giant head. Visible: HERO_V1, PATROL_G3 (edge), MARCO_G1 (edge). DIALOGUE: at 7.8–9.4s HERO (voice HERO_V1), quiet, defeated, honest: “I think I'm done.”.

EXACT SPOKEN DIALOGUE (summary): 3.4–5.4s PATROL: “Stop. Hands where I can see them.” | 5.6–6.4s MARCO: “Get in!” | 7.8–9.4s HERO: “I think I'm done.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: tires screeching at 5.5s, sirens, rotor thump, the helicopter's rotor wash rustling the palms. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 with both mitten hands raised above his head in the red-blue light, PATROL_G3 stepping toward him from behind. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 30 opens on its own NEW starting frame, not this final frame: a close-up from behind of the officer's hands cuffing the hero's mitten hands behind his back in red-blue light.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 29 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a wide night shot from behind a police roadblock looking back down a neon street: two navy cruisers nose to tail across the road in the foreground with red and blue lights, the small hero running toward the camera from the far end of the street, a helicopter spotlight dropping on him. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: police roadblock on a neon strip at night, two navy #1B2A49 cruisers across the street, red #FF2A2A and blue #2A6BFF lights, orange cones #FF7A1A, helicopter spotlight. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 30 — VIDEO PROMPT

Clip 30 of 56 · Timeline 04:50–05:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: strong red-blue flashing light on everything, white spotlight from above, streetlights #FFB25C, high contrast. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: BUSTED. The officer handcuffs the hero without any violence and reads him his rights. The game's arrest screen slams over the picture. The hero asks if this is where the screen goes gray. Marco steps out with hands visible and tells the officer he is the driver and told him to stop eleven times. State carried in: the hero has surrendered.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. PRESENCE: in the starting frame: HERO_V1, PATROL_G3. Appear or become visible later in the clip: MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): PATROL_V1 — masculine low baritone, firm clear resonance, General American, official measured cadence, steady volume, no sarcasm. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A police roadblock on the neon strip at night: two navy #1B2A49 cruisers parked nose to tail across the street with red #FF2A2A and blue #2A6BFF roof lights flashing, orange cones #FF7A1A, pastel hotels and palms behind, a police helicopter #2B2F36 hovering above with a spotlight cone #FFF3C4, wet asphalt #23252E. The hero's wrists are cuffed behind his back with steel cuffs #A7ADB3; the roadblock behind them.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: cruisers #1B2A49, lights #FF2A2A / #2A6BFF, cones #FF7A1A, asphalt #23252E, helicopter #2B2F36, spotlight #FFF3C4. Lighting: night: strong red-blue flashing light on everything, white spotlight from above, streetlights #FFB25C, high contrast.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up from behind at 0.0s: HERO_V1 stands at screen-center facing away from the camera, his back to PATROL_G3 who stands behind him and reaches for the hero's wrists with both mitten hands; MARCO_G1 is not visible until shot 3, when he steps out of the driver's door of the hatchback (front-passenger window still jammed open) at far screen-left with both mitten hands raised.

0.0–2.4s — THE CUFFS: Close-up from behind: PATROL_G3's two mitten hands bring the hero's two mitten hands together behind his back and click the cuffs shut gently; no force. Visible: HERO_V1, PATROL_G3. No dialogue in this shot; all mouths stay closed.

2.4–7.0s — THE RIGHTS: Medium two-shot: PATROL_G3 speaks his line calmly; HERO_V1 looks up at him and asks his question; PATROL_G3 answers with one word. Visible: HERO_V1, PATROL_G3. DIALOGUE: at 2.5–4.5s PATROL (voice PATROL_G3), calm, formal: “You have the right to remain silent.”; at 4.8–6.4s HERO (voice HERO_V1), small, hopeful: “Is this where the screen goes gray?”; at 6.5–6.9s PATROL (voice PATROL_G3), flat: “No.”.

7.0–10.0s — THE DRIVER: Wide: MARCO_G1 walks two steps toward them with both hands raised and says his line; PATROL_G3 gives a small nod and writes nothing; the red-blue lights keep pulsing. Visible: MARCO_G1, PATROL_G3, HERO_V1. DIALOGUE: at 7.1–9.8s MARCO (voice MARCO_G1), tired, factual: “I'm the driver. I said please stop eleven times.”.

EXACT SPOKEN DIALOGUE (summary): 2.5–4.5s PATROL: “You have the right to remain silent.” | 4.8–6.4s HERO: “Is this where the screen goes gray?” | 6.5–6.9s PATROL: “No.” | 7.1–9.8s MARCO: “I'm the driver. I said please stop eleven times.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: the click of cuffs at 1.0s, sirens fading, rotor thump. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 cuffed at screen-center with PATROL_G3 behind him and MARCO_G1 with raised hands at screen-left, red-blue lights on all three. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 31 opens on its own NEW starting frame, not this final frame: a medium shot inside a police cruiser looking back at the cuffed hero in the back seat, red-blue light across his face.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any. CAR DOOR RULE: on Marco's hatchback only the GLASS of the front-passenger window is down; the front-passenger door itself is shut flush with the car body in every shot, never open or ajar, and no door ever swings out next to the car.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 30 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up from behind of a tall officer's two mitten hands bringing the small hero's two mitten hands together behind his back to cuff them, red and blue police light flashing, a roadblock and helicopter spotlight blurred behind. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). PATROL_G3: white #FFFFFF same species, clearly taller than the hero, ONE white peaked police cap, nothing else. Setting and light: police roadblock on a neon strip at night, two navy #1B2A49 cruisers across the street, red #FF2A2A and blue #2A6BFF lights, orange cones #FF7A1A, helicopter spotlight. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. Marco's hatchback has its front-passenger door shut, only the glass of its window is down. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 31 — VIDEO PROMPT

Clip 31 of 56 · Timeline 05:00–05:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: night: pulsing red #FF2A2A and blue #2A6BFF flashes through the window across his face, dim cabin, medium-high contrast.

STORY SO FAR: The ride. In the back seat of the cruiser the red-blue light pulses across the hero's face exactly like the TV glow in clip 1. The radio reports the suspect in custody. The hero whispers that there is no respawn. State carried in: the hero is cuffed and has been placed in the cruiser.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. PRESENCE: in the starting frame: HERO_V1, PATROL_G3. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): PATROL_V1 — masculine low baritone, firm clear resonance, General American, official measured cadence, steady volume, no sarcasm. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The back seat of a police cruiser at night: gray vinyl seat #5C6168, a clear divider #AFC4D1 with a dark steel frame #3A3F47, the window showing the neon strip rushing by; red #FF2A2A and blue #2A6BFF light flashes from outside. The back seat #5C6168 behind a clear divider #AFC4D1 with a dark steel frame #3A3F47; the neon strip rushes by in the window; PATROL_G3 drives, visible through the divider; HERO_V1's wrists are cuffed in front of him now.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: seat #5C6168, divider #AFC4D1, frame #3A3F47, lights #FF2A2A / #2A6BFF, neon #FF2E93. Lighting: night: pulsing red #FF2A2A and blue #2A6BFF flashes through the window across his face, dim cabin, medium-high contrast.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from the front passenger seat looking back through the divider: HERO_V1 sits at screen-center in the back seat, small, cuffed hands in his lap, head tilted toward the window at screen-right; PATROL_G3 is the dark outline of the driver at screen-left foreground, his white peaked cap visible.

0.0–3.5s — THE GLOW: Static: red and blue light pulses across HERO_V1's white face and body; he looks at his cuffed mitten hands, then up at the window. Visible: HERO_V1, PATROL_G3 (outline). No dialogue in this shot; all mouths stay closed.

3.5–7.0s — THE RADIO: Close-up of PATROL_G3 speaking flatly into a small black handheld radio in his mitten hand; HERO_V1's reflection in the window listens. Visible: PATROL_G3, HERO_V1 (reflection). DIALOGUE: at 4.0–5.4s PATROL (voice PATROL_G3), official, into the radio: “Suspect in custody.”.

7.0–10.0s — NO RESPAWN: Close-up on HERO_V1's face in the window glass with neon streaking behind it, one small tilt of his head. Visible: HERO_V1. DIALOGUE: at 7.4–8.8s HERO (voice HERO_V1), a whisper: “No respawn.”.

EXACT SPOKEN DIALOGUE (summary): 4.0–5.4s PATROL: “Suspect in custody.” | 7.4–8.8s HERO: “No respawn.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a radio click and static at 3.8s, tires on asphalt, a faint siren fading. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1's face in the window glass with neon lights streaking behind and red-blue flashes across it. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 32 opens on its own NEW starting frame, not this final frame: a close-up on a booking counter: the officer's hand guiding the hero's mitten hand onto an ink pad.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 31 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot from the front passenger seat of a police cruiser looking back through a clear divider: the small hero sitting in the back seat with cuffed hands in his lap looking at the window, red and blue light flashing across his face, the outline of the driver in a peaked cap at the left. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). PATROL_G3: white #FFFFFF same species, clearly taller than the hero, ONE white peaked police cap, nothing else. Setting and light: back seat of a police cruiser at night, gray vinyl #5C6168, clear divider #AFC4D1, red #FF2A2A and blue #2A6BFF light flashes. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 32 — VIDEO PROMPT

Clip 32 of 56 · Timeline 05:10–05:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: cold fluorescent top light #DCE9F5, medium exposure, medium-high contrast, neutral-cool white balance.

STORY SO FAR: Booking. Fingerprints with ink, a mug shot in front of the height chart and a bag for his things: a phone and the navy cap as evidence. The hero asks if he gets a loadout. State carried in: Sunday around 2 a.m.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PATROL_G3 — PATROL OFFICER, a patrol officer whose only police sign is his white cap (bare smooth white body in every shot, also in close-ups: no shirt, collar, uniform, badge, belt or sleeve patch): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white peaked police cap. Height: about 20% taller than the hero. Calm, professional and firm; never rushes, never jokes, polite and formal; a real officer doing a real job. PRESENCE: in the starting frame: HERO_V1, PATROL_G3. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. PATROL_V1 — masculine low baritone, firm clear resonance, General American, official measured cadence, steady volume, no sarcasm. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A police booking room: a counter #A9B0B8, a black ink pad #1B1B1B and a fingerprint card #F0E9D6, a height-chart wall #D7DCE2 with black lines, a plain camera on a tripod #2B2B33, a clear evidence bag #CFE0F0 on the counter, walls #9FB3C8. A black ink pad #1B1B1B and a fingerprint card #F0E9D6 on the counter #A9B0B8; a camera on a tripod #2B2B33 facing a height-chart wall #D7DCE2; a small number placard #F0E9D6 with a number 0412; a clear evidence bag #CFE0F0 holding the hero's phone #1E1E24 and the navy #1F3A5F cap.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: counter #A9B0B8, ink #1B1B1B, card #F0E9D6, height wall #D7DCE2, walls #9FB3C8, bag #CFE0F0. Lighting: cold fluorescent top light #DCE9F5, medium exposure, medium-high contrast, neutral-cool white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Shot 1 close-up on the counter; shot 2 front view of the hero against the height-chart wall at screen-center, placard held in both mitten hands at chest level; shot 3 medium two-shot with PATROL_G3 at screen-right behind the counter and HERO_V1 at screen-left in front of it.

0.0–3.0s — THE INK: Close-up: PATROL_G3's left mitten hand guides HERO_V1's right mitten hand onto the ink pad and then onto the fingerprint card, one rolled print. Visible: PATROL_G3 (hand), HERO_V1 (hand). No dialogue in this shot; all mouths stay closed.

3.0–6.5s — THE MUG SHOT: Front view: HERO_V1 stands against the height-chart wall holding the placard 0412 with both mitten hands, completely deadpan; a camera flash at 5.0s whites out the wall only. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

6.5–10.0s — THE LOADOUT: Medium two-shot at the counter: PATROL_G3 seals the evidence bag with the phone and the cap and slides a folded gray blanket #8A8F98 across to him; HERO_V1 looks at it. Visible: PATROL_G3, HERO_V1. DIALOGUE: at 7.0–8.4s HERO (voice HERO_V1), hopeful: “Do I get a loadout?”; at 8.7–9.4s PATROL (voice PATROL_G3), flat: “A blanket.”.

EXACT SPOKEN DIALOGUE (summary): 7.0–8.4s HERO: “Do I get a loadout?” | 8.7–9.4s PATROL: “A blanket.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: an ink pad press at 1.0s, a camera click and short flash sound at 5.0s, the plastic bag seal at 7.4s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 holding a folded gray blanket against his chest in front of the counter, PATROL_G3 beside him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 33 opens on its own NEW starting frame, not this final frame: a wide shot through steel bars into a holding cell: the hero alone on a steel bench under a wall clock.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 32 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up on a police booking counter: a tall officer's left mitten hand guiding the small hero's right mitten hand onto a black ink pad, a fingerprint card beside it, a height-chart wall blurred behind. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). PATROL_G3: white #FFFFFF same species, clearly taller than the hero, ONE white peaked police cap, nothing else. Setting and light: police booking room, height-chart wall #D7DCE2, counter #A9B0B8, ink pad #1B1B1B, cold fluorescent light. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 33 — VIDEO PROMPT

Clip 33 of 56 · Timeline 05:20–05:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: cold flickering fluorescent #CFE0F0, low exposure, high contrast, cool white balance.

STORY SO FAR: The cell, 3 a.m. The hero sits alone on the steel bench under a buzzing light, his small feet not touching the floor, looking at the clock and the tiny window. He whispers about Lucia and a boat. State carried in: booked.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A holding cell at 3 a.m.: concrete walls #8A8F98, a steel bench #5A5F66, steel bars #2B2E33 on one side, a high small window #1B2A4A, a wall clock #E4E4E4 with black hands, one buzzing fluorescent tube #CFE0F0. A concrete cell: steel bench #5A5F66, bars #2B2E33 at screen-left, a small high window #1B2A4A, a wall clock #E4E4E4 with black hands reading 3:07, one flickering fluorescent tube #CFE0F0; the folded gray blanket #8A8F98 beside him.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #8A8F98, bench #5A5F66, bars #2B2E33, window #1B2A4A, light #CFE0F0. Lighting: cold flickering fluorescent #CFE0F0, low exposure, high contrast, cool white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Wide from the corridor side looking through the bars: HERO_V1 sits at screen-center on the bench against the back wall, both mitten hands in his lap, small feet dangling, giant head tilted up; the clock above and behind him at screen-right; bars in the foreground at screen-left.

0.0–3.5s — ALONE: Static wide: the light flickers once; HERO_V1 sits very still, then lifts his head to the clock. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — THE WINDOW: Cut to a low angle: the tiny high window shows a patch of dark sky and one neon glow from far away; HERO_V1's round head rises into the frame's lower edge, eyes on it. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

7.0–10.0s — LUCIA: Close-up on HERO_V1's face lit cold by the tube, his dot eyes shining a little; he says his line quietly; at 9.0s a distant buzzer sounds. Visible: HERO_V1. DIALOGUE: at 7.3–9.0s HERO (voice HERO_V1), soft, lonely: “Lucia would have come with a boat.”.

EXACT SPOKEN DIALOGUE (summary): 7.3–9.0s HERO: “Lucia would have come with a boat.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: the fluorescent buzz, a far-off cell door clang, the faint tick of the clock, a buzzer at 9.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up of HERO_V1's face in the cold light, eyes shining, looking up toward the bars. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 34 opens on its own NEW starting frame, not this final frame: a medium shot from inside the cell: the hero by the bench, the closed cell door at the right.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 33 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a wide shot from the corridor through steel bars into a holding cell at 3 a.m.: the small hero sitting alone on a steel bench against the back wall with his feet dangling, a wall clock above him, a folded gray blanket beside him, a flickering fluorescent tube. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: holding cell at 3 a.m., concrete walls #8A8F98, steel bench #5A5F66, steel bars #2B2E33, cold fluorescent light. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 34 — VIDEO PROMPT

Clip 34 of 56 · Timeline 05:30–05:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: cold flickering fluorescent #CFE0F0, low exposure, high contrast, cool white balance. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: The door buzzes and Marco is there with a paper in his hand. He paid the bail and says don't make it weird. His car is impounded; he came by bus. State carried in: the hero has spent the night in the cell.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: A holding cell at 3 a.m.: concrete walls #8A8F98, a steel bench #5A5F66, steel bars #2B2E33 on one side, a high small window #1B2A4A, a wall clock #E4E4E4 with black hands, one buzzing fluorescent tube #CFE0F0. The cell door #2B2E33 opens with a buzz; Marco holds a folded bail receipt #F0E9D6 in his right mitten hand and a gray bus ticket #8A8F98 in his left; the hallway behind him is lit cold #DCE9F5.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #8A8F98, bench #5A5F66, bars #2B2E33, window #1B2A4A, light #CFE0F0. Lighting: cold flickering fluorescent #CFE0F0, low exposure, high contrast, cool white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from inside the cell: HERO_V1 stands at screen-left by the bench, blanket in his right mitten hand; the steel cell door #2B2E33 at screen-right is still closed, the cold hallway visible through its bars; MARCO_G1 is not yet visible and appears in the doorway during shot 1.

0.0–2.0s — THE BUZZ: Static: the buzzer sounds and the door swings open; MARCO_G1 appears in the doorway. HERO_V1 looks up. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

2.0–8.0s — DON'T MAKE IT WEIRD: Two-shot: MARCO_G1 holds up the receipt without looking at the hero; the hero stands and drops the blanket on the bench with his right mitten hand. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 2.0–3.4s MARCO (voice MARCO_G1), gruff, avoiding eye contact: “Don't make it weird.”; at 4.4–5.4s HERO (voice HERO_V1), small: “Your car?”; at 5.8–7.8s MARCO (voice MARCO_G1), dry: “Impounded. I took the bus.”.

8.0–10.0s — THE BUS: Wide: they walk together out of the cell down the cold hallway side by side (cell → four steps → hallway), Marco half a step ahead. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 2.0–3.4s MARCO: “Don't make it weird.” | 4.4–5.4s HERO: “Your car?” | 5.8–7.8s MARCO: “Impounded. I took the bus.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: the door buzzer and clank, footsteps on tile, the fluorescent hum. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 and MARCO_G1 side by side walking down the cold hallway away from the cell, Marco half a step ahead. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 35 opens on its own NEW starting frame, not this final frame: a wide dawn shot from the bottom of the station steps: the hero and Marco sitting side by side a body-width apart.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 34 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot from inside a holding cell: the small hero standing at the left by a steel bench holding a gray blanket, the closed steel cell door with bars at the right and a cold hallway beyond it. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: holding cell at 3 a.m., concrete walls #8A8F98, steel bench #5A5F66, steel bars #2B2E33, cold fluorescent light. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 35 — VIDEO PROMPT

Clip 35 of 56 · Timeline 05:40–05:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: dawn: low warm sun #FFB07A from screen-right, cool blue shadows #2A3B6B, medium contrast, soft long shadows. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: EMOTIONAL MOMENT 1, part one. Dawn on the station steps. The hero asks Marco why he really said yes. Marco finally says it: he was laid off three weeks ago and the bail was his rent. State carried in: they have just left the station.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The concrete steps in front of the police station at dawn: gray concrete #B7B9BE, a metal handrail #6E7781, a flag pole, palms #2E8B57 along the street, a sky going from deep blue #2A3B6B to pink #FF9ECD and orange #FFB07A at the horizon. Gray concrete steps #B7B9BE with a handrail #6E7781, palms #2E8B57, a sky going from deep blue #2A3B6B to pink #FF9ECD and orange #FFB07A; Marco's bus ticket #8A8F98 in his left mitten hand.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: steps #B7B9BE, rail #6E7781, palms #2E8B57, sky #2A3B6B to #FF9ECD to #FFB07A. Lighting: dawn: low warm sun #FFB07A from screen-right, cool blue shadows #2A3B6B, medium contrast, soft long shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Wide shot from the bottom of the steps: HERO_V1 sits on the second step from the top at screen-left, MARCO_G1 sits on the same step at screen-right, a body-width of space between them, both looking at the horizon beyond the camera; the station door closed behind them.

0.0–3.5s — THE STEPS: Static wide at dawn: the two sit in silence. HERO_V1 turns his giant head toward Marco and asks his question. Visible: HERO_V1, MARCO_G1. DIALOGUE: at 1.5–3.4s HERO (voice HERO_V1), gentle: “Why did you really say yes?”.

3.5–8.5s — LAID OFF: Close-up on MARCO_G1 looking at the horizon, his mitten hands hanging between his knees, dawn light on his white head; no movement except his eyes. Visible: MARCO_G1. DIALOGUE: at 4.6–8.4s MARCO (voice MARCO_G1), quiet, steady, not looking at him: “I got laid off three weeks ago. The bail was my rent.”.

8.5–10.0s — THE BAIL: Close-up on HERO_V1's face: he takes it in, eyes lowering, his small mitten hands tightening on his knees. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 1.5–3.4s HERO: “Why did you really say yes?” | 4.6–8.4s MARCO: “I got laid off three weeks ago. The bail was my rent.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: birdsong at dawn, a distant bus engine, a faint breeze. No music. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up on HERO_V1's lowered eyes in dawn light, his mitten hands tight on his knees, Marco's out-of-focus shoulder beside him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 36 opens on its own NEW starting frame, not this final frame: a close-up in profile of Marco looking at the sunrise, the small hero beside him.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 35 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a wide dawn shot from the bottom of police station steps: the small hero sitting on a step at left and the tall friend sitting on the same step at right, a body-width apart, both looking at the horizon, a sky from deep blue to pink and orange, palms along the street. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: police station steps at dawn, concrete #B7B9BE, sky from deep blue #2A3B6B to pink #FF9ECD and orange #FFB07A. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 36 — VIDEO PROMPT

Clip 36 of 56 · Timeline 05:50–06:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: dawn: low warm sun #FFB07A from screen-right, cool blue shadows #2A3B6B, medium contrast, soft long shadows. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: EMOTIONAL MOMENT 1, part two. Marco says what the weekend meant: one stupid yes that was not a subscription. The hero says he did not want to be Jason, he wanted someone to ride with. The sun comes up on two small figures. No jokes. State carried in: Marco's confession.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The concrete steps in front of the police station at dawn: gray concrete #B7B9BE, a metal handrail #6E7781, a flag pole, palms #2E8B57 along the street, a sky going from deep blue #2A3B6B to pink #FF9ECD and orange #FFB07A at the horizon. The same station steps #B7B9BE, the sun now a gold disc #FFC83D on the horizon; long warm light #FFB07A from screen-right.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: steps #B7B9BE, rail #6E7781, palms #2E8B57, sky #2A3B6B to #FF9ECD to #FFB07A. Lighting: dawn: low warm sun #FFB07A from screen-right, cool blue shadows #2A3B6B, medium contrast, soft long shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up on MARCO_G1 at screen-left in profile looking right toward the sun; HERO_V1 at screen-right in the shot, small, facing Marco; the sun behind them as a gold glow.

0.0–5.3s — A STUPID YES: Static close-up in profile on MARCO_G1 speaking to the horizon; his shoulders drop. Visible: MARCO_G1. DIALOGUE: at 0.6–5.0s MARCO (voice MARCO_G1), quiet, honest: “For once I wanted to say yes to something stupid that wasn't a subscription.”.

5.3–8.5s — SOMEONE TO RIDE WITH: Cut to HERO_V1 turning his giant head to Marco and speaking softly; his dot eyes look up at him. Visible: HERO_V1, MARCO_G1 (edge). DIALOGUE: at 5.6–8.4s HERO (voice HERO_V1), soft, sincere: “I just wanted someone to ride with.”.

8.5–10.0s — THE SUNRISE: Wide from behind: the two small figures on the step with the sun rising between the palms; Marco's right mitten hand settles on the hero's shoulder for one second. Visible: HERO_V1, MARCO_G1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 0.6–5.0s MARCO: “For once I wanted to say yes to something stupid that wasn't a subscription.” | 5.6–8.4s HERO: “I just wanted someone to ride with.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: birdsong, a far-off bus engine, a soft wind. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: a wide rear view of HERO_V1 and MARCO_G1 on the step, Marco's right mitten hand on the hero's shoulder, the sun rising between the palms. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 37 opens on its own NEW starting frame, not this final frame: a close-up from above of the hero lying face-down on the sofa, a phone vibrating on the table.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 36 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up in profile of the tall friend at the left looking toward a gold sunrise on the right horizon, the small hero beside him at right facing him, a station step and a palm trunk behind, warm long light. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: police station steps at dawn, concrete #B7B9BE, sky from deep blue #2A3B6B to pink #FF9ECD and orange #FFB07A. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 37 — VIDEO PROMPT

Clip 37 of 56 · Timeline 06:00–06:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: Sunday morning. The hero wakes on his sofa to a phone that will not stop: 87 missed calls and an email from the rental company with a fine of 4,317 that includes a line for emotional cleaning. State carried in: he went home after the steps.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. The hero's phone (body #1E1E24) buzzes on the coffee table #A9835A; its screen shows an invoice with a big 4,317 and a line EMOTIONAL CLEANING; the gray blanket-like throw #8A8F98 over him; daylight #FFE2B8 through the window.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up on the sofa from above: HERO_V1 lies face-down on the sofa cushion with his round head turned toward the camera, eyes shut, one mitten hand dangling toward the coffee table where the phone vibrates at screen-right.

0.0–3.0s — THE BUZZ: Static: the phone vibrates on the table; HERO_V1's eyes open slowly. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — EIGHTY-SEVEN: Close-up on the phone in his right mitten hand: 87 MISSED CALLS. Visible: HERO_V1 (hand). DIALOGUE: at 3.2–5.0s HERO (voice HERO_V1), hoarse, disbelieving: “Eighty-seven missed calls.”.

6.5–10.0s — EMOTIONAL CLEANING: Close-up on the invoice on the phone: 4,317 and the line EMOTIONAL CLEANING; HERO_V1's head tilts, eyes narrowing. Visible: HERO_V1. DIALOGUE: at 7.6–9.0s HERO (voice HERO_V1), flat: “Emotional cleaning?”.

EXACT SPOKEN DIALOGUE (summary): 3.2–5.0s HERO: “Eighty-seven missed calls.” | 7.6–9.0s HERO: “Emotional cleaning?”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a phone vibrating on wood, a street ambience, a soft glitch-like game-UI sound at 0.5s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up of HERO_V1's narrowed eyes above the phone showing 4,317 EMOTIONAL CLEANING. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 38 opens on its own NEW starting frame, not this final frame: an over-the-shoulder shot of the hero at the laptop with a paused chase video and a comment column.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 37 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up from above of the small hero lying face-down on a gray-blue sofa with his round head turned toward the camera, eyes shut, one mitten hand dangling toward a coffee table where a phone vibrates, sunlit apartment. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 38 — VIDEO PROMPT

Clip 38 of 56 · Timeline 06:10–06:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: The video of the chase has gone viral: 6.0 million views and a comment section. The hero reads the comments aloud, from NPC energy to a studio should hire him to pay your rent. State carried in: Sunday late morning.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. A silver laptop #B8BCC4 on the round table #A9835A with a vertical video of the helicopter chase paused next to a views counter 6.0M and a comment column; the hero sits on a chair #E4572E; a half-eaten cereal bowl #D8342B.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Over-the-shoulder shot from behind the hero: HERO_V1 sits at screen-left on the chair facing the laptop at screen-right on the round table; the laptop screen is angled toward the camera; the window behind the laptop shows daylight.

0.0–3.5s — SIX MILLION: The view of the starting frame with a slow push-in over his shoulder toward the laptop screen: the paused chase video, a counter reading 6.0M, a column of comments scrolling. Visible: HERO_V1 (edge). No dialogue in this shot; all mouths stay closed.

3.5–7.0s — THE COMMENTS: Medium: HERO_V1 scrolls with his right mitten hand on the trackpad and leans in, eyes darting along the comments. Visible: HERO_V1. DIALOGUE: at 3.8–6.4s HERO (voice HERO_V1), reading aloud, flat: “'A studio should hire him.'”.

7.0–10.0s — PAY YOUR RENT: Close-up on HERO_V1's face lit blue by the screen; he reads the last comment and his mouth slit goes flat. Visible: HERO_V1. DIALOGUE: at 7.2–9.2s HERO (voice HERO_V1), dry: “'Pay your rent, bro.'”.

EXACT SPOKEN DIALOGUE (summary): 3.8–6.4s HERO: “'A studio should hire him.'” | 7.2–9.2s HERO: “'Pay your rent, bro.'”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: trackpad taps, a faint video chase soundtrack-less audio (sirens and rotor) from the paused clip at 0.5s, the fridge hum. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up of HERO_V1's face lit blue by the laptop, mouth slit flat. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 39 opens on its own NEW starting frame, not this final frame: a medium shot from inside the apartment: the hero reaching for the closed entrance door handle.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 38 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: an over-the-shoulder shot from behind the small hero seated at a round table facing a silver laptop showing a paused helicopter-chase video with a 6.0M counter and a comment column, sunlit apartment, a cereal bowl beside the laptop. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 39 — VIDEO PROMPT

Clip 39 of 56 · Timeline 06:20–06:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: Knock knock. The hero opens the door and finds the detective with a folder. He starts a third pickup line out of habit; she stops him with one word. She walks in, sees the JASON RULES whiteboard and photographs it: it is evidence. State carried in: Sunday noon.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. DETECTIVE_G2 — DETECTIVE REYES, plainclothes police detective (she): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white lanyard with a flat rectangular white badge hanging on her chest. Height: about 10% taller than the hero. Serious, controlled, observant; never jokes, never smiles; exact and patient; the least funny person in the film on purpose. PRESENCE: in the starting frame: HERO_V1. Appear or become visible later in the clip: DETECTIVE_G2. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): DETECTIVE_V1 — feminine low-mid, level controlled tone, crisp General American consonants, slow deliberate cadence, flat professional delivery with no vocal smile. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. The entrance door #8A6A4F; the cream whiteboard #EFE6CF on the fridge with JASON RULES; DETECTIVE_G2 carries a gray folder #9AA3AD in her left mitten hand and her phone #1E1E24 in her right.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from inside looking at the closed entrance door: HERO_V1 stands at screen-left facing the door, his right mitten hand reaching for the handle after the knock; the fridge with the whiteboard JASON RULES at screen-right; DETECTIVE_G2 is not visible yet and stands outside the door.

0.0–3.5s — KNOCK KNOCK: Static: a knock; HERO_V1 opens the door with his right mitten hand; DETECTIVE_G2 stands there, still and expressionless; she speaks. Visible: HERO_V1, DETECTIVE_G2. DIALOGUE: at 1.8–3.6s DETECTIVE (voice DETECTIVE_G2), level: “Good morning. We should talk.”.

3.5–7.0s — DON'T: Close-up two-shot: HERO_V1 straightens, lifts his right mitten hand and starts a pickup line; she interrupts with one word. Visible: HERO_V1, DETECTIVE_G2. DIALOGUE: at 4.8–5.6s HERO (voice HERO_V1), reflex: “Are you a—”; at 5.7–6.2s DETECTIVE (voice DETECTIVE_G2), cutting: “Don't.”.

7.0–10.0s — EVIDENCE: Wide: she steps past him (doorway → three steps → in front of the fridge), raises her phone in her right mitten hand and photographs the whiteboard; HERO_V1 stays at the door. Visible: DETECTIVE_G2, HERO_V1. DIALOGUE: at 8.0–9.2s DETECTIVE (voice DETECTIVE_G2), flat: “This is evidence.”.

EXACT SPOKEN DIALOGUE (summary): 1.8–3.6s DETECTIVE: “Good morning. We should talk.” | 4.8–5.6s HERO: “Are you a—” | 5.7–6.2s DETECTIVE: “Don't.” | 8.0–9.2s DETECTIVE: “This is evidence.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: knocking at 0.4s, a door opening, footsteps, a camera click at 8.6s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: DETECTIVE_G2 in front of the fridge photographing the whiteboard, HERO_V1 small at the open door. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 40 opens on its own NEW starting frame, not this final frame: a top-down shot of the round table covered with evidence sheets, the detective's hands placing one.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 39 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot from inside an apartment looking at a closed entrance door: the small hero standing at the left with his right mitten hand reaching toward the door handle, a fridge with a cream whiteboard at the right, sunlight on the floor. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 40 — VIDEO PROMPT

Clip 40 of 56 · Timeline 06:30–06:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: The file. At the round table the detective lays out the evidence: the kiosk still, the car-wash receipt, the valet-cam photo, his phone's GPS route, the viral video. She explains the difference between the game and life: in the game twenty seconds, in life they have his face, plate and Wi-Fi name. Not a single joke from her. State carried in: she is inside.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. DETECTIVE_G2 — DETECTIVE REYES, plainclothes police detective (she): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white lanyard with a flat rectangular white badge hanging on her chest. Height: about 10% taller than the hero. Serious, controlled, observant; never jokes, never smiles; exact and patient; the least funny person in the film on purpose. PRESENCE: in the starting frame: HERO_V1, DETECTIVE_G2. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): DETECTIVE_V1 — feminine low-mid, level controlled tone, crisp General American consonants, slow deliberate cadence, flat professional delivery with no vocal smile. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. The round table #A9835A covered with printed sheets #F0E9D6: a still of a small white figure with a cap, a receipt, a night photo of a convertible at a valet stand, a map with a pink route #FF4FA3, a tablet #2B2B33 with a paused helicopter video.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: High-angle on the table: DETECTIVE_G2 stands at screen-right placing the sheets with both mitten hands; HERO_V1 sits at screen-left on the chair, hands in his lap, looking down; the sheets cover the table between them.

0.0–3.0s — THE EVIDENCE: Static top-down: DETECTIVE_G2's mitten hands lay down sheet after sheet: the kiosk still, the receipt, the valet photo, the GPS map. Visible: DETECTIVE_G2 (hands), HERO_V1 (edge). No dialogue in this shot; all mouths stay closed.

3.0–8.6s — THE DIFFERENCE: Close-up on DETECTIVE_G2 looking down at him without expression, in frame for her whole line. Visible: DETECTIVE_G2. DIALOGUE: at 3.1–8.5s DETECTIVE (voice DETECTIVE_G2), flat, precise: “In the game, twenty seconds. In real life, we have your face, your plate and your Wi-Fi name.”.

8.6–10.0s — WI-FI NAME: Close-up on HERO_V1's face: his dot eyes drift to the side and his head sinks slightly. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 3.1–8.5s DETECTIVE: “In the game, twenty seconds. In real life, we have your face, your plate and your Wi-Fi name.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: paper sheets sliding at 0.5–3.0s, the fridge hum, no music. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up on HERO_V1's lowered face above the table of evidence. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 41 opens on its own NEW starting frame, not this final frame: a medium two-shot across the table: the detective reading from a folder at the right, the hero seated at the left.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 40 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a high-angle top-down shot of a round wooden table covered with printed evidence sheets (a still of a small white figure with a cap, a receipt, a night photo of a convertible, a map with a pink route), a woman detective's two mitten hands placing a sheet at the right, the small hero seated at the left looking down. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). DETECTIVE_G2: white #FFFFFF same species, a bit taller than the hero, ONE white lanyard with a flat rectangular white badge on her chest, nothing else. Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 41 — VIDEO PROMPT

Clip 41 of 56 · Timeline 06:40–06:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: The charges: grand theft auto, fleeing police, petty theft. The hero says Jason doesn't stop at the cap. The detective says Jason does not exist. State carried in: evidence laid out.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. DETECTIVE_G2 — DETECTIVE REYES, plainclothes police detective (she): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white lanyard with a flat rectangular white badge hanging on her chest. Height: about 10% taller than the hero. Serious, controlled, observant; never jokes, never smiles; exact and patient; the least funny person in the film on purpose. PRESENCE: in the starting frame: HERO_V1, DETECTIVE_G2. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): DETECTIVE_V1 — feminine low-mid, level controlled tone, crisp General American consonants, slow deliberate cadence, flat professional delivery with no vocal smile. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. The same table with the evidence; the detective's gray folder #9AA3AD open at a typed list of charges (no legible text); the whiteboard in the background.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium two-shot across the table: DETECTIVE_G2 at screen-right standing, HERO_V1 at screen-left seated, the sheets between them; the whiteboard JASON RULES visible on the fridge behind the hero.

0.0–4.0s — THE CHARGES: Static: DETECTIVE_G2 reads the three charges steadily from the folder. Visible: DETECTIVE_G2, HERO_V1. DIALOGUE: at 0.8–3.6s DETECTIVE (voice DETECTIVE_G2), reading, flat: “Grand theft auto. Fleeing police. Petty theft.”.

4.0–6.5s — THE CAP: Close-up on HERO_V1 lifting his right mitten hand in a small defensive protest. Visible: HERO_V1. DIALOGUE: at 4.4–6.2s HERO (voice HERO_V1), small, stubborn: “Jason doesn't stop at the cap.”.

6.5–10.0s — JASON DOES NOT EXIST: Close-up on DETECTIVE_G2: she closes the folder with her left mitten hand and says the line without any change of tone; the camera holds on her flat dot eyes. Visible: DETECTIVE_G2. DIALOGUE: at 6.8–8.0s DETECTIVE (voice DETECTIVE_G2), even: “Jason doesn't exist.”.

EXACT SPOKEN DIALOGUE (summary): 0.8–3.6s DETECTIVE: “Grand theft auto. Fleeing police. Petty theft.” | 4.4–6.2s HERO: “Jason doesn't stop at the cap.” | 6.8–8.0s DETECTIVE: “Jason doesn't exist.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a folder page turn at 1.0s, the folder snapping shut at 7.0s, the fridge hum. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up on DETECTIVE_G2's flat eyes above the closed gray folder. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 42 opens on its own NEW starting frame, not this final frame: a medium shot at the apartment door: the detective in the doorway handing the hero a paper.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 41 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium two-shot across a round table covered with evidence sheets: a woman detective (ONE white lanyard with a badge) standing at the right reading from an open gray folder, the small hero seated at the left looking at her, a whiteboard on a fridge behind him. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). DETECTIVE_G2: white #FFFFFF same species, a bit taller than the hero, ONE white lanyard with a flat rectangular white badge on her chest, nothing else. Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 42 — VIDEO PROMPT

Clip 42 of 56 · Timeline 06:50–07:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: The detective's last words at the door: the stars don't go away, they become a file; the hearing is in March. The hero asks March? and she says justice is slow and rent isn't. State carried in: charges explained.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. DETECTIVE_G2 — DETECTIVE REYES, plainclothes police detective (she): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white lanyard with a flat rectangular white badge hanging on her chest. Height: about 10% taller than the hero. Serious, controlled, observant; never jokes, never smiles; exact and patient; the least funny person in the film on purpose. PRESENCE: in the starting frame: HERO_V1, DETECTIVE_G2. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): DETECTIVE_V1 — feminine low-mid, level controlled tone, crisp General American consonants, slow deliberate cadence, flat professional delivery with no vocal smile. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. The open entrance door #8A6A4F with the sunlit hallway #FFE2B8 behind; the detective's gray folder in her left mitten hand and a court notice #F0E9D6 slipped into the hero's right mitten hand.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot at the door from inside: DETECTIVE_G2 stands in the open doorway at screen-center facing the hero, half turned to leave; HERO_V1 stands at screen-left inside the apartment holding the court notice; the hallway behind her.

0.0–4.7s — A FILE: Static: DETECTIVE_G2 hands him the court notice and speaks; her voice does not soften. Visible: DETECTIVE_G2, HERO_V1. DIALOGUE: at 0.8–4.6s DETECTIVE (voice DETECTIVE_G2), calm, final: “The stars don't go away. They become a file. Hearing is in March.”.

4.7–6.2s — MARCH: Close-up on HERO_V1's puzzled face, head tilting. Visible: HERO_V1. DIALOGUE: at 5.2–5.8s HERO (voice HERO_V1), dazed: “March?”.

6.2–10.0s — RENT ISN'T: Medium close-up on DETECTIVE_G2 in the doorway, half turned to leave, saying her last line over her shoulder to HERO_V1; then she goes and the door closes slowly in front of him. Visible: DETECTIVE_G2, HERO_V1. DIALOGUE: at 6.4–8.4s DETECTIVE (voice DETECTIVE_G2), even, last word: “Justice is slow. Rent isn't.”.

EXACT SPOKEN DIALOGUE (summary): 0.8–4.6s DETECTIVE: “The stars don't go away. They become a file. Hearing is in March.” | 5.2–5.8s HERO: “March?” | 6.4–8.4s DETECTIVE: “Justice is slow. Rent isn't.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a paper handover rustle at 1.0s, footsteps in a hallway, the door closing at 9.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: the apartment door nearly closed in front of HERO_V1, the court notice in his right mitten hand, daylight in the gap. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 43 opens on its own NEW starting frame, not this final frame: a medium two-shot at the round table: Marco behind a laptop with a spreadsheet, the hero slumped in the chair.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 42 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot at an apartment door from inside: a woman detective in the open doorway at center half turned to leave handing a small paper to the small hero at the left, a sunlit hallway behind her. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). DETECTIVE_G2: white #FFFFFF same species, a bit taller than the hero, ONE white lanyard with a flat rectangular white badge on her chest, nothing else. Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 43 — VIDEO PROMPT

Clip 43 of 56 · Timeline 07:00–07:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: The bill. Marco brings his spreadsheet titled Debt Sprint: the convertible, the fine, a lawyer. Fourteen months at three hundred. The hero compares it to a mortgage for twelve minutes in a convertible; Marco corrects him to eleven. State carried in: Sunday afternoon; debt -4,317 turns into -7,150.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. Marco's silver laptop #B8BCC4 on the round table #A9835A shows a spreadsheet with a bar chart and a title DEBT SPRINT; a green #3E9B4F cell highlights the total; two mugs; Marco's coat-less white body beside the chair.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium two-shot at the table: MARCO_G1 stands at screen-right behind the laptop (screen toward the camera), his right mitten hand on the trackpad; HERO_V1 sits at screen-left on the chair, chin dropped near the table edge, mug in front of him.

0.0–3.5s — DEBT SPRINT: Static: Marco scrolls the spreadsheet with his right mitten hand and a total cell turns from 4,317 to 7,150 at 3.0s. Visible: MARCO_G1, HERO_V1. DIALOGUE: at 0.8–3.0s MARCO (voice MARCO_G1), tired, factual: “Fourteen months at three hundred.”.

3.5–7.0s — A MORTGAGE: Close-up on HERO_V1 staring at the screen, then lifting his head to ask his question. Visible: HERO_V1. DIALOGUE: at 3.8–6.8s HERO (voice HERO_V1), stunned: “A mortgage for twelve minutes of a convertible.”.

7.0–10.0s — ELEVEN: Close-up on MARCO_G1's deadpan face as he corrects the number and does not look up. Visible: MARCO_G1. DIALOGUE: at 7.2–7.8s MARCO (voice MARCO_G1), deadpan: “Eleven.”.

EXACT SPOKEN DIALOGUE (summary): 0.8–3.0s MARCO: “Fourteen months at three hundred.” | 3.8–6.8s HERO: “A mortgage for twelve minutes of a convertible.” | 7.2–7.8s MARCO: “Eleven.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: trackpad taps, the fridge hum, a spoon in a mug at 3.5s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up on MARCO_G1's deadpan face behind the spreadsheet laptop. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 44 opens on its own NEW starting frame, not this final frame: a top-down close-up of the hero at the table with both hands beside a phone showing a call timer.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 43 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium two-shot at a round wooden table in a sunlit apartment: the tall friend standing at the right behind a silver laptop showing a spreadsheet with a bar chart and one highlighted cell, his right mitten hand on the trackpad, the small hero seated at the left with his chin near the table edge. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 44 — VIDEO PROMPT

Clip 44 of 56 · Timeline 07:10–07:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: The hero calls the rental company to dispute the emotional cleaning. An automated voice offers him a menu. State carried in: Sunday evening; the bill is real.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Voice-only sources (no visible speaker, no mouth movement on anyone): IVR_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): IVR_V1 (automated phone menu, no visible speaker) — neutral synthetic female, even pace, slightly bored, phone-filtered. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. The hero's phone #1E1E24 lies on the table on speaker, showing a green call timer; the invoice with 4,317 EMOTIONAL CLEANING printed on a sheet #F0E9D6 beside it; a half-empty mug.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up from above: HERO_V1 sits at the table at screen-center-top, both mitten hands flat on the table either side of the phone at screen-center, his round head tilted over it.

0.0–3.5s — HOLD: Static top-down: the call timer counts; the cheerful line comes only from the phone speaker; HERO_V1 listens with his mouth firmly closed, his eyes on the timer. Visible: HERO_V1. DIALOGUE: at 1.0–3.2s IVR (voice IVR_V1), cheerful, synthetic: “Your call is important to us.”.

3.5–7.0s — PRESS SEVEN: Close-up on the phone on the table while its speaker reads the menu; his right mitten hand hovers over the screen; his face is out of frame. Visible: HERO_V1 (hand). DIALOGUE: at 4.0–6.4s IVR (voice IVR_V1), even, synthetic: “Press seven to dispute emotional cleaning.”.

7.0–10.0s — SEVEN: Cut to HERO_V1's face above the phone: he says his word and his right mitten hand presses the key 7; a note of cheerful hold music starts; his head slowly sinks onto his mitten hands. Visible: HERO_V1. DIALOGUE: at 7.0–7.6s HERO (voice HERO_V1), dead: “Seven.”.

EXACT SPOKEN DIALOGUE (summary): 1.0–3.2s IVR: “Your call is important to us.” | 4.0–6.4s IVR: “Press seven to dispute emotional cleaning.” | 7.0–7.6s HERO: “Seven.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a cheerful synthetic hold-music note at 8.0s (a single short phrase only), a key tone at 7.4s, the fridge hum. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1's round head resting on his mitten hands on the table beside the phone. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 45 opens on its own NEW starting frame, not this final frame: a medium side shot of the hero at the table facing a laptop showing an email, a blue mug between them.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 44 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a top-down close-up of the small hero seated at a round table with both mitten hands flat on either side of a phone showing a green call timer, a printed invoice sheet beside it, his round head tilted over the phone, sunlit apartment. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 45 — VIDEO PROMPT

Clip 45 of 56 · Timeline 07:20–07:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: Monday, 9:00. An email from his employer: they saw the video; we are a family, but families have policies; please return the laptop and the mug. State carried in: Monday morning.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. The hero's silver laptop #B8BCC4 on the round table with an email on screen (a short paragraph and a line reading PLEASE RETURN YOUR LAPTOP AND YOUR MUG); the blue #4A6FA5 mug with WORLD'S OKAYEST EMPLOYEE beside it; the wall calendar full of orange blocks behind.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from the side: HERO_V1 sits at the table at screen-left, facing the laptop at screen-right; the mug between them at screen-center; the calendar on the wall behind him.

0.0–3.5s — THE EMAIL: Static, the view of the starting frame: the email slides in on the laptop screen with an envelope icon; his eyes scan it. Visible: HERO_V1 (edge). No dialogue in this shot; all mouths stay closed.

3.5–7.5s — FAMILIES HAVE POLICIES: Close-up on his face reading the line aloud. Visible: HERO_V1. DIALOGUE: at 4.4–7.4s HERO (voice HERO_V1), reading, hollow: “'We're a family, but families have policies.'”.

7.5–10.0s — THE MUG: Close-up on the blue mug with the readable text; his right mitten hand slowly pushes it away from himself across the table. Visible: HERO_V1 (hand). No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 4.4–7.4s HERO: “'We're a family, but families have policies.'”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: an email notification ping at 0.5s, a mug scraping on wood at 8.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: the blue mug pushed to the table's center under HERO_V1's right mitten hand, the calendar behind. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 46 opens on its own NEW starting frame, not this final frame: a close-up of the hero looking at a laptop showing an email with a red +10%.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 45 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium side shot of the small hero seated at a round table at the left facing a silver laptop at the right showing an email, a blue mug between them, a wall calendar crammed with orange blocks behind him, sunlit apartment. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 46 — VIDEO PROMPT

Clip 46 of 56 · Timeline 07:30–07:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

STORY SO FAR: The landlord's email: due to his recent notoriety the rent increases by another 10%. The hero closes the laptop slowly. State carried in: Monday late morning.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The same one-room apartment by day: gray-blue sofa #46566E facing the TV on its dark cabinet #2B2B33, kitchenette corner on the left wall with the cream fridge #D9D3C4 and cream whiteboard #EFE6CF, small round table #A9835A, window with blinds on the right wall onto a sunny street; walls #CBBFA6, floor #7A5C45; laptop #B8BCC4 on the round table. The laptop #B8BCC4 shows an email from the landlord with a +10% in red #E4572E; the fridge whiteboard #EFE6CF with JASON RULES in the background.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, laptop #B8BCC4, daylight #FFE2B8. Lighting: soft warm daylight #FFE2B8 from the window at screen-right, medium exposure, medium contrast, warm-neutral white balance, soft contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up from the laptop's side: HERO_V1 at screen-left, the screen at screen-right; behind him the fridge with the whiteboard JASON RULES, softly out of focus.

0.0–3.0s — THE LANDLORD: Static: a new email slides in; +10% in red; HERO_V1's eyes widen. Visible: HERO_V1 (edge). No dialogue in this shot; all mouths stay closed.

3.0–6.5s — NOTORIETY: Close-up on HERO_V1 saying one flat line. Visible: HERO_V1. DIALOGUE: at 3.4–5.8s HERO (voice HERO_V1), numb: “Ten percent for notoriety.”.

6.5–10.0s — THE LID: Medium: both mitten hands lower the laptop lid slowly until it clicks; he sits very still with his hands on the closed lid. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 3.4–5.8s HERO: “Ten percent for notoriety.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: an email ping at 0.5s, the laptop lid closing with a soft click at 9.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 sitting still with both mitten hands on the closed laptop lid, the whiteboard JASON RULES blurred behind him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 47 opens on its own NEW starting frame, not this final frame: a medium shot at the kiosk: the hero walking toward the counter with bills in his hand, the vendor with folded arms.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 46 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up from the side of the small hero at the left looking at a silver laptop at the right showing an email with a red +10%, the fridge with a cream whiteboard blurred in the background, sunlit apartment. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: sunlit apartment, walls #CBBFA6, gray-blue sofa #46566E, cream whiteboard #EFE6CF, warm daylight #FFE2B8. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 47 — VIDEO PROMPT

Clip 47 of 56 · Timeline 07:40–07:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze.

STORY SO FAR: The hero goes back to the souvenir kiosk with $14.99 in cash. The vendor tells him he called the police because the hero ran, not because of the cap. The hero puts the money on the counter. State carried in: Monday afternoon.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. VENDOR_G4 — VENDOR, owner of the souvenir kiosk: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white sun-visor band with a short brim on his forehead. Height: about 5% taller than the hero, slightly stooped. Older, calm, dry and kind underneath; arranges caps in perfect rows; has seen everything on this boardwalk. PRESENCE: in the starting frame: HERO_V1, VENDOR_G4. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): VENDOR_V1 — older masculine mid-low, gravelly warm tone, General American, slow unhurried cadence, dry understatement. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand. The kiosk #FF6B5E / #FFD23F awning with the cap rack #1F3A5F; on the counter #B88A5A a neat row of folded pastel shirts; the hero carries a ten #6FBF73 and a five #6FBF73 and coins #D4AF37 in his right mitten hand.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from the boardwalk: VENDOR_G4 stands behind the counter at screen-right, arms folded in front of him, facing the camera-left; HERO_V1 walks in from screen-left toward the counter (boardwalk → five steps → counter) with the bills in his right hand.

0.0–4.3s — THE RETURN: Static: HERO_V1 walks slowly toward the counter; VENDOR_G4 watches him without expression. Visible: HERO_V1, VENDOR_G4. DIALOGUE: at 1.0–4.2s VENDOR (voice VENDOR_G4), dry, level: “I called because you ran. Not because of the cap.”.

4.3–7.5s — NOT BECAUSE OF THE CAP: Medium close-up on HERO_V1 at the counter: his right mitten hand lays the bills and coins on it and he says the price. Visible: HERO_V1. DIALOGUE: at 6.2–7.4s HERO (voice HERO_V1), quiet: “Fourteen ninety-nine.”.

7.5–10.0s — FOURTEEN NINETY-NINE: Two-shot: the hero steps back, hands empty, the vendor looks at the money and then at him. Visible: HERO_V1, VENDOR_G4. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 1.0–4.2s VENDOR: “I called because you ran. Not because of the cap.” | 6.2–7.4s HERO: “Fourteen ninety-nine.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: seagulls, footsteps on planks, the soft clink of coins at 6.2s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 standing with empty hands in front of the counter, VENDOR_G4 looking from the money to him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 48 opens on its own NEW starting frame, not this final frame: a close two-shot across the kiosk counter: the vendor in profile speaking to the hero.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 47 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot from the boardwalk of a souvenir kiosk: the older vendor (ONE white sun-visor band) behind the counter at the right with arms folded, the small hero walking toward the counter from the left holding some green bills and coins in his right mitten hand, a rack of navy caps and folded pastel shirts. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). VENDOR_G4: white #FFFFFF same species, slightly taller and a little stooped, ONE white sun-visor band with a short brim on his forehead, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 48 — VIDEO PROMPT

Clip 48 of 56 · Timeline 07:50–08:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

STORY SO FAR: EMOTIONAL MOMENT 2. The vendor tells the hero about his own candy bar when he was young: the owner made him sweep floors for a month, the best job he ever had. No jokes. State carried in: the money is on the counter.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. VENDOR_G4 — VENDOR, owner of the souvenir kiosk: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white sun-visor band with a short brim on his forehead. Height: about 5% taller than the hero, slightly stooped. Older, calm, dry and kind underneath; arranges caps in perfect rows; has seen everything on this boardwalk. PRESENCE: in the starting frame: HERO_V1, VENDOR_G4. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): VENDOR_V1 — older masculine mid-low, gravelly warm tone, General American, slow unhurried cadence, dry understatement. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand. The same kiosk; the stack of folded shirts; warm afternoon light #FFC98A from screen-left; the bills on the counter.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close two-shot from the side across the counter: VENDOR_G4 behind the counter at screen-right in profile facing screen-left; HERO_V1 in front of the counter at screen-left in profile facing him, head lowered a little.

0.0–5.0s — THE CANDY BAR: VENDOR_G4 speaks quietly, looking at the sea beyond the hero. Visible: VENDOR_G4, HERO_V1. DIALOGUE: at 0.8–4.4s VENDOR (voice VENDOR_G4), quiet, steady: “I took a candy bar once. He made me sweep floors for a month.”.

5.0–8.5s — THE BEST JOB: Close-up on the vendor's calm face, a tiny softness in his dot eyes. Visible: VENDOR_G4. DIALOGUE: at 5.6–7.4s VENDOR (voice VENDOR_G4), dry warmth: “Best job I ever had.”.

8.5–10.0s — LISTENING: Close-up on HERO_V1's lowered head and eyes; his mitten hands hold each other. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 0.8–4.4s VENDOR: “I took a candy bar once. He made me sweep floors for a month.” | 5.6–7.4s VENDOR: “Best job I ever had.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a soft sea breeze, distant gulls, no music. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up on HERO_V1's lowered head and mitten hands held together, warm light on his white head. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 49 opens on its own NEW starting frame, not this final frame: a medium shot at the kiosk: the vendor holding a folded pink shirt toward the hero.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 48 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close two-shot from the side across a souvenir kiosk counter: the older vendor (ONE white sun-visor band) behind the counter at right in profile, the small hero in front of it at left in profile with his head slightly lowered, warm afternoon light. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). VENDOR_G4: white #FFFFFF same species, slightly taller and a little stooped, ONE white sun-visor band with a short brim on his forehead, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 49 — VIDEO PROMPT

Clip 49 of 56 · Timeline 08:00–08:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze.

STORY SO FAR: The vendor says the hero is the first one who ever came back and offers him Saturday work folding shirts. The hero asks if it is a job. State carried in: Monday afternoon.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. VENDOR_G4 — VENDOR, owner of the souvenir kiosk: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white sun-visor band with a short brim on his forehead. Height: about 5% taller than the hero, slightly stooped. Older, calm, dry and kind underneath; arranges caps in perfect rows; has seen everything on this boardwalk. PRESENCE: in the starting frame: HERO_V1, VENDOR_G4. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): VENDOR_V1 — older masculine mid-low, gravelly warm tone, General American, slow unhurried cadence, dry understatement. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand. The kiosk counter with the pastel shirts #F78FB3 / #8FE3C0 / #FFE77A folded in a stack; the vendor holds one folded pink shirt in both mitten hands.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot: VENDOR_G4 steps out from behind the counter at screen-center-right, a folded shirt in both mitten hands; HERO_V1 at screen-left; the counter and cap rack behind.

0.0–3.2s — THE FIRST ONE: Static: VENDOR_G4 comes round the end of the counter (behind the counter → three steps → beside the hero). Visible: VENDOR_G4, HERO_V1. DIALOGUE: at 0.8–2.6s VENDOR (voice VENDOR_G4), dry: “You're the first one who came back.”.

3.2–7.0s — SATURDAYS: Medium close-up on VENDOR_G4 speaking and holding out the folded shirt; HERO_V1's right mitten hand takes it. Visible: VENDOR_G4, HERO_V1 (hand). DIALOGUE: at 3.4–5.8s VENDOR (voice VENDOR_G4), matter-of-fact: “Saturdays, eight to two. You fold shirts.”.

7.0–10.0s — IS THAT A JOB: Two-shot: HERO_V1 holds the shirt against his chest and tilts his head to the vendor; the vendor shrugs a little. Visible: HERO_V1, VENDOR_G4. DIALOGUE: at 7.2–8.4s HERO (voice HERO_V1), careful hope: “Is that a job?”.

EXACT SPOKEN DIALOGUE (summary): 0.8–2.6s VENDOR: “You're the first one who came back.” | 3.4–5.8s VENDOR: “Saturdays, eight to two. You fold shirts.” | 7.2–8.4s HERO: “Is that a job?”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: gulls, a folded-cloth rustle at 4.0s, a soft sea breeze. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 holding the folded pink shirt against his chest, VENDOR_G4 beside him with a small shrug. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 50 opens on its own NEW starting frame, not this final frame: a medium two-shot across a café table: Marco sliding a printed offer to the hero.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 49 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot at a boardwalk souvenir kiosk: the older vendor (ONE white sun-visor band) stepping out from behind the counter holding a folded pink shirt in both mitten hands, the small hero standing at the left looking up at him, a rack of navy caps behind. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). VENDOR_G4: white #FFFFFF same species, slightly taller and a little stooped, ONE white sun-visor band with a short brim on his forehead, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 50 — VIDEO PROMPT

Clip 50 of 56 · Timeline 08:10–08:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze.

STORY SO FAR: The irony. At a boardwalk café Marco shows a job offer: the rental company hired him because they liked his timestamped log of the chase. The getaway driver got the promotion. The hero points it out. State carried in: later that week; the hero has accepted the kiosk job for Saturday.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand. A café table #A9835A with two chairs #E6338A on the boardwalk; Marco's silver laptop #B8BCC4 showing a timestamped log and a printed offer sheet #F0E9D6 under his right mitten hand; two paper cups #D8342B.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium two-shot across the table: MARCO_G1 sits at screen-right facing screen-left, the laptop and the offer sheet in front of him; HERO_V1 sits at screen-left facing him, the paper cup in his right mitten hand.

0.0–4.0s — THE OFFER: Static: MARCO_G1 slides the offer sheet toward the hero with his right mitten hand and speaks. Visible: MARCO_G1, HERO_V1. DIALOGUE: at 0.8–4.0s MARCO (voice MARCO_G1), dry, a little proud: “The rental company hired me. They liked my timestamped log.”.

4.0–7.0s — PROMOTED: Close-up on HERO_V1 putting down the cup and speaking, head tilted. Visible: HERO_V1. DIALOGUE: at 4.6–7.0s HERO (voice HERO_V1), flat disbelief: “Promoted for being my getaway driver?”.

7.0–10.0s — A REPORT: Close-up on MARCO_G1's deadpan answer; a tiny proud tilt of his head. Visible: MARCO_G1. DIALOGUE: at 7.4–8.8s MARCO (voice MARCO_G1), deadpan: “For filing a report.”.

EXACT SPOKEN DIALOGUE (summary): 0.8–4.0s MARCO: “The rental company hired me. They liked my timestamped log.” | 4.6–7.0s HERO: “Promoted for being my getaway driver?” | 7.4–8.8s MARCO: “For filing a report.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: surf, a paper cup set down at 4.5s, gulls. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up on MARCO_G1 with a tiny proud tilt of his head above the laptop. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 51 opens on its own NEW starting frame, not this final frame: a medium shot from the customer's side of the kiosk counter: the hero on a crate folding a shirt, the vendor behind him.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 50 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium two-shot across a boardwalk café table in sunlight: the tall friend at the right sliding a printed sheet toward the small hero at the left, a silver laptop with a log on the table, paper cups, palms and pastel hotels behind. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 51 — VIDEO PROMPT

Clip 51 of 56 · Timeline 08:20–08:30 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze.

STORY SO FAR: Saturday, the hero's first shift. He folds shirts behind the kiosk counter. A customer (unseen, at the camera) buys a navy cap: the hero puts it on the counter and says the price. The vendor adds the label for what this job is. State carried in: Saturday morning.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. VENDOR_G4 — VENDOR, owner of the souvenir kiosk: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white sun-visor band with a short brim on his forehead. Height: about 5% taller than the hero, slightly stooped. Older, calm, dry and kind underneath; arranges caps in perfect rows; has seen everything on this boardwalk. PRESENCE: in the starting frame: HERO_V1, VENDOR_G4. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): VENDOR_V1 — older masculine mid-low, gravelly warm tone, General American, slow unhurried cadence, dry understatement. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand. The kiosk interior: stacked folded shirts #F78FB3 / #8FE3C0 / #FFE77A, the cap rack with navy #1F3A5F caps, a cash tray #6E7781; the hero stands on a small crate #8A6A4F behind the counter so he can reach.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from the customer's position: HERO_V1 stands on the crate behind the counter at screen-center, a folded shirt in both mitten hands; VENDOR_G4 stands at screen-right in the background arranging caps with his back half-turned.

0.0–3.0s — FOLDING: Static: HERO_V1 folds a shirt neatly with both mitten hands; VENDOR_G4 speaks without turning. Visible: HERO_V1, VENDOR_G4. DIALOGUE: at 0.8–2.8s VENDOR (voice VENDOR_G4), dry: “Community service with a paycheck.”.

3.0–7.0s — THE CUSTOMER: Point-of-view of the customer: HERO_V1 takes a navy cap from the rack with his right mitten hand, puts it on the counter toward the camera, and says the price. Visible: HERO_V1, VENDOR_G4 (background). DIALOGUE: at 5.6–6.8s HERO (voice HERO_V1), careful, polite: “Fourteen ninety-nine.”.

7.0–10.0s — THE CAP: Close-up on HERO_V1 looking at his empty hands after the sale; his head tilts at the empty gap in the rack. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 0.8–2.8s VENDOR: “Community service with a paycheck.” | 5.6–6.8s HERO: “Fourteen ninety-nine.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: gulls, a cash tray click at 6.9s, folded-cloth rustle. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up on HERO_V1 looking at his empty hands above the counter. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 52 opens on its own NEW starting frame, not this final frame: a medium shot at the kiosk: a small TV playing the game, the hero folding a shirt and watching it.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 51 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot from the customer's position at a boardwalk souvenir kiosk: the small hero standing on a small crate behind the counter folding a pastel shirt with both mitten hands, the older vendor (ONE white sun-visor band) arranging navy caps behind him at the right. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). VENDOR_G4: white #FFFFFF same species, slightly taller and a little stooped, ONE white sun-visor band with a short brim on his forehead, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 52 — VIDEO PROMPT

Clip 52 of 56 · Timeline 08:30–08:40 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; the only graphics allowed are the game picture and its small in-game HUD inside the TV screen. MUST MATCH THE STARTING FRAME: bright late-morning daylight with a saturated clear BLUE sky #7FD3F7 and crisp shadows; no golden hour, no sunset, no orange sky, no warm haze.

STORY SO FAR: A small TV on the kiosk shelf is playing the game: Jason escapes the helicopters again, effortlessly. The hero watches while folding. The vendor says one word. State carried in: Saturday midday; no HUD on the real picture.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. VENDOR_G4 — VENDOR, owner of the souvenir kiosk: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white sun-visor band with a short brim on his forehead. Height: about 5% taller than the hero, slightly stooped. Older, calm, dry and kind underneath; arranges caps in perfect rows; has seen everything on this boardwalk. JASON_G5 — JASON, the in-game protagonist, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white baseball cap worn backwards. Height: about 15% taller than the hero. Laid-back and confident in a game; never speaks aloud in this film. PRESENCE: in the starting frame: HERO_V1, VENDOR_G4, JASON_G5. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): VENDOR_V1 — older masculine mid-low, gravelly warm tone, General American, slow unhurried cadence, dry understatement. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: Sunset Bay, a neon-Florida beachfront that looks like the open-world game's Vice-City-style coast: a wide palm-lined boardwalk of warm planks #B88A5A beside a beach of sand #F2D9A0, pastel Art Deco hotels with curved corners (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), tall royal palms #2E8B57, pastel lifeguard towers #F78FB3, neon-sign icons (a flamingo, a cocktail glass, a wave) in magenta #FF2E93 and cyan #19E3E0 with no legible words, a yellow #F2C94C gator-crossing sign with a green gator icon near the marina, a chrome-wheeled lowrider #E6338A and a cruiser motorcycle parked at the curb, jet-ski racks on the sand. A small old TV #2B2B33 on a shelf at the back of the kiosk showing the in-game scene: JASON_G5 (ONE white backwards cap) in the turquoise convertible leaping over a canal with helicopters behind and stars fading; the hero folds a shirt below it; the vendor stands beside the cash tray. THE GAME ON THE TV (must read instantly as the new open-world crime game set in a neon Florida): third-person camera behind a sleek low turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 racing down a palm-lined beachfront boulevard of pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A) under a hot pink-orange sunset sky (#FF7A59, #FF9ECD, #6C4AB6); magenta #FF2E93 and cyan #19E3E0 neon signs; the in-game HUD inside the TV picture: rectangular minimap bottom-left with a green health bar and a blue armor bar under it, money counter and SIX star icons top-right, objective line bottom-center; the in-game driver JASON_G5 is a white #FFFFFF soft-3D figure (same species as the hero) with ONE white backwards baseball cap; passenger/partner LUCIA_G6, when shown, has ONE white high bun. Only driving, chases and scenery are shown: no shooting, no blood, no weapons.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: sky #7FD3F7, sand #F2D9A0, planks #B88A5A, hotels pink #F78FB3 / mint #8FE3C0 / lemon #FFE77A, palms #2E8B57, neon magenta #FF2E93, neon cyan #19E3E0, hatchback #8FA3B3, lowrider #E6338A, gator sign #F2C94C. Lighting: bright high sun from screen-right-above, clear sky #7FD3F7, saturated beach colors, medium-high contrast, warm-neutral white balance, crisp contact shadows.

GAME HUD: HUD STATE THIS CLIP: OFF — no HUD, no stars, no minimap, no objective line, no on-screen graphics over the picture.

SPATIAL STAGING AT 0.0s: Medium shot from the counter: the small TV at screen-top-right in the background, glowing; HERO_V1 stands on his crate at screen-center folding a shirt with both mitten hands, head tilted up toward the TV; VENDOR_G4 stands at screen-left beside the cash tray, arms folded.

0.0–3.5s — THE TV: Static: on the small TV the convertible lands and slips away from the helicopters; the hero's hands slow down on the shirt. Visible: HERO_V1, JASON_G5 on the TV. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — WATCHING: Close-up on HERO_V1's face lit by the TV, a long quiet look, his hands motionless on the shirt. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

7.0–10.0s — DON'T: Cut to VENDOR_G4 with folded arms looking at the hero; he says one word; HERO_V1 looks down and resumes folding. Visible: VENDOR_G4, HERO_V1. DIALOGUE: at 7.4–8.0s VENDOR (voice VENDOR_G4), dry, warning: “Don't.”.

EXACT SPOKEN DIALOGUE (summary): 7.4–8.0s VENDOR: “Don't.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: faint game sounds from the small TV (engine, rotor thump), gulls, folded-cloth rustle. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 resuming folding a shirt with his head down, the small TV glowing behind him. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 53 opens on its own NEW starting frame, not this final frame: a close-up on a whiteboard on a fridge door being erased by the hero's mitten hand, a card held by a magnet.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 52 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot from the counter of a souvenir kiosk: a small old TV on a back shelf glowing with the game (turquoise convertible leaping over a canal), the small hero on a crate folding a shirt with both mitten hands looking up at it, the older vendor beside the cash tray with folded arms. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). VENDOR_G4: white #FFFFFF same species, slightly taller and a little stooped, ONE white sun-visor band with a short brim on his forehead, nothing else. JASON_G5: white #FFFFFF same species seen only on the TV screen, taller than the hero, ONE white backwards baseball cap, nothing else. Setting and light: sunny neon-Florida boardwalk, pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A), royal palms, planks #B88A5A, sky #7FD3F7. The big TV shows the open-world crime game: third-person camera behind a turquoise #19C6C0 sports convertible on a palm-lined neon beachfront of pastel Art Deco hotels at a pink-orange sunset; in-game HUD with a rectangular minimap bottom-left, six stars top-right; the driver JASON_G5 is a white figure with ONE white backwards cap. All people pure white #FFFFFF, soft 3D. No captions, logos or watermarks; the only graphics are the HUD or TV picture described. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 53 — VIDEO PROMPT

Clip 53 of 56 · Timeline 08:40–08:50 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

STORY SO FAR: Evening, back at the apartment. The hero wipes the whiteboard clean of JASON RULES and writes a new list: RULES. 1. PAY RENT. The detective's card is stuck to the fridge with a magnet. State carried in: it is Saturday night.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. The cream magnetic whiteboard #EFE6CF on the fridge door #D9D3C4: blue marker ghost streaks #2F6DB5 where JASON RULES was; a small round magnet #E4572E holds the detective's card #F0E9D6; the hero holds an eraser #6E7781 and a blue marker.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Close-up on the whiteboard: the hero's right mitten hand with the eraser at screen-center sweeping left to right; the card on its magnet at the screen-right edge; the fridge door fills the frame.

0.0–3.5s — ERASING: Static: the eraser wipes JASON RULES away, leaving faint blue streaks; the list disappears line by line. Visible: HERO_V1 (hand). No dialogue in this shot; all mouths stay closed.

3.5–7.0s — A NEW LIST: The marker writes RULES and underneath 1. PAY RENT in small letters; the card on the magnet stays at the corner. Visible: HERO_V1 (hand). No dialogue in this shot; all mouths stay closed.

7.0–10.0s — STEPPING BACK: Medium from the side: HERO_V1 steps back from the fridge, marker in his right mitten hand, looking at the almost empty board. Visible: HERO_V1. DIALOGUE: at 7.4–9.0s HERO (voice HERO_V1), flat: “Rules. One. Pay rent.”.

EXACT SPOKEN DIALOGUE (summary): 7.4–9.0s HERO: “Rules. One. Pay rent.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: the eraser squeak, the marker squeak, the fridge hum. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1 stepping back from the fridge, looking at the whiteboard that reads RULES 1. PAY RENT, the detective's card on its magnet. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 54 opens on its own NEW starting frame, not this final frame: a medium shot of the hero at the table with a cereal spoon, red-blue light sweeping across the wall.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 53 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up on a cream whiteboard on a fridge door with faint blue marker streaks, the small hero's right mitten hand holding an eraser at the center, a small round magnet holding a business card at the right edge, a dim apartment at night. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 54 — VIDEO PROMPT

Clip 54 of 56 · Timeline 08:50–09:00 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

STORY SO FAR: A siren passes outside. The hero, eating cereal at the table, dives behind the sofa by pure instinct. The siren fades. He peeks over the sofa back. State carried in: night.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. PRESENCE: in the starting frame: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. A cereal bowl #D8342B and spoon on the round table #A9835A; the window with blinds on the right wall flashing red #FF2A2A and blue #2A6BFF through the slats as a siren passes; the gray-blue sofa #46566E.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Medium shot from the window side: HERO_V1 sits at the table at screen-left with the spoon in his right mitten hand; the sofa at screen-right; red-blue flashes through the blinds sweep across the wall.

0.0–3.0s — THE SIREN: Static: HERO_V1 freezes mid-bite as red-blue light slides across the wall; his head turns to the window. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

3.0–6.5s — THE DIVE: Tracking: HERO_V1 jumps off the chair, runs three short steps and dives behind the sofa; the spoon stays on the table. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

6.5–10.0s — HABIT: Medium from the sofa: the siren fades; HERO_V1's round head rises slowly above the sofa back, eyes on the window, then says his one word. Visible: HERO_V1. DIALOGUE: at 7.6–8.4s HERO (voice HERO_V1), embarrassed: “Habit.”.

EXACT SPOKEN DIALOGUE (summary): 7.6–8.4s HERO: “Habit.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a siren passing and fading at 0.5–6.5s, a spoon clink at 0.3s, a thump at 4.0s, a quick game-UI flicker sound at 2.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: HERO_V1's round head above the sofa back, eyes on the window, red-blue light fading on the wall. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 55 opens on its own NEW starting frame, not this final frame: an over-the-shoulder shot of the hero at the laptop on a video call with Marco.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 54 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a medium shot from the window side of a night apartment: the small hero seated at a round table at the left with a spoon in his right mitten hand over a red cereal bowl, red and blue siren light sweeping across the wall through the window blinds, a gray-blue sofa at the right. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 55 — VIDEO PROMPT

Clip 55 of 56 · Timeline 09:00–09:10 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; no HUD, stars, minimap, money, objective text or title strips over the picture (the game HUD is added later in editing), and keep the top-right and bottom-left corners of the frame free of faces and key action. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance. MARCO_G1's ONE short white hair tuft is always clearly visible on top of his head, also inside the car.

STORY SO FAR: A video call with Marco, in his new job. He asks mission passed. The hero answers with the game's tally: respect zero, rent plus ten percent. State carried in: Sunday night.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. MARCO_G1 — MARCO, the hero's best friend and reluctant getaway driver: same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one short sculpted white hair tuft on top of his head. Height: about 12% taller than the hero. Dry, tired, loyal and deadpan; hides worry behind sarcasm; wrings his mitten hands when anxious. PRESENCE: in the starting frame: HERO_V1, MARCO_G1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): MARCO_V1 — masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. The silver laptop #B8BCC4 on the round table shows a video call: MARCO_G1 seated in his own apartment with a desk lamp #FFB25C behind him; the hero sits at the table at the screen's side with the mug WORLD'S OKAYEST EMPLOYEE returned to the table.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: NOT GENERATED. Draw no HUD of any kind over the picture: no stars, minimap, health or armor bars, money, HEAT bar, objective line or BUSTED / MISSION strips. The game HUD and game screens are composited later in editing from the HUD table; keep the top-right and bottom-left corners free of faces and key action.

SPATIAL STAGING AT 0.0s: Over-the-shoulder shot from behind HERO_V1 at screen-left looking at the laptop at screen-center; on the laptop screen MARCO_G1 sits centered in his frame; the dim apartment around.

0.0–3.0s — MISSION PASSED: Static: MARCO_G1 on the laptop asks his question; HERO_V1 listens. Visible: MARCO_G1 (on screen), HERO_V1 (back). DIALOGUE: at 1.0–2.6s MARCO (voice MARCO_G1), dry curiosity: “Mission passed?”.

3.0–7.5s — RESPECT ZERO: Medium from the side: HERO_V1 turns his head to the camera and answers. Visible: HERO_V1. DIALOGUE: at 3.4–7.0s HERO (voice HERO_V1), flat, deadpan: “Respect: zero. Rent: plus ten percent.”.

7.5–10.0s — THE LOOK: Close-up on MARCO_G1 on the laptop, a long deadpan nod, then the screen going to a small paused frame. Visible: MARCO_G1 (on screen). No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 1.0–2.6s MARCO: “Mission passed?” | 3.4–7.0s HERO: “Respect: zero. Rent: plus ten percent.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a video-call connection sound at 0.3s, two soft game-UI pops at 5.5s and 6.0s. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: close-up on MARCO_G1 on the laptop screen, deadpan, a nod held. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: Clip 56 opens on its own NEW starting frame, not this final frame: a close-up of the TV showing the game start screen with two figures on a sunset terrace and a download bar.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 55 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: an over-the-shoulder shot from behind the small hero seated at a round table at the left looking at a silver laptop showing a video call with the tall friend (ONE short white hair tuft) at his own desk with a warm lamp, a dim apartment at night. HERO_V1: pure-white #FFFFFF soft-3D figure identical to the attached IMG_1611 reference (giant round head, narrow torso, mitten hands, short legs, tiny #222222 dot eyes and flat mouth, no accessory). MARCO_G1: white #FFFFFF same species, a bit taller than the hero, ONE short white hair tuft on top of his head, nothing else. Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. All people pure white #FFFFFF, soft 3D. No HUD, captions, logos or watermarks; keep the top-right and bottom-left corners free of faces and key action. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

### CLIP 56 — VIDEO PROMPT

Clip 56 of 56 · Timeline 09:10–09:20 of the 560-second story "He Tried to Live Like Jason for One Weekend. The Police Didn't Think It Was a Game."

Use the user-supplied starting frame for THIS specific clip as the exact visual frame at 0.0 seconds. Match its camera angle, composition, character positions, props, facial expressions, colors and lighting BEFORE any motion. Animate naturally FROM THAT FRAME; do not substitute or recreate the previous clip's last frame.

FORMAT: Create an EXACTLY 10-second smooth horizontal 16:9 cinematic soft-3D animated clip with 3 connected timed shots, natural spoken English and accurate mouth sync. Do not display instructions, prompt syntax, captions or title words; the only graphics allowed are the game picture and its small in-game HUD inside the TV screen. MUST MATCH THE STARTING FRAME: exactly this light from the first to the last frame: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

STORY SO FAR: THE END. The hero sits on the sofa with the controller. The game's start screen shows Jason and Lucia on a sunset terrace and a download bar: Update 98 GB, estimated time 14 hours. He answers that it is the same as his shift and gives the camera a long dry look. State carried in: Sunday night; the film's final beat; no HUD on the real picture.

CHARACTER LOCK: HERO_V1 — the ONLY main protagonist, no marker and no accessory. Use the uploaded IMG_1611 pure-white hero photo as the single definitive visual reference. Minimalist soft-3D humanoid: enormous smooth near-round white head (about half of total height), a separate small narrow tapered white torso, two naturally attached slim white arms ending in simple rounded mitten hands (no separate fingers), two short white legs with small rounded feet. Entire body opaque smooth matte/satin #FFFFFF. Face: exactly two small widely spaced dark charcoal oval-dot eyes #222222 and one short flat horizontal mouth slit #222222 (mouth interior #252525 only while speaking); no nose, ears, hair, brows, clothing or accessory of any kind. Kind, slightly awkward, quietly sarcastic and secretly lonely in this story; signature acting: tilts his giant head, pauses before speaking, lifts one small hand, takes short anxious steps. Never colored, gray, beige, glossy, glass-like, 2D, anime-like, armless or human-skinned. JASON_G5 — JASON, the in-game protagonist, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white baseball cap worn backwards. Height: about 15% taller than the hero. Laid-back and confident in a game; never speaks aloud in this film. LUCIA_G6 — LUCIA, the in-game partner, visible ONLY on TV screens (silent in this film): same photo-matched soft-3D white species as the hero (enormous smooth round head about half of figure height, separate small narrow torso, two slim attached arms with simple mitten hands, two short legs with rounded feet), entire body opaque matte/satin #FFFFFF, two tiny spaced oval eyes #222222 and one short flat mouth slit #222222 (mouth interior #252525 only while speaking); exactly ONE white #FFFFFF marker and nothing else worn or attached: one white high bun on top-back of her head. Height: about 5% taller than the hero. Warm, sharp and self-assured in a game; never speaks aloud in this film. PRESENCE: in the starting frame: JASON_G5, LUCIA_G6. Appear or become visible later in the clip: HERO_V1. Nobody else is visible; no unannounced extra and no second main hero. All people are the same white species; never merge, clone, recolor or add extras.

VOICE LOCK (full profile of every audible speaker; do not swap, drift or reuse voices): HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. Only scripted speakers speak; mouths of all other visible characters stay closed.

SETTING & PROPS: The hero's small one-room city apartment at night, scaled to the small white characters: a gray-blue fabric sofa #46566E faces a big flat TV on a low dark cabinet #2B2B33 against the far wall; the kitchenette corner on the left wall has a cream fridge #D9D3C4 with a cream magnetic whiteboard #EFE6CF (blue marker) on its door, a small round table #A9835A and a wall calendar crammed with orange #E4572E meetings; a window with half-open blinds on the right wall shows a dark street; walls #CBBFA6, floor #7A5C45. On the TV: the game's start screen showing JASON_G5 (ONE white backwards cap) and LUCIA_G6 (ONE white high bun) on a sunset terrace, a progress bar and the text UPDATE 98 GB, ESTIMATED TIME 14 HOURS; the hero's controller #2B2B33 lies in his lap. THE GAME ON THE TV (must read instantly as the new open-world crime game set in a neon Florida): third-person camera behind a sleek low turquoise #19C6C0 two-seat sports convertible with cream seats #E9D8B4 racing down a palm-lined beachfront boulevard of pastel Art Deco hotels (pink #F78FB3, mint #8FE3C0, lemon #FFE77A) under a hot pink-orange sunset sky (#FF7A59, #FF9ECD, #6C4AB6); magenta #FF2E93 and cyan #19E3E0 neon signs; the in-game HUD inside the TV picture: rectangular minimap bottom-left with a green health bar and a blue armor bar under it, money counter and SIX star icons top-right, objective line bottom-center; the in-game driver JASON_G5 is a white #FFFFFF soft-3D figure (same species as the hero) with ONE white backwards baseball cap; passenger/partner LUCIA_G6, when shown, has ONE white high bun. Only driving, chases and scenery are shown: no shooting, no blood, no weapons.

COLOR & LIGHTING CONTINUITY LOCK: IMG_1611 is the hero identity reference. HERO BODY #FFFFFF; every guest body #FFFFFF; every guest's single marker #FFFFFF; eyes and mouths #222222 (mouth interior #252525 only while speaking). Keep white balance, exposure, contrast, shadow color and highlight warmth fixed across all shots; gray shading or colored reflected light on white characters is lighting only, never a new body color. No auto-regrading, no tinted body bases, no color drift, no glossy plastic or glass look. Scene palette, locked exactly: walls #CBBFA6, floor #7A5C45, sofa #46566E, TV cabinet #2B2B33, fridge #D9D3C4, whiteboard #EFE6CF, calendar accent #E4572E, night window #1B2A4A. Lighting: dim room lit mostly by the TV: pulsing neon pink #FF4FA3 and teal #19C6C0 light from the screen on the hero's face and the sofa, a weak warm floor-lamp glow #FFB25C at screen-left, low exposure, medium-high contrast, cool-neutral white balance.

GAME HUD: HUD STATE THIS CLIP: no overlay over the real-life picture. The game HUD appears only INSIDE the TV picture, as described in SETTING & PROPS.

SPATIAL STAGING AT 0.0s: Close-up on the TV filling the frame; HERO_V1 is not visible in shot 1; in shot 2 he is on the sofa at screen-center, controller in his lap; in shot 3 the camera is at TV height facing him, HERO_V1 at screen-center looking straight into the camera.

0.0–3.5s — THE UPDATE: Static close-up on the TV: Jason and Lucia on the terrace, the progress bar creeping, UPDATE 98 GB / ESTIMATED TIME 14 HOURS. Visible: JASON_G5, LUCIA_G6 on the TV. No dialogue in this shot; all mouths stay closed.

3.5–7.0s — THE HERO: Cut to medium from the side: HERO_V1 on the sofa, TV glow on his face, controller in his lap; he reads the screen, tilts his head and says the line. Visible: HERO_V1. DIALOGUE: at 4.4–6.8s HERO (voice HERO_V1), flat, deadpan: “Fourteen hours. Same as my shift.”.

7.0–10.0s — THE LOOK: Hard cut to a straight-on close-up at TV height: HERO_V1 slowly turns his giant head to look directly into the camera with two flat dot eyes and holds the stare. Visible: HERO_V1. No dialogue in this shot; all mouths stay closed.

EXACT SPOKEN DIALOGUE (summary): 4.4–6.8s HERO: “Fourteen hours. Same as my shift.”. A speaker's mouth closes when the line ends; lines from radio, phone or loudspeaker sources move no visible mouth.

AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: a faint game start-screen hum, the sofa creak at 5.0s. No music. No music, narration, other sound effects, subtitles or speech bubbles.

FINAL FRAME: a straight-on close-up of HERO_V1 staring flatly into the camera in the TV glow, held for the last half second. End on a readable composition held for about half a second; no dissolve, flash or motion-blurred last frame.

NEXT CLIP OPENING: This is the last clip; the film ends here.

MANDATORY SPATIAL STAGING / NO-MORPHING: every visible character keeps a separate, solid, non-intersecting body with independently attached arms, mitten hands and short legs; no fusion, overlap-through-bodies, morphing, swapped markers, clones, invented extras, disappearance, teleportation, extra arms or floating hands. Cropping and camera cuts do NOT relocate or erase offscreen characters: they remain where last established until explicitly moved. Every shot's ending positions and prop ownership become the next shot's opening state. A prop stays in the named mitten hand or in a clear resting place until a visible transfer. Each guest keeps exactly ONE white #FFFFFF marker; HERO_V1 wears nothing. Everyone is the same pure-white species: never recolor, never add a second marker. BACK VIEW RULE: seen from behind or from the side every character has a plain smooth round back of the head and a smooth flat back and bottom: no tail, no bump, no bulge, no spine, no crease; only his or her one marker, if any.

Use Omni 1.2 Flash, 10-second 16:9 animated clip referencing my generated scene visual, 360p using 10 credits only. ALWAYS ASK FOR PERMISSION BEFORE GENERATING A RESULT THAT WILL COST CREDITS!!!

#### CLIP 56 — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)

Create ONE cinematic 16:9 static frame — a single frozen instant before any motion: a close-up of the big TV filling the frame showing a game start screen: two white figures (a taller one with a backwards cap and a woman with a high bun) on a sunset terrace and a progress bar, dim apartment glow around the TV. JASON_G5: white #FFFFFF same species seen only on the TV screen, taller than the hero, ONE white backwards baseball cap, nothing else. LUCIA_G6: white #FFFFFF same species seen only on the TV screen, ONE white high bun on top-back of her head, nothing else. Setting and light: dim apartment, TV glow in neon pink #FF4FA3 and teal #19C6C0, gray-blue sofa #46566E, walls #CBBFA6. The big TV shows the open-world crime game: third-person camera behind a turquoise #19C6C0 sports convertible on a palm-lined neon beachfront of pastel Art Deco hotels at a pink-orange sunset; in-game HUD with a rectangular minimap bottom-left, six stars top-right; the driver JASON_G5 is a white figure with ONE white backwards cap. All people pure white #FFFFFF, soft 3D. No captions, logos or watermarks; the only graphics are the HUD or TV picture described. Every back and bottom is plain and smooth: no tail, no bump. make the main character absolutely identical in appearance to the one on the reference picture attached (you can change position of the body and emotions only)

## Етап 4: диалогът на английски и планът за гласовете

Няма разказвач. Историята се разказва от героите. Репликите са същите като в промптовете.

### VOICE BIBLE

| Глас | Профил |
| --- | --- |
| HERO_V1 | HERO_V1 — young-adult masculine mid-range soft tenor, warm clear slightly breathy timbre, natural General American English, measured conversational pace, gentle reflective pauses, a light rising hesitation under stress and sincere grounded endings; emotionally expressive without cartoon shouting. |
| MARCO_V1 | masculine low-mid baritone, warm slightly tired timbre, natural General American English, dry understated delivery, slow deadpan cadence with a soft sigh before bad news. |
| DETECTIVE_V1 | feminine low-mid, level controlled tone, crisp General American consonants, slow deliberate cadence, flat professional delivery with no vocal smile. |
| PATROL_V1 | masculine low baritone, firm clear resonance, General American, official measured cadence, steady volume, no sarcasm. |
| VENDOR_V1 | older masculine mid-low, gravelly warm tone, General American, slow unhurried cadence, dry understatement. |
| DISPATCH_V1 | feminine mid, clipped, tired, heavy radio filter, General American, flat procedural cadence. |
| LOUDSPEAKER_V1 | masculine mid-low, calm authority, strong loudspeaker filter, General American, slow and clear. |
| OPERATOR_V1 | feminine bright mid, polite corporate warmth, phone-filtered, General American. |
| IVR_V1 | neutral synthetic female, even pace, slightly bored, phone-filtered. |



Джейсън и Лусия на телевизора не говорят във филма. Ако генераторът не държи гласовете, използвайте един стабилен TTS или актьор за всеки глас и синхронизирайте при монтажа.

### Диалог по клипове

| Клип | Време | Говорещ (глас) | Реплика | Емоция |
| --- | --- | --- | --- | --- |
| 1 | 3.6–6.2s | HERO (HERO_V1) | Six stars. And he still makes it to dinner. | dry admiration |
| 2 | 7.2–9.7s | HERO (HERO_V1) | Twenty seconds out of sight, and the whole city forgets. | wistful, a little bitter |
| 3 | 6.6–9.9s | HERO (HERO_V1) | He has a partner, a boat and a tan. I have a lease. | flat, self-pitying |
| 4 | 4.2–5.8s | HERO (HERO_V1) | A family. Unpaid. | flat sarcasm |
| 5 | 3.4–5.6s | MARCO (MARCO_G1) | Four hundred hours in Vice City? | dry amusement |
| 5 | 6.4–8.0s | HERO (HERO_V1) | Four hundred and twelve. | defensive pride |
| 6 | 7.7–9.7s | HERO (HERO_V1) | This weekend, I live like Jason. | determined, a bit dramatic |
| 7 | 0.8–3.0s | MARCO (MARCO_G1) | Jason has Lucia. Who's Lucia here? | dry |
| 7 | 3.2–3.6s | MARCO (MARCO_G1) | No. | flat |
| 7 | 5.0–6.3s | HERO (HERO_V1) | You have a car. | hopeful |
| 7 | 7.0–9.2s | MARCO (MARCO_G1) | One window works. It doesn't close. | deadpan |
| 8 | 1.0–2.8s | MARCO (MARCO_G1) | Okay. One weekend. | quiet resignation |
| 8 | 4.0–4.6s | HERO (HERO_V1) | Why? | curious |
| 8 | 5.0–6.2s | MARCO (MARCO_G1) | Free noodles. | too quick, avoiding |
| 9 | 0.8–4.0s | HERO (HERO_V1) | Are you a getaway car? Because I'd go twenty over for you. | trying to sound smooth |
| 9 | 4.6–6.0s | MARCO (MARCO_G1) | Nobody talks like that. | flat |
| 9 | 6.6–7.4s | HERO (HERO_V1) | He does. | defiant |
| 10 | 3.0–4.2s | HERO (HERO_V1) | I'm stealing your car. | mock-dangerous |
| 10 | 4.6–6.0s | MARCO (MARCO_G1) | You're in my passenger seat. | deadpan |
| 10 | 6.4–7.2s | HERO (HERO_V1) | Act scared. | coaching |
| 10 | 7.6–8.2s | MARCO (MARCO_G1) | Oh no. | flat |
| 11 | 0.8–3.4s | HERO (HERO_V1) | Are you a cop? You can arrest me any time. | trying to be smooth |
| 11 | 4.2–7.2s | DETECTIVE (DETECTIVE_G2) | I'm a detective. Please don't say that to a detective. | flat, professional |
| 12 | 6.0–8.0s | VENDOR (VENDOR_G4) | Sir. That's fourteen ninety-nine. | dry, unbothered |
| 12 | 8.2–9.6s | VENDOR (VENDOR_G4) | I'm calling the police. | calm |
| 13 | 7.0–8.4s | HERO (HERO_V1) | One star! I'm Jason. | breathless triumph |
| 13 | 8.6–9.4s | MARCO (MARCO_G1) | That's a cap. | flat |
| 14 | 3.8–5.6s | VENDOR (VENDOR_G4) | He ran. That's why I called. | calm |
| 14 | 7.2–9.4s | PATROL (PATROL_G3) | Gray hatchback. One window open. Plate read. | official, into the radio |
| 15 | 4.0–5.6s | HERO (HERO_V1) | Stars... clearing. | eyes closed, serene |
| 15 | 6.2–7.0s | MARCO (MARCO_G1) | The window. | flat |
| 16 | 3.0–4.2s | HERO (HERO_V1) | It worked! Stars gone! | triumphant |
| 16 | 4.4–6.0s | MARCO (MARCO_G1) | There were no cops here. | flat |
| 16 | 6.8–9.6s | MARCO (MARCO_G1) | You stole a cap. The car wash cost the same. | dry, precise |
| 17 | 4.0–5.2s | HERO (HERO_V1) | I'm trending. | delighted |
| 18 | 0.6–4.0s | HERO (HERO_V1) | Are you a heist? Because I've been planning you all weekend. | trying smooth |
| 18 | 4.4–5.4s | DETECTIVE (DETECTIVE_G2) | That's the cap video. | flat |
| 18 | 7.4–9.6s | DETECTIVE (DETECTIVE_G2) | If you're planning anything else, don't. | even, serious |
| 19 | 0.8–2.0s | HERO (HERO_V1) | She likes me. | dreamy |
| 19 | 3.8–6.4s | MARCO (MARCO_G1) | She gave you her card because you're a suspect. | deadpan |
| 19 | 7.4–9.0s | HERO (HERO_V1) | Tonight, a real wheel. | dramatic |
| 20 | 7.2–9.6s | DETECTIVE (DETECTIVE_G2) | Small crimes first. Always. Then they get ambitious. | flat, certain |
| 21 | 0.8–2.0s | HERO (HERO_V1) | That's my wheel. | reverent |
| 21 | 3.8–5.4s | MARCO (MARCO_G1) | That's a rental with a tracker. | tense |
| 21 | 5.8–7.6s | HERO (HERO_V1) | Trackers are for NPCs. | dismissive |
| 22 | 7.2–8.4s | HERO (HERO_V1) | Mission: wheels. | reverent |
| 22 | 8.6–9.6s | MARCO (MARCO_G1) | Please don't. | pleading |
| 23 | 4.4–6.4s | HERO (HERO_V1) | Even stolen cars want my card. | flat, offended |
| 23 | 7.6–8.8s | MARCO (MARCO_G1) | Please stop. | desperate |
| 24 | 0.3–2.9s | DISPATCH (DISPATCH_V1) | Vehicle moving without an authorized driver. | flat, procedural |
| 24 | 7.0–9.4s | PATROL (PATROL_G3) | All units, stolen convertible, northbound. | official, into the radio |
| 25 | 7.0–8.0s | HERO (HERO_V1) | Two stars! | thrilled whisper |
| 26 | 3.2–6.8s | LOUDSPEAKER (LOUDSPEAKER_V1) | Driver of the convertible, pull over and turn off the engine. | calm authority |
| 26 | 7.2–8.7s | HERO (HERO_V1) | Helicopter! That's three stars! | panicked thrill |
| 27 | 6.8–8.4s | HERO (HERO_V1) | The stars aren't clearing. | defeated |
| 27 | 8.6–9.8s | MARCO (MARCO_G1) | Where are you? | tinny, from the phone speaker |
| 28 | 7.0–9.0s | HERO (HERO_V1) | They lose you around corners... | breathless |
| 29 | 3.4–5.4s | PATROL (PATROL_G3) | Stop. Hands where I can see them. | firm, formal |
| 29 | 5.6–6.4s | MARCO (MARCO_G1) | Get in! | urgent |
| 29 | 7.8–9.4s | HERO (HERO_V1) | I think I'm done. | quiet, defeated, honest |
| 30 | 2.5–4.5s | PATROL (PATROL_G3) | You have the right to remain silent. | calm, formal |
| 30 | 4.8–6.4s | HERO (HERO_V1) | Is this where the screen goes gray? | small, hopeful |
| 30 | 6.5–6.9s | PATROL (PATROL_G3) | No. | flat |
| 30 | 7.1–9.8s | MARCO (MARCO_G1) | I'm the driver. I said please stop eleven times. | tired, factual |
| 31 | 4.0–5.4s | PATROL (PATROL_G3) | Suspect in custody. | official, into the radio |
| 31 | 7.4–8.8s | HERO (HERO_V1) | No respawn. | a whisper |
| 32 | 7.0–8.4s | HERO (HERO_V1) | Do I get a loadout? | hopeful |
| 32 | 8.7–9.4s | PATROL (PATROL_G3) | A blanket. | flat |
| 33 | 7.3–9.0s | HERO (HERO_V1) | Lucia would have come with a boat. | soft, lonely |
| 34 | 2.0–3.4s | MARCO (MARCO_G1) | Don't make it weird. | gruff, avoiding eye contact |
| 34 | 4.4–5.4s | HERO (HERO_V1) | Your car? | small |
| 34 | 5.8–7.8s | MARCO (MARCO_G1) | Impounded. I took the bus. | dry |
| 35 | 1.5–3.4s | HERO (HERO_V1) | Why did you really say yes? | gentle |
| 35 | 4.6–8.4s | MARCO (MARCO_G1) | I got laid off three weeks ago. The bail was my rent. | quiet, steady, not looking at him |
| 36 | 0.6–5.0s | MARCO (MARCO_G1) | For once I wanted to say yes to something stupid that wasn't a subscription. | quiet, honest |
| 36 | 5.6–8.4s | HERO (HERO_V1) | I just wanted someone to ride with. | soft, sincere |
| 37 | 3.2–5.0s | HERO (HERO_V1) | Eighty-seven missed calls. | hoarse, disbelieving |
| 37 | 7.6–9.0s | HERO (HERO_V1) | Emotional cleaning? | flat |
| 38 | 3.8–6.4s | HERO (HERO_V1) | 'A studio should hire him.' | reading aloud, flat |
| 38 | 7.2–9.2s | HERO (HERO_V1) | 'Pay your rent, bro.' | dry |
| 39 | 1.8–3.6s | DETECTIVE (DETECTIVE_G2) | Good morning. We should talk. | level |
| 39 | 4.8–5.6s | HERO (HERO_V1) | Are you a— | reflex |
| 39 | 5.7–6.2s | DETECTIVE (DETECTIVE_G2) | Don't. | cutting |
| 39 | 8.0–9.2s | DETECTIVE (DETECTIVE_G2) | This is evidence. | flat |
| 40 | 3.1–8.5s | DETECTIVE (DETECTIVE_G2) | In the game, twenty seconds. In real life, we have your face, your plate and your Wi-Fi name. | flat, precise |
| 41 | 0.8–3.6s | DETECTIVE (DETECTIVE_G2) | Grand theft auto. Fleeing police. Petty theft. | reading, flat |
| 41 | 4.4–6.2s | HERO (HERO_V1) | Jason doesn't stop at the cap. | small, stubborn |
| 41 | 6.8–8.0s | DETECTIVE (DETECTIVE_G2) | Jason doesn't exist. | even |
| 42 | 0.8–4.6s | DETECTIVE (DETECTIVE_G2) | The stars don't go away. They become a file. Hearing is in March. | calm, final |
| 42 | 5.2–5.8s | HERO (HERO_V1) | March? | dazed |
| 42 | 6.4–8.4s | DETECTIVE (DETECTIVE_G2) | Justice is slow. Rent isn't. | even, last word |
| 43 | 0.8–3.0s | MARCO (MARCO_G1) | Fourteen months at three hundred. | tired, factual |
| 43 | 3.8–6.8s | HERO (HERO_V1) | A mortgage for twelve minutes of a convertible. | stunned |
| 43 | 7.2–7.8s | MARCO (MARCO_G1) | Eleven. | deadpan |
| 44 | 1.0–3.2s | IVR (IVR_V1) | Your call is important to us. | cheerful, synthetic |
| 44 | 4.0–6.4s | IVR (IVR_V1) | Press seven to dispute emotional cleaning. | even, synthetic |
| 44 | 7.0–7.6s | HERO (HERO_V1) | Seven. | dead |
| 45 | 4.4–7.4s | HERO (HERO_V1) | 'We're a family, but families have policies.' | reading, hollow |
| 46 | 3.4–5.8s | HERO (HERO_V1) | Ten percent for notoriety. | numb |
| 47 | 1.0–4.2s | VENDOR (VENDOR_G4) | I called because you ran. Not because of the cap. | dry, level |
| 47 | 6.2–7.4s | HERO (HERO_V1) | Fourteen ninety-nine. | quiet |
| 48 | 0.8–4.4s | VENDOR (VENDOR_G4) | I took a candy bar once. He made me sweep floors for a month. | quiet, steady |
| 48 | 5.6–7.4s | VENDOR (VENDOR_G4) | Best job I ever had. | dry warmth |
| 49 | 0.8–2.6s | VENDOR (VENDOR_G4) | You're the first one who came back. | dry |
| 49 | 3.4–5.8s | VENDOR (VENDOR_G4) | Saturdays, eight to two. You fold shirts. | matter-of-fact |
| 49 | 7.2–8.4s | HERO (HERO_V1) | Is that a job? | careful hope |
| 50 | 0.8–4.0s | MARCO (MARCO_G1) | The rental company hired me. They liked my timestamped log. | dry, a little proud |
| 50 | 4.6–7.0s | HERO (HERO_V1) | Promoted for being my getaway driver? | flat disbelief |
| 50 | 7.4–8.8s | MARCO (MARCO_G1) | For filing a report. | deadpan |
| 51 | 0.8–2.8s | VENDOR (VENDOR_G4) | Community service with a paycheck. | dry |
| 51 | 5.6–6.8s | HERO (HERO_V1) | Fourteen ninety-nine. | careful, polite |
| 52 | 7.4–8.0s | VENDOR (VENDOR_G4) | Don't. | dry, warning |
| 53 | 7.4–9.0s | HERO (HERO_V1) | Rules. One. Pay rent. | flat |
| 54 | 7.6–8.4s | HERO (HERO_V1) | Habit. | embarrassed |
| 55 | 1.0–2.6s | MARCO (MARCO_G1) | Mission passed? | dry curiosity |
| 55 | 3.4–7.0s | HERO (HERO_V1) | Respect: zero. Rent: plus ten percent. | flat, deadpan |
| 56 | 4.4–6.8s | HERO (HERO_V1) | Fourteen hours. Same as my shift. | flat, deadpan |



### Сценарий за копиране

HERO: “Six stars. And he still makes it to dinner.”

HERO: “Twenty seconds out of sight, and the whole city forgets.”

HERO: “He has a partner, a boat and a tan. I have a lease.”

HERO: “A family. Unpaid.”

MARCO: “Four hundred hours in Vice City?”

HERO: “Four hundred and twelve.”

HERO: “This weekend, I live like Jason.”

MARCO: “Jason has Lucia. Who's Lucia here?”

MARCO: “No.”

HERO: “You have a car.”

MARCO: “One window works. It doesn't close.”

MARCO: “Okay. One weekend.”

HERO: “Why?”

MARCO: “Free noodles.”

HERO: “Are you a getaway car? Because I'd go twenty over for you.”

MARCO: “Nobody talks like that.”

HERO: “He does.”

HERO: “I'm stealing your car.”

MARCO: “You're in my passenger seat.”

HERO: “Act scared.”

MARCO: “Oh no.”

HERO: “Are you a cop? You can arrest me any time.”

DETECTIVE: “I'm a detective. Please don't say that to a detective.”

VENDOR: “Sir. That's fourteen ninety-nine.”

VENDOR: “I'm calling the police.”

HERO: “One star! I'm Jason.”

MARCO: “That's a cap.”

VENDOR: “He ran. That's why I called.”

PATROL: “Gray hatchback. One window open. Plate read.”

HERO: “Stars... clearing.”

MARCO: “The window.”

HERO: “It worked! Stars gone!”

MARCO: “There were no cops here.”

MARCO: “You stole a cap. The car wash cost the same.”

HERO: “I'm trending.”

HERO: “Are you a heist? Because I've been planning you all weekend.”

DETECTIVE: “That's the cap video.”

DETECTIVE: “If you're planning anything else, don't.”

HERO: “She likes me.”

MARCO: “She gave you her card because you're a suspect.”

HERO: “Tonight, a real wheel.”

DETECTIVE: “Small crimes first. Always. Then they get ambitious.”

HERO: “That's my wheel.”

MARCO: “That's a rental with a tracker.”

HERO: “Trackers are for NPCs.”

HERO: “Mission: wheels.”

MARCO: “Please don't.”

HERO: “Even stolen cars want my card.”

MARCO: “Please stop.”

DISPATCH: “Vehicle moving without an authorized driver.”

PATROL: “All units, stolen convertible, northbound.”

HERO: “Two stars!”

LOUDSPEAKER: “Driver of the convertible, pull over and turn off the engine.”

HERO: “Helicopter! That's three stars!”

HERO: “The stars aren't clearing.”

MARCO: “Where are you?”

HERO: “They lose you around corners...”

PATROL: “Stop. Hands where I can see them.”

MARCO: “Get in!”

HERO: “I think I'm done.”

PATROL: “You have the right to remain silent.”

HERO: “Is this where the screen goes gray?”

PATROL: “No.”

MARCO: “I'm the driver. I said please stop eleven times.”

PATROL: “Suspect in custody.”

HERO: “No respawn.”

HERO: “Do I get a loadout?”

PATROL: “A blanket.”

HERO: “Lucia would have come with a boat.”

MARCO: “Don't make it weird.”

HERO: “Your car?”

MARCO: “Impounded. I took the bus.”

HERO: “Why did you really say yes?”

MARCO: “I got laid off three weeks ago. The bail was my rent.”

MARCO: “For once I wanted to say yes to something stupid that wasn't a subscription.”

HERO: “I just wanted someone to ride with.”

HERO: “Eighty-seven missed calls.”

HERO: “Emotional cleaning?”

HERO: “'A studio should hire him.'”

HERO: “'Pay your rent, bro.'”

DETECTIVE: “Good morning. We should talk.”

HERO: “Are you a—”

DETECTIVE: “Don't.”

DETECTIVE: “This is evidence.”

DETECTIVE: “In the game, twenty seconds. In real life, we have your face, your plate and your Wi-Fi name.”

DETECTIVE: “Grand theft auto. Fleeing police. Petty theft.”

HERO: “Jason doesn't stop at the cap.”

DETECTIVE: “Jason doesn't exist.”

DETECTIVE: “The stars don't go away. They become a file. Hearing is in March.”

HERO: “March?”

DETECTIVE: “Justice is slow. Rent isn't.”

MARCO: “Fourteen months at three hundred.”

HERO: “A mortgage for twelve minutes of a convertible.”

MARCO: “Eleven.”

IVR: “Your call is important to us.”

IVR: “Press seven to dispute emotional cleaning.”

HERO: “Seven.”

HERO: “'We're a family, but families have policies.'”

HERO: “Ten percent for notoriety.”

VENDOR: “I called because you ran. Not because of the cap.”

HERO: “Fourteen ninety-nine.”

VENDOR: “I took a candy bar once. He made me sweep floors for a month.”

VENDOR: “Best job I ever had.”

VENDOR: “You're the first one who came back.”

VENDOR: “Saturdays, eight to two. You fold shirts.”

HERO: “Is that a job?”

MARCO: “The rental company hired me. They liked my timestamped log.”

HERO: “Promoted for being my getaway driver?”

MARCO: “For filing a report.”

VENDOR: “Community service with a paycheck.”

HERO: “Fourteen ninety-nine.”

VENDOR: “Don't.”

HERO: “Rules. One. Pay rent.”

HERO: “Habit.”

MARCO: “Mission passed?”

HERO: “Respect: zero. Rent: plus ten percent.”

HERO: “Fourteen hours. Same as my shift.”



Type NEXT for your thumbnail prompt, title ideas, and copy-ready video description.
