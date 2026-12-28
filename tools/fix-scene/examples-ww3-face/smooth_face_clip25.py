"""Clip 25: grandpa gets the same smooth face as in clip 17 (no nose, brows, moustache or wrinkles); eyes and blinks stay."""
import sys; from load import *
from scipy import ndimage as nd
v=np.load(sys.path[0]+'/v.npy'); N=len(v); P=sys.path[0]
SH1,SH2=list(range(0,86)),list(range(154,N))
Y0,Y1,X0,X1=86,196,494,580
yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(float)
def skin(f):
    a=f[Y0:Y1,X0:X1].astype(int); L=a.mean(2); s=(L>78)&((a[...,0]-a[...,2])<59)&(a[...,0]>95)
    # wall is tan: R-B>=60; wood is dark
    s=nd.binary_opening(s,np.ones((3,3))); s=nd.binary_fill_holes(nd.binary_closing(s,np.ones((3,3))))
    l,n=nd.label(s); A=nd.sum(s,l,range(1,n+1)); return l==1+int(np.argmax(A)),L
def ellipse(f):
    s,L=skin(f); pts=[]
    for y in range(8,96):
        xs=np.where(s[y])[0]
        if len(xs)>8: pts.append((xs[0]+X0-.5,y+Y0))
    top=[]
    for x in range(20,66):
        ys=np.where(s[:,x])[0]
        if len(ys)>20: top.append((x+X0,ys[0]+Y0-.5))
    p=np.array(pts+top); w=np.ones(len(p)); cx,cy=560,142
    for _ in range(12):
        x,y=(p[:,0]-cx)/40,(p[:,1]-cy)/40
        B=np.c_[x*x,y*y,x,y]; k,*_=np.linalg.lstsq(B*w[:,None],w,rcond=None); r=np.abs(B@k-1); w=1/(1+(r/.03)**2)
    a,b,c,d=k; ux,uy=-c/2/a,-d/2/b; q=1+a*ux*ux+b*uy*uy
    return cx+40*ux,cy+40*uy,40*np.sqrt(q/a),40*np.sqrt(q/b)
def eyes(f):
    L=f[Y0:Y1,X0:X1].mean(2); s,_=skin(f); inn=nd.binary_erosion(s,np.ones((3,3)),border_value=0)
    m=(L<72)&nd.binary_dilation(s,np.ones((3,3))); m[:30]=0; m[75:]=0; m[:,66:]=0; l,n=nd.label(m); o=[]
    for k,q in enumerate(nd.find_objects(l)):
        A=(l==k+1).sum(); h=q[0].stop-q[0].start; w=q[1].stop-q[1].start
        if 18<=A<=110 and 6<=h<=13 and 3<=w<=11:
            c=nd.center_of_mass(l==k+1); o.append((c[1]+X0,c[0]+Y0,A))
    o=sorted(o)
    if len(o)<2: return None
    b=o[-1]; c=[q for q in o[:-1] if 21<b[0]-q[0]<33 and -1<q[1]-b[1]<4.5]
    return (max(c,key=lambda q:q[2]),b) if c else None
def smooth(idx,vals,s=2.):
    ok=np.array([x is not None for x in vals]); t=np.array(idx,float); V=np.array([np.ravel(x) for x in vals if x is not None])
    F=np.stack([np.interp(t,t[ok],V[:,j]) for j in range(V.shape[1])],1)
    F=nd.median_filter(F,(5,1),mode='nearest'); return nd.gaussian_filter1d(F,s,axis=0,mode='nearest'),ok
out=v.astype(np.float32).copy(); info={}
for S in (SH1,SH2):
    E,_=smooth(S,[ellipse(v[i]) for i in S],3); T=[(lambda e:None if e is None else (e[0][0],e[0][1],e[1][0],e[1][1]))(eyes(v[i])) for i in S]
    if S[0]==0: T[:7]=[(507.4,145.6,534,142.2)]*3+[None]*4  # eyes start half closed under the brow
    K,ok=smooth(S,T,.9)
    C=[]
    for n,i in enumerate(S):
        cx,cy,rx,ry=E[n]; lx,ly,ex,ey=K[n]; nx,ny=(xx-cx)/rx,(yy-cy)/ry; r2=nx**2+ny**2; nz=np.sqrt(np.clip(1-r2,0,1))
        B=np.stack([np.ones_like(nx),nx,ny,nz,nx*ny,nx*nz,ny*nz,nx**2-ny**2,3*nz**2-1],-1)
        s,L=skin(v[i]); g=s&(r2<.93)&(xx<ex+34)
        # leave out brows, eyes, nose, moustache, chin folds
        g&=~((yy>ey-14)&(yy<ey+10)&(xx>lx-8)&(xx<lx+8)); g&=~((yy>ey-14)&(yy<ey+17)&(xx>ex-9)&(xx<ex+24))
        g&=~((yy>ey+1)&(yy<ey+31)&(xx>lx-6)&(xx<ex+11))
        a=v[i][Y0:Y1,X0:X1].astype(float); w=np.ones(g.sum()); La=a.mean(2)[g]; R=np.diag([0,.02,.02,.02,.3,.3,.3,.3,.3])*g.sum()*.02
        for _ in range(10):
            k=np.linalg.solve((B[g]*w[:,None]).T@B[g]+R,(B[g]*w[:,None]).T@La); rs=np.abs(B[g]@k-La); w=1/(1+(rs/4)**2)
        col=[np.polyfit(La,a[...,c][g],1,w=w) for c in range(3)]
        C.append(np.r_[k,np.ravel(col)])
    C=nd.gaussian_filter1d(nd.median_filter(np.array(C),(7,1),mode='nearest'),3,axis=0,mode='nearest')
    for n,i in enumerate(S):
        cx,cy,rx,ry=E[n]; lx,ly,ex,ey=K[n]; nx,ny=(xx-cx)/rx,(yy-cy)/ry; r=np.sqrt(nx**2+ny**2); nz=np.sqrt(np.clip(1-r**2,0,1))
        B=np.stack([np.ones_like(nx),nx,ny,nz,nx*ny,nx*nz,ny*nz,nx**2-ny**2,3*nz**2-1],-1); Lm=B@C[n][:9]; M=np.stack([C[n][9+2*c]*Lm+C[n][10+2*c] for c in range(3)],-1)
        o=v[i][Y0:Y1,X0:X1].astype(float); A=np.clip((1-r)*(rx+ry)/2+.5,0,1)[...,None]
        # zone that gets the new skin, feathered into the untouched skin on the right and at the bottom
        z=np.clip((ex+36-xx)/17,0,1)*np.clip((yy-(ey-52))/6,0,1)*np.clip((ey+50-yy)/8,0,1); z=(z*z*(3-2*z))[...,None]
        s_,_=skin(v[i]); big=nd.binary_dilation(s_,np.ones((5,5)))
        ii=nd.distance_transform_edt(big,sampling=(1,5),return_distances=False,return_indices=True); bg=o[ii[0],ii[1]]
        left=((nx<.15)&(yy<ey+44))[...,None]; d=(1-r)*(rx+ry)/2
        new=np.where(left,bg*(1-A)+M*A,M)
        use=np.where(d>-.5,1.,np.where(left[...,0]&big,1.,0.))[...,None]; res=o*(1-z*use)+new*z*use
        # eyes: only how dark the original is there
        Mg,Lg=M.mean(2),o.mean(2); e=np.clip((Mg-Lg)/(Mg-30),0,1); e=np.clip((e-.2)/.45,0,1)*np.clip((.985-r)*30,0,1)
        for px,py,hw in ((lx,ly,4.6),(ex,ey,6.2)):
            box=np.clip(4*(1-np.sqrt(((xx-px)/(hw+1.2))**2+((yy-py)/np.where(yy<py,5.7,7.2))**2)),0,1); q=(e*box)[...,None]; res=res*(1-q)+np.array([36,33,29])*q
        # short flat mouth, placed as on the start frame
        mx,my=lx+.47*(ex-lx),(ly+ey)/2+9.5; w=4.2
        q=(np.clip(w+.5-np.abs(xx-mx),0,1)*np.clip(1.25-np.abs(yy-my-.03*(xx-mx)),0,1)*.92)[...,None]; res=res*(1-q)+np.array([40,34,30])*q
        out[i,Y0:Y1,X0:X1]=res
    info[S[0]]=(E[::20].round(1).tolist(),K[::20].round(1).tolist(),int(ok.sum()),len(S))
print(info)
o=np.clip(np.rint(out),0,255).astype(np.uint8); np.save(P+'/o.npy',o)
save(sheet([o[i][84:194,488:582] for i in (0,1,2,3,4,5,6,8,10,215,230,239)],6),P+'/o.png',4)
save(sheet([o[i][60:320,300:640] for i in (0,40,160,230)],2),P+'/w.png',2.4)
q=o[:,84:194,488:582].astype(int); d=np.abs(q[1:]-q[:-1]).mean((1,2,3)); w=v[:,84:194,488:582].astype(int); e=np.abs(w[1:]-w[:-1]).mean((1,2,3))
print('step new/old, shot1',d[:85].mean().round(2),d[:85].max().round(1),e[:85].mean().round(2),e[:85].max().round(1),'shot3',d[154:].mean().round(2),d[154:].max().round(1),e[154:].mean().round(2),e[154:].max().round(1))
