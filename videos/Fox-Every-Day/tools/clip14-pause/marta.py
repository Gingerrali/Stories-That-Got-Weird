# -*- coding: utf-8 -*-
"""Клип 14, въпросът на Марта („Your grandson? Every day?“). Flow даде гласа и движенията, но премести магазина. Затова устата, мигането и
   движението на главата се пренасят от неговия клип (clips/sources/marta-question.mp4) върху одобрения кадър (frames/clip14-c-marta.jpg).
   python marta.py <кадър 1280x720 rgb24.raw> <кадри Flow.npy> <изход кадри.npy>"""
import sys, numpy as np
from scipy import ndimage as nd
P = np.fromfile(sys.argv[1], np.uint8).reshape(720, 1280, 3).astype(np.float32); M = np.load(sys.argv[2]).astype(np.float32); G = M.mean(-1)
SRC = list(range(26, 54)) + list(range(65, 92))                    # паузата между двете изречения е скъсена; там главата не мърда
yy, xx = np.mgrid[0:720, 0:1280].astype(np.float32)

# 1) очертанието на главата и раменете (надолу тялото не мърда)
O = np.array([(600, 68), (660, 78), (715, 102), (755, 140), (782, 185), (797, 235), (799, 285), (790, 330), (772, 376), (745, 420), (712, 458), (686, 484), (700, 520), (722, 545),
              (722, 600), (500, 600), (478, 575), (480, 530), (494, 497), (505, 478), (455, 452), (410, 430), (364, 415), (369, 370), (375, 310), (374, 260), (384, 205), (408, 155), (445, 112), (490, 84), (545, 71)], float)
def polygon(O):                                                     # точка в многоъгълник, без други програми
    r = np.zeros(xx.shape, bool); n = len(O)
    for i in range(n):
        (x0, y0), (x1, y1) = O[i], O[(i + 1) % n]
        if y0 != y1: r ^= ((yy >= min(y0, y1)) & (yy < max(y0, y1)) & (xx < x0 + (yy - y0) * (x1 - x0) / (y1 - y0)))
    return r
# очертанието се наглася по снимката: по нормалата се търси най-силният преход светло -> тъмно, с гладка линия (динамично програмиране)
g = nd.gaussian_filter(P.mean(-1), 1.0); L = np.r_[O, O[:1]]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; t = np.arange(0, d[-1], 2.)
from scipy.interpolate import PchipInterpolator
C0 = np.c_[PchipInterpolator(d, L[:, 0])(t), PchipInterpolator(d, L[:, 1])(t)]; T = np.gradient(C0, axis=0); T = nd.gaussian_filter1d(T, 3, axis=0, mode='wrap'); T /= np.hypot(*T.T)[:, None]; N = np.c_[T[:, 1], -T[:, 0]]
R0 = np.arange(-9, 9.01, .5); sx, sy = C0[:, :1] + N[:, :1] * R0, C0[:, 1:] + N[:, 1:] * R0
sm_ = lambda o: nd.map_coordinates(g, [sy + N[:, 1:] * o, sx + N[:, :1] * o], order=1)
cost = -np.clip(sm_(-1.5) - sm_(1.5), 0, 45) + .25 * np.abs(R0); acc = cost.copy(); back = np.zeros(cost.shape, int); J = np.arange(len(R0)); W = 5. * np.abs(J[:, None] - J[None]) ** 1.5
for a in range(1, len(acc)): q = acc[a - 1][None] + W; back[a] = q.argmin(1); acc[a] += q.min(1)
b = int(acc[-1].argmin()); path = [b]
for a in range(len(acc) - 1, 0, -1): b = back[a][b]; path.append(b)
off = nd.gaussian_filter1d(R0[np.array(path[::-1])], 1.5); off[C0[:, 1] > 560] = 0; EDGE = C0 + N * off[:, None]
fig = polygon(EDGE); alpha = np.clip(nd.gaussian_filter(polygon(C0 + N * (off - .8)[:, None]).astype(np.float32), 1.0), 0, 1)

# 2) фонът зад главата: огледално от съседните предмети (вижда се само тънка ивица)
big = nd.binary_dilation(fig, iterations=5); _, (iy, ix) = nd.distance_transform_edt(big, return_indices=True)
ry, rx = np.clip(2 * iy - yy.astype(int), 0, 719), np.clip(2 * ix - xx.astype(int), 0, 1279); bad = big[ry, rx]; ry, rx = np.where(bad, iy, ry), np.where(bad, ix, rx)
B = np.where(big[..., None], P[ry, rx], P); s = np.stack([nd.gaussian_filter(B[..., c], 1.2) for c in range(3)], -1); B = np.where(big[..., None], s, P)

# 3) лицето без очи и уста + отделни очи
def erase(img, box, thr):
    x0, x1, y0, y1 = box; r = img[y0:y1, x0:x1]; m = nd.binary_dilation(r.mean(-1) < thr, iterations=5); out = r.copy()
    w = (~m).astype(np.float32)
    for c in range(3):
        for sg in (18, 9, 5):
            f = nd.gaussian_filter(np.where(m, 0, r[..., c]), sg) / np.maximum(nd.gaussian_filter(w, sg), 1e-3)
            if sg == 18: fill = f
            else: q = np.clip(nd.gaussian_filter(w, sg) * 4, 0, 1); fill = fill * (1 - q) + f * q
        out[..., c] = np.where(m, fill, r[..., c])
    img = img.copy(); img[y0:y1, x0:x1] = out; return img
def ell(cx, cy, a, b): return np.clip((1 - np.hypot((xx - cx) / a, (yy - cy) / b)) * min(a, b) + .5, 0, 1)
EYES = [((540, 604, 220, 304), 571.8, 262., 20.5, 31.), ((738, 778, 234, 308), 757.6, 271., 11., 28.)]; MOUTH = (640, 722, 306, 348)
K = erase(erase(P, MOUTH, 140), (535, 610, 215, 308), 150)
m = ell(757.6, 271., 17, 35) > 0                                    # далечното око е до ръба на лицето: запълва се отгоре надолу
for x in np.where(m.any(0))[0]:
    y = np.where(m[:, x])[0]; a, b = y[0], y[-1]; t = np.linspace(0, 1, len(y))[:, None]; K[a:b + 1, x] = K[a - 3:a, x].mean(0) * (1 - t) + K[b + 1:b + 4, x].mean(0) * t
K = np.where(m[..., None], np.stack([nd.gaussian_filter(K[..., c], 1.5) for c in range(3)], -1), K)
E = [((x0, x1, y0, y1), P[y0:y1, x0:x1], ell(cx, cy, a, b)[y0:y1, x0:x1], cx, cy) for (x0, x1, y0, y1), cx, cy, a, b in EYES]

# 4) движенията от клипа на Flow: окото (мигане, наклон на главата) и устата
def biggest(n, x0, x1, y0, y1, thr=95):
    l, k = nd.label(G[n, y0:y1, x0:x1] < thr); a = nd.sum(np.ones_like(l), l, range(1, k + 1)); j = int(np.argmax(a)) + 1; o = nd.find_objects(l)[j - 1]
    return (o[1].start + o[1].stop) / 2 + x0, (o[0].start + o[0].stop) / 2 + y0, o[0].stop - o[0].start
eye = {n: biggest(n, 272, 316, 95, 150) for n in range(20, 96)}
sm = lambda v: nd.gaussian_filter1d(np.asarray(v, float), 1.3, mode='nearest')
ns = sorted(eye); ex, ey = dict(zip(ns, sm([eye[n][0] for n in ns]))), dict(zip(ns, sm([eye[n][1] for n in ns])))
out = []
SK = 58 / 19.5                                                      # колко пъти устата в кадъра е по-голяма от тази в клипа
for k, n in enumerate(SRC):
    F = K.copy()
    sq = np.clip(eye[n][2] / 20.5, .16, 1); sq = 1 if sq > .93 else sq                # мигане
    for (x0, x1, y0, y1), r, a, cx, cy in E:
        v = cy + (yy[y0:y1, x0:x1] - cy) / sq - y0; u = xx[y0:y1, x0:x1] - x0
        aa = nd.map_coordinates(a, [v, u], order=1, cval=0); rr = np.stack([nd.map_coordinates(r[..., c], [v, u], order=1, mode='nearest') for c in range(3)], -1)
        rr = rr * sq + 38. * (1 - sq)                                                 # затвореното око е тъмна черта
        F[y0:y1, x0:x1] = F[y0:y1, x0:x1] * (1 - aa[..., None]) + rr * aa[..., None]
    mx, my, _ = biggest(n, 318, 349, 128, 176, 110); w = 17                           # устата: тъмното петно от клипа
    x0, y0 = int(round(mx)) - w, int(round(my)) - w; q = G[n, y0:y0 + 2 * w + 1, x0:x0 + 2 * w + 1]; skin = nd.gaussian_filter(nd.maximum_filter(q, 15), 4); d = np.clip((skin - 18 - q) / np.maximum(skin - 62, 1), 0, 1)
    l, c = nd.label(d > .15); j = l[w - 6:w + 7, w - 6:w + 7]; ids = set(np.unique(j)) - {0}; d = np.where(np.isin(l, list(ids)), d, 0)
    X0, X1, Y0, Y1 = 625, 737, 280, 385
    u = (xx[Y0:Y1, X0:X1] - 680.5) / SK + (mx - x0); v = (yy[Y0:Y1, X0:X1] - 326.) / SK + (my - y0)
    h = nd.find_objects((d > .4).astype(int)); hh = (h[0][0].stop - h[0][0].start) if h and h[0] else 6
    v = v - max(0, hh - 6) * .28                                                      # отворената уста расте повече надолу, отколкото нагоре
    a = np.clip(nd.map_coordinates(nd.gaussian_filter(d, .35), [v, u], order=3, cval=0) * 1.55 - .28, 0, 1)
    F[Y0:Y1, X0:X1] = F[Y0:Y1, X0:X1] * (1 - a[..., None]) + np.array([35, 31, 29], np.float32) * a[..., None]
    # главата: същото движение, но по-леко; лицето се движи малко повече от кърпата и затова кимането изглежда обемно
    dx, dy = (ex[n] - 295) * .62, (ey[n] - 124) * .78; an = np.deg2rad(.055 * (ey[n] - 124) + .03 * (ex[n] - 295)) * 1.0
    wy = np.clip((585 - yy) / 125, 0, 1); wy = wy * wy * (3 - 2 * wy); f = np.clip(1.25 - 1.25 * (((xx - 628) / 150) ** 2 + ((yy - 285) / 172) ** 2), 0, 1) * .45
    px, py = xx - 590, yy - 470; mvx = (dx + -an * py) * wy + dx * f; mvy = (dy + an * px) * wy + dy * f
    bx = (slice(20, 600), slice(330, 860)); vv, uu = (yy - mvy)[bx], (xx - mvx)[bx]
    A = nd.map_coordinates(alpha, [vv, uu], order=1, mode='nearest'); C = np.stack([nd.map_coordinates(F[..., c], [vv, uu], order=3, mode='nearest') for c in range(3)], -1)
    R = P.copy(); low = (yy > 575)[bx][..., None]                                     # под раменете нищо не мърда
    R[bx] = np.where(low, P[bx], B[bx] * (1 - A[..., None]) + C * A[..., None])
    z = 1.004 + .012 * k / (len(SRC) - 1); vv, uu = 340 + (yy - 340) / z, 640 + (xx - 640) / z          # съвсем бавно приближаване
    R = np.stack([nd.gaussian_filter(nd.map_coordinates(R[..., c], [vv, uu], order=1, mode='nearest'), .95)[:: 1] for c in range(3)], -1)
    R = (R[::2, ::2] + R[1::2, ::2] + R[::2, 1::2] + R[1::2, 1::2]) / 4
    out.append(np.clip(R + .5, 0, 255).astype(np.uint8))
np.save(sys.argv[3], np.stack(out)); print('кадри с Марта', len(out))
