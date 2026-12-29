"""Clip 27: Marco's line from the Flow clip (156 Hz) lowered to his usual pitch (about 105 Hz) and heard through the phone speaker.
python tools/clip27_sound.py IN.wav OUT.wav   (needs parselmouth, numpy, scipy)"""
import sys

import numpy as np
import parselmouth
from parselmouth.praat import call
from scipy.signal import butter, sosfiltfilt

s = parselmouth.Sound(sys.argv[1])
x, fs = s.values[0].copy(), int(s.sampling_frequency)
a, b = 7.36, 8.44
y = call(s.extract_part(a, b), "Change gender", 75, 300, 0.92, 108, 0.9, 1.0).values[0]
n = int((b - a) * fs)
y = np.pad(y, (0, max(0, n - len(y))))[:n]
y = sosfiltfilt(butter(2, [330, 3600], "bandpass", fs=fs, output="sos"), y)
y = np.tanh(y / np.abs(y).max() * 1.6) * .42
w = np.clip(np.minimum(np.arange(n), n - np.arange(n)) / (.05 * fs), 0, 1)
i = int(a * fs)
x[i:i + n] = x[i:i + n] * (1 - w) + y * w
parselmouth.Sound(x, fs).save(sys.argv[2], "WAV")
