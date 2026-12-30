"""Дядо по телефона (клип 5; „busy“ е началото на клип 21) без Flow: раздвижва двата кадъра на компютъра, 0 кредита.
   python animate_phone.py start|end|busy|call26|sit26 <изход.mp4> [списък с кадри за бърза проба, напр. "[8,9,10]"]
   Ако до изхода е дадено voice=<стар клип.mp4>, устата следва силата на гласа от него (кадри 0-79 за началото, 150-239 за края).
   Мигане, вежди, уста, леко кимане, дишане, бавно приближаване. Координатите са в пиксели на кадъра 1246x700."""
import sys, subprocess, numpy as np, imageio_ffmpeg
from pathlib import Path
from scipy.ndimage import map_coordinates, binary_dilation, gaussian_filter
from concurrent.futures import ProcessPoolExecutor
FF=imageio_ffmpeg.get_ffmpeg_exe(); FR=Path(__file__).resolve().parent.parent/'frames'
W,H=1246,700; UW,UH=1994,1120; OW,OH=1280,720; FPS=24
def ss(a,b,t): t=np.clip((t-a)/(b-a),0,1); return t*t*(3-2*t)
def bump(t,c,s): return np.exp(-((t-c)/s)**2)
SHOTS={
 'start':dict(img='clip5-start-v3.jpg',sec=3,
  eyes=[(758,314.7,28,20),(626,330.3,14,17)],brows=[(754,265,46,17),(619,285,20,17)],
  mouth=(711.2,415.8,20,2.5),head=(792.5,252.4,232),neck=(850,458,509),body=(854,424,502,170,263),
  cam=(672,322,1.0,1.055),
  talk=[(.76,.5,.07),(.95,.85,.08),(1.17,.45,.09),(1.48,.55,.075),(1.74,.8,.09)],     # Is that you, Pea-nut?
  lid=lambda t:max(bump(t,.75,.075),bump(t,2.92,.075))*1.15,
  brow=lambda t:2.5*ss(1.1,1.6,t)-.8*ss(2.7,3.2,t),
  tilt=lambda t:-.55*ss(1.2,1.8,t)+.35*ss(2.5,3.1,t)+.12*np.sin(2*np.pi*t/2.6)),
 'end':dict(img='clip5-end-v3.jpg',sec=4,
  eyes=[(817,337,32,18),(647.5,354,16.5,18)],brows=[(806,282,46,17),(640,295,20,17)],
  mouth=(753,449.6,20,2.2),head=(830,268,238),neck=(905,512,565),body=(910,470,550,170,263),
  cam=(790,130,1.08,1.16),
  talk=[(.38,.45,.07),(.68,.85,.10),(.98,.5,.07),(1.17,.65,.08),(1.55,.6,.08),(1.79,.7,.08),(2.06,.45,.09)],  # Of course, Pea-nut. Eat some-thing.
  lid=lambda t:max(bump(t,1.62,.075)*1.15,.34*ss(2.6,3.2,t)),
  brow=lambda t:1.8*ss(.05,.5,t)-1.0*ss(2.4,3.2,t),
  tilt=lambda t:-.5*bump(t,.5,.2)-1.0*ss(2.5,3.5,t)+.08*np.sin(2*np.pi*t/2.9)),
 'busy':dict(img='clip21-local-call.jpg',sec=3.75,   # клип 21: слуша дългия сигнал, чака, после надеждата си отива; без говор
  eyes=[(929,261,30,21),(749,282,15,18)],brows=[(930,200,50,18),(747,227,24,18)],
  mouth=(845,378,20,2.2),head=(930,250,222),neck=(960,458,512),body=(960,440,520,170,263),
  cam=(760,300,1.0,1.075),talk=[],
  lid=lambda t:max(bump(t,.95,.075)*1.15,bump(t,2.15,.08)*1.15,.36*ss(2.55,3.3,t)),
  brow=lambda t:3.2*ss(.15,.7,t)-4.6*ss(2.3,3.1,t),
  tilt=lambda t:.45*ss(.2,.9,t)-1.25*ss(2.35,3.35,t)+.10*np.sin(2*np.pi*t/2.7)),
 'call26':dict(img='clip26-local-call-v2.jpg',sec=6.8,   # клип 26: „We're all coming, Dad.“; устата идва от mouth=<npy>, само в неговите реплики
  eyes=[(801,247,28,20,125),(638,252,19,18,110)],brows=[(806,203,46,16),(637,210,34,17)],
  mouth=(722,333.6,18,1.6),head=(742,235,184),neck=(740,412,455),body=(745,440,520,112,190),
  cam=(760,262,1.0,1.10),talk=[],
  lid=lambda t:max(bump(t,.30,.075),bump(t,2.42,.08),bump(t,5.42,.075))*1.15,
  brow=lambda t:3.0*ss(.9,2.1,t)-.9*ss(2.5,2.9,t)+1.3*ss(4.1,4.6,t)+2.4*ss(5.9,6.5,t),
  tilt=lambda t:.40*ss(.4,1.3,t)-.75*ss(2.7,3.2,t)+.70*ss(4.0,4.6,t)-.35*ss(5.7,6.4,t)+.08*np.sin(2*np.pi*t/2.9)),
 'sit26':dict(img='clip26-local-sit.jpg',sec=3.2,   # краят на клип 26: седнал, слушалката на гърдите; устата е затворена през цялото време, расте само усмивката
  eyes=[(939,230,26,20,125),(800,237,18,19,110)],brows=[(941,191,44,16),(791,203,34,16)],
  mouth=(866,309,46,8),head=(903,213,165),neck=(903,379,416),body=(890,412,478,88,140),
  cam=(1050,150,1.25,1.37),talk=[],breath=.8,
  lid=lambda t:max(bump(t,.16,.085)*1.1,bump(t,1.75,.08)*1.15,.17*ss(.6,1.8,t)),
  brow=lambda t:3.2*ss(.15,.8,t)-1.0*ss(1.9,2.8,t),
  tilt=lambda t:.55*ss(.25,1.3,t)-.45*ss(1.8,3.0,t)+.06*np.sin(2*np.pi*t/2.6),
  nod=lambda t:-6.0*np.exp(-t/.16)*np.cos(2*np.pi*t/.62),   # отпуснал се е на стола: главата леко пружинира
  smile=lambda t:ss(.25,1.7,t)),
}
VOICE,MOUTH=(next((a[6:] for a in sys.argv if a.startswith(k)),None) for k in ('voice=','mouth=')); ARGS=[a for a in sys.argv if not a.startswith(('voice=','mouth='))]
C=SHOTS[ARGS[1]]; OUT=ARGS[2]; N=int(round(C['sec']*FPS)); TALK=np.load(MOUTH) if MOUTH else None   # mouth=<npy>: колко е отворена устата във всеки кадър
if VOICE:
    F0,N={'start':(0,80),'end':(150,90)}[ARGS[1]]; C['sec']=N/FPS
    w=np.frombuffer(subprocess.run([FF,'-loglevel','error','-i',VOICE,'-vn','-ac','1','-ar','24000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)
    e=np.array([np.sqrt((w[max(0,i*1000-300):i*1000+1300]**2).mean()) for i in range(240)])[F0:F0+N]; e=np.clip(e/np.percentile(e[e>e.max()*.06],85),0,1.15)**.75
    TALK=np.convolve(np.pad(e,1),[.22,.56,.22],'valid')*.9; TALK[TALK<.05]=0
raw=subprocess.run([FF,'-loglevel','error','-i',str(FR/C['img']),'-vf',f'scale={UW}:{UH}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
IM=np.frombuffer(raw,np.uint8).reshape(UH,UW,3).astype(np.float32); LUM=IM.mean(2)
yy,xx=np.mgrid[0:UH,0:UW].astype(np.float32); X,Y=xx*W/UW,yy*H/UH
def eye(cx,cy,hw,hh,th=62):   # th: колко светъл отблясък още е част от окото
    """Кожа на мястото на окото + горният и долният му ръб, за да се спусне клепач."""
    d=(abs(X-cx)<hw)&(abs(Y-cy)<hh)&(LUM<th)
    bg=(LUM<70)&~binary_dilation(d,iterations=4)&(abs(X-cx)<46)&(abs(Y-cy)<46)
    m=binary_dilation(d,iterations=6)&~binary_dilation(bg,iterations=2)
    r=np.where(m.any(1))[0]; c=np.where(m.any(0))[0]; P=30
    sl=(slice(r[0]-4,r[-1]+5),slice(c[0]-4,c[-1]+5)); big=(slice(sl[0].start-P,sl[0].stop+P),slice(sl[1].start-P,sl[1].stop+P))
    g=IM[big]; ok=((g.mean(2)>98)&~m[big]).astype(np.float32); num=den=0
    for sg,wt in ((6,1),(14,.05),(30,.002)):
        num=num+wt*np.stack([gaussian_filter(g[...,q]*ok,sg) for q in range(3)],-1); den=den+wt*gaussian_filter(ok,sg)[...,None]
    fill=(num/den)[P:-P,P:-P]; dd=d[sl]; mk=np.maximum(gaussian_filter(m[sl].astype(np.float32),1.0),dd)[...,None]
    has=dd.any(0); idx=np.arange(dd.shape[1]); t=dd.argmax(0).astype(float); b=(dd.shape[0]-1-dd[::-1].argmax(0)).astype(float)
    t=gaussian_filter(np.interp(idx,idx[has],t[has]),3); b=np.polyval(np.polyfit(idx[has],b[has],2),idx)
    i0,i1=idx[has][0],idx[has][-1]; u=(idx-(i0+i1)/2)/((i1-i0)/2)
    return sl,IM[sl]*(1-mk)+fill*mk,t,b,np.clip(1-u*u,0,1)**.6,mk
EYES=[eye(*e) for e in C['eyes']]
def frame(i):
    t=i/FPS; im=IM.copy(); c=min(1,C['lid'](t))
    if c>.02:
        for sl,p,tp,bt,ed,mk in EYES:
            r=np.arange(p.shape[0])[:,None]; lid=(tp-4+c*(bt-tp+13))[None,:]
            a=np.clip((lid-r)/2.2+.5,0,1)[...,None]*mk; sh=1-.10*np.exp(-((lid-r)/5)**2)[...,None]; im[sl]=im[sl]*(1-a)+p*sh*a
            ln=(.85*np.clip((c-.6)/.35,0,1)*ed[None,:]*np.exp(-((r-bt[None,:])/1.9)**2))[...,None]*mk; im[sl]=im[sl]*(1-ln)+38*ln
    o=min(1,sum(a*bump(t,m,s) for m,a,s in C['talk'])) if TALK is None else float(min(1,TALK[i]))
    mx,my,mw,mc=C['mouth']
    if o>.03:
        w=mw-1.9*o; u=(X-mx)/w; k=np.clip(1-u*u,0,1); top=my-mc*u*u; bot=top+2+o*11.5*k**.8
        a=(np.clip((Y-top)*1.3+.5,0,1)*np.clip((bot-Y)+.5,0,1)*np.clip(k*9,0,1))[...,None]
        im=im*(1-a)+(np.array([30,28,31],np.float32)+np.clip((Y-bot+4.5)/4.5,0,1)[...,None]*8)*a
    gy,gx=np.mgrid[0:OH,0:OW].astype(np.float32); ax,ay,z0,z1=C['cam']; z=z0+(z1-z0)*t/C['sec']
    px=ax+((gx+.5)/OW*W-ax)/z; py=ay+((gy+.5)/OH*H-ay)/z
    hx,hy,hr=C['head']; nx,n0,n1=C['neck']
    hm=(1-ss(.93,1.5,np.hypot(px-hx,py-hy)/hr))*(1-ss(n0,n1,py)); ang=np.deg2rad(C['tilt'](t))
    dx=hm*(-ang*(py-n0)); dy=hm*(ang*(px-nx)); lift=C['brow'](t)
    if 'nod' in C: dy+=hm*C['nod'](t)
    if 'smile' in C:   # 0: малка усмивка, 1: както е на кадъра
        k=1-C['smile'](t); q=np.exp(-((px-mx)/70)**4-((py-my)/18)**4); dx-=k*.42*(px-mx)*q; dy+=k*4.5*np.clip((px-mx)/mw,-1,1)**2*q
    for bx,by,sx,sy in C['brows']: dy-=lift*np.exp(-((px-bx)/sx)**2-((py-by)/sy)**2)
    dy+=2.5*o*np.exp(-((px-mx)/40)**2-((py-my-28)/19)**2)
    bx,b0,b1,w0,w1=C['body']; dy-=ss(b0,b1,py)*(1-ss(w0,w1,abs(px-bx)))*C.get('breath',1.1)*np.sin(2*np.pi*(t+.3)/3)
    sx,sy=(px-dx)*UW/W-.5,(py-dy)*UH/H-.5
    return np.stack([map_coordinates(im[...,q],[sy,sx],order=1,mode='nearest') for q in range(3)],-1).clip(0,255).astype(np.uint8).tobytes()
if __name__=='__main__':
    p=subprocess.Popen([FF,'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-','-vf','noise=alls=3:allf=t','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex:
        for f in ex.map(frame,eval(ARGS[3]) if len(ARGS)>3 else range(N)): p.stdin.write(f)
    p.stdin.close(); p.wait()
