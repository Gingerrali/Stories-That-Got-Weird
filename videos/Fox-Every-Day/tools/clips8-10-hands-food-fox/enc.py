import sys,subprocess; from h import *
V=np.load(sys.argv[1]); wav,out=sys.argv[2],sys.argv[3]
subprocess.run([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","640x360","-r","24","-i","-","-i",wav,"-map","0:v","-map","1:a","-c:v","libx264","-preset","slow","-crf","14","-pix_fmt","yuv420p","-g","240","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-t","10",out],input=V.tobytes(),check=True); print(load(out).shape)
