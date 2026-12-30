# -*- coding: utf-8 -*-
"""Досегашният пълен клип + новите клипове по ред, без повторно кодиране.
   python assemble_day2.py <първите 50 сек.mp4> <clip6.mp4> <clip7.mp4> <clip8.mp4> <изход.mp4>
   Спира, ако дължината не е точно 10 сек на клип или ако картината някъде липсва."""
import re, subprocess, sys, tempfile
from pathlib import Path
import imageio_ffmpeg, numpy as np
FF = imageio_ffmpeg.get_ffmpeg_exe(); parts, out = [Path(p).resolve() for p in sys.argv[1:-1]], sys.argv[-1]
def frames(p, a=None):
    r = subprocess.run([FF, '-v', 'error', '-i', str(p), '-vf', 'scale=64:36', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True, check=True)
    assert not r.stderr, r.stderr.decode(); return np.frombuffer(r.stdout, np.uint8).reshape(-1, 36, 64).astype(int)
def sound(p):
    r = subprocess.run([FF, '-v', 'error', '-i', str(p), '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(r, np.int16) / 32768
size = lambda p: re.search(r'Video:.*?(\d{3,4}x\d{3,4})', subprocess.run([FF, '-hide_banner', '-i', str(p)], capture_output=True).stderr.decode()).group(1)
assert len({size(p) for p in parts}) == 1, [(p.name, size(p)) for p in parts]  # различен размер се чупи при сглобяване без кодиране
src = [frames(p) for p in parts]; assert all(len(s) % 240 == 0 for s in src), [len(s) for s in src]
with tempfile.TemporaryDirectory() as d:
    lst = Path(d) / 'list.txt'; lst.write_text(''.join(f"file '{p}'\nduration {len(s) / 24:.3f}\n" for p, s in zip(parts, src)), encoding='utf-8')
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', '-movflags', '+faststart', out], check=True)
v, a = frames(out), sound(out); w = np.concatenate(src); assert len(v) == len(w), len(v)
print('кадри', len(v), '| най-голяма разлика с клиповете', int(np.abs(v - w).max()), '| черни кадри', int((v.mean((1, 2)) < 4).sum()), '| звук %.2f сек' % (len(a) / 16000))
for t in np.cumsum([len(s) // 24 for s in src])[:-1]: q = a[int((t - .05) * 16000):int((t + .05) * 16000)]; print(f'място на рязане {t} сек: най-голям скок в звука {np.abs(np.diff(q)).max():.3f}')
