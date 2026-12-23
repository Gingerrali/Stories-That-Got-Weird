import sys, json, mlx_whisper
audio, out = sys.argv[1], sys.argv[2]
r = mlx_whisper.transcribe(audio, path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                           word_timestamps=True, condition_on_previous_text=False, verbose=False)
json.dump(r, open(out, "w"), ensure_ascii=False, indent=1)
print(r.get("language"))
for s in r["segments"]:
    print(f'{s["start"]:7.2f}-{s["end"]:7.2f} {s["text"]}')
