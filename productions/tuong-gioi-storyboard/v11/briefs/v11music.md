# Brief v11music: 90 s trailer score + lullaby + SFX for v11 (Flow Music, 0 cr)
## Goal
`V/audio/music-90.wav` (90.000 s, −14 LUFS, TP ≤ −2.5), `V/audio/grid.json` (BPM, downbeats, hit times), `V/audio/sfx/` pack with licences, `V/audio/cues.md` (cue per beat from music_note/sfx in beats-v11.json).
## How
- Route proven in v8: read `v8/prod/briefs/v8bcb.md` and `v8/prod/briefs/v8audio.md` and their lane NOTES; Flow Music in the user's signed-in session. If it asks for sign-in, stop and report (user signs in once).
- Music recipe §2 M1-M6: Act 1 lullaby-warm, Act 2 drive, Act 3 Sơn – Thủy biggest hit with suckback before b11, music cuts at the eye in b12, lullaby alone in b13. ~80 BPM. Lullaby vocal: probe Vietnamese lyrics from `V/subs/POEMS.md` (À ơi lines) if present; else M6 fallbacks (hummed vocal / instrumental lullaby motif) and say so.
- SFX: free licensed sources only (record licence per file). Cue times from beats-v11.json start + sfx.t.
## Out of scope
Final mix to picture (v11asm does it).
## Done when
Files above exist; ffprobe duration and measured LUFS in NOTES.md (`V/audio/NOTES.md`); upload music-90.wav as an mp4 with a still (`V/design/style_anchor_B.png`) to TG review.
## Constraints (all lanes)
- Project root `C:/Users/tukum/Downloads/motion-bits`; V = `productions/tuong-gioi-storyboard/v11/`. Rules: `plans/2026-12-11-tg-v11-workflow.md` (§1 R1-R11, §1b T0-T6+T1a, §2 M1-M6, §3 look B STYLE_LOCK, §3b N1-N6, §5 hard rules).
- ONE Helium tab at a time (yours, closed in finally); never sign in, switch accounts in Google's UI, or pass 2FA/captcha → stop, close tab, report. Never "Always approve".
- No warp/heat-haze distortion. No text/letters in generated images.
- Upload review files with `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <files>` (≤50 MB each); never to the work account, never share.
- NOTES.md in your lane folder starts with ≤10 summary lines (outcome, credits before/after, files, defects). Stall: if a step fails twice, write it in NOTES.md and move on.

## Report-back (mandatory last action)
`hc send t1m0 "v11music finished: 90.0 s, <lufs> LUFS, vocal=<vi|hum|none>, <n> sfx"`
