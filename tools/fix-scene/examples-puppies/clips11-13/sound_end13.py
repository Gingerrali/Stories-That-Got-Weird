"""Клип 13: от 9,2 сек нататък звукът е тишината от същия клип (8,78-9,18 сек), без излишните думи. python sound_end13.py <клип> <изход.wav>"""
import sys,subprocess,numpy as np,imageio_ffmpeg
from scipy.io import wavfile
FF=imageio_ffmpeg.get_ffmpeg_exe(); a=np.frombuffer(subprocess.run([FF,'-v','error','-i',sys.argv[1],'-vn','-ac','2','-ar','48000','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).reshape(-1,2).astype(float)
s=int(9.18*48000); q=a[int(8.78*48000):int(9.17*48000)]; n=len(a)-s; f=960; L=len(q)-f; out=np.zeros((n+len(q)*2,2)); w=np.ones(len(q)); w[:f]=np.sin(np.linspace(0,np.pi/2,f)); w[-f:]=np.cos(np.linspace(0,np.pi/2,f))
for i,k in enumerate(range(0,n+L,L)):
    if k+len(q)<=len(out): out[k:k+len(q)]+=(q if i%2==0 else q[::-1])*w[:,None]
r=np.linspace(0,1,f)[:,None]; b=a.copy(); b[s:]=out[f:f+n]; b[s-f:s]=a[s-f:s]*(1-r)+out[:f][::1]*r; wavfile.write(sys.argv[2],48000,np.clip(np.rint(b),-32768,32767).astype(np.int16)); print('ok',len(a)/48000)
