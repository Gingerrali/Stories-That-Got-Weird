"""Free repair on clip 22 (25.12.2026): Flow drew a small round tail on the hero while he walks to the car and climbs in (3.8-5.8 s).

Run:  python3 -I clip22_no_tail.py clips/clip22.mp4 OUT.mp4      (needs numpy, opencv, imageio_ffmpeg; sound is copied)
Per frame: the tail was located by hand; inside a circle the body colour is filled in smoothly from the ring around it.
EDGE gives the clean outline where the tail stuck out of the body: the two sides are filled separately.
"""
import subprocess
import sys

import cv2
import imageio_ffmpeg
import numpy as np

FF = imageio_ffmpeg.get_ffmpeg_exe()
src, out = sys.argv[1], sys.argv[2]
# window centres in a zoomed crop (x = 220 + .6085 px, y = 80 + .6085 px), every second frame
P = {92: (20, 267), 94: (24, 268), 96: (29, 264), 98: (37, 260), 100: (51, 260), 102: (62, 264), 104: (75, 271), 106: (89, 271),
     108: (93, 261), 110: (93, 263), 112: (103, 263), 114: (117, 260), 116: (119, 261), 118: (120, 258), 120: (124, 246), 122: (134, 233),
     124: (139, 220), 126: (146, 209), 128: (150, 202), 130: (154, 194), 132: (165, 192), 134: (167, 199), 136: (162, 202), 138: (162, 218)}
# tail centre inside the 240x240 window (5x zoom), frame by frame from 92
C = [(112, 120), (112, 122), (115, 120), (117, 118), (118, 118), (120, 122), (120, 122), (115, 118), (112, 124), (110, 122), (118, 122),
     (115, 120), (115, 108), (117, 108), (115, 100), (117, 108), (125, 112), (130, 112), (140, 108), (133, 115), (125, 122), (112, 125),
     (103, 125), (113, 122), (115, 125), (117, 125), (117, 120), (117, 128), (118, 125), (117, 125), (110, 122), (115, 115), (115, 108),
     (117, 112), (118, 113), (118, 110), (122, 108), (120, 110), (127, 113), (122, 112), (118, 115), (120, 110), (115, 110), (117, 115),
     (115, 115), (113, 115), (117, 118), (137, 155)]
EDGE = {92: (112, 60, 130, 180), 93: (117, 80, 150, 185), 94: (122, 80, 152, 165), 95: (123, 80, 152, 165), 96: (127, 80, 150, 165),
        97: (125, 80, 148, 160), 98: (122, 80, 135, 160), 99: (105, 80, 117, 165), 100: (92, 80, 103, 165), 101: (88, 80, 97, 170),
        102: (86, 80, 92, 170), 103: (79, 70, 84, 180), 104: (80, 80, 85, 170), 105: (80, 80, 92, 170), 106: (78, 85, 92, 160),
        107: (76, 85, 90, 160), 117: (89, 80, 100, 170), 118: (90, 80, 97, 165), 119: (87, 80, 97, 165), 120: (87, 80, 92, 165),
        137: (60, 143, 170, 150), 138: (72, 70, 145, 150), 139: (95, 115, 200, 150)}


def fill(img, hole, known):
    """Smooth (Laplace) fill of `hole` from the pixels in `known`."""
    w = known.astype(np.float32)
    acc = img * w[..., None]
    s = cv2.GaussianBlur(acc, (0, 0), 14) / np.maximum(cv2.GaussianBlur(w, (0, 0), 14), 1e-4)[..., None]
    r = np.where(known[..., None], img, s).astype(np.float32)
    free = hole & ~known
    ker = np.float32([[0, .25, 0], [.25, 0, .25], [0, .25, 0]])
    for step in (4, 2, 1):
        for _ in range(120):
            b = cv2.filter2D(r, -1, ker) if step == 1 else cv2.blur(r, (2 * step + 1, 2 * step + 1))
            r[free] = b[free]
    return r


raw = subprocess.run([FF, "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, 360, 640, 3).copy()
ks = sorted(P)
yy, xx = np.mgrid[0:240, 0:240].astype(np.float32)
for i, (cx, cy) in enumerate(C):
    f = 92 + i
    x = 220 + .6085 * np.interp(f, ks, [P[k][0] for k in ks])
    y = 80 + .6085 * np.interp(f, ks, [P[k][1] for k in ks])
    m = np.float32([[1, 0, 24 - x], [0, 1, 24 - y]])
    a = cv2.resize(cv2.warpAffine(v[f], m, (48, 48), borderMode=cv2.BORDER_REPLICATE), (240, 240), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    d = np.hypot(xx - cx, yy - cy)
    rad = 40 if f in EDGE else 35
    hole, ring = d < rad, (d >= rad) & (d < rad + 22)
    if f in EDGE:
        x1, y1, x2, y2 = EDGE[f]
        s = ((x2 - x1) * (yy - y1) - (y2 - y1) * (xx - x1)) / np.hypot(x2 - x1, y2 - y1)
        if ((x2 - x1) * (60 - y1) - (y2 - y1) * (200 - x1)) < 0:
            s = -s  # positive = body side
        alpha = np.clip(s / 7 + .5, 0, 1)[..., None]
        new = alpha * fill(a, hole | (s <= 5), ring & (s > 5)) + (1 - alpha) * fill(a, hole | (s >= -5), ring & (s < -5))
    else:
        new = fill(a, hole, ~hole)
    soft = np.clip((rad - d) / 5, 0, 1)[..., None]
    inv = np.float32([[1, 0, x - 24], [0, 1, y - 24]])
    small = cv2.warpAffine(cv2.resize(new, (48, 48), interpolation=cv2.INTER_AREA), inv, (640, 360))
    k = cv2.warpAffine(cv2.resize(soft, (48, 48), interpolation=cv2.INTER_AREA).astype(np.float32), inv, (640, 360))[..., None]
    v[f] = np.clip(v[f] * (1 - k) + small * k, 0, 255).round().astype(np.uint8)
subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "640x360", "-r", "24", "-i", "-", "-i", src, "-map", "0:v",
                "-map", "1:a", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "copy", out], input=v.tobytes(), check=True)
print("ok ->", out)
