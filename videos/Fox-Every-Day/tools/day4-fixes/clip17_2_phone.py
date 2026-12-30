# Клип 17: връща телефона на празния рафт (Flow отказва сцени „дядо с телефон“).
# Телефонът и сянката му са от одобрения кадър 17A, рафтът се следи кадър по кадър.
import subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
from scipy.optimize import minimize
FF=imageio_ffmpeg.get_ffmpeg_exe(); S=__import__('os').environ['FOX_WORK']+'/c17/'
d=np.load(S+'cut.npz'); v1,v2=d['a1'],d['a2']; V=np.load(S+'V.npy'); H,W=360,640; G=V.astype(np.float32)
lum=v1.mean(2); sat=v1.max(2)-v1.min(2); box=np.zeros(lum.shape,bool); box[330:560,235:560]=1
dark=nd.binary_closing((lum<62)&(sat<34)&box,iterations=4)&box; l,n=nd.label(dark); s=nd.sum(dark,l,range(1,n+1)); sil=nd.binary_opening(nd.binary_fill_holes(l==(1+int(np.argmax(s)))),iterations=1)
r3=np.clip((nd.gaussian_filter(v1,(1,1,0))+2)/(nd.gaussian_filter(v2,(1,1,0))+2),0,1.02); reg=np.zeros(lum.shape); reg[345:556,225:560]=1; reg=nd.gaussian_filter(reg,9); ratio=1+(r3-1)*reg[...,None]
u0,u1,wb=248,545,541
def track(a,b,ref,bx):
    y0,y1,x0,x1=bx; Y,X=np.mgrid[y0:y1,x0:x1]; g=[nd.gaussian_filter(G[t].mean(2),.8) for t in range(a,b)]; T=g[ref-a]; cx,cy=(x0+x1)/2,(y0+y1)/2; To=T[y0:y1,x0:x1]
    ks=list(range(a,b-1,12))+[b-1]; P=[]; p=np.zeros(3)
    for t in sorted(ks,key=lambda t:abs(t-ref)):
        F=g[t-a]
        def cost(p): return float(np.abs(nd.map_coordinates(F,[cy+(Y-cy)*(1+p[2])+p[1],cx+(X-cx)*(1+p[2])+p[0]],order=1)-To).mean())
        near=min(P,key=lambda q:abs(q[0]-t))[1] if P else np.zeros(3)
        o=minimize(cost,near,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([near,near+np.diag([.8,.8,.006])]),maxiter=200)); P.append((t,o.x,o.fun))
    P.sort(key=lambda q:q[0]); t=np.array([q[0] for q in P]); M=np.array([q[1] for q in P]); co=[np.polyfit(t,M[:,j],3) for j in range(3)]
    print('следене',a,b,'движение в края',np.round(M[0],2),np.round(M[-1],2),'грешка',round(max(q[2] for q in P),2),'от кривата',np.round([np.abs(np.polyval(co[j],t)-M[:,j]).max() for j in range(3)],3))
    return lambda t:[float(np.polyval(c,t)) for c in co],(cx,cy)
def render(t,p,c,q):
    # q: ляв край, десен край, долен ръб, наклон, височина (в еталонния кадър)
    L,R_,B,sh,k=q; sx=(R_-L)/(u1-u0); sy=sx*k; ss=4; Y,X=np.mgrid[0:H*ss,0:W*ss].astype(np.float32); Y=(Y+.5)/ss-.5; X=(X+.5)/ss-.5
    X=c[0]+(X-c[0]-p[0])/(1+p[2]); Y=c[1]+(Y-c[1]-p[1])/(1+p[2])
    u=u0+(X-L)/sx; w=wb+(Y-B-sh*(X-L))/sy; x0,x1,y0,y1=[int(v) for v in (max(0,L-14),R_+16,B-(wb-330)*sy-10,B+12)]; sl=np.s_[y0*ss:y1*ss,x0*ss:x1*ss]; u,w=u[sl],w[sl]
    f=lambda a,cv:nd.map_coordinates(a,[w,u],order=1,mode='constant',cval=cv).reshape(y1-y0,ss,x1-x0,ss).mean((1,3))
    A=f(sil.astype(np.float32),0)[...,None]; C=np.stack([f(v1[...,j]*sil,0) for j in range(3)],-1); Q=np.stack([f(np.where(sil,1,ratio[...,j]),1) for j in range(3)],-1)
    fr=G[t].copy(); pt=fr[y0:y1,x0:x1]; g=np.random.default_rng(t).normal(0,.9,A.shape); fr[y0:y1,x0:x1]=pt*Q*(1-A)+C*GAIN+g*A; return np.clip(fr,0,255).astype(np.uint8)
GAIN=1.0
out=V.copy()
for a,b,ref,bx,q in ((0,155,76,(205,300,14,192),(41,150,234.5,-.012,.97)),(155,240,200,(168,218,56,150),(64,144,182.3,-.01,.97))):
    tr,c=track(a,b,ref,bx)
    for t in range(a,b): out[t]=render(t,tr(t),c,q)
np.save(S+'O.npy',out)
def pic(ids,crop,z,cols,name):
    x0,x1,y0,y1=crop; F=[out[i][y0:y1,x0:x1].repeat(z,0).repeat(z,1) for i in ids]; im=np.vstack([np.hstack(F[j:j+cols]) for j in range(0,len(F),cols)])
    subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{im.shape[1]}x{im.shape[0]}','-i','-','-q:v','2',S+name],input=im.tobytes())
pic([2,76,153,155,190,238],(0,640,0,360),2,2,'o.jpg'); pic([2,76,153,155,190,238],(10,230,110,300),4,3,'oz.jpg')
