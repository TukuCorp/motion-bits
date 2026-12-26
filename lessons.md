# Lessons

## Character cutouts (2026-12-10, from reflect)
- Don't cut characters out of finished panels: the 2026-12-08 night run left smeared seams on faces and had to keep every panel whole. Generate the character and the background as separate layers instead, using Nano Banana 3's native RGBA transparency and layer split (Flow image edit, already in use for end frames, see productions/tuong-gioi-storyboard/v5-v5nb3.md). Try it on one panel and check the alpha edge at 200% before using it in a whole run. Source: https://x.com/GoogleDeepMind/status/2130347348953845824

## Tưởng Giới v8 production (2026-12-10)
- **Music "fusion" means composing one new track, not crossfading:** When the user asks to fuse two music options (e.g., B→C→B), generate a single new Flow Music track with the three-part arc in the prompt instead of crossfading tracks in different keys/tempos (`.coop/tg-v8final/ledger.tsv:3`; `productions/tuong-gioi-storyboard/v8/prod/lanes/v8bcb/NOTES.md:5-8,159-160`).
- **Use Vietnamese verse subtitles over prose for mythic teasers:** Prosody-checked *lục bát* (6–8, max 2 lines/screen) gives a sung-legend cadence and cleaner mobile readability than prose captions (`.coop/tg-v8prod/10-subs-poem.md:2-4`; `.coop/tg-v8prod/ledger.tsv:17,19`).
- **Keep the protagonist visible in every beat:** Putting Linh in all 10/10 beats with one returning visual token (jade beads → `#2fbfa5` turtle shell) prevents disconnected slideshow pacing (`.coop/tg-v8story/08-summary.md:3`; `.coop/tg-v8story/04-checks.md:2-4`).
- **Inspect idle Ember lane outputs directly if report-back drops:** Ember lanes (such as `v8p1`) can write their deliverable and go idle without calling `hc send`; check expected output paths before retrying or waiting indefinitely (`.coop/tg-v8prod/07-verify-r1.md:6`).
- **Treat startup `"blocked (auth)"` alerts on `agy` as false alarms:** Startup auth-block banners on `agy` clear on their own; confirm with a normal file read or command before restarting the peer (`.coop/tg-night/ledger.tsv:4`; `.coop/tg-v8final/11-docs.md:6`).
- **Budget one visual fix round for Ember SVG sketches:** Generated storyboard SVGs drift on character hair (`b07`) and held props (`b06` lantern); plan one targeted fix pass before locking downstream prompts (`.coop/tg-v8story/08-summary.md:5-6`; `.coop/tg-v8prod/ledger.tsv:10`).
- **Require user's own one-time sign-in for Flow Music:** Agents never sign in or bypass auth walls; once the user signs in on Helium (`flowmusic.app`), subsequent lanes generate free WAV scores at 0 video credits (`productions/tuong-gioi-storyboard/v7/lanes/v7audio/NOTES.md:18-25`; `productions/tuong-gioi-storyboard/v8/prod/audio/NOTES.md:15-19`; `productions/tuong-gioi-storyboard/v8/prod/lanes/v8bcb/NOTES.md:18-24`).
- **Drain Work Flow `/u/0` (50 cr/day) before Personal Pro `/u/1`:** Always check `/u/0` live balance first (daily reset, no rollover, peak-blocked ~14:00–17:00 UTC) and spend it down to `<10 cr` before opening `/u/1` (saved 50 Pro credits on the 90 cr v8 shoot; `productions/tuong-gioi-storyboard/v8/prod/CREDITS.md:3,8-20,33-34`; `productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/NOTES.md:37`).

## Son Thuy film A: why the 60 s cut was rejected (2026-12-20)
User verdict: "disjointed scene, lack of fluidity, still lots of slop movement". Spent 110 lane credits on 9 Veo 3.1 Lite takes plus a score, sound, and an edit that passed every technical check (60.2 s, -14.35 LUFS, no black, no freeze). The checks measured the file, not the motion.
- **Hard cuts of 0.8-3.5 s between separately generated takes read as disjointed.** Every take re-invents the background, the pose and the costume detail, so a cut never lands on the same moment. Next time plan fewer, longer continuous shots and chain them: last frame of take N becomes the start frame of take N+1, and the action carries across the join. Choose the cut points on matching action before generating.
- **Slop is in the middle of each take.** Start + end frames pin the ends; Veo invents the middle: white star-bursts at contact, foam that merges two bodies, silk blobs, duplicated figures, a water hoop. We cut around about 5 s of defects per run, and what was left still moved badly. Accepting 85-90% (transcript rRql8l-XNBI [07:21]) works for a human who repaints the rest; we had no paintover step.
- **We never had a real previs.** The transcripts do the camera and staging first (Blender blocking, Draft Mode at 480p) and only then spend on the final pass. We used one camera test per film and then paid for the rest. Next time: an animatic from the planned frames, with timing and camera path, shown to the user before any paid take.
- **Gate too late.** The lane ran in goal mode through t05-t09 with one mid-run note. The t06 strip already showed a nearly fixed camera, and I let it continue. Rule: after the first two takes, join them in the rough cut with their neighbours, play it, and have the user or Claude approve before the next paid call. A strip of stills does not show fluidity; look at the joined clip at speed.
- **Untried routes (own hypotheses, not tested):** (1) drive the fight from a 3D previs (papercraft/three.js camera path with simple posed figures) and restyle it, so motion is designed, not generated; (2) shorter takes of 4-5 s with one action each; (3) a higher-tier video model for the fight only, using the 740 credits on fewer, better takes. Ask before any paid trial.
- **Side findings:** the Flow Music UI redesign broke `banana.py music` (lane C found a local chat-driver workaround); Nano Banana 3 has a daily image limit that blocked end frames for about 20 h; keep Flow links and balances out of tracked files (this repo is public), the `gphotos_upload.py` scrub had broken the script (fixed 2026-12-20).

## Son Thuy film D: previs first, then video-to-video (2026-12-23, user verdict pending)
Route (1) from the film A list, now tested: 41.5 s for 54 credits. Files in `productions/son-thuy/d-graphic/`.
- **Design the motion, let the model only paint it.** A grey three.js previs (mannequins, camera, cuts) goes into Omni 1.2 Flash as the video reference, with character sheets and a location still as image references. Omni follows poses, camera and cuts closely, so bodies do not morph and shots join on action. 360p generation (1 credit/s) plus Flow's free 720p upscale was enough.
- **Late shots in a 10 s multi-cut clip leak the grey previs look,** mostly when figures are small. Redo those as single 3-4 s shots with larger figures and a good frame from an earlier take as an extra style reference.
- **Frame whole bodies and say "ankle deep, whole legs visible",** or the figures sink to the waist. Keep previs water drops small; near the camera they become solid blobs.
- **Check frame by frame at the model's own internal cuts:** it can blend one frame there. Cut that frame out in the edit list.
- **Place the score by its hits:** cut it into sections so the big drum lands on the stamp and the clash, and drop to silence for the joke.

## Son Thuy film E: a painted still per shot, then video-to-video (2026-12-23, user: "pretty good")
72 s, 19 shots, 110 credits. Files in `productions/son-thuy/e-ink/`; `src/run.py` runs stills and takes in a queue.
- **Paint one free still per shot from the previs frame, look at it, then buy the take with that still as image 1.** It fixes ink, colour and composition before any money is spent; 15 of 19 shots needed only one take (4, 13, 15 and 16 were redone).
- **Tell the painter the previs people are "only wooden dummies"**, name what pale previs shapes are ("collapsing teal wave, not snow"), and give a good earlier painting of a creature as reference when it comes out like a puppet.
- **"Rice paper" in the prompt paints a torn paper border.** Say "full-bleed film frame" and crop 7% off the still.
- **One take holds about two or three beats.** Shot 13 with six beats lost its setting and became two men on a beach; split into two 3 s takes with a PLACE line it worked. If something must be gone by the end (the spear), say the image shows only the first moment.
- **Send whole seconds, counted in frames** (3 s = 72). A 71-frame source was refused as "invalid argument", at no charge.
- **Flow files the result as version 2 of the upload**, so a download can hand back the upload. Compare it with the source, and read the page before assuming a take is paid.
- **Shift a score only by whole bars** and move the picture a few frames to meet the hit.

## Son Thuy plain Omni: one still, one action, one 10 s take (2026-12-26)
Five takes, 150 credits, in `productions/son-thuy/g-omni-test/`. Judged from frames; not watched at speed or heard.
- **Write "in the same instant" for cause and effect.** When the effect had its own time slot, the stone cracked half a second after the punch. In one sentence with the contact, the water splashed 1 frame after touching and the slab rose on the same frame as the foot landed.
- **Give the action something that keeps growing.** The clash was over at 3 s and both men then stood frozen for almost 4 s. The rising slab, then its falling stones, kept the next shot alive to about 7 s; the rising flood lasted to 9 s.
- **Ask for both arms and hands in view, "never behind their backs".** Without it the attacker's free arm slid behind his body for 5 s.
- **Name limbs by the side of the picture** ("the foot nearer the middle"), not left or right. The model mixes those up.
- **The model does what the words say.** "Pours in through the doorway" gave a waterfall out of the door. Name the water's colour and say it hides what is under it, or it is drawn as clear glass.
- **A push-back was asked for and did not happen.** Bodies lean and step when that is the main action, not when it is a side effect.
- **A new shot can start on the last frame of a good take.** Use the 720p original, not an upscale; pick a last frame with calm, complete bodies; drop frame 0 of the new take. The step over the join was 3.3 grey levels, the camera moved 0.1 px and no colour shifted more than 2.2 levels.
- **Shapes redraw late in a take.** At 8.9 s a new gable grew out of the roof and the flood began to sink. Plan to use about the first 6 to 8 s.
- **Impacts still lack weight.** Blind reviewers gave weight 2 of 5 for both fighter clips and would not keep any clip untrimmed. Cut the waiting out in the edit and put the reaction in its own shot.
