import subprocess,numpy as np,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe()
def load(p,vf=None):
    a=[FF,'-v','error','-i',p]+(['-vf',vf] if vf else [])+['-f','rawvideo','-pix_fmt','rgb24','-']
    return np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.uint8).reshape(-1,360,640,3)
def save(im,p,scale=1):
    h,w=im.shape[:2]
    subprocess.run([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-i','-','-vf',f'scale=iw*{scale}:ih*{scale}:flags=neighbor' if scale!=1 else 'null','-frames:v','1',p],input=im.astype(np.uint8).tobytes())
def sheet(ims,cols):
    h,w=ims[0].shape[:2]; r=-(-len(ims)//cols); o=np.zeros((r*(h+3),cols*(w+3),3),np.uint8)
    for i,m in enumerate(ims): y,x=divmod(i,cols); o[y*(h+3):y*(h+3)+h,x*(w+3):x*(w+3)+w]=m
    return o
