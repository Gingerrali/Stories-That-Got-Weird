"""Общото за клип 26 (телефонът в клипа от Flow): четене, напасване на картинките от Flow, маски, шнур. Работна папка: FOX_WORK."""
import os,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
from scipy.spatial import cKDTree
FF=imageio_ffmpeg.get_ffmpeg_exe(); W=os.environ['FOX_WORK']+'/'; HERE=os.path.dirname(os.path.abspath(__file__)); D=HERE+'/clip26/'
K969=1280/967                                                   # пиксел от картинката (969) -> 1280
# напасване картинка -> кадър (измерено), и разлика в цвета
FIT={'stands':(.24,-.05,.93,.11,(-3.0,.05,.96)),'chest':(.07,-.07,.73,.06,(-3.68,.35,1.7)),'sits':(.08,0,.74,.02,(-3.12,1,2))}
def rd(p,vf,w=1280,h=720): return np.frombuffer(subprocess.run([FF,'-v','error','-i',p,'-vf',vf,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(h,w,3).astype(np.float32)
def wr(p,a): h,w=a.shape[:2]; subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-i','-','-frames:v','1',p],input=a.clip(0,255).astype(np.uint8).tobytes(),check=True)
def samp(A,x,y,order=1):
    if A.ndim==2: return nd.map_coordinates(A,[y,x],order=order,mode='nearest')
    return np.stack([nd.map_coordinates(A[...,q],[y,x],order=order,mode='nearest') for q in range(3)],-1)
def new(nm):
    N=rd(D+f'new-{nm}.png','crop=967:539:1:1,scale=1280:720:flags=lanczos'); a,b,c,d,col=FIT[nm]; Y,X=np.mgrid[0:720,0:1280].astype(np.float32); x,y=X/2,Y/2
    return samp(N,2*(x+a*(x-320)/100+b),2*(y+c*(y-180)/100+d))-np.array(col,np.float32)
def up(f): return np.stack([nd.zoom(f[...,q].astype(np.float32),2,order=1,grid_mode=True,mode='nearest') for q in range(3)],-1)
def poly(pts,h=720,w=1280,k=K969):   # маска на многоъгълник, точките са в пиксели на картинката (969)
    P=np.array(pts,float)*k; Y,X=np.mgrid[0:h,0:w]; ins=np.zeros((h,w),bool)
    for (x0,y0),(x1,y1) in zip(P,np.roll(P,-1,0)):
        c=((y0>Y)!=(y1>Y)); 
        with np.errstate(divide='ignore',invalid='ignore'): ins^=c&(X<(x1-x0)*(Y-y0)/(y1-y0+1e-9)+x0)
    return ins
def white(A):    # колко е „дядо“ (бяло/сиво) спрямо топлата кафява стая
    l=A.mean(2); r=(A.max(2)-A.min(2))/np.maximum(l,1); return np.clip((.37+.15*np.clip((l-88)/18,0,1)-r)/.10,0,1)*np.clip((l-78)/22,0,1)
def mats(name,sm=1.2):   # преместване ключов кадър -> кадър n, матрица 3x3 в пиксели на 640
    z=np.load(W+f'tr_{name}.npz'); P=nd.gaussian_filter1d(z['P'],sm,axis=0,mode='nearest'); c=z['c']; out={}
    for k,p in zip(z['ks'],P):
        a,b=p[0]/100,p[1]/100; out[int(k)]=np.array([[1+a,-b,p[2]-a*c[0]+b*c[1]],[b,1+a,p[3]-b*c[0]-a*c[1]],[0,0,1]])
    return out
def app(M,x,y): return M[0,0]*x+M[0,1]*y+M[0,2],M[1,0]*x+M[1,1]*y+M[1,2]
def ss(a,b,t): t=np.clip((t-a)/(b-a),0,1); return t*t*(3-2*t)
def cord(P,r0,r1):
    """Навит шнур по крива на Безие (точки в пиксели на 640) -> (цвят, маска) в 1280x720; r0, r1: дебелина в двата края."""
    P=np.array(P,float)*2; t=np.linspace(0,1,1600)[:,None]; n=len(P)-1; from_=[1,3,3,1] if n==3 else [1,4,6,4,1]
    C=sum(from_[i]*(1-t)**(n-i)*t**i*P[i] for i in range(n+1)); L=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))]; T=np.gradient(C,axis=0); T/=np.hypot(*T.T)[:,None]+1e-9
    x0,y0=np.floor(C.min(0)-10).astype(int); x1,y1=np.ceil(C.max(0)+10).astype(int); x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,1280),min(y1,720); A=np.zeros((720,1280),np.float32); col=np.zeros((720,1280,3),np.float32)
    Y,X=np.mgrid[y0:y1,x0:x1]; q=np.stack([X.ravel(),Y.ravel()],1).astype(float); d,i=cKDTree(C).query(q,distance_upper_bound=12); ok=np.isfinite(d); i=np.where(ok,i,0); r=2*(r0+(r1-r0)*t[i,0])
    side=(q[:,0]-C[i,0])*(-T[i,1])+(q[:,1]-C[i,1])*T[i,0]; ph=2*np.pi*(L[i]+.55*side)/(2.3*np.maximum(r,1)); w=.5+.5*np.sin(ph)
    a=np.where(ok,np.clip(r*(.86+.20*w)-d+.5,0,1),0); up_=np.clip(-(q[:,1]-C[i,1])/np.maximum(r,1),-1,1); g=26+34*w*(.55+.45*up_)
    A[y0:y1,x0:x1]=a.reshape(Y.shape); col[y0:y1,x0:x1]=(g[:,None]*np.array([1.03,1,.97])).reshape(*Y.shape,3); return col,A
def down(a): return a.reshape(360,2,640,2,*a.shape[2:]).mean((1,3))
