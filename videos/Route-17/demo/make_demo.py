"""Free demo: a vertical Short and a thumbnail cut automatically from Route 17.

Usage: python make_demo.py <video> <segments.json> <out_dir> <work_dir>
"""
import json
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

VIDEO, SEGMENTS, OUT_DIR, WORK = (Path(a) for a in sys.argv[1:5])
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
FONT_BLACK = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

START, END = 205.0, 247.0          # "It's right outside." ... "Don't open the doors."
THUMB_TIME = 235.5                 # both scared, ghost in the window
W, H = 1080, 1920                  # vertical Short
FG_H = 608                         # 16:9 picture scaled to 1080 wide
FG_Y = (H - FG_H) // 2
COLORS = {"hero": (255, 255, 255), "girl": (255, 211, 77), "driver": (255, 138, 101)}

OUT_DIR.mkdir(parents=True, exist_ok=True)
WORK.mkdir(parents=True, exist_ok=True)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=font) <= max_w:
            cur = test
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def text_layer(lines_spec, path):
    """lines_spec: list of (text, font, fill, center_y). Transparent full-frame PNG."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for text, font, fill, cy in lines_spec:
        lines = wrap(d, text, font, W - 120)
        line_h = font.size + 14
        y = cy - (len(lines) * line_h) // 2
        for line in lines:
            tw = d.textlength(line, font=font)
            d.text(((W - tw) / 2, y), line, font=font, fill=fill,
                   stroke_width=max(4, font.size // 12), stroke_fill=(0, 0, 0))
            y += line_h
    img.save(path)


# 1. Title, call-to-action and one subtitle layer per line of dialogue
title_font = ImageFont.truetype(FONT_BLACK, 64)
sub_font = ImageFont.truetype(FONT_BOLD, 66)
cta_font = ImageFont.truetype(FONT_BOLD, 40)

title_png = WORK / "title.png"
text_layer([("HE MISSED THE LAST BUS.", title_font, (255, 255, 255), 380),
            ("ANOTHER ONE STOPPED.", title_font, (255, 211, 77), 470)], title_png)
cta_png = WORK / "cta.png"
text_layer([("Full episode on the channel", cta_font, (220, 220, 220), 1720)], cta_png)

segs = [s for s in json.load(open(SEGMENTS)) if s["start"] >= START - 0.5 and s["end"] <= END]
subs = []
for i, s in enumerate(segs):
    p = WORK / f"sub_{i:02d}.png"
    text_layer([(s["text"], sub_font, COLORS.get(s["who"], (255, 255, 255)), FG_Y + FG_H + 150)], p)
    a = max(0.0, s["start"] - START - 0.1)
    b = s["end"] - START + 0.35
    subs.append((p, a, b))

# a subtitle ends before the next one starts, so two lines never show at once
for i in range(len(subs) - 1):
    p, a, b = subs[i]
    subs[i] = (p, a, min(b, subs[i + 1][1] - 0.02))
for (p, a, b), s in zip(subs, segs):
    print(f"{a:6.2f}-{b:6.2f} {s['who']:6s} {s['text']}")

# 2. Filter graph: blurred background, sharp 16:9 picture in the middle, text on top
inputs = ["-ss", str(START), "-t", str(END - START), "-i", str(VIDEO),
          "-i", str(title_png), "-i", str(cta_png)]
for p, _, _ in subs:
    inputs += ["-i", str(p)]

fg = [
    "[0:v]split=2[a][b]",
    f"[a]scale=-2:{H},crop={W}:{H},boxblur=25:2,eq=brightness=-0.18[bg]",
    f"[b]scale={W}:-2[fg]",
    f"[bg][fg]overlay=0:{FG_Y}[v0]",
    "[v0][1:v]overlay=0:0[v1]",
    "[v1][2:v]overlay=0:0[v2]",
]
last = "v2"
for i, (_, a, b) in enumerate(subs):
    nxt = f"s{i}"
    fg.append(f"[{last}][{i + 3}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[{nxt}]")
    last = nxt
fg.append(f"[{last}]format=yuv420p[out]")

short = OUT_DIR / "Route17-Short-demo.mp4"
cmd = [FFMPEG, "-hide_banner", "-loglevel", "error", "-y", *inputs,
       "-filter_complex", ";".join(fg), "-map", "[out]", "-map", "0:a",
       "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", "30",
       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(short)]
subprocess.run(cmd, check=True)
print("short:", short)

# 3. Thumbnail 1280x720: the frame with the ghost, big text, red circle on the ghost
frame = WORK / "thumb_frame.png"
subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-ss", str(THUMB_TIME),
                "-i", str(VIDEO), "-frames:v", "1", "-vf", "scale=1280:720", str(frame)], check=True)
img = Image.open(frame).convert("RGBA")
shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
sd = ImageDraw.Draw(shade)
for y in range(400, 720):                      # dark gradient at the bottom for the text
    sd.line([(0, y), (1280, y)], fill=(0, 0, 0, int(210 * (y - 400) / 320)))
img = Image.alpha_composite(img, shade)
d = ImageDraw.Draw(img)
d.ellipse([860, 115, 1120, 525], outline=(235, 30, 30), width=12)
big = ImageFont.truetype(FONT_BLACK, 104)
for text, fill, y in [("3 REFLECTIONS", (255, 255, 255), 470), ("2 PASSENGERS", (255, 211, 77), 590)]:
    d.text((40, y), text, font=big, fill=fill, stroke_width=9, stroke_fill=(0, 0, 0))
thumb = OUT_DIR / "Route17-thumbnail-demo.jpg"
img.convert("RGB").save(thumb, quality=92)
print("thumbnail:", thumb)
