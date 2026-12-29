"""Puppies, клип 15: усмихнатите дъгички на героя (кадри 99-134) стават обикновени овални очи. v.npy -> e.npy"""
from skin import *
v=np.load('v.npy'); T=range(99,135); SY={99:.6,100:.6,133:.6,134:.6}
ref=v[90].astype(float); N0=(168.2,145.2); S=sprite(ref,*N0,7.5,8.); F0=(210.5,147.2)
near={}
for t in T:
    q=comp(v[t],(150,130,194,162),105)[0]; near[t]=np.array([(q[1]+q[2])/2,(q[3]+q[4])/2])
K=dict(zip([99,101,105,111,116,117,120,121,122,123,125,127,129,131,133,134],[(43.5,1.2),(42.3,1.5),(42.5,2),(42.5,1.5),(42.3,1.5),(46.5,2),(46.4,2),(43.2,1.5),(43.2,1.5),(40.8,1.4),(40.6,1.4),(41.7,1.5),(42,1.5),(42.3,1.5),(42.4,1),(41.9,1)]))      # далечното око спрямо близкото, измерено
O=np.stack([np.interp(list(T),list(K),[K[k][j] for k in K]) for j in (0,1)],1); dark=np.array([44.,40.,36.])
o=v.copy()
for i,t in enumerate(T):
    f=v[t].astype(float); n=near[t]; sy=SY.get(t,1.); fx,fy=n+O[i]
    f=clean(f,el(n[0],n[1],11.5,7.))
    hole=el(fx,fy,4.8,6.5)&(xx<fx+(2.6 if t>120 else 4.8)); l=f.mean(2); hole&=binary_dilation(l<150,iterations=2); f=clean(f,hole) if hole.sum()>8 else f
    f=put(f,S,N0,n[0],n[1]+.3,sy=sy)
    z=4; b=np.mgrid[0:40*z,0:30*z]/z; Y,X=b[0]+int(fy)-20,b[1]+int(fx)-15; tilt=(Y-fy)*.10; a=((((X-fx-tilt)/2.0)**2+((Y-fy-.3)/(6.2*sy))**2)<=1).astype(float).reshape(40,z,30,z).mean((1,3))
    s=(slice(int(fy)-20,int(fy)+20),slice(int(fx)-15,int(fx)+15)); a=gaussian_filter(a,.45)[...,None]; f[s]=f[s]*(1-a)+dark*a
    o[t]=np.clip(np.rint(f),0,255)
np.save('e.npy',o); Q=(97,99,101,104,108,112,115,118,121,124,127,130,132,134,136,138)
save(sheet([z[t,115:185,140:245] for z in (v,o) for t in Q[:8]],8),'ea.png',2.1); save(sheet([z[t,115:185,140:245] for z in (v,o) for t in Q[8:]],8),'eb.png',2.1)
