# Clip 37: remove the name badge from the apron in both shots
from u import *
from scipy.ndimage import gaussian_filter1d as g1, map_coordinates, median_filter
v=load(37); o=v.copy(); L=v.astype(np.float32).mean(3)
# shot: first,last,reference frame, badge (top,bottom,left,right) in it, slant of the arm crease, strongest box for tracking
SH=[(0,155,0,(192.6,204.9,142.5,167.5),2.2),(155,240,200,(238.6,255.6,95.2,133.),1.0)]
rng=np.random.default_rng(1)
for a,b,ref,(T,B,Lx,R),sl in SH:
    y0,y1,x0,x1=int(T)-6,int(B)+6,int(Lx)-6,int(R)+3
    def track(fr,tm,dy0,dx0):
        best=[];S=6; h,w=tm.shape; q=np.zeros((2*S+1,2*S+1))
        for i in range(-S,S+1):
            for j in range(-S,S+1):
                p=L[fr][y0+dy0+i:y0+dy0+i+h,x0+dx0+j:x0+dx0+j+w]; q[i+S,j+S]=((p-p.mean()-tm+tm.mean())**2).mean()
        i,j=np.unravel_index(q.argmin(),q.shape); sub=lambda m1,c,p1: 0 if m1+p1-2*c==0 else .5*(m1-p1)/(m1+p1-2*c)
        di=sub(q[i-1,j],q[i,j],q[i+1,j]) if 0<i<2*S else 0; dj=sub(q[i,j-1],q[i,j],q[i,j+1]) if 0<j<2*S else 0
        return dy0+i-S+di,dx0+j-S+dj,q.min()
    tm=L[ref][y0:y1,x0:x1]; D={}
    for rng_ in (range(ref,b),range(ref,a-1,-1)):
        d=(0,0)
        for f in rng_:
            r=track(f,tm,int(round(d[0])),int(round(d[1]))); D[f]=r; d=r[:2]
    D_=np.array([D[f] for f in range(a,b)]); sm=g1(median_filter(D_[:,:2],(3,1)),1.,0,mode='nearest')
    print('shot',a,b,'move y',sm[:,0].min().round(1),sm[:,0].max().round(1),'x',sm[:,1].min().round(1),sm[:,1].max().round(1),'worst match',D_[:,2].max().round(1))
    for f in range(a,b):
        dy,dx=sm[f-a]; img=v[f].astype(float); t_,b_,l_,r_=T+dy,B+dy,Lx+dx,R+dx
        ys=np.arange(int(t_)-3,int(b_)+7); xs=np.arange(int(l_)-5,int(r_)+5); Y,X=np.meshgrid(ys,xs,indexing='ij')
        ya,yb=t_-1.3,b_+(4.2 if a==0 else 6.); u=np.clip((Y-ya)/(yb-ya),0,1); base=X-sl*u   # follow the crease of the arm
        def row(yy,xx):
            return np.stack([sum(map_coordinates(img[:,:,k],[np.full_like(xx,yy+q),xx],order=1) for q in (-.5,0,.5))/3 for k in range(3)],-1)
        gx=np.arange(xs[0]-6,xs[-1]+7).astype(float)
        A_=g1(row(ya-.3,gx),.8,0); B_=g1(row(yb+.3,gx),.8,0)
        Fa=np.stack([np.interp(base,gx,A_[:,k]) for k in range(3)],-1); Fb=np.stack([np.interp(base+sl,gx,B_[:,k]) for k in range(3)],-1)
        w=(u*u*(3-2*u))[...,None]; F=Fa*(1-w)+Fb*w+g1(rng.normal(0,.8,Y.shape),.7,1)[...,None]
        al=np.clip((X-(l_-2.6))/1.6,0,1)*np.clip(((r_+1.6)-X)/1.6,0,1)*np.clip((Y-(ya-.8))/1.2,0,1)*np.clip((yb+.8-Y)/1.6,0,1)
        reg=img[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; reg[:]=reg*(1-al[...,None])+F*al[...,None]
        o[f]=np.clip(img+.5,0,255).astype(np.uint8)
np.save(W+'o37.npy',o)
sheet([crop(o[f],(178,222,120,185),7,1.4,70,False) for f in (0,40,80,100,110,120,130,150)],4,W+'c.png')
sheet([crop(o[f],(200,275,70,150),6,1.4,70,False) for f in (155,157,160,170,172,200,220,239)],4,W+'d.png')
