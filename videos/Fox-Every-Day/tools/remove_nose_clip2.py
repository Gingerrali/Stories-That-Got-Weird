# -*- coding: utf-8 -*-
"""Маха малкия нос на баба на вратата (клип 2, кадри 156-239 от „Grandpa and child in snow“).

Пускане: ~/.stories-tools/venv/bin/python remove_nose_clip2.py <вход.mp4> <изход.mkv> [лист.jpg]
Изходът е само кадрите 156-239, без загуба (ffv1), без звук. Сменя се само малкото петно върху носа:
носът и двете стъкла се следят по образец, цветът идва от светлата кожа около петното (бузи и чело, без сянката на гънките),
изглажда се във времето, за да не трепти, а очилата, очите и устата не се пипат.
"""
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates, percentile_filter, zoom

FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC, OUT = sys.argv[1], sys.argv[2]
W, H, F0, F1, Z = 640, 360, 156, 240, 2
X0, Y0, CW, CH = 360, 40, 170, 150  # парчето с главата
# център на носа в пълния кадър, през 6 кадъра (на око), после се доизкусурява по образец
KEY = {156: (421, 135), 162: (421, 135), 168: (418.4, 143.5), 174: (412.5, 145), 180: (405.5, 141), 186: (403.6, 143.8), 192: (403.4, 143.8),
       198: (403.2, 145), 204: (403.6, 143.8), 210: (401.8, 138.3), 216: (400.7, 142.7), 222: (398, 145.7), 228: (397.3, 143), 234: (395.8, 143), 239: (395.8, 143)}

raw = subprocess.run([FF, '-v', 'error', '-i', SRC, '-vf', f"select='between(n,{F0},{F1 - 1})'", '-fps_mode', 'passthrough', '-f', 'rawvideo',
                      '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
A = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy()
N = len(A)
assert N == F1 - F0, N
ks = sorted(KEY)
cx = np.interp(np.arange(F0, F1), ks, [KEY[k][0] for k in ks])
cy = np.interp(np.arange(F0, F1), ks, [KEY[k][1] for k in ks])

# увеличени парчета
C = np.stack([zoom(A[i, Y0:Y0 + CH, X0:X0 + CW].astype(np.float32), (Z, Z, 1), order=3, mode='nearest', grid_mode=True) for i in range(N)])
L = np.stack([gaussian_filter(C[i].mean(2), 1) for i in range(N)])


def track(x, y, R, S=7, rounds=3):
    """Доизкусурява центровете: образецът е средната картинка, търси се в +-S увеличени пиксела."""
    def patch(i, a, b):
        a, b = int(round(a)), int(round(b))
        ya, xa = np.clip(np.arange(b - R, b + R + 1), 0, CH * Z - 1), np.clip(np.arange(a - R, a + R + 1), 0, CW * Z - 1)
        q = L[i][ya[:, None], xa]
        q = q - q.mean()
        return q / (np.sqrt((q ** 2).sum()) + 1e-6)
    for _ in range(rounds):
        t = np.mean([patch(i, x[i], y[i]) for i in range(N)], 0)
        nx, ny = x.copy(), y.copy()
        for i in range(N):
            b = max((float((patch(i, x[i] + dx, y[i] + dy) * t).sum()), dx, dy) for dx in range(-S, S + 1) for dy in range(-S, S + 1))
            nx[i], ny[i] = x[i] + b[1], y[i] + b[2]
        x, y = gaussian_filter1d(nx, .8, mode='nearest'), gaussian_filter1d(ny, .8, mode='nearest')
    return x, y


px, py = track((cx - X0 + .5) * Z, (cy - Y0 + .5) * Z, 23)
# стъклата на очилата: отместване от носа (през първите кадри главата се накланя), после по образец
k = np.clip(np.arange(N) / 14., 0, 1)
gx, gy = track(px + 41 - 3 * k, py - 20 - 8 * k, 30, 5)
hx, hy = track(px - 43 + k, py - 23 + 8 * k, 28, 5)
RG, RL = 27.5, 26.5

yy, xx = np.mgrid[0:CH * Z, 0:CW * Z].astype(np.float32)
RX, RY, DY = 30, 25, 1
M = 44  # половината на квадрата около носа, в който се пази запълването
vv, uu = np.mgrid[-M:M + 1, -M:M + 1].astype(np.float32)
fills = np.zeros((N, 2 * M + 1, 2 * M + 1, 3), np.float32)


def radius(i):
    return np.sqrt(((xx - px[i]) / RX) ** 2 + ((yy - py[i] - DY) / RY) ** 2)


def nc(im, w, sg):
    d = gaussian_filter(w, sg) + 1e-7
    return np.stack([gaussian_filter(im[..., c] * w, sg) / d for c in range(3)], -1), d


for i in range(N):
    r, l = radius(i), L[i]
    base = percentile_filter(l[::2, ::2], 60, size=11).repeat(2, 0).repeat(2, 1)
    good = (r > 1.02) & (r < 2.1) & (l > base - 5) & (l < base + 7) & (l > 135)
    w = good * np.exp(-((r - 1) / .45) ** 2)
    a, da = nc(C[i], w, 8)
    b, _ = nc(C[i], w, 17)
    t = np.clip(da / .02, 0, 1)[..., None]
    f = a * t + b * (1 - t)
    for c in range(3):
        fills[i, ..., c] = map_coordinates(gaussian_filter(f[..., c], 3.5), [vv + py[i], uu + px[i]], order=1, mode='nearest')
fills = gaussian_filter1d(fills, 2.0, axis=0, mode='nearest')

for i in range(N):
    r = radius(i)
    fill = np.stack([map_coordinates(fills[i, ..., c], [yy - py[i] + M, xx - px[i] + M], order=1, mode='nearest') for c in range(3)], -1)
    w = np.clip((1.12 - r) / .35, 0, 1)
    w = w * w * (3 - 2 * w)
    dark = np.clip((np.where(yy - py[i] < 20, 75, 120) - L[i]) / 25, 0, 1)  # над устата сянката на носа не се пази
    w = w * (1 - np.clip(gaussian_filter(dark, 1.25) * 1.6, 0, 1))
    w = w * np.clip((np.hypot(xx - gx[i], yy - gy[i]) - RG) / 2, 0, 1) * np.clip((np.hypot(xx - hx[i], yy - hy[i]) - RL) / 2, 0, 1)
    w = w[..., None]
    fix = C[i] * (1 - w) + fill * w
    small = fix.reshape(CH, Z, CW, Z, 3).mean((1, 3))
    ws = w.reshape(CH, Z, CW, Z).mean((1, 3))
    dst = A[i, Y0:Y0 + CH, X0:X0 + CW]
    dst[ws > .002] = np.clip(np.round(small[ws > .002]), 0, 255).astype(np.uint8)

p = subprocess.run([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-c:v', 'ffv1',
                    '-pix_fmt', 'yuv444p', OUT], input=A.tobytes(), check=True)
print('кадри', N, 'център от', (round(px[0] / Z + X0, 1), round(py[0] / Z + Y0, 1)), 'до', (round(px[-1] / Z + X0, 1), round(py[-1] / Z + Y0, 1)),
      'най-голямо местене за кадър', round(float(np.hypot(np.diff(px), np.diff(py)).max() / Z), 2), 'px')
if len(sys.argv) > 3:
    subprocess.run([FF, '-y', '-v', 'error', '-i', OUT, '-vf', f"select='not(mod(n,6))',crop={CW}:{CH}:{X0}:{Y0},scale=460:-2:flags=lanczos,tile=4x4",
                    '-frames:v', '1', '-fps_mode', 'passthrough', '-q:v', '2', sys.argv[3]], check=True)
    # средните стъкла и нос, за проверка на следенето
    print('стъкла спрямо носа, първи и последен кадър:', [(round(float(a[j] - px[j]) / Z, 1), round(float(b[j] - py[j]) / Z, 1)) for j in (0, N - 1) for a, b in ((gx, gy), (hx, hy))])
