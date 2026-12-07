# Brief score: 60 s felt-piano score for "Tưởng Giới" with papercraft's paper-music.js

Folder: this folder (motion-bits). Output: `productions/tuong-gioi/audio/score.wav`, plus `productions/tuong-gioi/audio/NOTES.md`. Throwaway files go in `_mb/score/`. Today is 2026-12-07.
Context: an 11-shot, 60 s pop-up papercraft short (Vietnamese novel *Tưởng Giới*). Each shot clip already carries its own paper foley. This lane makes only the music bed; the caller does the final mix.
Out of scope: editing any shot folder; editing skill copies; any paid API or AI music service.

## Task
1. Read `.claude/skills/papercraft/references/sound.md` and `.claude/skills/papercraft/assets/lib/paper-music.js` (procedural felt piano, wooden-hall reverb, harp and bells; it has an offline render path).
2. Write a small page `productions/tuong-gioi/audio/score.html` that renders the score offline to a 48 kHz stereo WAV of exactly 60.000 s, and save it to `productions/tuong-gioi/audio/score.wav` (render it headless with Playwright from a Python script, e.g. by downloading the WAV blob through the page; Playwright and Chromium are installed).
3. Musical plan (cut times in seconds: 0, 5, 11, 16, 22, 28, 34, 39, 45, 50, 55, end 60):
   - Key: a pentatonic mode that sounds Vietnamese (e.g. D minor pentatonic or the Bắc mode D-F-G-A-C), calm, like a lullaby.
   - 0-16 s (moonlit opening, grandmother's tale, classroom): soft solo felt piano, sparse.
   - 16-22 s (fall into the lake): one descending run, then a 0.5 s near-silence at about 21.6 s.
   - 22-39 s (Thanh Giang, the money mine, the shell map): add harp and bells, faster figures, warmer.
   - 39-50 s (the cage, meeting Cuội): steadier pulse, a little tension.
   - 50-60 s (banyan seal, title): the main lullaby melody returns, a swell on the cut at 55 s, then resolve and a soft bell at 58.5 s; fade out by 60 s.
4. Check the file by script: duration 60.0 s (±0.02), 48 kHz, 2 channels; integrated loudness with `ffmpeg -af ebur128` around -23 LUFS (the caller mixes it); report true peak. Note the measured values in NOTES.md.

## Hard rules
1. Windows: give python C:/ paths; write multi-line scripts to files. Avoid the dollar sign in shell text.
2. No raw dumps of HTML/JSON/base64 in the terminal.
3. Each code file at or under 1000 lines.
4. If the same error persists after 3 fix attempts, stop and report it in NOTES.md.

## Done when
`score.wav` exists, measures 60.0 s, 48 kHz stereo, and NOTES.md lists the plan, commands and measured loudness.

## Last action (mandatory)
hc send t17j "score finished: score.wav <duration>s <LUFS> LUFS, file productions/tuong-gioi/audio/NOTES.md"
