# v7bible notes — Linh visual bible + 3 pilot keyframes (Flow NB3, 0 credits)

Date: 2026-12-10. Brief: `productions/tuong-gioi-storyboard/v7/briefs/v7bible.md`.
Outcome: **ok — all deliverables produced, 0 credits spent.**

## Credits and call count

- Account: personal Pro `/u/1/` (tukumalu91@gmail.com, PRO), one Helium tab (id 1960418041), closed at the end (`browse tabs` list empty afterwards).
- **Balance before: 930** credits (`930 Google Flow credits`, header avatar / Account details, read before any generation).
- **Balance after: 930** credits (read after all runs, independently via `runs/tools/flow_drive.js` balance step). **0 credits spent.**
- No positive-cost generation was ever approved. Every NB3 agent reply stated Free / 0 credits before generating (e.g. “The credit cost for this generation is Free (0 credits)”, “I'll generate 1 image … (0 credits / Free)”). No Approve/Reject radios ever appeared on an image generation, so no Reject click was needed there.
- **NB3 calls: 9 / 25 cap**
  1. `linh_sheet` (1)
  2. `v7_03_start` (2)
  3. `v7_05_start` v1 (3) — superseded by v2 (face framing, kept as `v7_05_start_v1.png`)
  4. `v7_06_start` v1 (4) — superseded by v2 (face framing, kept as `v7_06_start_v1.png`)
  5. `v7_05_start` v2 (5)
  6. `v7_06_start` v2 (6)
  7. `v7_03_end` (7)
  8. `v7_05_end` (8)
  9. `v7_06_end` (9)
  Failed-driver attempts that generated nothing (not counted): the first `linh_sheet` log line (driver parse bug; same single generation was then resumed and downloaded), and one `v7_05_start` prepare error on the `/edit/` page (no project created, nothing submitted) before the home-navigation fix. Character creation used an upload only (no “Create body”/generation click). The video probe (below) never started a generation.

## Deliverables (all PNG 1920x1080, resized from 2720x1530 2K downloads with `cv2.INTER_LANCZOS4`)

| file | notes |
|---|---|
| `linh_sheet.png` | Master sheet on pale rice paper: full-body front, three-quarter, back, large face close-up. Same girl in all views; chin-to-shoulder black bob parted slightly left, white T-shirt, dark jeans, black flats, cloth crossbody bag with carved turtle shell peeking out (faint teal). Flat ink, clean face. Accepted on call 1. |
| `v7_03_start.png` | MCU at ancestor altar: Linh three-quarter looking down at cracked plate, jade beads in both hands, framed grandma portrait + incense behind. Face large/clear (~1/3 frame height). |
| `v7_03_end.png` | Same frame/face/altar; gaze raised camera-left, beads lifted to chest, teal glow on chin/eyes, thicker incense smoke. |
| `v7_05_start.png` (v2) | Riverbank Thanh Giang: Linh foreground-left, looking up in awe, hands half-raised; colossal mossy elder holding glowing teal shell, two elders in fog behind. Face ~24% of frame height after framing-fix retry (v1 was ~20%). |
| `v7_05_end.png` | Same Linh/riverbank; elder head lowered, glowing eye + shell placed into her raised hands. |
| `v7_06_start.png` (v2) | Mine road: Linh left-center beside money-cart wheel, cage + chains on cart, bronze drum, watchtowers, masked bandits right. Face ~27% after framing-fix retry (v1 was ~14%). |
| `v7_06_end.png` | Same frame; iron chain whipped in a taut arc across the right half knocking a bandit back, Linh low in a forward dash clutching her bag, hair flying. |
| `identity_sheet.png` | 1920x1080 grid (480x270 tiles): `linh_sheet` + all 6 keyframes + 2x zoomed face crop per keyframe, labelled. Visually inspected: same face, bob, eyes and proportions across all 7 images; only expression differs (downcast / awe / determined dash). Face crop for `v7_03_start` is tight on the right hair edge; identity still reads clearly. |

Prompts: `prompt_linh_sheet.txt`, `prompt_v7_03/05/06_start.txt`, `prompt_v7_03/05/06_end.txt` in this folder — style prefix (`beats-v7.json` `style.ink` + `style.ink_negative`, `b12.png` anchor) plus each beat's verbatim `nb3_start_prompt` / `nb3_end_prompt`. For the two retried starts one appended framing sentence was added (“bring Linh much closer … her FACE alone … at least 25% of the frame height”) because v1 faces fell below the brief's 22–38% check; the rest of the beat prompt was unchanged. Ends were NB3-edited from the single approved start frame (1 ingredient, proven v5nb3 method; `linh_sheet.png` was not needed since no face drift appeared). Starts attached `linh_sheet.png` + `b12.png` (copied to `C:/Users/tukum/AppData/Local/Temp/` for `setInputFiles`).

## pose_check (re-run on final files)

```
OK v7_03_end.png: ssim_bg=0.996 changed=0.153
OK v7_05_end.png: ssim_bg=0.988 changed=0.180
OK v7_06_end.png: ssim_bg=0.988 changed=0.254
```
All pass `ssim_bg >= 0.80` and `changed_frac` in `[0.02, 0.35]`, and all exceed the >=0.08 motion aim. No end-frame retries were needed.

## `@Linh` Flow Character creation (status: created)

Exact UI steps taken in the sheet's project (`511ea908-b80e-44b7-854e-6205b40236d4` on `/u/1/`):

1. Cropped two clean plain-background views from `linh_sheet.png` with `make_crops.py`: `linh_front.png` (full-body front, 346x983) and `linh_face.png` (face close-up, 672x999); also `linh_threequarter.png` saved but unused. Copies put in Temp for upload.
2. In the project sidebar clicked **Characters** → **Upload** (single-file input; uploading both at once is rejected by the input) with `linh_front.png`. This created a character page (`/character/266155c3-ea0a-4b3c-93e5-4f3fd85b70dd`) with the uploaded image as its Portrait.
3. Filled **Character name** = `Linh` and **Character personality** = “15-year-old Vietnamese girl, chin-to-shoulder straight black bob parted slightly left, clear dark eyes, white short-sleeve T-shirt, dark blue jeans, black flat shoes, plain cloth crossbody bag holding a bowl-sized carved antique turtle shell. Quiet, determined.”
4. The page also offers “Select a voice” (left unset — voice is out of scope), a “Create body” button (not clicked: it would run an NB3 generation and the uploaded full-body view already covers the body), and an “Add ingredients” NB3 edit box (not used to add the face crop as a second image: that path only feeds an edit generation, not the character bundle). One clean image satisfies the documented 1–2 image requirement.
5. Clicked **Done**. The project media sidebar then shows a **“Linh”** character group alongside the sheet and `b12.png`. Screenshot of the character page: `char_page.png`.

## 0-credit probe: Frames-to-Video + `@Linh` combined? (result: NOT supported)

Ran in the `@Linh` project (`/u/1/project/511ea908…`), prompt `prompt_probe.txt`: “Make ONE video with Veo 3.1 Lite, 8 seconds, Frames to Video: first frame probe_v7_03_start.png, last frame probe_v7_03_end.png (10 credits), featuring @Linh … Tell me the credit cost before generating.” No video was generated and nothing was approved.

- Attempt 1: only one frame attached in that turn (driver counted a history ingredient). Agent replied immediately, with no Approve/Reject screen: “I can't start this generation yet because of two things: Missing frame: Only one image is attached in this turn … Model/tool limit: Veo 3.1 - Lite first-and-last-frame interpolation only accepts the start and end frame images—it doesn't support attaching a character reference (@Linh) at the same time. The credit cost for an 8-second Veo 3.1 - Lite video is 10 credits. Please attach the missing frame and let me know if you'd like to proceed with just the start and end frames (10 credits), or use reference-to-video instead if you want to include @Linh as a character reference.”
- Attempt 2 (both frames verifiably attached: ingredient count baseline+2, agent confirmed “Both frames are now attached”): “but Veo 3.1 - Lite Frames to Video interpolation still doesn't support attaching a character reference (@Linh) alongside the start and end frames. The credit cost for an 8-second Veo 3.1 - Lite video is 10 credits. Would you like me to generate the interpolation video using just the start and end frames (without @Linh), or use reference-to-video instead?”
- No confirmation/Approve screen ever appeared, so there was nothing to click Reject on; the agent refused before generation. **0 credits spent** (balance 930 → 930). Conclusion for the video lane: use frames-only interpolation (identity is already baked into the approved start/end frames) or reference-to-video with `@Linh` — not both in one Veo 3.1 Lite call.

## Driver / method notes

- Lane-local driver `nb3_drive.js` + `run_nb3.py` (adapted from the proven `runs/tools/flow_drive.js` patterns: balance via header avatar, picker attach loop, “Open image in editor” → Download media → “2K Original size”, cost-text detection with auto-Reject). `runs/tools/` was not modified.
- New projects default to NB3 16:9 2K but 2 outputs; the first project was set to x1 in Agent settings. In later projects the x1 menu button was covered (“Can't reach button Agent settings”) and the setting failed silently — harmless because every prompt says “create ONE single image only” and every agent reply confirmed exactly 1 image (“I'll generate 1 image…”).
- Ready-detection fix: snapshot text contains hidden “Open image in editor” placeholder nodes, which false-triggered while generating; the lane driver now requires a *visible* button and no visible Stop button.
- Each generation made a new Flow project on the personal account (empty “Dec 10” projects); they cost nothing.
- Residual Flow sparkle watermark is visible bottom-right on some 2K downloads (e.g. `v7_03_start/end`, `v7_05_*`) — tiny, same as v5nb3; flagging for the video/splice lanes.
- Extra lane files (scratch/backups, not deliverables): `*_v1.png` start retries, `linh_front/face/threequarter.png` crops, `char_page.png`, prompt/driver scripts, `run_log.jsonl`.
