"""Клип 9: дядо се чува още от първата секунда. Репликите са неговите от клипове 1 и 2 (гласът от Flow), приглушени като през стъкло; колкото по-близо е камерата, толкова по-ясно се чуват."""
import subprocess,sys,numpy as np,scipy.signal as ss,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); SR=48000
def rd(p,s=None,d=None,af=None):
    c=[FF,'-v','error']+(['-ss',str(s)] if s is not None else [])+['-i',str(p)]+(['-t',str(d)] if d else [])+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
#        от филма   начало в клип 9, нова дължина, срязване на високите, сила (dB)
L=[(1.47,2.30,0.04,.86,2300,-19.),(2.76,3.56,1.62,.80,2600,-18.),(11.36,12.60,2.62,1.42,3000,-17.),(14.95,16.12,4.40,1.05,4200,-15.5)]
def story(film,clip):
    x=rd(clip)[:10*SR]; x=np.pad(x,((0,10*SR-len(x)),(0,0))); rng=np.random.default_rng(4); ir=rng.standard_normal((int(.22*SR),2))*np.exp(-np.arange(int(.22*SR))/SR/.05)[:,None]; ir/=np.sqrt((ir**2).sum(0))
    for a,b,t,d,fc,db in L:
        v=rd(film,a,b-a,f'atempo={(b-a)/d:.4f}').mean(1); v=ss.sosfiltfilt(ss.butter(2,120,'high',fs=SR,output='sos'),v); v=ss.sosfiltfilt(ss.butter(1,fc,'low',fs=SR,output='sos'),v)
        n=int(.02*SR); w=np.ones(len(v)); w[:n]=np.linspace(0,1,n); w[-2*n:]=np.linspace(1,0,2*n); v=v*w; e=np.sqrt(nd_(v)); v*=10**(db/20)/np.sqrt((v[e>.25*e.max()]**2).mean())
        o=np.stack([v,v],1); o=np.pad(o,((0,len(ir)),(0,0))); o=o+.16*np.stack([ss.fftconvolve(o[:,k],ir[:,k])[:len(o)] for k in (0,1)],1); i=int(t*SR); x[i:i+len(o)]+=o[:len(x)-i]
    return np.clip(x,-.98,.98).astype(np.float32)
def nd_(v):
    k=int(.03*SR); return np.convolve(v**2,np.ones(k)/k,'same')
if __name__=='__main__':
    import scipy.io.wavfile as wf; wf.write(sys.argv[3],SR,story(sys.argv[1],sys.argv[2]))
