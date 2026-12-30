"""Клип 29, следене: преместване ключов кадър -> кадър n за глава, тяло и стая в двете сцени (0-166 и 167-239), 640x360.
   FOX_WORK=<папка> python clip29_1_track.py  -> V.npy, tr_*.npz. Начинът е от clip26_1_track.py."""
import os,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor
FF=imageio_ffmpeg.get_ffmpeg_exe(); S=os.environ['FOX_WORK'].rstrip('/')+'/'; G=None
def load():
    global G
    V=np.load(S+'V.npy'); G=np.stack([nd.gaussian_filter(f.astype(np.float32).mean(2),1.0) for f in V])
def step(A,B,box,p,skip):
    y0,y1,x0,x1=box; Y,X=np.mgrid[y0:y1:2,x0:x1:2].reshape(2,-1).astype(float); cx,cy=(x0+x1)/2,(y0+y1)/2
    if skip: k=~((X>skip[2])&(X<skip[3])&(Y>skip[0])&(Y<skip[1])); X,Y=X[k],Y[k]
    T=nd.map_coordinates(A,[Y,X],order=1); gy,gx=np.gradient(B); U,W=(X-cx)/100,(Y-cy)/100
    for _ in range(30):
        x=X+p[0]*U-p[1]*W+p[2]; y=Y+p[1]*U+p[0]*W+p[3]; ok=(x>1)&(x<638)&(y>1)&(y<358); s=lambda a:nd.map_coordinates(a,[y,x],order=1,mode='nearest')
        r=T-s(B); r-=np.median(r[ok]); w=ok/(1+(r/6)**2); Gx,Gy=s(gx),s(gy); J=np.stack([Gx*U+Gy*W,-Gx*W+Gy*U,Gx,Gy]); d=np.linalg.solve((J*w)@J.T+np.eye(4),(J*w)@r); p=p+d
        if abs(d).max()<1e-3: break
    return p,(cx,cy),float(abs(r[ok]).mean())
def chain(name,K,box,lo,hi,skip=None):
    if G is None: load()
    out={K:np.zeros(4)}; err={K:0}; c=((box[2]+box[3])/2,(box[0]+box[1])/2)
    for rng in (range(K+1,hi+1),range(K-1,lo-1,-1)):
        p=np.zeros(4); v=np.zeros(4)
        for n in rng: q,c,e=step(G[K],G[n],box,p+v,skip); v=.5*(q-p); p=q; out[n]=p; err[n]=e
    ks=sorted(out); P=np.array([out[k] for k in ks]); np.savez(S+f'tr_{name}.npz',ks=ks,P=P,c=c)
    return name,'край',P[-1].round(1),'грешка',round(np.mean(list(err.values())),2),round(max(err.values()),2),'трепт',np.abs(np.diff(P,2,axis=0)).max(0).round(2)
if __name__=='__main__':
    V=np.frombuffer(subprocess.run([FF,'-v','error','-i','clips/sources/no-animals.mp4','-frames:v','240','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,360,640,3); np.save(S+'V.npy',V); print(V.shape)
    J=[('head',0,(12,215,98,306),0,166),('hair',0,(60,200,98,190),0,166),('body',0,(228,335,125,280),0,166),('roomL',0,(15,345,0,92),0,166),('room',0,(15,340,322,560),0,166),('head2',182,(14,142,62,215),167,239),('body2',182,(150,330,70,195),167,239),('room2',182,(20,340,215,330),167,239)]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(chain,*zip(*J)): print(*r)
