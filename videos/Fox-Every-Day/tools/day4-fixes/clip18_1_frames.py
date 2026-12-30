# движение на фона в първия план на клип 18 спрямо празната стая (plateA_old), по отделни равнини
import subprocess,numpy as np,imageio_ffmpeg
from scipy import ndimage as nd
FF=imageio_ffmpeg.get_ffmpeg_exe(); S=__import__('os').environ['FOX_WORK']+'/c18/'
rd=lambda a,w,h:np.frombuffer(subprocess.run([FF,'-v','error']+a+['-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w,3)
V=rd(['-i',S+'clip18.mp4'],640,360); np.save(S+'V.npy',V)
P=rd(['-i',S+'plateA_old.jpg','-vf','crop=804:452:87:161,scale=640:360:flags=area'],640,360)[0].astype(np.float32); f=V[95].astype(np.float32)
g=lambda a:nd.gaussian_filter(a.mean(2),1.0)
def shift(A,B,bx,r=60):
    y0,y1,x0,x1=bx; T=B[y0:y1,x0:x1]; T=T-T.mean(); best=[]
    for dy in range(-6,7):
        for dx in range(-r,r+1):
            a,b,c,d=y0+dy,y1+dy,x0+dx,x1+dx
            if a<0 or c<0 or b>360 or d>640: continue
            I=A[a:b,c:d]; I=I-I.mean(); best.append((float((I*T).sum()/np.sqrt((I*I).sum()*(T*T).sum())),dx,dy))
    return max(best)
B=g(P); boxes={'прозорец вляво':(8,130,38,90),'лампа':(60,130,96,140),'стълбове/дъга':(0,90,175,300),'прозорец':(5,140,320,450),'печка кюнец':(0,150,540,600),'печка':(160,275,530,615),'стъпала':(240,310,0,60),'под':(300,350,180,300)}
for t in (0,30,50,70,95,102): print(t,{k:(round(c,2),dx,dy) for k,(c,dx,dy) in ((k,shift(g(V[t].astype(np.float32)),B,b)) for k,b in boxes.items())})
