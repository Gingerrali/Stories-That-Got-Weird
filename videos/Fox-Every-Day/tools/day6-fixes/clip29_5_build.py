"""Клип 29: слага O.npy върху клипа от Flow (само пипнатите пиксели) и звука. FOX_WORK=<папка> python clip29_5_build.py"""
import os,subprocess,sys,numpy as np,imageio_ffmpeg
from pathlib import Path
FF=imageio_ffmpeg.get_ffmpeg_exe(); W=os.environ['FOX_WORK'].rstrip('/')+'/'; H=Path(__file__).resolve().parents[2]; SRC=str(H/'clips/sources/no-animals.mp4')
assert np.load(W+'O.npy',mmap_mode='r').shape==(240,360,640,3)
subprocess.run([sys.executable,str(H/'tools/day4-fixes/enc_delta.py'),SRC,W+'O.npy',W+'pic.mp4'],check=True)
subprocess.run([sys.executable,str(H/'tools/day6-fixes/clip29_4_sound.py'),W+'s.wav'],check=True)
subprocess.run([FF,'-v','error','-y','-i',W+'pic.mp4','-i',W+'s.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t','10','-movflags','+faststart',str(H/'clips/clip29.mp4')],check=True); print('clips/clip29.mp4 е готов')
