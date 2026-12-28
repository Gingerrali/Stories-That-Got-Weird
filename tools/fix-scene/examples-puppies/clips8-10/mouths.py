"""Puppies: устата на служителката се движи с гласа (клип 8); усмивката на жената е тъмна отвътре, без бяло и червено (клип 9). 0 кредита.
След eyes_lid.py 8 и 9:  python mouths.py 8 <клип8.mp4>  /  python mouths.py 9   ->  променя o8.npy и o9.npy"""
import sys,subprocess
from skin import *
from scipy.ndimage import binary_closing,binary_fill_holes
n=sys.argv[1]; v=np.load(f'v{n}.npy'); o=np.load(f'o{n}.npy').astype(np.float32)
if n=='8':
    a=np.frombuffer(subprocess.run([FF,'-v','error','-i',sys.argv[2],'-vn','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    L=np.array([20*np.log10(np.sqrt((a[i*2000:(i+1)*2000].astype(float)**2).mean())+1e-9) for i in range(240)])
    op=np.clip((L+32)/20,0,1); op=gaussian_filter1d(op,.6)                                              # колко е отворена устата = колко е силен гласът
    F=list(range(57,79))+list(range(102,112)); P={}
    for i in range(50,111):
        t=[q for q in comp(v[i],(400,85,475,135),95) if q[3]>104 and q[1]>405 and q[2]-q[1]>8]; P[i]=((t[0][1]+t[0][2])/2,(t[0][3]+t[0][4])/2) if t else P[i-1]
    X=np.array([P[i] for i in range(50,111)],float); X=gaussian_filter1d(X,1.,axis=0,mode='nearest')
    ref=v[95].astype(float); t=[q for q in comp(ref,(400,85,475,135),95) if q[3]>104][0]; R=((t[1]+t[2])/2,(t[3]+t[4])/2,(t[2]-t[1]+1)/2,(t[4]-t[3]+1)/2); S=sprite(ref,*R); print('образец',R)
    for i in F:
        if i>110 or op[i]<.12: continue
        cx,cy=X[i-50]; h=el(cx,cy,R[2]+4,5.5); s=.35+.65*op[i]; o[i]=put(clean(o[i].astype(float),h),S,R,cx,cy+.55*(s-.3)*R[3],s,1-.12*op[i])
    print('отваряне',[(i,round(float(op[i]),2)) for i in F])
if n=='9':
    for i in range(44,86):
        im=o[i].astype(float); l=im.mean(2); T=comp(im,(196,150,262,215),130); t=[q for q in T if q[2]-q[1]>12 and q[3]>158]
        if not t: continue
        m=np.zeros((360,640),bool); x0=min(q[1] for q in t); x1=max(q[2] for q in t); y0=min(q[3] for q in t); y1=max(q[4] for q in t); m[y0:y1+1,x0:x1+1]=(l<130)[y0:y1+1,x0:x1+1]
        f=np.zeros_like(m); X=np.array([x for x in range(x0,x1+1) if m[:,x].any()])                        # от горния до долния ръб на устата, колона по колона
        tb=np.array([(np.where(m[:,x])[0][0],np.where(m[:,x])[0][-1]) for x in X],float); th=tb[:,1]-tb[:,0]; big=np.array([np.median(th[max(0,j-4):j+5]) for j in range(len(X))])
        ok=(th>=.6*big)|(np.arange(len(X))<2)|(np.arange(len(X))>=len(X)-2)                                  # колона с изгубен ръб взема съседните
        for x in range(x0,x1+1): f[int(round(np.interp(x,X[ok],tb[ok,0]))):int(round(np.interp(x,X[ok],tb[ok,1])))+1,x]=True
        w=np.clip(gaussian_filter(f.astype(float),.7)*1.5-.35,0,1)*binary_dilation(f); k=np.where(binary_erosion(f),np.minimum(l,42),np.minimum(l,60)); o[i]=im*(1-w[...,None])+k[...,None]*np.array([1.,1.,1.02])*w[...,None]
o=np.clip(np.rint(o),0,255).astype(np.uint8); np.save(f'o{n}.npy',o)
if n=='8': save(sheet([o[i,85:130,395:465] for i in list(range(56,80))+list(range(92,111))],8),'m8n.png',3)
if n=='9': save(sheet([o[i,150:220,190:300] for i in range(43,91)],8),'t9n.png',2)
