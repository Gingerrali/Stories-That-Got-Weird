"""Batch voice conversion with Seed-VC: load models once, convert many segments.

usage: 09_convert_voices.py SEEDVC_DIR JOBS_JSON
JOBS_JSON = {"f0": true, "steps": 30, "cfg": 0.7,
             "refs": {"hero": "/abs/ref.wav", ...},
             "jobs": [{"src": "/abs/seg.wav", "ref": "hero", "out": "/abs/out.wav", "shift": 0}, ...]}
Output is written at the model's sample rate (44100 for f0 model, 22050 otherwise).
"""
import os, sys, json, time, argparse, gc
seed_dir, jobs_path = sys.argv[1], sys.argv[2]
spec = json.load(open(jobs_path))
os.chdir(seed_dir)
sys.path.insert(0, seed_dir)
import numpy as np
import torch, torchaudio, librosa, soundfile as sf
import inference as inf

args = argparse.Namespace(f0_condition=spec.get("f0", True), checkpoint=None, config=None, fp16=False)
model, semantic_fn, f0_fn, vocoder_fn, campplus_model, mel_fn, mel_fn_args = inf.load_models(args)
device = inf.device
f0_condition = args.f0_condition
sr = 44100 if f0_condition else 22050
hop = 512 if f0_condition else 256
max_context_window = sr // hop * 30
overlap_frame_len = 16
overlap_wave_len = overlap_frame_len * hop
steps = spec.get("steps", 30)
cfg_rate = spec.get("cfg", 0.7)

ref_cache = {}

@torch.no_grad()
def prep_ref(key):
    if key in ref_cache:
        return ref_cache[key]
    ref_audio = librosa.load(spec["refs"][key], sr=sr)[0][: sr * 25]
    ref_audio = torch.tensor(ref_audio).unsqueeze(0).float().to(device)
    ref16 = torchaudio.functional.resample(ref_audio, sr, 16000)
    S_ori = semantic_fn(ref16)
    mel2 = mel_fn(ref_audio.float())
    feat2 = torchaudio.compliance.kaldi.fbank(ref16, num_mel_bins=80, dither=0, sample_frequency=16000)
    feat2 = feat2 - feat2.mean(dim=0, keepdim=True)
    style2 = campplus_model(feat2.unsqueeze(0))
    F0_ori = None
    med_ori = None
    if f0_condition:
        F0_ori = torch.from_numpy(f0_fn(ref16[0], thred=0.03).astype(np.float32)).to(device)[None]
        med_ori = torch.median(torch.log(F0_ori[F0_ori > 1] + 1e-5))
    prompt_condition, *_ = model.length_regulator(S_ori, ylens=torch.LongTensor([mel2.size(2)]).to(device),
                                                  n_quantizers=3, f0=F0_ori)
    ref_cache[key] = (mel2, style2, prompt_condition, med_ori)
    return ref_cache[key]

@torch.no_grad()
def convert(src_path, key, shift=0.0):
    mel2, style2, prompt_condition, med_ori = prep_ref(key)
    src = librosa.load(src_path, sr=sr)[0]
    src_t = torch.tensor(src).unsqueeze(0).float().to(device)
    src16 = torchaudio.functional.resample(src_t, sr, 16000)
    S_alt = semantic_fn(src16)  # segments are < 30 s
    mel = mel_fn(src_t.float())
    target_lengths = torch.LongTensor([mel.size(2)]).to(device)
    shifted_f0 = None
    if f0_condition:
        F0_alt = torch.from_numpy(f0_fn(src16[0], thred=0.03).astype(np.float32)).to(device)[None]
        log_f0_alt = torch.log(F0_alt + 1e-5)
        voiced = F0_alt > 1
        shifted = log_f0_alt.clone()
        if voiced.sum() > 5:
            med_alt = torch.median(log_f0_alt[voiced])
            # keep the source's intonation contour, move its median to the reference voice's median
            shifted[voiced] = log_f0_alt[voiced] - med_alt + med_ori + shift * np.log(2) / 12
        shifted_f0 = torch.exp(shifted)
    cond, *_ = model.length_regulator(S_alt, ylens=target_lengths, n_quantizers=3, f0=shifted_f0)
    max_source_window = max_context_window - mel2.size(2)
    processed, chunks, prev = 0, [], None
    while processed < cond.size(1):
        chunk_cond = cond[:, processed:processed + max_source_window]
        last = processed + max_source_window >= cond.size(1)
        cat_condition = torch.cat([prompt_condition, chunk_cond], dim=1)
        vc_target = model.cfm.inference(cat_condition, torch.LongTensor([cat_condition.size(1)]).to(device),
                                        mel2, style2, None, steps, inference_cfg_rate=cfg_rate)
        vc_target = vc_target[:, :, mel2.size(-1):]
        w = vocoder_fn(vc_target.float()).squeeze()[None, :]
        if processed == 0:
            if last:
                chunks.append(w[0].cpu().numpy()); break
            chunks.append(w[0, :-overlap_wave_len].cpu().numpy())
            prev = w[0, -overlap_wave_len:]
            processed += vc_target.size(2) - overlap_frame_len
        elif last:
            chunks.append(inf.crossfade(prev.cpu().numpy(), w[0].cpu().numpy(), overlap_wave_len)); break
        else:
            chunks.append(inf.crossfade(prev.cpu().numpy(), w[0, :-overlap_wave_len].cpu().numpy(), overlap_wave_len))
            prev = w[0, -overlap_wave_len:]
            processed += vc_target.size(2) - overlap_frame_len
    return np.concatenate(chunks)

def free_mem():
    gc.collect()
    if device.type == "mps":
        torch.mps.empty_cache()
    elif device.type == "cuda":
        torch.cuda.empty_cache()

max_jobs = int(os.environ.get("MAX_JOBS", "0"))  # >0: exit after this many conversions (a fresh process frees leaked memory)
n_done = 0
t0 = time.time()
total_audio = 0.0
for i, job in enumerate(spec["jobs"]):
    if max_jobs and n_done >= max_jobs:
        print("pause: max_jobs reached", flush=True)
        sys.exit(3)
    if os.path.exists(job["out"]) and not spec.get("overwrite", False):
        continue
    t = time.time()
    out = convert(job["src"], job["ref"], job.get("shift", 0.0))
    os.makedirs(os.path.dirname(job["out"]), exist_ok=True)
    sf.write(job["out"], out, sr)
    dur = len(out) / sr
    total_audio += dur
    print(f"[{i+1}/{len(spec['jobs'])}] {os.path.basename(job['out'])} {dur:.1f}s in {time.time()-t:.1f}s", flush=True)
    n_done += 1
    del out
    free_mem()
print(f"done: {total_audio:.1f}s audio in {time.time()-t0:.1f}s", flush=True)
