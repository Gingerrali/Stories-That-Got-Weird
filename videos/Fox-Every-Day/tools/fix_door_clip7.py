# -*- coding: utf-8 -*-
"""Прагът с лисицата (клип 7): стените стават охра, както в готовото видео, и клипът свършва преди дядо да се обърне в профил.

Пускане: ~/.stories-tools/venv/bin/python fix_door_clip7.py <fox-door.mp4> <изход.mkv>
1. Мазилката между гредите се оцветява (само тя: дядо, лисицата, снегът, гредите и камъните остават).
2. Взимат се кадри 0-210 (без нослето в профил). Тихите части 0-96 и 162-210 се забавят леко, говорът е с истинската си скорост.
"""
import subprocess
import sys
import warnings
from concurrent.futures import ThreadPoolExecutor

import imageio_ffmpeg
import numpy as np
from scipy import ndimage as nd
from scipy.optimize import least_squares

FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC, OUT = sys.argv[1], sys.argv[2]
W, H, LAST = 640, 360, 211
raw = subprocess.run([FF, '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)[:LAST].astype(np.float32)
L = V @ np.array([.299, .587, .114], np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def step(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# --- движение на камерата: мащаб и отместване спрямо кадър 0, по прозореца и дясната стена (там никой не минава)
G = np.stack([nd.gaussian_filter(f, 1.5) for f in L])
pts = np.concatenate([np.stack(np.meshgrid(np.arange(75, 190, 4), np.arange(50, 172, 4)), -1).reshape(-1, 2),
                      np.stack(np.meshgrid(np.arange(480, 560, 4), np.arange(45, 240, 4)), -1).reshape(-1, 2)]).astype(float)
ref = nd.map_coordinates(G[0], [pts[:, 1], pts[:, 0]], order=1)


def cost(p, k):
    x, y = p[0] * (pts[:, 0] - 320) + 320 + p[1] * 100, p[0] * (pts[:, 1] - 180) + 180 + p[2] * 100
    ok = (x > 1) & (x < W - 2) & (y > 1) & (y < H - 2)
    return np.where(ok, nd.map_coordinates(G[k], [y, x], order=1, mode='nearest') - ref, 0)


T, p = [], np.array([1., 0, 0])
for k in range(LAST):
    p = least_squares(cost, p, args=(k,), loss='soft_l1', f_scale=8, diff_step=1e-3, max_nfev=12).x
    T.append(p.copy())
T = nd.gaussian_filter1d(np.array(T), 1.5, axis=0, mode='nearest')
print('камера в края: мащаб %.3f, отместване %.1f %.1f' % (T[-1][0], T[-1][1] * 100, T[-1][2] * 100))

# --- пана с мазилка, в координатите на кадър 0
PANELS = [(0, 24, 64, 178), (190, 28, 290, 180), (466, 20, 562, 182)]
P0 = np.zeros((H, W), np.float32)
for x0, y0, x1, y1 in PANELS:
    P0[y0:y1, x0:x1] = 1
P0 = nd.gaussian_filter(P0, 1.2)
OCHRE = np.array([1.205, .955, .715], np.float32)  # цветът на мазилката от вратата на баба (клип 2), при същата яркост


def warp(img, k):
    """От координатите на кадър 0 към кадър k."""
    s, dx, dy = T[k]
    c = [(yy - 180 - dy * 100) / s + 180, (xx - 320 - dx * 100) / s + 320]
    return nd.map_coordinates(img, c, order=1, mode='nearest') if img.ndim == 2 else np.stack([nd.map_coordinates(img[..., i], c, order=1, mode='nearest') for i in range(3)], -1)


def unwarp(img, k):
    s, dx, dy = T[k]
    c = [s * (yy - 180) + 180 + dy * 100, s * (xx - 320) + 320 + dx * 100]
    return np.stack([nd.map_coordinates(img[..., i], c, order=1, mode='constant', cval=np.nan) for i in range(3)], -1)


# чистата стена: средното от кадрите, в които пикселът е с цвят на мазилка. Където отначало е главата на лисицата, помагат кадри 164-186
def wall_only(k):
    q = unwarp(V[k], k)
    m = q @ np.array([.299, .587, .114], np.float32)
    return np.where(((m > 30) & (m < 128) & (q[..., 0] - q[..., 2] < 24))[..., None], q, np.nan)


with warnings.catch_warnings(), ThreadPoolExecutor(6) as ex:
    warnings.simplefilter('ignore')
    early, late = (np.stack(list(ex.map(wall_only, r))) for r in (range(0, 162, 9), range(164, 187, 3)))
    few = np.isfinite(early[..., 0]).sum(0) < 6
    PLATE = np.nanmedian(early, 0)
    PLATE[few] = np.nanmedian(late, 0)[few]
PLATE = np.nan_to_num(PLATE)
pl = PLATE @ np.array([.299, .587, .114], np.float32)
KEY = P0 * step(pl, 34, 56) * (1 - step(pl, 128, 150)) * (1 - step(PLATE[..., 0] - PLATE[..., 2], 26, 48))


AREA = {}


def paint(k):
    f, l = V[k], L[k]
    plate = warp(PLATE, k)
    d = f - plate
    d -= np.median(d[(warp(KEY, k) > .8) & (np.abs(d).max(2) < 14)], axis=0)  # общата промяна в светлината
    diff = nd.gaussian_filter(np.abs(d).max(2), 1.0)
    other = diff > 15  # дядо, лисицата, снежинки
    lab, n = nd.label(other)
    if n:
        size = nd.sum(other, lab, range(1, n + 1))
        other = np.isin(lab, 1 + np.flatnonzero(size > 60))
    other = nd.binary_closing(np.pad(other, 8, mode='edge'), iterations=2)
    hole, n = nd.label(~other)  # пълнят се само малките дупки (очи, гънки), не цялата стена
    if n:
        size = nd.sum(~other, hole, range(1, n + 1))
        other |= np.isin(hole, 1 + np.flatnonzero(size < 400))
    other = other[8:-8, 8:-8]
    # лицето в сянка е близо до цвета на стената: пълни се навътре от силно белите петна
    seed = nd.binary_opening((l > 135) & (f.max(2) - f.min(2) < 60), iterations=1)
    grow = nd.binary_propagation(seed & other, mask=(l > 100) & (f.max(2) - f.min(2) < 60) & (diff > 7))
    other |= nd.binary_fill_holes(grow)
    w = warp(KEY, k) * (1 - np.clip(nd.gaussian_filter(nd.binary_dilation(other, iterations=1).astype(np.float32), .8) * 1.2, 0, 1))
    w = nd.gaussian_filter(w, .5)[..., None]
    AREA[k] = float(w.sum())
    return np.clip(f * (1 - w) + l[..., None] * OCHRE * w, 0, 255).round().astype(np.uint8)


with ThreadPoolExecutor(6) as ex:
    out = np.stack(list(ex.map(paint, range(LAST))))
np.save(OUT + '.frames.npy', out)
print('оцветена площ по кадри:', [round(AREA[k] / 100) for k in range(0, LAST, 6)], 'най-голям скок:', round(max(abs(AREA[k] - AREA[k - 1]) for k in range(1, LAST)) / 100))

# --- време: 96 -> 110 кадъра, 66 с истинската скорост, 49 -> 64
A, B, N1, N3 = 96, 162, 110, 64
# minterpolate изяжда последните си кадри, затова получава 4 в повече; иначе картината застива за миг
slow = lambda k, n1: f"setpts=(PTS-STARTPTS)*{k:.6f},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none,tpad=stop=10:stop_mode=clone,trim=end_frame={n1},setpts=N/24/TB"
a = lambda i, x, y, n: (f"[1:a]atrim={x / 24:.4f}:{y / 24:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
                        + (f",atempo={(y - x) / n:.6f}" if n != y - x else '') + f",apad,atrim=0:{n / 24:.4f},afade=t=in:d=0.02,afade=t=out:st={n / 24 - .02:.4f}:d=0.02[a{i}]")
subprocess.run([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-i', SRC, '-filter_complex',
                f"[0:v]split=3[x][y][z];[x]trim=start_frame=0:end_frame={A + 4},{slow(N1 / (A - 1), N1)}[v1];[y]trim=start_frame={A}:end_frame={B},setpts=PTS-STARTPTS[v2];"
                f"[z]trim=start_frame={B}:end_frame={LAST},tpad=stop=4:stop_mode=clone,{slow((N3 - 1) / (LAST - B - 1), N3)}[v3];[v1][v2][v3]concat=n=3:v=1:a=0,format=yuv444p[v];"
                f"{a(1, 0, A, N1)};{a(2, A, B, B - A)};{a(3, B, LAST, N3)};[a1][a2][a3]concat=n=3:v=0:a=1[a]",
                '-map', '[v]', '-map', '[a]', '-r', '24', '-c:v', 'ffv1', '-c:a', 'pcm_s16le', OUT], input=out.tobytes(), check=True)
