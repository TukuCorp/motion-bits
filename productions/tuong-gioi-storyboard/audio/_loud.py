import subprocess, os, re
OUT=r"C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/voice"
for f in sorted(os.listdir(OUT)):
    if f=="LICENSES.tsv": continue
    p=os.path.join(OUT,f)
    r=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","volumedetect","-f","null","NUL"],capture_output=True,text=True)
    m=re.findall(r"(mean_volume|max_volume): ([-\d.]+ dB)", r.stderr)
    print(f, m)
