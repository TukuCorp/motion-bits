# bn-s08 — "Mở Cũi Trên Xe Tiền" (6.0 s, 1920×824, 24 fps)

Build: `index.html` + `scene.js` (714 lines), importing `../../shared/ink-engine.js` unmodified.
Render: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s08 --width 1920 --height 824 --fps 24 --duration 6.0 --out productions/tuong-gioi-binhngo/shots/s08/s08.mp4 --stills`
Deterministic `window.renderAt(t)`: no `Math.random` in scene.js (verified by grep); all detail seeded with `mulberry32` at init.

## Shot structure
- **0–2.0 s insert:** close-up of a heavy iron cage padlock on diagonal cage bars over pale cart planks. Linh's sleeved hand (fist with curled-finger rim arcs) grips the key bow and turns it (key+hand rotate rigidly about the keyhole, ~0.55–1.75 s) while two teal ribbons streak past and the camera pushes in. At ~1.7 s the shackle springs open (right leg lifts clear) with a small teal glint splatter at the keyhole.
- **2.0 s hard cut → 2.0–6.0 s battle:** lateral tracking pan (520 px) through a misty bamboo forest. Wooden money cart (spoked wheels, plank body, pale money sacks, spilled coins, rear cage with swung-open door and dangling padlock) exits left. The bearded prisoner center-left whips two link-drawn iron chains into four guards/Vàng Đen bandits, who fall in stagger at 2.75 / 3.55 / 4.35 / 5.15 s with crimson chest splatter drawn in their local space (stays glued to the torso as they fall). Two ground torches with jagged crimson tongues + splatter flank the fight. "Mở Cũi" calligraphy card (NFC precomposed, dark ink on the pale sky, crimson seal) settles top-right from 5.0 s.

## ffprobe (s08.mp4)
```
Stream #0:0 Video: h264 (High), yuv420p, 1920x824, 24/1 fps, 144 frames, duration 6.000000
Stream #0:1 Audio: aac (LC), 48000 Hz, stereo, duration 6.000000
Format  duration=6.000000  size=3736451 bytes
```
Renderer log: `rendered: .../s08.mp4  6.000s  1920x824 @ 24/1  frames=144`

## Visual self-check (sheet.jpg + full frames at t=0.08/1.0/1.9/3.0/4.2/5.88, plus ffmpeg-extracted MP4 frames at 1.0/3.2/5.8 s — all looked at)
- Palette/value key holds: pale silver-mist sky and bamboo (#B8BCBE–#E6E7E4), pitch-black #0B0C0D silhouettes with thin white rim-light; the only accents are Hero Teal #10B090 (ribbons, keyhole glint) and Danger Crimson #8B1212/#C21E1E (torch flames, chest splatter, seal). No cartoon faces/eyes/tube arms — figures are angular ink masses.
- Insert reads clearly in motion frames: fist gripping the key bow over the padlock shackle, teal ribbons crossing the frame, shackle visibly open at 1.9 s.
- Battle reads: cart + cages left, prisoner whipping chains center, foes falling right in sequence, torches planted to the ground (no floating poles).
- Vietnamese text "Mở Cũi" / seal "TƯỞNG" render with correct precomposed diacritics, dark on pale sky at top-right in the end still.

## Honest limitations
- The prisoner's beard reads as a striated, rim-lit mass down the chest rather than a detailed face (intentional silhouette discipline, but subtle at sheet size).
- Chains straighten into near-rigid lines at some whip phases (link ellipses make them read as pearl strings at thumbnail size).
- Money sacks are very pale stylized shapes; torch flames are graphic crimson tongues plus splatter, not realistic fire.
- Round 1 problems fixed before final render: insert was too dark (bleed + dark planks merged hand/lock), battle figures overlapped the cart cage, splatter bursts floated off fallen bodies, and one torch pole floated. All corrected and re-checked in round 2/3 stills.
