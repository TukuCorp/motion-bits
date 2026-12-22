import sys, subprocess, numpy as np
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar","24000","-f","f32le","-"],capture_output=True).stdout, np.float32)
    h = 2400; r = np.array([np.sqrt(np.mean(x[i:i+h]**2)+1e-12) for i in range(0,len(x)-h,h)]); db = 20*np.log10(r)
    print(f[-14:], f"{len(x)/24000:.2f}s", "per 0.5s dB:", " ".join(f"{i/2:.0f}:{db[i*5:i*5+5].max():.0f}" if i%2==0 else f"{db[i*5:i*5+5].max():.0f}" for i in range(len(db)//5)))
    j = np.diff(db); on = sorted(np.argsort(-j)[:14]); print("  onsets", " ".join(f"{(k+1)/10:.1f}(+{j[k]:.0f}->{db[k+1]:.0f})" for k in on))
