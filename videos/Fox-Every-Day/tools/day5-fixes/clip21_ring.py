"""Клип 21: първите 3.75 сек са дядо с телефона (animate_phone.py busy), после видеото от Flow. Сигналът „свободно“ се прави тук.
   python clip21_ring.py <clip21.mp4 с настройките на филма> <open.npy: 90 кадъра 640x360> <изход.mp4>"""
import subprocess,sys,numpy as np,imageio_ffmpeg
from scipy.signal import butter,sosfilt
FF=imageio_ffmpeg.get_ffmpeg_exe(); src,op,out=sys.argv[1:4]; CUT=90; sr=48000; fr=2000
V=np.frombuffer(subprocess.run([FF,'-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,360,640,3)
A=np.frombuffer(subprocess.run([FF,'-v','error','-i',src,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)[:480000].copy()
O=np.concatenate([np.load(op),V[CUT:240]]); n=CUT*fr; t=np.arange(n)/sr; env=np.zeros(n)
for a,b in ((.10,1.30),(2.05,3.30)):   # две дълги позвънявания, никой не вдига
    env=np.maximum(env,np.clip((t-a)/.02,0,1)*np.clip((b-t)/.05,0,1))
x=(np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t)+.12*np.sin(2*np.pi*1360*t))*env
x=sosfilt(butter(2,(350,2600),'bandpass',fs=sr,output='sos'),x)                       # малката слушалка
d=int(.013*sr); y=x.copy(); y[d:]+=.22*x[:-d]; d=int(.037*sr); y[d:]+=.10*x[:-d]     # малко стая
y*=10**(-25/20)/np.sqrt((y[env>.9]**2).mean())
c=int(3.62*sr); k=int(.030*sr); r=np.random.default_rng(1)                              # тихо щракване: затваря
for q,g in ((0,1),(int(.055*sr),.6)): y[c+q:c+q+k]+=g*.05*r.normal(size=k)*np.exp(-np.arange(k)/(.004*sr))
A[:n]+=y[:,None].astype(np.float32); print('пик',abs(A).max().round(3),'сигнал dB',20*np.log10(np.sqrt((A[int(.3*sr):int(1.2*sr)]**2).mean())).round(1))
A.astype(np.float32).tofile(out+'.f32')
subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','24','-i','-','-f','f32le','-ar',str(sr),'-ac','2','-i',out+'.f32','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p','-g','240','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t','10',out],input=O.tobytes(),check=True)
import os; os.remove(out+'.f32'); print(O.shape)
