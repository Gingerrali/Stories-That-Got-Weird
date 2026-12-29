"""Puppies, клип 14: ръката на жената, която гали Peanut, е заоблена, без пръсти (кадри 140-239). v.npy -> o.npy; с номера на кадри прави само проба (h.png)"""
import sys
from skin import *
from scipy.ndimage import binary_closing,binary_opening,binary_erosion,binary_fill_holes,distance_transform_edt,gaussian_filter1d,median_filter
from concurrent.futures import ProcessPoolExecutor
v=np.load('v.npy'); X0,X1,Y0,Y1=150,310,170,300; Yg,Xg=np.mgrid[Y0:Y1,X0:X1]
def disc(r): a=np.arange(-int(r)-1,int(r)+2); return np.hypot(*np.meshgrid(a,a))<=r+.3
def mask(t):
    f=v[t,Y0:Y1,X0:X1].astype(float); l=f.mean(2); c=f[...,0]-f[...,2]; m=(l>TH(t))&(c<26); lb,n=label(m); s=np.bincount(lb.ravel()); s[0]=0
    w=(Xg<232)&(Xg>172)&(Yg>195)&(Yg<275); o=np.bincount(lb[w].ravel(),minlength=n+1); o[0]=0; best=o.argmax()
    return lb==best,l,c
def TH(t): return float(np.interp(t,[141,149],[TL,186.]))
TL=176.
from scipy.spatial import ConvexHull
def early(t):
    'кадри 140-146: ръката още излиза иззад кучето; само чертите между пръстите се заглаждат, формата остава'
    f=v[t,Y0:Y1,X0:X1].astype(float); l=f.mean(2); c=f[...,0]-f[...,2]; m=(l>172)&(c<24); lb,n=label(m); w=(Xg<250)&(Xg>172)&(Yg>200)&(Yg<250); q=np.bincount(lb[w].ravel(),minlength=n+1); q[0]=0; m=lb==q.argmax()
    k=binary_closing(np.pad(m,12),disc(6.))[12:-12,12:-12]&(Xg>205)&(c<30); k=binary_fill_holes(k); top=binary_erosion(m,iterations=1); w=gaussian_filter(top.astype(float),4)+1e-6; base=np.stack([gaussian_filter(f[...,j]*top,4)/w for j in range(3)],-1)
    need=k&(l<base.mean(2)-2.5); a=np.clip(gaussian_filter(binary_dilation(need,iterations=1).astype(float),.9)*1.3,0,1)*gaussian_filter(k.astype(float),.7); a=a[...,None]; o=v[t].copy(); o[Y0:Y1,X0:X1]=np.clip(np.rint(f*(1-a)+base*a),0,255); return o
def frame(m):
    'посока на ръката: от китката към върха'
    y,x=np.where(m); e=x<x.min()+12; E=np.array([x[e].mean(),y[e].mean()]); d=np.hypot(x-E[0],y-E[1]); far=np.percentile(d,99.3)
    a=d>far-13; b=(d<far-34)&(d>far-46); A=np.array([x[a].mean(),y[a].mean()]); B=np.array([x[b].mean(),y[b].mean()]); u=(A-B)/np.hypot(*(A-B)); yy_,xx_=np.mgrid[:m.shape[0],:m.shape[1]]
    s_=(xx_-A[0])*u[0]+(yy_-A[1])*u[1]; return s_-np.percentile(s_[m],99.5),A,u
LW=38.; GROW=4.2; SG,QG=np.arange(-60,25.),np.arange(-45,46.)
def meas(t):
    m,l,c=mask(t); s,A,u=frame(m); yy_,xx_=np.mgrid[:m.shape[0],:m.shape[1]]; return np.r_[A,u,np.median(s-((xx_-A[0])*u[0]+(yy_-A[1])*u[1]))]
def field(t,p):
    'разстояние до изпъкналата форма около цялата длан, в координатите на самата ръка (минус е вътре)'
    m,_,_=mask(t); s,_,_=frame(m); m=binary_opening(m,disc(1.)); y,x=np.where(m&(s>-LW)); eq=ConvexHull(np.c_[x,y]).equations; A,u=p[:2],p[2:4]; n=np.array([-u[1],u[0]])
    S,Q=np.meshgrid(SG,QG,indexing='ij'); X=A[0]+u[0]*(S-p[4])+n[0]*Q; Y=A[1]+u[1]*(S-p[4])+n[1]*Q; return np.max(eq[:,0][:,None,None]*X+eq[:,1][:,None,None]*Y+eq[:,2][:,None,None],0)
def params(T):
    P=np.array([meas(t) for t in T]); P=median_filter(P,(3,1),mode='nearest'); P=gaussian_filter1d(P,.8,axis=0,mode='nearest'); P[:,2:4]/=np.hypot(P[:,2],P[:,3])[:,None]
    F=np.array([field(t,p) for t,p in zip(T,P)]); F=gaussian_filter1d(median_filter(F,(3,1,1),mode='nearest'),1.,axis=0,mode='nearest'); return {int(t):(p,z) for t,p,z in zip(T,P,F)}
RR=9.; FR=2.2
def rounded(D,r):
    'заоблени ъгли: формата се свива с r и пак се разширява с r (на мрежа, 3 пъти по-гъста)'
    z=3; H,W=D.shape; yy,xx=np.mgrid[0:H*z,0:W*z]/z; E=map_coordinates(D,[yy,xx],order=1,mode='nearest'); r=min(r,-E.min()-1.); core=E<=-r; d=distance_transform_edt(~core)/z-r; din=distance_transform_edt(core)/z; d=np.where(core,-r-din,d); return d[::z,::z]
def fix(t,pz):
    p,F=pz; A,u,s0=p[:2],p[2:4],p[4]; n=np.array([-u[1],u[0]]); f=v[t,Y0:Y1,X0:X1].astype(float); l=f.mean(2); c=f[...,0]-f[...,2]; yy_,xx_=np.mgrid[:f.shape[0],:f.shape[1]]
    s=(xx_-A[0])*u[0]+(yy_-A[1])*u[1]+s0; q=(xx_-A[0])*n[0]+(yy_-A[1])*n[1]; D=map_coordinates(F,[s-SG[0],q-QG[0]],order=1,mode='nearest'); D=gaussian_filter(D,1.5); gy,gx=np.gradient(gaussian_filter(D,2.)); dn=gy; fr=np.clip(gx*u[0]+gy*u[1],0,1); D=D-(3.4+1.6*np.clip(dn,-1,1)+FR*fr*np.clip(dn+.6,0,1)); D=gaussian_filter(rounded(D,RR),1.2)
    m,_,_=mask(t); ramp=np.clip((s+LW+1)/10,0,1); ramp=ramp*ramp*(3-2*ramp)
    top=binary_erosion(m,iterations=2)&(s>-LW-12); w=gaussian_filter(top.astype(float),8)+1e-6; base=np.stack([gaussian_filter(f[...,k]*top,8)/w for k in range(3)],-1)
    over=binary_dilation(m&(s>-LW+8),iterations=5)&(l>80)&(c<np.where(l<140,30,40))&(D>-.3)&(s>-LW+8); over=binary_dilation(over,iterations=1)&(D>-.3)      # крайчета от пръстите извън новата форма
    if over.sum()>2:
        iy,ix=distance_transform_edt(over|(D<1.2),return_distances=False,return_indices=True); nn=f[iy,ix]; nn=np.stack([gaussian_filter(nn[...,k],1.) for k in range(3)],-1); wo=np.clip(gaussian_filter(over.astype(float),.7)*1.6-.2,0,1)[...,None]; f=f*(1-wo)+nn*wo
    low=np.clip(dn,0,1)          # долният край е по-тъмен, горният е светъл
    ins=np.minimum(D,0); sh=1-(.05+.20*low)*np.exp(ins/3.2)-.05*low*np.exp(ins/9); hnd=base*sh[...,None]
    a=np.clip(gaussian_filter(np.clip(.5-D,0,1),.5),0,1)*ramp; a=a[...,None]; o=v[t].copy(); o[Y0:Y1,X0:X1]=np.clip(np.rint(f*(1-a)+hnd*a),0,255); return o
if __name__=='__main__' and sys.argv[1]!='m':
    T=[int(a) for a in sys.argv[2:]] or list(range(147,240))
    al=list(range(147,240)); P=params(al)
    with ProcessPoolExecutor(5) as ex: R=list(ex.map(fix,T,[P[t] for t in T]))
    if sys.argv[1]=='t': save(sheet([z[185:290,160:300] for t in T for z in [v[t]]]+[r[185:290,160:300] for r in R],len(T)),'h.png',round(1750/len(T)/144,2))
    else: o=v.copy(); o[T]=np.array(R); o[140:147]=np.array([early(t) for t in range(140,147)]); np.save('o.npy',o); save(sheet([r[185:290,160:300] for r in R[::4]],8),'all.png',1.5); print('ok')
if __name__=='__main__' and sys.argv[1]=='m':
    T=[int(a) for a in sys.argv[2:]]; A=[]
    for t in T:
        m,l,c=mask(t); q=v[t,Y0:Y1,X0:X1].copy(); e=m&~binary_erosion(m); q[e]=(255,0,0); A.append(q); print(t,int(m.sum()),'x',Xg[m].min(),Xg[m].max(),'y',Yg[m].min(),Yg[m].max(),'ярко',round(float(np.percentile(l[m],50))))
    save(sheet(A,6),'mask.png',1.8)
