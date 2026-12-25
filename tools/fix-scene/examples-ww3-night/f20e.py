exec(open('base20.py').read())
from scipy.ndimage import binary_opening, binary_closing, label
sm=lambda x,s,w=None: gf(x,(s,s,0)) if w is None else gf(x*w[...,None],(s,s,0))/(gf(w,s)[...,None]+1e-4)
day=np.median(a[122:160],0); ngt=np.median(a[224:236],0); end=a[239]
w=np.ones((H,W),np.float32); w[150:320,90:300]=0; w[205:300,262:432]=0; w[0:60,285:355]=0; w=gf(w,3)*(gf(w,3)>.6)
k=np.clip(gf(w,16)*6,0,1)[...,None]
def own(d): q=np.log((ngt+3)/(d+3)); return np.exp(sm(q,16,w))*k+np.exp(sm(q,45,w))*(1-k)     # колко по-тъмна е нощта, място по място
G=own(day)
bulb=gf(np.clip(1.6-np.hypot((xx-320)/13,(yy-26)/18),0,1),1.5)
Q0=[(125,181),(180.4,175.8),(195,255),(140.8,292.5)]
SCR={116:Q0,193:Q0,196:[(141.7,178.8),(195.8,175.8),(198,255),(141.7,289)],198:[(154.6,178.8),(204.6,175.8),(198.3,258),(144,290)],200:[(165.8,184),(215.8,176.7),(199,257),(147,285)],
201:[(174.6,186),(222.5,178),(198.8,257),(147.5,285)],202:[(185.4,188.3),(227,180),(198,257),(148,286)],203:[(196,188.3),(233.8,182),(198.3,255),(148.3,285)],204:[(207.5,193.8),(240.8,186.7),(197,260.4),(155.4,291.7)],
205:[(214,200),(247.5,190.8),(197.5,260),(153.8,289.6)],206:[(223,206),(252,195),(198,260),(152,289.6)],207:[(227.5,216.7),(252.5,204),(198,260),(150,291.7)]}
KF=sorted(SCR); _s={}
def screen(f):
    if f>207: return np.zeros((H,W),np.float32)
    q=np.array([[np.interp(f,KF,[SCR[v][i][j] for v in KF]) for j in (0,1)] for i in range(4)]); key=q.tobytes()
    if key not in _s: _s.clear(); _s[key]=gf(poly(q),.7)
    return _s[key]
def lit(f): return float(np.interp(f,[197,199,201,203,205,207,209,211],[1,.95,.82,.62,.38,.18,.05,0]))
HEAD=np.load('head.npy').astype(np.float32); wall=gf(clean,(.6,.6,0)); AMP=1.4; LIFT=1.2; tint=np.array([1.0,.965,.90],np.float32)
def glow(f,I):
    cx,cy,r=HEAD[f-116]; r=r-1.0
    dx,dy=(xx-cx)/r,(yy-cy)/r; rr2=dx*dx+dy*dy; nz=np.sqrt(np.clip(1-rr2,0,1)); disc=np.clip((1-np.sqrt(rr2))*r+.5,0,1)
    L=np.array([-.92,.24,.32]); L/=np.linalg.norm(L); lam=lambda p,q,c:np.clip((p*L[0]+q*L[1]+c*L[2]+.22)/1.22,0,1)
    bx=np.clip((xx-(cx+2))/43,-1,1); body=lam(bx,0*bx,np.sqrt(1-bx*bx))
    J=gf(I,(.6,.6,0)); Lm=J.mean(2); sat=J.max(2)-J.min(2); wh=(Lm>95)&(sat<48); tile=(J[...,1]-J[...,0]>7)&(J[...,1]-J[...,2]>-1); wh=wh&~tile
    bm=wh&(yy>212)&(xx>355)&(xx<508)&(yy<342)
    ar=wh&(np.abs(J-wall).max(2)>16)&(yy>140)&(yy<272)&(xx>166)&(xx<430)&~((xx<228)&(yy>214)); ar=binary_opening(ar,np.ones((3,3)))
    if f<=207:
        q=np.array([[np.interp(f,KF,[SCR[v][i][j] for v in KF]) for j in (0,1)] for i in range(4)]); top=q[0,1]+(xx-q[0,0])*(q[1,1]-q[0,1])/(q[1,0]-q[0,0]); ar&=~((xx<q[1,0]+3)&(yy>top-3))
    ll,nn=label(ar); zz=np.bincount(ll.ravel()); ar=binary_fill_holes(np.isin(ll,[q for q in range(1,nn+1) if zz[q]>350])); yy9,xx9=np.mgrid[-8:9,-8:9]; pad=np.pad(ar,10); ar=ar|(binary_closing(pad,yy9**2+xx9**2<=66)[10:-10,10:-10]&(J.mean(2)>88)&(sat<40)&~tile)
    bm=np.clip(gf((bm|ar).astype(np.float32),1.0)*1.6-.6,0,1); am=masks(f)[0]*np.clip((yy-210)/3,0,1)*np.clip((264-yy)/2,0,1)*((xx>228)&(xx<440)); in_=(yy>=213)&(yy<=262)&(xx>228)&(xx<430); bm=np.where(in_,am,np.maximum(bm,am)); disc=np.where((yy>=209)&(yy<=262)&(xx>228)&(xx<430),np.minimum(disc,masks(f)[0]),disc)
    fall=1/(1+(np.hypot(xx-172,(yy-228)*1.1)/165)**2); front=np.clip((yy-262)/8,0,1)*np.clip((xx-128)/20,0,1)
    base=.10*np.clip((xx-190)/40,0,1)+.55*front*(1-np.clip((xx-470)/80,0,1))
    wv=base*(1-bm)+bm*np.where(xx<415,.6,body); wv=wv*(1-disc)+disc*lam(dx,dy,nz)*1.25
    return gf(wv*fall,.6)
def night(f):
    I=fix(f)
    if f>=224: O=I
    elif f>=216: O=I*own(a[f-1])
    else:
        q=float(np.clip((f-203)/6,0,1)); gain=G if q==0 else G*(1-q)+own(a[f-1])*q
        lf=lit(f); sc=screen(f)[...,None]
        if lf>0: gain=gain+(AMP*lf*glow(f,I))[...,None]*tint
        gain=np.minimum(gain,1.0); O=I*(gain*(1-sc)+1.04/LIFT*sc)
    if f==209: ln=poly([(219,241.5),(262,209.5),(263,211),(220,243.5)])[...,None]; O=O*(1-ln)+np.array([20,22,24.])*ln
    return np.minimum((O*(1-bulb[...,None])+end*bulb[...,None])*LIFT,255)
