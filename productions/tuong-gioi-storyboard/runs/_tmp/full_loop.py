import subprocess, sys, json, time, os
TIER={"b02":"A","b04":"A","b06":"A+","b08":"A","b10":"A+","b12":"C"}
def run(cmd,label):
    t0=time.time(); r=subprocess.run(cmd,capture_output=True,text=True)
    print(label,"rc",r.returncode,"secs",round(time.time()-t0,1),flush=True)
    if r.returncode!=0:
        print(r.stdout[-2500:]); print(r.stderr[-2500:])
    return r
def gate(mp4,tier):
    r=subprocess.run([sys.executable,"-X","utf8","runs/tools/motion_gate.py",mp4,"--tier",tier,"--pop","--json"],capture_output=True,text=True)
    print(r.stdout,flush=True)
    return json.loads(r.stdout)

for beat in sys.argv[1:]:
    tier=TIER[beat]
    cfg=f"runs/ink/shots/{beat}.v5.config.json"
    out=f"runs/ink/shots/{beat}.v5.mp4"
    run([sys.executable,"-X","utf8","runs/ink/tools/build_anim.py","--config",cfg,"--out",out,"--keyframes","runs/ink/shots","--keyframe-prefix",f"{beat}.v5","--strip",f"runs/ink/shots/{beat}.v5_strip_full.png","--strip-1s",f"runs/ink/shots/{beat}.v5_strip_1s.png"],beat+" full")
    g1=gate(out,tier)
    noov=f"runs/ink/shots/{beat}.v5_noov.mp4"
    run([sys.executable,"-X","utf8","runs/ink/tools/build_anim.py","--config",cfg,"--out",noov,"--no-overlays"],beat+" noov")
    g2=gate(noov,tier)
    json.dump({"normal":g1,"no_overlays":g2},open(f"runs/ink/shots/{beat}.v5.gate.json","w"),indent=2)
    pr=subprocess.run(["ffprobe","-v","error","-show_entries","stream=width,height,r_frame_rate:format=duration","-of","json",out],capture_output=True,text=True)
    print(beat,"ffprobe",pr.stdout,flush=True)
    print(beat,"DONE pass_normal=",g1.get("pass"),"noov_score=",round(g2.get("score",0),4),"noov_thr60=",round(0.6*g2.get("threshold",0),4),flush=True)
print("ALLDONE")
