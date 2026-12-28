import subprocess,numpy as np,imageio_ffmpeg
from scipy.ndimage import zoom
ff=imageio_ffmpeg.get_ffmpeg_exe()
def load(p,w=640,h=360):
    r=subprocess.run([ff,'-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w,3)
def save(im,out):
    subprocess.run([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{im.shape[1]}x{im.shape[0]}','-i','-','-frames:v','1','-q:v','2',out],input=im.tobytes(),check=True)
def sheet(v,idx,crop,cols,scale,out):
    x,y,w,h=crop; tiles=[]
    for i in idx:
        t=np.clip(zoom(v[i][y:y+h,x:x+w].astype(float),(scale,scale,1),order=1),0,255).astype(np.uint8); t=t[:t.shape[0]//2*2,:t.shape[1]//2*2].copy(); t[:, :2]=255; t[:2]=255; tiles.append(t)
    while len(tiles)%cols: tiles.append(np.zeros_like(tiles[0]))
    save(np.concatenate([np.concatenate(tiles[r:r+cols],1) for r in range(0,len(tiles),cols)],0),out)
