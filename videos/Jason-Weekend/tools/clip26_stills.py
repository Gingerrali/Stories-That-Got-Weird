"""Clip 26 without credits: the aerial view and Marco behind the windshield, animated from two still frames.

Aerial: the cars are cut out of clip26-start-v2.jpg (the same picture without cars is clip26-empty-street.jpg) and drive
along the road: a move along the road is a scaling around its vanishing point. The spotlight slides onto the roadster.
Run from videos/Jason-Weekend:  python tools/clip26_stills.py OUTDIR   (needs opencv, numpy, imageio_ffmpeg)
"""
import subprocess
import sys

import cv2
import imageio_ffmpeg
import numpy as np

FF, FPS, OUT = imageio_ffmpeg.get_ffmpeg_exe(), 24, sys.argv[1]
OW, OH = 1280, 720
VP = np.array([1152.0, 181.0])
A = cv2.imread("frames/clip26-start-v2.jpg").astype(np.float32)
B = cv2.imread("frames/clip26-empty-street.jpg").astype(np.float32)
H, W = A.shape[:2]
# name: box of the car, ground line y, speed, light-bar red / blue
CARS = [("roadster", (818, 326, 970, 456), 444, 1.0, None),
        ("police1", (372, 446, 640, 594), 585, 1.0, ((492, 459), (532, 463))),
        ("police2", (600, 480, 848, 652), 640, 1.0, ((712, 494), (756, 498))),
        ("marco", (874, 534, 1088, 734), 722, 0.90, None)]


def sink(name, w=OW, h=OH):
    return subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f"{OUT}/{name}"], stdin=subprocess.PIPE)


# outlines traced by hand on the still: grabCut loses the dark cars on the dark road
OUTLINE = {
    "marco": [(943,540),(970,540),(1005,543),(1035,550),(1048,553),(1060,563),(1067,574),(1072,572),(1081,580),(1081,586),(1074,587),(1074,600),(1071,625),(1070,640),(1063,646),
              (1058,670),(1054,690),(1051,712),(1048,727),(1040,728),(1030,721),(1010,720),(960,710),(900,700),(890,702),(883,692),(882,670),(886,650),(895,625),(901,607),(908,597),
              (916,578),(921,567),(911,564),(910,558),(925,556),(930,550)],
    "police2": [(693,489),(700,489),(775,494),(790,491),(838,503),(842,512),(843,522),(840,530),(839,555),(832,569),(822,568),(820,562),(782,605),(778,625),(772,640),(763,645),(752,640),
                (735,645),(722,648),(700,645),(660,638),(612,630),(606,618),(605,600),(609,580),(614,573),(622,570),(640,553),(650,541),(668,520),(692,500)],
    "police1": [(474,453),(500,453),(540,458),(556,463),(590,464),(612,466),(628,473),(634,484),(629,498),(626,515),(615,529),(605,528),(602,522),(560,547),(543,560),(537,575),(525,587),
                (515,580),(500,585),(480,588),(455,586),(400,575),(384,569),(378,553),(383,545),(383,532),(388,525),(405,515),(423,503),(440,482),(455,470),(474,463)],
    "roadster": [(855,378),(852,370),(858,368),(863,370),(900,359),(922,359),(935,364),(945,374),(955,370),(961,375),(962,390),(961,405),(957,417),(950,417),(936,431),(933,445),(928,448),
                 (918,442),(905,442),(840,437),(830,436),(827,422),(828,400),(835,392),(843,385)]}


def cut(name):
    k = np.zeros((H * 4, W * 4), np.uint8)
    cv2.fillPoly(k, [np.int32(OUTLINE[name]) * 4], 255)
    if name == "roadster":
        cv2.ellipse(k, (880 * 4, 353 * 4), (22 * 4, 20 * 4), 0, 0, 360, 255, -1)
    k = cv2.GaussianBlur(k, (0, 0), 6)
    k = cv2.resize(k, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return np.clip((k - 0.3) / 0.6, 0, 1)


def road(img, s):
    return cv2.warpAffine(img, np.float32([[s, 0, VP[0] * (1 - s)], [0, s, VP[1] * (1 - s)]]), (W, H), flags=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA)


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def glow(cx, cy, r, flat=1.0):
    return np.exp(-(((xx - cx) / r) ** 2 + ((yy - cy) / (r * flat)) ** 2))[..., None]


RED, BLUE = np.float32([40, 30, 255]), np.float32([255, 90, 30])
SPOT = ((xx - 875) / 158) ** 2 + ((yy - 437) / 40) ** 2
SPOT = 1 / (1 + np.exp(np.clip((np.sqrt(SPOT) - 1) * 22, -60, 60)))


def aerial(sec=3.1):
    layers = []
    allm = np.zeros((H, W), np.float32)
    cuts = {c[0]: cut(c[0]) for c in CARS}
    for m in cuts.values():
        allm = np.maximum(allm, m)
    for name, (x0, y0, x1, y1), gy, sp, bar in CARS:
        amb = np.zeros_like(A)
        if name.startswith("police"):   # shadow and red light on the asphalt travel with the car
            reg = np.zeros((H, W), np.float32)
            reg[gy - 45:min(H, y1 + 90), max(0, x0 - 20):x1 - 40] = 1
            for o, m in cuts.items():
                if o != name:
                    reg *= 1 - cv2.dilate(m, np.ones((9, 9)))
            amb = (A - B) * (cv2.GaussianBlur(reg, (0, 0), 9) * (1 - cuts[name]))[..., None]
        layers.append((name, cuts[name], amb, gy, sp, bar))
    cv2.imwrite(f"{OUT}/cut.jpg", A * allm[..., None])
    p, n = sink("aerial.mp4"), round(sec * FPS)
    for i in range(n):
        t = i / FPS
        f = B.copy()
        z = {}
        for name, m, amb, gy, sp, bar in layers:
            z0 = 1 / (gy - VP[1])
            z[name] = z0 / (z0 + 0.00080 * sp * (t - 1.35))
        lag = max(0.0, 1 - t / 1.1) ** 2
        s = z["roadster"]
        M = np.float32([[s, 0, VP[0] * (1 - s) - 330 * lag], [0, s, VP[1] * (1 - s) + 95 * lag]])
        spot = cv2.warpAffine(SPOT, M, (W, H))[..., None]
        f = f * (1 + 0.55 * spot) + spot * np.float32([62, 72, 78])
        for name, m, amb, gy, sp, bar in layers:
            s = z[name]
            mm = road(m, s)[..., None]
            if not bar:
                low = m * (yy > gy - (62 if name == "roadster" else 110))   # only the body throws a shadow, not the head
                sh = cv2.GaussianBlur(cv2.warpAffine(road(low, s), np.float32([[1, 0, -9 * s], [0, 1, 7 * s]]), (W, H)), (0, 0), 5)[..., None]
                f *= 1 - 0.72 * sh
                car = road(A, s) * ((0.62 + 0.38 * (1 - lag) ** 2) if name == "roadster" else 1)
            else:
                f = f + road(amb, s)
                car = road(A, s)
            f = f * (1 - mm) + car * mm
            if bar:
                on = int(t * 7 + (name == "police2")) % 2
                for (bx, by), col, k in zip(bar, (RED, BLUE), (on, 1 - on)):
                    c = VP + (np.array([bx, by]) - VP) * s
                    if k:
                        f += glow(c[0], c[1], 15 * s, 0.6) * col * 0.9 + glow(c[0], c[1] + 40 * s, 120 * s, 0.6) * col * 0.16
                    else:
                        f *= 1 - 0.45 * glow(c[0], c[1], 13 * s, 0.6)
        # the camera hangs under a helicopter: a slow drift and a slight sway
        k = 1.03 + 0.02 * t / sec
        dx, dy = 1.6 * np.sin(t * 5.1), 1.2 * np.sin(t * 6.7 + 1)
        q = OW / W * k
        g = cv2.warpAffine(np.clip(f, 0, 255), np.float32([[q, 0, (OW - W * q) / 2 + dx], [0, q, (OH - H * q) / 2 + dy]]), (OW, OH), flags=cv2.INTER_CUBIC)
        p.stdin.write(np.clip(g, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()


def marco(sec=1.2):
    M0 = cv2.imread("frames/clip26-marco.jpg").astype(np.float32)
    p, n = sink("marco.mp4"), round(sec * FPS)
    for i in range(n):
        t = i / FPS
        on = int(t * 7) % 2
        f = M0 * (0.93 + 0.07 * np.sin(t * 9))
        lum = M0.mean(2, keepdims=True) / 255
        car = 1 / (1 + np.exp(-(yy - 200) / 30))[..., None]
        f += car * lum * (glow(330, 520, 420) * RED * (0.30 if on else 0.02) + glow(1010, 480, 420) * BLUE * (0.02 if on else 0.30))
        k = 1.02 + 0.035 * t / sec
        q = OW / W * k
        cx, cy = 700, 330
        g = cv2.warpAffine(np.clip(f, 0, 255), np.float32([[q, 0, cx * OW / W * (1 - k)], [0, q, cy * OW / W * (1 - k)]]), (OW, OH), flags=cv2.INTER_CUBIC)
        p.stdin.write(np.clip(g, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()


aerial(); marco()
