"""Puppies, клип 13: как се движи камерата спрямо чистия кадър 44 (мащаб и отместване, измерени по решетката). v.npy -> P.npy, после tail_bars13.py"""
from load import *
from scipy.optimize import minimize
from scipy.ndimage import map_coordinates
from concurrent.futures import ProcessPoolExecutor
v=np.load('v.npy'); REF=44; X0,X1,Y0,Y1=530,640,150,340; yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(float); R=v[REF].astype(float)
def warp(p):
    s,tx,ty=p; c=[(yy-240-ty)/s+240,(xx-560-tx)/s+560]; return np.stack([map_coordinates(R[...,k],c,order=1,mode='nearest') for k in range(3)],-1),c
def post(p): return (546-560)*p[0]+560+p[1]
def cost(p,f):
    w,c=warp(p); m=(xx>post(p)-2)&(c[1]<638)&(c[0]<358)&~((yy>250)&(yy<325)&(xx<post(p)+62)); d=np.abs(w-f)[m]; return np.minimum(d,40).mean() if m.sum()>800 else 99.
def solve(t,p0):
    f=v[t,Y0:Y1,X0:X1].astype(float); best=None
    for q in p0:
        r=minimize(cost,q,args=(f,),method='Nelder-Mead',options=dict(xatol=.01,fatol=.01,maxiter=220,initial_simplex=np.array(q)+np.array([[0,0,0],[.02,0,0],[0,2,0],[0,0,2]]))); best=r if best is None or r.fun<best.fun else best
    return best.x,best.fun
def chain(T):
    p=np.array([1.,0,0]); d=np.zeros(3); o={}
    for t in T: q,e=solve(t,[p,p+d]); d=q-p; p=q; o[t]=(q,e)
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex: a,b=ex.map(chain,[range(44,-1,-1),range(45,104)])
    P={**a,**b}; np.save('P.npy',np.array([[*P[t][0],P[t][1]] for t in range(104)]))
