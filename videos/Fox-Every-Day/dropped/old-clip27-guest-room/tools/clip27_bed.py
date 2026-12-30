"""Клип 27, леглото: 3,5 сек без Flow видео. Дядо поглежда леглото, мига и потупва завивката два пъти; огън, прах. Пуска се от папката на проекта: clip27_bed.py <папка за изход>"""
import sys,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
from multiprocessing import Pool
FF=imageio_ffmpeg.get_ffmpeg_exe(); D='dropped/old-clip27-guest-room/tools/clip27/'; O=sys.argv[1].rstrip('/')+'/'; N=84; W,H=1280,720
def rd(p): return np.frombuffer(subprocess.run([FF,'-v','error','-i',p,'-vf','crop=967:539:27:257,scale=1280:720:flags=lanczos','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(H,W,3).astype(np.float32)
I=rd(D+'bed-man.jpg'); B=rd(D+'bed-empty.jpg'); Y,X=np.mgrid[0:H,0:W].astype(np.float32)
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
B=B+(I-B)[~((X>520)&(X<860)&(Y>120)&(Y<660))].mean(0)
# --- контурът на дядо, очертан на ръка по кадъра (1280x720); под y=485 нищо не се движи и остава самият кадър
PT=[(645,161),(650,158.5),(660,158),(666,162),(680,163),(700,166),(720,171),(740,180),(753,189),(760,197),(764,208),(766,220),(766,229),(772,237),(778,250),(782,266),(783,280),(782,295),(780,310),(776,328),(768,344),(757,360),(744,375),(728,389),(740,401),(752,413),(762,426),(769,440),(771,452),(769,466),(765,478),(772,486),(783,500),
(648,500),(638,488),(633,478),(631,468),(633,450),(615,458.5),(600,465.5),(585,472),(551,472),(551,468),(553,463),(560,456),(572,449),(590,438),(605,427),(615,418),(625,408),(633,400),(625,397),(610,390),(595,380),(580,366),(570,352),(563,338),(559,322),(557,305),(557,285),(558,268),(561,255),(565,246),(561,241),(562,236),(559,230),(558,220),(562,212),(575,203),(590,189),(605,178),(622,169),(640,165)]
def poly(P,k=3):
    P=np.array(P,float)*k; yy,xx=np.mgrid[130*k:510*k,530*k:800*k]+.5; ins=np.zeros(yy.shape,bool)
    for (x0,y0),(x1,y1) in zip(P,np.roll(P,-1,0)):
        if y0==y1: continue
        ins^=((y0>yy)!=(y1>yy))&(xx<(x1-x0)*(yy-y0)/(y1-y0)+x0)
    a=nd.gaussian_filter(ins.astype(np.float32),2.4); a=a.reshape(380,k,270,k).mean((1,3)); o=np.zeros((H,W),np.float32); o[130:510,530:800]=a; return o
A0=poly(PT); A=np.clip((A0-.22)*1.45,0,1)
near=nd.gaussian_filter((nd.maximum_filter(A0,19)>.3).astype(np.float32),2.5)*(1-ss(466,484,Y)); near*=1-((X<636)&(Y>477))
base=I*(1-near[...,None])+B*near[...,None]
F=nd.gaussian_filter(I*A[...,None],(1.2,1.2,0))/(nd.gaussian_filter(A,1.2)[...,None]+1e-3); C=np.where(A[...,None]>.97,I,F)   # чист цвят по ръба
# --- очите: кожа под тях за мигането
EY=[(577,302,11,14),(670,301,15,15)]
def skin(cx,cy,rx,ry):
    e=((X-cx)/(rx+5))**2+((Y-cy)/(ry+5))**2<1; w=(~e).astype(np.float32)*(((X-cx)/(rx+15))**2+((Y-cy)/(ry+15))**2<1); z=nd.gaussian_filter(C*w[...,None],(7,7,0))/(nd.gaussian_filter(w,7)[...,None]+1e-4); return e,z
SK=[skin(*e) for e in EY]
def lids(C,k):
    if k<=0: return C
    C=C.copy()
    for (cx,cy,rx,ry),(e,z) in zip(EY,SK):
        yl=cy-ry-3+k*(1.45*ry+3)+2.5*(1-((X-cx)/rx)**2); a=(e*np.clip(yl-Y+.5,0,1)); a=nd.gaussian_filter(a,.8)*nd.gaussian_filter(e.astype(np.float32),1)
        C=C*(1-a[...,None])+z*a[...,None]; ln=np.exp(-((Y-yl)/1.5)**2)*(np.abs(X-cx)<rx+1)*.85*max(0,k*4-3); ln=nd.gaussian_filter(ln,.6); C=C*(1-ln[...,None])+np.array([40,38,36],np.float32)*ln[...,None]
        if k>.9: b=e*np.clip(Y-yl-1.5,0,1); b=nd.gaussian_filter(b,.7); C=C*(1-b[...,None])+z*b[...,None]
    return C
rng=np.random.default_rng(27); P=rng.uniform(size=(60,6)); fl=nd.gaussian_filter1d(rng.normal(size=(N+20)),1.6)[10:N+10]; fl/=np.abs(fl).max()
def tm(t,k): # ъгъл на главата, ръка, мигане, дишане
    h=-2.2+4.6*ss(.25,1.0,t)-.8*ss(2.4,3.1,t); pat=lambda a:np.sin(np.pi*np.clip((t-a)/.46,0,1))**1.3
    ar=11*pat(1.05)+8*pat(1.58); h+=.7*(pat(1.18)+.7*pat(1.7)); bl=max(float(9<=k<=11)+.45*(k in(8,12)),float(59<=k<=62)+.45*(k in(58,63))); return h,ar,bl,.5-.5*np.cos(2*np.pi*t/2.6)
def frame(k):
    t=k/24; h,ar,bl,br=tm(t,k); x,y=X.copy(),Y.copy()
    wh=1-ss(388,410,Y); wa=(1-ss(628,662,X))*ss(384,396,Y)*(1-ss(488,500,Y)); wh=wh*(1-wa); wb=ss(395,425,Y)*(1-ss(430,474,Y))*(1-wa)
    def rot(cx,cy,deg,w):
        a=np.deg2rad(deg)*w; ux,uy=X-cx,Y-cy; return cx+np.cos(a)*ux-np.sin(a)*uy-X,cy+np.sin(a)*ux+np.cos(a)*uy-Y
    dx,dy=rot(692,402,h,wh); ex,ey=rot(655,424,-ar,wa); sw=np.sin(2*np.pi*t/2.3-.7); rise=1.6*br
    x+=dx+ex+wb*((X-692)*-.006*br); y+=dy+ey+rise*(wh+wa*(1-min(ar/4,1))*ss(570,655,X)+wb)
    Cf=lids(C,bl); q=[nd.map_coordinates(Cf[...,i],[y,x],order=1,mode='nearest') for i in range(3)]; a=nd.map_coordinates(A,[y,x],order=1); f=np.stack(q,-1)
    # огън
    b=base.copy(); st=(X>925)&(X<1008)&(Y>445)&(Y<515); warm=np.clip((I[...,0]-I[...,2]-50)/60,0,1)*st; b*=1+warm[...,None]*(.20*fl[k]+.05*np.sin(k*1.7+Y/7)[...,None] if False else .20*fl[k])
    gl=np.exp(-(((X-965)/95)**2+((Y-590)/45)**2)); b+=gl[...,None]*np.array([9,5,1.5],np.float32)*fl[k]
    sh=nd.gaussian_filter(a,6); out=b*(1-a[...,None])+f*a[...,None]
    cs=np.exp(-(((X-572)/30)**2+((Y-478)/5)**2))*(.22*max(0,1-ar/5)); out*=1-cs[...,None]*(1-a[...,None])
    # прахът в светлината
    for p in P:
        px=230+p[0]*430+(14*p[2]-3)*t+4*np.sin(t*1.3+9*p[3]); py=150+p[1]*300+(3+9*p[4])*t+3*np.sin(t*1.1+7*p[5]); i=.5+.5*np.sin(t*(1+p[2])+20*p[3]); r=.8+1.0*p[5]; x0,y0=int(px),int(py)
        if 4<x0<W-5 and 4<y0<H-5: sl=np.s_[y0-4:y0+5,x0-4:x0+5]; out[sl]+=(np.exp(-((X[sl]-px)**2+(Y[sl]-py)**2)/(2*r*r))*(12+42*i*p[4])*(1-a[sl]))[...,None]*np.array([.97,1,1.02],np.float32)
    return out.clip(0,255).reshape(360,2,640,2,3).mean((1,3)).round().astype(np.uint8)
if __name__=='__main__':
    with Pool(6) as p: V=p.map(frame,range(N))
    subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','24','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-preset','slow',O+'bed.mp4'],input=np.stack(V).tobytes(),check=True)
    subprocess.run([FF,'-v','error','-y','-i',O+'bed.mp4','-vf',"select='not(mod(n,6))',crop=380:300:150:40,tile=5x3",'-frames:v','1',O+'bed-sheet.png'],check=True)
    subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-i','-','-frames:v','1',O+'mask.png'],input=(C*A[...,None]+(1-A[...,None])*np.array([0,120,0])).clip(0,255).astype(np.uint8).tobytes(),check=True)
