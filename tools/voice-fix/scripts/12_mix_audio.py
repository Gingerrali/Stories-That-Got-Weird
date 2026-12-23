"""Rebuild the soundtrack: original vocal stem with every dialogue segment replaced by its
converted version, the background stem gently levelled, and a quiet ducked music bed.

usage: 12_mix_audio.py CONV_DIR OUT_WAV [--music music.wav] [--identity]
  --identity  : use the original segment audio instead of converted (pipeline self-test)
"""
import sys, json, os, argparse
import numpy as np, soundfile as sf, librosa
from scipy.ndimage import uniform_filter1d

ap = argparse.ArgumentParser()
ap.add_argument("conv_dir"); ap.add_argument("out")
ap.add_argument("--music", default=None)
ap.add_argument("--music_db", type=float, default=-21.0, help="music level vs. average dialogue level")
ap.add_argument("--identity", action="store_true")
ap.add_argument("--no_level_bg", action="store_true")
args = ap.parse_args()

sr = 44100
segs = json.load(open("segments.json"))
V, s1 = sf.read("sep/htdemucs_ft/orig44/vocals.wav", dtype="float32")
B, s2 = sf.read("sep/htdemucs_ft/orig44/no_vocals.wav", dtype="float32")
assert s1 == sr and s2 == sr
n = len(V)
Vn = V.copy()

def rms(x):
    return float(np.sqrt(np.mean(np.square(x)) + 1e-12))

def active_rms(x, frame=1024):
    """RMS over the louder half of frames (ignores silence padding)."""
    if len(x) < frame:
        return rms(x)
    fr = librosa.util.frame(x, frame_length=frame, hop_length=frame // 2)
    e = np.sqrt(np.mean(fr ** 2, axis=0))
    top = np.sort(e)[len(e) // 2:]
    return float(np.sqrt(np.mean(top ** 2)) + 1e-9)

# per-line target levels: keep each line's dynamics but compress the spread 2:1 around the median
orig_levels = []
for s in segs:
    a, b = int(s["a"] * sr), int(s["b"] * sr)
    orig_levels.append(active_rms(V[a:b].mean(1)))
med = float(np.median(orig_levels))
missing = []
xf = int(0.03 * sr)
for s, lvl in zip(segs, orig_levels):
    a, b = int(s["a"] * sr), int(s["b"] * sr)
    L = b - a
    orig = V[a:b]
    if args.identity:
        c = orig.mean(1)
    else:
        p = os.path.join(args.conv_dir, s["id"] + ".wav")
        if not os.path.exists(p):
            missing.append(s["id"]); continue
        c, csr = sf.read(p, dtype="float32")
        if c.ndim > 1:
            c = c.mean(1)
        if csr != sr:
            c = librosa.resample(c, orig_sr=csr, target_sr=sr)
    if len(c) < L:
        c = np.pad(c, (0, L - len(c)))
    c = c[:L]
    target = med * (lvl / med) ** 0.5
    c = c * (target / active_rms(c))
    # keep the original left/right balance of this line
    lr = np.array([rms(orig[:, 0]), rms(orig[:, 1])])
    lr = lr / (lr.mean() + 1e-12)
    c2 = c[:, None] * lr[None, :]
    w = np.ones(L)
    k = min(xf, L // 4)
    w[:k] = np.linspace(0, 1, k)
    w[L - k:] = np.linspace(1, 0, k)
    Vn[a:b] = orig * (1 - w[:, None]) + c2 * w[:, None]
if missing:
    print("WARNING missing converted segments:", missing)

# gentle background levelling: pull slow loudness swings 40% toward the median, max +/-5 dB
if not args.no_level_bg:
    hop = 441
    env = np.sqrt(uniform_filter1d((B.mean(1) ** 2), size=int(1.5 * sr))[::hop] + 1e-10)
    db = 20 * np.log10(env)
    ref = np.median(db[db > np.percentile(db, 10)])
    gain_db = np.clip(-(db - ref) * 0.4, -5, 5)
    gain_db = uniform_filter1d(gain_db, size=int(0.6 * sr / hop))
    g = np.interp(np.arange(n), np.arange(len(gain_db)) * hop, 10 ** (gain_db / 20))
    B = B * g[:, None].astype(np.float32)

mix = Vn + B

if args.music:
    M, msr = sf.read(args.music, dtype="float32")
    M = M[:n] if len(M) >= n else np.pad(M, ((0, n - len(M)), (0, 0)))
    speech = np.zeros(n, dtype=np.float32)
    for s in segs:
        speech[int(s["a"] * sr):int(s["b"] * sr)] = 1.0
    duck = 1.0 - 0.45 * uniform_filter1d(speech, size=int(0.5 * sr))  # about -5 dB under dialogue
    dlg = med
    m_rms = rms(M[M.any(1)]) if M.any() else 1.0
    M = M * (dlg * 10 ** (args.music_db / 20) / m_rms) * duck[:, None]
    mix = mix + M

peak = np.abs(mix).max()
print(f"segments={len(segs)} peak={peak:.3f} median line rms={med:.4f}")
sf.write(args.out, mix.astype(np.float32), sr, subtype="FLOAT")
