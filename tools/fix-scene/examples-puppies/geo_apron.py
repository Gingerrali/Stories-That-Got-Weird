from load import *
from scipy.ndimage import gaussian_filter1d, median_filter, distance_transform_edt, gaussian_filter
V=np.load('v2.npy')[71:167].astype(np.float32); N=len(V); Y=V.mean(3)
T=np.load('trk.npy',allow_pickle=True).item(); K=['line','strap','strapTop','curve','junc','bump']
P=np.stack([gaussian_filter1d(T[k][:,:2],1.2,axis=0) for k in K],1)      # N,6,2
R=P[0].copy(); R[:]=[[397,246],[465,247],[476,232],[479,292],[492,317],[369,313]]
def warp(i,q):
    'точки от първия кадър на ъгъла -> кадър i (афинно + остатък)'
    q=np.asarray(q,float); A=np.c_[R,np.ones(6)]; w=1e-3
    M=np.linalg.solve(A.T@A+w*np.diag([1,1,0]),A.T@(P[i]-R)); res=P[i]-R-A@M
    d=((q[:,None]-R[None])**2).sum(2); W=np.exp(-d/(2*14**2)); 
    return q+np.c_[q,np.ones(len(q))]@M+(W@res)/(W.sum(1,keepdims=True)+.35)
yy,xx=np.mgrid[0:360,0:640].astype(np.float32)
def poly(pts):
    'маска на многоъгълник'
    m=np.zeros((360,640),bool); n=len(pts); j=n-1
    for a in range(n):
        (x1,y1),(x2,y2)=pts[a],pts[j]
        c=((y1>yy)!=(y2>yy))&(xx<(x2-x1)*(yy-y1)/((y2-y1) or 1e-6)+x1); m^=c; j=a
    return m
def seg(pts):
    'разстояние до начупена линия'
    o=np.full((360,640),1e9)
    for (x1,y1),(x2,y2) in zip(pts[:-1],pts[1:]):
        L=(x2-x1)**2+(y2-y1)**2+1e-9; t=np.clip(((xx-x1)*(x2-x1)+(yy-y1)*(y2-y1))/L,0,1)
        o=np.minimum(o,np.hypot(xx-x1-t*(x2-x1),yy-y1-t*(y2-y1)))
    return o
def dense(p,n=8): p=np.asarray(p,float); return np.concatenate([p[a]+(p[a+1]-p[a])*np.linspace(0,1,n,endpoint=False)[:,None] for a in range(len(p)-1)]+[p[-1:]])
LINE=dense([(398.5,219),(397,246)]); STR=dense([(484,220),(465,247)]); STL=dense([(472,220),(454,249)])
HEM=dense([(397,246),(425,248),(458,249)]); CUR=dense([(465,247),(467,262),(473,283),(480,297),(488,307),(492,313)])
STRING=dense([(490,311.5),(506,311.5),(506,321.5),(490,321.5),(490,311.5)]); SIDE=dense([(492,321),(493,345),(493,366)])
def chin(i):
    'долният ръб на брадичката: y(x)'
    xs=np.arange(392,480); g=np.zeros(len(xs)); s=gaussian_filter(Y[i],.7)
    y0=int(round(warp(i,[(430,221)])[0,1]))
    for a,x in enumerate(xs):
        c=s[y0-9:y0+9,x]; k=c.argmin(); d=np.diff(c[k:k+6]); g[a]=y0-9+k+d.argmax()+.5
    w=np.ones(len(xs)); 
    for _ in range(4): f=np.polyfit(xs-435,g,2,w=w); r=g-np.polyval(f,xs-435); w=1/(1+(r/1.)**2)
    return f
CH=np.array([chin(i) for i in range(N)]); CHs=np.stack([gaussian_filter1d(median_filter(CH[:,k],5),1.) for k in range(3)],1)
def crease(i):
    'тъмната гънка между тялото и дясната ръка: x(y) за y=250..359'
    s=gaussian_filter(Y[i],(1.0,.5)); ys=np.arange(250,360); q=warp(i,np.c_[np.interp(ys,[243,265,305,316,340,360],[487,495,503,504,505,505]),ys]); o=[]
    for y,(cx,_) in zip(ys,q):
        a=int(round(cx))-7; c=s[y,a:a+15]; d=np.diff(c); o.append(a+c.argmin())
    return ys,np.array(o,float)
CR=np.array([crease(i)[1] for i in range(N)])
if __name__=='__main__':
    print('chin',np.round(CH[::12],4).tolist()); 
    for i in (0,24,60,95): print(i,CR[i][::6].tolist())
    o=[]
    for i in (0,24,60,79,87,95):
        im=V[i].copy(); im=np.clip((im-140)*2.2,0,255)
        for L,c in ((LINE,(255,0,0)),(STR,(255,0,0)),(STL,(255,120,0)),(HEM,(255,0,255)),(CUR,(255,0,0)),(STRING,(0,0,255)),(SIDE,(0,0,255))): im[seg(warp(i,L))<.5]=c
        xs=np.arange(392,480); im[np.round(np.polyval(CHs[i],xs-435)).astype(int),xs]=(0,255,0)
        im[np.arange(250,360),CR[i].astype(int)]=(0,255,255)
        o.append(im[205:360,345:535])
    save(sheet(o,3),'geo.png',3)
