from lk import *
A0,A1,B0,B1=[plate(n) for n in ('plateA_old.jpg','plateA_new.jpg','plateB_old.jpg','plateB_new.jpg')]
np.savez(S+'plates.npz',A0=A0,A1=A1,B0=B0,B1=B1)
f95,f170=V[95].astype(np.float32),V[170].astype(np.float32)
def sh(A,B,bx):
    y0,y1,x0,x1=bx; T=Gs(B)[y0:y1,x0:x1]; T=T-T.mean(); g=Gs(A); r=[]
    for dy in range(-6,7):
        for dx in range(-8,9):
            I=g[max(0,y0+dy):y1+dy,max(0,x0+dx):x1+dx]
            if I.shape==T.shape: I=I-I.mean(); r.append((round(float((I*T).sum()/np.sqrt((I*I).sum()*(T*T).sum())),3),dx,dy))
    return max(r)
print('стол 1-ви план (спрямо стаята)',{t:sh(V[t].astype(np.float32),A0,(95,150,448,540)) for t in (0,20,35,45,60,80,95,102)})
print('втори план: дъга',{t:sh(V[t].astype(np.float32),B0,(10,150,250,330)) for t in (104,130,170,200,239)}); print('  прозорец',{t:sh(V[t].astype(np.float32),B0,(8,100,400,480)) for t in (104,130,170,200,239)}); print('  стол',{t:sh(V[t].astype(np.float32),B0,(60,140,560,632)) for t in (104,130,170,200,239)}); print('  лампа',{t:sh(V[t].astype(np.float32),B0,(20,110,8,60)) for t in (104,130,170,200,239)})
print('нива нова/стара стая, непроменени места: A',[(A1[b[0]:b[1],b[2]:b[3]].mean((0,1))/A0[b[0]:b[1],b[2]:b[3]].mean((0,1))).round(3).tolist() for b in ((20,120,185,240),(200,260,120,180) if 0 else (300,350,300,360),(160,250,540,600))],'B',[(B1[b[0]:b[1],b[2]:b[3]].mean((0,1))/B0[b[0]:b[1],b[2]:b[3]].mean((0,1))).round(3).tolist() for b in ((20,200,165,230),(180,220,390,480),(100,130,530,600))])
print('стая/кадър: A',[(f95[b[0]:b[1],b[2]:b[3]].mean((0,1))/A0[b[0]:b[1],b[2]:b[3]].mean((0,1))).round(3).tolist() for b in ((20,120,320,440),(160,250,540,600),(300,350,300,360))],'B',[(f170[b[0]:b[1],b[2]:b[3]].mean((0,1))/B0[b[0]:b[1],b[2]:b[3]].mean((0,1))).round(3).tolist() for b in ((20,100,250,330),(20,90,400,480))])
dA=nd.gaussian_filter(abs(A1-A0).max(2),1.2); dB=nd.gaussian_filter(abs(B1-B0).max(2),1.2)
im=np.vstack([np.hstack([np.repeat(np.clip(d*3,0,255)[...,None],3,2),P]) for d,P in ((dA,A1),(dB,B1))]).clip(0,255).astype(np.uint8); subprocess.run([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-i','-','-q:v','2',S+'diff.jpg'],input=im.tobytes())
