# v11pveo notes — pilot Veo 3.1 Lite take for v11 beat b11 (b07 skipped; cap 10 cr)

Outcome: **b11 shot on Veo 3.1 Lite, Take 1, the single permitted take (no retake). Spent 10 cr on Work `/u/0` (30 → 20); total 10 <= 10 cap.**
Scope change (t1m0, 2026-12-11): **b11 ONLY** — b07 skipped, its frames are being redone; no b07 take generated, 0 cr on b07.
Take: `v11/pilot/takes/b11.mp4` — h264 1280x720, 24 fps, 192 frames, 8.000 s, 7,346,054 bytes (+ aac audio); ffprobe re-run after download, identical.
Strip verdict: three phases read (boulder lift/throw → centre burst/shatter → rock wall rises, debris rains, Linh steps right); gods move; Linh acts; **snap-back to start pose: no** (final frames hold the end-frame pose). Usable approx **0.0–3.0 s** (wide action, spot-verified) and **6.5–8.0 s** (end-frame hold); exclude approx **3.8–6.2 s** (framing excursion, gods out of frame).
Main defects (no retake — cap reached): mid-clip framing pushes into the centre rock spires and the gods/serpent vanish into storm grey (~4–6 s), then the wide framing returns; Linh's shell morphs into a vertical glowing green egg/flame approx 1–4.5 s before returning to the small shell.
Uploaded for review: take + strip to Google Photos album "TG review" — script printed `album status: 2 items added to album`, `verified 22 item(s)`, ALBUM_URL below. Ledger reconciled in `v11/pilot/CREDITS.md`.

## Take

| beat | file | model | take | ffprobe |
|---|---|---|---|---|
| b11 | `productions/tuong-gioi-storyboard/v11/pilot/takes/b11.mp4` | Veo 3.1 - Lite | 1 | h264 1280x720, 24 fps, 192 frames, 8.000 s, 7,346,054 bytes (+ aac audio) |

ffprobe (download step, saved as `b11_t1_ffprobe.json` in this lane, independently re-run after download — identical):

```
streams: h264 1280x720 r_frame_rate=24/1 nb_frames=192 ; aac nb_frames=377
format: duration=8.000000 size=7346054 bit_rate=7346054
```

Downloaded via the editor's **720p Original size** menu item (native 1280x720). Flow project: `https://flow.google.com/u/0/project/47b42139-223e-45a4-bd37-9d1cdf4f95b9` (edit page `…/edit/e3aba672-860a-3796-b46c-a9c77e7d5488`, clip titled "Gods battling amidst falling debris").

## Strip verdict (`strip_b11.png`, 3 fps `fps=3,scale=320:-2,tile=6x4`, 1920x720, opened and read by me; spot frames `b11check/f004.png`, `f018.png`, `f030.png`, `f050.png`, `f065.png`, `f076.png` also opened at full res)

- **Three phases — yes, with one defective stretch.** 0–2 s anticipation/throw reads: tile 0 matches the start frame (Sơn Tinh on the left cliff, Thủy Tinh + dragon serpent wave at right, Linh foreground centre holding the green-glowing shell); by 0.4 s Sơn Tinh lifts a boulder overhead (the boulder is invented by the model — absent in the start keyframe — but matches the prompt's throw), hurls it, and at ~1.8 s it bursts centre-frame in a white-orange spray (`f018.png`). 2–4 s impact/fallout reads: debris cloud and turquoise surge centre-frame, rock fragments raining (`f030.png` at 3.0 s). 4–8 s follow-through reads only in two pieces: a rock wall/spire stands centre-frame and debris keeps falling, Linh lower centre-right steps screen-right with the shell forward (`f065.png`, `f076.png`) — but see defects on the middle.
- **Gods/creature move — yes (unevenly).** Sơn Tinh clearly acts: boulder lifted overhead (~0.4 s), throw follow-through crouch/recoil (~1.8 s), later standing staff-in-hand arm flung out in the end pose. Thủy Tinh's figure changes arm gestures (reaching → arms raised by the end). The dragon serpent's head/neck pose is essentially static wherever visible, and both gods + serpent leave the frame entirely during the mid-clip excursion (below).
- **Linh acts — yes.** She walks the rock spine holding the shell forward, raises one arm high overhead with the shell as the burst lands and holds the lift through the debris (~1.8–3.0 s), then lowers the shell to both hands forward and steps screen-right along the spine into the end pose. Defect: during the raised-arm stretch (~1–4.5 s) the shell morphs into a tall vertical glowing green egg/flame (clear in `f018.png`/`f030.png`); by 6.5–7.6 s it is the small shell again.
- **Snap-back to start pose — no.** The last frames (tiles 22–23; `f076.png` at 7.6 s) hold the **end** keyframe: centre rock wall risen, debris airborne/settling, gods in their flung end poses, Linh stepped right of her start spot with the shell raised forward. The start composition (no rock wall, Linh left-of-centre) does not return.
- **Usable range (seconds): approx 0.0–3.0 s** for the wide clash (throw, burst, debris — spot-verified at 0.4/1.8/3.0 s) and **6.5–8.0 s** for the end-frame hold (`f065.png`/`f076.png`); **exclude approx 3.8–6.2 s**, where the framing pushes into the centre rock spires/waves — gods, serpent and mountains are out of frame or dissolved in storm grey (`f050.png` at 5.0 s: spires + lightning + a tiny Linh at the rock tip) — before the wide framing fades back in from ~6 s.
- **Look:** the ink-wash holds throughout — grey ink on rice paper, thin colour washes, dry-brush texture in rock/water/sky; no glossy 3D or photo-realism break at strip or full-res scale. Only text: the small "Veo" corner mark bottom-right. Camera is not the prompted slow crane-down/push-in: framing is locked for 0–3 s, excursions into the spires ~4–6 s, then returns wide.

## Routing, prompt, credits

- Routing per brief: **Work `/u/0` first**. Open balance read **30 credits**; not peak-blocked, so Personal Pro `/u/1` was never opened for Flow. Google's in-page account switcher never used. No sign-in, 2FA, passkey or captcha prompt appeared at any point.
- Prompt: built by script (`build_prompts.py`) from `beats-v11.json` — exactly `LOCK: <veo_prompt.lock>` / `MOTION: <anticipation_0_2s> <impact_2_4s> <follow_through_4_8s>` / the brief's ink-wash tail — saved to `prompts/b11.txt` before sending (byte-verified against the JSON, 1519 chars, zero `@Linh`; the on-disk prompts from the earlier aborted run were stale painterly text and were rebuilt). Submitted via the proven v10 wrapper (`prompt_b11_t1.txt`): `Make ONE video with Veo 3.1 Lite, 8 seconds, Frames to Video: first frame flow_v11_b11_start.png, last frame flow_v11_b11_end.png (10 credits). <brief text>`. Frames-only F2V: start then end frame attached, **`ingredients=2` verified** in the prompt box before submit; no `@Linh` token anywhere.
- Driver: lane-local copy of the proven v10pveo2 driver (adapted: v11 frames/takes/ledger paths, beats b11(+b07), **CAP=10** per the t1m0 b11-only change). Two-step confirm followed literally: `confirm_probe` read the live quote without clicking — *"I'll generate 1 8-second 16:9 video using your default model Veo 3.1 - Lite, interpolating between your start and end frames … costing 10 credits?"* (`probe_b11_t1.json`, guard `ok=True`, running 0 + 10 <= 10) → plain **Approve** only (`clickedRadio=Approve`). **"Always approve in project" never clicked.** Model selector (Agent settings → Video defaults) offered Omni 1.2 Flash + Veo 3.1 - Lite on Work; Lite selected and verified (`modelSelected=Veo 3.1 - Lite`).
- Credits: this run **10 cr** (Work 30 → 20, home read before and after in the same tab). **Total 10 cr <= 10 cap**; b07 skipped (0 cr). Full ledger + reconciliation: `v11/pilot/CREDITS.md`. No retake (cap reached; 1 take only per brief).

## b07 status

**Skipped per t1m0 change — do not generate.** b07 frames are being redone. No b07 take, strip or spend in this run. (`prompts/b07.txt` was rebuilt from the current JSON for future use only.)

## Closeout

- Done-when (b11-only scope): (1) `v11/pilot/takes/b11.mp4` exists, 8 s 1280x720, ffprobe above: **yes**. (2) 3 fps strip `v11/pilot/lanes/v11pveo/strip_b11.png` generated, opened and judged above (three phases / gods move / Linh acts / snap-back **no** / usable ranges): **yes**. (3) `CREDITS.md` reconciled, 10 <= 10: **yes**. (4) Uploads: take + strip uploaded to album "TG review" via `review/gphotos_upload.py` — output `album status: 2 items added to album`, `verified 22 item(s)`, `ALBUM_URL https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK`: **yes**. (5) This NOTES.md starts with a ≤10-line summary: **yes**.
- Helium tabs: **closed** — one own Flow tab (1960418796) on Work `/u/0`, closed by the runner `finally` after the after-balance home read; the upload script's own Photos tab likewise closed in its `finally`; final `browse tabs --action list` shows `{"tabs":[]}`.
- Writes confined to `v11/pilot/takes/b11.mp4`, `v11/pilot/lanes/v11pveo/` (driver copy, `build_prompts.py`, rebuilt prompts, prompt/probe/download logs, `strip_b11.png`, `b11check/` spot frames, this `NOTES.md`), `v11/pilot/CREDITS.md`, the b11-only checklist note in repo-root `activeContext.md`, and the upload script's album screenshot `review/gphotos_album.png`. Keyframes, briefs and beats JSON untouched. Nothing committed. No subagents launched.
