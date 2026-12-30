# Клип 18: Flow направи друга стая (стъпала, лампа, втора стая, прозорец без перденца). Тук зад дядо и лисицата се слага нашата стая.
# Празните стаи са безплатни редакции на кадри от самия клип (plateA/B_old = без героите, plateA/B_new = нашата стая).
import sys
from lk import *
from multiprocessing import Pool
z=np.load(S+'plates.npz'); A0,A1,B0,B1=[z[k] for k in ('A0','A1','B0','B1')]; H,W=360,640; CUT=103
def fixb(P):
    P=P.copy()
    for a in (slice(0,12),slice(348,360)):
        P[a,0:12]=P[a,23:11:-1]; P[a,628:640]=P[a,627:615:-1]
    P[0:3]=P[3]; P[357:]=P[356]; P[:,0:3]=P[:,3:4]; P[:,637:]=P[:,636:637]; return P
A0,A1,B0,B1=[fixb(q) for q in (A0,A1,B0,B1)]
YY,XX=np.mgrid[0:H,0:W].astype(float)
def smp(P,x,y,o=1): return np.stack([nd.map_coordinates(P[...,k],[y,x],order=o,mode='nearest') for k in range(3)],-1) if P.ndim==3 else nd.map_coordinates(P,[y,x],order=o,mode='nearest')
def poly(pts):
    ss=3; h,w=(H+80)*ss,(W+160)*ss; y,x=np.mgrid[0:h,0:w]; y=(y+.5)/ss-40; x=(x+.5)/ss-80; m=np.zeros((h,w),bool); n=len(pts)
    for i in range(n):
        (x0,y0),(x1,y1)=pts[i],pts[(i+1)%n]
        if y0!=y1: m^=((y>=min(y0,y1))&(y<max(y0,y1)))&(x<x0+(y-y0)*(x1-x0)/(y1-y0))
    return m.reshape(H+80,ss,W+160,ss).mean((1,3)).astype(np.float32)
pm=lambda M,x,y:nd.map_coordinates(M,[y+40,x+80],order=1,mode='nearest')
near=lambda m:nd.distance_transform_edt(~m,return_distances=False,return_indices=True)
def alpha(f,m,e=2,d=3):
    # полупрозрачен ръб: цвят отвътре F, цвят отвън B, дял по правата между тях
    ins=nd.binary_erosion(m,iterations=e,border_value=1); ex=~nd.binary_dilation(m,iterations=d); g=nd.gaussian_filter(f,(.5,.5,0)); i=near(ins); F=g[i[0],i[1]]; j=near(ex); B=g[j[0],j[1]]; D=F-B; a=((f-B)*D).sum(2)/((D*D).sum(2)+60); a=np.clip((a-.06)/.86,0,1); geo=np.clip((nd.gaussian_filter(m.astype(np.float32),1.6)-.32)/.36,0,1); w=np.clip(((D*D).sum(2)-1500)/5000,0,1); w=nd.gaussian_filter(w,1.5); a=a*w+geo*(1-w); a[ins]=1; a[ex]=0
    return a[...,None].astype(np.float32),F,B
def comp(f,new,mask,m):
    a,F,B=alpha(f,m); fg=np.clip((f-(1-a)*B)/np.maximum(a,.05),0,255); lim=(np.abs(fg-F).max(2)>22)[...,None]; fg=np.where(lim,F*.75+f*.25*(a>.6)+F*.25*(a<=.6),fg); c=a*np.where(a>.995,f,fg)+(1-a)*new; mask=mask[...,None]; return f*(1-mask)+c*mask
def white(f,xmax,lampbox,keep=None):
    # бялото тяло: и в топлата сянка (R-B до 95), но около лампата само чисто бялото
    r,g,b=f[...,0],f[...,1],f[...,2]; L=f.mean(2); m=(L>52)&(r-b<95)&(r-b>-6)&(b>r*.52)&(XX<xmax); y1,x1=lampbox; lz=(YY<y1)&(XX<x1); m&=~(lz&((r-b>28)|(b<r*.81)|(L<75))); m&=~((YY<45)&(XX<105)&(L<112)&(y1==112))
    if keep is not None: m&=keep
    m=nd.binary_opening(m,iterations=2); l,n=nd.label(m); s=nd.sum(m,l,range(1,n+1)); m=l==(1+int(np.argmax(s))); m=nd.binary_closing(np.pad(m,8,mode='edge'),iterations=2)[8:-8,8:-8]; q=np.pad(m,1); q[-1]=q[-2]; return trim(nd.binary_fill_holes(q)[1:-1,1:-1])
def trim(m,k=4):
    q=np.pad(m,8,mode='edge'); return (q&nd.binary_dilation(nd.binary_opening(q,iterations=k),iterations=k))[8:-8,8:-8]
def blob(f,d,thr,seedbox,box):
    m=np.zeros((H,W),bool); y0,y1,x0,x1=box; m[y0:y1,x0:x1]=((nd.gaussian_filter(d,.8)>np.where(YY<146,thr,14))&(nd.gaussian_filter(f[...,0]-f[...,2],.6)>-9))[y0:y1,x0:x1]; m=nd.binary_opening(m,iterations=1); l,n=nd.label(m); a,b,c,e=seedbox; ids=set(np.unique(l[a:b,c:e]))-{0}; m=np.isin(l,list(ids)); return trim(nd.binary_fill_holes(nd.binary_closing(m,iterations=5)),2)
C17=np.load(S+'../c17/O.npy')[40:110:7].astype(np.float32).mean(0)
yb,xb=np.mgrid[0:360,0:640]; bm=((xb>8)&(xb<24)&(yb>140)&(yb<300))|((xb>8)&(xb<196)&(yb>132)&(yb<152))|((xb>182)&(xb<196)&(yb>132)&(yb<300))|((xb>8)&(xb<196)&(yb>284)&(yb<300)); Qm=lambda x,y:np.stack([np.ones_like(x,float),(x-100)/100,(y-220)/80,((x-100)/100)**2,((y-220)/80)**2,(x-100)*(y-220)/8000.],-1); WALL17=np.stack([(Qm(xb,yb)@np.linalg.lstsq(Qm(xb[bm],yb[bm]),C17[...,j][bm],rcond=None)[0]).clip(20,250) for j in range(3)],-1)
def phone(P,sx0,sw,sy,blur):
    # рафтът в клип 17 (кадри 40-110): x 33..177, горе y 234
    h,w=P.shape[:2]; Y_,X_=np.mgrid[0:h,0:w].astype(float); X_-=w-W; k=sw/144.; u=(X_-sx0)/k+33.5; v=(Y_-sy)/k+234; q=C17/WALL17; kk=max(.3,.42/k); q=np.stack([nd.gaussian_filter(q[...,j],kk) for j in range(3)],-1); r=smp(q,u,v)
    e=lambda a,lo,hi,w:np.clip((a-lo)/w,0,1)*np.clip((hi-a)/w,0,1); a=e(u,10,196,9)*e(v,150,290,12); a=(a*a*(3-2*a))[...,None]; low=np.stack([nd.gaussian_filter(P[...,j],9,mode='nearest') for j in range(3)],-1); zz=((u>30)&(u<182)&(v>229)&(v<262))|((u>92)&(u<136)&(v>178)&(v<216)); r=np.where(zz[...,None],np.minimum(r,1.6),np.minimum(r,1)); o=P*(1-a)+low*r*a; o[(u<-40)|(u>240)]=P[(u<-40)|(u>240)]
    return np.stack([nd.gaussian_filter(o[...,j],blur) for j in range(3)],-1)*(a>0)+P*(a<=0) if blur else o
EX=48; yy_,xx_=np.mgrid[0:H,-EX:W].astype(float); dd=np.maximum(0,2-xx_); A1x=smp(A1,np.where(xx_<2,2+dd,xx_),np.where(xx_<2,yy_-.396*dd,yy_)); A1x=phone(A1x,9,83,192,0); B1p=phone(B1,-54,108,252,1.6); B1=B1p
TK={0:[(140,301),(151,286),(161,278),(173,254),(192,233),(212,212),(260,212),(260,300),(225,270),(212,293),(184,313),(152,314)],2:[(140,301),(151,286),(161,278),(173,254),(192,233),(212,212),(260,212),(260,300),(225,270),(212,293),(184,313),(152,314)],16:[(150,301),(160,284),(171,274),(186,263),(205,251),(236,240),(262,236),(262,300),(236,295),(222,302),(204,307),(166,310)],24:[(200,289),(208,276),(219,264),(232,250),(246,236),(262,226),(275,226),(275,300),(262,297),(250,300),(235,300),(214,294)]}
def tailpoly(t):
    ks_=sorted(TK); a=[k for k in ks_ if k<=t][-1]; b=[k for k in ks_ if k>=t][0]; w=0 if a==b else (t-a)/(b-a); return poly([(x0*(1-w)+x1*w,y0*(1-w)+y1*w) for (x0,y0),(x1,y1) in zip(TK[a],TK[b])])[40:40+H,80:80+W]>.5
def foxtail(f,d):
    r,b=f[...,0],f[...,2]; o=nd.gaussian_filter(r-b,.8); m=(nd.gaussian_filter(d,.8)>22)&(((o>58)&(b<r*.5)&(r>95))|((r>120)&(o>18)))&(YY>185)&(YY<345)&(XX>95)&(XX<330); m=nd.binary_opening(m,iterations=2); l,n=nd.label(m)
    if n==0: return m
    s=nd.sum(m,l,range(1,n+1)); m=l==(1+int(np.argmax(s))); return nd.binary_fill_holes(nd.binary_closing(m,iterations=4)) if s.max()>900 else m&False
# --- втори план: камерата стои
OF=-1.0; PB=lambda P:smp(P,XX-OF,YY)
b0,b1=PB(B0),PB(B1); b1=nd.gaussian_filter(b1,(.45,.45,0)); ref=np.s_[10:150,250:330]
LB=poly([(-60,-30),(116,-30),(116,285),(118,287),(118,300),(181,304),(181,336),(150,341),(0,372),(-60,390)]); WB=poly([(356,-30),(549,-30),(549,150),(549,214),(356,214)])
dB=nd.gaussian_filter(abs(B1-B0).max(2),1.0); mL2=nd.gaussian_filter(pm(LB,XX-OF,YY),1.0); mW2=smp(nd.gaussian_filter(nd.binary_dilation(np.pad(nd.binary_closing(np.pad(dB>9,((12,0),(0,0)),mode='edge'),iterations=5),0)[12:]&(XX>352)&(XX<552)&(YY<216),iterations=2,border_value=0).astype(np.float32),1.2),XX-OF,YY)
# --- първи план: камерата леко приближава
tr=np.load(S+'tr_стена.npy'); cx,cy=tr[-1][:2]; ks=np.array(range(0,103,3)); co=[np.polyfit(ks,tr[:-1][:,j],3) for j in range(6)]
tk=np.array([0,30,50,70,95,102]); sx=np.polyfit(tk,[29,20,17,10,0,-1.5],2); sy=np.polyfit(tk,[-6,-5,-4,-3,-1,-.8],2)
WALL=poly([(-80,-40),(141,-40),(141,240),(141,330),(-80,330)]); STEP=poly([(-80,220),(140,220),(164,227),(164,252),(203,254),(204,292),(150,304),(0,327),(-80,340)]); WINA=poly([(308,-30),(445,-30),(445,40),(441,95),(441,163),(308,163)])
TILE=poly([(546,104),(660,104),(660,212),(628,212),(628,166),(546,163)])
base=lambda x:311-(311-283.5)/139*x
def wallinv(t):
    p=[np.polyval(c,t) for c in co]; a=np.array([[1+p[0]/100,p[1]/100],[p[3]/100,1+p[4]/100]]); ai=np.linalg.inv(a); X=XX-cx-p[2]; Y=YY-cy-p[5]; return ai[0,0]*X+ai[0,1]*Y+cx,ai[1,0]*X+ai[1,1]*Y+cy
ts_=np.load(S+'tr_steps.npy'); sc=ts_[-1][:2]; cs=[np.polyfit(ks,ts_[:-1][:,j],2) for j in range(6)]
def affinv(co,c,t):
    p=[np.polyval(q,t) for q in co]; ai=np.linalg.inv(np.array([[1+p[0]/100,p[1]/100],[p[3]/100,1+p[4]/100]])); X=XX-c[0]-p[2]; Y=YY-c[1]-p[5]; return ai[0,0]*X+ai[0,1]*Y+c[0],ai[1,0]*X+ai[1,1]*Y+c[1]
def refl(x,y): d=np.maximum(0,2-x); return np.where(x<2,2+d,x),np.where(x<2,y-.396*d,y)
def job(t):
    f=V[t].astype(np.float32); rng=np.random.default_rng(t)
    if t>=CUT:
        g=np.median(f[ref].reshape(-1,3),0)/np.median(b1[ref].reshape(-1,3),0); gw=np.where((XX>352)[...,None],g*np.array([1.0,.97,.86]),g); new=b1*gw+rng.normal(0,.7,(H,W,1)); d=np.abs(f-b0*g).max(2); m=white(f,300,(112,64),nd.gaussian_filter(d,.6)>16); fx=blob(f,d,26,(205,225,360,560),(60,226,340,570)); 
        o=comp(f,new,mL2,m); o=comp(o,new,mW2*(1-nd.gaussian_filter(m.astype(np.float32),1)),fx); dbg=(m,fx)
    else:
        x,y=wallinv(t); g=GA[t]; n1=nd.gaussian_filter(smp(A1x,x+EX,y),(.4,.4,0)); xs,ys=affinv(cs,sc,t); fl=nd.gaussian_filter(smp(A1x,xs+EX,ys),(.4,.4,0)); k=nd.gaussian_filter((ys>base(xs)).astype(np.float32),.6)[...,None]; pst=(x>139)[...,None]
        new=np.where(pst&(y<286)[...,None],n1,n1*(1-k)+fl*k)*g+rng.normal(0,.7,(H,W,1)); mk=np.maximum(pm(WALL,x,y)*(1-nd.gaussian_filter((ys>300).astype(np.float32),1)),pm(STEP,xs,ys)); mk=nd.gaussian_filter(mk,1.0); s0=smp(A0,xs,ys)*g; d=np.abs(f-s0).max(2); m=white(f,(240 if t>=48 else 190),(118,150),(YY<195)|(nd.gaussian_filter(d,.6)>14)); tail=tailpoly(t) if t<=24 else foxtail(f,d) if t<48 else np.zeros((H,W),bool); w0=smp(A0,x,y)*g; dw=np.abs(f-w0).max(2); fx=blob(f,dw,21,(150,200,320,470),(20,200,300,470)); mw=nd.gaussian_filter(pm(WINA,x,y),1.0)
        o=comp(f,new,mk,m|tail); o=comp(o,new,mw,fx); mt=nd.gaussian_filter(pm(TILE,x,y),.8)[...,None]; o=o*(1-mt)+n1*g*mt; dbg=(m|tail,fx)
    return t,np.clip(o,0,255).astype(np.uint8),dbg
G=[]
for t in range(CUT):
    x,y=wallinv(t); q=(x>185)&(x<300)&(y>5)&(y<95); G.append(np.median(V[t][q],0)/np.median(smp(A1,x[q],y[q]).reshape(-1,3) if 0 else np.stack([nd.map_coordinates(A1[...,k],[y[q],x[q]],order=1) for k in range(3)],-1),0))
GA=nd.gaussian_filter1d(np.array(G),2,axis=0)
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else range(240)
    with Pool(6) as p: R=p.map(job,ids,chunksize=4)
    if len(sys.argv)>1:
        C=[]
        for t,o,(m,fx) in R: q=V[t].copy(); q[m&~nd.binary_erosion(m,iterations=1,border_value=1)]=(255,0,255); q[fx&~nd.binary_erosion(fx,iterations=1)]=(0,255,0); C.append(np.vstack([q,o])) if len(sys.argv)<3 else C.append(np.vstack([q,o])[:, 330:530][np.r_[70:210,430:570]].repeat(4,0).repeat(4,1)) if sys.argv[2]=='F' else C.append(np.vstack([q,o])[:, 50:250][np.r_[170:330,530:690]].repeat(4,0).repeat(4,1)) if sys.argv[2]=='Z' else C.append(o[:, :320].repeat(3,0).repeat(3,1) if sys.argv[2]=='L' else np.vstack([V[t],o])[:, 60:380].repeat(2,0).repeat(2,1) if sys.argv[2]=='T' else o[0:240,300:620].repeat(3,0).repeat(3,1))
        im=np.vstack([np.hstack(C[i:i+3]) for i in range(0,len(C),3)]); subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{im.shape[1]}x{im.shape[0]}','-i','-','-q:v','2',S+'try.jpg'],input=im.tobytes())
    else: np.save(S+'O.npy',np.stack([o for _,o,_ in R])); np.save(S+'fx.npy',np.stack([a[1] for _,_,a in R])); np.save(S+'gm.npy',np.stack([a[0] for _,_,a in R]))
