import subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); S=__import__('os').environ['FOX_WORK']+'/c17/'; F=__import__('os').path.abspath(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../..')+'/'
def rd(p,w,h,vf): 
    r=subprocess.run([FF,'-v','error','-i',p,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w,3)[0].astype(np.float32)
W,H=1280,720
out={}
for k,p1,p2 in (('a','frames/clip17-start.jpg','a2_shot.jpg'),('b','frames/clip17-b-audience.jpg','b2_shot.jpg')):
    v1=rd(F+p1,W,H,f'scale={W}:{H}:flags=lanczos'); v2=rd(S+p2,W,H,f'crop=804:449:87:162,scale={W}:{H}:flags=lanczos')
    g1=v1.mean(2); g2=v2.mean(2)
    # изместване между двете версии
    y0,y1,x0,x1=(60,500,150,560) if k=='a' else (40,480,100,320)
    A=np.fft.fft2(g1[y0:y1,x0:x1]-g1[y0:y1,x0:x1].mean()); B=np.fft.fft2(g2[y0:y1,x0:x1]-g2[y0:y1,x0:x1].mean()); c=np.fft.ifft2(A*np.conj(B)/(abs(A*np.conj(B))+1)).real; i=np.unravel_index(c.argmax(),c.shape); d=[int(a if a<n//2 else a-n) for a,n in zip(i,c.shape)]
    print(k,'изместване v1-v2',d)
    v2=np.roll(v2,d,(0,1)); g2=v2.mean(2)
    r=nd.gaussian_filter(g1,1)/(nd.gaussian_filter(g2,1)+1)
    m=(r<0.62)
    box=np.zeros_like(m); 
    if k=='a': box[330:545,235:560]=1
    else: box[250:378,135:330]=1
    m&=box; m=nd.binary_closing(m,iterations=3)&box; l,n=nd.label(m); s=nd.sum(m,l,range(1,n+1)); m=l==(1+int(np.argmax(s))); m=nd.binary_fill_holes(m)
    ys,xs=np.where(m); print('телефон',xs.min(),xs.max(),ys.min(),ys.max(),m.sum())
    out[k]=(v1,v2,m,r)
    vis=np.hstack([v1,np.where(m[...,None],v1,np.array([255,0,255])),v2]).clip(0,255).astype(np.uint8)
    subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*3}x{H}','-i','-','-q:v','2',S+f'cut_{k}.jpg'],input=vis.tobytes())
np.savez(S+'cut.npz',**{k+n:v for k,t in out.items() for n,v in zip(('1','2','m','r'),t)})
