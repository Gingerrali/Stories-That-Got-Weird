"""Puppies, клипове 8, 9 и 10: мигли и вежди вън, очите са пак двата прости овала от същия клип; ябълката на капака е махната. 0 кредита.
Преди това: python -c "from load import *; np.save('v8.npy',load('<клип8>.mp4'))" (и за 9 и 10). Пуска се: python eyes_lid.py 8|9|10  ->  o8.npy, o9.npy, o10.npy"""
from skin import *
n=sys.argv[1]; v=np.load(f'v{n}.npy'); out=v.astype(np.float32).copy()
if n=='8':
    ref=v[154].astype(float); RP=[(262.5,118,14,14.5),(380,133.5,9.5,14)]; S=[sprite(ref,*p) for p in RP]
    P={k:[] for k in (0,1)}
    for i in range(164,180):
        for k,b in ((0,(235,95,300,162)),(1,(350,100,415,168))): t=eye(v[i],b,110); P[k].append(((t[1]+t[2])/2,t[4]))
    for k in (0,1):
        a=np.array(P[k],float); a[:2,1]=a[4:8,1].mean(); a[:,1]-=13; a=gaussian_filter1d(a,1.2,axis=0,mode='nearest'); P[k]=a
    for j,i in enumerate(range(164,180)):
        o=v[i].astype(float); sy={164:.38,165:.45,166:.78,167:.82}.get(i,1.)
        for k in (0,1): cx,cy=P[k][j]; o=clean(o,el(cx,cy-1,RP[k][2]+7,RP[k][3]+7))
        for k in (0,1): o=put(o,S[k],RP[k],*P[k][j],sy)
        out[i]=o
if n=='10':
    ref=v[170].astype(float); BX=[(366,105,412,172),(436,100,508,172)]; WB=(196,132,256,176)
    r=[eye(ref,b,115) for b in BX]+[eye(v[176].astype(float),WB,115)]; print('образци',r)
    RP=[((t[1]+t[2])/2,(t[3]+t[4])/2,(t[2]-t[1]+1)/2,(t[4]-t[3]+1)/2) for t in r]; S=[sprite(ref,*RP[0]),sprite(ref,*RP[1]),sprite(v[176].astype(float),*RP[2])]
    for k,(b,a0) in enumerate(((BX[0],174),(BX[1],174),(WB,181))):
        A=range(a0,240); M=[]
        for i in A:
            t=eye(v[i],b,115) or eye(v[i],b,140); M.append(t[1:] if t else (np.nan,)*4)
        M=np.array(M,float); ok=~np.isnan(M[:,0]); M=np.stack([np.interp(np.arange(len(M)),np.where(ok)[0],M[ok,c]) for c in range(4)],1)
        H=M[:,3]-M[:,2]+1; F=2*RP[k][3]; sy=np.where(H<.8*F,np.clip(H/F,.12,1),1.)                          # под 80% = мигане
        cy=np.where(sy<1,(M[:,2]+M[:,3])/2,M[:,3]+.5-RP[k][3]); cx=(M[:,0]+M[:,1])/2
        op=sy==1; sm=lambda q:np.where(op,gaussian_filter1d(q,.8,mode='nearest'),q); cx=gaussian_filter1d(cx,.8,mode='nearest'); cy=sm(cy)
        print(k,'мига на',[(i,round(float(s),2)) for i,s in zip(A,sy) if s<1])
        for j,i in enumerate(A):
            o=out[i].astype(float); l=o.mean(2); hole=el(cx[j],cy[j]-3.5,RP[k][2]+8,RP[k][3]+8)
            if k==0: sat=binary_dilation((np.ptp(o,axis=2)>38)|(l<70)&~el(cx[j],cy[j],RP[k][2]+2,RP[k][3]+2),iterations=3); hole&=~sat
            out[i]=put(clean(o,hole),S[k],RP[k],cx[j],cy[j],sy[j])
if n=='9':
    for i in range(0,42):
        k=np.interp(i,[0,30,42],[0,8,10]); h=(xx>=300+k*.5)&(xx<=342+k*.5)&(yy>=338+k)
        a=np.zeros((360,640)); a[h]=1; s=fill(v[i].astype(float),h); f=np.clip(gaussian_filter(a,1.2,mode='nearest')*2-1,0,1)[...,None]; out[i]=v[i]*(1-f)+s*f
o=np.clip(np.rint(out),0,255).astype(np.uint8); np.save(f'o{n}.npy',o)
if n=='8': save(sheet([o[i,80:180,215:425] for i in (158,161,163,164,165,166,167,168,170,173,176,179)],4),'b8.png',1.8)
if n=='9': E=lambda z:np.clip((z.astype(float)-20)*4,0,255); save(sheet([E(z[i,320:360,260:400]) for z in (v,o) for i in (0,4,8,14,20,26,32,38,41,60,165,230)],6),'b9.png',2)
if n=='10': save(sheet([o[i,60:190,190:600] for i in (174,176,178,182,184,190,200,210,222,225,227,232)],3),'b10.png',1.3)
