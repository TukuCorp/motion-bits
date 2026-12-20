# Workflow for film A — finishing `productions/son-thuy/a-anime/film/`

State 2026-12-20: paid Veo-Lite takes are pilot `t04`, `t01`, `t02`→retake `t02b`, camera test `t03` (`camtest.mp4`). Lane calls used 4/10, 6 left (`takes.md`). Still to finalize: `t05`–`t09` plus the `t03` verdict; 1 retake inside the cap. Each take: 10 credits, 8 s, 1280x720, 24 fps (brief ceiling: 6 new + 2 retakes; lane cap binds, see §5).

## 1. Rules that apply to A

| # | Rule | Transcript source | What it changes for A's takes |
|---|---|---|---|
| R1 | Lock look, faces and place with visual assets before prompting; the same words alone drift. | `_m7oNOKvm_w` [04:44], [05:06]; `qqX2U9uk4Pg` [20:14] | `t05`–`t09`: every call attaches the existing `../look/style.png`, both fighter sheets when both are in shot, `location.png`, then start/end frames; never describe a new costume or place in words. |
| R2 | Stage the frame in depth (one thing large near, the rest small deep) and give the eye a clear path. | `qqX2U9uk4Pg` [16:16], [17:43], [18:22]; `rRql8l-XNBI` [12:41] | `t05`–`t09` keep brief3 depth staging; before calling, rewrite `t08` LOCK/ACTION (`at left`, `lower-right`) and `edl.json` `framing` text for `c04`, `c07`–`c09`, `c16`–`c18`, `c22` that still reads flat side-on. |
| R3 | Plan camera start and end as a frame pair before spending: previs is cheapest on paper. | `rRql8l-XNBI` [16:51], [17:02]; `qqX2U9uk4Pg` [02:09], [20:54] | `t05`–`t09` need an end frame each (same place, light and clothes, clearly different camera position), as `t03` has; run `banana.py video --dry-run` with `--start` and `--end` before every call (expect 10 credits). |
| R4 | One exchange per take — attack, counter, consequence — and drop extra beats. | `qqX2U9uk4Pg` [27:44], [42:26]; `rRql8l-XNBI` [26:02] | Trim `t05`, `t06`, `t07`, `t08` ACTION to one exchange each: `t07` now packs palm strike, staff catch, grapple, flip and sweep into 8 s; `t06` and `t08` also ask two exchanges. `t09` keeps its single draining flood. |
| R5 | Describe limbs, contact and what stays still in physical terms; never stack many simultaneous changes. | `qqX2U9uk4Pg` [27:55], [05:38]; `_m7oNOKvm_w` [07:58] | `t05`–`t08`: each beat names the exact grip or hit and the one limb that drives it; keep `sleeved ... tunic stays on`, hair and accessories unchanged; no explosion or ink-spray wording; one secondary motion only (rain, cloth, spray). |
| R6 | Order beats step by step; attach only clean frames, never storyboards or collages. | `qqX2U9uk4Pg` [24:47], [22:16], [31:19] | `t05`–`t09` ACTION uses three ordered time blocks (attack / counter / consequence); refs in prompt order are style sheet, fighters, location, start, end; no `frames.jpg`, strips or panel boards as refs. |
| R7 | Test cheap, then spend; stop at about 85–90% and cut around small flaws. | `rRql8l-XNBI` [19:15], [07:21], [24:27] | Veo-Lite has no draft or upscale tier, so the free substitute for `t05`–`t09` is `--dry-run` price check, frame pair and a strip of the first generated take; cut around `t03`'s 4.7–5.3 s spray blob, `t01`'s 2.1–4.7 s silk blob and `t02b`'s 1.67–1.83 s burst — no paid retake for these. |
| R8 | Keep each take's best usable windows and splice around defects. | `rRql8l-XNBI` [20:56], [21:26], [23:18]; `qqX2U9uk4Pg` [26:08] | Promote `t03` camtest into the cut for its clean windows (about 0–4.6 s and 5.4–7.5 s; own inference from the logged 4.7–5.3 s flaw) instead of retaking it; use `t02b` 0.67–5.67 s and `t01` 0.08–2.08 s + 4.67–7.92 s; let the next take's opening cover a hole. |
| R9 | Keep one spatial map across cuts: where each fighter is relative to the other and to the mountain. | `rRql8l-XNBI` [23:02], [23:33] | `t05`–`t09`: fix mountain side, wave direction and who is foreground, and state it in each prompt and in `edl.json` cut text; check joins `c15`→`c16` (`t05`→`t06`) and `c21`→`c22` (`t07`→`t08`) on the rough cut. |
| R10 | Use costume colour as the anchor that follows a character through every shot. | `rRql8l-XNBI` [13:36], [18:09] | `t05`–`t09`: ochre Sơn Tinh against teal-black Thủy Tinh in every prompt and end frame (brief3 cancels left/right); tie palette shift (storm teal → amber) to story beats, not to per-shot taste. |
| R11 | Edit on the go: drop each take into the rough cut beside its neighbours; colour and sound come after picture. | `qqX2U9uk4Pg` [44:39], [45:27], [45:34]; `rRql8l-XNBI` [23:33] | After each of `t05`–`t09`: update `edl.json` windows, run lint and an `assemble.py` preview, check continuity; after picture lock, mute take audio, place SFX on exact contact frames, then mix the score. |
| R12 | Give each character one readable small action instead of crowd spectacle. | `_m7oNOKvm_w` [19:44]; `qqX2U9uk4Pg` [08:06], [43:38] | `t09`: focus on Thủy Tinh's raised arm sinking and the lone walker on the swell, with villagers as a small background cue; `t05` and `t08`: one crest detail (drums or stakes), not hammering plus forests plus drums. |

**Disagreements, resolved for A**
- Detail fixes: `rRql8l-XNBI` [07:21] stops at 85–90% and paints the rest by hand; `_m7oNOKvm_w` [13:55] re-runs the character through a video model for the exact look. For A follow `rRql8l-XNBI`: there is no moving-take paintover budget, so cut around or retake (own).
- Previs: `rRql8l-XNBI` [16:00] blocks spatial action in Blender; `qqX2U9uk4Pg` [02:09] sends simple shots straight to video and reserves previs for complex ones. For A follow `qqX2U9uk4Pg`: no Blender here, so the start+end frame pair is the previs for `t05`–`t08`; `t09` (calm closing) may use its start frame plus orbit words if the end frame is weak (own).

Skipped — tools A does not have: Blender previs (`rRql8l-XNBI` [16:00]; `qqX2U9uk4Pg` [18:45]), Seedance Draft Mode/upscale and video character cards (`rRql8l-XNBI` [19:15]; `_m7oNOKvm_w` [11:34]), Soul/Seedream/Nano Banana image chains and Higgsfield MCP (`qqX2U9uk4Pg` [02:52]; `_m7oNOKvm_w` [23:02]), Seed Audio (`_m7oNOKvm_w` [21:19]).

## 2. Gap table — A today vs the rule

| Rule | Status | File that shows it |
|---|---|---|
| R1 visual assets first | yes | `takes.json` `refs` per take; `README-stage1.md` image commands attach `style.png`, fighter sheets, `location.png` |
| R2 depth staging | partly | `brief3-camera.md` rule 3 adopted and `takes.md` records depth-based remakes of `t03`/`t06`/`t07`; but `edl.json` `c04`/`c07`–`c09`/`c16`–`c18`/`c22` still say side-on, left/right, and `prompts/t08-video.txt` LOCK says `at left`, `lower-right` |
| R3 start+end frame pair | partly | `prompts/t05..t09-video.txt` already open `CAMERA:` with degrees/meters (`takes.md`); only `t03` has `end_frame` (`takes.json`), `t05`–`t09` are `end_frame: null` |
| R4 one exchange per take | no | `prompts/t05`–`t08-video.txt` each script 2+ exchanges (`t07` has palm, throw, staff catch, grapple, flip, sweep); `takes.md` shows the one-exchange `t02` stayed coherent 6.5 s |
| R5 physical wording | partly | all LOCKs say clothes stay on and light/weather/place stay the same, and avoid explosion words; still `t02b` dais drifts to huts by ~2 s, `camtest` merges bodies in foam 4.7–5.3 s, `t02` "step forward" beat did not happen (`takes.md`) |
| R6 ordered beats, clean refs | partly | `prompts/t0x-video.txt` ACTION is time-blocked and `takes.json` `refs` list only style/sheets/location (no storyboard panels); yet `t01` produced a silk blob + duplicated Mỹ Nương and `t02` dropped a requested beat (`takes.md`) |
| R7 cheap test, accept 85–90% | partly | `takes.md` shows `t03` dry-run at 10 credits and `t01`/`t02` accepted with dropped ranges; `t05`–`t09` have not had a `--dry-run` with end frames, and `README-stage1.md` frame list is stale (frames now on disk) |
| R8 reuse best windows | partly | `takes.md` logs real windows for `t01`, `t02b`; `edl.json` still has planned placeholder ranges (`c01` 7–69, `c04` 7–55, `c06` 105–174) and no `t03` cuts; `takes.json` status is still `planned` for generated takes |
| R9 spatial map across cuts | partly | pre-brief3 `takes.md` tracked the old left/right axis; `prompts/t05`, `t06`, `t08` still name left/right positions after brief3, and `edl.json` carries no single map |
| R10 colour anchor | yes | `takes.json` meta `colors_hex` and `screen_direction` (ochre Sơn Tinh vs teal Thủy Tinh); every `prompts/t0x-video.txt` LOCK names both costumes; colour pass is in `README-stage1.md` finish line |
| R11 edit on the go, sound after | partly | `README-stage1.md` has `assemble.py` previews on `t04` and `t01+t02+t04`, and `audio/sfx_plan.json` (95 cues) exists with muted take audio; `edl.json` lacks real windows/`t03`; score is blocked (Flow Music UI, no `audio/score.wav`) |
| R12 one readable small action | partly | `prompts/t09-video.txt` names the raised arm and lone walker but also villagers and drums; `t05`/`t08` add crowd mass action (`prompts/t05-video.txt`, `t08-video.txt`) |

## 3. Prompt checklist — fill-in for each remaining take (`t05`–`t09`)

```
TAKE <id> <title> (<exchange>) | refs in order: style.png, <fighter sheets in shot>, location.png, start frame, end frame
LOCK: <style words>; <each visible character: age/face/hair, clothes with "stays on">; <weather + exact place>; "the same light, weather and place from start to end"; full-speed real-time action, never slow motion, no pause, no freeze, no warping or heat-haze. (no camera/framing words here)
MOTION: CAMERA: The camera starts <height, behind whose shoulder, foreground object large near>, <named brief3 move: spiral / crane pull-back / whip / fall / worm's-eye> past <2-3 objects close to the lens>, turning more than <60-150> degrees and travelling more than <15-30> meters to end <exact position of the end frame>; <place/weather> slide past with strong parallax.
ACTION: 0-<t1> s <attack: exact limb, weapon or wave, target>; <t1>-<t2> s <counter: grip, hip/feet shift, contact, what water/rock does>; <t2>-8 s <consequence: body lands/slides/flips, one small character action, secondary motion only>. <Who is large foreground, who is small deep; colour tells them apart.> Full-speed real-time action, never slow motion, no pause, no freeze, no warping or heat-haze, no cut.
```

| take | frames (start → make end) | brief3 camera move | one exchange to keep (cut the rest) | contact frame to find for SFX |
|---|---|---|---|---|
| `t05` | `frames/t05-raising.png` → new, high above new ridge | spiral up the mountain as it rises | serpent lunge → mid-air collision, Sơn Tinh hurls Thủy Tinh down → hills rise (drop the second charge at 4.6–8 s) | hurl/slam frame; drum on crest |
| `t06` | `frames/t06-split-stone-v2.png` → new, low beside Thủy Tinh in water | fall beside the falling man | Thủy Tinh springs → Sơn Tinh traps wrist and flips him onto his back → Thủy Tinh rolls up (drop spinning kick and dash-back) | back slams into flood |
| `t07` | `frames/t07-open-palm-v2.png` → new, on Sơn Tinh's open palm | whip from attacker to defender | staff wrench → open-palm chest strike → Thủy Tinh thrown, skids (drop staff catch, grapple, flip, shoulder ram) | palm lands on chest |
| `t08` | `frames/t08-summit.png` → new, high under splitting crest | under-the-leap worm's-eye pass | wave-leap collision → summit lifts Sơn Tinh → staff meets crest in white flash | staff meets crest |
| `t09` | `frames/t09-waters-return.png` → new, high wide over amber delta | closing crane pull-back | flood drains, Thủy Tinh sinks arm raised → storm breaks, village glows on lone swell | arm sinks; village drum |

Checklist before `--dry-run`: (a) LOCK has no camera wording; (b) CAMERA opens MOTION, states start, path, end, degrees ≥60, meters ≥15, move differs from other fight takes; (c) no camera-lock words in camera context (keep/hold/same/fixed/still/steady/static/side-on/locked/stays); (d) start and end frames share clothes, weather, light, same place, different camera; (e) one exchange, three ordered beats, one foreground fighter large and one deep; (f) refs attached in the same order as the prompt.

## 4. Edit and sound order for the remaining steps

1. Record `t03` verdict from `camtest.jpg` + strips (clean windows around 0–4.6 s and 5.4–7.5 s; own); set real statuses for `t01`, `t02`/`t02b`, `t03` in `takes.json`/`takes.md`. Check: keep `t03` or flag it for the retake call.
2. Replace placeholder ranges in `edl.json` with logged windows: `t01` `c01` 2–26, `c02` 26–50, `c03` 112–190; `t02b` `c04` 16–42, `c05` 42–98, `c06` 98–136; `t03`, `t04` from strips; run `python -X utf8 film/lint_film.py`. Check: 60–70 s, 24 fps, every cut inside a usable window, 2–3 cuts per take, no banned camera words.
3. Build a rough cut from takes on hand (`t01`, `t02b`, `t03`, `t04`) with `assemble.py`, watch it as 6 fps strips, list the five weakest seconds and map each to a take/cut. Check: that list, not the plan, sets retake priority.
4. Make end frames for `t05`–`t09`; rewrite prompts to §3; rebuild `frames.jpg` and open it; update `edl.json` `framing`/`content` wording (R2, R9). Check: each pair is on-model, 1920x1080, depth-staged, distinct move, lint clean, `--dry-run` shows 10 credits with `--end` accepted.
5. In credit order (§5): generate a take, open 3 fps and 6 fps strips, log usable windows and defects in `takes.md`; drop it into `edl.json`, run lint + preview. Check: continuity with previous/next cut, spatial map, colour anchor, and a clean window for each planned cut.
6. After `t05`–`t09` are cut in: lock picture, rank every cut's seconds on strips, spend retake call(s) on the weakest cut first, re-run `assemble.py`. Check: weak cut replaced or old window restored; total still 60–70 s.
7. Colour: one pass across all takes; play neighbours back to back. Check: Sơn Tinh ochre / Thủy Tinh teal identity holds and storm-teal → amber does not jump between adjacent cuts.
8. After picture lock, sound: keep every take muted; retime `audio/sfx_plan.json` cues to actual contact frames from step 5 (current offsets are planned frame positions, own); check hits land on frame and no speech/music leaks.
9. Score: fix the stale Flow Music selector (`README-stage1.md`) or use a licensed fallback; pick the candidate by measured loudness shape, trim to film length, mix score + SFX. Check: instrumental, -14 LUFS ±1, true peak ≤ -1 dBTP.
10. Final assembly and checks: `film/final.mp4` ≤ 48 MB, 1920x1080, 24 fps, 60–70 s, no black > 0.3 s, no freeze > 0.3 s in the fight; watch 6 fps strips twice; write `NOTES.md` (≤ 8 lines + credits). Check: five weakest seconds re-listed and fixed before reporting `stfa finished`.

## 5. Credit plan

- Ledger (`takes.md`): 4 of 10 lane calls used (`t01`, `t02`, `t02b`, `t03` camtest); **6 calls left** = 5 new takes (`t05`–`t09`) + 1 retake. The brief ceiling (6 new + 2 retakes) is larger than the lane's remaining calls, so the 10-call lane cap binds; if the caller releases calls beyond the ledger cap, spend extras in the order given below (own).
- Free before any paid call: end frames for `t05`–`t09`, trimmed prompts, `--dry-run` with `--start`+`--end` (must read 10 credits), lint clean. Zero credits.
- Spend order for new takes: **`t05` → `t06` → `t07` → `t08` → `t09`** (5 calls = 50 cr). `t05` first because the rising mountain it creates is the physical base `t08` and `t09` stand on; `t09` last because the calm closing can be cut to its cleanest 5 s. After each call, open strips, log, and preview in the rough cut before the next call.
- Keep `t03` camtest as take `t03` on its clean windows. If the final cut cannot avoid its 4.7–5.3 s foam blob, the 6th call re-makes `t03` with a start+end prompt and no retake reserve remains.
- Retake call 6 (10 cr) goes to the **single weakest cut in the full rough cut**, judged on 6 fps strips. Likely queue from logged defects (own): (1) `t08` white-out/split (tiny-fighter framing, most packed prompt); (2) `t07` if the trimmed palm strike still breaks; (3) `t03` if the blob cannot be cut around; (4) `t02b` burst at 1.67–1.83 s and dais drift after ~2 s.
- If extra calls are released (ceiling 6 new + 2 retakes): call 7 = re-make `t03` if rejected, otherwise a second retake on the next-weakest cut after `t08`; call 8 = the other of those two. Never exceed 6 new takes + 2 retakes.
- Retake rule: name the cut and the seconds to fix, change one thing (drop a beat, simplify a contact, separate camera in the end frame); if the retake does not beat the old window on strips, keep the old take and report the 10 credits. Stop and report if `banana.py` shows a price other than 10.
