from fx import *
from scipy.ndimage import map_coordinates, gaussian_filter as gf
a=np.load('a20.npy').astype(np.float32); th=np.deg2rad(np.arange(150,300,3)); c_,s_=np.cos(th),np.sin(th)     # лява и горна дъга (y надолу)
def score(M,cx,cy,r):
    f=lambda q:map_coordinates(M,[cy+q*s_,cx+q*c_],order=1); d=f(r-2.5)-f(r+2.5); return np.clip(d,-5,40).mean()
R={}; p=(459,162,76.5)
for t in range(116,241):
    I=a[t-1]; M=gf(I.mean(2)-1.2*(I.max(2)-I.min(2)),.8); M=M*(100/max(np.percentile(M[100:200,420:500],60),1))
    best=max(((score(M,x,y,r),x,y,r) for x in np.arange(p[0]-6,p[0]+6.1,1.5) for y in np.arange(p[1]-4,p[1]+4.1,1.5) for r in (75,76.5,78)))
    best=max(((score(M,x,y,r),x,y,r) for x in np.arange(best[1]-1,best[1]+1.1,.5) for y in np.arange(best[2]-1,best[2]+1.1,.5) for r in (best[3]-.7,best[3],best[3]+.7)))
    p=best[1:]; R[t]=p
T=np.array([R[t] for t in range(116,241)]); K=np.stack([gf(T[:,i],1.2) for i in range(3)],1); np.save('head.npy',K)
print({t:[round(float(v),1) for v in K[t-116]] for t in (116,125,140,155,170,180,190,200,210,215,217,225,240)})
