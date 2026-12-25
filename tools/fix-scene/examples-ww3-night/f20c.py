src=open('f20a.py').read().split("def front")[0]; exec(src)
from scipy.ndimage import minimum_filter, binary_dilation
def arm(f,raw=False):
    I=gf(a[f-1],(.4,.4,0)); g=np.median((I/np.maximum(B,8))[195:207,232:262].reshape(-1,3),0); Bg=B*np.clip(g,.8,1.1)
    bg=np.full((H,W),1e9,np.float32)                     # разлика с фона, като фонът може да мърда с пиксел
    for dy in (-1,0,1):
        for dx in (-1,0,1): bg=np.minimum(bg,np.abs(I-np.roll(Bg,(dy,dx),(0,1))).max(2)+1.5*(abs(dx)+abs(dy)))
    L=I.mean(2); sat=I.max(2)-I.min(2); warm=I[...,0]-I[...,2]
    fg=np.maximum(0,105-L)*1.2+np.maximum(0,sat-22)*1.6+np.maximum(0,warm-8)*1.5+6
    u=np.log((bg+3)/fg); u=gf(np.clip(u,-2,2),1.0); m=u>0
    m[:,:200]=False; m|=(xx>434)&(yy>205); m[(yy>268)&(xx<360)]=False
    m=binary_opening(m,np.ones((3,3))); L2,n=label(m); m=L2==L2[240,438]; m=binary_fill_holes(m)
    return m
if __name__=='__main__':
    ims=[]
    for f in (116,170,172,174,175,176,177,178,180,182,186,194,200,203,205,206,207,208,209,210,211,212,213,215):
        m=arm(f); I=a[f-1].copy(); e=m^binary_erosion(m); I[e]=(255,0,0); ims.append(I[165:285,225:445])
    save(grid(ims,4),'v/mask3.png',2)
    z=[]
    for f in range(204,216):
        I=np.repeat(np.repeat(a[f-1][175:270,215:305],4,0),4,1).copy()
        for x in range(220,305,10): I[::4,(x-215)*4]=(255,255,0) if x%50 else (255,0,0)
        for y in range(180,270,10): I[(y-175)*4,::4]=(255,255,0) if y%50 else (255,0,0)
        z.append(I)
    save(grid(z,4),'v/lid.png',1)
