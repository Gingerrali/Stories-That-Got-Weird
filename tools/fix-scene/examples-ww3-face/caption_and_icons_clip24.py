"""Clip 24: remove the caption under the photo and keep the crossbow and fertilizer icons red once they have lit up."""
import sys; from load import *
from scipy import ndimage as nd
v=np.load(sys.path[0]+'/v.npy'); out=v.astype(np.float32).copy(); N=len(v)
def drone(f):
    a=f.astype(int); red=(a[...,0]>120)&(a[...,0]-a[...,1]>70)&(a[...,0]-a[...,2]>70)
    red=nd.binary_closing(np.pad(red,8),np.ones((7,7)))[8:-8,8:-8]; red[:170]=0; red[:,140:]=0
    l,n=nd.label(red)
    if not n: return None
    A=nd.sum(red,l,range(1,n+1)); s=nd.find_objects(l)[int(np.argmax(A))]
    b=(s[1].start,s[0].start,s[1].stop,s[0].stop)
    return b if A.max()>300 else None
D={i:drone(v[i]) for i in list(range(43,90))+list(range(174,N))}
D[86]=(0,212,24,273); D[87]=(0,214,10,278)  # the red can in the photo is bigger than what is left of the drone icon here
def med(i,lo,hi):
    b=[D[j] for j in range(max(lo,i-3),min(hi,i+4)) if D.get(j)]; return np.median(np.array(b),0)
def caption(i):
    f=v[i].astype(int); L=f.mean(2); br=(L>165)&(f.max(2)-f.min(2)<45); br[:,262:]=0; br[:120]=0
    l,n=nd.label(br); best=None
    for k,s in enumerate(nd.find_objects(l)):
        A=(l[s]==k+1).sum(); w=s[1].stop-s[1].start
        # the strip is wide and solid at its lower edge
        if A>250 and w>12 and (best is None or s[0].stop>best[0]) and not (s[1].start>225 and i<72): best=(s[0].stop,k+1,s)
    if best is None: return None
    c=l==best[1]; s=best[2]; x0,x1=s[1].start,s[1].stop
    # columns of the strip: bottom edge line
    low=[]; 
    for x in range(x0,x1):
        ys=np.where(c[:,x])[0]; low.append(ys.max())
    low=np.array(low); X=np.arange(x0,x1); ok=low>low.max()-14*(1+(x1-x0)/90)
    X,low=X[ok],low[ok]
    for _ in range(6):
        k=np.polyfit(X,low,1); r=low-np.polyval(k,X); g=np.abs(r)<max(1.2,1.5*np.median(np.abs(r)))
        if g.all() or g.sum()<8: break
        X,low=X[g],low[g]
    k=np.polyfit(X,low,1); px0,px1=X.min(),X.max()
    # height of the strip, measured on the clean right-hand part
    H=[]
    for x in range(int(px1-.35*(px1-px0)),px1-5):
        y=int(round(np.polyval(k,x)))-1; h=0
        while br[y-h,x]: h+=1
        H.append(h)
    if not H: return None
    H=np.percentile(H,25)
    yy,xx=np.mgrid[:360,:640]; d=np.polyval(k,xx)-yy
    reg=(d>2.2)&(d<H-1.2)&(xx<=px1-4)&(xx>=(px0+4 if px0>3 else 0))
    dark=reg&(L<np.percentile(L[reg],75)-7); m=nd.binary_dilation(dark,np.ones((5,5)))&reg
    good=reg&~nd.binary_dilation(m,np.ones((3,3)))
    if good.sum()<20: good=reg&~dark
    A=np.c_[xx[good],yy[good],np.ones(good.sum())]
    my,mx=np.where(m)
    for ch in range(3):
        q,*_=np.linalg.lstsq(A,v[i][...,ch][good].astype(float),rcond=None); out[i,my,mx,ch]=q[0]*mx+q[1]*my+q[2]
    return (int(px0),int(px1),round(float(H),1),int(dark.sum()))
def redden(i,x0,y0,x1,y1,red):
    x0,y0,x1,y1=[int(round(t)) for t in (max(0,x0),y0,x1,y1)]
    if x1-x0<3: return
    f=out[i,y0:y1,x0:x1]; L=f.mean(2)
    pad=np.pad(L>74,6); 
    if x0==0: pad[6:-6,:6]=(L[:,:1]>74)
    s=nd.binary_fill_holes(nd.binary_closing(pad,np.ones((3,3)))); s=nd.binary_opening(s,np.ones((5,5)))
    l,n=nd.label(s)
    if not n: return
    s=l==1+int(np.argmax(nd.sum(s,l,range(1,n+1))))
    a=nd.gaussian_filter(s.astype(np.float32),.6)[6:-6,6:-6][...,None]
    G=f[...,1]; g=np.median(G[(G>75)&(G<125)]) if ((G>75)&(G<125)).any() else 100
    t=np.clip((G-g-6)/(205-g-6),0,1)[...,None]
    new=red*(1-t)+np.maximum(f,[232,212,206])*t
    out[i,y0:y1,x0:x1]=f*(1-a)+new*a
cap=[]
for i in range(N):
    if i<97 or i>=174: cap.append((i,caption(i)))
    b=None
    if 43<=i<72: b=med(i,43,72)
    elif 72<=i<90: b=D[i] if D[i] and (i<84 or (D[i][0]==0 and D[i][1]>200)) else None
    elif i>=174: b=med(i,174,N)
    if b is None: continue
    x0,y0,x1,y1=b; s=(y1-y0)/50; f=v[i][int(y0):int(y1),int(x0):int(x1)].astype(int).reshape(-1,3)
    red=np.median(f[f[:,0]-f[:,1]>145],0)
    redden(i,x1-44*s,y0-60*s,x1,y0-7*s,red)
    if i>=174: d=x1-132; redden(i,229+d,147,258+d,196,red)
print('caption pixels',[c for c in cap if c[0]%12==0 or 84<=c[0]<100])
o=np.clip(np.rint(out),0,255).astype(np.uint8); np.save(sys.path[0]+'/o.npy',o)
save(sheet([o[i][78:278,20:290] for i in (0,30,60,72,78,82,84,85,86,88,90,92,94,95,96,174,178,200,220,239)],5),sys.path[0]+'/o.png',1.4)
save(sheet([o[i][78:258,80:260] for i in (60,80,84,86,174,239)],3),sys.path[0]+'/o3.png',3)
