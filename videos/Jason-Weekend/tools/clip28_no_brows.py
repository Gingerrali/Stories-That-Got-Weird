"""Clip 28: the hero gets thin eyebrows while he speaks (frames 173-217). They are painted over with his own skin, the eyes become the plain ovals
of the start of the shot. No credits.   python tools/clip28_no_brows.py IN.mp4 OUT.mp4   (needs opencv, numpy, imageio_ffmpeg)"""
import subprocess
import sys

import cv2
import imageio_ffmpeg
import numpy as np

FF, A, B = imageio_ffmpeg.get_ffmpeg_exe(), 173, 217          # 1-based frame numbers
W, H = 640, 360
raw = subprocess.run([FF, "-v", "error", "-i", sys.argv[1], "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy()
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def blobs(f, y0=165):
    """The two eyes: dark blobs on the light head, brow lines opened away. The mouth is lower and between them."""
    g = f.mean(2)
    d = ((g < 95) & (yy > y0) & (yy < 215) & (xx > 270) & (xx < 365)).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    n, lab, st, c = cv2.connectedComponentsWithStats(d)
    out = [(st[i], c[i]) for i in range(1, n) if st[i][4] > 25 and st[i][2] < 20]
    left = [b for b in out if b[1][0] < 305]
    right = [b for b in out if b[1][0] > 328]
    return [max(s, key=lambda b: b[0][4]) if s else None for s in (left, right)]


size = [(6.1, 6.9), (5.8, 7.0)]                  # half width, half height, measured at frame 161
print([(b[0][2:4]) for b in blobs(F[160], 140)])
pos = np.full((B - A + 1, 2, 3), np.nan)
for i in range(A, B + 1):
    for k, b in enumerate(blobs(F[i - 1])):
        if b is None:
            continue
        x, y, w, h, _ = b[0]
        low = F[i - 1].mean(2)[y + h // 2:y + h, x - 1:x + w + 1]
        ww = np.clip(110 - low, 0, None)
        pos[i - A, k] = (ww * np.arange(x - 1, x + w + 1)).sum() / ww.sum(), y + h, h
t = np.arange(len(pos))
for k in range(2):
    for q in range(3):
        v = pos[:, k, q]
        ok = ~np.isnan(v)
        v = np.interp(t, t[ok], v[ok])
        pos[:, k, q] = np.convolve(np.pad(v, 2, mode="edge"), [.1, .2, .4, .2, .1], "valid") if q < 2 else v
for i in range(A, B + 1):
    f = F[i - 1].astype(np.float32)
    hole = np.zeros((H, W), np.float32)
    eyes = []
    for k in range(2):
        cx, bot, h = pos[i - A, k]
        hw, hh = size[k]
        edge = min(i - A, B - i)
        hh = hh if edge > 3 else min(hh, h / 2)
        cy = bot - hh - .5
        eyes.append((cx, cy, hw, hh))
        # only the dark pixels of the eye and the brow line, a little wider
        box = (abs(xx - cx) < 15) & (yy > cy - 17) & (yy < bot + 5)
        g = f.mean(2)
        skin = cv2.GaussianBlur(cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((23, 23), np.uint8)), (0, 0), 4)
        dark = (box & (g < skin - 9) & (abs(xx - cx) < 12)).astype(np.uint8)
        hole = np.maximum(hole, cv2.dilate(dark, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))).astype(np.float32))
    # smooth membrane between the clean skin around (Laplace)
    fill = f.copy()
    for s_ in (9, 5, 3):
        ok = 1 - hole
        soft = cv2.GaussianBlur(f * ok[..., None], (0, 0), s_) / (cv2.GaussianBlur(ok, (0, 0), s_)[..., None] + 1e-4)
        fill = np.where(hole[..., None] > 0, soft if s_ == 9 else fill, f)
    for _ in range(500):
        fill = np.where(hole[..., None] > 0, cv2.blur(fill, (3, 3)), f)
    m = cv2.GaussianBlur(cv2.dilate(hole, np.ones((3, 3))), (0, 0), .6)[..., None]
    f = f * (1 - m) + fill * m
    for cx, cy, hw, hh in eyes:
        a = np.clip((1 - np.hypot((xx - cx) / hw, (yy - cy) / hh)) * min(hw, hh) + .5, 0, 1)
        shade = 34 + 14 * np.exp(-((xx - cx + hw * .3) / 3) ** 2 - ((yy - cy + hh * .4) / 3) ** 2)
        f = f * (1 - a[..., None]) + (shade * a)[..., None] * np.float32([.96, .98, 1.04])
    F[i - 1] = f.clip(0, 255)
p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", sys.argv[1], "-map", "0:v", "-map", "1:a",
                      "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", "-c:a", "copy", sys.argv[2]], stdin=subprocess.PIPE)
p.stdin.write(F.tobytes())
p.stdin.close()
p.wait()
