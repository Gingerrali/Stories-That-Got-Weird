"""Размазването и лекото приближаване на камерата в началото на втората картина (кадри 141-212)."""
from lib import *
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
from scipy.optimize import minimize
v=np.load(S+'v31.npy').astype(np.float32); P=np.load(S+'P2o.npy'); Y,X=np.mgrid[0:360,0:640].astype(np.float32)
def warp(I,s,dx,dy,sig):
    J=gf(I,(sig,sig,0)) if sig>0.05 else I; q=[(Y-180-dy)/s+180,(X-320-dx)/s+320]
    return np.stack([mc(J[...,c],q,order=1,mode='nearest') for c in range(J.shape[2])],-1)
if __name__=='__main__':
    G=v.mean(3); g=P.mean(2)[...,None]; w=np.zeros((360,640),bool); w[150:206,176:300]=True; w[206:240,215:300]=True; w[40:118,60:200]=True
    out=np.zeros((240,4),np.float32); out[:,0]=1; x0=[1,0,0,2.0]
    for n in range(141,213):
        f=lambda p:np.abs(warp(g,p[0],p[1],p[2],max(p[3],0))[...,0]-G[n])[w].mean()
        r=minimize(f,x0,method='Nelder-Mead',options=dict(initial_simplex=np.array([x0,[x0[0]+.01,*x0[1:]],[x0[0],x0[1]+1,*x0[2:]],[*x0[:2],x0[2]+1,x0[3]],[*x0[:3],x0[3]+.7]]),maxiter=90,xatol=.002,fatol=.002))
        x0=list(r.x); out[n]=r.x; out[n,3]=max(r.x[3],0)
        if n%6==3 or n>206: print(n,np.round(r.x,3),round(float(r.fun),2),'без',round(float(np.abs(g[...,0]-G[n])[w].mean()),2))
    np.save(S+'fit.npy',out)
