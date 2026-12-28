from load import *
from scipy.ndimage import gaussian_filter1d
v=np.load('v2.npy'); L=v[71:167].astype(np.float32).mean(3); N=len(L)
# (x,y) в кадър 71 на клипа; прозорец +-r
P={'line':(397,246,9,9),'strap':(465,247,9,9),'curve':(479,292,8,10),'junc':(492,317,8,7),'strapTop':(476,232,8,7),'bump':(369,313,6,9)}
def ncc(T,A):
    t=T-T.mean(); h,w=T.shape; H,W=A.shape; o=np.full((H-h+1,W-w+1),-1.)
    for y in range(o.shape[0]):
        for x in range(o.shape[1]):
            a=A[y:y+h,x:x+w]; a=a-a.mean(); o[y,x]=(a*t).sum()/np.sqrt((a*a).sum()*(t*t).sum()+1e-6)
    return o
def sub(o):
    y,x=np.unravel_index(o.argmax(),o.shape); m=o[y,x]; dy=dx=0
    if 0<y<o.shape[0]-1: a,b=o[y-1,x],o[y+1,x]; dy=.5*(a-b)/(a-2*m+b)
    if 0<x<o.shape[1]-1: a,b=o[y,x-1],o[y,x+1]; dx=.5*(a-b)/(a-2*m+b)
    return x+dx,y+dy,m
out={}
for k,(x,y,rx,ry) in P.items():
    pos=[(x,y,1)]; T=L[0,y-ry:y+ry+1,x-rx:x+rx+1]; cx,cy=x,y
    for i in range(1,N):
        X,Y=int(round(cx)),int(round(cy)); R=5
        y0,x0=Y-ry-R,X-rx-R; A=L[i,y0:min(360,Y+ry+R+1),x0:X+rx+R+1]
        # образец: смес от първия и предишния кадър
        dx,dy,m=sub(ncc(T,A)); cx,cy=x0+dx+rx,y0+dy+ry; pos.append((cx,cy,m))
    out[k]=np.array(pos); p=out[k]; print(k,'min ncc %.2f'%p[:,2].min(),[(round(a,1),round(b,1)) for a,b,_ in p[::12]])
np.save('trk.npy',out,allow_pickle=True)
