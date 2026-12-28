# чистата стена и подът зад втората вана, в координатите на кадър 60 -> B.npy; ваната без предметите отпред -> T.npy
import numpy as np, subprocess, imageio_ffmpeg
from scipy.ndimage import gaussian_filter, map_coordinates
FF=imageio_ffmpeg.get_ffmpeg_exe(); import os; S=os.environ['WORK'].rstrip('/')+'/'
v=np.load(S+'v33.npy').astype(np.float32); H,W=360,640; Y,X=np.mgrid[0:H,0:W].astype(np.float32); A=np.load(S+'align.npz')
from scipy.ndimage import gaussian_filter1d
P={k:gaussian_filter1d(A[k],1.5,axis=0,mode='nearest') for k in A.files}; CTR={'wall':(298.5,143.),'tub':(318.5,272.)}
def fwd(name,n,x,y):  # къде е точка (x,y) от кадър 60 в кадър n
    p=P[name][n]; cx,cy=CTR[name]; u,w=(x-cx)/100,(y-cy)/100; return x+p[0]+p[1]*u+p[2]*w, y+p[3]+p[4]*u+p[5]*w
def grab(im,x,y): return np.stack([map_coordinates(im[...,q],[y,x],order=1,mode='nearest') for q in range(3)],-1)
def to60(name,n): return grab(v[n],*fwd(name,n,X,Y))
# по-чист образец от много кадри (без зърното)
W60=np.median(np.stack([to60('wall',n) for n in range(44,112,4)]),0)
W10=np.median(np.stack([to60('wall',n) for n in range(14,30,2)]),0)
T60=np.median(np.stack([to60('tub',n) for n in range(44,112,4)]),0)
np.save(S+'W60.npy',W60)
L=W60.mean(2)
# плочки: редове и колони
py,px=17.13,17.9; TOP=215.7; BASE=292.6
low=lambda a,s:gaussian_filter(a,(s,s,0))
src=W60.copy()
B=W60.copy()
rows=[181.4,164.3,198.5,181.4,164.3]; X0=249.6
E_=np.array([215.7,236.,256.,274.3,292.6]); j=np.clip(np.searchsorted(E_,Y.ravel(),side='right').reshape(Y.shape)-1,0,3); f=(Y-E_[j])/(E_[j+1]-E_[j])*py; sy=np.array(rows)[j]+f
c=np.floor((X-X0)/px); fr=X-X0-c*px
pick=np.array([[3,5,1,4,0,2,5,3,1,4,2,5,0],[1,4,0,2,5,3,0,1,4,2,5,0,3],[5,0,2,4,1,3,0,5,3,2,4,1,5],[2,1,4,0,3,5,1,2,4,0,5,3,1]])
sx=X0+px*pick[j,(np.clip(c,-5,8)+5).astype(int)%13]+fr
tile=grab(W60,sx,sy)
gm=np.array([np.median(W60[166:213,252:356,q]) for q in range(3)])  # цветът на отделните плочки: само лека разлика
for a in range(4):
    for b in range(-5,9):
        z=(j==a)&(c==b)&(fr>2.5)&(fr<15.5)&(Y>E_[a]+2.5)&(Y<E_[a+1]-2.5); zz=(j==a)&(c==b)
        if z.sum()>20: mm=np.median(tile[z],0); lum=(gm.mean()/mm.mean())**.45; tile[zz]*=(gm/mm)**.8*lum/((gm/mm).mean()**.8)
# изравнявам светлината: светлината на самите плочки е по-тъмна надолу и наляво/надясно като на горните редове
rowlight=gaussian_filter1d(W60[166:214].mean(0),14,axis=0,mode='nearest')  # по x
xs=np.clip(X,246,350).astype(int); sxs=np.clip(sx,246,350).astype(int)
tile=tile*(rowlight[xs]/rowlight[sxs])
fall=np.interp(Y[:,0],[216,232,262,286,293],[.97,.92,.78,.60,.50])[:,None,None]
wall=tile*fall
# под: плочките отпред, свити нагоре към стената
fy=319+(Y-BASE)*1.10; fx=X+2.0*(319-Y)/26*(X-330)/100
fx=np.where(fx<303,fx+58,fx); fx=np.where(fx<303,fx+58,fx); fx=np.where(fx>372,fx-60,fx)
F60=np.median(np.stack([to60('tub',n) for n in range(44,112,4)]),0)
floor=grab(F60,fx,fy); fl=np.interp(Y[:,0],[BASE,297,306,320],[.40,.58,.74,.95])[:,None,None]; floor=floor*fl
for y in range(309,324): floor[y,299:311]=floor[y,319:331]*(floor[y,311:314].mean()/floor[y,331:334].mean())
np.save(S+'wall.npy',wall); np.save(S+'floor.npy',floor); np.save(S+'T60.npy',T60)
m=np.clip((Y-BASE)/1.4+.5,0,1)[...,None]; B=wall*(1-m)+floor*m
a=np.clip((Y-216.5)/1.5,0,1)*np.clip((321.5-Y)/5,0,1); a=a[...,None]
OUT=W60*(1-a)+B*a
OUT=np.where((X>380.5)[...,None],W60,OUT)
np.save(S+'P.npy',np.array([P['wall'],P['tub']]))
def show(im,x0,y0,w,h,z):
    c=(np.clip(im[y0:y0+h,x0:x0+w],0,255)/255)**(1/1.6)*255; return np.repeat(np.repeat(c,z,0),z,1).astype(np.uint8)
g=np.concatenate([show(W60,190,120,220,220,4),show(OUT,190,120,220,220,4)],1)
subprocess.run([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{g.shape[1]}x{g.shape[0]}','-i','-',S+'plate.png'],input=g.tobytes())
