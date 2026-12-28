# следене на тортата (място и размер) спрямо кадър 200
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
import os; S=os.environ['WORK'].rstrip('/')+'/'; v=np.load(S+'v33.npy',mmap_mode='r'); R=200
G=lambda n:gaussian_filter(np.asarray(v[n]).astype(float).mean(2),.8); A=G(R); y,x=np.mgrid[202:244,331:372].astype(float); C=(351.,230.); t=A[202:244,331:372].ravel(); u,w=(x-C[0]).ravel(),(y-C[1]).ravel()
out={R:(0.,0.,0.)}
for rng in (range(R+1,240),range(R-1,99,-1)):
    p=np.zeros(3)
    for n in rng:
        B=G(n); gy,gx=np.gradient(B)
        for k in range(30):
            px,py=C[0]+p[0]+u*(1+p[2]),C[1]+p[1]+w*(1+p[2]); f=lambda M:map_coordinates(M,[py,px],order=1,mode='nearest'); r=t-f(B); r-=np.median(r); s=1.48*np.median(abs(r))+1; q=1/(1+(r/(2*s))**2)**2; a,b=f(gx),f(gy); J=np.stack([a,b,a*u+b*w],1); d=np.linalg.solve((J*q[:,None]).T@J+np.diag([.1,.1,10]),(J*q[:,None]).T@r); p=p+d
            if abs(d[:2]).max()<.005: break
        out[n]=(*p,float(np.sqrt((q*r*r).sum()/q.sum())))[:4]
T=np.array([out[n][:3] for n in range(100,240)]); np.save(S+'cake.npy',T)
for n in (100,106,112,118,124,130,140,150,170,220,239): print(n,np.round(out[n],3))
