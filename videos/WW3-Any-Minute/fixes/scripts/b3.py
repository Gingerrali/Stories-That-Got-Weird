import cv2,numpy as np
from b1 import L
from b2 import P,tr,ref
W=np.load('W.npy')
import os
if not os.path.exists('/tmp/fix/F.npy'):
    def u8(im): 
        v=im.mean(-1); v=(v-cv2.GaussianBlur(v,(0,0),14))*3+128; return np.clip(v,0,255).astype(np.uint8)
    R=u8(ref); gx=cv2.Sobel(R,cv2.CV_32F,1,0); gy=cv2.Sobel(R,cv2.CV_32F,0,1); wt=np.minimum(np.hypot(gx,gy),120)**1.0+1.0
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(0); dis.setPatchSize(12); dis.setPatchStride(3); dis.setVariationalRefinementIterations(8)
    xx,yy=np.meshgrid(np.arange(640,dtype=np.float32),np.arange(360,dtype=np.float32))
    F=[]
    for n,i in enumerate(range(84,156)):
        w=W[n]; A=cv2.warpAffine(L(i),w,(640,360),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        f=dis.calc(R,u8(A),None); f=np.clip(f,-6,6)
        s=6; den=cv2.GaussianBlur(wt,(0,0),s); f=np.dstack([cv2.GaussianBlur(f[...,k]*wt,(0,0),s)/den for k in (0,1)])
        F.append(f)
    F=np.stack(F)
    k=np.array([1,2,3,2,1],float); k/=k.sum()
    Fp=np.pad(F,((2,2),(0,0),(0,0),(0,0)),mode='edge'); F=sum(k[j]*Fp[j:j+72] for j in range(5)).astype(np.float32)
    np.save('F.npy',F)
F=np.load('/tmp/fix/F.npy')
def pts(n,p):
    p=np.array(p,np.float32); r=np.stack([cv2.remap(F[n],p[:,0:1],p[:,1:2],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[:,0,k] for k in (0,1)],-1)
    return tr(W[n],p+r)
if __name__=='__main__':
    l=[]
    for i in (84,90,95,145,150,155):
        v=cv2.resize(L(i)[200:360,460:610].astype(np.uint8),None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC)
        for k,c in zip(P,((0,0,255),(0,0,255),(255,0,0),(255,0,0),(0,160,0),(0,160,0),(200,0,200))):
            q=((pts(i-84,P[k])+.5-[460,200])*6); cv2.polylines(v,[q.astype(np.int32)],False,c,1,cv2.LINE_AA)
        cv2.putText(v,str(i),(5,30),0,1,(0,0,255),2); l.append(v)
    cv2.imwrite('ov.png',np.vstack([np.hstack(l[:3]),np.hstack(l[3:])]))
