import json, os, sys
from PIL import Image, ImageDraw
units = json.load(open("units.json"))
lo, hi, per = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
os.makedirs("strips", exist_ok=True)
W, H = 400, 225
sel = [u for u in units if lo <= u["i"] <= hi]
for si in range(0, len(sel), per):
    chunk = sel[si:si+per]
    sheet = Image.new("RGB", (W*4, (H+22)*len(chunk)), "black")
    d = ImageDraw.Draw(sheet)
    for r, u in enumerate(chunk):
        y = r*(H+22)
        d.text((4, y+4), f'#{u["i"]} {u["start"]:.1f}-{u["end"]:.1f}: {u["text"]}', fill="yellow")
        dur = u["end"] - u["start"]
        for c in range(4):
            t = u["start"] + dur*(c+0.5)/4
            n = int(t*4)+1
            f = f"f4/f_{n:05d}.jpg"
            if os.path.exists(f):
                sheet.paste(Image.open(f).resize((W, H)), (c*W, y+22))
    sheet.save(f"strips/s_{lo:03d}_{si//per:02d}.jpg", quality=78)
print("ok")
