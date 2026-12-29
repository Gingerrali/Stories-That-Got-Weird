from load import *
from scipy.ndimage import gaussian_filter,gaussian_filter1d
v=np.load('v.npy')
# груби точки на ъгъла на ръкава (кадър: x,y) по листа
K={99:(406,227),100:(406,224),101:(406,221),102:(406,218),103:(407,216),104:(407,213),106:(409,210),108:(411,209),112:(412,208),120:(412,208),130:(411,209),150:(407,212),173:(407,212),174:(420,213),180:(421,213),200:(421,213),206:(421,214),212:(421,217),220:(421,219),228:(420,221),238:(420,222),239:(420,222)}
kt=sorted(K)
def guess(t): return [np.interp(t,kt,[K[k][j] for k in kt]) for j in (0,1)]
def seam(t):
    l=v[t].astype(float).mean(2); h=gaussian_filter(l,.6)-gaussian_filter1d(gaussian_filter1d(l,1.0,axis=0),4,axis=1)
    gx,gy=guess(t); ys=np.arange(int(gy)+2,int(gy)+30); W=10
    prof=lambda q: 13*np.sin(np.clip(q/30,0,1)*np.pi/2)              # дъгата върви надясно надолу
    C=np.full((len(ys),2*W+1),0.); X=np.zeros_like(C)
    for i,y in enumerate(ys):
        xs=int(round(gx+prof(y-gy)))+np.arange(-W,W+1); X[i]=xs; C[i]=h[min(y,359),np.clip(xs,0,639)]+.06*np.abs(np.arange(-W,W+1))
    D=C.copy(); B=np.zeros(C.shape,int)
    for i in range(1,len(ys)):
        for j in range(2*W+1):
            sh=int(X[i,j]-X[i-1,0]); c=[(D[i-1,k]+.5*abs(sh-k),k) for k in range(max(0,sh-2),min(2*W+1,sh+3))]
            if c: m=min(c); D[i,j]+=m[0]; B[i,j]=m[1]
            else: D[i,j]+=99
    j=int(D[-1].argmin()); P=[]
    for i in range(len(ys)-1,-1,-1): P.append((X[i,j],ys[i],C[i,j])); j=B[i,j]
    return np.array(P[::-1])
if __name__=='__main__':
    ims=[]
    for t in (100,102,103,104,106,110,120,135,150,165,173,174,180,190,200,210,220,239):
        p=seam(t); im=v[t].copy(); gx,gy=guess(t)
        for x,y,c in p[::2]: im[int(y),int(x)]=(255,0,0)
        im[int(gy),int(gx)]=(0,255,0); ims.append(im[195:255,385:455]); print(t,p[::7,0].astype(int),np.round(p[::7,2],1))
    save(sheet(ims,6),'t.png',4)
