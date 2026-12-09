# Brief v6flow: Flow-first teaser v6 (no warps)

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
runs/ink/tuong-gioi-ink-v6.mp4 (60.0 s) built from runs/ink/edl-v5ab.json as the base, with the weak beats replaced by better Flow takes and zero displacement warps.

## Why
DEC-012 in plans/2026-12-09-tg-ink-v5-motion-plan.html: after watching the uploads, the user rejects the in-house heat-haze / watery warps and ink-bleed morphs; the Flow-only cut (v5ab) looked clean. Judge notes on v5ab (runs/ink/judge-v5-versions.md, section "A/B Cut"): near-static b02, b04, b06, b09a, b09b, b10; b09c wing-smear at 41.5-42.5 s; b01 and b08 are only 640x360.

## Tasks
1. Copy runs/ink/edl-v5ab.json to runs/ink/edl-v6.json and edit only the copy.
2. New Omni 1.2 Flash 4 s takes on the personal account (flow_run.py, start frame = beat panel, --no-end is fine; or panel -> an existing pose end frame from flow_queue.tsv when that gives a bigger move), for b02, b04, b06, b09a, b09b, b10. Prompts: one strong, visible action each (read the beat in runs/ink/shots/<beat>.md), plus "camera static, ink wash, no morphing". Max 2 takes per beat; pick the take with the most character motion and no melting faces (look at a 3 fps strip of each). Use an existing better clip if one is already on disk (e.g. f35_t1 for b06).
3. b01, b08: get 1280x720 (retry the 720p upscale download of the same clip first, it is free; a new take only if that fails).
4. b09c: trim f27_t1 to its clean spans (skip ~1.4-2.6 s source) or a new take.
5. b10 (6 s slot): two different clips cut together, or one clip at >= 0.8x; no long frozen hold.
6. b03 (Flow deletes classroom clips): hard cuts between drawn poses panels/ink/b03.png -> poses/b03_p1a/p1/p1b/p2 (whichever exist), each held 0.6-1.0 s with a slow 1.00->1.04 push-in, NO warp, NO crossfade longer than 2 frames. Make it as a plain ffmpeg clip under runs/ink/flow/ab_b03_cuts.mp4.
7. Transitions in edl-v6.json: cut or fade only (no ink_bleed). Credit cap 60 on personal. Then assemble: python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v6.json --out runs/ink/tuong-gioi-ink-v6.mp4, then replace its audio with runs/score/score-ink.wav (ffmpeg -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest; the music will be swapped later). Contact sheet runs/ink/tuong-gioi-ink-v6_sheet.png; strips for each new take; look at them.

## Constraints
Browse in Helium only, own tabs, close them; personal account flow.google.com/u/1/; never sign in, switch accounts or click Always approve. Do not edit edl-v5a/b/c/ab, build_anim.py, motion_gate.py, assemble_v5.py. No YouTube upload, no agy, no packages, no git commits. One render at a time.

## Done when
v6 mp4 rendered (60.0 s), notes v5-v6flow.md with a per-beat table (clip, new/reused, resolution, credits) and balance before/after.

## Last action (mandatory)
Run: hc send t1d6 "v6flow finished: <n> new takes, credits <before>-><after>, notes v5-v6flow.md"
