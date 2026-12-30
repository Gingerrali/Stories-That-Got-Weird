# -*- coding: utf-8 -*-
"""Клип 27: стените на стаята стават охра като в целия филм (кадри 0–78 и 147–239), измислените букви над магазина се махат (79–146).
Дядо, лисицата, мебелите, движението и звукът остават както са дошли от Flow.
  python tools/day6-fixes/clip27_walls_sign.py [--preview]     вход clips/sources/chairs-five.mp4, изход clips/clip27.mp4"""
import subprocess, sys
import numpy as np, imageio_ffmpeg
from scipy import ndimage as nd
FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC, OUT = "clips/sources/chairs-five.mp4", "clips/clip27.mp4"
W, H, CUT1, CUT2, N = 640, 360, 79, 147, 240
raw = subprocess.run([FF, "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)[:N].astype(np.float32)
LUM = np.array([.299, .587, .114], np.float32)
yy, xx = np.mgrid[0:H, 0:W]


def box(x0, y0, x1, y1):
    return (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)


def poly(*pts):
    m = np.zeros((H, W), bool); n = len(pts)
    for k in range(n):
        (x0, y0), (x1, y1) = pts[k], pts[(k + 1) % n]
        if y0 != y1:
            m ^= ((yy >= y0) != (yy >= y1)) & (xx < (x1 - x0) * (yy - y0) / (y1 - y0) + x0)
    return m


def things(night):
    """предметите пред стената, очертани на ръка по средния кадър на двата кадъра в стаята"""
    if night:
        l = [box(51, 20, 58, 46), poly((64, 23), (68, 19), (80, 19), (81, 26), (85, 32), (85, 42), (81, 47), (65, 47), (61, 40), (61, 32)), box(83, 25, 97, 54), poly((40, 45), (85, 45), (98, 52), (98, 60), (77, 56), (66, 66), (58, 76), (53, 87), (44, 87), (44, 55), (40, 53)), box(75, 54, 86, 96)]
        r = [poly((593, 30), (599, 27), (617, 27), (627, 28), (627, 40), (616, 54), (597, 54), (591, 38)), box(622, 22, 640, 56), box(577, 54, 640, 65), poly((594, 64), (609, 64), (604, 92), (594, 92))]
        s = [poly((475, 107), (482, 111), (488, 106), (494, 101), (500, 106), (505, 111), (511, 108), (508, 116), (508, 133), (479, 133), (479, 120)), box(462, 132, 604, 215), box(519, 0, 552, 140), box(190, 211, 238, 270)]
    else:
        l = [box(47, 15, 54, 41), poly((60, 18), (64, 14), (78, 14), (79, 22), (83, 30), (82, 38), (78, 43), (60, 42), (56, 34), (57, 25)), box(80, 20, 93, 50), poly((36, 40), (82, 41), (94, 49), (94, 56), (72, 52), (60, 63), (52, 73), (50, 82), (41, 82), (41, 50), (36, 48)), box(71, 50, 83, 90)]
        r = [poly((597, 24), (603, 21), (624, 21), (634, 24), (634, 34), (624, 49), (602, 49), (596, 34)), box(628, 16, 640, 50), box(583, 49, 640, 60), poly((600, 58), (617, 58), (611, 88), (600, 88))]
        s = [poly((478, 104), (486, 108), (492, 103), (498, 98), (504, 103), (509, 108), (515, 104), (513, 113), (513, 130), (483, 130), (483, 117)), box(466, 129, 604, 215), box(522, 0, 552, 140), box(190, 204, 244, 270)]
    return np.logical_or.reduce(l + r + s)


def static_wall(night):
    """къде е стена, когато няма никого отпред"""
    p = PLATE[night]; y = p @ LUM; sat = p.max(2) - p.min(2)
    w = (y > 27) & (y < 135) & (sat < 42)
    w = nd.binary_opening(w, iterations=2)
    w = nd.binary_closing(w, iterations=2)
    w &= ~box(241, 10, 381, 152) & ~box(224 if not night else 226, 152, 395, 172) & ~box(216, 0, 400, 14) & (yy < 237)
    w &= ~box(0, 0, 35, 300) & ~box(60, 158, 100, 290) & ~things(night)                      # вратата и зеленият шкаф
    if night:
        w &= ~((xx > 376) & (yy > 191)) & ~box(447, 170, 526, 220) & ~box(580, 170, 640, 220) & ~box(511, 181, 608, 220) & ~box(226, 172, 280, 350) & ~box(274, 150, 352, 256)
        w |= box(240, 199, 278, 236) & (y > 58) & (sat < 27)                                 # между летвите на стола
    else:
        w &= ~box(256, 191, 640, 219) & ~box(282, 219, 640, 360) & ~box(344, 170, 424, 195) & ~box(336, 181, 443, 200) & ~box(451, 169, 534, 195) & ~box(503, 181, 608, 215)
        w |= poly((240, 173), (336, 173), (336, 192), (277, 192), (257, 207), (257, 236), (246, 236), (246, 205), (240, 205))   # между перваза и масата
    return w


def head(g, night):
    """главата е елипса: търси се мястото, където долният ляв ръб минава по най-силния контур"""
    an = np.deg2rad(np.arange(75, 215, 3)); best = (-1, 0, 0)
    cx0, cy0, rx, ry = (146, 109, 73, 74) if not night else (143, 112, 72, 74)
    for dx in range(-8, 26):
        for dy in range(-8, 16):
            s = g[np.clip((cy0 + dy + ry * np.sin(an)).astype(int), 0, H - 1), np.clip((cx0 + dx + rx * np.cos(an)).astype(int), 0, W - 1)].mean() - .06 * (abs(dx) + abs(dy))
            best = max(best, (s, dx, dy))
    return cx0 + best[1], cy0 + best[2], rx, ry


def figure(a, night, wy, wc):
    """силуетът на дядо и на лисицата: водосбор между сигурната фигура и сигурната стена"""
    s = nd.gaussian_filter(a, (.8, .8, 0)); y = s @ LUM
    g = np.sqrt(sum(nd.gaussian_gradient_magnitude(a[..., c], 1.0) ** 2 for c in range(3)))
    diff = (y - wy) / 10 + np.maximum((s[..., 2] - s[..., 0]) - wc, 0) / 9 * (xx < 212)          # по-светло или по-студено от стената
    zone = box(66, 26, 262, 352) & ~box(244, 10, 379, 152)
    core = zone & np.where(xx < 200, (diff > 2.4) & (y > 84), np.where((yy > 200) | (xx < 236) & (yy > 158), y > 98, y > 122))          # до прозореца стената е осветена, там фигурата е само ярко бялото
    if night:
        fx = box(196, 84, 400, 352)
        core |= fx & ((s[..., 0] - s[..., 2] > 52) & (y > 56) | (y > 104) & ((xx > 246) | (yy > 160)) & ~box(244, 10, 379, 152))
    core = nd.binary_opening(core, iterations=1)
    lab, n = nd.label(core)
    if n:
        core = np.isin(lab, 1 + np.flatnonzero(nd.sum(core, lab, range(1, n + 1)) > 60))
    cx, cy, rx, ry = head(g, night)
    r = np.hypot((xx - cx) / rx, (yy - cy) / ry)
    core |= (r < .93) & (yy > cy - 20)
    core &= ~((r > 1.05) & (yy > cy - 12) & (yy < cy + ry * .72) & (xx < cx))       # вляво от главата няма нищо негово
    near = nd.binary_dilation(core, iterations=9) & ~((xx > 214) & (yy < 215) & ~nd.binary_dilation(core, iterations=4))
    m = np.zeros((H, W), np.int16); m[core] = 1; m[~near] = 2
    m[(r > 1.06) & (yy > cy - 12) & (yy < cy + ry * .72) & (xx < cx)] = 2
    f = nd.watershed_ift(np.clip(g * 3, 0, 255).astype(np.uint8), m, structure=np.ones((3, 3))) == 1
    return nd.binary_fill_holes(nd.binary_closing(f, iterations=2))


def around(night):
    """яркостта и топлината на самата стена зад фигурата, взети от стената наоколо"""
    p = PLATE[night]; clean = static_wall(night) & ~nd.binary_dilation(box(66, 26, 236, 352) | (box(236, 84, 400, 352) if night else box(0, 0, 0, 0)), iterations=4)
    d = nd.gaussian_filter(clean.astype(np.float32), 38) + 1e-5
    return nd.gaussian_filter((p @ LUM) * clean, 38) / d, nd.gaussian_filter((p[..., 2] - p[..., 0]) * clean, 38) / d


HUE = {False: np.array([1.24, .97, .60], np.float32), True: np.array([1.36, .94, .47], np.float32)}
GAIN = {False: 1.22, True: 1.16}


def one(i):
    return figure(v[i], i >= CUT2, *AROUND[i >= CUT2])


def paint_walls(idx, night, figs):
    w = static_wall(night)
    behind = box(72, 24, 244, 158) & ~box(244, 10, 379, 152) & ~things(night) & (xx > 84) | (box(100, 158, 222, 206))
    w = nd.binary_closing(w, iterations=2) & w | behind & (figs.max(0) > 0)
    soft = nd.gaussian_filter(w.astype(np.float32), 1.0)
    hue = HUE[night] / (HUE[night] @ LUM)
    for k, i in enumerate(idx):
        a = v[i]; y = (a @ LUM)[..., None]
        fk = nd.gaussian_filter(np.maximum(figs[k], nd.binary_dilation(figs[k] > .5, iterations=1) * .22), .6)
        al = (soft * (1 - np.clip(fk, 0, 1)) * .88)[..., None]
        v[i] = a * (1 - al) + y * hue * GAIN[night] * al


# дъската с измислените букви: горен и долен ръб (x0, y0, x1, y1) в четири кадъра, между тях се мени плавно
KEYS = {79: ((-6, 20, 84, 64), (-6, 45, 84, 85)), 95: ((2, 26, 94, 70), (2, 51, 94, 89)), 112: ((19, 35, 102, 77), (19, 59, 102, 93)), 146: ((51, 51, 121, 84), (51, 74, 121, 101))}


def sign():
    ks = sorted(KEYS); rng = np.random.default_rng(27)
    for i in range(CUT1, CUT2):
        top, bot = ([np.interp(i, ks, [KEYS[k][s][j] for k in ks]) for j in range(4)] for s in (0, 1))
        ln = lambda q: q[1] + (q[3] - q[1]) * (xx - q[0]) / (q[2] - q[0])
        a = v[i]; y = a @ LUM
        m = (xx >= top[0]) & (xx <= top[2]) & (yy >= ln(top)) & (yy <= ln(bot))
        A = np.stack([np.ones(m.sum()), xx[m] / 100, yy[m] / 100], 1); px = a[m]; ok = y[m] < np.percentile(y[m], 55)
        for _ in range(8):                                                     # цветът на боята: равнина само по чистите места
            c = np.linalg.lstsq(A[ok], px[ok], rcond=None)[0]; d = (px - A @ c) @ LUM; ok = np.abs(d) < 5
        paint = np.zeros_like(a); paint[m] = A @ c
        letters = m & (y > (paint @ LUM) + np.where(xx < top[0] + 7, 16, 5))          # до фенера само явно светлото
        letters = nd.binary_dilation(letters, iterations=2) & m
        al = np.maximum(nd.gaussian_filter(letters.astype(np.float32), .8) * m, nd.binary_erosion(letters))[..., None]
        v[i] = a * (1 - al) + (paint + rng.normal(0, .8, (H, W, 1))) * al


PLATE = {False: np.median(v[:CUT1:3], axis=0), True: np.median(v[CUT2::3], axis=0)}
AROUND = {n: around(n) for n in (False, True)}
if __name__ == "__main__":
    from multiprocessing import get_context
    show = "--preview" in sys.argv
    pick = [0, 34, 66, 84, 112, 144, 152, 190, 236]
    with get_context("fork").Pool(4) as pool:
        for night, rng in ((False, range(0, CUT1)), (True, range(CUT2, N))):
            idx = [i for i in rng if i in pick] if show else list(rng)
            figs = np.stack(pool.map(one, idx)).astype(np.float32)
            if not show:
                figs = np.maximum(figs, nd.median_filter(figs, size=(5, 1, 1)))          # бързата ръка не бива да се губи
            paint_walls(idx, night, figs)
    sign()
    out = np.clip(v + .5, 0, 255).astype(np.uint8)
    if show:
        g = np.vstack([np.hstack([out[j] for j in pick[r:r + 3]]) for r in (0, 3, 6)])
        subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W * 3}x{H * 3}", "-i", "-", "-frames:v", "1", sys.argv[sys.argv.index("--preview") + 1]], input=g.tobytes(), check=True)
    else:
        subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", SRC, "-map", "0:v", "-map", "1:a", "-t", "10",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT], input=out.tobytes(), check=True)
        print("записано", OUT)
