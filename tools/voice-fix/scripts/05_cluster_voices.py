import json, numpy as np, librosa
from scipy.cluster.hierarchy import linkage, fcluster
units = json.load(open("units.json"))
E = np.load("unit_emb.npy")
wav, sr = librosa.load("sep/htdemucs_ft/orig44/vocals.wav", sr=16000)
f0s = []
for u in units:
    a = wav[int(u["start"]*sr):int(u["end"]*sr)]
    f0, vflag, _ = librosa.pyin(a, fmin=65, fmax=600, sr=sr, frame_length=1024)
    v = f0[vflag] if vflag is not None and vflag.any() else np.array([np.nan])
    f0s.append(float(np.nanmedian(v)) if len(v) else float("nan"))
Z = linkage(E, "average", metric="cosine")
cl = fcluster(Z, t=0.25, criterion="distance")
scenes = [float(x) for x in open("scenes.txt")]
json.dump({"f0": f0s, "cl": cl.tolist()}, open("unit_feats.json", "w"))
si = 0
for k, u in enumerate(units):
    while si < len(scenes) and scenes[si] <= u["start"]:
        print(f"      ---- cut {scenes[si]:.1f}"); si += 1
    print(f'{k:3d} {u["start"]:6.2f}-{u["end"]:6.2f} c{cl[k]:<3d} f0={f0s[k]:5.0f}  {u["text"]}')
