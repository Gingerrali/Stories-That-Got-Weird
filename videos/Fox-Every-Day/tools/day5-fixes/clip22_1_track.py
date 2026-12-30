"""Клип 22, втора сцена (кадри 107-239): как камерата леко приближава спрямо празната стая (plate22_old.jpg = безплатна редакция на кадър 107).
   Точка p от стаята е в кадъра на  c + s*(p-c0)...: пази за всеки кадър (a,bx,by): x=a*px+bx, y=a*py+by.   python clip22_1_track.py <clip22.mp4> <track.npz>"""
import sys,os,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); H,W=360,640; D=os.path.dirname(os.path.abspath(__file__))
rd=lambda a:np.frombuffer(subprocess.run([FF,'-v','error']+a+['-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
plate=lambda n:rd(['-i',f'{D}/{n}','-vf','crop=828:466:89:164,scale=640:360:flags=area'])[0].astype(np.float32)
V=rd(['-i',sys.argv[1]]); P0,P1=plate('plate22_old.jpg'),plate('plate22_new.jpg'); g=lambda a:nd.gaussian_filter(a.astype(np.float32).mean(2),.9)
G=g(P0); BX=[(6,58,40,82),(40,60,100,140),(8,60,435,470),(20,100,480,530),(15,110,570,630),(150,200,528,600),(100,125,430,500)]; res={}
for t in range(107,240,4):
    k=(t-107)/63*.0465; A=g(V[t]); pts=[]
    for y0,y1,x0,x1 in BX:
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(float); q=G[y0:y1,x0:x1]; q=q-q.mean(); cx=306+(xx-306)*(1+k); cy=217+(yy-217)*(1+k); best=None; c=(0,0)
        for st,r in ((1.5,6),(.4,1.6),(.1,.4)):
            b=[]
            for dy in np.arange(-r,r+.01,st):
                for dx in np.arange(-r,r+.01,st):
                    X,Y=cx+c[0]+dx,cy+c[1]+dy; ok=(X>1)&(X<638)&(Y>1)&(Y<358)
                    if ok.mean()<.6: continue
                    a=nd.map_coordinates(A,[Y,X],order=1,mode='nearest'); a=a-a[ok].mean(); b.append((-(a*q)[ok].sum()/np.sqrt((a*a)[ok].sum()*(q*q)[ok].sum()+1),c[0]+dx,c[1]+dy))
            if not b: break
            best=min(b); c=best[1:]
        if best and -best[0]>.8: pts.append(((x0+x1)/2,(y0+y1)/2,306+((x0+x1)/2-306)*(1+k)+c[0],217+((y0+y1)/2-217)*(1+k)+c[1],-best[0]))
    p=np.array(pts); w=np.ones(len(p))
    for _ in range(8):
        M=np.concatenate([np.c_[p[:,0],np.ones(len(p)),0*p[:,0]],np.c_[p[:,1],0*p[:,0],np.ones(len(p))]]); z=np.r_[p[:,2],p[:,3]]; ww=np.r_[w,w]; s=np.linalg.lstsq(M*ww[:,None],z*ww,rcond=None)[0]; e=np.hypot(*(M@s-z).reshape(2,-1)); w=1/(1+(e/.5)**2)
    res[t]=s; print(t,np.round(s,4),'грешки',np.round(e,2))
T=np.array(sorted(res)); R=np.array([res[t] for t in T]); fit=[None]*3
for j in range(3):
    w=np.ones(len(T))
    for _ in range(15): fit[j]=np.polyfit(T,R[:,j],2,w=np.sqrt(w)); e=np.abs(R[:,j]-np.polyval(fit[j],T)); w=1/(1+(e/max(np.median(e),1e-4)/1.5)**2)**2
full=np.array([[np.polyval(f,t) for f in fit] for t in range(240)])
print('изглаждане',np.median(np.abs(R-full[T]),0)); np.savez(sys.argv[2],tr=full,P0=P0,P1=P1)
