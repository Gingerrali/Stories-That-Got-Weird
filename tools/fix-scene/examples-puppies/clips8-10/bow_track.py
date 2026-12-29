"""къде е възелът на панделката в общия план (кадри 0-110)"""
from load import *
from scipy.ndimage import gaussian_filter,gaussian_filter1d
v=np.load('v.npy'); K={0:(443,167),54:(440,171.5),66:(439,175.6),100:(437.6,179)}
hp=lambda t:(lambda l:gaussian_filter(l,.6)-gaussian_filter(l,5))(v[t].astype(float).mean(2))
def patch(h,x,y): return h[y-6:y+17,x-14:x+13]
def ncc(a,b): a=a-a.mean();b=b-b.mean(); return (a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
T={k:patch(hp(k),int(round(x)),int(round(y))) for k,(x,y) in K.items()}; P=[];S=[]
for t in range(111):
    h=hp(t); best=(-1,)
    for k in K:
        gx,gy=[np.interp(t,sorted(K),[K[q][j] for q in sorted(K)]) for j in (0,1)]
        R=np.array([[ncc(patch(h,int(round(gx))+dx,int(round(gy))+dy),T[k]) for dx in range(-4,5)] for dy in range(-6,7)]); j=np.unravel_index(R.argmax(),R.shape)
        if R[j]>best[0]: best=(R[j],int(round(gx))+j[1]-4+K[k][0]-round(K[k][0]),int(round(gy))+j[0]-6+K[k][1]-round(K[k][1]),k)
    P.append(best[1:3]);S.append(best[0])
P=gaussian_filter1d(np.array(P,float),1.5,axis=0,mode='nearest'); np.save('knot.npy',P); print('най-слабо съвпадение',round(min(S),2),int(np.argmin(S))); print([(t,*np.round(P[t],1)) for t in range(0,111,6)])
