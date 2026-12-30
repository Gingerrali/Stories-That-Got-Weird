"""Четириъгълник върху китката: P0-P1 е линия през ръката преди маншета, Q0-Q1 след него. Между тях контурът става прав, а сянката прелива плавно."""
import numpy as np, scipy.ndimage as nd
from scipy.interpolate import PchipInterpolator
def smp(I,x,y,o=1): return np.stack([nd.map_coordinates(I[...,c],[y,x],order=o,mode='nearest') for c in range(3)],-1)
class Quad:
    """keys: кадър -> (P0x,P0y,P1x,P1y,Q0x,Q0y,Q1x,Q1y); st: сила; ym: под коя височина не се пипа; full: 1 = фонът е светло тяло; top/bot: колко точки извън контура да се чисти; soft: за колко точки преливането свършва към дланта; flat: фонът се взема точно от края на чистената ивица; along: горният фон се взема от страната на ръката (тесен процеп), alongb: същото за долния; plate: чист кадър без ръката (неподвижна камера), от който се взема фонът"""
    def __init__(s,keys,st=None,ym=None,full=0,snap=2.,near=6.,bot=None,ext=(0,0),table=False,soft=2.,flat=False,along=None,alongb=None,plate=None):
        s.n=np.array(sorted(keys)); s.f=PchipInterpolator(s.n,np.array([keys[k] for k in s.n],float)); s.full,s.snap=full,snap; s.table=table; s.plate=None if plate is None else plate.astype(np.float32)
        c=lambda q,d:(lambda n:d) if q is None else (lambda n:float(np.interp(n,sorted(q),[q[k] for k in sorted(q)])))
        D=lambda q:q if isinstance(q,dict) else {0:q}; s.soft=c(D(soft),2.); s.flat=flat; s.along,s.alongb=c(along,0.),c(alongb,0.); s.near=c(D(near),6.); s.bot=s.near if bot is None else c(D(bot),6.); s.st,s.ym,s.ep,s.eq=c(st,1.),c(ym,999.),c(ext[0] if isinstance(ext[0],dict) else {0:ext[0]},0.),c(ext[1] if isinstance(ext[1],dict) else {0:ext[1]},0.); s.frames=range(s.n[0],s.n[-1]+1)
    def base(s,n):
        p=s.f(n).reshape(4,2).copy()
        for a,b in ((0,2),(1,3)):
            d=(p[b]-p[a])/np.hypot(*(p[b]-p[a])); p[a]-=d*s.ep(n); p[b]+=d*s.eq(n)
        return p
    def measure(s,V):
        D=[]; t=np.arange(-s.snap-1,s.snap+1.01,.25)
        for n in s.frames:
            I=V[n].astype(np.float32); p=s.base(n); r=[]
            for i,j in ((0,1),(1,0),(2,3),(3,2)):
                d=(p[j]-p[i])/np.hypot(*(p[j]-p[i])); L=nd.gaussian_filter1d(smp(I,p[i][0]+d[0]*t,p[i][1]+d[1]*t).mean(-1),2)
                g=np.gradient(L); g=np.clip(g,0,None)*np.exp(-t**2/2/1.6**2)*(np.abs(t)<=s.snap); g=g*(0 if s.table and i in (1,3) else 1); r.append(t[g.argmax()] if g.max()>.6 else 0.)
            D.append(r)
        D=nd.median_filter(np.array(D),(7,1),mode='nearest'); s.D=nd.gaussian_filter1d(D,1.5,axis=0,mode='nearest')
    def pts(s,n):
        p=s.base(n); D=s.D[n-s.n[0]]; q=p.copy()
        for k,(i,j) in enumerate(((0,1),(1,0),(2,3),(3,2))): q[i]=p[i]+(p[j]-p[i])/np.hypot(*(p[j]-p[i]))*D[k]
        return q
    def fix(s,I,n):
        st=s.st(n)
        if st<=0: return I
        I=I.astype(np.float32); P0,P1,Q0,Q1=s.pts(n); H,W=I.shape[:2]; a=np.array([P0,P1,Q0,Q1]); m=10
        x0,y0=np.maximum(np.floor(a.min(0)-m),0).astype(int); x1=min(int(a[:,0].max())+m,W); y1=min(int(a[:,1].max())+m,H)
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float64); mp,mq=(P0+P1)/2,(Q0+Q1)/2; mt,mb=(P0+Q0)/2,(P1+Q1)/2; J=np.linalg.inv(np.stack([mq-mp,mb-mt],1)); c0=a.mean(0)
        u=np.clip(.5+J[0,0]*(xx-c0[0])+J[0,1]*(yy-c0[1]),-1,2); v=np.clip(.5+J[1,0]*(xx-c0[0])+J[1,1]*(yy-c0[1]),-1,2)
        for _ in range(12):
            A=[(1-u)*P0[k]+u*Q0[k] for k in (0,1)]; B=[(1-u)*P1[k]+u*Q1[k] for k in (0,1)]
            fx=(1-v)*A[0]+v*B[0]-xx; fy=(1-v)*A[1]+v*B[1]-yy
            ux=(1-v)*(Q0[0]-P0[0])+v*(Q1[0]-P1[0]); uy=(1-v)*(Q0[1]-P0[1])+v*(Q1[1]-P1[1]); vx=B[0]-A[0]; vy=B[1]-A[1]
            det=ux*vy-uy*vx; det=np.where(np.abs(det)<1e-3,1e-3,det); u=np.clip(u-(fx*vy-fy*vx)/det,-3,4); v=np.clip(v-(ux*fy-uy*fx)/det,-3,4)
        res=np.hypot((1-v)*((1-u)*P0[0]+u*Q0[0])+v*((1-u)*P1[0]+u*Q1[0])-xx,(1-v)*((1-u)*P0[1]+u*Q0[1])+v*((1-u)*P1[1]+u*Q1[1])-yy); good=nd.binary_opening(res<.3,np.ones((3,3)))
        hh=(1-u)*np.hypot(*(P1-P0))+u*np.hypot(*(Q1-Q0)); ww=(1-v)*np.hypot(*(Q0-P0))+v*np.hypot(*(Q1-P1)); hh=np.maximum(hh,2); ww=np.maximum(ww,2)
        tv=np.linspace(0,1,121)
        def line(A,B):
            q=smp(I,A[0]+(B[0]-A[0])*tv,A[1]+(B[1]-A[1])*tv); 
            if s.table:
                h=A[1]+(B[1]-A[1])*tv; w=np.flatnonzero(h<s.ym(n)-2)[-1]; q[w:]=q[w]
            k=np.clip(np.round(2.2/np.hypot(*(B-A))*120),1,30).astype(int); z=q[k:-k]
            z=nd.gaussian_filter1d(nd.median_filter(z,(21,1),mode='nearest'),4,axis=0,mode='nearest'); q[k:-k]=z; q[:k]=z[0]; q[-k:]=z[-1]; return q
        a0,a1=line(P0,P1),line(Q0,Q1); vc=np.clip(v,0,1); g=np.clip(u,0,1); g=(g*g*(3-2*g))[...,None]
        ip=lambda q:np.stack([np.interp(vc,tv,q[:,k]) for k in range(3)],-1); C=ip(a0)*(1-g)+ip(a1)*g
        # фон извън контура: същият кадър, взет малко по-навън
        n0=-(P1-P0+Q1-Q0); n0/=np.hypot(*n0); e0=Q0-P0; e0=e0/np.hypot(*e0); e1=Q1-P1; e1=e1/np.hypot(*e1)
        nt=np.array([e0[1],-e0[0]]); nt=nt*np.sign(nt@n0); nb=np.array([e1[1],-e1[0]]); nb=-nb*np.sign(nb@n0)
        out=np.where(v<.5,-v*hh,(v-1)*hh); nr=np.where(v<.5,s.near(n),s.bot(n)); sh=np.maximum(nr+1.5-np.maximum(out,0),1) if s.flat else nr
        N=np.where((v<.5)[...,None],nt,nb); Bg=smp(I,(xx+N[...,0]*sh).ravel(),(yy+N[...,1]*sh).ravel()).reshape(C.shape); Bg=nd.gaussian_filter(Bg,(.8,.8,0))
        if s.along(n)>.5: o_=np.clip(out,0,9)+1.2; G_=smp(I,(P0[0]-e0[0]*1.5+nt[0]*o_).ravel(),(P0[1]-e0[1]*1.5+nt[1]*o_).ravel()).reshape(C.shape); Bg=np.where((v<.5)[...,None],G_,Bg)   # фонът горе е тесен процеп: взема се от страната на ръката
        if s.alongb(n)>.5: o_=np.clip(out,0,9)+1.2; G_=smp(I,(P1[0]-e1[0]*1.5+nb[0]*o_).ravel(),(P1[1]-e1[1]*1.5+nb[1]*o_).ravel()).reshape(C.shape); Bg=np.where((v>=.5)[...,None],G_,Bg)   # същото за долния край
        if s.plate is not None:   # светлината (сянката на ръката) идва от кадъра, рисунъкът от чистия кадър
            d_=Bg-smp(s.plate,(xx+N[...,0]*sh).ravel(),(yy+N[...,1]*sh).ravel()).reshape(C.shape); Bg=s.plate[y0:y1,x0:x1]+nd.gaussian_filter(np.clip(d_,-26,6),(5,5,0))
        cv=np.clip(.5-out/1.6,0,1)[...,None]; K=C*cv+Bg*(1-cv); O=I[y0:y1,x0:x1]
        uw=np.clip(u*ww/2+.3,0,1)*np.clip((1-u)*ww/s.soft(n)+.3,0,1); inside=np.clip(1.5-out,0,1)
        lum=(O-Bg).mean(-1) if s.plate is None else np.abs(O-Bg).max(-1); wh=np.clip((lum-8)/16,0,1); wh=nd.grey_dilation(wh,3); oz=np.clip(nr-out,0,1)*(1. if s.full else 0)+np.clip(nr-out,0,1)*wh*(0 if s.full else 1)
        al=np.maximum(inside,oz)*uw*good; al=nd.gaussian_filter(al,.6)*np.clip(s.ym(n)-yy+.5,0,1)*st
        R=I.copy(); R[y0:y1,x0:x1]=O*(1-al[...,None])+K*al[...,None]; return np.clip(R+.5,0,255).astype(np.uint8)
    def marks(s,n): return [(p[0],p[1],c) for p,c in zip(s.pts(n),((255,0,0),(255,120,0),(0,200,0),(0,200,255)))]
