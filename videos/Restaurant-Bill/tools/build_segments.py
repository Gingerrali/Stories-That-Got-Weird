"""Cut the 16 scripted lines out of the vocal stem and label each with its speaker (from the script).
Writes segments.json and segs/<id>.wav (mono, 44.1 kHz)."""
import json
import os
import re

import numpy as np
import soundfile as sf

SCRIPT = [  # (speaker, line) in order, from Restaurant-Bill-5-Clip-Prompts
    ("mila", "Nobody move! This is a robbery!"), ("hero", "Sorry. Yes. A robbery."), ("mila", "Stop saying sorry."),
    ("waiter", "Good evening. Table for two?"), ("mila", "Did you hear the word robbery?"),
    ("waiter", "Every Friday, miss. This way."), ("hero", "Why are we sitting down?"), ("mila", "Just the cash register."),
    ("waiter", "The register isn't on the menu. Breadsticks are."), ("waiter", "Your bill."),
    ("mila", "Forty-eight fifty? We didn't take anything!"), ("waiter", "Robbery is table service, miss."),
    ("hero", "We robbed a restaurant and lost fifty dollars."), ("mila", "I tipped him twenty, too."),
    ("hero", "Why?!"), ("mila", "The service was amazing."),
]

r = json.load(open("transcript.json"))
segs_w = [s for s in r["segments"] if s["text"].strip()]
assert len(segs_w) == len(SCRIPT), (len(segs_w), len(SCRIPT))
voc, sr = sf.read("sep/htdemucs_ft/orig44/vocals.wav", dtype="float32")
mono = voc.mean(1)
os.makedirs("segs", exist_ok=True)
out = []
for i, (s, (who, line)) in enumerate(zip(segs_w, SCRIPT)):
    words = s["words"]
    start, end = words[0]["start"], words[-1]["end"]
    a, b = max(0.0, start - 0.12), min(len(mono) / sr, end + 0.18)
    sid = f"s{i:02d}"
    sf.write(f"segs/{sid}.wav", mono[int(a * sr): int(b * sr)], sr)
    out.append({"id": sid, "who": who, "start": round(start, 3), "end": round(end, 3), "a": round(a, 3), "b": round(b, 3),
                "text": s["text"].strip(), "script": line,
                "words": [{"w": w["word"].strip(), "s": round(w["start"], 3), "e": round(w["end"], 3)} for w in words]})
    print(f"{sid} {who:6s} {start:6.2f}-{end:6.2f} {s['text'].strip()}")
json.dump(out, open("segments.json", "w"), indent=1)
