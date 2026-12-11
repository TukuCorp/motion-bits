# v10pveo2 notes — pilot Veo 3.1 Lite take for v10 beat b11 (cap 10 cr this run, 20 cr total pilot)

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v10/briefs/v10pveo2.md`.
Outcome: **b11 shot on Veo 3.1 Lite, Take 1, accepted as the single permitted take (no retake).** This run spent 10 cr on Work `/u/0` (40 → 30); running pilot total 20 cr <= 30 cap. Full ledger and reconciliation: `v10/pilot/CREDITS.md` (v10pveo2 section appended; b06 rows untouched).

## Take

| beat | file | model | take | ffprobe |
|---|---|---|---:|---|
| b11 | `productions/tuong-gioi-storyboard/v10/pilot/takes/b11.mp4` | Veo 3.1 - Lite | 1 | h264 1280x720, 24 fps, 192 frames, 8.000 s, 5,512,634 bytes (+ aac audio) |

ffprobe (download step, saved as `b11_t1_ffprobe.json` in this lane, independently re-run after download — identical):

```
streams: h264 1280x720 r_frame_rate=24/1 nb_frames=192 ; aac nb_frames=377
format: duration=8.000000 size=5512634 bit_rate=5512634
```

Downloaded via the editor's **720p Original size** menu item (native 1280x720). Flow project: `https://flow.google.com/u/0/project/df7b4653-f79e-4423-863d-43d85e6ff24e` (edit page `…/edit/e5d20710-42f8-4029-9417-0c66f2daa162`, clip titled "Boulder shatters against wave").

## Strip verdict (`strip_b11.png`, 3 fps `fps=3,scale=320:-2,tile=6x4`, 1920x720, opened and read by me; spot frames `b11check/f05.png`, `f30.png`, `f75.png` also opened)

- **What moves, in order:** opening tiles match the start frame (lava-cracked rock golem on the left cliff with arms raised, a large boulder airborne centre-frame, the teal dragon-headed wave with its armoured water figure towering at right, and the tiny girl on the foreground rock holding the green-glowing shell up; rain throughout). ~0–2 s: the boulder arcs toward the wave as lightning flickers (white bolt centre-right in `f05.png` at 0.5 s). ~2–4 s: the boulder shatters against the wave in a white-orange burst of spray and rock fragments (`f30.png` at 3.0 s shows the rock already scattered as many fragments flying toward the dragon wave). ~4–6 s: very large forked white lightning flashes across the valley centre while white foam surges and breaks against the rocks. ~6–8 s: spray and debris fall, rain streaks across, and the clip settles toward the end frame — burst of rock at the centre cliff with lightning striking into it, dragon wave intact at right, and the tiny green-glowing shell held steady on the rock (`f75.png` at 7.5 s matches `b11_end.png` closely). Camera: slow push-in is subtle; the composition stays essentially locked, matching the keyframe pairing. Look: painterly matte-painting with visible brush texture in sky, water and rock throughout — no glossy 3D-render or photographic-realism break at strip or full-res scale. Text: only the small "Veo" corner mark bottom-right.
- **Defects noted, none retaken (brief: 1 take only, do not retake automatically):** (1) transient colour swap mid-clip — around 3 s the girl's glow renders as blue flame-like light in both hands instead of the green shell (the green shell is correct at the start and again by ~7.5 s/end); (2) the ~4–6 s forked lightning is oversized and dominates the centre of frame; (3) at the very end an orange-white lightning strike lands directly into the rock burst (as in the end keyframe), slightly theatrical. No frozen frame, no melting figures (golem, water figure and girl stay coherent in all spot frames), no wrong palette. Verdict: **accepted as the single Lite take**; the blue-glow transient is the main visual flaw to weigh if b11 is ever re-shot.

## Routing, prompt, credits

- Routing per brief: **Work `/u/0` first**. Open balance read **40 credits** (matches the brief's "currently 40 cr remaining"); not peak-blocked (~05:00 UTC), so Personal Pro `/u/1` was never opened. Google's in-page account switcher never used. No sign-in, 2FA, passkey or captcha prompt appeared at any point.
- Prompt: the brief text pasted verbatim as the motion prompt (*"Keep the exact painterly matte-painting look of the start frame… Slow push-in."*, verified byte-identical to the brief line, 571 chars, zero `@Linh`), submitted via the proven v10 wrapper (`prompt_b11_t1.txt`): `Make ONE video with Veo 3.1 Lite, 8 seconds, Frames to Video: first frame flow_v10_b11_start.png, last frame flow_v10_b11_end.png (10 credits). <brief text>`. Frames-only F2V: start then end frame attached, **`ingredients=2` verified** in the prompt box before submit; no `@Linh` token anywhere.
- Driver: lane-local copy of the proven b06 driver (`flow_v10_drive.js` verbatim + `lane.py` adapted: b11 model Fast→Lite/10 cr, probe guard requires Lite + exactly 10 credits + running+quote<=30, `running_spent.txt` seeded at 10 from b06, ledger rows inserted into the CREDITS table). Two-step confirm followed literally: `confirm_probe` read the live quote without clicking — *"I'll generate 1 eight-second video using Veo 3.1 - Lite by interpolating between your start and end frames… costing 10 credits?"* (`probe_b11_t1.json`, guard `ok=True`) → verified → `confirm_decide` plain **Approve** only (`clickedRadio=Approve`). **"Always approve in project" never clicked.** Model selector (Agent settings → Video defaults) offered Omni 1.2 Flash + Veo 3.1 - Lite on Work; Lite was selected and verified (`modelSelected=Veo 3.1 - Lite`).
- Credits: this run **10 cr** (Work 40 → 30; the first after-read on the `/edit/` page returned `None` because the header-avatar selector is absent there — re-read on the `/u/0/` home in the same tab gave 30). Pilot total **20 cr <= 30** (b06 10 + b11 10); Personal spend unchanged. Every read is in `v10/pilot/CREDITS.md` with the v10pveo2 reconciliation.

## Closeout

- Done-when: (1) `v10/pilot/takes/b11.mp4` exists, 8 s 1280x720, ffprobe above: **yes**. (2) 3 fps strip `v10/pilot/lanes/v10pveo2/strip_b11.png` generated, opened and described above: **yes**. (3) `CREDITS.md` updated and reconciled, 20 <= 30: **yes**. (4) Helium tab closed: **yes** — one own tab (1960418448) open at a time on Work `/u/0`, closed after the after-balance home re-read; final `browse tabs --action list` shows `{"tabs":[]}`.
- Writes confined to `v10/pilot/takes/b11.mp4`, `v10/pilot/lanes/v10pveo2/` (driver copy, prompt/probe/download logs, `strip_b11.png`, `b11check/` spot frames, this `NOTES.md`) and `v10/pilot/CREDITS.md`. Keyframes, briefs and other folders untouched. Nothing committed. No subagents launched.
