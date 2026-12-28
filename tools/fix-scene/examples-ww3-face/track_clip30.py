from load import *
from scipy import ndimage as nd
from scipy.interpolate import RBFInterpolator
v=np.load('v30.npy'); yy,xx=np.mgrid[0:360,0:640].astype(float)
el=lambda cx,cy,rx,ry:((xx-cx)/rx)**2+((yy-cy)/ry)**2<1
def skin(o,mask,near=8):
    L=o.mean(2); bad=nd.binary_dilation(L<95,np.ones((3,3)),iterations=2)
    ring=nd.binary_dilation(mask,iterations=near)&~nd.binary_dilation(mask,iterations=1)&~bad; p=np.argwhere(ring); q=np.argwhere(mask)
    f=RBFInterpolator(p.astype(float),o[p[:,0],p[:,1]],kernel='thin_plate_spline',smoothing=20.); r=o.copy(); r[q[:,0],q[:,1]]=f(q.astype(float)); return r
if __name__=='__main__':
    # rough centres, linear between hand-read frames
    K=[120,123,125,131,152,176,239]; NX=[181.8,191.7,196,199.7,203,199.1,208.3]; NY=[133.7,127.8,124.1,120.3,121.9,124.1,127.5]; FX=[242.4,251.2,255,256.8,258.6,252.4,259]; FY=[134.9,130.2,127,125,126.4,122.5,128]
    T=[]
    for i in range(120,240):
        o=v[i].astype(float); r=[]
        for X,Y in((NX,NY),(FX,FY)):
            cx,cy=np.interp(i,K,X),np.interp(i,K,Y); far=X is FX; m=el(cx,cy,13 if not far else 11.5,13)|el(cx+(4 if not far else -4),cy-8,12 if not far else 10,9); s=skin(o,m,6)
            q=np.where(m,o.mean(2)/s.mean(2),1); b=nd.binary_opening(q<(.62 if not far else .84),np.ones((3,3))); l,n=nd.label(b)
            if not n: r+= [np.nan]*5; continue
            A=nd.sum(b,l,range(1,n+1)); k=1+int(np.argmax(A)); c=nd.center_of_mass(l==k); sl=nd.find_objects(l==k)[0]; r+=[c[1],c[0],A.max(),sl[0].stop-sl[0].start,sl[1].stop-sl[1].start]
        T.append(r); print(i,np.round(r,1).tolist())
    np.save('t30.npy',np.array(T))
