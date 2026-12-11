# v8bcb — ONE new Flow Music track, B→C→B arc in the composition itself

Date: 2026-12-10. Brief: `productions/tuong-gioi-storyboard/v8/prod/briefs/v8bcb.md`
(top new-track override executed; the v8audio/v7audio sections below it were reference only).
Outcome: **ok** — 4 free candidates generated in Flow Music, best 60 s window picked by
ebur128 short-term + RMS arc scoring, trimmed/mixed/loudnormed to exactly 60.000 s at
`prod/final/music-new/music-BCB.wav`. This is a newly generated track, **not** a crossfade
of the old B/C files (correlation proof below: 0.91–0.99 vs the new bed, ≈0.00 vs old B/C beds).
Voiceover OFF. Nothing committed.

Picture timing (`prod/shots-v8.json`): 0–13 s B (b01 promise, b02 altar); 13–24 s rising
(b03 Tộc Rùa, b04 coin-gate fall); 24–45 s C full (b05 ambush, b06 Cuội, b07 cave fight,
b08 Sơn–Thủy); 45–53 s C peaks at the seal then falls away (b09, tear at 50 s);
53–60 s B theme returns on the poster (b10, title write-on 53.4 s).

## Flow Music (free check)

- Own Helium tab at `https://www.flowmusic.app/` (browser id `helium`); the page showed the
  signed-in session (`<music-account>`, PLUS) with a Compose panel. **No sign-in, account switch,
  2FA or captcha was performed**; no login wall appeared.
- **Instrumental mode ON** (switch verified `aria-checked=true` before every Generate),
  Sound description = the arc prompt below. Generate was clicked 4 times; **no paid cost,
  pricing or credit dialog was shown at any step** (the sidebar counter incremented
  1→2→3 across generations, i.e. generations made, not a deduction). Zero Flow video credits.
- Each generation produced one new "Untitled" track in session
  `d8f338f6-cc4f-4b8c-be2b-38002c8066e4`; WAV (48 kHz stereo PCM16, embedded cover art)
  downloaded via More options → Download → WAV and moved immediately into
  `prod/final/music-new/raw/`. My Helium tab was closed when downloads finished.

## Prompt(s)

Source wording reused from `prod/audio/NOTES.md`:

- B "Hành trình": "Instrumental only, no vocals with words. Vietnamese journey film score,
  at least 60 seconds, medium intensity. Dan tranh zither ostinato and trong com rice drum,
  steady building pulse, sao truc flute, swell at the climax then warm resolve for a poster
  ending. Adventurous, hopeful, ink-wash mood. No choir, no rap, no trap beat, no modern
  synth lead."
- C "Sử thi": "Instrumental only, no vocals with words except wordless choir ahhs.
  Vietnamese epic film score, at least 60 seconds, high intensity. Trong dong bronze drums
  and taiko-style war drums, low strings, wordless choir, cong chieng gongs, big climax
  swell then a huge final poster title slam. Majestic, heroic, ink-wash mood. No lyrics,
  no rap, no trap beat, no pop singing."

Arc prompt actually entered (same for all 4 candidates):

> "Instrumental only, no vocals with words except wordless choir ahhs in the middle section
> only. Vietnamese film score, at least 60 seconds, one continuous track in three parts:
> 1) opens medium intensity, adventurous and hopeful - Dan tranh zither ostinato and trong
> com rice drum, steady building pulse, sao truc flute, ink-wash mood; 2) gradually grows
> in the middle to high intensity epic - Trong dong bronze drums and taiko-style war drums,
> low strings, wordless choir, cong chieng gongs, majestic heroic climax swell; 3) settles
> back at the end to the opening Dan tranh zither ostinato theme, warm resolve for a poster
> ending, choir and war drums dropping away. No lyrics, no rap, no trap beat, no pop
> singing, no modern synth lead."

One generation held the whole arc (no extend/section tool was needed), so no section tools
were used. Candidates (all titled "Untitled" in Flow; distinguished by track id):

| cand | track id | duration | file (`prod/final/music-new/raw/`) |
|---|---|---|---|
| cand1 | `678fe823-58ab-4ecb-a511-c0da54934597` | 161.312 s | `cand1-678fe823.wav` |
| cand2 | `f3bf1688-09f0-4702-bdeb-6feb5f9f7b6f` | 179.968 s | `cand2-f3bf1688.wav` ← **picked** |
| cand3 | `2e7b7271-9e2f-45e9-9d79-3090f1047831` | 181.408 s | `cand3-2e7b7271.wav` |
| cand4 | `4a9eb3ce-69c5-4ede-b8f2-feec8ceef26d` | 178.539 s | `cand4-4a9eb3ce.wav` |

## Pick: cand2, trim 65.000–125.000 s

Method (`analyze_candidates.py`, `refine_windows.py`): per candidate, ebur128 short-term
(S) medians and RMS per 5 s block over the full track; every 60 s window (12 blocks, 5 s
step) scored against the target shape
`[0.25, 0.35, 0.45, 0.60, 0.80, 0.95, 1.00, 1.00, 0.95, 0.90, 0.60, 0.35]`
(low B open → rising → C-full plateau → seal peak → fall → low B return) as
composite = corr − normalised-RMSE, plus lift (mid − start) and drop (mid − end).

Best window per candidate (ebur128 composite / RMS composite):

| cand | best window | ebur composite (corr, range, lift, drop) | RMS composite | verdict |
|---|---|---|---|---|
| cand1 | @10 s / @5 s | 0.502 (0.768, 4.8 dB, +2.2, +3.6) | 0.53 | small range, weak lift |
| **cand2** | **@65 s** | **0.707 (0.891, 6.9 dB, +5.1, +4.2)** | **0.771** | **textbook low→high→low** |
| cand3 | @105 s | 0.488 (0.699, 14.4 dB, +3.6, +13.0) | 0.39 | starts loud (−15 LUFS), end is track fade-out plunge |
| cand4 | @5 s | 0.477 (0.747, 9.8 dB, +8.6, +0.4) | 0.51 | never falls away (drop ≈ 0) |

Chosen bed window loudness (cand2, source 65–125 s → film 0–60 s), ebur128 S median per 5 s:

| film window | 0–5 | 5–10 | 10–15 | 15–20 | 20–25 | 25–30 | 30–35 | 35–40 | 40–45 | 45–50 | 50–55 | 55–60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ebur S (LUFS) | −17.4 | −17.1 | −18.9 | −16.3 | −15.2 | −13.8 | −12.0 | −12.1 | −12.9 | −12.7 | −13.8 | −16.9 |
| RMS (dBFS) | −16.9 | −16.1 | −17.7 | −14.6 | −14.2 | −12.7 | −12.4 | −12.8 | −12.7 | −12.8 | −14.6 | −15.2 |

Mapping: blocks 0–2 low (B, 0–13 s) → blocks 3–4 rising (13–24 s) → blocks 5–8 high plateau
(C full, 24–45 s) → block 9 seal peak, block 10 falling (45–55 s) → block 11 low warm
(B return, 53–60 s poster). 1 s RMS around the 65.0 s entry shows no hard phrase break
(0.3 s fade-in softens it); the 125.0 s exit is faded 1.0 s.

Honesty note: the brief's "B melody audible at start and end" is an ear judgement. This
agent has no listening path in this harness, so the pick is by the specified loudness-curve
criterion (which cand2 @65 s wins on both ebur128 and RMS) plus the prompt's explicit
return-to-đàn-tranh instruction; timbre at the window edges was **not** ear-verified.

## Mix (`mix_bcb.py`, helpers from the copied `mix_v8.py`)

One continuous trim **65.000–125.000 s** of cand2, 0.3 s fade-in / 1.0 s fade-out,
bed gain 0.9. Bed-only dips exactly as before: **−18 dB at 49.55–50.00 s** (pre-tear),
**−24 dB at 52.50–53.00 s** (pre-poster). Licensed hits (pitch −0.5 st, 80 Hz HP, short room
echo, as in v8audio), intensity-adaptive like the proven fused build:

- whoosh @20.0 s (peak 0.357) + coins @20.3 s (0.221) — b04 fall, scale 0.85
- trống cái @35.0 s (0.58) + chain whip @36.5 s (0.42) — b07 fight, scale 1.0
- boom @45.0 s (0.42) + cồng chiêng gong @45.4 s (0.60) — b09 seal
- trống đồng @53.4 s (0.44) + boom @53.4 s (0.40) — b10 title write-on, scale 0.80

Master: two-pass `ffmpeg loudnorm`, TP ceiling −2.8 dBTP (first attempt at −2.5 re-measured
−2.42 dBTP and would have failed the ≤−2.5 gate), target I auto-iterated to −14.27 so the
measured integrated lands on −14. Re-run: `python -X utf8 mix_bcb.py` then
`python -X utf8 measure_bcb.py` (both in this lane).

Licences (pool `_mb/sb-audio/`, rows re-verified in its `LICENSES.tsv` files;
processed before mixing): `cong-chieng_gong-pagoda_kevp888-578506.mp3` CC BY 4.0 kevp888/Kevin
Luce; `trong-cai_asian-drums_kevp888-578508.mp3` CC BY 4.0 kevp888/Kevin Luce;
`substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3` CC0; whoosh/coins/chain/boom CC0
(Qvantor 877966/879258, TheWoodlandNomad 363089, mycompasstv 456897 — courtesy strings in
the TSV). Flow Music bed: generated instrumental take (cand2 id above); keep the
session/track ids with any publication paperwork for the chosen track.

## Measurements (exact, final file)

`prod/final/music-new/music-BCB.wav`: `pcm_s16le, 48000 Hz, 2 channels, duration 60.000000 s`
(11,520,078 bytes, MD5 `4d92e694cd9d5bfce4c913ab0ad4d078`).

| measure | value | gate |
|---|---|---|
| loudnorm I (integrated) | −14.03 LUFS | −14 ✓ |
| loudnorm TP | −2.72 dBTP | ≤ −2.5 ✓ |
| loudnorm LRA | 6.0 LU | — |
| ebur128 I / LRA | −13.9 LUFS / 5.7 LU | −14 ✓ (rounding) |
| ebur128 true peak | −2.7 dBFS | ≤ −2.5 ✓ |

Final per-5 s loudness (ebur128 S median / RMS dBFS, measured on the mastered WAV):

| window | 0–5 | 5–10 | 10–15 | 15–20 | 20–25 | 25–30 | 30–35 | 35–40 | 40–45 | 45–50 | 50–55 | 55–60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ebur S median | −14.9 | −15.4 | −16.2 | −14.4 | −13.1 | −12.8 | −11.9 | −11.8 | −14.1 | −12.5 | −16.8 | −18.2 |
| RMS dBFS | −14.7 | −14.2 | −15.0 | −12.9 | −12.7 | −12.1 | −12.6 | −12.2 | −14.1 | −12.7 | −16.7 | −17.7 |

Low→high→low preserved after mastering; 50–55 s median is pulled down by the pre-tear and
pre-poster dips (its max S is −12.8 LUFS at the 53.4 s title hits).

Dip proof (final WAV, 1 s-window RMS): primary pre-poster — before 51.5–52.35 s −15.9 dBFS,
centre 52.65–52.95 s **−40.7 dBFS**, after 53.15–54.0 s −15.3 dBFS. Secondary pre-tear —
before 48.5–49.4 s −14.1, centre 49.7–49.95 s **−32.8**, after 50.15–51.0 s −15.3.

Hit proof (1 s RMS at hit vs 2 s before): @35.0 s −10.8 vs −13.0 dBFS; @45.0 s −12.1 vs
−14.0 (gong ring 45.4–48 s reaches −10.1); @53.4 s −15.6 vs −17.9. @20.0 s whoosh sits inside
an already-rising bed (−12.6 vs −12.0 in 1 s RMS; the whoosh+coins add transient energy the
1 s RMS window mostly averages out).

New-track proof (`check_final.py`, mono correlation): film 0–13 s corr 0.993 with cand2 bed
vs 0.003 old-B / 0.003 old-C; 24–45 s corr 0.945 vs 0.005 / −0.010; 53–60 s corr 0.910 vs
−0.001 / 0.011. The master is the new generated track (hits/dips/loudnorm account for the
small decorrelation), not a crossfade of the v8audio files.

## Files

- `prod/final/music-new/music-BCB.wav` (chosen master, 60.000 s)
- `prod/final/music-new/raw/cand1-678fe823.wav`, `cand2-f3bf1688.wav` (picked bed source),
  `cand3-2e7b7271.wav`, `cand4-4a9eb3ce.wav` (Flow WAV downloads, untrimmed)
- Lane `prod/lanes/v8bcb/`: this NOTES.md, `mix_v8.py` + `measure_final.py` (copied bases
  from v8audio), `mix_bcb.py`, `measure_bcb.py`, `analyze_candidates.py`,
  `refine_windows.py`, `check_boundary.py`, `check_final.py`, `raw-mix-BCB.wav`
  (pre-master mix), `candidates.json`, `measurements.json`, `mix-results.json`,
  `check-results.json`.

Writes stayed under `prod/final/music-new/` and `prod/lanes/v8bcb/` (plus the
`activeContext.md` task section). The pre-existing crossfade master at
`prod/final/music-BCB.wav` was not touched by this lane (it was absent at check time —
another lane owns `prod/final/`); nothing committed.
