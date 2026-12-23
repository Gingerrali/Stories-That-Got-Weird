import json, numpy as np, sys
units = json.load(open("units_spk.json"))
E = np.load("unit_emb.npy"); E = E / np.linalg.norm(E, axis=1, keepdims=True)
for grp in sys.argv[1:]:
    ids = [int(x) for x in grp.split(",")]
    S = E[ids] @ E[ids].T
    print("ids", ids)
    print(np.array2string(S, precision=2, suppress_small=True))
