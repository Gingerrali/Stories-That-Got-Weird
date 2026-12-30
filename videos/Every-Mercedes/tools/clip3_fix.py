"""Клип 3 без кредити: накрая героят леко се подсмихва, на полото няма надпис, а огледалото е истинско, за кола.

Смехът е от къси звуци на кадри 190, 195, 200, 205, 210, 215 и 220. Устата е неговата собствена черта: ъгълчетата ѝ
се вдигат леко и на всеки звук тя мърда съвсем малко, без да се отваря широко (желание на Ralitsa, 30.12.2026).
Огледалото се вижда отзад: зелен корпус, черен ръб и отражението от предишното огледало.
"""
from fixlib import *

SRC = "clips/sources/clip3-flow.mp4"
V = load(SRC)
PULSE = (190, 195, 200, 205, 210, 215, 220)


CUT1, CUT2 = 96, 167                                            # смените на плановете


def smile(f):
    """(колко се вдигат ъгълчетата, колко пъти е по-дебела чертата)"""
    on = np.interp(f, (185, 191, 222, 234), (0, 1, 1, 0))
    ha = max(np.interp(f - p, (-2, 0, 1, 4), (0, 1, .8, 0)) for p in PULSE)
    return on * (2.1 + .9 * ha), 1 + .75 * ha * on


def text_box(f):
    """къде е надписът; в първия план го няма, докато ръката го крие"""
    if f < 12:
        return 147, 176, 206, 221
    if 38 <= f < CUT1:
        x = np.interp(f, (38, 46, 52, 60, 80, 95), (160, 158, 150, 146, 137, 130))
        return int(x), int(x) + 20, 208, 225
    if CUT1 <= f < 118:
        return 195, 254, 222, 252
    if 118 <= f < 130:
        return 180, 230, 229, 252
    if 130 <= f < CUT2:
        return 180, 246, 222, 252
    if f >= CUT2:
        return 146, 192, 196, 216


def line(f):
    """затворената уста: дълга и тънка"""
    b = [q for q in blobs(V[f], (178, 226, 112, 145)) if q[1] - q[0] > 15 and q[3] - q[2] < 7]
    return max(b, key=lambda q: q[4])


def bend(im, f):
    """същата уста, леко извита нагоре"""
    up, tall = smile(f)
    x0, x1, y0, y1, _ = line(f)
    patch, c = cut(im, (x0, x1, y0, y1))
    half = (x1 - x0) / 2
    u = (XX - c[0]) / 1.04
    k = np.where(u < 0, .75, 1.15) * up                         # едното ъгълче е малко по-високо
    rise = k * np.minimum((u / half) ** 2, 1.3) - .3 * up
    v = (YY - c[1] + rise) / tall
    im = wipe(im, (x0, x1, y0, y1))
    co = [c[1] + v, c[0] + u]
    return im * np.stack([nd.map_coordinates(patch[..., i], co, order=1, mode="constant", cval=1) for i in range(3)], -1)


# огледалото: рисува се веднъж за всеки план (координатите са от първия му кадър) и се следи
BOX, MC = (425, 465, 150, 205), (445., 177.5)
MIR = {}


def quad(p, r, n=8):
    """заоблен четириъгълник, мек ръб; рисува се 8 пъти по-голям"""
    ys, xs = (np.mgrid[0:60 * n, 0:60 * n] + .5) / n
    xs, ys = xs + 415, ys + 140
    c = np.mean(p, 0)
    d = np.full(xs.shape, -1e9)
    q = [np.array(a) + r * np.sign(c - np.array(a)) for a in p]
    for a, b in zip(q, q[1:] + q[:1]):
        t = np.array(b) - a
        m = np.array([t[1], -t[0]]) / np.hypot(*t)
        d = np.maximum(d, (xs - a[0]) * m[0] + (ys - a[1]) * m[1])
    out = np.zeros((H, W))
    out[140:200, 415:475] = (nd.gaussian_filter((d < 0).astype(float), r * n * .55) > .5).reshape(60, n, 60, n).mean((1, 3)) if r else (d < 0).reshape(60, n, 60, n).mean((1, 3))
    return out


def grow(p, d):
    """същият четириъгълник, по-голям с d пиксела"""
    c = np.mean(p, 0)
    return [tuple(np.array(a) + d * np.sign(np.array(a) - c)) for a in p]


def build(a, b):
    D = [detail(nd.gaussian_filter(V[f].mean(-1), .7)) for f in range(a, b)]
    Q, q = {a: np.array([1., 0, 0])}, np.array([1., 0, 0])
    for f in range(a + 1, b):
        q = Q[f] = register(D[0], D[f - a], BOX, q)
    # чист кадър без снежинки
    some = range(a, min(a + 24, b), 2)
    ref = np.median([warp(V[f], (1 / Q[f][0], -Q[f][1] / Q[f][0], -Q[f][2] / Q[f][0]), MC) for f in some], 0)
    dy = 0 if a == 0 else DY
    dx = 0 if a == 0 else DX
    M = lambda p: [(x + dx, y + dy) for x, y in p]
    cx, cy = 444.6 + dx, 169.8 + dy
    old = np.hypot((XX - cx) / 14.2, (YY - cy) / 17.2) < 1
    # фонът зад старото огледало: нагоре е улицата (продължава се отдясно), надолу е ръбът на калника (по диагонала)
    bg = ref.copy()
    for y, x in zip(*np.where(old)):
        sx, sy = (1., 0.) if y < cy + 6 else (.79, .61)
        t = 1
        while old[int(round(y + sy * t)), int(round(x + sx * t))]:
            t += 1
        bg[y, x] = ref[int(round(y + sy * (t + 1))), int(round(x + sx * (t + 1)))]
    bg = mix(bg, nd.gaussian_filter(bg, (.7, .7, 0)), soft(old, .6))
    body = M([(428.6, 158.2), (458.6, 159.2), (458.2, 179.7), (429, 181.7)])
    out, rim, glass = quad(body, 2.6), quad(grow(body, -2.1), 1.8), quad(grow(body, -3.0), 1.4)
    paint = np.median(ref[191 + int(dy):196 + int(dy), 446 + int(dx):455 + int(dx)].reshape(-1, 3), 0)
    im = bg
    shade = np.interp(YY, (body[0][1], body[0][1] + 2.2, body[2][1] - 2, body[2][1] + 1), (1.75, 1.05, .9, .7))
    im = mix(im, paint[None, None] * shade[..., None], out)
    im = mix(im, np.broadcast_to(np.array([34., 37, 38]), im.shape), rim)
    # отражението е от старото огледало, разтеглено до новото стъкло
    u = (XX - (body[0][0] + body[1][0]) / 2) / 12.2
    v = (YY - (body[0][1] + body[2][1]) / 2) / 8.2
    co = [cy + .3 + v * 7.6, cx + 1.2 + u * 7.2]
    refl = np.stack([nd.map_coordinates(ref[..., i], co, order=1, mode="nearest") for i in range(3)], -1)
    im = mix(im, refl, glass)
    # две ленти тиксо от вратата върху корпуса
    tape = np.median(ref[171 + int(dy):176 + int(dy), 421 + int(dx):425 + int(dx)].reshape(-1, 3), 0)
    tapes = np.maximum(quad(M([(422, 164), (434, 160.8), (435, 165), (423, 168.5)]), 0), quad(M([(426, 180.5), (435, 174.3), (437.6, 178), (428.6, 184.5)]), 0))
    im = mix(im, np.broadcast_to(tape * 1.08, im.shape) * (1 + .03 * np.sin((XX * 1.3 + YY) / 1.7))[..., None], tapes * .93)
    a_ = np.maximum.reduce([soft(nd.binary_dilation(old, iterations=1), .8), out, tapes])
    im = mix(im, nd.gaussian_filter(im, (.45, .45, 0)), a_)
    return Q, im, a_


DX, DY = 6.3, -1.8                                               # в третия план е малко по-надясно и по-високо


def new_mirror(im, f):
    a = 0 if f < CUT1 else CUT2
    Q, pic, m = MIR[a]
    return mix(im, warp(pic, Q[f], MC), warp(m, Q[f], MC))


MIR[0], MIR[CUT2] = build(0, CUT1), build(CUT2, len(V))


def frame(f):
    im = V[f].copy()
    if text_box(f):
        im = clean_shirt(im, text_box(f), hand_near=f >= 118)
    if f < CUT1 or f >= CUT2:
        im = new_mirror(im, f)
    if smile(f)[0] > .05:
        im = bend(im, f)
    return im


if __name__ == "__main__":
    run(SRC, len(V), frame)
