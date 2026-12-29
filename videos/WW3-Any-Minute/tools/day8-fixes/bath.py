# Clip 35: remove the soap dish, the wall holder and the soap bottle; the camera is still in both shots, so each shot gets one clean wall
from u import *
from scipy.ndimage import gaussian_filter, gaussian_filter1d as g1, binary_dilation
import numba as nb
v=load(35); o=v.copy(); z_=dict(D1=np.median(v[:91:3],0),D2=np.median(v[91:165:3],0)); Y,X=np.mgrid[0:360,0:640].astype(float)
ss=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
@nb.njit
def laplace(S,known,n):      # smooth fill from the known wall pixels only
    h,w=S.shape
    for it in range(n):
        for y in range(h):
            for x in range(w):
                if known[y,x]: continue
                a=0.;c=0
                if y>0: a+=S[y-1,x];c+=1
                if y<h-1: a+=S[y+1,x];c+=1
                if x>0: a+=S[y,x-1];c+=1
                if x<w-1: a+=S[y,x+1];c+=1
                S[y,x]+=1.7*(a/c-S[y,x])
def hp(a,s): return a-g1(a,s,0,mode='nearest')
def plate(D,box,hole,wall,vrows,hcols,slope=0.):
    """box y0,y1,x0,x1; hole = what is repainted; wall = clean wall used as the edge; vrows/hcols = where the grout lines are read"""
    y0,y1,x0,x1=box; C=D[y0:y1,x0:x1]; H=hole[y0:y1,x0:x1]; Wm=wall[y0:y1,x0:x1]&~H
    vl=hp(D[vrows[0]:vrows[1],x0:x1].mean(0),6) if vrows else np.zeros((x1-x0,3)); hl=hp(D[y0:y1,hcols[0]:hcols[1]].mean(1),6) if hcols else np.zeros((y1-y0,3))
    xc=(hcols[0]+hcols[1])/2 if hcols else 0; yy,xx=np.mgrid[y0:y1,x0:x1].astype(float)
    P=C.copy()
    for k in range(3):
        lines=np.interp(yy-slope*(xx-xc),np.arange(y0,y1),hl[:,k])+vl[:,k][None]
        low=gaussian_filter((C[:,:,k]-lines)*Wm,2)/np.maximum(gaussian_filter(Wm*1.,2),1e-3)
        S=np.where(Wm,low,low[Wm].mean()); laplace(S,Wm,1500)
        P[:,:,k]=np.where(H,S+lines,C[:,:,k])
    return P
def rect(y0,y1,x0,x1): return (Y>=y0)&(Y<y1)&(X>=x0)&(X<x1)
SHOTS=[]
D1,D2=z_['D1'],z_['D2']
# shot 1: dish, bottle at the left edge
SHOTS.append((0,91,D1,[
  ((176,267,214,332),rect(191,263,227,309)&~((X>288)&(Y<226)),rect(176,263,216,330)&~((X>280)&(X<313)&(Y>222)),(177,189),(314,330),0.,(297,246,8.,16,1.9,.9)),
  ((186,277,0,24),rect(206,275,0,13),rect(186,206,0,24)|rect(206,274,14,19),(188,204),(14,18),0.,None),
  ]))
SHOTS.append((91,240,D2,[
  ((176,267,266,350),rect(190,266,279,338),rect(176,263,268,346)&~((X>334)&(Y>222)),(177,188),(340,345),0.,(301,246,9.,16.5,1.35,.5)),
  ((186,272,40,96),rect(204,268,57,86),rect(186,262,44,96)&~(rect(200,272,40,57)),(188,203),(86,89),0.,None),
  ]))
rngs=[]
for a,b,D,items in SHOTS:
    PL=D.copy(); HM=np.zeros((360,640)); FM=np.zeros((360,640))
    for box,hole,wall,vr,hc,sl,fl in items:
        P=plate(D,box,hole,wall,vr,hc,sl); y0,y1,x0,x1=box; h=hole[y0:y1,x0:x1]; PL[y0:y1,x0:x1][h]=P[h]
        HM=np.maximum(HM,gaussian_filter(hole.astype(float),.6)*binary_dilation(hole,iterations=1))
        if fl: cx,cy,rx,ry,q,w=fl; FM=np.maximum(FM,ss((q-np.sqrt(((X-cx)/rx)**2+((Y-cy)/ry)**2))/w))
    rngs.append((a,b,D,PL,HM,FM))
# wall holder beside grandpa's head: x limits per shot (holder's right end, door frame)
HK={0:(530.5,540,(118,164)),91:(566.5,571,(118,164))}
def head(c,x0,x1):           # circle through the head's right edge, read above and below the holder
    l=c.mean(2); pts=[]
    for y in list(range(92,115))+list(range(153,166)):
        r=g1(l[y,x0:x1],.6); d=np.diff(r); p=int(np.argmin(d)); 
        if d[p]>-9: continue
        hi,lo=r[max(p-3,0)],r[min(p+4,len(r)-1)]; m=(hi+lo)/2
        q=np.where((r[:-1]>=m)&(r[1:]<m))[0]
        if len(q): q=q[-1]; pts.append((y,x0+q+(r[q]-m)/(r[q]-r[q+1])))
    P=np.array(pts); w=np.ones(len(P))
    for _ in range(10):
        A=np.stack([2*P[:,1],2*P[:,0],np.ones(len(P))],1); s=np.linalg.lstsq(A*w[:,None],(P[:,0]**2+P[:,1]**2)*w,rcond=None)[0]
        R=np.sqrt(s[2]+s[0]**2+s[1]**2); e=np.abs(np.hypot(P[:,1]-s[0],P[:,0]-s[1])-R); w=1/(1+(e/.7)**2)
    return s[0],s[1],R,np.median(e)
def hookplate(a,D):
    xr,xd,(ya,yb)=HK[a]; x0,x1,y0,y1=int(xd)-46,int(xd)-1,100,172; hc=head(D,x0-6,int(xd)-2)
    C=D[y0:y1,x0:x1]; yy,xx=np.mgrid[y0:y1,x0:x1].astype(float); out=np.hypot(xx-hc[0],yy-hc[1])>hc[2]+2.5
    hole=(yy>=ya)&(yy<yb)&(xx<xr+1)&((yy<150)|(xx>(502 if a==0 else 536))); known=out&~hole; P=C.copy()
    band=out[:14].all(0); vl=hp(np.where(band[:,None],D[y0:y0+14,x0:x1].mean(0),D[y0:y0+14,x0:x1][:,band].mean((0,1))),4)*band[:,None]
    vl[:np.argmax(band)+4]=0
    for k in range(3):
        low=gaussian_filter((C[:,:,k]-vl[:,k])*known,1.2)/np.maximum(gaussian_filter(known*1.,1.2),1e-3); S=np.where(known,low,low[known].mean()); laplace(S,known,1500)
        P[:,:,k]=np.where(known,C[:,:,k],S+vl[:,k])
    return x0,x1,y0,y1,hole,P
HP={a:hookplate(a,D) for a,D in ((0,D1),(91,D2))}
if __name__=='__main__':
    for a,b,D,PL,HM,FM in rngs:
        R=(PL+6)/(D+6); dl=D.mean(2)
        for f in range(a,b):
            c=v[f].astype(float); g=c*0
            new=(c+6)*R-6; occ=ss((np.abs(c.mean(2)-dl)-26)/12)          # a hand or a can passing in front stays
            new=np.where(FM[...,None]>0,new*(1-FM[...,None])+np.maximum(c,PL)*FM[...,None],new)
            m=(HM*(1-occ))[...,None]; o[f]=np.clip(c*(1-m)+new*m+.5,0,255).astype(np.uint8)
        x0,x1,y0,y1,hole,P=HP[a]; hs=np.array([head(v[f].astype(float),x0-6,int(HK[a][1])-2) for f in range(a,b)]); print('head edge',a,(hs[:,0]+hs[:,2]).min().round(1),(hs[:,0]+hs[:,2]).max().round(1),'fit',hs[:,3].max().round(2))
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(float); hm=gaussian_filter(hole.astype(float),.5)*binary_dilation(hole)
        for i,f in enumerate(range(a,b)):
            c=o[f][y0:y1,x0:x1].astype(float); r=np.hypot(xx-hs[i,0],yy-hs[i,1])-hs[i,2]; al=np.clip(r+.6,0,1); inner=np.stack([np.where(r>-1.2,np.roll(c[:,:,k],2,1),c[:,:,k]) for k in range(3)],2)
            new=np.where((r>-1.2)[...,None],inner*(1-al[...,None])+P*al[...,None],c); o[f][y0:y1,x0:x1]=np.clip(c*(1-hm[...,None])+new*hm[...,None]+.5,0,255).astype(np.uint8)
    # a red object on the window sill that vanishes after 0.7 s: the wood above it is carried down, only left of grandpa's head
    for f in range(0,20):
        c=o[f].astype(float); l=c.mean(2); col=g1(c[91:101,379:397],1,0).mean(0)
        ys=np.arange(88,168); e=np.array([(lambda b: b[0]+380 if len(b) else 999)(np.where(l[y,380:440]>118)[0]) for y in ys])*1.
        cx,cy,Rr,_=head(v[f].astype(float),488,538); lc=cx-np.sqrt(np.maximum(Rr**2-(ys-cy)**2,0)); k=(ys>=92)&(ys<112)&(e>380)&(e<440)
        ed=lc+(np.median((e-lc)[k]) if k.sum()>3 else -9)       # the head's circle from its right side, shifted to the left edge above the eye
        for y in range(101,138):
            xe=min(396.,ed[y-88]-1.5)
            for x in range(380,int(np.ceil(xe))):
                w=max(0,min(1,(x-379.2)/1.5,(395-x)/1.5 if xe>=395.9 else 1,xe-x,(y-100)/3)); c[y,x]=c[y,x]*(1-w)+col[x-379]*(1-.12*max(0,(y-128)/9))*w
        o[f]=np.clip(c+.5,0,255).astype(np.uint8)
    np.save(W+'o35.npy',o)
    sheet([crop(o[f],(95,175,480,580),5,1.6,0,False) for f in (5,30,60,88,95,140,175,235)],4,W+'e.png')
    sheet([crop(o[f],(85,155,360,420),6,1.8,0) for f in (0,8,12,14,16,17,18,60)],4,W+'c.png')
    sheet([crop(o[f],(0,360,0,640),1,1.25,0,False) for f in (5,60,95,130,175,235)],2,W+'f.png')
    sheet([crop(o[f],(150,275,195,345),5,1.5,0,False) for f in (5,60)]+[crop(o[f],(150,275,245,395),5,1.5,0,False) for f in (95,130,175,235)],3,W+'c.png')
    sheet([crop(o[f],(170,290,0,120),5,2.4,0,False) for f in (5,95,235)],3,W+'d.png')
