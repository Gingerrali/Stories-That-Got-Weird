"""Puppies, клип 8, близкият план (кадри 111-179): коланът и панделката отпред се махат, престилката е гладка като в клип 7.
Горният ръб на колана се следи кадър по кадър; под него се продължава светлината на плата точно над колана.
Краищата при хълбоците остават, както е завързана в другите клипове. v.npy -> ob.npy"""
import sys
from load import *
from scipy.ndimage import gaussian_filter,gaussian_filter1d,map_coordinates
v=np.load('v.npy'); A,B=111,180
KX=np.array([205,220,240,260,287,307,330,347.])
K={111:[320.3,324.3,325.8,327.8,328.3,328,325.6,321.2],126:[322,329.2,334,337.5,338.7,338.7,335,329.7],132:[324.6,332.4,339,343,345.5,345.2,339.5,332],
   138:[325.2,333.6,340.4,344.5,347,346.2,340.6,331.5],150:[324,332.2,339.5,343,346,345.8,340.2,329.3],179:[327,335.3,343.1,347,349.7,349.3,343.3,333.5]}
ks=sorted(K); X=np.arange(200,352)
CV={k:np.interp(X,KX,K[k]) for k in ks}
def score(l,g):
    'колко силна е светлата линия на горния ръб по тази крива'
    x=np.r_[222:280,302:342]; y=g[x-200]; q=lambda dy:map_coordinates(l,[y+dy,x.astype(float)],order=1); return np.minimum(q(0)-q(-3.5),12).mean()
def guess(t):
    'най-добрата смес от две съседни криви и малко отместване нагоре или надолу (тя се навежда на тласъци)'
    l=gaussian_filter(v[t].astype(float).mean(2),(0,1.5)); best=(-9,)
    for a,b in zip(ks[:-1],ks[1:]):
        if not(a-8<=t<=b+8): continue
        for w in np.linspace(0,1,11):
            for dy in np.arange(-2,2.1,.5):
                g=CV[a]*(1-w)+CV[b]*w+dy; r=score(l,g)-.15*abs(dy)
                if r>best[0]: best=(r,g)
    return best[1]
C=[]; res=[]
for t in range(A,B):
    l=gaussian_filter(v[t].astype(float).mean(2),(0,1.5)); g=guess(t); px=[];py=[]
    for x in range(222,342):
        if 280<x<302: continue
        y0=g[x-200]; ys=np.arange(int(y0)-3,min(int(y0)+5,358)); r=[l[y,x]-.5*(l[y-3,x]+l[y-4,x]) for y in ys]; j=int(np.argmax(r))
        if 0<j<len(ys)-1 and r[j]>2: px.append(x); py.append(ys[j])
    px=np.array(px,float);d=np.array(py)-np.interp(px,X,g); ok=np.abs(d-np.median(d))<3
    for _ in range(3):
        p=np.polyfit((px[ok]-280)/60,d[ok],2); e=d-np.polyval(p,(px-280)/60); ok=np.abs(e)<1.5
    res.append((ok.sum(),np.abs(e[ok]).mean())); C.append(g+np.polyval(p,(np.clip(X,222,342)-280)/60))
C=gaussian_filter1d(np.array(C),1.0,axis=0,mode='nearest')
print('колони',min(r[0] for r in res),'грешка',round(max(r[1] for r in res),2))
np.save('belt.npy',C); print('среда на колана',[(t,round(float(C[t-A][87]),1)) for t in range(A,B,4)])
yy,xx=np.mgrid[290:360,200:352].astype(float)
sm=lambda e0,e1,z:(lambda q:q*q*(3-2*q))(np.clip((z-e0)/(e1-e0),0,1))
def fix(t):
    im=v[t].astype(float); c=C[t-A]; top=c-4.5                                 # чистият плат свършва тук
    pr=np.stack([np.mean([map_coordinates(im[...,k],[top-u,X.astype(float)],order=1,mode='nearest') for u in (0,1,2,3)],0) for k in range(3)],-1)
    up=np.stack([np.mean([map_coordinates(im[...,k],[top-u,X.astype(float)],order=1,mode='nearest') for u in (9,10,11,12)],0) for k in range(3)],-1)
    w=np.ones(len(X)); w[(X<L+4)|(X>R-4)]=0                                    # само платът, без ръцете и фона
    sml=lambda a,s:np.stack([gaussian_filter1d(a[:,k]*w,s,mode='constant')/np.maximum(gaussian_filter1d(w,s,mode='constant'),1e-3) for k in range(3)],-1)
    lv=[sml(pr,s) for s in (1.2,5,10)]; sl=np.clip(sml((pr-up)/9,8),-.5,.0)     # лек наклон на светлината надолу
    d=(yy-top[None])                                                           # колко под чистия плат
    a=np.clip(d/6,0,1)[...,None]; b=np.clip((d-6)/14,0,1)[...,None]
    f=(lv[0][None]*(1-a)+lv[1][None]*a)*(1-b)+lv[2][None]*b
    dd=np.clip(d,0,None)[...,None]; f=f+sl[None]*12*(1-np.exp(-dd/12))-DROP*dd
    hp=im-gaussian_filter(im,(1.3,1.3,0)); my=2*top[None]-yy-2; tx=np.stack([map_coordinates(hp[...,k],[my,xx],order=1,mode='nearest') for k in range(3)],-1); f=f+np.clip(tx,-1.2,1.2)
    m=sm(-1.5,1.0,d)*sm(L-1,L+13,xx+(yy-330)*.0)*(1-sm(R-11,R-1,xx)); m=m[...,None]
    o=im.copy(); o[290:360,200:352]=im[290:360,200:352]*(1-m)+f*m; return np.clip(np.rint(o),0,255).astype(np.uint8)
L,R,DROP=221.,345.,.12
if __name__=='__main__':
    T=[int(a) for a in sys.argv[1:]] or range(A,B); o=v.copy()
    for t in T: o[t]=fix(t)
    if len(sys.argv)>1: save(sheet([z[t,215:360,170:390] for t in T for z in (v,o)],4),'b.png',2.2)
    else: np.save('ob.npy',o)
