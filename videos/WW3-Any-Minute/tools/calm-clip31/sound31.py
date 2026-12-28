"""Звукът на клип 31: духането (от 8.75 с) се сменя с тихия шум на банята от 8.25-8.70 с."""
from lib import *
import sys
src,dst=sys.argv[1:3]; sr=48000
a=np.frombuffer(subprocess.run([FF,'-v','error','-i',src,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
t0,t1=int(8.27*sr),int(8.69*sr); q=a[t0:t1]; x=int(.08*sr); f=np.sin(np.linspace(0,np.pi/2,x))[:,None]
seg=q.copy()
while len(seg)<len(a)-t1+2*x: seg=np.concatenate([seg[:-x],seg[-x:]*f[::-1]+(q if (len(seg)//len(q))%2 else q[::-1])[:x]*f,(q if (len(seg)//len(q))%2 else q[::-1])[x:]])
s0=int(8.60*sr); n=len(a)-s0; a[s0:s0+x]=a[s0:s0+x]*f[::-1]+seg[:x]*f; a[s0+x:]=seg[x:n]
subprocess.run([FF,'-y','-v','error','-f','f32le','-ac','2','-ar',str(sr),'-i','-','-c:a','pcm_s16le',dst],input=a.tobytes())
m=a.mean(1); print('сила по 0.1 с след 8.0:',[round(20*np.log10(np.sqrt((m[i:i+4800]**2).mean())+1e-7)) for i in range(8*sr,len(m)-4800,4800)])
