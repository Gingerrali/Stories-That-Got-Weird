"""Quiet, dark ambient pad bed for the whole video (procedural, no samples).
usage: 11_make_music.py OUT_WAV DURATION_SEC"""
import sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt

out, dur = sys.argv[1], float(sys.argv[2])
sr = 44100
n = int(dur * sr)
rng = np.random.default_rng(17)
t = np.arange(n) / sr

def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)

# D minor colour, slow: Dm(add9) - Bbmaj7 - Gm9 - Asus4 ... 12 s per chord
chords = [[50, 57, 62, 64, 65], [46, 53, 57, 62, 65], [43, 50, 58, 62, 65], [45, 52, 57, 62, 64]]
chord_len = 12.0
fade = 4.0

def saw_pad(freq, length):
    tt = np.arange(length) / sr
    sig = np.zeros(length)
    for det in (-0.006, 0.0, 0.0055):
        f = freq * (1 + det)
        ph = rng.uniform(0, 1)
        # band-limited-ish saw from a few harmonics (soft, warm)
        for h in range(1, 7):
            sig += np.sin(2 * np.pi * (f * h * tt + ph * h)) / (h ** 1.6)
    return sig

left = np.zeros(n)
right = np.zeros(n)
step = chord_len
k = 0
start = 0.0
while start < dur:
    ch = chords[k % len(chords)]
    a = int(start * sr)
    L = int((chord_len + fade) * sr)
    L = min(L, n - a)
    if L <= 0:
        break
    env = np.ones(L)
    fa = min(int(fade * sr), L // 2)
    env[:fa] = np.sin(np.linspace(0, np.pi / 2, fa)) ** 2
    if L > fa:
        env[-fa:] = np.minimum(env[-fa:], np.cos(np.linspace(0, np.pi / 2, fa)) ** 2)
    for j, m in enumerate(ch):
        s = saw_pad(midi(m), L) * env
        pan = 0.5 + 0.3 * np.sin(j * 1.7 + k)
        left[a:a + L] += s * (1 - pan)
        right[a:a + L] += s * pan
    start += step
    k += 1

# slow-moving low-pass "breathing"
def lp(x, fc):
    sos = butter(2, fc, btype="low", fs=sr, output="sos")
    return sosfilt(sos, x)
lfo = 0.5 + 0.5 * np.sin(2 * np.pi * t / 23.0)
lo_l, hi_l = lp(left, 500), lp(left, 1400)
lo_r, hi_r = lp(right, 500), lp(right, 1400)
left = lo_l * (1 - lfo) + hi_l * lfo
right = lo_r * (1 - lfo) + hi_r * lfo

# sub drone on D
drone = 0.35 * np.sin(2 * np.pi * midi(38) * t) * (0.8 + 0.2 * np.sin(2 * np.pi * t / 17))
left += drone
right += drone

# soft "air" noise bed
air = lp(rng.standard_normal(n), 2500) * 0.04
left += air
right += lp(rng.standard_normal(n), 2500) * 0.04

# reverb: decaying-noise impulse response (3.5 s), different per side
ir_len = int(3.5 * sr)
decay = np.exp(-np.arange(ir_len) / (0.9 * sr))
irl = rng.standard_normal(ir_len) * decay
irr = rng.standard_normal(ir_len) * decay
irl, irr = lp(irl, 4000), lp(irr, 4000)
irl /= np.sqrt((irl ** 2).sum())
irr /= np.sqrt((irr ** 2).sum())
wet_l = fftconvolve(left, irl)[:n]
wet_r = fftconvolve(right, irr)[:n]
left = 0.45 * left + 0.55 * wet_l
right = 0.45 * right + 0.55 * wet_r

mix = np.stack([left, right], 1)
# global fade in / out
fi, fo = int(3 * sr), int(5 * sr)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix /= np.abs(mix).max() + 1e-9
mix *= 0.5
sf.write(out, mix.astype(np.float32), sr)
print("music", out, f"{dur:.1f}s")
