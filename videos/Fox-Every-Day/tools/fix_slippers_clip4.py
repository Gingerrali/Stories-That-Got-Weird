# -*- coding: utf-8 -*-
"""Пантофките (клип 4), новата част: кадри 32-143 от „Grandfather character greets emp…“.

Пускане: ~/.stories-tools/venv/bin/python fix_slippers_clip4.py <вход.mp4> <изход.mkv> [лист.jpg]
- четката и прашинките (кадри 0-31) са отрязани;
- календарът става празен лист, както в клипа с телефона (няма измислени букви и снимка);
- светлината е малко по-студена, за да пасне на старата част и на телефона.
Изходът е 112 кадъра без загуба, без звук.
"""
import subprocess
import sys

import imageio_ffmpeg
import numpy as np

FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC, OUT = sys.argv[1], sys.argv[2]
W, H, F0, F1 = 640, 360, 32, 144
GAIN = np.array([.90, .95, 1.0])
# ъглите на листа в 4 пъти увеличен кадър: горе ляво, горе дясно, долу дясно, долу ляво; и горният ръб на бялата хартия (ляво, дясно)
KEY = {
    28: ((86, -170), (400, -140), (414, 297), (98, 252), (12, 48)), 74: ((93, -168), (404, -132), (418, 303), (103, 258), (14, 58)),
    79: ((107, -150), (411, -105), (426, 318), (119, 275), (25, 75)), 84: ((128, -108), (418, -62), (432, 340), (140, 300), (55, 105)),
    89: ((154, -55), (429, -15), (440, 370), (165, 335), (98, 148)), 95: ((184, -14), (438, 14), (451, 402), (194, 375), (158, 200)),
    102: ((216, 44), (448, 86), (460, 446), (224, 424), (220, 255)), 110: ((241, 122), (452, 155), (460, 494), (246, 476), (285, 312)),
    120: ((258, 195), (452, 223), (458, 534), (262, 518), (338, 365)), 131: ((268, 235), (449, 258), (455, 552), (268, 540), (370, 396)),
    137: ((270, 245), (449, 268), (455, 557), (267, 546), (380, 404)), 143: ((270, 250), (448, 270), (454, 558), (266, 548), (384, 407)),
}
raw = subprocess.run([FF, '-v', 'error', '-i', SRC, '-vf', f"select='between(n,{F0},{F1 - 1})'", '-fps_mode', 'passthrough', '-f', 'rawvideo',
                      '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
A = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)
N = len(A)
assert N == F1 - F0, N
ks = sorted(KEY)
fr = np.arange(F0, F1)
Q = np.stack([[np.interp(fr, ks, [KEY[k][c][a] for k in ks]) for a in (0, 1)] for c in range(4)]).transpose(2, 0, 1) / 4  # N,4,2
TOP = np.stack([np.interp(fr, ks, [KEY[k][4][a] for k in ks]) for a in (0, 1)], 1) / 4

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
xx, yy = xx + .5, yy + .5


def inside(q):
    """Разстояние навътре от най-близкия ръб (положително е вътре)."""
    d = np.full((H, W), 1e9, np.float32)
    for a in range(4):
        (x0, y0), (x1, y1) = q[a], q[(a + 1) % 4]
        n = np.hypot(x1 - x0, y1 - y0)
        d = np.minimum(d, ((x1 - x0) * (yy - y0) - (y1 - y0) * (xx - x0)) / n)
    return d


coef = np.zeros((N, 3, 3))
masks = []
for i in range(N):
    q = Q[i]
    d = inside(q)
    paper = inside(np.array([[q[0][0], TOP[i, 0]], [q[1][0], TOP[i, 1]], q[2], q[3]])) > 1.6
    u, v = (xx - q[0][0]) / 60, (yy - TOP[i, 0]) / 60
    B = np.stack([np.ones_like(u), u, v], -1)
    L = A[i].mean(2)
    ok = paper & (L > np.percentile(L[paper], 45))
    coef[i] = [np.linalg.lstsq(B[ok], A[i][..., k][ok], rcond=None)[0] for k in range(3)]
    masks.append((d, B))
ker = np.exp(-np.arange(-6, 7) ** 2 / 18.)
ker /= ker.sum()
coef = np.apply_along_axis(lambda z: np.convolve(np.pad(z, 6, mode='edge'), ker, 'valid'), 0, coef)
for i in range(N):
    d, B = masks[i]
    w = np.clip((d - .2) / 1.4, 0, 1)[..., None]
    fill = np.stack([B @ coef[i, k] for k in range(3)], -1)
    # дядо стои пред листа: бялата шапка не се пипа (по-светла и по-синкава от хартията)
    A[i] = A[i] * (1 - w) + fill * w
A = np.clip(np.round(A * GAIN), 0, 255).astype(np.uint8)
subprocess.run([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-c:v', 'ffv1',
                '-pix_fmt', 'yuv444p', OUT], input=A.tobytes(), check=True)
print('кадри', N, 'среден цвят в началото', A[0].mean((0, 1)).round(), 'в края', A[-1].mean((0, 1)).round())
if len(sys.argv) > 3:
    subprocess.run([FF, '-y', '-v', 'error', '-i', OUT, '-vf', "select='not(mod(n,8))',crop=260:170:0:0,scale=460:-2:flags=lanczos,tile=4x4",
                    '-frames:v', '1', '-fps_mode', 'passthrough', '-q:v', '2', sys.argv[3]], check=True)
