import sys,re
class B:
    def __init__(s,h):
        d=bytes.fromhex(h); o=bytearray(); z=0
        for x in d:
            if z>=2 and x==3: z=0; continue
            o.append(x); z=z+1 if x==0 else 0
        s.b=''.join(f'{x:08b}' for x in o); s.p=8
    def u(s,n): v=int(s.b[s.p:s.p+n],2); s.p+=n; return v
    def ue(s):
        k=0
        while s.b[s.p]=='0': k+=1; s.p+=1
        v=int(s.b[s.p:s.p+k+1],2)-1; s.p+=k+1; return v
    def se(s): k=s.ue(); return (k+1)//2 if k&1 else -(k//2)
def sps(h):
    b=B(h); r=dict(profile=b.u(8),cons=b.u(8),level=b.u(8),id=b.ue(),chroma=b.ue(),bl=b.ue(),bc=b.ue(),ty=b.u(1),sc=b.u(1),log2fn=b.ue()+4,poc=b.ue())
    if r['poc']==0: r['log2poc']=b.ue()+4
    r.update(refs=b.ue(),gaps=b.u(1),w=b.ue(),h=b.ue(),fmo=b.u(1)); 
    r['d8']=b.u(1); r['crop']=[b.ue() for _ in range(4)] if b.u(1) else 0
    if b.u(1):
        if b.u(1): r['sar']=b.u(8)
        if b.u(1): r['oscan']=b.u(1)
        if b.u(1):
            r['vfmt']=b.u(3); r['full']=b.u(1)
            if b.u(1): r['col']=(b.u(8),b.u(8),b.u(8))
        if b.u(1): r['chromaloc']=(b.ue(),b.ue())
        if b.u(1): r['timing']=(b.u(32),b.u(32),b.u(1))
        n=b.u(1); v=b.u(1); r['hrd']=(n,v)
        if not(n or v):
            r['ps']=b.u(1)
            if b.u(1): r['bsr']=(b.u(1),b.ue(),b.ue(),b.ue(),b.ue(),b.ue(),b.ue())
    return r
def pps(h):
    b=B(h); r=dict(id=b.ue(),sid=b.ue(),cabac=b.u(1),bf=b.u(1),sg=b.ue(),l0=b.ue(),l1=b.ue(),wp=b.u(1),wb=b.u(2),qp=b.se(),qs=b.se(),cqo=b.se(),dbc=b.u(1),cip=b.u(1),red=b.u(1)); r['t8']=b.u(1); r['sm']=b.u(1); r['cqo2']=b.se(); return r
def get(f):
    d=open(f,'rb').read(); o={}
    n=[(m.start(),d[m.end()]&31,m.end()) for m in re.finditer(b'\0\0\1',d)]
    for k,(s,t,e) in enumerate(n):
        if t in(7,8): o.setdefault(t,set()).add(d[e:(n[k+1][0] if k+1<len(n) else len(d))].rstrip(b'\0').hex())
    return o
if __name__=='__main__':
    for f in sys.argv[1:]:
        o=get(f)
        for h in o[7]: print(f,h,sps(h))
        for h in o[8]: print(f,h,pps(h))
