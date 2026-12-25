from fx import *
from scipy.ndimage import gaussian_filter as gf, binary_closing, binary_opening, binary_fill_holes, label, map_coordinates, binary_erosion
a=np.load('a20.npy').astype(np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def poly(p,s=4):                                   # мек многоъгълник, смята се само около него
    p=np.asarray(p,float); m0=np.zeros((H,W),np.float32); x0,y0=np.clip(np.floor(p.min(0))-1,0,[W,H]).astype(int); x1,y1=np.clip(np.ceil(p.max(0))+2,0,[W,H]).astype(int)
    if x1<=x0 or y1<=y0: return m0
    Y,X=np.mgrid[y0*s:y1*s,x0*s:x1*s]; X=(X+.5)/s-.5; Y=(Y+.5)/s-.5; m=np.zeros(X.shape,bool); j=len(p)-1
    for i in range(len(p)):
        (ax,ay),(bx,by)=p[i],p[j]; j=i
        if ay!=by: m^=((ay>Y)!=(by>Y))&(X<(bx-ax)*(Y-ay)/(by-ay)+ax)
    m0[y0:y1,x0:x1]=m.reshape(y1-y0,s,x1-x0,s).mean((1,3)); return m0
# 1) неподвижният фон с ваната, без ръката
B=np.median(a[116:168],0); B2=np.median(a[188:200],0); s=np.s_[241:275,362:406]; B[s]=B2[s]
# 2) плочки вместо ваната
RM=poly([(225.5,208),(434,208),(434,265),(286.5,265),(288.5,260.5),(288.5,255),(225.5,254.6)])
px,py=16.65,15.6; Y0=194.6; X=np.where(xx>384,xx-3*px,xx); X=np.where(X>384,X-px,X); Y=Y0+np.mod(yy-Y0,py)
T=np.stack([map_coordinates(B[...,k],[Y,X],order=1) for k in range(3)],-1)
base=np.stack([np.tile(gf(B[Y0.__int__()+1:211,:,k].mean(0),14)[None],(H,1)) for k in range(3)],-1)
srcb=np.take_along_axis(base,np.clip(X.round().astype(int),0,W-1)[...,None].repeat(3,-1),1)
fall=1-.10*np.clip((yy-212)/45,0,1)-.30*np.clip((yy-255)/10,0,1)**1.5; fall*=1-.18*np.exp(-np.clip(xx-226,0,99)/7)*(xx>=225)*np.clip((yy-216)/8,0,1)
N=T*(base/srcb*0+1)*fall[...,None]
wtop=np.clip((yy-208)/3,0,1)*RM                     # плавен преход към истинските плочки горе
clean=B*(1-wtop[...,None])+N*wtop[...,None]
np.save('B.npy',B); np.save('N.npy',N); np.save('RM.npy',wtop)
# 3) кое е отпред: ръката, тялото, капакът
def front(f):
    I=a[f-1]; ok=RM>.5
    r=np.median((I[...,:]/np.maximum(B,8))[190:212,230:300].reshape(-1,3),0) if f<186 or f>206 else np.median((I/np.maximum(B,8))[215:243,232:300].reshape(-1,3),0)
    d=np.abs(I-B*np.clip(r,.8,1.1)).max(2); d=gf(d,.6); m=d>15
    m[:, :215]=False; m[:185]=False; m[285:]=False; m[272:,:290]=False
    m=binary_closing(m,np.ones((9,3)),iterations=1)|m; m=binary_fill_holes(m); m=binary_opening(m,np.ones((3,3)))
    L,n=label(m); sz=np.bincount(L.ravel()); keep=np.isin(L,[i for i in range(1,n+1) if sz[i]>60]); return keep
if __name__=='__main__':
    save(clean[165:285,195:445],'v/clean.png',5)
    ims=[]
    for f in (140,170,174,178,182,190,200,204,206,208,209,210,211,212,213,214,215,216):
        m=front(f); I=a[f-1].copy(); I[...,0]=np.where(m,I[...,0]*.5+127,I[...,0]); ims.append(I[165:285,195:445])
    save(grid(ims,3),'v/mask.png',1.7)
