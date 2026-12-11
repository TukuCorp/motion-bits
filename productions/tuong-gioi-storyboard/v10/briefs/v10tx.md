# Brief v10tx: insights from the reference transcripts for the animation workflow

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Read the 7 transcripts below and write `plans/2026-12-11-tg-v10-transcript-insights.md`: a table of concrete, actionable insights (what to do differently in our Tưởng Giới 90 s pipeline), each cited to transcript file + `[MM:SS]`.

## Why
The user collected these videos on AI animation workflows and wants their insights built into our next run book. None of them is cited yet in `plans/2026-12-10-tg-v8-workflow.md` (read it first, so you know what we already do: NB3 keyframes in Flow, Veo 3.1 Lite frames-to-video 10 cr/8 s, 2.5D parallax in ffmpeg, Flow Music, lục bát subtitles, credit guards).

## Inputs (all under `source/`, git-ignored: use `Get-ChildItem source -Recurse` or `rg --no-ignore`)
1. `_m7oNOKvm_w-transcript/_m7oNOKvm_w-the-only-industry-level-pipeline-for-ai-animated-characters.txt`
2. `zakFNEOPq0M-transcript/zakFNEOPq0M-making-ai-animation-with-a-traditional-animators-mindset.txt`
3. `qqX2U9uk4Pg-transcript/qqX2U9uk4Pg-master-ai-animation-in-3-steps-full-beginner-workflow.txt`
4. `Lu8XtPFV2gw-transcript/Lu8XtPFV2gw-i-tested-the-craziest-use-cases-for-nano-banana-3-insane-results-cleaned.txt`
5. `PLDdUVGwLJW7I-transcripts/01-867vfqu3Z5Q-how-to-reverse-engineer-any-video.txt`
6. `PLDdUVGwLJW7I-transcripts/03-JOYoetswdQY-how-to-make-2d-ai-animation-with-seedance-without-wasting-cr.txt`
7. `PLDdUVGwLJW7I-transcripts/02-jTc7a5_NPuw-i-tested-the-first-design-taste-model-it-actually-gets-ux.txt` (UX design tool; skim only, probably 0-1 relevant rows)

## Tasks
1. Read each file fully. For each, 3-8 insights that apply to making a 90 s painterly animated short with: Nano Banana 3 stills, Veo 3.1 Lite frames-to-video, ffmpeg/HyperFrames parallax, name tags, music, subtitles.
2. Table columns: `#`, `Stage` (story / look / keyframes / consistency / motion-prompting / Veo / credits / parallax-FX / sound / edit / review), `Insight` (one sentence, imperative), `Evidence` (file + `[MM:SS]` + a short quote <= 15 words), `We already do it?` (yes / partly / no, from the v8 workflow), `Action for v10` (one concrete change, or "none").
3. After the table: **Top 8 changes for the v10 run book**, ranked by expected gain for fluid elemental animation (fire, water, smoke, explosion) at low credit cost. One line each.
4. **Conflicts**: any insight that contradicts a v8 rule (e.g. frames-only Veo, no @Linh). Say who is probably right and why, labelled VERIFIED (shown in the video itself) / CLAIMED (speaker says it) / UNVERIFIED.

## Hard rules
- Every row needs file + timestamp evidence. If a video has nothing useful, write NOT FOUND for it; never invent.
- Do not copy long passages; short quotes only.
- Write only the one output file.

## Out of scope
Editing the workflow plan itself, other folders, images, Flow, browser.

## Done when
1. The output file exists with the table (>= 25 rows), Top 8, Conflicts.
2. Every row has a `[MM:SS]` that exists in the cited file (spot check 5 rows with `Select-String`).

## Report-back (mandatory last action)
`hc send t1m0 "v10tx finished: plans/2026-12-11-tg-v10-transcript-insights.md written"`
