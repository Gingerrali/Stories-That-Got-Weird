import numpy as np,cv2
Z=np.load('plate.npz'); p=Z['plate'].copy(); h=Z['hole']
# plate coords: row=y-170, col=x-40.  sand rows: replace grey/blue leftovers with sand from the left
B,R=p[...,0],p[...,2]
bad=np.zeros(h.shape,bool); bad[88:140,20:75]=(R-B)[88:140,20:75]<27
bad[70:90,42:75]=True          # curb + grass next to the body: extend from the left
bad|=h&(np.arange(180)[:,None]>45)
bad=cv2.dilate(bad.astype(np.uint8),np.ones((3,3),np.uint8))>0
bad[:,:20]=False
q=p.copy()
for y in range(46,150):
    for x in range(20,80):
        if bad[y,x]:
            for s in (14,20,26,8,32,38,44,50):
                xs=x-s; ys=y+s*0.085 if y<92 else y       # curb rises to the right
                if xs<3: continue
                y0=int(np.floor(ys)); f=ys-y0
                if not bad[y0,xs] and not bad[y0+1,xs]:
                    q[y,x]=p[y0,xs]*(1-f)+p[y0+1,xs]*f; break
np.savez('plate.npz',plate=q,hole=h)
cv2.imwrite('plate_h.png',cv2.resize(q[45:145,5:80].astype(np.uint8),None,fx=8,fy=8,interpolation=cv2.INTER_NEAREST))
q8=np.clip(q,0,255).astype(np.uint8); m=cv2.medianBlur(q8,5).astype(np.float32)
o=(np.abs(q-m).max(-1)>11); o[:88]=False; o[:,:36]=False; o[:,75:]=False
o=cv2.dilate(o.astype(np.uint8),np.ones((3,3),np.uint8))>0
q[o]=m[o]
np.savez('plate.npz',plate=q,hole=h)
