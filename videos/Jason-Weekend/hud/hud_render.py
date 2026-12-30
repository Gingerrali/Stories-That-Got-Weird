"""Composites the game HUD (GTA-like) over the Flow clips of the Jason episode.

Look (approved 22.12.2026 from the mock-ups in this folder):
  * top-right: money (green, black outline) and six wanted stars (lit = white; flashing red/blue while police
    search; unlit = translucent), a thin orange HEAT bar under them;
  * bottom-left: rectangular minimap (sea, beach, streets, GPS route, police blips, white player arrow; border
    flashes red/blue during a chase) with a green health and a blue armor bar under it;
  * bottom-centre: the objective line, one keyword in colour;
  * big game screens in the BUSTED style the user liked: picture drained to gray, dark band, huge outlined text.

Usage:  python3 -I hud_render.py IN.mp4 CLIP_NUMBER OUT.mp4
The clip is upscaled to 1920x1080; audio is copied. Per-clip state is in SPEC below (from the HUD table of
Jason-Weekend-Production.docx); add clips there day by day.
"""
import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

try:
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:  # pragma: no cover
    FF = "ffmpeg"

W, H, FPS = 1920, 1080, 25
# the fonts of the Mac; on another computer copy the four files somewhere and set JASON_FONTS to that folder
FD = os.environ.get("JASON_FONTS", "/System/Library/Fonts/Supplemental").rstrip("/") + "/"
F_DIN = ImageFont.truetype(FD + "DIN Alternate Bold.ttf", 64)
F_OBJ = ImageFont.truetype(FD + "Arial Bold.ttf", 44)
F_SMALL = ImageFont.truetype(FD + "Arial Narrow Bold.ttf", 24)
F_BIG = ImageFont.truetype(FD + "Impact.ttf", 170)
F_SUB = ImageFont.truetype(FD + "Impact.ttf", 64)

GOLD = (255, 200, 61, 255)
RED = (226, 60, 60, 255)
GREEN = (114, 204, 114, 255)
BLUE_K = (93, 160, 255, 255)
YELLOW_K = (255, 214, 80, 255)

# ------------------------------------------------------------------ per-clip spec
# Each entry: base state + list of timed events. Times in seconds inside the 10-s clip.
#   on: (t0, t1) when the HUD is visible (None = whole clip); slide_in: t when it slides in
#   stars: int, flash: bool, heat: 0..1, health: 0..1, armor: 0..1, money: str
#   objective: (before, keyword, after, keyword_colour)
#   dim: 0..1 = gray and paler; still: the map does not scroll; fade_out: (t0, t1)
#   events: list of (t, dict-of-changes)
#   screens: list of (t0, t1, kind, title, subtitle)   kind: band | busted
SPEC = {
    1: dict(on=(0.0, 2.45), stars=6, flash=True, heat=1.0, health=1.0, armor=1.0, money="$2,450,780",
            objective=("Lose the ", "cops", ".", BLUE_K), full=True,
            blur=[(1680, 0, 1920, 75), (0, 1000, 480, 1080)]),  # Flow drew its own stars and minimap
    6: dict(on=(7.5, 10.0), slide_in=7.5, stars=0, flash=False, heat=0.0, health=1.0, armor=0.0, money="$38",
            objective=("New objective: ", "live like Jason", ".", YELLOW_K),
            screens=[(7.6, 9.9, "band", "NEW MISSION", "LIVE LIKE JASON")]),
    7: dict(stars=0, flash=False, heat=0.0, health=1.0, armor=0.0, money="$38",
            objective=("Find your ", "Lucia", ".", YELLOW_K),
            blur=[(0, 990, 470, 1080)]),  # Flow wrote "#CBBFO_G1" in the bottom-left corner
    8: dict(stars=0, flash=False, heat=0.0, health=1.0, armor=0.0, money="$38",
            objective=("Recruit a ", "driver", ".", BLUE_K),
            events=[(8.0, dict(objective=("Objective ", "complete", ".", GREEN)))]),
    9: dict(stars=0, flash=False, heat=0.0, health=1.0, armor=0.0, money="$38",
            objective=("Practice your ", "lines", ".", YELLOW_K)),
    10: dict(stars=0, flash=False, heat=0.0, health=1.0, armor=0.0, money="$38",
             objective=("Mission 1: ", "Wheels", "", YELLOW_K),
             screens=[(8.0, 9.9, "band", "MISSION PASSED", "RESPECT +1")]),
    11: dict(stars=0, flash=False, heat=0.0, health=1.0, armor=0.0, money="$38",
             objective=("Talk to the ", "stranger", ".", YELLOW_K)),
    12: dict(stars=0, flash=False, heat=0.0, health=1.0, armor=0.0, money="$38",
             objective=("Get ", "away", ".", YELLOW_K),
             events=[(5.0, dict(stars=1, flash=True, heat=0.10, objective=("Lose the ", "cops", ".", BLUE_K)))],
             screens=[(5.0, 6.6, "wanted", "WANTED", "")]),
    13: dict(stars=1, flash=True, heat=0.12, health=1.0, armor=0.0, money="$38",
             objective=("Lose the ", "cops", ".", BLUE_K)),
    # the hero is not in 14: his arrow waits in the corner of the map, a search cone turns around the kiosk
    14: dict(stars=1, flash=True, heat=0.20, health=1.0, armor=0.0, money="$38", cone=True,
             objective=("Lose the ", "cops", ".", BLUE_K)),
    15: dict(stars=1, flash=True, heat=0.20, health=1.0, armor=0.0, money="$38",
             objective=("", "Hide", ".", YELLOW_K),
             events=[(8.0, dict(flash=False))]),
    16: dict(stars=1, flash=False, heat=0.20, health=1.0, armor=0.0, money="$38",
             objective=("Stay under the ", "radar", ".", YELLOW_K),
             events=[(0.8, dict(stars=0)), (6.6, dict(money="$23", loss="-$14.99"))],
             screens=[(0.8, 2.3, "cleared", "WANTED LEVEL CLEARED", "")]),
    17: dict(stars=0, flash=False, heat=0.20, health=1.0, armor=0.0, money="$23",
             objective=("Stay under the ", "radar", ".", YELLOW_K)),
    18: dict(stars=0, flash=False, heat=0.20, health=1.0, armor=0.0, money="$23",
             objective=("Charm the ", "detective", ".", BLUE_K),
             events=[(7.0, dict(heat=0.25))]),
    19: dict(stars=0, flash=False, heat=0.30, health=1.0, armor=0.0, money="$23",
             objective=("Mission 2: ", "A Real Wheel", "", YELLOW_K)),
    # the hero is not in 20: only the HEAT creeps up while the detective works
    20: dict(stars=0, flash=False, heat=0.35, health=1.0, armor=0.0, money="$23",
             events=[(3.5, dict(heat=0.38)), (5.2, dict(heat=0.42)), (7.0, dict(heat=0.45))]),
    21: dict(stars=0, flash=False, heat=0.45, health=1.0, armor=0.0, money="$23",
             objective=("Steal the ", "convertible", ".", YELLOW_K)),
    22: dict(stars=0, flash=False, heat=0.45, health=1.0, armor=0.0, money="$23",
             objective=("Steal the ", "convertible", ".", YELLOW_K),
             events=[(7.0, dict(objective=("", "Get in", ".", YELLOW_K)))]),
    23: dict(stars=0, flash=False, heat=0.45, health=1.0, armor=0.0, money="$23",
             objective=("", "Drive", ".", YELLOW_K),
             events=[(7.0, dict(heat=0.50))]),
    # the hero is not in 24: the first star comes with the light bar
    24: dict(stars=0, flash=False, heat=0.50, health=1.0, armor=0.0, money="$23",
             events=[(4.0, dict(stars=1, flash=True, heat=0.65))]),
    25: dict(stars=1, flash=True, heat=0.70, health=1.0, armor=0.0, money="$23",
             objective=("Lose the ", "cops", ".", BLUE_K),
             events=[(6.0, dict(stars=2))]),
    26: dict(stars=2, flash=True, heat=0.75, health=1.0, armor=0.0, money="$23",
             objective=("Lose the ", "cops", ".", BLUE_K),
             events=[(1.5, dict(stars=3, heat=0.80))]),
    # hiding: the search cone sweeps over the map while the stars refuse to clear
    27: dict(stars=3, flash=True, heat=0.80, health=1.0, armor=0.0, money="$23", cone=True,
             objective=("", "Hide", ".", YELLOW_K)),
    28: dict(stars=3, flash=True, heat=0.90, health=1.0, armor=0.0, money="$23",
             objective=("Escape on ", "foot", ".", YELLOW_K),
             events=[(3.0, dict(stars=4))]),
    29: dict(stars=4, flash=True, heat=0.95, health=1.0, armor=0.0, money="$23",
             objective=("Escape on ", "foot", ".", YELLOW_K),
             events=[(7.5, dict(objective=None))]),
    # BUSTED on the click of the cuffs, high in the picture so the hands stay visible. The picture keeps its colours:
    # the hero asks "Is this where the screen goes gray?" and the officer says "No."
    30: dict(stars=4, flash=True, heat=1.0, health=1.0, armor=0.0, money="$23",
             screens=[(0.9, 2.4, "busted", "BUSTED", None)], busted_y=0.27, busted_gray=False,
             events=[(0.9, dict(flash=False)), (6.75, dict(stars=0, money="$0", heat=0.0))]),
    # 31 has no HUD. At the station the game is over: the HUD is gray and pale, nothing in it moves any more
    32: dict(stars=0, flash=False, heat=1.0, health=1.0, armor=0.0, money="$0", dim=0.62, still=True),
    33: dict(stars=0, flash=False, heat=1.0, health=1.0, armor=0.0, money="$0", dim=0.62, still=True,
             objective=("", "Wait", ".", YELLOW_K)),
    # a little brighter when the cell door is open (the cut at 2.0 s)
    34: dict(stars=0, flash=False, heat=1.0, health=1.0, armor=0.0, money="$0", dim=0.62, still=True,
             objective=("Leave the ", "station", ".", YELLOW_K),
             events=[(2.0, dict(dim=0.85))]),
    # the first honest moment of the film: the HUD goes away and stays away
    35: dict(on=(0.0, 1.1), stars=0, flash=False, heat=1.0, health=1.0, armor=0.0, money="$0", dim=0.85, still=True,
             fade_out=(0.5, 1.1)),
}


def star_points(cx, cy, r_out, r_in):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def text(d, xy, s, font, fill, w=4, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor, stroke_width=w, stroke_fill=(0, 0, 0, 255))


def state_at(spec, t):
    st = dict(spec)
    for et, ch in spec.get("events", []):
        if t >= et:
            st.update(ch)
    return st


def minimap(t, flashing, chase_tick, cone=False):
    mw, mh = 380, 220
    mm = Image.new("RGBA", (mw, mh), (40, 52, 60, 235))
    md = ImageDraw.Draw(mm)
    off = (t * 18) % 70  # slow scroll so the map feels alive
    md.rectangle([0, 0, mw, 60], fill=(48, 110, 150, 235))
    md.rectangle([0, 52, mw, 64], fill=(214, 200, 150, 235))
    for x in range(-140, mw + 70, 70):
        md.line([(x + off, 64), (x + 60 + off, mh)], fill=(150, 160, 168, 255), width=6)
    for yy in range(90, mh + 55, 55):
        y2 = yy + (off * 0.6) % 55 - 27
        md.line([(0, y2), (mw, y2 - 12)], fill=(150, 160, 168, 255), width=6)
    md.line([(mw * 0.55, 64), (mw * 0.40, mh)], fill=(190, 120, 220, 255), width=8)
    if cone:
        kx, ky, a0 = mw * 0.5, mh * 0.55, 40 * math.sin(t * 0.9) - 90
        over = Image.new("RGBA", (mw, mh), (0, 0, 0, 0))
        ImageDraw.Draw(over).pieslice([kx - 130, ky - 130, kx + 130, ky + 130], a0 - 28, a0 + 28, fill=(150, 205, 255, 120))
        mm.alpha_composite(over)
    if flashing:
        for i, (bx, by) in enumerate(([(mw * 0.5, mh * 0.55)] if cone else [(70, 120), (300, 170), (250, 90)])):
            c = (255, 60, 60, 255) if (i + chase_tick) % 2 == 0 else (80, 140, 255, 255)
            md.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=c, outline=(255, 255, 255, 255), width=2)
        md.rectangle([0, 0, mw - 1, mh - 1],
                     outline=(255, 60, 60, 255) if chase_tick % 2 == 0 else (80, 140, 255, 255), width=6)
    cx, cy = (mw - 34, mh - 34) if cone else (mw / 2, mh * 0.62)
    md.polygon([(cx, cy - 18), (cx + 12, cy + 14), (cx, cy + 6), (cx - 12, cy + 14)],
               fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
    mask = Image.new("L", (mw, mh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, mw, mh], 14, fill=255)
    return mm, mask


def draw_frame(spec, t):
    """Returns (overlay RGBA, gray_amount 0..1) for time t."""
    hud = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    on = spec.get("on")
    visible = on is None or (on[0] <= t < on[1])
    gray = 0.0
    if not visible:
        return hud, gray
    st = state_at(spec, t)
    alpha = 1.0
    dx = 0
    if "slide_in" in spec and t - spec["slide_in"] < 0.4:
        k = max(0.0, (t - spec["slide_in"]) / 0.4)
        alpha, dx = k, int((1 - k) * 120)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    tick = int(t * 4)  # flashes 4 times a second (2 full red/blue cycles)

    # top-right money + stars + heat
    text(d, (W - 60 + dx, 50), st["money"], F_DIN, GREEN, w=5, anchor="ra")
    if st.get("loss"):
        w_m = d.textlength(st["money"], font=F_DIN)
        text(d, (W - 60 + dx - w_m - 34, 62), st["loss"], F_OBJ, RED, w=4, anchor="ra")
    r, gap = 26, 62
    x0 = W - 60 - r - 5 * gap + dx
    for i in range(6):
        cx = x0 + i * gap
        pts = star_points(cx, 160, r, r * 0.45)
        d.polygon([(px + 3, py + 3) for px, py in pts], fill=(0, 0, 0, 160))
        if i < st["stars"]:
            if st["flash"]:
                col = (255, 70, 70, 255) if (i + tick) % 2 == 0 else (90, 150, 255, 255)
            else:
                col = (255, 255, 255, 255)
            d.polygon(pts, fill=col, outline=(0, 0, 0, 255), width=3)
        else:
            d.polygon(pts, fill=(255, 255, 255, 55), outline=(0, 0, 0, 170), width=3)
    bx1, bx2, by = x0 - r, W - 60 + dx, 205
    d.rectangle([bx1, by, bx2, by + 10], fill=(0, 0, 0, 150))
    if st["heat"] > 0:
        d.rectangle([bx1, by, bx1 + (bx2 - bx1) * st["heat"], by + 10], fill=(255, 138, 31, 255))
    text(d, (bx1 - 12, by + 5), "HEAT", F_SMALL, (255, 170, 80, 255), w=3, anchor="rm")

    # bottom-left minimap + bars
    mx, my, mw, mh = 50 - dx, H - 300, 380, 220
    mm, mask = minimap(0.0 if st.get("still") else t, st["flash"] and st["stars"] > 0, tick, st.get("cone", False))
    layer.paste(mm, (mx, my), mask)
    d.rounded_rectangle([mx, my, mx + mw, my + mh], 14, outline=(0, 0, 0, 200), width=3)
    bw = (mw - 8) / 2
    byy = my + mh + 10
    d.rectangle([mx, byy, mx + bw, byy + 14], fill=(30, 70, 40, 220))
    d.rectangle([mx, byy, mx + bw * st["health"], byy + 14], fill=(94, 190, 96, 255))
    d.rectangle([mx + bw + 8, byy, mx + mw, byy + 14], fill=(30, 50, 80, 220))
    if st["armor"] > 0:
        d.rectangle([mx + bw + 8, byy, mx + bw + 8 + bw * st["armor"], byy + 14], fill=(80, 150, 230, 255))

    # objective
    ob = st.get("objective")
    screens = [s for s in spec.get("screens", []) if s[0] <= t < s[1]]
    if ob and not any(s[2] in ("band", "busted", "cleared") for s in screens):
        b, k, a, kc = ob
        parts = [(b, (255, 255, 255, 255)), (k, kc), (a, (255, 255, 255, 255))]
        total = sum(d.textlength(p, font=F_OBJ) for p, _ in parts)
        x = (W - total) / 2
        for p, c in parts:
            text(d, (x, H - 110), p, F_OBJ, c, w=4)
            x += d.textlength(p, font=F_OBJ)

    if "dim" in st:  # drained to gray and paler
        a = layer.getchannel("A")
        layer = layer.convert("L").convert("RGBA")
        layer.putalpha(a)
        alpha *= st["dim"]
    if "fade_out" in spec and t > spec["fade_out"][0]:
        f0, f1 = spec["fade_out"]
        alpha *= max(0.0, 1 - (t - f0) / (f1 - f0))
    if alpha < 1:
        a = layer.getchannel("A").point(lambda v: int(v * alpha))
        layer.putalpha(a)
    hud.alpha_composite(layer)

    # big game screens
    for t0, t1, kind, title, sub in screens:
        k = min(1.0, (t - t0) / 0.25)  # quick slam-in
        if kind == "busted":
            gray = min(1.0, (t - t0) / 0.5) if spec.get("busted_gray", True) else 0.0
        if kind == "wanted":
            if int((t - t0) * 6) % 2 == 0:
                text(ImageDraw.Draw(hud), (W - 60, 270), title, F_SUB, RED, w=5, anchor="ra")
            continue
        cy = int(H * spec.get("busted_y", 0.5)) if kind == "busted" else int(H * 0.66)
        band = Image.new("RGBA", (W, 250), (0, 0, 0, int(150 * k)))
        hud.alpha_composite(band, (0, cy - 125))
        dd = ImageDraw.Draw(hud)
        colour = {"busted": RED, "cleared": (255, 255, 255, 255)}.get(kind, GOLD)
        size = int(170 * (1.25 - 0.25 * k))
        font = ImageFont.truetype(FD + "Impact.ttf", size)
        text(dd, (W / 2, cy - (20 if sub else 0)), title, font, colour, w=6, anchor="mm")
        if sub:
            text(dd, (W / 2, cy + 80), sub, F_SUB, (255, 255, 255, 255), w=4, anchor="mm")
    return hud, gray


def render(src, clip, dst):
    spec = SPEC.get(clip)
    if spec is None:  # no HUD in this clip: just upscale
        subprocess.run([FF, "-v", "error", "-y", "-i", src, "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS}",
                        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", dst],
                       check=True)
        return
    dur = float(subprocess.run([FF, "-i", src], capture_output=True, text=True).stderr
                .split("Duration: ")[1].split(",")[0].split(":")[-1])
    n = int(round(dur * FPS))
    # video in (scaled) -> raw frames, overlay in Python, out to x264; audio copied from the source
    dec = subprocess.Popen([FF, "-v", "error", "-i", src, "-vf", f"scale={W}:{H}:flags=lanczos,fps={FPS}",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                            "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", dst],
                           stdin=subprocess.PIPE)
    size = W * H * 3
    i = 0
    while True:
        buf = dec.stdout.read(size)
        if len(buf) < size:
            break
        t = i / FPS
        frame = Image.frombytes("RGB", (W, H), buf)
        for box in spec.get("blur", []):
            region = frame.crop(box).filter(ImageFilter.GaussianBlur(18))
            frame.paste(region, box[:2])
        hud, gray = draw_frame(spec, t)
        if gray > 0:
            g = frame.convert("L").convert("RGB")
            frame = Image.blend(frame, g, 0.85 * gray)
        if hud.getbbox():
            frame = frame.convert("RGBA")
            frame.alpha_composite(hud)
            frame = frame.convert("RGB")
        enc.stdin.write(frame.tobytes())
        i += 1
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print(f"clip {clip}: {i} frames -> {dst}")


if __name__ == "__main__":
    render(sys.argv[1], int(sys.argv[2]), sys.argv[3])
