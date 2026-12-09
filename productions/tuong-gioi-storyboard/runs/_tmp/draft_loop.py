import subprocess, sys, json, time, os
shots = [("b04","A"),("b06","A+"),("b08","A"),("b10","A+"),("b12","C")]
only = sys.argv[1:] if len(sys.argv)>1 else None
for beat,tier in shots:
    if only and beat not in only: continue
    outdir=f"runs/_tmp/v5/{beat}"; os.makedirs(outdir,exist_ok=True)
    out=f"{outdir}/draft.mp4"
    t0=time.time()
    r=subprocess.run([sys.executable,"-X","utf8","runs/ink/tools/build_anim.py","--config",f"runs/ink/shots/{beat}.v5.config.json","--out",out,"--draft"],capture_output=True,text=True)
    print(beat,"draft rc",r.returncode,"secs",round(time.time()-t0,1),flush=True)
    if r.returncode!=0:
        print(r.stdout[-3000:]); print(r.stderr[-3000:]); continue
    g=subprocess.run([sys.executable,"-X","utf8","runs/tools/motion_gate.py",out,"--tier",tier,"--pop","--json"],capture_output=True,text=True)
    print(g.stdout,flush=True)
    json.dump({"rc":g.returncode,"gate":json.loads(g.stdout) if g.stdout.strip().startswith("{") else g.stdout}, open(f"{outdir}/draft.gate.json","w"),indent=2)
    subprocess.run(["ffmpeg","-y","-v","error","-i",out,"-vf","fps=3,scale=480:270,tile=4x3","-frames:v","1",f"{outdir}/strip.png"])
    print(beat,"strip done",flush=True)
print("ALLDONE")
