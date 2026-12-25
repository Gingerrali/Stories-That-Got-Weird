"""Free repair on clip 19 (25.12.2026): puts Marco's car from clip 13 in place of the older hatchback that Flow drew.

Run:  python3 -I clip19_old_car.py clips/clip19.mp4 clips/clip13.mp4 OUT.mp4 [frame,frame,... PREVIEW.png]
The car is cut out of the first frame of clip 13, coloured for dusk, moved with the camera and placed BEHIND the two characters,
who are cut out frame by frame. With a list of frames only a preview sheet is written.
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import cv2
import imageio_ffmpeg
import numpy as np

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, K = 640, 360, .64
src, car_src, out = sys.argv[1:4]
CUT = 155
SHOT = [dict(ref=5, s=.66, x=255, y=155, old=[(345, 500), (345, 330), (435, 285), (468, 258), (500, 248), (640, 246), (700, 300), (700, 512), (440, 512)]),
        dict(ref=165, s=.875, x=363, y=179, old=[(570, 455), (576, 378), (608, 368), (655, 308), (700, 291), (940, 291), (1002, 380), (1002, 564), (640, 564), (580, 532)])]


def load(p):
    r = subprocess.run([FF, "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)


def poly(pts, grow=0):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.round(np.float32(pts) * K).astype(np.int32)], 255)
    return cv2.dilate(m, np.ones((grow, grow))) if grow else m


def people(f, shot):
    """Mask of the two characters: they are smooth, light and slightly pink; the car, street and houses are not all three."""
    g = cv2.bilateralFilter(f, 7, 30, 5)
    lab = cv2.cvtColor(g, cv2.COLOR_BGR2LAB).astype(int)
    light, a, b = lab[..., 0], lab[..., 1] - 128, lab[..., 2] - 128
    skin = ((light > 111) & (a >= 3) & (a < 15) & (b > -12) & (b < 19) & ~((a >= 11) & (b > 6) & (light < 156))).astype(np.uint8)
    blue = np.zeros((H, W), bool)
    if shot == 0:  # the old rear window next to Marco's chin
        blue[150:226, 318:470] = ((a < 6) | (b < -5))[150:226, 318:470] & (light < 160)[150:226, 318:470]
    skin[blue] = 0
    rough = cv2.Canny(g, 25, 60)
    calm = skin & (cv2.dilate(rough, np.ones((3, 3))) == 0)
    seed = cv2.erode(calm, np.ones((5, 5)))
    # start from the two heads and grow only through calm skin, so sand and sky (cut off by the outline) stay out
    n, lb, st, _ = cv2.connectedComponentsWithStats(seed)
    sure = np.zeros_like(seed)
    strong = (light > (165 if shot == 0 else 150)) & (np.abs(a - 7) < 6) & (np.abs(b) < 14)
    for c in range(1, n):
        q = lb == c
        if st[c, 4] > 60 and (strong[q].mean() > .35 or (light[q].mean() > 125 and b[q].mean() < 9 and a[q].mean() < 11)):
            sure[q] = 1
    gc = np.where(skin > 0, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8)
    gc[(cv2.dilate(sure, np.ones((41, 41))) == 0)] = cv2.GC_BGD
    gc[(light < 100) | (a < 1) | (b > 24) | blue] = cv2.GC_BGD
    # a light, smooth, slightly pink pixel right next to a sure one is the same figure (arms, thumbs, edges)
    solid = ((light > (138 if shot == 0 else 128)) & (a >= 3) & (a < 13) & (np.abs(b) < 17) & ~((a >= 11) & (b > 6) & (light < 156))).astype(np.uint8)
    solid[blue] = 0
    grow = sure.copy()
    for _ in range(14):
        grow = cv2.dilate(grow, np.ones((3, 3))) & (solid | grow)
    sure = grow
    gc[cv2.dilate(sure, np.ones((3, 3))) & skin > 0] = cv2.GC_FGD
    cv2.grabCut(f, gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    m = np.isin(gc, (1, 3)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3)))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    n, lb, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for c in range(1, n):
        if st[c, 4] > 1500:
            keep[lb == c] = 1
    cnt, hier = cv2.findContours(keep, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    for k, c in enumerate(cnt):
        if hier[0][k][3] >= 0 and cv2.contourArea(c) < 420:  # eyes, mouths and creases
            cv2.drawContours(keep, [c], -1, 1, -1)
    return keep


# The side of the old car has the same colour as the figures, so there the edge is drawn by hand on key frames: (y, x) of the outline.
HERO_EDGE = {
    0: "150 315 165 316 175 314 190 308 200 303 210 296 216 288 221 280 226 270 229 262 232 259 240 265 250 271 260 273 270 276 280 278 300 280 320 281 335 281",
    30: "150 313 165 313 175 311 190 307 200 302 210 295 214 291 221 280 227 268 230 260 232 253 235 256 240 260 250 266 260 271 270 274 280 277 300 279 320 280 335 280",
    60: "150 310 170 310 180 308 190 304 200 300 209 292 217 281 223 273 227 266 230 256 232 245 235 249 240 255 250 261 260 266 270 270 280 272 300 275 320 276 335 276",
    90: "150 286 170 285 180 283 190 280 200 275 210 269 218 258 223 249 228 240 231 233 235 239 240 244 250 250 260 254 270 258 280 261 300 265 320 269 335 270",
    120: "150 281 170 281 180 279 190 277 200 272 210 263 218 251 224 244 229 236 233 226 240 234 250 241 260 246 270 251 280 254 300 260 320 263 335 265",
    154: "150 281 170 280 180 279 190 276 200 271 210 262 218 251 224 245 230 236 236 224 240 230 250 239 260 244 270 248 280 251 300 256 320 260 335 262"}
MARCO_EDGE = {
    155: "197 421 202 430 206 436 210 445 212 452 215 461 218 457 222 453 227 449.5 238 444.5 252 440.5 270 437 285 433 298 429.5 312 426 323 424 333 424 345 425 359 429",
    185: "200 413 205 422 212 435 217 447 219 456 220 459 224 452 230 447 238 442.5 248 440 260 438 273 436 285 433 298 430 310 427.5 323 425 335 425 345 426 359 430",
    212: "201 420 205 425 211 437 215 447 220 462 221 462 226 455 232 450 242 446 252 443 263 441 275 438 288 435 300 432.5 313 430 323 428 337 427 347 427.5 359 432",
    239: "200 422 204 428 210 439 216 452 220 462 222 464 229 457 238 451 248 448 262 446 273 442.5 285 440 298 437 312 434 323 432 337 430 347 429 359 432"}


CHIN_EDGE = {  # Marco's face in the first shot
    0: "140 381.5 150 382 160 383 170 385.5 180 391 188 397.5 193 403 198 410 203 420 207 427",
    40: "140 384 150 384.5 160 386 170 389 180 394 190 401.5 193 405 198 411.5 203 421 208 432",
    70: "140 380 150 380.5 160 382 170 385 180 389.5 190 397.5 197 406 200 409 205 418 209 427 212 435",
    80: "140 376 150 376.5 160 378 170 381 180 386 190 393.5 200 404 205 413 210 425 213 436",
    91: "140 376.5 150 377 160 378.5 170 381.5 180 386 190 392.5 200 403 206 413 210 424 213 433",
    105: "140 371.5 150 372 160 374 170 377 180 382 190 389 200 398.5 210 416 214 426 217 435",
    125: "140 378.5 150 379.5 160 381 170 384 180 390 190 396.5 200 406.5 210 424 213 433 216 442",
    154: "140 372 150 373.5 160 375.5 170 379 180 384.5 190 391 200 400 210 414 216 427 220 440"}


PLATE_LINE = {  # Marco's hand over the old number plate: (x, y) of the lower outline, everything under it is the old car
    84: "372 278 383 278 384 288 386 296 390 303 394 306 400 307 406 305 411 300 412 293 413 287 416 283 422 280",
    82: "372 276 386 277 387 302 390 310 421 316", 83: "372 276 384 277 385.5 298 390 309 398 313 421 316",
    85: "372 270 381 272 382 280 385 290 388 298 391 301 400 300 405 296 408 290 410 287 416 285 423 279",
    86: "372 268 379 270 380 277.5 383 285 387.5 291 392 293 398 290 408 287 417 284 423 278",
    87: "372 264 376 266 379 280 383 287 390 289 400 288.7 412 285.3 423 275",
    115: "372 285 379 286 381 303 384 310 408 310 410 305 412.5 297 417 293 426 282", 116: "372 276 394 277 395.5 299 397 311 421 316",
    88: "372 275 376 275 380 282 390 285.7 402 286.7 415 284.5 422 276", 91: "367 274 376 282 386 285.5 402 286 415 284 424 275",
    94: "355 291 370 294.5 380 293 386 288 397 287.5 412 285.7 422 277.5", 97: "360 308.7 372 306 380 301 385.5 293.7 395 290 405 288 415 284.5 423 276",
    100: "360 310 372 307 381 300 387.5 293 400 290 412 287 424 277.5", 104: "357 309 372 307.5 380 302.5 389 294.5 402 290.7 414 287.5 425 276",
    108: "360 309.5 372 307.5 382 300 390 293 402 290 415 287.5 426 276", 111: "367 309.5 381 306 391 298.7 400 294 411 292 420 287.5 429 275",
    114: "372 305 385 313 397 310 406 300 415 293.7 422 290 429 277", 117: "372 275 402 276 403.5 290 404 300 405 315 421 316",
    121: "372 270 404 272 405 280 407.5 290 411 299 415 310 421 316"}


def under_hand(i):
    ks = sorted(PLATE_LINE)
    if not ks[0] <= i <= ks[-1]:
        return None
    xs = np.arange(372, 421)
    t = [np.interp(xs, *np.float32(PLATE_LINE[k].split()).reshape(-1, 2).T) for k in ks]
    return xs, np.array([np.interp(i, ks, [q[j] for q in t]) for j in range(len(xs))])


WEDGE = {155: "521.5 212.5 534 208 534 220.5", 170: "522 213 534.5 207.5 534.5 220.5", 185: "525 212.5 536 207.5 536 220.5", 198: "528 213 538 207.5 538 220",
         212: "531 214 539 208.5 539 220", 226: "534 215 542 209.5 542 220.5", 239: "539 215.5 547 210.5 547 221"}  # old window between Marco's chin and right shoulder


def cut_wedge(i, m):
    ks = sorted(WEDGE)
    if i < ks[0]:
        return m
    q = np.array([np.float32(WEDGE[k].split()) for k in ks])
    t = np.float32([np.interp(i, ks, q[:, j]) for j in range(6)]).reshape(-1, 2)
    m = m.copy()
    cv2.fillPoly(m, [np.round(t).astype(np.int32)], 0)
    return m


def steady(todo, masks):
    """Soft matte without flicker: distance to the outline, averaged over 5 frames that are first moved onto each other."""
    gray = {i: cv2.cvtColor(v0[i], cv2.COLOR_BGR2GRAY) for i in todo}
    d = lambda m: np.clip(cv2.distanceTransform(m, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - m, cv2.DIST_L2, 5), -10, 10)
    dist = {i: cv2.GaussianBlur(d(cut_wedge(i, masks[i])).astype(np.float32), (0, 0), 1.1) for i in todo}
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    def one(i):
        dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        total, wsum = dist[i].copy(), np.ones((H, W), np.float32)
        for k, w0 in ((-1, .9), (1, .9), (-2, .6), (2, .6), (-3, .35), (3, .35)):
            if i + k in dist:
                fl = dis.calc(gray[i], gray[i + k], None)
                w = w0 * np.exp(-(np.hypot(fl[..., 0], fl[..., 1]) / 7) ** 2).astype(np.float32)
                there = cv2.remap(gray[i + k], xx + fl[..., 0], yy + fl[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                miss = cv2.blur(np.abs(there.astype(np.float32) - gray[i]), (7, 7))  # fast hand: the neighbour does not fit, so it does not count
                w = w * np.exp(-(miss / 6) ** 2)
                total += w * cv2.remap(dist[i + k], xx + fl[..., 0], yy + fl[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                wsum += w
        return total / wsum

    with ThreadPoolExecutor(6) as pool:
        return dict(zip(todo, pool.map(one, todo)))


def calm(mv):
    """The camera path without small jumps."""
    ks = sorted(mv)
    a = np.array([mv[k].ravel() for k in ks])
    g = np.exp(-np.arange(-6, 7) ** 2 / (2 * 2.5 ** 2))
    pad = np.concatenate([2 * a[0] - a[6:0:-1], a, 2 * a[-1] - a[-2:-8:-1]])
    b = np.array([np.convolve(pad[:, j], g / g.sum(), "valid") for j in range(6)]).T
    return {k: np.float32(b[n].reshape(2, 3)) for n, k in enumerate(ks)}


def chin():
    ys, kf = np.arange(140, 218), sorted(CHIN_EDGE)
    q = [np.float32(CHIN_EDGE[k].split()).reshape(-1, 2) for k in kf]
    tab = np.array([np.interp(ys, a[:, 0], a[:, 1]) for a in q])
    low = np.interp(np.arange(CUT), kf, [a[-1, 0] + 1 for a in q])
    base = np.array([np.interp(np.arange(CUT), kf, tab[:, j]) for j in range(len(ys))]).T
    sh, steps, use = [], np.arange(-6, 6.1, .5), ys < 200
    for i in range(CUT):
        g = cv2.GaussianBlur(cv2.cvtColor(v0[i], cv2.COLOR_BGR2GRAY), (0, 0), .8).astype(np.float32)
        gx = np.maximum(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), 0)  # dark car on the left, light face on the right
        sc = [np.minimum(cv2.remap(gx, (base[i][use] + d).astype(np.float32)[None], ys[use].astype(np.float32)[None], cv2.INTER_LINEAR), 90).mean()
              - .3 * abs(d) for d in steps]
        sh.append(steps[int(np.argmax(sc))])
    pad = np.pad(sh, 1, mode="edge")
    sh = np.array([np.median(pad[j:j + 3]) for j in range(CUT)])
    print("chin moved by (max)", np.abs(sh).max())
    return {i: (ys[ys <= low[i]], base[i][ys <= low[i]] + sh[i]) for i in range(CUT)}


def edges(shot):
    """Outline for every frame: between key frames it is interpolated, then head and arm are each moved to the strongest edge nearby."""
    keys = MARCO_EDGE if shot else HERO_EDGE
    ys = np.arange(200, 360) if shot else np.arange(150, 336)
    kf = sorted(keys)
    tab = []
    for k in kf:
        q = np.float32(keys[k].split()).reshape(-1, 2)
        tab.append(np.interp(ys, q[:, 0], q[:, 1]))
    tab = np.array(tab)
    fr = np.arange(kf[0], kf[-1] + 1)
    line = np.array([np.interp(fr, kf, tab[:, j]) for j in range(len(ys))]).T
    split = 220 if shot else 231
    parts = [ys < split - 4, ys > split + 6]
    shift = np.zeros((len(fr), 2))
    for n, i in enumerate(fr):
        g = cv2.GaussianBlur(cv2.cvtColor(v0[i], cv2.COLOR_BGR2GRAY), (0, 0), .8).astype(np.float32)
        gx = np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3))
        for k, part in enumerate(parts):
            best = []
            for d in np.arange(-3, 3.1, .5):
                x = (line[n][part] + d).astype(np.float32)[None]
                best.append(np.minimum(cv2.remap(gx, x, ys[part].astype(np.float32)[None], cv2.INTER_LINEAR), 60).mean() - .35 * abs(d))
            shift[n, k] = np.arange(-3, 3.1, .5)[int(np.argmax(best))]
    print("edge moved by (max)", np.abs(shift).max(0))
    for k in (0, 1):  # calm in time
        pad = np.pad(shift[:, k], 3, mode="edge")
        med = np.array([np.median(pad[j:j + 7]) for j in range(len(fr))])
        shift[:, k] = np.convolve(np.pad(med, 2, mode="edge"), np.ones(5) / 5, "valid")
    w = np.clip((ys - (split - 4)) / 10, 0, 1)[None]
    line = line + shift[:, :1] * (1 - w) + shift[:, 1:] * w
    return {int(i): (ys, line[n]) for n, i in enumerate(fr)}


def figures(f, shot, edge, face=None, plate=None):
    k = people(f, shot)
    ys, xs = edge
    xs = xs + (1.2 if shot else -.6)
    for y, x in zip(ys, np.round(xs).astype(int)):
        if shot:
            k[y, 330:x] = 0
            k[y, x:x + 7] = 1
        else:
            k[y, x:340] = 0
            k[y, x - 7:x] = 1
    if shot:
        k[174:206, int(np.interp(xs[-60], [424, 429], [576, 590])):] = 0  # the light wall over the car is not Marco
    k = cv2.morphologyEx(k, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    if face:
        for y, x in zip(face[0], np.round(face[1] + .6).astype(int)):
            k[y, 335:x] = 0
            k[y, x:x + (90 if y < 196 else 8)] = 1  # the whole face, open mouth included
        y, x = int(face[0][-1]), int(face[1][-1])
        k[y:y + 6, 335:x - 10] = 0  # a bit of the old window between chin and shoulder
    if plate:
        for x, y in zip(plate[0], np.round(plate[1]).astype(int)):
            q = slice(max(y - 5, 262), min(y, 320))
            k[q, x] |= (f[q, x].astype(int).sum(1) > 400).astype(np.uint8)  # light, so it is the hand
            k[y:308, x] = 0
    return (cv2.GaussianBlur(k.astype(np.float32), (0, 0), 1.6) > .5).astype(np.uint8)  # smooth outline


def cut_car(f):
    g = np.full((H, W), cv2.GC_BGD, np.uint8)
    body = [(262, 380), (282, 270), (325, 195), (370, 170), (560, 163), (690, 178), (822, 296), (925, 350), (955, 420), (948, 545), (880, 562),
            (470, 562), (445, 520), (320, 478), (275, 478)]
    g[poly(body, 9) > 0] = cv2.GC_PR_FGD
    g[cv2.erode(poly(body), np.ones((9, 9))) > 0] = cv2.GC_FGD
    cv2.grabCut(f, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
    m = cv2.morphologyEx(np.isin(g, (1, 3)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5))) * 255
    c = f.astype(np.float32)
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    glass = cv2.GaussianBlur(poly([(462, 190), (650, 184), (690, 200), (800, 296), (650, 294), (498, 300)]), (0, 0), 1.2)[..., None] / 255.
    t = np.clip((yy - 118) / 74, 0, 1)[..., None]
    c = c * (1 - .93 * glass) + ((1 - t) * np.float32([128, 118, 128]) + t * np.float32([62, 54, 52])) * .93 * glass  # nobody inside
    c = c * np.float32([.76, .73, .73]) + np.float32([7, 3, 6])  # dusk
    c = np.where(c > 140, 140 + (c - 140) * .45, c)
    return c, m


v0, first = load(src), load(car_src)[0]
v = v0.copy()
car, car_m = cut_car(first)
only = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else None


def track(shot):
    """Camera movement: affine from the reference frame to every frame of the shot."""
    a, b = (0, CUT) if shot == 0 else (CUT, len(v))
    ref = SHOT[shot]["ref"]
    res = {ref: np.float32([[1, 0, 0], [0, 1, 0]])}
    for way in (1, -1):
        full = np.eye(3)
        i = ref
        while a <= i + way < b:
            g0, g1 = (cv2.cvtColor(v[j], cv2.COLOR_BGR2GRAY) for j in (i, i + way))
            lab = cv2.cvtColor(v[i], cv2.COLOR_BGR2LAB).astype(int)
            white = ((lab[..., 0] > 140) & (np.abs(lab[..., 1] - 128) + np.abs(lab[..., 2] - 128) < 24)).astype(np.uint8)
            bg = (cv2.dilate(cv2.morphologyEx(white, cv2.MORPH_OPEN, np.ones((15, 15))), np.ones((31, 31))) == 0).astype(np.uint8)
            p = cv2.goodFeaturesToTrack(g0, 300, .01, 6, mask=bg)
            q, ok, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p, None, winSize=(21, 21))
            m, _ = cv2.estimateAffinePartial2D(p[ok == 1], q[ok == 1], ransacReprojThreshold=.7)
            full = np.vstack([m, [0, 0, 1]]) @ full
            i += way
            res[i] = np.float32(full[:2])
    return res


def layers(shot):
    """Empty street + new car + shadow in the reference frame."""
    o = SHOT[shot]
    f = v[o["ref"]]
    hole = cv2.dilate(poly(o["old"], 9) | figures(f, shot, EDGE[o["ref"]], CHIN.get(o["ref"]) if shot == 0 else None) * 255, np.ones((7, 7)))
    plate = cv2.inpaint(f, hole, 5, cv2.INPAINT_TELEA)
    if shot == 0:  # wooden boards under the car, copied from the clean left side
        boards = f[272:332, 60:160]
        wide = np.hstack([boards, boards[:, ::-1]] * 2)[:, :385].astype(np.float32)
        soft = np.zeros((H, W), np.float32)
        soft[278:326, 166:540] = 1
        soft = cv2.GaussianBlur(soft, (0, 0), 3)[..., None]
        full = plate.astype(np.float32)
        full[272:332, 160:545] = wide
        plate = np.clip(plate * (1 - soft) + full * soft, 0, 255).astype(np.uint8)
    plate = cv2.GaussianBlur(plate, (0, 0), 1.0)
    m = np.float32([[o["s"], 0, o["x"] - 163 * o["s"]], [0, o["s"], o["y"] - 105 * o["s"]]])
    c = cv2.warpAffine(car, m, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    a = cv2.GaussianBlur(cv2.warpAffine(cv2.erode(car_m, np.ones((3, 3))), m, (W, H)), (0, 0), .7)
    c = cv2.GaussianBlur(c, (0, 0), .6)
    sh = np.zeros((H, W), np.float32)
    P = lambda x, y: (int(m[0, 0] * x * K + m[0, 2]), int(m[1, 1] * y * K + m[1, 2]))
    cv2.fillPoly(sh, [np.int32([P(262, 455), P(330, 440), P(940, 520), P(955, 575), P(470, 588), P(300, 500)])], 1)
    sh = cv2.GaussianBlur(sh, (0, 0), 5 * o["s"])
    return plate, c, a, sh


ALL, CHIN = {}, chin()
for shot in (0, 1):
    a, b = (0, CUT) if shot == 0 else (CUT, len(v))
    every = list(range(a, b))
    todo = [i for i in range(a, b) if only is None or i in only]
    if not todo:
        continue
    EDGE = edges(shot)
    ALL.update(EDGE)
    mv, (plate, car_r, car_a, shade) = calm(track(shot)), layers(shot)
    old_r = cv2.GaussianBlur(poly(SHOT[shot]["old"], 5), (0, 0), 1.2)
    with ThreadPoolExecutor(6) as pool:
        masks = dict(zip(every, pool.map(lambda i: figures(v0[i], shot, EDGE[i], CHIN.get(i), under_hand(i)), every)))
    masks = steady(every, masks)
    for i in todo:
        f, m = v[i].astype(np.float32), mv[i]
        w = lambda x, bm=cv2.BORDER_CONSTANT: cv2.warpAffine(x, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=bm)
        oa = w(old_r)[..., None] / 255.
        bg = f * (1 - oa) + w(plate, cv2.BORDER_REPLICATE).astype(np.float32) * oa
        bg *= 1 - .72 * w(shade)[..., None]
        ca = w(car_a)[..., None] / 255.
        bg = bg * (1 - ca) + w(car_r, cv2.BORDER_REPLICATE) * ca
        k = cv2.morphologyEx(masks[i], cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))  # no loose dots in sharp corners
        k = cv2.GaussianBlur(k, (0, 0), .7)
        # the last 2.5 pixels of a figure still hold light or dark of the old car: their colour is taken from further inside
        inner = np.clip((k - 2.2) / 1.2, 0, 1)
        num, den = np.zeros_like(f), np.zeros((H, W, 1), np.float32)
        for sg, wt in ((1.5, 1), (4, .02)):
            num += wt * cv2.GaussianBlur(f * inner[..., None], (0, 0), sg)
            den += wt * cv2.GaussianBlur(inner, (0, 0), sg)[..., None]
        edge = num / np.maximum(den, 1e-5)
        fg = f * inner[..., None] + edge * (1 - inner[..., None])
        al = np.clip((k - .9) / 1.7 + .5, 0, 1)[..., None]
        new = bg * (1 - al) + fg * al
        # outside the area that changes the picture stays exactly as it was
        area = np.clip(cv2.GaussianBlur(cv2.dilate(np.maximum(np.maximum(oa[..., 0], ca[..., 0]), w(shade) > .04).astype(np.float32), np.ones((3, 3))), (0, 0), 1.0), 0, 1)[..., None]
        v[i] = np.clip(f * (1 - area) + new * area, 0, 255).round().astype(np.uint8)
if only:
    cells = [cv2.resize(v[i], (960, 540), interpolation=cv2.INTER_CUBIC) for i in only]
    cells = [np.vstack([cv2.resize(v0[i], (960, 540), interpolation=cv2.INTER_CUBIC), c]) for i, c in zip(only, cells)]
    cv2.imwrite(sys.argv[5], np.vstack([np.hstack(cells[k:k + 2]) for k in range(0, len(cells) - 1, 2)]))
else:
    subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", src, "-map", "0:v",
                    "-map", "1:a", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "copy", out], input=v.tobytes(), check=True)
print("ok")
