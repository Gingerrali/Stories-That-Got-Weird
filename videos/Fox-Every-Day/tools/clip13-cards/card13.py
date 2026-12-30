# -*- coding: utf-8 -*-
# Клип 13, кадър 2 (картите): лисицата тегли карта от купчината, а не само побутва своята. Без кредити.
# Пускане: run.sh в тази папка.
# Горната ѝ карта (карта 1) се маха от старото място, под нея се довършва карта 2,
# а карта 1 започва подпряна на купчината и тръгва с лапата. Накрая е точно там, където е в оригинала.
import numpy as np,sys
from scipy.ndimage import gaussian_filter as G,binary_opening,binary_fill_holes,label,map_coordinates,zoom,binary_dilation
SRC,DST=sys.argv[1:3]
V=np.load(SRC); R=V.copy(); H,W=360,640
X0,Y0,X1,Y1=270,250,470,310; K=8
def poly(p,x0=X0,y0=Y0,x1=X1,y1=Y1,k=K):
    """мек многоъгълник: пресмятане на k пъти по-голямо и смаляване"""
    p=np.array(p,float); w,h=(x1-x0)*k,(y1-y0)*k
    yy,xx=np.mgrid[0:h,0:w]; xx=(xx+.5)/k+x0; yy=(yy+.5)/k+y0; ins=np.zeros((h,w),bool); j=len(p)-1
    for i in range(len(p)):
        (xi,yi),(xj,yj)=p[i],p[j]
        c=((yi>yy)!=(yj>yy))&(xx<(xj-xi)*(yy-yi)/((yj-yi) or 1e-9)+xi); ins^=c; j=i
    return ins.reshape(y1-y0,k,x1-x0,k).mean((1,3))
def homog(a,b):
    A=[];B=[]
    for (x,y),(u,v) in zip(a,b):
        A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; B+=[u,v]
    return np.append(np.linalg.solve(np.array(A,float),np.array(B,float)),1).reshape(3,3)
med=np.median(V[84:94].astype(np.float32),0); C=med[Y0:Y1,X0:X1]
yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32); xx+=.5; yy+=.5
def samp(img,x,y): return np.stack([map_coordinates(img[...,c],[y-.5-Y0,x-.5-X0],order=1,mode='nearest') for c in range(3)],-1)
card1=[(372.6,273.0),(400,271.7),(421,270.9),(426.6,272.4),(430.4,275.6),(433.6,278.4),(430,278.9),(400,279.7),(379.6,279.9),(375.4,277.4)]
# 1) чиста маса под карта 1: продължава се дървото по посоката на дъските
hole=poly([(370.5,271.6),(400,270.2),(421,269.4),(428.5,270.6),(433,274.6),(438,278.8),(430,280.2),(400,280.6),(379,281),(373.5,278.6)])
sl=.46; ytop=270.0
wood=samp(C,xx-sl*(yy-(2*ytop-yy)),2*ytop-yy)      # огледално нагоре, по линията на дъската
w2=samp(C,xx-34,2*ytop-1-yy)                      # вдясно отгоре е лапата, затова дървото се взима по-отляво
ref=C[int(270-Y0):int(275-Y0),int(438-X0):int(446-X0)].reshape(-1,3).mean(0); src=C[int(263-Y0):int(269-Y0),int(388-X0):int(405-X0)].reshape(-1,3).mean(0)
k=np.clip((xx-396)/8,0,1)[...,None]; g=np.clip((xx-404)/34,0,1)[...,None]
wood=wood*(1-k)+w2*(1+(ref/src-1)*g)*k
# горе вдясно в ръба на дупката влиза лапата, затова там се слага чисто дърво и малко извън нея
fill=np.where((binary_dilation(hole>0,iterations=3)&(yy<276)&(xx>398)),1.0,hole)[...,None]
plate=C*(1-fill)+wood*fill
# 2) карта 2 цяла: взима се чистата карта 3 и се слага в перспективата на карта 2
Q3=[(398.6,290.2),(443,285.0),(469.5,290.6),(425.2,297.6)]; Q2=[(375.6,277.6),(421.5,272.4),(441.2,282.0),(395.2,287.6)]
Hm=homog(Q2,Q3); d=Hm[2,0]*xx+Hm[2,1]*yy+1; u=(Hm[0,0]*xx+Hm[0,1]*yy+Hm[0,2])/d; v=(Hm[1,0]*xx+Hm[1,1]*yy+Hm[1,2])/d
c2=samp(C,u,v); m2=poly(Q2)
plate2=plate*(1-m2[...,None])+c2*m2[...,None]
plate=C*(1-fill)+plate2*fill
m1=poly(card1)
# 3) лапата във всеки кадър
def paw(n):
    f=V[n,Y0:Y1,X0:X1].astype(np.float32); L=f@np.array([.3,.59,.11],np.float32)
    b=L<78; b[:, :95]=False                          # купчината е вляво
    b=binary_opening(b,np.ones((3,3))); lab,_=label(b); keep=np.unique(lab[:12][lab[:12]>0]); b=np.isin(lab,keep)
    b=binary_fill_holes(binary_dilation(b)); 
    return f,G(b.astype(np.float32),.6)
tip={}
for n in range(104,134):
    f,a=paw(n); ys,xs=np.where(a[10:29]>.5); tip[n]=float(np.percentile(xs,1))+X0 if len(xs) else None
print({k:round(v,1) if v else v for k,v in tip.items()})
# 4) движението: стои до допира, върви с лапата, накрая се плъзга и спира
N0,N1,START=110,123,-36.0; off={}
base=np.mean([tip[N0-1],tip[N0],tip[N0+1]])
for n in range(79,148):
    if n<=N0: off[n]=START
    elif n<=N1: off[n]=max(off[n-1],START+(np.mean([tip[k] for k in (n-1,n,n+1)])-base))
v0=(off[N1]-off[N1-3])/3; rest=-off[N1]; T=max(6,min(16,2*rest/max(v0,.5)))
for n in range(N1+1,148):
    t=min(1,(n-N1)/T); off[n]=off[N1]+rest*(1-(1-t)**2)
END=next(n for n in range(N1,148) if off[n]>-.05)
print('плъзгане',{n:round(off[n],1) for n in range(108,END+1,2)},'край',END)
XL,XR=372.6,436.
for n in range(79,END+1):
    f,a=paw(n); s=off[n]/START; dx=off[n]
    zone=hole if n<104 else np.maximum(hole,poly([(360,270.5),(395,269.3),(400,270.2),(421,269.4),(428.5,270.6),(433,274.6),(438,278.8),(430,280.6),(400,281),(378,281.4),(362,280)]))
    zone=G(zone,.5)[...,None]
    o=f*(1-zone)+plate*zone
    # карта 1 на новото място
    sx=xx-dx; uu=np.clip((sx-XL)/(XR-XL),0,1); a0,b0=7.6*s,2.6*s
    sy=yy-(a0+(b0-a0)*uu)
    tex=samp(C,sx,sy); al=map_coordinates(m1,[sy-.5-Y0,sx-.5-X0],order=1,mode='constant')
    if s>.01:
        sh=map_coordinates(m1,[sy-.5-Y0-1.9,sx-.5-X0+.6],order=1,mode='constant'); o*=1-(.38*min(1,s*3)*G(sh,.9)*(1-al))[...,None]
    o=o*(1-al[...,None])+tex*al[...,None]
    if n>=100:
        cs=np.roll(np.roll(a,2,0),0,1); near=np.clip(1-abs(n-116)/12,0,1)
        o*=1-(.30*near*G(cs,1.2)*al)[...,None]
        o=o*(1-a[...,None])+f*a[...,None]
    fade=1.0 if n<END-2 else (END+1-n)/3.
    out=f*(1-fade)+o*fade
    R[n,Y0:Y1,X0:X1]=np.clip(out+.5,0,255).astype(np.uint8)
np.save(DST,R); print('готово')
