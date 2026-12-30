"""Клип 26: пренася 14-те чертички и кръгчето от календара във филма (клип 25) върху празния календар на кадъра с телефона.
   python clip26_calendar.py <кадър от филма 640x360.png> <картинка.jpg> <изход.png> TLx,TLy TRx,TRy BRx,BRy BLx,BLy
   Ъглите са на мрежата с квадратчетата в картинката (в нейните пиксели). Пренася се само мастилото, не и хартията: светлината остава на картинката."""
import subprocess,sys,numpy as np,imageio_ffmpeg
from scipy.ndimage import map_coordinates,gaussian_filter,grey_closing
FF=imageio_ffmpeg.get_ffmpeg_exe()
def rd(p):
    import re
    e=subprocess.run([FF,'-i',p],capture_output=True,text=True).stderr; w,h=map(int,re.search(r'Video:.*?(\d{3,5})x(\d{3,5})',e).groups())
    return np.frombuffer(subprocess.run([FF,'-v','error','-i',p,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(h,w,3).astype(np.float32)
SRC=[(322,154),(511,152),(509,308),(317,292)]          # мрежата в клип 25: горе ляво, горе дясно, долу дясно, долу ляво
def homog(a,b):                                         # a -> b
    M=[];v=[]
    for (x,y),(u,w) in zip(a,b): M+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-w*x,-w*y]]; v+=[u,w]
    return np.append(np.linalg.solve(np.array(M,float),np.array(v,float)),1).reshape(3,3)
if __name__=='__main__':
    src,pic,out=sys.argv[1:4]; DST=[tuple(map(float,a.split(','))) for a in sys.argv[4:8]]
    S=rd(src).mean(2); P=rd(pic); h,w=P.shape[:2]
    paper=gaussian_filter(grey_closing(S,(13,13)),4); ink=np.clip(1-S/np.maximum(paper,1),0,1); ink=np.clip((ink-.02)*1.5,0,.8)
    H=homog(DST,SRC); yy,xx=np.mgrid[0:h,0:w].astype(float); d=H[2,0]*xx+H[2,1]*yy+H[2,2]
    sx,sy=(H[0,0]*xx+H[0,1]*yy+H[0,2])/d,(H[1,0]*xx+H[1,1]*yy+H[1,2])/d
    m=map_coordinates(ink,[sy,sx],order=1,mode='constant'); inside=((sx>SRC[3][0]-1)&(sx<SRC[1][0]+1)&(sy>150)&(sy<310))
    x0,x1=int(min(p[0] for p in DST))-3,int(max(p[0] for p in DST))+4; y0,y1=int(min(p[1] for p in DST))-3,int(max(p[1] for p in DST))+4
    box=(slice(y0,y1),slice(x0,x1)); g=P[box]; clean=np.stack([gaussian_filter(grey_closing(g[...,q],(9,9)),1.5) for q in range(3)],-1)   # старата бледа мрежа се маха
    k=gaussian_filter(inside[box].astype(np.float32),1.0)[...,None]; P[box]=g*(1-k)+clean*k
    a=np.where(inside,m,0)[...,None]; P=P*(1-a)+np.array([58,54,52],np.float32)*a
    subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-i','-','-frames:v','1',out],input=P.clip(0,255).astype(np.uint8).tobytes(),check=True)
