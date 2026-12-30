"""Клип 29: очертанието на главата (окръжност) във всеки кадър и мястото на картинката със слушалката спрямо него -> pose.npz
   FOX_WORK=<папка> python clip29_2_head.py"""
import sys,numpy as np
from scipy.optimize import least_squares
from clip26_common import *
import clip29_1_track as T
V=np.load(W+'V.npy')
def arc(n,cx,cy,R,angs,rng):
    g=nd.gaussian_filter(V[n].astype(np.float32).mean(2),.8); r=np.arange(R*(1-rng),R*(1+rng),.25); P=[]
    for a in np.deg2rad(angs):
        x,y=cx+r*np.cos(a),cy+r*np.sin(a)
        if x.min()<2 and x[np.argmin(abs(r-R))]<2: continue
        ok=(x>1)&(x<638)&(y>1)&(y<358); v=nd.map_coordinates(g,[y,x],order=1,mode='nearest'); d=-np.gradient(nd.gaussian_filter1d(v,2)); d[~ok]=0; i=d.argmax()
        if d[i]>1.2: P.append((x[i],y[i]))
    return np.array(P)
A=np.r_[np.arange(150,201,3),np.arange(-14,31,3)]
def track(n0,g,M,rng):
    """Височината на центъра идва от следенето на лицето, ширината и мястото наляво-надясно: от двата края на главата."""
    out={}; c=np.array(g,float)
    for n in rng:
        c[1]=app(M[n],*g[:2])[1]
        for k in range(3):
            P=arc(n,*c,A,.10 if n==n0 and k==0 else .06); s=least_squares(lambda q:np.hypot(P[:,0]-q[0],P[:,1]-c[1])-q[1],c[[0,2]],loss='soft_l1',f_scale=.7); c[[0,2]]=s.x
        out[n]=(*c,np.abs(s.fun).mean(),len(P))
    return out
M1,M2=mats('head'),mats('head2'); a=track(0,(203,118,103),M1,range(0,167)); b=track(182,(139,83,76),M2,range(182,240)); b.update(track(182,(139,83,76),M2,range(182,166,-1)))
C=np.array([{**a,**b}[n] for n in range(240)]); print('кадър 0',C[0].round(1),'| 60',C[60].round(1),'| 166',C[166].round(1),'| 167',C[167].round(1),'| 239',C[239].round(1)); print('най-голяма грешка',C[:,3].max().round(2),'най-малко точки',C[:,4].min())
for s in (slice(0,167),slice(167,240)): print('трепт',np.abs(np.diff(C[s,:3],2,axis=0)).max(0).round(2)); C[s,:3]=nd.gaussian_filter1d(nd.median_filter(C[s,:3],(5,1),mode='nearest'),1.6,axis=0,mode='nearest')
# къде стои картинката от кадър 0 върху кадър 182: главата (по косата и бузата) и тялото (по раменете)
T.load(); G=T.G; s=C[182,2]/C[0,2]
def fit(box,p0,skip=None):
    p,c,e=T.step(G[0],G[182],box,np.array(p0,float),skip); return p,c,e
def init(box,s,c0,c1):
    cx,cy=(box[2]+box[3])/2,(box[0]+box[1])/2; return [100*(s-1),0,c1[0]+s*(cx-c0[0])-cx,c1[1]+s*(cy-c0[1])-cy]
hb=(60,215,96,200); bb=(228,345,128,275); h=fit(hb,init(hb,s,C[0,:2],C[182,:2])); 
best=min((fit(bb,[100*(k-1),0,dx,dy]) for k in (.68,.73,.78) for dx in (-85,-75,-65) for dy in (-75,-65,-55)),key=lambda r:r[2]); print('глава 0->182',h[0].round(2),h[2],'мащаб по окръжността',round(s,3)); print('тяло 0->182',best[0].round(2),round(best[2],2))
np.savez(W+'pose.npz',C=C,h=h[0],hc=h[1],b=best[0],bc=best[1])
