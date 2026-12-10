# Blind Audio A/B Evaluation — Tưởng Giới v7 Pilot (22.0 s)

Date: 2026-12-10  
Evaluator: `agy` (watched and listened directly to `v7/lanes/v7audio/ab-1.mp4` and `v7/lanes/v7audio/ab-2.mp4` via multimodal playback before opening `ab_key.json`).

## Provenance & Blinding Notes

1. **Flow Music login gate (fallback bed recorded):** Per `v7/lanes/v7audio/NOTES.md:9-44`, `https://www.flowmusic.app/` raised a Google sign-in gate ("Get free studio access" / "Continue with Google", captured in `v7/lanes/v7audio/flowmusic_login_gate.png`) when submitting the prompt. Per the brief's stop-on-login rule, the lane stopped without signing in and invoked the documented fallback bed: one continuous 22.0 s excerpt (`142.0-164.0 s`) of `_mb/v6audio/Yearning - Nat Keefe.mp3`, layered with processed Vietnamese instrument/foley recordings from `_mb/sb-audio/` and a `-24 dB` act-break dip at `7.55-8.05 s`.
2. **Blinding integrity audit:** `ab_key.json` was **not** opened prior to writing the scores and pick below. However, for strict audit honesty, note that `v7/lanes/v7audio/NOTES.md:93-95` listed identical loudnorm measurements (`-13.99 LUFS / -1.95 dBTP / LRA 7.6`) for both `score-v7-pilot.wav` and `ab-1.wav`, which indirectly leaks the mapping to a reader of `NOTES.md`. Future runs should omit `score-v7-pilot.wav` measurements from `NOTES.md` until after reveal. Even setting that aside, the perceptual gap on direct video+audio playback is large and unmistakable.

## Pre-Reveal Blind Scores (written before opening `ab_key.json`)

Seed: `[PENDING REVEAL — ab_key.json not yet opened]`  
**Blind Pick:** **`ab-1.mp4`**

| Criterion (1-10) | `ab-1.mp4` | `ab-2.mp4` | Observations from playback |
|---|---:|---:|---|
| Continuity | 8.5 | 7.5 | Both use continuous beds without jarring splices. `ab-1` breathes intentionally across the act cut (`7.6-8.0 s`); `ab-2` runs continuously but feels static and looped. |
| Mood | 8.5 | 3.5 | `ab-1` matches grief/reverence at the altar (`0-8 s`), mythic awe with the Turtle Elder (`8-16 s`), and danger in the mine ambush (`16-22 s`). `ab-2` plays an upbeat driving groove right over Linh mourning at her grandmother's altar. |
| Arc | 9.0 | 4.0 | `ab-1` builds a clean three-act dynamic arc (quiet lament -> silence breath -> mythic swell -> driving war drums + sting). `ab-2` stays at one flat mid-high energy level throughout. |
| Cut fit | 9.0 | 3.0 | `ab-1` lands the `7.6-8.0 s` dip before the Thanh Giang cut, `8.3 s` drum+flute entrance, `13.2 s` gong swell on the turtle-shell handoff, `16.0 s` war drums on the hard cut, `18.2 s` chain whip-crack on the chain arc, and `21.0 s` closing boom. `ab-2` misses every cut and visual hit. |
| Mix quality | 8.5 | 7.0 | Both are cleanly loudness-matched near `-14 LUFS` with no clipping. `ab-1` preserves dynamic space (`LRA 7.6`); minor nit: the `2.2 s` ceramic clink is slightly bright for an already-cracked offering plate. |
| Vietnamese timbre | 8.5 | 4.5 | `ab-1` clearly features `chuông chùa`, `đàn bầu`, `sáo trúc`, `trống đồng`, `cồng chiêng`, and `trống cái` (fallback string bed is slightly Western-cinematic underneath). `ab-2` reads as generic samurai-action percussion/plucked groove. |
| **Total (out of 60)** | **52.0** | **29.5** | **`ab-1.mp4` wins by +22.5 points.** |

## Verdict (Pre-Reveal)

Pick **`ab-1.mp4`** for the final 22.0 s pilot mix.

## Key Reveal (appended after opening `ab_key.json`)

- **Seed:** `20261210`
- **`ab-1`:** `score-v7-pilot.wav` (**WINNER — picked at 52.0 / 60**)
- **`ab-2`:** `score-v6-22s.wav` (29.5 / 60)

**Outcome:** `score-v7-pilot.wav` decisively outperforms the v6 excerpt on mood, arc, cut fit, and Vietnamese timbre, even on the fallback `Yearning` bed. Proceeding to mux `v7/lanes/v7audio/score-v7-pilot.wav` into `v7/pilot/tuong-gioi-v7-pilot.mp4` and verify with `v7/tools/pilot_check.py`.

