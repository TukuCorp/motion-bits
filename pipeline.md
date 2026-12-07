# Pipeline: papercraft folklore short

Reverse-engineered from @xikhar's "Paper Odyssey" (59.7 s, 1080p60, 11 shots, music only, no narration). Evidence: `teardown/shots.md`, `source/post.md`.

## What the author used (his words in the post and replies)
- "Opus 5.5 + three.js + papercraft + fal"; "couple of hours".
- fal for "Storyboarding concept art, reference papercraft images, audio generation".
- Check "the reference images and concepts ... before you let the agent code and animate them in papercraft."

## Structure to copy
~11 shots in story order, one set piece per episode, 2.5-17 s each. Two camera signatures: a fly-through past foreground paper layers, and a push-in on a set piece. Ends on a pull-back to a title sign. Continuous music bed at about -21 LUFS, with short gaps on the big beats.

## Our free/local route

| Step | Source video | Ours |
|---|---|---|
| Beat sheet | storyboard | `productions/<slug>/beats.md`: 10-12 episodes, one set piece each |
| Concept refs | fal image gen (paid) | No local image model here (no ComfyUI or Ollama image model). Default: papercraft's built-in gallery and palettes as the look target, no image gen. Optional: a free-tier image model, following `references/image-gen.md` |
| Scenes + camera | Opus + papercraft skill, three.js | papercraft skill, three.js, one scene module per beat, coded camera path |
| Capture | not stated | papercraft `capture.py` → MP4 per shot, 1920x1080 at 60 fps |
| Music/SFX | fal audio (claimed) | papercraft `paper-music.js` (felt piano) + `paper-sound.js` foley, offline WAV export |
| Edit | not stated | HyperFrames or ffmpeg concat + audio mux; check with ffprobe and keyframes |

## Gates
1. Beat sheet approved by the user.
2. Shot 1 renders and passes a look check against the source frames, before building the rest.
3. Full cut: duration, loudness and keyframe screenshots.
