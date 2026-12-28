from geo_apron import *
import scipy.sparse as sp, sys
from scipy.sparse.linalg import splu
from scipy.ndimage import binary_dilation
from multiprocessing import Pool
# последните кадри: ръката минава пред белега вляво, държим го спрямо възела вдясно
off=(P[60:84,5]-P[60:84,4]).mean(0); P[84:,5]=P[84:,4]+off; P[:,5]=gaussian_filter1d(P[:,5],1.,axis=0)
CRs=gaussian_filter1d(np.stack([median_filter(c,9) for c in CR]),1.,axis=0); CRs=gaussian_filter1d(CRs,2.,axis=1)
X0,X1,Y0,Y1=352,520,206,360
def headline(i):
    'тъмният ръб под главата вдясно (x 440..480)'
    s=gaussian_filter(Y[i],.6); xs=np.arange(436,480); y0=int(round(np.interp(i,[0,18,28,95],[218,218,219,218])))
    g=np.array([y0-6+s[y0-6:y0+7,x].argmin() for x in xs]).astype(float); w=np.ones(len(xs))
    for _ in range(6): f=np.polyfit(xs-460,g,2,w=w); r=g-np.polyval(f,xs-460); w=1/(1+(r/.8)**2)
    return f
H=np.array([headline(i) for i in range(N)]); H=np.stack([gaussian_filter1d(median_filter(H[:,k],7),1.5) for k in range(3)],1)
def masks(i):
    im=V[i]; w=lambda p: warp(i,p)
    hy=np.polyval(H[i],np.arange(640)-460)                                  # под главата
    # дясна граница: гънката до ръката
    ys=np.arange(250,360); xr=np.full(360,1e9); xr[250:]=CRs[i]-2.2
    up=w([(499,222),(493,236),(489,250)]); a=up[:,1].argsort(); q=np.arange(206,250); xr[206:250]=np.minimum(np.interp(q,up[a,1],up[a,0]),1e9)
    xr[250:262]=np.minimum(xr[250:262],np.linspace(xr[249],xr[262],12)+1)
    # лява граница
    sat=im.max(2)-im.min(2); xl=np.zeros(360); L=w(dense([(388,206),(386,250),(380,280),(376,300)])); a=L[:,1].argsort(); xl[:]=np.interp(np.arange(360),L[a,1],L[a,0])
    e=np.full(360,np.nan)
    for y in range(296,360):
        r=sat[y,355:380]
        if (r[:4]>22).all(): k=np.where((r[:-1]<26)&(r[1:]<20))[0]; e[y]=355+k[0]+.4 if len(k) else np.nan
    ok=~np.isnan(e); e=np.where(ok,e,370.); e[296:]=median_filter(e[296:],5); t=np.clip((np.arange(360)-296)/8,0,1); xl=xl*(1-t)+t*np.where(np.arange(360)>=296,e,0)
    M=(xx>=xl[:,None])&(xx<=xr[:,None])&(yy>=hy[None]+1)
    # брадичката между двете презрамки: започваме чак под сянката
    ls,ln=seg(w(LINE)),0
    lt=np.polyval(CHs[max(i,14)] if i<14 else CHs[i],np.arange(640)-435)
    M&=(yy>=lt[None]+5)|(xx>452)
    F=np.zeros_like(M)
    F|=seg(w(LINE))<5; F|=seg(w(HEM))<3; F|=seg(w(CUR))<5
    F|=poly(w([(468,214),(452,250),(462,254),(490,214)]))|(seg(w(STR))<6)|(seg(w(STL))<4)
    F|=poly(w([(446,248),(441,280),(436,306),(498,322),(484,300),(476,283),(470,262),(468,247)]))   # предният край на престилката
    s=w(STRING); F|=binary_dilation(poly(s),iterations=3)
    F|=poly(w([(436,304),(495,308),(507,322),(499,324),(498,370),(452,370),(434,330)]))
    F|=poly(w([(362,304),(384,307),(410,372),(355,372)]))
    F|=(xx<xl[:,None]+3)&(yy>300)
    return M,F&M,xl,xr,hy
def samp(r,y,x):
    y=np.clip(y,0,358.99); x=np.clip(x,0,638.99); a=y.astype(int); b=x.astype(int); fy=(y-a)[...,None]; fx=(x-b)[...,None]
    return (r[a,b]*(1-fx)+r[a,b+1]*fx)*(1-fy)+(r[a+1,b]*(1-fx)+r[a+1,b+1]*fx)*fy
def post(i,r):
    # 1) чертичката под брадичката: между двата чисти стълба от двете ѝ страни
    L=warp(i,LINE); a=L[:,1].argsort(); ys=np.arange(208,int(L[:,1].max())+4); cx=np.interp(ys,L[a,1],L[a,0]); top=cx[0]
    A,B=7,7; Lp=samp(r,ys.astype(float),cx-A).mean(1); best=None
    for sh in np.arange(-4,4.01,.25):
        e=np.abs(Lp-samp(r,ys+sh,cx+B).mean(1)); e=np.minimum(e,25).sum()+abs(sh)*4
        if best is None or e<best[0]: best=(e,sh)
    sh=best[1]; src=r.copy()
    for dx in range(-A,B+1):
        x=np.round(cx).astype(int)+dx; t=np.clip((x-(cx-A))/(A+B),0,1)
        v=samp(src,ys-sh*t,cx-A)*(1-t)[:,None]+samp(src,ys+sh*(1-t),cx+B)*t[:,None]; r[ys,x]=v
    # 2) крайчето на връзката: редовете над и под нея, подравнени по гънката
    q=warp(i,STRING); ya,yb=int(q[:,1].min())-3,int(np.ceil(q[:,1].max()))+4; ca,cb=CRs[i,ya-250],CRs[i,min(yb,359)-250]; src=r.copy()
    for y in range(ya+1,yb):
        t=(y-ya)/(yb-ya); c=ca*(1-t)+cb*t; x=np.arange(int(c)-7,int(c)+12); o=x-c
        v=samp(src,np.full(len(x),float(ya)),ca+o)*(1-t)+samp(src,np.full(len(x),float(yb)),cb+o)*t
        w=np.clip(np.minimum(o+7,11-o)/2.5,0,1)[:,None]; r[y,x]=src[y,x]*(1-w)+v*w
    return r
def run(i):
    M,F,xl,xr,hy=masks(i); m=M[Y0:Y1,X0:X1]; f=F[Y0:Y1,X0:X1]; h,wd=m.shape; idx=-np.ones(m.shape,int); idx[m]=np.arange(m.sum()); n=m.sum()
    rows=[]
    def st(cs,lam):
        ok=np.ones(m.shape,bool); I=[]
        for dy,dx,c in cs:
            z=-np.ones(m.shape,int); a=idx[max(dy,0):h+min(dy,0),max(dx,0):wd+min(dx,0)]; z[max(-dy,0):h+min(-dy,0),max(-dx,0):wd+min(-dx,0)]=a; I.append(z); ok&=z>=0
        r=np.arange(ok.sum()); return sp.csr_matrix((np.concatenate([np.full(len(r),c*lam) for _,_,c in cs]),(np.tile(r,len(cs)),np.concatenate([z[ok] for z in I]))),shape=(len(r),n))
    G=sp.vstack([st([(0,-1,1),(0,0,-2),(0,1,1)],1.),st([(-1,0,1),(0,0,-2),(1,0,1)],1.),st([(0,0,1),(1,1,1),(0,1,-1),(1,0,-1)],1.4),st([(0,0,1),(0,1,-1)],.012),st([(1,0,1),(0,0,-1)],.03)])
    low=(yy[Y0:Y1,X0:X1]>318)&(xx[Y0:Y1,X0:X1]>470); W=np.where(f|low,0,.12)[m]; im=V[i,Y0:Y1,X0:X1]
    def col(lam,cond):
        a=idx[:-1]; b=idx[1:]; ok=(a>=0)&(b>=0)&cond[:-1]; r=np.arange(ok.sum())
        return sp.csr_matrix((np.r_[np.full(len(r),lam),np.full(len(r),-lam)],(np.r_[r,r],np.r_[a[ok],b[ok]])),shape=(len(r),n))
    yb=yy[Y0:Y1,X0:X1]; D=[col(.10,(yb>300)&(yb<=312)),col(.35,yb>312)]
    mem=sp.vstack([st([(0,0,1),(0,1,-1)],.6),st([(1,0,1),(0,0,-1)],.6)])
    lu=splu((G.T@G+sum(d.T@d for d in D)+sp.diags(W)).tocsc()); W2=W*.25; luc=splu((mem.T@mem+sp.diags(W2+1e-7)).tocsc())
    out=im.copy(); ym=im.mean(2)[m]; yl=lu.solve(W*ym); sol=np.stack([yl+luc.solve(W2*(im[...,c][m]-ym)) for c in range(3)],1); fl=im.copy(); fl[m]=sol
    # меко преливане към оригинала там, където е чисто
    d=distance_transform_edt(m); al=np.clip(d/3,0,1); al=np.where(f,np.maximum(al,np.clip(d/np.where((xx[Y0:Y1,X0:X1]<380)&(yy[Y0:Y1,X0:X1]>306),1.,1.2),0,1)),al); al[~m]=0
    out=im*(1-al[...,None])+fl*al[...,None]
    r=V[i].copy(); r[Y0:Y1,X0:X1]=out; return post(i,r),M,F
if __name__=='__main__':
    t=[int(a) for a in sys.argv[1:]] or range(N)
    with Pool(8) as p: R_=p.map(run,t)
    np.save('s1.npy' if len(t)==N else 's1t.npy',np.stack([r[0] for r in R_]))
    if len(t)<N:
        o=[]
        for i,(r,M,F) in zip(t,R_):
            a=np.clip((V[i]-140)*2.2,0,255); b=a.copy(); b[M&~F]=b[M&~F]*.6+np.array([0,255,0])*.4; b[F]=b[F]*.6+np.array([255,0,0])*.4
            o+=[b[205:360,345:535],np.clip((r-140)*2.2,0,255)[205:360,345:535]]
        save(sheet(o,4),'s1.png',2.5)
