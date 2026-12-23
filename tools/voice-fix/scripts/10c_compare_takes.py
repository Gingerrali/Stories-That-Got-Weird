import sys, numpy as np, warnings; warnings.filterwarnings("ignore")
from resemblyzer import VoiceEncoder, preprocess_wav
enc = VoiceEncoder(verbose=False)
refs = {k: enc.embed_utterance(preprocess_wav(f"refs/{k}.wav")) for k in ["hero","girl","driver","nevi"]}
for f in sys.argv[1:]:
    e = enc.embed_utterance(preprocess_wav(f))
    s = {k: float(np.dot(e, v)) for k, v in refs.items()}
    print(f, " ".join(f"{k}={v:.3f}" for k, v in s.items()), "margin(girl-nevi)=%.3f" % (s["girl"]-s["nevi"]))
