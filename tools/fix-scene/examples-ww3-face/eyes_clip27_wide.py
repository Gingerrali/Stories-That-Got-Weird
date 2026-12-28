"""Clip 27, last shot (frames 170-239): both brows out, the white eyeball of the first three frames back to a plain dark oval."""
from load import *
from scipy import ndimage as nd
from scipy.interpolate import RBFInterpolator
v=np.load('v27.npy'); out=np.load('o27.npy').astype(np.float32)
yy,xx=np.mgrid[0:360,0:640].astype(float)
F=list(range(170,240)); P=[]
for i in F:
    L=v[i][130:200,425:490].astype(float).mean(2); l,n=nd.label(L<95); b=None
    for k in range(1,n+1):
        A=(l==k).sum(); c=nd.center_of_mass(l==k)
        if 80<=A<=101 and (b is None or c[1]>b[0]): b=(c[1],c[0])
    P.append((b[0]+425,b[1]+130) if b and i>=173 else (np.nan,np.nan))
P=np.array(P); P[0]=(475.5,151.8); P[1]=(474.5,152.0); P[2]=(473.0,152.3); assert not np.isnan(P).any()
P=np.r_[P[:12],nd.gaussian_filter1d(P,.8,axis=0,mode='nearest')[12:]]
el=lambda cx,cy,rx,ry:((xx-cx)/rx)**2+((yy-cy)/ry)**2<1
def skin(o,mask,near=8):
    L=o.mean(2); bad=nd.binary_dilation(L<125,np.ones((3,3)),iterations=2)
    ring=nd.binary_dilation(mask,iterations=near)&~nd.binary_dilation(mask,iterations=1)&~bad; p=np.argwhere(ring); q=np.argwhere(mask)
    f=RBFInterpolator(p.astype(float),o[p[:,0],p[:,1]],kernel='thin_plate_spline',smoothing=20.); r=o.copy(); r[q[:,0],q[:,1]]=f(q.astype(float)); return r
SP=None
def near_eye(o,i,cx,cy):
    global SP
    m=el(cx,cy,10.5,11)|el(cx+1,cy-11,15,9.5); s=skin(o,m)
    a=np.clip(nd.gaussian_filter(nd.binary_erosion(m,iterations=1).astype(float),.8),0,1); a[nd.binary_erosion(m,iterations=3)]=1; r=o*(1-a[...,None])+s*a[...,None]
    d=np.sqrt(((xx-cx)/8.2)**2+((yy-cy)/8.6)**2); l_,_n=nd.label((o.mean(2)<112)&(d<1.15)); kk=l_[int(round(cy)),int(round(cx))]; ds=nd.distance_transform_edt(l_!=kk) if kk else d*9; w=(np.clip((2.3-ds)/1.3,0,1)*np.clip((1.25-d)*5,0,1))[...,None]
    if i>=173: q=np.clip(o/np.maximum(s,1),0,1); mul=1+(q-1)*w
    else:
        px,py,qq=SP; mul=np.stack([nd.map_coordinates(qq[...,j],[yy-cy+py,xx-cx+px],order=1,mode='nearest') for j in range(3)],-1)
    return r*mul,(cx,cy,mul)
def edge_row(L,y,x0,x1):
    r=L[y,x0:x1]; k=np.where(r>120)[0]
    if not len(k) or k[0]==0: return np.nan
    k=k[0]; return x0+k-(r[k]-120)/(r[k]-r[k-1])
def far_brow(o,cx,cy,t):
    L=o.mean(2); x0,x1=int(cx-52),int(cx-8); c=int(round(cy)); bot=-17 if t<=178 else (-16 if t<=180 else -15)
    ys=[c+k for k in list(range(-52,-28))+list(range(0,8))]; e=np.array([edge_row(L,y,x0,x1) for y in ys]); g=~np.isnan(e); ys=np.array(ys)[g]; e=e[g]; w=np.ones(len(e))
    for _ in range(8):
        k=np.polyfit(ys-c,e,3,w=w); rs=np.abs(np.polyval(k,ys-c)-e); w=1/(1+(rs/.6)**2)
    U=np.arange(-8,11.01,.25); xe=lambda y:np.polyval(k,y-c)
    prof=lambda y:np.stack([np.interp(xe(y)+U,np.arange(640),o[y,:,j]) for j in range(3)],-1)
    top=c-28; Pt=np.mean([prof(y) for y in (top-3,top-2,top-1)],0); r=o.copy()
    for y in range(top,c+bot+1):
        cur=prof(y); off=(cur[-9:].mean(0)-Pt[-9:].mean(0)); X=np.arange(int(xe(y))-7,int(xe(y))+11); u=X-xe(y)
        bgoff=(cur[:9].mean(0)-Pt[:9].mean(0))
        n=np.stack([np.interp(u,U,Pt[:,j]) for j in range(3)],-1)+np.where(u[:,None]>0,off*np.clip(u/8,.55,1)[:,None],bgoff)
        a=(np.clip((9.5-u)/2.5,0,1)*np.clip((u+7)/2,0,1))[:,None]
        f=min(1,(y-top+1)/2,(c+bot+2-y)/1.5); a=a*max(0,min(1,f)); r[y,X]=o[y,X]*(1-a)+n*a
    return r,rs.max()
R=[None]*70; E=[]
for n in list(range(3,70))+[2,1,0]:
    i=F[n]; o=v[i].astype(float); cx,cy=P[n]; o,sp=near_eye(o,i,cx,cy)
    if i==173: SP=sp
    o,e=far_brow(o,cx,cy,i); E.append(round(float(e),1)); out[i]=o
print('edge fit',E)
o=np.clip(np.rint(out),0,255).astype(np.uint8); np.save('o27b.npy',o)
save(sheet([o[i][115:185,400:490] for i in (170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,186,188,191,196,203,210,218,225,239)],6),'y4.png',4)
d=np.abs(o[1:].astype(int)-o[:-1])[:,115:185,400:490].mean((1,2,3)); e=np.abs(v[1:].astype(int)-v[:-1])[:,115:185,400:490].mean((1,2,3)); print(d[170:].round(1).tolist()); print(e[170:].round(1).tolist())

save(sheet([o[i][60:330,330:640] for i in (170,176,183,200,239)]+[v[i][60:330,330:640] for i in (170,176,183,200,239)],5),'y5.png',1.5)
