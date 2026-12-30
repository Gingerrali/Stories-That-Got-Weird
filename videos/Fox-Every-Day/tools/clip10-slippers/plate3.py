import subprocess
from common import *
K=118; f=np.asarray(V[K],np.float32); mk=samp(MRb,R[K])>.5
rd=nd.binary_dilation(red(nd.gaussian_filter(f,(.6,.6,0))),iterations=4)
ys,xs=np.nonzero(mk); X0,Y0=xs.mean(),ys.mean()
p=[5.4698e+02,9.2e-01,5e-02,3.2540e+02,-2e-02,8.8e-01]
c=np.polyfit([401.7,418,434,510,520,531.7],[301,299.5,298.4,299.3,300,301],2); rim=np.polyval(c,xx)
x,y=p[0]-p[1]*(xx-X0)+p[2]*(yy-Y0),p[3]+p[4]*(xx-X0)+p[5]*(yy-Y0)
# горният ръб: редът на плетката точно под ръба идва от реда под ръба отдясно
d=yy-rim; r2=np.polyval(c,np.clip(x,400,600))
wt=np.clip((d-2)/8,0,1); y=np.where(d<10,(1-wt)*(np.interp(np.clip(x,0,639),[531,560,600,639],[301,304.2,310.5,318])*(x>531)+r2*(x<=531)+np.maximum(d,0)+.6)+wt*y,y)
src=np.stack([nd.map_coordinates(f[...,k],[y,x],order=1,mode='nearest') for k in range(3)],-1)
def sm(D,g,s=2.5): return nd.gaussian_filter(D*g[...,None],(s,s,0))/np.maximum(nd.gaussian_filter(g.astype(np.float32),s),.05)[...,None]
low=mk&(d>=0); up=mk&(d<0)
gl=~rd&(d>1); fl=src
gu=~rd&(d<-1.5); fu=harmonic(sm(f,gu,1.2),up,gu)
e=np.clip(d/1.4+.5,0,1)[...,None]; fill=fu*(1-e)+fl*e
# плавно около ръба и в двете посоки
fu2=harmonic(sm(f,gu,1.2),nd.binary_dilation(up,iterations=2)&mk,gu); fl2=lumfit(f,src,nd.binary_dilation(low,iterations=2)&mk,gl)
rgm=nd.binary_dilation(mk,iterations=14)&~nd.binary_dilation(mk,iterations=1)&~rd&(d>4); Lf=f@LW; Ls=fl2@LW
for k in range(3):   # цветът на плетката идва от нейната яркост, както в чистата рогозка наоколо
    c1=np.polyfit(Lf[rgm],f[...,k][rgm],2); fl2[...,k]=.8*np.polyval(c1,np.clip(Ls,Lf[rgm].min(),Lf[rgm].max()))+.2*fl2[...,k]
fu2=np.where(fu2.min(-1,keepdims=True)<12,sm(f,gu,4),fu2); fill=fu2*(1-e)+fl2*e
w=np.clip(nd.gaussian_filter(mk.astype(np.float32),1.2),0,1)[...,None]
o=f*(1-w)+fill*w; np.savez(S+'plate.npz',o=o.astype(np.float32),K=K)
im=np.concatenate([f[262:360,380:640],o[262:360,380:640]],0); im=np.clip(im,0,255).astype(np.uint8)
subprocess.run([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{im.shape[1]}x{im.shape[0]}','-i','-','-vf','scale=1200:-1:flags=lanczos','-frames:v','1',S+'plate.png'],input=im.tobytes(),check=True)
