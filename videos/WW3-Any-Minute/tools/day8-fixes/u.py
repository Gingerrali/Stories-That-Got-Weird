# Shared helpers: frames of fixes/clipN-flow.mp4, enlarged contact sheets; results go to a temporary folder
import numpy as np,subprocess,imageio_ffmpeg,os,tempfile
W=os.path.join(tempfile.gettempdir(),"ww3-day8",""); os.makedirs(W,exist_ok=True); FF=imageio_ffmpeg.get_ffmpeg_exe()
P=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))+"/"
def load(n):
    f=W+f'v{n}.npy'
    if not os.path.exists(f):
        r=subprocess.run([FF,'-v','error','-i',P+f'fixes/clip{n}-flow.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        np.save(f,np.frombuffer(r,np.uint8).reshape(-1,360,640,3))
    return np.load(f)
def enc(g,p):
    g=np.clip(g,0,255).astype(np.uint8); subprocess.run([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{g.shape[1]}x{g.shape[0]}','-i','-',p],input=g.tobytes())
def z(c,k): return np.repeat(np.repeat(c,k,0),k,1)
def crop(c,box,k=4,gain=1.,off=0.,grid=True):
    y0,y1,x0,x1=box; c=z(np.clip((c[y0:y1,x0:x1].astype(float)-off)*gain,0,255),k)
    if grid:
        for x in range(-x0%10,x1-x0,10): c[:4 if (x+x0)%50 else 14,x*k]=[255,0,0]
        for y in range(-y0%10,y1-y0,10): c[y*k,:4 if (y+y0)%50 else 14]=[255,0,0]
    return c
def sheet(tiles,cols,p):
    h,w=tiles[0].shape[:2]; rows=-(-len(tiles)//cols); g=np.zeros((rows*(h+4),cols*(w+4),3))
    for i,t in enumerate(tiles): r,c=divmod(i,cols); g[r*(h+4):r*(h+4)+h,c*(w+4):c*(w+4)+w]=t
    enc(g,p)
