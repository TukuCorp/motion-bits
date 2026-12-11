# Brief v11asm: assemble the 90 s v11 teaser (goal mode, 0 cr)
## Goal
`V/final/tuong-gioi-v11.mp4` (1920x1080) and `tuong-gioi-v11-1440p.mp4`: 14 beats on the beats-v11.json timeline (90.000 s), takes trimmed to their usable ranges from `V/pilot/lanes/v11veo/NOTES.md` / `v11pveo/NOTES.md` (b11: 0-4.5 s then hard cut to 6.5-8 s hold, user-approved), b13 verse card on the plate, music + SFX mixed, VI subs burned (EN .srt beside).
## How
Reuse v10 `v10/pilot/assemble_pilot.py`, v8 `prod/tools`, `prod/final/mux_final.py`, `build_1440p.py`, `prod/subs/build_subs.py`. Hard cuts only (no warp/dissolve morphs). Name tags per beat name_tag field in vertical brush style (T rules). Upscale clips with lanczos; 1080p Flow upsampler not required.
## Done when (QA json in `V/final/qa/`)
ffprobe 90.000 s ±0.05; 0 black >0.3 s, 0 freeze >1 s except planned holds; −14 LUFS ±1, TP ≤ −1; 3 fps strip `V/final/qa/strip.png` opened by you; final 1080p uploaded to TG review.
## Constraints (all lanes)
- Project root `C:/Users/tukum/Downloads/motion-bits`; V = `productions/tuong-gioi-storyboard/v11/`. Rules: `plans/2026-12-11-tg-v11-workflow.md` (§1 R1-R11, §1b T0-T6+T1a, §2 M1-M6, §3 look B STYLE_LOCK, §3b N1-N6, §5 hard rules).
- ONE Helium tab at a time (yours, closed in finally); never sign in, switch accounts in Google's UI, or pass 2FA/captcha → stop, close tab, report. Never "Always approve".
- No warp/heat-haze distortion. No text/letters in generated images.
- Upload review files with `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <files>` (≤50 MB each); never to the work account, never share.
- NOTES.md in your lane folder starts with ≤10 summary lines (outcome, credits before/after, files, defects). Stall: if a step fails twice, write it in NOTES.md and move on.

## Report-back (mandatory last action)
`hc send t1m0 "v11asm finished: 90.0 s, <lufs> LUFS, QA <pass|fail list>, uploaded"`
