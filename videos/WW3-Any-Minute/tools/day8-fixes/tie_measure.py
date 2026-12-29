# Clip 39: find the tie's left edge, the chin line and the table line in frames 144-239
from u import *
from scipy.ndimage import gaussian_filter1d as g1, median_filter
v=load(39).astype(np.float32); L=v.mean(3)
K={144:214,145:191,146:171.5,147:160,150:146,154:141.5,158:138,170:134,188:131.5,204:131,214:129,226:127,239:126}
X=np.interp(np.arange(240),list(K),list(K.values()))
T={}; prev=None
YS=np.arange(184,254)
CH={144:181.5,145:188,146:192.2}
for f in range(144,240):
    l=L[f]; x0=X[f]; ex=[]
    sm=g1(l,1.0,0)
    for y in YS:
        r=sm[y]; c=[]
        xs=np.arange(int(round(x0))-6,int(round(x0))+7)
        for x in xs: c.append((r[x+2:x+5].mean()-r[x-4:x-1].mean())+1.2*((r[x-4]+r[x+4])/2-r[x])-.12*(x-x0)**2)
        ex.append(xs[int(np.argmax(c))])
    ex=g1(median_filter(np.array(ex,float),11),2.5)
    xs=np.arange(int(x0)-24,int(x0)+30)
    s2=g1(g1(l,1.0,0),1.2,1); dy=np.abs(np.gradient(s2,axis=0)); lo,hi=174,222; P=[]
    for x in xs:
        p=(prev(x-x0) if f>146 else CH[f]-.006*(x-x0)**2)
        P.append(lo+int(np.argmax(dy[lo:hi,x]*np.exp(-((np.arange(lo,hi)-p)/5.)**2))))
    P=np.array(P,float); w_=np.ones(len(P))
    for _ in range(8):
        q=np.polyfit(xs-x0,P,2,w=w_); r=np.abs(P-np.polyval(q,xs-x0)); w_=1/(1+(r/1.2)**2)
    prev=np.poly1d(q)
    # table line: strongest rise below the chest, straight line fit
    ry=np.gradient(s2,axis=0); lo2,hi2=240,258; B=[]
    for x in xs: B.append(lo2+int(np.argmax(ry[lo2:hi2,x])))
    B=np.array(B,float); w_=np.ones(len(B))
    for _ in range(10):
        qb=np.polyfit(xs-x0,B,1,w=w_); r=np.abs(B-np.polyval(qb,xs-x0)); w_=1/(1+(r/1.)**2)
    T[f]=(x0,ex,q,qb,np.median(r))
def smooth(k,s=1.0):  # over time, from frame 147 on
    a=np.array([T[f][k] for f in range(144,240)]); b=a.copy(); b[3:]=g1(median_filter(a[3:],(3,1)),s,0,mode='nearest'); b[:4]=a[:4]; return b
E_=smooth(1); C=smooth(2); B_=smooth(3)
np.savez(W+'tie.npz',E=E_,C=C,B=B_,X=X[144:],YS=YS)
for f in list(range(144,150))+list(range(152,240,8)): i=f-144; print(f,X[f].round(1),E_[i][[22,30,42,56]].round(1),'chin',np.polyval(C[i],[-20,0,20]).round(1),'table',np.polyval(B_[i],[-20,0,25]).round(1))
t=[]
for f in (144,145,146,147,150,158,170,188,196,204,214,239):
    i=f-144; k=6; y0,y1,x0,x1=176,258,int(X[f])-35,int(X[f])+45; c=crop(v[f],(y0,y1,x0,x1),k,1.8,110,False)
    for j,y in enumerate(YS): c[int((y-y0+.5)*k),int((E_[i][j]-x0+.5)*k)]=[255,0,0]
    for x in np.arange(x0,x1,.2):
        for q in (C[i],B_[i]):
            yy=int((np.polyval(q,x-X[f])-y0+.5)*k)
            if 0<=yy<c.shape[0]: c[yy,min(int((x-x0+.5)*k),c.shape[1]-1)]=[0,160,0]
    t.append(c)
sheet(t,4,W+'a.png')
