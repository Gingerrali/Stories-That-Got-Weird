import subprocess, numpy as np, imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); W,H=640,360
C='clips/'   # папката с clip19.mp4 и clip20.mp4
def load(n): return np.frombuffer(subprocess.run([FF,'-v','error','-i',f'{C}clip{n}.mp4','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W,3)
def save(im,p,z=1):
    im=np.clip(np.asarray(im)+.5,0,255).astype(np.uint8); h,w=im.shape[:2]
    subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-i','-','-vf',f'scale=iw*{z}:-1:flags=neighbor',p],input=im.tobytes(),check=True)
def grid(ims,cols):
    ims=list(ims); 
    while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
    return np.concatenate([np.concatenate(ims[i:i+cols],1) for i in range(0,len(ims),cols)],0)
