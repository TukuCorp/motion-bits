import json
p="runs/ink/shots/b07.v5.config.json"
cfg=json.load(open(p,encoding="utf-8"))
cfg["camera"]={"zoom0":1.06,"zoom1":1.14,"center0":[0.50,0.52],"center1":[0.515,0.50]}
cfg["strip_1s_center"]=67
cfg["panel_hold_frames"]=10
cfg["poses"]=[
 {"img":"panels/ink/poses/b07_p1.png","hold_frames":20,"blend":"tween","tween_frames":12,"overshoot":0.02},
 {"img":"panels/ink/poses/b07_p2.png","hold_frames":26,"blend":"tween","tween_frames":18,"overshoot":0.03},
 {"img":"panels/ink/poses/b07_p3.png","hold_frames":30,"blend":"tween","tween_frames":22,"overshoot":0.05,"smear_trail":True},
 {"img":"panels/ink/poses/b07_p2.png","hold_frames":17,"blend":"tween","tween_frames":11,"overshoot":0.02},
 {"img":"panels/ink/poses/b07_p3.png","hold_frames":17,"blend":"tween","tween_frames":11,"overshoot":0.04,"smear_trail":True},
]
cfg["camera_shake"]=[
 {"at_frame":78,"frames":4,"amp_px":7,"dx":1.0,"dy":0.6},
 {"at_frame":114,"frames":3,"amp_px":4,"dx":1.0,"dy":0.6},
]
# wheel warp is warps[1] (24-gon ellipse): shrink mask toward hub so only
# the spoke disc rotates; rim/tire outside the mask never moves.
w=cfg["warps"][1]
assert w["kind"]=="rotate", w["kind"]
pivot=w["pivot"]
w["mask"]=[[pivot[0]+(x-pivot[0])*0.72, pivot[1]+(y-pivot[1])*0.72] for x,y in w["mask"]]
w["amp_deg"]=0.0
w["spin_deg_per_sec"]=90.0
json.dump(cfg,open(p,"w",encoding="utf-8"),indent=2)
print("poses total frames", cfg["panel_hold_frames"]+sum(x["hold_frames"] for x in cfg["poses"]))
print("wheel spin", w.get("spin_deg_per_sec"), "amp_deg", w.get("amp_deg"))
