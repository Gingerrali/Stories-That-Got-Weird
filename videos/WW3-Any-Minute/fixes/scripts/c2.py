import cv2,numpy as np,os
from b1 import L
from b2 import tr
ref=np.load('ref200.npy')
P=dict(
 dark=[(404,277),(401.2,287),(398.7,296),(396,306),(393.8,318.5)],
 top=[(388,319),(394,321.5),(400,323.4),(415,324.7),(440,325),(470,325),(485,325),(494,326.5)],
 groove=[(390,326),(396,328),(405,329.8),(420,332),(440,333.2),(460,333.3),(478,333),(484,334.5),(488,339),(489.6,346),(491,361)],
 seam=[(494,326.5),(497,331),(499.5,339),(502,348),(505,361)],
 sl=[(494,269.5),(490,277),(486,285),(482,294),(479,302),(476,311),(473,320),(471.5,325)],
 sr=[(557,262.5),(554,260.2),(551,258.5),(546,257),(541,257.5),(534,259.5),(527,262.5),(521,267),(515,273),(509,281),(504,290),(500.5,299),(498,308),(496,316),(494,326)])
def hp(im):
    v=im.mean(-1); return (v-cv2.GaussianBlur(v,(0,0),8)).astype(np.float32)
def u8(im): return np.clip(hp(im)*5+128,0,255).astype(np.uint8)
m=np.zeros((360,640),np.uint8); cv2.fillPoly(m,[np.array([(388,292),(470,288),(500,278),(545,262),(556,280),(556,359),(384,359)])],255)
if not os.path.exists('/tmp/fix/Wc.npy'):
    H=np.clip(hp(ref),-14,14); W={200:np.eye(2,3,dtype=np.float32)}
    for r in (range(201,241),range(199,155,-1)):
        w=np.eye(2,3,dtype=np.float32)
        for i in r:
            cc,w=cv2.findTransformECC(H,np.clip(hp(L(i)),-14,14),w.copy(),cv2.MOTION_AFFINE,(3,150,1e-6),m,5); W[i]=w.copy()
            if i%6==0: print(i,round(cc,3),np.round(tr(w,[(450,320)])[0]-[450,320],1),np.round(w[:,:2]-np.eye(2),3).ravel())
    W=np.stack([W[i] for i in range(156,241)]); np.save('Wc.npy',W)
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(0); dis.setPatchSize(12); dis.setPatchStride(3); dis.setVariationalRefinementIterations(8)
    R=u8(ref); wt=np.minimum(np.hypot(cv2.Sobel(R,cv2.CV_32F,1,0),cv2.Sobel(R,cv2.CV_32F,0,1)),150)+1; den=cv2.GaussianBlur(wt,(0,0),5); F=[]
    for n,i in enumerate(range(156,241)):
        A=cv2.warpAffine(L(i),W[n],(640,360),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        f=np.clip(dis.calc(R,u8(A),None),-6,6); F.append(np.dstack([cv2.GaussianBlur(f[...,k]*wt,(0,0),5)/den for k in (0,1)]))
    F=np.stack(F); k=np.array([1,2,3,2,1],float)/9; Fp=np.pad(F,((2,2),(0,0),(0,0),(0,0)),mode='edge'); F=sum(k[j]*Fp[j:j+85] for j in range(5)).astype(np.float32); np.save('Fc.npy',F)
W=np.load('Wc.npy'); F=np.load('Fc.npy')
def pts(n,p):
    p=np.array(p,np.float32); r=np.stack([cv2.remap(F[n],p[:,0:1],p[:,1:2],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[:,0,k] for k in (0,1)],-1); return tr(W[n],p+r)
if __name__=='__main__':
    l=[]
    for i in (156,162,168,174,180,190,215,240):
        a=L(i)[245:360,375:590]; b=cv2.GaussianBlur(a,(0,0),10); v=np.clip((a-b)*2+b,0,255).astype(np.uint8); v=cv2.resize(v,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC)
        for k,c in zip(P,((0,0,255),(0,160,0),(255,0,0),(200,0,200),(0,140,255),(200,160,0))): cv2.polylines(v,[((pts(i-156,P[k])+.5-[375,245])*5).astype(np.int32)],False,c,1,cv2.LINE_AA)
        cv2.putText(v,str(i),(5,30),0,1,(0,0,255),2); l.append(v)
    cv2.imwrite('ov.png',np.vstack([np.hstack(l[k:k+2]) for k in range(0,8,2)]))
