import sys
exec(open('f20e.py').read())
p,n=int(sys.argv[1]),int(sys.argv[2]); fr=([182,183,184,186,188,190,193,196,199,201,203,204] if len(sys.argv)>3 else list(range(116,241)))[p::n]
np.savez(f'part{p}.npz',f=np.array(fr),o=np.stack([np.clip(night(f)+.5,0,255).astype(np.uint8) for f in fr]))
