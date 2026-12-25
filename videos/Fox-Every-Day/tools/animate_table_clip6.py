# -*- coding: utf-8 -*-
"""Масата за петима (клип 6) без Flow: раздвижва frames/clip6-start.jpg на компютъра, 0 кредита.
   python animate_table_clip6.py <изход.mp4> voice=<само дядо.wav> [sound=<целият звук.wav>] [frames=0,48,90]  (проба: само тези кадри)
   0.0-3.05 цялата маса, дядо слага лъжицата и слуша; 3.05-6.05 отблизо, отговаря; 6.05-10 чиниите се прибират една по една, остава само неговата.
   Координатите са в пиксели на кадъра 1280x720."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import imageio_ffmpeg, numpy as np
from scipy.ndimage import binary_dilation, gaussian_filter, map_coordinates
FF = imageio_ffmpeg.get_ffmpeg_exe(); SRC = Path(__file__).resolve().parent.parent / 'frames/clip6-start.jpg'
W, H, K, FPS, N = 1280, 720, 2, 24, 240
ARG = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a); OUT = sys.argv[1]
def ss(a, b, t): t = np.clip((t - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def bump(t, c, s): return np.exp(-((t - c) / s) ** 2)
IM = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', str(SRC), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout, np.uint8).reshape(H, W, 3).astype(np.float32)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)

# --- масата: чисто платно под чиниите и приборите
def ellipse(cx, cy, rx, ry, soft=.8): return np.clip((1 - np.hypot((X - cx) / rx, (Y - cy) / ry)) * min(rx, ry) / soft + .5, 0, 1)
def box(x0, y0, x1, y1): return ((X > x0) & (X < x1) & (Y > y0) & (Y < y1)).astype(np.float32)
# чиния, прибори и сянка; откъде се взима нишката на плата (отместване)
SETS = {
 'far_l': ([ellipse(441, 466, 86, 32), box(352, 472, 500, 504), box(478, 434, 520, 456)], (150, 14)),
 'far_r': ([ellipse(840, 466, 86, 32), box(780, 472, 932, 504), box(758, 434, 806, 456)], (-190, 14)),
 'near_l': ([ellipse(370, 560, 116, 52), box(240, 574, 444, 624), box(414, 504, 484, 536)], (248, 0)),
 'near_r': ([ellipse(912, 560, 116, 52), box(840, 574, 1048, 624), box(802, 502, 902, 536)], (-290, 0))}
EDGE_Y = [417, 460, 500, 550, 678]; LEFT = np.interp(Y, EDGE_Y, [380, 352, 308, 255, 110]); RIGHT = np.interp(Y, [417, 450, 490, 530, 565, 678], [890, 925, 952, 1000, 1036, 1165])
inside = lambda px: (Y > 417 + px) & (Y < 676 - px) & (X > LEFT + px) & (X < RIGHT - px) & ~((X > 742) & (Y < 439))  # платът, без слушалката и столовете
MASK = {k: (np.max(m, 0) > .02) & inside(5) for k, (m, _) in SETS.items()}
OWN = ellipse(645, 428, 64, 20) > 0  # чинията на дядо не участва в запълването
CLOTH = inside(9) & ~OWN & ~((X < 590) & (X > 540) & (Y < 446))
HOLES = np.any(list(MASK.values()), 0)
def smooth(img, ok, sizes=((5, 1.), (14, .03), (34, .0006), (80, 1e-6))):
    num, den = 0, 1e-12
    for s, w in sizes:
        num = num + w * np.stack([gaussian_filter(img[..., q] * ok, s) for q in range(3)], -1); den = den + w * gaussian_filter(ok.astype(np.float32), s)[..., None]
    return num / den
CLEAN = IM.copy(); low = smooth(IM, (CLOTH & ~HOLES).astype(np.float32)); own_low = smooth(IM, (CLOTH & ~HOLES).astype(np.float32), ((5, 1.), (14, .001)))
detail = np.where((CLOTH & ~HOLES)[..., None], IM - own_low, 0)
for k, (_, (sx, sy)) in SETS.items():
    a = gaussian_filter(binary_dilation(MASK[k], iterations=2).astype(np.float32), 1.6)[..., None]
    d = np.roll(detail, (-sy, -sx), (0, 1)); CLEAN = CLEAN * (1 - a) + (low + d) * a
# чинията от далечния ляв ъгъл, която се трупа на купчина
PL = ellipse(442.5, 461.9, 68.6, 17.7, .9)
def without(gone):
    im = IM.copy()
    for k in gone:
        a = gaussian_filter(binary_dilation(MASK[k], iterations=2).astype(np.float32), 1.6)[..., None]; im = im * (1 - a) + CLEAN * a
    if gone:  # приборите до купчината също са прибрани, чинията си остава
        a = gaussian_filter(binary_dilation(MASK['far_l'], iterations=2).astype(np.float32), 1.6)[..., None]; im = im * (1 - a) + CLEAN * a
        im *= 1 - (.45 * gaussian_filter(ellipse(444, 468, 70, 18), 4))[..., None]
        for n in range(len(gone) + 1):
            if n: im *= 1 - (.55 * PLATE_SHADOW(n) * np.roll(PL, -6 * (n - 1), 0))[..., None]
            a = np.roll(PL, -6 * n, 0)[..., None]; im = im * (1 - a) + np.roll(IM, -6 * n, 0) * a
    return im
def PLATE_SHADOW(n): return gaussian_filter(np.roll(PL, -6 * n + 3, 0), 1.2)
STATES = [without(()), without(('near_r',)), without(('near_r', 'near_l')), without(('near_r', 'near_l', 'far_r'))]
SWAP = (6.50, 7.26, 8.02)  # тук звъннят чиниите в sound_table_clip6.py

# --- лицето
def up(im): return np.stack([np.clip(map_coordinates(im[..., q], np.mgrid[0:H * K, 0:W * K].astype(np.float32) / K - .5 + .5 / K, order=1, mode='nearest'), 0, 255) for q in range(3)], -1)
RX, RY = slice(500 * K, 800 * K), slice(120 * K, 460 * K)  # лицето и тялото се смятат само тук
xx, yy = (np.mgrid[0:H * K, 0:W * K][::-1].astype(np.float32) + .5) / K - .5
EYES = [(592.9, 287.9, 9.8, 7.4), (689.4, 291.7, 9.8, 7.4)]; BROWS = [(590, 267, 20, 6), (695, 270, 20, 6)]; MOUTH = (641.8, 332.6, 17.5)
def eye(im, cx, cy, hw, hh):
    P = 14; sl = (slice(int((cy - hh - 8) * K), int((cy + hh + 8) * K)), slice(int((cx - hw - 8) * K), int((cx + hw + 8) * K)))
    g = im[sl]; lum = g.mean(2); x, y = xx[sl], yy[sl]
    d = (lum < 105) & (abs(x - cx) < hw + 2.5) & (abs(y - cy) < hh + 2.5); m = binary_dilation(d, iterations=4); ok = (~m).astype(np.float32); num = den = 0
    for sg, wt in ((4, 1), (10, .03), (22, .001)):
        num = num + wt * np.stack([gaussian_filter(g[..., q] * ok, sg) for q in range(3)], -1); den = den + wt * gaussian_filter(ok, sg)[..., None]
    mk = np.maximum(gaussian_filter(m.astype(np.float32), 1.2), m)[..., None]; r, c = np.where(d)
    return sl, g * (1 - mk) + num / den * mk, y[r.min(), 0], y[r.max(), 0], x, y, np.clip(1 - ((x - cx) / (hw + 2)) ** 2, 0, 1) ** .5, mk
def talk():
    if 'voice' not in ARG: return np.zeros(N)
    w = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', ARG['voice'], '-vn', '-ac', '1', '-ar', '24000', '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32)
    e = np.array([np.sqrt((w[max(0, i * 1000 - 300):i * 1000 + 1300] ** 2).mean()) for i in range(N)]); e = np.clip(e / np.percentile(e[e > e.max() * .06], 85), 0, 1.15) ** .75
    e = np.convolve(np.pad(e, 1), [.22, .56, .22], 'valid') * .9; e[e < .05] = 0; return np.minimum(e, 1)
TALK = talk(); BIG = [up(s) for s in STATES]; EY = [eye(BIG[0], *e) for e in EYES]
rng = np.random.default_rng(3); FL = rng.random((48, 4))  # снегът зад прозореца
wm = ((IM[..., 2] > IM[..., 0] + 14) & (X > 772) & (X < 888) & (Y > 114) & (Y < 288)).astype(np.float32); WIN = gaussian_filter(wm, .8)
FIRE = gaussian_filter((((IM[..., 0] > IM[..., 2] + 45) & (X > 1088) & (X < 1118) & (Y > 380) & (Y < 440))).astype(np.float32), 1.5)
LID = lambda t: min(1.0, max(bump(t, 1.15, .07), bump(t, 2.95, .07), bump(t, 4.15, .07), bump(t, 5.42, .07), bump(t, 6.75, .08), .42 * ss(8.3, 9.2, t), bump(t, 9.35, .13)) * 1.12)
GAZE = lambda t: 2.6 * ss(.85, 1.15, t) - 1.2 * ss(3.3, 3.6, t) - .9 * ss(5.6, 6.2, t) - 3.0 * ss(6.6, 7.0, t) + 2.5 * ss(8.0, 8.8, t)
DOWN = lambda t: -.4 * ss(3.4, 3.8, t) + .4 * ss(5.3, 5.8, t) + 1.6 * ss(8.0, 9.0, t)
BROW = lambda t: 1.6 * ss(1.0, 1.4, t) - .8 * ss(2.4, 2.9, t) + 1.3 * ss(3.35, 3.7, t) - 2.1 * ss(5.1, 6.1, t) - .8 * ss(8.0, 9.0, t)
NOD = lambda t: 2.6 * bump(t, 3.25, .13) + 1.7 * bump(t, 3.62, .13) + 1.3 * bump(t, 4.75, .2) + 4.2 * ss(7.8, 9.3, t)
TILT = lambda t: 1.5 * ss(.8, 1.5, t) - 1.0 * ss(3.1, 3.5, t) - .5 * ss(5.6, 6.6, t) + .15 * np.sin(2 * np.pi * t / 3.1)
SAD = lambda t: -.5 * ss(3.3, 3.7, t) + 2.9 * ss(5.15, 6.2, t) + .5 * ss(8, 9, t)
def camera(t):
    if t < 3.1: return 640, 372, 1.0 + .035 * t / 3.1
    if t < 5.6: return 662, 300, 2.05 + .10 * (t - 3.1) / 2.5
    return 640 + 6 * ss(7.6, 10.4, t), 360 - 12 * ss(7.6, 10.4, t), 1.02 + .03 * (t - 5.6) / 4.4 + .27 * ss(7.6, 10.6, t)
OW, OH = 1280, 720
CLOCK = ([0, 3.05, 6.05, 10], [0, 3.1, 5.6, 10])  # истинската реплика на дядо е по-дълга от временната: часовникът на сцената се разтяга, без да се пренаписва
def frame(i):
    r_t = i / FPS; t = float(np.interp(r_t, *CLOCK)); n = sum(r_t >= s - .15 for s in SWAP); im = BIG[n].copy()
    if n: a = float(ss(SWAP[n - 1] - .15, SWAP[n - 1] + .15, r_t)); im = BIG[n - 1] * (1 - a) + im * a
    c = LID(t)
    if c > .02:
        for sl, p, tp, bt, x, y, ed, mk in EY:
            lid = tp - 1.5 + c * (bt - tp + 3.2); a = np.clip((lid - y) / .7 + .5, 0, 1)[..., None] * mk
            im[sl] = im[sl] * (1 - a) + p * (1 - .10 * np.exp(-((lid - y) / 1.6) ** 2))[..., None] * a
            ln = (.8 * np.clip((c - .6) / .35, 0, 1) * ed * np.exp(-((y - bt + .3 - 1.2 * ed) / .62) ** 2))[..., None] * mk; im[sl] = im[sl] * (1 - ln) + 42 * ln
    o = float(TALK[i]); mx, my, mw = MOUTH
    if o > .03:
        sl = (slice(300 * K, 370 * K), slice(600 * K, 684 * K)); x, y = xx[sl], yy[sl]; w = mw - 2.2 * o; u = (x - mx) / w; k = np.clip(1 - u * u, 0, 1)
        top = my - 1.6 * u * u - .8; bot = top + 1.6 + (1.2 + o * 8.2) * k ** .7
        a = (np.clip((y - top) * 1.6 + .5, 0, 1) * np.clip((bot - y) * 1.6 + .5, 0, 1) * np.clip(k * 7, 0, 1))[..., None]
        im[sl] = im[sl] * (1 - a) + (np.array([40, 33, 32], np.float32) + np.clip((y - bot + 2.5) / 2.5, 0, 1)[..., None] * 14) * a
    gy, gx = np.mgrid[0:OH, 0:OW].astype(np.float32); cx, cy, z = camera(t)
    cx, cy = np.clip(cx, W / 2 / z, W - W / 2 / z), np.clip(cy, H / 2 / z, H - H / 2 / z)
    px, py = cx + (gx + .5 - OW / 2) / z * W / OW, cy + (gy + .5 - OH / 2) / z * H / OH
    head = (1 - ss(1.0, 1.32, np.hypot((px - 640.5) / 99, (py - 256) / 109))) * (1 - ss(352, 376, py)); ang = np.deg2rad(TILT(t)); nod = NOD(t)
    face = np.exp(-((px - 641) / 62) ** 4 - ((py - 298) / 52) ** 4)
    dx, dy = -ang * (py - 366) * head, (ang * (px - 641) + .5 * nod) * head + .8 * nod * face
    for ex, ey, hw, hh in EYES: g = np.exp(-((px - ex) / 15) ** 4 - ((py - ey) / 11) ** 4); dx += GAZE(t) * g; dy += DOWN(t) * g
    for bx, by, sx, sy in BROWS: dy -= BROW(t) * np.exp(-((px - bx) / sx) ** 2 - ((py - by) / sy) ** 2)
    for q in (-1, 1): dy += SAD(t) * np.exp(-((px - mx - q * 18) / 7) ** 2 - ((py - my + 2) / 6) ** 2)
    dy += 1.6 * o * np.exp(-((px - mx) / 24) ** 2 - ((py - my - 17) / 11) ** 2)
    body = ss(350, 366, py) * (1 - ss(392, 410, py)) * (1 - ss(60, 78, abs(px - 640))); dy -= body * .55 * np.sin(2 * np.pi * (t + .3) / 3.2)
    dx -= 7 * (1 - ss(0, .62, t)) * np.exp(-((px - 563) / 21) ** 4 - ((py - 418) / 27) ** 4)
    sx, sy = px - dx, py - dy; co = [(sy + .5) * K - .5, (sx + .5) * K - .5]
    r = np.stack([map_coordinates(im[..., q], co, order=1, mode='nearest') for q in range(3)], -1)
    w = map_coordinates(WIN, [py, px], order=1); s = np.zeros((OH, OW), np.float32)
    for a, b, v, e in FL:  # снежинки
        fx, fy = 768 + 124 * ((a + .012 * t + .01 * np.sin(t * 1.3 + e * 6)) % 1), 110 + 184 * ((b + t * (.055 + .05 * v)) % 1); X0, Y0 = (fx - cx) * z * OW / W + OW / 2, (fy - cy) * z * OH / H + OH / 2; rad = (.7 + .7 * e) * z
        if -9 < X0 < OW + 9 and -9 < Y0 < OH + 9:
            q = (slice(max(0, int(Y0 - 4 * rad)), max(0, int(Y0 + 4 * rad) + 1)), slice(max(0, int(X0 - 4 * rad)), max(0, int(X0 + 4 * rad) + 1))); s[q] += (.30 + .3 * v) * np.exp(-((gx[q] - X0) ** 2 + (gy[q] - Y0) ** 2) / rad ** 2 / 1.4)
    r += (np.clip(s, 0, .7) * w)[..., None] * (np.array([205, 220, 240], np.float32) - r)
    fl = .10 * np.sin(t * 9.1) + .07 * np.sin(t * 15.7 + 1) + .05 * np.sin(t * 23.3 + 2); r *= 1 + (fl * map_coordinates(FIRE, [py, px], order=1))[..., None]
    return r.clip(0, 255).astype(np.uint8).tobytes()
if __name__ == '__main__':
    if 'states' in ARG:  # проба: само масата
        subprocess.run([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '1', '-i', '-', '-vf', 'crop=1100:300:90:400,tile=1x4', '-frames:v', '1', ARG['states']],
                       input=b''.join(s.clip(0, 255).astype(np.uint8).tobytes() for s in [CLEAN] + STATES[1:]), check=True); sys.exit()
    todo = [int(q) for q in ARG['frames'].split(',')] if 'frames' in ARG else range(N)
    snd = ['-i', ARG['sound'], '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2'] if 'sound' in ARG else []
    p = subprocess.Popen([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-', *snd, '-vf', 'noise=alls=3:allf=t',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-g', '240', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(6) as ex:
        for f in ex.map(frame, todo): p.stdin.write(f)
    p.stdin.close(); p.wait()
