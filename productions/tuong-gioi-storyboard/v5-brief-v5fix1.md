# Brief v5fix1: rebuild b03 and b07 after the judge failed them

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
New runs/ink/shots/b03.v5.mp4 and b07.v5.mp4 that fix the judge's findings in runs/ink/judge-v5.md (read both rows) and still pass the gate.

## Why
Both passed motion_gate but the visual judge scored continuity 2: ghost double arms (b03 strip_full f8), snap-back/face pop (b03 f12), panel->p1a pop (b03 strip_1s f6-f7); b07 shows two chains at once (strip_full f7-f11) because the held drawing shows under the Flow clip, plus a vanishing chain (f3), a sky ring (f6) and a cut stub (f12), and the right watchtower wobbles in the cloth warp.

## Tasks
1. Keep copies of the current renders/configs as runs/_tmp/v5/b03.v5_judged.* and b07.v5_judged.* before overwriting.
2. b07 (tier B): drop runs/ink/flow/b07_p2-p3_clean3s.mp4. Use the Flow clips made between our drawn chain frames: runs/ink/flow/f19_t1.mp4 (p2a -> p2b whip) and f20_t1.mp4 (p2b -> p3 snap), and optionally f18_t1.mp4 (p2 -> p2a). During a clip span the held drawing must NOT show underneath (no double chain): hard-switch or crossfade only over 2-3 frames at the joins, where the clip's first/last frame matches the drawing. Exclude the right watchtower region from the cloth/wave warp (mask it).
3. b03 (tier A+): end on b03_p2 (pointing), drop p3. Kill the ghost arm: replace the p1 -> p1b -> p2 tween crossfades with shorter switch bands or straight cuts on twos (an ink-animation look is fine), so no frame shows two arms. Fix the panel -> p1a jump with a longer hold-and-ease or a cut on a camera move.
4. --draft tuning, max 3 rounds per shot, then one full render each (mp4, _noov, k1-k5, strips) and rewrite runs/ink/shots/<beat>.v5.gate.json. Look at the strips yourself and check specifically: no frame with two arms (b03) or two chains (b07).

## Constraints
Same as the shot lanes: do not edit build_anim.py, clip_player.py, anim_outputs.py, motion_gate.py (if a fix needs builder code, write the change in your notes and stop that shot). One render at a time. No browser, credits, agy, new packages or git commits. Only b03 and b07 files.

## Check / Done when
Both shots rendered and gated (or a written reason); test_motion_gate.py and test_build_anim.py ALL PASS; notes in v5-v5fix1.md: what changed per judge finding, gate numbers, strip frames you checked.

## Last action (mandatory)
Run: hc send t1d6 "v5fix1 finished: b03 <pass|fail>, b07 <pass|fail>, tests <PASS|FAIL>, notes v5-v5fix1.md"
