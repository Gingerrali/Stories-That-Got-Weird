import json, numpy as np, librosa, sys, torch
from transformers import pipeline
clf = pipeline("audio-classification", model="prithivMLmods/Common-Voice-Gender-Detection", device="cpu")
units = json.load(open("units_spk.json"))
wav, sr = librosa.load(sys.argv[1], sr=16000)
feats = json.load(open("unit_feats.json"))
res = {}
for u in units:
    a = wav[int(u["start"]*sr):int(u["end"]*sr)]
    out = clf({"raw": a, "sampling_rate": sr}, top_k=2)
    p = {o["label"].lower(): o["score"] for o in out}
    res[u["i"]] = p.get("male", 0.0)
json.dump(res, open(sys.argv[2], "w"))
for who in ["hero", "girl", "driver", "nevi"]:
    ids = [u["i"] for u in units if u["who"] == who]
    pm = np.array([res[i] for i in ids])
    print(f"{who}: mean P(male)={pm.mean():.2f}; lines judged male {np.sum(pm>0.5)}/{len(ids)}")
    print("   ", " ".join(f"#{i}:{res[i]:.2f}/{feats['f0'][i]:.0f}" for i in ids))
