#!/bin/zsh
# Поправките от 25.12.2026 в клипове 8, 9 и 10, без кредити:
#   8: без ръба на китките (изглеждаше като ръкавици)        c8.py, wrist.py
#   9: старият клип (не се ползва от 27.12.2026; новият се прави с run9.sh)   c9.py, quad.py, food9.py, story9.py
#   10: лисицата се промушва ЗАД дядо, под ръката му на вратата (27.12.2026)   behind10.py
#       (старата поправка от 25.12.2026, в която минаваше наполовина пред него, е fox10.py и вече не се ползва)
# Пуска се в тази папка:  ./run.sh <клип 8 преди поправката> <клип 10 преди поправката> <нова папка за резултата>
#   клип 8: git show aa723d2:videos/Fox-Every-Day/clips/clip8.mp4 > clip8-old.mp4 ; клип 10: ../clip10-slippers/run.sh
set -e; D=${0:A:h}; P=~/.stories-tools/venv/bin/python; O8=${1:A}; O10=${2:A}; OUT=${3:A}; mkdir -p $OUT; cd $OUT; export PYTHONPATH=$D PYTHONDONTWRITEBYTECODE=1
FF=$($P -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"); S9=$D/../../clips/sources/window-story.mp4
cp $O8 clip8-old.mp4; $P -c "from h import *; np.save('V9.npy',load('$S9')); np.save('V10.npy',load('$O10'))"
wav() { $FF -v error -y -i $1 -vn -ac 2 -ar 48000 -c:a pcm_f32le $2; }
wav clip8-old.mp4 a8.wav; wav $O10 a10.wav
( $P $D/behind10.py; $P $D/enc.py R.npy a10.wav clip10.mp4 ) & J=$!
$P $D/c8.py; $P $D/enc.py R8.npy a8.wav clip8.mp4
$P $D/c9.py; $P $D/food9.py; $P $D/story9.py $D/../../Fox-FULL.mp4 $S9 a9.wav; $P $D/enc.py R9f.npy a9.wav clip9.mp4
wait $J
rm -f V9.npy V10.npy R8.npy R9.npy R9f.npy R.npy; echo готово: $OUT
