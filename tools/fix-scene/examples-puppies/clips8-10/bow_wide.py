"""Puppies, клип 8, общият план (кадри 0-110): панделката и линията на колана отпред се запълват гладко от плата около тях.
Пуска се след bow_track.py (knot.npy) и bow_close.py (ob.npy) -> ob2.npy"""
import sys
from load import *
from scipy.ndimage import gaussian_filter,binary_dilation
import scipy.sparse as sp
from scipy.sparse.linalg import splu
v=np.load('v.npy'); P=np.load('knot.npy'); W,H=80,62
def hole(X,Y,t):
    r=np.interp(t,[47,52],[-4.5,-11.5]); top=np.interp(X,[-14,12,15],[-10.5,-10.5 if t>=52 else -8.5,r]); bot=np.interp(X,[11.5,14.5],[18.5,3.])
    lf=np.interp(Y,[-10,0,10,20],[-12.5,-14,-14.5,-14.5]); return (X>=lf)&(X<=24)&(Y>=top)&(Y<=bot)
def fix(t):
    kx,ky=P[t]; x0,y0=int(round(kx))-34,int(round(ky))-24; q=v[t,y0:y0+H,x0:x0+W].astype(float); yy,xx=np.mgrid[y0:y0+H,x0:x0+W]; X,Y=xx-kx,yy-ky
    h=hole(X,Y,t); l=q.mean(2); ring=binary_dilation(h,iterations=4)&~h; med=np.median(l[ring]); s=ring&(np.abs(gaussian_filter(l,.7)-med)<14); m=h|s
    idx=-np.ones(m.shape,int); n=m.sum(); idx[m]=np.arange(n); R=[]
    for a,c in ((idx[:,:-1],idx[:,1:]),(idx[:-1],idx[1:])):
        ok=(a>=0)&(c>=0); r=np.arange(ok.sum()); R.append(sp.csr_matrix((np.r_[np.ones(len(r)),-np.ones(len(r))],(np.r_[r,r],np.r_[a[ok],c[ok]])),shape=(len(r),n)))
    G=sp.vstack(R); w=np.where(s[m],.08,1e-7); lu=splu((G.T@G+sp.diags(w)).tocsc()); f=q.copy()
    for c in range(3): z=lu.solve(w*q[...,c][m]); f[...,c][m]=np.where(h[m],z,q[...,c][m])
    a=np.clip(gaussian_filter(h.astype(float),.8)*2-.75,0,1)*h; a=a[...,None]
    o=v[t].copy(); o[y0:y0+H,x0:x0+W]=np.clip(np.rint(q*(1-a)+f*a),0,255); return o
T=[int(a) for a in sys.argv[1:]] or range(111)
o=np.load('ob.npy') 
for t in T: o[t]=fix(t)
if len(sys.argv)>1:
    E=lambda im:np.clip((im.astype(float)-135)*3+128,0,255); c=lambda z,t:z[t,120:235,405:485]
    save(sheet([c(o,t) for t in T]+[E(c(o,t)) for t in T],len(T)//2),'w.png',4)
else: np.save('ob2.npy',o)
