"""Клип 2 без кредити: сменя кой говори в началото, маха висящото огледало и веждите.

~/.stories-tools/venv/bin/python tools/clip2_fix.py ИЗХОД.mp4        целият клип
~/.stories-tools/venv/bin/python tools/clip2_fix.py x 42,48 ПАПКА    само кадри за проверка

1. „Is it new?“ (кадри 42–53): Flow мърдаше устата на левия. Същите истински устни се пренасят огледално
   на героя вдясно, а левият остава със затворена уста. „It was. In 1989.“ си е на левия и не се пипа.
2. Огледалото: щом падне (кадър 115), на вратата остава само жицата.
3. Веждите на героя (кадри 138–185) се запълват с бялото на главата.
"""
import subprocess, sys, os
import numpy as np
from scipy import ndimage as nd
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC = "clips/sources/clip2-flow.mp4"
W, H, FPS = 640, 360, 24
V = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                 capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W, 3).astype(np.float64)
G = V.mean(-1)
INK = np.array([34., 33., 35.])


def fill(box, bad, ok=None, sig=2.5):
    """запълва bad с гладък цвят от здравите пиксели наоколо"""
    w = (~bad if ok is None else ok & ~bad).astype(float)
    d = nd.gaussian_filter(w, sig) + 1e-6
    s = np.stack([nd.gaussian_filter(box[..., k] * w, sig) / d for k in range(3)], -1)
    soft = np.clip(nd.gaussian_filter(bad.astype(float), .7) * 1.6, 0, 1)[..., None]
    if ok is not None:
        soft = soft * ok[..., None]
    return box * (1 - soft) + s * soft


# ---------------------------------------------------------------- устите
A, B = 41, 54                                # левият е със затворена уста в тези два кадъра
EYE = np.array([[149., 165.5], [159., 168.5]])
OFF = np.array([[23., 10.4], [22., 12.4]])   # от окото до затворената уста
HM, SC = np.array([478., 187.4]), 1.12       # устата на героя и колко по-голяма е от тази на левия
ex = np.interp(range(A, B + 1), [41, 43, 45, 47, 49, 51, 54], [149, 149.5, 151, 153, 154.7, 157, 159])


def cl(f):
    """къде би била затворената уста на левия в кадър f"""
    t = (f - A) / (B - A)
    return np.array([ex[f - A], EYE[0, 1] * (1 - t) + EYE[1, 1] * t]) + OFF[0] * (1 - t) + OFF[1] * t


def ink(f, c, rx=13, ry=10):
    """колко тъмен е всеки пиксел около устата: 0 = бяло, 1 = уста"""
    x0, y0 = int(round(c[0])) - rx, int(round(c[1])) - ry
    s = (slice(y0, y0 + 2 * ry + 1), slice(x0, x0 + 2 * rx + 1))
    g = G[f][s]
    l, n = nd.label(g < 120)
    keep = np.zeros(g.shape, bool)
    for i in range(1, n + 1):                # само устата, без окото
        yy, xx = np.nonzero(l == i)
        if abs(xx.mean() - rx) < 6 and abs(yy.mean() - ry) < 6:
            keep |= l == i
    near = nd.binary_dilation(keep, iterations=2)
    bg = nd.gaussian_filter(g * ~near, 3) / (nd.gaussian_filter((~near).astype(float), 3) + 1e-6)
    return np.clip((bg - g) / (bg - 36), 0, 1) * near, near, s, (x0, y0)


def mouths(f, im):
    a, near, s, (x0, y0) = ink(f, cl(f))
    # левият: старата уста се маха и се слага затворената от кадри 41 и 54
    im[s] = fill(im[s], near)
    yy, xx = np.mgrid[s[0], s[1]].astype(float)
    t = (f - A) / (B - A)
    shut = 0
    for k, w in ((A, 1 - t), (B, t)):
        ak, _, _, (kx, ky) = ink(k, cl(k))
        d = cl(f) - cl(k)
        shut = shut + w * nd.map_coordinates(ak, [yy - d[1] - ky, xx - d[0] - kx], order=1)
    shut = np.clip(shut * 1.15, 0, 1)[..., None]
    im[s] = im[s] * (1 - shut) + INK * shut
    # героят: неговата затворена уста се маха и идват истинските устни, обърнати огледално
    _, nh, sh, _ = ink(f, HM, 12, 9)
    im[sh] = fill(im[sh], nh)
    yy, xx = np.mgrid[sh[0], sh[1]].astype(float)
    m = nd.map_coordinates(a, [cl(f)[1] + (yy - HM[1]) / SC - y0, cl(f)[0] - (xx - HM[0]) / SC - x0], order=1)[..., None]
    im[sh] = im[sh] * (1 - m) + INK * m


# ---------------------------------------------------------------- огледалото
from_px = lambda p: [(174 + x / 12, 140 + y / 12) for x, y in p]     # начертано върху 12 пъти увеличен кадър
POLY = from_px([(608, 418), (682, 418), (705, 505), (780, 565), (808, 905), (735, 955), (695, 930), (590, 855),
                (530, 890), (405, 868), (362, 795), (370, 715), (535, 465)])


def poly(p):
    y, x = np.mgrid[0:H, 0:W] + .5
    m = np.zeros((H, W), bool)
    for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]):
        if y1 != y2:
            m ^= ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / (y2 - y1) + x1)
    return m


HANG = poly(POLY)
REF = 165                                    # маската е начертана върху този кадър
STILL = V[REF]
SLOPE = .37                                  # линиите на вратата вървят надолу надясно


def follow():
    """камерата се движи бавно: за всеки кадър намира къде е отишла вратата (мащаб + отместване)"""
    ys, xs = np.mgrid[96:206, 196:300].astype(float)
    use = ~nd.binary_dilation(HANG, iterations=3)[96:206, 196:300]
    ref = nd.gaussian_filter(G[REF], 1.2)
    out = {REF: np.array([1., 0., 0.])}
    for step, end in ((-1, 113), (1, 186)):
        q = out[REF].copy()
        for f in range(REF + step, end, step):
            im = nd.gaussian_filter(G[f], 1.2)
            gy, gx = np.gradient(im)
            for _ in range(12):
                X, Y = q[0] * (xs - 240) + 240 + q[1], q[0] * (ys - 150) + 150 + q[2]
                a, dx, dy = (nd.map_coordinates(z, [Y, X], order=1) for z in (im, gx, gy))
                e = (ref[96:206, 196:300] - a)
                w = use / (1 + (e / 8) ** 2)             # лентата и главата пречат: тежат малко
                J = np.stack([dx * (xs - 240) + dy * (ys - 150), dx, dy], -1)
                d = np.linalg.solve(np.einsum("ijk,ij,ijl->kl", J, w, J) + 1e-3 * np.eye(3), np.einsum("ijk,ij,ij->k", J, w, e))
                q = q + d
                if np.abs(d[1:]).max() < .005:
                    break
            out[f] = q.copy()
    k = sorted(out)
    m = nd.gaussian_filter1d(np.array([out[f] for f in k]), 1.2, axis=0)
    return dict(zip(k, m))


PATH = follow()


def to(f, a, move=(0, 0)):
    """пренася нещо от кадър REF на мястото му в кадър f"""
    z, tx, ty = PATH[f]
    y, x = np.mgrid[0:H, 0:W].astype(float)
    c = [(y - move[1] - 150 - ty) / z + 150, (x - move[0] - 240 - tx) / z + 240]
    if a.ndim == 2:
        return nd.map_coordinates(a, c, order=1)
    return np.stack([nd.map_coordinates(a[..., k], c, order=1) for k in range(3)], -1)


def door():
    p = STILL.copy()
    ys, xs = np.nonzero(HANG)
    for y, x in zip(ys, xs):
        e = []
        for d in (-1, 1):
            t = d
            while HANG[int(round(y + SLOPE * t)), x + t]:
                t += d
            t += d
            c = [nd.map_coordinates(STILL[..., k], [[y + SLOPE * u for u in (t, t + d, t + 2 * d)], [x + u for u in (t, t + d, t + 2 * d)]], order=1).mean() for k in range(3)]
            e.append((abs(t), np.array(c)))
        p[y, x] = (e[0][1] * e[1][0] + e[1][1] * e[0][0]) / (e[0][0] + e[1][0])
    return p


DOOR = door()
SOFT = np.clip(nd.gaussian_filter(nd.binary_dilation(HANG).astype(float), .8), 0, 1)
BODY = poly(from_px([(608, 418), (682, 418), (705, 505), (725, 570), (720, 640), (600, 835), (530, 880), (405, 860), (375, 795), (380, 715), (535, 465)]))
DROP, FALL = 115, (-7, 19)                   # в този кадър огледалото е на половината път до земята


def mirror(f, im):
    red = (im[..., 0] - im[..., 1] > 45) & (im[..., 0] > 90)
    front = np.clip(nd.gaussian_filter(nd.binary_dilation(red).astype(float), .6), 0, 1)
    a = (to(f, SOFT) * (1 - front))[..., None]
    clean = to(f, DOOR)
    out = im * (1 - a) + clean * a
    if f == DROP:
        arm = nd.binary_dilation((im.min(-1) > 135) & (np.abs(im - clean).max(-1) > 35) & (to(f, SOFT) < .3), iterations=2)
        b = (to(f, nd.gaussian_filter(BODY.astype(float), .6), FALL) * (1 - front) * ~arm)[..., None]
        out = out * (1 - b) + to(f, STILL, FALL) * b
    im[:] = out


# ---------------------------------------------------------------- веждите
def brows(f, im):
    x0, x1, y0, y1 = 436, 512, 134, 186
    s = (slice(y0, y1), slice(x0, x1))
    g = G[f][s]
    l, n = nd.label(nd.binary_opening(g < 95, iterations=2))
    best = None
    for i in range(1, n + 1):                # голямото око: тъмно петно вътре в главата
        yy, xx = np.nonzero(l == i)
        if 35 < len(xx) < 130 and xx.min() > 20 and (best is None or xx.mean() > best[0]):   # най-дясното: устата е по-вляво
            low = yy > yy.max() - 6
            best = ((xx[low].min() + xx[low].max()) / 2, yy.max() - 5.3)
    if best is None:
        print("няма око в кадър", f, file=sys.stderr)
        return
    cx, cy = best
    yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(float)
    head = nd.binary_fill_holes(nd.binary_opening(g > 150, iterations=2))
    lab, _ = nd.label(head)
    head = lab == lab[int(cy) - 10, int(cx) + 12]
    head = nd.binary_closing(np.pad(head, 12), iterations=6)[12:-12, 12:-12]
    dark = nd.grey_closing(g, size=(17, 17)) - g > 5
    r = np.sqrt(((xx - cx) / 6.) ** 2 + ((yy - cy) / 5.9) ** 2)
    out = np.clip((r - 1) * 6 + .5, 0, 1)                              # 0 вътре в окото, 1 извън него
    zone1 = (abs(xx - cx) < 14) & (yy < cy - 1.5) & (yy > cy - 17)
    left = np.where(head.any(1), head.argmax(1), 999)[:, None]        # ръбът на главата вляво
    zone2 = (yy < cy - 6.5) & (yy > cy - 18) & (xx < left + 11)
    bad = dark & (zone1 | zone2) & head & (r > .95)
    if bad.any():
        bad = nd.binary_dilation(bad) & head
        ok = (nd.binary_erosion(head, iterations=2) & ~dark).astype(float)
        d = nd.gaussian_filter(ok, 2.5) + 1e-6
        white = np.stack([nd.gaussian_filter(im[s][..., k] * ok, 2.5) / d for k in range(3)], -1)
        a = np.clip(nd.gaussian_filter(bad.astype(float), .7) * 1.6, 0, 1) * out * np.clip((xx - left) / 2, 0, 1)
        im[s] = im[s] * (1 - a[..., None]) + white * a[..., None]


def frame(f):
    im = V[f].copy()
    if A < f < B:
        mouths(f, im)
    if DROP <= f < 186:
        mirror(f, im)
    if 138 <= f < 186:
        brows(f, im)
    return np.clip(im + .5, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    if sys.argv[1] == "x":
        os.makedirs(sys.argv[3], exist_ok=True)
        for f in map(int, sys.argv[2].split(",")):
            subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-i", "-", f"{sys.argv[3]}/f{f:03d}.png"], input=frame(f).tobytes(), check=True)
    else:
        p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", SRC,
                              "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "13", "-preset", "slow", "-pix_fmt", "yuv420p",
                              # същите цветови настройки като клиповете от Flow, за да се лепят без промяна на цвета
                              "-colorspace", "smpte170m", "-color_primaries", "bt709", "-color_trc", "iec61966-2-1", "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
        for f in range(len(V)):
            p.stdin.write(frame(f).tobytes())
        p.stdin.close()
        sys.exit(p.wait())
