"""Clip 35: Marco's half-closed eyes with a lid line become open ovals; the grooves between his fingers at the paper are closed.
The sound is copied. Usage: python clip35_fix.py SRC DST"""
import subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter, grey_closing, label
from clip32_fix import load, disk, FF, W, H
from clip34_fix import fill, patch, oval, X, Y

CUT, FIRST, N = 83, 25, 240
WIDE = ((4.5, 6.6), (6.5, 6.6))            # half width and half height: the eye on screen left, on screen right
NEAR = ((11.3, 11.4), (7.4, 10.8))

# the two hands in a 2.667x crop that starts at (320, 225)
L = {83: [(215, 190), (340, 215), (370, 290), (345, 345), (285, 335), (215, 265)],
     196: [(225, 200), (340, 225), (365, 290), (345, 340), (285, 325), (225, 260)],
     204: [(230, 205), (330, 215), (360, 290), (340, 335), (290, 330), (230, 270)],
     208: [(235, 190), (355, 170), (390, 230), (375, 290), (345, 325), (250, 290)],
     212: [(235, 150), (350, 120), (400, 180), (400, 250), (370, 290), (255, 260)],
     216: [(235, 130), (350, 95), (415, 150), (415, 220), (385, 265), (255, 240)],
     220: [(260, 120), (350, 85), (415, 130), (410, 200), (385, 245), (270, 235)],
     224: [(265, 110), (350, 75), (410, 95), (405, 160), (390, 215), (275, 215)],
     228: [(270, 100), (345, 75), (400, 90), (405, 150), (385, 205), (275, 205)],
     239: [(270, 100), (345, 75), (400, 90), (405, 150), (385, 205), (275, 205)]}
R = {83: [(500, 165), (610, 165), (610, 250), (570, 315), (495, 305)],
     196: [(505, 180), (595, 180), (595, 240), (560, 305), (505, 295)],
     204: [(500, 175), (590, 175), (590, 235), (550, 295), (490, 290)],
     208: [(470, 160), (565, 150), (570, 215), (525, 275), (465, 265)],
     212: [(445, 125), (545, 115), (550, 190), (510, 250), (440, 245)],
     216: [(420, 90), (520, 85), (525, 165), (500, 220), (415, 215)],
     220: [(400, 70), (500, 65), (512, 140), (485, 205), (405, 200)],
     224: [(395, 65), (495, 65), (508, 135), (480, 200), (395, 200)],
     239: [(395, 65), (495, 65), (508, 135), (480, 200), (395, 200)]}


def area(keys, n):
    ks = sorted(keys)
    a, b = max(k for k in ks if k <= n), min(k for k in ks if k >= n)
    t = 0 if a == b else (n - a) / (b - a)
    P = (np.array(keys[a]) * (1 - t) + np.array(keys[b]) * t) / 2.667 + (320, 225)
    m = np.zeros((H, W), bool)
    for i in range(len(P)):
        (x1, y1), (x2, y2) = P[i], P[i - 1]
        if y1 != y2:
            m ^= ((y1 > Y) != (y2 > Y)) & (X < (x2 - x1) * (Y - y1) / (y2 - y1) + x1)
    return np.clip(gaussian_filter(m.astype(np.float32), 1.5) * 1.3, 0, 1)


def hands(f, n, r=5):
    m = np.maximum(area(L, n), area(R, n))[225:, 320:, None]
    p = f[225:, 320:]
    q = np.pad(p, ((r, r), (r, r), (0, 0)), mode="edge")
    c = np.stack([gaussian_filter(grey_closing(q[..., j], footprint=disk(r)), 1.0) for j in range(3)], -1)[r:-r, r:-r]
    t = np.clip(gaussian_filter(np.clip((c - p).mean(-1) / 6, 0, 1), 1.0) * 1.5, 0, 1)[..., None] * m
    f[225:, 320:] = p * (1 - t) + c * t


def eyes(f, wide, last):
    """Dark blobs of Marco's two eyes as (x of the lower half, bottom)."""
    lab, k = label(f.mean(-1) < (100 if wide else 115))
    r = [None, None]
    for i in range(1, k + 1):
        yy, xx = np.nonzero(lab == i)
        h, w = np.ptp(yy) + 1, np.ptp(xx) + 1
        if h < (9 if wide else 15) or w > 26 or not 100 < yy.mean() < 160 or len(yy) < 35:
            continue
        low = yy > yy.max() - h // 2
        q = ((xx[low].min() + xx[low].max()) / 2, yy.max())
        for s in (0, 1):
            if abs(q[0] - last[s][0]) < 9 and abs(q[1] - last[s][1]) < 12:
                r[s] = q
    return r


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    v = load(src).copy()
    for a, b, last, wide, size in ((20, CUT, [(376.5, 131), (434.5, 130)], True, WIDE), (CUT, N, [(394, 134), (486.5, 139)], False, NEAR)):
        T, gap = {}, [0, 0]
        for n in range(a, b):
            if wide and 26 <= n < 34:                            # the blink during the turn: straight between the two poses
                T[n] = [None, None]
                last = [(356, 136), (413.5, 136)]
                continue
            T[n] = eyes(v[n], wide, last)
            last = [T[n][s] or last[s] for s in (0, 1)]
        miss = [n for n in T if None in T[n]]
        print("wide" if wide else "close", "frames without an eye", miss)
        P = [fill({n: T[n][s] for n in T}, a, b) for s in (0, 1)]
        ink = [np.median(np.concatenate([v[n][int(P[s][n][1]) - 7:int(P[s][n][1]) - 2, int(P[s][n][0]) - 2:int(P[s][n][0]) + 3].reshape(-1, 3) for n in range(max(a, 40), b, 12)]), 0) for s in (0, 1)]
        ink = [np.minimum(*ink) - (0 if wide else 2)] * 2        # both eyes the same dark colour
        print("ink", ink[0])
        for n in range(max(a, FIRST), b):
            f = v[n]
            for s in (0, 1):
                (x, y), (rx, ry) = P[s][n], size[s]
                if wide and n < 34:                              # the head turns: the eyes change their width
                    rx = np.interp(n, (25, 34), ((6.2, 4.4)[s], size[s][0]))
                cy = y + 0.5 - ry
                f = patch(f, x, cy, rx, ry, 9 if wide else 18, ((3, 5), (5, 6))[s] if wide else ((9, 10), (9, 7))[s], low=4, fade=6 if wide else 8, floor=0.96 if wide and s == 0 and n >= 30 else 0)
                oval(f, x, cy, rx, ry, ink[s], tilt=0.0)
                k = np.exp(-(((X - x + 0.25 * rx) / (0.45 * rx)) ** 2 + ((Y - cy + 0.45 * ry) / (0.35 * ry)) ** 2))[..., None]
                f += 26 * k                                      # the soft light all eyes have in this scene
            v[n] = f
    for n in range(CUT, N):
        hands(v[n], n)
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "640x360", "-r", "24", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", "10", dst], stdin=subprocess.PIPE)
    p.stdin.write(np.clip(v[:N], 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
