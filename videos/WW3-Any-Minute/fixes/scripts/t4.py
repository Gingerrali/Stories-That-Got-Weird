import cv2,numpy as np
from t1 import L
E=np.load('edge.npy'); PL=np.load('plate.npz')['plate']
ys=np.arange(170,350)
kf={48:(89,278,95.5,288.5),52:(88.5,278,94.5,289),56:(87.5,279,96,292),58:(86,281.3,99,295),60:(84,286,97,299),62:(83,288,95,299),64:(85,281,98,295),66:(86.5,265.4,99,281),68:(89,255,99,273)}
def man(i):
    k=sorted(kf); return [np.interp(i,k,[kf[a][j] for a in k]) for j in range(4)]
def curve(i):
    e=E[i-48]
    if i<68:
        jx,jy,ux,uy=man(i)
        # top anchor: last clean rows above the ball
        c=jy-(22 if i<60 else 24)
        m=(ys>=c-14)&(ys<=c)&~np.isnan(e); s,b=np.polyfit(ys[m]-c,e[m],1)
        y0,x0,s0=c,b,s; sl=(ux-jx)/(uy-jy); y1,x1,s1=jy+2,jx+2*sl,sl
        h=y1-y0; t=np.clip((ys-y0)/h,0,1)
        H=(2*t**3-3*t**2+1)*x0+(t**3-2*t**2+t)*h*s0+(-2*t**3+3*t**2)*x1+(t**3-t**2)*h*s1
        cur=np.where(ys<y0,x0+s0*(ys-y0),np.where(ys>y1,x1+sl*(ys-y1),H))
        return cur,y0,y1
    lo=208 if i<74 else 228; g=~np.isnan(e)&(ys>lo)&(ys<(296 if i<74 else 312))
    w=g.astype(float)
    if i<74: w[(ys>232)&(ys<(262 if i<71 else 270 if i<73 else 276))]=0
    # deviation bump location prior: between 245 and 285
    for _ in range(12):
        p=np.polyfit((ys[g]-270)/40,e[g],3 if i<74 else 4,w=w[g]+1e-6); f=np.polyval(p,(ys-270)/40); r=e-f
        w=np.where(g&(r>-0.8)&(r<2.5),1,0.0)
    d=f-e; b=(d>0.9)&(ys>(230 if i<74 else 240))&(ys<290)
    k=np.flatnonzero(b); 
    # keep the largest run
    runs=np.split(k,np.flatnonzero(np.diff(k)>2)+1); q=max(runs,key=lambda a:np.nansum(d[a]) if len(a) else 0)
    return f,ys[q[0]]-3,ys[q[-1]]+4
if __name__=='__main__':
    l=[]
    for i in range(48,146):
        c,a,b=curve(i)
        if i in range(48,72,2) or i%8==0: print(i,round(a,1),round(b,1),round(c[int(a)-170],1),round(c[int(b)-170],1))
        im=L(i).astype(np.uint8)[232:312,56:116]; s=7; v=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_NEAREST)
        pts=np.array([[(x+.5-56)*s,(y+.5-232)*s] for y,x in zip(ys,c) if a<=y<=b],np.int32)
        cv2.polylines(v,[pts],False,(0,0,255),1,cv2.LINE_AA); cv2.putText(v,str(i),(6,30),0,1,(0,0,255),2)
        if i in (48,54,58,60,62,64,65,66,67,68,69,70,71,72,74,76,80,84,92,96,108,120,132,145): l.append(v)
    rows=[np.hstack(l[k:k+8]) for k in range(0,24,8)]; o=np.vstack(rows); cv2.imwrite('cur.png',cv2.resize(o,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
