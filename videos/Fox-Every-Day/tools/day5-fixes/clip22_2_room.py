"""Клип 22, втора сцена (107-239): лампионът, фотьойлът с второто одеяло и кръстът на стената ги няма в нашата къща.
   Зад дядо, вляво от вратата, се слага празната ни стая (plate22_new.jpg). Врата, лисица, печка и дядо остават от клипа.
   python clip22_2_room.py <clip22.mp4> <track.npz> <изход O.npy>"""
import sys,subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
from multiprocessing import Pool
FF=imageio_ffmpeg.get_ffmpeg_exe(); H,W=360,640
V=np.frombuffer(subprocess.run([FF,'-v','error','-i',sys.argv[1],'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W,3)
z=np.load(sys.argv[2]); tr,P0,P1=z['tr'],z['P0'],z['P1']; YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def corners(P):
    P=P.copy(); P[0:14,0:14]=P[14:28,0:14][::-1]; P[346:,0:14]=P[332:346,0:14][::-1]; P[:,0:2]=P[:,2:3]; P[0:2]=P[2]; P[358:]=P[357]; return P
P0,P1=corners(P0),corners(P1); dr=np.s_[40:200,240:380]; P1=P1*(P0[dr].mean((0,1))/P1[dr].mean((0,1)))
near=lambda m:nd.distance_transform_edt(~m,return_distances=False,return_indices=True); G=lambda a,s:nd.gaussian_filter(a,(s,s,0) if a.ndim==3 else s)
def wp(P,t): a,bx,by=tr[t]; X,Y=(XX-bx)/a,(YY-by)/a; return np.stack([nd.map_coordinates(P[...,c],[Y,X],order=1,mode='nearest') for c in range(3)],-1),X,Y
def big(m):
    l,n=nd.label(m); return l==1+int(np.argmax(nd.sum(m,l,range(1,n+1)))) if n else m
def mask(f,d,t,q0):
    # бялото тяло е неутрално (червено минус синьо до ~45), стената и дървото са топли; одеялото на фотьойла се различава по разликата от празната стая
    g=G(f,.6); r,b=g[...,0],g[...,2]; L=g.mean(2); rb=r-b; h=G(q0,1.5); grey=nd.binary_dilation((h[...,0]-h[...,2]<np.minimum(44,.5*h.mean(2)))&(XX<150)&(YY>120),iterations=2); grey|=nd.binary_dilation(grey,iterations=9)&(YY>130)&(YY<215)&(XX<112); D=G(d,1.3)
    w=(L>70)&(rb<np.clip(20+.17*L,0,48))&(rb>-26)&(XX<330); w|=(L>62)&(rb<92)&(b>r*.54)&(D>22)&(XX<330)&~((h[...,0]-h[...,2]>60)&(D<34)&(rb>58)); w|=(rb<.50*L)&(rb>-20)&(L>34)&(YY>230)&(XX<330); w&=~(grey&((D<20)|(L<92))); w&=~((YY<112)&(XX<112)&(rb>34)); w=nd.binary_opening(w,iterations=2); w=big(w); m=w
    if t<122:
        lt=np.interp(t,[107,113,119,122],[84,90,102,108]); v=nd.binary_closing(np.pad(w,20),np.ones((23,1)))[20:-20,20:-20]; w=w|(v&(XX>lt)&(XX<150)&(YY>178)&(YY<235)); m=w
    if t<126:
        lim=np.interp(t,[107,110,113,116,119,122,125],[90,97,108,128,155,184,205]); k=(rb<24)&(L>14)&(XX>lim)&(YY>165)&(XX<290)&(G(d,1.)>9); k=nd.binary_closing(k,iterations=3); m=big(nd.binary_opening(w|k,iterations=1)|w)
    p=np.pad(m,16,mode='edge'); p=nd.binary_closing(p,iterations=3); y,x=np.mgrid[-4:5,-4:5]; disk=x*x+y*y<=(16 if t>=126 else 2); p=nd.binary_opening(p,disk)[16:-16,16:-16]; p=big(p)
    q=np.pad(p,1); q[-1]=q[-2]; q[:,-1]=True; m=nd.binary_fill_holes(q)[1:-1,1:-1]
    if t>=170:   # долният край на коляното: топъл отблясък от пода, надолу до тъмната черта
        for x in range(94,206):
            yb=np.where(m[:352,x])[0]
            if len(yb) and yb[-1]>318:
                y=yb[-1]+1
                while y<min(yb[-1]+15,352) and L[y,x]>54: m[y,x]=True; y+=1
    return m
def comp(f,new,m):
    ins=nd.binary_erosion(m,iterations=2,border_value=1); ex=~nd.binary_dilation(m,iterations=3); g=G(f,.5); i=near(ins); F=g[i[0],i[1]]; j=near(ex); B=g[j[0],j[1]]; D=F-B
    a=np.clip((((f-B)*D).sum(2)/((D*D).sum(2)+60)-.06)/.86,0,1); geo=np.clip((nd.gaussian_filter(m.astype(np.float32),1.4)-.30)/.40,0,1); w=nd.gaussian_filter(np.clip(((D*D).sum(2)-1500)/5000,0,1),1.5); a=a*w+geo*(1-w); a[ins]=1; a[ex]=0; a=nd.gaussian_filter(a,.55)[...,None]
    fg=np.clip((f-(1-a)*B)/np.maximum(a,.05),0,255); lim=(np.abs(fg-F).max(2)>22)[...,None]; fg=np.where(lim,F*.75+f*.25*(a>.6)+F*.25*(a<=.6),fg); return a*np.where(a>.995,f,fg)+(1-a)*new,a
def one(t):
    f=V[t].astype(np.float32); q0,X,Y=wp(P0,t); q1,_,_=wp(P1,t); d=np.abs(f-q0).max(2); m=mask(f,d,t,q0)
    ok=(~nd.binary_dilation(m,iterations=4)).astype(np.float32); ok[(XX>250)]=0; r=G(f.mean(2),1.5)/np.maximum(G(q0.mean(2),1.5),6); r=np.clip(r,.25,1.6)   # само светлина, без цвят
    s=16; n=G(ok,s); k=np.clip(G(r*ok,s)/np.maximum(n,.02),.82,1.12); k=np.where(n<.03,1,k)
    s2=4; n2=G(ok,s2); k2=np.clip(G(r*ok,s2)/np.maximum(n2,.02),.3,1.1); fl=np.clip((Y-292)/14,0,1)*np.clip(n2/.15,0,1); k=(k*(1-fl)+k2*fl)[...,None]; new=np.clip(q1*k,0,255); new=np.stack([nd.gaussian_filter(new[...,c],.45) for c in range(3)],-1)
    rng=np.random.default_rng(t); new=new+nd.gaussian_filter(rng.normal(0,1.3,(H,W)),.6)[...,None]
    c,a=comp(f,new,m); u=np.clip((205-X)/6,0,1)[...,None]; o=f*(1-u)+c*u
    e=np.clip(1.6-np.hypot((X-455.5)/17,(Y-14)/27)*1.35,0,1)[...,None]; o=o*(1-e)+np.clip(q1*k_right(f,q1),0,255)*e
    return np.clip(o+.5,0,255).astype(np.uint8),m
def k_right(f,q1): b=np.s_[4:50,470:492]; return f[b].mean((0,1))/q1[b].mean((0,1))
if __name__=='__main__':
    O=V.copy(); M=np.zeros((240,H,W),bool)
    with Pool(6) as p:
        for t,(o,m) in zip(range(107,240),p.imap(one,range(107,240))): O[t]=o; M[t]=m
    np.save(sys.argv[3],O); np.save(sys.argv[3].replace('.npy','_mask.npy'),M)
