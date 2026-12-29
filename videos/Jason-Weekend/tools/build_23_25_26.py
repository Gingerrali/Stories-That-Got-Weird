"""Builds clips 23, 25 and 26 (10 s each) from the Flow parts in clips/sources. 0 credits.
Run from videos/Jason-Weekend:  ~/.stories-tools/venv/bin/python tools/build_23_25_26.py STILLS_DIR [SHOUT.wav [OUT26.mp4]]
STILLS_DIR holds aerial.mp4 and marco.mp4 made by clip26_stills.py; SHOUT.wav is another sound for the hero's line (default: the sound of clip26-hero-voice.mp4).
With OUT26.mp4 only clip 26 is built."""
import subprocess
import sys

import imageio_ffmpeg

FF, ST, SRC = imageio_ffmpeg.get_ffmpeg_exe(), sys.argv[1], "clips/sources/"
SHOUT = sys.argv[2] if len(sys.argv) > 2 else SRC + "clip26-hero-voice.mp4"
OUT26 = sys.argv[3] if len(sys.argv) > 3 else "clips/clip26.mp4"
ENC = ["-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "24", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]


def run(inp, flt, out):
    a = [FF, "-v", "error", "-nostdin", "-y"]
    for i in inp:
        a += ["-i", i]
    subprocess.run(a + ["-filter_complex", flt, "-map", "[v]", "-map", "[a]", "-t", "10", *ENC, out], check=True)


def join(parts, out):
    f = ""
    for k, (p, d) in enumerate(parts):
        f += (f"[{k}:v]trim=0:{d},setpts=PTS-STARTPTS,setsar=1[v{k}];"
              f"[{k}:a]atrim=0:{d},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={d - .04}:d=0.04[a{k}];")
    n = len(parts)
    run([SRC + p for p, _ in parts], f + "".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[v][a]", out)


if len(sys.argv) < 4:
    join([("clip23-part1.mp4", 3), ("clip23-part2.mp4", 7)], "clips/clip23.mp4")
    join([("clip25-part1.mp4", 3), ("clip25-part2.mp4", 3), ("clip25-part3.mp4", 4)], "clips/clip25.mp4")
# 26: aerial 0-3.1, helicopter 3.1-6.1, hero 6.1-8.8, Marco 8.8-10; the loudspeaker line runs over the first cut
S = "scale=960:540:flags=area,scale=1280:720:flags=lanczos,setsar=1"   # the stills are sharper than the Flow clips
U = "scale=1280:720:flags=lanczos,setsar=1"
run([f"{ST}/aerial.mp4", SRC + "clip26-part2.mp4", SRC + "clip26-hero-voice.mp4", f"{ST}/marco.mp4", SRC + "clip26-loudspeaker-voice.mp4", SHOUT],
    f"[0:v]trim=0:3.1,setpts=PTS-STARTPTS,{S}[v0];[1:v]trim=0:3,setpts=PTS-STARTPTS,{U}[v1];"
    f"[2:v]trim=0.2:2.9,setpts=PTS-STARTPTS,{U}[v2];[3:v]trim=0:1.2,setpts=PTS-STARTPTS,{S}[v3];[v0][v1][v2][v3]concat=n=4:v=1[v];"
    "[1:a]asplit=3[r0][r1][r2];"
    "[r0]atrim=0:2.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.5,afade=t=out:st=2.2:d=0.3[a0];"
    "[4:a]atrim=0:4.0,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=3.7:d=0.3,adelay=2200:all=1[a1];"
    "[5:a]aformat=channel_layouts=stereo,atrim=0.2:3.0,asetpts=PTS-STARTPTS,afade=t=in:d=0.1,afade=t=out:st=2.6:d=0.2,adelay=6100:all=1[a2];"
    "[r1]atrim=1.2:2.6,asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=1.25:d=0.15,adelay=8650:all=1[a3];"
    "[r2]atrim=0:0.1,volume=0,apad,atrim=0:10[a4];"
    "[a4][a0][a1][a2][a3]amix=inputs=5:duration=first:normalize=0,alimiter=limit=0.9:level=disabled[a]", OUT26)
