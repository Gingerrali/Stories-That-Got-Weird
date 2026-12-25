from fx import *
from scipy.ndimage import map_coordinates, gaussian_filter
a=load(19).astype(np.float64); g=a.mean(3); out=a.copy()
yy,xx=np.mgrid[0:H,0:W].astype(float)
def track(ref,frames,box):
    """афинно движение от кадър ref към всеки кадър (Lucas-Kanade)"""
    x0,x1,y0,y1=box; Y,X=np.mgrid[y0:y1,x0:x1].astype(float); cx,cy=(x0+x1)/2,(y0+y1)/2; T=gaussian_filter(g[ref-1],.7)
    t=T[y0:y1,x0:x1]; P=np.array([0,0,0,0,0,0.]); R={}
    for f in frames:
        I=gaussian_filter(g[f-1],.7); gy,gx=np.gradient(I)
        for _ in range(60):
            u=X+P[0]+P[1]*(X-cx)+P[2]*(Y-cy); v=Y+P[3]+P[4]*(X-cx)+P[5]*(Y-cy)
            w=map_coordinates(I,[v,u],order=1,mode='nearest'); ix=map_coordinates(gx,[v,u],order=1); iy=map_coordinates(gy,[v,u],order=1)
            J=np.stack([ix,ix*(X-cx),ix*(Y-cy),iy,iy*(X-cx),iy*(Y-cy)],-1).reshape(-1,6); e=(t-w).ravel(); q=1/(1+(e/25)**2)
            dp=np.linalg.lstsq(J.T@(J*q[:,None])+1e-3*np.eye(6),J.T@(e*q),rcond=None)[0]; P=P+dp
            if np.abs(dp).max()<1e-3: break
        R[f]=(P.copy(),np.abs(e).mean())
    return R,(cx,cy)
def cover(f,quad,P,c):
    pts=[]
    for x,y in quad: pts.append((x+P[0]+P[1]*(x-c[0])+P[2]*(y-c[1]), y+P[3]+P[4]*(x-c[0])+P[5]*(y-c[1])))
    d=np.full((H,W),1e9)                       # разстояние навътре в четириъгълника
    for i in range(4):
        (ax,ay),(bx,by)=pts[i],pts[(i+1)%4]; L=np.hypot(bx-ax,by-ay); d=np.minimum(d,((bx-ax)*(yy-ay)-(by-ay)*(xx-ax))/L)
    m=np.clip(d+.5,0,1); im=a[f-1]
    near=np.clip((d+7)/3,0,1)*(im.min(2)>238)        # чистото бяло около буквите
    wsum=gaussian_filter(near,4)+1e-6; white=np.stack([gaussian_filter(im[...,k]*near,4)/wsum for k in range(3)],-1)
    out[f-1]=im*(1-m[...,None])+np.maximum(im,white)*m[...,None]; return pts
if __name__=='__main__':
    R,c=track(1,range(1,120),(147,232,100,150)); Q=[(165.5,109.0),(213.5,109.7),(213.5,117.2),(165.5,116.6)]
    for f in range(1,120): p=cover(f,Q,R[f][0],c)
    print({f:([round(float(v),3) for v in R[f][0]],round(float(R[f][1]),1)) for f in (1,30,60,90,119)})
    R3,c3=track(222,range(203,241),(66,200,2,50)); print({f:([round(float(v),3) for v in R3[f][0]],round(float(R3[f][1]),1)) for f in (203,212,222,240)})
    Q3=[(91.5,16.8),(165,5.2),(165.8,14.4),(92.6,27.7)]
    for f in range(203,241): cover(f,Q3,R3[f][0],c3)
    np.save('o19.npy',np.clip(out+.5,0,255).astype(np.uint8))
    sh=lambda f,b: np.concatenate([a[f-1][b],out[f-1][b]],1)
    save(grid([sh(f,np.s_[y:y+34,x:x+110]) for f,x,y in ((1,145,100),(30,140,95),(60,132,88),(90,122,80),(110,115,75),(119,112,72))],1),'v/q1.png',5)
    save(grid([sh(f,np.s_[0:40,64:200]) for f in (203,212,222,240)],1),'v/q3.png',4)
