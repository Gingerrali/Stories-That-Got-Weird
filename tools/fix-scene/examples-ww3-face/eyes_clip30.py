"""Clip 30, wide shot: brows out, both eyes back to the plain dark ovals of frame 110. The two blinks stay."""
from track_clip30 import *
T=np.load('t30.npy'); out=v.astype(np.float32).copy()
SEG=[(124,169),(175,239)]; POS={}
for a,b in SEG:
    t=T[a-120:b+1-120]; h0=12 if a<170 else 10
    n=t[:,:2]; f=np.c_[t[:,5],t[:,6]+.3*np.clip(t[:,8]-h0,0,3)]; D=nd.gaussian_filter1d(nd.median_filter(f-n,(9,1),mode='nearest'),3,axis=0,mode='nearest')
    n=nd.gaussian_filter1d(n,.7,axis=0,mode='nearest')
    for k,i in enumerate(range(a,b+1)): POS[i]=(*n[k],*(n[k]+D[k]))
ref=v[110].astype(float); RP=[(215.3,134.6),(158.9,135.3)]; spr=[]
for (cx,cy),rx in zip(RP,(11,9)):
    s=skin(ref,el(cx,cy,rx,11.5),5); q=np.clip(ref/np.maximum(s,1),0,1.02); d=np.sqrt(((xx-cx)/rx)**2+((yy-cy)/11.5)**2); w=np.clip((1-d)*5,0,1)[...,None]; spr.append(1+(q-1)*w)
def eye(o,k,cx,cy,sc,sy):
    rx,ry=RP[k]; g=-1 if k else 1; c=[ry+(yy-cy)/(sc*sy),rx+g*(xx-cx)/sc]
    return o*np.stack([nd.map_coordinates(spr[k][...,j],c,order=1,mode='nearest') for j in range(3)],-1)
SY={124:.62,125:.92,168:.92,169:.5,175:.75}
for i,(nx,ny,fx,fy) in POS.items():
    o=v[i].astype(float); sc=np.interp(i,[110,135,156,180,239],[1,.957,.938,.911,.866]); sy=SY.get(i,1.)
    for m in (el(nx,ny,12.5,12.5)|el(nx+4,ny-8,12,8.5),el(fx,fy,10.5,12)|el(fx-4,fy-8,10,8.5)):
        s=skin(o,m,7); a=np.clip(nd.gaussian_filter(nd.binary_erosion(m,iterations=1).astype(float),.8),0,1); a[nd.binary_erosion(m,iterations=3)]=1; o=o*(1-a[...,None])+s*a[...,None]
    o=eye(o,0,nx,ny,sc,sy); o=eye(o,1,fx,fy,sc,sy); out[i]=o
o=np.clip(np.rint(out),0,255).astype(np.uint8); np.save('o30.npy',o)
save(sheet([o[i][100:150,175:275] for i in list(range(120,130))+list(range(166,182))+[190,200,210,239]],6),'y7.png',3.6)
save(sheet([o[i][50:330,60:380] for i in (118,130,150,185,239)]+[v[i][50:330,60:380] for i in (118,130,150,185,239)],5),'y8.png',1.4)
d=np.abs(o[1:].astype(int)-o[:-1])[:,100:150,175:275].mean((1,2,3)); e=np.abs(v[1:].astype(int)-v[:-1])[:,100:150,175:275].mean((1,2,3)); print(np.round(d[118:],1).tolist()); print(np.round(e[118:],1).tolist())
