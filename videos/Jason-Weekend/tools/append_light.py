"""Adds new HUD clips to the finished video WITHOUT re-encoding the finished part (it was made by assemble_light.py, crf 23).

Run:  python3 -I append_light.py FINISHED.mp4 OUT.mp4 HUD23.mp4 HUD24.mp4 ...
Same levelling as assemble_light.py. Stops if the H.264 headers differ, because then the parts cannot be glued as they are.
"""
import os
import re
import subprocess
import sys
import tempfile

import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()


def lufs(p):
    o = subprocess.run([FF, "-hide_banner", "-nostdin", "-i", p, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o.stderr)[-1])


def frames(p):
    o = subprocess.run([FF, "-hide_banner", "-nostdin", "-i", p, "-map", "0:v", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True)
    return int(re.findall(r"frame=\s*(\d+)", o.stderr)[-1])


def header(p):
    b = open(p, "rb").read()
    i = b.index(b"avcC")
    return b[i:i - 4 + int.from_bytes(b[i - 4:i], "big")]


finished, out, clips = sys.argv[1], sys.argv[2], sys.argv[3:]
inp, flt = [], ""
for k, c in enumerate(clips):
    g = max(-1.0, min(3.5, -14.2 - lufs(c)))
    print(c, f"{g:+.2f} dB", frames(c), "frames")
    inp += ["-i", c]
    flt += (f"[{k}:v]setpts=PTS-STARTPTS[v{k}];[{k}:a]volume={g:.2f}dB,alimiter=limit=0.89:attack=2:release=60:level=disabled,"
            f"apad,atrim=0:{frames(c) / 25:.2f},asetpts=PTS-STARTPTS[a{k}];")
flt += "".join(f"[v{k}][a{k}]" for k in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=1[v][a]"
with tempfile.TemporaryDirectory() as d:
    new, lst = os.path.join(d, "new.mp4"), os.path.join(d, "l.txt")
    subprocess.run([FF, "-v", "error", "-nostdin", "-y", *inp, "-filter_complex", flt, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "23", "-pix_fmt", "yuv420p", "-r", "25", "-video_track_timescale", "12800", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-ac", "2", new], check=True)
    if header(new) != header(finished):
        sys.exit("the stream headers differ: gluing without re-encoding is not safe")
    with open(lst, "w") as f:
        f.write(f"file '{os.path.abspath(finished)}'\nfile '{new}'\n")
    subprocess.run([FF, "-v", "error", "-nostdin", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out], check=True)
print("ok ->", out)
