"""Clip 31: the officer's fingers become one smooth rounded hand. The dark grooves between the fingers are closed (grey closing)
inside a soft area that follows the hand: on the wheel, on the way up and at the radio."""
import numpy as np
from scipy.ndimage import gaussian_filter, grey_closing

W, H = 640, 360
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# corners in a 3.2x crop that starts at (425, 210)
KEYS = {0: [(425, 350), (505, 340), (625, 385), (625, 480), (380, 480), (395, 420)],
        64: [(425, 350), (505, 340), (625, 385), (625, 480), (380, 480), (395, 420)],
        68: [(385, 385), (440, 380), (530, 440), (530, 480), (350, 480), (360, 430)],
        71: [(370, 390), (400, 370), (470, 400), (440, 480), (340, 480), (340, 430)],
        74: [(395, 325), (530, 310), (500, 400), (430, 475), (380, 450), (380, 380)],
        77: [(420, 215), (520, 150), (550, 230), (530, 320), (450, 330), (420, 270)],
        82: [(375, 125), (455, 15), (505, 60), (500, 180), (420, 210), (375, 165)],
        143: [(375, 125), (455, 15), (505, 60), (500, 180), (420, 210), (375, 165)]}


def area(n):
    ks = sorted(KEYS)
    a = max(k for k in ks if k <= n)
    b = min(k for k in ks if k >= n)
    t = 0 if a == b else (n - a) / (b - a)
    P = (np.array(KEYS[a]) * (1 - t) + np.array(KEYS[b]) * t) / 3.2 + (425, 210)
    m = np.zeros((H, W), bool)
    j = len(P) - 1
    for i in range(len(P)):
        (x1, y1), (x2, y2) = P[i], P[j]
        if y1 != y2:
            m ^= ((y1 > yy) != (y2 > yy)) & (xx < (x2 - x1) * (yy - y1) / (y2 - y1) + x1)
        j = i
    return np.clip(gaussian_filter(m.astype(np.float32), 2.0) * 1.3, 0, 1)


def disk(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r + 1


def smooth_hand(v, _=None, r=6):
    out = v.copy()
    k = disk(r)
    for n in range(0, 144):
        m = area(n)[..., None]
        y0, x0 = 190, 520
        f = v[n, y0:, x0:]
        f = np.pad(f, ((r, r), (r, r), (0, 0)), mode="edge")
        c = np.stack([grey_closing(f[..., q], footprint=k) for q in range(3)], -1)
        c = np.stack([gaussian_filter(c[..., q], 1.0) for q in range(3)], -1)[r:-r, r:-r]
        p = v[n, y0:, x0:]
        t = np.clip(gaussian_filter(np.clip((c - p).mean(-1) / 6, 0, 1), 1.2) * 1.5, 0, 1)[..., None]   # only the grooves, the edge stays sharp
        t = t * m[y0:, x0:]
        out[n, y0:, x0:] = p * (1 - t) + c * t
    return out
