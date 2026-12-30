from lk import *
z=np.load(S+'plates.npz'); A0=z['A0']; tk=np.array([0,30,50,70,95,102]); sx=np.polyfit(tk,[29,20,17,10,0,-1.5],2); sy=np.polyfit(tk,[-6,-5,-4,-3,-1,-.8],2)
bx=[(232,316,0,48),(236,262,142,158),(262,292,150,190)]; out=[]
for t in range(0,103,3):
    ks,M,C,c,e=track(A0,bx,[t],[0,0,np.polyval(sx,t),0,0,np.polyval(sy,t)],smooth=0,sig=6); out.append(np.r_[M[0],e[0]])
o=np.array(out); print(np.c_[range(0,103,3),o.round(1)][::3]); ks=np.arange(0,103,3); w=1/np.maximum(o[:,6],1)**2; C=np.stack([np.polyval(np.polyfit(ks,o[:,j],2,w=w),ks) for j in range(6)],1); r=o[:,:6]-C; print('откл.',np.abs(r).max(0).round(1),np.median(abs(r),0).round(2)); print(C[::6].round(1),c); np.save(S+'tr_steps.npy',np.r_[C,[list(c)+[0]*4]])
