import subprocess, re, os, json
here = os.path.dirname(os.path.abspath(__file__))
for name in ("score-v7-pilot.wav", "ab-1.wav", "ab-2.wav"):
    p = os.path.join(here, name)
    r = subprocess.run(["ffmpeg","-v","info","-i",p,"-filter_complex","ebur128=peak=true","-f","null","-"],capture_output=True,text=True)
    tail = r.stderr[-3000:]
    m = re.search(r"Integrated loudness:\s*\n\s*I:\s*(-?[\d.]+) LUFS.*?True peak:\s*\n\s*Peak:\s*(-?[\d.]+) dBFS", tail, re.S)
    probe = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_name,sample_rate,channels","-of","csv=p=0",p],capture_output=True,text=True)
    print(name, "|", probe.stdout.strip().replace("\n"," "), "| I:", m.group(1) if m else "?", "LUFS | TP:", m.group(2) if m else "?", "dBFS")
