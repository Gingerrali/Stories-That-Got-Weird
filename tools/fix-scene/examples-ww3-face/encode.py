import sys,subprocess,numpy as np,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); n,src,new,dst=sys.argv[1:5]; FLIP='flip' in sys.argv[5:]  # flip = mirror the whole picture
VF='scale=in_range=pc:out_color_matrix=bt601:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int'
run=lambda a,i=None: subprocess.run([FF,'-v','error']+a,input=i,capture_output=True,check=True).stdout
yuv=np.frombuffer(run(['-i',src,'-map','0:v','-fps_mode','passthrough','-pix_fmt','yuv420p','-f','rawvideo','-']),np.uint8).reshape(240,-1)
rgb=np.frombuffer(run(['-i',src,'-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8)
conv=lambda x: np.frombuffer(run(['-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','24','-i','-','-vf',VF,'-pix_fmt','yuv420p','-f','rawvideo','-'],x.tobytes()),np.uint8).reshape(240,-1).astype(np.int16)
out=np.clip(yuv+(conv(np.load(new))-conv(rgb)),0,255).astype(np.uint8); ch=np.where((out!=yuv).any(1))[0]
print(n,'changed frames',len(ch),ch.min(),ch.max())
if FLIP:
    y,u,w=out[:,:230400].reshape(240,360,640),out[:,230400:288000].reshape(240,180,320),out[:,288000:].reshape(240,180,320)
    out=np.concatenate([a[:,:,::-1].reshape(240,-1) for a in (y,u,w)],1)
subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','640x360','-r','24','-i','-','-i',src,'-vf','setparams=range=tv:color_primaries=bt709:color_trc=iec61966-2-1:colorspace=smpte170m','-map','0:v','-map','1:a','-c:a','copy','-c:v','libx264','-profile:v','high','-level','3.0','-preset','medium','-enc_time_base','1:90000','-crf','15','-x264-params','ref=3:bframes=2:b-pyramid=normal:weightp=2:keyint=250','-color_range','tv','-colorspace','smpte170m','-color_primaries','bt709','-color_trc','iec61966-2-1','-video_track_timescale','90000',dst],input=out.tobytes(),check=True)
a,b=[run(['-i',p,'-map','0:a','-c','copy','-f','md5','-']) for p in (src,dst)]; print('same sound',a==b)
