# първите кадри: бледата ивица между стената и вратата (грешка на Flow при отварянето) се покрива с плочките вляво от нея
import numpy as np,subprocess,imageio_ffmpeg
from scipy.ndimage import map_coordinates
import onetub as o
S=o.S; O=np.load(S+'o33.npy'); H,W=360,640; Y,X=np.mgrid[0:H,0:W].astype(np.float32); PX=17.6
for n in range(0,8):
    im=O[n].astype(np.float32); D=float(np.interp(n,[0,2,4,6,8],[426,416,408,400,394]))
    a=np.asarray(o.v[n][240:285]).astype(float).mean(0); w=a[:,0]-a[:,1]
    m=np.clip(X-(389.5),0,1)*np.clip(D+1.2-X,0,1)*np.clip((Y-193)/2,0,1)*np.clip(306-Y,0,1)  # между видимата стена и вратата
    k=np.ceil((X-389.5)/PX).clip(0); src=np.stack([map_coordinates(im[...,q],[Y,X-k*PX],order=1) for q in range(3)],-1)
    low=(Y>216)[...,None]; ref=im[:,372:389].mean(1,keepdims=True); src=np.where(low,src*np.clip(ref.mean(2,keepdims=True)/np.maximum(src.mean(2,keepdims=True),1),.85,1.12)*.5+src*.5,src)
    mm=np.where(X>=389.5,m,0)[...,None]; use=(n<=5) or False
    if use: im=im*(1-mm)+src*mm
    O[n]=im.clip(0,255).round()
np.save(S+'o33b.npy',O)
r=[np.repeat(np.repeat(((O[n][140:330,340:450]/255.)**(1/1.7)*255),4,0),4,1) for n in range(0,8)]
g=np.concatenate([np.concatenate(r[:4],1),np.concatenate(r[4:],1)],0).astype(np.uint8)
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{g.shape[1]}x{g.shape[0]}','-i','-',S+'first.png'],input=g.tobytes())
