"""The story of "Two Puppies. One Got Adopted." (62 clips, 10:20): cast, hooks and the clip-by-clip plan.

This is the single source of the plan. make_prompts.py (written after the plan is approved) imports it.
Run: python3 story.py  ->  checks the plan and writes Two-Puppies-Outline-v2.md
"""
import re
from pathlib import Path

TITLE = "Two Puppies. One Got Adopted."
N = 62
HERE = Path(__file__).parent

# id: (who, look, Flow voice)
CAST = {
    "HERO_V1": ("Мъжът, нашият герой", "**бяла якичка** като на тениска, само якичката, без тениската", "Achird"),
    "WIFE_G1": ("Жената", "**дълга права бяла коса**, сресана зад раменете", "Zephyr"),
    "WORKER_G2": ("Жената от приюта", "бяла престилка", "Kore"),
    "VET_G3": ("Ветеринарят", "бяла слушалка", "Charon"),
    "VISITOR_G4": ("Посетителката", "бяла шапка с широка периферия", "Callirrhoe"),
    "SELLER_G5": ("Продавачът в зоомагазина", "бяла вратовръзка", "Puck"),
    "GURU_G6": ("Кучешкият „експерт“ от интернет", "бяла лента на челото", "Fenrir"),
    "DRIVER_G7": ("Шофьорът на буса", "бяла фуражка", "Algenib"),
    "PEANUT": ("Булдогчето", "малък английски булдог, червено и бяло", "не говори"),
    "BUTTER": ("Другото кученце", "без порода, рошаво, златисто; едното ухо стърчи, другото виси", "не говори"),
    "PUPS": ("Двете кученца заедно", "обща картинка на Peanut и Butter, брои се за един герой", "не говорят"),
}
SHORT = {"HERO_V1": "мъжът", "WIFE_G1": "жената", "WORKER_G2": "служителката", "VET_G3": "ветеринарят", "VISITOR_G4": "посетителката",
         "SELLER_G5": "продавачът", "GURU_G6": "експертът", "DRIVER_G7": "шофьорът", "PEANUT": "Peanut", "BUTTER": "Butter", "PUPS": "двете кученца"}
H, W, K, VET, V, S, G, D, P, B, PP = ("HERO_V1", "WIFE_G1", "WORKER_G2", "VET_G3", "VISITOR_G4", "SELLER_G5", "GURU_G6", "DRIVER_G7",
                                      "PEANUT", "BUTTER", "PUPS")

# (act title, number of clips)
ACTS = [("Намерени в дъжда", 2), ("Приютът", 6), ("Двойката", 9), ("Загадката", 15), ("Петък, осем часа", 10), ("Вечерята и споменът", 6), ("Връщането", 7), ("Заедно", 7)]

# (first frame, what happens, [(speaker, line)], characters attached in Flow, at most 3)
CLIPS = [
    # 1. Намерени в дъжда (началото „Избери едното“, избрано от Ralitsa на 28.12.2026)
    ("Близък план от земята, нощ и порой: двете кученца треперят, притиснати едно в друго",
     "Зад затворен магазин двете мръзнат в дъжда, Peanut пази Butter с тялото си. Светва фенерче. Шофьорът има една клетка и иска да изберат едното. Вратичката ѝ скърца и се отваря.",
     [(D, "We have one cage. Pick one."), (K, "There are two."), (D, "That's why I said pick.")], [D, K, PP]),
    ("От мокрия картон, под ъгъл: половината хлебче е най-отпред, носът на Peanut е до него",
     "Гладният Peanut не яде, а побутва половината си към Butter. Butter слага глава на врата му. Тя вижда, прегръща и двете и решава: и двете тръгват.",
     [(K, "They saved half."), (D, "One cage."), (K, "Then they'll share. They know how.")], [D, K, PP]),
    # 2. Приютът
    ("Близък план от пода, купичката е най-отпред", "Последната купичка за деня. Peanut изяжда точно половината, спира и я побутва с нос към Butter. Над клетката се навежда шапка.",
     [(K, "One bowl. Two of you. Sorry."), (V, "Which one is the real breed?")], [K, V, PP]),
    ("Над рамото на посетителката", "Тя сочи Peanut. Butter маха с опашка, все едно говорят за него.",
     [(V, "That one. What brand is the other?"), (K, "He's a dog.")], [K, V, PP]),
    ("Отстрани, до отворената клетка", "Peanut заспива в ръцете ѝ и хърка като косачка. Тя го връща.",
     [(V, "He snores."), (K, "He's a bulldog."), (V, "Do you have a quiet one?")], [K, V, PP]),
    ("През телефона на стойката", "„Експертът“ се снима с Peanut. Butter учтиво се отмества от кадъра, после пак сяда до приятеля си. Експертът си тръгва без куче.",
     [(G, "This one gets views. Can you move the other one? Perfect. Adopt, don't shop!")], [G, PP]),
    ("Отвътре в клетката, към вратата", "Черти с тебешир на дъската: 23 под Peanut, нула под Butter. Всеки път, когато някой е минавал, Butter е махал с опашка.",
     [(K, "Twenty-three people asked about Peanut today. Butter... tomorrow, maybe.")], [K, PP]),
    ("Отгоре, нощ, дъжд по прозореца", "Двете са под едно одеяло. Butter ляга от студената страна, до вратата. Лампата угасва.",
     [(K, "Goodnight, Peanut. Goodnight, Butter. Somebody's coming for you. I promise.")], [K, PP]),
    # 3. Двойката
    ("Екранът на лаптопа свети върху лицата им", "Диванът вечерта. Тя вече е влюбена в снимка на булдог.",
     [(W, "Look at that face! I need a bulldog."), (H, "He looks like my boss.")], [H, W]),
    ("Иззад дивана, лаптопът е между тях", "Стигат до цената на развъдника.",
     [(H, "Four thousand dollars?"), (W, "He comes with a certificate."), (H, "I don't have a certificate.")], [H, W]),
    ("Кухненската маса, една нова купичка в средата", "Малкото решение, от което тръгва всичко: първо приютите и само едно куче. Тя вече е купила купичка. Една.",
     [(W, "Let's check the shelters first."), (H, "One dog. We agree? One."), (W, "One.")], [H, W]),
    ("Входът на приюта, отвътре", "Двойката влиза. Кафемашината пуши.",
     [(K, "Welcome. Forty dogs, one broken coffee machine."), (H, "Do you have... a bulldog?"), (K, "Of course.")], [H, W, K]),
    ("Ниско, от нивото на кученцата", "Тя кляка пред клетката. Двете кученца махат еднакво силно.",
     [(W, "Oh! He's perfect."), (W, "And who is this?"), (H, "That one's not a bulldog.")], [H, W, PP]),
    ("Тесен кадър: само Peanut и ръбът на купичката", "Peanut изяжда половината и я побутва настрани. Двойката не вижда към кого, защото кадърът е тесен. Точно тогава мъжът го вдига.",
     [(W, "He pushed his bowl away. So polite."), (H, "Good. He's cheap to feed.")], [H, W, P]),
    ("Гишето, документите са отпред", "Жената от приюта започва важното изречение, но мъжът я прекъсва, а телефонът зад нея звъни.",
     [(K, "Before you sign... they've always shared ev..."), (H, "We only have room for one."), (K, "Sign here.")], [H, W, K]),
    ("Дългият коридор, към изхода", "Вратата на клетката щраква. Тя се обръща на прага и косата ѝ се завърта: Butter побутва половината към мястото, на което беше Peanut.",
     [(W, "Bye, little one."), (H, "Come on. He'll find someone.")], [H, W, PP]),
    ("През решетката, вечер, одеялото е полупразно", "Butter за първи път има цяла купичка. Изяжда точно половината, побутва я към празното място и ляга с лице към вратата.",
     [(K, "All yours tonight, Butter."), (K, "He's not coming back, buddy.")], [K, B]),
    # 4. Загадката
    ("От прага, на височината на Peanut", "Peanut разглежда новия си дом: легло, играчка, диван.",
     [(H, "This is your kitchen. That's your sofa. That was my sofa.")], [H, W, P]),
    ("Кухненският под, купичката на преден план", "Първата вечеря. Изяжда половината, спира и побутва купичката към празното до него.",
     [(W, "Is he full?"), (H, "He's a bulldog. They're never full.")], [H, W, P]),
    ("Същата композиция, но в клетката", "По същото време Butter прави същото движение.",
     [(K, "Butter, you have to eat. Half is not dinner.")], [K, B]),
    ("Рафтовете на зоомагазина, отдолу нагоре", "Продавачът вади най-скъпата торба, все едно е вино.",
     [(S, "Organic wild salmon. Blessed by a monk. Sixty dollars."), (H, "I eat noodles.")], [H, S, P]),
    ("Отгоре, купичката като чиния в ресторант", "Сьомгата е сервирана с магданоз. Peanut оставя половината. Мъжът мери с линийка.",
     [(H, "Exactly half. He's not sick. He's an accountant.")], [H, W, P]),
    ("Спалнята нощем, лаптопът свети", "Тя търси в интернет какво му е. Peanut хърка между тях.",
     [(W, "It says he has nine diseases. Or he's a cat."), (H, "Scroll down.")], [H, W, P]),
    ("Масата за прегледи, отстрани", "Ветеринарят слуша Peanut, а той го ближе по слушалката.",
     [(VET, "He's perfectly healthy. That'll be three hundred dollars."), (H, "For healthy?"), (VET, "Sick is four hundred.")], [H, VET, P]),
    ("През решетката, зад Butter", "Посетителката се връща и този път спира пред Butter. Той маха толкова силно, че пада.",
     [(V, "Does he come in a smaller size?"), (K, "He comes in a cage. Want to change that?")], [K, V, B]),
    ("Иззад лаптопа, към мъжа и Peanut", "Платена консултация с „експерта“ на екрана.",
     [(G, "He's not leaving food. He's setting a boundary."), (H, "With the bowl?"), (G, "That's ninety-nine dollars.")], [H, P, G]),
    ("Отгоре над кучешкото легло, нощ", "Peanut спи само в едната половина на леглото си и пази другата празна.",
     [(W, "He only uses half the bed too."), (H, "Finally, someone in this house does.")], [H, W, P]),
    ("От пода, буря, светкавица зад прозореца", "Тя носи второ одеяло и иска да го премести в средата. Butter не мърда от своята половина. Тя разбира, че мястото е заето.",
     [(K, "Move over, buddy. There's plenty of room."), (K, "Okay. It's taken.")], [K, B]),
    ("Витрината отвън, рошав златист моп", "Peanut вижда моп, който изглежда точно като Butter, и полудява от радост.",
     [(H, "That's a mop."), (W, "He thinks he knows it."), (H, "He has taste. It's on sale.")], [H, W, P]),
    ("Кухнята, мопът е облегнат до купичката", "Купили са мопа. Peanut изяжда половината и побутва останалото към него.",
     [(H, "He's feeding the mop."), (W, "Maybe the mop is hungry.")], [H, W, P]),
    ("Черно-бял запис от домашна камера", "3 през нощта: Peanut бута купичката си през цялата къща до входната врата и сяда да чака.",
     [(H, "Three a.m. He takes it to the door."), (W, "Who is coming?"), (H, "Not us. We live here.")], [H, W, P]),
    ("Широк кадър, клетки до тавана", "Приютът е препълнен. Тя брои и погледът ѝ спира на Butter.",
     [(K, "Forty-three dogs. Forty cages. And everyone wants one with papers.")], [K, B]),
    # 5. Петък, осем часа
    ("Червен етикет в едър план", "Шофьорът закача червен етикет на клетката на Butter. Зрителят вече знае, двойката не.",
     [(D, "Friday, eight a.m. Ten dogs to the big facility."), (K, "Where?"), (D, "Six hours north.")], [K, D, B]),
    ("От пода, двамата са седнали един до друг", "Тя дели сандвича си с Butter. Той изяжда половината от своята половина и пази останалото.",
     [(K, "You don't even know what Friday is. Good.")], [K, B]),
    ("Хладилникът, документите висят на магнит", "Тя вижда прегъната снимка от приюта: Peanut, а иззад сгъвката стърчи златисто ухо. Точно тогава пицата загаря.",
     [(W, "Is that an ear?"), (H, "Whose? We don't have any."), (H, "The pizza's burning!")], [H, W]),
    ("Огледало, Butter е пред него", "Сряда. Тя го сресва за посетителите и изправя висящото му ухо. То пак пада.",
     [(K, "Big day. Try to look purebred."), (K, "Perfect. Nobody will know.")], [K, B]),
    ("Ръката на посетителката върху резето", "Тя отваря клетката. Надежда! Тогава от входа се чува лай на ново куче.",
     [(V, "Maybe I could get used to him."), (V, "Oh! Is that one new?")], [K, V, B]),
    ("Входната врата отвътре, Peanut е пред нея", "Четвъртък сутрин. Peanut бута половината до вратата и драска. Мъжът отваря, а той излиза с купичката в уста.",
     [(H, "Maybe he wants to go out."), (H, "With his dinner?")], [H, P]),
    ("Улицата по залез, отзад", "Peanut води, с купичката в уста. На две преки светва табелата с лапа на приюта. Мъжът го вдига и се обръща обратно.",
     [(H, "Buddy, restaurants usually bring the food to you.")], [H, P]),
    ("Едър план: сгънато одеяло в кашон", "Четвъртък вечер. Тя събира нещата на Butter. Той си слага брадичката върху купичката.",
     [(K, "Tomorrow you get a long car ride."), (K, "You can't take it with you, Butter.")], [K, B]),
    ("Антрето, отстрани", "Мъжът излиза за нощна смяна. Peanut гледа вратата.",
     [(H, "Night shift. Back at seven. Don't let him feed the mop."), (W, "I make no promises.")], [H, W, P]),
    ("Дворът на приюта, дъжд, фаровете на буса", "Бусът вече е паркиран за сутринта.",
     [(D, "Eight sharp."), (K, "What if somebody comes at nine?")], [K, D]),
    # 6. Вечерята и споменът
    ("Тиганът отгоре, пара", "Тя е сама и готви. Говори на Peanut.",
     [(W, "Half for me. Half for him, for the morning.")], [W, P]),
    ("Чинията отпред, Peanut отзад на фокус", "Отделя половината и в същия миг Peanut отмества своята. Тя поглежда чинията, купичката, чинията. Камерата влиза в очите ѝ, кухнята заглъхва.",
     [(W, "Half for me... half for...")], [W, P]),
    ("**СПОМЕН** през нейните очи, кичури от косата ѝ по краищата", "Приютът, но кадърът вече е широк: виждаме към кого Peanut побутва купичката. Към Butter.",
     [(W, "He pushed his bowl away..."), (H, "That one's not a bulldog.")], [H, PP]),
    ("**СПОМЕН** през нейните очи, над гишето", "Жената от приюта казва цялото изречение, без никой да я прекъсва.",
     [(K, "Before you sign... they've always shared everything. Every bowl. Every night.")], [K, H]),
    ("**СПОМЕН**, бавно: косата ѝ се завърта на прага", "Тя се обръща. Butter е сам зад решетката и побутва половината към празното място.",
     [(H, "He'll find someone.")], [W, B]),
    ("Същата композиция, но в кухнята", "Същото движение, но вече е Peanut. Цветовете се връщат. Сълза. Тя го прегръща.",
     [(W, "He's not full. He's saving it.")], [W, P]),
    # 7. Връщането
    ("Масата сутринта: чиния и купичка една до друга", "Мъжът се прибира. Половин вечеря и половин купичка, едно до друго. Разбира и той. Купичката тръгва с тях.",
     [(W, "We didn't take one dog. We took half."), (H, "Get the car.")], [H, W, P]),
    ("Отвътре в клетката, през отворената врата", "Клетката е празна. На пода има купичка, пълна до половината.",
     [(H, "Where is he? Where's the other one?")], [H, W, P]),
    ("Коридорът, жената от приюта е с празното одеяло в ръце", "Мъжът вече тича навън. Двете жени разбират едновременно.",
     [(K, "The van left two minutes ago."), (W, "He saved him half. Every night."), (K, "So did Butter.")], [W, K, P]),
    ("Порталът отпред, бариерата се вдига", "Мъжът тича с късите си крачета и застава пред буса с разперени ръце.",
     [(H, "Stop! You have half of our dog!"), (D, "I have ten whole dogs.")], [H, D]),
    ("Кабината на буса, през страничното стъкло", "Peanut излайва веднъж. Тишина. От буса му отговаря друг лай.",
     [(D, "That's the quiet one. He never barks."), (H, "He does now.")], [H, D, P]),
    ("Отвътре в буса, вратите се отварят към светлината", "Двете се виждат и се затичват. Почти без думи.",
     [(K, "Go on, Peanut.")], [K, PP]),
    ("Асфалтът, отгоре, всички са седнали", "Тя слага на земята купичката от снощи. Butter изяжда половината и побутва останалото към Peanut.",
     [(H, "Half of a half."), (W, "Peanut... and Butter. I can't believe we didn't ask.")], [H, W, PP]),
    # 8. Заедно
    ("Гишето, този път откъм жената от приюта", "Същото гише, същите документи. Сега мъжът слуша.",
     [(K, "Before you sign..."), (H, "We're listening. To the whole sentence."), (K, "They both snore.")], [H, W, K]),
    ("Закачалки с пуловерчета, през тях", "Зоомагазинът. Peanut и Butter пробват еднакви червени пуловери.",
     [(S, "One sweater or two?"), (H, "Two. Matching. We learned our lesson."), (S, "And the monk salmon?"), (H, "Half.")], [H, S, PP]),
    ("Коридорът като моден подиум", "Модно ревю вкъщи, с еднаквите пуловери. Връща се първият въпрос от филма.",
     [(W, "And here comes the autumn collection!"), (H, "Which one is the real breed?"), (W, "Yes.")], [H, W, PP]),
    ("Огромно ново легло, отгоре", "Мъжът е сглобил най-голямото легло, останали са му три винта. Двете спят на купчинка в единия край.",
     [(H, "Biggest bed in the store."), (W, "They're using half.")], [H, W, PP]),
    ("Мопът и Butter един до друг, в гръб", "Butter ляга до мопа. Не се различават.",
     [(W, "So that's who the mop was."), (H, "Which one do I mop with?")], [H, W, PP]),
    ("Две нови пълни купички, от пода", "Бутат едната настрани и ядат от другата, на половина. После оставят по малко и я побутват заедно към двойката.",
     [(H, "Two new bowls. Eighty dollars."), (W, "They still use one.")], [H, W, PP]),
    ("Четиримата на пода, купичката е в средата", "Двойката гледа гранулите. После всички се гушкат в новото легло, на слънце. Край с усмивка.",
     [(W, "They saved us half."), (H, "You go first.")], [H, W, PP]),
]

HOOKS = [
    ("0:00", 1, "Двете кученца мръзнат в пороя, едното пази другото с тялото си"),
    ("0:03", 1, "„We have one cage. Pick one.“ Две кученца, едно място"),
    ("0:08", 1, "Вратичката на клетката се отваря: кое ще вземат?"),
    ("0:11", 2, "Гладното кученце не яде, а дава хлебчето си на приятеля"),
    ("0:16", 2, "„They saved half.“ — „One cage.“ Ще ги раздели ли?"),
    ("0:22", 3, "„One bowl. Two of you. Sorry.“ Пак е едно за двама"),
    ("0:28", 3, "„Which one is the real breed?“"),
    ("1:00", 7, "23 души за Peanut, нула за Butter"),
    ("2:20", 15, "Прекъснатото изречение: какво щеше да каже?"),
    ("2:40", 17, "Butter оставя половината за някого, когото го няма"),
    ("3:50", 24, "„He's perfectly healthy. That'll be three hundred dollars.“"),
    ("4:50", 30, "Peanut храни моп, който прилича на Butter"),
    ("5:20", 33, "Петък, 8:00: зрителят знае, двойката не"),
    ("6:20", 39, "Peanut почти стига до приюта, а мъжът го връща"),
    ("7:10", 44, "Двете половини в един и същи миг"),
    ("7:30", 46, "Цялото изречение"),
    ("8:10", 50, "Празната клетка"),
    ("8:50", 54, "Срещата"),
    ("10:10", 62, "„They saved us half.“ — „You go first.“"),
]


def ts(sec):
    return f"{sec // 60}:{sec % 60:02d}"


def words(lines):
    return sum(len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", t)) for _, t in lines)


def check():
    """Returns (errors, notes). Errors stop the build; notes are things to look at."""
    err, notes = [], []
    if len(CLIPS) != N or sum(n for _, n in ACTS) != N:
        err.append(f"clips {len(CLIPS)}, acts {sum(n for _, n in ACTS)}, expected {N}")
    frames = {}
    for i, (frame, _, lines, chars) in enumerate(CLIPS, 1):
        if len(chars) > 3:
            err.append(f"clip {i}: {len(chars)} characters, Flow takes 3")
        for who, _t in lines:
            if who not in chars and not (45 <= i <= 47):  # in the memory a voice may come as an echo
                err.append(f"clip {i}: {who} speaks but is not attached")
        if frame in frames:
            err.append(f"clip {i}: same first frame as clip {frames[frame]}")
        frames[frame] = i
        w = words(lines)
        if w > 18:
            err.append(f"clip {i}: {w} words, at most 18")
        if w < 8:
            notes.append(f"clip {i}: {w} words")
    for t, clip, _ in HOOKS:
        m, s = map(int, t.split(":"))
        if (m * 60 + s) // 10 + 1 != clip:
            err.append(f"hook {t} is not in clip {clip}")
    return err, notes


def outline_md():
    out = [f"# {TITLE}: план на клиповете", "",
           "62 клипа × 10 сек = **10:20**, 16:9, 3D, реплики на английски, без разказвач. Концепцията, планът и новото начало (клипове 1 и 2) са одобрени на 28.12.2026. "
           "Пише се от `story.py`.", "",
           "**Движението, което носи историята:** кученцето изяжда точно половината, спира и побутва купичката с нос към приятеля си. "
           "Когато приятеля го няма, я побутва към празното място.", "",
           "## Героите", "", "| Кой | Как изглежда | Глас от Flow |", "| --- | --- | --- |"]
    out += [f"| {a} (`{k}`) | {b} | {c} |" for k, (a, b, c) in CAST.items()]
    out += ["", "## Куките", "", "| Секунда | Клип | Какво държи зрителя |", "| --- | --- | --- |"]
    out += [f"| {t} | {c} | {x} |" for t, c, x in HOOKS]
    i = 0
    for a, (name, n) in enumerate(ACTS, 1):
        out += ["", f"## {a}. {name} ({ts(i * 10)}–{ts((i + n) * 10)})", "", "| Клип | Време | Първи кадър | Какво става | Реплики |", "| --- | --- | --- | --- | --- |"]
        for frame, what, lines, _ in CLIPS[i:i + n]:
            i += 1
            talk = "<br>".join(f"{SHORT[w]}: „{t}“" for w, t in lines)
            out.append(f"| {i} | {ts((i - 1) * 10)} | {frame} | {what} | {talk} |")
    out += ["", "## Как се прави споменът (клипове 44–48)", "",
            "1. **Вход (44):** камерата влиза в очите ѝ, а звукът на кухнята заглъхва.",
            "2. **Спомен (45–47):** гледаме през нейните очи, с кичури от косата ѝ по краищата на кадъра. Меки размити краища, топли избледнели цветове, забавено движение, гласове като ехо.",
            "3. **Изход (48):** същото побутване на купичката, но вече е Peanut в кухнята, с нормални цветове и звук.",
            "4. Размиването, цветовете и ехото се слагат на компютъра след Flow, за да са еднакви в трите клипа (0 кредита).",
            "5. Подготвено е по-рано: в 14 кадърът е тесен и не се вижда към кого е купичката, в 15 изречението е прекъснато, в 16 тя се обръща. Споменът допълва и трите.", "",
            "## Разбивка по дни", "", "По 5 клипа (50 безплатни кредита) на ден, общо 13 дни и 620 кредита, в отделен акаунт във Flow.", ""]
    return "\n".join(out)


if __name__ == "__main__":
    errors, notes = check()
    print("грешки:", errors or "няма")
    print("под 8 думи:", notes or "няма")
    if not errors:
        (HERE / "Two-Puppies-Outline-v2.md").write_text(outline_md(), encoding="utf-8")
        print("записано: Two-Puppies-Outline-v2.md")
