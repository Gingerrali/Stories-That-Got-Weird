"""Клип 31: елементът под прозореца го няма, а от кадър 207 нататък героят мълчи (без „о“ и без пара)."""
import sys
from multiprocessing import Pool
from lib import *
from fit31 import warp
from scipy.ndimage import gaussian_filter as gf, binary_dilation as dil, binary_opening as opn, shift as sh, distance_transform_edt as edt, label, center_of_mass, binary_fill_holes as fill_holes, grey_opening
from scipy.optimize import minimize
v=np.load(S+'v31.npy').astype(np.float32); Y,X=np.mgrid[0:360,0:640].astype(np.float32)
P1,P1o,P2,P2c,fit=[np.load(S+n+'.npy') for n in ('P1','P1o','P2o','P2c','fit')]
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1)); lum=lambda c:c.mean(-1)
def nc(I,w,s):
    d=gf(w.astype(np.float32),s); return np.stack([gf(I[...,c]*w,s) for c in range(3)],-1)/np.maximum(d,1e-5)[...,None], d
def ext(I,w,ss=(1.2,3,8,25)):
    """цветът на сигурната част, продължен навън"""
    out,d=nc(I,w,ss[-1])
    for s in ss[-2::-1]:
        o,d=nc(I,w,s); k=sm((d-.02)/.1)[...,None]; out=out*(1-k)+o*k
    return out
def matte(C,Wl,F): q=F-Wl; return np.clip(((C-Wl)*q).sum(-1)/np.maximum((q*q).sum(-1),150),0,1)
def eye(n):
    m=lum(v[n])[60:150,355:450]<60; l,k=label(m); s=[(l==i).sum() for i in range(1,k+1)]; cy,cx=center_of_mass(l==int(np.argmax(s))+1); return cx+355,cy+60
P2[:,296:372]=np.where((Y[:,296:372]<232)[...,None],np.median(v[188:197],0)[:,296:372],P2[:,296:372]); P2c[:,296:372]=P2[:,296:372]
fg2=np.load(S+'fg2.npy'); bad=dil(fill_holes(fg2|(Y>250)&(X<170)),iterations=1)|(lum(P2)<38)&(Y>238)|np.isnan(lum(P2c-P2)); DD=np.where(bad[...,None],0,P2c-P2); DD=gf(DD,(.35,.35,0)); fade=sm((247-Y)/6)
HB=(X>255)|(Y<150)          # тук светлото не е кракът
def legs(C,Wl,thr):
    """кракът, босото стъпало и гривната пред стената"""
    L=gf(lum(C),.6); fg=(L>thr)&(Y>150)&(X<330); fg=opn(fg,iterations=1); F=ext(C,fg&(edt(fg)>1.5)); near=dil(fg,iterations=5)
    a=np.where(near,matte(C,Wl,F),0); t=opn((L>118)&(Y>150)&(X<215),iterations=1); top=grey_opening(np.where(t.any(0),t.argmax(0),400),9)
    return np.where((X<170)&(Y>top[None]+4),1,a),fg
def early(n):
    C=v[n]; s,dx,dy,sig=fit[n]
    if n>=196: s,dx,dy,sig=1,0,0,0
    id_=(s==1 and sig==0); Wl=P2 if id_ else warp(P2,s,dx,dy,sig); D=DD if id_ else warp(DD,s,dx,dy,sig)
    if n>=204:
        w=(lum(C)<98)&(Y>135)&(Y<240)&(X<290)&(np.abs(lum(C)-lum(Wl))<12); h,_=nc(C-Wl,w,9); Wl=Wl+h
    a,_=legs(C,Wl,108); k=np.where(Y>236,sm((gf(lum(C),.6)-36)/8),1); return C+((1-a)*fade*k)[...,None]*D
def plane(C,src,ring):
    ys,xs=np.where(ring); M=np.stack([np.ones(len(ys)),(xs-350)/30,(ys-160)/30],1); k=np.linalg.lstsq(M,(C-src)[ys,xs],rcond=None)[0]
    return (np.stack([np.ones_like(X),(X-350)/30,(Y-160)/30],-1)@k).astype(np.float32)
ex6,ey6=eye(236)
def mouth(C,n,wide):
    """затворената уста (и бузата) от кадър 236, преместена с окото; светлината се изравнява по чистата кожа наоколо"""
    x,y=eye(n); src=np.stack([sh(v[236][...,c],(y-ey6,x-ex6),order=1,mode='nearest') for c in range(3)],-1)
    u,w=X-(x-42),Y-(y+40)
    if wide:
        m=sm((25-u)/9)*sm((w+15)/7)*sm((38-w)/9); ring=(u>14)&(u<34)&(np.abs(w-6)<24)|(np.abs(u)<16)&(w>-24)&(w<-13)
    else:
        r=np.hypot(u/25,(w-1)/18); m=sm((1-r)/.28); ring=(r>.98)&(r<1.3)
    ring&=(lum(C)>95)&(lum(src)>95)&(gf((lum(C)<85).astype(np.float32),1.5)<.03); src=src+plane(C,src,ring)
    return C*(1-m[...,None])+src*m[...,None],m
# очертанието на главата: левият ръб по редове, после елипса; очите се прескачат
def rim(n,rows):
    g=gf(lum(v[n]),(.8,.5)); pts=[]
    for y in rows:
        d=np.diff(g[y,285:400]); 
        for x in range(3,110):
            if d[x]>3 and d[x]==d[max(0,x-3):x+4].max() and g[y,285+x+4]>105:
                pts.append((285+x+.5+(d[x+1]-d[x-1])/(2*max(2*d[x]-d[x-1]-d[x+1],1e-3)),y)); break
    return np.array(pts)
def ell(p,x,y): return np.hypot((x-p[0])/p[2],(y-p[1])/p[3])
def head236():
    q=np.concatenate([rim(236,range(44,108)),rim(236,range(146,196))])
    f=lambda p:np.abs((ell(p,q[:,0],q[:,1])-1)*p[2]).clip(0,3).mean()
    b=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500)) for x0 in ([392,122,82,90],[396,126,88,88])),key=lambda r:r.fun); return b.x,b.fun
E6,e6=head236()
REF=nc(np.mean(v[210:213],0)-P2,(lum(np.mean(v[210:213],0))<98)&(Y>100)&(Y<240)&(X<300)&(np.abs(lum(np.mean(v[210:213],0))-lum(P2))<12),16)[0]
Q=P2+REF+DD*fade[...,None]
LX=np.interp(np.arange(360),[193,196,200,208,222,240,256],[59,53,49.5,46.5,46.5,50.5,55]); LEFT=(X>=LX[:,None])&(X<72)&(Y>=194)  # лявото стъпало е тъмно отляво
def place(n):
    """преместването на главата спрямо кадър 236, по горния ляв ръб и окото"""
    q=rim(n,range(44,106)); x,y=eye(n); p0=np.array([x-ex6,y-ey6])
    f=lambda p:np.abs((ell(E6,q[:,0]-p[0],q[:,1]-p[1])-1)*E6[2]).clip(0,3).mean()+.05*np.abs(p[1]-p0[1])
    r=minimize(f,p0,method='Nelder-Mead',options=dict(maxiter=200)); return r.x,r.fun,p0
def late(n,info=False):
    C=v[n]; p,e,p0=place(n)
    face=mouth(C,n,True)[0] if n<236 else C
    dist=(1-ell(E6,X-p[0],Y-p[1]))*E6[2]; ah=sm(dist/2.6+.5); Fh=ext(face,(dist>2.2)&(lum(face)>88),(1.0,2,5,20))
    w=(lum(C)<124)&(Y>105)&(Y<246)&(X<345)&(ah<.01); L=gf(lum(C),.6); sure=opn((L>np.where(X<68,112,131))&(Y>150)&(X<330)&(ah<.01),iterations=1)
    top=grey_opening(np.where(sure.any(0),sure.argmax(0),400),17); own=sure.copy(); sure|=(Y>=top[None])&(X<260)|LEFT; notch=sure&~own&(Y<200)&(X>73)&(X<98); w&=~dil(sure,iterations=6); h,_=nc(C-P2,w,3); h2,d2=nc(C-P2,w,10); d=gf(w.astype(np.float32),3); k=sm((d-.02)/.08)[...,None]; h=h*k+h2*(1-k)
    Fl=ext(C,sure&(edt(sure)>1.5)&(lum(C)>100)); al=np.where(dil(sure,iterations=6),matte(C,P2+h,Fl),0); al=np.clip((al-.1)/.8,0,1)*sm((6.5-edt(~sure))/3); al=np.where(own,np.maximum(al,.8),al); mt=np.clip((matte(C,P2+h,Fl)-.1)/.8,0,1); al=np.where(sure&(~own|(edt(sure)>1)),1,al); al=np.where(notch,sm((mt-.06)/.14),al)
    # втората подбедрица и ваната долу вдясно остават както са
    low=sm((Y-np.interp(X,[196,206,214,236,250],[252,250.5,247.5,246,243]))/4)
    g=v[186+(n-213)%14]-P2; ok=~dil(np.abs(gf(lum(g),1.2))>2.5,iterations=9); g=np.where(ok[...,None],g-gf(g,(3,3,0)),0)*sm((edt(ok)-1)/5)[...,None]*(Y>135)[...,None]*(X<300)[...,None]
    wall=Q+np.clip(g,-4,4); band=(al>.02)&(al<.98)
    base=np.where(al[...,None]>=.98,C,al[...,None]*Fl+(1-al[...,None])*wall)
    reg=sm((Y-100)/10)*sm((368-X)/12)*(1-low); reg=np.where(al>=.98,0,reg); base=C*(1-reg[...,None])+base*reg[...,None]
    edge=sm((368-X)/12)*sm((222-Y)/6); lowr=sm((Y-(p[1]+138))/8)*sm((4.5-dist)/2); Fl2=ext(face,(dist>4)&(lum(face)>88),(1.2,2.5,5,20)); Fh=Fh*(1-lowr[...,None])+Fl2*lowr[...,None]; face=face*(1-lowr[...,None])+Fl2*lowr[...,None]
    hd=np.where(ah[...,None]>.985,face,ah[...,None]*Fh+(1-ah[...,None])*base)
    on=(ah>.004); out=np.where(on[...,None],hd*edge[...,None]+np.where(ah[...,None]>.5,face,C)*(1-edge[...,None]),base)
    return (out,p,e,p0) if info else out
def one(n):
    if n<141: return np.clip(np.rint(v[n]+(P1-P1o)),0,255).astype(np.uint8)
    if n<213:
        o=early(n); o=mouth(o,n,False)[0] if n>=207 else o
    else: o=late(n)
    return np.clip(np.rint(o),0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='test':
        ns=[150,185,212,213,216,220,226,233,239]
        with Pool(6) as q: r=q.map(one,ns,chunksize=1)
        f=[np.concatenate([big(c,(150,255,60,250),4,1.7,35,False),big(c,(110,215,300,400),4,1.7,35,False)],1) for c in r]; enc(np.concatenate([np.concatenate(f[i:i+3],1) for i in range(0,9,3)],0),S+'t.png')
        R=dict(zip(ns,r)); w=(slice(175,240),slice(235,290)); print('стена',[(n,R[n][w].mean((0,1)).round(1)) for n in ns[1:]])
    else:
        a=int(sys.argv[2]) if len(sys.argv)>2 else 0; old=np.load(S+'n31.npy') if a else np.zeros((240,360,640,3),np.uint8)
        with Pool(6) as q: r=q.map(one,range(a,240),chunksize=4)
        old[a:]=np.stack(r); np.save(S+'n31.npy',old); print('готово',len(r))
