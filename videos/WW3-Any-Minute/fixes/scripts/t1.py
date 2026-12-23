import cv2,numpy as np
def L(i,c='c12'): return cv2.imread(f'/tmp/fix/{c}/{i:03d}.png').astype(np.float32)
def edges(im,y0=170,y1=350,x0=40,x1=170,th=178):
    b=cv2.GaussianBlur(im,(0,0),.6)[:,:,0]
    out=[]
    for y in range(y0,y1):
        r=b[y,x0:x1]; w=(r>th).astype(int)
        run=np.convolve(w,np.ones(9,int),'valid')
        k=np.flatnonzero(run==9)
        if len(k)==0: out.append(np.nan); continue
        x=k[0]
        f=(th-r[x-1])/(r[x]-r[x-1]+1e-6) if x>0 else 1
        out.append(x0+x-1+f)
    return np.array(out)
if __name__=='__main__':
    for i in (48,54,60,66,72,84,96,120,145):
        e=edges(L(i)); print(i,' '.join(f'{170+k}:{e[k]:.0f}' for k in range(0,180,6)))
