import json, sys, os
segs = json.load(open("segments.json"))
W = os.getcwd()
mode, outdir = sys.argv[1], sys.argv[2]
want = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
sel = [s for s in segs if want is None or any(u in want for u in s["units"])]
spec = {"f0": mode == "f0", "steps": int(os.environ.get("STEPS", 30)), "cfg": 0.7,
        "refs": {w: f"{W}/refs/{w}.wav" for w in ["hero", "girl", "driver", "nevi"]},
        "jobs": [{"src": f"{W}/segs/{s['id']}.wav", "ref": s["who"], "out": f"{W}/{outdir}/{s['id']}.wav"} for s in sel]}
json.dump(spec, open(f"jobs_{outdir}.json", "w"), indent=1)
print(len(spec["jobs"]), "jobs:", " ".join(f"{s['id']}({s['who']})" for s in sel))
