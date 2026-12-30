"""Слага наденицата и пюрето от вечерята (клип 8, кадър 200) в празните чинии на клип 9. Чиниите се следят кадър по кадър."""
from h import *
def poly(pts,ox,oy,shape,k=12,ss=4):
    p=np.array(pts,float)/k+[ox,oy]; H_,W_=shape; yy,xx=np.mgrid[0:H_*ss,0:W_*ss]; x=(xx+.5)/ss-.5; y=(yy+.5)/ss-.5; m=np.zeros(x.shape,bool); j=len(p)-1
    for i in range(len(p)):
        c=((p[i,1]>y)!=(p[j,1]>y)); d=p[j,1]-p[i,1]; m^=c&(x<(p[j,0]-p[i,0])*(y-p[i,1])/(d if abs(d)>1e-9 else 1e-9)+p[i,0]); j=i
    return m.reshape(H_,ss,W_,ss).mean((1,3)).astype(np.float32)
def track(V,ref,cr,box,init,frames):
    """намира мащаб и център на чинията във всеки кадър спрямо кадър ref"""
    g=lambda n:nd.gaussian_filter(V[n].astype(np.float32).mean(-1),1.); yy,xx=np.mgrid[box[1]:box[3],box[0]:box[2]].astype(np.float32); dx,dy=(xx-cr[0]).ravel(),(yy-cr[1]).ravel(); T=nd.map_coordinates(g(ref),[yy.ravel(),xx.ravel()],order=1); T=T-T.mean(); O={}
    for n in frames:
        G=g(n); gy,gx=np.gradient(G); s,cx,cy=init(n)
        for _ in range(40):
            X,Y=cx+s*dx,cy+s*dy; S=lambda A:nd.map_coordinates(A,[Y,X],order=1,mode='nearest'); I=S(G); a=(I-I.mean())@T/(T@T); r=I-I.mean()-a*T; w=1/(1+(r/12)**2); Jx,Jy=S(gx),S(gy); J=np.stack([Jx*dx+Jy*dy,Jx,Jy],1); J=J-J.mean(0); d=np.linalg.lstsq((J*w[:,None]).T@J+np.eye(3)*1e-3,(J*w[:,None]).T@r,rcond=None)[0]; s-=d[0]; cx-=d[1]; cy-=d[2]
            if abs(d[1])+abs(d[2])<.003: break
        O[n]=(s,cx,cy,float(np.abs(r).mean()))
    return O
if __name__=='__main__':
    V=np.load('V9.npy')
    K1={4:(215,288.5),60:(201.7,285.5),120:(183.7,280),150:(175.5,277.5),239:(164.5,273.2)}; Y1={4:266.2,60:275.9,120:289.3,150:294.6,239:302.4}
    ip=lambda D,n:np.interp(n,sorted(D),[D[k] for k in sorted(D)]); w1=lambda n:(ip({k:v[1]-v[0] for k,v in K1.items()},n)/102,ip({k:(v[0]+v[1])/2 for k,v in K1.items()},n),ip(Y1,n))
    a=track(V,150,(226.5,294.6),(184,291,292,322),w1,range(240)); print('дядо',[(n,*[round(float(x),2) for x in a[n]]) for n in (0,4,30,60,90,120,133,136,150,180,210,239)])
    c0=(350,297.8); K2={4:(.735,346,268.5),150:(1,350,297.8),239:(1.07,359.5,307.8)}
    b=track(V,150,c0,(335,290,425,322),lambda n:tuple(ip({k:v[i] for k,v in K2.items()},n) for i in range(3)),range(240)); print('лисица',[(n,*[round(float(x),2) for x in b[n]]) for n in (0,4,30,60,90,120,133,136,150,180,210,239)])
    np.save('t9.npy',np.array([[a[n][:3] for n in range(240)],[b[n][:3] for n in range(240)]]))
    for nm,A in (('дядо',a),('лисица',b)):
        Q=np.array([A[n][:3] for n in range(240)]); print(nm,'най-голям скок между кадри',np.abs(np.diff(Q,axis=0)).max(0).round(3),'грешка',max(A[n][3] for n in A))
SA=[(285,240),(310,195),(345,172),(400,165),(470,178),(540,200),(620,222),(760,230),(930,232),(975,250),(1005,290),(1012,330),(1000,387),(640,396),(400,388),(330,362),(295,310)]
MA=[(800,190),(850,146),(895,118),(930,143),(985,152),(1018,118),(1055,88),(1095,104),(1135,104),(1168,128),(1198,160),(1240,185),(1290,215),(1330,265),(1345,310),(1300,345),(1180,368),(1000,385),(960,300),(800,232)]
SB=[(425,290),(432,235),(455,200),(500,176),(560,170),(603,195),(628,235),(662,270),(730,290),(785,325),(817,370),(817,420),(802,477),(640,480),(540,462),(468,412),(428,350)]
MB=[(790,280),(830,255),(905,245),(930,205),(985,158),(1020,139),(1050,155),(1085,152),(1112,182),(1160,202),(1230,218),(1300,238),(1337,275),(1392,320),(1422,380),(1412,430),(1330,460),(1150,476),(810,474),(800,400),(770,320)]
class Food:
    """src: чинията в клип 8 (център x,y, полуширина, полувисочина); dst: същото в клип 9 при кадър 150; empty: празно място в двете чинии за цвета"""
    def __init__(s,A,ox,oy,saus,mash,src,dst,e8): 
        sh=A.shape[:2]; m1=poly(saus,ox,oy,sh); m2=nd.gaussian_filter(poly(mash,ox,oy,sh),.7); s.m=np.maximum(m1,m2); s.A=A; s.src,s.dst=src,dst; x0,y0,x1,y1=e8; s.c8=np.median(A[y0:y1,x0:x1].reshape(-1,3),0)
    def put(s,I,q,c9,edge=None):
        sc,cx,cy=q; x8,y8,a8,b8=s.src; x9,y9,a9,b9,rx,ry=s.dst; X=cx+(x9-rx)*sc; Y=cy+(y9-ry)*sc; kx,ky=a9*sc/a8,b9*sc/b8; g=max(.5*np.sqrt(max(1/kx**2-1,0)),.3)
        x0,x1,y0,y1=int(X-a9*sc-3),int(X+a9*sc+4),int(Y-b9*sc*2.4),int(Y+b9*sc+3); yy,xx=np.mgrid[y0:y1,x0:x1]; u=(xx-X)/kx+x8; v=(yy-Y)/ky+y8; S=lambda a:nd.map_coordinates(nd.gaussian_filter(a,g),[v,u],order=1,mode='constant')
        m=S(s.m); C=np.stack([S(s.A[...,c]*s.m) for c in range(3)],-1)/np.maximum(m,.02)[...,None]*(c9/s.c8); al=m
        if edge is not None: al=al*edge[x0:x1][None]
        al=np.clip(al,0,1)[...,None]; O=I[y0:y1,x0:x1].astype(np.float32); I[y0:y1,x0:x1]=np.clip(O*(1-al)+C*al+.5,0,255).astype(np.uint8); return I
def bar(V,n,q):
    """десният ръб на рамката на прозореца пред чинията на лисицата, взет от самия кадър"""
    y=int(round(q[2])); r=V[n,y-2:y+4].astype(np.float32).mean((0,2)); r=nd.gaussian_filter1d(r,.5); lo=np.median(r[314:322]); hi=np.median(r[342:362]); return np.clip((r-lo-6)/(hi-lo-12),0,1)*(np.arange(640)>318)
def feed(V,R):
    T=np.load('t9.npy'); A=load('clip8.mp4')[200].astype(np.float32)
    fa=Food(A,100,250,SA,MA,(168.8,274.4,62.5,10.2),(226.5,294.6,51.,8.4,226.5,294.6),(110,272,121,280)); fb=Food(A,245,255,SB,MB,(318.8,284.6,65.8,12.9),(352.,297.8,55.5,9.3,350.,297.8),(262,279,277,289))
    col=lambda n,q,dx:np.median(V[n,int(q[2]-1):int(q[2]+4),int(q[1]+dx*q[0]-6):int(q[1]+dx*q[0]+7)].reshape(-1,3),0)
    ca=nd.gaussian_filter1d(np.array([col(n,T[0,n],0) for n in range(240)]),6,axis=0); cb=nd.gaussian_filter1d(np.array([col(n,T[1,n],20) for n in range(240)]),6,axis=0); ed=nd.gaussian_filter1d(np.array([bar(V,n,T[1,n]) for n in range(240)]),1.,axis=0)
    for n in range(240): R[n]=fa.put(R[n],T[0,n],ca[n]); R[n]=fb.put(R[n],T[1,n],cb[n],ed[n])
    return R
if __name__=='__main__':
    R=feed(V,np.load('R9.npy')); np.save('R9f.npy',R)
    sheet(R,[4,60,120,150,200,239],(150,235,150,85),'f9a.jpg',k=6,cols=2,grid=0); sheet(R,[4,60,120,150,200,239],(300,235,130,95),'f9b.jpg',k=6,cols=2,grid=0); sheet(R,[60,239],(0,0,640,360),'f9c.jpg',k=2,cols=1,grid=0)
