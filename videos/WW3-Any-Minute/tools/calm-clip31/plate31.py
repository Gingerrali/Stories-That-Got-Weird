"""Клип 31: чиста стена без елемента под прозореца, за двете картини (кадри 0-140 и 141-239)."""
from lib import *
from scipy.ndimage import gaussian_filter as gf, binary_dilation as dil
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import splu
v=np.load(S+'v31.npy').astype(np.float32); H,W=360,640; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def grout(vl,hl,yr):
    """профил на фугите (0..1): vl = x на вертикалните, hl = точки (x,y) на хоризонталните"""
    g=np.zeros((H,W),np.float32)
    for x0 in vl: g=np.maximum(g,np.exp(-((X-x0)/0.85)**2))
    for pts in hl:
        yy=np.interp(X[0],[p[0] for p in pts],[p[1] for p in pts]); d=Y-yy[None]
        g=np.maximum(g,np.exp(-(d/0.95)**2)); g=np.where(np.abs(d+1.9)<2,g-0.45*np.exp(-((d+1.9)/0.8)**2),g)
    return g
def fill(P,hole,known,g,amp):
    """гладка светлина в дупката от познатата стена наоколо (без фугите) + фуги"""
    w=(known&~hole&(np.abs(g)<0.12)).astype(np.float32); s=2.2
    base=np.stack([gf(P[...,c]*w,s)/np.maximum(gf(w,s),1e-4) for c in range(3)],-1); ok=gf(w,s)>0.12
    ys,xs=np.where(hole); idx=-np.ones((H,W),int); idx[ys,xs]=np.arange(len(ys))
    A=lil_matrix((len(ys),len(ys))); b=np.zeros((len(ys),3))
    for k,(y,x) in enumerate(zip(ys,xs)):
        n=0
        for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
            q=(y+dy,x+dx)
            if idx[q]>=0: A[k,idx[q]]=-1; n+=1
            elif known[q] and ok[q]: b[k]+=base[q]; n+=1
        A[k,k]=n+1e-6
    sol=splu(A.tocsc()).solve(b); out=P.copy(); out[ys,xs]=sol+g[ys,xs,None]*amp
    return out
if __name__=='__main__':
    # картина 1: камерата и стената стоят
    A=np.median(v[0:141:2],0); h1=np.zeros((H,W),bool); h1[166:250,215:300]=True
    g1=grout([142.3,180.4,218.6,256.7,294.9,332.9],[[(100,173.2),(340,173.2)],[(100,213.2),(340,213.2)]],0)
    k1=np.zeros((H,W),bool); k1[140:250,166:308]=True; k1[196:250,304:]=False; k1[228:250,:176]=False
    # редовете при ръба на ваната: права линия между стената вляво и вдясно
    A2=A.copy(); L=A[:,205:213].mean(1); R=A[:,300:305].mean(1); t=((X[0]-209)/(302-209)).clip(0,1)[None,:,None]
    row=L[:,None]*(1-t)+R[:,None]*t; A2[249:255,215:300]=row[249:255,215:300]; kk=k1.copy(); kk[249:255,215:300]=True
    h1[249:]=False; P1=fill(A2,h1,kk,g1,np.array([5.5,6.5,6.0]))
    np.save(S+'P1.npy',P1); np.save(S+'P1o.npy',A)
    # картина 2: стената е най-тъмното, което се вижда в пиксела; кракът и главата минават пред нея
    V=v[188:213]; Ls=np.stack([gf(f.mean(2),0.7) for f in V]); mn=Ls.min(0); w=(Ls<mn+7)
    M=np.where(w[...,None],V,np.nan); P2=np.nanmedian(M,0); fg=(mn>98)&(Y>150)
    np.save(S+'P2o.npy',P2); np.save(S+'fg2.npy',fg)
    h2=np.zeros((H,W),bool); h2[158:250,142:237]=True; h2&=~fg
    g2=grout([101.4,146.3,187.3,225.5,262.3,295.8,326.5],[[(60,162.4),(146,163.6),(235,168.6),(300,169.7),(340,170)],[(60,208.6),(235,209.6),(340,210.6)]],0)
    k2=np.zeros((H,W),bool); k2[138:246,100:300]=True; k2&=~dil(fg,iterations=3); k2[244:]=False
    P2c=fill(P2,h2,k2,g2,np.array([5.5,6.5,6.0])); np.save(S+'P2c.npy',P2c); np.save(S+'g2.npy',g2)
    b=(125,265,130,340); enc(np.concatenate([np.concatenate([big(A,b,5,grid=False),big(P1,b,5,grid=False)],1),np.concatenate([big(P2,b,5,grid=False),big(P2c,b,5,grid=False)],1)],0),S+'plates.png')
