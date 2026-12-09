import subprocess, json
mp4 = r"runs/ink/tuong-gioi-ink-v5ab.mp4"
r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size","-show_entries","stream=width,height,r_frame_rate,nb_frames,codec_name","-of","json",mp4],capture_output=True,text=True)
print(r.stdout)
times = ",".join(str(t) for t in range(1,60,2))
cmd = ["ffmpeg","-y","-v","error","-i",mp4,"-vf",f"select='eq(n\\,0)',fps=1", ]  # placeholder unused
# extract frames at odd seconds via select on timestamp
vf = "fps=1,scale=480:270,tile=6x5:padding=4:margin=4"
# fps=1 gives frames at ~0.5,1.5,... offset: use trim start 0.5
subprocess.run(["ffmpeg","-y","-v","error","-ss","0.5","-i",mp4,"-vf","fps=1,scale=480:270,tile=6x5:padding=4:margin=4","-frames:v","1","runs/ink/tuong-gioi-ink-v5ab_sheet.png"],check=True)
print("sheet done")
