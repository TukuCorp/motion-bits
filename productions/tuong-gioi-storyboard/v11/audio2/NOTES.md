# v11music2 — v8-style B→C→B instrumental score, NO sung vocal (Flow Music, 0 cr)

Outcome: ok — `music-90.wav` is a clean instrumental-only B→C→B bed (no sung lullaby, no words, no SFX inside); `grid.json` + separate `stem-sfx-90.wav` (29 major-cut placements) delivered for v11asm.
Credits: 0 cr — Flow Music free generations only (A/B preference screen: “No credits used”); no sign-in/switch/2FA/captcha, no cost shown; ONE Helium tab for generation (closed after downloads) + one short verify tab for the upload (closed).
Pick: cand4b @0 s — best ebur128 arc score (0.787), only raw-80 BPM candidate (80.4 → conform ×0.99502), natural intro, plateau peak includes 63 s, natural fall into the 79.5 s eye cut. Cand3 tests rejected (see below).
Master: 90.000000 s, loudnorm −13.96 LUFS / TP −2.75 dBTP (ebur128 −13.8 LUFS); dip centre 62.55–62.95 s −34.5 dBFS; silence gap 79.7–82.9 s −240 dBFS (digital zero); B reprise 83–90 s corr 0.985 vs film 0–7 s.
Files: `music-90.wav`, `grid.json`, `stem-sfx-90.wav`, `stem-bed-90.wav` (bonus pre-master bed), `music-90-review.mp4` (uploaded TG review, verified last album item “12 Dec 2026, 02:43:27”).
Defects: in the clean bed the 60–65 s block ties the plateau peak within 0.5 dB (biggest-hit perception at 63.0 s is carried by the dip→resume + stem hit stack in assembly); B timbre/warmth not ear-verified (no listening path — review MP4 is the listen check); 83–90 s is a disclosed same-track opening-phrase reprise; review-MP4 AAC TP −1.71 dBTP (WAV −2.75 OK — asm must re-check after final mux).

## Flow Music (free check)

- Own Helium tab at `https://www.flowmusic.app/` (browser `helium`, group `v11music2`), new session `c24d40d5-56bc-41ae-a9cc-bd077bc92539`. Page showed the signed-in session (`<music-account>`, PLUS) with Compose panel. **No sign-in, account switch, 2FA or captcha was performed**; no login wall appeared.
- **Instrumental switch ON** (`aria-checked=true` verified before every Generate), **Advanced BPM field = 80** (Length left Auto), Sound description = prompt below (947 chars, read back intact before Generate). Generate clicked 4 times; **no paid cost, pricing or credit dialog was shown at any step**. The cand4 generation produced two takes and an A/B preference screen stating **“No credits used”** (dismissed via No Preference → Skip feedback; both takes kept as cand4a/cand4b). Zero Flow video credits.
- WAV (48 kHz stereo PCM16 + embedded cover) downloaded per take via More options → Download → WAV (browser download to `~/Downloads`, moved immediately into `raw/`). Generation tab closed when downloads finished (tab list empty); a second short tab was opened later only to verify the TG-review upload, then closed.

Source wording reused from v8 (`prod/audio/NOTES.md` B “Hành trình” / C “Sử thi”, arc form from `lanes/v8bcb/NOTES.md`). Arc prompt actually entered (same for all 4 generations):

> "Instrumental only, no vocals with words except wordless choir ahhs in the middle section only. Vietnamese film score, at least 90 seconds, 80 BPM, one continuous track in three parts: 1) opens tender, medium intensity - Dan tranh zither ostinato and trong com rice drum, steady building pulse, sao truc flute carrying a gentle lullaby melody as an instrumental motif only, ink-wash mood; 2) grows through the middle to high intensity epic - Trong dong bronze drums and taiko-style war drums, low strings, wordless choir ahhs, cong chieng gongs, majestic heroic climax swell, short silence then biggest hit at about 1:03; 3) after the climax the music cuts out suddenly to near silence at about 1:19, then settles back at about 1:23 to the opening Dan tranh and sao truc theme alone, warm resolve for a verse card ending, choir and war drums gone. No singing, no lullaby voice, no lyrics, no rap, no trap beat, no pop singing, no modern synth lead."

Titles used in Flow: `TG v11music2 cand1` … `cand4` (cand4 generation = two takes cand4a/cand4b).

## Candidates and pick (`analyze_candidates.py`, `refine_windows.py`)

Measured per candidate: ebur128 short-term (S) median per 5 s (primary), RMS 5 s twin-check, BPM by windowed onset-autocorr median (raw + octave-folded). Every 90 s window (5 s step) scored against the 16-block target for film 0–80 s `[0.25, 0.30, 0.38, 0.48, 0.58, 0.65, 0.72, 0.80, 0.85, 0.90, 0.93, 0.96, 1.00, 0.97, 0.90, 0.72]` (blocks 16–17 sit after the imposed 79.5 s cut, handled in the mix). Composite = corr − normalised RMSE.

| cand | Flow song id | dur s | BPM raw / folded | best ebur16 window | best RMS16 | verdict |
|---|---|---|---|---|---|---|
| cand1 | `28993523-2644-4e69-93ef-2c6cef6c1084` | 119.979 | 160.7 / 80.3 | @5 s: 0.643, peak film 70 s | @5 s: 0.778 | good shape but mid-entry; folded BPM |
| cand2 | `30adcd7b-4b71-437b-8791-a4e71a3a77e3` | 175.797 | 160.7 / 80.3 | @0 s: 0.637, peak film 55 s | @0 s: 0.709 | peak early; second build at source 105 s+ |
| cand3 | `446c0104-ab77-4827-8314-67ce28b705c2` | 105.291 | 160.7 / 80.3 | @15 s: 0.770 / @0 s: 0.728 | @10 s: 0.799 | widest range (17–18 dB) — runner-up, test-mixed below |
| cand4a | `7cdfb871-f8a0-4172-be86-632ceffd828a` | 109.483 | 160.7 / 80.3 | @5 s: 0.645 | @5 s: 0.744 | flat (range 7–9 dB) |
| **cand4b (picked)** | `1a3931c1-f4fb-4008-b955-1a1cd1a02af6` | **101.760** | **80.4 / 80.4** | **@0 s: 0.787, peak plateau film 50–70 s** | @0 s: 0.709 | **wins the brief's ebur128 criterion** |

Pick: **cand4b @0.000 s** — highest ebur128 composite, natural track intro (no splice), only candidate whose raw autocorr BPM is 80.4 (all others read double-time 160.7, folded 80.3), EBUR S maxima of blocks 9–14 all within 0.4 dB (the 63 s hit sits on the plateau: block 12 max −13.1 vs plateau max −12.9), and a natural fall at film 70–80 s (source RMS −16.4/−18.5) into the eye cut. Source ebur S medians (film blocks): −20.5, −20.9, −19.7, −17.0, −17.4, −14.9, −14.4, −14.5, −14.8, −14.3, −13.3, −13.5, −13.5, −13.7, −13.9, −18.0.

Cand3 test mixes (same chain, kept only as JSON logs `measurements-cand3at*.json`): @0 s gave an inaudible opening (S medians −36…−30 LUFS for 0–25 s; reprise included the track's 3 s silence intro). @10 s put the peak exactly at film 60–65 s (S median −11.4) but the opening sat ~20 dB below climax (−32 LUFS); an opening-boost ride (+7 dB shelf) made the opening audible (−14.9) yet broke the arc shape (early loud block at 15–20 s −11.0, dip at 30–35 s −16.8). Rejected in favour of cand4b's natural shape; cand3 WAVs remain in `raw/` if a re-pick is wanted.

Honesty note (as in v8bcb/v11music): this lane has no listening path, so timbre judgements (“B melody audible”, “warm”, wordless-choir-only) are by prompt + measurement only — the review MP4 upload is the human listen check. B-at-end is guaranteed by construction (same-track opening-phrase reprise, corr proof below), not ear-verified.

## Mix (`mix_v11music2.py`; helpers from copied `mix_v8.py`; re-run `python -X utf8 mix_v11music2.py` then `measure_v11music2.py`)

- Bed: cand4b @0 s, tempo-conformed 80.4 → 80.0 BPM (atempo ×0.99502; `grid.json` declares the conformed 80.0 grid, offset 0). One continuous source window covers film 0–79.5 s.
- Gain ride (expansive, widening survived loudnorm dynamics — first gentle-ride mix measured only ~3 dB median range): −3.5 dB shelf 0–13 s → −2 dB at 20 s → −0.5 dB at 35 s → +1 dB at 49–55 s → +2.5 dB at 63 s → +2 dB at 68 s → 0 dB at 75 s → cut.
- **Dip (brief timing, overrides beats-v11 sfx at 64.5/65.25): −24 dB, 62.50–63.00 s** (0.5 s silence right before b11 at 63.0 s, ramps 0.12 s). Bed resumes at full ride shelf at 63.0.
- **Cut: bed forced to digital silence 79.50–83.00 s** (b12 eye opening = beat start 75.0 + suckback sfx t 4.5; short fade into the cut). The SFX stem carries this gap in assembly (drone layer + suckback @79.5 + boom @80.25).
- **B return 83–90 s: reprise of the opening 7 s phrase of the same conformed track** (source 0–7 s, gain matched to the −3.5 dB opening shelf ×0.95, 0.4 s fade-in / 1.0 s fade-out). Disclosed splice after a 3.5 s silence; same reprise device as v11music's b13 lullaby.
- Pre-master peak guard 0.95 (raw peak 1.056 → scaled). Master: two-pass loudnorm TP ceiling −2.8 dBTP, target I iterated −14.43 → lands measured −13.96 LUFS.
- `music-90.wav` contains **bed only** (clean). `stem-bed-90.wav` is the same bed pre-master, for assembly flexibility.

## SFX stem (`stem-sfx-90.wav`, separate — never mixed into `music-90.wav`)

29 placements at major cuts from the licensed pack `V/audio/sfx/` (`LICENSES.tsv` there; CC BY: gong/horn/stomp/clap sources credited in that file — this stem uses horn ← gong CC BY kevp888, stomp ← trống cái CC BY kevp888; all other sources CC0; full table in `mix-results.json`):

8.25 plate · 16.0 horn · 20.0 whoosh + 20.3 coins · 22.25 hit · 24.0 stomp · 26.25 hit + 26.8 chain + 27.0 boom · 31.25 riser · 37.25 horn+hit · 45.25 boom · 47.5 whoosh · 49.0 riser · 50.5/52.75 thunder · 55.0 riser · 57.25 thunder + 58.0 hit · 60.85 suckback (2.15 s swell ending 63.0) · **63.0 biggest-hit stack hit 0.62 + thunder 0.55 + boom 0.50** · 71.0 hit · 76.5 riser + 78.0 hit · 79.5 suckback (eye cut) + 80.25 boom. Plus the pack drone layer (gain 0.08, 0.12 across the 79.5–83 gap, 0.05 under the B return). All cue times = beats-v11.json `start + sfx.t` except the b11 stack/suckback, moved to the brief's 63.0 s. Stem proof: 1 s RMS at 63.0–64.0 s −9.6 dBFS vs 61–62 s −25.0; eye gap 79.7–82.9 s −18.8 dBFS (drone/SFX carry).

## Measurements (exact, final files; `measurements.json`)

`music-90.wav`: `pcm_s16le, 48000 Hz, 2 channels, duration 90.000000 s` (17,280,078 B).

| measure | value | gate |
|---|---|---|
| loudnorm I | −13.96 LUFS | −14 ✓ |
| loudnorm TP | −2.75 dBTP | ≤ −2.5 ✓ |
| loudnorm LRA | 9.2 LU | — |
| ebur128 I / LRA / TP | −13.8 LUFS / 8.5 LU / −2.7 dBFS | −14 ✓ (rounding) |

Final per-5 s loudness (ebur128 S median / S max / RMS dBFS):

| window | 0–5 | 5–10 | 10–15 | 15–20 | 20–25 | 25–30 | 30–35 | 35–40 | 40–45 | 45–50 | 50–55 | 55–60 | 60–65 | 65–70 | 70–75 | 75–80 | 80–85 | 85–90 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S median | −15.8 | −15.9 | −15.1 | −13.2 | −13.7 | −12.3 | −12.6 | −12.6 | −13.1 | −13.0 | −12.5 | −12.7 | −12.9 | −13.3 | −13.9 | −19.5 | −25.2 | −21.8 |
| S max | −15.3 | −15.6 | −12.4 | −12.4 | −13.0 | −11.9 | −12.3 | −12.1 | −12.8 | −12.6 | −12.2 | −12.2 | −12.4 | −13.0 | −13.3 | −17.9 | −21.0 | −20.7 |
| RMS | −15.9 | −15.5 | −13.7 | −13.5 | −13.7 | −12.8 | −12.7 | −13.0 | −13.2 | −13.0 | −12.5 | −12.9 | −13.4 | −13.1 | −16.8 | −20.8 | −24.9 | −21.6 |

Arc read: tender low opening (0–13 s ≈3.4 dB below plateau medians) → rising (13–35 s) → C plateau sustained 35–70 s including the 63 s hit block (within 0.5 dB of plateau max — see defects) → source fall 70–80 s → imposed silence 79.5–83 s → quiet warm B reprise 83–90 s.

Proofs (final WAV): dip — before 61.0–62.3 s −13.1 dBFS, centre 62.55–62.95 s **−34.5**, after 63.15–64.5 s −12.9. Cut gap — before 78.0–79.3 s −20.3, gap 79.7–82.9 s **−240.0 (digital silence)**, return 83.2–86 s −21.3. Reprise: mono corr(film 83–90 s, film 0–7 s) = **0.985**.

Review MP4: `music-90-review.mp4` — h264 1920×1080 still (`V/design/style_anchor_B.png`) + AAC master, 90.000000 s, 8,646,683 B (<50 MB); AAC audio measures −14.02 LUFS / TP −1.71 dBTP (AAC overshoot — flag for v11asm final mux; WAV gate itself passes). Upload to TG review verified by direct album scroll: “Video – Landscape – 12 Dec 2026, 02:43:27” (file mtime) is the last item in album AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK; the upload script's final label check false-negatived on album-list virtualization (its “One item added to album” step had already succeeded — same known issue as v11music).

## Files

- `V/audio2/music-90.wav` (clean master), `music-90-review.mp4`, `grid.json` (80.0 BPM, downbeats, act turns incl. dip 62.5 / hit 63.0 / cut 79.5 / return 83.0, stem hit times)
- `V/audio2/stem-sfx-90.wav`, `stem-bed-90.wav`, `raw-mix-90.wav` (pre-master bed)
- `V/audio2/raw/` — cand1, cand2, cand3, cand4a, cand4b (Flow WAVs, untrimmed)
- Scripts: `mix_v8.py` + `measure_final.py` (copied bases from v8 lanes/v8audio, as briefed), `analyze_candidates.py`, `refine_windows.py`, `mix_v11music2.py`, `measure_v11music2.py`; JSON: `candidates.json`, `windows_refine.json`, `mix-results.json`, `measurements.json` (+ cand3 test logs `measurements-cand3at*.json` etc.)

Writes stayed under `V/audio2/` (+ `activeContext.md` task section). Nothing committed. Flow tabs closed; 0 cr.
