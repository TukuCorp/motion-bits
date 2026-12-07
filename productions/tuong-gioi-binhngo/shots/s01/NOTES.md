# bn-s01 NOTES — "Đêm Trăng Truy Vấn Sử Tướng" (Tưởng Giới Bình Ngô pilot, Shot 1) — v3 HIGH-KEY FIX

Date: 2026-12-07 (v3 same day, per coordinator fix). Canvas 1920×824 (2.33:1), 24 fps, 5.0 s (120 frames).

## Coordinator fix applied (v3)
v2's dark-sky grey-oval cartoon figures were rejected. v3 flips the value key and rebuilds the figures:
1. **High-key pale silver-mist sky** `#B4B8BB → #E7E8E3`, dark ink storm clouds banking at the top (wash banks + ragged dry-brush slashes), bright mist glow behind the figures.
2. **Pitch-black sumi-e silhouettes** (`#0B0C0D`) with thin white rim-lights — no cartoon faces, no big white eyes, no tube arms, no pale claw hands:
   - Đạo Sĩ: angular torn-hem cloak, billowing tattered pointing sleeve, windswept cap ribbons + hair, jagged beard fused to the jaw; the ONLY facial mark is a pulsing crimson eye glint under a rim-lit brow/nose profile.
   - Sử Tướng: kneeling bowed silhouette (face in shadow), raised billowing sleeves, black hands clawing the crown of his head (rim-lit, read against the crimson burst), hair/topknot strands tearing upward.
3. **Citadel rebuilt**: jagged stepped battlement silhouette (irregular broken merlons), angular towers with straight slanted tile roofs (flat ridge, upturned eave tips — no mushroom domes), tall slanted spear-banners dissolving into mist, sentry silhouettes.
4. **Crimson as wet ink-wash**: `drawInkWash` crimson bloom + masked crimson wash sprite behind the bowed head, `drawSplatter` bursts (crimson ×2 + black ink, deterministic subsets grow with energy), ragged `drawDryBrush` crimson/black slashes tearing outward. No thin red twig veins.
5. Calligraphy now dark ink (`#151619`) on the pale sky with crimson seal — still in clean negative space.

## Files
- `index.html` — full-bleed `#stage` canvas 1920×824, loads `./scene.js` as ES module.
- `scene.js` — 683 lines (≤900). Deterministic `window.renderAt(t)`; seeded at init via `mulberry32`; imports shared helpers from `../../shared/ink-engine.js` (engine untouched). No `Math.random`/`requestAnimationFrame`.
- `s01.mp4`, `frames/start.png` (0.08s), `frames/mid.png` (2.50s), `frames/end.png` (4.88s), `sheet.jpg`.

## Render commands
Stills iterations (v3: 2 rounds inspected — mid/end/sheet):
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s01 --width 1920 --height 824 --fps 24 --duration 5.0 --out productions/tuong-gioi-binhngo/shots/s01/s01.mp4 --stills --only-stills
```
Final full render (brief command, verbatim):
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s01 --width 1920 --height 824 --fps 24 --duration 5.0 --out productions/tuong-gioi-binhngo/shots/s01/s01.mp4 --stills
```
Renderer output: `rendered: ...s01.mp4  5.000s  1920x824 @ 24/1  frames=120`

## ffprobe (final `s01.mp4`)
```
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration,nb_frames -show_entries format=duration,size -of default=noprint_wrappers=1 productions/tuong-gioi-binhngo/shots/s01/s01.mp4
```
Output: video h264 1920×824, r_frame_rate 24/1, duration 5.000000, nb_frames 120; audio aac, duration 5.000000, nb_frames 236 (renderer silent bed); format duration 5.000000, size 2163451 bytes.

Done criteria: 5.0 s ✓, 1920×824 ✓, 24 fps ✓, audio stream ✓.

## Scene construction (v3)
- Layers/parallax: sky+moon .35, citadel .62, ground .85, bright mist bank .9, heroes 1.0, low mist 1.22, foreground spear guards 1.35; overall push-in scale 1.00→1.24. Start/mid/end distinctly framed.
- Sky: pale gradient, dark storm banks + dry-brush storm slashes at top, huge pale moon (1435,205 r190) with crater blotches and dark cloud band, birds, ink specks; bright mist glow low centre.
- Citadel: generated jagged battlement skyline (seeded merlon heights/breaks), stone courses + hatching under mist fade, angular towers (straight-slope roofs, pale window slits), dark gate, two tall leaning banner poles dissolving in mist, sentries on the walk + hazy spearmen at the foot.
- Ground: pale-to-mid slabs with perspective fan/track lines, dark Cổ Loa rings, cracks/speckle; black contact shadows, young man's shadow stretching/tendrilling with corruption energy.
- Heroes pitch-black with white rim-light (profile, cloak moon-edge, sleeve tops, crown, raised arms): Đạo Sĩ looms left pointing (tattered cuff teeth, black hand + rim-lit index); Sử Tướng kneels bowed centre-right clutching his crown; flinch pulses 1.9s/3.7s + tremor by energy; opening ink-bleed 0–0.55s; ink vignette (0.38) + paper grain overlay before the card.
- Crimson discipline: veins/splatter/eye-glint/seal only. Measured with `_mb/bn-s01/check_palette.py` (saturated red-dominant share): start 0.00%, mid 3.70%, end 5.24% saturated → **94.76% monochrome at end**, still above the ≥93% bar (the bigger wet burst is the fix's intent).

## Honest visual self-check (vs contact.jpg #01/#04/#06/#07/#13)
Strengths:
- Value key now matches the reference family: pale silver mist, black ink figures razor-sharp against it, single crimson eye glint on the Đạo Sĩ — the interrogation reads at thumbnail size.
- Hands now read: black claw-hands raised over the bowed crown against the crimson burst; billowing sleeves connect shoulder→head.
- Battlements/towers/banners are angular silhouettes dissolving in mist (cf. #01); foreground spear guards frame and sweep out with the push-in.
- Wet crimson burst (wash + splatter + dry-brush slashes) replaces twig veins and stays behind the head.

Known weaknesses (honest):
- Still stylised vector-silhouette rather than fully painterly broken-brush painting inside the black masses — internal fold detail is minimal (a few near-black dry strokes + rim), closer to #06's graphic silhouettes than #04's textured close combat.
- Priest beard reads as a dark strand mass on the chest; acceptable fused to the jaw but the strand strokes are subtle to invisible at distance.
- Young man's bowed head is a smooth rounded ink mass — intentional shadow, but it is the least "painted" element; hands/fingers are schematic claws.
- Moon is a fairly flat pale disc (cloud band helps); storm slashes at top occasionally read as speed lines.

Verdict: v3 meets the fix brief on value key, silhouette language, battlements, and wet crimson; figure interior painting remains graphic-silhouette level by design. Coordinator to judge against #04/#06 for the pilot gate.
