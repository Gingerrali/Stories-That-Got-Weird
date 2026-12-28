"""Clip 26: the beige sleeve on the paper cup turns plain white (as in clip 27)."""
from load import *
from scipy import ndimage as nd
v=np.load('v26.npy'); out=v.copy()
BOX=lambda i:(215,275,340,470) if i<71 else ((240,360,180,300) if i<194 else (220,290,370,480))
G=np.full((240,5),np.nan); keep={}
for i in range(240):
    y0,y1,x0,x1=BOX(i); o=v[i,y0:y1,x0:x1].astype(float); L=o.mean(2)
    c=nd.gaussian_filter(o[...,0]-o[...,2],.5)/np.maximum(nd.gaussian_filter(L,.5),40)
    m=nd.binary_opening((c>.065)&(L>70),np.ones((3,3))); l,n=nd.label(m)
    if not n: continue
    A=np.asarray(nd.sum(m,l,range(1,n+1))); s=l==1+int(np.argmax(A))
    if A.max()<20: continue
    b=nd.binary_propagation(s,mask=nd.binary_opening((c>.04)&(L>60),np.ones((2,2)))); keep[i]=(c,b)
    ys,xs=np.where(s); sl=nd.find_objects(s.astype(int))[0]; c0,c1=int(np.percentile(xs,25)),int(np.percentile(xs,75))+1
    if A.max()>90:
        dn=o[sl[0].stop+2:sl[0].stop+5,c0:c1].reshape(-1,3); up=o[max(0,sl[0].start-5):sl[0].start-2,c0:c1].reshape(-1,3); wh=(np.median(dn,0)+np.median(up,0))/2; be=np.median(o[nd.binary_erosion(s)],0)
        G[i]=np.r_[wh/be,(wh[0]-wh[2])/wh.mean(),(be[0]-be[2])/be.mean()]
for a,b in ((0,71),(71,194),(194,240)):
    t=np.arange(a,b); ok=~np.isnan(G[a:b,0]); print(a,'gain, white, beige',np.nanmedian(G[a:b],0).round(3),ok.sum())
    for j in range(5): G[a:b,j]=nd.gaussian_filter1d(nd.median_filter(np.interp(t,t[ok],G[a:b,j][ok]),15,mode='nearest'),6,mode='nearest')
for i,(c,b) in keep.items():
    y0,y1,x0,x1=BOX(i); o=v[i,y0:y1,x0:x1].astype(float); g=G[i]; zone=nd.gaussian_filter(nd.binary_dilation(b,np.ones((3,3)),iterations=3).astype(float),.7)
    w=np.clip((c-g[3])/(g[4]-g[3]),0,1)*zone; r=o*(1+w[...,None]*(g[:3]-1))
    for x in np.where(b.any(0))[0]:             # thin rim lines above and below the sleeve
        y=np.where(b[:,x])[0]
        if y[-1]-y[0]<5: continue
        for a,e in ((y[0]-3,y[0]+3),(y[-1]-3,y[-1]+3)):
            if a<0 or e>=len(r) or min(r[a,x].mean(),r[e,x].mean())<85: continue
            t=np.linspace(0,1,e-a+1)[1:-1,None]; r[a+1:e,x]=r[a,x]*(1-t)+r[e,x]*t
    L=r.mean(2); cr=(r[...,0]-r[...,2])/np.maximum(L,30); k=(np.clip((cr-g[3]-.005)/.02,0,1)*zone)[...,None]; tint=np.array([1+g[3]/2,1.0,1-g[3]/2])
    r=r*(1-k)+L[...,None]*tint*k; out[i,y0:y1,x0:x1]=np.clip(np.rint(r),0,255)
print('without sleeve',[i for i in range(240) if i not in keep]); np.save('o26.npy',out)
def crop(a,i):
    if 71<=i<194: return a[i][262:322,185:295] if i<140 else a[i][275:335,185:295]
    return a[i][BOX(i)[0]:BOX(i)[0]+60,(340 if i<71 else 370):(340 if i<71 else 370)+110]
I=(0,40,69,70,80,120,160,193,194,200,205,210,212,214,216,218,221,224,228,239); save(sheet([crop(out,i) for i in I],5),'y26.png',3.6)
