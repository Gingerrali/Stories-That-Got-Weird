import sys; from fx import *
n,name,new=int(sys.argv[1]),sys.argv[2],sys.argv[3]   # номер на клипа, новият файл, поправените кадри (.npy)
VF='scale=in_range=pc:out_color_matrix=bt601:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int'
yuv=np.frombuffer(subprocess.run([FF,'-v','error','-i',f'{C}clip{n}.mp4','-map','0:v','-fps_mode','passthrough','-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True,check=True).stdout,np.uint8).reshape(240,-1)
def conv(x): return np.frombuffer(subprocess.run([FF,'-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','24','-i','-','-vf',VF,'-pix_fmt','yuv420p','-f','rawvideo','-'],input=x.tobytes(),capture_output=True,check=True).stdout,np.uint8).reshape(240,-1).astype(np.int16)
A=load(n); O=np.load(new); q=conv(A); print('разлика при преобразуване',np.abs(q-yuv).mean().round(2))
out=np.clip(yuv+(conv(O)-q),0,255).astype(np.uint8); ch=(out!=yuv).any(1); print('сменени кадри',int(ch.sum()))
np.save(f'yuv{n}.npy',out)
subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','640x360','-r','24','-i','-','-i',f'{C}clip{n}.mp4','-vf','setparams=range=tv:color_primaries=bt709:color_trc=iec61966-2-1:colorspace=smpte170m','-map','0:v','-map','1:a','-c:a','copy','-c:v','libx264','-profile:v','high','-level','3.0','-preset','medium','-enc_time_base','1:90000','-crf','18','-x264-params','ref=3:bframes=2:b-pyramid=normal:weightp=2:keyint=250:zones=0,999,b=2.2','-color_range','tv','-colorspace','smpte170m','-color_primaries','bt709','-color_trc','iec61966-2-1','-video_track_timescale','90000',name],input=out.tobytes(),check=True)
