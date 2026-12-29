# Clip 38: frames 9-55. The crossbow and the hand on it come from a true frame (8 or 56) and are fitted to the seller's arm in every frame.
from u import *
from scipy.ndimage import gaussian_filter, gaussian_filter1d as g1, median_filter, minimum_filter, map_coordinates, binary_dilation
v=load(38); o=v.copy(); V=v.astype(np.float32); L=V.mean(3); Y,X=np.mgrid[0:360,0:640].astype(float)
A,B=8,56; ss=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def fit(R,f,box=(226,254,70,152)):
    y0,y1,x0,x1=box; best=None
    for dy in range(-9,10):
        for dx in range(-17,18):
            q=np.abs(L[f][y0:y1,x0:x1]-L[R][y0-dy:y1-dy,x0-dx:x1-dx]).mean()+.02*(abs(dx)+abs(dy))
            if best is None or q<best[0]: best=(float(q),dy,dx)
    return best
F={R:np.array([fit(R,f) for f in range(9,56)]) for R in (A,B)}
if __name__=='__main__':
    for i,f in enumerate(range(9,56)):
        if f<18 or f%5==0 or f>48: print(f,'from 8:',F[A][i].round(1),' from 56:',F[B][i].round(1))
def layer(f,R,d,slide=0.):
    c=V[f].astype(float); r=V[R].astype(float)
    k=(1-ss((Y-248)/22))*ss((X-64-max(0,-slide)*0)/9)   # the fit fades out before the bow and leaves the shelf alone
    k2=ss((Y-236)/14)*(1-ss((Y-260)/13))*ss((X-40)/14)*(1-ss((X-140)/22))   # the hand sliding along the bow
    y0,y1,x0,x1=236,292,28,346
    yy,xx=Y[y0:y1,x0:x1],X[y0:y1,x0:x1]; kk=k[y0:y1,x0:x1]
    H=np.stack([map_coordinates(r[:,:,q],[yy-d[0]*kk,xx-d[1]*kk-slide*k2[y0:y1,x0:x1]],order=1) for q in range(3)],2)
    lr=r.mean(2); sr=r.max(2)-r.min(2); body=((lr>92)&(sr<58))[y0:y1,x0:x1]
    # body brightness of this frame
    num=c[250:260,x0:x1].mean((0,2)); den=r[250:260,x0:x1].mean((0,2)); g=np.where((xx[0]>=150)&(xx[0]<=188),num/den,np.nan)
    gm=np.nanmean(g); G=np.where((xx>=146)&(xx<=194),gm,1.)
    G=gaussian_filter(G,[0,2]); H=np.where((body&(xx>140))[...,None],H*G[...,None],H)
    # where this frame itself is kept: arm above, body to the right until the old bow begins
    keep=1-ss((yy-243)/9)
    l=c.mean(2); s=c.max(2)-c.min(2); T=np.full(x1-x0,250.)
    for x in range(150,346):
        ys=np.arange(256,292); dd=np.where((l[ys,x]<104)|(s[ys,x]>60))[0] if x<194 else np.array([0 if x>205 else 6])
        T[x-x0]=(ys[dd[0]] if len(dd) else 292) if x<194 else 272
    n=194-x0; T[:n]=g1(minimum_filter(T[:n],5),1.); T[n:]=np.where(np.arange(194,x1)<222,281,275)
    kb=np.clip((T[None]-4-yy)/3,0,1); m=ss((xx-146)/8); keep=keep*(1-m)+kb*m
    keep=np.where(xx<62,np.clip((256-yy)/3,0,1),keep)
    out=c.copy(); out[y1:345,x0:x1]=r[y1:345,x0:x1]
    out[y0:y1,x0:x1]=c[y0:y1,x0:x1]*keep[...,None]+H*(1-keep[...,None])
    m2=gaussian_filter(((Y>=236)&(Y<343)&(X>=30)&(X<344)).astype(float),1.)[...,None]
    return c*(1-m2)+out*m2
if __name__=='__main__':
    dB=g1(median_filter(F[B][:,1:],(3,1)),.7,0,mode='nearest'); dA=g1(F[A][:,1:],.5,0,mode='nearest')
    for i,f in enumerate(range(9,56)):
        t=ss((f-9)/6)                                   # 9-14: the hand slides from its place in frame 8 to the one in 56
        z=layer(f,A,dA[i],14*t) if t<.5 else layer(f,B,dB[i]*(1 if f>13 else .5),-14*(1-t))
        o[f]=np.clip(z+.5,0,255).astype(np.uint8)
    np.save(W+'o38.npy',o)
    FR=(9,10,11,12,13,14,15,18,28,40,50,55)
    sheet([crop(o[f],(205,325,40,300),3,1.3,0,False) for f in FR],3,W+'c.png')
    sheet([crop(o[f],(0,360,0,640),1,1,0,False) for f in (9,12,20,30,45,54)],3,W+'d.png')
