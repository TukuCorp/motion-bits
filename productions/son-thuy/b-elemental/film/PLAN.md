# Stage 1 plan — lane stfb (film B: choreography and wit)

Brief: `productions/son-thuy/brief-stfb.md` + `brief2-common.md`. Folder: `productions/son-thuy/b-elemental/film/`.
Caller: `t1y2`. Stop after stage 1 and wait for GO.

## Checklist
- [x] Read briefs, banana docs, STORY.md, NOTES.md, pilot B strip/prompt, look sheets.
- [x] Extract pilot start frame (pilot/B.mp4 frame 0) to `film/frames/p1-pilot.png` (1920x1080).
- [x] `film/takes.json` — 8 new takes + pilot (id, exchange, start_frame, prompt_file, planned usable s, cuts, screen direction, energy 1–5).
- [x] `film/prompts/*.txt` — LOCK + MOTION prompt per new take (one exchange per take, full-speed, exact clothes).
- [x] `film/edl.json` (+ `film/make_edl.py`) — 63.417 s, 24 fps, 27 entries: 2 stills under title/caption, 25 take cuts.
- [x] `film/lint_film.py` — passes all rules except the 8 still-missing start frames.
- [x] 8 start frames generated 17:45–18:41 with banana.py image (after the 6 quota-failure attempts earlier; 9 productive calls = 8 frames + 1 edit on t08) and opened one by one; 1 edit used on t08 (Thủy Tinh's tunic).
- [x] `film/frames.jpg` — `film/make_sheet.py` (1600 px wide, 3x3, all 9 frames labelled), opened and checked.
- [x] `film/lint_film.py` — **PASS** (9/9 start frames present at 1920x1080; 63.417 s; 27 cuts).
- [x] `film/NOTES.md` — stage 1 log + call table + camera deviations.
- [ ] `hc send t1y2 "stfb frames ready: 9 frames, sheet productions/son-thuy/b-elemental/film/frames.jpg, concerns: ..."` then STOP (no video before GO). Blocker report sent 12:12; frames-ready report sent 18:43.

## Caller direction 12:2x — no image calls before 17:40 ICT (quota 0, resets ~16:35–17:35); do no-image stage 3 steps, then end turn and wait
- [x] No retry automation / scheduled task / background wait of mine is running (all my shell calls have exited; no `automation` jobs created).
- [x] Two score candidates: `film/music/cand-a.wav` ("Elemental Clash", 64.40 s) + `film/music/cand-b.wav` ("Vietnamese Duel", 65.44 s). `banana.py music` broken by Flow Music redesign; generated in the new Flow Music chat via browse (own tab, closed), WAVs downloaded, prompts in `film/music/prompt-cand-*.txt`.
- [x] Measured loudness shape: `film/music_shape.py` → both 6/6 checks, both peak 2 s window at 52.0 s (F21); pick `cand-b.wav` (LRA 9.9 vs 7.4 LU, summit +2.4 dB over mid-fight). Report: `film/music/shape_report.json`.
- [x] Sound-effect plan: `film/SFX_PLAN.md` (51 cues on contact frames, 14 pack files, licences/credits, gain guide, mix rules).
- [x] `film/assemble.py` tested on pilot take + 2 stills: `film/_test/pilot_test.mp4` 11.000 s / 264 f / 1920x1080 / 24 fps / 6.56 MB; strip `film/_test/pilot_test_6fps.jpg` opened.
- [x] `film/make_strip.py` (labelled N-fps strip, 1600 px) tested.
- [x] END TURN and wait for the ~17:40 timer, then generate the 8 start frames. (Done 17:45–18:41; frames-ready report sent 18:43.)

## brief3-camera (19:00–19:55) — replaces every camera rule in brief2-common; planned takes STOPPED
- [x] Sorted start frames: kept t01, t02, t05, t06, t08 (+ pilot frame 0); archived side-on v1 of t03/t04/t07 in `film/_test/frames_v1_sideon/`.
- [x] Remade depth-staged frames from refs: `t03-funnel-fist.png` (worm's-eye, Thủy Tinh near foreground, Sơn Tinh small high plunging toward lens), `t04-fist-in-ice.png` (over Sơn Tinh's shoulder, Thủy Tinh deeper beyond the cuff), `t07-summit-throw.png` (low behind Sơn Tinh's shoulder, grip + tipping Thủy Tinh + drop deep right), `t07-summit-throw_end.png` (high in the air looking steeply down, Thủy Tinh foreshortened falling, tiny Sơn Tinh on the ledge far above). 4 image calls + 1 transient tab error retry (within the 10 more allowed).
- [x] Rewrote all 8 video prompts (`film/prompts/*.txt` v3): no camera-lock words (LOCK = style, faces, clothes, weather, place only); MOTION opens with the camera move (path, speed, strong parallax, degrees + metres); depth staging; one exchange per take.
- [x] `film/takes.json` v3: `camera_move` per take (t01 glide and rising crane; t02 camera rides the wave or flying rock to its target; t03 under-the-leap worm's-eye pass; t04 half orbit around the clash; t05 crane dive from the sky to ground level; t06 spiral up the mountain as it rises; t07 fall beside the falling man; t08 sideways glide and arc; pilot none/best 2 s), `staging`, `end_frame` for t07, pilot usable cut to 2.0 s.
- [x] `film/make_edl.py` + `film/edl.json` v3: pilot = F1+F2 (1.958 s), freed time spread over the new takes, 26 cuts, 1522 fr = 63.417 s; captions c2 anchored on F17 (45.29–49.04 s); depth staging copied per cut.
- [x] `film/lint_film.py` v3: fails on banned camera words, camera terms in LOCK, MOTION not opening with a camera move (verb + parallax + degrees/metres + speed), missing depth language, duplicate fight moves / moves outside the nine, pilot usable > 2 s. `--selftest`: PASS (3 bad cases caught); lint: **PASS**.
- [x] `film/frames.jpg` rebuilt (1600×1362) and opened; t07 tile tagged "+ end frame".
- [x] Camera test take: dry-run price 10 with end frame (balance <n>, spent 0) → paid run approved 19:45 → download menu blocked, recovered with `banana.py fetch` (no second paid run) → `film/takes/t07-summit-throw.mp4` 8.0 s 1280x720 24 fps. Strip `film/camtest.jpg` (0/2/4/6/7.5 s, 1600 px) opened; `film/measure_camtest.py` → moved YES (0→7.5 s border change 49.7 %, corr 0.166; 0→2 s weakest). Worst flaw: splash landing at ~5.4 s then replayed falling toward the camera 5.7–7.8 s (continuity break); opening 0–2.3 s slow clinch, headbutt not legible.
- [x] `film/takes.md` started (camtest + pilot entries: usable range 0.0–5.6 s + optional 6.3–7.9 s, defects, credits). `film/camtest_metrics.json` written. `film/make_strip.py` gained `--times`.
- [ ] Report `hc send t1y2 "stfb camtest: …"` and wait for GO. No further takes until GO; 7 planned takes + up to 2 retakes left (1 of 10 new takes used).

## Locked structure
| # | Take id | Exchange | Camera | Energy | Cuts |
|---|---|---|---|---|---|
| 1 | t01-open | setup: The late suitor | wide establishing from river landing | 1 | O1, O2 |
| 2 | p1-pilot | ex1-whip: The whip and the root (pilot B) | wide eye-level stage | 2 | F1, F2, F3 |
| 3 | t02-ice-mat | ex2-ice: The ice mat | steep high angle looking down | 3 | F4, F5, F6 |
| 4 | t03-funnel-fist | ex3-funnel: The falling fist and the rising funnel | worm's-eye low angle up | 3 | F7, F8, F9 |
| 5 | t04-fist-in-ice | ex4-cuff: The fist in the ice | tight close two-shot | 4 | F10, F11, F12 |
| 6 | t05-levee-channel | ex5-channel: The levee and the channel | over the shoulder behind Sơn Tinh | 4 | F13, F14, F15 |
| 7 | t06-mountain-climb | ex6-climb: The mountain climbs | extreme wide telephoto, tiny figures | 4 | F16, F17, F18 |
| 8 | t07-summit-throw | ex7-summit: The summit throw | medium two-shot, Dutch tilt, storm | 5 | F19, F20, F21 |
| 9 | t08-waters-return | close: The yearly return | high serene golden vista | 2 | C1, C2 |

Stills (max 2, 2.5 s each, under title/caption): S1 `look/location.png` (title + caption 1), S2 `look/style.png` (caption 3).
Captions (3): "Vua Hùng kén rể." / "Nước dâng bao nhiêu, núi cao bấy nhiêu." / "Hằng năm, Thủy Tinh lại dâng nước."
