"""Trial of a tighter opening for Two Puppies, cut from clips 1-5 (0 credits).

Nothing in ../clips or in Two-Puppies-FULL.mp4 is changed.
Usage: ~/.stories-tools/venv/bin/python make_trial.py
Writes start-A-sounds.mp4 (natural sounds, no music) and start-B-music.mp4 (the same + quiet music).

Every picture line: clip, first and last second inside the clip, (zoom from, zoom to, centre x, centre y).
Sound comes with its picture unless `mute`; VO lines lay speech from another place of a clip.
All music and added sounds are made here with numpy, so there is no licence to check.
"""
import subprocess
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from scipy.signal import butter, sosfilt, lfilter

FF = imageio_ffmpeg.get_ffmpeg_exe()
HERE = Path(__file__).resolve().parent
CLIPS = HERE.parent / "clips"
FPS, SR, SW, SH, W, H = 24, 48000, 640, 360, 1280, 720
rng = np.random.default_rng(7)

WIDE = (1.0, 1.0, .5, .5)
EDL = [
    # name, clip, start, end, camera, mute picture sound
    ("bowl",     1,  0.500,  3.500, (1.00, 1.05, .45, .60), False),
    ("push",     1,  3.917,  6.167, (1.22, 1.30, .42, .62), False),
    ("point",    2,  1.792,  2.917, (1.00, 1.04, .45, .55), True),
    ("brand",    2,  5.083,  6.542, WIDE, False),
    ("dog",      2,  7.250,  9.000, (1.00, 1.06, .62, .50), False),
    ("snores",   3,  1.458,  5.167, (1.00, 1.05, .58, .50), False),
    ("quiet",    3,  5.167,  6.958, (1.28, 1.32, .66, .42), False),
    ("back",     3,  8.500,  9.667, (1.18, 1.22, .38, .60), False),
    ("views",    4,  0.167,  4.750, (1.00, 1.05, .55, .55), False),
    ("aside",    4,  4.917,  6.000, WIDE, False),
    ("adopt",    4,  7.167,  9.042, WIDE, False),
    ("board",    5,  1.125,  3.583, (1.00, 1.04, .55, .50), False),
    ("tomorrow", 5,  4.292,  6.917, WIDE, False),
    ("cuddle",   5,  7.125,  9.792, (1.00, 1.08, .50, .62), False),
]
# speech laid over another picture: picture name, seconds after its start, clip, from, to
VO = [("push", .55, 1, 7.36, 9.02), ("point", .16, 2, 3.36, 4.16)]


def load(n):
    p = str(CLIPS / f"clip{n + 1}.mp4")  # numbers here are from before the new clip 1
    v = subprocess.run([FF, "-loglevel", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True, check=True).stdout
    a = subprocess.run([FF, "-loglevel", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(v, np.uint8).reshape(-1, SH, SW, 3), np.frombuffer(a, np.float32).reshape(-1, 2).copy()


def weights(start, size, n_in, n_out):
    """Lanczos-3 rows that read `size` pixels from `start` and write n_out pixels."""
    c = start + (np.arange(n_out) + .5) * size / n_out - .5
    i = np.floor(c).astype(int)[:, None] + np.arange(-2, 4)
    d = c[:, None] - i
    w = np.sinc(d) * np.sinc(d / 3)
    w /= w.sum(1, keepdims=True)
    m = np.zeros((n_out, n_in), np.float32)
    np.add.at(m, (np.repeat(np.arange(n_out), 6), np.clip(i, 0, n_in - 1).ravel()), w.ravel())
    return m


def zoomed(img, x, y, w, h):
    f = img.astype(np.float32)
    f = np.tensordot(weights(y, h, SH, H), f, (1, 0))              # H x SW x 3
    f = np.tensordot(f, weights(x, w, SW, W), (1, 1))              # H x 3 x W
    return np.clip(f.transpose(0, 2, 1) + .5, 0, 255).astype(np.uint8)


def db(x):
    return 10 ** (x / 20)


def level(x, win=.03):
    n = int(win * SR)
    e = np.convolve((x ** 2).mean(1), np.ones(n) / n, "same")
    return 20 * np.log10(np.sqrt(e) + 1e-6)


def lift_quiet(x):
    """Bring the quiet natural sounds of the clip (licking, bowl, snoring) up; speech and pure hiss stay."""
    g = np.interp(level(x), [-60, -47, -41, -30, -22, 0], [0, 0, 9, 11, 0, 0])
    n = int(.06 * SR)
    return x * db(np.convolve(g, np.ones(n) / n, "same"))[:, None]


def fade(x, t=.012):
    n = min(int(t * SR), len(x) // 2)
    r = np.linspace(0, 1, n)[:, None]
    x = x.copy()
    x[:n] *= r
    x[-n:] *= r[::-1]
    return x


clips = {n: load(n) for n in range(1, 6)}
frames, at, t = [], {}, 0
for name, c, a, b, cam, mute in EDL:
    f0, f1 = round(a * FPS), round(b * FPS)
    at[name] = t / FPS
    z0, z1, cx, cy = cam
    for k in range(f0, f1):
        u = (k - f0) / max(1, f1 - f0 - 1)
        z = z0 + (z1 - z0) * u
        w, h = SW / z, SH / z
        x = min(max(cx * SW - w / 2, 0), SW - w)
        y = min(max(cy * SH - h / 2, 0), SH - h)
        frames.append(zoomed(clips[c][0][k], x, y, w, h))
    t += f1 - f0
total = t / FPS
N = round(total * SR)

base = np.zeros((N, 2))


def lay(x, sec, gain=0., into=None):
    into = base if into is None else into
    i = round(sec * SR)
    x = x if x.ndim == 2 else np.repeat(x[:, None], 2, 1)
    m = min(len(x), N - i)
    if m > 0:
        into[i:i + m] += x[:m] * db(gain)


speech = np.zeros((N, 2))
for name, c, a, b, cam, mute in EDL:
    if not mute:
        f0, f1 = round(a * FPS), round(b * FPS)
        lay(fade(lift_quiet(clips[c][1][f0 * SR // FPS:f1 * SR // FPS])), at[name], into=speech)
for name, off, c, a, b in VO:
    lay(fade(clips[c][1][round(a * SR):round(b * SR)], .02), at[name] + off, into=speech)
base += speech

# --- quiet room so that no moment is dead silent -----------------------------------------------
white = rng.standard_normal((N, 2))
room = sosfilt(butter(2, [90, 900], "band", fs=SR, output="sos"), white, axis=0)
room /= np.sqrt((room ** 2).mean())
base += room * db(-42)


# --- small natural sounds, each one on an action ------------------------------------------------
def modal(freqs, decays, dur, amps):
    tt = np.arange(round(dur * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt / d) for f, d, a in zip(freqs, decays, amps))


def norm(x, peak_db):
    return x / np.abs(x).max() * db(peak_db)


bowl = modal([612, 1488, 2710, 4130], [.22, .16, .09, .05], .7, [1, .6, .35, .15])
scrape_n = round(.42 * SR)
scrape = sosfilt(butter(2, [700, 3200], "band", fs=SR, output="sos"), rng.standard_normal(scrape_n))
scrape *= np.hanning(scrape_n) * (1 + .5 * np.sin(2 * np.pi * 31 * np.arange(scrape_n) / SR))
beep = np.sin(2 * np.pi * 1180 * np.arange(round(.11 * SR)) / SR) * np.hanning(round(.11 * SR)) ** .4


def thump():
    m = round(.12 * SR)
    tt = np.arange(m) / SR
    return np.sin(2 * np.pi * (95 - 180 * tt) * tt) * np.exp(-tt / .03)


lay(norm(scrape, -27), at["push"] + .12)
lay(norm(bowl, -27), at["push"] + .16)
for k in range(5):                                   # Butter wags: she must mean him!
    lay(norm(thump(), -23), at["point"] + .12 + k * .19)
for k in range(4):
    lay(norm(thump(), -25), at["dog"] + 1.02 + k * .19)
lay(norm(beep, -24), at["views"] + .02)              # the phone starts recording
lay(norm(beep, -24), at["views"] + .17)
lay(norm(beep, -26), at["adopt"] + 1.72)             # and stops
chalk = clips[5][1][round(.02 * SR):round(.42 * SR)]
lay(fade(chalk), at["board"] + .02, 12)


# --- quiet music (version B): plucked strings, then a few slow soft notes ------------------------
def pluck(midi, dur, bright=.5):
    f = 440 * 2 ** ((midi - 69) / 12)
    p = int(SR / f)
    n = round(dur * SR)
    burst = np.zeros(n)
    burst[:p] = rng.uniform(-1, 1, p)
    burst = lfilter([bright], [1, bright - 1], burst)
    a = np.zeros(p + 2)
    a[0], a[p], a[p + 1] = 1, -.4965, -.4965
    y = lfilter([1], a, burst)
    y = y / (np.abs(y).max() + 1e-9)
    n2 = min(n, int(.03 * SR))
    y[-n2:] *= np.linspace(1, 0, n2)
    return y


def bell(midi, dur):
    f = 440 * 2 ** ((midi - 69) / 12)
    tt = np.arange(round(dur * SR)) / SR
    y = sum(a * np.sin(2 * np.pi * f * k * tt) * np.exp(-tt * d) for k, a, d in ((1, 1, 1.6), (2, .28, 2.6), (3, .1, 4.5)))
    return y * np.minimum(1, tt / .008) * np.minimum(1, (tt[-1] - tt) / .08)


music = np.zeros((N, 2))
step = 60 / 116 / 2
bars = [(48, (64, 67, 72)), (45, (64, 69, 72)), (53, (65, 69, 72)), (55, (62, 67, 71))]   # C Am F G


def playful(t0, t1, first=0):
    k = first
    while t0 + (k - first) * step < t1 - .05:
        s = t0 + (k - first) * step
        root, ch = bars[(k // 8) % 4]
        i = k % 8
        if i in (0, 4):
            lay(pluck(root if i == 0 else root + 7, .8, .35), s, -3, music)
        if i in (2, 6):
            for q, m in enumerate(ch):
                lay(pluck(m, .45), s + q * .006, -8, music)
        if i in (3, 5, 7) and (k // 8) % 2 == 0:
            lay(pluck((76, 79, 76)[(i - 3) // 2], .4, .6), s, -9, music)
        k += 1
    cut = round(t1 * SR)
    m = round(.05 * SR)
    music[cut - m:cut] *= np.linspace(1, 0, m)[:, None]
    music[cut:] = 0


playful(0.0, at["dog"] + .12)                        # stops dead for "He's a dog."
playful(at["snores"], at["adopt"] + 1.80, 8)
slow = [(0, 60), (0, 67), (.9, 72), (1.8, 71), (2.7, 57), (2.7, 64), (3.6, 72), (4.5, 69), (5.2, 53), (5.2, 65), (6.0, 72), (6.8, 76)]
for s, m in slow:                                    # nobody asked about Butter
    lay(bell(m, 2.6), at["board"] + .25 + s, -4, music)

talk = level(speech, .15)
duck = np.interp(talk, [-34, -20], [0, -7])
n = round(.18 * SR)
duck = np.convolve(duck, np.ones(n) / n, "same")
active = music[np.abs(music).max(1) > 1e-4]
music *= db(-27) / np.sqrt((active ** 2).mean())
music *= db(duck)[:, None]


def write(track, name):
    x = np.tanh(track * 1.0) if np.abs(track).max() > .97 else track
    wav = HERE / "tmp.f32"
    x.astype(np.float32).tofile(wav)
    cmd = [FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(wav),
           "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", "-shortest", str(HERE / name)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close()
    assert p.wait() == 0
    wav.unlink()


write(base, "start-A-sounds.mp4")
write(base + music, "start-B-music.mp4")
print("length", round(total, 2))
for k, v in at.items():
    print(f"{v:6.2f}  {k}")
