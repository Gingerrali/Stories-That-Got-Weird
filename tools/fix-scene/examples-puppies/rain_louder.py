"""Puppies, клипове 1 и 2: по-силен дъжд, направен от самия дъжд на клиповете. Репликите и скимтенето не се пипат. 0 кредита.
python rain_louder.py <клип1.mp4> <клип2.mp4> <изход1.wav> <изход2.wav>"""
import sys,subprocess,wave,numpy as np,imageio_ffmpeg
from scipy.ndimage import gaussian_filter1d
from scipy.signal import butter,sosfiltfilt
ff=imageio_ffmpeg.get_ffmpeg_exe(); SR=48000
def au(p): return np.frombuffer(subprocess.run([ff,'-v','error','-i',p,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
A=[au(p) for p in sys.argv[1:3]]; rms=lambda x:np.sqrt(np.mean(x**2)+1e-12)
CLEAN=[(0,.05,.95),(0,2.3,2.6),(0,5.02,5.7),(1,.05,.95),(1,1.8,4.1),(1,5.85,6.5)]                       # само дъжд
rng=np.random.default_rng(7); G=int(.55*SR); H=G//2; n=sum(map(len,A)); bed=np.zeros((n+2*G,2)); w=np.sin(np.pi*(np.arange(G)+.5)/G)[:,None]
pool=[]
for k,s,e in CLEAN:
    x=A[k][int(s*SR):int(e*SR)]
    for a in range(0,len(x)-G,int(.03*SR)):
        g=x[a:a+G]; r=rms(g)
        if np.abs(g).max()<r*9: pool.append(g/r)                                                            # без отделно тупване
print('парчета дъжд',len(pool))
last=-99
for i in range(0,n+G,H):
    k=int(rng.integers(len(pool)))
    while abs(k-last)<8: k=int(rng.integers(len(pool)))
    last=k; g=pool[k][:, ::(1 if rng.random()<.5 else -1)]; bed[i:i+G]+=(g*w)[:len(bed)-i]
bed=bed[H:H+n]; bed=sosfiltfilt(butter(2,70,'high',fs=SR,output='sos'),bed,axis=0); bed/=rms(bed)
SP=[(2.3,4.75),(5.8,8.12)],[(4.55,5.7),(6.55,7.2),(7.8,9.65)]                                              # реплики
OPEN,UNDER=-26.5,-31.0
off=0; env=np.full(n,OPEN)
for a,sp in zip(A,SP):
    for s,e in sp: env[off+int(s*SR):off+int(e*SR)]=UNDER
    off+=len(a)
env=gaussian_filter1d(env[::48],140).repeat(48)[:n]; bed*=10**(np.pad(env,(0,n-len(env)),'edge')/20)[:,None]
off=0
for a,p in zip(A,sys.argv[3:5]):
    o=a+bed[off:off+len(a)]; off+=len(a); pk=np.abs(o).max(); print(p,'връх',round(pk,2)); o=np.where(np.abs(o)>.9,np.sign(o)*(.9+.08*np.tanh((np.abs(o)-.9)/.08)),o)
    with wave.open(p,'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes())
