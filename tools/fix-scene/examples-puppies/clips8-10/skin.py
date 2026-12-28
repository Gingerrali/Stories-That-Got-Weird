"""Общите инструменти: гладка кожа вместо петно и образец на око или уста от чист кадър на същия клип."""
import sys
from load import *
from meas import comp
from scipy.ndimage import gaussian_filter,gaussian_filter1d,binary_dilation,binary_erosion,map_coordinates,label
import scipy.sparse as sp
from scipy.sparse.linalg import splu
yy,xx=np.mgrid[0:360,0:640]
el=lambda cx,cy,rx,ry:((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1
def fill(im,hole,ring=5):
    'гладко запълване на дупката по пикселите около нея'
    B=np.where(binary_dilation(hole,iterations=ring+1)); b=(slice(B[0].min(),B[0].max()+1),slice(B[1].min(),B[1].max()+1))
    h=hole[b]; s=binary_dilation(hole,iterations=ring)[b]&~h; p=im[b]; l=p.mean(2); med=np.median(l[s]); s&=(np.abs(l-med)<45)
    m=h|s; idx=-np.ones(m.shape,int); n=m.sum(); idx[m]=np.arange(n); R=[]
    for a,c in ((idx[:,:-1],idx[:,1:]),(idx[:-1],idx[1:])):
        ok=(a>=0)&(c>=0); r=np.arange(ok.sum()); R.append(sp.csr_matrix((np.r_[np.ones(len(r)),-np.ones(len(r))],(np.r_[r,r],np.r_[a[ok],c[ok]])),shape=(len(r),n)))
    G=sp.vstack(R); w=np.where(s[m],.05,1e-7); lu=splu((G.T@G+sp.diags(w)).tocsc()); o=im.copy(); q=o[b]
    for c in range(3):
        z=lu.solve(w*p[...,c][m]); q[...,c][m]=np.where(h[m],z,p[...,c][m])
    return o
def sprite(ref,cx,cy,rx,ry):
    'истинското око като множител спрямо кожата'
    s=fill(ref,el(cx,cy,rx+4,ry+4)); q=np.clip(ref/np.maximum(s,1),0,1.03); d=np.sqrt(((xx-cx)/(rx+2.5))**2+((yy-cy)/(ry+2.5))**2); return 1+(q-1)*np.clip((1-d)*6,0,1)[...,None]
def put(o,S,ref,cx,cy,sy=1.,sx=1.):
    c=[ref[1]+(yy-cy)/sy,ref[0]+(xx-cx)/sx]; return o*np.stack([map_coordinates(S[...,j],c,order=1,mode='constant',cval=1.) for j in range(3)],-1)
def clean(o,hole):
    s=fill(o,hole); a=np.clip(gaussian_filter(binary_erosion(hole).astype(float),.8),0,1); a[binary_erosion(hole,iterations=3)]=1; return o*(1-a[...,None])+s*a[...,None]
def eye(im,box,thr):
    'най-голямото тъмно петно, което не опира в края на прозореца'
    r=[t for t in comp(im,box,thr) if t[1]>box[0] and t[2]<box[2]-1 and t[3]>box[1] and t[4]<box[3]-1]; return r[0] if r else None
