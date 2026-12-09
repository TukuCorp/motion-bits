# v6 music pick (for v5judge)

Wait until productions/tuong-gioi-storyboard/v5-v6audio.md exists (lane v6audio writes it; check every 2 min, up to 90 min).

Then listen to each candidate in runs/score/cand-*.wav (and its preview runs/ink/audio-previews/v6-cand-*.mp4; energy charts runs/score/cand-*.energy.png). Beat cut times are in runs/ink/beats.json.

Score each 1-5 on: continuity (one smooth piece, no jumps, loops or abrupt changes; this matters most, the user rejected the old score as disjointed), mood fit (Vietnamese ink-wash fantasy: mournful start, action middle, emotional climax), arc (build, peak near 45-55 s, resolve under the title card 55-60 s), cut fit (do accents land near beat cuts), mix quality (no clipping, muddy low end or harsh highs). Any candidate with an audible internal edit scores 1 on continuity and cannot win.

Pick ONE winner. Write runs/ink/judge-v6-music.md: table, winner, why, and any fix the fit needs (e.g. shift the window by N s so the peak hits 50 s).

Budget: stop if Gemini weekly would drop below 32%.

Report-back: hc send t1d6 "v5judge music: winner cand-<n> <title>, gemini_weekly <n>%, see runs/ink/judge-v6-music.md"
