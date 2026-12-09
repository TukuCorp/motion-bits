# Brief v5fix2: rebuild b02, b06, b08 after the judge failed them

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
New runs/ink/shots/b02.v5.mp4, b06.v5.mp4, b08.v5.mp4 that fix the judge's findings in runs/ink/judge-v5.md (read the three rows) and still pass the gate.

## Why
The judge scored motion_reads 2-3: these in-house shots read as a frozen still for most of the slot, with motion only at the end, plus a ghost-double arm (b02 f9-f11) and a dented moon rim from the root warp (b08 k4-k5). New material made for this fix (all pass pose_check):
- b02: panels/ink/poses/b02_p1a.png (princess hand half-raised, between b02_p1 and b02_p2), b02_g1.png (grandmother's hands spread wider, lamp taller; from the panel).
- b06: panels/ink/poses/b06_p1b.png (turtle lowers the shell into Linh's hands) and Flow clip runs/ink/flow/f35_t1.mp4 (b06_p1 -> b06_p1b, 1280x720, clean: turtle lowers head, Linh reaches; good motion).
- b08: panels/ink/poses/b08_s1.png (both walkers one step on) and Flow clip runs/ink/flow/f36_t1.mp4 (panel -> b08_s1, 1280x720: they walk with alternating steps, lantern swings; good).

## Tasks
1. Copy the current renders/configs to runs/_tmp/v5/<beat>.v5_judged.* first.
2. b02: motion must start in the first second. Grandmother gesture (panel -> b02_g1) early, shadow princess panel -> b02_p1 -> b02_p1a -> b02_p2 spread over the slot, no crossfade that shows two arms (short switch bands or cuts on twos), lamp flicker warp.
3. b06: splice f35 like b07's clip (clean span, no held drawing showing underneath), motion from the start: panel -> b06_p1 tween early, then the clip.
4. b08: splice f36 (the walk) for most of the slot. Exclude the moon disc from the root warp (mask it) so the rim never dents.
5. --draft tuning, max 3 rounds per shot, then one full render each (mp4, _noov, k1-k5, strips), rewrite the gate JSON. Look at the strips: no two arms, no frozen first half, round moon.

## Constraints
Do not edit build_anim.py, clip_player.py, anim_outputs.py, motion_gate.py (write needed builder changes in notes and stop that shot). One render at a time. Only b02, b06, b08 files. No browser, credits, agy, packages or git commits.

## Check / Done when
Three shots rendered and gated (or a written reason); both test scripts ALL PASS; notes in v5-v5fix2.md per judge finding.

## Last action (mandatory)
Run: hc send t1d6 "v5fix2 finished: b02 <pass|fail>, b06 <pass|fail>, b08 <pass|fail>, tests <PASS|FAIL>, notes v5-v5fix2.md"
