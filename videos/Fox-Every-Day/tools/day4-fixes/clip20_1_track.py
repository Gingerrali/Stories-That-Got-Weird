# Клип 20: на екрана на телефона Flow сложи чуждо човече с черни мустаци. Тук снимката става нашият дядо (портретът е от одобрения кадър 20A).
import subprocess,sys,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); S=__import__('os').environ['FOX_WORK']+'/c20/'; F=__import__('os').path.abspath(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../..')+'/'
rd=lambda a,w,h:np.frombuffer(subprocess.run([FF,'-v','error']+a+['-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w,3)
V=rd(['-i',S+'clip20.mp4'],640,360); CUT=87; REF=40
G=[nd.gaussian_filter(V[t].astype(np.float32).mean(2),.7) for t in range(CUT)]
def H(p): return np.array([[1+p[0],p[1],p[2]],[p[3],1+p[4],p[5]],[p[6]*1e-3,p[7]*1e-3,1]])
c0=np.array([318.,232.]); y,x=np.mgrid[165:292:1.,236:392:1.]; X,Y=(x-c0[0]).ravel(),(y-c0[1]).ravel()
def wp(p): h=H(p); d=h[2,0]*X+h[2,1]*Y+1; return (h[0,0]*X+h[0,1]*Y+h[0,2])/d+c0[0],(h[1,0]*X+h[1,1]*Y+h[1,2])/d+c0[1]
T=G[REF][165:292,236:392].ravel()
# една гладка траектория за всички кадри наведнъж (камерата само бавно приближава)
ts=[t for t in range(0,CUT,4)]; K=3; B=lambda t:np.array([((t-REF)/46)**k for k in range(1,K+1)]); a=np.zeros((K,8)); a[0,0]=a[0,4]=.1; a[0,5]=5
def step(a,tau):
    N=np.zeros((8*K,8*K)); R=np.zeros(8*K); e=[]
    for t in ts:
        g=G[t]; gy,gx=GR[t]; p=B(t)@a; u,w=wp(p); s=lambda q:nd.map_coordinates(q,[w,u],order=1,mode='nearest'); I=s(g); k=np.polyfit(I,T,1); r=T-np.polyval(k,I); wt=1/(1+(r/tau)**2); e.append(abs(r).mean())
        Gx,Gy=s(gx)*k[0],s(gy)*k[0]; J=np.empty((8,X.size))
        for i,d in enumerate((1e-4,1e-4,1e-2,1e-4,1e-4,1e-2,1e-3,1e-3)):
            q=p.copy(); q[i]+=d; A_,B_=wp(q); J[i]=Gx*(A_-u)/d+Gy*(B_-w)/d
        JJ=(J*wt)@J.T; Jr=(J*wt)@r; b=B(t); N+=np.kron(np.outer(b,b),JJ); R+=np.kron(b,Jr)
    return a+np.linalg.lstsq(N,R,rcond=None)[0].reshape(K,8),np.array(e)
GR={t:np.gradient(G[t]) for t in ts}
for it in range(30):
    a2,e=step(a,8); d=abs(a2-a)[:,[2,5]].max(); a=a2
    if d<3e-3: break
print('стъпки',it,'грешка по кадри',e.round(2)); C=np.array([B(t)@a for t in range(CUT)]); np.save(S+'track.npy',C); print(np.round(C[::12],2).tolist())
def pts(p,Q): h=H(p); q=np.c_[np.array(Q,float)-c0,np.ones(len(Q))]@h.T; return q[:,:2]/q[:,2:]+c0
QUAD=[(300.1,185.4),(365.1,191.9),(353.1,226.5),(281.9,219.0)]
for t in (0,20,40,60,86): print(t,pts(C[t],QUAD).round(1).tolist())
im=[]
for t in (0,20,60,86):
    m=pts(C[t],QUAD).mean(0).round().astype(int); f=V[t][m[1]-30:m[1]+30,m[0]-50:m[0]+50].repeat(8,0).repeat(8,1).copy()
    for q in pts(C[t],QUAD): z=((q-(m-[50,30])+.5)*8).astype(int); f[z[1]-2:z[1]+3,z[0]-2:z[0]+3]=(255,0,255)
    im.append(f)
im=np.vstack([np.hstack(im[:2]),np.hstack(im[2:])]); subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{im.shape[1]}x{im.shape[0]}','-i','-','-q:v','2',S+'quad.jpg'],input=im.tobytes())
