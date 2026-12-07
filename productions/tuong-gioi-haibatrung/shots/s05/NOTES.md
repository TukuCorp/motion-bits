# hbt-s05 NOTES — Trao Mai Rùa & Giọt Nước Mắt (Double ECU)

Date: 2026-12-07 (+07). Work folder: `productions/tuong-gioi-haibatrung/shots/s05/`.
Files: `index.html`, `scene.js` (334 lines), `s05.mp4`, `sheet.jpg`, `frames/start.png|mid.png|end.png`.

## Render

Full render (108 frames, stills included):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s05 --width 1920 --height 1080 --fps 24 --duration 4.5 --out productions/tuong-gioi-haibatrung/shots/s05/s05.mp4 --stills
```

Renderer output: `rendered: .../s05.mp4  4.500s  1920x1080 @ 24/1  frames=108`

Iteration loop: `--only-stills` first, inspected `sheet.jpg` and full-size
`frames/start.png|mid.png|end.png` against `teardown/hai-ba-trung/contact.jpg` #08/#09
(plus the enlarged `frames/shot_008.jpg` / `shot_009.jpg`), refined over 4 still rounds,
plus one alpha-fade fix re-render. Single refinement rounds fixed: shell reading as a flat
platter (added rim side-band thickness + taller dome), rune glyphs reading as letters
(replaced E/crack marks with spiral emblems), palm/finger shapes reading as separate beans
(wide fingers merged into a cupped palm strip under the rim), face not tight enough
(head space scaled 1.52×1.22 into a true ECU), headband cropped to two red lobes
(band moved onto the crown, top edge above the face's top edge), brows reading as a second
pair of eyes (lens shapes replaced with slanted up-arched strokes), piggy nose (base blob
removed), floating rim-light strokes (replaced with strokes clipped inside the silhouette),
and the tear popping out instead of fading (helper alpha overrides fixed).

## ffprobe (verified on the delivered file)

- Format: mov,mp4 — duration **4.500000 s**, size 803,277 bytes
- Video: h264 High, **1920×1080**, yuv420p, **r_frame_rate 24/1**, duration 4.500000 s, **nb_frames=108**
- Audio: aac LC, 48000 Hz, stereo, duration 4.500000 s (silent bed from the render contract)

Also verified in the delivered MP4 by frame extraction (`_mb/hbt-s05/`):
frame 53 (t≈2.21 s) is still ECU1; frame 54 (t=2.25 s) is already ECU2 — the hard cut is
clean with no blend frame; frame 77 (t≈3.21 s) shows the tear mid-wipe, correctly faded.

## Shot structure (deterministic `window.renderAt(t)`, no Math.random in code)

- **0.00–2.25 s ECU1 — presentation** (ref #08): blurred warm parchment background
  (`drawBlurredLayer`) over a deep crimson floor with a straight diagonal carpet edge and
  sheen strip. Sage-green presenter cropped at the right frame edge (torso + wide sleeve
  reaching left, cream rim-light clipped inside the sleeve edge). The gold-bronze tortoise
  shell is presented horizontally centre-frame: dark rim side-band with stamped dashes,
  scute-plate dome in 2–3 cel tones (#B97B47 / #E6B85C family), angular central scute with
  glowing spiral, Đông Sơn meander steps walking the inner rim, four pulsing spiral rune
  emblems on the flanking plates, cream rim arc on the upper-left dome edge. A cupped palm
  under the front rim with five wide fingers straddling the rim shows the presenting grip.
  Micro-pan right (−16 → +20 px) plus a settling presentation lift and shell-glow pulse.
  Soft blurred sage foreground plane bottom-right (`drawBlurredLayer`, DOF).
- **2.25 s hard cut** to ECU2 — no transition, as in ref #08 → #09.
- **2.25–4.50 s ECU2 — tear** (ref #09): tight ECU of Linh's face (head space scaled up so
  the face fills the frame, marred only by a slow 2.2% push-in). Honey skin (#F1BB86 /
  #E19463 cel shadow strip), dark bob with bright cream rim-light clipped inside the hair
  silhouette, slim crimson headband over the crown, ears tucked under the bob. Eyes gently
  shut: down-bowed lash arcs with one faint lid crease each; grief brows slanted inner-up;
  small downturned mouth. A single white glistening tear sits at the viewer-right lash line
  from the cut; her hand (forearm entering bottom-right, index finger extended diagonally,
  knuckle end buried under the hand back) is already at the tear, sweeps across it
  (local 0.35–1.1 s) with a contact sparkle, the tear smears and fades, and the hand settles
  slightly as the shot ends. Warm parchment background with blurred light planes; soft vignette.
- `drawCornerBadge(ctx, W, H)` on every frame. No Vietnamese labels in-scene (badge only),
  so there are no diacritic-rendering risks; all strings in code are NFC UTF-8.

## Honest visual self-check vs ref #08 / #09 and pilot s01

Matches the brief:
- Two crisp 2.25 s ECUs joined by a clean hard cut (verified frame-exact in the MP4).
- ECU1 colour code is ref #08's: sage sleeves (#446A48/#6A9C67) + gold-bronze object over
  deep crimson, horizontal presentation, cream rim-lights, blurred warm background plane.
- ECU2 is ref #09's composition: honey-lit shut-eye face filling the frame, dark hair with
  cream rim, hand entering from bottom-right wiping the tear at the eye. The tear + fingertip
  contact reads immediately in the mid still (t=2.25 s).
- Flat-vector cel language matches pilot s01 (olive contours, 2–3 tones per form, badge).

Falls short (honest):
- The shell reads slightly platter-like: viewed from above-front it is a wide shallow dome,
  and the scute plates are flatter/more geometric than a real tortoise shell's domed carapace.
  Fingers are wide cel capsules; they merge into the palm strip but remain simplified.
- Faces are cleaner/flatter than the reference's semi-painterly rendering (same limitation
  noted for pilot s01). Linh's hand is a smooth cel fist with a pointing index — curled
  fingers are merged silhouette bumps, not individually modelled digits. The nose is a
  minimal U-outline. The left ear still reads a little button-like.
- The right cheek cel-shadow boundary is a fairly straight edge; in motion it is subtle
  (alpha 0.35) but visible at full size.
- ECU1's presenter is only a torso + sleeve (no head/face), which is faithful to ref #08's
  crop but means the second supporting hand is implied behind the shell rather than shown.
