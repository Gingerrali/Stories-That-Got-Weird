# Clip 39: put a plain smooth chest over the tie (frames 144-239); chin, hands and table stay
from u import *
from scipy.ndimage import gaussian_filter1d as g1, map_coordinates
import sys
v=load(39); o=v.copy(); z_=np.load(W+'tie.npz'); E_,C,B_,X,YS=[z_[k] for k in ('E','C','B','X','YS')]
ss=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
rng=np.random.default_rng(3)
for f in range(144,240):
    i=f-144; img=v[f].astype(float); x0=X[f-144]; c=lambda x: np.polyval(C[i],x-x0); t=lambda x: np.polyval(B_[i],x-x0)
    ys=np.arange(174,258); Er=np.interp(ys,YS,E_[i])
    d=ys-c(x0); H=t(x0)-c(x0)
    kn=1-ss((d-18)/8)                       # rows with the knot, which sticks out to the left
    xl=Er-6-5*kn; xr=Er+25
    # colours left and right of the tie, read at the same height between the chin and the table
    xs=np.arange(int(xl.min())-6,int(xr.max())+7); Y,Xg=np.meshgrid(ys,xs,indexing='ij')
    U=(Y-c(Xg))/(t(Xg)-c(Xg)); un=np.linspace(-.12,1.08,140)
    def side(xb,sgn):
        S=np.zeros((len(un),3)); 
        for w in range(4):
            yy=c(xb)+un*(t(xb)-c(xb)); 
            xx=np.interp(yy,ys,xb_row)+sgn*w
            yy2=c(xx)+un*(t(xx)-c(xx))
            S+=np.stack([map_coordinates(img[:,:,k],[yy2,xx],order=1,mode='nearest') for k in range(3)],1)/4
        return g1(S,2.2,0,mode='nearest')
    xb_row=xl; Lc=side(float(np.interp(c(x0)+H/2,ys,xl)),-1); xb_row=xr; Rc=side(float(np.interp(c(x0)+H/2,ys,xr)),1)
    w=ss((Xg-xl[:,None])/(xr-xl)[:,None])[...,None]
    LL=np.stack([np.interp(U,un,Lc[:,k]) for k in range(3)],2); RR=np.stack([np.interp(U,un,Rc[:,k]) for k in range(3)],2)
    F=LL*(1-w)+RR*w; F+=g1(rng.normal(0,.9,F.shape[:2]),.7,1)[...,None]
    dc=Y-c(Xg); dt=t(Xg)-Y
    a=np.clip((Xg-xl[:,None]+1)/3,0,1)*np.clip((xr[:,None]+1-Xg)/3,0,1)*np.clip((dc+3.5)/2,0,1)*np.clip((dt+2)/2,0,1)
    reg=img[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; reg[:]=reg*(1-a[...,None])+F*a[...,None]
    o[f]=np.clip(img+.5,0,255).astype(np.uint8)
np.save(W+'o39.npy',o)
t=[]
for f in (144,145,146,147,150,158,170,188,196,204,214,239):
    x0=int(X[f-144]); t.append(crop(o[f],(174,262,x0-45,x0+55),5,1.8,110,False))
sheet(t,4,W+'a.png')
sheet([crop(o[f],(0,360,0,640),1,1,0,False) for f in (144,146,158,188,204,239)],2,W+'b.png')
