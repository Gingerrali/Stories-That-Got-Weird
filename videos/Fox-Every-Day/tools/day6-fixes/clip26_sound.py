"""Клип 26: звукът на разговора. Гласовете са от Flow (clips/sources/family-news.mp4) и тембърът им не се пипа; дъщерята минава през телефонния филтър.
   python clip26_sound.py <цял звук.wav> <устата.npy>
   Устата: 240 числа (по едно на кадър) само от репликите на дядо. Когато говори дъщерята и след 5.1 сек е 0."""
import subprocess,sys,numpy as np,imageio_ffmpeg
from pathlib import Path
from scipy.signal import butter,sosfiltfilt
from scipy.io import wavfile
FF=imageio_ffmpeg.get_ffmpeg_exe(); SR=48000; N=SR*10; HERE=Path(__file__).resolve().parents[2]; rng=np.random.default_rng(26)
w=np.frombuffer(subprocess.run([FF,'-v','error','-i',str(HERE/'clips/sources/family-news.mp4'),'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def take(a,b):
    x=w[int(a*SR):int(b*SR)].copy(); f=np.linspace(0,1,480); x[:480]*=f; x[-480:]*=f[::-1]; return x
def level(x,db):
    f=x[:len(x)//960*960].reshape(-1,960); e=np.sqrt((f*f).mean(1)); return x*10**(db/20)/np.sqrt((e[e>e.max()*.2]**2).mean())
soft=lambda x,k=.6,r=.3: np.where(abs(x)>k,np.sign(x)*(k+r*np.tanh((abs(x)-k)/r)),x)
def phone(x):
    y=sosfiltfilt(butter(4,[380,3200],'band',fs=SR,output='sos'),x); return level(np.tanh(level(y,-17)*5)/5,-15.5)
# (от, до) във Flow -> място в клипа; времената са от одобрения план
LINES=[('d',1.22,2.66,.50),('g',3.62,4.50,2.90),('g',5.20,6.14,4.20),('d',6.92,7.95,5.60)]
D,G=np.zeros(N),np.zeros(N)
for who,a,b,at in LINES:
    x=take(a,b); x=phone(x) if who=='d' else soft(level(x,-13)); i=int(at*SR); (D if who=='d' else G)[i:i+len(x)]+=x; print(who,at,'-',round(at+len(x)/SR,2))
q=w[int(2.75*SR):int(3.55*SR)]; W=4096; win=np.hanning(W)      # тишината на същата стая, без повторения
mag=np.sqrt(np.mean([abs(np.fft.rfft(q[i:i+W]*win))**2 for i in range(0,len(q)-W,W//2)],0)); room=np.zeros(N+2*W)
for i in range(0,N+W,W//2): room[i:i+W]+=np.fft.irfft(mag*np.exp(2j*np.pi*rng.random(len(mag))))*win
room=room[W:W+N]; room*=10**(-48/20)/np.sqrt((room**2).mean())
mix=D+G+room; fade=np.clip(np.arange(N)/(SR*.02),0,1); mix*=fade*fade[::-1]; assert abs(mix).max()<.98,abs(mix).max()
wavfile.write(sys.argv[1],SR,np.repeat((mix*32767).round().astype(np.int16)[:,None],2,1))
e=np.array([np.sqrt((G[max(0,i*2000-600):i*2000+2600]**2).mean()) for i in range(240)]); e=np.clip(e/np.percentile(e[e>e.max()*.06],85),0,1.15)**.75
T=np.convolve(np.pad(e,1),[.22,.56,.22],'valid')*.9; T[T<.06]=0; np.save(sys.argv[2],T)
k=np.where(T>0)[0]; print('устата се движи в кадри',[(int(g[0]),int(g[-1])) for g in np.split(k,np.where(np.diff(k)>1)[0]+1)],'пик',abs(mix).max().round(2))
