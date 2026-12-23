"""Measure whether each character keeps one voice across the clips.
For every line: speaker embedding (Resemblyzer), median pitch, male/female classifier.
Prints, per character, how similar each of its lines is to that character's other lines.
usage: analyze_voices.py SEG_DIR [REF_DIR]"""
import json
import sys

import librosa
import numpy as np
from resemblyzer import VoiceEncoder, preprocess_wav
from transformers import pipeline

seg_dir = sys.argv[1]
ref_dir = sys.argv[2] if len(sys.argv) > 2 else None
segs = json.load(open("segments.json"))
enc = VoiceEncoder("cpu")
clf = pipeline("audio-classification", model="prithivMLmods/Common-Voice-Gender-Detection", device="cpu")
emb, rows = {}, []
for s in segs:
    a = librosa.load(f"{seg_dir}/{s['id']}.wav", sr=16000)[0]
    e = enc.embed_utterance(preprocess_wav(a, source_sr=16000))
    emb[s["id"]] = e
    f0, vf, _ = librosa.pyin(a, fmin=60, fmax=500, sr=16000)
    f0 = float(np.nanmedian(f0[vf])) if np.any(vf) else float("nan")
    g = {o["label"].lower(): o["score"] for o in clf({"raw": a, "sampling_rate": 16000}, top_k=2)}
    rows.append((s, f0, g.get("female", 0.0)))
who_ids = {}
for s in segs:
    who_ids.setdefault(s["who"], []).append(s["id"])
refs = {}
if ref_dir:
    for w in who_ids:
        a = librosa.load(f"{ref_dir}/{w}.wav", sr=16000)[0]
        refs[w] = enc.embed_utterance(preprocess_wav(a, source_sr=16000))
print(f"{'id':4s} {'who':6s} {'f0':>5s} {'fem':>5s} {'sim_same':>8s} {'sim_other':>9s} {'sim_ref':>7s}  text")
for s, f0, fem in rows:
    same = [float(emb[s['id']] @ emb[o]) for o in who_ids[s["who"]] if o != s["id"]]
    other = [float(emb[s['id']] @ emb[o]) for w, ids in who_ids.items() if w != s["who"] for o in ids]
    sref = float(emb[s["id"]] @ refs[s["who"]]) if refs else float("nan")
    print(f"{s['id']:4s} {s['who']:6s} {f0:5.0f} {fem:5.2f} {np.mean(same):8.3f} {np.mean(other):9.3f} {sref:7.3f}  {s['text']}")
for w, ids in who_ids.items():
    m = np.array([[float(emb[a] @ emb[b]) for b in ids] for a in ids])
    off = m[~np.eye(len(ids), dtype=bool)]
    print(f"{w}: {len(ids)} lines, mean similarity between its own lines {off.mean():.3f} (min {off.min():.3f})")
