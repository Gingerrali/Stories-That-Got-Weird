"""Клип 23, сцената с дядо (кадри 79-174): лампата и масичката ги няма в нашата къща. Стената е дорисувана, отдясно има дървена греда,
   а на перваза лежи слушалката от clip23-b-receiver.jpg (дядо е на телефона, Flow не приема телефон в тази сцена).
   python clip23_room.py <clip23.mp4> <изход O.npy>"""
import sys,os,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); H,W=360,640; A,B=79,175; FR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../frames/')
def rd(a,h,w): return np.frombuffer(subprocess.run([FF,'-v','error']+a+['-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w,3)
V=rd(['-i',sys.argv[1]],H,W); im=lambda f:rd(['-i',FR+f,'-vf','scale=1280:720:flags=lanczos','-frames:v','1'],720,1280)[0].astype(np.float32)
def poly(p,h,w,ss=4):
    y,x=np.mgrid[0:h*ss,0:w*ss]; y=(y+.5)/ss-.5; x=(x+.5)/ss-.5; m=np.zeros(y.shape,bool)
    for i in range(len(p)):
        (a,b),(c,d)=p[i],p[(i+1)%len(p)]
        if b!=d: m^=((y>=min(b,d))&(y<max(b,d)))&(x<a+(y-b)*(c-a)/(d-b))
    return m.reshape(h,ss,w,ss).mean((1,3)).astype(np.float32)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); T=np.median(V[A+4:B],0).astype(np.float32)
# стената: гладък цвят по видимата стена, после лека мазилка
ok=(XX>=545)&(XX<590)&(YY<285)|((XX>=528)&(XX<542)&(YY>262)); u=(XX-560)/60; v=(YY-180)/180
Q=np.stack([np.ones_like(u),u,v,u*v,v*v,v**3],-1); wall=np.stack([Q@np.linalg.lstsq(Q[ok],T[...,c][ok],rcond=None)[0] for c in range(3)],-1)
rw=im("clip23-b-receiver.jpg"); rng=np.random.default_rng(5)
tex=nd.gaussian_filter(rng.normal(0,1,(H,W)),5); tex=tex/tex.std()*1.3+nd.gaussian_filter(rng.normal(0,1.6,(H,W)),.7)
wall=wall+tex[...,None]
# гредата: от одобрената картинка, малко извън фокус
post=np.stack([nd.zoom(rw[0:440,665:701,c],(360/440,56/36),order=1) for c in range(3)],-1)[:H]; post=np.stack([nd.gaussian_filter(post[...,c],(1.6,1.0)) for c in range(3)],-1)
g=post.mean(2); post=np.array([92.,66.,47.])*(g/g.mean())[...,None]**.8; x0=584
sh=1-.30*np.clip(1-(x0-XX)/16,0,1)**2*(XX<x0); plate=wall*sh[...,None]; plate[:,x0:]=post[:,:W-x0]
pe=nd.gaussian_filter((XX>=x0).astype(np.float32),(0,.9))[...,None]; plate=(wall*sh[...,None])*(1-pe)+np.where((XX>=x0)[...,None],plate,post[:,:1])*pe
am=np.clip((XX-541)/7,0,1)*(YY<=360); lowm=np.clip((YY-285)/14,0,1); am=np.maximum(am,lowm*np.clip((XX-539)/5,0,1))[...,None]
# слушалката
r=im('clip23-b-receiver.jpg'); h,w=720,1280
rec=[(341,548),(343,535),(352,520),(366,508),(380,505),(395,507),(408,519),(416,534),(455,529),(484,527),(494,518),(503,505),(516,495),(532,493),(547,498),(557,510),(561,526),(560,541),(552,553),(540,560),(520,559),(500,557),(460,563),(418,568),(412,573),(402,581),(385,587),(366,584),(352,573),(344,561)]
crd=[(100,640),(116,616),(150,600),(182,590),(230,577),(275,573),(300,563),(318,556),(342,553),(343,562),(328,575),(312,586),(285,596),(230,603),(190,611),(150,622),(120,640),(110,660)]
mr=poly(rec,h,w,2); mc=poly(crd,h,w,2)*np.clip((44-nd.gaussian_filter(r.mean(2),.6))/16,0,1)
k=.455; ox,oy=75,333.5; f=1/k
def warp(a): a=nd.gaussian_filter(a,.42*f); return nd.map_coordinates(a,[587+(YY-oy)*f,380+(XX-ox)*f],order=1,mode='constant')
mr,mc=warp(mr),warp(mc); col=np.stack([warp(r[...,c]) for c in range(3)],-1); al=np.clip(np.maximum(mr,mc),0,1)
col=np.clip(col*np.array([1.22,1.27,1.36])+np.array([6,7,9]),0,255); al=nd.gaussian_filter(al,.45)
sd=np.clip(nd.gaussian_filter(np.roll(al,(3,2),(0,1)),(2.0,3.5))*1.1,0,1)*(YY>300)*.55
top=(YY<348-.2*np.clip(XX-70,0,200)); sd*=nd.gaussian_filter(top.astype(np.float32),1)
O=V.copy(); ref=T[20:120,548:580].mean((0,1))
for t in range(A,B):
    x=V[t].astype(np.float32); gn=x[20:120,548:580].mean((0,1))/ref; n=nd.gaussian_filter(rng.normal(0,1.1,(H,W)),.6)[...,None]
    y=x*(1-am)+(plate*gn+n)*am; y=y*(1-sd[...,None]); y=y*(1-al[...,None])+(col*gn+n)*al[...,None]; O[t]=np.clip(y+.5,0,255).astype(np.uint8)
np.save(sys.argv[2],O)
