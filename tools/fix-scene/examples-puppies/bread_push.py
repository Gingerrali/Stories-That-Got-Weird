"""Puppies, клип 2: хлебчето тръгва с носа на Peanut към Butter (кадри 0-50). 0 кредита.
Хлебчето се изрязва по контур, отместено е наляво до кадър 25 и до кадър 50 стига до истинското си място."""
from load2 import *
from scipy.ndimage import shift as sh, gaussian_filter, distance_transform_edt, binary_dilation
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
D,T0,T1=30.,25,50
P={0:[(275,205),(330,175),(420,160),(520,145),(620,138),(740,140),(840,155),(935,185),(942,205),(930,250),(900,300),(850,340),(780,375),(700,393),(600,397),(480,387),(390,360),(330,320),(290,260)],
   24:[(266,236),(300,208),(400,181),(520,156),(620,144),(740,151),(840,164),(935,199),(944,221),(930,276),(900,321),(850,358),(780,389),(700,408),(600,414),(480,404),(390,376),(330,336),(285,286)],
   60:[(246,267),(290,237),(400,207),(520,187),(620,172),(740,170),(840,182),(940,215),(944,237),(930,292),(895,342),(840,387),(770,414),(690,438),(600,443),(480,433),(390,402),(320,357),(268,312)]}
P={k:np.array(p,float)/9+[222,262] for k,p in P.items()}
def poly(t):
    a,b=(0,24) if t<=24 else (24,60); w=(t-a)/(b-a); return P[a]*(1-w)+P[b]*w
X0,X1,Y0,Y1=205,355,258,322; S=4
def inside(p):
    yy,xx=np.mgrid[Y0*S:Y1*S,X0*S:X1*S]; x=(xx+.5)/S-.5; y=(yy+.5)/S-.5; r=np.zeros(x.shape,bool)
    q=np.roll(p,-1,0)
    for (x1,y1),(x2,y2) in zip(p,q):
        c=(y1>y)!=(y2>y)
        with np.errstate(divide='ignore',invalid='ignore'): r^=c&(x<(x2-x1)*(y-y1)/(y2-y1)+x1)
    return r.reshape(Y1-Y0,S,X1-X0,S).mean((1,3))
def lap(im,hole):
    idx=-np.ones(hole.shape,int); idx[hole]=np.arange(hole.sum()); n=hole.sum(); ys,xs=np.nonzero(hole); r=[];c=[];d=[];b=np.zeros((n,3))
    for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)):
        k=idx[ys+dy,xs+dx]; i=np.arange(n); m=k>=0; r+=list(i[m]);c+=list(k[m]);d+=[-1]*m.sum(); b[~m]+=im[ys[~m]+dy,xs[~m]+dx]
    A=sp.csr_matrix((d,(r,c)),(n,n))+4*sp.eye(n); o=im.copy()
    for ch in range(3): o[...,ch][hole]=spsolve(A.tocsc(),b[:,ch])
    return o
def disp(t):
    s=np.clip((t-T0)/(T1-T0),0,1); s=s*s*(3-2*s); return -D*(1-s)
def one(im,t):
    d=disp(t)
    if d>-.05: return im
    f=im[Y0:Y1,X0:X1].astype(float); a=inside(poly(t)); yy,xx=np.mgrid[Y0:Y1,X0:X1]
    hard=a>.5; dist=distance_transform_edt(~hard); cy=poly(t)[:,1].mean()
    under=(yy>cy+4)&~hard
    alpha=np.where(under,np.maximum(a,np.clip(1-(dist-1)/4.,0,1)),a)          # под хлебчето идва и сянката му
    hole=binary_dilation(hard,iterations=2)|(under&(dist<6))
    pl=lap(f,hole)
    tex=f[(312-Y0):(320-Y0)]; g=tex-gaussian_filter(tex,(3,3,0)); g=np.clip(gaussian_filter(g,(.6,1.2,0)),-5,5); g[:,(316-X0):]=0; g=np.tile(np.concatenate([g,g[::-1]]),(5,1,1))[:f.shape[0]]
    pl=np.where(hole[...,None],pl+g*np.clip((yy-284)/8,0,1)[...,None],f)
    A=sh(alpha,(0,d),order=1); C=np.stack([sh(f[...,c]*alpha,(0,d),order=1) for c in range(3)],-1)
    keep=np.clip(alpha*0+binary_dilation(hole,iterations=1),0,1); keep=gaussian_filter(keep.astype(float),.7)[...,None]
    base=f*(1-keep)+pl*keep
    o=im.copy(); o[Y0:Y1,X0:X1]=np.clip(np.round(base*(1-A[...,None])+C),0,255); return o
if __name__=='__main__':
    v=np.load('v2.npy'); o=v.copy()
    for t in range(0,T1+1): o[t]=one(v[t],t)
    np.save('o2.npy',o)
    sheet(o,[0,12,20,26,32,36,40,44,48,51],(200,215,170,105),5,2.2,'b_after.jpg')
    sheet(o,[0,24,34],(212,262,130,56),1,9,'bz2.jpg')
