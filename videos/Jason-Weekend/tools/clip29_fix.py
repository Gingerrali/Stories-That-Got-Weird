"""Clip 29 = part 1 (6 s) + part 2 (4 s), repaired without credits.
Part 1: Flow put Marco through the roof of his car and raised the hero's hands too early. From frame 96 on the car comes from the approved
end frame (Marco behind the windscreen) and rolls in from the left behind the cones; hero and officer keep their frames 110-115.
Part 2: eyes plain dark (no red or blue reflections), no light lip line in the open mouth. Voices: Marco 167 -> 108 Hz, hero 111 -> 130 Hz.
python tools/clip29_fix.py PART1.mp4 PART2.mp4 frames/clip29-end-car.png OUT.mp4   (opencv, numpy, scipy, parselmouth, imageio_ffmpeg)"""
import subprocess
import sys
import tempfile

import cv2
import imageio_ffmpeg
import numpy as np
import parselmouth
from parselmouth.praat import call

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, SR = 640, 360, 48000
P1, P2, CAR, OUT = sys.argv[1:5]


def frames(p, n):
    raw = subprocess.run([FF, "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)[:n].astype(np.float32)


def sound(p, sec):
    raw = subprocess.run([FF, "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    n = int(sec * SR)
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def poly(pts, soft=.8, k=8):
    m = np.zeros((H * k, W * k), np.uint8)
    cv2.fillPoly(m, [np.round(np.array(pts) * k).astype(np.int32)], 255)
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), soft) if soft else m


def ell(cx, cy, a, b, ang=0, k=8):
    m = np.zeros((H * k, W * k), np.uint8)
    cv2.ellipse(m, (int(cx * k), int(cy * k)), (max(1, int(a * k)), max(1, int(b * k))), ang, 0, 360, 255, -1)
    return cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255


def over(f, col, m):
    m = m if m.ndim == 3 else m[..., None]
    return f * (1 - m) + col * m


def pingpong(i, a, b):
    n = b - a
    j = i % (2 * n)
    return a + (j if j <= n else 2 * n - j)


# ---------------------------------------------------------------- sound
def shift(x, a, b, hz, formant=1.0, gain=1.0):
    s = parselmouth.Sound(x, SR)
    y = call(s.extract_part(a, b), "Change gender", 75, 300, formant, hz, 1.0, 1.0).values[0]
    n = int((b - a) * SR)
    y = np.pad(y, (0, max(0, n - len(y))))[:n]
    i = int(a * SR)
    y *= gain * np.sqrt((x[i:i + n] ** 2).mean() / ((y ** 2).mean() + 1e-12))
    w = np.clip(np.minimum(np.arange(n), n - np.arange(n)) / (.04 * SR), 0, 1)
    x[i:i + n] = x[i:i + n] * (1 - w) + y * w


a1, a2 = sound(P1, 6), sound(P2, 4)
env = lambda x, i: np.sqrt((x[int(i / 24 * SR):int((i + 1) / 24 * SR)] ** 2).mean())
E1 = np.array([env(a1, i) for i in range(144)])
shift(a1, 5.12, 5.84, 108, .92)
shift(a2, 1.45, 2.95, 130)
f = np.ones(len(a1)); n = int(.08 * SR); f[-n:] = np.linspace(1, 0, n)
a1 *= f
g = np.ones(len(a2)); n = int(.03 * SR); g[:n] = np.linspace(0, 1, n)
a2 *= g

# ---------------------------------------------------------------- part 1
F = frames(P1, 144)
car = cv2.imread(CAR).astype(np.float32)
car[239:250, 53:65] = car[238:249, 67:79]                         # the cone in front of the sill
SHAPE = [(40, 189.5), (46, 186.3), (58.3, 184.2), (75, 183.2), (93, 183.2), (115, 184.6), (128, 187.6), (141.5, 196.2), (152, 205), (164, 213.7),
         (169.6, 220), (172.6, 229), (173.2, 238), (172, 246.5), (166.5, 251.5), (164, 256), (153.5, 256.5), (149, 252.3), (123, 254.5), (103.5, 254.5),
         (98.3, 258), (93.3, 261), (87, 260.5), (82, 253), (80, 248), (43.3, 244.7), (41.5, 251.3), (36, 253), (30.3, 249.7), (27, 241.5), (25.8, 230),
         (28, 219), (28.8, 211.7), (33, 205), (32.6, 200), (36.2, 197.5), (38, 192.5)]
A = poly(SHAPE, .55)
SHADOW = poly([(27, 246), (45, 243), (82, 248), (168, 247), (176, 252), (166, 258), (105, 259), (96, 263), (84, 262), (76, 254), (42, 253), (32, 255)], 2.2) * .72
CONES = np.maximum(poly([(11.7, 224), (17, 224), (22.5, 253), (30.5, 255), (30.5, 258.5), (1, 258.5), (1, 255), (7.5, 253)], .5),
                   poly([(53.5, 231), (60, 231), (67.5, 263), (77, 265), (77, 269), (41, 269), (41, 265), (49, 263)], .5))[..., None]
ramp = lambda x0, w: np.clip((np.arange(W, dtype=np.float32) - x0) / w + .5, 0, 1)[None, :, None]
L, R = ramp(159, 5), ramp(281, 5)
IN, STOP = 97, 121                                               # 1-based frames: enters, stands
ease = lambda t: 1 - (1 - t) ** 2.2
pos = lambda i: -178 * (1 - ease(np.clip((i - IN) / (STOP - IN), 0, 1)))
new = F.copy()
for i in range(IN - 1, 145):
    left = F[pingpong(i, 70, 90) - 1]
    mid = F[(i if i <= 109 else pingpong(i - 109, 104, 109)) - 1]
    right = F[(i if i <= 115 else pingpong(i - 115 + 5, 110, 115)) - 1].copy()
    if 111 <= i <= 122 and E1[i - 1] > .06:                         # the officer finishes his line
        d = (right[163:179, 416:442].mean(2) < 105).astype(np.uint8)
        n, _, st, ce = cv2.connectedComponentsWithStats(d)
        q = max(range(1, n), key=lambda q: st[q][2] * (st[q][3] < 8) + .01 * st[q][4])
        right = over(right, np.array([38, 38, 38], np.float32), ell(416.5 + ce[q][0], 163.8 + ce[q][1], 4.6, 1 + 9 * min(E1[i - 1], .3)))
    fr = left * (1 - L) + mid * L
    fr = fr * (1 - R) + right * R
    dx = pos(i)
    s = 1 + dx * .0005
    M = np.array([[s, 0, dx - 4 + 100 * (1 - s)], [0, s, dx * .145 - 6 + 255 * (1 - s)]], np.float32)
    if STOP <= i < STOP + 6:
        M[1, 2] += .7 * np.sin((i - STOP) / 6 * np.pi)
    c = car
    if 124 <= i <= 140 and E1[i - 1] > .05:                         # "Get in!"
        c = over(car, np.array([32, 32, 32], np.float32), ell(115.8, 203.6, 2.3, .6 + 6 * min(E1[i - 1], .3)))
    c = cv2.warpAffine(c, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    a = cv2.warpAffine(A, M, (W, H)); sh = cv2.warpAffine(SHADOW, M, (W, H))
    v = pos(i + .5) - pos(i - .5)
    if v > 1.5:
        k = np.ones((1, int(v / 2) * 2 + 1), np.float32); k /= k.size
        c = cv2.filter2D(np.dstack([c * a[..., None], a]), -1, k, borderType=cv2.BORDER_REPLICATE)
        a = c[..., 3]; c = c[..., :3] / np.maximum(a, 1e-3)[..., None]
    base = fr
    fr = fr * (1 - sh[..., None])
    fr = over(fr, np.clip(c, 0, 255), np.clip(a, 0, 1))
    new[i - 1] = over(fr, base, CONES)

# ---------------------------------------------------------------- part 2
G = frames(P2, 96)
DARK = np.array([34, 34, 34], np.float32)
K = 4
for i in range(96):
    f = G[i]
    x0, y0, x1, y1 = 200, 85, 440, 185
    crop = cv2.resize(f[y0:y1, x0:x1], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
    gray = crop.mean(2)
    head = cv2.resize((f[y0:y1, x0:x1].max(2) > 125).astype(np.uint8), None, fx=K, fy=K, interpolation=cv2.INTER_NEAREST)
    cn, _ = cv2.findContours(cv2.morphologyEx(head, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    inside = np.zeros_like(head); cv2.drawContours(inside, [max(cn, key=cv2.contourArea)], -1, 1, -1)
    d = ((gray < 88) & (inside > 0)).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    n, lab, st, ce = cv2.connectedComponentsWithStats(d)
    m = np.zeros(gray.shape, np.uint8)
    log = []
    for q in range(1, n):
        x, y, w, h, area = st[q]
        if area < 90 or x < 3 * K or x + w > (x1 - x0 - 3) * K or y < 4 * K or w > 80 * K or h > 45 * K or (w < 5 * K and h > 8 * K):
            continue
        cs, _ = cv2.findContours((lab == q).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cc = max(cs, key=cv2.contourArea)
        mouth = w > 26 * K / 2 * 1.35 and w > 1.25 * h
        # the coloured side of an eye and the light lip belong to the same shape: a softer threshold just around it
        e = 5 * K if (not mouth or h > 5.5 * K or w > 40 * K) and h > 6 * K or (mouth and w > 24 * K and 36 <= i <= 78) else 0
        if e:
            bx = np.zeros_like(d); bx[max(0, y - e):y + h + (2 if mouth else e), max(0, x - (2 if mouth else e)):x + w + (2 if mouth else e)] = 1
            soft = ((gray < 122) if mouth else (crop.min(2) < 74)) & (bx > 0) & (inside > 0) | (lab == q)
            soft = cv2.morphologyEx(soft.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
            soft = cv2.morphologyEx(soft, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) | (lab == q).astype(np.uint8)
            cs, _ = cv2.findContours(soft, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cc = max(cs, key=cv2.contourArea)
        cv2.drawContours(m, [cc if mouth else cv2.convexHull(cc)], -1, 255, -1)
        log.append(("M" if mouth else "e", round(x / K + x0), round(y / K + y0), round(w / K), round(h / K)))
    if 55 <= i <= 58:                                              # lips almost shut: one thin line instead of two halves
        pts = np.vstack([np.argwhere(np.isin(lab, [q for q in range(1, n) if st[q][1] > 30 * K + st[:, 1][1:].min() - 6 * K and st[q][4] > 40])
                                     & (np.arange(gray.shape[1]) > 60 * K) & (np.arange(gray.shape[1]) < 118 * K))])
        if len(pts):
            cv2.drawContours(m, [cv2.convexHull(pts[:, ::-1].astype(np.int32))], -1, 255, -1)
    if i % 8 == 0 or len(log) != 3:
        print(i + 1, log)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 1.6), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    G[i, y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - m) + np.minimum(DARK, 255) * m

# ---------------------------------------------------------------- write
with tempfile.NamedTemporaryFile(suffix=".wav") as t:
    parselmouth.Sound(np.clip(np.concatenate([a1, a2]), -1, 1), SR).save(t.name, "WAV")
    p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", t.name,
                          "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", OUT],
                         stdin=subprocess.PIPE)
    p.stdin.write(np.clip(np.concatenate([new, G]) + .5, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
