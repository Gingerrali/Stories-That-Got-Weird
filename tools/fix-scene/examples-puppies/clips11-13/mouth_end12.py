"""Puppies, клип 12: в последните кадри устата на служителката се отваря без звук. Връща се затворената уста от последния чист кадър. o12.npy -> o12b.npy"""
from skin import *
from scipy.ndimage import shift
o=np.load('o12.npy'); G=(slice(120,160),slice(262,319)); E=(slice(80,130),slice(205,270))
def blob(t,b,thr=90):
    l=o[t][b].astype(float).mean(2)<thr; y,x=np.where(l); return y.mean()+b[0].start,x.mean()+b[1].start,y.max()-y.min()+1
H={t:blob(t,G)[2] for t in range(222,240)}; print('височина на устата:',H)
ref=max(t for t in H if H[t]<=min(H.values())+1 and all(H[q]<=min(H.values())+1 for q in range(max(222,t-3),t+1))); T=[t for t in range(ref+1,240)]; print('чист кадър',ref,'сменени',T)
n=o.copy(); ry,rx,_=blob(ref,E); my,mx,_=blob(ref,G)
for t in T:
    y,x,_=blob(t,E); d=(y-ry,x-rx,0); s=shift(o[ref].astype(float),d,order=1,mode='nearest'); a=np.clip((1.25-np.sqrt(((xx-mx-d[1])/24)**2+((yy-my-d[0]-1)/14)**2))*4,0,1)[...,None]
    ring=(a[...,0]>.05)&(a[...,0]<.9); s+=np.median(o[t][ring].astype(float)-s[ring],0); n[t]=np.clip(np.rint(o[t]*(1-a)+s*a),0,255); print(t,'отместване',round(d[0],2),round(d[1],2))
np.save('o12b.npy',n); save(sheet([z[t,60:200,170:350] for z in (o,n) for t in range(232,240)],8),'m.png',1.2)
