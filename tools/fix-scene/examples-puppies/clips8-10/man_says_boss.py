"""Puppies, клип 9: клипът е от Flow, само в последните 2 секунди мъжът си мърда устата, докато казва „He looks like my boss.“ 0 кредита.
Нужни са v9.npy и v10.npy. python man_says_boss.py -> o9b.npy; после encode.py 9 <оригинала> o9b.npy <изход> (звукът се копира от оригинала). Устите са негови, от клип 10."""
from skin import *
v=np.load('v9.npy'); w=np.load('v10.npy',mmap_mode='r'); out=v.copy(); F=range(200,240)
def dark(im,box,thr):
    x0,y0,x1,y1=box; l=im[y0:y1,x0:x1].astype(float).mean(2); lb,c=label(l<thr); best=max(range(1,c+1),key=lambda q:(lb==q).sum()); ys,xs=np.where(lb==best); ys=ys+y0; xs=xs+x0
    e,V=np.linalg.eigh(np.cov(np.stack([xs,ys]))); d=V[:,1]*np.sign(V[0,1]); return (xs.min()+xs.max())/2,(ys.min()+ys.max())/2,xs.max()-xs.min()+1,ys.max()-ys.min()+1,np.arctan2(d[1],d[0])
SP=[]
for f,box in ((188,(394,152,430,168)),(194,(396,146,434,168)),(200,(394,144,434,168)),(202,(394,144,434,170)),(184,(392,156,432,184))):
    im=np.asarray(w[f]).astype(float); cx,cy,W,H,_=dark(im,box,100); SP.append((sprite(im,cx,cy,W/2,H/2),cx,cy,W,H))
KEY=[(8.545,0,1),(8.60,6,1),(8.66,8.5,1.08),(8.71,6,.95),(8.77,9.5,.76),(8.82,6,.85),(8.88,4.5,1.05),(8.93,5,1),(8.975,14,1),(9.01,10,1.04),(9.05,6,1),(9.085,4,1),(9.095,0,1),(9.13,0,1),   # He looks like
     (9.16,13,1),(9.21,8,1.04),(9.245,4,1),(9.25,0,1),(9.295,0,1),(9.34,15,.88),(9.43,17,.86),(9.50,10,.9),(9.57,5,1),(9.70,4.5,1.05),(9.76,3.6,1),(9.78,0,1)]                              # my boss
T,Hh,Ww=map(np.array,zip(*KEY)); P=[]
for j in F: x,y,W,H,an=dark(v[j].astype(float),(412,146,456,172),120); P.append((x,y,an,W))
P=np.array(P); print('устата в Flow',P[0].round(2),P[-1].round(2)); P=gaussian_filter1d(P,1.,axis=0,mode='nearest'); L=[]
for j in F:
    t=(j+.5)/24; h=float(np.interp(t,T,Hh,0,0)); ws=float(np.interp(t,T,Ww,1,1)); L.append((j,round(h,1)))
    if h<3.5: continue
    x,y,an,_=P[j-F[0]]; im=v[j].astype(float); c,sn=np.cos(an),np.sin(an); X=(xx-x)*c+(yy-y)*sn; Y=-(xx-x)*sn+(yy-y)*c
    im=clean(im,(X/16)**2+(Y/6)**2<=1); S,sx,sy,W,H=min(SP,key=lambda q:abs(q[4]-h)); q=[sy+(Y-.32*(h-3))*H/h,sx+X/(ws*1.02)]
    out[j]=np.clip(np.rint(im*np.stack([map_coordinates(S[...,b],q,order=1,mode='constant',cval=1.) for b in range(3)],-1)),0,255).astype(np.uint8)
print(L); np.save('o9b.npy',out); save(sheet([out[j,85:205,365:525] for j in range(203,239)],6),'boss9.png',1.5)
