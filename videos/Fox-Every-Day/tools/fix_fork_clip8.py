# -*- coding: utf-8 -*-
"""Вечерята (клип 8): вилицата в ръката на дядо се превръщаше в чинийка (кадри 120-143). Тук ръката е чистата от кадър 158, а вилицата слиза зад чинията.

Пускане: ~/.stories-tools/venv/bin/python fix_fork_clip8.py <fox-dinner.mp4> <изход.mkv>
Ред на слоевете: фон (стена, врата, маса) от кадри 112 и 150, вилица, ръка, чинията на лисицата от самия кадър.
"""
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from scipy import ndimage as nd
from scipy.optimize import least_squares

FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC, OUT = sys.argv[1], sys.argv[2]
W, H = 640, 360
raw = subprocess.run([FF, '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)[:240].copy()
X0, Y0, w, h = 210, 195, 150, 100          # работният прозорец; точките по-долу са спрямо (220, 205)
OX, OY = 220 - X0, 205 - Y0
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
gray = lambda k: nd.gaussian_filter(V[k].astype(np.float32) @ np.array([.299, .587, .114], np.float32), 1)


def poly(points, soft=.6, ss=4):
    """Мек многоъгълник (0-1) в прозореца."""
    p = np.array(points, float) + (OX, OY)
    Y, X = np.mgrid[0:h * ss, 0:w * ss]
    X, Y = (X + .5) / ss - .5, (Y + .5) / ss - .5
    ins = np.zeros(X.shape, bool)
    for (x1, y1), (x2, y2) in zip(p, np.roll(p, -1, 0)):
        if y1 != y2:
            ins ^= ((y1 > Y) != (y2 > Y)) & (X < (x2 - x1) * (Y - y1) / (y2 - y1) + x1)
    return nd.gaussian_filter(ins.reshape(h, ss, w, ss).mean((1, 3)).astype(np.float32), soft)


def move(a, b, pts):
    """Мащаб и отместване от кадър a към кадър b по неподвижни точки."""
    ga, gb = gray(a), gray(b)
    r = nd.map_coordinates(ga, [pts[:, 1], pts[:, 0]], order=1)
    f = lambda p: nd.map_coordinates(gb, [p[0] * (pts[:, 1] - 180) + 180 + p[2] * 100, p[0] * (pts[:, 0] - 320) + 320 + p[1] * 100], order=1) - r
    return least_squares(f, [1, 0, 0], loss='soft_l1', f_scale=6, diff_step=1e-3).x


def warp(img, p):
    """Картинка (целият кадър) по преобразуването p, изрязана в прозореца."""
    s, dx, dy = p
    c = [(yy + Y0 - 180 - dy * 100) / s + 180, (xx + X0 - 320 - dx * 100) / s + 320]
    return np.stack([nd.map_coordinates(img[..., i].astype(np.float32), c, order=1) for i in range(3)], -1)


grid = lambda x0, x1, y0, y1: np.stack(np.meshgrid(np.arange(x0, x1, 3), np.arange(y0, y1, 3)), -1).reshape(-1, 2).astype(float)
FAR, NEAR = grid(236, 335, 60, 165), grid(272, 335, 262, 300)

# --- ръката от кадър 158: контур и цвят; долният ѝ край е зад чинията и се допълва
HAND = [(25, 27.8), (36, 27.3), (39, 24.5), (43, 23), (47, 24.5), (49, 26.3), (58, 25.6), (66, 27), (73, 30.5), (76.5, 34.5), (77.5, 38), (84, 40.6), (89.5, 45.4), (93.3, 50),
        (94, 55), (92, 60), (86, 63.5), (70, 65.5), (56, 64.8), (46, 61.5), (39, 57.6), (32, 56.6), (28.5, 52), (28, 45), (25, 43)]
ALPHA = poly(HAND, .45)
SPR = V[158][Y0:Y0 + h, X0:X0 + w].astype(np.float32)
for y in range(OY + 59, h):
    SPR[y, OX + 50:] = SPR[OY + 58, OX + 50:] * max(.62, 1 - .055 * (y - OY - 58))
SPR = nd.gaussian_filter(SPR, (.4, .4, 0))
BUMP0 = np.array([43 + OX, 23 + OY], float)

# --- къде е китката (кадър: x, y), мащаб и наклон на ръката
KF = np.array([(119, 8, 18), (120, 11.5, 18), (121, 15, 17.5), (122, 19, 17), (123, 22, 16.6), (124, 25, 16.6), (125, 28, 17), (126, 31, 17.4), (127, 34, 18), (128, 36, 18.3),
               (130, 40, 19.3), (132, 42.5, 20), (134, 44.5, 20.7), (136, 45.6, 21.4), (138, 46.6, 21.8), (140, 47, 22.1), (142, 47.5, 22.3), (145, 47.6, 22.5)], float)
at = lambda k, xs, ys: float(np.interp(k, xs, ys))
FORK = np.array([172, 156, 134], np.float32)


def fork(tip_from, ang, length):
    """Вилицата отстрани: тънка дръжка, малко по-широк край."""
    a = np.radians(ang)
    u = (xx - tip_from[0]) * np.cos(a) + (yy - tip_from[1]) * np.sin(a)
    v = -(xx - tip_from[0]) * np.sin(a) + (yy - tip_from[1]) * np.cos(a)
    half = .8 + .75 * np.clip((u - length + 12) / 4, 0, 1)
    m = np.clip(half - np.abs(v) + .5, 0, 1) * np.clip(u + .5, 0, 1) * np.clip(length - u + .5, 0, 1)
    return m, FORK * (1 + .12 * np.clip(-v, -1, 1))[..., None]


for k in range(120, 146):
    cur = V[k][Y0:Y0 + h, X0:X0 + w].astype(np.float32)
    p112, p150, near = move(112, k, FAR), move(150, k, FAR), move(112, k, NEAR)
    a, b = warp(V[112], p112), warp(V[150], p150)
    seam = np.clip((xx - OX - 32) / 4, 0, 1)[..., None]
    bg = b * (1 - seam) + a * seam
    bx, by = np.interp(k, KF[:, 0], KF[:, 1]) + OX, np.interp(k, KF[:, 0], KF[:, 2]) + OY
    # какво се сменя: всичко вдясно от китката и под ръката
    region = np.maximum(((yy > by - 6) & (xx > bx - (9 if k > 129 else 6 + .36 * np.maximum(yy - by, 0)))), ((yy > by + 25) & (xx > OX - 6))).astype(np.float32)
    region *= (xx < OX + 123) & (yy < OY + 63)
    region = nd.gaussian_filter(region, 1)
    # чинията на лисицата и чинията на дядо са отпред и остават от самия кадър
    s, dx, dy = near
    q = lambda pts: [(s * (x + 220 - 320) + 320 + dx * 100 - 220, s * (y + 205 - 180) + 180 + dy * 100 - 205) for x, y in pts]
    front = np.maximum(poly(q([(39, 69), (46, 64), (56, 60.5), (63, 58.8), (65, 56), (69, 55), (75, 56), (80, 59.4), (90, 59), (99, 58), (101, 55.5), (105, 53), (109, 51.6), (113, 53), (117, 55),
                               (128, 57), (128, 95), (39, 95)])),
                       poly(q([(-12, 50.5), (0, 51.5), (12, 53), (19, 56), (21, 58.5), (14, 63), (-12, 70)])))[..., None]
    shade = .34 * np.exp(-((xx - bx - 14) / 26) ** 2 - ((yy - OY - 59) / 5) ** 2)  # сянката на ръката върху масата
    bg *= (1 - shade)[..., None]
    c = cur * (1 - region[..., None]) + bg * region[..., None]
    # вилицата: слиза и се скрива зад чинията
    sc, rot = at(k, [120, 128, 142], [.86, .9, 1.02]), at(k, [120, 126, 136], [-3, 1, 6])
    r = np.radians(rot)
    turn = lambda x, y: (bx + sc * (np.cos(r) * x - np.sin(r) * y), by + sc * (np.sin(r) * x + np.cos(r) * y))
    m, col = fork(turn(26, 21), at(k, [120, 124, 128, 134, 140], [-19, -6, 14, 36, 52]), at(k, [120, 130, 136, 140], [44, 42, 34, 20]))
    c = c * (1 - m[..., None]) + col * m[..., None]
    # ръката
    ux, uy = (xx - bx) / sc, (yy - by) / sc
    co = [np.cos(r) * uy - np.sin(r) * ux + BUMP0[1], np.cos(r) * ux + np.sin(r) * uy + BUMP0[0]]
    al = nd.map_coordinates(ALPHA, co, order=1)
    # до кадър 129 предмишницата е с друг наклон: ръката се реже точно по маншета
    al = (al * (np.clip((ux + 17) / 5, 0, 1) if k > 129 else np.clip((ux + 7.5 + .36 * np.maximum(uy, 0)) / 2, 0, 1)))[..., None]
    sp = np.stack([nd.map_coordinates(SPR[..., i], co, order=1, mode='nearest') for i in range(3)], -1)
    low = np.clip((uy + BUMP0[1] - OY - 46) / 18, 0, 1) ** 1.5 * at(k, [120, 130, 142], [1, .8, 0])  # долу ръката е в сянка, докато е във въздуха
    sp *= 1 - low[..., None] * np.array([.30, .37, .44], np.float32)
    c = c * (1 - al) + sp * al
    c = c * (1 - front) + cur * front
    mix = at(k, [119, 121, 143, 146], [0, 1, 1, 0])   # плавно влизане и излизане
    V[k][Y0:Y0 + h, X0:X0 + w] = np.clip(cur * (1 - mix) + c * mix, 0, 255).round().astype(np.uint8)
np.save(OUT + '.frames.npy', V)
subprocess.run([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-i', SRC, '-map', '0:v', '-map', '1:a',
                '-t', '10', '-c:v', 'ffv1', '-pix_fmt', 'yuv444p', '-c:a', 'pcm_s16le', OUT], input=V.tobytes(), check=True)
