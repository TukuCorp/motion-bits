# Brief v11veo: all remaining Veo takes for v11 (cap: project total ≤150 cr)
## Goal
Veo 3.1 Lite frames-to-video takes (8 s, 720p, 10 cr, start+end frames, ingredients=2, no @Linh) for b07, b09, b10, b11r, b01-b06, b08, b12 → `V/pilot/takes/<id>.mp4`. b11 exists (approved). b13 is a verse card (no Veo).
## How
- Copy the driver from `V/pilot/lanes/v11pveo/` into `V/pilot/lanes/v11veo/`; same prompt builder (LOCK/MOTION lines from beats-v11.json + "Keep the exact ink-wash look of the frames (grey ink on rice paper, thin colour washes); no glossy 3D, no photo realism, no warp or heat-haze distortion.").
- Order: b09, b10, b11r, b07, b08, then b01-b06, b12.
- **Frame mode per beat (from v11keys pose table):** b02 and b08 end frames are recompositions (changed 0.52 / 0.75), so shoot them **start frame only** (ingredients=1, image-to-video, still Veo 3.1 Lite 10 cr; probe must say so); put the end-frame description in the MOTION line so Veo moves toward it. All other beats: start+end frames. Low-change pairs (b04 0.09, b06 0.13, b11r 0.09): keep start+end but the MOTION line must ask for clear body/cloth/FX motion (no static hold).
- Known frame defect: Linh is oversized in some NB2.1 frames; do not try to fix it in Veo.
- Credits: `V/pilot/CREDITS.md` already shows 10 spent. Hard cap **150 total** → this lane ≤140. Probe each quote (must be 10 cr, Veo 3.1 - Lite), check running_total+10 ≤ 150, plain Approve. Work /u/0 first (20 cr left), then Personal Pro /u/1.
- After all 12 first takes (120 cr), use the remaining ≤20 cr for retakes only where the strip shows snap-back to the start pose, a frozen Linh, or a broken creature/god; priority Sơn – Thủy (b09, b10, b11r), then b07/b08, then the rest. Max 1 retake per beat.
- Per take: 3 fps strip `lanes/v11veo/strip_<id>.png` opened by you; NOTES table: three phases read y/n, characters move y/n, snap-back y/n, usable range seconds.
## Out of scope
Frames, assembly, audio.
## Done when
All takes exist (ffprobe 1280x720 ~8 s), CREDITS.md reconciled ≤150, strips viewed, all takes + strips uploaded to TG review.
## Constraints (all lanes)
- Project root `C:/Users/tukum/Downloads/motion-bits`; V = `productions/tuong-gioi-storyboard/v11/`. Rules: `plans/2026-12-11-tg-v11-workflow.md` (§1 R1-R11, §1b T0-T6+T1a, §2 M1-M6, §3 look B STYLE_LOCK, §3b N1-N6, §5 hard rules).
- ONE Helium tab at a time (yours, closed in finally); never sign in, switch accounts in Google's UI, or pass 2FA/captcha → stop, close tab, report. Never "Always approve".
- No warp/heat-haze distortion. No text/letters in generated images.
- Upload review files with `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <files>` (≤50 MB each); never to the work account, never share.
- NOTES.md in your lane folder starts with ≤10 summary lines (outcome, credits before/after, files, defects). Stall: if a step fails twice, write it in NOTES.md and move on.

## Report-back (mandatory last action)
`hc send t1m0 "v11veo finished: <n> takes, <r> retakes, project total <x> cr; snap-backs <list>"`
