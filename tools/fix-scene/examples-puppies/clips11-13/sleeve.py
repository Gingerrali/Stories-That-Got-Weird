"""Puppies, клип 11: ръбът на къс ръкав на вдигнатата ръка на героя (кадри 99-239) -> o.npy"""
import sys
from sleeve_track import *
from skin import fill
from scipy.ndimage import map_coordinates,median_filter
from concurrent.futures import ProcessPoolExecutor
SEG=((99,174),(174,240))
def fits():
    F={}
    for a,b in SEG:
        T=np.arange(a,b); G=np.array([guess(t) for t in T]); Q=[]
        for t,(gx,gy) in zip(T,G):
            p=seam(t); s=p[:,1]-gy; x=p[:,0]-gx; w=np.clip(-p[:,2],.05,10); w[s>26]=0
            for _ in range(5):
                c=np.polyfit(s,x,2,w=w); r=np.abs(np.polyval(c,s)-x); w=np.clip(-p[:,2],.05,10)*(s<=26)/(1+(r/1.2)**2)
            Q.append(np.polyval(c,[2,13,25]))
        Q=median_filter(np.array(Q),(7,1),mode='nearest'); Q=gaussian_filter1d(Q,2.,axis=0,mode='nearest'); G=gaussian_filter1d(G,1.5,axis=0,mode='nearest')
        for t,g,q in zip(T,G,Q): F[t]=(*g,np.polyfit([2,13,25],q,2))
    return F
def edge(b,x,y0,d,n=26):
    'субпикселен ръб на ръката нагоре (d=-1) или надолу (d=1) от вътрешна точка'
    q=b[np.clip(y0+d*np.arange(n),0,359),x]; g=q[:-3]-q[3:]; k=int(np.argmax(g>38)) if (g>38).any() else -1
    if k<0: return np.nan
    k+=int(np.argmax(g[k:k+4])); hi,lo=q[max(0,k-1)],q[min(n-1,k+4)]; m=(hi+lo)/2
    for i in range(max(0,k-1),min(n-1,k+5)):
        if q[i]>=m>q[i+1]: return y0+d*(i+(q[i]-m)/(q[i]-q[i+1]))
    return np.nan
def low(g,x,y0):
    'долният ръб: къде кожата става зелен шкаф (зелено минус синьо)'
    im=g[:,x]; q=im[y0:min(360,y0+46)]; k=np.where(q<QT)[0]
    if not len(k) or k[0]==0: return np.nan
    i=k[0]; return y0+i-1+(q[i-1]-QT)/(q[i-1]-q[i])
QT=74.
def smooth(X,Y,x0,x1,l=17,r=17,dg=3):
    'гладка крива през чистите части отляво и отдясно на стъпалото'
    w=((X>=x0-l)&(X<=x1+r)&~((X>x0)&(X<x1))&~np.isnan(Y)).astype(float); y=np.nan_to_num(Y); z=(X-(x0+x1)/2)/15.; W=w
    for _ in range(8): c=np.polyfit(z,y,dg if w.sum()>12 else 2,w=np.sqrt(W)+1e-9); d=np.polyval(c,z)-y; W=w/(1+(d/.6)**2)
    return np.polyval(c,z)
RT=14; NT={}
def steady(F):
    'третият план: горният ръб се изглажда и във времето, за да не бяга в отделен кадър'
    T=np.arange(174,240); Q=np.array([fix(t,F,True)[2]-F[t][1] for t in T]); Q=gaussian_filter1d(median_filter(Q,(9,1),mode='nearest'),1.2,axis=0,mode='nearest'); return {int(t):q for t,q in zip(T,Q)}
def fix(t,F,dbg=False,N=None):
    gx,gy,c=F[t]; im=v[t].astype(float); b=im[...,2]; X=np.arange(int(gx)-22,int(gx)+32); mid=int(gy)+14
    top=np.array([edge(b,x,min(mid,int(gy)+11),-1) for x in X])
    if t>=174: top=np.where(top<206.6,np.nan,top)          # сивата лента зад рамото не е ръб на ръката
    bot=np.array([low(b,x,mid) for x in X])
    xt,xb=gx+np.polyval(c,1),gx+np.polyval(c,26)
    nt=smooth(X,top,xt-7,xt+5,16,14 if t<174 else 6); nb=smooth(X,bot,xb-7,xb+5,16,9,2)
    if N and t in N: nt=N[t]+gy
    dt,db=np.nan_to_num(nt-top),np.nan_to_num(nb-bot);  dt[(X<xt-13)|(X>xt+10)]=0; db[(X<xb-11)|(X>xb+11)]=0
    dt,db=[gaussian_filter1d(np.clip(z,-4,4),.8) for z in (dt,db)]; tt=np.where(np.isnan(top),nt if t>=174 else gy,top); bb=np.where(np.isnan(bot),gy+28,bot)
    if dbg: return X,top,nt,bot,nb
    ya,yb=int(gy)-16,min(359,int(gy)+50); Y=np.arange(ya,yb); o=im.copy(); S=np.zeros((len(Y),len(X)))
    XX,YY=np.meshgrid(X,Y); on=((np.abs(dt)>.02)|(np.abs(db)>.02))
    x9=int(gx)-13; side=im[Y,x9:x9+5].mean(1)               # зад ръката лентите са хоризонтални
    for j,x in enumerate(X):
        if not on[j]: continue
        t0,b0,t1,b1=tt[j],bb[j],tt[j]+dt[j],bb[j]+db[j]; y=Y.astype(float); q=im[:,x]
        ins=np.clip(np.interp(y,[t1,t1+9,b1-9,b1],[t0,t0+9,b0-9,b0]),t0+1.3,b0-1.3); up=np.minimum(y,t0-1.8); dn=np.maximum(y,b0+4.6) if db[j] else np.maximum(y,b0+1.2)
        get=lambda z:np.stack([np.interp(z,np.arange(360),q[:,k]) for k in range(3)],1)
        at=np.clip(y-t1+.6,0,1)[:,None]; ab=np.clip(b1-y+.4,0,1)[:,None]; r=get(ins); r=r*at+(side if 174<=t<208 else get(up))*(1-at) if abs(dt[j])>.02 else np.where((y<t0+9)[:,None],q[Y],r)
        r=r*ab+get(dn)*(1-ab) if abs(db[j])>.02 else np.where((y>b0-9)[:,None],q[Y],r); o[ya:yb,x]=r
    # кожата върху шева: за всяка точка се взима кожата отляво и отдясно на същата височина в ръката
    et,eb=nt,nb; f=o.copy(); H=eb-et; A=np.zeros((360,640))
    U=(YY-et[None])/H[None]; ys0=np.linspace(0,1,41); f_sx=lambda u:gx+np.polyval(c,np.clip(np.clip(u,0,1.05)*H.mean()+1,0,29))
    sx=f_sx(U); L,R=8.,7.; k=np.clip((XX-(sx-L))/(L+R),0,1); k=k*k*(3-2*k); inn=(XX>sx-L)&(XX<sx+R)
    def samp(xq,ch,sm): e0,h0=np.interp(xq,X,et),np.interp(xq,X,H); return map_coordinates(sm[...,ch],[e0+U*h0,xq],order=1,mode='nearest')
    P=np.zeros(XX.shape+(3,))
    for ch in range(3):
        l_=np.mean([samp(sx-L-q,ch,o) for q in (0,1,2)],0); r_=np.mean([samp(sx+R+q,ch,o) for q in (0,1,2)],0); P[...,ch]=l_*(1-k)+r_*k
    a=np.clip(np.minimum(XX-(sx-L),(sx+R)-XX)/3.,0,1)*np.clip((U+.06)/.05,0,1)*np.clip((1.08-U)/.05,0,1); a=a[...,None]
    f[ya:yb,X[0]:X[-1]+1]=o[ya:yb,X[0]:X[-1]+1]*(1-a)+P*a; r=f; w={99:.5}.get(t,1.)
    return np.clip(np.rint(im*(1-w)+r*w),0,255).astype(np.uint8)
yy,xx=np.mgrid[0:360,0:640]
if __name__=='__main__':
    F=fits(); T=[int(a) for a in sys.argv[1:]] or list(range(99,240))
    with ProcessPoolExecutor(6) as ex: N=steady(F); R=list(ex.map(fix,T,[F]*len(T),[False]*len(T),[N]*len(T)))
    if len(sys.argv)>1: save(sheet([v[t,190:255,385:455] for t in T]+[r[190:255,385:455] for r in R],len(T)),'f.png',3 if len(T)>6 else 4)
    else:
        o=v.copy(); o[T]=np.array(R); np.save('o.npy',o); print('ok')
