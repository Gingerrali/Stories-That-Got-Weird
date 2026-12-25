"""New ending for clip 18 (25.12.2026): "Don't." belongs to the detective and the clip must not stop on the word.

Run:  python3 -I clip18_ending.py FIXED18.mp4 clips/clip18.mp4 OUT.mp4 [PITCH]
FIXED18.mp4 is the result of day3_fixes.py. From 8.75 s the shot is a close-up of the hero with a closed mouth; "Don't." comes at 9.25 s from
outside the picture, a little higher so it fits her voice; then 1.3 s of silence. The clip becomes 11 s long.
"""
import subprocess
import sys

import cv2
import imageio_ffmpeg
import numpy as np

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, SR = 640, 360, 48000
fixed, src, out = sys.argv[1:4]
pitch = float(sys.argv[4]) if len(sys.argv) > 4 else 1.22


def video(p):
    r = subprocess.run([FF, "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)


def sound(p, *flt):
    return np.frombuffer(subprocess.run([FF, "-v", "error", "-i", p, *flt, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True,
                                        check=True).stdout, np.float32).reshape(-1, 2)


a, b = video(fixed), video(src)
frames = [f for f in a[:210]]
for j in range(54):
    t = .5 * j % 24
    t = 210 + (t if t <= 12 else 24 - t)
    k = t - int(t)
    f = cv2.addWeighted(b[int(t)], 1 - k, b[min(int(t) + 1, 230)], k, 0)
    w = 356 - 14 * j / 53  # slow push-in
    h = w * 9 / 16
    m = np.float32([[W / w, 0, -(180 - w / 2) * W / w], [0, W / w, -(138 - h / 2) * W / w]])
    frames.append(cv2.warpAffine(f, m, (W, H), flags=cv2.INTER_LANCZOS4))

n = 11 * SR
s = np.zeros((n, 2), np.float32)
raw = sound(src)
room = raw[int(8.8 * SR):int(9.6 * SR)]
ramp = np.linspace(0, 1, 4800)[:, None]
pos = int(8.55 * SR)
while pos < n:  # quiet beach under the new part
    c = room.copy()
    c[:4800] *= ramp
    c[-4800:] *= ramp[::-1]
    e = min(n, pos + len(c))
    s[pos:e] += c[:e - pos]
    pos += len(c) - 4800
head = sound(fixed)[:int(8.65 * SR)].copy()
head[-4800:] *= ramp[::-1]
s[:len(head)] += head
line = sound(src, "-af", f"atrim=9.69:10.02,asetpts=PTS-STARTPTS,asetrate={int(SR * pitch)},aresample={SR},atempo={1 / pitch:.5f}").copy()
line[:240] *= np.linspace(0, 1, 240)[:, None]
line[-1900:] *= np.linspace(1, 0, 1900)[:, None]
at = int(9.25 * SR)
s[at:at + len(line)] += line
wav = out + ".wav"
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", wav], input=s.tobytes(), check=True)
subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", wav, "-c:v", "libx264",
                "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", out], input=np.array(frames).tobytes(), check=True)
print("ok ->", out, len(frames) / 24, "s")
