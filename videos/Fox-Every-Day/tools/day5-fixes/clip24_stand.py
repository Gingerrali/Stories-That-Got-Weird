"""Клип 24: поставката под тенджерата се появяваше от нищото (кадри 123-125). Тук тя стои от началото на втората сцена (кадър 91).
   Взета е от кадър 126 (чист), снегът под кърпата е дорисуван, а кърпата, тенджерата и Марта остават отпред.
   python clip24_stand.py <clip24.mp4> <изход O.npy>"""
import sys,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); H,W=360,640
V=np.frombuffer(subprocess.run([FF,'-v','error','-i',sys.argv[1],'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
def poly(pts,ss=4):
    y,x=np.mgrid[0:(H+20)*ss,0:W*ss]; y=(y+.5)/ss-.5; x=(x+.5)/ss-.5; m=np.zeros(y.shape,bool); n=len(pts)
    for i in range(n):
        (x0,y0),(x1,y1)=pts[i],pts[(i+1)%n]
        if y0!=y1: m^=((y>=min(y0,y1))&(y<max(y0,y1)))&(x<x0+(y-y0)*(x1-x0)/(y1-y0))
    return m.reshape(H+20,ss,W,ss).mean((1,3))[:H].astype(np.float32)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); K=126; T=V[K].astype(np.float32)
TOP=[(39,282),(40.5,277.5),(47,271.5),(60,265.5),(74,261),(90,259),(150,258),(225,258.5),(241,262),(249,269),(252,279)]
STAND=TOP+[(263,280.5),(263.5,297),(244,323),(240,326.5),(236,327),(236,380),(70,380),(70,327),(39,326.5),(35,323),(34.5,293),(36,290.5),(39.5,289.5)]
SNOW=TOP+[(249,284),(238,289),(200,291),(150,294),(120,293),(60,290.5),(39.5,289.5)]
# снегът под кърпата и ръката: плавно попълване от видимия сняг
ed=np.array([(30,262),(74,264.5),(80,267.5),(100,273),(120,281),(136,290),(147,290),(170,279.5),(195,275.5),(223,274.5),(228,281),(240,286),(252,285),(300,285)],float)
snow=poly(SNOW)>.5; hid=snow&(YY<np.interp(XX,ed[:,0],ed[:,1])); known=snow&~hid&(nd.binary_erosion(snow,iterations=1)); fill=T.copy(); dom=hid|known
idx=nd.distance_transform_edt(~known,return_distances=False,return_indices=True); fill[hid]=T[idx[0],idx[1]][hid]
for _ in range(1500):
    num=np.zeros_like(fill); den=np.zeros((H,W),np.float32)
    for ax,s in ((0,1),(0,-1),(1,1),(1,-1)): d=np.roll(dom,s,ax); num+=np.roll(fill,s,ax)*d[...,None]; den+=d
    fill[hid]=(num/np.maximum(den,1)[...,None])[hid]
rng=np.random.default_rng(3); fill[hid]+=nd.gaussian_filter(rng.normal(0,5,(H,W)),.8)[hid][:,None]
fill[snow]*=(1-.10*np.clip((264-YY)/8,0,1))[snow][:,None]                                  # задният ръб е малко по-тъмен
TA=nd.gaussian_filter(poly(STAND),.55); TC=fill
j=nd.distance_transform_edt(poly(STAND)<.98,return_distances=False,return_indices=True); TC=np.where((poly(STAND)<.98)[...,None],fill[j[0],j[1]],fill)
g=lambda f:nd.gaussian_filter(f.astype(np.float32).mean(2),1.)
def shift(t,b=(100,195,34,60),b2=(95,150,40,175)):
    A,B=g(V[t]),g(T); best=[]
    for dy in np.arange(-3,3.01,.25):
        for dx in np.arange(-3,3.01,.25):
            e=0
            for y0,y1,x0,x1 in (b2,): yy,xx=np.mgrid[y0:y1:2,x0:x1:2].astype(float); a=nd.map_coordinates(A,[yy+dy,xx+dx],order=1); c=B[y0:y1:2,x0:x1:2]; e+=np.abs((a-a.mean())-(c-c.mean())).mean()
            best.append((e,dx,dy))
    return min(best)
sh={t:shift(t) for t in (91,97,103,109,115,121)}; print({k:tuple(np.round(v,2)) for k,v in sh.items()})
ks=np.array(sorted(sh)); cx=np.polyfit(np.r_[ks,K],[sh[k][1] for k in ks]+[0],2); cy=np.polyfit(np.r_[ks,K],[sh[k][2] for k in ks]+[0],2)
PATH={123:[(76,249),(76.5,258),(80,260.5),(95,262.5),(117,273),(137,285),(149,300.5),(152,300),(161,289),(168,284),(180,286.5),(188,285.5),(200,280),(210,275),(221,276),(228,283),(240,286.5),(255,287),(270,285)],
124:[(75,250),(76,258),(80,262.5),(95,264.5),(118,274),(135,286),(146,297.5),(149,297),(158,288),(165,283),(175,275),(187,269),(200,266),(221,265.5),(222,273),(227,280),(240,285.5),(255,285),(270,282)],
125:[(75,249),(76,256),(80,260),(97,264),(115,274),(130,285),(140,291.5),(145,291.5),(155,285),(167,275),(180,269.5),(195,266),(221,265.5),(222,273),(228,280),(240,284),(250,284.5),(265,280),(275,280)]}
O=V.copy(); CLEAN=np.median(V[91:99],0).astype(np.float32)
for t in range(91,126):
    f=V[t].astype(np.float32); dx,dy=(np.polyval(cx,t),np.polyval(cy,t)); a=nd.shift(TA,(dy,dx),order=1,mode='nearest')
    c=np.stack([nd.shift(TC[...,q],(dy,dx),order=1,mode='nearest') for q in range(3)],-1); base=f.copy()
    L=nd.gaussian_filter(f,(.5,.5,0)); lum=L.mean(2); warm=L[...,0]>L[...,2]-4
    if t in PATH:
        p=np.array(PATH[t],float); low=np.interp(XX,p[:,0],p[:,1],left=-1); fg=((YY<=low)&(XX>=p[0,0]-.5)); hard=nd.binary_closing((lum>112)&warm,iterations=3); fg=fg&(hard|(YY<256)|((XX>96)&(XX<233)&(YY<263))); l,n=nd.label(fg); fg=(l==1+int(np.argmax(nd.sum(fg,l,range(1,n+1))))).astype(np.float32)
        out=(XX<268)&(YY>243)&(fg<.5); ref=np.where(((XX<74)|(YY>300))[...,None],T,V[122].astype(np.float32)); base=np.where(out[...,None],ref,f)
    else:
        m=(lum>118)&warm&(XX>60); l,n=nd.label(m); ids=np.unique(l[150:330,300:330]); ids=ids[ids>0]; m=np.isin(l,ids); m=nd.binary_closing(m,iterations=3)|m; col=m.any(0); low=np.where(col,H-1-m[::-1].argmax(0),-1).astype(float); xs=np.where(col)[0]
        if len(xs): lo=xs[0]; low[lo:]=nd.gaussian_filter1d(nd.median_filter(np.interp(np.arange(lo,W),xs,low[xs]),5,mode='nearest'),.8,mode='nearest')
        obj=nd.binary_fill_holes(nd.binary_closing(nd.gaussian_filter(np.abs(f-CLEAN).max(2),.7)>17,iterations=4)); obj=nd.binary_opening(obj,iterations=2)
        fg=((YY<=low[None,:]+.3)&(obj|m)).astype(np.float32)
    fa=np.clip((nd.gaussian_filter(fg,1.1)-.5)*1.7+.5,0,1); k=np.clip((t-108)/16,0,1)*.17; sd=nd.gaussian_filter(np.roll(fg*(YY>225),7,0),(5,8)); c=c*(1-k*np.clip(sd,0,1)*(YY<294))[...,None]
    s=(a*(1-fa))[...,None]; r=base*(1-s)+c*s
    if t in PATH: r=r*(1-fa[...,None])+f*fa[...,None]
    O[t]=np.clip(r+.5,0,255).astype(np.uint8)
np.save(sys.argv[2],O)
