# v9pveo notes — pilot Veo 3.1 Lite F2V takes for v9 beats b05 and b10 (cap 30 cr)

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v9/briefs/v9pveo.md`.
Outcome: **ok — both pilot takes accepted on Take 1, 20 credits spent (hard cap 30), no retakes, no filter deletions.**

## Winners

| beat | file | take | ffprobe |
|---|---|---:|---|
| b05 | `productions/tuong-gioi-storyboard/v9/pilot/takes/b05.mp4` | 1 | h264 1280x720, 24 fps, 190 frames, 7.930 s, 3,280,147 bytes (+ aac audio track) |
| b10 | `productions/tuong-gioi-storyboard/v9/pilot/takes/b10.mp4` | 1 | h264 1280x720, 24 fps, 192 frames, 8.000 s, 6,206,634 bytes (+ aac audio track) |

Downloaded via Flow "720p Original size" (native 720p, Veo 3.1 Lite 8 s only; no Omni 360p anywhere). ffprobe JSON kept as `b05_t1_ffprobe.json` / `b10_t1_ffprobe.json` in this lane.

## Strip verdicts (3 fps, `fps=3,scale=320:-2,tile=6x4`, opened and inspected by me; full-res spot frames in `b05check/` / `b10check/`)

- **`strip_b05.png` — accept (Take 1, no retake).** What moves: opening tiles match the start frame (tiny Linh with the faint green shell dot at the shore torch, lead boat and teal-bannered host in fog); the camera then drifts right — a large foreground torch sweeps across the near plane (~1–4 s, tiles 3–11), fog banks roll across the hulls and thicken mid-clip, banners/boats shift left with the drift; by ~6–8 s the fog thins and the composition settles back toward the end frame (boats larger/closer, Linh reappearing at the shore with the shell glow). Full-res checks (`b05check/f1.png`, `f3.png`, `f5.png`, `f75.png`): Linh is clean where visible (bob, white shirt, glowing shell in hand) — she exits frame-left as the drift passes her (~3–5 s) and returns for the end-frame settle, which reads as camera travel behind fog, not melting; Thủy Tinh's cloaked silhouette and the teal banners stay coherent; palette stays desaturated teal-grey throughout. Defects noted, none hard: the invented near-plane torch is prominent mid-clip, and fog obscures the hulls for ~2 s. Text: only the small platform "Veo" corner mark (bottom-right, all frames) plus the sparkle already baked into the approved end keyframe — no generated lettering/signage.
- **`strip_b10.png` — accept (Take 1, no retake).** What moves: burning arrows streak in from the left shore in every tile; the explosion on the lead boat swells into a huge pale fireball (~2–3.5 s) with two dark silhouettes thrown clear against it, then darkens into smoke as the ship breaks up and burns (~4–6 s), settling into the end-frame blast with debris flying and figures arcing by the rigging (~6–8 s); embers/smoke drift throughout and the camera pushes in slowly (ship grows). Full-res checks (`b10check/f1.png`, `f3.png`, `f5.png`, `f75.png`): Linh holds the glowing teal turtle up from her boat, face/profile, bob, white shirt and jeans coherent in all four samples — no melt; archers on the left shore stay readable; the ship's breakup at ~5 s reads as explosion damage, not smear; salmon-orange fire field with teal sails/shell accents matches the beat palette. Text: only the same small "Veo" corner mark.

Retake rule applied: retake only on a hard defect (Linh melting, wrong palette, frozen frame, text artifacts). Neither Take 1 showed one, so the remaining 10 cr of the pilot cap was not spent.

## Routing, prompts, and credit discipline

- Preflight: all 4 approved keyframes present under `v9/pilot/frames/` (`b05_start/end.png`, `b10_start/end.png`, ~3.2–3.7 MB each). `veo_motion_prompt` for b05 and b10 extracted verbatim from `beats-v9.json` into `prompts/b05_prompt.txt` / `prompts/b10_prompt.txt`; verified zero `@Linh` tokens. Submitted prompt = the proven v8 format: `Make ONE video with Veo 3.1 Lite, 8 seconds, Frames to Video: first frame flow_v9_<beat>_start.png, last frame flow_v9_<beat>_end.png (10 credits). <veo_motion_prompt>` (exact submitted texts in `prompt_b05_t1.txt` / `prompt_b10_t1.txt`).
- Driver: verbatim copy of the proven v8 driver (`flow_v9_drive.js` is hash-identical to `v8/prod/lanes/v8veo/flow_v8_drive.js`) plus `lane.py` adapted for v9 paths/cap. Two-step confirm followed literally: `confirm_probe` (live quote read, no click) → my check → `confirm_decide` plain **Approve**. "Always approve in project" never clicked. Live quotes read: b05 — "generate 1 8-second 16:9 video using Veo 3.1 - Lite, interpolating between your uploaded start and end frames … costing 10 credits?"; b10 — "generate 1 8-second video using Veo 3.1 - Lite, interpolating from the start frame to the end frame … costing 10 credits?" Probes saved as `probe_b05_t1.json` / `probe_b10_t1.json`. `running_spent + 10 <= 30` checked before each Approve (0+10, then 10+10). Start/end attached in order, verified `ingredients=2` on both prepares.
- Account order honored: **Work `/u/0` first** — open read **0 credits** (00:13 UTC), below the 10-cr take price, so the tab was closed and no take shot there; then **Personal Pro `/u/1`** (910 cr read) shot both takes. Google's in-page account switcher never used; no sign-in / account-switch / 2FA / captcha prompt ever appeared.
- Credits: **total_spent = 20 <= 30** (2 takes × 10 cr). Personal `/u/1`: 910 → 900 (b05) → 890 (b10). Work `/u/0` spend 0. Full ledger with every balance read: `productions/tuong-gioi-storyboard/v9/pilot/CREDITS.md` (including its Reconciliation section; the one `None` balance row is the failed `/edit/`-page read, superseded by the home-tab read — see ledger).

## Closeout

- Done-when: `b05.mp4` + `b10.mp4` in `v9/pilot/takes/`, ~8 s at 1280x720 (ffprobe above): **yes**. 3 fps strips `strip_b05.png` / `strip_b10.png` in this lane, opened and described above: **yes**. `CREDITS.md` reconciles, 20 <= 30, balances before/after per account: **yes**.
- Helium: one own tab at a time (tabs 1960418357, 1960418359, 1960418361, 1960418363), each closed after use; final `browse tabs --action list` shows only the pre-existing tab 1960418208 (yours, open before this run) — none of mine.
- Writes confined to `v9/pilot/takes/`, `v9/pilot/lanes/v9pveo/`, and `v9/pilot/CREDITS.md` (plus driver temp copies `flow_v9_<beat>_{start,end}.png` / `flow_job.json` in the browse temp dir). `beats-v9.json`, `v9/pilot/frames/`, `v8/`, `v7/` untouched. Nothing committed. No subagents launched.
