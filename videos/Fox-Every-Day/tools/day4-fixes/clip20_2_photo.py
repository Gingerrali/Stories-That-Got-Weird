# Клип 20: на екрана на телефона Flow сложи чуждо човече с черни мустаци. Тук снимката става нашият дядо
# (портретът е от одобрения кадър 20A). Телефонът вибрира, затова се следи поотделно във всеки кадър (M.npy от photo.py).
import subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); S=__import__('os').environ['FOX_WORK']+'/c20/'; F=__import__('os').path.abspath(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../..')+'/'
rd=lambda a,w,h:np.frombuffer(subprocess.run([FF,'-v','error']+a+['-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w,3)
V=rd(['-i',S+'clip20.mp4'],640,360); out=V.copy(); CUT=87; M=np.load(S+'M.npy'); c0=np.array([318.,232.])
def H(p): return np.array([[1+p[0],p[1],p[2]],[p[3],1+p[4],p[5]],[p[6]*1e-3,p[7]*1e-3,1]])
TR=np.array([[1,0,c0[0]],[0,1,c0[1]],[0,0,1.]]); HT=[TR@H(M[t])@np.linalg.inv(TR) for t in range(CUT)]
QUAD=np.array([(299.6,185.0),(365.2,191.8),(353.0,226.8),(281.2,219.0)])
def homo(a,b):
    A=[]; 
    for (x,y),(u,v) in zip(a,b): A+= [[x,y,1,0,0,0,-u*x,-u*y,-u],[0,0,0,x,y,1,-v*x,-v*y,-v]]
    return np.linalg.svd(np.array(A))[2][-1].reshape(3,3)
W,Hh=720,480; Q=homo([(0,0),(W,0),(W,Hh),(0,Hh)],QUAD)
ap=lambda h,x,y:((h[0,0]*x+h[0,1]*y+h[0,2])/(h[2,0]*x+h[2,1]*y+h[2,2]),(h[1,0]*x+h[1,1]*y+h[1,2])/(h[2,0]*x+h[2,1]*y+h[2,2]))
yy,xx=np.mgrid[0:Hh,0:W]+.5
acc=np.zeros((Hh,W,3)); ids=range(4,84,8)
for t in ids:
    u,v=ap(HT[t]@Q,xx,yy); acc+=np.stack([nd.map_coordinates(V[t][...,k].astype(float),[v,u],order=1) for k in range(3)],-1)
old=acc/len(ids)
# сив фон като на старата снимка: горе стена, долу по-тъмна ивица
L=old[:, 40:90].mean(1); R=old[:, W-90:W-40].mean(1); L=nd.gaussian_filter1d(L,14,axis=0); R=nd.gaussian_filter1d(R,14,axis=0); L[:20]=L[20:30].mean(0); R[:20]=R[20:30].mean(0); L[-25:]=L[-40:-25].mean(0); R[-25:]=R[-40:-25].mean(0)
w=np.linspace(0,1,W)[None,:,None]; bg=L[:,None]*(1-w)+R[:,None]*w
# дядото от кадъра 20A: изрязан от оранжевия кръг
A=rd(['-i',F+'frames/clip20-start.jpg','-vf','scale=2560:1440:flags=lanczos'],2560,1440)[0][590:880,1080:1510].astype(np.float32)
sat=(A.max(2)-A.min(2))/(A.max(2)+1); yy2,xx2=np.mgrid[:A.shape[0],:A.shape[1]]; m=(sat<.30)|(A.max(2)<70); m&=(((xx2-214)/190)**2+((yy2-145)/129)**2<1.0)
l,n=nd.label(nd.binary_opening(m,iterations=2)); m=l==(1+int(np.argmax(nd.sum(m,l,range(1,n+1))))); m=nd.binary_fill_holes(nd.binary_closing(m,iterations=4)); ys,xs=np.where(m); print('портрет',xs.min(),xs.max(),ys.min(),ys.max())
# разгъване на портрета: в 20A екранът е сплескан; в снимката главата е кръгла в каноничните координати
bx,by=(xs.min()+xs.max())/2,ys.max()-10; sc=Hh*.90/(ys.max()-ys.min()-10); sx=sc*1.0*SX if 'SX' in globals() else sc*.92
u=(xx-W*.5)/sx+bx; v=(yy-Hh)/sc+by; a=np.clip(nd.gaussian_filter(nd.map_coordinates(nd.binary_erosion(m,iterations=1).astype(np.float32),[v,u],order=1,mode='constant'),1.5),0,1)[...,None]
fig=np.stack([nd.map_coordinates(A[...,k],[v,u],order=1,mode='nearest') for k in range(3)],-1); fig=np.clip((fig-120)*1.12+128,0,250)*np.array([.99,.985,.99]) # малко повече контраст, защото е съвсем дребно
new=bg*(1-a)+fig*a; vis=np.hstack([old,new]).clip(0,255).astype(np.uint8); subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*2}x{Hh}','-i','-','-q:v','2',S+'canon.jpg'],input=vis.tobytes())
pre=[nd.gaussian_filter(new[...,k],(4,4),mode='nearest') for k in range(3)]; ss=4
Y,X=np.mgrid[160*ss:260*ss,250*ss:400*ss]; Y=(Y+.5)/ss-.5; X=(X+.5)/ss-.5
for t in range(CUT):
    h=np.linalg.inv(HT[t]@Q); u,v=ap(h,X,Y); ins=((u>=0)&(u<=W)&(v>=0)&(v<=Hh)).astype(np.float32); f=lambda q:q.reshape(100,ss,150,ss).mean((1,3))
    al=f(ins); C=np.stack([f(nd.map_coordinates(p,[v,u],order=1,mode='nearest')*ins) for p in pre],-1); al=al[...,None]
    fr=V[t][160:260,250:400].astype(np.float32); n=np.random.default_rng(t).normal(0,.8,al.shape); out[t,160:260,250:400]=np.clip(fr*(1-al)+C+n*al,0,255)
np.save(S+'O.npy',out)
im=[out[t][165:260,250:385].repeat(6,0).repeat(6,1) for t in (0,14,24,30,46,86)]; im=np.vstack([np.hstack(im[:3]),np.hstack(im[3:])]); subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{im.shape[1]}x{im.shape[0]}','-i','-','-q:v','2',S+'new.jpg'],input=im.tobytes())
