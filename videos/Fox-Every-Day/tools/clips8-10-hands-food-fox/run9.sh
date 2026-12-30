#!/bin/zsh
# Новият клип 9 (27.12.2026): маха ръба на китките без кредити.  ./run9.sh <нова папка за резултата>
set -e; D=${0:A:h}; P=~/.stories-tools/venv/bin/python; OUT=${1:A}; mkdir -p $OUT; cd $OUT; export PYTHONPATH=$D PYTHONDONTWRITEBYTECODE=1
FF=$($P -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"); SRC=$D/../../clips/sources/dinner-story.mp4
$P -c "from h import *; np.save('V.npy',load('$SRC'))"; $FF -v error -y -i $SRC -vn -ac 2 -ar 48000 -c:a pcm_f32le a9.wav
$P $D/n9.py; $P $D/enc.py R.npy a9.wav clip9.mp4; rm -f V.npy R.npy a9.wav; echo готово: $OUT/clip9.mp4
