"""Objective checks on converted lines (I can't listen, so measure):
  - voice consistency: similarity of each line to its character's reference, and to the other characters
  - gender: male/female classifier on every converted line
usage: 10_check_voices.py CONV_DIR [--orig]   (--orig evaluates the original segments instead)
"""
import sys, json, os, numpy as np, librosa
from resemblyzer import VoiceEncoder, preprocess_wav
from transformers import pipeline

conv = sys.argv[1]
use_orig = "--orig" in sys.argv
segs = json.load(open("segments.json"))
enc = VoiceEncoder("cpu")
clf = pipeline("audio-classification", model="prithivMLmods/Common-Voice-Gender-Detection", device="cpu")
who_list = ["hero", "girl", "driver", "nevi"]
ref_emb = {w: enc.embed_utterance(preprocess_wav(librosa.load(f"refs/{w}.wav", sr=16000)[0], source_sr=16000)) for w in who_list}
rows = []
for s in segs:
    p = f"segs/{s['id']}.wav" if use_orig else os.path.join(conv, s["id"] + ".wav")
    if not os.path.exists(p):
        continue
    a = librosa.load(p, sr=16000)[0]
    e = enc.embed_utterance(preprocess_wav(a, source_sr=16000))
    sims = {w: float(e @ ref_emb[w]) for w in who_list}
    g = {o["label"].lower(): o["score"] for o in clf({"raw": a, "sampling_rate": 16000}, top_k=2)}
    best = max(sims, key=sims.get)
    rows.append({"id": s["id"], "who": s["who"], "sim_own": sims[s["who"]], "best": best,
                 "p_male": g.get("male", 0.0), "text": s["text"], "emb": e.tolist()})
json.dump(rows, open(os.path.join(conv if not use_orig else ".", "eval.json" if not use_orig else "eval_orig.json"), "w"))
male = {"hero": True, "driver": True, "girl": False, "nevi": False}
for w in who_list:
    r = [x for x in rows if x["who"] == w]
    if not r:
        continue
    E = np.array([x["emb"] for x in r])
    S = E @ E.T
    within = (S.sum() - len(r)) / max(1, len(r) * (len(r) - 1))
    right_gender = sum((x["p_male"] > 0.5) == male[w] for x in r)
    closest_ok = sum(x["best"] == w for x in r)
    print(f"{w:6s} lines={len(r):3d}  sim-to-ref={np.mean([x['sim_own'] for x in r]):.2f}  "
          f"line-to-line={within:.2f}  closest-to-own-voice={closest_ok}/{len(r)}  right-gender={right_gender}/{len(r)}")
bad = [x for x in rows if (x["p_male"] > 0.5) != male[x["who"]] or x["best"] != x["who"]]
for x in bad:
    print(f"  check {x['id']} {x['who']} best={x['best']} p_male={x['p_male']:.2f} sim={x['sim_own']:.2f} | {x['text']}")
