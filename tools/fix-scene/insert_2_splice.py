import av,numpy as np
from fractions import Fraction
def vp(f):
    c=av.open(f); s=c.streams.video[0]; return [p for p in c.demux(s) if p.pts is not None],c
rep={}
o,_=vp('orig.mp4'); srt=sorted(p.pts for p in o)
for f,a,b in (('b.mp4',1523,1680),('d.mp4',2640,2785)):
    n,_c=vp(f); assert len(n)==b-a and o[a].is_keyframe and o[a].pts==srt[a] and (b==len(o) or (o[b].is_keyframe and o[b].pts==srt[b]))
    assert n[0].time_base==o[0].time_base
    for k,p in enumerate(n): rep[a+k]=(bytes(p),p.pts+srt[a],p.is_keyframe)
i=av.open('orig.mp4'); out=av.open('new.mp4','w',options={'movflags':'+faststart','video_track_timescale':'90000'})
m={s.index:out.add_stream_from_template(s) for s in i.streams if s.type in('video','audio')}
k=0
for p in i.demux():
    if p.pts is None: continue
    s=p.stream
    if s.type=='video':
        if k in rep:
            b,pt,kf=rep[k]; q=av.Packet(b); q.pts=pt; q.dts=p.dts; q.duration=p.duration; q.time_base=p.time_base; q.is_keyframe=kf; assert q.dts<=q.pts,(k,q.dts,q.pts); p=q
        k+=1
    p.stream=m[s.index]; out.mux(p)
out.close(); print('packets',k,'replaced',len(rep))
