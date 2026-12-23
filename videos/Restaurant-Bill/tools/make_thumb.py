"""YouTube thumbnail 1280x720 from a clip frame: big price, short hook line, red circle on the bill."""
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

src, out = sys.argv[1], sys.argv[2]
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
img = Image.open(src).convert("RGB").resize((1280, 720), Image.LANCZOS)
img = ImageEnhance.Contrast(img).enhance(1.12)
img = ImageEnhance.Color(img).enhance(1.15).convert("RGBA")
shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
d = ImageDraw.Draw(shade)
for y in range(430, 720):  # dark gradient for the text
    d.line([(0, y), (1280, y)], fill=(0, 0, 0, int(215 * (y - 430) / 290)))
img = Image.alpha_composite(img, shade)
d = ImageDraw.Draw(img)
d.ellipse([385, 285, 600, 495], outline=(235, 30, 30), width=11)  # the bill in Mila's hands
big = ImageFont.truetype(FONT, 150)
small = ImageFont.truetype(FONT, 62)
d.text((640, 545), "$48.50?!", font=big, fill=(255, 211, 77), anchor="mm", stroke_width=12, stroke_fill=(0, 0, 0))
d.text((640, 660), "FOR A ROBBERY", font=small, fill=(255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
img.convert("RGB").save(out, quality=93)
print(out)
