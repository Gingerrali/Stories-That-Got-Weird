from load import *
from scipy.ndimage import gaussian_filter,binary_opening,binary_dilation,label,distance_transform_edt,gaussian_filter1d
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from multiprocessing import Pool
v=np.load('v5.npy',mmap_mode='r')
yy,xx=np.mgrid[0:360,0:640]
def fill(im,hole,src,lam=1e-4):
    'гладко запълване на hole по пикселите src около него'
    m=hole|src; idx=-np.ones(m.shape,int); idx[m]=np.arange(m.sum()); n=m.sum(); R=[]
    for a,b in ((idx[:,:-1],idx[:,1:]),(idx[:-1],idx[1:])):
        ok=(a>=0)&(b>=0); r=np.arange(ok.sum()); R.append(sp.csr_matrix((np.r_[np.ones(len(r)),-np.ones(len(r))],(np.r_[r,r],np.r_[a[ok],b[ok]])),shape=(len(r),n)))
    G=sp.vstack(R); w=np.where(src[m],1.,1e-7); lu=splu((G.T@G+sp.diags(w)).tocsc()); o=im.copy()
    for c in range(3): o[...,c][m]=np.where(hole[m],lu.solve(w*im[...,c][m]),im[...,c][m])
    return o
def board(i):
    'надписът PEANUT: само светлите пиксели в полето над рисунката'
    im=v[i,96:122,424:486].astype(np.float32); y=im.mean(2); bg=np.median(y[10:16]); t=i/86
    Yb,Xb=np.mgrid[96:122,424:486]
    top=103.0-(Xb-433)*.039; bot=np.where(Xb<440+2*t,115.2,113.6)-1.0*t      # под рамката / над рисунката
    zone=(Yb>=top)&(Yb<=bot)&(Xb>=430+2*t)&(Xb<=479+2*t)
    br=zone&(y>bg+5); hole=binary_dilation(br,iterations=1)&zone; src=(zone|((Yb>=top)&(Yb<=bot)))&~hole&(y<bg+9)
    return fill(im,hole,src)
disk=lambda r: np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r+.3
from scipy.ndimage import binary_closing,binary_fill_holes
def eyes(i):
    'чертичките над очите: кожата около окото се изглажда, окото остава'
    im0=v[i].astype(np.float32); r=im0.copy(); lum0=im0.mean(2); white=(lum0>150)&(np.ptp(im0,axis=2)<30)
    dark=binary_closing(lum0<125,disk(2)); dark[:85]=0; dark[178:]=0; dark[:,:215]=0; dark[:,445:]=0
    lb,n=label(dark); k_=0
    for k in range(1,n+1):
        p=lb==k; a=p.sum()
        if a<60: continue
        w=np.ptp(xx[p])+1; h=np.ptp(yy[p])+1; ring=binary_dilation(p,disk(5))&~binary_dilation(p,disk(3))
        if h<13 or w>42 or h>34 or white[ring].mean()<.8 or np.median(lum0[p])<38: continue          # око = тъмно петно, оградено само с бяло
        q0=binary_opening(binary_fill_holes(p),disk(int(min(6,h//2-1))))
        if q0.sum()<60: continue
        k_+=1; x0,x1,y0,y1=xx[q0].min(),xx[q0].max(),yy[q0].min(),yy[q0].max(); B=(slice(max(0,y0-22),y1+8),slice(x0-22,x1+23))
        im=im0[B]; q=q0[B]; d=distance_transform_edt(~q); X,YY=xx[B],yy[B]; lum=im.mean(2); mid=(y0+y1)/2
        hl,_=label(lum>120); face=binary_fill_holes((np.ptp(im,axis=2)<30)&(lum>150)|binary_dilation(q,disk(6)))
        hole=(d>1.2)&(YY<mid+2)&(YY>y0-11)&(X>x0-14)&(X<x1+15)&face; bar=binary_dilation(np.ptp(im,axis=2)>22,disk(3)); hole&=~bar; src=~hole&(d>4)&(lum>165)&~bar&face
        f=fill(im,hole,src); al=np.clip((d-1.2)/1.2,0,1)*hole; r[B]=im*(1-al[...,None])+f*al[...,None]
    return r[80:185,200:460],k_
if __name__=='__main__':
    with Pool(4) as p: A=p.map(board,range(87),chunksize=11); E=p.map(eyes,range(112,167),chunksize=7)
    o=np.array(v); q=lambda a:np.clip(np.round(np.stack(a)),0,255).astype(np.uint8); o[:87,96:122,424:486]=q(A); o[112:167,80:185,200:460]=q([e[0] for e in E]); print('очи на кадър',[e[1] for e in E])
    np.save('o5.npy',o)
    c=lambda i:np.clip(o[i,85:215,375:505].astype(float)*1.6,0,255)
    save(sheet([c(i) for i in (0,8,20,40,60,86)],3),'b5n.png',4)
    save(sheet([o[i,80:185,200:460] for i in (110,111,112,113,114,115,116,117,138,139,140,141,142,143,144,145)],4),'e5n.png',2)
    m=[float(np.median(np.sort(v[i,85:178,215:445].mean(2).ravel())[:150])) for i in (130,145,146,148)]; print('тъмното на устата',m)
