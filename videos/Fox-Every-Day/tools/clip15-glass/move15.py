# -*- coding: utf-8 -*-
"""Клип 15 (през стъклото). Flow даде гласа на Марта, но нарисува други лица и друг магазин. Затова картината се прави тук от одобрените кадри:
   дядо и Марта са отделени от фона (кадрите без тях са frames/clip15-empty-*.jpg) и се движат пред него; ръката се спуска между
   clip15-c-closer.jpg и clip15-c2-arm-down.jpg, погледът пада до clip15-c3-eyes-down.jpg.
   python move15.py <изход кадри.npy> [номера на кадри за проба, напр. 0,30,90]"""
import sys, subprocess, numpy as np, imageio_ffmpeg
from pathlib import Path
from scipy import ndimage as nd
from scipy.interpolate import PchipInterpolator as PI
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
FF = imageio_ffmpeg.get_ffmpeg_exe(); FR = Path(__file__).resolve().parents[2] / 'frames'; H, W = 694, 1236
def load(n): return np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', str(FR / f'clip15-{n}.jpg'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout, np.uint8).reshape(H, W, 3).astype(np.float32)
A, B, C, C2, C3, A0, B0, C0 = [load(n) for n in ('start', 'b-marta', 'c-closer', 'c2-arm-down', 'c3-eyes-down', 'empty-a', 'empty-b', 'empty-c')]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); G = nd.gaussian_filter
def ss(a, b, t): t = np.clip((t - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def bump(t, c, s): return np.exp(-((t - c) / s) ** 2)
g3 = lambda im, s: np.stack([G(im[..., c], s) for c in range(3)], -1)

def split(img, plate, box, thr, seeds, extra=0, xmax=0, ymin=0):
    """Герой = разликата с празния кадър. Връща фона (със същата сянка наоколо) и маска с мек ръб."""
    x0, x1, y0, y1 = box; zone = np.zeros((H, W), bool); zone[y0:y1, x0:x1] = True; m = None
    q = g3(img, .8); L = q.mean(-1); green = (q[..., 1] - q[..., 0] > 7) & (L < 165); white = (L > 118) & (abs(q[..., 1] - q[..., 0]) < 6) & (abs(q[..., 0] - q[..., 2]) < 13)
    for _ in range(2):
        w = (~nd.binary_dilation(m, iterations=6)).astype(np.float32) if m is not None else (np.abs(img - plate).max(-1) < 45).astype(np.float32)
        r = np.stack([(G(img[..., c] * w, 14) + 2e-3 * G(img[..., c] * w, 60)) / np.maximum(G(plate[..., c] * w, 14) + 2e-3 * G(plate[..., c] * w, 60), 1e-3) for c in range(3)], -1)
        P = np.clip(plate * np.clip(r, .6, 1.5), 0, 255); d = np.abs(img - P).max(-1); m = ((G(d, 1.0) > thr) | (white & (xx < xmax) & (yy > ymin))) & zone & ~green
        m = nd.binary_closing(m, iterations=3); m = nd.binary_fill_holes(m | seeds(xx, yy)); m = nd.binary_opening(m, iterations=2 if not extra else 1); l, k = nd.label(m)
        m = l == (1 + int(np.argmax(nd.sum(m, l, range(1, k + 1)))))
    k = np.clip((nd.distance_transform_edt(~m) - 5) / 6, 0, 1)[..., None]; return P * (1 - k) + img * k, m
def matte(m, img, sh=.6):
    """Мек ръб + цвят на героя, продължен малко навън, за да няма светла или тъмна нишка по края."""
    s = nd.distance_transform_edt(m) - nd.distance_transform_edt(~m); a = np.clip((G(s, 1.0) - sh) / 1.8 + .5, 0, 1)
    core = s > 2.5; _, (iy, ix) = nd.distance_transform_edt(~core, return_indices=True); c = np.where((s > 1.5)[..., None], img, img[iy, ix]); return a.astype(np.float32), c

def eye(im, cx, cy, hw, hh, thr=110, grow=3):
    """Кожа на мястото на окото и двата му ръба: за клепач, който се спуска."""
    L = im.mean(2); d = (abs(xx - cx) < hw) & (abs(yy - cy) < hh) & (L < thr); d = nd.binary_fill_holes(d); m = nd.binary_dilation(d, iterations=grow)
    r = np.where(m.any(1))[0]; c = np.where(m.any(0))[0]; sl = (slice(r[0] - 3, r[-1] + 4), slice(c[0] - 3, c[-1] + 4)); P = 24
    big = (slice(sl[0].start - P, sl[0].stop + P), slice(sl[1].start - P, sl[1].stop + P)); g = im[big]; ok = ((g.mean(2) > 105) & ~m[big]).astype(np.float32); num = den = 0
    for sg, wt in ((3, 1), (7, .05), (20, .001)): num = num + wt * g3(g * ok[..., None], sg); den = den + wt * G(ok, sg)[..., None]
    fill = (num / den)[P:-P, P:-P]; dd = d[sl]; mk = np.maximum(G(m[sl].astype(np.float32), .8), dd)[..., None]; has = dd.any(0); i = np.arange(dd.shape[1])
    t = G(np.interp(i, i[has], dd.argmax(0)[has].astype(float)), 2); b = np.polyval(np.polyfit(i[has], (dd.shape[0] - 1 - dd[::-1].argmax(0))[has].astype(float), 2), i)
    a0, a1 = i[has][0], i[has][-1]; u = (i - (a0 + a1) / 2) / ((a1 - a0) / 2); return sl, im[sl] * (1 - mk) + fill * mk, t, b, np.clip(1 - u * u, 0, 1) ** .6, mk
def blink(im, E, c):
    if c < .02: return im
    im = im.copy()
    for sl, p, tp, bt, ed, mk in E:
        r = np.arange(p.shape[0])[:, None]; lid = np.minimum(tp - 3 + c * ((bt - tp).max() + 7), bt + 4)[None]; a = np.clip((lid - r) / 1.6 + .5, 0, 1)[..., None] * mk
        im[sl] = im[sl] * (1 - a) + p * (1 - .10 * np.exp(-((lid - r) / 4) ** 2))[..., None] * a
        ln = (.85 * np.clip((c - .6) / .35, 0, 1) * ed[None] * np.exp(-((r - bt[None] + 1) / 1.5) ** 2))[..., None] * mk; im[sl] = im[sl] * (1 - ln) + 38 * ln
    return im

def camera(F, a, P, dx, dy, z, ax, ay, pdy=None):
    """Героят (F, a) се мести с полето (dx, dy) пред фона P; pdy е лекото кимане на Марта зад стъклото. После приближаване и 640x360."""
    q = lambda im, y, x, o=1: np.stack([nd.map_coordinates(im[..., c], [y, x], order=o, mode='nearest') for c in range(3)], -1)
    al = nd.map_coordinates(a, [yy - dy, xx - dx], order=1, mode='nearest')[..., None]; bg = P if pdy is None else q(P, yy - pdy, xx)
    v, h = np.where(al[..., 0] > 0); sl = (slice(v.min(), v.max() + 1), slice(h.min(), h.max() + 1)); R = bg.copy()
    b = (slice(max(0, sl[0].start - 24), sl[0].stop + 24), slice(max(0, sl[1].start - 24), sl[1].stop + 24)); R[sl] = bg[sl] * (1 - al[sl]) + q(F[b], (yy - dy)[sl] - b[0].start, (xx - dx)[sl] - b[1].start, 3) * al[sl]; oy, ox = np.mgrid[0:720, 0:1280].astype(np.float32); ox = (ox + .5) * W / 1280 - .5; oy = (oy + .5) * H / 720 - .5
    R = g3(q(R, ay + (oy - ay) / z, ax + (ox - ax) / z), .85); return np.clip((R[::2, ::2] + R[1::2, ::2] + R[::2, 1::2] + R[1::2, 1::2]) / 4 + .5, 0, 255).astype(np.uint8)
def blob(cx, cy, rx, ry, k=1.25): return np.clip(k - k * (((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2), 0, 1)

# ------------------------------------------------ A: дядо с ръка на дръжката
no = lambda x, y: np.zeros(x.shape, bool)
PA, mA = split(A, A0, (285, 560, 180, 640), 24, lambda x, y: (np.hypot(x - 447, y - 320) < 70) | ((abs(x - 452) < 45) & (y > 400) & (y < 560)), xmax=545, ymin=430); top = nd.binary_opening(mA, np.hypot(*np.mgrid[-5:6, -5:6]) <= 5.3); z = (yy < 392) & (xx > 345); mA[z] = top[z]; aA, FA = matte(mA, A); k = ss(598, 606, yy); aA = np.maximum(aA, k); FA = np.where((k > 0)[..., None], A, FA)
EA = [eye(A, 396, 316, 17, 17), eye(A, 499, 316, 15, 17)]
def shotA(t):
    c = max(bump(t, 1.72, .075), bump(t, .28, .07)) * 1.15; im = blink(FA, EA, min(1, c))
    nod = bump(t, 1.12, .17) - .35 * bump(t, 1.46, .16); turn = ss(1.68, 2.1, t); br = ss(.25, .8, t) - ss(.85, 1.3, t); sink = ss(2.2, 3.1, t)
    hw = 1 - ss(392, 432, yy); f = blob(446, 325, 92, 80); sh = ss(395, 430, yy) * (1 - ss(470, 560, yy)) * blob(450, 450, 95, 160)
    an = np.deg2rad(1.5 * turn - .5 * nod); dx = hw * (-an * (yy - 405)) + 5.5 * turn * f; dy = hw * (an * (xx - 448) + 4.2 * nod - 2.2 * br + 1.2 * sink) + f * (4.2 * nod + .8 * sink) - 1.6 * br * sh + 1.2 * sink * sh
    lift = 3.2 * ss(1.85, 2.2, t)
    for bx, by in ((393, 292), (503, 288)): dy -= lift * np.exp(-((xx - bx) / 26) ** 2 - ((yy - by) / 10) ** 2)
    pd = blob(792, 330, 80, 95) * (2.0 * bump(t, .75, .16) + 1.6 * bump(t, 1.3, .16) + 2.0 * bump(t, 2.55, .17))
    return camera(im, aA, PA, dx, dy, 1 + .022 * t / 3.3, 600, 330, pd)

# ------------------------------------------------ B: Марта на телефона
PB, mB = split(B, B0, (488, 1036, 125, 640), 20, lambda x, y: (np.hypot((x - 625) / 1.0, y - 300) < 118) | ((abs(x - 648) < 75) & (y > 430) & (y < 610)), 1); aB, FB = matte(mB, B, .5); k = ss(566, 574, yy); aB = np.maximum(aB, k); FB = np.where((k > 0)[..., None], B, FB)
def ell(cx, cy, a, b): return np.clip((1 - np.hypot((xx - cx) / a, (yy - cy) / b)) * min(a, b) + .5, 0, 1)
def erase(img, box, thr):
    x0, x1, y0, y1 = box; r = img[y0:y1, x0:x1]; m = nd.binary_dilation(r.mean(-1) < thr, iterations=5); w = (~m).astype(np.float32); num = den = 0
    for sg, wt in ((4, 1), (9, .05), (22, .002)): num = num + wt * g3(r * w[..., None], sg); den = den + wt * G(w, sg)[..., None]
    out = img.copy(); out[y0:y1, x0:x1] = np.where(m[..., None], num / den, r); return out
KB = erase(erase(erase(FB, (572, 632, 303, 336), 150), (520, 558, 250, 305), 150), (652, 702, 250, 308), 150)
EB = [(slice(250, 306), slice(520, 558), 538.6, 277.6, 11.3, 19.3), (slice(250, 308), slice(652, 702), 677., 278.6, 16.3, 19.3)]
EB = [(s0, s1, ell(cx, cy, a, b)[s0, s1], cx, cy) for s0, s1, cx, cy, a, b in EB]
# устата по кадри (79 = първият кадър на Марта): (кадър, половин ширина, отваряне 0-1); отчетено от движението ѝ в клипа на Flow
M = [(79, 1, 0), (80, 1, 0), (81, 1.05, .18), (82, 1.1, .5), (83.5, 1.12, .95), (85, 1.12, .8), (86, 1.08, .35), (87, 1, 0), (90, 1, 0), (91.5, 1.1, .12), (94, 1.18, .28), (96, 1.15, .22), (99, 1.12, .42), (101, .95, .2), (104, .95, .1), (105.5, 1.05, .14), (107, 1.12, .4),
     (109, 1.15, .9), (112, 1.16, .92), (114, 1.18, .55), (116, 1.18, .3), (118, 1.12, .1), (120, 1.08, 0), (126, 1.06, 0), (127.5, 1.08, .15), (129, 1.02, .75), (130.5, 1., .72), (132, .9, .34), (134, .85, .3), (135.5, .66, .42), (138, .62, .4), (140, .66, .26), (141.5, .9, 0), (143.8, .9, 0),
     (145, .55, .42), (147, .55, .55), (149.5, .6, .74), (151.5, .88, .85), (153, 1.05, .6), (155, 1.12, .28), (157, 1.08, 0), (167, 1.06, 0)]
Mw, Mo = [PI([m[0] for m in M], [m[i] for m in M]) for i in (1, 2)]
NY = np.load(Path(__file__).with_name('nod.npy')); NY = dict(zip(NY[:, 0].astype(int), G(NY[:, 1].astype(float), 1.6))); NY[79] = NY[80]
def mouthB(im, w, o):
    x0, x1, y0, y1 = 560, 644, 298, 362; X, Y = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]; hw = 21.5 * w; u = np.clip(abs(X - 601.2) / hw, 0, 1.3); k = np.clip(1 - u * u, 0, 1)
    mid = 324.2 - 8.0 * w * (1 - .62 * o) * u ** 2 - 1.5 * o; kk = k ** (.5 * min(1, o * 5)); rnd = np.clip((1.02 - w) / .4, 0, 1); top = mid - (2.7 + o * (1.5 + 7 * rnd)) * kk; bot = mid + (2.7 + o * (18 - 2 * rnd)) * kk
    end = np.hypot(np.maximum(abs(X - 601.2) - hw, 0), Y - mid) - 2.7; a = np.where(abs(X - 601.2) <= hw, np.clip(np.minimum(Y - top, bot - Y) + .5, 0, 1), np.clip(.5 - end - 6 * o, 0, 1))[..., None]
    im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - a) + (np.array([38, 35, 35], np.float32) + 9 * np.clip((Y - bot + 9) / 9, 0, 1)[..., None] * o) * a; return im
def shotB(n):
    t = n / 24; im = mouthB(KB.copy(), float(Mw(n)), float(Mo(n)))
    sq = 1 - min(.88, 1.0 * bump(n, 88.5, 1.7) + 1.0 * ss(117.5, 120, n) * (1 - ss(124.5, 127, n)) + 1.0 * bump(n, 159, 1.8))
    for s0, s1, a, cx, cy in EB:
        v = cy + (yy[s0, s1] - cy) / sq - s0.start; h = xx[s0, s1] - s1.start; aa = nd.map_coordinates(a, [v, h], order=1, cval=0)[..., None]; r = np.stack([nd.map_coordinates(FB[s0, s1][..., c], [v, h], order=1, mode='nearest') for c in range(3)], -1)
        r = r * sq + 40. * (1 - sq); im[s0, s1] = im[s0, s1] * (1 - aa) + r * aa
    nod = np.clip((NY[int(n)] - 160) / 15, -1.1, 1.3); lean = ss(82, 100, n) - .5 * ss(140, 158, n)
    wy = 1 - ss(405, 560, yy); f = blob(612, 290, 118, 122); an = np.deg2rad(-.9 * lean + .5 * nod); dx = wy * (-an * (yy - 470) + 1.5 * lean) - 1.5 * lean * f; dy = wy * (an * (xx - 640) * .6 + 3.0 * nod) + f * 6.0 * nod
    return camera(im, aB, PB, dx, dy, 1.004 + .024 * (n - 79) / 88, 640, 300)

# ------------------------------------------------ C: дядо пуска дръжката
box = (270, 830, 30, H)
PC, mC = split(C, C0, box, 20, lambda x, y: (np.hypot(x - 600, y - 270) < 170) | ((x > 505) & (x < 690) & (y > 480)) | ((x > 676) & (x < 762) & (y > 556) & (x - 676 > (y - 600) * .12)), xmax=690, ymin=470)
_, m2 = split(C2, C0, box, 20, lambda x, y: (np.hypot(x - 600, y - 270) < 170) | ((x > 505) & (x < 690) & (y > 480)) | ((x > 676) & (x < 762) & (y > 556) & (x - 676 > (y - 600) * .12)), xmax=690, ymin=470)
DISK = lambda k: np.hypot(*np.mgrid[-k:k + 1, -k:k + 1]) <= k + .3
hy = [255, 270, 290, 315, 345, 370, 397.5, 427.5, 445, 461]; hx = [796, 796, 799.5, 800, 796, 790, 776, 750, 725, 694]                       # десният край на главата
ay_ = [462.5, 472.5, 486, 500, 519, 540, 562.5, 585, 610, 630, 652, 672.5, 684, 700]; ax_ = [692, 710, 732.5, 751, 770, 786, 797.5, 806, 810, 810.5, 807.5, 800, 794, 786]    # и на дясната ръка
Y = np.arange(H); edge = np.where(Y < 462, PI(hy, hx)(np.clip(Y, 255, 461)), PI(ay_, ax_)(np.clip(Y, 462.5, 699)))[:, None]; right = (yy > 264) & (xx >= 688)
bod = PI([517, 523, 527, 553, 580, 613, 640, 670, 700], [492, 497.5, 498.5, 496.7, 491.7, 486.7, 486, 488, 492.5])(np.clip(Y, 517, 699))[:, None]; LC = C.mean(-1)
for m in (mC, m2):                                                # бяло пред бяло и сенките: краищата са отчетени от увеличения кадър
    top = nd.binary_opening(m, DISK(7)); m[:440] = np.where(xx[:440] > 420, top[:440], m[:440]); m[right] = (xx <= edge)[right]
low = (yy > 517) & (xx < 515); mC[low] = (xx >= bod)[low]; z = (xx > 440) & (xx < 506) & (yy > 498) & (yy <= 517); mC[z] &= LC[z] > 130
aC, FC = matte(mC, C); aC2, FC2 = matte(m2, C2)
# тялото без лявата ръка: линията, до която стига (рамото е заоблено)
ey = np.array([455, 462, 477, 497, 520, 537, 553, 580, 613, 640, 670, 700.]); ex = np.array([530, 520, 510, 503, 499, 498, 497, 492, 487, 486, 488.5, 492.]); cut = np.interp(np.arange(H), ey, ex); cut = G(cut, 4)[:, None]
body = np.clip((xx - cut) / 1.8 + .5, 0, 1) * np.clip((yy - 452) / 1.8, 0, 1); body = np.maximum(body, np.clip((27 - np.hypot(xx - 516, yy - 486)) / 1.8 + .5, 0, 1))      # кръглото рамо, в което влиза ръката
chin = np.interp(np.arange(W), [400, 430, 451.7, 476.7, 503, 523, 546.7, 590, 700], [330, 380, 410, 433, 450, 460, 467, 477, 480])[None]; HD = (aC2 * np.where(xx < 415, yy < 400, np.clip((chin - yy) / 1.8 + .5, 0, 1)))[..., None]    # главата е пред рамото
aBody = np.where(xx < 540, np.maximum(HD[..., 0], body), aC2).astype(np.float32); aCH = np.maximum(aC, HD[..., 0])
def line(P, n=80):
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; s = np.linspace(0, d[-1], n); L = np.c_[PI(d, P[:, 0])(s), PI(d, P[:, 1])(s)]; T = np.gradient(L, axis=0); return L, G(np.unwrap(np.arctan2(T[:, 1], T[:, 0])), 2), d[-1]
L1, T1, D1 = line([(517, 488), (470, 484), (430, 475), (408, 466), (372, 443), (340, 420), (313, 406), (283, 397)]); L2, T2, D2 = line([(517, 481), (491, 501), (476.5, 530), (466, 563), (459, 593), (455, 627), (452.5, 657), (452, 693)])
if T1.mean() - T2.mean() > np.pi: T1 -= 2 * np.pi
if T2.mean() - T1.mean() > np.pi: T1 += 2 * np.pi
S = np.linspace(0, 1, 80); w1 = PI([0, .2, .5, .7, .85, 1], [29, 30, 28.5, 27, 26, 24])(S); w2 = PI([0, .2, .5, .7, .85, 1], [26, 25, 23.5, 24.5, 25, 24])(S)
def ribbon(p, sway):
    """Ръката между двете пози: осовата линия се завърта от рамото, китката закъснява малко."""
    q = np.array([ss(0, 1, np.clip(p * 1.22 - .22 * s, 0, 1)) for s in S]); th = T1 * (1 - q) + T2 * q + sway * S; ln = (D1 * (1 - q) + D2 * q) / 79; w = w1 * (1 - q) + w2 * q
    r = L1[0] * (1 - q[0]) + L2[0] * q[0]; X = np.r_[0, np.cumsum(np.cos(th[:-1]) * ln[:-1])] + r[0]; Y = np.r_[0, np.cumsum(np.sin(th[:-1]) * ln[:-1])] + r[1]
    X0, X1, Y0, Y1 = max(0, int(X.min()) - 45), int(X.max()) + 45, int(Y.min()) - 45, min(H, int(Y.max()) + 45); gx, gy = xx[Y0:Y1, X0:X1], yy[Y0:Y1, X0:X1]
    d = (gx[..., None] - X) ** 2 + (gy[..., None] - Y) ** 2; i = d.argmin(-1); ii = i.astype(float); tx, ty = np.cos(th), np.sin(th); al = (gx - X[i]) * tx[i] + (gy - Y[i]) * ty[i]; ii = ii + al / ln[i]; sd = -(gx - X[i]) * ty[i] + (gy - Y[i]) * tx[i]
    j = np.clip(ii, 0, 79); over = (ii - j); at = lambda v: np.interp(j, np.arange(80), v); wq = at(w); out = []; Q = at(q)
    for L, T, D, ws, F, a in ((L1, T1, D1, w1, FC, aC), (L2, T2, D2, w2, FC2, aC2)):
        cx, cy, c, s = at(L[:, 0]), at(L[:, 1]), np.cos(at(T)), np.sin(at(T)); k = at(ws) / wq * sd; e = over * D / 79; sx, sy = cx + c * e - s * k, cy + s * e + c * k
        lim = np.clip((at(ws) + (14 if L is L1 else 5) - np.abs(k)) / 2, 0, 1)
        if L is L2: lim = lim * np.clip((creaseL(sy) - sx) / 1.6 + .5, 0, 1)
        out.append((np.stack([nd.map_coordinates(F[..., q_], [sy, sx], order=1, mode='nearest') for q_ in range(3)], -1), nd.map_coordinates(a, [sy, sx], order=1, cval=0) * lim))
    Q = Q[..., None]; al = out[0][1] * (1 - Q[..., 0]) + out[1][1] * Q[..., 0]; col = (out[0][0] * out[0][1][..., None] * (1 - Q) + out[1][0] * out[1][1][..., None] * Q) / np.maximum(al, 1e-3)[..., None]
    return (slice(Y0, Y1), slice(X0, X1)), col, al * (ii > -1), ss(.02, .15, j / 79)
def creaseL(y): return np.interp(y, [460, 505, 513, 537, 566, 593, 627, 647, 667, 700], [560, 530, 514.5, 503, 493, 486.5, 480.5, 477, 476, 476])     # между ръката и тялото в C2
EC = [eye(FC2, 583.5, 285, 28, 25), eye(FC2, 767.5, 287, 15, 24, 140, 6)]
FC3 = np.where((aC2 > .99)[..., None], C3, FC2)
def ycol(im, x0=632, x1=718):                                       # средата на устата по колони
    b = im[380:404, x0:x1].mean(-1); k = np.clip(150 - G(b, .7), 0, None) ** 2 + 1e-3; return G((k * np.arange(380, 404)[:, None]).sum(0) / k.sum(0), 3)
c2y, c3y = ycol(C2), ycol(C3)
def smile(im, k):
    if k < .01: return im
    y0, y1, x0, x1 = 372, 416, 618, 730; Y, X = yy[y0:y1, x0:x1], xx[y0:y1, x0:x1]; d = np.interp(np.arange(x0, x1), np.arange(632, 718), c3y - c2y)[None]; z = blob(674, 394, 56, 21, 3)[y0:y1, x0:x1]
    s = lambda F, o: np.stack([nd.map_coordinates(F[..., c], [Y + o, X], order=1) for c in range(3)], -1); R = s(FC2, -k * d) * (1 - k) + s(FC3, (1 - k) * d) * k; im = im.copy(); im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - z[..., None]) + R * z[..., None]; return im
def shotC(n):
    t = (n - 167) / 24; lid = max(1.15 * bump(t, .5, .075), .36 * ss(.80, 1.15, t), 1.12 * ss(1.72, 1.92, t) * (1 - ss(2.12, 2.42, t))); p = np.clip((t - 1.0) / 1.12, 0, 1); im = smile(blink(FC2, EC, min(1, lid)), .8 * ss(1.85, 2.5, t)); al = aBody
    if p <= 0:                                                     # ръката още е на дръжката
        e = np.maximum(ss(530, 560, xx)[..., None], HD); F = FC * (1 - e) + im * e; a = np.where(xx < 540, aCH, aC2)
    else:
        sw = np.deg2rad(5.5 * bump(t, 2.22, .13) - 2.2 * bump(t, 2.5, .13)); q0 = ss(.0, .8, p); e = np.maximum(ss(530, 560, xx)[..., None], HD); F = (FC * (1 - q0) + FC2 * q0) * (1 - e) + im * e; a = al.copy()
        sl, col, ra, ramp = ribbon(p, sw); r = (ra * (1 - a[sl] * (1 - ramp)) * (1 - HD[sl][..., 0]))[..., None]; tot = r + a[sl][..., None] * (1 - r); F = F.copy(); F[sl] = np.where(tot > 1e-3, (col * r + F[sl] * a[sl][..., None] * (1 - r)) / np.maximum(tot, 1e-3), F[sl]); a[sl] = tot[..., 0]; k = ss(2.45, 2.7, t); a = a * (1 - k) + aC2 * k; F = F * (1 - k) + np.where(HD > 0, F, FC2 * (1 - e) + im * e) * k
        k = ss(.0, .06, p); a = aCH * (1 - k) * (xx < 540) + a * np.where(xx < 540, k, 1) if k < 1 else a
    bow = ss(.8, 1.5, t); sigh = ss(1.7, 2.35, t); look = ss(0, .45, t) - .6 * bow; hug = ss(2.0, 2.6, t)
    hw = 1 - ss(452, 492, yy); f = blob(605, 285, 195, 175); an = np.deg2rad(-.9 * bow + .5 * look); dx = hw * (-an * (yy - 480)) + f * (3.5 * look - 2.5 * bow); dy = hw * (an * (xx - 600) + 3.5 * bow + 2.0 * sigh) + f * 6.0 * bow
    sh = ss(455, 500, yy) * (1 - ss(600, 690, yy)); dy += sh * (2.2 * sigh - 1.0 * bump(t, 1.5, .3)); par = blob(735, 610, 95, 110, 1.6); dx -= 3.0 * hug * par; dy -= 3.0 * hug * par
    lift = 4.0 * ss(.1, .45, t) - 2.0 * bow
    for bx, by, sx in ((578, 230, 42), (768, 235, 24)): dy -= lift * np.exp(-((xx - bx) / sx) ** 2 - ((yy - by) / 17) ** 2)
    pd = blob(893, 300, 95, 110) * (2.2 * bump(t, .45, .17) + 1.8 * bump(t, 1.05, .16) + 2.2 * bump(t, 2.35, .18)); return camera(F, a, PC, dx, dy, 1.0 + .03 * t / 3.04, 640, 270, pd)

def frame(n): return shotA(n / 24) if n < 79 else shotB(n) if n < 167 else shotC(n)
if __name__ == '__main__':
    N = [int(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(240)
    with ProcessPoolExecutor(6, mp_context=get_context('fork')) as ex: R = list(ex.map(frame, N))      # подготовката е една, обща за всички
    np.save(sys.argv[1], np.stack(R)); print('кадри', len(R))
