"""Puppies, клип 2: дългата опашка, която пораства на Peanut в кадри 200-239, се маха. 0 кредита.
Чистият фон идва от кадрите, в които опашката е на друго място; тялото се пази по контур."""
from load2 import *
from scipy.ndimage import gaussian_filter,binary_dilation,binary_opening,label
OX,OY=118,205; X0,X1,Y0,Y1=112,236,200,298
K={200:[(550,30),(490,65),(440,100),(400,140),(370,190),(330,240),(295,290),(262,315),(252,350),(258,380),(262,395)],
 201:[(550,40),(490,75),(430,115),(390,160),(360,210),(330,260),(305,295),(285,330),(274,355),(285,390),(300,420)],
 202:[(550,40),(490,75),(430,115),(390,160),(365,210),(340,270),(325,315),(309,350),(311,390),(325,420)],
 203:[(550,42),(490,77),(430,117),(395,160),(370,210),(350,270),(337,325),(328,362),(331,400),(348,430)],
 204:[(550,48),(490,82),(430,121),(400,160),(378,210),(361,270),(350,325),(341,362),(341,400),(357,430)],
 205:[(550,50),(480,95),(435,126),(410,160),(386,205),(372,245),(360,295),(352,350),(348,385),(356,420),(372,440)],
 206:[(550,52),(490,88),(440,126),(410,165),(386,215),(370,265),(362,320),(355,360),(353,400),(366,430)],
 209:[(550,60),(490,95),(445,130),(410,175),(385,230),(370,290),(361,345),(354,370),(355,400),(371,435)],
 212:[(550,62),(490,100),(440,132),(405,175),(380,230),(365,290),(355,345),(348,380),(350,410),(370,440)],
 218:[(550,65),(490,95),(435,140),(395,185),(365,250),(349,310),(341,360),(336,385),(339,410),(352,440)],
 224:[(550,62),(480,100),(420,150),(380,210),(358,270),(345,330),(338,380),(338,410),(351,440)],
 228:[(550,65),(480,105),(420,150),(380,210),(356,270),(343,330),(336,380),(336,410),(347,440)],
 234:[(550,70),(480,110),(420,155),(380,210),(354,270),(343,330),(336,380),(338,410),(350,440)],
 239:[(550,65),(480,105),(420,150),(380,210),(356,270),(343,330),(337,380),(338,410),(351,440)]}
rows=np.arange(Y0,Y1)
def cx(k):
    p=np.array(K[k],float); y=p[:,1]/5+OY; x=p[:,0]/5+OX; return np.interp(rows+.5,y,x,left=x[0]+(60),right=x[-1])
ks=sorted(K)
def contour(t):
    b=next(k for k in ks if k>=t); a=max(k for k in ks if k<=t)
    return cx(a) if a==b else cx(a)+(cx(b)-cx(a))*(t-a)/(b-a)
v=np.load('v2.npy'); o=np.load('o2.npy').copy()
c=v[:,Y0:Y1,X0:X1].astype(np.float32); yy,xx=np.mgrid[Y0:Y1,X0:X1]
T=range(200,240)
left={t:(xx+.5)<contour(t)[:,None] for t in T}
def warm(im): return im[...,0]-im[...,2]
# 1. груб фон: медиана на студените пиксели вляво от тялото
def plate(bad):
    P=np.zeros(c.shape[1:],np.float32); N=np.zeros(c.shape[1:3],int)
    st=[];ok=[]
    for t in range(186,240):
        im=c[t]; w=binary_dilation(warm(im)>12,iterations=4)
        if t in bad: g=left[t]&~binary_dilation(~left[t],iterations=2)&~bad[t]
        else: g=~w
        st.append(im); ok.append(g)
    st=np.array(st); ok=np.array(ok); N=ok.sum(0)
    m=np.ma.array(st,mask=~np.repeat(ok[...,None],3,-1)); return np.ma.median(m,axis=0).filled(np.nan),N
bad0={t:binary_dilation((warm(c[t])>5),iterations=6) for t in T}
P,N=plate(bad0)
def complete(P):
    P=P.copy(); hole=np.isnan(P[...,0]); 
    for y in range(P.shape[0]):                      # липсващото: същият ред, огледално отляво
        h=np.nonzero(hole[y])[0]
        if len(h)==0 or h[0]<3: continue
        a=h[0]
        for x in h: P[y,x]=P[y,max(0,a-1-((x-a)%max(1,min(a,40))))]
    return P,hole
Pc,hole=complete(P)
def tailmask(t,Pc):
    d=np.abs(c[t]-Pc).max(2); m=(d>16)&left[t]; 
    core=binary_opening((warm(c[t])-warm(Pc)>28)&left[t]|((c[t].min(2)-Pc.min(2)>45)&left[t]),np.ones((3,3)))
    lb,n=label(core); keep=np.zeros_like(core)
    for k in range(1,n+1):
        if (lb==k).sum()>60: keep|=lb==k
    return binary_dilation(keep,iterations=5)&left[t]
bad={t:tailmask(t,Pc) for t in T}
P,N=plate(bad); Pc,hole=complete(P)
bad={t:tailmask(t,Pc) for t in T}
# до корена на опашката няма нито един чист кадър: водата и картонът се копират от същия ред, малко по-наляво
raw=Pc.copy(); d=gaussian_filter((((xx>=175)&(yy>=264)&(yy<277))|((xx>=180)&(yy>=277)&(yy<296))).astype(float),(.4,1.2))[...,None]
src=np.where((yy<277)[...,None],np.roll(raw,27,1),np.roll(raw,14,1)); Pc=raw*(1-d)+src*d
print('пиксели без чист фон в маската:',[int((hole&bad[t]).sum()) for t in T])
for t in T:
    m=bad[t].astype(float); a=np.clip(gaussian_filter(m,1.2)*1.25,0,1)
    if t==200: a=np.maximum(a,gaussian_filter((((xx-OX)*5>225)&((xx-OX)*5<345)&((yy-OY)*5>120)&((yy-OY)*5<375)&left[t]).astype(float),1.))
    s=np.clip((contour(t)[:,None]-(xx+.0))/1.0,0,1); a=a*s                       # тялото остава
    a=np.where(left[t],np.maximum(a,bad[t]*s),a)[...,None]
    o[t,Y0:Y1,X0:X1]=np.clip(np.round(c[t]*(1-a)+Pc*a),0,255)
np.save('o2b.npy',o)
save(np.clip(np.repeat(np.repeat(Pc,5,0),5,1),0,255).astype(np.uint8)[:490//2*2,:620],'plate.jpg')
sheet(o,[199,200,201,202,203,204,206,209,212],(118,205,110,90),3,5,'tn1.jpg')
sheet(o,[215,218,221,224,227,230,233,236,239],(118,205,110,90),3,5,'tn2.jpg')
