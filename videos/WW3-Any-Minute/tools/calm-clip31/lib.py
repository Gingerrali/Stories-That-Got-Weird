import os,numpy as np,subprocess,imageio_ffmpeg
S=os.environ['WORK'].rstrip('/')+'/'; FF=imageio_ffmpeg.get_ffmpeg_exe()
def enc(g,p):
    g=np.clip(g,0,255).astype(np.uint8); subprocess.run([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{g.shape[1]}x{g.shape[0]}','-i','-',p],input=g.tobytes())
def z(c,k): return np.repeat(np.repeat(c,k,0),k,1)
def big(c,box,k=6,gain=2.0,off=45,grid=True):
    y0,y1,x0,x1=box; c=z(np.clip((c[y0:y1,x0:x1].astype(float)-off)*gain,0,255),k)
    if grid:
        for x in range(-x0%10,x1-x0,10): c[:6 if (x+x0)%50 else 18,x*k]=[255,255,0]
        for y in range(-y0%10,y1-y0,10): c[y*k,:6 if (y+y0)%50 else 18]=[255,255,0]
    return c
