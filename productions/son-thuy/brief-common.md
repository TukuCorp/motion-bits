# Son Tinh vs Thuy Tinh: shared brief for lanes sta, stb, stc

Repo: C:/Users/tukum/Downloads/motion-bits. Today is 2026-12-19 (ICT). You run on DeepSeek V4.1 Flash, high effort. You can see images: open every picture you make.

**Goal:** three competing films of one legend, 16:9, 1080p24, 75-90 s each, in three styles. The user picks on their phone. The fight must look fluid and impressive: clear body mechanics, escalating powers, real impact.
**This run is phase 1 only:** story, shot list, look, character sheets, three hero frames and one free motion test. Then stop. Veo clips, music and final assembly come after the user approves the look and a credit budget.
**Spend thinking and iterations freely** (OpenCode tokens are plentiful). Spend image generations carefully: about 14 per lane, because all lanes share one daily quota.

## Read first
- `C:/Users/tukum/.claude/skills/banana/SKILL.md`, then its `references/images.md` and `references/video.md`.
- `productions/tuong-gioi-storyboard/v11/design/son-thuy-bible.md`: sourced legend facts, dress and powers. Use its facts, not its painterly look.
- `plans/2026-12-11-tg-v11-workflow.md` section 3b: the Nano Banana 3 recipe.

## Story spine (all three films)
King Hung's daughter My Nuong; two suitors; Son Tinh, lord of Tan Vien mountain, brings the gifts first and wins her; Thuy Tinh, lord of the waters, arrives late and attacks. The water rises and the mountain rises with it. Thuy Tinh withdraws, and returns every year. At most 12 s of set-up, at least 50 s of fight, a short closing image of the yearly return. No dialogue; at most three short Vietnamese captions with correct diacritics, set in code later, never inside generated images.

## Decided (do not re-open)
- Bronze Age Vietnam (Dong Son drums, Lac bird motifs, stilt houses, karst and river delta). Not Chinese, Japanese or generic fantasy dress.
- Original character designs. Borrow the genre's craft, never an existing character, logo or named artist's work.
- Both fighters are human-sized and expressive; the scale comes from water and mountains. Son Tinh = earth, ochre, stone, trees. Thuy Tinh = water, teal, storm. Each must read by silhouette alone.
- Characters are generated inside the scene in the same light. No cut-out character pasted on a background. Transparent layers are for effects and foregrounds only.
- No heat-haze, ripple or displacement warps. Hard cuts, smears and impact frames instead.
- The score will be instrumental.

## Use Nano Banana 3 fully
Multi-image references with each image's role named by position; character sheets; chat edits with `--continue` (one change per turn, then what stays); end frames made as edits of start frames showing the RESULT of the action; transparent effect layers; sprite grids of consecutive key poses for drawn frame-by-frame action; one location master that shots are framed from.

## Tasks
1. `STORY.md`: one page. The fight as 5-6 escalating exchanges, each with who attacks, the counter, the consequence, and one image nobody would expect.
2. `shots.json`: 22-32 shots, summing to 75-90 s. Fields: id, start, dur, framing, camera, action (wind-up / hit / aftermath), screen_direction, characters, start_frame, end_frame, method, sfx, music, transition. `method` is one of: `veo` (one 8 s take can supply 2-3 cuts; at most 10 takes in the film), `sakuga` (drawn pose sequence, 8-12 fps), `still` (keyframe with camera move and effect layers), `card`. Write and run `lint_shots.py`: total length, no gaps, screen direction kept within an exchange, at most 10 takes, no shot over 5 s except one hold.
3. Style image: make 2 candidates, judge them, keep the better as `look/style.png`.
4. Sheets using style.png as reference: `look/son-tinh.png`, `look/thuy-tinh.png` (front, 3/4, profile, one fighting pose, face close-up, plain background), and `look/my-nuong.png` if she appears in more than one shot. Check hands, dress, colour and silhouette; fix with one edit.
5. `look/location.png`: the battlefield master, no people.
6. Three hero frames at 1920x1080 using the references: `look/hero-1.png` the opening clash, `look/hero-2.png` the biggest moment, `look/hero-3.png` a close, emotional or violent detail. At least one shows both fighters in contact.
7. Motion test `test/sakuga.mp4`, 4-6 s, 1080p24, free: one exchange from a Nano Banana 3 sprite grid or a chain of edited keyframes, timed on ones, twos and threes with anticipation, smear, impact frame, hold and drawn effects. The figure must really change pose. Open a 3 fps strip, then improve it at least twice.
8. `look/board.jpg`: one contact sheet, 1920 px wide: style, sheets, location, heroes, labelled in code.
9. Self-review: score silhouette, anatomy, Vietnamese setting, style fidelity, impact and consistency from 1 to 5 with a reason. Redo anything below 4, within the image limit.

## Hard rules
1. All pictures go through `python -X utf8 C:/Users/tukum/.claude/skills/banana/scripts/banana.py image ... --project son-thuy`. Other lanes share the browser and the tool queues for it: give the shell call a 40 minute timeout, run one image call at a time, and keep writing between calls. If it says another run holds the browser, wait and run it again. Never delete the lock file.
2. Never run `banana.py video`, `music` or `review`. Never spend credits, sign in, switch accounts or solve a captcha. On any other exit 2, stop image work and report the message.
3. If the Nano Banana 3 quota ends, do not use `--fallback`. Finish the rest, list what is missing and report partial.
4. Write only inside your own folder. Do not commit. Save each prompt as a file in `prompts/`.
5. Keep each code file under 1000 lines. Run one ffmpeg render at a time. Do not print raw dumps. No account emails or balances in any file.
6. Resume rule: if a file already exists and is good, keep it and go on.

## Done when
`lint_shots.py` passes; every file in tasks 1-8 exists and you have opened it; ffprobe shows test/sakuga.mp4 at 4-6 s, 1920x1080; `NOTES.md` starts with at most 10 summary lines (look, strongest image, weakest image, images used, what Veo should do, open problems) followed by the scores. Report weaknesses plainly.
