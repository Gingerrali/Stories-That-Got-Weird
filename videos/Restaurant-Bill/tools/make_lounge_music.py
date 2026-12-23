"""Light, playful 'Italian restaurant lounge' bed, procedural (no samples, no rights issues).
Swung pizzicato bass, soft electric-piano chords, brushed shaker. usage: make_lounge_music.py OUT_WAV DURATION_SEC"""
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt

out, dur = sys.argv[1], float(sys.argv[2])
sr = 44100
n = int((dur + 2) * sr)
rng = np.random.default_rng(7)
bpm = 104
beat = 60 / bpm
swing = 0.62  # second eighth note lands at 62% of the beat


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(length, a=0.005, d=0.25):
    t = np.arange(length) / sr
    e = np.minimum(t / a, 1.0) * np.exp(-t / d)
    return e


def epiano(freq, length, vel):
    t = np.arange(length) / sr
    tone = (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t / 0.15)
            + 0.12 * np.sin(2 * np.pi * 3 * freq * t) * np.exp(-t / 0.08))
    trem = 1 + 0.08 * np.sin(2 * np.pi * 4.5 * t)
    return vel * tone * trem * env(length, 0.004, 0.9)


def pluck_bass(freq, length, vel):
    t = np.arange(length) / sr
    tone = np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t / 0.06)
    return vel * tone * env(length, 0.003, 0.35)


# Am7 - D7 - Gmaj7 - Cmaj7 - Fmaj7 - Bm7b5 - E7 - Am7  (one chord per bar, 4 beats)
prog = [
    (45, [57, 60, 64, 67]), (50, [57, 60, 62, 66]), (43, [55, 59, 62, 66]), (48, [55, 59, 60, 64]),
    (41, [57, 60, 64, 65]), (47, [57, 59, 62, 65]), (40, [56, 59, 62, 64]), (45, [55, 57, 60, 64]),
]
walk = [[0, 3, 7, 10], [0, 4, 7, 9], [0, 4, 7, 11], [0, 4, 7, 9], [0, 4, 7, 4], [0, 3, 6, 3], [0, 4, 7, 8], [0, 7, 3, 2]]
mix = np.zeros(n)
bar = 4 * beat
t0 = 0.0
k = 0
while t0 < dur + 1:
    root, chord = prog[k % len(prog)]
    # bass: four swung-ish quarter notes walking through the chord
    for b, iv in enumerate(walk[k % len(walk)]):
        s = int((t0 + b * beat) * sr)
        L = int(beat * 0.95 * sr)
        if s + L < n:
            mix[s:s + L] += pluck_bass(midi(root - 12 + iv), L, 0.55 if b == 0 else 0.42)
    # e-piano comping: on beat 1 and the swung "and" of 2 and of 4
    for pos, vel in ((0.0, 0.16), (1 + swing, 0.11), (3 + swing, 0.09)):
        s = int((t0 + pos * beat) * sr)
        L = int(1.6 * beat * sr)
        if s + L < n:
            for m in chord:
                mix[s:s + L] += epiano(midi(m), L, vel * rng.uniform(0.85, 1.0))
    # brushed shaker on every swung eighth
    for b in range(4):
        for frac, vel in ((0.0, 0.05), (swing, 0.08)):
            s = int((t0 + (b + frac) * beat) * sr)
            L = int(0.09 * sr)
            if s + L < n:
                noise = rng.standard_normal(L) * np.exp(-np.arange(L) / sr / 0.03)
                mix[s:s + L] += vel * noise
    t0 += bar
    k += 1

# small room reverb
ir_len = int(0.6 * sr)
ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / sr / 0.18) * 0.03
ir[0] = 1.0
wet = fftconvolve(mix, ir)[:n]
lp = butter(2, 9000, btype="lowpass", fs=sr, output="sos")
mix = sosfilt(lp, wet)
# fade in / out
fi, fo = int(1.0 * sr), int(2.5 * sr)
mix[:fi] *= np.linspace(0, 1, fi)
end = int(dur * sr)
mix = mix[:end]
mix[-fo:] *= np.linspace(1, 0, fo)
mix = mix / (np.abs(mix).max() + 1e-9) * 0.5
stereo = np.stack([mix, np.roll(mix, int(0.012 * sr))], axis=1).astype(np.float32)
sf.write(out, stereo, sr)
print(out, f"{len(mix) / sr:.1f}s")
