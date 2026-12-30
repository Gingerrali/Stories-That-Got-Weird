#!/bin/bash
# Клип 15 „През стъклото“: трите одобрени кадъра се раздвижват тук (0 кредита), гласът на Марта и улицата са от записа на Flow.
# Пуска се от videos/Fox-Every-Day:  bash tools/clip15-glass/run.sh <временна папка>   ->  clips/clip15.mp4
set -e
T="$1"; PY=~/.stories-tools/venv/bin/python; D=tools/clip15-glass; mkdir -p "$T"
FF=$($PY -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())")
aud() { "$FF" -v error -y -i "$1" -f f32le -ac 2 -ar 48000 "$T/$2.f32"; $PY -c "import numpy as np,sys;np.save(sys.argv[1]+'.npy',np.fromfile(sys.argv[1]+'.f32',np.float32).reshape(-1,2))" "$T/$2"; }
(aud clips/sources/through-glass.mp4 flow; aud clips/clip14.mp4 c14; $PY $D/sound15.py "$T/flow.npy" "$T/c14.npy" "$T/snd.npy") &
$PY $D/move15.py "$T/v.npy"; wait
$PY -c "import numpy as np,sys;np.load(sys.argv[1]+'/v.npy').tofile(sys.argv[1]+'/v.rgb');np.load(sys.argv[1]+'/snd.npy').astype(np.float32).tofile(sys.argv[1]+'/a.f32')" "$T"
"$FF" -v error -y -f rawvideo -pix_fmt rgb24 -s 640x360 -r 24 -i "$T/v.rgb" -f f32le -ar 48000 -ac 2 -i "$T/a.f32" -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -g 240 -c:a aac -b:a 192k -ar 48000 -ac 2 -t 10 clips/clip15.mp4
