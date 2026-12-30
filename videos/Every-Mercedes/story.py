# -*- coding: utf-8 -*-
"""Планът на „What If You Had Every Mercedes“: 55 клипа по 10 секунди.

Тук е единственият източник за сцените и репликите. Пуска се с
    python3 story.py
и пише Every-Mercedes-Outline.md, след като провери бройките.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

H, L, N, V, K, U, B, W, O, P = (
    "HERO", "LAWYER", "NEIGHBOR", "VALET", "KID", "UNCLE", "BAKER", "WASHER", "OWNER A", "OWNER B")

# (част, кола) -> списък от (какво става, реплики, чувство)
PARTS = [
    ("Начало", [
        ("Вечер пред хотела, падат първите капки. Пиколото спира с длан бял Sprinter с героя, а до тях блести черен G-Class. Три бързи кадъра, първият срез до 0:03.",
         [(V, "Deliveries go round the back."), (H, "Yesterday you called me sir."), (V, "Yesterday you had a G-Class.")],
         "несправедливост"),
        ("Няколко дни по-рано, сутрин. Девет ключа се изсипват върху малката му кухненска маса.",
         [(L, "Your uncle left you nine Mercedes. You keep one."), (H, "Which one?"), (L, "Drive them all. You'll find out.")],
         "любопитство"),
    ]),
    ("A-Class", [
        ("Героят гали звездата на първата си кола, а съседката гледа през оградата.",
         [(N, "Is that the small one?"), (H, "It's a Mercedes."), (N, "That wasn't the question.")], "неудобство"),
        ("Паркира за пети път пред хлебарницата, за да се вижда звездата от витрината.",
         [(B, "You've parked five times."), (H, "The star was facing the wrong way.")], "смях"),
        ("На масата побутва ключа сантиметър по сантиметър към средата, докато всички го видят.",
         [(H, "Oh, is that mine? So embarrassing."), (B, "You've been moving it for ten minutes.")], "неудобство"),
        ("Адвокатът чете папката на предната седалка, а героят стиска волана на завоя.",
         [(L, "An early one tipped over in a test."), (H, "Tipped over?"), (L, "That's why it got stability control.")], "страх, после облекчение"),
        ("Вечерта връща ключа уж същият човек, но в кухнята му на всичко е залепена хартиена звезда.",
         [(L, "Did it change you?"), (H, "Not at all."), (L, "There's a star on your toaster.")], "смях"),
    ]),
    ("C63 AMG", [
        ("Шест без две, улицата спи. Той докосва копчето съвсем леко, моторът гръмва и прозорците светват един след друг.",
         [(H, "Sorry! Is it always this loud?"), (N, "It's six in the morning!")], "ужас"),
        ("Опитва да се измъкне тихичко, но колата пука и алармите на цялата улица запищяват.",
         [(H, "I'm only going to the bakery!"), (N, "It's eighty meters!")], "срам"),
        ("Спира пред хлебарницата след дванайсет секунди път. Чашите още звънят по рафтовете.",
         [(B, "I heard you leave the house."), (H, "One croissant, please."), (B, "The whole town heard you.")], "неудобство"),
        ("Вече му харесва. Форсира на светофара, а съседката го настига с колело.",
         [(N, "Didn't I see you ten minutes ago?"), (H, "I'm in sport mode.")], "смях"),
        ("Прибира се през нощта и гаси мотора. Цялата улица го чака по пижами със скръстени ръце.",
         [(H, "I'll push it next time."), (N, "There won't be a next time.")], "вина"),
    ]),
    ("GLE", [
        ("За наказание съседката му води внучето си. Зад тях е джип колкото къщата.",
         [(N, "You woke him up. You take him to school."), (H, "With this? It's enormous.")], "безпомощност"),
        ("Детето е мъничка точка на огромната задна седалка. През прозореца училището вече се вижда.",
         [(H, "Comfortable back there?"), (K, "Where are you?"), (K, "I can see the school from here.")], "смях"),
        ("Двайсет еднакво големи джипа стоят в задръстване пред училището, всеки с по едно дете.",
         [(H, "Why is nobody moving?"), (K, "Everyone drives so the kids don't have to walk.")], "абсурд"),
        ("Паркира на две места. Детето слиза и му подава ръка.",
         [(K, "Can we walk tomorrow?"), (H, "It has massage seats."), (K, "You can't hold my hand in there.")], "нежност"),
        ("Всички датчици пищят и той не може да излезе. Детето му маха от прозореца на класната стая.",
         [(H, "How do I get out?"), (K, "Same as everybody. You wait.")], "безпомощност"),
    ]),
    ("G-Class", [
        ("Вратата се хлопва като на сейф. Съседката сама отстъпва назад в собствения си двор.",
         [(N, "Good morning, sir."), (H, "You never called me sir."), (N, "You never looked like this.")], "власт"),
        ("Адвокатът чете папката, докато джипът минава важно по гладка градска улица.",
         [(L, "It was designed for mountains and armies."), (H, "Perfect. I need a parking spot downtown.")], "сарказъм"),
        ("На автомивката плаща да му сложат с четчица чиста кал.",
         [(H, "A little more mud on the left."), (W, "Real mud is free, you know."), (H, "But it's dirty.")], "абсурд"),
        ("Позира за снимка с едно колело върху бордюра, а локвата заобикаля отдалеч.",
         [(H, "Into the wild."), (N, "That's a bicycle lane."), (H, "The wild bicycle lane.")], "смях"),
        ("Хотелът. Пиколото се покланя почти до земята и отмества другите коли.",
         [(V, "Welcome, sir. Shall I park it?"), (H, "Leave it in front. People need it.")], "гордост"),
        ("Носят му кроасана на сребърен поднос. В стъклото той вижда отражение на важен човек.",
         [(V, "We'll remember you, sir."), (H, "Really?"), (V, "Always."), (H, "He'll remember me.")], "щастие, което ще заболи"),
    ]),
    ("Sprinter", [
        ("На мястото на джипа стои бял бус, пълен с пратки до тавана.",
         [(L, "The last driver quit. These are due by noon."), (H, "How many?"), (L, "Yes.")], "паника"),
        ("Лепи бележка „няма никого“ и хуква, а вратата зад него вече е отворена.",
         [(H, "Nobody home!"), (B, "I'm standing right here."), (H, "Too late. It's in the system.")], "смях"),
        ("Същата улица, която вчера му правеше път, днес само свири и никой не го пуска.",
         [(H, "Yesterday they all stopped for me."), (N, "Yesterday we were scared of you.")], "несправедливост"),
        ("Минути след първия кадър на филма: задният двор на хотела, дъжд, кофи. Той държи тежък кашон, а пиколото гледа само листа.",
         [(V, "Sign here, driver."), (H, "You said you'd always remember me."), (V, "Who?")], "болка"),
        ("Седи на стъпалото на буса в дъжда със смачкан кроасан. Човекът от автомивката му подава половината си чай.",
         [(W, "First day?"), (H, "Does it get better?"), (W, "The van does. People don't.")], "нежност"),
        ("Пиколото отваря кашона: подарък за любимия им гост с G-Class. Адресиран е до самия герой.",
         [(V, "For our favorite guest. Do you know him?"), (H, "I used to.")], "болка"),
    ]),
    ("S-Class (най-новата)", [
        ("Вратата се отваря сама. Той сяда отзад, завива се с одеяло и чака колата да тръгне.",
         [(H, "To the office, please."), (H, "Take your time. I'm very important.")], "самодоволство"),
        ("Четирийсет минути по-късно колата е на същото място, с листа по капака. Съседката чука на стъклото.",
         [(N, "Who are you waiting for?"), (H, "The driver. He's very discreet."), (N, "There's no one in front.")], "неудобство"),
        ("Вместо да слезе, той се провира между седалките и се заклещва с крака нагоре.",
         [(H, "A man like me doesn't use the front door."), (N, "A man like you is stuck.")], "смях"),
        ("Говори важно по телефона пред всички и точно тогава телефонът му звъни.",
         [(H, "Sell it! Sell all of it!"), (K, "Your phone is ringing.")], "срам"),
        ("Детето тича с рисунка, а тъмното стъкло бавно се вдига пред лицето му.",
         [(K, "I drew us walking!"), (H, "Have your people call my people."), (K, "I'm six.")], "болка"),
        ("Нощ, сам на задната седалка. Рисунката е под чистачката: двамата за ръка, без кола. Не може да я стигне.",
         [(H, "Could someone get that for me?"), (H, "Hello? Anyone?")], "самота"),
    ]),
    ("GLC", [
        ("Лепи детската рисунка на таблото на скромен сив джип, а зад него всеки гараж на улицата се отваря със същия.",
         [(H, "Finally, something different."), (L, "Very different, sir."), (H, "Nobody on my street has one.")], "сарказъм"),
        ("Паркинг с 40 еднакви сиви GLC. Натиска ключа и мигат всичките.",
         [(H, "Which one is mine?"), (O, "I bought it to be different."), (P, "So did we all.")], "абсурд"),
        ("Сяда в първия отворен и намира хлебаря зад волана.",
         [(B, "This is my car."), (H, "Are you sure?"), (B, "No."), (H, "Me neither.")], "смях"),
        ("Обикаля редиците до залез заедно с другите изгубени собственици.",
         [(P, "It's their best seller."), (H, "How did you find yours?"), (O, "I didn't. I just took one.")], "абсурд"),
        ("Паркингът е празен, остава една кола. Познава я само по детската рисунка на таблото.",
         [(N, "The shop is closed, dear."), (H, "That's the only thing here that's mine.")], "нежност"),
    ]),
    ("Старата E-Class (W124)", [
        ("Стар гараж. Под прашното покривало има такси, а адвокатът за пръв път говори тихо.",
         [(H, "This one's a taxi."), (L, "This one was first."), (H, "He said he was in banking.")], "изненада"),
        ("Моторът пали веднага и героят почва да дава мнения. Човекът от автомивката иска само до летището.",
         [(H, "You know what's wrong with people today?"), (W, "I only said airport."), (H, "That's exactly the problem.")], "смях"),
        ("Жабката се отваря сама и отвътре пада касета. Двамата поглеждат старото радио.",
         [(H, "Who still has a cassette?"), (W, "Who still has a player?")], "любопитство"),
        ("Вечер, сам в таксито. Касетата тръгва, а снимката на вуйчото е на сенника.",
         [(U, "An old Mercedes taxi once did four million kilometers. I did one. Alone.")], "тъга"),
        ("Дъждът се стича по стъклото. Камерата стои само на лицето на героя.",
         [(U, "I bought eight more so people would look at me."), (U, "They looked at the cars.")], "болка"),
        ("Касетата щраква. Той слиза, отваря задната врата и сяда отзад, без да плаща. Слага ръка на празната предна седалка.",
         [(U, "Nobody ever sat in the back without paying."), (H, "Home, please, Uncle.")], "най-големият емоционален момент"),
    ]),
    ("E-Class 212 (комби)", [
        ("Сиво комби на улицата. Никой не се обръща, дори героят.",
         [(H, "Did the car come?"), (L, "It did. You're leaning on it.")], "смях"),
        ("Пуска един бус да мине пред него. Шофьорът маха: човекът от автомивката.",
         [(W, "Hey! It's you!"), (H, "You recognized me?"), (W, "First time I can see you.")], "топлина"),
        ("Комбито е паркирано на едно място, а двамата вървят до училище за ръка.",
         [(K, "Where's the big car?"), (H, "I parked it. In one spot."), (K, "One?")], "нежност"),
        ("Съседката и детето се качват с колелото, покупките и кашоните. Всичко се събира.",
         [(N, "Does all this fit?"), (H, "There's room for everybody."), (K, "How much is it?"), (H, "Nothing.")], "топлина: отговор на вуйчото"),
        ("Залез. Тримата седят на ръба на багажника с топли кроасани. Три секунди никой не говори, чува се само улицата.",
         [(H, "Nobody's looking at us."), (W, "Good, isn't it?"), (B, "Croissant?")], "спокойствие"),
        ("Адвокатът вади документите. Героят слага ръка на комбито, без да се замисли.",
         [(L, "So, which one?"), (H, "This one. I'm sure."), (L, "Your uncle never got this far.")], "гордост"),
    ]),
    ("Край", [
        ("Сутрин, той мие щастлив комбито. Усмивката му издържа точно три секунди.",
         [(N, "Nice. Couldn't afford the SUV?"), (H, "I could. I just...")], "неудобство"),
        ("Ключовете сменят ръцете си: той взима G-Class, адвокатът сяда в комбито.",
         [(L, "Some of their richest customers drive this one."), (H, "Then why doesn't anyone know?"), (L, "Exactly.")], "ирония"),
        ("Хотелът от първия кадър. Пиколото се покланя, героят влиза сияещ, а зад него незабелязано минава комбито.",
         [(V, "Welcome back, sir!"), (H, "See? He remembers me."), (V, "Never seen him before.")], "сарказъм"),
    ]),
]


CAST = [
    ("HERO", "героят (HERO_V1)", "няма", "Achird"),
    ("LAWYER", "адвокатът с ключовете", "вратовръзка", "Charon"),
    ("NEIGHBOR", "съседката, която коментира всяка кола", "една ролка за коса", "Callirrhoe"),
    ("VALET", "пиколото пред хотела", "кръгла шапка", "Puck"),
    ("KID", "внучето на съседката, на 6 години", "шапка с перка", "Zephyr"),
    ("UNCLE", "вуйчото, само на касета и снимка", "мустаци", "Enceladus"),
    ("BAKER", "хлебарят, нов в плана", "престилка", "Algieba"),
    ("WASHER", "човекът от автомивката, нов в плана", "кърпа на рамото", "Umbriel"),
    ("OWNER A", "първи изгубен собственик на GLC, нов, само клипове 37 и 39", "шал", "Fenrir"),
    ("OWNER B", "втори изгубен собственик на GLC, нов, само клипове 37 и 39", "лента за глава", "Kore"),
]


def words(lines):
    return sum(len(re.findall(r"[A-Za-z0-9'\-]+", t)) for _, t in lines)


def main():
    out, n, problems = [], 0, []
    out.append("# What If You Had Every Mercedes · план на 55-те клипа\n")
    out.append("Пише се от `story.py`. Всеки клип е 10 секунди, с нов начален кадър под нов ъгъл. "
               "Без разказвач, музика и надписи в клиповете.\n")
    out.append("\n## Героите\n")
    out.append("Всички са бели, всеки гост с един бял белег. Гласовете са предложение, докато Ralitsa не ги чуе.\n")
    out.append("| Име | Кой е | Бял белег | Глас във Flow |\n| --- | --- | --- | --- |")
    out += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in CAST]
    out.append("\nДни: по 5 клипа, значи ден 1 е 1–5, ден 2 е 6–10 и така до ден 11 (51–55).")
    for col, name in ((2, "белег"), (3, "глас")):
        vals = [c[col] for c in CAST]
        if len(set(vals)) != len(vals):
            problems.append(f"повторен {name}")
    known = {c[0] for c in CAST}
    for part, clips in PARTS:
        out.append(f"\n## {part}\n")
        out.append("| № | Кога | Какво става | Реплики | Чувство |\n| --- | --- | --- | --- | --- |")
        for what, lines, feel in clips:
            sec = n * 10
            n += 1
            w = words(lines)
            if not 8 <= w <= 18:
                problems.append(f"клип {n}: {w} думи")
            who = {s for s, _ in lines} | {H}
            if who - known:
                problems.append(f"клип {n}: непознат герой {who - known}")
            if len(who - {U}) > 3:
                problems.append(f"клип {n}: {len(who)} герои")
            said = "<br>".join(f"{s}: “{t}”" for s, t in lines)
            out.append(f"| {n} | {sec // 60}:{sec % 60:02d} | {what} | {said} | {feel} |")
    if n != 55:
        problems.append(f"{n} клипа вместо 55")
    (HERE / "Every-Mercedes-Outline.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("клипове:", n, "дължина:", f"{n * 10 // 60}:{n * 10 % 60:02d}")
    print("проблеми:", problems or "няма")


if __name__ == "__main__":
    main()
