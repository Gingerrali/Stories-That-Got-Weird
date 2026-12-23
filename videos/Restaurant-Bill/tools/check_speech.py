"""Does every converted line still say its words? Whisper on each converted line vs the scripted text."""
import json
import re
import sys

import mlx_whisper

conv = sys.argv[1]
segs = json.load(open("segments.json"))


def norm(t):
    t = t.lower().replace("$48.50", "forty-eight fifty").replace("$50", "fifty dollars").replace("$20", "twenty")
    return re.sub(r"[^a-z' ]", " ", t.replace("-", " ")).split()


tot = ok = 0
for s in segs:
    r = mlx_whisper.transcribe(f"{conv}/{s['id']}.wav", path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                               language="en", verbose=None)
    heard, want = norm(r["text"]), norm(s["script"])
    hit = sum(1 for w in want if w in heard)
    tot += len(want)
    ok += hit
    print(f"{s['id']} {s['who']:6s} {hit}/{len(want)}  heard: {r['text'].strip()}")
print(f"words recognised: {ok}/{tot} = {100 * ok / tot:.0f}%")
