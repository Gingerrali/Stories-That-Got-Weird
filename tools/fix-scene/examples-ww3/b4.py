import cv2,numpy as np,os,sys
import scipy.sparse as sp, scipy.sparse.linalg as sl
from b1 import L
from b2 import P
from b3 import pts
os.makedirs('/tmp/fix/o7',exist_ok=True)
X0,Y0,X1,Y1=440,196,640,360; H,Wd=Y1-Y0,X1-X0
yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32)
ss=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
def poly(p,blur=.45):
    S=4; m=np.zeros((H*S,Wd*S),np.uint8); q=((np.array(p)+.5-[X0,Y0])*S*16).astype(np.int32)
    cv2.fillPoly(m,[q],255,cv2.LINE_AA,4); m=cv2.resize(m,(Wd,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    return cv2.GaussianBlur(m,(0,0),blur) if blur else m
def dist(p):   # distance to a polyline
    S=4; m=np.full((H*S,Wd*S),255,np.uint8); q=((np.array(p)+.5-[X0,Y0])*S*16).astype(np.int32)
    cv2.polylines(m,[q],False,0,1,cv2.LINE_8,4); return cv2.resize(cv2.distanceTransform(m,cv2.DIST_L2,5)/S,(Wd,H),interpolation=cv2.INTER_AREA)
def lap(img,unk,dom):
    unk=unk&dom; idx=-np.ones(unk.shape,int); idx[unk]=np.arange(unk.sum()); n=unk.sum(); I=[];J=[];V=[]; dg=np.zeros(n); b=np.zeros((n,3)); r,c=np.nonzero(unk)
    for dr,dc in((0,1),(0,-1),(1,0),(-1,0)):
        rr,cc=r+dr,c+dc; ok=(rr>=0)&(rr<H)&(cc>=0)&(cc<Wd); ok[ok]&=dom[rr[ok],cc[ok]]
        a=idx[r[ok],c[ok]]; q=idx[rr[ok],cc[ok]]; np.add.at(dg,a,1); u=q>=0
        I.append(a[u]);J.append(q[u]);V.append(-np.ones(u.sum())); np.add.at(b,a[~u],img[rr[ok],cc[ok]][~u])
    A=sp.csr_matrix((np.concatenate(V+[dg+1e-6]),(np.concatenate(I+[np.arange(n)]),np.concatenate(J+[np.arange(n)]))),shape=(n,n)).tocsc()
    s=sl.splu(A); o=img.copy(); o[unk]=np.stack([s.solve(b[:,k]) for k in range(3)],-1); return o
def rm(im,x,y): return cv2.remap(im,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def xat(p,y): p=np.array(p); o=np.argsort(p[:,1]); return np.interp(y,p[o,1],p[o,0])
rng=np.random.default_rng(3)
SH=None
def frame(i,dbg=False):
    global SH
    full=L(i); I=full[Y0:Y1,X0:X1].copy(); n=i-84; Q={k:pts(n,v) for k,v in P.items()}
    row=np.arange(Y0,Y1); Lc=xat(Q['left'],row)[:,None]; Rc=xat(Q['right'],row)[:,None]
    # ---- background under knot/strings (left) and ball/strings (right)
    s=17; k=np.interp(yy,[299,312,336],[.42,.52,.76]); a=rm(I,xx-s-X0,yy+s*k-Y0); b=rm(I,xx-X0,yy-9-Y0); t=ss((yy-297.5)/2.5)[...,None]
    bgl=b*(1-t)+a*t
    if SH is None:
        best=None
        for sx in range(12,30):
            for sy in range(-6,7):
                w=((xx>602)&(xx<609)&(yy>290)&(yy<352))|((xx>590)&(xx<601)&(yy>284)&(yy<294))
                e=np.abs(rm(I,xx+sx-X0,yy+sy-Y0)-I)[w].mean()
                if best is None or e<best[0]: best=(e,sx,sy)
        SH=best; print('cart shift',best)
    bgr=rm(I,xx+SH[1]-X0,yy+SH[2]-Y0)
    ml=ss((yy-289)/2)*ss((346-yy)/3)*ss((xx-(Lc-16))/2)*(xx<Lc+3)
    mr=ss((yy-290)/2.5)*ss((603.5-xx)/3)*(xx>Rc-3)
    B=I*(1-ml[...,None])+bgl*ml[...,None]; B=B*(1-mr[...,None])+bgr*mr[...,None]
    # ---- body layer: thin seams first
    top=np.maximum(ss((yy-215)/4),ss((534-xx)/5))*1.15
    F=(dist(Q['arc'])<2.0+1.2*top)|(dist(Q['side'])<3.2)|(dist(Q['bib'])<2.6)
    rl=xat(Q['rline'][2:],row)[:,None]; F|=(xx>rl-4.2)&(yy>219)&(yy<301)
    F|=(dist(Q['rline'])<2.4+ss((yy-214)/4))
    F|=(xx>Rc-15)&(yy>296)&(yy<318)
    F|=(xx>Rc-3.2)&(yy>296)
    F|=(xx<Lc+3.5+4.5*((yy>227)&(yy<241)))&(yy>226)&(yy<246)
    dom=(xx>Lc-3)&(xx<Rc+3)&(yy>205)
    dom&=~((yy<300)&(xx>Rc-.9))
    arm=poly(np.vstack([Q['arm'],[[700,362],[700,232]]]),0)
    G=lap(I,F,dom)
    # ---- lower torso: carry the clean shading of the upper torso down
    Ax=xat(Q['arm'],row); a308=np.interp(308,row,Ax); A0=np.where(row<308,Ax,a308+.02*(row-308))[:,None]
    Gs=cv2.GaussianBlur(G,(0,0),1.0); u=np.linspace(0,1,90)[None]; R=np.arange(254,270)
    pl=np.interp(R,row,Lc[:,0])[:,None]+2.2; pr=np.interp(R,row,A0[:,0])[:,None]-.4
    prof=rm(Gs,pl+(pr-pl)*u-X0,np.repeat(R[:,None],90,1)-Y0).mean(0)
    pp=np.pad(prof,((12,12),(0,0)),mode='edge'); prof=cv2.GaussianBlur(pp[None],(0,0),3)[0][12:-12]
    U=np.clip((xx-(Lc+2.2))/((A0-.4)-(Lc+2.2)),0,1)*89
    low=np.dstack([np.interp(U,np.arange(90),prof[:,c]) for c in range(3)])
    low*=(1-.05*ss((yy-285)/70))[...,None]
    d=dist(Q['arm']); low*=(1-(.13*np.exp(-d/2.6)+.05*np.exp(-d/8))*ss((yy-308)/8))[...,None]
    low*=(1-.10*np.exp(-np.maximum(xx-Lc,0)/2.0))[...,None]
    t=ss((yy-259)/20)[...,None]; G=np.where(((xx<A0+1)|(yy>318))[...,None],G*(1-t)+low*t,G) if False else G
    tors=poly(np.vstack([Q['left'][8:],[[Q['left'][-1][0],366],[Q['arm'][-1][0],366]],Q['arm'][::-1][:-3]]),.5)
    G2=G*(1-t)+low*t
    # ---- compose
    out=B.copy()
    body=poly(np.vstack([Q['left'],[[Q['left'][-1][0],366],[Q['right'][-1][0],366]],Q['right'][::-1]]),.5)[...,None]
    BL=G.copy()                                            # body incl. arm
    # zones where the contour is new
    zl=(ss((yy-226)/2)*ss((247-yy)/3)*(xx<Lc+9)*(xx>Lc-5))[...,None]
    zr=(ss((yy-289)/4)*(xx>Rc-6))[...,None]
    comp=B*(1-body)+BL*body
    keep=np.maximum(zl*(xx<Lc+9)[...,None],zr)
    out=np.where(keep>0,out*(1-keep)+(np.maximum(body,0)*BL+(1-body)*B)*keep,out)
    Fm=cv2.GaussianBlur((F&dom).astype(np.float32),(0,0),.6)[...,None]*(1-keep)
    out=out*(1-Fm)+G*Fm
    # torso patch (behind the arm/hand)
    w=tors[...,None]*ss((yy-259)/20)[...,None]*ss((362-yy)/2)[...,None]
    out=out*(1-w)+G2*w
    # left contour of the lower torso over the new background
    zl2=(ss((yy-287)/2)*ss((349-yy)/4)*(xx<Lc+3)*(xx>Lc-3))[...,None]
    out=out*(1-zl2)+(G2*body+B*(1-body))*zl2
    ch=np.abs(out-I).max(-1)>1.5; nz=cv2.GaussianBlur(rng.normal(0,1.3,(H,Wd)).astype(np.float32),(0,0),.7)
    out+=(nz*cv2.GaussianBlur(ch.astype(np.float32),(0,0),1))[...,None]
    full[Y0:Y1,X0:X1]=out; return np.clip(full,0,255).round().astype(np.uint8)
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1:]] or range(84,156)
    SH=(0,17,1)
    for i in ids: cv2.imwrite(f'/tmp/fix/o7/{i:03d}.png',frame(i))
