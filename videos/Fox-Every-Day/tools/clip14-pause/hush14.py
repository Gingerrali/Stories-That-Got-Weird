# -*- coding: utf-8 -*-
"""Клип 14: Flow дава на дядо и репликата на Марта („Every day?“, 7.0–7.7 сек). Тук тя се маха: устата му остава затворена
   (затворената уста от съседен кадър, нагласена по мустака), а звукът се запълва със стаен шум от паузата.
   python hush14.py <кадри.npy> <звук.npy> <изход кадри.npy> <изход звук.npy>"""
import sys, numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.optimize import least_squares
V = np.load(sys.argv[1]).astype(float); A = np.load(sys.argv[2]); R = V.copy()
A0, A1, B0 = 162, 186, 173          # кадри със затворена уста преди и след думите; до B0 образецът е първият, после вторият
gray = V.mean(-1).astype(float); yy, xx = np.mgrid[150:246, 326:456].astype(float)
# по какво се нагласява: мустакът и бузата около устата (без самата уста и без очите)
w = np.zeros(yy.shape); w[(yy > 176) & (yy < 201) & (xx > 346) & (xx < 436)] = 1; w[(yy > 196) & (yy < 236) & (xx > 424) & (xx < 448)] = 1
CX, CY = 392., 200.
def warp(p, x, y): return CX + p[0] + (1 + p[2]) * (x - CX) + p[3] * (y - CY), CY + p[1] + p[4] * (x - CX) + (1 + p[5]) * (y - CY)
def sample(img, p, x, y): u, v = warp(p, x, y); return map_coordinates(img, [v, u], order=3, mode='nearest')
def fit(ref, n, p0):
    a, b = gaussian_filter(gray[ref], .7), gaussian_filter(gray[n], .7); k = w > 0; s = np.array([1, 1, 60, 60, 60, 60.])
    f = lambda q: np.r_[(sample(a, q / s, xx[k], yy[k]) - b[150:246, 326:456][k]), (q[2:]) * 2.]
    return least_squares(f, np.asarray(p0) * s, loss='soft_l1', f_scale=4.).x / s
def mouth_mask(c):  # мека овална маска: долният ръб на мустака, устата и брадичката отдолу
    return np.clip(1.5 - 1.5 * (((xx - c[0]) / 40) ** 4 + ((yy - c[1]) / 25) ** 4), 0, 1)
P = {A0: np.zeros(6)}
for n in range(A0 + 1, B0 + 1): P[n] = fit(A0, n, P[n - 1])
Q = {A1: np.zeros(6)}
for n in range(A1 - 1, B0 - 3, -1): Q[n] = fit(A1, n, Q[n + 1])
def closed(ref, p): return np.stack([sample(V[ref][..., c], p, xx, yy) for c in range(3)], -1)
for n in range(A0 + 1, A1):
    t = np.clip((n - (B0 - 3)) / 4., 0, 1)              # четири кадъра преход между двата образеца
    pic = 0
    if t < 1: pic = pic + (1 - t) * closed(A0, P[n])
    if t > 0: pic = pic + t * closed(A1, Q[n])
    p = P[n] if t < .5 else Q[n]; base = (394., 214.) if t < .5 else (394., 220.); c = (base[0] - p[0], base[1] - p[1])
    m = mouth_mask(c); cur = V[n, 150:246, 326:456]
    ring = (m > .02) & (m < .5); pic = pic + np.median(cur[ring] - pic[ring], axis=0)   # същата светлина като в кадъра
    f = 1.
    R[n, 150:246, 326:456] = cur * (1 - m[..., None] * f) + pic * m[..., None] * f
np.save(sys.argv[3], np.clip(R + .5, 0, 255).astype(np.uint8))
print('отместване (x, y) по кадри', {n: (round(float(p[0]), 1), round(float(p[1]), 1)) for n, p in list(P.items())[::3] + list(Q.items())[::4]})
# звук: 6.92–7.80 сек става стаен шум от 7.82–8.38 сек (напред и назад), с меки краища
sr = 48000; a, b = int(6.92 * sr), int(7.80 * sr); q = A[int(7.84 * sr):int(8.38 * sr)]; loop = np.concatenate([q, q[::-1], q])[:b - a]; f = int(.02 * sr)
r = np.ones(b - a); r[:f] = np.linspace(0, 1, f); r[-f:] = np.linspace(1, 0, f); A = A.copy(); A[a:b] = A[a:b] * (1 - r[:, None]) + loop * r[:, None]; np.save(sys.argv[4], A)
