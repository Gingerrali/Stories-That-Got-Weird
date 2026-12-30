# чистата рогозка (кадър 118) -> кадър t, по пръстен около мястото на пантофката
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
from common import *
z=np.load(S+'plate.npz'); PL=nd.gaussian_filter(z['o'],(.9,.9,0)); K=int(z['K'])
mk=samp(MRb,R[K])>.5; rg=nd.binary_dilation(mk,iterations=16)|mk; rg&=(yy>286)&(yy<356)&(xx<628); rg[:, :385]=False
ys,xs=np.nonzero(rg); sel=(ys%2==0)&(xs%2==0); P=np.stack([xs[sel],ys[sel]],1).astype(float); C=np.array([470.,312.])
ref=np.stack([nd.map_coordinates(PL[...,c],[P[:,1],P[:,0]],order=1) for c in range(3)],1)
def run(ks):
    q=np.zeros(6); pv=[q,q]; out={}
    for t in ks:
        f=np.asarray(V[t],np.float32); J=nd.gaussian_filter(f,(.9,.9,0)); bad=nd.binary_dilation(red(J)|(J.mean(-1)<50),iterations=4).astype(np.float32)
        g=q+(pv[1]-pv[0])*.8; 
        def cost(q,full=False):
            dx,dy=P[:,0]-C[0],P[:,1]-C[1]; x=(1+q[0])*dx+q[1]*dy+C[0]+q[2]*50; y=q[3]*dx+(1+q[4])*dy+C[1]+q[5]*50
            ok=(x>1)&(x<W-2)&(y>1)&(y<H-2); w=ok*(1-np.minimum(1,nd.map_coordinates(bad,[y,x],order=1,mode='nearest')))
            d=(np.stack([nd.map_coordinates(J[...,c],[y,x],order=1,mode='nearest') for c in range(3)],1)-ref)*w[:,None]
            if full: return np.median(np.abs(d[w>.5])) if (w>.5).sum()>5 else -1,(w>.5).mean()
            return np.concatenate([d.ravel(),(q-g)*np.array([1,1,.12,1.6,1,.12])*900])
        q=least_squares(cost,g,loss='soft_l1',f_scale=8,diff_step=1e-3,max_nfev=25).x; pv=[pv[1],q]
        a=np.array([[1+q[0],q[1],0],[q[3],1+q[4],0],[0,0,1.]]); a[0,2]=C[0]+q[2]*50-a[0,0]*C[0]-a[0,1]*C[1]; a[1,2]=C[1]+q[5]*50-a[1,0]*C[0]-a[1,1]*C[1]
        out[t]=(a,q.copy())+cost(q,True)
    return out
if __name__=='__main__':
    B={}
    with ProcessPoolExecutor(2) as ex:
        for o in ex.map(run,[range(K,240),range(K-1,48,-1)]): B.update(o)
    ks=sorted(B); A=nd.gaussian_filter1d(np.stack([B[k][0] for k in ks]),1.2,axis=0,mode='nearest')
    np.save(S+'B.npy',np.array({k:A[i] for i,k in enumerate(ks)},dtype=object),allow_pickle=True)
    for k in ks[::11]: print(k,np.round(B[k][1]*[1,1,50,1,1,50],3),'ост %.1f дял %.2f'%B[k][2:])
