import json, numpy as np
spec = """0-12 hero;13 driver;14 hero;15 driver;16-18 hero;19-20 driver;21-32 hero;33 girl;34-37 hero;38 girl;39-44 hero;45 girl;
46-48 hero;49 girl;50-52 hero;53-54 girl;55-56 hero;57-58 girl;59 hero;60-63 girl;64-66 hero;67 girl;68 hero;69 girl;70 hero;71 girl;
72 driver;73 hero;74 driver;75 hero;76 girl;77-78 hero;79-80 girl;81 driver;82 girl;83 hero;84-86 girl;87-89 hero;90 girl;91-92 hero;
93 girl;94 hero;95 girl;96 hero;97-98 driver;99 hero;100 driver;101 girl;102 hero;103-104 nevi;105 hero;106 nevi;107-108 driver;
109 nevi;110 hero;111-117 driver;118 girl;119-120 nevi;121 hero;122-123 nevi;124 hero;125 nevi;126 girl;127 hero;128 nevi;129 hero;
130 girl;131 nevi;132 girl;133 driver;134 nevi;135 girl;136 hero;137-138 nevi;139 girl;140 hero;141 nevi;142 hero;143 girl;
144-145 nevi;146-147 hero;148 nevi;149 girl;150 hero;151 nevi;152-153 driver;154 hero;155 nevi;156 girl;157 hero;158 nevi;159 girl;
160 nevi;161 hero;162 nevi;163 driver;164 hero;165-166 driver;167 girl;168 nevi;169 girl;170 nevi"""
sp = {}
for part in spec.replace("\n", "").split(";"):
    rng, who = part.strip().split()
    a, b = (rng.split("-") + [rng])[:2]
    for i in range(int(a), int(b) + 1):
        sp[i] = who
units = json.load(open("units.json"))
assert len(sp) == len(units), (len(sp), len(units))
for u in units: u["who"] = sp[u["i"]]
json.dump(units, open("units_spk.json", "w"), indent=0)
E = np.load("unit_emb.npy"); E = E / np.linalg.norm(E, axis=1, keepdims=True)
feats = json.load(open("unit_feats.json"))
for who in ["hero", "girl", "driver", "nevi"]:
    idx = [u["i"] for u in units if u["who"] == who]
    dur = sum(units[i]["end"] - units[i]["start"] for i in idx)
    S = E[idx] @ E[idx].T
    cen = S.mean(1)
    order = np.argsort(-cen)
    print(f"== {who}: {len(idx)} lines, {dur:.0f}s, mean within-sim {S.mean():.2f}")
    for k in order[:8]:
        i = idx[k]; u = units[i]
        print(f"   #{i:3d} sim={cen[k]:.2f} f0={feats['f0'][i]:5.0f} c{feats['cl'][i]} {u['end']-u['start']:.1f}s {u['text']}")
