"""Клип 10: лисицата минава ПРЕД дядо и излиза, без да минава през него.
1) кадри 125-140: опашката, която беше останала в крака му, се маха (краката са от следващите кадри) и истинската опашка и заден крак се изнизват отпред наляво, под ръката му;
2) кадри 102-104: ушите на лисицата остават пред ръката, която я гали."""
from h import *
from food9 import poly
def fit(V,ref,n,box,mask=None,p0=None,it=60):
    """къде отива парче от кадър ref в кадър n: 6 числа (афинно), и по един множител за цвят"""
    g=lambda k:nd.gaussian_filter(V[k].astype(np.float32).mean(-1),1.2); yy,xx=np.mgrid[box[1]:box[3],box[0]:box[2]]; ok=np.ones(xx.shape,bool) if mask is None else mask[box[1]:box[3],box[0]:box[2]]; x,y=xx[ok].astype(float),yy[ok].astype(float); c=(x.mean(),y.mean()); T=g(ref)[yy[ok],xx[ok]]; G=g(n); gy,gx=np.gradient(G)
    p=np.array([1,0,0,1,0,0],float) if p0 is None else p0.copy(); u,v=x-c[0],y-c[1]
    for _ in range(it):
        X=p[0]*u+p[1]*v+c[0]+p[4]; Y=p[2]*u+p[3]*v+c[1]+p[5]; S=lambda A:nd.map_coordinates(A,[Y,X],order=1,mode='nearest'); I=S(G); a=(I@T)/(T@T); r=I-a*T; w=1/(1+(r/8)**2); Jx,Jy=S(gx),S(gy); J=np.stack([Jx*u,Jx*v,Jy*u,Jy*v,Jx,Jy],1); A=(J*w[:,None]).T@J+np.diag([200,200,200,200,.1,.1]); d=np.linalg.solve(A,(J*w[:,None]).T@r); p-=d
        if np.abs(d[4:]).max()<.002: break
    return p,c,float(np.median(np.abs(r)))
def warp(I,p,c,shape=(360,640)):
    A=np.array([[p[0],p[1]],[p[2],p[3]]]); B=np.linalg.inv(A); yy,xx=np.mgrid[0:shape[0],0:shape[1]].astype(np.float64); X=xx-c[0]-p[4]; Y=yy-c[1]-p[5]
    return np.stack([nd.map_coordinates(I[...,k],[B[1,0]*X+B[1,1]*Y+c[1],B[0,0]*X+B[0,1]*Y+c[0]],order=1,mode='nearest') for k in range(I.shape[2])],-1)
TAIL=[(440,395),(470,382),(505,358),(560,330),(630,316),(662,330),(700,372),(760,424),(800,464),(842,505),(877,540),(907,575),(928,620),(935,680),(918,737),(882,768),(840,771),(780,758),(720,738),(680,714),(640,692),(590,652),(540,602),(505,552),(480,505),(440,492)]
LEG=[(545,590),(640,680),(645,760),(662,830),(670,890),(650,918),(610,926),(580,905),(583,850),(573,780),(560,700)]
# бедрото над крака: в кадър 124 е скрито зад опашката, после се вижда между ръката и крака
THIGH=[(470,420),(560,430),(640,600),(642,690),(560,712),(520,600)]
HAND=[(312,190),(350,112),(470,120),(445,170),(420,215),(400,255),(400,305),(440,325),(465,358),(467,385),(442,396),(408,386),(396,396),(418,430),(428,480),(420,516),(388,541),(345,537),(310,502),(285,440),(278,350),(288,250)]
EAR=[(362,580),(380,540),(408,515),(430,512),(449,530),(459,580),(462,642),(440,637),(400,602)]
def spread(I,m):
    """цветовете от вътрешността се разливат навън, за да няма бял ръб"""
    i=nd.distance_transform_edt(m<.98,return_indices=True)[1]; return I[i[0],i[1]]
def sprite(I,pts,ox,oy,bl=.7,er=2):
    m=poly(pts,ox,oy,I.shape[:2],6); core=nd.binary_erosion(m>.98,iterations=er).astype(np.float32); return nd.gaussian_filter(m,bl),nd.gaussian_filter(spread(I,core),(.0,.0,0))
#      кадър: основа x,y  връх x,y  ширина
PATH={124:(170,221.7,244,266.7,1),125:(167.5,222,238,270,.98),126:(164.5,222,231,272.5,.96),128:(158,220,215.5,275,.91),130:(152,217,200.5,275.5,.86),132:(146.5,214.5,187,274.5,.82),134:(141,212,175,273,.78),136:(135.5,209.5,165,271,.74),138:(130,207,157.5,268.5,.70),140:(124,203.5,152,264.5,.66)}
LP={124:(0,0,1),125:(-9,-2,1),126:(-19,-5,1),127:(-29,-6,1),128:(-38,-5,1),129:(-46,-3,.8),130:(-52,-1,.4),131:(-56,0,0)}
OLD={125:(160,241,200,279),126:(161,238,203,278),127:(162,233,212,278),128:(165,230,218,279),129:(167,226,227,286),130:(170,217,233,283),131:(174,212,235,286),132:(174,207,240,288),133:(172,199,243,290),134:(172,198,246,296),135:(173,196,246,294),136:(174,192,250,292)}
def place(I,m,C,A,b):
    """A: 2x2 от спрайта към кадъра, b: отместване"""
    B=np.linalg.inv(A); yy,xx=np.mgrid[150:315,95:270].astype(np.float64); X=xx-b[0]; Y=yy-b[1]; u=B[0,0]*X+B[0,1]*Y; v=B[1,0]*X+B[1,1]*Y; S=lambda a:nd.map_coordinates(a,[v,u],order=1,mode='constant'); return S(m),np.stack([S(C[...,k]) for k in range(3)],-1)
GT=np.array([-.22,-.14,.05])
def run(V):
    R=V.copy(); F=V.astype(np.float32); f=lambda D,n:np.array([np.interp(n,sorted(D),[D[k][i] for k in sorted(D)]) for i in range(len(next(iter(D.values()))))])
    tm,tc=sprite(F[124],TAIL,90,150,.8,3); lm,lc=sprite(F[124],LEG,90,150,.7,2); th=nd.gaussian_filter(poly(THIGH,90,150,(360,640),6),.8); up=np.clip((262-np.arange(360))/22,0,1)[:,None,None]; lc=lc*(1-up*.8)+np.array([92,44,20])*up*.8; lm=np.maximum(lm,th); hm=nd.gaussian_filter(poly(HAND,90,150,(360,640),6),.5); em,ec=sprite(F[101],EAR,120,140,.6,2)
    # ушите пред ръката
    for n,(dx,dy) in {102:(-6,4),103:(-12,8),104:(-17.5,10)}.items():
        m=nd.shift(em,(dy,dx),order=1); C=np.stack([nd.shift(ec[...,k],(dy,dx),order=1,mode='nearest') for k in range(3)],-1); R[n]=np.clip(F[n]*(1-m[...,None])+C*m[...,None]+.5,0,255).astype(np.uint8)
    # чисти крака от кадър 137
    ref=137; mk=np.zeros((360,640),bool); mk[275:304,155:236]=1; mk[196:232,172:226]=1; mk[232:275,196:236]=1; mk[160:196,150:232]=1; p=None; T={}
    b0=np.array([170,221.7]); t0=np.array([244,266.7]); ax=t0-b0; L0=np.hypot(*ax); ex=ax/L0; ey=np.array([-ex[1],ex[0]]); ho=None
    for n in range(136,123,-1):
        occ=mk.copy()
        if n<134: occ[200:280,158:250]=0; occ[272:304,155:236]=1; occ[165:198,165:228]=1
        if n<126: occ[255:304,170:206]=0
        p,c,e=fit(V,ref,n,(150,160,238,304),occ,p); T[n]=(p.copy(),c,e)
    hb=(136,185,166,242)
    for n in range(125,141):
        O=F[n].copy()
        if n<=136:
            p,c,e=T[n]; C=warp(F[ref],p,c); x0,x1,y0,y1=OLD[n]; yy,xx=np.mgrid[0:360,0:640]; q=(np.abs((xx-(x0+x1)/2)/((x1-x0)/2))**2.6+np.abs((yy-(y0+y1)/2)/((y1-y0)/2))**2.6)<1
            if n==125: q[250:304,170:194]=1
            # светлината се изравнява по това, което е около дупката, за да няма шев
            ok=np.zeros((360,640),np.float32); ok[178:306,150:262]=1; ok[nd.binary_dilation(q,iterations=3)]=0; H0=nd.binary_dilation(nd.shift(hm,(np.interp(n,[124,136],[0,4]),0),order=1)>.05,iterations=2); ok[H0]=0; ok[np.abs(O-C).max(-1)>45]=0
            G=np.stack([nd.gaussian_filter(O[...,k]*ok,7)/np.maximum(nd.gaussian_filter(C[...,k]*ok,7),1e-3) for k in range(3)],-1); far=nd.gaussian_filter(ok,7)<.004; G[far]=np.median(G[ok>0],0); G=np.stack([nd.gaussian_filter(G[...,k],3) for k in range(3)],-1); C=C*np.clip(G,.75,1.3)
            w=nd.gaussian_filter(q.astype(np.float32),1.6); w[H0&(w<1)]*=1; O=O*(1-w[...,None])+C*w[...,None]
        # ръката му остава отгоре
        dy=np.interp(n,[124,136,140],[0,4,5]); dx=np.interp(n,[124,136,140],[0,1,1.5]); H=nd.shift(hm,(dy,dx),order=1)
        bx,by,tx,ty,wd=f(PATH,n); a=np.array([tx-bx,ty-by]); L=np.hypot(*a); fx=a/L; fy=np.array([-fx[1],fx[0]]); A=np.outer(fx,ex)*(L/L0)+np.outer(fy,ey)*wd; b=np.array([bx,by])-A@b0
        g=np.interp(n,[124,132,140],[0,.35,1])*GT+1
        op=np.interp(n,[139,140,141],[1,.5,0]); W=np.s_[150:315,95:270]; Q=O[W]; keep=(1-H[W])
        lx,ly,la=f(LP,n)
        if la>0:
            m,Cc=place(None,lm,lc,np.eye(2),np.array([lx,ly])); m=(m*la*keep)[...,None]; Q=Q*(1-m)+Cc*m
        m,Cc=place(None,tm,tc,A,b); sh=nd.gaussian_filter(nd.shift(m,(4,-1),order=1),2.5)*.22*op*keep*(1-m); Q=Q*(1-sh[...,None]); m=(nd.gaussian_filter(m,.5)*op*keep)[...,None]; Q=Q*(1-m)+Cc*g*m; O[W]=Q
        R[n]=np.clip(O+.5,0,255).astype(np.uint8)
    return R,{n:(T[n][0].round(3).tolist(),round(T[n][2],2)) for n in T}
if __name__=='__main__':
    V=np.load('V10.npy'); R,t=run(V); np.save('R10.npy',R); print(*t.items(),sep='\n')
    sheet(R,[122,124,125,126,127,128,129,130,131,132,133,134,135,136,138,139,140,141],(95,150,160,165),'r10a.jpg',k=3,cols=6,grid=0); sheet(R,[100,101,102,103,104,105],(120,130,95,85),'r10b.jpg',k=5,cols=3,grid=0)
