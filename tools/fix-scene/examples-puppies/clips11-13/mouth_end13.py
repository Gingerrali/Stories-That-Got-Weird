"""Puppies, клип 13: героят казва излишни думи накрая (9,2-10 сек). Устата му остава затворена в кадри 220-239, звукът накрая е тишината от 8,75-9,2 сек."""
from skin import *
v=np.load('v.npy'); REF=(156.1,130.)
M={220:(162.6,139.6),221:(161.6,138.7),222:(160.2,136.9),223:(158.7,134.8),224:(157.6,133.4),225:(156.9,132.3),226:(156.4,131.4),227:(156.1,130.9),228:(156.1,130.5)}
def main():
    S=sprite(v[234].astype(float),*REF,8.5,3.2); out={}
    for t in range(220,240):
        cx,cy=M.get(t,REF); o=v[t].astype(float); l=o.mean(2); h=el(cx,cy+2.2,11.5,8.5); s=clean(o,h); out[t]=np.clip(np.rint(put(s,S,(*REF,8.5,3.2),cx,cy)),0,255).astype(np.uint8)
    return out
if __name__=='__main__':
    o=main(); save(sheet([z[t][85:165,110:200] for z in (v,o) for t in range(220,240)],10),'m.png',1.9)
