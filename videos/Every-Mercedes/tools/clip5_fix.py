"""Клип 5 без кредити: кормилото е обърнато към героя и на полото няма надпис.

В първия план (кадри 0–63) кормилото гледаше към нас. В последния план (от кадър 179) същото кормило е зад таблото
и звездата не се вижда. Таблото от последния план се слага и в първия. Очертанието на възглавницата се заглажда, а „HERO V1“ се маха от полото.
"""
from fixlib import *

SRC = "clips/sources/clip5-flow.mp4"
V = load(SRC)
G = np.stack([detail(g) for g in nd.gaussian_filter(V.mean(-1), (0, 1, 1))])
DX, DY = 15, -1                               # последният план спрямо първия: главите са с еднакъв размер
t = lambda p: [((x - 1020) / 3 + 300, y / 3 + 150) for x, y in p]        # начертано върху 3 пъти увеличена картинка
TOP = t([(1195, 640), (1205, 580), (1250, 543), (1292, 507), (1332, 477), (1372, 450), (1412, 428), (1452, 412), (1520, 400), (1600, 394), (1700, 390), (1850, 387), (2080, 387), (2080, 640)])
COWL = nd.shift(np.median(V[179:185], 0), (DY, DX, 0), order=1, mode="nearest")
MASK = soft(poly(TOP), .8)
BOX1, C1 = (240, 360, 90, 250), (300, 170)
BOX4, C4 = (462, 502, 200, 245), (482, 222.5)          # значката на полото: надписът се движи с нея
Q = {f: register(G[10], G[f], BOX1) for f in range(64)}
q = (1, 0, 0)
for f in list(range(182, 178, -1)) + list(range(182, 240)):
    q = Q[f] = register(G[182], G[f], BOX4, (1, 0, 0) if f == 182 else q, scale=False)
for r in (range(64), range(179, 240)):
    s = nd.gaussian_filter1d(np.array([Q[f] for f in r]), 1.5, axis=0)
    Q.update(dict(zip(r, s)))


# къде е надписът: в първия план под волана (кадър 10), в последния над него (кадър 182)
TEXT1 = soft(poly([(410, 226), (415, 219), (424, 213), (436, 208.5), (450, 207), (450, 226)]), .5)
TEXT4 = soft(poly([(402, 212), (428, 211), (425, 217.5), (417, 224), (411, 228), (402, 228)]), .5)
PAD = soft(poly([(410, 270), (560, 270), (566, 284), (560, 300), (408, 312)]), 1.5)


def smooth_pad(im, a):
    """гърбът на кормилото е гладък: махат се очертанията на възглавницата"""
    ok = (im.mean(-1) < 95) & (a > .3)
    return mix(im, spread(im, ok, 6), a)


def frame(f):
    im = V[f].copy()
    if f < 64:
        im = unwrite(im, warp(TEXT1, Q[f], C1))
        im = smooth_pad(im, warp(PAD, Q[f], C1))
        im = mix(im, warp(COWL, Q[f], C1), warp(MASK, Q[f], C1))
    elif f >= 179:
        im = unwrite(im, warp(TEXT4, Q[f], C4))
    return im


if __name__ == "__main__":
    run(SRC, len(V), frame)
