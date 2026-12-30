"""Клип 26: звукът си остава този от Flow, на същите секунди. Само двете реплики на дъщерята минават през телефонния филтър.
   python clip26_4_sound.py <звук.wav>"""
import subprocess,sys,numpy as np,imageio_ffmpeg
from pathlib import Path
from scipy.signal import butter,sosfiltfilt
from scipy.io import wavfile
FF=imageio_ffmpeg.get_ffmpeg_exe(); SR=48000; N=SR*10; HERE=Path(__file__).resolve().parents[2]
w=np.frombuffer(subprocess.run([FF,'-v','error','-i',str(HERE/'clips/sources/family-news.mp4'),'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float).reshape(-1,2)
w=np.pad(w,((0,max(0,N-len(w))),(0,0)))[:N]; out=w.copy()
def rms(x):
    f=x[:len(x)//960*960].reshape(-1,960); e=np.sqrt((f*f).mean(1)); return np.sqrt((e[e>e.max()*.2]**2).mean())
for a,b in ((1.18,2.72),(6.86,8.02)):
    i,j=int(a*SR),int(b*SR); x=w[i:j].mean(1); y=sosfiltfilt(butter(4,[380,3200],'band',fs=SR,output='sos'),x); r=rms(x)
    y=np.tanh(y/rms(y)*10**(-17/20)*5)/5; y*=r/rms(y)*.92; f=np.clip(np.minimum(np.arange(j-i),np.arange(j-i)[::-1])/(SR*.03),0,1)[:,None]
    out[i:j]=w[i:j]*(1-f)+y[:,None]*f; print('дъщерята',a,'-',b,'ниво',round(20*np.log10(r),1),'dB')
assert abs(out).max()<1,abs(out).max(); wavfile.write(sys.argv[1],SR,(out*32767).round().astype(np.int16)); print('пик',abs(out).max().round(2))
