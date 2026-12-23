import json, numpy as np, soundfile as sf, os
units = json.load(open("units_spk.json"))
voc, sr = sf.read("sep/htdemucs_ft/orig44/vocals.wav", dtype="float32")
mono = voc.mean(1)
REFS = {"hero": [43, 52, 99, 105, 147, 48], "girl": [82, 84, 167, 159, 58, 63],
        "driver": [13, 15, 19, 20], "nevi": [125, 141, 120, 134, 151, 131]}
os.makedirs("refs", exist_ok=True); os.makedirs("segs", exist_ok=True)
gap = np.zeros(int(0.25 * sr), dtype="float32")
for who, ids in REFS.items():
    parts = []
    for i in ids:
        u = units[i]
        a = mono[int((u["start"] - 0.05) * sr): int((u["end"] + 0.12) * sr)]
        parts += [a, gap]
    ref = np.concatenate(parts)
    ref = ref / (np.abs(ref).max() + 1e-6) * 0.7
    sf.write(f"refs/{who}.wav", ref, sr)
    print(who, f"{len(ref)/sr:.1f}s")
# merge same-speaker neighbours into segments
segs = []
for u in units:
    if segs and segs[-1]["who"] == u["who"] and u["start"] - segs[-1]["end"] < 0.5:
        segs[-1]["end"] = u["end"]; segs[-1]["text"] += " " + u["text"]; segs[-1]["units"].append(u["i"])
    else:
        segs.append({"who": u["who"], "start": u["start"], "end": u["end"], "text": u["text"], "units": [u["i"]]})
for k, s in enumerate(segs):
    lo = segs[k-1]["end"] + 0.03 if k > 0 else 0.0
    hi = segs[k+1]["start"] - 0.03 if k + 1 < len(segs) else len(mono) / sr
    s["a"] = round(max(lo, s["start"] - 0.12), 3)
    s["b"] = round(min(hi, s["end"] + 0.22), 3)
    s["id"] = f"s{k:03d}"
    sf.write(f"segs/{s['id']}.wav", mono[int(s["a"]*sr):int(s["b"]*sr)], sr)
json.dump(segs, open("segments.json", "w"), indent=0)
from collections import Counter
print(len(segs), "segments", Counter(s["who"] for s in segs))
