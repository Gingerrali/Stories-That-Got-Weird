"""Звукът на леглото: тишината на стаята от клипа с вратата, леко пращене на огъня и две меки потупвания. clip27_sound.py <папка>"""
import sys,subprocess,numpy as np,imageio_ffmpeg
from scipy.signal import butter,sosfilt
FF=imageio_ffmpeg.get_ffmpeg_exe(); O=sys.argv[1].rstrip('/')+'/'; R=48000; T=3.5; n=int(T*R)
a=np.frombuffer(subprocess.run([FF,'-v','error','-i','dropped/old-clip27-guest-room/video/door-wake-up.mp4','-vn','-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
s=a[int(.08*R):int(1.08*R)]; f=int(.15*R); w=np.sqrt(np.linspace(0,1,f))[:,None]; out=s.copy()
while len(out)<n: out=np.r_[out[:-f],out[-f:]*w[::-1]+s[:f]*w,s[f:]]
out=out[:n].copy()*1.6; g=np.random.default_rng(27); bp=lambda x,l,h:sosfilt(butter(2,[l,h],'band',fs=R,output='sos'),x)
def add(t,x): i=int(t*R); m=min(len(x),n-i); out[i:i+m]+=x[:m,None]
for t,v in ((1.49,.16),(2.02,.13)):                     # ръката върху завивката
    e=np.arange(int(.16*R))/R; x=bp(g.normal(size=len(e)),120,850); add(t,v*x/np.abs(x).max()*np.minimum(e/.004,1)*np.exp(-e/.032))
for t in g.uniform(.05,3.4,9):                            # огънят
    e=np.arange(int(.02*R))/R; x=bp(g.normal(size=len(e)),900,4200); add(t,g.uniform(.008,.022)*x/np.abs(x).max()*np.exp(-e/.0035))
subprocess.run([FF,'-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-',O+'bed.wav'],input=out.astype(np.float32).tobytes(),check=True)
