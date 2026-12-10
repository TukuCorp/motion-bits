# Active context

## 2026-12-09 Session close: v5 → v6, stopped for the day

Full write-up (workflows, strengths/limits, cost/quota, next steps): plans/2026-12-09-tg-ink-v5-motion-plan.html, section "Status 2026-12-09".

- [x] v5a/b/c hybrid cuts rendered, audio remuxed to −14.2 LUFS, uploaded unlisted (v5-v5yt.md)
- [x] v5ab Flow-only A/B (12 credits); judge preferred v5b on sheets, user preferred Flow-only (no heat-haze) → DEC-012
- [x] v6 Flow-first, no warps, 9 new takes (36 credits) + "Samurai Showdown" (judge pick 23/25) → https://youtu.be/Vn4O3I8Pt4E
- [ ] Open: blurred faces, mediocre music, Linh changes look between shots, small subtitles, motion_gate misreads Flow motion
- [ ] Not committed to git

Results: Flow personal 930 credits left (reset 23 Dec); agy images capped until ~12-15; Gemini weekly 36%; Claude 57% weekly left; 0 money spent. All lanes closed.

## 2026-12-09 v6flow: Flow-first teaser v6 (no warps) — DONE (see v5-v6flow.md)
- [x] Read brief v5-brief-v6flow.md + plan refs, judge A/B notes, flow notes; inventory clips/poses
- [x] Copy runs/ink/edl-v5ab.json -> runs/ink/edl-v6.json (edit only the copy)
- [x] b03 hard-cut poses clip runs/ink/flow/ab_b03_cuts.mp4 (ffmpeg, push-ins, no warp)
- [x] b01/b08 720p recovery retry (free) before any new take; new take only if that fails
- [x] New takes <=2/beat, cap 60 personal credits: b02, b04, b06 (vs f35), b09a (vs f24), b09b (vs f26), b10 x2; 3fps strips, pick most character motion, no melting faces
- [x] b09c: trim f27_t1 clean spans (skip ~1.4-2.6s source)
- [x] edl-v6 transitions cut/fade only (no ink_bleed); assemble 60.0s, replace audio with runs/score/score-ink.wav, contact sheet + strips looked at
- [x] Notes v5-v6flow.md per-beat table + credits before/after; hc send t1d6 report-back (last action)

### Review/results (v6flow)
- `runs/ink/tuong-gioi-ink-v6.mp4`: ffprobe 60.000000 s, 1920x1080 h264+aac, 76,918,852 B; assemble check-only pass fallbacks []; contact sheet + all 9 new-take strips + final b09c seam strip looked at.
- Credits personal 966 -> 930 (9 new takes x 4 = 36, cap 60); b01 recovery failed twice (300s timeouts), b08 f36 project URL absent from all logs -> new takes per brief.
- Motion gate tier A 0.0588 FAIL vs 0.1 (v5ab was 0.0294) — honest result in notes.

## 2026-12-09 v6audio: 5 music candidates fitted to 60s + previews (brief v5-brief-v6audio.md) — DONE (see v5-v6audio.md)
- [x] 1. Browse Helium YouTube Studio Audio Library (channel Tung Ho, own tab): Genre Cinematic (no World entry in list) + Mood Dramatic/Sad, Ambient also harvested; keyword searches taiko/flute/drum for Asian instruments; 9-track pool auditioned by RMS arc, 5 kept (restrained/mournful, epic, emotional build, 2 wildcards)
- [x] 2. Downloaded pool to _mb/v6audio/ (final 5: A Flute's Mourning, Samurai Showdown, Yearning, Temple Of Freedom, Curse Of Old); licence dialog captured per track — all "No attribution is required"
- [x] 3. Fit each: ONE continuous 60s excerpt (no cuts/loops/splices), 0.5s qsin fade-in + 2s qsin fade-out, loudnorm 2-pass target -14 LUFS TP=-2.0, 48kHz stereo runs/score/cand-<n>-<slug>.wav (60.000s; LUFS -13.6..-14.1, TP -2.0..-5.1); energy PNG per candidate with beats.json cuts marked
- [x] 4. Muxed previews over tuong-gioi-ink-v5ab.mp4 to runs/ink/audio-previews/v6-cand-<n>-<slug>.mp4 (60.000s; LUFS -13.7..-14.1, TP all <=-1.0)
- [x] 5. Notes v5-v6audio.md table + peak-vs-beats per candidate; score-ink.wav untouched; hc send t1d6 last
- Review: qsin fades replaced linear fades after cand-5 preview showed TP +0.38 in its first second (AAC ringing off the fade kink) — refit brought every preview TP <= -1.0. Peak placement honest in notes: only cand-5 peaks inside 45-55s; cand-4 plateau covers b09c-b11; cand-1 peaks early (b06) by design.

## 2026-12-09 v5ab flow-only A/B teaser — DONE (see v5-v5ab.md)
- [x] Add --no-end to flow_run.py/flow_drive.js, syntax-check, dry-run (ab01 PASS, 978->978, 1 ingredient)
- [x] Generate new clips for beats with no panel-start done clip (b07, b10, b12), cap 60 personal credits (3 clips, 12 cr, 978->966)
- [x] b03 Ken Burns panel clip (no Flow attempt)
- [x] Write runs/ink/edl-v5ab.json (60.000s), assemble_v5.py --check-only (pass)
- [x] Wait for v5-v5ver.md, then render runs/ink/tuong-gioi-ink-v5ab.mp4, measure (60.000s; gate A 0.0294 FAIL vs 0.1 — honest A/B result), contact sheet + look
- [x] Notes v5-v5ab.md per-beat table + credits before/after; hc send t1d6 report-back

## 2026-12-09 v5ver: render the three 60 s versions (brief v5-brief-v5ver.md) — DONE, appended after parallel-lane overwrite

- [x] 1. assemble_v5.py --check-only for v5a/b/c (all pass; first v5a attempt transient Chrome ERR_NO_BUFFER_SPACE, retry pass), then real renders one at a time
- [x] 2. Measure each: ffprobe 60.000s 1920x1080@30 all; motion_gate --tier A a 0.2569 / b 0.2157 / c 0.1980 PASS; ebur128 -15.6 LUFS all (outside -14+/-1 — the one issue); contact sheets looked at, beat order correct, no black/missing
- [x] 3. Cache note: _segment_key keys on resolved path+size+mtime_ns+in/out/speed (assemble_v5.py:195-200) — newer shot invalidates; b02/b06/b08 mtimes unchanged throughout (18:47/18:58/19:02), fallbacks [] everywhere
- [x] Notes v5-v5ver.md with measurement table; hc send t1d6 next (last action)
- Note: this section was appended after the v5ab lane overwrote activeContext.md (~19:54); earlier v5ver checkboxes in this file were lost to that overwrite, results above are from v5-v5ver.md measurements.

## 2026-12-10 v5shotb: re-verified after server restart (brief v5-brief-v5shotb.md)

- [x] b02/b04/b06/b08/b10/b12 .v5.mp4 + _noov + strips + gate.json present; ffprobe 1920x1080@30 durations 5/4/4/4/6/5s match beats.json slots; gate JSON normal+no_overlays pass, pop/pop_local pass
- [x] test_motion_gate.py + test_build_anim.py re-run 2026-12-10: ALL PASS exit 0 both
- [x] b08 strip_full looked at; notes v5-v5shotb.md; hc send t1d6 next (last action)

