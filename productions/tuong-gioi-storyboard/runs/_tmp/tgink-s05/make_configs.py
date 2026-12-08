import json, os
os.makedirs("runs/ink/shots", exist_ok=True)
FULL = [[[0.0,0.0],[1.0,0.0],[1.0,1.0],[0.0,1.0]]]
def base(beat, dur, seed, vig, cam, cover):
    return {"root_rel_to_config":"../../..", "panel":cover, "width":1920,"height":1080,"fps":30,
            "duration":dur,"seed":seed,"vignette":vig,"parallax":{"dx_px":0.0,"dy_px":0.0},
            "camera":cam,
            "layers":[{"name":"panel_intact","depth":0.0,"feather_px":0,"inpaint_plate":False,"polygons":FULL}],
            "plate_blur_sigma":0.5,"plate_dilate_px":1,"mask_priority_subtract":False}

b11 = base("b11",4.0,11,0.20,{"zoom0":1.06,"zoom1":1.30,"center0":[0.50,0.495],"center1":[0.503,0.545]},
           "runs/_tmp/tgink-s05/b11_cover.png")
b11.update({
 "mist_layers":[
   {"y":0.88,"height_px":150,"alpha":0.22,"depth":1.0,"drift_x_px":-170.0,"drift_y_px":4.0,"tint_bgr":[208,214,220],"seed":41,"puffs":20},
   {"y":0.14,"height_px":120,"alpha":0.10,"depth":0.8,"drift_x_px":160.0,"drift_y_px":-3.0,"tint_bgr":[216,220,224],"seed":42,"puffs":16}],
 "particles":{"count":22},
 "eye_glows":[
   {"x":0.5128,"y":0.7879,"radius_px":30,"depth":0.0,"color_bgr":[165,191,47],"core_color_bgr":[235,255,165],"base_alpha":0.15,"peak_alpha":0.75,"halo_scale":2.0,"halo_alpha":0.35,"ignite_start":0.18,"ignite_end":0.75},
   {"x":0.5064,"y":0.5332,"radius_px":70,"depth":0.0,"color_bgr":[170,195,190],"core_color_bgr":[230,240,235],"base_alpha":0.05,"peak_alpha":0.28,"halo_scale":1.8,"halo_alpha":0.25,"ignite_start":0.45,"ignite_end":0.90}],
 "grade":{"brightness0":0.99,"brightness1":1.02,"contrast0":1.0,"contrast1":1.07},
 "intact_fx":{
   "focus_pull":{"x":0.5064,"y":0.5332,"rx_px":235,"ry_px":195,"feather_sigma":40.0,"start_alpha":0.72,"blur_sigma":9.0,"start":0.12,"end":0.85},
   "tear_fall":{"x0":0.5128,"y0":0.76,"x1":0.516,"y1":0.89,"fall_start":0.22,"fall_end":0.82,"peak_alpha":0.32,"color_bgr":[185,232,200],"rx_px":15,"ry_px":30},
   "ripples":{"x":0.5064,"y":0.5332,"aspect":0.62,
     "rings":[{"start":0.30,"end":0.92,"max_rx_px":430,"peak_alpha":0.55},{"start":0.50,"end":0.98,"max_rx_px":360,"peak_alpha":0.45}]}}})

b12 = base("b12",5.0,12,0.15,{"zoom0":1.0,"zoom1":1.0,"center0":[0.5,0.5],"center1":[0.5,0.5]},
           "runs/_tmp/tgink-s05/b12_cover.png")
b12.update({
 "mist_layers":[
   {"y":0.66,"height_px":170,"alpha":0.30,"depth":1.0,"drift_x_px":230.0,"drift_y_px":-4.0,"tint_bgr":[214,220,224],"seed":51,"puffs":26},
   {"y":0.84,"height_px":150,"alpha":0.34,"depth":1.0,"drift_x_px":-210.0,"drift_y_px":3.0,"tint_bgr":[202,210,216],"seed":52,"puffs":24}],
 "particles":{"count":45},
 "eye_glows":[
   {"x":0.4775,"y":0.818,"radius_px":20,"depth":0.0,"color_bgr":[165,191,47],"core_color_bgr":[235,255,165],"base_alpha":0.08,"peak_alpha":0.58,"halo_scale":2.0,"halo_alpha":0.28,"ignite_start":0.25,"ignite_end":0.80},
   {"x":0.6357,"y":0.77,"radius_px":54,"depth":0.0,"color_bgr":[190,200,205],"core_color_bgr":[235,235,230],"base_alpha":0.04,"peak_alpha":0.20,"halo_scale":1.7,"halo_alpha":0.50,"ignite_start":0.50,"ignite_end":0.95}],
 "grade":{"brightness0":0.98,"brightness1":1.03,"contrast0":1.0,"contrast1":1.04},
 "intact_fx":{
   "brush_sweep":{"x0_frac":0.06,"x1_frac":0.64,"y_frac":0.30,"height_px":240,"reveal_start":0.04,"reveal_end":0.34,"fade_start":0.50,"fade_end":0.78,"peak_alpha":0.36,"color_bgr":[52,54,56],"seed":61}}})

for name,cfg in [("b11",b11),("b12",b12)]:
    # clamp check
    cam=cfg["camera"]
    for z,c in [(cam["zoom0"],cam["center0"]),(cam["zoom1"],cam["center1"])]:
        lo=0.5/z; hi=1-lo
        assert lo-1e-9<=c[0]<=hi+1e-9 and lo-1e-9<=c[1]<=hi+1e-9, (name,z,c,lo,hi)
    with open(f"runs/ink/shots/{name}.config.json","w",encoding="utf-8") as f:
        json.dump(cfg,f,indent=2)
    print(name,"config written, clamp ok")
