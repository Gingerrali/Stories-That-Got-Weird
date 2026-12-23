import cv2,numpy as np
from b1 import L
A=np.mean([L(i) for i in range(196,205)],0); np.save('ref200.npy',A)
x0,y0,x1,y1=375,250,600,360; s=9
v=A[y0:y1,x0:x1]; b=cv2.GaussianBlur(v,(0,0),10); v=np.clip((v-b)*2.2+b,0,255).astype(np.uint8)
v=cv2.resize(v,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
for x in range(380,600,10): cv2.line(v,(int((x+.5-x0)*s),0),(int((x+.5-x0)*s),9999),(0,0,255) if x%50==0 else (200,120,0),1); cv2.putText(v,str(x),(int((x-x0)*s),12),0,.4,(0,0,255),1)
for y in range(250,360,10): cv2.line(v,(0,int((y+.5-y0)*s)),(9999,int((y+.5-y0)*s)),(0,0,255) if y%50==0 else (200,120,0),1); cv2.putText(v,str(y),(0,int((y-y0)*s)),0,.4,(0,0,255),1)
cv2.imwrite('grid.png',v)
