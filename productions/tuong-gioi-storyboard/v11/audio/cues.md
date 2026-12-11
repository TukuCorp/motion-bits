# v11music — cue sheet (90 s trailer score)

Master: `music-90.wav` (90.000 s, −14.04 LUFS, TP −2.75 dBTP, measured in `NOTES.md`).
Grid: `grid.json` — exactly 80.0 BPM after conforming (bed cand3 raw 80.4 → ×0.99502;
vocal folded estimate 82.7 → ×0.96755). Downbeats every 3.0 s from 0.0; beat = 0.75 s.
All cue times = `beats-v11.json` beat `start` + `sfx.t`; every beats cue is placed below.
`drone` cues are score states, not one-shots: the drone bed layer (synth `sfx/drone.wav`
tiled, in the sfx stem) plus the inherent bed drone carry them; no separate hit file.
Lane extras (not in beats-v11.json sfx) are marked †.

Stems for v11asm (pre-master levels, 90.000 s each): `stem-bed-90.wav` (bed only,
cut at 79.5 s), `stem-lullaby-90.wav` (voice with state gains/EQ/reverb applied),
`stem-sfx-90.wav` (all placed hits + drone layer). Sum of stems ≈ `raw-mix-90.wav`
pre-loudnorm master. SFX pack + per-file licences: `sfx/` (`sfx/LICENSES.tsv`).

Lullaby source: Flow VI vocal track `raw/lullaby-vi.wav` (song
`59086447-bfdb-42da-acdd-254fc8180e35`), POEMS.md À ơi lines submitted verbatim,
offset +1.2 s in film time; b13 replays the opening phrase (source 1.2–8.2 s).
Spare hummed take kept: `raw/lullaby-hum.wav` (`f8a1afd0-5343-4015-80f3-7daae8744c89`).
Pronunciation/tone of the Vietnamese singing is NOT ear-verified (no listening path
in this lane) — the TG review MP4 is the listen check; swap the HUM stem in if needed.

## Per-beat cues

| Beat (film s) | Title | Music / lullaby state (beats-v11.json) | Cues placed (t s, type → file, pre-master peak) |
|---|---|---|---|
| b01 (0–6) | Lời hứa trong màn | “Lullaby clean over a low drone; score rests in Act 1 warmth.” Lullaby clean, gain 1.00, light room echo. | 0.00 drone → bed-state |
| b02 (6–13) | Đêm giỗ vỡ lễ | “Lullaby reverbed and breaking… low boom on the bowl's fall, then a suckback.” Lullaby gain 0.70, strong echo (180/340/520 ms), muffle ramping in at end. | 6.00 drone → bed-state · 8.25 boom → `sfx/boom.wav` 0.42 · 8.25 plate† → `sfx/plate.wav` 0.25 (bowl ceramic) · 11.25 suckback → `sfx/suckback.wav` 0.34 |
| b03 (13–20) | Tộc Rùa xứ Thanh Giang | “Lullaby muffled to a faint hum… low horn as the shell changes hands.” Lullaby gain 0.30, muffled. | 13.00 drone → bed-state · 16.00 horn → `sfx/horn.wav` 0.30 |
| b04 (20–24) | Thác vàng mã Tam Giới | “Lullaby muffled and nearly drowned… whoosh-led with one hit.” Lullaby gain 0.26, muffled. | 20.00 whoosh → `sfx/whoosh.wav` 0.30 · 20.30 coins† → `sfx/coins.wav` 0.18 (paper-money stream) · 22.25 hit → `sfx/hit.wav` 0.45 |
| b05 (24–29) | Phục kích Mỏ Kim Tiền | “Lullaby muffled like a far radio under stomps; hit and boom on the swing/cart blast.” Lullaby gain 0.28, muffled. | 24.00 stomp → `sfx/stomp.wav` 0.30 · 26.25 hit → `sfx/hit.wav` 0.45 · 26.80 chain† → `sfx/chain.wav` 0.30 (chain whip) · 27.00 boom → `sfx/boom.wav` 0.42 |
| b06 (29–35) | Đèn lồng Chú Cuội | “Lullaby muffled like a far radio under claps; short riser as the lantern flares.” Lullaby gain 0.28, muffled. | 29.00 clap → `sfx/clap.wav` 0.28 · 29.75 clap → `sfx/clap.wav` 0.28 · 31.25 riser → `sfx/riser.wav` 0.20 (3.5 s, swells toward b07) |
| b07 (35–43) | Thạch Sanh: nhát rìu | “Act 3 downbeat: lullaby muffled under the fight; horn and hit together on the axe strike.” Lullaby gain 0.26, muffled. | 35.00 drone → bed-state · 37.25 horn → `sfx/horn.wav` 0.30 · 37.25 hit → `sfx/hit.wav` 0.45 (axe strike) |
| b08 (43–49) | Thạch Sanh: Chằn Tinh gục | “Lullaby muffled under the collapse; boom as monster/cave fall, whoosh out as Linh runs.” Lullaby gain 0.26, muffled. | 43.00 drone → bed-state · 45.25 boom → `sfx/boom.wav` 0.42 · 47.50 whoosh → `sfx/whoosh.wav` 0.30 |
| b09 (49–55) | Núi Sơn Tinh | “Lullaby muffled under the gathering drone; riser starts, thunder on beats.” Lullaby gain 0.26, muffled; bed gain ride rising. | 49.00 riser → `sfx/riser.wav` 0.20 (6.3 s) · 50.50 thunder → `sfx/thunder.wav` 0.42 · 52.75 thunder → `sfx/thunder.wav` 0.42 |
| b10 (55–63) | Sóng Thủy Tinh | “Lullaby muffled under riser and thunder; riser continues, thunder/hit on the wave crash.” Lullaby gain 0.26, muffled. | 55.00 riser → `sfx/riser.wav` 0.20 (6.3 s) · 57.25 thunder → `sfx/thunder.wav` 0.42 · 58.00 hit → `sfx/hit.wav` 0.45 |
| b11 (63–71) | Sơn Tinh – Thủy Tinh đại chiến | “Lullaby muffled and drowned at the peak; suckback into the biggest hit.” Lullaby gain 0.12, muffled; bed dip −18 dB 64.35–65.20 (suckback breath). | 64.50 suckback → `sfx/suckback.wav` 0.34 · **65.25 biggest hit: hit 0.62 + thunder 0.55 + boom† 0.50 stacked** → `sfx/hit.wav` + `sfx/thunder.wav` + `sfx/boom.wav` |
| b11r (71–75) | Linh phản ứng (insert) | “Lullaby muffled, surfacing for one breath in the hit tail; hit tail + low drone.” Lullaby gain 0.40, muffled. | 71.00 hit → `sfx/hit.wav` 0.45 · 71.75 drone → bed-state |
| b12 (75–83) | Mở ấn Cây Đa + Thần Kim Quy thức tỉnh | “Lullaby muffled under a rising drone as the seal burns; score cuts out at the eye on a suckback, hit/boom SFX carry it.” Lullaby gain 0.22 → 0 at 79.50; **bed+voice cut at 79.50** (M5), drone layer + SFX carry 79.5–83. | 75.00 drone → bed-state · 76.50 riser → `sfx/riser.wav` 0.20 (3.0 s) · 78.00 hit → `sfx/hit.wav` 0.45 (seal burst) · 79.50 suckback → `sfx/suckback.wav` 0.34 (**eye-open cut**) · 80.25 boom → `sfx/boom.wav` 0.42 (eye shockwave) |
| b13 (83–90) | Thẻ thơ + 想界 | “Lullaby clear again and alone under the verse card; score silent, near-silent drone bed.” Lullaby opening-phrase reprise, gain 1.00, clean, light room echo; bed silent; drone layer −~13 dB under voice. | 83.00 drone → drone layer only (bed-state) |

Totals: 41 placements = 37 beats-v11.json cues (29 file cues + 8 drone bed-states)
+ 4 lane extras† (plate, coins, chain, b11 boom). File-cue placements: 33;
unique hit times in `grid.json`: 29. Pack: 14 files in `sfx/` (§ NOTES).

Notes for v11asm: (1) riser files are 6.3 s swells — b09→b11 long build is two
placements (49.0, 55.0) + bed ride, tile/stretch if you need gapless 49–65 s.
(2) horn/thunder/whoosh are documented pool substitutes (no horn/thunder/forward-
whoosh in the licensed pool) — see `sfx/LICENSES.tsv` processing column.
(3) Review MP4 AAC true peak measures −1.22 dBTP (AAC overshoot on the limited
master) — re-check TP after the final AAC mux; the WAV master is −2.75 dBTP.
