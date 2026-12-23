"""Vertical hook reel (~14 s): the funniest beats in quick cuts, ending on "$48.50?" with a freeze frame and a
call to watch the full episode. Built from a clean vertical render (no subtitles), with its own reels subtitles.
usage: build_hook.py CLEAN_VERTICAL_MP4 OUT_MP4"""
import json
import re
import subprocess
import sys

clean, out = sys.argv[1], sys.argv[2]
FONTS = "/System/Library/Fonts/Supplemental"
CA = 50.133 / 5
# (start, end) on the final timeline
CUTS = [(0.00, 3.40),    # MILA: Nobody move! This is a robbery!
        (3.70, 6.60),    # HERO: Sorry. Yes. A robbery.
        (10.70, 13.20),  # WAITER: Good evening. Table for two?
        (30.95, 32.35),  # WAITER: Your bill.
        (32.90, 34.55)]  # MILA: $48.50?
FREEZE = 2.4


def to_final(t):
    k = min(int(t // CA), 4)
    return k * 10.0 + (t - k * CA)


# 1. cut each beat to its own file, add a freeze-frame clip of the last picture, then concat
ENC = ["-c:v", "libx264", "-crf", "16", "-preset", "fast", "-r", "24", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]
parts = []
for i, (a, b) in enumerate(CUTS):
    p = f"hook_part{i}.mp4"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{a}", "-to", f"{b}", "-i", clean,
                    "-af", f"afade=t=in:d=0.03,afade=t=out:st={b - a - 0.04:.2f}:d=0.04", *ENC, p], check=True)
    parts.append(p)
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-sseof", "-0.1", "-i", parts[-1],
                "-frames:v", "1", "-update", "1", "hook_last.png"], check=True)
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-loop", "1", "-t", f"{FREEZE}", "-i", "hook_last.png",
                "-f", "lavfi", "-t", f"{FREEZE}", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", *ENC, "hook_freeze.mp4"],
               check=True)
parts.append("hook_freeze.mp4")
n = len(parts)
ins = sum((["-i", p] for p in parts), [])
fg = "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *ins, "-filter_complex", fg,
                "-map", "[v]", "-map", "[a]", *ENC, "hook_raw.mp4"], check=True)
total = sum(b - a for a, b in CUTS) + FREEZE

# 2. subtitles on the hook timeline
COLORS = {"hero": "&H004DD3FF&", "mila": "&H00A34FFF&", "waiter": "&H00FFD14F&"}


def ts(t):
    m, s = divmod(max(0.0, t), 60)
    return f"0:{int(m):02d}:{s:05.2f}"


words = []
for s in json.load(open("segments.json")):
    ws = []
    for w in s["words"]:
        if ws and re.match(r"^[.,'%]\w", w["w"]):
            ws[-1] = dict(ws[-1], w=ws[-1]["w"] + w["w"], e=w["e"])
        else:
            ws.append(dict(w))
    for w in ws:
        words.append((to_final(w["s"]), to_final(w["e"]), w["w"].upper(), s["who"]))
dst, ev = 0.0, []
for a, b in CUTS:
    inside = [w for w in words if w[0] >= a - 0.05 and w[0] < b - 0.1]
    # keep the words of one cut together on screen, the spoken word highlighted
    for i, (ws, we, txt, who) in enumerate(inside):
        start = ws - a + dst
        end = (inside[i + 1][0] - a + dst) if i + 1 < len(inside) else (b - a + dst - 0.02)
        line = " ".join(r"{\c" + COLORS[who] + r"\fscx112\fscy112}" + t + r"{\c&H00FFFFFF&\fscx100\fscy100}" if j == i else t
                        for j, (_, _, t, _) in enumerate(inside))
        pop = r"{\fscx80\fscy80\t(0,90,\fscx100\fscy100)}" if i == 0 else ""
        ev.append(f"Dialogue: 0,{ts(start)},{ts(end)},Reel,,0,0,0,,{pop}{line}")
    dst += b - a
end_start = total - FREEZE
ev.append(f"Dialogue: 1,{ts(0)},{ts(end_start)},Title,,0,0,0,,THEY TRIED TO ROB A RESTAURANT...")
ev.append(f"Dialogue: 2,{ts(end_start)},{ts(total)},End,,0,0,0,,{{\\fscx70\\fscy70\\t(0,150,\\fscx100\\fscy100)}}"
          r"{\c&H004DD3FF&}WAIT TILL YOU SEE\NTHE TIP...")
ev.append(f"Dialogue: 2,{ts(end_start + 0.5)},{ts(total)},Cta,,0,0,0,,{{\\fad(200,0)}}FULL EPISODE ON THE CHANNEL")
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Reel,Arial Black,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,1,7,4,2,60,60,560,1
Style: Title,Arial Black,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,1,6,3,8,60,60,340,1
Style: End,Arial Black,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,1,8,4,8,60,60,300,1
Style: Cta,Arial Black,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,1,0,1,6,3,2,60,60,520,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open("hook.ass", "w", encoding="utf-8").write(ass)

# 3. burn, darken the freeze a little, normalise loudness
vf = (f"subtitles=hook.ass:fontsdir={FONTS},"
      f"eq=brightness=-0.12:enable='gte(t,{end_start:.2f})',fade=t=out:st={total - 0.35:.2f}:d=0.35,format=yuv420p")
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", "hook_raw.mp4", "-vf", vf,
                "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-c:v", "libx264", "-crf", "18", "-preset", "slow",
                "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
print("hook", out, f"{total:.1f}s")
