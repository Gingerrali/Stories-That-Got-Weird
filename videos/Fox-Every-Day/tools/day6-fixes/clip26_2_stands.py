"""Клип 26, първата сцена (кадри 0-162): ръката със слушалката до ухото, телефонът на рафта и шнурът. Лицето и устата остават от Flow.
   FOX_WORK=<папка> python clip26_2_stands.py [кадри за проба]  -> O1.npy"""
import sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
from clip26_common import *
V=np.load(W+'V.npy'); N=new('stands'); O=up(V[121]); K=121
Mh,Mb,Mr=mats('head'),mats('body'),mats('room')
Yk,Xk=np.mgrid[0:720,0:1280].astype(np.float32); x6,y6=Xk/2,Yk/2
hull=poly([(180,183),(225,172),(264,180),(270,238),(250,268),(302,300),(345,312),(396,340),(396,390),(345,412),(270,378),(205,300)])
dark=np.clip((96-N.mean(2))/26,0,1)*np.clip((34-(N.max(2)-N.min(2)))/10,0,1); dark=np.where(nd.gaussian_filter(hull.astype(np.float32),2)>.4,dark,0)
fig=np.maximum(white(N),dark); inside=poly([(330,440),(480,400),(500,541),(304,541),(308,470)])|poly([(215,330),(255,330),(262,430),(320,415),(300,452),(262,468),(228,450),(213,400)])|poly([(296,452),(318,424),(350,424),(350,484),(306,484)])|poly([(258,258),(350,296),(402,316),(330,350),(280,334)]); fig=np.where(nd.binary_erosion(inside&(nd.gaussian_filter(fig,3)>.8),iterations=2),1,fig)
lb,n=nd.label(fig>.5); fig=np.where(nd.binary_dilation(lb==lb[2*300,2*230],iterations=3),fig,0); fig=nd.gaussian_filter(fig,.7)
d=nd.gaussian_filter(abs(N-O).mean(2),1.5); keep=nd.gaussian_filter(poly([(150,150),(395,300),(405,345),(440,372),(472,420),(486,470),(496,541),(170,541)]).astype(np.float32),5); area=(x6>118)&(y6>112)&(keep>.5)
R=nd.binary_dilation((d>7)&area,iterations=9)|nd.binary_dilation(hull,iterations=6)|poly([(296,420),(400,392),(470,430),(490,541),(290,541)])
R=nd.gaussian_filter(R.astype(np.float32),4)*np.maximum(keep,nd.gaussian_filter(hull.astype(np.float32),2)); FIG=fig*R; LOW=1-ss(346,358,y6)
of=nd.gaussian_filter(white(O),.7); rm=nd.binary_dilation((of>.35)&(R>.5)&(x6<205)&(y6>235),iterations=11)&(fig<.98); RM=nd.gaussian_filter(rm.astype(np.float32),4)
hole=nd.binary_dilation(fig>.04,iterations=5); w=(~hole).astype(np.float32); num=den=0      # стаята без него: за местата, които старата ръка открива
for sg,k in ((5,1),(16,.02),(50,.0004)): num=num+k*np.stack([nd.gaussian_filter(N[...,q]*w,(sg*1.6,sg)) for q in range(3)],-1); den=den+k*nd.gaussian_filter(w,(sg*1.6,sg))[...,None]
BG=np.where(hole[...,None],num/den,N)
PH=nd.gaussian_filter(poly([(4,196),(144,196),(144,326),(4,326)]).astype(np.float32),5)
ARM=np.maximum(nd.gaussian_filter(poly([(180,170),(275,170),(312,290),(302,345),(322,392),(322,436),(305,458),(275,486),(195,485),(180,300)]).astype(np.float32),1.5),nd.gaussian_filter(nd.binary_closing((dark>.4),iterations=4).astype(np.float32),1))*FIG
# под ръката на стария кадър остава ръб: ивицата от корема (ред 344-378 в ключовия кадър) се прави от торса над нея и корема под нея
XI=(x6[0]>=0); BAND=ss(206,218,x6)*(1-ss(316,328,x6))
def belly(n):
    m=min(n,96); x=np.arange(1280)/2; r=[]
    for yy in (374,377,380): u,v=app(Mb[m],x,np.full_like(x,yy)); r.append(samp(V[m].astype(np.float32),u,v))
    return nd.gaussian_filter1d(np.mean(r,0),5,axis=0)
def frame(n):
    ih,ib,ir=(np.linalg.inv(M[n]) for M in (Mh,Mb,Mr)); hx,hy=app(ih,x6,y6); bx,by=app(ib,x6,y6); t=ss(200,262,hy); kx,ky=2*(hx+(bx-hx)*t),2*(hy+(by-hy)*t); rx,ry=app(ir,x6,y6); rx,ry=2*rx,2*ry
    out=up(V[n]); a=samp(PH,rx,ry)[...,None]; out=out*(1-a)+samp(N,rx,ry)*a
    a=(samp(RM,2*bx,2*by)*(1-ss(352,357,by)))[...,None]; out=out*(1-a)+samp(BG,rx,ry)*a
    low=1-ss(346,358,ky/2) if n<112 else 1.; f=(samp(FIG,kx,ky)*low)[...,None]; c=samp(N,kx,ky);
    t=ss(338,374,by); b=(samp(BAND,2*bx,np.zeros_like(bx)+100)*ss(334,344,by)*(1-ss(373,378,by)))[...,None] if n<112 else 0
    if n<112:
        i=np.clip(2*bx,0,1279); E=belly(n); top=samp(N,2*bx,np.full_like(bx,2*338.)); bot=np.stack([np.interp(i,np.arange(1280),E[:,q]) for q in range(3)],-1); fill=top*(1-t[...,None])+bot*t[...,None]
    arm=np.minimum(samp(ARM,kx,ky)[...,None],f); out=out*(1-f)+c*f; out=out*(1-b)+(fill if n<112 else 0)*b; tot=1-(1-samp(PH,rx,ry))*(1-a[...,0])*(1-f[...,0])*(1-(b[...,0] if n<112 else 0))
    s=Mh[n][0,0]; q=lambda M,x,y:np.array(app(M,x*640/967,y*640/967)); p0=q(Mh[n],340,392)*.5+q(Mb[n],340,392)*.5; p3=q(Mr[n],118,256); sw=np.array([1.2*np.sin(n/24*2.1),0])
    cc,ca=cord([p0,p0+np.array([6,62])*s+sw,p3+np.array([74,205])*(.35+.65*s)+sw,p3+np.array([18,26])*s,p3],1.75*s,1.25*Mr[n][0,0]); ca=ca*(1-arm[...,0]); out=out*(1-ca[...,None])+cc*ca[...,None]; tot=1-(1-tot)*(1-ca)
    m=down((tot>.002).astype(np.float32))[...,None]; return np.where(m>0,down(out).round().clip(0,255),V[n]).astype(np.uint8)
if __name__=='__main__':
    L=eval(sys.argv[1]) if len(sys.argv)>1 else range(163)
    with ProcessPoolExecutor(4) as ex: R_=np.stack(list(ex.map(frame,L)))
    if len(sys.argv)>1: wr(W+'p1.png',np.concatenate([np.concatenate(list(R_[i:i+2]),1) for i in range(0,len(R_),2)],0))
    else: np.save(W+'O1.npy',R_)
