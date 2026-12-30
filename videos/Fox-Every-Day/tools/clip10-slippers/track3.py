import os
import numpy as np
from scipy import ndimage as nd
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
S=os.environ['CLIP10_WORK'].rstrip('/')+'/'   # работна папка извън репото
V=np.load(S+'V.npy',mmap_mode='r'); H,W=360,640
def img(k): return nd.gaussian_filter(np.asarray(V[k],np.float32),(.8,.8,0))
def grid(x0,x1,y0,y1,s):
    yy,xx=np.mgrid[y0:y1:s,x0:x1:s]; return np.stack([xx.ravel(),yy.ravel()],1).astype(float)
def fit(R,ks,P,C,shear,reg,q=None):
    I=img(R); ref=np.stack([nd.map_coordinates(I[...,c],[P[:,1],P[:,0]],order=1) for c in range(3)],1)
    q=np.zeros(5) if q is None else q; out={}; prev=[q,q]
    for k in ks:
        J=img(k); g=q+(prev[1]-prev[0]); q0=g.copy()
        def cost(q,full=False):
            x=(1+q[0])*(P[:,0]-C[0])+shear*q[1]*(P[:,1]-C[1])+C[0]+q[3]*50; y=(1+q[2])*(P[:,1]-C[1])+C[1]+q[4]*50
            ok=(x>1)&(x<W-2)&(y>1)&(y<H-2)
            d=np.stack([nd.map_coordinates(J[...,c],[y,x],order=1,mode='nearest') for c in range(3)],1)-ref
            if full: return np.median(np.abs(d[ok])),ok.mean()
            return np.concatenate([(d*ok[:,None]).ravel(),(q[:3]-q0[:3])*reg])
        q=least_squares(cost,g,loss='soft_l1',f_scale=8,diff_step=1e-3,max_nfev=25).x
        prev=[prev[1],q]; out[k]=(q,)+cost(q,True)
    return out
def job(a): return a[0],fit(*a[1:])
if __name__=='__main__':
    PR=grid(436,512,294,340,2); CR=np.array([473.,315.])          # дясната пантофка с малко рогозка около нея, кадър 120
    PL=np.concatenate([grid(304,384,281,317,2),grid(306,400,317,346,2)]); CL=np.array([350.,315.]) # лявата, кадър 118
    PL2=np.concatenate([grid(272,330,313,336,2),grid(272,292,300,313,2)]); CL2=np.array([330.,306.]) # левият край на рогозката, кадър 84
    jobs=[('R',120,range(120,240),PR,CR,0,1500),('R',120,range(119,48,-1),PR,CR,0,1500),
          ('L',118,range(118,190),PL,CL,1,600),('L',118,range(117,107,-1),PL,CL,1,600),
          ('M',80,range(80,120),PL2,CL2,1,1500),('M',80,range(79,39,-1),PL2,CL2,1,1500)]
    res={}
    with ProcessPoolExecutor(6) as ex:
        for n,o in ex.map(job,jobs): res.setdefault(n,{}).update(o)
    np.save(S+'T3.npy',res,allow_pickle=True)
    for n in res:
        print(n); ks=sorted(res[n])
        for k in ks[::max(1,len(ks)//16)]: print(k,np.round(res[n][k][0]*[1,1,1,50,50],3),'ост %.1f дял %.2f'%res[n][k][1:])
