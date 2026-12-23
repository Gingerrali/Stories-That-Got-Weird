import av,numpy as np,subprocess,sys,time  # в текущата папка: orig.mp4; /tmp/full.h264 = видеото му като annexb
from fractions import Fraction
import sps as S
W,H=640,360; N=W*H*3//2
full=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','orig.mp4','-map','0:v','-fps_mode','passthrough','-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,N); print(full.shape)
vf='scale=in_range=pc:out_color_matrix=bt601:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int'
def png(d,s,n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-framerate','24','-start_number',str(s),'-i',f'{d}/%03d.png','-frames:v',str(n),'-vf',vf,'-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,N).astype(np.int16)
out=full.copy()
for new,old,s,n,a in (('/home/claude/ww3-fixes/o7','/tmp/fix/c7',84,157,1523),('/home/claude/ww3-fixes/o12','/tmp/fix/c12',48,98,2687)):
    q=png(old,s,n); d=png(new,s,n)-q; print(new,'line-up diff',np.abs(q-full[a:a+n]).mean().round(2),'changed %',((d!=0).mean()*100).round(2))
    out[a:a+n]=np.clip(full[a:a+n]+d,0,255)
np.save('target.npy',out)
c=av.open('orig.mp4'); v=c.streams.video[0]; pts=sorted(p.pts for p in c.demux(v) if p.pts is not None); ed=v.codec_context.extradata
def enc(a,b,name,crf='18',extra=''):
    o=av.open(name,'w',options={'video_track_timescale':'90000'}); st=o.add_stream('libx264',rate=24); cc=st.codec_context
    cc.width,cc.height,cc.pix_fmt=W,H,'yuv420p'; cc.time_base=Fraction(1,90000); st.time_base=Fraction(1,90000); cc.profile='High'
    cc.color_range=1; cc.color_primaries=1; cc.color_trc=13; cc.colorspace=6
    cc.options={'preset':'medium','crf':crf,'level':'3.0','x264-params':'ref=3:bframes=2:b-pyramid=normal:weightp=2:keyint=250:threads=2'+extra}
    for i in range(a,b):
        y=out[i]; f=av.VideoFrame.from_ndarray(y.reshape(H*3//2,W),format='yuv420p'); f.pts=pts[i]-pts[a]; f.time_base=Fraction(1,90000)
        f.color_range=1; f.colorspace=6
        for p in st.encode(f): o.mux(p)
    for p in st.encode(None): o.mux(p)
    o.close(); subprocess.run(['ffmpeg','-v','error','-y','-i',name,'-c','copy','-bsf:v','h264_mp4toannexb',name[:-4]+'.h264'],check=True)
    g=S.get(name[:-4]+'.h264'); r=S.get('/tmp/full.h264'); print(name,'same header:',g[7]==r[7],g[8]==r[8])
    if g!=r:
        for h in g[7]: print(S.sps(h))
        for h in g[8]: print(S.pps(h))
t=time.time(); enc(1523,1680,'b.mp4',extra=':zones=0,999,b=2.2'); print(round(time.time()-t,1),'s'); enc(2640,2785,'d.mp4',extra=':zones=0,999,b=2.2')
