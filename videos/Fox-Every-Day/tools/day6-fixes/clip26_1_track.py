# следене: афинно преместване ключов кадър -> кадър n за глава, тяло и стая (първата сцена), 640x360
import os,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor
FF=imageio_ffmpeg.get_ffmpeg_exe(); S=os.environ['FOX_WORK'].rstrip('/')+'/'
V=np.frombuffer(subprocess.run([FF,'-v','error','-i','clips/sources/family-news.mp4','-frames:v','240','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,360,640,3)
np.save(S+'V.npy',V); G=np.stack([nd.gaussian_filter(f.astype(np.float32).mean(2),1.0) for f in V])
def step(A,B,box,p):   # подобие: x'=x+a(x-cx)-b(y-cy)+c, y'=y+b(x-cx)+a(y-cy)+d ; от кадър A към съседен B
    y0,y1,x0,x1=box; Y,X=np.mgrid[y0:y1:2,x0:x1:2].reshape(2,-1).astype(float); cx,cy=(x0+x1)/2,(y0+y1)/2
    T=nd.map_coordinates(A,[Y,X],order=1); gy,gx=np.gradient(B); U,W=(X-cx)/100,(Y-cy)/100
    for _ in range(25):
        x=X+p[0]*U-p[1]*W+p[2]; y=Y+p[1]*U+p[0]*W+p[3]; ok=(x>1)&(x<638)&(y>1)&(y<358); s=lambda a:nd.map_coordinates(a,[y,x],order=1,mode='nearest')
        r=T-s(B); r-=np.median(r[ok]); w=ok/(1+(r/6)**2); Gx,Gy=s(gx),s(gy); J=np.stack([Gx*U+Gy*W,-Gx*W+Gy*U,Gx,Gy]); d=np.linalg.solve((J*w)@J.T+np.eye(4)*1.,(J*w)@r); p=p+d
        if abs(d).max()<1e-3: break
    return p,(cx,cy),float(abs(r[ok]).mean())
def mat(p,c): a,b=p[0]/100,p[1]/100; return np.array([[1+a,-b,p[2]-a*c[0]+b*c[1]],[b,1+a,p[3]-b*c[0]-a*c[1]],[0,0,1]])
def chain(name,K,box,lo,hi):
    # всеки кадър се напасва направо към ключовия, тръгвайки от решението на съседния (без натрупване на грешка)
    out={K:np.array([0,0,0,0.])}; err={K:0}
    for rng in (range(K+1,hi+1),range(K-1,lo-1,-1)):
        p=np.zeros(4); v=np.zeros(4)
        for n in rng:
            q,c,e=step(G[K],G[n],box,p+v); v=.5*(q-p); p=q; out[n]=p; err[n]=e
    ks=sorted(out); P=np.array([out[k] for k in ks]); c=((box[2]+box[3])/2,(box[0]+box[1])/2)
    np.savez(S+f'tr_{name}.npz',ks=ks,P=P,c=c); return name,ks[0],ks[-1],P[0].round(2),P[-1].round(2),'грешка',round(np.mean(list(err.values())),2),round(max(err.values()),2),'трепт',np.abs(np.diff(P,2,axis=0)).max(0).round(2)
if __name__=='__main__':
    jobs=[('head',121,(60,215,150,300),0,162),('body',121,(262,330,192,330),0,162),('room',121,(20,270,8,120),0,162),('roomR',121,(20,170,400,560),0,162),('head2',200,(60,170,270,410),163,239),('room2',200,(20,190,20,200),163,239)]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(chain,*zip(*jobs)): print(*r)
