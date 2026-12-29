"""Cuts the video prompt of a clip into the parts that are generated separately (Flow takes at most 4 ingredients; 1 credit = 1 second).
Run from videos/Jason-Weekend:  python3 tools/split_parts.py      -> prompts-used/clipN-partK.txt"""
import re
from pathlib import Path

DOC = Path("Jason-Weekend-Production-v4.md").read_text(encoding="utf-8")
# clip: [(from, to, frames in this part (time inside the clip), who is attached)]
PARTS = {29: [(0, 6, [0.0], "HERO_V1, PATROL_G3, MARCO_G1"), (6, 10, [6.0], "HERO_V1")],
         30: [(0, 7, [0.0, 2.4], "HERO_V1, PATROL_G3"), (7, 10, [7.0], "HERO_V1, PATROL_G3, MARCO_G1")],
         32: [(0, 6, [0.0, 3.0], "HERO_V1, PATROL_G3"), (6, 10, [6.0], "HERO_V1, PATROL_G3")]}
STAGE = {(29, 2): "HERO_V1 alone at screen-center, seen from the front to the waist, both arms at his sides, the blurred hotel entrance and the empty wet street behind him.",
         (30, 2): "MARCO_G1 at ON SCREEN left with both hands raised, HERO_V1 at screen-center with his hands behind his back, PATROL_G3 at ON SCREEN right beside him.",
         (32, 2): "HERO_V1 at ON SCREEN left in front of the counter, PATROL_G3 at ON SCREEN right behind it; on the counter the closed evidence bag and the folded gray blanket."}
STAGE_1 = {29: None, 30: " MARCO_G1 is not visible until the last shot.", 32: "; shot 3 medium two-shot: HERO_V1 at ON SCREEN left in front of the counter, PATROL_G3 at ON SCREEN right behind it"}
END_1 = {29: "HERO_V1 stands still between Marco's car at ON SCREEN left and PATROL_G3 at ON SCREEN right, all mouths closed.",
         30: "HERO_V1 and PATROL_G3 side by side, HERO_V1 looking up at him, both mouths closed.",
         32: "HERO_V1 against the wall with the placard, mouth closed, no smile."}
VOICE = {"HERO_V1": "HERO_V1 — ", "PATROL_G3": "PATROL_V1 — ", "MARCO_G1": "MARCO_V1 — "}


def shift(text, d):
    text = re.sub(r"(\d+\.\d)–(\d+\.\d)s", lambda m: f"{float(m[1]) - d:.1f}–{float(m[2]) - d:.1f}s", text)
    return re.sub(r"(?<![–\d.])(\d+\.\d)s", lambda m: f"{float(m[1]) - d:.1f}s", text)


for n, parts in PARTS.items():
    a = DOC.index(f"### CLIP {n} — VIDEO PROMPT")
    paras = [x for x in DOC[a:DOC.index(f"CLIP {n} — STARTING FRAME", a)].split("\n") if x.strip() and not x.startswith("#")]
    for k, (t0, t1, frames, who) in enumerate(parts, 1):
        names, out, shots = who.split(", "), [], 0
        for x in paras:
            m = re.match(r"(\d+\.\d)–(\d+\.\d)s — ", x)
            if m:
                if float(m[1]) >= t0 and float(m[2]) <= t1:
                    x = shift(x, t0)
                    out.append(re.sub(r"Hard cut to the view of the (?:second|third) frame", "The view of the attached frame", x) if len(frames) == 1 else x)
                    shots += 1
            elif x.startswith(("Clip ", "NEXT CLIP", "Use Omni")):
                continue
            elif x.startswith("SPATIAL STAGING"):
                out.append("SPATIAL STAGING AT 0.0s: " + STAGE[n, k] if k > 1 else x.replace(STAGE_1[n] or "\0", ""))
            elif x.startswith("FINAL FRAME") and k == 1:
                out.append("FINAL FRAME: " + END_1[n] + " " + x[x.index("End on a readable"):])
            elif x.startswith("SETTING") and (n, k) == (29, 2):
                out.append("SETTING & PROPS: the neon beachfront street at night, wet asphalt #23252E, blurred cream-pink hotels with cyan and magenta neon. HERO_V1 is alone in the picture. The police cars "
                           "and Marco's car stay out of frame the whole time; only the red and blue light and a soft white spotlight from above reach him. No other people, no cars.")
            elif x.startswith("EXACT SPOKEN"):
                head, rest = x.split(": ", 1)
                lines, tail = rest.split(". A speaker's", 1)
                keep = [q for q in lines.split(" | ") if t0 <= float(re.match(r"\d+\.\d", q)[0]) < t1]
                if not keep:
                    out.append("NO DIALOGUE: nobody speaks in this part; every mouth stays closed from the first to the last frame.")
                    continue
                out.append(head + ": " + " | ".join(shift(q, t0) for q in keep) + ". A speaker's" + tail)
            elif x.startswith("CHARACTER LOCK"):
                body, _ = x[len("CHARACTER LOCK: "):].split("PRESENCE:", 1)
                blocks = re.split(r"(?=(?:HERO_V1|MARCO_G1|PATROL_G3) — )", body)
                out.append("CHARACTER LOCK: " + "".join(b for b in blocks if b.split(" — ")[0] in names) + f"PRESENCE: only {who}. Nobody else is visible; no unannounced extra. "
                           "All people are the same white species; never merge, clone, recolor or add extras.")
            elif x.startswith("VOICE LOCK"):
                head, rest = x.split("): ", 1)
                blocks = re.split(r"(?=(?:HERO_V1|MARCO_V1|PATROL_V1) — |Only scripted)", rest)
                spoken = {w for w in names if any(f"(voice {w})" in y for y in out + paras if (z := re.match(r"(\d+\.\d)–", y)) and t0 <= float(z[1]) < t1)}
                if not spoken:
                    continue
                out.append(head + "): " + "".join(b for b in blocks if b.startswith("Only") or any(b.startswith(VOICE[w]) for w in spoken)))
            elif x.startswith("AUDIO"):
                fx = {(29, 1): "running steps that stop, tires screeching at 4.2s, sirens, rotor thump", (29, 2): "no siren, only a soft distant rotor and his breathing",
                      (30, 1): "two soft handcuff clicks between 0.8s and 1.6s, sirens fading, distant rotor", (30, 2): "distant rotor, two steps on wet asphalt",
                      (32, 1): "an ink pad press at 1.0s, a camera click and short flash sound at 5.0s", (32, 2): "the plastic bag, the blanket sliding over the counter"}[n, k]
                out.append(f"AUDIO: only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural in-scene sounds: {fx}. No music, narration, other sound effects, "
                           "subtitles or speech bubbles.")
            elif x.startswith("FORMAT"):
                y = x.replace("EXACTLY 10-second", f"EXACTLY {t1 - t0}-second")
                y = re.sub(r" (?:TWO|THREE) FRAMES .*?never blend (?:them|the two)\.", "", y)
                y += (f" TWO FRAMES ARE ATTACHED: the first is the picture at 0.0s, the second is the picture right after the hard cut at {frames[1] - t0:.1f}s; never blend the two."
                      if len(frames) > 1 else " ONE continuous shot, the camera never cuts.")
                out.append(y)
            else:
                out.append(x)
        n_shots = shots if len(frames) > 1 else 1
        out = [y.replace("with 3 connected timed shots", "as ONE continuous shot" if n_shots == 1 else f"with {n_shots} connected timed shots") for y in out]
        if any(y.startswith("NO DIALOGUE") for y in out):
            out = [y.replace(", natural spoken English and accurate mouth sync", ", no speech at all").replace("only the scripted spoken English in the locked voices with accurate lip-sync, plus these natural "
                   "in-scene sounds", "no voices, only these natural in-scene sounds") for y in out]
        f = Path(f"prompts-used/clip{n}-part{k}.txt")
        f.write_text("\n\n".join(out) + "\n", encoding="utf-8")
        print(f.name, f"{t1 - t0}s = {t1 - t0} credits | {len(frames)} frame(s) + {who} | shots {shots} |", re.findall(r"“([^”]+)”", next(y for y in out if y.startswith("EXACT"))) if any(y.startswith("EXACT") for y in out) else "")
