"""Clip 30 without extra credits: three approved frames animated here, the voices come from the two Flow clips.

Flow gave the officer human hands, another hotel, fingers and cuffs in front, so only its sound is used.
Shot A 0-2.4 s: the second cuff closes (0.9 s). Shot B 2.4-7 s: the rights. Shot C 7-10 s: Marco.
Run from videos/Jason-Weekend:  python -I tools/clip30_stills.py OUT.mp4 [t,t,t OUTDIR]   (the last two: only test pictures)
"""
import subprocess
import sys
import tempfile

import cv2
import imageio_ffmpeg
import numpy as np
import parselmouth
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from parselmouth.praat import call

FF, FPS, SR, SEC = imageio_ffmpeg.get_ffmpeg_exe(), 24, 48000, 10.0
CUT1, CUT2, CLICK = 2.4, 7.0, .9
OW, OH, W, H = 1920, 1080, 1344, 756
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
gy, gx = np.mgrid[0:OH, 0:OW].astype(np.float32)
gx, gy = (gx + .5) * W / OW, (gy + .5) * H / OH
RED, BLUE = np.float32([40, 40, 255]), np.float32([255, 107, 42])


def ss(a, b, t):
    t = np.clip((t - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def bump(t, c, s):
    return float(np.exp(-((t - c) / s) ** 2))


def load(n):
    im = cv2.imread(f"frames/{n}.jpg")
    assert im.shape[:2] == (H, W)
    return im


def poly(pts, soft=.8):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.int32(np.float32(pts) * 16)], 255, cv2.LINE_AA, 4)
    m = m.astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), soft) if soft else m


def P(pts):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.int32(pts)], 1)
    return m


def E(cx, cy, a, b):
    m = np.zeros((H, W), np.uint8)
    cv2.ellipse(m, (cx, cy), (a, b), 0, 0, 360, 1, -1)
    return m


def cut(im, sure, maybe):
    """GrabCut: the exact outline of a white figure"""
    m = np.full((H, W), cv2.GC_BGD, np.uint8)
    m[maybe > 0] = cv2.GC_PR_FGD
    m[sure > 0] = cv2.GC_FGD
    cv2.setRNGSeed(1)
    cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    m = ((m == 1) | (m == 3)).astype(np.uint8)
    c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m[:] = 0
    cv2.drawContours(m, [q for q in c if cv2.contourArea(q) > 300], -1, 1, -1)
    return m


def over(b, f, a):
    return b * (1 - a[..., None]) + f * a[..., None]


# ---------------------------------------------------------------- sound
def sound(p, sec):
    raw = subprocess.run([FF, "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    n = int(sec * SR)
    return np.pad(x, (0, max(0, n - len(x))))[:n].copy()


def shift(x, a, b, hz, formant=1.0):
    y = call(parselmouth.Sound(x, SR).extract_part(a, b), "Change gender", 65, 300, formant, hz, 1.0, 1.0).values[0]
    n = int((b - a) * SR); i = int(a * SR)
    y = np.pad(y, (0, max(0, n - len(y))))[:n]
    y *= np.sqrt((x[i:i + n] ** 2).mean() / ((y ** 2).mean() + 1e-12))
    w = np.clip(np.minimum(np.arange(n), n - np.arange(n)) / (.03 * SR), 0, 1)
    x[i:i + n] = x[i:i + n] * (1 - w) + y * w


def make_sound():
    a, b = sound("clips/sources/clip30-part1-v1.mp4", 7), sound("clips/sources/clip30-part2-v1.mp4", 3)
    shift(a, 2.5, 4.45, 114)
    shift(a, 4.72, 6.25, 134)
    shift(a, 6.52, 7.0, 106)
    shift(b, .0, 3.0, 110, .97)
    s = lambda t: int(t * SR)
    click = a[s(1.24):s(1.46)].copy()
    a[s(1.2):s(1.5)] = a[s(1.5):s(1.8)]          # street tone where the click was
    n = len(click)
    w = np.clip(np.minimum(np.arange(n), n - np.arange(n)) / (.01 * SR), 0, 1)
    a[s(CLICK - .05):s(CLICK - .05) + n] += click * w * 6
    m = int(.02 * SR)
    a[-m:] *= np.linspace(1, 0, m); b[:m] *= np.linspace(0, 1, m); b[-m:] *= np.linspace(1, 0, m)
    x = np.concatenate([a, b * .42])
    x *= 10 ** (-15.4 / 20) / np.sqrt((x[s(2.5):] ** 2).mean()) * .70
    lim = .62
    return np.where(abs(x) > lim * .7, np.sign(x) * (lim * .7 + lim * .3 * np.tanh((abs(x) - lim * .7) / (lim * .3))), x)


SND = make_sound()


# The mouths of the Flow clips, measured frame by frame (they are lip-synced to this very sound):
# frame of the clip: (width / width at rest, opening / width at rest)
LIPS = {"officer": {
         62: (1.00, 0.38), 63: (0.95, 0.45), 64: (0.88, 0.49), 65: (0.98, 0.49), 66: (1.41, 0.38), 67: (1.41, 0.20), 68: (1.43, 0.02), 69: (1.24, 0.00), 
         70: (1.00, 0.02), 71: (0.88, 0.38), 72: (0.70, 0.51), 73: (0.83, 0.51), 74: (1.28, 0.57), 75: (1.52, 0.35), 76: (1.39, 0.08), 77: (1.26, 0.01), 
         78: (1.05, 0.00), 79: (0.79, 0.16), 80: (0.79, 0.51), 81: (0.88, 0.53), 82: (1.14, 0.35), 83: (1.28, 0.14), 84: (1.19, 0.03), 85: (1.23, 0.34), 
         86: (1.30, 0.49), 87: (1.17, 0.35), 88: (1.17, 0.08), 89: (1.12, 0.00), 90: (1.10, 0.00), 91: (1.10, 0.01), 92: (1.10, 0.19), 93: (1.23, 0.55), 
         94: (1.28, 0.58), 95: (1.26, 0.33), 96: (1.26, 0.13), 97: (1.21, 0.09), 98: (1.21, 0.08), 99: (1.14, 0.05), 100: (1.07, 0.03), 155: (1.19, 0.13), 
         156: (1.24, 0.23), 157: (1.12, 0.55), 158: (1.03, 0.77), 159: (1.02, 0.79), 160: (0.98, 0.77), 161: (1.00, 0.67), 162: (1.00, 0.53), 163: (1.03, 0.40), 
         164: (1.17, 0.20), 165: (1.14, 0.08), 166: (1.09, 0.00)},
        "hero": {
         112: (0.74, 0.07), 113: (0.85, 0.16), 114: (0.91, 0.24), 115: (1.00, 0.25), 116: (0.97, 0.18), 117: (1.02, 0.20), 118: (1.02, 0.31), 119: (1.00, 0.18), 
         120: (0.85, 0.00), 121: (0.85, 0.00), 122: (0.89, 0.03), 123: (1.02, 0.30), 124: (1.08, 0.30), 125: (1.08, 0.24), 126: (1.11, 0.15), 127: (1.00, 0.05), 
         128: (0.91, 0.00), 129: (0.97, 0.07), 130: (1.11, 0.37), 131: (1.16, 0.50), 132: (1.23, 0.47), 133: (1.23, 0.47), 134: (1.19, 0.50), 135: (1.08, 0.37), 
         136: (1.00, 0.09), 137: (0.97, 0.00), 138: (1.02, 0.03), 139: (1.08, 0.16), 140: (1.02, 0.24), 141: (1.08, 0.44), 142: (1.14, 0.64), 143: (1.16, 0.79), 
         144: (1.16, 0.81), 145: (1.16, 0.67), 146: (1.16, 0.47), 147: (1.14, 0.25), 148: (1.05, 0.09), 149: (1.05, 0.05), 150: (1.00, 0.03)},
        "marco": {
         168: (1.10, 0.00), 169: (1.25, 0.20), 170: (1.30, 0.51), 171: (1.26, 0.38), 172: (1.10, 0.00), 173: (1.05, 0.00), 174: (1.31, 0.10), 175: (1.30, 0.21), 
         176: (0.88, 0.08), 177: (0.57, 0.08), 178: (0.86, 0.47), 179: (1.12, 0.57), 180: (1.34, 0.40), 181: (1.34, 0.08), 182: (1.28, 0.02), 183: (1.15, 0.23), 
         184: (1.02, 0.43), 185: (0.98, 0.41), 186: (0.95, 0.25), 187: (0.91, 0.06), 188: (1.00, 0.00), 189: (1.00, 0.00), 190: (1.04, 0.05), 191: (1.23, 0.43), 
         192: (1.31, 0.54), 193: (1.38, 0.39), 194: (1.37, 0.16), 195: (1.30, 0.02), 196: (1.31, 0.04), 197: (1.32, 0.16), 198: (1.26, 0.20), 199: (1.10, 0.00), 
         200: (1.00, 0.00), 201: (1.10, 0.00), 202: (1.26, 0.12), 203: (1.33, 0.12), 204: (1.36, 0.12), 205: (1.38, 0.13), 206: (1.39, 0.12), 207: (1.38, 0.09), 
         208: (1.36, 0.06), 209: (1.33, 0.08), 210: (1.32, 0.18), 211: (1.28, 0.36), 212: (1.24, 0.54), 213: (1.19, 0.48), 214: (1.05, 0.00), 215: (1.00, 0.00), 
         216: (1.33, 0.16), 217: (1.32, 0.08), 218: (1.31, 0.10), 219: (1.37, 0.32), 220: (1.24, 0.06), 221: (1.26, 0.11), 222: (1.31, 0.43), 223: (1.30, 0.43), 
         224: (1.33, 0.20), 225: (1.26, 0.01), 226: (1.32, 0.11), 227: (1.34, 0.40), 228: (1.34, 0.49), 229: (1.34, 0.46), 230: (1.33, 0.31), 231: (1.21, 0.11), 
         232: (1.01, 0.00)}}


def openness(k):
    """0..1, smoothed: the head follows the jaw a little, without shaking"""
    e = np.array([LIPS[k].get(i, (1, 0))[1] for i in range(int(SEC * FPS))])
    g = np.exp(-np.arange(-6, 7) ** 2 / 8.); return np.clip(np.convolve(e, g / g.sum(), "same") * 1.6, 0, 1)


TALK = {k: openness(k) for k in LIPS}


# ---------------------------------------------------------------- faces
def erase(im, mask, skin):
    """The hole gets a smooth surface between the skin colours on its rim (Laplace), so no ring stays around it."""
    hole = (mask > 0) & (skin > 0)
    ys, xs = np.nonzero(hole)
    idx = np.full((H, W), -1)
    idx[ys, xs] = np.arange(len(ys))
    n, rows, cols, vals = len(ys), [], [], []
    diag, rhs = np.zeros(n), np.zeros((n, 3))
    src = cv2.GaussianBlur(im, (0, 0), 1.0)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        y, x = ys + dy, xs + dx
        ok = skin[y, x] > 0
        diag += ok
        q = ok & (idx[y, x] >= 0)
        rows.append(np.nonzero(q)[0]); cols.append(idx[y, x][q]); vals.append(-np.ones(q.sum()))
        q = ok & (idx[y, x] < 0)
        rhs[q] += src[y[q], x[q]]
    A = coo_matrix((np.concatenate(vals + [np.maximum(diag, 1)]), (np.concatenate(rows + [np.arange(n)]), np.concatenate(cols + [np.arange(n)]))), (n, n)).tocsc()
    out = im.copy()
    out[ys, xs] = splu(A).solve(rhs)
    return out


class Person:
    """box = where the eyes and the mouth are; the dark blobs in it are found, mouth = the wide one."""

    def __init__(self, im, box, head, neck):
        x0, y0, x1, y1 = box
        self.head, self.neck = head, neck
        g = (im[y0:y1, x0:x1].max(2) < 110).astype(np.uint8)
        n, lab, st, ce = cv2.connectedComponentsWithStats(g)
        self.eyes, self.mouth = [], None
        for q in range(1, n):
            x, y, w, h, area = st[q]
            if area < 40:
                continue
            cx, cy = ce[q][0] + x0, ce[q][1] + y0
            if w > 2.2 * h:
                my, mx = np.nonzero(lab == q)
                a = .5 * np.arctan2(2 * np.cov(mx, my)[0, 1], np.var(mx) - np.var(my))
                along = (mx - mx.mean()) * np.cos(a) + (my - my.mean()) * np.sin(a)
                self.mouth, self.tilt = (cx, cy, np.ptp(along) / 2 + .5, area / (np.ptp(along) + 1) / 2 + .3), a
            else:
                self.eyes.append((cx, cy, w / 2 + 1, h / 2 + 1))
        assert len(self.eyes) == 2 and self.mouth, (box, self.eyes, self.mouth)
        self.eyes.sort()

    def masks(self):
        e, m = np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8)
        for cx, cy, hw, hh in self.eyes:
            cv2.ellipse(e, (int(cx * 16), int(cy * 16)), (int((hw * 1.3 + 4) * 16), int((hh * 1.3 + 4) * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4)
        cx, cy, hw, hh = self.mouth
        cv2.ellipse(m, (int(cx * 16), int(cy * 16)), (int((hw + 5) * 16), int((hh + 5) * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4)
        return e, m


class Scene:
    def __init__(self, name, people, heads):
        u8 = load(name)
        self.im = u8.astype(np.float32)
        M = np.zeros((H, W), np.uint8)
        for sure, maybe, add in heads:
            M |= cut(u8, sure, maybe) | add
        skin = cv2.erode(M, np.ones((5, 5), np.uint8))
        self.M = cv2.GaussianBlur(M.astype(np.float32), (0, 0), .9)
        # the street without the heads: only a thin strip next to them is ever seen
        big = cv2.dilate(M, np.ones((7, 7), np.uint8))
        strip = big & (1 - cv2.erode(M, np.ones((31, 31), np.uint8)))
        self.bg = np.where((big > 0)[..., None], cv2.inpaint(u8, strip | big, 5, cv2.INPAINT_TELEA), u8).astype(np.float32)
        self.p = {k: Person(self.im, *v) for k, v in people.items()}
        self.skin = self.im
        for p in self.p.values():
            e, m = p.masks()
            self.skin = erase(erase(self.skin, e, skin), m, skin)
            p.rest = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 1.2)
            p.alpha = [np.clip((1 - np.hypot((xx - cx) / hw, (yy - cy) / hh)) * min(hw, hh) + .8, 0, 1) for cx, cy, hw, hh in p.eyes]
            cx, cy, rx, ry = p.head
            p.field = (1 - ss(1.0, 1.32, np.hypot((xx - cx) / rx, (yy - cy) / ry))) * (1 - ss(p.neck - 22, p.neck + 14, yy))
        self.zone = np.max([(np.hypot((xx - p.head[0]) / p.head[2], (yy - p.head[1]) / p.head[3]) < 1.6) * (1 - ss(p.neck - 46, p.neck - 26, yy)) for p in self.p.values()], 0).astype(np.float32)

    def draw(self, act):
        """act[name] = dict(look=(dx, dy), blink, talk=None or (width, opening))"""
        out = self.skin.copy()
        for k, p in self.p.items():
            a = act[k]
            (dx, dy), sq = a["look"], max(.1, 1 - a["blink"])
            for (cx, cy, hw, hh), al in zip(p.eyes, p.alpha):
                x0, x1, y0, y1 = int(cx - 45), int(cx + 45), int(cy - 45), int(cy + 45)
                m = np.float32([[1, 0, dx], [0, sq, (cy - y0) * (1 - sq) + dy]])
                aa = cv2.warpAffine(al[y0:y1, x0:x1], m, (90, 90))[..., None]
                ff = cv2.warpAffine(self.im[y0:y1, x0:x1], m, (90, 90), borderMode=cv2.BORDER_REPLICATE)
                out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - aa) + ff * aa
            cx, cy, hw, hh = p.mouth
            if a["talk"] is None:
                out = over(out, self.im, p.rest)
            else:
                kw, op = a["talk"]
                o = float(ss(.45, .95, op / kw))                                           # 1 = a round "o", 0 = a wide mouth
                w, up, down = hw * kw, hh + hw * 2 * op * (.22 + .16 * o), hh + hw * 2 * op * (.78 - .16 * o)   # the lower lip does most of the work
                u = (xx - cx) * np.cos(p.tilt) + (yy - cy) * np.sin(p.tilt)
                v = -(xx - cx) * np.sin(p.tilt) + (yy - cy) * np.cos(p.tilt)
                h = np.where(v < 0, up, down)
                n = 2.6 - .5 * o                                                           # a rounded box, an oval for "o"
                f = (np.abs(u / w) ** n + np.abs(v / h) ** n + 1e-9) ** (1 / n)
                g = np.hypot(u / w ** 2, v / h ** 2) / np.maximum(np.hypot(u / w, v / h), 1e-6)
                out = over(out, np.float32([24, 24, 25]), np.float32(np.clip(.5 - (f - 1) / np.maximum(g, 1e-6), 0, 1)))
        return out


B = Scene("clip30-second-v2", {"hero": ((400, 330, 628, 425), (481, 397, 162, 150), 545), "officer": ((685, 280, 900, 372), (850, 270, 180, 235), 465)},
          [(E(481, 397, 140, 125), E(481, 397, 166, 154), 0),
           (E(845, 350, 150, 95) | P([(700, 130), (800, 60), (950, 90), (1010, 160), (960, 190), (720, 190)]),
            E(845, 350, 182, 125) | P([(665, 150), (700, 60), (800, 30), (960, 60), (1040, 150), (1035, 190), (1000, 235), (690, 240), (665, 225)]), E(841, 326, 168, 139))])
C = Scene("clip30-third", {"marco": ((330, 318, 484, 385), (391, 330, 108, 112), 436), "hero": ((600, 390, 740, 450), (690, 388, 98, 98), 480),
                           "officer": ((812, 300, 955, 365), (920, 295, 118, 142), 425)},
          [(E(391, 335, 90, 88) | P([(395, 252), (420, 238), (422, 255)]) | E(268, 392, 12, 16) | E(514, 384, 10, 14),
            E(391, 333, 110, 112) | P([(365, 265), (395, 240), (415, 210), (438, 225), (430, 262)]) | E(264, 388, 36, 46) | E(516, 386, 32, 42), 0),
           (E(690, 388, 82, 80), E(690, 388, 104, 102), 0),
           (E(918, 330, 92, 80) | P([(840, 215), (880, 175), (980, 190), (1020, 225), (990, 245), (840, 245)]),
            E(918, 322, 116, 112) | P([(800, 220), (815, 175), (880, 145), (990, 170), (1045, 215), (1035, 255), (1010, 280), (815, 280)]), 0)])


# ---------------------------------------------------------------- light and camera
def flash(t):
    """red, blue 0..1: two short flashes each, twice a second in turn"""
    u = (t * 1.7) % 1
    f = lambda a: float(np.exp(-((u - a) / .05) ** 2) + .85 * np.exp(-((u - a - .16) / .05) ** 2))
    return min(1, f(.14)), min(1, f(.64))


def glow(im, spot, col, k):
    cx, cy, rx, ry = spot
    return im + np.exp(-((xx - cx) / rx) ** 2 - ((yy - cy) / ry) ** 2)[..., None] * col * k


def light(im, t, side, floor):
    r, b = flash(t)
    lum = (im.mean(2) / 255)[..., None]
    wr, wb = side
    im = im * (1 + (RED / 255 - .55) * .30 * r * wr[..., None] + (BLUE / 255 - .55) * .30 * b * wb[..., None])
    wet = np.clip((yy - floor) / 120, 0, 1)[..., None] * (1 - np.clip(lum * 2.2 - .35, 0, 1))
    return im + wet * lum * (RED * .55 * r + BLUE * .55 * b)


RIGHT = np.clip((xx - 200) / 900, .15, 1); LEFT = np.clip((1150 - xx) / 900, .15, 1)


def out_frame(im, dx, dy, z, ax, ay):
    px, py = ax + (gx - ax) / z, ay + (gy - ay) / z
    d = lambda q: cv2.remap(q.astype(np.float32), px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(im, px - d(dx) - .5, py - d(dy) - .5, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def moved(sc, im, dx, dy):
    f = cv2.remap(im, xx - np.float32(dx), yy - np.float32(dy), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    m = cv2.remap(sc.M, xx - np.float32(dx), yy - np.float32(dy), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return over(f, sc.bg, sc.zone * (1 - m))


ZERO = np.zeros((H, W), np.float32)


def nod(p, deg, down, side=0.):
    a = np.deg2rad(deg)
    return -p.field * a * (yy - p.neck) + p.field * side, p.field * (a * (xx - p.head[0]) + down)


# ---------------------------------------------------------------- shot A: the cuffs
OPEN, SHUT = load("clip30-cuffs-open").astype(np.float32), load("clip30-cuffs-closed").astype(np.float32)


def cut_out():
    """officer = body + the arm that holds the elbow; arm = the arm with the open cuff; steel = second cuff and chain"""
    white = cut(np.uint8(OPEN), P([(1180, 60), (1344, 20), (1344, 700), (1240, 700), (1200, 560), (1160, 400)]) | P([(900, 260), (1060, 215), (1100, 240), (900, 320)])
                | P([(980, 420), (1080, 390), (1200, 350), (1150, 440), (1020, 530)]),
                P([(735, 205), (900, 205), (1040, 160), (1190, -1), (1344, -1), (1344, 756), (1170, 756), (1100, 570), (1010, 590), (900, 560), (910, 390), (1060, 330), (830, 385)])) > 0
    thumb = poly([(752, 222), (790, 214), (836, 216), (836, 372), (822, 372), (822, 300), (790, 296), (756, 282)], 2.5)
    arm = poly([(940, 385), (985, 355), (1088, 354), (1250, 262), (1296, 160), (1350, 60), (1350, 392), (1250, 440), (1150, 498), (1075, 540), (1012, 574), (960, 552), (924, 480), (926, 440)], 0) > .5
    s = lambda m: cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), .8)
    steel = poly([(796, 487), (822, 474), (853, 480), (856, 450), (880, 443), (900, 444), (925, 424), (966, 414), (968, 424), (935, 446), (912, 480), (908, 520), (903, 545), (880, 546), (852, 528),
                  (852, 498), (826, 500), (800, 511)])
    ring = np.maximum(steel, poly([(1062, 545), (1086, 540), (1087, 600), (1068, 640), (1030, 672), (985, 681), (958, 677), (930, 608), (941, 600), (965, 655), (1000, 660), (1035, 645), (1058, 606)]))
    return np.maximum(s(white & ~arm & ~((xx > 905) & (xx < 1128) & (yy > 385))), thumb), s(arm & white), ring


BODY, ARM, STEEL = cut_out()
# the hero with one cuff: the open picture, but the street from the other picture where the officer's arm and steel were
hole = cv2.dilate((np.maximum(ARM, STEEL) > .02).astype(np.uint8), np.ones((13, 13), np.uint8)).astype(np.float32)
hole[:, :796] *= (yy[:, :796] < 390)
ONE = over(OPEN, SHUT, cv2.GaussianBlur(hole, (0, 0), 1.0))
# the officer's body under his moving arm
u8 = np.uint8(cv2.inpaint(np.uint8(OPEN), ((cv2.dilate((ARM > .02).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0) & (xx > 1120)).astype(np.uint8), 9, cv2.INPAINT_TELEA))
BODYC = u8.astype(np.float32)
under = poly([(1126, 300), (1350, 40), (1350, 620), (1190, 620), (1140, 500)], 0) * (ARM > .02)
BODY = np.maximum(BODY, cv2.GaussianBlur(under, (0, 0), 1.0) * (xx > 1127))


CHAIN = STEEL * (xx < 853)                                    # the short chain hangs between the two cuffs
STEEL = STEEL * (xx >= 853)


def chain(im, d):
    k = max(.0, 1 - d / 55)
    if k < .08:
        return im
    src = np.float32(np.where(xx < 797, xx, 797 + (xx - 797) / k))
    return over(im, cv2.remap(OPEN, src, yy, cv2.INTER_LINEAR), cv2.remap(CHAIN, src, yy, cv2.INTER_LINEAR))


def reach(layer, d, up):
    """the hand moves d to the left, the forearm (x > 1120) stretches, the shoulder side stays"""
    k = (1344 - 1120 + d) / (1344 - 1120)
    src = np.where(xx < 1120 - d, xx + d, 1344 - (1344 - xx) / k).astype(np.float32)
    w = np.clip((1344 - src) / 224, 0, 1)
    return cv2.remap(layer, src, np.float32(yy - up * w), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)


def shot_a(t):
    d = 462 * ss(.12, CLICK, t) * (1 - ss(CLICK + .1, CLICK + .75, t))
    up = -26 * np.sin(np.pi * np.clip(d / 462, 0, 1))
    shut = t >= CLICK
    im = over(SHUT if shut else ONE, BODYC, BODY)
    if d > 1:
        sh = cv2.GaussianBlur(np.roll(reach(ARM, d, up), (16, 6), (0, 1)), (0, 0), 14)
        im = im * (1 - .30 * sh[..., None] * (xx < 830)[..., None])
    if not shut:
        im = chain(im, d)
        im = over(im, reach(OPEN, d, up), reach(STEEL, d, up))
    im = over(im, reach(OPEN, d, up), reach(ARM, d, up))
    im = light(im, t, (RIGHT, LEFT), 400)
    r, b = flash(t)
    im = glow(glow(im, (92, 600, 75, 60), RED, .35 * r), (862, 610, 60, 40), BLUE, .4 * b)
    jolt = bump(t, CLICK + .05, .05) * 4
    return out_frame(im, np.zeros((H, W)), np.full((H, W), jolt), 1.0 + .05 * t / CUT1, 570, 470)


# ---------------------------------------------------------------- shots B and C
def shot_b(t, i):
    up = ss(4.55, 4.85, t)
    ans = ss(6.28, 6.5, t)
    im = B.draw({"hero": dict(look=(4 * up, -4.5 * up), blink=max(bump(t, 4.6, .055), bump(t, 6.42, .05)), talk=LIPS["hero"].get(i)),
                 "officer": dict(look=(-3 * (1 - .6 * up) - 3.5 * ans, 2.5 + 3 * ans), blink=max(bump(t, 3.55, .055), bump(t, 6.25, .055)), talk=LIPS["officer"].get(i))})
    h = nod(B.p["hero"], -3.2 * up + .5 * np.sin(2 * np.pi * t / 2.6) + 1.2 * TALK["hero"][i] * .5, 2.5 * (1 - up) + 1.0 * np.sin(2 * np.pi * t / 2.9))
    o = nod(B.p["officer"], -.5 * np.sin(2 * np.pi * t / 3.4) - 1.7 * ans, 1.8 * TALK["officer"][i] + 3 * ans)
    im = moved(B, im, h[0] + o[0], h[1] + o[1])
    im = light(im, t, (RIGHT, LEFT), 520)
    r, b = flash(t)
    im = glow(glow(im, (308, 391, 34, 16), RED, .8 * r), (274, 389, 34, 16), BLUE, .8 * b)
    im = glow(glow(im, (300, 690, 60, 60), RED, .22 * r), (285, 690, 60, 60), BLUE, .22 * b)
    return out_frame(im, ZERO, ZERO, 1.02 + .035 * (t - CUT1) / (CUT2 - CUT1), 660, 330)


ARMS = np.exp(-((xx - 262) / 60) ** 2 - ((yy - 395) / 62) ** 2) + np.exp(-((xx - 512) / 52) ** 2 - ((yy - 395) / 62) ** 2)


def shot_c(t, i):
    u = t - CUT2
    low = ss(.75, 1.5, u)
    im = C.draw({"marco": dict(look=(3 * (1 - ss(1.6, 1.8, u) * .9), 0), blink=max(bump(u, .92, .05), bump(u, 2.82, .055)), talk=LIPS["marco"].get(i)),
                 "hero": dict(look=(-2 * (1 - low), 3.5 * low), blink=bump(u, .7, .06), talk=None),
                 "officer": dict(look=(-3.5 * ss(.1, .35, u), 0), blink=bump(u, 1.95, .055), talk=None)})
    m = nod(C.p["marco"], .9 * np.sin(2 * np.pi * u / 1.9) - 1.0 * ss(1.0, 1.3, u), 1.8 * TALK["marco"][i])
    h = nod(C.p["hero"], 1.4 * low, 7 * low + .6 * np.sin(2 * np.pi * u / 2.4))
    o = nod(C.p["officer"], -1.3 * ss(.1, .5, u), .7 * np.sin(2 * np.pi * u / 2.8))
    dy = ARMS * (2.4 * np.sin(2 * np.pi * u / 1.3) - 4.5 * ss(1.0, 1.2, u) * (1 - ss(2.5, 2.8, u)))
    im = moved(C, im, m[0] + h[0] + o[0], m[1] + h[1] + o[1] + dy)
    im = light(im, t, (RIGHT, LEFT), 520)
    r, b = flash(t)
    im = glow(glow(im, (536, 398, 26, 13), RED, .8 * r), (488, 396, 26, 13), BLUE, .8 * b)
    return out_frame(im, ZERO, ZERO, 1.0 + .03 * u / 3, 640, 400)


def fr(i):
    t = i / FPS
    f = shot_a(t) if t < CUT1 else shot_b(t, i) if t < CUT2 else shot_c(t, i)
    return f.clip(0, 255).astype(np.uint8)


if __name__ == "__main__":
    cv2.setNumThreads(2)
    if len(sys.argv) > 2:
        for t in map(float, sys.argv[2].split(",")):
            cv2.imwrite(f"{sys.argv[3]}/t{t:05.2f}.jpg", cv2.resize(fr(int(round(t * FPS))), (960, 540), interpolation=cv2.INTER_AREA))
        sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    with tempfile.NamedTemporaryFile(suffix=".wav") as w:
        parselmouth.Sound(np.clip(SND, -1, 1), SR).save(w.name, "WAV")
        p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-i", w.name, "-map", "0:v", "-map", "1:a",
                              "-vf", "noise=alls=3:allf=t", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-t", str(SEC), sys.argv[1]], stdin=subprocess.PIPE)
        with ThreadPoolExecutor(4) as ex:
            n = int(SEC * FPS)
            for s in range(0, n, 24):
                for f in ex.map(fr, range(s, min(n, s + 24))):
                    p.stdin.write(f.tobytes())
        p.stdin.close()
        p.wait()
