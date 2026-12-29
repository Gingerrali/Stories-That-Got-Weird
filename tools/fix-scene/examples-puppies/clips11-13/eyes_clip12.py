"""Puppies, клип 12: вежди и мигли вън; очите са пак прости овали от същия клип. v12.npy -> o12.npy"""
from skin import *
v=np.load('v12.npy')
# име: (кадри, център в първия кадър, полуоси, праг)
EYES={'wL':((57,119),(172,123),(7.4,7.4),120),'wR':((57,119),(221,129),(3.6,7.2),135),
      'hL':((119,171),(353,118),(5,10.5),120),'hR':((119,171),(443,111),(11.3,11.5),105),'gL':((119,171),(250,137),(11,10.6),105)}
def track(name):
    (a,b),(cx,cy),(rx,ry),thr=EYES[name]; M=[]
    for i in range(a,b):
        bx=(int(cx-rx-7),int(cy-ry-6),int(cx+rx+8),int(cy+ry+8)); r=[t for t in comp(v[i],bx,thr)]
        if r:
            _,x0,x1,y0,y1=r[0]; l=v[i][y0:y1+1,x0:x1+1].astype(float).mean(2)<thr; k=max(1,int(np.ceil(l.shape[0]*.55))); xs=np.where(l[-k:].any(0))[0]
            c=(x0+xs.min()+x0+xs.max())/2; h=y1-y0+1; w=xs.max()-xs.min()+1; M.append((c,y1,h,w)); cx=c; cy=y1-ry if h>1.4*ry else (y0+y1)/2-ry*.3
        else: M.append((np.nan,)*4)
    return np.array(M,float)
REF={'wL':(40,(161.5,126.0)),'wR':(40,(214,128)),'hL':(150,None),'hR':(155,None),'gL':(155,None)}
FULL={'wL':14.5,'wR':14.5,'hL':23.,'hR':25.,'gL':22.}      # пълната височина на окото
AX={'wL':(7.3,7.3),'wR':(3.3,7.3),'hL':(5.6,11.6),'hR':(12.4,12.4),'gL':(11.2,11.0)}
def fill2(im,hole):
    'гладка кожа върху дупката, вързана здраво за чистата кожа около нея'
    ring=binary_dilation(hole,iterations=4)&~hole; l=im.mean(2); s=ring&(np.abs(l-np.median(l[ring]))<22); m=hole|s; ys,xs=np.where(m)
    b=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)); mm=m[b]; idx=-np.ones(mm.shape,int); n=mm.sum(); idx[mm]=np.arange(n); R=[]
    for a,c in ((idx[:,:-1],idx[:,1:]),(idx[:-1],idx[1:])):
        ok=(a>=0)&(c>=0); r=np.arange(ok.sum()); R.append(sp.csr_matrix((np.r_[np.ones(len(r)),-np.ones(len(r))],(np.r_[r,r],np.r_[a[ok],c[ok]])),shape=(len(r),n)))
    G=sp.vstack(R); w=np.where(s[b][mm],1.5,1e-7); lu=splu((G.T@G+sp.diags(w)).tocsc()); o=im.copy(); q=o[b]
    for c in range(3): z=lu.solve(w*q[...,c][mm]); t=q[...,c]; t[mm]=np.where(hole[b][mm],z,t[mm])
    return o
def clean2(o,h):
    s=fill2(o,h); a=np.clip(gaussian_filter(h.astype(float),.7)*1.6-.3,0,1)*binary_dilation(h); a=a[...,None]; return o*(1-a)+s*a
def seg(x0,y0,x1,y1,r):
    dx,dy=x1-x0,y1-y0; u=np.clip(((xx-x0)*dx+(yy-y0)*dy)/(dx*dx+dy*dy),0,1); return np.hypot(xx-x0-u*dx,yy-y0-u*dy)<=r
def head(i,cx,cy,side):
    'край на бялата глава към стената (стената е жълтеникава)'
    im=v[i].astype(float); d=gaussian_filter(im[...,0]-im[...,2],.6); P=[]
    for y in range(int(cy)-22,int(cy)+16):
        r=range(int(cx)+16,int(cx)+1,-1) if side>0 else range(int(cx)-20,int(cx)-1)
        e=[x for x in r if d[y,x]<16]; w=d[y,r[0]]>18
        if w and e: P.append((y,e[0]))
    if len(P)<10: return np.ones((360,640),bool)
    P=np.array(P,float); c=np.polyfit(P[:,0]-cy,P[:,1],2); k=np.abs(np.polyval(c,P[:,0]-cy)-P[:,1])<1.5; c=np.polyfit(P[k,0]-cy,P[k,1],2) if k.sum()>8 else c
    e=np.polyval(c,yy-cy); return xx<e-1.6 if side>0 else xx>e+1.6
def symm(S,cx,cy,mode):
    X=2*cx-xx; Y=yy if mode=='x' else 2*cy-yy; m=np.stack([map_coordinates(S[...,k],[Y,X],order=1,mode='constant',cval=1.) for k in range(3)],-1)
    w=(xx<cx).astype(float) if mode=='x' else np.clip((cy-3.5-yy)/4,0,1); return S*(1-w[...,None])+m*w[...,None]
from scipy.ndimage import binary_opening
def main(T=None):
    out=v.astype(np.float32).copy(); S={}; TR={}
    for n in EYES:
        M=track(n); ok=~np.isnan(M[:,0]); M=np.stack([np.interp(np.arange(len(M)),np.where(ok)[0],M[ok,c]) for c in range(4)],1)
        if n=='wR': M[0]=(217.5,132,2.6,5); M[1]=(219,133.5,2.6,5)      # затворено око, по-малко от прага
        TR[n]=M
        f,c=REF[n]; a=EYES[n][0][0]; ax=AX[n]
        if c is None: q=M[f-a]; c=(q[0],q[1]+.5-ax[1])
        else:
            bx=(int(c[0]-ax[0]-6),int(c[1]-ax[1]-6),int(c[0]+ax[0]+7),int(c[1]+ax[1]+7)); r=comp(v[f],bx,EYES[n][3])[0]; c=((r[1]+r[2])/2,(r[3]+r[4])/2)
        q=sprite(v[f].astype(float),*c,*ax); q={'gL':lambda:symm(q,*c,'x'),'hL':lambda:symm(q,*c,'p')}.get(n,lambda:q)(); S[n]=(q,(*c,*ax))
    for n in EYES:
        (a,b)=EYES[n][0]; M=TR[n]; ax=AX[n]; F=FULL[n]; H=M[:,2]
        sy=np.where(H<.86*F-(1.5 if n[0]=='w' else 0),np.clip(H/F,.13,1),1.); op=sy==1
        cy=np.where(op,M[:,1]+.5-ax[1],M[:,1]+.5-ax[1]*sy); cx=M[:,0]; sm=lambda q:np.where(op,gaussian_filter1d(q,.7,mode='nearest'),q); cx,cy=sm(cx),sm(cy)
        top=np.interp(np.arange(len(H)),np.where(op)[0],cy[op])              # къде би бил центърът на отвореното око, и при мигане
        for j,i in enumerate(range(a,b)):
            if T is not None and i not in T: continue
            o=out[i].astype(float); l=v[i].astype(float).mean(2); x,h=cx[j],top[j]; keep=n[0]!='w' and sy[j]<(.25 if n=='gL' else .4)
            extra={'wL':seg(x-10,h-5,x+9,h-11,3.6),'wR':seg(x-6,h-13,x,h-5,3.6),'hL':seg(x-5,h-9,x+9,h-21,4.5),'hR':seg(x-15,h-20,x+20,h-11,6.5),'gL':seg(x-19,h-13,x-12,h+3,6.5)}[n]
            if n=='wR': extra&=yy>h-19
            if n in('hL','hR') and 134<=i<=142: q=(17,20) if n=='hR' else (7,12); extra|=(xx>x-q[0])&(xx<x+q[1])&(yy>h-22)&(yy<cy[j]+2)   # при мигане веждата слиза с клепача
            eyeh=el(x,cy[j],ax[0]+4,max(ax[1]*sy[j],2)+4)|el(x,h,ax[0]+4,ax[1]+4) if n[0]=='w' else el(x,cy[j],ax[0]+3.5,ax[1]*sy[j]+3.5)
            if keep: hole=extra&~binary_dilation(binary_opening(l<135,np.ones((1,9))),iterations=2)
            else: hole=eyeh|extra
            if n in('wR','hL'): hole=(hole&head(i,x,h,1 if n=='wR' else -1))|(el(x,cy[j],ax[0]+1.5,ax[1]*sy[j]+1.5)&(not keep))
            o=clean2(o,hole); out[i]=o if keep else put(o,*S[n],x,cy[j],sy[j])
    return np.clip(np.rint(out),0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1:
        T=[int(q) for q in sys.argv[1:]]; o=main(T); w=[t for t in T if t<119]; h=[t for t in T if t>=119]
        if w: save(sheet([z[t,95:160,140:235] for z in (v,o) for t in w],len(w)),'pw.png',2.6)
        if h: save(sheet([z[t,70:160,215:460] for t in h for z in (v,o)],4),'ph.png',1.7)
    else: np.save('o12.npy',main())
