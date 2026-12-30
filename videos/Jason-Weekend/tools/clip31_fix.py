"""Clip 31 without credits: the hero's hands stay behind his back (frames 9-32) and the officer's hand has no separate fingers.

The head is always the clip's own; the body under it comes from the same clip, from frames where both arms are behind the
back, in the same light (neutral or red). Run: python clip31_fix.py clips/sources/clip31-v1.mp4 OUT.mp4 [--preview DIR]
"""
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import minimize

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 640, 360
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def load(p):
    raw = subprocess.run([FF, "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)


TH = np.r_[np.arange(180, 361, 4), np.arange(4, 48, 4), np.arange(136, 180, 4)] * np.pi / 180  # the outline without the neck
RATIO = 68.0 / 74.0


def head_ellipse(f, start):
    """The ellipse whose outline has the strongest step from the bright head to the dark car (green: red light does not disturb it)."""
    g = gaussian_filter(np.minimum(f[..., 1], 120), 0.8)

    def score(q):
        cx, cy, rx = q
        r = 0
        for k, w in ((-3, 1), (3, -1)):
            r = r + w * map_coordinates(g, [cy + (rx * RATIO + k) * np.sin(TH), cx + (rx + k) * np.cos(TH)], order=1, mode="nearest")
        return -np.clip(r, 0, 60).mean()

    q = min((minimize(score, np.add(start, d), method="Nelder-Mead", options=dict(xatol=0.05, fatol=0.01, initial_simplex=np.add(start, d) + np.array(
        [[0, 0, 0], [3, 0, 0], [0, 3, 0], [0, 0, 2]]))) for d in ((0, 0, 0), (-2, 2, 1), (1, -2, 0))), key=lambda o: o.fun).x
    return q[0], q[1], q[2], q[2] * RATIO


def warp(ref, dx, dy, neck):
    """Moves the body with the head; the bottom edge of the picture stays still."""
    w = np.clip((H - yy) / (H - neck), 0, 1)
    c = [yy - dy * w, xx - dx * w]
    return np.stack([map_coordinates(ref[..., k], c, order=1, mode="nearest") for k in range(3)], -1)


def hands_behind(v):
    E, q = [], (221, 177, 74)
    for n in range(40):
        E.append(head_ellipse(v[n], q))
        q = E[-1][:3]
    E = np.array(E)
    E[1:-1] = (E[:-2] + 2 * E[1:-1] + E[2:]) / 4
    out = v.copy()
    red = np.array([v[n, 110:200, 145:165, 0].mean() - v[n, 110:200, 145:165, 1].mean() for n in range(40)])
    red = np.clip(red / np.percentile(red, 95), 0, 1)
    A0, A1, B = 3, 7, 33
    for n in range(8, 33):
        cx, cy, rx, ry = E[n]
        def body(k):
            return warp(v[k], cx - E[k][0], (cy + ry) - (E[k][1] + E[k][3]), E[k][1] + E[k][3])
        r = red[n]
        a = body(A0) * (1 - r) + body(A1) * r
        t = np.clip((n - 27) / 3, 0, 1)
        new = a * (1 - t) + body(B) * t if t > 0 else a
        # everything under the head's outline, inside the seat area
        d = np.hypot((xx - cx) / rx, (yy - cy) / ry)
        m = np.clip((d - 1.0) * min(rx, ry) / 1.5 + 0.5, 0, 1)
        m *= np.clip((yy - (cy + 0.45 * ry)) / 10, 0, 1) * np.clip((xx - 90) / 8, 0, 1) * np.clip((352 - xx) / 8, 0, 1)
        out[n] = v[n] * (1 - m[..., None]) + new * m[..., None]
    return out, E, red


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    v = load(src)
    out, E, red = hands_behind(v)
    for n in range(0, 40, 3):
        print(n, E[n].round(1), round(float(red[n]), 2))
    try:
        from clip31_hand import smooth_hand
        out = smooth_hand(out, v)
    except ImportError:
        pass
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", src, "-map", "0:v",
                          "-map", "1:a", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", dst], stdin=subprocess.PIPE)
    p.stdin.write(np.clip(out + 0.5, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    sys.exit(p.wait())
