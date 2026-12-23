"""Final render: 5 clips -> one 1080p video with smooth crossfades, reels subtitles and the fixed soundtrack.
- Each clip keeps its exact place on the timeline: clip k starts at k*10 s. For the crossfade the previous clip
  is extended by its frozen last frame, so nothing shifts and lip sync stays exact.
- Audio: the voice-fixed mix (raw timeline, 10.027 s per clip) is cut back to 10.000 s per clip, then
  normalised to -14 LUFS / -1 dBTP (two-pass loudnorm).
usage: render.py MIX_WAV SUBS_ASS OUT_MP4 [--vertical]"""
import json
import re
import subprocess
import sys

import numpy as np
import soundfile as sf

mix_wav, subs, out = sys.argv[1:4]
vertical = "--vertical" in sys.argv
FF = "ffmpeg"
CLIPS = [f"~/Projects/Video-Scripts/Restaurant-Bill/clips/clip{i}.mp4" for i in range(1, 6)]
FONTS = "/System/Library/Fonts/Supplemental"
CLIP_A, CLIP_V, XF = 50.133 / 5, 10.0, 0.3

# 1. audio back on the video timeline
a, sr = sf.read(mix_wav, dtype="float32")
pieces = [a[int(k * CLIP_A * sr): int(k * CLIP_A * sr) + int(CLIP_V * sr)] for k in range(5)]
fade = int(0.006 * sr)  # tiny fades at the joins against clicks
for p in pieces:
    p[:fade] *= np.linspace(0, 1, fade)[:, None]
    p[-fade:] *= np.linspace(1, 0, fade)[:, None]
timed = np.concatenate(pieces)
end_fade = int(1.2 * sr)
timed[-end_fade:] *= np.linspace(1, 0, end_fade)[:, None]
sf.write("timed.wav", timed, sr, subtype="FLOAT")
j = subprocess.run([FF, "-hide_banner", "-nostats", "-i", "timed.wav", "-af",
                    "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
m = json.loads(re.search(r"\{[^{}]*\}", j[j.rfind("{") - 1:], re.S).group(0))
af = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")

# 2. video graph
W, H = (1080, 1920) if vertical else (1920, 1080)
inputs, fg = [], []
for i, c in enumerate(CLIPS):
    inputs += ["-i", c]
    pad = f",tpad=stop_mode=clone:stop_duration={XF}" if i < 4 else ""
    if vertical:  # 16:9 picture in the middle of a blurred 9:16 background
        fg.append(f"[{i}:v]fps=24,split=2[b{i}][f{i}];"
                  f"[b{i}]scale=-2:{H},crop={W}:{H},boxblur=30:2,eq=brightness=-0.22[bb{i}];"
                  f"[f{i}]scale={W}:-2:flags=lanczos[ff{i}];"
                  f"[bb{i}][ff{i}]overlay=0:(H-h)/2-140,setsar=1{pad}[v{i}]")
    else:
        fg.append(f"[{i}:v]fps=24,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6:5:5:0.0,setsar=1{pad}[v{i}]")
last = "v0"
for i in range(1, 5):
    off = i * CLIP_V
    fg.append(f"[{last}][v{i}]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{i}]")
    last = f"x{i}"
total = 5 * CLIP_V
burn = f"subtitles={subs}:fontsdir={FONTS}," if subs != "none" else ""  # "none": clean picture for later cutting
fades = "" if subs == "none" else f"fade=t=in:st=0:d=0.5,fade=t=out:st={total - 1.0:.2f}:d=1.0,"
fg.append(f"[{last}]{burn}{fades}format=yuv420p[vout]")
inputs += ["-i", "timed.wav"]
cmd = [FF, "-hide_banner", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(fg),
       "-map", "[vout]", "-map", "5:a", "-af", af, "-c:v", "libx264", "-preset", "slow", "-crf", "18",
       "-r", "24", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{total:.3f}", "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print("rendered", out)
