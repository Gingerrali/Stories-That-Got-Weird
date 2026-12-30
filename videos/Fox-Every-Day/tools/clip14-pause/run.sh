#!/bin/zsh
# Клип 14 -> clips/clip14.mp4 (640x360, 24 к/с, 240 кадъра, 10.0 сек): оригиналът от Flow, мълчанието на дядо (hush14.py),
# Марта отблизо с въпроса (marta.py) и новият край (cut14.py)
set -e
D=${0:A:h}; FOX=${D:h:h}; PY=~/.stories-tools/venv/bin/python; T=$(mktemp -d)
FF=$($PY -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())"); S=$FOX/clips/sources; OUT=${1:-$FOX/clips/clip14.mp4}
load() { $FF -v error -i $1 -f rawvideo -pix_fmt rgb24 $T/$2.v; $FF -v error -i $1 -f f32le -ac 2 -ar 48000 $T/$2.a
  $PY -c "import numpy as np;np.save('$T/$2v.npy',np.fromfile('$T/$2.v',np.uint8).reshape(-1,360,640,3)[:240]);np.save('$T/$2a.npy',np.fromfile('$T/$2.a',np.float32).reshape(-1,2))"; }
load $S/marta-shop.mp4 s & load $S/marta-question.mp4 m & wait
$FF -v error -i $FOX/frames/clip14-c-marta.jpg -vf scale=1280:720:flags=lanczos -f rawvideo -pix_fmt rgb24 $T/plate.raw
$PY $D/hush14.py $T/sv.npy $T/sa.npy $T/hv.npy $T/ha.npy & $PY $D/marta.py $T/plate.raw $T/mv.npy $T/q.npy & wait
$PY $D/cut14.py $T/hv.npy $T/ha.npy $T/q.npy $T/ma.npy $T/r.npy $T/b.npy
$PY -c "import numpy as np;np.load('$T/r.npy').tofile('$T/r.raw');np.load('$T/b.npy').astype(np.float32).tofile('$T/b.raw')"
$FF -v error -y -f rawvideo -pix_fmt rgb24 -s 640x360 -r 24 -i $T/r.raw -f f32le -ac 2 -ar 48000 -i $T/b.raw -map 0:v -map 1:a -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -g 240 -c:a aac -b:a 192k -ar 48000 -ac 2 -t 10 $OUT
rm -rf $T
