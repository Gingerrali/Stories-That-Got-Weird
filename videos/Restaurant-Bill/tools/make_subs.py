"""Reels-style subtitles (ASS): big bold uppercase words in short chunks, the word being spoken pops and is
coloured by speaker. Times come from Whisper word timestamps, mapped from the raw audio timeline to the final
video timeline (each clip's audio is 10.027 s, its video exactly 10.000 s).
usage: make_subs.py OUT_ASS [--vertical]"""
import json
import re
import sys

out = sys.argv[1]
vertical = "--vertical" in sys.argv
CLIP_A = 50.133 / 5  # raw audio length of one clip
CLIP_V = 10.0        # video length of one clip


def to_final(t):
    k = min(int(t // CLIP_A), 4)
    return k * CLIP_V + (t - k * CLIP_A)


COLORS = {"hero": "&H004DD3FF&", "mila": "&H00A34FFF&", "waiter": "&H00FFD14F&"}  # yellow, pink, cyan (ASS = BGR)
W, H = (1080, 1920) if vertical else (1920, 1080)
size = 96 if vertical else 100
margin_v = 560 if vertical else 110

head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Reel,Arial Black,{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,1,7,4,2,60,60,{margin_v},1
Style: Title,Arial Black,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,1,6,3,8,60,60,330,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(t):
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def chunks(words):
    """2-3 words per chunk; a chunk also ends after a word with . ? ! or ,"""
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or re.search(r"[.?!,]$", w["w"]):
            out.append(cur)
            cur = []
    if cur:
        if len(cur) == 1 and out and len(out[-1]) < 3:
            out[-1] += cur
        else:
            out.append(cur)
    return out


segs = json.load(open("segments.json"))
events = []
def merge_tokens(ws):
    """Whisper splits '$48.50' into '$48' + '.50?': glue such pieces back onto the previous word."""
    out = []
    for w in ws:
        if out and re.match(r"^[.,'%]\w", w["w"]):
            out[-1] = dict(out[-1], w=out[-1]["w"] + w["w"], e=w["e"])
        else:
            out.append(dict(w))
    return out


for si, s in enumerate(segs):
    words = [dict(w, s=to_final(w["s"]), e=to_final(w["e"])) for w in merge_tokens(s["words"])]
    nxt_line = to_final(segs[si + 1]["start"]) if si + 1 < len(segs) else words[-1]["e"] + 1.0
    col = COLORS[s["who"]]
    cs = chunks(words)
    for ci, c in enumerate(cs):
        chunk_end = cs[ci + 1][0]["s"] if ci + 1 < len(cs) else min(c[-1]["e"] + 0.35, nxt_line - 0.02)
        for wi, w in enumerate(c):
            start = w["s"]
            end = c[wi + 1]["s"] if wi + 1 < len(c) else chunk_end
            if end - start < 0.05:
                continue
            parts = []
            for wj, x in enumerate(c):
                txt = x["w"].upper()
                if wj == wi:
                    parts.append(r"{\c" + col + r"\fscx112\fscy112}" + txt + r"{\c&H00FFFFFF&\fscx100\fscy100}")
                else:
                    parts.append(txt)
            pop = r"{\fscx78\fscy78\t(0,90,\fscx100\fscy100)}" if wi == 0 else ""
            events.append(f"Dialogue: 0,{ts(start)},{ts(end)},Reel,,0,0,0,,{pop}{' '.join(parts)}")
if vertical:  # the title stays on top of the Short the whole time
    events.insert(0, r"Dialogue: 1,0:00:00.00,0:00:50.00,Title,,0,0,0,,THEY ROBBED A RESTAURANT.\N{\c&H004DD3FF&}THE WAITER BROUGHT THE BILL.")
open(out, "w", encoding="utf-8").write(head + "\n".join(events) + "\n")
print(out, len(events), "events")
