# ink-b09c — Legends assemble

- Beat: b09c, 41-45 s (4.0 s), panel `panels/ink/b09c.png` (1376x768, no letterbox bars),
  ref `bn-016`
- Cam (row): Pull-back reveal, phoenix sweep
  FX: Legends pop in one by one, 6-frame stagger
- Method: caller amendment — panel kept INTACT as one layer (no cutouts/inpaint).
  Helper `runs/_tmp/tgink-s04/build_intact.py` (build_shot.py not edited), config
  `runs/ink/shots/b09c.config.json`.
- Camera: crop-cover whole panel, zoom 1.35 -> 1.00, centre (0.505,0.615) -> (0.50,0.50),
  ease-in-out. Tight on Linh/turtle at start (feet in frame), full poster at end;
  phoenix head enters the top of frame late (sweep), outer legends enter last.
- FX (overlays only): staggered noisy mist-bloom puffs at each legend torso
  (starts 0.10/0.15/0.20/0.25/0.30/0.35, ~6 frames apart at 120 frames, peak 0.38-0.40),
  phoenix entry bloom + moving mist trail (x 0.30->0.58 under the wings), Linh shell
  teal ignite (dim 0.50 -> peak 0.85, halo 0.22, 0.45-0.75), giant-turtle eye ignite
  (0.50-0.78), phoenix eye warm-red ignite (0.55-0.85, r16 at (0.537,0.104)),
  two drifting mist-puff strata (+200 / -240 px), 60 ink particles,
  grade emerge (brightness 0.94->1.03, grey wash 0.14->0.02 over 0-0.55), vignette 0.16.
- Renders: r1 (puffs 0.26, centre0 y0.60, shell dim0.35/halo0.35, no turtle eye):
  puffs too subtle in stills, right shoe clipped at k1 bottom, shell halo spilled
  on leg behind. r2 (puffs 0.38-0.40, centre0 y0.615, shell dim0.50/halo0.22, turtle
  eye at (0.162,0.468), mist stronger): feet fixed, shell better, but turtle-eye
  glow sat on the snout below the eye and puffs still faint in stills.
  r3: turtle eye recentred (0.151,0.448) r18; puffs 0.45; added sequential feature
  glints that stay on (moon sash 0.10-0.22, muscular axe 0.15-0.27, boy axe
  0.20-0.32, king buckle 0.25-0.37, wave crest 0.35-0.47) so the pop-in sequence
  reads in keyframes. [fill minutes/scores after review]
