# v6audio: five music candidates for the teaser (2026-12-09)

Source: YouTube Studio Audio Library, channel "Tung Ho", browsed in Helium (own tab, download only; no channel settings or videos changed). Filters applied in the library UI: Genre = Cinematic, Mood = Dramatic / Sad (the Genre list offers no "World" entry; Ambient was also harvested and auditioned). Keyword searches inside those filters (`taiko`, `flute`, `drum` — `koto` / `guzheng` / `japan` returned no hits) surfaced the Asian-instrument candidates. Nine tracks were downloaded to `_mb/v6audio/` and auditioned by loudness arc; four were rejected (Asian Drums - Vadodara — flat, no build; Duty Calls — loud throughout, no quiet start; Lotus Pond and Obon Fog (Ambient) — repetitive/flat arc). The five below are fitted.

Fit (all five, per addendum): **one continuous excerpt of one track — no internal cuts, loops, splices or crossfades.** Only a 0.5 s fade-in and 2 s fade-out at the ends (qsin curve). Two-pass loudnorm, target −14 LUFS integrated, TP ceiling −2.0 dBTP (headroom so the AAC previews also stay ≤ −1 dBTP), 48 kHz stereo WAV in `runs/score/`. Each preview is the brief's mux over `runs/ink/tuong-gioi-ink-v5ab.mp4` (`-c:v copy -c:a aac -b:a 256k -shortest`), 60.000 s. `runs/score/score-ink.wav` was not overwritten (mtime still 2026-12-08).

Licence (identical dialog for all five, read in the library UI): "You can use this audio track in any of your videos, including videos that you monetise. No attribution is required."

LUFS below is the measured preview loudness (ffmpeg loudnorm analysis); WAV loudness/true-peak in the last column. Peak times are from the 1 s RMS analysis plotted in each `.energy.png` (beat cuts from `beats.json` marked: b01 0–4, b02 4–9, b03 9–13, b04 13–17, b05 17–21, b06 21–25, b07 25–29, b08 29–33, b09a 33–37, b09b 37–41, b09c 41–45, b10 45–51, b11 51–55, b12 55–60).

| n | Title | Artist | Mood / Genre | Source window used | Licence line | LUFS (preview) | Preview | Energy plot |
|---|-------|--------|--------------|--------------------|--------------|----------------|---------|-------------|
| 1 | A Flute's Mourning | Aakash Gandhi | Dramatic / Cinematic | 0–60 s of 2:11 | No attribution is required | −13.7 | runs/ink/audio-previews/v6-cand-1-a-flutes-mourning.mp4 | runs/score/cand-1-a-flutes-mourning.energy.png |
| 2 | Samurai Showdown | Sir Cubworth | Dramatic / Cinematic | 45–105 s of 2:43 | No attribution is required | −14.0 | runs/ink/audio-previews/v6-cand-2-samurai-showdown.mp4 | runs/score/cand-2-samurai-showdown.energy.png |
| 3 | Yearning | Nat Keefe | Dramatic / Cinematic | 3–63 s of 3:22 | No attribution is required | −14.1 | runs/ink/audio-previews/v6-cand-3-yearning.mp4 | runs/score/cand-3-yearning.energy.png |
| 4 | Temple Of Freedom | Hanu Dixit | Dramatic / Cinematic | 0–60 s of 2:11 | No attribution is required | −14.0 | runs/ink/audio-previews/v6-cand-4-temple-of-freedom.mp4 | runs/score/cand-4-temple-of-freedom.energy.png |
| 5 | Curse Of Old | Density & Time | Sad / Cinematic | 80–140 s of 3:34 | No attribution is required | −14.0 | runs/ink/audio-previews/v6-cand-5-curse-of-old.mp4 | runs/score/cand-5-curse-of-old.energy.png |

Fitted WAVs: `runs/score/cand-<n>-<slug>.wav` (60.000 s, 48 kHz stereo). Measured WAV loudness / true peak: cand-1 −13.6 LUFS / −2.0 dBTP, cand-2 −14.0 / −2.0, cand-3 −14.1 / −2.0, cand-4 −14.0 / −5.1, cand-5 −14.0 / −2.9. Preview true peaks: −1.0, −1.8, −1.6, −5.0, −2.9 dBTP respectively (all ≤ −1).

## Per candidate

Category order per brief: 1 restrained/mournful, 2 epic action, 3 emotional build, 4–5 wildcards. Character notes are from the title/artist and the keyword search that surfaced each track; the ear check is the preview listen.

1. **A Flute's Mourning — Aakash Gandhi** (restrained/mournful). Solo-flute led lament (surfaced by the `flute` search). Fitted from the track's own start: quiet flute opening builds by ~20 s, then a gentle plateau that eases down under the title. Peak 5 s block 20–25 s = **b06 Turtle elders (21–25)**; loudest single second at 21 s. Peak lands early by design — this is the quiet underscore option, not the climax one.
2. **Samurai Showdown — Sir Cubworth** (epic action). Japanese-showdown themed action cue (flute-search hit), fitted from the quiet break at 45 s after the track's first hit: rebuilds steadily, peaks, then drops away under the title. Peak 5 s block 35–40 s straddles **b09b Sơn Tinh vs Thủy Tinh (37–41)**; single-second peak at 23 s (b06). Clearest action arc of the five.
3. **Yearning — Nat Keefe** (emotional build). Piano-led emotional cue; fitted from 3 s (the track opens with ~3 s of silence, skipped so b01 is not dead air). Slow build to a broad plateau. Peak 5 s block 25–30 s = **b07 Gold-money mine (25–29)**; single-second peak at 12 s (b04). Sustained −16 dB RMS plateau carries b07–b10 without competing with the hits.
4. **Temple Of Freedom — Hanu Dixit** (wildcard). The sole `taiko` search hit in Cinematic+Dramatic — temple-drum driven epic. Fitted from its natural intro: near-silent start, fast build, then a loud plateau. Peak 5 s block 40–45 s = **b09c Legends assemble (41–45)**, single-second peak at 52 s = **b11 (51–55)**. Peak plateau spans the whole climax; most likely to overshadow dialogue, if any is added.
5. **Curse Of Old — Density & Time** (wildcard). Dark, sad cinematic trailer build (Sad mood); fitted from the quiet middle section at 80 s so the excerpt itself performs the build. Peak 5 s block 50–55 s = **b11 Will she return? (51–55)**, single-second peak at 53 s. Only candidate whose peak lands inside the brief's preferred 45–55 s window with a quiet start (−21 to −24 dB RMS) and a resolve under the title card.

## Verification

- All five WAVs: `ffprobe` duration 60.000000 s; all five previews: format and audio-stream duration 60.000000 s.
- LUFS/TP measured with ffmpeg `loudnorm=print_format=json` analysis on both WAV and preview (values above); energy plots regenerated from the final WAVs.
- Downloads are the library MP3s in `_mb/v6audio/` (scratch, git-ignored); nothing was committed.
