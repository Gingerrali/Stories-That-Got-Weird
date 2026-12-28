"""Puppies: клип 9 - „I need a bulldog.“ върху кадъра с мъжа, „He looks like my boss.“ върху снимката.
Клипове 8, 9, 10 - тих дъжд зад прозореца, от дъжда на клипове 1 и 2. 0 кредита.
python line_and_rain.py <FULL.mp4> <клип8> <клип9> <клип10>  ->  s8.wav, s9.wav, s10.wav"""
import sys,subprocess,wave,numpy as np,imageio_ffmpeg
from scipy.ndimage import gaussian_filter1d
from scipy.signal import butter,sosfiltfilt
ff=imageio_ffmpeg.get_ffmpeg_exe(); SR=48000; N=481280
def au(p): 
    x=np.frombuffer(subprocess.run([ff,'-v','error','-i',p,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float); return x
rms=lambda x:np.sqrt(np.mean(x**2)+1e-12)
full=au(sys.argv[1]); A={n:au(p) for n,p in zip((8,9,10),sys.argv[2:5])}
# --- клип 9: звукът по новите места (кадрите са от man_says_bulldog.py) ---
PHOTO,LAST=114,175                                                                                          # снимката и последният план
a=A[9]; n9=np.zeros_like(a); sh=(LAST-163)/24
def piece(s,e,to,f=.03):
    x=a[int(s*SR):int(e*SR)].copy(); k=int(f*SR); r=np.sin(np.linspace(0,np.pi/2,k))[:,None]**2; x[:k]*=r; x[-k:]*=r[::-1]; j=int(to*SR); m=min(len(x),len(n9)-j); n9[j:j+m]+=x[:m]
piece(0,3.5,0); piece(5.02,6.25,3.53); piece(8.5,9.85,5.60); piece(6.75,8.45,6.75+sh)   # „bulldog“ от 3.60, „boss“ от 5.68
A[9]=n9
# --- дъждът ---
rng=np.random.default_rng(11); G=int(.55*SR); H=G//2; win=np.sin(np.pi*(np.arange(G)+.5)/G)[:,None]; pool=[]
for s,e in ((.05,.95),(2.3,2.6),(5.02,5.7),(10.08,10.98),(11.83,14.13),(15.88,16.53)):
    x=full[int(s*SR):int(e*SR)]
    for i in range(0,len(x)-G,int(.03*SR)):
        g=x[i:i+G]; r=rms(g)
        if np.abs(g).max()<r*9: pool.append(g/r)
print('парчета дъжд',len(pool))
SPK={8:[(2.35,3.25),(3.75,4.65),(5.2,7.45)],9:[(1.85,4.7),(5.65,6.95)],10:[(1.8,3.1),(3.85,5.3),(7.35,8.7)]}
n=sum(map(len,A.values())); bed=np.zeros((n+2*G,2)); last=-99
for i in range(0,n+G,H):
    k=int(rng.integers(len(pool)))
    while abs(k-last)<6: k=int(rng.integers(len(pool)))
    last=k; bed[i:i+G]+=(pool[k][:, ::(1 if rng.random()<.5 else -1)]*win)[:len(bed)-i]
bed=bed[H:H+n]; bed=sosfiltfilt(butter(2,(90,3200),'band',fs=SR,output='sos'),bed,axis=0); bed/=rms(bed)              # зад стъкло: без високите
off=0; env=np.full(n,-33.)
for c,x in A.items():
    for s,e in SPK[c]: env[off+int(s*SR):off+int(e*SR)]=-38.5
    if c==8: env[off+int(7.6*SR):off+len(x)]=-30                                                           # лампата угасва, остава само дъждът
    off+=len(x)
env[:int(.4*SR)]=-42                                                                                        # тихо след клип 7
env=gaussian_filter1d(env[::48],150,mode='nearest').repeat(48)[:n]; env=np.pad(env,(0,n-len(env)),'edge'); bed*=10**(env/20)[:,None]
off=0
for c,x in A.items():
    y=x+bed[off:off+len(x)]; off+=len(x); pk=np.abs(y).max(); print(c,'връх',round(float(pk),2),'дължина',len(x)/SR); y=np.where(np.abs(y)>.9,np.sign(y)*(.9+.08*np.tanh((np.abs(y)-.9)/.08)),y)
    with wave.open(f's{c}.wav','wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
