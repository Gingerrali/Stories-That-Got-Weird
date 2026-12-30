import subprocess, imageio_ffmpeg, numpy as np, scipy.ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); H,W=360,640
def load(p):
    return np.frombuffer(subprocess.run([FF,"-v","error","-i",str(p),"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W,3)[:240].copy()
FONT={'0':"757",'1':"262",'2':"616",}
D={'0':["111","101","101","101","111"],'1':["010","110","010","010","111"],'2':["111","001","111","100","111"],'3':["111","001","111","001","111"],'4':["101","101","111","001","001"],'5':["111","100","111","001","111"],'6':["111","100","111","101","111"],'7':["111","001","010","010","010"],'8':["111","101","111","101","111"],'9':["111","101","111","001","111"],'.':["000","000","000","000","010"]}
def text(img,x,y,s,col=(255,255,0),k=3):
    for c in str(s):
        g=np.array([[int(v) for v in r] for r in D[c]]).repeat(k,0).repeat(k,1).astype(bool)
        a=img[y:y+g.shape[0],x:x+g.shape[1]]; a[g[:a.shape[0],:a.shape[1]]]=col; x+=4*k
def sheet(V,frames,crop,out,k=4,cols=3,grid=10,marks=None,label=50):
    x0,y0,w,h=crop; T=[]
    for n in frames:
        a=V[n,y0:y0+h,x0:x0+w].astype(np.float32)
        b=np.stack([nd.zoom(a[...,c],k,order=1,grid_mode=True,mode='nearest') for c in range(3)],-1).clip(0,255).astype(np.uint8)
        if grid:
            for x in range((x0//grid+1)*grid,x0+w,grid): b[:, (x-x0)*k]=(b[:, (x-x0)*k]*.6+np.array([0,60,90])*(1 if x%label else 2)*.9).clip(0,255)
            for y in range((y0//grid+1)*grid,y0+h,grid): b[(y-y0)*k]=(b[(y-y0)*k]*.6+np.array([0,60,90])*(1 if y%label else 2)*.9).clip(0,255)
            for x in range((x0//label+1)*label,x0+w,label): text(b,(x-x0)*k+2,h*k-14,x,(0,255,255),2)
            for y in range((y0//label+1)*label,y0+h,label): text(b,2,(y-y0)*k+2,y,(0,255,255),2)
        text(b,6,6,n)
        if marks and n in marks:
            for (px,py,col) in marks[n]:
                X,Y=int((px-x0+.5)*k),int((py-y0+.5)*k)
                b[max(0,Y-2):Y+3,max(0,X-2):X+3]=col
        T.append(b)
    while len(T)%cols: T.append(np.zeros_like(T[0]))
    im=np.concatenate([np.concatenate(T[i:i+cols],1) for i in range(0,len(T),cols)],0)
    subprocess.run([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{im.shape[1]}x{im.shape[0]}","-i","-","-frames:v","1","-q:v","2",str(out)],input=im.tobytes(),check=True)
    return im.shape
def save(V,src,out):
    subprocess.run([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-","-i",str(src),"-map","0:v","-map","1:a","-c:v","libx264","-preset","slow","-crf","14","-pix_fmt","yuv420p","-g","240","-c:a","copy","-t","10",str(out)],input=V.tobytes(),check=True)
