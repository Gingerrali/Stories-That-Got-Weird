"""Клип 29: слушалката и вдигнатата ръка в двете сцени, шнурът, тъмна уста без език, кехлибарено око на лисицата. Лицето и движенията остават от Flow.
   FOX_WORK=<папка> python clip29_3_phone.py [кадри за проба]  -> O.npy (или p.png)"""
import sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from scipy.interpolate import splprep,splev
from clip26_common import *
V=np.load(W+'V.npy'); z=np.load(W+'pose.npz'); C=z['C']; N=rd(HERE+'/clip29/new-listens.png','null'); O=up(V[0]); K2=182; N[714:]=N[713]
Yk,Xk=np.mgrid[0:720,0:1280].astype(np.float32); x6,y6=Xk/2,Yk/2
def sim(p,c): a,b=p[0]/100,p[1]/100; return np.array([[1+a,-b,p[2]-a*c[0]+b*c[1]],[b,1+a,p[3]-b*c[0]-a*c[1]],[0,0,1]])
def circ(a,b): s=b[2]/a[2]; return np.array([[s,0,b[0]-s*a[0]],[0,s,b[1]-s*a[1]],[0,0,1.]])
def shape(pts,soft=.7,corner=()):       # гладко очертание през точки в пиксели на 640
    P=np.array(pts,float); t,_=splprep([np.r_[P[:,0],P[0,0]],np.r_[P[:,1],P[0,1]]],s=len(P)*.05,per=1); x,y=splev(np.linspace(0,1,500),t); return nd.gaussian_filter(poly(np.stack([x,y],1),k=2).astype(np.float32),soft)
Mr,Mb,Mb2=mats('room',2),mats('body',2),mats('body2',2)
HAND=shape([(98.3,196),(100.5,191),(104.5,186.5),(110,181.3),(116,177.6),(122,176.4),(129,177.8),(135,182.2),(139,188),(139.8,193.5),(138,199.5),(134.5,205.5),(132.3,212),(131.3,219),(131.5,226),(133.3,233.5),(143,230.5),(153,232),(163,238),(168,246),(163,254),(155,260),(148,264.3),(138,268),(127,270),(117,267.3),(109,260.5),(104,250.5),(101.8,240),(100.3,226),(99,210)])
EAR=shape([(95.5,125.8),(100,122.7),(106,121.4),(113,121.5),(119,124),(123.5,129),(125.4,136),(125.7,145),(124.4,153),(121,159),(115,161.7),(111.8,163.5),(114.5,169),(119,176.5),(121,184),(112,187),(104,189.8),(100,183.5),(95,174),(90.3,162),(87,152),(84.6,144.5),(85.3,138),(89,131)])
MOU=shape([(134,203),(139.5,200.5),(145,204.4),(150.5,205.4),(154.5,202.6),(160,198.7),(166,196.7),(173,196.8),(179,199.3),(183.5,204),(187.5,209),(190.3,215),(190.8,221),(189,226.7),(185.5,231.3),(181.5,235),(176,238),(168,239.4),(160,238.4),(153,235.2),(146,230.6),(138,225),(130,221.5),(129,212)])
fade=1-ss(155,167,x6+.35*(y6-245))*(y6>228)      # ръката се влива в рамото
ARM=np.maximum(np.maximum(HAND*fade,EAR),MOU); RECV=np.maximum(EAR,MOU); FRONT=MOU*ss(140.5,143,x6)      # дръжката е зад ръката, долният край е пред нея
# сенките от слушалката и ръката върху главата: отношение на новата към старата картинка, изгладено под самата ръка
lum=lambda a:a.mean(2); rat=np.clip(lum(N)/np.maximum(lum(O),1),.5,1.1); on=(white(O)>.9)&(ARM<.02)&(np.hypot(x6-C[0,0],y6-C[0,1])<C[0,2]-1.5); on=nd.binary_erosion(on,iterations=2).astype(np.float32)
SH=(nd.gaussian_filter(rat*on,6)+1e-4)/(nd.gaussian_filter(on,6)+1e-4); near=nd.gaussian_filter(nd.binary_dilation(ARM>.5,iterations=22).astype(np.float32),10); SH=np.clip(1+(np.minimum(SH,1)-1)*np.clip(near*1.3,0,1),.55,1)
def under(mask,cover,sg):                 # цветът на mask и под cover, изгладен от видимата част
    w=((mask>.97)&(cover<.02)).astype(np.float32); w=nd.binary_erosion(w>0,iterations=2).astype(np.float32); f=sum(k*np.stack([nd.gaussian_filter(N[...,q]*w,s) for q in range(3)]+[nd.gaussian_filter(w,s)],-1) for s,k in ((sg,1),(sg*4,.01),(sg*14,.0001))); q=f[...,3:]; return np.where(q>1e-9,f[...,:3]/np.maximum(q,1e-9),N)
hid=nd.gaussian_filter(nd.binary_dilation(RECV*(1-HAND*(x6<142))>.03,iterations=3).astype(np.float32),1)[...,None]; NH=N*(1-hid)+under(HAND,RECV*(x6>141),4)*hid; edgeH=nd.binary_dilation(HAND>.03,iterations=2)&~nd.binary_erosion(HAND>.97,iterations=4)&(x6<141); NH=np.where(edgeH[...,None],under(HAND,RECV*(x6>141),2.5),NH)
hid=nd.gaussian_filter(nd.binary_dilation(HAND*(x6<142)>.03,iterations=3).astype(np.float32),1)[...,None]; NR=N*(1-hid)+under(RECV,HAND*(x6<142),4)*hid
TRI=shape([(130,219),(138,223),(147,229),(144,233),(133.5,237),(130,229)],.5); DOOR=np.zeros_like(N)+np.median(N[2*225:2*230,2*134:2*137].reshape(-1,3),0)      # през пролуката до лакътя се вижда вратата
# тялото без старата ръка (само първата сцена) и стаята зад нея
wN=nd.gaussian_filter(white(N),.7); lb,k=nd.label(wN>.5); body=lb==lb[2*310,2*200]; body=nd.binary_fill_holes(nd.binary_dilation(body,iterations=2)); FB=np.where(body,wN,0); FB=np.where(nd.binary_erosion(body,iterations=5),1,FB)
TOR=FB*ss(228,236,y6)*(1-ss(172,190,x6)); TOR=np.where(y6>=358.5,0,TOR)
old=nd.binary_dilation((abs(N-O).mean(2)>8)&(x6>112)&(x6<168)&(y6>226),iterations=2); old=nd.binary_opening(old,iterations=2); RMV=nd.gaussian_filter(nd.binary_dilation(old,iterations=9).astype(np.float32),2.5)*(x6<172)
hole=nd.binary_dilation((FB>.04)|(ARM>.04),iterations=5); w=(~hole).astype(np.float32); num=den=0
for sg,k in ((5,1),(16,.02),(50,.0004)): num=num+k*np.stack([nd.gaussian_filter(N[...,q]*w,(sg*.7,sg)) for q in range(3)],-1); den=den+k*nd.gaussian_filter(w,(sg*.7,sg))[...,None]
BG=np.where(hole[...,None],num/den,N)
# втората сцена: стената зад старата ръка и краят на торса, в координатите на кадър 182
V2=up(np.median(V[178:187],0)); 
cy=np.array([150,172,180,190,200,215,230,245,260,272,281,290,300]); cx=np.array([101,97,94,90.5,88,86.4,86,86.4,87.4,88.3,88.8,89,89]); cr=np.array([104,103,101.5,97,93.5,91.5,91,91.5,95,95,91,90,90]); X0=np.interp(y6[:,0],cy,cx)[:,None]; X1=np.interp(y6[:,0],cy,cr)[:,None]
WALL=np.zeros_like(V2); TR=np.zeros_like(V2)
for r in range(720):
    a=V2[r,2*40:2*56].mean(0); WALL[r]=a; q=int(2*X1[r,0])+5; TR[r]=V2[r,q:q+8].mean(0)
WALL=nd.gaussian_filter1d(WALL,3,axis=0); rng=np.random.default_rng(5); WALL=WALL+nd.gaussian_filter(rng.normal(0,1,(720,1280,1)),(1.2,1.2,0))*2.2; TR=nd.gaussian_filter1d(TR,6,axis=0)
edge=np.clip((x6-X0)/9,0,1); TR=TR*(.93+.07*edge)[...,None]
top=ss(163,170,y6)*(1-ss(281,286,y6)); RW=top*ss(56,62,x6)*(1-ss(-.35,.35,x6-X0)); RT=top*ss(-.35,.35,x6-X0)*(1-ss(0,4,x6-X1-1.5))
A2h=circ(C[0],C[K2]); 
def gains():                               # разлика в светлината между картинката и клипа, по бузата
    Y,X=np.mgrid[140:200:2,150:182:2].astype(np.float32); a=samp(N,2*X,2*Y); g=[]
    ok=(samp(ARM,2*X,2*Y)<.01)
    for n in range(240): x,y=app(circ(C[0],C[n]),X,Y); g.append([np.median((samp(V[n].astype(np.float32),x,y)/np.maximum(a,1))[ok][:,q]) for q in range(3)])
    g=np.array(g); g=g/g[0]; 
    for s in (slice(0,167),slice(167,240)): g[s]=nd.gaussian_filter1d(nd.median_filter(g[s],(15,1),mode='nearest'),6,axis=0,mode='nearest')
    arm=lambda A,a,b,c,d:np.median(A[a:b,c:d].reshape(-1,3)[white(A[a:b,c:d].astype(np.float32)).ravel()>.9],0); q=arm(V[K2],185,248,72,86)/arm(V[0],258,325,126,140); print('ръката във втората сцена',q.round(3)) ; g[167:]*=np.minimum(q,1.06)/g[K2]
    return np.clip(g,.8,1.2)
G=gains()
def mouth(out,n):                        # отворената уста: тъмна отвътре, без червен език
    c=C[n]; s=c[2]/C[0,2]; u,v=(x6-c[0])/s,(y6-c[1])/s; reg=(np.hypot(u,v)<C[0,2]-7)&(v>46)&(u>-12); l=out.mean(2); red=out[...,0]-out[...,1]
    seed=reg&(((red>24)&(l<112))|(l<62)); lb,k=nd.label(seed); 
    if not k: return out
    th=nd.maximum(nd.distance_transform_edt(seed),lb,range(1,k+1)); keep=np.isin(lb,1+np.nonzero(np.array(th)>3.4*s**.5)[0])
    if not keep.any(): return out
    a=nd.binary_dilation(keep,iterations=3)&reg; a=nd.gaussian_filter(np.where(nd.binary_erosion(nd.binary_fill_holes(keep),iterations=1),1,a*np.clip((150-l)/45,0,1)),.6)[...,None]
    d=np.clip(l*.38,14,34)[...,None]*np.array([1.12,1,.92]); return out*(1-a)+d*a
def eye(out,n):
    if n<173: return out
    b=(slice(2*112,2*152),slice(2*362,2*412)); p=out[b]; l=p.mean(2); sat=(p.max(2)-p.min(2))/np.maximum(p.max(2),1); s=(sat<.36)&(l>95); dk=nd.binary_dilation((l<48)&(sat<.75),iterations=5); lb,k=nd.label(s)
    if not k: return out
    best=max(range(1,k+1),key=lambda i:((lb==i)&dk).sum()*((lb==i).sum()<520)); m=lb==best
    if m.sum()<8 or not (m&dk).any() or m.sum()>=520: return out
    a=nd.gaussian_filter((nd.binary_dilation(m,iterations=3)*np.clip((.66-sat)/.22,0,1)*np.clip((l-40)/35,0,1)),.5)[...,None]; q=np.clip(l/205,0,1.1)[...,None]
    out=out.copy(); out[b]=p*(1-a)+(q*np.array([206,138,34]))*a; return out
def frame(n):
    two=n>=167; out=up(V[n]); g=G[n]; c=C[n]; ins=1-ss(-1.2,.2,np.hypot(x6-c[0],y6-c[1])-c[2]) if not two else 0
    if two: H=circ(C[0],c); S2=Mb2[n]@np.array([[1,0,-4.],[0,1,1],[0,0,1]])@A2h; B=S2
    else: H=circ(C[0],c); B=Mb[n]
    ih,ib=np.linalg.inv(H),np.linalg.inv(B); hx,hy=app(ih,x6,y6); bx,by=app(ib,x6,y6); touched=np.zeros((720,1280))
    if not two:
        rx,ry=app(np.linalg.inv(Mr[n]),x6,y6); a=(samp(RMV,2*bx,2*by)*(1-ins))[...,None]; out=out*(1-a)+samp(BG,2*rx,2*ry)*a; touched=np.maximum(touched,a[...,0])
        a=(samp(TOR,2*bx,2*by)*(1-ins))[...,None]; out=out*(1-a)+samp(N,2*bx,2*by)*g*a; touched=np.maximum(touched,a[...,0])
    else:
        kx,ky=app(np.linalg.inv(Mb2[n]),x6,y6); hd=ss(-1.2,.2,np.hypot(x6-c[0],y6-c[1])-c[2]); gg=G[n]/G[K2]
        a=(samp(RW,2*kx,2*ky)*hd)[...,None]; out=out*(1-a)+samp(WALL,2*kx,2*ky)*a; t=(samp(RT,2*kx,2*ky)*hd)[...,None]; out=out*(1-t)+samp(TR,2*kx,2*ky)*gg*t; touched=np.maximum(a[...,0],t[...,0])
    s=samp(SH,2*hx,2*hy); out=out*s[...,None]; touched=np.maximum(touched,(s<.985)*1.)
    out=mouth(out,n); out=eye(out,n) if two else out
    gr=g.mean(); layer=lambda out,A,M,x,y,g:(lambda a:(out*(1-a)+samp(A,2*x,2*y)*g*a,a[...,0]))(samp(M,2*x,2*y)[...,None])
    t=ss(212,262,hy); ax,ay=hx+(bx-hx)*t,hy+(by-hy)*t
    if not two: out,a=layer(out,DOOR,TRI,hx,hy,1.); touched=np.maximum(touched,a)
    out,a=layer(out,NR,RECV,hx,hy,gr); touched=np.maximum(touched,a); out,a=layer(out,NH,HAND*fade,ax,ay,g); touched=np.maximum(touched,a); out,fr=layer(out,NR,FRONT,hx,hy,gr)
    sw=np.array([1.3*np.sin(n/24*1.9),0]); k=H[0,0]; p0=np.array(app(H,166,236.5)); 
    if two: P=[p0,p0+[3,44]+sw,np.array([88.,246])+sw,np.array([34.,250])+sw*.5,np.array([-12.,218])]
    else:
        q=lambda x,y:np.array(app(B,x,y)); P=[p0,q(168,300)+sw,q(128,352)+sw,np.array(app(Mr[n],42,338))+sw*.5,np.array(app(Mr[n],-14,296))]
    cc,ca=cord(P,1.75*k,1.6*(k if two else Mr[n][0,0])); ca=ca*(1-fr); out=out*(1-ca[...,None])+cc*ca[...,None]; touched=np.maximum(touched,ca)
    d=down(out).round().clip(0,255); m=(down(touched.astype(np.float32))>.004)|(abs(down(out)-V[n]).max(2)>2.5); return np.where(m[...,None],d,V[n]).astype(np.uint8)
if __name__=='__main__':
    L=eval(sys.argv[1]) if len(sys.argv)>1 else range(240)
    with ProcessPoolExecutor(5,mp_context=get_context("fork")) as ex: R=np.stack(list(ex.map(frame,L)))
    if len(sys.argv)>1: print('светлина',G[[0,60,120,166,167,200,239]].round(3).tolist()); wr(W+'p.png',np.concatenate([np.concatenate(list(R[i:i+3]),1) for i in range(0,len(R),3)],0))
    else: np.save(W+'O.npy',R); print(R.shape)
