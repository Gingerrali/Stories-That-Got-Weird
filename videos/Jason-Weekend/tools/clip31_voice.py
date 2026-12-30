"""Clip 31: the officer (86 Hz in Flow) raised to the pitch he has in clip 30; the words, the timing and the room stay.
Usage: python clip31_voice.py SRC.mp4 OUT.wav FROM TO HZ   (needs parselmouth, numpy)"""
import subprocess, sys
import numpy as np, parselmouth, imageio_ffmpeg
from parselmouth.praat import call
SR = 48000
r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", sys.argv[1], "-t", "10", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
x = np.frombuffer(r, np.float32).astype(np.float64).copy()
med = lambda z: (lambda f: np.median(f[f > 0]))(parselmouth.Sound(z, SR).to_pitch(pitch_floor=60, pitch_ceiling=260).selected_array["frequency"])
a, b = float(sys.argv[3]), float(sys.argv[4])
i, j = int(a * SR), int(b * SR)
print("before", round(med(x[i:j]), 1))
y = call(parselmouth.Sound(x[i:j], SR), "Change gender", 60, 260, float(sys.argv[6]) if len(sys.argv) > 6 else 1.03, float(sys.argv[5]), 1.0, 1.0).values[0]
y = np.pad(y, (0, max(0, j - i - len(y))))[: j - i]
y *= np.sqrt((x[i:j] ** 2).mean() / (y ** 2).mean())
y = np.where(np.abs(y) > 0.7, np.sign(y) * (0.7 + 0.25 * np.tanh((np.abs(y) - 0.7) / 0.25)), y)   # no clipping
f = int(0.03 * SR)
w = np.ones(j - i); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f)
x[i:j] = x[i:j] * (1 - w) + y * w
print("after", round(med(x[i:j]), 1))
parselmouth.Sound(np.clip(x, -1, 1), SR).save(sys.argv[2], "WAV")
