"""Клип 1: истинските устни и гласът от Flow върху седемте салона. Героят стои на едно място, сменя се само колата. 0 кредита.

От папката на проекта:  ~/.stories-tools/venv/bin/python tools/clip1_salons.py OUT.mp4 [t,t,t OUTDIR]   (последните две: само пробни кадри)
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import imageio_ffmpeg
import numpy as np
from scipy import ndimage as nd
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import splu

FF = imageio_ffmpeg.get_ffmpeg_exe()
SRC = "clips/sources/clip1-flow.mp4"
FPS, N, W, H = 24, 240, 1920, 1080
# смяна точно преди думата (времената са от звука на Flow)
CUTS = [(0.00, "s-class"), (1.12, "gle"), (1.90, "a-class"), (3.70, "300-sl"), (4.92, "c63"), (6.92, "g-class"), (7.85, "e212"), (8.70, "s-class")]
K = 1936 / 640                # Flow 640x360 -> кадър 1936x1080, от който се вземат средните 1920
OX = 8
HEAD = np.array([770., 366.])
MOVE = .35                    # каква част от движението на главата остава


def raw(src, vf, pix, shape):
    c = [FF, "-v", "error", "-i", src] + (["-vf", vf] if vf else []) + ["-f", "rawvideo", "-pix_fmt", pix, "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.uint8).reshape(shape).astype(np.float32)


flow = raw(SRC, None, "rgb24", (-1, 360, 640, 3))[:N]
gray = flow.mean(-1)


def eyes(g):
    lab, n = nd.label(g[88:135, 205:330] < 120)
    best = [None, None]
    for i in range(1, n + 1):
        q = lab == i
        a = q.sum()
        cy, cx = nd.center_of_mass(q)
        cx, cy = cx + 205, cy + 88
        for k, (ex, lo) in enumerate(((229, 200), (308, 55))):
            if a >= lo and abs(cx - ex) < 14 and (best[k] is None or abs(cx - ex) < abs(best[k][0] - ex)):
                best[k] = (cx, cy)
    return best


def pose(g):
    a, b = np.array(eyes(g), np.float64)
    return np.r_[(a + b) / 2, np.arctan2(b[1] - a[1], b[0] - a[0])]


base = raw("frames/opening/s-class.jpg", "scale=640:360:flags=area", "gray", (360, 640))
P0 = pose(base)
PF = np.array([pose(g) for g in gray])
SM = nd.gaussian_filter1d(PF - P0, 1.6, axis=0) * MOVE


def rot(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


DARK = np.array([44., 43., 45.])

# прозорец около устата в големия кадър
MX, MY = int(415.3 * 2 - OX), int(204.2 * 2)
X0, X1, Y0, Y1 = MX - 100, MX + 100, MY - 56, MY + 70
wy, wx = np.mgrid[Y0:Y1, X0:X1].astype(np.float64)


def lips(f):
    """истинската уста от кадъра на Flow, изправена към позата на главата в снимката"""
    p = np.stack([(wx + OX + .5) / K - .5 - P0[0], (wy + .5) / K - .5 - P0[1]])
    q = np.einsum("ij,jhw->ihw", rot(PF[f, 2] - P0[2]), p)
    c = [q[1] + PF[f, 1], q[0] + PF[f, 0]]
    rgb = np.stack([nd.map_coordinates(flow[f, ..., k], c, order=3, mode="nearest") for k in range(3)], -1)
    g = nd.gaussian_filter(rgb.mean(-1), 1.8)
    skin = np.percentile(g, 60)
    d = np.clip((skin - g) / (skin - 45), 0, 1)
    a = np.clip((d - .38) / .26, 0, 1)
    a = a * a * (3 - 2 * a)
    lab, n = nd.label(a > .3)
    if n > 1:                 # само устата, без ръба на окото
        cen = nd.center_of_mass(a, lab, range(1, n + 1))
        k = min(range(n), key=lambda i: abs(cen[i][1] - 100) + abs(cen[i][0] - 60)) + 1
        a = a * nd.binary_dilation(lab == k, iterations=3)
    return a[..., None], DARK * .8 + np.minimum(nd.gaussian_filter(rgb, (2, 2, 0)), 62) * .2


def clean(im):
    """маха нарисуваната уста от снимката (плавно запълване от краищата)"""
    r = im[Y0:Y1, X0:X1].copy()
    g = r.mean(-1)
    m = g < np.percentile(g, 60) - 26
    lab, n = nd.label(m)
    k = lab[Y1 - Y0 - 70 - 4:Y1 - Y0 - 70 + 5, 90:110]
    m = nd.binary_dilation(lab == np.bincount(k[k > 0]).argmax(), iterations=7)
    idx = -np.ones(m.shape, int)
    idx[m] = np.arange(m.sum())
    A = lil_matrix((m.sum(), m.sum()))
    b = np.zeros((m.sum(), 3))
    for y, x in zip(*np.nonzero(m)):
        i = idx[y, x]
        A[i, i] = 4
        for v, u in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if m[v, u]:
                A[i, idx[v, u]] = -1
            else:
                b[i] += r[v, u]
    r[m] = splu(A.tocsc()).solve(b)
    im[Y0:Y1, X0:X1] = r
    return im


def eye(im):
    """дясното око е еднакво тъмно във всяка кола, без светлото петно от прозореца"""
    y, x = np.mgrid[300:390, 885:980].astype(np.float64)
    g = im[300:390, 885:980]
    d = np.hypot((x - 933) / 23.5, (y - 344) / 28.5)
    a = np.clip((1.02 - d) / .12, 0, 1)[..., None]
    im[300:390, 885:980] = g * (1 - a) + (DARK + np.clip(g - DARK, -10, 200) * .12) * a
    return im


def no_belt(c, a):
    """C63: червеният колан върху тялото се покрива със същото бяло тяло от кадъра с A-Class"""
    sl = (slice(540, 925), slice(760, 1000))
    p, q = c[sl], a[sl]
    red = nd.binary_dilation((p[..., 0] - p[..., 1] > 22) & (q.min(-1) > 95), iterations=9)
    ok = (~nd.binary_dilation(red, iterations=3)) & (p.min(-1) > 95) & (q.min(-1) > 95) & (np.ptp(p, -1) < 45)
    f = lambda z: nd.gaussian_filter(z, 34)
    ratio = np.stack([f(np.where(ok, p[..., k] / np.maximum(q[..., k], 1), 0)) / np.maximum(f(ok.astype(float)), 1e-4) for k in range(3)], -1)
    m = nd.gaussian_filter(red.astype(float), 3.0)[..., None]
    c[sl] = p * (1 - m) + np.clip(q * ratio, 0, 255) * m
    return c


CARS = {n: clean(raw(f"frames/opening/{n}.jpg", f"scale=1936:1080:flags=lanczos,crop={W}:{H}", "rgb24", (H, W, 3)).copy()) for n in {c[1] for c in CUTS}}
CARS = {n: eye(im) for n, im in CARS.items()}
no_belt(CARS["c63"], CARS["a-class"])
# Главата е отделен слой: само тя се движи, а салонът зад нея стои неподвижен.
# Ръбът ѝ е измерен в седемте кадъра (един и същ навсякъде, грешка 0,35 пиксела): радиус според ъгъла.
EDGE = [239.37, -2.17, 8.01, 9.39, 0.39, -0.03, 1.3, -1.43, 0.24]
hx0, hx1, hy0, hy1 = int(HEAD[0] - 300), int(HEAD[0] + 300), int(HEAD[1] - 300), int(HEAD[1] + 300)
gy, gx = np.mgrid[hy0:hy1, hx0:hx1].astype(np.float64)
BOX = (slice(hy0, hy1), slice(hx0, hx1))
ang, rad = np.arctan2(gy - HEAD[1], gx - HEAD[0]), np.hypot(gx - HEAD[0], gy - HEAD[1])
edge = EDGE[0] + sum(EDGE[2 * k - 1] * np.cos(k * ang) + EDGE[2 * k] * np.sin(k * ang) for k in range(1, 5))
ALPHA = np.clip((edge - .6 - rad) / 1.6 + .5, 0, 1)


def at(im, r):
    """цветът по същия лъч на друго разстояние от центъра на главата"""
    c = [HEAD[1] + r * np.sin(ang), HEAD[0] + r * np.cos(ang)]
    return np.stack([nd.map_coordinates(im[..., k], c, order=1, mode="nearest") for k in range(3)], -1)


def layers(im):
    # салонът: тясна ивица под ръба на главата се допълва с цвета точно до нея
    out = edge + 3.5
    back = np.where((rad < out)[..., None], at(im, np.minimum(2 * out - rad, out + 2)), im[BOX])
    # главата: ръбът ѝ се взема малко по-навътре, за да няма следа от салона
    ins = edge - 4
    head = np.where((rad > ins)[..., None], at(im, ins), im[BOX])
    return back, head


LAYERS = {n: layers(im) for n, im in CARS.items()}


def frame(f):
    n = [n for c, n in CUTS if round(c * FPS) <= f][-1]
    im = CARS[n].copy()
    back, head = LAYERS[n]
    head = head.copy()
    a, col = lips(f)
    m = (slice(Y0 - hy0, Y1 - hy0), slice(X0 - hx0, X1 - hx0))
    head[m] = head[m] * (1 - a) + col * a
    dx, dy, th = SM[f, 0] * K, SM[f, 1] * K, SM[f, 2]
    q = np.einsum("ij,jhw->ihw", rot(-th), np.stack([gx - HEAD[0] - dx, gy - HEAD[1] - dy]))
    c = [q[1] + HEAD[1] - hy0, q[0] + HEAD[0] - hx0]
    al = nd.map_coordinates(ALPHA, c, order=1)[..., None]
    hd = np.stack([nd.map_coordinates(head[..., k], c, order=1, mode="nearest") for k in range(3)], -1)
    im[BOX] = back * (1 - al) + hd * al
    return np.clip(im + .5, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    if len(sys.argv) > 2:
        for t in sys.argv[2].split(","):
            f = int(float(t) * FPS)
            subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-i", "-", "-q:v", "2", f"{sys.argv[3]}/t{float(t):05.2f}.jpg"], input=frame(f).tobytes(), check=True)
        print("главата мърда най-много:", np.abs(SM[:, :2] * K).max(0).round(1), "пиксела,", np.degrees(np.abs(SM[:, 2]).max()).round(2), "градуса")
        sys.exit()
    enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", SRC, "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709",
                            "-color_trc", "bt709", "-c:a", "copy", "-t", "10", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(6) as ex:
        for i in range(0, N, 24):
            for im in ex.map(frame, range(i, min(N, i + 24))):
                enc.stdin.write(im.tobytes())
    enc.stdin.close()
    sys.exit(enc.wait())
