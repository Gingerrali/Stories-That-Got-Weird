"""Mock-up of the game-style HUD drawn over a frame (1920x1080)."""
import math
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_DIR = "/System/Library/Fonts/Supplemental/"
F_BOLD = FONT_DIR + "Arial Bold.ttf"
F_NARROW = FONT_DIR + "Arial Narrow Bold.ttf"
F_DIN = FONT_DIR + "DIN Alternate Bold.ttf"
F_IMPACT = FONT_DIR + "Impact.ttf"

W, H = 1920, 1080


def star_points(cx, cy, r_out, r_in):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def outlined_text(d, xy, text, font, fill, outline=(0, 0, 0, 255), w=4, anchor="la"):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=w, stroke_fill=outline)


def draw_hud(base, stars=3, flash_red=True, money="$23", health=0.8, armor=0.4,
             objective=("Lose the ", "cops", "."), heat=0.55, busted=False):
    img = base.convert("RGBA")
    if busted:
        g = img.convert("L").convert("RGBA")
        img = Image.blend(img, g, 0.85)
    hud = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(hud)

    # --- top right: money + six wanted stars + heat bar
    f_money = ImageFont.truetype(F_DIN, 64)
    outlined_text(d, (W - 60, 50), money, f_money, (114, 204, 114, 255), w=5, anchor="ra")
    r = 26
    gap = 62
    x0 = W - 60 - r - 5 * gap
    y = 160
    for i in range(6):
        cx = x0 + i * gap
        on = i < stars
        pts = star_points(cx, y, r, r * 0.45)
        shadow = [(px + 3, py + 3) for px, py in pts]
        d.polygon(shadow, fill=(0, 0, 0, 160))
        if on:
            col = (255, 60, 60, 255) if (flash_red and i % 2 == 0) else (255, 255, 255, 255)
            if flash_red:
                col = (90, 150, 255, 255) if i % 2 else (255, 70, 70, 255)
            d.polygon(pts, fill=col, outline=(0, 0, 0, 255), width=3)
        else:
            d.polygon(pts, fill=(255, 255, 255, 55), outline=(0, 0, 0, 170), width=3)
    # heat bar under stars
    bx1, bx2, by = x0 - r, W - 60, 205
    d.rectangle([bx1, by, bx2, by + 10], fill=(0, 0, 0, 150))
    d.rectangle([bx1, by, bx1 + (bx2 - bx1) * heat, by + 10], fill=(255, 138, 31, 255))
    f_small = ImageFont.truetype(F_NARROW, 24)
    outlined_text(d, (bx1 - 12, by + 5), "HEAT", f_small, (255, 170, 80, 255), w=3, anchor="rm")

    # --- bottom left: rectangular minimap + health/armor bars
    mx, my, mw, mh = 50, H - 300, 380, 220
    mm = Image.new("RGBA", (mw, mh), (40, 52, 60, 235))
    md = ImageDraw.Draw(mm)
    md.rectangle([0, 0, mw, 60], fill=(48, 110, 150, 235))  # sea
    md.rectangle([0, 52, mw, 64], fill=(214, 200, 150, 235))  # beach
    for x in range(-40, mw, 70):  # grid streets
        md.line([(x, 64), (x + 60, mh)], fill=(150, 160, 168, 255), width=6)
    for yy in range(90, mh, 55):
        md.line([(0, yy), (mw, yy - 12)], fill=(150, 160, 168, 255), width=6)
    md.line([(mw * 0.55, 64), (mw * 0.40, mh)], fill=(190, 120, 220, 255), width=8)  # GPS route
    # police blips
    for (bx, by_, c) in [(70, 120, (255, 60, 60, 255)), (300, 170, (80, 140, 255, 255)),
                         (250, 90, (255, 60, 60, 255))]:
        md.ellipse([bx - 9, by_ - 9, bx + 9, by_ + 9], fill=c, outline=(255, 255, 255, 255), width=2)
    if stars:
        md.rectangle([0, 0, mw - 1, mh - 1], outline=(255, 60, 60, 255) if flash_red else (80, 140, 255, 255), width=6)
    # player arrow
    cx, cy = mw / 2, mh * 0.62
    md.polygon([(cx, cy - 18), (cx + 12, cy + 14), (cx, cy + 6), (cx - 12, cy + 14)],
               fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
    mask = Image.new("L", (mw, mh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, mw, mh], 14, fill=255)
    hud.paste(mm, (mx, my), mask)
    d.rounded_rectangle([mx, my, mx + mw, my + mh], 14, outline=(0, 0, 0, 200), width=3)
    # bars
    bw = (mw - 8) / 2
    byy = my + mh + 10
    d.rectangle([mx, byy, mx + bw, byy + 14], fill=(30, 70, 40, 220))
    d.rectangle([mx, byy, mx + bw * health, byy + 14], fill=(94, 190, 96, 255))
    d.rectangle([mx + bw + 8, byy, mx + mw, byy + 14], fill=(30, 50, 80, 220))
    d.rectangle([mx + bw + 8, byy, mx + bw + 8 + bw * armor, byy + 14], fill=(80, 150, 230, 255))

    # --- bottom centre: objective line with a coloured keyword
    if objective and not busted:
        f_obj = ImageFont.truetype(F_BOLD, 44)
        parts = [(objective[0], (255, 255, 255, 255)), (objective[1], (93, 160, 255, 255)),
                 (objective[2], (255, 255, 255, 255))]
        total = sum(d.textlength(t, font=f_obj) for t, _ in parts)
        x = (W - total) / 2
        for t, c in parts:
            outlined_text(d, (x, H - 110), t, f_obj, c, w=4)
            x += d.textlength(t, font=f_obj)

    if busted:
        band = Image.new("RGBA", (W, 230), (0, 0, 0, 150))
        hud.alpha_composite(band, (0, H // 2 - 115))
        f_b = ImageFont.truetype(F_IMPACT, 190)
        outlined_text(d, (W / 2, H / 2), "BUSTED", f_b, (226, 60, 60, 255), w=6, anchor="mm")

    img.alpha_composite(hud)
    return img.convert("RGB")


if __name__ == "__main__":
    bg, bg2, out1, out2 = sys.argv[1:5]
    draw_hud(Image.open(bg)).save(out1, quality=92)
    draw_hud(Image.open(bg2), stars=3, flash_red=False, money="$0", health=0.35, armor=0,
             heat=1.0, busted=True).save(out2, quality=92)
