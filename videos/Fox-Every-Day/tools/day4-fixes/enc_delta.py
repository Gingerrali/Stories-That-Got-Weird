# enc_delta.py source.mp4 frames.npy out.mp4 : записва само разликата, пипнатите пиксели се сменят, другите остават същите
import subprocess,sys,numpy as np,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); src,npy,dst=sys.argv[1:4]; O=np.load(npy); W,H=640,360; N=O.shape[0]
g=lambda f,p:subprocess.run([FF,'-v','error','-i',f,'-map','0:v','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout
V=np.frombuffer(g(src,'rgb24'),np.uint8).reshape(-1,H,W,3); Y=np.frombuffer(g(src,'yuv420p'),np.uint8).reshape(-1,H*3//2,W); assert V.shape==O.shape and N==240
buf=[]
for t in range(N):
    d=O[t].astype(np.float32)-V[t]; y=Y[t].copy()
    if np.any(d):
        R,G,B=d[...,0],d[...,1],d[...,2]; dy=(65.481*R+128.553*G+24.966*B)/255; cb=(-37.797*R-74.203*G+112*B)/255; cr=(112*R-93.786*G-18.214*B)/255; ds=lambda c:c.reshape(H//2,2,W//2,2).mean((1,3))
        y[:H]=np.clip(np.rint(y[:H]+dy),0,255); uv=y[H:].reshape(2,H//2,W//2).astype(np.float32); y[H:]=np.clip(np.rint(uv+np.stack([ds(cb),ds(cr)])),0,255).astype(np.uint8).reshape(H//2,W)
    buf.append(y.tobytes())
subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-color_range','tv','-s','640x360','-r','24','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','14','-g','240','-bsf:v','h264_metadata=video_full_range_flag=0:colour_primaries=2:transfer_characteristics=2:matrix_coefficients=2','-video_track_timescale','12288','-c:a','copy',dst],input=b''.join(buf),check=True)
b=np.frombuffer(g(dst,'rgb24'),np.uint8).reshape(-1,H,W,3).astype(np.int16); a=V.astype(np.int16); d=abs(b-a).mean(3); m=d.mean(0); ys,xs=np.where(m>6); print(dst.split('/')[-1],b.shape[0],'средна разлика',round(float(d.mean()),2),'цвят',np.round((b-a).mean((0,1,2)),2),'променено',[int(v) for v in (xs.min(),xs.max(),ys.min(),ys.max())] if len(xs) else None)
md=lambda f:subprocess.run([FF,'-v','error','-i',f,'-map','0:a','-c','copy','-f','md5','-'],capture_output=True,text=True).stdout.strip(); print('  звук същият',md(src)==md(dst),[l.strip()[:120] for l in subprocess.run([FF,'-hide_banner','-i',dst],capture_output=True,text=True).stderr.split('\n') if 'Video:' in l])
