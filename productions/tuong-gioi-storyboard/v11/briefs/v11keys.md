# Brief v11keys: all remaining v11 keyframes in look B (NB3, 0 cr)
## Goal
Start/end frame pairs (1920x1080, Lanczos4) in `V/pilot/frames/` for b09, b10, b11r, then b01-b06, b08, b12, plus one b13 verse-card background plate. b07 and b11 are done (approved; do not touch).
## Why
User approved look B and the b11 Veo take ("works as epic"); the full 90 s clip goes straight from here.
## How
- Driver: copy `V/pilot/lanes/v11chan/` (or `v11lookB/` if v11chan is missing) into `V/pilot/lanes/v11keys/`. Prompts from `V/beats-v11.json` (start_frame_prompt_en, end_frame_delta_en, staging, linh, others_motion).
- Refs per fresh gen (attach order, name each role by image number): 1 `V/design/style_anchor_B.png` (style only), then the character sheets in shot (`V/design/sheet_*.png`, Linh sheet as in v11lookB NOTES), then the closest approved frame for continuity. End frame = same-chat follow-up of the start (N4).
- Chain Sơn – Thủy: b10_start = a follow-up of b09_end (same valley); **b10_end must match the approved b11_start** (use it as a reference image and edit toward it). b11r = close 3/4 of Linh, hair whipped, shell flares, same palette.
- Order: b09, b10, b11r first (up to 3 tries per frame), then the rest (up to 2 tries). Scale rule T1a: humanoid gods/people ≤1.3× a man; beasts may be huge. Linh at her staging position/height.
- pose_check (`runs/tools/pose_check.py`) per pair: changed in [0.15, 0.35]; retry once if outside.
- Cap 50 NB3 calls, Personal Pro /u/1, 0 credits (any quote > 0 → Reject and stop).
## Out of scope
Veo, JSON edits, b07/b11 frames.
## Done when
All pairs exist + pose_check table in NOTES.md; `lanes/v11keys/contact.png` (all pairs labelled, b07/b11 included) opened by you; contact + all frames uploaded to TG review.
## Constraints (all lanes)
- Project root `C:/Users/tukum/Downloads/motion-bits`; V = `productions/tuong-gioi-storyboard/v11/`. Rules: `plans/2026-12-11-tg-v11-workflow.md` (§1 R1-R11, §1b T0-T6+T1a, §2 M1-M6, §3 look B STYLE_LOCK, §3b N1-N6, §5 hard rules).
- ONE Helium tab at a time (yours, closed in finally); never sign in, switch accounts in Google's UI, or pass 2FA/captcha → stop, close tab, report. Never "Always approve".
- No warp/heat-haze distortion. No text/letters in generated images.
- Upload review files with `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <files>` (≤50 MB each); never to the work account, never share.
- NOTES.md in your lane folder starts with ≤10 summary lines (outcome, credits before/after, files, defects). Stall: if a step fails twice, write it in NOTES.md and move on.

## Report-back (mandatory last action)
`hc send t1m0 "v11keys finished: <n> pairs, pose fails <k>, <calls> NB3, 0 cr, uploaded"`
