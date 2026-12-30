"""Cut a vertical 1080x1920 Short / Reel out of a finished 16:9 film.

No bars and no blur: every moment has a virtual camera that fills the whole
vertical frame and follows whoever speaks or whatever matters.

Usage: ~/.stories-tools/venv/bin/python make_short.py <spec.json> <out.mp4> [--draft] [--source film.mp4]
--draft is half size and fast, for checking the camera before the real render.

All times in the spec are seconds in the source film:
  source    path to the film
  parts     [[start, end], ...]            pieces of the film, played in order
  camera    [[t, cx, cy, zoom, move], ...] cx/cy = centre of the view (0..1),
            zoom 1 = full height; move "cut" jumps there, "pan" eases there from
            the previous line (hold = repeat the same position at a later time)
  captions  [[start, end, "TEXT", "who"], ...]
  colors    {"who": "RRGGBB"}
  hook      {"text": "...", "end": seconds of the Short}
  hits      [t, ...]                       soft low boom under a reveal
"""
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from scipy import sparse

FF = imageio_ffmpeg.get_ffmpeg_exe()
DRAFT = "--draft" in sys.argv
SW, SH, FPS, SR = 1920, 1080, 30, 48000
PW, PH = 1080, 1920                          # the frame the captions are laid out on
W, H = (PW // 2, PH // 2) if DRAFT else (PW, PH)
WORKERS = max(2, (os.cpu_count() or 4) // 2 - 1)   # for each of the two halves
BATCH = WORKERS * 2
FADE = 0.05                                   # half of the sound crossfade at a join

spec = json.load(open(sys.argv[1], encoding="utf-8"))
out = Path(sys.argv[2])
src = sys.argv[sys.argv.index("--source") + 1] if "--source" in sys.argv else spec["source"]
src = str(Path(src).expanduser())
parts = [(round(a * FPS) / FPS, round(b * FPS) / FPS) for a, b in spec["parts"]]
camera = sorted(spec["camera"], key=lambda k: k[0])


def to_short(t):
    """Film time -> time in the Short (None if it is not in the Short)."""
    pos = 0.0
    for a, b in parts:
        if a - 1e-6 <= t <= b + 1e-6:
            return pos + t - a
        pos += b - a
    return None


def view(t):
    prev, nxt = camera[0], None
    for k in camera:
        if k[0] <= t + 1e-6:
            prev = k
        else:
            nxt = k
            break
    if nxt is None or nxt[4] == "cut":
        return prev[1:4]
    u = (t - prev[0]) / (nxt[0] - prev[0])
    u = u * u * (3 - 2 * u)
    return [p + (n - p) * u for p, n in zip(prev[1:4], nxt[1:4])]


def weights(n_out, n_in, start, size):
    """Lanczos-3 resampling matrix with sub-pixel start, so pans do not shake."""
    step = size / n_out
    c = start + (np.arange(n_out) + 0.5) * step - 0.5
    base = np.floor(c).astype(int)
    off = np.arange(-2, 4)
    idx = base[:, None] + off
    d = c[:, None] - idx
    w = np.sinc(d) * np.sinc(d / 3) * (np.abs(d) < 3)
    w /= w.sum(1, keepdims=True)
    rows = np.repeat(np.arange(n_out), 6)
    return sparse.csr_matrix((w.ravel().astype(np.float32),
                              (rows, np.clip(idx, 0, n_in - 1).ravel())), (n_out, n_in))


def render(frame, cx, cy, z):
    vh = SH / z
    vw = vh * W / H
    x = np.clip(cx * SW - vw / 2, 0, SW - vw)
    y = np.clip(cy * SH - vh / 2, 0, SH - vh)
    x0, x1 = max(0, int(x) - 4), min(SW, int(x + vw) + 5)
    y0, y1 = max(0, int(y) - 4), min(SH, int(y + vh) + 5)
    f = frame[y0:y1, x0:x1].astype(np.float32)
    h, w = f.shape[:2]
    a = weights(H, h, y - y0, vh) @ f.reshape(h, -1)
    a = a.reshape(H, w, 3).transpose(1, 0, 2).reshape(w, -1)
    a = weights(W, w, x - x0, vw) @ a
    return np.clip(a.reshape(W, H, 3).transpose(1, 0, 2) + 0.5, 0, 255).astype(np.uint8)


def ass_time(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def bgr(rgb):
    return f"&H00{rgb[4:6]}{rgb[2:4]}{rgb[0:2]}"


def write_ass(path):
    colors = spec.get("colors", {})
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {PW}
PlayResY: {PH}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: Cap,Arial Black,96,&H00FFFFFF,&H00000000,&H80000000,0,1,9,3,5,0,0,0
Style: Hook,Arial Black,58,&H00101010,&H00FFFFFF,&H00FFFFFF,0,3,18,0,5,0,0,0

[Events]
Format: Layer, Start, End, Style, Text
"""
    ev = []
    if spec.get("hook"):
        ev.append(f"Dialogue: 1,{ass_time(0)},{ass_time(spec['hook']['end'])},Hook,"
                  f"{{\\pos({PW // 2},{spec['hook'].get('y', 290)})}}{spec['hook']['text']}")
    for a, b, text, who in spec["captions"]:
        s, e = to_short(a), to_short(b)
        assert s is not None and e is not None, f"caption outside the Short: {a} {b} {text}"
        ev.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,"
                  f"{{\\pos({PW // 2},{spec.get('caption_y', 1330)})\\c{bgr(colors.get(who, 'FFFFFF'))}"
                  f"\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{text}")
    path.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")


def make_sound(path):
    raw = subprocess.run([FF, "-v", "error", "-i", src, "-vn", "-f", "f32le", "-ac", "2",
                          "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    film = np.frombuffer(raw, np.float32).reshape(-1, 2)
    total = sum(round((b - a) * SR) for a, b in parts)
    mix = np.zeros((total + SR, 2), np.float32)
    n = round(FADE * SR)
    pos = 0
    for i, (a, b) in enumerate(parts):
        s, length = round(a * SR), round((b - a) * SR)
        pre = n if i else 0
        post = n if i < len(parts) - 1 else 0
        piece = film[s - pre:s + length + post].copy()
        if pre:
            piece[:2 * n] *= np.sin(np.linspace(0, np.pi / 2, 2 * n))[:, None]
        else:
            piece[:n // 4] *= np.linspace(0, 1, n // 4)[:, None]
        if post:
            piece[-2 * n:] *= np.cos(np.linspace(0, np.pi / 2, 2 * n))[:, None]
        else:
            piece[-n:] *= np.linspace(1, 0, n)[:, None]
        mix[pos - pre:pos - pre + len(piece)] += piece
        pos += length
    t = np.arange(int(1.3 * SR)) / SR
    boom = (0.30 * np.sin(2 * np.pi * (52 * t + 4 * (1 - np.exp(-9 * t))))
            + 0.12 * np.sin(2 * np.pi * (104 * t + 6 * (1 - np.exp(-9 * t))))) * np.exp(-3.6 * t)
    boom *= np.minimum(1, t / 0.012)
    for h in spec.get("hits", []):
        s = round(to_short(h) * SR)
        e = min(s + len(boom), total)
        mix[s:e] += boom[:e - s, None].astype(np.float32)
    mix = np.clip(mix[:total], -1, 1)
    subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), str(path)],
                   input=mix.tobytes(), check=True)


def encode(ass, first, last, target):
    """Render parts[first:last] without sound."""
    skip = sum(round((b - a) * FPS) for a, b in parts[:first])
    codec = (["-c:v", "libx264", "-preset", "veryfast", "-crf", "23"] if DRAFT else
             ["-c:v", "h264_videotoolbox", "-b:v", "12M", "-maxrate", "18M"])
    enc = subprocess.Popen(
        [FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-",
         "-vf", f"unsharp=5:5:0.5:5:5:0,setpts=PTS+{skip}/{FPS}/TB,"
                f"ass={ass}:fontsdir=/System/Library/Fonts/Supplemental,setpts=PTS-{skip}/{FPS}/TB,"
                "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         *codec, "-profile:v", "high", "-colorspace", "bt709", "-color_primaries", "bt709",
         "-color_trc", "bt709", "-color_range", "tv", str(target)], stdin=subprocess.PIPE)
    pool = ThreadPoolExecutor(WORKERS)
    for a, b in parts[first:last]:
        n = round((b - a) * FPS)
        dec = subprocess.Popen(
            [FF, "-v", "error", "-ss", f"{a:.4f}", "-i", src, "-frames:v", str(n),
             "-vf", f"fps={FPS},scale={SW}:{SH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            stdout=subprocess.PIPE)
        for start in range(0, n, BATCH):
            jobs = []
            for i in range(start, min(n, start + BATCH)):
                buf = dec.stdout.read(SW * SH * 3)
                assert len(buf) == SW * SH * 3, "the film ended too early"
                frame = np.frombuffer(buf, np.uint8).reshape(SH, SW, 3)
                jobs.append(pool.submit(render, frame, *view(a + i / FPS)))
            for job in jobs:
                enc.stdin.write(job.result().tobytes())
        dec.wait()
    enc.stdin.close()
    assert enc.wait() == 0, "ffmpeg could not write the picture"


def halfway():
    """The join closest to the middle, so two processes get equal work."""
    ends = np.cumsum([b - a for a, b in parts])
    return int(np.argmin(np.abs(ends - ends[-1] / 2))) + 1


def main():
    if "--half" in sys.argv:                  # one of the two helpers started below
        ass, first, last, target = sys.argv[sys.argv.index("--half") + 1:][:4]
        return encode(ass, int(first), int(last), target)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        write_ass(tmp / "c.ass")
        mid = halfway()
        ranges = [r for r in ((0, mid), (mid, len(parts))) if r[0] < r[1]]
        helpers = [subprocess.Popen([sys.executable, *sys.argv, "--half", str(tmp / "c.ass"),
                                     str(r[0]), str(r[1]), str(tmp / f"{i}.mp4")])
                   for i, r in enumerate(ranges)]
        make_sound(tmp / "s.wav")
        assert all([h.wait() == 0 for h in helpers]), "a helper could not render its half"
        # without the exact duration the second half starts one frame early
        (tmp / "list.txt").write_text("".join(
            f"file '{i}.mp4'\nduration {sum(round((b - a) * FPS) for a, b in parts[r[0]:r[1]]) / FPS:.6f}\n"
            for i, r in enumerate(ranges)))
        subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-i", str(tmp / "list.txt"),
                        "-i", str(tmp / "s.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    print(f"{out}  {sum(round((b - a) * FPS) for a, b in parts) / FPS:.2f} s")


main()
