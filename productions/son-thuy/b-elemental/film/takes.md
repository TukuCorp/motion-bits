# Takes log — lane stfb (film B)

Video ledger for my lane (`~/.banana/ledger.jsonl`, project `son-thuy`): pilot B (paid by caller, 10 credits) + **1 new take so far (camera test t07, 10 credits)**. New-take cap 10 (unchanged by brief3): 1 used, 9 left (planned 7 more + up to 2 retakes). Project-wide `son-thuy` spend after the camtest: 100 credits (10 video rows: 3 pilots + 7 lane takes).

## Camera test take — `t07-summit-throw` (the summit throw; move: fall beside the falling man)
- File: `film/takes/t07-summit-throw.mp4` — 8.000 s, 1280x720, 24 fps, 192 frames, aac 48 kHz; LUFS −20.3, range 2.4 LU, peak −3.7 dBTP (own audio not used). Chat: `<flow-link>`.
- Inputs: `--start film/frames/t07-summit-throw.png` + `--end film/frames/t07-summit-throw_end.png`, prompt `film/prompts/t07-summit-throw.txt`. Dry-run with the end frame: `{"dry_run": true, "price": 10, "account": 1, "balance": <n>, "model": "Veo 3.1 - Lite", "spent": 0}` → end frame accepted at 10 credits. Paid run approved at 19:45 (ledger row 19:46:05, credits 10); the download step hit a covered menu item (`Can't reach menuitem "720p Original size" … is on top of it`) so the clip was fetched with `banana.py fetch --chat <url> --out film/takes/t07-summit-throw.mp4` — no second paid run.
- Strip: `film/camtest.jpg` (frames at 0, 2, 4, 6, 7.5 s, 1600 px). Metrics: `film/camtest_metrics.json` (`film/measure_camtest.py`).

### What happens on screen
| time | picture | camera |
|---|---|---|
| 0.0–0.75 s | Sơn Tinh (near left, back three-quarter) and Thủy Tinh (beyond, tipping back) locked at the summit ledge, ice shards drifting past the lens, lightning upper-right | low behind Sơn Tinh's shoulder (matches start frame) |
| 0.75–2.5 s | close clinch on the ledge: Sơn Tinh drives in, knees and feet working, Thủy Tinh pushed back on the wet rock; ice chips scatter | slow circle/tighten on the same ledge, framing tighter and turned; gentle |
| 2.5–3.2 s | Sơn Tinh breaks free, swings an arm; Thủy Tinh staggers toward the edge | camera swings with the swing, widening to the right |
| 3.2–4.0 s | **vật throw**: Thủy Tinh is hurled off his feet, horizontal, then tips over the edge legs-up | camera follows the throw, ledge and cliff edge swinging past |
| 4.0–5.3 s | Sơn Tinh shrinks on the cliff top as Thủy Tinh drops down the drop into the flooded village | camera pulls back/up over the drop, looking down past the cliff face at the flooded valley |
| 5.3–5.6 s | **splash**: Thủy Tinh lands in the flooded village water and lies in the spray | high overhead view of the flooded village and cliff foot |
| 5.7–6.4 s | Thủy Tinh grows again out of the splash, tumbling toward the camera, ice-shard spiral wheeling around him; tiny Sơn Tinh appears in follow-through on the ledge top-left | view swings up/out into the storm air |
| 6.4–8.0 s | Thủy Tinh large and foreshortened, tumbling head-first toward the flood, Sơn Tinh tiny on the ledge far above at top-left, lightning and flooded valley below | high falling view; ends on the `t07-summit-throw_end.png` composition |

### Measurements (frames at 0, 2, 4, 6, 7.5 s)
| pair | mean abs luma diff | pixels changed > 25 | frame correlation | dominant shift (px @1080p) | border-block change > 25 |
|---|---|---|---|---|---|
| 0.0→2.0 s | 20.52 | 25.2 % | 0.527 | 44, 8 | 13.0 % |
| 2.0→4.0 s | 38.16 | 55.3 % | 0.054 | 0, −108 | 46.7 % |
| 4.0→6.0 s | 51.35 | 70.2 % | 0.057 | −204, −212 | 64.8 % |
| 6.0→7.5 s | 47.05 | 62.6 % | 0.200 | 88, 40 | 58.4 % |
| 0.0→7.5 s | 40.44 | 57.3 % | 0.166 | — | 49.7 % |
Verdict: **camera moved** — background clearly different at 4, 6 and 7.5 s; the 0→2 s pair is the weakest (same ledge framing, tightening circle).

### Verdict, usable range, defects
- **Usable range (planned): 0.0–5.6 s** (clash, break-free, vật throw, overhead fall and splash) with a second optional beat **6.3–7.9 s** (falling view matching the end frame) if cut on movement; exact trims after the EDL v4 pass. First 2.3 s are the least kinetic.
- **Worst flaw: continuity break at ~5.4–6.0 s** — Thủy Tinh lands with a splash in the flooded village at ~5.3–5.5 s, then is replayed rising/tumbling toward the camera from ~5.7 s to reach the end-frame pose (reads as a rewind or second fall). If a take is re-run or a retake is spent, cut the edit at ~5.6 s or prefer the 0.0–5.6 s range.
- Second flaw: the opening 0–2.3 s is a slow clinch; the ice-shell headbutt is not legible (they begin already grappling, and the move that breaks the clinch reads as an arm/shoulder swing). Third: the "dive beside the falling man" is delivered as pull-back overhead (4–6 s) then the falling POV (6–8 s), not one continuous plunge.
- Good: bodies in clear contact, both on-model (ochre tunic, feather topknot, teal tunic, sash, bare feet), storm/rain/lightning continuous, background slides past with real parallax after ~2.5 s, and the final second lands on the end frame.

## Pilot take B (`productions/son-thuy/pilot/B.mp4`, paid)
- Existing clip, 8.000 s, 1280x720 24 fps. brief3: only its best 1–2 s may be used → EDL v3 uses 0.0–1.96 s (whip lash, two-handed catch, haul, Thủy Tinh pulled off his feet) in two cuts (F1 0.96 s, F2 0.96 s). Rest of the clip (airborne slam, rock pillar/wave) not used.
