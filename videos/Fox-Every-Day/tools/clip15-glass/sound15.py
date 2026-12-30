# -*- coding: utf-8 -*-
"""Клип 15, звукът: записът на Flow (гласът на Марта и тихата улица) остава на мястото си; Марта е със същата сила като в клип 14.
   python sound15.py <звук Flow.npy> <звук клип 14.npy> <изход.npy>"""
import sys, numpy as np
from scipy.signal import stft, istft
from scipy.ndimage import gaussian_filter
A, R = np.load(sys.argv[1]), np.load(sys.argv[2]); sr = 48000; A = A[:10 * sr]; A = np.pad(A, ((0, 10 * sr - len(A)), (0, 0)))
act = lambda x: np.sqrt(np.mean(np.sort((x.mean(1)[:len(x) // 960 * 960].reshape(-1, 960) ** 2).mean(1))[::-1][:50]))      # най-силната секунда
a, b = int(3.30 * sr), int(6.70 * sr); ref = R[int(5.17 * sr):int(7.46 * sr)]; g = act(ref) / act(A[a:b]); g = min(g, .82 / np.abs(A[a:b]).max()); env = np.ones(len(A)); k = int(.05 * sr)
env[a:b] = g; env[a - k:a] = np.linspace(1, g, k); env[b:b + k] = np.linspace(g, 1, k); X = (A * env[:, None]).astype(np.float32)
f = int(.012 * sr); X[:f] *= np.linspace(0, 1, f)[:, None]; X[-f:] *= np.linspace(1, 0, f)[:, None]; np.save(sys.argv[3], X); d = lambda v: round(20 * np.log10(v + 1e-9), 1)
print('Марта', d(act(A[a:b])), '->', d(act(X[a:b])), 'dB; в клип 14', d(act(ref)), '| тишината', d(np.sqrt((X[int(.3 * sr):int(3 * sr)] ** 2).mean())), 'dB, в клип 14', d(np.sqrt(np.sort((R.mean(1)[:len(R) // 960 * 960].reshape(-1, 960) ** 2).mean(1))[:50].mean())))
