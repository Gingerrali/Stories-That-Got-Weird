# -*- coding: utf-8 -*-
"""Звукът и устата на клип 32 (желанието във ваната), 10 сек.
   python sound_wish_clip32.py <clip32-voice.mp4> <целият звук.wav> <само героят.wav> <устата.npy>
   Гласът е на героя от Flow (кратък клип, 6 кредита) и не се променя, само петте части се слагат на местата им.
   Дъхът, духването, пукането на свещта и трите почуквания отдясно са направени с числа, без чужди звуци.
   Устата: във видеото с гласа се мери колко е отворена и широка във всеки кадър, за да говори и тук по същия начин."""
import subprocess, sys
import imageio_ffmpeg, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, sosfiltfilt
FF = imageio_ffmpeg.get_ffmpeg_exe(); SR, FPS = 48000, 24; N = SR * 10; rng = np.random.default_rng(32)
AT = (.75, 1.58, 3.95, 4.92, 5.86)  # Okay. | Make a wish. | Somebody. | Anybody. | Not the police.
OUT_T, KNOCKS = 7.30, (8.45, 8.75, 9.05)  # същите времена като в animate_wish_clip32.py
band = lambda x, lo, hi, n=2: sosfiltfilt(butter(n, [lo, hi], 'band', fs=SR, output='sos'), x)
db = lambda v: 10 ** (v / 20)
raw = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', sys.argv[1], '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float64) / 32768
# --- петте части
h = 480; e = 20 * np.log10(np.sqrt((raw[:len(raw) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-7); on = e > -43; seg = []
for k in np.flatnonzero(on):
    if seg and k - seg[-1][1] <= 17: seg[-1][1] = k
    else: seg.append([k, k])
seg = [(max(0, a * h - 1900), min(len(raw), (b + 1) * h + 3400)) for a, b in seg if b - a > 12]; print('части:', [(round(a / SR, 2), round(b / SR, 2)) for a, b in seg]); assert len(seg) == 5
voice = np.zeros(N); place = []
for (a, b), t in zip(seg, AT):
    x = raw[a:b].copy(); f = np.linspace(0, 1, 480); x[:480] *= f; x[-1400:] *= np.linspace(1, 0, 1400) ** .7; i = int(t * SR); voice[i:i + len(x)] += x; place.append((t, t + (b - a) / SR, a / SR))
print('на място:', [(round(a, 2), round(b, 2)) for a, b, _ in place]); assert place[-1][1] < 6.95 and all(p[1] <= q[0] + .06 for p, q in zip(place, place[1:]))
# --- стаята, свещта, дъхът
fx = np.zeros((N, 2)); white = rng.standard_normal(N); room = sosfiltfilt(butter(1, 420, 'low', fs=SR, output='sos'), white); fx += (room / room.std() * db(-59))[:, None]
t = np.arange(N) / SR
for k in np.cumsum(rng.exponential(.33, 40)):
    if .1 < k < OUT_T - .3:
        n = int(.012 * SR); i = int(k * SR); fx[i:i + n] += (band(rng.standard_normal(n + 400), 1400, 5200)[200:200 + n] * np.exp(-np.arange(n) / (.0016 * SR)) * db(rng.uniform(-49, -41)))[:, None]
def breath(a, b, peak, lo, hi, level):
    x = band(rng.standard_normal(N), lo, hi); env = np.interp(t, [a, a + (b - a) * peak, b], [0, 1, 0], 0, 0) ** 1.4; return x / x.std() * env * db(level)
puff = breath(6.93, 7.10, .6, 700, 3600, -41) + breath(7.13, 7.46, .28, 260, 2600, -25) + breath(7.13, 7.40, .25, 2600, 6500, -37); fx += puff[:, None]
# --- почукванията: дърво, отдясно, малко през стаята
dry = np.zeros(N)
for n, k in enumerate(KNOCKS):
    m = int(.3 * SR); u = np.arange(m) / SR; g = (1, .84, .95)[n]; d = 1 + .02 * (n - 1)
    x = sum(a * np.sin(2 * np.pi * f * d * u + p) * np.exp(-u / q) for f, a, q, p in ((118, 1., .050, 0), (196, .85, .038, .4), (342, .55, .024, 1.), (655, .30, .013, 2.), (1180, .12, .007, .3)))
    x += band(rng.standard_normal(m), 400, 2600) * np.exp(-u / .004) * .5; x *= np.clip(u / .0008, 0, 1); i = int(k * SR); dry[i:i + m] += x / np.abs(x).max() * g
dry = sosfiltfilt(butter(1, 1900, 'low', fs=SR, output='sos'), dry); dry *= db(-10.5) / np.abs(dry).max(); m = int(.45 * SR); u = np.arange(m) / SR
for c, (gain, wet) in enumerate(((.52, .13), (1., .10))):
    ir = band(rng.standard_normal(m), 150, 2400) * np.exp(-u / .085); ir /= np.sqrt((ir ** 2).sum()); fx[:, c] += dry * gain + fftconvolve(dry, ir)[:N] * wet * 3
mix = fx + voice[:, None]; assert np.abs(mix).max() < .98, np.abs(mix).max(); f = np.clip(t / .02, 0, 1); mix *= (f * f[::-1])[:, None]
wavfile.write(sys.argv[2], SR, (mix * 32767).round().astype(np.int16)); wavfile.write(sys.argv[3], SR, (voice * 32767).round().astype(np.int16))
# --- устата във видеото с гласа: най-долното тъмно петно под очите; затворената е 74 x 9 пиксела при 1280x720
from scipy.ndimage import label
v = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', sys.argv[1], '-vf', 'scale=1280:720:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 720, 1280)
size = []
for im in v:
    box = im[230:440, 540:700] < 95; lab, n = label(box); best = (-1, 74., 9.)
    for q in range(1, n + 1):
        ys, xs = np.where(lab == q)
        if len(ys) > 120 and ys.mean() > best[0]: best = (ys.mean(), float(np.ptp(xs) + 1), float(np.ptp(ys) + 1))
    size.append(best[1:])
size = np.array(size); wide, high = size[:, 0] / 74, np.clip((size[:, 1] - 9.5) / 2 * .75 / 13, 0, 1); OPEN, WIDE = np.zeros(N // (SR // FPS)), np.ones(N // (SR // FPS))
for i in range(len(OPEN)):
    for a, b, src in place:
        if a - .04 <= i / FPS <= b + .06: k = (i / FPS - a + src) * FPS; OPEN[i] = np.interp(k, np.arange(len(high)), high); WIDE[i] = np.interp(k, np.arange(len(wide)), wide)
np.save(sys.argv[4], np.array([OPEN, np.clip(WIDE, .45, 1.12)])); print('най-отворена уста:', OPEN.max().round(2), 'кадри с отворена уста:', int((OPEN > .05).sum()))
