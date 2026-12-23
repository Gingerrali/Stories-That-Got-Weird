"""Joins a finished part and the new clips with HUD into one video without re-encoding the finished part.

Run:  python3 -I assemble.py FINISHED.mp4 OUT.mp4 HUD13.mp4 HUD14.mp4 ...
Every new clip is levelled to about -14 LUFS (at most +3.5 dB, peaks limited). The new part is encoded with the same x264
settings as the finished one; if the stream headers differ the script stops, because then the parts cannot be glued as they are.
"""
import os
import re
import subprocess
import sys
import tempfile

X264 = ("stitchable=0:cabac=1:ref=3:deblock=0,0:partitions=p8x8,b8x8,i8x8,i4x4:me=hex:subme=7:mixed-refs=1:trellis=1:8x8dct=1:"
        "bframes=3:b-pyramid=2:b-adapt=1:weightp=2:keyint=250:keyint-min=25:scenecut=40:rc-lookahead=40:mbtree=1:qcomp=0.60:"
        "aq-mode=1:crf=18")


def lufs(p):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o.stderr)[-1])


def header(p):
    return subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=extradata", "-show_data", "-of", "default=nw=1", p],
                          capture_output=True, text=True).stdout


finished, out, clips = sys.argv[1], sys.argv[2], sys.argv[3:]
inp, flt = [], ""
for k, c in enumerate(clips):
    g = max(-1.0, min(3.5, -14.2 - lufs(c)))
    inp += ["-i", c]
    flt += (f"[{k}:v]setpts=PTS-STARTPTS[v{k}];[{k}:a]volume={g:.2f}dB,alimiter=limit=0.89:attack=2:release=60:level=disabled,"
            f"apad,atrim=0:10,asetpts=PTS-STARTPTS[a{k}];")
flt += "".join(f"[v{k}][a{k}]" for k in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=1[v][a]"
with tempfile.TemporaryDirectory() as d:
    new, lst = os.path.join(d, "new.mp4"), os.path.join(d, "l.txt")
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", *inp, "-filter_complex", flt, "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                    "-x264-params", X264, "-crf", "18", "-pix_fmt", "yuv420p", "-r", "25", "-video_track_timescale", "12800", "-c:a", "aac",
                    "-b:a", "192k", "-ar", "48000", "-ac", "2", new], check=True)
    if header(new) != header(finished):
        sys.exit("the stream headers differ: gluing without re-encoding is not safe")
    with open(lst, "w") as f:
        f.write(f"file '{os.path.abspath(finished)}'\nfile '{new}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out],
                   check=True)
print("ok ->", out)
