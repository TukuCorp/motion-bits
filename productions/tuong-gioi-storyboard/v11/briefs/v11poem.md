# Brief v11poem: lục bát subtitles + À ơi lullaby via agy (0 cr)
## Goal
`V/subs/POEMS.md` + `V/subs/subs.json`: one lục bát couplet (6/8) per beat for the 14 beats of `V/beats-v11.json` (timed to each beat's start/dur, b13 = the verse card text), plus a 2-4 line hát ru lullaby starting "À ơi" for bà's voice (b01 and b13), and an EN line per beat for an .srt.
## How
- **agy writes the Vietnamese text** (user rule: agy only for subtitles/poem/lyrics). Run agy headless the way `productions/tuong-gioi-storyboard/subtitles/run_subs.py` does; give it the beats' title_vi, caption_vi, link and the v8 poems in `v8/prod/subs/POEMS.md` as tone reference. You (the lane) only run agy, check prosody (6/8 syllables, vần lưng: 6th syllable of the 6-line rhymes with the 6th of the 8-line) and build the JSON/SRT. If prosody fails, re-ask agy once with the failing lines.
- Lines short enough to burn in at 1080p (≤ 42 chars per row, 2 rows).
- If agy is capped (429), stop and report; do not write the verse yourself.
## Out of scope
Rendering, music.
## Done when
POEMS.md, subs.json, `V/subs/subs-vi.srt`, `subs-en.srt` exist; prosody table in NOTES.md (`V/subs/NOTES.md`).
## Constraints (all lanes)
- Project root `C:/Users/tukum/Downloads/motion-bits`; V = `productions/tuong-gioi-storyboard/v11/`. Rules: `plans/2026-12-11-tg-v11-workflow.md` (§1 R1-R11, §1b T0-T6+T1a, §2 M1-M6, §3 look B STYLE_LOCK, §3b N1-N6, §5 hard rules).
- ONE Helium tab at a time (yours, closed in finally); never sign in, switch accounts in Google's UI, or pass 2FA/captcha → stop, close tab, report. Never "Always approve".
- No warp/heat-haze distortion. No text/letters in generated images.
- Upload review files with `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <files>` (≤50 MB each); never to the work account, never share.
- NOTES.md in your lane folder starts with ≤10 summary lines (outcome, credits before/after, files, defects). Stall: if a step fails twice, write it in NOTES.md and move on.

## Report-back (mandatory last action)
`hc send t1m0 "v11poem finished: 14 couplets + lullaby, prosody fails <k>"`
