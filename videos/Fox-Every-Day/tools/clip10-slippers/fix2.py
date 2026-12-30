import subprocess
from concurrent.futures import ProcessPoolExecutor
from common import *
z=np.load(S+'plate.npz'); PL,K=z['o'],int(z['K']); IK=np.linalg.inv(R[K]); I49=np.linalg.inv(R[49])
V48=np.asarray(V[48],np.float32)
# лапата и кракът от кадър 48 (мека маска)
lm=np.zeros((H,W),np.float32); lm[262:311,398:452]=((V48.mean(-1)<78)&(V48[...,0]<105))[262:311,398:452]
l,n=nd.label(lm); sz=nd.sum(lm,l,range(1,n+1)); lm=(l==1+int(np.argmax(sz))).astype(np.float32); LEG=np.clip(nd.gaussian_filter(nd.binary_dilation(lm>0,iterations=1).astype(np.float32),.8),0,1)
DX=lambda t: float(np.interp(t,[49,62,77,80,81,82,83],[0,0,-1.6,-2.8,-4,-8,-14]))
B=np.load(S+'B.npy',allow_pickle=True).item()
LEG*=np.clip((440-xx)/2,0,1)*np.clip((xx-np.maximum(402.5,420.7-1.156*(yy-281.7)))/1.5,0,1)
CAP={84:((421.5,290),(418.5,303),4.6),85:((410,296),(407,300.5),4.0),87:((463.5,282),(455,298),4.8),88:((448.5,284),(438,299),4.8),89:((411,298),(409,300.5),3.8)}   # скритите лапи
GH={101:(352,246,380,272),102:(340,258,376,298),103:(330,262,368,304),104:(326,250,358,282),105:(323,252,366,276),106:(338,262,378,282),107:(326,258,380,292),108:(312,262,378,292),109:(310,270,380,312),110:(305,275,380,318),111:(305,275,380,318),112:(305,275,380,318)}
def sm(D,g,s=2.5): return nd.gaussian_filter(D*g[...,None],(s,s,0))/np.maximum(nd.gaussian_filter(g.astype(np.float32),s),.05)[...,None]
KEYS=(160,196)
PLS={}
def one(t):
    f=np.asarray(V[t],np.float32); o=f.copy()
    if t>=49:
        mk=samp(MRb,R[t])>.5
        if mk.any():
            wb=np.clip((t-88)/8,0,1); m=(R[t]@IK)*(1-wb)+(B[t]*wb if wb>0 else 0)
            src=samp(PL,m) if t<=KEYS[0] else samp(PLS[t][0],PLS[t][1])
            if t>125: src=src+(np.clip((t-125)/50,0,1)*.55 if t<=KEYS[0] else .3)*(src-nd.gaussian_filter(src,(1.1,1.1,0)))
            fur=(f[...,0]-f[...,2]>95)&(yy<300)&(f[...,1]-f[...,2]<48)
            ok=(f@LW>52)&~nd.binary_dilation(red(f),iterations=2)&~nd.binary_dilation(f@LW<46,iterations=2)
            fill=lumfit(f,src,mk,ok,2.0,1.1,.05 if t<=106 else 1.0,9. if t<=106 else .3)
            if t<=83:
                to=R[t]@I49; mat48=samp(V48,to); w0=1-np.clip((t-58)/8,0,1)   # докато лисицата стои: истинското място със сянката
                ls=np.array([[1,0,DX(t)],[0,1,0],[0,0,1.]])@to; s48=samp(V48,ls); a=samp(LEG,ls)[...,None]
                fill=fill*(1-a)+s48*a; fill=mat48*w0+fill*(1-w0)
            if t in CAP:
                (x0,y0),(x1,y1),r=CAP[t]; ux,uy=x1-x0,y1-y0; h=np.clip(((xx-x0)*ux+(yy-y0)*uy)/(ux*ux+uy*uy),0,1); dd=np.hypot(xx-x0-h*ux,yy-y0-h*uy)
                a=np.clip((r-dd)/2.2+.5,0,1)[...,None]; fill=fill*(1-a)+np.array([37,24,17.])*a
            w=soft(mk,1.0)
            if t<=100:   # краката, които се виждат до пантофката, не се пипат
                keep=(f@LW<54)&(f[...,0]-f[...,1]<26)&~(samp(MRt,R[t])>.4); keep=nd.binary_opening(keep,iterations=1); w=w*(1-soft(keep,.6))
            o=o*(1-w[...,None])+fill*w[...,None]
    if t in GH:
        x0,y0,x1,y1=GH[t]; g=nd.gaussian_filter(f,(.6,.6,0)); r=(g[...,0]-g[...,1]>26)&(g[...,1]-g[...,2]<15)&(g[...,0]>1.75*g[...,1])
        b=np.zeros((H,W),bool); b[y0:y1,x0:x1]=True; r=nd.binary_dilation(r&b,iterations=3)
        fur=(f[...,1]-f[...,2]>21)&(f[...,0]>75)|(f.mean(-1)>135); r|=(b&(t in (104,105,106,107))); r&=~nd.binary_erosion(nd.binary_opening(fur))
        k=117; mv=G[t]@np.linalg.inv(G[k]); bg=samp(np.asarray(V[k],np.float32),mv); w=soft(r,.8)[...,None]; o=o*(1-w)+bg*w
    if 48<=t<=113:
        sh=4.5*np.clip((110-t)/62,0,1); m=np.array([[1,0,sh],[0,1,0],[0,0,1.]])@G[t]
        a=np.clip(samp(SL,m),0,1); sp=samp(np.asarray(V[118],np.float32),m)
        if t<=51:
            fr=red(nd.gaussian_filter(f,(.5,.5,0))); fr[:,385:]=False; fr=nd.binary_dilation(nd.binary_opening(fr),iterations=1)
            fr|=(yy<283)&(xx<372)&((f[...,0]-f[...,2]>95)|(f.min(-1)>120)|(f.max(-1)<45)); a=a*(1-soft(fr,.6))
        o=o*(1-a[...,None])+sp*a[...,None]
    return np.clip(np.round(o),0,255).astype(np.uint8)

def track(k0,ks,pl):   # pl е вече поправеният кадър k0
    from scipy.optimize import least_squares
    J0=nd.gaussian_filter(pl,(.8,.8,0)); mk=samp(MRb,R[k0])>.5; rg=nd.binary_dilation(mk,iterations=26); rg&=(xx<636)&(yy<357); ys,xs=np.nonzero(rg); q0=(ys%2==0)&(xs%2==0); P=np.stack([xs[q0],ys[q0]],1).astype(float)
    C=P.mean(0); ref=np.stack([nd.map_coordinates(J0[...,c],[P[:,1],P[:,0]],order=1) for c in range(3)],1); q=np.zeros(6); pv=[q,q]; out={}
    for t in ks:
        J=nd.gaussian_filter(np.asarray(V[t],np.float32),(.8,.8,0)); bad=nd.binary_dilation(red(J)|(J.min(-1)>150),iterations=4).astype(np.float32); g=q+(pv[1]-pv[0])*.8
        def cost(q):
            dx,dy=P[:,0]-C[0],P[:,1]-C[1]; x=(1+q[0])*dx+q[1]*dy+C[0]+q[2]*50; y=q[3]*dx+(1+q[4])*dy+C[1]+q[5]*50
            w=((x>1)&(x<W-2)&(y>1)&(y<H-2))*(1-np.minimum(1,nd.map_coordinates(bad,[y,x],order=1,mode='nearest')))
            return np.concatenate([((np.stack([nd.map_coordinates(J[...,c],[y,x],order=1,mode='nearest') for c in range(3)],1)-ref)*w[:,None]).ravel(),(q-g)*np.array([1,1,.12,1.6,1,.12])*1500])
        q=least_squares(cost,g,loss='soft_l1',f_scale=8,diff_step=1e-3,max_nfev=25).x; pv=[pv[1],q]
        a=np.array([[1+q[0],q[1],0],[q[3],1+q[4],0],[0,0,1.]]); a[0,2]=C[0]+q[2]*50-a[0,0]*C[0]-a[0,1]*C[1]; a[1,2]=C[1]+q[5]*50-a[1,0]*C[0]-a[1,1]*C[1]; out[t]=a
    return out
if __name__=='__main__':
    O=np.array(V)
    for lo,hi in ((48,KEYS[0]+1),(KEYS[0]+1,KEYS[1]+1),(KEYS[1]+1,240)):
        if lo>48:
            pl=O[lo-1].astype(np.float32); tr=track(lo-1,range(lo,hi),pl); PLS.clear(); PLS.update({t:(pl,tr[t]) for t in tr}); print(lo,hi,np.round(tr[hi-1],3).tolist())
        import multiprocessing as mp
        with ProcessPoolExecutor(6,mp_context=mp.get_context('fork')) as ex:
            for t,o in zip(range(lo,hi),ex.map(one,range(lo,hi),chunksize=5)): O[t]=o
    # кадър 107: връхчето на опашката е от следващия кадър
    T=nd.shift(O[108].astype(np.float32),(0,9.6,0),order=1); z=np.zeros((H,W),bool); z[256:277,330:372]=True
    furT=nd.binary_opening((T.mean(-1)>120)|((T[...,0]-T[...,2]>70)&(T[...,1]-T[...,2]>18)))&z; cur=O[107].astype(np.float32); wz=soft(furT,.6)[...,None]*(cur.mean(-1)<T.mean(-1))[...,None]; O[107]=np.clip(np.round(cur*(1-wz)+T*wz),0,255)
    np.save(S+'O.npy',O)
    subprocess.run([FF,'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','24','-i','-','-c:v','ffv1','-pix_fmt','yuv444p',S+'fix.mkv'],input=O.tobytes(),check=True)
