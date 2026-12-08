# Brief tg-subfix: subtitle legibility fix + re-render (P5 fix round)

Folder: C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard (SB). Write only inside SB/runs/ and SB/night/tg-subfix.md; throwaway in SB/runs/_tmp/subfix/. Today 2026-12-09 ICT.
Context: the 60 s ink teaser SB/runs/ink/tuong-gioi-ink-v4.mp4 passed every final check except subtitle legibility. Read SB/night/tg-assemble.md (how the film is built and rendered) and the judge file C:/Users/tukum/Downloads/motion-bits/.coop/tg-night/07-verify-r6.md (per-cue table and fix list).
Out of scope: any shot, the score, subs.json wording, the title card, timing. Change only the subtitle styling in the spine (runs/ink/build_spine.py and what it generates).

## Task
1. Subtitles: keep the brush-script font, white, 40 px, 7 % bottom margin, no box. Add (a) a soft dark gradient scrim over the bottom ~18 % of the frame, rgba(0,0,0,~0.6) at the bottom edge fading to 0, faded in/out only while a cue is on screen; (b) a strong dark outline/shadow on the text (e.g. text-shadow 0 2px 10px rgba(0,0,0,.95), 0 0 4px rgba(0,0,0,.9), plus a ~1.5 px dark stroke). Seek-safe animation only.
2. Rerun build_spine.py, the HyperFrames check, and snapshots at 15, 19, 23, 6.5, 31, 48 s; open them and confirm every cue is readable when the frame is shown at phone width (~400 px wide: downscale and look).
3. Re-render SB/runs/ink/tuong-gioi-ink-v4.mp4 exactly as tg-assemble did (same audio, specs). Re-run: ffprobe (60.0 ± 0.1 s, h264 1080p30 yuv420p, aac 48 k stereo), ebur128 (-14 ± 1 LUFS, TP ≤ -1), blackdetect (only 4.0-4.3 s), regenerate SB/runs/ink/contact.png.

## Hard rules
UTF-8; code files ≤ 1000 lines; no dollar sign in shell text; one render at a time; look at frames before claiming they are fine.

## Output
SB/night/tg-subfix.md: what changed (file:line), snapshot paths, the phone-width check per cue s1-s8, and the check outputs.

## Last action (mandatory)
hc send t1ck "tg-subfix finished: <ok|partial>, file night/tg-subfix.md"
