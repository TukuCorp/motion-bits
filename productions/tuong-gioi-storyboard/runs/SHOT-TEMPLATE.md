# SHOT-TEMPLATE — build one ink shot from one items-all.tsv row

> ## INTACT PANEL RULE (amendment — overrides everything below on this point)
>
> **Keep the panel INTACT as one layer. No polygon cutouts and no
> inpainted plates on characters, creatures, or anything touching them.**
> (Judge r2: cutout parallax left matte halos around heads and detached
> limbs — art fidelity 3/5 even after seam fixes. Pilot r3 re-rendered
> intact and the halos are gone.)
>
> Allowed motion/FX on the intact panel:
> - Camera move on the whole panel (crop-cover zoom, crane, push, pan).
> - Eye/accent glow sprites (dim→ignite bloom, shell/bead accent wash).
> - Separate semi-transparent mist/smoke/ink/particle **overlay** layers
>   drifting over the panel. Parallax is allowed only *between overlay
>   layers* (and panel-vs-overlay), never by cutting the panel.
> - Light/colour grading moves (vignette, grain, subtle grade).
>
> **Default config = no cutout layers:** `"intact_panel": true`,
> `"panel_depth": 0.5`, `"layers": []`. The builder's legacy cutout mode
> (`intact_panel: false`) is retired — do not use it for new shots, and
> re-render any already-rendered cutout shot this way.

Proven on pilot ink-b06 (`runs/ink/shots/b06.md`: r1 33 min judge FAIL;
r2 seam/camera/FX fixes scored camera/FX pass but art 3 on matte halos;
r3 intact-panel re-render). Another agent needs only this file plus the repo. Free/local only, one
render at a time (RAM is tight). Work inside
`productions/tuong-gioi-storyboard/`; throwaway files in `runs/_tmp/`.
UTF-8 everywhere; code files ≤ 1000 lines.

## Inputs (read first)

- Row for your shot in `night/items-all.tsv` (id, beat, time, panel, cam, fx, ref).
- Timing + scene for the beat in `beats.json` (`beats[]`).
- Panel pixels: `panels/ink/<beat>.png`. Ref frame: `site/img/ref-<ref>.jpg`.
- Builder: `runs/ink/tools/build_shot.py` with a per-shot config copied
  from `runs/ink/shots/b06.config.json`.

Hard rules: never redraw a character/scene in code — every frame is panel
pixels plus overlays (mist, particles, accent glows, grain). No downloads
over 200 MB. Look at your own keyframes before scoring; be strict.

## Step 1 — Inspect the panel on a grid

Make a 5% grid overlay and open it, SB = storyboard folder:

```python
import cv2
im = cv2.imread("panels/ink/b06.png"); h, w = im.shape[:2]; out = im.copy()
for i in range(21):
    x = int(i*w/20); cv2.line(out,(x,0),(x,h),(0,0,255),1)
    cv2.putText(out,str(i*5),(x+2,18),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,0,255),1)
for j in range(11):
    y = int(j*h/10); cv2.line(out,(0,y),(w,y),(255,0,0),1)
    cv2.putText(out,str(j*10),(2,y+14),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
cv2.imwrite("runs/_tmp/b06_grid.png", out)
```

Read coordinates off the grid (percent ÷ 100 = normalized). Also find
accent colours (teal eyes etc.) automatically — clusters where green
dominates:

```python
import numpy as np, cv2
b,g,r = [c.astype(int) for c in cv2.split(im)]
mask = ((g>r+25)&(g>b+10)&(g>90)).astype(np.uint8)*255
n,lab,stats,cents = cv2.connectedComponentsWithStats(mask,8)
for i in range(1,n):
    if stats[i,4] >= 8:
        print(round(float(cents[i][0]/w),3), round(float(cents[i][1]/h),3), int(stats[i,4]))
```

Pick eye/accent centroids from clusters whose size matches an eye
(50–250 px at panel size); ignore necklace/shell clusters unless the fx
column says to glow them.

## Step 2 — Write the shot config

Copy `b06.config.json` to `runs/ink/shots/<beat>.config.json` and retune.
Keep `"root_rel_to_config": "../../.."`, width 1920, height 1080, fps 30,
duration = beat length from beats.json (b06 = 4.0 s).

Panel layer (intact, per the rule at the top): set
`"intact_panel": true`, `"panel_depth": 0.5`, `"layers": []`. The whole
panel is one sharp layer; the camera (below) moves it, overlays drift
over it with their own depths. Polygons are now used *only* as soft
masks for overlay tints (e.g. `accent_glow` on a shell/beads/lantern —
a tint sprite over intact pixels, never a cutout), read off the grid in
normalized coords with generous feather (≥14 px) so the tint edge melts
into the art. Eye positions come from Step 1's cluster detection; each
eye's `depth` should match its subject's approximate plane only so the
glow tracks the panel's small parallax shift.

Camera (`camera.zoom0/zoom1/center0/center1`, eased in-out; centres are
fractions of the panel). Map the row's `cam` column:

| cam phrase | zoom0 → zoom1 | centre0 → centre1 |
|---|---|---|
| Crane up from A to B | 1.55 → 1.15 | A low/tight → B high/wide (recipe below) |
| Low push-in | 1.05 → 1.30 | fixed on subject |
| Slow dolly through X | 1.25 → 1.10 | X-side → centre |
| Pull-back reveal | 1.35 → 1.00 | subject → group centre |
| Side truck | 1.15 → 1.15 | pan centre along the row |

**Clamp rule (mandatory):** at both ends, `0.5/zoom ≤ centre ≤ 1 − 0.5/zoom`
on each axis, or the crop samples outside the canvas and you get
replicated-edge streaks. Check both zoom0/centre0 and zoom1/centre1.
`parallax` default `{"dx_px": -12, "dy_px": 14}` (depth-1.0 total shift,
synced to the camera ease); flip signs for pans in the other direction.
Keep amplitudes at this scale: with an intact panel the parallax only
separates overlays from the panel, and large shifts misregister glows.

**Crane-up recipe (judge fix, proven on b06 r2):** a crane is
centre-translation + gentle scale, not a zoom-out. Start tight and low:
zoom0 1.5–1.6, centre0 on the low subject (e.g. Linh + shore) clamped so
the subject's feet/shore are *inside* the start frame. End wide and
high: zoom1 1.1–1.2, centre1 raised by ≥ 0.08 of frame height and on the
upper subject. **Feet rule:** at *both* ends the source crop must contain
the low subject's feet/shore line: `centre_y + 0.5/zoom ≥ subject_bottom`
(subject_bottom ≈ 0.97 for feet at the panel bottom, plus its parallax
shift ≈ depth×dy/H). Check start and end numerically before rendering —
clipping feet at k5 was a P3 fail on the first pilot. B06 r2 numbers:
zoom 1.55→1.15, centre (0.37,0.665)→(0.49,0.555), parallax dy 14 px —
k1 tight on Linh/shore with feet in frame, k5 elders dominate with her
feet still on the rock line.

FX overlays (from the row's `fx` column):

- `eye_glows`: one entry per eye from Step 1 — `{x, y, radius_px`
  26–34, `depth` = that subject's layer depth, `color_bgr` accent
  (teal = [165,191,47]), `base_alpha` 0.18–0.22, `peak_alpha` ≤ 0.85,
  `ignite_start`/`ignite_end` as shot fractions, staggered hero first}.
  **Ignite recipe (judge fix):** panel eyes are often already bright, so
  a glow-only ramp reads static between keyframes. Add
  `"dim_alpha": 0.55–0.65` (dark sprite mutes the panel eye at shot
  start, fading out as ignition rises), `"base_alpha": 0.08`,
  `"peak_alpha": 0.95–1.0`, `"halo_scale": 2.2–2.4` +
  `"halo_alpha": 0.45–0.5` (wide soft bloom sprite), radius up to 44 on
  hero eyes. Verify dim→bright progression k1 vs k5 in the crops before
  scoring. Stagger windows: hero ignites ~0.25–0.62 of the shot, far
  subjects ~0.55–0.88.
- `accent_glow` (optional): a polygon (shell, beads, lantern) gets a
  colour wash, `peak_alpha` ≤ 0.15 — more flattens the ink linework.
- `mist_bands`: 2–3 seeded soft-noise bands `{y, height_px, alpha`
  0.05–0.30, `depth`, `drift_x_px` −90…+90}`. Keep bands off faces and
  off hero shells; alpha is peak-normalized noise, so 0.16 already
  reads as a blur patch on dark art — stay ≤ 0.10 over subjects.
- `particles`: `{"count": 70}` soft ink motes (seeded, deterministic).
- `vignette` 0.14–0.18. Grain is built in (static, subtle).
- `mist_layers` (judge fix — use these, not just `mist_bands`): 1–2
  independent puff-cluster layers that drift horizontally as separate
  strata: `{y: 0.62–0.9 (below faces), height_px: 150–180, alpha:
  0.3–0.45, depth: 0.8 mid / 1.0 foreground, drift_x_px: ±200–260 total
  over the shot (opposite signs mid vs foreground), tint_bgr slightly
  darker/cooler than the panel mist (e.g. [205,212,218]) so the layer
  reads against the panel's own mist, seed, puffs: 24–26}`. Full-width
  `mist_bands` alone do not read as moving layers in stills. Keep mist
  alpha ≤ ~0.35 where a layer crosses the hero figure, or it veils her
  (b06 r2 lowered the mid layer to y 0.67 / alpha 0.32 for exactly this).

## Why no cutouts (post-mortem: pilot r1 → r2 → r3)

r1 cutout parallax smeared faces and detached a shell arc (art 3).
r2 added front-priority mask subtraction, a blurred plate, tiny
parallax and silhouette-safe polygons — camera/FX passed, but agy r2
still found a blurry matte halo around the right elder's head/neck and
its front leg separated from its body (art 3). The halo is inherent to
feathered mattes over busy ink art; no amount of seam polish removes it
reliably across a horde of shots. Hence the Intact Panel Rule at the
top: one sharp panel layer + camera + overlays. Depth now comes from
(a) the camera move itself, (b) overlay strata drifting at different
depths/drifts over the panel, (c) vignette/grain/grade. Keep panel
parallax tiny (`panel_depth` 0.5 with parallax dx −12 / dy +14 px) so
glow sprites and overlays stay registered to the art. Still crop every
face at 100% from k2/k5 before scoring — now checking that *overlays*
(glow halos, mist puffs) never blot or veil a face.

For fx phrases with no builder feature (e.g. "chain whip", "tear falls"),
use the closest overlay primitives: accent_glow on the moving object
with a late ignite window, a mist band as dust/smoke, particles for
debris. Never draw the object itself.

## Step 3 — Render

From the storyboard folder (SB), one render at a time:

```
python -X utf8 runs/ink/tools/build_shot.py --config runs/ink/shots/<beat>.config.json --out runs/ink/shots/<beat>.mp4 --keyframes runs/ink/shots --keyframe-prefix <beat>
```

Writes `<beat>.mp4` (exact frame count = duration×30, H.264 yuv420p, no
audio) and `<beat>_k1..k5.png` at 8/30/50/70/92% of the shot. A 4 s shot
renders in ~1–2 min. Verify:

```
ffprobe -v error -show_entries format=duration -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_frames -of default=noprint_wrappers=1 runs/ink/shots/<beat>.mp4
```

## Step 4 — Look, fix, score

Open all 5 keyframes (make a contact sheet if useful) and check, in order:

1. Faces/pixels intact, no smearing/warping at layer edges? Crop every
   face at 100% from k2 and k5 — any matte seam/halo, detached limb or
   overlay veiling a face is an automatic art-fidelity fail (panel must
   be intact; only glow/mist overlays may touch faces, lightly).
2. Ghost slivers where a shifted layer reveals the plate? → widen that
   polygon past the silhouette; widen feather slightly.
3. Streaks at frame edges (bottom especially)? → camera clamp rule;
   strips touching the edge need `"inpaint_plate": false`.
4. Glow blobs too big/flat? → lower peak_alpha / radius; glows must sit
   inside the eye/object shape.
5. Mist reading as digital blur patches? → lower alpha, move band y off
   the subject, reduce height.

Iterate (max ~8). Then self-score 1–5 on: art fidelity · camera · FX ·
style match (vs panel + ref frame) · story read (< 2 s, sound off).
Pass = every score ≥ 4. Write `runs/ink/shots/<beat>.md`: what was done,
minutes taken (timestamp start/end of your build), fixes, self-score
table, verdict. No score ≥ 4 needed from yourself to ship the file —
report honestly; the judge re-scores.

## Step 5 — Put it in the spine

Regenerate the HyperFrames spine so the slot swaps still → clip
auto-detects `shots/<beat>.mp4`:

```
python -X utf8 runs/ink/build_spine.py
```

(from SB root). Then, from `runs/ink/`, check + look at the slot:

```
node "C:/Users/tukum/Downloads/motion-bits/.opencode/skills/hyperframes/scripts/plugin-cli.mjs" check --json
node "C:/Users/tukum/Downloads/motion-bits/.opencode/skills/hyperframes/scripts/plugin-cli.mjs" snapshot --at <slot midpoint>
```

(slot midpoint = beat start + duration/2 from beats.json.) Fix every
check error before reporting; warnings about nested structure are known
and acceptable on the spine (single-file composition by design).

## Troubleshooting (from the pilot)

| Symptom | Cause | Fix |
|---|---|---|
| Vertical streaks along bottom edge | Camera centre outside clamp, or BORDER_REPLICATE smear | Clamp centres; layer warps already use transparent borders — don't change that |
| Pale vertical smears above a foreground strip | Plate inpaint showing where strip shifted | `"inpaint_plate": false` on that layer; raise its top polygon |
| Dark sliver floating near a head | Mask cut through hair/head edge | Extend polygon past silhouette |
| Shell/object turns flat colour | Accent glow peak_alpha too high | ≤ 0.15, feather ≥ 14 |
| White blur patch on subject | Mist band alpha/peak too strong there | alpha ≤ 0.10 over subjects, move band |
| Eyes glow outside sockets | Wrong centroid or radius | Re-detect clusters (Step 1), radius 26–34 px |
| Smeared seam / matte halo around a head, detached limb | Cutout parallax (retired method) | Intact panel rule: intact_panel true, layers [], camera + overlays only |
| Detached dark arc floating above a shell/head | Inpainted plate edge (retired method) | Intact panel; if seen, a cutout config slipped in — rebuild intact |
| Eyes look static k1→k5 | Panel eyes already bright; glow-only ramp invisible | dim_alpha 0.55–0.65 + halo_scale 2.2–2.4 + peak_alpha ~1.0 (ignite recipe) |
| Mist indistinguishable from panel mist | Full-width bands only, near-white tint | mist_layers puff strata, ±200–260 px drift, tint darker than panel mist, y below faces |
| Hero figure washed out / veiled | Mist layer crossing her at high alpha | alpha ≤0.35 over figures; move band y down to water/legs zone |
| Feet clipped at k5 (crane) | End crop bottom above feet+parallax | Feet rule: centre_y + 0.5/zoom1 ≥ subject_bottom at both ends |
| Build fails "panel not found" | root_rel_to_config wrong | It is "../../.." from `runs/ink/shots/` |
