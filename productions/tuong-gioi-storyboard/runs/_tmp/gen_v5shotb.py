import json, copy, os
BASE = "runs/ink/shots"
def load(b):
    return json.load(open(os.path.join(BASE, f"{b}.config.json"), encoding="utf-8"))

def bottom_wave(y=0.65, amp=8, hz=0.85):
    return {"mask": [[0.0,y],[1.0,y],[1.0,1.0],[0.0,1.0]], "kind":"wave","amp_px":amp,"hz":hz,"waves":2.0,"pivot":[0.5,y],"feather":0.03}

def sway(mask, pivot, amp=8, hz=0.8, exclude=None, feather=0.015):
    w={"mask":mask,"kind":"sway","amp_px":amp,"hz":hz,"pivot":pivot,"feather":feather}
    if exclude: w["exclude"]=exclude
    return w

def make(beat, duration, tier, poses, warps, camera, strip_center, panel_hold=10, seed=None):
    src = load(beat)
    cfg = {
        "root_rel_to_config": "../../..",
        "panel": f"panels/ink/{beat}.png",
        "width":1920,"height":1080,"fps":30,"duration":duration,
        "seed": seed if seed is not None else src.get("seed",6),
        "vignette": src.get("vignette",0.16),
        "parallax":{"dx_px":0.0,"dy_px":0.0},
        "camera":camera,
        "strip_1s_center":strip_center,
        "intact_panel":True,
        "panel_depth":0.0,
        "panel_hold_frames":panel_hold,
        "poses":poses,
        "warps":warps,
        "eye_glows": src.get("eye_glows") or [],
        "mist_bands": src.get("mist_bands") or [],
        "mist_layers": src.get("mist_layers") or [],
        "particles": src.get("particles") or {"count":50},
    }
    if src.get("accent_glow"): cfg["accent_glow"]=src["accent_glow"]
    out=os.path.join(BASE,f"{beat}.v5.config.json")
    json.dump(cfg, open(out,"w",encoding="utf-8"), indent=2)
    total = panel_hold + sum(p["hold_frames"] for p in poses)
    print(beat, tier, f"dur={duration} frames={int(duration*30)} panel_hold={panel_hold} poses_sum={total}", poses)

pose=lambda img,hold,tween,over=0.02: {"img":img,"hold_frames":hold,"blend":"tween","tween_frames":tween,"overshoot":over}
P="panels/ink/poses/"

# b02 A 5s=150 panel10 p1 tween55 hold70 (mid 37) p2 start80 tween55 (mid107) hold85 end165 ; samples12,45,75,105,138 -> 105 within2 of107 BAD shift p1 hold75 => p2 start85 mid112 dist7 ok, total170
make("b02",5.0,"A",
 [pose(P+"b02_p1.png",75,55), pose(P+"b02_p2.png",85,55)],
 [ sway([[0.28,0.02],[0.92,0.02],[0.92,0.55],[0.30,0.75]],[0.60,0.02],amp=10,hz=0.8,exclude=[[[0.0,0.0],[0.27,0.0],[0.27,0.95],[0.0,0.95]]]),
   sway([[0.48,0.52],[0.60,0.52],[0.60,0.74],[0.48,0.74]],[0.54,0.52],amp=6,hz=1.4),
   bottom_wave(0.72,7,0.85) ],
 {"zoom0":1.14,"zoom1":1.06,"center0":[0.52,0.45],"center1":[0.50,0.48]}, 37)
# clamp check center y0.45 zoom1.14 min 0.439 ok

# b04 A 4s=120 panel10 p1 tween70 hold120 mid45 samples 9,36,60,84,110 ok
make("b04",4.0,"A",
 [pose(P+"b04_p1.png",120,70)],
 [ {"mask":[[0.08,0.05],[0.42,0.05],[0.42,0.30],[0.08,0.35]],"kind":"wave","amp_px":10,"hz":0.7,"waves":1.5,"pivot":[0.25,0.05],"feather":0.02},
   sway([[0.58,0.30],[0.76,0.30],[0.77,0.62],[0.60,0.62]],[0.67,0.30],amp=6,hz=0.9,exclude=[[[0.57,0.14],[0.71,0.14],[0.71,0.32],[0.57,0.32]]]),
   sway([[0.78,0.08],[1.0,0.08],[1.0,0.55],[0.82,0.55]],[0.89,0.08],amp=7,hz=0.6),
   bottom_wave(0.65,8,0.85) ],
 {"zoom0":1.06,"zoom1":1.14,"center0":[0.50,0.50],"center1":[0.55,0.52]}, 45)

# b06 A+ 4s panel10 p1 tween45 hold60 (mid32) p2 start70 tween45 mid92 hold70 samples10,36,60,84,110 ok
make("b06",4.0,"A+",
 [pose(P+"b06_p1.png",60,45), pose(P+"b06_p2.png",70,45)],
 [ bottom_wave(0.62,9,0.8),
   sway([[0.36,0.44],[0.59,0.44],[0.59,0.64],[0.36,0.64]],[0.47,0.44],amp=6,hz=0.6,exclude=[[[0.35,0.32],[0.53,0.32],[0.53,0.46],[0.35,0.46]]]),
   {"mask":[[0.0,0.45],[1.0,0.45],[1.0,0.72],[0.0,0.72]],"kind":"wave","amp_px":6,"hz":0.55,"waves":1.5,"pivot":[0.5,0.45],"feather":0.03,"exclude":[[[0.35,0.32],[0.53,0.32],[0.53,0.46],[0.35,0.46]],[[0.09,0.40],[0.17,0.40],[0.17,0.48],[0.09,0.48]],[[0.80,0.40],[0.88,0.40],[0.88,0.48],[0.80,0.48]]]} ],
 {"zoom0":1.18,"zoom1":1.10,"center0":[0.44,0.56],"center1":[0.48,0.52]}, 92)

# b08 A 4s panel10 p1 tween70 hold120
make("b08",4.0,"A",
 [pose(P+"b08_p1.png",120,70)],
 [ sway([[0.03,0.02],[0.97,0.02],[0.97,0.34],[0.03,0.34]],[0.5,0.02],amp=8,hz=0.7,exclude=[[[0.60,0.06],[0.90,0.06],[0.90,0.44],[0.60,0.44]]]),
   sway([[0.24,0.28],[0.56,0.28],[0.56,0.56],[0.24,0.56]],[0.40,0.28],amp=6,hz=0.6,exclude=[[[0.23,0.47],[0.49,0.47],[0.49,0.66],[0.23,0.66]]]),
   bottom_wave(0.70,8,0.85) ],
 {"zoom0":1.10,"zoom1":1.14,"center0":[0.47,0.52],"center1":[0.52,0.52]}, 45)

# b10 A+ 6s=180 panel12 p1 tween55 hold70 mid39 p2 start82 tween55 mid109 hold110 samples14,54,90,126,166 ok
make("b10",6.0,"A+",
 [pose(P+"b10_p1.png",70,55), pose(P+"b10_p2.png",110,55)],
 [ sway([[0.04,0.14],[0.50,0.14],[0.50,0.72],[0.04,0.88]],[0.27,0.14],amp=7,hz=0.5,exclude=[[[0.17,0.60],[0.31,0.60],[0.31,0.83],[0.17,0.83]]]),
   sway([[0.55,0.04],[1.0,0.04],[1.0,0.42],[0.60,0.46]],[0.77,0.04],amp=6,hz=0.55,exclude=[[[0.60,0.60],[0.79,0.60],[0.79,0.86],[0.60,0.86]]]),
   bottom_wave(0.68,8,0.8) ],
 {"zoom0":1.05,"zoom1":1.13,"center0":[0.48,0.52],"center1":[0.45,0.50]}, 109)

# b12 C 5s panel15 p1 tween80 hold140 mid55 samples12,45,75,105,138 ok(dist10)
make("b12",5.0,"C",
 [pose(P+"b12_p1.png",140,80)],
 [ sway([[0.55,0.02],[1.0,0.02],[1.0,0.46],[0.60,0.52]],[0.78,0.02],amp=5,hz=0.5),
   bottom_wave(0.72,5,0.5) ],
 {"zoom0":1.02,"zoom1":1.06,"center0":[0.50,0.50],"center1":[0.49,0.49]}, 55, panel_hold=15)

# b12/b10 eye_glows: clear questionable v4 eyes (b12 sprout mismatch, b10 none in v4 anyway=[])
for b in ["b12"]:
    p=os.path.join(BASE,f"{b}.v5.config.json"); c=json.load(open(p)); c["eye_glows"]=[]; json.dump(c,open(p,"w"),indent=2)
# b10 accent pulse on gold shell
p=os.path.join(BASE,"b10.v5.config.json"); c=json.load(open(p))
c["accent_glow"]={"depth":0.5,"feather_px":16,"color_bgr":[60,180,220],"peak_alpha":0.12,"start":0.3,"end":0.9,"polygons":[[[0.62,0.66],[0.90,0.64],[0.95,0.80],[0.65,0.84]]]}
json.dump(c,open(p,"w"),indent=2)
print("done")
