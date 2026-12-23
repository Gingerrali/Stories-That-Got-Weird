"""Voice references and conversion jobs for the Restaurant-Bill test episode.
hero   = the hero's voice from Route 17 (same voice across the whole channel)
mila   = her three most typical lines in this episode (s04, s10, s13)
waiter = his three most typical lines in this episode (s03, s05, s11)"""
import json
import os
import shutil

import numpy as np
import soundfile as sf

W = os.getcwd()
os.makedirs("refs", exist_ok=True)
shutil.copy("~/Projects/Video-Scripts/Route-17/voice-data/voice-refs/hero.wav", "refs/hero.wav")
for who, ids in {"mila": ["s04", "s10", "s13"], "waiter": ["s03", "s05", "s11"]}.items():
    parts = []
    for i in ids:
        a, sr = sf.read(f"segs/{i}.wav", dtype="float32")
        parts += [a, np.zeros(int(0.25 * sr), dtype="float32")]
    ref = np.concatenate(parts)
    sf.write(f"refs/{who}.wav", ref / (np.abs(ref).max() + 1e-6) * 0.7, sr)
    print(who, f"{len(ref) / sr:.1f}s")
segs = json.load(open("segments.json"))
spec = {"f0": True, "steps": 30, "cfg": 0.7,
        "refs": {w: f"{W}/refs/{w}.wav" for w in ["hero", "mila", "waiter"]},
        "jobs": [{"src": f"{W}/segs/{s['id']}.wav", "ref": s["who"], "out": f"{W}/conv/{s['id']}.wav"} for s in segs]}
json.dump(spec, open("jobs_conv.json", "w"), indent=1)
print(len(spec["jobs"]), "jobs")
