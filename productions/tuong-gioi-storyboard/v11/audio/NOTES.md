# v11music — 90 s trailer score + lullaby + SFX (Flow Music, 0 cr)

Outcome: ok — `music-90.wav` 90.000 s at −14.04 LUFS / TP −2.75 dBTP, grid + cues + 14-file licensed SFX pack; review MP4 uploaded to TG review.
Credits: 0 cr before/after — Flow Music free generations only (preference screen: “No credits used”); no sign-in/switch/2FA performed (pre-signed-in `<music-account>` PLUS); ONE Helium tab, closed when downloads finished.
Vocal: vi (VI lyrics submitted verbatim from `subs/POEMS.md`; pronunciation/tone NOT ear-verified — see defects. Hummed spare kept in `raw/`).
Files: `music-90.wav`, `grid.json`, `cues.md`, `sfx/` (14 wav + `LICENSES.tsv`), stems `stem-{bed,lullaby,sfx}-90.wav`, `music-90-review.mp4` (still + audio).
Defects: key unverified by chroma (D minor prompted, not confirmed); b11 hit peak only ties the limiter ceiling post-loudnorm (density carries it); review-MP4 AAC TP −1.22 dBTP (WAV master −2.75 OK — asm must re-check after final mux).

## Flow Music (free check)

- Own Helium tab at `https://www.flowmusic.app/` (browser `helium`), session
  `2cfc6dfe-b203-4cf1-9b59-c7d6828d6e67`. Page showed the signed-in session
  (`<music-account>`, PLUS) with Compose panel. **No sign-in, account switch, 2FA or
  captcha was performed**; no login wall appeared. No paid cost/pricing shown at any
  step; the A/B preference screen stated **“No credits used.”** Zero Flow video credits.
- Advanced panel used: **BPM field set to 80** for every generation; Length field
  accepted `90` only for cand4 (value read back empty before Generate, track came
  out 92.5 s — length applied). Key is prompt-text only (no key field in UI):
  “key of D minor” in every prompt (M6 same-key intent; verification below).
- Instrumental switch ON for score candidates; OFF + Lyrics field for vocal probes.
  WAV (48 kHz stereo PCM16 + embedded cover) downloaded via More options → Download
  → WAV into `raw/`. Tab closed after final download (verified closed).

Prompts used (Sound description; titles as shown):

- Score cand1/cand2/cand3 (same prompt ×3 generations): “Instrumental only, no vocals
  with words except wordless choir ahhs at the climax only. Vietnamese water-ink film
  trailer score, 80 BPM, key of D minor, at least 90 seconds, one continuous track in
  three parts: 1) opens quiet and tender, a grandmother lullaby warmth - dan bau
  monochord and sao truc bamboo flute over soft pads, low drone,
  sparse temple bell, ink-wash mood; 2) gradually drives harder through the middle -
  dan tranh zither ostinato, trong com rice drum, stomps and claps, then trong dong
  bronze drums and taiko-style war drums, low strings, cong chieng gongs, wordless
  choir, a long rising riser to a huge climax hit where mountain and flood collide;
  3) after the climax the drums cut away suddenly to near silence, then settle back
  to the opening dan bau lullaby theme alone, warm and clear, for a quiet ending.
  Majestic, mournful, adventurous. No lyrics, no rap, no trap beat, no pop singing,
  no modern synth lead.” (932 chars in the Sound field, verified before Generate.)
- Score cand4 (Length=90 experiment): same opening/closing clauses with section
  timestamps [0:00–0:13] lullaby warmth, [0:13–0:35] drive build, [0:35–1:03] epic
  drums + riser, [1:03–1:11] biggest climax hit, [1:11–1:23] drums cut to near
  silence/drone, [1:23–1:30] dan bau theme alone. Rejected below (arc did not follow
  timestamps by RMS).
- VI lullaby probe: Lyrics = POEMS.md lines verbatim (“À ơi, cháu ngủ bình an, / Bà
  ru cổ tích, trăng ngàn chở che. / Dù qua trăm suối ngàn non, / Vòng tay bà đợi, đứa
  con trở về.” — diacritics verified intact in field before Generate); Sound =
  “A gentle Vietnamese lullaby sung by a warm elderly grandmother's solo female
  voice, slow and tender, minimal dan bau monochord and sao truc bamboo flute
  accompaniment, soft warm pads, light reverb on the voice, intimate storytelling
  warmth, 80 BPM, key of D minor. Sing the given Vietnamese lyrics exactly as
  written, slowly, one line at a time with long pauses between lines. No choir, no
  drums, no rap, no modern pop production.”
- HUM backup probe: Lyrics empty; Sound = hummed-lullaby variant (“…gently humming a
  slow tender tune on a soft vowel with no words at all… 80 BPM, key of D minor…”).

## Candidates and pick (`analyze_candidates.py`, `refine_windows_v11.py`, `check_lullaby.py`)

Measured (numpy/scipy; BPM = windowed onset-autocorr median, raw unless folded):

| file | Flow song id | dur s | BPM raw med | Key top (chroma corr) | 90 s window score (15-block) |
|---|---|---|---|---|---|
| cand1.wav | `41388a26-deaf-4cee-8a53-f3a1a003d7d6` | 178.965 | 160.7 (folded 80.4) | E major 0.936 | @5 s: 0.694, peak film 70 s |
| cand2a.wav | `d2444166-0909-44dd-9c54-1c3eaa677437` | 179.968 | 81.5 | F minor 0.858 | @5 s: 0.791, peak film 50 s (early) |
| cand2b.wav | `9afad5a0-2cc1-4db0-8e25-e074f5aa3f03` | 142.645 | 160.7 (folded 80.4) | C# major 0.804 | @10 s: 0.682, peak film 65 s |
| **cand3.wav (picked)** | `0b170945-45c6-47d3-839a-8a5aa08a6227` | 181.504 | **80.4** | F minor 0.822 | @0 s: 0.616, peak film 65 s |
| cand4.wav | `3a999f6a-b42d-4d01-92ae-9a4eef85ceb0` | 92.501 | 80.4 | G# major 0.870 | @0 s: −0.127 (arc failed) |
| lullaby-vi.wav | `59086447-bfdb-42da-acdd-254fc8180e35` | 177.952 | 165.4 (folded 82.7) | E major 0.670 (weak) | voiced-frac 0.61–0.76, pitch med ~222–244 Hz |
| lullaby-hum.wav | `f8a1afd0-5343-4015-80f3-7daae8744c89` | 173.120 | 156.2 (folded 78.1) | C minor 0.765 | voiced-frac 0.86–0.87 (spare) |

Pick: **cand3 @0.000 s** — cleanest raw BPM (80.4, conform ×0.99502 ≈ artifact-free),
natural track intro (no mid-phrase splice), RMS peak lands at film 65 s (b11 hit).
Runner-up cand2a@5 s scored higher on shape (0.791) but peaks at film 50 s and needs
×0.982 conform from a mid-track entry. Keys: pooled-chroma estimates scatter
(E/F/C#…) and rank prompted D minor 12th–22nd — the estimator (drum-biased pooled
spectrum) does not confirm any key; **key alignment is unverified** and no pitch
shift was applied on that evidence. Tempo conform was applied (bed + vocal) so the
declared 80.0 BPM grid holds by construction; vocal conform uses the folded estimate
(82.7, ±uncertain on a sparse lullaby). Honesty note as in v8bcb: this lane has no
listening path, so timbre/wording/pitch judgements are by measurement only — the
review MP4 upload is the human listen check.

## Mix (`mix_v11.py`; re-run `python -X utf8 mix_v11.py` then `measure_v11.py`)

- Bed: cand3 @0–90 s conformed, gain 0.60, ride +0→+2 dB into b11, dip −18 dB
  64.35–65.20 (suckback breath), cut to silence at 79.50 (b12 eye, M5).
- Lullaby: VI stem offset +1.2 s, peak-norm 0.60; state gains clean b01 1.00 /
  reverbed b02 0.70 (strong echo) / muffled b03–b12 0.26–0.30 (HP300+LP3000, M4),
  drowned b11 0.12, surfacing b11r 0.40, cut 79.50, b13 opening-phrase reprise clean
  1.00. Light room echo elsewhere, light reverb on voice per M6.
- SFX: all 37 beats cues placed (29 file cues + 8 drone bed-states via drone layer)
  + 4 lane extras (plate @8.25, coins @20.30, chain @26.80, boom stack @65.25) =
  33 file placements, 29 unique hit times. Biggest hit = hit+thunder+boom stack at
  65.25 s after suckback @64.50 + bed dip. Full table: `cues.md`.
- Master: two-pass loudnorm TP ceiling −2.8 dBTP, target I iterated −13.88 → lands
  measured −14.04. First mix attempt (bed 0.85, ride +3 dB, dip −14 dB) peaked
  everywhere at the limiter ceiling; rebalanced (bed 0.60, dip −18 dB) so the global
  peak sits at 65.0–65.5 s — margin over bed peaks is still ~0.0–0.2 dB (see defects).

## Measurements (exact, final files; `measurements.json`)

`music-90.wav`: `pcm_s16le, 48000 Hz, 2 channels, duration 90.000000 s` (17,280,078 B).

| measure | value | gate |
|---|---|---|
| loudnorm integrated | −14.04 LUFS | −14 ✓ |
| loudnorm true peak | −2.75 dBTP | ≤ −2.5 ✓ |
| loudnorm LRA | 3.1 LU | — (flat bed; see defects) |
| ebur128 true peak | −2.8 dBFS | ≤ −2.5 ✓ |

Structure checks (1 s RMS on master; stems pre-master): cut gap 79.7–80.1 s −22.5 dBFS
and 81.0–82.9 s −22.0 (bed+voice out, drone/SFX tails only) vs b13 lullaby-alone
84–89 s −15.4 and b01 1–5 s −13.9. Stem bed after 79.5 s is digital silence
(−240 dBFS); stem-lullaby b11 region −37.7 dBFS (drowned) vs b01 −20.8 / b13 −21.3.
Global 0.5 s peak 0.727 at 65.0–65.5 s (b11 hit window; limiter ceiling ≈0.725–0.727
across loud bed sections — hierarchy marginal). Review MP4: h264 1920×1080 still +
AAC, 90.000000 s, 10,196,413 B (<50 MB); its AAC audio measures −14.09 LUFS /
TP −1.22 dBTP (AAC overshoot — flag for v11asm final mux; WAV gate itself passes).
Upload to TG review verified by direct album scroll: “Video – Landscape – 12 Dec
2026, 02:08:23” (file mtime) is the last of 36 items in album
AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK; the upload script’s final label
check false-negatived on album-list virtualization (its upload toast and
“One item added to album” steps had already succeeded).

## Licences

Skill pack `sfx/LICENSES.tsv` (per-file licence/credit/URL/processing rows copied
from `_mb/sb-audio/{inst,voice}/LICENSES.tsv`). CC BY attributions in pack:
gong + derived horn ← `cong-chieng_gong-pagoda_kevp888-578506` (kevp888/Kevin Luce,
CC BY 4.0); stomp ← `trong-cai_asian-drums_kevp888-578508` (kevp888, CC BY 4.0);
clap ← `substitute-phach_stickclacks_worthahep88-319217` (worthahep88, CC BY 4.0).
All other pack sources CC0 (trong-dong hit, boom/thunder source, reverse-swell,
wing flutter, chain, coins, plate). `drone.wav` synthesised in-lane (own work).
No thunder/horn/forward-whoosh/clap files exist in the licensed pool; thunder
(boom −4 st), horn (gong −3 st slow attack), whoosh (wing flutter) and clap
(stick-clacks) are documented derived substitutes in the TSV processing column.
Flow Music bed/vocal: generated takes by the signed-in account (ids above); keep
session/track ids with any publication paperwork (v8 precedent).

## Defects / unverified (read before assembly)

1. Vietnamese singing not ear-verified: lyrics were submitted verbatim and the track
   measures as a pitched female vocal line (voiced-frac 0.61–0.76 vs bed 0.28–0.52),
   but word/tone accuracy is unknown. Listen to the review MP4; swap
   `raw/lullaby-hum.wav` stem (rebuild via `mix_v11.py` VOC_SRC) if VI is unusable.
2. Key unverified: D minor prompted for bed+vocal; chroma estimates disagree with it
   and with each other. If the listen check hears clash, pitch-shift the vocal stem
   in assembly (small semitone moves) — do not trust the chroma top-1s here.
3. Loudness dynamics flat: bed RMS range only ~5.6 dB over 0–75 s; loudnorm dynamic
   mode → LRA 3.1 LU and near-uniform peaks. b11 hit ties the ceiling instead of
   towering; event reads by density (3-stack), the suckback dip before it, and the
   79.5 s cut after. A wider-range bed candidate (cand2a@80 s, range 12.4 dB) exists
   in `raw/` if a re-pick is wanted.
4. Vocal tempo conform (×0.96755) rests on a folded autocorr estimate (82.7) for a
   sparse lullaby — phrase timing vs the 80 BPM grid is approximate (±~1 BPM class),
   inaudible as drift over single phrases but not frame-exact over 79.5 s.
5. Cand4 Length=90 generation ignored its timestamp arc (RMS corr 0.23); kept in
   `raw/` as spare only.
6. Tail alignment: cand3 bed continues loud past film 75 s in source; the film cut
   at 79.50 is forced in-mix (suckback SFX + dip cover it). No crossfade splice;
   entry is the track’s natural intro.

## Files

- `V/audio/music-90.wav` (master), `music-90-review.mp4` (still+master for TG review)
- `V/audio/grid.json`, `cues.md`, `NOTES.md` (this file), `mix-results.json`, `measurements.json`, `candidates.json`, `windows15.json`
- `V/audio/sfx/` — boom, chain, clap, coins, drone, gong, hit, horn, plate, riser, stomp, suckback, thunder, whoosh (`.wav`) + `LICENSES.tsv`
- `V/audio/stem-bed-90.wav`, `stem-lullaby-90.wav`, `stem-sfx-90.wav`, `raw-mix-90.wav`
- `V/audio/raw/` — cand1, cand2a, cand2b, cand3, cand4, lullaby-vi, lullaby-hum (Flow WAVs, untrimmed) + `flowmusic_panel.png`
- Scripts: `analyze_candidates.py`, `refine_windows_v11.py`, `check_lullaby.py`, `build_sfx.py`, `mix_v11.py`, `measure_v11.py`, `check_peaks.py`

Writes stayed under `V/audio/` (+ `activeContext.md` task section). Nothing committed.
Flow tab closed; no Veo credits touched (0 cr).
