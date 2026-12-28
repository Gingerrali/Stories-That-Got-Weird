# афинно следене на две равнини спрямо кадър 60: стената (прозорец+плочки) и втората вана с крачето
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from concurrent.futures import ThreadPoolExecutor
import os; S=os.environ['WORK'].rstrip('/')+'/'
v=np.load(S+'v33.npy').astype(np.float32); G=np.log(v.mean(3)+6); N=len(G); H,W=360,640; REF=60
Gs=np.stack([gaussian_filter(g,1.0) for g in G]); Gb=np.stack([gaussian_filter(g,2.5) for g in G])
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def fit(I0,I1,box,p0,it=25,model=6):
    """I1(A x) ~ I0(x) в кутията; връща p (2x3 спрямо центъра)"""
    y0,y1,x0,x1=box; ys,xs=Y[y0:y1,x0:x1].ravel(),X[y0:y1,x0:x1].ravel(); cx,cy=(x0+x1)/2,(y0+y1)/2; u,w=(xs-cx)/100,(ys-cy)/100; t=I0[y0:y1,x0:x1].ravel()
    gy,gx=np.gradient(I1); p=p0.copy()
    for k in range(it):
        px=xs+p[0]+p[1]*u+p[2]*w; py=ys+p[3]+p[4]*u+p[5]*w
        i=map_coordinates(I1,[py,px],order=1,mode='nearest'); a=map_coordinates(gx,[py,px],order=1,mode='nearest'); b=map_coordinates(gy,[py,px],order=1,mode='nearest')
        r=t-i; r=r-np.median(r); s=1.48*np.median(np.abs(r))+.004; wt=1/(1+(r/(2*s))**2)**2
        J=np.stack([a,a*u,a*w,b,b*u,b*w],1); A=(J*wt[:,None]).T@J+np.diag([1e-3,.05,.05,1e-3,.05,.05]); dp=np.linalg.solve(A,(J*wt[:,None]).T@r); p=p+dp
        if np.abs(dp).max()<.004: break
    return p,float(np.sqrt((wt*r*r).sum()/wt.sum()))
BOX={'wall':(70,216,225,372),'tub':(222,322,262,375)}
def run(name):
    box=BOX[name]; P=np.zeros((N,6)); E=np.zeros(N)
    for rng in (range(REF+1,N),range(REF-1,-1,-1)):
        p=np.zeros(6)
        for n in rng:
            p,_=fit(Gb[REF],Gb[n],box,p,12); p,E[n]=fit(Gs[REF],Gs[n],box,p,15); P[n]=p
    return P,E
with ThreadPoolExecutor(2) as ex: R=dict(zip(BOX,ex.map(run,BOX)))
np.savez(S+'align.npz',**{k:R[k][0] for k in R})
for k in R:
    print(k); 
    for n in (0,20,40,90,120,130,140,150,170,200,239): print(n,np.round(R[k][0][n],2),round(R[k][1][n],3))
