"""Общите части за поправките на готови клипове (само numpy и scipy). Ползват ги clip3_fix, clip4_fix и clip5_fix."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
import multiprocessing, subprocess, sys
import numpy as np
from scipy import ndimage as nd
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 640, 360, 24
YY, XX = np.mgrid[0:H, 0:W].astype(float)


def load(src):
    raw = subprocess.run([FF, "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float64)


def _one(f):
    return u8(_FRAME(f)).tobytes()


def run(src, n, frame):
    """x 1,2,3 ПАПКА = само кадри; иначе целият клип с оригиналния звук и цветовите настройки на Flow"""
    global _FRAME
    _FRAME = frame
    few = sys.argv[1] == "x"
    todo = list(map(int, sys.argv[2].split(","))) if few else range(n)
    with multiprocessing.get_context("fork").Pool(max(1, min(4, os.cpu_count() - 2))) as pool:
        if few:
            os.makedirs(sys.argv[3], exist_ok=True)
            for f, raw in zip(todo, pool.imap(_one, todo)):
                subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-i", "-", f"{sys.argv[3]}/f{f:03d}.png"], input=raw, check=True)
            return
        p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a",
                              "-c:v", "libx264", "-crf", "13", "-preset", "slow", "-pix_fmt", "yuv420p", "-colorspace", "smpte170m", "-color_primaries", "bt709",
                              "-color_trc", "iec61966-2-1", "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
        for raw in pool.imap(_one, todo, chunksize=4):
            p.stdin.write(raw)
        p.stdin.close()
        code = p.wait()
    sys.exit(code)


def u8(a):
    return np.clip(a + .5, 0, 255).astype(np.uint8)


def poly(p):
    m = np.zeros((H, W), bool)
    for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]):
        if y1 != y2:
            m ^= ((y1 > YY) != (y2 > YY)) & (XX < (x2 - x1) * (YY - y1) / (y2 - y1) + x1)
    return m


def soft(m, s=.7):
    return np.clip(nd.gaussian_filter(m.astype(float), s), 0, 1)


def spread(im, ok, sig):
    """цвят навсякъде, взет само от пикселите ok"""
    d = nd.gaussian_filter(ok.astype(float), sig) + 1e-7
    return np.stack([nd.gaussian_filter(im[..., k] * ok, sig) / d for k in range(3)], -1)


def mix(im, new, a):
    return im * (1 - a[..., None]) + new * a[..., None]


def register(ref, im, box, q=(1, 0, 0), k=10, scale=True, keep=None):
    """къде е отишло парчето box от ref в im: (мащаб, dx, dy) около центъра на box"""
    x0, x1, y0, y1 = box
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(float)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    gy, gx = np.gradient(im)
    q = np.array(q, float)
    for _ in range(40):
        c = [q[0] * (ys - cy) + cy + q[2], q[0] * (xs - cx) + cx + q[1]]
        a, dx, dy = (nd.map_coordinates(z, c, order=1, mode="nearest") for z in (im, gx, gy))
        e = ref[y0:y1, x0:x1] - a
        w = 1 / (1 + (e / k) ** 2)
        w = w * ((c[0] > 1) & (c[0] < H - 2) & (c[1] > 1) & (c[1] < W - 2))     # извън кадъра не се брои
        if keep is not None:
            w = w * keep[y0:y1, x0:x1]
        J = np.stack([(dx * (xs - cx) + dy * (ys - cy)) * scale, dx, dy], -1)
        d = np.linalg.solve(np.einsum("ijk,ij,ijl->kl", J, w, J) + 1e-3 * np.eye(3), np.einsum("ijk,ij,ij->k", J, w, e))
        q += d
        if np.abs(d[1:]).max() < .003:
            break
    return q


def detail(g):
    """само рисунъкът, без промените в светлината"""
    d = g - nd.gaussian_filter(g, 6)
    return 20 * d / (np.sqrt(nd.gaussian_filter(d * d, 10)) + 2)


def warp(a, q, c, move=(0, 0)):
    """пренася картинка или маска от опорния кадър в друг (q от register, c = център на box)"""
    co = [(YY - move[1] - c[1] - q[2]) / q[0] + c[1], (XX - move[0] - c[0] - q[1]) / q[0] + c[0]]
    if a.ndim == 2:
        return nd.map_coordinates(a, co, order=1, mode="nearest")
    return np.stack([nd.map_coordinates(a[..., k], co, order=1, mode="nearest") for k in range(3)], -1)


def navy(im):
    """тъмносинята тениска"""
    return (nd.gaussian_filter(im[..., 2] - im[..., 0], .8) > 4) & (im.mean(-1) < 125)


def unwrite(im, area, up=7):
    """маха светлите букви от тениската; area е мека маска (0–1) къде може да има надпис, без волана и ръката"""
    g = im.mean(-1)
    warm = nd.gaussian_filter(im[..., 0] - im[..., 2], .7)                 # воланът и отблясъкът му са топли, буквите са сиви
    shirt = warm < -7
    inside = area > .5
    base = shirt & (g < 118)
    if not (inside & base).any():
        return im
    med = np.median(g[inside & base])
    top = g - nd.grey_opening(g, size=(9, 9))                               # тънкото и светло спрямо плата около него
    bad = inside & (top > up) & (g > med - 5) & (warm < 16)
    if not bad.any():
        return im
    ok = base & (g > med - 15) & ~nd.binary_dilation(bad, iterations=2)
    near = nd.gaussian_filter(ok.astype(float), 2.5) > .03
    new = np.where(near[..., None], spread(im, ok, 2.5), spread(im, ok, 9))
    a = soft(nd.binary_dilation(bad, iterations=2), .6) * nd.gaussian_filter(((g > med - 22) & (warm < 16)).astype(float), .4)
    return mix(im, new, np.maximum(a, bad * 1.) * np.clip(area * 1.6, 0, 1))


DISK = np.hypot(*np.mgrid[-4:5, -4:5]) <= 4.3


def clean_shirt(im, box, up=6, hand_near=True):
    """маха светлия надпис от тениската в box; ръката пред него се очертава наново, за да няма остатъци по ръба ѝ"""
    x0, x1, y0, y1 = box
    g = im.mean(-1)
    navy = (nd.gaussian_filter(im[..., 2] - im[..., 0], .7) > 7) & (g < 118)
    inside = np.zeros((H, W), bool)
    inside[y0:y1, x0:x1] = True
    if (inside & navy).sum() < 30:
        return im
    med = np.median(g[inside & navy])
    white = g > (med + 200) / 2
    hand = nd.binary_opening(white, DISK) if hand_near else nd.binary_opening(white, np.ones((5, 5)))
    if hand_near:
        zone = nd.binary_erosion(nd.binary_closing(navy | hand, DISK), iterations=2) & ~hand
    else:                                                     # само вътре в плата, далеч от всеки ръб
        zone = nd.binary_erosion(nd.binary_closing(navy & (g > 45), np.ones((3, 3)), iterations=3), iterations=1) & ~nd.binary_dilation(hand, iterations=2)
    top = g - nd.grey_opening(np.where(hand, med, g), size=(11, 11))
    bad = inside & zone & (top > up) & ((g > med + up) | (top > 14))
    if hand_near:                                             # ивицата по ръба на ръката не е надпис, ако до нея няма букви
        rim = nd.binary_dilation(hand, iterations=2)
        core = bad & ~rim
        bad = core | (bad & rim & nd.binary_dilation(core, iterations=9))
    if not bad.any():
        return im
    ok = navy & (g > med - 18) & ~nd.binary_dilation(bad, iterations=2) & ~nd.binary_dilation(hand, iterations=2)
    near = nd.gaussian_filter(ok.astype(float), 2.5) > .03
    cloth = np.where(near[..., None], spread(im, ok, 2.5), spread(im, ok, 9))
    if hand_near and hand.any():
        skin = spread(im, nd.binary_erosion(hand, iterations=2), 2)
        cloth = mix(cloth, skin, np.clip((nd.gaussian_filter(hand.astype(float), 1.3) - .5) * 2.2 + .5, 0, 1))
    return mix(im, cloth, soft(nd.binary_dilation(bad, iterations=3 if hand_near else 2), .5))


def blobs(im, box, dark=100, small=8):
    """тъмните петна (очи, уста) в box: списък от x0, x1, y0, y1, брой пиксели"""
    x0, x1, y0, y1 = box
    l, _ = nd.label(im.mean(-1)[y0:y1, x0:x1] < dark)
    out = []
    for i, s in enumerate(nd.find_objects(l), 1):
        n = int((l[s] == i).sum())
        if n > small:
            out.append((s[1].start + x0, s[1].stop + x0, s[0].start + y0, s[0].stop + y0, n))
    return out


def wipe(im, box, grow=3):
    """кожата без окото или устата в box"""
    x0, x1, y0, y1 = box
    hole = np.zeros((H, W), bool)
    hole[max(0, y0 - grow):y1 + grow, max(0, x0 - grow):x1 + grow] = True
    ring = nd.binary_dilation(hole, iterations=6) & ~hole & (im.mean(-1) > 120)
    return mix(im, spread(im, ring, 5), soft(hole, 1))


def cut(im, box, grow=3):
    """петното от box като „колко пъти по-тъмно е от кожата“, за да се залепи върху друго лице"""
    skin = wipe(im, box, grow)
    r = np.clip(im / np.maximum(skin, 1), 0, 1.25)
    m = np.zeros((H, W))
    m[max(0, box[2] - grow):box[3] + grow, max(0, box[0] - grow):box[1] + grow] = 1
    return 1 + (r - 1) * soft(m, .7)[..., None], ((box[0] + box[1] - 1) / 2, (box[2] + box[3] - 1) / 2)


def paste(im, patch, c, at, sx=1., sy=None, turn=0., flip=1):
    """лепи петното с център at; sx и sy са мащабът, turn е наклонът в градуси"""
    sy = sx if sy is None else sy
    t = np.deg2rad(turn)
    dx, dy = XX - at[0], YY - at[1]
    u, v = (np.cos(t) * dx + np.sin(t) * dy) / sx * flip, (-np.sin(t) * dx + np.cos(t) * dy) / sy
    co = [c[1] + v, c[0] + u]
    return im * np.stack([nd.map_coordinates(patch[..., k], co, order=1, mode="constant", cval=1) for k in range(3)], -1)
