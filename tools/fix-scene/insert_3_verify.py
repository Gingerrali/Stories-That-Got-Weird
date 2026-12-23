import av,numpy as np,subprocess,hashlib
N=640*360*3//2
dec=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','warning','-i',f,'-map','0:v','-fps_mode','passthrough','-pix_fmt','yuv420p','-f','rawvideo','-'],stdout=subprocess.PIPE,check=True).stdout,np.uint8).reshape(-1,N)
A=dec('orig.mp4'); B=dec('new.mp4'); T=np.load('target.npy',mmap_mode='r'); print(A.shape,B.shape)
diff=np.array([not np.array_equal(A[i],B[i]) for i in range(len(A))]); j=np.nonzero(diff)[0]; r=[(int(x[0]),int(x[-1])) for x in np.split(j,np.nonzero(np.diff(j)>1)[0]+1)]; print('frames that differ from original:',r,'| identical:',int((~diff).sum()))
for a,b in ((1523,1680),(2640,2687),(2687,2785)):
    ps=[10*np.log10(255**2/np.mean((B[i].astype(float)-T[i])**2)) for i in range(a,b)]; print(a,b-1,'PSNR to repaired frames min/mean',round(min(ps),1),round(float(np.mean(ps)),1))
def st(f):
    c=av.open(f); v=sorted(p.pts for p in c.demux(c.streams.video[0]) if p.pts is not None); c=av.open(f); a=[(p.pts,bytes(p)) for p in c.demux(c.streams.audio[0]) if p.pts is not None]; return v,[x[0] for x in a],hashlib.md5(b''.join(x[1] for x in a)).hexdigest()
s,t=st('orig.mp4'),st('new.mp4'); print('video times same',s[0]==t[0],'audio times same',s[1]==t[1],'audio same',s[2]==t[2])
