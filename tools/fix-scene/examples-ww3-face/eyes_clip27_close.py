"""Clip 27, close shot (frames 137-169): white eyeballs and brows out, the plain dark oval eyes of frame 134 back, blink kept."""
from load import *
from scipy import ndimage as nd
from scipy.interpolate import RBFInterpolator
v=np.load('v27.npy'); out=v.astype(np.float32).copy()
yy,xx=np.mgrid[0:360,0:640].astype(float)
def dark(f,box):
    y0,y1,x0,x1=box; L=f[y0:y1,x0:x1].astype(float).mean(2); m=L<95; l,n=nd.label(m)
    A=nd.sum(m,l,range(1,n+1)); k=1+int(np.argmax(A)); c=nd.center_of_mass(l==k); return c[1]+x0,c[0]+y0
F=list(range(137,170)); P=[]
for i in F:
    a=dark(v[i],(112,158,298,328)); b=dark(v[i],(112,158,400,440))
    if i>=140: a=(a[0]-.8,a[1]); b=(b[0]+6,b[1])
    P.append(a+b)
P=np.array(P); P[1]=(P[0]+P[2])/2
P=np.r_[P[:3],nd.gaussian_filter1d(P,.7,axis=0,mode='nearest')[3:]]
def skin(o,mask,near=11):
    """fill mask with skin interpolated from a ring of clean skin around it"""
    L=o.mean(2); bad=nd.binary_dilation(L<118,np.ones((3,3)),iterations=2)
    ring=nd.binary_dilation(mask,iterations=near)&~nd.binary_dilation(mask,iterations=1)&~bad
    p=np.argwhere(ring); p=p[::max(1,len(p)//420)]; q=np.argwhere(mask)
    f=RBFInterpolator(p.astype(float),o[p[:,0],p[:,1]],kernel='thin_plate_spline',smoothing=20.); r=o.copy(); r[q[:,0],q[:,1]]=f(q.astype(float)); return r
el=lambda cx,cy,rx,ry:((xx-cx)/rx)**2+((yy-cy)/ry)**2<1
def soft(o,mask):
    r=skin(o,mask); a=np.clip(nd.gaussian_filter(nd.binary_erosion(mask,iterations=1).astype(float),.8)*1.0,0,1)[...,None]
    a[nd.binary_erosion(mask,iterations=3)]=1; return o*(1-a)+r*a
# eye sprites = how much darker frame 134 is than bare skin
ref=v[134].astype(float); RP=[(309.2,144.2),(417.4,143.9)]; spr=[]
for (cx,cy),(rx,ry) in zip(RP,((13,19),(18,19))):
    s=skin(ref,el(cx,cy,rx,ry)); q=np.clip(ref/s,0,1.03); d=np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2); w=np.clip((1-d)*6,0,1)[...,None]; spr.append(1+(q-1)*w)
def eye(o,k,cx,cy,sy):
    rx,ry=RP[k]; c=[ry+(yy-cy)/sy,rx+(xx-cx)]; m=np.stack([nd.map_coordinates(spr[k][...,j],c,order=1,mode='nearest') for j in range(3)],-1); return o*m
SY={137:.42,138:.12,139:.16,140:.55,141:.85,142:.97}
for n,i in enumerate(F):
    lx,ly,rx,ry=P[n]; o=v[i].astype(float)
    if i<140: mL,mR=el(lx,ly+3,14.5,25),el(rx,ry+3,24,26)
    else:
        mL=el(lx,ly,14,21)|el(lx-1,ly-25,17,13)|el(lx-1,ly-16,13,10)|el(lx+9,ly-27,12,11); mR=el(rx,ry,20,21)|el(rx+1,ry-27,24,15)|el(rx,ry-15,19,10)|el(rx+19,ry-20,15,14)
        if i<143: mL|=el(lx,ly-14,16,12)|el(lx,ly+3,14.5,22); mR|=el(rx+2,ry-14,27,14)|el(rx,ry+3,22,23)
    if i==142: M=np.stack([mL|mR]*3,-1); dbg=np.where(M,o*[1,.6,.6],o)
    o=soft(o,mL); o=soft(o,mR); s=SY.get(i,1.)
    o=eye(o,0,lx,ly,s); o=eye(o,1,rx,ry,s); out[i]=o
o=np.clip(np.rint(out),0,255).astype(np.uint8); np.save('o27.npy',o)
save(sheet([o[i][20:260,270:530] for i in (136,137,138,139,140,141,142,144,150,152,160,169)],4),'y1.png',2.2)
save(sheet([dbg[20:260,270:530]],1),'dbg.png',2)

en=lambda a:np.clip((a.astype(float)-nd.gaussian_filter(a.astype(float),(14,14,0)))*7+128,0,255)
save(sheet([en(o[i][60:200,280:470]) for i in (137,138,139,140,141,142,143,145,148,152,160,169)],4),'y2.png',2.5)
