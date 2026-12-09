import json, subprocess, os
base = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"
for beat in ("b02", "b06", "b08"):
    normal = json.load(open(os.path.join(base, f"runs/_tmp/v5/{beat}_gate_normal.json"), encoding="utf-16"))
    noov = json.load(open(os.path.join(base, f"runs/_tmp/v5/{beat}_gate_noov.json"), encoding="utf-16"))
    thr = normal["threshold"]
    ok = normal["pass"] and noov["pass"] and noov["score"] >= 0.6 * thr and normal["pop_pass"] and noov["pop_pass"]
    out = {"normal": normal, "no_overlays": noov, "overall_pass": bool(ok)}
    dst = os.path.join(base, f"runs/ink/shots/{beat}.v5.gate.json")
    json.dump(out, open(dst, "w", encoding="utf-8"), indent=2)
    print(beat, "score", round(normal["score"],4), "noov", round(noov["score"],4),
          "pop", round(normal["pop_score"],3), round(noov["pop_score"],3),
          "pop_local", round(normal["pop_local_score"],3), round(noov["pop_local_score"],3),
          "cam", round(normal["cam_mean"],3), "overall", ok)
    for suf in (".v5.mp4", ".v5_noov.mp4"):
        p = os.path.join(base, f"runs/ink/shots/{beat}{suf}")
        info = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=width,height,r_frame_rate","-show_entries","format=duration","-of","json",p], text=True))
        st = info["streams"][0]
        print(" ", beat+suf, st["width"], "x", st["height"], st["r_frame_rate"], info["format"]["duration"])
