import cv2,numpy as np,os,sys
from b1 import L
from b2 import tr
from c2 import P,u8,ref
import scipy.sparse as sp, scipy.sparse.linalg as sl
W=np.load('Wd.npy')
if not os.path.exists('/tmp/fix/Fd.npy'):
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(0); dis.setPatchSize(12); dis.setPatchStride(3); dis.setVariationalRefinementIterations(8)
    R=u8(ref); wt=np.minimum(np.hypot(cv2.Sobel(R,cv2.CV_32F,1,0),cv2.Sobel(R,cv2.CV_32F,0,1)),150)+1; den=cv2.GaussianBlur(wt,(0,0),5); F=[]; prev=None
    for n in range(84,-1,-1):
        A=cv2.warpAffine(L(n+156),W[n],(640,360),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        f=np.clip(dis.calc(R,u8(A),None if prev is None else prev.copy()),-7,7); prev=f
        F.append(np.dstack([cv2.GaussianBlur(f[...,k]*wt,(0,0),5)/den for k in (0,1)]))
    F=np.stack(F[::-1]); k=np.array([1,2,3,2,1],float)/9; Fp=np.pad(F,((2,2),(0,0),(0,0),(0,0)),mode='edge'); np.save('Fd.npy',sum(k[j]*Fp[j:j+85] for j in range(5)).astype(np.float32))
F=np.load('Fd.npy')
def pts(n,p):
    p=np.array(p,np.float32); r=np.stack([cv2.remap(F[n],p[:,0:1],p[:,1:2],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[:,0,k] for k in (0,1)],-1); return tr(W[n],p+r)
X0,Y0,X1,Y1=370,244,610,360; H,Wd=Y1-Y0,X1-X0; S=4
def q(p): return ((np.array(p)+.5-[X0,Y0])*S*16).astype(np.int32)
def dist(p):
    m=np.full((H*S,Wd*S),255,np.uint8); cv2.polylines(m,[q(p)],False,0,1,cv2.LINE_8,4); return cv2.resize(cv2.distanceTransform(m,cv2.DIST_L2,5)/S,(Wd,H),interpolation=cv2.INTER_AREA)
def lap(img,unk):
    idx=-np.ones(unk.shape,int); n=int(unk.sum()); idx[unk]=np.arange(n); r,c=np.nonzero(unk); I=[];J=[];V=[]; dg=np.zeros(n); b=np.zeros((n,3))
    for dr,dc in((0,1),(0,-1),(1,0),(-1,0)):
        rr,cc=r+dr,c+dc; ok=(rr>=0)&(rr<H)&(cc>=0)&(cc<Wd); a=idx[r[ok],c[ok]]; j=idx[rr[ok],cc[ok]]; np.add.at(dg,a,1); u=j>=0
        I.append(a[u]);J.append(j[u]);V.append(-np.ones(u.sum())); np.add.at(b,a[~u],img[rr[ok],cc[ok]][~u])
    A=sp.csr_matrix((np.concatenate(V+[dg]),(np.concatenate(I+[np.arange(n)]),np.concatenate(J+[np.arange(n)]))),shape=(n,n)).tocsc()
    s=sl.splu(A); o=img.copy(); o[unk]=np.stack([s.solve(b[:,k]) for k in range(3)],-1); return o
def dirfill(im,n,c,c2,a,w,soft=1.2,wo=None):
    # c,c2: two reference points giving centre and tangent; copy the clean cross-sections from both ends across the damaged spot
    c,c2=pts(n,[c,c2]); t=(c2-c)/np.hypot(*(c2-c)); nn=np.array([-t[1],t[0]]); yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32)
    u=(xx-c[0])*t[0]+(yy-c[1])*t[1]; v=(xx-c[0])*nn[0]+(yy-c[1])*nn[1]
    f=lambda k:cv2.remap(im,(c[0]+k*t[0]+v*nn[0]-X0).astype(np.float32),(c[1]+k*t[1]+v*nn[1]-Y0).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    k=np.clip((u+a)/(2*a),0,1)[...,None]; g=f(-a)*(1-k)+f(a)*k
    m=np.clip((a-np.abs(u))/soft,0,1)*np.clip((w-v)/soft,0,1)*np.clip(((w if wo is None else wo)+v)/soft,0,1); return im*(1-m[...,None])+g*m[...,None]
rng=np.random.default_rng(5)
def frame(i):
    full=L(i); I=full[Y0:Y1,X0:X1].copy(); n=i-156; Q={k:pts(n,v) for k,v in P.items()}; Q['seam']=np.vstack([Q['seam'],Q['seam'][-1]+[4,14]]); Q['groove']=np.vstack([Q['groove'],Q['groove'][-1]+[2,14]])
    m=np.zeros((H*S,Wd*S),np.uint8); cv2.fillPoly(m,[q(np.vstack([Q['top'],Q['seam'],Q['groove'][::-1]]))],255,cv2.LINE_8,4)
    U=cv2.resize(m,(Wd,H),interpolation=cv2.INTER_AREA)>40
    U|=(dist(Q['top'])<4)|(dist(Q['groove'])<4.5)|(dist(Q['seam'])<4.5)|(dist(Q['dark'])<3.7)|(dist(Q['dark'][-2:])<4.4)|(dist(Q['sl'])<3.0)|(dist(Q['sr'][1:])<3.2)
    pre=I.copy(); b=cv2.GaussianBlur(I,(0,0),1.0); G=lap(b,U)
    a=cv2.GaussianBlur(U.astype(np.float32),(0,0),.7)[...,None]
    nz=cv2.GaussianBlur(rng.normal(0,1.5,(H,Wd)).astype(np.float32),(0,0),.7)[...,None]
    O=I*(1-a)+(G+nz)*a
    O=dirfill(O,n,(491,272.5),(499,270.4),6.5,5.5)
    O=dirfill(O,n,(386.6,315),(384.8,323),7,6)
    O=dirfill(O,n,(558,261),(565,266.6),7.5,7,wo=3.6)
    full[Y0:Y1,X0:X1]=O
    return np.clip(full,0,255).round().astype(np.uint8)
if __name__=='__main__':
    for i in [int(a) for a in sys.argv[1:]]: cv2.imwrite(f'/tmp/fix/o7/{i:03d}.png',frame(i))
