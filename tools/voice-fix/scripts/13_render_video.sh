#!/bin/zsh
# usage: 13_render_video.sh MIX_WAV VIDEO_IN VIDEO_OUT
# Two-pass loudness normalisation to -14 LUFS / -1 dBTP, then mux with the untouched video stream.
set -e
MIX="$1"; VIN="$2"; VOUT="$3"
J=$(ffmpeg -hide_banner -nostats -i "$MIX" -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
get() { echo "$J" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
AF="loudnorm=I=-14:TP=-1.0:LRA=11:measured_I=$(get input_i):measured_TP=$(get input_tp):measured_LRA=$(get input_lra):measured_thresh=$(get input_thresh):offset=$(get target_offset):linear=true"
ffmpeg -hide_banner -loglevel error -y -i "$VIN" -i "$MIX" -map 0:v:0 -map 1:a:0 -c:v copy -tag:v hvc1 \
  -af "$AF" -ar 48000 -c:a aac -b:a 256k -movflags +faststart -shortest "$VOUT"
echo "rendered $VOUT"
