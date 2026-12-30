"""Клип 4 без кредити: значката отива на празно място, залепеното огледало е истинско за W124 и на полото няма надпис.

1. Долната лява значка (кадри 0–11) се маха, докато ръката донесе новата; пред нея остават ръката и новата значка.
2. Кръглото тоалетно огледало (кадри 0–70) се покрива с огледалото на същата кола от последните секунди.
   То минава зад главата и рамото на героя, а двете лепенки остават отгоре.
3. Надписът на полото в общия план се маха.
"""
from fixlib import *

SRC = "clips/sources/clip4-flow.mp4"
V = load(SRC)
CUT = 71
G = nd.gaussian_filter(V[:CUT].mean(-1), (0, 1.5, 1.5))

# ---------- 1. значката ----------
PIN, PR = (390.7, 179.6), 14.4                                     # старата долна лява значка в кадър 0
PB, PC = (372, 466, 128, 166), (419, 147)                          # горният ред значки: по него се следи тениската
PQ = {f: register(G[0], G[f], PB, k=14) for f in range(12)}
# горният ръб на ръката и новата значка, кадър по кадър; под линията нищо не се пипа
FRONT = {
    4: [(330, 203), (338, 197), (345, 195), (355, 194.5), (365, 197), (372, 205), (420, 216)],
    5: [(345, 200), (349, 196), (355, 188.5), (362, 186), (371, 185.8), (380, 192), (383, 199), (388, 205), (420, 226)],
    6: [(355, 192), (357.1, 188.8), (362, 181), (368.4, 178.2), (376.1, 177.9), (382.5, 179.6), (386, 183.2), (390.2, 191.2), (395.1, 195), (400, 198.7), (420, 214)],
    7: [(359, 190), (361.1, 184.9), (364.6, 178.2), (369.5, 174.7), (375.8, 173.7), (382.9, 174.4), (389.2, 177.5), (394.9, 183.9), (397.7, 187.6), (403.3, 190.2), (420, 206)],
    8: [(363, 188), (364.9, 182.5), (368.4, 175.8), (374, 171.5), (381, 170.5), (388.1, 172.3), (394.4, 176.8), (398.7, 182.1), (400, 185.4), (406.4, 189.2), (420, 201)],
    9: [(366, 186), (367.4, 180.7), (371.6, 174.4), (378, 169.8), (385, 168.9), (392, 171.5), (397.7, 175.8), (401.2, 181.4), (406.1, 184.6), (409, 187), (420, 196)],
    10: [(368, 185), (370.1, 179.4), (374, 172.7), (379.6, 168.8), (386, 167), (391.6, 168.5), (397.3, 171.3), (401.5, 176.4), (403.6, 180.6), (408.5, 182.9), (420, 192)],
    11: [(370, 184), (372, 177.6), (375.8, 171.3), (382.2, 167), (390.6, 165.6), (397.7, 167.7), (403.3, 173.4), (406.1, 178.8), (409, 180.4), (420, 189)],
}


def no_pin(im, f):
    q = PQ[f]
    cx, cy = PC[0] + q[0] * (PIN[0] - PC[0]) + q[1], PC[1] + q[0] * (PIN[1] - PC[1]) + q[2]
    disc = np.clip((PR + 4 - np.hypot(XX - cx, YY - cy)) / 2, 0, 1)
    shade = soft(poly([(cx - 40, cy - 8), (cx - 26, cy - 12), (cx - 8, cy - 15), (cx, cy + 16), (cx - 12, cy + 21), (cx - 30, cy + 20), (cx - 40, cy + 10)]), 2.5) if f < 6 else np.zeros((H, W))
    hole = np.maximum(disc, shade)
    front = np.zeros((H, W), bool)
    if f in FRONT:
        front = poly(FRONT[f] + [(420, 400), (FRONT[f][0][0], 400)])
    g = im.mean(-1)
    cloth = (nd.gaussian_filter(im[..., 2] - im[..., 0], .8) > 3) & (g > 78 if f < 6 else g > 62) & (g < 135)
    ok = cloth & ~nd.binary_dilation(front, iterations=2) & (hole < .02)
    for dx, dy in ((-.5, -33), (29, -32), (59, -30), (32, 1), (59, .5)):      # другите пет значки и ръбовете им
        ok &= np.hypot(XX - cx - dx, YY - cy - dy) > PR + 3
        hole = hole * np.clip(np.hypot(XX - cx - dx, YY - cy - dy) - PR - .5, 0, 1)
    new = spread(im, ok, 6)
    lo = np.stack([nd.gaussian_filter(V[0][..., k], 2.2) for k in range(3)], -1)
    new = new + np.roll((V[0] - lo).mean(-1), (-36, 0), (0, 1))[..., None] * .9          # тъканта на плата от по-долу
    return mix(im, new, hole * (1 - soft(front, .6)))


# ---------- 2. огледалото ----------
R, BOX, C = 36, (500, 625, 84, 250), (562.5, 167)
Q = {R: np.array([1., 0, 0])}
for r in (range(R + 1, CUT), range(R - 1, -1, -1)):
    q = Q[R]
    for f in r:
        q = Q[f] = register(G[R], G[f], BOX, q, k=14)
s = nd.gaussian_filter1d(np.array([Q[f] for f in range(CUT)]), .8, axis=0)
Q = {f: s[f] for f in range(CUT)}
# истинското огледало от общия план (средното от няколко кадъра), уголемено до мястото на кръглото
REAL = np.median(V[[205, 210, 215, 220, 225, 230, 235]], 0)
REAL = np.clip(REAL + 1.1 * (REAL - np.stack([nd.gaussian_filter(REAL[..., k], 1.1) for k in range(3)], -1)), 0, 255)
X0, X1, Y0, Y1 = 446, 586, 87, 193                                 # къде стои корпусът в кадър 36
sx, sy = (X1 - X0) / 30.6, (Y1 - Y0) / 23.4
co = [(YY - Y0) / sy + 145.1, (XX - X0) / sx + 248.9]
MIR = np.stack([nd.map_coordinates(REAL[..., k], co, order=3, mode="nearest") for k in range(3)], -1)


def rounded(x0, x1, y0, y1, r):
    d = np.hypot(np.maximum(np.maximum(x0 + r - XX, XX - x1 + r), 0), np.maximum(np.maximum(y0 + r - YY, YY - y1 + r), 0))
    return np.clip(r - d + .5, 0, 1)


BODY = rounded(X0, X1, Y0, Y1, 9)
TAPE = V[R][100:122, 585:600].reshape(-1, 3).mean(0)
TAPE2 = V[R][205:225, 518:530].reshape(-1, 3).mean(0)
KEEP = soft(poly([(571, 106), (595, 93), (611, 114), (583, 131)]), 1)          # лепенката върху колоната си е на Flow
EXT1 = soft(poly([(573, 105), (584, 130), (556, 145), (545, 120)]), 1.1)        # и продължава върху корпуса
EXT2 = soft(poly([(524, 192), (546, 197), (563, 160), (541, 151)]), 1.1)
SHADE = nd.shift(np.maximum(EXT1, EXT2), (2, 1))
MIR = MIR * .9 + 14
MIR = mix(MIR, MIR * .72, SHADE * .8)
MIR = mix(MIR, np.broadcast_to(TAPE, MIR.shape) * (1 + .035 * np.sin((XX + 2 * YY) / 5))[..., None], EXT1 * .84)
MIR = mix(MIR, np.broadcast_to(TAPE2, MIR.shape) * (1.08 + .03 * np.sin((XX + 2 * YY) / 5))[..., None], EXT2 * .86)
BODY = BODY * (1 - KEEP)
OLD = np.clip(1.5 - np.hypot((XX - 543.5) / 40, (YY - 139.5) / 53), 0, 1) > .4


# рамото и яката са начертани в кадър 0 и се следят
SHIRT = [(400, 62), (440, 53), (461.7, 45), (469.3, 51.5), (470.3, 59), (486, 67.3), (496.7, 74.8), (506.7, 84.8), (516.7, 99.8), (526.7, 116.5), (536.7, 136.5), (545, 156.5), (549.3, 166.5), (554, 180), (554, 230), (400, 230)]
SBOX, SC = (440, 552, 48, 178), (496, 113)
SKEEP = soft(nd.binary_dilation(poly(SHIRT), iterations=3), 1)
SQ, q = {0: np.array([1., 0, 0])}, np.array([1., 0, 0])
for f in range(1, 46):
    q = SQ[f] = register(G[0], G[f], SBOX, q, k=8, keep=SKEEP)
SHIRT0 = soft(poly(SHIRT), .5)


def head(f):
    """главата: където е чиста, се взима по цвета си; където кръглото огледало я допира, ръбът идва от елипса"""
    im = nd.gaussian_filter(V[f], (.6, .6, 0))
    old = nd.binary_dilation(warp(OLD.astype(float), Q[f], C) > .3, iterations=3)
    m = (im.mean(-1) > 158) & (im[..., 0] - im[..., 2] > 11) & ~old & (XX < 575)
    if f in SQ:
        m &= warp(SHIRT0, SQ[f], SC) < .5
    l, n = nd.label(nd.binary_opening(m, np.ones((3, 3))))
    m = l == 1 + int(np.argmax([(l[:150] == i).sum() for i in range(1, n + 1)]))
    near = nd.binary_dilation(old, iterations=3)
    side = m & (~np.roll(m, -1, 1) | ~np.roll(m, -1, 0)) & ~near & (XX > 440) & (XX < 570) & (YY < H - 3) & (YY > 2)
    if f in SQ:
        side &= nd.gaussian_filter(warp(SHIRT0, SQ[f], SC), 2) < .05
    y, x = np.where(side)
    x, y = x + 1., y + .5
    d0 = nd.distance_transform_edt(~old)[y.astype(int), x.astype(int) - 1]            # най-важни са местата до огледалото
    best = None
    for k in np.arange(.7, 1.16, .03):                                                 # колко е сплесната главата
        w = np.exp(-(d0 / 60) ** 2) + .02
        for _ in range(25):
            A = np.stack([x, y / k, np.ones_like(x)], -1)
            c = np.linalg.solve((A * w[:, None]).T @ A + 1e-9 * np.eye(3), (A * w[:, None]).T @ (x * x + (y / k) ** 2))
            xc, yc = c[0] / 2, c[1] / 2
            r = np.sqrt(max(c[2] + xc * xc + yc * yc, 1))
            e = np.hypot(x - xc, y / k - yc) - r
            w = (np.exp(-(d0 / 60) ** 2) + .02) / (1 + (e / .8) ** 2) ** 1.5
        cost = np.average(np.minimum(np.abs(e), 4), weights=np.exp(-(d0 / 60) ** 2) + .02)
        if 60 < r < 400 and xc < 470 and (best is None or cost < best[0]):
            best = cost, k, xc, yc, r
    _, k, xc, yc, r = best
    curve = np.clip(r - np.hypot(XX - xc, YY / k - yc) + .5, 0, 1)
    whole = nd.binary_fill_holes(np.pad(m, ((1, 1), (1, 1))))[1:-1, 1:-1]
    z = soft(nd.binary_dilation(near, iterations=2), 1.5)
    return np.clip((nd.gaussian_filter(whole.astype(float), 1.3) - .5) * 2.4 + .6, 0, 1) * (1 - z) + curve * z, tuple(np.round(best, 2)), len(x)


def shape(w):
    """средата на елипсата и двата ѝ радиуса"""
    M = np.array([[w[0], w[1] / 2], [w[1] / 2, w[2]]])
    c = np.linalg.solve(2 * M, -np.array([w[3], w[4]]))
    k = (1 + c @ M @ c) / np.linalg.eigvalsh(M)
    return c, np.sqrt(np.maximum(k, 0))


def head_late(f):
    """от кадър 35: десният ръб на главата е остър ред по ред, елипсата минава през него"""
    im = V[f]
    g = nd.gaussian_filter(im.mean(-1), .6)
    old = warp(OLD.astype(float), Q[f], C) > .3
    pts = []
    for y in range(1, H - 1):
        d = g[y, 3:] - g[y, :-3]
        x = np.where((d < -30) & (g[y, :-3] > 185) & (np.arange(W - 3) > 400))[0]
        x = [k for k in x if not old[y, min(W - 1, k + 3)] and im[y, k, 0] - im[y, k, 2] > 4 and g[y, min(W - 1, k + 7)] < 172]
        if x:
            pts.append((max(x) + 1.5, y))
    P = np.array(pts, float)
    cx, cy = 420., 100.
    u, v = (P[:, 0] - cx) / 100, (P[:, 1] - cy) / 100
    A = np.stack([u * u, u * v, v * v, u, v], -1)
    best, keep = 0, None
    rng = np.random.default_rng(1)
    for _ in range(400):
        i = rng.choice(len(P), 6, replace=False)
        w, *_ = np.linalg.lstsq(A[i], np.ones(6), rcond=None)
        if 4 * w[0] * w[2] - w[1] ** 2 <= 1e-9:
            continue
        rad = shape(w)[1]
        if rad.min() < .9:                                               # твърде тясна: не е главата
            continue
        gr = np.hypot(2 * w[0] * u + w[1] * v + w[3], w[1] * u + 2 * w[2] * v + w[4]) + 1e-6
        e = np.abs(A @ w - 1) / gr * 100
        score = (e < 1.5).sum() - 12 * max(0, rad.max() / rad.min() - 1.3)    # главата е почти кръгла
        if score > best:
            best, keep, good = score, e < 1.5, w
    w, *_ = np.linalg.lstsq(A[keep], np.ones(keep.sum()), rcond=None)
    if 4 * w[0] * w[2] - w[1] ** 2 <= 1e-9 or shape(w)[1].min() < .9:
        w = good
    U, T = (XX - cx) / 100, (YY - cy) / 100
    val = w[0] * U * U + w[1] * U * T + w[2] * T * T + w[3] * U + w[4] * T - 1
    gr = np.hypot(2 * w[0] * U + w[1] * T + w[3], w[1] * U + 2 * w[2] * T + w[4]) + 1e-6
    return np.clip(.5 - val / gr * 100 * np.sign(w[0] + w[2]), 0, 1), int(best), len(P)


BETWEEN = {34: (33, 36), 35: (33, 36), 37: (36, 38), 41: (40, 42)}       # тук ръбът идва от съседните кадри


def outline(f):
    if f in BETWEEN:
        a, b = BETWEEN[f]
        t = (f - a) / (b - a)
        dist = [nd.distance_transform_edt(m < .5) - nd.distance_transform_edt(m >= .5) for m in (outline(a), outline(b))]
        return np.clip(.5 - (dist[0] * (1 - t) + dist[1] * t), 0, 1)
    return head(f)[0] if f < 35 else head_late(f)[0]


def hero(f):
    a = outline(f)
    a = np.where(XX < 440, 1, a) if f < 40 else a                       # наляво от яката огледалото никога не се вижда
    return np.maximum(a, warp(SHIRT0, SQ[f], SC)) if f in SQ else a


def mirror(im, f):
    a = warp(BODY, Q[f], C) * (1 - hero(f))
    return mix(im, warp(MIR, Q[f], C), a)


# общият план: къде е средата на надписа (кадър, x, y, полуширина); кръглата значка е вдясно и не се пипа
TEXT = np.array([(71, 191, 165, 16), (150, 191, 165, 16), (159, 200, 166, 16), (167, 228, 167.5, 17), (175, 278, 170, 17), (183, 322.5, 172, 17), (191, 338.5, 173, 15),
                 (199, 339, 174, 15), (203, 331, 180, 16), (207, 322, 185, 13), (211, 319, 184, 11), (215, 319, 182, 11), (239, 319, 181, 11)], float)


def chest(f):
    x, y, r = (np.interp(f, TEXT[:, 0], TEXT[:, k]) for k in (1, 2, 3))
    return int(x - r), int(x + r) + 1, int(y - 8), int(y + 9)


def frame(f):
    im = V[f].copy()
    if f < 12:
        im = no_pin(im, f)
    if f < CUT:
        im = mirror(im, f)
    else:
        im = clean_shirt(im, chest(f), hand_near=False)
    return im


if __name__ == "__main__":
    run(SRC, len(V), frame)
