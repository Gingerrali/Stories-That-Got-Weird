"""Клип 11: вратата вече е отворена, когато се появи лисицата (0 кредита, около 15 сек).
Flow показа как вратата се отваря сама, а лисицата вече седи вътре. Кадри 88–109 се махат, а първата сцена (88 кадъра) се
забавя до 110 кадъра. Звукът остава непокътнат: шумът на вратата се чува, докато дядо още слуша на масата.
Пускане: fix_door_clip11.py <оригиналът от Flow.mp4> <изход.mp4>"""
import subprocess, sys
import imageio_ffmpeg
CUT, OPEN = 88, 110                      # първи кадър на втората сцена; първи кадър с отворена врата
src, out = sys.argv[1:3]
fc = (f"[0:v]trim=end_frame={CUT},setpts=(PTS-STARTPTS)*{OPEN}/{CUT},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,"
      f"tpad=stop_mode=clone:stop=30,trim=end_frame={OPEN},setpts=N/24/TB[a];"
      f"[0:v]trim=start_frame={OPEN}:end_frame=240,setpts=N/24/TB[b];[a][b]concat=n=2:v=1[v]")
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264",
                "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-g", "240", "-r", "24", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", "10", out], check=True)
