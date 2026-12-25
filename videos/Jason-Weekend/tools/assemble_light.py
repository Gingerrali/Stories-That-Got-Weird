"""Joins the finished video and the new HUD clips into ONE re-encoded file, for when the glued file would pass 95 MB.

Run:  python3 -I assemble_light.py FINISHED.mp4 OUT.mp4 CRF HUD18.mp4 HUD19.mp4 ...
Same levelling of the new clips as assemble.py (-14 LUFS, at most +3.5 dB). Needs only imageio_ffmpeg.
"""
import re
import subprocess
import sys

import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()


def lufs(p):
    o = subprocess.run([FF, "-hide_banner", "-nostdin", "-i", p, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o.stderr)[-1])


def frames(p):
    o = subprocess.run([FF, "-hide_banner", "-nostdin", "-i", p, "-map", "0:v", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True)
    return int(re.findall(r"frame=\s*(\d+)", o.stderr)[-1])


finished, out, crf, clips = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
inp, flt = ["-i", finished], "[0:v]setpts=PTS-STARTPTS[v0];[0:a]asetpts=PTS-STARTPTS[a0];"
for k, c in enumerate(clips, 1):
    g = max(-1.0, min(3.5, -14.2 - lufs(c)))
    print(c, f"{g:+.2f} dB")
    inp += ["-i", c]
    flt += (f"[{k}:v]setpts=PTS-STARTPTS[v{k}];[{k}:a]volume={g:.2f}dB,alimiter=limit=0.89:attack=2:release=60:level=disabled,"
            f"apad,atrim=0:{frames(c) / 25:.2f},asetpts=PTS-STARTPTS[a{k}];")
n = len(clips) + 1
flt += "".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
subprocess.run([FF, "-v", "error", "-nostdin", "-y", *inp, "-filter_complex", flt, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
                "-crf", crf, "-pix_fmt", "yuv420p", "-r", "25", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart",
                out], check=True)
print("ok ->", out)
