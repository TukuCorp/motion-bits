# Score candidates and choice — lane c-manhua (stfc)

Both candidates made free on Flow Music (same signed-in account, one shared ongoing chat). Because `banana.py music`'s
old compose-panel selectors no longer match the redesigned Flow Music chat (Dec 2026), the prompts were sent and the WAVs
downloaded through the same browser lock with `film/_scratch/music_chat.py` + `film/_scratch/fetch_music.py`
(prompts: `film/prompts/music-A.txt` = "Mountain Flood", `film/prompts/music-B.txt` = "Bamboo Shadow").
A first stray download of lane stfb's "Vietnamese Duel"/"Elemental Clash" was discarded; the files here are my two prompts' own tracks.
Measured with `film/music_shape.py` (2 s RMS profile, ebur128 summary; arc sections follow `edl.json`).

| file | prompt | total / music after lead silence | I (LUFS) | LRA | TP (dBTP) | arc corr. | section RMS (dBFS): opening 0–2.33 · pilot 2.33–8.38 · rising 8.38–31.9 · peak 31.9–47.5 · surge 47.5–55.3 · release 55.3–63.0 |
|---|---|---|---|---|---|---|---|
| `film/music/candA-Mountain-Flood.wav` | music-A (96 BPM, 4/4, trống/đàn tranh/sáo/cồng chiêng) | 67.69 s / 65.89 s (1.80 s lead) | -13.9 | 9.2 | +0.3 | **+0.665** | -18.5 · -18.6 · -13.3 · -12.2 · -15.4 · -17.3 |
| `film/music/candB-Bamboo-Shadow.wav` | music-B (84 BPM, 6/8 feel, sáo-led) | 66.13 s / 63.54 s (2.60 s lead) | -13.9 | 10.6 | +0.7 | **+0.948** | -18.8 · -20.9 · -13.0 · -12.3 · **-11.9** · -24.5 |

**Picked by measured loudness shape: candidate B — "Bamboo Shadow"** (arc correlation +0.948 vs +0.665):
quiet tense opening, the two peak sections are the loudest part of the track (peak −12.3, final surge −11.9, i.e. the biggest hit sits in T7),
and the release (T8) drops to −24.5 for the uneasy ending. Candidate A's final surge dips to −15.4 (a hole right where T7's mountain-fist hit is).

## Prepared bed
- `film/music/score.wav` = candidate B with its 2.60 s leading silence trimmed (63.53 s, 48 kHz stereo s16).
- `film/music/score.json` records the choice, trim and measurements; `assemble.py` reads it automatically (`file`, `offset_s` 0).
- Length margin: score 63.54 s of music vs planned film 62.96 s (0.58 s spare); if the final EDL grows past that, candidate A (65.89 s) is the backup.
- Master: mix normalised to −14 LUFS (measured), limiter 0.80 (−1.94 dBFS) so the AAC track stays ≤ −1 dBTP (tested: pilot −14.5/−1.8, opening −14.2/−1.8, T1 −14.0/−2.1).
