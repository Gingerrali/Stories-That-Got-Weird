from fx import *
o=np.load('a20.npy').copy()
for i in range(4):
    z=np.load(f'part{i}.npz'); o[z['f']-1]=z['o']
np.save('o20.npy',o); g=o[115:].astype(np.float32); d=np.abs(np.diff(g,axis=0))
print('стена:',np.round(d[:,60:200,20:110].mean((1,2,3)),1).max(),' най-големи скокове:',sorted([(round(float(x),1),i+117) for i,x in enumerate(d.mean((1,2,3)))])[-6:])
save(grid([o[f-1] for f in (118,150,192,202)],2),'v/n0.png',1)
save(grid([o[f-1][130:290,170:510] for f in (175,180,182,183,184,186,203,204,205,207,209,211)],3),'v/n2.png',1.4)
