"""Clip 34: Marco's half-closed eyes with a lid line become the same open ovals he has in frames 47-56. The sound is copied.
Usage: python clip34_fix.py SRC DST"""
import subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d, grey_closing, label, map_coordinates
from clip32_fix import load, FF, W, H

Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
CUT, FIRST = 47, 57                       # the hard cut; the first frame with a lid
NEAR, FAR = (7.7, 7.7), (3.6, 7.0)        # the open eyes, half width and half height


def eyes(f):
    """The two dark blobs of Marco's eyes: (x, bottom) of each, or None in a blink."""
    lab, k = label(f.mean(-1) < 80)
    r = [None, None]
    for i in range(1, k + 1):
        yy, xx = np.nonzero(lab == i)
        if not (45 < len(yy) < 260 and 70 < yy.min() and yy.max() < 142 and np.ptp(xx) < 22 and np.ptp(yy) > 8):
            continue
        if 415 < xx.mean() < 452 and yy.mean() < 130:
            r[0] = ((xx.min() + xx.max()) / 2, yy.max())
        elif 362 < xx.mean() < 392 and np.ptp(xx) < 12:
            r[1] = (xx.mean(), yy.max())
    return r


def fill(track, n0, n1):
    """Bridge the frames without an eye and smooth the path a little."""
    n = np.arange(n0, n1)
    ok = np.array([track.get(i) is not None for i in n])
    p = np.array([track[i] if track.get(i) is not None else (0, 0) for i in n], float)
    return {i: q for i, q in zip(n, np.stack([gaussian_filter1d(np.interp(n, n[ok], p[ok, j]), 1.0, mode="nearest") for j in (0, 1)], -1))}


def patch(f, cx, cy, rx, ry, up, side, low=3, fade=0, floor=0):
    """Remove everything around the eye: each row is bridged between clean skin left and right of it."""
    a, b = int(cy - ry - up), int(cy + ry + low)
    c, d = int(round(cx - rx - side[0])), int(round(cx + rx + side[1]))
    m = np.zeros((H, W), np.float32)
    m[a:b, c:d] = 1
    t = np.clip((X[a:b, c:d] - c) / (d - 1 - c), 0, 1)[..., None]
    soft = np.stack([gaussian_filter(f[a:b, c - 3:d + 3, j], (2.0, 0.6)) for j in range(3)], -1)
    left, right = soft[:, 1:4].mean(1, keepdims=True), soft[:, -4:-1].mean(1, keepdims=True)
    left = np.maximum(left, right * floor)                       # the outline of the head is not skin
    new = f.copy()
    new[a:b, c:d] = left * (1 - t) + right * t
    m = np.clip(gaussian_filter(m, 1.0) * 1.6 - 0.3, 0, 1)
    if fade:                                                     # no visible border above the eye
        m = m * np.clip((Y - a + 0.5) / fade, 0, 1)
    m = m[..., None]
    return f * (1 - m) + new * m


def oval(f, cx, cy, rx, ry, col, tilt=0.0):
    K = 4
    a, b, c, d = int(cy - ry - 3), int(cy + ry + 4), int(cx - rx - 3), int(cx + rx + 4)
    yy, xx = np.mgrid[0:(b - a) * K, 0:(d - c) * K].astype(np.float32)
    yy, xx = (yy + 0.5) / K + a - 0.5 - cy, (xx + 0.5) / K + c - 0.5 - cx
    e = np.hypot((xx - tilt * yy) / rx, yy / ry) < 1
    k = gaussian_filter(e.astype(np.float32).reshape(b - a, K, d - c, K).mean((1, 3)), 0.45)[..., None]
    v = np.clip((Y[a:b, c:d] - cy) / ry, -1, 1)[..., None]
    f[a:b, c:d] = f[a:b, c:d] * (1 - k) + (col + 5 - 6 * v) * k


def paste(f, ref, rx0, ry0, cx, cy, box, w):
    """Copy the piece of the clean picture around (rx0, ry0) to (cx, cy); w is the soft mask in that piece."""
    a, b, c, d = int(cy) - box[0], int(cy) + box[1], int(cx) - box[2], int(cx) + box[3]
    yy, xx = Y[a:b, c:d], X[a:b, c:d]
    q = np.stack([map_coordinates(ref[..., j], [yy - cy + ry0, xx - cx + rx0], order=1, mode="nearest") for j in range(3)], -1)
    k = w(xx - cx, yy - cy)[..., None]
    f[a:b, c:d] = f[a:b, c:d] * (1 - k) + q * k


def clean_edge(f, cx, cy):
    """The far eye lies next to the outline of the head: every row gets the skin right of the eye, only where there is skin."""
    a, b, c, d = int(cy) - 22, int(cy) + 16, int(cx) - 12, int(cx) + 13
    old, xx, yy = f[a:b, c:d], X[a:b, c:d] - cx, Y[a:b, c:d] - cy
    side = np.stack([gaussian_filter(old[:, -4:, j].mean(1), 1.5) for j in range(3)], -1)[:, None]
    wide = grey_closing(f[a - 20:b + 20, c - 30:d + 20].mean(-1), size=(11, 11))    # the lid line closes, the wide dark background does not
    skin = step(gaussian_filter(wide, 0.6)[20:-20, 30:-20] - 135, 24)
    k = (skin * step(9 - xx, 4) * step(yy + 18, 6) * step(12 - yy, 4))[..., None]
    f[a:b, c:d] = old * (1 - k) + side * k


def step(z, s):
    return np.clip(z / s + 0.5, 0, 1)


def bars(v):
    """First shot: the same open eyes behind the bars. The bars stay in front."""
    T = []
    for n in range(CUT):
        lab, k = label(v[n].mean(-1) < 62)
        r = [None, None]
        for i in range(1, k + 1):
            yy, xx = np.nonzero(lab == i)
            if 40 < len(yy) < 100 and 514 < xx.mean() < 530 and 116 < yy.mean() < 125 and np.ptp(xx) < 14:
                r[0] = ((xx.min() + xx.max()) / 2, yy.max())
            elif 20 < len(yy) < 45 and 484 < xx.mean() < 493 and 118 < yy.mean() < 130 and np.ptp(xx) < 7:
                r[1] = (xx.max() - 1.6, yy.max())
        T.append(r)
    good = [n for n in range(38) if T[n][0] is not None and T[n][1] is not None]
    last = max(good)
    ink = np.median(v[0][119:123, 519:525].reshape(-1, 3), 0)
    print("first shot: eyes found in", len(good), "of", last + 1, "frames; ink", ink)
    P = [{n: T[n][q] for n in good} for q in (0, 1)]
    P[0].update({44: (528.6, 123.6), 45: (529.0, 123.6), 46: (529.2, 123.6)})   # after the blink, on the other side of the bar
    P[1].update({42: (490.4, 128.0), 46: (493.0, 128.0)})
    A, B = fill(P[0], 0, CUT), fill(P[1], 0, CUT)
    for n in range(CUT):
        f = v[n].copy()
        for (x, b), rx, ry, tilt, w in ((A[n], 5.3, 5.6, 0.0, 9), (B[n], 2.3, 5.2, -0.1, 4)):
            y0, y1, c, d = int(b) - 15, int(b) + 4, int(x) - w, int(x) + w + 1
            t = np.linspace(0, 1, y1 - y0)[:, None, None]           # the bars are vertical: bridge every column
            top, low = f[y0 - 3:y0, c:d].mean(0), f[y1:y1 + 3, c:d].mean(0)
            m = np.zeros((H, W), np.float32)
            m[y0:y1, c:d] = 1
            m = np.clip(gaussian_filter(m, 0.7) * 1.4 - 0.2, 0, 1)[y0:y1, c:d, None]
            f[y0:y1, c:d] = f[y0:y1, c:d] * (1 - m) + (top * (1 - t) + low * t) * m
            free = step(top.mean(-1) - (118 if w == 9 else 98), 40 if w == 9 else 24)[None, :, None]      # 0 where a bar is in front
            if w == 4 and n > 43:
                free = free * 0
            g = f.copy()
            oval(g, x, b + 0.4 - ry, rx, ry, ink, tilt)
            f[y0 - 2:y1 + 2, c:d] += (g - f)[y0 - 2:y1 + 2, c:d] * free
        v[n] = f
    return CUT - 1


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    v = load(src).copy()
    N = min(len(v), 240)
    T = [eyes(v[n]) for n in range(N)]
    A = fill({n: T[n][0] for n in range(FIRST - 4, N)}, FIRST - 4, N)
    B = fill({n: T[n][1] for n in range(FIRST - 4, N)}, FIRST - 4, N)
    print("missing near", [n for n in range(FIRST, N) if T[n][0] is None], "far", [n for n in range(FIRST, N) if T[n][1] is None])
    ref = v[48:55].mean(0)
    (ux, ub), (wx, wb) = (np.mean([T[n][q] for n in range(48, 55)], 0) for q in (0, 1))
    uy, wy = ub + 0.5 - NEAR[1], wb + 0.5 - FAR[1]
    for n in range(FIRST, N):
        (ax, ab), (bx, bb) = A[n], B[n]
        ay, by = ab + 0.5 - NEAR[1], bb + 0.5 - FAR[1]
        f = patch(v[n], ax, ay, *NEAR, 8, (5, 7), low=9 if any(T[k][0] is None for k in range(max(FIRST, n - 3), min(N, n + 4))) else 3)
        paste(f, ref, ux, uy, ax, ay, (12, 13, 12, 13), lambda x, y: step(1.12 - np.hypot(x / 7.9, y / 7.9), 0.16))
        clean_edge(f, bx, by)
        paste(f, ref, wx, wy, bx, by, (12, 13, 8, 9), lambda x, y: step(1.15 - np.hypot((x + 0.12 * y) / FAR[0], y / FAR[1]), 0.2))
        v[n] = f
    print("first shot repaired to frame", bars(v))
    np.save("/private/tmp/claude-501/s/709690397333/scratchpad/c34/out.npy", np.clip(v[:N], 0, 255).astype(np.uint8))
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "640x360", "-r", "24", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", "10", dst], stdin=subprocess.PIPE)
    p.stdin.write(np.clip(v[:N], 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
