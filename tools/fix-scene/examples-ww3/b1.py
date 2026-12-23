import cv2,numpy as np
def L(i,c='c7'): return cv2.imread(f'/tmp/fix/{c}/{i:03d}.png').astype(np.float32)
def g(im): 
    v=im.mean(-1); return (v-cv2.GaussianBlur(v,(0,0),12))
ref=120; R=g(L(ref))
def ecc(im,box,ref=R,mode=cv2.MOTION_AFFINE,init=None):
    x0,y0,x1,y1=box; m=np.zeros((360,640),np.uint8); m[y0:y1,x0:x1]=255
    W=np.eye(2,3,dtype=np.float32) if init is None else init.copy()
    cc,W=cv2.findTransformECC(ref.astype(np.float32),g(im).astype(np.float32),W,mode,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,80,1e-5),m,5)
    return cc,W
if __name__=='__main__':
    for n,box in dict(torso=(472,235,538,350),arm=(530,250,600,355),head=(440,60,620,215)).items():
        print(n)
        for i in range(84,156,8):
            try:
                cc,W=ecc(L(i),box); cx,cy=(box[0]+box[2])/2,(box[1]+box[3])/2; d=W@np.array([cx,cy,1])-np.array([cx,cy])
                print(i,round(cc,3),np.round(d,2),np.round(W[:,:2]-np.eye(2),3).ravel())
            except Exception as e: print(i,'fail')
    im=L(120)[190:360,450:640].astype(np.uint8); s=9; v=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    for x in range(450,640,10): cv2.line(v,((x-450)*s,0),((x-450)*s,9999),(0,0,255) if x%50==0 else (200,120,0),1)
    for y in range(190,360,10): cv2.line(v,(0,(y-190)*s),(9999,(y-190)*s),(0,0,255) if y%50==0 else (200,120,0),1)
    for x in range(450,640,20): cv2.putText(v,str(x),((x-450)*s+2,14),0,.5,(0,0,255),1)
    for y in range(190,360,10): cv2.putText(v,str(y),(2,(y-190)*s-2),0,.45,(0,0,255),1)
    cv2.imwrite('grid.png',v)
