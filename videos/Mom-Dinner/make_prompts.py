"""Промптовете за Flow от клип 40 нататък: одобреният сценарий на Ralitsa + новите общи правила.

Сценарият (Mom-Dinner-56-Clip-Prompts.docx) не се променя. Тук към всеки клип се добавят само правилата от
how-we-work/ (лице, ръце, очи, гръб) и как изглежда стаята в готовите клипове 34-38.

Пускане (Mac, заради textutil):  python3 videos/Mom-Dinner/make_prompts.py 40 43
Пише Mom-Dinner-Production-40-43.md и prompts/clipN.txt, prompts/frameN.txt (точно това се слага във Flow).
"""
import re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
DOC = HERE / "Mom-Dinner-56-Clip-Prompts.docx"

FACE_RULE = ("FACE AND BODY RULE, the most important rule of this clip: every person is a smooth white toy-like figure, exactly as on the saved "
             "character pictures, never a real human. Between the eyes and the mouth the surface is smooth and empty like an egg (only HAROLD_G3 has "
             "his white mustache there); the sides of the head are one smooth empty curve. One single material, pure white #FFFFFF, from head to feet: "
             "no skin color, no wrinkles, no separate fingers, no sweater, no trousers, no shoes; only the one approved marker is worn. A closer view "
             "shows exactly the same simple face, only bigger, with no new detail.")
HANDS = ("HANDS LOCK (every white character, every shot): bare hands. The arm runs into the hand as ONE smooth continuous white shape with no line, "
         "ring, seam, fold, step or rim at the wrist and no change of thickness there. No cuffs, no sleeves, no bracelets; 'mitten hand' describes only "
         "the simple rounded outline.")
EYES = ("EYES LOCK (every white character, every shot, every emotion): each eye is always one small solid flat dark oval #222222 lying directly on the "
        "smooth white head, the same size from the first to the last frame; the forehead above the eyes stays completely smooth and empty. Every "
        "feeling is shown only with the tilt of the head, the shape of the mouth and the hands.")
NAMES = ("NAMES LOCK: names such as HERO_V1, MOM_G1 or BRAD_G4 are only labels in this text; they are never written, printed or shown anywhere in the "
         "picture.")
BACK = ("BACK VIEW RULE: seen from behind, every person has a completely smooth plain white back of the head and one smooth simplified back flowing "
        "straight into the two short legs: no tail, no bump, no extra limb, no seam, no face on the back of the head; only the one approved marker may "
        "be visible from behind (Biscuit, a real dog, keeps his natural tail).")
SPEAKER = ("SPEAKER RULE: every line is spoken only by the character named in it, and everybody else keeps a closed, still mouth during that line. Each "
           "line ends at least half a second before the next cut. Nobody speaks before the first line, between the lines or after the last line; no "
           "other words are added.")
# как изглежда стаята в готовите клипове 34-38; новите кадри се гледат до тях
ROOM = ("ROOM LOOK, exactly as in the attached picture of the room: plain sage-green walls, one very dark, almost black navy panelled front door with a white frame, one tall window with mustard "
        "curtains and a dark night city, one round brass pendant lamp low above the one oak table, dark-teal upholstered chairs with wooden "
        "legs; the kitchen counter is cream with a plain warm oak wood top. No second lamp, no new furniture, no new door or window.")
# картата на стаята: без нея вратата отива вляво, а прозорците стават два
MAP = (" ROOM MAP, the same in every shot: the front door and the kitchen counter are opposite each other, the window and the dark wooden bookshelf "
       "are opposite each other. Seen from the kitchen: window on the left, front door straight ahead behind Mom's chair, bookshelf on the right. Seen "
       "from the front door: bookshelf on the left, kitchen straight ahead behind the hero, window on the right.")
# какво точно се вижда зад героите в началния кадър (само за картинката)
BEHIND = {
    40: "the camera stands at the window and looks toward the bookshelf wall: the dark wooden bookshelf on the plain sage wall directly behind Harold; the "
        "front door only at the left edge of the picture; the end of the cream kitchen counter with a wooden top only at the right edge; the window is "
        "behind the camera and is not visible; the camera is at eye level right behind the neighbor's shoulder; no counter in the foreground; "
        "Brad sits at the near left corner of the table, shoulder to shoulder with the neighbor, as close to the camera as she is",
    41: "the camera stands on the bookshelf side and looks across the table: the night window with mustard curtains at the left behind the neighbor, only the "
        "plain sage wall behind Brad; the neighbor, Brad and Mom sit side by side behind the table, all nearly the same size, Brad's shoulder touches the "
        "neighbor's shoulder; nobody in the foreground, no door, no counter, no bookshelf and no kitchen in the picture",
    42: "the camera stands in the open front door and looks toward the kitchen: far behind the hero the cream kitchen counter with a wooden top, cream wall "
        "cupboards and a small night window; the bookshelf on the left wall behind Harold; the window with mustard curtains on the right wall behind the "
        "neighbor; the open dark navy door at the left side of the picture; Brad crouches on the floor at the door in the foreground and holds out the roses to "
        "Biscuit, who stands in front of him on his own four legs; Brad's folding stool stands empty at the near corner of the table between Mom and the "
        "neighbor; Biscuit's round red plaid bed lies on the floor under the window; no counter in the foreground",
    43: "the camera stands at the end of the kitchen counter and looks over it into the room: behind the table, far and soft, the front door in the middle and "
        "the window with mustard curtains on the left; the hero sits on the near chair with his back to the kitchen, the neighbor on the chair at the "
        "window; the two other chairs are empty; exactly four people in the picture, nobody with a bandana and no dog; all plates are the same plain "
        "cream dinner plates",
}
TABLE = (" ON THE TABLE: the blue casserole dish half empty, plates nearly finished, water glasses, cutlery, folded white napkins; the same "
         "in every shot.")
# Ralitsa, 28.12.2026: Брад е НА масата, на ъгъла, точно до Зоуи; в първия кадър 40 беше останал до стената
BRAD = (" BRAD_G4 sits on the folding wooden stool AT the table, squeezed in at the corner right beside the neighbor, shoulder to shoulder with her, between "
        "her and Mom's chair, the table corner directly in front of his chest; he never sits apart by the wall or the window. Biscuit is on his lap, and he "
        "holds the red roses, wrapped in brown paper, in one hand close to his own chest; there is only ONE bouquet and only ONE dog.")
SOLID = ("SOLID BODIES: nobody passes through anybody or through furniture. {who} walks with a clear strip of floor between her and Harold's chair, "
         "with her whole body, both legs and the whole shawl always on the same side of the chair.")

# 28.12.2026: кадър 42 започва на вратата (Ralitsa: картинката трябва да показва това, което става в клипа); действието и репликата са същите
START = {
    42: [("ON SCREEN: BRAD_G4 at center, having just stood up from his stool, walking toward the camera with Biscuit in his arms and the roses in one hand; at the table beyond:",
          "ON SCREEN: BRAD_G4 has already walked to the door and crouches at screen-left in the foreground, holding out the roses to BISCUIT, who stands on the floor in front of him; at the table beyond:"),
         ("BRAD_G4 reaches the door, sets Biscuit on the floor and holds out the roses; Biscuit takes the bouquet in his mouth.",
          "BRAD_G4, crouching by the door, holds out the roses; Biscuit gently takes the bouquet in his mouth and Brad slowly lets go."),
         ("Moving: BRAD_G4: beside his stool → walks to the front door → crouches and sets the dog down; BISCUIT: in Brad's arms → set on the floor by the door → takes the roses in his mouth.",
          "Moving: only BRAD_G4's arm and BISCUIT's head; BRAD_G4 stays crouching by the door; BISCUIT stands on the floor in front of him → takes the roses in his mouth."),
         ("walks toward the camera holding a ginger terrier in his arms and red roses in one hand;",
          "crouches on the floor at the open door in the foreground and holds out red roses to a ginger terrier standing in front of him;"),
         ("ON SCREEN: Brad and the dog at center coming toward camera;", "ON SCREEN: Brad crouching at screen-left in the foreground, the dog at center in front of him;")],
}

EXTRA = {
    40: ROOM + MAP + TABLE + BRAD + " " + SOLID.format(who="MOM_G1") + " HAROLD'S SEAT: from the first to the last frame HAROLD_G3 sits on the same chair at far center, "
        "right in front of the dark bookshelf, facing the camera; he never stands up, never slides and never changes chairs. Mom passes only behind the back of his chair, "
        "between him and the bookshelf, and sits down on the EMPTY dark-teal chair at screen-left in front of the navy door. THE TWO CLOSE SHOTS: behind ZOE_G2 the night window "
        "with the mustard curtains, Brad's shoulder at the screen-right edge; behind HERO_V1 the cream kitchen cupboards, the counter with the wooden top and the small night "
        "window at screen-left, softly blurred.",
    41: ROOM + MAP + TABLE + BRAD + " As in the starting frame, the neighbor sits right beside Brad at screen-left and Mom sits at screen-right; nobody changes seats.",
    42: ROOM + MAP + TABLE + " There is only ONE bouquet and only ONE dog: first the roses are in Brad's hand, then in Biscuit's mouth, never in both places. "
        "Brad's empty folding stool stands at the table corner between Mom's chair and the neighbor's chair, exactly as in the starting frame, and does not move. "
        "Biscuit's bed is one round red plaid dog bed on the floor under the window. "
        "The hallway behind the open navy door has cream walls and warm light.",
    43: ROOM + MAP + " Brad has left for good: nobody in this clip wears a bandana. Biscuit stayed; he sleeps in his bed under the window, low behind the table and out of the picture. The person at the table with his back to the "
        "camera is HERO_V1; as in the starting frame his head is turned to the left toward the neighbor, so that his plain face is seen from the side. "
        "The table behind them is already half cleared.",
}


def script():
    return subprocess.run(["textutil", "-convert", "txt", "-stdout", str(DOC)], check=True, capture_output=True).stdout.decode("utf-8")


def cut(t, start, end):
    i = t.index(start) + len(start)
    j = t.find(end, i) if end else -1
    return t[i:j if j >= 0 else len(t)].strip()


# Така Ralitsa прави клиповете 34-38 във Flow: режим Frames, само началният кадър, истинските имена вместо кодовете, без реда за кредитите
SHORT = {"HERO_V1": "HERO", "MOM_G1": "Mom", "MOM_V1": "Mom", "ZOE_G2": "Zoe", "ZOE_V1": "Zoe", "HAROLD_G3": "Harold", "HAROLD_V1": "Harold",
         "BRAD_G4": "Brad", "BRAD_V1": "Brad", "BISCUIT": "Biscuit", "IMG_1611": "HERO"}


def for_flow(video):
    t = video.rsplit("\nUse Omni 1.2 Flash", 1)[0]
    for code, name in SHORT.items():
        t = t.replace(code, name)
    # каквото го няма в готовите клипове 34-38 (диван, часовник, теракотени плочки, второ столче), не се споменава, за да не го нарисува Flow
    for old, new in [("terracotta tile backsplash #B5603A", "plain cream tile backsplash #EDE3D1"), ("backsplash #B5603A", "backsplash #EDE3D1"),
                     ("a sink and upper cabinets; a round wall clock with a cream face #F5F5F0 and black hands #1A1A1A hangs above the counter)", "a sink and upper cabinets)"),
                     (" with a small olive sofa #6B7B4F beside it", ""), (", sofa #6B7B4F", ""),
                     ("; a folding wooden stool #C8A27A leans against the wall beside the door", "")]:
        assert old in t, old
        t = t.replace(old, new)
    t = t.replace("exactly as in the attached picture of the room", "exactly as in the starting frame")
    t = t.replace("exactly as on the saved character pictures", "exactly as in the starting frame")
    assert not re.search(r"[A-Z]+_[GV]\d", t)
    return t


def spoken(video):
    """[(време, герой, реплика)] точно както са в сценария."""
    return re.findall(r'At (\d+\.\d–\d+\.\d)s (\w+) \([^)]*\), [^"]*: "([^"]+)" — the mouth slit', video)


def build(t, n):
    video = cut(t, f"CLIP {n} — VIDEO PROMPT", f"CLIP {n} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)")
    frame = cut(t, f"CLIP {n} — STARTING FRAME PROMPT (EXTERNAL IMAGE TOOL)", f"CLIP {n + 1} — VIDEO PROMPT" if n < 56 else None)
    for old, new in START.get(n, []):
        assert (video + frame).count(old) == 1, (n, old)
        video, frame = video.replace(old, new), frame.replace(old, new)
    head, rest = video.split("\nFORMAT:", 1)
    lines = spoken(video)
    said = "EXACT SPOKEN DIALOGUE (nothing else is said): " + (" ".join(f'{w}s {who}: "{x}"' for w, who, x in lines) or "none.")
    body, tail = rest.split("\nFINAL FRAME:", 1)
    video = "\n".join([head, FACE_RULE, HANDS, EYES, NAMES, "FORMAT:" + body, EXTRA[n], BACK, SPEAKER, said, "FINAL FRAME:" + tail])
    ref = "make the main character absolutely identical"
    a, b = frame.split(ref, 1)
    look = EXTRA[n].split(" SOLID BODIES")[0].replace("BRAD_G4", "Brad").replace("; the same in every shot", "")
    look = look.replace("first the roses are in Brad's hand, then in Biscuit's mouth, never in both places", "the roses are in Brad's hand")
    look = re.sub(r" Brad has left for good:.*?from the side\.", "", look)
    look = look.replace(MAP, " BEHIND THEM: " + BEHIND[n] + ".")
    frame = (a + look + " Every white hand is bare: the arm flows into the simple rounded hand as one smooth white shape, no line or "
             "rim at the wrist. Smooth empty faces: only two dot eyes and one mouth line. " + ref + b)
    return video, frame, lines


if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    t = script()
    (HERE / "prompts").mkdir(exist_ok=True)
    md = [f"# Mom: промптове за Flow, клипове {lo}–{hi}\n",
          "Пише се от `make_prompts.py`: одобреният сценарий и новите общи правила. На ръка не се променя.\n"]
    for n in range(lo, hi + 1):
        v, f, lines = build(t, n)
        assert v.count("STORY SO FAR") == 1 and "Use Omni 1.2 Flash" in v and "ALWAYS ASK FOR PERMISSION" in v and f"Clip {n} of 56" in v
        assert "CLIP " + str(n + 1) + " — VIDEO" not in v + f and f.rstrip().endswith("(you can change position of the body and emotions only)")
        (HERE / "prompts" / f"clip{n}.txt").write_text(v, encoding="utf-8")
        (HERE / "prompts" / f"frame{n}.txt").write_text(f, encoding="utf-8")
        (HERE / "prompts" / f"clip{n}-flow.txt").write_text(for_flow(v), encoding="utf-8")
        md += [f"### CLIP {n} OF 56 — VIDEO PROMPT\n", f"```\n{v}\n```\n", f"### CLIP {n} — STARTING FRAME PROMPT\n", f"```\n{f}\n```\n"]
        print(n, len(v), len(f), [(w, who, x) for w, who, x in lines])
    (HERE / f"Mom-Dinner-Production-{lo}-{hi}.md").write_text("\n".join(md), encoding="utf-8")
