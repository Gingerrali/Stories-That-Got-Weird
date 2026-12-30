"""Clip 33: 0-6 s the wall clock gets a clean face that shows 3:07, a dark spot at the blanket is removed;
6-10 s the thin lines like eyebrows above both eyes are removed. The sound is copied.
Usage: python clip33_fix.py SRC DST"""
import subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter, grey_closing, binary_opening, label, map_coordinates
from scipy.optimize import minimize
from clip32_fix import load, disk, FF, W, H

Y, X = np.mgrid[0:H, 0:W].astype(np.float32)


def clock_at(f, q):
    """Centre and radius: the dark ring between the light face and the wall."""
    g = gaussian_filter(f.mean(-1), 0.5)
    th = np.arange(0, 360, 6) * np.pi / 180

    def score(p):
        s = lambda k: map_coordinates(g, [p[1] + (p[2] + k) * np.sin(th), p[0] + (p[2] + k) * np.cos(th)], order=1, mode="nearest")
        return (s(1.5) - s(-3)).mean()

    return minimize(score, q, method="Nelder-Mead", options=dict(xatol=0.03, fatol=0.01, initial_simplex=np.array(q) + np.array([[0, 0, 0], [2, 0, 0], [0, 2, 0], [0, 0, 1.5]]))).x


def draw_clock(f, cx, cy, r):
    K = 6                                                        # draw 6x bigger, then average
    R = int(r) + 4
    x0, y0 = int(cx) - R, int(cy) - R
    n = 2 * R * K
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    dx, dy = (xx + 0.5) / K + x0 - 0.5 - cx, (yy + 0.5) / K + y0 - 0.5 - cy
    ang, rad = np.arctan2(dx, -dy), np.hypot(dx, dy)

    def bar(a, l0, l1, w):
        u, v = dx * np.sin(a) - dy * np.cos(a), dx * np.cos(a) + dy * np.sin(a)
        return (u > l0) & (u < l1) & (np.abs(v) < w / 2)

    ink = np.zeros((n, n), bool)
    for h in range(12):
        ink |= bar(h * np.pi / 6, r * (0.74 if h % 3 == 0 else 0.80), r * 0.90, 1.7 if h % 3 == 0 else 1.0)
    m, h = 7 * np.pi / 30, (3 + 7 / 60) * np.pi / 6
    ink |= bar(h, -r * 0.14, r * 0.50, 2.4) | bar(m, -r * 0.16, r * 0.74, 1.6) | (rad < 1.9)
    face = rad < r - 0.6
    down = lambda z: z.reshape(2 * R, K, 2 * R, K).mean((1, 3))
    ink, face = gaussian_filter(down(ink.astype(np.float32)), 0.45), gaussian_filter(down(face.astype(np.float32)), 0.5)
    p = f[y0:y0 + 2 * R, x0:x0 + 2 * R]
    clean = np.stack([gaussian_filter(grey_closing(p[..., i], footprint=disk(4)), 2.0) for i in range(3)], -1)
    new = clean * (1 - ink[..., None]) + np.array([38, 46, 48]) * ink[..., None]
    f[y0:y0 + 2 * R, x0:x0 + 2 * R] = p * (1 - face[..., None]) + new * face[..., None]


RX, RY = 15.3, 18.2                                             # the open eye in this close-up


def no_brows(f):
    """Where a thin line lies above an eye: remove the line and paint the eye as the same clean oval."""
    g = f.mean(-1)
    lab, k = label(binary_opening(g < 92, structure=disk(5)))
    out, done = f.copy(), 0
    for i in range(1, k + 1):
        yy, xx = np.nonzero(lab == i)
        if not (250 < len(yy) < 1500 and 120 < xx.mean() < 500 and 80 < yy.mean() < 215 and np.ptp(yy) < 48 and 18 < np.ptp(xx) < 40):
            continue
        cy, cx = yy.mean(), xx.mean()
        a, b, c, d = int(cy) - 60, int(cy) + 50, int(cx) - 60, int(cx) + 60
        p, gy, gx = f[a:b, c:d], Y[a:b, c:d], X[a:b, c:d]
        q = np.stack([grey_closing(p[..., j], footprint=disk(6)) for j in range(3)], -1)
        diff = (q - p).mean(-1)
        e = np.hypot((gx - cx) / RX, (gy - cy) / RY)
        line = (e > 1.12) & (e < 2.0) & (gy < cy) & (diff > 12)
        if line.sum() < 12:
            continue
        done += 1
        m = np.clip(gaussian_filter(((np.abs(gx - cx) < 36) & (gy < cy + 2) & (gy > cy - 42)).astype(np.float32), 1.5), 0, 1)
        t = np.clip(gaussian_filter(np.clip(diff / 5, 0, 1), 1.2) * 1.8, 0, 1) * m
        soft = np.stack([gaussian_filter(q[..., j], 1.0) for j in range(3)], -1)
        new = p * (1 - t[..., None]) + soft * t[..., None]
        if np.ptp(yy) > 24:                                      # the eye is open, not in a blink
            col_y = yy[np.abs(xx - cx) < 5]
            ex, ey = (xx.min() + xx.max()) / 2, col_y.max() + 1.2 - RY
            e = np.hypot((gx - ex) / RX, (gy - ey) / RY)
            wide = np.stack([gaussian_filter(grey_closing(p[..., j], footprint=disk(21)), 3.0) for j in range(3)], -1)
            ring = np.clip((1.42 - e) / 0.12, 0, 1) * np.clip((ey + 2 - gy) / 6, 0, 1)
            new = new * (1 - ring[..., None]) + wide * ring[..., None]
            v = np.clip((gy - ey) / RY, -1, 1)[..., None]
            base = np.median(p[(lab[a:b, c:d] == i) & (gy > cy) & (np.abs(gx - cx) < 7)], 0)
            k_ = np.clip((1 - e) * RX / 1.5 + 0.5, 0, 1)[..., None]
            new = new * (1 - k_) + (base + 7 - 7 * v) * k_
        out[a:b, c:d] = new
    return out, done


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    v = load(src).copy()
    cut = 130 + int(np.abs(np.diff(v[130:160], axis=0)).mean((1, 2, 3)).argmax()) + 1
    q, C = (409, 76, 26), []
    for n in range(cut):
        q = clock_at(v[n], q)
        C.append(q)
    C = np.array(C)
    C = np.stack([gaussian_filter(C[:, i], 2.5, mode="nearest") for i in range(3)], -1)
    print("cut", cut, "clock", C[0].round(1), C[cut // 2].round(1), C[-1].round(1))
    spot = np.clip(gaussian_filter(((X > 337) & (X < 362) & (Y > 247) & (Y < 266)).astype(np.float32), 2.0), 0, 1)[..., None]
    for n in (111, 112, 113):
        v[n] = v[n] * (1 - spot) + v[118] * spot
    for n in range(cut):
        draw_clock(v[n], *C[n])
    c = []
    for n in range(cut, 222):                                    # after the last blink there is no line
        v[n], k = no_brows(v[n])
        c.append(k)
    print("repaired eyes per frame", "".join(map(str, c)))
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "640x360", "-r", "24", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", "10", dst], stdin=subprocess.PIPE)
    p.stdin.write(np.clip(v[:240], 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
