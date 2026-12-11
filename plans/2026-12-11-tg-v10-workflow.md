# Tưởng Giới v10 run book (90 s, painterly look): delta over v8

Base: `plans/2026-12-10-tg-v8-workflow.md` (every rule there stands unless this file overrides it: credit guards, Flow account order, Helium serial rule, NB3 2K resize, audio headroom, upload copy, public credits).
Evidence: `plans/2026-12-11-tg-v10-transcript-insights.md` (40 rows from the animation-guide videos). Look: `teardown/quang-trung/LOOK.md`. Story: `productions/tuong-gioi-storyboard/v10/` (14 beats = v8 narrative stretched to 90.0 s).

## What changed vs v8
| | v8 | v10 |
|---|---|---|
| Look | thủy mặc ink wash on paper | painterly matte painting, chiaroscuro torch pools, cold fog, salmon/orange fire in climax (reference teardown) |
| Length | 60 s, 10 beats, 5 Veo | 90 s, 14 beats, 8 Veo: Lite b03 b05 b06 b12 b13; **Fast (epic) b08 Thạch Sanh, b10 Thủy Tinh wave, b11 Sơn–Thủy đại chiến** |
| Moves | Veo hero takes + stills | pilot showed Veo elemental FX works (user: "looking great"): keep Veo for fire, water, smoke, explosion; 2.5D parallax with true-alpha layers for the 5 held tableaux (b01 b02 b04 b07 b09); b14 verse card |
| Credits | 100 cr cap | **130 cr cap** (user-approved) = 110 first takes (3 Fast x 20 + 5 Lite x 10) + 20 retake reserve; pilot spend counts inside it |

Old `v9/` (invented Part 2) is archived and not reused; its Veo takes do not match this story.

## Insights adopted (from the animation-guide videos in `source/`: Higgsfield HIG, Flick ZAK and JOY, QQ, LU; rows 1-10 are table row numbers in the insights file, 11-14 come from a direct re-read of the transcripts on 2026-12-11)
1. **STYLE_LOCK string** (rows 3, 11): one painterly style sentence, copied word for word into every NB3 and Veo prompt; diff each prompt against it before spending. Seed: "painterly semi-realistic matte painting, visible oil brush texture, near-black shadows with one warm light pool, cold teal fog, no text".
2. **Simplify before Veo** (rows 33-34, 36): run a 0 cr NB3 clean-up on Veo start/end frames (less fine texture, big readable shapes). Fix every defect in the still, never by rewriting the Veo prompt.
3. **Two-block Veo prompts** (rows 38-39): `LOCK` (exact look, no glossy/3D/photo) then `MOTION` as timed verbs in seconds (burst, pause, recoil, settle), screen-direction words, no "smoothly/dynamic". Wide shots: silhouette + path + tempo only.
4. **Layered parallax plates** (rows 23-25): NB3 empty plate + one true-alpha layer per moving element (fog, smoke, embers, banners). Checkerboard QA every sprite. Pilot proved NB3 native RGBA works at 0 cr.
5. **One master per location** (rows 26-27, 37): widest NB3 master first, crop inserts and derive angles from it.
6. **Pixel-diff gate on every NB3 edit** (rows 5, 22): fix state changes (wet, singed) by causing the frame, then targeted edit; outside-region diff must stay under threshold. Fallback to a video-frame grab only after two failed NB3 edits.
7. **Top-down layout + timing arrows in the SVG boards** (rows 13-14): entrances, peaks, exits of each element; screen-coordinate trajectories (row 19).
8. **Intent sentence** (row 7): "Every element tests Linh, and the jade shell answers it." Reject beats that don't serve it.
9. **Segment logging** (row 21): note usable ranges per take on the 3 fps strip; hybridise before any 10 cr retake.
10. **Real reference board per element** (row 8): 3 concrete nouns and 1 light word per element (flame, wave, smoke, blast) in the NB3 prompts.

11. **Anticipation, action, settle** (HIG [20:49] creature "spine rises, belly glows" before the growl; HIG [19:51] glance/pause/shift): every elemental Veo prompt gets three timed phases: build-up (embers gather, water pulls back, sky flickers), peak (burst, crest breaks, strike), settle (spray falls, smoke drifts). Without the build-up the effect reads as a pop.
12. **Real physical behaviour in the MOTION block** (JOY [12:35] beetle "short quick burst, stop, twitch, uneven rhythm"): write fire, water and smoke the way they really move: flame tongues lick up and flicker unevenly, sparks arc then fall, a wave builds, crests, breaks, foam spreads; never "smoothly flows".
13. **Chain adjacent Veo beats by frame** (ZAK [08:31] "take a render from exactly the same angle as the video"): when Veo beats touch (b05-b06, b10-b11, b12-b13), start frame of beat N = last frame of take N-1 (grabbed, then NB3-cleaned), so fire/water continuity survives the cut. Also keeps the epic b10-b11 run feeling like one motion.
14. **Fix colour and light in the still** (JOY [08:52] "whatever color is in your reference ends up in your video"): grade every start/end frame to the beat's palette and one light direction before Veo; no after-the-fact grading except the global grade in assembly.

Kept from v8 (insights confirm or conflict is unproven): frames-only Veo, no `@Linh` with start+end frames (conflict C1); paired start/end frames (C2); never attach sketches as references (row 20). One A/B allowed on b06: paired frames vs start-frame + motion text, one take each, inside the cap.

## Stages
1. **Storyboard** (done by lanes): `beats-v10.json`, `STORY.md`, 13 SVG sketches, `index.html` page. **Gate: user review. No credits before approval.**
2. **Pilot (new story), 30 cr**: b04 parallax with layered plates and name tag (0 cr) + b06 fire/explosion on Lite (10 cr) + **b11 epic clash on Fast (20 cr)** = 30 cr; the b11 take also measures the Fast vs Lite gap. Upload Unlisted; user reviews; fix the recipe. Pilot takes are reused in the full run.
3. **NB3 keyframes lane** (0 cr, `/u/1`): Linh sheet from the pilot, STYLE_LOCK, masters per location, start/end pairs for 7 Veo beats, layer plates for 5 parallax beats, b14 black card. `pose_check.py` + visual sheet.
4. **Veo lane** (`/u/0` first, then `/u/1`): remaining Veo beats, live-quote guard, cap 130 cr total including pilot, log in `CREDITS.md`.
5. **Silent 90 s assembly**: parallax renders + name tags + clean `-filter_complex concat` (never `-c copy`); verify 90.0 s and a strip viewed.
6-8. Subtitles (lục bát), one Flow Music track, mix, burn, QA, upload: as v8 stages 6-8 with the 14-beat timings.

## Lanes (necro, `opencode-go/muse-ember-1.1-free`)
Story, sketches, NB3 keyframes, Veo shooting, YouTube upload run as Ember lanes; I verify and publish. One Helium tab at a time across all lanes.

## Flow capability probe (UNVERIFIED until piloted; read the live Flow UI, never assume)
- Models and prices to read live: Veo 3.1 Lite 10 cr, Fast ~20 cr, Quality ~100 cr per 8 s. Epic beats use Fast; Quality only if the user approves after a Fast test.
- Features to look for on the b11 pilot: Extend (continue a clip past 8 s for one longer clash), Ingredients (never combined with start+end frames, per v8), camera-motion presets, Veo native audio (candidate SFX for explosions, water, thunder: keep only if clean, else Freesound per v8).
- Record what exists and what each costs in `v10/pilot/FLOW-CAPS.md` during the pilot.
