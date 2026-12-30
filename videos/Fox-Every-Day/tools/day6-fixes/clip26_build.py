"""Клип 26 целият, 10 сек, 640x360, 240 кадъра, 0 кредита. От Flow са само гласовете.
   python clip26_build.py <изход.mp4> [временна папка]
   0-6.8 сек: дядо по телефона (animate_phone.py call26); 6.8-10 сек: седнал, слушалката на гърдите, затворена уста (sit26)."""
import subprocess,sys,tempfile,imageio_ffmpeg
from pathlib import Path
FF=imageio_ffmpeg.get_ffmpeg_exe(); H=Path(__file__).resolve().parent; out=sys.argv[1]; T=Path(sys.argv[2] if len(sys.argv)>2 else tempfile.mkdtemp()); r=lambda *a: subprocess.run([str(x) for x in a],check=True)
r(sys.executable,H/'clip26_sound.py',T/'c26.wav',T/'c26_mouth.npy')
r(sys.executable,H.parent/'animate_phone.py','call26',T/'call26.mp4',f'mouth={T}/c26_mouth.npy'); r(sys.executable,H.parent/'animate_phone.py','sit26',T/'sit26.mp4')
r(FF,'-v','error','-y','-i',T/'call26.mp4','-i',T/'sit26.mp4','-i',T/'c26.wav','-filter_complex','[0:v]trim=end_frame=163,setpts=PTS-STARTPTS[a];[1:v]trim=end_frame=77,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1,scale=640:360:flags=lanczos,setsar=1[v]','-map','[v]','-map','2:a','-r','24','-frames:v','240','-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p','-g','240','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t','10',out)
