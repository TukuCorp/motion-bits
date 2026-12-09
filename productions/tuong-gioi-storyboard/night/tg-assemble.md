# tg-assemble report — P4 assembly of the 60 s ink teaser

Date: 2026-12-09 (ICT). Lane: tg-assemble (re-run). Status: **ok** — b12
re-rendered clean, spine title rebuilt over the plate, full film rendered
and every Task-4 check passes by command (evidence below).

> Re-run note: an earlier assembly pass (01:15 ICT) produced a v4 whose b12
> keyframes still carried the rejected grey brush smudge and whose title card
> faded out at 59.45 s. This pass replaces the b12 shot (mp4 + k1..k5 + md),
> rebuilds the title overlay (write-on 55.05–56.5 s, held to 60.0 s), and
> re-renders/re-normalises the film. The subtitle scrim/outline fix from
> `night/tg-subfix.md` is kept as-is.

## 1. b12 fix (55–60 s, title beat)

Judge fail: the in-shot brush title write-on was an unreadable grey smudge
(old b12_k2/k3) that vanished by k4/k5. Fixed by removing text from the shot
entirely and putting the title in the spine.

- **Shot:** `runs/ink/shots/b12.mp4` + `b12_k1.png` … `b12_k5.png` +
  `b12.md` re-rendered 09:02–09:07 from `panels/ink/b12.png` intact
  (`"intact_panel": true`, `"panel_depth": 0.0`, `"layers": []`), slow
  push-in zoom 1.02 → 1.12, centre (0.50,0.50) → (0.46,0.46) (both ends
  inside the clamp), two drifting mist strata (y 0.73 / 0.88, ±200/−180 px),
  35 ink motes, soft teal bloom on the panel's own sprout, vignette 0.16.
  **No text, no brush-sweep FX** — the old `_tmp/tgink-s05/b12_cover.png`
  panel path and the `intact_fx.brush_sweep` block are gone from the config.
- **Self-score (art / camera / fx / style / story): 5 / 4 / 4 / 4 / 4**
  (table and reasoning in `runs/ink/shots/b12.md`).
- Render command (from the SB root), 1 render, ~5 min:

  ```
  python -X utf8 runs/ink/tools/build_shot.py --config runs/ink/shots/b12.config.json --out runs/ink/shots/b12.mp4 --keyframes runs/ink/shots --keyframe-prefix b12
  ```

- `ffprobe` b12.mp4: h264 1920×1080 30/1 yuv420p, nb_frames 150,
  duration **5.000000 s**, 6,963,798 bytes.
- Keyframes k1 and k5 opened full-size plus a k1–k5 strip: panel intact, no
  halos/warping/streaks, no text or grey smudge anywhere, mist strata move
  between frames, sprout bloom sits on the panel accent, upper-left sky clean.

### Spine title overlay (`runs/ink/build_spine.py` → `index.html`)

- Transparent card over the b12 shot (no black fill), left block at
  `left: 8.5%; top: 24%`: a 3 px teal rule, then **TƯỞNG GIỚI** in Playball
  132 px at `#101314` (dark ink) with a pale halo, then **ĐỨA CON TRỞ VỀ**
  in Semibold Segoe UI 46 px, letter-spaced, `#0b6857` teal.
- Diacritics: Playball's cmap contains the precomposed glyphs (Ư U+01AF,
  Ở U+1EDE, Ứ U+1EE8, Ề U+1EC0, Đ U+0110 — checked with fontTools), so the
  marks are the font's own, not synthesised.
- Write-on: rule draws 55.0–55.55 s, main title wipes on via `clip-path`
  55.05–56.40 s, sub line 55.45–56.50 s — complete in the first ~1.5 s.
  Both text boxes are `width: max-content`, so the wipe travels the text
  width (the first attempt wiped a 70 %-wide block and read as a fade).
- **Held to 60 s**: no fade-out tween; the 59.95 s frame of the final file is
  the full title (checked). This differs from the earlier v4, which faded at
  59.45 s.
- Legibility checked at 58 s in the spine snapshot
  (`runs/ink/.hyperframes/artifacts/snapshots/94dc6878-b591-4438-aa09-fc6ca91de7a4/frame-04-at-58s.png`)
  and again in the encoded final (`runs/_tmp/assemble/verify/f58.png`):
  crisp dark text on pale mist, high contrast, `TƯỞNG GIỚI` / `ĐỨA CON TRỞ VỀ`
  both read at full size, and a 100 % crop confirms the Ư/Ở/Ứ/Ở/Ề marks.
  Nothing is drawn before 55.0 s (54.9 s snapshot still shows b11).

## 2. b09a / b09b gate

Both beats landed from lane tgink-s03b before assembly; no fallback was
needed. Verified programmatically by the poll script
`runs/_tmp/assemble/wait_b09.py` (5-min interval, 00:41 ICT cutoff, 04:30
deadline), which exits 0 when ready:

```
2026-12-09T09:44:15+07:00 check b09a.mp4=True b09b.mp4=True tsv_rows=ink-b09a,ink-b09b ready=True
2026-12-09T09:44:15+07:00 READY
exit=0
```

`tgink-s03.tsv` rows: `ink-b09a` 2026-12-09T00:46+07:00, `ink-b09b`
2026-12-09T00:50+07:00 — both after the cutoff. Both mp4s probe to 4.000 s.
Their frames appear correctly at 35.0 s / 39.0 s in the contact sheet.

**Fallback beats: none.** All 14 slots are real shot videos; no still
fallbacks remain in the spine (`build_spine.py` prints all 14 video ids).

## 3. Full-film render

- Spine regenerated (09:20):

  ```
  python -X utf8 runs/ink/build_spine.py
  → wrote index.html slots=14 subs=8 (videos: b01, b02, b03, b04, b05, b06, b07, b08, b09a, b09b, b09c, b10, b11, b12)
  ```

- HyperFrames check (from `runs/ink/`):
  `node ".../skills/hyperframes/scripts/plugin-cli.mjs" check --json`
  → `"ok": true`, lint 0 errors / **2 known warnings** (single-file timeline
  density, nested title block — the same two accepted all night), runtime /
  layout / motion / contrast / craft / audio all ok.
- Render command (from `runs/ink/`, one render at a time):

  ```
  node "C:/Users/tukum/Downloads/motion-bits/.opencode/skills/hyperframes/scripts/plugin-cli.mjs" render --quality looks -o tuong-gioi-ink-v4_raw.mp4
  ```

  → `tuong-gioi-ink-v4_raw.mp4`, **162.8 MB, 1m 0.0s, 1800 frames,
  rendered in 22m 19.5s**; the render's delivery-ceiling pass reported
  "Audio lowered 1.2 dB across the whole mix" (same HyperFrames behaviour as
  the earlier v4).
- Loudness re-normalised on the mux (`runs/_tmp/assemble/mux_final.py`):
  fresh pass-1 measurement `input_i −15.68, input_tp −2.37, input_lra 19.70,
  input_thresh −27.40, offset 0.87`; pass 2
  `loudnorm I=-14 TP=-1.5 LRA=11 linear=false` + `alimiter=limit=0.871`
  ceiling, `-t 60`, video stream-copied, audio AAC 192k 48 kHz stereo,
  written straight to `runs/ink/tuong-gioi-ink-v4.mp4`
  (**170,716,223 bytes**).

## 4. Checks (by command, on the final file)

```
$ ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,channels,sample_rate -show_entries format=duration,size -of default=noprint_wrappers=1 runs/ink/tuong-gioi-ink-v4.mp4
codec_name=h264
width=1920
height=1080
pix_fmt=yuv420p
r_frame_rate=30/1
codec_name=aac
sample_rate=48000
channels=2
duration=60.000000
size=170716223
```

→ duration **60.000000 s** (60.0 ± 0.1 ✓), H.264 1920×1080 30 fps yuv420p,
AAC 48 kHz stereo ✓.

```
$ ffmpeg -hide_banner -i runs/ink/tuong-gioi-ink-v4.mp4 -map 0:a -af ebur128=peak=true -f null -
Summary:
  Integrated loudness:  I: -14.0 LUFS   (threshold -25.3)
  Loudness range:       LRA 15.2 LU
  True peak:            Peak: -1.3 dBFS
```

→ **−14.0 LUFS** (−14 ± 1 ✓), true peak **−1.3 dBTP** (≤ −1 ✓).

```
$ ffmpeg -hide_banner -i runs/ink/tuong-gioi-ink-v4.mp4 -map 0:v -vf blackdetect=d=0.1:pix_th=0.10 -f null -
black_start:4 black_end:4.3 black_duration:0.3
```

→ exactly one black segment, the intended **4.0–4.3 s** cut ✓
(frame at 4.15 s opened: pure black).

Contact sheet: **`runs/ink/contact.png`** — 2560×1576, 14 tiles (b01 2.0 s
… b12 57.5 s) with beat-id + time labels, regenerated from the final file by
`runs/_tmp/assemble/contact.py`. Opened and inspected: tiles in beat order,
subs burned in on b01/b02/b04/b05/b06/b08/b10/b11, **none on b03/b07 or
anywhere in 33–45 s (b09a/b09b/b09c) and none in 55–60 s**, b12 shows the
crisp title over the banyan/shell plate.

Final-file spot frames opened: `f415` (pure black), `f554` (title wiping on
over the plate), `f58` (title held, legible), `f5995` (title still full at
the last frame). Frames at 2.0 / 39.0 / 57.5 s (b01 sub, b09b no sub, b12
title) were read from the contact sheet tiles, which are cut from this same
final file.

## Known issues / deviations

1. **Subtitle scrim stays.** The per-cue bottom gradient scrim + 1.5 px dark
   outline from `night/tg-subfix.md` is kept; the brief's "no box" line is
   superseded by the judge's legibility fix. Cue wording/timing untouched.
2. **Cut-to-black at 4.0–4.3 s** is the spine's 0.3 s black overlay (from
   the earlier pass), matching the score's silence gate; no beat timing
   changed. blackdetect therefore lists exactly that segment.
3. **Playball script marks** are the font's real Vietnamese glyphs, but the
   hỏi/horn marks on `TƯỞNG` are decorative and small — legible at full size
   (100 % crop checked), less so at thumbnail scale. The sub line is a
   non-script face and fully unambiguous.
4. **v5 shot variants not used.** `runs/ink/shots/b03.v5.mp4` and
   `b07.v5.mp4` (a separate motion-gate lane) exist on disk but are outside
   this brief's scope; the spine uses the canonical `<beat>.mp4` files.
5. `runs/ink/tuong-gioi-ink-v4_raw.mp4` (162.8 MB, un-normalised) is kept
   next to the final file; delete freely.

## Done when

`tuong-gioi-ink-v4.mp4` (170,716,223 B) and `contact.png` exist and every
Task-4 check above passes by command, re-checked immediately before the
report-back send. No fallback beats were needed.

## Report-back

The brief's mandatory send to `t1ck` was attempted as the final action and
failed with `{"error":{"kind":"finished","message":"t1ck has finished"}}` —
that terminal had already closed. The same message was sent to `t1d6`
(motion-bits orchestrator, live) instead.

