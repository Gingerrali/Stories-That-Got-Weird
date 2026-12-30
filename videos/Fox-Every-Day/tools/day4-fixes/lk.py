# следене на областите: афинно преместване кадър <- стая, за всеки кадър; работи и за втория план
import subprocess,sys,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); S=__import__('os').environ['FOX_WORK']+'/c18/'
def plate(n,s=1): return np.frombuffer(subprocess.run([FF,'-v','error','-i',S+n,'-vf',f'crop=804:452:87:161,scale={640*s}:{360*s}:flags=bicubic','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(360*s,640*s,3).astype(np.float32)
V=np.load(S+'V.npy'); Gs=lambda a:nd.gaussian_filter(a.mean(2),1.0)
def track(B,boxes,ts,p0,smooth=3,sig=10):
    # boxes: списък (y0,y1,x0,x1) в стаята; p: x'=x+a*(x-cx)+b*(y-cy)+c ; y'=y+d*(x-cx)+e*(y-cy)+f
    g=Gs(B); pts=[np.mgrid[a:b,c:d].reshape(2,-1) for a,b,c,d in boxes]; YX=np.concatenate(pts,1); Y,X=YX[0].astype(float),YX[1].astype(float); T=g[YX[0],YX[1]]; idx=np.concatenate([np.full(q.shape[1],i) for i,q in enumerate(pts)]); cx,cy=X.mean(),Y.mean(); U,W=(X-cx)/100,(Y-cy)/100; p=np.array(p0,float); out={}
    for t in ts:
        f=nd.gaussian_filter(V[t].astype(np.float32).mean(2),1.0); gy,gx=np.gradient(f)
        for it in range(30):
            x=X+p[0]*U+p[1]*W+p[2]; y=Y+p[3]*U+p[4]*W+p[5]; ok=(x>1)&(x<638)&(y>1)&(y<358); s=lambda a:nd.map_coordinates(a,[y,x],order=1,mode='nearest'); I=s(f); r=np.zeros_like(I)
            for i in range(len(boxes)):
                m=(idx==i)&ok
                if m.sum()>50: k=np.polyfit(I[m],T[m],1) if I[m].std()>1 else [1,0]; k0=np.clip(k[0],.7,1.4); r[m]=T[m]-k0*I[m]-np.median(T[m]-k0*I[m])
            w=ok/(1+(r/sig)**2); Gx,Gy=s(gx),s(gy); J=np.stack([Gx*U,Gx*W,Gx,Gy*U,Gy*W,Gy]); d=np.linalg.lstsq((J*w)@J.T+np.diag([5,5,1,5,5,1.]),(J*w)@r,rcond=None)[0]; p=p+d
            if abs(d).max()<2e-3: break
        out[t]=(p.copy(),float(np.abs(r[ok]).mean()))
    ks=np.array(sorted(out)); M=np.array([out[k][0] for k in ks]); C=np.stack([np.polyval(np.polyfit(ks,M[:,j],smooth),ks) for j in range(6)],1); return ks,M,C,(cx,cy),np.array([out[k][1] for k in ks])
