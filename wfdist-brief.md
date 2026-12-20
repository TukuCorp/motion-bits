# Brief: wfdist - turn three animation-workflow transcripts into a workflow for film A

Repo: C:/Users/tukum/Downloads/motion-bits. Today is 2026-12-20. You are a reader and writer: no paid calls.

**Goal:** `productions/son-thuy/a-anime/film/WORKFLOW.md`, at most 120 lines: the lessons from three transcripts, applied to finishing film A (Son Tinh vs Thuy Tinh, anime look, Veo 3.1 Lite takes at 10 credits each, driven by banana.py; 6 takes still to make, 1-2 retakes).
**Why:** the user picked film A as the one to finish and asked that the workflow follow these transcripts. A's two earlier problems were a fixed 2D camera and Veo drifting in backgrounds, costumes and bodies when a prompt asked for too much.

## Read (in this order)
1. `source/rRql8l-XNBI-transcript/rRql8l-XNBI-how-to-save-credits-making-ai-animation-full-scene-breakdown.txt` (scene breakdown, credit saving, draft first)
2. `source/qqX2U9uk4Pg-transcript/qqX2U9uk4Pg-master-ai-animation-in-3-steps-full-beginner-workflow.txt`
3. `source/_m7oNOKvm_w-transcript/_m7oNOKvm_w-the-only-industry-level-pipeline-for-ai-animated-characters.txt`
(`source/` is git-ignored: use `rg --no-ignore` or read the paths directly.)
Then A's own state: `productions/son-thuy/a-anime/film/takes.md`, `takes.json`, `edl.json`, `prompts/` (video prompts, one file per take), `README-stage1.md`, and `productions/son-thuy/brief3-camera.md`.

## Write WORKFLOW.md with these sections
1. **Rules that apply to A** (8-12 rules). Each: the rule in one line, the transcript id + [MM:SS] it comes from, and what it changes for A's takes. Only rules a Veo-Lite, start+end-frame workflow can use: shot planning and camera, continuity of character and background across shots, prompt structure, testing cheaply before spending, reusing assets, edit and sound order. Skip anything that needs a tool we do not have (say so in one line at the end).
2. **Gap table** (A today vs the rule): for each rule, does A's current plan already follow it (yes / partly / no), with the file that shows it.
3. **Prompt checklist**: a fill-in template for each remaining take's video prompt, built from the rules plus the brief3-camera rules (camera move first, depth staging, one exchange per take, no camera-lock words).
4. **Edit and sound order** for the remaining steps, as a numbered list: what to do first, what to check after each step.
5. **Credit plan**: how to spend the remaining takes so the weakest cut gets the retake first. Do not propose more than 6 new takes + 2 retakes.

## Rules
- Quote nothing longer than 12 words from a transcript; paraphrase and cite [id MM:SS].
- If two transcripts disagree, say so and pick one for A with a reason.
- Mark any claim that comes from your own judgment, not a transcript, as (own).
- Write only WORKFLOW.md. Do not edit other files. Do not run banana.py, open a browser, or spend credits.
- Keep prose short. No filler.

## Done when
WORKFLOW.md exists, is at most 120 lines, every rule has a transcript id and timecode, and you have re-read it once and fixed any rule that is not tied to a take.
As your last action run: hc send t1z3 "wfdist finished: productions/son-thuy/a-anime/film/WORKFLOW.md (N lines, R rules)"
