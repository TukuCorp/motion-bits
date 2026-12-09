# v6flow notes — Flow-first teaser v6, no warps (brief v5-brief-v6flow.md, 2026-12-09)

**Outcome: `runs/ink/tuong-gioi-ink-v6.mp4` rendered and measured, 60.000 s.
9 new Omni takes, 36 personal credits spent (966 -> 930, cap 60).
Motion gate tier A: 0.0588 vs v5ab 0.0294 (doubled, still below the 0.1
threshold — recorded honestly, not tuned away). Zero displacement warps;
transitions cut/fade only (no ink_bleed).**

Base EDL: `runs/ink/edl-v5ab.json` copied to `runs/ink/edl-v6.json` and edited
only there (16 entries: b09c and b10 are two entries each; slot sums verified
by `assemble_v5.py --check-only` → pass, fallbacks []).

## Per-beat table

| beat | clip | new/reused | resolution | slot fit | credits this lane |
|---|---|---|---|---|---|
| b01 | runs/ink/flow/v601a_t1.mp4 (panel→b01_p1, new) | **new** (720p recovery of f01t2 failed, see below) | 1280×720 | in 0–3.92, speed 0.98 | 4 |
| b02 | runs/ink/flow/v602a_t1.mp4 (panel→b02_g1, new) | **new** | 1280×720 | in 0–3.92, speed 0.784 (5 s slot) | 4 |
| b03 | runs/ink/flow/ab_b03_cuts.mp4 (ffmpeg hard cuts, local) | **new** (local, no credits) | 1920×1080 | in 0–4, speed 1 | 0 |
| b04 | runs/ink/flow/v604a_t1.mp4 (panel, no end, new) | **new** | 1280×720 | in 0–3.92, speed 0.98 | 4 |
| b05 | runs/ink/flow/f12_t1.mp4 | reused (v5ab) | 1280×720 | in 0–3.92, speed 0.98 | 0 |
| b06 | runs/ink/flow/v606a_t1.mp4 (panel→b06_p1b, new) | **new** (beats f35_t1, see below) | 1280×720 | in 0–3.92, speed 0.98 | 4 |
| b07 | runs/ink/flow/ab01_t1.mp4 | reused (v5ab) | 1280×720 | in 0–3.92, speed 0.98 | 0 |
| b08 | runs/ink/flow/v608a_t1.mp4 (panel→b08_s1, new) | **new** (f36 project URL lost, see below) | 1280×720 | in 0–3.92, speed 0.98 | 4 |
| b09a | runs/ink/flow/v609a_t1.mp4 (panel→b09a_p2, new) | **new** (beats f24_t1, see below) | 1280×720 | in 0–3.92, speed 0.98 | 4 |
| b09b | runs/ink/flow/v609b_t1.mp4 (panel→b09b_p2, new) | **new** (beats f26_t1, see below) | 1280×720 | in 0–3.92, speed 0.98 | 4 |
| b09c | runs/ink/flow/f27_t1.mp4 ×2 entries (clean-span trim) | reused, trimmed | 1280×720 | 0–1.35 + 2.55–3.92, speed 0.68 | 0 |
| b10 | runs/ink/flow/v610a_t1.mp4 (panel, no end) + v610b_t1.mp4 (b10_p1→b10_p2), **new ×2** | **new** | 1280×720 ×2 | each in 0–2.94, speed 0.98 (3+3 s, no frozen hold) | 8 |
| b11 | runs/ink/flow/f30_t1.mp4 | reused (v5ab) | 1280×720 | in 0–3.92, speed 0.98 | 0 |
| b12 | runs/ink/flow/ab03_t1.mp4 | reused (v5ab) | 1280×720 | in 0–3.92, speed 0.784 (5 s slot) | 0 |

No 640×360 sources remain in the cut (v5ab had b01/b08 at 640×360).

## New takes (personal account, Omni 1.2 Flash 4 s, one strong visible action each,
## suffix "Camera static, ink wash, no morphing…faces stay stable")

Driver dry-run first (v602a: ingredients=2, Reject clicked, 966→966 PASS).
First takes accepted on strip evidence for every beat except where a take-2 row
was queued but never needed (v602b/v604b rows exist as queued; the max-2 rule
was respected — only take 1 was spent per beat, 2 for b10 by design).
Several first downloads served 640×360 despite the 720p label; each was
recovered to true 1280×720 free via `runs/_tmp/v5ab_recover720.py` reopening
its project (360p originals kept as `<file>.360backup.mp4` for v601a, v602a,
v608a, v609a, v609b, v610a; v604a/v606a/v610b downloaded 720p directly).

| id | beat | prompt action | strip verdict (3 fps strips in runs/_tmp/v6_<id>_t1_strip.png) | raw gate score (tier B) |
|---|---|---|---|---|
| v601a | b01 | sorcerer wrenches hand back to chest, fingers curling; young man twists away screaming | hand draws back, dark smoke curls gather in fist, head-twist reads; faces stable, no giant ribbons (vs f02's morph smear, rejected on strip) | 0.0343 (f01t2 was 0.0216) |
| v602a | b02 | grandmother throws hands wide, lamp flame leaps, shadow princess lifts arms, feathers fall | flame leaps tall mid-clip then settles, princess arms rise, grandmother gestures; faces clean. Much stronger than f03t2 (0.0137, near-static) | 0.0608 |
| v604a | b04 | Linh sinks into deep prostration, forehead to floor, beads clasped, hair falling | full kneel→forehead-to-floor prostration develops across the strip; face hidden by hair at the end, no melt | 0.1314 (f11 was 0.0000) |
| v606a | b06 | elder turtle lowers head/neck close to Linh, shell down to her raised hands, eyes brighten | head travels from panel height down to her hand, shell meets hands; clean | 0.0333 (f15 0.0000; f35_t1 0.0314 but 640×360 pose-start — v606a is panel-start 720p with the full journey, picked) |
| v608a | b08 | Cuội + girl stride two steps forward, lantern swings wide, moon lady drifts up | two clear strides, lantern swing, faces clean | 0.1333 |
| v609a | b09a | Thạch Sanh swings axe diagonally down, body twisting, demon recoils | complete raise→diagonal strike with speed arc, ends extended at the serpent; no face melt at strip scale | 0.0284 (f23 0.0020; f24 0.0549 pose-start — v609a picked for panel-start full arc) |
| v609b | b09b | Sơn Tinh thrusts arms up as peak rises much higher; wave crashes at base | peak rises dramatically behind Sơn Tinh, wave surges; faces small/stable | 0.0951 (f25 0.0176; f26 0.0686 pose-start — v609b picked, higher motion + panel start) |
| v610a | b10/1 | talismans burn away and fall, roots part, teal light circle expands, eye begins to open | portal ring expands/brightens, talismans ignite then burn off the shell, turtle eye opens late | 0.0667 |
| v610b | b10/2 | half-open eye opens fully and blazes; roots part wider, talismans fall | eye ignites teal, light rays burst from the portal, talismans burn; visually strong though the pixel-diff score is low (glow-driven) | 0.0078 |

## b01/b08 720p recovery attempts (brief task 3: retry free upscale first)

- b01: f01t2's project found in its driver log
  (`https://flow.google.com/u/0/project/b27a470d-…`, work account). The 720p
  recovery (`v5ab_recover720.py`, reopen project → "720p Upscaled" download)
  was attempted **twice**; both runs timed out after 300 s in the download
  step with no file delivered (RESULT no new mp4). Recovery failed → new
  personal take v601a per brief.
- b08: f36's project URL is not recoverable — no generation log for f35/f36
  exists anywhere on disk (searched all `runs/_tmp*.log`, `runs/_tmp/**/*.log`
  incl. UTF-16 logs, and `flow_f36_start` across `runs/`: no matches). Without
  the project URL there is nothing to retry → new personal take v608a per brief.

## b03 (task 6) and b09c (task 4)

- b03: `runs/ink/flow/ab_b03_cuts.mp4` made locally with plain ffmpeg —
  `panels/ink/b03.png → poses/b03_p1a → b03_p1 → b03_p1b → b03_p2`, each held
  0.8 s (24 f @30) with a slow 1.00→1.04 zoompan push-in, hard cuts only
  (concat, no crossfade), 4.000 s 1920×1080. Strip looked at
  (`runs/_tmp/v6_b03_strip.png`): lean→stand→raise→point reads pose to pose.
- b09c: f27_t1 trimmed in the EDL to its clean spans — entries in 0–1.35 s and
  2.55–3.92 s at speed 0.68 (smear span ≈1.35–2.55 s skipped; brief said
  ~1.4–2.6). Verified on a 3 fps strip of the finished film at 41–45 s
  (`runs/_tmp/v6_final_b09c_strip.png`): no melted wing tendrils over the
  heroes; the join reads as a hard wingbeat cut (wings begin descent, cut to
  wings raised). Honest residual: the frame just before the cut shows wings
  at widest horizontal stretch — present in the source, kept per the brief's
  span.

## Credits

Personal balance, observed live by the driver each run:
**966 before -> 930 after** (v602a 966→962, v604a →958, v606a →954,
v609a →950, v609b →946, v610a →942, v610b →938, v601a →934, v608a →930).
9 clips × 4 = 36 = the observed drop. Cap 60 respected; all runs personal
account (`/u/1/`), Helium own tabs closed by the driver, no sign-in, no
account switch, no "Always approve" click. Queue rows v601a–v610b in
`runs/tools/flow_queue.tsv` (run rows done/4 credits; v602b/v604b left queued
unused). Recovery downloads were free (0 credits).

## Render + measurement

- Check: `python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v6.json --check-only`
  → `check_pass: true`, 60.0 s, 16 shots, fallbacks [].
- Render: `python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v6.json --out runs/ink/tuong-gioi-ink-v6.mp4`
  → duration 60.0, fallbacks []. Then audio replaced exactly as briefed:
  `ffmpeg -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest` with
  `runs/score/score-ink.wav` (music to be swapped later).
- Independent probe: **60.000000 s**, 1920×1080, h264 + AAC, 76,918,852 B,
  1800 frames.
- `python -X utf8 runs/tools/motion_gate.py runs/ink/tuong-gioi-ink-v6.mp4 --tier A --json`
  → **score 0.0588, threshold 0.1, pass=false, cam_mean 0.1385** (exit 1).
  For comparison v5ab scored 0.0294 FAIL in v5-v5ab.md — v6 doubles v5ab's
  motion score but still misses tier A, dragged by locked cameras and the
  glow-driven beats (b10b, b11) whose pixel change the gate under-counts.
  Recorded as-is; no retiming was attempted (brief: measure and report).
- Contact sheet `runs/ink/tuong-gioi-ink-v6_sheet.png` (30 tiles, t≈1–59 s)
  built and looked at: beat order b01→b12 + title card correct, no black or
  missing frames; b03 poses visible as hard-cut stills with push-in, b09c
  wings clean at 41/43 s samples, b10 shows portal ring then ray burst (the
  two-clip cut), no frozen hold tile. All 9 new-take strips looked at (above).

## Files

- `runs/ink/edl-v6.json`, `runs/ink/tuong-gioi-ink-v6.mp4`,
  `runs/ink/tuong-gioi-ink-v6_sheet.png`
- New clips: `runs/ink/flow/v601a_t1.mp4`, `v602a_t1.mp4`, `v604a_t1.mp4`,
  `v606a_t1.mp4`, `v608a_t1.mp4`, `v609a_t1.mp4`, `v609b_t1.mp4`,
  `v610a_t1.mp4`, `v610b_t1.mp4` (+ `.360backup.mp4` for the six recovered)
- Local: `runs/ink/flow/ab_b03_cuts.mp4`
- Strips/scratch: `runs/_tmp/v6_*_strip.png`, `runs/_tmp/v6_b03_strip.png`,
  `runs/_tmp/v6_final_b09c_strip.png`; check snapshots `runs/ink/snapshots-v5/v6/`
- Queue rows in `runs/tools/flow_queue.tsv`. Untouched per constraints:
  edl-v5a/b/c/ab, build_anim.py, motion_gate.py, assemble_v5.py.
  No YouTube upload, no agy, no packages, no git commits. One render at a time.
