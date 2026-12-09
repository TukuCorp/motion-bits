import json
p="runs/ink/shots/b07.v5.config.json"
cfg=json.load(open(p,encoding="utf-8"))
w=cfg["warps"][1]
assert w["kind"]=="rotate"
pivot=w["pivot"]
# shrink inner-disc mask further toward hub (0.72 was applied in cfg; x0.86 more)
w["mask"]=[[pivot[0]+(x-pivot[0])*0.86, pivot[1]+(y-pivot[1])*0.86] for x,y in w["mask"]]
w["kind"]="spin_ellipse"
w["amp_deg"]=12.0
w["hz"]=0.5
w.pop("spin_deg_per_sec",None)
w["feather_px"]=20
w["harden"]=True
left=[[0.24,0.42],[pivot[0],0.42],[pivot[0],0.905],[0.24,0.905]]
# keep existing boy-face exclude (first entry), add Linh-side left-half exclude
w["exclude"]=[w["exclude"][0], left]
json.dump(cfg,open(p,"w",encoding="utf-8"),indent=2)
print("wheel:",w["kind"],"amp_deg",w["amp_deg"],"hz",w["hz"],"harden",w.get("harden"),"excludes",len(w["exclude"]))
