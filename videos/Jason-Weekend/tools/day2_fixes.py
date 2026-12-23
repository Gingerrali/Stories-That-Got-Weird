"""Picture fixes for clips 13, 14, 16 and 17 without Flow (24.12.2026). The Flow originals in clips/ stay untouched.

  13: Flow drew sunset light; the sky is tinted to clear blue and the warm cast is removed, so it cuts with 12 and 14.
      (temporary: the clip is to be generated again, the cap is a captain's cap and Marco's hair tuft is missing)
  14: the officer has a POLICE sleeve patch only in the close-ups (3.4-10 s); it is painted out frame by frame.
  16: until 3.4 s the whole front-passenger door hangs open; a closer frame that opens slowly keeps it out of view.
  17: on the phone (first 3.5 s) the hero runs away with his back to us, so the two eyes on his head are painted out.

Run:  python3 -I day2_fixes.py CLIP IN.mp4 OUT.mp4     (needs opencv-python, numpy, ffmpeg)
"""
import subprocess
import sys

import cv2
import numpy as np

FPS = 24


def reader(path):
    cap = cv2.VideoCapture(path)
    while True:
        ok, f = cap.read()
        if not ok:
            return
        yield f


def writer(path, src, w, h):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(FPS),
                             "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "10",
                             "-pix_fmt", "yuv420p", "-c:a", "copy", path], stdin=subprocess.PIPE)


def smooth(x, a, b):
    u = np.clip((x - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


# ------------------------------------------------------------------ 13
CUTS13 = [0, 96, 154, 183, 212, 240]     # the last shot is split because its camera drifts
_sky = {}


def wall13(i):
    """Right edge of the pink hotel in the last shot: its walls have the colour of the old sky, so they are kept out."""
    return 0 if i < 154 else int(round(np.interp(i, [154, 162, 170, 183, 212, 239], [164, 164, 172, 176, 188, 194])))


def sky_area(frames, seed=None, wall=0):
    """Sky of a shot: smooth bright areas above the horizon in the median picture; no walls, no awning."""
    med = np.median(np.stack(frames[::4]), axis=0).astype(np.uint8)
    h, w = med.shape[:2]
    img = med.astype(np.float32)
    lo = img.min(axis=2)
    gray = cv2.cvtColor(med, cv2.COLOR_BGR2GRAY).astype(np.float32)
    mean = cv2.blur(gray, (7, 7))
    std = np.sqrt(np.maximum(cv2.blur(gray * gray, (7, 7)) - mean * mean, 0))
    core = ((lo > 118) & (std < 4.5)).astype(np.uint8)
    core[int(h * 0.47):] = 0
    core[:, :wall] = 0
    n, lab, st, ce = cv2.connectedComponentsWithStats(core, connectivity=4)
    area = np.zeros((h, w), np.uint8)
    for i in range(1, n):
        x, y, ww, hh, a = st[i]
        if (y <= 8 and a > 150) or (seed and lab[seed[1], seed[0]] == i):   # reaches the top edge: sky, also between a lamp post and a palm
            area[lab == i] = 1
    k = area.astype(np.float32)[..., None]
    ref = cv2.GaussianBlur(img * k, (0, 0), 14) / np.maximum(cv2.GaussianBlur(k, (0, 0), 14), 1e-4)[..., None]
    reach = cv2.dilate(area, np.ones((25, 25), np.uint8))
    reach[int(h * 0.50):] = 0
    return area, ref, reach


def fix13(f, t, i=0):
    h, w = f.shape[:2]
    shot = max(k for k, c in enumerate(CUTS13) if i >= c)
    area, ref, reach = _sky[shot]
    img = f.astype(np.float32)
    dist = np.sqrt(((img - ref) ** 2).sum(axis=2))
    m = reach * (1 - smooth(dist, 16, 48))     # close to the old sky colour = sky, also between the palm leaves
    m[:, :wall13(i)] = 0
    m = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0) * 0.95
    k = np.clip(np.linspace(0, 1, h)[:, None] / 0.45, 0, 1)[..., None]
    top_c, hor_c = np.array([236, 190, 122.0]), np.array([240, 222, 192.0])   # BGR: #7ABEEC -> #C0DEF0
    target = (top_c * (1 - k) + hor_c * k).astype(np.float32)
    out = img * np.array([1.10, 1.02, 0.935], np.float32)
    out = 255 * np.power(np.clip(out / 255, 0, 1), 0.93)
    m = m[..., None]
    return np.clip(out * (1 - m) + target * m, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ 14
# outline of the patch, drawn by hand on 8 frames; in a 4x zoom of the area x 110+, y 270+
KEYS14 = {
    84: [(240, 138), (325, 122), (352, 170), (388, 270), (380, 316), (320, 300), (258, 250), (215, 183)],
    100: [(250, 150), (335, 108), (350, 140), (415, 270), (405, 292), (330, 272), (275, 225), (235, 182)],
    120: [(250, 145), (330, 112), (355, 150), (407, 268), (397, 297), (325, 275), (260, 225), (225, 185)],
    140: [(225, 148), (315, 120), (333, 150), (368, 275), (358, 316), (290, 292), (230, 238), (197, 185)],
    166: [(78, 185), (95, 140), (150, 120), (225, 124), (228, 200), (205, 250), (150, 306), (100, 280), (80, 240)],
    185: [(120, 180), (180, 115), (250, 95), (275, 130), (292, 200), (270, 278), (210, 280), (150, 235)],
    215: [(210, 170), (250, 152), (330, 145), (370, 165), (370, 260), (345, 310), (295, 350), (245, 310), (212, 250)],
    239: [(223, 160), (300, 140), (378, 160), (378, 250), (355, 305), (305, 348), (250, 305), (225, 250)],
}
SHOTS14 = [(83, 166), (166, 240)]
_poly = {}


def track14(frames):
    """Carries every outline to the frames nearest to it (optical flow of the patch's own details)."""
    gray = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
    for s0, s1 in SHOTS14:
        keys = [k for k in KEYS14 if s0 <= k < s1]
        for j, k in enumerate(keys):
            lo = s0 if j == 0 else (keys[j - 1] + k) // 2 + 1
            hi = s1 - 1 if j == len(keys) - 1 else (k + keys[j + 1]) // 2
            base = np.array([(110 + x / 4, 270 + y / 4) for x, y in KEYS14[k]], np.float32)
            _poly[k] = base
            for step, end in ((1, hi), (-1, lo)):
                poly, i = base.copy(), k
                while i != end:
                    m = cv2.fillConvexPoly(np.zeros_like(gray[i]), cv2.convexHull(poly).astype(np.int32), 255)
                    pts = cv2.goodFeaturesToTrack(gray[i], 80, 0.01, 2, mask=m)
                    q, ok, _ = cv2.calcOpticalFlowPyrLK(gray[i], gray[i + step], pts, None, winSize=(13, 13), maxLevel=2)
                    ok = ok.ravel() == 1
                    M, _ = cv2.estimateAffinePartial2D(pts[ok], q[ok], ransacReprojThreshold=1.0)
                    if M is not None:
                        poly = cv2.transform(poly[None], M)[0].astype(np.float32)
                    i += step
                    _poly[i] = poly


def fix14(f, i):
    if i not in _poly:
        return f
    b, g, r = [c.astype(np.int16) for c in cv2.split(f)]
    mask = cv2.fillConvexPoly(np.zeros(f.shape[:2], np.uint8), np.round(cv2.convexHull(_poly[i])).astype(np.int32), 255)
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    rim = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    gold = (rim > 0) & (r - b > (30 if i < 166 else 70)) & (r > 90)     # thin leftovers of the gold rim (sand is near after 166)
    mask[gold] = 255
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    # smooth fill from the white sleeve around the patch: no sand, no counter, no notebook lines
    known = ((mask == 0) & (np.abs(b - r) < 26) & (np.abs(b - g) < 16) & (r > 138)).astype(np.uint8)
    known = cv2.erode(known, np.ones((2, 2), np.uint8)).astype(np.float32)
    fill = f.astype(np.float32)
    acc, wsum = np.zeros_like(fill), np.zeros(known.shape, np.float32)
    for sg, wt in ((4, 1.0), (9, 0.15), (20, 0.01)):
        acc += cv2.GaussianBlur(fill * known[..., None], (0, 0), sg) * wt
        wsum += cv2.GaussianBlur(known, (0, 0), sg) * wt
    mem = acc / np.maximum(wsum, 1e-6)[..., None]
    a = (cv2.GaussianBlur(mask, (3, 3), 0).astype(np.float32) / 255)[..., None]
    return np.clip(fill * (1 - a) + mem * a, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ 16
def fix16(f, t):
    h, w = f.shape[:2]
    s = float(smooth(t, 1.7, 4.6))
    left = 220 * (1 - s)
    if t >= 4.6:
        left = 0.0
    cw = w - left
    ch = cw * h / w
    head = 189 + (177 - 189) * min(t / 3.6, 1)
    top = head - (0.29 + (head / h - 0.29) * s) * ch
    top = min(max(top, 0), h - ch)
    if left <= 0:
        top = 0
    k = 1920 / cw
    M = np.array([[k, 0, -left * k + (k - 1) / 2], [0, k, -top * k + (k - 1) / 2]], np.float32)
    return cv2.warpAffine(f, M, (1920, 1080), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)


# ------------------------------------------------------------------ 17
_eyes = {}


def eyes17(f):
    """The two eyes: small very dark spots on the white head, 23-33 px apart and almost level."""
    gray = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    dark = (gray < 112).astype(np.uint8)
    dark[:128] = dark[172:] = 0
    n, lab, st, ce = cv2.connectedComponentsWithStats(dark, connectivity=4)
    c = []
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if 7 <= a <= 60 and w <= 10 and h <= 10 and 284 <= ce[k][0] <= 346 and gray[lab == k].min() < 75:
            below = f[int(ce[k][1]) + 6:int(ce[k][1]) + 11, int(ce[k][0]) - 3:int(ce[k][0]) + 4]
            if below.min() > 135:             # white face under the eye
                c.append(ce[k])
    pairs = [(abs(q[0] - p[0] - 27.5) + abs(q[1] - p[1]), p, q) for p in c for q in c
             if 23 <= q[0] - p[0] <= 33 and abs(q[1] - p[1]) <= 6]
    return min(pairs, key=lambda v: v[0])[1:] if pairs else None


def cap17(f):
    b, _, r = [c.astype(int) for c in cv2.split(f)]
    return cv2.morphologyEx(((b - r > 12) & (r < 110)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))


_edge = {}


def edge17(f, eye):
    """The border between the sunlit patch and the shade runs through the left eye: y - eye_y = m * dx + c.
    It is searched outside the eye only, on both sides, near the place where it lies in every frame (m 0.5-0.95, c 2-5)."""
    ex, ey = eye
    big = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[int(ey) - 30:int(ey) + 31, int(ex) - 30:int(ex) + 31].astype(np.float32), None, fx=4, fy=4,
                     interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), 2.0)
    capb = cv2.resize(cv2.dilate(cap17(f), np.ones((3, 3), np.uint8))[int(ey) - 30:int(ey) + 31, int(ex) - 30:int(ex) + 31], None, fx=4, fy=4,
                      interpolation=cv2.INTER_NEAREST)
    ox, oy = ex - int(ex) + 30, ey - int(ey) + 30
    dxs = np.concatenate([np.arange(-10.5, -6.4, 0.25), np.arange(6.5, 12.6, 0.25)])
    best = None
    for m in np.arange(0.48, 0.97, 0.02):
        for c in np.arange(1.8, 5.3, 0.1):
            nx, ny = -m / np.hypot(1, m), 1 / np.hypot(1, m)
            sc, wsum = 0.0, 0.0
            for d in dxs:
                x, y = ox + d, oy + m * d + c
                up = (int(round((y - ny * 1.1) * 4 + 1.5)), int(round((x - nx * 1.1) * 4 + 1.5)))
                dn = (int(round((y + ny * 1.1) * 4 + 1.5)), int(round((x + nx * 1.1) * 4 + 1.5)))
                if capb[up] or capb[dn]:
                    continue
                w = 1.0 if d < 0 else 0.7
                sc += w * min(big[dn] - big[up], 30)
                wsum += w
            if wsum > 12 and (best is None or sc / wsum > best[0]):
                best = (sc / wsum, m, c)
    return best[1:] if best else None


def fix17(f, i):
    if i >= 83 or _eyes.get(i) is None:
        return f
    e = _eyes[i]
    mask = np.zeros(f.shape[:2], np.uint8)
    for x, y in e:
        cv2.ellipse(mask, (int(round(x)), int(round(y))), (6, 6), 0, 0, 360, 255, -1)
    cap = cap17(f)
    mask[cap > 0] = 0
    img = f.astype(np.float32)
    lo = img.min(axis=2)
    dcap = cv2.distanceTransform((cap == 0).astype(np.uint8), cv2.DIST_L2, 5)
    known = (mask == 0) & (cap == 0) & (lo > 80)
    out = img.copy()
    # the edge of the sunlit patch, as found in this very frame
    m, c = _edge[i] if _edge.get(i) is not None else (0.74, 3.4)
    for n, (ex, ey) in enumerate(e):
        x0, y0 = int(ex) - 24, int(ey) - 18
        win = (slice(y0, y0 + 37), slice(x0, x0 + 49))
        yy, xx = np.mgrid[y0:y0 + 37, x0:x0 + 49].astype(np.float32)
        lx, ly = e[0]
        below = (yy - (m * (xx - lx) + c + ly)) / np.sqrt(1 + m * m)      # > 0: sunlit, < 0: shade
        M = mask[win] > 0
        K = known[win]
        head = lo[win] > 80
        val = {}
        for side in ((-1, 1) if n == 0 else (-1,)):
            k = K & ((below * side) > 1.6) if n == 0 else K
            if side < 0:
                k = k & (xx > ex - 3 if n == 0 else np.abs(xx - ex) < 17)    # the shade is taken from the open side of the face
            ky, kx = np.nonzero(k & head)
            my, mx = np.nonzero(M)
            d2 = (mx[:, None] - kx[None]) ** 2 + (my[:, None] - ky[None]) ** 2
            dd = dcap[win][my, mx][:, None] - dcap[win][ky, kx][None]
            w = np.exp(-d2 / (2 * 5.5 ** 2)) * np.exp(-dd ** 2 / (2 * 0.9 ** 2)) + 1e-7 * np.exp(-d2 / (2 * 8.0 ** 2)) + 1e-30
            val[side] = (w @ img[win][ky, kx]) / w.sum(axis=1, keepdims=True)
        my, mx = np.nonzero(M)
        if n == 0:
            t = smooth(below[my, mx], -1.3, 1.3)[:, None]
            v = val[-1] * (1 - t) + val[1] * t
        else:
            v = val[-1]
        out[win][my, mx] = v
    soft = cv2.GaussianBlur(out, (3, 3), 0.6)
    a = (cv2.GaussianBlur(mask, (3, 3), 0).astype(np.float32) / 255)[..., None] * (cap == 0)[..., None]
    return np.clip(img * (1 - a) + (soft * 0.5 + out * 0.5) * a, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    clip, src, dst = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    fn = {13: fix13, 14: fix14, 16: fix16, 17: fix17}[clip]
    enc = None
    frames = list(reader(src))
    if clip == 13:
        for k in range(len(CUTS13) - 1):
            _sky[k] = sky_area(frames[CUTS13[k]:CUTS13[k + 1]], (435, 85) if k == 0 else None,
                               wall13(CUTS13[k + 1] - 1) + 12 if k >= 2 else 0)
    if clip == 14:
        track14(frames)
    if clip == 17:
        _eyes.update({k: eyes17(frames[k]) for k in range(83)})
        _edge.update({k: edge17(frames[k], v[0]) for k, v in _eyes.items() if v is not None})
    for i, fr in enumerate(frames):
        o = fn(fr, i / FPS, i) if clip == 13 else fn(fr, i if clip in (14, 17) else i / FPS)
        if enc is None:
            enc = writer(dst, src, o.shape[1], o.shape[0])
        enc.stdin.write(o.tobytes())
    enc.stdin.close()
    enc.wait()
    print(f"clip {clip}: {i + 1} frames -> {dst}")
    if clip == 17:
        print("frames where the eyes were not found:", [k for k, v in _eyes.items() if v is None])
        print("light edge found in", sum(v is not None for v in _edge.values()), "frames; slope/offset",
              np.round(np.median([v for v in _edge.values() if v is not None], axis=0), 2),
              np.round(np.std([v for v in _edge.values() if v is not None], axis=0), 2))
        print({k: (round(float(_edge[k][0]), 2), round(float(_edge[k][1]), 1)) for k in (0, 12, 28, 40, 55, 70, 80) if _edge.get(k)})
