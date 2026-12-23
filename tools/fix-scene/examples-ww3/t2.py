import cv2,numpy as np,warnings
warnings.simplefilter('ignore')
from t1 import L
A=np.stack([L(i) for i in range(48,146)])
P=A[:,170:350,40:150]; Bf=P-0
B,G,Rr=P[...,0],P[...,1],P[...,2]
M=((B>100)&(Rr-B<6)&(G-Rr<14)).astype(np.uint8)
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))
D=np.stack([cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),k) for m in M])
rows=np.arange(170,350)[None,:,None]
D=((D>0)|((rows>257)&(Rr-B<22))).astype(np.uint8)
X=np.where(D[...,None]>0,np.nan,P)
plate=np.nanmedian(X,0); hole=np.isnan(plate[...,0])
pl=np.nan_to_num(plate).astype(np.uint8)
cv2.imwrite('plate_h.png',cv2.resize(np.where(hole[...,None],(0,0,255),pl).astype(np.uint8)[50:150,10:80],None,fx=9,fy=9,interpolation=cv2.INTER_NEAREST))
fill=cv2.inpaint(pl,hole.astype(np.uint8),4,cv2.INPAINT_TELEA)
np.savez('plate.npz',plate=fill.astype(np.float32),hole=hole)
np.save('Mbody.npy',M)
