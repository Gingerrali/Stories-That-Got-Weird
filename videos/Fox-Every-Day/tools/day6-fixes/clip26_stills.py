"""Клип 26: дребните поправки по двата кадъра (след clip26_calendar.py).
   python clip26_stills.py eye  <вход> <изход> x0 y0 x1 y1         лявото око: златистият отблясък става тъмен като дясното (правоъгълник в 1376x768)
   python clip26_stills.py knob <вход> <изход> <кадър от клип 17, 640x360>   дръжката с лост става кръглата топка от филма"""
import subprocess,sys,numpy as np,imageio_ffmpeg
from scipy.ndimage import gaussian_filter,binary_fill_holes,label,zoom
from clip26_calendar import rd,FF
def wr(p,P): h,w=P.shape[:2]; subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-i','-','-frames:v','1','-q:v','1','-pix_fmt','yuvj444p' if p.endswith('jpg') else 'rgb24',p],input=P.clip(0,255).astype(np.uint8).tobytes(),check=True)
op,src,out=sys.argv[1:4]; P=rd(src).copy()
if op=='eye':
    x0,y0,x1,y1=map(int,sys.argv[4:8]); sl=(slice(y0,y1),slice(x0,x1)); g=P[sl]; L=g.mean(2)
    lb,n=label(L<118); c=np.bincount(lb.ravel())[1:]; m=binary_fill_holes(lb==c.argmax()+1); y,x=np.where(m); print('око',x.min()+x0,x.max()+x0,y.min()+y0,y.max()+y0,len(x))
    t=(np.arange(g.shape[0])-y.min())/(y.max()-y.min()); tone=(38+26*np.clip(t,0,1)**1.5)[:,None,None]*np.ones(3)
    new=np.minimum(L[...,None]*.55+tone*.45,tone+14); a=gaussian_filter(m.astype(np.float32),.8)[...,None]; P[sl]=g*(1-a)+new*a
else:
    X0,X1,Y0,Y1=594,700,334,480                                   # дръжката заедно с лоста; дъските са отвесни, затова се запълва отвесно
    t=np.linspace(0,1,Y1-Y0)[:,None,None]; up=P[Y0-26:Y0-2,X0:X1]; dn=P[Y1+2:Y1+18,X0:X1]; rng=np.random.default_rng(3)
    base=up.mean(0)[None]*(1-t)+dn.mean(0)[None]*t; tex=P[Y0-90:Y0-2,X0:X1]; tex=tex-gaussian_filter(tex,(14,0,0)); k=np.concatenate([tex,tex[::-1]])[:Y1-Y0]
    a=np.zeros((Y1-Y0,X1-X0),np.float32); a[5:-5,5:-5]=1; a=gaussian_filter(a,2.5)[...,None]; P[Y0:Y1,X0:X1]=P[Y0:Y1,X0:X1]*(1-a)+(base+k)*a
    K=rd(sys.argv[4])[160:227,243:278]; K=zoom(K,(2.0,2.0,1),order=3); h,w=K.shape[:2]; cx,cy=622,407; y0,x0=cy-h//2,cx-w//2; T=P[y0:y0+h,x0:x0+w]
    edge=np.concatenate([K[:,:8].reshape(-1,3),K[:,-8:].reshape(-1,3)]).mean(0); door=np.concatenate([T[:,:8].reshape(-1,3),T[:,-8:].reshape(-1,3)]).mean(0)
    L=K.mean(2,keepdims=True); K=(L*.55+K*.45*(edge.mean()/edge)); r=K/edge.mean(); K=door*np.where(r>1,1+.42*(r-1),r)   # по-тъмна: тук е сутрин и светлината е друга
    m=np.zeros((h,w),np.float32); m[8:-8,9:-16]=1; m[8:44,-26:]=0; m=gaussian_filter(m,2.2)[...,None]; P[y0:y0+h,x0:x0+w]=T*(1-m)+K*m
wr(out,P)
