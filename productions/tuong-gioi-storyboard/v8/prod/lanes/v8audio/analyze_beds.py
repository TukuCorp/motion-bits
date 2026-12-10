import subprocess, numpy as np, pathlib, json
root=pathlib.Path(__file__).parent
files={"A":"raw/A-ru-flow.wav","B":"raw/B-hanh-trinh-flow.wav","C":"raw/C-su-thi-flow.wav"}
out={}
for k,rel in files.items():
    p=str(root/rel)
    raw=subprocess.check_output(["ffmpeg","-v","error","-i",p,"-map","0:a:0","-ac","1","-ar","8000","-f","f32le","-"])
    x=np.frombuffer(raw,dtype=np.float32).copy()
    sr=8000
    n=len(x)//sr
    rms=[]
    for i in range(n):
        seg=x[i*sr:(i+1)*sr]
        rms.append(float(np.sqrt(np.mean(seg**2)+1e-12)))
    db=[round(20*np.log10(r+1e-9),1) for r in rms]
    out[k]={"dur_s":n,"rms_db_1s":db}
    print(f"\n== {k} dur={n}s")
    # 5s block means (dB mean of RMS linear -> db)
    for s in range(0,n,5):
        blk=rms[s:s+5]
        if blk:
            print(f"{s:3d}-{s+5:3d} {20*np.log10(np.mean(blk)+1e-9):6.1f} dBFS  max1s={max(db[s:s+5]):.1f}")
    print("1s db:", db)
(root/"rms_analysis.json").write_text(json.dumps(out,indent=1),encoding="utf-8")
print("\nwrote rms_analysis.json")
