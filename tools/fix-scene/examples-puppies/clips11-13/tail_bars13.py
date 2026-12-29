"""Puppies, клип 13: опашката на Butter не минава през решетката (кадри 4-95). Само оранжевото зад пречките се сменя с одеялото и пода от чист кадър. v.npy -> tail.npy"""
import sys
from load import *
from scipy.optimize import minimize
from scipy.ndimage import map_coordinates,gaussian_filter,binary_dilation
from concurrent.futures import ProcessPoolExecutor
v=np.load('v.npy'); P=np.load('P.npy'); X0,X1,Y0,Y1=535,640,225,345; yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(float)
def post(t): return 546*P[t,0]+560*(1-P[t,0])+P[t,1]
def warp(R,q):
    a,b,c,d,e,f=q; return np.stack([map_coordinates(R[...,k],[yy+d+e*(xx-590)/50+f*(yy-285)/50,xx+a+b*(xx-590)/50+c*(yy-285)/50],order=1,mode='nearest') for k in range(3)],-1)
E=lambda i:i[...,0]-i[...,2]
def fix(t):
    f=v[t,Y0:Y1,X0:X1].astype(float); px=post(t)
    if t<=60: bg=v[44,Y0:Y1,X0:X1].astype(float); err=0
    else:
        R=v[62].astype(float); s=P[t,0]; q0=np.array([-(px-post(62))-(s-1)*(590-px)/s,-50*(s-1)/s,0,0,0,-50*(s-1)/s]); lum=f.mean(2); reg=(xx>px-1)&(xx<px+75)&(E(f)<30)
        def cost(q):
            w=warp(R,q).mean(2); return np.minimum(np.abs(w-lum)[reg],35).mean()
        best=None
        for dy in (0,4,-4):
            q=q0.copy(); q[3]=dy; r=minimize(cost,q,method='Powell',options=dict(maxiter=6,xtol=.05,ftol=.002)); best=r if best is None or r.fun<best.fun else best
        bg=warp(R,best.x); err=best.fun
    bg=bg+np.median((f-bg)[(xx>px+3)&(E(f)<25)],0); k=np.clip((gaussian_filter(E(f)-E(bg),.7)-5)/9,0,1)*np.clip((xx-px+3)/2,0,1)*(yy>250)*(yy<330); k=np.clip(gaussian_filter(k,.6)*1.25,0,1)[...,None]
    o=v[t].copy(); o[Y0:Y1,X0:X1]=np.clip(np.rint(f*(1-k)+bg*k),0,255); return o,err
if __name__=='__main__':
    T=[int(a) for a in sys.argv[1:]] or list(range(4,97))
    with ProcessPoolExecutor(5) as ex: R=list(ex.map(fix,T))
    if len(sys.argv)>1: save(sheet([v[t,235:335,535:635] for t in T]+[r[0][235:335,535:635] for r in R],len(T)),'t4.png',1.75); print([round(float(r[1]),1) for r in R])
    else: o=v.copy(); o[T]=np.array([r[0] for r in R]); np.save('tail.npy',o); print('ok')
