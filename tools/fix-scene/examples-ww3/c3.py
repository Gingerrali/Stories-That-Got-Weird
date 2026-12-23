import cv2,numpy as np
from b1 import L
import c2
from c2 import tr,P,hp
# re-track 156..174 step by step, frame to next frame, then compose with frame 176's matrix
W=np.load('Wc.npy').copy()
def h(im):
    v=im.mean(-1); return np.clip(cv2.GaussianBlur(v,(0,0),.8)-cv2.GaussianBlur(v,(0,0),6),-8,8).astype(np.float32)
A3=lambda w:np.vstack([w,[0,0,1]])
s=176; w=W[s-156].copy(); poly=np.array([(396,300),(470,290),(500,278),(520,270),(545,262),(556,275),(556,358),(396,358)],np.float32)
for i in range(s-1,155,-1):
    m=np.zeros((360,640),np.uint8); cv2.fillPoly(m,[tr(w,poly).astype(np.int32)],255)
    best=None
    for ini in (np.eye(2,3,dtype=np.float32),np.float32([[1,0,1.5],[0,1,0]]),np.float32([[1,0,0],[0,1,1]])):
        try:
            cc,d=cv2.findTransformECC(h(L(i+1)),h(L(i)),ini.copy(),cv2.MOTION_AFFINE,(3,200,1e-7),m,3)
            if best is None or cc>best[0]: best=(cc,d)
        except cv2.error: pass
    cc,d=best; w=(A3(d)@A3(w))[:2].astype(np.float32); W[i-156]=w
    print(i,round(cc,3),np.round(tr(w,[(450,320)])[0]-[450,320],1),np.round(d[:,:2]-np.eye(2),3).ravel())
np.save('Wd.npy',W)
l=[]
for i in (156,159,162,165,168,172):
    a=L(i)[245:360,375:590]; b=cv2.GaussianBlur(a,(0,0),10); v=np.clip((a-b)*2+b,0,255).astype(np.uint8); v=cv2.resize(v,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC)
    for k,c in zip(P,((0,0,255),(0,160,0),(255,0,0),(200,0,200),(0,140,255),(200,160,0))): cv2.polylines(v,[((tr(W[i-156],P[k])+.5-[375,245])*5).astype(np.int32)],False,c,1,cv2.LINE_AA)
    cv2.putText(v,str(i),(5,30),0,1,(0,0,255),2); l.append(v)
cv2.imwrite('ov.png',np.vstack([np.hstack(l[k:k+2]) for k in range(0,6,2)]))
