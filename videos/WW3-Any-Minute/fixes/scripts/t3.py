import cv2,numpy as np
from t1 import L
Z=np.load('plate.npz'); PL=Z['plate']
def alpha(im):  # soft body matte from difference to the plate (rows 170-350, cols 40-150)
    P=im[170:350,40:150]
    B,G,R=P[...,0],P[...,1],P[...,2]
    # chroma-based: body R-B about -12, sand +36, grass +22
    c=(R-B); a=np.clip((14-c)/22,0,1); a*=np.clip((22-(G-R))/8,0,1); a*=np.clip((B-95)/25,0,1)
    return a
def leftedge(im):
    a=cv2.GaussianBlur(alpha(im),(0,0),.7); e=np.full(180,np.nan)
    for r in range(180):
        w=a[r]>.5; run=np.convolve(w.astype(int),np.ones(7,int),'valid'); k=np.flatnonzero(run==7)
        if len(k): 
            x=k[0]; e[r]=40+(x-1+(0.5-a[r,x-1])/(a[r,x]-a[r,x-1]+1e-6) if x>0 else 0)
    return e
if __name__=='__main__':
    T=[]
    for i in range(48,146): T.append(leftedge(L(i)))
    T=np.array(T); np.save('edge.npy',T)
    for i in range(48,146,6): print(i,' '.join(f'{170+k}:{T[i-48,k]:.0f}' for k in range(45,160,5)))
