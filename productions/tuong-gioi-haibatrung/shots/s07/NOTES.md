# hbt-s07 — Tù Và Cổ & Rơi Vào Mỏ Kim Tiền — NOTES

Build: `index.html` + `scene.js` (453 lines) in `shots/s07/`, importing the shared
`comic-engine.js` (untouched). Deterministic: all randomness seeded via `mulberry32` at
init; `window.renderAt(t)` is a pure function of t (the only `Math.random` string in the
file is in a comment).

## Shot as built
- **0.0–2.2 s (ref #12 homage):** soft-focus ECU on pale cream sky `#FBF5D9`. Two curved
  sage-green/bronze war horns (main + smaller back horn) are lifted by gripping hands in
  crimson/sage sleeves. Whole ECU layer softened via `drawBlurredLayer` (blur 3.4→1.7 px
  racking sharper as the horns lift; back horn +1.6 px softer). Sound rings pulse from
  the main bell from t=0.55 s.
- **t=2.2 s:** hard cut.
- **2.2–6.0 s (ref #18 homage):** high wide cream void, dark olive cliff with angular
  strata edge on the left. Teen Linh (crimson/white, gold waist belt, white underskirt
  hem) tumbles diagonally upper-centre → lower-right (~100° slow rotation) amid a storm
  of spiralling + streaming golden votive papers (gold-foil stamp + crimson seal) and
  crimson-fletched arrows with gold tips. A smaller sage companion tumbles farther
  up-left (echo of ref #18's falling pair). Slow diagonal camera drift; near papers/
  arrows whip past in a blurred foreground layer (DOF, 6 px). Corner badge on all frames.

## Render & probe
Command: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s07 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s07/s07.mp4 --stills`

Renderer output: `rendered: .../s07.mp4  6.000s  1920x1080 @ 24/1  frames=144`

ffprobe (key lines):
```
codec_name=h264  codec_type=video  width=1920  height=1080  r_frame_rate=24/1
avg_frame_rate=24/1  duration=6.000000  nb_frames=144
codec_name=aac   codec_type=audio  sample_rate=48000  channels=2  duration=6.000000
format_name=mov,mp4,m4a,3gp,3g2,mj2  duration=6.000000  size=4888586
```
⇒ 6.0 s, 1920×1080, 24 fps, audio stream present. ✔

## Visual self-check (stills looked at full-res: start / mid / end)
Iterated 3 stills rounds with my own eyes (`--only-stills` → `sheet.jpg` → fixes):
1. Round 1: grip fingers were along the tube (toe-like) and sleeves were red cones;
   horns read as straight pipes. → fingers rebuilt across the tube sized to local tube
   width, sleeves drawn behind the horn as slanted arms, horns re-curved into arcs.
2. Round 2: bells read as cannon muzzles; Linh's hair was a spiky crown, sash a plank,
   arrows bare twigs, cliff a wavy curtain. → bells in 3/4 trumpet profile, hair as one
   swept mass trailing up-left, arrows given bold crimson vanes + gold tips, cliff
   rebuilt with angular strata edge.
3. Round 3: scarf read as a blade/dish at her face, gold breastplate+belt stacked like
   a crate → both removed (belt only); paper foil stamp shrunk/darkened.

Final sheet: ECU shows two curved horns clearly lifted by wrapping hands (soft focus
kept); fall shows Linh readable at centre with closed wind-squeezed eyes, cliff left,
dense paper storm and clearly crimson-fletched arrows; badge present every frame. No
Vietnamese body text in this shot (badge only), so no diacritic-splitting risk.

Honest remaining weaknesses: sleeves still read slightly pillar-like (straight slanting
arms); Linh's streaming hair is a stylised black mass rather than separated locks;
votive papers lean "banknote" from their rectangular stamp; the distant sage companion
is a simple doll-scale silhouette.
