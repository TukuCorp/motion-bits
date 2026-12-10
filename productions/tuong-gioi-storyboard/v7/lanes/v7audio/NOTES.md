# v7audio (S5) notes — 22 s pilot soundtrack + blind A/B kit

Date: 2026-12-10. Brief: `productions/tuong-gioi-storyboard/v7/briefs/v7audio.md`.
Outcome: **ok via the brief's documented fallback** — all deliverables produced and
measured; Flow Music generation was blocked by a login gate (below), so the bed is
the fallback excerpt the brief names. Voiceover OFF. Zero Flow video credits spent.
Zero local installs. Helium tab closed (final tab list empty).

## Flow Music attempt (one short Helium step, own tab)

- Opened one own Helium tab (browser `helium`, group `v7audio-flowmusic`) at
  `https://www.flowmusic.app/` (HTTP 200).
- Pricing/terms screenshot: `flowmusic_terms.png` in this folder — stitched from
  `/pricing` viewport captures (`flowmusic_terms_pricing.png`, `flowmusic_terms_faq.png`
  kept alongside). Free plan shown as “Current plan”, $0/month, daily top-up
  credits, 2 concurrent generations, downloads MP3/WAV/M4A; FAQ terms wording
  captured verbatim in `CREDITS_AUDIO.md`.
- The brief prompt was filled into the chat box and Send was enabled, but sending
  raised the login gate: heading “Get free studio access”, button “Continue with
  Google” (screenshot `flowmusic_login_gate.png`; homepage shows Log in / Sign up,
  i.e. no logged-in session on this account). Per the brief (“stop immediately if
  login/2FA/captcha appears”, “never sign in”), generation stopped there — no
  sign-in, no account switch, no 2FA/captcha interaction. The Helium tab was then
  closed immediately (`tabs list` returned empty). `raw/` therefore holds no Flow
  downloads.

### Fallback invoked (brief Task 1 fallback clause)

Bed = one continuous excerpt from `_mb/v6audio/Yearning - Nat Keefe.mp3`.

Window picked by 1 s RMS analysis of both fallback candidates
(`analyze_beds.py`):

- Yearning windows starting at 0–2 s score highest only because the track opens
  with ~3 s of silence followed by an abrupt entry — rejected (dead air, not an arc).
- Best usable Yearning window: **142.0–164.0 s** — 1 s RMS means: quiet segment
  (rel. 0–8 s) −20.0 dBFS, swell (8–16 s) −17.9 dBFS, drive (16–22 s) −13.6 dBFS,
  last second −16.4 dBFS (cleaner resolve). One continuous excerpt, no splices.
- Samurai Showdown rejected as bed: `score-v6.wav` already derives from it, so a
  Samurai bed would make the blind A/B comparison bed-identical. Its best arc
  window (19 s: −20.2 / −15.4 / −11.7 dBFS) is recorded in `analyze_beds.py` output
  for the record.

Pre-dip audit copy of the chosen excerpt: `bed-excerpt.wav`.

## Mix (`mix_pilot.py`, re-run: `python -X utf8 mix_pilot.py`)

- Bed: 0.3 s raised-cosine fade-in, 0.8 s fade-out; smooth **−24 dB dip across
  7.55–8.05 s** on the bed only (cosine ramps 0.15 s inside the window), the
  act-break breath between v7_03 and v7_05. Verified on the final pilot:
  RMS 7.0–7.55 s = −22.1 dBFS vs dip centre 7.7–7.9 s = −48.8 dBFS.
- Hits (each excerpt lightly processed first: pitch −0.5 semitone, 80 Hz
  high-pass, short room echo 90/190 ms; peak-normalised to the target shown,
  onset-aligned placement following `build_score.py` excerpt choices):

  | pilot t | sound | processed peak |
  |---|---|---|
  | 0.4 s | chuong-chua bell (onset from 15 s search) | 0.35 |
  | 1.2 s | dan-bau phrase (from 4 s), low under bed | 0.28 |
  | 2.2 s | plate shatter accent | 0.30 |
  | 8.3 s | trong-dong drum hit + sao-truc flute (from 16 s) | 0.55 / 0.30 |
  | 13.2 s | cong-chieng gong (onset from 6 s) | 0.50 |
  | 16.0 s | trong-cai drums (from 12 s) | 0.55 |
  | 18.2 s | chain whip-crack (onset from 0.5 s) | 0.45 |
  | 21.0 s | cinematic boom sting | 0.60 |

- Master: two-pass `ffmpeg loudnorm=I=-14:TP=-2.0:LRA=11` → 48 kHz stereo PCM16.
  Raw mix peak before loudnorm 0.95 (pre-scaled from 1.13).

## Comparator + blind kit

- `score-v6-22s.wav`: one continuous 32.0–54.0 s excerpt of
  `runs/score/score-v6.wav`, 0.3 s fade-in + 0.8 s fade-out, identical two-pass
  loudnorm settings (source touched read-only).
- `[score-v7-pilot.wav, score-v6-22s.wav]` was shuffled with a logged integer
  seed (seed record lives only in `ab_key.json`) and written as `ab-1.wav` /
  `ab-2.wav`. **The mapping is intentionally not stated anywhere in this file.**
- `ab-1.mp4` / `ab-2.mp4`: muxed over a silent pilot picture assembled in this
  folder (`pilot-picture-silent.mp4`) from the accepted v7flow takes
  (v7_03 full 8 s incl. 0.07 s freeze-pad, v7_05 same, v7_06 trimmed 0–6 s),
  1280×720, AAC 48 kHz stereo; each 22.000 s (ffprobe-verified, frames at
  10 s / 19 s visually checked).
- `ab_key.json` verified structurally: keys `seed`, `ab-1`, `ab-2`; seed is an
  integer; the two values are exactly the two source filenames (checked by
  `verify_ab.py` without printing the mapping).

## Measurements (exact, final files)

ffprobe (all three WAVs): `pcm_s16le, 48000 Hz, 2 channels, duration 22.000000 s`.

| file | loudnorm integrated | loudnorm TP | loudnorm LRA | ebur128 summary I | ebur128 peak |
|---|---|---|---|---|---|
| score-v7-pilot.wav | −13.99 LUFS | −1.95 dBTP | 7.6 | −13.8 LUFS | −2.0 dBFS |
| ab-1.wav | −13.99 LUFS | −1.95 dBTP | 7.6 | −13.8 LUFS | −2.0 dBFS |
| ab-2.wav | −14.16 LUFS | −2.0 dBTP | 4.6 | −14.0 LUFS | −2.0 dBFS |

All inside the Done-when gates: 22.000 ± 0.05 s, 48 kHz stereo, −14 ± 1 LUFS,
TP ≤ −1.0 dBTP. (Full JSON: `measurements.json`; reproduction:
`measure_final.py` / `verify_ab.py`.)

## Files in this lane

`score-v7-pilot.wav`, `score-v6-22s.wav`, `ab-1.wav`, `ab-2.wav`, `ab-1.mp4`,
`ab-2.mp4`, `pilot-picture-silent.mp4`, `ab_key.json`, `CREDITS_AUDIO.md`,
`flowmusic_terms.png` (+ pricing/faq/home/login-gate captures), `mix_pilot.py`,
`analyze_beds.py`, `inspect_hits.py`, `gen_credits.py`, `measure_final.py`,
`verify_ab.py`, `stitch_terms.py`, `bed-excerpt.wav`, `measurements.json`,
raw intermediates `score-v7-raw.wav` / `score-v6-raw.wav`, `raw/` (empty —
no Flow download), frame checks `check_frame10.png` / `check_frame19.png`.

Constraints respected: writes only under `v7/lanes/v7audio/`; `score-v6.wav` and
`_mb/sb-audio/` untouched; nothing committed; Helium tab closed.
