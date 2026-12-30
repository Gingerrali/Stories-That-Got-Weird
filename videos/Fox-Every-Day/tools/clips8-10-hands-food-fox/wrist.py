"""Маха маншета на „ръкавицата“: между две линии напречно на китката (преди и след маншета) контурът и сянката се преливат плавно.
keys: кадър -> (горе x,y, долу x,y, L0, L1[, ymax]) = средата на маншета, колко точки преди и след него да се вземат, под коя височина да не се пипа."""
import numpy as np, scipy.ndimage as nd
from scipy.interpolate import PchipInterpolator
def smp(I,x,y,o=1): return np.stack([nd.map_coordinates(I[...,c],[y,x],order=o,mode='nearest') for c in range(3)],-1)
class Wrist:
    def __init__(s,keys,thr=112,reach=30,side=1,sm=1.3,slack=(1.5,7),hi=None,lo=None,st=None,fit=None,outer=None,near=None):
        s.n=np.array(sorted(keys)); K=np.array([list(keys[k][:6])+[keys[k][6] if len(keys[k])>6 else 400] for k in s.n],float)
        s.f=PchipInterpolator(s.n,K); s.reach,s.side,s.sm,s.slack=reach,side,sm,slack
        s.thr=thr if callable(thr) else (lambda n:thr) if not isinstance(thr,dict) else (lambda n:float(np.interp(n,sorted(thr),[thr[k] for k in sorted(thr)]))); c=lambda q,d:(lambda n:d) if q is None else (lambda n:float(np.interp(n,sorted(q),[q[k] for k in sorted(q)])))
        s.hi,s.lo,s.st,s.fit,s.outer,s.near=c(hi,1.),c(lo,0.),c(st,1.),c(fit,0.),c(outer,0.),c(near,8.); s.frames=range(s.n[0],s.n[-1]+1)
    def geo(s,n):
        x0,y0,x1,y1,L0,L1,ym=s.f(n); T,B=np.array([x0,y0]),np.array([x1,y1]); h=np.hypot(*(B-T)); d=(B-T)/h; a=np.array([d[1],-d[0]])*s.side
        return (T+B)/2,d,a,L0,L1,h/2,ym
    def measure(s,V):
        E=[]; t=np.arange(-s.reach,s.reach+.01,.25); m=len(t)//2
        for n in s.frames:
            I=V[n].astype(np.float32); M,d,a,L0,L1,h,ym=s.geo(n); r=[]
            for k,off in enumerate((-L0-4,-L0,L1,L1+4)):
                c=M+a*off; w=nd.gaussian_filter1d(smp(I,c[0]+d[0]*t,c[1]+d[1]*t)[:,1],1.5); out=s.outer(n)>.5; lim=h+(s.slack[k>1] if not out or k<2 else 7)
                w=np.where((c[1]+d[1]*t>ym-2.5)|(np.abs(t)>lim),0,w); ok=nd.binary_closing(np.pad(w>s.thr(n),20),np.ones(17))[20:-20]; q=int(h*.45/.25); i,j=m-q,m+q
                while not ok[i] and i<m: i+=1
                while not ok[j] and j>m: j-=1
                if out and ok.any(): i,j=np.flatnonzero(ok)[[0,-1]]
                while i>0 and ok[i-1]: i-=1
                while j<len(t)-1 and ok[j+1]: j+=1
                r+=[t[i],t[j]]
            E.append(r)
        R=nd.median_filter(np.array(E),(5,1),mode='nearest'); s.R=nd.gaussian_filter1d(R,s.sm,axis=0,mode='nearest')
    def fix(s,I,n):
        I=I.astype(np.float32); M,d,a,L0,L1,h,ym=s.geo(n); e=s.R[n-s.n[0]]; L=L0+L1; H,W=I.shape[:2]
        x0,x1,y0,y1=max(int(M[0])-42,0),min(int(M[0])+43,W),max(int(M[1])-42,0),min(int(M[1])+43,H)
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); u=((xx-M[0])*a[0]+(yy-M[1])*a[1]+L0)/L; t=(xx-M[0])*d[0]+(yy-M[1])*d[1]
        U=np.clip(u,0,1); h00=2*U**3-3*U**2+1; h10=U**3-2*U**2+U; h01=1-h00; h11=U**3-U**2; cl=lambda v:np.clip(v,-.5,.5)*L
        et=h00*e[2]+h01*e[4]+h10*cl((e[2]-e[0])/4)+h11*cl((e[6]-e[4])/4)
        eb=h00*e[3]+h01*e[5]+h10*cl((e[3]-e[1])/4)+h11*cl((e[7]-e[5])/4)
        v=(t-et)/np.maximum(eb-et,1); tt=np.arange(-s.reach-12,s.reach+12.01,.25)
        def line(off,A,B,fit=False):
            c=M+a*off; q=smp(I,c[0]+d[0]*tt,c[1]+d[1]*tt); w=(tt>A+2.5)&(tt<B-2.5)
            if w.sum()>12:
                z=q[w]
                if fit:
                    X=np.linspace(-1,1,len(z)); ok=np.ones(len(z),bool)
                    for _ in range(6):
                        F=np.stack([np.polyval(np.polyfit(X[ok],z[ok,k],2),X) for k in range(3)],-1); e_=(z-F).mean(-1); ok=(e_>-5)&(e_<12)
                        if ok.sum()<len(z)*.35: ok=np.argsort(e_)[len(z)//2:]
                    z=F
                z=nd.median_filter(z,(min(29,len(z)//2*2-1),1),mode='nearest'); q[w]=nd.gaussian_filter1d(z,3,axis=0,mode='nearest')
            f=lambda p:np.stack([np.interp(p,tt,q[:,k]) for k in range(3)],-1); vi=np.clip(v,.04,.96)
            qb=np.where((tt>(A+B)/2)[:,None],nd.gaussian_filter1d(nd.minimum_filter1d(q,25,axis=0,mode='nearest'),2,axis=0),q); fb=lambda p:np.stack([np.interp(p,tt,qb[:,k]) for k in range(3)],-1)
            return f(A+vi*(B-A)), fb(np.where(t<(et+eb)/2,np.minimum(A-4,A+(t-et)-4),np.maximum(B+4,B+(t-eb)+4)))
        g=(3*U**2-2*U**3)[...,None]; i0,b0=line(-L0,e[2],e[3]); i1,b1=line(L1,e[4],e[5],s.fit(n)>.5); cv=np.clip(np.minimum(t-et,eb-t)/1.8+.5,0,1)[...,None]; C=(i0*(1-g)+i1*g)*cv+(b0*(1-g)+b1*g)*(1-cv); O=I[y0:y1,x0:x1]
        inside=np.clip(np.minimum(t-et,eb-t)+1.5,0,1); white=nd.grey_dilation(np.clip(((O-C).mean(-1)-7)/14,0,1),3); near=np.clip(1-(np.maximum(et-t,t-eb)-s.near(n))/3,0,1)
        al=nd.gaussian_filter(np.maximum(inside,white*near),.6)*np.clip(u*L+.5,0,1)*np.clip((1-u)*L/2.5+.2,0,1)*np.clip(ym-yy+.5,0,1)*s.st(n)
        lo,hi=s.lo(n),s.hi(n)
        if lo>0: al*=np.clip((v-lo)/.12+.5,0,1)
        if hi<1: al*=np.clip((hi-v)/.3+.5,0,1)
        R=I.copy(); R[y0:y1,x0:x1]=O*(1-al[...,None])+C*al[...,None]; return np.clip(R+.5,0,255).astype(np.uint8)
    def marks(s,n):
        M,d,a,L0,L1,h,ym=s.geo(n); e=s.R[n-s.n[0]]; o=[(M[0],M[1],(255,0,255))]
        for off,i,c in ((-L0,2,(255,0,0)),(L1,4,(0,200,0))):
            for k in (0,1): q=M+a*off+d*e[i+k]; o.append((q[0],q[1],c))
        return o
