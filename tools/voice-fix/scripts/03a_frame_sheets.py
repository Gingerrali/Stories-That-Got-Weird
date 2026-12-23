import sys, glob, os
from PIL import Image, ImageDraw
d, out, step, per = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
files = sorted(glob.glob(os.path.join(d, "f_*.jpg")))[::step]
cols = 6
os.makedirs(out, exist_ok=True)
for si in range(0, len(files), per):
    chunk = files[si:si+per]
    w, h = Image.open(chunk[0]).size
    rows = (len(chunk)+cols-1)//cols
    sheet = Image.new("RGB", (cols*w, rows*h), "black")
    dr = ImageDraw.Draw(sheet)
    for i, f in enumerate(chunk):
        t = int(os.path.basename(f)[2:6]) - 1
        x, y = (i % cols)*w, (i//cols)*h
        sheet.paste(Image.open(f), (x, y))
        dr.rectangle([x, y, x+70, y+22], fill="black")
        dr.text((x+4, y+4), f"{t//60}:{t%60:02d}", fill="yellow")
    sheet.save(os.path.join(out, f"sheet_{si//per:02d}.jpg"), quality=80)
print("done")
