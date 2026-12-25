# -*- coding: utf-8 -*-
"""Сглобява клипове 1-5 (ден 1) в един файл: 50 сек, 1200 кадъра, 640x360, 24 кадъра в секунда.

Пускане: ~/.stories-tools/venv/bin/python assemble_day1.py <работна папка> <изход.mp4>
Източниците са в clips/sources/, двете части на телефона са в fixes/. Оригиналите не се променят.
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
HERE = Path(__file__).resolve().parent.parent
S, FX, T = HERE / 'clips/sources', HERE / 'fixes', HERE / 'tools'
TMP, OUT = Path(sys.argv[1]), Path(sys.argv[2])
TMP.mkdir(parents=True, exist_ok=True)
PY = sys.executable


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def ff(*a):
    run(FF, '-y', '-v', 'error', *a)


FMT = 'scale=640:360:flags=lanczos,setsar=1,format=yuv420p'
END = 'fps=24,tpad=stop=8:stop_mode=clone,trim=end_frame=240,setpts=N/24/TB'
ENC = ['-c:v', 'ffv1', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2']


def cut(i, a, b):
    """Кадри a..b-1 от вход i."""
    return f"[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,{FMT}"


def snd(i, a, b, extra=''):
    """Звук от секунда a до b, с меки краища, за да не пука на снаждането."""
    d = b - a
    return f"[{i}:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo{extra},afade=t=in:d=0.02,afade=t=out:st={d - .02:.4f}:d=0.02"


def c1():
    ff('-i', S / 'lantern.mp4', '-filter_complex', f"{cut(0, 0, 240)},{END}[v];{snd(0, 0, 10)},apad,atrim=0:10[a]", '-map', '[v]', '-map', '[a]', *ENC, TMP / 'c1.mkv')


def c2():  # новата игра 0-6.5 сек + бабата на вратата 6.5-10 без нос
    run(PY, T / 'remove_nose_clip2.py', S / 'door.mp4', TMP / 'door-fixed.mkv')
    ff('-i', S / 'hide-new.mp4', '-i', TMP / 'door-fixed.mkv', '-i', S / 'door.mp4', '-filter_complex',
       f"{cut(0, 0, 156)}[x];[1:v]setpts=PTS-STARTPTS,{FMT}[y];[x][y]concat=n=2:v=1:a=0,{END}[v];"
       f"{snd(0, 0, 6.5)}[p];{snd(2, 6.5, 10)}[q];[p][q]concat=n=2:v=0:a=1,apad,atrim=0:10[a]", '-map', '[v]', '-map', '[a]', *ENC, TMP / 'c2.mkv')


def c3():  # пейката до 5.125 сек + бабата с пантофките
    ff('-i', S / 'bench.mp4', '-i', S / 'granny.mp4', '-filter_complex',
       f"{cut(0, 0, 123)}[x];{cut(1, 0, 117)}[y];[x][y]concat=n=2:v=1:a=0,{END}[v];"
       f"{snd(0, 0, 5.125)}[p];{snd(1, 0, 4.875)},volume=1.45[q];[p][q]concat=n=2:v=0:a=1,apad,atrim=0:10[a]", '-map', '[v]', '-map', '[a]', *ENC, TMP / 'c3.mkv')


def c4():  # пантофките: 97 кадъра, забавени до 128, + новият дядо от кадър 32
    run(PY, T / 'fix_slippers_clip4.py', S / 'slip-new.mp4', TMP / 'slip-fixed.mkv')
    k = 127 / 96  # последният кадър от старата част пада точно на последното място
    ff('-i', S / 'slip-old.mp4', '-i', TMP / 'slip-fixed.mkv', '-i', S / 'slip-new.mp4', '-filter_complex',
       f"[0:v]trim=start_frame=0:end_frame=97,setpts=(PTS-STARTPTS)*{k:.6f},{FMT},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none,"
       f"tpad=stop=10:stop_mode=clone,trim=end_frame=128,setpts=N/24/TB[x];[1:v]setpts=PTS-STARTPTS,{FMT}[y];[x][y]concat=n=2:v=1:a=0,{END}[v];"
       f"[0:a]atrim=0:{97 / 24:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,atempo={97 / 128:.6f},apad,atrim=0:{128 / 24:.4f},"
       f"afade=t=in:d=0.02,afade=t=out:st={128 / 24 - .02:.4f}:d=0.02[p];{snd(2, 32 / 24, 6)},volume=1.15[q];[p][q]concat=n=2:v=0:a=1,apad,atrim=0:10[a]",
       '-map', '[v]', '-map', '[a]', *ENC, TMP / 'c4.mkv')


def c5():  # телефонът: ново начало, внукът от сутрешния клип, нов край; звукът е целият от сутрешния клип
    ff('-i', S / 'phone-old.mp4', '-i', FX / 'clip5-start.mp4', '-i', FX / 'clip5-end.mp4', '-filter_complex',
       f"[1:v]setpts=PTS-STARTPTS,{FMT}[x];{cut(0, 80, 150)}[y];[2:v]setpts=PTS-STARTPTS,{FMT}[z];[x][y][z]concat=n=3:v=1:a=0,{END}[v];"
       f"{snd(0, 0, 10)},apad,atrim=0:10[a]", '-map', '[v]', '-map', '[a]', *ENC, TMP / 'c5.mkv')


with ThreadPoolExecutor(3) as p:
    for r in [p.submit(f) for f in (c1, c2, c3, c4, c5)]:
        r.result()
ins = sum((['-i', TMP / f'c{i}.mkv'] for i in range(1, 6)), [])
ff(*ins, '-filter_complex', ''.join(f'[{i}:v][{i}:a]' for i in range(5)) + 'concat=n=5:v=1:a=1[v][a]', '-map', '[v]', '-map', '[a]', '-r', '24', '-c:v', 'libx264',
   '-crf', '14', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-force_key_frames', 'expr:gte(t,n_forced*10)', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT)
print('готово', OUT, OUT.stat().st_size)
