"""Клип 10: лисицата се промушва ЗАД дядо, под ръката му на вратата, и излиза. Дядо е цял отпред през цялото време.
Тялото му идва от чистите кадри 88 (преди тя да стигне до него) и 137 (след като мине), подредено по раменете и стъпалата във всеки кадър."""
from h import *
from food9 import poly
SH=(360,640); YY,XX=np.mgrid[0:360,0:640].astype(np.float64)
pl=lambda P,k,ox,oy,dx=0,dy=0:[((x-dx)/k+ox,(y-dy)/k+oy) for x,y in P]
def pm(P,s=.6): return nd.gaussian_filter(poly(P,0,0,SH,1),s)
ip=lambda D,n:np.interp(n,sorted(D),[D[k] for k in sorted(D)])
ss=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
# --- тялото без дясната ръка, кадър 88
B88=pl([(410,100),(395,265),(360,340),(325,420),(303,500),(296,580),(303,640),(308,700),(312,740),(318,800),(318,900),(322,980),(328,1080),(330,1150),(322,1230),(312,1300),(306,1370),(310,1420),(325,1455),(350,1470),(385,1472),(405,1466),(420,1458),(445,1468),(470,1462),(495,1458),(520,1464),(545,1458),(580,1462),(610,1450),(630,1420),(625,1390),(600,1355),(565,1320),(540,1300),(540,1260),(550,1200),(565,1120),(580,1040),(590,960),(597,900),(625,885),(650,900),(670,960),(690,1040),(695,1100),(692,1180),(680,1260),(668,1330),(662,1390),(675,1412),(740,1418),(820,1425),(900,1433),(960,1435),(1020,1428),(1065,1415),(1080,1395),(1075,1370),(1045,1340),(990,1310),(930,1280),(895,1262),(885,1240),(895,1160),(905,1080),(915,1000),(920,900),(920,800),(925,760),(940,700),(948,640),(950,560),(945,490),(930,430),(912,370),(905,320),(908,250),(905,140),(820,150),(700,155),(600,140),(500,115)],10,110,150)
# --- тялото с ръката, кадър 137
B137=pl([(650,145),(600,165),(560,195),(520,235),(485,275),(455,315),(430,360),(412,405),(400,450),(395,500),(388,560),(380,610),(376,660),(380,710),(390,760),(410,800),(440,830),(480,848),(505,850),(510,880),(513,950),(517,1020),(518,1090),(512,1150),(502,1200),(498,1250),(506,1290),(525,1320),(550,1345),(580,1355),(605,1345),(625,1350),(650,1352),(690,1355),(720,1345),(750,1350),(780,1335),(795,1310),(790,1280),(770,1250),(740,1225),(715,1205),(705,1185),(712,1150),(725,1090),(740,1020),(755,950),(768,890),(780,855),(800,848),(815,865),(825,920),(830,980),(827,1040),(815,1100),(800,1170),(790,1230),(785,1280),(800,1300),(850,1298),(930,1305),(1010,1318),(1080,1322),(1130,1310),(1160,1290),(1168,1265),(1155,1240),(1120,1215),(1070,1185),(1020,1160),(1000,1150),(1000,1120),(1015,1040),(1027,960),(1037,880),(1045,810),(1055,740),(1067,690),(1078,630),(1083,560),(1083,500),(1078,440),(1068,380),(1060,330),(1055,250),(1035,178),(950,185),(880,182),(800,175),(720,162)],8,90,140)
HAND137=pl([(560,150),(480,270),(400,420),(370,640),(385,770),(440,850),(530,875),(600,840),(620,760),(650,650),(630,560),(570,480),(600,380),(660,270),(660,160)],8,90,140)
A92=pl([(470,165),(380,190),(330,220),(290,260),(255,310),(220,370),(180,440),(150,510),(130,580),(120,640),(110,700),(112,770),(125,840),(150,900),(185,945),(220,968),(260,972),(300,960),(340,935),(365,895),(380,840),(386,790),(375,740),(350,690),(325,640),(305,605),(340,610),(390,625),(430,632),(455,620),(465,600),(455,575),(425,555),(385,540),(362,530),(385,480),(420,430),(460,375),(480,330),(500,250)],12,120,145)
A110=pl([(530,120),(470,150),(410,185),(350,230),(300,275),(265,325),(235,385),(215,440),(205,500),(205,550),(215,610),(240,680),(280,750),(330,810),(390,855),(450,880),(500,880),(550,865),(590,830),(620,780),(640,720),(645,670),(630,620),(600,580),(560,545),(525,520),(505,500),(560,505),(605,510),(625,490),(620,460),(595,440),(545,430),(490,430),(455,440),(480,405),(515,345),(530,290),(550,210)],12,120,145)
L113=pl([(215,440),(215,300),(262,262),(330,285),(400,320),(470,355),(540,378),(620,385),(700,378),(800,352),(860,320),(910,265),(960,210),(1020,165),(1080,125),(1130,108),(1170,112),(1195,140),(1195,180),(1170,205),(1140,235),(1190,238),(1240,212),(1250,240),(1270,280),(1300,310),(1350,330),(1400,320),(1430,310),(1440,350),(1438,420),(1425,480),(1390,530),(1330,575),(1250,605),(1150,622),(1050,625),(950,625),(850,630),(750,645),(650,655),(560,645),(480,630),(400,610),(330,590),(262,575),(238,540)],16,200,145)
# дясната ръка по кадри 110-124 (истинската остава)
q=12.237
AR={110:[(142.1,172.1),(149.2,164.2),(164.2,157.5),(165.4,169.2),(161.7,176.3),(157.9,181.7),(160.8,180.8),(165.4,180.8),(170.4,182.1),(172.1,185.4),(170,187.3),(166.3,187.1),(162.3,186.7),(167.5,190.8),(172.5,196.7),(173.6,202.5),(170,213.3),(161.7,218.3),(152.5,216.3),(142.5,206.3),(137.1,191.7),(137.9,181.7)],
112:pl([(215,305),(330,165),(505,60),(480,285),(425,395),(370,490),(400,478),(460,475),(520,490),(552,535),(520,590),(480,612),(445,612),(505,665),(540,730),(545,800),(500,910),(415,955),(320,920),(225,810),(165,630),(137,500)],q,125,150),
114:pl([(200,310),(330,155),(510,60),(480,285),(420,395),(370,510),(372,550),(440,562),(500,600),(528,640),(500,680),(460,705),(425,712),(465,765),(495,825),(498,880),(455,985),(380,1028),(290,990),(200,860),(150,690),(137,510)],q,125,150),
117:pl([(200,335),(330,165),(510,60),(490,290),(420,420),(375,520),(370,595),(430,610),(485,650),(515,700),(480,740),(440,750),(400,752),(430,820),(455,890),(452,945),(410,1035),(335,1065),(240,1015),(175,880),(150,720),(137,520)],q,125,150),
121:pl([(195,370),(320,180),(510,60),(500,285),(430,410),(380,520),(370,615),(430,650),(485,710),(513,765),(500,795),(455,800),(405,795),(420,850),(443,940),(440,990),(400,1070),(330,1097),(240,1050),(170,920),(140,740),(140,520)],q,125,150)}
AR[92]=pl([(255,310),(330,220),(470,165),(490,290),(440,405),(380,510),(395,540),(430,555),(455,575),(466,600),(450,622),(410,630),(310,608),(335,660),(372,730),(386,795),(350,920),(260,972),(185,945),(125,840),(110,710),(140,545)],12,120,145)
AR[125]=[(x,y+(1.6 if y>190 else .6)) for x,y in AR[121]]; AR[132]=[(x+.2,y+(1.6 if y>190 else .6)) for x,y in AR[125]]
def armR(n):
    if n<110:   # от отпусната до отпусната: рамото върви равномерно, дланта плавно
        t=(n-92)/18; w=np.array([t]*6+[float(ss(t))]*16)[:,None]; return np.array(AR[92])*(1-w)+np.array(AR[110])*w
    K=[k for k in sorted(AR) if k>=110]; n=min(max(n,K[0]),K[-1]); i=max(0,min(len(K)-2,np.searchsorted(K,n)-1)); t=(n-K[i])/(K[i+1]-K[i]); return np.array(AR[K[i]])*(1-t)+np.array(AR[K[i+1]])*t
# --- опорни точки: дясно рамо, ляво рамо, десен край на стъпалата (x), долу (y)
RSx={88:150,90:154.5,92:157.5,96:160.5,100:162.3,104:163.4,108:164.3,113:164.8,120:165.6,124:167,130:169,137:170}
RSy={88:159.8,90:159.3,92:158.5,96:157,100:156,104:155.3,113:154.6,120:155.4,124:155.6,130:156,137:157}
LNx={88:200.5,90:205,92:208.5,96:210.8,100:212.4,104:213.8,108:215.4,113:217.6,120:218.8,124:219.4,130:219.4,137:219.4}
LNy={88:163.3,90:165.5,92:166,96:163.5,100:162,104:161.2,113:161.7,120:162.2,137:162.3}
RFx={88:140.5,90:140.9,92:142,94:143.2,96:143.7,98:144.3,100:144.7,104:145.3,108:146.1,113:147.8,116:148.7,120:149.8,124:150.3,130:151,137:152.3}
RFy={88:297.5,92:298.1,96:299,100:299.6,104:300.1,108:301,113:302.4,116:302.9,120:304,124:305.2,130:307.2,137:309.4}
LTx={88:218,92:219,96:220.5,100:222,104:223.3,108:225,113:227,116:227.8,120:229.3,124:230.8,130:234.1,137:236}
LTy={88:293.3,92:293.8,96:294.4,100:294.8,104:295.6,108:296.5,113:298,116:298.7,120:299.6,124:300.8,130:303.2,137:305.3}
KS=[RSx,RSy,LNx,LNy,RFx,RFy,LTx,LTy]
def lm(n):
    if n in (88,137): return np.array([D[n] for D in KS],float)
    w=np.exp(-.5*(np.arange(-3,4)/1.4)**2); w/=w.sum(); return np.array([sum(a*ip(D,min(max(n+k,88),137)) for a,k in zip(w,range(-3,4))) for D in KS])
def inv(src,n):
    """за всяка точка в кадър n: откъде се взима в чистия кадър src"""
    a,b=lm(n),lm(src); u=(XX-a[0])/(a[2]-a[0]); v=(YY-a[1])/(a[5]-a[1])
    for _ in range(8):
        v=(YY-(a[1]+(a[3]-a[1])*u))/((a[5]-a[1])*(1-u)+(a[7]-a[3])*u); xl=a[0]+(a[4]-a[0])*v; xr=a[2]+(a[6]-a[2])*v; u=np.clip((XX-xl)/(xr-xl),-1.5,2.5)
    x=(b[0]+(b[4]-b[0])*v)*(1-u)+(b[2]+(b[6]-b[2])*v)*u; y=(b[1]+(b[5]-b[1])*v)*(1-u)+(b[3]+(b[7]-b[3])*v)*u; return x,y
smp=lambda A,x,y:np.stack([nd.map_coordinates(A[...,k],[y,x],order=1,mode='nearest') for k in range(A.shape[2])],-1) if A.ndim==3 else nd.map_coordinates(A,[y,x],order=1,mode='nearest')
def spread(I,m):
    i=nd.distance_transform_edt(m<.97,return_indices=True)[1]; return I[i[0],i[1]]
def sprite(I,P,er=1,s=.6):
    m=poly(P,0,0,SH,1); core=nd.binary_erosion(m>.97,iterations=er).astype(np.float32); return nd.gaussian_filter(m,s),spread(I,core)
def sim(p0,p1,q0,q1):
    """обратна подобна трансформация: от кадъра (q) към спрайта (p)"""
    z=(complex(*p1)-complex(*p0))/(complex(*q1)-complex(*q0)); W=(XX+1j*YY-complex(*q0))*z+complex(*p0); return W.real,W.imag
over=lambda O,C,m:O*(1-m[...,None])+C*m[...,None]
def tps(dst,src):
    """гладко преминаване от точките dst (в кадъра) към src (в образеца)"""
    d=np.array(dst,float); s_=np.array(src,float); U=lambda r2:np.where(r2>0,r2*np.log(np.maximum(r2,1e-9)),0); N=len(d); K=U(((d[:,None]-d[None])**2).sum(-1))+np.eye(N)*8; Q=np.c_[np.ones(N),d]; A=np.zeros((N+3,N+3)); A[:N,:N]=K; A[:N,N:]=Q; A[N:,:N]=Q.T; W=np.linalg.solve(A,np.r_[s_,np.zeros((3,2))]); X=XX.ravel(); Y=YY.ravel(); o=W[N]+X[:,None]*W[N+1]+Y[:,None]*W[N+2]
    for i in range(N): o+=U((X-d[i,0])**2+(Y-d[i,1])**2)[:,None]*W[i]
    return o[:,0].reshape(SH),o[:,1].reshape(SH)
lum=lambda A:A@np.array([.3,.59,.11],np.float32)
GAP=pl([(780,855),(800,848),(815,865),(825,920),(830,980),(827,1040),(815,1100),(800,1170),(790,1230),(785,1280),(795,1310),(770,1250),(740,1225),(715,1205),(705,1185),(712,1150),(725,1090),(740,1020),(755,950),(768,890)],8,90,140)
HEAD90=[(130,122),(133,136),(141,148),(150,156.5),(156,160.3),(166,163.2),(178,165.8),(190,167.2),(205,166.3),(212,164.3),(218.3,161.4),(224,157.5),(229,152.6),(232.3,147),(234.3,140.7),(236,130),(236,122)]
def match(G,ref,box,n,c,r=4,keep=.5):
    x0,y0,x1,y1=box; T=G[ref][y0:y1,x0:x1]; C=np.zeros((2*r+1,2*r+1)); cx,cy=int(round(c[0])),int(round(c[1]))
    for j in range(2*r+1):
        for i in range(2*r+1):
            X,Y=cx-r+i,cy-r+j; d=np.abs(G[n][y0+Y:y1+Y,x0+X:x1+X]-T).max(-1).ravel(); C[j,i]=np.partition(d,int(len(d)*keep))[:int(len(d)*keep)].mean()
    j,i=np.unravel_index(C.argmin(),C.shape); f=lambda a,b,c_:0 if a-2*b+c_<=0 else float(np.clip(.5*(a-c_)/(a-2*b+c_),-.5,.5))
    return cx-r+i+(f(C[j,i-1],C[j,i],C[j,i+1]) if 0<i<2*r else 0),cy-r+j+(f(C[j-1,i],C[j,i],C[j+1,i]) if 0<j<2*r else 0),float(C.min())
def gain(O,C,ok,s,prior=.02):
    """светлината на чистото тяло се изравнява по това, което се вижда от него в кадъра"""
    g0=np.array([np.median(O[...,k][ok]/np.maximum(C[...,k][ok],1)) for k in range(3)]) if ok.sum()>150 else np.ones(3); w=ok.astype(np.float32); W=nd.gaussian_filter(w,s)
    return np.stack([(nd.gaussian_filter(O[...,k]*w,s)+prior*g0[k]*60)/(nd.gaussian_filter(C[...,k]*w,s)+prior*60) for k in range(3)],-1).clip(.7,1.35)
def notfox(F,n):
    A=nd.gaussian_filter(F[n],(.5,.5,0)); L=lum(A); rb=A[...,0]-A[...,2]; return nd.binary_erosion(~np.where(floor(n)>4,L<72,(rb>16)|(L<30)),iterations=3)
def floor(n):
    """колко е под ръба на вратата (под)"""
    b=lm(min(max(n,88),137)); return YY-(282+(XX-228+(152.3-b[4]))*.19-(305.3-b[7]))
def door(F,frames,ref=88,box=(216,236,296,318)):
    """вратата и подът от кадър 88, преди лисицата да ги закрие, подредени в другите кадри"""
    g=lambda n:nd.gaussian_filter(F[n].mean(-1),1.); c=((box[0]+box[2]-1)/2,(box[1]+box[3]-1)/2); m=np.zeros(SH,bool); m[box[1]:box[3],box[0]:box[2]]=1; m&=notfox(F,ref); T={ref:(np.array([1,0,0,1,0,0],float),0)}; T0=g(ref)
    for n in frames:
        s=ref+(1 if n>ref else -1); q=T[n-(1 if n>ref else -1)][0].copy(); I0=g(n); gy,gx=np.gradient(I0); NF=notfox(F,n).astype(np.float32); reg=np.array([9,9,9,9,.0006,.0006])*3e4
        for _ in range(2):
            x=q[0]*(XX-c[0])+q[1]*(YY-c[1])+c[0]+q[4]; y=q[2]*(XX-c[0])+q[3]*(YY-c[1])+c[1]+q[5]; ok=m&(nd.map_coordinates(NF,[y,x],order=0)>.5); yy,xx=np.nonzero(ok); t=T0[yy,xx]; u,v=xx-c[0],yy-c[1]; p0=q.copy()
            for _ in range(40):
                X=q[0]*u+q[1]*v+c[0]+q[4]; Y=q[2]*u+q[3]*v+c[1]+q[5]; Sm=lambda A:nd.map_coordinates(A,[Y,X],order=1,mode='nearest'); I=Sm(I0); a=np.median(I/np.maximum(t,5)); r=I-a*t; w=1/(1+(r/6)**2); Jx,Jy=Sm(gx),Sm(gy); J=np.stack([Jx*u,Jx*v,Jy*u,Jy*v,Jx,Jy],1); d=np.linalg.solve((J*w[:,None]).T@J+np.diag(reg),(J*w[:,None]).T@r+reg*(q-p0)); q=q-d
                if np.abs(d[4:]).max()<.003: break
        T[n]=(q,float(np.median(np.abs(r))))
    return T,c
def warpf(I,q,c):
    B=np.linalg.inv(np.array([[q[0],q[1]],[q[2],q[3]]])); X=XX-c[0]-q[4]; Y=YY-c[1]-q[5]; return smp(I,B[0,0]*X+B[0,1]*Y+c[0],B[1,0]*X+B[1,1]*Y+c[1])
HEAD110=[(139,126),(142.5,131.5),(148,140),(156,148.5),(164.6,154.9),(176,159),(190,161.8),(204,162.5),(216.5,161.4),(226,156.8),(234,150.2),(240,143),(244,135),(246,126)]
L137=pl([(985,400),(985,250),(1035,178),(1080,205),(1130,240),(1170,270),(1205,287),(1260,285),(1310,272),(1360,245),(1400,200),(1440,160),(1480,138),(1510,140),(1520,158),(1510,180),(1485,210),(1520,212),(1565,206),(1610,220),(1645,250),(1663,290),(1655,330),(1630,365),(1590,390),(1540,400),(1460,408),(1380,410),(1300,420),(1220,428),(1150,420),(1100,405),(1068,385)],8,90,140)
OLD={125:(160,241,200,279),126:(161,238,203,278),127:(162,233,212,278),128:(165,230,218,279),129:(167,226,227,286),130:(170,217,233,283),131:(174,212,235,286),132:(174,207,240,288)}
def seam(O,C,m,g0,s=10,prior=.12):
    """светлината на C се изравнява с O там, където двете се виждат и си приличат"""
    ok=m&(np.abs(O-C*g0).max(-1)<24); w=nd.binary_erosion(ok,iterations=1).astype(np.float32); return np.stack([(nd.gaussian_filter(O[...,k]*w,s)+prior*g0[k]*140)/(nd.gaussian_filter(C[...,k]*w,s)+prior*140) for k in range(3)],-1).clip(.75,1.3)
def level(O,C,m):
    d=m&(np.abs(O-C).max(-1)<40); return np.array([np.median(O[...,k][d])/np.median(C[...,k][d]) for k in range(3)]) if d.sum()>200 else None
def step(n):
    """с колко се вдигат лапите: тя е по-навътре от него"""
    return 13*np.where(XX<200,ss((XX-151)/20),ss((300-XX)/58))*ss((n-82)/6)
def calm(I,t=44):
    """без оранжевия отблясък на козината по ръба на ръката"""
    e=np.maximum(I[...,0]-I[...,2]-t,0); return I+np.stack([-e*.35,e*.1,e*.5],-1)
def clean(I,P,top=None):
    m0=poly(P,0,0,SH,1)>.95; m=nd.binary_erosion(m0,iterations=1); E=nd.gaussian_filter(I,(.4,.4,0))
    if top is not None: m&=(YY<top)|nd.binary_erosion(m0,iterations=4)|((E[...,0]-E[...,2]<56)&(lum(E)>112))
    J=spread(I,m.astype(np.float32)); return calm(np.where(nd.binary_erosion(m)[...,None],I,nd.gaussian_filter(np.where(m[...,None],I,J),(.9,.9,0)) if top is not None else np.where(m[...,None],I,J)))
grow=lambda m,k:nd.binary_dilation(m,iterations=k)
def big(m,k):
    lab,c=nd.label(m); 
    return m if not c else np.isin(lab,1+np.nonzero(nd.sum(np.ones(SH),lab,range(1,c+1))>k)[0])
EAR1={92:(226,139),93:(216,145),94:(206.7,144),95:(196.7,145.7),96:(187,145),97:(180,141.7),98:(171.7,139.7),99:(166,139),100:(160,141),101:(154,144),102:(148,147)}
EAR2={93:(238,146),94:(230,147),95:(225,150),96:(220,150),97:(211,148),98:(208,147),99:(201,147),100:(195,147),101:(191,148),102:(187,150),103:(183,152),104:(178,154)}
XL={104:302,106:300,108:274,111:247,114:239.5,117:220,120:213,123:210,126:207}
def prep(V):
    F=V.astype(np.float32); R=V.copy(); G={n:nd.gaussian_filter(F[n],(.7,.7,0)) for n in range(88,138)}
    m88,c88=sprite(F[88],B88,2); m137,c137=sprite(F[137],B137,2); h137=nd.gaussian_filter(grow(poly(HAND137,0,0,SH,1)>.5,6).astype(np.float32),1.6); ca92=clean(F[92],AR[92]); ca110=clean(F[110],AR[110]); l113,cl=sprite(F[113],L113,2); l137,cl7=sprite(F[137],L137,2); gp=nd.gaussian_filter(poly(GAP,0,0,SH,1),.8); hd,hc=sprite(F[110],HEAD110,1); mm=(YY<147.5)&(XX>193)&(XX<230); w_=((hd>.95)&~grow(mm,1)&(YY>147)).astype(np.float32); sm_=np.stack([nd.gaussian_filter(hc[...,k]*w_,4)/np.maximum(nd.gaussian_filter(w_,4),1e-4) for k in range(3)],-1); hc=np.where((mm&(nd.gaussian_filter(w_,4)>1e-3))[...,None],sm_,hc)
    HL={}; c=(0,0)
    for n in range(112,95,-1): x,y,e=match(G,113,(250,150,280,180),n,c,3,.4); HL[n]=(x,y,e); c=(x,y)
    hx=lambda n:float(HL[n][0]) if n>=97 else -15.4-.35*(97-n); hy=lambda n:float(HL[n][1]) if n>=97 else -1.2-.1*(97-n)
    Tb,cb=door(F,range(89,128)); Ta,_=door(F,range(87,82,-1)); Td={**Ta,**Tb}; LV={}; PB=nd.gaussian_filter(grow(m88>.5,2).astype(np.float32),.6)
    # общата светлина на тялото, изгладена във времето
    for n in range(91,133):
        A=nd.gaussian_filter(F[n],(.5,.5,0)); L=lum(A); sk=(L>88)&(A[...,0]-A[...,2]<52)&(A[...,0]>=A[...,2]); r=[]
        for m,cc,src in ((m88,c88,88),(m137,c137,137)):
            x,y=inv(src,n); M=smp(m,x,y)>.9; M=nd.binary_erosion(M,iterations=2)&sk; 
            if n>=110: M&=~grow(poly(armR(n),0,0,SH,1)>.1,2)
            else: M&=(YY>225)|(XX>190)
            r.append(level(F[n],smp(cc,x,y),M))
        LV[n]=r
    def lev(k,n):
        q=[(np.exp(-.5*((j-n)/3.)**2),LV[j][k]) for j in LV if LV[j][k] is not None and abs(j-n)<9]; return sum(a*b for a,b in q)/sum(a for a,_ in q) if q else np.ones(3)
    return dict(F=F,m88=m88,c88=c88,m137=m137,c137=c137,h137=h137,ca92=ca92,ca110=ca110,l113=l113,cl=cl,l137=l137,cl7=cl7,gp=gp,hd=hd,hc=hc,hx=hx,hy=hy,cb=cb,Td=Td,PB=PB,lev=lev)
def one(n):
    F,m88,c88,m137,c137,h137,ca92,ca110,l113,cl,l137,cl7,gp,hd,hc,hx,hy,cb,Td,PB,lev=[Z[k] for k in 'F m88 c88 m137 c137 h137 ca92 ca110 l113 cl l137 cl7 gp hd hc hx hy cb Td PB lev'.split()]
    if 1:
        f=F[n]; O=f.copy(); Fs=nd.gaussian_filter(f,(.4,.4,0)); L=lum(Fs); rb=Fs[...,0]-Fs[...,2]; body=n>=91; b=lm(n) if body else None
        if body:
            x8,y8=inv(88,n); x7,y7=inv(137,n); w7=float(ss((n-104)/14.)); M8=smp(m88,x8,y8); C8=smp(c88,x8,y8); M7=smp(m137,x7,y7); C7=smp(c137,x7,y7); H7=smp(h137,x7,y7)
            armp=poly(armR(n),0,0,SH,1) if n>=110 else np.zeros(SH,np.float32); armn=nd.gaussian_filter(armp,.6); vis=(M8>.95)&(M7>.95)&~grow(armp>.05,2)&(L>85)&(rb<56)
            if n<110: vis&=(YY>225)|(XX>192)
            C8=C8*seam(f,C8,vis,lev(0,n)); C7=C7*seam(f,C7,vis&(H7<.05),lev(1,n)); ok7=((H7<.03)&(M7>.95)&(M8>.95)).astype(np.float32); C8=C8*(1-w7)+w7*C8*np.stack([(nd.gaussian_filter(C7[...,k]*ok7,7)+.02*100)/(nd.gaussian_filter(C8[...,k]*ok7,7)+.02*100) for k in range(3)],-1).clip(.8,1.25); W7=w7*(1-H7); BC=C8*(1-W7[...,None])+C7*W7[...,None]; BM=M8*(1-W7)+M7*W7; Gp=smp(gp,x7,y7); hip=ss((XX-b[2]+14)/6)*ss((252-YY)/8); BC[...,2]-=hip*np.maximum(BC[...,2]-(BC[...,0]-14),0)
        # 1) краката на лисицата малко по-навътре, за да е зад него
        if n<=126:
            q,_=Td[n]; P=warpf(F[88],q,cb); vp=notfox(F,n)&(YY>250)&(XX>216)&(XX<296); g=np.array([np.median(f[...,k][vp]/np.maximum(P[...,k][vp],4)) for k in range(3)]) if vp.sum()>200 else np.ones(3); w=vp.astype(np.float32); P=P*np.stack([(nd.gaussian_filter(f[...,k]*w,9)+6*g[k])/(nd.gaussian_filter(P[...,k]*w,9)+6) for k in range(3)],-1).clip(.6,1.5)
            D=np.abs(nd.gaussian_filter(f-P,(.6,.6,0))).max(-1); fl=floor(n); wf=ss((fl+2)/4); like=np.maximum(ss((rb-12)/12),ss((40-L)/12))*(1-wf)+ss((52-L)/14)*wf; a=ss((D-10)/14)*like
            dk=np.maximum(ss((88-L)/22),ss((rb-60)/16)); sn=np.zeros(SH,bool)
            PM=warpf(PB,q,cb)
            if body: sn=(Gp>.4)|(BM>.4)|(PM>.1); a=np.where(sn,dk,a); PG=smp(F[137],x7,y7); PG=PG*np.array([np.median(f[...,k][vp]/np.maximum(P[...,k][vp],4)) for k in range(3)]).clip(.8,1.2) if vp.sum()>200 else PG; P=np.where(((Gp>.3)|(BM>.4)|(PM>.1))[...,None],PG,P)
            a=a*ss((86-L)/16)*(XX<ip(XL,n))
            zone=(YY>243)&(YY<316)&(XX>149)&(XX<302); core=nd.binary_opening((a>.5)&zone,iterations=2); core=big(core,45); a=a*nd.gaussian_filter(grow(core,2).astype(np.float32),.6)*zone; a=nd.gaussian_filter(a,.4)
            P0=P.copy(); w=(~grow(a>.1,2)&(YY>250)&(D<90)&~((fl<0)&((rb>18)|(L>85)))&~((fl>=0)&(rb<5))); w&=~grow(BM>.05,1) if body else True; w=w.astype(np.float32); P=np.stack([P[...,k]*((nd.gaussian_filter(f[...,k]*w,4)+.012*60)/(nd.gaussian_filter(P[...,k]*w,4)+.012*60)).clip(.35,1.4) for k in range(3)],-1)
            if n>=116: u_=(XX>205)*(1-ss((fl+5)/4)); P=over(P,P0,u_)
            A=step(n); ys=YY.copy(); sy=lambda y:ss((y-246)/50.)
            for _ in range(12): ys=YY+A*sy(ys)
            if (a>.85).sum()>30:
                ca=spread(f,np.where((a>.85),1.,0.)); ca=np.where((a>.85)[...,None],f,ca); a2=nd.map_coordinates(a,[ys,XX],order=1)*(1 if n<116 else (XX<205)); c2=smp(ca,XX,ys); mv=ss((ys-YY)/.8); ad=nd.gaussian_filter(grow(a>.12,3).astype(np.float32),.7)
                N=O*(1-ad[...,None])+P*ad[...,None]; N=over(N,c2,a2); O=O*(1-mv[...,None])+N*mv[...,None]
        if 116<=n<=118:   # остатък от стария му крак до ръба на вратата
            u_=(XX>207)&(XX<221)&(YY>242)&(YY<276)&(BM<.5)&(L>92)&(rb>-14); O=over(O,P0,nd.gaussian_filter(grow(u_,1).astype(np.float32),.6))
        if body:
            # 2) дядо цял: истинското му тяло, а каквото е закривала лисицата, е от чистите кадри
            df=np.abs(nd.gaussian_filter(f-BC,(.6,.6,0))).max(-1); IN=BM>.4; fox=((df>28)|(rb>64)|(L<70))&IN
            if 93<=n<110: fox|=IN&(YY<226)
            if 110<=n<=124: fox|=IN&(YY>188)&(YY<262)
            if n in OLD: x0,x1,y0,y1=OLD[n]; fox|=IN&(((np.abs(XX-(x0+x1)/2)/((x1-x0)/2+1))**2.6+(np.abs(YY-(y0+y1)/2)/((y1-y0)/2+1))**2.6)<1)
            if n<93: fox&=(XX>184)
            cz=grow(armp>.3,4)&(YY<armR(max(n,110))[6][1]-1.5)
            if n>=110: fox&=~(cz&(rb<64))
            fox=big(fox,25); fm=nd.gaussian_filter(grow(nd.binary_closing(fox,iterations=3),6).astype(np.float32),2.4); fm=np.where(cz&(n>=110),nd.gaussian_filter(grow(fox,2).astype(np.float32),.7),fm); GI=f*(1-fm[...,None])+BC*fm[...,None]
            # краят на крака му, който се показва извън чистото тяло
            rim=grow(BM>.5,5)&(BM<.9)&(YY>228)&(YY<286)&(L>92)&(rb<50)&(rb>4)&(nd.uniform_filter(L,3)>95)&~((n>=116)&(XX>205)); rim=nd.gaussian_filter(rim.astype(np.float32),.6)*(1-ss((rb-44)/12)); GI=np.where((BM<.3)[...,None],f,GI); GM=np.maximum(BM,rim)
            if n>=110:
                GI=over(GI,clean(f,armR(n),armR(n)[6][1]+3),armn*np.where(cz,nd.gaussian_filter(grow(fox,1).astype(np.float32),.6),nd.gaussian_filter((grow(fox,5)).astype(np.float32),1.))); GM=GM*(1-armn)+armn*np.where(BM>.3,1.,0.); GM=np.maximum(GM,BM)
            O=over(O,GI,GM)
            # 3) дясната ръка: отпусната, вместо да минава през лисицата
            BX=spread(BC,BM)
            if 93<=n<110:
                Pn=armR(n); x,y=tps(Pn,AR[92]); x1,y1=tps(Pn,AR[110]); k=float(ss((n-95)/12)); M=pm(Pn); C=smp(ca92,x,y)*(1-k)+smp(ca110,x1,y1)*k
                un=grow(M>.5,2)&grow(BM>.5,5)&(YY>b[1]+1); O=over(O,BX*(1-.2*(BM<.6))[...,None],nd.gaussian_filter(un.astype(np.float32),.6)); O=over(O,C,M)
            # 4) лявата ръка на бравата: лисицата минава под нея
            if 92<=n<113:
                s0=(b[2],b[3])
                if n==92: q0,q1,ml,cc=(219.4,162.3),(285.,176.),l137,cl7; s1=(s0[0]+58*np.cos(.42),s0[1]+58*np.sin(.42))
                else: q0,q1,ml,cc=(217.6,161.7),(281.,163.),l113,cl; s1=(281+hx(n),163+hy(n))
                x,y=sim(q0,q1,s0,s1); M=smp(ml,x,y); O=over(O,BX,nd.gaussian_filter((grow(M>.3,1)&(XX<s0[0]+12)&(XX>s0[0]-6)).astype(np.float32),.6)*ss((s0[0]+12-XX)/4)*(M>.02)); O=over(O,smp(cc,x,y)*(lev(0,n)/lev(0,112))*1.,M*ss((x-q0[0]+1)/10))
            # 5) брадичката му пред ушите ѝ
            if 92<=n<=105:
                if n>92: O=over(O,BX*.93,nd.gaussian_filter((grow(((rb>58)|(L<85))&(BM<.6),2)&grow(BM>.5,4)&(YY<max(b[1],b[3])+3)&(XX>b[0]+2)&(XX<(b[2]+1 if n<=100 else 188))).astype(np.float32),.5)*(1-np.clip(BM*1.3,0,1)))
                r=lm(110); dx,dy=(b[0]+b[2]-r[0]-r[2])/2,(b[1]+b[3]-r[1]-r[3])/2; M=smp(hd,XX-dx,YY-dy); C=smp(hc,XX-dx,YY-dy)
                # къде са ушите: връх и основа
                E=np.zeros(SH,bool)
                for Q,(bx,by),h0,h1 in ((EAR1,(14,24),4,11),(EAR2,(-2,22),7,18)):
                    if n in Q or min(Q)<n<max(Q):
                        px,py=ip({k:v[0] for k,v in Q.items()},n),ip({k:v[1] for k,v in Q.items()},n); u=((XX-px)*bx+(YY-py)*by)/(bx*bx+by*by); d=np.abs((XX-px)*by-(YY-py)*bx)/np.hypot(bx,by); E|=(u>-.12)&(u<1.6)&(d<h0+(h1-h0)*np.clip(u,0,1.3))
                fx=((rb>70)|((L<96)&(rb>4)))&E
                if n==92: fx&=XX>222
                if n==93: fx&=~((XX<213.5)&(YY<149))
                if n==94: fx&=~((YY<143.7)&(XX<218))
                low=(M>.2)&~(nd.shift(M,(-(11 if n>=100 else 6),0),order=0)>.5)&(XX<(b[2]-10 if n<100 else 186))&(XX>b[0]-4)&(n>=94)
                fx=grow(nd.binary_closing(big(fx,3),iterations=2),3)|low; fm=nd.gaussian_filter(fx.astype(np.float32),.8)*M; sk=(M>.95)&(L>98)&(rb<72)&~grow(fx,1)&(YY>b[3]-26)&~((XX>186)&(XX<224)&(YY<147)); g0=np.array([np.median(f[...,k][sk]/C[...,k][sk]) for k in range(3)]); w=sk.astype(np.float32); C=C*np.stack([(nd.gaussian_filter(f[...,k]*w,5)+.03*g0[k]*140)/(nd.gaussian_filter(C[...,k]*w,5)+.03*140) for k in range(3)],-1).clip(.75,1.3); O=over(O,C,fm)
        return np.clip(O+.5,0,255).astype(np.uint8)
def runall(V,frames=range(83,133),k=5):
    global Z
    import multiprocessing as mp
    Z=prep(V[:138]); R=V.copy()
    with mp.get_context('fork').Pool(k) as p:
        for n,r in zip(frames,p.map(one,frames,1)): R[n]=r
    return R
if __name__=='__main__':
    import sys
    V=np.load('V10.npy')
    if len(sys.argv)>1:   # само някои кадри, за бърза проба
        fr=[n for a in sys.argv[1:] for n in range(int(a.split('-')[0]),int(a.split('-')[-1])+1)]; R=np.load('R.npy'); R[fr]=runall(V,fr)[fr]; np.save('R.npy',R)
    else: np.save('R.npy',runall(V))
