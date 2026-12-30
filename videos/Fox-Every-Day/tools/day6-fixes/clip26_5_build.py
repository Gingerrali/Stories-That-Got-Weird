"""Клип 26: сглобява O1+O2 върху клипа от Flow (само пипнатите пиксели) и слага звука. FOX_WORK=<папка> python clip26_5_build.py"""
import os,subprocess,sys,numpy as np,imageio_ffmpeg
from pathlib import Path
FF=imageio_ffmpeg.get_ffmpeg_exe(); W=os.environ['FOX_WORK'].rstrip('/')+'/'; H=Path(__file__).resolve().parents[2]; SRC=str(H/'clips/sources/family-news.mp4')
O=np.concatenate([np.load(W+'O1.npy'),np.load(W+'O2.npy')]); assert len(O)==240,len(O); np.save(W+'O.npy',O)
subprocess.run([sys.executable,str(H/'tools/day4-fixes/enc_delta.py'),SRC,W+'O.npy',W+'pic.mp4'],check=True)
subprocess.run([sys.executable,str(H/'tools/day6-fixes/clip26_4_sound.py'),W+'s.wav'],check=True)
subprocess.run([FF,'-v','error','-y','-i',W+'pic.mp4','-i',W+'s.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t','10','-movflags','+faststart',str(H/'clips/clip26.mp4')],check=True); print('clips/clip26.mp4 е готов')
