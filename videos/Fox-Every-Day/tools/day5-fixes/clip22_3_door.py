"""Клип 22, първа сцена: от кадър 89 до 106 отворената врата зад дядо се плъзга и изчезва. Тук тя си стои на място (plate22_door.jpg = безплатна редакция на кадър 88 без дядо).
   python clip22_3_door.py <кадри .npy> <изход .npy>"""
import sys,os,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); H,W=360,640; D=os.path.dirname(os.path.abspath(__file__)); V=np.load(sys.argv[1]); YY,XX=np.mgrid[0:H,0:W].astype(np.float32); G=lambda a,s:nd.gaussian_filter(a,(s,s,0) if a.ndim==3 else s)
P=np.frombuffer(subprocess.run([FF,'-v','error','-i',D+'/plate22_door.jpg','-vf','crop=828:466:89:164,scale=640:360:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(H,W,3).astype(np.float32)
P=P.copy(); P[0:14,0:14]=P[14:28,0:14][::-1]; P[346:,0:14]=P[332:346,0:14][::-1]; P[:,0:2]=P[:,2:3]; P[0:2]=P[2]; P[358:]=P[357]
def reg(A,B,box):   # B[p] = A[p+d]
    y0,y1,x0,x1=box; a,b=G(A.mean(2),.9),G(B.mean(2),.9); yy,xx=np.mgrid[y0:y1,x0:x1].astype(float); q=b[y0:y1,x0:x1]; q=q-q.mean(); r=[]
    for dy in np.arange(-3,3.01,.25):
        for dx in np.arange(-3,3.01,.25): z=nd.map_coordinates(a,[yy+dy,xx+dx],order=1,mode='nearest'); z=z-z.mean(); r.append((-(z*q).sum()/np.sqrt((z*z).sum()*(q*q).sum()),dx,dy))
    return min(r)
f88=V[88].astype(np.float32); S=[reg(P,f88,b) for b in ((4,38,40,100),(140,215,38,62),(262,300,38,95),(40,150,24,50))]; print(np.round(S,2)); dx,dy=np.median([s[1] for s in S]),np.median([s[2] for s in S])
def white(f):
    g=G(f,.6); r,b=g[...,0],g[...,2]; L=g.mean(2); m=(L>40)&(r-b<.66*L)&(r-b>-8)&(XX<235)&(YY>35)&((YY>50)|(L>118))&((YY<328)|(XX<148)|((L>64)&(r-b>.10*L))); m=nd.binary_opening(m,iterations=2); l,n=nd.label(m); m=l==1+int(np.argmax(nd.sum(m,l,range(1,n+1)))); m=nd.binary_closing(m,iterations=6); y,x=np.mgrid[-4:5,-4:5]; m=nd.binary_opening(m,x*x+y*y<=10); return nd.binary_fill_holes(m)
near=lambda m:nd.distance_transform_edt(~m,return_distances=False,return_indices=True)
def comp(f,new,m):
    ins=nd.binary_erosion(m,iterations=2,border_value=1); ex=~nd.binary_dilation(m,iterations=3); g=G(f,.5); i=near(ins); F=g[i[0],i[1]]; j=near(ex); B=g[j[0],j[1]]; d=F-B
    a=np.clip((((f-B)*d).sum(2)/((d*d).sum(2)+60)-.06)/.86,0,1); a[ins]=1; a[ex]=0; a=nd.gaussian_filter(a,.5)[...,None]; fg=np.clip((f-(1-a)*B)/np.maximum(a,.05),0,255); lim=(np.abs(fg-F).max(2)>22)[...,None]; fg=np.where(lim,F*.75+f*.25*(a>.6)+F*.25*(a<=.6),fg); return a*np.where(a>.995,f,fg)+(1-a)*new
m88=white(f88); ok=(~nd.binary_dilation(m88,iterations=4)).astype(np.float32); P1=np.stack([nd.map_coordinates(P[...,c],[YY+dy,XX+dx],order=1,mode='nearest') for c in range(3)],-1); r=np.clip(G(f88.mean(2),1.5)/np.maximum(G(P1.mean(2),1.5),5),.3,1.7); lp=lambda s,lo,hi,e:(lambda n:np.where(n>e,np.clip(G(r*ok,s)/np.maximum(n,e),lo,hi),1))(G(ok,s)); fl=np.clip((YY-322)/12,0,1); k=lp(20,.85,1.1,.03)*(1-fl)+lp(5,.4,1.3,.05)*fl
O=V.copy(); rng=np.random.default_rng(2)
for t in range(89,107):
    f=V[t].astype(np.float32); z=1+.000410*(t-88); X=325+(XX-325)/z; Y=176+(YY-176)/z; q=np.stack([nd.map_coordinates(P1[...,c]*k,[Y,X],order=1,mode='nearest') for c in range(3)],-1); q=q+nd.gaussian_filter(rng.normal(0,1.2,(H,W)),.6)[...,None]
    m=white(f); c=comp(f,q,m); u=np.clip((np.where(Y<48,214,199)-X)/7,0,1)[...,None]*np.clip((t-88)/3,0,1); O[t]=np.clip(f*(1-u)+c*u+.5,0,255).astype(np.uint8)
np.save(sys.argv[2],O)
