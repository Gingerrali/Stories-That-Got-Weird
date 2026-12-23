import sys, json, os, re, mlx_whisper
segs = {s["id"]: s for s in json.load(open("segments.json"))}
d = sys.argv[1]
norm = lambda t: re.sub(r"[^a-z0-9 ]", "", t.lower()).split()
def wer(r, h):
    r, h = norm(r), norm(h)
    D = [[i + j if i * j == 0 else 0 for j in range(len(h) + 1)] for i in range(len(r) + 1)]
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            D[i][j] = min(D[i-1][j] + 1, D[i][j-1] + 1, D[i-1][j-1] + (r[i-1] != h[j-1]))
    return D[-1][-1] / max(1, len(r))
tot = []; out = {}
for f in sorted(os.listdir(d)):
    if not f.endswith(".wav"): continue
    sid = f[:-4]
    h = mlx_whisper.transcribe(os.path.join(d, f), path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="en")["text"].strip()
    w = wer(segs[sid]["text"], h); tot.append(w); out[sid] = {"hyp": h, "wer": w}
    if w > 0.2: print(f"  {sid} WER {w:.2f}: '{segs[sid]['text']}' -> '{h}'")
json.dump(out, open(os.path.join(d, "asr.json"), "w"))
print(f"{len(tot)} lines, mean WER {sum(tot)/len(tot):.3f}, lines with WER>0.2: {sum(w>0.2 for w in tot)}")
