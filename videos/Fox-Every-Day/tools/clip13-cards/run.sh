#!/bin/zsh
# Клип 13: оригиналът от Flow + поправената карта -> clips/clip13.mp4 (640x360, 24 к/с, 240 кадъра, 10.0 сек)
set -e
D=${0:A:h}; FOX=${D:h:h}; PY=~/.stories-tools/venv/bin/python; T=$(mktemp -d)
FF=$($PY -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())"); SRC=$FOX/clips/sources/three-evenings.mp4; OUT=${1:-$FOX/clips/clip13.mp4}
$FF -v error -i $SRC -frames:v 240 -f rawvideo -pix_fmt rgb24 $T/v.raw
$PY -c "import numpy as np;np.save('$T/v.npy',np.fromfile('$T/v.raw',np.uint8).reshape(-1,360,640,3))"
$PY $D/card13.py $T/v.npy $T/r.npy
$PY -c "import numpy as np;np.load('$T/r.npy').tofile('$T/r.raw')"
$FF -v error -y -f rawvideo -pix_fmt rgb24 -s 640x360 -r 24 -i $T/r.raw -i $SRC -map 0:v -map 1:a -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -g 240 -c:a aac -b:a 192k -ar 48000 -ac 2 -t 10 $OUT
rm -rf $T
