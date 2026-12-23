import json, subprocess, os, sys
from PIL import Image, ImageDraw
units = json.load(open("units.json"))
ids = [int(x) for x in sys.argv[2].split(",")]
V = sys.argv[1]
for i in ids:
    u = units[i]
    imgs = []
    for k in range(5):
        t = u["start"] + (u["end"]-u["start"])*(k+0.5)/5
        out = f"zoom/tmp_{i}_{k}.jpg"
        subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-ss",f"{t:.2f}","-i",V,"-frames:v","1","-vf","scale=800:-2",out])
        imgs.append(Image.open(out))
    w, h = imgs[0].size
    sheet = Image.new("RGB", (w*3, h*2+24), "black")
    d = ImageDraw.Draw(sheet)
    d.text((6, 6), f'#{i} {u["start"]}-{u["end"]}: {u["text"]}', fill="yellow")
    for k, im in enumerate(imgs):
        sheet.paste(im, ((k%3)*w, 24+(k//3)*h))
    sheet = sheet.resize((sheet.width*2//3, sheet.height*2//3))
    sheet.save(f"zoom/z_{i:03d}.jpg", quality=80)
    for k in range(5): os.remove(f"zoom/tmp_{i}_{k}.jpg")
print("ok")
