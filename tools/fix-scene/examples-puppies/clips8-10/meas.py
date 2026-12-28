from load import *
from scipy.ndimage import label
import sys
def comp(im,box,thr):
    x0,y0,x1,y1=box; l=im[y0:y1,x0:x1].astype(float).mean(2); lb,n=label(l<thr); r=[]
    for k in range(1,n+1):
        ys,xs=np.where(lb==k)
        if len(ys)>=12: r.append((len(ys),x0+xs.min(),x0+xs.max(),y0+ys.min(),y0+ys.max()))
    return sorted(r,key=lambda t:-t[0])
if __name__=='__main__':
    a=np.load('v8.npy',mmap_mode='r'); print('клип 8: лява / дясна')
    for i in list(range(154,180)): print(i,comp(a[i],(235,95,300,160),110)[:1],comp(a[i],(350,100,415,165),110)[:1])
    c=np.load('v10.npy',mmap_mode='r'); print('клип 10: мъж ляво, мъж дясно, жена')
    for i in range(168,240): print(i,[tuple(map(int,t)) for b in ((355,118,410,175),(440,105,505,170)) for t in comp(c[i],b,115)[:1]],[tuple(map(int,t)) for t in comp(c[i],(185,125,250,178),115)[:2]])
