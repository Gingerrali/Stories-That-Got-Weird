#!/bin/zsh
# Пантофките, клип 10: без третата пантофка, втората си стои на мястото. Около 40 сек, 0 кредита.
# Пускане: ./run.sh <оригиналът от Flow.mp4> <работна папка извън репото> <изход.mp4>
set -e
cd "${0:a:h}"; export CLIP10_WORK="$2"; mkdir -p "$2"
P=~/.stories-tools/venv/bin/python
FF=$($P -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
$P - "$1" <<'PY'
import os,subprocess,sys,imageio_ffmpeg,numpy as np
r=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',sys.argv[1],'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout
np.save(os.environ['CLIP10_WORK']+'/V.npy',np.frombuffer(r,np.uint8).reshape(-1,360,640,3)[:240])
PY
$P track3.py   # движението на двете пантофки и на рогозката
$P plate3.py   # чиста рогозка под дясната пантофка (плетката идва огледално от чистата ѝ страна)
$P track4.py   # чистата рогозка към всеки кадър
$P fix2.py     # сглобява кадрите в fix.mkv
$FF -v error -y -i "$2/fix.mkv" -i "$1" -map 0:v -map 1:a -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -g 240 -r 24 -c:a aac -b:a 192k -ar 48000 -ac 2 -t 10 "$3"
rm -rf __pycache__
