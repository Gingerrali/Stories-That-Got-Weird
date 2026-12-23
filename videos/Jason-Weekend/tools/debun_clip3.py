import cv2, numpy as np, glob, sys, os
S, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
files = sorted(glob.glob(S + "/f*.png")); frames = [cv2.imread(f) for f in files]
H, W = frames[0].shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
track, prev = [], None
for f in frames:
    g = cv2.medianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), 5)
    cs = cv2.HoughCircles(g, cv2.HOUGH_GRADIENT, dp=1.2, minDist=40, param1=80, param2=25, minRadius=70, maxRadius=110)
    best = None
    if cs is not None:
        for x, y, r in cs[0]:
            if 60 < y < 220 and 150 < x < 450:
                sc = abs(r - 86) + (0 if prev is None else np.hypot(x - prev[0], y - prev[1]))
                if best is None or sc < best[0]: best = (sc, x, y, r)
    prev = best[1:] if best else prev
    track.append(prev)
track = np.array(track, float)
# refine each circle with a least-squares fit to Canny edge points away from the bun (upper-left) sector
def refine(f, cx, cy, r):
    e = cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (3,3), 0), 30, 90)
    ys, xs = np.nonzero(e)
    d = np.hypot(xs-cx, ys-cy); ang = np.degrees(np.arctan2(ys-cy, xs-cx))
    keep = (np.abs(d - r) < 9) & ~((ang < -60) & (ang > -170)) & (ys < cy + 0.75*r)
    xs, ys = xs[keep].astype(float), ys[keep].astype(float)
    if len(xs) < 40: return cx, cy, r
    A = np.c_[2*xs, 2*ys, np.ones_like(xs)]; b = xs**2 + ys**2
    (a0, b0, c0), *_ = np.linalg.lstsq(A, b, rcond=None)
    return a0, b0, np.sqrt(c0 + a0**2 + b0**2)
track = np.array([refine(f, *t) for f, t in zip(frames, track)])
sm = np.array([track[max(0,i-2):i+3].mean(0) for i in range(len(track))])
# bun centre per frame: centroid of bright pixels just outside the head, upper-left
buns = []
for f, (cx, cy, r) in zip(frames, sm):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); d = np.hypot(xx-cx, yy-cy)
    c = (hsv[...,2] > 140) & (hsv[...,1] < 120) & (d > r+2) & (d < r+70) & (yy < cy-0.3*r) & (xx < cx+0.25*r)
    ys, xs = np.nonzero(c)
    buns.append((xs.mean(), ys.mean()) if len(xs) > 30 else None)
# offset of the bun relative to the head, smoothed (the bun is glued to the head)
off = np.array([(b[0]-c[0], b[1]-c[1]) for b, c in zip(buns, sm) if b is not None]).mean(0)
print("bun offset", off, "head r", sm[:,2].mean())
R_BUN = 56
rel = np.array([(b[0]-c[0], b[1]-c[1]) if b is not None else tuple(off) for b, c in zip(buns, sm)])
rel = np.array([rel[max(0,i-2):i+3].mean(0) for i in range(len(rel))])
masks, excl = [], []
for (cx, cy, r), (ox, oy) in zip(sm, rel):
    bx, by = cx + ox, cy + oy
    d = np.hypot(xx-cx, yy-cy)
    m = (np.hypot(xx-bx, yy-by) < R_BUN) & (d > r + 1.2)
    masks.append(m.astype(np.float32))
    excl.append((d < r + 8) | (np.hypot(xx-bx, yy-by) < R_BUN + 8))
stack = np.stack(frames).astype(np.float32); excl = np.stack(excl)
a = np.where(excl[..., None], np.nan, stack)
with np.errstate(all="ignore"): plate = np.nanmedian(a, axis=0)
holes = np.isnan(plate[..., 0]).astype(np.uint8)
plate = np.nan_to_num(plate).astype(np.uint8)
plate = cv2.inpaint(plate, holes*255, 9, cv2.INPAINT_TELEA)
cv2.imwrite(out + "/_plate.png", plate); print("plate holes", int(holes.sum()))
for f, m, name, (cx, cy, r) in zip(frames, masks, files, sm):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); d = np.hypot(xx-cx, yy-cy)
    rim = (hsv[...,2] > 150) & (hsv[...,1] < 110) & (d > r + 3) & (d < r + 75) & (yy < cy - 0.2*r)
    rim = cv2.dilate(rim.astype(np.uint8), np.ones((7,7),np.uint8)).astype(bool) & (d > r + 1.2)
    m = np.maximum(m, rim.astype(np.float32))
    al = cv2.GaussianBlur(m, (5, 5), 0)[..., None]
    cv2.imwrite(out + "/" + os.path.basename(name), (f*(1-al) + plate*al).astype(np.uint8))
