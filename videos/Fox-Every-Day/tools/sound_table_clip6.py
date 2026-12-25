# -*- coding: utf-8 -*-
"""Звукът на масата за петима (клип 6), 10 сек, без Flow.
   python sound_table_clip6.py <дъщерята.wav> <дядо.wav> <целият звук.wav> <само дядо.wav>
   Дъщерята минава през „телефонен“ филтър. Тишината е с шума на стаята от вечерята (клип 8). Лъжицата и чиниите са направени с числа, без чужди звуци.
   Файлът „само дядо“ движи устата му в animate_table_clip6.py."""
import subprocess, sys
from pathlib import Path
import imageio_ffmpeg, numpy as np
from scipy.signal import butter, sosfiltfilt
from scipy.io import wavfile
FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; N = SR * 10
HERE = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(6)
DAUGHTER_AT, GRANDPA_AT, CLINKS = .75, 3.25, (6.50, 7.26, 8.02)
def load(p):
    r = subprocess.run([FF, '-v', 'error', '-i', str(p), '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.int16).astype(np.float64) / 32768
def trim(x):
    e = np.sqrt(np.convolve(x * x, np.ones(480) / 480, 'same')); k = np.flatnonzero(e > e.max() * .03)
    x = x[max(0, k[0] - 480):k[-1] + 1900].copy(); f = np.linspace(0, 1, 240); x[:240] *= f; x[-240:] *= f[::-1]; return x
def level(x, db):
    f = x[:len(x) // 960 * 960].reshape(-1, 960); e = np.sqrt((f * f).mean(1)); return x * 10 ** (db / 20) / np.sqrt((e[e > e.max() * .2] ** 2).mean())
def put(track, x, at, longest):
    assert len(x) / SR <= longest, f'репликата е {len(x) / SR:.2f} сек, а мястото е {longest}'
    i = int(at * SR); track[i:i + len(x)] += x; return at, at + len(x) / SR
def speech(x):  # само звучащите части
    f = x[:len(x) // 2048 * 2048].reshape(-1, 2048); e = np.sqrt((f * f).mean(1)); return f[e > e.max() * .25]
def spectrum(x): f = speech(x) * np.hanning(2048); return (np.abs(np.fft.rfft(f)) ** 2).mean(0)
def match(x, ref):
    """Прави тембъра като в клиповете от Flow: разлика в спектъра по третинооктави, най-много 5 dB."""
    F = np.fft.rfftfreq(2048, 1 / SR); c = 125 * 2 ** (np.arange(0, 19) / 3); band = lambda s: np.array([s[(F > q / 1.19) & (F < q * 1.19)].mean() for q in c])
    a, b = band(spectrum(x)), band(spectrum(ref)); g = 10 * np.log10(b / b.sum()) - 10 * np.log10(a / a.sum()); g = np.convolve(np.pad(g, 1, 'edge'), [.25, .5, .25], 'valid'); g = np.clip(g, -4, 5)
    X = np.fft.rfft(x, len(x) + SR); f = np.fft.rfftfreq(len(x) + SR, 1 / SR); print('тембър, dB:', dict(zip(c.round().astype(int).tolist(), g.round(1).tolist())))
    return np.fft.irfft(X * 10 ** (np.interp(np.log2(np.maximum(f, 20)), np.log2(c), g) / 20))[:len(x)]
REF = np.concatenate([load(HERE / 'clips/clip8.mp4')[int(2.0 * SR):int(7.6 * SR)], load(HERE / 'clips/clip7.mp4')[int(5.4 * SR):int(7.2 * SR)]])
daughter, grandpa = level(trim(load(sys.argv[1])), -17), level(match(trim(load(sys.argv[2])), REF), -14)
phone = sosfiltfilt(butter(4, [380, 3200], 'band', fs=SR, output='sos'), daughter); phone = level(np.tanh(phone * 5) / 5, -17)
soft = lambda x, k=.55, r=.32: np.where(np.abs(x) > k, np.sign(x) * (k + r * np.tanh((np.abs(x) - k) / r)), x); grandpa = soft(grandpa)  # меко ограничаване на върховете
d, g = np.zeros(N), np.zeros(N)
print('дъщерята %.2f-%.2f' % put(d, phone, DAUGHTER_AT, 2.25), '| дядо %.2f-%.2f' % put(g, grandpa, GRANDPA_AT, 2.7))
# шумът на стаята: същият спектър като в тихата част на вечерята, но без повторения
q = load(HERE / 'clips/clip8.mp4')[int(4.15 * SR):int(5.25 * SR)]; W = 4096; win = np.hanning(W)
mag = np.sqrt(np.mean([np.abs(np.fft.rfft(q[i:i + W] * win)) ** 2 for i in range(0, len(q) - W, W // 2)], 0)); room = np.zeros(N + 2 * W)
for i in range(0, N + W, W // 2): room[i:i + W] += np.fft.irfft(mag * np.exp(2j * np.pi * rng.random(len(mag)))) * win
room = room[W:W + N]; room *= np.sqrt((q * q).mean() / (room * room).mean())
def ring(freqs, decay, db, thud):
    t = np.arange(int(.4 * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * f * t + rng.random() * 6) * np.exp(-t / (decay * (freqs[0][0] / f) ** .6)) for f, a in freqs) + thud * np.sin(2 * np.pi * 190 * t) * np.exp(-t / .03)
    x *= np.clip(t / .0012, 0, 1); return x / np.abs(x).max() * 10 ** (db / 20)
fx = np.zeros(N)
s = ring([(2650, 1), (5150, .5), (7900, .25)], .035, -31, .8); i = int(.62 * SR); fx[i:i + len(s)] += s
for n, t in enumerate(CLINKS):
    k = 1 + .035 * n
    for dt, db in ((0, -21), (.055, -29)):
        s = ring([(1980 * k, 1), (3270 * k, .7), (4890 * k, .45), (6900 * k, .2)], .055, db, 1.1); i = int((t + dt) * SR); fx[i:i + len(s)] += s
fx = sosfiltfilt(butter(2, 7000, 'low', fs=SR, output='sos'), fx)
mix = d + g + room + fx; assert np.abs(mix).max() < .98, np.abs(mix).max()
fade = np.clip(np.arange(N) / (SR * .02), 0, 1); mix *= fade * fade[::-1]
for p, x in ((sys.argv[3], mix), (sys.argv[4], g)): wavfile.write(p, SR, np.repeat((x * 32767).round().astype(np.int16)[:, None], 2, 1))
