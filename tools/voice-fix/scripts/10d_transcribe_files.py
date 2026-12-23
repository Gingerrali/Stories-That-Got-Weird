import sys, mlx_whisper
for f in sys.argv[1:]:
    r = mlx_whisper.transcribe(f, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="en")
    print(f, "->", r["text"].strip())
