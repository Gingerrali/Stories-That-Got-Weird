import numpy as np, imageio_ffmpeg, os
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from track3 import fit, grid
FF=imageio_ffmpeg.get_ffmpeg_exe()
S=os.environ['CLIP10_WORK'].rstrip('/')+'/'   # работна папка извън репото
V=np.load(S+'V.npy',mmap_mode='r'); H,W=360,640
yy,xx=np.mgrid[0:H,0:W].astype(np.float64)
def mat(q,C):
    a=np.eye(3); a[0,0]=1+q[0]; a[0,1]=q[1]; a[1,1]=1+q[2]
    a[0,2]=C[0]+q[3]*50-a[0,0]*C[0]-a[0,1]*C[1]; a[1,2]=C[1]+q[4]*50-a[1,1]*C[1]; return a
def tracks():
    T=np.load(S+'T3.npy',allow_pickle=True).item()
    CR,CL,CM=np.array([473.,315.]),np.array([350.,315.]),np.array([330.,306.])
    R={k:mat(v[0]*[1,0,1,1,1],CR) for k,v in T['R'].items() if k<=160}
    C2=np.array([524.,335.]); a=fit(160,range(160,201),grid(482,572,308,357,2),C2,0,4000)
    for k in range(161,196): R[k]=mat(a[k][0]*[1,0,1,1,1],C2)@R[160]
    C3=np.array([571.,345.]); b=fit(195,range(195,240),grid(532,628,328,357,2),C3,0,8000)
    for k in range(196,240): R[k]=mat(b[k][0]*[1,0,1,1,1],C3)@R[195]
    M={k:mat(v[0],CM) for k,v in T['M'].items()}; L={k:mat(v[0],CL) for k,v in T['L'].items()}
    M118=np.linalg.inv(M[118]); G={}
    for k in range(44,119):
        m=M[k]@M118; w=np.clip((k-108)/6,0,1); G[k]=(1-w)*m+(w*L[k] if w>0 else 0)
    ks=sorted(G); A=nd.gaussian_filter1d(np.stack([G[k] for k in ks]),1.5,axis=0,mode='nearest')
    return R,{k:A[i] for i,k in enumerate(ks)}
if os.path.exists(S+'RG.npy'): R,G=np.load(S+'RG.npy',allow_pickle=True)
else: R,G=tracks(); np.save(S+'RG.npy',np.array([R,G],dtype=object),allow_pickle=True)
def samp(F,m,order=1):
    n=np.linalg.inv(m); x=n[0,0]*xx+n[0,1]*yy+n[0,2]; y=n[1,0]*xx+n[1,1]*yy+n[1,2]
    if F.ndim==2: return nd.map_coordinates(F,[y,x],order=order,mode='nearest')
    return np.stack([nd.map_coordinates(F[...,c],[y,x],order=order,mode='nearest') for c in range(F.shape[-1])],-1)
def red(f): return (f[...,0]-f[...,1]>40)&(f[...,1]-f[...,2]<20)
def big(m,cx,cy):
    l,n=nd.label(m); return l==l[cy,cx]
def harmonic(D,mask,good,wv=1.0):
    ring=nd.binary_dilation(mask,iterations=2)&~mask&good
    dom=mask|ring; idx=-np.ones((H,W),int); ys,xs=np.nonzero(dom); idx[ys,xs]=np.arange(len(ys)); n=len(ys)
    r=[];c=[];v=[];diag=np.zeros(n); inn=mask[ys,xs]
    for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)):
        y2,x2=ys+dy,xs+dx; ok=(y2>=0)&(y2<H)&(x2>=0)&(x2<W); j=np.where(ok,idx[np.clip(y2,0,H-1),np.clip(x2,0,W-1)],-1)
        u=inn&(j>=0); r+=[np.nonzero(u)[0]]; c+=[j[u]]; wt=wv if dy else 1.0; v+=[-wt*np.ones(u.sum())]; diag[u]+=wt
    diag[~inn]=1; diag+=1e-5
    A=coo_matrix((np.concatenate(v+[diag]),(np.concatenate(r+[np.arange(n)]),np.concatenate(c+[np.arange(n)]))),(n,n)).tocsc()
    b=np.where(inn[:,None],0,D[ys,xs]).astype(np.float64); E=np.zeros((H,W,3),np.float32); E[ys,xs]=splu(A).solve(b); return E
f=np.asarray(V[120],np.float32)
m=big(red(nd.gaussian_filter(f,(.6,.6,0))),470,318); m=nd.binary_fill_holes(m); m=nd.binary_dilation(m,iterations=2)
bow=np.zeros_like(m); bow[290:309,450:480]=True; m|=bow&nd.binary_dilation(m,iterations=3)
low=np.zeros_like(m)
for s in range(1,7): low|=np.roll(m,s,0)
m|=low&(yy>318); MRt=nd.binary_dilation(m,iterations=1).astype(np.float32); MRb=nd.binary_dilation(m,iterations=6).astype(np.float32)
f=np.asarray(V[118],np.float32)
s=big(red(nd.gaussian_filter(f,(.6,.6,0))),350,303); s=nd.binary_fill_holes(s); s=nd.binary_dilation(s,iterations=1); s2=s.copy()
for k in range(1,7): s2|=np.roll(s,k,0)&(yy>309)
SL=nd.gaussian_filter(s2.astype(np.float32),(1.1,.8)); SL=np.where(s,np.maximum(SL,nd.gaussian_filter(s.astype(np.float32),.6)),SL)
def soft(m,k=1.0): return np.clip(nd.gaussian_filter(m.astype(np.float32),k),0,1)
LW=np.array([.299,.587,.114],np.float32)
def lumfit(f,src,mk,good,s=2.5,lim=.9,wv=1.0,cap=9.):
    """fill = src, умножено с плавна поправка само по яркост, взета от ръба"""
    q=np.log((np.maximum(f@LW,0)+4)/(np.maximum(src@LW,0)+4)); g=good&(np.abs(q)<lim)
    D=nd.gaussian_filter(q*g,s)/np.maximum(nd.gaussian_filter(g.astype(np.float32),s),.05)
    C=harmonic(np.repeat(D[...,None],3,-1).astype(np.float32),mk,g,wv)[...,:1]; C=np.clip(C,-cap,cap)
    return (src+4)*np.exp(C)-4
