from lk import *
A0=plate('plateA_old.jpg'); ts=list(range(95,102,3))+[]; 
import time; t0=time.time()
for name,bx in {'стена':[(0,95,178,300),(0,140,318,440),(0,150,470,545),(0,120,600,638)],'стъпала':[(236,318,0,72)],'под':[(285,358,200,330)]}.items():
    ks,M,C,c,e=track(A0,bx,range(102,-1,-3),[0,0,-1.5,0,0,-1]); print(name,'грешка',e.min().round(1),e.max().round(1),'от кривата',np.abs(M-C).max(0).round(2)); print('   t=0',M[0].round(2),' t=51',M[len(M)//2].round(2),' t=102',M[-1].round(2)); np.save(S+f'tr_{name}.npy',np.r_[C,[list(c)+[0]*4]])
print(round(time.time()-t0,1),'сек')
