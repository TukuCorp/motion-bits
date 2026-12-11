# Sketch style v11 (dark thumbnail, value-first, action-staged)
- Canvas: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900">`; file <= 400 lines. First element: `<rect width="1600" height="900" fill="#080b0e"/>`.
- Palette (only these): night `#080b0e`, deep shadow `#121a20`, fog grey-teal `#5d7a78` (opacity .15-.5), light line `#d9d2c0` (outline strokes, 3 widths: 4 / 2.2 / 1), torch amber `#e8a24a` (radial pool, opacity .25-.7), fire orange `#e0693a` (Act 3 only: b06, b08, b11, b12), jade token `#2fbfa5` (Linh's turtle shell only, small).
- Draw as a value thumbnail: big dark masses, ONE light pool per frame (torch, lantern, fire, lightning), silhouettes with light-line rim on the lit side, a vignette (radial gradient from transparent to #000 at .7 opacity at the corners). Figures are simple readable shapes, not detailed.
- Linh: chin-length black bob, white T-shirt, jeans, crossbody bag with the jade turtle shell (`#2fbfa5`). She must be identifiable in all frames, even as a tiny silhouette.
- Camera hint: one dashed arrow (`#d9d2c0`, 1.5 px, opacity .7) showing the move, plus a thin rectangle at the end-of-move crop (the push-in target). No text anywhere, except `b13` which stays near-black with a tiny Linh at lower edge and a faint centre block where the verse card goes (no letters).
- Keep it simple: the sketches show composition, light and layer separation (foreground, mid, back), not polish.


## v11 additions (action recipe R1-R4, plans/2026-12-11-tg-v11-workflow.md)
- Place Linh exactly at her `staging.linh_pos` (left third = x≈533, right third = x≈1067, left-center ≈ 700, right-center ≈ 900) and at `staging.linh_height_pct` of 900 px; draw her facing as given (3/4 or profile, never back only). Put her in `<g id="linh">`.
- Draw her `action_verb` as a pose (arm raised with the shell, bracing, reaching), not standing still.
- Action path: one solid fire-orange (`#e0693a`, Act 3) or light-line (`#d9d2c0`, Acts 1-2) arrow, 3 px, showing the main impact path, with three small dots along it for the phases (anticipation, impact, follow-through). Group it as `<g id="action">`.
- Every other body in `others_motion` gets a wind-up pose (leaning back, arm drawn) in the sketch.
- Veo beats: in a `<g id="end-inset">`, a 320x180 inset at the bottom-right corner (border `#d9d2c0` 1 px) showing the aftermath state from `end_frame_delta_en` as a simple value thumbnail.
- b09: painting, no inset; lightning as a jagged light-line. b14: near-black card as before.
- File ≤ 450 lines.
