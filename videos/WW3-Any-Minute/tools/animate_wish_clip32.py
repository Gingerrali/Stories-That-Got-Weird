# -*- coding: utf-8 -*-
"""Желанието във ваната (клип 32) без Flow: раздвижва frames/day7-frames/clip32-frame.jpg тук, 0 кредита.
   python animate_wish_clip32.py <изход.mp4> [voice=<само героят.wav>] [mouth=<устата.npy>] [sound=<целият звук.wav>] [frames=0,48,90] [big=1]
   0-7.2 една свещ свети отдолу и трепти; 7.3 духва я, тъмно и дим; три почуквания; той обръща глава към вратата вдясно.
   Главата е почти точно кълбо: очите и устата се въртят по него, а светлината върху главата стои на мястото си. Координатите са в пиксели на кадъра 1186x666."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import imageio_ffmpeg, numpy as np
from scipy.ndimage import binary_dilation, gaussian_filter, map_coordinates
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import splu
FF = imageio_ffmpeg.get_ffmpeg_exe(); SRC = Path(__file__).resolve().parent.parent / 'frames/day7-frames/clip32-frame.jpg'
W, H, FPS, N = 1186, 666, 24, 240
ARG = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a); OUT = sys.argv[1]
OUT_T, KNOCKS, TURN = 7.30, (8.45, 8.75, 9.05), (9.10, 9.80)  # същите времена като в sound_wish_clip32.py
def ss(a, b, t): t = np.clip((t - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def bump(t, c, s): return np.exp(-((t - c) / s) ** 2)
IM = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', str(SRC), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout, np.uint8).reshape(H, W, 3).astype(np.float32)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
g3 = lambda a, s: np.stack([gaussian_filter(a[..., q], s) for q in range(3)], -1)
def fill(im, hole, sizes=((3, 1.), (8, .02), (20, .0004), (50, 1e-6)), region=None):
    ok = (~hole).astype(np.float32) * (1 if region is None else region); num, den = 0, 1e-12
    for s, w in sizes: num = num + w * g3(im * ok[..., None], s); den = den + w * gaussian_filter(ok, s)[..., None]
    a = np.maximum(gaussian_filter(hole.astype(np.float32), 1.0), hole)[..., None]; return im * (1 - a) + num / den * a

def plate(im, hole):
    """запълва дупката с най-гладката кожа, която продължава и цвета, и наклона на светлината по ръба (бихармонично)"""
    ys, xs = np.where(hole); y0, y1, x0, x1 = ys.min() - 4, ys.max() + 5, xs.min() - 4, xs.max() + 5; hs = hole[y0:y1, x0:x1]; h, w = hs.shape; n = h * w; out = im.copy()
    soft = g3(im[y0 - 20:y1 + 20, x0 - 20:x1 + 20], 1.5)[20:-20, 20:-20]; idx = np.arange(n).reshape(h, w); row, col, val = [], [], []
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        a = idx[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)].ravel(); b = idx[max(0, dy):h - max(0, -dy), max(0, dx):w - max(0, -dx)].ravel()
        row += [a, a]; col += [b, a]; val += [np.ones(len(a)), -np.ones(len(a))]
    L = csr_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), (n, n)); B = (L @ L).tocsr(); u = np.flatnonzero(hs.ravel()); k = np.flatnonzero(~hs.ravel()); lu = splu(B[u][:, u].tocsc())
    v = soft.reshape(n, 3).astype(np.float64)
    for q in range(3): v[u, q] = lu.solve(-B[u][:, k] @ v[k, q])
    a = gaussian_filter(hole.astype(np.float32), 1.2)[y0:y1, x0:x1, None]; a = np.maximum(a, hs[..., None]); out[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - a) + v.reshape(h, w, 3) * a; return out

# --- кълбото на главата
CX, CY, RX, RY = 708.5, 228., 169.5, 159.5
r2 = ((X - CX) / RX) ** 2 + ((Y - CY) / RY) ** 2
HEAD = np.clip((1 - np.sqrt(r2)) * RY / 1.6 + .5, 0, 1); inside = r2 < .985
nx, ny = (X - CX) / RX, (Y - CY) / RY; nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1))
# --- какво се маха от чистата картина: очите, устата, пламъкът, отблясъкът му в телевизора
LUM = IM.mean(2)
eyes = np.zeros((H, W), bool)
for x0, y0, x1, y1 in ((566, 204, 610, 258), (736, 203, 790, 259)):
    b = np.zeros((H, W), bool); b[y0:y1, x0:x1] = True; eyes |= b & (np.hypot((X - (x0 + x1) / 2) / ((x1 - x0) / 2), (Y - (y0 + y1) / 2) / ((y1 - y0) / 2)) < 1)
mouth = (X > 636) & (X < 704) & (Y > 267) & (Y < 291)
flame = (np.hypot((X - 654) / 13, (Y - 356) / 27) < 1) | ((abs(X - 654) < 9) & (Y > 330) & (Y < 379))
candle = (abs(X - 654.5) < 9.5) & (Y > 372) & (Y < 440)
tv = np.hypot(X - 322, Y - 256) < 11
headreg = (r2 < .97).astype(np.float32)
C = IM
for x0, y0, x1, y1 in ((560, 194, 616, 262), (729, 194, 797, 263), (632, 262, 708, 294)):
    C = plate(C, np.hypot((X - (x0 + x1) / 2) / ((x1 - x0) / 2), (Y - (y0 + y1) / 2) / ((y1 - y0) / 2)) < 1 if y1 - y0 > 40 else (X > x0) & (X < x1) & (Y > y0) & (Y < y1))
CLEAN = C
C = np.where(((flame & inside))[..., None], fill(C, flame, region=headreg), C)
below = flame & ~inside; C = np.where(below[..., None], fill(C, flame, region=(1 - (r2 < 1.03))), C)
C = np.where(binary_dilation(tv, iterations=3)[..., None], fill(C, tv), C)
CANDLE_A = np.clip(6.9 - abs(X - 654.3), 0, 1) * np.clip(Y - 376.3, 0, 1) * np.clip(438 - Y, 0, 1)  # свещта стои пред всичко
# --- чертите: тъмното от очите и устата, с мек ръб
def dark_alpha(m, c):
    base = CLEAN.mean(2); return np.clip((np.clip((base - LUM) / np.maximum(base - c, 20), 0, 1) - .34) / .42, 0, 1) * gaussian_filter(m.astype(np.float32), .6)
EYE_A = dark_alpha(eyes, 26); MOUTH_A = dark_alpha(mouth, 40)
EYE_C = np.where((EYE_A > .5)[..., None], IM, np.array([22, 18, 16], np.float32)); EYE_C = np.minimum(EYE_C, 92); EYE_D = np.repeat(EYE_C.mean(2, keepdims=True), 3, 2) * .16 + np.array([5, 6, 7], np.float32)
EY = [(587.9, 231.4, 15.4, 20.6), (762.2, 231.4, 20.4, 20.8)]; MO = (669.6, 278.3, 27.5)

# --- тъмната картина: същата стая без свещта
cool = np.array([.80, .96, 1.10], np.float32)
def dark_plate():
    L = C.mean(2, keepdims=True); warm = np.exp(-(((X - 654) / 270) ** 2 + ((Y - 395) / 230) ** 2))[..., None]
    room = (L * .62 + C * .38) * cool * (.62 - .30 * warm)
    n = lambda a, b, c: np.clip((nx * a + ny * b + nz * c) / np.sqrt(a * a + b * b + c * c), 0, 1)
    ball = 26 + 70 * n(-.55, -1.0, .50) ** 1.3 + 14 * n(.9, -.35, .15) ** 2.5; ball = ball[..., None] * np.array([.84, .97, 1.08], np.float32)
    return room * (1 - HEAD[..., None]) + ball * HEAD[..., None]
D = dark_plate()
RED = np.exp(-(((X - 706) / 15) ** 2 + ((Y - 607) / 12) ** 2)) + .28 * np.exp(-(((X - 700) / 60) ** 2 + ((Y - 600) / 34) ** 2)) * (LUM > 18)
CAN_REG = (Y > 540) & (X > 560) & (X < 840)

# --- глас и уста
def loud():
    if 'voice' not in ARG: return np.zeros(N)
    w = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', ARG['voice'], '-vn', '-ac', '1', '-ar', '24000', '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32); w = np.pad(w, (0, 240000 + 2000 - min(len(w), 240000)))
    e = np.array([np.sqrt((w[max(0, i * 1000 - 300):i * 1000 + 1300] ** 2).mean()) for i in range(N)]); e = np.clip(e / np.percentile(e[e > e.max() * .06], 85), 0, 1.15) ** .75
    e = np.convolve(np.pad(e, 1), [.22, .56, .22], 'valid') * .9; e[e < .05] = 0; return np.minimum(e, 1)
if 'mouth' in ARG: OPEN, WIDE = np.load(ARG['mouth'])  # истинските форми на устата от клипа с гласа: отваряне 0-1 и ширина спрямо затворената
else: OPEN = loud(); WIDE = 1 - .30 * OPEN

# --- движение
LID = lambda t: min(1.0, 1.12 * max(bump(t, .42, .07), bump(t, 2.72, .07), .95 * ss(3.02, 3.2, t) * (1 - ss(3.46, 3.64, t)), bump(t, 5.52, .07), bump(t, 7.62, .08), bump(t, 8.50, .06), bump(t, 9.36, .07)))
YAW = lambda t: np.deg2rad(1.6 * ss(.2, 1.2, t) - 1.0 * ss(3.7, 4.3, t) + 1.2 * ss(4.9, 5.4, t) + 31 * ss(*TURN, t) + .5 * np.sin(t * 1.1))
PITCH = lambda t: np.deg2rad(6.5 * (1 - ss(3.6, 4.0, t)) * ss(0, .5, t) + 2.0 * ss(3.7, 4.1, t) - 3.0 * bump(t, 4.95, .35) + 2.2 * bump(t, 6.1, .22) + 2.0 * bump(t, 1.95, .28) + 7.0 * ss(6.86, 7.25, t) * (1 - ss(7.9, 8.5, t)) - 5.5 * ss(8.5, 9.15, t))
BOBY = lambda t: 2.6 * ss(6.9, 7.25, t) * (1 - ss(7.8, 8.6, t)) + 1.1 * bump(t, 1.95, .3) + 1.3 * bump(t, 6.1, .25) - 1.8 * ss(8.5, 9.1, t) + .5 * np.sin(2 * np.pi * t / 3.4)
BOBX = lambda t: 3.6 * ss(*TURN, t)
def flick(t): return .050 * np.sin(t * 9.7) + .034 * np.sin(t * 16.3 + 1) + .024 * np.sin(t * 27.1 + 2) + .020 * np.sin(t * 3.1)
def power(t):  # колко свети свещта
    if t < 7.12: return 1 + flick(t)
    k = 1 - ss(OUT_T - .10, OUT_T + .05, t); return max(0., k * (1 + flick(t) - .38 * bump(t, 7.20, .05)))
def eye_adapt(t): return 1.0 if t < OUT_T - .1 else .60 + .40 * ss(OUT_T + .05, OUT_T + 1.2, t)

def features(t, i):
    """алфа и цвят на очите и устата в изходната им поза"""
    A = EYE_A.copy(); c = LID(t)
    if c > .02:
        for ex, ey, hw, hh in EY:
            sl = (slice(int(ey - hh - 8), int(ey + hh + 9)), slice(int(ex - hw - 8), int(ex + hw + 9))); x, y = X[sl], Y[sl]
            lid = ey - hh - 2 + c * (2 * hh + 3.5); u = np.clip((x - ex) / (hw + 1.5), -1, 1); keep = np.clip((y - lid) / 1.4 + .5, 0, 1)
            line = np.clip((c - .62) / .3, 0, 1) * np.exp(-((y - (ey + hh * .55 + 4.2 * (1 - u * u))) / 1.7) ** 2) * np.clip((1 - abs(u)) * 5, 0, 1); A[sl] = np.maximum(A[sl] * keep, line)
    o = float(OPEN[i]); w = float(WIDE[i]); mx, my, mw = MO; puff = ss(6.98, 7.10, t) * (1 - ss(OUT_T + .04, OUT_T + .2, t))
    if puff > .02: o, w = .55 * puff, 1 - .62 * puff
    M = MOUTH_A
    if o > .03 or abs(w - 1) > .03:
        sl = (slice(255, 320), slice(620, 720)); x, y = X[sl], Y[sl]; half = mw * w; hgt = 4.6 + o * 13.0; cy = my + .30 * (hgt - 4.6)
        p = 2.0 + 2.5 * np.clip(1 - o * 3, 0, 1); d = (np.clip(abs(x - mx) / half, 0, 3) ** p + np.clip(abs(y - cy) / hgt, 0, 3) ** p) ** (1 / p)
        dy, dx = np.gradient(d); M = np.zeros_like(MOUTH_A); M[sl] = np.clip((1 - d) / np.maximum(np.hypot(dx, dy), 1e-3) / 1.3 + .5, 0, 1)
    return A, M
def frame(i):
    t = i / FPS; p = power(t); ad = eye_adapt(t)
    side = 1 + .05 * np.sin(t * 5.3 + .7) * (X - 654) / 260 * (p > .02)
    im = D * (1 - (1 - ad) * (1 - min(p, 1))) + (C - D) * p * side[..., None]
    # червената лампичка на гривната под консервите: свети слабо и бавно, в тъмното личи повече
    red = .55 + .45 * np.cos(2 * np.pi * (t - .4) / 2.0); amt = (.16 + .55 * (1 - min(p, 1))) * red; im = im + RED[..., None] * CAN_REG[..., None] * np.array([150, 30, 24], np.float32) * amt
    # очи и уста върху кълбото
    A, M = features(t, i); yaw, pit = YAW(t), PITCH(t)
    # точка от кълбото -> къде е била в изходната поза
    cyw, syw, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pit), np.sin(pit)
    x1, z1 = nx * cyw - nz * syw, nx * syw + nz * cyw; y1, z2 = ny * cp - z1 * sp, ny * sp + z1 * cp
    co = [y1 * RY + CY, x1 * RX + CX]; vis = ((r2 < .995) & (z2 > .02)).astype(np.float32)
    aw = map_coordinates(A, co, order=1) * vis; mw = map_coordinates(M, co, order=1) * vis
    k = min(p, 1.); ec = np.stack([map_coordinates(EYE_C[..., q] * k + EYE_D[..., q] * (1 - k), co, order=1) for q in range(3)], -1)
    im = im * (1 - aw[..., None]) + ec * aw[..., None]; inner = np.array([44, 26, 18], np.float32) * k + np.array([7, 8, 9], np.float32) * (1 - k); im = im * (1 - mw[..., None]) + inner * mw[..., None]
    # цялата глава мърда леко; свещта и ръцете са пред нея
    m = 1 - ss(.96, 1.14, np.sqrt(r2)); m = m * (1 - ss(376, 398, Y)); by, bx = BOBY(t), BOBX(t)
    im = np.stack([map_coordinates(im[..., q], [Y - by * m, X - bx * m], order=1, mode='nearest') for q in range(3)], -1)
    cl = (D * 1.15 + (IM - D) * p); im = im * (1 - CANDLE_A[..., None]) + np.maximum(cl, 0) * CANDLE_A[..., None]
    # фитилът и пламъкът
    wick = np.clip(1.5 - abs(X - 654 - .6 * np.sin((Y - 370) / 3)), 0, 1) * np.clip(Y - 367, 0, 1) * np.clip(378 - Y, 0, 1); im = im * (1 - .8 * wick[..., None]) + 18 * .8 * wick[..., None]
    if p > .01:
        blow = ss(7.06, 7.26, t); f = np.clip(p, 0, 1.2); hgt = 41 * (1 + .9 * flick(t)) * (1 - .45 * blow) * min(1, .35 + f); lean = 1.7 * np.sin(t * 4.3) + 1.2 * np.sin(t * 7.9 + 1) - 19 * blow
        v = (371.5 - Y) / hgt; u = X - 654 - lean * np.clip(v, 0, 1.2) ** 1.6; wid = 6.6 * (1 - .15 * blow) * np.clip(1 - v, 0, 1) ** .72 * np.clip((v + .10) / .30, 0, 1) ** .60
        body = np.clip((wid - abs(u)) / 1.7 + .35, 0, 1) * (v > -.1) * (v < 1); core = np.clip(1.75 - 1.35 * abs(u) / np.maximum(wid, .5), 0, 1) * np.clip(1.9 - 1.3 * v, 0, 1)
        col = np.array([255, 186, 84], np.float32) * (1 - core[..., None]) + np.array([255, 251, 238], np.float32) * core[..., None]
        blue = np.clip(1 - (v + .02) / .16, 0, 1)[..., None]; col = col * (1 - .55 * blue) + np.array([112, 104, 168], np.float32) * .55 * blue
        halo = np.exp(-(((X - 654 - lean * .5) / 15) ** 2 + ((Y - 356) / 24) ** 2)); im = im + halo[..., None] * np.array([64, 42, 16], np.float32) * f
        a = (body * min(1, f * 1.4))[..., None]; im = im * (1 - a) + col * a
        gl = np.exp(-(((X - 322 + .3 * lean) / 3.4) ** 2 + ((Y - 256) / 4.2) ** 2)); im = im + gl[..., None] * np.array([190, 112, 48], np.float32) * f * .8
    if t > OUT_T - .05:  # жарчица и дим
        q = t - OUT_T; em = np.exp(-max(q, 0) / .55); im = im + (np.exp(-(((X - 654) / 1.7) ** 2 + ((Y - 368) / 2.0) ** 2)) * em)[..., None] * np.array([255, 96, 30], np.float32)
        rise = 62 * max(q, 0) ** .85 * 1.7; v = (367 - Y); s = np.zeros((H, W), np.float32)
        path = 654 + (2 + .055 * np.clip(v, 0, 400)) * np.sin(v / 21 - q * 3.1) + 7 * np.sin(v / 57 - q * 1.5) * np.clip(v / 90, 0, 1) - 10 * np.exp(-max(q, 0) * 2.2) * np.clip(v / 30, 0, 1)
        wd = 1.5 + .045 * np.clip(v, 0, 400); s = np.exp(-((X - path) / wd) ** 2) * (v > 0) * np.clip((rise - v) / 26, 0, 1) * np.exp(-np.clip(v, 0, 999) / 125) * np.clip(q / .12, 0, 1) * np.exp(-max(q - .9, 0) / .75)
        im = im + (s * .55)[..., None] * (np.array([134, 150, 168], np.float32) - im) * (.55 + .45 * ad)
    # дишане и много бавно приближаване
    z = 1 + .055 * ss(-3, 10.5, t); cx, cy = 660 + 6 * ss(0, 10, t), 306; ow, oh = (1280, 720)
    gy, gx = np.mgrid[0:oh, 0:ow].astype(np.float32); s0 = W / ow
    cx = np.clip(cx, W / 2 / z, W - W / 2 / z); cy = np.clip(cy, H / 2 / z, H - H / 2 / z); px, py = cx + (gx + .5 - ow / 2) * s0 / z - .5, cy + (gy + .5 - oh / 2) * s0 / z - .5
    br = .9 * np.sin(2 * np.pi * (t + .4) / 3.4) * (1 - .7 * ss(OUT_T, OUT_T + .3, t) * (1 - ss(8.4, 8.6, t))); body = np.exp(-((px - 690) / 128) ** 4) * ss(330, 420, py) * (1 - ss(500, 548, py)); py = py + br * body
    r = np.stack([map_coordinates(im[..., q], [py, px], order=1, mode='nearest') for q in range(3)], -1)
    return r.clip(0, 255).astype(np.uint8).tobytes()
if __name__ == '__main__':
    todo = [int(q) for q in ARG['frames'].split(',')] if 'frames' in ARG else range(N); big = 'big' in ARG
    snd = ['-i', ARG['sound'], '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-ac', '2'] if 'sound' in ARG else []
    size = '1280:720' if big else '640:360'
    fmt = f'scale={size}:flags=lanczos:out_color_matrix=bt601:out_range=tv,noise=alls=2:allf=t,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=iec61966-2-1:colorspace=smpte170m'
    p = subprocess.Popen([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1280x720', '-r', str(FPS), '-i', '-', *snd, '-vf', fmt, '-c:v', 'libx264', '-profile:v', 'high', '-level', '3.1' if big else '3.0', '-preset', 'medium', '-crf', '15',
                          '-enc_time_base', '1:90000', '-x264-params', 'ref=3:bframes=2:b-pyramid=normal:weightp=2:keyint=250', '-color_range', 'tv', '-colorspace', 'smpte170m', '-color_primaries', 'bt709', '-color_trc', 'iec61966-2-1', '-video_track_timescale', '90000', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(int(ARG.get('threads', 6))) as ex:
        for f in ex.map(frame, todo): p.stdin.write(f)
    p.stdin.close(); sys.exit(p.wait())
