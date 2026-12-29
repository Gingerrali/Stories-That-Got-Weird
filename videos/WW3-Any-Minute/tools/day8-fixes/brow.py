# Clip 36: remove the thin sad brows of the anchor on the TV (frames 0-134); eyes, mouth and screen stay
from u import *
from scipy.ndimage import binary_dilation, binary_erosion, gaussian_filter1d as g1, median_filter
v=load(36); o=v.copy(); N=135
Yg,Xg=np.mgrid[0:360,0:640].astype(float)
START=[(154.5,156.),(187.,158.)]
def matte(f,cx,cy):
    img=v[f].astype(float); L=img.mean(2); box=(int(round(cy))-16,int(round(cy))+8,int(round(cx))-10,int(round(cx))+11); y0,y1,x0,x1=box
    l=L[y0:y1,x0:x1]; c=img[y0:y1,x0:x1]; skin=(l>175)&(np.abs(c[:,:,2]-c[:,:,0])<30)
    ok=skin&~binary_dilation(l<170,iterations=2); 
    yy,xx=(Yg[y0:y1,x0:x1]-cy)/10,(Xg[y0:y1,x0:x1]-cx)/10
    A=np.stack([np.ones_like(xx),xx,yy,xx*xx,xx*yy,yy*yy],2); F=np.zeros_like(c)
    for k in range(3): F[:,:,k]=A@np.linalg.lstsq(A[ok],c[ok][:,k],rcond=None)[0]
    F=np.clip(F,150,255); return box,c,F,np.clip((F.mean(2)-l)/(F.mean(2)-45),0,1),skin
M=np.zeros((N,2,4))
for e in range(2):
    cx,cy=START[e]
    for f in range(N):
        box,c,F,m,skin=matte(f,cx,cy); y0,y1,x0,x1=box; X,Y=Xg[y0:y1,x0:x1],Yg[y0:y1,x0:x1]
        mm=m*(np.abs(X-cx)<6.5)*(Y<cy+7.5); Wd=mm.sum(1); ys=np.arange(y0,y1)
        up=np.where(Wd>2)[0]; yb=up.max(); fr=yb+np.clip((Wd[yb+1]-0)/max(Wd[yb],1e-3),0,1) if yb+1<len(Wd) else yb
        bot=ys[0]+fr+.5                          # bottom edge of the eye
        th=(3.3,2.7)[e]; p=max(0,yb-7)+int(np.argmax(Wd[max(0,yb-7):yb+1])); y=p; body=0
        while y>=0 and Wd[y]>=th: body+=1; y-=1
        y=p+1
        while y<len(Wd) and Wd[y]>=th: body+=1; y+=1
        low=mm[max(0,yb-4):yb+1]; nx=(low*X[max(0,yb-4):yb+1]).sum()/low.sum()
        M[f,e]=(nx,bot,body,Wd.max()); cx=nx; cy=bot-4.6
HB=(4.45,4.1); HA=(3.35,3.1); OFF=(4.2,3.9)
for f in range(N):
    blink=M[f,0,2]<=6
    for e in range(2):
        nx,bot=M[f,e,:2]; b=HB[e]; cy=bot-OFF[e]
        if f in (23,24): b-=1.7                                # the eye is still opening, so its top is lower
        if blink: h=max(M[f,0,2],2.); b=h/2+.8; cy=bot-b+.4
        box,c,F,m,skin=matte(f,nx,bot-4.6); y0,y1,x0,x1=box; X,Y=Xg[y0:y1,x0:x1],Yg[y0:y1,x0:x1]
        r=np.sqrt(((X-nx)/HA[e])**2+((Y-cy)/b)**2); s=np.clip((1-r)*min(HA[e],b)+.85,0,1)
        s=np.where(Y>cy,1,s)                                   # below the middle nothing changes
        roi=np.clip((8.5-np.abs(X-nx))/1.5,0,1)*np.clip((Y-(cy-13))/2,0,1)
        # stay on the face: columns outside the head are not touched
        head=binary_erosion(binary_dilation(skin|(m>.25),iterations=2),iterations=2)
        a=(1-s)*roi*head*binary_dilation(m>.15,iterations=3)
        o[f][y0:y1,x0:x1]=np.clip(c*(1-a[...,None])+F*a[...,None]+.5,0,255).astype(np.uint8)
np.save(W+'o36.npy',o)
FR=(0,16,18,19,20,21,22,23,24,26,30,60,80,82,83,84,85,86,87,88,96,108,120,134)
sheet([crop(o[f],(135,172,140,198),5,1,0,False) for f in FR],8,W+'a.png')
sheet([crop(v[f],(135,172,140,198),5,1,0,False) for f in FR],8,W+'b.png')
print([int(M[f,0,2]) for f in range(N)])
