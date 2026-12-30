"""Joins the whole video so that every picture is encoded only ONCE after its HUD: for when the glued file would pass 95 MB.

Run:  python3 -I assemble_clean.py FINISHED.mp4 OUT.mp4 CRF OLD1.mp4 OLD2.mp4 ... -- HUD31.mp4 HUD32.mp4 ...
OLD*  the best pictures of the finished part (for Jason: clips 1-17 from commit aa723d2, 18+ drawn again by hud_render.py).
Their frames must add up to the frames of FINISHED.mp4: the sound of the finished part is taken from it.
The new clips are levelled like in assemble_light.py (-14 LUFS, at most +3.5 dB). Needs only imageio_ffmpeg.
"""
import re, subprocess, sys
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()


def lufs(p):
    o = subprocess.run([FF, "-hide_banner", "-nostdin", "-i", p, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o.stderr)[-1])


def frames(p):
    o = subprocess.run([FF, "-hide_banner", "-nostdin", "-i", p, "-map", "0:v", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True)
    return int(re.findall(r"frame=\s*(\d+)", o.stderr)[-1])


finished, out, crf = sys.argv[1:4]
cut = sys.argv.index("--")
old, new = sys.argv[4:cut], sys.argv[cut + 1:]
F = [frames(p) for p in old]
total = frames(finished)
if sum(F) != total:
    sys.exit(f"the old pictures have {sum(F)} frames, the finished video {total}")
inp, flt = ["-i", finished], f"[0:a]apad,atrim=0:{total / 25:.2f},asetpts=PTS-STARTPTS[a0];"
for k, p in enumerate(old, 1):
    inp += ["-i", p]
    flt += f"[{k}:v]setpts=PTS-STARTPTS[o{k}];"
flt += "".join(f"[o{k}]" for k in range(1, len(old) + 1)) + f"concat=n={len(old)}:v=1:a=0[v0];"
at = total
for i, p in enumerate(new, 1):
    k, n = len(old) + i, frames(p)
    g = max(-1.0, min(3.5, -14.2 - lufs(p)))
    print(p.split("/")[-1], f"first frame {at}, {n} frames, {g:+.2f} dB")
    at += n
    inp += ["-i", p]
    flt += (f"[{k}:v]setpts=PTS-STARTPTS[v{i}];[{k}:a]volume={g:.2f}dB,alimiter=limit=0.89:attack=2:release=60:level=disabled,"
            f"apad,atrim=0:{n / 25:.2f},asetpts=PTS-STARTPTS[a{i}];")
flt += "".join(f"[v{i}][a{i}]" for i in range(len(new) + 1)) + f"concat=n={len(new) + 1}:v=1:a=1[v][a]"
subprocess.run([FF, "-v", "error", "-nostdin", "-y", *inp, "-filter_complex", flt, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
                "-crf", crf, "-pix_fmt", "yuv420p", "-r", "25", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart",
                out], check=True)
print("ok ->", out, at, "frames")
