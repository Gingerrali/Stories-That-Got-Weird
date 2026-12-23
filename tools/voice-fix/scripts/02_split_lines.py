# split whisper output into "units": runs of words separated by >0.3s gaps or sentence ends
import json, sys
r = json.load(open(sys.argv[1]))
units = []
for s in r["segments"]:
    cur = []
    for w in s.get("words", []):
        if cur:
            gap = w["start"] - cur[-1]["end"]
            prev = cur[-1]["word"].strip()
            if gap > 0.3 or (prev[-1:] in ".?!" and gap > 0.12):
                units.append(cur); cur = []
        cur.append(w)
    if cur: units.append(cur)
out = []
for i, u in enumerate(units):
    out.append({"i": i, "start": round(u[0]["start"], 2), "end": round(u[-1]["end"], 2),
                "text": "".join(w["word"] for w in u).strip()})
json.dump(out, open(sys.argv[2], "w"), indent=0)
for o in out:
    print(f'{o["i"]:3d} {o["start"]:7.2f}-{o["end"]:7.2f} {o["text"]}')
