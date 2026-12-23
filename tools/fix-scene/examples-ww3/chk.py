import cv2,numpy as np,sys
# flicker: frame-to-frame change inside retouched area, original against fixed
def run(o,c,a,b,box):
    x0,y0,x1,y1=box; r=[]
    I=[cv2.imread(f'{c}/{i:03d}.png')[y0:y1,x0:x1].astype(np.float32) for i in range(a,b+1)]; O=[cv2.imread(f'{o}/{i:03d}.png')[y0:y1,x0:x1].astype(np.float32) for i in range(a,b+1)]
    M=np.max([np.abs(p-q).max(-1) for p,q in zip(I,O)],0)>3
    dI=np.array([np.abs(I[k+1]-I[k]).mean(-1)[M].mean() for k in range(len(I)-1)]); dO=np.array([np.abs(O[k+1]-O[k]).mean(-1)[M].mean() for k in range(len(I)-1)])
    ys,xs=np.nonzero(M); print(o,a,b,'changed x',xs.min()+x0,xs.max()+x0,'y',ys.min()+y0,ys.max()+y0,'| orig',dI.mean().round(2),dI.max().round(2),'| fixed',dO.mean().round(2),dO.max().round(2),'worst at',a+int((dO-dI).argmax()),(dO-dI).max().round(2))
run('o7','c7',84,155,(0,0,640,360)); run('o7','c7',156,240,(0,0,640,360)); run('o12','c12',48,145,(0,0,640,360))
