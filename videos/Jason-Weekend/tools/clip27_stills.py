"""Clip 27 without credits: the two approved frames animated here, the sound comes from the Flow clip (clips/sources/clip27-v1.mp4).

Flow drew Marco's hair tuft, eyelids and fingers on the hero and another car and alley, so only its sound is used.
Shot A 0-4.5 s: hiding, the spotlight finds him. Shot B 4.5-10 s: the call.
Run from videos/Jason-Weekend:  python tools/clip27_stills.py SOUND.wav OUT.mp4 [t,t,t OUTDIR]   (the last two: only test pictures)
"""
import subprocess
import sys

import cv2
import imageio_ffmpeg
import numpy as np

FF, FPS, CUT, SEC = imageio_ffmpeg.get_ffmpeg_exe(), 24, 4.5, 10.0
OW, OH = 1920, 1080
W, H = 1344, 756
WARM = np.array([0.90, 0.98, 1.0], np.float32)      # BGR of the spotlight #FFF3C4, softened
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
gy, gx = np.mgrid[0:OH, 0:OW].astype(np.float32)
gx, gy = (gx + .5) * W / OW, (gy + .5) * H / OH


def ss(a, b, t):
    t = np.clip((t - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def bump(t, c, s):
    return float(np.exp(-((t - c) / s) ** 2))


class Face:
    """The picture without eyes, plus the two eyes as patches that can move and blink."""

    def __init__(self, path, eyes):
        im = cv2.imread(path)
        assert im.shape[:2] == (H, W)
        self.eyes, mask = [], np.zeros((H, W), np.uint8)
        for cx, cy, hw, hh in eyes:
            cv2.ellipse(mask, (int(cx * 16), int(cy * 16)), (int((hw * 1.22 + 2) * 16), int((hh * 1.22 + 2) * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4)
        # smooth skin: normalised blur of the skin around the hole, wide kernel, a few passes
        ok = (mask == 0).astype(np.float32)
        f = im.astype(np.float32)
        s = max(e[3] for e in eyes) * 0.9
        num = cv2.GaussianBlur(f * ok[..., None], (0, 0), s)
        den = cv2.GaussianBlur(ok, (0, 0), s)[..., None] + 1e-4
        soft = cv2.GaussianBlur((mask > 0).astype(np.float32), (0, 0), 1.2)[..., None]
        self.skin = f * (1 - soft) + num / den * soft
        for cx, cy, hw, hh in eyes:
            a = np.clip((1 - np.hypot((xx - cx) / hw, (yy - cy) / hh)) * min(hw, hh) + .8, 0, 1)
            self.eyes.append((cx, cy, f, a))

    def draw(self, dx, dy, close):
        out = self.skin.copy()
        sq = max(.10, 1 - close)
        for cx, cy, f, a in self.eyes:
            m = np.float32([[1, 0, dx], [0, sq, cy * (1 - sq) + dy]])
            x0, x1, y0, y1 = int(cx - 60), int(cx + 60), int(cy - 60), int(cy + 60)
            aa = cv2.warpAffine(a, m, (W, H), flags=cv2.INTER_LINEAR)[y0:y1, x0:x1, None]
            ff = cv2.warpAffine(f, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[y0:y1, x0:x1]
            out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - aa) + ff * aa
        return out


A = Face("frames/clip27-start.jpg", [(1010, 431, 8.6, 9.6), (1088.6, 430.4, 9.0, 9.4)])
B = Face("frames/clip27-second.jpg", [(574.5, 295.5, 21.5, 27.5), (808.5, 293.5, 26.5, 28)])
NOMOUTH = Face("frames/clip27-second.jpg", [(686, 354, 37, 9)]).skin      # the same skin without the closed mouth
MOUTH = cv2.GaussianBlur(((abs(xx - 686) < 56) & (abs(yy - 354) < 26)).astype(np.float32), (0, 0), 3)[..., None]


def lit(im, gain, haze):
    g = gain[..., None]
    out = im * g / (1 + np.clip(g - 1, 0, None) * im / 255 * .95)
    w = np.clip(g - .8, 0, 1)
    return out * (1 - w * (1 - WARM)) + haze[..., None] * WARM


def cone(apex, cx, cy, rx, ry, soft):
    k = np.zeros((H // 2, W // 2), np.uint8)
    pts = np.float32([[apex[0] - 14, apex[1]], [apex[0] + 14, apex[1]], [cx + rx, cy], [cx - rx, cy]]) / 2
    cv2.fillPoly(k, [np.int32(pts * 16)], 255, cv2.LINE_AA, 4)
    cv2.ellipse(k, (int(cx * 8), int(cy * 8)), (int(rx * 8), int(ry * 8)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4)
    p = np.zeros_like(k)
    cv2.ellipse(p, (int(cx * 8), int(cy * 8)), (int(rx * 8), int(ry * 8)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4)
    f = lambda q, s: cv2.resize(cv2.GaussianBlur(q.astype(np.float32) / 255, (0, 0), s), (W, H))
    return f(k, soft), f(p, 3)


def out_frame(im, dx, dy, z, ax, ay):
    px, py = ax + (gx - ax) / z, ay + (gy - ay) / z
    d = lambda q: cv2.remap(q.astype(np.float32), px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(im, px - d(dx) - .5, py - d(dy) - .5, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


FROND_A = np.clip((250 - yy) / 200, 0, 1) * np.clip((xx - 900) / 80, 0, 1)
FROND_B = np.clip((190 - yy) / 120, 0, 1) * np.clip((xx - 960) / 60, 0, 1) + np.clip((90 - yy) / 60, 0, 1) * np.clip(1 - abs(xx - 830) / 70, 0, 1)
HEAD_A = np.clip(1.6 - np.hypot((xx - 1047) / 80, (yy - 418) / 66), 0, .5) * 2 * (1 - ss(462, 482, yy))
PHONE = ss(0, 1, 1.7 - np.hypot((xx - 512) / 72, (yy - 512) / 92))


def shot_a(t):
    find = ss(3.0, 3.55, t)
    cx = -170 + 610 * ss(.7, 1.9, t) + 34 * np.sin(1.7 * t) * (1 - find)
    cy = 560 + 78 * ss(.7, 1.9, t) + 6 * np.sin(2.3 * t)
    cx, cy = cx * (1 - find) + (1052 + 3 * np.sin(5 * t)) * find, cy * (1 - find) + (428 + 2 * np.sin(6.1 * t)) * find
    rx, ry = 135 + 5 * find, 40 + 88 * find
    k, pool = cone((560 + 120 * find, -330), cx, cy, rx, ry, 7)
    on = ss(.7, 1.1, t)
    flick = 1 + .03 * np.sin(2 * np.pi * 9 * t)
    eye = ss(.95, 1.25, t)
    dx = np.clip((cx - 1047) / 210, -1, 0) * 3.4 * eye
    dy = 1.6 * eye * (1 - find)
    im = A.draw(dx, dy, max(bump(t, .45, .055), bump(t, 3.72, .06)))
    gain = (1 - .30 * on) + pool * 1.75 * on * flick
    im = lit(im, gain, k * 58 * (.55 + .45 * np.clip(1 - yy / 620, 0, 1)) * on * flick)
    duck = 5.5 * ss(3.5, 3.72, t) + 1.2 * np.sin(2 * np.pi * t / 2.7)
    wind = .6 + 1.5 * on
    return out_frame(im, FROND_A * wind * 2.4 * np.sin(2 * np.pi * 1.1 * t + yy / 55), HEAD_A * duck + FROND_A * wind * 1.6 * np.sin(2 * np.pi * 1.5 * t + xx / 60),
                     1 + .045 * t / CUT, 760, 420)


def shot_b(t, talk):
    u = t - CUT
    k, _ = cone((730 + 5 * np.sin(2.1 * t), -420), 716 + 9 * np.sin(2.1 * t), 700, 400, 120, 9)
    flick = 1 + .025 * np.sin(2 * np.pi * 9 * t)
    look = ss(6.62, 6.85, t) * (1 - ss(8.42, 8.62, t))
    im = B.draw(-7 * look, 5 * look, max(bump(t, 6.5, .055), bump(t, 8.45, .06), .0))
    if talk > .03:
        hw, top = 37 - 9 * talk, 354 - 5.5
        bot = 354 + 5.5 + 21 * talk
        # the skin without the slit, then the open mouth
        cy, hh = (top + bot) / 2, (bot - top) / 2
        r = min(hh, hw)
        q = np.hypot(np.clip(abs(xx - 686) - (hw - r), 0, None), (yy - cy) * r / hh) - r
        im = im * (1 - MOUTH) + NOMOUTH * MOUTH
        a = np.clip(.5 - q, 0, 1)[..., None]
        im = im * (1 - a) + np.float32([26, 25, 26]) * a
    buzz = max(ss(6.5, 6.56, t) * (1 - ss(7.2, 7.3, t)), 0)
    glow = (.10 + .20 * ss(6.5, 6.6, t) + .10 * buzz * np.sin(2 * np.pi * 3 * t)) * np.exp(-((xx - 560) / 95) ** 2 - ((yy - 425) / 75) ** 2)
    im = lit(im, .34 + k * .88 * flick, k * 26 * np.clip(1.1 - yy / 700, .1, 1) * flick)
    im += (glow * (im.mean(2) > 95))[..., None] * np.float32([46, 26, 8])
    lift = 13 * ss(7.0, 7.4, t)
    ang = np.deg2rad(-.7 * bump(t, 5.55, .5) - .9 * ss(6.6, 7.0, t) * (1 - ss(8.4, 8.8, t)) + .8 * ss(8.6, 9.0, t) + .12 * np.sin(2 * np.pi * t / 2.9))
    hm = (1 - ss(1.0, 1.45, np.hypot((xx - 723) / 229, (yy - 300) / 214))) * (1 - ss(470, 520, yy))
    dx = -hm * ang * (yy - 505) + PHONE * buzz * 1.7 * np.sin(2 * np.pi * 11 * t) + FROND_B * 3 * np.sin(2 * np.pi * 1.2 * t + yy / 50)
    dy = hm * (ang * (xx - 723) + 1.3 * np.sin(2 * np.pi * t / 3)) - PHONE * lift
    return out_frame(im, dx, dy, 1 + .05 * u / (SEC - CUT), 700, 330)


def envelope(wav):
    x = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", wav, "-ac", "1", "-ar", "24000", "-af", "highpass=f=200", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32)
    x = np.pad(x, (0, 24000))
    e = np.array([np.sqrt((x[max(0, i * 1000 - 400):i * 1000 + 1400] ** 2).mean()) for i in range(int(SEC * FPS))])
    out = np.zeros_like(e)
    for a, b in ((4.98, 6.08), (8.68, 9.56)):                 # only the hero's lines move the mouth
        s = slice(int(a * FPS), int(b * FPS) + 1)
        v = np.clip(e[s] / np.percentile(e[s], 88), 0, 1.1) ** .9
        out[s] = np.where(v < .16, 0, v)
    return np.clip(np.convolve(out, [.22, .56, .22], "same"), 0, 1)


if __name__ == "__main__":
    env = envelope(sys.argv[1])
    fr = lambda i: (shot_a(i / FPS) if i / FPS < CUT else shot_b(i / FPS, env[i])).clip(0, 255).astype(np.uint8)
    if len(sys.argv) > 3:
        for t in map(float, sys.argv[3].split(",")):
            cv2.imwrite(f"{sys.argv[4]}/t{t:05.2f}.png", fr(int(round(t * FPS))))
        sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-i", sys.argv[1], "-map", "0:v", "-map", "1:a",
                          "-vf", "noise=alls=3:allf=t", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(SEC), sys.argv[2]], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(3) as ex:
        n = int(SEC * FPS)
        for s in range(0, n, 24):
            for f in ex.map(fr, range(s, min(n, s + 24))):
                p.stdin.write(f.tobytes())
    p.stdin.close()
    p.wait()
