"""Free repairs on clip 18 (25.12.2026). Originals in clips/ stay untouched.

Run:  python3 -I day3_fixes.py clips/clip18.mp4 OUT.mp4
  * 3.8 s: the cup turned into a phone; the close-up now starts with the phone already in her hand;
  * 8.1 s: for a moment there were two cups; the bar is held still and the shot then cuts in 1.25x;
  * the hero's "Don't." was cut off by the end of the clip; it now comes 0.5 s earlier.
"""
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS, SR, N = 640, 360, 24, 48000, 240
src, out = sys.argv[1], sys.argv[2]

raw = subprocess.run([FF, "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
a = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", src, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                                 capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)


def source_frame(i):
    if 91 <= i < 121:
        return round(102 + (i - 91) * 19 / 30)
    if 208 <= i < 219:
        return round(208 + (i - 208) * 23 / 11)
    if i >= 219:
        return min(i + 12, len(v) - 1)
    return i


frames = []
for i in range(N):
    f = v[source_frame(i)].copy()
    if 194 <= i <= 200:
        f[185:, 300:] = v[193][185:, 300:]
    if i >= 201:
        f = np.asarray(Image.fromarray(f).crop((72, 18, 584, 306)).resize((W, H), Image.LANCZOS))
    frames.append(f.tobytes())

cut, skip, fade = int(8.9 * SR), int(0.5 * SR), int(0.02 * SR)
ramp = np.linspace(0, 1, fade)[:, None]
head, tail = a[:cut].copy(), a[cut + skip - fade:].copy()
head[-fade:] = head[-fade:] * (1 - ramp) + tail[:fade] * ramp
line = tail[fade:].copy()
f2 = int(0.04 * SR)
line[-f2:] *= np.linspace(1, 0, f2)[:, None]
room = a[int(8.75 * SR):int(9.55 * SR)]
s = np.concatenate([head, line, room])[:N * SR // FPS].astype(np.float32)

audio = out + ".wav"
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", audio], input=s.tobytes(), check=True)
subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", audio,
                "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", out], input=b"".join(frames), check=True)
print("ok ->", out)
