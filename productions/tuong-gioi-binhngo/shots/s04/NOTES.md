# bn-s04 NOTES — "Mâm Lễ Rơi Xuống Hồ" (6.0s, 1920×824, 24fps)

## Files
- `index.html`, `scene.js` (819 lines, imports `../../shared/ink-engine.js`, nothing in shared edited)
- `s04.mp4` — full render (144 frames), `sheet.jpg` + `frames/{start,mid,end}.png` from `--stills`
- Throwaway check frames: `_mb/bn-s04/check-shatter.png` (1.55s), `_mb/bn-s04/check-splash.png` (4.45s), extracted from the MP4 with ffmpeg

## Render
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s04 --width 1920 --height 824 --fps 24 --duration 6.0 --out productions/tuong-gioi-binhngo/shots/s04/s04.mp4 --stills
→ rendered: …/s04.mp4  6.000s  1920x824 @ 24/1  frames=144
```
Iterated with `--only-stills` first (3 look rounds on `sheet.jpg` + full-size start/mid/end PNGs), then the full render above.

## ffprobe (s04.mp4)
```
codec_name=h264   codec_type=video  width=1920  height=824  r_frame_rate=24/1  duration=6.000000
codec_name=aac    codec_type=audio  r_frame_rate=0/0        duration=6.000000
format duration=6.000000
```
Audio is the renderer's silent AAC track (`anullsrc`) — present as specified, no scored audio.

## Shot timeline as built
- 0.0–1.05s: hero close-up (zoom 1.38→1.55 push-in) on the ancestral altar on its lake rock — incense bowl with crimson coal glow, five smoking sticks, three spirit tablets. Cracks spread across the bowl from 0.55s.
- 1.05–2.5s: bowl shatters in slow-mo — two halves tumble apart, 18 shards, 52 glowing embers with trails, 80 ink/crimson droplets, splatter bursts, smoke; sticks topple outward. Camera begins its pan.
- 1.9–3.9s: tilt-pan right/down (pan −320→+1035 world px, zoom out to 1.0) across the misty lake to Linh's rock.
- 2.9–4.25s: Linh (pitch-black sumi-e silhouette, wide sleeve, cloak streamers, angular bob profile, no facial features) tips backward off the rock, arcs through the air rotating head-first.
- 4.25s: impact — white/teal splash crown + droplets, portal glow pool.
- 4.25–6.0s: nine concentric white/teal (#10B090) ripple rings expand and fade across the mirror-black water; Linh submerges and is gone by ~4.9s; a quiet "Linh" calligraphy card with teal seal fades in from 5.0s.

## Visual self-check (honest)
Passed:
- High-key pale silver-mist sky (#B8BCBE→#E6E7E4) with dark ink-wash cloud patches; all figures/objects pitch-black silhouettes with thin pale rim-lights. No cartoon faces, eyes, or tube arms (Linh's near arm is a wide billowing sleeve; face is a featureless profile).
- Accent discipline: crimson (#8B1212/#C21E1E) only in beat 1 (embers, cracks glow, splatter); teal only from the splash onward; everything else monochrome ink/paper/water.
- Deterministic `window.renderAt(t)`: all particles precomputed with `mulberry32` at init; no `Math.random` in the frame function.
- Vietnamese text: NFC strings only ("Linh", seal "TƯỞNG" via the shared card helper).
- Start still: altar/bowl/sticks/tablets read clearly at hero scale. Mid still (3.0s): Linh tipping on her rock, moon and misty ridges behind. End still (5.88s): expanding white/teal rings on black water, card top-left.
- Extracted 1.55s frame: shatter reads as a violent slow-motion burst — halves, shards, ember/droplet cloud, toppling sticks.

Known weaknesses (not fixed within the fast-round budget):
- Style is flatter/cleaner vector shapes than the pilot's painterly wash; mountains read as smooth misty dunes rather than jagged ink ridges (an attempted crest-hatching pass read as stray scratches and was removed).
- The 4.45s impact still is tangled: at full rotation Linh's streamers/sleeve/rim-lines merge into a black mass astride the rock edge. In motion (0.3s transient between the clean mid pose and the clean ripple hold) it reads as a crash into the water, but the frozen frame is messy.
- Spirit tablets are slab-like with abstract tick inscriptions on close inspection.
- The bowl went through three rim treatments (filled disc → floating ring → flat-topped silhouette with inset opening); the final version reads correctly from the front but is still simple.

## Done-when
- [x] `s04.mp4` exists — ffprobe: 6.0s, 1920×824, 24fps, audio stream present
- [x] `sheet.jpg` exists and was visually checked (plus full-size stills and two extracted MP4 frames)
- [x] `NOTES.md` (this file) exists
