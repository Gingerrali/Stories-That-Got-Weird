"""Clip 32, part 1 (0-3 s): Flow gave the officer human arms. The skin colour is unique in the picture, so the arms are
recoloured to the white of the characters and the grooves between the fingers are closed.
Part 2 (6-10 s): the thin line above the hero's eye is removed.
Usage: python clip32_fix.py PART1 PART2 DST"""
import subprocess, sys
import numpy as np
import imageio_ffmpeg
from scipy.ndimage import gaussian_filter, grey_closing, binary_opening, binary_propagation, binary_dilation, binary_erosion, binary_fill_holes, label

W, H, FF = 640, 360, imageio_ffmpeg.get_ffmpeg_exe()
CUT = 74


def load(src):
    r = subprocess.run([FF, "-v", "error", "-i", src, "-vf", "scale=640:360:in_color_matrix=bt601", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3).astype(np.float32)


def disk(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r + 1


def white(f):
    r, g, b = (f[..., q] for q in range(3))
    lum = 0.30 * r + 0.59 * g + 0.11 * b
    warm = gaussian_filter(r - b, 1.2) / np.maximum(gaussian_filter(lum, 1.2), 25)   # the colour is stored at half size: smooth it first
    core = binary_opening((warm > 0.16) & (lum > 60), iterations=2)
    lab, k = label(core)
    if k:
        size = np.bincount(lab.ravel())
        core = np.isin(lab, [i for i in range(1, k + 1) if size[i] > 80])
    core = binary_propagation(core, mask=(warm > 0.05) & (lum > 75) & binary_dilation(core, iterations=12))
    core = binary_fill_holes(core)
    near = gaussian_filter(binary_dilation(core, iterations=3).astype(np.float32), 1.0)
    a = np.clip(warm / 0.05, 0, 1) * near                                            # how much of the pixel is skin
    a = np.maximum(gaussian_filter(a, 0.8), gaussian_filter(core.astype(np.float32), 0.8))
    # skin 60..205 -> the white of the bodies in this light; dark pixels stay dark
    t = np.clip((lum - 60) / 145, 0, 1.05)
    L = np.where(lum > 60, 92 + 140 * t ** 0.85, lum * 92 / 60)
    C = grey_closing(L, footprint=disk(4))
    C = gaussian_filter(C, 1.2)
    inside = np.clip(gaussian_filter(binary_erosion(core, iterations=3).astype(np.float32), 1.5), 0, 1)
    L = L * (1 - inside) + C * inside                                                # close the grooves only inside the hand
    c = np.stack([L * 0.965, L * 0.995, L], -1)
    a = a[..., None]
    return f * (1 - a) + np.minimum(c, 240) * a


def no_brow(f):
    """Part 2: a thin line like an eyebrow lies on the hero's eye. A closing removes thin dark lines and keeps the round eye."""
    y0, x0 = 60, 120
    g = f[y0:240, x0:290].mean(-1)
    lab, k = label(binary_opening(g < 95, structure=disk(3)))
    best = None
    for i in range(1, k + 1):
        yy, xx = np.nonzero(lab == i)
        if 60 < len(yy) < 420 and 30 < xx.mean() < 125 and np.ptp(yy) < 26 and np.ptp(xx) < 26:
            if best is None or yy.mean() + y0 < best[0]:         # the eye is above the open mouth
                best = (yy.mean() + y0, xx.mean() + x0, len(yy))
    if best is None:
        return f, None
    cy, cx, _ = best
    Y, X = np.mgrid[0:H, 0:W]
    m = ((np.abs(X - cx - 1) < 17) & (Y < cy - 1) & (Y > cy - 17)).astype(np.float32)
    m = np.maximum(m, (X > cx + 28) & (X < cx + 62) & (Y < cy - 3) & (Y > cy - 20))   # the same line at the far eye
    m = np.clip(gaussian_filter(m.astype(np.float32), 1.2), 0, 1)[..., None]
    a, b, c, d = int(cy) - 40, int(cy) + 30, int(cx) - 40, int(cx) + 75
    p = f[a:b, c:d]
    q = np.stack([gaussian_filter(grey_closing(p[..., i], footprint=disk(3)), 0.6) for i in range(3)], -1)
    # only where the closing really removed a line: the eye itself is not touched
    out = f.copy()
    diff = np.clip((q - p).mean(-1) / 6, 0, 1)
    diff = np.clip(gaussian_filter(diff, 0.8) * 1.6, 0, 1)[..., None]
    out[a:b, c:d] = p * (1 - m[a:b, c:d] * diff) + q * m[a:b, c:d] * diff
    return out, best


def join(part1, part2, dst):
    v = load(part1)[:144]
    for n in range(CUT):
        v[n] = white(v[n])
    w = load(part2)[:96].copy()
    miss = []
    for n in range(len(w)):
        w[n], e = no_brow(w[n])
        if e is None:
            miss.append(n)
    print("without a round eye (blink):", miss)
    v = np.concatenate([v, w])
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "640x360", "-r", "24", "-i", "-", "-i", part1, "-i", part2,
                          "-filter_complex", "[1:a]atrim=0:6,asetpts=N/SR/TB,afade=t=out:st=5.97:d=0.03[a];[2:a]atrim=0:4,asetpts=N/SR/TB,afade=t=in:d=0.03[b];[a][b]concat=n=2:v=0:a=1[s];"
                          "[0:v]scale=out_color_matrix=bt709:out_range=tv[p]", "-map", "[p]", "-map", "[s]",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", "10", dst], stdin=subprocess.PIPE)
    p.stdin.write(np.clip(v, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()


if __name__ == "__main__":
    join(*sys.argv[1:4])
