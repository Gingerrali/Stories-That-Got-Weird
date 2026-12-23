"""Speaker embeddings (resemblyzer) for segments of a wav.
usage: 04_voice_embeddings.py WAV SEGMENTS_JSON OUT_NPY
SEGMENTS_JSON: [{"start": s, "end": e}, ...]  (or a list of wav paths with --files)
"""
import sys, json, numpy as np, librosa
from resemblyzer import VoiceEncoder, preprocess_wav

enc = VoiceEncoder("cpu")
if sys.argv[1] == "--files":
    files = json.load(open(sys.argv[2]))
    embs = [enc.embed_utterance(preprocess_wav(librosa.load(f, sr=16000)[0], source_sr=16000)) for f in files]
    np.save(sys.argv[3], np.stack(embs))
else:
    wav, _ = librosa.load(sys.argv[1], sr=16000)
    segs = json.load(open(sys.argv[2]))
    embs = []
    for s in segs:
        a = wav[int(s["start"] * 16000): int(s["end"] * 16000)]
        if len(a) < 16000 * 0.4:
            a = np.pad(a, (0, int(16000 * 0.4) - len(a)))
        embs.append(enc.embed_utterance(preprocess_wav(a, source_sr=16000)))
    np.save(sys.argv[3], np.stack(embs))
print("ok", len(embs))
