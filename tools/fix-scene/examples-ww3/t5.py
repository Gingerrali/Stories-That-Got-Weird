import cv2,numpy as np
from t1 import L
from t4 import curve,ys,PL,man
import os
os.makedirs('/tmp/fix/o12',exist_ok=True)
C=[];AB=[]
for i in range(48,146):
    c,a,b=curve(i); C.append(c); AB.append((a,b))
def bil(im,x,y):
    return cv2.remap(im,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
ss=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
rng=np.random.default_rng(1)
for n,i in enumerate(range(48,146)):
    im=L(i); c=C[n]; a,b=AB[n]
    a=int(np.floor(a)); b=int(np.ceil(b))
    Y=np.arange(a-2,b+3); X=np.arange(50,130)
    yy,xx=np.meshgrid(Y,X,indexing='ij'); cx=np.interp(Y,ys,c)[:,None]; d=xx-cx            # distance right of the edge
    # background: clean plate aligned to this frame with a small shift measured on the sand left of the body
    pl=np.zeros_like(im); pl[170:350,40:150]=PL
    ref=(slice(a-6,b+8),slice(46,64)); best=None
    for dy in np.arange(-1.2,1.3,.3):
        for dx in np.arange(-1.2,1.3,.3):
            q=cv2.warpAffine(pl,np.float32([[1,0,dx],[0,1,dy]]),(640,360),flags=cv2.INTER_CUBIC)
            e=np.abs(q[ref]-im[ref]).mean()
            if best is None or e<best[0]: best=(e,q)
    bg=best[1]; off=(im[ref]-bg[ref]).mean((0,1)); bg=bg+off
    # body shading: edge-aligned blend of the clean rows just above and just below
    ya,yb=a-3,b+3; xa=np.interp(ya,ys,c); xb=np.interp(yb,ys,c)
    dd=np.maximum(d,1.6)
    sm=cv2.GaussianBlur(im,(0,0),.8)
    top=bil(sm,xa+dd,np.full_like(dd,ya)); bot=bil(sm,xb+dd,np.full_like(dd,yb))
    t=np.clip((yy-ya)/(yb-ya),0,1)[...,None]; body=top*(1-t)+bot*t
    rim=np.clip(1-(d-0.6)/2.2,0,1)[...,None]*np.clip((t-.25)/.6,0,1)          # soft darker rim towards the underside
    body=body*(1-.10*rim)
    A=np.clip(d+.5,0,1); A=cv2.GaussianBlur(A.astype(np.float32),(0,0),.55)[...,None]
    patch=bg[a-2:b+3,50:130]*(1-A)+body*A
    patch+=cv2.GaussianBlur(rng.normal(0,1.6,patch.shape[:2]).astype(np.float32),(0,0),.7)[...,None]
    # where to use the patch: tail rows, from the sand up to a few px inside the body
    v=ss((yy-(a-2))/3)*ss(((b+2)-yy)/3)
    inn=17 if i<66 else 14 if i<74 else 9
    h=ss((xx-52)/3)*(1-ss((d-inn+5)/5))
    w=(v*h)[...,None]
    out=im.copy(); out[a-2:b+3,50:130]=im[a-2:b+3,50:130]*(1-w)+patch*w
    if i<74:   # leftover underside of the tail (and, at the start, the far hand under it) -> sand
        lo=b-4; hi=b+(17 if i<60 else 9)
        jx=np.interp(np.arange(360),ys,c)
        if i<62: jx=np.minimum(jx,man(i)[2]-.8)
        m=((np.arange(640)[None]<jx[:,None]-.6)&(np.arange(640)[None]>56)).astype(np.float32)
        m*=(ss((np.arange(360)-lo)/2)*ss((hi-np.arange(360))/3))[:,None]
        m=cv2.GaussianBlur(m,(0,0),.6)[...,None]*ss((np.arange(640)-57)/3)[None,:,None]
        out=out*(1-m)+bg*m
    cv2.imwrite(f'/tmp/fix/o12/{i:03d}.png',np.clip(out,0,255).round().astype(np.uint8))
