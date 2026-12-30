"""Клип 12: чертичката в календара (0 кредита, около 10 сек).
Във Flow моливът минава през квадратчето, но не оставя следа. Тук следата се рисува точно зад върха му и после стои на листа
до края на първата сцена. Движението на листа се мери по съседното квадратче. Звукът е непокътнат.
Пускане: draw_mark_clip12.py <оригиналът от Flow.mp4> <изход.mp4>"""
import subprocess, sys
import imageio_ffmpeg, numpy as np
import scipy.ndimage as nd
FF = imageio_ffmpeg.get_ffmpeg_exe(); src, out = sys.argv[1:3]; H, W = 360, 640
V = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout,
                  np.uint8).reshape(-1, H, W, 3)[:240].copy()
L = V.astype(np.float32).mean(-1)
cut = int(np.abs(np.diff(L, axis=0)).mean((1, 2)).argmax()) + 1            # първи кадър на масата
TIP_F, TIP_Y = [9, 12, 15, 18], [203.8, 209.2, 216.3, 222.8]               # върхът на молива: кадър и височина
TOP, END = np.array([417.4, 206.2]), np.array([415.0, 221.0])              # чертичката в кадър REF
REF, box = 15, np.s_[196:232, 427:446]                                     # съседното квадратче, моливът не го закрива
hp = lambda a: nd.gaussian_filter(a, .7) - nd.gaussian_filter(a, 5)
T = hp(L[REF]); gy, gx = np.gradient(T); A = np.stack([gx[box].ravel(), gy[box].ravel()], 1)
D, p = np.zeros((cut, 2)), np.zeros(2)                                     # листът спрямо кадър REF
for n in [*range(REF, cut), *range(REF, -1, -1)]:
    if n == REF: p = np.zeros(2)
    F = hp(L[n])
    for _ in range(40):
        dp = np.linalg.lstsq(A, (T[box] - nd.shift(F, (-p[1], -p[0]), order=1)[box]).ravel(), rcond=None)[0]; p = p + dp
        if np.abs(dp).max() < .005: break
    D[n] = p
K = 6; yy, xx = (np.mgrid[0:40 * K, 0:30 * K] + .5) / K                    # рисува се 6 пъти по-едро, после се смалява
for n in range(TIP_F[0], cut):
    y = min(END[1], np.interp(n, TIP_F, TIP_Y) - 1.2); g = (y - TOP[1]) / (END[1] - TOP[1])
    if g <= 0: continue
    a = TOP + D[n]; b = TOP + (END - TOP) * g + D[n]; X, Y = xx + 400, yy + 194
    d = b - a; u = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1]) / (d @ d), 0, 1)
    r = np.hypot(X - a[0] - u * d[0] - .25 * np.sin(u * 5), Y - a[1] - u * d[1]); m = np.clip((.95 - r) * K + .5, 0, 1)
    m = nd.gaussian_filter(m, .45 * K).reshape(40, K, 30, K).mean((1, 3))[..., None] * .95
    q = V[n, 194:234, 400:430]; q[:] = np.clip(q * (1 - m) + np.array([62, 52, 46]) * m + .5, 0, 255).astype(np.uint8)
print("рязане на кадър", cut, "| листът се мести най-много", np.abs(D).max().round(2), "точки")
subprocess.run([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a",
                "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-g", "240", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                "-t", "10", out], input=V.tobytes(), check=True)
