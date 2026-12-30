"""Клип 26, втората сцена (кадри 163-239): слушалката в ръката, докато сяда, шнурът и затворената уста.
   FOX_WORK=<папка> python clip26_3_sits.py [кадри за проба]  -> O2.npy
   HAND: ръката във всеки ключов кадър (център x,y, полуоси, ъгъл), RECV: ъгъл и видима дължина на слушалката. Отмерени са на око с мрежа."""
import sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.interpolate import PchipInterpolator as PC
from clip26_common import *
V=np.load(W+'V.npy'); N=new('chest'); Y,X=np.mgrid[0:720,0:1280].astype(np.float32); x6,y6=X/2,Y/2
HAND=np.array([(163,277.5,228,28,15.5,8),(166,276.2,228.7,28,16,9),(169,271,237.5,24,17,27),(171,267.5,243,22,17.5,50),(173,264.5,250,21.5,15.5,65),(175,262,255,22.5,14,75),(177,255.5,260.5,22,11.5,85),(179,254,262.5,21,10.2,92),(182,255,265,20.5,9.2,100),(185,258.7,266,20.5,8.8,108),(188,263.7,267.5,20.5,8.8,113),(191,267.5,268.7,20.5,9.2,113),(194,273,271,21,9.8,113),(198,277,273.7,20.5,11.7,105),(205,282,275,21,13.2,97),(239,282.5,276,21,13.2,97)],float)
RECV=np.array([(163,-82.4,1,13),(166,-82.4,1,13),(169,-66,.97,12),(171,-46,.92,11),(173,-30,.86,10),(175,-19,.81,9),(177,-11,.77,8),(179,-7,.75,8),(182,-5,.75,8),(185,-5,.77,8),(188,-7,.81,8),(191,-10,.86,8),(194,-15,.92,8),(198,-21,.98,7.5),(205,-25,1,7),(239,-25,1,7)],float)
hk=PC(HAND[:,0],HAND[:,1:]); rk=PC(RECV[:,0],RECV[:,1:])
# слушалката от картинката „на гърдите“: двата края са истински, средата (под ръката) е дорисувана
C0=np.array([290.,231.]); A0=np.deg2rad(-82.4)
gp=lambda pts:poly([(460+a/4,380+b/4) for a,b in pts],k=1)      # точки от увеличената картинка (hands2)
near=gp([(395,-30),(480,-100),(620,-120),(770,-60),(780,110),(660,205),(575,170),(552,235),(430,215),(470,80)])|gp([(395,455),(520,455),(535,520),(620,490),(700,580),(705,700),(650,775),(540,765),(430,690)])
l=N.mean(2); dk=np.where(near,np.clip((112-l)/26,0,1),0); lb,n=nd.label(nd.binary_closing(dk>.4,iterations=3)); sz=nd.sum(np.ones_like(l),lb,range(1,n+1)); big=np.isin(lb,1+np.argsort(sz)[-2:]); big=nd.binary_fill_holes(big)
bar=gp([(447,175),(548,190),(520,330),(512,500),(415,500),(425,330)]); Q=N.copy(); g=np.clip((X-(460+440/4))/(100/4),0,1); mid=(np.array([74,72,70])*(1-g[...,None])+np.array([40,38,37])*g[...,None]); Q=np.where((bar&~big)[...,None],mid,Q)
hole=~(big|bar); w=(~nd.binary_dilation(hole,iterations=1)).astype(np.float32); Qf=np.stack([nd.gaussian_filter(Q[...,q]*w,2) for q in range(3)],-1)/np.maximum(nd.gaussian_filter(w,2),1e-3)[...,None]; Q=np.where((w>0)[...,None],Q,Qf)
RA=nd.gaussian_filter(nd.binary_erosion(big|bar,iterations=1).astype(np.float32),.8); SH=nd.gaussian_filter((big|bar).astype(np.float32),7)
Mh=mats('head2'); L=lambda f:V[f].astype(np.float32)
def closed(n):
    """Устата: от кадър 163 (затворена) до последния кадър."""
    f=L(n); k=1.
    if k<=0: return f
    yy,xx=np.mgrid[0:360,0:640].astype(np.float32); ix,iy=app(np.linalg.inv(Mh[n]),xx,yy); m=np.clip(1.6-1.6*np.sqrt(((ix-311)/33)**2+((iy-157.5)/19)**2)+.0,0,1); m=ss(0,1,m)*(iy>140)*k
    sx,sy=app(Mh[163],ix,iy); p=samp(L(163),sx,sy); far=nd.gaussian_filter1d
    d=np.median((f-p)[(m>.05)&(m<.5)],0) if (m>.05).any() else 0
    return f*(1-m[...,None])+(p+d)*m[...,None]
def frame(n):
    cx,cy,a,b,th=hk(n); ra,ln,off=rk(n); th=np.deg2rad(th); ra=np.deg2rad(ra); c=np.array([cx,cy])+off*np.array([np.cos(th),np.sin(th)])
    base=closed(n); out=up(base); fig=white(out)
    u=(x6-c[0])*np.cos(ra)+(y6-c[1])*np.sin(ra); v=-(x6-c[0])*np.sin(ra)+(y6-c[1])*np.cos(ra); u=u/ln      # по дължината и напречно
    ex,ey=np.array([np.cos(A0),np.sin(A0)]),np.array([-np.sin(A0),np.cos(A0)]); px,py=2*(C0[0]+u*ex[0]+v*ey[0]),2*(C0[1]+u*ex[1]+v*ey[1])
    al=samp(RA,px,py); col=samp(Q,px,py)
    hu=(x6-cx)*np.cos(th)+(y6-cy)*np.sin(th); hv=-(x6-cx)*np.sin(th)+(y6-cy)*np.cos(th); e=(np.abs(hu/a)**2.3+np.abs(hv/b)**2.3)**(1/2.3); hand=np.clip((1-e)*min(a,b)*2*.8+.5,0,1)
    if n<176:                                                       # предмишницата към лакътя също е пред слушалката
        pass
    sh=samp(SH,px-5,py-7)*.30*fig*(1-hand); out=out*(1-sh[...,None])
    end=lambda du,dv:np.array([c[0]+du*ln*np.cos(ra)-dv*np.sin(ra),c[1]+du*ln*np.sin(ra)+dv*np.cos(ra)])
    p0=end(-50,4.5); back=(p0-end(-30,4)); back/=np.hypot(*back); s1=np.sin((n-163)/24*2.4); p3=np.array([-14.,236.]); p1=p0+back*16+np.array([-4,20]); p2=np.array([92+3*s1,346+2*s1])
    cc,ca=cord([p0,p1,p2,p3],1.45,1.2); ca=ca*(1-hand); 
    out=out*(1-ca[...,None])+cc*ca[...,None]; t=al*(1-hand); out=out*(1-t[...,None])+col*t[...,None]
    m=down((np.maximum(np.maximum(sh,ca),t)>.004).astype(np.float32))[...,None]; res=np.where(m>0,down(out),base); return res.round().clip(0,255).astype(np.uint8)
if __name__=='__main__':
    F=eval(sys.argv[1]) if len(sys.argv)>1 else range(163,240)
    with ProcessPoolExecutor(4) as ex: R_=np.stack(list(ex.map(frame,F)))
    if len(sys.argv)>1: wr(W+'p2.png',np.concatenate([np.concatenate(list(R_[i:i+4,:,180:420]),1) for i in range(0,len(R_),4)],0))
    else: np.save(W+'O2.npy',R_)
