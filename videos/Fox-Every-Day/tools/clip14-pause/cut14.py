# -*- coding: utf-8 -*-
"""Клип 14, новият край: 0–5.17 сек от клипа (без въпроса в общия план), Марта отблизо 5.17–7.46, после дядо (кадрите от 7.08 сек нататък, с 0.375 сек по-късно).
   python cut14.py <кадри14.npy> <звук14.npy> <кадри Марта.npy> <звук Flow Марта.npy> <изход кадри.npy> <изход звук.npy>"""
import sys, numpy as np
from scipy.signal import stft, istft
from scipy.ndimage import gaussian_filter
V, A, Q, B = [np.load(x) for x in sys.argv[1:5]]; sr, fr = 48000, 2000
IN, OUT, BACK = 124, 124 + len(Q), 170
R = np.concatenate([V[:IN], Q, V[BACK:BACK + 240 - OUT]]); assert len(R) == 240, len(R)
# гласът на Марта: без фоновия шум на Flow (спектрална маска по тишината в началото на клипа), същите кадри като в marta.py
n = 2048; f, t, Z = stft(B.T, sr, nperseg=n, noverlap=n * 3 // 4); quiet = np.abs(Z[:, :, (t > .15) & (t < 1.0)]).mean(2, keepdims=True)
gain = np.clip((np.abs(Z) - 1.6 * quiet) / np.maximum(np.abs(Z), 1e-9), .02, 1); gain = gaussian_filter(gain, (0, 1, 1)); _, D = istft(Z * gain, sr, nperseg=n, noverlap=n * 3 // 4); D = D.T[:len(B)]
v = np.concatenate([D[26 * fr:54 * fr], D[65 * fr:92 * fr]]).astype(np.float32); c = 28 * fr; k = int(.012 * sr); j = np.linspace(0, 1, k)[:, None]
v[c - k:c] *= 1 - j; v[c:c + k] *= j; v[:k] *= j; v[-k:] *= 1 - j
act = lambda x: np.sqrt(np.mean(np.sort((x.mean(1)[:len(x) // 960 * 960].reshape(-1, 960) ** 2).mean(1))[::-1][:25]))   # най-силната половин секунда
g = act(A[int(.3 * sr):int(2.45 * sr)]) / act(v); g = min(g, .82 / np.abs(v).max()); print('гласът се усилва с', round(20 * np.log10(g), 1), 'dB')
q = A[int(7.84 * sr):int(8.38 * sr)]; tone = np.tile(np.concatenate([q, q[::-1]]), (4, 1))
X = np.concatenate([A[:IN * fr], tone[:len(v)] + v * g, A[BACK * fr:(BACK + 240 - OUT) * fr]]).astype(np.float32)
for m, src in ((IN * fr, A), (OUT * fr, None)):                     # меко съединяване със стайния шум, 25 ms
    k = int(.025 * sr); w = np.linspace(1, 0, k)[:, None]
    X[m - k:m] = X[m - k:m] * w + tone[:k] * (1 - w)
    if src is None: X[m:m + k] = tone[:k] * w + X[m:m + k] * (1 - w)
np.save(sys.argv[5], R); np.save(sys.argv[6], X)
print('Марта', round(IN / 24, 2), '-', round(OUT / 24, 2), 'сек | дядо казва „Every day.“ около', round(8.5 + (OUT - BACK) / 24, 2), 'сек')
