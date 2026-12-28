import numpy as np, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from scipy.ndimage import gaussian_filter, map_coordinates, binary_opening, binary_closing, binary_dilation, binary_erosion, binary_fill_holes, label, distance_transform_edt
import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); import os; S=os.environ['WORK'].rstrip('/')+'/'
v=np.load(S+'v33.npy',mmap_mode='r'); H,W=360,640; P=np.load(S+'P.npy'); CTR=((298.5,143.),(318.5,272.)); BASE=292.6
wall,floor=np.load(S+'wall.npy'),np.load(S+'floor.npy'); Y0,Y1,X0,X1=196,352,150,470
Y,X=np.mgrid[Y0:Y1,X0:X1].astype(np.float32)
def fwd(k,n,x,y):
    p=P[k][n]; cx,cy=CTR[k]; u,w=(x-cx)/100,(y-cy)/100; return x+p[0]+p[1]*u+p[2]*w, y+p[3]+p[4]*u+p[5]*w
def inv(k,n,x,y,mix=None):
    p=P[k][n] ; cx,cy=CTR[k]; M=np.linalg.inv(np.array([[1+p[1]/100,p[2]/100],[p[4]/100,1+p[5]/100]])); dx,dy=x-cx-p[0],y-cy-p[3]; return cx+M[0,0]*dx+M[0,1]*dy, cy+M[1,0]*dx+M[1,1]*dy
def grab(im,x,y): return np.stack([map_coordinates(im[...,q],[y,x],order=1,mode='nearest') for q in range(3)],-1) if im.ndim==3 else map_coordinates(im,[y,x],order=1,mode='nearest')
# горният ръб на ръката на героя в опорни кадри (клетки по 12: x=176+a/12, y=208+b/12)
ARM={0:[(75,70),(180,165),(230,230),(290,280),(340,315),(440,330)],30:[(40,60),(160,165),(210,215),(250,285),(290,335),(340,352),(430,360)],60:[(30,70),(140,165),(190,240),(230,300),(280,345),(340,370),(410,378)],
100:[(0,100),(90,175),(140,245),(190,310),(240,350),(300,378),(370,385)],120:[(0,115),(100,185),(150,265),(200,330),(250,365),(310,382),(385,386)],128:[(40,115),(135,190),(200,265),(250,300),(310,317),(475,315)],
134:[(75,130),(170,200),(240,265),(300,305),(350,320),(510,315)],140:[(85,140),(180,205),(250,265),(310,315),(360,335),(530,325)],146:[(75,140),(180,215),(235,290),(280,335),(340,385),(430,420),(550,428)],
152:[(65,125),(150,205),(200,275),(250,340),(300,400),(340,450),(360,480)],158:[(65,120),(160,200),(210,280),(250,350),(290,410),(330,470)],164:[(85,120),(160,200),(220,290),(270,370),(310,430),(340,470)],
172:[(125, 158), (190, 228), (250, 318), (300, 398), (335, 453), (370, 503), (390, 531)],
182:[(130, 158), (200, 233), (265, 333), (320, 418), (370, 488), (390, 516)],
195:[(145, 158), (210, 233), (270, 318), (320, 398), (370, 473), (390, 501)],
210:[(150, 168), (225, 233), (285, 328), (335, 403), (380, 473), (400, 501)],
225:[(155, 158), (230, 233), (295, 338), (350, 418), (395, 483), (415, 511)],
239:[(145, 158), (235, 238), (300, 338), (360, 428), (410, 493), (430, 521)]}
# пръстите зад консервата: десният им ръб (x=225+a/12, y=218+b/12)
HAND={0:[(180,165),(205,185),(220,215),(218,235),(225,265),(225,310)],20:[(170,155),(205,185),(220,215),(218,240),(230,265),(225,310)],60:[(155,235),(185,245),(205,280),(205,320),(200,380)],90:[(140,195),(165,205),(178,250),(180,290),(170,350)],110:[(125,235),(155,250),(172,290),(178,320),(178,360)],120:[(150,225),(175,235),(190,280),(190,330)],
124:[(190,165),(225,185),(242,215),(235,250),(240,290),(240,340)],128:[(225,108),(265,133),(280,163),(275,198),(280,248),(275,308)],134:[(265,93),(305,113),(325,143),(315,178),(330,218),(320,278)],140:[(290,118),(325,138),(348,178),(340,218),(352,258),(348,318)],143:[(310,188),(345,208),(362,250),(355,290),(362,330)],146:[(325,223),(360,258),(370,330)],149:[(330,320),(365,350),(370,400)]}
CAKE=np.load(S+'cake.npy'); CC=(351.,230.)  # място на тортата по кадри (от 100 нататък) и очертанието ѝ с чинията в кадър 200
POLY=np.array([(332,212.8),(328.5,214.2),(326,217.5),(325.3,225),(326,234.6),(318,235.8),(309,238.9),(314.2,241.4),(321.7,243.3),(327.5,245.2),(331.7,248.5),(336.7,250),(346.7,250.8),(355,252.5),(372,252.5),(372,212.8)])
def cover(n):  # каква част от всеки пиксел е торта или чиния
    p=CAKE[n-100]; q=np.array(CC)+p[:2]+(POLY-CC)*(1+p[2]); s4=(np.arange(4)+.5)/4-.5; c=np.zeros(X.shape,np.float32)
    for a in s4:
        for b in s4:
            x,y=X+a,Y+b; io=np.zeros(X.shape,bool)
            for i in range(len(q)):
                (x1,y1),(x2,y2)=q[i],q[i-1]; io^=((y1>y)!=(y2>y))&(x<(x2-x1)*(y-y1)/(y2-y1+1e-9)+x1)
            c+=io
    ux,uy=CC[0]+(X-CC[0]-p[0])/(1+p[2]),CC[1]+(Y-CC[1]-p[1])/(1+p[2]); return c/16,(ux>297)&(ux<351)&(uy<257)&(uy>217.5),ux<340,(uy>253)|(ux<345)
def path(D,n,x0,y0):
    def rs(k):
        p=np.array(D[k],float); q=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; t=np.linspace(0,q[-1],40); return np.stack([x0+np.interp(t,q,p[:,0])/12,y0+np.interp(t,q,p[:,1])/12],1)
    K=sorted(D); 
    if n>=K[-1]: return rs(K[-1])
    b=next(k for k in K if k>n); a=[k for k in K if k<=n][-1]; w=(n-a)/(b-a); return rs(a)*(1-w)+rs(b)*w
def template():
    GY,GX=np.mgrid[0:H,0:W].astype(np.float32); at=lambda r:np.median(np.stack([grab(np.asarray(v[n]).astype(np.float32),*fwd(1,n,GX,GY)) for n in r]),0)
    T,T0=at(range(44,112,4)),at(range(4,7)); a=np.clip((GX-368)/6,0,1)[...,None]; T=T*(1-a)+T0*a
    edge=np.interp(np.arange(H),[214,218,238,240,246,250,262,275,290,300,322],[246,246,246,250,286,288,287,281,273,268,266])
    for y in range(214,324): e=int(edge[y])+3; T[y,:e]=T[y,e:e+8].mean(0)
    T2=T.copy()
    # ръбът на ваната зад ръката: истински, от края на клипа, когато ръката е свалена
    L=at(range(200,240,3))
    for y in range(213,241):
        x0=int(178+max(0,y-216)*.62); row=L[y].copy(); k=T[y,251:259].mean(0)/L[y,247:255].mean(0); row=row*k
        row[225:249]=row[218:225].mean(0)*(1-np.linspace(0,1,24))[:,None]+T[y,249:253].mean(0)*np.linspace(0,1,24)[:,None]; row[:x0]=row[x0:x0+6].mean(0); T[y,:249]=row[:249]
        if y<=238: k2=L[y,218:225].mean(0); late=L[y].copy(); late[225:249]=k2*(1-np.linspace(0,1,24))[:,None]+L[y,249:253].mean(0)*np.linspace(0,1,24)[:,None]; late[:x0]=late[x0:x0+6].mean(0); T2[y,:280]=late[:280]
    return T,T2
def basis(x,y): u,w=(x-300)/90,(y-272)/50; return np.stack([1+0*u,u,w,u*u,u*w,w*w],-1)
def gains():
    '''светлината върху ваната кадър по кадър: гладка промяна спрямо образеца, следи се от предишния кадър'''
    g=np.zeros((240,6,3)); 
    for order in (range(61,240),range(59,-1,-1)):
        c=np.zeros((6,3))
        for n in order:
            I=np.asarray(v[n][Y0:Y1:2,X0:X1:2]).astype(np.float32); ux,uy=inv(1,n,X[::2,::2],Y[::2,::2]); T=grab(TT,ux,uy); z=(uy>221)&(uy<290)&(ux>242)&(ux<372); D=basis(ux,uy); q=np.log((I+4)/(T+4))
            for it in range(4):
                e=np.abs(q-D@c); w=(z&(e.max(2)<(.16 if it<2 else .11)))
                w=binary_erosion(w,iterations=1)
                if w.sum()<150: break
                J=D[w]; A=J.T@J+np.diag([2,8,8,30,30,30]); c=c+np.linalg.solve(A,J.T@(q[w]-J@c)); 
            g[n]=c
    from scipy.ndimage import gaussian_filter1d
    return gaussian_filter1d(g,1.5,axis=0,mode='nearest')
def one(n):
    I=np.asarray(v[n][Y0:Y1,X0:X1]).astype(np.float32); ux,uy=inv(1,n,X,Y); wx,wy=inv(0,n,X,Y); T=grab(TT,ux,uy); gain=np.exp(np.clip(basis(np.clip(ux,205,385),np.clip(uy,218,300))@GG[n],-.3,.6)); T=T*gain
    if n>=147: lt=np.clip((278-ux)/4,0,1)*np.clip((238.3-uy)/1,0,1)*(uy>213.5); T=np.where((lt>.5)[...,None],grab(TL,ux,uy),T)
    # чистият фон: стената се движи със стената, подът постепенно с предмета върху него
    Bw=grab(wall,wx,wy); fx_,fy_=fwd(0,n,0*X[0]+320,0*X[0]+BASE); base=fwd(0,n,X,0*X+BASE)[1]; k=np.clip((Y-base)/26,0,1); fx,fy=wx*(1-k)+ux*k,wy*(1-k)+uy*k; Bf=grab(floor,fx,fy)
    m=np.clip((Y-base)/1.3+.5,0,1)[...,None]; B=Bw*(1-m)+Bf*m
    top=fwd(0,n,X,0*X+215.9)[1]; zone=(Y>top)&(uy<323); d=gaussian_filter((np.abs(I-T).mean(2)+.6*np.ptp(I-T,axis=2))/np.maximum(1,T.mean(2)/70),.6)
    # къде се вижда втората вана (или сянката ѝ)
    right=397+0*X; DOOR=np.interp(n,[0,2,4,6,8,10,12,14],[426,416,408,400,394,388,385,382]); ok=(d<11)&zone&(ux<right); main=binary_opening(ok&(ux>240),iterations=1); lab,q=label(main); bg=np.zeros_like(ok)
    if q:
        cnt=np.bincount(lab.ravel()); 
        for c in range(1,q+1):
            if cnt[c]>60: bg|=lab==c
    left=binary_opening(ok&(ux<=262)&(uy<250),iterations=1); lab,q=label(left|(bg&(uy<250)))
    for c in range(1,q+1):
        w=lab==c
        if w.sum()>30 and uy[w].min()<236: bg|=w
    # вляво: по-дебели предмети, без тънки ивици от ръба; вдясно в началото: всичко до вратата
    lz=zone&(ux<264)&(uy<243); fg=zone&~bg; keep=binary_opening(fg,structure=np.ones((7,1)))&binary_dilation(binary_opening(fg,structure=np.ones((3,4))),iterations=1); bg|=lz&~keep
    if n<=105: bg|=(Y>top)&(ux>262)&(ux<372)&(uy<238)
    p=path(ARM,n,176,208); line=np.interp(X[0],p[:,0],p[:,1],left=-1,right=999); sd=line-Y  # над ръката = фон
    if n>=100:
        cv,cn,cl,cb=cover(n); cn=cn&zone&(X<DOORX[n]-.5)&((ux>290)|((ux>262)&(uy<242))); bg=np.where(cn,cv<.5,bg)
        if 105<n<=126: fz=zone&(ux>290)&(X<DOORX[n]); bg=np.where(fz&(cv==0),True,bg)
    sh=np.zeros_like(bg)
    if 118<=n<=148: sh=zone&(ux>300)&(X<DOORX[n]-1)&(X<405)&(uy>240)&(cv==0)&cb&((I.mean(2)<42)|((I[...,0]-I[...,2]>24)&(I.mean(2)<75)&(X<DOORX[n]-4)))&~bg; sh=binary_dilation(sh,iterations=1)&zone&(cv==0)&(I.mean(2)<56)&(X<DOORX[n]-1); bg|=sh
    lm=(X<=p[-1,0])&zone; bg&=~(lm&(sd<0)); la=lm&(sd>=0)&(uy<246); bg|=la&(d<24)
    fl=zone&(uy>288)&(ux>258)&(ux<340); bg|=fl&(I.mean(2)<T.mean(2)+6)
    strip=(uy>235)&(uy<243)&(I.mean(2)<92)&((ux<204)|(ux>240))&(ux<290)&(n>=152)&~(lm&(sd<0)); bg|=strip
    h=path(HAND,n,225,218); hr=np.interp(Y[:,0],h[:,1],h[:,0],left=-99,right=h[-1,0])[:,None]; hand=(X<hr)&(X>hr-8)&(n<150); bg&=~hand; hs=(np.abs(X-hr)<3)&(Y<h[-1,1])&(n<150)
    if n<=14: bg|=zone&(ux>300)&(X<DOOR-1)
    # дупки: в предметите не остава фон, във фона не остават точици
    bg=binary_closing(bg,iterations=2)&zone&((ux<right)|((n<=14)&(X<DOOR-1))); fgl,q=label(zone&~bg); cnt=np.bincount(fgl.ravel())
    for c in range(1,q+1):
        if cnt[c]<(160 if ux[fgl==c].max()<285 and uy[fgl==c].max()<240 else 40): bg|=fgl==c
    lab,q=label(bg); cnt=np.bincount(lab.ravel())
    for c in range(1,q+1):
        if cnt[c]<30: bg&=lab!=c
    # светлината върху ваната днес спрямо образеца
    core=binary_erosion(bg,iterations=2).astype(np.float32); r=np.stack([gaussian_filter(core*I[...,c],14)+1e-3*1 for c in range(3)],-1)/np.stack([gaussian_filter(core*T[...,c],14)+1e-3*1 for c in range(3)],-1); r=np.clip(r,.85,1.2); light=(r*gain)**.7
    # мек ръб: колко от пиксела е фон
    if n>=150:  # консервата, която героят е оставил: ляв край, десен край, горен ръб
        kf=[150,151,152,153,155,158,162,166,170,175,180,190,239]; cl_,cr_,ct_=[np.interp(n,kf,q) for q in ([221.3,222,221.7,221.7,221.7,222,223.3,224.2,225,225.8,226.7,228.3,231.2],[253,253,253,253,253,254.2,255.3,256.7,257.8,258.3,259.5,261.2,265.7],[238,240.8,243.3,244.2,245.3,245.7,246.2,246.4,247.6,247.8,248.2,248.3,249.1])]
        CAN=(X>=cl_-.3)&(X<=cr_+.3)&(Y>=ct_-.4); bg=bg&~CAN
    bg=np.where((n<=105)&(ux>366)&zone,X<DOORX[min(n,105)],bg); inn,outt=binary_erosion(bg,iterations=1),~binary_dilation(bg,iterations=2); Fw=outt.astype(np.float32); F=np.stack([gaussian_filter(Fw*I[...,c],1.8) for c in range(3)],-1)/(gaussian_filter(Fw,1.8)[...,None]+1e-6)
    Tr=T*r; den=((Tr-F)**2).sum(2); al=np.clip(((I-F)*(Tr-F)).sum(2)/np.maximum(den,1),0,1); soft=np.clip(gaussian_filter(bg.astype(np.float32),.8)*1.0,0,1); c=np.clip((den-250)/600,0,1); al=al*c+soft*(1-c)
    a=np.where(inn,1,np.where(outt,0,al)); near=lm&(np.abs(sd)<2.5); sl=np.gradient(line); a=np.where(near,np.clip(sd/np.sqrt(1+np.clip(sl,-3,3)**2)+.5,0,1)*np.where(sd>1.2,a,1),a)
    if n>=100:
        a=np.where(cn,1-cv,a)
        if n>105: dz=(ux>366)&zone&(cv==0)&((n<=126)|((n<=142)&cl&(Y<CC[1]+CAKE[n-100][1]+4))); a=np.where(dz,np.clip(DOORX[n]-X,0,1),a)
    a=np.where(sh,1,a)
    a=np.where(hs,np.clip(X-hr+.5,0,1)*np.where(X>hr+.5,np.maximum(a,bg),1),a); a=np.where(strip,1,a)
    if n>=150: a=np.where(CAN,0,a)
    if n<=105: DX=DOORX[n]; dz=(ux>366)&zone; a=np.where(dz,np.clip(DX-X+.0,0,1),a)
    a=np.where(zone|(Y>top),a,0)*np.clip((323-uy)/5,0,1)*np.clip((Y-top)/1.2,0,1)
    NB=B*light; edgev=I-a[...,None]*(Tr-NB); solid=gaussian_filter(inn.astype(np.float32),.7)*inn*np.clip((323-uy)/5,0,1)*np.clip((Y-top)/1.2,0,1); grain=gaussian_filter(np.random.default_rng(n).normal(0,1,I.shape[:2]),.5)[...,None]*.7; out=edgev*(1-solid[...,None])+(NB+grain)*solid[...,None]
    res=np.asarray(v[n]).copy(); res[Y0:Y1,X0:X1]=np.clip(out,0,255).round(); return res,(a*255).astype(np.uint8)
TT,TL=template()
def doors():
    from scipy.ndimage import median_filter; out=[]
    for n in range(146):
        a=np.asarray(v[n][240:285] if n<=105 else v[n][270:295]).astype(float).mean(0); w=a[:,0]-a[:,1]; lo=370 if n<=105 else 380; out.append(next((x-1+np.clip((2-w[x-1])/(w[x]-w[x-1]),0,1) for x in range(lo,440) if (w[x:x+4]>2).all()),np.nan))
    q=np.array(out); z=median_filter(q,5); z[:14]=q[:14]; return np.r_[z+np.interp(np.arange(146),[0,60,95,104,112,118,146],[1.1,1.3,2.,2.5,2.5,2.,1.6]),np.full(94,999.)]
DOORX=doors()
if __name__=='__main__': GG=gains(); np.save(S+'gains.npy',GG)
else: GG=np.load(S+'gains.npy')
if __name__=='__main__':
    todo=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else list(range(240))
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(one,todo,chunksize=max(1,len(todo)//12)))
    if len(todo)<100:
        rows=[]
        for n,(im,a) in zip(todo,R):
            c=((im[150:350,150:470]/255.)**(1/1.5)*255); c=np.repeat(np.repeat(c,2,0),2,1); m=np.zeros((200,320),np.float32); m[46:200]=a[:154]; m=np.repeat(np.repeat(m,2,0),2,1)[...,None]*np.ones(3); rows.append(np.concatenate([c,m],1))
        while len(rows)%2: rows.append(rows[-1]*0)
        g=np.concatenate([np.concatenate(rows[i:i+2],1) for i in range(0,len(rows),2)],0).astype(np.uint8)
        subprocess.run([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{g.shape[1]}x{g.shape[0]}','-i','-',S+'one.png'],input=g.tobytes())
    else: np.save(S+'o33.npy',np.stack([x[0] for x in R])); np.save(S+'a33.npy',np.stack([x[1] for x in R]))
